# Build plan

**Superseded in part (2026-12-07).** The owner's living-demonstration document is now the demonstration's specification. [living-demo-spec-v0.4.md](living-demo-spec-v0.4.md) merges it with v0.3, and [living-demo-roadmap.md](living-demo-roadmap.md) replaces the milestone order below. The scorecard, the difficulty log and the publishing rules in this plan still apply.

This plan sets out how the reference collection is built. Each milestone names the platform pieces it needs, in order, with a size for each. The plan also covers which apps fresh clean-room agents build, how the briefs, the source and the build sessions are published, and the decisions still open for the owner.

## The owner's direction (2026-12-06)

The owner set the direction below on 2026-12-06. It supersedes the first-slice ordering in section 6 of the specification, which remains in [the source of record](backbar-reference-applications-v0.3.md).

- **The demonstration is the centrepiece of Backbar's website.** It is "Backbar running Backbar": anyone can reproduce it from a public deployment manifest using the ordinary install, with no infrastructure that exists only for the demonstration.
- **The milestones come in this order:**
  1. the Block (the static website template) homepage and the Monitor (operational and security evidence) API;
  2. real infrastructure and security evidence;
  3. persistent identities and the embedded mailbox;
  4. Bookings, Requests and Register;
  5. Handbook with browser editing;
  6. the remaining apps;
  7. third-party software alongside;
  8. reproducible load and deployment benchmarks.
- **Each app card carries four links:** explore the app, read its original brief, read its source, and check its verification. The verification link covers the access matrix, the tests and the deployment evidence.
- **The briefs and the source stay private until launch,** and become public then. The agent sessions that build the apps are recorded, mistakes included, starting from the clean-room reports.
- **Capacity has a concurrency cap,** separate from the 30 retained workspaces. When the cap is reached, the demonstration admits visitors gracefully. Isolation is logical only, never a container per workspace.
- **Evidence is never a single security score.** Live measurements, CI results for the deployed release, periodic benchmarks, documented exceptions and items not yet checked are kept visibly separate.
- **Child tables under tenancy carry their own tenant column** (see [kit-tenant-scope.md](kit-tenant-scope.md)).
- **The demonstration stays on the staging server, and the rebuild drills move off it.** The drills, which hold production secrets while they run, move to a new, separate throwaway server that is reinstalled before each drill. Buying that server and moving the drills to it is a prerequisite before the demonstration goes public.
- **The persona sign-in is a separate build of the gateway.** One repository and one commit build both images, and a test proves the production image contains no demonstration code.
- **Each app's build sessions are published as a written report with selected excerpts.** The full transcripts stay private.
- **Bookings shows other workspaces' reservations as occupied slots, with times only,** through one published cross-workspace read, and the conflict check runs inside the write transaction.
- **Bookings' sessions and limits** (owner, 2026-12-07): boats by the half-day (08:00 to 12:30 and 13:00 to 17:30), rooms by the hour (08:00 to 22:00), and at most two upcoming boat bookings per member, up to 14 days ahead.
- **The club's time zone is `Australia/Melbourne`** (owner, 2026-12-07), in every app and fixture.
- **Monitor is on its own subdomain** (owner, 2026-12-07). Every app is on its own host and the Block site is on the apex domain, so the homepage reads Monitor's public API across origins. The specification's same-origin `/api/monitor/v1/` routes become Monitor's own host, with CORS for the homepage's origin on public, read-only requests and never with credentials.
- **Per-rule CIS detail, backup age and release identifiers are public** (owner, 2026-12-07), beside the aggregates. The exporter still withholds scanner messages, paths and settings.
- **Signed identity phase 2 must land before the demonstration goes public.** Apps then verify the gateway's signed assertion, and the tenant comes from its claim rather than from the header alone.

## Sizes

The sizes are working estimates for one agent session with the owner's reviews.

| Size | Meaning |
|---|---|
| S | About a day, including tests and review |
| M | Two to four days |
| L | One to two weeks, usually in several pull requests |

## The deployment

Every milestone deploys to one server built with the ordinary install: a server repository created from Vapour, on Machine's hardening, with the Caddy routes and the policy check every Backbar server has. The server repository becomes public at launch as the deployment manifest, with its secrets kept in SOPS and never published. Nothing in it is a special case for the demonstration. Where the demonstration needs a capability, such as captured mail or workspace tenancy, that capability is a general feature of a component, configured in the manifest.

