"""Utility functions: URL normalization, popularity calculation, student keyword match."""
from __future__ import annotations

import json
import re
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, Iterable, List


def normalize_url(url: str) -> str:
    if not url:
        return url
    # strip tracking params (common ones)
    url = re.sub(r"[?&](utm_[^=&]+|gclid|fbclid)=[^&]+", "", url)
    # collapse multiple ?&
    url = url.replace("?&", "?")
    url = url.rstrip("?&")
    return url


def compute_recency_norm(published_at: datetime, now: datetime | None = None, ttl_days: int = 7) -> float:
    now = now or datetime.now(timezone.utc)
    delta = (now - published_at).total_seconds()
    ttl = ttl_days * 24 * 3600
    return max(0.0, 1.0 - (delta / ttl))


def popularity_score(recency_norm: float, clicks: int) -> float:
    clicks_norm = clicks / (1 + max(clicks, 10))
    return 0.7 * recency_norm + 0.3 * clicks_norm


def is_student_news(texts: Iterable[str], keywords: List[str]) -> bool:
    blob = " ".join([t.lower() for t in texts if t])
    return any(kw.lower() in blob for kw in keywords)


def coerce_article_row(row: Any) -> Dict[str, Any]:
    """Normalize asyncpg row -> dict with JSON fields parsed and UUID -> str."""
    d = dict(row)
    # UUID -> str
    if isinstance(d.get("id"), uuid.UUID):
        d["id"] = str(d["id"])
    # JSON fields may arrive as strings; parse safely
    if isinstance(d.get("bullets"), str):
        try:
            d["bullets"] = json.loads(d["bullets"])
        except Exception:
            d["bullets"] = []
    if isinstance(d.get("meta"), str):
        try:
            d["meta"] = json.loads(d["meta"])
        except Exception:
            d["meta"] = {}
    return d
