# Monitor evidence

This note designs what the host collector publishes for Monitor (operational and security evidence), where each piece comes from today, how it is sanitised and allowlisted, and the snapshot format. It is a design only, and nothing in it is built yet. It was written against the scaffold (Machine) at 0b2e5d7 and the gateway (Interlock) at 146ec8d.

The specification sets the rules in sections 4 and 9:

- the collector is small and trusted, and runs on the host;
- Monitor reads a read-only snapshot, and has no Docker socket, host `/proc`, raw logs, secrets or permission to start an audit;
- every result carries its provenance;
- stale, failed and mismatched runs are visibly different from passing current ones.

## Never a single score (owner, 2026-12-06)

Monitor never shows a single security score. Each of these kinds of evidence keeps its own section, its own freshness and its own label:

- live measurements;
- CI results for the deployed release;
- live assurance runs against the real host;
- periodic benchmarks;
- documented exceptions;
- items not yet checked.

A snapshot file holds one kind only. The `kind` field in each run's file says which, and the pages never add counts from different kinds together.

## The shape

```text
Host timers (existing audits, new samplers)
    → raw outputs in /var/lib/<tool>/ (root only, unchanged)
    → vps-evidence-export (new, root, stdlib Python like vps-conformance)
        validates, allowlists, sanitises, bounds, hashes
    → /var/lib/vps-evidence/public/ (atomic rename of a whole snapshot folder)
    → Monitor container, one read-only bind of that folder
    → public API and detail pages
```

The exporter is the only thing that reads raw outputs and writes public ones. Monitor reads only what the exporter wrote, and the exporter never reads anything Monitor wrote.

## What is published, and where it comes from today

### Telemetry

Nothing collects a telemetry time series today. The host's watchers keep alert-transition state only, and the weekly digest counts Caddy requests as text. The collector therefore needs one new sampler.

| Published series | Source | Exists today |
|---|---|---|
| Host memory, total and available, and swap used | `/proc/meminfo` on the host | No sampler; the watchers read it for alerts only |
| CPU utilisation, as a share of all cores, and load | `/proc/stat` and `/proc/loadavg`, normalised by the core count | No |
| Disk and inode use for the data volume | `statvfs` | `vps-disk-watch` alerts at 80 and 90 per cent; no series |
| Running containers, and memory per app | The cgroup tree under `/sys/fs/cgroup`, by container name | `vps-container-watch` reads health and OOM counts for alerts; no series |
| Restarts and OOM events per app | `memory.events` and the container's restart count | `vps-container-watch`, as transitions |
| Request rate, error rate, and p50, p95 and p99 latency per app | Caddy's JSON access log in the `caddy_logs` volume | Parsed weekly by `vps-log-digest` into text only |
| Backup age | `/var/lib/vps-backup/success/*` | Read by the weekly digest; no series |

The sampler reads these every 30 seconds and keeps a rolling hour at that interval, a day at five minutes and a week at one hour. The intervals are proposed starting points, as the specification says, and are measured on the reference VPS before they are fixed. The sampler runs at low priority in the background slice.

### Assurance runs

| Suite | Source today | Format today | What the exporter needs added |
|---|---|---|---|
| Ubuntu CIS host | The weekly on-host scan, `vps-cis-scan`, off by default (`notify_cis_scan_enabled: false`), writing `/var/lib/vps-notify/cis-scan/` | XCCDF `results.xml`, `compare.json` against `expected-results.tsv`, and a one-line `summary` | Turn the scan on for the demonstration host. Record the content version and tailoring hash with each run, since `compare.json` holds neither. Keep a bounded history rather than only the latest and previous runs. |
| CIS exceptions | `ansible/cis/rule-map.tsv` and `exception-groups.tsv`, and the prose register in `docs/08-security-model.md` | TSV and Markdown | Publish the TSV rows as accepted exceptions, each keeping its underlying result. The prose stays in the docs. |
| Live-state checks | `scripts/cis/live-state.sh` | `PASS` and `FAIL` text lines | A `--json` output, or a stable line format the exporter parses |
| Docker host | `audit-docker.yml`, running docker-bench-security by hand | The tool's JSON, with PASS, WARN, INFO and NOTE per check | A host timer for the demonstration host, writing to `/var/lib/vps-evidence/raw/docker-bench/` |
| Container policy | `audit-compose.yml`, running `check-compose-hardening.py` by hand and in CI | JSON with a result per container and control, and a summary | The same host timer. Exceptions come from the server repository's declared map. |
| Conformance | `vps-conformance`, weekly, with `--json` | `/var/lib/vps-conformance/last.json` | Nothing; this is already machine-readable |
| Image vulnerabilities | `vuln-scan.sh`, daily | Trivy JSON per image, and a `summary.txt` totals line | Counts only, by severity and whether a fix exists, per allowlisted image; never the CVE detail |
| Gateway assurance | The gateway's CI on push, tag and weekly, which runs the tests behind `security/asvs/register.yaml`; the register itself (345 requirements, statuses automated, reviewed, excepted, not-applicable, fail and unverified) | CI logs only. There is no artefact, no machine-readable test output and no record of the image digest tested. | A CI step that writes a signed, machine-readable result for the commit and image digest it published, with the register's counts, uploaded as a release asset the host fetches. The host's safe live checks through Caddy (forged headers refused, roles enforced, expired sessions refused, a replayed code refused) run as a separate suite on the host. |
| Application assurance (optional) | Each app's matrix and `kitmutate` runs in its CI | Test output only | The same CI step as the gateway's, per app, bound to the image digest |

### Deployments

