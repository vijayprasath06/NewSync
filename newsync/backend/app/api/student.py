"""Student feed router and widget config."""
from __future__ import annotations

from fastapi import APIRouter, Query
from app.core import db
from app.core.utils import coerce_article_row
from app.models.schemas import Article

router = APIRouter()


@router.get("/student-feed")
async def student_feed(limit: int = Query(10, ge=1, le=50)):
    rows = await db.get_student_feed(limit)
    items = [Article(**coerce_article_row(r)).model_dump() for r in rows]
    return {"items": items}


@router.get("/widget-config")
async def widget_config():
    return {"status": "ok", "note": "Provide any dynamic widget config here if needed."}
