# Practical 11: IAM and RBAC

## Aim

Understand identity, authentication, and authorization. The included
Kubernetes example grants a service account read-only access to Pods in one
namespace. Kubernetes RBAC is not the same thing as a cloud provider's IAM.

## Kubernetes RBAC lab (Windows and Ubuntu)

Requirements: a running Kubernetes cluster and `kubectl`. Start Docker
Desktop's Kubernetes or Minikube on Windows; use Minikube or another cluster on
Ubuntu. From this folder:

```text
kubectl apply -f rbac.yaml
kubectl auth can-i list pods --as=system:serviceaccount:default:pod-reader
kubectl auth can-i create deployments --as=system:serviceaccount:default:pod-reader
```

Expected results: `yes`, then `no`. The second command demonstrates least
privilege. The current cluster user must be allowed to impersonate service
accounts. Delete the lab objects:

```text
kubectl delete -f rbac.yaml
```

## Cloud IAM console exploration (Windows and Ubuntu)

Sign in to your instructor-approved provider account in a browser. Open its
IAM/Identity and Access Management console. Inspect users, groups, roles,
policies, and the policy simulator/access analyzer if available. Identify
which principal receives each permission and whether it is scoped to one
resource. Do not create access keys or attach administrator permissions just
for this exercise. If your instructor asks you to create an identity, use a
temporary least-privilege role and remove it after the lab.
