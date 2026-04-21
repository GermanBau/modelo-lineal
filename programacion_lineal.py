"""
==============================================================
  UNIVERSIDAD DE CUNDINAMARCA - INVESTIGACIÓN DE OPERACIONES I
  Taller 1 (Ejercicios 3 y 4: Primal y Dual)
  Taller 2 (Ejercicios 2 y 3)
==============================================================
Librería usada: PuLP — permite plantear y resolver PL en Python
de forma legible, definiendo variables, función objetivo y
restricciones como expresiones matemáticas naturales.
"""

import pulp

# Función auxiliar para imprimir separadores visuales
def seccion(titulo):
    print("\n" + "=" * 65)
    print(f"  {titulo}")
    print("=" * 65)

def subseccion(titulo):
    print(f"\n--- {titulo} ---")


# ╔══════════════════════════════════════════════════════════════╗
# ║  TALLER 2 – EJERCICIO 2                                      ║
# ║  RENAULT: Minimizar costo de producción de 1000 Logans       ║
# ╚══════════════════════════════════════════════════════════════╝
seccion("TALLER 2 – EJ. 2: RENAULT — Minimizar Costo de Producción")

"""
MODELO MATEMÁTICO
-----------------
Variables de decisión:
  x1, x2, x3, x4 = autos producidos en la planta 1, 2, 3 y 4

Función objetivo (minimizar costo total en miles de USD):
  Min Z = 15x1 + 10x2 + 9x3 + 7x4

Restricciones:
  [Total autos]        x1 + x2 + x3 + x4 = 1000
  [Sindicato Planta3]  x3 >= 400
  [Mano de obra]       2x1 + 3x2 + 4x3 + 5x4 <= 3300
  [Materia prima]      3x1 + 4x2 + 5x3 + 6x4 <= 4000
  [No negatividad]     x1, x2, x3, x4 >= 0
"""

# Crear el problema de minimización
renault = pulp.LpProblem("RENAULT_Costo_Minimo", pulp.LpMinimize)

# Variables de decisión (lowBound=0 impone la no negatividad)
x1 = pulp.LpVariable("Planta_1", lowBound=0)
x2 = pulp.LpVariable("Planta_2", lowBound=0)
x3 = pulp.LpVariable("Planta_3", lowBound=0)
x4 = pulp.LpVariable("Planta_4", lowBound=0)

# Función objetivo
renault += 15*x1 + 10*x2 + 9*x3 + 7*x4, "Costo_Total_Miles_USD"

# Restricciones
renault += x1 + x2 + x3 + x4 == 1000,          "Total_1000_autos"
renault += x3 >= 400,                            "Sindicato_min_planta3"
renault += 2*x1 + 3*x2 + 4*x3 + 5*x4 <= 3300,  "Horas_Mano_Obra"
renault += 3*x1 + 4*x2 + 5*x3 + 6*x4 <= 4000,  "Unidades_Materia_Prima"

# Resolver (msg=0 silencia el log interno del solver)
renault.solve(pulp.PULP_CBC_CMD(msg=0))

# Mostrar resultados
subseccion("Solución Óptima")
print(f"  Estado del solver : {pulp.LpStatus[renault.status]}")
print(f"  Autos en Planta 1 : {x1.value():>8.1f} unidades")
print(f"  Autos en Planta 2 : {x2.value():>8.1f} unidades")
print(f"  Autos en Planta 3 : {x3.value():>8.1f} unidades")
print(f"  Autos en Planta 4 : {x4.value():>8.1f} unidades")
print(f"  ─────────────────────────────────────────")
total_autos = x1.value() + x2.value() + x3.value() + x4.value()
print(f"  Total producido   : {total_autos:>8.1f} autos")
costo_optimo = pulp.value(renault.objective)
print(f"  Costo mínimo      : ${costo_optimo:>7.1f} miles de USD")
print(f"                    = ${costo_optimo*1000:,.0f} dólares")

subseccion("Verificación de restricciones")
mo  = 2*x1.value() + 3*x2.value() + 4*x3.value() + 5*x4.value()
mp  = 3*x1.value() + 4*x2.value() + 5*x3.value() + 6*x4.value()
print(f"  Mano de obra usada   : {mo:.0f} / 3300 horas")
print(f"  Materia prima usada  : {mp:.0f} / 4000 unidades")
print(f"  Planta 3 (mínimo 400): {x3.value():.0f} autos ✓")


# ╔══════════════════════════════════════════════════════════════╗
# ║  TALLER 2 – EJERCICIO 3                                      ║
# ║  BIBLIOTECA: Minimizar número total de bibliotecarios        ║
# ╚══════════════════════════════════════════════════════════════╝
seccion("TALLER 2 – EJ. 3: BIBLIOTECA — Minimizar Bibliotecarios")

