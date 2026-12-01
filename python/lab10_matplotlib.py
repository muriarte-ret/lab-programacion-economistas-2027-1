# -*- coding: utf-8 -*-
"""
LAB 10 - Visualización económica con Matplotlib (Semana 13)
Unidad IV | Competencia ECO-PROG.7

Ejecutar en VS Code:
  1) pip install -r requirements.txt
  2) python lab10_matplotlib.py
  3) Los gráficos se guardan como PNG (dpi=300) en esta carpeta.

Datos: descargar series del BCRP (https://estadisticas.bcrp.gob.pe/) en
Excel como serie_bcrp.xlsx (Fecha | Inflacion | TC). Si no existe, se
usans datos de ejemplo.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

CARPETA = os.path.dirname(os.path.abspath(__file__))
plt.rcParams["figure.dpi"] = 100

# ================= 0. DATOS ======================================
ARCHIVO = os.path.join(CARPETA, "serie_bcrp.xlsx")
if os.path.exists(ARCHIVO):
    df = pd.read_excel(ARCHIVO, skiprows=1, names=["Fecha", "Inflacion", "TC"])
    origen = "BCRPData (archivo real)"
else:
    df = pd.DataFrame({
        "Fecha": pd.date_range("2020-01-31", periods=60, freq="ME"),
        "Inflacion": [1.5, 1.2, 1.0, 0.9, 1.1, 1.6, 1.8, 1.9, 1.8, 2.0,
                      2.1, 2.2, 2.5, 3.0, 3.5, 4.2, 4.9, 6.0, 7.0, 8.0,
                      8.3, 8.0, 7.5, 7.0, 6.5, 6.0, 5.5, 5.0, 4.6, 4.2,
                      3.9, 3.6, 3.4, 3.2, 3.1, 3.0, 2.9, 2.8, 2.7, 2.6,
                      2.5, 2.4, 2.3, 2.2, 2.1, 2.0, 2.0, 2.1, 2.2, 2.3,
                      2.2, 2.1, 2.0, 2.0, 2.1, 2.2, 2.2, 2.3, 2.3, 2.4],
        "TC": [3.35, 3.40, 3.45, 3.50, 3.42, 3.38, 3.42, 3.55, 3.70, 3.75,
               3.80, 3.90, 4.00, 4.05, 4.10, 4.05, 3.98, 3.92, 3.88, 3.85,
               3.80, 3.78, 3.75, 3.72, 3.70, 3.72, 3.74, 3.76, 3.78, 3.80,
               3.82, 3.84, 3.85, 3.86, 3.87, 3.88, 3.89, 3.90, 3.91, 3.92,
               3.93, 3.94, 3.95, 3.96, 3.97, 3.98, 3.99, 4.00, 4.01, 4.02,
               4.00, 3.98, 3.96, 3.94, 3.92, 3.90, 3.88, 3.86, 3.84, 3.82],
    })
    origen = "datos de ejemplo"

df["Fecha"] = pd.to_datetime(df["Fecha"])
df["Inflacion"] = pd.to_numeric(df["Inflacion"], errors="coerce")
df["TC"] = pd.to_numeric(df["TC"], errors="coerce")
df = df.dropna()
FUENTE = "Fuente: BCRPData" if "BCRP" in origen else "Fuente: datos de ejemplo"
print(f"Datos: {origen} | {len(df)} registros")

# ================= 1. SERIE DE TIEMPO: INFLACIÓN Y RANGO META =====
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df["Fecha"], df["Inflacion"], color="#1f6f8b", linewidth=1.8,
        label="Inflación anual (%)")
ax.axhline(3, color="red", linestyle="--", linewidth=1, label="Techo rango meta (3 %)")
ax.axhline(1, color="green", linestyle="--", linewidth=1, label="Piso rango meta (1 %)")
ax.set_title("Inflación anual del Perú y rango meta del BCRP")
ax.set_xlabel("Fecha")
ax.set_ylabel("% var. anual IPC")
ax.legend()
ax.grid(alpha=0.3)
fig.text(0.99, 0.01, FUENTE, ha="right", fontsize=8, style="italic")
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "grafico1_inflacion.png"), dpi=300,
            bbox_inches="tight")
plt.show()

# ================= 2. DOS EJES: TC E INFLACIÓN ====================
fig, ax1 = plt.subplots(figsize=(10, 5))
ax1.plot(df["Fecha"], df["TC"], color="darkblue", label="TC interbancario (S/ por US$)")
ax1.set_ylabel("S/ por US$", color="darkblue")
ax1.tick_params(axis="y", labelcolor="darkblue")

ax2 = ax1.twinx()
ax2.plot(df["Fecha"], df["Inflacion"], color="darkorange", label="Inflación (%)")
ax2.set_ylabel("% anual", color="darkorange")
ax2.tick_params(axis="y", labelcolor="darkorange")

ax1.set_title("Tipo de cambio e inflación en el Perú")
fig.legend(loc="upper left", bbox_to_anchor=(0.12, 0.9))
fig.text(0.99, 0.01, FUENTE, ha="right", fontsize=8, style="italic")
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "grafico2_tc_inflacion.png"), dpi=300,
            bbox_inches="tight")
plt.show()

# ================= 3. BARRAS COMPARATIVAS (REGIONES) ==============
regiones = ["Amazonas", "Cusco", "Lima", "Piura", "San Martín"]
pobreza = [39.2, 18.7, 5.8, 31.2, 28.6]   # % (INEI, ilustrativo)

orden = sorted(zip(pobreza, regiones))
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh([r for _, r in orden], [p for p, _ in orden], color="#2a9d8f")
ax.set_title("Pobreza monetaria por región seleccionada (%)")
ax.set_xlabel("% de población pobre")
ax.axvline(27.5, color="red", linestyle=":", label="Promedio nacional")
ax.legend()
fig.text(0.99, 0.01, "Fuente: INEI - ENAHO (ilustrativo)", ha="right",
         fontsize=8, style="italic")
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "grafico3_pobreza.png"), dpi=300,
            bbox_inches="tight")
plt.show()

# ================= 4. DISPERSIÓN: INFLACIÓN VS TC =================
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(df["Inflacion"], df["TC"], alpha=0.5, color="#e76f51")
ax.set_title("Inflación vs. tipo de cambio (dispersión)")
ax.set_xlabel("Inflación anual (%)")
ax.set_ylabel("TC (S/ por US$)")
r = df["Inflacion"].corr(df["TC"])
ax.text(0.05, 0.95, f"Correlación: {r:.2f}", transform=ax.transAxes, va="top")
fig.text(0.99, 0.01, FUENTE, ha="right", fontsize=8, style="italic")
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "grafico4_dispersion.png"), dpi=300,
            bbox_inches="tight")
plt.show()

# ================= 5. RETO: PANELES 1x2 ===========================
df_rec = df[(df["Fecha"] >= "2020-01-01") & (df["Fecha"] <= "2024-12-31")]
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
axes[0].plot(df_rec["Fecha"], df_rec["Inflacion"], color="#1f6f8b")
axes[0].set_title("Inflación 2020-2024")
axes[0].axvspan(pd.Timestamp("2020-01-01"), pd.Timestamp("2020-12-31"),
                color="red", alpha=0.15, label="Pandemia 2020")
axes[0].legend()
axes[1].plot(df_rec["Fecha"], df_rec["TC"], color="darkblue")
axes[1].set_title("Tipo de cambio 2020-2024")
axes[1].axvspan(pd.Timestamp("2020-01-01"), pd.Timestamp("2020-12-31"),
                color="red", alpha=0.15)
plt.tight_layout()
fig.savefig(os.path.join(CARPETA, "reto_panel.png"), dpi=300, bbox_inches="tight")
plt.show()

print("Gráficos guardados en PNG (300 dpi) en:", CARPETA)
