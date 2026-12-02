import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import HTTPServer

import app


class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.items.clear()
        app.next_id = 1
        cls.server = HTTPServer(("127.0.0.1", 0), app.Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.port = cls.server.server_port

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def request(self, method, path, body=None):
        connection = HTTPConnection("127.0.0.1", self.port)
        encoded = json.dumps(body).encode() if body is not None else None
        headers = {"Content-Type": "application/json"} if encoded else {}
        connection.request(method, path, body=encoded, headers=headers)
        response = connection.getresponse()
        payload = json.loads(response.read())
        connection.close()
        return response.status, payload

    def test_create_read_delete_and_missing_item(self):
        status, created = self.request("POST", "/items", {"name": "Notebook"})
        self.assertEqual(status, 201)
        self.assertEqual(created["name"], "Notebook")
        self.assertEqual(self.request("GET", "/items/1")[0], 200)
        self.assertEqual(self.request("DELETE", "/items/1")[0], 200)
        self.assertEqual(self.request("GET", "/items/1")[0], 404)

    def test_rejects_empty_name_and_invalid_json(self):
        self.assertEqual(self.request("POST", "/items", {"name": " "})[0], 400)
        connection = HTTPConnection("127.0.0.1", self.port)
        connection.request("POST", "/items", body=b"{", headers={"Content-Type": "application/json"})
        response = connection.getresponse()
        response.read()
        connection.close()
        self.assertEqual(response.status, 400)


if __name__ == "__main__":
    unittest.main()
