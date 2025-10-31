"""Async Postgres access via asyncpg for NEWSYNC.
Provides connection pool, basic queries, and helpers.
"""
from __future__ import annotations

import asyncpg
from typing import Any, Dict, List, Optional
import json
from datetime import datetime, timezone

pool: Optional[asyncpg.Pool] = None


async def init_pool(dsn: str) -> None:
    global pool
    pool = await asyncpg.create_pool(dsn=dsn, min_size=1, max_size=5)


async def close_pool() -> None:
    global pool
    if pool:
        await pool.close()
        pool = None


async def fetchrow(query: str, *args) -> Optional[asyncpg.Record]:
    assert pool is not None
    async with pool.acquire() as conn:
        return await conn.fetchrow(query, *args)


async def fetch(query: str, *args) -> List[asyncpg.Record]:
    assert pool is not None
    async with pool.acquire() as conn:
        return await conn.fetch(query, *args)


async def execute(query: str, *args) -> str:
    assert pool is not None
    async with pool.acquire() as conn:
        return await conn.execute(query, *args)


async def upsert_article(article: Dict[str, Any]) -> Optional[str]:
    """Insert article if not exists by URL; return article id (uuid) if inserted or existing."""
    # Ensure timestamps are timezone-aware ISO strings
    published_at = article.get("published_at")
    fetched_at = article.get("fetched_at")
    if isinstance(published_at, datetime):
        article["published_at"] = published_at.astimezone(timezone.utc)
    if isinstance(fetched_at, datetime):
        article["fetched_at"] = fetched_at.astimezone(timezone.utc)

    sql = """
    INSERT INTO articles (id, title, url, source, genre, published_at, fetched_at, raw_text, bullets, num_bullets, is_student_news, popularity_score, clicks, meta)
    VALUES (gen_random_uuid(), $1, $2, $3, $4, $5, $6, $7, $8::jsonb, $9, $10, $11, $12, $13::jsonb)
    ON CONFLICT (url) DO UPDATE SET
        title = EXCLUDED.title,
        source = EXCLUDED.source,
        genre = EXCLUDED.genre,
        published_at = EXCLUDED.published_at,
        fetched_at = EXCLUDED.fetched_at,
        raw_text = EXCLUDED.raw_text,
        bullets = EXCLUDED.bullets,
        num_bullets = EXCLUDED.num_bullets,
        is_student_news = EXCLUDED.is_student_news,
        popularity_score = EXCLUDED.popularity_score,
        meta = EXCLUDED.meta
    RETURNING id
    """
    row = await fetchrow(
        sql,
        article.get("title"),
        article.get("url"),
        article.get("source"),
        article.get("genre"),
        article.get("published_at"),
        article.get("fetched_at"),
        article.get("raw_text"),
        json.dumps(article.get("bullets") or []),
        int(article.get("num_bullets") or 0),
        bool(article.get("is_student_news") or False),
        float(article.get("popularity_score") or 0.0),
        int(article.get("clicks") or 0),
        json.dumps(article.get("meta") or {}),
    )
    return row["id"] if row else None


async def increment_click(article_id: str, user_id: Optional[str] = None) -> None:
    await execute("UPDATE articles SET clicks = clicks + 1 WHERE id = $1", article_id)
    await execute(
        "INSERT INTO clicks (id, article_id, user_id, created_at) VALUES (gen_random_uuid(), $1, $2, NOW())",
        article_id,
        user_id,
    )


async def recompute_popularity(article_id: str) -> None:
    sql = """
    WITH vars AS (
      SELECT EXTRACT(EPOCH FROM (NOW() - a.published_at)) AS recency_seconds,
             a.clicks as clicks
      FROM articles a WHERE a.id = $1
    )
    UPDATE articles a SET popularity_score = 0.7 * GREATEST(0, 1 - (v.recency_seconds / (7*24*3600))) + 0.3 * (v.clicks::float / (1 + GREATEST(v.clicks, 10)))
    FROM vars v WHERE a.id = $1;
    """
    await execute(sql, article_id)


async def get_articles(genre: Optional[str], page: int, per_page: int) -> List[asyncpg.Record]:
    offset = (page - 1) * per_page
    if genre and genre != "all":
        return await fetch(
            """
            SELECT * FROM articles WHERE genre = $1
            ORDER BY published_at DESC
            OFFSET $2 LIMIT $3
            """,
            genre,
            offset,
            per_page,
        )
    return await fetch(
        """
        SELECT * FROM articles
        ORDER BY published_at DESC
        OFFSET $1 LIMIT $2
        """,
        offset,
        per_page,
    )


async def get_article(article_id: str) -> Optional[asyncpg.Record]:
    return await fetchrow("SELECT * FROM articles WHERE id=$1", article_id)


async def get_trending(genre: Optional[str], limit: int) -> List[asyncpg.Record]:
    if genre and genre != "all":
        return await fetch(
            "SELECT * FROM articles WHERE genre=$1 ORDER BY popularity_score DESC NULLS LAST LIMIT $2",
            genre,
            limit,
        )
    return await fetch(
        "SELECT * FROM articles ORDER BY popularity_score DESC NULLS LAST LIMIT $1",
        limit,
    )


async def get_student_feed(limit: int) -> List[asyncpg.Record]:
    return await fetch(
        "SELECT * FROM articles WHERE is_student_news = TRUE ORDER BY published_at DESC LIMIT $1",
        limit,
    )


async def purge_old(days: int = 7) -> None:
    await execute("DELETE FROM articles WHERE published_at < NOW() - ($1 || ' days')::interval", days)
