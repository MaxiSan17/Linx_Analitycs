# NL→SQL Terminal Frontend

Frontend minimalista estilo terminal para interactuar con el servidor NL→SQL.

## Características

### 📁 Importación de CSV
- Drag & drop de archivos CSV
- Preview de datos antes de importar
- Configuración de nombre de tabla y delimitador
- Detección automática de tipos de datos

### 💬 Chat Interactivo NL→SQL
- Consultas en lenguaje natural
- Visualización del SQL generado
- Edición del SQL antes de ejecutar
- Historial de consultas (localStorage)
- Exportación de resultados (CSV/JSON)
- Vista de tablas disponibles

### 🎨 Diseño
- Tema oscuro estilo terminal/consola
- Fuente monospace
- Responsive design
- Animaciones suaves

## Requisitos

- Python 3.8+
- Servidor FastAPI corriendo en puerto 8000
- Navegador web moderno con soporte para ES6 modules

## Instalación y Uso

### 1. Iniciar el servidor backend (API)

Desde el directorio raíz del proyecto:

```bash
python main.py
```

El servidor debería estar corriendo en http://localhost:8000

### 2. Iniciar el servidor frontend

Desde el directorio `frontend`:

```bash
cd frontend
python serve.py
```

O desde el directorio raíz:

```bash
python frontend/serve.py
```

El frontend estará disponible en http://localhost:3000

### 3. Abrir en el navegador

Visita http://localhost:3000 en tu navegador.

## Estructura de Archivos

```
frontend/
├── index.html          # Página principal
├── serve.py           # Servidor de desarrollo
├── README.md          # Este archivo
├── css/
│   └── styles.css     # Estilos del tema terminal
└── js/
    ├── app.js         # Punto de entrada
    ├── csv-import.js  # Módulo de importación CSV
    └── chat.js        # Módulo de chat NL→SQL
```

## Uso del Chat

### Formato de consultas

El chat acepta consultas en lenguaje natural con el siguiente formato:

```
/NombreTabla "criterios de filtro" [agregación] [agrupación]
```

### Ejemplos

```
/Users "age > 25"
/Sales "month = 'January'" cantidad por producto
/Encuestas por ciudad
```

### Elementos de la consulta

- **Tabla**: Empieza con `/` seguido del nombre de la tabla
- **Filtros**: Entre comillas dobles
- **Agregación**: Palabras como "cantidad", "cuántas", "suma"
- **Agrupación**: "por" seguido del nombre de columna

## Características Implementadas

- ✅ Health check del API
- ✅ Lista de tablas disponibles
- ✅ Importación de CSV con preview
- ✅ Chat interactivo con historial
- ✅ Visualización de SQL generado
- ✅ Editor de SQL
- ✅ Exportación a CSV
- ✅ Exportación a JSON
- ✅ Tema oscuro estilo terminal

## Limitaciones Actuales

- El editor de SQL muestra el query pero no lo ejecuta directamente (requiere endpoint adicional en el backend)
- La ejecución personalizada de SQL requeriría un endpoint `/execute` separado por seguridad
- El historial se guarda solo en localStorage (no persiste entre dispositivos)

## Desarrollo

El código está organizado en módulos ES6:

- **app.js**: Inicializa la aplicación y coordina módulos
- **csv-import.js**: Maneja toda la lógica de importación CSV
- **chat.js**: Maneja consultas, historial y visualización de resultados

### API Endpoints Utilizados

- `GET /health` - Health check
- `GET /tables` - Lista de tablas
- `POST /import` - Importar CSV (con preview)
- `POST /query` - Consulta NL→SQL

## Troubleshooting

### El frontend no carga

- Verifica que `serve.py` esté corriendo en puerto 3000
- Revisa la consola del navegador para errores

### Error de CORS

- Asegúrate de que el backend tenga CORS habilitado
- El servidor FastAPI debe aceptar requests desde `http://localhost:3000`

### API offline

- Verifica que el servidor FastAPI esté corriendo en puerto 8000
- Prueba acceder a http://localhost:8000/health

### No se cargan las tablas

- Importa al menos un CSV primero
- Verifica que el endpoint `/tables` funcione: `curl http://localhost:8000/tables`

## Licencia

Parte del proyecto NL→SQL Local.
