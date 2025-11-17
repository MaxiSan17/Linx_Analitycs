# 🤖 Agentes de Claude Code para Linx

Este directorio contiene comandos personalizados (slash commands) para facilitar el desarrollo y operación del proyecto **Linx** - Sistema local NL→SQL sobre SQLite.

## 📋 Índice de Comandos

### 🚀 Setup y Configuración

| Comando | Descripción | Cuándo usarlo |
|---------|-------------|---------------|
| `/setup` | Configuración inicial completa del proyecto | Primera vez que clonas el repo o quieres resetear el entorno |
| `/check-env` | Verificar que el entorno está correctamente configurado | Antes de empezar a trabajar, después de instalar dependencias |

### 🧪 Desarrollo y Testing

| Comando | Descripción | Cuándo usarlo |
|---------|-------------|---------------|
| `/test-nlsql` | Probar consultas NL→SQL interactivamente | Quieres validar cómo se traduce una consulta natural a SQL |
| `/test-golden` | Ejecutar suite de tests automatizados | Antes de hacer commit, después de cambios en llm_sql.py |
| `/add-test` | Agregar nuevo test case golden | Has probado una query y quieres agregarla como test |

### ⚙️ Operación

| Comando | Descripción | Cuándo usarlo |
|---------|-------------|---------------|
| `/start-server` | Levantar servidor FastAPI | Quieres usar los endpoints o probar la API |
| `/check-ollama` | Verificar conexión con Ollama y modelos disponibles | Problemas con LLM, o para verificar qué modelo usar |
| `/import-csv` | Asistente interactivo para importar CSV a SQLite | Tienes un nuevo CSV para agregar a la base de datos |
| `/db-stats` | Ver estadísticas completas de la base de datos | Quieres saber qué tablas hay, cuántas filas, schemas, etc. |
| `/check-schema` | Inspeccionar schema de una tabla específica | Necesitas ver columnas y tipos de una tabla en detalle |
| `/db-reset` | Limpiar o resetear base de datos | Quieres borrar tablas, limpiar datos o empezar de cero |
| `/api-examples` | Ver ejemplos de uso de la API (curl, Python) | Necesitas integrar la API en tu código |

### 🔍 Análisis y Optimización

| Comando | Descripción | Cuándo usarlo |
|---------|-------------|---------------|
| `/review-query` | Revisar y optimizar una query SQL | Una query es lenta o quieres asegurar que es óptima |
| `/analyze-fallback` | Analizar cuándo usar fallback vs LLM | Quieres entender la estrategia de generación de SQL |
| `/add-feature` | Asistente para agregar nueva funcionalidad | Vas a implementar un feature nuevo y necesitas guía arquitectural |

### 📚 Ayuda y Documentación

| Comando | Descripción | Cuándo usarlo |
|---------|-------------|---------------|
| `/help` | Mostrar todos los comandos disponibles | No recuerdas qué comandos hay o necesitas ayuda general |

## 🎯 Flujos de Trabajo Recomendados

### Primera vez usando el proyecto
```bash
/setup           # Configura todo el entorno
/check-env       # Verifica que todo está OK
/check-ollama    # (Opcional) Verifica LLM local
/start-server    # Levanta el servidor
```

### Importar datos y hacer consultas
```bash
/import-csv      # Importa tu CSV
/check-schema    # Verifica que se importó bien
/test-nlsql      # Prueba consultas naturales
```

### Desarrollo de features
```bash
/add-feature     # Planifica el feature
/test-golden     # Corre tests durante desarrollo
/review-query    # Optimiza queries generadas
/test-nlsql      # Valida casos de uso reales
```

### Debugging y análisis
```bash
/check-env       # Verifica entorno
/db-stats        # Analiza el estado de la DB
/check-schema    # Inspecciona schemas
/analyze-fallback # Entiende cómo se generan las queries
```

### Antes de hacer commit
```bash
/test-golden     # Asegura que todos los tests pasan
/check-env       # Verifica que el entorno es reproducible
```

## 💡 Características de los Agentes

Todos los comandos están diseñados para:

✅ **Ser interactivos**: Te hacen preguntas y se adaptan a tus respuestas
✅ **Ser educativos**: Explican qué están haciendo y por qué
✅ **Ser proactivos**: Detectan problemas y sugieren soluciones
✅ **Seguir buenas prácticas**: Validan, verifican y documentan
✅ **Mantener consistencia**: Respetan el estilo y arquitectura del proyecto

## 🔧 Personalización

Puedes editar cualquier comando en `.claude/commands/nombre.md` para adaptarlo a tus necesidades.

### Ejemplo: Agregar un nuevo patrón al parser

Si quieres que `/test-nlsql` reconozca un nuevo patrón:

1. Edita `.claude/commands/test-nlsql.md`
2. Agrega el patrón a la sección de ejemplos
3. El agente aprenderá a reconocerlo

## 📚 Más Información

- **Documentación del proyecto**: Ver `README.md` en la raíz
- **Arquitectura técnica**: Ver comentarios en cada módulo Python
- **Guías de contribución**: Ver `AGENTS.md` para estándares de código
- **Claude Code docs**: https://docs.claude.com/claude-code

## 🆘 Ayuda

Si tienes problemas con algún comando:

1. Ejecuta `/check-env` para verificar tu entorno
2. Lee la descripción del comando en su archivo `.md`
3. Pregunta directamente a Claude qué hace el comando

## 🎨 Filosofía de los Agentes

Los agentes están diseñados siguiendo estos principios:

**🧩 Modularidad**: Cada agente hace una cosa y la hace bien
**🔄 Componibilidad**: Los agentes se pueden combinar en workflows
**🎓 Pedagogía**: Enseñan mientras ejecutan
**🛡️ Seguridad**: Validan antes de ejecutar acciones destructivas
**⚡ Eficiencia**: Optimizan el flujo de trabajo del desarrollador

## 🚀 Próximos Comandos Planeados

- `/migrate-schema` - Migrar schema de tablas existentes
- `/benchmark-query` - Benchmark de performance de queries
- `/explain-llm` - Explicar cómo el LLM generó un SQL específico
- `/export-results` - Exportar resultados a diferentes formatos
- `/create-index` - Asistente para crear índices óptimos
- `/visualize-data` - Generar visualizaciones de datos
- `/fine-tune-llm` - Asistente para fine-tuning del modelo

## 🤝 Contribuir Nuevos Comandos

Para agregar un nuevo comando:

1. Crea `.claude/commands/mi-comando.md`
2. Sigue la estructura de los comandos existentes
3. Define claramente:
   - **Tu tarea es**: Qué debe hacer el agente
   - **Pasos**: Secuencia de acciones
   - **Contexto**: Información del proyecto relevante
   - **Output esperado**: Formato de respuesta

Ejemplo de estructura:
```markdown
# Título del Comando

Eres el [rol del agente].

## Tu tarea es:

1. **Paso 1**: Descripción...
2. **Paso 2**: Descripción...

**Importante**: Consideraciones especiales.
```

---

**¿Dudas?** Simplemente pregunta: *"¿Qué hace el comando /nombre?"*
