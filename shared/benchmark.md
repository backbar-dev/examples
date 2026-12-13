# Benchmark

The owner's text below is copied from the specification, v0.3, sections 7 and 10, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`, which is background only: everything needed to build the app is in this folder and in `shared/`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Performance and operational evidence

Initial benchmark hypothesis: ten or eleven lightweight examples plus shared services and a representative third-party stack on a 2 GB VPS, approximately US$12/month compute as an illustrative target, not a quote or measured result. Also test 1 GB and 512 MB configurations with appropriately smaller workloads. Do not equate visitor sessions with running applications; report isolation overhead separately.

Publish provider, region, CPU, memory, image versions, workload mix, request rate, concurrent users, sample duration, warmup, p50/p95/p99 latency, unexpected HTTP errors, memory pressure, disk use, deployment interruption, backup/restore results and actual billed cost (including external services where relevant). Measure idle, normal and peak workloads; exercise backup and build operations. For blue/green, test successful and failed releases under authenticated traffic, verify acknowledged writes survive and old assets remain accessible. Report limitations and reproducible scripts. No benchmark results are asserted by this design document.

## The visitor population

- Measure memory, CPU, disk, request latency, mailbox polling, cleanup time, shared projection overhead and resource pressure for 1, 10 and 30 retained workspaces with realistic active concurrency. Publish actual results, including failed tests and admission behaviour, through Monitor (operational and security evidence). The 30-workspace population is a retention target, not a claim that 30 concurrent active visitors fit a particular VPS.

provisional: the results are published through Monitor with the provenance fields set out in [monitor-snapshot.md](monitor-snapshot.md). Earlier runtime measurements on 512 MiB and 1 GiB test machines exist as working notes. They are not published results, and are not cited as such until a reproducible run on the reference VPS repeats them.

## Owner decisions (2026-12-06)

- **Benchmarks come last.** Reproducible load and deployment benchmarks are the eighth milestone. Until then, Monitor shows live measurements, and labels every benchmark field as not yet measured.
- **Benchmarks stay separate from other evidence.** Benchmark results are one of the separate kinds of evidence, each with its method, its date and the release it measured. They never feed a single score.
- **The concurrency cap is measured.** The benchmark for 1, 10 and 30 workspaces sets the cap, and the run with the cap reached is published with the rest.
