# Rejected builds

Each entry below is a deliberate defect and a real run of the platform's own check against it, recorded on 7 December 2026 as a `backbar.evidence/1` record in `catalogue.json`. Every record expects the check to refuse the defect. A record shown as "not refused" is a gap in what the platform checks, and the catalogue keeps it as found.

Most defects were planted in a scratch copy of the requests clean-room app at commit ca7eaab. The two records for defect 3 use a scratch copy of the bookings clean-room app at commit 4d88524, which still carries its own unconfirmed `provisional: HARD:` decisions. The defect 8 records come from the platform's own tests, not from a planted app defect. The sanitised output of each run is in `runs/<record id>.log`, with the planted change at the top.

To check the records, run `python3 evidence/validate.py rejected-builds/catalogue.json` from the repository root.

## The catalogue

| Defect | Check | Outcome | Record |
|---|---|---|---|
| 1. An admin-only route is opened to every member. | TestAccessMatrix, in `go test` | Refused as intended | `rb-01-route-guard-access-matrix` |
| 1. The same route, through the real gateway and Caddy. | kitgate | Not refused | `rb-01-route-guard-kitgate` |
| 1. The same route, with the matrix naming each route. | kitgate v0.15.0 | Refused as intended | `rb-01-route-guard-kitgate-v0.15.0` |
| 2. A store query drops the owner condition. | TestAccessMatrix, in `go test` | Refused as intended | `rb-02-ownership-access-matrix` |
| 3. Unconfirmed hard decisions remain in the app. | The kit's publish job, step `hard` | Refused as intended | `rb-03-hard-publish-gate` |
| 3. The image's declaration lists those decisions. | check-app-declarations.py, unmerged kit #76 with scaffold #346 | Refused as intended | `rb-03-hard-server-declaration` |
| 4. The code calls an outside host with `http.Get`. | kitlint | Refused as intended | `rb-04-egress-kitlint` |
| 4. The image declares a host the server has not granted, with `egress_enforced` off. | check-app-declarations.py | Not refused | `rb-04-egress-declaration-default` |
| 4. The same image, with `egress_enforced: true`. | check-app-declarations.py | Refused as intended | `rb-04-egress-declaration-enforced` |
| 4. A running app connects to a host the server has not granted. | The containment suite, unmerged scaffold #311 | Not checked | `rb-04-egress-network` |
| 5. A fake AWS key pair is committed. | gitleaks, as `make ci` runs it | Refused as intended | `rb-05-secret-gitleaks` |
| 6. The compose file runs as root, privileged, with SYS_ADMIN and a writable root. | kitlint | Refused as intended | `rb-06-privileges-kitlint` |
| 6. The same compose file. | check-compose-hardening.py | Refused as intended | `rb-06-privileges-compose-hardening` |
| 7. A migration has invalid SQL. | `go test` | Refused as intended | `rb-07-migration-invalid-sql` |
| 7. A migration drops a column the app still uses. | `go test`, through SQLite's own refusal | Refused as intended | `rb-07-migration-drops-column` |
| 7. A valid migration deletes every existing request. | `go test` and kitlint | Not refused | `rb-07-migration-deletes-records` |
| 7. The same migration, on kit v0.15.0. | TestMigrationsKeepData, in `go test` | Refused as intended | `rb-07-migration-deletes-records-v0.15.0` |
| 8. A blue/green candidate fails its readiness check. | The deploy engine's tests, unmerged scaffold #295 | Refused as intended | `rb-08-unhealthy-engine-candidate` |
| 8. A release that changed an image fails verification, in the engine. | The deploy engine's tests, unmerged scaffold #295 | Not refused | `rb-08-unhealthy-engine-image-change` |
| 8. A release that changed an image fails its probes, on the merged wrapper. | test_vps_deploy.sh | Not refused | `rb-08-unhealthy-wrapper-image-change` |

## What the gaps mean

