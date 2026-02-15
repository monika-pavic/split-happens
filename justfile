default:
  just --list

set windows-shell := ["powershell", "-c"]

python-version:= "$(cat .python-version)"

# Run a specific file
flet: venv
  uv run frontend/main.py

# Run the backend server
serve: venv
  uv run fastapi dev backend/app/main.py

# Run tests
test: venv
  uv run pytest backend/tests

# Sync all packages installed with uv
sync:
  uv sync --all-packages

docs: venv
  uv run pdoc -d markdown backend/app

# Setup the environment
install:
  uv python install {{python-version}}
  uv sync --all-packages

# Activate venvs
[unix]
venv:
  source .venv/bin/activate

[windows]
venv:
  .\.venv\Scripts\activate
