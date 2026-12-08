"""Conexión con la base de datos: motor, creación de tablas y sesión por petición."""

import os
from collections.abc import Iterator

from sqlmodel import Session, SQLModel, create_engine

from app import modelos  # noqa: F401  Registra las tablas antes de crearlas.

URL_BASE_DATOS = os.getenv("DATABASE_URL", "sqlite:///./plataforma.db")

# SQLite no permite por defecto usar la conexión desde otro hilo, y FastAPI lo hace.
argumentos = {"check_same_thread": False} if URL_BASE_DATOS.startswith("sqlite") else {}

motor = create_engine(URL_BASE_DATOS, connect_args=argumentos)


def crear_tablas() -> None:
    """Crea las tablas que todavía no existen. No modifica las que ya existen."""
    SQLModel.metadata.create_all(motor)


def obtener_sesion() -> Iterator[Session]:
    """Dependencia de FastAPI: abre una sesión por petición y la cierra al terminar."""
    with Session(motor) as sesion:
        yield sesion
