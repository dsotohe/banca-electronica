"""Carga de la configuración de la aplicación (config/settings.json)."""

import copy
import json
from pathlib import Path
from typing import Optional

RAIZ = Path(__file__).resolve().parent.parent
RUTA_CONFIG = RAIZ / "config" / "settings.json"

VALORES_POR_DEFECTO = {
    "app_name": "Banca Electrónica",
    "version": "1.0.0",
    "excel_file": "usuarios_ejemplo.xlsx",
    "sheets": {"movimientos": "Movimientos", "sesiones": "Sesiones"},
    "ui": {"use_colors": True, "clear_screen": True},
}


def _combinar(base: dict, extra: dict) -> dict:
    """Mezcla 'extra' sobre 'base' respetando los diccionarios anidados."""
    for clave, valor in extra.items():
        if isinstance(valor, dict) and isinstance(base.get(clave), dict):
            _combinar(base[clave], valor)
        else:
            base[clave] = valor
    return base


def cargar_config(ruta: Optional[Path] = None) -> dict:
    """
    Lee la configuración y la completa con valores por defecto.

    Si el archivo no existe o no es un JSON válido, se usan los valores
    por defecto.
    """
    config = copy.deepcopy(VALORES_POR_DEFECTO)
    try:
        with open(ruta or RUTA_CONFIG, "r", encoding="utf-8") as f:
            datos = json.load(f)
        if isinstance(datos, dict):
            _combinar(config, datos)
    except (OSError, json.JSONDecodeError):
        pass
    return config


def ruta_excel(config: dict) -> str:
    """
    Devuelve la ruta completa del Excel de datos.

    Un nombre simple se busca en data/; una ruta relativa se toma desde la
    raíz del proyecto; una ruta absoluta se respeta tal cual.
    """
    archivo = Path(config["excel_file"])
    if archivo.is_absolute():
        return str(archivo)
    if archivo.parent == Path("."):
        return str(RAIZ / "data" / archivo)
    return str(RAIZ / archivo)
