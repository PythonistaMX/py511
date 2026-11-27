"""Función integradora ``responder(pregunta) -> Respuesta``.

El flujo es genérico: busca el fragmento más cercano en el corpus, pide al
modelo una salida con el esquema ``Respuesta`` y valida el JSON. Si la
validación falla, se reintenta una sola vez.
"""

from __future__ import annotations

import json

from ollama import Client
from pydantic import ValidationError

from asistente.config import MODELO_CHAT, OLLAMA_HOST, SEMILLA
from asistente.embeddings import buscar
from asistente.salida import Respuesta

INSTRUCCION = (
    "Clasifica la solicitud con una de estas etiquetas: PERMITIDO, PROHIBIDO "
    "o NO CONSTA. Usa únicamente el fragmento de documento que se te entrega. "
    "Si el fragmento no permite decidir, responde NO CONSTA. "
    "Devuelve solo un JSON con las claves clasificacion, plazo y justificacion. "
    "En plazo escribe el lapso de tiempo que cite el fragmento; "
    "si no cita ninguno, usa el valor null de JSON."
)


def _mensajes(pregunta: str, contexto: str) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": INSTRUCCION},
        {
            "role": "user",
            "content": (
                f"Fragmento consultado:\n{contexto}\n\nSolicitud:\n{pregunta}"
            ),
        },
    ]


def _una_llamada(
    cliente: Client,
    modelo: str,
    mensajes: list[dict[str, str]],
) -> str:
    respuesta = cliente.chat(
        model=modelo,
        messages=mensajes,
        format=Respuesta.model_json_schema(),
        think=False,
        options={"temperature": 0, "seed": SEMILLA},
    )
    return respuesta.message.content or ""


def responder(
    pregunta: str,
    modelo: str | None = None,
    host: str | None = None,
) -> Respuesta:
    """Clasifica una solicitud con el fragmento más cercano del corpus."""
    if not pregunta or not pregunta.strip():
        raise ValueError("La pregunta no puede estar vacía.")

    hallazgos = buscar(pregunta, host=host, k=1)
    if not hallazgos:
        return Respuesta(
            clasificacion="NO CONSTA",
            plazo=None,
            justificacion="El corpus no tiene fragmentos para consultar.",
        )

    fragmento, _puntuacion = hallazgos[0]
    contexto = f"{fragmento.identificador}\n{fragmento.texto}"
    cliente = Client(host=host or OLLAMA_HOST)
    modelo_chat = modelo or MODELO_CHAT
    mensajes = _mensajes(pregunta, contexto)

    crudo = _una_llamada(cliente, modelo_chat, mensajes)
    try:
        return Respuesta.model_validate_json(crudo)
    except ValidationError:
        reintento = mensajes + [
            {"role": "assistant", "content": crudo},
            {
                "role": "user",
                "content": (
                    "La salida no cumple el esquema. Devuelve solo un JSON "
                    "válido con clasificacion, plazo y justificacion."
                ),
            },
        ]
        crudo = _una_llamada(cliente, modelo_chat, reintento)
        return Respuesta.model_validate_json(crudo)
