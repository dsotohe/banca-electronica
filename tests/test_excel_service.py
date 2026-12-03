"""Tests unitarios de ExcelService (usan un Excel temporal)."""

import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import pandas as pd

from services.excel_service import ExcelService


class TestExcelService(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ruta = os.path.join(self.tmp.name, "t.xlsx")
        pd.DataFrame(
            {"Usuario": ["ana.diaz", "luis.mora"], "Balance Inicial": [100.0, 200.0]}
        ).to_excel(self.ruta, index=False, sheet_name="Sheet1")
        self.svc = ExcelService(self.ruta)

    def tearDown(self):
        self.tmp.cleanup()

    def test_una_fila_por_sesion(self):
        self.svc.guardar_sesion("ana.diaz", "1", "2026-01-01 10:00:00")
        self.svc.guardar_sesion(
            "ana.diaz", "1", "2026-01-01 10:00:00", "2026-01-01 10:05:00"
        )
        df = pd.read_excel(self.ruta, sheet_name="Sesiones")
        self.assertEqual(len(df), 1)
        self.assertEqual(df.iloc[0]["CierreSesion"], "2026-01-01 10:05:00")

    def test_dos_sesiones_dos_filas(self):
        for inicio, fin in (
            ("2026-01-01 10:00:00", "2026-01-01 10:05:00"),
            ("2026-01-01 11:00:00", "2026-01-01 11:05:00"),
        ):
            self.svc.guardar_sesion("ana.diaz", "1", inicio)
            self.svc.guardar_sesion("ana.diaz", "1", inicio, fin)
        df = pd.read_excel(self.ruta, sheet_name="Sesiones")
        self.assertEqual(len(df), 2)
        self.assertEqual(int(df["CierreSesion"].notna().sum()), 2)

    def test_sesiones_no_borran_usuarios(self):
        self.svc.guardar_sesion("ana.diaz", "1", "2026-01-01 10:00:00")
        self.assertEqual(len(self.svc.leer_usuarios()), 2)

    def test_movimientos_se_agregan(self):
        mov = {
            "usuario": "ana.diaz", "cliente": "Ana", "cuenta": "1",
            "movimiento": "Depósito", "monto": 10, "saldo_final": 110,
            "fecha": "2026-01-01", "hora": "10:00:00",
        }
        self.svc.guardar_movimiento(mov)
        self.svc.guardar_movimiento(mov)
        df = pd.read_excel(self.ruta, sheet_name="Movimientos")
        self.assertEqual(len(df), 2)

    def test_actualizar_balance(self):
        self.assertTrue(self.svc.actualizar_balance_usuario("ana.diaz", 555.0))
        df = self.svc.leer_usuarios()
        fila = df[df["Usuario"] == "ana.diaz"].iloc[0]
        self.assertEqual(float(fila["Balance Inicial"]), 555.0)

    def test_actualizar_balance_usuario_inexistente(self):
        self.assertFalse(self.svc.actualizar_balance_usuario("nadie", 1.0))


if __name__ == "__main__":
    unittest.main()
