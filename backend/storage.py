import sqlite3
import os
import threading
from datetime import datetime, timedelta

DB_PATH = "data/ticks.db"
BATCH_SIZE = 50  # commit every N rows

_lock = threading.Lock()
_buffer = []


def init_db():
    """
    Initialize SQLite database and ticks table
    """
    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ticks (
            timestamp TEXT,
            symbol TEXT,
            price REAL,
            size REAL
        )
    """)

    conn.commit()
    conn.close()


def insert_tick(tick: dict):
    """
    Buffer tick and insert into DB in batches
    """
    global _buffer

    with _lock:
        _buffer.append(
            (tick["timestamp"], tick["symbol"], tick["price"], tick["size"])
        )

        if len(_buffer) >= BATCH_SIZE:
            _flush()


def _flush():
    """
    Write buffered ticks to SQLite
    """
    global _buffer

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.executemany(
        "INSERT INTO ticks VALUES (?, ?, ?, ?)",
        _buffer
    )

    conn.commit()
    conn.close()

    print(f"[DB] Inserted {len(_buffer)} rows")
    _buffer = []


def fetch_last_minutes(symbol: str, minutes: int):
    """
    Fetch ticks for a symbol from last N minutes
    """
    since = (datetime.utcnow() - timedelta(minutes=minutes)).isoformat()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT timestamp, symbol, price, size
        FROM ticks
        WHERE symbol = ?
        AND timestamp >= ?
        ORDER BY timestamp ASC
        """,
        (symbol, since)
    )

    rows = cursor.fetchall()
    conn.close()

    return rows
