# Practical 7: Containerizing a cloud-native application

## Aim

Package a small HTTP application in a Docker image. The `/health` endpoint
returns a simple status response for health checks.

## Requirements

Docker Desktop on Windows or Docker Engine on Ubuntu must be running.

## Build and run (Windows or Ubuntu)

In this folder:

```text
docker build -t cloud-practical-health:1.0 .
docker run -d --name cloud-practical-health -p 8082:8080 cloud-practical-health:1.0
```

Open `http://localhost:8082/health` in a browser. Remove the container when
done:

```text
docker rm -f cloud-practical-health
```
