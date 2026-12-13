"""Independent review tests for C21 (AI expenditure), written from the design.

python3 -m unittest discover -s shared/build-journal -p 'test_*.py'

The design: count each session's tokens from its transcript, each response
once; price them at the published rate for the model on the day the session
ran, with its source; record anything that cannot be counted or priced as
unknown with a reason, never as zero; leak nothing private; keep the committed
records valid. Prices here are worked out by hand from rates.json, not with
journal.price, so the arithmetic is checked independently.
"""
import copy
import glob
import hashlib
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
OPUS = "claude-opus-5-5"
# Published Opus 5.5 standard rates, USD per million tokens (checked against the
# Claude API reference, model table cached 2026-11-03).
P = {"input": 4.0, "output": 20.0, "cache_write_5m": 5.0, "cache_write_1h": 8.0, "cache_read": 0.2}


def line(mid, model=OPUS, ts="2026-12-06T11:10:00.000Z", speed="standard", request=None, breakdown=True, **u):
    usage = {"input_tokens": u.get("i", 0), "output_tokens": u.get("o", 0),
             "cache_creation_input_tokens": u.get("w5", 0) + u.get("w1", 0),
             "cache_read_input_tokens": u.get("r", 0), "speed": speed}
    if breakdown:
        usage["cache_creation"] = {"ephemeral_5m_input_tokens": u.get("w5", 0),
                                   "ephemeral_1h_input_tokens": u.get("w1", 0)}
    msg = {"model": model, "usage": usage, "role": "assistant"}
    if mid is not None:
        msg["id"] = mid
    d = {"timestamp": ts, "type": "assistant", "message": msg}
    if request:
        d["requestId"] = request
    return json.dumps(d)


def hand_price(t):
    return sum(t[k] * P[k] for k in P) / 1_000_000


class Base(unittest.TestCase):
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

    def spend(self, *paths, rates=None):
        return journal.expenditure_from([journal.count_transcript(p) for p in paths],
                                        rates if rates is not None else journal.load_rates())

    def record(self):
        with open(RECORDS[0], encoding="utf-8") as f:
            return json.load(f)

    def tool(self, *args):
        return subprocess.run([sys.executable, TOOL, *args], cwd=self.dir, capture_output=True, text=True)


