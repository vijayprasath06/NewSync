"""Auth helper endpoints (non-sensitive).
Supabase handles auth; this exposes a simple helper route.
"""
from __future__ import annotations

from fastapi import APIRouter

router = APIRouter()


@router.get("/auth/providers")
async def providers():
    return {"providers": ["google", "email"]}
