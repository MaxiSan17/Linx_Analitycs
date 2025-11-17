# Frontend Setup - Guía Rápida

## 🚀 Inicio Rápido

### Paso 1: Iniciar el Backend (API)

```bash
python main.py
```

Deberías ver:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Paso 2: Iniciar el Frontend

Abre una **nueva terminal** y ejecuta:

```bash
cd frontend
python serve.py
```

O desde el directorio raíz:

```bash
python frontend/serve.py
```

Deberías ver:
```
✓ Frontend server started
Local:            http://localhost:3000
```

### Paso 3: Abrir en el Navegador

Visita: **http://localhost:3000**

## 📋 Resumen

| Servicio | URL | Puerto | Comando |
|----------|-----|--------|---------|
| Backend (API) | http://localhost:8000 | 8000 | `python main.py` |
| Frontend | http://localhost:3000 | 3000 | `python frontend/serve.py` |

## ✨ Características del Frontend

### 1. Importar CSV
- Arrastra un archivo CSV o haz clic para seleccionar
- Vista previa de los datos
- Configura el nombre de tabla y delimitador
- Clic en "Import to SQLite"

### 2. Consultas Interactivas
- Usa el formato: `/NombreTabla "filtros"`
- Ejemplo: `/Users "age > 25"`
- Ve el SQL generado
- Edita el SQL antes de ejecutar
- Exporta resultados a CSV o JSON

### 3. Historial
- Todas las consultas se guardan automáticamente
- Botón "Clear History" para limpiar

## 🛠️ Troubleshooting

### "API: offline"
- Verifica que el backend esté corriendo en puerto 8000
- Ejecuta: `curl http://localhost:8000/health`
- Deberías ver: `{"status":"ok"}`

### "No tables yet"
- Importa un CSV primero usando el panel izquierdo
- Las tablas aparecerán automáticamente después de importar

### Error de CORS
- El backend ya tiene CORS configurado para localhost:3000
- Si ves errores de CORS, reinicia el servidor backend

## 📚 Documentación

- Frontend: `frontend/README.md`
- API Docs: http://localhost:8000/docs (Swagger UI)
- ReDoc: http://localhost:8000/redoc

## 🎨 Tema

El frontend usa un tema minimalista estilo terminal con:
- Fondo oscuro (#0d1117)
- Acentos verdes y azules
- Fuente monospace (Consolas/Monaco)
- Animaciones suaves

## ⌨️ Atajos

- **Enter** en el input de consulta: Enviar query
- **Click en tabla**: Inserta `/NombreTabla` en el input
- **Ctrl+C** en terminal: Detener servidores

## 📁 Archivos Creados

```
frontend/
├── index.html          # UI principal
├── serve.py           # Servidor desarrollo
├── README.md          # Documentación detallada
├── css/
│   └── styles.css     # Tema terminal
└── js/
    ├── app.js         # Inicialización
    ├── csv-import.js  # Importación CSV
    └── chat.js        # Chat NL→SQL
```

## 🔄 Reiniciar Servidores

Si haces cambios en el código:

**Backend**: Ctrl+C y volver a ejecutar `python main.py`

**Frontend**: Ctrl+C y volver a ejecutar `python frontend/serve.py`
(O simplemente recarga la página si solo cambiaste HTML/CSS/JS)

---

¡Listo! Ya puedes empezar a probar el sistema NL→SQL con la interfaz visual.
