"""Rutas de la API de actividades. Reciben la petición, llaman al servicio y responden."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.esquemas import ActividadEntrada, ActividadSalida
from app.servicios import actividades as servicio

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])

SesionDependencia = Annotated[Session, Depends(obtener_sesion)]

NO_EXISTE = "La actividad no existe."


@router.get("", response_model=list[ActividadSalida])
def listar_actividades(sesion: SesionDependencia):
    """Lista las actividades ordenadas por su campo orden, con sus preguntas."""
    return servicio.listar_actividades(sesion)


@router.post("", response_model=ActividadSalida, status_code=status.HTTP_201_CREATED)
def crear_actividad(datos: ActividadEntrada, sesion: SesionDependencia):
    """Crea una actividad con al menos 5 preguntas de 3 o 4 opciones."""
    return servicio.crear_actividad(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadSalida)
def consultar_actividad(actividad_id: int, sesion: SesionDependencia):
    """Devuelve una actividad con sus preguntas."""
    actividad = servicio.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NO_EXISTE)
    return actividad


@router.put("/{actividad_id}", response_model=ActividadSalida)
def actualizar_actividad(actividad_id: int, datos: ActividadEntrada, sesion: SesionDependencia):
    """Reemplaza el título, la descripción, el orden y las preguntas de una actividad."""
    actividad = servicio.actualizar_actividad(sesion, actividad_id, datos)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NO_EXISTE)
    return actividad


@router.delete("/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_actividad(actividad_id: int, sesion: SesionDependencia):
    """Elimina una actividad y sus preguntas."""
    if not servicio.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NO_EXISTE)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