class Counting(Base):
    def test_streamed_lines_of_one_response_count_once_using_the_final_usage(self):
        x = self.spend(self.write(line("m1", i=5, o=1), line("m1", i=5, o=40), line("m1", i=5, o=90)))
        self.assertEqual(x["outcome"], "measured")
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"], x["tokens"]["input"]), (1, 90, 5))

    def test_distinct_responses_without_ids_are_each_counted(self):
        x = self.spend(self.write(line(None, i=1, o=10), line(None, i=1, o=20)))
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (2, 30))

    def test_lines_without_message_id_share_a_request_id_and_count_once(self):
        x = self.spend(self.write(line(None, request="req_1", o=10), line(None, request="req_1", o=25)))
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (1, 25))

    def test_synthetic_and_non_model_lines_are_ignored(self):
        p = self.write(
            json.dumps({"type": "user", "timestamp": "2026-12-06T11:00:00Z", "message": {"role": "user", "content": "hi"}}),
            json.dumps({"type": "summary", "summary": "x"}),
            line("s1", model="<synthetic>", o=999_999),
            json.dumps({"type": "assistant", "message": {"id": "nousage", "model": OPUS}}),
            line("m1", i=3, o=7))
        x = self.spend(p)
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (1, 7))
        self.assertEqual(list(x["per_model"]), [OPUS])

    def test_one_hour_cache_writes_are_priced_at_the_one_hour_rate(self):
        x = self.spend(self.write(line("m1", w5=1_000_000, w1=1_000_000)))
        self.assertEqual(x["tokens"]["cache_write_5m"], 1_000_000)
        self.assertEqual(x["tokens"]["cache_write_1h"], 1_000_000)
        self.assertAlmostEqual(x["cost"]["amount"], 13.00, places=2)

    def test_cache_writes_without_a_breakdown_are_kept(self):
        x = self.spend(self.write(line("m1", breakdown=False, w5=2_000_000, o=1)))
        self.assertEqual(x["tokens"]["cache_write_5m"] + x["tokens"]["cache_write_1h"], 2_000_000)

    def test_cost_matches_hand_arithmetic(self):
        t = {"input": 1234, "output": 56789, "cache_write_5m": 345678, "cache_write_1h": 9876, "cache_read": 4_567_890}
        x = self.spend(self.write(line("a", i=1000, o=50000, w5=300000, w1=9876, r=4_000_000),
                                  line("b", i=234, o=6789, w5=45678, r=567_890)))
        self.assertEqual({k: x["tokens"][k] for k in t}, t)
        self.assertAlmostEqual(x["cost"]["amount"], round(hand_price(t), 2), places=2)

    def test_a_tiny_measured_session_is_not_written_as_zero_and_passes_its_check(self):
        # 10 output tokens cost USD 0.0002; rounding to cents must not record 0.
        x = self.spend(self.write(line("m1", o=10)))
        if x["outcome"] == "measured":
            self.assertGreater(x["cost"]["amount"], 0)
        self.assertEqual(journal.check_expenditure(x), [])

    def test_mixed_models_are_each_priced_at_their_own_rate(self):
        rates = journal.load_rates() + [{
            "model": "claude-test-model", "speed": "standard", "currency": "USD",
            "per_million_tokens": {"input": 1.0, "output": 1.0, "cache_write_5m": 1.0, "cache_write_1h": 1.0,
                                   "cache_read": 1.0},
            "in_effect_from": "2026-01-01",
            "source": {"url": "https://example.org/pricing", "read_on": "2026-12-07"}}]
        x = self.spend(self.write(line("a", o=1_000_000), line("b", model="claude-test-model", o=1_000_000)),
                       rates=rates)
        self.assertEqual(x["outcome"], "measured")
        self.assertAlmostEqual(x["cost"]["amount"], 21.00, places=2)
        self.assertEqual(set(x["per_model"]), {OPUS, "claude-test-model"})
        # Follow-up 3: a model rates.json does not list is refused unless the
        # check is given the same rates.
        self.assertEqual(journal.check_expenditure(x, rates=rates), [])

    def test_a_response_repeated_in_a_second_transcript_counts_once(self):
        # A resumed session's transcript can repeat responses from the first.
        a = self.write(line("m1", o=100), line("m2", o=200), name="a.jsonl")
        b = self.write(line("m2", o=200), line("m3", o=300), name="b.jsonl")
        x = self.spend(a, b)
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (3, 600))

    def test_two_transcripts_on_one_model_keep_both_in_per_model(self):
        a = self.write(line("m1", o=1_000_000), name="a.jsonl")
        b = self.write(line("m2", o=1_000_000), name="b.jsonl")
        x = self.spend(a, b)
        self.assertEqual(x["per_model"][OPUS]["output"], x["tokens"]["output"])
        self.assertEqual(journal.check_expenditure(x), [], "the tool's own output must pass its own check")

    def test_a_malformed_line_is_reported_not_a_traceback(self):
        p = self.write(line("m1", o=10), '{"type": "assistant", "message": {"id": "m2", "usa')
        self.tool("start", "--app", "demo", "--round", "1", "--brief", REPO)
        r = self.tool("cost", p)
        self.assertNotIn("Traceback", r.stderr)


