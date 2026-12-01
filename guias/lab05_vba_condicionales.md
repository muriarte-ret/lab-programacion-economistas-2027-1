# Guía de Laboratorio 5 — VBA: variables, Range/Cells y condicionales If…Then…Else

**Semana 6 | Unidad II | Competencia ECO-PROG.4 | Excel + VBE | Duración: 2 h**

## 1. Objetivo

Escribir el primer código VBA a mano: declarar variables con `Dim`, leer y escribir celdas con `Range` y `Cells`, y construir un botón ejecutable que valide datos presupuestales (MEF) y genere alertas automáticas de déficit.

**Conceptos clave:** `Dim`, tipos de datos (`Double`, `String`, `Long`), `Range("A1").Value`, `Cells(fila, columna)`, `If…Then…ElseIf…Else…End If`.

## 2. Base de datos presupuestal simplificada (MEF)

Hoja `Presupuesto`:

|   | A | B | C | D | E |
|---|---|---|---|---|---|
| 1 | **Pliego / Municipio** | **PIM (S/)** | **Devengado (S/)** | **% Avance** | **Alerta** |
| 2 | Municipalidad Utcubamba | 85 000 000 | 68 000 000 | | |
| 3 | Municipalidad Bagua | 62 000 000 | 41 500 000 | | |
| 4 | Sub Región Chachapoyas | 48 000 000 | 12 800 000 | | |
| 5 | GR Amazonas - Salud | 120 000 000 | 104 000 000 | | |
| 6 | GR Amazonas - Educación | 210 000 000 | 189 000 000 | | |

*(Datos ilustrativos; en clase se puede usar la Consulta Amigable de MEF.)*

## 3. Paso 1 — Declarar variables y tipos

Insertar un Módulo nuevo (VBE → Insertar → Módulo) y escribir:

```vba
Sub CalcularAvance()
    Dim pim As Double
    Dim devengado As Double
    Dim avance As Double
    Dim i As Long
    
    i = 2                       ' primera fila de datos
    Do While Cells(i, 1).Value <> ""    ' (se verá a fondo en la semana 7)
        pim = Cells(i, 2).Value
        devengado = Cells(i, 3).Value
        avance = devengado / pim
        Cells(i, 4).Value = avance
        i = i + 1
    Loop
End Sub
```

Formato de la columna D como porcentaje desde Excel. Explicar: `Cells(fila, columna)` es la forma "matemática" de referirse a una celda, ideal dentro de bucles.

## 4. Paso 2 — Condicionales y alertas

Amplíe el procedimiento dentro del bucle:

```vba
        If avance < 0.25 Then
            Cells(i, 5).Value = "CRITICO: ejecucion muy baja"
        ElseIf avance < 0.6 Then
            Cells(i, 5).Value = "EN ALERTA: avance parcial"
        ElseIf avance <= 1 Then
            Cells(i, 5).Value = "OK"
        Else
            Cells(i, 5).Value = "REVISAR: devengado mayor al PIM"
        End If
```

Además, colorea la fila crítica:

```vba
        If avance < 0.25 Then
            Rows(i).Interior.Color = vbRed
        Else
            Rows(i).Interior.ColorIndex = 0
        End If
```

## 5. Paso 3 — Depuración (método analítico)

1. Coloque un punto de interrupción (F9) en la línea `avance = devengado / pim` y ejecute (F5).
2. Paso a paso con **F8**; observe el valor de las variables pasando el cursor encima.
3. Provoque un error a propósito: escriba texto en una celda de PIM y ejecute. Discuta el error "Tipo de datos no coincidente" y cómo evitarlo (validación de datos en Excel o `If Not IsNumeric(...)`).

```vba
        If IsNumeric(Cells(i, 2).Value) And IsNumeric(Cells(i, 3).Value) Then
            ' cálculo normal
        Else
            Cells(i, 5).Value = "DATO INVALIDO"
        End If
```

## 6. Paso 4 — Botón ejecutable

1. Vuelva a Excel → Programador → Insertar → Botón → dibújelo en `Presupuesto`.
2. Asígnelo a `CalcularAvance` y renómbrelo "ACTUALIZAR ALERTAS".

## 7. Reto en parejas

1. Agregue una celda resumen en `G2`: número de pliegos en estado CRÍTICO, contado con un acumulador (`If ... Then criticos = criticos + 1`) y escrito al final: `Range("G2").Value = criticos`.
2. Agregue una alerta con mensaje emergente: `MsgBox "Pliegos críticos: " & criticos, vbExclamation, "Alerta presupuestal"`.
3. Modifique la regla: dos alertas simultáneas con `Or` en una sola condición (avance < 0.25 o desviación absoluta > 30 %).

## 8. Entregable (PA)

`Apellido_Lab05_Presupuesto.xlsm`: hoja con datos, código con `Dim`, lectura con `Cells`, cadena `If/ElseIf/Else`, manejo de datos no numéricos, botón funcional y captura del MsgBox.

## 9. Checklist del docente

- [ ] Declara variables con tipo (`Double`, `Long`) y sabe por qué (no usar `Variant` por defecto).
- [ ] Sabe depurar con F8 y leer el error de tipo.
- [ ] La condición del bucle `Do While Cells(i,1) <> ""` evita procesar filas vacías.
- [ ] El botón ejecuta sin errores.
