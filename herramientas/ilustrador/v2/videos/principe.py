"""
«Prince of Persia: Las Arenas del Tiempo»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/principe.py             # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/principe.py S003 farah  # algo suelto

Salida: data/ilustraciones/prince_of_persia_las_arenas_del_tiempo/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: ni logos ni material del juego.
"""
import copy
import itertools
import json
import math
import random
import re
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, detalle, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, mezcla, escribir, transforma,  # noqa: E402
                     ciclo, union, LLEGA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "prince_of_persia_las_arenas_del_tiempo"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-07" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, ANCHO = esc.X0, esc.X1 - esc.X0

ORO = "#eab53c"
ORO2 = "#ffe08a"
TURQ = "#1f9c9a"
AZUL = "#1d4f8c"
ARENA = "#d9a85c"
ARENA2 = "#f2d08a"
MORADO = "#5b2a7e"

_ids = itertools.count()


def nid(pre="g"):
    """Id único dentro del proceso para degradados y recortes."""
    return f"{pre}{next(_ids)}"


# ================================================================ reparto

PRINCIPE = Personaje("principe", piel="#c98a5e", pelo=("principe", "#22140f"), ojos="#4a2c18",
                     superior="chaleco", color="#8e2f2a", interior="#c98a5e", pantalon="#e6dcc4",
                     zapatos="#5a331c", mandibula="cuadrada", corpulencia=1.02, barba="sombra",
                     accesorios=("cinta",))
FARAH = Personaje("farah", piel="#b87750", pelo=("farah", "#140d10"), ojos="#3a1e10", superior="seda",
                  color=TURQ, interior="#b87750", pantalon="#c9465a", zapatos="#d9a23c",
                  mandibula="fina", corpulencia=0.82, accesorios=("joyas", "pestanas", "arco"))
VISIR = Personaje("visir", piel="#c79a72", pelo=("turbante", "#2a2226"), ojos="#6a7a2a", superior="tunica",
                  color=MORADO, interior="#2b1440", pantalon="#3a1a52", zapatos="#241032",
                  mandibula="fina", corpulencia=0.76, accesorios=("punta",))
REY = Personaje("rey", piel="#c4906a", pelo=("rey", "#a9a6a2"), ojos="#4a3420", superior="coraza",
                color="#8d97ab", interior="#7a1f2a", pantalon="#4a3458", zapatos="#3a2418",
                mandibula="cuadrada", corpulencia=1.2, barba="completa", accesorios=("corona",))
MONSTRUO = Personaje("monstruo", piel="#cf9d55", pelo=("calvo", "#a8783c"), ojos="#ffd23a",
                     superior="arena", color="#bd8a46", interior="#8a5f2c", pantalon="#a87838",
                     zapatos="#8a5f2c", mandibula="fina", corpulencia=1.18, accesorios=("arena",))
REY_ARENA = MONSTRUO.con(nombre="rey_arena", corpulencia=REY.corpulencia, mandibula=REY.mandibula,
                         accesorios=("arena", "corona"))
SOLDADO = Personaje("soldado", piel="#b8805a", pelo=("casco", "#8d97ab"), ojos="#3a2418", superior="coraza",
                    color="#9a7a52", interior="#5a2a22", pantalon="#6a3a2a", zapatos="#2e1c10",
                    corpulencia=1.05, barba="perilla")
SOLDADO2 = SOLDADO.con(nombre="soldado2", piel="#d9a178", barba="sombra", color="#7a6a52")
ALDEANO = Personaje("aldeano", piel="#b87c52", pelo=("corto", "#1c1210"), superior="camisa", color="#3f7a8c",
                    interior="#e8d8b8", pantalon="#8a6a42", zapatos="#3a2418", corpulencia=0.98)


# ================================================================ rasgos y ropa propios

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna
_figura_base = rig.figura


def _cam(d, color, o, borde=1.0, op=1):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=o * borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op)


def _lin(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _circ(x, y, rad, color, o=0, op=1):
    return N("circle", cx=x, cy=y, r=rad, fill=color, stroke=TINTA if o else "none", stroke_width=o, opacity=op)


def _svg_nodo(svg):
    return N("g", None, extra=svg)


def _balanceo(grados, x, y, periodo=2.6, fase=0.0):
    return ('<animateTransform attributeName="transform" type="rotate" '
            f'dur="{f(periodo)}s" begin="{f(-fase)}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
            'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" '
            f'values="0 {f(x)} {f(y)};{f(grados)} {f(x)} {f(y)};0 {f(x)} {f(y)}"/>')


def pelo_detras(p, psi):
    estilo, color = p.pelo
    s = math.sin(psi)
    if estilo == "principe":
        d = (f"M -102 -50 C {f(-138 - 20 * s)} 20 {f(-112 - 30 * s)} 100 {f(-140 - 30 * s)} 158 "
             f"Q {f(-96 - 30 * s)} 156 {f(-72 - 30 * s)} 132 Q {f(-60 - 30 * s)} 166 {f(-26 - 30 * s)} 142 "
             f"L {f(30 - 30 * s)} 142 Q {f(62 - 30 * s)} 168 {f(76 - 30 * s)} 132 Q {f(100 - 30 * s)} 156 "
             f"{f(140 - 30 * s)} 158 C {f(112 - 30 * s)} 100 {f(138 - 20 * s)} 20 102 -50 Z")
        g = G(_cam(d, oscuro(color, 0.1), 7), _lin(f"M {f(-108 - 20 * s)} 20 q -6 60 -14 108 M {f(108 - 20 * s)} 20 q 6 60 14 108", claro(color, 0.22), 8))
        g.extra = _balanceo(2.2, 0, -60, 2.9)
        return g
    if estilo == "farah":
        # coleta alta y larga que cae por un lado
        x = 46 - 120 * s
        cola = (f"M {f(x - 34)} -108 C {f(x + 80)} -168 {f(x + 150)} -60 {f(x + 112)} 60 "
                f"C {f(x + 90)} 140 {f(x + 122)} 200 {f(x + 152)} 228 C {f(x + 70)} 236 {f(x + 34)} 160 {f(x + 52)} 70 "
                f"C {f(x + 72)} -30 {f(x + 40)} -78 {f(x - 10)} -74 Z")
        nuca = (f"M -100 -40 C {f(-118 - 14 * s)} 40 {f(-90 - 22 * s)} 90 {f(-52 - 22 * s)} 96 "
                f"L {f(52 - 22 * s)} 96 C {f(90 - 22 * s)} 90 {f(118 - 14 * s)} 40 100 -40 Z")
        g = G(_cam(cola, color, 7), _lin(f"M {f(x + 34)} -116 C {f(x + 108)} -100 {f(x + 100)} 0 {f(x + 84)} 70", claro(color, 0.28), 8))
        g.extra = _balanceo(3.2, x, -100, 2.4, 0.4)
        return G(g, _cam(nuca, oscuro(color, 0.1), 7), _circ(x + 2, -100, 20, ORO, 6))
    if estilo in ("turbante", "rey", "casco"):
        return G()
    return _pelo_detras_base(p, psi)


def pelo_delante(p, psi, o):
    estilo, color = p.pelo
    s = math.sin(psi)
    cx = 70 * s
    if estilo == "principe":
        casco = (f"M -106 64 C -138 -82 -74 -136 {f(8 * s)} -134 C 78 -138 138 -82 106 64 C 92 30 94 -20 {f(78 + cx)} -44 "
                 f"Q {f(46 + cx)} -40 {f(30 + cx)} -78 Q {f(10 + cx)} -40 {f(-22 + cx)} -52 Q {f(-20 + cx)} -66 {f(-30 + cx)} -74 "
                 f"Q {f(-52 + cx)} -40 {f(-80 + cx)} -38 C -96 -10 -94 30 -106 64 Z")
        return G(_cam(casco, color, o),
                 _lin(f"M {f(-60 + cx)} -102 Q {f(-24 + cx)} -122 {f(16 + cx)} -112 M {f(34 + cx)} -108 Q {f(64 + cx)} -96 {f(80 + cx)} -74",
                      claro(color, 0.3), o * 1.1, 0.85),
                 # mechones que caen junto a la cara
                 _cam(f"M -96 -30 Q -122 30 -100 86 Q -112 30 -80 -26 Z", color, o, 0.7),
                 _cam(f"M 96 -30 Q 122 30 100 86 Q 112 30 80 -26 Z", color, o, 0.7))
    if estilo == "farah":
        casco = (f"M -106 30 C -130 -88 -70 -132 {f(8 * s)} -132 C 76 -132 132 -88 106 30 C 92 -26 {f(60 + cx)} -66 {f(cx)} -74 "
                 f"C {f(-60 + cx)} -66 -92 -26 -106 30 Z")
        return G(_cam(casco, color, o),
                 _lin(f"M {f(cx)} -128 L {f(cx)} -76 M {f(-66 + cx)} -100 Q {f(-36 + cx)} -116 {f(-12 + cx)} -112",
                      claro(color, 0.3), o, 0.85),
                 _cam("M -98 -12 Q -124 50 -104 96 Q -108 40 -86 -2 Z", color, o, 0.7),
                 _cam("M 98 -12 Q 124 50 104 96 Q 108 40 86 -2 Z", color, o, 0.7))
    if estilo == "turbante":
        base_ = (f"M -118 -40 C -150 -130 -80 -208 {f(6 * s)} -208 C 80 -208 150 -130 118 -40 "
                 f"Q {f(cx)} -82 -118 -40 Z")
        pliegues = (f"M -116 -74 Q {f(-20 + cx)} -150 {f(112)} -130 M -96 -138 Q {f(20 + cx)} -176 {f(122)} -84 "
                    f"M -112 -52 Q {f(cx)} -112 {f(116)} -56")
        x, k, vis = cara._proy(0, psi, 112)
        joya = G(_circ(x, -98, 30, "#ff4a6a", 0, 0.3 * vis),
                 _cam(f"M {f(x)} -122 L {f(x + 18 * k)} -98 L {f(x)} -74 L {f(x - 18 * k)} -98 Z", "#e0264a", o, 1, vis),
                 _circ(x - 5 * k, -104, 5, "#ffffff", 0, vis))
        pluma = _cam(f"M {f(x - 10)} -128 Q {f(x - 44)} -230 {f(x + 40)} -262 Q {f(x + 2)} -208 {f(x + 10)} -128 Z", "#2a1c38", o, 1, vis)
        return G(pluma, _cam(base_, "#e9dcc0", o * 1.2), _lin(pliegues, "#b39c78", o * 1.3),
                 _lin(f"M -116 -44 Q {f(cx)} -86 116 -44", ORO, o * 2), joya)
    if estilo == "rey":
        casco = (f"M -104 10 C -126 -86 -66 -124 0 -124 C 66 -124 126 -86 104 10 C 90 -40 76 -68 {f(50 + cx)} -74 "
                 f"Q {f(cx)} -66 {f(-50 + cx)} -74 C -76 -68 -90 -40 -104 10 Z")
        return G(_cam(casco, color, o))
    if estilo == "casco":
        d = (f"M -116 -34 C -124 -130 -50 -150 {f(8 * s)} -190 C 50 -150 124 -130 116 -34 Q {f(cx)} -66 -116 -34 Z")
        return G(_cam(d, color, o * 1.2), _lin(f"M -114 -40 Q {f(cx)} -74 114 -40", ORO, o * 2.2),
                 _lin(f"M {f(cx * 0.6)} -176 L {f(cx)} -70", claro(color, 0.4), o * 1.3))
    return _pelo_delante_base(p, psi, o)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    extra = [_accesorios_base(p, psi, o)]
    if "cinta" in ac:
        banda = f"M -108 -46 Q {f(cx)} -92 108 -46"
        extra += [_lin(banda, TINTA, o * 4.6), _lin(banda, "#b8322c", o * 3.2),
                  _lin(f"M -104 -50 Q {f(cx)} -94 104 -50", "#e8695a", o * 0.8, 0.8)]
        lado = -1 if s >= 0 else 1
        cabo = G(_cam(f"M {f(lado * 104)} -48 Q {f(lado * 168)} -40 {f(lado * 170)} 46 L {f(lado * 140)} 24 Q {f(lado * 144)} -20 {f(lado * 102)} -30 Z", "#b8322c", o, 0.8))
        cabo.extra = _balanceo(9 * lado, lado * 104, -44, 1.8)
        extra.append(cabo)
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85)
            xo = x + lado * 25 * k
            extra.append(_lin(f"M {f(xo - lado * 4)} -18 q {f(lado * 9)} -3 {f(lado * 14)} -11 M {f(xo - lado * 12)} -24 q {f(lado * 6)} -6 {f(lado * 8)} -14",
                              TINTA, o * 0.8, vis))
    if "joyas" in ac:
        extra.append(_lin(f"M -92 -58 Q {f(cx)} -108 92 -58", ORO, o * 1.3, frente))
        x, k, vis = cara._proy(0, psi, 92)
        extra += [_lin(f"M {f(x)} -90 L {f(x)} -62", ORO, o * 0.8, vis), _circ(x, -54, 9, "#e0264a", o * 0.6, vis)]
        for lado in (-1, 1):
            ox = lado * 100 * math.cos(psi)
            vis = 1 if math.cos(lado * math.pi / 2 + psi) > -0.3 else 0
            arete = G(_lin(f"M {f(ox)} 28 v 14", ORO, o * 0.9, vis), _circ(ox, 54, 13, ORO, o * 0.6, vis))
            arete.extra = _balanceo(10, ox, 28, 1.5, 0.3 * lado)
            extra.append(arete)
    if "punta" in ac:
        col = p.pelo[1]
        bigote = (f"M {f(cx)} 40 Q {f(cx - 20)} 34 {f(cx - 40)} 46 Q {f(cx - 58)} 56 {f(cx - 66)} 34 Q {f(cx - 64)} 72 {f(cx - 30)} 56 "
                  f"Q {f(cx - 12)} 48 {f(cx)} 50 Q {f(cx + 12)} 48 {f(cx + 30)} 56 Q {f(cx + 64)} 72 {f(cx + 66)} 34 "
                  f"Q {f(cx + 58)} 56 {f(cx + 40)} 46 Q {f(cx + 20)} 34 {f(cx)} 40 Z")
        barba = (f"M {f(cx - 34)} 86 Q {f(cx)} 98 {f(cx + 34)} 86 Q {f(cx + 20)} 130 {f(cx + 8)} 150 "
                 f"Q {f(cx + 2)} 176 {f(cx + 18)} 196 Q {f(cx - 22)} 178 {f(cx - 16)} 144 Q {f(cx - 28)} 120 {f(cx - 34)} 86 Z")
        extra += [_cam(barba, col, o, 1, frente), _cam(bigote, col, o, 0.6, frente)]
    if "corona" in ac:
        d = (f"M -96 -96 L -112 -196 L -62 -150 L {f(-30 + cx * 0.3)} -214 L {f(cx * 0.4)} -156 L {f(30 + cx * 0.3)} -214 "
             f"L 62 -150 L 112 -196 L 96 -96 Q {f(cx)} -124 -96 -96 Z")
        extra += [_cam(d, ORO, o * 1.2), _lin(f"M -94 -110 Q {f(cx)} -138 94 -110", "#9a6a1c", o),
                  _circ(cx * 0.8, -134, 13, "#e0264a", o * 0.7), _circ(cx * 0.8 - 52, -126, 9, TURQ, o * 0.6),
                  _circ(cx * 0.8 + 52, -126, 9, TURQ, o * 0.6)]
    if "arena" in ac:
        arena, hueco = p.piel, "#3a2410"
        extra.append(_cam(f"M {f(cx - 84)} -46 L {f(cx)} -26 L {f(cx + 84)} -46 L {f(cx + 70)} -68 L {f(cx)} -52 L {f(cx - 70)} -68 Z",
                          oscuro(arena, 0.14), o, 0.8, frente))
        extra.append(_cam(f"M {f(cx - 50)} 40 L {f(cx - 30)} 56 L {f(cx - 14)} 42 L {f(cx)} 58 L {f(cx + 16)} 42 L {f(cx + 32)} 56 "
                          f"L {f(cx + 52)} 38 L {f(cx + 40)} 86 L {f(cx + 22)} 72 L {f(cx + 4)} 92 L {f(cx - 14)} 74 L {f(cx - 34)} 90 Z",
                          hueco, o, 0.9, frente))
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi)
            halo = G(_circ(x, -10, 50, "#ffb428", 0, 0.24 * vis), _circ(x, -10, 34, "#ffd23a", 0, 0.34 * vis))
            halo.extra = '<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;0.4;1"/>'
            extra += [_cam(f"M {f(x - 30 * k)} -26 L {f(x + 30 * k)} -18 L {f(x + 20 * k)} 14 L {f(x - 22 * k)} 10 Z", hueco, o, 0.8, vis),
                      halo, _cam(f"M {f(x - 20 * k)} -12 Q {f(x)} -24 {f(x + 20 * k)} -8 Q {f(x)} 8 {f(x - 20 * k)} -12 Z", "#fff08a", o, 0, vis)]
        extra.append(_lin(f"M {f(cx + 34)} -118 l -14 26 l 16 16 l -10 26 M {f(cx - 70)} 20 l 18 14 l -6 24", hueco, o * 0.8, frente))
    return G(*extra)