class Unknown(Base):
    def assertUnknown(self, x, keep_tokens=True):
        self.assertEqual(x["outcome"], "unknown")
        self.assertTrue(x["reason"].strip())
        self.assertIsNone(x["cost"])
        if keep_tokens:
            self.assertIsNotNone(x["tokens"])
        self.assertEqual(journal.check_expenditure(x), [])

    def test_unknown_model_is_unknown_with_tokens_kept(self):
        self.assertUnknown(self.spend(self.write(line("m1", model="claude-unknown-9", o=10))))

    def test_one_unpriced_model_among_priced_ones_makes_the_whole_unknown(self):
        x = self.spend(self.write(line("a", o=10), line("b", model="claude-unknown-9", o=10)))
        self.assertUnknown(x)
        self.assertEqual(x["tokens"]["output"], 20)

    def test_a_day_before_any_rate_is_unknown(self):
        self.assertUnknown(self.spend(self.write(line("m1", ts="2026-11-02T23:59:59Z", o=10))))

    def test_fast_speed_is_unknown_not_priced_at_standard(self):
        self.assertUnknown(self.spend(self.write(line("m1", speed="fast", o=1000))))

    def test_all_zero_usage_is_unknown_never_zero(self):
        self.assertUnknown(self.spend(self.write(line("m1"), line("m2"))), keep_tokens=False)

    def test_an_empty_transcript_is_unknown(self):
        self.assertUnknown(self.spend(self.write("")), keep_tokens=False)

    def test_midnight_on_one_rate_is_priced_from_the_first_day(self):
        x = self.spend(self.write(line("a", ts="2026-12-05T23:50:00Z", o=1_000_000),
                                  line("b", ts="2026-12-06T00:10:00Z", o=1_000_000)))
        self.assertEqual(x["outcome"], "measured")
        self.assertEqual(x["session_day"], "2026-12-05")
        self.assertAlmostEqual(x["cost"]["amount"], 40.00, places=2)

    def test_a_change_of_price_during_the_session_is_unknown(self):
        rates = journal.load_rates()
        later = copy.deepcopy(rates[0])
        later["in_effect_from"] = "2026-12-06"
        later["per_million_tokens"]["output"] = 10.0
        x = self.spend(self.write(line("a", ts="2026-12-05T23:50:00Z", o=10),
                                  line("b", ts="2026-12-06T00:10:00Z", o=10)), rates=rates + [later])
        self.assertUnknown(x)

    def test_cli_unknown_needs_a_reason_and_compiles_with_no_cost(self):
        self.tool("start", "--app", "demo", "--round", "1", "--brief", REPO)
        self.assertNotEqual(self.tool("cost").returncode, 0)
        self.assertNotEqual(self.tool("cost", "--unknown", "x", self.write(line("m", o=1))).returncode, 0)
        self.assertEqual(self.tool("cost", "--unknown", "The transcript was not kept.").returncode, 0)
        self.tool("end")
        self.tool("compile")
        with open(os.path.join(self.dir, "build-journal", "record.json"), encoding="utf-8") as f:
            x = json.load(f)["expenditure"]
        self.assertEqual((x["outcome"], x["reason"], x["cost"]), ("unknown", "The transcript was not kept.", None))

    def test_no_cost_event_compiles_as_unknown(self):
        self.tool("start", "--app", "demo", "--round", "1", "--brief", REPO)
        self.tool("end")
        self.tool("compile")
        with open(os.path.join(self.dir, "build-journal", "record.json"), encoding="utf-8") as f:
            x = json.load(f)["expenditure"]
        self.assertEqual(x["outcome"], "unknown")
        self.assertIsNone(x["tokens"])
        self.assertIsNone(x["cost"])


class Validator(Base):
    def measured(self):
        return self.record()["expenditure"]

    def refused(self, x):
        rec = self.record()
        rec["expenditure"] = x
        return journal.check_build(rec)

    def test_a_record_without_expenditure_is_refused(self):
        rec = self.record()
        del rec["expenditure"]
        self.assertIn("missing expenditure", journal.check_build(rec))

    def test_null_or_unrecognised_expenditure_is_refused(self):
        self.assertTrue(self.refused(None))
        self.assertTrue(self.refused({"outcome": "zero"}))

    def test_unknown_with_a_zero_cost_or_amount_is_refused(self):
        for cost in (0, 0.0, {"amount": 0, "currency": "USD"}, {}):
            self.assertTrue(self.refused({"outcome": "unknown", "reason": "r", "tokens": None, "cost": cost}), cost)

    def test_unknown_with_all_zero_tokens_is_refused(self):
        z = {k: 0 for k in (*journal.TOKEN_KINDS, "messages")}
        self.assertTrue(self.refused({"outcome": "unknown", "reason": "r", "tokens": z, "cost": None}))

    def test_unknown_without_a_reason_is_refused(self):
        for reason in (None, "", "   "):
            self.assertTrue(self.refused({"outcome": "unknown", "reason": reason, "tokens": None, "cost": None}))

    def test_negative_fractional_or_textual_counts_are_refused(self):
        for bad in (-1, 1.5, "100", None, True):
            x = self.measured()
            x["tokens"]["output"] = bad
            self.assertTrue(self.refused(x), bad)

    def test_negative_counts_in_per_model_are_refused(self):
        x = self.measured()
        x["per_model"][OPUS]["input"] = -176
        x["cost"]["amount"] = round(hand_price(x["per_model"][OPUS]), 2)
        self.assertTrue(self.refused(x))

    def test_a_cost_that_disagrees_with_its_tokens_is_refused(self):
        x = self.measured()
        x["cost"]["amount"] = round(x["cost"]["amount"] * 2, 2)
        self.assertTrue(self.refused(x))

    def test_totals_that_disagree_with_per_model_are_refused(self):
        x = self.measured()
        x["tokens"]["output"] *= 10
        self.assertTrue(self.refused(x))

    def test_measured_with_zero_cost_is_refused(self):
        x = self.measured()
        x["cost"]["amount"] = 0
        self.assertTrue(self.refused(x))

    def test_measured_without_tokens_or_transcripts_is_refused(self):
        x = self.measured()
        x["tokens"] = None
        self.assertTrue(self.refused(x))
        x = self.measured()
        x["source"]["transcripts"] = []
        self.assertTrue(self.refused(x))

    def test_a_rate_without_its_source_is_refused(self):
        for mutate in (lambda s: s.pop("url"), lambda s: s.pop("read_on"),
                       lambda s: s.__setitem__("url", "http://example.org/pricing")):
            x = self.measured()
            mutate(x["cost"]["rates"][0]["source"])
            self.assertTrue(self.refused(x))
        x = self.measured()
        del x["cost"]["rates"][0]["source"]
        self.assertTrue(self.refused(x))
        x = self.measured()
        x["cost"]["rates"] = []
        self.assertTrue(self.refused(x))

    def test_a_rate_that_began_after_the_session_is_refused(self):
        x = self.measured()
        x["cost"]["rates"][0]["in_effect_from"] = "2026-12-31"
        self.assertTrue(self.refused(x))

    def test_measured_without_the_session_day_is_refused(self):
        x = self.measured()
        del x["session_day"]
        self.assertTrue(self.refused(x))

    def test_a_rate_not_published_in_rates_json_is_refused(self):
        x = self.measured()
        x["cost"]["rates"][0]["per_million_tokens"] = {k: v / 2 for k, v in P.items()}
        x["cost"]["amount"] = round(hand_price(x["per_model"][OPUS]) / 2, 2)
        self.assertTrue(self.refused(x))