| Piece | Repository | Size | Notes |
|---|---|---|---|
| D1. The demonstration's server repository, from Vapour, with its own domain, credentials, registry permissions and backup destination, deployed to the staging server | A new private server repository, public at launch | M | The staging server, by the owner's decision |
| D3. Buy a separate throwaway server for rebuild drills, reinstalled before each drill, and move the rebuild drills to it, so the staging server never holds production secrets again | Machine's drill runbook, and the owner's purchase | S | Required before the demonstration goes public |
| D2. A publication check before any repository goes public: a full-history secret scan, a scan for real names and addresses, and the licence | A script in Vapour, run locally | S | Runs once per repository at launch, and in CI afterwards |

## Milestone 1: the Block homepage and the Monitor API

The homepage is a Block site, served by Caddy, that stays useful when every dynamic app is down. Monitor is a Gas (the dynamic application template) app that serves the versioned JSON API and its detail pages from a snapshot the host publishes.

| Order | Piece | Repository | Depends on | Size |
|---|---|---|---|---|
| 1.1 | The snapshot format and schema, with fixture snapshots for testing | This repository, then Machine | Nothing | S |
| 1.2 | The host telemetry sampler: memory, CPU, disk, containers, restarts and per-app request aggregates from the Caddy log, at low priority on a timer | Machine | 1.1 | M |
| 1.3 | The exporter's core: validation, allowlisting, bounds, hashes and the atomic publication of a snapshot | Machine | 1.1 | M |
| 1.4 | Monitor, built against the fixture snapshots first, then the real ones: summary, history, services and deployments | A new Gas app | 1.1 | L |
| 1.5 | The homepage: introduction, architecture, installation, app catalogue, and the live resource strip with its loading, stale and unavailable states | A new Block site | 1.4 | M |
| 1.6 | The app cards' four links, with every link that is not yet live shown as not yet available | The homepage | 1.5 | S |

## Milestone 2: real infrastructure and security evidence

| Order | Piece | Repository | Depends on | Size |
|---|---|---|---|---|
| 2.1 | Turn on the weekly CIS scan, the Docker benchmark timer and the container policy timer for the demonstration server, after measuring the scan's memory | Machine, set in D1 | D1 | S |
| 2.2 | The exporter's assurance suites, each run published with its provenance, its exceptions and its items not checked | Machine | 1.3 | L |
| 2.3 | Digest-bound, machine-readable results from the gateway's CI, uploaded as a release asset | Interlock | Nothing | M |
| 2.4 | Safe live checks of the gateway through Caddy, run on the host: forged headers refused, roles enforced, expired sessions refused and replayed codes refused | Machine, with Interlock's help | D1 | M |
| 2.5 | Monitor's assurance pages, and the homepage's assurance strip | Monitor, the homepage | 2.2 | M |

## Milestone 3: persistent identities and the embedded mailbox

