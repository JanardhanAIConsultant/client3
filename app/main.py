"""client3's deployment of the Cohort platform. Add client behaviour here."""

import tomllib
from pathlib import Path

from cohort_platform import Settings, create_app
from fastapi import APIRouter, FastAPI

ROOT = Path(__file__).parent.parent
CONFIG = tomllib.loads((ROOT / "config" / "settings.toml").read_text())
WEB = ROOT / "web" / "dist"

# Routes added here require a valid token, like the platform's own.
router = APIRouter(prefix="/api/client")


@router.get("/info")
def info() -> dict[str, str]:
    return {"client": CONFIG["name"]}


def create(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    if not settings.static_dir and WEB.is_dir():
        settings.static_dir = str(WEB)
    # To change what a request does, pass respond=your_function (text in, reply out).
    return create_app(settings, routers=[router])
