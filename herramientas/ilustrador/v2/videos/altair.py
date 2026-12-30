"""
«Assassin's Creed: la historia de Altaïr»: 21 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/altair.py                  # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/altair.py S003 robert hoja # algo suelto

Salida: data/ilustraciones/assassins_creed_la_historia_de_altair/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
"""
import json
import math
import random
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import N, G, H, W, TINTA, f, oscuro, claro, mezcla, capsula, escribir, transforma, ciclo, lerp, LLEGA, ARRANCA, SUAVE  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "assassins_creed_la_historia_de_altair"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-07" / NOMBRE / "planos.json"
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2) for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
ORO = "#f0b93c"
ROJO = "#b8262c"
BLANCO = "#f4efe2"
ARENA = "#e3b878"
OCRE = "#c4823c"
ACERO = "#aeb6c6"
CUERO = "#6e4327"
MADERA = "#6a4229"


# ================================================================ reparto

ALTAIR = Personaje("altair", piel="#d9a07a", pelo=("corto", "#2b1a12"), ojos="#6a4a22", superior="asesino",
                   color=BLANCO, interior="#d6cdb8", pantalon="#5a4a42", zapatos="#3a2316",
                   mandibula="cuadrada", corpulencia=1.04, barba="sombra",
                   accesorios=("cicatriz_labio", "capucha"))
MUALIM = Personaje("almualim", piel="#cf9a76", pelo=("corto", "#a8a49c"), ojos="#4a4a3a", superior="maestro",
                   color="#2a2633", interior="#6a2a34", pantalon="#1d1a26", zapatos="#14111a",
                   mandibula="fina", corpulencia=1.02, barba="completa",
                   accesorios=("arrugas", "ojo_ciego", "barba_larga", "turbante", "bigote"))
ROBERT = Personaje("robert", piel="#d9a488", pelo=("rapado", "#6a4a34"), ojos="#4a6a7a", superior="templario",
                   color="#efe9dc", interior="#8a8f9c", pantalon="#6a6e7c", zapatos="#3a3a46",
                   mandibula="cuadrada", corpulencia=1.42, barba="completa",
                   accesorios=("cofia", "bigote", "cicatriz_ceja"))
GUARDIA = ROBERT.con(nombre="guardia", piel="#c9926c", pelo=("corto", "#241812"), corpulencia=1.14,
                     barba="sombra", accesorios=("yelmo",))
HERMANO = ALTAIR.con(nombre="hermano", color="#c9c2b0", piel="#c08860", barba="completa",
                     accesorios=("capucha",), corpulencia=1.0)


def _obj(nombre, piel, pelo, color, interior, acc, barba="completa", corp=1.0, mand="cuadrada"):
    return Personaje(nombre, piel=piel, pelo=("corto", pelo), ojos="#3a2a1c", superior="noble", color=color,
                     interior=interior, pantalon=oscuro(color, 0.35), zapatos="#3a2316", mandibula=mand,
                     corpulencia=corp, barba=barba, accesorios=acc)


# los nueve: mercaderes, médicos, nobles
OBJETIVOS = [
    _obj("mercader", "#d9a07a", "#1e140e", "#7a3a8a", "#e8b43c", ("turbante_c", "bigote"), "completa", 1.4, "redonda"),
    _obj("medico", "#e6b898", "#6a625a", "#2f6a62", "#e8e0cc", ("solideo", "arrugas"), "perilla", 0.9, "fina"),
    _obj("noble", "#c9906c", "#2a1a12", "#a8323a", "#e8d9b0", ("gorro_noble", "bigote"), "completa", 1.1),
    _obj("traficante", "#b87e58", "#15100c", "#8a6a2a", "#3a2a1c", ("turbante_r", "cicatriz"), "sombra", 1.15),
    _obj("subastador", "#e0aa84", "#4a2a18", "#2f4f8a", "#d9c9a0", ("gorro_noble",), "perilla", 1.0, "fina"),
    _obj("escriba", "#cf9a76", "#8a847a", "#6a5a3a", "#e8e0cc", ("turbante_b", "arrugas", "bigote"), "completa", 0.95),
    _obj("regente", "#d6a184", "#3a2418", "#4a2a5a", "#e8b43c", ("turbante_c",), "perilla", 1.25, "redonda"),
    _obj("capitan", "#c08860", "#120c08", "#5a2a22", "#8a8f9c", ("yelmo",), "completa", 1.2),
    _obj("maestro_armas", "#e6b898", "#9a6a34", "#35573a", "#cfc4a8", ("solideo", "bigote"), "sombra", 1.1),
]


class Actor(rig.Actor):
    """Actor con menos fotogramas intermedios por gesto: el SVG pesa bastante menos."""
    pasos = 3

    def fotogramas_clave(self, pasos=None):
        return super().fotogramas_clave(pasos or self.pasos)


# ================================================================ rasgos y ropa propios

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo


def _pelo_delante(p, psi, o):
    if {"capucha", "cofia", "turbante", "turbante_c", "turbante_r", "turbante_b", "yelmo"} & set(p.accesorios):
        return G()
    return _pelo_delante_base(p, psi, o)


def _pelo_detras(p, psi):
    if "capucha" in p.accesorios:
        s = math.sin(psi)
        if math.cos(psi) < -0.3:
            return G()
        d = (f"M {f(-132 - 10 * s)} 112 C {f(-156)} -30 {f(-104)} -156 {f(-26 * s)} -196 "
             f"C {f(104)} -156 {f(156)} -30 {f(132 - 10 * s)} 112 Q 0 150 {f(-132 - 10 * s)} 112 Z")
        return N("path", d=d, fill=oscuro(p.color, 0.3), stroke=TINTA, stroke_width=7, stroke_linejoin="round")
    if "cofia" in p.accesorios:
        return N("path", d="M -122 130 C -140 -40 -100 -138 0 -138 C 100 -138 140 -40 122 130 Q 0 170 -122 130 Z",
                 fill="#7c8292", stroke=TINTA, stroke_width=7, stroke_linejoin="round")
    return _pelo_detras_base(p, psi)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    extra = [_accesorios_base(p, psi, o)]

    def camino(d, color, borde=1.0, op=1):
        return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=o * borde,
                 stroke_linejoin="round", stroke_linecap="round", opacity=op)

    def linea(d, color, ancho, op=1):
        return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
                 stroke_linejoin="round", opacity=op)

    if "cicatriz_labio" in ac:
        extra.append(linea(f"M {f(cx + 13)} 44 Q {f(cx + 21)} 56 {f(cx + 17)} 76", "#8e4a3c", o * 0.9, frente))
        extra.append(linea(f"M {f(cx + 11)} 51 l 15 -4", "#8e4a3c", o * 0.6, frente))
    if "cicatriz_ceja" in ac:
        x, k, vis = cara._proy(-0.55, psi, 94)
        extra.append(linea(f"M {f(x - 6)} -66 L {f(x + 8)} -30", "#8e4a3c", o * 0.8, vis))
    if "arrugas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.45, psi, 88)
            extra.append(linea(f"M {f(x - 16 * k)} 24 q {f(16 * k)} 8 {f(32 * k)} 0", oscuro(p.piel, 0.34), o * 0.6, vis))
        extra.append(linea(f"M {f(cx - 30)} -52 q {f(30)} -8 {f(60)} 0", oscuro(p.piel, 0.34), o * 0.6, frente))
    if "ojo_ciego" in ac:
        x, k, vis = cara._proy(0.43, psi, 85 - 12 * abs(s))
        extra.append(N("ellipse", cx=x, cy=-4, rx=24 * k, ry=17, fill="#dbe4e8", stroke=TINTA,
                       stroke_width=o * 0.8, opacity=vis))
        extra.append(N("circle", cx=x + 3 * k, cy=-3, r=8, fill="#b9c8d2", opacity=vis))
        extra.append(linea(f"M {f(x - 14 * k)} -52 L {f(x + 12 * k)} 40", "#8e4a3c", o * 0.8, vis))
    if "barba_larga" in ac:
        d = (f"M {f(cx - 62)} 82 C {f(cx - 56)} 140 {f(cx - 30)} 190 {f(cx)} 226 "
             f"C {f(cx + 30)} 190 {f(cx + 56)} 140 {f(cx + 62)} 82 C {f(cx + 30)} 112 {f(cx - 30)} 112 {f(cx - 62)} 82 Z")
        extra.append(camino(d, "#bdb9b0", 1.0, frente))
        extra.append(linea(f"M {f(cx - 24)} 126 q 8 30 16 52 M {f(cx + 20)} 130 q -4 24 -14 44", "#8a867e", o * 0.6, frente))
    if "bigote" in ac:
        col = "#bdb9b0" if "barba_larga" in ac else p.pelo[1]
        d = (f"M {f(cx)} 38 C {f(cx - 20)} 32 {f(cx - 42)} 42 {f(cx - 48)} 68 C {f(cx - 30)} 54 {f(cx - 14)} 54 {f(cx)} 48 "
             f"C {f(cx + 14)} 54 {f(cx + 30)} 54 {f(cx + 48)} 68 C {f(cx + 42)} 42 {f(cx + 20)} 32 {f(cx)} 38 Z")
        extra.append(camino(d, col, 0.7, frente))
    for nombre, tela, joya in (("turbante", "#3a3448", ROJO), ("turbante_c", "#f0e6cc", "#2f8a7a"),
                               ("turbante_r", "#a8452c", ORO), ("turbante_b", "#e8e0cc", "#3a5a8a")):
        if nombre in ac:
            extra.append(camino(f"M {f(-112)} -52 C {f(-152)} -132 {f(-66)} -190 {f(8 * s)} -188 "
                                f"C {f(80)} -192 {f(152)} -132 {f(112)} -52 Q {f(20 * s)} -104 -112 -52 Z", tela, 1.2))
            extra.append(linea(f"M -110 -78 Q {f(10 * s)} -158 112 -112 M -96 -124 Q {f(20 * s)} -96 108 -82", oscuro(tela, 0.25), o * 1.1))
            extra.append(N("circle", cx=40 * s, cy=-108, r=13, fill=joya, stroke=TINTA, stroke_width=o * 0.8,
                           opacity=frente))
    if "gorro_noble" in ac:
        extra.append(camino(f"M -104 -58 C -106 -160 {f(-20)} -172 {f(20 * s)} -168 C 90 -164 112 -120 104 -58 "
                            f"Q {f(20 * s)} -102 -104 -58 Z", oscuro(p.color, 0.1), 1.2))
        extra.append(linea(f"M -104 -62 Q {f(20 * s)} -108 104 -62", ORO, o * 1.8))
    if "solideo" in ac:
        extra.append(camino(f"M {f(-86 + 10 * s)} -86 C {f(-70)} -146 {f(70)} -146 {f(86 + 10 * s)} -86 "
                            f"Q {f(10 * s)} -112 {f(-86 + 10 * s)} -86 Z", oscuro(p.color, 0.15), 1.1))
    if "cofia" in ac:
        borde = (f"M {f(-118)} 120 C {f(-134)} -40 {f(-96)} -132 {f(6 * s)} -134 C {f(96)} -132 {f(134)} -40 {f(118)} 120 "
                 f"L {f(92 + 12 * s)} 96 C {f(104 + 14 * s)} 0 {f(90 + 18 * s)} -62 {f(20 * s)} -68 "
                 f"C {f(-90 + 18 * s)} -62 {f(-104 + 14 * s)} 0 {f(-92 + 12 * s)} 96 Z")
        extra.append(camino(borde, "#9298a8", 1.1))
        malla = "".join(f"M {x} {y} q 7 8 14 0 " for y in range(-96, 90, 26) for x in (-116, -100, 88, 104)
                        if abs(x + 7) > 90 or y < -84)
        extra.append(linea(malla, "#5a6070", o * 0.5, 0.8))
    if "yelmo" in ac:
        extra.append(camino(f"M -114 -40 C -122 -190 122 -190 114 -40 Q {f(30 * s)} -84 -114 -40 Z", "#9299a8", 1.2))
        extra.append(camino(f"M {f(cx - 9)} -84 L {f(cx + 9)} -84 L {f(cx + 7)} 20 L {f(cx - 7)} 20 Z", "#7c8292", 0.8, frente))
    if "capucha" in ac and c < -0.3:
        espalda = ("M -126 100 C -150 -30 -108 -160 0 -196 C 108 -160 150 -30 126 100 Q 70 138 0 176 Q -70 138 -126 100 Z")
        extra.append(camino(espalda, p.color, 1.2))
        extra.append(linea("M 0 -192 C 10 -80 6 60 0 168", oscuro(p.color, 0.22), o * 1.1))
        extra.append(linea("M -112 104 Q -62 130 0 166 Q 62 130 112 104", ROJO, o * 1.3))
    elif "capucha" in ac:
        k = 40 * s
        pico = cx * 0.75
        borde = (f"M {f(-124 + 6 * s)} 110 C {f(-154)} -10 {f(-118)} -160 {f(6 * s)} -196 "
                 f"C {f(120)} -160 {f(154)} -10 {f(124 + 6 * s)} 110 "
                 f"L {f(94 + 14 * s)} 92 C {f(112 + 18 * s)} 12 {f(98 + 20 * s)} -40 {f(52 + k)} -40 "
                 f"Q {f(18 + k)} -40 {f(pico)} -12 Q {f(-18 + k)} -40 {f(-52 + k)} -40 "
                 f"C {f(-98 + 20 * s)} -40 {f(-112 + 18 * s)} 12 {f(-94 + 14 * s)} 92 Z")
        sombra_o = (f"M {f(-96 + 20 * s)} -30 Q {f(k)} -70 {f(96 + 20 * s)} -30 C {f(90 + 20 * s)} 8 {f(54 + k)} 18 {f(pico)} 14 "
                    f"C {f(-54 + k)} 18 {f(-90 + 20 * s)} 8 {f(-96 + 20 * s)} -30 Z")
        extra.append(camino(sombra_o, "#2a1c3a", 0, 0.5 * frente))
        extra.append(camino(borde, p.color, 1.2))
        extra.append(linea(f"M {f(94 + 14 * s)} 92 C {f(112 + 18 * s)} 12 {f(98 + 20 * s)} -40 {f(52 + k)} -40 Q {f(18 + k)} -40 {f(pico)} -12 "
                           f"Q {f(-18 + k)} -40 {f(-52 + k)} -40 C {f(-98 + 20 * s)} -40 {f(-112 + 18 * s)} 12 {f(-94 + 14 * s)} 92",
                           ROJO, o * 0.9))
        extra.append(linea(f"M {f(6 * s)} -188 Q {f(24 * s)} -120 {f(pico)} -34", oscuro(p.color, 0.22), o * 0.9))
    return G(*extra)


