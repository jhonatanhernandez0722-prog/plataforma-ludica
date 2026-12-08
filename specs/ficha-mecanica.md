# Ficha de la mecánica: Racha diaria

> **Nota de reconstrucción (taller 8, 2026-12-07).** El archivo original (anexo C de la guía del taller 4) no estaba en el repositorio. Esta ficha se reconstruye con la regla que dio el cliente en `specs/respuestas-cliente.md`, que es obligatoria, y con las dudas de `specs/dudas-encargo.md`.

## Idea

El niño gana puntos cada día que termina al menos una actividad. Si juega días seguidos, su racha crece y cada día vale más puntos. La mecánica premia la constancia más que la velocidad o la cantidad de partidas.

## Regla

| Elemento | Valor |
| --- | --- |
| Qué hace contar un día | Terminar al menos una actividad completa ese día |
| Calendario | Fecha de Colombia (UTC-5) |
| Puntos por día jugado | 10 puntos base + 5 puntos extra por cada día de racha a partir del segundo, con un máximo de 25 extra |
| Varias actividades el mismo día | No aumentan la racha ni suman más puntos |
| Un día sin jugar | La racha vuelve a 1 cuando el niño vuelve a jugar |
| Qué se guarda | La racha actual y la racha más larga de cada niño |

## Puntos según el día de la racha

| Día de racha | 1 | 2 | 3 | 4 | 5 | 6 o más |
| --- | --- | --- | --- | --- | --- | --- |
| Puntos | 10 | 15 | 20 | 25 | 30 | 35 |

Fórmula: puntos = 10 + mínimo(5 × (día − 1), 25).

## Qué ve cada rol

- **Niño:** su racha actual, sus puntos del día y su racha más larga.
- **Docente:** la racha actual y la racha más larga de cada niño, junto con el tiempo de juego y las actividades completadas.

## Por qué sirve en un curso de Ciencias

Los temas de Ciencias se aprenden mejor con práctica corta y frecuente. La racha invita a volver cada día sin castigar los errores: un día cuenta aunque el niño no acierte todas las preguntas.
