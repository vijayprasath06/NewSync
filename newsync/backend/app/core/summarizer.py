"""Summarization using Hugging Face transformers (t5-small).
Provides generate_bullets(text) -> List[str].
"""
from __future__ import annotations

from typing import List
from transformers import pipeline  # type: ignore
import logging

from app.core.config import settings

_pipe = None
log = logging.getLogger("newsync.summarizer")


def get_pipeline():
    global _pipe
    if _pipe is None:
        log.info("Loading summarization model %s on %s", settings.HF_MODEL, settings.HF_DEVICE)
        # device=-1 for CPU; trust_remote_code not needed
        _pipe = pipeline(
            "summarization",
            model=settings.HF_MODEL,
            tokenizer=settings.HF_MODEL,
            device=-1,
        )
    return _pipe


def _trim_text(text: str, max_chars: int = 4000) -> str:
    text = (text or "").strip()
    if len(text) > max_chars:
        return text[:max_chars]
    return text


def generate_bullets(text: str) -> List[str]:
    """Generate 2-6 concise bullet points from text using t5-small.
    This is CPU-friendly and keeps output brief.
    """
    if not text:
        return []
    pipe = get_pipeline()
    prompt = f"Summarize into concise bullet points:\n\n{text}"
    prompt = _trim_text(prompt)
    max_len = max(60, settings.SUMMARY_MAX_LENGTH)
    min_len = min(30, settings.SUMMARY_MIN_LENGTH)
    result = pipe(prompt, max_length=max_len, min_length=min_len, do_sample=False)
    summary = result[0]["summary_text"] if isinstance(result, list) else result["summary_text"]
    # Split into bullets; t5 may produce sentences; split on ; . or newlines
    raw_lines = [ln.strip(" -•\n\t") for ln in summary.replace(";", ".").split(".")]
    bullets = [ln for ln in raw_lines if len(ln) > 2]
    if len(bullets) > 6:
        bullets = bullets[:6]
    if len(bullets) < 2 and "\n" in summary:
        extra = [ln.strip(" -•\n\t") for ln in summary.splitlines() if len(ln.strip()) > 2]
        bullets = extra[:6]
    return bullets
