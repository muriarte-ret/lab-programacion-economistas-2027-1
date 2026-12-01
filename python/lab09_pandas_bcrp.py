# -*- coding: utf-8 -*-
"""
LAB 9 - Pandas: Series, DataFrames e importación de datos del BCRP (Semana 11)
Unidad III | Competencia ECO-PROG.6

Ejecutar en VS Code:
  1) pip install -r requirements.txt
  2) python lab09_pandas_bcrp.py

Datos reales: descargar de https://estadisticas.bcrp.gob.pe/ la serie
"Tipo de cambio interbancario" y/o "IPC - variación % anual" en formato
Excel (.xlsx) o CSV, y colocar el archivo junto a este script.
Si no hay archivo, el script usa datos de ejemplo para practicar.
"""

import os
import pandas as pd

CARPETA = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------------------------------------
# 0. DATOS: usar el archivo real del BCRP si existe; si no, ejemplo
# ----------------------------------------------------------------
ARCHIVO = os.path.join(CARPETA, "serie_bcrp.xlsx")

if os.path.exists(ARCHIVO):
    # El BCRP suele traer filas de metadatos: se saltan con skiprows
    df = pd.read_excel(ARCHIVO, skiprows=1, names=["Fecha", "Inflacion", "TC"])
    ORIGEN = "archivo BCRP real"
else:
    datos = {
        "Fecha": ["2024-01-31", "2024-02-29", "2024-03-31", "2024-04-30",
                  "2024-05-31", "2024-06-30", "2024-07-31", "2024-08-31"],
        "Inflacion": [3.24, 3.04, 2.94, 2.89, 2.76, 2.53, 2.24, 2.04],
        "TC": [3.752, 3.742, 3.712, 3.738, 3.752, 3.742, 3.712, 3.741],
    }
    df = pd.DataFrame(datos)
    ORIGEN = "datos de ejemplo (no se encontró serie_bcrp.xlsx)"

print(f"Origen de los datos: {ORIGEN}")

# ----------------------------------------------------------------
# 1. PRIMERA EXPLORACIÓN (el 'vistazo' a la hoja)
# ----------------------------------------------------------------
print("\n=== df.head() ===")
print(df.head())

print("\n=== df.info() ===")
df.info()

print("\n=== df.describe() ===")
print(df.describe())

# ----------------------------------------------------------------
# 2. CORRECCIÓN DE TIPOS (lección clave con archivos BCRP)
# ----------------------------------------------------------------
df["Inflacion"] = pd.to_numeric(df["Inflacion"], errors="coerce")
df["TC"] = pd.to_numeric(df["TC"], errors="coerce")
df["Fecha"] = pd.to_datetime(df["Fecha"], dayfirst=True, errors="coerce")
df = df.dropna(subset=["Fecha", "TC"])
print("\nTipos corregidos:")
print(df.dtypes)

# ----------------------------------------------------------------
# 3. SERIES (una columna = Series, con índice)
# ----------------------------------------------------------------
serie_tc = df["TC"]
print("\n=== Serie TC ===")
print(serie_tc.head())
print(f"Promedio: {serie_tc.mean():.3f} | Máximo: {serie_tc.max():.3f} | "
      f"Mínimo: {serie_tc.min():.3f}")
print("Dimensiones del DataFrame:", df.shape)

# ----------------------------------------------------------------
# 4. FILTRADO (el 'autofiltro' de Pandas)
# ----------------------------------------------------------------
print("\nTC mayor a 3.90:")
print(df[df["TC"] > 3.90])

print("\nCombinar condiciones con & (Y) y | (O):")
print(df[(df["TC"] > 3.90) | (df["Inflacion"] > 5)])

print("\nPor rango de fechas (2022-2023):")
filtro = (df["Fecha"] >= "2022-01-01") & (df["Fecha"] <= "2023-12-31")
print(df[filtro].head())

# ----------------------------------------------------------------
# 5. NUEVAS VARIABLES (columnas calculadas)
# ----------------------------------------------------------------
df["TC_var_pct"] = df["TC"].pct_change() * 100        # variación % mensual
df["TC_media_12m"] = df["TC"].rolling(12, min_periods=1).mean()
df["Regimen"] = df["TC"].apply(lambda x: "TC alto" if x > 3.8 else "TC bajo")
print("\n=== Columnas nuevas ===")
print(df[["Fecha", "TC", "TC_var_pct", "TC_media_12m", "Regimen"]].head(10))

# ----------------------------------------------------------------
# 6. EXPORTACIÓN (flujo híbrido Excel -> Python -> Excel)
# ----------------------------------------------------------------
salida_csv = os.path.join(CARPETA, "serie_procesada.csv")
salida_xlsx = os.path.join(CARPETA, "serie_procesada.xlsx")
df.to_csv(salida_csv, index=False)
df.to_excel(salida_xlsx, index=False)
print(f"\nArchivos exportados:\n  {salida_csv}\n  {salida_xlsx}")

# ----------------------------------------------------------------
# 7. RETO EN PAREJAS
# ----------------------------------------------------------------
mes_max = df.groupby(df["Fecha"].dt.month)["TC"].mean().idxmax()
print(f"\nReto 3 - Mes con mayor TC promedio histórico: {mes_max}")
print("Reto 1 - descargar PBI real del BCRP y calcular su variación anual.")
print(f"Reto 2 - meses con inflación fuera del rango meta (1-3%): "
      f"{df[(df['Inflacion'] > 3) | (df['Inflacion'] < 1)].shape[0]}")
