"""Servicio de actividades: crear, listar, consultar, actualizar y eliminar (historia H1).

Aquí están todas las consultas a la base de datos; las rutas solo llaman a estas funciones.
"""

from sqlmodel import Session, select

from app.esquemas import ActividadEntrada, ActividadSalida, PreguntaEntrada, PreguntaSalida
from app.modelos import Actividad, Pregunta


def _preguntas_de(sesion: Session, actividad_id: int) -> list[Pregunta]:
    consulta = (
        select(Pregunta).where(Pregunta.actividad_id == actividad_id).order_by(Pregunta.id)
    )
    return list(sesion.exec(consulta).all())


def _a_salida(actividad: Actividad, preguntas: list[Pregunta]) -> ActividadSalida:
    return ActividadSalida(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        orden=actividad.orden,
        preguntas=[
            PreguntaSalida(
                id=pregunta.id,
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
                respuesta_correcta=pregunta.respuesta_correcta,
            )
            for pregunta in preguntas
        ],
    )


def _agregar_preguntas(
    sesion: Session, actividad_id: int, preguntas: list[PreguntaEntrada]
) -> None:
    for pregunta in preguntas:
        sesion.add(
            Pregunta(
                enunciado=pregunta.enunciado,
                opciones=list(pregunta.opciones),
                respuesta_correcta=pregunta.respuesta_correcta,
                actividad_id=actividad_id,
            )
        )


def listar_actividades(sesion: Session) -> list[ActividadSalida]:
    """Devuelve las actividades ordenadas por su campo orden, cada una con sus preguntas."""
    actividades = sesion.exec(select(Actividad).order_by(Actividad.orden, Actividad.id)).all()
    return [_a_salida(actividad, _preguntas_de(sesion, actividad.id)) for actividad in actividades]


def obtener_actividad(sesion: Session, actividad_id: int) -> ActividadSalida | None:
    """Devuelve la actividad con sus preguntas, o None si no existe."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    return _a_salida(actividad, _preguntas_de(sesion, actividad_id))


def crear_actividad(sesion: Session, datos: ActividadEntrada) -> ActividadSalida:
    """Guarda la actividad y sus preguntas en una sola transacción."""
    actividad = Actividad(titulo=datos.titulo, descripcion=datos.descripcion, orden=datos.orden)
    sesion.add(actividad)
    sesion.flush()  # Asigna el id de la actividad sin confirmar todavía.
    _agregar_preguntas(sesion, actividad.id, datos.preguntas)
    sesion.commit()
    sesion.refresh(actividad)
    return _a_salida(actividad, _preguntas_de(sesion, actividad.id))


def actualizar_actividad(
    sesion: Session, actividad_id: int, datos: ActividadEntrada
) -> ActividadSalida | None:
    """Reemplaza título, descripción, orden y preguntas. Devuelve None si no existe."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden
    for pregunta in _preguntas_de(sesion, actividad_id):
        sesion.delete(pregunta)
    _agregar_preguntas(sesion, actividad_id, datos.preguntas)
    sesion.add(actividad)
    sesion.commit()
    sesion.refresh(actividad)
    return _a_salida(actividad, _preguntas_de(sesion, actividad_id))


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    """Elimina la actividad y sus preguntas. Devuelve False si no existe."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return False
    for pregunta in _preguntas_de(sesion, actividad_id):
        sesion.delete(pregunta)
    sesion.delete(actividad)
    sesion.commit()
    return True
