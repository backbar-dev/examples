# The load benchmark

These scripts answer "Can one small server cope?" with a reproducible run,
published as a `backbar.evidence/1` record with the topic `benchmark`. They
are written to run on a disposable Hetzner drill server built from the same
configuration as the club's server, never on backbar.run itself. Every
request's address must be plain https to a host on `ALLOW_HOSTS` (the drill
server's names), and any host under backbar.run is refused whatever the
list says; a dry run (`DRY_RUN=1`) may use http to a local machine only. A
profile marked provisional is refused unless `ALLOW_PROVISIONAL=1` is set.
Anonymous visitors cannot start a run.

| File | What it is |
|---|---|
| `realistic-mix.js` | The k6 script: synthetic members with think time, in the mix a profile names |
| `guard.js`, `guard.test.mjs` | The address check every request passes (`node --test benchmark/guard.test.mjs`) |
| `profiles/launch.json` | The launch mix: reads, contended bookings, writes, sessions and static content (provisional paths, below) |
| `profiles/monitor-dry-run.json` | A dry run against Monitor's public pages only, which proves the script and the conversion and measures nothing about the club's apps |
| `to_record.py` | Turns k6's summary into a record, every figure from the summary and every missing figure a stated gap |
| `runs/` | Each run's k6 summary and its record |

## The method, as each record discloses it

- **The server:** a disposable drill server of the same type, region and
  image as the club's, built from the server repository by Machine's
  drillbox within its enforced budget, with the club's apps at the same
  releases, then destroyed after the run.
- **The members:** synthetic members, one session each, issued on the drill
  server by the sign-in service's demonstration build and passed to k6 in a
  file that is never printed or kept.
- **The mix:** the profile's weighted steps. In the launch mix, members read
  their bookings and requests, open the club's site, book a boat (several
  members ask for the same boat at the same moment, and exactly one may
  hold it), report a problem, and have their session checked.
- **Think time:** a random pause between steps, 3 to 10 seconds in the
  launch mix.
- **Stages:** a warm-up ramp, a held period at the stated number of
  members, and a ramp down. Requests per second, the p50, p95 and p99
  response times, the failure share and the correctness failures come from
  k6's summary.
- **Memory pressure:** the server's peak memory comes from the drill
  server's own Monitor collector snapshot for the run's period; without it,
  the figure is "not measured".
- **Maintenance:** a second run is made while a backup and a host update
  check run, and is published as its own record.
- **Outcome:** a run that crosses a threshold, or whose answers fail a
  correctness check, is published as a failure, never dropped. A pass
  needs both thresholds reported, at least one request and the
  response-time quantiles; a summary without them gives the outcome
  unknown. The record states the thresholds and is dated by the run's start.

## Running it

1. Build a drill server (`scripts/drillbox/drillbox up` in Machine) from a
   copy of the club's server repository, and issue the synthetic members'
   sessions there.
2. Check every path, field and cookie name in `profiles/launch.json`
   against the launch apps' route lists; they are placeholders until the
   launch apps exist, and the profile's `note` says so.
3. Run k6 from a machine outside the drill server:

   ```sh
   k6 run -e TARGET=https://<drill server> -e ALLOW_HOSTS=<drill server> \
     -e PROFILE=profiles/launch.json -e SESSIONS=sessions.json \
     --summary-export=runs/<date>/summary.json realistic-mix.js
   ```

4. Make the record and check it:

   ```sh
   python3 to_record.py runs/<date>/summary.json --profile profiles/launch.json \
     --id benchmark.<date> --component backbar-run-server --commit <sha> \
     --server "<type, vCPU, memory, region>" --k6-version <version> --started <run start, UTC> \
     --summary-link https://github.com/backbar-dev/examples/blob/main/benchmark/runs/<date>/summary.json \
     --memory-peak-mib <from the drill server's snapshot> > runs/<date>/record.json
   python3 ../evidence/validate.py runs/<date>/record.json
   ```

5. Destroy the drill server.

The first real run waits for the launch apps. The run in
`runs/2026-12-07-monitor-dry-run/` is a dry run of the script against
Monitor on a development machine, recorded as local, synthetic evidence;
it says nothing about the club's apps.