def _falda(esq, color, hasta, ancho, o, abierta=False, ribete=ORO):
    """Faldón desde la cintura hasta las rodillas (1) o los tobillos (2)."""
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    fa, fb = esq.xy(esq.piernas3["a"][hasta]), esq.xy(esq.piernas3["b"][hasta])
    izq, der = (a, fa), (b, fb)
    if izq[0][0] > der[0][0]:
        izq, der = der, izq
    y0 = min(a[1], b[1]) - 16
    y1 = max(fa[1], fb[1]) + (6 if hasta == 2 else -6)
    x0, x1 = izq[0][0] - 28, der[0][0] + 28
    bx0, bx1 = min(izq[1][0], x0 + 10) - ancho, max(der[1][0], x1 - 10) + ancho
    mx = (x0 + x1) / 2
    pico = y0 + 30 if abierta else y1 + 12
    d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} Q {f((x1 + bx1) / 2 + 10)} {f((y0 + y1) / 2)} {f(bx1)} {f(y1)} "
         f"Q {f((bx1 + mx) / 2)} {f(y1 + 14)} {f(mx + (16 if abierta else 0))} {f(y1 + 6)} L {f(mx)} {f(pico)} "
         f"L {f(mx - (16 if abierta else 0))} {f(y1 + 6)} Q {f((bx0 + mx) / 2)} {f(y1 + 14)} {f(bx0)} {f(y1)} "
         f"Q {f((x0 + bx0) / 2 - 10)} {f((y0 + y1) / 2)} {f(x0)} {f(y0)} Z")
    pliegues = (f"M {f(x0 + 24)} {f(y0 + 24)} L {f((bx0 + mx) / 2 - 6)} {f(y1 - 4)} "
                f"M {f(x1 - 24)} {f(y0 + 24)} L {f((bx1 + mx) / 2 + 6)} {f(y1 - 4)}")
    orla = (f"M {f(bx0 + 4)} {f(y1 - 12)} Q {f((bx0 + mx) / 2)} {f(y1 + 2)} {f(mx - (20 if abierta else 0))} {f(y1 - 6)} "
            f"M {f(mx + (20 if abierta else 0))} {f(y1 - 6)} Q {f((bx1 + mx) / 2)} {f(y1 + 2)} {f(bx1 - 4)} {f(y1 - 12)}")
    return G(N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
             N("path", d=pliegues, fill="none", stroke=oscuro(color, 0.25), stroke_width=o * 1.2, stroke_linecap="round"),
             N("path", d=orla, fill="none", stroke=ribete, stroke_width=o * 1.6, stroke_linecap="round"))


def _faja(esq, o, color=ROJO, colgante=True):
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
    pts = [(16, -1.55), (10, -0.6), (6, 0), (10, 0.6), (16, 1.55)]
    hijos = [rig._trazo(esq, pts, TINTA, 46), rig._trazo(esq, pts, color, 36)]
    if colgante:
        q = esq.xy(esq._torso((18, -4, 58)))
        hijos.append(N("path", d=f"M {f(q[0] - 22)} {f(q[1])} L {f(q[0] + 24)} {f(q[1])} L {f(q[0] + 34)} {f(q[1] + 140)} "
                                 f"L {f(q[0] + 6)} {f(q[1] + 120)} L {f(q[0] - 22)} {f(q[1] + 144)} Z",
                       fill=color, stroke=TINTA, stroke_width=o, stroke_linejoin="round", opacity=frente))
    return G(*hijos)


def _espada(esq, o):
    """La espada envainada a la cadera izquierda de la pantalla."""
    q = esq.xy(esq._torso((-64 * esq.p.corpulencia, 0, 30)))
    a, b = (q[0], q[1] - 6), (q[0] - 76, q[1] + 210)
    d = f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}"
    return G(N("path", d=d, fill="none", stroke=TINTA, stroke_width=34, stroke_linecap="round"),
             N("path", d=d, fill="none", stroke="#4a2a1a", stroke_width=21, stroke_linecap="round"),
             N("path", d=f"M {f(a[0] + 6)} {f(a[1] - 14)} L {f(a[0] + 26)} {f(a[1] - 66)}", fill="none", stroke=TINTA,
               stroke_width=22, stroke_linecap="round"),
             N("path", d=f"M {f(a[0] - 30)} {f(a[1] - 24)} L {f(a[0] + 32)} {f(a[1] + 2)} M {f(a[0] + 8)} {f(a[1] - 18)} L {f(a[0] + 24)} {f(a[1] - 60)}",
               fill="none", stroke=ACERO, stroke_width=11, stroke_linecap="round"))


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    t = p.superior
    if t == "asesino":
        det = [rig._trazo(esq, [(190, -0.7), (120, 0.1), (30, 0.35)], oscuro(p.color, 0.3), o * 1.2),
               rig._trazo(esq, [(190, 0.7), (150, 0.25), (130, 0.05)], ROJO, 9),
               rig._trazo(esq, [(178, 1.2), (120, 0.2), (40, -0.9)], TINTA, 27),
               rig._trazo(esq, [(178, 1.2), (120, 0.2), (40, -0.9)], CUERO, 18)]
        q, v = rig._punto_torso(esq, 120, 0.2, 1.05)
        det.append(N("circle", cx=q[0], cy=q[1], r=15, fill=ACERO, stroke=TINTA, stroke_width=o * 0.8, opacity=v))
        return G(_falda(esq, p.color, 1, 16, o, True, ROJO), base, *det, _faja(esq, o), *([] if p.nombre == "altair_sin" else [_espada(esq, o)]))
    if t == "maestro":
        det = [rig._trazo(esq, [(196, -0.5), (100, -0.14), (-20, -0.1)], p.interior, 20),
               rig._trazo(esq, [(196, 0.5), (100, 0.14), (-20, 0.1)], p.interior, 20),
               rig._trazo(esq, [(196, -0.62), (100, -0.28), (-20, -0.22)], ORO, 6),
               rig._trazo(esq, [(196, 0.62), (100, 0.28), (-20, 0.22)], ORO, 6)]
        return G(_falda(esq, p.color, 2, 34, o, False, ORO), base, *det, _faja(esq, o, "#5a1a2a", False))
    if t == "templario":
        hombro = []
        for lat in (-1.5, 1.5):
            q = esq.xy(esq._torso((lat * 56 * p.corpulencia / 1.2, 172, 6)))
            hombro.append(N("ellipse", cx=q[0], cy=q[1], rx=46, ry=34, fill="#aeb6c6", stroke=TINTA, stroke_width=o * 1.2))
        cruz = [rig._trazo(esq, [(172, 0), (110, 0), (30, 0)], ROJO, 34),
                rig._trazo(esq, [(126, -0.8), (126, 0), (126, 0.8)], ROJO, 34)]
        return G(_falda(esq, p.color, 1, 8, o, False, ROJO), base, *cruz, *hombro, _faja(esq, o, CUERO, False), _espada(esq, o))
    if t == "noble":
        det = [rig._trazo(esq, [(196, -0.6), (150, 0), (196, 0.6)], p.interior, 16),
               rig._trazo(esq, [(150, 0), (80, 0), (10, 0)], p.interior, 10),
               rig._trazo(esq, [(60, -1.55), (50, 0), (60, 1.55)], ORO, 14)]
        return G(_falda(esq, p.color, 2, 30, o, False, p.interior), base, *det)
    return base


def _brazo(esq, n, o, luz):
    p = esq.p
    base = _brazo_base(esq, n, o, luz)
    t = p.superior
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    anc = 0.55 + 0.45 * p.corpulencia
    despues = []

    def cap(a, ra, b, rb, color, borde=1.0):
        return N("path", d=capsula(a, ra, b, rb), fill=color, stroke=TINTA, stroke_width=o * borde)

    if t == "asesino":
        despues.append(cap(lerp(C, M, 0.02), 24 * anc, lerp(C, M, 0.5), 28 * anc, p.color))
        despues.append(cap(lerp(C, M, 0.4), 24 * anc, lerp(C, M, 0.92), 20 * anc, CUERO, 1.1))
        for k in (0.55, 0.76):
            a = lerp(C, M, k)
            despues.append(N("path", d=f"M {f(a[0] - 17)} {f(a[1])} L {f(a[0] + 17)} {f(a[1])}", stroke=ACERO,
                             stroke_width=7, stroke_linecap="round", fill="none"))
    elif t == "templario":
        despues.append(cap(lerp(H_, C, 0.02), 36 * anc, lerp(H_, C, 0.42), 29 * anc, "#aeb6c6", 1.3))
        despues.append(cap(lerp(C, M, 0.3), 22 * anc, lerp(C, M, 0.86), 19 * anc, "#c3cad8"))
    elif t in ("maestro", "noble"):
        despues.append(cap(lerp(C, M, 0.05), 22 * anc, lerp(C, M, 0.74), 26 * anc, p.color))
        despues.append(cap(lerp(C, M, 0.68), 26 * anc, lerp(C, M, 0.76), 26 * anc,
                           "#4a3a52" if t == "maestro" else p.interior, 0.8))
    return G(base, *despues)


cara._accesorios = _accesorios
cara.pelo_delante = _pelo_delante
cara.pelo_detras = _pelo_detras
rig._torso = _torso
rig._brazo = _brazo


# ================================================================ utilidades

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    """Escala alrededor de (cx, cy)."""
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, [str(v) for v in valores], dur,
                   f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas) + "</g>")


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def brota(svg, x, y, t, dur):
    """Aparece en (x, y) creciendo y fundiendo."""
    return (f'<g transform="translate({f(x)} {f(y)})">'
            + anim("scale", [0, t, t + 0.25, t + 0.4], ["0.2", "0.2", "1.12", "1"], dur, aparece(svg, t, 0.18))
            + "</g>")


def destello(t, color="#fff1c0", op=0.6, dur=0.3):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def t_(x, y, texto, tam, color=TINTA, borde=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="\'Arial Black\', Arial" font-weight="900" '
            f'font-size="{tam}" fill="{color}"{b}>{texto}</text>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True, fase=0.0):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira, fase)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def tinte(svg, uid, color="#2a1422", op=1.0, mezcla_=1.0):
    """Todo lo de dentro tirando a un solo color: sombras, fantasmas y recuerdos."""
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    k = 1 - mezcla_
    m = " ".join(f"{k if j == 0 else 0} {k if j == 1 else 0} {k if j == 2 else 0} 0 {v * mezcla_:.3f}"
                 for j, v in enumerate(rgb)) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-600" y="-900" width="2200" height="2600" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def actor_svg(uid, i, actor, enc, dur):
    return Plano(uid, dur)._actor(i, actor, enc)


def sombra(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#2a1408" opacity="{op}"/>'


def circulo(x, y, rr, fill, borde=0, op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rr)}" fill="{fill}"{b} opacity="{op}"/>'


# ---------------------------------------------------------------- objetos

def pluma(x, y, t, dur, s=1.0, caida=520, color="#f7f3e8"):
    """Una pluma que cae meciéndose desde (x, y) a partir de `t`."""
    d = "M 0 -70 C 34 -46 34 22 6 58 C -28 30 -30 -36 0 -70 Z"
    g = (p_(d, color, 6) + p_("M 0 -58 Q 6 10 2 92", borde=5, color="#8a8478")
         + p_("M 2 -18 L 22 -34 M 3 10 L 24 -8 M 2 -4 L -20 -24 M 3 24 L -19 4", borde=3, color="#c9c2b0"))
    cae = [f"0 0", f"{46 * s:.0f} {caida * 0.3:.0f}", f"{-40 * s:.0f} {caida * 0.62:.0f}", f"{26 * s:.0f} {caida:.0f}"]
    paso = max(0.3, (dur - t) / 3)
    ts = [t, t + paso, t + 2 * paso, dur]
    gira = anim("rotate", ts, ["-35", "30", "-28", "18"], dur, f'<g transform="scale({f(s)})">{g}</g>', SUAVE)
    return (f'<g transform="translate({f(x)} {f(y)})">' + anim("translate", ts, cae, dur, aparece(gira, t, 0.15), SUAVE)
            + "</g>")


def esfera(uid, x, y, rr, dur, halo=True):
    """El Fragmento: esfera dorada con líneas que brillan."""
    out = atm.brillo(uid + "hal", x, y, rr * 3.2, rr * 3.2, "#ffd25a", 0.85, parpadeo=1.6) if halo else ""
    out += (f'<defs><radialGradient id="{uid}oro" cx="0.38" cy="0.32" r="0.75"><stop offset="0" stop-color="#fff6c8"/>'
            f'<stop offset="0.45" stop-color="#f0b93c"/><stop offset="1" stop-color="#8a5a12"/></radialGradient></defs>')
    out += circulo(x, y, rr, f"url(#{uid}oro)", max(5, rr * 0.07))
    lineas = (f"M {f(x - rr * 0.93)} {f(y - rr * 0.3)} Q {f(x)} {f(y + rr * 0.1)} {f(x + rr * 0.93)} {f(y - rr * 0.3)} "
              f"M {f(x - rr * 0.95)} {f(y + rr * 0.25)} Q {f(x)} {f(y + rr * 0.7)} {f(x + rr * 0.95)} {f(y + rr * 0.25)} "
              f"M {f(x)} {f(y - rr * 0.96)} Q {f(x - rr * 0.65)} {f(y)} {f(x)} {f(y + rr * 0.96)} "
              f"M {f(x - rr * 0.1)} {f(y - rr * 0.96)} Q {f(x + rr * 0.75)} {f(y - rr * 0.1)} {f(x + rr * 0.2)} {f(y + rr * 0.94)}")
    out += (f'<path d="{lineas}" fill="none" stroke="#fffbe0" stroke-width="{f(rr * 0.07)}" stroke-linecap="round">'
            f'<animate attributeName="opacity" dur="1.1s" repeatCount="indefinite" values="1;0.35;1"/></path>')
    out += circulo(x - rr * 0.38, y - rr * 0.42, rr * 0.13, "#ffffff", 0, 0.8)
    return out


def ondas(x, y, r0, r1, dur, color="#ffe27a", n=3, periodo=1.5, ancho=10):
    out = ""
    for i in range(n):
        b = f(-periodo * i / n)
        out += (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r0)}" fill="none" stroke="{color}" stroke-width="{ancho}">'
                f'<animate attributeName="r" dur="{periodo}s" begin="{b}s" repeatCount="indefinite" values="{f(r0)};{f(r1)}"/>'
                f'<animate attributeName="opacity" dur="{periodo}s" begin="{b}s" repeatCount="indefinite" values="0.9;0"/></circle>')
    return out