Deployment outcomes come from the release tree's deploy log and the policy check's result. A load probe during each deploy records request outcomes from the host. Only the measured interruption is published, never a claim that a deploy caused no interruption.

### The 512 MB study

The runtime measurements made on test machines at 512 MiB and 1 GiB are working notes. They recorded used and available memory, swap, deploy and rollback times, and the maintenance jobs' peaks. Their format was key-value text lines and sectioned dumps. They are not published as Monitor results. The benchmark in [shared/benchmark.md](../shared/benchmark.md) repeats them on the reference VPS with reproducible scripts, and its results then enter Monitor as a `benchmark` suite, with the same provenance fields as an assurance run.

## Sanitising and allowlisting

The exporter allowlists fields rather than removing dangerous ones. A field it does not know is dropped.

- **Rule identifiers and titles.** A CIS or Docker result is published as its rule ID, its title from the pinned benchmark content, and its result. The scanner's own messages, file paths, settings found, package versions and remediation text are never published. The detail page says that details are withheld.
- **Containers and apps.** An app is published by its catalogue name from an allowlist. Container IDs, image digests other than the deployed release's, internal ports and network names are never published.
- **Traffic.** Request counts are aggregated per app and per interval. No IP address, user agent, URL path, query, referrer or username leaves the host. An app whose request count in an interval is below a threshold is shown in an "other" bucket for that interval, so a single visitor's activity cannot be picked out. The threshold is proposed at 10 requests and measured before it is fixed.
- **Vulnerabilities.** Only counts by severity and whether a fix is available are published, never a CVE identifier or package name.
- **Gateway results.** Requirement IDs, statuses and counts are published from the register, with the test names it cites. Notes in the register are not published unless the register marks them public.
- **Bounds.** Each snapshot file has a size limit and each list a length limit. Input over a limit is refused, and the previous snapshot stays published.

## The snapshot format

A snapshot is a folder, written to a temporary name and renamed into place, with a manifest and one file per kind of evidence.

```text
/var/lib/vps-evidence/public/
  current -> snapshots/2026-12-06T10-00-00Z
  snapshots/2026-12-06T10-00-00Z/
    manifest.json
    summary.json
    history.json
    services.json
    deployments.json
    assurance/index.json
    assurance/cis-host/<run_id>.json
    assurance/docker-host/<run_id>.json
    assurance/container-policy/<run_id>.json
    assurance/gateway/<run_id>.json
```

`manifest.json` lists every file with its SHA-256 and size, the schema version, and the time the exporter wrote it. Monitor refuses a snapshot whose files do not match their manifest entries.

Every assurance run file carries the fields section 9 lists:

```json
{
  "schema": "backbar.monitor.run/1",
  "kind": "live assurance run",
  "run_id": "cis-host-2026-12-06T18-20-04Z-3f9c",
  "suite": "cis-host",
  "tool": {"name": "openscap", "version": "1.3.x"},
  "benchmark": {"name": "CIS Ubuntu 24.04 Level 2 Server", "content": "ssg 0.1.83", "tailoring_sha256": "…"},
  "target_class": "live demo host",
  "component": {"name": "machine", "commit": "…", "image_digest": null},
  "config_revision": "…",
  "started": "2026-12-06T18:20:04Z",
  "completed": "2026-12-06T18:31:40Z",
  "outcome": "completed",
  "counts": {"pass": 0, "fail": 0, "error": 0, "not_checked": 0, "not_applicable": 0, "accepted_exception": 0},
  "results": [{"id": "xccdf_org…_rule_…", "title": "…", "result": "pass", "exception": null}],
  "deployed_match": true,
  "source_sha256": "…",
  "withheld": "Scanner messages, paths and settings are kept on the host for operators."
}
```

The counts are zeros in this example because no real result is assumed. Pass, fail, error, not checked, not applicable and accepted exception are separate categories, and an accepted exception keeps its underlying result. A score is published only as a numerator and a denominator, with the excluded rules listed.

`outcome` separates a run that completed from one that failed to run, was interrupted or timed out. The index records the last attempted run and the last successful collection separately. `deployed_match` is false when the run's commit or digest differs from what is deployed, and the page then shows the mismatch.

Telemetry files carry units, the sampling interval, the aggregation, the measurement time and the source for every series. Memory is in mebibytes, CPU is a share of all cores, and latency is in milliseconds.

Snapshots are retained for a bounded period, proposed at 30 days, with each assurance run kept for a year by its immutable ID and marked as superseded once a newer run exists.

## Integrity

The exporter records the SHA-256 of each raw source it read in the run's `source_sha256`, so an operator can match a public run to the restricted original on the host. Signing the manifest with a dedicated key, distinct from every application key, is optional, and the public pages do not claim independent certification or tamper-proof evidence because of a hash or signature.

## Cost

The sampler and exporter are stdlib Python on a timer, with no daemon. Their memory and CPU are measured on the reference VPS and published as a line of their own in Monitor, as the specification requires. Heavy scans keep their existing limits (`background.slice`, Nice 19, idle I/O, `MemoryMax` 600M for the CIS scan) and the host's maintenance lock. The CIS scan's note that it holds about 300 MiB is a reason to measure it at 1 GB before turning it on for a smaller demonstration host.

## Decisions for the owner

1. Turn on the weekly CIS scan, the Docker benchmark timer and the container policy timer for the demonstration host.
2. Have the gateway's CI publish a machine-readable, digest-bound result. This is a change to the gateway's workflow, for the gateway session.
3. Decide whether the exporter signs its manifests, and with which key.
4. Approve the low-volume threshold and the retention periods once they are measured.
5. Decide whether the demonstration publishes application assurance (the optional fourth suite) in the first slice.
