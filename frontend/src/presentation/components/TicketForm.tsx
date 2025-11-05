import React, { useState } from 'react';
import { Priority, TicketCreate } from '@domain/models/Ticket';

interface TicketFormProps {
  onSubmit: (ticket: TicketCreate) => Promise<void>;
  onCancel?: () => void;
}

export const TicketForm: React.FC<TicketFormProps> = ({ onSubmit, onCancel }) => {
  const [formData, setFormData] = useState<TicketCreate>({
    usuario: '',
    descripcion: '',
    prioridad: Priority.MEDIA,
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setLoading(true);

    try {
      await onSubmit(formData);
      setFormData({ usuario: '', descripcion: '', prioridad: Priority.MEDIA });
    } catch (err: any) {
      setError(err.message || 'Error al crear el ticket');
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="ticket-form">
      <h2>Crear Nuevo Ticket</h2>
      
      {error && <div className="error-message">{error}</div>}

      <div className="form-group">
        <label htmlFor="usuario">Usuario:</label>
        <input
          type="text"
          id="usuario"
          value={formData.usuario}
          onChange={(e) => setFormData({ ...formData, usuario: e.target.value })}
          required
          placeholder="Nombre del usuario"
        />
      </div>

      <div className="form-group">
        <label htmlFor="descripcion">Descripción:</label>
        <textarea
          id="descripcion"
          value={formData.descripcion}
          onChange={(e) => setFormData({ ...formData, descripcion: e.target.value })}
          required
          rows={4}
          placeholder="Describe el problema..."
        />
      </div>

      <div className="form-group">
        <label htmlFor="prioridad">Prioridad:</label>
        <select
          id="prioridad"
          value={formData.prioridad}
          onChange={(e) => setFormData({ ...formData, prioridad: e.target.value as Priority })}
        >
          <option value={Priority.BAJA}>Baja</option>
          <option value={Priority.MEDIA}>Media</option>
          <option value={Priority.ALTA}>Alta</option>
          <option value={Priority.CRITICA}>Crítica</option>
        </select>
      </div>

      <div className="form-actions">
        <button type="submit" disabled={loading}>
          {loading ? 'Creando...' : 'Crear Ticket'}
        </button>
        {onCancel && (
          <button type="button" onClick={onCancel}>
            Cancelar
          </button>
        )}
      </div>
    </form>
  );
};


