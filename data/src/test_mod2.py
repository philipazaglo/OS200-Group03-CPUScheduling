import unittest

from src.metrics import calculate_metrics
from src.mod2_rr_priority import run_priority_aging, run_rr


class TestModule2Schedulers(unittest.TestCase):
    def setUp(self):
        self.sample = [
            {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
            {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
            {"pid": "P3", "arrival": 2, "burst": 8, "priority": 4},
            {"pid": "P4", "arrival": 3, "burst": 6, "priority": 3},
        ]

    def test_rr_quantum_2(self):
        rows, _, _ = run_rr(self.sample, quantum=2)
        _, avg_tat, _ = calculate_metrics(rows)
        self.assertEqual(avg_tat, 15.25)

    def test_priority_aging(self):
        rows, _, _ = run_priority_aging(self.sample, aging_step=1)
        by_pid = {r["pid"]: r for r in rows}
        self.assertEqual(by_pid["P1"]["start"], 0)
        self.assertEqual(by_pid["P2"]["start"], 5)


if __name__ == "__main__":
    unittest.main()
