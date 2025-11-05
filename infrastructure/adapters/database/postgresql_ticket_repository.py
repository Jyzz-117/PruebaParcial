from typing import List, Optional
import psycopg2
from psycopg2.extras import RealDictCursor
from psycopg2 import pool
from domain.models.ticket import Ticket, Priority, Status
from domain.ports.ticket_repository import TicketRepository
from infrastructure.config.database_config import DatabaseConfig


class PostgreSQLTicketRepository(TicketRepository):
    """Adaptador de repositorio para PostgreSQL"""

    def __init__(self, db_config: DatabaseConfig):
        """Inicializa el repositorio con configuración de base de datos"""
        self._config = db_config
        self._connection_pool = None
        self._initialize_pool()

    def _initialize_pool(self):
        """Inicializa el pool de conexiones"""
        try:
            self._connection_pool = psycopg2.pool.SimpleConnectionPool(
                1,  # min connections
                10,  # max connections
                host=self._config.host,
                port=self._config.port,
                database=self._config.database,
                user=self._config.user,
                password=self._config.password
            )
            if self._connection_pool:
                print("✅ Pool de conexiones a PostgreSQL creado exitosamente")
        except (Exception, psycopg2.Error) as error:
            print(f"❌ Error al crear el pool de conexiones: {error}")
            raise

    def _get_connection(self):
        """Obtiene una conexión del pool"""
        if self._connection_pool:
            return self._connection_pool.getconn()
        else:
            raise Exception("Pool de conexiones no inicializado")

    def _return_connection(self, connection):
        """Devuelve una conexión al pool"""
        if self._connection_pool:
            self._connection_pool.putconn(connection)

    def _row_to_ticket(self, row: dict) -> Ticket:
        """Convierte una fila de la BD a un objeto Ticket"""
        return Ticket(
            id=row['id'],
            usuario=row['usuario'],
            descripcion=row['descripcion'],
            prioridad=Priority(row['prioridad']),
            estado=Status(row['estado']),
            tecnico_asignado=row.get('tecnico_asignado'),
            fecha_creacion=row['fecha_creacion'],
            fecha_actualizacion=row['fecha_actualizacion']
        )

    def crear(self, ticket: Ticket) -> Ticket:
        """Crea un nuevo ticket en la base de datos"""
        connection = None
        try:
            connection = self._get_connection()
            cursor = connection.cursor(cursor_factory=RealDictCursor)

            query = """
                INSERT INTO tickets (usuario, descripcion, prioridad, estado, tecnico_asignado, fecha_creacion, fecha_actualizacion)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING id, usuario, descripcion, prioridad, estado, tecnico_asignado, fecha_creacion, fecha_actualizacion
            """
            cursor.execute(query, (
                ticket.usuario,
                ticket.descripcion,
                ticket.prioridad.value,
                ticket.estado.value,
                ticket.tecnico_asignado,
                ticket.fecha_creacion,
                ticket.fecha_actualizacion
            ))

            row = cursor.fetchone()
            connection.commit()
            return self._row_to_ticket(row)

        except (Exception, psycopg2.Error) as error:
            if connection:
                connection.rollback()
            print(f"Error al crear ticket: {error}")
            raise
        finally:
            if connection:
                cursor.close()
                self._return_connection(connection)

    def obtener_por_id(self, ticket_id: int) -> Optional[Ticket]:
        """Obtiene un ticket por su ID"""
        connection = None
        try:
            connection = self._get_connection()
            cursor = connection.cursor(cursor_factory=RealDictCursor)

            query = """
                SELECT id, usuario, descripcion, prioridad, estado, tecnico_asignado, fecha_creacion, fecha_actualizacion
                FROM tickets
                WHERE id = %s
            """
            cursor.execute(query, (ticket_id,))
            row = cursor.fetchone()

            if row:
                return self._row_to_ticket(row)
            return None

        except (Exception, psycopg2.Error) as error:
            print(f"Error al obtener ticket por ID: {error}")
            raise
        finally:
            if connection:
                cursor.close()
                self._return_connection(connection)

    def obtener_todos(self) -> List[Ticket]:
        """Obtiene todos los tickets"""
        connection = None
        try:
            connection = self._get_connection()
            cursor = connection.cursor(cursor_factory=RealDictCursor)

            query = """
                SELECT id, usuario, descripcion, prioridad, estado, tecnico_asignado, fecha_creacion, fecha_actualizacion
                FROM tickets
                ORDER BY fecha_creacion DESC
            """
            cursor.execute(query)
            rows = cursor.fetchall()

            return [self._row_to_ticket(row) for row in rows]

        except (Exception, psycopg2.Error) as error:
            print(f"Error al obtener todos los tickets: {error}")
            raise
        finally:
            if connection:
                cursor.close()
                self._return_connection(connection)

    def actualizar(self, ticket: Ticket) -> Ticket:
        """Actualiza un ticket existente"""
        connection = None
        try:
            connection = self._get_connection()
            cursor = connection.cursor(cursor_factory=RealDictCursor)

            query = """
                UPDATE tickets
                SET usuario = %s, descripcion = %s, prioridad = %s, estado = %s, 
                    tecnico_asignado = %s, fecha_actualizacion = %s
                WHERE id = %s
                RETURNING id, usuario, descripcion, prioridad, estado, tecnico_asignado, fecha_creacion, fecha_actualizacion
            """
            cursor.execute(query, (
                ticket.usuario,
                ticket.descripcion,
                ticket.prioridad.value,
                ticket.estado.value,
                ticket.tecnico_asignado,
                ticket.fecha_actualizacion,
                ticket.id
            ))

            row = cursor.fetchone()
            if not row:
                raise ValueError(f"Ticket con ID {ticket.id} no encontrado")

            connection.commit()
            return self._row_to_ticket(row)

        except (Exception, psycopg2.Error) as error:
            if connection:
                connection.rollback()
            print(f"Error al actualizar ticket: {error}")
            raise
        finally:
            if connection:
                cursor.close()
                self._return_connection(connection)

    def eliminar(self, ticket_id: int) -> bool:
        """Elimina un ticket"""
        connection = None
        try:
            connection = self._get_connection()
            cursor = connection.cursor()

            query = "DELETE FROM tickets WHERE id = %s"
            cursor.execute(query, (ticket_id,))
            connection.commit()

            return cursor.rowcount > 0

        except (Exception, psycopg2.Error) as error:
            if connection:
                connection.rollback()
            print(f"Error al eliminar ticket: {error}")
            raise
        finally:
            if connection:
                cursor.close()
                self._return_connection(connection)

    def filtrar_por_prioridad(self, prioridad: Priority) -> List[Ticket]:
        """Filtra tickets por prioridad"""
        connection = None
        try:
            connection = self._get_connection()
            cursor = connection.cursor(cursor_factory=RealDictCursor)

            query = """
                SELECT id, usuario, descripcion, prioridad, estado, tecnico_asignado, fecha_creacion, fecha_actualizacion
                FROM tickets
                WHERE prioridad = %s
                ORDER BY fecha_creacion DESC
            """
            cursor.execute(query, (prioridad.value,))
            rows = cursor.fetchall()

            return [self._row_to_ticket(row) for row in rows]

        except (Exception, psycopg2.Error) as error:
            print(f"Error al filtrar por prioridad: {error}")
            raise
        finally:
            if connection:
                cursor.close()
                self._return_connection(connection)

    def filtrar_por_estado(self, estado: Status) -> List[Ticket]:
        """Filtra tickets por estado"""
        connection = None
        try:
            connection = self._get_connection()
            cursor = connection.cursor(cursor_factory=RealDictCursor)

            query = """
                SELECT id, usuario, descripcion, prioridad, estado, tecnico_asignado, fecha_creacion, fecha_actualizacion
                FROM tickets
                WHERE estado = %s
                ORDER BY fecha_creacion DESC
            """
            cursor.execute(query, (estado.value,))
            rows = cursor.fetchall()

            return [self._row_to_ticket(row) for row in rows]

        except (Exception, psycopg2.Error) as error:
            print(f"Error al filtrar por estado: {error}")
            raise
        finally:
            if connection:
                cursor.close()
                self._return_connection(connection)

    def filtrar_por_tecnico(self, tecnico: str) -> List[Ticket]:
        """Filtra tickets por técnico asignado"""
        connection = None
        try:
            connection = self._get_connection()
            cursor = connection.cursor(cursor_factory=RealDictCursor)

            query = """
                SELECT id, usuario, descripcion, prioridad, estado, tecnico_asignado, fecha_creacion, fecha_actualizacion
                FROM tickets
                WHERE LOWER(tecnico_asignado) = LOWER(%s)
                ORDER BY fecha_creacion DESC
            """
            cursor.execute(query, (tecnico,))
            rows = cursor.fetchall()

            return [self._row_to_ticket(row) for row in rows]

        except (Exception, psycopg2.Error) as error:
            print(f"Error al filtrar por técnico: {error}")
            raise
        finally:
            if connection:
                cursor.close()
                self._return_connection(connection)

    def close(self):
        """Cierra el pool de conexiones"""
        if self._connection_pool:
            self._connection_pool.closeall()
            print("Pool de conexiones cerrado")

