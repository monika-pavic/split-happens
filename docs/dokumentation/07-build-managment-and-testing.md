# Build Management & Testing

## Build Management
The project uses:

- Python virtual environment
- `uv` for dependency management
- `just` as a command runner

Main commands:
- `just install` – install dependencies
- `just serve` – start backend
- `just run frontend/main.py` – start UI
- `just test` – run all tests

---

## Testing

The project uses **pytest** for automated testing.

### Unit Tests
Unit tests are implemented for:

- Operations
- Service logic

Tests follow the **F.I.R.S.T. principles**:
- Fast
- Independent
- Repeatable
- Self-validating
- Timely

### Integration Tests
Integration tests verify the interaction between the service layer and the database.  
They ensure that business logic correctly persists and retrieves data through the operations layer.

- Main application flows such as:
  - Creating transactions
  - Updating balances
  - Settlement calculations