def cuchilla(largo=300):
    """La hoja oculta, apuntando a -y desde (0, 0)."""
    return (p_(f"M -19 10 L -19 {-largo + 70} L 0 {-largo} L 19 {-largo + 70} L 19 10 Z", "#e6ecf8", 8)
            + p_(f"M 0 6 L 0 {-largo + 50}", borde=7, color="#9aa4ba"))


def guantelete(uid, x, y, giro, s, dur, t=0.3, retrae=None, piel=ALTAIR.piel):
    """Antebrazo con brazal y hoja oculta: muñeca en (x, y), puño hacia -y."""
    manga = capsula((0, 520), 96, (0, 90), 66)
    brazal = capsula((0, 270), 80, (0, 40), 56)
    tiempos, valores = [0, t, t + 0.18], ["0 320", "0 320", "0 0"]
    if retrae is not None:
        tiempos += [retrae, retrae + 0.5]
        valores += ["0 0", "0 320"]
    hoja = (f'<clipPath id="{uid}hoja"><rect x="-90" y="-600" width="180" height="640"/></clipPath>'
            f'<g transform="translate(58 30)"><g clip-path="url(#{uid}hoja)">'
            + anim("translate", tiempos, valores, dur, cuchilla(320)) + "</g></g>")
    mano = escribir([manos.mano("puno", (0, 30), -math.pi / 2, 1, 2.8, piel, 7, oscuro(piel, 0.2))])
    g = (p_(manga, BLANCO, 9) + p_(brazal, CUERO, 9)
         + p_("M -72 100 L 72 100 M -76 176 L 76 176 M -80 250 L 80 250", borde=19, color="#3a2216")
         + p_("M -30 76 L 0 116 L 30 76 M -30 152 L 0 192 L 30 152", borde=8, color=ORO)
         + r(36, 30, 48, 170, ACERO, 7, 12) + mano + hoja
         + p_(capsula((0, 60), 60, (0, 38), 56), "#4a2a18", 8))
    return f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">{g}</g>'


def espada_suelta(x, y, ang, s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)}) scale({s})">'
            + p_("M -16 -30 L -16 -320 L 0 -366 L 16 -320 L 16 -30 Z", "#e6ecf8", 7)
            + p_("M 0 -44 L 0 -310", borde=5, color="#9aa4ba")
            + r(-52, -34, 104, 24, ORO, 7, 9) + r(-13, -10, 26, 66, CUERO, 7, 6) + circulo(0, 66, 17, ORO, 7) + "</g>")


def aguila(uid, x, y, s, dur, dx=260, dy=-90, color="#4a2a1c"):
    ala = ("M -10 0 C -60 -70 -130 -78 -190 -62 C -150 -44 -160 -30 -124 -22 C -140 -6 -100 0 -84 -2 C -90 14 -50 16 -10 16 Z")
    alas = ""
    for lado in (1, -1):
        alas += (f'<g transform="scale({lado} 1)"><g>' + ciclo("rotate", ["-14", "20", "-14"], 0.9)
                 + p_(ala, color, 7) + "</g></g>")
    cuerpo = (p_("M -20 -6 C -16 -36 16 -36 20 -6 L 12 46 L 30 80 L 0 66 L -30 80 L -12 46 Z", color, 7)
              + circulo(0, -26, 19, "#f4efe2", 6) + p_("M 14 -28 L 40 -20 L 14 -12 Z", ORO, 5) + circulo(6, -30, 4, TINTA))
    return (f'<g transform="translate({f(x)} {f(y)})">'
            + anim("translate", [0, dur], ["0 0", f"{dx} {dy}"], dur, f'<g transform="scale({s})">{alas}{cuerpo}</g>',
                   "0.3 0.2 0.7 0.8") + "</g>")


def heno(x, y, s=1.0):
    """Carro de heno: (x, y) es el suelo bajo el centro."""
    out = p_("M -230 -120 C -200 -270 -90 -250 -50 -282 C 10 -330 90 -250 140 -262 C 200 -250 228 -180 236 -120 Z", "#e8c04a", 8)
    rnd = random.Random(6)
    rayas = ""
    for _ in range(46):
        a, b = rnd.uniform(-190, 190), rnd.uniform(-250, -130)
        rayas += f"M {f(a)} {f(b)} l {f(rnd.uniform(-22, 22))} {f(rnd.uniform(14, 30))} "
    out += p_(rayas, borde=5, color="#a87e1e")
    out += r(-250, -140, 500, 90, MADERA, 8, 8) + p_("M -250 -96 H 250", borde=5, color="#3a2012")
    for wx in (-160, 160):
        out += circulo(wx, -44, 58, "#4a2a18", 8) + circulo(wx, -44, 14, ACERO, 6)
        out += p_(f"M {wx - 54} -44 H {wx + 54} M {wx} -98 V 10", borde=8, color=TINTA)
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})">{out}</g>'


def estallido_heno(x, y, t, dur, n=60, semilla=4):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        a = rnd.uniform(math.pi * 1.05, math.pi * 1.95)
        d = rnd.uniform(90, 340)
        dx, dy = d * math.cos(a), d * math.sin(a)
        paja = (f'<path d="M 0 0 l {f(rnd.uniform(-30, 30))} {f(rnd.uniform(-20, 20))}" stroke="'
                f'{rnd.choice(("#ffd85a", "#e8b43c", "#c4942a"))}" stroke-width="9" stroke-linecap="round"/>')
        out += (f'<g transform="translate({f(x + rnd.uniform(-90, 90))} {f(y)})">'
                + anim("translate", [0, t, t + 0.5, dur], ["0 0", "0 0", f"{dx:.0f} {dy:.0f}", f"{dx * 1.2:.0f} {dy + 260:.0f}"],
                       dur, aparece(paja, t, 0.05), LLEGA) + "</g>")
    return out


# ---------------------------------------------------------------- escenarios de Tierra Santa

def cielo(uid, hz, paradas=None, sol=None, nubes="#ffd9a0", semilla=3):
    paradas = paradas or [(0, "#6a3a5e"), (0.45, "#d9643a"), (0.8, "#f6a648"), (1, "#ffd98a")]
    out = esc._grad(f"{uid}cielo", paradas) + r(esc.X0, -200, esc.X1 - esc.X0, hz + 220, f"url(#{uid}cielo)")
    if sol:
        x, y = sol
        out += atm.brillo(uid + "sol", x, y, 430, 430, "#ffe3a0", 0.85)
        out += f'<circle cx="{x}" cy="{y}" r="82" fill="#fff0bc"/>'
    rnd = random.Random(semilla)
    for i in range(5):
        x, y, s = rnd.uniform(-60, 900), rnd.uniform(130, max(200, hz - 380)), rnd.uniform(0.6, 1.2)
        d = "M -130 20 C -130 -20 -80 -26 -58 -12 C -50 -58 30 -62 46 -18 C 74 -40 130 -20 130 20 Z"
        out += (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})" opacity="0.6"><g>'
                + transforma("translate", [0, 8], ["0 0", f"{40 + 8 * i} 0"], 8)
                + f'<path d="{d}" fill="{nubes}"/></g></g>')
    return out


def montes(y, color, semilla, alto=150, borde=6):
    rnd = random.Random(semilla)
    d = f"M {esc.X0} {H} L {esc.X0} {y}"
    x = esc.X0
    while x < esc.X1:
        w = rnd.uniform(130, 260)
        d += f" L {f(x + w * 0.5)} {f(y - rnd.uniform(alto * 0.3, alto))} L {f(x + w)} {f(y - rnd.uniform(0, alto * 0.25))}"
        x += w
    return p_(d + f" L {f(x)} {H} Z", color, borde)


def almenas(x, y, w, h, color, borde=6, paso=44):
    out = r(x, y, w, h, color, borde)
    n = int(w // paso)
    for i in range(n):
        out += r(x + i * w / n + 4, y - 24, w / n * 0.55, 28, color, borde)
    return out


def torre(x, base, w, h, color="#e8c48a"):
    out = almenas(x, base - h, w, h, color, 6, max(28, w / 3.2))
    out += r(x + w * 0.68, base - h + 4, w * 0.3, h - 6, oscuro(color, 0.18))
    for y in (base - h + 46, base - h + 130):
        if y < base - 40:
            out += p_(f"M {x + w * 0.4} {y + 40} v -26 q {w * 0.1} -16 {w * 0.2} 0 v 26 Z", "#4a2a2a", 4)
    return out


def estandarte(x, y, h, color=ROJO, fase=0.0, emblema="daga"):
    d = f"M 0 0 h 90 v {h} l -45 -34 l -45 34 Z"
    if emblema == "cruz":
        e = p_(f"M 45 30 v {h * 0.5} M 20 {30 + h * 0.18} h 50", borde=15, color=ROJO)
    else:
        e = p_(f"M 45 30 L 62 {h * 0.45} L 45 {h * 0.62} L 28 {h * 0.45} Z", "#f4ecd8", 5)
    return (p_(f"M {x - 16} {y} h 122", borde=14, color=MADERA)
            + f'<g transform="translate({x} {y})"><g>{ciclo("skewX", ["0", "4", "-2", "0"], 2.8, fase)}{p_(d, color, 5)}{e}</g></g>')


def palmera(x, base, alto, fase=0.0):
    out = p_(f"M {x} {base} Q {x + 26} {base - alto * 0.5} {x + 8} {base - alto}", borde=30)
    out += p_(f"M {x} {base} Q {x + 26} {base - alto * 0.5} {x + 8} {base - alto}", borde=18, color="#8a5a34")
    hojas = ""
    for a in (-170, -135, -95, -55, -15, 15, 190):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        L = 130
        hojas += p_(f"M 0 0 Q {f(L * 0.6 * c - 18 * s)} {f(L * 0.6 * s - 40)} {f(L * c)} {f(L * s + 34)} "
                    f"Q {f(L * 0.5 * c)} {f(L * 0.5 * s + 6)} 0 0 Z", "#4f7a3a", 5)
    return out + (f'<g transform="translate({x + 8} {base - alto})"><g>{ciclo("rotate", ["-3", "4", "-3"], 3.2, fase)}'
                  f'{hojas}</g></g>')


def masyaf(uid, hz=900, sol=(820, 560), cx=520, s=1.0):
    """La fortaleza de la montaña bajo el cielo naranja."""
    fondo = cielo(uid, hz, None, sol) + montes(hz - 80, "#a8634a", 2, 230, 0) + montes(hz + 40, "#8a4a3c", 5, 150, 0)
    roca = (p_("M -330 430 L -250 120 L -180 40 L -150 -20 L 150 -20 L 190 60 L 250 110 L 350 430 Z", "#a86a44", 8)
            + p_("M -150 -20 L -90 130 L -130 250 M 150 -20 L 100 90 L 170 270 M -20 40 L 20 190 L -30 330", borde=6, color="#7a4a30"))
    fort = (torre(-190, 10, 74, 190) + torre(118, 10, 80, 210) + almenas(-130, -110, 260, 120, "#e8c48a")
            + torre(-70, -108, 140, 190, "#f0d09a") + p_("M -34 8 V -48 Q 0 -96 34 -48 V 8 Z", "#4a2a2a", 6))
    fort += (p_(f"M 0 -298 V -370", borde=8) + f'<g transform="translate(4 -368)"><g>{ciclo("skewY", ["0", "7", "0"], 1.8)}'
             + p_("M 0 0 h 76 l -20 22 l 20 22 h -76 Z", "#f4efe2", 5) + "</g></g>")
    medio = f'<g transform="translate({f(cx)} {f(hz - 60)}) scale({s})">{roca}{fort}</g>'
    return fondo, medio


def cupula(x, base, s=1.0, color="#e8b43c"):
    g = (r(-90, -110, 180, 110, "#e8c48a", 6) + p_("M -104 -108 C -120 -220 -30 -240 0 -290 C 30 -240 120 -220 104 -108 Z", color, 7)
         + p_("M -56 -130 C -60 -190 -26 -214 -8 -236", borde=9, color=claro(color, 0.4)) + p_("M 0 -290 V -336", borde=7)
         + circulo(0, -340, 10, ORO, 4))
    for i in (-56, -12, 32):
        g += p_(f"M {i} -20 v -46 q 12 -24 24 0 v 46 Z", "#5a2a34", 4)
    return f'<g transform="translate({f(x)} {f(base)}) scale({s})">{g}</g>'


def azoteas(semilla, base, hmin, hmax, tono=0.0, velo="#e8905a", x0=esc.X0, x1=esc.X1, ancho=(110, 200)):
    """Casas de piedra de techo plano, con arcos."""
    rnd = random.Random(semilla)
    out, x = "", x0
    while x < x1:
        w, h = rnd.randint(*ancho), rnd.randint(hmin, hmax)
        muro = mezcla(rnd.choice(("#e8c48a", "#d9a466", "#f0d8a8", "#c98a52", "#e6c48c")), velo, tono)
        y = base - h
        out += r(x, y, w, h + 300, muro, 6) + r(x - 8, y - 14, w + 16, 22, claro(muro, 0.15), 6)
        out += r(x + w * 0.72, y + 8, w * 0.28 - 4, h + 280, oscuro(muro, 0.12))
        if rnd.random() < 0.35:
            out += p_(f"M {x + 18} {y - 14} C {x + 14} {y - 80} {x + w * 0.6} {y - 80} {x + w * 0.58} {y - 14} Z", mezcla("#d9c9a0", velo, tono), 6)
        hueco = mezcla("#5a2a34", velo, tono)
        for wy in range(int(y) + 34, int(y + h) - 30, 84):
            for wx in range(int(x) + 20, int(x + w) - 36, 54):
                if rnd.random() < 0.6:
                    out += p_(f"M {wx} {wy + 42} v -26 q 12 -22 24 0 v 26 Z", "#ffd98a" if rnd.random() < 0.2 else hueco, 3)
        x += w + rnd.randint(-4, 10)
    return out


def jerusalen(uid, hz=900, sol=(200, 640)):
    fondo = cielo(uid, hz, None, sol) + montes(hz - 100, "#b06a52", 9, 110, 0)
    medio = (azoteas(3, hz - 40, 60, 150, 0.35) + cupula(720, hz - 70, 0.9) + cupula(220, hz - 30, 0.55, "#c9ced8")
             + azoteas(4, hz + 110, 60, 140, 0.1))
    return fondo, medio


def toldo(x, y, w, color, fase=0.0):
    n = 5
    out = ""
    for i in range(n):
        xa, xb = x + i * w / n, x + (i + 1) * w / n
        col = color if i % 2 == 0 else "#f4e6c8"
        out += p_(f"M {f(xa + 14)} {y} L {f(xb + 14)} {y} L {f(xb - 6)} {y + 84} Q {f((xa + xb) / 2 - 6)} {y + 118} {f(xa - 6)} {y + 84} Z", col, 5)
    return (f'<g transform="translate({f(x)} {y})"><g>{ciclo("skewX", ["0", "2.5", "-1.5", "0"], 3.4, fase)}'
            f'<g transform="translate({f(-x)} {-y})">{out}</g></g></g>')


def puesto(x, y, s, semilla):
    rnd = random.Random(semilla)
    out = r(-130, -96, 260, 96, MADERA, 7, 6)
    for i in range(16):
        cx_, cy_ = rnd.uniform(-108, 108), -96 - rnd.uniform(4, 34)
        out += circulo(cx_, cy_, rnd.uniform(17, 24), rnd.choice(("#e8603a", "#e8b43c", "#8aa03a", "#a83a5a")), 5)
    for jx in (-70, 60):
        out += p_(f"M {jx - 24} 0 C {jx - 52} -30 {jx - 30} -74 {jx - 12} -74 L {jx - 16} -88 H {jx + 16} L {jx + 12} -74 C {jx + 30} -74 {jx + 52} -30 {jx + 24} 0 Z", "#b0603a", 6)
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})">{out}</g>'


