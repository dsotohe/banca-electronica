"""Modelo de Cuenta Bancaria."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Cuenta:
    """Representa una cuenta bancaria con sus datos principales."""

    numero: str
    titular: str
    balance: float = 0.0
    moneda: str = "MXN"
    activa: bool = True

    def depositar(self, monto: float) -> float:
        """Deposita un monto y retorna el nuevo balance."""
        if monto <= 0:
            raise ValueError("El monto debe ser mayor que cero.")
        self.balance += monto
        return self.balance

    def retirar(self, monto: float) -> float:
        """Retira un monto y retorna el nuevo balance."""
        if monto <= 0:
            raise ValueError("El monto debe ser mayor que cero.")
        if monto > self.balance:
            raise ValueError("Fondos insuficientes.")
        self.balance -= monto
        return self.balance

    def __str__(self) -> str:
        return f"Cuenta {self.numero} - {self.titular} - Saldo: {self.balance:.2f} {self.moneda}"