# Guía de Laboratorio 6 — VBA: For…Next, Do While y Funciones Definidas por el Usuario

**Semana 7 | Unidad II | Competencias ECO-PROG.3 y ECO-PROG.4 | Excel + VBE | Duración: 2 h**

## 1. Objetivo

Programar estructuras repetitivas (`For…Next`, `Do While`) sobre rangos de datos y crear una **Función Definida por el Usuario (UDF)** propia — `=VAN_ECONOMICO()` — que se use como cualquier función de Excel, más un bucle para calcular tasas de crecimiento de múltiples series.

**Conceptos clave:** iteración indexada vs. condicional, modularización, `Function … End Function`, parámetros, `For Each`.

## 2. Parte A — Bucle For…Next: tasas de crecimiento de múltiples series

Hoja `SeriesBCRP` (pegar 3–4 series del BCRP: PBI, inflación, tipo de cambio, TCN):

|   | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| 1 | **Serie** | 2020 | 2021 | 2022 | 2023 | 2024 | **CAGR 2020-24** |
| 2 | PBI real (mill. S/) | 1 700 000 | 1 920 000 | 1 960 000 | 1 980 000 | 2 050 000 | |
| 3 | IPC (índice) | 100 | 106.3 | 108.6 | 110.9 | 113.2 | |
| 4 | TC interbancario | 3.55 | 3.98 | 3.82 | 3.70 | 3.75 | |

Código con `For` sobre las filas de series y cálculo de la tasa de crecimiento anual compuesta:

```vba
Sub CalcularCAGR()
    Dim fila As Long
    Dim anios As Double
    Dim cagr As Double
    
    anios = 4   ' 2020 -> 2024
    
    For fila = 2 To 4
        cagr = ((Cells(fila, 6).Value / Cells(fila, 2).Value) ^ (1 / anios) - 1)
        Cells(fila, 7).Value = cagr
        Cells(fila, 7).NumberFormat = "0.00%"
    Next fila
End Sub
```

Versión equivalente con `Do While` (cuando no se conoce el número de filas):

```vba
    fila = 2
    Do While Cells(fila, 1).Value <> ""
        ' ... mismo cálculo ...
        fila = fila + 1
    Loop
```

**Cuándo usar cada uno:** `For` cuando conozco el límite; `Do While` cuando la condición manda (datos hasta una fila vacía).

## 3. Parte B — Función Definida por el Usuario =VAN_ECONOMICO()

En un Módulo nuevo:

```vba
Function VAN_ECONOMICO(tasa As Double, flujos As Range) As Double
    Dim van As Double
    Dim i As Long
    Dim celda As Range
    
    van = 0
    i = 0
    For Each celda In flujos
        van = van + celda.Value / (1 + tasa) ^ i
        i = i + 1
    Next celda
    
    VAN_ECONOMICO = van
End Function
```

Uso en la hoja `Proyecto` (flujos en `B2:B7` incluyendo la inversión inicial negativa, tasa en `B9`):

```
=VAN_ECONOMICO(B9; B2:B7)
```

Explicar:
- Una `Function` **devuelve un valor** asignándolo a su propio nombre; un `Sub` solo ejecuta acciones. Por eso la UDF aparece en el asistente de funciones.
- El parámetro `flujos As Range` recibe un rango; `For Each` lo recorre celda por celda.
- Verificación cruzada: compare con `=VNA(B9;B3:B7)+B2` — deben coincidir (esta UDF descuenta desde el periodo 0 con los flujos completos).

## 4. Parte C — UDF con lógica: =TIR_APROX y decisión

```vba
Function DECISION_PROYECTO(van As Double, tir As Double, tema As Double) As String
    If van > 0 And tir > tema Then
        DECISION_PROYECTO = "ACEPTAR"
    ElseIf van > 0 Or tir > tema Then
        DECISION_PROYECTO = "EVALUAR: criterios discordantes"
    Else
        DECISION_PROYECTO = "RECHAZAR"
    End If
End Function
```

Uso: `=DECISION_PROYECTO(B10; B11; B9)`.

## 5. Parte D — Bucle para encontrar la TIR (prueba y error)

```vba
Function TIR_APROX(flujos As Range) As Double
    Dim tasa As Double
    Dim paso As Double
    Dim i As Long
    
    paso = 0.01
    For i = 1 To 10000
        If VAN_ECONOMICO(tasa, flujos) >= 0 Then
            tasa = tasa + paso
        Else
            tasa = tasa - paso
        End If
        paso = paso / 2
    Next i
    TIR_APROX = tasa
End Function
```

Pregunta guía: ¿qué está haciendo este algoritmo? (Búsqueda binaria del cambio de signo del VAN.) Conecta con la TIR vista en la semana 4 y anticipa la noción de iteración numérica en Python.

## 6. Reto en parejas

1. Cree `=CRECIMIENTO_PROMEDIO(rango)` que devuelva el promedio de las variaciones porcentuales fila a fila de una serie.
2. Agregue validación: si algún valor del rango no es numérico, devolver `CVErr(xlErrValue)` o el texto "ERROR".
3. Documente sus funciones con comentarios `' ...` (encabezado, parámetros, ejemplo de uso).

## 7. Entregable (PA)

`Apellido_Lab06_VBA.xlsm` con módulo de UDFs (`VAN_ECONOMICO`, `DECISION_PROYECTO`, `TIR_APROX`), hoja `Proyecto` con la verificación cruzada contra `VNA`/`TIR` nativas, y hoja `SeriesBCRP` con el CAGR calculado por bucle.

## 8. Checklist del docente

- [ ] Distingue `Sub` de `Function` y sabe dónde aparece cada una.
- [ ] Usa `For Each` sobre un Range y controla el índice del periodo.
- [ ] Verifica su UDF contra las funciones nativas de Excel.
- [ ] Explica en sus palabras qué hace la búsqueda iterativa de la TIR.
