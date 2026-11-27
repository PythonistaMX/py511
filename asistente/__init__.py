"""Piezas reutilizables del módulo de consulta con un modelo local en Ollama.

El corpus, el esquema de salida y las herramientas se leen de la configuración
y de ``data/``. Cambiar esos parámetros basta para aplicar el mismo patrón a
otro dominio.
"""

from asistente.responder import responder
from asistente.salida import Respuesta

__all__ = ["responder", "Respuesta"]
