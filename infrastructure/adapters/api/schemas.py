from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from domain.models.ticket import Priority, Status


class TicketCreate(BaseModel):
    """Schema para crear un ticket"""
    usuario: str = Field(..., min_length=1, description="Nombre del usuario que reporta")
    descripcion: str = Field(..., min_length=1, description="Descripción del problema")
    prioridad: Priority = Field(..., description="Prioridad del ticket")


class TicketUpdate(BaseModel):
    """Schema para actualizar un ticket"""
    descripcion: Optional[str] = Field(None, min_length=1, description="Nueva descripción")
    prioridad: Optional[Priority] = Field(None, description="Nueva prioridad")
    estado: Optional[Status] = Field(None, description="Nuevo estado")
    tecnico_asignado: Optional[str] = Field(None, min_length=1, description="Técnico asignado")


class EstadoUpdate(BaseModel):
    """Schema para actualizar solo el estado"""
    estado: Status = Field(..., description="Nuevo estado del ticket")


class TecnicoAsignacion(BaseModel):
    """Schema para asignar técnico"""
    tecnico: str = Field(..., min_length=1, description="Nombre del técnico a asignar")


class TicketResponse(BaseModel):
    """Schema de respuesta para un ticket"""
    id: int
    usuario: str
    descripcion: str
    prioridad: Priority
    estado: Status
    tecnico_asignado: Optional[str]
    fecha_creacion: datetime
    fecha_actualizacion: datetime

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    """Schema para mensajes de respuesta"""
    message: str
    success: bool = True

