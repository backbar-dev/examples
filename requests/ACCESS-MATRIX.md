# Requests access matrix

Build for one club per installation. Each club has its own database.
The [acceptance text](ACCEPTANCE.md) preserves the original isolation
requirement. The shared demonstration now uses one set of fictional
records. Changing personas changes who can act on those records.

Use the [Requests access matrix](https://github.com/backbar-dev/requests/blob/main/design-docs/access-matrix.md)
for the current routes, columns and provisional decisions. Its
[integration tests](https://github.com/backbar-dev/requests/blob/main/internal/web/access_matrix_test.go)
exercise the app. Keep the [original brief](SPEC.md) and the testing
contract alongside those checks.

## People and tasks

provisional: these cases summarise the brief. The volunteer role was
decided on 8 December 2026.

- Member A submits a request, follows its progress and comments. Member B
  cannot read that conversation or confirm the outcome for Member A.
  Only the sender confirms a resolved request, even if the sender is an
  administrator.
- The club administrator works from the inbox, assigns requests and writes
  internal notes. Check that those notes stay out of the member's thread.
  South Bay shows the unresolved report on screen only. The proposed CSV
  export is absent.
- Jamie Chen is the volunteer. Try two maintenance requests, one assigned
  to Jamie and one to somebody else. Jamie can read, comment on and move
  the assigned request through its states. Assignment gives no access to
  triage or internal notes.
- Check unauthenticated visitors, network identities, cards and signed-in
  people without a role separately. Preserve the gateway and Circuit
  ownership mutation checks in the testing contract.

The app marks the remaining provisional decisions in its matrix.
