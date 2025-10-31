"""Pydantic schemas for API requests and responses."""
from __future__ import annotations

from datetime import datetime
from typing import Any, List, Optional
from pydantic import BaseModel, Field


class Article(BaseModel):
    id: str
    title: str
    url: str
    source: Optional[str] = None
    genre: Optional[str] = None
    published_at: Optional[datetime] = None
    fetched_at: Optional[datetime] = None
    raw_text: Optional[str] = None
    bullets: List[str] = Field(default_factory=list)
    num_bullets: int = 0
    is_student_news: bool = False
    popularity_score: float = 0.0
    clicks: int = 0
    meta: dict = Field(default_factory=dict)


class ArticleList(BaseModel):
    items: List[Article]
    page: int
    per_page: int


class ClickTrackPayload(BaseModel):
    article_id: str
    user_id: Optional[str] = None


class TrendingList(BaseModel):
    items: List[Article]
