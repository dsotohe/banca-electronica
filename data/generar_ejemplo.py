#!/usr/bin/env python3
"""
Genera data/usuarios_ejemplo.xlsx a partir del CSV de ejemplo.

Las contraseñas del CSV (datos ficticios de demostración) se guardan en el
Excel con hash PBKDF2-SHA256, nunca en texto plano.

Usage:
    python data/generar_ejemplo.py
"""

import sys
from pathlib import Path

import pandas as pd

raiz = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(raiz / "src"))

from services.seguridad import hashear_password  # noqa: E402

archivo_csv = raiz / "data" / "usuarios_ejemplo.csv"
archivo_excel = raiz / "data" / "usuarios_ejemplo.xlsx"

df = pd.read_csv(archivo_csv, dtype={"Contraseña": str})
df["Contraseña"] = df["Contraseña"].map(hashear_password)
df.to_excel(archivo_excel, index=False, sheet_name="Sheet1")

print(f"✓ Archivo generado: {archivo_excel}")
