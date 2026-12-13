# Approvals

Everything needed to build this app is in this folder and in `shared/`. Any file in `docs/` is background for the owner and reviewers, and a builder does not need it.

The owner's text below is copied from the specification, v0.3, section 4, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Brief (08)

**Purpose:** manage small expenditure proposals and committee decisions.

- Member: draft and submit proposals; attach synthetic documents; answer clarification; view decisions.
- Admin/approver: review assigned proposals; approve, reject or request changes; inspect history. Separate reviewer role from general admin where appropriate.
- Entities: proposals, attachments, reviewers, decisions, revisions.

## Data scope

The scope of each kind of data, from the table in section 10:

| Data | Scope |
|---|---|
| Requests, learning history, drafts, individual survey answers, attachments | Workspace scoped, then subject/role scoped |
| Administrator edits, roster changes, approvals, catalogue edits | Workspace-local overlay; never mutate another workspace or the baseline |


## Shared contracts

The shared design contract, the testing contract and the demonstration's identity and isolation rules apply to this app. They are in [shared/](../shared/).
