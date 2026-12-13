#!/usr/bin/env python3
"""The build journal: record an app's build as it happens.

A builder runs these from the app's folder. Every entry is stamped with the
time in UTC and appended to build-journal/events.jsonl, which is committed
with the app. Nothing is written from memory at the end.

  journal.py start --app requests --round 6 --brief ../examples/requests [--template SHA] [--model ID]
  journal.py run -- make ci           run a command; its result and failures are recorded
  journal.py why CHECK "reason" [--blame app|test|platform|brief]
  journal.py decision "text" [--hard] [--number N]
  journal.py stop "text"              a place the build needed a person and stopped
  journal.py mistake "text" --caught-by kitlint
  journal.py gap "text" --belongs platform|brief
  journal.py notdone "text"
  journal.py end [--status completed|incomplete]
  journal.py compile                  write build-journal/record.json and check it

After the build, the coordinator adds what only hindsight knows:

  journal.py improve FINDING "text" --belongs platform --pr URL [--pr URL]
  journal.py link source|tests|access_matrix|handover_declaration|deploy_evidence (--url URL | --withheld WHY)
  journal.py retime TRANSCRIPT.jsonl  compare the times with the session transcript
  journal.py cost TRANSCRIPT.jsonl [...]  count the session's tokens and price them
  journal.py cost --unknown "why"     record that the tokens cannot be counted
  journal.py cost --record sessions/<app>/round-<n>.json (TRANSCRIPT ... | --unknown "why")
                                      the same, written into a back-filled record

  journal.py check RECORD.json        validate a build record (backbar.build/1)
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "evidence"))
import validate  # noqa: E402

BUILD_SCHEMA = "backbar.build/1"
DIR = "build-journal"
EVENTS = os.path.join(DIR, "events.jsonl")
LINK_KINDS = ("source", "tests", "access_matrix", "handover_declaration", "deploy_evidence")
BLAMES = ("app", "test", "platform", "brief", "unknown")
RATES = os.path.join(HERE, "rates.json")
TOKEN_KINDS = ("input", "output", "cache_write_5m", "cache_write_1h", "cache_read")
NO_TRANSCRIPT = "No session transcript has been counted for this build."

# What a failed run's output is searched for. Each pattern names a check.
FAILURE_PATTERNS = [
    (re.compile(r"^\s*--- FAIL: (\S+)", re.M), lambda m: m.group(1)),
    (re.compile(r"^FAIL\s+(\S+)\s", re.M), lambda m: "go test " + m.group(1)),
    (re.compile(r"kitmutate.*MISSED|MISSED.*kitmutate|^\s*MISSED\b", re.M), lambda m: "kitmutate"),
    (re.compile(r"^kitlint: .*(?:warning|refused|error)", re.M | re.I), lambda m: "kitlint"),
    (re.compile(r"leaks found: [1-9]", re.M), lambda m: "gitleaks"),
    (re.compile(r"make: \*\*\* \[([^\]]+)\] Error", re.M), lambda m: "make " + m.group(1)),
    (re.compile(r"^Traceback \(most recent call last\)", re.M), lambda m: "python"),
]


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def append(kind: str, **data) -> dict:
    os.makedirs(DIR, exist_ok=True)
    ev = {"at": now(), "kind": kind, **data}
    with open(EVENTS, "a", encoding="utf-8") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    return ev


def events() -> list[dict]:
    try:
        with open(EVENTS, encoding="utf-8") as f:
            return [json.loads(ln) for ln in f if ln.strip()]
    except FileNotFoundError:
        sys.exit("No journal here. Start one with: journal.py start --app NAME --round N --brief PATH")


def git(path: str, *args: str) -> str | None:
    try:
        return subprocess.run(["git", "-C", path, *args], capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def kit_version() -> str | None:
    try:
        with open("go.mod", encoding="utf-8") as f:
            m = re.search(r"vps-app-kit\s+(v\S+)", f.read())
            return m.group(1) if m else None
    except OSError:
        return None


def failures_in(output: str) -> list[str]:
    found = []
    for rx, name in FAILURE_PATTERNS:
        for m in rx.finditer(output):
            n = name(m)
            if n not in found:
                found.append(n)
    return found


# ---- commands a builder runs -------------------------------------------------

def cmd_start(a):
    if os.path.exists(EVENTS):
        sys.exit("This folder already has a journal; a build is started once.")
    brief_commit = git(a.brief, "rev-parse", "--short=12", "HEAD")
    append("start", app=a.app, round=a.round, brief=os.path.basename(os.path.normpath(a.brief)) + "/",
           brief_commit=brief_commit, template_commit=a.template, kit=kit_version(),
           model=a.model or os.environ.get("ANTHROPIC_MODEL") or os.environ.get("CLAUDE_MODEL"),
           harness=a.harness)
    print(f"Journal started for {a.app}, round {a.round}. Record as you go; run commands with journal.py run -- CMD.")


def cmd_run(a):
    if not a.command:
        sys.exit("Give the command after --, such as: journal.py run -- make ci")
    t0 = time.monotonic()
    started = now()
    p = subprocess.run(a.command, capture_output=True, text=True)
    out = (p.stdout or "") + (p.stderr or "")
    sys.stdout.write(p.stdout or "")
    sys.stderr.write(p.stderr or "")
    fails = failures_in(out)
    if p.returncode == 0:
        # A passing run can still carry kitlint's warnings, which count.
        fails = [f for f in fails if f == "kitlint"]
    tail = [ln for ln in out.splitlines() if re.search(r"FAIL|MISSED|Error|error:|warning", ln)][:12]
    append("run", command=" ".join(a.command), started=started, exit=p.returncode,
           seconds=round(time.monotonic() - t0, 1), failures=fails or [], lines=tail,
           kit=kit_version(), commit=git(".", "rev-parse", "--short=12", "HEAD"))
    if p.returncode and fails:
        print(f"\njournal: recorded {len(fails)} failing check(s): {', '.join(fails)}. "
              "Say why with: journal.py why CHECK \"reason\" --blame app|test|platform|brief", file=sys.stderr)
    sys.exit(p.returncode)


def cmd_simple(kind):
    def f(a):
        data = {"text": a.text}
        for k in ("hard", "number", "caught_by", "belongs", "blame", "check", "status"):
            if getattr(a, k, None) not in (None, False):
                data[k] = getattr(a, k)
        append(kind, **data)
    return f


def cmd_end(a):
    append("end", status=a.status, commit=git(".", "rev-parse", "--short=12", "HEAD"), kit=kit_version())


# ---- commands the coordinator runs afterwards --------------------------------

def cmd_improve(a):
    append("improvement", finding=a.finding, text=a.text, belongs=a.belongs, prs=a.pr or [],
           retested=a.retested)


def cmd_link(a):
    if bool(a.url) == bool(a.withheld):
        sys.exit("Give exactly one of --url or --withheld.")
    append("link", name=a.name, url=a.url, withheld=a.withheld)


def cmd_retime(a):
    """Compare the journal's start and end with a session transcript."""
    stamps, models = [], set()
    with open(a.transcript, encoding="utf-8") as f:
        for ln in f:
            d = json.loads(ln)
            if d.get("timestamp"):
                stamps.append(d["timestamp"])
            m = (d.get("message") or {}).get("model")
            if m and not m.startswith("<"):
                models.add(m)
    if not stamps:
        sys.exit("The transcript holds no timestamps.")
    t_first = stamps[0][:19] + "Z"
    t_last = stamps[-1][:19] + "Z"
    evs = events()
    start = next(e for e in evs if e["kind"] == "start")
    end = next((e for e in reversed(evs) if e["kind"] == "end"), None)
    append("transcript", first=t_first, last=t_last, models=sorted(models))
    for label, j, t in (("start", start["at"], t_first), ("end", end and end["at"], t_last)):
        if j is None:
            continue
        gap = abs((validate.parse_time(j) - validate.parse_time(t)).total_seconds())
        if gap > 120:
            print(f"The journal's {label} ({j}) and the transcript's ({t}) differ by {gap / 60:.0f} minutes; "
                  "the transcript is the primary evidence, so compile will use it and record a correction.")
    print(f"Transcript: {t_first} to {t_last}; model {', '.join(sorted(models)) or 'not recorded'}.")