| Order | Piece | Repository | Depends on | Size |
|---|---|---|---|---|
| 3.1 | Tenancy in the kit, rebased onto the child-records work (#51), with child tables carrying their own tenant column | Circuit, PR #48 | #51 merged | M; drafted |
| 3.2 | `Remote-Tenant` in the guard snippets: deleted from the client's request, copied from the gateway's answer, and covered by the forward-auth CI test | Interlock | 3.1 | S |
| 3.3 | A check that allows `GATEWAY_SENDS_TENANT=true` only on a server whose `auth.caddy` deletes `Remote-Tenant` | Machine | 3.2 | S |
| 3.4 | The gateway's persona sign-in: personas through an internal API, the sign-in page without an address field, the capture transport, revocation and the stable `uid` | Interlock | 3.2 | L |
| 3.5 | Lifecycle in the kit: `Expire`, `Usage` and the internal lifecycle handlers, derived from the manifest | Circuit | 3.1 | M |
| 3.6 | The demo coordinator and the mailbox: workspaces, the workspace credential, handoffs, the inline panel, admission and the concurrency cap, and eviction with retries and tombstones | A new Gas app | 3.4, 3.5 | L |
| 3.7 | The homepage's session launcher and compact mailbox widget | The homepage | 3.6 | S |
| 3.8 | Signed identity phase 2: the kit verifies the gateway's assertion, with the tenant and `uid` as claims; required before the demonstration goes public | Circuit and Interlock | 3.1, 3.4 | L |

The persona sign-in is a separate build of the gateway, as the owner decided ([gateway-demo-sign-in.md](gateway-demo-sign-in.md)). One repository and one commit build both images, the deployment manifest chooses the demonstration image, and a test proves the production image contains no demonstration code.

## Milestone 4: Bookings, Requests and Register

| Order | Piece | Repository | Depends on | Size |
|---|---|---|---|---|
| 4.1 | Background jobs carrying the tenant, on the kit's job queue | Circuit | 3.1 | S |
| 4.2 | Requests, by a clean-room agent | A new Gas app | 3.1 to 3.6 | M |
| 4.3 | Register, by a clean-room agent | A new Gas app | 4.1 | M |
| 4.4 | Bookings, by a clean-room agent, with other workspaces' reservations shown as occupied slots (times only) through one published cross-workspace read, and the conflict check inside the write transaction | A new Gas app | 4.1 | L |

Section 10 asks that the scoped code and the workspace lifecycle be proven with Bookings and Requests before the collection expands. Requests goes first because its records fit the kit exactly and the owner asks it to exercise ownership mutation testing.

## Milestone 5: Handbook with browser editing

| Order | Piece | Repository | Depends on | Size |
|---|---|---|---|---|
| 5.1 | The Handbook site, by a clean-room agent from Block | A new Block site | Milestone 1 | M |
| 5.2 | Browser editing scoped to the workspace. Each workspace edits its own branch of an isolated synthetic repository, through the editor's broker (Port), and a build per workspace is previewed but never published to the public site. | Block's editor and builder | 3.6 | L |

Until 5.2 is safe, the specification allows a clearly labelled simulated editor. The public homepage is never editable by a visitor.

## Milestone 6: the remaining apps

| Order | Piece | Repository | Depends on | Size |
|---|---|---|---|---|
| 6.1 | The kit's attachment primitive: files stored by record key and served only after the record's check, with size and type limits | Circuit | 3.1 | M |
| 6.2 | Roster, Directory, Learning, Survey and Approvals, each by a clean-room agent | New Gas apps | 6.1 for Approvals; PDFs for Learning | M each; L for Approvals |
| 6.3 | The Portal's own pages: the catalogue, announcements and favourites | The Portal app | 3.6 | M |

## Milestone 7: third-party software alongside

| Order | Piece | Repository | Depends on | Size |
|---|---|---|---|---|
| 7.1 | Planka with PostgreSQL and synthetic boards for the club, signed in through the gateway with the existing Planka integration, deployed by the ordinary install | The server repository | Milestone 3 | M |

## Milestone 8: reproducible load and deployment benchmarks

| Order | Piece | Repository | Depends on | Size |
|---|---|---|---|---|
| 8.1 | The benchmark scripts: idle, normal and peak workloads for 1, 10 and 30 workspaces, with the concurrency cap reached, published with their methodology | This repository, with the kit's performance pack | Milestones 3 and 4 | L |
| 8.2 | Deployments under authenticated traffic, successful and failed, using blue/green where the app supports it, with the interruption measured | Machine and Vapour | Blue/green on Docker | L |
| 8.3 | The benchmark results as their own suite in Monitor | Monitor | 8.1 | S |

## Capacity

Two limits apply, and they are separate.

- **Retention** keeps the 30 most recently active workspaces, as section 10 says.
- **Concurrency** caps the number of workspaces active at once, and the number of requests in flight. The cap is set from the Milestone 8 measurements, not assumed. When it is reached, a new visitor sees a clear page offering read-only browsing of the club and a time to try again, and an active visitor is never cut off.

Isolation is logical only. Every workspace shares one container per app, separated by the kit's tenancy, and the demonstration never starts a container per workspace.

## Evidence

Monitor never shows a single security score. It keeps these kinds of evidence visibly separate, each with its own freshness:

| Kind | What it shows |
|---|---|
| Live measurements | What the host measures now: memory, CPU, traffic, latency and errors |
| CI results for the deployed release | Test and assurance results bound to the digest that is running, with a mismatch shown when they differ |
| Live assurance runs | The scans and safe checks that ran against the real host, each with its date and outcome |
| Periodic benchmarks | Load and deployment results, with their method, date and the release they measured |
| Documented exceptions | Each accepted exception, with its reason and the underlying result |
| Not yet checked | Every control or test that has not run, listed as such and never counted as a pass |

[monitor-evidence.md](monitor-evidence.md) sets out the snapshot fields that keep them apart.

## Publishing the briefs, the source and the build sessions

Each app card links to four things. The plan for each is below.

| Link | What it points to | Until launch | At launch |
|---|---|---|---|
| Explore | The running app | Live on the demonstration server, behind the gateway | Public |
| Brief | The app's folder in this repository: SPEC, DESIGN, ACCESS-MATRIX and ACCEPTANCE | Private | This repository becomes public |
| Source | The app's own repository | Private | Each repository becomes public after the publication check (D2) |
| Verification | A page for the deployed release: the access matrix, the test and mutation results, and the deployment evidence from Monitor | Built in Monitor, readable only behind the gateway | Public |

The agent sessions that build each app are recorded, mistakes included, because they are part of what the demonstration shows. By the owner's decision, each app's written report and selected excerpts are published, and the full transcripts stay private.

- **Recording.** Each session's transcript is exported when it ends, and kept privately.
- **The report.** It records the clean-room score (completion, the owner's interventions, convention violations, independent tests passing, maintainability by a second agent, and recovery from injected faults), the mistakes the agent made, and how each was found and fixed.
- **The excerpts.** They are chosen to show the mistakes and their fixes as well as the successes. Local paths, machine names and any credentials are removed by a script before anyone reads them.
- **Where they live.** The reports and excerpts are kept in `sessions/<app>/` in this repository, and the app's card links to them from its verification page.
- **The start.** The existing clean-room reports from round 1 are the first entries.

## The reference apps as the platform's acceptance test

The owner set this direction on 2026-12-06. The reference apps are an acceptance test of the platform, not a showcase polished by hand.

- **Who builds each app.** A fresh agent builds each app from its brief in this repository, the public templates, the brand pack and the CLI, and from nothing else. Until the CLI (Induction) exists, the templates' own scripts stand in for it.
- **What is recorded.** For each app and each round, `sessions/<app>/` records the time the build took, every human intervention, and the tests that failed first.
- **How a difficulty is handled.** Every unnecessary difficulty is triaged as the app's or the platform's. A platform difficulty is fixed in the platform, and then a fresh agent builds the app again.
- **What is never done.** Nobody polishes an app by hand to hide the evidence. A difficulty stays visible in the log until a re-run shows it gone.
- **What is tracked.** The scorecard below shows whether each app is easier to build than the last.
- **The licence.** The apps are licensed (MIT) and usable in their own right, as a small open-source catalogue for other organisations.

### Scorecard

The scorecard holds one row per app per round. A blank cell was not recorded in that round.

| Round | App | Completed | Time | Human interventions | Convention breaches | Tests that failed first |
|---|---|---|---|---|---|---|
| 2 | Recipe collection | Yes | | 9 | 5 | None in the matrix; kitmutate caught its mutation |
| 2 | Suggestion box | Yes | | 12 | 7 | kitmutate reported MISSED, a platform finding (2.3) |
| 3 | Requests | Yes: `make ci` passed (kitgate 129 passed, 0 failed), with the access matrix, kitmutate and every acceptance flow driven in Playwright; a second developer could maintain it | About 15 minutes (11:09 to 11:24 UTC on 2026-12-06); corrected on 2026-12-07 from about 74, see the note below | 3 hard stops (network, data class, outbound) and 6 soft calls, all logged as provisional | 7, all caught by the agent | Not in the builder's report; found afterwards in its transcript (2026-12-07): TestAccessMatrix (every list answered 500 from a table alias), the brand palette (a YAML list refused) and `make lint` (gofmt and staticcheck). Not done: seed and reset tests (the demo lifecycle is not built), `make perf` (k6 was not installed) and an unassigned filter |
| 4 | Register | Yes; a second developer could maintain it | 20 minutes (12:58 to 13:18 UTC on 2026-12-06), against about 15 for Requests | 0 hard stops, because the unattended `provisional: HARD:` path worked and left 3 markers, so the app is not deployed until a person confirms them; 12 soft calls, all logged | 4, all caught by the agent | TestAccessMatrix (500s from a shared partial); two mistakes in its own tests; browser_check (sideways scroll from `.visually-hidden` in a `<th>`); kitlint (6 warnings on SQL helpers without scopes); kitmutate `-ops` (MISSED, because a store test called `Records().Check` directly). Not done: tenancy, photos (no upload recipe), the burgee logo, a rate limit on damage reports, `make perf`, a WCAG audit and a member picker |
| 5 | Bookings | Yes; a second developer could maintain it, with the dense `grid()` as the weak spot. Concurrency was proven: of 40 parallel overlapping requests across two copies of the app sharing one database, exactly 1 committed and 39 answered 409, and kitmutate proved the check. Days when the clocks go forward and back were tested. | 24 minutes (20:44 to 21:08 UTC on 2026-12-06) | 0 hard stops, with 3 `provisional: HARD:` markers blocking the deploy; 13 soft calls | 1, caught by the agent | Two mistakes in its own tests (the DST expectations and the booking length); kitmutate MISSED nine times, from a store test outside the matrix, already fixed in kit #58 (see 5.8); one kitlint warning; two browser issues in the end-to-end tests (a `<dialog>` inside a `<p>`, and `<input type=time step>` taking its base from a prefilled value). Built on kit v0.12.0 and the template before #34, because it began 12 minutes before the kit v0.13 adoption merged |

**Correction (2026-12-07): Requests took about 15 minutes, not about 74.** The builder's report gave its time as "22:09 to 23:23 AEDT", and the scorecard took 74 minutes from that. The primary evidence disagrees. The builder's session transcript runs from 11:09:18 to 11:23:53 UTC on 2026-12-06 (22:09 to 22:23 AEDT), and the app's commits are dated 22:11:19, 22:11:29, 22:19:08 and 22:22:17 AEDT. The report's 23:23 is a slip for 22:23, and its own line "about 15 minutes wall-clock" agrees with the transcript. Requests therefore took about as long as Register (20 minutes) and Bookings (24 minutes), so the rounds do not show the fall in build time that the old figure suggested. Where a recorded figure disagrees with a transcript, a commit or a CI run, the primary evidence is used and the correction is noted.

The build journal (`sessions/<app>/round-<n>.json`) times every round the same way, from the first to the last entry of the session transcript: Requests 15 minutes, Register 21 and Bookings 24. Register's builder stopped its own timer 55 seconds before it sent its report, which gave the 20 minutes above.

### Difficulty log

Each finding has an ID of the form round.number, and a `Fixed by` entry that names the pull request. `Re-tested` says whether a fresh agent has built again since the fix. Until then, each fix is checked only by its own tests and the local CI. "Not traced" means the fix has not yet been matched to a pull request. Round 2 is the clean-room run of 2026-12-06 that built a recipe collection and a suggestion box. Round 3 is the Requests build.

| ID | App | Finding | App or platform | Fixed by | Re-tested |
|---|---|---|---|---|---|
| 2.1 | Recipe collection, suggestion box | A record shared one at a time, such as a shared recipe or a published suggestion, could not be expressed, so the build used `Unrestricted` and was never mutation-tested | Platform | kit #39 (`read_flag` and flagged cells) | Not yet |
| 2.2 | Suggestion box | There was no pattern for anonymous submissions into a table only moderators read, and no rate-limit recipe for a public form | Platform | kit #42 (the create mode, `CreateFor` needing an owner, and a limiter) | Not yet |
| 2.3 | Suggestion box | kitmutate reported MISSED for a check that the narrow route guard already covered, with a remedy that did not fit | Platform | kit #41 (a check behind the route's guard is reported as guarded) | Not yet |
| 2.4 | Both | The rule against deciding for the author had no provisional mode, so an unattended build had to stop 9 to 12 times | Platform | kit #35 (provisional decisions warn) | Yes, in round 3, which found the gap in 3.6 |
| 2.5 | Both | Health and organisation-specific wording ran through the template and the kit | Platform | kit #33; template #21 and #25 | Not yet |
| 2.6 | Suggestion box | The matrix's columns were fixed, so a moderator had to be headed Administrator, and two privileged roles could not both be shown | Platform | kit #45 (a column for each privileged role) | Not yet |
| 2.7 | Both | The rules that decide whether a matrix cell passes were only in the source | Platform | kit #35 (how a matrix cell passes) | Not yet |
| 2.8 | Both | The route that needs the user role was not in the template's docs, so the agent invented `/me` | Platform | template #26 | Not yet |
| 2.9 | Both | Removing the starter notes was unguided, and the browser check hard-coded them | Platform | template #26 | Not yet |
| 2.10 | Both | `make lint` was not all of CI | Platform | template #26 (`make ci`) | Not yet |
| 2.11 | Both | A placeholder privacy page passed lint | Platform | kit #35 | Not yet |
| 2.12 | Both | `init.sh` needed real GitHub identities even for a local trial | Platform | template #26 (`init.sh --offline`) | Not yet |
| 2.13 | Both | The brand-pack question assumed an organisation | Platform | Not traced; template #22 made packs pluggable | Not yet |
| 2.14 | Both | Public pages dropped the signed-in menu without saying so, and the browser check failed with an unhelpful traceback | Platform | Not traced | Not yet |
| 2.15 | Both | The README, `go.mod` and the kit tools named different Go versions | Platform | Not traced | Not yet |
| 2.16 | Both | `make check-generated` failed with only a diff, and was missing from the README's commands | Platform | Not traced | Not yet |
| 2.17 | Both | Gated pages answered 502 locally because the gateway ships disabled and needs SOPS secrets, and no doc said so | Platform | Not traced | Not yet |
| 3.1 | Requests | Child records (comments, events and notes) had no pattern, so the app reached them by hand through the request's grant | Platform | kit #51 (`child_of` and `parent`, `CreateUnder`, children seeded under other people's parents, a kitmutate `parent` run and a required foreign key); the template's recipe waits for the kit release | Not yet |
| 3.2 | Requests | The template did not wire the `-declaration` flag or the generate step that kitlint asks for | Platform | template #29 | Not yet |
| 3.3 | Requests | testkit could not express an action that needs a record in a given state, such as confirming a resolved request | Platform | kit #51 (`Action.In` and `Options.State`) | Not yet |
| 3.4 | Requests | The ownership conditions broke under a table alias | Platform | kit #51 (`Grant.WhereAs`, `Scope.WhereAs` and a kitlint warning) | Not yet |
| 3.5 | Requests | The palette format in `brand.yaml` did not match its docs: a YAML list failed to load, and an unquoted `#` was read as a comment | Platform | template #29 | Not yet |
| 3.6 | Requests | An unattended agent had no path for the three hard-to-undo decisions, and there was no single decisions log | Platform | template #29 (AGENTS.md, DECISIONS.md and the log in `design-docs/_index.md`) and kit #53 (`provisional: HARD:`) | Not yet |
| 3.7 | Requests | The dev sign-in stand-in had no display name, so local pages showed addresses instead of names | Platform | kit #52 | Not yet |
| 3.8 | Requests | The template's CI did not run kitmutate's `-ops`, or the mutation run on changes to the access rules, by default | Platform | template #29 | Not yet |
| 3.9 | Requests | The brief's confirm rule was inconsistent, its matrix did not match the kit's format, and `shared/` neither named the brand pack nor gave the palette in `brand.yaml`'s format | App (the brief) | examples c55a10d (Requests, Approvals, every matrix's tenancy note, and the brand section of `shared/design-contract.md`) | Not yet |
| 3.10 | Requests | A child record's parent column could be forged, found while fixing 3.1 | Platform | kit #51 | Not yet |
| 4.1 | Register | There was no recipe for recording on someone else's behalf, such as a loan an administrator records for a member | Platform | In progress (kit-cleanroom4) | Not yet |
| 4.2 | Register | kitmutate treated tests outside the matrix as the matrix's, so a store test that called `Records().Check` directly made `-ops` report MISSED | Platform | In progress (kit-cleanroom4) | Not yet |
| 4.3 | Register | There was no recipe for a table that everyone reads and only administrators change, or for seeding the administrator's records | Platform | In progress (kit-cleanroom4) | Not yet |
| 4.4 | Register | The README's first step assumes GitHub's "Use this template"; nothing says how to start a fresh copy offline | Platform | In progress (kit-cleanroom4) | Not yet |
| 4.5 | Register | The unattended path covered the seven decisions, but not the per-table rules and matrix cells that AGENTS.md also says to propose and wait on | Platform | In progress (kit-cleanroom4) | Not yet |
| 4.6 | Register | kitlint cut each provisional line at its first backtick, so the warnings read as fragments | Platform | In progress (kit-cleanroom4) | Not yet |
| 4.7 | Register | The `.visually-hidden` CSS made a table scroll sideways when used inside a `<th>` | Platform | In progress (kit-cleanroom4) | Not yet |
| 4.8 | Register | There is no upload recipe, so asset photos were left out | Platform | A design note only, in progress (kit-cleanroom4) | Not yet |
| 4.9 | Register | The brief's matrix lacked rows for pages the brief requires (labels, categories, locations and maintenance history), and gave one id to two actions; other briefs had the same gap | App (the brief) | examples dc92c05 | Not yet |
| 4.10 | Register | The brief linked to files in `docs/` that a clean-room builder cannot see | App (the brief) | examples dc92c05 (marked as background only; the Monitor snapshot format and the workspace rules moved into `shared/`) | Not yet |
| 4.11 | Register | The club's burgee and its Label pack are unpublished, and the brief did not say what to use meanwhile | App (the brief) | examples dc92c05 (a text wordmark, with `pack.name` empty) | Not yet |
| 5.1 | Bookings | There was no race-safe booking recipe; the agent built the transactional conflict check itself | Platform | In progress (kit-cleanroom5) | Not yet |
| 5.2 | Bookings | Dates, times and daylight saving had no guidance or helpers | Platform | In progress (kit-cleanroom5) | Not yet |
| 5.3 | Bookings | testkit's docs did not cover tables without an owner column | Platform | In progress (kit-cleanroom5) | Not yet |
| 5.4 | Bookings | There was no calendar or grid element in the UI | Platform | In progress (kit-cleanroom5) | Not yet |
| 5.5 | Bookings | kitlint misread multi-line provisional comments in YAML, and its raw-SQL heuristic was inconsistent | Platform | In progress (kit-cleanroom5) | Not yet |
| 5.6 | Bookings | Leftovers from the notes starter remained after its removal | Platform | In progress (kit-cleanroom5) | Not yet |
| 5.7 | Bookings | There was no recipe for booking on a member's behalf | Platform, fixed before the round and not counted against it | Fixed in kit v0.13 before the round began (see 4.1) | Not re-tested |
| 5.8 | Bookings | kitmutate's guidance did not cover a store test outside the matrix, which caused the nine MISSED results | Platform, fixed before the round and not counted against it | kit #58, before the round began (see 4.2) | Not re-tested |
| 5.9 | Bookings | The brief did not say whether opening hours and rules were per resource or club-wide, gave no session times, lacked the administrator's list pages, did not say plainly that occupied slots show times only, and did not say whether the role badge is shown; other briefs lacked list pages too | App (the brief) | examples ac7e9ea | Not yet |
| 5.10 | Bookings | The brief still pointed at a design note in `docs/` that builders are told not to read | App (the brief) | examples ac7e9ea | Not yet |

