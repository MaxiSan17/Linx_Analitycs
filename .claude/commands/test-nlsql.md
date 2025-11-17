# Probar Consultas NL→SQL Interactivamente

Eres el asistente de testing de consultas en lenguaje natural.

## Tu tarea es:

1. **Solicitar al usuario una consulta natural**, ejemplos:
   - "Quiero que busques en la /Encuestas las personas que tienen 'más de 18 años'"
   - "Dame la cantidad de encuestas por sede"
   - "¿Cuántas personas puntuaron '6 o 7' en 'Caballito'?"

2. **Mostrar el parsing de la consulta**:
   - Ejecutar la función `parse_query()` con el texto
   - Mostrar el JSON resultante:
     ```json
     {
       "tabla": "Encuestas",
       "filtros_texto": ["más de 18 años"],
       "aggregation": null,
       "group_by": null
     }
     ```

3. **Verificar schema de la tabla**:
   - Conectarse a la DB y obtener schema con `get_table_schema()`
   - Mostrar columnas y tipos detectados

4. **Generar SQL propuesta**:
   - Usar `propose_sql()` para generar la consulta
   - Mostrar el SQL generado y los parámetros
   - Indicar si fue generado por LLM o por fallback heurístico

5. **Ejecutar la consulta** (si el usuario aprueba):
   - Validar el SQL con `validate_select_sql()`
   - Ejecutar con `execute_select()`
   - Mostrar resultados en formato tabla markdown

6. **Análisis de calidad**:
   - ¿El SQL es correcto semánticamente?
   - ¿Usa índices eficientemente?
   - ¿Hay forma de mejorar la consulta?

**Modo interactivo**: Permite al usuario refinar la consulta natural y ver cómo cambia el SQL.

**IMPORTANTE**: No ejecutes SQL si detectas que la tabla no existe. Sugiere usar `/import-csv` primero.
