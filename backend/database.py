# backend/database.py
from typing import Generator
from sqlmodel import Session, SQLModel, create_engine
import config

# Configuración del motor de base de datos
engine = create_engine(
    config.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in config.DATABASE_URL else {}
)

def create_db_and_tables() -> None:
    """Crea las tablas en la base de datos si no existen."""
    SQLModel.metadata.create_all(engine)

def get_session() -> Generator[Session, None, None]:
    """Generador de sesiones para inyección de dependencias en FastAPI."""
    with Session(engine) as session:
        yield session