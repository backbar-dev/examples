# Benchmark

## Performance and operational evidence

See [the original benchmark and reporting requirements](../docs/backbar-reference-applications-v0.3.md#7-performance-and-operational-evidence).

## The visitor population

The original [acceptance tests and benchmarks](../docs/backbar-reference-applications-v0.3.md#acceptance-tests-and-benchmarks) specify the population and distinguish retention from concurrency.

provisional: the results are published through Monitor with the provenance fields set out in [monitor-snapshot.md](monitor-snapshot.md). Earlier runtime measurements on 512 MiB and 1 GiB test machines exist as working notes. They are not published results, and are not cited as such until a reproducible run on the reference VPS repeats them.

## Owner decisions (2026-12-06)

- **Benchmarks come last.** Reproducible load and deployment benchmarks are the eighth milestone. Until then, Monitor shows live measurements, and labels every benchmark field as not yet measured.
- **Benchmarks stay separate from other evidence.** Benchmark results are one of the separate kinds of evidence, each with its method, its date and the release it measured. They never feed a single score.
- **The concurrency cap is measured.** The benchmark for 1, 10 and 30 workspaces sets the cap, and the run with the cap reached is published with the rest.
