import * as pulumi from "@pulumi/pulumi";
import * as k8s from "@pulumi/kubernetes";

const config = new pulumi.Config();
const namespace = config.get("namespace") ?? "mini-shop";
const replicas = config.getNumber("replicas") ?? 2;

const appNamespace = new k8s.core.v1.Namespace("app-namespace", {
  metadata: { name: namespace },
});
const labels = { app: "web" };
const deployment = new k8s.apps.v1.Deployment("web", {
  metadata: { namespace: appNamespace.metadata.name },
  spec: {
    replicas,
    selector: { matchLabels: labels },
    template: {
      metadata: { labels },
      spec: { containers: [{ name: "web", image: "nginx:1.27", ports: [{ containerPort: 80 }] }] },
    },
  },
});
const service = new k8s.core.v1.Service("web", {
  metadata: { namespace: appNamespace.metadata.name },
  spec: { selector: labels, ports: [{ port: 80, targetPort: 80 }], type: "ClusterIP" },
});
export const serviceName = service.metadata.name;
export const deploymentName = deployment.metadata.name;
