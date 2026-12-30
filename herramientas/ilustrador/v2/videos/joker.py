"""
«Batman Arkham City: la muerte del Joker»: 22 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/joker.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/joker.py S003 ras      # algo suelto

Salida: data/ilustraciones/batman_arkham_city_la_muerte_del_joker/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Batman, el Joker, Gotham, la batseñal y las gárgolas son los mismos del vídeo del
Caballero de Arkham (copiados aquí); la nieve, los muros, el Pozo, Clayface,
Ra's, Strange y los demás escenarios se definen en este módulo.
"""
import json
import math
import random
import re
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, capsula, suave, escribir,  # noqa: E402
                     transforma, ciclo, ciclo_attr, LLEGA, SUAVE, ARRANCA)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "batman_arkham_city_la_muerte_del_joker"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-04" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
AMBAR = "#ffb83d"
ROJO = "#e8303c"
VENENO = "#9dff57"


# ================================================================ reparto

BATMAN = Personaje("batman", piel="#e2ad8b", pelo=("calvo", "#1a1620"), ojos="#3d5a6c",
                   superior="camiseta", color="#666c7e", pantalon="#4b5061", zapatos="#161824",
                   mandibula="cuadrada", corpulencia=1.18, barba="sombra")
BATMAN_INF = BATMAN.con(piel="#d6b8a0", accesorios=("venas",))
JOKER = Personaje("joker", piel="#f4f3ee", pelo=("engominado", "#3cae45"), ojos="#3f8f3a",
                  superior="traje", color="#6c2e92", interior="#e8d65a", corbata="#2f8f4e",
                  pantalon="#582579", zapatos="#2b1838", mandibula="fina", corpulencia=0.92,
                  accesorios=("ojeras", "manchas"))
JOKER_SANO = JOKER.con(accesorios=())
JOKER_BARRO = JOKER.con(nombre="joker_barro", piel="#9a6a3e", pelo=("engominado", "#6e4626"), ojos="#e8b830",
                        color="#7a5030", interior="#8d603a", corbata="#5e3c22", pantalon="#66432a",
                        zapatos="#4a301c", accesorios=())
RAS = Personaje("ras", piel="#d5a883", pelo=("corto", "#8d9298"), ojos="#3f9a4a", superior="abrigo",
                color="#2f7a45", interior="#1f4a2e", pantalon="#24583a", zapatos="#2a1e14",
                mandibula="fina", corpulencia=1.02)
STRANGE = Personaje("strange", piel="#e6b595", pelo=("calvo", "#c59a80"), ojos="#4a4a52", superior="traje",
                    color="#343846", interior="#e6e6ea", corbata="#7a1f2a", pantalon="#2a2d39",
                    zapatos="#14141a", mandibula="redonda", corpulencia=1.12)
POLI = Personaje("poli", piel="#d9a381", pelo=("corto", "#2a1c14"), superior="militar", color="#2c4a86",
                 interior="#c8d6f4", pantalon="#1f2f55", zapatos="#10131c", corpulencia=1.06)
PRESO = Personaje("preso", piel="#dca582", pelo=("rapado", "#33241c"), superior="camiseta", color="#e0762a",
                  pantalon="#c2621f", zapatos="#2a1c14", corpulencia=1.1, barba="sombra")

SONRISA = replace(cara.EXPRESIONES["feliz"], ceja_int=10, ceja_ext=-18, ceja_arco=14, parpado=0.1,
                  parpado_inf=0.2, pupila=0.65, boca_ancho=52, comisura_a=-24, comisura_b=-24,
                  boca_arriba=-4, boca_abajo=34, dientes=1, apretados=1)
CARCAJADA = replace(SONRISA, parpado=0.42, boca_arriba=-12, boca_abajo=44, apretados=0.2)
DEBIL = replace(SONRISA, ceja_int=-12, ceja_ext=6, ceja_arco=4, parpado=0.55, pupila=0.85,
                comisura_a=-12, comisura_b=-12, boca_arriba=0, boca_abajo=18, boca_ancho=42)
TOS = replace(cara.EXPRESIONES["dolor"], boca_ancho=26, comisura_a=6, comisura_b=6, boca_arriba=-12,
              boca_abajo=32, apretados=0, lagrima=0, parpado=0.8)
MUERTO = replace(DEBIL, ceja_int=-6, ceja_ext=2, parpado=1.0, parpado_inf=0.4, comisura_a=-18,
                 comisura_b=-18, boca_abajo=13, boca_ancho=44)
ROTO = replace(cara.EXPRESIONES["tristeza"], lagrima=0, parpado=0.45)
SERIO = replace(cara.EXPRESIONES["determinacion"], parpado=0.3)


# ================================================================ rasgos que la librería no trae
# (se envuelven en este proceso, sin tocar los ficheros compartidos)

_cabeza = cara.cabeza
_torso = rig._torso
_brazo = rig._brazo
_pierna = rig._pierna
_figura = rig.figura


def _path_n(d, fill, o=0, op=1, color=TINTA, **mas):
    if o:
        mas.update(stroke=color, stroke_width=o, stroke_linejoin="round", stroke_linecap="round")
    return N("path", d=d, fill=fill, opacity=op, **mas)


def _poli(pts):
    return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"


def _orejas(psi, color, o, alto, ancho=34):
    s = math.sin(psi)
    out = []
    for lado in (-1, 1):
        a = lado * 0.92 + psi * 0.8
        x = 86 * math.sin(a)
        d = (f"M {f(x - ancho * .6)} -70 L {f(x + lado * 12 + 6 * s)} {f(-alto)} "
             f"L {f(x + ancho * .6)} -62 Z")
        out.append(_path_n(d, color, o))
    return out


def _ojos_capucha(psi, e, o, color="#f4f7ff"):
    """Los ojos blancos de la capucha, con el ceño de la expresión."""
    out = []
    s = math.sin(psi)
    for lado in (-1, 1):
        cx, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
        w = 27 * k
        xi, xo = cx - lado * w, cx + lado * w
        yi = -9 + e.ceja_int * 0.55
        yo = -19 + e.ceja_ext * 0.45
        abre = 25 - e.parpado * 16
        out.append(_path_n(f"M {f(xi)} {f(yi)} C {f(xi + lado * w * .5)} {f(yi - 9)} {f(xo - lado * w * .6)} "
                           f"{f(yo - 3)} {f(xo)} {f(yo)} C {f(xo - lado * w * .25)} {f(yo + abre)} "
                           f"{f(xi + lado * w * .7)} {f(yi + abre * .8)} {f(xi)} {f(yi)} Z", color, o * 0.9, vis))
        out.append(_path_n(f"M {f(xi - lado * 6 * k)} {f(yi - 9)} L {f(xo + lado * 4 * k)} {f(yo - 14)}",
                           "none", o * 2.1, vis, "#090a12"))
    return out


def _capucha(psi, psi_ref, e, o, luz):
    sil = cara.silueta(psi, "cuadrada")
    s, c = math.sin(psi), math.cos(psi)
    g = [(x * 1.035, y * 1.03 - 1) for x, y in sil]
    color = "#232840"
    if math.cos(psi_ref) < -0.2:
        return [*_orejas(psi, color, o, 190), _path_n(suave(g), color, o)]
    cx, k = 80 * s, max(0.3, c)
    boca = [(cx + 66 * k, 62), (cx + 50 * k, 34), (cx + 17 * k, 27), (cx, 38), (cx - 17 * k, 27),
            (cx - 50 * k, 34), (cx - 66 * k, 62)]
    pts = [g[i] for i in (10, 11, 12, 13, 0, 1, 2, 3, 4, 5, 6)] + boca
    brillo = (f"M {f(-70 + 30 * s)} -66 Q {f(-44 + 30 * s)} -100 {f(-4 + 30 * s)} -102")
    return [*_orejas(psi, color, o, 190),
            _path_n(suave(pts, tension=0.55), color, o),
            _path_n(f"M {f(cx - 34 * k)} -36 Q {f(cx)} -18 {f(cx + 34 * k)} -36", "none", o * 1.2, 1, "#0d0f1c"),
            _path_n(f"M {f(cx + 3 * s)} -22 L {f(cx + 26 * s)} 24", "none", o * 0.8, 1, "#0d0f1c"),
            _path_n(brillo, "none", o * 1.4, 0.7, "#5a6390"),
            *_ojos_capucha(psi, e, o)]


def _bat(sube=0.0, ancho=1.0):
    """Murciélago del pecho en (x, altura sobre la pelvis)."""
    pts = [(0, 136), (-7, 139), (-10, 152), (-15, 137), (-30, 139), (-66, 158), (-55, 133), (-60, 108),
           (-39, 119), (-25, 106), (-12, 117), (0, 94), (12, 117), (25, 106), (39, 119), (60, 108),
           (55, 133), (66, 158), (30, 139), (15, 137), (10, 152), (7, 139)]
    return [(h + sube, x * ancho / 84) for x, h in pts]



def _venas(psi, o):
    """Venas oscuras que suben por el cuello hasta la mandíbula."""
    cx = 26 * math.sin(psi)
    out = []
    for lado in (-1, 1):
        x = cx + lado * 46
        d = (f"M {f(x + lado * 4)} 148 Q {f(x - lado * 8)} 122 {f(x + lado * 6)} 100 Q {f(x + lado * 16)} 84 "
             f"{f(x + lado * 12)} 62 M {f(x)} 118 q {f(lado * 18)} -6 {f(lado * 26)} -26 "
             f"M {f(x + lado * 5)} 98 q {f(-lado * 16)} -6 {f(-lado * 18)} -22")
        out.append(_path_n(d, "none", o * 1.9, 0.9, "#4f7a2e"))
        out.append(_path_n(d, "none", o * 0.8, 1, "#2c1c40"))
    return out


def _joker(p, psi, e, o):
    out = []
    s = math.sin(psi)
    cx, k, vis = cara._proy(0, psi, 86)
    if "manchas" in p.accesorios:
        for lon, y, rx in ((-0.75, 40, 15), (0.8, -50, 12), (0.62, 66, 9), (-0.3, -62, 8), (-0.55, 72, 6)):
            x, kk, v = cara._proy(lon, psi, 94)
            out.append(N("ellipse", cx=x, cy=y, rx=rx * kk, ry=rx * 0.7, fill="#93a77c", opacity=0.6 * v))
        for lado in (-1, 1):
            x, kk, v = cara._proy(lado * 0.43, psi)
            out.append(_path_n(f"M {f(x - 24 * kk)} 17 Q {f(x)} 36 {f(x + 24 * kk)} 17", "none", o * 2.4,
                               0.45 * v, "#4d2f58"))
    labio = "#c4182f" if p.nombre == "joker" else "#4a2a16"
    w = e.boca_ancho * (0.55 + 0.45 * k)
    a, b = (cx - w, 58 + e.comisura_a), (cx + w, 58 + e.comisura_b)
    arr, aba = 58 + e.boca_arriba, 58 + e.boca_abajo
    labios = (f"M {f(a[0])} {f(a[1])} C {f(a[0] + w * .35)} {f(arr)} {f(b[0] - w * .35)} {f(arr)} "
              f"{f(b[0])} {f(b[1])} C {f(b[0] - w * .25)} {f(aba + 3)} {f(a[0] + w * .25)} {f(aba + 3)} "
              f"{f(a[0])} {f(a[1])} Z")
    comisuras = (f"M {f(a[0] - 16 * k)} {f(a[1] - 13)} Q {f(a[0] - 4)} {f(a[1])} {f(a[0] + 4)} {f(a[1] + 5)} "
                 f"M {f(b[0] + 16 * k)} {f(b[1] - 13)} Q {f(b[0] + 4)} {f(b[1])} {f(b[0] - 4)} {f(b[1] + 5)}")
    out.append(G(_path_n(labios, "none", o * 1.9, vis, labio), _path_n(comisuras, "none", o * 1.6, vis, labio)))
    dx = 16 * s
    tupe = (f"M {f(-96 + dx)} -60 C {f(-128 + dx)} -120 {f(-88 + dx)} -138 {f(-66 + dx)} -128 "
            f"C {f(-64 + dx)} -178 {f(10 + dx)} -196 {f(44 + dx)} -160 C {f(84 + dx)} -186 {f(132 + dx)} -138 "
            f"{f(98 + dx)} -62 C {f(92 + dx)} -100 {f(52 + dx)} -108 {f(26 + dx)} -92 "
            f"C {f(-10 + dx)} -68 {f(-60 + dx)} -100 {f(-96 + dx)} -60 Z")
    out.append(G(_path_n(tupe, p.pelo[1], o),
                 _path_n(f"M {f(-52 + dx)} -126 Q {f(-20 + dx)} -168 {f(30 + dx)} -156 "
                         f"M {f(56 + dx)} -150 Q {f(90 + dx)} -146 {f(96 + dx)} -106",
                         "none", o, 0.8, claro(p.pelo[1], 0.4))))
    return out


def _ras(psi, e, o):
    s = math.sin(psi)
    cx = 80 * s
    gris, blanco = "#8d9298", "#dfe3e8"
    boca = 58 + e.boca_abajo
    barba = (f"M {f(cx * .3 - 92)} 30 Q {f(cx - 68)} 66 {f(cx - 34)} 52 Q {f(cx - 30)} {f(boca + 14)} {f(cx)} "
             f"{f(boca + 14)} Q {f(cx + 30)} {f(boca + 14)} {f(cx + 34)} 52 Q {f(cx + 68)} 66 {f(cx * .3 + 92)} 30 "
             f"Q {f(cx + 82)} 112 {f(cx + 34)} 128 L {f(cx)} 190 L {f(cx - 34)} 128 Q {f(cx - 82)} 112 "
             f"{f(cx * .3 - 92)} 30 Z")
    bigote = (f"M {f(cx)} 46 Q {f(cx - 30)} 36 {f(cx - 52)} 74 Q {f(cx - 22)} 52 {f(cx)} 56 "
              f"Q {f(cx + 22)} 52 {f(cx + 52)} 74 Q {f(cx + 30)} 36 {f(cx)} 46 Z")
    sienes = []
    for lado in (-1, 1):
        x, k, vis = cara._proy(lado * 1.2, psi, 98)
        sienes.append(_path_n(f"M {f(x)} -74 Q {f(x + lado * 16)} -40 {f(x - lado * 2)} 6 Q {f(x - lado * 10)} -30 "
                              f"{f(x - lado * 20)} -58 Z", blanco, o * 0.6, vis))
    return [*sienes,
            _path_n(barba, gris, o),
            _path_n(f"M {f(cx - 16)} {f(boca + 30)} L {f(cx - 6)} 160 M {f(cx + 20)} {f(boca + 24)} L {f(cx + 10)} 150",
                    "none", o * 1.2, 1, blanco),
            _path_n(bigote, blanco, o * 0.7)]


def _strange(psi, e, o):
    s = math.sin(psi)
    cx = 80 * s
    boca = 58 + e.boca_abajo
    barba = (f"M {f(cx * .3 - 94)} 22 Q {f(cx - 70)} 60 {f(cx - 36)} 52 Q {f(cx - 34)} {f(boca + 12)} {f(cx)} "
             f"{f(boca + 12)} Q {f(cx + 34)} {f(boca + 12)} {f(cx + 36)} 52 Q {f(cx + 70)} 60 {f(cx * .3 + 94)} 22 "
             f"Q {f(cx + 92)} 130 {f(cx)} 148 Q {f(cx - 92)} 130 {f(cx * .3 - 94)} 22 Z")
    bigote = (f"M {f(cx)} 44 Q {f(cx - 28)} 36 {f(cx - 44)} 62 Q {f(cx)} 46 {f(cx + 44)} 62 Q {f(cx + 28)} 36 "
              f"{f(cx)} 44 Z")
    lentes = []
    for lado in (-1, 1):
        x, k, vis = cara._proy(lado * 0.43, psi)
        lentes.append(N("ellipse", cx=x, cy=-6, rx=33 * k, ry=33, fill="#d8f0ff", fill_opacity=0.28,
                        stroke=TINTA, stroke_width=o * 1.7, opacity=vis))
        lentes.append(_path_n(f"M {f(x - 20 * k)} -20 L {f(x - 2 * k)} -32", "none", o * 1.6, 0.9 * vis, "#ffffff"))
    return [_path_n(barba, "#5a4638", o), _path_n(bigote, "#46352a", o * 0.7), *lentes,
            _path_n(f"M {f(cx - 8)} -12 Q {f(cx)} -20 {f(cx + 8)} -12", "none", o * 1.4),
            _path_n(f"M {f(-58 + 30 * s)} -78 Q {f(-30 + 30 * s)} -98 {f(8 + 30 * s)} -96", "none", o * 1.8, 0.6,
                    "#fbe0cc")]


