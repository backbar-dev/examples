# Bookings: acceptance

[Original brief](../docs/backbar-reference-applications-v0.3.md#01--bookings) · [Testing contract](../shared/design-contract.md#access-matrix-and-testing-contract) · [Access matrix](ACCESS-MATRIX.md)

## From the brief

- Acceptance: simultaneous overlapping reservations cannot both commit; member B cannot access or cancel A's booking; time-zone and DST boundaries are tested. Enforce conflict checks inside the write transaction.
