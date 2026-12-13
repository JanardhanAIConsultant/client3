import httpx

from app.main import ask


def test_ask_uses_installed_platform(monkeypatch):
    monkeypatch.setenv("COHORT_TOKEN", "t")
    reply = httpx.Response(200, json={"id": 1, "output": "ok"})
    assert ask("hi", httpx.MockTransport(lambda request: reply)) == "ok"
