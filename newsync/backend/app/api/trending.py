"""Trending API router: top-10 per genre or global."""
from __future__ import annotations

from fastapi import APIRouter, Query
from app.core import db
from app.core.utils import coerce_article_row
from app.models.schemas import Article

router = APIRouter()


@router.get("/trending")
async def trending(genre: str = Query("all"), limit: int = Query(10, ge=1, le=50)):
    rows = await db.get_trending(genre=None if genre == "all" else genre, limit=limit)
    items = [Article(**coerce_article_row(r)).model_dump() for r in rows]
    return {"items": items}
