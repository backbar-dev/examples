# Monitor

Everything needed to build this app is in this folder and in `shared/`. Any file in `docs/` is background for the owner and reviewers, and a builder does not need it.

The owner's text below is copied from the specification, v0.3, section 4 and the sections named below, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Brief (11)

**Purpose:** demonstrate the economics and operational behaviour of the actual shared server using real measured telemetry.

- Public/member view: server memory capacity and available memory; CPU utilisation and load; aggregate traffic/request rate; aggregate response latency and error rate; number of running applications/containers; public deployment availability and last measurement time. Show hosting cost with currency, date, scope and whether measured or estimated. Provide 1h/24h/7d views, sparklines and explanations.
- Demo admin view: per-app resource and request summaries, synthetic deployment history, simulated alerts and capacity planning. Explicitly label simulated records. Real detailed diagnostics are operator-only, outside the public demo.
- Actual operator view: authenticated, separate role/environment; per-container CPU/memory, disk/inodes, network counters, restart counts, OOM events, backup age, audit status and release identifiers where appropriate. No destructive actions in the reference app.
- Entities: bounded metric samples, aggregates, public service summaries, synthetic incidents and deployment events.
- Collection: use a small trusted host-side collector that exports allowlisted aggregates to a read-only file or tightly scoped endpoint. Never mount Docker socket, host /proc, raw Caddy logs or secrets into the public app. Measure collector overhead; avoid a mandatory heavyweight metrics stack. Separate host memory available from container memory usage; document cgroup/cache accounting, sampling interval, aggregation, units and latency methodology. Avoid misleading CPU percentages across core counts. Keep samples bounded (e.g. 15–60 s collection with downsampling and retention limits, subject to measurement).
- Public exposure: coarse delayed aggregate data only, no IP addresses, URLs containing identifiers, hostnames, internal ports, usernames, secrets, raw logs, vulnerability details or granular traffic that could identify visitors. Suppress low-volume sensitive breakdowns. No public load generator or deployment control. Clearly show stale/unavailable data instead of substituting invented numbers.

## Data scope

The scope of each kind of data, from the table in section 10:

| Data | Scope |
|---|---|
| Public activity and metrics | Allowlisted event types and aggregate counts only; no free text, private record IDs or secret data |

## Static homepage, live APIs and published assurance (section 9)

### Architecture

Block (the static website template) is the public-facing homepage and documentation site. Its generated HTML, CSS and local JavaScript are served directly by Caddy. It must remain useful when every dynamic application is unavailable. Monitor (operational and security evidence) is an independently deployed Gas (the dynamic application template)/Circuit application that provides both a versioned JSON API and server-rendered pages for deeper inspection. Portal and Mailbox similarly expose narrowly scoped APIs and their own full interfaces. No new permanent dashboard backend or heavyweight monitoring stack is required solely to compose the homepage.

```text
Browser → Caddy → Block static homepage and documentation
            ├── /api/monitor/v1/* → Gas Monitor (public projection)
            ├── /monitor/*       → Gas Monitor (detail pages)
            ├── /api/demo/v1/*        → Gas Portal/Mailbox (session scoped)
            └── application links    → Interlock → individual applications

Machine audit jobs + Interlock assurance CI + host collector
            → validated, bounded, sanitised evidence snapshots
            → Monitor (read-only ingestion)
            → public API and detailed evidence pages
```

Routes are illustrative; use the existing Caddy route-generation and identity contracts. Prefer explicitly allowlisted same-origin API routes for homepage widgets, rather than broad cross-origin credential sharing. Private operator pages can use a separate protected origin. Public routes must not be capable of reaching private API handlers through arbitrary proxy paths.

### Monitor API and detail pages

| Public API (proposed) | Corresponding detailed page | Content |
|---|---|---|
| `/api/monitor/v1/summary` | `/monitor/` | Current bounded host and request aggregates |
| `/api/monitor/v1/history` | `/monitor/resources/` | Downsampled CPU, memory, disk and traffic series |
| `/api/monitor/v1/services` | `/monitor/services/` | Allowlisted application health and resource summaries |
| `/api/monitor/v1/assurance` | `/monitor/assurance/` | Latest real runs of each assurance suite |
| `/api/monitor/v1/assurance/{suite}/{run_id}` | `/monitor/assurance/{suite}/{run_id}/` | Sanitised immutable report for a particular run |
| `/api/monitor/v1/deployments` | `/monitor/deployments/` | Measured deployment outcomes and interruptions |