# ---- AI expenditure -------------------------------------------------------------
#
# A session's tokens are counted from its transcript, the primary evidence, and
# priced at the published list price for the model on the day the session ran
# (rates.json, each rate with its source). The rules follow backbar.evidence/1:
# a value that cannot be counted or priced is "unknown" with a reason, never 0,
# and a cost is recorded only beside the tokens and the rate it came from.

def load_rates(path: str = RATES) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)["rates"]


def rate_for(rates: list[dict], model: str, day: str, speed: str = "standard") -> dict | None:
    """The rate in effect for model on day (YYYY-MM-DD): the latest one that began on or before it."""
    fit = [r for r in rates if r["model"] == model and r.get("speed", "standard") == speed and r["in_effect_from"] <= day]
    return max(fit, key=lambda r: r["in_effect_from"]) if fit else None


def count_transcript(path: str) -> dict:
    """Read the usage of each response in one Claude Code transcript (JSONL).

    A response is written as several lines that share one message id, each
    carrying the usage so far, so the last usage seen for each id is the
    response's own. A line without an id falls back to its request id, and
    then counts on its own. A line that cannot be read is reported, not
    guessed at."""
    responses: dict[str, dict] = {}
    problem = None
    with open(path, "rb") as f:
        raw = f.read()
    digest = hashlib.sha256(raw).hexdigest()
    for n, ln in enumerate(raw.decode("utf-8", errors="replace").splitlines(), start=1):
        if not ln.strip():
            continue
        try:
            d = json.loads(ln)
        except ValueError:
            problem = problem or f"Line {n} of the transcript {os.path.basename(path)} could not be read, so its tokens cannot be counted in full."
            continue
        if not isinstance(d, dict):
            continue
        m = d.get("message") if isinstance(d.get("message"), dict) else {}
        u = m.get("usage")
        model = m.get("model")
        if not isinstance(u, dict) or not isinstance(model, str) or not model or model.startswith("<"):
            continue
        # The fallback names the transcript by its content, so two different
        # transcripts with the same file name never share a key, and the same
        # transcript given twice is still counted once.
        key = m.get("id") or d.get("requestId") or f"{digest}:line-{n}"
        cc = u.get("cache_creation") if isinstance(u.get("cache_creation"), dict) else {}
        write_1h = cc.get("ephemeral_1h_input_tokens") or 0
        write_5m = cc.get("ephemeral_5m_input_tokens")
        if write_5m is None:
            write_5m = (u.get("cache_creation_input_tokens") or 0) - write_1h
        ts = d.get("timestamp")
        responses[key] = {
            "model": model,
            "tokens": {"input": u.get("input_tokens") or 0, "output": u.get("output_tokens") or 0,
                       "cache_write_5m": write_5m, "cache_write_1h": write_1h,
                       "cache_read": u.get("cache_read_input_tokens") or 0},
            "day": ts[:10] if isinstance(ts, str) and len(ts) >= 10 else None,
            "speed": u.get("speed") or "standard",
        }
    return {"name": os.path.basename(path), "sha256": digest,
            "responses": responses, "problem": problem}


