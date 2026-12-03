#!/usr/bin/env python3
"""
Script para generar el archivo Excel de ejemplo a partir del CSV.

Usage:
    python data/generar_ejemplo.py
"""

import pandas as pd
from pathlib import Path

archivo_csv = Path(__file__).parent / "usuarios_ejemplo.csv"
archivo_excel = Path(__file__).parent / "usuarios_ejemplo.xlsx"

df = pd.read_csv(archivo_csv)
df.to_excel(archivo_excel, index=False, sheet_name="Sheet1")

print(f"✓ Archivo generado: {archivo_excel}")