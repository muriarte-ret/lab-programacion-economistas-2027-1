# Guía de Laboratorio 1 — Plantilla dinámica del PBI por el método del gasto

**Semana 1 | Unidad I | Competencia ECO-PROG.1 | Excel | Duración: 2 h**

## 1. Objetivo

Construir una plantilla dinámica del PBI del Perú (y de Amazonas) por el método del gasto, calculando variaciones porcentuales, PBI real y deflactor de precios, aplicando referencias relativas, absolutas ($) y mixtas, y nombres de rangos como variables.

**Conceptos clave:** referencia relativa (`A1`), absoluta (`$A$1`), mixta (`$A1`, `A$1`), nombre de rango (Administrador de Nombres), estructura de una tabla económica.

## 2. Materiales

- Microsoft Excel (cualquier versión 2016+).
- Datos de ejemplo (reemplazar por series oficiales descargadas de BCRPData: PBI por tipo de gasto, cuadro "PBI según demanda interna y externa").

## 3. Paso 1 — Construir la base de datos

En una hoja llamada `Datos`, digite:

|   | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| 1 | **Año** | **Consumo (C)** | **Inversión (I)** | **Gasto público (G)** | **Exportaciones (X)** | **Importaciones (M)** | **PBI nominal** |
| 2 | 2020 | 1 250 000 | 380 000 | 310 000 | 445 000 | 395 000 | *fórmula* |
| 3 | 2021 | 1 340 000 | 430 000 | 325 000 | 510 000 | 445 000 | *fórmula* |
| 4 | 2022 | 1 380 000 | 445 000 | 335 000 | 545 000 | 470 000 | *fórmula* |
| 5 | 2023 | 1 410 000 | 455 000 | 348 000 | 560 000 | 485 000 | *fórmula* |
| 6 | 2024 | 1 455 000 | 475 000 | 360 000 | 590 000 | 505 000 | *fórmula* |

*(Valores en millones de soles, ilustrativos.)*

En `G2` escriba la identidad macroeconómica del método del gasto:

```
=B2+C2+D2+E2-F2
```

Arrastre desde el controlador de relleno (esquina inferior derecha) hasta `G6`. Observe: **la referencia relativa se ajusta sola por fila**. Esto es "pensamiento computacional": una fórmula, muchas filas.

## 4. Paso 2 — Nombres de rangos como variables

1. Seleccione `A2:A6` y en el **Cuadro de Nombres** (a la izquierda de la barra de fórmulas) escriba `Años`.
2. Seleccione `G2:G6` y nómbrelo `PBI`.
3. En una celda aparte (por ejemplo `J1`) escriba la población del Perú `34 000 000` y nómbrela `Poblacion` (Fórmulas → Crear de la selección o Cuadro de Nombres).
4. Verifique en **Fórmulas → Administrador de Nombres**.

En `H2` calcule el PBI per cápita usando el nombre como si fuera una variable:

```
=PBI2/Poblacion
```

> Equivalencia con programación: un nombre de rango = una variable; la fórmula = una expresión.

## 5. Paso 3 — Variaciones porcentuales (crecimiento)

En la hoja `Análisis`, construya la columna de crecimiento anual del PBI:

- En `B3` (fila del año 2021): `=(Datos!G3-Datos!G2)/Datos!G2` y formato porcentaje de 1 decimal.
- Versión con referencia absoluta al PBI base 2020 (índice de crecimiento respecto al año base): en `C2` use `=Datos!G2/$Datos$G$2*100` y arrastre. La fila y columna del año base **no deben moverse**: por eso `$G$2`.

**Regla práctica para enseñar:** pregunte al estudiante "¿qué referencia debe moverse cuando arrastro hacia abajo y cuál no?". Relativo = se mueve; absoluto = clavado; mixto = se mueve solo en una dirección.

## 6. Paso 4 — PBI real y deflactor de precios

Agregue en `Datos`:

| I | J | K |
|---|---|---|
| **Índice de precios (deflactor)** | **PBI real** | **Crecimiento real %** |
| `=G2/$G$2*100` (base 2020) | `=G2/I2*100` | `=(J3-J2)/J2` |

Interpretación económica: el deflactor mide el cambio de precios entre PBI nominal y real; el crecimiento real elimina el efecto inflación. Relacione con el curso de Estadística Descriptiva.

## 7. Paso 5 — Formato y control de calidad de la plantilla

1. Aplique formato de número con separador de miles y 0 decimales (Ctrl+1).
2. Con **Formato condicional**, coloree en verde crecimientos ≥ 3 % y en rojo los negativos.
3. Pruebe la plantilla: cambie el valor de `C6` (Inversión 2024) y verifique que **todo se recalcula en cadena** (PBI → per cápita → variaciones → real). Esa es la "plantilla automatizada".

## 8. Reto en parejas (10 min)

1. Agregue una columna `Participación de X en el PBI (%)` = `E/G`.
2. Calcule cuántos años tardaría el PBI en duplicarse con el crecimiento promedio 2021–2024 usando la aproximación de la regla del 70 (`=70/tasa_promedio`). *Pista: promedio con `=PROMEDIO(rango)`.*
3. Copie la plantilla y adáptela con datos de la región Amazonas (ENE/INEI regional).

## 9. Entregable (Producto Acreditable — PA)

Archivo `ApellidoPaterno_Lab01_PBI.xlsx` con:
- Hoja `Datos` completa y con nombres de rangos definidos (`Años`, `PBI`, `Poblacion`).
- Hoja `Análisis` con crecimiento nominal y real, y formato condicional.
- Una celda de texto (Insertar → Cuadro de texto) con 2 conclusiones económicas.

## 10. Checklist del docente

- [ ] Usa `$` correctamente donde no debe moverse la referencia.
- [ ] Define y usa al menos 3 nombres de rango.
- [ ] La plantilla se recalcula correctamente al cambiar un dato fuente.
- [ ] Interpreta la diferencia PBI nominal vs. real.
