"""Pruebas de aceptación: mecánica Racha diaria (anexo A.5 de las respuestas del cliente).

Este archivo no se modifica. El código del proyecto debe hacer pasar todas las pruebas.
"""

from datetime import date, datetime, timedelta

import pytest
from sqlmodel import select

from app.modelos import Actividad, Intento, Nino
from app.servicios.mecanica import estado_racha, puntos_del_dia

HOY = date(2026, 11, 20)


def preparar(sesion):
    actividad_id = sesion.exec(select(Actividad)).one().id
    ninos = {n.alias: n.id for n in sesion.exec(select(Nino)).all()}
    return actividad_id, ninos


def jugar(sesion, nino_id, actividad_id, dias_atras, hora=10):
    dia = HOY - timedelta(days=dias_atras)
    sesion.add(
        Intento(
            nino_id=nino_id,
            actividad_id=actividad_id,
            aciertos=3,
            total=5,
            duracion_segundos=30,
            fecha=datetime(dia.year, dia.month, dia.day, hora, 0),
        )
    )
    sesion.commit()


@pytest.mark.parametrize("dia, puntos", [(1, 10), (2, 15), (3, 20), (5, 30), (6, 35), (10, 35)])
def test_puntos_del_dia(dia, puntos):
    assert puntos_del_dia(dia) == puntos


def test_sin_intentos(sesion, clase):
    _, ninos = preparar(sesion)
    assert estado_racha(sesion, ninos["Colibrí"], HOY) == {
        "racha_actual": 0,
        "racha_mas_larga": 0,
        "puntos": 0,
    }


def test_tres_dias_seguidos(sesion, clase):
    actividad_id, ninos = preparar(sesion)
    for dias_atras in (2, 1, 0):
        jugar(sesion, ninos["Colibrí"], actividad_id, dias_atras)
    assert estado_racha(sesion, ninos["Colibrí"], HOY) == {
        "racha_actual": 3,
        "racha_mas_larga": 3,
        "puntos": 45,
    }


def test_varias_partidas_el_mismo_dia_cuentan_una_vez(sesion, clase):
    actividad_id, ninos = preparar(sesion)
    jugar(sesion, ninos["Colibrí"], actividad_id, 0, hora=9)
    jugar(sesion, ninos["Colibrí"], actividad_id, 0, hora=17)
    assert estado_racha(sesion, ninos["Colibrí"], HOY) == {
        "racha_actual": 1,
        "racha_mas_larga": 1,
        "puntos": 10,
    }


def test_un_dia_sin_jugar_reinicia_la_racha(sesion, clase):
    actividad_id, ninos = preparar(sesion)
    for dias_atras in (3, 2, 0):
        jugar(sesion, ninos["Colibrí"], actividad_id, dias_atras)
    assert estado_racha(sesion, ninos["Colibrí"], HOY) == {
        "racha_actual": 1,
        "racha_mas_larga": 2,
        "puntos": 35,
    }


def test_la_racha_sigue_viva_si_jugo_ayer(sesion, clase):
    actividad_id, ninos = preparar(sesion)
    for dias_atras in (2, 1):
        jugar(sesion, ninos["Colibrí"], actividad_id, dias_atras)
    assert estado_racha(sesion, ninos["Colibrí"], HOY)["racha_actual"] == 2


def test_la_racha_se_pierde_si_no_jugo_ayer_ni_hoy(sesion, clase):
    actividad_id, ninos = preparar(sesion)
    jugar(sesion, ninos["Colibrí"], actividad_id, 2)
    estado = estado_racha(sesion, ninos["Colibrí"], HOY)
    assert estado["racha_actual"] == 0
    assert estado["racha_mas_larga"] == 1


def test_progreso_en_la_api(cliente_nino, sesion):
    actividad_id, _ = preparar(sesion)
    cliente_nino.post(
        "/api/intentos",
        json={"actividad_id": actividad_id, "aciertos": 3, "total": 5, "duracion_segundos": 30},
    )
    assert cliente_nino.get("/api/progreso").json() == {
        "racha_actual": 1,
        "racha_mas_larga": 1,
        "puntos": 10,
    }


def test_progreso_sin_ingreso_responde_401(cliente, clase):
    assert cliente.get("/api/progreso").status_code == 401
