# Getting Started

## Install necessary tools

### Overview

In order to improve our development workflow, we need to install the following tools:

- uv (For managing python environments and dependencies)
- ruff (A linter to improve code quality)
- direnv (To manage Environment Variables and activate venv)
- just (A command runner to speed up and simplify running commmands)

### Installation (Windows)

To install the required tools, open a new Terminal with powershell and runn the following commands:

```powershell
# Install git

# Install uv
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Install direnv
winget install --id direnv.direnv --exact

# Install just
winget install --id Casey.Just --exact
```
> **_NOTE:_**  Direnv on Windows:
In order to use Direnv on Windows you need to set Git Bash as default shell in VSCode

- Open the VSCode Terminal
- Click on the `^` next to the `+`
- Click on `Select default profile`
- Set Git Bash as default

Afterwards you need to add a bash snippet to your `.bashrc` file in order to fix path mangling on Windows
[(Github Issue)](https://github.com/direnv/direnv/issues/253)

- Open a new Terminal in VSCode
- Run `code ~/.bashrc`
- Paste the following snippet in the new tab
```bash
export _unmangle_direnv_names='PATH'
_unmangle_direnv_paths() {
    for k in $_unmangle_direnv_names; do
        eval "$k=\"\$(/usr/bin/cygpath -p \"\$$k\")\""
    done
}
eval "$(direnv hook bash | sed -e 's@export bash)@export bash)\
_unmangle_direnv_paths@')"
```

- Close the Terminal and restart VSCode
---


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
brwe install just


```

### VSCode Plugins
When developing with VSCode you will need the following plugins 

Install the following vscode plugins:
[Python Language Support](https://marketplace.visualstudio.com/items?itemName=ms-python.python)
[Direv for VSCode](https://marketplace.visualstudio.com/items?itemName=mkhl.direnv)
[Ruff Code linter and formatter](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff)
[Just Extension (Optional)](https://marketplace.visualstudio.com/items?itemName=nefrob.vscode-just-syntax)


##  Clone The Project


## Open Project in VScode



## Install dependencies and run the app
In order to install the dependencies open a terminal in VSCode and run:

```sh 
just install
```

To run the app run:
```sh
just run app
```


## Create first commit

