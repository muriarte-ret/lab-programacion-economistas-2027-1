Attribute VB_Name = "ModuloLab04"
' ============================================================
' LAB 4 - Macros de limpieza de reportes BCRP (Semana 5)
' Pegar en el VBE: Alt+F11 -> Insertar -> Módulo (o importar este .bas)
' Guardar el libro SIEMPRE como .xlsm
' ============================================================
Option Explicit

' --- Versión grabada (resultado típico de la Grabadora de Macros) ---
Sub LimpiarBCRP()
    Rows("1:4").Select
    Selection.Delete Shift:=xlUp
    Range("A1").Value = "Fecha"
    Columns("B:B").Select
    Selection.TextToColumns Destination:=Range("B1"), DataType:=xlDelimited, _
        FieldInfo:=Array(1, 1), TrailingMinusNumbers:=True
    Range("A1:B1").Select
    Selection.Font.Bold = True
    Selection.AutoFilter
End Sub

' --- Versión refactorizada (editar a mano: sin .Select ni Selection) ---
Sub LimpiarBCRP_Refactorizada()
    Dim ws As Worksheet
    Dim ultimaFila As Long

    Set ws = ActiveSheet
    ultimaFila = ws.Cells(ws.Rows.Count, 1).End(xlUp).Row

    ws.Rows("1:4").Delete Shift:=xlUp
    ws.Range("A1").Value = "Fecha"
    ws.Range("B1").Value = "Tipo de cambio interbancario (S/ por US$)"

    With ws.Range("A1:B1")
        .Font.Bold = True
        .Interior.Color = RGB(31, 78, 121)
        .Font.Color = vbWhite
    End With

    ws.Columns("B").TextToColumns Destination:=ws.Range("B1"), _
        DataType:=xlDelimited, FieldInfo:=Array(1, 1), TrailingMinusNumbers:=True

    ws.Range("A1").CurrentRegion.AutoFilter
    ws.Columns("A:B").AutoFit
    MsgBox "Reporte limpio: " & ultimaFila - 5 & " registros procesados.", _
           vbInformation, "Limpieza BCRP"
End Sub

' --- Segunda macro del reto ---
Sub FormatearTitulo()
    With ActiveSheet.Range("A1")
        .Value = "TIPO DE CAMBIO INTERBANCARIO - BCRP"
        .Font.Bold = True
        .Font.Size = 14
        .Interior.Color = RGB(31, 78, 121)
        .Font.Color = vbBlue
    End With
End Sub
