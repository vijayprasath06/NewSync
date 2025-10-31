"""
Main FastAPI application for NEWSYNC.
- Wires routers, CORS, startup/shutdown events.
- Initializes DB pool, summarizer, APScheduler jobs.
"""
from __future__ import annotations

import asyncio
import os
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core import db
from app.core.scheduler import init_scheduler, shutdown_scheduler
from app.api.articles import router as articles_router
from app.api.trending import router as trending_router
from app.api.student import router as student_router
from app.api.auth import router as auth_router


log = logging.getLogger("newsync")


app = FastAPI(title="NEWSYNC API", version="0.1.0")


# CORS (dev-friendly; narrow in production)
origins = (
    settings.CORS_ALLOW_ORIGINS
    if isinstance(settings.CORS_ALLOW_ORIGINS, list)
    else [o.strip() for o in str(settings.CORS_ALLOW_ORIGINS).split(",") if o.strip()]
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,  # keep False when using wildcard origins
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def on_startup() -> None:
    # Init logging
    from app.core.logging import configure_logging

    configure_logging(level=settings.LOG_LEVEL)
    log.info("Starting NEWSYNC API [env=%s]", settings.ENV)
    skip_db = os.getenv("NEWSYNC_SKIP_DB", "false").lower() in ("1", "true", "yes")
    if skip_db:
        log.info("Skipping DB initialization (NEWSYNC_SKIP_DB=true)")
    else:
        try:
            await db.init_pool(settings.DATABASE_URL)
        except Exception as exc:
            log.exception("DB init failed, continuing without DB: %s", exc)

    try:
        init_scheduler()
    except Exception:
        log.exception("Failed to init scheduler")


@app.on_event("shutdown")
async def on_shutdown() -> None:
    await shutdown_scheduler()
    await db.close_pool()
    log.info("Shutting down NEWSYNC API [env=%s]", settings.ENV)
    log.info("Shutdown complete")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


# Routers
app.include_router(articles_router, prefix="/api")
app.include_router(trending_router, prefix="/api")
app.include_router(student_router, prefix="/api")
app.include_router(auth_router, prefix="/api")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=settings.FASTAPI_PORT, reload=True)
