from abc import ABC, abstractmethod
from typing import List, Optional
from domain.models.ticket import Ticket, Priority, Status


class TicketRepository(ABC):
    """Puerto para el repositorio de tickets (interfaz)"""

    @abstractmethod
    def crear(self, ticket: Ticket) -> Ticket:
        """Crea un nuevo ticket"""
        pass

    @abstractmethod
    def obtener_por_id(self, ticket_id: int) -> Optional[Ticket]:
        """Obtiene un ticket por su ID"""
        pass

    @abstractmethod
    def obtener_todos(self) -> List[Ticket]:
        """Obtiene todos los tickets"""
        pass

    @abstractmethod
    def actualizar(self, ticket: Ticket) -> Ticket:
        """Actualiza un ticket existente"""
        pass

    @abstractmethod
    def eliminar(self, ticket_id: int) -> bool:
        """Elimina un ticket"""
        pass

    @abstractmethod
    def filtrar_por_prioridad(self, prioridad: Priority) -> List[Ticket]:
        """Filtra tickets por prioridad"""
        pass

    @abstractmethod
    def filtrar_por_estado(self, estado: Status) -> List[Ticket]:
        """Filtra tickets por estado"""
        pass

    @abstractmethod
    def filtrar_por_tecnico(self, tecnico: str) -> List[Ticket]:
        """Filtra tickets por técnico asignado"""
        pass

