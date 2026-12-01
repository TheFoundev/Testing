# Honeypot and Analytics Dashboard (source-verified scope)

## Purpose
This repository combines a Python socket listener with a separate Next.js analytics dashboard. The listener fabricates service-like responses on a configured set of TCP ports and a small UDP subset, records connection metadata/payloads, and contains optional enrichment, model-analysis, email, and response code. The dashboard reads the honeypot log file through a Next.js route and renders analytics views.

This is a research/learning prototype, not a production-grade detection or incident-response system. The README previously claimed validated 100% ML accuracy, 35+ realistic services, and dependable automated blocking/reporting; those claims are not established by this checkout’s source or test evidence and should not be relied upon. Model files and synthetic datasets are present, but their existence does not prove useful performance on real attacks. External geolocation/intelligence calls depend on network/provider behavior. The dashboard has a separate process and reads a local log path; its operational integration must be configured and verified.

## Requirements and local-only use
Python 3.10+ and Node.js/npm are needed for the respective components. Python dependencies are declared in the project’s dependency files/install scripts; the dashboard dependencies are in `honeypot-analytics/package.json`.

By default, the listener now binds to loopback (`127.0.0.1`) through `HONEYPOT_BIND_HOST`. Keep this default for development. Do not bind to a public interface or run privileged listeners on shared networks. Listening on low-numbered ports may require privileges and materially increases risk; use an isolated VM/network and an explicit safety review before any non-loopback use.

Inspect `install.sh`, `install.ps1`, and platform scripts before use: they may install services, alter machine state, request elevated rights, or configure startup. Do not run installers casually. The listener and dashboard were not started as part of this code review.

## Architecture and important components
- `honeypot/honeypot.py`: socket service definitions, connection handlers, payload/log path, enrichment and response hooks.
- `honeypot/config.py`: environment/.env configuration, listener ports, ML controls, and email settings.
- `honeypot/ml/`: synthetic-data generation and model pipeline; evaluate against independent data before interpreting results.
- `honeypot-analytics/src/app/api/analytics/route.ts`: reads the configured/default log file and derives dashboard analytics.
- `honeypot-analytics/src/app/` and `src/components/`: Next.js dashboard views and visual components.

## Testing and expected outcome
No project test suite or reproducible end-to-end validation was established during this review. Source inspection confirms a listener implementation and dashboard pages/API route, but does not prove all advertised services, external providers, ML metrics, email, firewall commands, or cross-process integration work. If run safely in an isolated lab, expected behavior is local service listeners generating log records that the separately configured dashboard can read.

## Security and operational limits
A honeypot accepts untrusted traffic and captures payloads; those records can contain credentials or personal data. Restrict access and retention, redact exports, protect `.env` and model artifacts, and do not send untrusted logs to external services without approval. The code includes automated response and firewall-related paths: inspect and test them in a disposable isolated environment before enabling because incorrect blocking can alter host networking. Pickle model files must be treated as trusted executable artifacts. Do not mistake simulated service banners or synthetic-data model scores for real service emulation or validated detection.

## Troubleshooting
- Port already in use/permission denied: inspect `HONEYPOT_PORTS`, choose a safe unprivileged test port in an isolated configuration, and inspect logs.
- Dashboard empty: verify the exact `HONEYPOT_LOG_FILE` path and that it is readable by the Next.js process; the listener and dashboard are separate processes.
- Enrichment unavailable: check optional provider network/API configuration; core local logging should not be described as proof of enrichment.
- ML output looks confident: inspect training labels/data split and evaluate with independent representative data; synthetic data can produce misleading scores.

## Further learning
Trace a single accepted socket connection through the handler, logger, optional analysis code, and dashboard API. Add isolated unit tests with fake sockets and fixture log records; do not open real external listeners for testing. Document each provider’s data transfer and each response action before enabling it.
