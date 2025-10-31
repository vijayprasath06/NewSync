"""NewsAPI client for fetching top headlines per genre.
Uses httpx.AsyncClient with simple retry/backoff.
"""
from __future__ import annotations

import asyncio
import logging
from typing import Any, Dict, List, Optional

import httpx

from app.core.config import settings

log = logging.getLogger("newsync.newsapi")


GENRE_TO_CATEGORY = {
    "tech": "technology",
    "business": "business",
    "sports": "sports",
    "politics": "general",
    "entertainment": "entertainment",
    "science": "science",
}


async def fetch_top_headlines(genre: str, page_size: int = 50, country: str = "us") -> List[Dict[str, Any]]:
    category = GENRE_TO_CATEGORY.get(genre, "general")
    headers = {"X-Api-Key": settings.NEWSAPI_KEY}
    params = {"country": country, "category": category, "pageSize": page_size}
    url = f"{settings.NEWSAPI_BASE_URL}/top-headlines"
    retries = 3
    backoff = 1.5
    async with httpx.AsyncClient(timeout=20.0) as client:
        for attempt in range(retries):
            try:
                resp = await client.get(url, headers=headers, params=params)
                if resp.status_code == 429:
                    # rate limited
                    wait = backoff ** attempt
                    log.warning("Rate limited by NewsAPI; sleeping %.2fs", wait)
                    await asyncio.sleep(wait)
                    continue
                resp.raise_for_status()
                data = resp.json()
                return data.get("articles", [])
            except httpx.HTTPError as e:
                if attempt == retries - 1:
                    log.error("NewsAPI error: %s", e)
                    return []
                await asyncio.sleep(backoff ** attempt)

    return []
