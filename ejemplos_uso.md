# Ejemplos de Uso de la API HelpDeskPro

## Iniciar el Servidor

```bash
python main.py
```

O usando uvicorn directamente:
```bash
uvicorn main:app --reload
```

## Ejemplos de Peticiones HTTP

### 1. Crear un Ticket

**POST** `http://localhost:8000/api/tickets/`

```json
{
  "usuario": "Juan Pérez",
  "descripcion": "El sistema no me permite iniciar sesión",
  "prioridad": "alta"
}
```

### 2. Obtener Todos los Tickets

**GET** `http://localhost:8000/api/tickets/`

### 3. Obtener un Ticket por ID

**GET** `http://localhost:8000/api/tickets/1`

### 4. Actualizar Estado de un Ticket

**PUT** `http://localhost:8000/api/tickets/1/estado`

```json
{
  "estado": "en_proceso"
}
```

### 5. Asignar Técnico a un Ticket

**PUT** `http://localhost:8000/api/tickets/1/asignar-tecnico`

```json
{
  "tecnico": "María González"
}
```

### 6. Actualizar Ticket Completo

**PUT** `http://localhost:8000/api/tickets/1`

```json
{
  "descripcion": "Actualización: El problema se resolvió reiniciando el servidor",
  "prioridad": "media",
  "estado": "resuelto"
}
```

### 7. Eliminar un Ticket

**DELETE** `http://localhost:8000/api/tickets/1`

### 8. Reporte por Prioridad

**GET** `http://localhost:8000/api/tickets/reportes/prioridad/alta`

Valores posibles: `baja`, `media`, `alta`, `critica`

### 9. Reporte por Estado

**GET** `http://localhost:8000/api/tickets/reportes/estado/abierto`

Valores posibles: `abierto`, `en_proceso`, `resuelto`, `cerrado`

## Ejemplo con cURL

### Crear un ticket
```bash
curl -X POST "http://localhost:8000/api/tickets/" \
  -H "Content-Type: application/json" \
  -d '{
    "usuario": "Ana García",
    "descripcion": "Necesito acceso al sistema de reportes",
    "prioridad": "media"
  }'
```

### Asignar técnico
```bash
curl -X PUT "http://localhost:8000/api/tickets/1/asignar-tecnico" \
  -H "Content-Type: application/json" \
  -d '{
    "tecnico": "Carlos Ramírez"
  }'
```

### Generar reporte por estado
```bash
curl -X GET "http://localhost:8000/api/tickets/reportes/estado/en_proceso"
```

## Documentación Interactiva

Una vez iniciado el servidor, accede a:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

