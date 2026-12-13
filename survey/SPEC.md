# Survey

Everything needed to build this app is in this folder and in `shared/`. Any file in `docs/` is background for the owner and reviewers, and a builder does not need it.

The owner's text below is copied from the specification, v0.3, section 4, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Brief (07)

**Purpose:** collect feedback and present aggregate results.

- Respondent: complete accessible anonymous or authenticated questionnaire, receive confirmation, view published aggregate results if enabled.
- Admin: configure questions, submission rules and opening/closing; analyse distributions; authorised CSV export.
- Entities: surveys, questions, options, responses, answers.

## Data scope

The scope of each kind of data, from the table in section 10:

| Data | Scope |
|---|---|
| Requests, learning history, drafts, individual survey answers, attachments | Workspace scoped, then subject/role scoped |


## Shared contracts

The shared design contract, the testing contract and the demonstration's identity and isolation rules apply to this app. They are in [shared/](../shared/).
