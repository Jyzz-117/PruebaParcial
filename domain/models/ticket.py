from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional


class Priority(str, Enum):
    BAJA = "baja"
    MEDIA = "media"
    ALTA = "alta"
    CRITICA = "critica"


class Status(str, Enum):
    ABIERTO = "abierto"
    EN_PROCESO = "en_proceso"
    RESUELTO = "resuelto"
    CERRADO = "cerrado"


@dataclass
class Ticket:
    """Entidad de dominio Ticket"""
    id: Optional[int]
    usuario: str
    descripcion: str
    prioridad: Priority
    estado: Status
    tecnico_asignado: Optional[str]
    fecha_creacion: Optional[datetime] = None
    fecha_actualizacion: Optional[datetime] = None

    def __post_init__(self):
        if self.fecha_creacion is None:
            self.fecha_creacion = datetime.now()
        if self.fecha_actualizacion is None:
            self.fecha_actualizacion = datetime.now()

    def asignar_tecnico(self, tecnico: str) -> None:
        """Asigna un técnico al ticket"""
        if self.estado == Status.CERRADO:
            raise ValueError("No se puede asignar técnico a un ticket cerrado")
        self.tecnico_asignado = tecnico
        if self.estado == Status.ABIERTO:
            self.estado = Status.EN_PROCESO
        self.fecha_actualizacion = datetime.now()

    def actualizar_estado(self, nuevo_estado: Status) -> None:
        """Actualiza el estado del ticket"""
        self.estado = nuevo_estado
        self.fecha_actualizacion = datetime.now()

    def es_valido(self) -> bool:
        """Valida que el ticket tenga todos los campos requeridos"""
        return (
            self.usuario is not None and self.usuario.strip() != "" and
            self.descripcion is not None and self.descripcion.strip() != "" and
            self.prioridad is not None and
            self.estado is not None
        )

