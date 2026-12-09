"""Extra 1: la página del reporte muestra la racha diaria de cada niño.

Usa su propia base de datos en memoria, con el mismo método de tests/aceptacion/conftest.py.
"""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app
from app.modelos import Actividad, Clase, Intento, Nino
from app.servicios.docentes import crear_docente
from app.servicios.fechas import ahora_colombia

CONTRASENA = "clave-de-prueba-extra"


@pytest.fixture
def sesion():
    motor = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(motor)
    with Session(motor) as sesion:
        yield sesion


@pytest.fixture
def docente(sesion):
    """Cliente con el docente autenticado y una clase con dos niños."""
    clase = Clase(nombre="Clase de prueba", codigo="EXT001")
    sesion.add(clase)
    sesion.flush()
    sesion.add(Nino(alias="Colibrí", avatar="colibri", clase_id=clase.id))
    sesion.add(Nino(alias="Tortuga", avatar="tortuga", clase_id=clase.id))
    sesion.add(Actividad(titulo="Actividad de prueba", orden=1))
    sesion.commit()
    crear_docente(sesion, "docente", CONTRASENA)
    app.dependency_overrides[obtener_sesion] = lambda: sesion
    cliente = TestClient(app)
    respuesta = cliente.post(
        "/api/docente/ingreso", json={"usuario": "docente", "contrasena": CONTRASENA}
    )
    assert respuesta.status_code == 200
    yield cliente
    app.dependency_overrides.clear()


def registrar_intento_de_hoy(sesion, alias):
    from sqlmodel import select

    nino = sesion.exec(select(Nino).where(Nino.alias == alias)).one()
    actividad = sesion.exec(select(Actividad)).one()
    sesion.add(
        Intento(
            nino_id=nino.id,
            actividad_id=actividad.id,
            aciertos=4,
            total=5,
            duracion_segundos=60,
            fecha=ahora_colombia(),
        )
    )
    sesion.commit()


def test_el_reporte_muestra_la_racha_del_nino_que_jugo(docente, sesion):
    registrar_intento_de_hoy(sesion, "Colibrí")
    texto = docente.get("/docente/reporte").text
    assert "Racha diaria" in texto
    assert "Racha 1, más larga 1, 10 puntos" in texto


def test_el_reporte_muestra_racha_cero_sin_intentos(docente):
    texto = docente.get("/docente/reporte").text
    assert "Racha 0, más larga 0, 0 puntos" in texto


def test_la_api_del_reporte_no_cambia(docente, sesion):
    registrar_intento_de_hoy(sesion, "Colibrí")
    fila = docente.get("/api/reporte").json()[0]
    assert set(fila) == {
        "nino_id",
        "alias",
        "avatar",
        "intentos",
        "actividades_completadas",
        "tiempo_juego_segundos",
    }
