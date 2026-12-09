# AGENTS.md

Contexto del proyecto para los agentes de IA. Léalo antes de cualquier cambio.

## Proyecto

Plataforma web lúdica de cursos para niños. Curso: Ciencias. Mecánica: Racha diaria.
Roles: docente y niño. El niño entra con código de clase y avatar, sin correo.

## Stack

- Python 3.11 o superior, FastAPI, plantillas Jinja2
- SQLModel con SQLite en desarrollo y PostgreSQL al publicar
- pytest con TestClient, Ruff
- GitHub Actions para el CI y Render para el despliegue

## Comandos

- Instalar: `pip install -r requirements-dev.txt`
- Ejecutar: `uvicorn app.main:app --reload`
- Pruebas: `pytest -v`
- Estilo: `ruff check .`

## Estructura

- `app/rutas/`: reciben la petición y llaman a los servicios; sin regla de negocio
- `app/servicios/`: regla de negocio, con pruebas propias
- `app/modelos/`: tablas de SQLModel
- `app/templates/` y `app/static/`: interfaz y PWA
- `tests/`: pruebas; `tests/aceptacion/`: criterios de la especificación

## Convenciones

- Nombres en español, claros y completos.
- Cambios pequeños, una tarea por rama y prueba antes del código.

## Qué no hacer

- No escribir claves ni contraseñas en el código: se leen de variables de entorno.
- No instalar dependencias sin verificar que existen en pypi.org.
- No modificar ni borrar pruebas para que pasen.
- No usar datos personales reales.

## Lecciones aprendidas

Cada vez que el agente se equivoque, escriba aquí la regla que evita repetir el error.

- **Taller 8, E501 en los datos iniciales.** Antes de dar por terminado un cambio se ejecuta `ruff check .` además de `pytest`: el agente dejó en `app/datos_iniciales.py` dos líneas de más de 100 caracteres (enunciados y descripciones largos). Los textos largos se parten entre paréntesis y los comentarios largos se dividen en dos líneas.
- **Taller 8, sesión de la base de datos.** Las dependencias de FastAPI se declaran con `Annotated[Session, Depends(obtener_sesion)]`, porque Ruff rechaza `Depends` como valor por defecto (B008).
- **Taller 8, paquete del taller.** El paquete del taller se descomprime fuera del repositorio. Si queda dentro, `ruff check .` revisa sus archivos y falla (I001), y `git add .` los subiría. Si ya está dentro, se excluye en `.git/info/exclude` antes de cualquier commit.
- **Taller 9, orden de los imports.** Al agregar un import en un archivo existente se pone en su grupo y en orden alfabético: el agente dejó `starlette` antes de `sqlmodel` en `app/main.py` y Ruff falló con I001. `ruff check --fix` se aplica solo al archivo del código, nunca a la carpeta tests.
- **Taller 9, el mismo I001 en el reporte.** El error de orden de imports se repitió en `app/rutas/paginas.py`. Antes de terminar, el agente ejecuta `ruff check .` y no solo `pytest`, y revisa el bloque de imports de cada archivo que tocó.
- **Taller 9, fechas.** Los campos datetime se declaran con `sa_column=Column(DateTime)` y se guardan en hora de Colombia con `ahora_colombia()` de `app/servicios/fechas.py`, porque SQLModel rechaza fechas sin zona horaria en otras columnas y la racha cuenta días de Colombia.
- **Taller 9, contraseñas.** La contraseña del docente se lee solo de `DOCENTE_CONTRASENA`. No se escribe en el código, en `.env.example`, en los mensajes de commit ni en las capturas, y en Render no se captura la pestaña Environment.
- **Taller 9, E501 otra vez.** En el extra del CSV el agente volvió a dejar una línea de más de 100 caracteres en `app/rutas/paginas.py`. Las condiciones largas se dividen en varias instrucciones, y `ruff check .` se ejecuta antes de dar el cambio por terminado.
