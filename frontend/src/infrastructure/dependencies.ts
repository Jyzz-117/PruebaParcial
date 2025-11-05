/**
 * Dependency Injection para el frontend
 * Configura las dependencias siguiendo el patrón DI
 */
import { HttpTicketRepository } from './adapters/http/HttpTicketRepository';
import { TicketService } from '@domain/services/TicketService';
import { TicketRepository } from '@ports/TicketRepository';

// Factory para crear el repositorio
export function createTicketRepository(): TicketRepository {
  // Podría cambiar a localStorage, IndexedDB, etc. sin modificar el dominio
  const baseURL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
  return new HttpTicketRepository(baseURL);
}

// Factory para crear el servicio (inyecta el repositorio)
let ticketServiceInstance: TicketService | null = null;

export function getTicketService(): TicketService {
  if (!ticketServiceInstance) {
    const repository = createTicketRepository();
    ticketServiceInstance = new TicketService(repository);
  }
  return ticketServiceInstance;
}


