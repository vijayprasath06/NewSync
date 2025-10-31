"""Run one fetch cycle for all genres and print summary."""
from __future__ import annotations

import asyncio
from app.core.config import settings
from app.core import db
from app.core.scheduler import fetch_all_genres_job


async def main():
    await db.init_pool(settings.DATABASE_URL)
    await fetch_all_genres_job()
    await db.close_pool()


if __name__ == "__main__":
    asyncio.run(main())
