# System brief (always-on)

> Short base that stays in context: invariants, tools, conventions. Details live in the linked files.

## 1. Product / services
- Product: `<PRODUCT>`.
- Services: `<CORE>`, `<QUEUE>`, `<SHOP>` (delete the ones you do not have).

## 2. Invariants (must always hold)
- ... (e.g. statuses, transitional states, forbidden combinations)

## 3. Core tools
- DB: `scripts/schema-find.ps1`, `scripts/sql-validate.ps1`.
- Logs: `scripts/es-query.ps1`, `scripts/kibana-query.ps1`.
- k8s: `scripts/k8s-query.ps1`, `scripts/k8s-remediate.ps1`.
- Test cases: `scripts/testcase-fetch.ps1`, `scripts/testcase-verify.ps1`, `scripts/testcase-apply-patches.ps1`.

## 4. Conventions
- One stand per session, assigned by the user; recorded in `features/<KEY>/<KEY>-context.md`.
- State lives in files, not in chat.
- No fact without a source (SQL/log/API/code with `file:line`).
