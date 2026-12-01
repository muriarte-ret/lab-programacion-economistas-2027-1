Attribute VB_Name = "ModuloLab05"
' ============================================================
' LAB 5 - Validación presupuestal con condicionales (Semana 6)
' Hoja "Presupuesto": A=Pliego, B=PIM, C=Devengado, D=%Avance, E=Alerta
' Asignar CalcularAvance a un botón "ACTUALIZAR ALERTAS"
' ============================================================
Option Explicit

Sub CalcularAvance()
    Dim pim As Double
    Dim devengado As Double
    Dim avance As Double
    Dim i As Long
    Dim criticos As Long

    i = 2                      ' primera fila de datos
    criticos = 0

    Do While Cells(i, 1).Value <> ""
        If IsNumeric(Cells(i, 2).Value) And IsNumeric(Cells(i, 3).Value) _
           And Cells(i, 2).Value > 0 Then

            pim = Cells(i, 2).Value
            devengado = Cells(i, 3).Value
            avance = devengado / pim

            Cells(i, 4).Value = avance
            Cells(i, 4).NumberFormat = "0.0%"

            If avance < 0.25 Then
                Cells(i, 5).Value = "CRITICO: ejecucion muy baja"
                Rows(i).Interior.Color = vbRed
                criticos = criticos + 1
            ElseIf avance < 0.6 Then
                Cells(i, 5).Value = "EN ALERTA: avance parcial"
                Rows(i).Interior.ColorIndex = 0
            ElseIf avance <= 1 Then
                Cells(i, 5).Value = "OK"
                Rows(i).Interior.ColorIndex = 0
            Else
                Cells(i, 5).Value = "REVISAR: devengado mayor al PIM"
                Rows(i).Interior.ColorIndex = 0
            End If
        Else
            Cells(i, 4).Value = ""
            Cells(i, 5).Value = "DATO INVALIDO"
            Rows(i).Interior.Color = vbYellow
        End If

        i = i + 1
    Loop

    Range("G2").Value = criticos
    MsgBox "Pliegos criticos: " & criticos, vbExclamation, "Alerta presupuestal"
End Sub
