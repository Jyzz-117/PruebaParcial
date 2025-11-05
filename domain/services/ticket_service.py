from typing import List, Optional
from domain.models.ticket import Ticket, Priority, Status
from domain.ports.ticket_repository import TicketRepository


class TicketService:
    """Servicio de dominio para gestionar tickets"""

    def __init__(self, ticket_repository: TicketRepository):
        """Inyección de dependencia del repositorio"""
        self._repository = ticket_repository

    def crear_ticket(self, usuario: str, descripcion: str, prioridad: Priority) -> Ticket:
        """Crea un nuevo ticket con validaciones"""
        if not usuario or not usuario.strip():
            raise ValueError("El usuario es requerido")
        if not descripcion or not descripcion.strip():
            raise ValueError("La descripción es requerida")

        ticket = Ticket(
            id=None,
            usuario=usuario.strip(),
            descripcion=descripcion.strip(),
            prioridad=prioridad,
            estado=Status.ABIERTO,
            tecnico_asignado=None
        )

        if not ticket.es_valido():
            raise ValueError("El ticket no es válido")

        return self._repository.crear(ticket)

    def obtener_ticket(self, ticket_id: int) -> Optional[Ticket]:
        """Obtiene un ticket por ID"""
        if ticket_id <= 0:
            raise ValueError("El ID del ticket debe ser mayor que 0")
        return self._repository.obtener_por_id(ticket_id)

    def obtener_todos_los_tickets(self) -> List[Ticket]:
        """Obtiene todos los tickets"""
        return self._repository.obtener_todos()

    def actualizar_estado_ticket(self, ticket_id: int, nuevo_estado: Status) -> Ticket:
        """Actualiza el estado de un ticket"""
        ticket = self.obtener_ticket(ticket_id)
        if not ticket:
            raise ValueError(f"Ticket con ID {ticket_id} no encontrado")

        # Validación de transición de estados
        if ticket.estado == Status.CERRADO and nuevo_estado != Status.CERRADO:
            raise ValueError("No se puede modificar un ticket cerrado")

        ticket.actualizar_estado(nuevo_estado)
        return self._repository.actualizar(ticket)

    def asignar_tecnico(self, ticket_id: int, tecnico: str) -> Ticket:
        """Asigna un técnico a un ticket"""
        if not tecnico or not tecnico.strip():
            raise ValueError("El nombre del técnico es requerido")

        ticket = self.obtener_ticket(ticket_id)
        if not ticket:
            raise ValueError(f"Ticket con ID {ticket_id} no encontrado")

        ticket.asignar_tecnico(tecnico.strip())
        return self._repository.actualizar(ticket)

    def actualizar_ticket_completo(
        self,
        ticket_id: int,
        descripcion: Optional[str] = None,
        prioridad: Optional[Priority] = None,
        estado: Optional[Status] = None,
        tecnico: Optional[str] = None
    ) -> Ticket:
        """Actualiza múltiples campos de un ticket"""
        ticket = self.obtener_ticket(ticket_id)
        if not ticket:
            raise ValueError(f"Ticket con ID {ticket_id} no encontrado")

        # Validar que no se intente modificar un ticket cerrado
        if ticket.estado == Status.CERRADO and estado != Status.CERRADO:
            raise ValueError("No se puede modificar un ticket cerrado")

        # Actualizar campos individualmente
        if descripcion is not None:
            if not descripcion.strip():
                raise ValueError("La descripción no puede estar vacía")
            ticket.descripcion = descripcion.strip()

        if prioridad is not None:
            ticket.prioridad = prioridad

        if estado is not None:
            ticket.actualizar_estado(estado)

        if tecnico is not None:
            if not tecnico.strip():
                raise ValueError("El nombre del técnico no puede estar vacío")
            ticket.asignar_tecnico(tecnico.strip())

        return self._repository.actualizar(ticket)

    def eliminar_ticket(self, ticket_id: int) -> bool:
        """Elimina un ticket"""
        ticket = self.obtener_ticket(ticket_id)
        if not ticket:
            raise ValueError(f"Ticket con ID {ticket_id} no encontrado")

        if ticket.estado == Status.EN_PROCESO:
            raise ValueError("No se puede eliminar un ticket en proceso")

        return self._repository.eliminar(ticket_id)

    def generar_reporte_por_prioridad(self, prioridad: Priority) -> List[Ticket]:
        """Genera reporte de tickets filtrados por prioridad"""
        return self._repository.filtrar_por_prioridad(prioridad)

    def generar_reporte_por_estado(self, estado: Status) -> List[Ticket]:
        """Genera reporte de tickets filtrados por estado"""
        return self._repository.filtrar_por_estado(estado)