def _gorra_poli(psi, o):
    s = math.sin(psi)
    return [_path_n("M -112 -56 C -130 -150 130 -150 112 -56 Q 0 -82 -112 -56 Z", "#22376a", o * 1.2),
            _path_n(f"M {f(-78 + 50 * s)} -62 Q {f(70 * s)} -82 {f(78 + 50 * s)} -62 Q {f(70 * s)} -36 "
                    f"{f(-78 + 50 * s)} -62 Z", "#10182e", o),
            N("circle", cx=80 * s, cy=-102, r=15, fill="#ffd23a", stroke=TINTA, stroke_width=o * 0.7)]


def _cabeza_nueva(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    psi_ref = psi if psi_ref is None else psi_ref
    g = _cabeza(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)
    e = cara.expresion(expr)
    if p.nombre == "batman":
        g.hijos.append(G(*_capucha(psi, psi_ref, e, o, luz)))
        if "venas" in p.accesorios:
            g.hijos.append(G(*_venas(psi, o)))
    elif p.nombre.startswith("joker"):
        g.hijos.append(G(*_joker(p, psi, e, o)))
    elif p.nombre == "ras":
        g.hijos.append(G(*_ras(psi, e, o)))
    elif p.nombre == "strange":
        g.hijos.append(G(*_strange(psi, e, o)))
    elif p.nombre == "poli":
        g.hijos.append(G(*_gorra_poli(psi, o)))
    return g


def _torso_nuevo(esq, uid, o, luz):
    base = _torso(esq, uid, o, luz)
    n = esq.p.nombre
    cinto = [(-2, -1.5), (-6, 0), (-2, 1.5)]
    if n == "batman":
        det = [rig._trazo(esq, cinto, TINTA, 25), rig._trazo(esq, cinto, AMBAR, 17),
               rig._forma(esq, _bat(), "#0d0e18", o * 0.6),
               *[rig._forma(esq, [(8, a - .13), (8, a + .13), (-20, a + .13), (-20, a - .13)], "#c8862a", o)
                 for a in (-0.7, 0.0, 0.7)],
               rig._trazo(esq, [(70, -0.6), (54, 0), (70, 0.6)], TINTA, o * 0.7)]
    elif n.startswith("joker"):
        color = "#ffd23a" if n == "joker" else "#8d603a"
        det = [rig._forma(esq, [(152 + 17 * math.sin(i * math.pi / 4), -0.58 + 0.21 * math.cos(i * math.pi / 4))
                                for i in range(8)], color, o * 0.6)]
    elif n == "ras":
        oro = "#d8a83c"
        det = [rig._trazo(esq, [(194, -0.7), (90, 0), (-20, 0.05)], oro, 16),
               rig._trazo(esq, [(194, 0.7), (90, 0)], oro, 16),
               rig._trazo(esq, cinto, TINTA, 34), rig._trazo(esq, cinto, "#c8902c", 25)]
    elif n == "poli":
        det = [rig._forma(esq, [(140, -0.7), (146, -0.52), (132, -0.4), (112, -0.55), (130, -0.72)], "#ffd23a", o),
               rig._trazo(esq, cinto, TINTA, 24)]
    else:
        return base
    return G(base, G(*det, clip_path=f"url(#{uid}t)"))


_GUANTES = {"batman": "#171a29", "joker": "#4a2066"}


def _brazo_nuevo(esq, n, o, luz):
    p = esq.p
    if p.nombre not in _GUANTES:
        return _brazo(esq, n, o, luz)
    guante = _GUANTES[p.nombre]
    esq.p = p.con(piel=guante, superior="camisa")
    try:
        g = _brazo(esq, n, o, luz)
    finally:
        esq.p = p
    if p.nombre != "batman":
        return g
    _, c, m = (esq.proy(q) for q in esq.brazos3[n])
    C, M = (c[0], c[1]), (m[0], m[1])
    anc = 0.55 + 0.45 * p.corpulencia
    ini = (C[0] + (M[0] - C[0]) * 0.3, C[1] + (M[1] - C[1]) * 0.3)
    extra = [_path_n(capsula(ini, 21 * anc * c[2], M, 18 * anc * m[2]), guante, o * 0.8)]
    dx, dy = M[0] - C[0], M[1] - C[1]
    largo = math.hypot(dx, dy) or 1
    lado = -1 if n == "a" else 1
    nx, ny = -dy / largo * lado, dx / largo * lado
    if nx * lado < 0:
        nx, ny = -nx, -ny
    for t in (0.42, 0.62, 0.82):
        bx, by = C[0] + dx * t, C[1] + dy * t
        extra.append(_path_n(_poli([(bx + nx * 15 - dx * .08, by + ny * 15 - dy * .08),
                                    (bx + nx * 40 - dx * .14, by + ny * 40 - dy * .14),
                                    (bx + nx * 15 + dx * .08, by + ny * 15 + dy * .08)]), guante, o * 0.8))
    g.hijos[-1:-1] = extra
    return g


# capa: (cara de fuera, forro, borde inferior en picos)
_CAPAS = {"batman": ("#161928", "#232845", True), "ras": ("#173a26", "#1f5234", False)}


def _pierna_nueva(esq, n, o, luz):
    g = _pierna(esq, n, o, luz)
    p = esq.p
    if p.nombre not in _GUANTES or p.nombre == "joker":
        return g
    _, rod, tob = (esq.proy(q) for q in esq.piernas3[n])
    R, Tb = (rod[0], rod[1]), (tob[0], tob[1])
    ini = (R[0] + (Tb[0] - R[0]) * 0.35, R[1] + (Tb[1] - R[1]) * 0.35)
    anc = 0.55 + 0.45 * p.corpulencia
    cana = _path_n(capsula(ini, 27 * anc * rod[2], Tb, 22 * anc * tob[2]), p.zapatos, o)
    extra = [cana]
    if p.nombre in ("jason", "caballero", "soldado"):
        extra.append(N("circle", cx=R[0], cy=R[1], r=22 * anc * rod[2], fill="#2c4676", stroke=TINTA,
                       stroke_width=o))
    return G(g, *extra)


def _capa(esq, o):
    p = esq.p
    fuera, forro, picos = _CAPAS[p.nombre]
    atras = math.cos(math.radians(esq.vista.giro)) < -0.3
    anc = p.corpulencia
    hi = esq.xy(esq._torso((-72 * anc, 182, -30)))
    hd = esq.xy(esq._torso((72 * anc, 182, -30)))
    cuello = esq.xy(esq._torso((0, 188, -38)))
    if hi[0] > hd[0]:          # de espaldas los hombros se cruzan y la capa se retorcía
        hi, hd = hd, hi
    viento = 62 if "viento" in p.accesorios else 0
    px, py = esq.xy((esq.pelvis[0], esq.pelvis[1], esq.pelvis[2] - 46))
    bajo = min(-14.0, py + (330 if p.nombre != "espantapajaros" else 190))
    ancho = (178 if p.nombre == "batman" else 128) * anc
    izq, der = px - ancho - viento * 0.4, px + ancho + viento * 2.2
    medio = (hi[1] + bajo) / 2
    n = 5
    borde = []
    for i in range(1, n + 1):
        x = der + (izq - der) * i / n
        x0 = der + (izq - der) * (i - 1) / n
        sube = -52 if picos else 22
        borde.append(f"Q {f((x + x0) / 2)} {f(bajo + sube)} {f(x)} {f(bajo - (viento * (n - i) / n) * 1.4)}")
    d = (f"M {f(hi[0])} {f(hi[1])} Q {f(cuello[0])} {f(cuello[1] - 18)} {f(hd[0])} {f(hd[1])} "
         f"C {f(hd[0] + 46)} {f(medio - 60)} {f(der + 4)} {f(medio + 40)} {f(der)} {f(bajo - viento * 1.4)} "
         + " ".join(borde) +
         f" C {f(izq - 4)} {f(medio + 40)} {f(hi[0] - 46)} {f(medio - 60)} {f(hi[0])} {f(hi[1])} Z")
    pliegues = (f"M {f(hi[0] - 6)} {f(hi[1] + 40)} Q {f(px - ancho * .62)} {f(medio)} {f(px - ancho * .66)} "
                f"{f(bajo - 40)} M {f(hd[0] + 6)} {f(hd[1] + 40)} Q {f(px + ancho * .66)} {f(medio)} "
                f"{f(px + ancho * .74 + viento)} {f(bajo - 44 - viento)}")
    color = fuera if atras else forro
    ondea = ('<animateTransform attributeName="transform" type="skewX" dur="1.7s" repeatCount="indefinite" '
             'calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" '
             f'values="0;{3.2 if viento else 1.2};0"/>')
    hombro = (hi[0] + hd[0]) / 2, (hi[1] + hd[1]) / 2
    cuerpo = G(_path_n(d, color, o * 1.3), _path_n(pliegues, "none", o * 2, 0.55, oscuro(color, 0.45)))
    return G(G(G(cuerpo, transform=f"translate({f(-hombro[0])} {f(-hombro[1])})"), extra=ondea),
             transform=f"translate({f(hombro[0])} {f(hombro[1])})")



def _faldon(esq, o):
    """La túnica larga de Ra's, de la cintura a los tobillos."""
    a, b = esq.xy(esq.piernas3["a"][2]), esq.xy(esq.piernas3["b"][2])
    ca, cb = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    y = max(a[1], b[1]) - 8
    d = (f"M {f(ca[0] - 36)} {f(ca[1] - 14)} L {f(cb[0] + 36)} {f(cb[1] - 14)} L {f(b[0] + 52)} {f(y)} "
         f"Q {f((a[0] + b[0]) / 2)} {f(y + 22)} {f(a[0] - 52)} {f(y)} Z")
    medio = (ca[0] + cb[0]) / 2
    return G(_path_n(d, "#2f7a45", o * 1.2),
             _path_n(f"M {f(medio)} {f(ca[1])} L {f((a[0] + b[0]) / 2)} {f(y + 8)}", "none", o * 2.4, 1, "#d8a83c"),
             _path_n(f"M {f(ca[0] - 8)} {f(ca[1] + 40)} L {f(a[0] - 18)} {f(y - 18)} M {f(cb[0] + 8)} "
                     f"{f(cb[1] + 40)} L {f(b[0] + 18)} {f(y - 18)}", "none", o * 1.4, 0.6, "#10301e"))


def _figura_con_capa(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    g = _figura(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    if esq.p.nombre == "ras":
        g.hijos.insert(4, _faldon(esq, o))
    if esq.p.nombre in _CAPAS:
        atras = math.cos(math.radians(esq.vista.giro)) < -0.3
        if atras:        # de espaldas la capa tapa torso y brazos, y la cabeza va encima
            g.hijos.remove(cab := g.hijos[-2])
            g.hijos += [_capa(esq, o), cab]
        else:
            g.hijos.insert(0, _capa(esq, o))
    return g


cara.cabeza = _cabeza_nueva
rig._torso = _torso_nuevo
rig._brazo = _brazo_nuevo
rig._pierna = _pierna_nueva
rig.figura = _figura_con_capa

_claves = rig.Actor.fotogramas_clave
# menos muestras por gesto: el movimiento sigue suave y el SVG pesa mucho menos.
# Los planos con muchas figuras bajan todavía más (ver PASOS).
_PASOS = [3]
PASOS = {"S002": 1, "S022": 1, "S004": 2, "S013": 1, "S014": 2, "S015": 1, "S018": 2, "S020": 1, "S021": 1}
rig.Actor.fotogramas_clave = lambda self, pasos=None: _claves(self, pasos or _PASOS[0])


# ================================================================ utilidades

def aparece(svg, t, fundido=0.25, hasta=1):
    """Invisible hasta `t`."""
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def destello(t, color="#eaf0ff", op=0.6, dur=0.3):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def entra(t, dx, dy, dur, largo=0.55):
    return transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, LLEGA)


def estampa(svg, x, y, t, dur, desde=2.2, largo=0.3):
    """Llega encogiendo y apareciendo sobre (x, y): un golpe de sello."""
    return (f'<g transform="translate({f(x)} {f(y)})"><g>'
            f'{transforma("scale", [0, t, t + largo], [f(desde), f(desde), "1"], dur, LLEGA)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{aparece(svg, t, 0.15)}</g></g></g>')


def texto(x, y, t, tam, color="#ffffff", borde=0, mas="", ancla="middle"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="Arial Black, Arial" '
            f'font-weight="900" font-size="{tam}" fill="{color}"{b}{mas}>{t}</text>')


def suelto(uid, actor, enc, dur):
    """El SVG animado de un actor, para meterlo en recortes o detrás del decorado."""
    return Plano(uid, dur)._actor(0, actor, enc)


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1, picado=0):
    e = rig.Esqueleto(p, pose, Vista(giro=giro, picado=picado))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, False)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def sombra(x, y, rx, op=0.5):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#04030c" opacity="{op}"/>'


def murcielago(x, y, s, color="#0b0c16"):
    d = ("M 0 -16 L 9 -18 L 13 -34 L 20 -14 Q 40 -10 48 -16 Q 62 -40 100 -40 Q 80 -18 86 10 "
         "Q 66 0 54 16 Q 36 6 26 22 Q 8 14 0 38 Q -8 14 -26 22 Q -36 6 -54 16 Q -66 0 -86 10 "
         "Q -80 -18 -100 -40 Q -62 -40 -48 -16 Q -40 -10 -20 -14 L -13 -34 L -9 -18 Z")
    return f'<path transform="translate({f(x)} {f(y)}) scale({f(s)})" d="{d}" fill="{color}"/>'


def batsenal(uid, x, y, s=1.0, desde=(180, 1100), t=0.1, dur=4.0):
    """El foco desde una azotea y el disco con el murciélago sobre las nubes."""
    bx, by = desde
    haz = f"M {bx - 18} {by} L {x - 150 * s} {y - 30 * s} L {x + 150 * s} {y + 40 * s} L {bx + 30} {by} Z"
    luz = (p_(haz, "#ffd978", op=0.2)
           + atm.brillo(uid + "bs", x, y, 290 * s, 220 * s, "#ffd978", 0.75)
           + f'<ellipse cx="{x}" cy="{y}" rx="{f(160 * s)}" ry="{f(108 * s)}" fill="#ffd66a"/>'
           + murcielago(x, y + 4 * s, 1.38 * s))
    return (f'<g opacity="0.35"><animate attributeName="opacity" begin="{f(t)}s" dur="0.45s" fill="freeze" '
            f'values="0.35;1;0.7;1"/>{luz}<g>{ciclo("translate", ["0 0", "7 -4", "0 0"], 3.1)}</g></g>')


def nubes(semilla, y, color="#27356a", op=0.75, n=5):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, yy = rnd.uniform(-100, W), y + rnd.uniform(-90, 90)
        s = rnd.uniform(0.8, 1.5)
        out += (f'<g opacity="{op}"><path d="M {f(x)} {f(yy)} c {f(40 * s)} {f(-60 * s)} {f(130 * s)} {f(-50 * s)} '
                f'{f(160 * s)} {f(-10 * s)} c {f(70 * s)} {f(-30 * s)} {f(150 * s)} 0 {f(140 * s)} {f(40 * s)} '
                f'c {f(-90 * s)} {f(20 * s)} {f(-230 * s)} {f(20 * s)} {f(-300 * s)} {f(-30 * s)} Z" fill="{color}"/>'
                f'{ciclo("translate", ["0 0", f"{40 if i % 2 else -40} 0", "0 0"], 8 + i)}</g>')
    return out


def gotico(uid, hz, semilla, color, alto=(130, 340), luz=AMBAR, densidad=0.16):
    """Silueta de Gotham: bloques con ventanas ámbar y agujas."""
    rnd = random.Random(semilla)
    out = esc.edificios(hz, semilla, alto[0], alto[1], color, luz, densidad, ancho=(64, 130), parpadean=3)
    for _ in range(9):
        x, h, w = rnd.uniform(0, W), rnd.uniform(alto[1], alto[1] + 170), rnd.uniform(44, 76)
        y = hz - h
        out += p_(f"M {f(x - w / 2)} {hz} V {f(y)} L {f(x - w / 2)} {f(y - 34)} L {f(x - w / 4)} {f(y - 8)} "
                  f"L {f(x)} {f(y - 130)} L {f(x + w / 4)} {f(y - 8)} L {f(x + w / 2)} {f(y - 34)} V {hz} Z", color)
        out += p_(f"M {f(x)} {f(y - 128)} v -44", borde=5, color=color)
        for k in range(3):
            out += r(x - 6, y + 24 + k * 46, 12, 26, luz, rx=6, op=0.55 if k % 2 else 0.9)
    return out + r(esc.X0, hz, esc.X1 - esc.X0, H, oscuro(color, 0.25))


