Title: Release v0.2.0 — Persisted balances, settlements, calculation service, frontend integration

Summary

This MR merges backend and integration work that implements persisted group balances, debit allocation on transaction creation, a minimal cash‑flow settlement algorithm and settlement persistence, plus initial frontend↔backend wiring.

What changed

- DB: Added tables/schemas and operations for `debits`, `balances`, `settlements`.
- Services: `BalanceService` (allocation + balance ops), `CalculationService` (min cash flow), `SettlementService` (calculate & persist settlements).
- Transaction workflow updated: creating a transaction now calculates debits and updates balances atomically.
- API: Added settlement endpoints under `/settlements` (calculate, list, pending, mark‑paid, delete).
- Frontend: initial auth wiring (JWT), group/expense views connected to API.
- Tests: bruno API tests added/updated for core flows.

Migration notes

- Run DB migrations to add `debits`, `balances`, `settlements` before deploying.
- Run seed script to ensure required demo/test data is present.

Testing & Verification

- Manual: create a group, add transactions with multiple participants, verify `balances` entries update as expected and `/settlements/group/{id}/calculate` returns expected payments.
- Automated: Review and run the added bruno API collections/tests.

Checklist

- [x] CHANGELOG updated with v0.2.0 notes
- [x] Tag `v0.2.0` created and pushed
- [ ] Migrations applied on target environment
- [ ] CI tests green

Notes

If you want, I can create the GitLab Release page from the `release/v0.2.0_release_notes.md` content (requires a GitLab token) or you can copy the notes into the web UI.
