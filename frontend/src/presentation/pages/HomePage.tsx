import React, { useState, useEffect } from 'react';
import { Ticket, TicketCreate, Status } from '@domain/models/Ticket';
import { TicketService } from '@domain/services/TicketService';
import { getTicketService } from '@infrastructure/dependencies';
import { TicketForm } from '../components/TicketForm';
import { TicketList } from '../components/TicketList';

export const HomePage: React.FC = () => {
  const [tickets, setTickets] = useState<Ticket[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showForm, setShowForm] = useState(false);
  const [ticketService] = useState<TicketService>(getTicketService());

  useEffect(() => {
    loadTickets();
  }, []);

  const loadTickets = async () => {
    try {
      setLoading(true);
      const data = await ticketService.obtenerTodosLosTickets();
      setTickets(data);
      setError(null);
    } catch (err: any) {
      setError(err.message || 'Error al cargar los tickets');
    } finally {
      setLoading(false);
    }
  };

  const handleCreateTicket = async (ticketData: TicketCreate) => {
    await ticketService.crearTicket(ticketData);
    await loadTickets();
    setShowForm(false);
  };

  const handleUpdateStatus = async (id: number, status: Status) => {
    try {
      await ticketService.actualizarEstadoTicket(id, status);
      await loadTickets();
    } catch (err: any) {
      alert(err.message || 'Error al actualizar el estado');
    }
  };

  const handleAssignTechnician = async (id: number, technician: string) => {
    try {
      await ticketService.asignarTecnico(id, technician);
      await loadTickets();
    } catch (err: any) {
      alert(err.message || 'Error al asignar técnico');
    }
  };

  const handleDelete = async (id: number) => {
    if (!confirm('¿Estás seguro de eliminar este ticket?')) return;

    try {
      await ticketService.eliminarTicket(id);
      await loadTickets();
    } catch (err: any) {
      alert(err.message || 'Error al eliminar el ticket');
    }
  };

  if (loading) {
    return <div className="loading">Cargando tickets...</div>;
  }

  return (
    <div className="home-page">
      <header className="app-header">
        <h1>🎫 HelpDeskPro</h1>
        <p>Sistema de Gestión de Tickets de Soporte</p>
      </header>

      {error && <div className="error-banner">{error}</div>}

      <div className="main-content">
        {!showForm ? (
          <button
            className="btn-primary"
            onClick={() => setShowForm(true)}
          >
            + Nuevo Ticket
          </button>
        ) : (
          <TicketForm
            onSubmit={handleCreateTicket}
            onCancel={() => setShowForm(false)}
          />
        )}

        <TicketList
          tickets={tickets}
          onUpdateStatus={handleUpdateStatus}
          onAssignTechnician={handleAssignTechnician}
          onDelete={handleDelete}
        />
      </div>
    </div>
  );
};


