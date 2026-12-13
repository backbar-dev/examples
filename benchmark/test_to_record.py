"""python3 -m unittest discover -s benchmark -p 'test_*.py'"""
import json
import os
import sys
import types
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import to_record  # noqa: E402
import validate  # noqa: E402

RUN = os.path.join(HERE, "runs", "2026-12-07-monitor-dry-run")


def args(**kw):
    a = dict(id="benchmark.test", component="monitor", commit="abcdef1", server="a test", k6_version=None,
             memory_peak_mib=None, dry_run=True, started="2026-12-07T10:00:00Z", summary_link=None)
    a.update(kw)
    return types.SimpleNamespace(**a)


class ToRecord(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(RUN, "summary.json")) as f:
            self.summary = json.load(f)
        with open(os.path.join(HERE, "profiles", "monitor-dry-run.json")) as f:
            self.profile = json.load(f)

    def test_dry_run_is_local_synthetic_and_valid(self):
        r = to_record.build(self.summary, self.profile, args())
        self.assertEqual(validate.check(r), [])
        self.assertEqual((r["scope"]["environment"], r["scope"]["traffic"], r["source"]["kind"]), ("local", "synthetic", "local-run"))
        self.assertEqual(r["outcome"], "pass")

    def test_unmeasured_figures_are_gaps_not_zero(self):
        r = to_record.build(self.summary, self.profile, args())
        m = {x["name"]: x for x in r["measures"]}
        self.assertIsNone(m["memory_peak_mib"]["value"])
        self.assertEqual(m["memory_peak_mib"]["status"], "not measured")
        self.assertIsNone(m["booking_conflicts"]["value"])

    def test_crossed_threshold_is_a_failure(self):
        s = json.loads(json.dumps(self.summary))
        s["metrics"]["http_req_duration"]["thresholds"] = {"p(95)<500": True}
        r = to_record.build(s, self.profile, args())
        self.assertEqual(r["outcome"], "fail")
        self.assertEqual(validate.check(r), [])

    def test_no_evidence_is_not_a_pass(self):
        for s in ({"metrics": {}}, self._without_thresholds()):
            r = to_record.build(s, self.profile, args())
            self.assertEqual(r["outcome"], "unknown")
            self.assertEqual(validate.check(r), [])

    def _without_thresholds(self):
        s = json.loads(json.dumps(self.summary))
        for m in s["metrics"].values():
            m.pop("thresholds", None)
        return s

    def test_a_failed_check_is_a_failure(self):
        s = json.loads(json.dumps(self.summary))
        s["metrics"]["checks"]["fails"] = 2
        self.assertEqual(to_record.build(s, self.profile, args())["outcome"], "fail")

    def test_method_states_the_pass_criteria_and_time_is_the_runs(self):
        r = to_record.build(self.summary, self.profile, args())
        self.assertIn("p95 under 500 ms", r["method"])
        self.assertEqual(r["observed_at"], "2026-12-07T10:00:00Z")

    def test_a_drill_run_is_drill_evidence(self):
        r = to_record.build(self.summary, self.profile, args(dry_run=False, memory_peak_mib=612))
        self.assertEqual(r["scope"]["environment"], "drill")
        self.assertEqual({x["name"]: x["value"] for x in r["measures"]}["memory_peak_mib"], 612)


if __name__ == "__main__":
    unittest.main()
