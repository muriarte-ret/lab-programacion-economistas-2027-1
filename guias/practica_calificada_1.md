# Práctica Calificada 1 (PC1) — Funciones financieras, cronogramas de amortización y evaluación de proyectos

**Semana 4 | Unidad I | EE 40 % | Excel | Duración: 2 h (laboratorio, individual)**

## 1. Objetivo

Evaluar la aptitud del estudiante para construir cronogramas de amortización (método francés y alemán) y evaluar un proyecto de inversión con `VA`, `VF`, `PAGO`, `VNA`, `TIR`, más análisis de sensibilidad con Buscar Objetivo y Tablas de Datos.

## 2. Estructura de la evaluación (100 puntos)

| Parte | Contenido | Puntos | Tiempo sugerido |
|---|---|---|---|
| A | Cronograma método francés | 35 | 35 min |
| B | Cronograma método alemán | 20 | 20 min |
| C | VAN, TIR y decisión del proyecto | 25 | 30 min |
| D | Sensibilidad: Buscar Objetivo y Tabla de Datos | 20 | 20 min |

## 3. Parte A — Crédito hipotecario método francés (cuota fija)

Datos dados por el docente en la hoja `Parámetros` (valores de ejemplo):

- `Monto` = 150 000 (S/), `TEA` = 12 %, `Años` = 10, `Seguro` = 0.05 % mensual del saldo.

Pasos en la hoja `Frances`:

1. Cuota mensual: `=PAGO(TEA/12; Años*12; -Monto)` → S/ 2 150.4 aprox.
   *Convención de signos:* el monto recibido es positivo y la cuota sale negativa (o viceversa; ser consistente).
2. Encabezados del cronograma: `Periodo | Cuota | Interés | Amortización | Saldo`.
3. Fila 2 del cronograma (`B2:F2`):
   - Periodo 0: saldo = `=Monto`, sin cuota.
   - Fila del periodo 1 (periodo en `A3`):
     - Interés: `=F2*TEA/12`
     - Amortización: `=C3-D3` (cuota − interés)
     - Saldo: `=F2-E3`
4. Arrastre hasta el periodo 120. Verificación: el saldo final debe ser ≈ 0. Si no lo es, hay error de arrastre o de signo.
5. Total de intereses pagados: `=SUMA(D3:D122)` — presione al estudiante: ¿cuánto del total pagado fue interés?

## 4. Parte B — Método alemán (amortización constante)

- Amortización fija: `=Monto/(Años*12)`.
- Interés del periodo: `=saldo_anterior*TEA/12` (decrece cada mes).
- Cuota: `=amortización + interés` (decreciente).

Pregunta de la prueba: ¿qué método paga menos intereses totales y por qué? (Respuesta esperada: el alemán, porque amortiza más rápido al inicio.)

## 5. Parte C — Evaluación de un proyecto de inversión

Flujos dados: inversión inicial `−200 000`; flujos netos 5 años: `50 000; 65 000; 70 000; 80 000; 95 000`; `TEMA` = 10 %.

```
VNA (sin incluir t0):  =VNA(10%; 50000; 65000; 70000; 80000; 95000)
VAN  = VNA + inversión inicial = VNA(10%;...) - 200000
TIR  = =TIR({-200000;50000;65000;70000;80000;95000})   (colocar flujos en una columna y referenciar el rango completo)
```

Regla de decisión escrita con `SI`:

```
=SI(Y(VAN>0; TIR>TEMA);"ACEPTAR el proyecto";"RECHAZAR el proyecto")
```

Punto extra: `VA` y `VF` para responder "¿cuánto tendré si deposito S/ 10 000 al 8 % anual durante 6 años?" → `=VF(8%;6;0;-10000)`.

## 6. Parte D — Sensibilidad

1. **Buscar Objetivo** (Datos → Análisis de hipótesis): ¿qué TEMA hace que el VAN sea 0? (Objetivo: celda VAN; valor a alcanzar: 0; cambiando: celda TEMA). Compare el resultado con la TIR — deben coincidir. Conceptual: la TIR es la tasa que anula el VAN.
2. **Tabla de Datos** (una variable): VAN para TEMA de 8 % a 14 % en pasos de 1 %:
   - Columna de tasas; en la celda superior adyacente `=celda_VAN`.
   - Seleccione ambas → Análisis de hipótesis → Tabla de datos → "Entrada de fila": celda TEMA.
3. **Tabla de Datos (dos variables)**: VAN según TEMA (columna) × nivel de inversión (fila).

## 7. Rúbrica breve

| Criterio | Logro (nota 16–20) | En proceso (12–15) | Insuficiente (<12) |
|---|---|---|---|
| Fórmulas financieras | Usa la función correcta con signos consistentes | Función correcta, signos inconsistentes | Fórmula incorrecta |
| Cronogramas | Saldo final ≈ 0 y verifica | Un error menor de arrastre | Estructura errada |
| Decisión VAN/TIR | Aplica la regla doble y justifica | Aplica solo un criterio | No decide |
| Sensibilidad | Buscar Objetivo + ambas tablas | Solo una técnica | No la realiza |

## 8. Después de la PC1

- Retroalimentación en clase (máx. 5 días hábiles, según Reglamento de Evaluación UNTRM Res. 274-2022).
- Archivo base corregido se comparte como modelo de solución.
