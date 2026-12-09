"""Servicio del juego: preguntas sin respuestas, revisión de respuestas e intentos (historia H4).

La revisión de cada respuesta se hace aquí, en el servidor, para que el navegador nunca reciba
la respuesta correcta antes de que el niño responda.
"""

from sqlmodel import Session, select

from app.esquemas import (
    ActividadJuego,
    IntentoEntrada,
    IntentoSalida,
    PreguntaJuego,
    RevisionSalida,
)
from app.modelos import Actividad, Intento, Pregunta
from app.servicios.fechas import ahora_colombia


def actividades_en_orden(sesion: Session) -> list[Actividad]:
    """Actividades ordenadas por su campo orden, para la lista de la pantalla de juego."""
    return list(sesion.exec(select(Actividad).order_by(Actividad.orden, Actividad.id)).all())


def obtener_actividad(sesion: Session, actividad_id: int) -> Actividad | None:
    return sesion.get(Actividad, actividad_id)


def actividad_para_jugar(sesion: Session, actividad_id: int) -> ActividadJuego | None:
    """La actividad con cada pregunta armada solo con id, enunciado y opciones."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id).order_by(Pregunta.id)
    ).all()
    return ActividadJuego(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        preguntas=[
            PreguntaJuego(id=p.id, enunciado=p.enunciado, opciones=p.opciones) for p in preguntas
        ],
    )


def revisar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> RevisionSalida | None:
    """Indica si la respuesta es correcta. None si la pregunta no es de esa actividad."""
    pregunta = sesion.get(Pregunta, pregunta_id)
    if pregunta is None or pregunta.actividad_id != actividad_id:
        return None
    return RevisionSalida(
        correcta=respuesta.strip() == pregunta.respuesta_correcta,
        respuesta_correcta=pregunta.respuesta_correcta,
    )


def porcentaje(aciertos: int, total: int) -> int:
    """Porcentaje de aciertos redondeado a entero."""
    return round(aciertos * 100 / total)


def registrar_intento(sesion: Session, nino_id: int, datos: IntentoEntrada) -> IntentoSalida | None:
    """Guarda el intento con la hora de Colombia. None si la actividad no existe."""
    if sesion.get(Actividad, datos.actividad_id) is None:
        return None
    intento = Intento(
        nino_id=nino_id,
        actividad_id=datos.actividad_id,
        aciertos=datos.aciertos,
        total=datos.total,
        duracion_segundos=datos.duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    return IntentoSalida(
        id=intento.id,
        actividad_id=intento.actividad_id,
        aciertos=intento.aciertos,
        total=intento.total,
        porcentaje=porcentaje(intento.aciertos, intento.total),
        fecha=intento.fecha,
    )
