from fastapi import APIRouter, HTTPException, Depends
from typing import List
from infrastructure.adapters.api.schemas import (
    TicketCreate,
    TicketUpdate,
    EstadoUpdate,
    TecnicoAsignacion,
    TicketResponse,
    MessageResponse
)
from infrastructure.adapters.api.dependencies import get_ticket_service
from domain.services.ticket_service import TicketService
from domain.models.ticket import Priority, Status


router = APIRouter(prefix="/api/tickets", tags=["Tickets"])


@router.post("/", response_model=TicketResponse, status_code=201)
async def crear_ticket(
    ticket_data: TicketCreate,
    service: TicketService = Depends(get_ticket_service)
):
    """Registra un nuevo ticket"""
    try:
        ticket = service.crear_ticket(
            usuario=ticket_data.usuario,
            descripcion=ticket_data.descripcion,
            prioridad=ticket_data.prioridad
        )
        return TicketResponse.model_validate(ticket)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[TicketResponse])
async def obtener_todos_los_tickets(
    service: TicketService = Depends(get_ticket_service)
):
    """Obtiene todos los tickets"""
    tickets = service.obtener_todos_los_tickets()
    return [TicketResponse.model_validate(ticket) for ticket in tickets]


@router.get("/{ticket_id}", response_model=TicketResponse)
async def obtener_ticket(
    ticket_id: int,
    service: TicketService = Depends(get_ticket_service)
):
    """Obtiene un ticket por su ID"""
    ticket = service.obtener_ticket(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail=f"Ticket con ID {ticket_id} no encontrado")
    return TicketResponse.model_validate(ticket)


@router.put("/{ticket_id}/estado", response_model=TicketResponse)
async def actualizar_estado(
    ticket_id: int,
    estado_data: EstadoUpdate,
    service: TicketService = Depends(get_ticket_service)
):
    """Actualiza el estado de un ticket"""
    try:
        ticket = service.actualizar_estado_ticket(ticket_id, estado_data.estado)
        return TicketResponse.model_validate(ticket)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{ticket_id}/asignar-tecnico", response_model=TicketResponse)
async def asignar_tecnico(
    ticket_id: int,
    asignacion: TecnicoAsignacion,
    service: TicketService = Depends(get_ticket_service)
):
    """Asigna un técnico a un ticket"""
    try:
        ticket = service.asignar_tecnico(ticket_id, asignacion.tecnico)
        return TicketResponse.model_validate(ticket)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{ticket_id}", response_model=TicketResponse)
async def actualizar_ticket(
    ticket_id: int,
    ticket_data: TicketUpdate,
    service: TicketService = Depends(get_ticket_service)
):
    """Actualiza un ticket (descripción, prioridad, estado, técnico)"""
    try:
        ticket = service.actualizar_ticket_completo(
            ticket_id=ticket_id,
            descripcion=ticket_data.descripcion,
            prioridad=ticket_data.prioridad,
            estado=ticket_data.estado,
            tecnico=ticket_data.tecnico_asignado
        )
        return TicketResponse.model_validate(ticket)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{ticket_id}", response_model=MessageResponse)
async def eliminar_ticket(
    ticket_id: int,
    service: TicketService = Depends(get_ticket_service)
):
    """Elimina un ticket"""
    try:
        eliminado = service.eliminar_ticket(ticket_id)
        if eliminado:
            return MessageResponse(message=f"Ticket {ticket_id} eliminado exitosamente")
        else:
            raise HTTPException(status_code=404, detail=f"Ticket con ID {ticket_id} no encontrado")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/reportes/prioridad/{prioridad}", response_model=List[TicketResponse])
async def reporte_por_prioridad(
    prioridad: Priority,
    service: TicketService = Depends(get_ticket_service)
):
    """Genera reporte de tickets filtrados por prioridad"""
    tickets = service.generar_reporte_por_prioridad(prioridad)
    return [TicketResponse.model_validate(ticket) for ticket in tickets]


@router.get("/reportes/estado/{estado}", response_model=List[TicketResponse])
async def reporte_por_estado(
    estado: Status,
    service: TicketService = Depends(get_ticket_service)
):
    """Genera reporte de tickets filtrados por estado"""
    tickets = service.generar_reporte_por_estado(estado)
    return [TicketResponse.model_validate(ticket) for ticket in tickets]
