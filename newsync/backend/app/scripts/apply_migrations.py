"""Apply initial SQL migrations to the configured DATABASE_URL."""
from __future__ import annotations

import asyncio
from pathlib import Path
from app.core import db
from app.core.config import settings


async def main():
    sql_path = Path(__file__).resolve().parents[1] / "migrations" / "0001_init.sql"
    sql = sql_path.read_text(encoding="utf-8")
    await db.init_pool(settings.DATABASE_URL)
    # Execute all statements
    for stmt in [s.strip() for s in sql.split(";\n") if s.strip()]:
        await db.execute(stmt)
    await db.close_pool()
    print("Migrations applied")


if __name__ == "__main__":
    asyncio.run(main())
