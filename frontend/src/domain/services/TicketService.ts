/**
 * Servicio de dominio para gestionar tickets
 * Contiene la lógica de negocio del frontend
 */
import { Ticket, TicketCreate, TicketUpdate, Priority, Status } from '@domain/models/Ticket';
import { TicketRepository } from '@ports/TicketRepository';

export class TicketService {
  constructor(private repository: TicketRepository) {}

  async crearTicket(ticketData: TicketCreate): Promise<Ticket> {
    // Validaciones de negocio
    if (!ticketData.usuario || ticketData.usuario.trim() === '') {
      throw new Error('El usuario es requerido');
    }
    if (!ticketData.descripcion || ticketData.descripcion.trim() === '') {
      throw new Error('La descripción es requerida');
    }

    // El dominio no sabe cómo se crea, solo delega al repositorio
    return this.repository.crear(ticketData as Ticket);
  }

  async obtenerTicket(id: number): Promise<Ticket | null> {
    if (id <= 0) {
      throw new Error('El ID del ticket debe ser mayor que 0');
    }
    return this.repository.obtenerPorId(id);
  }

  async obtenerTodosLosTickets(): Promise<Ticket[]> {
    return this.repository.obtenerTodos();
  }

  async actualizarEstadoTicket(id: number, nuevoEstado: Status): Promise<Ticket> {
    const ticket = await this.obtenerTicket(id);
    if (!ticket) {
      throw new Error(`Ticket con ID ${id} no encontrado`);
    }

    // Validación de transición de estados
    if (ticket.estado === Status.CERRADO && nuevoEstado !== Status.CERRADO) {
      throw new Error('No se puede modificar un ticket cerrado');
    }

    return this.repository.actualizar(id, { estado: nuevoEstado });
  }

  async asignarTecnico(id: number, tecnico: string): Promise<Ticket> {
    if (!tecnico || tecnico.trim() === '') {
      throw new Error('El nombre del técnico es requerido');
    }

    const ticket = await this.obtenerTicket(id);
    if (!ticket) {
      throw new Error(`Ticket con ID ${id} no encontrado`);
    }

    if (ticket.estado === Status.CERRADO) {
      throw new Error('No se puede asignar técnico a un ticket cerrado');
    }

    return this.repository.actualizar(id, { tecnico_asignado: tecnico.trim() });
  }

  async eliminarTicket(id: number): Promise<boolean> {
    const ticket = await this.obtenerTicket(id);
    if (!ticket) {
      throw new Error(`Ticket con ID ${id} no encontrado`);
    }

    if (ticket.estado === Status.EN_PROCESO) {
      throw new Error('No se puede eliminar un ticket en proceso');
    }

    return this.repository.eliminar(id);
  }

  async generarReportePorPrioridad(prioridad: Priority): Promise<Ticket[]> {
    return this.repository.filtrarPorPrioridad(prioridad);
  }

  async generarReportePorEstado(estado: Status): Promise<Ticket[]> {
    return this.repository.filtrarPorEstado(estado);
  }
}


