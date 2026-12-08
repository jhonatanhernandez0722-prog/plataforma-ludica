# Taller 8: especificación, modelo de datos y actividades

Curso: Ciencias. Mecánica: Racha diaria.

## Especificación

**Objetivo:** redactar specs/spec.md con las seis historias del MVP.

**Herramienta y modelo:** Claude Code en Visual Studio Code con el modelo Claude Opus 5.5 (en lugar de Copilot).

**Prompt:**

```
## Rol
Actúa como analista de requisitos de software.

## Objetivo
Redactar en specs/spec.md la especificación del MVP de la plataforma, con la estructura que ya tiene ese archivo.

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/ficha-mecanica.md, specs/dudas-encargo.md y specs/respuestas-cliente.md. Cuando una respuesta del cliente contradiga un supuesto de dudas-encargo.md, prevalece la respuesta del cliente.

## Restricciones
- Incluye exactamente estas seis historias de usuario:
  H1. El docente gestiona las actividades del curso.
  H2. La plataforma inicia con contenido del curso.
  H3. El niño entra con el código de la clase, su alias y un avatar.
  H4. El niño resuelve una actividad y sabe de inmediato si acertó.
  H5. La plataforma aplica la regla de la mecánica.
  H6. El docente consulta el progreso de cada niño.
- Cada historia tiene al menos dos criterios Dado/Cuando/Entonces, con los valores exactos de specs/respuestas-cliente.md.
- Todas las actividades son preguntas con 3 o 4 opciones y una respuesta correcta. Los demás tipos de actividad del encargo van en la sección Fuera de alcance.
- Las dudas que no responde el cliente van en Dudas abiertas, con el supuesto de dudas-encargo.md.
- No agregues funcionalidades que no estén en los documentos.
- En la tabla de Dudas abiertas, la columna Respuesta del cliente se renombra como Supuesto, porque esas dudas no tienen respuesta del cliente.
- Modifica solo specs/spec.md.

## Formato de salida
Antes de escribir, muestra la lista de historias con sus criterios resumidos en una línea cada uno y espera mi aprobación.

## Ejemplo
H5. Como niño, quiero mantener una racha de días jugados, para ganar más puntos cada día que practico Ciencias.
- Dado que el niño tiene una racha de 1 día y su último día jugado fue ayer, cuando termina una actividad hoy, entonces su racha actual es 2 y gana 15 puntos.

## Criterio de éxito
Las seis historias tienen al menos dos criterios cada una y ningún criterio usa términos vagos como rápido, fácil o adecuado.
```

**Resultado:** el agente mostró primero el plan con las seis historias y sus criterios en una línea, y escribió specs/spec.md después. Antes hubo que resolver un faltante: specs/encargo.md y specs/ficha-mecanica.md no estaban en el repositorio, así que se reconstruyeron con una nota que lo declara. Los temas del curso se tomaron de los Estándares Básicos de Competencias en Ciencias Naturales del MEN (2004). En la revisión se comprobó que H5 usa los valores exactos del cliente: 10, 15, 20 y 35 puntos, el tope de 25 puntos extra, la racha que vuelve a 1 y la fecha de Colombia. También se comprobó que en Dudas abiertas quedaron solo las 4 dudas que el cliente no respondió (las dudas 4, 5, 7, 8 y 9 ya tienen respuesta). Como dudas-encargo.md decía «Por definir» en todos los supuestos, el supuesto de cada duda abierta se fijó en este taller y quedó anotado así. Ningún criterio necesitó corrección.

## Modelo de datos

**Objetivo:** crear los modelos, app/db.py y el diagrama entidad-relación.

**Herramienta y modelo:** Claude Code en Visual Studio Code con el modelo Claude Opus 5.5.

**Prompt:**

