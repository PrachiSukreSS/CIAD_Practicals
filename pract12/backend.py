"""Internal orders service; only the gateway's internal key grants access."""

import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer


INTERNAL_KEY = os.environ.get("INTERNAL_API_KEY", "")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/health":
            self._reply(200, {"status": "ok"})
            return
        if self.path != "/orders":
            self._reply(404, {"error": "not found"})
            return
        provided = self.headers.get("X-Internal-Key", "")
        if not INTERNAL_KEY or not hmac.compare_digest(provided, INTERNAL_KEY):
            self._reply(401, {"error": "unauthorized"})
            return
        self._reply(200, [{"id": 101, "item": "Book"}])

    def _reply(self, status: int, payload: object) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
