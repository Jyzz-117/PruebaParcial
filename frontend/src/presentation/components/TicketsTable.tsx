import React from 'react';
import { Ticket, Priority, Status } from '@domain/models/Ticket';

interface TicketsTableProps {
  tickets: Ticket[];
  onUpdateStatus?: (id: number, status: Status) => void;
  onAssignTechnician?: (id: number, technician: string) => void;
  onDelete?: (id: number) => void;
}

export const TicketsTable: React.FC<TicketsTableProps> = ({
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
    return (
      <div className="empty-state">
        <p>📭 No hay tickets disponibles</p>
      </div>
    );
  }

  return (
    <div className="table-container">
      <table className="tickets-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Usuario</th>
            <th>Descripción</th>
            <th>Prioridad</th>
            <th>Estado</th>
            <th>Técnico</th>
            <th>Fecha Creación</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          {tickets.map((ticket) => (
            <tr key={ticket.id}>
              <td className="ticket-id">#{ticket.id}</td>
              <td className="ticket-user">{ticket.usuario}</td>
              <td className="ticket-desc">
                <div className="desc-text">{ticket.descripcion}</div>
              </td>
              <td>
                <span
                  className="priority-badge"
                  style={{ backgroundColor: getPriorityColor(ticket.prioridad) }}
                >
                  {ticket.prioridad.toUpperCase()}
                </span>
              </td>
              <td>
                <span
                  className="status-badge"
                  style={{ backgroundColor: getStatusColor(ticket.estado) }}
                >
                  {ticket.estado.replace('_', ' ').toUpperCase()}
                </span>
              </td>
              <td className="ticket-tech">
                {ticket.tecnico_asignado ? (
                  <span className="tech-name">👤 {ticket.tecnico_asignado}</span>
                ) : (
                  <span className="no-tech">Sin asignar</span>
                )}
              </td>
              <td className="ticket-date">
                {new Date(ticket.fecha_creacion).toLocaleDateString('es-ES', {
                  day: '2-digit',
                  month: '2-digit',
                  year: 'numeric',
                  hour: '2-digit',
                  minute: '2-digit',
                })}
              </td>
              <td className="ticket-actions-cell">
                <div className="action-buttons">
                  {onUpdateStatus && ticket.estado !== Status.CERRADO && (
                    <select
                      className="action-select"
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
                      className="action-btn assign-btn"
                      onClick={() => {
                        const tecnico = prompt('Nombre del técnico:');
                        if (tecnico) onAssignTechnician(ticket.id, tecnico);
                      }}
                      title="Asignar técnico"
                    >
                      👤
                    </button>
                  )}
                  {onDelete && ticket.estado !== Status.EN_PROCESO && (
                    <button
                      className="action-btn delete-btn"
                      onClick={() => onDelete(ticket.id)}
                      title="Eliminar ticket"
                    >
                      🗑️
                    </button>
                  )}
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

