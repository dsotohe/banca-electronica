"""Servicio de gestión de sesiones de usuario."""

from datetime import datetime


class SesionService:
    """Gestiona el ciclo de vida de las sesiones de los clientes."""

    def __init__(self, excel_service):
        self.excel_service = excel_service

    def iniciar(
        self, cliente, archivo_excel: str = "usuarios_ejemplo.xlsx"
    ) -> None:
        """
        Inicia una sesión para un cliente y la registra.

        Args:
            cliente: Instancia de Cliente.
            archivo_excel: Ruta del archivo Excel de persistencia.
        """
        cliente.iniciar_sesion()
        self.excel_service.guardar_sesion(
            usuario=cliente.usuario,
            cuenta=cliente.numero_de_cta,
            inicio=cliente.inicio_sesion,
            hoja="Sesiones",
        )

    def cerrar(
        self, cliente, archivo_excel: str = "usuarios_ejemplo.xlsx"
    ) -> None:
        """
        Cierra la sesión de un cliente y la registra.

        Args:
            cliente: Instancia de Cliente.
            archivo_excel: Ruta del archivo Excel de persistencia.
        """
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