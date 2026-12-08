# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Taller 8 terminado en la rama `taller-8/actividades`: especificación del MVP (`specs/spec.md`), modelo de datos con sus cinco entidades, API de actividades (CRUD en `/api/actividades`) y carga inicial del curso Ciencias, con 3 actividades de 5 preguntas. Pasan 21 pruebas, incluidas las 14 de `tests/aceptacion`, y Ruff no reporta errores.

Pendiente de publicar: push de la rama, pull request, CI en verde, fusión en main, despliegue en Render y etiqueta `taller-8`. Cuando exista el servicio en Render, `URL_PUBLICA` de `app/proyecto.py` debe cambiar a esa dirección (hoy apunta a Vercel).

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-23 | Endpoint GET /api/version que devuelve proyecto.VERSION | Consultar la versión publicada sin abrir la página |
| 2026-12-07 | Reconstruir `specs/encargo.md` y `specs/ficha-mecanica.md`, con una nota que lo declara | Los originales del taller 4 no estaban en el repositorio y la especificación los necesita |
| 2026-12-07 | Tomar los temas del curso de los Estándares de Ciencias Naturales del MEN, de primero a tercero | El encargo no lista temas (duda 3); así el contenido se apoya en una fuente verificable |
| 2026-12-07 | Guardar `opciones` en una columna JSON | Una lista no cabe en una columna simple de una base relacional |
| 2026-12-07 | Validar la API con esquemas de Pydantic en `app/esquemas.py` | FastAPI responde 422 antes de ejecutar la ruta, y las rutas quedan sin lógica |
| 2026-12-07 | Poner la lógica y las consultas en `app/servicios/actividades.py` | AGENTS.md separa rutas y servicios; así cada parte se prueba y cambia por separado |
| 2026-12-07 | Borrar las preguntas en PUT y en DELETE antes de crear o borrar la actividad | El contrato pide reemplazar las preguntas y no dejar preguntas huérfanas |
| 2026-12-07 | Carga inicial idempotente: solo carga si no existe ninguna clase | Render borra el disco en cada despliegue y reiniciar no debe duplicar el contenido |
| 2026-12-07 | Guardar `Intento.fecha` en UTC | La regla de la racha la convertirá a la fecha de Colombia en el taller 9 |
| 2026-12-07 | Excluir las copias locales de `paquete-taller8` con `.git/info/exclude` | Estaban dentro del repositorio: `ruff check .` fallaba con I001 y `git add .` las habría subido |

## Siguiente paso

1. Publicar el taller 8: `git push -u origin taller-8/actividades`, abrir el pull request, esperar el CI en verde, fusionar, verificar `/api/actividades` en Render y crear la etiqueta `taller-8`.
2. Taller 9: entrada del niño (código de clase, alias y avatar), pantalla de juego y regla de la Racha diaria (historias H3, H4, H5 y H6).