"""
MODELO MATEMÁTICO
-----------------
Turnos de 8 horas, inicio cada 4 horas. Cada turno cubre DOS
periodos consecutivos (los de su inicio y el siguiente).

Variables de decisión:
  x1 = inician a las 12AM  (cubre 12AM-4AM y 4AM-8AM)
  x2 = inician a las  4AM  (cubre  4AM-8AM y 8AM-12PM)
  x3 = inician a las  8AM  (cubre  8AM-12PM y 12PM-4PM)
  x4 = inician a las 12PM  (cubre 12PM-4PM y  4PM-8PM)
  x5 = inician a las  4PM  (cubre  4PM-8PM y  8PM-12AM)
  x6 = inician a las  8PM  (cubre  8PM-12AM y 12AM-4AM)

Función objetivo (minimizar total de bibliotecarios):
  Min Z = x1 + x2 + x3 + x4 + x5 + x6

Requerimientos por periodo:
  12AM–4AM  (Periodo 1): x1 + x6 >= 3
   4AM–8AM  (Periodo 2): x1 + x2 >= 2
   8AM–12PM (Periodo 3): x2 + x3 >= 10
  12PM–4PM  (Periodo 4): x3 + x4 >= 14
   4PM–8PM  (Periodo 5): x4 + x5 >= 8
   8PM–12AM (Periodo 6): x5 + x6 >= 10
  No negatividad: xi >= 0 enteros
"""

biblioteca = pulp.LpProblem("Biblioteca_Min_Bibliotecarios", pulp.LpMinimize)

# Variables enteras (no se pueden contratar fracciones de persona)
y = [pulp.LpVariable(f"x{i+1}_turno_{['12AM','4AM','8AM','12PM','4PM','8PM'][i]}",
                     lowBound=0, cat="Integer") for i in range(6)]
y1, y2, y3, y4, y5, y6 = y

# Función objetivo
biblioteca += y1+y2+y3+y4+y5+y6, "Total_Bibliotecarios"

# Restricciones por periodo
biblioteca += y1 + y6 >= 3,   "P1_12AM-4AM"
biblioteca += y1 + y2 >= 2,   "P2_4AM-8AM"
biblioteca += y2 + y3 >= 10,  "P3_8AM-12PM"
biblioteca += y3 + y4 >= 14,  "P4_12PM-4PM"
biblioteca += y4 + y5 >= 8,   "P5_4PM-8PM"
biblioteca += y5 + y6 >= 10,  "P6_8PM-12AM"

biblioteca.solve(pulp.PULP_CBC_CMD(msg=0))

vals = [int(v.value()) for v in y]
turnos = ["12AM", "4AM", "8AM", "12PM", "4PM", "8PM"]

subseccion("Solución Óptima (solver)")
print(f"  Estado : {pulp.LpStatus[biblioteca.status]}")
for i, (t, v) in enumerate(zip(turnos, vals)):
    print(f"  x{i+1} (turno {t:>5s}) = {v} bibliotecarios")
print(f"  ─────────────────────────────────────")
print(f"  Total mínimo = {sum(vals)} bibliotecarios")

# ── Demostración de la solución propuesta por el enunciado ──
subseccion("Demostración: solución propuesta x1=2,x2=0,x3=14,x4=0,x5=8,x6=2")
prop = [2, 0, 14, 0, 8, 2]
periodos = [
    ("12AM–4AM",  prop[0]+prop[5], 3),
    ("4AM–8AM",   prop[0]+prop[1], 2),
    ("8AM–12PM",  prop[1]+prop[2], 10),
    ("12PM–4PM",  prop[2]+prop[3], 14),
    ("4PM–8PM",   prop[3]+prop[4], 8),
    ("8PM–12AM",  prop[4]+prop[5], 10),
]
print(f"  {'Periodo':<12} {'Cubiertos':>9} {'Requerido':>10}  OK?")
print(f"  {'-'*40}")
for nombre, cubiertos, req in periodos:
    ok = "✓" if cubiertos >= req else "✗"
    print(f"  {nombre:<12} {cubiertos:>9}   {req:>9}   {ok}")
print(f"\n  Total propuesto = {sum(prop)} bibliotecarios")
costo_solver = pulp.value(biblioteca.objective)
es_optimo = sum(prop) == int(costo_solver)
print(f"  Total óptimo    = {int(costo_solver)} bibliotecarios")
print(f"  ¿Es solución óptima? {'✓ SÍ' if es_optimo else '✗ NO'}")


