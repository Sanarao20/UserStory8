import unittest
from src.billing_engine import calculate_bill


class TestBillingEngine(unittest.TestCase):

    def tearDown(self):
        print(f"{self._testMethodName} PASSED")

    def test_bill_without_overage(self):
        sub = {"status": "ACTIVE", "monthly_fee": 100, "usage_limit_gb": 50}
        bill, overage = calculate_bill(sub, 40)
        self.assertEqual(bill, 100)
        self.assertEqual(overage, 0)

    def test_bill_with_overage(self):
        sub = {"status": "ACTIVE", "monthly_fee": 100, "usage_limit_gb": 50}
        bill, overage = calculate_bill(sub, 60)
        self.assertEqual(bill, 200)
        self.assertEqual(overage, 10)

    def test_suspended_subscription_billing(self):
        sub = {"status": "SUSPENDED", "monthly_fee": 100, "usage_limit_gb": 50}
        bill, _ = calculate_bill(sub, 100)
        self.assertEqual(bill, 100)

    def test_cancelled_subscription_billing(self):
        sub = {"status": "CANCELLED", "monthly_fee": 100, "usage_limit_gb": 50}
        bill, _ = calculate_bill(sub, 100)
        self.assertEqual(bill, 0)