# Git Workflow and Version Control

## Overview

The project uses Git for version control and collaborative development.  
We follow a structured branching strategy to keep development organized and traceable.

---

## Branching Strategy

We use a **feature branch workflow** with a central development branch.

### Main branches

- **main**
  - Contains the final, stable project state
  - Used for the final submission or major stable versions

- **dev**
  - Main integration branch
  - All completed features are merged here
  - Releases are created from this branch

### Feature branches

Each new feature or task is developed in a separate branch.

Branch name patterns:

feat/<feature-name>
fix/<bug-name>
refactor/<area>
test/<area>


Examples:

- `feat/authentication`
- `feat/groups`
- `feat/transactions`
- `refactor/backend`
- `test/split_algorithm`

### Workflow

1. Create a new branch from `dev`
2. Implement the feature or fix
3. Commit changes with meaningful commit messages
4. Merge the branch back into `dev` once the feature is complete

This ensures:

- Clear separation of work
- Easier debugging
- Traceable feature development

---

## Commit Messages

All commits use descriptive messages to explain the changes.

Typical structure:


Examples:


feat(authentication): add JWT login
fix(database): correct foreign key relation
refactor(balance): simplify allocation logic
test(algorithm): add unit tests for settlement


This improves readability and traceability of changes.

---

## Tags and Releases

Releases are created once a stable milestone is reached.

In this project, **releases are created from the `dev` branch** because:

- All features are integrated and tested in `dev`
- The `main` branch is reserved for the final project state
- This keeps the development workflow simple and transparent

### Versioning scheme

We use **semantic versioning**:



Examples:

- **v0.1.0** – Core data model setup
- **v0.2.0** – Balance and settlement logic
- **v1.0.0** – Final project release

---

## Changelog

Each release includes release notes describing:

- New features
- Architectural changes
- Important fixes

This ensures that project progress is transparent and easy to follow.

---

## Repository Practices

- All work is done in dedicated feature branches
- Branches are merged into `dev` after completion
- Tags are used to mark stable milestones
- Releases are documented with clear notes
