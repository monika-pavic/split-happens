# Getting Started

## Install necessary tools

### Overview

In order to improve our development workflow, we need to install the following tools:

- uv (For managing python environments and dependencies)
- ruff (A linter to improve code quality)
- Optional: direnv (To manage Environment Variables and activate venv)
- just (A command runner to speed up and simplify running commmands)

### Installation (Windows)

To install the required tools, open a new Terminal with powershell and runn the following commands:

```powershell
# Install git
winget install --id Git.Git -e --source winget

# Install uv
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Install just
winget install --id Casey.Just --exact
```

### Installation (Linux)
```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install direnv
curl -sfL https://direnv.net/install.sh | bash

# Install just to ~/.local/bin (Change if needed)
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/.local/bin

```
---

### Installation (Macos)
```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install direnv
brew install direnv

# Install just
brew install just
```

### VSCode Plugins
When developing with VSCode you will need the following plugins 

Install the following vscode plugins:
- [Python Language Support](https://marketplace.visualstudio.com/items?itemName=ms-python.python)
- [Ruff Code linter and formatter](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff)


##  Clone The Project


## Open Project in VScode



## Install dependencies and run the app
In order to install the dependencies open a terminal in VSCode and run:

```sh 
just install
```

To run the app run:
```sh
just serve
```

To run the frontend:
```sh
just flet
```

To get the api documentation:
```sh
just docs
```
