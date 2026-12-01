Attribute VB_Name = "ModuloLab06"
' ============================================================
' LAB 6 - Bucles y Funciones Definidas por el Usuario (Semana 7)
' Hoja "SeriesBCRP": A=Serie, B..F=2020..2024, G=CAGR
' Hoja "Proyecto":   B2:B7=flujos (Año 0 negativo), B9=tasa
' ============================================================
Option Explicit

' ---------- Parte A: bucles ----------
Sub CalcularCAGR()
    Dim fila As Long
    Dim anios As Double
    Dim cagr As Double

    anios = 4

    For fila = 2 To 5
        cagr = ((Cells(fila, 6).Value / Cells(fila, 2).Value) ^ (1 / anios)) - 1
        Cells(fila, 7).Value = cagr
        Cells(fila, 7).NumberFormat = "0.00%"
    Next fila
End Sub

Sub CalcularCAGR_DoWhile()
    Dim fila As Long
    Dim anios As Double

    anios = 4
    fila = 2
    Do While Cells(fila, 1).Value <> ""
        Cells(fila, 7).Value = ((Cells(fila, 6).Value / Cells(fila, 2).Value) ^ (1 / anios)) - 1
        Cells(fila, 7).NumberFormat = "0.00%"
        fila = fila + 1
    Loop
End Sub

' ---------- Parte B: función definida por el usuario ----------
' Descuenta el flujo del periodo 0 sin descontar (año 0) y los siguientes a "tasa".
' Uso en la hoja:  =VAN_ECONOMICO(B9; B2:B7)
Function VAN_ECONOMICO(tasa As Double, flujos As Range) As Double
    Dim van As Double
    Dim i As Long
    Dim celda As Range

    van = 0
    i = 0
    For Each celda In flujos
        van = van + celda.Value / ((1 + tasa) ^ i)
        i = i + 1
    Next celda

    VAN_ECONOMICO = van
End Function

Function DECISION_PROYECTO(van As Double, tir As Double, tema As Double) As String
    If van > 0 And tir > tema Then
        DECISION_PROYECTO = "ACEPTAR"
    ElseIf van > 0 Or tir > tema Then
        DECISION_PROYECTO = "EVALUAR: criterios discordantes"
    Else
        DECISION_PROYECTO = "RECHAZAR"
    End If
End Function

' ---------- Parte D: TIR por búsqueda iterativa ----------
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

' ---------- Reto: crecimiento promedio de una serie ----------
Function CRECIMIENTO_PROMEDIO(serie As Range) As Variant
    Dim celda As Range
    Dim suma As Double
    Dim n As Long
    Dim anterior As Double

    suma = 0
    n = 0
    anterior = 0
    For Each celda In serie
        If Not IsNumeric(celda.Value) Then
            CRECIMIENTO_PROMEDIO = "ERROR: datos no numericos"
            Exit Function
        End If
        If n > 0 Then
            suma = suma + (celda.Value / anterior - 1)
        End If
        anterior = celda.Value
        n = n + 1
    Next celda

    If n > 1 Then
        CRECIMIENTO_PROMEDIO = suma / (n - 1)
    Else
        CRECIMIENTO_PROMEDIO = "ERROR: se requieren 2+ datos"
    End If
End Function
