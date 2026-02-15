# Software Architecture & Clean Code

## Architecture Style

The system uses a **layered architecture**.

### Layers

1. **Routes (API Layer)**
   - FastAPI endpoints
   - Handle HTTP requests and responses

2. **Services (Business Logic Layer)**
   - Core application logic
   - Transaction handling
   - Balance updates
   - Settlement calculations

3. **Operations (Data Access Layer)**
   - Database CRUD operations
   - SQLAlchemy queries

4. **Database Layer**
   - SQLite database
   - SQLAlchemy ORM models

![Layer Diagram](../SchichtenModell.png)
![ER Diagram](../er_diagram.pdf)
---

## Main Architectural Decisions

The following decisions are documented using ADRs:

1. Layered architecture
2. SQLite as database
3. Expenses modeled as transactions
4. Persisted group balances

---

## Clean Code Principles

The project follows several clean code and modularity principles:

### Separation of Concerns
- Routes only handle HTTP logic
- Services contain business logic
- Operations handle database access

### Single Responsibility Principle
Each service has a clear responsibility:
- `TransactionService` → transaction logic
- `BalanceService` → balance management
- `SettlementService` → settlement calculations

### Modularity
- Clear package structure
- Services are independent
- Database operations isolated

---

## Component Communication