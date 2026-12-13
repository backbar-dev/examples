# Upstream mining map and reviewer instructions

## Sources with concrete seeds in this package

| Project | Source | Why it matters |
|---|---|---|
| Caddy | https://github.com/caddyserver/caddy/security/advisories | Same reverse proxy; request interpretation, authentication, connection reuse |
| OAuth2 Proxy | https://github.com/oauth2-proxy/oauth2-proxy/security/advisories | Close architectural analogue to Interlock |
| Authelia | https://github.com/authelia/authelia/security/advisories | Forward authentication, sessions, MFA and identity contracts |
| Django | https://docs.djangoproject.com/en/dev/releases/security/ | Long archive of framework vulnerabilities and fixes |
| Go | https://vuln.go.dev/ | Shared runtime and HTTP, TLS, archive, parser and crypto packages |
| htmx | https://github.com/bigskysoftware/htmx/blob/master/CHANGELOG.md | Browser state, history and partial-page restoration |
| Docker / Moby | https://github.com/moby/moby/security/advisories | Container networking and isolation |
| Restic | https://github.com/restic/restic/releases | Restore safety and data durability |
| SQLite | https://sqlite.org/wal.html | WAL, concurrent transactions and consistency |
| Hugo | https://github.com/gohugoio/hugo/security/advisories | Build-time trust and generated artifacts |
| SOPS | https://github.com/getsops/sops/security/advisories | Encrypted configuration and external key services |
| Kamal | https://github.com/basecamp/kamal-proxy | Readiness, draining, rollback |
| Coolify | https://github.com/coollabsio/coolify/issues/8627 | Proxy readiness during rolling deploys |

## Next-wave projects (research targets, not completed reviews)

| Project | Start at | Questions to mine |
|---|---|---|
| PocketBase | https://github.com/pocketbase/pocketbase/blob/master/CHANGELOG.md ; https://pocketbase.io/docs/api-rules-and-filters/ | Especially close Go/SQLite small-app analogue: ownership filters on list, detail, mutation, files and realtime; distinguish missing and forbidden records; administrative override; migration compatibility. |
| Litestream | https://litestream.io/reference/restore/ ; https://litestream.io/tips/ | Recovery into existing WAL/SHM state, replication lag and explicit RPO; compare whether periodic snapshots are sufficient. Its restore docs explicitly refuse existing sidecar files. |
| Dokku | https://dokku.com/docs/deployment/zero-downtime-deploys/ | Candidate readiness with real HTTP checks; failure keeps old container; release retirement; deployment hooks. |
| Authentik | https://github.com/goauthentik/authentik/security/advisories | Session invalidation, enrolment, recovery, proxy providers and identity lifecycle. |
| Keycloak | https://github.com/keycloak/keycloak/security/advisories | Session and identity federation, account linking and revocation. |
| Go WebAuthn | https://github.com/go-webauthn/webauthn/releases | Compare upstream vectors and fixed edge cases against Interlock differential tests; avoid unnecessary custom protocol changes. |
| Gitea / Forgejo | https://github.com/go-gitea/gitea/security/advisories | Repository permission boundaries, webhook trust, runner tokens and CI context; applicable by analogy to Backbar's development environment. |
| BuildKit | https://github.com/moby/buildkit/security/advisories | Untrusted build inputs, secret mount isolation, cache sharing and build-time privilege. |
| runc | https://github.com/opencontainers/runc/security/advisories | Runtime boundaries; version verification and isolated containment, not custom exploit recreation. |
| ntfy | https://github.com/binwiederhier/ntfy | Topic authorisation, access tokens, notification payload privacy and delivery failure. |
| Alpine.js | https://github.com/alpinejs/alpine | CSP-compatible build, expression interpretation, DOM lifecycle; compare actual vendored version. |
| Decap CMS | https://github.com/decaporg/decap-cms | Editorial identity, branch permissions, upload paths and accidental publication. |
| Renovate | https://github.com/renovatebot/renovate/security/advisories | Dependency-update privilege, untrusted configuration and safe automerge. |
| StrongDM / Symphony | https://github.com/strongdm/attractor ; https://github.com/openai/symphony | Independent scenario oracles, task-scoped workspaces and recovery; architecture rather than vulnerability archive. |

## Additional seed ideas from the next-wave documentation

- **Litestream-inspired restore isolation:** test a disposable restore target containing stale synthetic SQLite sidecars; restore must refuse or explicitly quarantine them rather than combine unrelated database generations. Extend CRM-022. Its documented refusal is an upstream design reference, not a claim of a vulnerability.
- **PocketBase-inspired record visibility:** extend access matrices to compare list totals, aggregate counts, detail, export, child records and files under each role; a filtered list must not reveal another user's records through related fields or counts. Extend CRM-005/007. PocketBase documents record filtering as part of its access rules.
- **Dokku-inspired readiness:** exercise a candidate whose process is running but whose application dependency is deliberately unavailable. Verify a meaningful readiness check, not merely process status, controls promotion. Extend CRM-008.

## How to conduct a mining pass

1. Prefer upstream published advisories, fixing PRs, release notes, regression tests and maintainer postmortems. Record exact affected and fixed versions only after reading the primary source. Retain upstream commit SHA and licence if adapting code.
2. Distinguish direct dependency exposure (check actual version and configuration) from analogous design weakness (write a new native test), and from a documented contract (not an incident).
3. Extract a narrow invariant, identify Backbar's responsible component and inspect existing implementation/test code at a fixed revision. Search current branches and PRs to avoid duplicate work.
4. Rank consequence and applicability before implementation. Prefer cases where independent black-box evidence is feasible. Avoid rewriting existing components solely to mirror another project.
5. Design a positive control, negative control and independent oracle. Execute on synthetic fixtures, record evidence and preserve failures. Where a suspected issue might be sensitive, report privately to the owner before publishing detailed reproduction evidence.
6. Commit the smallest useful regression test, with attribution to upstream issue, in the existing owning suite. Submit separate reviewed fixes when needed. Link the test into the existing assurance register and build journal if relevant.

## Suggested reviewer task

Review one case ID at a time. Read its upstream primary source, establish applicability to the exact Backbar release, identify current tests, then implement and execute the smallest safe equivalent test. Keep the expected result and fixture selection independent of the implementation agent. Do not rewrite a test to match a failing implementation. Record evidence with the result template; distinguish not checked, error, not applicable and pass. Stop at a reproducible failure and report it to the owner with a proposed regression test and minimal fix; do not deploy changes. If already covered, run the named test and link the result instead of adding duplicate tests.
