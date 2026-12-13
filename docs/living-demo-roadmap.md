# The living demonstration: roadmap, build order and decisions

**7 December 2026 · the owner's answers applied (section 4)**

This note goes with [living-demo-spec-v0.4.md](living-demo-spec-v0.4.md) and [living-demo-checklist.md](living-demo-checklist.md). It sets out the platform capabilities each launch app needs, the order of work to the core launch, the external app, the decisions for the owner and the end-user wording the owner must approve. It supersedes the milestone order in [plan.md](plan.md); plan.md's scorecard, difficulty log and publishing rules still apply.

## 1. How each capability is built

Every capability follows the same path, and the build journal records each step.

1. **Reviewer first.** An independent reviewer writes the adversarial tests from the design before the build starts. Anything touching access, isolation or deploys is held to this.
2. **The build.** The builder works in its own worktree and passes the reviewer's tests before asking for review. The pull request carries `hold` from the moment it is sent for review.
3. **Heavy tests on a drill box.** Any test that needs a VM runs on a disposable Hetzner box within the enforced budget.
4. **Serial merges.** One merge at a time per repository, newest-rebased first, with no stacked pull requests.
5. **The proof.** The next clean-room app that needs the capability is built by a fresh agent from its brief alone, and the round is recorded in `sessions/`. A capability is finished when that round uses it without help.

## 2. The capability roadmap

The capabilities are sequenced platform-first. "Launch" marks those the launch set needs.

### Already in place

| ID | Capability | Where | Proven by |
|---|---|---|---|
| C8 | Workflow states in testkit (`Action.In`, `Options.State`) | Circuit #51, merged | To be proven by Requests' rebuild |
| C9 | Records added for someone else (`create: on_behalf:<role>`) | Circuit #57, merged | To be proven by Bookings' rebuild |
| C10 | Parent-owned records (`child_of`, `CreateUnder`) | Circuit #51, merged | To be proven by Requests' rebuild (comments) |
| — | Signed identity phase 2: apps verify Interlock's assertion | Circuit #56 and #64, merged; Interlock's ML-DSA-87 assertion merged | Every launch app |
| — | Dates, daylight saving and race-safe transactions | Circuit #66 and #67, merged | Bookings round 5, then its rebuild |
| — | Migrations that keep data, and the matrix naming each route | Circuit v0.15.0 and v0.16.0 | The rejected-builds re-runs |
| — | The job queue | Circuit #46, merged | C5 and C6 |

### Needed for the launch

