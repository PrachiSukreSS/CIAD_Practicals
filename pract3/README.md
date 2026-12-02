# Practical 3: Docker installation and container lifecycle

## Aim

Install Docker, then pull an image, create and run a container, inspect it,
stop it, and remove it.

## Install Docker

**Windows:** Install [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/),
start Docker Desktop, and ensure it is using Linux containers. In PowerShell,
check `docker version`. Docker Desktop may require WSL 2; follow its installer
prompts if asked.

**Ubuntu:** The quickest package-based setup is:

```bash
sudo apt update
sudo apt install -y docker.io curl
sudo systemctl enable --now docker
sudo docker version
```

For the newest Docker Engine and Compose plugin, use Docker's official Ubuntu
installation instructions instead: https://docs.docker.com/engine/install/ubuntu/

Use `sudo` before Docker commands if your account has not been added to the
`docker` group. Adding an account to that group grants root-equivalent access.

## Run the automated lifecycle demonstration

In this folder:

**Windows PowerShell**

```powershell
.\lifecycle.ps1
```

**Ubuntu**

```bash
chmod +x lifecycle.sh
./lifecycle.sh
```

Both scripts pull `nginx:alpine`, run it on port 8080, check the HTTP response,
show the container, stop it, and remove it.

## Run the lifecycle manually

```text
docker pull nginx:alpine
docker run -d --name lifecycle-demo -p 8080:80 nginx:alpine
docker ps
```

Open `http://localhost:8080`, then run:

```text
docker stop lifecycle-demo
docker ps -a
docker rm lifecycle-demo
```
