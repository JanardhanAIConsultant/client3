import pytest
from cohort_platform import Settings
from fastapi.testclient import TestClient

from app.main import create

AUTH = {"Authorization": "Bearer t"}


@pytest.fixture
def api(tmp_path):
    settings = Settings(api_tokens={"t": "client3"}, database_url=f"sqlite:///{tmp_path}/t.db")
    with TestClient(create(settings)) as client:
        yield client


def test_platform_runs_inside_the_client_app(api):
    reply = api.post("/api/run", json={"text": "hi"}, headers=AUTH)
    assert reply.json()["output"] == "echo: hi"
    assert len(api.get("/api/runs", headers=AUTH).json()) == 1


def test_client_route_needs_a_token(api):
    assert api.get("/api/client/info").status_code == 401
    assert api.get("/api/client/info", headers=AUTH).json() == {"client": "client3"}
