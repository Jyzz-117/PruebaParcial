from typing import List, Optional, Dict
from domain.models.ticket import Ticket, Priority, Status
from domain.ports.ticket_repository import TicketRepository


class InMemoryTicketRepository(TicketRepository):
    """Adaptador de repositorio en memoria"""

    def __init__(self):
        """Inicializa el repositorio con un diccionario vacío"""
        self._tickets: Dict[int, Ticket] = {}
        self._next_id = 1

    def crear(self, ticket: Ticket) -> Ticket:
        """Crea un nuevo ticket con ID autoincremental"""
        ticket.id = self._next_id
        self._next_id += 1
        self._tickets[ticket.id] = ticket
        return ticket

    def obtener_por_id(self, ticket_id: int) -> Optional[Ticket]:
        """Obtiene un ticket por su ID"""
        return self._tickets.get(ticket_id)

    def obtener_todos(self) -> List[Ticket]:
        """Obtiene todos los tickets"""
        return list(self._tickets.values())

    def actualizar(self, ticket: Ticket) -> Ticket:
        """Actualiza un ticket existente"""
        if ticket.id is None or ticket.id not in self._tickets:
            raise ValueError(f"Ticket con ID {ticket.id} no encontrado")
        self._tickets[ticket.id] = ticket
        return ticket

    def eliminar(self, ticket_id: int) -> bool:
        """Elimina un ticket"""
        if ticket_id not in self._tickets:
            return False
        del self._tickets[ticket_id]
        return True

    def filtrar_por_prioridad(self, prioridad: Priority) -> List[Ticket]:
        """Filtra tickets por prioridad"""
        return [ticket for ticket in self._tickets.values() if ticket.prioridad == prioridad]

    def filtrar_por_estado(self, estado: Status) -> List[Ticket]:
        """Filtra tickets por estado"""
        return [ticket for ticket in self._tickets.values() if ticket.estado == estado]

    def filtrar_por_tecnico(self, tecnico: str) -> List[Ticket]:
        """Filtra tickets por técnico asignado"""
        return [
            ticket for ticket in self._tickets.values()
            if ticket.tecnico_asignado and ticket.tecnico_asignado.lower() == tecnico.lower()
        ]

