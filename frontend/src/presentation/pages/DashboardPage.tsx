import React, { useState, useEffect } from 'react';
import { Ticket, TicketCreate, Status } from '@domain/models/Ticket';
import { TicketService } from '@domain/services/TicketService';
import { getTicketService } from '@infrastructure/dependencies';
import { Sidebar } from '../components/Sidebar';
import { StatsCards } from '../components/StatsCards';
import { TicketsTable } from '../components/TicketsTable';
import { TicketForm } from '../components/TicketForm';
import { Modal } from '../components/Modal';

export const DashboardPage: React.FC = () => {
  const [tickets, setTickets] = useState<Ticket[]>([]);
  const [filteredTickets, setFilteredTickets] = useState<Ticket[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [activeView, setActiveView] = useState('dashboard');
  const [showModal, setShowModal] = useState(false);
  const [ticketService] = useState<TicketService>(getTicketService());

  useEffect(() => {
    loadTickets();
  }, []);

  useEffect(() => {
    filterTickets();
  }, [activeView, tickets]);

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

  const filterTickets = () => {
    switch (activeView) {
      case 'abiertos':
        setFilteredTickets(tickets.filter(t => t.estado === Status.ABIERTO));
        break;
      case 'en-proceso':
        setFilteredTickets(tickets.filter(t => t.estado === Status.EN_PROCESO));
        break;
      case 'resueltos':
        setFilteredTickets(tickets.filter(t => t.estado === Status.RESUELTO));
        break;
      default:
        setFilteredTickets(tickets);
    }
  };

  const handleCreateTicket = async (ticketData: TicketCreate) => {
    await ticketService.crearTicket(ticketData);
    await loadTickets();
    setShowModal(false);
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
    return (
      <div className="dashboard-loading">
        <div className="spinner"></div>
        <p>Cargando dashboard...</p>
      </div>
    );
  }

  const displayTickets = activeView === 'dashboard' ? tickets : filteredTickets;

  return (
    <div className="dashboard-container">
      <Sidebar activeView={activeView} onViewChange={setActiveView} />

      <div className="dashboard-main">
        <header className="dashboard-header">
          <div className="header-content">
            <h1>
              {activeView === 'dashboard' && '📊 Dashboard'}
              {activeView === 'tickets' && '🎫 Todos los Tickets'}
              {activeView === 'abiertos' && '🔓 Tickets Abiertos'}
              {activeView === 'en-proceso' && '⚙️ Tickets en Proceso'}
              {activeView === 'resueltos' && '✅ Tickets Resueltos'}
            </h1>
            <button className="btn-new-ticket" onClick={() => setShowModal(true)}>
              + Nuevo Ticket
            </button>
          </div>
        </header>

        {error && (
          <div className="error-banner">
            <span>⚠️</span> {error}
          </div>
        )}

        <div className="dashboard-content">
          {activeView === 'dashboard' && <StatsCards tickets={tickets} />}

          <div className="tickets-section">
            <div className="section-header">
              <h2>
                {activeView === 'dashboard' && 'Todos los Tickets'}
                {activeView === 'tickets' && 'Lista de Tickets'}
                {activeView === 'abiertos' && 'Tickets Abiertos'}
                {activeView === 'en-proceso' && 'Tickets en Proceso'}
                {activeView === 'resueltos' && 'Tickets Resueltos'}
                <span className="ticket-count">({displayTickets.length})</span>
              </h2>
            </div>

            <TicketsTable
              tickets={displayTickets}
              onUpdateStatus={handleUpdateStatus}
              onAssignTechnician={handleAssignTechnician}
              onDelete={handleDelete}
            />
          </div>
        </div>
      </div>

      <Modal
        isOpen={showModal}
        onClose={() => setShowModal(false)}
        title="Crear Nuevo Ticket"
      >
        <TicketForm
          onSubmit={handleCreateTicket}
          onCancel={() => setShowModal(false)}
        />
      </Modal>
    </div>
  );
};