def noche(uid, hz, semilla=9, luna=None):
    out = (esc._grad(f"{uid}cielo", [(0, "#070b22"), (0.55, "#141f4c"), (1, "#35457c")])
           + r(esc.X0, -200, esc.X1 - esc.X0, H + 500, f"url(#{uid}cielo)"))
    if luna:
        x, y, rad = luna
        out += (atm.brillo(uid + "luna", x, y, rad * 3, rad * 3, "#c8d4ff", 0.45)
                + f'<circle cx="{x}" cy="{y}" r="{rad}" fill="#e8ecd8"/>'
                + f'<circle cx="{x - rad * .3}" cy="{y - rad * .2}" r="{rad * .2}" fill="#d0d6c6"/>')
    return out + nubes(semilla, hz * 0.42)


def gargola(x, y, s=1.0, mira=1):
    """Gárgola agazapada; (x, y) es donde apoyan las garras."""
    piedra, luz = "#141830", "#3c4a82"
    g = (p_("M -30 -110 C -90 -190 -160 -190 -190 -150 L -150 -144 L -168 -100 L -126 -104 L -130 -62 "
            "L -84 -74 Z", piedra, 6)
         + p_("M -90 0 C -110 -70 -70 -130 -10 -132 C 30 -150 40 -190 90 -186 L 98 -218 L 114 -182 "
              "C 140 -176 160 -158 172 -138 L 130 -132 L 162 -112 C 130 -96 96 -100 78 -96 "
              "C 84 -60 74 -40 90 0 L 56 0 L 40 -46 L 10 0 Z", piedra, 6)
         + p_("M -70 -90 C -40 -128 20 -124 44 -150 M 92 -176 Q 120 -174 146 -150", borde=6, color=luz)
         + '<circle cx="118" cy="-154" r="6" fill="#ffb83d"/>')
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s * mira)} {f(s)})">{g}</g>'


def cornisa(y, x0=esc.X0, x1=esc.X1, color="#1b1f3a"):
    out = r(x0, y, x1 - x0, H, color, 8) + r(x0 - 12, y, x1 - x0 + 24, 44, "#2e3560", 8, 6)
    for i, x in enumerate(range(int(x0) + 30, int(x1) - 60, 118)):
        out += p_(f"M {x} {y + 90} h 74 M {x + 40} {y + 160} h 74", borde=6, color="#2b315a")
        if i % 3 == 1:
            out += r(x, y + 230, 44, 70, AMBAR, 6, 20, op=0.8)
    return out



def capa_opaca(svg, t, hasta=1, fundido=0.25, desde=1):
    """Se funde de `desde` a `hasta` a partir de `t`."""
    return (f'<g opacity="{desde}"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" values="{desde};{hasta}"/>{svg}</g>')


def escala_en(svg, x, y, valores, tiempos, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{transforma("scale", tiempos, valores, dur, curvas)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{svg}</g></g></g>')


def mueve(svg, tiempos, valores, dur, curvas=SUAVE):
    return f'<g>{transforma("translate", tiempos, valores, dur, curvas)}{svg}</g>'


def nieve(semilla, n=90, r0=3, r1=7, vel=150, viento=-0.25, op=0.9):
    """Copos en bucle sin costura, con vaivén."""
    rnd = random.Random(semilla)
    periodo = H + 100
    puntos = ""
    for _ in range(n):
        x, y, rad = rnd.uniform(-100, W + 420), rnd.uniform(0, periodo), rnd.uniform(r0, r1)
        for xx, yy in ((x, y - 60), (x - viento * periodo, y - 60 - periodo)):
            puntos += f'<circle cx="{f(xx)}" cy="{f(yy)}" r="{f(rad)}"/>'
    dur = periodo / vel
    return (f'<g>{ciclo("translate", ["0 0", "22 0", "0 0", "-22 0", "0 0"], 3.4, semilla % 3)}'
            f'<g fill="#eef4ff" opacity="{op}">{puntos}<animateTransform attributeName="transform" type="translate" '
            f'dur="{f(dur)}s" repeatCount="indefinite" values="0 0;{f(viento * periodo)} {periodo}"/></g></g>')


def nevada(semilla, op=0.9):
    return nieve(semilla, 80, 2, 4, 130, -0.18, op * 0.7) + nieve(semilla + 1, 26, 5, 10, 250, -0.3, op)


def foco(uid, x, y, a0, a1, largo=1300, periodo=4.0, color="#dfe9ff", op=0.32, ancho=130):
    """Reflector que barre: `a0` y `a1` en grados (0 = hacia arriba)."""
    return (f'<defs><linearGradient id="{uid}" x1="0" y1="1" x2="0" y2="0">'
            f'<stop offset="0" stop-color="{color}" stop-opacity="{op * 1.6:.2f}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient></defs>'
            f'<g transform="translate({x} {y})"><g transform="rotate({a0})">'
            f'{ciclo("rotate", [str(a0), str(a1), str(a0)], periodo)}'
            f'<path d="M -12 0 L {-ancho} {-largo} L {ancho} {-largo} L 12 0 Z" fill="url(#{uid})"/></g>'
            f'<circle r="20" fill="#f4f8ff" stroke="{TINTA}" stroke-width="6"/></g>')


def alambre(x0, x1, y, s=1.0):
    """Concertina sobre el muro."""
    paso, rad = 34 * s, 24 * s
    d = ""
    x = x0
    while x < x1:
        d += (f"M {f(x)} {f(y)} a {f(rad * .75)} {f(rad)} 0 1 1 {f(paso * .5)} 0 "
              f"a {f(rad * .75)} {f(rad)} 0 1 1 {f(-paso * .1)} {f(-rad * .2)} "
              f"M {f(x + paso * .2)} {f(y - rad * 2)} l {f(9 * s)} {f(-9 * s)} m {f(-9 * s)} 0 l {f(9 * s)} {f(9 * s)} ")
        x += paso
    return p_(d, borde=max(2.5, 4 * s), color="#9aa6c8")


def muro(x, y, w, h, color="#2c3358", s=1.0):
    """Muro de sillares con remate y concertina."""
    out = r(x, y, w, h, color, 7)
    juntas = ""
    alto = 58 * s
    for i in range(int(h / alto) + 1):
        yy = y + i * alto
        juntas += f"M {f(x)} {f(yy)} h {f(w)} "
        xx = x + (i % 2) * 55 * s + 40 * s
        while xx < x + w and yy + alto <= y + h:
            juntas += f"M {f(xx)} {f(yy)} v {f(alto)} "
            xx += 110 * s
    out += p_(juntas, borde=max(2, 4 * s), color=oscuro(color, 0.4), op=0.8)
    out += r(x - 8 * s, y - 14 * s, w + 16 * s, 28 * s, claro(color, 0.15), 6)
    out += p_(f"M {f(x)} {f(y - 18 * s)} h {f(w)}", borde=12 * s, color="#eef4ff")     # nieve en el remate
    return out + alambre(x, x + w - 30 * s, y - 24 * s, s)


def cartel(x, y, lineas, tam=60, color="#f4efe0", fondo="#1a1e36", borde="#c8902c"):
    ancho = max(len(t) for t in lineas) * tam * 0.74 + 60
    alto = tam * 1.2 * len(lineas) + 30
    return (r(x - ancho / 2, y - alto / 2, ancho, alto, fondo, 9, 14)
            + p_(f"M {f(x - ancho / 2 + 16)} {f(y - alto / 2 + 14)} h {f(ancho - 32)} M {f(x - ancho / 2 + 16)} "
                 f"{f(y + alto / 2 - 14)} h {f(ancho - 32)}", borde=5, color=borde)
            + "".join(texto(x, y - alto / 2 + 15 + tam * (0.95 + 1.2 * i), t, tam, color)
                      for i, t in enumerate(lineas)))


def jeringa_vial(x, y, s=1.0, color="#8fe8ff", nivel=0.7, giro=0, etiqueta="", anim=""):
    """Vial de cristal con tapón; (x, y) es el centro."""
    alto = 190 * nivel
    g = (r(-44, -100, 88, 200, "#dceaff", 8, 30, op=0.35)
         + f'<rect x="-36" y="{f(92 - alto)}" width="72" height="{f(alto)}" rx="22" fill="{color}">{anim}</rect>'
         + p_("M -22 -76 V 56", borde=10, color="#ffffff", op=0.7)
         + r(-44, -100, 88, 200, "none", 8, 30)
         + r(-34, -140, 68, 44, "#8d93a8", 8, 8) + r(-42, -106, 84, 20, "#b9bfd4", 7, 6))
    if etiqueta:
        g += r(-50, -18, 100, 52, "#f4efe0", 6, 6) + texto(0, 20, etiqueta, 26, "#1a1e36")
    return f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">{g}</g>'


def guante(x, y, s=1.0, giro=0, color="#171a29"):
    """Mano enguantada cerrada, con los dedos hacia abajo."""
    g = p_("M -52 -34 Q -54 -58 -22 -58 L 30 -56 Q 56 -52 54 -24 L 50 14 Q 46 30 30 26 Q 28 46 12 42 "
           "Q 4 54 -12 44 Q -24 56 -40 40 Q -56 42 -56 22 Z", color, 8)
    g += p_("M 30 26 L 32 -4 M 12 42 L 13 8 M -12 44 L -11 10 M -40 40 L -37 8", borde=6)
    g += p_("M -40 -40 Q 0 -52 40 -40", borde=7, color="#4a527a")
    return f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">{g}</g>'


def figura_en(p, pose, x, y, s, uid, dur, giro=0, expr="neutral", claves=(), mirada=(0, 0), luz=-1,
              borde="", parpadeos=(1.4,), picado=0, fase=0.0):
    """Actor animado con los pies en (x, y)."""
    a = Actor(p, pose, Vista(giro=giro, picado=picado), expr, mirada, claves=list(claves), luz=luz,
              borde=borde, parpadeos=parpadeos, fase=fase)
    return suelto(uid, a, Encuadre(x, y, s), dur)


# ================================================================ el Joker en brazos

SOSTIENE = POSES["de_pie"].con(brazo_a=((28, 14), (-4, 86)), brazo_b=((28, 14), (-4, 86)),
                               mano_a="puno", mano_b="puno", cabeza_baja=12,
                               pierna_a=((10, 0), (6, 0)), pierna_b=((10, 0), (6, 0)))
INERTE = POSES["de_pie"].con(brazo_a=((88, 4), (60, 4)), brazo_b=((8, 0), (-30, 20)), mano_a="relajada",
                             mano_b="relajada", pierna_a=((4, 0), (68, 0)), pierna_b=((-6, 0), (-66, 0)),
                             cabeza_ladeo=52)


def en_brazos(uid, x, y, s, dur, expr_bm=ROTO, expr_jk=MUERTO, bm=BATMAN, claves_bm=(), claves_jk=(),
              borde="#8fa6ff", pose_bm=SOSTIENE, inerte=INERTE, giro=0):
    """Batman de pie con el Joker en brazos; (x, y) son los pies de Batman."""
    b = figura_en(bm, pose_bm, x, y, s, uid + "b", dur, giro, expr_bm, claves_bm, (-0.4, 0.8), 1, borde, ())
    j = figura_en(JOKER, inerte, 0, 330, 1, uid + "j", dur, 0, expr_jk, claves_jk, (0, 0), -1, "", ())
    y += (300 - rig.Esqueleto(bm, pose_bm, Vista()).pelvis[1]) * s
    cuerpo = (f'<g transform="translate({f(x + 26 * s)} {f(y - 376 * s)}) rotate(-90) scale({f(s * 0.93)})">'
              f'{j}</g>')
    manos_ = (guante(x - 100 * s, y - 306 * s, s * 0.8, 20) + guante(x + 156 * s, y - 322 * s, s * 0.82, -14))
    return b + cuerpo + manos_


# ================================================================ Clayface

def _blob(pts, color, o=10):
    return (f'<path d="{suave(pts, tension=0.85)}" fill="{color}" stroke="{TINTA}" stroke-width="{o}" '
            f'stroke-linejoin="round">')


def barro(uid, x, y, s, cara_=True, brazos=True):
    """Clayface: montaña de barro viva; (x, y) es la base."""
    c, somb, luz_ = "#8a5a32", "#5e3b20", "#b4804a"
    cuerpo_a = [(-250, 0), (-200, -90), (-240, -260), (-200, -430), (-90, -480), (0, -470), (90, -488),
                (210, -420), (238, -250), (196, -96), (262, 0), (90, 26), (-90, 20)]
    cuerpo_b = [(-275, 4), (-186, -106), (-258, -240), (-182, -446), (-96, -462), (8, -492), (84, -466),
                (228, -402), (218, -268), (214, -82), (240, -4), (96, 18), (-78, 30)]

    def vivo(a, b, color, periodo, o=10):
        da, db = suave(a, tension=0.85), suave(b, tension=0.85)
        return _blob(a, color, o) + ciclo_attr("d", [da, db, da], periodo) + "</path>"

    out = ""
    if brazos:
        for lado in (-1, 1):
            a = [(lado * px, py) for px, py in ((160, -430), (300, -420), (392, -300), (404, -180), (452, -90),
                                                (420, -6), (318, -4), (280, -90), (296, -190), (260, -290),
                                                (170, -300))]
            b = [(px + lado * (14 if i % 2 else -10), py + (12 if i % 3 else -16)) for i, (px, py) in enumerate(a)]
            out += vivo(a, b, c, 1.5 + 0.2 * lado)
            out += p_(f"M {lado * 320} -40 q {lado * 4} 30 0 40 M {lado * 362} -44 q {lado * 4} 34 0 46 "
                      f"M {lado * 404} -40 q {lado * 2} 28 0 38 M {lado * 250} -370 q {lado * 80} 30 {lado * 96} 130",
                      borde=10, color=somb)
    out += vivo(cuerpo_a, cuerpo_b, c, 1.8)
    out += p_("M -150 -340 Q -190 -240 -150 -170 M 120 -330 q 60 70 20 180 M -60 -140 q 40 50 0 130 "
              "M 70 -90 q 30 30 14 80", borde=16, color=somb)
    out += p_("M -180 -400 Q -130 -452 -70 -452 M 130 -440 q 60 20 74 80", borde=14, color=luz_)
    if cara_:
        cab_a = [(-132, -440), (-150, -560), (-96, -650), (0, -676), (104, -644), (146, -552), (128, -440),
                 (0, -400)]
        cab_b = [(-140, -446), (-136, -572), (-104, -634), (10, -692), (92, -652), (156, -540), (120, -432),
                 (-6, -408)]
        out += vivo(cab_a, cab_b, c, 1.3)
        out += p_("M -116 -580 Q -60 -600 -20 -552 M 116 -580 Q 60 -600 20 -552", borde=26, color=somb)
        for lado in (-1, 1):
            out += (atm.brillo(uid + f"oj{lado}", lado * 58, -546, 66, 52, "#ffd23a", 0.8)
                    + f'<path d="M {lado * 96} -566 Q {lado * 52} -556 {lado * 22} -534 Q {lado * 66} -516 '
                      f'{lado * 96} -566 Z" fill="#ffe25a" stroke="{TINTA}" stroke-width="6"/>')
        boca_a = [(-86, -492), (-30, -474), (0, -486), (34, -472), (88, -494), (56, -434), (0, -418), (-58, -432)]
        boca_b = [(-92, -500), (-34, -470), (2, -498), (38, -466), (92, -500), (52, -416), (-2, -402), (-52, -418)]
        out += vivo(boca_a, boca_b, "#2a160c", 0.9, 8)
        out += p_("M -52 -480 v 34 M 8 -484 v 46 M 54 -482 v 28", borde=13, color=c)
    gotas = ""
    for i, (gx, gy) in enumerate(((-224, -240), (222, -230), (-370, -90), (382, -100), (-96, -420), (120, -400))):
        if not brazos and abs(gx) > 300:
            continue
        gotas += (f'<circle cx="{gx}" cy="{gy}" r="{14 + i % 3 * 4}" fill="{c}" stroke="{TINTA}" stroke-width="6">'
                  f'<animate attributeName="cy" dur="{1.1 + i * 0.13:.2f}s" repeatCount="indefinite" '
                  f'calcMode="spline" keyTimes="0;1" keySplines="{ARRANCA}" values="{gy};{gy + 260}"/>'
                  f'<animate attributeName="opacity" dur="{1.1 + i * 0.13:.2f}s" repeatCount="indefinite" '
                  f'keyTimes="0;0.8;1" values="1;1;0"/></circle>')
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})">{out}{gotas}</g>'


def charco(x, y, rx, color="#8a5a32"):
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{rx}" ry="{f(rx * 0.17)}" fill="{color}" stroke="{TINTA}" '
            f'stroke-width="9"/><ellipse cx="{f(x - rx * .3)}" cy="{f(y - rx * .04)}" rx="{f(rx * .3)}" '
            f'ry="{f(rx * .04)}" fill="#b4804a"/>')


# ================================================================ escenarios

def cielo(uid, hz, c1="#060a1f", c2="#131f4a", c3="#33477e"):
    return (esc._grad(f"{uid}cielo", [(0, c1), (0.55, c2), (1, c3)])
            + r(esc.X0, -200, esc.X1 - esc.X0, hz + 400, f"url(#{uid}cielo)"))


