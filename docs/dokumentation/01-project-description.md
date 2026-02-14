# Project Description

## Overview

**Split Happens** is a group expense management application designed to simplify shared costs between multiple users.  
It allows users to create groups, record expenses, and automatically calculate who owes whom and how much.

The application is intended for scenarios such as:

- Shared apartments
- Holiday trips
- Club or team expenses
- Casual group activities

The goal of the system is to provide a transparent and fair way to split costs, reducing manual calculations and confusion.

---

## Core Features

- User registration and authentication (JWT-based)
- Group creation and management
- Expense creation with multiple participants
- Automatic equal expense splitting
- Persistent group balance tracking
- Minimal settlement calculation
- Desktop user interface using Flet
- RESTful backend API using FastAPI

---

## Technology Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic


### Frontend
- Flet (Python-based UI framework, currently in pre-release stage)

Flet was chosen to allow full-stack development in Python and to simplify communication between frontend and backend.  
However, as the framework is still evolving, some limitations and inconsistencies were encountered during development.


### Development & Tools
- GitLab (version control)
- Bruno (API testing)
- Pytest (test structure prepared)