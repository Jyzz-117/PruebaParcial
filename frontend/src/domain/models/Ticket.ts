/**
 * Modelo de dominio Ticket
 * Representa la entidad de negocio en el frontend
 */

export enum Priority {
  BAJA = "baja",
  MEDIA = "media",
  ALTA = "alta",
  CRITICA = "critica"
}

export enum Status {
  ABIERTO = "abierto",
  EN_PROCESO = "en_proceso",
  RESUELTO = "resuelto",
  CERRADO = "cerrado"
}

export interface Ticket {
  id: number;
  usuario: string;
  descripcion: string;
  prioridad: Priority;
  estado: Status;
  tecnico_asignado: string | null;
  fecha_creacion: string;
  fecha_actualizacion: string;
}

export interface TicketCreate {
  usuario: string;
  descripcion: string;
  prioridad: Priority;
}

export interface TicketUpdate {
  descripcion?: string;
  prioridad?: Priority;
  estado?: Status;
  tecnico_asignado?: string;
}


