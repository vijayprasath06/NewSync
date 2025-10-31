-- Initial schema for NEWSYNC
CREATE EXTENSION IF NOT EXISTS pgcrypto; -- for gen_random_uuid()

CREATE TABLE IF NOT EXISTS articles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title TEXT,
    url TEXT UNIQUE,
    source TEXT,
    genre TEXT,
    published_at TIMESTAMPTZ,
    fetched_at TIMESTAMPTZ,
    raw_text TEXT,
    bullets JSONB,
    num_bullets INT,
    is_student_news BOOLEAN DEFAULT FALSE,
    popularity_score DOUBLE PRECISION DEFAULT 0,
    clicks INT DEFAULT 0,
    meta JSONB
);

-- Indexes
CREATE INDEX IF NOT EXISTS idx_articles_genre ON articles(genre);
CREATE INDEX IF NOT EXISTS idx_articles_published_at ON articles(published_at);
CREATE INDEX IF NOT EXISTS idx_articles_popularity ON articles(popularity_score);
CREATE INDEX IF NOT EXISTS idx_articles_student ON articles(is_student_news);

CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    supabase_uid TEXT UNIQUE,
    email TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS clicks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    article_id UUID REFERENCES articles(id) ON DELETE CASCADE,
    user_id UUID NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
