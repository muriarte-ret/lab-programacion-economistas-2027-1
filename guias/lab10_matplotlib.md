# Guía de Laboratorio 10 — Visualización económica con Matplotlib

**Semana 13 | Unidad IV | Competencia ECO-PROG.7 | Google Colab | Duración: 2 h**

## 1. Objetivo

Graficar series macroeconómicas del Perú (inflación, PBI, tipo de cambio — BCRP) con calidad académica: líneas (series de tiempo), barras comparativas y dispersión; comparando el acabado con los gráficos de Excel.

**Principios de comunicación visual en Economía:** todo gráfico debe tener título, ejes rotulados **con unidades**, fuente de datos y periodo; una idea por gráfico; colores accesibles; sin "ruido de tinta".

## 2. Paso 0 — Datos

Reutilice el cuaderno del Lab 9 o importe de nuevo las series BCRP (inflación anual %, TC interbancario, PBI). Estructura mínima esperada:

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("/content/serie_bcrp.xlsx", skiprows=1, names=["Fecha","Inflacion","TC"])
df["Fecha"] = pd.to_datetime(df["Fecha"], dayfirst=True, errors="coerce")
df["Inflacion"] = pd.to_numeric(df["Inflacion"], errors="coerce")
df = df.dropna()
```

## 3. Paso 1 — Serie de tiempo (línea): inflación y rango meta

```python
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df["Fecha"], df["Inflacion"], color="#1f6f8b", linewidth=1.8, label="Inflación anual (%)")
ax.axhline(3, color="red",   linestyle="--", linewidth=1, label="Techo del rango meta (3 %)")
ax.axhline(1, color="green", linestyle="--", linewidth=1, label="Piso del rango meta (1 %)")
ax.set_title("Inflación anual del Perú y rango meta del BCRP")
ax.set_xlabel("Fecha"); ax.set_ylabel("% var. anual IPC")
ax.legend(); ax.grid(alpha=0.3)
fig.text(0.99, 0.01, "Fuente: BCRPData", ha="right", fontsize=8, style="italic")
plt.tight_layout(); plt.show()
```

Puntos didácticos: `figsize` (tamaño de publicación), `axhline` (líneas de referencia económicas), `legend`, `grid alpha` (rejilla suave), **cita de la fuente** — exigencia académica.

## 4. Paso 2 — Dos ejes: PBI y TC (comparación con Excel)

```python
fig, ax1 = plt.subplots(figsize=(10, 5))
ax1.plot(df["Fecha"], df["TC"], color="darkblue", label="TC interbancario (S/ por US$)")
ax1.set_ylabel("S/ por US$", color="darkblue")

ax2 = ax1.twinx()
ax2.plot(df["Fecha"], df["Inflacion"], color="darkorange", label="Inflación (%)")
ax2.set_ylabel("% anual", color="darkorange")

ax1.set_title("Tipo de cambio e inflación en el Perú")
fig.legend(loc="upper left", bbox_to_anchor=(0.12, 0.9))
plt.show()
```

Discusión: en Excel esto requiere gráfico combinado con eje secundario (laborioso); en Matplotlib son 4 líneas de código — argumento de la migración.

## 5. Paso 3 — Barras comparativas (regiones)

```python
regiones = ["Amazonas", "Cusco", "Lima", "Piura", "San Martín"]
pobreza  = [39.2, 18.7, 5.8, 31.2, 28.6]   # % (INEI, ilustrativo)

orden = sorted(zip(pobreza, regiones))
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh([r for _, r in orden], [p for p, _ in orden], color="#2a9d8f")
ax.set_title("Pobreza monetaria por región seleccionada (%)")
ax.set_xlabel("% de población pobre")
ax.axvline(27.5, color="red", linestyle=":", label="Promedio nacional")
ax.legend()
plt.show()
```

## 6. Paso 4 — Dispersión: correlación inflación–TC

```python
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(df["Inflacion"], df["TC"], alpha=0.5, color="#e76f51")
ax.set_title("Inflación vs. tipo de cambio (dispersión)")
ax.set_xlabel("Inflación anual (%)"); ax.set_ylabel("TC (S/ por US$)")
r = df["Inflacion"].corr(df["TC"])
ax.text(0.05, 0.95, f"Correlación: {r:.2f}", transform=ax.transAxes, va="top")
plt.show()
```

## 7. Paso 5 — Guardar para el informe

```python
fig.savefig("grafico_inflacion.png", dpi=300, bbox_inches="tight")
```

`dpi=300` es el estándar de calidad para informes y tesis. Comparar con "copiar gráfico de Excel": mismo destino, mayor control.

## 8. Reto en parejas

1. Grafique en un solo lienzo (subplots 1×2) la inflación y el TC en el periodo 2020–2024, resaltando 2020 con `ax.axvspan`.
2. Barras agrupadas: pobreza urbano vs rural para 5 regiones (`x` con `width` desplazado o `pandas.plot(kind="bar")`).
3. Crítica de calidad: revise 2 gráficos de informe del BCRP y liste qué cumple/falta según los principios de la sección 1.

## 9. Entregable (PA)

Cuaderno `Lab10_Apellido.ipynb` con 4 gráficos (línea + eje doble + barras + dispersión), todos con título/ejes/fuente, y una comparación escrita "Matplotlib vs Excel" (mínimo 3 diferencias).

## 10. Checklist del docente

- [ ] Ningún gráfico sin título, ejes rotulados con unidades y fuente.
- [ ] Usa `axhline`/`axvline` para referencias económicas (meta, promedio).
- [ ] Guarda al menos un gráfico en PNG con `dpi=300`.
- [ ] Sabe explicar cuándo un eje secundario es apropiado (y sus riesgos).
