# Cloud, DevOps & Networking project review

Review date: 2026-11-28

## Scope and result

Inspected all 15 immediate project folders, their project metadata, README files, dependency/build manifests, tests where present, and representative runtime/deployment source. Metadata entry paths were checked against the on-disk source. The source applications were not deployed.

A mini project is treated here as a bounded, teachable outcome with a runnable or inspectable implementation and a clear source-backed learning goal. Some repository folders contain complete upstream applications or multi-tool example collections that are substantially larger than mini-project scope; these are not underbuilt, so they were not artificially expanded or rewritten.

| Project | Assessment | Finding / action |
| --- | --- | --- |
| `bandwidth-monitor-per-device` | Larger than a mini project | Feature-rich Home Assistant/OpenWrt integration with config flow, entities, frontend panel, and router/API integrations. Metadata now reflects Home Assistant, ubus/rpcd, Python, and frontend code instead of SNMP/InfluxDB. |
| `cloud-cost-estimator` | Mini-project scope met | Self-contained static AWS sample-pricing/FinOps workbench. Metadata corrected from React/Node to HTML/CSS/vanilla JS and built-in Node test runner. Clearly disclaims live pricing. |
| `container-image-scanner` | Larger than a mini project | Source is Deepfence SecretScanner/YARA/gRPC software for secrets scanning; it is not a Trivy/Grype CVE dashboard. Metadata and goal corrected. |
| `file-storage-service-with-presigned-urls` | Larger than a mini project | TypeScript/Hono multi-adapter file API with object storage and database integration. Metadata corrected to actual stack; provider configuration remains environment-dependent. |
| `http-server-from-scratch` | Mini-project scope met | Seven C/POSIX concurrency variants are substantial teaching material. README now explains each target, Redis requirement, platform limits, and security caveats; pthread flags and Makefile phony targets corrected. |
| `infrastructure-as-code-demo` | Larger than a mini project | Aggregate Terraform, Pulumi, Kubernetes/Kustomize, Docker, Terragrunt, Atlantis, and testing examples. Root README now inventories boundaries and flags billable cluster/admin operations. Metadata entry corrected. |
| `log-aggregation-stack` | Mini-project scope met | Multi-service Spring Boot and Elastic Stack logging demonstration. Metadata now identifies Java/Spring/Logback/Elastic/Docker Compose. |
| `mini-dns-server` | Mini-project scope met after fixes | Legacy SQLite caching forwarder. Fixed modern packaging (`distutils` removal), logfile argument handling, actual bounded rotating logs, optional database path handling, and mutable default argument. Added offline unit tests and replaced inaccurate README claims about zone files and supported DNS behavior. |
| `mini-kubernetes-deployment` | Mini-project scope met after upgrade | Expanded greeting demo with input bounds, `/healthz`, unit tests, Flask/Gunicorn, non-root container, Kubernetes probes/security context/resource bounds, and accurate Minikube instructions. Removed unsupported claims about Helm, Ingress, HPA, CI, and cloud integration. |
| `network-topology-visualiser` | Scoped widget; imported/vendor-heavy | Source is RIPE Atlas TraceMON traceroute topology visualization, not a subnet scanner/NetworkX app. Metadata corrected. Fixed the invalid `eventNames.js` example stub as a valid event-name catalog. |
| `one-click-deployment-platform-mini-heroku` | Larger than a mini project | Existing FastAPI/Docker/Traefik PaaS prototype is beyond a small demo. Metadata and README now describe the implemented backend and non-React browser UI. Compose ports now bind to localhost; the host Docker socket remains a critical host-control risk, documented prominently. |
| `peer-to-peer-file-transfer-over-lan` | Mini-project scope met | Source includes discovery, TCP transfer, checksum, optional encryption, CLI, and tests. Metadata corrected: resumable transfers and a graphical UI are not claimed. |
| `reverse-proxy-with-load-balancing` | Larger than a mini project | C³ is a broad Node control panel plus Go agents/probes, proxy integrations, and deployment tooling, not simply a round-robin reverse proxy. Metadata corrected. |
| `server-monitoring-dashboard` | Mini-project scope met | Actual project is a static NATS HTTP monitoring dashboard, not Prometheus/Grafana/Node Exporter. Metadata stack, goal, and entry path corrected. README correctly notes no history retention. |
| `uptime-and-status-page-monitor` | Larger than a mini project | UptimeFlare is a broad Next.js/Cloudflare Workers/D1 serverless monitoring/status-page system, not a small Postgres/Slack app. Metadata corrected; deployment needs provider bindings/secrets and human review. |

## Verification performed

- Parsed all 15 project metadata JSON files and checked that IDs still match the existing folder slugs; no IDs were invented or changed.
- Confirmed every metadata `entry` path exists.
- Parsed all 61 standard JSON files successfully; the dashboard TypeScript config is JSONC (contains a comment) and is intentionally not strict-JSON parsed.
- `node --check` passed for all 331 `.js`, `.mjs`, and `.cjs` files.
- `npm.cmd run validate` in `cloud-cost-estimator` passed: syntax check (51 files), quality check, and 212 tests (0 failures).
- Source and configuration review identified and corrected the issues listed above.

## Not verified in this environment

Python is not installed, so the new DNS and Kubernetes Python tests, Python syntax/packaging, and Flask runtime were not executed. GCC/Make, Go, Docker, kubectl, Terraform, and Java were unavailable, so C/Go/Java compilation, container builds, Kubernetes applies, cloud plans, provider API calls, and deployments were not run. The projects that do have test suites were not all run: some require unavailable language toolchains, external services, credentials, or infrastructure. JavaScript syntax checks and the Cloud Cost Estimator suite do not validate those systems.

## Human/security review items

- Mini-Heroku still mounts the host Docker socket; a reachable backend can control the host Docker daemon. Use only in an isolated disposable lab. Loopback port binding does not remove that risk.
- DNS resolver behavior is incomplete for non-A/IPv6 questions, has a fixed upstream list, and can return an empty packet when all upstream queries fail. Do not expose it as a general recursive resolver.
- HTTP server C sources use low-level request parsing and buffer/socket operations; review carefully before running beyond loopback. Redis is required by the current guestbook startup path.
- Infrastructure-as-code examples may create billable resources and grant broad Kubernetes privileges; inspect plans and use disposable accounts.
- Container image scanner source scans secrets; the metadata previously described CVE scanning, which was inaccurate.
- UptimeFlare configuration/security advisory and Cloudflare binding requirements should be reviewed against the exact source revision before deployment.
- Several projects are upstream snapshots with stale README material or metadata file-count fields. Project metadata download/expected counts are preserved as acquisition metadata and should not be mistaken for a fresh source-file count.


