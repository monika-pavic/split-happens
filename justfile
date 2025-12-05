default:
  just --list

set windows-shell := ["powershell", "-c"]

python-version:= "$(cat .python-version)"

# Run a specific file
run target: venv
  uv run {{target}}/app/main.py

# Run the backend server
serve: venv
  uv run fastapi dev backend/app/main.py

# Run tests
test: venv
  # Execute tests

# Sync all packages installed with uv
sync:
  uv sync --all-packages --refresh

# Setup the environment
install:
  uv python install {{python-version}}
  uv sync --all-packages --refresh

# Activate venvs
[unix]
venv:
  source .venv/bin/activate

[windows]
venv:
  .\.venv\Scripts\activate