"""Tests for from_monitor.py against a real collector snapshot (copied from
backbar-dev/monitor's test data, which the collector wrote)."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import from_monitor  # noqa: E402
import validate  # noqa: E402

SNAP = os.path.join(HERE, "fixtures", "monitor-snapshot")


class FromMonitor(unittest.TestCase):
    def setUp(self):
        self.recs = from_monitor.records(SNAP, "https://monitor.example.invalid", "demo")

    def test_every_record_valid(self):
        for r in self.recs:
            self.assertEqual(validate.check(r, denylist=[]), [], r["id"])

    def test_failures_stay_failures(self):
        cis = next(r for r in self.recs if r["scope"]["name"] == "cis-host")
        self.assertEqual(cis["outcome"], "fail")
        self.assertEqual(cis["counts"]["accepted_exception"], 17)

    def test_not_yet_checked_has_no_counts(self):
        nc = [r for r in self.recs if r["outcome"] == "not_checked"]
        self.assertTrue(nc)
        for r in nc:
            self.assertNotIn("counts", r)
            self.assertIsNone(r["observed_at"])

    def test_incomplete_run_is_unknown(self):
        o, reason = from_monitor.outcome_for({"outcome": "input refused", "counts": {}})
        self.assertEqual(o, "unknown")
        self.assertIn("input refused", reason)


if __name__ == "__main__":
    unittest.main()
