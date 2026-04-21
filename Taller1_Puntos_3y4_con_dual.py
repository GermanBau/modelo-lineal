"""
=============================================================
  INVESTIGACIÓN DE OPERACIONES I — Universidad de Cundinamarca
  Ejercicios 3 y 4: Programación Lineal + Teorema de Dualidad
=============================================================

EJERCICIO 3 — PROBLEMA PRIMAL (Minimización)
  Biblioteca universitaria abierta 24h.
  Turnos de 8 horas iniciando a: 0h, 4h, 8h, 12h, 16h, 20h.
  Variables:
    x1 = bibliotecarios que inician a media noche (0h)
    x2 = bibliotecarios que inician a 4 AM
    x3 = bibliotecarios que inician a 8 AM
    x4 = bibliotecarios que inician a 12 PM
    x5 = bibliotecarios que inician a 4 PM
    x6 = bibliotecarios que inician a 8 PM

  Cada turno cubre dos franjas consecutivas de 4 horas:
    x1: cubre 0h-4h  y  4h-8h
    x2: cubre 4h-8h  y  8h-12h
    x3: cubre 8h-12h y  12h-16h
    x4: cubre 12h-16h y 16h-20h
    x5: cubre 16h-20h y 20h-24h
    x6: cubre 20h-24h y 0h-4h  (cierra el ciclo)

  Demanda mínima por franja:
    0h-4h:   x1 + x6 >= 3
    4h-8h:   x1 + x2 >= 2
    8h-12h:  x2 + x3 >= 10
    12h-16h: x3 + x4 >= 14
    16h-20h: x4 + x5 >= 8
    20h-24h: x5 + x6 >= 10

  MIN  z = x1 + x2 + x3 + x4 + x5 + x6

EJERCICIO 4 — PROBLEMA DUAL (Maximización)
  Por el Teorema de Dualidad, al primal de minimización con
  restricciones >= le corresponde un dual de maximización con
  restricciones <=.

  Variables duales: y1, y2, y3, y4, y5, y6 (una por restricción)

  MAX  w = 3y1 + 2y2 + 10y3 + 14y4 + 8y5 + 10y6

  Sujeto a (una restricción dual por variable primal xi):
    x1: y1 + y2      <= 1
    x2: y2 + y3      <= 1
    x3: y3 + y4      <= 1
    x4: y4 + y5      <= 1
    x5: y5 + y6      <= 1
    x6: y1 + y6      <= 1
    yi >= 0
=============================================================
"""

import sys

try:
    from pulp import (
        LpProblem, LpMinimize, LpMaximize, LpVariable,
        lpSum, LpStatus, value, PULP_CBC_CMD
    )
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pulp", "-q"])
    from pulp import (
        LpProblem, LpMinimize, LpMaximize, LpVariable,
        lpSum, LpStatus, value, PULP_CBC_CMD
    )

SEPARATOR = "=" * 60

def seccion(titulo):
    print(f"\n{SEPARATOR}")
    print(f"  {titulo}")
    print(SEPARATOR)

# ─────────────────────────────────────────────────────────────
# EJERCICIO 3: PROBLEMA PRIMAL
# ─────────────────────────────────────────────────────────────
seccion("EJERCICIO 3 — PROBLEMA PRIMAL (Minimización)")

primal = LpProblem("Biblioteca_Primal", LpMinimize)


x = [LpVariable(f"x{i+1}", lowBound=0, cat="Integer") for i in range(6)]
x1, x2, x3, x4, x5, x6 = x


primal += lpSum(x), "Total_Bibliotecarios"
##restricciones

primal += x1 + x6 >= 3,  "Franja 0h-4h"
primal += x1 + x2 >= 2,  "Franja 4h-8h"
primal += x2 + x3 >= 10, "Franja 8h-12h"
primal += x3 + x4 >= 14, "Franja 12h-16h"
primal += x4 + x5 >= 8,  "Franja 16h-20h"
primal += x5 + x6 >= 10, "Franja 20h-24h"

primal.solve(PULP_CBC_CMD(msg=0))

print("\n  FORMULACIÓN:")
print("  MIN  z = x1 + x2 + x3 + x4 + x5 + x6\n")
print("  s.a.")
print("    x1 + x6      >= 3   (0h   4h  : media noche)")
print("    x1 + x2      >= 2   (4h   8h  : madrugada)")
print("    x2 + x3      >= 10  (8h   12h : mañana)")
print("    x3 + x4      >= 14  (12h  16h : tarde)")
print("    x4 + x5      >= 8   (16h  20h : tarde-noche)")
print("    x5 + x6      >= 10  (20h  24h : noche)")
print("    xi >= 0  (i = 1, …, 6)\n")

