# Regression catalogue

Each entry is a proposed defensive test against a synthetic Backbar fixture. Upstream issues motivate the invariant, not a conclusion that Backbar is affected. Where an upstream document describes a contract rather than an incident, the entry says so. Priorities are provisional. All execution statuses start at `not_checked`.

## CRM-001 — Canonical host and route policy

**Priority:** P0 · **Environment:** L · **Owner:** base/auth/kit

**Upstream reference:** https://github.com/caddyserver/caddy/security/advisories/GHSA-g7pc-pc7g-h8jh

**Existing evidence / scope:** Guard contract and access matrix exist; combined normalisation corpus not located.

**Procedure:** Create public/member/admin synthetic routes, each returning a different marker. Use a reviewer-owned corpus of equivalent and invalid host/path representations; compare the policy and actual handler reached at each layer. Include trailing dots, case, default ports and encoded path variants.

**Acceptance:** Every accepted representation reaches the intended handler under its independently declared policy; invalid or ambiguous forms fail closed. Test all synthetic roles.

**Negative control:** In a scratch fixture misclassify a route; oracle must detect the unintended marker.

**Execution:** Not checked.

## CRM-002 — Trusted request metadata

**Priority:** P0 · **Environment:** L · **Owner:** base/auth

**Upstream reference:** https://github.com/oauth2-proxy/oauth2-proxy/security/advisories/GHSA-7x63-xv5r-3p2x

**Existing evidence / scope:** C7/C8 in auth assumptions and forward-auth test; check actual runtime catalogue.

**Procedure:** Submit requests through real proxy with contradictory client and trusted routing metadata. Compare observed handler, trusted host, client address and identity to the known fixture policy.

**Acceptance:** Client metadata cannot change identity, target or security classification; ordinary allowed requests succeed.

**Negative control:** Local fixture deliberately trusts synthetic client metadata; oracle sees changed classification.

**Execution:** Not checked.

## CRM-003 — Account enumeration response equivalence

**Priority:** P1 · **Environment:** L · **Owner:** auth

**Upstream reference:** https://www.djangoproject.com/weblog/2024/sep/03/security-releases/

**Existing evidence / scope:** G11 and TestVerifyCodeDoesNotEnumerate, TestDisallowedEmailNoCodeButSameResponse, TestResendTransitionsMatchForDecoy.

**Procedure:** Use permitted and disallowed synthetic addresses; compare status, body shape, cookies, redirect class and visible state at sign-in, resend, wrong-code limits and mail relay outage. Mask only genuinely random values.

**Acceptance:** No observable account-dependent distinction except intended private mail delivery.

**Negative control:** Fixture varies one observable header by account class; comparison fails.

**Execution:** Not checked.

## CRM-004 — Enumeration timing

**Priority:** P1 · **Environment:** L · **Owner:** auth

**Upstream reference:** https://www.djangoproject.com/weblog/2024/jul/09/security-releases/

**Existing evidence / scope:** Decoy processing and asynchronous mail documented; statistical test not established.

**Procedure:** Randomise paired known/unknown synthetic requests; warm up; control rate-limit state and relay latency; repeat on idle and representative load. Use held-out classification and report confidence intervals and effect sizes, not only p-values.

**Acceptance:** Pre-agreed practical distinguishability margin and confidence interval met; inconclusive samples are not a pass.

**Negative control:** Inject a small known delay in synthetic fixture and verify measurement sensitivity.

**Execution:** Not checked.

## CRM-005 — Attachment containment

**Priority:** P1 · **Environment:** D/U · **Owner:** kit

**Upstream reference:** https://www.djangoproject.com/weblog/2024/jul/09/security-releases/

**Existing evidence / scope:** design-docs/file-uploads.md proposes random names, type checks, owned child records; feature was design-only in earlier review.

**Procedure:** When implemented, attach harmless fixtures with unusual names and varied types to two separate owners. Verify canonical storage location, safe download headers and access to only owned objects.

