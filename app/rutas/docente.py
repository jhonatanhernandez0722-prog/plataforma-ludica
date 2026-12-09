"""Rutas de la API del docente: ingreso, salida y reporte de progreso."""

from fastapi import APIRouter, HTTPException, Request, Response, status

from app.esquemas import DocenteSalida, FilaReporte, IngresoDocenteEntrada
from app.rutas.dependencias import DocenteActual, SesionDep
from app.servicios import docentes as servicio
from app.servicios import reporte as servicio_reporte

router = APIRouter(prefix="/api/docente", tags=["Docente"])
router_reporte = APIRouter(prefix="/api", tags=["Docente"])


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


@router_reporte.get("/reporte", response_model=list[FilaReporte])
def reporte(docente: DocenteActual, sesion: SesionDep, alias: str | None = None):
    """Progreso de cada niño, ordenado por alias. alias filtra sin distinguir mayúsculas."""
    return servicio_reporte.reporte_de_progreso(sesion, alias)
