"""Tests for validate.py: python3 -m unittest evidence/test_validate.py"""
import copy
import datetime as dt
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate as v  # noqa: E402

NOW = dt.datetime(2026, 12, 7, 12, 0, tzinfo=dt.timezone.utc)
GOOD = {
    "schema": "backbar.evidence/1",
    "id": "kitgate.requests.2026-12-06",
    "subject": "kitgate ran its access checks against Requests.",
    "source": {"kind": "local-run", "name": "kitgate", "version": "v0.11.1"},
    "observed_at": "2026-12-06T11:22:00Z",
    "scope": {"kind": "app", "name": "requests", "environment": "local", "traffic": "synthetic"},
    "release": {"component": "requests", "version": None, "commit": "e1d900f"},
    "outcome": "pass",
    "method": "make ci, which runs kitgate against the built image.",
    "counts": {"pass": 129, "fail": 0, "error": 0, "not_checked": 0, "not_applicable": 0, "accepted_exception": 0},
    "freshness": {"historical": True},
    "evidence": [{"label": "The app's source", "withheld": "private until launch"}],
}


DROP = object()


def rec(**kw):
    r = copy.deepcopy(GOOD)
    for k, val in kw.items():
        if val is DROP:
            r.pop(k, None)
        else:
            r[k] = val
    return r


class Check(unittest.TestCase):
    def problems(self, r):
        return v.check(r, now=NOW, denylist=["Example Hospital"])

    def test_good(self):
        self.assertEqual(self.problems(GOOD), [])

    def test_missing_is_never_zero(self):
        r = rec(outcome="not_checked", observed_at=None, reason="k6 was not installed on the laptop.")
        self.assertTrue(any("never a count of zero" in p for p in self.problems(r)))
        del r["counts"]
        self.assertEqual(self.problems(r), [])

    def test_unknown_needs_reason(self):
        r = rec(outcome="unknown", counts=DROP)
        self.assertTrue(any("needs a reason" in p for p in self.problems(r)))

    def test_pass_with_failures_refused(self):
        c = dict(GOOD["counts"], fail=1)
        self.assertTrue(any("cannot carry failed" in p for p in self.problems(rec(counts=c))))

    def test_fail_needs_a_failure(self):
        self.assertTrue(any("at least one failed" in p for p in self.problems(rec(outcome="fail"))))

    def test_null_time_only_for_not_checked(self):
        self.assertTrue(any("observed_at may be null" in p for p in self.problems(rec(observed_at=None))))

    def test_future_time(self):
        self.assertTrue(any("future" in p for p in self.problems(rec(observed_at="2027-01-01T00:00:00Z"))))

    def test_local_time_refused(self):
        self.assertTrue(any("UTC" in p for p in self.problems(rec(observed_at="2026-12-06T22:00:00+11:00"))))

    def test_evidence_needs_link_or_reason(self):
        self.assertTrue(self.problems(rec(evidence=[{"label": "x"}])))
        self.assertTrue(self.problems(rec(evidence=[])))
        self.assertTrue(self.problems(rec(evidence=[{"label": "x", "url": "http://insecure"}])))

    def test_leaks(self):
        for bad in ["mail someone@gmail.com", "on 23.254.1.2", "/Users/someone/x", "AKIAABCDEFGHIJKLMNOP",
                    "at Example Hospital today"]:
            self.assertTrue(self.problems(rec(subject=bad)), bad)
        self.assertEqual(self.problems(rec(subject="mail member@example.invalid")), [])

    def test_addresses_at_example_invalid_and_its_subdomains_are_allowed(self):
        for ok in ["mail member@example.invalid", "write to secretary@club.example.invalid.",
                   "(training@club.example.invalid)", "a@b.c.example.invalid", "Alex@DEMO.Example.Invalid",
                   "visitor-7f2@demo.example.invalid, then", "x@club-1.example.invalid"]:
            self.assertEqual(self.problems(rec(subject=ok)), [], ok)

    def test_addresses_that_only_look_like_example_invalid_are_refused(self):
        for bad in ["x@example.invalid.evil.com", "x@club.example.invalid.evil.com", "x@notexample.invalid",
                    "x@club-example.invalid", "x@example.invalidx.com", "x@example.invalid-x.com",
                    "x@example.invalid.co", "x@example.com", "x@invalid.example.com", "x@sub.gmail.com",
                    "ok@club.example.invalid and x@gmail.com"]:
            self.assertTrue(any("email" in p for p in self.problems(rec(subject=bad))), bad)

    def test_unknown_field(self):
        self.assertTrue(any("unknown field" in p for p in self.problems(rec(score=99))))


class Display(unittest.TestCase):
    def test_stale_pass_is_not_green(self):
        r = rec(freshness={"limit_seconds": 3600}, observed_at="2026-12-07T10:00:00Z")
        d = v.display(r, NOW)
        self.assertEqual(d["state"], "stale")
        self.assertIsNot(d["good"], True)

    def test_fresh_pass(self):
        r = rec(freshness={"limit_seconds": 86400}, observed_at="2026-12-07T10:00:00Z")
        self.assertEqual(v.display(r, NOW)["state"], "pass")

    def test_stale_fail_stays_fail(self):
        c = dict(GOOD["counts"], fail=2)
        r = rec(outcome="fail", counts=c, freshness={"limit_seconds": 60}, observed_at="2026-11-01T00:00:00Z")
        d = v.display(r, NOW)
        self.assertEqual(d["state"], "fail")
        self.assertTrue(d["stale"])

    def test_missing_counts_not_zero(self):
        r = rec(counts=DROP)
        self.assertEqual(v.display(r, NOW)["counts"], "not counted")

    def test_deliberate_defect(self):
        c = dict(GOOD["counts"], fail=1)
        r = rec(outcome="fail", counts=c, expected="fail")
        self.assertEqual(v.display(r, NOW)["state"], "refused as intended")
        r = rec(outcome="pass", expected="fail")
        d = v.display(r, NOW)
        self.assertEqual(d["state"], "not refused")
        self.assertFalse(d["good"])


class Collection(unittest.TestCase):
    def test_failure_cannot_disappear(self):
        old = [rec(id="a.fail", outcome="fail", counts=dict(GOOD["counts"], fail=1))]
        self.assertTrue(any("failure a.fail was removed" in p for p in v.collection_problems([], old)))

    def test_outcome_change_needs_correction(self):
        old = [rec(id="a.one", outcome="fail", counts=dict(GOOD["counts"], fail=1))]
        new = [rec(id="a.one")]
        self.assertTrue(v.collection_problems(new, old))
        new[0]["corrections"] = [{"at": "2026-12-07", "field": "outcome", "was": "fail", "now": "pass",
                                  "because": "the run was misread; the CI log shows a pass"}]
        self.assertEqual(v.collection_problems(new, old), [])

    def test_supersedes_keeps_old(self):
        self.assertTrue(v.collection_problems([rec(id="b.two", supersedes="b.one")]))
        self.assertEqual(v.collection_problems([rec(id="b.one"), rec(id="b.two", supersedes="b.one")]), [])

    def test_duplicate_id(self):
        self.assertTrue(v.collection_problems([rec(), rec()]))


if __name__ == "__main__":
    unittest.main()
