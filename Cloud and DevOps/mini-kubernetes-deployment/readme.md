# Flask on Kubernetes: a mini deployment project

This project packages a small Flask greeting form into a non-root container and deploys two replicas behind a Kubernetes Service. It is intentionally a local learning example for Docker and Minikube.

## Implemented behavior

- `GET /` renders a form; `POST /` greets a non-empty name up to 80 characters.
- `GET /healthz` returns a small JSON health response.
- `Dockerfile` installs Flask and Gunicorn, runs as an unprivileged user, and serves port 5000.
- `deployment.yaml` defines a two-replica Deployment with resource bounds, a dropped Linux capability set, liveness/readiness probes, and a ClusterIP Service.
- `test_app.py` covers the page, valid and blank input, and health endpoint.

This repository does **not** include Helm charts, an Ingress, an HPA, a CI workflow, cloud-provider integration, persistent storage, or a load test. The Service is internal to the cluster; use port-forwarding for local access. This is a teaching deployment, not a production-ready service.

## Requirements

- Python 3.9 or newer for local use (Flask 3.x); Docker for image builds.
- For cluster exercises: `kubectl` and Minikube, or another disposable Kubernetes cluster.
- Python requirements: Flask and Gunicorn. No database or credentials are needed.

## Run locally

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Open `http://127.0.0.1:5000`. The Flask development server is only for local iteration; the image uses Gunicorn.

## Build and run the container

```sh
docker build -t kubernetes-test-app:latest .
docker run --rm -p 5000:5000 kubernetes-test-app:latest
```

Check `http://127.0.0.1:5000/healthz` for `{"status":"ok"}`.

## Deploy to Minikube

```sh
minikube start
docker build -t kubernetes-test-app:latest .
minikube image load kubernetes-test-app:latest
kubectl apply -f deployment.yaml
kubectl rollout status deployment/kubernetes-test-app
kubectl get pods,service
kubectl port-forward service/kubernetes-test-app 8080:8080
```

Open `http://127.0.0.1:8080`. To remove the deployment, run `kubectl delete -f deployment.yaml`. The manifest uses `IfNotPresent`; make sure the cluster can see the image you built. On a remote cluster, push the image to a registry and set the manifest image to that registry path.

## Architecture

The browser sends form requests to Flask. Gunicorn hosts the WSGI app in the container. Kubernetes maintains two matching Pods through the Deployment; the Service selects Pods by `app: kubernetes-test-app` and forwards service port 8080 to container port 5000. Kubelet health probes call `/healthz`.

## Security and operational limits

- The container runs as UID/GID 10001, drops Linux capabilities, and disallows privilege escalation.
- The sample has no authentication, CSRF protection, rate limiting, TLS termination, or persistent data. Do not expose it publicly without adding and reviewing those controls.
- The health check verifies that the Flask process responds; it does not test external dependencies because the app has none.
- Resource requests/limits are demonstration values and need measurement for real workloads.

## Troubleshooting

- `ImagePullBackOff`: confirm `minikube image load` used the exact image tag in the manifest.
- A Pod is not Ready: inspect `kubectl describe pod` and `kubectl logs deployment/kubernetes-test-app`; confirm `/healthz` returns 200.
- Port-forward fails: check the Service and Pod labels with `kubectl get svc,pods --show-labels`.
- Missing Flask/Gunicorn locally: activate the virtual environment and rerun `python -m pip install -r requirements.txt`.

## Expected outcome and next steps

You should be able to submit a name locally or through the forwarded Kubernetes Service, inspect two running replicas, and observe probe status. Extend the exercise by adding an Ingress, ConfigMap-based settings, a CI pipeline, or a measured autoscaling policy. Those are proposed extensions; they are not currently implemented.
