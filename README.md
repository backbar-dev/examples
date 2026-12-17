# Backbar reference applications

These are the briefs for the fictional South Bay Sailing Club. Each implementation lives in its own repository.

## Start with a task

For example, read the [Requests brief](requests/SPEC.md), [design](requests/DESIGN.md) and [acceptance criteria](requests/ACCEPTANCE.md). Follow its [access matrix](requests/ACCESS-MATRIX.md) to the implementation and its tests. The [Requests walkthrough](https://github.com/backbar-dev/requests/blob/main/docs/DEMO.md) shows how two enquiries can overlap in one club database.

For another task, start with the app’s `SPEC.md`. Use the [shared design contract](shared/design-contract.md) for [Label packs and working examples](shared/design-contract.md#the-brand-label) and the [club record](shared/organisation.md) for fixtures. A brief describes intent. Check the app’s source and the evidence for the version you are using before describing behaviour as available.

## Read the source documents

The [original collection brief](docs/backbar-reference-applications-v0.3.md) uses the earlier product names General (Gas), Regional (Block) and Observatory (Monitor). The [direction of 6 December](docs/plan.md#the-owners-direction-2026-12-06) records the first changes. The [owner’s living demonstration](docs/living-demonstration-owner.md) and [combined specification](docs/living-demo-spec-v0.4.md) follow on 7 December. See the [shared notes](shared/living-demo.md) for the history of the demonstration. A `provisional:` passage records a proposal awaiting a decision.

| Original section | Related material |
|---|---|
| [1. Purpose](docs/backbar-reference-applications-v0.3.md#1-purpose) | [Fictional club](shared/organisation.md) |
| [2. The demonstration experience](docs/backbar-reference-applications-v0.3.md#2-the-demonstration-experience) | [Portal](portal/SPEC.md), [demo mailbox](demo-mailbox/SPEC.md) and [isolation](shared/demo-isolation.md) |
| [3. Shared design contract](docs/backbar-reference-applications-v0.3.md#3-shared-design-contract) | [Design and implementation](shared/design-contract.md) |
| [4. Application briefs](docs/backbar-reference-applications-v0.3.md#4-application-briefs) | Each app’s `SPEC.md`, `DESIGN.md` and `ACCEPTANCE.md` |
| [5. Access matrix and testing contract](docs/backbar-reference-applications-v0.3.md#5-access-matrix-and-testing-contract) | [How the matrix is kept](shared/design-contract.md#how-the-matrix-is-kept) and each app’s `ACCESS-MATRIX.md` |
| [6. Platform coverage and release plan](docs/backbar-reference-applications-v0.3.md#6-platform-coverage-and-release-plan) | [Living demonstration roadmap](docs/living-demo-roadmap.md) |
| [7. Performance and operational evidence](docs/backbar-reference-applications-v0.3.md#7-performance-and-operational-evidence) | [Benchmark](shared/benchmark.md) |
| [8. Repository and agent workflow](docs/backbar-reference-applications-v0.3.md#8-repository-and-agent-workflow) | [Original definition of done](docs/backbar-reference-applications-v0.3.md#definition-of-done) and [repository checks](AGENTS.md) |
| [9. Static homepage, live APIs and published assurance](docs/backbar-reference-applications-v0.3.md#9-static-homepage-live-apis-and-published-assurance) | [Portal](portal/SPEC.md), [Monitor](monitor/SPEC.md), [demo mailbox](demo-mailbox/SPEC.md) and [Handbook](handbook/SPEC.md) |
| [10. Persistent identities and rolling population](docs/backbar-reference-applications-v0.3.md#10-persistent-identities-and-rolling-demonstration-population) | [Identities](shared/demo-identities.md) and [isolation](shared/demo-isolation.md) |

## Design notes beside the specification

Use these notes to trace proposals and decisions. The original documents remain in `docs/`.

| Note | What it covers |
|---|---|
| [docs/threat-model.md](docs/threat-model.md) | What must hold at each trust boundary of the public demonstration, and the test that proves it |
| [docs/kit-tenant-scope.md](docs/kit-tenant-scope.md) | The original proposal for workspaces |
| [docs/gateway-demo-sign-in.md](docs/gateway-demo-sign-in.md) | A proposal for the gateway's demonstration sign-in |
| [docs/monitor-evidence.md](docs/monitor-evidence.md) | What the host collector publishes to Monitor (operational and security evidence), and where each piece comes from today |
| [docs/living-demo-spec-v0.4.md](docs/living-demo-spec-v0.4.md) | The living demonstration: the owner's document of 2026-12-07 ([verbatim](docs/living-demonstration-owner.md)) merged with v0.3 |
| [docs/living-demo-checklist.md](docs/living-demo-checklist.md) | The owner's 45 acceptance criteria, with each one's state and launch class |
| [docs/living-demo-roadmap.md](docs/living-demo-roadmap.md) | The capability roadmap, the build order, the external app and the owner's decisions |
| [docs/plan.md](docs/plan.md) | The earlier milestone order, publishing plan and scorecard |

## Rules for this repository

- Everything here is fictional. No real people, email addresses, organisations or places appear, and every address uses a reserved domain such as `demo.example.invalid`.
- No credentials appear anywhere in this repository.
- Run the [repository checks](AGENTS.md) before opening a pull request.
