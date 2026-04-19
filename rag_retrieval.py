# -*- coding: utf-8 -*-
"""
Lexical RAG retrieval over device characteristics (FTS5 + BM25).

Documents = title + specs_text + feature tags. No external ML dependencies;
swap this module for Chroma / embeddings if needed.
"""
from __future__ import annotations

import re
import sqlite3
from typing import List, Tuple


def _fts_safe_tokens(query: str, max_tokens: int = 12) -> List[str]:
    raw = re.findall(r"[\w\u0400-\u04FF]{2,}", query.lower(), flags=re.UNICODE)
    out: List[str] = []
    for t in raw:
        if t in {"and", "or", "not"}:
            continue
        if t not in out:
            out.append(t)
        if len(out) >= max_tokens:
            break
    return out


def build_match_query(query: str) -> str:
    toks = _fts_safe_tokens(query)
    if not toks:
        return ""
    # OR broadens recall for short Russian queries
    return " OR ".join(toks)


def search_device_ids(conn: sqlite3.Connection, query: str, limit: int = 400) -> List[Tuple[int, float]]:
    """Return (device_id, bm25_score) sorted best-first (lower bm25 is better)."""
    mq = build_match_query(query)
    if not mq:
        return []
    cur = conn.execute(
        """
        SELECT d.id AS id, bm25(devices_fts) AS s
        FROM devices_fts
        JOIN devices AS d ON d.id = devices_fts.rowid
        WHERE devices_fts MATCH ?
        ORDER BY s ASC
        LIMIT ?
        """,
        (mq, int(limit)),
    )
    return [(int(r["id"]), float(r["s"])) for r in cur.fetchall()]


def fetch_devices_by_ids(conn: sqlite3.Connection, ids: List[int]) -> List[sqlite3.Row]:
    if not ids:
        return []
    placeholders = ",".join("?" * len(ids))
    cur = conn.execute(
        f"SELECT * FROM devices WHERE id IN ({placeholders})",
        ids,
    )
    rows = {int(r["id"]): r for r in cur.fetchall()}
    return [rows[i] for i in ids if i in rows]
