"""Rutas de la API de actividades. Reciben la petición, llaman al servicio y responden."""

from fastapi import APIRouter, HTTPException, Response, status

from app.esquemas import ActividadEntrada, ActividadSalida
from app.rutas.dependencias import DocenteActual, SesionDep
from app.servicios import actividades as servicio

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])

NO_EXISTE = "La actividad no existe."


@router.get("", response_model=list[ActividadSalida])
def listar_actividades(sesion: SesionDep):
    """Lista las actividades ordenadas por su campo orden, con sus preguntas."""
    return servicio.listar_actividades(sesion)


@router.post("", response_model=ActividadSalida, status_code=status.HTTP_201_CREATED)
def crear_actividad(datos: ActividadEntrada, docente: DocenteActual, sesion: SesionDep):
    """Crea una actividad con al menos 5 preguntas de 3 o 4 opciones. Requiere el docente."""
    return servicio.crear_actividad(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadSalida)
def consultar_actividad(actividad_id: int, sesion: SesionDep):
    """Devuelve una actividad con sus preguntas."""
    actividad = servicio.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NO_EXISTE)
    return actividad


@router.put("/{actividad_id}", response_model=ActividadSalida)
def actualizar_actividad(
    actividad_id: int,
    datos: ActividadEntrada,
    docente: DocenteActual,
    sesion: SesionDep,
):
    """Reemplaza título, descripción, orden y preguntas de una actividad. Requiere el docente."""
    actividad = servicio.actualizar_actividad(sesion, actividad_id, datos)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NO_EXISTE)
    return actividad


@router.delete("/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_actividad(actividad_id: int, docente: DocenteActual, sesion: SesionDep):
    """Elimina una actividad y sus preguntas. Requiere el docente."""
    if not servicio.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NO_EXISTE)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
