$ErrorActionPreference = "Stop"

docker info | Out-Null
if ($LASTEXITCODE -ne 0) {
    throw "Docker is unavailable. Start Docker Desktop and retry."
}

$name = "cloud-practical-nginx"
docker rm -f $name 2>$null | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "No previous container to remove."
}

docker pull nginx:alpine
if ($LASTEXITCODE -ne 0) { throw "Image pull failed." }

docker run --detach --name $name --publish 8081:80 nginx:alpine
if ($LASTEXITCODE -ne 0) { throw "Container start failed." }

try {
    docker ps --filter "name=$name"
    Start-Sleep -Seconds 2
    Invoke-WebRequest -Uri "http://localhost:8081" -UseBasicParsing | Select-Object -ExpandProperty StatusCode
    docker stop $name
    docker ps --all --filter "name=$name"
    docker rm $name
}
finally {
    docker rm -f $name 2>$null | Out-Null
}
