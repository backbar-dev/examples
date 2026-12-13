# Monitor's snapshot format

This page holds what a builder of Monitor (operational and security evidence) needs to know about the evidence it reads.

Monitor reads a published, read-only snapshot folder, and nothing else. It never starts a scan, reads a raw log or reaches the host. Build Monitor against fixture snapshots in this format. The host's collector publishes real ones later.

## Never a single score (owner, 2026-12-06)

Monitor never shows a single security score. Each of these kinds of evidence keeps its own section, its own freshness and its own label:

- live measurements;
- CI results for the deployed release;
- live assurance runs against the real host;
- periodic benchmarks;
- documented exceptions;
- items not yet checked.

A snapshot file holds one kind only. The `kind` field in each run's file says which, and the pages never add counts from different kinds together.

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
