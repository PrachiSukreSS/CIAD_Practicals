import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import HTTPServer

import backend
import gateway


class SecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        backend.INTERNAL_KEY = "test-internal-key"
        cls.backend_server = HTTPServer(("127.0.0.1", 0), backend.Handler)
        cls.backend_thread = threading.Thread(target=cls.backend_server.serve_forever, daemon=True)
        cls.backend_thread.start()

        gateway.CLIENT_KEY = "test-client-key"
        gateway.INTERNAL_KEY = "test-internal-key"
        gateway.BACKEND_URL = "http://127.0.0.1:{}/orders".format(cls.backend_server.server_port)
        cls.gateway_server = HTTPServer(("127.0.0.1", 0), gateway.Handler)
        cls.gateway_thread = threading.Thread(target=cls.gateway_server.serve_forever, daemon=True)
        cls.gateway_thread.start()

    @classmethod
    def tearDownClass(cls):
        for server, thread in (
            (cls.gateway_server, cls.gateway_thread),
            (cls.backend_server, cls.backend_thread),
        ):
            server.shutdown()
            thread.join()
            server.server_close()

    def request(self, port, path, key=None, header="X-API-Key"):
        connection = HTTPConnection("127.0.0.1", port)
        headers = {header: key} if key else {}
        connection.request("GET", path, headers=headers)
        response = connection.getresponse()
        status = response.status
        body = json.loads(response.read())
        connection.close()
        return status, body

    def test_gateway_requires_client_key(self):
        status, body = self.request(self.gateway_server.server_port, "/orders")
        self.assertEqual(status, 401)
        self.assertEqual(body["error"], "unauthorized")

    def test_gateway_passes_internal_key_to_backend(self):
        status, body = self.request(
            self.gateway_server.server_port, "/orders", "test-client-key"
        )
        self.assertEqual(status, 200)
        self.assertEqual(body[0]["item"], "Book")

    def test_backend_rejects_missing_internal_key(self):
        status, body = self.request(
            self.backend_server.server_port, "/orders", header="X-Internal-Key"
        )
        self.assertEqual(status, 401)
        self.assertEqual(body["error"], "unauthorized")


if __name__ == "__main__":
    unittest.main()
