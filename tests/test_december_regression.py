import unittest
from benchmark_pareto_audit import run

class DecemberRegression(unittest.TestCase):
    def test_partial_rows_still_validate_present_metrics(self):
        data = {"objectives":{"latency":"min","quality":"max"},
                "candidates":[{"id":"a","metrics":{"latency":[4,2]}}]}
        with self.assertRaises(ValueError):
            run(data)
        data["candidates"][0]["metrics"]["latency"] = 4
        self.assertEqual(run(data)["excluded_missing_measurements"],
                         [{"id":"a","missing_metrics":["quality"]}])
