# Handbook

Everything needed to build this app is in this folder and in `shared/`. Any file in `docs/` is background for the owner and reviewers, and a builder does not need it.

The owner's text below is copied from the specification, v0.3, section 4 and the sections named below, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Brief (09)

**Purpose:** public club website and protected member handbook.

- Visitor/member: browse news, public information, permitted handbook pages and downloads; search only accessible content.
- Editor: edit through Decap CMS, create pages, manage navigation and inspect build/publication status; use isolated demo repository or labelled simulation.
- Components: Block (the static website template), hugo-orchestrate (Block Builder), cms-auth (Block Editor), Label and Interlock.

## Data scope

The scope of each kind of data, from the table in section 10:

| Data | Scope |
|---|---|
| Seed equipment, resources, club members and published content | Shared, read-only baseline |
| Administrator edits, roster changes, approvals, catalogue edits | Workspace-local overlay; never mutate another workspace or the baseline |

## Architecture (section 9)

Block is the public-facing homepage and documentation site. Its generated HTML, CSS and local JavaScript are served directly by Caddy. It must remain useful when every dynamic application is unavailable. Monitor (operational and security evidence) is an independently deployed Gas (the dynamic application template)/Circuit application that provides both a versioned JSON API and server-rendered pages for deeper inspection. Portal and Mailbox similarly expose narrowly scoped APIs and their own full interfaces. No new permanent dashboard backend or heavyweight monitoring stack is required solely to compose the homepage.

```text
Browser → Caddy → Block static homepage and documentation
            ├── /api/monitor/v1/* → Gas Monitor (public projection)
            ├── /monitor/*       → Gas Monitor (detail pages)
            ├── /api/demo/v1/*        → Gas Portal/Mailbox (session scoped)
            └── application links    → Interlock → individual applications

Machine audit jobs + Interlock assurance CI + host collector
            → validated, bounded, sanitised evidence snapshots
            → Monitor (read-only ingestion)
            → public API and detailed evidence pages
```

## Shared contracts

The shared design contract, the testing contract and the demonstration's identity and isolation rules apply to this app. They are in [shared/](../shared/).
