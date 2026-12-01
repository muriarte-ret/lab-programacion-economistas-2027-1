# Guía de Laboratorio 11 — Estadística visual con Seaborn: distribuciones y correlaciones

**Semana 14 | Unidad IV | Competencia ECO-PROG.7 | Google Colab | Duración: 2 h**

## 1. Objetivo

Explorar visualmente la distribución del ingreso y las correlaciones entre variables macroeconómicas con Seaborn: histogramas con densidad, boxplots y mapas de calor (heatmap) — puente directo con Econometría del IV ciclo.

**Idea clave:** antes de estimar cualquier modelo, el economista debe *ver* las distribuciones y las correlaciones. Seaborn lo hace en pocas líneas sobre DataFrames.

## 2. Paso 0 — Datos

Base ENAHO simplificada del Lab 9 / PC2 (`enaho_simplificada.csv`) y una tabla macro mensual del BCRP (inflación, TC, PBI, tasa de referencia):

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

hogares = pd.read_csv("/content/enaho_simplificada.csv")
macro = pd.read_excel("/content/serie_bcrp.xlsx", skiprows=1,
                      names=["Fecha","Inflacion","TC"])
sns.set_theme(style="whitegrid", context="notebook")
```

## 3. Paso 1 — Histograma: distribución del ingreso

```python
fig, ax = plt.subplots(figsize=(9, 5))
sns.histplot(data=hogares, x="ingreso_mensual", bins=40, kde=True, color="#457b9d", ax=ax)
ax.set_title("Distribución del ingreso mensual por trabajo")
ax.set_xlabel("Ingreso (S/)"); ax.set_ylabel("Frecuencia")
plt.show()
```

Interpretación esperada: distribución **asimétrica a la derecha** (la mayoría gana poco, unos pocos ganan mucho) → justifica usar mediana, no promedio (conexión con la PC2).

Versión por área (urbano/rural) con superposición:

```python
sns.histplot(data=hogares, x="ingreso_mensual", hue="area", bins=40, kde=True,
             element="step", stat="density", common_norm=False)
plt.title("Distribución del ingreso: urbano vs rural")
plt.show()
```

## 4. Paso 2 — Boxplot: comparación de distribuciones

```python
fig, ax = plt.subplots(figsize=(9, 5))
sns.boxplot(data=hogares, x="nivel_edu", y="ingreso_mensual", hue="area",
            palette="Set2", showfliers=False, ax=ax)
ax.set_title("Ingreso por nivel educativo y área de residencia")
ax.set_xlabel("Nivel educativo"); ax.set_ylabel("Ingreso mensual (S/)")
plt.show()
```

Lectura del boxplot (recordar Estadística Descriptiva): caja = rango intercuartílico; línea = mediana; bigotes = valores típicos; puntos = atípicos (`showfliers=True` para mostrarlos). Pregunta: ¿el retorno educativo al ingreso se observa gráficamente?

## 5. Paso 3 — Mapa de calor de correlaciones macroeconómicas

Prepare una tabla macro mensual con varias variables (descargar del BCRP: inflación, TC, tasa de referencia, PBI desestacionalizado, M1):

```python
# Suponiendo 'macro2' con columnas numéricas alineadas por Fecha
corr = macro2.select_dtypes("number").corr()

fig, ax = plt.subplots(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdBu_r", center=0,
            vmin=-1, vmax=1, square=True, ax=ax)
ax.set_title("Matriz de correlación de variables macroeconómicas del Perú")
plt.tight_layout(); plt.show()
```

Lectura económica: correlación positiva fuerte TC–inflación (passthrough cambiario); correlación de la tasa de referencia con la inflación (política monetaria). Advertencia clave para el IV ciclo: **correlación no implica causalidad**.

## 6. Paso 4 — Panel exploratorio (pairplot)

```python
sns.pairplot(macro2[["Inflacion","TC","TasaReferencia"]], corner=True)
plt.suptitle("Relaciones entre variables macro", y=1.02)
plt.show()
```

## 7. Reto en parejas

1. Boxplot del ingreso por `grupo_edad` con la mediana rotulada.
2. Heatmap de la base ENAHO (edad, horas_sem, ingreso) e interprete 2 coeficientes.
3. Encuentre el par de variables macro con mayor |correlación| y escriba una hipótesis económica (y una alternativa) sobre su origen.

## 8. Entregable (PA)

Cuaderno `Lab11_Apellido.ipynb` con: histograma con KDE, boxplot doble, heatmap con `annot`, pairplot, y una celda Markdown de 4 hallazgos (2 de microdatos, 2 de macro).

## 9. Checklist del docente

- [ ] Justifica el uso de mediana viendo la asimetría del histograma.
- [ ] Interpreta caja, mediana y atípicos de un boxplot.
- [ ] Lee coeficientes de la matriz con signo y magnitud correctos.
- [ ] Guarda la matriz de correlación en PNG 300 dpi para el proyecto final.
