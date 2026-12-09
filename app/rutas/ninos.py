"""Rutas de la API de la entrada del niño. Reciben la petición y llaman al servicio."""

from fastapi import APIRouter, HTTPException, Request, Response, status

from app.esquemas import IngresoEntrada, NinoSalida
from app.rutas.dependencias import NinoActual, SesionDep
from app.servicios import ninos as servicio

router = APIRouter(prefix="/api", tags=["Niños"])


@router.get("/clases/{codigo}/ninos", response_model=list[NinoSalida])
def listar_ninos(codigo: str, sesion: SesionDep):
    """Lista los niños de una clase, ordenados por id."""
    ninos = servicio.ninos_de_clase(sesion, codigo)
    if ninos is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="La clase no existe.")
    return ninos


@router.post("/ingreso", response_model=NinoSalida)
def ingresar(datos: IngresoEntrada, request: Request, sesion: SesionDep):
    """Guarda el avatar del niño y abre su sesión."""
    nino = servicio.ingresar(sesion, datos.codigo, datos.nino_id, datos.avatar)
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La clase no existe o el niño no pertenece a ella.",
        )
    request.session["nino_id"] = nino.id
    return nino


@router.get("/yo", response_model=NinoSalida)
def yo(nino: NinoActual):
    """Devuelve el niño de la sesión."""
    return nino


@router.post("/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request):
    """Cierra la sesión del niño."""
    request.session.pop("nino_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
