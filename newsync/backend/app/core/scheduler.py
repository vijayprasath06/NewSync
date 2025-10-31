"""APScheduler jobs for fetching and purging in NEWSYNC."""
from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Any, Dict

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

from app.core.config import settings
from app.core import db
from app.core.newsapi_client import fetch_top_headlines
from app.core.summarizer import generate_bullets
from app.core.utils import compute_recency_norm, is_student_news, normalize_url, popularity_score

log = logging.getLogger("newsync.scheduler")

_scheduler: AsyncIOScheduler | None = None


async def _process_article(a: Dict[str, Any], genre: str) -> None:
    title = a.get("title") or ""
    description = a.get("description") or ""
    content = a.get("content") or description or ""
    url = normalize_url(a.get("url") or "")
    source_name = (a.get("source") or {}).get("name") or ""
    published_at_str = a.get("publishedAt")
    # NewsAPI publishedAt is ISO 8601
    published_at = datetime.fromisoformat(published_at_str.replace("Z", "+00:00")) if published_at_str else datetime.now(timezone.utc)

    # Summarize
    bullets = generate_bullets(content or description or title)
    recency_norm = compute_recency_norm(published_at)
    score = popularity_score(recency_norm, 0)
    student = is_student_news([title, description], settings.STUDENT_KEYWORDS)

    record = {
        "title": title,
        "url": url,
        "source": source_name,
        "genre": genre,
        "published_at": published_at,
        "fetched_at": datetime.now(timezone.utc),
        "raw_text": content,
        "bullets": bullets,
        "num_bullets": len(bullets),
        "is_student_news": student,
        "popularity_score": score,
        "clicks": 0,
        "meta": {"author": a.get("author"), "image_url": a.get("urlToImage")},
    }
    await db.upsert_article(record)


async def fetch_all_genres_job() -> None:
    log.info("Fetching articles for genres: %s", settings.GENRES)
    for genre in settings.GENRES:
        articles = await fetch_top_headlines(genre)
        for a in articles:
            try:
                await _process_article(a, genre)
            except Exception as e:  # noqa: BLE001
                log.exception("Failed processing article for genre %s: %s", genre, e)
    log.info("Fetch cycle complete")


async def purge_old_job() -> None:
    log.info("Purging articles older than 7 days")
    await db.purge_old(7)


async def init_scheduler(app) -> None:
    global _scheduler
    if _scheduler:
        return
    _scheduler = AsyncIOScheduler()
    _scheduler.add_job(fetch_all_genres_job, CronTrigger.from_crontab(settings.FETCH_CRON))
    _scheduler.add_job(purge_old_job, CronTrigger.from_crontab(settings.PURGE_CRON))
    _scheduler.start()
    log.info("Scheduler started with cron: fetch=%s purge=%s", settings.FETCH_CRON, settings.PURGE_CRON)


async def shutdown_scheduler() -> None:
    global _scheduler
    if _scheduler:
        _scheduler.shutdown(wait=False)
        _scheduler = None
        log.info("Scheduler stopped")
