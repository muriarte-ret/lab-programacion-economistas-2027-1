# Lenguaje de Programación para Economistas I — Guías de Laboratorio 2027-I

**UNTRM — Filial Utcubamba | E.P. Economía | III Ciclo | 4 créditos | 5 h/semana (3 teoría + 2 laboratorio)**
**Docente:** Dra. María del Pilar Retuerto Uriarte

Ruta pedagógica: **Excel → Macros/VBA → Python (Pandas, Matplotlib, Seaborn)**.

## Índice de guías por sesión

| Semana | Sesión | Archivo | Evaluación |
|--------|--------|---------|------------|
| 1 | Lab 1 — Plantilla PBI método del gasto (referencias, rangos con nombre) | `guias/lab01_pbi_metodo_gasto.md` | PA |
| 2 | Lab 2 — Simulador Impuesto a la Renta y elasticidad (SI, Y, O, SI.ERROR) | `guias/lab02_ir_elasticidad.md` | PA |
| 3 | Lab 3 — Cruce de bases de producción agrícola de Amazonas (BUSCARX, SUMAR.SI.CONJUNTO, Tablas Dinámicas) | `guias/lab03_cruce_bases_busqueda.md` | PA |
| 4 | PC1 — Funciones financieras, amortización francés/alemán, VAN-TIR, Buscar Objetivo | `guias/practica_calificada_1.md` | EE (PC1) |
| 5 | Lab 4 — Grabadora de Macros y limpieza de reportes BCRP (.xlsm) | `guias/lab04_macros_grabadora.md` | PA |
| 6 | Lab 5 — VBA: variables, Range/Cells, If…Then…Else, botón de alertas de déficit | `guias/lab05_vba_condicionales.md` | PA |
| 7 | Lab 6 — VBA: For…Next, Do While y función propia =VAN_ECONOMICO() | `guias/lab06_vba_bucles_funciones.md` | PA |
| 8 | Examen Parcial práctico (caso Excel + VBA) | `guias/examen_parcial.md` | EE (EP) |
| 9 | Lab 7 — Excel → Python en Colab: variables, listas, if/elif/else | `guias/lab07_python_transicion.md` | PA |
| 10 | Lab 8 — for/while, def y diccionarios: indicadores por regiones | `guias/lab08_python_bucles_funciones.md` | PA |
| 11 | Lab 9 — Pandas: Series, DataFrames, importar BCRP (.xlsx/.csv) | `guias/lab09_pandas_introduccion.md` | PA |
| 12 | PC2 — groupby, describe, nulos, ENAHO simplificada, exportar a Excel | `guias/practica_calificada_2.md` | EE (PC2) |
| 13 | Lab 10 — Matplotlib: series de tiempo, barras y dispersión de series BCRP | `guias/lab10_matplotlib.md` | PA |
| 14 | Lab 11 — Seaborn: histograma, boxplot y mapa de calor de correlación | `guias/lab11_seaborn.md` | PA |
| 15 | Taller de asesoría del Proyecto Integrador | `guias/proyecto_integrador.md` | PA (avance) |
| 16 | Sustentación final | `guias/proyecto_integrador.md` (rúbrica) | EE/PA |

## Competencias (atributos ECO-PROG)

- **Unidad I:** ECO-PROG.1 y ECO-PROG.2 (modelamiento condicional y cruce de bases en Excel).
- **Unidad II:** ECO-PROG.3 y ECO-PROG.4 (automatización con Macros/VBA).
- **Unidad III:** ECO-PROG.5 y ECO-PROG.6 (migración a Python y Pandas con datos BCRP/INEI).
- **Unidad IV:** ECO-PROG.7 y ECO-PROG.8 (visualización y flujo reproducible Excel–Python).

## Materiales listos para usar (carpetas)

- **`excel/`** — libros con datos y fórmulas vivas para los Labs 1–6 y la PC1 (el estudiante los completa y modifica):
  - `lab01_PBI_metodo_gasto.xlsx` (Datos + Análisis, rangos con nombre `Poblacion`, `Anios`, `PBI`)
  - `lab02_IR_elasticidad.xlsx` (Parametros + Simulador + Elasticidad)
  - `lab03_Amazonas_produccion.xlsx` (Precios, Produccion, Resumen con SUMIFS, Tablero)
  - `PC1_financiero.xlsx` (cronogramas Francés y Alemán de 120 periodos + evaluación VAN/TIR)
  - `lab04_BCRP_reporte_crudo.xlsx` (reporte "sucio" para limpiar con macro)
  - `lab05_presupuesto_base.xlsx` (data presupuestal MEF simplificada)
  - `lab06_VBA_base.xlsx` (SeriesBCRP + Proyecto con verificación contra VNA/TIR nativas)
  > Las fórmulas están guardadas con nombres internos en inglés; Excel las muestra localizadas (SI, BUSCARV, SUMAR.SI.CONJUNTO, PAGO, VNA, TIR).

- **`vba/`** — módulos con extensión `.bas` listos para importar en el editor de VBA (Alt+F11 → Archivo → Importar archivo) o copiar/pegar en un módulo:
  - `lab04_macros.bas` (macro grabada + refactorizada + FormatearTitulo)
  - `lab05_vba_condicionales.bas` (CalcularAvance con alertas y MsgBox)
  - `lab06_vba_funciones.bas` (VAN_ECONOMICO, DECISION_PROYECTO, TIR_APROX, CRECIMIENTO_PROMEDIO)
  > Un `.xlsx` no puede contener macros: el libro debe guardarse como `.xlsm` y el código se pega desde estos `.bas`.

- **`python/`** — scripts `.py` para VS Code (o copiar/pegar en Google Colab):
  - `lab07_transicion.py`, `lab08_bucles_funciones.py` (sin librerías externas)
  - `generar_enaho_simplificada.py` → crea `enaho_simplificada.csv` (base de práctica para PC2 y Lab 11)
  - `lab09_pandas_bcrp.py`, `pc2_enaho_groupby.py`, `lab10_matplotlib.py`, `lab11_seaborn.py`
  - Instalación única: `pip install -r requirements.txt`
  - Los scripts de datos reales leen `serie_bcrp.xlsx`/`enaho_simplificada.csv` si existen; si no, usan datos de ejemplo y avisan.

## Estructura estándar de cada guía

1. Objetivo y competencia (ECO-PROG).
2. Materiales y datos previos.
3. Desarrollo paso a paso (demostración guiada / live coding).
4. Reto en parejas (trabajo colaborativo).
5. Entregable del Producto Acreditable (PA).
6. Criterios de verificación (checklist del docente).

## Notas operativas para el laboratorio de Utcubamba

- Guardar los ejercicios de Excel en formato **.xlsx** (y **.xlsm** desde la semana 5).
- Desde la semana 9 usar **Google Colab con cuenta institucional @untrm.edu.pe**.
- Descargar en clase los datos oficiales del día: BCRPData (https://estadisticas.bcrp.gob.pe/), INEI-ENAHO (https://proyectos.inei.gob.pe/microdatos/) y MIDAGRI.
- Los datos de ejemplo incluidos en las guías son ilustrativos; el estudiante debe reemplazarlos por los datos oficiales vigentes descargados en clase.
