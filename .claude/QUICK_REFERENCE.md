# 📖 Referencia Rápida de Comandos Linx

## Setup Inicial (Primera vez)
```bash
/setup              # Configura todo: dependencias, .env, archivos ejemplo
/check-env          # Verifica que todo está instalado correctamente
/check-ollama       # (Opcional) Verifica LLM local
```

## Operación Diaria

### Levantar el servidor
```bash
/start-server       # Inicia FastAPI en http://localhost:8000
```

### Trabajar con datos
```bash
/import-csv         # Importar CSV → SQLite (asistente interactivo)
/db-stats           # Ver qué tablas hay y cuántos datos
/check-schema       # Ver columnas y tipos de una tabla
/db-reset           # Limpiar/borrar tablas (con confirmación)
```

### Probar consultas
```bash
/test-nlsql         # Probar "consulta natural" → SQL
/api-examples       # Ver ejemplos de curl y Python
```

## Desarrollo

### Testing
```bash
/test-golden        # Ejecutar todos los tests
/add-test           # Agregar nuevo test golden
```

### Optimización
```bash
/review-query       # Analizar y optimizar una query
/analyze-fallback   # Entender LLM vs fallback heurístico
```

### Agregar features
```bash
/add-feature        # Asistente arquitectural para nuevas funcionalidades
```

## Ayuda
```bash
/help               # Lista completa de comandos
```

---

## Ejemplos de Consultas Naturales

### Filtros simples
```
Quiero que busques en la /Encuestas las personas "más de 18 años"
```

### Filtros múltiples
```
Busca en /Encuestas las personas "mayores de 25", "hombres" y de "Caballito"
```

### Agregaciones
```
¿Cuántas personas hay en /Encuestas?
¿Cuántas personas puntuaron "6 o 7"?
```

### Group by
```
Dame la cantidad de encuestas por sede en /Encuestas
¿Cuántos hombres y mujeres hay por sede?
```

---

## Flujos Comunes

### Importar datos nuevos
```
1. /import-csv          → Sube CSV
2. /check-schema        → Verifica estructura
3. /test-nlsql          → Prueba consultas
```

### Antes de hacer commit
```
1. /test-golden         → Asegura que tests pasan
2. /check-env           → Verifica reproducibilidad
```

### Debugging de queries
```
1. /test-nlsql          → Prueba la consulta
2. /review-query        → Optimiza si es lenta
3. /add-test            → Agrega como test si funciona bien
```

---

## Atajos de Teclado (Claude Code)

- `Ctrl+L` - Limpiar conversación
- `Ctrl+K` - Nueva conversación
- `/` - Autocompletar comandos disponibles

---

## Variables de Entorno (.env)

```bash
APP_DB_PATH=data/sqlite/app.db
LLM_BASE_URL=http://localhost:11434
LLM_MODEL=mistral
HOST=127.0.0.1
PORT=8000
```

---

## Endpoints API

```bash
GET  /health                    # Health check
POST /import?apply=false        # Preview CSV
POST /import?apply=true         # Importar CSV
POST /query?text=...&limit=100  # Consulta NL→SQL
```

---

## Troubleshooting Rápido

**Problema**: Servidor no levanta
- Solución: `/check-env` → verificar dependencias

**Problema**: "Tabla no encontrada"
- Solución: `/db-stats` → ver qué tablas existen

**Problema**: Query genera SQL incorrecto
- Solución: `/review-query` → analizar y mejorar

**Problema**: Ollama no responde
- Solución: `/check-ollama` → verificar status (el sistema funciona sin Ollama)

**Problema**: Tests fallan
- Solución: `/test-golden` → ver qué falló específicamente

---

**💡 Tip**: Usa `/help` en cualquier momento para recordar qué comandos tienes disponibles.
