"""Tests for the Observatory additions: topic, category, measures and
backbar.cost/1. python3 -m unittest evidence/test_observatory.py"""
import copy
import datetime as dt
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate as v  # noqa: E402
from test_validate import GOOD, NOW, rec  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DENY = ["Denied Name Ltd"]

COST = {
    "schema": "backbar.cost/1", "id": "cost-2026-12-ordinary-vps", "period": "2026-12",
    "line": "vps", "ledger": "ordinary", "subject": "The club's server for the month.",
    "status": "recorded", "amount": 4.5, "currency": "USD", "basis": "invoice",
    "observed_at": "2026-12-05T00:00:00Z", "source": {"kind": "invoice", "name": "the provider"},
    "method": "The monthly invoice line.", "evidence": [{"label": "Invoice", "withheld": "an account document"}],
    "freshness": {"historical": True},
}


def cost(**kw):
    r = copy.deepcopy(COST)
    r.update(kw)
    return r


def probs(r):
    return v.check(r, now=NOW, denylist=DENY)


class Measures(unittest.TestCase):
    def m(self, **kw):
        base = {"name": "p95_ms", "label": "p95 latency", "unit": "ms", "value": 84, "status": "measured"}
        base.update(kw)
        return rec(topic="benchmark", measures=[base])

    def test_measured(self):
        self.assertEqual(probs(self.m()), [])

    def test_null_is_not_measured_with_reason(self):
        self.assertTrue(any("no number" in p for p in probs(self.m(value=None))))
        self.assertTrue(any("needs a reason" in p for p in probs(self.m(value=None, status="not measured"))))
        self.assertEqual(probs(self.m(value=None, status="not measured", reason="k6 did not report it.")), [])

    def test_a_gap_never_carries_a_stand_in(self):
        r = self.m(value=0, status="not measured", reason="k6 did not report it.")
        self.assertTrue(any("never a stand-in" in p for p in probs(r)))

    def test_bool_is_not_a_number(self):
        self.assertTrue(any("no number" in p for p in probs(self.m(value=True))))

    def test_duplicate_and_unknown(self):
        r = self.m()
        r["measures"].append(dict(r["measures"][0]))
        r["measures"][0]["colour"] = "green"
        out = probs(r)
        self.assertTrue(any("used twice" in p for p in out))
        self.assertTrue(any("unknown field colour" in p for p in out))


class Topics(unittest.TestCase):
    def test_security_needs_a_category(self):
        self.assertTrue(any("eight categories" in p for p in probs(rec(topic="security"))))
        self.assertEqual(probs(rec(topic="security", category="supply-chain")), [])
        self.assertTrue(any("category must be" in p for p in probs(rec(topic="security", category="overall"))))

    def test_drill_is_recovery(self):
        self.assertEqual(probs(rec(topic="drill")), [])
        self.assertTrue(any("recovery claim" in p for p in probs(rec(topic="drill", category="secrets"))))

    def test_external_source(self):
        r = rec(topic="availability", source={"kind": "external", "name": "an independent availability checker"})
        self.assertEqual(probs(r), [])


class Costs(unittest.TestCase):
    def test_recorded(self):
        self.assertEqual(probs(COST), [])

    def test_not_recorded_is_null_never_zero(self):
        r = cost(status="not recorded", amount=0, currency=None, basis="not recorded",
                 observed_at=None, reason="The owner has not supplied it.")
        self.assertTrue(any("never zero" in p for p in probs(r)))
        r["amount"] = None
        self.assertEqual(probs(r), [])

    def test_not_recorded_needs_reason(self):
        r = cost(status="not recorded", amount=None, currency=None, basis="not recorded", observed_at=None)
        self.assertTrue(any("needs a reason" in p for p in probs(r)))

    def test_recorded_needs_amount_currency_and_time(self):
        self.assertTrue(any("amount of zero or more" in p for p in probs(cost(amount=None))))
        self.assertTrue(any("amount of zero or more" in p for p in probs(cost(amount=-1))))
        self.assertTrue(any("currency" in p for p in probs(cost(currency="usd"))))
        self.assertTrue(any("observed_at" in p for p in probs(cost(observed_at=None))))

    def test_no_cost_only_for_backbar(self):
        self.assertTrue(any("no cost is only" in p for p in probs(cost(basis="no cost", amount=0))))
        ok = cost(line="backbar", basis="no cost", amount=0, source={"kind": "licence", "name": "MIT"})
        self.assertEqual(probs(ok), [])
        mon = cost(line="monitoring", basis="no cost", amount=0, source={"kind": "none", "name": "hardware owned"})
        self.assertEqual(probs(mon), [])
        # Not for another line, not with another source, and never above zero.
        for bad in (cost(line="vps", basis="no cost", amount=0, source={"kind": "none", "name": "x"}),
                    cost(line="monitoring", basis="no cost", amount=0, source={"kind": "licence", "name": "x"}),
                    cost(line="backbar", basis="no cost", amount=0, source={"kind": "none", "name": "x"}),
                    cost(line="monitoring", basis="no cost", amount=1, source={"kind": "none", "name": "x"})):
            self.assertTrue(any("no cost is only" in p for p in probs(bad)), bad)

    def test_amortised_from_billing_or_registrar(self):
        for kind in ("provider-billing", "registrar", "invoice"):
            r = cost(basis="amortised", source={"kind": kind, "name": "an account page"})
            self.assertEqual(probs(r), [], kind)
        r = cost(basis="amortised", source={"kind": "price-list", "name": "x"},
                 evidence=[{"label": "Page", "url": "https://example.org/p"}])
        self.assertTrue(any("has the source kind" in p for p in probs(r)))

    def test_period_line_ledger(self):
        out = probs(cost(period="2026-13", line="coffee", ledger="test"))
        self.assertEqual(len([p for p in out if "must be" in p]), 3)

    def test_leak_check_applies(self):
        self.assertTrue(any("deny list" in p for p in probs(cost(subject="Paid by Denied Name Ltd."))))

    def test_changed_amount_needs_correction(self):
        new = cost(amount=5.0)
        self.assertTrue(any("without a correction" in p for p in v.collection_problems([new], [COST])))
        new["corrections"] = [{"at": "2026-12-07", "field": "amount", "was": 4.5, "now": 5.0,
                               "because": "The invoice had a late adjustment."}]
        self.assertEqual(v.collection_problems([new], [COST]), [])


