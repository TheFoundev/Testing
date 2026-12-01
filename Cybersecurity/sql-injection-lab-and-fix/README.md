# SQL Injection Lab

This repository is a deliberately vulnerable PHP/MySQL training playground. Its source contains multiple challenge levels designed to demonstrate SQL injection patterns. It is a lab, not a secure application and not a remediation product: do not expose it to the internet or use real credentials/data.

## Requirements and safe local setup
Install Docker Engine or Docker Desktop with Compose. The provided compose file binds only `127.0.0.1:8080`; the database is reachable only inside the Compose network and has no host-published port.

```powershell
Copy-Item .env.example .env
# Edit .env and replace both sample passwords with local values.
docker compose up --build
```

Open `http://127.0.0.1:8080`. Stop and remove containers with `docker compose down`. The database initialization script recreates its lab database when a fresh database container is initialized; inspect `app/db/db.sql` before reusing any persistent data.

## Use and learning goals
Use the challenge pages to observe unsafe query construction and practice explaining why crafted input changes query behavior. Read the PHP source after attempting a level and trace its input, query, and response. This checkout does not provide a documented fixed counterpart or a remediation test suite, so any secure rewrite is a student extension that must be tested independently.

## Architecture and important components
- `docker-compose.yml` defines a PHP web container and MySQL 5.7 service on a private Compose network.
- `app/web/src/` contains the challenge PHP pages and includes.
- `app/web/src/includes/config.php` reads database parameters from container environment variables.
- `app/db/db.sql` resets/creates the lab database during initial database setup.

## Testing and expected outcome
No automated application test suite is present in this checkout. Runtime behavior was not verified as part of this documentation update. The expected local outcome, subject to Docker image availability and successful initialization, is the challenge site at localhost port 8080.

## Security notes and limits
Every challenge intentionally demonstrates insecure behavior. Only use the lab on your own machine. Keep `.env` private; it is ignored by Git. Docker image `mysql:5.7` is an old dependency and should be reviewed for lifecycle/security before any use. The lab is not suitable for production or shared networks. Vulnerability behavior can vary with PHP/MySQL versions.

## Troubleshooting
- Compose reports a missing variable: copy `.env.example` to `.env`, edit it, and rerun Compose.
- Port 8080 is occupied: change the host side of the web mapping while preserving the `127.0.0.1` binding.
- Database connection fails: inspect container logs, confirm the app credentials match, and recreate only disposable lab database state if initialization was interrupted.
- Browser cannot connect: verify Compose is running and use `http://127.0.0.1:8080`, not the container's internal IP.

## Further learning
Compare each vulnerable query with a parameterized-query rewrite in a separate branch or exercise. Add focused tests that prove benign input works and attack-shaped input cannot alter query structure, then review OWASP SQL Injection Prevention guidance.
