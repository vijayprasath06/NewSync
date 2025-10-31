"""Purge articles older than 7 days."""
from __future__ import annotations

import asyncio
from app.core.config import settings
from app.core import db


async def main():
    await db.init_pool(settings.DATABASE_URL)
    await db.purge_old(7)
    await db.close_pool()


if __name__ == "__main__":
    asyncio.run(main())
