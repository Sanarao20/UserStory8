import unittest
from src.status_engine import evaluate_status

class TestStatusEngine(unittest.TestCase):

    def test_active_to_suspended_transition(self):
        sub = {"status": "ACTIVE", "usage_limit_gb": 100}
        self.assertEqual(evaluate_status(sub, 160), "SUSPENDED")

    def test_suspended_to_active_transition(self):
        sub = {"status": "SUSPENDED", "usage_limit_gb": 100}
        self.assertEqual(evaluate_status(sub, 80), "ACTIVE")

    def test_cancelled_status_unchanged(self):
        sub = {"status": "CANCELLED", "usage_limit_gb": 100}
        self.assertEqual(evaluate_status(sub, 500), "CANCELLED")