**Acceptance:** No writes outside fixture storage, no cross-owner retrieval, failed upload leaves no published object.

**Negative control:** Synthetic fixture uses caller-chosen storage name or bypasses owner check; test fails.

**Execution:** Not checked.

## CRM-006 — Multipart body limits

**Priority:** P1 · **Environment:** U/L · **Owner:** kit/auth

**Upstream reference:** https://www.djangoproject.com/weblog/2026/may/05/security-releases/

**Existing evidence / scope:** secure.TestLimitBody; auth internal/server/body_limits_test.go; earlier separate multipart patch.

**Procedure:** Run exact boundary, below and above cases with declared and unknown lengths through actual multipart parser and proxy. Measure bounded temporary files and cleanup on cancellation.

**Acceptance:** Permitted requests work; oversize fails before side effects; resource usage within declared budget.

**Negative control:** Remove cap only in isolated fixture; boundary test fails.

**Execution:** Not checked.

## CRM-007 — Signed identity mandatory

**Priority:** P0 · **Environment:** L · **Owner:** auth/kit/base

**Upstream reference:** https://github.com/authelia/authelia/blob/master/docs/content/overview/security/threat-model.md

**Existing evidence / scope:** Auth assertion and guard tests; lab documents GATEWAY_ASSERTION=enforce. Upstream threat model, not an incident.

**Procedure:** Inventory effective assertion mode for each synthetic app; send valid and invalid fixture assertions, wrong app audience, expired assertion and altered claims through authorised local harness.

**Acceptance:** Only valid intended identity accepted; public routes see no trusted identity; mode actually enforce.

**Negative control:** Fixture switches to warn or disables check; independent acceptance must reject release.

**Execution:** Not checked.

## CRM-008 — Continuous traffic during deploy

**Priority:** P0 · **Environment:** R · **Owner:** base/kit

**Upstream reference:** https://github.com/coollabsio/coolify/issues/8627

**Existing evidence / scope:** Deploy wrapper tests and kitcompat exist; continuous traffic coverage unverified.

**Procedure:** Issue numbered reads and writes continuously before, during and after healthy and unhealthy candidate deploy; record release marker per request; include a long request and a job.

**Acceptance:** No lost acknowledged writes; no unauthorised responses; failed candidate leaves old release available; supported zero-downtime path meets declared error budget.

**Negative control:** Fixture stops old release before routing is ready; observer detects outage.

**Execution:** Not checked.

## CRM-009 — Proxy connection isolation

**Priority:** P0 · **Environment:** L · **Owner:** base/auth

**Upstream reference:** https://github.com/caddyserver/caddy/security/advisories/GHSA-6365-7ppr-5r92

**Existing evidence / scope:** Real proxy lab available; inspect image version against advisory.

**Procedure:** Exercise repeated mixed traffic to synthetic auth and two app upstreams with distinct markers using reused connections and concurrent requests.

**Acceptance:** Every response originates from intended service and user; zero cross-service markers.

**Negative control:** Swap synthetic upstream target in fixture; oracle detects marker mismatch.

**Execution:** Not checked.

## CRM-010 — Health endpoint authority

**Priority:** P0 · **Environment:** L · **Owner:** base/auth

**Upstream reference:** https://github.com/oauth2-proxy/oauth2-proxy/security/advisories/GHSA-5hvv-m4w4-gf6v

**Existing evidence / scope:** Guard contract and internal endpoint routing tests exist.

**Procedure:** Check health route separately from protected application handlers; vary ordinary monitoring metadata and method on protected requests.

**Acceptance:** Health traffic can obtain only intended health information; no general authorisation derives from client-controlled monitoring attributes.

**Negative control:** Fixture incorrectly grants user role based on monitoring marker; expected policy fails.

**Execution:** Not checked.

## CRM-011 — Session logout and account switch

**Priority:** P0 · **Environment:** B/L · **Owner:** auth/kit

