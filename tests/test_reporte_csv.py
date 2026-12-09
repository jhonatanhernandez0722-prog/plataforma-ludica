"""Extra 2: el docente descarga el reporte de progreso en CSV.

Usa su propia base de datos en memoria, con el mismo método de tests/aceptacion/conftest.py.
"""

import csv
import io
from datetime import datetime

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine, select
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app
from app.modelos import Actividad, Clase, Intento, Nino
from app.servicios.docentes import crear_docente

CONTRASENA = "clave-de-prueba-csv"


@pytest.fixture
def sesion():
    motor = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(motor)
    with Session(motor) as sesion:
        yield sesion


@pytest.fixture
def cliente(sesion):
    """Cliente sin ingreso, con una clase de dos niños y tres intentos de Colibrí."""
    clase = Clase(nombre="Clase de prueba", codigo="CSV001")
    sesion.add(clase)
    sesion.flush()
    sesion.add(Nino(alias="Colibrí", avatar="colibri", clase_id=clase.id))
    sesion.add(Nino(alias="Tortuga", avatar="tortuga", clase_id=clase.id))
    sesion.add(Actividad(titulo="Primera", orden=1))
    sesion.add(Actividad(titulo="Segunda", orden=2))
    sesion.commit()
    colibri = sesion.exec(select(Nino).where(Nino.alias == "Colibrí")).one()
    primera, segunda = sesion.exec(select(Actividad).order_by(Actividad.orden)).all()
    for actividad_id, segundos in [(primera.id, 60), (primera.id, 40), (segunda.id, 50)]:
        sesion.add(
            Intento(
                nino_id=colibri.id,
                actividad_id=actividad_id,
                aciertos=3,
                total=5,
                duracion_segundos=segundos,
                fecha=datetime(2026, 12, 1, 10, 0),
            )
        )
    sesion.commit()
    crear_docente(sesion, "docente", CONTRASENA)
    app.dependency_overrides[obtener_sesion] = lambda: sesion
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def docente(cliente):
    respuesta = cliente.post(
        "/api/docente/ingreso", json={"usuario": "docente", "contrasena": CONTRASENA}
    )
    assert respuesta.status_code == 200
    return cliente


def leer_csv(texto):
    return list(csv.reader(io.StringIO(texto)))


def test_sin_docente_redirige_al_ingreso(cliente):
    respuesta = cliente.get("/docente/reporte.csv", follow_redirects=False)
    assert respuesta.status_code == 303
    assert respuesta.headers["location"] == "/docente/ingreso"


def test_descarga_el_reporte_en_csv(docente):
    respuesta = docente.get("/docente/reporte.csv")
    assert respuesta.status_code == 200
    assert respuesta.headers["content-type"].startswith("text/csv")
    assert 'filename="reporte.csv"' in respuesta.headers["content-disposition"]
    filas = leer_csv(respuesta.text)
    assert filas[0] == ["alias", "intentos", "actividades_completadas", "minutos_de_juego"]
    assert filas[1:] == [["Colibrí", "3", "2", "2.5"], ["Tortuga", "0", "0", "0.0"]]


def test_el_filtro_por_alias_funciona_en_el_csv(docente):
    filas = leer_csv(docente.get("/docente/reporte.csv", params={"alias": "tort"}).text)
    assert filas[1:] == [["Tortuga", "0", "0", "0.0"]]


def test_la_pagina_del_reporte_tiene_el_enlace_de_descarga(docente):
    texto = docente.get("/docente/reporte").text
    assert "Descargar CSV" in texto
    assert "/docente/reporte.csv" in texto