class NewBases(unittest.TestCase):
    def test_list_price_cites_its_page(self):
        r = cost(basis="list-price", source={"kind": "price-list", "name": "the provider's price page"},
                 evidence=[{"label": "Price page", "url": "https://example.org/pricing"}])
        self.assertEqual(probs(r), [])
        r["evidence"] = [{"label": "Price page", "withheld": "not public"}]
        self.assertTrue(any("cites the https page" in p for p in probs(r)))
        r = cost(basis="list-price", evidence=[{"label": "Price page", "url": "https://example.org/pricing"}])
        self.assertTrue(any("price-list" in p for p in probs(r)))

    def test_billing_comes_from_billing_or_a_ledger(self):
        ok = cost(basis="billing", source={"kind": "ledger", "name": "the drill spend ledger"})
        self.assertEqual(probs(ok), [])
        bad = cost(basis="billing", source={"kind": "invoice", "name": "x"})
        self.assertTrue(any("has the source kind provider-billing or ledger" in p for p in probs(bad)))


class Totals(unittest.TestCase):
    def test_total_only_when_every_line_recorded(self):
        a = cost(id="a1")
        b = cost(id="b1", line="email", status="not recorded", amount=None, currency=None,
                 basis="not recorded", observed_at=None, reason="Not supplied yet.")
        t = v.month_total([a, b], "2026-12", "ordinary")
        self.assertIsNone(t["total"])
        self.assertEqual(t["missing"], ["b1"])

    def test_no_total_across_currencies(self):
        t = v.month_total([cost(id="a1"), cost(id="b1", line="email", currency="EUR")], "2026-12", "ordinary")
        self.assertIsNone(t["total"])
        self.assertEqual(t["currencies"], ["EUR", "USD"])

    def test_ledgers_stay_apart(self):
        t = v.month_total([cost(id="a1"), cost(id="d1", ledger="demonstration", amount=9)], "2026-12", "ordinary")
        self.assertEqual((t["total"], t["lines"]), (4.5, 1))

    def test_superseded_line_not_counted(self):
        t = v.month_total([cost(id="a1"), cost(id="a2", amount=5, supersedes="a1")], "2026-12", "ordinary")
        self.assertEqual(t["total"], 5)

    def test_repeated_line_not_totalled_and_refused(self):
        a, b = cost(id="a1"), cost(id="b1")
        self.assertIsNone(v.month_total([a, b], "2026-12", "ordinary")["total"])
        self.assertTrue(any("repeats the vps line" in p for p in v.collection_problems([a, b])))
        b["supersedes"] = "a1"
        self.assertEqual(v.collection_problems([a, b]), [])
        self.assertEqual(v.month_total([a, b], "2026-12", "ordinary")["total"], 4.5)

    def test_index_is_reserved(self):
        self.assertTrue(any("index" in p for p in probs(cost(id="index"))))
        self.assertTrue(any("reserved" in p for p in probs(rec(id="index"))))

    def test_empty_month(self):
        self.assertEqual(v.month_total([], "2026-12", "ordinary")["reason"], "no lines")


class FirstLedger(unittest.TestCase):
    def test_december_ledger_is_valid_and_honest(self):
        with open(os.path.join(HERE, "..", "costs", "2026-12.json"), encoding="utf-8") as f:
            recs = v.records_in(json.load(f))
        self.assertTrue(recs)
        later = dt.datetime(2026, 12, 9, tzinfo=dt.timezone.utc)
        for r in recs:
            self.assertEqual(v.check(r, now=later, denylist=DENY), [], r["id"])
            if r["status"] == "not recorded":
                self.assertIsNone(r["amount"])
                self.assertTrue(r["reason"])
            else:
                self.assertNotEqual(r["basis"], "invoice", "no December line has an invoice yet")
        self.assertIsNone(v.month_total(recs, "2026-12", "ordinary")["total"])
        # The month has not ended, so even a fully recorded ledger has no total.
        self.assertEqual(v.month_total(recs, "2026-12", "demonstration", now=later)["reason"],
                         "the month has not ended")
        self.assertEqual(v.month_total(recs, "2026-12", "demonstration",
                                       now=dt.datetime(2027, 1, 1, tzinfo=dt.timezone.utc))["total"], 0.81)


class BasisSources(unittest.TestCase):
    def test_every_basis_needs_its_own_source(self):
        for basis, kind in (("invoice", "price-list"), ("invoice", "ledger"), ("usage", "price-list"),
                            ("amortised", "price-list"), ("billing", "invoice"), ("list-price", "registrar")):
            r = cost(basis=basis, source={"kind": kind, "name": "x"},
                     evidence=[{"label": "Page", "url": "https://example.org/p"}])
            self.assertTrue(any("has the source kind" in p for p in probs(r)), (basis, kind))


if __name__ == "__main__":
    unittest.main()
