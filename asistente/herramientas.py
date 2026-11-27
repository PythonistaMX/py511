"""Herramienta de una ronda: devolver el texto de una sección de un documento.

La función es genérica: recibe el nombre del archivo y el título de la
sección. El modelo decide cuál consultar; este módulo no conoce el caso.
"""

from __future__ import annotations

from pathlib import Path

from asistente.corpus import cargar_corpus


def consultar_seccion(
    archivo: str,
    seccion: str,
    data_dir: Path | None = None,
) -> str:
    """Devuelve el texto de ``seccion`` en ``archivo``, o un aviso si no consta."""
    clave_archivo = archivo.strip()
    clave_seccion = seccion.strip().casefold()
    for fragmento in cargar_corpus(data_dir):
        if (
            fragmento.archivo == clave_archivo
            and fragmento.seccion.casefold() == clave_seccion
        ):
            return fragmento.texto
    disponibles = [
        f"{fragmento.archivo} · {fragmento.seccion}"
        for fragmento in cargar_corpus(data_dir)
    ]
    lista = ", ".join(disponibles) if disponibles else "(corpus vacío)"
    return (
        f"NO CONSTA la sección «{seccion}» en el archivo «{archivo}». "
        f"Secciones disponibles: {lista}."
    )


# Descripción que se pasa al modelo en el campo ``tools`` de la API.
HERRAMIENTA_CONSULTAR_SECCION = {
    "type": "function",
    "function": {
        "name": "consultar_seccion",
        "description": (
            "Devuelve el texto de una sección de un documento del corpus. "
            "Usa el nombre exacto del archivo y el título de la sección."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "archivo": {
                    "type": "string",
                    "description": "Nombre del archivo Markdown, por ejemplo politica_de_teletrabajo.md.",
                },
                "seccion": {
                    "type": "string",
                    "description": "Título de la sección de segundo nivel, sin el prefijo ##.",
                },
            },
            "required": ["archivo", "seccion"],
        },
    },
}

HERRAMIENTAS = {
    "consultar_seccion": consultar_seccion,
}
