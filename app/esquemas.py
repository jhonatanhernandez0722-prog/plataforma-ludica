"""Esquemas de Pydantic de la API de actividades.

Las reglas del contrato se declaran aquí; FastAPI las valida antes de ejecutar la ruta
y responde 422 cuando los datos no las cumplen.
"""

from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints, model_validator

TextoNoVacio = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class PreguntaEntrada(BaseModel):
    enunciado: TextoNoVacio
    opciones: list[TextoNoVacio] = Field(min_length=3, max_length=4)
    respuesta_correcta: TextoNoVacio

    @model_validator(mode="after")
    def respuesta_entre_las_opciones(self) -> "PreguntaEntrada":
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones.")
        return self


class ActividadEntrada(BaseModel):
    titulo: TextoNoVacio
    descripcion: str = ""
    orden: int = Field(ge=1)
    preguntas: list[PreguntaEntrada] = Field(min_length=5)


class PreguntaSalida(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadSalida(BaseModel):
    id: int
    titulo: str
    descripcion: str
    orden: int
    preguntas: list[PreguntaSalida]


Avatar = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


class IngresoEntrada(BaseModel):
    codigo: TextoNoVacio
    nino_id: int
    avatar: Avatar


class NinoSalida(BaseModel):
    id: int
    alias: str
    avatar: str


class PreguntaJuego(BaseModel):
    """Pregunta tal como la ve el niño: sin la respuesta correcta."""

    id: int
    enunciado: str
    opciones: list[str]


class ActividadJuego(BaseModel):
    id: int
    titulo: str
    descripcion: str
    preguntas: list[PreguntaJuego]


class RespuestaEntrada(BaseModel):
    pregunta_id: int
    respuesta: str


class RevisionSalida(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoEntrada(BaseModel):
    actividad_id: int
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def aciertos_no_superan_el_total(self) -> "IntentoEntrada":
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden ser más que el total de preguntas.")
        return self


class IntentoSalida(BaseModel):
    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: int
    fecha: datetime


class IngresoDocenteEntrada(BaseModel):
    usuario: str
    contrasena: str


class DocenteSalida(BaseModel):
    usuario: str


class FilaReporte(BaseModel):
    nino_id: int
    alias: str
    avatar: str
    intentos: int
    actividades_completadas: int
    tiempo_juego_segundos: int
