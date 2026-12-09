"""Regla de la mecánica Racha diaria (historia H5), con los nombres de specs/contrato-mecanica.md.

La racha se calcula a partir de la fecha de los intentos, guardada en hora de Colombia.
Los valores vienen de la sección Regla de la mecánica de specs/respuestas-cliente.md.
Este módulo no depende de FastAPI: recibe la sesión de base de datos y el id del niño.
"""

from datetime import date, timedelta

from sqlmodel import Session, select

from app.modelos import Intento
from app.servicios.fechas import hoy_colombia

PUNTOS_BASE = 10
PUNTOS_POR_DIA_DE_RACHA = 5
MAXIMO_PUNTOS_EXTRA = 25


def puntos_del_dia(dia_de_racha: int) -> int:
    """Puntos de un día según su posición en la racha: 10, 15, 20... hasta 35."""
    extra = PUNTOS_POR_DIA_DE_RACHA * (dia_de_racha - 1)
    return PUNTOS_BASE + min(extra, MAXIMO_PUNTOS_EXTRA)


def _dias_jugados(sesion: Session, nino_id: int) -> list[date]:
    """Días distintos en los que el niño registró al menos un intento, en orden."""
    fechas = sesion.exec(select(Intento.fecha).where(Intento.nino_id == nino_id)).all()
    return sorted({fecha.date() for fecha in fechas})


def estado_racha(sesion: Session, nino_id: int, hoy: date) -> dict:
    """Racha actual, racha más larga y puntos acumulados del niño a la fecha hoy."""
    racha = 0
    racha_mas_larga = 0
    puntos = 0
    dia_anterior = None
    for dia in _dias_jugados(sesion, nino_id):
        seguido = dia_anterior is not None and dia - dia_anterior == timedelta(days=1)
        racha = racha + 1 if seguido else 1
        puntos += puntos_del_dia(racha)
        racha_mas_larga = max(racha_mas_larga, racha)
        dia_anterior = dia

    # La racha sigue viva si el último día jugado es hoy o ayer.
    viva = dia_anterior is not None and hoy - dia_anterior <= timedelta(days=1)
    return {
        "racha_actual": racha if viva else 0,
        "racha_mas_larga": racha_mas_larga,
        "puntos": puntos,
    }


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """La racha se calcula con los intentos guardados, así que no hay nada que actualizar."""
    return None


def progreso(sesion: Session, nino_id: int) -> dict:
    """Estado de la racha con la fecha de hoy en Colombia."""
    return estado_racha(sesion, nino_id, hoy_colombia())


def resumen_para_docente(sesion: Session, nino_id: int) -> str:
    """Texto legible del estado de la racha, para la columna del reporte del docente."""
    estado = progreso(sesion, nino_id)
    return (
        f"Racha {estado['racha_actual']}, más larga {estado['racha_mas_larga']}, "
        f"{estado['puntos']} puntos"
    )
