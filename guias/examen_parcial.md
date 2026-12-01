# Examen Parcial (Semana 8) — Caso práctico integrado Excel + VBA

**Unidad I y II | EE 40 % | Duración: 2 h en laboratorio | Individual**

## 1. Caso: "Oficina de estadística de la Sub Región Utcubamba"

Usted es asistente de la oficina de estadística. Recibe un archivo Excel con:
- Hoja `Crudo`: reporte mensual de recaudación municipal y ejecución presupuestal con encabezados de metadatos y valores como texto (simula un reporte descargado).
- Hoja `Parametros`: UIT, meta anual de recaudación, tasa TEMA de un proyecto de electrónica rural.

## 2. Tareas evaluadas (100 puntos)

### Tarea 1 — Limpieza automatizada (25 pts)

1. Grabe una macro `Limpiar` que elimine los metadatos, convierta valores a número y dé formato de tabla con autofiltro.
2. Edite el código en el VBE para que funcione con `CurrentRegion` (no con rangos fijos).

### Tarea 2 — Lógica condicional (25 pts)

3. En `Crudo`, calcule el % de ejecución mensual (devengado/PIM) y clasifique con `SI.CONJUNTO` o VBA:
   - `>= 90 %`: "EN META"; `60–89 %`: "EN ALERTA"; `< 60 %`: "CRITICO".
4. Alerta compuesta: "RIESGO DOBLE" cuando la ejecución es crítica **y** la recaudación está por debajo de la meta mensual (`Y`).

### Tarea 3 — Cruce y resumen (25 pts)

5. Cruce el reporte con una tabla de tipos de gasto (`BUSCARV` o `INDICE+COINCIDIR`) para etiquetar cada partida.
6. Construya una Tabla Dinámica: suma de devengado por tipo de gasto y mes, con segmentación.

### Tarea 4 — Programación en VBA (25 pts)

7. Escriba un `Sub ValidarReporte()` con:
   - `Dim` de variables tipadas;
   - bucle `For` o `Do While` sobre las filas;
   - `If/ElseIf/Else` que coloree filas críticas y cuente los críticos;
   - `MsgBox` final con el resumen.
8. Cree la función `=VAN_RECAUDACION(tasa; flujos)` (análoga a `VAN_ECONOMICO`) y evalúe el proyecto de la hoja `Parametros`, decidiendo con su función `DECISION_PROYECTO`.
9. Botón "VALIDAR" que ejecute todo con un clic.

## 3. Criterios de calificación transversales

- Código funciona sin errores al momento de la entrega (ejecutar frente al docente).
- Buena práctica: parámetros editables, sin valores "pegados" dentro de las fórmulas.
- Nombres de variables y hojas legibles.
- Archivo guardado en **.xlsm**.

## 4. Rúbrica sintética

| Nivel | Descripción |
|---|---|
| 18–20 | Todo funcional, código limpio, sin intervención del docente |
| 14–17 | Funcional con errores menores de formato o detalle |
| 12–13 | Funcional parcialmente (mín. 2 de 4 tareas completas) |
| < 12 | No ejecuta o tareas incompletas |

## 5. Retroalimentación

- Corrección y modelo de solución en un máximo de 5 días hábiles.
- Los casos con nota < 12 reciben guía de reforzamiento antes de la Unidad III (transición a Python), ya que el parcial es el prerrequisito conceptual para traducir VBA → Python.