def price(tokens: dict, rate: dict) -> float:
    p = rate["per_million_tokens"]
    return sum(tokens[k] * p[k] for k in TOKEN_KINDS) / 1_000_000


def expenditure_from(counts: list[dict], rates: list[dict]) -> dict:
    """One build's expenditure from its transcripts' counts.

    A response that appears in more than one transcript (a resumed session)
    is counted once, by its message id."""
    method = ("journal.py cost counted the usage the API returned for each response in the session's transcripts, "
              "keeping the last usage of each message id, and priced it at the published list price for the model "
              "on the day the session ran.")
    named: dict[str, dict] = {}
    for c in counts:
        named.setdefault(c["sha256"], {"name": c["name"], "sha256": c["sha256"]})
    source = {"kind": "transcript", "transcripts": list(named.values()), "method": method}
    responses: dict[str, dict] = {}
    for c in counts:
        responses.update(c["responses"])
    per_model: dict[str, dict] = {}
    days, speeds = set(), set()
    for r in responses.values():
        t = per_model.setdefault(r["model"], {k: 0 for k in TOKEN_KINDS} | {"messages": 0})
        for k in TOKEN_KINDS:
            t[k] += r["tokens"][k]
        t["messages"] += 1
        if r["day"]:
            days.add(r["day"])
        speeds.add(r["speed"])
    totals = {k: sum(t[k] for t in per_model.values()) for k in (*TOKEN_KINDS, "messages")}
    unreadable = next((c["problem"] for c in counts if c.get("problem")), None)
    if totals["messages"] == 0 or sum(totals[k] for k in TOKEN_KINDS) == 0:
        return {"outcome": "unknown",
                "reason": unreadable or "The transcript holds no usage from the model, so its tokens could not be counted.",
                "source": source, "tokens": None, "cost": None}
    days = sorted(days)
    why = unreadable
    used, amount = [], 0.0
    if why:
        pass
    elif sorted(speeds) != ["standard"]:
        why = f"The session ran at speed {', '.join(sorted(speeds))}, and rates.json records only the standard rate."
    elif not days:
        why = "The transcript holds no dates, so the rate in effect on the day cannot be chosen."
    elif any(rate_for(rates, m, days[0]) is not rate_for(rates, m, days[-1]) for m in per_model):
        why = "The session crossed a change of price, which journal.py does not split."
    else:
        for model, t in per_model.items():
            r = rate_for(rates, model, days[0])
            if r is None:
                why = f"No published rate for {model} on {days[0]} is recorded in rates.json."
                break
            amount += price(t, r)
            used.append(r)
    if why:
        return {"outcome": "unknown", "reason": why, "source": source, "tokens": totals, "cost": None}
    return {"outcome": "measured", "source": source, "tokens": totals, "session_day": days[0],
            "per_model": per_model,
            # Four decimal places, unless that would write a positive cost as 0.
            "cost": {"amount": round(amount, 4) or amount, "currency": used[0]["currency"],
                     "basis": "the published API list price; the build may have run under a plan billed differently, "
                              "so this is the list-price equivalent, not an invoice",
                     "rates": used}}


