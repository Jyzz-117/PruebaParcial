-- Script SQL para crear la base de datos y tabla de tickets

-- Crear la base de datos (ejecutar como superusuario)
-- CREATE DATABASE helpdeskpro;

-- Conectarse a la base de datos
-- \c helpdeskpro;

-- Crear la tabla de tickets
CREATE TABLE IF NOT EXISTS tickets (
    id SERIAL PRIMARY KEY,
    usuario VARCHAR(255) NOT NULL,
    descripcion TEXT NOT NULL,
    prioridad VARCHAR(50) NOT NULL CHECK (prioridad IN ('baja', 'media', 'alta', 'critica')),
    estado VARCHAR(50) NOT NULL CHECK (estado IN ('abierto', 'en_proceso', 'resuelto', 'cerrado')),
    tecnico_asignado VARCHAR(255),
    fecha_creacion TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Crear índices para mejorar el rendimiento
CREATE INDEX IF NOT EXISTS idx_tickets_prioridad ON tickets(prioridad);
CREATE INDEX IF NOT EXISTS idx_tickets_estado ON tickets(estado);
CREATE INDEX IF NOT EXISTS idx_tickets_tecnico ON tickets(tecnico_asignado);
CREATE INDEX IF NOT EXISTS idx_tickets_fecha_creacion ON tickets(fecha_creacion);

-- Crear trigger para actualizar fecha_actualizacion automáticamente
CREATE OR REPLACE FUNCTION update_fecha_actualizacion()
RETURNS TRIGGER AS $$
BEGIN
    NEW.fecha_actualizacion = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_update_fecha_actualizacion
    BEFORE UPDATE ON tickets
    FOR EACH ROW
    EXECUTE FUNCTION update_fecha_actualizacion();

-- Comentarios en las columnas
COMMENT ON TABLE tickets IS 'Tabla principal para almacenar tickets de soporte';
COMMENT ON COLUMN tickets.id IS 'Identificador único del ticket (autoincremental)';
COMMENT ON COLUMN tickets.usuario IS 'Nombre del usuario que reporta el problema';
COMMENT ON COLUMN tickets.descripcion IS 'Descripción detallada del problema';
COMMENT ON COLUMN tickets.prioridad IS 'Nivel de prioridad: baja, media, alta, critica';
COMMENT ON COLUMN tickets.estado IS 'Estado actual: abierto, en_proceso, resuelto, cerrado';
COMMENT ON COLUMN tickets.tecnico_asignado IS 'Nombre del técnico asignado al ticket';
COMMENT ON COLUMN tickets.fecha_creacion IS 'Fecha y hora de creación del ticket';
COMMENT ON COLUMN tickets.fecha_actualizacion IS 'Fecha y hora de última actualización';

