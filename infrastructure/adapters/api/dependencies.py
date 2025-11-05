import os
from infrastructure.adapters.database.in_memory_ticket_repository import InMemoryTicketRepository
from infrastructure.adapters.database.postgresql_ticket_repository import PostgreSQLTicketRepository
from infrastructure.config.database_config import DatabaseConfig
from domain.services.ticket_service import TicketService
from domain.ports.ticket_repository import TicketRepository


def get_ticket_repository() -> TicketRepository:
    """
    Factory para obtener el repositorio (singleton).
    Usa PostgreSQL si está configurado, sino usa memoria.
    """
    # Verificar si se debe usar PostgreSQL o memoria
    use_postgresql = os.getenv("USE_POSTGRESQL", "false").lower() == "true"
    
    print(f"🔍 USE_POSTGRESQL = {use_postgresql}")
    print(f"🔍 DB_HOST = {os.getenv('DB_HOST', 'NO CONFIGURADO')}")
    print(f"🔍 DB_NAME = {os.getenv('DB_NAME', 'NO CONFIGURADO')}")
    
    if use_postgresql:
        try:
            db_config = DatabaseConfig.from_env()
            print(f"✅ Intentando conectar a PostgreSQL: {db_config.host}:{db_config.port}/{db_config.database}")
            repository = PostgreSQLTicketRepository(db_config)
            print("✅ Repositorio PostgreSQL creado exitosamente")
            return repository
        except Exception as e:
            print(f"❌ Error al conectar a PostgreSQL: {e}")
            print("⚠️ Usando repositorio en memoria como fallback")
            import traceback
            traceback.print_exc()
            return InMemoryTicketRepository()
    else:
        # Usar repositorio en memoria por defecto
        print("⚠️ Usando repositorio en memoria (USE_POSTGRESQL=false)")
        return InMemoryTicketRepository()


# Variable global para almacenar el repositorio (singleton)
_repository_instance = None
_service_instance = None


def get_ticket_service() -> TicketService:
    """
    Factory para obtener el servicio de tickets con inyección de dependencias.
    Usa una variable global para mantener una única instancia (singleton).
    """
    global _repository_instance, _service_instance
    
    if _repository_instance is None:
        _repository_instance = get_ticket_repository()
    
    if _service_instance is None:
        _service_instance = TicketService(_repository_instance)
    
    return _service_instance

