# Clean Infrastructure as Code examples

This repository is a collection of infrastructure-as-code examples and tests rather than one deployable application. It spans Terraform, Pulumi, Kubernetes/Kustomize, Docker validation, Terragrunt, Atlantis, and Go-based test harnesses.

## Repository map

- `terraform/`: reusable modules and small/basic/AWS examples. Some examples use Terratest and can create real cloud resources.
- `pulumi/`: TypeScript examples for Kubernetes, AWS EKS/Fargate, and unit testing.
- `kubernetes/`: Deployment and Kustomize base/overlays, plus Go tests.
- `docker/`: Dockerfile examples, validation policies, and Go tests.
- `terragrunt/` and `atlantis/`: configuration and workflow examples.
- `Makefile`: Google Cloud helper targets (`prepare`, `cluster`, login/token helpers, and `destroy`). These are not a general test runner.

Use the README files inside each subdirectory as the entry point for that tool-specific example. There is no single root application entry point or unified dependency lockfile.

## Requirements

Requirements depend on the example. You may need Terraform, Terragrunt, Pulumi CLI, Node.js, Go, Docker, Kubernetes tooling, cloud-provider CLIs, and credentials. Read the subdirectory's code and provider configuration before running commands.

## Safe workflow

1. Choose one example directory and inspect its provider, variables, backend, and test code.
2. Run formatting and validation commands locally for that tool where available.
3. Inspect a plan/preview and verify account, region, permissions, and estimated cost before applying.
4. Use a disposable account/project and least-privilege credentials.
5. Destroy created resources and verify cleanup; `make destroy` only deletes the GKE cluster named by its Makefile variables and runs asynchronously.

The root Makefile's `prepare` changes local `gcloud` configuration. Its `cluster` target creates a multi-node GKE cluster and grants a broad cluster-admin binding to the active account. Cloud charges and privilege changes may result. Do not run it casually or against a production account. There is no cleanup automation for every Terraform/Pulumi example in this aggregate repository.

## Verification

The repository includes Go tests for selected Docker, Kubernetes, Terraform, and Pulumi examples, but they require the relevant toolchains and may invoke provider APIs. No infrastructure plan, test, or deployment was executed during this review. A successful syntax check alone cannot prove a cloud resource is safe or deployable.

## Troubleshooting and learning path

- Missing provider/tool: install the exact CLI and version expected by that example before running its commands.
- Authentication errors: verify the active account/project and provider-specific credentials without placing secrets in source control.
- Plan unexpectedly creates or replaces resources: stop and review state, backend, region, variables, and provider version before applying.
- Kubernetes tests fail: check cluster context and whether the test uses a real cluster or a local manifest assertion.

Start with a local Kubernetes or Docker example, then move to Terraform/Pulumi modules, tests, and Atlantis workflows. Treat each directory as an independent lab and follow its own README.
