#!/usr/bin/env python3
"""Turn a k6 summary (--summary-export) into a backbar.evidence/1 record.

  to_record.py SUMMARY.json --profile PROFILE.json --id ID --component C \
      --commit SHA --server "Hetzner CX22, 2 vCPU, 4 GB" [--memory-peak-mib N] [--dry-run]

Every figure comes from the summary. A figure the run did not produce (the
server's memory peak unless it is given from the collector's snapshot) is a
measure with the status "not measured", never a zero. The record is checked
with evidence/validate.py before it is printed. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "evidence"))
import validate  # noqa: E402


def metric(summary: dict, name: str) -> dict:
    return summary.get("metrics", {}).get(name, {})


def measure(name, label, unit, value, reason="k6 did not report this figure for the run."):
    if value is None:
        return {"name": name, "label": label, "unit": unit, "value": None, "status": "not measured", "reason": reason}
    return {"name": name, "label": label, "unit": unit, "value": round(float(value), 4), "status": "measured"}


def build(summary: dict, profile: dict, a) -> dict:
    dur = metric(summary, "http_req_duration")
    reqs = metric(summary, "http_reqs")
    failed = metric(summary, "http_req_failed")
    vus = metric(summary, "vus_max")
    checks = metric(summary, "checks")
    conflicts = metric(summary, "booking_conflicts")
    has_bookings = any(m["kind"] == "booking" for m in profile["mix"])
    # In k6's --summary-export, a threshold's value is true when it was
    # crossed; in a handleSummary() document it is {"ok": false}.
    thresholds_crossed = any(
        t is True or (isinstance(t, dict) and t.get("ok") is False)
        for m in summary.get("metrics", {}).values() for t in (m.get("thresholds") or {}).values())
    # k6 always reports its checks; a failed check is a wrong answer.
    correct_failures = checks.get("fails") if checks else None
    # A pass needs evidence: both thresholds reported, at least one request
    # and the response-time quantiles. Anything less is unknown.
    reported = {k for m in summary.get("metrics", {}).values() for k in (m.get("thresholds") or {})}
    wanted = {f"rate<{profile['max_error_share']}", f"p(95)<{profile['p95_limit_ms']}"}
    complete = (wanted <= reported and (reqs.get("count") or 0) > 0
                and all(dur.get(q) is not None for q in ("med", "p(95)", "p(99)")) and correct_failures is not None)
    if thresholds_crossed or (correct_failures or 0) > 0:
        outcome = "fail"
    elif complete:
        outcome = "pass"
    else:
        outcome = "unknown"
    measures = [
        measure("virtual_users", "Concurrent virtual users", "", vus.get("max", vus.get("value"))),
        measure("requests", "Requests made", "", reqs.get("count")),
        measure("requests_per_second", "Requests per second", "per second", reqs.get("rate")),
        measure("p50_ms", "Response time, median", "ms", dur.get("med")),
        measure("p95_ms", "Response time, 95th percentile", "ms", dur.get("p(95)")),
        measure("p99_ms", "Response time, 99th percentile", "ms", dur.get("p(99)")),
        measure("error_share", "Requests that failed", "share", failed.get("value", failed.get("rate"))),
        measure("correctness_failures", "Answers that failed a correctness check", "", correct_failures,
                "k6 did not report its checks for the run."),
        measure("booking_conflicts", "Bookings refused because the boat was taken", "",
                (conflicts.get("count") if conflicts else (0 if has_bookings and complete else None)),
                "The mix made no contended booking." if not has_bookings else "k6 did not report the run's bookings."),
        measure("memory_peak_mib", "Peak memory in use on the server", "MiB", a.memory_peak_mib,
                "The server's memory was not sampled during the run."),
    ]
    mix = ", ".join(f"{m['kind']} {m['app']}{m['path']} ({m['weight']})" for m in profile["mix"])
    method = (f"k6 ramping-vus: {profile['warmup']} warm-up to {profile['virtual_users']} virtual users, held for "
              f"{profile['duration']}, think time {profile['think_seconds'][0]} to {profile['think_seconds'][1]} s. "
              f"A pass needs a failure share under {profile['max_error_share']}, a p95 under {profile['p95_limit_ms']} ms "
              f"and no failed check. "
              f"Mix (weight): {mix}. Server: {a.server}. Script and profile: benchmark/ in the examples repository.")
    started = validate.parse_time(a.started)
    rec = {
        "schema": "backbar.evidence/1", "id": a.id,
        "subject": ("A dry run of the benchmark script against Monitor's public pages, which measures nothing about the club's apps."
                    if a.dry_run else "A load benchmark of the club's apps on a disposable server built like the club's."),
        "source": {"kind": "local-run" if a.dry_run else "drill", "name": "k6", "version": a.k6_version},
        "observed_at": started.isoformat().replace("+00:00", "Z"),
        "scope": {"kind": "server", "name": "a disposable benchmark server" if not a.dry_run else "a development machine",
                  "environment": "local" if a.dry_run else "drill", "traffic": "synthetic"},
        "release": {"component": a.component, "version": None, "commit": a.commit},
        "outcome": outcome, "method": method[:2000], "freshness": {"historical": True},
        "evidence": [{"label": "The k6 summary", "url": a.summary_link} if a.summary_link else
                     {"label": "The k6 summary", "withheld": "kept with the run's artefacts until the launch apps are public"}],
        "topic": "benchmark", "measures": measures,
    }
    if outcome == "unknown":
        rec["reason"] = "The k6 summary lacks a threshold, a request or the response-time quantiles, so the run cannot pass."
    if outcome == "fail":
        rec["counts"] = {"pass": 0, "fail": 1, "error": 0, "not_checked": 0, "not_applicable": 0, "accepted_exception": 0}
    return rec


def main(argv):
    p = argparse.ArgumentParser()
    p.add_argument("summary")
    p.add_argument("--profile", required=True)
    p.add_argument("--id", required=True)
    p.add_argument("--component", required=True)
    p.add_argument("--commit", default=None)
    p.add_argument("--server", required=True)
    p.add_argument("--k6-version", default=None)
    p.add_argument("--memory-peak-mib", type=float, default=None)
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--started", required=True, help="when the run started, RFC 3339 in UTC")
    p.add_argument("--summary-link", default=None, help="the summary's https address, such as its page in the examples repository")
    a = p.parse_args(argv)
    with open(a.summary, encoding="utf-8") as f:
        summary = json.load(f)
    with open(a.profile, encoding="utf-8") as f:
        profile = json.load(f)
    rec = build(summary, profile, a)
    problems = validate.check(rec)
    if problems:
        for pr in problems:
            print(f"{a.id}: {pr}", file=sys.stderr)
        return 1
    print(json.dumps(rec, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
