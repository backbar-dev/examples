# Requests: acceptance

[Original brief](../docs/backbar-reference-applications-v0.3.md#04--requests) · [Testing contract](../shared/design-contract.md#access-matrix-and-testing-contract) · [Access matrix](ACCESS-MATRIX.md)

The [original isolation requirement](../docs/backbar-reference-applications-v0.3.md#5-access-matrix-and-testing-contract) describes the workspace design. See the [implementation tests](https://github.com/backbar-dev/requests/blob/main/internal/web/access_matrix_test.go) for the one-club implementation.

## From the brief

- Acceptance: another member's requests and admin-only notes cannot be read via HTML, fragments, APIs or exports; enforce valid status transitions. Exercise Circuit ownership mutation testing.
