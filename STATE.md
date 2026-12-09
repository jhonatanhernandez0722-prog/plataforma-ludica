# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Versión 1.0.0: el MVP está completo y publicado en https://plataforma-ludica-d0vs.onrender.com. El taller 9 se integró en seis pull requests:

- entrada del niño con código de clase, alias y avatar, y sesión firmada;
- pantalla de juego con retroalimentación inmediata y registro de intentos;
- regla de la Racha diaria con `GET /api/progreso`;
- acceso del docente con contraseña guardada como hash, y gestión de actividades protegida;
- reporte de progreso del docente con filtro por alias;
- README de la versión 1.0.

Pasan 84 pruebas, incluidas las de `tests/aceptacion` del paquete del taller 9 sin modificar, y Ruff no reporta errores. `DOCENTE_CONTRASENA` está definida en la pestaña Environment de Render y en ningún archivo del repositorio.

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
| 2026-12-07 | Excluir las copias locales de `paquete-taller8` con `.git/info/exclude` | Estaban dentro del repositorio: `ruff check .` fallaba con I001 y `git add .` las habría subido |
| 2026-12-08 | Sesión del niño y del docente en una cookie firmada con `SessionMiddleware` y `SECRET_KEY` | El niño entra sin correo; la firma impide cambiar el `nino_id` o el `docente_id` de la cookie |
| 2026-12-08 | Validar el avatar con un `Literal` de los 6 valores en el esquema | FastAPI responde 422 sin código adicional |
| 2026-12-08 | Revisar cada respuesta en el servidor; `/jugar` no entrega `respuesta_correcta` | El navegador no conoce la respuesta antes de que el niño responda |
| 2026-12-08 | Guardar `Intento.fecha` en hora de Colombia, sin zona, con `sa_column=Column(DateTime)` | La racha cuenta días de Colombia y SQLModel rechaza fechas sin zona en otra columna; reemplaza la decisión de guardar en UTC |
| 2026-12-08 | Calcular la racha con los días distintos de los intentos, sin modelo nuevo | El contrato de la Racha diaria no define tablas y así no hay datos duplicados que se desincronicen |
| 2026-12-08 | Valores de la racha en constantes (`PUNTOS_BASE`, `PUNTOS_POR_DIA_DE_RACHA`, `MAXIMO_PUNTOS_EXTRA`) | Están escritos una sola vez y se cambian en un solo lugar si el cliente los ajusta |
| 2026-12-08 | Contraseña del docente con PBKDF2-SHA256, 600 000 iteraciones, sal de 16 bytes y `hmac.compare_digest` | Solo se guarda el hash, con la biblioteca estándar y sin dependencias nuevas |
| 2026-12-08 | Crear el docente desde `DOCENTE_CONTRASENA` en el ciclo de vida, aunque haya datos | Render borra el disco y el docente debe existir después de cada despliegue sin escribir la contraseña en el código |
| 2026-12-08 | Filtrar el reporte por alias en Python con `lower()` | Compara igual las letras con tilde, como en «Búho» |
| 2026-12-08 | `URL_PUBLICA` apunta a Render y la versión pasa a 1.0.0 | La aplicación publicada del MVP está en Render; la dirección anterior de Vercel era del prototipo |
| 2026-12-08 | Extra 1: la racha de cada niño en la página del reporte, sin cambiar `GET /api/reporte` | Cumple el tercer criterio de H6 sin romper el contrato de la API |
| 2026-12-08 | Extra 2: `GET /docente/reporte.csv` con el módulo `csv` y el mismo filtro por alias | El docente se lleva el reporte sin dependencias nuevas y con los mismos datos de la página |

## Siguiente paso

Los dos extras del taller 9 están integrados (pull requests #9 y #10) y pasan 84 pruebas. Lo siguiente es el taller 10. Mientras tanto, conviene evaluar PostgreSQL en Render para que los intentos no se pierdan con cada despliegue.
