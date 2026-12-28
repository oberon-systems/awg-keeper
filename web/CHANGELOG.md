## awg-keeper-web-v0.7.9 (2026-12-28)

### Build

- **deps**: Bump the npm group across 1 directory with 8 updates
- **deps**: Bump the pip group across 1 directory with 4 updates

## awg-keeper-web-v0.7.8 (2026-12-11)

### Bug Fixes

- **web**: keep the typed user name out of the failed login log
- **web**: mint the request id instead of taking the client's
- **web**: count failed sign-ins against the one account
- **validate**: reject trailing newlines and non-ASCII digits

### Build

- **deps**: pin every base image by digest
- **deps**: Bump minimatch from 11.0.9 to 11.0.12 in /web/ui
- **deps**: Bump cross-spawn from 7.0.6 to 7.1.2 in /web/ui

## awg-keeper-web-v0.7.7 (2026-12-04)

### Build

- **deps**: Bump the pip group across 3 directories with 4 updates
- **deps**: Bump the npm group in /web/ui with 5 updates
- **deps**: Bump the docker group across 2 directories with 1 update
- **deps**: Bump the npm group across 1 directory with 5 updates
- **deps**: Bump the pip group across 1 directory with 7 updates

## awg-keeper-web-v0.7.6 (2026-11-13)

### Build

- **deps**: Bump the pip group across 3 directories with 3 updates
- **deps**: Bump the npm group in /web/ui with 3 updates
- **deps**: Bump the pip group across 3 directories with 3 updates
- **deps**: Bump the npm group in /web/ui with 5 updates
- **deps**: Bump the pip group across 3 directories with 5 updates
- **deps**: Bump the npm group in /web/ui with 2 updates

## awg-keeper-web-v0.7.5 (2026-10-28)

### Bug Fixes

- **web**: fall back when the clipboard api is missing
- **web**: add the backups modal to the dashboard
- **web**: back up panel.sqlite on start, on a schedule and before changes
- **web**: show config versions, drift and a preview before every change
- **web**: keep a history of interface configs, with preview and rollback
- **web**: keep obfuscation in the panel, push it back on drift

## awg-keeper-web-v0.7.4 (2026-10-25)

### Build

- **make**: drop leftover bump targets
- **deps**: Update uv-build requirement in /web
- **deps**: Bump the pip group across 1 directory with 8 updates
- **deps**: Bump the npm group across 1 directory with 8 updates
- **deps**: Bump the npm group in /web/ui with 6 updates
- **deps**: Bump the pip group across 3 directories with 2 updates
- **deps**: Bump react-router from 7.18.3 to 8.4.0 in /web/ui
- **deps**: Bump typescript from 5.9.3 to 6.0.3 in /web/ui
- **deps**: Bump the pip group across 3 directories with 1 update

## awg-keeper-web-v0.7.3 (2026-10-02)

### Bug Fixes

- **web**: serve the clients' stats page as its own entry

### Build

- **deps**: fit typescript-eslint and noble curves 2
- **deps**: Bump the pip group across 3 directories with 4 updates
- **deps**: Bump node from 25-alpine to 26-alpine in /web
- **deps**: Bump globals from 15.15.0 to 17.12.0 in /web/ui
- **deps**: Bump typescript from 5.9.3 to 7.0.2 in /web/ui
- **deps**: Bump @types/node from 20.19.43 to 26.6.3 in /web/ui
- **deps**: Bump @noble/curves from 1.9.7 to 2.4.0 in /web/ui
- **deps**: Bump the npm group in /web/ui with 3 updates

## awg-keeper-web-v0.7.2 (2026-09-26)

### Bug Fixes

- **web**: generate xray ids over plain http, reroll halves apart

## awg-keeper-web-v0.7.1 (2026-09-25)

### Bug Fixes

- **web**: size the profile status and actions by content

## awg-keeper-web-v0.7.0 (2026-09-25)

### Features

- **web**: edit profiles and obfuscation, mark rerolls

### Build

- **deps**: fit eslint 10 and python 3.14
- **web**: bump version 0.5.0 -> 0.6.0
- **deps**: Update uv-build requirement in /web
- **deps**: Bump the pip group across 3 directories with 4 updates (#12)
- **deps**: Bump vite from 6.4.3 to 8.3.0 in /web/ui (#11)
- **deps**: Bump eslint from 9.39.5 to 10.11.0 in /web/ui
- **deps**: Bump @vitejs/plugin-react from 4.7.0 to 6.1.1 in /web/ui
- **deps**: Bump the npm group in /web/ui with 6 updates
- **deps**: Bump node from 22-alpine to 25-alpine in /web
- **deps**: Bump the docker group across 2 directories with 1 update

## awg-keeper-web-v0.6.0 (2026-09-25)

### Features

- **web**: issue amnezia keys, toggle and reroll profiles

## awg-keeper-web-v0.5.0 (2026-09-23)

### Features

- **web**: serve the own stats page on /stats
- **web**: build the profiles page on the mockup
- **web**: issue xray clients and sample profile stats
- **web**: build the interface modal on the mockup
- **web**: build the dashboard on the mockup
- **web**: rebuild the sign in page on the mockup

## awg-keeper-web-v0.4.0 (2026-09-18)

### Features

- **web**: take the interface address from the agent

## awg-keeper-web-v0.3.0 (2026-09-17)

### Features

- **web**: status page, background healthchecks, agents from env

## awg-keeper-web-v0.2.0 (2026-09-16)

### Features

- **web**: agents tab, calls by node endpoint, agent then interface
- **provisioning**: secrets generator added

### Build

- **agent, web**: update cz configs
- **bumo**: remove useless hooks

## awg-keeper-web-v0.1.0 (2026-09-02)

### Features

- **ui**: sign in, profiles, and a config the web never sees
- **web**: profiles, peers and the client to the agent

### Bug Fixes

- **web**: give the pool tests the profile a peer needs
- **web**: refuse a misspelled AWG_PANEL_ variable

### Build

- **web**: bump the web to 0.1.0
- **web**: name the scope after the directory
- **web**: build the interface from a lockfile
- **web**: one image, compose, and a version of its own
