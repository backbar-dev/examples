# Backbar comparative regression mining — reviewer handbook

**Prepared 7 December 2026. Status: test specifications, not executed assurance.**

Purpose: inherit engineering lessons from upstream incidents without inheriting upstream complexity. This package is intended for a separately authorised reviewer or agent operating on synthetic fixtures. It does not establish that Backbar has any of the upstream vulnerabilities. No production probing, live credentials, real user data or third-party destinations are required.

## Start here

1. Freeze the candidate's Git commit and all deployed image digests, Go toolchain, embedded SQLite version, browser version, htmx version and configuration. Record actual runtime versions, not merely intended pins.
2. Use `cases.md` to choose the relevant cases. P0 means first-pass high-consequence verification, P1 means next wave, P2 means conditional/future work. A case is not a risk finding until verified.
3. Run the baseline in the appropriate existing harness. Independently choose fixtures and keep the expected policy outside the candidate's control. Use synthetic marker values distinct for each user, app and release.
4. Add tests to the existing owning suite; do not create a competing security framework. Use `register.json` as a queue, not a claim of compliance. Record executions using `result-template.json`, or translate fields into Backbar's existing evidence schema.
5. For each test prove the allowed control works, the denied case is denied for the intended reason, and the oracle detects a deliberate harmless failure in a local fixture. Do not weaken any production control. Where mutation is impractical, document why.
6. Re-run on the fixed revision, preserve original failures and publish only sanitised evidence. Submit a reviewed PR; never automatically deploy a remediation.

## Existing harnesses and entry points

| Owner (current repository names) | Existing entry point / extension point |
|---|---|
| vps-base-template | `make security-lab`, `make security-lab-status`, `make security-lab-down`; `docs/security-lab.md` |
| vps-base-template | `make containment` (disposable VM only); `scripts/containment/README.md`, `expected.tsv` |
| vps-base-template | `bash backup/tests/integration/run_tests.sh` (Docker + restic); `ansible/roles/backup/files/test_sqlite_snapshot.py` |
| vps-base-template | `ansible/roles/deploy-user/files/test_vps_deploy.sh`, `test_vps_deploy_probes.sh`, `test_vps_deploy_precheck.py`, `test_vps_release.sh` |
| vps-scaffold-auth (Interlock) | `go test ./...`; `e2e/`, `internal/guardcontract/`, `internal/restoreguard/`, `docs/security-assumptions.md` |
| vps-app-kit | `go test ./...`; `secure/secure_test.go`, `egress/egress_test.go`, `cmd/kitgate`, `cmd/kitcompat`, `cmd/kitmutate` |
| vps-app-template | `internal/web/templates/layout.html`; application access matrix and `make ci` |
| vps-static-site-template | `make check`; `testdata/cases/`, `template-docs/the-leak-checks.md` |

Check each repository's own instructions and Makefile before running. The security lab uses loopback-only HTTPS and synthetic accounts with Mailpit; its generated status output gives the correct addresses and browser configuration. Do not disable certificate checking outside this lab. The containment harness is destructive to its own fixtures and must never be run on an occupied box.

## Test environments

- **U** unit test: no network except ephemeral loopback test servers; deterministic fixtures.
- **L** integrated security lab: real Caddy, Interlock, kit apps, synthetic account roles and static site.
- **B** browser: isolated browser profile in L; examine storage, history, network and actual rendered content.
- **V** disposable provisioned VM: fresh hardening, network lifecycle and resource tests; no real services or credentials.
- **R** recovery/deploy drill: disposable VM or integration fixture; local repository or dedicated synthetic object store, no production backup bucket.
- **D** design acceptance: not applicable to current implementation until feature exists.

## Result semantics

`pass`: executed against exact revision and all required assertions and positive controls satisfied. `fail`: reproducible violation. `error`: harness/setup/oracle failure. `not_checked`: not run. `not_applicable`: documented architectural reason. `accepted_exception`: explicit owner acceptance, not pass. Source coverage (test exists, configuration exists) is a separate field; it never implies execution. Do not infer absence of protection from absence of evidence.

A report must include observation timestamp, revision and image digests, fixture seed or hash, test command, environment, expected and actual outcome, independent oracle and control evidence, sanitised log path/hash, and next action. Map to ASVS/CIS/ISM controls only after the underlying property is understood. No aggregate security score: cases differ in severity, scope and independence.

## Review baseline

Tree object identifiers returned by GitHub during this review (not commit IDs; obtain actual commits at execution):

- vps-base-template: `4222e0c1c45e6a61f11c703c7a43a0b72f6f7131`
- vps-scaffold-auth: `148595d57468be4bea4ebe66945d6f4c7dd1215f`
- vps-app-kit: `73c1bef93406c35990010cd3128619ee74db6787`
- vps-app-template: `6b090ee25c74205d71c3fb94cc96bca99d96e08d`
- vps-static-site-template: `f4e87da85a4a99fd0ce3eca1cb3ad72d9bcf1e00`

Selected current source files and upstream primary advisories were read. The package does not include reproduced upstream exploits or claim a line-by-line audit. No tests in this package were executed. Earlier multipart patch is separate evidence and should be rerun on the actual repository. GitHub write access was denied during the preceding review; this package is for local handover, not an open PR.

## Recommended execution waves

- **Wave A — local integrated security:** CRM-001, 002, 007, 009, 010, 011, 012, 014, 016, 026. Establish the independent marker oracle once; reuse it. Run the existing lab smoke test before adding checks.
- **Wave B — disposable infrastructure:** CRM-017, 018, 019, 021, 022, 024, 025, 032. Check actual versions and applicability first; use throwaway credentials and isolated network witnesses. Do not run privileged fault injection on a laptop that hosts valuable services.
- **Wave C — deployment and upgrade:** CRM-008, 031. Exercise old/new versions and verify data as well as availability. Add interruption checkpoints to the existing deploy drill.
- **Wave D — unit and browser refinements:** remaining P1 cases, including prospective uploads only once implemented. Prioritise low-cost additions to existing tests before creating new harnesses.

P0 labels identify high-consequence properties, not a requirement to complete all 20 before any release. Agree release-blocking scope with the owner; a verified high-severity failure should be triaged before release. Start with five cases: CRM-001, 007, 014, 021 and 022.
