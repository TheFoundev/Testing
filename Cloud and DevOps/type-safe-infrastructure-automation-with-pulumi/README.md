# Type-Safe Infrastructure Automation with Pulumi

Provision a typed Kubernetes application stack with configuration, reusable components and policy checks.

## Run

Install Node.js, Pulumi CLI and a Kubernetes cluster, then select its context with `kubectl config use-context <context>`. From this directory run `npm install`, `pulumi stack init dev`, `pulumi config set namespace mini-shop`, `pulumi config set replicas 2`, `pulumi preview`, and `pulumi up`. `pulumi destroy` removes the sample resources. The stack provisions a namespace, typed Deployment and Service; it does not create a cloud cluster.

## Source layout

- index.html is the entry point; app.js contains the interactive behavior and style.css the responsive layout.
- project.js and project.json contain the page metadata.
- Domain-specific files: `package.json`, `index.ts`, `Pulumi.yaml`, `tsconfig.json`.

## Scope

This stack targets the current Kubernetes context and does not provision a managed cloud cluster.

## Suggested extension

Add environment stacks, policy-as-code and preview assertions before provisioning a shared cluster.
