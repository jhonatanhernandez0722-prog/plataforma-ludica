# Contrato de la mecánica: Racha diaria

Las reglas, con sus valores, están en la sección Regla de la mecánica de specs/respuestas-cliente.md. Este contrato fija los nombres que usan la prueba tests/aceptacion/test_mecanica_racha.py y el resto del código.

## Modelos nuevos

Ninguno. La racha se calcula a partir de la fecha de los intentos, que se guarda en hora de Colombia.

## Funciones de app/servicios/mecanica.py

- `puntos_del_dia(dia_de_racha) -> int`: 10 + 5 × (dia_de_racha − 1), con un máximo de 35.
- `estado_racha(sesion, nino_id, hoy) -> dict`: devuelve `{"racha_actual": 3, "racha_mas_larga": 3, "puntos": 45}`. hoy es un objeto date. Se cuentan los días distintos con intentos, según `fecha.date()`. Cada día jugado suma los puntos de su posición en la racha de ese momento. La racha actual sigue viva si el último día jugado es hoy o ayer; si es anterior, la racha actual se muestra como 0 hasta que el niño vuelva a jugar, y al jugar vuelve a 1.
- `al_registrar_intento(sesion, nino_id) -> None`: no hace nada.
- `progreso(sesion, nino_id) -> dict`: devuelve `estado_racha` con la fecha de hoy en Colombia, que entrega `hoy_colombia()` de app/servicios/fechas.py; si esa función no existe, se agrega en ese archivo.

## Endpoint

GET /api/progreso responde 200 con el resultado de `progreso` para el niño de la sesión, o 401 sin sesión.

## Pantallas

- /juego muestra la racha actual, la racha más larga y los puntos del niño.
- Al terminar una actividad, la pantalla muestra la racha actualizada.