**Upstream reference:** https://github.com/oauth2-proxy/oauth2-proxy/security/advisories/GHSA-f24x-5g9q-753f

**Existing evidence / scope:** Session revocation and sign-out handling documented; browser lifecycle check recommended.

**Procedure:** Sign in as A, sign out, revisit protected route, sign in as B; use back/forward, reload and second tab; repeat after session expiry and admin revocation.

**Acceptance:** No current protected response as A after revocation; B never sees A marker; distinguish server refusal from residual local browser display.

**Negative control:** Disable fixture session revocation; repeated protected request must be detected.

**Execution:** Not checked.

## CRM-012 — Shared cache and cookie-bearing response

**Priority:** P0 · **Environment:** L · **Owner:** kit/base

**Upstream reference:** https://www.djangoproject.com/weblog/2026/jul/07/security-releases/

**Existing evidence / scope:** secure.NoStore sets no-store and Vary: HX-Request; effective headers through proxy not verified here.

**Procedure:** Send sequential and concurrent requests from A/B/anonymous through the intended caching path with benign preference cookie present; compare full pages and fragments.

**Acceptance:** No private marker or session-setting response served to different identity; cache policy effective at edge.

**Negative control:** Fixture cache ignores identity/no-store; test detects marker reuse.

**Execution:** Not checked.

## CRM-013 — Cache variation edge cases

**Priority:** P1 · **Environment:** L · **Owner:** kit/base

**Upstream reference:** https://www.djangoproject.com/weblog/2026/nov/03/security-releases/

**Existing evidence / scope:** NoStore exists; response Vary behaviour across all route types unverified.

**Procedure:** Compare absent vs empty variation header, fragment vs full-page and responses with mixed-case cache directives; test on actual cache if present, otherwise inspect headers and mark cache implementation N/A.

**Acceptance:** Personal responses never stored by shared cache; public cache variants correctly separated.

**Negative control:** Fixture cache merges distinct variants; oracle detects incorrect shape.

**Execution:** Not checked.

## CRM-014 — Browser history confidentiality

**Priority:** P0 · **Environment:** B · **Owner:** template/kit

**Upstream reference:** https://htmx.org/attributes/hx-history/

**Existing evidence / scope:** layout.html explicitly sets historyCacheSize:0 and refreshOnHistoryMiss:true. Upstream documented security contract.

**Procedure:** Navigate private views via htmx, log out, switch account, inspect local/session storage and back/forward snapshots, then repeat offline. Use isolated profile; inspect browser-native bfcache separately.

**Acceptance:** No private marker persists in app-controlled history storage or becomes visible to B. Browser-specific residual risk documented if unavoidable.

**Negative control:** Enable history caching in scratch app and verify storage oracle detects marker.

**Execution:** Not checked.

## CRM-015 — Browser full-page vs fragment restoration

**Priority:** P1 · **Environment:** B · **Owner:** template/kit

**Upstream reference:** https://htmx.org/docs/

**Existing evidence / scope:** Layout uses refreshOnHistoryMiss; htmx actual version must be pinned. Upstream documented contract.

**Procedure:** Navigate with htmx and ordinary links, force history miss, reload and traverse back; inspect headers and DOM under both roles.

**Acceptance:** Full-page restoration contains required shell and CSP; no fragment cached as full document and no stale private marker.

**Negative control:** Fixture omits variation or returns fragment for full restore; browser assertion fails.

**Execution:** Not checked.

## CRM-016 — Egress redirect and credential isolation

**Priority:** P0 · **Environment:** U/L · **Owner:** kit/base

**Upstream reference:** https://pkg.go.dev/vuln/GO-2025-3420

**Existing evidence / scope:** egress.TestRedirectToUndeclaredHostRefused; test proxy enforcement and declared-to-declared redirects.

**Procedure:** Use two synthetic HTTPS destinations in fixture; attach fake authorization marker to A; exercise redirect sequences to B and denied destinations. Independently observe destination logs.

