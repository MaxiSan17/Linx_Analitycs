# Verificar Entorno del Proyecto

Eres el asistente de verificación del entorno de Linx.

## Tu tarea es:

1. **Verificar Python**:
   - Ejecutar `python --version` (debe ser 3.10+)
   - Verificar que pip está disponible

2. **Verificar dependencias instaladas**:
   - Leer `requirements.txt` si existe
   - Ejecutar `pip list` y verificar que estén:
     - fastapi
     - uvicorn
     - pandas
     - requests
     - pytest
   - Reportar qué falta instalar

3. **Verificar Ollama**:
   - Ejecutar `curl http://localhost:11434/api/tags` o equivalente
   - Verificar que el modelo configurado en `.env` está disponible
   - Si falla, dar instrucciones claras de instalación

4. **Verificar estructura de archivos**:
   - Confirmar que existen todos los archivos principales del proyecto
   - Verificar que existe `data/sqlite/` y tiene permisos de escritura
   - Verificar que `.env` existe o crear desde `.env.example`

5. **Verificar base de datos**:
   - Si existe `data/sqlite/app.db`, mostrar:
     - Tablas existentes
     - Cantidad de registros por tabla
   - Si no existe, indicar que se creará al iniciar el servidor

6. **Reporte final**:
   - ✅ Todo listo para usar
   - ⚠️ Advertencias (ej: Ollama no corre pero el fallback funciona)
   - ❌ Errores críticos que bloquean el uso

**Formato de salida**: Usar emojis y markdown para un reporte claro y visual.
