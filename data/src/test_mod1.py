import unittest

from src.metrics import calculate_metrics
from src.mod1_fcfs_sjf import run_fcfs, run_sjf, run_srtf


class TestModule1Schedulers(unittest.TestCase):
    def setUp(self):
        self.sample = [
            {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
            {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
            {"pid": "P3", "arrival": 2, "burst": 8, "priority": 4},
            {"pid": "P4", "arrival": 3, "burst": 6, "priority": 3},
        ]

    def test_fcfs_averages(self):
        rows, _, _ = run_fcfs(self.sample)
        _, avg_tat, avg_wt = calculate_metrics(rows)
        self.assertEqual(avg_tat, 11.5)
        self.assertEqual(avg_wt, 6.0)

    def test_sjf_averages(self):
        rows, _, _ = run_sjf(self.sample)
        _, avg_tat, avg_wt = calculate_metrics(rows)
        self.assertEqual(avg_tat, 10.25)
        self.assertEqual(avg_wt, 4.75)

    def test_srtf_completion(self):
        rows, _, _ = run_srtf(self.sample)
        by_pid = {r["pid"]: r for r in rows}
        self.assertEqual(by_pid["P2"]["completion"], 4)
        self.assertEqual(by_pid["P1"]["completion"], 9)


if __name__ == "__main__":
    unittest.main()
