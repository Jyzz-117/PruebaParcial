# HelpDeskPro Frontend

Frontend del sistema HelpDeskPro desarrollado con **React + TypeScript** siguiendo principios de **Arquitectura Hexagonal**.

## 🏗️ Arquitectura Hexagonal en el Frontend

### Estructura del Proyecto

```
frontend/
├── src/
│   ├── domain/                    # Capa de Dominio (Core)
│   │   ├── models/               # Modelos de negocio
│   │   │   └── Ticket.ts        # Entidad Ticket
│   │   └── services/             # Servicios de dominio
│   │       └── TicketService.ts # Lógica de negocio
│   ├── ports/                    # Puertos (Interfaces)
│   │   └── TicketRepository.ts  # Contrato del repositorio
│   ├── infrastructure/           # Capa de Infraestructura
│   │   ├── adapters/            # Adaptadores
│   │   │   └── http/           # Adaptador HTTP
│   │   │       └── HttpTicketRepository.ts
│   │   └── dependencies.ts      # Dependency Injection
│   └── presentation/            # Capa de Presentación
│       ├── components/          # Componentes React
│       ├── pages/               # Páginas
│       └── styles/              # Estilos CSS
├── package.json
└── vite.config.ts
```

## 🔌 Capas de la Arquitectura

### 1. **Domain (Dominio)**
- **Models**: Entidades de negocio (`Ticket`, `Priority`, `Status`)
- **Services**: Lógica de negocio (`TicketService`)
- No depende de frameworks ni librerías externas

### 2. **Ports (Puertos)**
- **TicketRepository**: Interfaz que define el contrato
- Permite cambiar implementaciones sin modificar el dominio

### 3. **Infrastructure (Infraestructura)**
- **HttpTicketRepository**: Adaptador que implementa el puerto usando HTTP
- **dependencies.ts**: Configuración de Dependency Injection
- Fácil de cambiar a localStorage, IndexedDB, GraphQL, etc.

### 4. **Presentation (Presentación)**
- **Components**: Componentes React reutilizables
- **Pages**: Páginas de la aplicación
- Solo se encarga de la UI, no contiene lógica de negocio

## 🚀 Instalación

```bash
cd frontend
npm install
```

## 🏃 Ejecución

```bash
npm run dev
```

El frontend estará disponible en: `http://localhost:3000`

**Nota**: Asegúrate de que el backend esté corriendo en `http://localhost:8000`

## 📦 Dependencias Principales

- **React 18**: Biblioteca de UI
- **TypeScript**: Tipado estático
- **Vite**: Build tool y dev server
- **Axios**: Cliente HTTP

## 🎯 Ventajas de esta Arquitectura

1. **Desacoplamiento**: El dominio no depende de React ni HTTP
2. **Testabilidad**: Fácil de testear cada capa por separado
3. **Flexibilidad**: Cambiar de HTTP a GraphQL o localStorage es simple
4. **Mantenibilidad**: Código organizado y fácil de entender
5. **Escalabilidad**: Fácil agregar nuevas funcionalidades

## 🔄 Cambiar Adaptador

Para cambiar de HTTP a otro adaptador (ej: localStorage):

1. Crear nuevo adaptador que implemente `TicketRepository`
2. Modificar `dependencies.ts`:

```typescript
export function createTicketRepository(): TicketRepository {
  // return new HttpTicketRepository();  // Antes
  return new LocalStorageTicketRepository();  // Ahora
}
```

**El dominio NO necesita cambios** - ¡Eso es Arquitectura Hexagonal!


