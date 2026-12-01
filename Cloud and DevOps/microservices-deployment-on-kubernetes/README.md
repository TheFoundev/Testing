# Microservices Deployment on Kubernetes

Deploy a four-workload Kubernetes sample: frontend, API, background worker and stateful datastore, with health checks, resource requests/limits, service discovery and API autoscaling. The example API echoes a health message; this is a deployment learning lab, not a production shop.

## Run

Start a local cluster with metrics-server enabled (for example, minikube or kind), then run `kubectl apply -f k8s/` and `kubectl -n mini-shop get deploy,sts,svc,hpa`. Check the API with `kubectl -n mini-shop port-forward svc/api 8080:80`. The database password is a clearly marked local demo value; replace it with a managed secret before any shared deployment. The API, worker and frontend are independent sample workloads; wiring real business requests and durable data access is an extension. Remove everything with `kubectl delete namespace mini-shop`.

## Source layout

- index.html is the entry point; app.js contains the interactive behavior and style.css the responsive layout.
- project.js and project.json contain the page metadata.
- Domain-specific files: `k8s/*.yaml`.

## Scope

The manifests are a local learning stack; the demo API is not connected to the database or worker.

## Suggested extension

Replace demo images with application containers, wire the API to PostgreSQL and a queue, then add ingress, secrets and rollout checks.