```
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Crear el modelo de datos del MVP y la conexión con la base de datos:
1. En app/modelos/__init__.py, los modelos de tabla Clase, Nino, Actividad, Pregunta e Intento, con los campos del contrato.
2. En app/db.py, la variable motor, la función crear_tablas() y la dependencia obtener_sesion(), que entrega una sesión por petición.
3. En app/main.py, un ciclo de vida (lifespan) que llame a crear_tablas() al iniciar la aplicación.
4. En specs/plan.md, el diagrama entidad-relación en Mermaid, dentro de la sección Modelo de datos.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/plan.md y app/main.py.
Contrato de datos:
- Clase: id, nombre, codigo (texto de 6 caracteres, único).
- Nino: id, alias, avatar, clase_id (clave foránea a Clase).
- Actividad: id, titulo, descripcion (texto opcional, vacío por defecto), orden (entero).
- Pregunta: id, enunciado, opciones (lista de textos), respuesta_correcta, actividad_id (clave foránea a Actividad).
- Intento: id, nino_id, actividad_id, aciertos, total, duracion_segundos, fecha (fecha y hora).

## Restricciones
- Usa exactamente los nombres de clases y campos del contrato.
- Guarda opciones en una columna JSON.
- La URL de la base de datos se lee de la variable de entorno DATABASE_URL, con el valor por defecto sqlite:///./plataforma.db.
- No agregues dependencias: sqlmodel ya está en requirements.txt.
- No crees endpoints ni modifiques las pruebas.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
Pregunta(enunciado="¿En qué estado está el agua cuando es hielo?", opciones=["Sólido", "Líquido", "Gaseoso"], respuesta_correcta="Sólido", actividad_id=3)

## Criterio de éxito
python -m pytest -v pasa todas las pruebas existentes, ruff check . no reporta errores y el comando python -c "import app.main" termina sin errores. No dejes ningún servidor en ejecución. Si después de 3 intentos no se cumple, detente y explica el problema.
```

**Resultado:** el plan nombró solo app/modelos/__init__.py, app/db.py, app/main.py y specs/plan.md, sin archivos de tests ni requirements.txt. El código pasó al primer intento: 7 pruebas en verde, Ruff sin errores e import de app.main sin errores. En la revisión del diff se comprobó que las cinco clases tienen table=True, que opciones usa Field(sa_column=Column(JSON)), que app/db.py importa app.modelos antes de crear las tablas y que app/main.py conserva los routers y /static. Con echo=True aparecieron las 5 sentencias CREATE TABLE; la de pregunta coincide con la clase Pregunta (PRIMARY KEY (id), FOREIGN KEY(actividad_id) REFERENCES actividad (id) y opciones JSON). Después se quitó echo=True. No hubo que corregir nada.

## API de actividades

**Objetivo:** implementar el CRUD de actividades hasta que pasen las pruebas de aceptación.

**Herramienta y modelo:** Claude Code en Visual Studio Code con el modelo Claude Opus 5.5.

**Prompt:**

```
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Implementar la API de actividades de la historia H1: crear, listar, consultar, actualizar y eliminar actividades con sus preguntas, según el contrato.

## Contexto
Lee AGENTS.md, la historia H1 de specs/spec.md, app/modelos/__init__.py, app/db.py, tests/aceptacion/conftest.py y tests/aceptacion/test_actividades.py. Las pruebas son el contrato: si el código y la prueba no coinciden, se corrige el código.
Contrato de la API:
- GET /api/actividades: 200 con la lista de actividades ordenadas por orden, cada una con sus preguntas.
- POST /api/actividades: 201 con la actividad creada, su id y el id de cada pregunta.
- GET /api/actividades/{id}: 200, o 404 si no existe.
- PUT /api/actividades/{id}: 200 y reemplaza titulo, descripcion, orden y preguntas, o 404 si no existe.
- DELETE /api/actividades/{id}: 204 y elimina también sus preguntas, o 404 si no existe.
- Responde 422 si el titulo está vacío, si hay menos de 5 preguntas, si una pregunta tiene menos de 3 o más de 4 opciones, o si la respuesta correcta no está entre las opciones.

## Restricciones
- La lógica va en app/servicios/actividades.py y las rutas en app/rutas/actividades.py, sin lógica de negocio. El router se registra en app/main.py.
- Las validaciones se declaran en esquemas de Pydantic para que FastAPI responda 422.
- El router usa tags=["Actividades"], para que /docs agrupe las operaciones en la sección Actividades.
- La sesión se recibe con Annotated[Session, Depends(obtener_sesion)], porque Ruff rechaza Depends como valor por defecto (regla B008).
- No modifiques ningún archivo de la carpeta tests.
- No agregues dependencias.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
POST /api/actividades con {"titulo": "Seres vivos y objetos inertes", "orden": 1, "preguntas": [{"enunciado": "¿Cuál de estos es un ser vivo?", "opciones": ["Piedra", "Árbol", "Silla", "Pelota"], "respuesta_correcta": "Árbol"}, y cuatro preguntas más]} responde 201 con la misma actividad, su id y el id de cada pregunta.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_actividades.py, y ruff check . no reporta errores. Si después de 3 intentos no se cumple, detente y explica el problema.
```

