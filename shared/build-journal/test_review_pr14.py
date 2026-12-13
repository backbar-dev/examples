"""Independent review tests for examples #14 (C21 follow-ups), written from the design.

  python3 -m unittest discover -s shared/build-journal -p 'test_*.py'

The four findings to close: a positive cost is never written as 0; fallback
keys do not collide across transcripts; a model missing from rates.json is
refused; each rate is the one in effect on the session day. Also: the Opus 5.5
rate's source and prices, and the committed records still valid and
reproducible from their transcripts (read in place, never copied).
"""
import contextlib
import copy
import glob
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import types
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import journal  # noqa: E402
from test_review_c21 import OPUS, P, line  # noqa: E402

TOOL = os.path.join(HERE, "journal.py")
RECORDS = sorted(glob.glob(os.path.join(REPO, "sessions", "*", "round-*.json")))
PROJECTS = os.path.expanduser("~/.claude/projects")


def hand(**t):
    return sum(t.get(k, 0) * P[k] for k in P) / 1_000_000


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, *lines):
        path = os.path.join(self.dir, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        return path

    def spend(self, *paths, rates=None):
        return journal.expenditure_from([journal.count_transcript(p) for p in paths],
                                        journal.load_rates() if rates is None else rates)


class TinyCosts(Base):
    """1. A positive cost is never written as 0."""

    CASES = ({"o": 1}, {"o": 2}, {"i": 1}, {"i": 2}, {"r": 1}, {"r": 2}, {"w5": 1}, {"w1": 1},
             {"r": 249}, {"r": 250}, {"i": 12}, {"i": 13})

    def test_each_tiny_session_is_measured_above_zero_and_valid(self):
        for u in self.CASES:
            x = self.spend(self.write(f"t{len(u)}.jsonl", line("m1", **u)))
            self.assertEqual(x["outcome"], "measured", u)
            want = hand(input=u.get("i", 0), output=u.get("o", 0), cache_write_5m=u.get("w5", 0),
                        cache_write_1h=u.get("w1", 0), cache_read=u.get("r", 0))
            self.assertGreater(x["cost"]["amount"], 0, u)
            self.assertAlmostEqual(x["cost"]["amount"], want, delta=0.00005, msg=str(u))
            self.assertEqual(journal.check_expenditure(x), [], u)

    def test_the_tiny_cost_survives_the_json_record(self):
        x = self.spend(self.write("t.jsonl", line("m1", r=1)))
        back = json.loads(json.dumps(x))
        self.assertGreater(back["cost"]["amount"], 0)
        self.assertEqual(journal.check_expenditure(back), [])

    def test_cost_written_into_a_record_through_the_cli_is_above_zero(self):
        t = self.write("t.jsonl", line("m1", o=1))
        rec = os.path.join(self.dir, "rec.json")
        with open(rec, "w") as f:
            json.dump({"expenditure": None}, f)
        out = subprocess.run([sys.executable, TOOL, "cost", t, "--record", rec],
                             capture_output=True, text=True, check=True).stdout
        with open(rec) as f:
            x = json.load(f)["expenditure"]
        self.assertGreater(x["cost"]["amount"], 0)
        self.assertEqual(journal.check_expenditure(x), [])
        # The line printed for the person must not show the positive cost as 0.
        self.assertNotIn("0.0000 at", out, out)

    def test_a_recorded_zero_or_negative_cost_is_still_refused(self):
        x = self.spend(self.write("t.jsonl", line("m1", o=1)))
        for bad in (0, 0.0, -0.0001):
            y = copy.deepcopy(x)
            y["cost"]["amount"] = bad
            self.assertTrue(journal.check_expenditure(y), bad)

    def test_ordinary_costs_keep_four_decimal_places(self):
        x = self.spend(self.write("t.jsonl", line("m1", i=123_457, o=7)))
        self.assertEqual(x["cost"]["amount"], round(hand(input=123_457, output=7), 4))


class FallbackKeys(Base):
    """2. Lines with no message id or request id do not collide across transcripts."""

    def test_same_file_name_in_two_folders_both_count(self):
        a = self.write("a/s.jsonl", line(None, o=100))
        b = self.write("b/s.jsonl", line(None, o=300))
        x = self.spend(a, b)
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (2, 400))

    def test_same_name_same_line_number_same_usage_but_different_transcripts_both_count(self):
        # Different sessions can produce an identical usage line at the same line number.
        a = self.write("a/s.jsonl", json.dumps({"type": "user", "sessionId": "one"}), line(None, o=100))
        b = self.write("b/s.jsonl", json.dumps({"type": "user", "sessionId": "two"}), line(None, o=100))
        x = self.spend(a, b)
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (2, 200))

    def test_the_same_transcript_given_twice_counts_once(self):
        a = self.write("a/s.jsonl", line(None, o=100), line(None, i=5))
        x = self.spend(a, a)
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"], x["tokens"]["input"]), (2, 100, 5))

    def test_the_same_transcript_given_by_two_paths_counts_once(self):
        a = self.write("a/s.jsonl", line(None, o=100))
        b = os.path.join(self.dir, "a", ".", "s.jsonl")
        x = self.spend(a, b)
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (1, 100))

    def test_ids_still_deduplicate_across_transcripts(self):
        a = self.write("a/s.jsonl", line("m1", o=10), line(None, request="req1", o=5))
        b = self.write("b/s.jsonl", line("m1", o=10), line(None, request="req1", o=5))
        x = self.spend(a, b)
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (2, 15))

    def test_two_lines_of_one_transcript_without_ids_both_count(self):
        a = self.write("a/s.jsonl", line(None, o=1), line(None, o=1))
        x = self.spend(a)
        self.assertEqual(x["tokens"]["messages"], 2)


