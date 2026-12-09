"""Carga inicial del curso Ciencias.

Inserta una clase de ejemplo, 3 niños ficticios y 3 actividades de 5 preguntas, solo si la
base de datos no tiene ninguna clase. Así, reiniciar la aplicación no duplica el contenido.
Los temas siguen los Estándares Básicos de Competencias en Ciencias Naturales de primero a
tercero (MEN, 2004); ver specs/encargo.md. Todos los datos son ficticios.
"""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Nino, Pregunta
from app.servicios.docentes import crear_docente, hay_docentes

USUARIO_DOCENTE = "docente"

CLASE = {"nombre": "Exploradores de Ciencias", "codigo": "CIEN01"}

# Los alias son nombres de animales, no de personas.
# Los avatares son los de specs/respuestas-cliente.md.
NINOS = [
    {"alias": "Delfín Curioso", "avatar": "delfin"},
    {"alias": "Jaguar Valiente", "avatar": "jaguar"},
    {"alias": "Búho Sabio", "avatar": "buho"},
]

# Cada pregunta: (enunciado, opciones, respuesta correcta).
ACTIVIDADES = [
    {
        "titulo": "Seres vivos y objetos inertes",
        "descripcion": "Reconoce qué está vivo, qué no lo está y qué necesitan los seres vivos.",
        "orden": 1,
        "preguntas": [
            ("¿Cuál de estos es un ser vivo?", ["Piedra", "Árbol", "Silla", "Pelota"], "Árbol"),
            (
                "¿Cuál de estos es un objeto inerte, es decir, que no tiene vida?",
                ["Perro", "Mariposa", "Lápiz"],
                "Lápiz",
            ),
            (
                "¿Qué necesita una planta para vivir?",
                ["Agua y luz del sol", "Dulces", "Oscuridad total"],
                "Agua y luz del sol",
            ),
            (
                "¿Qué tienen en común todos los seres vivos?",
                ["Nacen, crecen y mueren", "Están hechos de plástico", "Nunca cambian"],
                "Nacen, crecen y mueren",
            ),
            ("¿En qué se convierte un renacuajo cuando crece?", ["Rana", "Pez", "Tortuga"], "Rana"),
        ],
    },
    {
        "titulo": "Los cinco sentidos",
        "descripcion": (
            "Descubre qué parte del cuerpo usamos para ver, oír, oler, saborear y tocar."
        ),
        "orden": 2,
        "preguntas": [
            (
                "¿Con qué parte del cuerpo escuchamos los sonidos?",
                ["Los oídos", "La nariz", "Las manos"],
                "Los oídos",
            ),
            (
                "¿Qué sentido usamos para saber si una sopa está salada?",
                ["El gusto", "La vista", "El oído"],
                "El gusto",
            ),
            (
                "¿Con qué parte del cuerpo sentimos el olor de las flores?",
                ["La nariz", "Los ojos", "La lengua"],
                "La nariz",
            ),
            (
                "¿Qué sentido nos ayuda a saber si algo es suave o áspero?",
                ["El tacto", "El olfato", "El gusto"],
                "El tacto",
            ),
            (
                "¿Qué usamos para ver los colores del arcoíris?",
                ["Los ojos", "Los oídos", "La piel", "La lengua"],
                "Los ojos",
            ),
        ],
    },
    {
        "titulo": "El agua y sus estados",
        "descripcion": "Observa cómo el agua cambia entre sólido, líquido y gas.",
        "orden": 3,
        "preguntas": [
            (
                "¿En qué estado está el agua cuando es hielo?",
                ["Sólido", "Líquido", "Gaseoso"],
                "Sólido",
            ),
            (
                "¿Qué le pasa a un cubo de hielo si lo dejamos al sol?",
                ["Se derrite", "Se vuelve más grande", "Se vuelve piedra"],
                "Se derrite",
            ),
            (
                "Cuando el agua hierve en una olla, ¿en qué se convierte el agua que sube?",
                ["Vapor", "Hielo", "Arena"],
                "Vapor",
            ),
            (
                "¿Qué hay que hacer para que el agua líquida se convierta en hielo?",
                ["Enfriarla mucho", "Calentarla", "Revolverla"],
                "Enfriarla mucho",
            ),
            (
                "¿En qué estado está el agua de la lluvia?",
                ["Líquido", "Sólido", "Gaseoso"],
                "Líquido",
            ),
        ],
    },
]


def cargar_datos_iniciales(sesion: Session) -> None:
    """Carga el contenido inicial si la base de datos no tiene ninguna clase."""
    if sesion.exec(select(Clase)).first() is not None:
        return

    clase = Clase(**CLASE)
    sesion.add(clase)
    sesion.flush()  # Asigna el id de la clase para usarlo en los niños.
    for nino in NINOS:
        sesion.add(Nino(**nino, clase_id=clase.id))

    for datos in ACTIVIDADES:
        actividad = Actividad(
            titulo=datos["titulo"], descripcion=datos["descripcion"], orden=datos["orden"]
        )
        sesion.add(actividad)
        sesion.flush()
        for enunciado, opciones, respuesta_correcta in datos["preguntas"]:
            sesion.add(
                Pregunta(
                    enunciado=enunciado,
                    opciones=opciones,
                    respuesta_correcta=respuesta_correcta,
                    actividad_id=actividad.id,
                )
            )
    sesion.commit()


def crear_docente_inicial(sesion: Session) -> None:
    """Crea el usuario docente con DOCENTE_CONTRASENA si la variable existe y no hay docentes.

    La contraseña se lee de la variable de entorno y solo se guarda su hash.
    """
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena or hay_docentes(sesion):
        return
    crear_docente(sesion, USUARIO_DOCENTE, contrasena)
