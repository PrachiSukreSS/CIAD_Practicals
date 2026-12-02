"""HTTP service with a bounded CPU workload for HPA demonstration."""

import hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
from time import monotonic


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/health":
            body = b'{"status":"ok"}'
            status = 200
        elif self.path == "/burn":
            digest = b"cloud-practical"
            deadline = monotonic() + 0.25
            while monotonic() < deadline:
                digest = hashlib.sha256(digest).digest()
            body = b'{"status":"ok","work":"complete"}'
            status = 200
        else:
            body = b'{"error":"not found"}'
            status = 404
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
