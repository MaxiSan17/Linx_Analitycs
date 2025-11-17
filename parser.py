"""
Lightweight parser for assisted natural language queries.

Patterns supported:
- Table: /TablaName (e.g., /Encuestas)
- Filters: quoted phrases "..." (e.g., "más de 18 años")
- Aggregation intent: words like "cuántas", "cantidad" → COUNT
- Grouping: "por <col>" (e.g., "por sede") → group_by="sede"
"""

from __future__ import annotations

import re
from typing import Dict, List, Optional


TABLE_RE = re.compile(r"/(\w+)")
QUOTE_RE = re.compile(r'"([^"]+)"')
GROUP_BY_RE = re.compile(r"\bpor\s+([A-Za-zÁ-ú_]+)", re.IGNORECASE)

COUNT_KEYWORDS = (
    "cuantas",
    "cuántas",
    "cuantos",
    "cuántos",
    "cantidad",
    "contar",
    "numero",
    "número",
)


def parse_query(text: str) -> Dict[str, Optional[List[str]] | Optional[str]]:
    if not text:
        return {"tabla": "", "filtros_texto": [], "aggregation": None, "group_by": None}

    table_match = TABLE_RE.search(text)
    tabla = table_match.group(1) if table_match else ""

    filtros = QUOTE_RE.findall(text)

    lower = text.lower()
    aggregation: Optional[str] = None
    if any(k in lower for k in COUNT_KEYWORDS):
        aggregation = "count"

    group_by: Optional[str] = None
    m = GROUP_BY_RE.search(text)
    if m:
        group_by = m.group(1)

    return {
        "tabla": tabla,
        "filtros_texto": filtros,
        "aggregation": aggregation,
        "group_by": group_by,
    }
