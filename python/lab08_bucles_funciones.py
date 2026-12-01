# -*- coding: utf-8 -*-
"""
LAB 8 - Bucles, funciones y diccionarios: indicadores por regiones (Semana 10)
Unidad III | Competencia ECO-PROG.5

Ejecutar en VS Code:  python lab08_bucles_funciones.py
Equivalencias VBA -> Python:
  For i = 1 To n   ->  for i in range(n)
  Do While cond    ->  while cond:
  Function f(x)    ->  def f(x): return ...
  BUSCARX por clave->  diccionario (dict)
"""

# ============ 1. DATOS REGIONALES (listas y diccionario) =========
# PBI per cápita (S/) y pobreza (%), datos ilustrativos INEI
region_data = {
    "Amazonas":   {"pbi_pc": 12900, "pobreza": 0.392},
    "Cusco":      {"pbi_pc": 16200, "pobreza": 0.187},
    "Lima":       {"pbi_pc": 26400, "pobreza": 0.058},
    "Piura":      {"pbi_pc": 11100, "pobreza": 0.312},
    "San Martín": {"pbi_pc": 13500, "pobreza": 0.286},
}

print("Amazonas - PBI per cápita:", region_data["Amazonas"]["pbi_pc"])

# ============ 2. FUNCIONES (def) + BUCLE for =====================
def clasificar_region(pbi_pc, pobreza):
    """Clasifica una región según su nivel socioeconómico."""
    if pbi_pc >= 20000 and pobreza < 0.10:
        return "Alta rentabilidad y baja pobreza"
    elif pbi_pc >= 15000:
        return "Intermedia"
    else:
        return "Prioritaria para intervención pública"

print("\n--- Clasificación de regiones ---")
for r in region_data:
    d = region_data[r]
    print(f"{r:12s} -> {clasificar_region(d['pbi_pc'], d['pobreza'])}")

# ============ 3. BUCLE while (condición económica) ===============
# ¿En qué año Amazonas alcanza S/ 20 000 per cápita creciendo 3 % anual?
pbi = 12900
anio = 2027
while pbi < 20000:
    pbi *= 1.03
    anio += 1
print(f"\nwhile -> Año de alcance: {anio} (PBI proyectado: S/ {pbi:,.0f})")

# ============ 4. AUTOMATIZACIÓN PARA MÚLTIPLES REGIONES ==========
# Tasa de crecimiento distinta por región y proyección a 5 años
tasas = {
    "Amazonas": 0.035, "Cusco": 0.030, "Lima": 0.025,
    "Piura": 0.028, "San Martín": 0.032,
}

proyecciones = {}
for r, datos in region_data.items():
    serie = [datos["pbi_pc"]]
    for t in range(5):
        serie.append(serie[-1] * (1 + tasas[r]))
    proyecciones[r] = [round(x, 0) for x in serie]

print("\n--- Proyección PBI per cápita 2027-2032 ---")
for r, serie in proyecciones.items():
    print(f"{r:12s} {serie}")

# Pregunta de análisis: ¿la brecha con Lima se cierra o se amplía?
brecha_inicial = proyecciones["Lima"][0] - proyecciones["Amazonas"][0]
brecha_final = proyecciones["Lima"][-1] - proyecciones["Amazonas"][-1]
print(f"Brecha Lima-Amazonas: inicial S/ {brecha_inicial:,.0f} "
      f"-> final S/ {brecha_final:,.0f} "
      f"({'se AMPLÍA' if brecha_final > brecha_inicial else 'se CIERRA'})")

# ============ 5. COMPRENSIONES (la "fórmula arrastrada" Python) ==
crec_5a = {r: (serie[-1] / serie[0] - 1) for r, serie in proyecciones.items()}
print("\n--- Crecimiento total a 5 años ---")
for r, c in crec_5a.items():
    print(f"{r:12s} {c:.1%}")

# ============ 6. RETO EN PAREJAS =================================
def van(tasa, flujos):
    """Valor Actual Neto. flujos[0] es el año 0 (sin descontar)."""
    return sum(f / (1 + tasa) ** t for t, f in enumerate(flujos))

def decision(van_val, tir, tema):
    """Misma lógica del Lab 6 (VBA)."""
    if van_val > 0 and tir > tema:
        return "ACEPTAR"
    elif van_val > 0 or tir > tema:
        return "EVALUAR: criterios discordantes"
    return "RECHAZAR"

flujos_proyecto = [-200000, 50000, 65000, 70000, 80000, 95000]
tema = 0.10
van_val = van(tema, flujos_proyecto)

# TIR por búsqueda iterativa (equivalente a TIR_APROX de VBA)
tasa_aprox = 0.0
paso = 0.01
for _ in range(10000):
    if van(tasa_aprox, flujos_proyecto) >= 0:
        tasa_aprox += paso
    else:
        tasa_aprox -= paso
    paso /= 2

print("\n--- Reto: proyecto de inversión ---")
print(f"VAN  : S/ {van_val:,.2f}")
print(f"TIR  : {tasa_aprox:.2%}")
print(f"Decisión: {decision(van_val, tasa_aprox, tema)}")
print("Verificar contra el Lab 6 (VBA) y contra el archivo PC1_financiero.xlsx")
