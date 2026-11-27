"""Lectura genérica de un corpus de documentos en Markdown.

El formato esperado es un archivo por documento, con secciones de segundo
nivel (``## título``). El contenido concreto (una organización de ejemplo u
otro dominio) vive en ``data/`` y no en este módulo.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from asistente.config import DATA_DIR


@dataclass(frozen=True)
class Fragmento:
    """Un fragmento del corpus: un archivo y una de sus secciones."""

    archivo: str
    seccion: str
    texto: str

    @property
    def identificador(self) -> str:
        return f"{self.archivo} · {self.seccion}"


def _secciones_de_markdown(texto: str) -> list[tuple[str, str]]:
    """Divide un Markdown en pares (título de sección, cuerpo)."""
    lineas = texto.splitlines()
    titulo_actual = ""
    acopio: list[str] = []
    secciones: list[tuple[str, str]] = []

    def cerrar() -> None:
        cuerpo = "\n".join(acopio).strip()
        if titulo_actual or cuerpo:
            secciones.append((titulo_actual or "(inicio)", cuerpo))

    for linea in lineas:
        if linea.startswith("## "):
            cerrar()
            titulo_actual = linea[3:].strip()
            acopio = []
        else:
            acopio.append(linea)
    cerrar()
    return secciones


def cargar_corpus(data_dir: Path | None = None) -> list[Fragmento]:
    """Lee todos los ``.md`` de ``data_dir`` y los parte en secciones."""
    directorio = Path(data_dir) if data_dir is not None else DATA_DIR
    if not directorio.is_dir():
        raise FileNotFoundError(f"No se encontró el directorio de datos: {directorio}")

    fragmentos: list[Fragmento] = []
    for ruta in sorted(directorio.glob("*.md")):
        texto = ruta.read_text(encoding="utf-8")
        for titulo, cuerpo in _secciones_de_markdown(texto):
            fragmentos.append(
                Fragmento(archivo=ruta.name, seccion=titulo, texto=cuerpo)
            )
    return fragmentos


def listar_documentos(data_dir: Path | None = None) -> list[str]:
    """Devuelve los nombres de archivo Markdown del corpus, ordenados."""
    directorio = Path(data_dir) if data_dir is not None else DATA_DIR
    return [ruta.name for ruta in sorted(directorio.glob("*.md"))]


def listar_secciones(
    archivo: str, data_dir: Path | None = None
) -> list[str]:
    """Devuelve los títulos de sección de un archivo del corpus."""
    return [
        fragmento.seccion
        for fragmento in cargar_corpus(data_dir)
        if fragmento.archivo == archivo
    ]
