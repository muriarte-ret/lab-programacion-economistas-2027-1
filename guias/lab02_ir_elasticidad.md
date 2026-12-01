# Guía de Laboratorio 2 — Simulador del Impuesto a la Renta (tramos UIT) y evaluación de elasticidad

**Semana 2 | Unidad I | Competencia ECO-PROG.1 | Excel | Duración: 2 h**

## 1. Objetivo

Diseñar un simulador del Impuesto a la Renta de 5.ª categoría con la tabla progresiva por tramos de UIT (SUNAT) y un evaluador automático de la elasticidad precio de la demanda, usando `SI`, `Y`, `O`, `SI.CONJUNTO` y `SI.ERROR`.

**Concepto clave:** las estructuras de decisión económicas (reglas tributarias, tramos escalonados) son un árbol de decisión; en Excel se traducen en funciones lógicas anidadas.

## 2. Materiales

- Excel; tabla vigente de la UIT y tramos del IR de 5.ª categoría de SUNAT (verificar en https://orientacion.sunat.gob.pe el valor vigente al 2027).

## 3. Paso 1 — Parametrizar los tramos (nunca "hardcodear" la UIT)

En la hoja `Parámetros`:

|   | A | B | C | D |
|---|---|---|---|---|
| 1 | **Parámetro** | **Valor** | **Límite inferior (UIT)** | **Límite superior (UIT)** |
| 2 | UIT 2027 | 5 350 | | |
| 3 | Tramo 1 (exento) | 0 % | 0 | 7 |
| 4 | Tramo 2 | 8 % | 7 | 30 |
| 5 | Tramo 3 | 14 % | 30 | 60 |
| 6 | Tramo 4 | 17 % | 60 | 90 |
| 7 | Tramo 5 | 20 % | 90 | — (en adelante) |

> Regla didáctica: si mañana cambia la UIT, el simulador debe funcionar sin tocar ninguna fórmula. Solo se edita `B2`.

Nombre los rangos: `UIT` = `B2`, `TramoInf` = `C4:C7`, `TramoTasa` = `B4:B7`.

## 4. Paso 2 — Calcular la renta neta anual

En la hoja `Simulador`, para un trabajador con ingreso bruto anual en `B3`:

```
B4 (aportes ONP 13%):   =B3*13%
B5 (renta neta):        =B3-B4
B6 (renta neta en UIT): =B5/UIT
```

## 5. Paso 3 — Impuesto por el método de tramos (SI.CONJUNTO)

El impuesto progresivo se calcula tramo por tramo. En la hoja `Simulador`, columna del cálculo:

1. Base imponible en UIT: `X = B6`.
2. Impuesto de cada tramo = tasa × (base gravada en ese tramo), donde la base gravada del tramo *i* es:

```
=MAX(0; MIN(X; límite_superior_i) - límite_inferior_i)
```

Por ejemplo, para el tramo 2 (8 %), con `X` en `B6`:

```
=TramoTasa_2 * MAX(0; MIN($B$6; 30*UIT/UIT) - 7)   → simplificado en unidades de UIT:
=0.08 * MAX(0; MIN($B$6; 30) - 7)
```

3. Impuesto total = suma de los 5 tramos: `=SUMA(D10:D14)`.

> Explique en pizarra el dibujo de la "escalera de tramos": cada sol de renta cae en un solo tramo. Esto es programación estructurada antes de programar.

## 6. Paso 4 — Método con SI anidados (para comparar)

Versión clásica con `SI` anidados para clasificar al contribuyente:

```
=SI(B6<=7;"Tramo 1: exento";SI(B6<=30;"Tramo 2: 8%";SI(B6<=60;"Tramo 3: 14%";SI(B6<=90;"Tramo 4: 17%";"Tramo 5: 20%"))))
```

Y el impuesto aproximado con tarifa sobre exceso (método SUNAT abreviado), protegiendo errores:

```
=SI.ERROR(
   SI(B6<=7; 0;
   SI(B6<=30; (B6-7)*0.08;
   SI(B6<=60; 0.08*23 + (B6-30)*0.14;
   SI(B6<=90; 0.08*23 + 0.14*30 + (B6-60)*0.17;
             0.08*23 + 0.14*30 + 0.17*30 + (B6-90)*0.20)))); "Revise el ingreso")
```

`SI.ERROR` evita que la celda muestre `#¡VALOR!` si el usuario digita texto.

## 7. Paso 5 — Alertas con Y y O

| Regla económica | Fórmula |
|---|---|
| Renta alta y tramo máximo | `=Y(B6>90; "aplica 20%")` → `=SI(Y(B6>90;B5>0);"Contribuyente de tramo máximo";"No aplica")` |
| Exonerado (renta nula) o con pérdida | `=SI(O(B5<=0;B3=0);"Sin obligación tributaria";"Con obligación")` |

## 8. Paso 6 — Evaluador de elasticidad precio de la demanda

En la misma hoja, bloquee: `P1=10; Q1=120; P2=12; Q2=96`.

```
Elasticidad:  =((Q2-Q1)/((Q2+Q1)/2)) / ((P2-P1)/((P2+P1)/2))
```

Clasificación automática (valor de E en `D8`):

```
=SI.ERROR(SI(ABS(D8)>1;"Demanda ELÁSTICA";
          SI(ABS(D8)<1;"Demanda INELÁSTICA";"Elasticidad UNITARIA"));"Datos inválidos")
```

Pregunta de análisis: si la demanda es inelástica (bienes de primera necesidad como el arroz), ¿subir el precio aumenta el ingreso total? ¿Y si es elástica (bienes suntuarios)?

## 9. Reto en parejas

1. Agregue el impuesto de 4.ª categoría (10 % sobre ingresos por honorarios) y una alerta con `O` si el contribuyente tiene ambos tipos de renta.
2. Cree una mini tabla de simulación: impuesto para ingresos de 30 000 a 120 000 en pasos de 10 000 (referencias mixtas `$B$6` vs relativas).
3. ¿Qué pasa si la UIT sube 10 %? Cambie solo `B2` y observe.

## 10. Entregable (PA)

`Apellido_Lab02_IR.xlsx`: simulador funcional con parámetros editables, método por tramos, clasificador con `SI.CONJUNTO`/`SI` anidados, `SI.ERROR` presente, y bloque de elasticidad con conclusión escrita.

## 11. Checklist del docente

- [ ] La UIT está parametrizada (no escrita dentro de las fórmulas).
- [ ] Distingue `Y` (todas) vs `O` (al menos una).
- [ ] El impuesto por tramos coincide con el método abreviado en casos de prueba.
- [ ] Interpreta correctamente el signo y la magnitud de la elasticidad.
