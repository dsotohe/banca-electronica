"""Tests unitarios de la carga de configuración."""

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from configuracion import cargar_config, ruta_excel


class TestConfiguracion(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def _escribir(self, contenido: str) -> Path:
        ruta = Path(self.tmp.name) / "settings.json"
        ruta.write_text(contenido, encoding="utf-8")
        return ruta

    def test_sin_archivo_usa_valores_por_defecto(self):
        cfg = cargar_config(Path(self.tmp.name) / "no_existe.json")
        self.assertEqual(cfg["app_name"], "Banca Electrónica")
        self.assertTrue(cfg["ui"]["use_colors"])

    def test_archivo_sobrescribe_y_completa_con_defaults(self):
        ruta = self._escribir(json.dumps({"app_name": "Mi Banco", "ui": {"use_colors": False}}))
        cfg = cargar_config(ruta)
        self.assertEqual(cfg["app_name"], "Mi Banco")
        self.assertFalse(cfg["ui"]["use_colors"])
        self.assertTrue(cfg["ui"]["clear_screen"])
        self.assertEqual(cfg["sheets"]["sesiones"], "Sesiones")

    def test_json_invalido_usa_valores_por_defecto(self):
        cfg = cargar_config(self._escribir("{esto no es json"))
        self.assertEqual(cfg["version"], "1.0.0")

    def test_nombre_simple_se_busca_en_data(self):
        ruta = ruta_excel({"excel_file": "x.xlsx"})
        self.assertTrue(ruta.endswith(os.path.join("data", "x.xlsx")))

    def test_ruta_relativa_con_carpeta_parte_de_la_raiz(self):
        ruta = ruta_excel({"excel_file": "otra/x.xlsx"})
        self.assertTrue(ruta.endswith(os.path.join("otra", "x.xlsx")))
        self.assertNotIn(os.path.join("data", "otra"), ruta)

    def test_ruta_absoluta_se_respeta(self):
        absoluta = os.path.join(self.tmp.name, "datos.xlsx")
        self.assertEqual(ruta_excel({"excel_file": absoluta}), absoluta)


if __name__ == "__main__":
    unittest.main()
