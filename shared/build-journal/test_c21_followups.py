"""C21 follow-ups: the four low findings of the review of examples #9.

  python3 -m unittest discover -s shared/build-journal -p 'test_*.py'
"""
import copy
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import journal  # noqa: E402
from test_review_c21 import OPUS, P, line  # noqa: E402


class Followups(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, rel, *lines):
        path = os.path.join(self.tmp.name, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        return path

    def spend(self, *paths, rates=None):
        return journal.expenditure_from([journal.count_transcript(p) for p in paths],
                                        journal.load_rates() if rates is None else rates)

    # 1. A positive cost is never written as zero.
    def test_a_positive_cost_is_never_written_as_zero(self):
        for usage in ({"o": 2}, {"r": 1}, {"i": 1}):
            x = self.spend(self.write("t.jsonl", line("m1", **usage)))
            self.assertEqual(x["outcome"], "measured", usage)
            self.assertGreater(x["cost"]["amount"], 0, usage)
            self.assertEqual(journal.check_expenditure(x), [], usage)

    def test_a_normal_cost_keeps_four_decimal_places(self):
        x = self.spend(self.write("t.jsonl", line("m1", o=1_000_000, r=1_234_567)))
        self.assertEqual(x["cost"]["amount"], round(20 + 1_234_567 * 0.2 / 1e6, 4))

    # 2. Fallback keys do not collide across transcripts.
    def test_lines_without_ids_in_two_transcripts_of_one_name_both_count(self):
        a = self.write("one/t.jsonl", line(None, o=100))
        b = self.write("two/t.jsonl", line(None, o=300))
        x = self.spend(a, b)
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (2, 400))

    def test_the_same_transcript_given_twice_counts_once(self):
        a = self.write("one/t.jsonl", line(None, o=100))
        x = self.spend(a, a)
        self.assertEqual((x["tokens"]["messages"], x["tokens"]["output"]), (1, 100))

    # 3. A model missing from rates.json is refused.
    def test_a_measured_record_for_a_model_rates_json_does_not_list_is_refused(self):
        custom = {"model": "claude-test-model", "speed": "standard", "currency": "USD",
                  "per_million_tokens": {k: 1.0 for k in P}, "in_effect_from": "2026-01-01",
                  "source": {"url": "https://example.org/pricing", "read_on": "2026-12-07"}}
        x = self.spend(self.write("t.jsonl", line("m1", model="claude-test-model", o=1_000_000)),
                       rates=journal.load_rates() + [custom])
        self.assertEqual(x["outcome"], "measured")
        self.assertTrue(any("rates.json" in p for p in journal.check_expenditure(x)))
        self.assertEqual(journal.check_expenditure(x, rates=journal.load_rates() + [custom]), [])

    # 4. The rate must be the one in effect on the session day.
    def test_an_older_published_rate_is_refused_after_a_price_change(self):
        old = journal.load_rates()[0]
        new = copy.deepcopy(old)
        new["in_effect_from"] = "2026-12-01"
        new["per_million_tokens"] = {k: v / 2 for k, v in old["per_million_tokens"].items()}
        published = [old, new]
        x = self.spend(self.write("t.jsonl", line("m1", o=1_000_000)), rates=[old])
        self.assertEqual(x["session_day"], "2026-12-06")
        self.assertEqual(journal.check_expenditure(x, rates=[old]), [])
        self.assertTrue(any("in effect" in p for p in journal.check_expenditure(x, rates=published)))
        y = self.spend(self.write("u.jsonl", line("m1", o=1_000_000)), rates=published)
        self.assertEqual(y["cost"]["amount"], 10.0)
        self.assertEqual(journal.check_expenditure(y, rates=published), [])

    # 5. The rate's source says where it was read and that the live page is still to be checked.
    def test_the_opus_rate_names_its_source_and_the_check_still_owed(self):
        r = journal.rate_for(journal.load_rates(), OPUS, "2026-12-06")
        self.assertIn("Anthropic Claude API reference, cached 2026-11-03, checked 2026-12-07", r["source"]["how"])
        self.assertIn("before publication", r["source"]["how"])
        self.assertEqual(r["per_million_tokens"], P)


if __name__ == "__main__":
    unittest.main()
