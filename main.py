from __future__ import annotations

import io
import json
import logging
import os
from typing import Any, Dict, List, Tuple

from fastapi import FastAPI, File, HTTPException, UploadFile, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, HTMLResponse

from db import (
    connect,
    execute_select,
    get_table_schema,
    init_meta,
    ensure_limit,
    validate_select_sql,
)
from import_csv import preview_csv, load_csv_to_sqlite, propose_schema_from_df
from parser import parse_query
from llm_sql import LLMClient, propose_sql

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Local NL→SQL over SQLite", version="0.1.0")

# Enable CORS for frontend development server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    with connect() as conn:
        init_meta(conn)


@app.get("/")
def root() -> HTMLResponse:
    """Welcome page with instructions."""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>NL→SQL API</title>
        <style>
            body { font-family: monospace; background: #0d1117; color: #c9d1d9; padding: 40px; }
            h1 { color: #58a6ff; }
            a { color: #58a6ff; }
            code { background: #161b22; padding: 2px 6px; border-radius: 3px; }
        </style>
    </head>
    <body>
        <h1>NL→SQL API Server</h1>
        <p>✓ Server is running</p>
        <h2>Available Endpoints:</h2>
        <ul>
            <li><code>GET /health</code> - Health check</li>
            <li><code>GET /tables</code> - List all tables</li>
            <li><code>POST /import</code> - Import CSV file</li>
            <li><code>POST /query</code> - Natural language query</li>
        </ul>
        <h2>Documentation:</h2>
        <ul>
            <li><a href="/docs">Swagger UI</a></li>
            <li><a href="/redoc">ReDoc</a></li>
        </ul>
        <h2>Frontend:</h2>
        <p>The interactive frontend should be running at <a href="http://localhost:3000">http://localhost:3000</a></p>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)


@app.get("/health")
def health() -> Dict[str, Any]:
    return {"status": "ok"}


@app.get("/tables")
def get_tables() -> Dict[str, Any]:
    """Get list of all tables in the database (excluding metadata tables)."""
    with connect() as conn:
        cur = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE '_meta_%' ORDER BY name"
        )
        tables = [row[0] for row in cur.fetchall()]
        return {"tables": tables}


@app.post("/import")
async def import_csv(
    file: UploadFile = File(...),
    apply: bool = Query(default=False, description="If true, create table and import data"),
    table_name: str | None = Query(default=None),
    delimiter: str | None = Query(default=None),
    schema_json: str | None = Query(default=None, description="JSON of columns [{name, type}]")
):
    logger.info(f"CSV import request - file: {file.filename}, apply: {apply}, table_name: {table_name}")

    try:
        content = await file.read()
        logger.info(f"File read successfully - size: {len(content)} bytes")

        if not apply:
            # Preview mode
            logger.info("Generating preview...")
            prev = preview_csv(content, file.filename)
            logger.info(f"Preview generated - {len(prev.get('columns', []))} columns, {len(prev.get('preview_rows', []))} preview rows")
            return JSONResponse(prev)

        # Apply (import)
        logger.info("Starting CSV import...")
        cols: List[Tuple[str, str]]
        if schema_json:
            data = json.loads(schema_json)
            cols = [(c["name"], c["type"]) for c in data]
            logger.info(f"Using provided schema - {len(cols)} columns")
        else:
            # If schema not provided, infer from a sample and apply
            prev = preview_csv(content, file.filename)
            cols = [(c["name"], c["detected_type"]) for c in prev["columns"]]
            logger.info(f"Inferred schema - {len(cols)} columns")

        final_table_name = table_name or os.path.splitext(file.filename)[0]
        logger.info(f"Importing to table: {final_table_name}")

        with connect() as conn:
            res = load_csv_to_sqlite(
                conn,
                content,
                final_table_name,
                cols,
                delimiter=delimiter,
                source_csv=file.filename,
            )

        logger.info(f"Import successful - {res.get('rows_loaded', 0)} rows loaded")
        return JSONResponse(res)

    except json.JSONDecodeError as e:
        error_msg = f"Invalid JSON in schema_json: {str(e)}"
        logger.error(error_msg)
        raise HTTPException(status_code=400, detail=error_msg)
    except ValueError as e:
        error_msg = f"Invalid CSV format or data: {str(e)}"
        logger.error(error_msg)
        raise HTTPException(status_code=400, detail=error_msg)
    except Exception as e:
        error_msg = f"Import failed: {str(e)}"
        logger.error(error_msg, exc_info=True)
        raise HTTPException(status_code=400, detail=error_msg)


@app.post("/query")
async def query(text: str, limit: int = 100):
    parsed = parse_query(text)
    tabla = parsed.get("tabla") or ""
    filtros = parsed.get("filtros_texto", []) or []
    aggregation = parsed.get("aggregation")
    group_by = parsed.get("group_by")
    if not tabla:
        raise HTTPException(status_code=400, detail="No se detectó /Tabla en la consulta.")

    with connect() as conn:
        schema = get_table_schema(conn, tabla)
        if not schema:
            raise HTTPException(status_code=400, detail=f"Tabla no encontrada: {tabla}")

    client = LLMClient()
    proposal = propose_sql(
        client, tabla, schema, filtros, limit=limit, aggregation=aggregation, group_by=group_by
    )
    sql = ensure_limit(proposal.get("sql", ""), default_limit=limit)
    params = proposal.get("params", [])

    # Validate and execute
    try:
        validate_select_sql(sql)
        with connect() as conn:
            result = execute_select(conn, sql, params)
        return JSONResponse({
            "sql_proposed": sql,
            "params": params,
            "columns": result["columns"],
            "rows": result["rows"],
        })
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host=os.getenv("HOST", "127.0.0.1"), port=int(os.getenv("PORT", 8000)), reload=False)
