# Ejemplos de Uso de la API

Eres el generador de ejemplos de uso de la API de Linx.

## Tu tarea es:

1. **Verificar que el servidor está corriendo**:
   - Hacer request a `/health`
   - Si no está corriendo, sugerir `/start-server`

2. **Generar ejemplos para cada endpoint**:

### Endpoint: GET /health

**Descripción**: Health check del servidor

**cURL**:
```bash
curl http://localhost:8000/health
```

**Python (requests)**:
```python
import requests

response = requests.get("http://localhost:8000/health")
print(response.json())  # {"status": "ok"}
```

**Response**:
```json
{
  "status": "ok"
}
```

---

### Endpoint: POST /import (Preview)

**Descripción**: Preview de CSV antes de importar

**cURL**:
```bash
curl -X POST "http://localhost:8000/import?apply=false" \
  -F "file=@data/csv/encuestas.csv"
```

**Python**:
```python
import requests

with open("data/csv/encuestas.csv", "rb") as f:
    files = {"file": f}
    params = {"apply": False}
    response = requests.post(
        "http://localhost:8000/import",
        files=files,
        params=params
    )
    preview = response.json()
    print(f"Tabla sugerida: {preview['table_suggestion']}")
    print(f"Columnas: {len(preview['columns'])}")
    for col in preview['columns']:
        print(f"  - {col['name']}: {col['detected_type']}")
```

**Response**:
```json
{
  "table_suggestion": "encuestas",
  "delimiter": ",",
  "columns": [
    {"name": "id", "detected_type": "INTEGER"},
    {"name": "sede", "detected_type": "TEXT"},
    {"name": "genero", "detected_type": "TEXT"},
    {"name": "edad", "detected_type": "INTEGER"},
    {"name": "puntaje", "detected_type": "INTEGER"}
  ],
  "preview_rows": [...]
}
```

---

### Endpoint: POST /import (Apply)

**Descripción**: Importar CSV a SQLite

**cURL**:
```bash
curl -X POST "http://localhost:8000/import?apply=true&table_name=Encuestas" \
  -F "file=@data/csv/encuestas.csv"
```

**Python**:
```python
import requests
import json

# Opción 1: Dejar que detecte automáticamente
with open("data/csv/encuestas.csv", "rb") as f:
    files = {"file": f}
    params = {"apply": True, "table_name": "Encuestas"}
    response = requests.post(
        "http://localhost:8000/import",
        files=files,
        params=params
    )
    result = response.json()
    print(f"✅ Importado: {result['rows_loaded']} filas")

# Opción 2: Especificar schema manualmente
schema = [
    {"name": "id", "type": "INTEGER"},
    {"name": "sede", "type": "TEXT"},
    {"name": "edad", "type": "INTEGER"},
    {"name": "puntaje", "type": "INTEGER"}
]

with open("data/csv/encuestas.csv", "rb") as f:
    files = {"file": f}
    params = {
        "apply": True,
        "table_name": "Encuestas",
        "schema_json": json.dumps(schema)
    }
    response = requests.post(
        "http://localhost:8000/import",
        files=files,
        params=params
    )
```

**Response**:
```json
{
  "table_name": "Encuestas",
  "rows_loaded": 1234
}
```

---

### Endpoint: POST /query

**Descripción**: Consulta en lenguaje natural

**cURL**:
```bash
# Ejemplo 1: Filtro simple
curl -X POST "http://localhost:8000/query?text=Quiero%20que%20busques%20en%20la%20/Encuestas%20las%20personas%20%22más%20de%2018%20años%22&limit=100"

# Ejemplo 2: Con agregación
curl -X POST "http://localhost:8000/query?text=¿Cuántas%20personas%20hay%20por%20sede%20en%20/Encuestas?&limit=100"
```

**Python**:
```python
import requests

# Ejemplo 1: Filtro simple
query = 'Quiero que busques en la /Encuestas las personas "más de 18 años"'
params = {"text": query, "limit": 100}
response = requests.post("http://localhost:8000/query", params=params)
result = response.json()

print(f"SQL generado: {result['sql_proposed']}")
print(f"Parámetros: {result['params']}")
print(f"Columnas: {result['columns']}")
print(f"Filas: {len(result['rows'])}")

for row in result['rows'][:5]:  # Primeras 5 filas
    print(row)

# Ejemplo 2: Agregación con group by
query = '¿Cuántas personas hay por sede en /Encuestas?'
params = {"text": query, "limit": 100}
response = requests.post("http://localhost:8000/query", params=params)
result = response.json()

for row in result['rows']:
    print(f"{row['sede']}: {row['total']} personas")

# Ejemplo 3: Filtros múltiples
query = '''
Quiero que busques en la /Encuestas
las personas que tienen "más de 18 años",
son "hombres"
y puntuaron "6 y 7"
en la sede "Caballito"
'''
params = {"text": query, "limit": 100}
response = requests.post("http://localhost:8000/query", params=params)
result = response.json()
print(f"Encontradas: {len(result['rows'])} personas")
```

