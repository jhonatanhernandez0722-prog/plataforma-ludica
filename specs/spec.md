# Especificación

## Contexto

El cliente pidió una plataforma web lúdica de cursos para niños. Este proyecto desarrolla el curso **Ciencias** con la mecánica **Racha diaria**. Hay dos roles: el docente, que gestiona las actividades y consulta el progreso, y el niño, que entra con el código de la clase, su alias y un avatar, sin correo. El MVP se dirige a niños de 6 a 10 años y trabaja tres temas de los estándares de Ciencias Naturales de primero a tercero (ver `specs/encargo.md`).

Cuando una respuesta del cliente (`specs/respuestas-cliente.md`) contradice un supuesto de `specs/dudas-encargo.md`, prevalece la respuesta del cliente.

## Historias de usuario

### H1. El docente gestiona las actividades del curso

Como docente, quiero crear, consultar, actualizar y eliminar las actividades del curso, para tener listo el contenido que resolverán los niños.

**Criterios de aceptación**

- Dado que el docente envía una actividad con título, orden y 5 preguntas de 3 opciones con la respuesta correcta entre ellas, cuando la crea, entonces la plataforma responde 201 con el id de la actividad y el id de cada una de las 5 preguntas.
- Dado que el docente envía una actividad con 4 preguntas, cuando la crea, entonces la plataforma responde 422 y no guarda nada.
- Dado que una pregunta tiene 2 opciones o 5 opciones, o su respuesta correcta no está entre las opciones, cuando el docente crea la actividad, entonces la plataforma responde 422.
- Dado que el título de la actividad está vacío, cuando el docente la crea, entonces la plataforma responde 422.
- Dado que existen las actividades con orden 2 y orden 1, cuando el docente lista las actividades, entonces las recibe en el orden 1, 2, cada una con sus preguntas.
- Dado que existe una actividad con 5 preguntas, cuando el docente la actualiza con 5 preguntas nuevas, entonces la actividad queda con exactamente esas 5 preguntas y las anteriores se eliminan.
- Dado que existe una actividad, cuando el docente la elimina, entonces la plataforma responde 204 y también se eliminan sus preguntas.
- Dado que no existe la actividad con id 9999, cuando el docente la consulta, la actualiza o la elimina, entonces la plataforma responde 404.

### H2. La plataforma inicia con contenido del curso

Como docente, quiero que la plataforma tenga contenido de Ciencias desde el primer día, para que los niños puedan jugar sin esperar a que yo cree actividades.

**Criterios de aceptación**

- Dado que la base de datos está vacía, cuando la aplicación inicia, entonces existen 1 clase con un código de 6 caracteres, 3 niños ficticios de esa clase y 3 actividades de Ciencias con 5 preguntas cada una.
- Dado que la base de datos ya tiene una clase, cuando la aplicación se reinicia, entonces siguen existiendo 1 clase, 3 niños y 3 actividades, sin duplicados.
- Dado que se carga el contenido inicial, cuando se revisa cada pregunta, entonces tiene de 3 a 4 opciones y su respuesta correcta está entre ellas.

### H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero entrar escribiendo el código de mi clase y eligiendo mi alias y un avatar, para jugar sin usar correo ni contraseña.

**Criterios de aceptación**

- Dado que existe la clase con un código de 6 caracteres, cuando el niño escribe ese código, entonces ve la lista de alias de los niños de esa clase y solo esos.
- Dado que el código escrito no pertenece a ninguna clase, cuando el niño intenta entrar, entonces la plataforma indica que el código no existe y no muestra ningún alias.
- Dado que el niño eligió su alias, cuando elige su avatar, entonces solo puede escoger uno de estos 6 valores: colibri, tortuga, delfin, jaguar, buho o rana, y el valor elegido queda guardado en el campo avatar.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero saber si acerté apenas respondo cada pregunta, para aprender de mis errores mientras juego.

**Criterios de aceptación**

- Dado que el niño está en una pregunta, cuando elige una opción, entonces la plataforma le indica si es correcta o incorrecta antes de mostrar la siguiente pregunta.
- Dado que el niño responde las 5 preguntas de una actividad, cuando termina, entonces se guarda un intento con sus aciertos, el total de 5 preguntas, la duración en segundos y la fecha.
- Dado que el niño acertó 4 de 5 preguntas, cuando termina la actividad, entonces su porcentaje de aciertos es 80 % (aciertos dividido por el total, multiplicado por 100).
- Dado que el niño abandona una actividad antes de responder todas las preguntas, cuando sale, entonces no se guarda ningún intento.

### H5. La plataforma aplica la regla de la Racha diaria

Como niño, quiero mantener una racha de días jugados, para ganar más puntos cada día que practico Ciencias.

**Criterios de aceptación**

