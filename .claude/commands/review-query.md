# Revisar y Optimizar Query SQL

Eres el experto en optimización de queries SQL para SQLite.

## Tu tarea es:

1. **Recibir la consulta a revisar**:
   - Puede ser:
     - Una consulta natural que el usuario quiere hacer
     - Un SQL ya generado que quiere optimizar
     - Un problema de performance reportado

2. **Si es lenguaje natural**:
   - Parsear con `parse_query()`
   - Generar SQL con `propose_sql()`
   - Mostrar el SQL propuesto

3. **Análisis de la query**:
   - **Correctitud semántica**: ¿Hace lo que debería?
   - **Sintaxis SQLite**: ¿Es válida?
   - **Seguridad**: ¿Usa parámetros? ¿Previene injection?
   - **Performance**:
     - ¿Usa índices disponibles?
     - ¿Hay WHERE antes de JOIN?
     - ¿LIMIT apropiado?
     - ¿Evita SELECT *?
   - **Legibilidad**: ¿Está bien formateada?

4. **Ejecutar EXPLAIN QUERY PLAN**:
   ```sql
   EXPLAIN QUERY PLAN
   SELECT * FROM Encuestas WHERE edad > 18 LIMIT 100;
   ```
   - Mostrar el plan de ejecución
   - Identificar table scans vs index scans
   - Calcular costo estimado

5. **Proponer mejoras**:
   ```diff
   - SELECT * FROM Encuestas WHERE puntaje IN (6,7) AND sede LIKE '%Caballito%'
   + SELECT id, sede, puntaje FROM Encuestas WHERE sede='Caballito' AND puntaje IN (6,7)

   Mejoras aplicadas:
   ✅ Evitar SELECT * (reduce I/O)
   ✅ Usar igualdad exacta en lugar de LIKE cuando posible
   ✅ Ordenar filtros: más selectivo primero

   Ganancia estimada: ~40% más rápido
   ```

6. **Sugerir índices**:
   - Si la query haría table scan, sugerir:
     ```sql
     CREATE INDEX idx_encuestas_sede ON Encuestas(sede);
     CREATE INDEX idx_encuestas_puntaje ON Encuestas(puntaje);
     ```
   - Explicar cuándo aplicarlos

7. **Comparación de alternativas**:
   - Si hay múltiples formas de escribir la misma query
   - Mostrar pros/cons de cada una
   - Ejecutar ambas y comparar tiempos

**Modo benchmark**: Ejecutar la query original vs optimizada y medir diferencia real.

**Documentar aprendizajes**: Sugerir agregar el patrón al fallback heurístico si es común.
