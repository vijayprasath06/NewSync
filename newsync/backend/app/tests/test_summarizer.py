"""Tests for summarizer.generate_bullets (lightweight)."""
from __future__ import annotations

from app.core.summarizer import generate_bullets


def test_generate_bullets_basic(monkeypatch):
    # Monkeypatch pipeline to avoid heavy model load
    def fake_pipe(prompt, max_length=120, min_length=30, do_sample=False):
        return [{"summary_text": "Point one. Point two. Point three."}]

    from app.core import summarizer as mod

    mod._pipe = None
    monkeypatch.setattr(mod, "pipeline", lambda *a, **kw: fake_pipe)
    bullets = generate_bullets("This is a long article text")
    assert 2 <= len(bullets) <= 6