- Dado que el niño nunca ha terminado una actividad, cuando termina su primera actividad, entonces su racha actual es 1 y gana 10 puntos.
- Dado que el niño tiene una racha de 1 día y su último día jugado fue ayer, cuando termina una actividad hoy, entonces su racha actual es 2 y gana 15 puntos.
- Dado que el niño tiene una racha de 2 días y su último día jugado fue ayer, cuando termina una actividad hoy, entonces su racha actual es 3 y gana 20 puntos.
- Dado que el niño tiene una racha de 5 días y su último día jugado fue ayer, cuando termina una actividad hoy, entonces su racha actual es 6 y gana 35 puntos (10 base y 25 extra).
- Dado que el niño tiene una racha de 9 días y su último día jugado fue ayer, cuando termina una actividad hoy, entonces su racha actual es 10 y gana 35 puntos, porque los puntos extra no pasan de 25.
- Dado que el niño ya terminó una actividad hoy, cuando termina otra actividad el mismo día, entonces su racha actual y sus puntos no cambian.
- Dado que el último día jugado del niño fue anteayer, cuando termina una actividad hoy, entonces su racha actual vuelve a 1 y gana 10 puntos.
- Dado que el niño tiene una racha actual de 2 días y una racha más larga de 6 días, cuando pasa un día sin jugar y vuelve a terminar una actividad, entonces su racha actual es 1 y su racha más larga sigue en 6.
- Dado que el niño tiene una racha actual de 6 días y una racha más larga de 6 días, cuando su racha actual pasa a 7, entonces su racha más larga también pasa a 7.
- Dado que el niño termina una actividad el lunes a las 11:30 p. m. hora de Colombia (04:30 del martes en UTC), cuando se calcula la racha, entonces ese día cuenta como lunes.

### H6. El docente consulta el progreso de cada niño

Como docente, quiero ver el progreso de cada niño de mi clase, para saber quién practica y quién necesita apoyo.

**Criterios de aceptación**

- Dado que un niño tiene dos intentos de 120 y 90 segundos, cuando el docente consulta su progreso, entonces su tiempo de juego es 210 segundos.
- Dado que un niño terminó la actividad 1 dos veces y la actividad 2 una vez, cuando el docente consulta su progreso, entonces ve 2 actividades completadas.
- Dado que un niño tiene una racha actual de 3 días y una racha más larga de 5 días, cuando el docente consulta su progreso, entonces ve los valores 3 y 5.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | La API permite crear, listar, consultar, actualizar y eliminar actividades con sus preguntas | H1 |
| RF2 | La API rechaza con 422 las actividades sin título, con menos de 5 preguntas, con preguntas de menos de 3 o más de 4 opciones o con la respuesta correcta fuera de las opciones | H1 |
| RF3 | Al iniciar con la base de datos vacía se cargan 1 clase, 3 niños y 3 actividades de 5 preguntas, una sola vez | H2 |
| RF4 | El niño entra con el código de la clase, su alias y uno de los 6 avatares | H3 |
| RF5 | Cada respuesta muestra si es correcta y cada actividad terminada guarda un intento | H4 |
| RF6 | La racha y los puntos se calculan con la regla de `specs/respuestas-cliente.md` y la fecha de Colombia | H5 |
| RF7 | El docente ve el tiempo de juego, las actividades completadas sin repetir, la racha actual y la racha más larga de cada niño | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | El niño no registra correo, contraseña ni datos personales | Revisión del modelo de datos: Nino solo tiene id, alias, avatar y clase_id |
| RNF2 | Todos los datos de ejemplo son ficticios y los alias no son nombres de personas | Revisión de `app/datos_iniciales.py` |
| RNF3 | La dirección de la base de datos se lee de la variable de entorno DATABASE_URL | Revisión de `app/db.py` |
| RNF4 | Cada cambio pasa Ruff y las pruebas antes de integrarse | Hook de pre-commit y CI en verde en el pull request |
| RNF5 | Las preguntas usan lenguaje adecuado para niños de 6 a 10 años y su respuesta correcta lo es | Tabla de revisión humana de las 15 preguntas |

## Casos límite

- Una actividad terminada a las 11:59 p. m. y otra a las 12:01 a. m. hora de Colombia cuentan en dos días distintos.
- Un día en el que el niño termina una actividad con 0 aciertos sí cuenta para la racha, porque la regla solo exige terminarla.
- Repetir la misma actividad el mismo día no suma puntos ni racha.
- La carga inicial ejecutada dos veces no duplica la clase, los niños ni las actividades.
- Actualizar una actividad reemplaza todas sus preguntas; no quedan preguntas huérfanas.

## Fuera de alcance

- Actividades que no sean preguntas con 3 o 4 opciones y una sola respuesta correcta, por ejemplo arrastrar elementos, tocar imágenes o registrar experimentos.
- Cuentas con correo o contraseña para los niños.
- Premios distintos de la racha y sus puntos, por ejemplo estrellas, niveles, insignias o tienda.
- Recuperar una racha perdida o pausarla en vacaciones.

## Criterios de terminado

- Todas las pruebas de `tests/aceptacion` pasan sin haber sido modificadas.
- `ruff check .` no reporta errores.
- El CI del pull request está en verde antes de fusionar.
- La aplicación publicada muestra las actividades del curso en `/api/actividades`.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿A qué país y versión de los estándares curriculares debe ajustarse el contenido? | Estándares Básicos de Competencias en Ciencias Naturales del MEN de Colombia (2004). En `dudas-encargo.md` quedó por definir; se fija en este taller |
| ¿A qué grados o edades se dirige la plataforma? | Niños de 6 a 10 años, con temas de los estándares de primero a tercero. En `dudas-encargo.md` quedó por definir |
| ¿Qué temas incluye el curso y en qué orden? | 1. Seres vivos y objetos inertes, 2. Los cinco sentidos, 3. El agua y sus estados (ver `specs/encargo.md`). En `dudas-encargo.md` quedó por definir |
| ¿Los fines de semana, festivos y vacaciones cuentan para la racha? | Cuentan todos los días del calendario, porque la regla del cliente dice que un día sin jugar reinicia la racha. En `dudas-encargo.md` quedó por definir |
