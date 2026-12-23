import os
import unittest

os.environ["HIFIAIR_MODE"] = "mock"
os.environ.pop("HIFIAIR_API_TOKEN", None)

from fastapi.testclient import TestClient
from app import main
from app import qualification


class QualificationApiTests(unittest.TestCase):
    def setUp(self):
        qualification._profiles.clear()
        qualification._diagnostics.clear()
        self.client = TestClient(main.app, base_url="http://127.0.0.1")
        self.client.get("/")

    def post(self, path, body):
        return self.client.post(
            path, json=body, headers={"Origin": "http://127.0.0.1"}
        )

    def test_apn_profile_is_local_reference_not_router_write(self):
        response = self.post("/api/apn/profiles", {
            "operator": "MTN",
            "label": "User supplied MTN profile",
            "apn": "my.custom-apn.ng",
            "auth_type": "none",
            "ip_type": "ipv4v6",
        })
        self.assertEqual(response.status_code, 201)
        self.assertFalse(response.json()["applies_to_router"])
        self.assertEqual(response.json()["apn"], "my.custom-apn.ng")

    def test_invalid_apn_is_rejected(self):
        response = self.post("/api/apn/profiles", {
            "operator": "Airtel", "label": "Bad", "apn": "bad apn value"
        })
        self.assertEqual(response.status_code, 422)

    def test_duplicate_profile_label_is_rejected(self):
        payload = {"operator": "Glo", "label": "Primary", "apn": "example.apn"}
        self.assertEqual(self.post("/api/apn/profiles", payload).status_code, 201)
        self.assertEqual(self.post("/api/apn/profiles", payload).status_code, 409)

    def test_diagnostic_record_and_csv_export(self):
        response = self.post("/api/diagnostics", {
            "operator": "T2",
            "home_plmn": "62130",
            "serving_plmn": "62130",
            "rat": "LTE",
            "earfcn": 1650,
            "band": "B3",
            "rsrp_dbm": -93,
            "rsrq_db": -10,
            "sinr_db": 12,
            "apn": "user-entered-apn",
            "data_session": "connected",
            "ussd": "not_tested",
            "notes": "Test location A",
        })
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["recorded"])
        export = self.client.get("/api/diagnostics/export.csv")
        self.assertEqual(export.status_code, 200)
        self.assertIn("serving_plmn", export.text)
        self.assertIn("user-entered-apn", export.text)
        self.assertNotIn("imei", export.text.lower())

    def test_invalid_radio_metrics_are_rejected(self):
        response = self.post("/api/diagnostics", {
            "operator": "MTN", "rat": "LTE", "rsrp_dbm": -250
        })
        self.assertEqual(response.status_code, 422)

    def test_local_api_requires_dashboard_session(self):
        other = TestClient(main.app, base_url="http://127.0.0.1")
        response = other.get("/api/apn/profiles")
        self.assertEqual(response.status_code, 401)


if __name__ == "__main__":
    unittest.main()
