"""API gateway requiring a client key before calling the internal service."""

import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.error import URLError
from urllib.request import Request, urlopen


CLIENT_KEY = os.environ.get("CLIENT_API_KEY", "")
INTERNAL_KEY = os.environ.get("INTERNAL_API_KEY", "")
BACKEND_URL = os.environ.get("BACKEND_URL", "http://backend:8080/orders")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/health":
            self._reply(200, {"status": "ok"})
            return
        if self.path != "/orders":
            self._reply(404, {"error": "not found"})
            return
        provided = self.headers.get("X-API-Key", "")
        if not CLIENT_KEY or not hmac.compare_digest(provided, CLIENT_KEY):
            self._reply(401, {"error": "unauthorized"})
            return
        if not INTERNAL_KEY:
            self._reply(503, {"error": "service credentials are not configured"})
            return
        request = Request(BACKEND_URL, headers={"X-Internal-Key": INTERNAL_KEY})
        try:
            with urlopen(request, timeout=3) as response:
                self._reply(response.status, json.loads(response.read()))
        except (URLError, TimeoutError, json.JSONDecodeError):
            self._reply(502, {"error": "backend unavailable"})

    def _reply(self, status: int, payload: object) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
