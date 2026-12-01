# Guía de Laboratorio 4 — Grabadora de Macros y limpieza de reportes del BCRP

**Semana 5 | Unidad II | Competencia ECO-PROG.3 | Excel + VBE | Duración: 2 h**

> **Nota de numeración:** el sílabo rotula esta práctica como "(Lab. 4)"; la guía de la semana 4 es el instrumento de la PC1. Mantener la secuencia oficial de guías de laboratorio.

## 1. Objetivo

Automatizar la limpieza y el formateo de un reporte estadístico descargado de BCRPData usando la Grabadora de Macros, y comprender el entorno Editor de Visual Basic (VBE) y la estructura de un procedimiento `Sub`.

**Conceptos clave:** macro, libro habilitado `.xlsm`, cinta Programador, VBE, módulos, `Sub ... End Sub`, seguridad de macros.

## 2. Preparación (10 min)

1. Habilitar la pestaña **Programador**: Archivo → Opciones → Personalizar cinta → marcar "Programador".
2. Configurar el centro de confianza para el aula: Programador → Seguridad de macros → "Deshabilitar macros VBA con notificación".
3. Guardar SIEMPRE como **Libro de Excel habilitado para macros (.xlsm)**. Un `.xlsx` borra las macros al guardar — error clásico del primer día.

## 3. Paso 1 — Descargar el reporte "sucio" del BCRP

1. Ingrese a https://estadisticas.bcrp.gob.pe/ → Series estadísticas.
2. Seleccione una serie, por ejemplo: **PBI real (var. % anual)** o **Tipo de cambio interbancario**.
3. Elija periodicidad mensual/anual y descargue **formato Excel (.xlsx)**.
4. Observe los problemas típicos: filas de encabezado múltiples, notas al pie, fechas como texto ("Ene.2026"), columnas sin nombre, valores como texto.

## 4. Paso 2 — Grabar la macro de limpieza (modo demostración)

Programador → **Grabar macro** → nombre `LimpiarBCRP`, atajo Ctrl+Shift+L, "Guardar en: Este libro". Realice con el ratón:

1. Eliminar las 3 primeras filas de metadatos (clic derecho → Eliminar).
2. Renombrar `A1` como `Fecha`.
3. Datos → **Texto en columnas** (Delimitado) para separar fechas pegadas; o Reemplazar (Ctrl+L) `Ene.` → `01/`, `Feb.` → `02/`, etc.
4. Convertir la columna de valores a número: seleccionar → usar el botón de advertencia "Convertir a número" o `Datos → Texto en columnas → Finalizar`.
5. Aplicar formato: negrita en encabezado, autofiltro, congelar paneles, formato de miles.
6. **Detener la grabación.**

## 5. Paso 3 — Inspeccionar el código generado (VBE)

Programador → Visual Basic (Alt+F11). En *Módulos → Módulo1* encontrará:

```vba
Sub LimpiarBCRP()
'
' LimpiarBCRP Macro
' Atajo: CTRL+MAYÚS+L
'
    Rows("1:3").Select
    Selection.Delete Shift:=xlUp
    Range("A1").Value = "Fecha"
    Columns("A:A").TextToColumns ...
    Range("A1:B1").Font.Bold = True
    Range("A1:B1").AutoFilter
    ...
End Sub
```

Explicar en vivo:
- Todo procedimiento se abre con `Sub Nombre()` y cierra con `End Sub`.
- `Range("A1").Select` + `Selection...` es el "lenguaje del ratón grabado": funciona, pero es ineficiente.
- La refactorización mínima: eliminar `.Select` → `Rows("1:3").Delete Shift:=xlUp`.

## 6. Paso 4 — Ejecutar y hacer robusta la macro

1. Pegue un **nuevo** reporte BCRP descargado del día en otra hoja y ejecute `LimpiarBCRP` (F5 en el VBE o el atajo). Discuta: ¿funcionó igual? ¿Falló en algo? (Las macros grabadas son "frágiles": dependen de posiciones fijas.)
2. Mejoras grabadas con referencias: usar `Range("A1").CurrentRegion` en vez de selecciones fijas (mostrar el cambio escribiéndolo a mano).

## 7. Paso 5 — Botón de ejecución

Programador → Insertar → **Botón (control de formulario)** → dibuje en la hoja → asignar macro `LimpiarBCRP` → renombrarlo "LIMPIAR REPORTE". Ahora cualquier analista junior puede limpiar el reporte con un clic.

## 8. Reto en parejas

1. Grabe una segunda macro `FormatearTitulo` que ponga el título del reporte en la celda `A1` (negrita, 14 pt, fondo azul) y la asocie a otro botón.
2. Abra el VBE y cambie a mano el color de fuente del título: `Range("A1").Font.Color = vbBlue`.
3. Pregunta de control: ¿qué pasa si guarda como `.xlsx`? (Se pierden las macros — verificarlo con un archivo de prueba.)

## 9. Entregable (PA)

`Apellido_Lab04_BCRP.xlsm` con:
- Reporte original descargado del BCRP (hoja `Crudo`).
- Hoja `Limpio` resultado de la macro, con 2 botones asignados.
- Módulo con las macros grabadas y **una línea editada a mano** (por ejemplo el color del título).

## 10. Checklist del docente

- [ ] Guarda en `.xlsm` desde el inicio.
- [ ] Sabe abrir el VBE y localizar el código de su macro.
- [ ] Explica qué hace cada línea principal del código grabado.
- [ ] Entiende la fragilidad de las macros grabadas (posiciones fijas).
