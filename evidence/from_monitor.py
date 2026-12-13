#!/usr/bin/env python3
"""Project a Monitor snapshot (backbar.monitor.run/1) into evidence records.

The collector's format stays as it is. This reads its assurance index and
run files and writes one backbar.evidence/1 record per suite, so Monitor's
evidence, drill reports and the build journal can be listed together.

  from_monitor.py SNAPSHOT_DIR MONITOR_ORIGIN [ENVIRONMENT]

MONITOR_ORIGIN is the https origin of the Monitor that publishes the
snapshot, used for each record's evidence link. ENVIRONMENT (demo,
production or drill) says what the host is; without it, the collector's
target class decides, and a class this script cannot place is refused.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate  # noqa: E402

RUN_SCHEMA = "backbar.monitor.run/1"


def environment_for(target_class: str) -> str:
    t = target_class.lower()
    if "demo" in t:
        return "demo"
    if "production" in t or "live" in t:
        return "production"
    if "test" in t or "drill" in t:
        return "drill"
    raise ValueError(f"cannot place the target class {target_class!r}; pass ENVIRONMENT")


def outcome_for(run: dict) -> tuple[str, str | None]:
    """The record's outcome from a run, with the reason when there is none."""
    if run.get("outcome") != "completed":
        return "unknown", f"The run did not complete: {run.get('outcome')}."
    c = run["counts"]
    if c["fail"] + c["error"] > 0:
        return "fail", None
    if c["pass"] == 0:
        return "unknown", "The run completed, but no rule or check gave a pass or a fail."
    return "pass", None


def records(snapshot_dir: str, origin: str, environment: str | None = None) -> list[dict]:
    with open(os.path.join(snapshot_dir, "assurance", "index.json"), encoding="utf-8") as f:
        index = json.load(f)
    if index.get("schema") != RUN_SCHEMA:
        raise ValueError(f"the index is not {RUN_SCHEMA}")
    out = []
    for e in index["suites"]:
        if environment:
            env = environment
        elif e.get("target_class"):
            env = environment_for(e["target_class"])
        else:
            raise ValueError(f"the suite {e['suite']} names no target class; pass ENVIRONMENT")
        base = {
            "schema": validate.SCHEMA,
            "subject": f"{e['title']} on the {e['target_class'] or env + ' host'}.",
            "scope": {"kind": "host", "name": e["suite"], "environment": env, "traffic": "none"},
            "freshness": {"limit_seconds": max(60, int(e["expected_every_seconds"]))},
        }
        ls = e.get("last_success")
        if not ls:
            rec = dict(base, id=f"monitor.{e['suite']}.not-checked",
                       source={"kind": "host", "name": e["suite"], "version": None},
                       observed_at=None,
                       release={"component": "machine", "version": None, "commit": None},
                       outcome="not_checked",
                       reason="The collector has no completed run of this suite.",
                       method="The host collector looked for this suite's results and found none.",
                       evidence=[{"label": "Monitor's assurance page", "url": f"{origin}/monitor/assurance/"}])
            out.append(rec)
            continue
        with open(os.path.join(snapshot_dir, ls["path"]), encoding="utf-8") as f:
            run = json.load(f)
        outcome, reason = outcome_for(run)
        comp = run.get("component") or {}
        rec = dict(base,
                   id=f"monitor.{run['run_id'].lower()}",
                   source={"kind": "host", "name": run["tool"]["name"], "version": run["tool"].get("version")},
                   observed_at=run["completed"],
                   release={"component": comp.get("name") or "machine", "version": None,
                            "commit": comp.get("commit"), "image_digest": comp.get("image_digest")},
                   outcome=outcome,
                   method=f"The host ran {run['tool']['name']} and the collector published the result as run {run['run_id']}.",
                   evidence=[{"label": "The run in Monitor",
                              "url": f"{origin}/monitor/assurance/{run['suite']}/{run['run_id']}/",
                              "sha256": run["source_sha256"]}])
        if reason:
            rec["reason"] = reason
        else:
            rec["counts"] = run["counts"]
        if run.get("deployed_match") is False:
            rec["excerpt"] = "The host's configuration changed after this run began, so the run may not describe the host as it is now."
        out.append(rec)
    return out


def main(argv: list[str]) -> int:
    if len(argv) not in (2, 3) or not argv[1].startswith("https://"):
        print(__doc__.strip())
        return 2
    recs = records(argv[0], argv[1].rstrip("/"), argv[2] if len(argv) == 3 else None)
    bad = 0
    for r in recs:
        for p in validate.check(r):
            print(f"{r['id']}: {p}", file=sys.stderr)
            bad += 1
    print(json.dumps({"records": recs}, indent=2))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