def damasco(uid, hz=880, noche=False):
    """Zoco: muros ocres, arcos y toldos de rayas."""
    paradas = [(0, "#241a4a"), (0.7, "#6a3a5e"), (1, "#c9683e")] if noche else \
        [(0, "#d9643a"), (0.6, "#f6a648"), (1, "#ffe0a0")]
    fondo = cielo(uid, hz, paradas, None, "#ffd9a0", 7) + cupula(512, hz - 190, 0.75, "#3a9a8a")
    velo = "#3a2244" if noche else "#f0a060"
    fondo += azoteas(21, hz - 90, 120, 240, 0.4, velo, 200, 840, (90, 140))
    medio = (azoteas(22, hz, 380, 520, 0.05 if not noche else 0.3, velo, esc.X0, 210)
             + azoteas(23, hz, 380, 520, 0.12 if not noche else 0.35, velo, 815, esc.X1))
    suelo = "#c08a58" if not noche else "#6a4048"
    medio += r(esc.X0, hz, esc.X1 - esc.X0, H - hz + 200, suelo, 6)
    rnd = random.Random(8)
    for _ in range(60):
        y = hz + 16 + rnd.random() ** 1.3 * (H - hz)
        k = 0.4 + (y - hz) / 500
        medio += f'<ellipse cx="{f(rnd.uniform(esc.X0, esc.X1))}" cy="{f(y)}" rx="{f(46 * k)}" ry="{f(12 * k)}" fill="{oscuro(suelo, 0.16)}"/>'
    medio += toldo(-40, hz - 330, 300, ROJO, 0.2) + toldo(765, hz - 300, 300, "#2f7a8a", 1.4)
    medio += puesto(120, hz + 40, 0.9, 3) + puesto(905, hz + 46, 0.9, 9)
    return fondo, medio


