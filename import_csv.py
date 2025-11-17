"""
CSV → SQLite import pipeline with schema inference and preview.

Key operations:
- Infer technical types (INTEGER, REAL, TEXT, DATE) using pandas sampling.
- Provide preview (columns + sample rows) for user approval.
- On approval, create the final SQLite table and load CSV in chunks.
"""

from __future__ import annotations

import csv
import io
import os
from typing import Any, Dict, Iterable, List, Tuple

import pandas as pd

from db import create_table, init_meta, sanitize_table_name


TECH_TYPES = ("INTEGER", "REAL", "TEXT", "DATE")


def sniff_delimiter(sample_bytes: bytes) -> str:
    try:
        sample = sample_bytes.decode("utf-8", errors="ignore")
        dialect = csv.Sniffer().sniff(sample, delimiters=[",", ";", "\t", "|"])
        return dialect.delimiter
    except Exception:
        return ","


def infer_sqlite_type(series: pd.Series) -> str:
    if pd.api.types.is_integer_dtype(series):
        return "INTEGER"
    if pd.api.types.is_float_dtype(series):
        return "REAL"
    # Attempt date detection from strings
    if pd.api.types.is_object_dtype(series) or pd.api.types.is_string_dtype(series):
        sample = series.dropna().astype(str).head(200)
        if not sample.empty:
            parsed = pd.to_datetime(sample, errors="coerce", utc=False, infer_datetime_format=True)
            ratio = parsed.notna().mean() if len(parsed) else 0.0
            if ratio > 0.7:
                return "DATE"
    return "TEXT"


def propose_schema_from_df(df: pd.DataFrame) -> List[Tuple[str, str]]:
    cols: List[Tuple[str, str]] = []
    for name in df.columns:
        col_type = infer_sqlite_type(df[name])
        cols.append((str(name), col_type))
    return cols


def preview_csv(file_bytes: bytes, filename: str, sample_rows: int = 20) -> Dict[str, Any]:
    delimiter = sniff_delimiter(file_bytes[:10000])
    df = pd.read_csv(io.BytesIO(file_bytes), delimiter=delimiter, nrows=500)
    schema = propose_schema_from_df(df)
    preview = df.head(sample_rows).fillna("").astype(str).to_dict(orient="records")
    table_suggestion = os.path.splitext(os.path.basename(filename))[0]
    return {
        "table_suggestion": sanitize_table_name(table_suggestion),
        "delimiter": delimiter,
        "columns": [{"name": n, "detected_type": t} for n, t in schema],
        "preview_rows": preview,
    }


def load_csv_to_sqlite(
    conn,
    file_bytes: bytes,
    table_name: str,
    columns: List[Tuple[str, str]],
    delimiter: str | None = None,
    chunk_size: int = 5000,
    source_csv: str | None = None,
) -> Dict[str, Any]:
    tn = sanitize_table_name(table_name)
    create_table(conn, tn, columns)

    delimiter = delimiter or ","
    total_rows = 0

    # PRAGMAs for faster bulk load
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=OFF")

    names = [c[0] for c in columns]
    placeholders = ",".join(["?"] * len(names))
    insert_sql = f"INSERT INTO {tn} ({', '.join(names)}) VALUES ({placeholders})"

    for chunk in pd.read_csv(io.BytesIO(file_bytes), delimiter=delimiter, chunksize=chunk_size):
        # Reorder/trim columns to match final schema
        data = chunk.fillna(None)
        for name, col_type in columns:
            if name not in data.columns:
                data[name] = None
        data = data[[name for name, _ in columns]]
        rows = [tuple(x if x is not pd.NA else None for x in rec) for rec in data.itertuples(index=False, name=None)]
        conn.executemany(insert_sql, rows)
        total_rows += len(rows)

    # Update simple metadata
    try:
        conn.execute(
            "INSERT OR REPLACE INTO _meta_tables(table_name, source_csv) VALUES (?, ?)",
            (tn, source_csv or ""),
        )
        for name, col_type in columns:
            conn.execute(
                "INSERT OR REPLACE INTO _meta_columns(table_name, column_name, tech_type, nullable, sample_values) VALUES (?,?,?,?,?)",
                (tn, name, col_type, 1, None),
            )
    except Exception:
        pass

    conn.commit()
    return {"table_name": tn, "rows_loaded": total_rows}