| ID | Capability | Component | Size | Depends on | Proven by |
|---|---|---|---|---|---|
| C1 | **Tenancy.** Finish Circuit #48 (rebased onto #51, child tables with their own tenant column); Interlock copies `Remote-Tenant` from its answer and the guard snippets delete the client's copy (branch `fix/strip-remote-tenant`); the tenant as a claim in the signed assertion; Machine allows `GATEWAY_SENDS_TENANT=true` only where `auth.caddy` deletes the header | Circuit, Interlock, Machine | L | Nothing | Requests' rebuild |
| C2 | **Interlock's demonstration build.** The `demo` build tag, the persona API on the internal listener, `/demo/send`, the capture transport, the `uid` claim, and revocation with tombstones, as [gateway-demo-sign-in.md](gateway-demo-sign-in.md) proposes; the image label checked at deploy | Interlock, Machine's policy check | L | C1 | The Front desk |
| C4 | **Lifecycle in Circuit.** `ownership.Expire` and `ownership.Usage`, derived from the manifest, and internal lifecycle handlers reachable only by the Front desk's credential | Circuit | M | C1 | Requests' rebuild |
| C5 | **Notifications.** Circuit's `mail` package sends to a configured SMTP host on an internal network (today it speaks to SES or the log), queued through the job queue, to the persona's address | Circuit | S | C1 | Bookings' rebuild |
| C6 | **Noticeboard events.** An app declares its events from the fixed vocabulary in `app.yaml`; Circuit emits only the event name, the tenant tag and the minute, through the job queue, and drops it if the Front desk is down | Circuit | S | C1 | Bookings' rebuild |
| C7 | **Framing and the footer.** An opt-in Circuit setting naming ONE exact origin that may frame the app (`frame-ancestors`), refused at start-up if it is a wildcard, http, a path or another domain; with it on, a small same-origin script posts the app's path and title one way to that origin; and the "How this was built" footer link. Off by default, so no existing app changes | Circuit, Gas | S | C1 | Every launch app |
| C3 | **The Front desk.** The visit, personas, inbox with its capture listener, companion pages, noticeboard feed, admission and eviction. Duties found in Circuit's C4 and C5 reviews: call each app's lifecycle listener (`KIT_INTERNAL_ADDR`, :8081) only over an internal network per app that Caddy never joins; revoke the visitor's Interlock sessions before calling expire; re-expire evicted tenants after any restore; and check the capture transport's workspace header against the recipient's live workspace, with the readable persona-address grammar. From C6 and C7: expire already-sent noticeboard events with their workspace; drop events whose minute is far from the desk's clock; map resource keys to the approved words; accept framed addresses up to `/<app>` plus a 400-character path and a 1024-character query; read the location message's `path` and `query` as separate fields; never log the query or title. Circuit v0.18.0 (tenancy, claim only) to v0.21.0 (noticeboard events with resource keys) are released | A new Gas app, not clean-room | L | C1, C2, C4 | The integration run |
| C15 | **Observatory reads evidence records.** Monitor renders backbar.evidence/1 records, and joins each app's row to its declaration (capabilities, limits) | Monitor, collector | M | Nothing | Observatory on backbar.run |
| C16 | **The timeline.** The collector publishes deploys, backups, host maintenance, rejected candidates and interventions as dated events with evidence links, failures included | Collector; Machine #330 | M | Nothing | 32, 33, 38 |
| C17 | **The cost ledger.** Monthly cost records from invoices, with the club's ordinary cost apart from the test spend, and Observatory's cost page | This repository, Monitor | S | Nothing | 18 |
| C18 | **Load.** Request rate and latency from Caddy's log in the collector, and benchmark scripts (k6, the realistic mix) run on an identical Hetzner box and published as records | Collector, this repository | M | Launch apps | 20 |
| C19 | **External availability.** The off-site checker's history published as a record | The owner's checker, Monitor | S | Nothing | 23 |
| C20 | **The build journal per app.** A page per launch app with the brief, timings, decisions, tests, source, handover and rejected builds; "Make your own" | build-journal | M | Nothing | 9, 14 |
| C21 | **AI expenditure.** The capture tool counts each session's tokens and prices them at the day's rate | `shared/build-journal` | S | Nothing | 10 |
| C22 | **Handover records.** Gas #44 (`make handover`) and Machine #368 (register-app for any image) merged | Gas, Machine | M | Review | 13, 22, 40 |
| C23 | **Declarations at deploy.** Machine #259 and #346 merged, and `egress_enforced: true` on backbar.run | Machine, Theatre | M | Review | 16, 41 |
| C24 | **Assurance experiments, published.** Each drill attempt, the latest containment run, a handshake check and (optionally) one synthetic secret, each as an evidence record | Machine's drill boxes | M | C15 | 27, 28, 29, 35 |

### After launch

| ID | Capability | Component | Needed by |
|---|---|---|---|
| C11 | Attachments: files stored by record key, served only after the record's check, with size and type limits (designed in Circuit's `file-uploads.md`). Before it is built, its reviewer starts from the regression-mining acceptance spec, CRM-005 and CRM-006 in Machine PR #370 (docs/assurance/regression-mining): the backup race, orphans, path safety and crash order (T1 to T4), and the upload resource limits. Design finding CRM-005-F1 (a file deleted between the snapshot and the file copy is missing from the backup) was decided by the owner on 7 December 2026 as option (a): a deleted file's bytes are kept until every snapshot that might reference them has aged out, and only then does the sweep remove them. T1 to T4 and CRM-006's limits are the acceptance tests | Circuit | Register's photos, Approvals |
| C12 | Revocable calendar feed tokens, never logged | Circuit | Roster, Bookings' subscription |
| C13 | Anonymous records, building on Circuit #42's create mode | Circuit | Survey |
| C14 | Charts that meet the Datasheet pack's rules | Circuit, Label | Survey |
| C25 | Print layouts and certificates | Circuit, Label | Learning, Register's labels |
| C26 | Recurrence helpers on the wall clock | Circuit | Roster |
| C27 | Workspace-scoped site editing through the editor's broker | Block | The club's website |
| C28 | Passkey sign-in for the Club admin persona | Interlock | Criterion 24 |

## 3. The build order to the core launch

