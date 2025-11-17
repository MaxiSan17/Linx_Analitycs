"""
Local LLM client and SQL proposal generation for SQLite.

The LLM returns a proposal only. The backend validates and executes.
If the LLM is unavailable, a heuristic fallback builds a conservative query.
"""

from __future__ import annotations

import json
import os
import re
from typing import Any, Dict, List, Optional, Tuple

import requests


class LLMClient:
    def __init__(self, base_url: str | None = None, model: str | None = None, timeout: int = 30):
        self.base_url = base_url or os.getenv("LLM_BASE_URL", "http://localhost:11434")
        self.model = model or os.getenv("LLM_MODEL", "mistral")
        self.timeout = timeout

    def generate(self, prompt: str) -> str:
        """Call Ollama-compatible endpoint. Expects JSON with 'response'."""
        url = f"{self.base_url.rstrip('/')}/api/generate"
        payload = {"model": self.model, "prompt": prompt, "stream": False}
        try:
            resp = requests.post(url, json=payload, timeout=self.timeout)
            resp.raise_for_status()
            data = resp.json()
            return data.get("response", "")
        except Exception:
            return ""


def _prompt_for_sql(
    table: str,
    schema: List[Dict[str, Any]],
    filtros: List[str],
    limit: int,
    aggregation: Optional[str] = None,
    group_by: Optional[str] = None,
) -> str:
    schema_desc = ", ".join([f"{c['name']} {c['type']}" for c in schema])
    filtros_desc = "\n".join([f"- {f}" for f in filtros])
    hints = []
    if aggregation:
        hints.append(f"aggregation: {aggregation}")
    if group_by:
        hints.append(f"group_by: {group_by}")
    hints_desc = ("\n" + "\n".join(hints)) if hints else ""

    return (
        "Eres un asistente que genera SQL para SQLite. "
        "Devuelve SOLO un JSON en una línea con las claves 'sql' y 'params'. "
        "La consulta debe ser SOLO SELECT, sin comentarios, y con LIMIT si falta. "
        f"Tabla: {table}. Columnas: {schema_desc}.\n"
        f"Filtros aproximados:\n{filtros_desc}\n"
        f"Pistas:{hints_desc}\n"
        "Ejemplo de salida: {\"sql\":\"SELECT * FROM T WHERE col=? LIMIT 100\",\"params\":[\"valor\"]}"
    )


def _extract_json_line(text: str) -> Optional[Dict[str, Any]]:
    # Find first JSON object in text
    m = re.search(r"\{.*\}", text, flags=re.DOTALL)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except Exception:
        return None


def _fallback_sql(
    table: str,
    schema: List[Dict[str, Any]],
    filtros: List[str],
    limit: int,
    aggregation: Optional[str] = None,
    group_by: Optional[str] = None,
) -> Tuple[str, List[Any]]:
    # Heuristic: text LIKE across TEXT columns; simple number/range detection for common fields
    text_cols = [c["name"] for c in schema if "TEXT" in (c["type"] or "TEXT").upper()]
    num_cols = {c["name"].lower(): c["name"] for c in schema if (c["type"] or "").upper() in ("INTEGER", "REAL")}
    where = []
    params: List[Any] = []

    def has_any(cols: List[str]) -> bool:
        return len(cols) > 0

    for f in filtros:
        f_norm = f.lower().strip()
        # edad / puntaje patterns
        if any(k in num_cols for k in ("edad", "puntaje")) and re.search(r"\d", f_norm):
            # mas de N
            m = re.search(r"m[aá]s de\s*(\d+)", f_norm)
            if m:
                val = int(m.group(1))
                if "edad" in num_cols:
                    where.append(f"{num_cols['edad']} > ?")
                    params.append(val)
                    continue
            # between A y B
            m2 = re.search(r"(\d+)\s*(?:y|a|hasta)\s*(\d+)", f_norm)
            if m2 and "puntaje" in num_cols:
                a, b = int(m2.group(1)), int(m2.group(2))
                if a > b:
                    a, b = b, a
                where.append(f"{num_cols['puntaje']} BETWEEN ? AND ?")
                params.extend([a, b])
                continue
            # A o B → IN
            m3 = re.search(r"(\d+)\s*o\s*(\d+)", f_norm)
            if m3 and "puntaje" in num_cols:
                a, b = int(m3.group(1)), int(m3.group(2))
                where.append(f"{num_cols['puntaje']} IN (?, ?)")
                params.extend([a, b])
                continue
        # fallback text like across text columns
        if has_any(text_cols):
            ors = [f"LOWER({col}) LIKE LOWER(?)" for col in text_cols]
            where.append("(" + " OR ".join(ors) + ")")
            params.extend([f"%{f}%"] * len(text_cols))

    if aggregation == "count" and group_by:
        sql = f"SELECT {group_by}, COUNT(*) AS total FROM {table}"
    elif aggregation == "count":
        sql = f"SELECT COUNT(*) AS total FROM {table}"
    else:
        sql = f"SELECT * FROM {table}"
    if where:
        sql += " WHERE " + " AND ".join(where)
    if aggregation == "count" and group_by:
        sql += f" GROUP BY {group_by}"
    sql += f" LIMIT {limit}"
    return sql, params


def propose_sql(
    client: LLMClient,
    table: str,
    schema: List[Dict[str, Any]],
    filtros: List[str],
    limit: int = 100,
    aggregation: Optional[str] = None,
    group_by: Optional[str] = None,
) -> Dict[str, Any]:
    prompt = _prompt_for_sql(table, schema, filtros, limit, aggregation=aggregation, group_by=group_by)
    text = client.generate(prompt)
    data = _extract_json_line(text) if text else None
    if data and isinstance(data, dict) and "sql" in data and "params" in data:
        return {"sql": data["sql"], "params": data.get("params", [])}
    # fallback
    sql, params = _fallback_sql(table, schema, filtros, limit, aggregation=aggregation, group_by=group_by)
    return {"sql": sql, "params": params}
