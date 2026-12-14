import unittest

from src.metrics import calculate_metrics
from src.mod3_mlfq import run_mlfq


class TestModule3Scheduler(unittest.TestCase):
    def setUp(self):
        self.sample = [
            {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
            {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
            {"pid": "P3", "arrival": 2, "burst": 8, "priority": 4},
        ]

    def test_mlfq_runs_all_processes(self):
        rows, _, _ = run_mlfq(self.sample, quanta=(2, 4, 8), context_switch_cost=0)
        enriched, avg_tat, avg_wt = calculate_metrics(rows)
        self.assertEqual(len(enriched), 3)
        self.assertGreater(avg_tat, 0)
        self.assertGreaterEqual(avg_wt, 0)


if __name__ == "__main__":
    unittest.main()
