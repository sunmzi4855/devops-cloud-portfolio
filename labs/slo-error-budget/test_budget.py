import unittest
from budget import evaluate

class BudgetTests(unittest.TestCase):
    def test_exact_boundary(self):
        self.assertTrue(evaluate([{"requests": 1000, "errors": 1}])["within_slo"])
    def test_breach(self):
        self.assertFalse(evaluate([{"requests": 1000, "errors": 2}])["within_slo"])
    def test_weighted(self):
        r = evaluate([{"requests": 10, "errors": 1}, {"requests": 9990, "errors": 0}])
        self.assertAlmostEqual(r["availability"], .9999)
        self.assertAlmostEqual(r["burn_rate"], .1)
    def test_no_traffic(self):
        with self.assertRaises(ValueError):
            evaluate([{"requests": 0, "errors": 0}])
    def test_invalid_counts(self):
        for row in [{"requests": 1, "errors": 2}, {"requests": -1, "errors": 0}, {"requests": True, "errors": 0}]:
            with self.assertRaises(ValueError):
                evaluate([row])
    def test_invalid_target(self):
        with self.assertRaises(ValueError):
            evaluate([{"requests": 1, "errors": 0}], "1")

if __name__ == "__main__":
    unittest.main()
