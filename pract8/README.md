# Practical 8: Kubernetes deployment

## Aim

Deploy Nginx, inspect its Pods, expose it with a Service, and change the
Deployment replica count.

## Requirements and local cluster

Install `kubectl` and Docker Desktop. On Windows, start Docker Desktop and
enable Kubernetes in **Settings > Kubernetes**, or install Minikube and run
`minikube start --driver=docker`. On Ubuntu, install Docker Engine, kubectl,
and Minikube, then run `minikube start --driver=docker`.

Check that the cluster is ready with `kubectl cluster-info`. Commands below
work in PowerShell and Ubuntu terminals (file names differ only by optional
`.\` path prefix).

## Deploy and test

From this folder:

```text
kubectl apply -f app.yaml
kubectl rollout status deployment/cloud-practical-web
kubectl get deployments,pods,services
kubectl scale deployment cloud-practical-web --replicas=3
kubectl get pods -l app=cloud-practical-web
kubectl port-forward service/cloud-practical-web 8083:80
```

Keep `port-forward` running and open `http://localhost:8083`. Press Ctrl+C in
that terminal when done. Clean up from another terminal:

```text
kubectl delete -f app.yaml
```
