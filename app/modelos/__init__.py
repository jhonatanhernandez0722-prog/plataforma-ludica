"""Modelos de datos del MVP con SQLModel, según el contrato de datos del taller 8.

Cada clase con table=True es una tabla. Los nombres no llevan tildes ni ñ.
"""

from datetime import datetime

from sqlalchemy import JSON, Column, DateTime
from sqlmodel import Field, SQLModel

from app.servicios.fechas import ahora_colombia


class Clase(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    codigo: str = Field(max_length=6, unique=True, index=True)


class Nino(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    alias: str
    avatar: str
    clase_id: int = Field(foreign_key="clase.id")


class Actividad(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    descripcion: str = ""
    orden: int


class Pregunta(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    enunciado: str
    opciones: list[str] = Field(default_factory=list, sa_column=Column(JSON))
    respuesta_correcta: str
    actividad_id: int = Field(foreign_key="actividad.id")


class Docente(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    usuario: str = Field(unique=True, index=True)
    hash_contrasena: str


class Intento(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nino_id: int = Field(foreign_key="nino.id")
    actividad_id: int = Field(foreign_key="actividad.id")
    aciertos: int
    total: int
    duracion_segundos: int
    # Hora de Colombia sin zona horaria. La columna se declara aparte porque SQLModel
    # rechaza las fechas sin zona en una columna declarada de otra forma.
    fecha: datetime = Field(default_factory=ahora_colombia, sa_column=Column(DateTime))
