"""Dependencias compartidas por las rutas: sesión de base de datos y niño de la sesión."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Nino
from app.servicios import ninos as servicio_ninos

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def nino_actual(request: Request, sesion: SesionDep) -> Nino:
    """Devuelve el niño guardado en la sesión, o responde 401 si no hay ninguno."""
    nino_id = request.session.get("nino_id")
    nino = servicio_ninos.obtener_nino(sesion, nino_id) if nino_id is not None else None
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="No hay un niño en la sesión."
        )
    return nino


NinoActual = Annotated[Nino, Depends(nino_actual)]
