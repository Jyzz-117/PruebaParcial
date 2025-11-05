# HelpDeskPro - Sistema de Tickets de Soporte

Sistema de gestión de tickets implementado con **Arquitectura Hexagonal (Ports & Adapters)** y **Patrón Dependency Injection**.

## 🏗️ Arquitectura

El proyecto sigue la Arquitectura Hexagonal, separando la lógica de negocio (dominio) de los detalles de implementación (infraestructura).

### Estructura del Proyecto

```
PruebaParcial/
├── domain/                          # Capa de Dominio (Core)
│   ├── models/                      # Entidades del dominio
│   │   └── ticket.py               # Modelo Ticket
│   ├── ports/                       # Interfaces (Puertos)
│   │   └── ticket_repository.py    # Interfaz del repositorio
│   └── services/                    # Lógica de negocio
│       └── ticket_service.py       # Servicio de tickets
├── infrastructure/                  # Capa de Infraestructura (Adaptadores)
│   └── adapters/
│       ├── database/                # Adaptadores de persistencia
│       │   └── in_memory_ticket_repository.py
│       └── api/                     # Adaptadores de entrada (REST API)
│           ├── schemas.py          # Schemas Pydantic
│           ├── routes.py           # Rutas FastAPI
│           └── dependencies.py     # Dependency Injection
├── main.py                          # Punto de entrada
└── requirements.txt                 # Dependencias
```

## 🔌 Puertos y Adaptadores

### Puertos (Interfaces)
- **TicketRepository**: Define el contrato para el almacenamiento de tickets
- Las interfaces permiten cambiar la implementación sin modificar el dominio

### Adaptadores
- **InMemoryTicketRepository**: Implementación en memoria (fácil de cambiar por PostgreSQL/MongoDB)
- **FastAPI Routes**: Adaptador de entrada REST

## 💉 Dependency Injection

El patrón DI se implementa en `infrastructure/adapters/api/dependencies.py`:
- `get_ticket_repository()`: Factory para el repositorio
- `get_ticket_service()`: Factory para el servicio (inyecta el repositorio)

**Beneficios**:
- Desacoplamiento entre capas
- Facilidad para cambiar implementaciones
- Testabilidad mejorada
- Mantenibilidad del código

## 🚀 Instalación

1. Activar el entorno virtual:
```bash
venv\Scripts\activate
```

2. Instalar dependencias adicionales:
```bash
pip install uvicorn[standard]
```

## 🏃 Ejecución

```bash
python main.py
```

O usando uvicorn directamente:
```bash
uvicorn main:app --reload
```

La API estará disponible en: `http://localhost:8000`

## 📚 Documentación API

Una vez iniciado el servidor, accede a:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🎯 Funcionalidades

### CRUD Completo
- ✅ **Crear** tickets
- ✅ **Leer** todos los tickets o uno específico
- ✅ **Actualizar** tickets (estado, prioridad, descripción, técnico)
- ✅ **Eliminar** tickets

### Operaciones Adicionales
- Asignar técnicos a tickets
- Actualizar estados de tickets
- Generar reportes por prioridad
- Generar reportes por estado

## 📋 Endpoints Principales

- `POST /api/tickets/` - Crear ticket
- `GET /api/tickets/` - Listar todos los tickets
- `GET /api/tickets/{id}` - Obtener ticket por ID
- `PUT /api/tickets/{id}/estado` - Actualizar estado
- `PUT /api/tickets/{id}/asignar-tecnico` - Asignar técnico
- `PUT /api/tickets/{id}` - Actualizar ticket completo
- `DELETE /api/tickets/{id}` - Eliminar ticket
- `GET /api/tickets/reportes/prioridad/{prioridad}` - Reporte por prioridad
- `GET /api/tickets/reportes/estado/{estado}` - Reporte por estado

## 🎨 Campos del Ticket

- **ID**: Identificador único (autogenerado)
- **Usuario**: Nombre del usuario que reporta
- **Descripción**: Descripción del problema
- **Prioridad**: baja, media, alta, critica
- **Estado**: abierto, en_proceso, resuelto, cerrado
- **Técnico Asignado**: Nombre del técnico (opcional)
- **Fecha Creación**: Timestamp automático
- **Fecha Actualización**: Timestamp automático

## 🧪 Validaciones

- Usuario y descripción son obligatorios
- No se puede asignar técnico a tickets cerrados
- No se puede modificar tickets cerrados
- No se puede eliminar tickets en proceso
- Validación de transición de estados

## 📊 Flujo de Datos

```
Cliente HTTP
    ↓
FastAPI Routes (Adaptador de Entrada)
    ↓
TicketService (Lógica de Negocio)
    ↓
TicketRepository Interface (Puerto)
    ↓
InMemoryTicketRepository (Adaptador de Salida)
```

## 🔄 Cambiar Implementación de Base de Datos

Para cambiar a PostgreSQL o MongoDB, solo necesitas:
1. Crear un nuevo adaptador que implemente `TicketRepository`
2. Modificar `get_ticket_repository()` en `dependencies.py`

**El dominio NO necesita cambios** - ¡Eso es Arquitectura Hexagonal!

