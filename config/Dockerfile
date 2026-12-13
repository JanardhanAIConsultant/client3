# Build from the repository root: docker build -f config/Dockerfile .
FROM node:22-slim AS web
WORKDIR /src/web
COPY platform/ui ../platform/ui
COPY web/package*.json ./
RUN npm ci
COPY web/ ./
RUN npm run build

FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.13 /uv /usr/local/bin/uv
WORKDIR /srv
COPY pyproject.toml uv.lock .python-version ./
COPY platform/python platform/python
RUN uv sync --frozen --no-dev --no-editable
COPY app/ app/
COPY config/ config/
COPY --from=web /src/web/dist web/dist
RUN useradd -r app && mkdir /data && chown app /data
USER app
ENV COHORT_DATABASE_URL=sqlite:////data/cohort.db
EXPOSE 8000
CMD [".venv/bin/uvicorn", "app.main:create", "--factory", "--host", "0.0.0.0", "--port", "8000"]
