// Pantalla de una actividad. El servidor revisa cada respuesta: este script nunca recibe
// la respuesta correcta antes de que el niño responda.

const contenedor = document.getElementById("juego");
const actividadId = contenedor.dataset.actividad;
const cajaPregunta = document.getElementById("pregunta");
const cajaProgreso = document.getElementById("progreso");
const cajaRetro = document.getElementById("retroalimentacion");
const botonSiguiente = document.getElementById("siguiente");
const cajaRacha = document.getElementById("racha");

let preguntas = [];
let indice = 0;
let aciertos = 0;
const inicio = Date.now();

async function pedir(url, opciones = {}) {
  const respuesta = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...opciones,
  });
  if (respuesta.status === 401) {
    window.location.href = "/entrar";
    throw new Error("Sin sesión");
  }
  return respuesta.json();
}

function mostrarPregunta() {
  const pregunta = preguntas[indice];
  cajaProgreso.textContent = `Pregunta ${indice + 1} de ${preguntas.length}`;
  cajaRetro.hidden = true;
  botonSiguiente.hidden = true;
  cajaPregunta.innerHTML = "";

  const enunciado = document.createElement("p");
  enunciado.className = "enunciado";
  enunciado.textContent = pregunta.enunciado;
  cajaPregunta.appendChild(enunciado);

  const opciones = document.createElement("div");
  opciones.className = "opciones";
  for (const opcion of pregunta.opciones) {
    const boton = document.createElement("button");
    boton.type = "button";
    boton.className = "boton opcion-juego";
    boton.textContent = opcion;
    boton.addEventListener("click", () => responder(pregunta, opcion, boton));
    opciones.appendChild(boton);
  }
  cajaPregunta.appendChild(opciones);
}

async function responder(pregunta, opcion, boton) {
  for (const otro of cajaPregunta.querySelectorAll("button")) otro.disabled = true;
  const revision = await pedir(`/api/actividades/${actividadId}/respuestas`, {
    method: "POST",
    body: JSON.stringify({ pregunta_id: pregunta.id, respuesta: opcion }),
  });
  if (revision.correcta) {
    aciertos += 1;
    boton.classList.add("acierto");
    cajaRetro.textContent = "¡Muy bien!";
    cajaRetro.className = "retroalimentacion bien";
  } else {
    boton.classList.add("error");
    cajaRetro.textContent = `La respuesta correcta es: ${revision.respuesta_correcta}`;
    cajaRetro.className = "retroalimentacion mal";
  }
  cajaRetro.hidden = false;
  botonSiguiente.textContent = indice + 1 < preguntas.length ? "Siguiente" : "Ver resultado";
  botonSiguiente.hidden = false;
}

async function terminar() {
  const duracion = Math.round((Date.now() - inicio) / 1000);
  const intento = await pedir("/api/intentos", {
    method: "POST",
    body: JSON.stringify({
      actividad_id: Number(actividadId),
      aciertos,
      total: preguntas.length,
      duracion_segundos: duracion,
    }),
  });
  cajaProgreso.textContent = "¡Terminaste!";
  cajaRetro.hidden = true;
  botonSiguiente.hidden = true;
  cajaPregunta.innerHTML = "";
  const resultado = document.createElement("p");
  resultado.className = "resultado";
  resultado.textContent = `Acertaste ${intento.aciertos} de ${intento.total} preguntas (${intento.porcentaje} %).`;
  cajaPregunta.appendChild(resultado);
  const volver = document.createElement("a");
  volver.className = "boton boton-principal";
  volver.href = "/juego";
  volver.textContent = "Volver a mis actividades";
  cajaPregunta.appendChild(volver);
  await mostrarRacha();
}

// Racha diaria: después de registrar el intento se pide el estado actualizado al servidor.
async function mostrarRacha() {
  const racha = await pedir("/api/progreso");
  const datos = [
    [`🔥 ${racha.racha_actual}`, racha.racha_actual === 1 ? "día de racha" : "días de racha"],
    [`🏆 ${racha.racha_mas_larga}`, "Racha más larga"],
    [`⭐ ${racha.puntos}`, "Puntos"],
  ];
  cajaRacha.innerHTML = "";
  for (const [valor, etiqueta] of datos) {
    const caja = document.createElement("div");
    const numero = document.createElement("span");
    numero.className = "racha-valor";
    numero.textContent = valor;
    const texto = document.createElement("span");
    texto.textContent = etiqueta;
    caja.append(numero, texto);
    cajaRacha.appendChild(caja);
  }
  cajaRacha.hidden = false;
}

botonSiguiente.addEventListener("click", () => {
  indice += 1;
  if (indice < preguntas.length) mostrarPregunta();
  else terminar();
});

pedir(`/api/actividades/${actividadId}/jugar`).then((actividad) => {
  preguntas = actividad.preguntas;
  mostrarPregunta();
});
