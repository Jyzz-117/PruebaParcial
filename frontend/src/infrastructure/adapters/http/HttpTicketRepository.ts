/**
 * Adaptador HTTP para el repositorio de tickets
 * Implementa TicketRepository usando llamadas HTTP a la API
 */
import axios, { AxiosInstance } from 'axios';
import { Ticket, Priority, Status } from '@domain/models/Ticket';
import { TicketRepository } from '@ports/TicketRepository';

export class HttpTicketRepository implements TicketRepository {
  private client: AxiosInstance;

  constructor(baseURL: string = 'http://localhost:8000') {
    this.client = axios.create({
      baseURL,
      headers: {
        'Content-Type': 'application/json',
      },
    });
  }

  async crear(ticket: Ticket): Promise<Ticket> {
    const response = await this.client.post<Ticket>('/api/tickets/', {
      usuario: ticket.usuario,
      descripcion: ticket.descripcion,
      prioridad: ticket.prioridad,
    });
    return response.data;
  }

  async obtenerPorId(id: number): Promise<Ticket | null> {
    try {
      const response = await this.client.get<Ticket>(`/api/tickets/${id}`);
      return response.data;
    } catch (error: any) {
      if (error.response?.status === 404) {
        return null;
      }
      throw error;
    }
  }

  async obtenerTodos(): Promise<Ticket[]> {
    const response = await this.client.get<Ticket[]>('/api/tickets/');
    return response.data;
  }

  async actualizar(id: number, ticket: Partial<Ticket>): Promise<Ticket> {
    const response = await this.client.put<Ticket>(`/api/tickets/${id}`, ticket);
    return response.data;
  }

  async eliminar(id: number): Promise<boolean> {
    try {
      await this.client.delete(`/api/tickets/${id}`);
      return true;
    } catch (error: any) {
      if (error.response?.status === 404) {
        return false;
      }
      throw error;
    }
  }

  async filtrarPorPrioridad(prioridad: Priority): Promise<Ticket[]> {
    const response = await this.client.get<Ticket[]>(
      `/api/tickets/reportes/prioridad/${prioridad}`
    );
    return response.data;
  }

  async filtrarPorEstado(estado: Status): Promise<Ticket[]> {
    const response = await this.client.get<Ticket[]>(
      `/api/tickets/reportes/estado/${estado}`
    );
    return response.data;
  }

  async filtrarPorTecnico(tecnico: string): Promise<Ticket[]> {
    // Si la API no tiene este endpoint, implementar filtrado local
    const todos = await this.obtenerTodos();
    return todos.filter(
      (t) => t.tecnico_asignado?.toLowerCase() === tecnico.toLowerCase()
    );
  }
}