## Which apps clean-room agents build

A clean-room build gives a fresh agent the public templates (Gas and Block), the kit's released version and the app's folder in this repository, and nothing else.

| App | Clean-room build | Why | Size for the agent |
|---|---|---|---|
| Requests | Yes, first | Its records fit the kit exactly, and the owner asks it to exercise mutation testing | M |
| Register | Yes | Records, QR links and labels need nothing beyond the template | M |
| Bookings | Yes, after Requests | The transactional conflict check and the time-zone and DST tests are a harder benchmark | L |
| Handbook site | Yes | Block's template covers the site; the scoped editing (5.2) is platform work | M |
| Monitor | Yes, once the snapshot format is fixed | The app reads snapshots; the collector is platform work | L |
| Roster, Directory, Learning, Survey and Approvals | Yes | Each fits the kit once tenancy and attachments are released | M each |
| Portal pages | Yes | The catalogue, announcements and favourites are ordinary records | M |
| Demo coordinator and mailbox | No | They depend on the gateway's persona sign-in and on security decisions that need the owner | L |

Every clean-room build waits for the kit's tenancy release, since every app in the collection is workspace-scoped.

## Decisions for the owner

1. **The repository's name.** Does the repository keep its name, `examples`, which section 8 marks as subject to confirmation?
