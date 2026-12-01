import unittest

from app import app


class GreetingAppTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Kubernetes Test Application", response.data)

    def test_valid_name_is_greeted(self):
        response = self.client.post("/", data={"name": "Ada"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Hello Ada", response.data)

    def test_blank_name_is_rejected(self):
        response = self.client.post("/", data={"name": "   "})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Enter a name", response.data)

    def test_oversized_name_is_rejected(self):
        response = self.client.post("/", data={"name": "A" * 81})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Enter a name", response.data)

    def test_template_escapes_untrusted_name(self):
        response = self.client.post("/", data={"name": "<script>"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"&lt;script&gt;", response.data)
        self.assertNotIn(b"<script>", response.data)

    def test_health_endpoint(self):
        response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
