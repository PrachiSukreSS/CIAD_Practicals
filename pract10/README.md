# Practical 10: Auto-scaling and monitoring

## Aim

Use Kubernetes Metrics Server and a Horizontal Pod Autoscaler (HPA) to observe
CPU usage and adjust the number of application Pods. The app has a bounded
`/burn` endpoint so the demo can generate measurable CPU work.

## Requirements

A running Kubernetes cluster, `kubectl`, Docker, and Metrics Server. For
Minikube, enable Metrics Server with
`minikube addons enable metrics-server`.

## Build and deploy

These commands work in Windows PowerShell and Ubuntu terminals. From this
folder, build the image and load it into Minikube:

```text
docker build -t cloud-practical-autoscale:1.0 .
minikube image load cloud-practical-autoscale:1.0
kubectl apply -f autoscale.yaml
kubectl rollout status deployment/autoscale-demo
kubectl get deployment,hpa,pods
kubectl top pods
```

For a different cluster, push the image to a registry accessible by the
cluster and change the image in `autoscale.yaml`.

## Generate load and observe

In a second terminal, start port forwarding:

```text
kubectl port-forward service/autoscale-demo 8084:8080
```

In a third terminal, run the load generator:

```powershell
py -3 .\load.py --url http://localhost:8084/burn --seconds 60
```

```bash
python3 load.py --url http://localhost:8084/burn --seconds 60
```

Meanwhile observe `kubectl get hpa,pods --watch` and `kubectl top pods`. CPU
metrics and scaling may take a minute. Stop watchers with Ctrl+C. Clean up with
`kubectl delete -f autoscale.yaml`.

If metrics are unavailable, check `kubectl top pods` and the Metrics Server
status before testing the HPA.
