# Elective Topic: Persistence with SQLite and SQLAlchemy

## Overview

For the persistence layer of this project, we chose a **relational database** using **SQLite** together with **SQLAlchemy** as the ORM (Object-Relational Mapper).

This combination provides a simple, lightweight, and fully functional database solution that fits the scope of the project.

---

## Technology Choice

### SQLite

SQLite is a serverless, file-based relational database.

**Reasons for choosing SQLite:**

- No separate database server required
- Easy setup for development and testing
- Lightweight and fast for small to medium-sized applications
- Perfect for student and prototype projects
- Cross-platform support

SQLite stores the entire database in a single file, which simplifies:

- Local development
- Versioning
- Demo data distribution

---

### SQLAlchemy

SQLAlchemy is used as the ORM to interact with the database.

**Reasons for choosing SQLAlchemy:**

- Python-native database interaction
- Object-oriented data models
- Database abstraction layer
- Easy switching to another database (e.g. PostgreSQL) in the future
- Strong integration with FastAPI

---

## Data Model

The system uses a relational data model consisting of the following main entities:

### Core entities

- **User**
  - Represents an application user
  - Stores authentication and profile information

- **Group**
  - Represents a group of users sharing expenses
  - Contains multiple members

- **Transaction**
  - Represents an expense
  - Linked to:
    - One payer (user)
    - One group
    - Multiple participants

- **Debit**
  - Represents a user’s share of a transaction
  - Links a user to a transaction with a specific amount

### Settlement and Balance

- **Balance**
  - Stores the current balance of a user in a group
  - Updated after each transaction

- **Settlement**
  - Represents a payment between users to settle balances
  - Can be marked as paid or pending

---

## CRUD Operations

Full CRUD operations are implemented for the main entities:

### Users
- Create new users
- Retrieve user data
- Update user information
- Delete users

### Groups
- Create groups
- Add/remove members
- Retrieve group data
- Update group information
- Delete groups

### Transactions
- Create transactions
- Retrieve transactions
- Update transaction details
- Delete transactions

### Debits
- Create debits during transaction allocation
- Retrieve debits per user or transaction

### Settlements
- Calculate settlements
- Store settlements in database
- Mark settlements as paid
- Delete settlements

---

## Database Operations in Services

The architecture separates responsibilities into layers:

### Operations layer
- Direct interaction with the database
- Contains CRUD queries

### Service layer
- Contains business logic
- Uses operations to read/write data
- Handles transactions, balances, and settlements

This ensures:

- Clean separation of concerns
- Better testability
- Easier maintenance

---

## Demo Data and Testing

The project supports:

- Local database initialization using SQLite
- Automatic schema creation via SQLAlchemy
- Unit tests interacting with the database
- CI pipeline running tests automatically

This ensures that:

- Database operations are tested
- The system can be demonstrated easily
- The project is reproducible on different machines

---

## Future Improvements

Possible future extensions:

- Migration to PostgreSQL or MySQL for production
- Use of Alembic for structured database migrations
- Seed scripts for automated demo data
- Performance optimizations for large datasets
