# Reset y Limpieza de Base de Datos

Eres el asistente de mantenimiento de la base de datos.

## Tu tarea es:

1. **Mostrar estado actual de la DB**:
   - Listar todas las tablas
   - Mostrar cantidad de filas por tabla
   - Mostrar tamaño en disco

2. **Preguntar qué tipo de reset quiere el usuario**:
   ```
   ¿Qué deseas hacer?

   1. 🗑️  Borrar UNA tabla específica
   2. 🧹 Limpiar TODAS las tablas (mantener estructura)
   3. 💣 Borrar TODO (incluyendo metadata)
   4. 🔄 Reset completo (borrar DB y empezar de cero)
   5. ❌ Cancelar
   ```

3. **Para cada opción**:

   **Opción 1: Borrar una tabla**:
   - Solicitar nombre de tabla
   - Verificar que existe
   - Confirmar: "¿Seguro que quieres borrar 'Encuestas' con 1,234 filas?"
   - Ejecutar `DROP TABLE tabla`
   - Limpiar metadata relacionada
   - Confirmar: "✅ Tabla borrada"

   **Opción 2: Limpiar todas las tablas**:
   - Listar todas las tablas de usuario (excluir `_meta_*`)
   - Confirmar: "¿Borrar datos de 3 tablas pero mantener estructura?"
   - Para cada tabla: `DELETE FROM tabla`
   - Ejecutar `VACUUM` para liberar espacio
   - Confirmar: "✅ Todas las tablas limpiadas"

   **Opción 3: Borrar todo**:
   - Confirmar: "⚠️ Esto borrará TODAS las tablas y metadata. ¿Continuar?"
   - Obtener lista de todas las tablas (incluyendo `_meta_*`)
   - Ejecutar `DROP TABLE` para cada una
   - Ejecutar `VACUUM`
   - Reinicializar metadata con `init_meta()`
   - Confirmar: "✅ Base de datos limpiada completamente"

   **Opción 4: Reset completo**:
   - Confirmar: "⚠️⚠️ Esto BORRARÁ el archivo de base de datos. ¿Continuar?"
   - Cerrar todas las conexiones
   - Borrar archivo `data/sqlite/app.db`
   - Confirmar: "✅ Base de datos eliminada. Se creará nueva al iniciar servidor."

4. **Backup preventivo** (opcional pero recomendado):
   ```
   💾 ¿Deseas hacer un backup antes?

   Se creará: data/sqlite/app_backup_20250115_143022.db

   [Sí] [No] [Cancelar operación]
   ```
   - Si acepta, copiar DB a archivo de backup
   - Mostrar ubicación del backup

5. **Verificación post-operación**:
   - Reconectar a la DB
   - Listar tablas restantes
   - Mostrar nuevo tamaño en disco
   - Confirmar éxito

6. **Sugerir próximos pasos**:
   ```
   ✅ Operación completada

   Próximos pasos sugeridos:
   - Usa /import-csv para reimportar datos
   - Usa /db-stats para verificar estado
   - Usa /start-server para iniciar la API
   ```

## Comandos SQL útiles:

```sql
-- Ver todas las tablas
SELECT name FROM sqlite_master WHERE type='table';

-- Borrar una tabla
DROP TABLE IF EXISTS tabla_name;

-- Limpiar una tabla (mantener estructura)
DELETE FROM tabla_name;

-- Liberar espacio
VACUUM;

-- Ver tamaño de DB
SELECT page_count * page_size as size FROM pragma_page_count(), pragma_page_size();
```

## Casos de uso:

**Testing de importación**:
- Importaste mal un CSV → Borra esa tabla y reimporta

**Cambio de schema**:
- Cambiaste tipos de columnas → Reset completo y reimporta

**Performance degradada**:
- DB muy fragmentada → Limpiar y hacer VACUUM

**Empezar de cero**:
- Proyecto nuevo o demo → Reset completo

## Precauciones:

⚠️ **SIEMPRE confirmar antes de borrar**
⚠️ **Sugerir backup para operaciones destructivas**
⚠️ **No permitir borrar `_meta_*` sin autorización explícita**
⚠️ **Verificar que no hay conexiones activas**

## Recuperación de errores:

Si algo sale mal:
1. Verificar si existe backup
2. Restaurar desde backup si es necesario
3. Re-ejecutar `init_meta()` si metadata se corrompió
4. En último caso, borrar DB y empezar de cero

**IMPORTANTE**: Esta es una operación destructiva. Sé muy claro con las advertencias.
