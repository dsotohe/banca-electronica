"""
Tests unitarios para la clase Cliente (datos y propiedades).
"""

import unittest
import sys
from pathlib import Path

project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root / "src"))

from models.persona import Cliente, Persona


class TestPersona(unittest.TestCase):
    """Tests para la clase Persona."""

    def test_nombre_completo(self):
        """Prueba nombre_completo con nombre y apellido."""
        p = Persona(nombre="Ana", apellido="García")
        self.assertEqual(p.nombre_completo(), "Ana García")

    def test_nombre_completo_sin_apellido(self):
        """Prueba nombre_completo con apellido vacío."""
        p = Persona(nombre="Ana", apellido="")
        self.assertEqual(p.nombre_completo(), "Ana")


class TestClienteDatos(unittest.TestCase):
    """Tests para datos y propiedades de Cliente."""

    def setUp(self):
        self.cliente = Cliente(
            nombre="María",
            apellido="López",
            numero_de_cta="987654",
            balance=500.0,
            usuario="maria.lopez",
        )

    def test_atributos_iniciales(self):
        """Prueba que los atributos se inicialicen correctamente."""
        self.assertEqual(self.cliente.nombre, "María")
        self.assertEqual(self.cliente.apellido, "López")
        self.assertEqual(self.cliente.numero_de_cta, "987654")
        self.assertEqual(self.cliente.balance, 500.0)
        self.assertEqual(self.cliente.usuario, "maria.lopez")

    def test_balance_default_cero(self):
        """Prueba que el balance por defecto sea cero."""
        c = Cliente(nombre="X", apellido="Y", numero_de_cta="001")
        self.assertEqual(c.balance, 0.0)

    def test_usuario_default(self):
        """Prueba que el usuario se genere por defecto."""
        c = Cliente(nombre="Carlos", apellido="Ruiz", numero_de_cta="002")
        self.assertEqual(c.usuario, "carlos.ruiz")

    def test_str_contiene_datos(self):
        """Prueba que __str__ contenga nombre, cuenta y saldo."""
        s = str(self.cliente)
        self.assertIn("María", s)
        self.assertIn("987654", s)
        self.assertIn("500.00", s)


if __name__ == "__main__":
    unittest.main()