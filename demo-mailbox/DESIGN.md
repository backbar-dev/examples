# Demo mailbox: design

The owner's text below is copied from the specification, v0.3, section 2, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`, which is background only: everything needed to build the app is in this folder and in `shared/`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

Suggested visual direction: off-white paper, dark ink, compact inbox and a split-pane message reader. Display sender, recipient, subject, received time and plain-text message; show codes clearly with a copy action. On mobile use separate inbox and message screens.

The shared design contract in [shared/design-contract.md](../shared/design-contract.md) also applies.

The app's Label pack is `sailcloth`, as the owner decided on 7 December 2026; [shared/design-contract.md](../shared/design-contract.md), under "The brand: Label", says how to name it. The pack's colours replace the colours in the visual direction above.

provisional: the inline panel on the sign-in code page is the same component as the full inbox, served from the same origin as the sign-in page, so the code page never loads mailbox content from another origin.
