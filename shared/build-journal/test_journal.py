"""Tests for journal.py: python3 -m unittest discover -s shared/build-journal -p 'test_*.py'"""
import glob
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import journal  # noqa: E402

TOOL = os.path.join(HERE, "journal.py")
RECORDS = sorted(glob.glob(os.path.join(REPO, "sessions", "*", "round-*.json")))


class Records(unittest.TestCase):
    def test_every_committed_record_is_valid(self):
        self.assertTrue(RECORDS)
        for p in RECORDS:
            with open(p, encoding="utf-8") as f:
                self.assertEqual(journal.check_build(json.load(f)), [], p)

    def test_reconstructed_needs_sources(self):
        with open(RECORDS[0], encoding="utf-8") as f:
            rec = json.load(f)
        rec["reconstructed_from"] = []
        self.assertTrue(any("rebuilt from" in p for p in journal.check_build(rec)))

    def test_minutes_must_match_times(self):
        with open(RECORDS[0], encoding="utf-8") as f:
            rec = json.load(f)
        rec["timing"]["wall_clock_minutes"] = 74
        self.assertTrue(any("does not match" in p for p in journal.check_build(rec)))


class Capture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name
        with open(os.path.join(self.dir, "go.mod"), "w", encoding="utf-8") as f:
            f.write("module x\nrequire github.com/uppertoe/vps-app-kit v0.14.0\n")

    def tearDown(self):
        self.tmp.cleanup()

    def tool(self, *args, check=True):
        return subprocess.run([sys.executable, TOOL, *args], cwd=self.dir, capture_output=True, text=True, check=check)

    def test_a_build_compiles_with_its_first_failure(self):
        self.tool("start", "--app", "demo", "--round", "9", "--brief", REPO, "--template", "abc1234")
        self.tool("decision", "Nothing leaves the server.", "--hard", "--number", "6")
        r = self.tool("run", "--", sys.executable, "-c",
                      "print('--- FAIL: TestAccessMatrix (0.1s)'); raise SystemExit(1)", check=False)
        self.assertEqual(r.returncode, 1)
        self.tool("why", "TestAccessMatrix", "A partial read a missing field.", "--blame", "app")
        self.tool("run", "--", sys.executable, "-c", "print('--- FAIL: TestAccessMatrix'); raise SystemExit(1)",
                  check=False)
        self.tool("end")
        self.tool("compile")
        with open(os.path.join(self.dir, "build-journal", "record.json"), encoding="utf-8") as f:
            rec = json.load(f)
        self.assertEqual(rec["versions"]["kit"], "v0.14.0")
        self.assertEqual([x["check"] for x in rec["first_failures"]], ["TestAccessMatrix"])
        self.assertEqual(rec["first_failures"][0]["blame"], "app")
        self.assertTrue(rec["decisions"][0]["hard"])

    def test_start_only_once(self):
        self.tool("start", "--app", "demo", "--round", "9", "--brief", REPO)
        r = self.tool("start", "--app", "demo", "--round", "9", "--brief", REPO, check=False)
        self.assertNotEqual(r.returncode, 0)


