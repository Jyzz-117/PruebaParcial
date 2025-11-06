# HelpDeskPro - Sistema de Tickets de Soporte

Sistema de gestión de tickets implementado con Arquitectura Hexagonal (Ports & Adapters) y Patrón Dependency Injection.

## Arquitectura

El proyecto sigue la Arquitectura Hexagonal, separando la lógica de negocio (dominio) de los detalles de implementación (infraestructura).

### Estructura del Proyecto

```
PruebaParcial/
├── domain/                          # Capa de Dominio (Core)
│   ├── models/
│   │   └── ticket.py
│   ├── ports/
│   │   └── ticket_repository.py
│   └── services/
│       └── ticket_service.py
├── infrastructure/
│   └── adapters/
│       ├── database/
│       │   └── in_memory_ticket_repository.py
│       │   └── postgresql_ticket_repository.py
│       └── api/
│           ├── schemas.py
│           ├── routes.py
│           └── dependencies.py
├── frontend/
│   └── src/
│       ├── domain/
│       ├── ports/
│       ├── infrastructure/
│       └── presentation/
├── database/
│   └── schema.sql
├── main.py
└── requirements.txt
```

## Ejecución del Proyecto

### Backend

1. Activar el entorno virtual:
```bash
venv\Scripts\activate
```

2. Instalar dependencias (si no están instaladas):
```bash
pip install -r requirements.txt
```

3. Ejecutar el servidor:
```bash
python main.py
```

O usando uvicorn directamente:
```bash
uvicorn main:app --reload
```

La API estará disponible en: `http://localhost:8000`

### Frontend

1. Navegar al directorio frontend:
```bash
cd frontend
```

2. Instalar dependencias (si no están instaladas):
```bash
npm install
```

3. Ejecutar el servidor de desarrollo:
```bash
npm run dev
```

El frontend estará disponible en: `http://localhost:3000`

## Documentación API

Una vez iniciado el servidor backend, accede a:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Funcionalidades

### CRUD Completo
- Crear tickets
- Leer todos los tickets o uno específico
- Actualizar tickets (estado, prioridad, descripción, técnico)
- Eliminar tickets

### Operaciones Adicionales
- Asignar técnicos a tickets
- Actualizar estados de tickets
- Generar reportes por prioridad
- Generar reportes por estado

## Endpoints Principales

- `POST /api/tickets/` - Crear ticket
- `GET /api/tickets/` - Listar todos los tickets
- `GET /api/tickets/{id}` - Obtener ticket por ID
- `PUT /api/tickets/{id}/estado` - Actualizar estado
- `PUT /api/tickets/{id}/asignar-tecnico` - Asignar técnico
- `PUT /api/tickets/{id}` - Actualizar ticket completo
- `DELETE /api/tickets/{id}` - Eliminar ticket
- `GET /api/tickets/reportes/prioridad/{prioridad}` - Reporte por prioridad
- `GET /api/tickets/reportes/estado/{estado}` - Reporte por estado

## Campos del Ticket

- ID: Identificador único (autogenerado)
- Usuario: Nombre del usuario que reporta
- Descripción: Descripción del problema
- Prioridad: baja, media, alta, critica
- Estado: abierto, en_proceso, resuelto, cerrado
- Técnico Asignado: Nombre del técnico (opcional)
- Fecha Creación: Timestamp automático
- Fecha Actualización: Timestamp automático

## Validaciones

- Usuario y descripción son obligatorios
- No se puede asignar técnico a tickets cerrados
- No se puede modificar tickets cerrados
- No se puede eliminar tickets en proceso
- Validación de transición de estados

## Configuración de Base de Datos

Por defecto, el sistema usa un repositorio en memoria. Para usar PostgreSQL:

1. Crear la base de datos en PostgreSQL
2. Ejecutar el script `database/schema.sql`
3. Configurar el archivo `.env` con las credenciales de PostgreSQL
4. Establecer `USE_POSTGRESQL=true` en el archivo `.env`