class Privacy(Base):
    def test_the_transcript_path_never_reaches_the_record(self):
        home = os.path.join(self.dir, "Users", "zq-reviewer-user", ".claude", "projects", "x")
        os.makedirs(home)
        p = os.path.join(home, "session.jsonl")
        with open(p, "w", encoding="utf-8") as f:
            f.write(line("m1", o=10) + "\n")
        rec_path = os.path.join(self.dir, "round-1.json")
        with open(rec_path, "w", encoding="utf-8") as f:
            json.dump(self.record(), f)
        r = self.tool("cost", "--record", rec_path, p)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(rec_path, encoding="utf-8") as f:
            text = f.read()
        self.assertNotIn(self.dir, text)
        self.assertNotIn("/Users/", text)
        self.assertNotIn("zq-reviewer-user", text)
        self.assertEqual(json.loads(text)["expenditure"]["source"]["transcripts"][0]["name"], "session.jsonl")

    def test_a_private_detail_in_an_unknown_reason_is_refused(self):
        rec = self.record()
        for reason in ("The transcript at /Users/someone/.claude/x.jsonl was lost.",
                       "Ask someone@example.com for it.", "It was on 203.0.113.7."):
            rec["expenditure"] = {"outcome": "unknown", "reason": reason, "tokens": None, "cost": None, "source": None}
            self.assertTrue(journal.check_build(rec), reason)


class Committed(unittest.TestCase):
    def test_every_record_is_valid_and_its_cost_matches_hand_arithmetic(self):
        rates = journal.load_rates()
        for p in RECORDS:
            with open(p, encoding="utf-8") as f:
                rec = json.load(f)
            self.assertEqual(journal.check_build(rec), [], p)
            x = rec["expenditure"]
            if x["outcome"] != "measured":
                continue
            self.assertEqual(sum(t["messages"] for t in x["per_model"].values()), x["tokens"]["messages"], p)
            for k in journal.TOKEN_KINDS:
                self.assertEqual(sum(t[k] for t in x["per_model"].values()), x["tokens"][k], p)
            self.assertAlmostEqual(x["cost"]["amount"], round(hand_price(x["tokens"]), 2), places=2, msg=p)
            for r in x["cost"]["rates"]:
                self.assertIn(r, rates, p)

    def test_records_reproduce_from_their_transcripts_when_available(self):
        root = os.path.expanduser("~/.claude/projects")
        found = 0
        for p in RECORDS:
            with open(p, encoding="utf-8") as f:
                x = json.load(f)["expenditure"]
            if x["outcome"] != "measured":
                continue
            paths = []
            for t in x["source"]["transcripts"]:
                for c in glob.glob(os.path.join(root, "**", t["name"]), recursive=True):
                    with open(c, "rb") as f:
                        if hashlib.sha256(f.read()).hexdigest() == t["sha256"]:
                            paths.append(c)
                            break
            if len(paths) != len(x["source"]["transcripts"]):
                continue
            found += 1
            y = journal.expenditure_from([journal.count_transcript(c) for c in paths], journal.load_rates())
            self.assertEqual(y["tokens"], x["tokens"], p)
            self.assertEqual(y["per_model"], x["per_model"], p)
            self.assertEqual(y["cost"]["amount"], x["cost"]["amount"], p)
            self.assertEqual(y["session_day"], x["session_day"], p)
        if not found:
            self.skipTest("no committed record's transcript is on this computer")


if __name__ == "__main__":
    unittest.main()
