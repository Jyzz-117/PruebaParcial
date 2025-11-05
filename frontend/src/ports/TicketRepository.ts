/**
 * Puerto (Interfaz) para el repositorio de tickets
 * Define el contrato que debe cumplir cualquier implementación
 */
import { Ticket, Priority, Status } from '@domain/models/Ticket';

export interface TicketRepository {
  crear(ticket: Ticket): Promise<Ticket>;
  obtenerPorId(id: number): Promise<Ticket | null>;
  obtenerTodos(): Promise<Ticket[]>;
  actualizar(id: number, ticket: Partial<Ticket>): Promise<Ticket>;
  eliminar(id: number): Promise<boolean>;
  filtrarPorPrioridad(prioridad: Priority): Promise<Ticket[]>;
  filtrarPorEstado(estado: Status): Promise<Ticket[]>;
  filtrarPorTecnico(tecnico: string): Promise<Ticket[]>;
}