# ╔══════════════════════════════════════════════════════════════╗
# ║  TALLER 1 – EJERCICIO 3 (PRIMAL)                            ║
# ║  FARMATODO: Minimizar cajeros (operación 24 horas)          ║
# ╚══════════════════════════════════════════════════════════════╝
seccion("TALLER 1 – EJ. 3 (PRIMAL): FARMATODO — Minimizar Cajeros")

"""
MODELO MATEMÁTICO — PRIMAL
--------------------------
Periodos de 4 horas. Cada cajero trabaja 8 horas = 2 periodos.

Variables de decisión:
  x1 = cajeros que inician en Periodo 1 (3-7h)
  x2 = cajeros que inician en Periodo 2 (7-11h)
  x3 = cajeros que inician en Periodo 3 (11-15h)
  x4 = cajeros que inician en Periodo 4 (15-19h)
  x5 = cajeros que inician en Periodo 5 (19-23h)
  x6 = cajeros que inician en Periodo 6 (23-3h)

Cobertura (turno ocupa el periodo de inicio + el siguiente):
  x1 → cubre P1 (3-7) y P2 (7-11)
  x2 → cubre P2 y P3
  x3 → cubre P3 y P4
  x4 → cubre P4 y P5
  x5 → cubre P5 y P6
  x6 → cubre P6 y P1  (turno nocturno da la vuelta)

Función objetivo:
  Min Z = x1 + x2 + x3 + x4 + x5 + x6

Restricciones (requerimientos mínimos por periodo):
  P1 (3-7h):    x1 + x6 >= 7
  P2 (7-11h):   x1 + x2 >= 20
  P3 (11-15h):  x2 + x3 >= 14
  P4 (15-19h):  x3 + x4 >= 20
  P5 (19-23h):  x4 + x5 >= 10
  P6 (23-3h):   x5 + x6 >= 5
  No negatividad: xi >= 0 enteros
"""

farmatodo_primal = pulp.LpProblem("Farmatodo_PRIMAL", pulp.LpMinimize)

# Variables enteras
fx = [pulp.LpVariable(f"x{i+1}", lowBound=0, cat="Integer") for i in range(6)]
fx1, fx2, fx3, fx4, fx5, fx6 = fx

# Función objetivo
farmatodo_primal += fx1+fx2+fx3+fx4+fx5+fx6, "Total_Cajeros"

# Restricciones
reqs_f = [7, 20, 14, 20, 10, 5]
farmatodo_primal += fx1 + fx6 >= reqs_f[0], "P1_03-07h"
farmatodo_primal += fx1 + fx2 >= reqs_f[1], "P2_07-11h"
farmatodo_primal += fx2 + fx3 >= reqs_f[2], "P3_11-15h"
farmatodo_primal += fx3 + fx4 >= reqs_f[3], "P4_15-19h"
farmatodo_primal += fx4 + fx5 >= reqs_f[4], "P5_19-23h"
farmatodo_primal += fx5 + fx6 >= reqs_f[5], "P6_23-03h"

farmatodo_primal.solve(pulp.PULP_CBC_CMD(msg=0))

fvals = [int(v.value()) for v in fx]
periodos_f = ["3-7h", "7-11h", "11-15h", "15-19h", "19-23h", "23-3h"]

subseccion("Solución Óptima — PRIMAL")
print(f"  Estado : {pulp.LpStatus[farmatodo_primal.status]}")
for i, (p, v) in enumerate(zip(periodos_f, fvals)):
    print(f"  x{i+1} (inicia {p:<8}) = {v:>2} cajeros")
print(f"  ─────────────────────────────────────")
print(f"  Total mínimo de cajeros = {sum(fvals)}")

subseccion("Verificación de cobertura")
cubiertas = [
    fvals[0]+fvals[5], fvals[0]+fvals[1],
    fvals[1]+fvals[2], fvals[2]+fvals[3],
    fvals[3]+fvals[4], fvals[4]+fvals[5],
]
print(f"  {'Periodo':<10} {'Cubiertos':>10} {'Requerido':>10}  {'Estado':>6}")
print(f"  {'-'*44}")
for p, c, r in zip(periodos_f, cubiertas, reqs_f):
    estado = "✓ OK" if c >= r else "✗ FALLA"
    print(f"  {p:<10} {c:>10}   {r:>9}  {estado}")


# ╔══════════════════════════════════════════════════════════════╗
# ║  TALLER 1 – EJERCICIO 4 (DUAL)                              ║
# ║  FARMATODO: Problema dual del ejercicio 3                   ║
# ╚══════════════════════════════════════════════════════════════╝
seccion("TALLER 1 – EJ. 4 (DUAL): FARMATODO — Problema Dual")