def suelo_nevado(y, color="#b9c8ea"):
    return (r(esc.X0, y, esc.X1 - esc.X0, H, color, 7)
            + p_(f"M {esc.X0} {y + 70} Q 200 {y + 40} 480 {y + 84} T {esc.X1} {y + 66} V {H + 100} H {esc.X0} Z",
                 oscuro(color, 0.18))
            + p_(f"M 80 {y + 200} q 90 -22 190 0 M 640 {y + 250} q 100 -26 220 0", borde=10, color="#eef4ff"))


def puerta(uid, hz, abierta=True, letrero=True):
    """Las puertas de Arkham City: dos torreones, el hueco y las hojas abiertas."""
    out = muro(esc.X0, hz - 470, 330, 470) + muro(834, hz - 470, 360, 470)
    for x in (190, 700):
        out += muro(x, hz - 640, 136, 640, "#353d68")
    out += r(326, hz - 520, 374, 520, "#10162e", 8)
    out += atm.brillo(uid + "pu", 512, hz - 130, 240, 330, "#8fa6ff", 0.55)
    out += esc.edificios(hz, 5, 80, 260, "#141b3a", AMBAR, 0.14, x0=330, x1=690, ancho=(50, 80), parpadean=2)
    if abierta:
        for lado, x in ((1, 326), (-1, 700)):
            hoja = f"M {x} {hz - 520} L {x + lado * 92} {hz - 480} V {hz + 46} L {x} {hz} Z"
            out += p_(hoja, "#3a4266", 8)
            out += p_("".join(f"M {x + lado * d} {hz - 510 + d * .4} V {hz + d * .48} " for d in (24, 48, 72)),
                      borde=7, color="#232946")
    if letrero:
        out += r(196, hz - 610, 632, 116, "#1a1e36", 8, 10) + cartel(512, hz - 552, ["ARKHAM CITY"], 62)
    return out


def teatro(uid, hz=900):
    """Escenario del Monarch: telón rojo, tarima y candilejas."""
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#150a1e")
    for i in range(-1, 13):
        x = i * 96
        fondo += p_(f"M {x} -200 Q {x + 24} {hz * .5} {x + 6} {hz} H {x + 100} Q {x + 72} {hz * .5} {x + 96} -200 Z",
                    "#5a1830" if i % 2 else "#6e2038", 5)
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#5a3a26", 9)
    medio += p_("".join(f"M {512 + (x - 512) * .55} {hz} L {x} {H + 100} " for x in range(-500, 1600, 170)),
                borde=5, color="#33200f")
    frente = ""
    for lado, x0 in ((1, -140), (-1, 1164)):
        frente += p_(f"M {x0} -200 H {x0 + lado * 300} Q {x0 + lado * 220} 420 {x0 + lado * 170} 640 "
                     f"Q {x0 + lado * 250} 900 {x0 + lado * 215} 1640 H {x0} Z", "#3c0e22", 9)
        frente += p_(f"M {x0 + lado * 150} -200 Q {x0 + lado * 120} 420 {x0 + lado * 165} 640", borde=12,
                     color="#22061a")
    frente += p_("M -140 -200 H 1164 V 170 Q 960 268 768 180 Q 640 268 512 180 Q 384 268 256 180 Q 64 268 -140 170 Z",
                 "#4a1028", 9)
    return esc.Capas(fondo, medio, frente)


def cono(uid, x, y, ancho, color="#fff0c0", op=0.3, t=None):
    g = (p_(f"M {x - 30} -100 L {x - ancho} {y} Q {x} {y + 60} {x + ancho} {y} L {x + 30} -100 Z", color, op=op)
         + atm.brillo(uid, x, y, ancho * 1.2, 70, color, 0.6))
    return g if t is None else aparece(g, t, 0.12)


def cueva(uid, hz=880):
    """Cueva del Pozo de Lázaro."""
    fondo = (cielo(uid, hz, "#030b08", "#0a2418", "#1c5a34")
             + atm.brillo(uid + "cu", 512, hz, 700, 620, "#5cff8a", 0.45))
    rnd = random.Random(3)
    for i in range(12):
        x, h, w = -120 + i * 112, rnd.uniform(120, 340), rnd.uniform(70, 130)
        fondo += p_(f"M {x} -200 H {x + w} L {x + w * .55} {h} Z", "#06150e", 6)
    for lado, x0 in ((1, -140), (-1, 1164)):
        fondo += p_(f"M {x0} -200 H {x0 + lado * 230} L {x0 + lado * 180} 260 L {x0 + lado * 290} 480 "
                    f"L {x0 + lado * 200} 700 L {x0 + lado * 330} {hz + 80} H {x0} Z", "#0a1c14", 8)
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#12301f", 8)
    return esc.Capas(fondo, medio, "")


def pozo(uid, x, y, rx=380):
    """La alberca verde, con burbujas y vapor."""
    ry = rx * 0.3
    out = (f'<ellipse cx="{x}" cy="{y}" rx="{rx + 46}" ry="{f(ry + 36)}" fill="#2a4434" stroke="{TINTA}" stroke-width="9"/>'
           f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{f(ry)}" fill="#3ee86a" stroke="{TINTA}" stroke-width="8"/>'
           f'<ellipse cx="{x}" cy="{f(y + 8)}" rx="{f(rx * .7)}" ry="{f(ry * .62)}" fill="#a8ffb0"/>'
           + atm.brillo(uid + "pz", x, y - 30, rx * 1.3, ry * 2.6, "#7dff8f", 0.6, parpadeo=None))
    rnd = random.Random(11)
    for i in range(16):
        bx, by = x + rnd.uniform(-rx * .8, rx * .8), y + rnd.uniform(-ry * .4, ry * .5)
        d = rnd.uniform(0.8, 1.6)
        out += (f'<circle cx="{f(bx)}" cy="{f(by)}" r="4" fill="#e4ffe0" stroke="#1d8a3a" stroke-width="3">'
                f'<animate attributeName="r" dur="{d:.2f}s" begin="{-i * .17:.2f}s" repeatCount="indefinite" values="3;18;3"/>'
                f'<animate attributeName="cy" dur="{d:.2f}s" begin="{-i * .17:.2f}s" repeatCount="indefinite" values="{f(by)};{f(by - 46)}"/>'
                f'<animate attributeName="opacity" dur="{d:.2f}s" begin="{-i * .17:.2f}s" repeatCount="indefinite" values="0;1;0"/></circle>')
    return out + atm.humo(uid + "h", x - rx * .45, y - 20, "#8dffa0", 6, 330, 3.0, 1.3) \
        + atm.humo(uid + "g", x + rx * .45, y - 10, "#8dffa0", 6, 300, 3.4, 1.2)


def misil(x, y, s=1.0, giro=180):
    """Misil; giro 0 apunta hacia arriba."""
    g = (f'<path d="M -30 92 Q 0 {170} 30 92 Z" fill="#ffb02a" stroke="#ff6a1a" stroke-width="8">'
         f'{ciclo_attr("d", ["M -30 92 Q 0 190 30 92 Z", "M -30 92 Q 0 142 30 92 Z", "M -30 92 Q 0 190 30 92 Z"], 0.24)}</path>'
         + p_("M -34 40 L -68 100 L -30 92 Z M 34 40 L 68 100 L 30 92 Z", "#c8303c", 7)
         + p_("M -34 92 V -60 Q -30 -116 0 -140 Q 30 -116 34 -60 V 92 Z", "#c9d0e2", 8)
         + p_("M -33 -66 Q -28 -112 0 -140 Q 28 -112 33 -66 Z", "#c8303c", 7)
         + r(-34, 4, 68, 24, "#ffd23a", 6) + p_("M -18 -50 V 76", borde=8, color="#ffffff", op=0.7))
    return f'<g transform="translate({f(x)} {f(y)}) scale({s}) rotate({giro})">{g}</g>'


def estrella(x, y, s, color="#ffd35a"):
    pts = " L ".join(f"{f(rad * math.cos(i * math.pi / 8))} {f(rad * math.sin(i * math.pi / 8))}"
                     for i, rad in ((i, 36 if i % 2 else (110, 84)[(i // 2) % 2]) for i in range(16)))
    return (f'<g transform="translate({f(x)} {f(y)}) scale({s})"><path d="M {pts} Z" fill="{color}" '
            f'stroke="#ff8a2a" stroke-width="10" stroke-linejoin="round"/><circle r="30" fill="#fffbe6"/></g>')


def tos(x, y, t, dur, tam=72, giro=-8):
    g = f'<g transform="translate({x} {y}) rotate({giro})">{texto(0, 0, "¡COF!", tam, "#d9ffb0", 14)}</g>'
    return estampa(g, x, y - tam * .35, t, dur, 1.8, 0.2)


def risa(x, y, t, dur, tam=96, giro=-8):
    g = (f'<g transform="translate({x} {y}) rotate({giro})"><g>{ciclo("translate", ["0 0", "0 -10", "0 0"], 0.42)}'
         f'{texto(0, 0, "JA", tam, "#c8f56a", 16)}</g></g>')
    return estampa(g, x, y - tam * .35, t, dur, 2.0, 0.22)


# ================================================================ planos

def S001():
    """Gancho: Batman, de frente, con el cuerpo del Joker en brazos."""
    uid, dur = "S001", DUR["S001"]
    hz = 1020
    fondo = (noche(uid, hz, 4, (830, 300, 54)) + foco(uid + "f1", 120, hz, -8, 34, 1100, 3.6)
             + foco(uid + "f2", 900, hz, 4, -38, 1100, 4.4) + gotico(uid, hz, 11, "#0f1538", (110, 300)))
    medio = muro(esc.X0, hz + 20, 300, 420) + muro(880, hz + 20, 320, 420) + suelo_nevado(1330)
    grupo = en_brazos(uid, 512, 1345, 1.3, dur, claves_bm=[
        (0.5, {}), (1.6, {"pose": SOSTIENE.con(cabeza_baja=22, cabeza_ladeo=-5)}),
        (2.8, {}), (3.6, {"pose": SOSTIENE.con(cabeza_baja=4), "expresion": SERIO, "mirada": (0, 0)})])
    grupo = escala_en(mueve(grupo, [0, 0.9], ["0 46", "0 0"], dur, LLEGA), 512, 760, ["0.93", "1.07"],
                      [0, dur], dur, "0.3 0.1 0.4 1")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(grupo, None)],
                 atmosfera=nevada(1) + destello(0.12, "#cfe0ff", 0.6), vineta=0.62, foco=(512, 700), t_foto=2.0)


def S002():
    """Gotham encierra a sus criminales: fila de presos, policías y la puerta que se cierra."""
    uid, dur = "S002", DUR["S002"]
    hz = 900
    fondo = noche(uid, hz, 12) + foco(uid + "f1", 80, 420, 20, 58, 1000, 2.8) + gotico(uid, hz, 23, "#0f1538")
    medio = puerta(uid, hz, False) + suelo_nevado(hz)
    hojas = ""
    for lado, x in ((-1, 326), (1, 512)):
        hoja = r(x, hz - 494, 188, 494, "#454e7a", 9) + p_(
            "".join(f"M {x + d} {hz - 484} V {hz - 10} " for d in (47, 94, 141)) + f"M {x} {hz - 340} h 188 M {x} {hz - 140} h 188",
            borde=10, color="#262d52")
        hojas += mueve(hoja, [0, 1.5, 2.4], [f"{lado * 150} 0", f"{lado * 150} 0", "0 0"], dur, ARRANCA)
    hojas = (f'<clipPath id="{uid}hueco"><rect x="326" y="{hz - 494}" width="374" height="500"/></clipPath>'
             f'<g clip-path="url(#{uid}hueco)">{hojas}</g>')
    presos = ""
    andar = POSES["caminar"].con(brazo_a=((6, 24), (-30, 70)), brazo_b=((6, 24), (-30, 70)), cabeza_baja=14)
    for i, (x, y, s) in enumerate(((440, 990, 0.42), (500, 1100, 0.55), (610, 1240, 0.7))):
        q = sombra(x, y, 130 * s) + figura_en(
            PRESO, andar, x, y, s, f"{uid}p{i}", dur, 150 + i * 6, "tristeza", luz=1, borde="#8fa6ff", fase=i * .7,
            claves=[(0.45, {"pose": andar.con(pierna_a=andar.pierna_b, pierna_b=andar.pierna_a)}), (0.9, {"pose": andar}),
                    (1.35, {"pose": andar.con(pierna_a=andar.pierna_b, pierna_b=andar.pierna_a)}), (1.8, {"pose": andar})])
        presos += mueve(q, [0, dur], ["0 26", "-14 -56"], dur)
    polis = ""
    guardia = POSES["brazos_cruzados"]
    for i, (x, giro) in enumerate(((180, 40), (850, -40))):
        polis += sombra(x, 1250, 120) + figura_en(POLI, guardia, x, 1250, 0.74, f"{uid}g{i}", dur, giro, SERIO,
                                                  luz=-1 if i else 1, borde="#8fa6ff", fase=i)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=hojas, actores=[(presos, None), (polis, None)],
                 atmosfera=nevada(2) + destello(2.4, "#ffffff", 0.18), vineta=0.55, foco=(512, 760), t_foto=1.7)


def S003():
    """Plano aéreo: el barrio amurallado, con sus torres y los focos barriendo."""
    uid, dur = "S003", DUR["S003"]
    fondo = (cielo(uid, 560) + nubes(8, 300) + gotico(uid, 600, 31, "#141c48", (60, 200))
             + r(esc.X0, 590, esc.X1 - esc.X0, H, "#1c2450"))
    barrio = p_("M 210 610 H 814 L 1110 1330 H -86 Z", "#283260", 8)
    barrio += p_("M 450 610 L 330 1330 M 590 610 L 700 1330 M 120 830 H 900 M 30 1060 H 990", borde=22, color="#4a568c")
    rnd = random.Random(7)
    for fila, y in enumerate((690, 800, 930, 1090, 1270)):
        k = 0.45 + fila * 0.17
        x = 512 - 330 * (0.6 + fila * 0.2)
        fin = 512 + 330 * (0.6 + fila * 0.2)
        while x < fin:
            w, h = rnd.uniform(90, 150) * k, rnd.uniform(90, 200) * k
            c = rnd.choice(("#11183a", "#161f46", "#1b2450"))
            barrio += r(x, y - h, w, h, c, 5) + p_(f"M {f(x)} {f(y - h)} l {f(14 * k)} {f(-20 * k)} h {f(w)} l "
                                                   f"{f(-14 * k)} {f(20 * k)} Z", "#dbe6ff", 4)
            for wy in range(int(y - h + 18), int(y - 16), int(34 * k) + 8):
                for wx in range(int(x + 12), int(x + w - 14), int(30 * k) + 6):
                    if rnd.random() < 0.28:
                        barrio += r(wx, wy, 9 * k + 2, 13 * k + 2, AMBAR if rnd.random() < .85 else VENENO, op=0.85)
            x += w + 30 * k
    muros = muro(200, 530, 624, 80, "#4a548a", 0.55)
    for lado, x0, x1 in ((1, 210, -86), (-1, 814, 1110)):
        muros += p_(f"M {x0} 530 L {x1} 1160 V 1330 L {x0} 610 Z", "#3a4374", 8)
        muros += p_(f"M {x0} 522 L {x1} 1150", borde=14, color="#eef4ff")
        muros += p_("".join(f"M {f(x0 + (x1 - x0) * t)} {f(530 + 630 * t)} v {f(-20 - 40 * t)} "
                            f"l {f(14)} {f(-14)} " for t in (i / 14 for i in range(15))), borde=5, color="#9aa6c8")
    torres = ""
    for x, y, a0, a1, per in ((200, 500, 110, 170, 2.6), (824, 500, -115, -170, 3.0), (90, 940, 20, 70, 2.4),
                              (934, 940, -16, -66, 2.8)):
        torres += r(x - 34, y, 68, 150, "#454e80", 7) + r(x - 50, y - 34, 100, 46, "#2e3560", 7, 8)
        torres += foco(f"{uid}t{x}{y}", x, y - 30, a0, a1, 560, per, "#e8f0ff", 0.34, 110)
    frente = muro(esc.X0, 1300, esc.X1 - esc.X0, 300, "#333c6a", 1.4)
    todo = escala_en(barrio + muros + torres + frente, 512, 800, ["1.14", "1"], [0, dur * 0.9], dur,
                     "0.2 0.6 0.4 1")
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(todo, None)], atmosfera=nevada(3),
                 rotulos=[rotulo("ARKHAM CITY", 310, 90, t=0.45)], vineta=0.6, foco=(512, 800), t_foto=1.8)


