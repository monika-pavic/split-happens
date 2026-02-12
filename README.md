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
- Python 3.10+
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
git clone https://github.com/your-username/split-happens.git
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
git clone https://github.com/your-username/split-happens.git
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
just run frontend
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
├── docs
│   └── DEVELOPMENT.md
├── justfile
├── pyproject.toml
├── README.md
├── src
│   ├── app
│   │   ├── main.py
│   │   ├── pyproject.toml
│   │   └── README.md
│   └── server
│       ├── main.py
│       ├── pyproject.toml
│       └── README.md
└── uv.lock


```

Contributors:
- Maya Palmer
- Johannes Fischer
- Monika Pavic
- Sonja Ebel
- Polidefkis Dimoglidis

## :hammer_and_wrench: Building

### :penguin: Linux

```bash
# Your build steps for Linux
```

### :snail: Windows

```powershell
# Your build steps for Windows
```

### :apple: macOS

```zsh
# Your build steps for macOS
```


## :world_map: Roadmap

See our [ROADMAP.md](ROADMAP.md) for the future plans for this project.

## :book: Wiki

Check out our [Wiki](your-wiki-link) for more in-depth details about this project.

## :question: FAQ

- **Question 1**
  - Answer 1
- **Question 2**
  - Answer 2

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