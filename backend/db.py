from __future__ import annotations

from contextlib import contextmanager
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).parent / "sensor.db"


@contextmanager
def get_conn():
    conn = sqlite3.connect(DB_PATH, timeout=5.0)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    with get_conn() as conn:
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                temperature REAL NOT NULL,
                humidity REAL NOT NULL,
                is_alarm INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
            )
        """)
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_readings_created_at "
            "ON readings(created_at);"
        )


def insert_reading(temperature: float, humidity: float, is_alarm: bool) -> int:
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO readings (temperature, humidity, is_alarm) VALUES (?, ?, ?)",
            (temperature, humidity, int(is_alarm)),
        )
        return int(cur.lastrowid)


def fetch_readings(limit: int = 100) -> list[dict]:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id, temperature, humidity, is_alarm, created_at "
            "FROM readings ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(r) for r in reversed(rows)]


def fetch_latest() -> dict | None:
    with get_conn() as conn:
        row = conn.execute(
            "SELECT id, temperature, humidity, is_alarm, created_at "
            "FROM readings ORDER BY id DESC LIMIT 1"
        ).fetchone()
    return dict(row) if row else None


def fetch_stats(hours: int = 24) -> dict:
    with get_conn() as conn:
        row = conn.execute(
            """
            SELECT
                COUNT(*) AS count,
                ROUND(MIN(temperature), 2) AS min_temp,
                ROUND(MAX(temperature), 2) AS max_temp,
                ROUND(AVG(temperature), 2) AS avg_temp,
                ROUND(AVG(humidity), 2) AS avg_humidity
            FROM readings
            WHERE created_at >= datetime('now', 'localtime', ?)
            """,
            (f"-{hours} hours",),
        ).fetchone()
    return dict(row)