"""Users microservice in the split architecture."""

from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/users":
            self.send_error(404)
            return
        body = b'[{"id":1,"name":"Asha"}]'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Users service listening on http://localhost:5001")
    HTTPServer(("127.0.0.1", 5001), Handler).serve_forever()
