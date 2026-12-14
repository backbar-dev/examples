# Current implementation guidance

provisional: Coordinator update, 11 December 2026. This note reconciles the older implementation examples with released tools and the owner's later design direction. It does not change the quoted product requirements, access decisions or acceptance criteria. Record the exact source versions used in each new build; old run results keep their original versions.

## Teams and storage

Circuit v0.30.1 is published at `de35a1871022bf6b4e2a33896f15ff7f29db7478`. Gas main at `437c52b1230d17cc33f3615782d907e6dea7fee9` adopts that release and its matching CI workflows. Use those as a reproducible starting point for a new dynamic-app trial, not the older v0.29.1 pilot checkpoint.

The words “workspace” and “tenant” remain in the preserved specification. The current API calls this a **team**. Follow the [released upgrade guide](https://github.com/uppertoe/vps-app-kit/blob/de35a1871022bf6b4e2a33896f15ff7f29db7478/README.md#upgrading-to-v0300) and [current Gas recipes](https://github.com/uppertoe/vps-app-template/blob/437c52b1230d17cc33f3615782d907e6dea7fee9/docs/RECIPES.md): use the current team API and manifest names, including `teams:`, `Grant.Team` and `TeamKey`. Team-scoped apps use `GATEWAY_SENDS_TEAM=true` and `GATEWAY_ASSERTION=enforce`. The removed Go, YAML and environment aliases in the older implementation notes must not be copied into new code.

The owner's [8–9 December storage decision](https://github.com/uppertoe/vps-base-template/blob/55b58661f03fd92c0b1b99015703e0072ece76bc/design-docs/decisions/team-storage.md) requires each team's records in its own SQLite file, reached through a scoped store. These demo builds therefore use `storage: files` under `teams:` and `ownership.NewWithStore`. Circuit still supports `storage: rows` as a compatibility path; that is not permission to return these demos to row-level tenancy. The old instruction to add a tenant column to every table is superseded. Keep shared baseline data in the app database and private team data in the appropriate team file, following the scoped-store recipe. The app's access rules still apply; an older cross-team example does not override the later storage decision.

The guarded test path uses `-tags kittest` and verified test identities, with signed fixture configuration established before ownership setup. Ordinary unit tests that do not use that path do not acquire a new tag requirement. Production binaries must not contain `kittest` or `kitseed`. The rename is not a request to rewrite stored columns or wire formats: Circuit deliberately retains specific compatibility fields, including `kit_jobs.tenant`. Follow the released guide for those exceptions. A coordinator must update its actual settings and lifecycle routes before deploying the release; a module pin alone is not that proof.

## Design direction and its review gates

Label v0.4.0 is published at `e5687fc00b7a02f9a2ec5df58725333ef58aed71`; it includes Atlas, Chartroom, Drydock, Harbour Glass, Helm and Sailcloth. The earlier role table naming Datasheet and prescribing Sailcloth for almost every app records the previous design round. The owner's 10 December plan separates shared elements, layout templates and visual packs, and sets these default pairings as the next demo integration targets:

| App | Page structure | Pack |
| --- | --- | --- |
| Portal | Noticeboard | Sailcloth |
| Bookings | Planner | Harbour Glass |
| Requests | Queue and detail | Chartroom |
| Register | Job checklist | Drydock |
| Handbook | Reader and library | Atlas |
| Monitor | Measurement dashboard | Helm |

These are integration targets, not claims that every app implements them. The shared specimen, 72-screen layout/pack matrix and fresh-agent adaptation test must establish the reusable contract. The owner reviews the matrix and adaptation result before final integration. Keep layout and identity separate; switching a pack must not replace an app's workflow or alter its measurements.

Packs currently load at build time. A team-wide demo changer, propagation to sign-in and a Block demo-build adapter are not implemented by selecting one pack. Do not add a new identity mechanism or copy arbitrary styles to imitate them. The separately held Backbar Figtree pack and landing deployment remain subject to their existing owner gates.

## Honest build evidence

Use the template's ordinary engineering loop: build, observe the real result, review, revise and report reusable difficulties upstream. Preserve the original request and search existing capabilities and proposals before proposing another platform feature. A missing integration test or unsupported measurement remains missing; do not weaken a frozen score or relabel a local check as deployed acceptance. Keep each implementation and its build record private until the public launch decision.
