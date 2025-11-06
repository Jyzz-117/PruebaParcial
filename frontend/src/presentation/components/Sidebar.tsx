import React from 'react';

interface SidebarProps {
  activeView: string;
  onViewChange: (view: string) => void;
}

export const Sidebar: React.FC<SidebarProps> = ({ activeView, onViewChange }) => {
  return (
    <aside className="sidebar">
      <div className="sidebar-header">
        <h2>🎫 HelpDeskPro</h2>
        <p className="sidebar-subtitle">Dashboard</p>
      </div>
      
      <nav className="sidebar-nav">
        <button
          className={`nav-item ${activeView === 'dashboard' ? 'active' : ''}`}
          onClick={() => onViewChange('dashboard')}
        >
          <span className="nav-icon">📊</span>
          <span>Dashboard</span>
        </button>
        <button
          className={`nav-item ${activeView === 'tickets' ? 'active' : ''}`}
          onClick={() => onViewChange('tickets')}
        >
          <span className="nav-icon">🎫</span>
          <span>Todos los Tickets</span>
        </button>
        <button
          className={`nav-item ${activeView === 'abiertos' ? 'active' : ''}`}
          onClick={() => onViewChange('abiertos')}
        >
          <span className="nav-icon">🔓</span>
          <span>Tickets Abiertos</span>
        </button>
        <button
          className={`nav-item ${activeView === 'en-proceso' ? 'active' : ''}`}
          onClick={() => onViewChange('en-proceso')}
        >
          <span className="nav-icon">⚙️</span>
          <span>En Proceso</span>
        </button>
        <button
          className={`nav-item ${activeView === 'resueltos' ? 'active' : ''}`}
          onClick={() => onViewChange('resueltos')}
        >
          <span className="nav-icon">✅</span>
          <span>Resueltos</span>
        </button>
      </nav>

      <div className="sidebar-footer">
        <p className="version">v1.0.0</p>
      </div>
    </aside>
  );
};

