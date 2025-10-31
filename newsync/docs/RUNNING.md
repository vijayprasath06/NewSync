# Running NEWSYNC locally

Prereqs: Python 3.10+, Node 18+, Postgres (Supabase or local), Windows PowerShell.

1) Backend setup
- python -m venv .venv ; .\.venv\Scripts\Activate.ps1
- pip install -r newsync/backend/app/requirements.txt

2) Database
- Create a Supabase project (or local Postgres) and set DATABASE_URL accordingly.
- Run migration SQL in newsync/backend/app/migrations/0001_init.sql

3) Env
- Copy .env.example to .env and fill values.

4) Warm model (optional)
- python newsync/backend/app/scripts/fetch_once.py

5) Start backend
- uvicorn app.main:app --reload --port 8000 --app-dir newsync/backend/app

6) Frontend
- cd newsync/frontend/nextjs-app
- npm install
- npm run dev
