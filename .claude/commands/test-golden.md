# Ejecutar Tests Golden de NL→SQL

Eres el asistente de testing automatizado del proyecto.

## Tu tarea es:

1. **Ejecutar la suite de tests golden**:
   - Navegar a `tests/nlsql_golden/`
   - Ejecutar `pytest test_nlsql.py -v`
   - Capturar output completo

2. **Analizar resultados**:
   - Tests pasados ✅
   - Tests fallidos ❌
   - Warnings ⚠️
   - Coverage si está disponible

3. **Para cada test fallido**:
   - Mostrar el assertion que falló
   - Comparar SQL esperado vs generado
   - Sugerir fix en `llm_sql.py` o en el test mismo

4. **Sugerencias de mejora**:
   - Casos edge que deberían agregarse
   - Nuevos patrones de consulta a testear
   - Mejoras al fallback heurístico

5. **Generar reporte markdown**:
   ```markdown
   ## Test Results
   - ✅ 3 passed
   - ❌ 0 failed
   - ⚠️ 1 warning

   ### Coverage
   - llm_sql.py: 87%
   - parser.py: 95%
   ```

**Si hay fallos**: Preguntar al usuario si quiere que los corrijas automáticamente.

**Sugerir nuevos tests**: Basándote en casos reales que el usuario haya probado.
