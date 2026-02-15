<div align="center">

# :rocket: Split Happens

![Project logo](path/to/logo.png)

"Split the bill, keep the squad."

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Downloads](https://img.shields.io/github/downloads/your-username/your-repo/total.svg)](https://github.com/your-username/your-repo)
![Version](https://img.shields.io/badge/version-0.0.1-blue)

![DemoGif](path/to/demo.gif)

</div>

## :books: Table of Contents

1. [Introduction](#wave-introduction)
2. [Features](#art-features)
3. [Installation](#floppi_disk-installation)
4. [Usage](#rocket-usage)
5. [Dependencies](#package-dependencies)
6. [Development](#computer-development)
7. [Contributing](#handshake-contributing)
8. [Building](#hammer_and_wrench-building)
9. [Roadmap](#world_map-roadmap)
10. [Wiki](#book-wiki)
11. [FAQ](#question-faq)
12. [Credits](#clap-credits)
13. [Donate](#gift_heart-donate)
14. [License](#scroll-license)

## :wave: Introduction

Group activities are fun until the math starts. With Split-Happens, logging expenses takes seconds and results are instantly clear: who paid, who owes, and exactly how much. Use it for holiday trips, shared household costs, club funds, or casual outings. Built for anyone who wants fair, transparent money‑sharing without the hassle — less friction, more fun. Split the bill, keep the squad.

## :art: Features

See [Design-template](https://www.figma.com/design/XNcHIR5lLM2P4zRJ0HEhg5/Split-happens)

- **User Authentication**: JWT-based login and registration
- **Group Management**: Create and manage multiple expense groups
- **Expense Tracking**: Log expenses with category, amount, and participant split
- **Automatic Settlement Calculation**: Smart algorithm to minimize settlement transactions
- **Balance Tracking**: Real-time balance tracking per user per group
- **Role-Based Access**: Group admin and member roles with appropriate permissions
- **Responsive UI**: Desktop application with intuitive Flet interface
- **REST API Backend**: Fully documented FastAPI backend with comprehensive error handling

## :floppy_disk: Installation

### Prerequisites
- Git
- uv (fast Python package manager)
- just (command runner)

### :penguin: Linux / macOS

```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install just (Linux)
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/.local/bin

# Install just (macOS)
brew install just

# Clone and setup project
git clone https://gitlab.mi.hdm-stuttgart.de/jf142/split-happens.git
cd split-happens
just install
```

### :snail: Windows (PowerShell)

```powershell
# Install winget (Windows Package Manager) if not already installed
# Then run:

winget install --id Git.Git -e --source winget
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
winget install --id Casey.Just --exact

# Clone and setup project
git clone https://gitlab.mi.hdm-stuttgart.de/jf142/split-happens.git
cd split-happens
just install
```

## :rocket: Usage

### Running the Backend Server
```bash
# Start FastAPI development server (with auto-reload)
just serve
# API available at http://localhost:8000
# API documentation at http://localhost:8000/docs
```

### Running the Frontend Application
```bash
# Start Flet desktop application
just flet
```

### Running Tests
```bash
# Execute test suite
just test
```

### Development Workflow
```bash
# Install/update all dependencies
just install

# Sync packages with lock file
just sync

# View all available commands
just --list
```


## :package: Dependencies

### Backend
- FastAPI - Modern Python web framework for building APIs
- SQLAlchemy - SQL toolkit and Object-Relational Mapping (ORM)
- Pydantic - Data validation using Python type annotations
- Python-jose - JWT token generation and validation
- Passlib - Password hashing and verification
- Alembic - Database migration tool

### Frontend
- Flet - Flutter-based UI framework for Python
- Requests - HTTP client library for API communication

### Development & Quality
- Ruff - Fast Python linter and code formatter
- Pytest - Testing framework (tests structure prepared)
- uv - Ultra-fast Python package installer

## :computer: Development
### Getting Started
See [DEVELOPMENT.md](docs/DEVELOPMENT.md) for a Quickstart Guide

## :handshake: Contributing

Want to contribute? Awesome! :tada:

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to get started.

### :file_folder: Project Structure

```text
.
├── backend
│   ├── app
│   │   ├── api
│   │   │   └── v1
│   │   │       ├── __init__.py
│   │   │       └── routes
│   │   │           ├── authentication_routes.py
│   │   │           ├── category_routes.py
│   │   │           ├── group_routes.py
│   │   │           ├── settlement_routes.py
│   │   │           ├── transaction_routes.py
│   │   │           └── user_routes.py
│   │   ├── auth
│   │   │   ├── jwt_bearer.py
│   │   │   ├── jwt_handler.py
│   │   ├── core
│   │   │   ├── logging.py
│   │   │   └── settings.py
│   │   ├── db
│   │   │   ├── config.py
│   │   │   ├── init_db.py
│   │   │   ├── operations
│   │   │   │   ├── category_operations.py
│   │   │   │   ├── debit_operation.py
│   │   │   │   ├── group_operations.py
│   │   │   │   ├── __init__.py
│   │   │   │   ├── settlement_operations.py
│   │   │   │   ├── transaction_operations.py
│   │   │   │   └── user_operation.py
│   │   │   ├── schemas
│   │   │   │   ├── balance.py
│   │   │   │   ├── base.py
│   │   │   │   ├── categories.py
│   │   │   │   ├── debits.py
│   │   │   │   ├── group_membership.py
│   │   │   │   ├── group_roles.py
│   │   │   │   ├── groups.py
│   │   │   │   ├── __init__.py
│   │   │   │   ├── roles.py
│   │   │   │   ├── settlement.py
│   │   │   │   ├── transactions.py
│   │   │   │   └── users.py
│   │   │   ├── seed.py
│   │   │   └── session.py
│   │   ├── exceptions
│   │   │   ├── api_service_exceptions.py
│   │   │   ├── authentication_exceptions.py
│   │   │   ├── base_exceptions.py
│   │   │   ├── db_operation_exceptions.py
│   │   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── models
│   │   │   ├── balance_model.py
│   │   │   ├── category_model.py
│   │   │   ├── custom_types
│   │   │   │   ├── category_type.py
│   │   │   │   ├── __init__.py
│   │   │   │   ├── password_type.py
│   │   │   │   └── role_type.py
│   │   │   ├── debit_model.py
│   │   │   ├── group_model.py
│   │   │   ├── __init__.py
│   │   │   ├── settlement_model.py
│   │   │   ├── token_model.py
│   │   │   ├── transaction_model.py
│   │   │   └── user_model.py
│   │   └── services
│   │       ├── authentication_service.py
│   │       ├── balance_service.py
│   │       ├── calculation_service.py
│   │       ├── category_service.py
│   │       ├── debit_service.py
│   │       ├── group_service.py
│   │       ├── __init__.py
│   │       ├── settlement_service.py
│   │       ├── transaction_service.py
│   │       └── user_service.py
│   ├── backend.egg-info
│   ├── Dockerfile
│   ├── pyproject.toml
│   ├── pytest.ini
│   └── tests
├── CHANGELOG.md
├── conftest.py
├── docs
├── frontend
│   ├── assets
│   │   ├── LogoCutted.png
│   │   └── text_assets.py
│   ├── controller
│   │   ├── authentification_service.py
│   │   ├── categorie_service.py
│   │   ├── debit_service.py
│   │   ├── group_service.py
│   │   ├── settlement_service.py
│   │   ├── transaction_service.py
│   │   └── user_service.py
│   ├── core
│   │   ├── exceptions.py
│   │   └── settings.py
│   ├── Dockerfile
│   ├── icons
│   ├── main.py
│   ├── models
│   │   ├── balance_model.py
│   │   ├── category_model.py
│   │   ├── custom_types
│   │   │   ├── category_type.py
│   │   │   ├── __init__.py
│   │   │   ├── password_type.py
│   │   │   └── role_type.py
│   │   ├── debit_model.py
│   │   ├── group_model.py
│   │   ├── __init__.py
│   │   ├── settlement_model.py
│   │   ├── token_model.py
│   │   ├── transaction_model.py
│   │   └── user_model.py
│   ├── __pycache__
│   │   ├── router.cpython-314.pyc
│   │   └── routes.cpython-314.pyc
│   ├── pyproject.toml
│   ├── README.md
│   ├── router.py
│   ├── routes.py
│   ├── storage
│   │   ├── data
│   │   └── temp
│   ├── ui_assets
│   ├── ui_components
│   │   ├── logo.py
│   ├── user_controls
│   │   ├── editable_field.py
│   │   ├── floating_buttons.py
│   │   ├── nav_buttons.py
│   │   └── __pycache__
│   │       ├── editable_field.cpython-314.pyc
│   │       └── nav_buttons.cpython-314.pyc
│   └── views
│       ├── AddExpense_view.py
│       ├── CreateGroup_view.py
│       ├── GroupExpense_view.py
│       ├── group_view.py
│       ├── home2_view.py
│       ├── home_view.py
│       ├── IndividualExpense_view.py
│       ├── login_view.py
│       ├── profile_view.py
│       ├── register_view.py
│       └── start_view.py
├── justfile
├── presentations
│   └── mvp
│       ├── content.md
│       ├── flet.png
│       ├── gitflow.png
│       ├── SchichtenModell.png
│       └── SplitHappens.odp
├── pyproject.toml
├── README.md
├── release
│   ├── pr_description_v0.2.0.md
│   └── v0.2.0_release_notes.md
├── split_happens.db
└── uv.lock



```

Contributors:
- Maya Palmer
- Johannes Fischer
- Monika Pavic
- Sonja Ebel
- Polidefkis Dimoglidis

## :hammer_and_wrench: Building

The backend is build in the pipeline and can be run via docker
docker run registry.mi.hdm-stuttgart.de/jf142/split-happens/split_happens:latest


## :world_map: Roadmap

See our [ROADMAP.md](ROADMAP.md) for the future plans for this project.

## :book: Wiki

Check out our [Wiki](your-wiki-link) for more in-depth details about this project.

## :clap: Credits

- Maya Palmer
- Johannes Fischer
- Monika Pavic
- Sonja Ebel
- Polidefkis Dimoglidis

## :gift_heart: Donate

If you found this project helpful, consider buying me a coffee (or tea):

[![Donate](your-donate-link-here)](your-donate-link-here)

## :scroll: License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Made with :heart: and :coffee: by [HdM Students](https://hdm-stuttgart.de).