**Resultado:** necesitó 1 intento. El plan creó app/esquemas.py, app/servicios/actividades.py y app/rutas/actividades.py, y modificó app/main.py y la tabla Contrato de API de specs/plan.md, sin tocar la carpeta tests. Antes de implementar, 11 de las 12 pruebas de test_actividades.py estaban en rojo (assert 404 == 200). Después pasaron las 19 pruebas del proyecto y Ruff respondió All checks passed!. En la revisión del diff se comprobó: las rutas solo llaman al servicio y responden 404; las consultas están en el servicio; las reglas están en los esquemas (min_length=5 para las preguntas, de 3 a 4 opciones y un validador para respuesta_correcta); PUT borra las preguntas anteriores; DELETE borra las preguntas antes que la actividad; los archivos de tests son idénticos a los del paquete y requirements.txt no cambió. En /docs, POST con la actividad «Seres vivos y objetos inertes» respondió 201 con el id de la actividad y de sus 5 preguntas. Con una respuesta correcta fuera de las opciones respondió 422. No hubo que corregir nada.

## Contenido inicial

**Objetivo:** cargar 3 actividades de 5 preguntas del curso.

**Herramienta y modelo:** Claude Code en Visual Studio Code con el modelo Claude Opus 5.5.

**Prompt:**

```
## Rol
Actúa como desarrollador backend y diseñador de contenidos educativos para niños de 6 a 10 años.

## Objetivo
Crear en app/datos_iniciales.py la función cargar_datos_iniciales(sesion), que carga el contenido inicial del curso Ciencias, y llamarla en el ciclo de vida de app/main.py después de crear_tablas().

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/main.py y tests/aceptacion/test_datos_iniciales.py.

## Restricciones
- Carga una clase con un código de 6 caracteres, 3 niños con alias de animales y avatares de la lista de specs/respuestas-cliente.md, y 3 actividades de 5 preguntas cada una, con su descripción.
- Las preguntas siguen los temas y los ejemplos de specs/encargo.md, tienen 3 o 4 opciones y una sola respuesta correcta.
- Solo carga los datos si la base de datos no tiene ninguna clase, para que al ejecutarla dos veces no se duplique nada.
- Todos los datos son ficticios y los alias no son nombres de personas.
- No modifiques ningún archivo de la carpeta tests.

## Formato de salida
Antes de escribir código, muestra los títulos de las 3 actividades y sus 15 preguntas con sus opciones y la respuesta correcta, y espera mi aprobación.

## Ejemplo
Actividad 1: «Seres vivos y objetos inertes». Pregunta: «¿Cuál de estos es un ser vivo?». Opciones: Piedra, Árbol, Silla, Pelota. Respuesta correcta: Árbol.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_datos_iniciales.py, y ruff check . no reporta errores. Si después de 3 intentos no se cumple, detente y explica el problema.
```

**Resultado:** el agente mostró las 3 actividades (Seres vivos y objetos inertes, Los cinco sentidos, El agua y sus estados) con sus 15 preguntas antes de escribir el código. En la revisión de las 15 preguntas no hubo que corregir ninguna. Se contrastaron con los Estándares del MEN (2004), con USGS (estados del agua y evaporación), con MedlinePlus (órganos de los sentidos) y con LibreTexts (de renacuajo a rana); la tabla de revisión está en el documento de evidencias. Antes de implementar, pytest se detenía con ModuleNotFoundError: No module named 'app.datos_iniciales'. En el primer intento las 21 pruebas pasaron, pero Ruff encontró 2 errores E501 (líneas de más de 100 caracteres) en app/datos_iniciales.py. En el segundo intento se partieron esas líneas: 21 pruebas en verde y All checks passed!. Con plataforma.db borrada, /api/actividades mostró 3 actividades de 5 preguntas, y después de reiniciar el servidor siguió mostrando 3, no 6. La lección del E501 quedó en AGENTS.md.
