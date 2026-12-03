"""Interfaz de usuario del menú principal."""

from typing import Optional, Tuple

try:
    from colorama import Fore, Style, init

    init(autoreset=True)
    _COLORS = True
except ImportError:
    _COLORS = False

    class _Dummy:
        def __getattr__(self, name):
            return ""

    Fore = _Dummy()
    Style = _Dummy()


class MenuUI:
    """Interfaz de usuario para el menú de operaciones bancarias."""

    def __init__(self):
        self.opciones = {
            "1": "Realizar Depósito",
            "2": "Realizar Retiro",
            "3": "Revisar saldo",
            "4": "Cerrar sesión",
        }

    def limpiar_pantalla(self) -> None:
        """Limpia la consola si hay terminal disponible."""
        import os

        if os.isatty(1):
            os.system("cls" if os.name == "nt" else "clear")
        else:
            print("\n" * 50)

    def mostrar_encabezado(self, cliente) -> None:
        """Muestra el encabezado con datos del cliente."""
        print(Fore.BLUE + "=== BANCA ELECTRÓNICA ===" + Style.RESET_ALL)
        print(
            f"Cliente: {cliente.nombre_completo()} - "
            f"Cuenta: {cliente.numero_de_cta}"
        )
        print("-" * 40)

    def mostrar_menu(self) -> None:
        """Muestra las opciones del menú."""
        print("1. Realizar Depósito")
        print("2. Realizar Retiro")
        print("3. Revisar saldo")
        print("4. Cerrar sesión")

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
        if resultado["exito"]:
            print(Fore.GREEN + resultado["mensaje"] + Style.RESET_ALL)
        else:
            print(Fore.RED + resultado["mensaje"] + Style.RESET_ALL)

    def mostrar_saldo(self, cliente) -> None:
        """Muestra el saldo actual del cliente."""
        print(cliente)

    def pausar(self) -> None:
        """Pausa la ejecución hasta que el usuario presione Enter."""
        input("Presione Enter para continuar...")

    def mostrar_bienvenida(self) -> None:
        """Muestra el mensaje de bienvenida."""
        import time

        print(Fore.BLUE + "=== BIENVENIDO A SU BANCA ELECTRÓNICA ===" + Style.RESET_ALL)
        time.sleep(1)

    def mostrar_despedida(self) -> None:
        """Muestra el mensaje de despedida."""
        print(
            Fore.BLUE
            + "Sesión finalizada. ¡Gracias por usar la banca electrónica!"
            + Style.RESET_ALL
        )
        self.pausar()

    def opcion_invalida(self) -> None:
        """Muestra mensaje de opción inválida."""
        print(Fore.RED + "Opción inválida, intente de nuevo." + Style.RESET_ALL)

    def login_prompt(self) -> Tuple[str, str]:
        """Solicita credenciales de login."""
        from getpass import getpass

        usuario = input("Ingrese su usuario: ")
        contrasena = getpass("Ingrese su contraseña: ")
        return usuario, contrasena

    def mostrar_validando(self) -> None:
        """Muestra mensaje de validación en curso."""
        import time

        print(Fore.BLUE + "Validando información..." + Style.RESET_ALL)
        time.sleep(1)

    def mostrar_error(self, mensaje: str) -> None:
        """Muestra un mensaje de error."""
        print(Fore.RED + mensaje + Style.RESET_ALL)

    def mostrar_exito(self, mensaje: str) -> None:
        """Muestra un mensaje de éxito."""
        print(Fore.GREEN + mensaje + Style.RESET_ALL)