def S004():
    """El Joker, enfermo, se dobla en un ataque de tos."""
    uid, dur = "S004", DUR["S004"]
    escena = esc.callejon(uid, hz=820, semilla=17, paleta=dict(
        cielo1="#060a1f", cielo2="#1c2c5e", pared="#2b2f55", junta="#151834", suelo1="#1e2546",
        neon="#4aaa4a", neon2="#4a9a5a"))
    for letra in "BAR":
        escena.medio = escena.medio.replace(f">{letra}</text>", "></text>")
    base = POSES["de_pie"].con(torso=8, cabeza_baja=8)
    boca = POSES["de_pie"].con(torso=28, cabeza_baja=16, cabeza_ladeo=8, brazo_b=((30, 50), (-76, 110)),
                               mano_b="puno", brazo_a=((20, 20), (-60, 60)))
    jk = Actor(JOKER, boca.con(torso=10, cabeza_baja=6), Vista(giro=12), DEBIL, (0, 0.3), borde=VENENO, luz=1,
               parpadeos=(), claves=[(0.1, {}), (0.45, {"pose": boca, "expresion": TOS}),
                                     (0.75, {"pose": boca.con(torso=18)}), (1.0, {"pose": boca.con(torso=34)}),
                                     (1.7, {"pose": boca.con(torso=12, cabeza_baja=2, cabeza_ladeo=-6),
                                            "expresion": DEBIL, "mirada": (0, 0)}),
                                     (2.4, {"pose": boca.con(torso=6, cabeza_baja=-2), "expresion": SONRISA})])
    enc = encuadrar("medio", Actor(JOKER, base, jk.vista).esqueleto(), x=500, dy=150, ajuste=0.93)
    return Plano(uid, dur, escena, actores=[(jk, enc)],
                 delante=tos(235, 590, 0.45, dur, 76, -12) + tos(800, 700, 1.0, dur, 66, 10),
                 atmosfera=nevada(4, 0.7) + atm.brillo(uid + "v", 512, 1400, 560, 380, "#5aff6a", 0.22),
                 rotulos=[rotulo("EL JOKER", 300, 88, caja="#6c2e92", t=0.3)],
                 vineta=0.7, foco=(512, 700), t_foto=0.8)


def S005():
    """El Titán por dentro: las venas verdes le suben hasta la cara y el corazón se acelera."""
    uid, dur = "S005", DUR["S005"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#07111f")
             + atm.brillo(uid + "a", 512, 850, 620, 700, "#3ee86a", 0.35))
    cuerpo = (p_("M 40 1600 Q 60 1010 330 950 L 430 900 H 600 L 700 950 Q 970 1010 990 1600 Z", "#1d2a55", 11)
              + p_("M 430 900 L 512 1100 L 600 900", "#31417a", 8)
              + p_("M 330 960 L 500 1180 M 700 960 L 530 1180", borde=12, color="#4a5ca0"))
    cabeza = (f'<g transform="translate(512 680) scale(2.45)">'
              f'{escribir([cara.cabeza(JOKER, 0.06, TOS, (0, 0), uid + "cb", 4, -1)])}</g>')
    ruta = ["M 190 1500 Q 260 1330 340 1270 T 500 1160", "M 860 1480 Q 790 1320 670 1270 T 530 1170",
            "M 500 1140 Q 470 1040 440 970 Q 400 900 376 840 Q 352 790 320 756",
            "M 524 1140 Q 560 1040 590 970 Q 640 900 660 840 Q 690 780 720 752",
            "M 440 970 Q 470 920 466 880", "M 320 756 q 6 -60 46 -92", "M 720 752 q -4 -66 -40 -96",
            "M 376 840 q -40 -10 -58 -50"]
    venas = ""
    for i, d in enumerate(ruta):
        t = 0.05 + i * 0.16
        for ancho, color in ((17, "#1f7a2a"), (8, VENENO)):
            venas += (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linecap="round" '
                      f'stroke-dasharray="700" stroke-dashoffset="700"><animate attributeName="stroke-dashoffset" '
                      f'begin="{f(t)}s" dur="0.9s" fill="freeze" values="700;0"/></path>')
    corazon = ("M 0 34 C -60 -10 -62 -54 -30 -58 C -10 -60 0 -44 0 -34 C 0 -44 10 -60 30 -58 "
               "C 62 -54 60 -10 0 34 Z")
    latido = (f'<g transform="translate(512 1170)">{atm.brillo(uid + "c", 0, 0, 160, 140, VENENO, 0.8)}<g>'
              f'{ciclo("scale", ["1", "1.35", "1", "1.22", "1"], 0.7)}<path d="{corazon}" fill="#6fe83a" '
              f'stroke="{TINTA}" stroke-width="9"/></g></g>')
    vial = mueve(jeringa_vial(822, 400, 1.15, VENENO, 0.72, 16, "TITÁN")
                 + "".join(f'<circle cx="{800 + i * 22}" cy="450" r="{8 + i * 2}" fill="#e6ffd0">'
                           f'<animate attributeName="cy" dur="{0.8 + i * .2}s" repeatCount="indefinite" values="470;370"/>'
                           f'<animate attributeName="opacity" dur="{0.8 + i * .2}s" repeatCount="indefinite" values="1;0"/></circle>'
                           for i in range(3)), [0, 0.45], ["260 -80", "0 0"], dur, LLEGA)
    todo = escala_en(cuerpo + cabeza + venas + latido, 512, 850, ["0.94", "1.07"], [0, dur], dur, "0.3 0.1 0.4 1")
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(todo + vial, None)],
                 atmosfera=atm.polvo(5, 30, VENENO), vineta=0.72, foco=(512, 800), t_foto=2.0)


def S006():
    """El Joker le mete su propia sangre a un Batman atado; las venas asoman en el cuello."""
    uid, dur = "S006", DUR["S006"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#141a38")
             + esc.ladrillos(uid, esc.X0, -200, esc.X1 - esc.X0, 1130, "#262c52", "#141830", 1.2)
             + lampara_verde(uid, 360, 300))
    medio = r(esc.X0, 930, esc.X1 - esc.X0, H, "#1e2444", 8) + p_(
        "".join(f"M {512 + (x - 512) * .5} 930 L {x} 1636 " for x in range(-600, 1700, 210)), borde=5, color="#10142c")
    silla = (p_("M 196 1270 V 690 H 500 V 1270", borde=38) + p_("M 196 1270 V 690 H 500 V 1270", borde=22, color="#7b84a8"))
    atado = POSES["sentado"].con(brazo_a=((18, -14), (-4, 30)), brazo_b=((18, -14), (-4, 30)), cabeza_baja=26,
                                 cabeza_ladeo=14, mano_a="puno", mano_b="puno")
    claves = [(1.6, {}), (2.4, {"pose": atado.con(cabeza_baja=-4, cabeza_ladeo=-6), "expresion": replace(cara.EXPRESIONES["dolor"], lagrima=0)}),
              (3.2, {"pose": atado.con(cabeza_baja=6, cabeza_ladeo=6)})]
    dormido = replace(ROTO, parpado=1, parpado_inf=0.4)
    sano = figura_en(BATMAN, atado, 345, 1290, 1.0, uid + "b", dur, 8, dormido, claves, borde="#8fa6ff", luz=1,
                     parpadeos=())
    enfermo = figura_en(BATMAN_INF, atado, 345, 1290, 1.0, uid + "bi", dur, 8, dormido, claves, borde=VENENO, luz=1,
                        parpadeos=())
    cuerdas = "".join(p_(f"M 228 {y} Q 345 {y + 34} 466 {y}", borde=22) + p_(f"M 228 {y} Q 345 {y + 34} 466 {y}", borde=13, color="#b9975a")
                      for y in (930, 975))
    alza = POSES["de_pie"].con(brazo_a=((88, 24), (150, 16)), mano_a="sujeta", brazo_b=((30, 10), (40, 60)),
                               mano_b="abierta", cabeza_ladeo=-12, torso=6)
    jk = Actor(JOKER, alza, Vista(giro=-26), SONRISA, (-0.8, 0.4), borde=VENENO, luz=-1,
               claves=[(1.8, {}), (2.6, {"pose": alza.con(cabeza_ladeo=10, torso=14), "expresion": CARCAJADA})])
    enc = Encuadre(752, 1350, 1.14)
    mx, my = enc.punto(rig.Esqueleto(JOKER, alza, jk.vista).marca("mano_a"))
    bx, by = mx - 6, my - 6
    bolsa = (r(bx - 66, by - 40, 132, 184, "#dbe4ff", 8, 30, op=0.4)
             + f'<rect x="{f(bx - 54)}" y="{f(by - 20)}" width="108" height="150" rx="22" fill="#4c1d5c">'
               f'<animate attributeName="height" dur="{f(dur)}s" fill="freeze" values="150;70"/>'
               f'<animate attributeName="y" dur="{f(dur)}s" fill="freeze" values="{f(by - 20)};{f(by + 60)}"/></rect>'
             + r(bx - 66, by - 40, 132, 184, "none", 8, 30) + r(bx - 46, by + 30, 92, 44, "#f4efe0", 6, 6)
             + texto(bx, by + 64, "JOKER", 26, "#6c2e92"))
    tubo = f"M {f(bx)} {f(by + 144)} C {f(bx - 20)} {f(by + 620)} 560 1180 420 1000"
    cable = (p_(tubo, borde=19) + p_(tubo, borde=11, color="#c8d2f0")
             + f'<path d="{tubo}" fill="none" stroke="#5c1f70" stroke-width="10" stroke-linecap="round" '
               f'stroke-dasharray="34 40"><animate attributeName="stroke-dashoffset" dur="0.6s" '
               f'repeatCount="indefinite" values="74;0"/></path>')
    escena_ = (silla + sombra(345, 1292, 220) + sano + aparece(enfermo, 2.0, 0.9) + cuerdas
               + suelto(uid + "j", jk, enc, dur) + bolsa + cable + r(392, 978, 56, 44, "#f4efe0", 7, 10))
    todo = escala_en(escena_, 450, 800, ["1", "1", "1.16"], [0, 1.9, 3.3], dur, "0.45 0 0.25 1")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(todo, None)],
                 atmosfera=atm.polvo(6, 26, "#d8ffb0") + destello(2.2, "#8dff6a", 0.22),
                 vineta=0.68, foco=(480, 800), t_foto=3.6)


def lampara_verde(uid, x, y):
    cono_ = f"M {x - 34} {y} L {x - 320} {y + 800} H {x + 320} L {x + 34} {y} Z"
    g = (p_(f"M {x} -200 V {y - 30}", borde=8) + p_(cono_, "#d8ffb0", op=0.12)
         + p_(f"M {x - 64} {y} Q {x - 56} {y - 52} {x} {y - 54} Q {x + 56} {y - 52} {x + 64} {y} Z", "#2e3a2a", 8)
         + atm.brillo(uid + "lm", x, y + 14, 150, 110, "#d0ffb0", 0.9, parpadeo=2.2)
         + f'<circle cx="{x}" cy="{y + 14}" r="20" fill="#f8ffd0" stroke="{TINTA}" stroke-width="5"/>')
    return (f'<g transform="translate({x} -200)"><g>{ciclo("rotate", ["-2", "2", "-2"], 3.2)}'
            f'<g transform="translate({-x} 200)">{g}</g></g></g>')


def S007():
    """Hospital de Gotham: las bolsas de los pacientes se van tiñendo una tras otra."""
    uid, dur = "S007", DUR["S007"]
    hz = 820
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, hz + 210, "#2a4666")
    fondo += p_("".join(f"M {x} -200 V {hz} " for x in range(-90, 1200, 190)), borde=5, color="#20385a")
    for x in (240, 786):
        cid = f"{uid}v{x}"
        fondo += (f'<clipPath id="{cid}"><rect x="{x - 130}" y="440" width="260" height="230"/></clipPath>'
                  f'<g clip-path="url(#{cid})">{r(x - 130, 440, 260, 230, "#0b1236")}'
                  f'{esc.edificios(670, x, 60, 170, "#1b2450", AMBAR, .25, x0=x - 140, x1=x + 140, ancho=(40, 70), parpadean=1)}'
                  f'{nieve(x, 40, 2, 4, 90, -0.1)}</g>'
                  + r(x - 130, 440, 260, 230, "none", 16) + p_(f"M {x} 440 V 670", borde=10))
    fondo += cartel(512, 320, ["HOSPITAL", "DE GOTHAM"], 54, "#1a1e36", "#eef4ff", "#c8303c")
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#1c2b48", 8)
    camas = ""
    for i, (x, y, s, t, pelo, col) in enumerate(((268, 880, 0.78, 0.35, "rizos", "#2a1810"),
                                                  (760, 990, 0.9, 1.1, "melena", "#7a4526"),
                                                  (350, 1190, 1.1, 1.85, "corto", "#9a9aa2"))):
        enfermo = Personaje(f"enfermo{i}", piel=("#c99a78", "#e8c0a4", "#d8b49a")[i], pelo=(pelo, col),
                            mandibula="redonda", accesorios=("ojeras",))
        cama = (r(-230, -110, 36, 250, "#8d98b8", 7, 10) + r(-200, 10, 430, 80, "#e8ecf6", 8, 24)
                + r(-190, -40, 150, 70, "#ffffff", 7, 30) + r(-200, 84, 430, 26, "#8d98b8", 7)
                + p_("M -170 110 V 165 M 200 110 V 165", borde=18, color="#8d98b8"))
        cuerpo = (f'<g>{ciclo("translate", ["0 0", "0 -6", "0 0"], 1.6, i * .4)}'
                  f'<g transform="translate(-106 -44) rotate(-16) scale(0.62)">'
                  f'{escribir([cara.cabeza(enfermo, 0.25, "dolor", (0, 0), f"{uid}e{i}", 7, -1)])}</g>'
                  + p_("M -60 -6 Q 50 -46 120 -8 Q 180 -24 232 6 V 76 H -60 Z", "#5a86b8", 8)
                  + p_("M -60 -6 Q -30 20 -58 40", borde=14, color="#cfe0ff") + "</g>")
        gota = (p_("M 190 -250 V 110 M 160 -250 H 224", borde=11, color="#8d98b8")
                + r(158, -240, 66, 96, "#dbe8ff", 6, 16)
                + f'<rect x="165" y="-150" width="52" height="0" rx="10" fill="{VENENO}">'
                  f'<animate attributeName="height" begin="{t}s" dur="0.7s" fill="freeze" values="0;80"/>'
                  f'<animate attributeName="y" begin="{t}s" dur="0.7s" fill="freeze" values="-150;-230"/></rect>'
                + aparece(atm.brillo(f"{uid}g{i}", 190, -190, 110, 120, VENENO, 0.75), t + .2, 0.4)
                + p_("M 190 -144 C 196 -60 90 -60 10 10", borde=6, color="#cfe0ff"))
        onda = "M -20 -176 h 30 l 12 -36 l 16 66 l 14 -30 h 40"
        monitor = (r(-42, -236, 140, 100, "#0c1426", 7, 10)
                   + f'<path d="{onda}" fill="none" stroke="{VENENO}" stroke-width="7" stroke-dasharray="220" '
                     f'stroke-linejoin="round"><animate attributeName="stroke-dashoffset" dur="0.9s" '
                     f'repeatCount="indefinite" values="220;0;-220"/></path>')
        camas += f'<g transform="translate({x} {y}) scale({s})">{monitor}{cama}{cuerpo}{gota}</g>'
    todo = escala_en(camas, 512, 900, ["1.08", "1"], [0, dur], dur, "0.2 0.6 0.4 1")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(todo, None)],
                 atmosfera=destello(1.85, "#8dff6a", 0.16), vineta=0.55, foco=(512, 800), t_foto=2.9)


def S008():
    """Primer plano de Ra's al Ghul: abre los ojos, iluminado desde abajo por el Pozo."""
    uid, dur = "S008", DUR["S008"]
    esc_ = cueva(uid, 1100)
    base = POSES["de_pie"].con(cabeza_baja=10)
    cerrado = replace(SERIO, parpado=1, parpado_inf=0.4)
    ra = Actor(RAS, base, Vista(giro=10, picado=-8), cerrado, (0, 0), borde=VENENO, luz=1, parpadeos=(),
               claves=[(0.45, {}), (0.95, {"expresion": SERIO, "pose": base.con(cabeza_baja=4)}),
                       (1.7, {}), (2.3, {"pose": base.con(cabeza_baja=12, cabeza_giro=-10), "expresion": "desprecio"})])
    enc = encuadrar("primer", ra.esqueleto(), x=512, dy=170, ajuste=0.9)
    enc0 = escala_en(suelto(uid + "r", ra, enc, dur), 512, 800, ["0.9", "1.06"], [0, dur], dur, "0.2 0.6 0.4 1")
    return Plano(uid, dur, esc_, actores=[(enc0, None)],
                 atmosfera=atm.brillo(uid + "l", 512, 1500, 650, 520, "#5cff8a", 0.4) + atm.polvo(8, 36, VENENO)
                 + destello(0.9, "#8dff6a", 0.22),
                 rotulos=[rotulo("RA'S AL GHUL", 300, 84, caja="#2f7a45", t=0.7)],
                 vineta=0.7, foco=(512, 760), t_foto=2.0)


