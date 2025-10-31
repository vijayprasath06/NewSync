# NEWSYNC

Public-facing, laptop-friendly news aggregator.

See docs/RUNNING.md for setup. Key features:
- Trending top-10 per genre
- AI bullet summaries (t5-small)
- Student feed + embeddable widget
- Supabase Auth (Google/Email) for frontend

Quickstart (Windows PowerShell):
1. python -m venv .venv ; .\.venv\Scripts\Activate.ps1
2. pip install -r newsync/backend/app/requirements.txt
3. copy .env.example to .env and fill values
4. python newsync\backend\app\scripts\apply_migrations.py
5. uvicorn app.main:app --reload --port 8000 --app-dir newsync/backend/app
6. cd newsync/frontend/nextjs-app ; npm install ; npm run dev

