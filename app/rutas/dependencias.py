"""Dependencias compartidas por las rutas: sesión de base de datos, niño y docente."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Docente, Nino
from app.servicios import docentes as servicio_docentes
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


def docente_actual(request: Request, sesion: SesionDep) -> Docente:
    """Devuelve el docente guardado en la sesión, o responde 401 si no hay ninguno."""
    docente_id = request.session.get("docente_id")
    docente = (
        servicio_docentes.obtener_docente(sesion, docente_id) if docente_id is not None else None
    )
    if docente is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Se requiere el ingreso del docente."
        )
    return docente


DocenteActual = Annotated[Docente, Depends(docente_actual)]