def _is_date(s: str) -> bool:
    try:
        dt.date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _money(v: float) -> str:
    """A cost as printed: four decimal places, or enough significant figures
    that a positive cost is never printed as 0."""
    return f"{v:.4f}" if v >= 0.0001 or v == 0 else f"{v:.2g}"


def _count(v) -> bool:
    return type(v) is int and v >= 0


def _tokens_ok(t) -> bool:
    return isinstance(t, dict) and all(_count(t.get(k)) for k in (*TOKEN_KINDS, "messages"))


def check_expenditure(x, rates: list[dict] | None = None) -> list[str]:
    """The rules for a recorded expenditure. A measured cost must come from its
    tokens at its rates, and each rate must be the one rates.json publishes for
    that model and day."""
    p = []
    if not isinstance(x, dict):
        return ["expenditure must be an object"]
    out = x.get("outcome")
    if out not in ("measured", "unknown"):
        return ["expenditure.outcome must be measured or unknown"]
    tokens, cost = x.get("tokens"), x.get("cost")
    if out == "unknown":
        if not str(x.get("reason") or "").strip():
            p.append("an unknown expenditure says why (expenditure.reason)")
        if cost is not None:
            p.append("an unknown expenditure has no cost; missing is never zero")
    if tokens is not None:
        if not _tokens_ok(tokens):
            p.append("expenditure.tokens holds a whole number, 0 or more, for each kind of token and for messages")
        elif sum(tokens[k] for k in TOKEN_KINDS) == 0:
            p.append("expenditure.tokens are all zero; a session with no counted tokens is unknown, not zero")
    if out != "measured":
        return p
    src = x.get("source") or {}
    if src.get("kind") != "transcript" or not src.get("transcripts"):
        p.append("a measured expenditure names the transcripts it was counted from")
    if tokens is None:
        p.append("a measured expenditure has its tokens")
    day = x.get("session_day")
    if not day:
        p.append("a measured expenditure names the day the session ran (expenditure.session_day)")
    elif not isinstance(day, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day) or not _is_date(day):
        p.append("expenditure.session_day must be a date written as YYYY-MM-DD")
        x = dict(x, session_day=None)
    per = x.get("per_model")
    if not isinstance(per, dict) or not per:
        p.append("a measured expenditure keeps its tokens per model (expenditure.per_model)")
        per = None
    elif not all(_tokens_ok(t) for t in per.values()):
        p.append("expenditure.per_model holds a whole number, 0 or more, for each kind of token and for messages")
        per = None
    elif _tokens_ok(tokens) and any(tokens[k] != sum(t[k] for t in per.values()) for k in (*TOKEN_KINDS, "messages")):
        p.append("expenditure.tokens are not the sum of expenditure.per_model")
    if not isinstance(cost, dict):
        p.append("a measured expenditure has its cost")
        return p
    if not isinstance(cost.get("amount"), (int, float)) or isinstance(cost.get("amount"), bool) or cost["amount"] <= 0:
        p.append("expenditure.cost.amount must be above zero; a cost that cannot be worked out is unknown")
    used = cost.get("rates") or []
    if not used:
        p.append("expenditure.cost names the rate it used")
    published = load_rates() if rates is None else rates
    for r in used:
        s = r.get("source") or {}
        if not str(s.get("url", "")).startswith("https://") or not s.get("read_on"):
            p.append(f"the rate for {r.get('model')} needs its source's https address and the day it was read")
        if x.get("session_day") and str(r.get("in_effect_from", "9999")) > x["session_day"]:
            p.append(f"the rate for {r.get('model')} began after the session ran")
        listed = [q for q in published if q.get("model") == r.get("model")]
        same = [q for q in listed if q.get("in_effect_from") == r.get("in_effect_from") and
                q.get("speed", "standard") == r.get("speed", "standard") and
                q.get("per_million_tokens") == r.get("per_million_tokens") and
                (q.get("source") or {}).get("url") == s.get("url")]
        if not listed:
            p.append(f"no rate for {r.get('model')} is published in rates.json")
        elif not same:
            p.append(f"the rate for {r.get('model')} is not the one rates.json publishes")
        elif x.get("session_day"):
            due = rate_for(published, r.get("model"), x["session_day"], r.get("speed", "standard"))
            if due is None or due.get("in_effect_from") != r.get("in_effect_from"):
                p.append(f"the rate for {r.get('model')} was not the one in effect on {x['session_day']}")
    if per and used and not p:
        by = {r["model"]: r for r in used}
        try:
            want = sum(price(t, by[m]) for m, t in per.items())
        except KeyError as e:
            p.append(f"no rate is given for {e.args[0]}")
        else:
            if abs(want - cost["amount"]) > 0.01:
                p.append(f"expenditure.cost.amount is {cost['amount']}, but its tokens at its rates come to {want:.4f}")
    return p


