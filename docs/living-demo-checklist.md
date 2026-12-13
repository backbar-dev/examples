# The living demonstration: acceptance checklist

**State as of 7 December 2026**

These are the 45 criteria from section 27 of the owner's document ([living-demonstration-owner.md](living-demonstration-owner.md)), in the owner's order and wording. Each row gives the criterion's current state, its launch class, what it depends on, and the lightest honest form planned for it in [living-demo-spec-v0.4.md](living-demo-spec-v0.4.md).

The owner's rule applies: a launch claim is published only when its criterion is verified on backbar.run. Nothing below is marked done unless the evidence exists today, and no criterion is done yet in the integrated demonstration, because backbar.run is still being provisioned.

## How to read the columns

| Column | Values |
|---|---|
| State | **Not started**; **In progress**, with the pull request or repository; **Done**, with an evidence link. "Parts exist" means a component has the capability but the demonstration does not yet show it. |
| Class | **Core**: the club shows it naturally, and launch waits for it. **Optional**: shown at launch if ready, otherwise listed as not yet checked. **Later**: after launch, by the owner's priorities 6 to 8 or by the clarification not to over-build. |
| Depends on | Capability IDs from [living-demo-roadmap.md](living-demo-roadmap.md) (C1 onwards), or other criteria by number |

Abbreviations: Circuit is `uppertoe/vps-app-kit`, Gas is `uppertoe/vps-app-template`, Machine is `uppertoe/vps-base-template`, Interlock is `uppertoe/vps-scaffold-auth`.

## Totals

| Category | Criteria | Core | Optional | Later | Done |
|---|---|---|---|---|---|
| Visitor experience | 8 | 8 | 0 | 0 | 0 |
| Application creation | 8 | 7 | 0 | 1 | 0 |
| Infrastructure | 7 | 6 | 1 | 0 | 0 |
| Security and identity | 8 | 4 | 3 | 1 | 0 |
| Maintenance and recovery | 8 | 6 | 2 | 0 | 0 |
| Ownership and handover | 6 | 2 | 0 | 4 | 0 |
| **All** | **45** | **33** | **6** | **6** | **0** |

## Visitor experience