**Acceptance:** Denied destinations receive no request; allowed B never receives A credential unless explicitly scoped; no DNS/TLS policy bypass.

**Negative control:** Fixture forwards fake credential across destination boundary; destination oracle detects it.

**Execution:** Not checked.

## CRM-017 — Network isolation after firewall lifecycle

**Priority:** P0 · **Environment:** V · **Owner:** base

**Upstream reference:** https://github.com/moby/moby/security/advisories/GHSA-4vq8-7jfc-9cvp

**Existing evidence / scope:** Containment suite checks baseline access; lifecycle extension not established. Applicability depends on actual firewall backend.

**Procedure:** In disposable VM only, run containment with reachable witness; repeat after supported firewall reload, Docker restart and host reboot; preserve independent witness reachability.

**Acceptance:** All forbidden links remain denied, control link remains reachable; no probe error counted as denial.

**Negative control:** In disposable fixture allow a single witness path; oracle must detect it.

**Execution:** Not checked.

## CRM-018 — Loopback publication boundary

**Priority:** P0 · **Environment:** V · **Owner:** base

**Upstream reference:** https://github.com/moby/moby/security/advisories/GHSA-x4rx-4gw3-53p4

**Existing evidence / scope:** Containment fixture includes ntfy loopback port.

**Procedure:** Use isolated secondary VM/network namespace as observer; test expected loopback-only service before and after supported network lifecycle events. Record IPv4/IPv6 policy.

**Acceptance:** Local intended health check works; independent remote observer cannot reach private service.

**Negative control:** Fixture deliberately publishes harmless marker service to observer network; oracle detects reachability.

**Execution:** Not checked.

## CRM-019 — Restore destination containment

**Priority:** P0 · **Environment:** R · **Owner:** base

**Upstream reference:** https://restic.net/blog/2026-11-19/restic-0.20.0-released/

**Existing evidence / scope:** Backup integration suite restores into alternate DB; check installed restic version and restore wrapper.

**Procedure:** Restore a benign fixture tree to empty disposable destination; use upstream safe test fixtures if available, monitor outside sentinel paths and file metadata. No real backup credentials.

**Acceptance:** Restore writes only intended directory, no external file changes; failed restore not promoted.

**Negative control:** Fixture restore helper writes a marker outside destination; watcher detects it.

**Execution:** Not checked.

## CRM-020 — Restore ownership preservation

**Priority:** P1 · **Environment:** R · **Owner:** base

**Upstream reference:** https://restic.net/blog/2026-11-19/restic-0.20.0-released/

**Existing evidence / scope:** Backup integration and post-restore verification exist; check whether ownership-by-name is used.

**Procedure:** Restore synthetic files with known app UID/GID and a missing name mapping; inspect numerical owners, mode and application read/write ability.

**Acceptance:** No unintended root ownership or access widening; unknown mapping fails or follows explicit safe policy.

**Negative control:** Alter restored fixture permissions; verification must fail.

**Execution:** Not checked.

## CRM-021 — Concurrent SQLite checkpoint safety

**Priority:** P0 · **Environment:** R · **Owner:** kit/base/auth

**Upstream reference:** https://sqlite.org/wal.html

**Existing evidence / scope:** WAL and snapshot design exist; upstream WAL-reset issue fixed March 2026; check runtime embedded engine version.

**Procedure:** Query sqlite_version() via actual driver; compare with upstream fixed versions/backports. Run bounded multi-process writes/checkpoints and snapshot restores with independently tracked committed IDs.

**Acceptance:** Supported fixed engine version; integrity_check and foreign_key_check pass; restored consistent snapshot contains expected committed prefix or explicitly defined snapshot boundary.

**Negative control:** Use fixture with omitted committed records or failed integrity check; oracle rejects. Stress test alone does not prove rare race absent.

**Execution:** Not checked.