# ---------------------------------------------------------------- torso, brazos y piernas

def _panel(esq, puntos, color, o, borde=0.7):
    """Parche sobre el torso: las longitudes se recortan a la cara visible."""
    g = math.radians(esq.vista.giro)
    lim = math.pi / 2 - 0.02
    pts = [rig._punto_torso(esq, h, max(-lim - g, min(lim - g, lat)), 1.03)[0] for h, lat in puntos]
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
    return _cam(d, color, o * borde)


def _faldon(esq, color, o, baja=0.62, ribete=None, vuelo=30):
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    paso = 1 if baja <= 1 else 2
    ra, rb = esq.xy(esq.piernas3["a"][paso]), esq.xy(esq.piernas3["b"][paso])
    k0 = baja if paso == 1 else baja - 1
    ini_a, ini_b = (a, b) if paso == 1 else (esq.xy(esq.piernas3["a"][1]), esq.xy(esq.piernas3["b"][1]))
    izq, der = sorted([(a, ini_a, ra), (b, ini_b, rb)], key=lambda t: t[0][0])
    y0 = min(a[1], b[1]) - 14
    fin = [(c[0] + (k[0] - c[0]) * k0, c[1] + (k[1] - c[1]) * k0) for _, c, k in (izq, der)]
    x0, x1 = izq[0][0] - 28, der[0][0] + 28
    bx0, bx1 = min(fin[0][0] - vuelo, x0), max(fin[1][0] + vuelo, x1)
    y1 = max(fin[0][1], fin[1][1])
    mx = (x0 + x1) / 2
    d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} Q {f((x1 + bx1) / 2 + 6)} {f((y0 + y1) / 2)} {f(bx1)} {f(y1 - 6)} "
         f"Q {f((bx1 + mx) / 2)} {f(y1 + 20)} {f(mx)} {f(y1 - 2)} Q {f((bx0 + mx) / 2)} {f(y1 + 20)} {f(bx0)} {f(y1 - 6)} "
         f"Q {f((x0 + bx0) / 2 - 6)} {f((y0 + y1) / 2)} {f(x0)} {f(y0)} Z")
    hijos = [_cam(d, color, o, 1.1),
             _lin(f"M {f(mx - 14)} {f(y0 + 20)} L {f((bx0 + mx) / 2)} {f(y1 - 14)} M {f(mx + 18)} {f(y0 + 20)} L {f((bx1 + mx) / 2)} {f(y1 - 10)}",
                  oscuro(color, 0.3), o)]
    if ribete:
        hijos.append(_lin(f"M {f(bx0 + 6)} {f(y1 - 20)} Q {f(mx)} {f(y1 + 4)} {f(bx1 - 6)} {f(y1 - 20)}", ribete, o * 2))
    return G(*hijos)


def _faja(esq, color, o, cabos=True):
    hijos = [rig._trazo(esq, [(12, -1.55), (4, 0), (12, 1.55)], TINTA, 42),
             rig._trazo(esq, [(12, -1.55), (4, 0), (12, 1.55)], color, 30)]
    if cabos:
        x, y = esq.xy(esq._torso((-34, 4, 50)))
        cabo = G(_cam(f"M {f(x - 14)} {f(y)} L {f(x + 16)} {f(y)} L {f(x + 8)} {f(y + 116)} L {f(x - 8)} {f(y + 96)} L {f(x - 30)} {f(y + 110)} Z",
                      color, o, 0.8), _circ(x, y, 14, ORO, o * 0.7))
        cabo.extra = _balanceo(5, x, y, 2.0)
        hijos.append(cabo)
    return hijos


def _torso(esq, uid, o, luz):
    p = esq.p
    t = p.superior
    frente = math.cos(math.radians(esq.vista.giro)) > -0.3
    if t in ("chaleco", "seda"):
        piel = copy.copy(esq)
        piel.p = p.con(color=p.piel if (frente or t == "seda") else p.color, superior="piel")
        base = _torso_base(piel, uid, o, luz)
    else:
        base = _torso_base(esq, uid, o, luz)
    if t == "chaleco":
        hijos = [base]
        if frente:
            musculo = oscuro(p.piel, 0.3)
            hijos += [rig._trazo(esq, [(126, -0.5), (112, -0.12), (126, 0)], musculo, o * 0.8),
                      rig._trazo(esq, [(126, 0.5), (112, 0.12), (126, 0)], musculo, o * 0.8),
                      rig._trazo(esq, [(104, 0), (30, 0)], musculo, o * 0.7)]
            for s in (-1, 1):
                hijos.append(_panel(esq, [(196, s * 0.55), (188, s * 1.0), (154, s * 1.6), (60, s * 1.6), (8, s * 1.6),
                                          (8, s * 0.62), (70, s * 0.42), (130, s * 0.48)], p.color, o))
                hijos.append(rig._trazo(esq, [(186, s * 0.55), (130, s * 0.52), (70, s * 0.47), (14, s * 0.66)], ORO, o))
            hijos.append(rig._trazo(esq, [(192, -0.6), (150, 0), (192, 0.6)], "#3a2416", o * 1.1))
        return G(*hijos, *_faja(esq, TURQ, o))
    if t == "seda":
        falda = _faldon(esq, p.pantalon, o, 1.82, ORO, 34)
        top = _panel(esq, [(196, -0.55), (190, -1.4), (150, -1.6), (84, -1.6), (84, 0), (84, 1.6), (150, 1.6),
                           (190, 1.4), (196, 0.55), (150, 0)], p.color, o)
        borde = rig._trazo(esq, [(88, -1.5), (80, 0), (88, 1.5)], ORO, o * 1.6)
        collar = [rig._trazo(esq, [(194, -0.7), (164, 0), (194, 0.7)], ORO, o * 1.8)]
        q, v = rig._punto_torso(esq, 158, 0, 1.08)
        collar.append(_circ(q[0], q[1], 10, "#e0264a", o * 0.6, v))
        return G(falda, base, top, borde, *collar, *_faja(esq, ORO, o, False))
    if t == "tunica":
        falda = _faldon(esq, p.color, o, 1.86, ORO, 26)
        centro = _panel(esq, [(186, -0.2), (186, 0.2), (0, 0.28), (0, -0.28)], p.interior, o)
        ribetes = [rig._trazo(esq, [(190, s * 0.55), (120, s * 0.24), (0, s * 0.3)], ORO, o * 1.6) for s in (-1, 1)]
        hombreras = []
        for s in (-1, 1):
            q = esq.xy(esq._torso((s * 80 * p.corpulencia, 184, 0)))
            hombreras.append(_cam(f"M {f(q[0] - 30)} {f(q[1] + 8)} Q {f(q[0])} {f(q[1] - 30)} {f(q[0] + s * 66)} {f(q[1] - 46)} "
                                  f"Q {f(q[0] + s * 34)} {f(q[1] + 6)} {f(q[0] + 24)} {f(q[1] + 28)} Z", "#3a1a52", o))
        return G(falda, base, centro, *ribetes, *_faja(esq, ORO, o, False), *hombreras)
    if t == "coraza":
        falda = _faldon(esq, p.interior, o, 0.7, ORO)
        peto = _panel(esq, [(188, -0.6), (176, 0), (188, 0.6), (130, 1.3), (30, 1.0), (16, 0), (30, -1.0), (130, -1.3)], p.color, o)
        lineas = [rig._trazo(esq, [(150, -0.9), (108, 0), (150, 0.9)], ORO, o * 1.6),
                  rig._trazo(esq, [(108, 0), (30, 0)], ORO, o * 1.3)]
        q, v = rig._punto_torso(esq, 132, 0, 1.1)
        lineas.append(_circ(q[0], q[1], 15, "#e0264a", o * 0.7, v))
        return G(falda, base, peto, *lineas, *_faja(esq, "#5a2a22", o, False))
    if t == "arena":
        grietas = rig._trazo(esq, [(160, -0.5), (130, -0.2), (100, -0.5), (60, -0.15)], "#5a3a18", o)
        grieta2 = rig._trazo(esq, [(150, 0.6), (110, 0.35), (70, 0.6)], "#5a3a18", o)
        return G(_faldon(esq, p.interior, o, 0.8, None, 20), base, grietas, grieta2)
    return base


def arco_local(o):
    """Arco centrado en el puño; la cuerda mira a -x."""
    d = "M -34 -168 Q 8 -166 26 -110 Q 44 -48 6 0 Q 44 48 26 110 Q 8 166 -34 168"
    return (p_(d, borde=22) + p_(d, borde=12, color="#a8682f") + p_("M -34 -168 L -34 168", borde=4, color="#f4ecd4")
            + p_("M 20 -106 q 16 12 6 32 M 20 106 q 16 -12 6 -32", borde=8, color=ORO) + r(-4, -26, 22, 52, "#4a2a16", 5, 8))


def arco_cargado(o):
    return arco_local(o) + (p_("M -64 0 H 76", borde=13) + p_("M -64 0 H 76", borde=6, color="#c9a070")
                            + p_("M 70 -15 L 108 0 L 70 15 Z", "#dfe6f2", 5) + p_("M -70 -15 L -38 0 L -70 15 L -54 0 Z", "#e0264a", 4))


def daga(o=7, brillo_=True):
    """La Daga del Tiempo: empuñadura en el origen, hoja hacia -y, ampolla de arena en el pomo."""
    hoja = "M -17 -30 C -26 -90 -6 -138 34 -172 C 20 -126 26 -80 17 -30 Z"
    out = (p_(hoja, ORO, o) + p_("M -4 -36 C -8 -80 4 -116 20 -142", borde=4, color="#fff4c8")
           + p_("M -46 -34 Q -30 -12 0 -18 Q 30 -12 46 -34 Q 44 -2 0 -2 Q -44 -2 -46 -34 Z", "#c8902a", o)
           + p_("M -11 -4 H 11 L 9 46 H -9 Z", "#3a2416", o) + p_("M -10 10 h 20 M -10 26 h 20", borde=4, color=ORO)
           + p_("M -20 46 H 20 L 14 56 H -14 Z", "#c8902a", o * 0.8))
    if brillo_:
        out += atm.brillo(nid("dg"), 0, 74, 70, 70, "#ffd860", 0.85)
    out += (f'<circle cx="0" cy="74" r="24" fill="#ffd25a" stroke="{TINTA}" stroke-width="{o}">'
            '<animate attributeName="fill" dur="0.9s" repeatCount="indefinite" values="#ffd25a;#fff2b0;#ffd25a"/></circle>'
            + p_("M -14 82 Q 0 66 14 80 Q 8 94 -2 94 Q -12 92 -14 82 Z", "#d98a1e") + '<circle cx="-8" cy="66" r="6" fill="#ffffff"/>')
    return out


def sable(o=7):
    return (p_("M -9 -24 C -12 -110 4 -190 66 -236 C 40 -170 26 -100 10 -24 Z", "#dfe6f2", o)
            + p_("M -36 -26 H 36", borde=20) + p_("M -36 -26 H 36", borde=10, color=ORO)
            + p_("M 0 -18 V 40", borde=24) + p_("M 0 -18 V 40", borde=13, color="#4a2a16"))


def baston(o=7):
    orbe = (atm.brillo(nid("bs"), 0, -262, 90, 90, "#ff4a6a", 0.8)
            + f'<circle cx="0" cy="-262" r="28" fill="#e0264a" stroke="{TINTA}" stroke-width="{o}">'
              '<animate attributeName="r" dur="1.2s" repeatCount="indefinite" values="28;23;28"/></circle>'
            + '<circle cx="-9" cy="-271" r="7" fill="#ffffff"/>')
    return (p_("M 0 230 V -225", borde=26) + p_("M 0 230 V -225", borde=13, color="#6a4a2a")
            + p_("M -34 -276 Q -44 -222 0 -224 Q 44 -222 34 -276 Q 26 -240 0 -240 Q -26 -240 -34 -276 Z", ORO, o) + orbe)


def _objeto_de(obj, n):
    """'daga:180' → la daga en la mano b girada 180°; `n` es la mano."""
    nombre, _, giro = obj.partition(":")
    mano = "a" if nombre in ("arco", "flecha") else "b"
    if mano != n:
        return None
    dib = {"daga": daga, "sable": sable, "baston": baston, "arco": arco_local, "flecha": arco_cargado}.get(nombre)
    return (dib, float(giro or 0)) if dib else None


