"""
Tests unitarios para la clase Cliente (operaciones de cuenta).
"""

import unittest
import sys
from pathlib import Path

# Añadir src al path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root / "src"))

from models.persona import Cliente


class TestCliente(unittest.TestCase):
    """Tests para la clase Cliente."""

    def setUp(self):
        """Crea un cliente de prueba antes de cada test."""
        self.cliente = Cliente(
            nombre="Juan",
            apellido="Pérez",
            numero_de_cta="123456",
            balance=1000.0,
            usuario="juan.perez",
        )

    def test_deposito_valido(self):
        """Prueba un depósito con monto válido."""
        resultado = self.cliente.depositar(500.0)
        self.assertTrue(resultado["exito"])
        self.assertEqual(self.cliente.balance, 1500.0)
        self.assertEqual(len(self.cliente.movimientos), 1)

    def test_deposito_cero(self):
        """Prueba depósito con monto cero (debe fallar)."""
        resultado = self.cliente.depositar(0)
        self.assertFalse(resultado["exito"])
        self.assertEqual(self.cliente.balance, 1000.0)

    def test_deposito_negativo(self):
        """Prueba depósito con monto negativo (debe fallar)."""
        resultado = self.cliente.depositar(-100)
        self.assertFalse(resultado["exito"])
        self.assertEqual(self.cliente.balance, 1000.0)

    def test_deposito_texto(self):
        """Prueba depósito con texto en lugar de número."""
        resultado = self.cliente.depositar("abc")
        self.assertFalse(resultado["exito"])

    def test_retiro_valido(self):
        """Prueba un retiro con monto válido."""
        resultado = self.cliente.retirar(300.0)
        self.assertTrue(resultado["exito"])
        self.assertEqual(self.cliente.balance, 700.0)

    def test_retiro_insuficiente(self):
        """Prueba retiro con fondos insuficientes."""
        resultado = self.cliente.retirar(2000.0)
        self.assertFalse(resultado["exito"])
        self.assertEqual(self.cliente.balance, 1000.0)

    def test_retiro_cero(self):
        """Prueba retiro con monto cero."""
        resultado = self.cliente.retirar(0)
        self.assertFalse(resultado["exito"])

    def test_verificar_saldo_suficiente(self):
        """Prueba verificar con saldo suficiente."""
        self.assertTrue(self.cliente.verificar(500.0))

    def test_verificar_saldo_insuficiente(self):
        """Prueba verificar con saldo insuficiente."""
        self.assertFalse(self.cliente.verificar(2000.0))

    def test_nombre_completo(self):
        """Prueba el método nombre_completo."""
        self.assertEqual(self.cliente.nombre_completo(), "Juan Pérez")

    def test_movimientos_se_registran(self):
        """Prueba que los movimientos se registren correctamente."""
        self.cliente.depositar(200)
        self.cliente.retirar(50)
        self.assertEqual(len(self.cliente.movimientos), 2)
        self.assertEqual(self.cliente.movimientos[0]["movimiento"], "Depósito")
        self.assertEqual(self.cliente.movimientos[1]["movimiento"], "Retiro")


if __name__ == "__main__":
    unittest.main()