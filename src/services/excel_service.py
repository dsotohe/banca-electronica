"""Servicio de persistencia en Excel para movimientos y sesiones."""

import os
from typing import Optional

import pandas as pd
from openpyxl import Workbook, load_workbook

# Raíz del proyecto: .../src/services/excel_service.py -> subir 3 niveles
RUTA_DEFAULT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "data",
    "usuarios_ejemplo.xlsx",
)

HOJAS_DEFAULT = {"movimientos": "Movimientos", "sesiones": "Sesiones"}

COLUMNAS_MOV = [
    "usuario", "cliente", "cuenta", "movimiento",
    "monto", "saldo_final", "fecha", "hora",
]
COLUMNAS_SES = ["Usuario", "Cuenta", "InicioSesion", "CierreSesion"]


class ExcelService:
    """Gestiona la lectura y escritura de datos en archivos Excel."""

    def __init__(
        self, archivo_excel: Optional[str] = None, hojas: Optional[dict] = None
    ):
        self.archivo_excel = archivo_excel or RUTA_DEFAULT
        self.hojas = {**HOJAS_DEFAULT, **(hojas or {})}

    def _abrir(self):
        """Abre el libro existente o crea uno nuevo."""
        if os.path.exists(self.archivo_excel):
            return load_workbook(self.archivo_excel)
        carpeta = os.path.dirname(self.archivo_excel)
        if carpeta:
            os.makedirs(carpeta, exist_ok=True)
        wb = Workbook()
        wb.remove(wb.active)
        return wb

    @staticmethod
    def _hoja(wb, nombre: str, columnas: list):
        """Devuelve la hoja; si no existe la crea con encabezados."""
        if nombre in wb.sheetnames:
            return wb[nombre]
        ws = wb.create_sheet(nombre)
        ws.append(columnas)
        return ws

    def guardar_movimiento(
        self, movimiento: dict, hoja: Optional[str] = None
    ) -> None:
        """Agrega un movimiento al final de la hoja de movimientos."""
        wb = self._abrir()
        ws = self._hoja(wb, hoja or self.hojas["movimientos"], COLUMNAS_MOV)
        ws.append([movimiento.get(c) for c in COLUMNAS_MOV])
        wb.save(self.archivo_excel)

    def guardar_sesion(
        self,
        usuario: str,
        cuenta: str,
        inicio: str,
        fin: Optional[str] = None,
        hoja: Optional[str] = None,
    ) -> None:
        """Registra una sesión: una fila por sesión (inicio y cierre en la misma fila)."""
        wb = self._abrir()
        ws = self._hoja(wb, hoja or self.hojas["sesiones"], COLUMNAS_SES)
        if fin:
            # Cierre: completar la fila abierta de esa sesión (más reciente primero)
            for fila in range(ws.max_row, 1, -1):
                if (
                    str(ws.cell(fila, 1).value) == str(usuario)
                    and str(ws.cell(fila, 3).value) == str(inicio)
                    and not ws.cell(fila, 4).value
                ):
                    ws.cell(fila, 4).value = fin
                    wb.save(self.archivo_excel)
                    return
        ws.append([usuario, cuenta, inicio, fin])
        wb.save(self.archivo_excel)

    def leer_usuarios(self, hoja=0) -> Optional[pd.DataFrame]:
        """Lee los usuarios; devuelve None si hay error."""
        if not os.path.exists(self.archivo_excel):
            return None
        try:
            return pd.read_excel(self.archivo_excel, sheet_name=hoja)
        except (FileNotFoundError, OSError, ValueError):
            return None

    def actualizar_balance_usuario(
        self, usuario_id: str, nuevo_balance: float, hoja=0
    ) -> bool:
        """Actualiza 'Balance Inicial' del usuario. True si se guardó."""
        if not os.path.exists(self.archivo_excel):
            return False
        try:
            wb = load_workbook(self.archivo_excel)
            ws = wb.worksheets[hoja] if isinstance(hoja, int) else wb[hoja]
            encabezados = [c.value for c in ws[1]]
            if "Usuario" not in encabezados or "Balance Inicial" not in encabezados:
                return False
            col_u = encabezados.index("Usuario") + 1
            col_b = encabezados.index("Balance Inicial") + 1
            for fila in range(2, ws.max_row + 1):
                if str(ws.cell(fila, col_u).value) == str(usuario_id):
                    ws.cell(fila, col_b).value = float(nuevo_balance)
                    wb.save(self.archivo_excel)
                    return True
            return False
        except (KeyError, IndexError, ValueError, OSError):
            return False
