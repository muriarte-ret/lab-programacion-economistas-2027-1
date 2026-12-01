# -*- coding: utf-8 -*-
"""
LAB 7 - Transición de Excel a Python (Semana 9)
Unidad III | Competencia ECO-PROG.5

Cómo usar en VS Code:
  1) pip install -r requirements.txt  (este lab no requiere librerías externas)
  2) Ejecutar: python lab07_transicion.py
Cada bloque equivale a un ejercicio de las Unidades I (Excel).
"""

# ---------------------------------------------------------------
# EQUIVALENCIA Excel -> Python
#   celda con valor  -> variable
#   rango B2:B6      -> lista (list)
#   fórmula arrastrada -> bucle for
#   SI(cond;a;b)     -> if/elif/else
#   macro Sub        -> script
# ---------------------------------------------------------------

# ================= 1. VARIABLES (celda -> variable) =============
# PBI del Perú en millones de soles (dato ilustrativo; reemplazar por BCRPData)
pbi_nominal = 2_050_000
poblacion = 34_000_000

pbi_percapita = pbi_nominal * 1_000_000 / poblacion
print("PBI per cápita: S/", round(pbi_percapita, 2))
print("Tipo de dato de pbi_nominal:", type(pbi_nominal))
print("Tipo de dato de pbi_percapita:", type(pbi_percapita))

# ================= 2. LISTAS (rango -> lista) ===================
anios = [2020, 2021, 2022, 2023, 2024]
pbi = [1_700_000, 1_920_000, 1_960_000, 1_980_000, 2_050_000]

print("\nPrimer año:", anios[0])        # ¡la indexación empieza en 0!
print("Último PBI:", pbi[-1])

# Variación porcentual entre dos años consecutivos (fórmula del Lab 1)
crec_2021 = (pbi[1] - pbi[0]) / pbi[0]
print(f"Crecimiento 2021: {crec_2021:.1%}")

# ================= 3. INTERÉS COMPUESTO (Lab 1 y PC1) ===========
# Excel:  =VF(TEA; años; 0; -monto)
monto = 10_000      # S/
tea = 0.08          # 8 % anual
anios_captacion = 6

saldo = monto * (1 + tea) ** anios_captacion
print(f"\nSaldo final (VF): S/ {saldo:,.2f}")

# Trayectoria año a año = el cronograma del PC1
trayectoria = []
saldo = monto
for anio in range(anios_captacion):
    saldo = saldo * (1 + tea)
    trayectoria.append(round(saldo, 2))
print("Trayectoria:", trayectoria)

# ================= 4. CONDICIONALES (Lab 2) =====================
# Impuesto a la Renta: renta neta medida en UIT
renta_neta_uit = 45

if renta_neta_uit <= 7:
    tramo = "Tramo 1: exento"
elif renta_neta_uit <= 30:
    tramo = "Tramo 2: 8%"
elif renta_neta_uit <= 60:
    tramo = "Tramo 3: 14%"
elif renta_neta_uit <= 90:
    tramo = "Tramo 4: 17%"
else:
    tramo = "Tramo 5: 20%"
print("\nClasificación tributaria:", tramo)

# Elasticidad precio de la demanda (Y / O  ->  and / or)
elasticidad = -0.8
if abs(elasticidad) > 1:
    tipo_demanda = "Demanda elástica"
elif abs(elasticidad) < 1:
    tipo_demanda = "Demanda inelástica"
else:
    tipo_demanda = "Elasticidad unitaria"
print("Clasificación de la demanda:", tipo_demanda)

# SI.ERROR -> manejo de excepciones (introducción)
try:
    ratio = pbi_nominal / 0
except ZeroDivisionError:
    print("SI.ERROR equivalente: datos inválidos, división entre cero")

# ================= 5. RETO EN PAREJAS ===========================
# 5.1 CAGR de la lista pbi (verificar contra el Lab 6 de VBA)
cagr = (pbi[-1] / pbi[0]) ** (1 / 4) - 1
print(f"\nReto 1 - CAGR 2020-2024: {cagr:.2%}")

# 5.2 PBI per cápita de 3 países con listas paralelas
paises = ["Perú", "Bolivia", "Chile"]
pbi_l = [268_000, 46_000, 335_000]          # millones US$ (ilustrativo)
pobl_l = [34, 12.2, 19.7]                    # millones de habitantes
for i in range(len(paises)):
    print(f"Reto 3 - {paises[i]}: US$ {pbi_l[i] / pobl_l[i]:,.0f} per cápita")

# RETO 2 (esbozo): función clasificar_tramo — se formaliza en el Lab 8
def clasificar_tramo(uit):
    if uit <= 7:
        return "Tramo 1: exento"
    elif uit <= 30:
        return "Tramo 2: 8%"
    elif uit <= 60:
        return "Tramo 3: 14%"
    elif uit <= 90:
        return "Tramo 4: 17%"
    return "Tramo 5: 20%"

print("Reto 2 - prueba:", clasificar_tramo(45))