def _brazo(esq, n, o, luz):
    p = esq.p
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    if p.superior in ("chaleco", "seda"):
        desnudo = copy.copy(esq)
        desnudo.p = p.con(superior="piel", color=p.piel)
        base = _brazo_base(desnudo, n, o, luz)
    else:
        base = _brazo_base(esq, n, o, luz)
    hijos = [base]
    if p.superior in ("chaleco", "seda", "coraza"):
        col = {"chaleco": "#6a3c20", "seda": ORO, "coraza": "#8d97ab"}[p.superior]
        desde, hasta = (0.45, 0.82) if p.superior != "seda" else (0.64, 0.8)
        a = (c[0] + (m[0] - c[0]) * desde, c[1] + (m[1] - c[1]) * desde)
        b = (c[0] + (m[0] - c[0]) * hasta, c[1] + (m[1] - c[1]) * hasta)
        hijos.append(_lin(f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", col, 30 * m[2] * (0.6 + 0.4 * p.corpulencia)))
    obj = _objeto_de(esq.pose.objeto, n)
    if obj:
        dib, giro = obj
        ang = math.atan2(m[1] - c[1], m[0] - c[0])
        gx, gy = m[0] + math.cos(ang) * 24, m[1] + math.sin(ang) * 24
        hijos.insert(0, T("translate", f"{f(gx)} {f(gy)}", T("rotate", f(giro), _svg_nodo(dib(o)))))
    return G(*hijos)


def _pierna(esq, n, o, luz):
    p = esq.p
    if p.superior != "chaleco":
        return _pierna_base(esq, n, o, luz)
    # pantalón bombacho: globo en muslo y rodilla, recogido dentro de la bota
    c, rod, t = (esq.proy(q) for q in esq.piernas3[n])
    C, R, Tb = (c[0], c[1]), (rod[0], rod[1]), (t[0], t[1])
    m1 = (R[0] + (Tb[0] - R[0]) * 0.34, R[1] + (Tb[1] - R[1]) * 0.34)
    m2 = (R[0] + (Tb[0] - R[0]) * 0.56, R[1] + (Tb[1] - R[1]) * 0.56)
    formas = [(C, 40 * c[2], R, 47 * rod[2]), (R, 47 * rod[2], m1, 40 * rod[2]), (m1, 36 * t[2], m2, 19 * t[2])]
    bota = [(m2, 24 * t[2], Tb, 20 * t[2])]
    lado = -1 if n == "a" else 1
    q = esq.piernas3[n][2]
    punta = esq.xy((q[0] + lado * math.sin(math.radians(14)) * 52, q[1] - 8, q[2] + math.cos(math.radians(14)) * 52))
    return G(union(formas, p.pantalon, o, sombra=(oscuro(p.pantalon, 0.28), -luz * 0.5, 0)),
             union(bota, p.zapatos, o), manos.zapato(Tb, punta, p.zapatos, o),
             _lin(f"M {f(m2[0] - 22)} {f(m2[1])} L {f(m2[0] + 22)} {f(m2[1])}", ORO, 9))


def figura_rig(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    if esq.p.accesorios and "arena" in esq.p.accesorios:
        parpadeo = None
    cuerpo = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    if "arco" not in esq.p.accesorios or esq.pose.objeto.startswith(("arco", "flecha")):
        return cuerpo
    q = esq.xy(esq._torso((0, 130, -40)))
    espalda = math.cos(math.radians(esq.vista.giro)) < -0.3
    carcaj = (p_("M -24 -76 L 24 -76 L 16 100 L -16 100 Z", "#7a3a22", o)
              + "".join(p_(f"M {x} -76 L {x * 1.8} -160", borde=7, color="#c9a070")
                        + p_(f"M {x * 1.8} -170 l -13 28 l 13 -8 l 13 8 Z", "#e0264a", 4) for x in (-13, 2, 16)))
    lado = 58 if not espalda else 0
    peso = T("translate", f"{f(q[0] + lado)} {f(q[1] - 14)}", T("rotate", "30", _svg_nodo(carcaj)))
    return G(cuerpo, peso) if espalda else G(peso, cuerpo)


_fotogramas_base = Actor.fotogramas_clave
# dos muestras por gesto: se ve igual y el SVG pesa bastante menos
Actor.fotogramas_clave = lambda self, pasos=2: _fotogramas_base(self, getattr(self, "pasos", pasos))
cara._accesorios = _accesorios
cara.pelo_delante = pelo_delante
cara.pelo_detras = pelo_detras
rig._torso = _torso
rig._brazo = _brazo
rig._pierna = _pierna
rig.figura = figura_rig


# ================================================================ utilidades

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def en(x, y, hijos, s=1.0, giro=0, espejo=False):
    sx = f"{f(-s)} {f(s)}" if espejo else f(s)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({sx})">{hijos}</g>'


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, [str(v) for v in valores], dur,
                   f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas) + "</g>")


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.8, dur=0.45):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def actor_suelto(uid, i, actor, enc, dur):
    return Plano(uid, dur)._actor(i, actor, enc)