def gente(semilla, y, n, s, color, x0=-40, x1=1064):
    """Multitud de espaldas."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + rnd.uniform(0.2, 0.8)) / n
        k = s * rnd.uniform(0.86, 1.14)
        col = mezcla(color, rnd.choice(("#8a2a2a", "#2a4a6a", "#7a6a3a", "#4a2a4a", "#d9c9a0")), 0.45)
        g = (p_("M -105 420 C -108 130 -80 92 0 86 C 80 92 108 130 105 420 Z", col, 7)
             + circulo(0, 20, 62, oscuro(col, 0.18), 7))
        if rnd.random() < 0.6:
            g += p_("M -72 6 C -86 -90 86 -90 72 6 Q 0 -30 -72 6 Z", claro(col, 0.2), 7)
        vaiven = ciclo("translate", ["0 0", f"0 {-rnd.uniform(5, 11):.0f}", "0 0"], rnd.uniform(1.6, 2.6), rnd.random() * 2)
        out += f'<g transform="translate({f(x)} {f(y + rnd.uniform(-20, 20) * s)}) scale({f(k)})"><g>{vaiven}{g}</g></g>'
    return out


def interior(uid, hz=930, pared="#b9784a", luz="#ffd98a", noche=False):
    """Sala de Masyaf: arcos apuntados al cielo naranja y suelo de losas."""
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, hz + 220, pared)
    for i, x in enumerate((30, 362, 694)):
        d = f"M {x} {hz - 130} V 560 Q {x} 410 {x + 150} 300 Q {x + 300} 410 {x + 300} 560 V {hz - 130} Z"
        fondo += f'<clipPath id="{uid}v{i}"><path d="{d}"/></clipPath>' + p_(d, "#f6a648")
        fondo += (f'<g clip-path="url(#{uid}v{i})">' + r(x, 250, 300, 260, "#d9643a")
                  + montes(hz - 250, "#a8634a", i + 3, 90, 0) + "</g>")
        fondo += p_(d, borde=34, color="#e8c48a") + p_(d, borde=7)
    fondo += r(esc.X0, hz - 130, esc.X1 - esc.X0, 130, oscuro(pared, 0.15), 7) + p_(f"M {esc.X0} {hz - 104} H {esc.X1}", borde=10, color=ORO)
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H - hz + 200, "#d9b080", 7)
    ys = [hz, hz + 56, hz + 134, hz + 240, hz + 390, hz + 700]
    for k, (y0, y1) in enumerate(zip(ys, ys[1:])):
        for i in range(-7, 8):
            if (i + k) % 2:
                a0, a1 = 1 + (y0 - hz) / 200, 1 + (y1 - hz) / 200
                medio += p_(f"M {f(512 + i * 86 * a0)} {y0} L {f(512 + (i + 1) * 86 * a0)} {y0} L {f(512 + (i + 1) * 86 * a1)} {y1} "
                            f"L {f(512 + i * 86 * a1)} {y1} Z", "#b8865a")
    medio += atm.brillo(uid + "luz", 512, 520, 560, 560, luz, 0.3)
    return fondo, medio


def rayos(x, y, color="#ffe9a8", op=0.22, n=12, giro=20, dur=6):
    d = "".join(f"M 0 0 L {f(1300 * math.cos(a - 0.09))} {f(1300 * math.sin(a - 0.09))} "
                f"L {f(1300 * math.cos(a + 0.09))} {f(1300 * math.sin(a + 0.09))} Z "
                for a in (i * 2 * math.pi / n for i in range(n)))
    return (f'<g transform="translate({x} {y})"><g>{transforma("rotate", [0, dur], ["0", f"{giro}"], dur, "0.3 0 0.7 1")}'
            f'<path d="{d}" fill="{color}" opacity="{op}"/></g></g>')


# ---------------------------------------------------------------- tablero de los nueve

def retrato(p, x, y, lado, uid, fondo="#d9b080", expr="determinacion"):
    """Retrato enmarcado de `lado` píxeles centrado en (x, y)."""
    s = lado / 320
    cab = escribir([cara.cabeza(p, 0.0, expr, (0, 0), uid, 7, -1)])
    atras = escribir([cara.pelo_detras(p, 0.0)])
    m = lado / 2
    return (f'<g transform="translate({f(x)} {f(y)})">' + r(-m - 10, -m - 10, lado + 20, lado + 20, ORO, 6, 8)
            + r(-m, -m, lado, lado, fondo, 5)
            + f'<clipPath id="{uid}m"><rect x="{f(-m)}" y="{f(-m)}" width="{f(lado)}" height="{f(lado)}"/></clipPath>'
            f'<g clip-path="url(#{uid}m)"><g transform="translate(0 {f(14 * s)}) scale({f(s)})">'
            f'<path d="M -140 200 C -130 90 -60 80 0 80 C 60 80 130 90 140 200 Z" fill="{p.color}" stroke="{TINTA}" stroke-width="8"/>'
            f'{atras}{cab}</g></g></g>')


def tachon(x, y, lado, t, dur):
    """La X roja que se pinta en dos trazos."""
    m = lado * 0.46
    out = ""
    for k, (a, b) in enumerate((((-m, -m), (m, m)), ((m, -m), (-m, m)))):
        d = f"M {f(x + a[0])} {f(y + a[1])} L {f(x + b[0])} {f(y + b[1])}"
        largo = math.hypot(2 * m, 2 * m) + 30
        ini = t + k * 0.1
        for col, w in ((TINTA, lado * 0.16), (ROJO, lado * 0.1)):
            out += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(w)}" stroke-linecap="round" '
                    f'stroke-dasharray="{f(largo)}" stroke-dashoffset="{f(largo)}" opacity="0">'
                    f'<set attributeName="opacity" to="1" begin="{f(ini)}s"/>'
                    f'<animate attributeName="stroke-dashoffset" begin="{f(ini)}s" dur="0.14s" fill="freeze" values="{f(largo)};0"/></path>')
    return out


def pergamino(x, y, w, h):
    return (r(x + 12, y + 16, w, h, "#3a2012", 0, 18, op=0.45) + r(x, y, w, h, "#f0dcae", 8, 18)
            + r(x + 18, y + 18, w - 36, h - 36, "none", 4, 12))


def mapa_mundo(uid, x, y, rr, dur, t=0.0, n_puntos=12):
    """Holograma: el globo con continentes en líneas de luz y lugares secretos."""
    g = atm.brillo(uid + "mb", x, y, rr * 1.6, rr * 1.6, "#ffcf4a", 0.6, parpadeo=2.0)
    g += (f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#1c1430" fill-opacity="0.55" stroke="#ffd96a" stroke-width="8"/>')
    lineas = ""
    for k in (-0.66, -0.33, 0, 0.33, 0.66):
        w = rr * math.sqrt(1 - k * k)
        lineas += f"M {f(x - w)} {f(y + rr * k)} Q {f(x)} {f(y + rr * k + rr * 0.14)} {f(x + w)} {f(y + rr * k)} "
    for k in (0.35, 0.72):
        lineas += (f"M {f(x)} {f(y - rr)} C {f(x + rr * k * 1.33)} {f(y - rr * 0.6)} {f(x + rr * k * 1.33)} {f(y + rr * 0.6)} {f(x)} {f(y + rr)} "
                   f"M {f(x)} {f(y - rr)} C {f(x - rr * k * 1.33)} {f(y - rr * 0.6)} {f(x - rr * k * 1.33)} {f(y + rr * 0.6)} {f(x)} {f(y + rr)} ")
    g += p_(lineas, borde=3, color="#ffd96a", op=0.4)
    tierras = [
        [(-.74, -.34), (-.6, -.62), (-.34, -.68), (-.22, -.52), (-.36, -.34), (-.3, -.2), (-.48, -.08), (-.52, -.26)],
        [(-.44, .02), (-.26, .06), (-.18, .24), (-.3, .46), (-.4, .76), (-.48, .46), (-.54, .18)],
        [(.0, -.5), (.16, -.66), (.3, -.56), (.2, -.4), (.02, -.34)],
        [(.02, -.24), (.28, -.28), (.4, -.04), (.3, .08), (.24, .48), (.1, .3), (.08, .08), (-.04, -.06)],
        [(.34, -.62), (.62, -.6), (.84, -.3), (.66, -.16), (.6, .06), (.48, -.16), (.36, -.2)],
        [(.56, .34), (.76, .28), (.82, .48), (.62, .54)],
    ]
    for i, tierra in enumerate(tierras):
        d = "M " + " L ".join(f"{f(x + a * rr)} {f(y + b * rr)}" for a, b in tierra) + " Z"
        largo = sum(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(tierra, tierra[1:] + tierra[:1])) * rr + 10
        g += (f'<path d="{d}" fill="#f0b93c" fill-opacity="0.35" stroke="#fff0a8" stroke-width="7" stroke-linejoin="round" '
              f'stroke-dasharray="{f(largo)}" stroke-dashoffset="{f(largo)}">'
              f'<animate attributeName="stroke-dashoffset" begin="{f(t + 0.14 * i)}s" dur="0.7s" fill="freeze" values="{f(largo)};0"/></path>')
    rnd = random.Random(12)
    puntos = []
    for i in range(n_puntos):
        tierra = tierras[i % len(tierras)]
        a, b = tierra[rnd.randrange(len(tierra))], tierra[rnd.randrange(len(tierra))]
        puntos.append((x + (a[0] + b[0]) / 2 * rr, y + (a[1] + b[1]) / 2 * rr))
    for i, (px, py) in enumerate(puntos):
        punto = (ondas(0, 0, 8, 34, dur, "#ffffff", 1, 1.3, 5) + circulo(0, 0, 11, "#ff5a3a", 4) + circulo(-3, -3, 3, "#ffffff"))
        g += brota(punto, px, py, t + 0.9 + 0.12 * i, dur)
    for (ax, ay), (bx, by) in zip(puntos[::2], puntos[1::3]):
        g += (f'<path d="M {f(ax)} {f(ay)} Q {f((ax + bx) / 2)} {f(min(ay, by) - 60)} {f(bx)} {f(by)}" fill="none" stroke="#9af0ff" '
              f'stroke-width="4" stroke-dasharray="12 12" opacity="0.8"><animate attributeName="stroke-dashoffset" dur="1s" repeatCount="indefinite" values="48;0"/></path>')
    return g


# ================================================================ planos

def S001():
    """Gancho: Altaïr levanta la cabeza bajo la capucha y la hoja oculta salta junto a su cara."""
    uid, dur = "S001", DUR["S001"]
    fondo, medio = masyaf(uid, 1080, (830, 700), 250, 0.8)
    base = POSES["de_pie"].con(cabeza_baja=22)
    al = Actor(ALTAIR, base, Vista(giro=10), "determinacion", (0, 0.2), borde="#ffb050", luz=1, parpadeos=(), claves=[
        (0.05, {}), (0.6, {"pose": base.con(cabeza_baja=2), "mirada": (0, 0)}),
        (1.5, {"expresion": "desprecio", "pose": base.con(cabeza_baja=6, cabeza_ladeo=-4)})])
    enc = encuadrar("primer", al.esqueleto(), x=430, ajuste=0.72, dy=190)
    cuerpo = zoom(actor_svg(uid, 0, al, enc, dur), 450, 760, [0, 0.45, dur], [0.9, 1.0, 1.08], dur)
    mano = guantelete(uid, 770, 920, -8, 0.82, dur, t=0.5)
    mano = anim("translate", [0, 0.45], ["60 620", "0 0"], dur, mano)
    brillo_ = (f'<g transform="translate(806 590)">' + anim("scale", [0, 0.72, 0.9, 1.2], ["0", "0", "1.3", "0"], dur,
               p_("M 0 -90 L 14 -14 L 90 0 L 14 14 L 0 90 L -14 14 L -90 0 L -14 -14 Z", "#ffffff")) + "</g>")
    return Plano(uid, dur, esc.Capas(fondo, medio), actores=[(cuerpo, None)], delante=mano + brillo_,
                 atmosfera=atm.polvo(2, 34, "#ffd08a", 200, 1300, 0.9), vineta=0.75, t_foto=1.6)


def S002():
    """Detalle cenital: la mesa del maestro con los nueve retratos y el Fragmento en el centro."""
    uid, dur = "S002", DUR["S002"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#6a4229")
    for y in range(-60, H, 130):
        fondo += p_(f"M -140 {y} H 1180", borde=7, color="#4a2a18")
    fondo += atm.brillo(uid + "l", 512, 640, 640, 700, "#ffb050", 0.55, parpadeo=1.7)
    medio = pergamino(110, 380, 804, 830)
    cartas = ""
    huecos = [(245, 505), (512, 495), (779, 505), (230, 720), (794, 720), (245, 940), (779, 940), (378, 1095), (646, 1095)]
    for i, (x, y) in enumerate(huecos):
        cartas += brota(f'<g transform="rotate({(-6, 4, -3, 5, -5, 3, -4, 6, -3)[i]})">{retrato(OBJETIVOS[i], 0, 0, 172, f"{uid}r{i}")}</g>',
                        x, y, 0.08 + i * 0.09, dur)
    hilo = "".join(f"M 512 760 L {x} {y} " for x, y in huecos)
    lineas = aparece(p_(hilo, borde=7, color=ROJO, op=0.7), 1.1, 0.4)
    bola = esfera(uid, 512, 760, 104, dur)
    bola = zoom(bola, 512, 760, [0, 1.3, 1.65, 2.0], [0.0, 0.0, 1.14, 1.0], dur)
    return Plano(uid, dur, esc.Capas(fondo, zoom(medio + lineas + cartas + bola, 512, 760, [0, dur], [0.95, 1.05], dur, SUAVE)),
                 atmosfera=atm.polvo(5, 26, "#ffe0a0", 250, 1200, 0.7),
                 camara=0, vineta=0.7, t_foto=2.3)


def S003():
    """El salto de fe: Altaïr abre los brazos en la torre, se lanza y cae en el carro de heno."""
    uid, dur = "S003", DUR["S003"]
    fondo, medio = masyaf(uid, 900, (150, 660), 720, 0.66)
    medio += azoteas(31, 1260, 40, 130, 0.15) + r(esc.X0, 1230, esc.X1 - esc.X0, 600, "#b0744a", 7)
    atalaya = (almenas(20, 920, 270, 760, "#e8c48a", 8, 70) + r(204, 930, 84, 700, "#c4945a")
               + p_("M 100 1110 v -60 q 30 -46 60 0 v 60 Z", "#4a2a2a", 6)
               + r(250, 906, 190, 30, MADERA, 7, 6))
    medio += atalaya
    abre = Pose(brazo_a=((92, 0), (96, 0)), brazo_b=((92, 0), (96, 0)), mano_a="abierta", mano_b="abierta",
                pierna_a=((3, 0), (1, 0)), pierna_b=((3, 0), (1, 0)), cabeza_baja=-6)
    quieto = POSES["de_pie"]
    al = Actor(ALTAIR, quieto, Vista(giro=20), "determinacion", (0.4, 0), borde="#ffb050", luz=1, claves=[
        (0.15, {}), (0.8, {"pose": abre}), (1.5, {}), (1.9, {"pose": abre.con(torso=14, cabeza_baja=8)})])
    s = 0.66
    cuerpo = actor_svg(uid, 0, al, Encuadre(0, 300 * s, s), dur)   # la pelvis queda en el origen
    # el salto: el cuerpo gira alrededor de la pelvis mientras traza la parábola hasta el heno
    gira = anim("rotate", [0, 1.7, 2.3, 2.9], ["0", "0", "105", "172"], dur, cuerpo, "0.4 0 0.6 1")
    ruta = anim("translate", [0, 1.7, 2.2, 2.65, 3.0], ["372 708", "372 708", "540 610", "660 790", "680 1050"], dur, gira,
                "0.4 0 0.7 0.9")
    salto = se_va(ruta, 2.95, 0.12)
    carro = heno(680, 1185, 0.82)
    bote = anim("translate", [0, 2.95, 3.1, 3.4], ["0 0", "0 0", "0 22", "0 0"], dur, carro)
    return Plano(uid, dur, esc.Capas(fondo, medio), actores=[(salto, None)],
                 delante=bote + estallido_heno(680, 960, 2.95, dur) + pluma(560, 560, 2.0, dur, 0.8, 420),
                 atmosfera=aguila(uid, 700, 560, 0.55, dur, 240, -90) + atm.polvo(3, 30, "#ffe0a0", 300, 1200, 0.7),
                 rotulos=[rotulo("TIERRA SANTA\n1191", 318, 66, t=0.2)], vineta=0.5, camara=0, t_foto=1.35)


def S004():
    """Contrapicado: Altaïr de brazos cruzados, mentón alto; dos hermanos lo miran de reojo."""
    uid, dur = "S004", DUR["S004"]
    fondo, medio = interior(uid, 1010)
    medio += estandarte(70, 300, 300, "#2a2633", 0.3) + estandarte(864, 300, 300, "#2a2633", 1.4)
    hermanos = ""
    for i, (x, g, m) in enumerate(((180, 30, (0.8, 0)), (850, -30, (-0.8, 0)))):
        h = Actor(HERMANO if i == 0 else HERMANO.con(nombre="h2", piel="#e0aa84", barba="sombra"), POSES["brazos_cruzados"],
                  Vista(giro=g), "neutral", (0, 0), fase=i * 0.8, claves=[(1.2 + i * 0.4, {}), (1.7 + i * 0.4, {"mirada": m, "expresion": "desprecio"})])
        hermanos += sombra(x, 1150, 120) + actor_svg(uid, 1 + i, h, Encuadre(x, 1150, 0.68), dur)
    base = POSES["brazos_cruzados"]
    al = Actor(ALTAIR, base.con(cabeza_baja=6), Vista(giro=-12, picado=-14), "neutral", (0, 0), luz=1, borde="#ffd080", claves=[
        (0.25, {}), (0.9, {"pose": base.con(cabeza_baja=-9, cabeza_ladeo=-7), "expresion": "desprecio", "mirada": (-0.5, 0.2)}),
        (2.4, {}), (3.0, {"pose": base.con(cabeza_baja=-5, cabeza_ladeo=6, cabeza_giro=10), "mirada": (0.6, 0.3)})])
    enc = encuadrar("contrapicado", al.esqueleto(), x=512, ajuste=0.8, dy=200)
    cuerpo = zoom(actor_svg(uid, 0, al, enc, dur), 512, 900, [0, 0.5, dur], [0.93, 1.0, 1.07], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio + hermanos), actores=[(cuerpo, None)],
                 delante=destello(0.95, "#fff0c0", 0.2),
                 atmosfera=atm.polvo(9, 26, "#fff0c0", 300, 1200, 0.6), vineta=0.65, t_foto=1.8)


def S005():
    """Sobre el hombro: Altaïr acecha el Fragmento en su pedestal, custodiado por templarios."""
    uid, dur = "S005", DUR["S005"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#241a34") + rayos(640, 640, "#ffd25a", 0.16, 12, 16, dur)
    for x, c in ((30, "#3a2a44"), (250, "#33243c"), (870, "#3a2a44")):
        fondo += r(x, 100, 120, 1000, c, 8) + r(x - 22, 90, 164, 50, c, 8) + r(x - 22, 1050, 164, 60, c, 8)
    medio = r(esc.X0, 1090, esc.X1 - esc.X0, 600, "#4a3444", 8)
    medio += (p_("M 540 1100 L 570 860 H 730 L 760 1100 Z", "#b89a6a", 8) + r(540, 836, 220, 34, "#d9bc84", 8, 6))
    for i, (x, g) in enumerate(((448, 25), (868, -28))):
        gd = Actor(GUARDIA.con(nombre=f"g{i}"), POSES["de_pie"], Vista(giro=g), "neutral", (0.5 if i == 0 else -0.5, 0),
                   fase=i, claves=[] if i == 0 else [(1.5, {}), (2.1, {"pose": POSES["de_pie"].con(cabeza_giro=-30), "mirada": (-0.9, 0), "expresion": "determinacion"})])
        medio += sombra(x, 1104, 90) + tinte(actor_svg(uid, 1 + i, gd, Encuadre(x, 1102, 0.5), dur), f"{uid}g{i}", "#3a2a5a", 1, 0.3)
    medio += esfera(uid, 650, 744, 84, dur)
    al = Actor(ALTAIR, POSES["de_pie"], Vista(giro=150), "determinacion", penumbra=0.16, luz=1, borde="#ffd25a", parpadeos=())
    hombro = actor_svg(uid, 0, al, Encuadre(200, 1780, 1.55), dur)
    hombro = anim("translate", [0, 0.9, dur], ["-130 40", "0 0", "34 -6"], dur, hombro, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio), actores=[(hombro, None)],
                 atmosfera=atm.polvo(11, 34, "#ffd25a", 250, 1200, 0.8) + atm.niebla(uid, 3, 1100, "#8a6aa0", 0.25, 4),
                 rotulos=[rotulo("EL FRAGMENTO\nDEL EDÉN", 326, 66, t=0.35)], vineta=0.8, t_foto=2.0)


def S006():
    """Americano de acción: Altaïr se lanza, el templario lo rechaza y el techo se viene abajo."""
    uid, dur = "S006", DUR["S006"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#33243c") + atm.brillo(uid + "a", 700, 600, 600, 700, "#ff6a3a", 0.5)
    for x in (10, 390, 900):
        fondo += r(x, -60, 110, 1200, "#241a30", 8)
    fondo += p_("M 190 1100 V 640 Q 190 440 512 300 Q 834 440 834 640 V 1100", borde=46, color="#6a4a58") + p_("M 190 1100 V 640 Q 190 440 512 300 Q 834 440 834 640 V 1100", borde=8)
    medio = r(esc.X0, 1100, esc.X1 - esc.X0, 600, "#5a3c44", 8)
    medio += p_("M 452 1110 L 472 900 H 552 L 572 1110 Z", "#b89a6a", 7) + esfera(uid, 512, 836, 58, dur)
    ataca = Pose(brazo_a=((40, -20), (60, 40)), brazo_b=((60, 70), (80, 80)), mano_a="puno", mano_b="puno",
                 pierna_a=((8, -30), (6, -50)), pierna_b=((8, 40), (6, 4)), torso=20)
    cae = Pose(brazo_a=((96, -10), (130, 10)), brazo_b=((80, 20), (130, 30)), mano_a="abierta", mano_b="abierta",
               pierna_a=((10, 46), (8, 10)), pierna_b=((22, 62), (4, 20)), torso=-30, cabeza_ladeo=-10)
    al = Actor(ALTAIR, ataca, Vista(giro=45), "furia", (0.7, 0), luz=1, claves=[
        (0.6, {}), (1.05, {"pose": cae, "expresion": "sorpresa", "mirada": (0.5, -0.5)}),
        (2.3, {"expresion": "dolor", "pose": cae.con(torso=-42, cabeza_baja=12)})])
    al.pasos = 2
    ea = Encuadre(465, 1180, 0.86)
    alt = anim("translate", [0, 0.6, 0.85, 1.5], ["-170 0", "40 0", "40 0", "0 14"], dur, anim("rotate", [0, 0.7, 1.15], [f"0 {ea.x} {ea.y}", f"0 {ea.x} {ea.y}", f"-12 {ea.x} {ea.y}"], dur,
                                                       actor_svg(uid, 0, al, ea, dur)))
    bloqueo = Pose(brazo_a=((20, 20), (20, 50)), brazo_b=((70, 60), (90, 70)), mano_a="puno", mano_b="abierta",
                   pierna_a=((10, -16), (8, -24)), pierna_b=((10, 24), (8, 0)), torso=6)
    gd = Actor(GUARDIA.con(corpulencia=1.34, nombre="jefe"), POSES["decidido"], Vista(giro=-40), "determinacion", (-0.6, 0), luz=-1,
               claves=[(0.45, {}), (0.8, {"pose": bloqueo, "expresion": "furia"}), (2.0, {}), (2.6, {"pose": POSES["decidido"], "expresion": "desprecio"})])
    gd.pasos = 1
    tmp = actor_svg(uid, 1, gd, Encuadre(790, 1180, 0.98), dur)
    chispa = (f'<g transform="translate(560 720)">' + anim("scale", [0, 0.6, 0.76, 1.1], ["0", "0", "1.2", "0"], dur,
              p_("M 0 -120 L 26 -38 L 104 -62 L 52 4 L 112 58 L 30 48 L 8 130 L -28 46 L -104 70 L -56 2 L -108 -58 L -30 -36 Z", "#ffe27a", 9)) + "</g>")
    rnd = random.Random(16)
    cascotes = ""
    for i in range(16):
        x, t = rnd.uniform(60, 960), 0.55 + rnd.random() * 1.6
        k = rnd.uniform(0.6, 1.5)
        roca = p_(("M -34 -6 L -14 -34 L 8 -16 L 36 -22 L 24 14 L 34 30 L -4 24 L -30 34 L -20 8 Z", "M -28 -22 L 30 -30 L 16 0 L 26 24 L -34 14 Z", "M -10 -38 L 22 -6 L 8 34 L -22 10 Z")[i % 3], mezcla("#c9a890", "#7a5a64", rnd.random()), 6)
        cascotes += (f'<g transform="translate({f(x)} -80) scale({f(k)})">' + anim("translate", [0, t, t + 0.75], ["0 0", "0 0", f"0 {f(rnd.uniform(1180, 1350) / k)}"], dur, roca, ARRANCA) + "</g>")
    alarma = (f'<rect width="{W}" height="{H}" fill="#e02a2a" opacity="0">'
              + f'<animate attributeName="opacity" begin="1.6s" dur="0.7s" repeatCount="indefinite" values="0;0.2;0"/></rect>')
    sacude = anim("translate", [0, 0.65, 0.72, 0.8, 0.88, 0.96], ["0 0", "0 0", "18 -8", "-14 6", "8 -3", "0 0"], dur, alt + tmp + chispa)
    return Plano(uid, dur, esc.Capas(fondo, medio), actores=[(sacude, None)], delante=cascotes,
                 atmosfera=alarma + atm.humo(uid + "h", 200, 1240, "#c9b0a0", 7, 420, 2.6, 1.8) + atm.humo(uid + "i", 840, 1260, "#c9b0a0", 7, 380, 3.0, 1.8),
                 vineta=0.7, t_foto=1.35)


def S007():
    """Primerísimo de Al Mualim: barba, turbante y el ojo ciego; luego señala, severo."""
    uid, dur = "S007", DUR["S007"]
    fondo, medio = interior(uid, 1120, "#7a4a3a", "#ffb060")
    base = POSES["de_pie"].con(cabeza_baja=2)
    am = Actor(MUALIM, base, Vista(giro=-12), "neutral", (-0.2, 0.2), luz=-1, borde="#ffb060", parpadeos=(), claves=[
        (0.2, {}), (0.9, {"expresion": "determinacion", "mirada": (-0.3, 0.3), "pose": base.con(cabeza_baja=10)}),
        (1.8, {"expresion": "desprecio", "pose": base.con(cabeza_baja=14, cabeza_ladeo=-6)})])
    enc = encuadrar("primer", am.esqueleto(), x=512, ajuste=0.68, dy=340)
    cuerpo = zoom(actor_svg(uid, 0, am, enc, dur), 512, 720, [0, 0.4, dur], [0.92, 1.0, 1.1], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio), actores=[(cuerpo, None)],
                 atmosfera=atm.polvo(13, 30, "#ffd9a0", 300, 1300, 0.8),
                 rotulos=[rotulo("AL MUALIM", 300, 76, caja="#2a2633", t=0.25)], vineta=0.8, t_foto=2.2)


def S008():
    """Picado: Altaïr de rodillas pierde la espada y el rango; el maestro le tiende la hoja: una sola oportunidad."""
    uid, dur = "S008", DUR["S008"]
    fondo, medio = interior(uid, 660, "#a86a44")
    medio += p_("M 430 660 L 594 660 L 830 1600 H 194 Z", "#8a2430", 8) + p_("M 456 660 L 260 1600 M 568 660 L 764 1600", borde=10, color=ORO)
    rod = POSES["de_rodillas"].con(cabeza_baja=18, torso=10)
    al = Actor(ALTAIR.con(nombre="altair_sin"), rod, Vista(giro=50, picado=20), "tristeza", (0.4, 0.5), luz=1, claves=[
        (1.6, {}), (2.2, {"pose": rod.con(cabeza_baja=-10, torso=2), "expresion": "determinacion", "mirada": (0.7, -0.6)})])
    ea = Encuadre(285, 1190, 0.9)
    firme = POSES["de_pie"].con(cabeza_baja=14)
    ofrece = firme.con(brazo_a=((34, 44), (70, 70)), mano_a="abierta", cabeza_baja=12)
    am = Actor(MUALIM, firme, Vista(giro=-30, picado=12), "furia", (-0.6, 0.5), luz=-1, claves=[
        (1.4, {}), (1.9, {"pose": ofrece, "expresion": "determinacion"})])
    em = Encuadre(735, 1075, 0.92)
    ox, oy = em.punto(am.esqueleto().marca("mano_a"))
    hoja = (p_("M -15 0 L -15 -96 L 0 -132 L 15 -96 L 15 0 Z", "#e6ecf8", 6) + r(-34, -4, 68, 104, CUERO, 7, 16)
            + p_("M -34 26 H 34 M -34 62 H 34", borde=11, color=ACERO))
    ofrenda = atm.brillo(uid + "of", 0, -20, 120, 120, "#fff0b0", 0.8, parpadeo=1.2) + f'<g transform="rotate(-38)">{hoja}</g>'
    ofrenda = brota(ofrenda, ox - 16, oy - 34, 1.85, dur)
    # la espada se va de Altaïr a los pies del maestro
    esp = espada_suelta(0, 0, 0, 0.72)
    esp = anim("rotate", [0, 0.2, 1.1], ["20", "20", "-250"], dur, esp, SUAVE)
    esp = anim("translate", [0, 0.2, 0.7, 1.1], ["300 960", "300 960", "500 640", "640 1150"], dur, esp, SUAVE)
    rango = (p_("M 0 -74 L 64 -40 V 26 Q 46 70 0 92 Q -46 70 -64 26 V -40 Z", ORO, 9) + t_(0, 34, "★", 84, "#fff6d0", 8))
    grieta = aparece(p_("M -6 -80 L 14 -26 L -14 8 L 12 40 L -4 96", borde=13), 0.9, 0.08)
    medalla = anim("translate", [0, 1.1, 1.7], ["0 0", "0 0", "0 300"], dur, rango + grieta, ARRANCA)
    medalla = f'<g transform="translate(512 390)">{se_va(medalla, 1.45, 0.3)}</g>'
    return Plano(uid, dur, esc.Capas(fondo, medio), detras=sombra(285, 1196, 170) + sombra(735, 1082, 130),
                 actores=[(am, em), (al, ea)], delante=esp + medalla + ofrenda,
                 atmosfera=atm.polvo(15, 24, "#ffe0a0", 300, 1200, 0.6), vineta=0.65, t_foto=2.5)


def S009():
    """Mapa cenital de Tierra Santa: tres ciudades que se encienden con tres retratos cada una."""
    uid, dur = "S009", DUR["S009"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#5a3420") + atm.brillo(uid + "l", 512, 700, 700, 800, "#ffb050", 0.4)
    medio = pergamino(60, 200, 904, 1120)
    mar = ("M 84 224 H 300 C 250 330 300 420 236 520 C 180 620 236 700 190 800 C 140 920 190 1060 110 1180 L 84 1220 Z")
    medio += p_(mar, "#6ab0c0", 7)
    medio += "".join(p_(f"M {x} {y} q 16 -14 32 0 q 16 14 32 0", borde=6, color="#d8f0f4") for x, y in ((110, 300), (120, 700), (100, 880), (130, 450)))
    for x, y, s in ((760, 640, 1), (850, 700, 0.8), (420, 300, 0.7), (850, 1100, 0.9), (330, 1110, 0.7), (620, 560, 0.6)):
        medio += (f'<g transform="translate({x} {y}) scale({s})">' + p_("M -60 30 L -10 -44 L 10 -16 L 30 -36 L 66 30 Z", "#c49a5e", 6) + "</g>")

    def ciudad():
        return (r(-52, -30, 104, 44, "#e8c48a", 6) + almenas(-62, -44, 34, 58, "#d9a466", 5, 14) + almenas(28, -44, 34, 58, "#d9a466", 5, 14)
                + p_("M -26 -30 C -30 -76 30 -76 26 -30 Z", "#3a9a8a", 6) + p_("M -12 14 v -20 q 12 -18 24 0 v 20 Z", "#4a2a2a", 4))

    cx_ = {"DAMASCO": (650, 440), "ACRE": (330, 690), "JERUSALÉN": (600, 990)}
    camino = f"M 650 440 Q 420 500 330 690 Q 380 890 600 990"
    medio += (f'<path d="{camino}" fill="none" stroke="{ROJO}" stroke-width="12" stroke-linecap="round" stroke-dasharray="26 22">'
              f'<animate attributeName="stroke-dashoffset" dur="1.2s" repeatCount="indefinite" values="96;0"/></path>')
    for i, (nombre, (x, y)) in enumerate(cx_.items()):
        t = (1.6, 2.45, 3.2)[i]
        medio += f'<g transform="translate({x} {y})">{ciudad()}</g>'
        marca = ondas(0, -20, 40, 130, dur, ROJO, 2, 1.4, 9) + ciudad() + t_(0, 68, nombre, 54, "#ffffff", 14)
        medio += brota(marca, x, y, t, dur)
        for j, (dx, dy) in enumerate(((-126, -100), (0, -148), (126, -100))):
            medio += brota(retrato(OBJETIVOS[i * 3 + j], 0, 0, 96, f"{uid}r{i}{j}"), x + dx, y + dy, t + 0.14 + j * 0.1, dur)
    medio += brota(circulo(0, 0, 84, ROJO, 10) + t_(0, 40, "9", 118, "#ffffff", 14), 815, 850, 0.25, dur)
    return Plano(uid, dur, esc.Capas(fondo, zoom(medio, 512, 700, [0, 0.6, dur], [1.12, 1.0, 1.04], dur, SUAVE)),
                 atmosfera=atm.polvo(17, 20, "#fff0c0", 250, 1200, 0.5), camara=0, vineta=0.55, t_foto=4.3)


def S010():
    """General en el zoco de Damasco: Altaïr avanza entre la gente hacia su objetivo."""
    uid, dur = "S010", DUR["S010"]
    fondo, medio = damasco(uid, 840)
    merc = Actor(OBJETIVOS[0], POSES["hablar"], Vista(giro=-18), "feliz", (-0.4, 0), claves=[
        (1.6, {}), (2.1, {"expresion": "miedo", "mirada": (-0.9, 0.2), "pose": POSES["hablar"].con(cabeza_giro=-24)})])
    medio += sombra(720, 912, 66) + actor_svg(uid, 1, merc, Encuadre(720, 910, 0.38), dur)
    marca = p_("M -34 -60 H 34 L 0 0 Z", ROJO, 8)
    medio += brota(f'<g>{ciclo("translate", ["0 0", "0 -18", "0 0"], 0.8)}{marca}</g>', 720, 604, 0.5, dur)
    medio += gente(31, 870, 4, 0.42, "#a87a5a", 470, 660)
    anda = POSES["caminar"].con(cabeza_baja=12)
    paso2 = anda.con(brazo_a=anda.brazo_b, brazo_b=anda.brazo_a, pierna_a=anda.pierna_b, pierna_b=anda.pierna_a)
    al = Actor(ALTAIR, anda, Vista(giro=30), "determinacion", (0.7, 0), luz=1, borde="#ffb050", parpadeos=(), claves=[
        (0.45, {"pose": paso2}), (0.9, {"pose": anda}), (1.35, {"pose": paso2}), (1.8, {"pose": anda}), (2.25, {"pose": paso2}),
        (2.7, {"pose": anda})])
    al.pasos = 1
    merc.pasos = 1
    ea = Encuadre(330, 1190, 0.9)
    cam = anim("translate", [0, dur], ["-90 14", "46 -6"], dur, sombra(330, 1196, 130) + actor_svg(uid, 0, al, ea, dur), "0.3 0.2 0.7 0.8")
    frente = gente(32, 1180, 3, 1.0, "#6a3a3a", 700, 1110) + gente(33, 1320, 2, 1.25, "#4a2a3a", -80, 200)
    tablero = pergamino(718, 240, 196, 214)
    for i in range(9):
        x, y = 762 + (i % 3) * 54, 290 + (i // 3) * 58
        tablero += retrato(OBJETIVOS[i], x, y, 40, f"{uid}t{i}")
    tablero += tachon(762, 290, 52, 1.2, dur) + tachon(816, 290, 52, 2.2, dur)
    return Plano(uid, dur, esc.Capas(fondo, medio), actores=[(cam, None)], delante=frente + brota(f'<g transform="translate(-816 -347)">{tablero}</g>', 816, 347, 0.2, dur),
                 atmosfera=atm.polvo(19, 30, "#ffe0a0", 300, 1200, 0.7), vineta=0.55, t_foto=2.45)


def S011():
    """Pantalla en tres franjas: tres objetivos distintos murmuran lo mismo, la esfera."""
    uid, dur = "S011", DUR["S011"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#241430")
    medio = ""
    hombres = ((OBJETIVOS[0], "#8a4a6a", -1), (OBJETIVOS[1], "#2f5a6a", 1), (OBJETIVOS[2], "#8a5a2a", -1))
    for i, (p, col, lado) in enumerate(hombres):
        y = 220 + i * 328
        t = 0.1 + i * 0.3
        clip = f'<clipPath id="{uid}f{i}"><rect x="60" y="{y}" width="904" height="308" rx="20"/></clipPath>'
        x = 290 if lado < 0 else 734
        base = POSES["de_pie"].con(cabeza_ladeo=-8 * lado)
        a = Actor(p, base, Vista(giro=-26 * lado), "dolor", (0.5 * -lado, 0), parpadeos=(), fase=i, claves=[
            (t + 0.4, {}), (t + 0.62, {"expresion": "sorpresa"}), (t + 0.85, {"expresion": "dolor"}),
            (t + 1.1, {"expresion": "sorpresa"}), (t + 1.35, {"expresion": "tristeza", "pose": base.con(cabeza_baja=10, cabeza_ladeo=-12 * lado)})])
        esq = a.esqueleto()
        cab = esq.marca("cabeza")
        s = 0.92
        enc = Encuadre(x - cab[0] * s, y + 170 - cab[1] * s, s)
        cara_ = actor_svg(uid, i, a, enc, dur)
        gx = 1024 - x
        globo = (p_(f"M -170 -20 C -170 -130 170 -130 170 -20 C 170 70 80 96 0 88 L {92 * lado} 128 L {88 * lado} 66 C {150 * lado} 50 -170 90 -170 -20 Z", "#f7f0dc", 9)
                 + esfera(f"{uid}e{i}", -50, -20, 54, dur, False) + t_(80, 8, "…", 96))
        franja = (clip + r(60, y, 904, 308, col, 0, 20) + f'<g clip-path="url(#{uid}f{i})">' + rayos(x, y + 160, "#ffffff", 0.08, 10, 14, dur)
                  + cara_ + "</g>" + r(60, y, 904, 308, "none", 10, 20) + brota(globo, gx, y + 165, t + 0.35, dur))
        medio += anim("translate", [0, t, t + 0.35], [f"{lado * 1100} 0", f"{lado * 1100} 0", "0 0"], dur, franja)
    return Plano(uid, dur, esc.Capas(fondo, medio), delante=pluma(512, 200, 0.5, dur, 0.9, 800),
                 atmosfera=atm.polvo(21, 22, "#fff0c0", 250, 1200, 0.6), camara=0, vineta=0.5, t_foto=2.4)


def S012():
    """Medio: la sombra coronada del «tirano» se disuelve; queda un hombre que ofrece la esfera."""
    uid, dur = "S012", DUR["S012"]
    fondo, medio = damasco(uid, 960, True)
    p = OBJETIVOS[2]
    tirano = figura(p, POSES["brazos_cruzados"], 512, 1700, 2.1, uid + "t", 0, "furia", respira=False)
    corona = p_("M 392 300 L 374 170 L 448 238 L 512 130 L 576 238 L 650 170 L 632 300 Z", ORO, 10)
    sombra_t = tinte(tirano, uid + "s", "#1a0a1e", 0.85, 0.96) + aparece(corona, 0.05, 0.1)
    sombra_t = se_va(sombra_t, 1.15, 0.6)
    base = POSES["de_pie"].con(cabeza_baja=6)
    ofrece = base.con(brazo_b=((26, 40), (8, 104)), mano_b="abierta", cabeza_ladeo=7)
    a = Actor(p, base, Vista(giro=-10), "tristeza", (0, 0.2), luz=1, borde="#ffb050", claves=[
        (1.3, {}), (2.0, {"pose": ofrece, "mirada": (0.7, 0.3), "expresion": "neutral"}), (2.8, {"expresion": "determinacion"})])
    enc = encuadrar("medio", a.esqueleto(), x=450, ajuste=0.84, dy=250)
    mx, my = enc.punto(a.esqueleto().marca("mano_b"))
    bola = brota(esfera(uid, 0, 0, 62, dur), mx + 10, my - 74, 1.9, dur)
    cuerpo = zoom(actor_svg(uid, 0, a, enc, dur), 512, 900, [0, dur], [0.97, 1.06], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio + sombra_t), actores=[(cuerpo, None)], delante=bola + pluma(830, 300, 0.2, dur, 0.9, 700),
                 atmosfera=atm.polvo(23, 24, "#ffd9a0", 300, 1200, 0.6), vineta=0.75, t_foto=2.6)


def S013():
    """Gran general picado: la esfera sobre la plaza; hilos de oro y todos quietos, con los ojos encendidos."""
    uid, dur = "S013", DUR["S013"]
    fondo = cielo(uid, 800, [(0, "#3a2a6a"), (0.6, "#d9643a"), (1, "#ffd98a")]) + azoteas(41, 700, 90, 220, 0.3)
    medio = r(esc.X0, 690, esc.X1 - esc.X0, 900, "#d9a466", 7)
    for k in range(1, 6):
        medio += f'<ellipse cx="512" cy="960" rx="{k * 130}" ry="{k * 62}" fill="none" stroke="#b07a44" stroke-width="7"/>'
    bx, by = 512, 440
    personas = [(196, 800), (512, 785), (828, 800), (150, 960), (874, 960), (250, 1130), (512, 1160), (774, 1130)]
    gentes, hilos, ojos = gente(43, 930, 4, 0.34, "#a87a5a", 260, 764), "", ""
    calma = POSES["de_pie"].con(cabeza_baja=-10)
    peleas = [POSES["punetazo"], POSES["empujon"], POSES["manos_cabeza"], POSES["senalar"]]
    for i, (x, y) in enumerate(personas):
        base = OBJETIVOS[i % 9]
        p = base.con(nombre=f"c{i}", accesorios=tuple(a for a in base.accesorios if a != "yelmo") or ("solideo",))
        s = 0.25 + (y - 780) / 2300
        giro = 35 if x < 500 else -35
        t = 0.8 + abs(x - 512) / 500
        pelea = figura(p, peleas[i % 4], x, y, s, f"{uid}p{i}", giro, "furia" if i % 3 else "miedo", respira=False)
        quietos = figura(p, calma, x, y, s, f"{uid}q{i}", giro, "feliz", mirada=(0, -0.9))
        gentes += sombra(x, y + 4, 140 * s) + se_va(pelea, t + 0.25, 0.2) + aparece(quietos, t + 0.2, 0.2)
        cab = y - 610 * s
        largo = math.hypot(x - bx, cab - by) + 4
        hilos += (f'<path d="M {bx} {by} Q {f((x + bx) / 2)} {f(by + 20)} {x} {f(cab)}" fill="none" stroke="#ffe27a" stroke-width="5" '
                  f'stroke-dasharray="{f(largo + 90)}" stroke-dashoffset="{f(largo + 90)}" opacity="0.85">'
                  f'<animate attributeName="stroke-dashoffset" begin="{f(t - 0.2)}s" dur="0.5s" fill="freeze" values="{f(largo + 90)};0"/></path>')
        halo = (f'<ellipse cx="0" cy="0" rx="{f(120 * s)}" ry="{f(34 * s)}" fill="none" stroke="#ffe27a" stroke-width="8"/>')
        ojos += brota(halo, x, cab - 70 * s, t + 0.35, dur)
    esf = esfera(uid, bx, by, 100, dur) + ondas(bx, by, 110, 620, dur, "#ffe27a", 3, 1.8, 9)
    esf = anim("translate", [0, 1.0], ["0 -90", "0 0"], dur, esf)
    return Plano(uid, dur, esc.Capas(fondo, medio), actores=[(gentes, None)], delante=hilos + ojos + esf,
                 atmosfera=destello(1.5, "#ffe27a", 0.3) + atm.polvo(25, 30, "#ffe27a", 300, 1200, 0.8),
                 vineta=0.6, t_foto=2.9)


def S014():
    """Contrapicado: Robert de Sablé en el puerto de Acre, ante las naves cruzadas."""
    uid, dur = "S014", DUR["S014"]
    fondo = cielo(uid, 940, None, (860, 660), "#ffd9a0", 9)
    medio = r(esc.X0, 930, esc.X1 - esc.X0, 800, "#3a6a80", 6)
    for i in range(30):
        x, y = random.Random(i).uniform(-60, 1040), 950 + (i * 29) % 260
        medio += p_(f"M {f(x)} {y} q 22 -10 44 0", borde=6, color="#f6c890", op=0.7)

    def nave(x, y, s, fase):
        g = (p_("M -170 0 C -150 80 130 90 190 -10 L 150 -10 L 140 -44 L 90 -44 L 84 -12 L -170 0 Z", MADERA, 7)
             + p_("M -10 -12 V -350", borde=13) + p_("M -130 -310 H 120", borde=12)
             + p_("M -124 -304 Q -30 -250 -110 -90 Q 0 -120 112 -92 Q 160 -210 112 -304 Z", BLANCO, 7)
             + p_("M -10 -270 V -130 M -68 -212 H 50", borde=28, color=ROJO))
        return f'<g transform="translate({x} {y}) scale({s})"><g>{ciclo("rotate", ["-2", "2.5", "-2"], 3.0, fase)}{g}</g></g>'

    medio += nave(170, 990, 0.95, 0.2) + nave(880, 960, 0.75, 1.6) + torre(-60, 940, 130, 330) + torre(980, 940, 120, 260)
    base = POSES["decidido"].con(pierna_a=((14, 0), (10, 0)), pierna_b=((14, 0), (10, 0)))
    pie = base.con(brazo_b=((20, 30), (-12, 60)), mano_b="puno", cabeza_baja=12)
    rb = Actor(ROBERT, base, Vista(giro=-14, picado=-12), "determinacion", (-0.2, 0.3), luz=1, borde="#ffc060", claves=[
        (0.4, {}), (1.2, {"pose": pie, "expresion": "desprecio", "mirada": (0, 0.4)}), (2.6, {}), (3.3, {"expresion": "furia", "pose": pie.con(cabeza_baja=16)})])
    enc = encuadrar("contrapicado", rb.esqueleto(), x=512, ajuste=0.76, dy=300)
    cuerpo = anim("translate", [0, 0.7], ["0 110", "0 0"], dur, actor_svg(uid, 0, rb, enc, dur))
    cuerpo = zoom(cuerpo, 512, 800, [0, dur], [0.95, 1.06], dur, "0.3 0.1 0.6 1")
    frente = estandarte(52, 560, 420, BLANCO, 0.5, "cruz") + estandarte(882, 590, 400, BLANCO, 1.8, "cruz")
    return Plano(uid, dur, esc.Capas(fondo, medio + frente), actores=[(cuerpo, None)],
                 atmosfera=atm.polvo(27, 24, "#ffd9a0", 300, 1200, 0.6),
                 rotulos=[rotulo("ROBERT DE SABLÉ", 300, 70, caja=ROJO, t=0.6)], vineta=0.65, t_foto=2.4)


def S015():
    """Robert, vencido, susurra; detrás se ilumina el décimo marco: es Al Mualim."""
    uid, dur = "S015", DUR["S015"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#2a1a30") + atm.brillo(uid + "a", 512, 1000, 600, 600, "#d9643a", 0.55)
    medio = pergamino(560, 222, 356, 388)
    for i in range(9):
        x, y = 640 + (i % 3) * 98, 310 + (i // 3) * 106
        medio += retrato(OBJETIVOS[i], x, y, 76, f"{uid}t{i}") + tachon(x, y, 90, -0.5, dur)
    # el décimo: un marco en sombra que se da la vuelta
    oculto = (r(-140, -140, 280, 280, ORO, 8, 10) + r(-124, -124, 248, 248, "#140c1c", 6) + t_(0, 58, "?", 170, "#f0b93c"))
    visto = retrato(MUALIM, 0, 0, 260, uid + "am", "#8a1c28", "desprecio")
    marco = (anim("scale", [0, 2.5, 2.7], ["1 1", "1 1", "0.02 1"], dur, se_va(oculto, 2.68, 0.04), SUAVE)
             + anim("scale", [0, 2.7, 2.95], ["0.02 1", "0.02 1", "1 1"], dur, aparece(visto, 2.7, 0.03)))
    decimo = f'<g transform="translate(300 420)">' + aparece(ondas(0, 0, 150, 300, dur, "#ff5a3a", 2, 1.2, 8), 1.5) + brota(marco, 0, 0, 1.5, dur) + "</g>"
    placa = r(-170, -40, 340, 80, ROJO, 8, 12) + t_(0, 17, "EL DÉCIMO", 46, "#ffffff", 9)
    decimo += brota(placa, 300, 596, 2.95, dur)
    caido = Pose(brazo_a=((20, 40), (-40, 90)), brazo_b=((14, 10), (10, 30)), mano_a="puno", cabeza_ladeo=16, cabeza_baja=2)
    rb = Actor(ROBERT, caido, Vista(giro=34), "dolor", (0.6, -0.1), luz=-1, parpadeos=(), claves=[
        (0.3, {}), (0.7, {"expresion": "tristeza"}), (1.05, {"expresion": "sorpresa"}), (1.4, {"expresion": "dolor"}),
        (1.75, {"expresion": "sorpresa"}), (2.1, {"expresion": "tristeza", "pose": caido.con(cabeza_baja=8, cabeza_ladeo=22)}),
        (3.3, {"expresion": "dolor", "pose": caido.con(cabeza_baja=22, cabeza_ladeo=30), "mirada": (0, 0.5)})])
    er = encuadrar("primer", rb.esqueleto(), x=300, ajuste=0.6, dy=580)
    ab = POSES["de_pie"].con(cabeza_baja=14, cabeza_ladeo=-10, torso=8)
    al = Actor(ALTAIR, ab, Vista(giro=-38), "determinacion", (-0.7, 0.3), luz=1, borde="#ffb050", claves=[
        (2.7, {}), (3.1, {"expresion": "sorpresa", "mirada": (-0.4, -0.7), "pose": ab.con(cabeza_baja=-4, torso=0)})])
    ea = encuadrar("primer", al.esqueleto(), x=770, ajuste=0.52, dy=520)
    return Plano(uid, dur, esc.Capas(fondo, medio), actores=[(rb, er), (al, ea)],
                 delante=decimo + pluma(520, 640, 0.3, dur, 0.8, 520) + destello(2.72, "#ff6a3a", 0.45),
                 atmosfera=atm.polvo(29, 26, "#ffd9a0", 300, 1200, 0.6),
                 vineta=0.8, t_foto=3.9)


def S016():
    """Primer plano contrapicado: Al Mualim acuna la esfera, iluminado desde abajo."""
    uid, dur = "S016", DUR["S016"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#1c1028") + rayos(512, 920, "#f0b93c", 0.2, 12, 24, dur)
    base = POSES["de_pie"].con(brazo_a=((14, 30), (-28, 104)), brazo_b=((14, 30), (-28, 104)), mano_a="abierta",
                               mano_b="abierta", cabeza_baja=12)
    am = Actor(MUALIM, base, Vista(giro=8, picado=-12), "desprecio", (0, 0.7), luz=1, borde="#ffd25a", claves=[
        (0.2, {}), (0.9, {"expresion": "feliz", "pose": base.con(cabeza_baja=18)}),
        (1.9, {"mirada": (0, 0), "expresion": "desprecio", "pose": base.con(cabeza_baja=8, cabeza_ladeo=8)})])
    enc = encuadrar("medio", am.esqueleto(), x=512, ajuste=1.0, dy=110)
    a = enc.punto(am.esqueleto().marca("mano_a"))
    b = enc.punto(am.esqueleto().marca("mano_b"))
    ex, ey = (a[0] + b[0]) / 2, min(1110, (a[1] + b[1]) / 2 + 70)
    bola = zoom(esfera(uid, ex, ey, 98, dur), ex, ey, [0, 0.5, dur], [0.7, 1.0, 1.14], dur)
    cuerpo = zoom(actor_svg(uid, 0, am, enc, dur), 512, 800, [0, dur], [1.0, 1.09], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo), actores=[(cuerpo, None)], delante=bola,
                 atmosfera=atm.polvo(31, 44, "#ffd25a", 300, 1300, 0.9) + atm.humo(uid + "h", 140, 1400, "#6a2a5a", 7, 700, 3.2, 2.0)
                 + atm.humo(uid + "i", 890, 1400, "#6a2a5a", 7, 700, 2.8, 2.0), vineta=0.85, t_foto=2.3)


def S017():
    """Los rivales del tablero se apagan uno tras otro bajo la luz de la esfera y la sombra del maestro."""
    uid, dur = "S017", DUR["S017"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#33182a") + atm.brillo(uid + "a", 512, 380, 600, 500, "#ffd25a", 0.55)
    maestro = figura(MUALIM, POSES["de_pie"].con(brazo_a=((40, 30), (30, 100)), brazo_b=((40, 30), (30, 100)), mano_a="abierta",
                                                 mano_b="abierta", cabeza_baja=14), 512, 1070, 1.15, uid + "m", 0, "desprecio",
                     mirada=(0, 0.6))
    medio = anim("translate", [0, 0.9], ["0 90", "0 0"], dur, maestro) + pergamino(180, 660, 664, 560)
    for i in range(9):
        x, y = 312 + (i % 3) * 200, 772 + (i // 3) * 170
        t = 0.35 + i * 0.2
        cara_ = retrato(OBJETIVOS[i], x, y, 134, f"{uid}r{i}")
        gris = aparece(r(x - 70, y - 70, 140, 140, "#1c1024"), t + 0.14, 0.3, 0.7)
        medio += cara_ + gris + tachon(x, y, 150, t, dur)
        rayo = (f'<path d="M 512 590 L {x} {y}" stroke="#fff0a8" stroke-width="12" stroke-linecap="round" fill="none" opacity="0">'
                f'<animate attributeName="opacity" begin="{f(t - 0.12)}s" dur="0.3s" values="0;1;0"/></path>')
        medio += rayo
    bola = esfera(uid, 512, 590, 82, dur) + ondas(512, 590, 90, 320, dur, "#ffe27a", 2, 1.3)
    return Plano(uid, dur, esc.Capas(fondo, medio), delante=anim("translate", [0, 0.5], ["0 -120", "0 0"], dur, bola),
                 atmosfera=atm.polvo(33, 30, "#ffd25a", 250, 1200, 0.7), camara=0, vineta=0.75, t_foto=2.7)


def _jardin(uid, hz=860):
    fondo = cielo(uid, hz, [(0, "#3a2a5a"), (0.5, "#c9543a"), (1, "#ffc46a")], (170, 640))
    fondo += montes(hz - 90, "#8a4a4a", 4, 180, 0)
    medio = almenas(-60, hz - 190, 1140, 200, "#d9a466", 7, 70)
    for x, h_ in ((120, 380), (905, 400), (300, 250), (724, 250)):
        medio += (p_(f"M {x} {hz + 20} C {x - 66} {hz - h_ * 0.3} {x - 34} {hz - h_ * 0.8} {x} {hz - h_} "
                     f"C {x + 34} {hz - h_ * 0.8} {x + 66} {hz - h_ * 0.3} {x} {hz + 20} Z", "#2f5a3a", 7))
    medio += palmera(30, hz + 40, 420, 0.4) + palmera(985, hz + 30, 380, 1.3)
    medio += r(esc.X0, hz, esc.X1 - esc.X0, H - hz + 200, "#6a8a4a", 7)
    medio += p_(f"M 440 {hz} H 584 L 820 {H + 100} H 204 Z", "#e8c48a", 7)
    for x in (110, 214, 820, 930, 60, 960):
        y = hz + 60 + (x * 7) % 220
        medio += p_(f"M {x - 40} {y} q 40 -50 80 0 Z", "#3f6a3a", 6) + circulo(x - 10, y - 24, 9, "#e8603a", 3) + circulo(x + 16, y - 16, 9, "#f4efe2", 3)
    return fondo, medio


def S018():
    """Sobre el hombro: Altaïr desenvaina ante su maestro, que alza la esfera en el jardín."""
    uid, dur = "S018", DUR["S018"]
    fondo, medio = _jardin(uid, 820)
    base = POSES["de_pie"]
    alza = base.con(brazo_b=((30, 36), (150, 30)), mano_b="abierta", cabeza_baja=8)
    am = Actor(MUALIM, base.con(brazo_b=((14, 30), (-20, 100)), mano_b="abierta"), Vista(giro=-14), "neutral", (-0.3, 0),
               luz=1, borde="#ffd25a", claves=[(1.1, {}), (1.8, {"pose": alza, "expresion": "desprecio"}), (2.4, {"expresion": "feliz"})])
    em = Encuadre(620, 1150, 0.8)
    ts, pos = [], []
    for t, est in am.estados():
        e_ = am.esqueleto(est)
        q = em.punto(e_.marca("mano_b"))
        ts.append(t)
        pos.append(f"{f(q[0] + 6)} {f(q[1] - 58)}")
    bola = anim("translate", ts, pos, dur, esfera(uid, 0, 0, 52, dur), SUAVE)
    empuna = base.con(brazo_a=((30, 20), (80, 40)), brazo_b=((30, 20), (80, 40)), mano_a="puno", mano_b="puno")
    al = Actor(ALTAIR.con(nombre="altair_sin"), empuna, Vista(giro=146), "determinacion", penumbra=0.14, luz=-1, parpadeos=())
    ee = Encuadre(215, 1760, 1.5)
    hx, hy = max((ee.punto(al.esqueleto().marca(m)) for m in ("mano_a", "mano_b")), key=lambda q: q[0])
    hombro = actor_svg(uid, 1, al, ee, dur)
    hombro = anim("translate", [0, 0.8, dur], ["-220 60", "0 0", "26 -4"], dur, hombro, SUAVE)
    mano = anim("translate", [0, 0.5, 1.0], ["0 420", "0 420", "0 0"], dur, espada_suelta(hx, hy, 34, 0.95))
    mano = anim("translate", [0, 0.8, dur], ["-220 60", "0 0", "26 -4"], dur, mano, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio), detras=sombra(620, 1156, 140),
                 actores=[(am, em)], delante=bola + mano + hombro,
                 atmosfera=atm.polvo(35, 26, "#ffe0a0", 300, 1200, 0.7) + aguila(uid, 90, 320, 0.4, dur, 500, 40),
                 vineta=0.65, t_foto=2.6)


def S019():
    """Picado: copias fantasmales del maestro brotan alrededor de Altaïr y lo rodean."""
    uid, dur = "S019", DUR["S019"]
    fondo, medio = _jardin(uid, 640)
    velo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#2a1a5a", op=0.5)
    pose = POSES["senalar"].con(cabeza_baja=8)
    copias, delante_c = "", ""
    sitios = [(512, 760, 0.5, 0, 0.15), (230, 840, 0.55, 35, 0.4), (794, 840, 0.55, -35, 0.6),
              (200, 1070, 0.64, 45, 0.85), (824, 1070, 0.64, -45, 1.05)]
    for i, (x, y, s, giro, t) in enumerate(sitios):
        base = pose if giro >= 0 else pose.espejo()
        a = Actor(MUALIM, base, Vista(giro=giro, picado=16), "feliz" if i % 2 else "desprecio", (0, 0.4), fase=i * 0.5, parpadeos=())
        g = tinte(actor_svg(uid, i + 1, a, Encuadre(0, 0, s), dur), f"{uid}f{i}", "#7ae0ff", 0.74, 0.55)
        flota = f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 1.4, i * 0.3)}{g}</g>'
        halo = atm.brillo(f"{uid}h{i}", 0, -370 * s, 170 * s, 400 * s, "#7ae0ff", 0.5)
        copias += brota(halo + flota, x, y, t, dur)
    al = Actor(ALTAIR, POSES["decidido"], Vista(giro=-8, picado=18), "determinacion", (0, 0), luz=1, borde="#7ae0ff", claves=[
        (0.6, {}), (1.0, {"mirada": (-0.9, 0), "pose": POSES["decidido"].con(cabeza_giro=-26), "expresion": "sorpresa"}),
        (1.6, {"mirada": (0.9, 0), "pose": POSES["decidido"].con(cabeza_giro=26)}),
        (2.3, {"mirada": (0, 0), "pose": POSES["decidido"].con(cabeza_baja=10), "expresion": "furia"})])
    ea = Encuadre(512, 1190, 0.76)
    return Plano(uid, dur, esc.Capas(fondo, medio + velo), detras=copias, actores=[(sombra(512, 1194, 130) + actor_svg(uid, 0, al, ea, dur), None)],
                 atmosfera=atm.niebla(uid, 6, 1100, "#7ae0ff", 0.22, 5) + atm.polvo(37, 30, "#bff0ff", 300, 1200, 0.8),
                 vineta=0.75, t_foto=2.4)


def S020():
    """Destello de la hoja: el maestro cae; Altaïr levanta la esfera y de ella brota el mapa."""
    uid, dur = "S020", DUR["S020"]
    fondo, medio = _jardin(uid, 900)
    noche = aparece(r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#140c30"), 2.2, 0.9, 0.7)
    base = POSES["decidido"]
    ataca = Pose(brazo_a=((20, 10), (10, 30)), brazo_b=((62, 70), (86, 80)), mano_a="puno", mano_b="puno",
                 pierna_a=((8, -30), (6, -48)), pierna_b=((8, 40), (6, 4)), torso=18)
    sube = base.con(brazo_b=((74, 20), (112, 20)), mano_b="abierta", cabeza_baja=-10)
    al = Actor(ALTAIR, base, Vista(giro=28), "furia", (0.5, 0), luz=1, borde="#ffd25a", claves=[
        (0.15, {}), (0.5, {"pose": ataca}), (1.3, {}), (1.9, {"pose": base, "expresion": "determinacion"}),
        (2.5, {"pose": sube, "expresion": "sorpresa", "mirada": (0.3, -0.8)})])
    al.pasos = 2
    ea = Encuadre(330, 1190, 0.82)
    alt = anim("translate", [0, 0.15, 0.5, 1.4, 2.0], ["-60 0", "-60 0", "150 0", "150 0", "20 0"], dur, actor_svg(uid, 0, al, ea, dur))
    am = Actor(MUALIM, POSES["de_pie"], Vista(giro=-28), "desprecio", (-0.5, 0), claves=[
        (0.45, {}), (0.75, {"expresion": "sorpresa", "pose": POSES["manos_arriba"]}),
        (1.4, {"expresion": "dolor", "pose": POSES["caido"]})])
    am.pasos = 2
    maestro = actor_svg(uid, 1, am, Encuadre(0, 0, 0.76), dur)
    cae = anim("rotate", [0, 0.8, 1.5], ["0", "0", "78"], dur, maestro, ARRANCA)
    cae = f'<g transform="translate(730 1180)">{se_va(anim("translate", [0, 0.8, 1.5], ["0 0", "0 0", "120 26"], dur, cae), 1.7, 0.5)}</g>'
    corte = (f'<path d="M 540 620 Q 720 700 800 940" fill="none" stroke="#ffffff" stroke-width="30" stroke-linecap="round" opacity="0">'
             f'<animate attributeName="opacity" begin="0.45s" dur="0.4s" values="0;1;0"/></path>')
    esq = al.esqueleto()
    mx, my = ea.punto(esq.marca("mano_b"))
    mx += 30
    my -= 56
    bola = anim("translate", [0, 0.8, 1.45, 2.0, 2.55], ["830 800", "830 800", "760 1100", "660 1100", f"{f(mx)} {f(my)}"], dur,
                esfera(uid, 0, 0, 58, dur), SUAVE)
    haz = aparece(f'<path d="M {f(mx)} {f(my)} L 300 430 L 760 430 Z" fill="#ffe27a" opacity="0.3"/>', 2.8, 0.4)
    mapa = zoom(mapa_mundo(uid, 545, 405, 190, dur, 3.0, 9), mx, my, [0, 2.8, 3.5], [0.02, 0.02, 1.0], dur)
    mapa = aparece(mapa, 2.8, 0.2)
    return Plano(uid, dur, esc.Capas(fondo, medio + noche), detras=sombra(330, 1196, 130), actores=[(cae, None), (alt, None)],
                 delante=corte + haz + mapa + bola + pluma(690, 560, 0.7, dur, 0.9, 540),
                 atmosfera=destello(0.5, "#ffffff", 0.75) + atm.polvo(39, 34, "#ffe27a", 300, 1200, 0.8), vineta=0.65, t_foto=4.5)


def S021():
    """Gran general: el mapa del mundo se abre sobre Masyaf; Altaïr, pequeño, mira al espectador."""
    uid, dur = "S021", DUR["S021"]
    fondo = cielo(uid, 1180, [(0, "#0c0a26"), (0.55, "#2a1a50"), (1, "#c9683e")])
    rnd = random.Random(5)
    for _ in range(60):
        fondo += circulo(rnd.uniform(0, W), rnd.uniform(0, 800), rnd.uniform(1.5, 3.5), "#fff6dc", 0, 0.8)
    medio = montes(1070, "#3a2244", 8, 150, 6) + almenas(-60, 1100, 1140, 500, "#5a3444", 7, 80)
    haz = f'<path d="M 512 1010 L 160 600 H 864 Z" fill="#ffe27a" opacity="0.2"/>'
    mapa = mapa_mundo(uid, 512, 610, 350, dur, 0.1, 14)
    mapa = zoom(mapa, 512, 610, [0, 0.9, dur], [0.72, 1.0, 1.04], dur)
    base = POSES["de_pie"].con(brazo_b=((20, 34), (4, 100)), mano_b="abierta", cabeza_baja=-10)
    al = Actor(ALTAIR, base, Vista(giro=14), "sorpresa", (0, -0.8), luz=1, borde="#ffd25a", claves=[
        (1.7, {}), (2.4, {"pose": base.con(cabeza_baja=4), "mirada": (0, 0), "expresion": "determinacion"}),
        (3.4, {"pose": base.con(cabeza_baja=10, cabeza_ladeo=-7)})])
    ea = Encuadre(490, 1330, 0.66)
    esq = al.esqueleto()
    mx, my = ea.punto(esq.marca("mano_b"))
    bola = esfera(uid + "b", mx + 8, my - 36, 34, dur)
    return Plano(uid, dur, esc.Capas(fondo, medio + haz + mapa), actores=[(al, ea)], delante=bola,
                 atmosfera=atm.polvo(41, 40, "#ffe27a", 250, 1200, 0.85),
                 rotulos=[rotulo("¿Y TÚ?", 300, 92, caja=ROJO, t=1.8)], vineta=0.65, t_foto=3.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ================================================================ hojas de reparto

HOJAS = ("altair", "almualim", "robert", "objetivos")


def hoja_personaje(nombre):
    suelo = 1270

    def una(p, x, s, uid, giro=8, expr="determinacion", pose=POSES["de_pie"]):
        return sombra(x, suelo + 10, 170 * s, 0.2) + figura(p, pose, x, suelo, s, uid, giro, expr)

    if nombre == "altair":
        cuerpo = una(ALTAIR, 512, 1.22, "hal", 10)
    elif nombre == "almualim":
        cuerpo = una(MUALIM, 512, 1.2, "ham", -10, "neutral")
    elif nombre == "robert":
        cuerpo = una(ROBERT, 512, 1.18, "hro", 10, "desprecio", POSES["decidido"])
    else:
        cuerpo = (una(OBJETIVOS[0], 242, 0.78, "h0", 14, "feliz") + una(OBJETIVOS[1], 530, 0.82, "h1", 0, "neutral")
                  + una(OBJETIVOS[2], 800, 0.8, "h2", -14, "desprecio"))
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#f1e8d8"/>{cuerpo}</svg>')


def aligerar(svg):
    """Las coordenadas de los trazados, a enteros: no se nota y el SVG pesa bastante menos."""
    def entero(m):
        return re.sub(r"-?\d+\.\d+", lambda n: str(round(float(n.group()))), m.group())

    return re.sub(r'(?: d="[^"]*"| values="M [^"]*")', entero, svg)


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
    desconocidos = [a for a in argv if a not in PLANOS and a not in HOJAS and a != "hoja"]
    if desconocidos:
        raise SystemExit(f"no conozco: {' '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for k in planos:
            plano = PLANOS[k]()
            svg = SALIDA / f"{k}.svg"
            svg.write_text(aligerar(plano.svg()), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{k}.png", plano.foto())
            print(k, "ok", svg.stat().st_size // 1024, "KB", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(hoja_personaje(k), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 0)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
