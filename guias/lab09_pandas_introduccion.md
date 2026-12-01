# Guía de Laboratorio 9 — Pandas: Series, DataFrames e importación de datos del BCRP

**Semana 11 | Unidad III | Competencia ECO-PROG.6 | Google Colab | Duración: 2 h**

## 1. Objetivo

Introducir la manipulación tabular con Pandas: conceptos de `Series` y `DataFrame`, importación de series históricas del BCRP (Excel y CSV) hacia Python, filtrado y creación de nuevas variables.

**Equivalencias:** hoja de Excel → `DataFrame`; columna → `Series`; fila por etiqueta → `df.loc[...]`; posición → `df.iloc[...]`; filtro de autofiltro → `df[condición]`; columna calculada → `df["nueva"] = ...`.

## 2. Paso 0 — Preparar el archivo del BCRP

1. En https://estadisticas.bcrp.gob.pe/ descargue en Excel una serie mensual, por ejemplo **Inflación (IPC var. % anual)** y **Tipo de cambio interbancario (S/ por US$)**, últimos 10 años.
2. Súbelo a Colab: icono de carpeta → botón subir → toma nota de la ruta (`/content/serie_bcrp.xlsx`).
   *(Alternativa: montar Google Drive con `from google.colab import drive; drive.mount('/content/drive')`.)*

## 3. Paso 1 — Primer DataFrame

```python
import pandas as pd

df = pd.read_excel("/content/serie_bcrp.xlsx")
df.head()      # primeras 5 filas (ojo: el BCRP suele traer encabezados raros)
```

## 4. Paso 2 — Corregir la importación (lección clave)

Los archivos del BCRP traen filas de metadatos. Especificar:

```python
df = pd.read_excel("/content/serie_bcrp.xlsx", skiprows=1, names=["Fecha", "Inflacion", "TC"])
df.head()
df.info()          # tipos de datos: ¿las cifras son números u objetos (texto)?
df.describe()      # estadísticos descriptivos inmediatos
```

Conversión de tipos y fechas:

```python
df["Inflacion"] = pd.to_numeric(df["Inflacion"], errors="coerce")
df["Fecha"] = pd.to_datetime(df["Fecha"], dayfirst=True, errors="coerce")
```

## 5. Paso 3 — Series y estructura

```python
serie_tc = df["TC"]              # una columna = Series (con índice)
type(serie_tc)
serie_tc.mean(), serie_tc.max(), serie_tc.min()
df.shape                          # (filas, columnas) como Dimensiones de una tabla
df.columns                        # nombres de columnas
```

## 6. Paso 4 — Filtrado (el "autofiltro" de Pandas)

```python
# TC mayor a 3.90
df[df["TC"] > 3.90]

# Periodo de crisis cambiaria 2022-2023
filtro = (df["Fecha"] >= "2022-01-01") & (df["Fecha"] <= "2023-12-31")
df[filtro]

# Combinar condiciones con & (Y) y | (O) — como SUMAR.SI.CONJUNTO del Lab 3
df[(df["TC"] > 3.90) | (df["Inflacion"] > 5)]
```

## 7. Paso 5 — Nuevas variables (columnas calculadas)

```python
df["TC_var_pct"] = df["TC"].pct_change() * 100          # variación % mensual
df["TC_media_12m"] = df["TC"].rolling(12).mean()         # promedio móvil 12 meses
df["Regimen"] = df["TC"].apply(lambda x: "TC alto" if x > 3.8 else "TC bajo")
df.head(15)
```

Equivalencia directa: `pct_change` = la fórmula de variación porcentual del Lab 1 arrastrada; `apply` = el `If` del Lab 2 aplicado fila por fila.

## 8. Paso 6 — CSV y exportación

```python
df.to_csv("/content/serie_procesada.csv", index=False)   # exportar a CSV
df.to_excel("/content/serie_procesada.xlsx", index=False) # volver a Excel
```

Flujo híbrido completo: Excel (BCRP) → Python (limpieza + variables) → Excel (entregable).

## 9. Reto en parejas

1. Descargue la serie de **PBI real** del BCRP, impórtela con `skiprows` correcto y calcule su variación anual.
2. ¿Cuántos meses tuvo inflación superior al rango meta (1–3 %)? Use `df[(df["Inflacion"]>3) | (df["Inflacion"]<1)].shape[0]`.
3. Genere la variable `Mes` (`df["Fecha"].dt.month`) y encuentre el mes con mayor TC promedio histórico.

## 10. Entregable (PA)

Cuaderno `Lab09_Apellido.ipynb` con:
- Importación corregida de 2 series BCRP reales (`info()` visible).
- Al menos 3 filtros y 2 columnas nuevas.
- Exportación a CSV y una celda Markdown con 2 hallazgos económicos.

## 11. Checklist del docente

- [ ] Distingue `Series` de `DataFrame` y `loc` de `iloc`.
- [ ] Corrige encabezados y tipos al importar (no acepta el `head()` sucio).
- [ ] Encadena condiciones con `&`/`|` y paréntesis.
- [ ] Exporta a Excel para el flujo híbrido.