class MissingModel(Base):
    """3. A measured record for a model missing from rates.json is refused."""

    def custom(self, model="claude-test-model"):
        return {"model": model, "speed": "standard", "currency": "USD",
                "per_million_tokens": {k: 1.0 for k in P}, "in_effect_from": "2026-01-01",
                "source": {"url": "https://example.org/pricing", "read_on": "2026-12-07"}}

    def test_only_that_model_is_refused_by_default(self):
        rates = journal.load_rates() + [self.custom()]
        x = self.spend(self.write("t.jsonl", line("m1", model="claude-test-model", o=1_000_000)), rates=rates)
        self.assertEqual(x["outcome"], "measured")
        self.assertTrue(journal.check_expenditure(x))
        self.assertTrue(journal.check_expenditure(x, rates=journal.load_rates()))
        self.assertEqual(journal.check_expenditure(x, rates=rates), [])

    def test_mixed_models_one_unlisted_is_refused(self):
        rates = journal.load_rates() + [self.custom()]
        x = self.spend(self.write("t.jsonl", line("m1", o=1_000_000),
                                  line("m2", model="claude-test-model", o=1_000_000)), rates=rates)
        self.assertEqual(x["outcome"], "measured")
        self.assertTrue(journal.check_expenditure(x))

    def test_a_per_model_entry_with_no_rate_given_is_refused(self):
        x = self.spend(self.write("t.jsonl", line("m1", o=1_000_000)))
        x["per_model"]["claude-test-model"] = dict(x["per_model"][OPUS])
        for k in x["tokens"]:
            x["tokens"][k] *= 2
        self.assertTrue(journal.check_expenditure(x))

    def test_check_command_refuses_a_record_with_an_unlisted_model(self):
        if not RECORDS:
            self.skipTest("no committed records")
        with open(RECORDS[0]) as f:
            rec = json.load(f)
        rates = journal.load_rates() + [self.custom()]
        rec["expenditure"] = self.spend(self.write("t.jsonl", line("m1", model="claude-test-model", o=1_000_000)),
                                        rates=rates)
        path = os.path.join(self.dir, "round-1.json")
        with open(path, "w") as f:
            json.dump(rec, f)
        r = subprocess.run([sys.executable, TOOL, "check", path], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0, r.stdout + r.stderr)


