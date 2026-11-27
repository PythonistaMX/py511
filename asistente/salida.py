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

    justificacion: str = Field(
        min_length=1,
        description="Breve justificación apoyada en el texto consultado.",
    )
    clasificacion: Clasificacion = Field(
        description="PERMITIDO, PROHIBIDO o NO CONSTA, según el documento consultado."
    )
    plazo: str | None = Field(
        description=(
            "Lapso de tiempo que el documento fija para la solicitud "
            "(por ejemplo, «cinco días hábiles»); null si el documento no fija ninguno."
        ),
    )
