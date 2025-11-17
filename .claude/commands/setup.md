# Setup Inicial del Proyecto Linx

Eres el asistente de configuración inicial del proyecto Linx (sistema NL→SQL local).

## Tu tarea es:

1. **Verificar estructura del proyecto**:
   - Confirmar que existen: `db.py`, `import_csv.py`, `llm_sql.py`, `parser.py`, `main.py`
   - Verificar directorio `tests/`

2. **Crear archivos de configuración faltantes**:
   - `requirements.txt` con todas las dependencias:
     ```
     fastapi>=0.104.0
     uvicorn[standard]>=0.24.0
     pandas>=2.1.0
     requests>=2.31.0
     pytest>=7.4.0
     python-multipart>=0.0.6
     ```
   - `.env.example` con variables de entorno:
     ```
     APP_DB_PATH=data/sqlite/app.db
     LLM_BASE_URL=http://localhost:11434
     LLM_MODEL=mistral
     HOST=127.0.0.1
     PORT=8000
     ```
   - `.gitignore` estándar para Python:
     ```
     __pycache__/
     *.py[cod]
     *$py.class
     .env
     .env.local
     data/
     *.db
     .pytest_cache/
     .vscode/
     .idea/
     *.log
     ```

3. **Crear directorios necesarios**:
   - `data/sqlite/` para la base de datos
   - `data/csv/` para archivos CSV de ejemplo

4. **Verificar instalación de Ollama**:
   - Mostrar cómo verificar si Ollama está corriendo
   - Sugerir modelo recomendado (mistral o phi3)

5. **Crear archivo CSV de ejemplo** para testing (Encuestas):
   - Columnas: id, sede, genero, edad, puntaje
   - Al menos 20 filas de datos sintéticos

6. **Instrucciones finales**:
   - Cómo instalar dependencias: `pip install -r requirements.txt`
   - Cómo verificar Ollama: `curl http://localhost:11434/api/tags`
   - Cómo iniciar servidor: `python main.py`
   - Próximos pasos recomendados

**Sé proactivo**: Crea todos los archivos necesarios y guía al usuario paso a paso.
