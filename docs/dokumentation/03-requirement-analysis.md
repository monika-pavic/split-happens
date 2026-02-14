# Requirement Analysis

## Core Functional Requirements

| Requirement | Status |
|-------------|--------|
| User registration | Implemented |
| User login (JWT) | Implemented |
| Create groups | Implemented |
| Add users to groups | Implemented |
| Create expenses | Implemented |
| Split expenses between participants | Implemented |
| Track group balances | Implemented |
| Calculate settlements | Implemented |
| View transactions | Implemented |

---

## Additional Requirements

| Requirement | Status |
|-------------|--------|
| Role-based access (admin/member) | Implemented |
| Multiple groups per user | Implemented |
| Category-based expenses | Implemented |

---

## Requirement Organization

Requirements were divided into:

### Functional Requirements
- User authentication
- Group management
- Expense tracking
- Settlement calculation

### Technical Requirements
- RESTful API
- Persistent database
- Layered architecture
- Modular service structure

---

## Work with Milestones and Labels

- GitLab Issues were used to track features and tasks.
- Labels were used to distinguish:
  - Backend
  - Frontend
  - Database
  - Tests
- Milestones represented major project phases:
  - Core data model
  - Balance and settlement logic
  - Final integration