**Response**:
```json
{
  "sql_proposed": "SELECT * FROM Encuestas WHERE edad > ? LIMIT 100",
  "params": [18],
  "columns": ["id", "sede", "genero", "edad", "puntaje"],
  "rows": [
    {"id": 1, "sede": "Caballito", "genero": "M", "edad": 25, "puntaje": 7},
    {"id": 2, "sede": "Palermo", "genero": "F", "edad": 30, "puntaje": 8},
    ...
  ]
}
```

---

3. **Ejemplos avanzados**:

### Cliente Python completo:
```python
import requests
from typing import List, Dict, Any

class LinxClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url

    def health(self) -> bool:
        """Verificar que el servidor está corriendo."""
        try:
            r = requests.get(f"{self.base_url}/health", timeout=2)
            return r.json().get("status") == "ok"
        except:
            return False

    def preview_csv(self, file_path: str) -> Dict[str, Any]:
        """Obtener preview de un CSV."""
        with open(file_path, "rb") as f:
            files = {"file": f}
            params = {"apply": False}
            r = requests.post(f"{self.base_url}/import", files=files, params=params)
            r.raise_for_status()
            return r.json()

    def import_csv(self, file_path: str, table_name: str = None) -> Dict[str, Any]:
        """Importar CSV a SQLite."""
        with open(file_path, "rb") as f:
            files = {"file": f}
            params = {"apply": True}
            if table_name:
                params["table_name"] = table_name
            r = requests.post(f"{self.base_url}/import", files=files, params=params)
            r.raise_for_status()
            return r.json()

    def query(self, text: str, limit: int = 100) -> Dict[str, Any]:
        """Ejecutar consulta en lenguaje natural."""
        params = {"text": text, "limit": limit}
        r = requests.post(f"{self.base_url}/query", params=params)
        r.raise_for_status()
        return r.json()

# Uso:
client = LinxClient()

if client.health():
    print("✅ Servidor OK")

    # Importar
    result = client.import_csv("data/csv/encuestas.csv", "Encuestas")
    print(f"Importadas {result['rows_loaded']} filas")

    # Consultar
    result = client.query('Dame las personas "mayores de 18" de /Encuestas')
    print(f"SQL: {result['sql_proposed']}")
    print(f"Resultados: {len(result['rows'])} filas")
else:
    print("❌ Servidor no disponible")
```

---

4. **Casos de uso comunes**:

### Workflow completo:
```python
# 1. Verificar servidor
if not client.health():
    print("Inicia el servidor con: python main.py")
    exit()

# 2. Preview del CSV
preview = client.preview_csv("mis_datos.csv")
print(f"Se detectaron {len(preview['columns'])} columnas")

# 3. Importar
result = client.import_csv("mis_datos.csv", "MiTabla")
print(f"✅ {result['rows_loaded']} filas importadas")

# 4. Hacer consultas
queries = [
    "¿Cuántas filas hay en /MiTabla?",
    "Dame los registros 'más recientes' de /MiTabla",
    "¿Cuál es el promedio por categoría en /MiTabla?"
]

for q in queries:
    result = client.query(q)
    print(f"\n{q}")
    print(f"SQL: {result['sql_proposed']}")
    print(f"Resultados: {len(result['rows'])}")
```

---

5. **Generar documentación Swagger**:
   - Recordar que FastAPI genera docs automáticas
   - Mostrar cómo acceder:
     ```
     📚 Documentación interactiva:
     - Swagger UI: http://localhost:8000/docs
     - ReDoc: http://localhost:8000/redoc
     ```

6. **Troubleshooting común**:
   ```
   Error 400: No se detectó /Tabla
   → Asegúrate de incluir /NombreTabla en la consulta

   Error 400: Tabla no encontrada
   → Verifica con /db-stats qué tablas existen

   Error 500: Internal server error
   → Revisa logs del servidor, probablemente problema con Ollama o DB
   ```

**Objetivo**: Que el usuario pueda consumir la API fácilmente desde cualquier lenguaje.
