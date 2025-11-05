import React from 'react';
import { Ticket, Priority, Status } from '@domain/models/Ticket';

interface TicketListProps {
  tickets: Ticket[];
  onUpdateStatus?: (id: number, status: Status) => void;
  onAssignTechnician?: (id: number, technician: string) => void;
  onDelete?: (id: number) => void;
}

export const TicketList: React.FC<TicketListProps> = ({
  tickets,
  onUpdateStatus,
  onAssignTechnician,
  onDelete,
}) => {
  const getPriorityColor = (priority: Priority): string => {
    switch (priority) {
      case Priority.CRITICA:
        return '#dc3545';
      case Priority.ALTA:
        return '#fd7e14';
      case Priority.MEDIA:
        return '#ffc107';
      case Priority.BAJA:
        return '#28a745';
      default:
        return '#6c757d';
    }
  };

  const getStatusColor = (status: Status): string => {
    switch (status) {
      case Status.ABIERTO:
        return '#17a2b8';
      case Status.EN_PROCESO:
        return '#007bff';
      case Status.RESUELTO:
        return '#28a745';
      case Status.CERRADO:
        return '#6c757d';
      default:
        return '#6c757d';
    }
  };

  if (tickets.length === 0) {
    return <div className="empty-state">No hay tickets disponibles</div>;
  }

  return (
    <div className="ticket-list">
      <h2>Tickets ({tickets.length})</h2>
      <div className="tickets-grid">
        {tickets.map((ticket) => (
          <div key={ticket.id} className="ticket-card">
            <div className="ticket-header">
              <span className="ticket-id">#{ticket.id}</span>
              <span
                className="priority-badge"
                style={{ backgroundColor: getPriorityColor(ticket.prioridad) }}
              >
                {ticket.prioridad.toUpperCase()}
              </span>
            </div>

            <div className="ticket-body">
              <h3>{ticket.usuario}</h3>
              <p>{ticket.descripcion}</p>

              <div className="ticket-info">
                <span
                  className="status-badge"
                  style={{ backgroundColor: getStatusColor(ticket.estado) }}
                >
                  {ticket.estado.replace('_', ' ').toUpperCase()}
                </span>

                {ticket.tecnico_asignado && (
                  <span className="technician">👤 {ticket.tecnico_asignado}</span>
                )}
              </div>

              <div className="ticket-dates">
                <small>Creado: {new Date(ticket.fecha_creacion).toLocaleString()}</small>
              </div>
            </div>

            <div className="ticket-actions">
              {onUpdateStatus && ticket.estado !== Status.CERRADO && (
                <select
                  value={ticket.estado}
                  onChange={(e) =>
                    onUpdateStatus(ticket.id, e.target.value as Status)
                  }
                >
                  <option value={Status.ABIERTO}>Abierto</option>
                  <option value={Status.EN_PROCESO}>En Proceso</option>
                  <option value={Status.RESUELTO}>Resuelto</option>
                  <option value={Status.CERRADO}>Cerrado</option>
                </select>
              )}

              {onAssignTechnician && ticket.estado !== Status.CERRADO && (
                <button
                  onClick={() => {
                    const tecnico = prompt('Nombre del técnico:');
                    if (tecnico) onAssignTechnician(ticket.id, tecnico);
                  }}
                >
                  Asignar Técnico
                </button>
              )}

              {onDelete && ticket.estado !== Status.EN_PROCESO && (
                <button onClick={() => onDelete(ticket.id)} className="delete-btn">
                  Eliminar
                </button>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};


