"""Pruebas unitarias del módulo, sin llamar al servidor de Ollama."""

from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from asistente import config
from asistente.corpus import cargar_corpus, listar_documentos, listar_secciones
from asistente.embeddings import normalizar, similitud_coseno
from asistente.herramientas import consultar_seccion
from asistente.salida import Respuesta


class PruebasConfiguracion(unittest.TestCase):
    def test_host_por_omision_es_bucle_local(self):
        """El valor efectivo es una URL HTTP de bucle local o el de OLLAMA_HOST."""
        host = config.OLLAMA_HOST
        self.assertTrue(host.startswith("http://"))
        if "OLLAMA_HOST" not in os.environ:
            self.assertIn("localhost", host)

    def test_data_dir_apunta_al_repo(self):
        self.assertEqual(config.DATA_DIR, REPO / "data")
        self.assertTrue(config.DATA_DIR.is_dir())


class PruebasCorpus(unittest.TestCase):
    def test_hay_tres_documentos_markdown(self):
        nombres = listar_documentos()
        self.assertEqual(
            nombres,
            [
                "guia_de_soporte_tecnico.md",
                "politica_de_teletrabajo.md",
                "procedimiento_de_reembolso_de_gastos.md",
            ],
        )

    def test_secciones_de_teletrabajo(self):
        secciones = listar_secciones("politica_de_teletrabajo.md")
        self.assertIn("Quién puede solicitarlo", secciones)
        self.assertIn("Días permitidos", secciones)

    def test_fragmentos_tienen_texto(self):
        fragmentos = cargar_corpus()
        self.assertGreaterEqual(len(fragmentos), 12)
        self.assertTrue(all(item.texto.strip() for item in fragmentos))


class PruebasHerramienta(unittest.TestCase):
    def test_consulta_una_seccion_existente(self):
        texto = consultar_seccion(
            "politica_de_teletrabajo.md", "Quién puede solicitarlo"
        )
        self.assertIn("almacén", texto)
        self.assertIn("recepción", texto)

    def test_consulta_inexistente_declara_no_consta(self):
        texto = consultar_seccion("politica_de_teletrabajo.md", "Vacaciones")
        self.assertIn("NO CONSTA", texto)


class PruebasSalida(unittest.TestCase):
    def test_esquema_acepta_las_tres_etiquetas(self):
        for etiqueta in ("PERMITIDO", "PROHIBIDO", "NO CONSTA"):
            respuesta = Respuesta.model_validate(
                {
                    "clasificacion": etiqueta,
                    "plazo": None,
                    "justificacion": "Prueba.",
                }
            )
            self.assertEqual(respuesta.clasificacion.value, etiqueta)

    def test_esquema_rechaza_una_etiqueta_ajena(self):
        with self.assertRaises(Exception):
            Respuesta.model_validate(
                {
                    "clasificacion": "APROBADO",
                    "plazo": None,
                    "justificacion": "Prueba.",
                }
            )


class PruebasEmbeddingsNumericos(unittest.TestCase):
    def test_normalizacion_tiene_norma_uno(self):
        vector = normalizar([3.0, 4.0])
        self.assertAlmostEqual(float((vector**2).sum() ** 0.5), 1.0)

    def test_coseno_de_un_vector_consigo_mismo_es_uno(self):
        self.assertAlmostEqual(similitud_coseno([1.0, 2.0, 3.0], [2.0, 4.0, 6.0]), 1.0)

    def test_coseno_de_vectores_ortogonales_es_cero(self):
        self.assertAlmostEqual(similitud_coseno([1.0, 0.0], [0.0, 2.0]), 0.0)


if __name__ == "__main__":
    unittest.main()
