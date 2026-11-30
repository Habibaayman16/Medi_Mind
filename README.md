# MediMind AI Backend

FastAPI + MySQL backend. Feature 1: role-based authentication (patient, doctor, admin).

## Run locally

1. Create the database in MySQL: `CREATE DATABASE medimind CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;` and a MySQL user with access to it.
2. Create the environment: `python -m venv venv`, then `venv\Scripts\activate`, then `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and fill in your own values. Never commit `.env`.
4. Create the tables and the first admin: `alembic upgrade head`, then `python -m scripts.seed_admin`.
5. Start the server: `uvicorn app.main:app --reload`, then open http://127.0.0.1:8000/docs