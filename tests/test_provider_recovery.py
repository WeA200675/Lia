"""Regression coverage for unusable provider replies and slot recovery."""
import unittest
from types import SimpleNamespace
from test_provider import ProviderTests


class ProviderRecoveryTests(unittest.TestCase):
    def test_blank_replies_do_not_exhaust_capacity(self):
        fixture = ProviderTests()
        self.addCleanup(fixture.doCleanups)
        fixture.setUp()
        for content in (None, "", " ", "\t\n", None, ""):
            with self.subTest(content=content):
                fixture.create.return_value = SimpleNamespace(choices=[
                    SimpleNamespace(message=SimpleNamespace(content=content))
                ])
                response = fixture.chat()
                self.assertEqual(response.status_code, 502)
                self.assertEqual(response.json(), {
                    "detail": "Keine KI-Antwort verfügbar"
                })
        fixture.create.return_value = SimpleNamespace(choices=[
            SimpleNamespace(message=SimpleNamespace(content="Recovered"))
        ])
        self.assertEqual(fixture.chat().json(), {"reply": "Recovered"})
