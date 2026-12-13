# Register

Everything needed to build this app is in this folder and in `shared/`. Any file in `docs/` is background for the owner and reviewers, and a builder does not need it.

The owner's text below is copied from the specification, v0.3, section 4, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Brief (02)

**Purpose:** track equipment, condition and loans.

- Member: search catalogue; inspect availability and details; report damage; view own loans.
- Admin: register/retire assets; manage categories and locations; inspections, loans, overdue returns and maintenance history; print labels.
- Entities: assets, categories, locations, loans, inspections, faults.

## Data scope

The scope of each kind of data, from the table in section 10:

| Data | Scope |
|---|---|
| Seed equipment, resources, club members and published content | Shared, read-only baseline |
| Administrator edits, roster changes, approvals, catalogue edits | Workspace-local overlay; never mutate another workspace or the baseline |


## Shared contracts

The shared design contract, the testing contract and the demonstration's identity and isolation rules apply to this app. They are in [shared/](../shared/).