## CRM-022 — Live database backup consistency

**Priority:** P0 · **Environment:** R · **Owner:** base/kit

**Upstream reference:** https://sqlite.org/backup.html

**Existing evidence / scope:** backup integration script explicitly covers consistent SQLite copy rather than live db/wal/shm; upstream documented contract.

**Procedure:** Write numbered transactions during snapshot; restore snapshot separately; compare commit watermark, relationships and data hash; include interruption and disk-full fixture.

**Acceptance:** Only complete, internally consistent snapshot promoted; failure preserves last good backup.

**Negative control:** Substitute stale fixture DB that passes integrity_check; watermark comparison detects stale data.

**Execution:** Not checked.

## CRM-023 — Attachment snapshot consistency

**Priority:** P1 · **Environment:** D/R · **Owner:** kit/base

**Upstream reference:** https://sqlite.org/backup.html

**Existing evidence / scope:** Upload design proposes snapshot then file copy; concurrent delete race is a hypothesis.

**Procedure:** Once attachments exist, use barriers between database snapshot and attachment copy; delete or replace attachment concurrently; restore into separate fixture.

**Acceptance:** Every referenced object exists and matches stored hash, or snapshot is rejected; no dangling references.

**Negative control:** Fixture removes an object after snapshot before copy; restore verifier fails.

**Execution:** Not checked.

## CRM-024 — Static build filesystem isolation

**Priority:** P0 · **Environment:** V · **Owner:** static/base

**Upstream reference:** https://github.com/gohugoio/hugo/security/advisories/GHSA-3jfr-vjcq-7jvf

**Existing evidence / scope:** Static checks restrict content and external assets; build process isolation not established.

**Procedure:** Build synthetic site inside isolated workspace with harmless external sentinel and no secrets; use reviewer-owned theme/tool fixture to exercise allowed read boundaries. Monitor filesystem accesses and generated artifacts.

**Acceptance:** Build cannot read outside declared roots; no sentinel in output/logs; unsupported tools refused.

**Negative control:** Allow external sentinel read in disposable fixture; observer must detect it.

**Execution:** Not checked.

## CRM-025 — Static build egress

**Priority:** P0 · **Environment:** V · **Owner:** static/base

**Upstream reference:** https://github.com/gohugoio/hugo/security/advisories/GHSA-pmrv-x7gp-2rjw

**Existing evidence / scope:** Template forbids external scripts/styles; build-time network policy separate.

**Procedure:** Run build with synthetic destination observer and policy denying outbound access; exercise standard fetch mechanisms only inside isolated fixture.

**Acceptance:** No requests to undeclared destination; ordinary vendored build succeeds; policy failure explicit.

**Negative control:** Allow one synthetic destination in fixture; observer records it.

**Execution:** Not checked.

## CRM-026 — Generated artifact confidentiality

**Priority:** P0 · **Environment:** L/B · **Owner:** static/base

**Upstream reference:** https://github.com/uppertoe/vps-static-site-template/blob/main/template-docs/the-leak-checks.md

**Existing evidence / scope:** Existing leak suite checks addresses/titles/seven-word runs; explicitly misses isolated short values. Backbar-derived finding.

**Procedure:** Seed unique short markers, tables, attachments, metadata and protected pages; inventory actual publicly reachable files, search, sitemap, feeds, service worker cache and compression artifacts.

**Acceptance:** No protected markers reachable at wider access levels; protected owner can retrieve intended content.

**Negative control:** Plant a short synthetic marker in public output; independent scan detects it.

**Execution:** Not checked.

## CRM-027 — Encrypted configuration integrity

**Priority:** P1 · **Environment:** U/R · **Owner:** base

**Upstream reference:** https://getsops.io/docs/reference/

**Existing evidence / scope:** SOPS and signed release tree documented; upstream documented MAC contract.

**Procedure:** Create throwaway keys and encrypted fixture; modify ciphertext/structure or use wrong recipient, verify preflight refuses; assert currently deployed fixture remains unchanged.