def S009():
    """Ra's emerge del Pozo de Lázaro, renovado."""
    uid, dur = "S009", DUR["S009"]
    escena = cueva(uid, 830)
    abre = POSES["de_pie"].con(brazo_a=((20, 10), (30, 30)), brazo_b=((20, 10), (30, 30)), mano_a="abierta",
                               mano_b="abierta", cabeza_baja=8)
    alza = abre.con(brazo_a=((76, 20), (108, 20)), brazo_b=((76, 20), (108, 20)), cabeza_baja=-10)
    ra = Actor(RAS, alza, Vista(giro=6, picado=-8), replace(SERIO, parpado=1, parpado_inf=.4), borde=VENENO, luz=1,
               parpadeos=(), claves=[(1.0, {"pose": abre}), (2.1, {"pose": alza, "expresion": SERIO})])
    sube = mueve(suelto(uid + "r", ra, Encuadre(512, 1190, 0.98), dur), [0, 0.1, 2.0],
                 ["0 470", "0 470", "0 0"], dur, "0.25 0.6 0.35 1")
    corte = (f'<clipPath id="{uid}agua"><path d="M -140 -200 H 1164 V 1090 H 800 Q 512 1190 224 1090 H -140 Z"/></clipPath>'
             f'<g clip-path="url(#{uid}agua)">{sube}</g>')
    ondas = "".join(
        f'<ellipse cx="512" cy="1100" rx="100" ry="26" fill="none" stroke="#eaffea" stroke-width="8" opacity="0">'
        f'<animate attributeName="rx" begin="{t}s" dur="1.6s" repeatCount="indefinite" values="130;340"/>'
        f'<animate attributeName="ry" begin="{t}s" dur="1.6s" repeatCount="indefinite" values="32;84"/>'
        f'<animate attributeName="opacity" begin="{t}s" dur="1.6s" repeatCount="indefinite" values="0.9;0"/></ellipse>'
        for t in (0.0, 0.55, 1.1))
    columna = (f'<defs><linearGradient id="{uid}col" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{VENENO}" '
               f'stop-opacity="0.7"/><stop offset="1" stop-color="{VENENO}" stop-opacity="0"/></linearGradient></defs>'
               f'<path d="M 300 1090 L 330 200 H 694 L 724 1090 Z" fill="url(#{uid}col)"/>')
    escena.medio += pozo(uid, 512, 1090, 370) + columna
    return Plano(uid, dur, escena, actores=[(corte + ondas, None)],
                 atmosfera=atm.polvo(9, 46, VENENO, 300, 1100) + destello(2.0, "#c8ffc8", 0.35),
                 rotulos=[rotulo("POZO DE LÁZARO", 300, 76, caja="#2f7a45", t=0.6)],
                 vineta=0.62, foco=(512, 850), t_foto=2.8)


def S010():
    """Batman mezcla su sangre en el laboratorio: el vial pasa de oscuro a luminoso."""
    uid, dur = "S010", DUR["S010"]
    escena = cueva(uid, 900)
    escena.medio += pozo(uid, 850, 900, 220)
    sube = POSES["de_pie"].con(brazo_b=((34, 30), (108, 70)), mano_b="sujeta", brazo_a=((20, 30), (-30, 90)),
                               mano_a="puno", cabeza_baja=14, cabeza_giro=14)
    bajo = sube.con(brazo_b=((18, 20), (30, 70)), cabeza_baja=22)
    bm = Actor(BATMAN_INF, sube, Vista(giro=14), SERIO, (0.6, 0.4), borde=VENENO, luz=1, parpadeos=(2.4,),
               claves=[(0.1, {"pose": bajo}), (1.0, {"pose": sube}), (2.2, {}),
                       (2.8, {"pose": sube.con(cabeza_baja=4, cabeza_giro=4), "mirada": (0.3, 0)})])
    enc = encuadrar("medio", bm.esqueleto(), x=420, ajuste=0.93, dy=50)
    mano = enc.punto(bm.esqueleto().marca("mano_b"))
    abajo = enc.punto(Actor(BATMAN_INF, bajo, bm.vista).esqueleto().marca("mano_b"))
    cambia = (f'<animate attributeName="fill" begin="1.25s" dur="0.7s" fill="freeze" values="#6c2440;#7fe8ff"/>')
    vial = (aparece(atm.brillo(uid + "vl", mano[0], mano[1] - 70, 230, 230, "#8ff0ff", 0.9), 1.3, 0.6)
            + jeringa_vial(mano[0], mano[1] - 74, 0.9, "#6c2440", 0.66, 8, "", cambia))
    vial = mueve(vial, [0, 0.1, 1.0], [f"{f(abajo[0] - mano[0])} {f(abajo[1] - mano[1])}"] * 2 + ["0 0"], dur)
    mesa = r(esc.X0, 1200, esc.X1 - esc.X0, H, "#3a2c3a", 9) + r(esc.X0, 1190, esc.X1 - esc.X0, 40, "#6a5262", 8)
    for x, h, c in ((720, 170, VENENO), (850, 120, "#ffb83d"), (140, 130, "#7fe8ff")):
        mesa += (p_(f"M {x - 20} {1196 - h} V {1196 - h * .6} L {x - 62} 1196 H {x + 62} L {x + 20} {1196 - h * .6} V {1196 - h} Z",
                    "#cfe0ff", 7, op=0.5)
                 + p_(f"M {x - 42} {1196 - h * .3} H {x + 42} L {x + 56} 1192 H {x - 56} Z", c)
                 + atm.humo(f"{uid}hm{x}", x, 1196 - h, c, 4, 180, 2.4, 0.7))
    return Plano(uid, dur, escena, actores=[(bm, enc)], delante=vial + mesa,
                 atmosfera=atm.polvo(10, 26, "#c8ffd8") + destello(1.5, "#bff6ff", 0.3),
                 vineta=0.6, foco=(520, 760), t_foto=2.6)


def S011():
    """Bebe una dosis y guarda la última en el cinturón."""
    uid, dur = "S011", DUR["S011"]
    escena = cueva(uid, 900)
    base = POSES["de_pie"].con(cabeza_baja=2)
    bm = Actor(BATMAN_INF, base, Vista(giro=24), SERIO, (0, 0), borde=VENENO, luz=1, parpadeos=(),
               claves=[(0.15, {}), (0.6, {"pose": base.con(cabeza_baja=-18, cabeza_ladeo=-10),
                                          "expresion": replace(SERIO, parpado=1, parpado_inf=.4, boca_abajo=10)})])
    enc = encuadrar("primer", bm.esqueleto(), x=470, dy=90, ajuste=0.9)
    boca = enc.punto(bm.esqueleto().marca("cabeza"))
    bx, by = boca[0] + 40 * enc.s, boca[1] + 66 * enc.s
    vacia = (f'<animate attributeName="height" begin="0.55s" dur="0.6s" fill="freeze" values="125;12"/>'
             f'<animate attributeName="y" begin="0.55s" dur="0.6s" fill="freeze" values="-33;80"/>')
    vial = mueve(f'<g transform="translate({f(bx + 80)} {f(by + 20)}) rotate(-66)">'
                 f'{jeringa_vial(0, -26, 0.95, "#7fe8ff", 0.66, 0, "", vacia)}</g>'
                 + guante(bx + 190, by + 70, 1.35, -58),
                 [0, 0.45], ["150 420", "0 0"], dur, LLEGA)
    bebe = suelto(uid + "b", bm, enc, dur) + vial
    # segundo momento: el cinturón
    fondo2 = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#08150f") + atm.brillo(uid + "k", 512, 760, 640, 600, "#3ee86a", 0.35))
    torso = (p_("M -140 -200 H 1164 V 1650 H -140 Z", "#666c7e")
             + p_("M -140 -200 H 90 Q 170 500 40 1650 H -140 Z M 1164 -200 H 934 Q 854 500 984 1650 H 1164 Z", "#1c2040", 11)
             + p_("M 512 -40 V 560 M 250 330 Q 390 450 512 360 Q 634 450 774 330", borde=15, color="#454b5c")
             + p_("M 330 540 Q 420 600 500 560 M 694 540 Q 604 600 524 560 M 340 690 Q 420 740 500 710 M 684 690 Q 604 740 524 710",
                  borde=11, color="#525869")
             + p_("M 90 830 Q 512 910 934 830 L 938 1040 Q 512 1130 86 1040 Z", AMBAR, 12)
             + p_("M 90 1060 Q 512 1150 934 1060 L 960 1650 H 64 Z", "#4b5061", 11))
    bolsas = "".join(r(x, 858, 128, 210, "#c8862a", 10, 22) + r(x + 14, 878, 100, 42, "#e8a83c", 6, 12)
                     for x in (150, 746))
    hueco = r(420, 900, 190, 56, "#4a2c10", 9, 20)
    frente_bolsa = (r(398, 940, 234, 230, "#d89430", 11, 30) + r(422, 960, 186, 52, "#f0b445", 7, 16)
                    + murcielago(515, 1094, 0.66, "#5a3408"))
    ultima = mueve(jeringa_vial(515, 770, 1.45, "#7fe8ff", 0.66) + guante(515, 500, 2.0, 0)
                   + p_("M 410 530 Q 396 640 436 668 M 620 530 Q 634 640 594 668", borde=54)
                   + p_("M 410 530 Q 396 640 436 668 M 620 530 Q 634 640 594 668", borde=40, color="#171a29"),
                   [0, 1.35, 2.3], ["150 -330", "150 -330", "0 70"], dur, "0.45 0 0.3 1")
    guarda = (fondo2 + torso + bolsas + hueco
              + atm.brillo(uid + "vv", 515, 800, 260, 260, "#8ff0ff", 0.75)
              + f'<clipPath id="{uid}in"><rect x="-200" y="-400" width="1400" height="1345"/></clipPath>'
                f'<g clip-path="url(#{uid}in)">{ultima}</g>' + frente_bolsa)
    return Plano(uid, dur, escena, actores=[(bebe + aparece(guarda, 1.3, 0.18), None)],
                 atmosfera=atm.polvo(11, 24, "#c8ffd8") + destello(1.3, "#bff6ff", 0.3),
                 rotulos=[rotulo("LA ÚLTIMA DOSIS", 300, 74, caja="#2a8aa8", t=1.6)],
                 camara=0, vineta=0.62, foco=(512, 700), t_foto=2.55)


def S012():
    """Hugo Strange, en su torre, pulsa el botón y los misiles se alzan tras el cristal."""
    uid, dur = "S012", DUR["S012"]
    hz = 940
    vista = (noche(uid, hz, 22, (190, 470, 46)) + gotico(uid, hz, 57, "#131a44", (80, 260))
             + muro(esc.X0, hz - 30, esc.X1 - esc.X0, 120, "#3a4374", 0.6))
    for i, (x, t) in enumerate(((150, 1.6), (850, 1.9), (290, 2.4), (730, 2.7))):
        vista += mueve(atm.humo(f"{uid}h{i}", x, hz + 40, "#c8cce0", 5, 200, 1.8, 1.0) + misil(x, hz - 60, 0.8, 0),
                       [0, t, t + 1.7], ["0 260", "0 260", "0 -900"], dur, "0.5 0 0.8 0.5")
    vista += aparece(atm.brillo(uid + "fu", 512, hz, 700, 300, "#ff7a2a", 0.6), 1.6, 0.4)
    marco = p_("M -140 -200 H 1164 V 180 H -140 Z", "#1b1e2e", 9) + p_(
        "M 120 180 V 1000 M 904 180 V 1000 M -140 1000 H 1164", borde=30, color="#2b2f45")
    base = POSES["de_pie"].con(brazo_a=((14, -14), (-30, 10)), brazo_b=((16, 8), (10, 30)), mano_a="puno", cabeza_baja=6)
    dedo = base.con(brazo_b=((34, 34), (30, 80)), mano_b="senala", torso=12, cabeza_baja=12)
    st = Actor(STRANGE, dedo, Vista(giro=-10, picado=-13), "desprecio", (0, 0.3), borde="#ff8a3d", luz=1,
               claves=[(0.1, {"pose": base}), (0.9, {}), (1.45, {"pose": dedo, "expresion": SERIO}),
                       (2.4, {}), (3.0, {"pose": dedo.con(cabeza_baja=4, cabeza_ladeo=-6),
                                          "expresion": replace(cara.EXPRESIONES["desprecio"], comisura_a=-10,
                                                               comisura_b=-20, boca_ancho=38),
                                          "mirada": (0, 0)})])
    enc = encuadrar("contrapicado", st.esqueleto(), x=470, ajuste=0.93, dy=190)
    consola = (p_("M -140 1210 L 60 1120 H 964 L 1164 1210 V 1650 H -140 Z", "#3a3f58", 10)
               + "".join(r(x, 1145, 60, 26, c, 5, 8) for x, c in ((110, VENENO), (200, AMBAR), (780, AMBAR), (870, "#7fe8ff"))))
    px, py = enc.punto(st.esqueleto().marca("mano_b"))
    boton = (f'<ellipse cx="{f(px)}" cy="{f(py + 78)}" rx="92" ry="34" fill="#8d93a8" stroke="{TINTA}" stroke-width="9"/>'
             f'<ellipse cx="{f(px)}" cy="{f(py + 58)}" rx="66" ry="28" fill="{ROJO}" stroke="{TINTA}" stroke-width="8"/>'
             + aparece(atm.brillo(uid + "bt", px, py + 50, 220, 140, ROJO, 0.9), 1.45, 0.1))
    return Plano(uid, dur, esc.Capas(vista, marco, ""), actores=[(consola + boton, None), (st, enc)],
                 atmosfera=destello(1.45, "#ff5a4a", 0.35), rotulos=[rotulo("HUGO STRANGE", 300, 80, t=0.4)],
                 vineta=0.6, foco=(512, 720), t_foto=3.0)


def S013():
    """Los misiles caen sobre los presos; Batman golpea la consola y revientan en el aire."""
    uid, dur = "S013", DUR["S013"]
    hz = 930
    fondo = noche(uid, hz, 33) + foco(uid + "f", 140, hz, -5, 40, 1000, 2.4) + gotico(uid, hz, 61, "#121a46")
    medio = muro(esc.X0, hz - 20, esc.X1 - esc.X0, 110, "#3a4374", 0.6) + r(esc.X0, hz + 90, esc.X1 - esc.X0, H, "#1b2148", 8)
    corte = 2.15
    cielo_ = ""
    for i, (x, y, s) in enumerate(((270, 520, 0.95), (600, 400, 0.75), (860, 580, 0.85))):
        estela = p_(f"M {x + 90} {y - 250} L {x + 260} {y - 720}", borde=int(46 * s), color="#c8cce0", op=0.4)
        caen = mueve(estela + misil(x, y, s, 200), [0, corte], ["170 -470", "-20 60"], dur, "0.2 0.3 0.6 0.8")
        cielo_ += f'<g>{caen}<set attributeName="opacity" to="0" begin="{f(corte + i * .14)}s" fill="freeze"/></g>'
        bum = estrella(x - 20, y + 60, 1.25 * s)
        cielo_ += estampa(f'<g>{atm.brillo(f"{uid}e{i}", x - 20, y + 60, 240, 220, "#ffb03a", 0.8)}{bum}</g>',
                          x - 20, y + 60, corte + i * .14, dur, 0.3, 0.25)
    pide = POSES["de_pie"].con(brazo_b=((96, 20), (176, 10)), mano_b="puno", brazo_a=((20, 30), (-20, 80)),
                               mano_a="puno", torso=4, cabeza_giro=10)
    golpe = pide.con(brazo_b=((34, 50), (50, 66)), torso=24, cabeza_baja=14, cabeza_giro=16)
    bm = Actor(BATMAN, golpe, Vista(giro=34), SERIO, (0.6, 0.2), borde="#ff8a3d", luz=1,
               claves=[(0.5, {"pose": pide.con(brazo_b=((60, 20), (80, 30)))}), (1.5, {"pose": pide}),
                       (corte - 0.1, {"pose": golpe}), (2.9, {}), (3.4, {"pose": golpe.con(cabeza_baja=2, cabeza_giro=-20),
                                                                          "mirada": (-0.2, -0.3)})])
    enc = Encuadre(330, 1500, 1.12)
    px, py = enc.punto(rig.Esqueleto(BATMAN, golpe, bm.vista).marca("mano_b"))
    consola = (p_(f"M {f(px - 210)} {f(py + 74)} L {f(px - 150)} {f(py + 30)} H {f(px + 250)} L {f(px + 310)} {f(py + 74)} V 1650 "
                  f"H {f(px - 210)} Z", "#3a3f58", 10)
               + cartel(px + 50, py + 140, ["ABORTAR"], 52, "#ffffff", "#c8303c", "#ffd23a")
               + f'<ellipse cx="{f(px)}" cy="{f(py + 44)}" rx="80" ry="30" fill="{ROJO}" stroke="{TINTA}" stroke-width="8"/>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=cielo_,
                 actores=[(consola, None), (bm, enc)], delante=aparece(estrella(px, py + 24, 0.55), corte - .05, 0.05, 1),
                 atmosfera=nevada(13, 0.8) + destello(corte, "#ffd9a0", 0.6, 0.45), vineta=0.58, foco=(520, 760),
                 t_foto=2.85)


