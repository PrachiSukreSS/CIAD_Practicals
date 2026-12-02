"""Small REST API example implemented with Python's standard library."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Lock
from urllib.parse import urlparse


items = {}
next_id = 1
items_lock = Lock()


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, status: int, value: object) -> None:
        body = json.dumps(value).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        parts = urlparse(self.path).path.strip("/").split("/")
        if parts == ["items"]:
            with items_lock:
                self._send_json(200, list(items.values()))
        elif len(parts) == 2 and parts[0] == "items" and parts[1].isdigit():
            with items_lock:
                item = items.get(int(parts[1]))
            self._send_json(200, item) if item else self._send_json(404, {"error": "Not found"})
        else:
            self._send_json(404, {"error": "Not found"})

    def do_POST(self) -> None:
        global next_id
        if urlparse(self.path).path != "/items":
            self._send_json(404, {"error": "Not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length))
        except (ValueError, json.JSONDecodeError):
            self._send_json(400, {"error": "Request body must be valid JSON"})
            return
        name = payload.get("name") if isinstance(payload, dict) else None
        if not isinstance(name, str) or not name.strip():
            self._send_json(400, {"error": "A non-empty name is required"})
            return
        with items_lock:
            item = {"id": next_id, "name": name.strip()}
            items[next_id] = item
            next_id += 1
        self._send_json(201, item)

    def do_DELETE(self) -> None:
        parts = urlparse(self.path).path.strip("/").split("/")
        if len(parts) != 2 or parts[0] != "items" or not parts[1].isdigit():
            self._send_json(404, {"error": "Not found"})
            return
        with items_lock:
            item = items.pop(int(parts[1]), None)
        if item is None:
            self._send_json(404, {"error": "Not found"})
            return
        self._send_json(200, {"deleted": item["id"]})


if __name__ == "__main__":
    print("Items API listening on http://localhost:8000")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
