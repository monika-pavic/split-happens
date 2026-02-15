FROM docker.io/python:3.14-slim-trixie

# The installer requires curl (and certificates) to download the release archive
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates

# Download the latest installer
ADD https://astral.sh/uv/install.sh /uv-installer.sh

# Run the installer then remove it
RUN sh /uv-installer.sh && rm /uv-installer.sh

# Ensure the installed binary is on the `PATH`
ENV PATH="/root/.local/bin/:$PATH"
# Copy the application into the container.


COPY frontend /app/frontend
COPY pyproject.toml uv.lock /app/
WORKDIR /app
RUN apt-get update
RUN apt-get install -y build-essential cmake git ninja-build clang
RUN apt-get install -y \
  pkg-config \
  libgtk-3-dev

RUN uv sync --package frontend --no-dev
RUN uv run flet build linux /app/frontend

CMD ["uv", "run", "frontend/app/main.py"]
