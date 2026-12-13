# The living demonstration: specification v0.4

**Draft 0.4 · 7 December 2026 · owner's answers of 7 December applied (see the roadmap, section 4)**

This specification merges two sources and supersedes both as the plan everyone builds from.

- **The owner's living-demonstration document** (7 December 2026), kept verbatim in [living-demonstration-owner.md](living-demonstration-owner.md). It is the source of truth for the ambition, the visitor journey and the 45 acceptance criteria.
- **The reference-application specification v0.3** (6 December 2026), kept in [backbar-reference-applications-v0.3.md](backbar-reference-applications-v0.3.md). It remains the source for the per-app briefs, the isolation and identity model, Monitor's evidence rules and the testing contract, and this document cites it by section rather than copying it.

The owner added two clarifications on 7 December 2026, and they shape every section below.

1. "We don't need to over-build the demos, but we should try to incorporate this in as seamless a way as we can into the sailing club idea." The club comes first. Every idea in the owner's document appears inside South Bay Sailing Club as a natural part of using it, and the launch carries the smallest set of apps that makes the journey work end to end.
2. "Where we can, the demos should demonstrate a wide variety of ideas (e.g. live mailbox, VPS performance etc.) alongside the actual sailing app." Breadth of ideas matters more than depth in any one. Each idea is shown live, in the lightest honest form that fits the club.

The component names are Machine (the server's build, hardening, updates, backups and recovery), Theatre (each organisation's server repository), Induction (commissioning), Interlock (sign-in and access), Circuit (the app library), Gas (the app template), Block (the site template), Label (the design packs) and Monitor, which the club calls Observatory. Where v0.3 says General, Regional or Vapour, read Gas, Block and Theatre.

The checklist against the 45 criteria is in [living-demo-checklist.md](living-demo-checklist.md). The capability roadmap, the build order and the decisions for the owner are in [living-demo-roadmap.md](living-demo-roadmap.md).

## 1. The concept

South Bay Sailing Club is a fictional organisation running its whole suite of software on one small Backbar server at backbar.run. The organisation, its members and its records are fictional. The engineering is not: the sign-in is Interlock's, the email is really sent and captured, the backups are real backups, and every operational number comes from the server itself.

A visitor with no knowledge of Backbar spends five minutes using the club and comes away understanding five things: what Backbar enables, what it costs, how it protects data, how its apps are made and how it maintains itself. The visitor meets each of these by using the club before reading about it.

Three perspectives look at one environment, never three separate demonstrations.

| Perspective | What the visitor does | Where it lives |
|---|---|---|
| Explore | Uses the club as a member, a volunteer or the club's administrator | The club's website and its apps |
| Create | Sees how each app was built, and takes the template or a brief to their own coding agent | "How this was built" on every app, and the build journal |
| Operate | Inspects the real server: its resources, costs, maintenance, recovery and security evidence | Observatory, the club's "how our systems run" page |

The demonstration is itself Backbar's most impressive application. It is built with Backbar's ordinary mechanisms and deployed by the ordinary install, so an improvement to Machine, Interlock, Circuit or Gas reaches it through normal maintenance and never through a change made by hand on the server.

## 2. Every idea, placed in the club

This table is the core of v0.4. Each idea from the owner's document has one home in the club, one cheapest honest form for the launch, and the existing piece it reuses. An idea shown in a lighter form is labelled with what it does and does not show; it is never presented as more than it is.

