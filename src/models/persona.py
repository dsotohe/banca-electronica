"""Modelo de Persona y Cliente del sistema bancario."""

import math
from dataclasses import dataclass
from typing import List, Optional, Tuple


@dataclass
class Persona:
    """Representa una persona con nombre y apellido."""

    nombre: str
    apellido: str

    def nombre_completo(self) -> str:
        """Devuelve el nombre completo de la persona."""
        return f"{self.nombre} {self.apellido}".strip()


class Cliente(Persona):
    """Cliente bancario con cuenta, balance y registro de movimientos."""

    def __init__(
        self,
        nombre: str,
        apellido: str,
        numero_de_cta: str,
        balance: float = 0.0,
        usuario: Optional[str] = None,
    ):
        super().__init__(nombre, apellido)
        self.numero_de_cta = numero_de_cta
        self.balance = float(balance)
        self.movimientos: List[dict] = []
        self.inicio_sesion: Optional[str] = None
        self.cierre_sesion: Optional[str] = None
        self.usuario = usuario or f"{nombre.lower()}.{apellido.lower()}"

    def __str__(self) -> str:
        return (
            f"=== BANCA ELECTRÓNICA ===\n"
            f"Cliente: {self.nombre_completo()} - Cuenta: {self.numero_de_cta}\n"
            f"--- Saldo actual: {self.balance:.2f} ---"
        )

    def depositar(self, valor: float) -> dict:
        """
        Deposita un monto en la cuenta y registra el movimiento.

        Args:
            valor: Monto a depositar (debe ser > 0).

        Returns:
            Diccionario con éxito, mensaje y nuevo saldo.
        """
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            return {
                "exito": False,
                "mensaje": "Error: ingrese un número válido.",
                "saldo": self.balance,
            }

        if not math.isfinite(valor):
            return {
                "exito": False,
                "mensaje": "Error: el monto debe ser un número finito.",
                "saldo": self.balance,
            }

        if valor <= 0:
            return {
                "exito": False,
                "mensaje": "Error: el monto debe ser mayor que cero.",
                "saldo": self.balance,
            }

        self.balance += valor
        movimiento = self._crear_movimiento("Depósito", valor)
        self.movimientos.append(movimiento)

        return {
            "exito": True,
            "mensaje": f"Depósito realizado. Nuevo saldo: {self.balance:.2f}",
            "saldo": self.balance,
            "movimiento": movimiento,
        }

    def verificar(self, valor: float) -> bool:
        """
        Verifica si el balance es suficiente para una operación.

        Args:
            valor: Monto a verificar.

        Returns:
            True si hay fondos suficientes, False en caso contrario.
        """
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            return False
        return self.balance >= valor

    def retirar(self, valor: float) -> dict:
        """
        Retira un monto de la cuenta si hay fondos suficientes.

        Args:
            valor: Monto a retirar (debe ser > 0 y <= balance).

        Returns:
            Diccionario con éxito, mensaje y nuevo saldo.
        """
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            return {
                "exito": False,
                "mensaje": "Error: ingrese un número válido.",
                "saldo": self.balance,
            }

        if not math.isfinite(valor):
            return {
                "exito": False,
                "mensaje": "Error: el monto debe ser un número finito.",
                "saldo": self.balance,
            }

        if valor <= 0:
            return {
                "exito": False,
                "mensaje": "Error: el monto debe ser mayor que cero.",
                "saldo": self.balance,
            }

        if not self.verificar(valor):
            return {
                "exito": False,
                "mensaje": "Fondos insuficientes. No se puede realizar el retiro.",
                "saldo": self.balance,
            }

        self.balance -= valor
        movimiento = self._crear_movimiento("Retiro", valor)
        self.movimientos.append(movimiento)

        return {
            "exito": True,
            "mensaje": f"Retiro realizado. Nuevo saldo: {self.balance:.2f}",
            "saldo": self.balance,
            "movimiento": movimiento,
        }

    def _crear_movimiento(self, tipo: str, monto: float) -> dict:
        """Crea un registro de movimiento con metadatos."""
        from datetime import datetime

        ahora = datetime.now()
        return {
            "usuario": self.usuario,
            "cliente": self.nombre_completo(),
            "cuenta": self.numero_de_cta,
            "movimiento": tipo,
            "monto": monto,
            "saldo_final": self.balance,
            "fecha": ahora.strftime("%Y-%m-%d"),
            "hora": ahora.strftime("%H:%M:%S"),
        }

    def iniciar_sesion(self) -> None:
        """Registra el momento de inicio de sesión."""
        from datetime import datetime

        self.inicio_sesion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def cerrar_sesion(self) -> None:
        """Registra el momento de cierre de sesión."""
        from datetime import datetime

        self.cierre_sesion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")