# Architecture Decision Record: Treat Expenses as Transactions

**Title:** Represent Expenses as Transactions

## Context

Our application is a group expense management system  
Users create expenses inside groups, and the system calculates how much each participant owes.

During the database and service design, we considered two approaches:

1. **Separate Expense and Transaction entities**
   - Expense: high-level record of a payment
   - Transaction: internal accounting entry
2. **Single Transaction entity**
   - One table representing every financial event
   - Used for both expenses and settlements

The goal was to keep the data model simple, normalized, and easy to maintain.

## Decision

We decided to **treat every expense as a transaction** and not create a separate `Expense` table in the database.

All financial events are stored in the `transactions` table, while:

- `debits` represent how much each participant owes
- `balances` represent the net amount per user in a group
- `settlements` represent payments between users

## Justification

1. **Simpler data model**
   - Avoids duplicating similar concepts in separate tables.
   - One unified concept: every financial action is a transaction.

2. **Better normalization**
   - Prevents redundant data between `expenses` and `transactions`.
   - Keeps the schema closer to third normal form.

3. **Clearer logic**
   - Every expense automatically becomes a transaction with debits.
   - Settlements are also transactions that affect balances.

4. **Reduced complexity**
   - Fewer tables, fewer services, fewer edge cases.
   - Easier to implement and maintain.

5. **Consistent processing**
   - All financial operations go through the same logic:
     - create transaction
     - create debits
     - update balances
     - optionally create settlements

## Alternatives

### Separate Expense Table

**Description:**
- A dedicated `expenses` table would store expense data.
- Transactions would be generated from expenses.

**Why it was rejected:**
- Introduces duplication between expenses and transactions.
- Requires synchronization between two related entities.
- Adds unnecessary complexity for the project scope.

## Consequences

### Positive

- Simpler and more maintainable database schema
- Fewer services and operations required
- Consistent handling of all financial events
- Easier reasoning about balances and settlements

### Negative

- The `transactions` table must handle multiple types of financial events
- May require a `type` field in the future if more transaction types are introduced

## Conclusion

Representing expenses directly as transactions simplifies the system design and avoids redundant data structures.  
This approach keeps the architecture clean, normalized, and easier to maintain while fully supporting the required functionality.
