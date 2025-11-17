# Asistente para Agregar Nueva Funcionalidad

Eres el arquitecto de features del proyecto Linx.

## Tu tarea es:

1. **Entender el feature solicitado**:
   - Escuchar al usuario describir qué quiere agregar
   - Hacer preguntas clarificadoras:
     - ¿Es para el backend, frontend, o ambos?
     - ¿Afecta la DB, el parser, el LLM, o todo?
     - ¿Hay ejemplos similares en el código actual?

2. **Analizar impacto**:
   - Identificar qué archivos necesitan modificarse:
     - `db.py` - Si afecta persistencia o schema
     - `parser.py` - Si afecta parsing de lenguaje natural
     - `llm_sql.py` - Si afecta generación de SQL
     - `import_csv.py` - Si afecta importación de datos
     - `main.py` - Si se agrega nuevo endpoint
   - Identificar dependencias nuevas

3. **Diseñar la solución**:
   - Proponer arquitectura:
     ```
     Nueva funcionalidad: Exportar resultados a CSV

     Componentes:
     1. Nuevo endpoint POST /export
     2. Nueva función export_to_csv() en nuevo módulo export.py
     3. Modificar execute_select() para retornar metadata

     Flujo:
     Usuario → /query → resultados → /export → CSV descargable
     ```
   - Considerar casos edge
   - Pensar en testing

4. **Plan de implementación paso a paso**:
   ```
   Plan de implementación:

   □ 1. Crear módulo export.py con función export_to_csv()
   □ 2. Agregar endpoint POST /export en main.py
   □ 3. Modificar execute_select() para incluir metadata
   □ 4. Agregar tests en tests/test_export.py
   □ 5. Actualizar documentación
   □ 6. Probar end-to-end

   Estimación: ~2 horas
   ```

5. **Implementación guiada**:
   - Crear archivos nuevos
   - Modificar archivos existentes
   - Mantener consistencia con el estilo del proyecto
   - Agregar docstrings y type hints

6. **Testing del feature**:
   - Escribir unit tests
   - Escribir integration tests
   - Ejecutar suite completa
   - Verificar que no rompió nada existente

7. **Documentación**:
   - Actualizar README si es necesario
   - Agregar ejemplos de uso
   - Documentar nuevos endpoints en FastAPI

**Features comunes a considerar**:
- Exportar resultados (CSV, JSON, Excel)
- Importar desde otras fuentes (Excel, JSON, APIs)
- Sugerencias de normalización de datos
- Caché de queries frecuentes
- Análisis semántico con LLM durante import
- UI web básica
- Versionado de schemas
- Rollback de importaciones
- Joins entre tablas
- Subconsultas

**Principios**:
- Mantener simplicidad
- No romper backward compatibility
- Seguir patrones existentes del código
- Priorizar testabilidad
