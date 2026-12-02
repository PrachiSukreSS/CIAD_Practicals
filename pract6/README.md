# Practical 6: RESTful APIs

## Aim

Run and test a REST API for a small items service. It demonstrates GET, POST,
and DELETE using JSON. Data is held in memory and resets when the server stops.
The implementation uses only Python's standard library.

## Run the API

**Windows PowerShell:** From this folder, run `py -3 .\app.py` (or
`python .\app.py`).

**Ubuntu terminal:** From this folder, run `python3 app.py`.

Keep the server running. In another terminal, try these requests.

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

## Run the tests

From this folder, on Windows use `py -3 -m unittest -v`; on Ubuntu use
`python3 -m unittest -v`.
