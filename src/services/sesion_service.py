"""Servicio de gestión de sesiones de usuario."""

from datetime import datetime


class SesionService:
    """Gestiona el ciclo de vida de las sesiones de los clientes."""

    def __init__(self, excel_service):
        self.excel_service = excel_service

    def iniciar(self, cliente) -> None:
        """Marca el inicio de sesión del cliente y lo registra."""
        cliente.iniciar_sesion()
        self.excel_service.guardar_sesion(
            usuario=cliente.usuario,
            cuenta=cliente.numero_de_cta,
            inicio=cliente.inicio_sesion,
            hoja="Sesiones",
        )

    def cerrar(self, cliente) -> None:
        """Marca el cierre de sesión y completa el registro de esa sesión."""
        cliente.cerrar_sesion()
        self.excel_service.guardar_sesion(
            usuario=cliente.usuario,
            cuenta=cliente.numero_de_cta,
            inicio=cliente.inicio_sesion or "",
            fin=cliente.cierre_sesion,
            hoja="Sesiones",
        )

    @staticmethod
    def timestamp_actual() -> str:
        """Retorna la fecha y hora actual como string."""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
