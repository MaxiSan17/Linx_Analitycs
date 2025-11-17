"""
SQLite utilities: connection management, schema helpers, and safe SELECT execution.

Assumptions:
- Local, offline use.
- Only SELECT queries are allowed through this module.
"""

from __future__ import annotations

import os
import re
import sqlite3
from contextlib import contextmanager
from typing import Any, Dict, Iterable, List, Tuple


DEFAULT_DB_PATH = os.getenv("APP_DB_PATH", os.path.join("data", "sqlite", "app.db"))


def ensure_dirs(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)


def sanitize_table_name(name: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9_]+", "_", name.strip())
    return safe[:64] or "table"


@contextmanager
def connect(db_path: str = DEFAULT_DB_PATH):
    ensure_dirs(db_path)
    conn = sqlite3.connect(db_path)
    try:
        conn.row_factory = sqlite3.Row
        yield conn
    finally:
        conn.close()


def init_meta(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS _meta_tables (
            table_name TEXT PRIMARY KEY,
            source_csv TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS _meta_columns (
            table_name TEXT,
            column_name TEXT,
            tech_type TEXT,
            nullable INTEGER,
            sample_values TEXT,
            PRIMARY KEY (table_name, column_name)
        )
        """
    )
    conn.commit()


def create_table(conn: sqlite3.Connection, table_name: str, columns: List[Tuple[str, str]]) -> None:
    tn = sanitize_table_name(table_name)
    cols_sql = ", ".join([f"{sanitize_table_name(n)} {t}" for n, t in columns])
    conn.execute(f"CREATE TABLE IF NOT EXISTS {tn} ({cols_sql})")
    conn.commit()


def validate_select_sql(sql: str) -> None:
    if not isinstance(sql, str):
        raise ValueError("SQL must be a string")
    normalized = sql.strip().lower()
    if not normalized.startswith("select"):
        raise ValueError("Only SELECT statements are allowed")
    # Very basic guardrails: forbid multiple statements and dangerous keywords
    if ";" in normalized.strip().rstrip(";"):
        raise ValueError("Multiple statements are not allowed")
    forbidden = ["insert", "update", "delete", "drop", "alter", "create ", "attach", "pragma"]
    for kw in forbidden:
        if re.search(rf"\b{kw}\b", normalized):
            raise ValueError(f"Forbidden keyword in SQL: {kw.strip()}")


def ensure_limit(sql: str, default_limit: int = 100) -> str:
    normalized = sql.strip()
    if re.search(r"\blimit\b", normalized, flags=re.IGNORECASE):
        return sql
    return f"{normalized} LIMIT {default_limit}"


def get_table_schema(conn: sqlite3.Connection, table_name: str) -> List[Dict[str, Any]]:
    tn = sanitize_table_name(table_name)
    cur = conn.execute(f"PRAGMA table_info({tn})")
    rows = cur.fetchall()
    return [
        {"cid": r[0], "name": r[1], "type": r[2], "notnull": r[3], "dflt_value": r[4], "pk": r[5]}
        for r in rows
    ]


def table_exists(conn: sqlite3.Connection, table_name: str) -> bool:
    tn = sanitize_table_name(table_name)
    cur = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND lower(name)=lower(?)", (tn,)
    )
    return cur.fetchone() is not None


def execute_select(conn: sqlite3.Connection, sql: str, params: Iterable[Any] | None = None) -> Dict[str, Any]:
    validate_select_sql(sql)
    cur = conn.execute(sql, tuple(params or []))
    columns = [d[0] for d in cur.description]
    rows = [dict(zip(columns, row)) for row in cur.fetchall()]
    return {"columns": columns, "rows": rows}