def cmd_cost(a):
    if bool(a.unknown) == bool(a.transcripts):
        sys.exit("Give the transcripts to count, or --unknown with the reason they cannot be counted.")
    if a.unknown:
        x = {"outcome": "unknown", "reason": a.unknown, "source": None, "tokens": None, "cost": None}
    else:
        x = expenditure_from([count_transcript(t) for t in a.transcripts], load_rates(a.rates))
    if a.record:
        with open(a.record, encoding="utf-8") as f:
            rec = json.load(f)
        rec["expenditure"] = x
        with open(a.record, "w", encoding="utf-8") as f:
            json.dump(rec, f, indent=2, ensure_ascii=False)
            f.write("\n")
    else:
        append("expenditure", **x)
    if x["outcome"] == "measured":
        t = x["tokens"]
        print(f"{t['messages']} responses: {t['input']:,} input, {t['output']:,} output, {t['cache_write_5m']:,} + "
              f"{t['cache_write_1h']:,} cache writes and {t['cache_read']:,} cache reads; "
              f"{x['cost']['currency']} {_money(x['cost']['amount'])} at the list price.")
    else:
        print(f"Recorded as unknown: {x['reason']}")


# ---- compiling the record ----------------------------------------------------

def minutes(a: str, b: str) -> int:
    return round((validate.parse_time(b) - validate.parse_time(a)).total_seconds() / 60)


