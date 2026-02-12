# Architecture Decision Record: Persisted Group Balance Model

**Title:** Persisted Group Balance Model

## Context

Our application manages shared expenses within groups.  
Each transaction affects how much every participant owes or is owed.

There are two possible approaches to handling balances:

1. **Calculated balances**
   - Compute the balance dynamically from all transactions and debits.
   - No balance values stored in the database.

2. **Persisted balances**
   - Store the current balance per user and group.
   - Update balances whenever a transaction or settlement occurs.

Since users will frequently request their current balances, performance and simplicity of queries are important.

## Decision

We decided to implement a **persisted group balance model**.

A dedicated `balance` table stores the current net balance for each user within each group.  
Balances are updated immediately whenever:

- A transaction (expense) is created
- A settlement between users is recorded

## Justification

1. **Performance**
   - Reading balances is fast and does not require recalculating from all past transactions.
   - Suitable for frequent balance checks in the UI.

2. **Simpler queries**
   - The frontend can directly request the current balance.
   - No need for complex aggregation logic at read time.

3. **Scalability**
   - As the number of transactions grows, dynamic recalculation would become slower.
   - Persisted balances keep performance consistent.

4. **Clear responsibility**
   - Transactions represent events.
   - Debits represent individual shares.
   - Balances represent the current state.

5. **Consistent with settlement logic**
   - Settlements directly modify balances.
   - The system always reflects the latest financial state.

## Alternatives

### Calculated Balances (On-the-fly)

**Description:**
- Do not store balances.
- Calculate each user’s balance from all transactions and debits when requested.

**Why it was rejected:**
- Slower performance for large transaction histories.
- More complex queries and logic.
- Repeated calculations for every balance request.

## Consequences

### Positive

- Fast balance retrieval
- Simpler API responses
- Better performance with growing data
- Clear separation between events (transactions) and state (balances)

### Negative

- Requires careful updates on every transaction and settlement
- Risk of inconsistencies if balance updates fail
- Requires transactional integrity (atomic operations)

## Conclusion

Persisting balances in a dedicated table provides better performance and simpler read operations.  
By updating balances whenever transactions or settlements occur, the system maintains an accurate and efficient representation of each user’s financial state within a group.