class RateInEffect(Base):
    """4. Each rate must be the one in effect on the session day."""

    def setUp(self):
        super().setUp()
        self.old = journal.load_rates()[0]
        self.new = copy.deepcopy(self.old)
        self.new["in_effect_from"] = "2026-12-01"
        self.new["per_million_tokens"] = {k: v / 2 for k, v in self.old["per_million_tokens"].items()}
        self.published = [self.old, self.new]

    def priced(self, day, rates):
        return self.spend(self.write(f"{day}-{len(rates)}.jsonl", line("m1", ts=f"{day}T10:00:00.000Z", o=1_000_000)),
                          rates=rates)

    def test_an_older_rate_after_a_price_change_is_refused(self):
        x = self.priced("2026-12-06", [self.old])
        self.assertTrue(journal.check_expenditure(x, rates=self.published))

    def test_the_new_rate_after_the_change_is_accepted(self):
        x = self.priced("2026-12-06", self.published)
        self.assertEqual(x["cost"]["amount"], 10.0)
        self.assertEqual(journal.check_expenditure(x, rates=self.published), [])

    def test_the_old_rate_before_the_change_is_accepted(self):
        x = self.priced("2026-11-20", self.published)
        self.assertEqual(x["cost"]["amount"], 20.0)
        self.assertEqual(journal.check_expenditure(x, rates=self.published), [])

    def test_the_new_rate_before_it_began_is_refused(self):
        x = self.priced("2026-12-06", self.published)
        x["session_day"] = "2026-11-20"
        self.assertTrue(journal.check_expenditure(x, rates=self.published))

    def test_on_the_day_of_the_change_the_new_rate_applies(self):
        self.assertEqual(journal.check_expenditure(self.priced("2026-12-01", self.published), rates=self.published), [])
        self.assertTrue(journal.check_expenditure(self.priced("2026-12-01", [self.old]), rates=self.published))

    def test_order_of_rates_json_does_not_matter(self):
        x = self.priced("2026-12-06", [self.old])
        self.assertTrue(journal.check_expenditure(x, rates=[self.new, self.old]))

    def test_a_rate_for_another_speed_does_not_count_as_in_effect(self):
        fast = copy.deepcopy(self.new)
        fast["speed"] = "fast"
        x = self.priced("2026-12-06", [self.old])
        self.assertEqual(journal.check_expenditure(x, rates=[self.old, fast]), [])

    def test_a_non_string_session_day_is_refused_not_crashed(self):
        x = self.priced("2026-12-06", [self.old])
        x["session_day"] = 20261206
        try:
            problems = journal.check_expenditure(x)
        except Exception as e:  # noqa: BLE001
            self.fail(f"the validator raised {type(e).__name__} instead of reporting a problem")
        self.assertTrue(problems)

    def test_a_session_day_that_is_not_a_date_is_refused(self):
        # Without a real day there is no rate "in effect" to check against.
        x = self.priced("2026-12-06", [self.old])
        for day in ("not a date", "zzzz", "2026-13-99"):
            y = copy.deepcopy(x)
            y["session_day"] = day
            self.assertTrue(journal.check_expenditure(y), day)


class OpusRate(unittest.TestCase):
    def test_source_and_prices(self):
        rates = [r for r in journal.load_rates() if r["model"] == OPUS]
        self.assertEqual(len(rates), 1)
        r = rates[0]
        how = r["source"]["how"]
        self.assertIn("Anthropic Claude API reference, cached 2026-11-03, checked 2026-12-07", how)
        self.assertIn("live pricing page", how)
        self.assertIn("before publication", how)
        self.assertEqual(r["per_million_tokens"], {"input": 4.0, "output": 20.0, "cache_write_5m": 5.0,
                                                   "cache_write_1h": 8.0, "cache_read": 0.2})
        self.assertEqual((r["currency"], r["speed"]), ("USD", "standard"))
        self.assertTrue(r["source"]["url"].startswith("https://"))


def find_transcript(name, sha):
    for p in glob.glob(os.path.join(PROJECTS, "**", name), recursive=True):
        with open(p, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() == sha:
                return p
    return None


class CommittedRecords(unittest.TestCase):
    def test_records_are_valid(self):
        self.assertGreaterEqual(len(RECORDS), 3)  # rounds 3 to 5 at least; later rounds add records
        r = subprocess.run([sys.executable, TOOL, "check", *RECORDS], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_record_rates_match_rates_json_exactly(self):
        published = journal.load_rates()
        for path in RECORDS:
            with open(path) as f:
                x = json.load(f)["expenditure"]
            if x["outcome"] != "measured":
                continue
            for r in x["cost"]["rates"]:
                self.assertIn(r, published, path)

    def test_costs_reproduce_from_their_transcripts(self):
        if not os.path.isdir(PROJECTS):
            self.skipTest("no local transcripts")
        for path in RECORDS:
            with open(path) as f:
                x = json.load(f)["expenditure"]
            if x["outcome"] != "measured":
                continue
            found = [find_transcript(t["name"], t["sha256"]) for t in x["source"]["transcripts"]]
            if not all(found):
                self.skipTest(f"transcripts for {os.path.basename(os.path.dirname(path))} are not on this machine")
            y = journal.expenditure_from([journal.count_transcript(p) for p in found], journal.load_rates())
            self.assertEqual(y["tokens"], x["tokens"], path)
            self.assertEqual(y["per_model"], x["per_model"], path)
            self.assertEqual(y["session_day"], x["session_day"], path)
            self.assertEqual(y["cost"]["amount"], x["cost"]["amount"], path)
            self.assertEqual(y["cost"]["rates"], x["cost"]["rates"], path)


if __name__ == "__main__":
    unittest.main()
