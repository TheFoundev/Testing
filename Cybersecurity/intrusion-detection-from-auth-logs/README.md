# Authentication Log Intrusion-Detection Mini Project

A local, rule-based security operations exercise. It parses timestamped authentication logs, extracts valid IPv4 addresses, identifies failed-login and sensitive-path records, aggregates repeated failures by source IP, and presents results through a small Flask dashboard/API. It does not inspect a live host or learn an anomaly model.

## Features implemented

- Parser for the included `YYYY-MM-DD HH:MM:SS LEVEL message` sample format; unmatched non-empty lines are retained as `RAW` records.
- IPv4 extraction validates each candidate with Python's `ipaddress` module.
- Rules for failed-login text, references to a short sensitive-path list, and per-IP repeated failures (default threshold: 3).
- Flask endpoints `/health`, `/api/logs`, `/api/alerts`, and `/api/summary`; `/` serves the dashboard from the same origin.
- A one-shot CLI that writes a JSON report to a chosen path.
- Synthetic sample data uses documentation-only IP ranges. No external log collection is enabled.

## Requirements and run

Python 3.10+ and Flask are required.

```sh
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
python main.py --log logs/auth.log --output reports/alerts.json
python -m api.app
```

Open `http://127.0.0.1:5000/`. The API reads the local log file on each request and does not write results into the source tree. Set `AUTH_LOG_PATH` to analyze a different authorized local file. For Docker, build with `docker build -t auth-log-lab .` and run with `docker run --rm -p 127.0.0.1:8080:5000 auth-log-lab`; then open `http://127.0.0.1:8080/`.

## Architecture

`api/parser/log_parser.py` converts lines into records. `api/detection/detection_engine.py` applies deterministic rules. `api/app.py` supplies JSON endpoints and the static dashboard. `frontend/app.js` uses same-origin requests and writes untrusted log values with `textContent`, not HTML interpolation. `main.py` provides offline batch output.

## Tests

Run `python -m unittest discover -s tests -v`. Tests cover parser behavior and bad IPs, threshold aggregation, missing-file API responses, dashboard routes, and CLI output. They use the synthetic fixture and temporary output paths; they do not scan networks or read host authentication files.

## Security and limitations

- Use only logs you are authorized to inspect; logs can contain usernames and source addresses.
- The dashboard escapes untrusted values by using DOM `textContent`.
- The detector is a small set of text rules. It can miss real attacks and flag benign records; no anomaly detection, threat-intelligence lookup, authentication, or alert delivery is implemented.
- The demo server is intended for localhost. The Docker command binds the host port to loopback. Do not publish it without adding authentication, access control, logging policy, and deployment hardening.
- No production accuracy or deployment claim is made.
