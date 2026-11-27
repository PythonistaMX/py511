"""Embeddings, normalización y búsqueda por similitud coseno en memoria.

El cálculo es independiente del dominio: recibe textos, pide vectores al
servidor de Ollama y devuelve el fragmento más cercano a la consulta.
"""

from __future__ import annotations

from typing import Sequence

import numpy as np
from ollama import Client

from asistente.config import MODELO_EMBEDDINGS, OLLAMA_HOST
from asistente.corpus import Fragmento, cargar_corpus


def normalizar(vector: Sequence[float]) -> np.ndarray:
    """Devuelve el vector dividido por su norma euclidiana.

    Si la norma es cero, se devuelve el mismo vector como arreglo.
    """
    arreglo = np.asarray(vector, dtype=np.float64)
    norma = np.linalg.norm(arreglo)
    if norma == 0:
        return arreglo
    return arreglo / norma


def similitud_coseno(a: Sequence[float], b: Sequence[float]) -> float:
    """Similitud coseno entre dos vectores, usando vectores normalizados."""
    return float(np.dot(normalizar(a), normalizar(b)))


def incrustar(
    textos: str | Sequence[str],
    modelo: str | None = None,
    host: str | None = None,
) -> list[list[float]]:
    """Pide al servidor los *embeddings* de uno o varios textos."""
    cliente = Client(host=host or OLLAMA_HOST)
    respuesta = cliente.embed(model=modelo or MODELO_EMBEDDINGS, input=textos)
    return list(respuesta.embeddings)


def buscar(
    pregunta: str,
    fragmentos: Sequence[Fragmento] | None = None,
    modelo: str | None = None,
    host: str | None = None,
    k: int = 1,
) -> list[tuple[Fragmento, float]]:
    """Devuelve los ``k`` fragmentos del corpus más cercanos a ``pregunta``."""
    corpus = list(fragmentos) if fragmentos is not None else cargar_corpus()
    if not corpus:
        return []
    textos = [f"{item.identificador}\n{item.texto}" for item in corpus]
    vectores = incrustar(textos, modelo=modelo, host=host)
    consulta = incrustar(pregunta, modelo=modelo, host=host)[0]
    puntuaciones = [
        (item, similitud_coseno(consulta, vector))
        for item, vector in zip(corpus, vectores, strict=True)
    ]
    puntuaciones.sort(key=lambda par: par[1], reverse=True)
    return puntuaciones[: max(1, k)]
