# Build from the repository root: docker build -f config/Dockerfile .
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*
COPY --from=ghcr.io/astral-sh/uv:0.13 /uv /usr/local/bin/uv
WORKDIR /srv
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev
COPY app/ app/
COPY config/ config/
RUN useradd -r app
USER app
CMD [".venv/bin/python", "-m", "app.main"]
