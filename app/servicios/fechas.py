"""Fechas en hora de Colombia, que no tiene horario de verano (UTC-5 todo el año)."""

from datetime import date, datetime, timedelta, timezone

ZONA_COLOMBIA = timezone(timedelta(hours=-5))


def ahora_colombia() -> datetime:
    """Fecha y hora actual de Colombia, sin zona horaria, para guardarla en la base de datos."""
    return datetime.now(ZONA_COLOMBIA).replace(tzinfo=None)


def hoy_colombia() -> date:
    """Fecha de hoy en Colombia."""
    return ahora_colombia().date()
