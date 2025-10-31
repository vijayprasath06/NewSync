"""Articles API router: list, get, track-click."""
from __future__ import annotations

from fastapi import APIRouter, Query, HTTPException
from app.core import db
from app.core.utils import coerce_article_row
from app.models.schemas import Article

router = APIRouter()


@router.get("/articles")
async def list_articles(
    genre: str = Query("tech"),
    page: int = Query(1, ge=1),
    per_page: int = Query(20, ge=1, le=50),
):
    rows = await db.get_articles(genre=genre, page=page, per_page=per_page)
    items = [Article(**coerce_article_row(r)).model_dump() for r in rows]
    return {"items": items, "page": page, "per_page": per_page}


@router.get("/articles/{article_id}")
async def get_article(article_id: str):
    row = await db.get_article(article_id)
    if not row:
        raise HTTPException(status_code=404, detail="Not found")
    return Article(**coerce_article_row(row)).model_dump()


@router.post("/articles/{article_id}/click")
async def track_click(article_id: str):
    await db.increment_click(article_id)
    return {"ok": True}
