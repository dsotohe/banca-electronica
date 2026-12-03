"""Tests unitarios del hash de contraseñas."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from services.seguridad import hashear_password, verificar_password


class TestSeguridad(unittest.TestCase):
    def test_hash_no_contiene_texto_plano(self):
        h = hashear_password("clave123")
        self.assertNotIn("clave123", h)
        self.assertTrue(h.startswith("pbkdf2_sha256$"))

    def test_password_correcta(self):
        self.assertTrue(verificar_password("clave123", hashear_password("clave123")))

    def test_password_incorrecta(self):
        self.assertFalse(verificar_password("otra", hashear_password("clave123")))

    def test_misma_password_genera_hashes_distintos(self):
        self.assertNotEqual(hashear_password("x"), hashear_password("x"))

    def test_valores_invalidos_no_autentican(self):
        for valor in (None, float("nan"), "", "texto-plano", 123):
            self.assertFalse(verificar_password("clave123", valor))


if __name__ == "__main__":
    unittest.main()
