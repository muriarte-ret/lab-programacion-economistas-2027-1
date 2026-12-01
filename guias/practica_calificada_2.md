# Práctica Calificada 2 (PC2) — Agrupación, resumen estadístico y flujo Excel → Python → Excel

**Semana 12 | Unidad III | EE 40 % | Google Colab | Duración: 2 h (individual)**

## 1. Objetivo

Replicar en Python una Tabla Dinámica (Lab 3) sobre una base ENAHO simplificada (INEI): `groupby`, `describe`, tablas resumen, tratamiento de valores nulos y exportación a Excel.

## 2. Base de trabajo

Base `enaho_simplificada.csv` preparada por el docente con columnas (extraídas de la ENAHO 2023, módulo 5 – Empleo e ingresos, distrito/ámbito de la región Amazonas + nacional):

| Columna | Descripción |
|---|---|
| `ubigeo` | código de distrito |
| `region` | Amazonas / otras |
| `area` | Urbano / Rural |
| `sexo` | Hombre / Mujer |
| `edad` | años |
| `nivel_edu` | Primaria / Secundaria / Superior |
| `horas_sem` | horas trabajadas por semana |
| `ingreso_mensual` | ingresos por trabajo (S/) — con valores faltantes a propósito |

## 3. Parte A — Carga e inspección (15 pts)

```python
import pandas as pd
df = pd.read_csv("/content/enaho_simplificada.csv")
df.head(); df.shape; df.dtypes
df.isna().sum()                      # valores nulos por columna
df["ingreso_mensual"] = df["ingreso_mensual"].fillna(df["ingreso_mensual"].median())
```

Pregunta escrita en el examen: ¿por qué se imputa con la mediana y no con el promedio? (Robustez ante valores extremos de ingreso.)

## 4. Parte B — Estadística descriptiva (20 pts)

```python
df["ingreso_mensual"].describe()
df.groupby("area")["ingreso_mensual"].describe()      # urbano vs rural
df.groupby("nivel_edu")["ingreso_mensual"].mean()
```

## 5. Parte C — groupby multicolumna = Tabla Dinámica (35 pts)

Equivale a: Filas = `region, area`; Columnas = `sexo`; Valores = media de `ingreso_mensual`:

```python
tabla = df.groupby(["region", "area", "sexo"])["ingreso_mensual"].mean().round(0)
tabla.unstack("sexo")            # pivotar como tabla dinámica
```

Brecha de ingresos por género:

```python
brecha = tabla.unstack("sexo")
brecha["brecha_pct"] = (brecha["Hombre"] / brecha["Mujer"] - 1) * 100
brecha.sort_values("brecha_pct", ascending=False)
```

## 6. Parte D — Variables derivadas y exportación (30 pts)

```python
def grupo_edad(e):
    if e < 30:   return "Joven (14-29)"
    elif e < 60: return "Adulto (30-59)"
    else:        return "Adulto mayor (60+)"

df["grupo_edad"] = df["edad"].apply(grupo_edad)
resumen = df.groupby(["region", "grupo_edad"]).agg(
    n=("ingreso_mensual", "size"),
    ingreso_prom=("ingreso_mensual", "mean"),
    horas_prom=("horas_sem", "mean"),
).round(1)

resumen.to_excel("/content/resumen_enaho.xlsx")       # entrega en Excel
```

## 7. Criterios de calificación

| Parte | Puntos | Verificación |
|---|---|---|
| A Carga y nulos | 15 | `isna().sum()` ejecutado e imputación justificada |
| B Descriptivos | 20 | `describe` por grupos correcto |
| C groupby/pivot | 35 | Tabla dinámica replicada + brecha calculada |
| D Función + export | 30 | `apply` correcto y `.xlsx` descargado |

## 8. Retroalimentación

- Modelo de solución y corrección en máximo 5 días hábiles.
- La tabla exportada se reutiliza en la Unidad IV (Lab 10 y 11) como insumo de visualización.
