# Evidence records

An evidence record, `backbar.evidence/1`, is one observation of one thing:
where it came from, when it was made, what it covered, which release, what
it found, how it was made, how long it stays current and where the proof is.
The build journal, the rejected-builds catalogue, drill reports and Monitor
all describe their evidence this way, so one renderer can list them together
without any of them being able to look better than it is.

| File | What it holds |
|---|---|
| `record-1.schema.json` | The shape, as JSON Schema (draft 2020-12) |
| `cost-1.schema.json` | `backbar.cost/1`, one line of one month's costs (below) |
| `validate.py` | The shape and the rules below, the leak check, and `display()`, which decides how a record is shown (standard library only) |
| `from_monitor.py` | One record per suite from a Monitor snapshot (`backbar.monitor.run/1`), which stays unchanged |
| `test_*.py` | `python3 -m unittest discover -s evidence -p 'test_*.py'` |

## The fields

| Field | Meaning |
|---|---|
| `id` | Stable, and never reused for another observation |
| `subject` | What was checked, in one sentence |
| `source` | `kind` (ci, host, drill, local-run, build-journal, review), the tool's `name` and `version` |
| `observed_at` | When the observation completed, in UTC; null only for `not_checked` |
| `scope` | `kind` (app, site, host, server, gateway, platform, build), `name`, `environment` (production, demo, drill, ci, local) and `traffic` (organic, synthetic, none) |
| `release` | `component`, `version`, `commit` and `image_digest`; a null is unknown, never "any" |
| `outcome` | `pass`, `fail`, `unknown` or `not_checked` |
| `reason` | Why there is no result; required for `unknown` and `not_checked` |
| `expected` | Only for a deliberate test, such as a planted defect: the outcome the check should give |
| `method` | How the observation was made |
| `counts` | The collector's six categories (pass, fail, error, not checked, not applicable, accepted exception), only when something was counted |
| `freshness` | `{"limit_seconds": N}`, or `{"historical": true}` for a record of a moment, such as a build |
| `evidence` | At least one link, each a `url` or a `withheld` reason, with an optional `sha256` |
| `topic` | Where Observatory shows the record: `security`, `drill`, `benchmark`, `availability`, `rejected-build`, `build` or `other` |
| `category` | For a security claim, one of the owner's eight categories: `host-hardening`, `container-isolation`, `authentication`, `app-authorisation`, `supply-chain`, `cryptographic-readiness`, `secrets` or `recovery`. A drill is always `recovery`. |
| `measures` | Named figures, each `{name, label, unit, value, status}`: a drill's recovery time, a benchmark's p95 latency, an availability share. A figure that was not measured has a null value, the status `not measured` and a reason. |
| `excerpt`, `reconstructed`, `supersedes`, `corrections` | A quoted line of output; what a back-filled record was rebuilt from; the record this one replaces; and each change to a recorded value, with why |

## The rules

`validate.py` enforces each of these, and `test_validate.py` tests each one.

1. **Missing is never zero.** An `unknown` or `not_checked` record has a
   reason and no counts. A renderer shows "not counted" where counts are
   absent, never 0.
2. **Stale is never green.** A pass older than its limit is shown as stale,
   and `display()` gives it no success colour. A historical record shows its
   date and is never shown as the current state.
3. **Failures never disappear.** A failure stays a failure however old it is.
   With `--previous`, the validator refuses a new version of a collection
   that drops any record or changes an outcome without a `corrections` entry.
   A newer record `supersedes` an older one, and both are kept.
4. **A pass and a fail carry proof.** Each has a time and at least one
   evidence link, or a stated reason the link is withheld.
5. **Counts agree with the outcome.** A pass has no failed or errored
   results; a fail has at least one.
6. **A deliberate defect is judged against what was expected.** When
   `expected` is `fail` and the check failed, the record is shown as
   "refused as intended". When the check passed, it is shown as "not
   refused", which is a platform failure.
7. **Primary evidence wins.** When a recorded figure disagrees with a
   transcript, a commit or a CI run, the record takes the primary figure and
   keeps the old one in `corrections`.
8. **Nothing private leaks.** Every string is checked for email addresses
   other than `example.invalid` and its subdomains, such as `club.example.invalid`, IPv4 addresses, home-directory paths, shapes
   of credentials, and the names on a deny list kept outside the repository
   (`BACKBAR_DENYLIST`, by default `~/.config/backbar/denylist.txt`).

9. **A figure is measured or it is a stated gap.** A measure with the
   status `measured` has a number; any other has a null value and a reason,
   never a zero standing in.

## Cost records

`backbar.cost/1` is one line of one month's costs: the `period` (YYYY-MM),
the `line` (`vps`, `backup-storage`, `email`, `domain`, `monitoring`,
`drill-infrastructure`, `ci` or `backbar`) and the `ledger`. The ordinary
ledger is what running the club costs; the demonstration ledger is what the
public testing programme adds (drill and benchmark servers, test-only CI),
so the testing never makes an ordinary installation look dearer than it is.

A line is `recorded`, with its `amount` in the invoice's own `currency`,
its `basis` (`invoice`, `billing` for the provider's billing data or a
spend ledger, `list-price` for a published price cited with its page,
`usage`, `amortised` for a yearly charge divided by twelve, or `no cost`
for Backbar under its licence and for monitoring on hardware already owned), `observed_at` and the invoice as evidence; or it is `not recorded`,
with a null amount and currency and a reason. `month_total()` gives a
ledger's total for a month only when every line is recorded and all share
one currency; otherwise it says which lines are missing. A recorded amount
changes only with a `corrections` entry. [../costs/](../costs/README.md)
holds the ledger.

## Availability records

The independent availability checker's history is a `backbar.evidence/1`
record with the `topic` `availability`, the source kind `external`, the
scope `server` in `production` with `synthetic` traffic, and these
measures over the period it covers: `checks`, `failed_checks`,
`availability_share` (0 to 1), `longest_outage_minutes` and
`check_interval_seconds`. Its `observed_at` is the end of the period and its
freshness limit is twice the check interval, so a checker that stops
reporting turns stale rather than staying green. The checker is named only
generically in public records.

## How it relates to Monitor's format

The collector's `backbar.monitor.run/1` files are not changed. A record uses
the same six result categories and the same rule that a value appears only
when it was measured. `from_monitor.py` turns each suite in a snapshot's
assurance index into one record: a run that did not complete becomes
`unknown`, a run with any failed or errored result becomes `fail`, a suite
with no run becomes `not_checked`, and the suite's expected interval becomes
the freshness limit. Monitor can therefore keep its own pages and also offer
its evidence in this form.
