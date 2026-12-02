# Practical 5: Monolithic and microservices architecture

## Aim

See how one process can serve multiple features (a monolith), then compare it
with two independently started services (users and orders). These small
examples use Python's standard library and need no database or packages.

## Requirements

Python 3.

## Run on Windows

Open PowerShell in this folder. Run the monolith:

```powershell
py -3 .\monolith.py
```

Visit `http://localhost:5000/users` and `http://localhost:5000/orders`.
Press Ctrl+C to stop.

To try the microservices, open two more PowerShell windows in this folder and
run `py -3 .\users_service.py` in one and `py -3 .\orders_service.py` in the
other. Visit `http://localhost:5001/users` and
`http://localhost:5002/orders`.

## Run on Ubuntu

Open a terminal in this folder and run `python3 monolith.py`. Visit the same
port 5000 URLs. Press Ctrl+C to stop.

To try the microservices, open two more terminals in this folder and run
`python3 users_service.py` and `python3 orders_service.py`. Visit the same
ports 5001 and 5002 URLs.
