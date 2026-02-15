# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2026-02-12

### Overview

This release introduces persisted group balance handling, settlement calculation and the minimal cash-flow algorithm for group expense settlement. The backend and frontend connection has been established and the transaction workflow now updates balances and creates debits automatically.

### Key Changes

* Persisted group balances: new `balances` table, DB schemas and operations
* `BalanceService`: add/get/reset/bulk-update and atomic `allocate_expense` (cents-accurate Decimal handling)
* Automatic debit calculation and persistence for transactions (equal-split with remainder distribution)
* `CalculationService`: minimal cash-flow algorithm (`calculate_min_cash_flow`) and helpers to compute/verify settlements
* `SettlementService`: calculate, persist and manage settlements (create/list/mark-paid/delete) and corresponding API endpoints under `/settlements`
* Integrated balance updates into `TransactionService.create_transaction`
* Database schema/migrations updated to include `debits`, `balances`, `settlements`; seed updates for compatibility
* Frontend ↔ Backend integration: authentication, group and expense views, JWT handling and API wiring
* Pydantic model improvements, ADRs added/updated, and multiple bruno API tests for core flows

### Purpose

Enable full expense splitting workflows: balances are stored and updated automatically, and the system can compute minimal payments required to settle group debts.

### Next Steps

* Complete remaining API routes and frontend wiring
* Add comprehensive tests for `CalculationService` and `BalanceService`
* Apply DB migrations in deployment and verify seed data

---

## [0.1.0] - 2026-02-01

### Overview

Initial release containing the core data model and backend structure for the application.
This version establishes the fundamental entities and project architecture that future features will build upon.

### Key Changes

* Base database schema
* Core entities:

  * Users
  * Groups
  * Transactions
  * Debits
* Layered backend structure (models, services, operations)
* Initial project setup and configuration
* Architecture Decision Records (ADRs)

### Purpose

Mark the completion of the core data model and structural foundation of the backend.

### Next Steps

* Implement persisted group balances
* Add settlement logic
* Introduce API routes and endpoints

---

## [Unreleased]

### Added

* Implemented persisted group balance model and DB operations
* Added `BalanceService` to manage balances: add/get/reset/bulk-update and atomic expense allocation (`allocate_expense`) with cents-accurate Decimal rounding
* Automatic debit calculation and persistence when creating transactions (equal-split logic, remainder distribution)
* Added `CalculationService` implementing a minimal cash-flow algorithm (`calculate_min_cash_flow` / `calculate_min_cash_flow_for_group`) and settlement verification
* Added `SettlementService` to calculate, persist and manage settlements (create, list, mark-paid, delete)
* Exposed settlement endpoints: GET/POST/PATCH/DELETE under `/settlements` (group-level calculation and persistence)
* Integrated balance updates into `TransactionService.create_transaction` so transactions update balances and create debits atomically
* Implemented Pydantic models for settlements and debits; DB operations for settlements and debits are wired into services
* Implemented initial backend↔frontend integration (first end-to-end connection). Note: the first changelog entry in Git (around 2025-12-15) described only database/architecture changes.

### Changed

* Database schema/migrations updated: added `balances`, `debits`, and `settlements` tables, corresponding DB operations and schemas; migrations should be applied in deployment
* Transaction creation now updates balances and persists debits automatically
* Calculation logic uses cents-based Integer math internally for deterministic rounding

### Removed