def silla_trono(x, y, s=1.0):
    g = (p_("M -150 0 V -560 Q 0 -660 150 -560 V 0", "#4a2066", 10)
         + p_("M -116 -200 V -530 Q 0 -600 116 -530 V -200 Z", "#7a2a3c", 8)
         + r(-190, -200, 380, 60, "#c8902c", 8, 20) + p_("M -170 -140 V 0 M 170 -140 V 0", borde=34, color="#c8902c"))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def S014():
    """Sobre el hombro de Batman: al fondo del escenario, el Joker en su trono."""
    uid, dur = "S014", DUR["S014"]
    escena = teatro(uid, 920)
    escena.fondo += cartel(512, 330, ["TEATRO", "MONARCH"], 62, "#ffe9b0", "#2a0d1c", "#ffd23a")
    trono = silla_trono(640, 1075, 0.72)
    sentado = POSES["sentado"].con(brazo_a=((40, 20), (-20, 70)), cabeza_ladeo=10, cabeza_baja=8)
    jk = figura_en(JOKER, sentado, 640, 1095, 0.66, uid + "j", dur, -8, DEBIL, borde=VENENO, luz=1,
                   claves=[(1.2, {}), (1.8, {"pose": sentado.con(cabeza_ladeo=-10, cabeza_baja=-4), "expresion": SONRISA})])
    luz_ = cono(uid + "c", 640, 1090, 220, t=0.45)
    andar = POSES["caminar"]
    bm = figura_en(BATMAN, andar.con(cabeza_baja=4), 290, 1800, 1.5, uid + "b", dur, 166, SERIO,
                   borde="#ffd98a", luz=1, parpadeos=(),
                   claves=[(0.6, {"pose": POSES["decidido"].con(cabeza_giro=8)}), (1.6, {}),
                           (2.2, {"pose": POSES["decidido"].con(cabeza_giro=20)})])
    bm = mueve(bm, [0, 1.0], ["-90 40", "0 0"], dur, LLEGA)
    todo = luz_ + trono + jk
    todo = escala_en(todo, 640, 860, ["0.92", "1.1"], [0, dur], dur, "0.3 0.1 0.4 1")
    return Plano(uid, dur, escena, actores=[(todo, None), (bm, None)],
                 atmosfera=atm.polvo(14, 40, "#ffe9b0", 300, 1100), vineta=0.66, foco=(620, 800), t_foto=2.0)


def silla_ruedas(x, y, s, delante=False):
    if not delante:
        g = p_("M -120 -130 V -420 M 120 -130 V -420", borde=24, color="#5a627e") + r(-120, -400, 240, 190, "#2a2f45", 9, 20)
    else:
        g = ""
        for lado in (-1, 1):
            g += (f'<circle cx="{lado * 165}" cy="-105" r="105" fill="none" stroke="{TINTA}" stroke-width="34"/>'
                  f'<circle cx="{lado * 165}" cy="-105" r="105" fill="none" stroke="#8d98b8" stroke-width="18"/>'
                  + p_(f"M {lado * 165} -205 V -5 M {lado * 165 - 100} -105 h 200", borde=8, color="#8d98b8"))
        g += p_("M -150 -170 H 150", borde=20, color="#5a627e")
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def S015():
    """Dos Jokers en escena: uno sano bailando y otro enfermo en silla de ruedas."""
    uid, dur = "S015", DUR["S015"]
    escena = teatro(uid, 880)
    baila = POSES["de_pie"].con(brazo_a=((80, 10), (132, 20)), brazo_b=((64, 30), (84, 40)), mano_a="abierta",
                                mano_b="abierta", ladeo=-8, cabeza_ladeo=-12, pierna_a=((16, 0), (6, 0)),
                                pierna_b=((16, 0), (6, 0)))
    sano = figura_en(JOKER_SANO, baila, 305, 1230, 0.92, uid + "s", dur, 14, CARCAJADA, borde="#ffd98a", luz=1,
                     claves=[(0.5, {"pose": baila.con(ladeo=8, cabeza_ladeo=12, brazo_a=baila.brazo_b, brazo_b=baila.brazo_a)}),
                             (1.1, {"pose": baila}), (1.8, {"pose": baila.con(ladeo=6, cabeza_ladeo=8)}),
                             (2.5, {"pose": baila})])
    sentado = POSES["sentado"].con(cabeza_baja=20, cabeza_ladeo=12, torso=8)
    enfermo = figura_en(JOKER, sentado, 718, 1220, 0.88, uid + "e", dur, -12, DEBIL, borde=VENENO, luz=-1,
                        claves=[(1.6, {}), (1.95, {"pose": sentado.con(torso=26, cabeza_baja=28), "expresion": TOS}),
                                (2.5, {"pose": sentado, "expresion": DEBIL})])
    grupo2 = silla_ruedas(718, 1225, 0.9) + enfermo + silla_ruedas(718, 1225, 0.9, True)
    uno = cono(uid + "a", 305, 1230, 220, t=None) + sombra(305, 1232, 160) + sano
    dos = cono(uid + "b", 718, 1225, 220, "#c8ffb0", 0.3, 0.9) + aparece(grupo2, 0.9, 0.15)
    signo = estampa(texto(512, 540, "¿?", 170, "#ffd23a", 26), 512, 480, 1.5, dur, 2.2)
    return Plano(uid, dur, escena, actores=[(uno + dos + signo, None)],
                 atmosfera=atm.polvo(15, 36, "#ffe9b0", 300, 1100) + destello(0.9, "#ffffff", 0.3),
                 vineta=0.6, foco=(512, 800), t_foto=2.2)


def S016():
    """El «Joker sano» se derrite y detrás se levanta Clayface."""
    uid, dur = "S016", DUR["S016"]
    escena = teatro(uid, 1000)
    escena.frente = ""
    abre = POSES["de_pie"].con(brazo_a=((60, 10), (100, 20)), brazo_b=((60, 10), (100, 20)), mano_a="abierta",
                               mano_b="abierta")
    joker_ = figura_en(JOKER_SANO, abre, 512, 1300, 1.0, uid + "j", dur, 0, CARCAJADA, borde="#ffd98a",
                       luz=1, picado=-12, parpadeos=())
    derrite = (f'<g transform="translate(512 1300)"><g>{transforma("scale", [0, 0.45, 1.25], ["1 1", "1 1", "1.7 0.08"], dur, ARRANCA)}'
               f'<g transform="translate(-512 -1300)">{capa_opaca(joker_, 1.15, 0, 0.15)}</g></g></g>')
    gigante = (f'<g transform="translate(512 1310)"><g>{transforma("scale", [0, 0.7, 1.55, 1.8], ["1.1 0.04", "1.1 0.04", "0.96 1.08", "1 1"], dur, "0.3 0.4 0.4 1")}'
               f'<g transform="translate(-512 -1310)">{aparece(barro(uid, 512, 1310, 1.07), 0.7, 0.12)}</g></g></g>')
    return Plano(uid, dur, escena,
                 actores=[(charco(512, 1310, 330) + gigante + derrite, None)],
                 atmosfera=atm.brillo(uid + "s", 512, 1500, 600, 400, "#ff9a4a", 0.25) + destello(0.7, "#ffcf90", 0.3),
                 rotulos=[rotulo("CLAYFACE", 300, 100, color="#ffffff", caja="#8a5a32", t=1.5)],
                 vineta=0.68, foco=(512, 850), t_foto=2.3)


def S017():
    """Primer plano: el barro toma la cara del Joker y se pinta de un Joker sano."""
    uid, dur = "S017", DUR["S017"]
    escena = teatro(uid, 1000)
    escena.frente = ""
    psi, cx, cy, s = 0.05, 470, 860, 2.4

    def cab(p, expr, id_):
        return (f'<g transform="translate({cx} {cy}) scale({s})">'
                f'{escribir([cara.cabeza(p, psi, expr, (0, 0), id_, 4, -1)])}</g>')

    hombros_barro = (f'<path d="M 60 1600 Q 80 1180 300 1110 Q 390 1090 390 1000 H 560 Q 560 1090 650 1110 Q 880 1180 900 1600 Z" '
                     f'fill="#8a5a32" stroke="{TINTA}" stroke-width="12">'
                     + ciclo_attr("d", ["M 60 1600 Q 80 1180 300 1110 Q 390 1090 390 1000 H 560 Q 560 1090 650 1110 Q 880 1180 900 1600 Z",
                                        "M 40 1600 Q 110 1150 290 1130 Q 400 1070 380 1000 H 566 Q 540 1070 660 1096 Q 860 1200 920 1600 Z",
                                        "M 60 1600 Q 80 1180 300 1110 Q 390 1090 390 1000 H 560 Q 560 1090 650 1110 Q 880 1180 900 1600 Z"], 1.6)
                     + "</path>")
    traje = (p_("M 60 1600 Q 80 1180 300 1110 L 400 1060 L 475 1220 L 560 1060 L 660 1110 Q 880 1180 900 1600 Z", "#6c2e92", 12)
             + p_("M 400 1060 L 475 1220 L 560 1060 Z", "#e8d65a", 8) + p_("M 462 1100 H 492 L 510 1300 L 478 1350 L 448 1300 Z", "#2f8f4e", 8)
             + p_("M 400 1060 L 330 1180 L 475 1350 M 560 1060 L 626 1180 L 475 1350", borde=12, color="#3d1656"))
    barro_ = hombros_barro + cab(JOKER_BARRO, CARCAJADA, uid + "cb")
    bultos = "".join(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="#8a5a32" stroke="{TINTA}" stroke-width="8">'
                     f'<animate attributeName="r" dur="{d}s" repeatCount="indefinite" values="{rad};{rad * 1.45};{rad}"/>'
                     f'<animate attributeName="opacity" begin="1.4s" dur="0.6s" fill="freeze" values="1;0"/></circle>'
                     for x, y, rad, d in ((245, 760, 40, 0.8), (690, 700, 34, 1.1), (660, 1010, 44, 0.9), (290, 1030, 30, 1.3)))
    real = traje + cab(JOKER_SANO, SONRISA, uid + "cj")
    ola = (f'<clipPath id="{uid}ola"><rect x="-200" y="1640" width="1500" height="1700">'
           f'<animate attributeName="y" begin="1.2s" dur="1.5s" fill="freeze" calcMode="spline" keyTimes="0;1" '
           f'keySplines="0.45 0 0.55 1" values="1600;200"/></rect></clipPath>')
    linea = mueve(p_("M 90 0 Q 180 -34 270 0 T 450 0 T 630 0 T 850 0", borde=22, color="#ffd98a"),
                  [0, 1.2, 2.7], ["0 1650", "0 1600", "0 200"], dur)
    cambia = (bultos + ola + f'<g clip-path="url(#{uid}ola)">{real}</g>'
              + f'<g>{linea}<set attributeName="opacity" to="0" begin="2.7s" fill="freeze"/></g>')
    figura_ = escala_en(barro_ + cambia, cx, 860, ["0.95", "1.06"], [0, dur], dur, "0.3 0.1 0.4 1")
    foto = (r(686, 270, 222, 300, "#f4efe0", 8, 10) + r(702, 286, 190, 214, "#1c2c4a")
            + f'<g transform="translate(798 412) scale(0.68)">{escribir([cara.cabeza(JOKER, -0.1, TOS, (0, 0), uid + "ft", 6, -1)])}</g>'
            + texto(797, 548, "EL REAL", 34, "#1a1e36"))
    foto = estampa(f'<g transform="rotate(6 797 420)">{foto}</g>', 797, 420, 2.3, dur, 2.0)
    return Plano(uid, dur, escena, actores=[(figura_ + foto, None)],
                 atmosfera=atm.polvo(16, 30, "#ffe9b0", 300, 1100) + destello(2.7, "#fff0c0", 0.35),
                 vineta=0.66, foco=(470, 830), t_foto=3.3)


def S018():
    """Batman derriba a Clayface; detrás, a traición, asoma el Joker con la navaja."""
    uid, dur = "S018", DUR["S018"]
    escena = teatro(uid, 920)
    escena.frente = ""
    carga = POSES["punetazo"].con(brazo_b=((40, -20), (30, 60)), torso=-4)
    pega = POSES["punetazo"].con(brazo_b=((60, 70), (86, 88)), torso=18)
    bm = Actor(BATMAN, carga, Vista(giro=52), "furia", (0.6, 0), borde="#ffd98a", luz=1,
               claves=[(0.25, {}), (0.6, {"pose": pega}), (1.6, {}),
                       (2.1, {"pose": POSES["decidido"].con(cabeza_baja=8), "expresion": SERIO, "mirada": (0.3, 0.3)})])
    enc = Encuadre(500, 1270, 1.0)
    cae = (f'<g transform="translate(786 1260)"><g>{transforma("scale", [0, 0.6, 1.5], ["1 1", "1 1", "1.5 0.1"], dur, ARRANCA)}'
           f'<g transform="translate(-786 -1260)">{capa_opaca(barro(uid, 786, 1260, 0.66, True, False), 1.35, 0, 0.2)}</g></g></g>')
    resto = aparece(charco(780, 1262, 210) + "".join(
        f'<circle cx="{x}" cy="{y}" r="{rad}" fill="#8a5a32" stroke="{TINTA}" stroke-width="7"/>'
        for x, y, rad in ((600, 1310, 22), (920, 1190, 18), (650, 1200, 14))), 1.1, 0.3)
    salpica = "".join(mueve(f'<circle cx="700" cy="860" r="{18 + i % 3 * 8}" fill="#8a5a32" stroke="{TINTA}" stroke-width="7"/>',
                            [0, 0.6, 1.3], ["0 0", "0 0", f"{dx} {dy}"], dur, LLEGA)
                      for i, (dx, dy) in enumerate(((150, -260), (240, -80), (60, -330), (210, 180), (-20, -200))))
    salpica = f'<g opacity="0"><set attributeName="opacity" to="1" begin="0.6s" end="1.4s"/>{salpica}</g>'
    golpe = f'<g opacity="0"><set attributeName="opacity" to="1" begin="0.6s" dur="0.3s"/>{estrella(760, 830, 1.3)}</g>'
    acecha = POSES["de_pie"].con(torso=12, brazo_a=((104, 10), (166, 10)), mano_a="puno", cabeza_baja=12)
    jk = Actor(JOKER, acecha, Vista(giro=40), SONRISA, (0.7, 0.2), borde=VENENO, luz=1, penumbra=0.25, parpadeos=())
    jenc = Encuadre(250, 1200, 0.92)
    mx, my = jenc.punto(jk.esqueleto().marca("mano_a"))
    hoja = (p_(f"M {f(mx - 10)} {f(my - 20)} L {f(mx + 44)} {f(my - 118)} L {f(mx + 30)} {f(my - 14)} Z", "#e8f0ff", 8)
            + estampa(estrella(mx + 44, my - 118, 0.42, "#ffffff"), mx + 44, my - 118, 2.3, dur, 2.4, 0.2))
    traidor = mueve(suelto(uid + "j", jk, jenc, dur) + hoja, [0, 1.55, 2.25], ["-420 0", "-420 0", "0 0"], dur, LLEGA)
    return Plano(uid, dur, escena,
                 actores=[(resto + cae + salpica + traidor + sombra(500, 1272, 190), None), (bm, enc), (golpe, None)],
                 mover=ciclo_una([0, 0.6, 0.68, 0.76, 0.86], ["0 0", "0 0", "-18 6", "12 -4", "0 0"], dur),
                 atmosfera=destello(0.6, "#fff0c0", 0.5), vineta=0.62, foco=(512, 850), t_foto=2.7)


def ciclo_una(tiempos, valores, dur):
    return transforma("translate", tiempos, valores, dur)


