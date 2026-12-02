#!/usr/bin/env bash
set -euo pipefail

name="cloud-practical-nginx"

if ! docker info >/dev/null 2>&1; then
    echo "Docker is unavailable. Start the Docker service and retry." >&2
    exit 1
fi

docker rm -f "$name" >/dev/null 2>&1 || true
docker pull nginx:alpine
docker run --detach --name "$name" --publish 8080:80 nginx:alpine

cleanup() {
    docker rm -f "$name" >/dev/null 2>&1 || true
}
trap cleanup EXIT

docker ps --filter "name=$name"
sleep 2
curl --fail --silent --show-error http://localhost:8080 >/dev/null
echo "HTTP check passed."
docker stop "$name"
docker ps --all --filter "name=$name"
docker rm "$name"
