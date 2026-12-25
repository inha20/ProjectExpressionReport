import unittest

from fastapi.testclient import TestClient

from api_server import app

client = TestClient(app)


class ApiTest(unittest.TestCase):
    def test_analyze(self):
        res = client.post("/api/analyze", json={"text": "정말 좋아 정말 좋아 정말"})
        self.assertEqual(res.status_code, 200)
        self.assertIn("정말", res.text)

    def test_report(self):
        for fmt in ("text", "html"):
            res = client.post("/api/report", json={"text": "사과 사과 바나나", "format": fmt})
            self.assertEqual(res.status_code, 200)
            self.assertIn("사과", res.json()["report"])

    def test_empty_text_rejected(self):
        self.assertEqual(client.post("/api/analyze", json={"text": ""}).status_code, 422)


if __name__ == "__main__":
    unittest.main()
