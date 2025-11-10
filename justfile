default:
  just --list

python-version:= "$(cat .python-version)"

install:
  uv python install {{python-version}}
  uv sync

run target:
  uv run {{target}}/main.py

serve:
  # Run flask server

test:
  # Execute tests