def transcript_line(mid, model="claude-opus-5-5", ts="2026-12-06T11:10:00.000Z", speed="standard", **usage):
    u = {"input_tokens": 0, "output_tokens": 0, "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0,
         "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 0}, "speed": speed}
    for k, v in usage.items():
        if k in ("ephemeral_5m_input_tokens", "ephemeral_1h_input_tokens"):
            u["cache_creation"][k] = v
        else:
            u[k] = v
    return json.dumps({"timestamp": ts, "type": "assistant", "message": {"id": mid, "model": model, "usage": u}})


class Expenditure(unittest.TestCase):
    """C21: tokens counted from the transcript and priced at the day's published rate.

    The rules are backbar.evidence/1's: missing is never zero, and a value
    that cannot be counted or priced is unknown with a reason."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, *lines, name="t.jsonl"):
        path = os.path.join(self.dir, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        return path

    def record(self):
        with open(RECORDS[0], encoding="utf-8") as f:
            return json.load(f)

    def test_a_response_written_over_several_lines_is_counted_once(self):
        path = self.write(
            json.dumps({"timestamp": "2026-12-06T11:09:00.000Z", "type": "user", "message": {"role": "user", "content": "go"}}),
            transcript_line("m1", output_tokens=10, cache_read_input_tokens=1000),
            transcript_line("m1", output_tokens=40, cache_read_input_tokens=1000),
            transcript_line("m2", input_tokens=5, output_tokens=60, ephemeral_5m_input_tokens=2000,
                            cache_creation_input_tokens=2000, cache_read_input_tokens=3000),
            transcript_line("m3", model="<synthetic>", output_tokens=999),
        )
        x = journal.expenditure_from([journal.count_transcript(path)], journal.load_rates())
        t = x["per_model"]["claude-opus-5-5"]
        self.assertEqual((t["messages"], t["input"], t["output"], t["cache_write_5m"], t["cache_read"]),
                         (2, 5, 100, 2000, 4000))
        self.assertEqual(x["session_day"], "2026-12-06")

    def test_tokens_are_priced_at_the_rate_on_the_day_with_its_source(self):
        path = self.write(transcript_line("m1", input_tokens=1_000_000, output_tokens=1_000_000,
                                          ephemeral_5m_input_tokens=1_000_000, ephemeral_1h_input_tokens=1_000_000,
                                          cache_creation_input_tokens=2_000_000, cache_read_input_tokens=1_000_000))
        x = journal.expenditure_from([journal.count_transcript(path)], journal.load_rates())
        self.assertEqual(x["outcome"], "measured")
        self.assertEqual(x["cost"]["amount"], 4 + 20 + 5 + 8 + 0.2)
        rate = x["cost"]["rates"][0]
        self.assertTrue(rate["source"]["url"].startswith("https://"))
        self.assertTrue(rate["source"]["read_on"])
        self.assertEqual(journal.check_expenditure(x), [])

    def test_a_later_rate_replaces_an_earlier_one_only_from_its_day(self):
        rates = journal.load_rates() + [dict(journal.load_rates()[0], in_effect_from="2027-01-01",
                                             per_million_tokens={k: 1.0 for k in journal.TOKEN_KINDS})]
        self.assertEqual(journal.rate_for(rates, "claude-opus-5-5", "2026-12-06")["in_effect_from"], "2026-11-03")
        self.assertEqual(journal.rate_for(rates, "claude-opus-5-5", "2027-01-02")["in_effect_from"], "2027-01-01")

    def test_no_rate_on_the_day_is_unknown_never_zero(self):
        for line in (transcript_line("m1", model="claude-unpriced-9", output_tokens=50),
                     transcript_line("m1", ts="2026-10-01T00:00:00.000Z", output_tokens=50),
                     transcript_line("m1", speed="fast", output_tokens=50)):
            x = journal.expenditure_from([journal.count_transcript(self.write(line))], journal.load_rates())
            self.assertEqual(x["outcome"], "unknown", line)
            self.assertIsNone(x["cost"])
            self.assertTrue(x["reason"])
            self.assertEqual(x["tokens"]["output"], 50)
            self.assertEqual(journal.check_expenditure(x), [])

    def test_a_transcript_with_no_usage_is_unknown_never_zero(self):
        path = self.write(json.dumps({"timestamp": "2026-12-06T11:09:00.000Z", "type": "user", "message": {"content": "x"}}))
        x = journal.expenditure_from([journal.count_transcript(path)], journal.load_rates())
        self.assertEqual(x["outcome"], "unknown")
        self.assertIsNone(x["tokens"])
        self.assertIsNone(x["cost"])

    def test_the_validator_refuses_zero_or_missing_shown_as_a_value(self):
        good = self.record()["expenditure"]
        self.assertEqual(journal.check_expenditure(good), [])
        cases = {
            "unknown without a reason": {"outcome": "unknown", "reason": "", "tokens": None, "cost": None},
            "unknown with a cost": {"outcome": "unknown", "reason": "x", "tokens": None,
                                    "cost": {"amount": 0, "currency": "USD"}},
            "measured with zero tokens": dict(good, tokens={k: 0 for k in (*journal.TOKEN_KINDS, "messages")}),
            "measured with a zero cost": dict(good, cost=dict(good["cost"], amount=0)),
            "measured without a cost": dict(good, cost=None),
            "measured without tokens": dict(good, tokens=None),
            "a cost that its tokens do not give": dict(good, cost=dict(good["cost"], amount=good["cost"]["amount"] + 1)),
            "a rate without its source": dict(good, cost=dict(good["cost"], rates=[dict(good["cost"]["rates"][0], source={})])),
            "a rate from after the session": dict(good, session_day="2026-01-01"),
            "a negative count": dict(good, tokens=dict(good["tokens"], output=-1)),
            "a count that is not a number": dict(good, tokens=dict(good["tokens"], output="many")),
            "an outcome outside the rules": dict(good, outcome="zero"),
        }
        for name, x in cases.items():
            self.assertTrue(journal.check_expenditure(x), name)

    def test_every_committed_record_has_its_expenditure(self):
        for p in RECORDS:
            with open(p, encoding="utf-8") as f:
                rec = json.load(f)
            self.assertIn(rec["expenditure"]["outcome"], ("measured", "unknown"), p)
            rec.pop("expenditure")
            self.assertIn("missing expenditure", journal.check_build(rec), p)

    def test_a_build_without_a_transcript_compiles_as_unknown(self):
        cap = Capture("test_start_only_once")
        cap.setUp()
        try:
            cap.tool("start", "--app", "demo", "--round", "9", "--brief", REPO)
            cap.tool("end")
            cap.tool("compile")
            with open(os.path.join(cap.dir, "build-journal", "record.json"), encoding="utf-8") as f:
                x = json.load(f)["expenditure"]
            self.assertEqual(x["outcome"], "unknown")
            self.assertEqual(x["reason"], journal.NO_TRANSCRIPT)
            self.assertIsNone(x["cost"])
            cap.tool("cost", "--unknown", "The transcript was not kept.")
            cap.tool("compile")
            with open(os.path.join(cap.dir, "build-journal", "record.json"), encoding="utf-8") as f:
                self.assertEqual(json.load(f)["expenditure"]["reason"], "The transcript was not kept.")
            line = transcript_line("m1", output_tokens=1000)
            with open(os.path.join(cap.dir, "t.jsonl"), "w", encoding="utf-8") as f:
                f.write(line + "\n")
            cap.tool("cost", "t.jsonl")
            cap.tool("compile")
            with open(os.path.join(cap.dir, "build-journal", "record.json"), encoding="utf-8") as f:
                x = json.load(f)["expenditure"]
            self.assertEqual(x["outcome"], "measured")
            self.assertEqual(x["cost"]["amount"], 0.02)
        finally:
            cap.tearDown()

    def test_cost_needs_a_transcript_or_a_reason(self):
        r = subprocess.run([sys.executable, TOOL, "cost"], capture_output=True, text=True, cwd=self.dir)
        self.assertNotEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
