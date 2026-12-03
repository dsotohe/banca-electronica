#!/usr/bin/env python3
"""
Punto de entrada principal de la Banca Electrónica.

Usage:
    python src/main.py
"""

import os
import sys
import time

# Añadir el directorio src al path para importar módulos
src_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, src_dir)

# Directorio raíz del proyecto (para localizar archivos de datos)
project_root = os.path.dirname(src_dir)

from models.persona import Cliente
from services.excel_service import ExcelService
from services.sesion_service import SesionService
from ui.menu import MenuUI


class BancaApp:
    """Aplicación principal de Banca Electrónica."""

    def __init__(self):
        self.ui = MenuUI()
        self.excel_service = ExcelService()
        self.sesion_service = SesionService(self.excel_service)

    def login_desde_excel(self, nombre_archivo: str) -> Optional[Cliente]:
        """
        Valida usuario y contraseña contra un archivo Excel y devuelve un Cliente.

        Args:
            nombre_archivo: Nombre del archivo Excel con los usuarios.

        Returns:
            Instancia de Cliente si el login es exitoso, None en caso contrario.
        """
        ruta = os.path.join(project_root, nombre_archivo)
        if not os.path.exists(ruta):
            self.ui.mostrar_error(f"No se encontró el archivo: {ruta}")
            return None

        df = self.excel_service.leer_usuarios()
        if df is None:
            self.ui.mostrar_error("Error al leer el archivo de usuarios.")
            return None

        usuario, contrasena = self.ui.login_prompt()

        self.ui.limpiar_pantalla()
        self.ui.mostrar_validando()
        self.ui.limpiar_pantalla()

        registro = df[
            (df.get("Usuario") == usuario)
            & (df.get("Contraseña") == contrasena)
        ]

        if registro.empty:
            self.ui.mostrar_error("Usuario o contraseña incorrectos.")
            return None

        datos = registro.iloc[0]
        nombre = datos.get("Nombre", usuario.split(".")[0] if "." in usuario else usuario)
        apellido = datos.get("Apellido", usuario.split(".")[1] if "." in usuario else "")
        cuenta = datos.get("Cuenta", "")
        balance = float(datos.get("Balance Inicial", 0.0))

        cliente = Cliente(nombre, apellido, cuenta, balance, usuario=usuario)
        cliente.iniciar_sesion()
        self.sesion_service.iniciar(cliente)

        self.ui.mostrar_exito(
            f"Acceso concedido. Bienvenido {nombre} {apellido}."
        )
        return cliente

    def menu(self, cliente: Cliente) -> None:
        """Loop principal del menú para operaciones del cliente."""
        while True:
            self.ui.limpiar_pantalla()
            self.ui.mostrar_encabezado(cliente)
            self.ui.mostrar_menu()

            opcion = self.ui.solicitar_opcion()

            if opcion == "1":
                self._manejar_deposito(cliente)
            elif opcion == "2":
                self._manejar_retiro(cliente)
            elif opcion == "3":
                self.ui.limpiar_pantalla()
                self.ui.mostrar_saldo(cliente)
                self.ui.pausar()
            elif opcion == "4":
                self._cerrar_sesion(cliente)
                break
            else:
                self.ui.opcion_invalida()
                self.ui.pausar()

    def _manejar_deposito(self, cliente: Cliente) -> None:
        """Maneja la operación de depósito."""
        self.ui.limpiar_pantalla()
        self.ui.mostrar_encabezado(cliente)
        valor = self.ui.solicitar_monto("depositar")

        if valor.upper() == "C":
            self.ui.limpiar_pantalla()
            return

        resultado = cliente.depositar(valor)
        self.ui.mostrar_resultado(resultado)

        if resultado["exito"]:
            self.excel_service.guardar_movimiento(resultado["movimiento"])
        self.ui.pausar()

    def _manejar_retiro(self, cliente: Cliente) -> None:
        """Maneja la operación de retiro."""
        self.ui.limpiar_pantalla()
        self.ui.mostrar_encabezado(cliente)
        valor = self.ui.solicitar_monto("retirar")

        if valor.upper() == "C":
            self.ui.limpiar_pantalla()
            return

        resultado = cliente.retirar(valor)
        self.ui.mostrar_resultado(resultado)

        if resultado["exito"]:
            self.excel_service.guardar_movimiento(resultado["movimiento"])
        self.ui.pausar()

    def _cerrar_sesion(self, cliente: Cliente) -> None:
        """Cierra la sesión del cliente."""
        cliente.cerrar_sesion()
        self.sesion_service.cerrar(cliente)
        self.ui.limpiar_pantalla()
        self.ui.mostrar_despedida()

    def ejecutar(self, archivo_usuarios: str = "usuarios_ejemplo.xlsx") -> None:
        """Ejecuta la aplicación principal."""
        self.ui.limpiar_pantalla()
        self.ui.mostrar_bienvenida()
        time.sleep(1)
        self.ui.limpiar_pantalla()

        cliente = self.login_desde_excel(archivo_usuarios)
        if cliente:
            self.menu(cliente)


if __name__ == "__main__":
    from typing import Optional

    app = BancaApp()
    app.ejecutar()