"""GitHub'a bağlanmadan çalışan testler: API cevapları taklit edilir."""
import pytest
import requests

import app as module

EVENTS = [
    {"type": "PushEvent", "repo": {"name": "a/b"}, "created_at": "2025-01-01T10:00:00Z"},
    {"type": "WatchEvent", "repo": {"name": "c/d"}, "created_at": "2025-01-02T10:00:00Z"},
]


class FakeResponse:
    def __init__(self, status=200, data=None):
        self.status_code = status
        self.headers = {"ETag": "abc"}
        self.data = data

    def json(self):
        return self.data

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(response=self)


@pytest.fixture
def github(monkeypatch):
    """Sıradaki cevabı ve yapılan istekleri tutar."""
    state = {"response": FakeResponse(data=EVENTS), "calls": []}

    def fake_get(url, **kwargs):
        state["calls"].append((url, kwargs))
        return state["response"]

    monkeypatch.setattr(module.requests, "get", fake_get)
    module.event_cache.clear()
    return state


@pytest.fixture
def client():
    return module.app.test_client()


def test_page_lists_events(client, github):
    page = client.get("/u?username=octocat").get_data(as_text=True)
    assert "a/b" in page and "c/d" in page


def test_chart_is_png(client, github):
    response = client.get("/charts/octocat/events-per-day.png")
    assert response.status_code == 200
    assert response.data.startswith(b"\x89PNG")


def test_api_filters_by_type(client, github):
    events = client.get("/api/u/octocat/events?type=PushEvent").get_json()
    assert [event["repo"]["name"] for event in events] == ["a/b"]


def test_second_request_uses_cache(client, github):
    client.get("/u?username=octocat")
    client.get("/u?username=octocat")
    assert len(github["calls"]) == 1


def test_expired_cache_sends_etag(client, github):
    client.get("/u?username=octocat")
    module.event_cache[("events", "octocat")]["ts"] = 0
    github["response"] = FakeResponse(status=304)
    page = client.get("/u?username=octocat").get_data(as_text=True)
    assert github["calls"][1][1]["headers"]["If-None-Match"] == "abc"
    assert "a/b" in page


@pytest.mark.parametrize("status", [403, 404, 429])
def test_github_errors_are_passed_on(client, github, status):
    github["response"] = FakeResponse(status=status)
    assert client.get("/u?username=octocat").status_code == status


@pytest.mark.parametrize("name", ["../../repos", "a b", "a" * 40])
def test_invalid_username_never_reaches_github(client, github, name):
    assert client.get("/u", query_string={"username": name}).status_code == 400
    assert github["calls"] == []
