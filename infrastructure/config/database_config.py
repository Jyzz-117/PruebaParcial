import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class DatabaseConfig:
    """Configuración de la base de datos PostgreSQL"""
    host: str
    port: int
    database: str
    user: str
    password: str

    @classmethod
    def from_env(cls) -> "DatabaseConfig":
        """Crea la configuración desde variables de entorno"""
        return cls(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "5432")),
            database=os.getenv("DB_NAME", "helpdeskpro"),
            user=os.getenv("DB_USER", "postgres"),
            password=os.getenv("DB_PASSWORD", "postgres")
        )

    @classmethod
    def default(cls) -> "DatabaseConfig":
        """Crea una configuración por defecto"""
        return cls(
            host="localhost",
            port=5432,
            database="helpdeskpro",
            user="postgres",
            password="postgres"
        )

