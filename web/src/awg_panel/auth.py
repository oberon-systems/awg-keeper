"""Who may talk to the panel: a pre-set account, and a pre-set source subnet.

The session is a signed cookie rather than a row: the panel has one account, so
a server-side session table would buy nothing but a second thing to expire.
"""

from __future__ import annotations

import logging
import secrets
import time
from dataclasses import dataclass
from ipaddress import ip_address

from argon2 import PasswordHasher
from argon2.exceptions import VerificationError, VerifyMismatchError
from fastapi import HTTPException, Request, Response
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer

from awg_panel.config import Settings

LOG = logging.getLogger(__name__)

SESSION_COOKIE = "awg_session"
CSRF_COOKIE = "awg_csrf"
CSRF_HEADER = "X-CSRF-Token"
SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})

_hasher = PasswordHasher()


@dataclass
class _Lockout:
    failures: int = 0
    until: float = 0.0


# One account, so every failure counts against it whatever name was typed: keyed
# by name, the state grew with each name tried and a new name dodged the lockout.
_lockout = _Lockout()


def settings_of(request: Request) -> Settings:
    """Return the one Settings instance, put on the app by create_app()."""
    return request.app.state.settings


def hash_password(password: str) -> str:
    """Hash a password the way the panel expects to find it in the config."""
    return _hasher.hash(password)


def _locked(settings: Settings) -> float:
    if _lockout.failures >= settings.login_attempts and _lockout.until > time.time():
        return _lockout.until
    return 0.0


def authenticate(settings: Settings, user: str, password: str) -> None:
    """Check the credentials, or raise. Counts failures and locks out."""
    until = _locked(settings)
    if until:
        raise HTTPException(429, f"locked out for {int(until - time.time())}s")

    # Compared even when the user is wrong, so a bad username and a bad
    # password take the same time to answer.
    known = secrets.compare_digest(user.encode(), settings.admin_user.encode())
    try:
        _hasher.verify(settings.admin_password_hash, password)
        matched = known
    except (VerifyMismatchError, VerificationError):
        matched = False

    if not matched:
        _lockout.failures += 1
        _lockout.until = time.time() + settings.lockout_seconds
        # The typed name stays out of the log: it is often the password, mistyped.
        LOG.warning("failed login, %s user name", "known" if known else "unknown")
        raise HTTPException(401, "bad credentials")

    _lockout.failures, _lockout.until = 0, 0.0


def _serializer(settings: Settings) -> URLSafeTimedSerializer:
    return URLSafeTimedSerializer(settings.secret_key, salt="awg-panel-session")


def open_session(settings: Settings, response: Response, user: str) -> str:
    """Set the session and the CSRF cookies, and return the CSRF token."""
    token = _serializer(settings).dumps({"user": user})
    response.set_cookie(
        SESSION_COOKIE,
        token,
        max_age=settings.session_ttl,
        httponly=True,
        samesite="strict",
        secure=settings.cookie_secure,
        path="/",
    )
    csrf = secrets.token_urlsafe(32)
    # Readable by the SPA on purpose: it echoes it back in a header, and an
    # attacker's origin can send the cookie but cannot read it.
    response.set_cookie(
        CSRF_COOKIE,
        csrf,
        max_age=settings.session_ttl,
        httponly=False,
        samesite="strict",
        secure=settings.cookie_secure,
        path="/",
    )
    return csrf


def close_session(response: Response) -> None:
    """Drop both cookies."""
    response.delete_cookie(SESSION_COOKIE, path="/")
    response.delete_cookie(CSRF_COOKIE, path="/")


def require_session(request: Request) -> str:
    """Refuse anything without a valid session, and check CSRF on writes."""
    settings = settings_of(request)
    token = request.cookies.get(SESSION_COOKIE, "")
    if not token:
        raise HTTPException(401, "not signed in")

    try:
        payload = _serializer(settings).loads(token, max_age=settings.session_ttl)
    except SignatureExpired as exc:
        raise HTTPException(401, "session expired") from exc
    except BadSignature as exc:
        raise HTTPException(401, "bad session") from exc

    if request.method not in SAFE_METHODS:
        cookie = request.cookies.get(CSRF_COOKIE, "")
        header = request.headers.get(CSRF_HEADER, "")
        if not cookie or not secrets.compare_digest(cookie, header):
            raise HTTPException(403, "csrf token missing or wrong")

    return str(payload.get("user", ""))


def require_source(request: Request) -> None:
    """Refuse anything from outside the pre-set subnets. Empty allows all."""
    networks = settings_of(request).allowed_subnets
    if not networks:
        return

    client = request.client
    if client is None:
        raise HTTPException(403, "source address unknown")

    try:
        source = ip_address(client.host)
    except ValueError as exc:
        raise HTTPException(403, "source address unknown") from exc

    if not any(source in network for network in networks):
        LOG.warning("refused %s: outside the allowed subnets", source)
        raise HTTPException(403, "source address not allowed")
