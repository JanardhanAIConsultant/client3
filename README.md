# client3

The client3 application. It uses the shared Cohort platform as an installed, versioned package:
the platform source is never copied into this repository.

## How it works

![Animated diagram of the release, request and pull request flows](docs/how-it-works.svg)

1. **Release:** the platform team tags a version, and its wheel is attached to a GitHub release.
   This repository pins that wheel in `pyproject.toml` and `uv.lock`.
2. **Run:** `app/main.py` calls the platform API through `cohort_platform.Client`. The API checks
   the token, runs the workflow and saves the result under this client's name.
3. **Change:** each pull request runs CI and the AI Reviewer. A person decides and merges.

## Set up

You need [Git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/). uv installs
Python 3.12 if it is missing.

    git clone https://github.com/JanardhanAIConsultant/client3
    cd client3
    uv sync
    uv run pytest -q

The tests use a mock server, so they need no token and no running platform.

## Run the app

The app needs a running platform API and a token. Set the API address in `config/settings.toml`
(`api_url`) and the token in the `COHORT_TOKEN` environment variable. For a shared environment,
ask the platform team for both.

To try it on your machine, start the API in one terminal:

    git clone https://github.com/JanardhanAIConsultant/platform
    cd platform
    uv sync --all-packages

    # bash
    COHORT_API_TOKENS='{"dev-token":"client3"}' uv run uvicorn cohort_api.main:create_app --factory
    # PowerShell
    $env:COHORT_API_TOKENS='{"dev-token":"client3"}'; uv run uvicorn cohort_api.main:create_app --factory

Then run the app from this repository in a second terminal:

    # bash
    COHORT_TOKEN=dev-token uv run python -m app.main "hello"
    # PowerShell
    $env:COHORT_TOKEN='dev-token'; uv run python -m app.main "hello"

It prints `echo: hello`. The API echoes its input until a model provider is configured.
`dev-token` is for local use only.

## Docker

    docker build -f config/Dockerfile -t client3 .
    docker run --rm -e COHORT_TOKEN client3

Inside a container, `127.0.0.1` is the container itself. Set `api_url` to an address the
container can reach before building.

## Upgrade or roll back the platform

In `pyproject.toml`, change the version in `dependencies` and in the wheel URL under
`[tool.uv.sources]`. Then:

    uv lock
    uv sync
    uv run pytest -q

Commit `pyproject.toml` and `uv.lock` in a pull request. To roll back, revert that commit.

## Rules

- Import only from `cohort_platform`, never its internal modules.
- Custom behaviour goes in `app/` and `config/`.
- Never commit tokens or keys. This repository is public.
- The AI Reviewer needs the `GROQ_API_KEY` repository secret. Its verdict is advice only.