def compile_record(evs: list[dict]) -> dict:
    start = next(e for e in evs if e["kind"] == "start")
    end = next((e for e in reversed(evs) if e["kind"] == "end"), None)
    tr = next((e for e in reversed(evs) if e["kind"] == "transcript"), None)
    corrections = []
    started, ended, source = start["at"], end and end["at"], "the journal's start and end entries"
    if tr:
        for label, j, t in (("timing.started_at", started, tr["first"]), ("timing.ended_at", ended, tr["last"])):
            if j and abs((validate.parse_time(j) - validate.parse_time(t)).total_seconds()) > 120:
                corrections.append({"at": now()[:10], "field": label, "was": j, "now": t,
                                    "because": "The session transcript is the primary evidence for when the build ran."})
        started, ended, source = tr["first"], tr["last"], "the session transcript's first and last entries"

    runs = [e for e in evs if e["kind"] == "run"]
    whys = [e for e in evs if e["kind"] == "why"]
    first_failures, seen = [], set()
    for r in runs:
        for check in r["failures"]:
            if check in seen:
                continue
            seen.add(check)
            why = next((w for w in whys if w.get("check") == check), None)
            first_failures.append({"check": check, "at": r["at"], "command": r["command"],
                                   "why": why["text"] if why else None,
                                   "blame": why.get("blame", "unknown") if why else "unknown"})
    improvements = {}
    for e in evs:
        if e["kind"] == "improvement":
            improvements[e["finding"]] = {"finding": e["finding"], "text": e["text"], "belongs": e["belongs"],
                                          "fixed_by": [{"url": u} for u in e["prs"]], "retested": e["retested"]}
    links = {k: {"withheld": "not recorded yet"} for k in LINK_KINDS}
    for e in evs:
        if e["kind"] == "link":
            links[e["name"]] = {"url": e["url"]} if e["url"] else {"withheld": e["withheld"]}

    evidence = []
    for r in runs[-1:]:
        if "make ci" in r["command"] or "ci.sh" in r["command"]:
            evidence.append({
                "schema": validate.SCHEMA,
                "id": f"{start['app']}.round-{start['round']}.final-ci",
                "subject": f"The last full CI run of the {start['app']} build.",
                "source": {"kind": "build-journal", "name": r["command"], "version": r.get("kit")},
                "observed_at": r["at"],
                "scope": {"kind": "app", "name": start["app"], "environment": "local", "traffic": "synthetic"},
                "release": {"component": start["app"], "version": None, "commit": r.get("commit")},
                "outcome": "pass" if r["exit"] == 0 else "fail",
                **({} if r["exit"] == 0 else {"counts": {"pass": 0, "fail": len(r["failures"]) or 1, "error": 0,
                                                         "not_checked": 0, "not_applicable": 0,
                                                         "accepted_exception": 0}}),
                "method": f"The builder ran {r['command']} through journal.py, which recorded its exit status.",
                "freshness": {"historical": True},
                "evidence": [{"label": "The build journal", "url": f"sessions/{start['app']}/round-{start['round']}.json"}],
            })

    spent = next((e for e in reversed(evs) if e["kind"] == "expenditure"), None)
    expenditure = ({k: v for k, v in spent.items() if k not in ("at", "kind")} if spent else
                   {"outcome": "unknown", "reason": NO_TRANSCRIPT, "source": None, "tokens": None, "cost": None})

    return {
        "schema": BUILD_SCHEMA,
        "id": f"{start['app']}.round-{start['round']}",
        "app": start["app"],
        "round": start["round"],
        "status": end["status"] if end else "incomplete",
        "recording": "live",
        "brief": {"path": start["brief"], "commit": start.get("brief_commit")},
        "builder": {"kind": "a fresh agent in a clean room", "model": (tr and tr["models"] and tr["models"][0]) or start.get("model"),
                    "harness": start.get("harness")},
        "versions": {"kit": start.get("kit") or (end and end.get("kit")), "template_commit": start.get("template_commit")},
        "timing": {"started_at": started, "ended_at": ended,
                   "wall_clock_minutes": minutes(started, ended) if ended else None, "source": source},
        "expenditure": expenditure,
        "interventions": {
            "hard_stops": [e["text"] for e in evs if e["kind"] == "stop"],
            "soft_calls": [e["text"] for e in evs if e["kind"] == "decision"],
        },
        "decisions": [{"number": e.get("number"), "text": e["text"], "hard": bool(e.get("hard")), "status": "provisional"}
                      for e in evs if e["kind"] == "decision"],
        "first_failures": first_failures,
        "mistakes": [{"text": e["text"], "caught_by": e.get("caught_by")} for e in evs if e["kind"] == "mistake"],
        "gaps": [{"text": e["text"], "belongs": e.get("belongs")} for e in evs if e["kind"] == "gap"],
        "not_done": [e["text"] for e in evs if e["kind"] == "notdone"],
        "links": links,
        "improvements": list(improvements.values()),
        "evidence": evidence,
        "corrections": corrections,
    }


