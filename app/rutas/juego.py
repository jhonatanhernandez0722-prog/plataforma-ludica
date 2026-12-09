"""Rutas de la API del juego. Reciben la petición, llaman al servicio y responden."""

from fastapi import APIRouter, HTTPException, status

from app.esquemas import (
    ActividadJuego,
    IntentoEntrada,
    IntentoSalida,
    RespuestaEntrada,
    RevisionSalida,
)
from app.rutas.dependencias import NinoActual, SesionDep
from app.servicios import juego as servicio
from app.servicios import mecanica

router = APIRouter(prefix="/api", tags=["Juego"])


@router.get("/actividades/{actividad_id}/jugar", response_model=ActividadJuego)
def jugar(actividad_id: int, nino: NinoActual, sesion: SesionDep):
    """Entrega la actividad con sus preguntas, sin la respuesta correcta."""
    actividad = servicio.actividad_para_jugar(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="La actividad no existe.")
    return actividad


@router.post("/actividades/{actividad_id}/respuestas", response_model=RevisionSalida)
def responder(actividad_id: int, datos: RespuestaEntrada, nino: NinoActual, sesion: SesionDep):
    """Indica si la respuesta es correcta y cuál era la correcta."""
    revision = servicio.revisar_respuesta(sesion, actividad_id, datos.pregunta_id, datos.respuesta)
    if revision is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La pregunta no pertenece a esa actividad.",
        )
    return revision


@router.post("/intentos", response_model=IntentoSalida, status_code=status.HTTP_201_CREATED)
def registrar_intento(datos: IntentoEntrada, nino: NinoActual, sesion: SesionDep):
    """Guarda el intento del niño de la sesión con la fecha de Colombia."""
    intento = servicio.registrar_intento(sesion, nino.id, datos)
    if intento is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="La actividad no existe.")
    mecanica.al_registrar_intento(sesion, nino.id)
    return intento


@router.get("/progreso")
def progreso(nino: NinoActual, sesion: SesionDep) -> dict:
    """Estado de la racha diaria del niño de la sesión."""
    return mecanica.progreso(sesion, nino.id)