def sombra(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#1a0c10" opacity="{op}"/>'


def luz(x, y, rx, ry, color, op=0.8, parpadeo=None):
    return atm.brillo(nid("l"), x, y, rx, ry, color, op, parpadeo)


def rayos(cx, cy, color, op, n, dur, giro=20):
    d = ""
    for i in range(n):
        a = 2 * math.pi * i / n
        b = a + math.pi / n * 0.8
        d += (f"M {f(cx)} {f(cy)} L {f(cx + 1500 * math.cos(a))} {f(cy + 1500 * math.sin(a))} "
              f"L {f(cx + 1500 * math.cos(b))} {f(cy + 1500 * math.sin(b))} Z ")
    return (f'<g opacity="{op}"><path d="{d}" fill="{color}"/>'
            f'<animateTransform attributeName="transform" type="rotate" dur="{f(dur)}s" fill="freeze" '
            f'values="0 {f(cx)} {f(cy)};{giro} {f(cx)} {f(cy)}"/></g>')


def ex(nombre, **c):
    return replace(cara.EXPRESIONES[nombre], **c)


ASTUTO = ex("feliz", ceja_int=18, ceja_ext=-14, parpado=0.4, parpado_ang=0.3, comisura_a=-4, comisura_b=-20,
            boca_ancho=36, boca_abajo=8, apretados=1)
INCREDULA = ex("feliz", ceja_int=-14, ceja_ext=4, parpado=0.3, parpado_inf=0.4, boca_ancho=30, comisura_a=-14,
               comisura_b=-5, boca_arriba=-2, boca_abajo=4)
TIERNA = ex("feliz", parpado=0.26, boca_ancho=28, boca_abajo=6, boca_arriba=-2, ceja_int=-12)


# ---------------------------------------------------------------- arena y tiempo

def polvo_oro(semilla, n=30, y0=200, y1=1250):
    return atm.polvo(semilla, n, ARENA2, y0, y1, 0.9)


def granos(semilla, x, y, ax, ay, n, color, dur, t=0.0, rad=(3, 8), periodo=None):
    """Granos que salen de (x, y) hacia un abanico (ax, ay) y se apagan."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        dx, dy = rnd.uniform(-ax, ax), rnd.uniform(-ay, ay)
        p = periodo or rnd.uniform(0.8, 1.5)
        b = t + rnd.uniform(0, p * 0.6)
        out += (f'<circle cx="{f(x + rnd.uniform(-20, 20))}" cy="{f(y + rnd.uniform(-20, 20))}" r="{rnd.uniform(*rad):.1f}" fill="{color}" opacity="0">'
                f'<animateTransform attributeName="transform" type="translate" begin="{f(b)}s" dur="{f(p)}s" repeatCount="indefinite" '
                f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0 0;{f(dx)} {f(dy)}"/>'
                f'<animate attributeName="opacity" begin="{f(b)}s" dur="{f(p)}s" repeatCount="indefinite" values="0;1;0"/></circle>')
    return out


def chorro(x, y0, y1, ancho, dur=0.5, color=ARENA2):
    """Hilo de arena cayendo."""
    d = f"M {f(x)} {f(y0)} L {f(x)} {f(y1)}"
    return (p_(d, borde=ancho, color=ARENA) + f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{f(ancho * 0.55)}" '
            f'stroke-linecap="round" stroke-dasharray="26 18"><animate attributeName="stroke-dashoffset" dur="{f(dur)}s" '
            'repeatCount="indefinite" values="44;0"/></path>')


def espiral(cx, cy, radio, dur, t0=0.0, giros=-1, color=ARENA2, brazos=4, vueltas=1.1):
    """Remolino de arena que gira y se cierra hacia el centro (giros<0: antihorario)."""
    out = ""
    for i in range(brazos):
        base = 2 * math.pi * i / brazos
        pts = []
        for k in range(26):
            u = k / 25
            a = base + u * vueltas * 2 * math.pi
            rr = 30 + radio * u
            pts.append(f"{f(cx + rr * math.cos(a))} {f(cy + rr * math.sin(a))}")
        d = "M " + " L ".join(pts)
        dash = f'stroke-dasharray="90 30"'
        anim_ = '<animate attributeName="stroke-dashoffset" dur="0.45s" repeatCount="indefinite" values="0;120"/>'
        out += (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="34" stroke-linecap="round" opacity="0.28"/>'
                f'<path d="{d}" fill="none" stroke="#fff3c4" stroke-width="10" stroke-linecap="round" {dash} opacity="0.95">{anim_}</path>')
    rnd = random.Random(int(cx + cy))
    for _ in range(50):
        a, rr = rnd.uniform(0, 6.28), rnd.uniform(60, radio)
        out += (f'<circle cx="{f(cx + rr * math.cos(a))}" cy="{f(cy + rr * math.sin(a))}" r="{rnd.uniform(3, 9):.1f}" fill="{color}"/>')
    rot = (f'<animateTransform attributeName="transform" type="rotate" begin="{f(t0)}s" dur="{f(2.4)}s" repeatCount="indefinite" '
           f'values="0 {f(cx)} {f(cy)};{360 * giros} {f(cx)} {f(cy)}"/>')
    return f"<g>{rot}{out}</g>"


def rebobinado(cx, cy, t, dur, radio=620, sepia=0.34, icono=True, iy=470, fuerza=1.0):
    """El motivo del vídeo: velo sepia, remolino antihorario de arena y ◀◀."""
    velo = (f'<rect width="{W}" height="{H}" fill="#a8661c" opacity="{sepia}"/>'
            f'<rect width="{W}" height="{H}" fill="#ffd27a" opacity="0.12">'
            '<animate attributeName="opacity" dur="0.3s" repeatCount="indefinite" values="0.04;0.16;0.04"/></rect>')
    lineas = "".join(r(-100, y, W + 200, 7, "#fff1c4", op=0.22) for y in range(0, H, 92))
    lineas = f'<g><animateTransform attributeName="transform" type="translate" dur="0.35s" repeatCount="indefinite" values="0 92;0 0"/>{lineas}</g>'
    out = velo + lineas + f'<g opacity="{fuerza}">{espiral(cx, cy, radio, dur, t)}</g>'
    if icono:
        tri = "".join(p_(f"M {x} {iy} L {x + 76} {iy - 50} V {iy + 50} Z", "#fff6da", 10) for x in (cx - 82, cx - 6))
        out += f'<g>{ciclo("translate", ["0 0", "-22 0", "0 0"], 0.5)}{tri}</g>'
    return aparece(out, t, 0.18)


# ================================================================ escenarios

def cielo(uid, hz, hora="ocaso"):
    cols = {"ocaso": ("#3a2a66", "#c8565a", "#ffb45a"), "noche": ("#0c1238", "#23306a", "#4a4a8a"),
            "dia": ("#2f8fc0", "#8fd0d8", "#ffe6b0"), "tormenta": ("#3a1c2a", "#9a5a2a", "#e8a84a")}[hora]
    out = grad(f"{uid}cie", [(0, cols[0]), (0.6, cols[1]), (1, cols[2])]) + r(X0, -200, ANCHO, hz + 220, f"url(#{uid}cie)")
    if hora == "noche":
        rnd = random.Random(8)
        for _ in range(60):
            out += (f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(0, hz - 120)}" r="{rnd.uniform(1.2, 3.2):.1f}" fill="#fff4d0">'
                    f'<animate attributeName="opacity" dur="{rnd.uniform(1.2, 2.8):.1f}s" repeatCount="indefinite" values="1;0.2;1"/></circle>')
    return out


def cupula(x, y, w, color=ORO, base="#e8c690"):
    """Cúpula bulbosa sobre un tambor; (x, y) es el centro de la base del tambor."""
    h = w * 0.9
    d = (f"M {f(x - w * .42)} {f(y - w * .28)} C {f(x - w * .72)} {f(y - h * .72)} {f(x - w * .2)} {f(y - h * .82)} {f(x)} {f(y - h * 1.22)} "
         f"C {f(x + w * .2)} {f(y - h * .82)} {f(x + w * .72)} {f(y - h * .72)} {f(x + w * .42)} {f(y - w * .28)} Z")
    return (r(x - w * .46, y - w * .3, w * .92, w * .32, base, 6) + p_(d, color, 6)
            + p_(f"M {f(x - w * .34)} {f(y - w * .36)} C {f(x - w * .46)} {f(y - h * .66)} {f(x - w * .14)} {f(y - h * .78)} {f(x - w * .03)} {f(y - h * 1.02)}",
                 borde=max(5, w * 0.05), color=claro(color, 0.45))
            + p_(f"M {f(x)} {f(y - h * 1.2)} v {f(-w * .2)}", borde=6) + f'<circle cx="{f(x)}" cy="{f(y - h * 1.22 - w * .22)}" r="{f(w * .055)}" fill="{ORO2}" stroke="{TINTA}" stroke-width="4"/>')


def arco_lobulado(cx, base, w, alto, lob=4):
    """Trazado de un arco de lóbulos, del suelo izquierdo al derecho."""
    x0, x1 = cx - w / 2, cx + w / 2
    arr = base - alto + w * 0.55
    pts = []
    for i in range(lob * 2 + 1):
        u = i / (lob * 2)
        x = x0 + w * u
        y = arr - (w * 0.55) * math.sin(math.pi * u) ** 0.8
        pts.append((x, y))
    d = f"M {f(x0)} {f(base)} L {f(x0)} {f(arr)}"
    for a, b in zip(pts, pts[1:]):
        rad = math.hypot(b[0] - a[0], b[1] - a[1]) * 0.56
        d += f" A {f(rad)} {f(rad)} 0 0 1 {f(b[0])} {f(b[1])}"
    return d + f" L {f(x1)} {f(base)}"


def mosaico(uid, x, y, w, h, fondo=AZUL, t=64):
    pid = nid("mos")
    teja = (r(0, 0, t, t, fondo) + p_(f"M {t/2} 4 L {t-4} {t/2} L {t/2} {t-4} L 4 {t/2} Z", TURQ, 3, "#0d2a4a")
            + p_(f"M {t/2} {t*.28} L {t*.72} {t/2} L {t/2} {t*.72} L {t*.28} {t/2} Z", ORO)
            + f'<circle cx="0" cy="0" r="{t*.13}" fill="{ORO}"/><circle cx="{t}" cy="{t}" r="{t*.13}" fill="{ORO}"/>')
    return (f'<defs><pattern id="{pid}" width="{t}" height="{t}" patternUnits="userSpaceOnUse">{teja}</pattern></defs>'
            + r(x, y, w, h, f"url(#{pid})", 7))


def columna(x, y0, y1, w=70, color="#e3b56a"):
    return (r(x - w / 2, y0, w, y1 - y0, color, 7)
            + p_(f"M {x - w * .18} {y0 + 30} V {y1 - 30} M {x + w * .2} {y0 + 30} V {y1 - 30}", borde=6, color=oscuro(color, 0.25))
            + r(x - w * .72, y0 - 30, w * 1.44, 40, ORO, 6, 8) + r(x - w * .72, y1 - 16, w * 1.44, 44, ORO, 6, 8))


def antorcha(x, y, s=1.0):
    llama = "".join(p_(f"M {-w} 0 Q {-w - 4} {-h * .5} 0 {-h} Q {w + 8} {-h * .45} {w} 0 Z", c, b)
                    for w, h, c, b in ((26, 84, "#ff7a1e", 6), (17, 56, "#ffc23a", 0), (8, 30, "#fff2b0", 0)))
    return en(x, y, luz(0, -36, 150, 150, "#ff9a3a", 0.55, 2.3) + f'<g>{ciclo("scale", ["1 1", "0.86 1.14", "1.1 0.9", "1 1"], 0.55)}{llama}</g>'
              + p_("M -26 0 H 26 L 12 56 H -12 Z", ORO, 6), s)


def salon(uid, hz=820, hora="ocaso", noche=False, velo=None):
    """Salón del maharajá: arco lobulado central, mosaicos, columnas y suelo de mármol."""
    pared = "#7a4a5a" if noche else "#c98a52"
    fondo = r(X0, -200, ANCHO, hz + 420, pared)
    hueco = arco_lobulado(512, hz + 60, 560, 620)
    cid = nid("hue")
    vista = (cielo(uid + "h", hz + 80, hora) + cupula(360, hz + 20, 190, "#7a3a5a", "#5a2a4a")
             + cupula(660, hz + 30, 150, "#7a3a5a", "#5a2a4a") + r(230, hz + 10, 570, 90, "#5a2a4a"))
    fondo += f'<clipPath id="{cid}"><path d="{hueco}"/></clipPath><g clip-path="url(#{cid})">{vista}</g>'
    fondo += p_(hueco, borde=34, color=TINTA) + p_(hueco, borde=20, color=ORO)
    fondo += mosaico(uid, X0, hz + 60, ANCHO, 110)
    fondo += mosaico(uid, X0, 60, ANCHO, 80)
    medio = ""
    for x in (150, 874):
        medio += columna(x, hz - 520, hz + 190)
    suelo = grad(f"{uid}sue", [(0, "#7a3a3a" if noche else "#e8c08a"), (1, "#3a1a2a" if noche else "#9a5a42")])
    medio = suelo + r(X0, hz + 170, ANCHO, H, f"url(#{uid}sue)", 8) + medio
    for i in range(-4, 5):
        medio += p_(f"M {512 + i * 130} {hz + 174} L {512 + i * 360} {H + 60}", borde=4, color=ORO, op=0.5)
    medio += p_(f"M 380 {hz + 176} H 644 L 790 {H + 80} H 234 Z", "#8e1f2e", 7) + p_(f"M 408 {hz + 190} L 290 {H + 80} M 616 {hz + 190} L 734 {H + 80}", borde=10, color=ORO)
    medio += antorcha(150, hz - 180, 0.85) + antorcha(874, hz - 180, 0.85)
    return esc.Capas(fondo, medio, "")


def dunas(y, color, amp=90, fase=0.0):
    d = f"M {X0} {y}"
    for i in range(4):
        x = X0 + (i + 1) * ANCHO / 4
        d += f" Q {f(x - ANCHO / 8)} {f(y - amp * math.sin(i * 1.9 + fase) - amp * .4)} {f(x)} {f(y + (i % 2) * 20)}"
    return p_(d + f" V {H + 100} H {X0} Z", color, 7)


def palacio_fuera(x, y, s=1.0, color="#e8b870", domo=ORO, fuego=False):
    """Palacio indio visto de lejos; (x, y) es el centro de su base."""
    out = ""
    for dx, w, h in ((-360, 90, 380), (360, 90, 380)):
        out += r(dx - w / 2, -h, w, h, color, 7) + cupula(dx, -h, 110, TURQ, color)
    out += r(-300, -230, 600, 230, color, 7) + cupula(-200, -230, 150, TURQ, color) + cupula(200, -230, 150, TURQ, color)
    out += r(-150, -330, 300, 330, claro(color, 0.08), 7) + cupula(0, -330, 260, domo, color)
    out += mosaico("pf", -300, -200, 600, 34, AZUL, 34)
    out += p_(arco_lobulado(0, 0, 150, 240, 3), "#4a1e2e", 7)
    for dx in (-240, -150, 150, 240):
        out += p_(arco_lobulado(dx, -40, 54, 110, 2), "#4a1e2e", 6)
    for i in range(12):
        out += r(-300 + i * 52, -256, 30, 30, color, 5)
    if fuego:
        for i, (fx, fy) in enumerate(((-240, -250), (230, -250), (-60, -150), (330, -30))):
            llama = p_("M -36 0 Q -44 -60 -6 -120 Q 0 -70 22 -92 Q 52 -40 36 0 Z", "#ff7a1e", 6) + p_("M -18 0 Q -16 -40 4 -64 Q 24 -28 18 0 Z", "#ffd23a")
            out += en(fx, fy, f'<g>{ciclo("scale", ["1 1", "0.82 1.2", "1.12 0.88", "1 1"], 0.5 + i * 0.07)}{llama}</g>'
                      + f'<g opacity="0.45">{atm.humo(nid("hu"), 0, -110, "#6a4a5a", 4, 260, 2.6, 0.9)}</g>')
    return en(x, y, out, s)


def desierto(uid, hz=900, hora="ocaso", sol=(760, 520)):
    fondo = cielo(uid, hz, hora) + luz(sol[0], sol[1], 340, 340, "#ffd27a", 0.75) + f'<circle cx="{sol[0]}" cy="{sol[1]}" r="96" fill="#ffe6a0"/>'
    medio = dunas(hz - 30, "#b86a4a", 80, 0.6)
    frente = dunas(1400, "#4a2430", 70, 2.2)
    return esc.Capas(fondo, medio, frente)


def reloj(cx, cy, alto, nivel=0.62, cae=True, roto=False, brillo_=True):
    """El reloj de arena gigante, centrado en (cx, cy)."""
    w, h = alto * 0.56, alto / 2
    y0, y1 = cy - h, cy + h
    vidrio = (f"M {f(cx - w * .46)} {f(y0 + 30)} C {f(cx - w * .52)} {f(cy - h * .34)} {f(cx - 18)} {f(cy - h * .18)} {f(cx - 18)} {f(cy)} "
              f"C {f(cx - 18)} {f(cy + h * .18)} {f(cx - w * .52)} {f(cy + h * .34)} {f(cx - w * .46)} {f(y1 - 30)} "
              f"L {f(cx + w * .46)} {f(y1 - 30)} C {f(cx + w * .52)} {f(cy + h * .34)} {f(cx + 18)} {f(cy + h * .18)} {f(cx + 18)} {f(cy)} "
              f"C {f(cx + 18)} {f(cy - h * .18)} {f(cx + w * .52)} {f(cy - h * .34)} {f(cx + w * .46)} {f(y0 + 30)} Z")
    cid = nid("rel")
    arr = cy - h * 0.78 * nivel
    aba = y1 - 30 - h * 0.66 * (1 - nivel)
    arena = (p_(f"M {cx - w} {arr} Q {cx} {arr + 46} {cx + w} {arr} V {cy + 6} H {cx - w} Z", ARENA2)
             + p_(f"M {cx - w} {y1} V {aba + 50} Q {cx} {aba - 70} {cx + w} {aba + 50} V {y1} Z", ARENA))
    out = luz(cx, cy, w * 1.15, h * 1.2, "#ffc84a", 0.6) if brillo_ else ""
    out += (p_(vidrio, "#7ad0d8", 0, op=0.3) + f'<clipPath id="{cid}"><path d="{vidrio}"/></clipPath><g clip-path="url(#{cid})">{arena}'
            + (chorro(cx, cy - 10, aba - 40, max(10, alto * 0.018)) if cae else "") + "</g>"
            + p_(vidrio, borde=max(9, alto * 0.014))
            + p_(f"M {cx - w * .36} {y0 + 70} C {cx - w * .4} {cy - h * .5} {cx - w * .2} {cy - h * .3} {cx - w * .1} {cy - h * .18}",
                 borde=max(8, alto * 0.016), color="#ffffff", op=0.55))
    g = alto * 0.05
    for x in (cx - w * .6, cx + w * .6):
        out += r(x - g / 2, y0, g, alto, ORO, 7, g / 3) + r(x - g, cy - g, g * 2, g * 2, TURQ, 6, g / 2)
    for y, sig in ((y0, -1), (y1, 1)):
        out += (r(cx - w * .72, y - g * .8, w * 1.44, g * 1.6, ORO, 8, g * .5)
                + r(cx - w * .6, y + sig * g * .8 - g * .5, w * 1.2, g, "#c8902a", 7, g * .3)
                + "".join(f'<circle cx="{f(cx + k * w * .3)}" cy="{f(y)}" r="{f(g * .36)}" fill="{TURQ}" stroke="{TINTA}" stroke-width="5"/>' for k in (-2, -1, 0, 1, 2)))
    if roto:
        d = f"M {cx} {cy + h * .42} l -50 -36 l 16 -52 M {cx} {cy + h * .42} l 62 -20 l 40 -54 M {cx} {cy + h * .42} l -66 30 l -20 56 M {cx} {cy + h * .42} l 40 50"
        out += p_(d, borde=11) + p_(d, borde=5, color="#ffffff")
    return out


def sala_reloj(uid, hz=1000, hora="noche"):
    """Sala circular con arcos en torno al reloj."""
    fondo = grad(f"{uid}sr", [(0, "#14183c"), (0.7, "#3a2a56"), (1, "#7a4a4a")]) + r(X0, -200, ANCHO, hz + 220, f"url(#{uid}sr)")
    for i, x in enumerate((20, 266, 512, 758, 1004)):
        alto = 640 - abs(i - 2) * 30
        fondo += p_(arco_lobulado(x, hz, 200, alto, 3), "#1c2452", 8) + p_(arco_lobulado(x, hz, 176, alto - 20, 3), borde=8, color=ORO, op=0.8)
    fondo += mosaico(uid, X0, hz - 100, ANCHO, 100) + mosaico(uid, X0, 90, ANCHO, 74)
    medio = grad(f"{uid}sp", [(0, "#c89a6a"), (1, "#4a2a3a")]) + r(X0, hz, ANCHO, H, f"url(#{uid}sp)", 8)
    for k in (1.0, 0.72, 0.46):
        medio += f'<ellipse cx="512" cy="{hz + 150}" rx="{f(560 * k)}" ry="{f(150 * k)}" fill="none" stroke="{ORO if k != 0.72 else TURQ}" stroke-width="12"/>'
    return esc.Capas(fondo, medio, "")


# ================================================================ poses

QUIETO = POSES["de_pie"]
FIRME = POSES["decidido"]
CORRE = POSES["correr"].con(mano_b="puno")


# ================================================================ planos

def S001():
    """Primer plano del Príncipe con el reino cayendo detrás; a mitad, todo se rebobina."""
    uid, dur = "S001", DUR["S001"]
    cap = desierto(uid, 980, "tormenta", (790, 560))
    t = 2.35
    rnd = random.Random(4)

    def cae(svg, dx, dy, giro, retraso):
        # baja, se sostiene y vuelve a su sitio cuando el tiempo retrocede
        return (anim("translate", [0, retraso, t, t + 1.2], ["0 0", "0 0", f"{dx} {dy}", "0 0"], dur,
                     anim("rotate", [0, retraso, t, t + 1.2], ["0 0 0", "0 0 0", f"{giro} 0 0", "0 0 0"], dur, svg, SUAVE), SUAVE))

    ruina = palacio_fuera(512, 1010, 1.05, fuego=True)
    trozos = ""
    for i in range(14):
        x = rnd.choice((rnd.uniform(70, 300), rnd.uniform(730, 970)))
        y = rnd.uniform(520, 780)
        piedra = p_("M -30 -18 L 14 -30 L 34 6 L -6 30 Z", rnd.choice(("#e8b870", "#c8905a", TURQ, ORO)), 7)
        trozos += en(x, y, cae(piedra, rnd.randint(-60, 60), rnd.randint(260, 460), rnd.randint(-160, 160), 0.05 + i * 0.03), rnd.uniform(0.8, 1.5))
    base = QUIETO.con(brazo_b=((24, 34), (30, 128)), mano_b="puno", objeto="daga:14", cabeza_baja=6)
    pr = Actor(PRINCIPE, base, Vista(giro=-10), "dolor", (-0.6, 0.4), borde="#ff9a3a", luz=1, parpadeos=(1.3,),
               claves=[(0.1, {}), (0.6, {"pose": base.con(cabeza_baja=12, cabeza_ladeo=-6), "mirada": (-0.2, 0.7)}),
                       (t - 0.2, {}), (t + 0.35, {"pose": base.con(cabeza_baja=0, cabeza_ladeo=2), "expresion": "determinacion", "mirada": (0, 0)})])
    enc = encuadrar("medio", pr.esqueleto(), x=500, ajuste=1.02, dy=150)
    mover = transforma("translate", [0, 0.5], ["0 90", "0 0"], dur, LLEGA)
    return Plano(uid, dur, cap, detras=ruina + trozos + rebobinado(512, 720, t, dur, 640, 0.3, False),
                 actores=[(pr, enc)], mover=mover,
                 delante=granos(3, 700, 1000, 160, 260, 22, ARENA2, dur, 0.1),
                 atmosfera=polvo_oro(1, 34) + destello(t, "#fff1c0", 0.7),
                 rotulos=[rotulo("BORRADO", 310, 100, caja="#b8322c", t=t + 0.35)], vineta=0.6, foco=(500, 700), t_foto=3.2)


def S002():
    """General: el Príncipe carga con el sable al frente del ejército contra la puerta."""
    uid, dur = "S002", DUR["S002"]
    cap = desierto(uid, 920, "ocaso", (200, 470))
    pal = palacio_fuera(660, 930, 0.82, fuego=True)
    tropa = ""
    for i, (p, x, y, s) in enumerate(((SOLDADO, 130, 1010, 0.5), (SOLDADO2, 300, 985, 0.46), (SOLDADO2, 830, 1000, 0.5), (SOLDADO, 930, 1060, 0.6))):
        pose = CORRE.con(objeto="sable:-20", brazo_b=((100, 20), (170, 10)))
        tropa += anim("translate", [0, dur], [f"{-70 - i * 10} 30", "60 -10"], dur,
                      f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 0.34, i * 0.09)}{figura(p, pose, x, y, s, f"{uid}s{i}", 36, "furia", respira=False)}</g>', SUAVE)
    carga = CORRE.con(objeto="sable:28", brazo_b=((86, 34), (150, 24)), torso=16, cabeza_baja=-6)
    pr = Actor(PRINCIPE, carga, Vista(giro=34), "determinacion", borde="#ffc870", luz=-1, parpadeos=(),
               claves=[(0.1, {}), (0.6, {"pose": carga.con(brazo_b=((104, 20), (172, 8)), torso=8), "expresion": "furia"}),
                       (1.5, {"pose": carga.con(brazo_b=((66, 56), (80, 60)), torso=24)})])
    enc = Encuadre(490, 1215, 1.02)
    trote = (transforma("translate", [0, 1.2], ["-260 0", "0 0"], dur, LLEGA)
             + ciclo("translate", ["0 0", "0 -22", "0 0"], 0.36, suma=True))
    return Plano(uid, dur, cap, detras=pal + tropa, actores=[(sombra(470, 1225, 190), None), (pr, enc, trote)],
                 atmosfera=polvo_oro(2, 40, 700, 1300) + granos(5, 300, 1230, 280, 120, 26, ARENA, dur, 0.1),
                 vineta=0.55, foco=(560, 800), t_foto=1.7)


def S003():
    """Gran general del palacio asediado; el rey, de perfil en primer término, ordena el asalto."""
    uid, dur = "S003", DUR["S003"]
    cap = desierto(uid, 830, "ocaso", (830, 440))
    pal = anim("translate", [0, 0.6], ["0 60", "0 0"], dur, palacio_fuera(540, 850, 0.98, fuego=True))
    hueste = ""
    rnd = random.Random(9)
    for i in range(34):
        x, y = 30 + i * 29 + rnd.randint(-8, 8), rnd.randint(900, 960)
        h = (p_("M -14 0 L -10 -38 H 10 L 14 0 Z", "#3a1c2a", 4) + f'<circle cx="0" cy="-48" r="11" fill="#3a1c2a"/>'
             + p_("M 14 6 L 20 -86", borde=5, color="#2a1420") + p_("M 20 -86 l -7 -16 l 10 -6 Z", "#dfe6f2", 3))
        hueste += en(x, y, f'<g>{ciclo("translate", ["0 0", "0 -9", "0 0"], 0.5, rnd.random())}{h}</g>')
    flechas = ""
    for i in range(7):
        flechas += (f'<g opacity="0"><animate attributeName="opacity" begin="{f(0.3 + i * .16)}s" dur="0.9s" values="0;1;1;0"/>'
                    f'<animateTransform attributeName="transform" type="translate" begin="{f(0.3 + i * .16)}s" dur="0.9s" values="{80 + i * 40} {820 + i * 10};{420 + i * 60} {560 - i * 14}"/>'
                    + p_("M -34 22 L 30 -20", borde=8) + p_("M 30 -20 l -22 2 l 10 16 Z", ORO, 4) + "</g>")
    ordena = QUIETO.con(brazo_b=((40, 20), (80, 20)), mano_b="puno", objeto="sable:20", mano_a="puno")
    rey = Actor(REY, ordena, Vista(giro=38), "determinacion", (0.8, -0.2), borde="#ffc870", luz=1,
                claves=[(0.4, {}), (0.95, {"pose": ordena.con(brazo_b=((86, 40), (100, 60)), torso=8), "expresion": "furia"})])
    enc = Encuadre(250, 1500, 1.0)
    return Plano(uid, dur, cap, detras=pal + hueste + flechas, actores=[(rey, enc)],
                 atmosfera=polvo_oro(3, 30, 400, 1200), vineta=0.55, foco=(560, 760), t_foto=1.8)


def _mano_grande(wx, wy, forma, ang, k, espejo, codo, o=9):
    piel = PRINCIPE.piel
    brazo = detalle.brazo(codo, (wx, wy), piel, piel, o)
    d = (wx - codo[0], wy - codo[1])
    b0 = (codo[0] + d[0] * 0.55, codo[1] + d[1] * 0.55)
    b1 = (codo[0] + d[0] * 0.86, codo[1] + d[1] * 0.86)
    muneq = (p_(f"M {b0[0]} {b0[1]} L {b1[0]} {b1[1]}", borde=34 * k * 0.9 + 16)
             + p_(f"M {b0[0]} {b0[1]} L {b1[0]} {b1[1]}", borde=34 * k * 0.9, color="#6a3c20")
             + p_(f"M {(b0[0] + b1[0]) / 2} {(b0[1] + b1[1]) / 2} l 1 1", borde=40, color=ORO))
    return brazo + muneq + escribir([manos.mano(forma, (wx, wy), ang, espejo, k, piel, o, oscuro(piel, 0.2))])


def S004():
    """Detalle: en la cámara del tesoro, la mano del Príncipe agarra la daga del pedestal."""
    uid, dur = "S004", DUR["S004"]
    t = 1.45
    cap = salon(uid, 1000, "ocaso", True)
    rnd = random.Random(12)
    oro = ""
    for _ in range(90):
        x = rnd.uniform(-40, 1060)
        y = rnd.uniform(1150, 1500) + abs(x - 512) * -0.1
        oro += f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="34" ry="14" fill="{rnd.choice((ORO, ORO2, "#c8902a"))}" stroke="{TINTA}" stroke-width="5"/>'
    for x, y, c in ((150, 1150, "#e0264a"), (880, 1120, TURQ), (260, 1280, "#7ae08a")):
        oro += p_(f"M {x - 34} {y} L {x} {y - 34} L {x + 34} {y} L {x} {y + 30} Z", c, 6)
    pedestal = (p_("M 390 1040 H 634 L 690 1330 H 334 Z", "#e3b56a", 9) + r(350, 990, 324, 66, ORO, 9, 14)
                + mosaico(uid, 420, 1110, 184, 120, AZUL, 48))
    destellos = "".join(f'<g transform="translate({x} {y})"><g>{ciclo("scale", ["0.2 0.2", "1 1", "0.2 0.2"], 1.1, i * .23)}'
                        + p_("M 0 -34 Q 4 -4 34 0 Q 4 4 0 34 Q -4 4 -34 0 Q -4 -4 0 -34 Z", "#fff8dc") + "</g></g>"
                        for i, (x, y) in enumerate(((220, 1080), (810, 1060), (330, 560), (700, 500), (620, 930), (120, 1260))))
    fondo = luz(512, 760, 520, 520, "#ffc84a", 0.75) + rayos(512, 760, "#ffe6a0", 0.14, 12, dur, 24) + pedestal + oro + destellos
    d_ = daga(8)
    # la daga flota sobre el pedestal y sube con la mano
    arriba = en(512, 830, d_, 2.3)
    hoja = anim("translate", [0, t, t + 0.55], ["0 0", "0 0", "0 -150"], dur, arriba)
    puno = _mano_grande(584, 872, "puno", math.radians(184), 4.3, -1, (1200, 1420))
    mano_abierta = se_va(anim("translate", [0, 0.3, t], ["460 260", "340 190", "36 26"], dur,
                              _mano_grande(560, 880, "abierta", math.radians(190), 4.3, -1, (1200, 1420)), SUAVE), t, 0.08)
    mano_cerrada = aparece(anim("translate", [0, t, t + 0.55], ["0 0", "0 0", "0 -150"], dur, puno), t, 0.08)
    return Plano(uid, dur, cap, detras=fondo, actores=[(hoja + mano_abierta + mano_cerrada, None)],
                 atmosfera=polvo_oro(4, 30) + destello(t + 0.05, "#fff1c0", 0.6), vineta=0.66, foco=(512, 780), t_foto=2.6)


def S005():
    """Sobre el hombro: el Visir susurra al Príncipe y señala el reloj del fondo."""
    uid, dur = "S005", DUR["S005"]
    cap = salon(uid, 860, "tormenta", True)
    rel = luz(830, 760, 260, 320, "#ff6a8a", 0.4) + reloj(830, 760, 440, 0.8, True, False, False)
    pose = QUIETO.con(brazo_a=((24, 44), (50, 100)), mano_a="abierta", brazo_b=((48, 16), (26, 60)), mano_b="puno",
                      objeto="baston:0", torso=8, cabeza_ladeo=8)
    senala = pose.con(brazo_a=((58, 50), (92, 40)), mano_a="senala", torso=12)
    vis = Actor(VISIR, pose, Vista(giro=-22), ASTUTO, (-0.8, 0.1), borde="#ff5d8a", luz=1, parpadeos=(1.7,),
                claves=[(0.5, {}), (1.0, {"pose": senala, "mirada": (-0.9, 0)}), (1.9, {"pose": senala.con(cabeza_giro=-8), "mirada": (0.1, 0)})])
    enc = encuadrar("medio", vis.esqueleto(), x=606, ajuste=0.86, dy=215)
    pr = Actor(PRINCIPE, QUIETO.con(cabeza_giro=24), Vista(giro=34), "neutral", (0.7, 0), borde="#ffc870", luz=1,
               parpadeos=(0.9,), penumbra=0.2, claves=[(1.2, {}), (1.8, {"pose": QUIETO.con(cabeza_giro=8, cabeza_baja=8), "expresion": "sorpresa"})])
    encp = Encuadre(240, 1760, 1.26)
    return Plano(uid, dur, cap, detras=rel,
                 actores=[(vis, enc, transforma("translate", [0, 0.6], ["150 0", "0 0"], dur, LLEGA)), (pr, encp)],
                 atmosfera=atm.niebla(uid, 4, 1300, "#5b2a7e", 0.5, 5) + polvo_oro(6, 20),
                 rotulos=[rotulo("EL VISIR", 300, 92, caja="#5b2a7e", t=0.3)], vineta=0.68, foco=(600, 720), t_foto=1.7)


def S006():
    """Contrapicado: el Príncipe clava la daga en la base del reloj y la arena revienta."""
    uid, dur = "S006", DUR["S006"]
    t = 1.2
    cap = sala_reloj(uid, 1090)
    rel = reloj(590, 640, 900, 0.85, True, False)
    grietas = aparece(reloj(590, 640, 900, 0.85, True, True, False), t, 0.06)
    alza = QUIETO.con(brazo_b=((112, 30), (162, 20)), mano_b="puno", objeto="daga:120", brazo_a=((34, 30), (30, 60)),
                      pierna_a=((14, -10), (10, -14)), pierna_b=((14, 16), (10, 0)), torso=-6, cabeza_baja=-10)
    clava = alza.con(brazo_b=((62, 64), (78, 60)), torso=18, cabeza_baja=4)
    pr = Actor(PRINCIPE, alza, Vista(giro=62, picado=-8), "determinacion", borde="#ffd070", luz=1, parpadeos=(),
               claves=[(t - 0.45, {}), (t, {"pose": clava, "expresion": "furia"}),
                       (t + 0.7, {"pose": clava.con(torso=-10, brazo_a=((80, 20), (150, 20)), brazo_b=((44, 50), (60, 50))), "expresion": "miedo"})])
    enc = Encuadre(250, 1225, 0.94)
    boca = (520, 975)
    estallido = ""
    rnd = random.Random(6)
    for i in range(10):
        lado = -1 if i < 3 else 1
        sube, abre = rnd.uniform(160, 620), rnd.uniform(90, 470)
        d = (f"M {boca[0]} {boca[1]} C {f(boca[0] + lado * abre * 0.2)} {f(boca[1] - sube)} {f(boca[0] + lado * abre * 0.8)} {f(boca[1] - sube * 1.1)} "
             f"{f(boca[0] + lado * abre)} {f(boca[1] - sube * rnd.uniform(0.2, 0.7))}")
        ancho = rnd.randint(24, 52)
        estallido += (p_(d, borde=ancho, color=rnd.choice((ARENA, "#c8905a"))) + p_(d, borde=ancho * 0.45, color=ARENA2)
                      + f'<path d="{d}" fill="none" stroke="#fff3c4" stroke-width="10" stroke-linecap="round" stroke-dasharray="30 70">'
                        '<animate attributeName="stroke-dashoffset" dur="0.4s" repeatCount="indefinite" values="100;0"/></path>')
    for _ in range(46):
        estallido += (f'<circle cx="{f(boca[0] + rnd.uniform(-420, 440))}" cy="{f(boca[1] - rnd.uniform(-60, 520))}" r="{rnd.randint(7, 26)}" '
                      f'fill="{rnd.choice((ARENA, ARENA2, "#f8e2ae"))}" opacity="0.85"/>')
    estallido += luz(boca[0], boca[1] - 40, 300, 260, "#fff1c0", 0.9)
    estallido = aparece(zoom(estallido, *boca, [0, t, t + 0.8], [0.04, 0.04, 1], dur), t, 0.1)
    sacude = ciclo("translate", ["0 0", "7 -4", "-6 3", "4 5", "0 0"], 0.22)
    tiembla = f'<g>{sacude}{rel}{grietas}</g>'
    return Plano(uid, dur, cap, detras=tiembla + estallido + granos(8, *boca, 520, 420, 50, ARENA2, dur, t, (5, 13)),
                 actores=[(pr, enc)], atmosfera=polvo_oro(7, 30) + destello(t, "#fff1c0", 0.85, 0.5),
                 vineta=0.55, foco=(560, 800), t_foto=1.75)


def monstruo(x, y, s, uid, giro=0, fase=0.0, pose=None, granitos=True, semilla=1):
    """Un monstruo de arena que se balancea y suelta polvo."""
    pose = pose or QUIETO.con(brazo_a=((40, 40), (50, 70)), brazo_b=((48, 30), (40, 66)), mano_a="abierta", mano_b="abierta",
                              torso=20, cabeza_ladeo=10, cabeza_baja=-6, pierna_a=((14, 0), (6, 0)), pierna_b=((14, 8), (6, 0)))
    cuerpo = figura(MONSTRUO, pose, x, y, s, uid, giro, "furia", respira=False)
    out = f'<g>{ciclo("rotate", [f"-2.5 {x} {y}", f"2.5 {x} {y}", f"-2.5 {x} {y}"], 1.5, fase)}{cuerpo}</g>'
    if granitos:
        out += granos(semilla, x, y - 380 * s, 140 * s, 260 * s, 12, ARENA2, 4, 0, (3 * s + 1, 7 * s + 1))
    return out


def S007():
    """Picado: desde lo alto, una ola de arena barre la ciudad y la gente queda convertida."""
    uid, dur = "S007", DUR["S007"]
    fondo = grad(f"{uid}g", [(0, "#d98a52"), (1, "#f0c078")]) + r(X0, -200, ANCHO, H + 300, f"url(#{uid}g)")
    rnd = random.Random(17)
    casas = ""
    for fila, y in enumerate((520, 660, 800, 950)):
        for col in range(6):
            x = -30 + col * 200 + (fila % 2) * 90 + rnd.randint(-20, 20)
            k = 0.6 + fila * 0.16
            muro = rnd.choice(("#f4d8a0", "#e8b870", "#c8855a"))
            c = (r(-70, -20, 140, 100, muro, 6) + p_("M -70 -20 L -50 -56 H 90 L 70 -20 Z", claro(muro, 0.25), 6)
                 + p_(arco_lobulado(-24, 80, 40, 66, 2), "#4a1e2e", 5) + r(24, 6, 26, 34, "#4a1e2e", 4))
            if rnd.random() < 0.4:
                c += cupula(10, -40, 84, rnd.choice((TURQ, ORO)), muro)
            casas += en(x, y, c, k)
    casas = palacio_fuera(512, 420, 0.52) + casas
    gente, arenas = "", ""
    for i, (x, y, s) in enumerate(((214, 1140, 0.7), (415, 1040, 0.6), (650, 1170, 0.72), (850, 1050, 0.62))):
        giro = -20 + i * 14
        humano = figura(ALDEANO.con(color=("#3f7a8c", "#8e3a4a", "#4a7a3a", "#6a4a8a")[i]), POSES["manos_arriba"], x, y, s,
                        f"{uid}h{i}", giro, "miedo")
        tm = (0.75, 1.1, 1.4, 1.75)[i]
        gente += se_va(humano, tm, 0.2)
        arenas += aparece(monstruo(x, y, s, f"{uid}m{i}", giro, i * .3, semilla=i + 2), tm, 0.2)
    ola = r(-640, -100, 300, H + 200, ARENA, op=0.3) + r(-1500, -100, 880, H + 200, ARENA, op=0.2)
    for _ in range(110):
        y = rnd.uniform(40, H - 40)
        hondo = rnd.random()
        x = -130 - 430 * hondo + 110 * math.sin(y / 190)
        ola += (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rnd.uniform(34, 100))}" fill="{rnd.choice(("#b87a3a", ARENA, ARENA, ARENA2))}" '
                f'opacity="{f(0.75 - 0.45 * hondo)}"/>')
    for k in range(14):
        y = 90 + k * 100
        x = -90 + 110 * math.sin(y / 190) + rnd.uniform(-40, 50)
        ola += p_(f"M {f(x - 250)} {y} Q {f(x - 90)} {y - 34} {f(x + 40)} {y - 6} q 26 14 4 30", borde=9, color="#fff3c4", op=0.8)
    frente = anim("translate", [0, 0.2, 2.9], ["0 0", "0 0", "1700 0"], dur, ola, "0 0 1 1")
    tinte = aparece(f'<rect x="-100" y="-100" width="{W + 200}" height="{H + 200}" fill="#c8822a" opacity="0.28"/>', 1.2, 1.2)
    return Plano(uid, dur, esc.Capas(fondo, casas, ""), actores=[(gente + arenas, None)],
                 delante=frente + tinte,
                 atmosfera=polvo_oro(8, 50, 200, 1350),
                 vineta=0.55, foco=(512, 760), t_foto=1.3)


def S008():
    """Primer plano del rey convirtiéndose en monstruo, con otros al fondo."""
    uid, dur = "S008", DUR["S008"]
    t = 1.75
    cap = salon(uid, 860, "tormenta", True)
    atras = (monstruo(150, 1060, 0.92, f"{uid}m1", 24, 0, semilla=3) + monstruo(890, 1040, 0.86, f"{uid}m2", -28, 0.6, semilla=4))
    atras = anim("translate", [0, 1.4], ["0 90", "0 0"], dur, atras)
    pose = QUIETO.con(cabeza_baja=2)
    gira = pose.con(cabeza_baja=10, cabeza_ladeo=-8, torso=5)
    rey = Actor(REY, pose, Vista(giro=6), "miedo", borde="#ffc870", luz=1, parpadeos=(0.6,),
                claves=[(0.4, {}), (1.2, {"pose": gira, "expresion": "dolor"})])
    ra = Actor(REY_ARENA, pose, Vista(giro=6), "furia", parpadeos=(), borde="#ffd23a", luz=1,
               claves=[(0.4, {}), (1.2, {"pose": gira}), (t + 0.7, {"pose": gira.con(cabeza_ladeo=10, cabeza_baja=14, torso=12)})])
    enc = encuadrar("primer", rey.esqueleto(), x=512, ajuste=0.68, dy=300)
    # la arena trepa de abajo arriba antes de la transformación
    cid = nid("sube")
    trepa = (f'<clipPath id="{cid}"><rect x="-100" y="1600" width="1224" height="1700">'
             f'<animate attributeName="y" begin="0.35s" dur="{f(t - 0.35)}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1500;150"/></rect></clipPath>'
             f'<g clip-path="url(#{cid})">{actor_suelto(uid, 1, ra, enc, dur)}</g>')
    borde = (f'<g opacity="0"><animate attributeName="opacity" begin="0.35s" dur="{f(t)}s" values="0;1;1;0"/>'
             f'<g><animateTransform attributeName="transform" type="translate" begin="0.35s" dur="{f(t - 0.35)}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="0 1500;0 150"/>'
             + granos(21, 512, 0, 420, 90, 46, ARENA2, dur, 0.3, (5, 13)) + "</g></g>")
    return Plano(uid, dur, cap, detras=atras, actores=[(se_va(actor_suelto(uid, 0, rey, enc, dur), t, 0.1), None), (trepa + borde, None)],
                 atmosfera=polvo_oro(9, 36) + destello(t, "#ffd27a", 0.5), vineta=0.7, foco=(512, 640), t_foto=2.9)


class Mitad:
    """Recorte de media pantalla para planos partidos."""

    def __init__(self, x0, w):
        self.cid, self.x0, self.w = nid("mit"), x0, w

    def __call__(self, svg):
        return (f'<clipPath id="{self.cid}"><rect x="{self.x0}" y="-100" width="{self.w}" height="{H + 200}"/></clipPath>'
                f'<g clip-path="url(#{self.cid})">{svg}</g>')


def S009():
    """Pantalla partida: la daga protege al Príncipe; el bastón, al Visir."""
    uid, dur = "S009", DUR["S009"]
    def fondo(x0, c1, c2):
        return (grad(f"{uid}{x0}", [(0, c1), (1, c2)]) + r(x0 - 100, -200, 712, H + 300, f"url(#{uid}{x0})"))

    def burbuja(x, color):
        return (luz(x, 760, 300, 470, color, 0.7)
                + f'<ellipse cx="{x}" cy="760" rx="220" ry="430" fill="none" stroke="{color}" stroke-width="10" opacity="0.8">'
                  f'<animate attributeName="rx" dur="1.2s" repeatCount="indefinite" values="214;232;214"/></ellipse>')

    pose = QUIETO.con(brazo_b=((30, 34), (60, 130)), mano_b="puno", objeto="daga:0", mano_a="puno", cabeza_baja=4)
    pr = Actor(PRINCIPE, pose, Vista(giro=20), "miedo", (0.5, 0), borde="#ffd860", luz=1, parpadeos=(1.4,),
               claves=[(0.3, {}), (0.8, {"pose": pose.con(brazo_b=((16, 50), (-44, 140))), "expresion": "determinacion"})])
    vb = QUIETO.con(brazo_b=((46, 14), (30, 60)), mano_b="puno", objeto="baston:0", brazo_a=((10, 10), (-40, 90)))
    vi = Actor(VISIR, vb, Vista(giro=-20), "neutral", (-0.4, 0), borde="#ff5d8a", luz=-1, parpadeos=(0.9,),
               claves=[(0.9, {}), (1.5, {"expresion": ASTUTO, "pose": vb.con(cabeza_baja=10, cabeza_ladeo=-6)})])
    e1 = Encuadre(300, 1350, 1.14)
    e2 = Encuadre(740, 1340, 1.1)
    iz, de = Mitad(-100, 612), Mitad(512, 612)
    arena = lambda s, x: espiral(x, 760, 560, dur, 0, 1, ARENA, 3, 0.8)
    izq = iz(fondo(0, "#4a2a16", "#c8822a") + arena(1, 270) + burbuja(286, "#ffe27a") + actor_suelto(uid, 0, pr, e1, dur))
    der = de(fondo(512, "#1c0c30", "#6a2a5a") + arena(2, 760) + burbuja(740, "#ff6a9a") + actor_suelto(uid, 1, vi, e2, dur))
    izq = anim("translate", [0, 0.4], ["-520 0", "0 0"], dur, izq)
    der = anim("translate", [0.0, 0.55, 0.95], ["520 0", "520 0", "0 0"], dur, der)
    raya = p_(f"M 512 -100 V {H + 100}", borde=26) + p_(f"M 512 -100 V {H + 100}", borde=10, color=ORO2)
    return Plano(uid, dur, esc.Capas(r(-200, -200, W + 400, H + 400, "#160c22")), delante=izq + der + aparece(raya, 0.3, 0.1), camara=0,
                 atmosfera=polvo_oro(10, 30), vineta=0.5, t_foto=2.3)


def S010():
    """Medio: Farah tensa el arco, gira la cabeza a cámara."""
    uid, dur = "S010", DUR["S010"]
    cap = salon(uid, 880, "ocaso")
    baja = QUIETO.con(brazo_a=((20, 56), (12, 66)), mano_a="puno", brazo_b=((20, 20), (10, 60)), mano_b="puno",
                      objeto="flecha:0", cabeza_giro=0)
    tensa = baja.con(brazo_a=((16, 88), (6, 92)), brazo_b=((86, 6), (-100, 40)), torso=-2, cabeza_giro=-4)
    fa = Actor(FARAH, baja, Vista(giro=56), "determinacion", (0.8, 0), borde="#ffd090", luz=1, parpadeos=(2.0,),
               claves=[(0.15, {}), (0.8, {"pose": tensa}), (1.6, {"mirada": (0.0, 0), "pose": tensa.con(cabeza_giro=-42)})])
    enc = encuadrar("medio", fa.esqueleto(), x=420, ajuste=0.84, dy=160)
    return Plano(uid, dur, cap, actores=[(fa, enc, transforma("translate", [0, 0.45], ["130 30", "0 0"], dur, LLEGA))],
                 atmosfera=polvo_oro(11, 30) + atm.brillo(uid, 800, 500, 400, 400, "#ffd27a", 0.25),
                 rotulos=[rotulo("FARAH", 300, 104, caja=TURQ, t=0.35)], vineta=0.6, foco=(500, 640), t_foto=2.0)


def S011():
    """Detalle: el pulgar pulsa la daga y el jarrón roto se recompone hacia atrás."""
    uid, dur = "S011", DUR["S011"]
    t = 1.0
    cap = salon(uid, 900, "tormenta", True)
    jarron = ("M -90 -190 H 90 L 56 -130 C 170 -60 170 110 62 190 H -62 C -170 110 -170 -60 -56 -130 Z")
    cortes = [(-170, -200, 170, 60), (0, -200, 170, 70), (-170, -140, 170, 100), (0, -130, 170, 110),
              (-170, -40, 170, 100), (0, -20, 170, 90), (-170, 60, 170, 140), (0, 70, 170, 130)]
    rnd = random.Random(31)
    jx, jy = 310, 700
    piezas = ""
    for x, y, w, h in cortes:
        cid = nid("casco")
        cxp, cyp = x + w / 2, y + h / 2
        dibujo = (p_(jarron, "#2a8fb0", 10) + p_("M -130 -10 Q 0 30 130 -10 M -120 60 Q 0 100 120 60", borde=16, color=ORO)
                  + p_("M -70 -90 Q -112 -20 -96 60", borde=12, color="#8fe0f0"))
        pieza = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})">{dibujo}</g>'
        dx, dy, a = cxp * 1.8 + rnd.randint(-90, 90), 420 - y + rnd.randint(-60, 40), rnd.randint(-150, 150)
        piezas += anim("translate", [0, t, t + 1.5], [f"{f(dx)} {f(dy)}", f"{f(dx)} {f(dy)}", "0 0"], dur,
                       f'<g transform="translate({f(cxp)} {f(cyp)})">' + anim("rotate", [0, t, t + 1.5], [str(a), str(a), "0"], dur,
                       f'<g transform="translate({f(-cxp)} {f(-cyp)})">{pieza}</g>', SUAVE) + "</g>", SUAVE)
    mesa = r(120, 892, 390, 40, ORO, 8, 10) + r(150, 930, 330, 340, "#6a3424", 9) + mosaico(uid, 190, 980, 250, 150, AZUL, 50)
    escena = mesa + en(jx, jy, piezas)
    d_ = en(680, 850, daga(8), 1.85, -12)
    puno = _mano_grande(752, 870, "puno", math.radians(188), 3.6, -1, (1250, 1360))
    pulsa = anim("translate", [0, t - 0.3, t, t + 0.2], ["0 40", "0 0", "0 16", "0 10"], dur, d_ + puno, SUAVE)
    onda = "".join(f'<circle cx="668" cy="985" r="30" fill="none" stroke="#fff0a8" stroke-width="18" opacity="0">'
                   f'<animate attributeName="r" begin="{f(t + i * 0.3)}s" dur="0.9s" values="30;700"/>'
                   f'<animate attributeName="opacity" begin="{f(t + i * 0.3)}s" dur="0.9s" values="1;0"/></circle>' for i in range(3))
    reb = rebobinado(420, 720, t, dur, 520, 0.2, True, 400, 0.6)
    return Plano(uid, dur, cap, detras=reb + escena, actores=[(pulsa + onda, None)],
                 atmosfera=polvo_oro(12, 30), vineta=0.62, foco=(520, 780), t_foto=1.85)


def sierra(x, y, rad, giro=1, periodo=0.5):
    pts = []
    for i in range(32):
        a = 2 * math.pi * i / 32
        k = rad if i % 2 else rad * 0.76
        pts.append(f"{f(k * math.cos(a))} {f(k * math.sin(a))}")
    d = "M " + " L ".join(pts) + " Z"
    g = (p_(d, "#c9d0da", 8) + f'<circle r="{rad * .46}" fill="#8d97a8" stroke="{TINTA}" stroke-width="7"/>'
         + p_(f"M {-rad * .4} 0 H {rad * .4} M 0 {-rad * .4} V {rad * .4}", borde=9) + f'<circle r="{rad * .12}" fill="{ORO}"/>')
    rot = f'<animateTransform attributeName="transform" type="rotate" dur="{periodo}s" repeatCount="indefinite" values="0;{360 * giro}"/>'
    return en(x, y, f"<g>{rot}{g}</g>")


def pendulo(x, y, largo, amp, periodo, fase):
    hoja = (p_(f"M 0 0 V {largo}", borde=26) + p_(f"M 0 0 V {largo}", borde=12, color="#8a6a3a")
            + p_(f"M -190 {largo - 10} Q -120 {largo + 150} 0 {largo + 160} Q 120 {largo + 150} 190 {largo - 10} Q 90 {largo + 60} 0 {largo + 56} Q -90 {largo + 60} -190 {largo - 10} Z", "#d6dce6", 9)
            + p_(f"M -150 {largo + 44} Q -80 {largo + 124} 0 {largo + 134}", borde=9, color="#ffffff"))
    return en(x, y, f'<g>{ciclo("rotate", [str(amp), str(-amp), str(amp)], periodo, fase)}{hoja}</g>')


def S012():
    """General del pasillo de trampas: cae una cuchilla, rebobina y esta vez la esquiva."""
    uid, dur = "S012", DUR["S012"]
    fondo = grad(f"{uid}t", [(0, "#1a1230"), (1, "#8a4a3a")]) + r(X0, -200, ANCHO, H + 300, f"url(#{uid}t)")
    for i, k in enumerate((1.0, 0.76, 0.56, 0.4)):
        w, alto, base = 1040 * k, 1000 * k, 700 + 450 * k
        fondo += p_(arco_lobulado(512, base, w, alto, 4), "none", 44 * k + 8) + p_(arco_lobulado(512, base, w, alto, 4), "none", 34 * k, mezcla("#e3b56a", "#3a2040", i * 0.22))
    fondo += r(442, 640, 140, 240, "#ffcf7a") + luz(512, 740, 220, 260, "#ffd27a", 0.7)
    medio = p_("M 442 880 H 582 L 1180 1600 H -150 Z", "#a86a48", 8)
    for y in (910, 960, 1030, 1130, 1270, 1450):
        medio += p_(f"M -100 {y} H 1120", borde=5, color="#5a2a2a", op=0.6)
    for x, y0, y1, w in ((60, 300, 1180, 90), (964, 300, 1180, 90), (230, 470, 1010, 54), (794, 470, 1010, 54)):
        medio += columna(x, y0, y1, w)
    medio += pendulo(512, 130, 620, 40, 1.7, 0.2) + sierra(96, 1020, 130, 1) + sierra(940, 940, 108, -1)
    pinchos = "".join(p_(f"M {x} 1240 l 26 -110 l 26 110 Z", "#d6dce6", 7) for x in range(640, 900, 56))
    medio += anim("translate", [0, 0.4, 0.6, 1.1, 1.7], ["0 120", "0 120", "0 0", "0 0", "0 120"], dur, pinchos, SUAVE)
    t = 0.95
    corre = CORRE.con(torso=24, objeto="daga:80", brazo_b=((24, 50), (80, 60)))
    cae = POSES["caido"].con(objeto="daga:80", mano_b="puno")
    agacha = corre.con(torso=46, cabeza_baja=-18, pierna_a=((6, 70), (4, -20)), pierna_b=((6, 30), (4, -90)))
    pr = Actor(PRINCIPE, agacha, Vista(giro=56), "miedo", borde="#ffd070", luz=1, parpadeos=(),
               claves=[(0.0, {"pose": corre, "expresion": "determinacion"}), (0.45, {"pose": corre}),
                       (t, {"pose": agacha, "expresion": "miedo"}), (t + 0.5, {"pose": corre, "expresion": "determinacion"}),
                       (t + 1.1, {"pose": agacha}), (t + 1.6, {"pose": corre.con(torso=12)})])
    enc = Encuadre(500, 1190, 0.82)
    # avanza, se frena, el tiempo lo devuelve atrás y vuelve a pasar
    mueve = transforma("translate", [0, t, t + 0.6, t + 1.6], ["-330 0", "20 0", "-300 0", "170 0"], dur, SUAVE)
    reb = (f'<g>' + aparece(se_va(rebobinado(512, 760, t, dur, 520, 0.24, True, 390), t + 0.7, 0.25), 0, 0.01) + "</g>")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(pr, enc, mueve)], delante=reb,
                 atmosfera=polvo_oro(13, 24), vineta=0.65, foco=(512, 780), t_foto=2.6)


def S013():
    """Gran general: el Príncipe y Farah suben por la escalera exterior de la torre."""
    uid, dur = "S013", DUR["S013"]
    cap = desierto(uid, 1180, "ocaso", (170, 560))
    torre = (p_("M 420 1600 L 480 380 H 900 L 960 1600 Z", "#c8855a", 10) + cupula(690, 390, 380, TURQ, "#e8b870")
             + mosaico(uid, 476, 440, 428, 56, AZUL, 56))
    for y in (560, 790):
        for x in (690, 820):
            torre += p_(arco_lobulado(x, y + 130, 70, 150, 2), "#4a1e2e", 8) + luz(x, y + 60, 60, 80, "#ffc060", 0.6, 2.5 + x / 500)
    n = 17
    perfil = "M -40 1600"
    huellas = ""
    for i in range(n):
        x, y = -40 + i * 62, 1300 - i * 36
        perfil += f" V {y} H {x + 62}"
        huellas += r(x - 6, y - 14, 76, 20, ORO, 6, 5)
    esc_ = p_(perfil + " V 1600 Z", "#c9904e", 9)
    for d_ in (90, 190):
        esc_ += p_(f"M -40 {1300 + d_} L {-40 + n * 62} {1300 + d_ - n * 36}", borde=9, color="#a86a3a")
    esc_ += huellas
    def sube(x, y):
        return transforma("translate", [0, dur], [f"{f(x)} {f(y)}", f"{f(x + 186)} {f(y - 108)}"], dur, "0.35 0.2 0.65 0.8")
    trote = lambda fase: ciclo("translate", ["0 0", "0 -20", "0 0"], 0.42, fase, suma=True)
    corre = CORRE.con(torso=14, brazo_b=((14, 46), (10, 120)))
    fa = Actor(FARAH, corre, Vista(giro=50), "determinacion", borde="#ffd090", luz=-1, parpadeos=())
    pr = Actor(PRINCIPE, corre.con(objeto="daga:30"), Vista(giro=50), "determinacion", borde="#ffd090", luz=-1, parpadeos=())
    # Farah va delante y arriba; el Príncipe la sigue con la daga
    ef, ep = Encuadre(0, 0, 0.56), Encuadre(0, 0, 0.6)
    act = [(f"<g>{sube(430, 1010)}<g>{trote(0.2)}{actor_suelto(uid, 0, fa, ef, dur)}</g></g>", None),
           (f"<g>{sube(170, 1160)}<g>{trote(0)}{actor_suelto(uid, 1, pr, ep, dur)}</g></g>", None)]
    return Plano(uid, dur, cap, detras=torre + esc_, actores=act,
                 atmosfera=polvo_oro(14, 36),
                 vineta=0.5, foco=(560, 700), camara=1)


def S014():
    """Primer plano de los dos: junto al reloj, se miran y se sonrojan."""
    uid, dur = "S014", DUR["S014"]
    cap = sala_reloj(uid, 1040)
    fondo = (reloj(512, 660, 760, 0.55, True, False) + luz(512, 560, 520, 520, "#ff9a7a", 0.55))
    pp = QUIETO.con(cabeza_baja=4, cabeza_ladeo=-2)
    pr = Actor(PRINCIPE, pp, Vista(giro=50), "neutral", (0.8, 0), borde="#ffc870", luz=1, parpadeos=(1.2,),
               claves=[(0.35, {}), (1.1, {"pose": pp.con(cabeza_ladeo=10, cabeza_baja=8), "expresion": TIERNA})])
    fa = Actor(FARAH, pp, Vista(giro=-50), "sorpresa", (-0.8, 0), borde="#ffc870", luz=-1, parpadeos=(1.7,),
               claves=[(0.5, {}), (1.3, {"pose": pp.con(cabeza_ladeo=-10, cabeza_baja=2), "expresion": TIERNA, "mirada": (-0.6, -0.2)})])
    e1 = encuadrar("primer", pr.esqueleto(), x=272, ajuste=0.64, dy=260)
    e2 = encuadrar("primer", fa.esqueleto(), x=756, ajuste=0.64, dy=300)
    corazon = "M 0 30 C -64 -10 -46 -62 0 -30 C 46 -62 64 -10 0 30 Z"
    cor = ""
    for i, (x, y, s) in enumerate(((512, 560, 1.5), (440, 470, 0.8), (600, 430, 0.95))):
        t = 1.1 + i * 0.28
        cor += aparece(anim("translate", [0, t, dur], [f"{x} {y + 80}", f"{x} {y + 80}", f"{x} {y - 40}"], dur,
                            f'<g>{ciclo("scale", [str(s), str(s * 1.14), str(s)], 0.7)}{p_(corazon, "#ff5d7a", 8)}</g>', SUAVE), t, 0.2)
    return Plano(uid, dur, cap, detras=fondo,
                 actores=[(pr, e1, transforma("translate", [0, 1.6], ["-60 0", "10 0"], dur, SUAVE)),
                          (fa, e2, transforma("translate", [0, 1.6], ["60 0", "-10 0"], dur, SUAVE))],
                 delante=cor, atmosfera=polvo_oro(15, 40), vineta=0.6, foco=(512, 640), t_foto=2.2)


def S015():
    """Contrapicado: el Visir alza el bastón y estira la garra hacia la daga."""
    uid, dur = "S015", DUR["S015"]
    cap = sala_reloj(uid, 1080)
    fondo = (reloj(770, 560, 700, 0.5, True, False) + rayos(360, 520, "#c04aa0", 0.16, 10, dur, -26)
             + luz(420, 620, 500, 600, "#8a2ab0", 0.7))
    base = QUIETO.con(brazo_b=((44, 12), (30, 40)), mano_b="puno", objeto="baston:4", brazo_a=((20, 20), (20, 60)), mano_a="abierta")
    garra = base.con(brazo_a=((52, 52), (60, 74)), brazo_b=((36, 14), (44, 40)), torso=8, cabeza_baja=12, cabeza_ladeo=-5)
    vi = Actor(VISIR, base, Vista(giro=8, picado=-16), "desprecio", borde="#ff4ad0", luz=1, parpadeos=(0.7,),
               claves=[(0.3, {}), (1.0, {"pose": garra, "expresion": ASTUTO}), (2.2, {"pose": garra.con(cabeza_baja=2), "expresion": ex("feliz", ceja_int=20, ceja_ext=-16, boca_ancho=46, boca_abajo=30)})])
    enc = encuadrar("contrapicado", vi.esqueleto(), x=530, ajuste=0.82, dy=270)
    # la daga que codicia, flotando en primer término
    meta = en(190, 1050, f'<g>{ciclo("translate", ["0 0", "0 -24", "0 0"], 1.8)}{daga(8)}</g>', 1.25, 30)
    halos = "".join(f'<circle cx="512" cy="540" r="40" fill="none" stroke="#e0a0ff" stroke-width="12" opacity="0">'
                    f'<animate attributeName="r" begin="{f(1.6 + i * .3)}s" dur="1s" repeatCount="indefinite" values="80;620"/>'
                    f'<animate attributeName="opacity" begin="{f(1.6 + i * .3)}s" dur="1s" repeatCount="indefinite" values="0.8;0"/></circle>' for i in range(3))
    return Plano(uid, dur, cap, detras=fondo + halos, actores=[(vi, enc)], delante=luz(190, 1080, 220, 220, "#ffd860", 0.6) + meta,
                 atmosfera=atm.niebla(uid, 8, 1300, "#5b2a7e", 0.6, 5),
                 rotulos=[rotulo("INMORTAL", 300, 100, caja="#5b2a7e", t=1.8)], vineta=0.66, foco=(512, 620), t_foto=2.6)


def S016():
    """Picado: el Príncipe, sobre el reloj, hunde la daga con las dos manos; el tiempo se arranca."""
    uid, dur = "S016", DUR["S016"]
    t = 1.6
    fondo = grad(f"{uid}g", [(0, "#4a2a56"), (1, "#14183c")]) + r(X0, -200, ANCHO, H + 300, f"url(#{uid}g)")
    for rad, col, g in ((760, ORO, 16), (620, TURQ, 40), (500, ORO, 10), (350, AZUL, 60)):
        fondo += f'<ellipse cx="512" cy="1020" rx="{rad}" ry="{rad * .56}" fill="none" stroke="{col}" stroke-width="{g}"/>'
    # la tapa del reloj vista desde arriba, con la ranura para la daga
    tapa = (f'<ellipse cx="560" cy="1150" rx="380" ry="190" fill="#c8902a" stroke="{TINTA}" stroke-width="10"/>'
            f'<ellipse cx="560" cy="1116" rx="380" ry="190" fill="{ORO}" stroke="{TINTA}" stroke-width="10"/>'
            f'<ellipse cx="560" cy="1116" rx="270" ry="132" fill="#7ad0d8" stroke="{TINTA}" stroke-width="8"/>'
            f'<ellipse cx="560" cy="1130" rx="230" ry="100" fill="{ARENA2}"/>'
            f'<ellipse cx="660" cy="1124" rx="62" ry="24" fill="#3a2416" stroke="{TINTA}" stroke-width="6"/>')
    tapa += "".join(f'<circle cx="{f(560 + 326 * math.cos(a))}" cy="{f(1116 + 162 * math.sin(a))}" r="18" fill="{TURQ}" stroke="{TINTA}" stroke-width="6"/>' for a in [i * math.pi / 5 for i in range(10)])
    alza = QUIETO.con(brazo_b=((100, 40), (178, 6)), brazo_a=((96, 40), (-170, 10)), mano_a="puno", mano_b="puno",
                      pierna_a=((14, 40), (6, -50)), pierna_b=((14, 8), (6, -90)), torso=-8, cabeza_baja=-6, objeto="daga:180")
    clava = alza.con(brazo_b=((14, 58), (-8, 62)), brazo_a=((14, 62), (-52, 58)), torso=18, cabeza_baja=4)
    pr = Actor(PRINCIPE, alza, Vista(giro=62, picado=18), "determinacion", borde="#ffe08a", luz=1, parpadeos=(),
               claves=[(0.5, {}), (t - 0.45, {"pose": alza.con(torso=-14), "expresion": "furia"}), (t, {"pose": clava})])
    enc = Encuadre(430, 1210, 1.08)
    estalla = (aparece(espiral(560, 800, 640, dur, t, -1, ARENA2, 5, 0.9), t, 0.3, 0.9)
               + aparece(rayos(662, 1100, "#fff0b0", 0.34, 14, dur, -90), t, 0.2))
    onda = "".join(f'<ellipse cx="662" cy="1124" rx="60" ry="26" fill="none" stroke="#fff4c0" stroke-width="20" opacity="0">'
                   f'<animate attributeName="rx" begin="{f(t + i * .25)}s" dur="0.9s" values="60;900"/><animate attributeName="ry" begin="{f(t + i * .25)}s" dur="0.9s" values="26;460"/>'
                   f'<animate attributeName="opacity" begin="{f(t + i * .25)}s" dur="0.9s" values="1;0"/></ellipse>' for i in range(3))
    reb = aparece(f'<rect width="{W}" height="{H}" fill="#a8661c" opacity="0.28"/>', t + 0.5, 0.6)
    return Plano(uid, dur, esc.Capas(fondo, tapa, ""), detras=estalla, actores=[(pr, enc)], delante=onda,
                 atmosfera=polvo_oro(16, 34) + reb + destello(t, "#fff6d0", 0.95, 0.6),
                 vineta=0.55, foco=(560, 900), t_foto=1.35)


def S017():
    """Gran general: el reino se reconstruye hacia atrás, el sol retrocede y vuelve el día."""
    uid, dur = "S017", DUR["S017"]
    t = 1.5
    fondo = cielo(uid + "n", 900, "tormenta") + aparece(cielo(uid + "d", 900, "dia"), 0.9, 1.3)
    sol = (f'<g><animateTransform attributeName="transform" type="rotate" dur="{f(t + 0.3)}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" '
           f'values="0 512 1100;-300 512 1100"/>' + luz(820, 560, 210, 210, "#ffd27a", 0.8) + f'<circle cx="820" cy="560" r="70" fill="#ffe6a0"/></g>')
    medio = dunas(920, "#c8804a", 70, 1.0)
    pal = palacio_fuera(512, 1110, 1.12)
    rnd = random.Random(19)
    cortes = []
    for i in range(5):
        for j in range(3):
            x, y = 40 + i * 190, 540 + j * 195
            cid = nid("pz")
            dx, dy = rnd.randint(-260, 260), rnd.randint(200, 520)
            pieza = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="191" height="196"/></clipPath>'
            cortes.append(pieza + anim("translate", [0, 0.1 + (2 - j) * 0.2, 0.8 + (2 - j) * 0.3], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur,
                                       f'<g clip-path="url(#{cid})"><use href="#{uid}pal"/></g>', SUAVE))
    # el palacio se define una vez y cada trozo lo reutiliza
    piezas = se_va(f'<defs><g id="{uid}pal">{pal}</g></defs>' + "".join(cortes), t + 0.45, 0.2) + aparece(f'<use href="#{uid}pal"/>', t + 0.3, 0.2)
    reb = se_va(rebobinado(512, 560, 0.02, dur, 560, 0.2, True, 360, 0.6), t + 0.6, 0.4)
    frente = dunas(1250, "#e0a860", 60, 3.0)
    return Plano(uid, dur, esc.Capas(fondo + sol, medio, ""), actores=[(piezas + frente, None)], delante=reb,
                 atmosfera=polvo_oro(17, 40) + destello(t + 0.3, "#ffffff", 0.6, 0.6), vineta=0.45, foco=(512, 760), t_foto=1.7)


def S018():
    """Sobre el hombro: todo en calma; Farah mira al desconocido y retrocede."""
    uid, dur = "S018", DUR["S018"]
    cap = salon(uid, 880, "dia")
    calma = QUIETO.con(brazo_a=((12, 16), (-30, 76)), brazo_b=((12, 16), (-30, 76)), cabeza_ladeo=6)
    alerta = QUIETO.con(brazo_a=((24, 24), (20, 96)), brazo_b=((14, 30), (-40, 100)), mano_a="abierta", torso=-9, cabeza_ladeo=-9)
    fa = Actor(FARAH, calma, Vista(giro=-20), "neutral", (-0.6, 0), borde="#ffe0a0", luz=1, parpadeos=(0.5, 2.4),
               claves=[(1.2, {}), (1.75, {"pose": alerta, "expresion": "sorpresa"}), (2.8, {"pose": alerta.con(cabeza_ladeo=4), "expresion": ex("desprecio", ceja_int=-6, ceja_ext=-16)})])
    enc = encuadrar("medio", fa.esqueleto(), x=660, ajuste=0.86, dy=130)
    mano = QUIETO.con(brazo_b=((36, 36), (56, 66)), mano_b="abierta", cabeza_giro=14)
    pr = Actor(PRINCIPE, QUIETO.con(cabeza_giro=16), Vista(giro=146), "tristeza", borde="#ffe0a0", luz=1, parpadeos=(), penumbra=0.18,
               claves=[(0.6, {}), (1.2, {"pose": mano})])
    encp = Encuadre(300, 1700, 1.18)
    duda = aparece(zoom(f'<text x="845" y="450" text-anchor="middle" font-family="Arial Black" font-size="190" fill="#fff6da" stroke="{TINTA}" stroke-width="22" paint-order="stroke">?</text>',
                        845, 390, [0, 1.75, 2.05, 2.3], [0.2, 0.2, 1.2, 1], dur), 1.75, 0.15)
    return Plano(uid, dur, cap, actores=[(fa, enc, transforma("translate", [0, 1.2, 1.75, 2.1], ["-20 0", "0 0", "40 0", "34 0"], dur, SUAVE)), (pr, encp)],
                 delante=duda, atmosfera=atm.polvo(18, 30, "#fff6c8", 300, 1200, 0.9) + atm.brillo(uid, 512, 500, 520, 420, "#ffffff", 0.2),
                 vineta=0.45, foco=(640, 640), t_foto=2.7)


def S019():
    """General: en los aposentos el Príncipe cuenta la historia, hiere al Visir (arena) y ella escucha."""
    uid, dur = "S019", DUR["S019"]
    t = 2.35
    cap = salon(uid, 850, "noche", True)
    habla = QUIETO.con(brazo_a=((40, 40), (60, 90)), brazo_b=((30, 34), (44, 100)), mano_a="abierta", mano_b="abierta")
    amplia = habla.con(brazo_a=((80, 30), (110, 40)), brazo_b=((70, 40), (100, 50)), torso=-4)
    guardia = QUIETO.con(brazo_b=((70, 30), (130, 20)), mano_b="puno", objeto="daga:70", torso=6,
                         pierna_a=((14, -12), (8, -18)), pierna_b=((14, 20), (8, 0)))
    tajo = guardia.con(brazo_b=((48, 70), (74, 74)), torso=20, pierna_b=((16, 44), (8, 0)))
    pr_habla = Actor(PRINCIPE, habla, Vista(giro=34), "tristeza", (0.6, 0), borde="#ffc870", luz=1, parpadeos=(0.8,),
                     claves=[(0.8, {"pose": amplia, "expresion": "determinacion"})])
    pr_lucha = Actor(PRINCIPE, guardia, Vista(giro=58), "furia", borde="#ffc870", luz=1, parpadeos=(),
                     claves=[(t + 0.05, {}), (t + 0.45, {"pose": tajo})])
    encp = Encuadre(236, 1215, 0.82)
    cruz = QUIETO.con(brazo_a=((12, 14), (-10, 70)), brazo_b=((12, 14), (-10, 70)))
    fa = Actor(FARAH, cruz, Vista(giro=-28), "desprecio", (-0.7, 0), borde="#ffc870", luz=-1, parpadeos=(1.3, 3.6),
               claves=[(0.7, {}), (1.3, {"expresion": "sorpresa", "pose": cruz.con(cabeza_ladeo=8)}), (t + 1.6, {"expresion": TIERNA, "pose": cruz.con(cabeza_ladeo=10)})])
    encf = Encuadre(830, 1190, 0.76)
    fa.pasos = 1
    pr_habla.pasos = 1
    vb = QUIETO.con(brazo_b=((80, 30), (130, 30)), mano_b="puno", objeto="baston:-30", brazo_a=((50, 50), (70, 60)), mano_a="abierta", torso=10)
    herido = vb.con(torso=-24, cabeza_baja=-14, brazo_a=((100, 10), (140, 10)), brazo_b=((100, 10), (130, 10)))
    vi = Actor(VISIR, vb, Vista(giro=-48), "furia", borde="#ff5d8a", luz=-1, parpadeos=(),
               claves=[(t + 0.4, {}), (t + 0.8, {"pose": herido, "expresion": "miedo"})])
    env = Encuadre(590, 1160, 0.82)
    vi.pasos = 1
    pr_lucha.pasos = 1
    visir = (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t - 0.3)}s" dur="0.3s" fill="freeze" values="0;1"/>'
             f'<animate attributeName="opacity" begin="{f(t + 0.85)}s" dur="0.4s" fill="freeze" values="1;0"/>'
             + atm.humo(nid("vh"), 590, 1140, "#5b2a7e", 6, 420, 2.0, 1.6) + actor_suelto(uid, 2, vi, env, dur) + "</g>")
    polvareda = aparece(granos(41, 590, 780, 340, 360, 70, "#c890e0", dur, t + 0.8, (6, 15)) + granos(42, 590, 800, 300, 320, 40, ARENA2, dur, t + 0.8), t + 0.8, 0.1)
    # la historia contada: burbuja de arena con el reloj
    cuento = (luz(430, 430, 260, 210, ARENA2, 0.7)
              + "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#f6e3b4" stroke="{TINTA}" stroke-width="7"/>' for x, y, rr in ((300, 660, 18), (330, 606, 28)))
              + p_("M 270 500 C 200 430 270 300 370 320 C 420 240 590 250 620 340 C 720 340 740 480 650 520 C 640 600 500 620 450 570 C 390 620 270 590 270 500 Z", "#f6e3b4", 8)
              + reloj(430, 440, 230, 0.6, True, False, False) + en(575, 470, daga(8, False), 0.8, 30))
    cuento = se_va(aparece(zoom(f'<g>{ciclo("translate", ["0 0", "0 -14", "0 0"], 2.0)}{cuento}</g>', 330, 620, [0, 0.35, 0.8], [0.1, 0.1, 1], dur), 0.35, 0.2), t - 0.4, 0.3)
    princ = se_va(actor_suelto(uid, 0, pr_habla, encp, dur), t - 0.15, 0.2) + aparece(
        anim("translate", [0, t + 0.05, t + 0.45], ["0 0", "0 0", "90 0"], dur, actor_suelto(uid, 1, pr_lucha, encp, dur)), t - 0.2, 0.2)
    tajo_luz = (f'<path d="M 420 640 Q 640 700 650 960" fill="none" stroke="#fff6d0" stroke-width="30" stroke-linecap="round" opacity="0">'
                f'<animate attributeName="opacity" begin="{f(t + 0.3)}s" dur="0.5s" values="0;1;0"/></path>')
    return Plano(uid, dur, cap, actores=[(cuento, None), (visir, None), (actor_suelto(uid, 3, fa, encf, dur), None), (princ, None)],
                 delante=tajo_luz + polvareda, atmosfera=polvo_oro(19, 24) + destello(t + 0.4, "#ffffff", 0.6, 0.35),
                 vineta=0.55, foco=(512, 720), t_foto=t + 0.78)


def tienda(uid, hz=860):
    """Tienda del ejército persa de noche: lona, abertura con estrellas, farol y alfombra."""
    fondo = r(X0, -200, ANCHO, H + 300, "#7a2e38")
    for i in range(-2, 10):
        x = i * 140
        fondo += p_(f"M 512 -140 L {x} {hz + 260} L {x + 70} {hz + 260} Z", "#8e3a40", op=0.85)
    hueco = f"M 512 120 C 470 400 380 620 300 {hz + 200} H 724 C 644 620 554 400 512 120 Z"
    cid = nid("abre")
    fuera = cielo(uid + "f", hz + 60, "noche") + dunas(hz + 40, "#2a2050", 60, 1.5) + f'<circle cx="590" cy="540" r="44" fill="#f3f1dc"/>' + palacio_fuera(470, hz + 30, 0.24, "#2a2050", "#3a3070")
    fondo += f'<clipPath id="{cid}"><path d="{hueco}"/></clipPath><g clip-path="url(#{cid})">{fuera}</g>' + p_(hueco, borde=16, color=ORO)
    for s in (-1, 1):
        x = lambda d: 512 + s * d
        fondo += p_(f"M {x(0)} 120 C {x(60)} 420 {x(150)} 600 {x(260)} {hz - 100} C {x(200)} {hz} {x(230)} {hz + 120} {x(250)} {hz + 240} L {x(420)} {hz + 240} C {x(300)} 700 {x(140)} 350 {x(0)} 120 Z", "#5a1c2a", 8)
        fondo += p_(f"M {x(220)} {hz - 120} L {x(310)} {hz - 90}", borde=24, color=ORO)
    medio = grad(f"{uid}al", [(0, "#8a4a2a"), (1, "#3a1a1a")]) + r(X0, hz + 200, ANCHO, H, f"url(#{uid}al)", 8)
    medio += p_(f"M 130 {hz + 230} H 894 L 1080 {H + 60} H -60 Z", "#1f6a72", 9) + p_(f"M 170 {hz + 262} H 854 L 1000 {H + 40} H 22 Z", "none", 14, ORO)
    farol = (p_("M 0 -520 V -70", borde=8) + p_("M -44 -70 H 44 L 30 -40 H -30 Z", ORO, 6)
             + p_("M -36 -40 H 36 L 48 40 L 28 70 H -28 L -48 40 Z", "#ffd25a", 8) + p_("M -16 -40 V 70 M 16 -40 V 70", borde=6, color="#c8902a")
             + p_("M -30 70 H 30 L 14 98 H -14 Z", ORO, 6))
    medio += luz(170, 480, 360, 360, "#ffb04a", 0.75, 3.3) + en(170, 480, f'<g>{ciclo("rotate", ["-4 0 -520", "4 0 -520", "-4 0 -520"], 2.8)}{farol}</g>')
    medio += luz(512, 1000, 600, 420, "#ff9a4a", 0.3)
    return esc.Capas(fondo, medio, "")


def cojin(x, y, w, color):
    return (p_(f"M {x - w} {y} Q {x - w - 20} {y - 70} {x - w + 40} {y - 56} Q {x} {y - 80} {x + w - 40} {y - 56} Q {x + w + 20} {y - 70} {x + w} {y} Q {x + w + 16} {y + 46} {x + w - 40} {y + 36} Q {x} {y + 56} {x - w + 40} {y + 36} Q {x - w - 16} {y + 46} {x - w} {y} Z", color, 8)
            + p_(f"M {x - w + 20} {y - 8} Q {x} {y + 10} {x + w - 20} {y - 8}", borde=9, color=ORO))


def S020():
    """Tienda de noche: Farah sonríe sin creerle; el Príncipe se vuelve a cámara con la daga."""
    uid, dur = "S020", DUR["S020"]
    t = 2.2
    # primera mitad: los dos sentados en los cojines
    cap = tienda(uid, 860)
    sent = POSES["sentado"]
    cuenta = sent.con(brazo_b=((24, 40), (40, 96)), mano_b="abierta", torso=8)
    pr = Actor(PRINCIPE, cuenta, Vista(giro=46), "neutral", (0.7, 0), borde="#ffb050", luz=-1, parpadeos=(0.9,),
               claves=[(0.3, {}), (0.9, {"pose": cuenta.con(brazo_b=((50, 40), (90, 70)), torso=12)}), (1.7, {"pose": cuenta.con(cabeza_baja=12), "expresion": "tristeza"})])
    escucha = sent.con(brazo_a=((20, 30), (-30, 110)), cabeza_ladeo=-6)
    fa = Actor(FARAH, escucha, Vista(giro=-44), "neutral", (-0.7, 0), borde="#ffb050", luz=1, parpadeos=(1.2,),
               claves=[(0.5, {}), (1.1, {"pose": escucha.con(cabeza_ladeo=10, torso=-6), "expresion": INCREDULA})])
    uno = (cap.fondo + cap.medio + cojin(262, 1180, 170, "#8e1f2e") + cojin(766, 1180, 170, "#5b2a7e")
           + actor_suelto(uid, 0, pr, Encuadre(268, 1190, 1.02), dur) + actor_suelto(uid, 1, fa, Encuadre(756, 1190, 0.98), dur))
    # segunda mitad: la pregunta a cámara
    pose = QUIETO.con(brazo_b=((24, 34), (30, 130)), mano_b="puno", objeto="daga:8", cabeza_ladeo=4)
    z = Actor(PRINCIPE, pose.con(cabeza_giro=22), Vista(giro=2), "tristeza", (0.8, 0), borde="#ffb050", luz=1, parpadeos=(t + 1.3,),
              claves=[(t + 0.1, {}), (t + 0.7, {"pose": pose, "mirada": (0, 0), "expresion": "neutral"}),
                      (t + 1.2, {"pose": pose.con(cabeza_baja=8), "expresion": "determinacion"})])
    ez = encuadrar("medio", z.esqueleto(), x=500, ajuste=1.0, dy=230)
    cap2 = tienda(uid + "b", 920)
    dos = (cap2.fondo + cap2.medio + zoom(actor_suelto(uid, 2, z, ez, dur) + granos(50, 650, 920, 180, 220, 18, ARENA2, dur, t),
                                           500, 800, [0, t, dur], [1.0, 1.0, 1.08], dur, SUAVE))
    return Plano(uid, dur, esc.Capas(""), delante=se_va(uno, t, 0.25) + aparece(dos, t, 0.25), camara=0,
                 atmosfera=polvo_oro(20, 30),
                 rotulos=[rotulo("¿TÚ LO\nBORRARÍAS?", 370, 88, caja="#b8322c", t=t + 0.5)], vineta=0.6, t_foto=3.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

HOJAS = ("principe", "farah", "visir", "rey", "monstruo")


def hoja_personaje(nombre):
    suelo = 1290
    fondo = "#f1e8d8"
    if nombre == "principe":
        pose = QUIETO.con(brazo_b=((30, 24), (40, 110)), mano_b="puno", objeto="daga:14", mano_a="puno",
                          pierna_a=((12, 0), (6, 0)), pierna_b=((12, 0), (6, 0)))
        cuerpo = figura(PRINCIPE, pose, 500, suelo, 1.34, "hpr", 10, "determinacion")
    elif nombre == "farah":
        pose = QUIETO.con(brazo_a=((30, 14), (28, 40)), mano_a="puno", objeto="arco:0")
        cuerpo = figura(FARAH, pose, 520, suelo, 1.34, "hfa", 12, "feliz")
    elif nombre == "visir":
        pose = QUIETO.con(brazo_b=((40, 12), (26, 50)), mano_b="puno", objeto="baston:0", brazo_a=((12, 14), (-50, 80)))
        cuerpo = figura(VISIR, pose, 490, suelo, 1.28, "hvi", 10, ASTUTO)
    elif nombre == "rey":
        cuerpo = figura(REY, FIRME, 512, suelo, 1.32, "hre", 10, "neutral")
    else:
        fondo = "#e6d4b4"
        cuerpo = monstruo(512, suelo, 1.34, "hmo", 8, semilla=9, granitos=False)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{fondo}"/>{sombra(512, suelo + 12, 230, 0.2)}{cuerpo}</svg>')


def aligerar(svg):
    """Lo mismo, escrito en corto: coordenadas enteras, sin espacios de sobra y
    sin curvas de aceleración donde el tramo ya es recto."""
    def trazado(m):
        d = re.sub(r"-?\d+\.\d+", lambda n: str(round(float(n[0]))), m[0])
        return re.sub(r" ?([MCLQAZ]) ?", r"\1", d)

    svg = svg.replace("0.333 0.333 0.667 0.667", "0 0 1 1")
    svg = re.sub(r'calcMode="spline" (keyTimes="[^"]*") keySplines="0 0 1 1(?:;0 0 1 1)*"', r"\1", svg)
    return re.sub(r'(?:d|values)="M [^"]*"', trazado, svg)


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
            render.png(nav, tmp, SALIDA / f"{k}.png", 1.0)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
