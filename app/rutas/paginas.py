"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.rutas.dependencias import SesionDep
from app.servicios import ninos as servicio_ninos

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)

AVISO_CLASE = "No encontramos una clase con ese código. Revísalo y vuelve a intentarlo."


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/entrar", response_class=HTMLResponse)
def entrar(request: Request):
    """Formulario que pide el código de la clase."""
    return plantillas.TemplateResponse(request, "entrar.html", {"aviso": None})


@router.post("/entrar")
def enviar_codigo(codigo: Annotated[str, Form()]):
    """Lleva a la página de la clase con el código en mayúsculas."""
    return RedirectResponse(
        f"/entrar/{codigo.strip().upper()}", status_code=status.HTTP_303_SEE_OTHER
    )


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def elegir(codigo: str, request: Request, sesion: SesionDep):
    """Página para elegir el alias y el avatar. Si la clase no existe, vuelve al formulario."""
    ninos = servicio_ninos.ninos_de_clase(sesion, codigo)
    if ninos is None:
        return plantillas.TemplateResponse(request, "entrar.html", {"aviso": AVISO_CLASE})
    return plantillas.TemplateResponse(
        request,
        "elegir.html",
        {"codigo": codigo.upper(), "ninos": ninos, "avatares": servicio_ninos.AVATARES},
    )


@router.post("/entrar/{codigo}")
def ingresar(
    codigo: str,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[str, Form()],
    request: Request,
    sesion: SesionDep,
):
    """Guarda el avatar, abre la sesión del niño y lo lleva al juego."""
    nino = None
    if avatar in servicio_ninos.AVATARES:
        nino = servicio_ninos.ingresar(sesion, codigo, nino_id, avatar)
    if nino is None:
        return plantillas.TemplateResponse(request, "entrar.html", {"aviso": AVISO_CLASE})
    request.session["nino_id"] = nino.id
    return RedirectResponse("/juego", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
