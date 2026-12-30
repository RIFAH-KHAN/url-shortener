import os

from psycopg_pool import ConnectionPool

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/shortener",
)

pool = ConnectionPool(DATABASE_URL, min_size=2, max_size=10, open=False)


def get_connection():
    return pool.connection()


def init_db():
    pool.open(wait=True, timeout=15)
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS urls (
                short_code VARCHAR(10) PRIMARY KEY,
                long_url   TEXT NOT NULL,
                created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                expires_at TIMESTAMPTZ
            )
            """
        )
        conn.execute(
            "ALTER TABLE urls ADD COLUMN IF NOT EXISTS expires_at TIMESTAMPTZ"
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS clicks (
                id         BIGSERIAL PRIMARY KEY,
                short_code VARCHAR(10) NOT NULL REFERENCES urls(short_code),
                clicked_at TIMESTAMPTZ NOT NULL DEFAULT now(),
                user_agent TEXT,
                referer    TEXT
            )
            """
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_clicks_code ON clicks (short_code)"
        )
