# Encargo del curso

Curso: Ciencias. Mecánica: Racha diaria.

> **Nota de reconstrucción (taller 8, 2026-12-07).** El archivo original del encargo (anexo B de la guía del taller 4) no estaba en el repositorio. Este documento lo reconstruye a partir de lo que sí estaba registrado: `AGENTS.md`, `app/proyecto.py`, `specs/dudas-encargo.md` y las respuestas del cliente (`specs/respuestas-cliente.md`). La sección «Temas del curso» no viene del cliente: es una decisión del desarrollador, apoyada en los Estándares Básicos de Competencias del MEN, y se registra como supuesto en `specs/spec.md`.

## Qué pide el cliente

Una plataforma web lúdica de cursos para niños. El curso es **Ciencias** y la mecánica de juego es la **Racha diaria**: el niño gana más puntos cuando practica varios días seguidos.

## Usuarios

| Rol | Cómo entra | Qué hace |
| --- | --- | --- |
| Docente | Panel del docente | Gestiona las actividades del curso y consulta el progreso de cada niño |
| Niño | Código de la clase, su alias y un avatar, sin correo | Resuelve actividades y mantiene su racha |

## Condiciones

- El niño no usa correo ni datos personales: entra con el código de la clase, elige su alias y elige un avatar.
- Todos los datos de ejemplo son ficticios.
- La aplicación funciona en el navegador del celular o del computador.

## Temas del curso (definidos en el taller 8)

El encargo nombra el curso, pero no lista sus temas (duda 3 de `specs/dudas-encargo.md`). Para el MVP se toman tres temas de los Estándares Básicos de Competencias en Ciencias Naturales de primero a tercero (MEN, 2004, pp. 132-133):

| N.º | Tema | Estándar del MEN en el que se apoya | Ejemplo de pregunta |
| --- | --- | --- | --- |
| 1 | Seres vivos y objetos inertes | «Describo características de seres vivos y objetos inertes, establezco semejanzas y diferencias entre ellos y los clasifico» | ¿Cuál de estos es un ser vivo? Piedra, Árbol, Silla. Respuesta: Árbol |
| 2 | Los cinco sentidos | «Establezco relaciones entre las funciones de los cinco sentidos» | ¿Con qué parte del cuerpo escuchamos los sonidos? Los oídos, La nariz, Las manos. Respuesta: Los oídos |
| 3 | El agua y sus estados | «Identifico diferentes estados físicos de la materia (el agua, por ejemplo) y verifico causas para cambios de estado» | ¿En qué estado está el agua cuando es hielo? Sólido, Líquido, Gaseoso. Respuesta: Sólido |

## Fuente

Ministerio de Educación Nacional. (2004). *Estándares Básicos de Competencias en Ciencias Naturales y Ciencias Sociales* (Serie Guías n.º 7). MEN.
