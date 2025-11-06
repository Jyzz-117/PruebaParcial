import React from 'react';
import { Ticket, Status } from '@domain/models/Ticket';

interface StatsCardsProps {
  tickets: Ticket[];
}

export const StatsCards: React.FC<StatsCardsProps> = ({ tickets }) => {
  const stats = {
    total: tickets.length,
    abiertos: tickets.filter(t => t.estado === Status.ABIERTO).length,
    enProceso: tickets.filter(t => t.estado === Status.EN_PROCESO).length,
    resueltos: tickets.filter(t => t.estado === Status.RESUELTO).length,
    cerrados: tickets.filter(t => t.estado === Status.CERRADO).length,
  };

  const cardData = [
    {
      title: 'Total Tickets',
      value: stats.total,
      icon: '🎫',
      color: '#6366f1',
      bgGradient: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    },
    {
      title: 'Abiertos',
      value: stats.abiertos,
      icon: '🔓',
      color: '#17a2b8',
      bgGradient: 'linear-gradient(135deg, #17a2b8 0%, #138496 100%)',
    },
    {
      title: 'En Proceso',
      value: stats.enProceso,
      icon: '⚙️',
      color: '#007bff',
      bgGradient: 'linear-gradient(135deg, #007bff 0%, #0056b3 100%)',
    },
    {
      title: 'Resueltos',
      value: stats.resueltos,
      icon: '✅',
      color: '#28a745',
      bgGradient: 'linear-gradient(135deg, #28a745 0%, #20c997 100%)',
    },
    {
      title: 'Cerrados',
      value: stats.cerrados,
      icon: '🔒',
      color: '#6c757d',
      bgGradient: 'linear-gradient(135deg, #6c757d 0%, #5a6268 100%)',
    },
  ];

  return (
    <div className="stats-grid">
      {cardData.map((card, index) => (
        <div key={index} className="stat-card">
          <div className="stat-card-content">
            <div className="stat-icon" style={{ background: card.bgGradient }}>
              {card.icon}
            </div>
            <div className="stat-info">
              <h3 className="stat-value">{card.value}</h3>
              <p className="stat-title">{card.title}</p>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
};

