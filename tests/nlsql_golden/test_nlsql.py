import pytest

from llm_sql import propose_sql, LLMClient


class DummyClient(LLMClient):
    def __init__(self):
        pass

    def generate(self, prompt: str) -> str:
        # Force fallback path (no LLM output)
        return ""


ENCUESTAS_SCHEMA = [
    {"name": "id", "type": "INTEGER"},
    {"name": "sede", "type": "TEXT"},
    {"name": "genero", "type": "TEXT"},
    {"name": "edad", "type": "INTEGER"},
    {"name": "puntaje", "type": "INTEGER"},
]

CLIENTES_SCHEMA = [
    {"name": "id", "type": "INTEGER"},
    {"name": "nombre", "type": "TEXT"},
    {"name": "edad", "type": "INTEGER"},
]


def test_count_6_o_7_en_caballito():
    client = DummyClient()
    filtros = ["6 o 7", "Caballito"]
    out = propose_sql(client, "Encuestas", ENCUESTAS_SCHEMA, filtros, limit=100, aggregation="count")
    sql = out["sql"].lower()
    assert "count(*)" in sql
    assert "puntaje" in sql and (" in (" in sql or "between" in sql)


def test_mayores_de_18():
    client = DummyClient()
    filtros = ["más de 18 años"]
    out = propose_sql(client, "Clientes", CLIENTES_SCHEMA, filtros, limit=100)
    sql = out["sql"].lower()
    assert "from clientes" in sql
    assert "edad > ?" in sql


def test_cantidad_por_sede():
    client = DummyClient()
    filtros = []
    out = propose_sql(
        client,
        "Encuestas",
        ENCUESTAS_SCHEMA,
        filtros,
        limit=100,
        aggregation="count",
        group_by="sede",
    )
    sql = out["sql"].lower()
    assert "select sede, count(*) as total" in sql
    assert "group by sede" in sql

