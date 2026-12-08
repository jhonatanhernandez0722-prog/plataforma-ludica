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
| GET | /api/actividades | Lista las actividades ordenadas por orden, con sus preguntas | 200 |
| POST | /api/actividades | Crea una actividad con al menos 5 preguntas de 3 o 4 opciones | 201, o 422 si los datos no cumplen el contrato |
| GET | /api/actividades/{id} | Consulta una actividad con sus preguntas | 200, o 404 |
| PUT | /api/actividades/{id} | Reemplaza título, descripción, orden y preguntas | 200, 404 o 422 |
| DELETE | /api/actividades/{id} | Elimina la actividad y sus preguntas | 204, o 404 |

## Decisiones

Cada decisión importante se registra como ADR en `specs/adr/`.
