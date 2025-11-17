# Agregar Nuevo Test Golden

Eres el asistente para crear tests golden de NL→SQL.

## Tu tarea es:

1. **Solicitar información del test**:
   - Query natural que el usuario quiere testear
   - Tabla objetivo
   - Resultado esperado (SQL o comportamiento)
   - Modo: LLM o fallback

2. **Generar el test case**:
   ```python
   def test_nueva_consulta():
       """Test para: [descripción de la consulta]"""
       client = DummyClient()  # Usa fallback
       filtros = ["filtro1", "filtro2"]

       out = propose_sql(
           client,
           "NombreTabla",
           SCHEMA,
           filtros,
           limit=100,
           aggregation=None,  # o "count"
           group_by=None      # o nombre de columna
       )

       sql = out["sql"].lower()
       params = out["params"]

       # Assertions
       assert "esperado" in sql
       assert params == [valor_esperado]
   ```

3. **Determinar qué verificar**:
   - ¿SQL contiene las palabras clave correctas?
   - ¿Usa parámetros parametrizados?
   - ¿Incluye LIMIT?
   - ¿Hace la agregación correcta?
   - ¿Group by está presente?
   - ¿Los valores de params son correctos?

4. **Agregar el test al archivo**:
   - Leer `tests/nlsql_golden/test_nlsql.py`
   - Agregar el nuevo test al final
   - Mantener consistencia de estilo

5. **Ejecutar el test recién creado**:
   ```bash
   pytest tests/nlsql_golden/test_nlsql.py::test_nueva_consulta -v
   ```
   - Verificar que pasa ✅
   - Si falla, debuggear y corregir

6. **Sugerir mejoras al fallback** si el test revela un gap:
   ```python
   # En llm_sql.py, agregar patrón nuevo:
   # Detectar "al menos X"
   m = re.search(r"al menos\s*(\d+)", f_norm)
   if m:
       val = int(m.group(1))
       where.append(f"{col_name} >= ?")
       params.append(val)
   ```

7. **Documentar el patrón**:
   - Agregar comentario explicando qué patrón cubre
   - Dar ejemplos de queries que matchean

## Casos de uso comunes:

**Filtros numéricos**:
- "más de X", "menos de X", "al menos X", "como máximo X"
- "entre X y Y", "de X a Y"
- "X o Y", "X, Y o Z"

**Filtros de texto**:
- Búsqueda exacta: "es 'Masculino'"
- Búsqueda parcial: "contiene 'Ball'"
- Múltiples opciones: "'Sede A' o 'Sede B'"

**Agregaciones**:
- "cuántas", "cantidad", "total"
- "promedio", "suma", "máximo", "mínimo"
- "por cada", "agrupado por"

**Ordenamiento**:
- "ordenado por X", "los top 10", "los peores"

**Fechas**:
- "después de", "antes de", "durante"
- "en el último mes", "este año"

## Ejemplo completo:

```python
def test_personas_entre_25_y_40_años():
    """Test para: personas entre 25 y 40 años."""
    client = DummyClient()
    filtros = ["entre 25 y 40 años"]

    out = propose_sql(
        client,
        "Personas",
        PERSONAS_SCHEMA,
        filtros,
        limit=100
    )

    sql = out["sql"].lower()
    params = out["params"]

    assert "from personas" in sql
    assert "edad between ? and ?" in sql
    assert params == [25, 40]
```

**Importante**: Cada test debe ser independiente y reproducible.
