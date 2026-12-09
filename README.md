# Plataforma lúdica de cursos para niños

## Descripción

Plataforma web lúdica del curso **Ciencias** con la mecánica **Racha diaria**, versión 1.0.0. Está dirigida a niños de 6 a 10 años y a su docente. El niño entra con el código de su clase, elige su alias y un avatar, sin correo ni contraseña, y resuelve actividades de Ciencias Naturales de primero a tercero. Cada día en que termina al menos una actividad suma a su racha y gana puntos. El docente gestiona las actividades y consulta el progreso de cada niño.

Proyecto de Jhonatan David Hernandez Rodriguez. Está construido con FastAPI, SQLModel y plantillas Jinja2, y funciona como aplicación web instalable (PWA).

## Funcionalidades

- **H1.** El docente crea, consulta, actualiza y elimina actividades de 5 preguntas en `/api/actividades`. Crear, actualizar y eliminar requiere su ingreso.
- **H2.** La plataforma inicia con una clase, 3 niños ficticios y 3 actividades de Ciencias, sin duplicarlos al reiniciar.
- **H3.** El niño entra en `/entrar` con el código de la clase, elige su alias y uno de 6 avatares, y queda en una sesión firmada.
- **H4.** El niño responde una pregunta a la vez en `/juego/{id}`, sabe de inmediato si acertó y, al terminar, se guarda su intento.
- **H5.** La plataforma calcula la racha actual, la racha más larga y los puntos del niño (10 puntos el primer día, 5 más por cada día seguido y hasta 35 por día), y los muestra en `/juego`.
- **H6.** El docente entra en `/docente/ingreso` y consulta en `/docente/reporte` los intentos, las actividades completadas y el tiempo de juego de cada niño, con un filtro por alias.

## Requisitos

- Python 3.11 o superior.
- Git.
- Para publicar: una cuenta de GitHub y una cuenta de Render.

Las dependencias están en `requirements.txt` (aplicación) y `requirements-dev.txt` (pruebas y estilo).

## Ejecución local

Los comandos siguientes se ejecutan en PowerShell, desde la carpeta del repositorio.

1. Crear y activar el entorno virtual:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

2. Instalar las dependencias:

```powershell
pip install -r requirements-dev.txt
```

3. Definir las variables de entorno en la misma terminal en la que se iniciará el servidor. `SECRET_KEY` firma las cookies de sesión. `DOCENTE_CONTRASENA` es la contraseña con la que se crea el usuario `docente` al iniciar, si todavía no existe:

```powershell
$env:SECRET_KEY = "[clave para firmar las sesiones]"
$env:DOCENTE_CONTRASENA = "[contraseña del docente]"
```

4. Iniciar el servidor:

```powershell
uvicorn app.main:app --reload
```

La aplicación queda disponible en http://127.0.0.1:8000. El niño entra por http://127.0.0.1:8000/entrar y el docente por http://127.0.0.1:8000/docente/ingreso. La documentación de la API está en http://127.0.0.1:8000/docs.

Si el modelo de datos cambia, se elimina la base de datos local antes de iniciar, porque la creación de tablas no modifica las tablas existentes:

```powershell
Remove-Item plataforma.db
```

## Pruebas

Las pruebas automatizadas, incluidas las de aceptación de `tests/aceptacion`, se ejecutan con:

```powershell
python -m pytest -v
```

La revisión de estilo se ejecuta con:

```powershell
ruff check .
```

Las pruebas usan una base de datos en memoria y no modifican `plataforma.db`. El hook de pre-commit ejecuta ambas verificaciones antes de cada commit.

## Despliegue

La aplicación se publica en Render a partir del archivo `render.yaml`, que se usa como Blueprint. Ese archivo define:

- el servicio web en el plan gratuito;
- la instalación con `pip install -r requirements.txt`;
- el inicio con `uvicorn`;
- la verificación de salud en `/salud`;
- la generación automática de `SECRET_KEY`.

La variable `DOCENTE_CONTRASENA` se agrega a mano en la pestaña Environment del servicio, con Add Environment Variable y después Save Changes. Su valor no se escribe en el repositorio.

El flujo de GitHub Actions de `.github/workflows/ci.yml` se ejecuta en cada pull request y en cada push a `main`. Instala las dependencias, revisa el estilo con Ruff, ejecuta las pruebas y comprueba que la aplicación responde en `/salud`. Render despliega `main` solo cuando ese CI termina en verde (`autoDeployTrigger: checksPass`).

## Dirección pública

https://plataforma-ludica-d0vs.onrender.com

## Limitaciones conocidas

- En Render, la base de datos es SQLite y vive en un disco temporal. En el plan gratuito ese disco se borra con cada despliegue y cada vez que el servicio se reactiva después de una suspensión por inactividad. Con el disco se pierden los intentos registrados, y con ellos el progreso y la racha de los niños. Al iniciar, la aplicación crea de nuevo el contenido inicial y el usuario docente.
- `GET /api/actividades` es público y muestra la respuesta correcta de cada pregunta. La pantalla de juego no usa esa ruta: usa `/api/actividades/{id}/jugar`, que no incluye las respuestas.
- El navegador envía los aciertos de cada intento. El servidor revisa cada respuesta, pero no comprueba que el total de aciertos enviado coincida con esas revisiones.
