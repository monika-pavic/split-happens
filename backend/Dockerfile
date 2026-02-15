FROM ghcr.io/astral-sh/uv:python3.14-trixie
# Copy the application into the container.
COPY backend /app/backend
COPY pyproject.toml uv.lock /app/
WORKDIR /app
RUN uv sync --package backend --no-dev
EXPOSE 8000

CMD ["uv", "run", "backend/app/main.py"]