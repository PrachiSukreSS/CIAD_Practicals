# Practical 6: RESTful APIs with FastAPI

## Aim

Build and test a REST API for an items microservice. FastAPI validates JSON
requests and automatically provides interactive API documentation at
`/docs`. This example stores items in memory; data resets when the server
stops.

## Install and run on Windows

Open PowerShell in this folder:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app:app --reload
```

## Install and run on Ubuntu

Open a terminal in this folder:

```bash
sudo apt update
sudo apt install -y python3-venv
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python -m uvicorn app:app --reload
```

The server listens at `http://127.0.0.1:8000`. Open
`http://127.0.0.1:8000/docs` to try the endpoints in Swagger UI.

## Test from another terminal

**Windows PowerShell**

```powershell
Invoke-RestMethod http://localhost:8000/items
Invoke-RestMethod -Method Post -Uri http://localhost:8000/items -ContentType 'application/json' -Body '{"name":"Notebook"}'
Invoke-RestMethod http://localhost:8000/items/1
Invoke-RestMethod -Method Delete -Uri http://localhost:8000/items/1
```

**Ubuntu**

```bash
curl http://localhost:8000/items
curl -X POST http://localhost:8000/items -H 'Content-Type: application/json' -d '{"name":"Notebook"}'
curl http://localhost:8000/items/1
curl -X DELETE http://localhost:8000/items/1
```

## Run automated tests

**Windows PowerShell:** `.\.venv\Scripts\python.exe -m unittest -v`

**Ubuntu:** `./.venv/bin/python -m unittest -v`
