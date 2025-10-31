"""Configuration loader for NEWSYNC.
Reads environment variables and exposes a typed settings object.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import List
from dotenv import load_dotenv

load_dotenv()  # load from .env if present


def _split_csv(value: str, default: List[str]) -> List[str]:
    if not value:
        return default
    return [v.strip() for v in value.split(",") if v.strip()]


@dataclass
class Settings:
    ENV: str = os.getenv("ENV", "dev")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    FASTAPI_PORT: int = int(os.getenv("FASTAPI_PORT", "8000"))

    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/postgres")

    NEWSAPI_KEY: str = os.getenv("NEWSAPI_KEY", "")
    NEWSAPI_BASE_URL: str = os.getenv("NEWSAPI_BASE_URL", "https://newsapi.org/v2")

    HF_MODEL: str = os.getenv("HF_MODEL", "t5-small")
    HF_DEVICE: str = os.getenv("HF_DEVICE", "cpu")  # cpu by default
    SUMMARY_MAX_LENGTH: int = int(os.getenv("SUMMARY_MAX_LENGTH", "120"))
    SUMMARY_MIN_LENGTH: int = int(os.getenv("SUMMARY_MIN_LENGTH", "30"))

    FETCH_CRON: str = os.getenv("SCHED_CRON_FETCH", "0 */6 * * *")
    PURGE_CRON: str = os.getenv("SCHED_CRON_PURGE", "0 0 * * *")

    CORS_ALLOW_ORIGINS: List[str] = None  # set in __post_init__

    STUDENT_KEYWORDS: List[str] = None

    GENRES: List[str] = None

    def __post_init__(self):
        self.CORS_ALLOW_ORIGINS = _split_csv(os.getenv("CORS_ALLOW_ORIGINS", "*"), ["*"])
        self.STUDENT_KEYWORDS = _split_csv(
            os.getenv(
                "STUDENT_KEYWORDS",
                "placement,internship,campus,college,admission,scholarship,coding,hackathon,research,computer science,AI,ML,data",
            ),
            [],
        )
        self.GENRES = _split_csv(
            os.getenv("GENRES", "tech,business,sports,politics,entertainment,science"),
            ["tech", "business", "sports", "politics", "entertainment", "science"],
        )


settings = Settings()
