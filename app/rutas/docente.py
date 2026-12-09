"""Rutas de la API del docente: ingreso y salida."""

from fastapi import APIRouter, HTTPException, Request, Response, status

from app.esquemas import DocenteSalida, IngresoDocenteEntrada
from app.rutas.dependencias import SesionDep
from app.servicios import docentes as servicio

router = APIRouter(prefix="/api/docente", tags=["Docente"])


@router.post("/ingreso", response_model=DocenteSalida)
def ingresar(datos: IngresoDocenteEntrada, request: Request, sesion: SesionDep):
    """Abre la sesión del docente si el usuario y la contraseña son correctos."""
    docente = servicio.autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario o contraseña incorrectos."
        )
    request.session["docente_id"] = docente.id
    return docente


@router.post("/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request):
    """Cierra la sesión del docente."""
    request.session.pop("docente_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