| # | Criterion | State | Class | Depends on | Lightest honest form |
|---|---|---|---|---|---|
| 1 | No personal information or registration required | Not started. The design is in [gateway-demo-sign-in.md](gateway-demo-sign-in.md). | Core | C2, C3 | The Front desk creates the visit; no field asks for an address |
| 2 | Private workspace created automatically | In progress: tenancy is a draft, [Circuit #48](https://github.com/uppertoe/vps-app-kit/pull/48); Circuit #73 already deletes `Remote-Tenant` on public routes. | Core | C1, C3, C4 | Circuit tenancy and the Front desk |
| 3 | Real OTP authentication with integrated inbox | Not started. Interlock's codes, limits and invitation flow exist; the demonstration build and capture transport do not. | Core | C2, C3 | Interlock's demonstration build, capture listener in the Front desk |
| 4 | Multiple identities and genuine access restrictions | Parts exist: access matrices pass in the clean-room apps (`sessions/`); identity switching is not built. | Core | C1, C2, C3 | Three personas; the guided challenge |
| 5 | Realistic seeded application data | In progress: the club's baseline is written in [shared/organisation.md](../shared/organisation.md); the apps' seeds cover part of it. | Core | 2 | Each launch app seeds from the baseline, back through last season |
| 6 | Visible sanitised activity from other visitors | Not started. | Core | C6, C3 | The noticeboard's fixed vocabulary |
| 7 | Consistent, professional visual design | In progress: the Sailcloth, Chartroom and Datasheet packs are decided ([design/directions-4.md](design/directions-4.md)); the club's own brand pack is not made. | Core | Label | The packs by role; the text wordmark until the burgee exists |
| 8 | Mobile and keyboard-accessible experience | Parts exist: Gas's browser check and Monitor's `TestThemeContrast`; no audit of the integrated journey. | Core | All launch apps | A keyboard and phone walk-through of the journey, recorded as evidence |

## Application creation

| # | Criterion | State | Class | Depends on | Lightest honest form |
|---|---|---|---|---|---|
| 9 | Original prompts and development records | In progress: three rounds recorded in `sessions/`; the build-journal site exists ([backbar-dev/build-journal](https://github.com/backbar-dev/build-journal)) and is not published. | Core | C20 | The build-journal page for each launch app |
| 10 | Measured human time and AI expenditure | In progress: time and interventions are measured for three rounds; AI expenditure is not recorded. | Core | C21 | Token counts from each transcript, priced on the day |
| 11 | Independent coding-agent creation experiment | In progress: clean-room rounds 2 to 5 built apps from the templates and a brief; none yet from public documentation alone. | Core | 12 | One launch app rebuilt from the public repositories and brief only |
| 12 | Complete source repositories | In progress: Monitor, the collector, the website and the build journal are public; the clean-room apps are local only. | Core | Publication check | Each launch app public after the deny-list scan |
| 13 | Real handover artefacts | In progress: `make handover` is [Gas #44](https://github.com/uppertoe/vps-app-template/pull/44); register-app's handover is [Machine #368](https://github.com/uppertoe/vps-base-template/pull/368) (hold). | Core | C22 | One handover record per launch app |
| 14 | Rejected unsafe application builds | In progress: 18 real runs against 8 defects in [rejected-builds/catalogue.json](../rejected-builds/catalogue.json), including the gaps found; not yet published. | Core | 9 | The catalogue on the build journal |
| 15 | Standalone deployment demonstration | Parts exist: the Gas standalone profile and Circuit's portability section (Circuit #75). | Later | 12 | An app run outside Backbar from its public repository |
| 16 | No mandatory AI runtime | Parts exist: kitlint's egress check ([rb-04-egress-kitlint](../rejected-builds/runs/rb-04-egress-kitlint.log)) and declarations; network refusal is [Machine #311](https://github.com/uppertoe/vps-base-template/pull/311) (hold). | Core | C23 | Each app declares no outbound host; `egress_enforced: true` on backbar.run |

## Infrastructure

| # | Criterion | State | Class | Depends on | Lightest honest form |
|---|---|---|---|---|---|
| 17 | Live server topology and resource usage | In progress: Monitor and the collector are built and public; not yet on backbar.run. | Core | Demo host | Observatory on `monitor.backbar.run` |
| 18 | Actual provider costs | Not started. | Core | C17 | A monthly cost ledger from invoices |
| 19 | Application health and version information | In progress: the collector publishes services and deployments; declared capabilities are not joined. | Core | C15 | Each app's row in Observatory |
| 20 | Realistic controlled load testing | Not started. The method is in [shared/benchmark.md](../shared/benchmark.md). | Core | C18, launch apps | One published run on an identical Hetzner box |
| 21 | Performance during maintenance | Not started. | Optional | 20 | The same run repeated during a backup |
| 22 | Third-party application interoperability | In progress: register-app for any image is [Machine #368](https://github.com/uppertoe/vps-base-template/pull/368) (hold); ntfy already runs hardened on our servers, backbar.run included, as the operator's alert channel. | Core | C22 | ntfy, the unmodified upstream image, as Club notices (owner, 7 December) |
| 23 | External availability monitoring | Parts exist: backbar.run's dead-man heartbeat goes to the owner's off-site checker; nothing is published. | Core | C19 | The off-site checker's record linked from Observatory |

## Security and identity

| # | Criterion | State | Class | Depends on | Lightest honest form |
|---|---|---|---|---|---|
| 24 | Genuine email and passkey flows | Email: not started in the demonstration. Passkeys: Interlock supports them in production; not planned for personas. | Core for email; passkey Later | C2 | The emailed code at launch |
| 25 | Role and record ownership demonstrations | Parts exist: the access matrices and kitmutate pass in the clean-room apps. | Core | 4 | The guided challenge with "Why was this refused?" |
| 26 | Workspace isolation tests | In progress: testkit's Another tenant column and kitmutate's `tenant` run are in [Circuit #48](https://github.com/uppertoe/vps-app-kit/pull/48) (draft). | Core | C1 | The matrix and mutation results on each app's page |
| 27 | Containment evidence | In progress: `make containment` denied 32 of 38 probes; [Machine #311](https://github.com/uppertoe/vps-base-template/pull/311) and [#315](https://github.com/uppertoe/vps-base-template/pull/315) are on hold. | Optional | C24 | The latest containment run, with what was not denied |
| 28 | Cryptographic readiness evidence | Parts exist: Machine's crypto inventory (docs/23) and post-quantum plan (docs/24); Interlock's ML-DSA-87 assertion. | Optional | C24 | A handshake check of backbar.run as a record |
| 29 | Secret encryption and isolation evidence | Parts exist: SOPS on every server; no synthetic demonstration. | Optional | C24 | One synthetic secret, one app |
| 30 | Credential rotation evidence | In progress: [Machine #269](https://github.com/uppertoe/vps-base-template/pull/269) (draft). | Later | 29 | A recorded rotation of the synthetic secret |
| 31 | Private vulnerability disclosure channel | Parts exist: Circuit has SECURITY.md; no `security.txt` on any server. | Core | None | SECURITY.md in every public repository, GitHub's private reporting, and `security.txt` on backbar.run |

## Maintenance and recovery

| # | Criterion | State | Class | Depends on | Lightest honest form |
|---|---|---|---|---|---|
| 32 | Actual automatic update history | Parts exist: deploy history on every server; the collector reads it. | Core | C16 | "Backbar at work" in Observatory |
| 33 | Visible failed updates and recovery | Parts exist: a failed deploy goes back or is held ([Machine #364](https://github.com/uppertoe/vps-base-template/pull/364), reviewed); [rb-08](../rejected-builds/catalogue.json) records the gaps. | Core | C16 | Failures in the timeline from the first day |
| 34 | Verified backup records | Blocked: backbar.run has no off-site backups or log export, by the owner's decision of 7 December 2026, until the demonstration has its own AWS account (recorded in backbar-run-server's compliance/scope-determination.md). Backup success markers and drill checks work on other servers. | Core | The demo's AWS account | The last verified backup per app in Observatory |
| 35 | Destructive rebuild drill | In progress: Hetzner drill boxes are built (Machine #336); two rebuild drills failed on 6 December and are recorded; the restore stage is not built. | Core: every attempt published | C24 | Every attempt as a record, failures included |
| 36 | Data witness verification | Parts exist: the drill programme's witness stage. | Optional | 35 | Witness records checked after restore |
| 37 | Restore-safe credential revocation | In progress: Interlock's restore guard is merged (Interlock #191); [Machine #362](https://github.com/uppertoe/vps-base-template/pull/362) is reviewed; the drill stage skips. | Optional | 35 | The drill's revoked-credentials stage |
| 38 | Persistent intervention ledger | In progress: [Machine #330](https://github.com/uppertoe/vps-base-template/pull/330). | Core | C16 | Interventions in the timeline, and the days since the last one |
| 39 | Evidence freshness checking | In progress: backbar.evidence/1's `display()` never shows stale as green ([evidence/](../evidence/README.md)); not yet used by Observatory. | Core | C15 | Every Observatory number rendered from a record |

## Ownership and handover

| # | Criterion | State | Class | Depends on | Lightest honest form |
|---|---|---|---|---|---|
| 40 | Creator-to-administrator handover | In progress: [Gas #44](https://github.com/uppertoe/vps-app-template/pull/44), [Machine #368](https://github.com/uppertoe/vps-base-template/pull/368). | Core | 13 | One record per launch app |
| 41 | Capability grant boundaries | In progress: [Machine #259](https://github.com/uppertoe/vps-base-template/pull/259) and [#346](https://github.com/uppertoe/vps-base-template/pull/346) (hold); [rb-03 and rb-04](../rejected-builds/catalogue.json) record the checks. | Core | C23 | The declaration checks on backbar.run, linked from each app |
| 42 | Organisational ownership records | In progress: [Machine #339](https://github.com/uppertoe/vps-base-template/pull/339). | Later | None | The ownership register for backbar.run |
| 43 | Administrator succession drill | Not started; designed in Machine #339. | Later | 42 | The handover drill |
| 44 | Application export and retirement | Not started. | Later | None | Retiring one app with its export |
| 45 | Reproducible complete demo installation | In progress: backbar.run is built only through the ordinary install (backbar-run-server); one-command recreation is the owner's priority 7. | Later | Launch | The server repository made public, then one command |
