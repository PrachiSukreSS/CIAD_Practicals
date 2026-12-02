# Practical 4: Docker image creation and registry

## Aim

Build a custom Nginx image from the included Dockerfile, run it, and optionally
publish it to a container registry such as Docker Hub.

## Requirements

Docker Desktop on Windows or Docker Engine on Ubuntu must be running. A
registry account is needed only for the optional push step.

## Build and run

Run these commands in this folder on either Windows PowerShell or Ubuntu:

```text
docker build -t cloud-practical-web:1.0 .
docker run --rm -d --name cloud-practical-web -p 8081:80 cloud-practical-web:1.0
```

Open `http://localhost:8081` in a browser. Check the image and stop/remove the
container:

```text
docker image ls cloud-practical-web
docker stop cloud-practical-web
```

## Optional: publish the image

Log in interactively. Do not put a registry password or access token in a
script or source file.

```text
docker login
docker tag cloud-practical-web:1.0 YOUR_USER/cloud-practical-web:1.0
docker push YOUR_USER/cloud-practical-web:1.0
```

Replace `YOUR_USER` with your registry namespace.