| Idea | Where it appears in the club | Cheapest honest form at launch | Reuses |
|---|---|---|---|
| No registration, automatic identity | "Visit the club" on the club's website gives the visitor a private visit with three club members to be | The Front desk app creates a workspace and three personas through Interlock's internal API; no email is typed anywhere | Interlock's invitation flow; [gateway-demo-sign-in.md](gateway-demo-sign-in.md) |
| Real sign-in with an integrated inbox | Interlock's own sign-in page, with the club's inbox open beside it | Interlock's demonstration build sends a real code over SMTP to a capture-only listener in the Front desk; the visitor copies the code and verifies it as anyone would | Interlock's OTP, limits and sessions |
| The mailbox | The club's inbox, part of the Front desk | Plain-text messages per persona; sign-in codes, booking confirmations and request updates | Circuit's `mail` package, pointed at the capture listener |
| Identity switching | "Who's at the club today" in the companion | Choosing another member starts a new real sign-in for that persona | The same sign-in path |
| Tangible access control | The ordinary pages of Bookings and Requests, and a short guided challenge on the Front desk | The denial is the app's own 404 or 403 from Circuit's ownership check, with a "Why was this refused?" link to the app's access matrix | Circuit ownership, the access matrices |
| Other visitors visible | The clubhouse noticeboard on the club's homepage | A fixed vocabulary of sanitised events, such as "Visitor 7F2 reserved a dinghy", with counts | Circuit's job queue; Front desk |
| Workspaces that persist | "Your visit" in the companion: when it started, when it ends, and a reset | Circuit tenancy confines every record; the Front desk evicts the oldest inactive visit | Circuit #48 (tenancy) |
| Observatory | "How our systems run", linked from the club's footer and from every app's companion | Monitor, already built, on its own subdomain, in the Datasheet pack | backbar-dev/monitor and monitor-collector |
| Per-app detail | Each app's row in Observatory: memory, version, health, last backup, update history, declared capabilities | The collector's services and deployment records, joined to each app's declaration | The collector; Gas declarations |
| Live performance | Observatory's front page: memory, CPU, disk and request rate, with live organic traffic | The collector's live samples; request rate and latency once the collector reads Caddy's log | The collector |
| Load proven | "Can one small server cope?" in Observatory | One published benchmark run on an identical disposable server, with its script, mix and method; repeated after major releases | The Hetzner drill boxes; `make perf` |
| Actual costs | "What this costs" in Observatory, also summarised in the club's footer | A monthly cost ledger of evidence records, each linked to its invoice line, with the club's ordinary cost kept apart from the demonstration's test spend | backbar.evidence/1 |
| Maintenance timeline | "Backbar at work" in Observatory, and its latest three entries on the noticeboard | Events from the deploy history, backups, host maintenance, rejected candidates and drills, each linked to its evidence, failures included | The collector; the interventions ledger (#330) |
| Recovery drills | "Could the club survive losing its server?" in Observatory | Every drill attempt on a Hetzner box published as a record, the failures included; witness records and timings once the restore stage exists | Machine's drill boxes |
| Security evidence | "How the club's data is protected" in Observatory | A catalogue of individual claims in the eight categories, each a record with scope, method, date, release and outcome; stale evidence flagged; no overall score | backbar.evidence/1; the collector's assurance suites |
| How each app was built | A quiet "How this was built" link in every app's footer | The app's page in the build journal: the brief, the time, the human decisions, the tests that failed first, the source and the handover | backbar-dev/build-journal; `sessions/` |
| Safe by default | "What the platform refuses" in the build journal | The rejected-builds catalogue, with real runs and the gaps they found | `rejected-builds/` |
| AI absent at runtime | One line on every "How this was built" page, and a claim in the security catalogue | Each app's declaration names no outbound host; the server enforces egress; the claim links both | Gas declarations; `egress_enforced` |
| Deployment traced | "From declaration to running app" on each app's build-journal page | The app's real handover file beside the generated server files and the deploy record | `make handover`; register-app |
| Secrets | "How secrets are kept" in Observatory (launch-optional) | One synthetic secret declared by one app, encrypted in Git, readable only by that app, with one recorded rotation | SOPS; Machine's rotation work |
| Handover and succession | The build journal's handover records (launch); the succession drill (after launch) | One handover record per launch app | Gas #44; Machine #339 |
| External app | Club notices: pushes to the visitor's phone or browser, such as "Your boat is ready" | ntfy, the unmodified upstream image, registered through the bring-your-own-app path; a separate instance from the server's own alert channel | Machine #368 (register-app); ntfy's hardened compose from existing servers |
| External availability | A line on Observatory's front page: "Checked from outside the server" | The owner's off-site status checker probes backbar.run, and its record is linked | The existing dead-man check |
| Create your own | "Make your own" in Backbar's Create section | The Gas template and each app's brief, with a copy button | Gas; the briefs in this repository |

## 3. The site and its navigation

The apex, backbar.run, is Backbar's own site, with three navigation items: Explore, Create and Operate. It frames the club rather than competing with it.

- **Explore** leads straight to the club's website at `southbay.backbar.run`, which is the club's own front door, in the club's own identity.
- **Create** leads to the build journal: how each app was built, what the platform refuses, and how to make your own.
- **Operate** leads to Observatory, Monitor on `monitor.backbar.run`, which the club's website also links as "how our systems run".

Progressive disclosure runs through every page, as the owner's section 23 sets out. Each row below names the link that uncovers the next layer.

| What the visitor sees | The link | What it uncovers |
|---|---|---|
| A boat booking | "How this was built" | The source, the brief and the correctness tests |
| A sign-in email | "Under the bonnet" in the companion | Interlock's sign-in, the capture transport and the SMTP path |
| An access denial | "Why was this refused?" | The app's access matrix row and the ownership rule |
| A fast page | Observatory | The resource use and the benchmark |
| An update | The timeline entry | The build, verification and deploy record |
| A backup status | The timeline entry | The snapshot record and the latest drill |
| The monthly cost | "What this costs" | The itemised ledger |
| A working app | "How this was built" | The original brief and the development record |

## 4. The visitor journey

| Step | What happens | Where |
|---|---|---|
| 1. Arrive | The club's website opens with its season, its fleet, its noticeboard and a strip of live server figures | `southbay.backbar.run`, a Block site |
| 2. Explore | The visitor chooses "Visit the club" or opens any app; the Front desk gives them a private visit and three members | The Front desk |
| 3. Authenticate | Interlock's sign-in page shows the chosen member's name; the code arrives in the club's inbox beside it; the visitor enters it | Interlock's demonstration build |
| 4. Use | The visitor books a dinghy, reports a broken tiller, or, as the volunteer, picks up the repair | Bookings, Requests |
| 5. Experiment | The visitor switches member and tries to cancel the booking; the app refuses, and says why | The companion; the apps |
| 6. Discover | "How this was built" shows how the app was made, tested and deployed | The build journal |
| 7. Inspect | Observatory shows the server, its costs, its maintenance and its recovery history | Observatory |
| 8. Create | The visitor copies a brief or takes the template to their own coding agent | The build journal's "Make your own" |

The journey must feel like exploring a real club, never like completing a tutorial. Nothing in steps 1 to 4 explains Backbar; the companion and the "How this was built" links are there for the visitor who becomes curious.

## 5. The apps

### 5.1 The launch set

The launch set is the smallest one that carries the whole journey and gives each of the three identities something real to do. Every other app follows after launch, each built the same way.

| App | Built with | Pack | Why it is in the launch set |
|---|---|---|---|
| The club's website and handbook | Block, one site with members-only sections | The club's own pack (Sailcloth family) | The front door, the noticeboard, the live strip, and protected static content in one site |
| Front desk | Gas, built by a builder with reviewer-first tests (not clean-room) | Sailcloth | The visit, the personas, the inbox, the companion and the noticeboard |
| Bookings | Gas, clean-room | Sailcloth | Concurrency, calendars, a confirmation email, and the clearest permission challenge |
| Requests | Gas, clean-room | Sailcloth for members, Chartroom for the volunteer's queue | State transitions, notifications, and the volunteer's work |
| Observatory | Monitor, already built | Datasheet | The server, the costs, the timeline, the drills and the security evidence |
| Club notices | ntfy, an external app (unmodified upstream image) | Its own | Interoperability with software not built with Gas, and a second real notification channel |
| The build journal | Block, already built | Its own | "How this was built", the rejected builds, and "Make your own" |

Register is **launch-optional**. It was built in clean-room round 4 and needs nothing new except tenancy, so a fresh rebuild is cheap; its photos wait for attachments, and it launches without them if it launches at all.

### 5.2 After launch

Roster, Directory, Learning, Survey and Approvals follow, in the order the platform capabilities they need become available (see the roadmap). Each keeps its v0.3 brief (section 4), raised by the owner's table in section 3 of the living-demonstration document:

| App | What the owner's table adds to v0.3 | Needs first |
|---|---|---|
| Register | Audit trails and attachments (asset photos, inspection records) | Attachments |
| Roster | Recurrence and assignment; the volunteer's duties | Recurrence helpers, revocable feed tokens |
| Directory | Members and qualifications; privacy and search | Nothing new beyond tenancy |
| Approvals | Multi-stage workflows; the club admin approves expenditure | Workflow states in testkit (partly done), attachments |
| Learning | Assessments and qualifications; progress and record ownership | Certificates (print) |
| Survey | Club polls; anonymous submissions and aggregation | Anonymous records, charts |

### 5.3 What every launch app adds to its v0.3 brief

Each launch app keeps its v0.3 brief, access matrix and acceptance criteria unchanged, and adds the following.

- **The three identities.** The matrix carries the club's three roles beside v0.3's columns: Member, Volunteer and Club admin (section 6). The Another tenant column from Circuit's tenancy stays, with every cell `no`.
- **Notifications.** Each app sends at least one real message to the club's inbox through Circuit's `mail` package and job queue. Bookings sends a confirmation and a cancellation; Requests sends an update when a request changes state.
- **Noticeboard events.** Each app declares its noticeboard events from the fixed vocabulary (section 8) and emits them through the job queue. An app never sends free text.
- **The companion and the footer.** Each app shows a "How this was built" link in its footer, and takes part in the companion in whatever form the companion's design settles on (section 5.10).
- **Seed data.** Each app seeds the club's baseline from [shared/organisation.md](../shared/organisation.md) so that the club looks as though it has run for years: bookings back through last season, closed requests with their histories, and a few open ones.

### 5.4 Bookings (v0.3 brief 01)

The v0.3 brief, the owner's decisions in [bookings/SPEC.md](../bookings/SPEC.md) (half-day boat sessions, hourly rooms, two upcoming boat bookings, 14 days ahead, `Australia/Melbourne`, occupied slots showing times only) and the acceptance criteria stand. Added for v0.4:

- the confirmation and cancellation emails to the persona's inbox;
- the noticeboard events `booking.made` and `booking.cancelled`;
- the challenge: a booking made by the Member cannot be cancelled by the Volunteer, and the refusal links to its matrix row;
- an `.ics` download for one booking (v0.3's "calendar download"); a subscription feed waits for revocable feed tokens.

### 5.5 Requests (v0.3 brief 04)

The v0.3 brief and acceptance criteria stand, including the ownership mutation testing. Added for v0.4:

- the Volunteer is the club's bosun for the visit, who sees maintenance requests assigned to them and moves them through their states; the Club admin assigns and prioritises;
- a status change emails the requester;
- the noticeboard events `request.submitted` and `request.resolved`;
- the challenge: the Volunteer cannot edit the Member's request text, and cannot read the Club admin's internal notes.

### 5.6 The club's website and handbook (v0.3 briefs 09 and the Website row)

The owner's table lists Handbook and Website separately. v0.4 recommends one Block site with members-only sections, which shows protected static content and public content in one place and costs one container less. The v0.3 acceptance criteria for Handbook stand: restricted content never appears in public indexes, RSS, sitemaps, generated files or alternate routes.

Browser editing by visitors is not in the launch. The "How this was built" page for the site shows its real edit history. Workspace-scoped editing (v0.3 milestone 5.2) follows after launch.

### 5.7 Front desk (v0.3 Portal and demo mailbox)

The Front desk merges three things v0.3 kept apart: the demo coordinator, the mailbox and the Portal's launcher. It is one Gas app, because one database holds the workspace state, the personas' addresses and the captured mail, and one origin keeps the inbox's credential away from every other app.

- **The visit.** v0.3 sections 2, 9 and 10 stand for the workspace, its credential, the handoff to Interlock, retention, admission and the concurrency cap, and eviction with tombstones.
- **The inbox.** The v0.3 mailbox section stands. The capture listener accepts mail only from Interlock's demonstration build and from the club's apps, on internal networks, only for live personas, and delivers nothing outside. The capture service is never an open relay, and one visitor can never read another's mail.
- **The companion pages.** Identity ("who's at the club today"), Inbox, and "Under the bonnet", which explains in a few sentences what the visitor just did and links to the evidence.
- **The noticeboard.** The Front desk receives events from the apps, checks each against the declared vocabulary, and publishes a public, cached feed and counts.
- **Not clean-room.** The Front desk holds the demonstration's security-critical state, so it is built by a builder against an independent reviewer's tests, as plan.md already decided for the coordinator and mailbox.

### 5.10 The companion: the desk beside the club (owner, 7 December 2026)

The owner chose option A from the companion prototypes ([design/companion/](design/companion/companion.md)). The Front desk owns the page at `frontdesk.backbar.run`: a column for the visit (Identity, Inbox, Under the bonnet), which folds to a rail, sits beside a frame that shows the app or Interlock's sign-in page. The owner approved the companion's wording in companion.md with this option.

The owner's mitigations, which every builder applies:

- **Framing is narrow.** Only Interlock's demonstration build may be framed, and only by the Front desk's exact origin (`frame-ancestors https://frontdesk.backbar.run`, never `*`). The standard build keeps `frame-ancestors 'none'`, and a test proves it. Each club app may be framed only when it sets Circuit's opt-in framing setting to that one exact origin; without the setting nothing changes.
- **Back and deep links work as well as framing allows.** Each app posts its path and title, one way, to the Front desk's exact origin, and the Front desk keeps its own address and history in step, so a shared link reopens the same app page. The limits that remain are documented in companion.md.
- **Phones get one set of chrome.** On a phone the visit's column folds to a thin bar, and the inbox is reached by a notice that slides down when a message arrives, without covering the code field.
- **The inbox stays on the Front desk.** The visitor copies or types the code from the column beside the frame. No page reaches into another's frame, and no app ever loads another origin's script.

The club uses its text wordmark only; no mark is designed. Persona addresses use a readable form, such as `alex.morgan.k4q@demo.example.invalid`, still unique and never reassigned.

The Portal's catalogue, announcements and favourites from v0.3 are dropped from the launch. The club's website lists the apps, and the companion links between them.

### 5.8 Observatory (v0.3 brief 11, and the owner's Part IV)

Monitor already serves the summary, history, services, assurance and deployment pages from the collector's snapshot. v0.3's brief, section 9 and the owner's decisions in [monitor/SPEC.md](../monitor/SPEC.md) stand. v0.4 adds these pages, each reading backbar.evidence/1 records so that one renderer applies the honesty rules (section 11):

| Page | Contents | Source |
|---|---|---|
| One small server | Topology, and the live resource strip | The collector |
| Each app | Memory, version, health, last backup, update history, declared capabilities | The collector, joined to the app's declaration |
| Can one small server cope? | The benchmark runs and the live organic traffic, kept apart | Benchmark records; the collector |
| What this costs | The itemised monthly ledger, with the club's ordinary cost apart from the demonstration's test spend | Cost records |
| Backbar at work | The operational timeline, failures included | The collector; the interventions ledger |
| Could the club survive losing its server? | Every drill attempt, with its timings and outcome | Drill records |
| How the club's data is protected | The security evidence catalogue, in the owner's eight categories | Evidence records |
| Checked from outside the server | The external availability record | The off-site checker |

Observatory never shows a single score, and never shows a measurement it did not make.

### 5.9 Club notices (the external app)

The owner decided on 7 December 2026 that the external app is ntfy, not Planka, because Planka needs a custom fork to fit. ntfy is real third-party software (Apache-2.0 and GPL-2.0, dual-licensed), run as the unmodified upstream image, and brought in through Machine's bring-your-own-app path (a `handover.yaml` and register-app, #368). It is the club's real notification channel: the club's apps push notices such as "Your boat is ready" or "Racing postponed, wind over 25 knots", and a visitor can subscribe in the browser or on a phone.

- **A separate instance.** The club's ntfy is never the server's own alert channel. The operator's alerts stay on their existing instance, on an internal address.
- **Publishing.** Only the club's apps publish, over an internal network, each with its own write token supplied through SOPS. Visitors can never publish.
- **Subscribing.** The club's public topic (club notices) is readable by anyone. Each visit also gets a private topic whose name carries an unguessable random part, given to the visitor by the Front desk, for notices about that visit's own bookings and requests. The topic name is the only secret, so it never appears in a log, the noticeboard or a URL the club shares; topics expire with the visit.
- **The design is reviewed first.** ntfy's access-control file, the topic naming and the retention are written down and given to an independent reviewer before the build, since the per-visit topic is a capability URL.

## 6. Identities and access

Each visit has three personas, all created by Interlock for the Front desk. The owner's document names three roles; v0.3 named two members and an app administrator.

| Persona | Club role | What they can do | Ownership |
|---|---|---|---|
| Alex Morgan | Member | Book boats and rooms; report problems; read the handbook | Owns their own records |
| Jamie Chen | Volunteer | Everything a member does, plus the maintenance queue and assigned duties | Owns their own records, and is a second member for every ownership test |
| Taylor Reid | Club admin | Manage resources and bookings; assign requests; approve; read internal notes | Administers the club's apps within the visit |

The names are the owner's illustration, kept for every visit (decision 4 in the roadmap). Each visit's personas are separate people to the platform: their persona IDs, addresses and records are unique to the visit, and the noticeboard never shows their names.

The owner's access table (section 7 of the owner's document) is the visitor-facing summary. The Club admin is never an infrastructure administrator: no persona can configure the server, reach the server's shell, read a secret or change Interlock's policy, and Observatory's operator pages do not exist on the public site.

The guided challenge is offered on the Front desk as three short steps: make a booking as Alex, switch to Jamie, and try to cancel it. The refusal comes from Bookings' own ownership check, and the page says which rule refused it. A second challenge uses the Another tenant boundary: the visitor sees that their own Club admin cannot see a booking from another visit, except as an occupied slot.

## 7. Workspaces and retention

v0.3 section 10 stands: pseudonymous workspaces created automatically, three personas each, identical seed data, genuine persistence, bounded storage, activity and lifetime, the oldest inactive workspaces evicted first, a reset, read-only browsing when the concurrency cap is reached, and tombstones reapplied on restore. The owner's document adds one rule: the infrastructure telemetry, recovery history, maintenance records and cost history are never part of a workspace, and persist indefinitely.

## 8. The noticeboard

The noticeboard shows that other people are using the club, without publishing anything a visitor typed.

| Visibility class | What it holds | At launch |
|---|---|---|
| Private workspace data | Everything a visitor creates | Seen only within that visit |
| Sanitised activity events | Events from the fixed vocabulary, with a short visitor tag and a time | Public on the noticeboard |
| Community content | A guestbook or discussion | Not built; it would need moderation |

An event carries only its vocabulary name, a three-character tag derived from the workspace by a keyed hash, and the time rounded to the minute. The tag is not the workspace ID and cannot be reversed. Backbar's own events (a verified backup, an applied update) come from Observatory's timeline. Events expire with their workspace. The counts ("visitors this week", "bookings today") are labelled as current or lifetime, with their sample time.

The draft vocabulary is in the roadmap's wording list, for the owner's approval.

## 9. The mailbox and email

The v0.3 mailbox section stands, and the owner's section 6 adds the following.

- Interlock generates the real code, and it passes over a real SMTP path to a capture-only service.
- The same inbox receives the apps' own notifications.
- The capture service never relays, never delivers to the internet, and never lets one visitor read another's mail.
- A separate synthetic test proves real delivery through SES, run on a schedule from a non-demonstration sender to an address the operator controls, and published as an evidence record. It is launch-optional.

## 10. Create: how each app was built

Every app carries a "How this was built" link to its build-journal page, which holds:

| Field | Source | State today |
|---|---|---|
| The original brief, with a copy button | This repository | Exists for every app |
| Development time | The build journal, timed from the transcript | Recorded for Requests, Register and Bookings |
| AI expenditure | The session's token count, priced at the published rate on the day | Not recorded yet |
| Human decisions | The app's DECISIONS.md and the `provisional:` markers | Recorded |
| Tests that failed first, and the tests now | The build journal and the app's CI | Recorded |
| The source | The app's public repository | Not public yet for the clean-room apps |
| The development conversation, sanitised | Written report and excerpts (owner's decision of 2026-12-06) | Reports exist; excerpts not yet published |
| The handover declaration | The app's `make handover` output | Gas #44, open |

The independent-agent experiment is the clean-room process already in use. The owner's document asks for an agent given only the public documentation. The clean-room rounds so far used the templates and a brief, but the repositories were private and the agent ran on the owner's machine. For launch, one launch app is rebuilt by a fresh agent from the public repositories and the public brief alone, once they are public, and that round is the one published as the experiment.

Safe-by-default is shown by the rejected-builds catalogue, which already holds 18 real runs against 8 planted defects, including the gaps it found. AI's absence at runtime is shown by each app's declaration (no outbound hosts), the server's egress enforcement and kitlint's egress check, linked as one claim.

## 11. Evidence honest by construction

backbar.evidence/1 in [evidence/](../evidence/README.md) already implements the owner's section 25: source, observation time, scope, release, outcome, method, freshness limit and evidence link; missing is never zero; stale is never green; failures never vanish; synthetic, drill and development evidence are kept apart from organic, production and runtime evidence. Every number Observatory and the build journal show comes from a record that `validate.py` accepts. By the owner's decision of 7 December 2026 (item 19, option A), the format moves into Machine beside the collector after the owner has seen it in use on backbar.run.

External availability monitoring is the one addition: an off-site checker probes backbar.run, so the demonstration cannot stop reporting its own failures when its server is down.

## 12. Deployment, secrets and handover

- **The declaration traced.** Each launch app's build-journal page shows its handover file, the server files generated from it, and the deploy record of the release now running.
- **Secrets.** One launch app declares one synthetic secret. It is supplied through the ordinary SOPS path, stored encrypted in Git, readable only by that app, and rotated once by Machine's rotation script with the result recorded. This is launch-optional.
- **Handover.** Each launch app has a real creator-to-administrator handover record. The creator never had production SSH access, infrastructure secrets or the authority to deploy arbitrary workloads.
- **Succession.** The scheduled succession drill (Machine #339's handover drill) follows after launch.

## 13. Visual identity

The club has its own identity: maritime, understated, editorial and welcoming. Observatory is precise and instrument-like. The decided design language applies: the Sailcloth pack for members, Chartroom for staff and volunteers, Datasheet for Observatory, no pills, the edge strip as the only texture, Lucide symbols, and the LLM-look checklist. Each app's layout follows its purpose: Bookings looks like a booking app, the handbook is editorial, and Observatory is an instrument. The club's own brand pack (burgee, wordmark, colours) is still to be made, and every app uses the text wordmark until it exists.

## 14. Priorities

The owner's eight priorities stand. Items 1 to 5 are the core launch, item 6 starts at launch, and items 7 and 8 come after launch. Within the core launch, v0.4 applies the owner's clarifications: each item is met in its lightest honest form, and the checklist marks which criteria are core at launch, launch-optional or later.

## 15. Conflicts between the owner's document and v0.3

| # | Conflict | Recommendation |
|---|---|---|
| 1 | **The identities.** v0.3 gives each visit Member A, Member B and an app administrator, with generated names such as Silver Heron. The owner's document shows Member, Volunteer and Club admin, with ordinary names. | The owner's three roles, with the Volunteer serving as the second member in every ownership test. Fixed names in every visit (decision 4). |
| 2 | **Handbook and Website.** The owner lists them as two apps; v0.3 has one Handbook that is "public club website and protected member handbook". | One Block site with members-only sections (decision 2). |
| 3 | **The Portal.** v0.3 has a Gas Portal with a catalogue, announcements and favourites, plus a demo coordinator and a mailbox app. The owner's document has a Portal for "personalised application discovery" and a companion panel. | One Front desk app holds the visit, the inbox, the companion and the noticeboard; the catalogue, announcements and favourites are dropped from the launch. |
| 4 | **The homepage.** v0.3 makes the Block homepage the showcase, with a session launcher and mailbox widget. The owner's document has Backbar's site with Explore, Create and Operate, and the club inside it. | backbar.run is Backbar's site; the club's website is at `southbay.backbar.run`; the mailbox lives on the Front desk, not in a homepage widget (decision 3). |
| 5 | **Visitor-visible activity.** v0.3 allows a privacy-filtered summary of allowlisted events. The owner's document asks for a live feed of other visitors with a visitor tag. | The noticeboard as in section 8: the owner's feed, under v0.3's rules (no free text, no record IDs, expiry with the workspace). |
| 6 | **Load.** v0.3 forbids any public load generator and asks for benchmark scripts. The owner's document asks for live organic load and reproducible benchmarks on an identical disposable server. | No conflict in substance: the benchmark runs only on a Hetzner box, never against backbar.run, and live traffic is shown separately. |
| 7 | **Handbook editing.** v0.3 milestone 5 puts browser editing scoped to the workspace before the remaining apps. The owner lists "Hugo, content editing and publishing" for the Website. | No visitor editing at launch; the site's real edit history is shown; scoped editing follows after launch (decision 7). |
| 8 | **The external app.** v0.3 names Planka as optional; the owner's document makes an external app part of the ecosystem. | Decided (owner, 7 December): ntfy, the unmodified upstream image, through the bring-your-own-app path; Planka needs a custom fork to fit. |
| 9 | **Passkeys.** The owner's checklist asks for "genuine email and passkey flows"; v0.3 mentions only the emailed code. Interlock supports passkeys today. | The emailed code at launch; a passkey for the Club admin persona after launch, since a passkey on a short-lived visit is awkward to explain (checklist item 24). |
| 10 | **Milestone order.** plan.md's eight milestones put the homepage and Monitor first, then evidence, then identities. The owner's priorities put the experience first. | The build order in the roadmap, which starts the identity work at once because it is the longest path, while the website and Observatory are finished alongside it. |
| 11 | **Pacing.** The work queue's consolidation rule of 7 December says no new feature agents unless they retire a person-gate or fix a found defect. The demonstration needs new platform capabilities. | The owner decides (decision 1). |

## 16. What v0.3 keeps

These parts of v0.3 are unchanged by v0.4 and remain binding: the per-app briefs for the apps after launch (section 4), the shared design and testing contract (sections 3 and 5), the isolation rules (section 2, "Isolation and public access"), Monitor's evidence, provenance and trust boundary (section 9), the persistent identities, retention and lifecycle coordination (section 10), and the threat model in [threat-model.md](threat-model.md).
