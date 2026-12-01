# -*- coding: utf-8 -*-
"""
PC2 - Agrupación, resumen estadístico y flujo Excel -> Python -> Excel (Semana 12)
Unidad III | EE 40 % | Base ENAHO simplificada (INEI)

Ejecutar en VS Code:
  1) python generar_enaho_simplificada.py   (crea enaho_simplificada.csv de práctica)
     o colocar la base real del docente junto a este script
  2) python pc2_enaho_groupby.py
"""

import os
import pandas as pd

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO = os.path.join(CARPETA, "enaho_simplificada.csv")

# ================= A. CARGA E INSPECCIÓN (15 pts) ================
df = pd.read_csv(ARCHIVO)
print("=== df.head() ===")
print(df.head())
print("\nDimensiones:", df.shape)
print("\n=== Tipos ===")
print(df.dtypes)

print("\n=== Valores nulos por columna ===")
print(df.isna().sum())

# Imputación con la mediana (robusta ante valores extremos del ingreso)
mediana_ingreso = df["ingreso_mensual"].median()
df["ingreso_mensual"] = df["ingreso_mensual"].fillna(mediana_ingreso)
print(f"\nNulos en ingreso tras imputar con la mediana (S/ {mediana_ingreso:,.0f}):",
      df["ingreso_mensual"].isna().sum())

# ================= B. ESTADÍSTICA DESCRIPTIVA (20 pts) ===========
print("\n=== describe() del ingreso ===")
print(df["ingreso_mensual"].describe())

print("\n=== Ingreso por área (urbano / rural) ===")
print(df.groupby("area")["ingreso_mensual"].describe())

print("\n=== Ingreso promedio por nivel educativo ===")
print(df.groupby("nivel_edu")["ingreso_mensual"].mean().round(0))

# ================= C. GROUPBY MULTICOLUMNA (35 pts) ==============
# Equivale a la Tabla Dinámica: Filas = region/area, Columnas = sexo,
# Valores = media de ingreso_mensual
tabla = df.groupby(["region", "area", "sexo"])["ingreso_mensual"].mean().round(0)
print("\n=== groupby de 3 niveles ===")
print(tabla)

brecha = tabla.unstack("sexo")
print("\n=== Tabla dinámica (unstack) ===")
print(brecha)

brecha["brecha_pct"] = ((brecha["Hombre"] / brecha["Mujer"] - 1) * 100).round(1)
brecha = brecha.sort_values("brecha_pct", ascending=False)
print("\n=== Brecha de ingresos por género (%) ===")
print(brecha)

# ================= D. VARIABLES DERIVADAS + EXPORT (30 pts) ======
def grupo_edad(e):
    if e < 30:
        return "Joven (14-29)"
    elif e < 60:
        return "Adulto (30-59)"
    else:
        return "Adulto mayor (60+)"

df["grupo_edad"] = df["edad"].apply(grupo_edad)

resumen = df.groupby(["region", "grupo_edad"]).agg(
    n=("ingreso_mensual", "size"),
    ingreso_prom=("ingreso_mensual", "mean"),
    horas_prom=("horas_sem", "mean"),
).round(1)
print("\n=== Resumen final por región y grupo de edad ===")
print(resumen)

salida = os.path.join(CARPETA, "resumen_enaho.xlsx")
resumen.to_excel(salida)
print(f"\nExportado a Excel: {salida}")