def fragmentos(uid, x, y, t, dur):
    """El vial hecho añicos: cristales y líquido que salta."""
    out = aparece(f'<path d="M {x - 250} {y + 20} Q {x - 190} {y - 50} {x - 100} {y - 14} Q {x - 40} {y - 66} {x + 30} {y - 24} '
                  f'Q {x + 140} {y - 62} {x + 190} {y - 4} Q {x + 290} {y + 20} {x + 170} {y + 54} Q {x + 30} {y + 90} {x - 120} {y + 62} '
                  f'Q {x - 280} {y + 60} {x - 250} {y + 20} Z" fill="#7fe8ff" stroke="{TINTA}" stroke-width="9"/>'
                  f'<ellipse cx="{x - 60}" cy="{y + 10}" rx="90" ry="14" fill="#e8fcff"/>', t, 0.12)
    rnd = random.Random(19)
    for i in range(16):
        a = math.pi * (1.02 + 0.96 * i / 15)
        d = rnd.uniform(170, 390)
        dx, dy = d * math.cos(a), d * math.sin(a) * 0.9
        cae = y + rnd.uniform(-20, 80)
        forma = (f'<path d="M -30 10 L 4 -34 L 24 18 Z" fill="#e4f4ff" stroke="{TINTA}" stroke-width="7"/>' if i % 2 else
                 f'<circle r="{f(rnd.uniform(10, 24))}" fill="#7fe8ff" stroke="{TINTA}" stroke-width="6"/>')
        pos = [f"{x} {y}", f"{x} {y}", f"{f(x + dx * .7)} {f(y + dy)}", f"{f(x + dx)} {f(cae)}"]
        out += (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{t}s" fill="freeze"/>'
                f'<g>{transforma("translate", [0, t, t + .3, t + .75], pos, dur, [SUAVE, LLEGA, ARRANCA])}{forma}</g></g>')
    return out


def S019():
    """La puñalada (un destello) y el vial de la cura que cae y se rompe."""
    uid, dur = "S019", DUR["S019"]
    suelo = 1090
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#140a22")
             + atm.brillo(uid + "l", 512, suelo, 620, 420, "#ffd9a0", 0.35))
    medio = r(esc.X0, 960, esc.X1 - esc.X0, H, "#4a2f22", 9) + p_(
        "".join(f"M {512 + (x - 512) * .5} 960 L {x} 1636 " for x in range(-600, 1700, 190)), borde=6, color="#2a180e")
    tajo = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="0.12s" dur="0.42s"/>'
            f'<path d="M 90 760 Q 420 330 930 300 Q 500 420 90 760 Z" fill="#ffffff"/>{estrella(720, 345, 1.0, "#ffffff")}</g>')
    brazo = (atm.brillo(uid + "m", 260, 380, 330, 230, "#8fa6ff", 0.6)
             + p_("M -200 170 L 250 330 L 210 470 L -200 420 Z", "#3a4266", 11)
             + p_("M 40 250 l 44 -70 l 36 96 M 130 284 l 50 -66 l 30 98", "#171a29", 9)
             + p_("M 240 322 Q 330 300 366 350 L 420 330 Q 450 350 414 382 L 370 396 L 452 412 Q 470 448 420 450 "
                  "L 350 440 L 410 482 Q 412 514 372 504 L 300 468 Q 250 488 204 466 Z", "#4a5482", 10))
    mano = mueve(brazo, [0, 0.12, 0.35, 1.2], ["80 50", "80 50", "40 0", "20 0"], dur, LLEGA)
    vial = (f'<g>{transforma("translate", [0, 0.25, 1.05], ["500 460", "500 460", "540 1060"], dur, [SUAVE, ARRANCA])}'
            f'<g>{transforma("rotate", [0, 0.25, 1.05], ["-10", "-10", "205"], dur, [SUAVE, ARRANCA])}'
            f'{atm.brillo(uid + "vb", 0, 0, 190, 190, "#8ff0ff", 0.8)}{jeringa_vial(0, 20, 1.15, "#7fe8ff", 0.66)}</g>'
            f'<set attributeName="opacity" to="0" begin="1.05s" fill="freeze"/></g>')
    lineas = (f'<g opacity="0"><set attributeName="opacity" to="0.8" begin="0.45s" end="1.05s"/>'
              + p_("M 440 520 L 470 760 M 560 500 L 570 720 M 620 620 L 618 780", borde=9, color="#cfe0ff") + "</g>")
    onda = (f'<ellipse cx="540" cy="{suelo}" rx="10" ry="4" fill="none" stroke="#e8fcff" stroke-width="10" opacity="0">'
            f'<animate attributeName="rx" begin="1.05s" dur="0.55s" fill="freeze" values="20;520"/>'
            f'<animate attributeName="ry" begin="1.05s" dur="0.55s" fill="freeze" values="6;130"/>'
            f'<animate attributeName="opacity" begin="1.05s" dur="0.55s" fill="freeze" values="1;0"/></ellipse>')
    trozo = (f'<g transform="translate(400 {suelo - 26}) rotate(-72) scale(1.35)">'
             f'<path d="M -44 -12 L -20 6 L 0 -26 L 18 2 L 44 -18 V 70 Q 44 100 14 100 H -14 Q -44 100 -44 70 Z" '
             f'fill="#dceaff" fill-opacity="0.75" stroke="{TINTA}" stroke-width="8" stroke-linejoin="round"/>'
             + p_("M -22 24 V 74", borde=10, color="#ffffff") + "</g>"
             f'<g transform="translate(700 {suelo - 6}) rotate(64) scale(1.35)">' + r(-34, -34, 68, 44, "#8d93a8", 8, 8)
             + r(-42, 0, 84, 20, "#b9bfd4", 7, 6) + "</g>")
    todo = mano + lineas + vial + fragmentos(uid, 540, suelo, 1.05, dur) + aparece(trozo, 1.08, 0.08) + onda
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(todo, None)],
                 mover=ciclo_una([0, 1.05, 1.12, 1.2, 1.32], ["0 0", "0 0", "0 16", "0 -8", "0 0"], dur),
                 atmosfera=tajo + destello(0.12, "#ffffff", 0.95, 0.35) + atm.polvo(19, 24, "#ffe9b0"),
                 camara=0, vineta=0.7, foco=(540, 900), t_foto=1.22)


def S020():
    """Picado: Batman de rodillas sostiene al Joker, que se apaga; el vial roto a un lado."""
    uid, dur = "S020", DUR["S020"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#4a2f22")
             + p_("".join(f"M {512 + (x - 512) * .35} -200 L {x} 1700 " for x in range(-900, 2000, 170)), borde=7, color="#2a180e")
             + r(esc.X0, -200, esc.X1 - esc.X0, 560, "#1c0c22", 9)
             + atm.brillo(uid + "l", 512, 900, 560, 620, "#ffe9b0", 0.45))
    roto = (f'<g transform="translate(830 1240) scale(0.55)">{fragmentos(uid, 0, 0, 0.0, dur)}</g>')
    rodillas = SOSTIENE.con(pierna_a=((24, 40), (8, -80)), pierna_b=((24, 40), (8, -80)), torso=6, cabeza_baja=16)
    grupo = en_brazos(uid, 512, 1290, 1.2, dur, ROTO, DEBIL, pose_bm=rodillas, borde="#ffd98a",
                      claves_jk=[(0.3, {}), (0.6, {"expresion": TOS, "pose": INERTE.con(cabeza_ladeo=46, torso=12)}),
                                 (1.1, {"expresion": DEBIL, "pose": INERTE}),
                                 (2.3, {}), (3.0, {"expresion": replace(DEBIL, parpado=0.75), "pose": INERTE.con(cabeza_ladeo=20)})],
                      claves_bm=[(1.2, {}), (2.4, {"pose": rodillas.con(cabeza_baja=26, torso=14, cabeza_ladeo=6)})])
    grupo = escala_en(grupo, 420, 860, ["1", "1.1"], [0, dur], dur, "0.3 0.1 0.4 1")
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(roto + sombra(512, 1295, 380) + grupo, None)],
                 delante=tos(250, 520, 0.55, dur, 66, -12),
                 atmosfera=atm.polvo(20, 34, "#ffe9b0"), vineta=0.74, foco=(470, 800), t_foto=2.1)


def S021():
    """La última risa: cierra los ojos sonriendo; después Batman echa a andar con él."""
    uid, dur = "S021", DUR["S021"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#160c28")
             + atm.brillo(uid + "l", 512, 700, 620, 700, "#ffe9b0", 0.32))
    brazo = (p_("M -160 1230 Q 250 1000 560 1090 Q 860 1140 1180 1000 V 1650 H -160 Z", "#171a29", 12)
             + p_("M -160 1300 Q 260 1090 560 1170 Q 880 1220 1180 1100", borde=14, color="#3a4266"))
    hombros = (p_("M 120 1600 Q 150 1120 360 1040 L 470 1000 L 560 1210 L 650 1010 L 760 1050 Q 960 1130 990 1600 Z", "#6c2e92", 12)
               + p_("M 470 1000 L 560 1210 L 650 1010 Z", "#e8d65a", 8))

    def cab(expr, id_):
        return cara.cabeza(JOKER, -0.05, expr, (0, -0.2), id_, 4, -1)

    estados = [cab(CARCAJADA, uid + "c"), cab(DEBIL, uid + "c"), cab(CARCAJADA, uid + "c"), cab(MUERTO, uid + "c")]
    cabeza = escribir(estados, [0, 0.45, 0.85, 1.7], dur, SUAVE)
    cabeza = (f'<g transform="translate(540 760) rotate(-14) scale(2.45)"><g>'
              f'{transforma("rotate", [0, 0.45, 0.85, 1.9], ["0", "3", "-3", "-12"], dur)}{cabeza}</g></g>')
    cerca = (fondo + hombros + cabeza + brazo + guante(190, 1180, 1.7, 38)
             + capa_opaca(risa(190, 430, 0.15, dur, 100, -12) + risa(840, 520, 0.6, dur, 76, 12), 1.3, 0, 0.3))
    cerca = escala_en(cerca, 540, 760, ["1.02", "1.14"], [0, 2.1], dur, "0.3 0.1 0.4 1")
    # después: de espaldas, camino de la puerta
    hz = 900
    lejos = (noche(uid + "n", hz, 41) + foco(uid + "f", 130, hz, -6, 34, 1000, 2.6) + gotico(uid + "n", hz, 71, "#111842")
             + puerta(uid + "p", hz) + suelo_nevado(hz))
    paso = SOSTIENE.con(pierna_a=((6, 20), (4, -10)), pierna_b=((6, -16), (4, -34)), cabeza_baja=10)
    otro = paso.con(pierna_a=paso.pierna_b, pierna_b=paso.pierna_a)
    claves = [(2.4, {}), (2.8, {"pose": otro}), (3.2, {"pose": paso}), (3.6, {"pose": otro}), (4.0, {"pose": paso})]
    b = figura_en(BATMAN, paso, 512, 1300, 1.0, uid + "b", dur, 180, SERIO, claves, borde="#8fa6ff", luz=1, parpadeos=())
    j = figura_en(JOKER, INERTE, 0, 330, 1, uid + "j", dur, 0, MUERTO, parpadeos=())
    grupo = (f'<g transform="translate(520 915) rotate(-90) scale(0.86)">{j}</g>' + sombra(512, 1302, 230) + b)
    anda = escala_en(mueve(grupo, [2.0, 2.4, 2.8, 3.2, 3.6, 4.0], ["0 0", "0 -12", "0 0", "0 -12", "0 0", "0 -12"], dur),
                     512, 900, ["1.05", "1.05", "0.82"], [0, 1.9, dur], dur, "0.3 0.3 0.6 1")
    return Plano(uid, dur, esc.Capas("", "", ""),
                 actores=[(capa_opaca(cerca, 2.0, 0, 0.3) + aparece(lejos + anda + nevada(21), 2.0, 0.3), None)],
                 atmosfera=atm.polvo(21, 26, "#ffe9b0"), camara=0, vineta=0.68, foco=(512, 760), t_foto=1.85)


def coche_policia(x, y, s, mira=1):
    g = (p_("M -190 -60 Q -180 -100 -130 -104 L -80 -168 H 70 L 130 -104 Q 190 -96 196 -60 V -14 H -190 Z", "#e8ecf6", 9)
         + p_("M -64 -152 H -8 V -104 H -108 Z M 12 -152 H 60 L 104 -104 H 12 Z", "#24305a", 7)
         + r(-190, -72, 386, 36, "#1f2f66", 7) + r(-42, -190, 84, 24, "#3a3f58", 6, 8)
         + "".join(f'<circle cx="{c}" cy="-14" r="38" fill="#12131f" stroke="{TINTA}" stroke-width="8"/>'
                   f'<circle cx="{c}" cy="-14" r="14" fill="#8d93a8"/>' for c in (-118, 122)))
    luces = ""
    for lx, color, vals in ((-22, "#ff3b42", "1;0.1;1"), (22, "#3b7bff", "0.1;1;0.1")):
        luces += (f'<g>{atm.brillo(f"cp{int(x)}{lx}", lx, -180, 150, 110, color, 0.85)}{r(lx - 20, -190, 40, 24, color, 5, 8)}'
                  f'<animate attributeName="opacity" dur="0.6s" repeatCount="indefinite" calcMode="discrete" values="{vals}"/></g>')
    return f'<g transform="translate({x} {y}) scale({s * mira} {s})">{g}{luces}</g>'


def S022():
    """Las puertas de Arkham City: Batman sale con el cuerpo; la policía mira sin decir nada."""
    uid, dur = "S022", DUR["S022"]
    hz = 960
    fondo = noche(uid, hz, 52, (870, 300, 46)) + foco(uid + "f1", 90, hz - 500, -20, 30, 800, 3.6) \
        + foco(uid + "f2", 930, hz - 500, 20, -30, 800, 4.2) + gotico(uid, hz, 83, "#111842")
    medio = puerta(uid, hz, letrero=False) + suelo_nevado(hz) + coche_policia(120, 1070, 0.95) + coche_policia(910, 1060, 0.9, -1)
    paso = SOSTIENE.con(pierna_a=((7, 16), (4, -8)), pierna_b=((7, -10), (4, -22)), cabeza_baja=14)
    otro = paso.con(pierna_a=paso.pierna_b, pierna_b=paso.pierna_a)
    claves = [(0.55, {"pose": otro}), (1.1, {"pose": paso}), (1.65, {"pose": otro}), (2.2, {"pose": paso}),
              (3.0, {}), (3.6, {"pose": paso.con(cabeza_baja=2), "mirada": (0, 0)})]
    grupo = en_brazos(uid, 512, 1265, 1.04, dur, SERIO, claves_bm=claves, pose_bm=paso)
    grupo = mueve(grupo, [0, 0.27, 0.55, 0.82, 1.1, 1.37, 1.65, 1.92, 2.2],
                  ["0 0", "0 -10", "0 0", "0 -10", "0 0", "0 -10", "0 0", "0 -10", "0 0"], dur)
    grupo = sombra(512, 1267, 240) + escala_en(grupo, 512, 1265, ["0.72", "1"], [0, 2.4], dur, "0.2 0.4 0.4 1")
    polis = ""
    for i, (x, y, s, giro) in enumerate(((172, 1345, 0.7, 48), (856, 1355, 0.72, -48))):
        pose = POSES["de_pie"]
        claves_p = [(1.0 + i * .2, {}), (1.7 + i * .2, {"pose": pose.con(cabeza_baja=14, cabeza_giro=-10 if i else 10)})]
        polis += sombra(x, y, 130 * s) + figura_en(POLI, pose, x, y, s, f"{uid}g{i}", dur, giro, ROTO if i else SERIO,
                                                   claves_p, borde="#5d8dff" if i else "#ff5d6a",
                                                   luz=-1 if i else 1, fase=i * .6)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(grupo + polis, None)],
                 atmosfera=nevada(22), rotulos=[rotulo("¿TÚ QUÉ HARÍAS?", 300, 72, t=2.6)],
                 vineta=0.62, foco=(512, 800), t_foto=3.6)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 23)}


# ================================================================ hojas de reparto

def _lienzo_hoja(cuerpo):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" '
            f'height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#e9ebf2"/>{cuerpo}</svg>')


def _de_pie(p, s, uid, expr, giro=10, pose="de_pie"):
    return sombra(512, 1282, 170 * s / 1.2, 0.18) + fijo(p, POSES[pose], 512, 1270, s, uid, giro, expr)


HOJAS = {
    "batman": lambda: _de_pie(BATMAN, 1.3, "hbm", "determinacion"),
    "joker": lambda: _de_pie(JOKER, 1.3, "hjk", SONRISA),
    "clayface": lambda: sombra(512, 1290, 420, 0.18) + barro("hcf", 512, 1270, 1.0),
    "ras": lambda: _de_pie(RAS, 1.3, "hra", SERIO),
    "strange": lambda: _de_pie(STRANGE, 1.3, "hst", "desprecio"),
}


def aligerar(svg):
    """Un solo decimal en las coordenadas: no se ve y ahorra mucho peso."""
    return re.sub(r'(?<![\w.+/=])(\d{2,}\.\d)\d(?=[ ;",)])', r"\1", svg)


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for k in planos:
            _PASOS[0] = PASOS.get(k, 3)
            plano = PLANOS[k]()
            svg = SALIDA / f"{k}.svg"
            svg.write_text(aligerar(plano.svg()), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{k}.png", plano.foto())
            print(k, "ok", svg.stat().st_size // 1024, "KB", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(_lienzo_hoja(HOJAS[k]()), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 0)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=6, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