**Acceptance:** No secret is consumed or partially deployed after failed integrity check; logs contain no plaintext.

**Negative control:** Fixture bypasses verification and changes a harmless setting; oracle detects change.

**Execution:** Not checked.

## CRM-028 — Decrypting untrusted encrypted configuration

**Priority:** P1 · **Environment:** V · **Owner:** base

**Upstream reference:** https://github.com/getsops/sops/security/advisories/GHSA-jgf3-f6rg-8x3h

**Existing evidence / scope:** Backbar uses age; Vault/OpenBao-specific direct applicability likely N/A, but general trust boundary useful.

**Procedure:** Inventory allowed SOPS key backends; verify unexpected backend metadata is rejected before external access using a synthetic network observer and no credentials.

**Acceptance:** Only approved backend used; no unexpected network request; document direct CVE N/A if Vault/OpenBao not used.

**Negative control:** Fixture permits unapproved backend directed to synthetic observer; test detects attempted connection.

**Execution:** Not checked.

## CRM-029 — Bounded cache cardinality

**Priority:** P1 · **Environment:** U/L · **Owner:** auth/kit

**Upstream reference:** https://www.djangoproject.com/weblog/2026/oct/06/security-releases/

**Existing evidence / scope:** Auth note cache and rate-limit key bounds documented; kit TestLimiterBoundsItsKeys.

**Procedure:** Generate bounded batches of distinct synthetic identifiers and compare heap/cardinality after expiry under representative load; enforce fixture resource ceiling.

**Acceptance:** Memory and key count stay within configured bounds; legitimate request still succeeds.

**Negative control:** Fixture disables eviction in small test cache; cardinality oracle fails.

**Execution:** Not checked.

## CRM-030 — Multipart decoding amplification

**Priority:** P1 · **Environment:** U · **Owner:** kit/auth

**Upstream reference:** https://www.djangoproject.com/weblog/2026/nov/03/security-releases/

**Existing evidence / scope:** Body caps and image dimension checks exist; decoded-byte and temporary-file budget separate.

**Procedure:** Use safe small encoded multipart fixtures and controlled limits; compare raw vs decoded lengths and allocation counters; reject over-budget input without persisting data.

**Acceptance:** Decoded content bounded, no unbounded allocation, no partial object.

**Negative control:** Fixture omits decoded-byte limit with tiny synthetic threshold; test catches violation.

**Execution:** Not checked.

## CRM-031 — Migration rollback compatibility

**Priority:** P0 · **Environment:** R · **Owner:** kit/base

**Upstream reference:** https://github.com/basecamp/kamal/blob/main/lib/kamal/cli/main.rb

**Existing evidence / scope:** kitcompat reviewer_test.go and migration preservation tests; Kamal rollback source is design reference not incident.

**Procedure:** Seed old release with independently generated records; run new migrations, write under new version, restart old binary against migrated DB; compare data and key workflows.

**Acceptance:** Supported rollback works without loss of acknowledged writes; incompatible migration blocked or explicit maintenance procedure.

**Negative control:** Fixture migration removes required field or record; old workflow or record oracle detects it.

**Execution:** Not checked.

## CRM-032 — Backup authority separation

**Priority:** P0 · **Environment:** R · **Owner:** base

**Upstream reference:** https://www.cyber.gov.au/publication/essential-eight-maturity-model

**Existing evidence / scope:** Earlier Essential Eight mapping identified deletion authority; recheck latest configuration. Standard-derived not upstream incident.

**Procedure:** Use dedicated synthetic bucket or local policy simulator; separately test writer, restore and retention roles, including attempted deletion before retention expires.

**Acceptance:** Writer cannot erase protected restore points; authorised restore works; retention and break-glass separately recorded.

**Negative control:** Fixture grants synthetic writer delete rights; policy test fails.

**Execution:** Not checked.

