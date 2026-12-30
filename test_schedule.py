from unittest import TestCase
from schedule import Job, simulate


class Scheduling(TestCase):
    jobs = [Job("A", 0, 4), Job("B", 2, 1)]

    def test_boundary(self):
        trace, stats = simulate(self.jobs, 2)
        self.assertEqual(trace, [("A", 0, 2), ("B", 2, 3), ("A", 3, 5)])
        self.assertEqual(stats["A"], (0, 1, 5))
        self.assertEqual(stats["B"], (0, 0, 1))

    def test_large_quantum_matches_fcfs(self):
        self.assertEqual(simulate(self.jobs, 10), simulate(self.jobs))

    def test_idle_and_order(self):
        jobs = [Job("B", 5, 1), Job("A", 2, 1)]
        self.assertEqual(simulate(jobs)[0], [
            ("IDLE", 0, 2), ("A", 2, 3), ("IDLE", 3, 5), ("B", 5, 6)])

    def test_invalid(self):
        for jobs, q in [(self.jobs, 0), (self.jobs * 2, 1), ([], 1)]:
            with self.assertRaises(ValueError):
                simulate(jobs, q)
