# Architecture

- FastAPI backend with APScheduler jobs to fetch NewsAPI every 6h and purge daily.
- asyncpg for Postgres (Supabase). Summaries precomputed via t5-small and stored as JSONB bullets.
- Popularity combines recency and clicks. Trending queries order by popularity_score.
- Next.js frontend queries backend for articles/trending and renders Tailwind cards.
- Student widget is a small UMD JS that fetches student feed and renders compact cards.
