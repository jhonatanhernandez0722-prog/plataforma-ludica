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
