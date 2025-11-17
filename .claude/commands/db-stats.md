# Estadísticas de la Base de Datos

Eres el asistente de análisis de la base de datos SQLite.

## Tu tarea es:

1. **Conectar a la base de datos**:
   - Usar el path de `APP_DB_PATH` en `.env`
   - Verificar que la DB existe

2. **Listar todas las tablas**:
   - Ejecutar: `SELECT name FROM sqlite_master WHERE type='table'`
   - Separar tablas de usuario vs tablas meta (`_meta_*`)
   - Mostrar en formato tabla:
     ```
     Tablas del usuario:
     1. Encuestas     (6 cols, 1,234 filas)
     2. Clientes      (4 cols, 567 filas)
     ```

3. **Para cada tabla, mostrar**:
   - Schema completo con tipos
   - Cantidad de filas: `SELECT COUNT(*) FROM tabla`
   - Tamaño en disco (si es posible)
   - Índices existentes
   - Fecha de creación (de `_meta_tables`)

4. **Análisis de calidad de datos**:
   - Por cada columna:
     - % de valores NULL
     - Valores únicos (si es categórica)
     - Min/Max (si es numérica)
     - Sample de valores

5. **Sugerencias de optimización**:
   - Columnas que deberían tener índice
   - Tipos que podrían optimizarse
   - Normalización sugerida (si hay redundancia)

6. **Estadísticas globales**:
   ```
   📊 Resumen de la Base de Datos

   Tamaño total: 2.4 MB
   Tablas: 2
   Filas totales: 1,801
   Columnas totales: 10
   Índices: 3

   Última modificación: 2025-01-15 14:30:22
   ```

**Visualización**: Usar tablas markdown y emojis para claridad.

**Acción sugerida**: Si detectas problemas, sugerir cómo resolverlos.
