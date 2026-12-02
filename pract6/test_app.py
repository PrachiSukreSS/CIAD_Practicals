import unittest

from fastapi.testclient import TestClient

import app


class ApiTests(unittest.TestCase):
    def setUp(self):
        with app.items_lock:
            app.items.clear()
            app.next_id = 1
        self.client = TestClient(app.app)

    def test_create_list_read_and_delete_item(self):
        created = self.client.post("/items", json={"name": " Notebook "})
        self.assertEqual(created.status_code, 201)
        self.assertEqual(created.json(), {"id": 1, "name": "Notebook"})
        self.assertEqual(self.client.get("/items").json(), [{"id": 1, "name": "Notebook"}])
        self.assertEqual(self.client.get("/items/1").status_code, 200)
        self.assertEqual(self.client.delete("/items/1").json(), {"deleted": 1})
        self.assertEqual(self.client.get("/items/1").status_code, 404)

    def test_rejects_empty_name_and_missing_item(self):
        self.assertEqual(self.client.post("/items", json={"name": " "}).status_code, 422)
        self.assertEqual(self.client.post("/items", json={}).status_code, 422)
        self.assertEqual(self.client.get("/items/999").status_code, 404)

    def test_health_endpoint(self):
        self.assertEqual(self.client.get("/health").json(), {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
