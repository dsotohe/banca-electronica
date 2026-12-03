"""Tests unitarios de la interfaz de menú."""

import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from models.persona import Cliente
from ui.menu import MenuUI


def capturar(funcion, *args):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        funcion(*args)
    return buffer.getvalue()


class TestMenuUI(unittest.TestCase):
    def test_sin_colores_no_emite_codigos_ansi(self):
        ui = MenuUI(use_colors=False)
        self.assertEqual(capturar(ui.mostrar_error, "falló"), "falló\n")

    def test_con_colores_emite_codigos_ansi(self):
        ui = MenuUI(use_colors=True)
        self.assertIn("\x1b[", capturar(ui.mostrar_error, "falló"))

    def test_encabezado_usa_el_nombre_de_la_app(self):
        ui = MenuUI(app_name="Mi Banco", use_colors=False)
        cliente = Cliente("Ana", "Díaz", "123", 0)
        salida = capturar(ui.mostrar_encabezado, cliente)
        self.assertIn("=== MI BANCO ===", salida)
        self.assertIn("Ana Díaz", salida)

    def test_limpiar_pantalla_desactivada_no_imprime(self):
        ui = MenuUI(clear_screen=False)
        self.assertEqual(capturar(ui.limpiar_pantalla), "")

    def test_menu_lista_las_cuatro_opciones(self):
        salida = capturar(MenuUI(use_colors=False).mostrar_menu)
        for linea in ("1. Realizar Depósito", "2. Realizar Retiro", "3. Revisar saldo", "4. Cerrar sesión"):
            self.assertIn(linea, salida)


if __name__ == "__main__":
    unittest.main()
