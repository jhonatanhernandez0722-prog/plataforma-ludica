# Plan técnico

## Arquitectura

Capas: rutas, servicios, modelos y plantillas.

## Modelo de datos

Cinco entidades con nombres sin tildes ni ñ. En cada relación uno a muchos, la clave foránea está en la entidad del lado «muchos».

```mermaid
erDiagram
    Clase ||--o{ Nino : tiene
    Actividad ||--o{ Pregunta : contiene
    Nino ||--o{ Intento : hace
    Actividad ||--o{ Intento : recibe

    Clase {
        int id PK
        str nombre
        str codigo UK
    }
    Nino {
        int id PK
        str alias
        str avatar
        int clase_id FK
    }
    Actividad {
        int id PK
        str titulo
        str descripcion
        int orden
    }
    Pregunta {
        int id PK
        str enunciado
        json opciones
        str respuesta_correcta
        int actividad_id FK
    }
    Intento {
        int id PK
        int nino_id FK
        int actividad_id FK
        int aciertos
        int total
        int duracion_segundos
        datetime fecha
    }
```

| Relación | Tipo | Se implementa con |
| --- | --- | --- |
| Una clase tiene muchos niños | Uno a muchos | El campo clase_id en Nino |
| Una actividad tiene muchas preguntas | Uno a muchos | El campo actividad_id en Pregunta |
| Un niño hace muchos intentos | Uno a muchos | El campo nino_id en Intento |
| Una actividad recibe muchos intentos | Uno a muchos | El campo actividad_id en Intento |

## Contrato de API

| Método | Ruta | Descripción | Respuesta |
| --- | --- | --- | --- |
| GET | /salud | Estado del servicio | 200 |

## Decisiones

Cada decisión importante se registra como ADR en `specs/adr/`.
