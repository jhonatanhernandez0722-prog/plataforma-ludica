"""Servicio del docente: creación y autenticación con contraseña guardada como hash."""

from sqlmodel import Session, select

from app.modelos import Docente
from app.servicios.seguridad import generar_hash, verificar_contrasena


def crear_docente(sesion: Session, usuario: str, contrasena: str) -> Docente:
    """Guarda el docente con el hash de su contraseña, nunca con la contraseña."""
    docente = Docente(usuario=usuario, hash_contrasena=generar_hash(contrasena))
    sesion.add(docente)
    sesion.commit()
    sesion.refresh(docente)
    return docente


def autenticar(sesion: Session, usuario: str, contrasena: str) -> Docente | None:
    """Devuelve el docente si el usuario y la contraseña son correctos, o None."""
    docente = sesion.exec(select(Docente).where(Docente.usuario == usuario)).first()
    if docente is None or not verificar_contrasena(contrasena, docente.hash_contrasena):
        return None
    return docente


def obtener_docente(sesion: Session, docente_id: int) -> Docente | None:
    return sesion.get(Docente, docente_id)


def hay_docentes(sesion: Session) -> bool:
    return sesion.exec(select(Docente)).first() is not None