backbar.run is being provisioned now by the demo-host agent, and nothing below touches the server until the integration stage. The external app goes through the bring-your-own-app path the byo-app agent is building (Machine #368).

Circuit is a hot spot: C1, C4, C5, C6 and C7 all change it, and other agents have Circuit work queued (the kit's half of Interlock's contract v2). They therefore run one at a time, in that order. Interlock's C1 part and C2 are the gateway session's, also one at a time. Monitor, the collector, the build journal and the club's website are separate repositories and run in parallel.

| Stage | Work | Runs alongside | Ends when |
|---|---|---|---|
| 0 | The owner's decisions below; the club's wording approved | Nothing | The owner has answered |
| 1a | C1 in Circuit, then C4, C5, C6, C7, each reviewer-first and released | 1b, 1c, 1d | Circuit's release with tenancy, lifecycle, mail, events and the companion |
| 1b | C1's Interlock part, then C2, in the gateway session | 1a, 1c, 1d | Both Interlock images published from one commit, with the absence test |
| 1c | C15 to C19 in Monitor and the collector; C17's first ledger | 1a, 1b, 1d | Observatory's new pages against fixture records |
| 1d | The club's website (Block, members-only sections, the noticeboard and live strip against fixtures); C20 and C21 in the build journal | 1a, 1b, 1c | Both sites pass `make check` |
| 2 | C3, the Front desk, reviewer-first | C22, C23 merging | The Front desk's tests pass on a drill box with the Interlock demonstration image |
| 3 | Clean-room rebuilds by fresh agents, one at a time, on the released Circuit: Requests, then Bookings, then (optionally) Register | Nothing in Circuit or Gas | Each round recorded in `sessions/` |
| 4 | Integration on a Hetzner box: a full copy of backbar-run-server, the whole journey, the isolation tests, one benchmark run, one drill attempt | Nothing | The core checklist items pass on the box |
| 5 | Deploy to backbar.run through the ordinary signed push; ntfy through register-app | Nothing | Observatory shows real records from backbar.run |
| 6 | Publication: the deny-list scans, the repositories made public, the build-journal pages, the launch claims checked one by one against the checklist | Nothing | The owner approves the launch text |

**backbar.run is parked (coordinator, 7 December 2026).** Its secrets steps are blocked under the new agent key rules until a per-server key mechanism exists. Stages 1 to 4 go ahead on drill boxes and locally, and nothing depends on backbar.run being live. Stages 5 and 6 wait for the key mechanism, and stage 4's integration run on a Hetzner box stands in for the real host until then. Evidence from those runs is labelled as drill evidence, never as the demonstration's.

The longest path is C1 then C2 then C3. The identity work therefore starts first, while the website and Observatory are finished in parallel.

### The external app (decided)

The owner chose ntfy on 7 December 2026, because Planka needs a custom fork to fit. ntfy is the unmodified upstream image (Apache-2.0 and GPL-2.0, dual-licensed), already run hardened on our servers, brought in through register-app (Machine #368) with a `handover.yaml`, and it is the club's real notification channel. It runs as a separate instance from the server's own alert channel. The spec's section 5.9 sets out the topics and who may publish.

| ID | Capability | Component | Size | Depends on | Proven by |
|---|---|---|---|---|---|
| C30 | **Club notices.** ntfy's `handover.yaml` and its access-control file (public club topic, per-visit topics with an unguessable part, apps publish with their own tokens), reviewed before the build; Circuit's job queue posts a notice to a declared ntfy topic | Theatre (backbar-run-server), Circuit | S | C22 | Bookings' rebuild ("Your boat is ready") |

## 4. The owner's answers (7 December 2026)

| # | Question | Answer |
|---|---|---|
| 1 | Pacing | Approved: the demonstration's capabilities are an exception to the consolidation rule. |
| 2 | The launch set | Approved, except Planka (see 5). |
| 3 | The addresses | Approved: backbar.run is Backbar's site; `southbay.backbar.run` is the club; Observatory is `monitor.backbar.run`. |
| 4 | The three members | Approved: Alex Morgan (member), Jamie Chen (volunteer) and Taylor Reid (club admin) in every visit. |
| 5 | The external app | ntfy, not Planka, because Planka "needs a custom fork to fit". Unmodified upstream image, through the bring-your-own-app path. |
| 6 | The companion | Option A, the desk beside the club (decided after the prototypes, 7 December): the Front desk frames the app or Interlock's demo sign-in page beside the visit's column. Only Interlock's demo build may be framed, and only by the Front desk's exact origin; the standard build keeps `frame-ancestors 'none'` with a test. Back and deep links are kept in step as far as framing allows, with the limits documented; phones get one set of chrome. The companion strings in companion.md are approved with A. The club uses the text wordmark only, and persona addresses use the readable form. |
| 7 | Editing the club's website | Agreed: no visitor editing at launch. |
| 8 | What launch means | Agreed: launch when the 33 core criteria pass on backbar.run. |

### C29: the companion's design (done; refinement in progress)

The research and three prototypes are in examples #5. The owner chose A. companion-design is refining A's Back and deep-link behaviour, the phone layout and the sign-in frame as the design the Front desk's builder follows.

## 5. End-user wording the owner must approve

By the standing wording tiers, the owner approves all end-user text. Each builder collects its strings in the app's `STRINGS.md` and the lead sends them in one batch per app, shown on rendered pages. The lists below say what each app needs approved; the strings themselves come with the builds.

| App | Wording to approve |
|---|---|
| The club's website | The club's homepage and about pages; the members-only section notices; the noticeboard's heading, counts and empty state; the live strip's labels and its unavailable and stale states; the footer's "how our systems run" and cost lines |
| Front desk | "Visit the club" and the start of a visit; the three members' introductions; the inbox (empty, waiting for a code, a code arrived, expired); the companion's Identity, Inbox and "Under the bonnet" panels; the guided challenge's three steps and its result; reset and the end of a visit; the capacity page offering read-only browsing; the warning against entering real personal information |
| Interlock (demonstration build) | The persona sign-in page; the code page beside the inbox; the switch-member confirmation |
| Bookings | The confirmation and cancellation emails; the refusal message and "Why was this refused?"; any strings changed by the rebuild |
| Requests | The status-change emails; the refusal messages; the volunteer's queue |
| Observatory | The new pages' headings and explanations (server, each app, load, costs, timeline, drills, security evidence, external availability); Monitor's existing `STRINGS.md`, which still awaits approval |
| Build journal | The per-app pages, "Make your own" and the rejected-builds page, beyond the wording already approved |
| Backbar's site | The Explore, Create and Operate pages and the launch proposition, once the claims are verified |
| ntfy (Club notices) | The club's topic names and the notices' text ("Your boat is ready", "Racing postponed") |

### The noticeboard's vocabulary (owner's choice B; every line, fallback and resource word below approved by the owner on 7 December 2026)

The owner chose that noticeboard lines name the resource, from a fixed list. Each app declares its resource words in its manifest; an event carries only an event name, a resource key from that app's list, the workspace and the minute. The Front desk renders the line from an approved template and the approved word. An unknown or unmapped key falls back to the resource-free line, and nothing a visitor typed can ever reach the board (a reviewer's test proves it).

| Event | Line with a resource | Resource-free fallback |
|---|---|---|
| `booking.made` | Visitor 7F2 booked {resource}. | Visitor 7F2 made a booking. |
| `booking.cancelled` | Visitor 7F2 cancelled a booking for {resource}. | Visitor 7F2 cancelled a booking. |
| `request.submitted` | Visitor 7F2 reported a problem with {resource}. | Visitor 7F2 reported a problem. |
| `request.resolved` | Visitor 7F2 resolved a problem with {resource}. | Visitor 7F2 resolved a maintenance request. |
| `loan.made` (Register, if it launches) | Visitor 7F2 borrowed {resource}. | Visitor 7F2 borrowed some equipment. |
| `access.refused` | | Visitor 7F2 tested a permission, and the club refused it. |
| `visit.started` | | A new visitor arrived at the club. |
| `backup.verified` | | Backbar verified the latest backup. |
| `update.applied` | | Backbar applied an update. |
| `update.held` | | Backbar held back an update that failed its checks. |

The resource words, by app. Each is a category from the club's baseline in shared/organisation.md, never a single member's record:

| App | Key | Word |
|---|---|---|
| Bookings | `dinghy` | a dinghy |
| Bookings | `keelboat` | the keelboat |
| Bookings | `clubroom` | the clubroom |
| Bookings | `training_room` | the training room |
| Requests | `dinghy` | a dinghy |
| Requests | `keelboat` | the keelboat |
| Requests | `rescue_boat` | a rescue boat |
| Requests | `clubroom` | the clubroom |
| Requests | `boat_shed` | the boat shed |
| Requests | `ramp` | the launching ramp |
| Register | `buoyancy_aid` | a buoyancy aid |
| Register | `radio` | a marine radio |
| Register | `sail` | a training sail |

The visitor tag is three characters from a keyed hash of the visit.

## 6. Phase 2: the builders

The owner gave the go-ahead on 7 December 2026. At most four builders run at once.

| Builder | Scope | Repository | Starts |
|---|---|---|---|
| circuit-demo | C1 (rebase and finish #48), then C4, C5, C6 and the footer part of C7, one release each, each with its reviewer | Circuit | Now |
| The gateway session | C1's Interlock part, then C2, briefed from gateway-demo-sign-in.md | Interlock | Now |
| companion-design | C29: research and two or three prototypes, no build | Prototypes only | Now |
| observatory | C15 to C19, and the first cost ledger | monitor, monitor-collector | Now |
| club-site | The club's website, and C20 and C21 in the build journal | A new Block site; build-journal | When a slot frees |
| club-notices | C30, after Machine #368 merges | backbar-run-server (through a PR), Circuit after circuit-demo | After #368 |
| front-desk | C3, after C1, C2, C4 and C29 | A new Gas app | After those |
| Clean-room agents | Fresh agents per round, from the brief alone | New Gas apps | After the Circuit release |
