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
