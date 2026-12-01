# -*- coding: utf-8 -*-
"""
LAB 11 - Estadística visual con Seaborn (Semana 14)
Unidad IV | Competencia ECO-PROG.7

Ejecutar en VS Code:
  1) python generar_enaho_simplificada.py   (si no existe la base ENAHO)
  2) pip install -r requirements.txt
  3) python lab11_seaborn.py
"""

import os
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

CARPETA = os.path.dirname(os.path.abspath(__file__))
sns.set_theme(style="whitegrid", context="notebook")

# ================= 0. DATOS ======================================
RUTA_ENAHO = os.path.join(CARPETA, "enaho_simplificada.csv")
hogares = pd.read_csv(RUTA_ENAHO)
hogares["ingreso_mensual"] = hogares["ingreso_mensual"].fillna(
    hogares["ingreso_mensual"].median())
print("Base ENAHO simplificada:", hogares.shape)

# Tabla macro mensual de práctica (reemplazar por series BCRP reales)
fechas = pd.date_range("2019-01-31", periods=72, freq="ME")
macro = pd.DataFrame({
    "Fecha": fechas,
    "Inflacion": np.random.default_rng(1).normal(3, 1.2, 72).round(2),
    "TC": np.random.default_rng(2).normal(3.8, 0.25, 72).round(3),
    "TasaReferencia": np.random.default_rng(3).normal(3.5, 1.5, 72).round(2),
})

# ================= 1. HISTOGRAMA CON DENSIDAD ====================
fig, ax = plt.subplots(figsize=(9, 5))
sns.histplot(data=hogares, x="ingreso_mensual", bins=40, kde=True,
             color="#457b9d", ax=ax)
ax.set_title("Distribución del ingreso mensual por trabajo")
ax.set_xlabel("Ingreso (S/)")
ax.set_ylabel("Frecuencia")
fig.text(0.99, 0.01, "Fuente: INEI - ENAHO (simplificada)", ha="right",
         fontsize=8, style="italic")
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "hist_ingreso.png"), dpi=300, bbox_inches="tight")
plt.show()

print("Asimetría del ingreso:",
      hogares["ingreso_mensual"].skew().round(2),
      "(positiva = cola a la derecha -> usar MEDIANA, no promedio)")

# Histograma superpuesto urbano vs rural
fig, ax = plt.subplots(figsize=(9, 5))
sns.histplot(data=hogares, x="ingreso_mensual", hue="area", bins=40, kde=True,
             element="step", stat="density", common_norm=False, ax=ax)
ax.set_title("Distribución del ingreso: urbano vs rural")
ax.set_xlabel("Ingreso (S/)")
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "hist_ingreso_area.png"), dpi=300,
            bbox_inches="tight")
plt.show()

# ================= 2. BOXPLOT ====================================
fig, ax = plt.subplots(figsize=(9, 5))
sns.boxplot(data=hogares, x="nivel_edu", y="ingreso_mensual", hue="area",
            palette="Set2", showfliers=False, ax=ax,
            order=["Primaria", "Secundaria", "Superior"])
ax.set_title("Ingreso por nivel educativo y área de residencia")
ax.set_xlabel("Nivel educativo")
ax.set_ylabel("Ingreso mensual (S/)")
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "boxplot_ingreso.png"), dpi=300,
            bbox_inches="tight")
plt.show()

print("Mediana del ingreso por nivel educativo:")
print(hogares.groupby("nivel_edu")["ingreso_mensual"].median().round(0))

# ================= 3. MAPA DE CALOR DE CORRELACIONES =============
macro2 = macro.drop(columns=["Fecha"])
corr = macro2.corr()

fig, ax = plt.subplots(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdBu_r", center=0,
            vmin=-1, vmax=1, square=True, ax=ax)
ax.set_title("Matriz de correlación de variables macroeconómicas del Perú")
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "heatmap_correlacion.png"), dpi=300,
            bbox_inches="tight")
plt.show()

# Heatmap de los microdatos (ENAHO)
corr_h = hogares[["edad", "horas_sem", "ingreso_mensual"]].corr()
fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(corr_h, annot=True, fmt=".2f", cmap="RdBu_r", center=0,
            vmin=-1, vmax=1, square=True, ax=ax)
ax.set_title("Correlaciones ENAHO: edad, horas e ingreso")
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "heatmap_enaho.png"), dpi=300, bbox_inches="tight")
plt.show()

# ================= 4. PAIRPLOT ===================================
g = sns.pairplot(macro2, corner=True, plot_kws={"alpha": 0.5})
g.figure.suptitle("Relaciones entre variables macro", y=1.02)
g.savefig(os.path.join(CARPETA, "pairplot_macro.png"), dpi=300)
plt.show()

# ================= 5. RETOS ======================================
print("\nReto 1 - boxplot por grupo de edad:")
hogares["grupo_edad"] = hogares["edad"].apply(
    lambda e: "Joven (14-29)" if e < 30 else ("Adulto (30-59)" if e < 60 else "Adulto mayor"))
print(hogares.groupby("grupo_edad")["ingreso_mensual"].median().round(0))

print("\nReto 3 - par con mayor |correlación| macro:")
corr_abs = corr.abs().where(~np.eye(len(corr), dtype=bool))
par = corr_abs.stack().idxmax()
print(f"  {par} -> |r| = {corr_abs.stack().max():.2f}")
print("  OJO: correlación no implica causalidad (recordatorio para Econometría)")
