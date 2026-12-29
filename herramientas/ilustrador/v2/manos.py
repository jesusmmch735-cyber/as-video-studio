"""Manos y calzado con forma, hechos de cápsulas unidas en una sola silueta."""
import math

from .base import N, G, TINTA, union, oscuro, f

# En el sistema de la mano: muñeca en (0,0), +x hacia los dedos, -y pulgar.
# Cada forma: (x1, y1, r1, x2, y2, r2)
_FORMAS = {
    "relajada": [(0, 0, 15, 24, 0, 19), (26, -10, 8, 46, -8, 7), (28, 1, 8.5, 49, 3, 7),
                 (26, 11, 8, 41, 13, 6.5), (10, -13, 9, 30, -22, 7)],
    "puno": [(0, 0, 16, 22, 0, 22), (33, -10, 9, 35, -9, 9), (35, 2, 9.5, 36, 3, 9),
             (31, 13, 8, 32, 13, 8), (14, -14, 9, 34, -16, 8)],
    "abierta": [(0, 0, 15, 22, 0, 20), (28, -12, 8, 54, -23, 6.5), (30, -2, 8.5, 62, -5, 6.5),
                (30, 8, 8, 58, 13, 6.5), (24, 15, 7.5, 46, 27, 6), (8, -12, 10, 24, -34, 7)],
    "senala": [(0, 0, 16, 22, 0, 21), (26, -11, 9, 66, -13, 7.5), (32, 2, 9.5, 36, 3, 9),
               (28, 13, 8, 31, 13, 8), (14, -14, 9, 32, -18, 8)],
    "pistola": [(0, 0, 16, 24, 2, 21), (34, -4, 9, 40, 0, 8), (33, 8, 9, 38, 10, 8),
                (29, 17, 8, 34, 19, 7)],
    "sujeta": [(0, 0, 15, 22, 0, 19), (30, -4, 8.5, 42, 6, 7), (28, 8, 8.5, 38, 17, 7),
               (12, -13, 9, 32, -23, 7.5)],
}
_PLIEGUES = {
    "relajada": [(30, -4, 46, -2), (30, 7, 42, 9)],
    "puno": [(28, -4, 40, -3), (27, 8, 39, 9), (18, -10, 30, -11)],
    "abierta": [(14, 6, 24, -4)],
    "senala": [(26, -3, 40, -2), (25, 8, 37, 8)],
    "pistola": [(28, 2, 42, 4), (26, 13, 40, 14)],
    "sujeta": [(26, 2, 40, 11)],
}


def mano(forma, muneca, angulo, espejo, escala, piel, o, sombra_piel):
    """`angulo` en radianes; `espejo` (±1) pone el pulgar del lado que toca."""
    ca, sa = math.cos(angulo), math.sin(angulo)

    def tr(x, y):
        x, y = x * escala, y * espejo * escala
        return (muneca[0] + x * ca - y * sa, muneca[1] + x * sa + y * ca)

    formas = [(tr(x1, y1), r1 * escala, tr(x2, y2), r2 * escala)
              for x1, y1, r1, x2, y2, r2 in _FORMAS[forma]]
    hijos = []
    if forma == "pistola":
        hijos.append(_pistola(tr, escala, o))
    hijos.append(union(formas, piel, o * 0.8))
    rayas = ""
    for x1, y1, x2, y2 in _PLIEGUES[forma]:
        a, b = tr(x1, y1), tr(x2, y2)
        rayas += f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])} "
    hijos.append(N("path", d=rayas, fill="none", stroke=oscuro(sombra_piel, 0.35),
                   stroke_width=o * 0.5, stroke_linecap="round"))
    return G(*hijos)


def _pistola(tr, escala, o):
    def poli(pts):
        q = [tr(*p) for p in pts]
        return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in q) + " Z"

    cuerpo = poli([(14, -36), (104, -36), (106, -18), (60, -17), (52, -8), (40, -8),
                   (30, 30), (6, 26), (16, -14), (10, -20)])
    corredera = poli([(14, -36), (104, -36), (105, -27), (13, -27)])
    guardamonte = poli([(40, -10), (60, -17), (58, 4), (42, 6)])
    brillo = poli([(22, -34), (98, -34), (98, -31), (22, -31)])
    return G(N("path", d=guardamonte, fill="none", stroke=TINTA, stroke_width=o * 1.3,
               stroke_linejoin="round"),
             N("path", d=cuerpo, fill="#343847", stroke=TINTA, stroke_width=o * 1.4,
               stroke_linejoin="round"),
             N("path", d=corredera, fill="#4b5165"),
             N("path", d=brillo, fill="#9aa3bd", opacity=0.9))


def zapato(tobillo, punta, color, o):
    base = (tobillo[0], tobillo[1] + 6)
    talon = (base[0] - (punta[0] - base[0]) * 0.18, base[1])
    g = union([(talon, 18, punta, 16), (tobillo, 16, base, 18)], color, o,
              sombra=(oscuro(color, 0.4), 0, 0.55))
    suela = f"M {f(talon[0] - 14)} {f(talon[1] + 13)} L {f(punta[0])} {f(punta[1] + 12)}"
    return G(g, N("path", d=suela, fill="none", stroke=TINTA, stroke_width=o,
                  stroke_linecap="round"))
