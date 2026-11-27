"""Esquema de salida validado por el código.

La clasificación PERMITIDO / PROHIBIDO / NO CONSTA, el plazo y la
justificación son el contrato del módulo. El dominio concreto (qué se
permite o se prohíbe) lo aportan los documentos de ``data/``.
"""

from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, Field


class Clasificacion(str, Enum):
    """Etiqueta cerrada que el modelo debe devolver."""

    PERMITIDO = "PERMITIDO"
    PROHIBIDO = "PROHIBIDO"
    NO_CONSTA = "NO CONSTA"


class Respuesta(BaseModel):
    """Salida del módulo ``responder()``."""

    clasificacion: Clasificacion = Field(
        description="PERMITIDO, PROHIBIDO o NO CONSTA, según el documento consultado."
    )
    plazo: str | None = Field(
        default=None,
        description="Plazo citado en el documento, si existe; en caso contrario, nulo.",
    )
    justificacion: str = Field(
        description="Breve justificación apoyada en el texto consultado."
    )
