"""Servicio de niños: clases, lista de alias y entrada con avatar (historia de entrada).

Aquí están las consultas a la base de datos; las rutas solo llaman a estas funciones.
"""

from sqlmodel import Session, select

from app.modelos import Clase, Nino

AVATARES = ["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


def buscar_clase(sesion: Session, codigo: str) -> Clase | None:
    """Devuelve la clase con ese código, o None si no existe."""
    return sesion.exec(select(Clase).where(Clase.codigo == codigo.upper())).first()


def ninos_de_clase(sesion: Session, codigo: str) -> list[Nino] | None:
    """Niños de la clase ordenados por id, o None si la clase no existe."""
    clase = buscar_clase(sesion, codigo)
    if clase is None:
        return None
    consulta = select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
    return list(sesion.exec(consulta).all())


def obtener_nino(sesion: Session, nino_id: int) -> Nino | None:
    """Devuelve el niño con ese id, o None si no existe."""
    return sesion.get(Nino, nino_id)


def ingresar(sesion: Session, codigo: str, nino_id: int, avatar: str) -> Nino | None:
    """Guarda el avatar elegido. Devuelve None si la clase no existe o el niño no es de ella."""
    clase = buscar_clase(sesion, codigo)
    nino = sesion.get(Nino, nino_id)
    if clase is None or nino is None or nino.clase_id != clase.id:
        return None
    nino.avatar = avatar
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return nino
