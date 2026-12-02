# Practical 12: Secure cloud-native application

## Aim

Run a gateway and an internal orders service. The gateway checks a client API
key, then authenticates to the backend with a separate key. The containers
run as non-root and the backend is not published to the host. This is a
teaching example, not production authentication (it uses HTTP and shared
secrets).

## Requirements

Docker Desktop with Compose on Windows, or Docker Engine plus Docker Compose
plugin on Ubuntu. The optional Kubernetes procedure also needs `kubectl` and a
running cluster.

## Run with Docker Compose

From this folder, set two different keys and start the services.

**Windows PowerShell**

```powershell
$env:CLIENT_API_KEY = "replace-with-a-long-random-client-key"
$env:INTERNAL_API_KEY = "replace-with-a-different-long-random-key"
docker compose up --build
```

**Ubuntu**

```bash
export CLIENT_API_KEY='replace-with-a-long-random-client-key'
export INTERNAL_API_KEY='replace-with-a-different-long-random-key'
docker compose up --build
```

Keep that terminal open. In a second terminal, test the health endpoint and
authorized request.

**Windows PowerShell** (set `$env:CLIENT_API_KEY` again in this terminal):

```powershell
Invoke-RestMethod http://localhost:8085/health
Invoke-RestMethod -Headers @{ "X-API-Key" = $env:CLIENT_API_KEY } http://localhost:8085/orders
```

**Ubuntu** (set `CLIENT_API_KEY` again if it is not already exported):

```bash
curl http://localhost:8085/health
curl -H "X-API-Key: $CLIENT_API_KEY" http://localhost:8085/orders
```

Stop the foreground Compose process with Ctrl+C. Run the tests with
`py -3 -m unittest -v` on Windows or `python3 -m unittest -v` on Ubuntu.

## Optional Kubernetes deployment

Build the image and make it available to the local cluster. For Minikube use
`minikube image load`; for another cluster push to its accessible registry and
update the image in `k8s.yaml`. Set `CLIENT_API_KEY` and `INTERNAL_API_KEY` in
the terminal before creating the Kubernetes Secret.

**Windows PowerShell**

```powershell
docker build -t cloud-practical-secure:1.0 .
minikube image load cloud-practical-secure:1.0
kubectl create secret generic practical12-keys --from-literal="client-api-key=$env:CLIENT_API_KEY" --from-literal="internal-api-key=$env:INTERNAL_API_KEY"
kubectl apply -f k8s.yaml
kubectl rollout status deployment/practical12-backend
kubectl rollout status deployment/practical12-gateway
kubectl port-forward service/practical12-gateway 8085:8080
```

**Ubuntu**

```bash
docker build -t cloud-practical-secure:1.0 .
minikube image load cloud-practical-secure:1.0
kubectl create secret generic practical12-keys --from-literal="client-api-key=$CLIENT_API_KEY" --from-literal="internal-api-key=$INTERNAL_API_KEY"
kubectl apply -f k8s.yaml
kubectl rollout status deployment/practical12-backend
kubectl rollout status deployment/practical12-gateway
kubectl port-forward service/practical12-gateway 8085:8080
```

Run the same curl/PowerShell requests above while port forwarding is active.
Delete resources after the lab:

```text
kubectl delete -f k8s.yaml
kubectl delete secret practical12-keys
```

Kubernetes Secrets are base64-encoded, not encrypted by default. Keep access
restricted, enable encryption at rest for real clusters, and never commit
credentials. Use TLS and a managed secret store for production systems.
