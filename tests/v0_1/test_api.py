import os
import unittest

os.environ["HIFIAIR_MODE"] = "mock"
os.environ.pop("HIFIAIR_API_TOKEN", None)

from fastapi.testclient import TestClient
from app import main

class ApiBoundaryTests(unittest.TestCase):
    def setUp(self):
        main.controller._active = False
        if hasattr(main.transport, "active"):
            main.transport.active = False
        main._session_owner = None
        main._rate_events.clear()
        self.client = TestClient(main.app, base_url="http://127.0.0.1")
        self.client.get("/")

    def post(self, path, body=None, origin="http://127.0.0.1"):
        headers = {"Origin": origin} if origin is not None else {}
        return self.client.post(path, json=body, headers=headers)

    def test_mock_mode_is_explicit_and_not_flashable(self):
        response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["mode"], "mock")
        self.assertFalse(response.json()["firmware_flashable"])

    def test_dashboard_session_cookie_survives_refresh(self):
        first = self.client.cookies.get("hifiair_session")
        self.client.get("/")
        self.assertEqual(self.client.cookies.get("hifiair_session"), first)

    def test_mock_ussd_is_interactive_but_never_contacts_carrier(self):
        start = self.post("/api/ussd/send", {"code": "*123#"})
        self.assertEqual(start.status_code, 200)
        self.assertEqual(start.json()["status"], "reply_required")
        self.assertIn("No carrier request was sent", start.json()["message"])
        reply = self.post("/api/ussd/reply", {"code": "1"})
        self.assertEqual(reply.status_code, 200)
        self.assertEqual(reply.json()["status"], "complete")
        self.assertIn("No carrier request was sent", reply.json()["message"])

    def test_delayed_ussd_endpoint_is_safe_in_mock_mode(self):
        response = self.client.get("/api/ussd/unsolicited")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["events"], [])
        self.assertFalse(response.json()["session_active"])

    def test_missing_origin_is_rejected(self):
        response = self.post("/api/ussd/send", {"code": "*123#"}, origin=None)
        self.assertEqual(response.status_code, 403)

    def test_cross_origin_is_rejected(self):
        response = self.post("/api/ussd/send", {"code": "*123#"}, origin="https://attacker.example")
        self.assertEqual(response.status_code, 403)

    def test_invalid_ussd_is_rejected(self):
        response = self.post("/api/ussd/send", {"code": "AT+RESET"})
        self.assertEqual(response.status_code, 409)

    def test_reply_requires_active_session(self):
        response = self.post("/api/ussd/reply", {"code": "1"})
        self.assertEqual(response.status_code, 403)

    def test_ussd_session_is_owned_by_originating_browser(self):
        start = self.post("/api/ussd/send", {"code": "*123#"})
        self.assertEqual(start.status_code, 200)
        other = TestClient(main.app, base_url="http://127.0.0.1")
        other.get("/")
        response = other.post("/api/ussd/reply", json={"code": "1"}, headers={"Origin": "http://127.0.0.1"})
        self.assertEqual(response.status_code, 403)

    def test_large_body_is_rejected(self):
        response = self.client.post(
            "/api/ussd/send",
            content='{"code":"' + ("1" * 3000) + '"}',
            headers={"Origin": "http://127.0.0.1", "Content-Type": "application/json"},
        )
        self.assertEqual(response.status_code, 413)

    def test_chunked_api_write_without_content_length_is_rejected(self):
        chunks = iter([b'{"code":"*123#"}'])
        response = self.client.post(
            "/api/ussd/send",
            content=chunks,
            headers={"Origin": "http://127.0.0.1", "Content-Type": "application/json"},
        )
        self.assertEqual(response.status_code, 411)

    def test_rate_limit_is_enforced(self):
        old_limit = main.RATE_LIMIT
        try:
            main.RATE_LIMIT = 1
            first = self.post("/api/ussd/send", {"code": "*123#"})
            self.assertEqual(first.status_code, 200)
            second = self.post("/api/ussd/cancel")
            self.assertEqual(second.status_code, 429)
        finally:
            main.RATE_LIMIT = old_limit

if __name__ == "__main__":
    unittest.main()
