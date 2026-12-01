# mini-heroku: local container deployment platform prototype

This repository is a learning prototype for a small platform-as-a-service control plane. It combines a static HTML/CSS/JavaScript dashboard, a FastAPI backend, SQLAlchemy persistence, Docker SDK container/build operations, and Traefik host-based routing.

## Implemented scope

The backend contains authentication/profile routes, app and deployment records, build-history and rollback routes, log streaming, and Docker operations. It can build and launch app containers and register routing labels for Traefik. The UI is plain browser JavaScript, not React. Database/auth modes are environment-configured; the checked-in example uses SQLite for the application database while its documented default authentication mode is Supabase and therefore requires real Supabase configuration.

This is a prototype, not a secure public PaaS. It mounts the host Docker socket into privileged service containers; Docker API access can grant control over the host. Traefik's dashboard uses insecure API mode. The Compose file now binds published ports to loopback, but this does not make the Docker socket safe against untrusted users who can reach the local services. Run only on a disposable, isolated development machine. Never deploy this compose configuration as a multi-tenant service or expose it to the Internet.

## Requirements

- Docker Engine/Desktop with Docker Compose V2.
- A valid `.env` copied from `.env.example`.
- Supabase project URL, public/anon key, and JWT secret when using `MINI_HEROKU_AUTH_MODE=supabase`; alternatively select local auth only for isolated development.
- Git and Docker access are needed for build/deploy operations. Deploying arbitrary repositories executes their Docker build instructions and must be treated as untrusted code execution.

## Local setup

1. Copy `.env.example` to `.env` and fill in the selected auth mode's required values. Do not commit `.env`.
2. Start the stack with `docker compose up --build`.
3. Open `http://localhost` for the UI, `http://localhost:8000/docs` for the FastAPI schema, and `http://localhost:8080` for the local Traefik dashboard.
4. Stop with `docker compose down`. Use `docker compose down -v` only when you intend to remove the persisted application database volume.

The compose file exposes ports 80, 8000, and 8080 only on `127.0.0.1`. The dashboard is still unauthenticated and should remain local. App hostnames ending in `.localhost` are intended for local development.

## Architecture

The browser UI sends HTTP requests to FastAPI. Routers implement auth and platform actions; SQLAlchemy models store users, profiles, deployments, builds, and history. The backend uses Docker SDK against the mounted Docker socket to build/start containers. Traefik watches Docker labels on the shared bridge network and routes local hostnames to those containers. SQLite is used by the sample configuration; Supabase authentication and PostgreSQL deployment depend on external configuration.

## Troubleshooting

- Compose cannot start: confirm `.env` exists, Docker is running, and ports 80/8000/8080 are free.
- Supabase login fails: verify the project URL, public key, JWT secret, auth mode, and configured Supabase policies.
- Docker SDK cannot connect: the host Docker socket mount is platform-specific; Docker Desktop for Windows/macOS may require a compatible socket/context setup.
- A deployed app is unreachable: inspect its build/deployment record and container logs, check the app's listening port, and inspect Traefik labels/routes.
- Local authentication is not suitable for Internet exposure; use the project's intended provider integration only after reviewing token validation and database policies.

## Verification status and limits

The source includes build/deploy and rollback code paths, but they were not executed in this review. No credentials, Docker daemon, or test deployment were used. Before any use beyond a local lab, review authorization boundaries, arbitrary repository/build execution, Docker socket exposure, secret handling, JWT verification, Supabase row policies, network isolation, quotas, and resource limits.

## Learning extensions

Possible follow-up work includes an isolated build worker, non-root runtime containers, image allowlists, quotas, signed build artifacts, audit events, hardened dashboard authentication, and automated API tests. These are proposed work; this package does not claim they are implemented.
