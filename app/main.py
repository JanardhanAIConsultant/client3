import os
import sys
import tomllib
from pathlib import Path

import httpx
from cohort_platform import Client

CONFIG = Path(__file__).parent.parent / "config" / "settings.toml"


def ask(text: str, transport: httpx.BaseTransport | None = None) -> str:
    settings = tomllib.loads(CONFIG.read_text())
    token = os.environ["COHORT_TOKEN"]
    with Client(settings["api_url"], token, transport=transport) as client:
        return client.run(text).output


if __name__ == "__main__":
    print(ask(" ".join(sys.argv[1:]) or "hello"))
