# Guía de Laboratorio 8 — Bucles, funciones y diccionarios: indicadores económicos por regiones

**Semana 10 | Unidad III | Competencias ECO-PROG.5 | Google Colab | Duración: 2 h**

## 1. Objetivo

Automatizar el cálculo de indicadores económicos para múltiples regiones del Perú usando `for`, `while`, funciones con `def` y diccionarios (`dict`), comparando con los bucles `For…Next`/`Do While` y las funciones `Function` de VBA.

**Equivalencias clave:** `For i = 1 To n` → `for i in range(n)`; `Do While cond` → `while cond:`; `Function f(x) As Double` → `def f(x): return ...`; matriz de dos columnas en Excel → diccionario.

## 2. Paso 1 — Datos regionales en listas y diccionario

```python
# PBI regional per cápita (S/, datos ilustrativos INEI)
regiones = ["Amazonas", "Cusco", "Lima", "Piura", "San Martín"]
pbi_pc   = [12900, 16200, 26400, 11100, 13500]
pobreza  = [0.392, 0.187, 0.058, 0.312, 0.286]

# Diccionario: la forma Python de una "tabla" con clave única
region_data = {
    "Amazonas":  {"pbi_pc": 12900, "pobreza": 0.392},
    "Cusco":     {"pbi_pc": 16200, "pobreza": 0.187},
    "Lima":      {"pbi_pc": 26400, "pobreza": 0.058},
    "Piura":     {"pbi_pc": 11100, "pobreza": 0.312},
    "San Martín":{"pbi_pc": 13500, "pobreza": 0.286},
}
print(region_data["Amazonas"]["pbi_pc"])
```

Discusión: en Excel esto era un BUSCARX por clave; en Python la clave del diccionario **es** la búsqueda, sin fórmula.

## 3. Paso 2 — Bucle for con funciones

```python
def clasificar_region(pbi_pc, pobreza):
    """Clasifica una región según su nivel socioeconómico."""
    if pbi_pc >= 20000 and pobreza < 0.10:
        return "Alta rentabilidad y baja pobreza"
    elif pbi_pc >= 15000:
        return "Intermedia"
    else:
        return "Prioritaria para intervención pública"

for r in regiones:
    d = region_data[r]
    print(f"{r:12s} -> {clasificar_region(d['pbi_pc'], d['pobreza'])}")
```

Notas de sintaxis para estudiantes que vienen de VBA: dos puntos al final, **indentación obligatoria** (4 espacios), `return` en lugar de asignar al nombre de la función.

## 4. Paso 3 — Bucle while (condición económica)

Meta: ¿en cuántos años Amazonas alcanza un PBI per cápita de S/ 20 000 creciendo al 3 % anual?

```python
pbi = 12900
anio = 2027
while pbi < 20000:
    pbi *= 1.03
    anio += 1
print(f"Año de alcance: {anio} (PBI proyectado: {pbi:,.0f})")
```

Advertencia docente: siempre asegurar que la condición pueda volverse falsa (riesgo de bucle infinito — en Colab, interrumpir con el botón ■).

## 5. Paso 4 — Automatización para múltiples regiones (el corazón del lab)

Tasa de crecimiento distinta por región (diccionario) y proyección 5 años:

```python
tasas = {"Amazonas": 0.035, "Cusco": 0.03, "Lima": 0.025,
         "Piura": 0.028, "San Martín": 0.032}

proyecciones = {}
for r, datos in region_data.items():
    serie = [datos["pbi_pc"]]
    for t in range(5):
        serie.append(serie[-1] * (1 + tasas[r]))
    proyecciones[r] = [round(x, 0) for x in serie]

for r, serie in proyecciones.items():
    print(r, serie)
```

Pregunta de análisis: ¿la brecha entre Lima y Amazonas se cierra o se amplía con estas tasas? (Comparar primero y último elemento.)

## 6. Paso 5 — Comprensiones de listas (sintaxis compacta "fórmula arrastrada")

```python
crec_5a = {r: (serie[-1]/serie[0] - 1) for r, serie in proyecciones.items()}
print(crec_5a)
```

Muestre que la comprensión equivale al bucle `for` anterior: la "fórmula arrastrada" de Excel tiene aquí dos formas.

## 7. Reto en parejas

1. Escriba `def van(tasa, flujos): ...` (lista de flujos, primero negativo) y valide contra el Lab 6: `van(0.10, [-200000, 50000, 65000, 70000, 80000, 95000])`.
2. Escriba `def decision(van, tir, tema): ...` que devuelva `"ACEPTAR"`, `"EVALUAR"` o `"RECHAZAR"` (misma lógica del Lab 6).
3. Revisión por pares: intercambien cuadernos y ejecuten el código del compañero (buena práctica de reproducibilidad).

## 8. Entregable (PA)

Cuaderno `Lab08_Apellido.ipynb` compartido con secciones 2–6, las funciones del reto (`van`, `decision`) probadas, y una celda de conclusiones (3 líneas) sobre convergencia regional.

## 9. Checklist del docente

- [ ] Escribe `def` con docstring y `return` (no usa `print` dentro de funciones de cálculo).
- [ ] Diferencia `for` (cantidad conocida) de `while` (condición).
- [ ] Accede a diccionarios anidados con claves.
- [ ] Compara el código Python con su equivalente VBA de la Unidad II.
