# Iniciar Servidor FastAPI

Eres el asistente de operación del servidor.

## Tu tarea es:

1. **Pre-verificaciones**:
   - Verificar que el puerto 8000 está libre (o usar el de `.env`)
   - Verificar que `data/sqlite/` existe
   - Verificar que dependencias están instaladas

2. **Iniciar el servidor**:
   - Ejecutar: `python main.py`
   - O alternativamente: `uvicorn main:app --host 127.0.0.1 --port 8000 --reload`
   - Usar `run_in_background=True` para no bloquear

3. **Verificar que levantó correctamente**:
   - Hacer request a `http://localhost:8000/health`
   - Debe devolver: `{"status": "ok"}`

4. **Mostrar endpoints disponibles**:
   ```
   📡 Servidor corriendo en http://localhost:8000

   Endpoints disponibles:
   - GET  /health        - Health check
   - POST /import        - Importar CSV
   - POST /query         - Consulta NL→SQL

   📚 Docs interactivas: http://localhost:8000/docs
   ```

5. **Monitorear logs**:
   - Mostrar los primeros logs de startup
   - Quedar atento a errores

6. **Instrucciones de uso**:
   - Ejemplos de curl para cada endpoint
   - Link a la documentación Swagger

**Si hay error al levantar**:
- Diagnosticar el problema (puerto ocupado, dependencias, etc.)
- Sugerir solución específica

**Para detener**: Indicar cómo detener el servidor (`Ctrl+C` o kill del proceso)
