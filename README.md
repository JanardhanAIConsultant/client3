# client3

The client3 application. It runs the shared Cohort platform itself, with its own database, keys
and settings. The platform source is copied into this repository, read-only.

| Folder | Contents | Edit? |
|---|---|---|
| `platform/python` | API, authentication, workflow, storage | No |
| `platform/ui` | React screen | No |
| `app/`, `web/`, `config/` | client3's own code and settings | Yes |

## How it works

![Animated diagram of the release, request and pull request flows](docs/how-it-works.svg)

1. **Release:** the platform team tags a version, and its source is copied into `platform/`
   through a pull request.
2. **Run:** the browser calls this client's app. The platform inside it checks the token, runs
   the workflow and saves the result in this client's database.
3. **Change:** each pull request runs CI and the AI Reviewer. A person decides and merges.

## Set up

You need [Git](https://git-scm.com/), [uv](https://docs.astral.sh/uv/) and
[Node.js](https://nodejs.org/) 22 or newer. uv installs Python 3.12 if it is missing.

    git clone https://github.com/JanardhanAIConsultant/client3
    cd client3
    uv sync
    uv run pytest -q
    cd web
    npm ci
    npm run build
    cd ..

## Run

`COHORT_API_TOKENS` maps each access token to a name, as JSON. With none set, every API request is
rejected (`/health` and the page itself still load).

    # bash
    export COHORT_API_TOKENS='{"dev-token":"client3"}'
    uv run uvicorn app.main:create --factory

    # PowerShell
    $env:COHORT_API_TOKENS='{"dev-token":"client3"}'
    uv run uvicorn app.main:create --factory

Open http://127.0.0.1:8000, enter `dev-token` and send a message. You get `echo: <message>` back
until a model provider is configured. `dev-token` is for local use only.

While changing the UI, run `npm run dev` in `web/` alongside the app for live reload.

## Settings

| Environment variable | Default | Use |
|---|---|---|
| `COHORT_API_TOKENS` | none | Access tokens |
| `COHORT_DATABASE_URL` | `sqlite:///cohort.db` | This client's database |
| `COHORT_OPENAI_API_KEY` | none | Model provider key |
| `COHORT_MODEL` | `gpt-4o-mini` | Model name |

For a real model, use `cohort-platform[openai]` in `pyproject.toml`. For Postgres, use
`cohort-platform[postgres]` and a `postgresql+psycopg://` URL. Then run `uv lock`.

## Customise

- **Routes:** add them to `router` in `app/main.py`. They require a token.
- **What a request does:** pass `respond=your_function` to `create_app` (text in, reply out).
- **UI:** change the title, or add content inside `PlatformApp` in `web/src/main.tsx`.

## Docker

Set `COHORT_API_TOKENS` in the same terminal first, as under Run.

    docker build -f config/Dockerfile -t client3 .
    docker run -p 8000:8000 -e COHORT_API_TOKENS -v client3-data:/data client3

## Upgrade or roll back the platform

Replace the copy with a released version, from this repository's folder. Put the version
you want in place of `vX.Y.Z`. If a clone says the folder already exists, carry on: the
tool folder is updated by the `pull`, and a release folder is named after its version.

    git clone https://github.com/JanardhanAIConsultant/platform ../platform-tool
    git -C ../platform-tool pull
    git clone --depth 1 --branch vX.Y.Z https://github.com/JanardhanAIConsultant/platform ../platform-vX.Y.Z
    uv run python ../platform-tool/scripts/sync_platform.py ../platform-vX.Y.Z .
    uv lock
    cd web
    npm install
    npm run build
    cd ..

Run the tests and commit the changes in a pull request. To roll back, revert that commit.

## Rules

- Never edit `platform/`; CI compares it with the release and fails on any change.
- Import only from `cohort_platform` and `@cohort/ui`, never internal modules.
- Never commit tokens or keys. This repository is public.
- The AI Reviewer needs the `GROQ_API_KEY` repository secret. Its verdict is advice only.
