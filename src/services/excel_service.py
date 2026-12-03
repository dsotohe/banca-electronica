"""Servicio de persistencia en Excel para movimientos y sesiones."""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Optional

import pandas as pd
from openpyxl import load_workbook


class ExcelService:
    """Gestiona la lectura y escritura de datos en archivos Excel."""

    def __init__(self, archivo_excel: Optional[str] = None):
        if archivo_excel is None:
            # Leer configuración si existe
            config_path = (
                Path(__file__).resolve().parent.parent.parent / "config" / "settings.json"
            )
            if config_path.exists():
                try:
                    with open(config_path, "r", encoding="utf-8") as f:
                        config = json.load(f)
                    archivo_excel = config.get("excel_file", "data/usuarios_ejemplo.xlsx")
                except (json.JSONDecodeError, OSError):
                    archivo_excel = "data/usuarios_ejemplo.xlsx"
            else:
                archivo_excel = "data/usuarios_ejemplo.xlsx"
        self.archivo_excel = archivo_excel

    def guardar_movimiento(self, movimiento: dict, hoja: str = "Movimientos") -> None:
        """
        Guarda un movimiento en una hoja del archivo Excel.

        Args:
            movimiento: Diccionario con los datos del movimiento.
            hoja: Nombre de la hoja donde guardar.
        """
        df_mov = pd.DataFrame([movimiento])

        if os.path.exists(self.archivo_excel):
            try:
                book = load_workbook(self.archivo_excel)
            except (FileNotFoundError, OSError):
                self._crear_archivo_con_hoja(df_mov, hoja)
                return

            if hoja in book.sheetnames:
                sheet = book[hoja]
                for fila in df_mov.to_numpy().tolist():
                    sheet.append(fila)
                book.save(self.archivo_excel)
            else:
                with pd.ExcelWriter(
                    self.archivo_excel, engine="openpyxl", mode="a"
                ) as writer:
                    df_mov.to_excel(writer, sheet_name=hoja, index=False)
        else:
            self._crear_archivo_con_hoja(df_mov, hoja)

    def guardar_sesion(
        self,
        usuario: str,
        cuenta: str,
        inicio: str,
        fin: Optional[str] = None,
        hoja: str = "Sesiones",
    ) -> None:
        """
        Guarda un registro de sesión en el archivo Excel.

        Args:
            usuario: Nombre de usuario.
            cuenta: Número de cuenta.
            inicio: Fecha y hora de inicio de sesión.
            fin: Fecha y hora de cierre de sesión (opcional).
            hoja: Nombre de la hoja donde guardar.
        """
        datos = {
            "Usuario": [usuario],
            "Cuenta": [cuenta],
            "InicioSesion": [inicio],
            "CierreSesion": [fin or ""],
        }
        df_sesion = pd.DataFrame(datos)

        if os.path.exists(self.archivo_excel):
            try:
                # Leer hoja existente si está, agregar filas al final
                try:
                    df_existente = pd.read_excel(
                        self.archivo_excel, sheet_name=hoja
                    )
                    df_combinado = pd.concat(
                        [df_existente, df_sesion], ignore_index=True
                    )
                except (ValueError, KeyError):
                    # Hoja no existe, crear nueva
                    df_combinado = df_sesion

                with pd.ExcelWriter(
                    self.archivo_excel, engine="openpyxl", mode="w"
                ) as writer:
                    df_combinado.to_excel(
                        writer, sheet_name=hoja, index=False
                    )
            except (OSError, ValueError):
                with pd.ExcelWriter(
                    self.archivo_excel, engine="openpyxl"
                ) as writer:
                    df_sesion.to_excel(writer, sheet_name=hoja, index=False)
        else:
            with pd.ExcelWriter(
                self.archivo_excel, engine="openpyxl"
            ) as writer:
                df_sesion.to_excel(writer, sheet_name=hoja, index=False)

    def leer_usuarios(self, hoja: int = 0) -> Optional[pd.DataFrame]:
        """
        Lee los datos de usuarios desde el archivo Excel.

        Args:
            hoja: Índice o nombre de la hoja a leer.

        Returns:
            DataFrame con los usuarios o None si hay error.
        """
        if not os.path.exists(self.archivo_excel):
            return None
        try:
            return pd.read_excel(self.archivo_excel, sheet_name=hoja)
        except (FileNotFoundError, OSError, ValueError):
            return None

    def actualizar_balance_usuario(
        self, usuario_id: str, nuevo_balance: float, hoja: int = 0
    ) -> bool:
        """
        Actualiza el balance de un usuario en la hoja principal.

        Args:
            usuario_id: ID de usuario a buscar.
            nuevo_balance: Nuevo valor de balance.
            hoja: Índice o nombre de la hoja.

        Returns:
            True si se actualizó correctamente, False en caso contrario.
        """
        try:
            df = pd.read_excel(self.archivo_excel, sheet_name=hoja)
        except (FileNotFoundError, OSError, ValueError):
            return False

        if df is None or "Usuario" not in df.columns:
            return False

        mask = df["Usuario"] == usuario_id
        if not mask.any():
            return False

        df.loc[mask, "Balance Inicial"] = nuevo_balance

        try:
            with pd.ExcelWriter(
                self.archivo_excel,
                engine="openpyxl",
                mode="w",
            ) as writer:
                df.to_excel(writer, sheet_name=hoja, index=False)
            return True
        except (KeyError, ValueError, OSError):
            return False

    def _crear_archivo_con_hoja(self, df_mov: pd.DataFrame, hoja: str) -> None:
        """Crea un nuevo archivo Excel con una hoja inicial."""
        with pd.ExcelWriter(self.archivo_excel, engine="openpyxl") as writer:
            df_mov.to_excel(writer, sheet_name=hoja, index=False)