def check_build(rec: dict) -> list[str]:
    p = []
    need = ("schema", "id", "app", "round", "status", "recording", "brief", "builder", "versions", "timing",
            "expenditure", "interventions", "decisions", "first_failures", "mistakes", "gaps", "not_done", "links",
            "improvements", "evidence", "corrections")
    for k in need:
        if k not in rec:
            p.append(f"missing {k}")
    if p:
        return p
    if rec["schema"] != BUILD_SCHEMA:
        p.append(f"schema must be {BUILD_SCHEMA}")
    if rec["status"] not in ("completed", "incomplete", "abandoned"):
        p.append("status must be completed, incomplete or abandoned")
    if rec["recording"] not in ("live", "reconstructed"):
        p.append("recording must be live or reconstructed")
    if rec["recording"] == "reconstructed" and not rec.get("reconstructed_from"):
        p.append("a reconstructed record names what it was rebuilt from")
    t = rec["timing"]
    if not t.get("source"):
        p.append("timing.source must say where the times came from")
    if t.get("started_at") and t.get("ended_at") and t.get("wall_clock_minutes") is not None:
        if abs(minutes(t["started_at"], t["ended_at"]) - t["wall_clock_minutes"]) > 1:
            p.append("timing.wall_clock_minutes does not match its start and end")
    p.extend(check_expenditure(rec["expenditure"]))
    for k in LINK_KINDS:
        link = rec["links"].get(k)
        if not isinstance(link, dict) or bool(link.get("url")) == bool(link.get("withheld")):
            p.append(f"links.{k} needs exactly one of url or withheld")
    for d in rec["decisions"]:
        if d.get("status") not in ("provisional", "confirmed", "changed"):
            p.append("each decision's status is provisional, confirmed or changed")
    for f in rec["first_failures"]:
        if f.get("blame") not in BLAMES:
            p.append(f"first failure {f.get('check')}: blame must be one of {', '.join(BLAMES)}")
    for i in rec["improvements"]:
        if i.get("belongs") not in ("platform", "brief", "app"):
            p.append(f"improvement {i.get('finding')}: belongs must be platform, brief or app")
        for fx in i.get("fixed_by", []):
            if not str(fx.get("url", "")).startswith("https://"):
                p.append(f"improvement {i.get('finding')}: each fix needs an https link")
    for c in rec["corrections"]:
        if not all(k in c for k in ("at", "field", "was", "now", "because")):
            p.append("each correction needs at, field, was, now and because")
    deny = validate.load_denylist()
    for e in rec["evidence"]:
        p.extend(f"evidence {e.get('id')}: {x}" for x in validate.check(e, denylist=deny))
    p.extend(validate.collection_problems(rec["evidence"]))
    rest = {k: v for k, v in rec.items() if k != "evidence"}
    p.extend(validate.leak_problems(rest, deny))
    return p


