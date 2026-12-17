# Handbook

[Original brief](../docs/backbar-reference-applications-v0.3.md#09--handbook) · [Design](DESIGN.md) · [Acceptance](ACCEPTANCE.md) · [Access matrix](ACCESS-MATRIX.md)

## Brief (09)

**Purpose:** public club website and protected member handbook.

- Visitor/member: browse news, public information, permitted handbook pages and downloads; search only accessible content.
- Editor: edit through Decap CMS, create pages, manage navigation and inspect build/publication status; use isolated demo repository or labelled simulation.
- Components: Block (the static website template), hugo-orchestrate (Block Builder), cms-auth (Block Editor), Label and Interlock.

## Data scope

The [original scope table](../docs/backbar-reference-applications-v0.3.md#shared-data-and-workspace-isolation) covers the following categories for this brief.

- Seed equipment, resources, club members and published content
- Administrator edits, roster changes, approvals, catalogue edits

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
