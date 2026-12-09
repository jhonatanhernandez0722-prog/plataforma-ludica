"""Servicio del reporte de progreso del docente (historia H6).

Resume los intentos de cada niño: cuántos hizo, en cuántas actividades distintas y cuánto
tiempo jugó. La API entrega los segundos; la página los muestra en minutos.
"""

import csv
import io

from sqlmodel import Session, select

from app.esquemas import FilaReporte
from app.modelos import Intento, Nino


def reporte_de_progreso(sesion: Session, alias: str | None = None) -> list[FilaReporte]:
    """Una fila por niño, ordenada por alias. alias filtra sin distinguir mayúsculas."""
    ninos = sesion.exec(select(Nino).order_by(Nino.alias, Nino.id)).all()
    if alias:
        buscado = alias.strip().lower()
        ninos = [nino for nino in ninos if buscado in nino.alias.lower()]

    filas = []
    for nino in ninos:
        intentos = sesion.exec(select(Intento).where(Intento.nino_id == nino.id)).all()
        filas.append(
            FilaReporte(
                nino_id=nino.id,
                alias=nino.alias,
                avatar=nino.avatar,
                intentos=len(intentos),
                actividades_completadas=len({intento.actividad_id for intento in intentos}),
                tiempo_juego_segundos=sum(intento.duracion_segundos for intento in intentos),
            )
        )
    return filas


COLUMNAS_CSV = ["alias", "intentos", "actividades_completadas", "minutos_de_juego"]


def reporte_en_csv(filas: list[FilaReporte]) -> str:
    """El reporte en CSV, separado por comas, con el tiempo de juego en minutos con un decimal."""
    salida = io.StringIO()
    escritor = csv.writer(salida)
    escritor.writerow(COLUMNAS_CSV)
    for fila in filas:
        minutos = f"{fila.tiempo_juego_segundos / 60:.1f}"
        escritor.writerow([fila.alias, fila.intentos, fila.actividades_completadas, minutos])
    return salida.getvalue()
