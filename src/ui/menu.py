"""Interfaz de usuario del menú principal."""

import os
import time
from getpass import getpass
from typing import Tuple


class _SinColor:
    """Devuelve cadenas vacías en lugar de códigos de color."""

    def __getattr__(self, name):
        return ""


try:
    from colorama import Fore, Style, init

    init(autoreset=True)
except ImportError:  # sin colorama la app funciona, solo que sin colores
    Fore = Style = _SinColor()


class MenuUI:
    """Interfaz de usuario para el menú de operaciones bancarias."""

    def __init__(
        self,
        app_name: str = "Banca Electrónica",
        version: str = "",
        use_colors: bool = True,
        clear_screen: bool = True,
    ):
        self.app_name = app_name
        self.version = version
        self.clear_screen = clear_screen
        self.fore = Fore if use_colors else _SinColor()
        self.style = Style if use_colors else _SinColor()
        self.opciones = {
            "1": "Realizar Depósito",
            "2": "Realizar Retiro",
            "3": "Revisar saldo",
            "4": "Cerrar sesión",
        }

    def limpiar_pantalla(self) -> None:
        """Limpia la consola si está habilitado en la configuración."""
        if not self.clear_screen:
            return
        if os.isatty(1):
            os.system("cls" if os.name == "nt" else "clear")
        else:
            print("\n" * 50)

    def mostrar_encabezado(self, cliente) -> None:
        """Muestra el encabezado con datos del cliente."""
        print(self.fore.BLUE + f"=== {self.app_name.upper()} ===" + self.style.RESET_ALL)
        print(
            f"Cliente: {cliente.nombre_completo()} - "
            f"Cuenta: {cliente.numero_de_cta}"
        )
        print("-" * 40)

    def mostrar_menu(self) -> None:
        """Muestra las opciones del menú."""
        for clave, texto in self.opciones.items():
            print(f"{clave}. {texto}")

    def solicitar_opcion(self) -> str:
        """Solicita al usuario que seleccione una opción."""
        return input("Selecciona una opción: ").strip()

    def solicitar_monto(self, accion: str) -> str:
        """
        Solicita un monto al usuario.

        Args:
            accion: Descripción de la acción (ej: "depositar", "retirar").

        Returns:
            String con el monto ingresado o 'C' para cancelar.
        """
        return input(
            f"Ingrese la cantidad a {accion} (o 'C' para cancelar): "
        ).strip()

    def mostrar_resultado(self, resultado: dict) -> None:
        """Muestra el resultado de una operación."""
        color = self.fore.GREEN if resultado["exito"] else self.fore.RED
        print(color + resultado["mensaje"] + self.style.RESET_ALL)

    def mostrar_saldo(self, cliente) -> None:
        """Muestra el saldo actual del cliente."""
        print(cliente)

    def pausar(self) -> None:
        """Pausa la ejecución hasta que el usuario presione Enter."""
        input("Presione Enter para continuar...")

    def mostrar_bienvenida(self) -> None:
        """Muestra el mensaje de bienvenida con nombre y versión de la app."""
        print(
            self.fore.BLUE
            + f"=== BIENVENIDO A {self.app_name.upper()} ==="
            + self.style.RESET_ALL
        )
        if self.version:
            print(f"v{self.version}")
        time.sleep(1)

    def mostrar_despedida(self) -> None:
        """Muestra el mensaje de despedida."""
        print(
            self.fore.BLUE
            + "Sesión finalizada. ¡Gracias por usar la banca electrónica!"
            + self.style.RESET_ALL
        )
        self.pausar()

    def opcion_invalida(self) -> None:
        """Muestra mensaje de opción inválida."""
        print(self.fore.RED + "Opción inválida, intente de nuevo." + self.style.RESET_ALL)

    def login_prompt(self) -> Tuple[str, str]:
        """Solicita credenciales de login."""
        usuario = input("Ingrese su usuario: ")
        contrasena = getpass("Ingrese su contraseña: ")
        return usuario, contrasena

    def mostrar_validando(self) -> None:
        """Muestra mensaje de validación en curso."""
        print(self.fore.BLUE + "Validando información..." + self.style.RESET_ALL)
        time.sleep(1)

    def mostrar_error(self, mensaje: str) -> None:
        """Muestra un mensaje de error."""
        print(self.fore.RED + mensaje + self.style.RESET_ALL)

    def mostrar_exito(self, mensaje: str) -> None:
        """Muestra un mensaje de éxito."""
        print(self.fore.GREEN + mensaje + self.style.RESET_ALL)
