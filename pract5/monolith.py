"""A tiny single-process example serving users and orders."""

from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        routes = {
            "/users": [{"id": 1, "name": "Asha"}],
            "/orders": [{"id": 101, "user_id": 1, "item": "Book"}],
        }
        data = routes.get(self.path)
        if data is None:
            self.send_error(404, "Use /users or /orders")
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        import json

        self.wfile.write(json.dumps(data).encode("utf-8"))


if __name__ == "__main__":
    print("Monolith listening on http://localhost:5000")
    HTTPServer(("127.0.0.1", 5000), Handler).serve_forever()