"""
CONSTRUCCIÓN DEL DUAL
---------------------
El primal es un problema de MINIMIZACIÓN con restricciones >= :
  Min  c^T x        (c = vector de 1s)
  s.a. A x >= b     (b = requerimientos mínimos)
       x >= 0

La regla de dualización para este tipo de problema:
  ┌─────────────────────────────────────────────────────────┐
  │  PRIMAL (Min, >=)  ←→  DUAL (Max, <=)                  │
  │  Variable dual yi >= 0 para cada restricción del primal │
  │  Función dual: MAX  b^T y                               │
  │  Restricciones:    A^T y <= c                           │
  └─────────────────────────────────────────────────────────┘

Donde la matriz A del primal (cada fila = un periodo):
     x1 x2 x3 x4 x5 x6
P1 [  1  0  0  0  0  1 ]  >= 7
P2 [  1  1  0  0  0  0 ]  >= 20
P3 [  0  1  1  0  0  0 ]  >= 14
P4 [  0  0  1  1  0  0 ]  >= 20
P5 [  0  0  0  1  1  0 ]  >= 10
P6 [  0  0  0  0  1  1 ]  >= 5

La transpuesta A^T (cada fila = una variable del primal):
     y1 y2 y3 y4 y5 y6
x1 [  1  1  0  0  0  0 ]  <= 1
x2 [  0  1  1  0  0  0 ]  <= 1
x3 [  0  0  1  1  0  0 ]  <= 1
x4 [  0  0  0  1  1  0 ]  <= 1
x5 [  0  0  0  0  1  1 ]  <= 1
x6 [  1  0  0  0  0  1 ]  <= 1

MODELO DUAL:
  Max W = 7y1 + 20y2 + 14y3 + 20y4 + 10y5 + 5y6

  s.a.
    y1 + y2          <= 1   (dual de x1)
    y2 + y3          <= 1   (dual de x2)
    y3 + y4          <= 1   (dual de x3)
    y4 + y5          <= 1   (dual de x4)
    y5 + y6          <= 1   (dual de x5)
    y1       +    y6 <= 1   (dual de x6)
    y1,...,y6 >= 0

Por el Teorema de Dualidad Fuerte: si el primal tiene solución
óptima finita, el dual también y ambos valores son iguales:
  Z* primal = W* dual
"""

farmatodo_dual = pulp.LpProblem("Farmatodo_DUAL", pulp.LpMaximize)

# Variables duales (una por cada restricción del primal)
dy = [pulp.LpVariable(f"y{i+1}", lowBound=0) for i in range(6)]
dy1, dy2, dy3, dy4, dy5, dy6 = dy

b = [7, 20, 14, 20, 10, 5]  # RHS del primal = coeficientes de la función dual

# Función objetivo dual (MAX b^T y)
farmatodo_dual += (b[0]*dy1 + b[1]*dy2 + b[2]*dy3 +
                   b[3]*dy4 + b[4]*dy5 + b[5]*dy6), "Valor_Dual"

# Restricciones duales (A^T y <= 1 para cada variable del primal)
farmatodo_dual += dy1 + dy2           <= 1, "Dual_x1"
farmatodo_dual += dy2 + dy3           <= 1, "Dual_x2"
farmatodo_dual += dy3 + dy4           <= 1, "Dual_x3"
farmatodo_dual += dy4 + dy5           <= 1, "Dual_x4"
farmatodo_dual += dy5 + dy6           <= 1, "Dual_x5"
farmatodo_dual += dy1           + dy6 <= 1, "Dual_x6"

farmatodo_dual.solve(pulp.PULP_CBC_CMD(msg=0))

dvals = [v.value() for v in dy]

subseccion("Solución Óptima — DUAL")
print(f"  Estado : {pulp.LpStatus[farmatodo_dual.status]}")
for i, v in enumerate(dvals):
    print(f"  y{i+1} = {v:.4f}")
print(f"  ─────────────────────────────────────")
w_optimo = pulp.value(farmatodo_dual.objective)
print(f"  Valor óptimo DUAL  W* = {w_optimo:.2f}")

z_optimo = sum(fvals)   # ya calculado en el primal
print(f"  Valor óptimo PRIMAL Z* = {z_optimo}")

subseccion("Verificación — Teorema de Dualidad Fuerte")
iguales = abs(w_optimo - z_optimo) < 0.01
print(f"  Z* primal = {z_optimo}")
print(f"  W* dual   = {w_optimo:.2f}")
print(f"  Z* == W*? {'✓ SÍ — Dualidad fuerte confirmada' if iguales else '✗ Error'}")

print("\n" + "=" * 65)
print("  FIN DEL PROGRAMA")
print("=" * 65 + "\n")