def cmd_compile(a):
    rec = compile_record(events())
    path = os.path.join(DIR, "record.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=2, ensure_ascii=False)
        f.write("\n")
    probs = check_build(rec)
    for pr in probs:
        print(f"{path}: {pr}")
    if not probs:
        print(f"Wrote {path}.")
    sys.exit(1 if probs else 0)


def cmd_check(a):
    bad = 0
    for path in a.files:
        with open(path, encoding="utf-8") as f:
            rec = json.load(f)
        for pr in check_build(rec):
            print(f"{path}: {pr}")
            bad += 1
    sys.exit(1 if bad else 0)


def main():
    ap = argparse.ArgumentParser(description="Record an app's build as it happens.")
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("start")
    s.add_argument("--app", required=True)
    s.add_argument("--round", type=int, required=True)
    s.add_argument("--brief", required=True, help="the brief's folder, read for its commit")
    s.add_argument("--template", help="the template commit the app was made from")
    s.add_argument("--model")
    s.add_argument("--harness", default="Claude Code")
    s.set_defaults(f=cmd_start)
    s = sp.add_parser("run")
    s.add_argument("command", nargs=argparse.REMAINDER)
    s.set_defaults(f=lambda a: cmd_run(argparse.Namespace(
        command=a.command[1:] if a.command[:1] == ["--"] else a.command)))
    s = sp.add_parser("why")
    s.add_argument("check")
    s.add_argument("text")
    s.add_argument("--blame", choices=BLAMES, default="unknown")
    s.set_defaults(f=cmd_simple("why"))
    s = sp.add_parser("decision")
    s.add_argument("text")
    s.add_argument("--hard", action="store_true")
    s.add_argument("--number", type=int)
    s.set_defaults(f=cmd_simple("decision"))
    s = sp.add_parser("stop")
    s.add_argument("text")
    s.set_defaults(f=cmd_simple("stop"))
    s = sp.add_parser("mistake")
    s.add_argument("text")
    s.add_argument("--caught-by", dest="caught_by")
    s.set_defaults(f=cmd_simple("mistake"))
    s = sp.add_parser("gap")
    s.add_argument("text")
    s.add_argument("--belongs", choices=("platform", "brief", "app"), required=True)
    s.set_defaults(f=cmd_simple("gap"))
    s = sp.add_parser("notdone")
    s.add_argument("text")
    s.set_defaults(f=cmd_simple("notdone"))
    s = sp.add_parser("end")
    s.add_argument("--status", choices=("completed", "incomplete", "abandoned"), default="completed")
    s.set_defaults(f=cmd_end)
    s = sp.add_parser("compile")
    s.set_defaults(f=cmd_compile)
    s = sp.add_parser("improve")
    s.add_argument("finding")
    s.add_argument("text")
    s.add_argument("--belongs", choices=("platform", "brief", "app"), required=True)
    s.add_argument("--pr", action="append")
    s.add_argument("--retested", default="not yet")
    s.set_defaults(f=cmd_improve)
    s = sp.add_parser("link")
    s.add_argument("name", choices=LINK_KINDS)
    s.add_argument("--url")
    s.add_argument("--withheld")
    s.set_defaults(f=cmd_link)
    s = sp.add_parser("retime")
    s.add_argument("transcript")
    s.set_defaults(f=cmd_retime)
    s = sp.add_parser("cost")
    s.add_argument("transcripts", nargs="*")
    s.add_argument("--unknown", help="the reason the session's tokens cannot be counted")
    s.add_argument("--record", help="write into this back-filled record instead of the journal")
    s.add_argument("--rates", default=RATES)
    s.set_defaults(f=cmd_cost)
    s = sp.add_parser("check")
    s.add_argument("files", nargs="+")
    s.set_defaults(f=cmd_check)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
