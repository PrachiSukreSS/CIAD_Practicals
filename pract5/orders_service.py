"""Orders microservice in the split architecture."""

from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/orders":
            self.send_error(404)
            return
        body = b'[{"id":101,"user_id":1,"item":"Book"}]'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Orders service listening on http://localhost:5002")
    HTTPServer(("127.0.0.1", 5002), Handler).serve_forever()
