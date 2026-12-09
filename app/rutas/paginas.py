"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse, Response
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.rutas.dependencias import SesionDep
from app.servicios import docentes as servicio_docentes
from app.servicios import juego as servicio_juego
from app.servicios import mecanica
from app.servicios import ninos as servicio_ninos
from app.servicios import reporte as servicio_reporte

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


def _nino_de_la_sesion(request: Request, sesion):
    """El niño guardado en la sesión, o None si no hay ninguno."""
    nino_id = request.session.get("nino_id")
    return servicio_ninos.obtener_nino(sesion, nino_id) if nino_id is not None else None


def _a_entrar() -> RedirectResponse:
    return RedirectResponse("/entrar", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/juego", response_class=HTMLResponse)
def juego(request: Request, sesion: SesionDep):
    """Pantalla principal del niño: saludo, avatar y lista de actividades."""
    nino = _nino_de_la_sesion(request, sesion)
    if nino is None:
        return _a_entrar()
    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "actividades": servicio_juego.actividades_en_orden(sesion),
            "racha": mecanica.progreso(sesion, nino.id),
        },
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def jugar(actividad_id: int, request: Request, sesion: SesionDep):
    """Página de una actividad; juego.js pide las preguntas y controla el juego."""
    nino = _nino_de_la_sesion(request, sesion)
    if nino is None:
        return _a_entrar()
    actividad = servicio_juego.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        return RedirectResponse("/juego", status_code=status.HTTP_303_SEE_OTHER)
    return plantillas.TemplateResponse(
        request, "jugar.html", {"nino": nino, "actividad": actividad}
    )


@router.post("/salir")
def salir(request: Request):
    """Cierra la sesión del niño y vuelve a la entrada."""
    request.session.pop("nino_id", None)
    return _a_entrar()


@router.get("/docente/ingreso", response_class=HTMLResponse)
def docente_ingreso(request: Request):
    """Formulario de usuario y contraseña del docente."""
    return plantillas.TemplateResponse(request, "docente_ingreso.html", {"aviso": None})


@router.post("/docente/ingreso")
def docente_ingresar(
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
    request: Request,
    sesion: SesionDep,
):
    """Abre la sesión del docente y lo lleva al reporte; si falla, muestra un aviso."""
    docente = servicio_docentes.autenticar(sesion, usuario, contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"aviso": "El usuario o la contraseña no son correctos."},
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
    request.session["docente_id"] = docente.id
    return RedirectResponse("/docente/reporte", status_code=status.HTTP_303_SEE_OTHER)


def _hay_docente(request: Request, sesion) -> bool:
    """Indica si la sesión tiene un docente que existe en la base de datos."""
    docente_id = request.session.get("docente_id")
    if docente_id is None:
        return False
    return servicio_docentes.obtener_docente(sesion, docente_id) is not None


@router.get("/docente/reporte.csv")
def docente_reporte_csv(request: Request, sesion: SesionDep, alias: str | None = None):
    """Descarga el reporte en CSV, con el mismo filtro por alias de la página."""
    if not _hay_docente(request, sesion):
        return RedirectResponse("/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER)
    contenido = servicio_reporte.reporte_en_csv(servicio_reporte.reporte_de_progreso(sesion, alias))
    return Response(
        content=contenido,
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="reporte.csv"'},
    )


@router.get("/docente/reporte", response_class=HTMLResponse)
def docente_reporte(request: Request, sesion: SesionDep, alias: str | None = None):
    """Tabla del progreso de cada niño, con buscador por alias. Sin docente, va al ingreso."""
    if not _hay_docente(request, sesion):
        return RedirectResponse("/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER)
    filas = servicio_reporte.reporte_de_progreso(sesion, alias)
    rachas = {fila.nino_id: mecanica.resumen_para_docente(sesion, fila.nino_id) for fila in filas}
    return plantillas.TemplateResponse(
        request, "reporte.html", {"filas": filas, "rachas": rachas, "alias": alias or ""}
    )


@router.post("/docente/salir")
def docente_salir(request: Request):
    """Cierra la sesión del docente y vuelve al ingreso."""
    request.session.pop("docente_id", None)
    return RedirectResponse("/docente/ingreso", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