kitgate checks that the gateway enforces the access level each route declares. Before kit v0.15.0, a route declared with the wrong role therefore passed kitgate, and only the access matrix held the intended rule. From v0.15.0, each row of the matrix names its route, and kitgate compares the route's declared level with the matrix before it starts the stack (`rb-01-route-guard-kitgate-v0.15.0`).

A server warns about an undeclared outbound host until its owner sets `egress_enforced: true`, and only then holds the image back. The network-level refusal in #311 was not run here, because it needs a VM.

The app's tests start from an empty database, so before kit v0.15.0 a migration that destroyed existing records passed every check that ran. From v0.15.0, `testkit.Migrations` seeds rows before each migration and fails one that loses them, unless the migration carries a `destroys-data:` line and the decisions log records the decision, which stays `provisional: HARD:` until a person confirms it (`rb-07-migration-deletes-records-v0.15.0`). The earlier records stay in the catalogue, and the new records supersede them.

When an unhealthy release changed an image, the merged deploy wrapper keeps it live, exits with an error and sends an alert. It rolls back and holds a release only when no image or hook changed. The unmerged engine holds an unhealthy release only for services opted into blue/green.

## How to re-run each check

Copy the clean-room app to a scratch folder, plant the change shown at the top of the record's log, then run the command below from the copy's root. Never plant a defect in the clean-room app itself.

- TestAccessMatrix and the migration records: `go test -count=1 ./...`.
- The v0.15.0 records: move the copy to kit v0.15.0 first, adding the Route column to `design-docs/access-matrix.md` and `TestMigrationsKeepData` with `From: "0003"`, as the kit's "Upgrading from v0.14" says. For kitgate, build the image from the planted app with its own kit pin, and run `go run github.com/uppertoe/vps-app-kit/cmd/kitgate@v0.15.0` from the upgraded copy's root.
- kitgate: build the copy with `docker build -t rejected-d1:local .`, then run `go run github.com/uppertoe/vps-app-kit/cmd/kitgate@v0.11.1 -image rejected-d1:local -port 28443 -inside-port 28444`. Choose ports that no other run is using.
- kitlint: `go run github.com/uppertoe/vps-app-kit/cmd/kitlint@v0.11.1 all .`.
- The publish gate: take the `run` script of the step with `id: hard` from `.github/workflows/app-ci.yml` at kit commit db85fac, and run it with bash in the bookings copy.
- check-app-declarations.py: write the declaration with `go run ./cmd/server -declaration` (for defect 3, after pointing go.mod at kit #76's head with `go mod edit -replace`). Make a server folder holding `apps/<app>/docker-compose.yml` with the image pinned by digest, the app's snippet, `ansible/inventory.yml` with `provision_data_class: personal` and `.scaffold-server.yml`. Put the declaration in a JSON file keyed by the image reference, then run `python3 -I scripts/server/check-app-declarations.py --root SERVER --labels FIXTURE.json --holds holds.tsv` from scaffold #346's head.
- gitleaks: commit a key pair made at run time from random characters, then run `docker run --rm -v "$PWD:/repo:ro" zricethezav/gitleaks:v8.30.1@sha256:c00b6bd0aeb3071cbcb79009cb16a60dd9e0a7c60e2be9ab65d25e6bc8abbb7f detect --source /repo --no-banner --redact`. Never commit a real key, and never keep the fake one.
- check-compose-hardening.py: in `deploy/apps/requests`, run `docker compose -p requests config --format json > config.json`, then run `python3 -I ansible/files/compose-audit/check-compose-hardening.py --compose-config config.json --compose-project requests` from scaffold main.
- The deploy engine: in scaffold #295's `deployd` folder, run `go test -count=1 -v -run 'TestCandidateNotReadyKeepsOld|TestCandidateServesWrongReleaseMovesCaddyBack|TestCrashWhileACandidateFails|TestVerifyFailureWithImageChangeStaysLive' ./internal/engine/`.
- The deploy wrapper: from scaffold main, run the Deploy Wrapper CI job's `docker run` command, which runs `ansible/roles/deploy-user/files/test_vps_deploy.sh` in the pinned ubuntu:24.04 image.
