"""Tests for NewsAPI client with mocked httpx responses."""
from __future__ import annotations

import pytest

from app.core.newsapi_client import fetch_top_headlines


@pytest.mark.asyncio
async def test_fetch_top_headlines_monkeypatch(monkeypatch):
    class FakeResponse:
        status_code = 200

        def raise_for_status(self):
            return None

        def json(self):
            return {"articles": [{"title": "A", "url": "http://x", "publishedAt": "2023-01-01T00:00:00Z"}]}

    class FakeClient:
        def __init__(self, *a, **kw):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *exc):
            return False

        async def get(self, *a, **kw):
            return FakeResponse()

    import app.core.newsapi_client as mod

    monkeypatch.setattr(mod.httpx, "AsyncClient", lambda *a, **kw: FakeClient())
    items = await fetch_top_headlines("tech")
    assert len(items) == 1
