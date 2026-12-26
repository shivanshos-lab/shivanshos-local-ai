# Optional Kubernetes / K3s

Start with Docker Compose. Add cluster orchestration only for measured scheduling, isolation or reliability needs. Use dedicated test nodes and a supported Kubernetes distribution; lightweight K3s is one option. A cluster consumes additional memory, storage and operator time.

The [example manifest](../deploy/kubernetes/ollama.example.yaml) defines a dedicated namespace, one CPU inference StatefulSet, a ClusterIP Service, a persistent claim template and a NetworkPolicy limiting ingress. It deliberately contains a placeholder image and illustrative resource limits. It does not install a cluster, StorageClass, CNI, GPU plugin or authentication layer.

Before use:
- Verify current kubeconfig context and permissions; never apply into an unidentified cluster.
- Review and copy the example to a new private working file; select a trusted image digest and choose resource requests, limits and storage appropriate to the model and capacity.
- Verify a default StorageClass or specify an intended class. Consider a node-local volume's scheduling and recovery constraints.
- Verify the CNI enforces NetworkPolicy; a pod label alone is not a security identity. Restrict namespace RBAC and policy changes to authorized administrators. The example only restricts ingress and does not enforce egress isolation.
- Render and server-side dry-run the reviewed file, inspect all changes, obtain explicit approval, then apply only to the intended test cluster.
- Do not expose the raw Ollama Service using LoadBalancer, NodePort or public ingress. Authorized operators can use kubectl port-forward with its loopback default after verifying RBAC and local port conflicts; port-forward is not a production access policy.

For GPUs, verify vendor drivers, runtime and device plugin, then explicitly reserve a supported GPU resource such as nvidia.com/gpu: 1 in requests and limits as appropriate. Do not add GPU reservations to a CPU-only profile. Multi-node GPU scheduling and distributed inference are different: multiple workers do not automatically combine their VRAM into one model.

Acceptance: PVC bound, workload Ready, API responds through approved client path, unauthorized access denied, correct GPU mode verified when relevant, measured benchmark and independent restore demonstrated. Avoid scaling identical replicas without capacity and model-data planning. Roll back by restoring the reviewed workload revision; retain PVCs and verify backup before destructive changes.

References: [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/), [GPU scheduling](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/), [NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/).