Return versioned JSON with explicit units, timestamps, freshness, data source and coverage. Public telemetry is sampled once and served from cached snapshots; browser polling every 15–30 seconds is a proposed starting point. Assurance changes only on completion of a run; use longer cache lifetimes and conditional requests. Bound query intervals, result lengths and concurrency. The API and HTML views must use the same underlying public evidence model. Do not expose a general-purpose metrics query language or a command execution API.

### Actual security assurance results

Publish evidence from the real deployed demonstration host, not merely screenshots or successful CI on an unrelated runner. Keep distinct evidence streams, with their target and release identity explicit:

| Suite | Evidence source | Public detail |
|---|---|---|
| Ubuntu CIS host | Machine's actual live-host OpenSCAP/CIS scan and applicable live-state probes | Benchmark/profile version, per-rule outcome, aggregate counts, tailoring and documented exceptions |
| Docker hardening | Machine's actual Docker benchmark and deployed Compose policy audits | Runtime/host controls and container policy outcomes, applicability and exceptions |
| Authentication hardening | Interlock's actual CI security tests for the deployed release, plus safe live end-to-end checks through Caddy | Tested release, suite version, positive and negative access/session checks, outcomes and gaps |
| Application assurance (optional extension) | Actual per-app access matrix and mutation tests for the deployed image | Tested commit/digest, case counts, surviving mutants and coverage limitations |

Authentication is not a CIS percentage. Distinguish upstream standards-based review (if performed), automated test results, and live configuration checks. A passing CI suite does not prove the running configuration is secure; bind results to the deployed image digest/configuration revision, and explicitly mark mismatches. Live tests should use dedicated synthetic accounts and non-destructive probes, not public attack tooling. Relevant examples include header spoofing rejection, role enforcement, session expiry/revocation, OTP replay rejection, administrator MFA and rate limits where safely testable. Do not claim an unimplemented test has run.

For every report record: stable run ID, suite/tool and version, benchmark/profile and tailoring version if applicable, target class (live demo host, fresh test VM, CI build or deployed synthetic smoke test), deployed component digest/commit, configuration revision, started/completed timestamps, execution outcome, rule/test identifiers and counts, and link to sanitised source evidence. Record provenance and integrity hash; keep original restricted evidence separately. Include pass, fail, error, not checked, not applicable and accepted exception as distinct categories, retaining the underlying result for exceptions. Publish numerator and denominator for any score and explain excluded rules; do not silently count exceptions or unknowns as passes. Show last attempted run separately from last successful collection. Historical reports remain available with freshness and supersession indicated. No real numerical results are assumed in this specification.

### Evidence ingestion and trust boundary

Reuse Machine's existing audit jobs, evidence renderer and Interlock CI artefacts. A trusted host-side exporter validates and sanitises the outputs, then atomically publishes a bounded read-only snapshot. Monitor has no Docker socket, root privileges, raw audit logs, private CI credentials or permission to initiate audits. Prefer an allowlisted projection of rule IDs, safe descriptions and results; keep raw scanner output, paths, sensitive settings, exploit details and private identifiers restricted to operators. Report that details are withheld where needed. Store historical public reports with immutable IDs and limited retention; reject malformed or oversized inputs. Optionally sign evidence manifests using a dedicated key, distinct from application signing keys. The public UI must not imply independent certification or tamper-proof evidence merely because an internal report is hashed or signed.

provisional: [shared/monitor-snapshot.md](../shared/monitor-snapshot.md) gives the snapshot format Monitor reads, and the kinds of evidence it keeps apart.

## Owner decisions (2026-12-07)

- Monitor is served on its own subdomain, as every app is on its own host, and the Block site is on the apex domain. The homepage reads Monitor's public API across origins, so the API answers the homepage's origin with CORS for public, read-only requests and never with credentials.
- Per-rule CIS results, backup age and release identifiers are all public, as well as the aggregate figures.

## Shared contracts

The shared design contract, the testing contract and the demonstration's identity and isolation rules apply to this app. They are in [shared/](../shared/).
