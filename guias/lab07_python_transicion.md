# Guía de Laboratorio 7 — Transición de Excel a Python: variables, listas y condicionales

**Semana 9 | Unidad III | Competencia ECO-PROG.5 | Google Colab | Duración: 2 h**

## 1. Objetivo

Configurar el entorno Google Colab con cuenta institucional `@untrm.edu.pe` y traducir los ejercicios de la Unidad I (interés compuesto, PBI, condicionales tributarios) a scripts Python, usando la equivalencia Excel→Python como puente.

**Tabla puente (pegarla en el cuaderno como texto Markdown):**

| Excel / VBA | Python |
|---|---|
| Celda con valor | Variable: `pbi = 2050000` |
| Rango `B2:B6` | Lista: `pbi = [1700000, 1920000, 1960000, 1980000, 2050000]` |
| Fórmula arrastrada | Bucle `for` o expresión vectorizada (más adelante, NumPy/Pandas) |
| `SI(cond; a; b)` | `if cond: ... else: ...` |
| Macro `Sub` | Script `.py` o celda ejecutable |
| Nombre de rango | Variable con nombre descriptivo |

## 2. Paso 0 — Abrir Colab

1. Ingrese a https://colab.research.google.com con su cuenta `@untrm.edu.pe`.
2. Archivo → Nuevo cuaderno → renombre a `Lab07_Transicion_Apellido.ipynb`.
3. Celdas: las de **código** se ejecutan con `Shift+Enter`; las de **texto (Markdown)** documentan. Regla del curso: cada bloque de código va precedido de un texto que explica el problema económico.

## 3. Paso 1 — Variables: celda → variable

```python
# PBI del Perú en millones de soles (dato ilustrativo)
pbi_nominal = 2_050_000
poblacion = 34_000_000
pbi_percapita = pbi_nominal * 1_000_000 / poblacion
print("PBI per cápita: S/", round(pbi_percapita, 2))
```

Cambie `pbi_nominal` y re-ejecute: mismo comportamiento que la plantilla del Lab 1. Tipos básicos: `int`, `float`, `str`, `bool`. Verificar con `type(pbi_nominal)`.

## 4. Paso 2 — Listas: rango → lista

```python
anios = [2020, 2021, 2022, 2023, 2024]
pbi   = [1_700_000, 1_920_000, 1_960_000, 1_980_000, 2_050_000]

# Indexación (¡empieza en 0!, como COINCIDIR devolviendo posición - 1)
print(anios[0])    # 2020
print(pbi[-1])     # último elemento: 2050000

# Variación porcentual entre dos años consecutivos
crec_2021 = (pbi[1] - pbi[0]) / pbi[0]
print(f"Crecimiento 2021: {crec_2021:.1%}")
```

## 5. Paso 3 — Interés compuesto (traducción del Lab 1/4)

En Excel: `=VF(TEA; años; 0; -monto)`. En Python:

```python
monto = 10_000      # S/
tea = 0.08          # 8 % anual
anios = 6

saldo = monto * (1 + tea) ** anios
print(f"Saldo final: S/ {saldo:,.2f}")
```

Y la trayectoria año a año (lo que en Excel sería un cronograma):

```python
trayectoria = []
saldo = monto
for anio in range(anios):
    saldo = saldo * (1 + tea)
    trayectoria.append(round(saldo, 2))
print(trayectoria)
```

## 6. Paso 4 — Condicionales if/elif/else (traducción del Lab 2)

```python
renta_neta_uit = 45      # renta neta anual medida en UIT

if renta_neta_uit <= 7:
    tramo = "Tramo 1: exento"
elif renta_neta_uit <= 30:
    tramo = "Tramo 2: 8%"
elif renta_neta_uit <= 60:
    tramo = "Tramo 3: 14%"
elif renta_neta_uit <= 90:
    tramo = "Tramo 4: 17%"
else:
    tramo = "Tramo 5: 20%"

print(tramo)
```

Elasticidad con lógica compuesta (`and` / `or` equivalen a `Y` / `O` de Excel):

```python
elasticidad = -0.8
if abs(elasticidad) > 1:
    tipo = "Demanda elástica"
elif abs(elasticidad) < 1:
    tipo = "Demanda inelástica"
else:
    tipo = "Elasticidad unitaria"
print(tipo)
```

Equivalencia `SI.ERROR` → manejo de excepciones (solo introducción):

```python
try:
    ratio = pbi_nominal / 0
except ZeroDivisionError:
    print("Datos inválidos: división entre cero")
```

## 7. Paso 5 — De macro a script

Compare en clase: el `Sub LimpiarBCRP()` del Lab 4 (acciones sobre celdas) vs. un script Python (transformaciones sobre datos en memoria). Anticipe: en la Unidad III/IV los datos ya no "viven en celdas" sino en estructuras (listas → DataFrames).

## 8. Reto en parejas

1. Calcule el CAGR de la lista `pbi` (fórmula `(ultimo/primero)**(1/4)-1`) y compruebe contra el Lab 6.
2. Escriba el clasificador de tramo en una **función** `clasificar_tramo(uit)` (solo esbozo; se formaliza en el Lab 8).
3. Convierta la equivalencia `PIB per cápita` para una lista de 3 países usando listas paralelas `paises`, `pbi_l`, `pobl_l`.

## 9. Entregable (PA)

Cuaderno `Lab07_Apellido.ipynb` compartido (botón Compartir → "Cualquiera con el enlace: Lector") con:
- Tabla puente Excel→Python en Markdown.
- Secciones 3–6 completas y ejecutadas (salidas visibles).
- Reto 1 resuelto con un comentario que verifique la coincidencia con VBA.

## 10. Checklist del docente

- [ ] Ejecuta celdas con Shift+Enter y distingue código de Markdown.
- [ ] Indexa listas correctamente (recuerda que empieza en 0).
- [ ] Traduce `SI` anidado → `if/elif/else` sin ayuda.
- [ ] Explica qué es una variable frente a una celda.
