# Guía de Laboratorio 3 — Cruce de bases de producción agrícola de Amazonas y tablas dinámicas

**Semana 3 | Unidad I | Competencia ECO-PROG.2 | Excel | Duración: 2 h**

## 1. Objetivo

Cruzar dos bases de datos de producción agrícola de la región Amazonas (fuente MIDAGRI) por provincia y año, utilizando `BUSCARV`, `BUSCARX`, `INDICE+COINCIDIR` y `SUMAR.SI.CONJUNTO`; luego resumir con una Tabla Dinámica.

**Concepto clave:** estructura relacional de tablas — una tabla maestra (hechos) y tablas de referencia (dimensiones), como en una base de datos real.

## 2. Materiales

- Base 1 (maestra) `Produccion`: toneladas producidas por provincia, cultivo y año (MIDAGRI – Sistema Integrado de Estadística Agraria).
- Base 2 (referencia) `Precios`: precio promedio en chacra (S/ por kg) por cultivo y año.
- Las 7 provincias de Amazonas: Chachapoyas, Bagua, Utcubamba, Bongará, Rodríguez de Mendoza, Condorcanqui, Luya.

## 3. Paso 1 — Preparar las dos bases (buena práctica: una cabecera, sin celdas combinadas)

Hoja `Produccion`:

|   | A | B | C | D |
|---|---|---|---|---|
| 1 | **Provincia** | **Cultivo** | **Año** | **Toneladas** |
| 2 | Utcubamba | Arroz | 2023 | 18 500 |
| 3 | Bagua | Cacao | 2023 | 6 200 |
| 4 | Rodríguez de Mendoza | Café | 2023 | 9 800 |
| 5 | Chachapoyas | Papa | 2023 | 4 100 |
| ... | ... | ... | ... | ... |

Hoja `Precios`:

|   | A | B | C |
|---|---|---|---|
| 1 | **Cultivo** | **Año** | **Precio (S/ kg)** |
| 2 | Arroz | 2023 | 2.10 |
| 3 | Cacao | 2023 | 6.80 |
| 4 | Café | 2023 | 9.50 |
| 5 | Papa | 2023 | 1.85 |

Convierta cada rango en Tabla (Ctrl+T) y nómbrelas `tblProduccion` y `tblPrecios` → referencias estructuradas.

## 4. Paso 2 — BUSCARV clásico (una sola clave)

Valor bruto de la producción (toneladas × precio) para arroz 2023 en `E2` de `Produccion`:

```
=D2*1000*BUSCARV(B2;tblPrecios;3;FALSO)
```

- `B2` = valor buscado (cultivo); `tblPrecios` = tabla; `3` = tercera columna; `FALSO` = coincidencia exacta.
- Error típico: usar `VERDADERO` → resultados incorrectos silenciosos. Insistir: **siempre FALSO**.

Proteja con `SI.ERROR`:

```
=SI.ERROR(D2*1000*BUSCARV(B2;tblPrecios;3;FALSO);"Sin precio")
```

## 5. Paso 3 — BUSCARX (búsqueda con dos claves: cultivo y año)

`BUSCARV` no busca con dos condiciones. Con `BUSCARX` doble:

```
=BUSCARX(B2&"|"&C2; tblPrecios[Cultivo]&"|"&tblPrecios[Año]; tblPrecios[Precio])
```

*(Truco: concatenar claves con `|`. Requiere Excel 365/2021.)*

## 6. Paso 4 — INDICE + COINCIDIR (la dupla profesional)

```
=INDICE(tblPrecios[Precio]; COINCIDIR(B2&"|"&C2; tblPrecios[Cultivo]&"|"&tblPrecios[Año]; 0))
```

Ventaja frente a BUSCARV: no se rompe si insertan columnas en la tabla de referencia; busca hacia cualquier dirección.

## 7. Paso 5 — Agregación condicional con SUMAR.SI.CONJUNTO

Panel resumen en la hoja `Resumen` (provincia en filas, año en columnas):

En `C3`, toneladas de la provincia `A3` en el año `C$2`:

```
=SUMAR.SI.CONJUNTO(tblProduccion[Toneladas];
                   tblProduccion[Provincia]; $A3;
                   tblProduccion[Año];        C$2)
```

Aquí se usan **referencias mixtas**: `$A3` se desplaza por provincias al arrastrar hacia abajo, `C$2` se desplaza por años al arrastrar hacia la derecha. Es la lección de la semana 1 aplicada.

Totales por provincia: `=SUMA(C3:F3)`; y `SUMAR.SI.CONJUNTO` filtrando por cultivo (por ejemplo, todo el cacao de Bagua).

## 8. Paso 6 — Tabla Dinámica

1. Clic dentro de `tblProduccion` → Insertar → Tabla Dinámica → hoja `Tablero`.
2. **Filas:** Provincia; **Columnas:** Año; **Valores:** Suma de Toneladas; **Filtro:** Cultivo.
3. Analizar → Insertar **Segmentación de datos (Slicer)** por Cultivo.
4. Cambiar el cálculo a `Valores → Configuración → % del total general` para ver la participación provincial en la producción regional.

Lectura económica: ¿qué provincia lidera? ¿Cómo evolucionó Utcubamba (arroz) frente a Rodríguez de Mendoza (café)?

## 9. Reto en parejas

1. Agregue la columna `Valor bruto (S/)` con la fórmula que prefiera (BUSCARX o INDICE+COINCIDIR) y justifique la elección en una celda.
2. Cuente cuántos registros no encontraron precio: `=CONTAR.SI(rango;"Sin precio")`.
3. Construya el top 3 de provincias por valor bruto con la tabla dinámica ordenada.

## 10. Entregable (PA)

`Apellido_Lab03_Amazonas.xlsx` con hojas `Produccion`, `Precios`, `Resumen` (matriz provincia × año con referencias mixtas) y `Tablero` (tabla dinámica + segmentación + 2 conclusiones).

## 11. Checklist del docente

- [ ] Usa coincidencia exacta y maneja errores con `SI.ERROR`.
- [ ] Sabe explicar cuándo INDICE+COINCIDIR es superior a BUSCARV.
- [ ] Emplea referencias mixtas en la matriz resumen.
- [ ] La tabla dinámica se actualiza (Actualizar todo) tras agregar un registro nuevo.
