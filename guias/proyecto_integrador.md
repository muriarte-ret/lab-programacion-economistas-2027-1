# Proyecto Integrador Final — Semanas 15 (taller) y 16 (sustentación)

**Unidad IV | Competencia ECO-PROG.8 | Equipos de 3–4 estudiantes**

## 1. Consigna

Cada equipo entrega el **análisis económico completo** de un tema regional/nacional con flujo reproducible Excel + Python:

1. **Libro Excel automatizado (.xlsm):** base de datos limpia, plantilla con lógica condicional, funciones de búsqueda, y una macro con botón de actualización/limpieza.
2. **Cuaderno Python (.ipynb) en Colab:** importación de datos oficiales (BCRPData, INEI-ENAHO o MIDAGRI), limpieza con Pandas, indicadores con groupby, 4+ gráficos (Matplotlib/Seaborn) y exportación a Excel.
3. **Informe breve (4–6 páginas)**: problema económico, datos y fuentes, metodología, hallazgos con gráficos citados, limitaciones.

## 2. Temas sugeridos (contexto Utcubamba / Amazonas)

- Evolución de la producción agrícola de Utcubamba (arroz, café, cacao) y sus precios en chacra (MIDAGRI).
- Ejecución presupuestal de los gobiernos locales de la provincia (MEF – Consulta Amigable).
- Ingresos y empleo urbano–rural en Amazonas (ENAHO).
- Inflación, tipo de cambio y su efecto en el costo de vida regional (BCRP).
- Evaluación VAN/TIR de un proyecto de inversión productiva local.

## 3. Requisitos técnicos mínimos

| Componente | Mínimo exigible |
|---|---|
| Excel | 1 macro con `Sub` + botón; 1 UDF (`Function`); BUSCARX o INDICE+COINCIDIR; lógica con SI/Y/O |
| Python | `read_excel`/`read_csv` de fuente oficial; ≥ 2 filtros; ≥ 1 groupby; ≥ 1 función `def` propia |
| Visualización | ≥ 4 gráficos con título, ejes con unidades y fuente; 1 heatmap de correlación |
| Reproducibilidad | Cuaderno ejecutable de arriba a abajo sin errores; datos originales adjuntos |

## 4. Semana 15 — Taller de asesoría (2 h)

1. (20 min) Exposición docente: buenas prácticas de documentación de código (nombres claros, comentarios, celdas Markdown, semillas/fechas de descarga) y introducción conceptual a NumPy (vectores como columnas; por qué Pandas se apoya en NumPy) y al modelo econométrico básico de la Unidad IV del curso siguiente: `y = β0 + β1·x + ε` (mostrar `sns.regplot` como anticipo).
2. (60 min) Tutoría por equipos: revisión del avance con la rúbrica; el docente verifica que el cuaderno corre completo (Reiniciar y ejecutar todo).
3. (20 min) Compromisos de cierre por equipo (checklist firmado).

## 5. Semana 16 — Sustentación (2 h)

- 10 minutos por equipo: demostración técnica en vivo (ejecutar macro en Excel + correr el cuaderno) + exposición de hallazgos.
- Preguntas del jurado (docente): justificar una fórmula, un filtro, un gráfico y la decisión económica.

## 6. Rúbrica de evaluación final (20 puntos)

| Criterio | Puntos |
|---|---|
| Datos oficiales correctamente citados y cargados | 3 |
| Excel automatizado funcional (macro + UDF + búsquedas) | 4 |
| Cuaderno Python reproducible (corre sin errores) | 4 |
| Calidad del análisis económico (indicadores y lectura) | 4 |
| Gráficos de calidad académica | 3 |
| Sustentación oral y dominio técnico | 2 |

**Nota mínima aprobatoria: 12 (vigesimal).** La sustentación es individual en la calificación: un miembro que no sabrá defender una parte la tendrá penalizada.

## 7. Puente hacia Lenguaje de Programación para Economistas II

Lo entregado aquí es el insumo del siguiente curso: el cuaderno con datos limpios es el punto de partida para modelación econométrica (NumPy, statsmodels), y el hábito de documentar y reproducir flujos es la competencia técnica central del IV ciclo.
