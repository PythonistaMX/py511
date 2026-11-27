"""Parámetros del módulo: servidor, modelos y directorio de documentos.

Los valores se leen de variables de entorno para poder cambiar el dominio
sin editar el código. Si no existen, se usan valores locales seguros.
"""

from __future__ import annotations

import os
from pathlib import Path

# Dirección del servidor de Ollama. El valor por omisión es el bucle local.
OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
if not OLLAMA_HOST.startswith("http"):
    OLLAMA_HOST = f"http://{OLLAMA_HOST}"

# Modelos verificados el 27-nov-2026 contra la biblioteca de Ollama.
# Familia qwen3: el de 1.7b cubre chat, salida estructurada y herramientas;
# qwen3-embedding:0.6b cubre la búsqueda en memoria.
MODELO_CHAT = os.environ.get("PY511_MODELO_CHAT", "qwen3:1.7b")
MODELO_EMBEDDINGS = os.environ.get("PY511_MODELO_EMBEDDINGS", "qwen3-embedding:0.6b")

# Corpus de documentos. Por omisión, la carpeta data/ del repositorio.
DATA_DIR = Path(
    os.environ.get(
        "PY511_DATA_DIR",
        Path(__file__).resolve().parents[1] / "data",
    )
)

# Semilla por omisión para las demostraciones de reproducibilidad.
SEMILLA = int(os.environ.get("PY511_SEMILLA", "7"))
