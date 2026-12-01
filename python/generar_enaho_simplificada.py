# -*- coding: utf-8 -*-
"""
Genera una base ENAHO simplificada de práctica (estructura similar al módulo 5
de la ENAHO, INEI) con valores nulos a propósito, para la PC2.

En clase se reemplaza por la base real descargada de
https://proyectos.inei.gob.pe/microdatos/
"""

import os
import numpy as np
import pandas as pd

CARPETA = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(42)

regiones = ["Amazonas", "Cusco", "Lima", "Piura", "San Martín"]
areas = ["Urbano", "Rural"]
sexos = ["Hombre", "Mujer"]
niveles = ["Primaria", "Secundaria", "Superior"]

# Parámetros de ingresos (S/) por área y nivel educativo
base_ingreso = {
    ("Urbano", "Primaria"): 1100, ("Urbano", "Secundaria"): 1500,
    ("Urbano", "Superior"): 2600, ("Rural", "Primaria"): 700,
    ("Rural", "Secundaria"): 900, ("Rural", "Superior"): 1600,
}
factor_region = {"Amazonas": 0.90, "Cusco": 1.00, "Lima": 1.35,
                 "Piura": 0.92, "San Martín": 0.92}

filas = []
for region in regiones:
    for area in areas:
        for sexo in sexos:
            for nivel in niveles:
                for _ in range(30):
                    edad = int(rng.integers(14, 78))
                    horas = int(rng.integers(10, 60))
                    ingreso = (base_ingreso[(area, nivel)]
                               * factor_region[region]
                               * (1.10 if sexo == "Hombre" else 1.0)
                               * rng.normal(1.0, 0.25))
                    ingreso = max(400, round(ingreso, 0))
                    filas.append({
                        "ubigeo": f"0101{rng.integers(10, 99)}",
                        "region": region,
                        "area": area,
                        "sexo": sexo,
                        "edad": edad,
                        "nivel_edu": nivel,
                        "horas_sem": horas,
                        "ingreso_mensual": ingreso,
                    })

df = pd.DataFrame(filas)

# Insertar valores nulos a propósito (~8 % de los ingresos)
idx_nulos = rng.choice(df.index, size=int(0.08 * len(df)), replace=False)
df.loc[idx_nulos, "ingreso_mensual"] = np.nan

salida = os.path.join(CARPETA, "enaho_simplificada.csv")
df.to_csv(salida, index=False)
print(f"Base generada: {salida}")
print(f"Registros: {len(df)} | Nulos en ingreso: {df['ingreso_mensual'].isna().sum()}")
print(df.head())