print(f"  Estado del solver : {LpStatus[primal.status]}")
print(f"\n  SOLUCIÓN ÓPTIMA:")

franjas = [
    ("x1 — Turno 00:00h", x1),
    ("x2 — Turno 04:00h", x2),
    ("x3 — Turno 08:00h", x3),
    ("x4 — Turno 12:00h", x4),
    ("x5 — Turno 16:00h", x5),
    ("x6 — Turno 20:00h", x6),
]
for nombre, var in franjas:
    print(f"    {nombre} = {int(value(var))}") 
z_opt = value(primal.objective)
print(f"\n  Valor óptimo  z* = {int(z_opt)} bibliotecarios") 



seccion("EJERCICIO 4 — PROBLEMA DUAL (Maximización)")

print("""
  TEOREMA DE DUALIDAD
  ───────────────────
  Para un primal de minimización con restricciones >=:
    MIN  c'x      MAX  b'y
    Ax  >= b  →   A'y <= c
    x   >= 0      y   >= 0

  El valor óptimo del dual es IGUAL al del primal: w* = z*

  Construcción del dual:
    • Una variable dual yi por cada restricción primal.
    • Los coeficientes del lado derecho (b) pasan a ser
      coeficientes de la función objetivo dual.
    • Las columnas de A se convierten en filas del dual.
""")

print("  FORMULACIÓN DEL DUAL:")
print("  MAX  w = 3y1 + 2y2 + 10y3 + 14y4 + 8y5 + 10y6\n")
print("  s.a.")
print("    x1: y1 + y2           <= 1")
print("    x2: y2 + y3           <= 1")
print("    x3: y3 + y4           <= 1")
print("    x4: y4 + y5           <= 1")
print("    x5: y5 + y6           <= 1")
print("    x6: y1 + y6           <= 1")
print("    yi >= 0  (i = 1, …, 6)\n")

dual = LpProblem("Biblioteca_Dual", LpMaximize)

y = [LpVariable(f"y{i+1}", lowBound=0) for i in range(6)]
y1, y2, y3, y4, y5, y6 = y

b = [3, 2, 10, 14, 8, 10]
dual += lpSum(b[i]*y[i] for i in range(6)), "Objetivo_Dual"

##restricciones

dual += y1 + y2           <= 1, "Dual_x1"
dual += y2 + y3           <= 1, "Dual_x2"
dual += y3 + y4           <= 1, "Dual_x3"
dual += y4 + y5           <= 1, "Dual_x4"
dual += y5 + y6           <= 1, "Dual_x5"
dual += y1 + y6           <= 1, "Dual_x6"

dual.solve(PULP_CBC_CMD(msg=0))

print(f"  Estado del solver : {LpStatus[dual.status]}")
print(f"\n  SOLUCIÓN ÓPTIMA DEL DUAL:")

nombres_y = [
    "y1 — sombra franja 0h-4h  ",
    "y2 — sombra franja 4h-8h  ",
    "y3 — sombra franja 8h-12h ",
    "y4 — sombra franja 12h-16h",
    "y5 — sombra franja 16h-20h",
    "y6 — sombra franja 20h-24h",
]
for nombre, var in zip(nombres_y, y):
    print(f"    {nombre} = {value(var):.4f}")

w_opt = value(dual.objective)
print(f"\n  Valor óptimo  w* = {w_opt:.4f}")


seccion("VERIFICACIÓN — TEOREMA DE DUALIDAD FUERTE")

print(f"""
  Teorema de Dualidad Fuerte:
    Si el primal tiene solución óptima finita,
    el dual también la tiene, y  z* = w*.

    z* (primal, min) = {int(z_opt):>6}
    w* (dual,   max) = {w_opt:>6.4f}
    Diferencia       = {abs(int(z_opt) - w_opt):.6f}
""")

if abs(int(z_opt) - w_opt) < 1e-4:
    print("  ✓  z* = w*  →  El Teorema de Dualidad Fuerte se cumple.")
else:
    print("  ✗  Los valores no coinciden — revisar formulación.")

print(f"\n{SEPARATOR}\n  FIN DEL PROGRAMA\n{SEPARATOR}\n")
