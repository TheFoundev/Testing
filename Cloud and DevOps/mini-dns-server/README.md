# Mini DNS Server

A small Python UDP DNS caching resolver. It accepts DNS packets through `dnslib`, checks an SQLite TTL cache, and on a cache miss tries entries in a bundled list of public IPv4 DNS resolvers while adjusting their recorded latency/reliability score.

## Implemented behavior

- Listens on a configurable IPv4 address and UDP port; the default is `127.0.0.1:53`.
- Persists upstream ratings and cached address records in a versioned SQLite file.
- Expires cache rows using their stored TTL and supports regular-expression exclusions for addresses to skip.
- Supports foreground logging or rotating-file logging, with optional Unix daemonization.

This code has no local zone-file loader, no DNS-over-HTTPS/TLS, no administrative UI, and no query audit log. It is a legacy educational prototype, not a hardened recursive resolver. The response builder is oriented around A/IPv4 records; do not use it for general DNS service without adding and testing record-type handling. Upstream servers are embedded in source. Keep it bound to loopback unless you have deliberately reviewed access controls and firewall policy; an exposed open resolver can be abused.

## Requirements

- Python 3.8+ and a working C/Python packaging toolchain for installation.
- `dnslib` (declared in `requirements.txt` and package metadata).
- The automated tests use Python's `unittest` and do not require a live upstream DNS service.

## Install and run

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install -e .
python -m unittest discover -s tests -v
python -m scripts.mdns --loc 127.0.0.1 --port 5353 --db-filepath ./mindns.sqlite
```

Use port 5353 for an unprivileged local exercise. Query it with `dig @127.0.0.1 -p 5353 example.com A` if `dig` is installed. The first lookup requires network access to one of the configured upstream resolvers; cached records should be served until their TTL expires. Use Ctrl+C to stop the foreground server.

To direct logging to a file, add `--no-log-stdout --log-filepath ./mindns.log`. Daemon mode uses Unix process APIs and is not portable to native Windows; it is not needed for learning or local tests.

## Architecture

`scripts/mdns.py` parses CLI options and creates `DNSServer`. `mindns/dns.py` receives UDP packets and starts a resolver worker. `mindns/lookup.py` chooses upstreams and parses responses. `mindns/storage.py` stores address records in SQLite and checks TTL. `mindns/utils.py` contains IP validation and database filename versioning.

## Tests

Run `python -m unittest discover -s tests -v`. Tests exercise address validation, TTL behavior, exclusions, and SQLite cache operations without making outbound DNS requests. A live query is a separate manual integration check and depends on network access.

## Troubleshooting

- Permission denied on port 53: use a high local port such as 5353; ports below 1024 may require elevated privileges on Unix.
- Address already in use: choose another port and update the `dig -p` argument.
- No response: verify the server is running and bound to the same address/port; cache misses need UDP reachability to a configured upstream on port 53.
- Setup failure on modern Python: install through the `pyproject.toml` build backend in an isolated virtual environment; do not use the removed `distutils` package.
- Unsupported DNS behavior: this is not a complete standards-compliant resolver. In particular, non-A and IPv6 query paths need explicit implementation and tests.

## Expected outcome and extensions

You should be able to launch the resolver on loopback, observe cache rows being stored in SQLite, and retrieve an A record through the high local port. Useful extensions include configurable upstreams, bounded worker concurrency, correct NXDOMAIN/SERVFAIL responses, AAAA support, and deterministic fake-upstream integration tests. These extensions are not implemented here.

