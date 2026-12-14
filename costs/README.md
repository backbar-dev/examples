# The cost ledger

Each month has one file, `<YYYY-MM>.json`, holding one `backbar.cost/1`
record per line ([../evidence/README.md](../evidence/README.md#cost-records)).
`python3 evidence/validate.py costs/*.json` checks them. Monitor's "What this
costs" page shows each line, and a month's total only when every line in that
ledger is recorded in one currency.

The first ledger, December 2026, has every line not recorded. Nothing here is
estimated: a figure enters only from its invoice or billing page.

## What the owner supplies each month

| Line | Ledger | The figure | Where it comes from |
|---|---|---|---|
| `vps` | ordinary | The month's charge for backbar.run's server, and its currency; a yearly charge is recorded as a twelfth each month, basis `amortised` | The server provider's invoice or account billing page |
| `backup-storage` | ordinary | The month's charge for the backup bucket | The storage provider's bill |
| `email` | ordinary | The month's charge for transactional email | The email provider's bill |
| `domain` | ordinary | The yearly registration of backbar.run (recorded as a twelfth each month, basis `amortised`) | The registrar's invoice or account page |
| `monitoring` | ordinary | The independent availability checker's charge, or `no cost` (source `none`) when it runs on hardware already owned | The checker's billing |
| `ci` | ordinary | CI charges attributable to the club's app repositories (a recorded zero when public repositories run free) | The CI provider's billing |
| `backbar` | ordinary | Recorded as `no cost` once the owner confirms; Backbar is free, open-source software | The licence |
| `drill-infrastructure` | demonstration | Drill and benchmark servers for the month | The drill provider's invoice, matched to the drill box spend ledger |
| `ci` | demonstration | CI used only by the demonstration's tests | The CI provider's billing |

To record a line, change its `status` to `recorded` and fill in `amount`,
`currency`, `basis`, `observed_at` (when the figure was taken), the source's
name and an evidence entry: the invoice's link, or `withheld` with a reason
(an account document is not published). Keep the amount in the invoice's own
currency. A later change to a recorded amount needs a `corrections` entry.

The [design corrections table](design-corrections.md) records how much interface work
remained after the first render of each demo.
