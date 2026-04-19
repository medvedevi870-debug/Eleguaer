# -*- coding: utf-8 -*-
"""Paths and SQLite connection for the generated device catalog."""
from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
DB_PATH = DATA_DIR / "devices.db"


def connect() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def device_count(conn: Optional[sqlite3.Connection] = None) -> int:
    own = conn is None
    if own:
        if not DB_PATH.is_file():
            return 0
        conn = connect()
    try:
        cur = conn.execute("SELECT COUNT(*) AS c FROM devices")
        row = cur.fetchone()
        return int(row["c"]) if row else 0
    finally:
        if own and conn:
            conn.close()


def db_ready() -> bool:
    return DB_PATH.is_file() and device_count() > 0
