"""
«Horizon Zero Dawn: la historia de Aloy»: 21 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/aloy.py             # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/aloy.py S003 rost   # algo suelto

Salida: data/ilustraciones/horizon_zero_dawn_la_historia_de_aloy/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: ni logos ni material del juego.
"""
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

from v2 import atmosfera as atm, cara, detalle, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, mezcla, escribir, transforma,  # noqa: E402
                     ciclo, anima, LLEGA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "horizon_zero_dawn_la_historia_de_aloy"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-04" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, ANCHO = esc.X0, esc.X1 - esc.X0

PELIRROJO = "#d4561f"
CUERO = "#8a5230"
PIEL_ANIMAL = "#d9c3a0"
MORADO = "#b06bff"
LILA = "#dcc0ff"
AZUL = "#4fd2ff"
ROJO = "#ff3b3b"
METAL = "#c9d0da"
METAL2 = "#8d97a8"
CHASIS = "#2b2f3d"
NEGRO = "#17141f"

_ids = itertools.count()


def nid(pre="g"):
    """Id único dentro del proceso para degradados y recortes."""
    return f"{pre}{next(_ids)}"


# ================================================================ reparto

ALOY = Personaje("aloy", piel="#f2c3a2", pelo=("aloy", PELIRROJO), ojos="#4a8a5a", superior="aloy",
                 color=CUERO, interior="#3f7f86", pantalon="#5a3d2c", zapatos="#4a2e1e", mandibula="fina",
                 corpulencia=0.9, accesorios=("pecas", "foco", "arco"))
ALOY_N = ALOY.con(color="#9a6a42", accesorios=("pecas", "nino"))
ALOY_F = ALOY_N.con(accesorios=("pecas", "nino", "foco"))          # la niña ya con el foco
SOBECK = ALOY.con(pelo=("sobeck", PELIRROJO), superior="bata", color="#eef2f8", interior="#2f4a7a",
                  pantalon="#2c3450", zapatos="#1c2238", corpulencia=0.92, accesorios=("pecas",))
ROST = Personaje("rost", piel="#d9a178", pelo=("rost", "#6b5648"), ojos="#5a4632", superior="pieles",
                 color="#6a4430", interior="#b89a74", pantalon="#43321f", zapatos="#2e2016",
                 mandibula="cuadrada", corpulencia=1.34, barba="completa",
                 accesorios=("trenza_barba", "pintura"))
ENCAPUCHADO = Personaje("encapuchado", piel="#3a2028", pelo=("capucha", "#8e1f28"), ojos="#ff3030",
                        superior="armadura_roja", color="#a32630", interior="#3a1418", pantalon="#3d1a20",
                        zapatos="#1a1014", corpulencia=1.14, accesorios=("mascara",))
MATRIARCA = Personaje("matriarca", piel="#c98f6c", pelo=("melena", "#d8d4cc"), ojos="#4a3a2a",
                      superior="pieles", color="#3f5a6a", interior="#d8c8a0", pantalon="#3a3048",
                      zapatos="#2a2018", mandibula="redonda", corpulencia=0.98, accesorios=("tocado",))
TRIBU = [Personaje(f"tribu{i}", piel=piel, pelo=(pelo, pc), superior="pieles", color=ropa, interior=inte,
                   pantalon=pan, zapatos="#3a2618", mandibula=mand, corpulencia=corp,
                   barba=barba, accesorios=acc)
         for i, (piel, pelo, pc, ropa, inte, pan, mand, corp, barba, acc) in enumerate((
             ("#c98c66", "melena", "#2c1c14", "#7a5a34", "#c8a878", "#4a3624", "fina", 0.95, "", ("pintura",)),
             ("#efbf9a", "puntas", "#c99a48", "#3f6a52", "#cdb890", "#3e3a2c", "cuadrada", 1.15, "completa", ()),
             ("#8c5a3c", "rapado", "#18100c", "#8a4a32", "#d0a870", "#3a2a22", "cuadrada", 1.1, "", ("pintura",)),
             ("#e8b08c", "rizos", "#5a3018", "#4a5a7a", "#c0b090", "#33303c", "redonda", 1.0, "", ())))]


# ================================================================ rasgos y ropa propios

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_cabeza_base = cara.cabeza
_torso_base = rig._torso
_brazo_base = rig._brazo
_figura_base = rig.figura


def _cam(d, color, o, borde=1.0, op=1):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=o * borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op)


def _lin(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _circ(x, y, rad, color, o=0, op=1):
    return N("circle", cx=x, cy=y, r=rad, fill=color, stroke=TINTA if o else "none", stroke_width=o, opacity=op)


def _balanceo(grados, x, y, periodo=2.6, fase=0.0):
    return ('<animateTransform attributeName="transform" type="rotate" '
            f'dur="{f(periodo)}s" begin="{f(-fase)}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
            'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" '
            f'values="0 {f(x)} {f(y)};{f(grados)} {f(x)} {f(y)};0 {f(x)} {f(y)}"/>')


def _trenza(x0, y0, x1, y1, color, o, n=7, grosor=17, cuenta="#3fb6c8", op=1, fase=0.0):
    """Cadena de nudos con una cuenta y la punta suelta; se mece desde la raíz."""
    hijos = []
    for i in range(n):
        u = i / (n - 1)
        x = x0 + (x1 - x0) * u + 7 * math.sin(u * 2.6)
        y = y0 + (y1 - y0) * u
        k = grosor * (1 - 0.35 * u)
        hijos.append(N("ellipse", cx=x + (3 if i % 2 else -3), cy=y, rx=k, ry=k * 1.15,
                       fill=oscuro(color, 0.08) if i % 2 else color, stroke=TINTA, stroke_width=o * 0.7, opacity=op))
    xf = x1 + 7 * math.sin(2.6)
    hijos.append(N("rect", x=xf - 10, y=y1 + 8, width=20, height=16, rx=6, fill=cuenta, stroke=TINTA,
                   stroke_width=o * 0.7, opacity=op))
    hijos.append(_cam(f"M {f(xf - 8)} {f(y1 + 24)} Q {f(xf - 16)} {f(y1 + 50)} {f(xf - 4)} {f(y1 + 58)} "
                      f"Q {f(xf + 2)} {f(y1 + 40)} {f(xf + 8)} {f(y1 + 24)} Z", color, o, 0.7, op))
    g = G(*hijos)
    g.extra = _balanceo(2.4, x0, y0, 2.8, fase)
    return g


def _escala_cabeza(p):
    return 1.16 if "nino" in p.accesorios else 1.0


def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    k = _escala_cabeza(p)
    return T("scale", f(k), _cabeza_base(p, psi, expr, mirada, uid, o / k, luz, parpadeo, baja, psi_ref))


def pelo_detras(p, psi):
    estilo, color = p.pelo
    s = math.sin(psi)
    k = _escala_cabeza(p)
    osc = oscuro(color, 0.18)
    if estilo == "aloy":
        d = (f"M -98 -60 C {f(-148 - 20 * s)} 10 {f(-120 - 34 * s)} 110 {f(-168 - 34 * s)} 208 "
             f"Q {f(-112 - 40 * s)} 190 {f(-92 - 40 * s)} 244 Q {f(-48 - 40 * s)} 196 {f(-6 - 40 * s)} 232 "
             f"Q {f(50 - 40 * s)} 190 {f(96 - 36 * s)} 236 Q {f(108 - 36 * s)} 188 {f(160 - 30 * s)} 196 "
             f"C {f(114 - 30 * s)} 110 {f(142 - 20 * s)} 10 98 -60 Z")
        hijos = [_cam(d, osc, 7),
                 _lin(f"M {f(-108 - 16 * s)} 30 Q {f(-96 - 30 * s)} 110 {f(-122 - 34 * s)} 170 M {f(108 - 16 * s)} 30 "
                      f"Q {f(96 - 30 * s)} 110 {f(116 - 34 * s)} 172", color, 9),
                 _trenza(-70 - 30 * s, 60, -112 - 52 * s, 240, color, 7, 7, 17, "#e8b23a", 1, 0.6),
                 _trenza(64 - 34 * s, 70, 92 - 62 * s, 262, color, 7, 7, 17, "#3fb6c8", 1, 1.3)]
    elif estilo == "sobeck":
        d = (f"M -102 -56 C {f(-134 - 16 * s)} 20 {f(-116 - 24 * s)} 100 {f(-124 - 24 * s)} 132 "
             f"Q {f(-70 - 30 * s)} 150 {f(-36 - 30 * s)} 118 L {f(36 - 30 * s)} 118 Q {f(70 - 30 * s)} 150 "
             f"{f(124 - 24 * s)} 132 C {f(116 - 24 * s)} 100 {f(134 - 16 * s)} 20 102 -56 Z")
        hijos = [_cam(d, osc, 7)]
    elif estilo == "capucha":
        d = (f"M {f(-10 - 10 * s)} -176 C -124 -166 -150 -40 -138 60 Q -150 130 -176 176 L 176 176 "
             f"Q 150 130 138 60 C 150 -40 124 -166 {f(-10 - 10 * s)} -176 Z")
        hijos = [_cam(d, oscuro(color, 0.3), 8)]
    elif estilo == "rost":
        hijos = [_trenza(-40 - 70 * s, -40, -96 - 90 * s, 110, color, 7, 6, 19, "#c8563a")]
    else:
        hijos = [_pelo_detras_base(p, psi)]
    return T("scale", f(k), *hijos)


def pelo_delante(p, psi, o):
    estilo, color = p.pelo
    s = math.sin(psi)
    cx = 70 * s
    brillo = claro(color, 0.34)
    if estilo == "aloy":
        casco = (f"M -104 20 C -128 -86 -74 -132 {f(6 * s)} -132 C 76 -132 128 -86 104 20 C 96 -12 90 -36 {f(70 + cx)} -54 "
                 f"Q {f(34 + cx)} -44 {f(10 + cx)} -82 Q {f(-16 + cx)} -50 {f(-50 + cx)} -52 "
                 f"Q {f(-70 + cx)} -44 {f(-84 + cx * 0.6)} -30 C -96 -18 -98 0 -104 20 Z")
        hijos = [_cam(casco, color, o),
                 _lin(f"M {f(-72 + cx)} -88 Q {f(-36 + cx)} -114 {f(2 + cx)} -108 M {f(26 + cx)} -106 Q {f(58 + cx)} -98 {f(76 + cx)} -74",
                      brillo, o * 1.1, 0.85),
                 # trencita cosida sobre la frente
                 _lin(f"M -100 -44 Q {f(cx)} -124 100 -44", TINTA, o * 2.9),
                 _lin(f"M -100 -44 Q {f(cx)} -124 100 -44", oscuro(color, 0.16), o * 1.9),
                 _lin(f"M -100 -44 Q {f(cx)} -124 100 -44", brillo, o * 0.7)]
        hijos[-1].a["stroke-dasharray"] = "8 12"
        for lado, cuenta, largo in ((-1, "#3fb6c8", 176), (1, "#e8b23a", 150)):
            x, k, vis = cara._proy(lado * 1.3, psi, 108)
            detras = math.cos(lado * 1.3 + psi) > -0.15
            hijos.append(_trenza(x, -30, x + 8 * lado, largo, color, o, 8, 15, cuenta,
                                 1 if detras else 0, 0.4 * lado))
        return G(*hijos)
    if estilo == "sobeck":
        casco = (f"M -106 62 C -134 -80 -72 -130 {f(8 * s)} -130 C 76 -130 134 -80 106 62 C 96 24 94 -14 {f(78 + cx)} -44 "
                 f"Q {f(20 + cx)} -46 {f(-30 + cx)} -92 Q {f(-46 + cx)} -58 {f(-82 + cx)} -40 C -96 -10 -98 30 -106 62 Z")
        return G(_cam(casco, color, o),
                 _lin(f"M {f(-18 + cx)} -100 Q {f(34 + cx)} -74 {f(82 + cx)} -62 M {f(-80 + cx)} -80 Q {f(-60 + cx)} -102 {f(-34 + cx)} -108",
                      brillo, o * 1.1, 0.85))
    if estilo == "rost":
        casco = (f"M -98 -18 C -116 -86 -62 -122 0 -122 C 62 -122 116 -86 98 -18 C 88 -52 74 -70 {f(50 + cx)} -76 "
                 f"Q {f(26 + cx)} -66 {f(cx)} -84 Q {f(-26 + cx)} -66 {f(-50 + cx)} -76 C -74 -70 -88 -52 -98 -18 Z")
        nudo = f"M {f(-30 - 30 * s)} -114 C {f(-46 - 30 * s)} -156 {f(46 - 30 * s)} -156 {f(30 - 30 * s)} -114 Z"
        return G(_cam(nudo, color, o), _cam(casco, color, o),
                 _lin(f"M {f(-56 + cx)} -98 Q {f(-20 + cx)} -112 {f(16 + cx)} -108", "#b8aca0", o, 0.8),
                 _lin(f"M {f(-24 - 30 * s)} -122 H {f(24 - 30 * s)}", "#c8563a", o * 2))
    if estilo == "capucha":
        d = (f"M -128 76 C -152 -90 -84 -168 {f(-6 * s)} -172 C 84 -168 152 -90 128 76 L {f(82 + 20 * s)} 96 "
             f"C 112 -20 {f(72 + cx)} -86 {f(cx)} -88 C {f(-72 + cx)} -86 -112 -20 {f(-82 + 20 * s)} 96 Z")
        return G(_cam(d, color, o), _lin(f"M {f(cx * 0.5)} -168 Q {f(cx * 0.7)} -130 {f(cx)} -92", oscuro(color, 0.3), o * 1.4),
                 _lin(f"M -108 -30 Q {f(cx - 30)} -150 {f(cx + 70)} -130", claro(color, 0.18), o, 0.7))
    return _pelo_delante_base(p, psi, o)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    extra = [_accesorios_base(p, psi, o)]
    if "pecas" in ac:
        for lado in (-1, 1):
            for dx, dy, rr in ((0.46, 24, 3.6), (0.62, 30, 3.2), (0.32, 33, 3), (0.55, 40, 2.8), (0.74, 21, 2.6)):
                x, k, vis = cara._proy(lado * dx, psi, 90)
                extra.append(_circ(x, dy, rr, "#b4673f", 0, 0.8 * vis))
        x, k, vis = cara._proy(0, psi, 96)
        extra.append(_circ(x - 8, 6, 2.4, "#b4673f", 0, 0.7 * vis))
    if "pintura" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.55, psi, 92)
            extra.append(_lin(f"M {f(x - 24 * k)} 24 L {f(x + 24 * k)} 34 M {f(x - 18 * k)} 42 L {f(x + 18 * k)} 50",
                              "#b8392c" if p.nombre == "rost" else "#3a78a0", o * 1.5, 0.92 * vis))
        extra.append(_lin(f"M {f(cx - 8)} -78 L {f(cx - 4)} -52 M {f(cx + 10)} -78 L {f(cx + 7)} -52", "#b8392c", o * 1.3, frente))
    if "trenza_barba" in ac:
        gris = p.pelo[1]
        barba = (f"M {f(cx - 82)} 56 Q {f(cx - 74)} 140 {f(cx - 30)} 156 Q {f(cx)} 170 {f(cx + 30)} 156 "
                 f"Q {f(cx + 74)} 140 {f(cx + 82)} 56 Q {f(cx + 40)} 108 {f(cx)} 98 Q {f(cx - 40)} 108 {f(cx - 82)} 56 Z")
        bigote = (f"M {f(cx)} 40 Q {f(cx - 34)} 36 {f(cx - 56)} 84 Q {f(cx - 28)} 62 {f(cx)} 60 "
                  f"Q {f(cx + 28)} 62 {f(cx + 56)} 84 Q {f(cx + 34)} 36 {f(cx)} 40 Z")
        extra += [_cam(barba, gris, o, 1, frente), _cam(bigote, claro(gris, 0.1), o, 0.8, frente),
                  _trenza(cx - 34, 152, cx - 44, 214, gris, o, 4, 14, "#c8563a", frente, 0.2),
                  _trenza(cx + 34, 152, cx + 44, 214, gris, o, 4, 14, "#c8563a", frente, 0.9)]
    if "foco" in ac:
        x, k, vis = cara._proy(1.16, psi, 101)
        w = 0.55 + 0.45 * k
        halo = G(_circ(x, -18, 30, MORADO, 0, 0.3 * vis), _circ(x, -18, 19, MORADO, 0, 0.35 * vis))
        halo.extra = ('<animate attributeName="opacity" dur="1.1s" repeatCount="indefinite" values="1;0.35;1"/>')
        extra += [halo,
                  _cam(f"M {f(x - 16 * w)} -30 L {f(x + 18 * w)} -20 L {f(x - 10 * w)} 0 Z", "#eef2fb", o, 0.9, vis),
                  _circ(x - 2 * w, -17, 5, MORADO, 0, vis)]
    if "mascara" in ac:
        cara_ = (f"M {f(cx - 76)} -62 Q {f(cx)} -90 {f(cx + 76)} -62 L {f(cx + 68)} 46 Q {f(cx + 30)} 108 {f(cx)} 112 "
                 f"Q {f(cx - 30)} 108 {f(cx - 68)} 46 Z")
        extra += [_cam(cara_, "#2a1218", o, 1, frente),
                  _lin(f"M {f(cx)} -14 L {f(cx)} 70 M {f(cx - 34)} 60 H {f(cx + 34)} M {f(cx - 24)} 80 H {f(cx + 24)}", "#6a2028", o * 1.5, frente)]
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi)
            halo = G(_circ(x, -10, 34, ROJO, 0, 0.3 * vis), _circ(x, -10, 22, ROJO, 0, 0.35 * vis))
            halo.extra = '<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;0.45;1"/>'
            extra += [halo, _cam(f"M {f(x - 22 * k)} {f(-18 if lado < 0 else -4)} L {f(x + 22 * k)} {f(-4 if lado < 0 else -18)} "
                                 f"Q {f(x)} 8 {f(x - 22 * k)} {f(-18 if lado < 0 else -4)} Z", "#ff4a3a", o, 0.6, vis)]
    if "tocado" in ac:
        for i, (dx, col) in enumerate(((-70, "#c8563a"), (-36, "#e8b23a"), (0, "#eef2f8"), (36, "#e8b23a"), (70, "#c8563a"))):
            x = dx + cx * 0.5
            alto = 208 - abs(dx) * 0.6
            extra.append(_cam(f"M {f(x - 16)} -100 Q {f(x + dx * 0.5 - 20)} {f(-alto + 30)} {f(x + dx * 0.5)} {f(-alto)} "
                              f"Q {f(x + dx * 0.5 + 18)} {f(-alto + 30)} {f(x + 16)} -100 Z", col, o))
        extra.append(_lin(f"M -98 -66 Q {f(cx)} -126 98 -66", "#6a4a2a", o * 3.4))
        extra.append(_circ(cx, -96, 13, AZUL, o))
    return G(*extra)


def _flecos(esq, h, lat0, lat1, n, largo, color, o):
    """Borde de pelo en mechones siguiendo el torso."""
    pts, vis = [], 1
    for i in range(n * 2 + 1):
        lat = lat0 + (lat1 - lat0) * i / (n * 2)
        q, v = rig._punto_torso(esq, h - (largo if i % 2 else 0), lat, 1.14)
        pts.append(q)
    arriba = [rig._punto_torso(esq, h + 44, lat0 + (lat1 - lat0) * i / 4, 1.0)[0] for i in range(5)]
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in arriba) + " L " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts[::-1]) + " Z"
    return _cam(d, color, o * 0.8, 1, vis)


def _faldon(esq, color, o, baja=0.62, ribete=None):
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    ra, rb = esq.xy(esq.piernas3["a"][1]), esq.xy(esq.piernas3["b"][1])
    izq, der = sorted([(a, ra), (b, rb)], key=lambda t: t[0][0])
    y0 = min(a[1], b[1]) - 14
    fin = [(c[0] + (k[0] - c[0]) * baja, c[1] + (k[1] - c[1]) * baja) for c, k in (izq, der)]
    x0, x1 = izq[0][0] - 30, der[0][0] + 30
    bx0, bx1 = min(fin[0][0] - 34, x0), max(fin[1][0] + 34, x1)
    y1 = max(fin[0][1], fin[1][1])
    mx = (x0 + x1) / 2
    d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} L {f(bx1)} {f(y1 - 8)} L {f((bx1 + mx) / 2)} {f(y1 + 16)} "
         f"L {f(mx)} {f(y1 - 14)} L {f((bx0 + mx) / 2)} {f(y1 + 16)} L {f(bx0)} {f(y1 - 8)} Z")
    hijos = [_cam(d, color, o, 1.1), _lin(f"M {f(mx)} {f(y0 + 10)} L {f(mx)} {f(y1 - 18)}", oscuro(color, 0.3), o)]
    if ribete:
        hijos.append(_lin(f"M {f(bx0 + 8)} {f(y1 - 24)} Q {f(mx)} {f(y1 - 2)} {f(bx1 - 8)} {f(y1 - 24)}", ribete, o * 1.6))
    return G(*hijos)


def _torso(esq, uid, o, luz):
    p = esq.p
    t = p.superior
    base = _torso_base(esq, uid, o, luz)
    cinto = lambda col: [rig._trazo(esq, [(10, -1.55), (4, 0), (10, 1.55)], TINTA, 32),
                         rig._trazo(esq, [(10, -1.55), (4, 0), (10, 1.55)], col, 22)]
    if t == "aloy":
        peto = rig._forma(esq, [(188, -0.5), (176, 0), (188, 0.5), (120, 0.8), (70, 0.55), (60, 0), (70, -0.55), (120, -0.8)],
                          p.interior, o)
        correa = [rig._trazo(esq, [(186, -1.0), (110, -0.15), (24, 0.85)], TINTA, 24),
                  rig._trazo(esq, [(186, -1.0), (110, -0.15), (24, 0.85)], "#5a3218", 15)]
        cordones = rig._trazo(esq, [(156, -0.2), (140, 0.2), (122, -0.2), (104, 0.2), (86, -0.2)], "#e8d4a8", 6)
        piel = _flecos(esq, 150, -1.6, -0.3, 4, 26, PIEL_ANIMAL, o)
        cuentas = []
        for i, lat in enumerate((-0.45, -0.22, 0, 0.22, 0.45)):
            q, v = rig._punto_torso(esq, 176 - 20 * math.cos(lat * 3), lat, 1.12)
            cuentas.append(_circ(q[0], q[1], 8, "#3fb6c8" if i % 2 == 0 else "#e8b23a", o * 0.6, v))
        return G(_faldon(esq, "#6a3e24", o, 0.55, "#3f9aa4"), base, peto, cordones, *correa, piel, *cuentas,
                 *cinto("#3a2416"))
    if t == "pieles":
        manto = _flecos(esq, 128, -1.7, 1.7, 9, 30, p.interior, o)
        pecho = rig._forma(esq, [(150, -0.2), (150, 0.2), (30, 0.25), (30, -0.25)], oscuro(p.color, 0.25), o)
        cruz = [rig._trazo(esq, [(150, -1.1), (90, 0), (24, 0.9)], TINTA, 22),
                rig._trazo(esq, [(150, -1.1), (90, 0), (24, 0.9)], "#3a2414", 13)]
        return G(_faldon(esq, oscuro(p.color, 0.12), o, 0.8, p.interior), base, pecho, *cruz, manto, *cinto("#2e1c10"))
    if t == "bata":
        camisa = rig._forma(esq, [(196, -0.6), (186, 0), (196, 0.6), (40, 0.28), (10, 0), (40, -0.28)], p.interior, o)
        solapas = [rig._forma(esq, [(198, s * 0.65), (170, s * 0.78), (120, s * 0.55), (44, s * 0.26), (128, s * 0.3)],
                              "#dbe3f0", o) for s in (-1, 1)]
        luces = [rig._trazo(esq, [(160, s * 0.95), (90, s * 0.7), (6, s * 0.66)], AZUL, 7) for s in (-1, 1)]
        q, v = rig._punto_torso(esq, 112, 0.6, 1.1)
        placa = N("rect", x=q[0] - 22, y=q[1] - 14, width=44, height=28, rx=6, fill="#2f4a7a", stroke=TINTA,
                  stroke_width=o * 0.7, opacity=v)
        return G(_faldon(esq, p.color, o, 1.25, "#b4c2da"), base, camisa, *solapas, *luces, placa)
    if t == "armadura_roja":
        peto = rig._forma(esq, [(188, -0.6), (178, 0), (188, 0.6), (150, 1.15), (80, 0.8), (26, 0), (80, -0.8), (150, -1.15)],
                          claro(p.color, 0.08), o * 1.3)
        lineas = [rig._trazo(esq, [(150, -0.9), (104, 0), (150, 0.9)], "#4a0e16", 10),
                  rig._trazo(esq, [(104, 0), (40, 0)], "#4a0e16", 8),
                  rig._trazo(esq, [(66, -0.6), (52, 0), (66, 0.6)], "#e8c8a0", 7)]
        return G(_faldon(esq, p.interior, o, 0.9, "#a32630"), base, peto, *lineas, *cinto("#1a0c10"))
    return base


def lanza_local(o):
    """Lanza con la mano en el origen, punta hacia -y."""
    return (p_("M 0 190 L 0 -250", borde=20) + p_("M 0 190 L 0 -250", borde=10, color="#8a5a30")
            + p_("M -22 -250 L 0 -340 L 22 -250 L 0 -232 Z", "#dfe6f4", o)
            + p_("M -16 -226 h 32 M -16 -206 h 32", borde=10, color="#3fb6c8")
            + p_("M -8 -226 q -34 20 -40 60 q 24 -10 36 -40 Z", "#d4561f", 4))


def arco_local(o, s=1.0):
    """Arco compuesto centrado en el puño; la cuerda mira a -x."""
    d = "M -34 -178 Q 8 -176 26 -116 Q 44 -50 6 0 Q 44 50 26 116 Q 8 176 -34 178"
    return (p_(d, borde=24) + p_(d, borde=13, color="#a8682f") + p_("M -34 -178 L -34 178", borde=4, color="#f4ecd4")
            + p_("M 20 -112 q 16 12 6 34 M 20 112 q 16 -12 6 -34", borde=8, color="#3fb6c8")
            + r(-4, -26, 22, 52, "#4a2a16", 5, 8))


def _svg_nodo(svg):
    return N("g", None, extra=svg)


def _brazo(esq, n, o, luz):
    p = esq.p
    base = _brazo_base(esq, n, o, luz)
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    mx, my = m[0], m[1]
    hijos = [base]
    if p.superior in ("aloy", "pieles", "armadura_roja"):
        col = {"aloy": "#3a2416", "pieles": "#3a2414", "armadura_roja": "#e8c8a0"}[p.superior]
        a = (c[0] + (mx - c[0]) * 0.42, c[1] + (my - c[1]) * 0.42)
        b = (c[0] + (mx - c[0]) * 0.8, c[1] + (my - c[1]) * 0.8)
        hijos.append(_lin(f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", col, 30 * m[2]))
        cinta = "#3fb6c8" if p.superior == "aloy" else "#c8a878"
        medio = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        hijos.append(_circ(medio[0], medio[1], 9 * m[2], cinta, o * 0.6))
    if n == "b" and esq.pose.objeto in ("lanza", "lanza_alta"):
        giro = 0 if esq.pose.objeto == "lanza" else 34
        hijos.insert(0, T("translate", f"{f(mx)} {f(my)}", T("rotate", f(giro), _svg_nodo(lanza_local(o)))))
    if n == "a" and esq.pose.objeto == "arco":
        hijos.insert(0, T("translate", f"{f(mx)} {f(my)}", _svg_nodo(arco_local(o))))
    return G(*hijos)


def figura_rig(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    cuerpo = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    if "arco" not in esq.p.accesorios or esq.pose.objeto == "arco":
        return cuerpo
    q = esq.xy(esq._torso((0, 130, -40)))
    espalda = math.cos(math.radians(esq.vista.giro)) < -0.3
    carcaj = (p_("M -26 -80 L 26 -80 L 18 110 L -18 110 Z", "#5a3218", o)
              + "".join(p_(f"M {x} -80 L {x * 1.8} -168", borde=7, color="#c9a070")
                        + p_(f"M {x * 1.8} -178 l -13 28 l 13 -8 l 13 8 Z", "#d4561f", 4) for x in (-14, 2, 18)))
    lado = 62 if not espalda else 0
    peso = [T("translate", f"{f(q[0] + lado)} {f(q[1] - 14)}", T("rotate", "30", _svg_nodo(carcaj))),
            T("translate", f"{f(q[0] - lado)} {f(q[1])}", T("rotate", "-32", _svg_nodo(arco_local(o))))]
    return G(cuerpo, *peso) if espalda else G(*peso, cuerpo)


_fotogramas_base = Actor.fotogramas_clave
# tres muestras por gesto en vez de cinco: se ve igual y el SVG pesa bastante menos
Actor.fotogramas_clave = lambda self, pasos=3: _fotogramas_base(self, pasos)
cara.cabeza = cabeza
cara._accesorios = _accesorios
cara.pelo_delante = pelo_delante
cara.pelo_detras = pelo_detras
rig._torso = _torso
rig._brazo = _brazo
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


def brota(svg, x, y, t, dur):
    """Entra creciendo y apareciendo alrededor de (x, y)."""
    return aparece(zoom(svg, x, y, [0, t, t + 0.3, t + 0.45], [0.2, 0.2, 1.15, 1], dur), t, 0.2)


def destello(t, color="#fff6d0", op=0.8, dur=0.45):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True, picado=0):
    """Un personaje sin gesto (figurantes, hologramas y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro, picado=picado))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def busto(p, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1):
    """Cabeza con su pelo (sin cuerpo), con el centro de la cara en (x, y)."""
    o = max(3.6, min(9.5, 3.0 + s * 1.2)) / s
    psi = math.radians(giro)
    g = G(cara.pelo_detras(p, psi), cara.cabeza(p, psi, expr, mirada, uid, o, luz, None, 0.0, psi))
    return en(x, y, escribir([g]), s)


def tintado(svg, color, mezcla_=1.0, op=1.0):
    """Recolorea un dibujo entero (holograma, silueta a contraluz)."""
    uid = nid("tin")
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    k = 1 - mezcla_
    m = " ".join(f"{k if j == 0 else 0} {k if j == 1 else 0} {k if j == 2 else 0} 0 {v * mezcla_:.3f}"
                 for j, v in enumerate(rgb)) + " 0 0 0 1 0"
    return (f'<filter id="{uid}" filterUnits="userSpaceOnUse" x="-700" y="-1100" width="2600" height="3000" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid})">{svg}</g></g>')


def actor_suelto(uid, i, actor, enc, dur):
    return Plano(uid, dur)._actor(i, actor, enc)


def sombra(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#0e0a1a" opacity="{op}"/>'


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


def chispas(semilla, cx, cy, rx, ry, n=16, color="#fff6c0", s=1.0):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry)
        k = rnd.uniform(10, 24) * s
        d = f"M 0 {f(-k)} Q 2 -2 {f(k)} 0 Q 2 2 0 {f(k)} Q -2 2 {f(-k)} 0 Q -2 -2 0 {f(-k)} Z"
        per = rnd.uniform(0.8, 1.6)
        out += en(x, y, f'<g>{ciclo("scale", [0.2, 1, 0.2], per, rnd.uniform(0, per))}<path d="{d}" fill="{color}"/></g>')
    return out


def lineas_holo(x, y, w, h, color=LILA, op=0.35, paso=16):
    """Barrido de líneas horizontales que sube sin parar."""
    d = "".join(f"M {f(x)} {f(y + i)} h {f(w)} " for i in range(0, int(h), paso))
    return (f'<g opacity="{op}"><path d="{d}" stroke="{color}" stroke-width="3" fill="none"/>'
            f'<animateTransform attributeName="transform" type="translate" dur="0.6s" repeatCount="indefinite" '
            f'values="0 0;0 {-paso}"/></g>')


def panel(x, y, w, h, contenido="", color=MORADO, op=0.34, fase=0.0):
    """Ventana de holograma con esquinas, que flota."""
    marco = (r(x, y, w, h, color, 0, 16, op=op)
             + f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="16" fill="none" stroke="{LILA}" stroke-width="5"/>')
    e = 30
    for ex, ey, sx, sy in ((x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)):
        marco += p_(f"M {f(ex - 12 * sx)} {f(ey + e * sy)} V {f(ey - 12 * sy)} H {f(ex + e * sx)}", borde=7, color="#ffffff")
    return f'<g>{ciclo("translate", ["0 0", "0 -14", "0 0"], 2.4, fase)}{marco}{contenido}</g>'


def barras(x, y, w, n, semilla, color="#f2e6ff"):
    rnd = random.Random(semilla)
    return "".join(p_(f"M {f(x)} {f(y + i * 28)} h {f(w * rnd.uniform(0.4, 1))}", borde=10, color=color, op=0.85)
                   for i in range(n))


def texto(x, y, s, t, color="#ffffff", borde=8):
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="Arial Black, Arial" font-size="{s}" '
            f'fill="{color}" stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke">{t}</text>')


# ================================================================ máquinas

def _ojo_maq(x, y, rad, color):
    return (luz(x, y, rad * 4.6, rad * 4.6, color, 0.85)
            + f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{color}" stroke="{TINTA}" stroke-width="5">'
              f'<animate attributeName="r" dur="1.3s" repeatCount="indefinite" values="{f(rad)};{f(rad * 0.82)};{f(rad)}"/></circle>'
            + f'<circle cx="{f(x - rad * 0.3)}" cy="{f(y - rad * 0.3)}" r="{f(rad * 0.3)}" fill="#ffffff"/>')


def _pata(x, y, largo, fase, amp, grueso=1.0, metal=METAL, periodo=1.6):
    """Pata articulada que cuelga de (x, y) y llega a `largo` hacia abajo."""
    g = grueso
    rod = (-18 * g, largo * 0.5)
    muslo = p_(f"M {f(-26 * g)} {f(-10)} L {f(26 * g)} {f(-14)} L {f(rod[0] + 16 * g)} {f(rod[1])} "
               f"L {f(rod[0] - 14 * g)} {f(rod[1] - 6)} Z", metal, 6)
    cana = (p_(f"M {f(rod[0])} {f(rod[1])} L {f(4 * g)} {f(largo - 26)}", borde=24 * g)
            + p_(f"M {f(rod[0])} {f(rod[1])} L {f(4 * g)} {f(largo - 26)}", borde=12 * g, color=CHASIS)
            + p_(f"M {f(rod[0] + 16 * g)} {f(rod[1] + 6)} L {f(18 * g)} {f(largo - 36)}", borde=6 * g, color="#a85a3a"))
    pezuna = p_(f"M {f(-12 * g)} {f(largo - 34)} L {f(22 * g)} {f(largo - 30)} L {f(34 * g)} {f(largo)} L {f(-20 * g)} {f(largo)} Z", metal, 6)
    art = (f'<circle cx="0" cy="0" r="{f(20 * g)}" fill="{CHASIS}" stroke="{TINTA}" stroke-width="5"/>'
           f'<circle cx="{f(rod[0])}" cy="{f(rod[1])}" r="{f(16 * g)}" fill="{CHASIS}" stroke="{TINTA}" stroke-width="5"/>')
    anim_ = ciclo("rotate", ["0", f"{amp}", "0", f"{-amp}", "0"], periodo, fase) if amp else ""
    return en(x, y, f"<g>{anim_}{cana}{muslo}{pezuna}{art}</g>")


def ciervo(ojo=AZUL, pace=False, amp=8, fase=0.0):
    """Herbívoro con cuernos, mirando a la derecha; pies en y=0, alto ≈ 390."""
    atras = _pata(-92, -196, 196, fase + 0.8, amp, 0.9, METAL2) + _pata(92, -196, 196, fase, amp, 0.9, METAL2)
    delante = _pata(-128, -188, 188, fase, amp) + _pata(60, -188, 188, fase + 0.8, amp)
    cuerpo = (p_("M -160 -236 C -150 -290 -60 -286 0 -266 C 60 -296 130 -280 142 -230 C 130 -170 70 -150 10 -166 "
                 "C -50 -140 -140 -160 -160 -236 Z", CHASIS, 7)
              + p_("M -168 -238 C -150 -298 -84 -300 -40 -270 L -64 -204 C -100 -188 -146 -200 -168 -238 Z", METAL, 6)
              + p_("M -18 -262 C 6 -296 50 -298 74 -278 L 58 -222 L -4 -212 Z", METAL, 6)
              + p_("M 80 -280 C 122 -288 152 -252 146 -214 L 100 -176 L 66 -218 Z", METAL, 6)
              + p_("M -56 -206 C -20 -170 40 -176 70 -198", borde=10, color="#a85a3a")
              + p_("M -52 -184 C -20 -150 30 -152 62 -170", borde=8, color=TINTA))
    for i in range(3):
        x = -140 + i * 34
        cuerpo += (r(x, -320 + i * 4, 24, 52, "#2a5a7a", 5, 10) + r(x + 5, -310 + i * 4, 14, 32, ojo, 0, 6)
                   + luz(x + 12, -296, 34, 40, ojo, 0.55))
    cuello = (p_("M 80 -262 L 160 -372 L 206 -346 L 148 -206 Z", CHASIS, 7)
              + p_("M 92 -266 L 154 -358 L 176 -346 L 122 -248 Z", METAL, 5)
              + p_("M 140 -218 Q 196 -270 194 -340", borde=9, color="#a85a3a"))
    cuernos = ("M 182 -386 C 150 -430 160 -470 134 -500 M 166 -438 L 128 -446 M 204 -388 C 220 -440 262 -446 268 -494 "
               "M 232 -438 L 276 -440")
    testa = (p_(cuernos, borde=20) + p_(cuernos, borde=9, color=METAL2)
             + "".join(f'<circle cx="{a}" cy="{b}" r="9" fill="{ojo}"/>' for a, b in ((134, -500), (268, -494)))
             + p_("M 154 -386 L 222 -398 L 292 -338 L 280 -312 L 204 -322 L 160 -340 Z", METAL, 7)
             + p_("M 204 -322 L 280 -312 L 250 -290 L 194 -302 Z", CHASIS, 6)
             + _ojo_maq(226, -358, 15, ojo))
    giro = ["0 110 -240", "46 110 -240", "46 110 -240", "0 110 -240"] if pace else ["0 110 -240", "6 110 -240", "0 110 -240"]
    cabeza_ = f'<g>{ciclo("rotate", giro, 4.4 if pace else 2.2, fase)}{cuello}{testa}</g>'
    cola = p_("M -160 -240 Q -206 -250 -214 -200 M -160 -224 Q -190 -224 -192 -184", borde=12, color=CHASIS)
    return atras + cola + cuerpo + cabeza_ + delante


def cuellilargo(ojo=AZUL, amp=4, fase=0.0):
    """Jirafa gigante con un plato-antena por cabeza; pies en y=0, alto ≈ 1000."""
    atras = _pata(-110, -350, 350, fase + 1.2, amp, 1.6, METAL2, 3.2) + _pata(130, -350, 350, fase, amp, 1.6, METAL2, 3.2)
    delante = _pata(-160, -340, 340, fase, amp, 1.8, METAL, 3.2) + _pata(80, -340, 340, fase + 1.2, amp, 1.8, METAL, 3.2)
    cuerpo = (p_("M -220 -400 C -200 -500 60 -510 180 -430 L 150 -320 C 60 -280 -120 -280 -200 -330 Z", CHASIS, 8)
              + p_("M -228 -404 C -200 -496 -70 -500 -40 -470 L -60 -380 L -200 -352 Z", METAL, 7)
              + p_("M -26 -484 C 40 -504 140 -480 184 -430 L 130 -368 L -36 -388 Z", METAL, 7)
              + "".join(f'<circle cx="{x}" cy="-336" r="13" fill="{ojo}" stroke="{TINTA}" stroke-width="4"/>' for x in (-120, -70, -20, 30)))
    cuello = p_("M 70 -440 L 150 -860 L 196 -856 L 186 -420 Z", CHASIS, 8)
    for i in range(8):
        y = -470 - i * 50
        x = 92 + i * 9
        ancho = 96 - i * 6
        cuello += p_(f"M {x} {y} L {x + ancho} {y - 6} L {x + ancho - 4} {y - 32} L {x + 8} {y - 26} Z", METAL if i % 2 else METAL2, 6)
    plato = (p_("M 156 -940 L 156 -1012", borde=16) + p_("M 156 -940 L 156 -1012", borde=7, color=METAL2)
             + luz(156, -1020, 70, 70, ojo, 0.9) + f'<circle cx="156" cy="-1020" r="14" fill="{ojo}" stroke="{TINTA}" stroke-width="5"/>'
             + f'<ellipse cx="180" cy="-890" rx="182" ry="58" fill="{CHASIS}" stroke="{TINTA}" stroke-width="9"/>'
             + f'<ellipse cx="180" cy="-908" rx="182" ry="54" fill="{METAL}" stroke="{TINTA}" stroke-width="8"/>'
             + f'<ellipse cx="180" cy="-920" rx="110" ry="30" fill="{METAL2}" stroke="{TINTA}" stroke-width="6"/>'
             + p_("M 4 -896 Q 180 -822 356 -896", borde=13, color=ojo, extra='<animate attributeName="opacity" dur="1.8s" repeatCount="indefinite" values="1;0.45;1"/>')
             + _ojo_maq(316, -884, 13, ojo))
    cabeza_ = f'<g>{ciclo("rotate", ["0 120 -440", "2.6 120 -440", "0 120 -440"], 4.0, fase)}{cuello}{plato}</g>'
    return atras + cuerpo + cabeza_ + delante


def atronador(ojo=ROJO, amp=6, fase=0.0, ruge=True):
    """Gran dinosaurio de metal mirando a la derecha; pies en y=0, alto ≈ 600."""
    def pierna(x, metal, f_):
        muslo = p_("M -76 -30 C -40 -80 60 -60 62 10 L 20 120 L -46 100 Z", metal, 8)
        resto = (p_("M -10 100 L -70 200 L -24 280", borde=54) + p_("M -10 100 L -70 200 L -24 280", borde=36, color=CHASIS)
                 + p_("M -52 270 L 22 262 L 92 300 L 46 298 L 66 316 L 0 306 L -56 312 Z", metal, 7)
                 + f'<circle cx="-4" cy="0" r="34" fill="{CHASIS}" stroke="{TINTA}" stroke-width="7"/>')
        return en(x, -312, f"<g>{ciclo('rotate', ['0', f'{amp}', '0', f'{-amp}', '0'], 2.2, f_)}{resto}{muslo}</g>")
    cola = (p_("M -140 -390 C -250 -400 -340 -330 -460 -360 C -360 -290 -250 -300 -130 -290 Z", CHASIS, 8)
            + "".join(p_(f"M {-170 - i * 56} {-392 + i * 12} l -48 6 l 6 {46 - i * 8} l 46 -8 Z", METAL, 6) for i in range(5)))
    cola = f'<g>{ciclo("rotate", ["0 -140 -340", "4 -140 -340", "0 -140 -340"], 2.6, fase)}{cola}</g>'
    cuerpo = (p_("M -170 -370 C -140 -470 40 -500 150 -440 L 170 -330 C 90 -250 -90 -240 -170 -300 Z", CHASIS, 8)
              + p_("M -178 -374 C -150 -466 -60 -480 -10 -460 L -36 -370 L -150 -320 Z", METAL, 7)
              + p_("M 6 -468 C 70 -486 130 -470 158 -438 L 124 -382 L -8 -386 Z", METAL, 7)
              + p_("M -110 -290 C -30 -250 70 -270 150 -334", borde=12, color="#a85a3a")
              + "".join(p_(f"M {x} -300 q 8 34 -6 60", borde=9, color=TINTA) for x in (-40, 0, 40))
              + r(-30, -362, 90, 30, "#2a5a7a", 5, 12) + r(-20, -354, 70, 14, ojo, 0, 6) + luz(15, -346, 110, 54, ojo, 0.6))
    # cañones de disco sobre el lomo
    for x, y in ((-110, -486), (20, -512)):
        cuerpo += (p_(f"M {x} {y + 40} V {y}", borde=20, color=CHASIS)
                   + p_(f"M {x - 52} {y - 26} L {x + 52} {y - 34} L {x + 60} {y + 6} L {x - 46} {y + 16} Z", METAL2, 7)
                   + p_(f"M {x + 52} {y - 24} h 74 M {x + 56} {y - 4} h 74", borde=16) + p_(f"M {x + 52} {y - 24} h 74 M {x + 56} {y - 4} h 74", borde=7, color=METAL))
    cuello = p_("M 100 -450 L 210 -520 L 260 -440 L 164 -330 Z", CHASIS, 8) + p_("M 120 -452 L 208 -508 L 228 -478 L 144 -412 Z", METAL, 6)
    dientes_a = "M 250 -452 " + " ".join(f"l 13 28 l 13 -28" for _ in range(6))
    mandibula = (p_("M 190 -446 L 250 -454 L 410 -450 L 396 -406 L 240 -396 Z", METAL2, 7)
                 + p_("M 252 -448 " + " ".join("l 12 -26 l 12 26" for _ in range(6)), "#eef2fb", 4))
    abre = ciclo("rotate", ["0 200 -440", "17 200 -440", "17 200 -440", "0 200 -440"], 2.0, fase) if ruge else ""
    craneo = (p_("M 176 -520 L 262 -572 L 372 -548 L 438 -488 L 420 -452 L 250 -452 L 190 -446 Z", METAL, 8)
              + p_(dientes_a, "#eef2fb", 4)
              + p_("M 214 -556 L 190 -612 L 260 -574 Z", METAL2, 6) + p_("M 262 -520 L 346 -512 L 410 -482", borde=8, color=CHASIS)
              + _ojo_maq(300, -530, 18, ojo))
    cabeza_ = (f'<g>{ciclo("rotate", ["0 150 -420", "-4 150 -420", "0 150 -420"], 2.0, fase)}{cuello}'
               f'<g>{abre}{mandibula}</g>{craneo}</g>')
    brazo_ = (p_("M 130 -330 L 176 -278 L 214 -300", borde=28) + p_("M 130 -330 L 176 -278 L 214 -300", borde=14, color=METAL2)
              + p_("M 214 -300 l 26 2 M 214 -300 l 20 22", borde=9, color=METAL))
    return pierna(40, METAL2, fase + 1.1) + cola + cuerpo + cabeza_ + brazo_ + pierna(-60, METAL, fase)


def devorador(fase=0.0, ojo=ROJO):
    """Máquina militar negra, escarabajo de seis patas; pies en y=0, alto ≈ 260."""
    patas = ""
    for i, (x, dx) in enumerate(((-90, -120), (-20, -54), (70, 44), (100, 130))):
        d = f"M {x} -130 L {x + dx * 0.8} -200 L {x + dx * 1.3} 0"
        patas += f'<g>{ciclo("rotate", [f"0 {x} -130", f"7 {x} -130", f"0 {x} -130", f"-5 {x} -130", f"0 {x} -130"], 0.9, fase + i * 0.23)}{p_(d, borde=30)}{p_(d, borde=16, color="#2c2736")}</g>'
    cuerpo = (p_("M -130 -120 C -124 -230 90 -250 140 -160 L 190 -130 L 130 -94 C 60 -60 -90 -66 -130 -120 Z", NEGRO, 8)
              + p_("M -100 -170 L -70 -250 L -44 -196 L -8 -268 L 20 -206 L 66 -250 L 76 -188 Z", "#24202e", 6)
              + p_("M -90 -124 C -30 -96 60 -100 118 -128", borde=7, color="#c81f2a")
              + p_("M 180 -130 l 46 24 l -40 6 M 150 -102 l 30 40 l -36 -12", borde=10, color="#3a3446"))
    return patas + cuerpo + _ojo_maq(132, -140, 17, ojo)


def coloso(ojo=ROJO, fase=0.0):
    """El titán negro de tentáculos; pies en y=0, alto ≈ 800."""
    out = ""
    for i, (x1, y1, x2, y2) in enumerate(((-300, -520, -420, 0), (-200, -260, -250, 0), (300, -520, 430, 0),
                                          (190, -260, 260, 0), (-330, -760, -500, -500), (330, -760, 510, -520))):
        d = f"M {x1 * 0.25} -470 Q {x1} {y1} {x2} {y2}"
        out += (f'<g>{ciclo("rotate", ["0 0 -470", "3 0 -470", "0 0 -470", "-3 0 -470", "0 0 -470"], 3.0, fase + i * 0.4)}'
                f'{p_(d, borde=66)}{p_(d, borde=46, color=NEGRO)}{p_(d, borde=8, color="#4a3a52")}</g>')
    out += (p_("M -220 -430 C -220 -720 220 -720 220 -430 L 120 -330 L -120 -330 Z", NEGRO, 10)
            + p_("M -190 -560 L -250 -690 L -110 -640 L -60 -760 L 0 -660 L 70 -770 L 110 -642 L 250 -696 L 190 -560 Z", "#221d2c", 8)
            + p_("M -170 -460 Q 0 -390 170 -460", borde=12, color="#c81f2a"))
    for x, y, rr in ((-86, -520, 22), (0, -494, 34), (86, -520, 22)):
        out += _ojo_maq(x, y, rr, ojo)
    return out


# ================================================================ escenarios

def nube(x, y, s, color, op, dur, dx=50):
    d = "M -130 20 C -130 -20 -80 -26 -58 -12 C -50 -58 30 -62 46 -18 C 74 -40 130 -20 130 20 Z"
    return en(x, y, anim("translate", [0, dur], ["0 0", f"{dx} 0"], dur, f'<path d="{d}" fill="{color}" opacity="{op}"/>', SUAVE), s)


def cielo(uid, c1, c2, c3, hz):
    return grad(f"{uid}cielo", [(0, c1), (0.55, c2), (1, c3)]) + r(X0, -200, ANCHO, hz + 260, f"url(#{uid}cielo)")


def montanas(hz, semilla, alto, color, nieve, paso=250):
    rnd = random.Random(semilla)
    out, x = "", X0 - 80
    while x < W + 180:
        h = alto * rnd.uniform(0.7, 1.15)
        w = paso * rnd.uniform(0.85, 1.25)
        cx, cy = x + w / 2, hz - h
        out += p_(f"M {f(x - 60)} {hz} L {f(cx)} {f(cy)} L {f(x + w + 60)} {hz} Z", color, 6)
        k = 0.34
        xa, xb = cx - (w / 2 + 60) * k, cx + (w / 2 + 60) * k
        ya = cy + h * k
        out += p_(f"M {f(cx)} {f(cy)} L {f(xb)} {f(ya)} L {f(cx + (xb - cx) * 0.4)} {f(ya - 20)} L {f(cx)} {f(ya + 14)} "
                  f"L {f(cx - (cx - xa) * 0.45)} {f(ya - 22)} L {f(xa)} {f(ya)} Z", nieve, 5)
        x += w * 0.72
    return out


def torre_vieja(x, y, w, h, giro, semilla, color="#5f7884"):
    """Rascacielos roto y comido por la vegetación."""
    rnd = random.Random(semilla)
    out = p_(f"M {-w / 2} 10 V {-h} L {-w / 4} {-h - 30} L {-w / 10} {-h + 14} L {w / 8} {-h - 54} L {w / 4} {-h + 4} L {w / 2} {-h + 26} V 10 Z", color, 7)
    for fy in range(-h + 46, -20, 48):
        for k in range(int(w // 32)):
            if rnd.random() < 0.75:
                out += r(-w / 2 + 10 + k * 32, fy, 16, 24, "#2f404e" if rnd.random() < 0.8 else "#c8dce0")
    for _ in range(6):
        a, b = rnd.uniform(-w / 2, w / 2), rnd.uniform(-h, -40)
        rr = rnd.uniform(18, 36)
        col = rnd.choice(("#4f8f45", "#3c7a3e", "#6aa84a"))
        out += (p_(f"M {f(a)} {f(b)} q {rnd.randint(-20, 20)} 60 {rnd.randint(-10, 10)} {rnd.randint(70, 140)}", borde=7, color="#3c6e36")
                + f'<circle cx="{f(a)}" cy="{f(b)}" r="{f(rr)}" fill="{col}" stroke="{TINTA}" stroke-width="5"/>'
                + f'<circle cx="{f(a + rr * 0.8)}" cy="{f(b + 8)}" r="{f(rr * 0.7)}" fill="{col}" stroke="{TINTA}" stroke-width="5"/>')
    return en(x, y, out, 1, giro)


def pino(x, y, s, color="#2f6a48"):
    d = "M 0 -170 L 48 -96 L 24 -100 L 66 -40 L 36 -46 L 80 16 L -80 16 L -36 -46 L -66 -40 L -24 -100 L -48 -96 Z"
    return en(x, y, p_("M 0 14 V 40", borde=16, color="#5a3a24") + p_(d, color, 6), s)


def matas(semilla, y0, y1, n=22, color="#4c8c3c", flores=("#ff8a3d", "#ffd35a", "#ffffff")):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, y = rnd.uniform(-60, W + 60), rnd.uniform(y0, y1)
        k = 0.6 + (y - y0) / max(1, y1 - y0) * 0.8
        d = "M -40 0 Q -34 -40 -52 -70 Q -20 -50 -16 -14 Q -10 -70 2 -96 Q 12 -60 14 -16 Q 26 -56 54 -74 Q 34 -36 40 0 Z"
        flor = f'<circle cx="2" cy="-96" r="11" fill="{rnd.choice(flores)}" stroke="{TINTA}" stroke-width="4"/>' if rnd.random() < 0.4 else ""
        out += en(x, y, f'<g>{ciclo("rotate", ["0", "4", "0", "-3", "0"], rnd.uniform(2.4, 3.6), rnd.uniform(0, 2))}{p_(d, mezcla(color, "#1f4a30", rnd.random() * 0.5), 5)}{flor}</g>', k)
    return out


def valle(uid, hz=880, dur=4.0, tarde=False, ruinas_=True, sol=(760, 330), rio=True):
    c1, c2, c3 = ("#2f4f8a", "#e8906a", "#ffd79a") if tarde else ("#3f9ae0", "#96d4ee", "#e8f4dc")
    fondo = cielo(uid, c1, c2, c3, hz) + luz(sol[0], sol[1], 380, 380, "#fff3c0", 0.85)
    fondo += f'<circle cx="{sol[0]}" cy="{sol[1]}" r="62" fill="#fff6d0"/>'
    fondo += nube(180, 300, 1.1, "#ffffff", 0.85, dur) + nube(640, 220, 0.8, "#ffffff", 0.75, dur, -40)
    fondo += montanas(hz - 30, 3, 400, "#6f86ac" if not tarde else "#8a6a8c", "#f4f8ff", 300)
    fondo += montanas(hz + 10, 9, 220, "#55788a" if not tarde else "#6a526e", "#dfeaf4", 230)
    medio = ""
    if ruinas_:
        medio += torre_vieja(120, hz + 30, 120, 330, -7, 2) + torre_vieja(236, hz + 40, 84, 210, 4, 5)
        medio += torre_vieja(930, hz + 20, 130, 390, 9, 7)
    medio += p_(f"M {X0} {hz - 6} C 180 {hz - 80} 380 {hz + 50} 600 {hz + 4} C 800 {hz - 40} 960 {hz - 30} {X0 + ANCHO} {hz + 6} V {H + 200} H {X0} Z", "#74b04c", 7)
    medio += p_(f"M {X0} {hz + 190} C 260 {hz + 110} 520 {hz + 250} 780 {hz + 180} C 940 {hz + 140} 1080 {hz + 170} {X0 + ANCHO} {hz + 200} V {H + 200} H {X0} Z", "#5c9a42", 7)
    if rio:
        medio += p_(f"M 470 {hz + 4} C 620 {hz + 90} 330 {hz + 210} 420 {hz + 320} C 470 {hz + 420} 300 {H} 260 {H + 100} H 520 C 560 {H - 100} 660 {hz + 420} 560 {hz + 310} C 490 {hz + 220} 700 {hz + 100} 500 {hz + 4} Z", "#6ac0d8", 6)
    for x, y, s in ((60, hz + 70, 0.75), (146, hz + 100, 0.55), (880, hz + 80, 0.8), (990, hz + 120, 0.65)):
        medio += pino(x, y, s)
    return esc.Capas(fondo, medio, matas(int(hz), H - 190, H + 40, 18))


def nevado(uid, hz=900, dur=4.0, noche=False):
    c1, c2, c3 = ("#10163a", "#35357a", "#8a6a9a") if noche else ("#4f86c8", "#a8cbe8", "#eef4fa")
    fondo = cielo(uid, c1, c2, c3, hz)
    fondo += montanas(hz, 14, 430, "#5f6f9a" if not noche else "#3a3a66", "#f4f8ff", 320)
    medio = p_(f"M {X0} {hz - 20} C 220 {hz - 70} 420 {hz + 30} 660 {hz - 14} C 850 {hz - 46} 1000 {hz} {X0 + ANCHO} {hz - 20} V {H + 200} H {X0} Z",
               "#e8eef8" if not noche else "#9aa0c8", 7)
    for x, s in ((-10, 1.3), (110, 0.9), (930, 1.2), (1040, 1.5)):
        medio += pino(x, hz + 30, s, "#2c5a50")
    return esc.Capas(fondo, medio, "")


def tienda(x, y, s, color="#b8603a"):
    return en(x, y, p_("M -170 0 L 0 -240 L 170 0 Z", color, 8) + p_("M -62 0 L 0 -130 L 62 0 Z", "#3a1c14", 6)
              + p_("M -30 -196 L 40 -296 M 30 -196 L -40 -296", borde=13, color="#6a4a2a")
              + p_("M -112 -82 L -88 -70 L -102 -48 M 108 -88 L 86 -70 L 104 -52", borde=9, color="#f0d8a0"), s)


def estandarte(x, y, s, color="#c8423a", fase=0.0, emblema="#f4e2b0"):
    tela = (p_("M 8 -420 H 124 L 112 -250 L 66 -288 L 20 -250 Z", color, 7)
            + f'<circle cx="66" cy="-362" r="24" fill="none" stroke="{emblema}" stroke-width="10"/>'
            + p_("M 66 -338 V -306 M 42 -362 H 22 M 90 -362 H 110", borde=8, color=emblema))
    return en(x, y, p_("M 0 20 V -440", borde=22) + p_("M 0 20 V -440", borde=11, color="#8a5a30")
              + f'<g>{ciclo("skewY", ["0", "5", "0", "-4", "0"], 1.8, fase)}{tela}</g>'
              + p_("M -18 -440 L 0 -482 L 18 -440 Z", "#eef2f8", 5), s)


def llama(x, y, s, fase=0.0):
    d1 = "M 0 -140 C 30 -90 70 -60 50 -10 C 34 24 -34 24 -50 -10 C -66 -56 -20 -70 -26 -108 C 0 -90 6 -106 0 -140 Z"
    d2 = "M 0 -80 C 20 -54 34 -30 24 -6 C 12 14 -18 12 -24 -8 C -30 -36 -4 -46 0 -80 Z"
    return en(x, y, luz(0, -50, 220, 200, "#ffb040", 0.75)
              + f'<g>{ciclo("scale", ["1 1", "0.88 1.18", "1.08 0.9", "1 1"], 0.5, fase)}{p_(d1, "#ff7a2a", 6)}{p_(d2, "#ffe060")}</g>', s)


def bunker(uid, hz=960, dur=4.0, tono="#1a1830", luz_="#6a3ab0"):
    fondo = r(X0, -200, ANCHO, H + 400, tono) + luz(512, 620, 640, 640, luz_, 0.55)
    for k in range(-1, 7):
        x = -90 + k * 200
        fondo += r(x, -80, 150, hz + 80, claro(tono, 0.07), 6, 10)
        fondo += r(x + 20, 80, 110, 34, oscuro(tono, 0.3), 4, 8)
        fondo += p_(f"M {x + 75} 170 V {hz - 40}", borde=8, color=claro(tono, 0.16))
        fondo += (f'<circle cx="{x + 75}" cy="{hz - 80}" r="7" fill="{LILA}"><animate attributeName="opacity" dur="1.6s" '
                  f'begin="{f(-k * 0.3)}s" repeatCount="indefinite" values="1;0.2;1"/></circle>')
    fondo += p_("M -140 30 C 200 130 380 20 640 90 C 860 140 1000 60 1180 80", borde=18, color=oscuro(tono, 0.5))
    for x in (-60, 180, 860, 1070):
        fondo += p_(f"M {x} -100 q 40 180 -10 340 q -30 90 20 170", borde=9, color="#3f7a3e")
        fondo += "".join(f'<ellipse cx="{x + (i % 2) * 34 - 6}" cy="{i * 70 - 20}" rx="24" ry="13" fill="#4f9a48" stroke="{TINTA}" stroke-width="4"/>' for i in range(5))
    medio = r(X0, hz, ANCHO, H, oscuro(tono, 0.2), 7)
    for k in range(-6, 8):
        medio += p_(f"M {512 + k * 90} {hz} L {512 + k * 330} {H + 100}", borde=4, color=claro(tono, 0.14))
    for y in (hz + 80, hz + 230, hz + 440):
        medio += p_(f"M {X0} {y} H {X0 + ANCHO}", borde=4, color=claro(tono, 0.14))
    return esc.Capas(fondo, medio, "")


def ciudad_roja(uid, hz=950, dur=4.0, semilla=8):
    """2064: rascacielos modernos bajo un cielo rojo, con humo."""
    rnd = random.Random(semilla)
    fondo = cielo(uid, "#3a0a18", "#b0202a", "#ff8a3a", hz) + luz(512, hz - 340, 640, 420, "#ff6a30", 0.6)
    for i in range(6):
        fondo += nube(rnd.uniform(0, W), rnd.uniform(130, 520), rnd.uniform(1.3, 2.4), "#3c0e1e", 0.85, dur, 70 if i % 2 else -70)
    fondo += esc.edificios(hz - 40, semilla, 200, 520, "#5a1c2a", "#ffb060", 0.14, ancho=(56, 100), parpadean=3)
    medio = esc.edificios(hz + 6, semilla + 1, 90, 330, "#2a0e1c", "#ffd070", 0.2, ancho=(70, 130), borde=5, parpadean=4)
    medio += r(X0, hz - 2, ANCHO, H, "#241018", 7)
    for x in (160, 620, 900):
        medio += atm.humo(nid("h"), x, hz - 90, "#2a1018", 6, 380, 3.0, 1.5) + llama(x + 30, hz + 10, 0.75, x / 500)
    return esc.Capas(fondo, medio, "")


def ceniza(semilla):
    return atm.polvo(semilla, 46, "#ffb070", 150, 1400, 0.85)


def motas(semilla, color="#e8d0ff"):
    return atm.polvo(semilla, 34, color, 200, 1350, 0.85)


# ================================================================ poses

QUIETO = POSES["de_pie"]
CRUZADOS = POSES["brazos_cruzados"]
FIRME = QUIETO.con(brazo_a=((18, 0), (10, 8)), brazo_b=((18, 0), (10, 8)), mano_a="puno", mano_b="puno")


def ex(nombre, **c):
    return replace(cara.EXPRESIONES[nombre], **c)


ASOMBRO = ex("sorpresa", boca_ancho=18, boca_abajo=20, frente=0.4)
SERENA = ex("neutral", comisura_a=-9, comisura_b=-9, parpado_inf=0.2, boca_ancho=32)


# ================================================================ planos

def S001():
    """Primer plano: Aloy, y a su espalda se enciende el holograma de la mujer idéntica."""
    uid, dur = "S001", DUR["S001"]
    fondo = bunker(uid, 1250, dur, "#141230").fondo + rayos(640, 560, MORADO, 0.16, 16, dur, 24)
    gigante = tintado(busto(SOBECK, 660, 600, 2.75, uid + "h", -10, SERENA), "#b27cff", 0.66)
    holo = aparece(zoom(f'<g opacity="0.82">{gigante}</g>' + lineas_holo(300, 220, 760, 760, "#f0e0ff", 0.3),
                        660, 600, [0, 1.1, 1.9, dur], [0.86, 0.86, 1.0, 1.05], dur, SUAVE), 1.1, 0.8)
    base = QUIETO.con(cabeza_baja=4)
    a = Actor(ALOY, base, Vista(giro=14), "determinacion", (0, 0), borde="#c090ff", luz=1, parpadeos=(0.3, 2.9),
              claves=[(0.25, {}), (0.8, {"mirada": (0.2, 0)}), (1.5, {}),
                      (2.3, {"mirada": (0.9, -0.3), "expresion": ASOMBRO, "pose": base.con(cabeza_giro=16, cabeza_baja=-4)}),
                      (3.2, {}), (3.9, {"mirada": (0, 0), "expresion": "tristeza", "pose": base.con(cabeza_ladeo=-6)})])
    enc = encuadrar("primer", a.esqueleto(), x=390, ajuste=0.64, dy=420)
    cuerpo = zoom(actor_suelto(uid, 0, a, enc, dur), 400, 900, [0, 0.5, dur], [1.12, 1.0, 1.05], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo + holo), actores=[(cuerpo, None)], atmosfera=motas(1) + destello(0.0, LILA, 0.55, 0.5),
                 rotulos=[rotulo("ALOY", 310, 110, caja="#d4561f", t=0.35)], vineta=0.6, t_foto=2.6)


def S002():
    """Gran general: el valle lleno de máquinas; un Cuellilargo cruza."""
    uid, dur = "S002", DUR["S002"]
    cap = valle(uid, 870, dur, sol=(230, 360))
    alto = anim("translate", [0, dur], ["-70 0", "50 0"], dur, en(470, 1060, cuellilargo(AZUL, 5), 0.66), SUAVE)
    rex = anim("translate", [0, dur], ["40 0", "-20 0"], dur, en(850, 950, atronador(AZUL, 6, 0.4, False), 0.34, espejo=True), SUAVE)
    manada = (sombra(230, 1236, 140) + en(210, 1236, ciervo(AZUL, True, 0, 0.3), 0.72)
              + sombra(770, 1176, 90) + en(780, 1176, ciervo(AZUL, False, 7, 1.0), 0.48, espejo=True)
              + sombra(720, 1350, 130) + anim("translate", [0, dur], ["-30 0", "40 0"], dur, en(720, 1350, ciervo(AZUL, True, 6, 2.0), 0.68), SUAVE))
    aves = "".join(en(x, y, anim("translate", [0, dur], ["0 0", "130 -40"], dur,
                                 f'<g>{ciclo("scale", ["1 1", "1 -0.5", "1 1"], 0.5, x / 700)}{p_("M -30 -12 Q -12 -20 0 0 Q 12 -20 30 -12", borde=8)}</g>', SUAVE))
                   for x, y in ((120, 500), (190, 540), (760, 430)))
    return Plano(uid, dur, cap, actores=[(rex + sombra(480, 1062, 180) + alto + manada + aves, None)],
                 atmosfera=atm.niebla(uid, 4, 930, "#e8f4ff", 0.35, 5), rotulos=[rotulo("AÑO 3040", 300, 90, t=0.5)],
                 vineta=0.4, foco=(512, 800), t_foto=2.4)


def S003():
    """Americano: la tribu alrededor de la hoguera, entre tiendas y estandartes."""
    uid, dur = "S003", DUR["S003"]
    cap = valle(uid, 800, dur, True, False, (180, 420), rio=False)
    aldea = tienda(150, 930, 1.0) + tienda(900, 920, 1.15, "#8a6a3a") + tienda(560, 870, 0.62, "#4a6a7a")
    aldea += estandarte(300, 960, 0.86, "#c8423a", 0.2) + estandarte(720, 930, 0.8, "#2f6a8a", 0.9)
    lanza = QUIETO.con(brazo_b=((26, 16), (20, 70)), mano_b="puno", objeto="lanza")
    a = Actor(TRIBU[1], lanza, Vista(giro=28), "neutral", claves=[(0.2, {}), (0.9, {"expresion": "feliz", "pose": lanza.con(cabeza_giro=14)})])
    b = Actor(TRIBU[0], QUIETO, Vista(giro=-26), "feliz", fase=0.8,
              claves=[(0.1, {}), (0.7, {"pose": POSES["hablar"]}), (1.5, {}), (2.1, {"pose": POSES["hablar"].con(cabeza_ladeo=8)})])
    c = Actor(TRIBU[2], POSES["sentado"].con(cabeza_baja=6), Vista(giro=48), "neutral", fase=1.4)
    d = Actor(TRIBU[3], POSES["sentado"], Vista(giro=-48), "feliz", fase=0.4)
    fuego = (p_("M 440 1262 L 584 1228 M 440 1228 L 584 1262", borde=34) + p_("M 440 1262 L 584 1228 M 440 1228 L 584 1262", borde=20, color="#6a4024")
             + llama(512, 1232, 1.25) + chispas(3, 512, 1030, 70, 160, 9, "#ffd060", 0.6))
    return Plano(uid, dur, cap, detras=aldea + sombra(230, 1180, 120) + sombra(800, 1180, 120),
                 actores=[(a, Encuadre(250, 1190, 0.72)), (b, Encuadre(786, 1190, 0.7)), (c, Encuadre(190, 1370, 0.74)), (d, Encuadre(846, 1370, 0.72))],
                 delante=fuego, atmosfera=atm.polvo(3, 26, "#ffd090", 500, 1300, 0.9),
                 rotulos=[rotulo("LAS TRIBUS", 320, 84, caja="#c8423a", t=0.3)], vineta=0.55, t_foto=1.5)


def S004():
    """Picado: la niña, sola y señalada; dos adultos le dan la espalda."""
    uid, dur = "S004", DUR["S004"]
    fondo = r(X0, -200, ANCHO, H + 400, "#a8b0c8")
    rnd = random.Random(4)
    fondo += "".join(f'<ellipse cx="{rnd.randint(-60, 1090)}" cy="{rnd.randint(250, 1500)}" rx="{rnd.randint(30, 90)}" ry="{rnd.randint(14, 30)}" fill="#c4cce0"/>' for _ in range(40))
    fondo += tienda(130, 520, 0.8, "#8a5a44") + tienda(900, 480, 0.9, "#6a5a4a") + estandarte(690, 590, 0.6, "#7a3438")
    huellas = "".join(f'<ellipse cx="{512 + (i % 2) * 34 - 17 + i * 3}" cy="{930 + i * 60}" rx="14" ry="22" fill="#7a84a8" opacity="0.8"/>' for i in range(7))
    nina = Actor(ALOY_N, QUIETO.con(brazo_a=((6, 4), (-12, 30)), brazo_b=((6, 4), (-12, 30)), cabeza_baja=14), Vista(giro=0, picado=20),
                 "tristeza", (0, 0.5), parpadeos=(0.4, 1.9),
                 claves=[(0.3, {}), (0.9, {"mirada": (-0.7, -0.4), "pose": QUIETO.con(cabeza_giro=-16, cabeza_baja=-4)}),
                         (1.7, {}), (2.3, {"mirada": (0, 0.6), "pose": QUIETO.con(cabeza_baja=18, cabeza_ladeo=9)})])
    senala = QUIETO.con(brazo_b=((64, 30), (86, 30)), mano_b="senala")
    a = Actor(TRIBU[2], QUIETO, Vista(giro=150, picado=12), "desprecio", parpadeos=(), penumbra=0.3,
              claves=[(0.15, {}), (0.7, {"pose": senala})])
    b = Actor(TRIBU[0], CRUZADOS, Vista(giro=-152, picado=12), "desprecio", parpadeos=(), penumbra=0.3, fase=1.1)
    return Plano(uid, dur, esc.Capas(fondo), detras=huellas + sombra(512, 950, 150),
                 actores=[(nina, Encuadre(512, 945, 0.66)), (a, Encuadre(150, 1500, 1.02)), (b, Encuadre(890, 1520, 1.0))],
                 atmosfera=atm.polvo(4, 60, "#ffffff", 150, 1450, 0.95),
                 rotulos=[rotulo("EXPULSADA", 310, 92, caja="#d8343f", t=1.0)], vineta=0.66, foco=(512, 800), t_foto=2.0)


def S005():
    """Contrapicado: Rost, enorme y amable, junto a la niña a la puerta de su cabaña."""
    uid, dur = "S005", DUR["S005"]
    cap = nevado(uid, 950, dur)
    cabana = (r(520, 640, 560, 340, "#7a4e30", 9) + "".join(p_(f"M 520 {y} H 1080", borde=7, color="#5a3820") for y in range(690, 960, 56))
              + p_("M 470 668 L 800 450 L 1130 668 Z", "#e8eef8", 9) + p_("M 500 668 H 1100", borde=20, color="#5a3820")
              + r(880, 760, 96, 210, "#3a2014", 8, 40) + r(590, 740, 90, 90, "#ffd070", 8, 10) + luz(635, 785, 130, 130, "#ffc060", 0.6))
    rost = Actor(ROST, QUIETO.con(cabeza_baja=2), Vista(giro=-10, picado=-12), "neutral", (-0.2, 0.2), borde="#ffd0a0", luz=1,
                 claves=[(0.4, {}), (1.1, {"expresion": "determinacion", "pose": QUIETO.con(cabeza_giro=4)}),
                         (1.8, {}), (2.5, {"expresion": SERENA, "mirada": (-0.7, 0.6),
                                           "pose": QUIETO.con(cabeza_giro=-22, cabeza_baja=12, brazo_a=((34, 24), (-6, 40)), mano_a="abierta")})])
    nina = Actor(ALOY_N, QUIETO.con(cabeza_baja=-10), Vista(giro=18, picado=-8), "neutral", (0.6, -0.6), borde="#ffd0a0", luz=1, fase=0.7,
                 claves=[(1.6, {}), (2.4, {"expresion": "feliz", "pose": QUIETO.con(cabeza_baja=-16, cabeza_ladeo=8)})])
    er, en_ = Encuadre(620, 1330, 1.18), Encuadre(268, 1310, 0.74)
    entra = anim("translate", [0, 0.6], ["90 0", "0 0"], dur, actor_suelto(uid, 0, rost, er, dur))
    return Plano(uid, dur, cap, detras=cabana + sombra(620, 1335, 210) + sombra(268, 1315, 110),
                 actores=[(entra, None), (nina, en_)],
                 atmosfera=atm.polvo(5, 70, "#ffffff", 100, 1500, 0.95),
                 rotulos=[rotulo("ROST", 310, 110, caja="#8a5a30", t=1.0)], vineta=0.5, t_foto=2.8)


def _foco_grande(x, y, s, dur, t=0.0):
    cuerpo = (p_("M -130 -70 Q -150 -96 -112 -100 L 136 -34 Q 160 -26 140 -6 L -40 132 Q -66 150 -74 122 Z", "#eef2fb", 11)
              + p_("M -96 -62 L 92 -12 L -46 92 Z", "#c4cce0", 7)
              + p_("M -130 -70 L -96 -62 M 136 -34 L 92 -12 M -74 122 L -46 92", borde=7))
    nucleo = (luz(-16, 6, 190, 190, MORADO, 0.95) + f'<circle cx="-16" cy="6" r="34" fill="{MORADO}" stroke="{TINTA}" stroke-width="7">'
              '<animate attributeName="r" dur="0.9s" repeatCount="indefinite" values="34;27;34"/></circle>'
              + '<circle cx="-27" cy="-4" r="10" fill="#ffffff"/>')
    return en(x, y, cuerpo + aparece(nucleo, t, 0.3), s)


def S006():
    """Detalle: la mano de la niña recoge el pequeño triángulo entre escombros."""
    uid, dur = "S006", DUR["S006"]
    fondo = r(X0, -200, ANCHO, H + 400, "#3a3a52") + luz(430, 780, 620, 620, "#8a6ac0", 0.55)
    rnd = random.Random(6)
    for i in range(34):
        a, b, k = rnd.uniform(-80, 1100), rnd.uniform(200, 1500), rnd.uniform(60, 190)
        fondo += p_(f"M {f(a - k)} {f(b)} l {f(k * 0.6)} {f(-k * 0.7)} l {f(k)} {f(k * 0.15)} l {f(k * 0.4)} {f(k * 0.6)} l {f(-k * 0.9)} {f(k * 0.3)} Z",
                    rnd.choice(("#55566e", "#46475e", "#66657c", "#3f4056")), 8)
    fondo += p_("M -140 380 C 120 420 240 660 120 900 C 40 1080 200 1240 90 1560", borde=30, color="#356a34")
    fondo += p_("M 1180 520 C 940 600 900 820 1000 1000", borde=24, color="#356a34")
    for x, y, g in ((140, 520, 30), (190, 700, -20), (90, 1040, 40), (170, 1220, -30), (950, 640, -40), (930, 860, 20)):
        fondo += en(x, y, p_("M 0 0 Q 50 -46 110 0 Q 50 46 0 0 Z", "#4f9a48", 6) + p_("M 8 0 H 86", borde=4), 1, g)
    disco = _foco_grande(455, 750, 1.5, dur, 0.15)
    piel, manga = ALOY_N.piel, ALOY_N.color
    o = 9
    mano = (detalle.brazo((1160, 1520), (805, 1100), piel, manga, o)
            + detalle.palma((790, 1085), 96, (690, 965), 82, piel, o)
            + detalle.dedo([(690, 945), (605, 880), (535, 872)], [44, 34, 28], piel, o)
            + detalle.dedo([(730, 940), (668, 846), (608, 796)], [42, 32, 26], piel, o)
            + detalle.dedo([(788, 970), (756, 866), (708, 806)], [38, 30, 24], piel, o)
            + detalle.dedo([(718, 1080), (600, 1078), (524, 1006)], [52, 40, 30], piel, o))
    entra = anim("translate", [0, 0.9, 1.4, dur], ["330 360", "20 24", "0 0", "-14 -18"], dur, mano, SUAVE)
    ondas = "".join(f'<circle cx="430" cy="760" r="80" fill="none" stroke="{LILA}" stroke-width="7" opacity="0">'
                    f'<animate attributeName="r" begin="{f(1.3 + i * 0.35)}s" dur="1.1s" repeatCount="indefinite" values="90;470"/>'
                    f'<animate attributeName="opacity" begin="{f(1.3 + i * 0.35)}s" dur="1.1s" repeatCount="indefinite" values="0.85;0"/></circle>'
                    for i in range(3))
    escena = zoom(fondo + ondas + disco + entra, 470, 790, [0, dur], [1.0, 1.1], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(escena), atmosfera=motas(6) + destello(1.35, LILA, 0.6, 0.4), camara=0, vineta=0.66, t_foto=1.9)


def S007():
    """Primerísimo: la niña con el Foco puesto y el pasado encendiéndose a su alrededor."""
    uid, dur = "S007", DUR["S007"]
    fondo = bunker(uid, 1300, dur, "#17142c").fondo
    ciudad = "".join(r(130 + i * 34, 520 - h, 24, h, LILA, 0, 3, op=0.9) for i, h in enumerate((70, 150, 100, 200, 130)))
    avion = p_("M -70 0 L 60 -8 L 84 0 L 60 8 Z M -10 -4 L -40 -52 L 4 -6 M -10 4 L -40 52 L 4 6", "#f0e4ff", 5)
    mundo = (f'<circle cx="0" cy="0" r="84" fill="none" stroke="#f0e4ff" stroke-width="8"/>'
             + p_("M -84 0 H 84 M 0 -84 V 84", borde=5, color="#f0e4ff")
             + f'<ellipse rx="40" ry="84" fill="none" stroke="#f0e4ff" stroke-width="5"><animate attributeName="rx" dur="2s" repeatCount="indefinite" values="80;4;80"/></ellipse>')
    holos = (brota(panel(104, 270, 250, 290, ciudad + barras(140, 530, 180, 1, 2)), 230, 420, 0.25, dur)
             + brota(panel(672, 250, 250, 250, en(797, 375, mundo), fase=0.8), 797, 375, 0.55, dur)
             + brota(panel(720, 560, 200, 120, barras(744, 588, 150, 3, 7), fase=1.4), 820, 620, 0.85, dur)
             + aparece(anim("translate", [0, dur], ["-80 30", "200 -30"], dur, en(400, 300, avion), SUAVE), 0.8))
    base = QUIETO.con(cabeza_baja=-2)
    a = Actor(ALOY_F, base, Vista(giro=-12), "neutral", (0, 0), borde="#c090ff", luz=1, parpadeos=(2.4,),
              claves=[(0.15, {}), (0.6, {"expresion": "sorpresa", "mirada": (-0.9, -0.6), "pose": base.con(cabeza_giro=-9)}),
                      (1.3, {}), (1.8, {"mirada": (0.9, -0.7), "pose": base.con(cabeza_giro=10, cabeza_baja=-6)}),
                      (2.3, {"expresion": "feliz"})])
    enc = encuadrar("primerisimo", a.esqueleto(), x=500, ajuste=0.56, dy=500)
    cuerpo = zoom(actor_suelto(uid, 0, a, enc, dur), 500, 900, [0, dur], [1.0, 1.08], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo + holos), actores=[(cuerpo, None)],
                 delante=lineas_holo(80, 500, 864, 500, MORADO, 0.13, 30), atmosfera=motas(7),
                 vineta=0.6, t_foto=2.0)


def S008():
    """General heroico: Aloy adulta cruza la meta de la prueba y alza la lanza."""
    uid, dur = "S008", DUR["S008"]
    cap = nevado(uid, 960, dur)
    arco_meta = (p_("M 130 1050 V 420 M 894 1050 V 420", borde=46) + p_("M 130 1050 V 420 M 894 1050 V 420", borde=30, color="#8a5a30")
                 + p_("M 130 440 Q 512 520 894 440", borde=14, color="#5a3820")
                 + "".join(en(200 + i * 78, 465 + math.sin(i / 8 * math.pi) * 34,
                              f'<g>{ciclo("rotate", ["0", "9", "0", "-7", "0"], 1.4, i * 0.17)}{p_("M -26 0 H 26 L 0 70 Z", ("#c8423a", "#e8b23a", "#2f7f9a")[i % 3], 5)}</g>')
                           for i in range(9)))
    gente = ""
    for i, (p, x, y, s, g) in enumerate(((TRIBU[0], 185, 1100, 0.52, 30), (TRIBU[2], 305, 1040, 0.44, 24),
                                          (TRIBU[1], 840, 1100, 0.52, -30), (TRIBU[3], 720, 1040, 0.44, -24))):
        sube = QUIETO.con(brazo_a=((120, 20), (166, 16)), brazo_b=((120, 20), (166, 16)), mano_a="puno", mano_b="puno")
        salto = ciclo("translate", ["0 0", "0 -30", "0 0"], 0.62, i * 0.21)
        gente += sombra(x, y, 100 * s) + f"<g>{salto}{figura(p, sube, x, y, s, f'{uid}c{i}', g, 'feliz')}</g>"
    abajo = QUIETO.con(brazo_a=((20, 0), (14, 8)), brazo_b=((30, 24), (34, 66)), mano_a="puno", mano_b="puno", objeto="lanza")
    arriba = abajo.con(brazo_b=((104, 14), (168, 10)), brazo_a=((28, 0), (16, 10)), cabeza_baja=-8, torso=-4)
    a = Actor(ALOY, abajo, Vista(giro=8, picado=-10), "determinacion", borde="#ffe8b0", luz=1, parpadeos=(2.6,),
              claves=[(0.45, {}), (1.0, {"pose": arriba, "expresion": "feliz"})])
    entra = anim("translate", [0, 0.6], ["0 90", "0 0"], dur, actor_suelto(uid, 0, a, Encuadre(500, 1320, 0.98), dur))
    confeti = "".join(f'<g transform="translate({x} 0)"><rect width="16" height="26" fill="{c}" stroke="{TINTA}" stroke-width="3">'
                      f'<animate attributeName="y" begin="{f(t)}s" dur="2.6s" repeatCount="indefinite" values="220;1300"/>'
                      f'<animate attributeName="x" dur="0.9s" repeatCount="indefinite" values="0;24;0"/></rect></g>'
                      for x, t, c in ((random.Random(i).randint(90, 920), -random.Random(i + 40).uniform(0, 2.6),
                                       ("#c8423a", "#e8b23a", "#3fb6c8")[i % 3]) for i in range(26)))
    return Plano(uid, dur, cap, detras=rayos(500, 620, "#fff6c0", 0.24, 16, dur, 30) + arco_meta + gente + sombra(500, 1322, 190),
                 actores=[(entra, None)], delante=confeti,
                 rotulos=[rotulo("LA PRUEBA", 300, 90, caja="#2f7f9a", t=0.7)], vineta=0.45, t_foto=1.8)


def S009():
    """Sobre el hombro: Aloy exige a la matriarca la respuesta."""
    uid, dur = "S009", DUR["S009"]
    fondo = r(X0, -200, ANCHO, H + 400, "#3a2230") + luz(660, 640, 600, 600, "#c87040", 0.6)
    fondo += "".join(p_(f"M {x} -100 Q {x + 30} 600 {x - 10} 1600", borde=40, color="#5a3824") for x in (-20, 290, 1050))
    fondo += estandarte(400, 960, 1.0, "#2f6a8a", 0.3) + estandarte(860, 990, 1.05, "#8a3438", 1.0)
    fondo += llama(175, 900, 0.8) + llama(950, 1010, 0.8, 0.4) + r(130, 910, 90, 500, "#4a2c1c", 7, 10)
    m = Actor(MATRIARCA, CRUZADOS.con(cabeza_baja=4), Vista(giro=-24), "neutral", (-0.6, 0), borde="#ffb060", luz=1,
              claves=[(0.8, {}), (1.5, {"expresion": "tristeza", "mirada": (-0.3, 0.7), "pose": CRUZADOS.con(cabeza_baja=15, cabeza_ladeo=9)})])
    em = encuadrar("medio", m.esqueleto(), x=640, ajuste=0.9, dy=200)
    pide = QUIETO.con(brazo_b=((30, 30), (46, 82)), mano_b="abierta", torso=8)
    a = Actor(ALOY, QUIETO, Vista(giro=146), "determinacion", parpadeos=(), penumbra=0.16, borde="#ffb060", luz=1,
              claves=[(0.1, {}), (0.7, {"pose": pide})])
    frente = anim("translate", [0, 0.5], ["-80 0", "0 0"], dur, actor_suelto(uid, 1, a, Encuadre(230, 1620, 1.24), dur))
    return Plano(uid, dur, esc.Capas(fondo), actores=[(m, em), (frente, None)], atmosfera=atm.polvo(9, 30, "#ffc080", 300, 1300, 0.9),
                 rotulos=[rotulo("¿MI MADRE?", 320, 92, caja="#d4561f", t=0.6)], vineta=0.66, t_foto=1.8)


def S010():
    """General: estallido en la ceremonia; los encapuchados rojos irrumpen."""
    uid, dur = "S010", DUR["S010"]
    cap = nevado(uid, 880, dur, True)
    escena = (estandarte(140, 940, 1.0, "#2f6a8a", 0.2) + estandarte(780, 920, 0.95, "#e8b23a", 0.9, "#6a2a1a")
              + tienda(520, 900, 0.7, "#8a6a3a"))
    boom = (luz(640, 800, 460, 420, "#ff7a2a", 0.95)
            + "".join(en(640, 850, llama(0, 0, k, k)) for k in (1.3,)) + llama(540, 900, 1.0, 0.2) + llama(745, 905, 0.9, 0.7)
            + atm.humo(uid + "h", 640, 760, "#241824", 7, 470, 2.4, 1.6))
    escena += aparece(zoom(boom, 640, 850, [0, 0.15, 0.55], [0.2, 0.2, 1.0], dur), 0.15, 0.1)
    huye = POSES["correr"].con(brazo_a=((80, 20), (150, 20)), mano_a="abierta")
    for i, (p, x, s, g, vx) in enumerate(((TRIBU[0], 250, 0.44, -70, -190), (TRIBU[3], 800, 0.42, 70, 170))):
        escena += anim("translate", [0, 0.25, dur], ["0 0", "0 0", f"{vx} 20"], dur,
                       sombra(x, 1010, 80 * s * 2) + figura(p, huye, x, 1010, s, f"{uid}h{i}", g, "miedo"), SUAVE)
    ataque = POSES["correr"].con(brazo_b=((40, 50), (20, 96)), mano_b="puno", objeto="lanza_alta", torso=18)
    atacantes = []
    for i, (x, y, s, g, x0, t) in enumerate(((230, 1290, 0.8, 42, -520, 0.45), (800, 1300, 0.8, -42, 520, 0.6), (512, 1190, 0.6, 0, 0, 0.8))):
        # sin gesto propio: ya se mueven con la embestida, y así el plano pesa la mitad
        a = Actor(ENCAPUCHADO, ataque, Vista(giro=g), "furia", parpadeos=(), borde="#ff6a30", luz=1, fase=i * 0.7)
        svg = sombra(x, y, 150 * s) + actor_suelto(uid, i, a, Encuadre(x, y, s), dur)
        if x0:
            svg = anim("translate", [0, 0.1, t + 0.45], [f"{x0} 0", f"{x0} 0", "0 0"], dur, svg)
        else:
            svg = brota(svg, x, y - 200, t, dur)
        atacantes.append(svg)
    atacantes = atacantes[2] + atacantes[0] + atacantes[1]
    tiembla = ciclo("translate", ["0 0", "9 -5", "-8 4", "5 6", "0 0"], 0.24)
    return Plano(uid, dur, cap, detras=escena, actores=[(atacantes, None)], mover=tiembla,
                 atmosfera=ceniza(10) + destello(0.1, "#ffd090", 0.75, 0.45), vineta=0.66, t_foto=1.7)


def S011():
    """Medio: Rost se interpone; la luz lo envuelve y solo cae su arco."""
    uid, dur = "S011", DUR["S011"]
    t = 1.45
    fondo = r(X0, -200, ANCHO, H + 400, "#241230") + luz(880, 640, 700, 700, "#ff6a2a", 0.85) + rayos(900, 640, "#ff9a40", 0.14, 14, dur)
    fondo += montanas(1080, 14, 300, "#1c1434", "#6a5a8a", 320) + r(X0, 1075, ANCHO, H, "#4a4466", 7)
    abre = QUIETO.con(brazo_a=((76, 6), (86, 8)), brazo_b=((76, 6), (86, 8)), mano_a="abierta", mano_b="abierta",
                      pierna_a=((16, 0), (10, 0)), pierna_b=((16, 0), (10, 0)), cabeza_giro=20)
    rost = Actor(ROST, abre.con(cabeza_giro=-30), Vista(giro=14), "determinacion", (0.6, 0), borde="#ff9a50", luz=1,
                 claves=[(0.6, {"pose": abre, "expresion": "furia", "mirada": (0.9, 0)}),
                         (1.4, {"expresion": "dolor", "pose": abre.con(cabeza_baja=14, torso=-6)})])
    er = Encuadre(575, 1415, 1.16)
    a = Actor(ALOY, QUIETO.con(brazo_a=((30, 30), (40, 100)), brazo_b=((44, 50), (60, 90)), mano_a="abierta", mano_b="abierta", torso=-8),
              Vista(giro=42), "miedo", (0.8, -0.3), fase=0.9, parpadeos=(0.5,), borde="#ff9a50", luz=1,
              claves=[(0.4, {}), (t + 0.2, {}), (t + 0.7, {"expresion": "dolor", "mirada": (0.7, 0.3)})])
    atras = actor_suelto(uid, 0, a, Encuadre(245, 1400, 0.9), dur)
    hombre = anim("translate", [0, 0.55], ["220 0", "0 0"], dur, actor_suelto(uid, 1, rost, er, dur))
    estalla = (f'<g transform="translate(760 760)">' + anim("scale", [0, t - 0.1, t + 0.35, dur], ["0.05", "0.05", "1", "1.25"], dur,
               luz(0, 0, 720, 720, "#fff2c0", 1) + luz(0, 0, 380, 380, "#ffffff", 1) + rayos(0, 0, "#fff6d0", 0.5, 12, dur, 40)) + "</g>")
    arco = anim("translate", [0, t + 0.15, t + 0.75, t + 0.9, t + 1.05], ["0 -720", "0 -720", "0 0", "0 -60", "0 0"], dur,
                anim("rotate", [t + 0.15, t + 0.75, t + 1.05], ["-10 660 1340", "70 660 1340", "88 660 1340"], dur,
                     en(660, 1340, arco_local(7), 1.3), SUAVE), "0.45 0 0.7 1")
    queda = aparece(f'<g>{anima("opacity", [0, t + 0.45, t + 1.0], [1, 1, 0.42], dur)}{estalla}</g>', t - 0.15, 0.2)
    return Plano(uid, dur, esc.Capas(fondo),
                 actores=[(atras, None), (se_va(hombre, t + 0.15, 0.4), None)],
                 delante=queda + aparece(arco, t + 0.15, 0.1) + aparece(chispas(11, 660, 960, 260, 380, 22, "#ffe8a0"), t + 0.3),
                 atmosfera=ceniza(11) + destello(t, "#ffffff", 0.75, 0.45), vineta=0.6, t_foto=1.2)


def S012():
    """Picado de perfil: Aloy rastrea en la nieve la pista que el Foco pinta de morado."""
    uid, dur = "S012", DUR["S012"]
    fondo = r(X0, -200, ANCHO, H + 400, "#b8c6e4")
    rnd = random.Random(12)
    fondo += "".join(f'<ellipse cx="{rnd.randint(-60, 1090)}" cy="{rnd.randint(250, 1500)}" rx="{rnd.randint(40, 120)}" ry="{rnd.randint(14, 36)}" fill="#d8e2f6"/>' for _ in range(36))
    for x, y, s in ((60, 560, 1.2), (190, 470, 0.9), (330, 420, 0.7), (980, 900, 1.4), (900, 1420, 1.7), (40, 1330, 1.5)):
        fondo += sombra(x, y + 40, 90 * s) + pino(x, y, s, "#35665a")
    fondo += torre_vieja(850, 520, 150, 270, 8, 12, "#6a7c98")
    rastro = ""
    puntos = [(470, 1110), (560, 1010), (600, 900), (690, 830), (700, 730), (770, 650), (790, 560), (835, 500)]
    for i, (x, y) in enumerate(puntos):
        k = 1 - i * 0.07
        huella = (luz(0, 0, 70 * k, 46 * k, MORADO, 0.9)
                  + f'<ellipse rx="{f(17 * k)}" ry="{f(27 * k)}" fill="{MORADO}" stroke="#ffffff" stroke-width="4" transform="rotate({32 if i % 2 else 48})"/>')
        rastro += brota(en(x, y, huella), x, y, 0.15 + i * 0.13, dur)
    linea = "M " + " L ".join(f"{x} {y}" for x, y in puntos)
    rastro += (f'<path d="{linea}" fill="none" stroke="{MORADO}" stroke-width="7" stroke-dasharray="4 30" stroke-linecap="round">'
               '<animate attributeName="stroke-dashoffset" dur="0.7s" repeatCount="indefinite" values="68;0"/></path>')
    agach = POSES["de_rodillas"].con(pierna_a=((6, 80), (3, -20)), pierna_b=((8, 10), (3, -92)), torso=26,
                                     brazo_b=((20, 56), (8, 48)), mano_b="abierta", brazo_a=((14, -10), (10, 40)), cabeza_baja=10)
    a = Actor(ALOY, agach, Vista(giro=58, picado=18), "determinacion", (0.6, 0.5), luz=-1, borde="#c090ff", parpadeos=(1.7,),
              claves=[(0.3, {}), (0.9, {"pose": agach.con(cabeza_baja=-10, torso=16), "mirada": (0.9, -0.5)})])
    return Plano(uid, dur, esc.Capas(fondo), detras=rastro + sombra(320, 1215, 190),
                 actores=[(a, Encuadre(300, 1215, 0.98))], atmosfera=atm.polvo(12, 60, "#ffffff", 150, 1450, 0.95),
                 rotulos=[rotulo("LA PISTA", 310, 80, caja="#6a3ab0", t=0.5)], vineta=0.55, foco=(600, 800), t_foto=1.7)


def _globo(x, y, rad, dur, t, color_a=MORADO, color_b=ROJO, grieta=True):
    """Planeta de holograma que gira; a partir de `t` se vuelve de `color_b`."""
    def esfera(col):
        out = luz(x, y, rad * 1.7, rad * 1.7, col, 0.65)
        out += f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{col}" fill-opacity="0.32" stroke="{claro(col, 0.45)}" stroke-width="9"/>'
        for i, dy in enumerate((-0.55, 0, 0.55)):
            out += f'<ellipse cx="{x}" cy="{y + dy * rad}" rx="{f(rad * math.sqrt(1 - dy * dy))}" ry="{f(rad * 0.14)}" fill="none" stroke="{claro(col, 0.45)}" stroke-width="4"/>'
        for i in range(3):
            out += (f'<ellipse cx="{x}" cy="{y}" rx="{rad}" ry="{rad}" fill="none" stroke="{claro(col, 0.45)}" stroke-width="4">'
                    f'<animate attributeName="rx" dur="3s" begin="{-i}s" repeatCount="indefinite" values="{rad};4;{rad}"/></ellipse>')
        for dx, dy, k in ((-0.35, -0.3, 0.3), (0.3, 0.12, 0.36), (-0.2, 0.46, 0.2)):
            out += en(x + dx * rad, y + dy * rad, p_("M -1 -0.3 L -0.3 -0.9 L 0.7 -0.6 L 1 0.1 L 0.2 0.4 L 0.1 1 L -0.6 0.3 Z", claro(col, 0.3), op=0.9), rad * k)
        return out
    out = esfera(color_a) + aparece(esfera(color_b), t, 0.4)
    if grieta:
        d = (f"M {x - rad * 0.2} {y - rad} L {x + rad * 0.08} {y - rad * 0.45} L {x - rad * 0.22} {y - rad * 0.05} "
             f"L {x + rad * 0.14} {y + rad * 0.4} L {x - rad * 0.04} {y + rad} M {x + rad * 0.08} {y - rad * 0.45} L {x + rad * 0.62} {y - rad * 0.2} "
             f"M {x - rad * 0.22} {y - rad * 0.05} L {x - rad * 0.8} {y + rad * 0.2}")
        out += aparece(p_(d, borde=20) + p_(d, borde=9, color="#fff0c0"), t + 0.3, 0.2)
    return out


def S013():
    """Gran general de espaldas: en las ruinas, el holograma del planeta se rompe."""
    uid, dur = "S013", DUR["S013"]
    cap = bunker(uid, 1030, dur)
    globo = brota(_globo(512, 630, 270, dur, 0.9), 512, 630, 0.05, dur)
    emisor = (f'<path d="M 420 1100 L 250 690 L 774 690 L 604 1100 Z" fill="{MORADO}" opacity="0.18">'
              '<animate attributeName="opacity" dur="0.8s" repeatCount="indefinite" values="0.2;0.1;0.2"/></path>'
              + p_("M 380 1140 L 430 1080 H 594 L 644 1140 Z", "#4a4468", 8) + r(370, 1136, 284, 40, "#353052", 8, 8)
              + r(440, 1090, 144, 16, LILA, 0, 6))
    a = Actor(ALOY, QUIETO.con(cabeza_baja=-14), Vista(giro=166), "neutral", parpadeos=(), borde="#c090ff", luz=1,
              claves=[(0.9, {}), (1.5, {"pose": QUIETO.con(cabeza_baja=-20, brazo_a=((24, 0), (16, 10)), brazo_b=((24, 0), (16, 10)), mano_a="abierta", mano_b="abierta")})])
    return Plano(uid, dur, cap, detras=emisor + globo + sombra(270, 1330, 110),
                 actores=[(a, Encuadre(270, 1335, 0.66))], atmosfera=motas(13) + destello(0.95, "#ff5050", 0.5, 0.5),
                 rotulos=[rotulo("EL MUNDO ANTIGUO", 300, 66, caja="#6a3ab0", t=0.4)], vineta=0.66, t_foto=1.9)


def S014():
    """Contrapicado: las máquinas militares negras se echan encima de la ciudad."""
    uid, dur = "S014", DUR["S014"]
    cap = ciudad_roja(uid, 1000, dur)
    titan = anim("translate", [0, dur], ["0 80", "0 0"], dur, en(530, 1090, coloso(ROJO), 0.82), SUAVE)
    enjambre = (anim("translate", [0, dur], ["-90 0", "50 12"], dur, en(230, 1220, devorador(0.2), 1.05), SUAVE)
                + anim("translate", [0, dur], ["110 0", "-50 14"], dur, en(850, 1270, devorador(0.6), 1.2, espejo=True), SUAVE)
                + anim("translate", [0, dur], ["0 0", "30 150"], dur, en(470, 1360, devorador(0.9), 1.6), "0.5 0 0.8 0.6"))
    # el encendido de los ojos marca el momento en que «se descontrolan»
    enciende = "".join(aparece(_ojo_maq(x, y, rr, "#ff2a20"), 0.45, 0.08) for x, y, rr in ((459, 664, 24), (530, 685, 36), (601, 664, 24)))
    return Plano(uid, dur, cap, actores=[(titan + enjambre, None)], delante="", mover=ciclo("translate", ["0 0", "4 -3", "-4 2", "0 0"], 0.3),
                 atmosfera=ceniza(14) + destello(0.45, "#ff3030", 0.55, 0.5),
                 rotulos=[rotulo("AÑO 2064", 300, 92, caja="#d8343f", t=0.35)], vineta=0.6, t_foto=1.8)


def S015():
    """General de espaldas: una familia ve desde la azotea cómo el enjambre se lo come todo."""
    uid, dur = "S015", DUR["S015"]
    cap = ciudad_roja(uid, 830, dur, 31)
    calle = r(X0, 840, ANCHO, 320, "#1e0c16")
    rnd = random.Random(15)
    edificios = ""
    for i, (x, w_, h) in enumerate(((60, 150, 360), (330, 130, 270), (640, 170, 420), (900, 140, 310))):
        t = 0.5 + i * 0.6
        d = r(x - w_ / 2, 960 - h, w_, h, "#43202e", 7)
        d += "".join(r(x - w_ / 2 + 16 + k * 34, 980 - h + j * 44, 16, 22, "#ffc070", op=0.8)
                     for k in range(int(w_ // 36)) for j in range(int(h // 50)) if rnd.random() < 0.4)
        edificios += anim("translate", [0, t, t + 1.6], ["0 0", "0 0", f"{rnd.randint(-30, 30)} {int(h * 0.7)}"], dur,
                          anim("rotate", [t, t + 1.6], [f"0 {x} 960", f"{14 if i % 2 else -14} {x} 960"], dur, d, SUAVE), "0.5 0 0.8 0.6")
    plaga = ""
    for i in range(16):
        x, y = rnd.uniform(-40, 1060), 930 + i * 13
        plaga += anim("translate", [0, dur], ["0 0", f"{rnd.randint(-60, 60)} {rnd.randint(30, 110)}"], dur,
                      en(x, y, devorador(rnd.uniform(0, 1)), 0.26 + i * 0.016, espejo=i % 2 == 0), SUAVE)
    azotea = (r(X0, 1190, ANCHO, H, "#3a2a3a", 9) + r(X0, 1166, ANCHO, 40, "#5a4256", 9)
              + "".join(p_(f"M {x} 1166 V 1070", borde=16) for x in range(-40, 1100, 130)) + p_("M -140 1076 H 1180", borde=20))
    civil = Personaje("civil", piel="#d8a888", pelo=("corto", "#2a1c18"), superior="sudadera", color="#4a5a7a", pantalon="#2c2c3a")
    madre = civil.con(pelo=("melena", "#3a2418"), color="#8a4a50", corpulencia=0.88, mandibula="fina", superior="camisa")
    nino = civil.con(color="#c8a040", accesorios=("nino",))
    abraza = QUIETO.con(brazo_b=((40, 20), (30, 30)), mano_b="abierta")
    gente = (figura(civil, abraza, 300, 1440, 0.74, uid + "p", 174, "miedo")
             + figura(nino, QUIETO, 490, 1440, 0.48, uid + "n", 186, "miedo")
             + figura(madre, abraza.espejo(), 660, 1440, 0.7, uid + "m", 188, "miedo"))
    familia = tintado(gente, "#1a0a18", 0.66)
    enorme = en(770, 920, coloso(ROJO, 0.5), 0.5)
    apaga = f'<rect width="{W}" height="{H}" fill="#0a0208" opacity="0"><animate attributeName="opacity" begin="2.4s" dur="1.6s" fill="freeze" values="0;0.3"/></rect>'
    return Plano(uid, dur, cap, detras=calle + enorme + edificios + plaga, actores=[(azotea + familia, None)],
                 atmosfera=ceniza(15) + atm.niebla(uid, 5, 960, "#a02028", 0.4, 5) + apaga,
                 rotulos=[rotulo("SIN SALVACIÓN", 300, 78, caja="#7a1420", t=2.2)], vineta=0.66, foco=(512, 900), t_foto=2.9)


def laboratorio(uid, hz=960, dur=4.0):
    fondo = cielo(uid, "#163258", "#2c5a8a", "#4a86a8", hz)
    fondo += r(130, 180, 764, 520, "#0e1c38", 10, 40) + luz(512, 440, 430, 320, "#4fb0e0", 0.55)
    rnd = random.Random(16)
    fondo += "".join(f'<circle cx="{rnd.randint(160, 860)}" cy="{rnd.randint(210, 660)}" r="{rnd.uniform(2, 4):.1f}" fill="#dff4ff"/>' for _ in range(34))
    fondo += p_("M 384 180 V 700 M 640 180 V 700", borde=12, color="#27466e")
    for x in (-20, 920):
        fondo += r(x, 80, 124, hz - 60, "#d8e4f2", 8, 26) + p_(f"M {x + 62} 140 V {hz - 40}", borde=14, color=AZUL, extra='<animate attributeName="opacity" dur="1.9s" repeatCount="indefinite" values="1;0.4;1"/>')
    medio = r(X0, hz, ANCHO, H, "#9fb6d0", 8)
    for k in range(-6, 8):
        medio += p_(f"M {512 + k * 90} {hz} L {512 + k * 330} {H + 100}", borde=4, color="#7c94b4")
    return esc.Capas(fondo, medio, "")


def S016():
    """Medio: Elisabet Sobeck en su laboratorio enciende el sistema."""
    uid, dur = "S016", DUR["S016"]
    cap = laboratorio(uid, 980, dur)
    brote = (p_("M 0 40 C 0 0 0 -30 0 -54", borde=12, color="#baffc8") + p_("M 0 -34 C -20 -74 -68 -70 -72 -40 C -44 -18 -18 -22 0 -34 Z", "#7ae89a", 5)
             + p_("M 0 -52 C 18 -100 70 -96 74 -62 C 48 -38 18 -40 0 -52 Z", "#7ae89a", 5))
    nodos = ""
    for i in range(6):
        a = math.radians(i * 60 - 90)
        x, y = 750 + 150 * math.cos(a), 640 + 150 * math.sin(a)
        nodos += brota(p_(f"M 750 640 L {f(x)} {f(y)}", borde=6, color="#bff4ff")
                       + f'<circle cx="{f(x)}" cy="{f(y)}" r="23" fill="{AZUL}" stroke="#ffffff" stroke-width="5"/>', 750, 640, 1.3 + i * 0.22, dur)
    holo = (luz(750, 640, 250, 250, AZUL, 0.6) + nodos
            + f'<circle cx="750" cy="640" r="92" fill="#153a5a" stroke="#bff4ff" stroke-width="7"/>'
            + f'<circle cx="750" cy="640" r="190" fill="none" stroke="#bff4ff" stroke-width="5" stroke-dasharray="60 30">'
              f'<animateTransform attributeName="transform" type="rotate" dur="8s" repeatCount="indefinite" values="0 750 640;360 750 640"/></circle>'
            + en(750, 650, brote, 1.0))
    holo = brota(holo, 750, 640, 0.8, dur)
    toca = QUIETO.con(brazo_b=((46, 50), (86, 56)), mano_b="abierta")
    a = Actor(SOBECK, QUIETO, Vista(giro=6), SERENA, (0, 0), borde="#8fe4ff", luz=1, parpadeos=(0.4, 2.6),
              claves=[(0.5, {}), (1.2, {"pose": toca.con(cabeza_giro=14), "mirada": (0.8, -0.1), "expresion": "determinacion"}),
                      (2.8, {}), (3.4, {"expresion": SERENA, "mirada": (0, 0), "pose": toca.con(cabeza_giro=-6, cabeza_ladeo=-5)})])
    enc = encuadrar("medio", a.esqueleto(), x=350, ajuste=0.9, dy=200)
    entra = anim("translate", [0, 0.55], ["-110 0", "0 0"], dur, actor_suelto(uid, 0, a, enc, dur))
    mesa = p_("M 600 1010 H 900 L 860 1090 H 640 Z", "#e8f0fa", 8) + r(720, 1086, 60, 260, "#7c94b4", 8)
    return Plano(uid, dur, cap, detras=mesa + holo, actores=[(entra, None)], atmosfera=motas(16, "#cff4ff"),
                 rotulos=[rotulo("ELISABET\nSOBECK", 345, 80, caja="#2f6a9a", t=0.45)], vineta=0.5, t_foto=3.3)


def S017():
    """Dos tiempos: la vida rebrota mil años después; ella se queda fuera y la compuerta se cierra."""
    uid, dur = "S017", DUR["S017"]
    t = 2.05
    # primer tiempo: del planeta muerto brota la vida
    uno = r(X0, -200, ANCHO, H + 400, "#0c1430") + luz(512, 700, 620, 620, "#2f6ad0", 0.55) + chispas(17, 512, 640, 460, 480, 22, "#ffffff", 0.6)
    uno += _globo(512, 660, 260, dur, 0.55, "#8a7a9a", "#3fd070", False)
    planta = (p_("M 0 0 C 0 -60 6 -100 0 -150", borde=36) + p_("M 0 0 C 0 -60 6 -100 0 -150", borde=20, color="#8ae05a")
              + p_("M 0 -100 C -40 -200 -150 -186 -156 -110 C -100 -60 -40 -70 0 -100 Z", "#6ad04a", 9)
              + p_("M 0 -146 C 36 -260 160 -250 164 -166 C 110 -104 40 -114 0 -146 Z", "#8ae05a", 9))
    uno += p_("M 130 1190 C 260 1070 760 1070 894 1190 L 894 1300 H 130 Z", "#5a3a2a", 8)
    uno += en(512, 1110, anim("scale", [0, 0.2, 1.2, 1.5], ["0.05", "0.05", "1.14", "1"], dur, planta))
    # segundo tiempo: la compuerta
    dos = r(X0, -200, ANCHO, H + 400, "#6a1a20") + luz(512, 700, 420, 720, "#ff8a40", 0.9) + rayos(512, 760, "#ffb060", 0.16, 14, dur)
    dos += r(X0, 1150, ANCHO, H, "#3a141c", 7)
    a = Actor(SOBECK.con(accesorios=("pecas",)), QUIETO, Vista(giro=-4), "tristeza", (0, 0), borde="#ffb070", luz=1, parpadeos=(t + 1.0,),
              claves=[(t + 0.2, {}), (t + 0.9, {"expresion": SERENA, "pose": QUIETO.con(cabeza_ladeo=8, brazo_b=((30, 30), (-50, 110)), mano_b="abierta")})])
    dos += sombra(512, 1340, 170) + actor_suelto(uid, 0, a, Encuadre(512, 1335, 1.02), dur)

    def hoja(lado):
        x = -470 if lado < 0 else 1024
        borde = x + 470 if lado < 0 else x
        d = r(x, -100, 470, H + 200, "#4a5470", 11)
        d += "".join(r(x + 40, y, 390, 130, "#5c6884", 7, 14) for y in range(60, 1400, 290))
        d += p_(f"M {borde - 26 * -lado} -100 V {H + 100}", borde=34, color="#f0c23b")
        d += "".join(p_(f"M {borde - 43 * -lado} {y} l {34 * -lado} 44", borde=18) for y in range(-60, 1560, 90))
        # queda una rendija con su cara hasta el último momento
        return anim("translate", [0, t, t + 0.5, dur - 0.55, dur - 0.1], [f"{lado * 160} 0", f"{lado * 160} 0", f"{-lado * 190} 0", f"{-lado * 300} 0", f"{-lado * 440} 0"], dur, d, SUAVE)

    marco = hoja(-1) + hoja(1)
    dos += marco
    cambio = aparece(dos, t, 0.2)
    return Plano(uid, dur, esc.Capas(""), delante=se_va(uno, t, 0.2) + cambio, camara=0,
                 atmosfera=motas(17, "#ffe0b0") + destello(t - 0.1, "#fff0d0", 0.9, 0.5),
                 rotulos=[se_va(rotulo("MIL AÑOS DESPUÉS", 300, 66, caja="#2f8a4a", t=0.35), t, 0.1),
                          rotulo("SU SACRIFICIO", 300, 74, caja="#a8343a", t=t + 0.5)],
                 vineta=0.55, t_foto=3.3)


def S018():
    """Sobre el hombro: Aloy abre el expediente holográfico y la foto empieza a cargarse."""
    uid, dur = "S018", DUR["S018"]
    cap = bunker(uid, 1080, dur, "#121830", "#3a4ab0")
    cid = nid("carga")
    cara_ = tintado(busto(SOBECK, 640, 610, 1.3, uid + "f", -8, SERENA), "#b27cff", 0.55)
    foto = (r(486, 420, 310, 380, "#2a1a52", 0, 14)
            + f'<clipPath id="{cid}"><rect x="486" y="420" width="310" height="60">'
              f'<animate attributeName="height" begin="0.5s" dur="1.7s" fill="freeze" values="60;380"/></rect></clipPath>'
            + f'<g clip-path="url(#{cid})">{cara_}{lineas_holo(486, 420, 310, 400, "#f0e0ff", 0.35, 14)}</g>'
            + f'<path d="M 486 480 H 796" stroke="#ffffff" stroke-width="7"><animateTransform attributeName="transform" type="translate" begin="0.5s" dur="1.7s" fill="freeze" values="0 0;0 320"/></path>')
    cont = (texto(640, 380, 46, "EXPEDIENTE") + foto + texto(640, 862, 44, "E. SOBECK") + barras(470, 900, 340, 3, 18))
    ventana = brota(panel(440, 310, 400, 670, cont, op=0.4), 640, 640, 0.05, dur)
    toca = QUIETO.con(brazo_b=((48, 46), (78, 50)), mano_b="senala", cabeza_giro=8)
    a = Actor(ALOY, QUIETO, Vista(giro=150), "neutral", parpadeos=(), penumbra=0.1, borde="#c090ff", luz=1,
              claves=[(0.15, {}), (0.8, {"pose": toca})])
    return Plano(uid, dur, cap, detras=ventana, actores=[(a, Encuadre(260, 1600, 1.22))], atmosfera=motas(18),
                 vineta=0.66, foco=(640, 640), t_foto=2.0)


def S019():
    """Pantalla partida: las dos caras, idénticas."""
    uid, dur = "S019", DUR["S019"]
    cid_a, cid_b = nid("izq"), nid("der")
    base = QUIETO
    a = Actor(ALOY.con(accesorios=("pecas", "foco")), base, Vista(giro=0), "neutral", (0, 0), luz=1, parpadeos=(1.7,),
              claves=[(0.5, {}), (0.9, {"expresion": ASOMBRO, "mirada": (0.9, 0)}), (1.5, {}), (1.9, {"mirada": (0, 0)})])
    b = Actor(SOBECK, base, Vista(giro=0), "neutral", (0, 0), luz=1, parpadeos=(1.7,), respira=True,
              claves=[(1.1, {}), (1.6, {"expresion": SERENA})])
    ea = encuadrar("primer", a.esqueleto(), x=296, ajuste=0.48, dy=300)
    eb = encuadrar("primer", b.esqueleto(), x=728, ajuste=0.48, dy=300)
    izq = (r(0, -100, 512, H + 200, "#3a2418") + luz(296, 700, 340, 500, "#ff9040", 0.7) + rayos(296, 720, "#ffb060", 0.14, 14, dur)
           + actor_suelto(uid, 0, a, ea, dur))
    der = (r(512, -100, 512, H + 200, "#1c1448") + luz(728, 700, 340, 500, MORADO, 0.8) + rayos(728, 720, LILA, 0.14, 14, dur, -20)
           + actor_suelto(uid, 1, b, eb, dur) + lineas_holo(512, 200, 512, 1200, LILA, 0.16, 20))
    fondo = (f'<clipPath id="{cid_a}"><rect x="-100" y="-100" width="612" height="{H + 200}"/></clipPath>'
             f'<clipPath id="{cid_b}"><rect x="512" y="-100" width="612" height="{H + 200}"/></clipPath>')
    lados = (anim("translate", [0, 0.45], ["-520 0", "0 0"], dur, f'<g clip-path="url(#{cid_a})">{izq}</g>')
             + anim("translate", [0, 0.45], ["520 0", "0 0"], dur, f'<g clip-path="url(#{cid_b})">{der}</g>'))
    raya = p_(f"M 512 -100 V {H + 100}", borde=22) + p_(f"M 512 -100 V {H + 100}", borde=9, color="#ffffff")
    nombres = aparece(texto(296, 470, 56, "ALOY", "#ffd9a0", 12) + texto(728, 470, 56, "ELISABET", "#e8d4ff", 12), 0.6)
    return Plano(uid, dur, esc.Capas(""), delante=fondo + lados + aparece(raya, 0.4, 0.1), camara=0,
                 atmosfera=motas(19, "#ffffff") + destello(0.45, "#ffffff", 0.85, 0.45),
                 rotulos=[rotulo("IDÉNTICAS", 310, 100, caja="#d4561f", t=1.0)] + [nombres], vineta=0.45, t_foto=2.3)


def _adn(x, y0, y1, amp, dur):
    """Doble hélice que gira: cada peldaño se abre y se cierra con desfase."""
    out = ""
    n = 17
    for i in range(n):
        y = y0 + (y1 - y0) * i / (n - 1)
        fase = i * 0.19
        vals = lambda k: ";".join(f(x + k * amp * math.cos(j * math.pi / 2)) for j in range(5))
        a = f'<animate attributeName="x1" dur="2.4s" begin="{f(-fase)}s" repeatCount="indefinite" values="{vals(1)}"/>'
        b = f'<animate attributeName="x2" dur="2.4s" begin="{f(-fase)}s" repeatCount="indefinite" values="{vals(-1)}"/>'
        out += f'<line x1="{x + amp}" y1="{f(y)}" x2="{x - amp}" y2="{f(y)}" stroke="#f0e0ff" stroke-width="8">{a}{b}</line>'
        for k, col in ((1, "#ff9a4a"), (-1, MORADO)):
            anim_ = f'<animate attributeName="cx" dur="2.4s" begin="{f(-fase)}s" repeatCount="indefinite" values="{vals(k)}"/>'
            out += f'<circle cx="{x + k * amp}" cy="{f(y)}" r="19" fill="{col}" stroke="{TINTA}" stroke-width="5">{anim_}</circle>'
    return out


def _bebe(x, y, s):
    """Recién nacida dormida y arropada, con el mechón pelirrojo que la delata."""
    piel = ALOY.piel
    manta = (p_("M -112 10 C -134 130 -70 230 6 236 C 90 230 140 130 112 10 C 60 80 -60 80 -112 10 Z", "#f0e2c8", 8)
             + p_("M -100 60 C -30 140 40 150 106 60 M -74 150 C -20 190 40 190 82 146", borde=7, color="#c2a47c"))
    cara_ = (f'<ellipse cx="0" cy="-42" rx="96" ry="88" fill="{piel}" stroke="{TINTA}" stroke-width="8"/>'
             + p_("M -58 -38 Q -38 -18 -18 -38 M 18 -38 Q 38 -18 58 -38", borde=8)
             + p_("M -62 -66 Q -40 -76 -22 -68 M 22 -68 Q 40 -76 62 -66", borde=5, color="#c0673a")
             + p_("M -7 -18 Q 0 -10 7 -18", borde=6, color="#a86a50")
             + p_("M -15 8 Q 0 20 15 8", borde=7, color="#8a3a3a")
             + "".join(f'<ellipse cx="{a}" cy="-6" rx="21" ry="13" fill="#f08a80" opacity="0.55"/>' for a in (-56, 56))
             + p_("M -36 -122 C -52 -168 -6 -184 14 -154 C 24 -184 70 -166 50 -138 C 36 -150 20 -144 24 -126 C 0 -146 -22 -140 -36 -122 Z", PELIRROJO, 6))
    punos = "".join(f'<circle cx="{a}" cy="52" r="24" fill="{piel}" stroke="{TINTA}" stroke-width="7"/>' for a in (-34, 34))
    respira = ciclo("scale", ["1 1", "1.03 1.03", "1 1"], 1.9)
    return en(x, y, f"<g>{respira}{cara_}{manta}{punos}</g>", s)


def S020():
    """General: la cápsula donde el sistema gesta a la niña a partir del ADN."""
    uid, dur = "S020", DUR["S020"]
    cap = bunker(uid, 1100, dur)
    tubo = (r(486, 420, 420, 640, "#2a4a78", 0, 200, op=0.75) + luz(696, 740, 240, 330, "#ffb060", 0.8)
            + f'<g>{ciclo("translate", ["0 0", "0 -22", "0 0"], 2.6)}{_bebe(696, 710, 1.18)}</g>'
            + f'<rect x="486" y="420" width="420" height="640" rx="200" fill="#8fd8ff" fill-opacity="0.12" stroke="{TINTA}" stroke-width="12"/>'
            + p_("M 536 620 C 532 520 590 470 640 458", borde=16, color="#ffffff", op=0.7)
            + p_("M 462 1040 H 930 L 960 1150 H 432 Z", "#4a4468", 9) + r(440, 388, 512, 62, "#4a4468", 9, 24)
            + "".join(f'<circle cx="{x}" cy="1096" r="13" fill="{AZUL}" stroke="{TINTA}" stroke-width="4"><animate attributeName="opacity" dur="1s" begin="{f(-i * 0.25)}s" repeatCount="indefinite" values="1;0.2;1"/></circle>' for i, x in enumerate((540, 620, 700, 780, 860)))
            + p_("M 696 388 C 696 300 900 330 1180 180", borde=34) + p_("M 696 388 C 696 300 900 330 1180 180", borde=18, color="#5c6884"))
    burbujas = "".join(f'<circle cx="{x}" cy="1000" r="{rr}" fill="none" stroke="#dff6ff" stroke-width="4">'
                       f'<animate attributeName="cy" dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite" values="1010;470"/></circle>'
                       for x, rr, p, b in ((570, 11, 2.6, 0.4), (610, 7, 3.1, 1.6), (810, 9, 2.8, 0.9), (850, 13, 3.4, 2.1)))
    helice = (luz(260, 730, 200, 480, MORADO, 0.55) + _adn(260, 380, 1090, 104, dur))
    flujo = p_("M 340 760 C 430 700 470 760 560 730", borde=9, color="#f0c0ff",
               extra='<animate attributeName="stroke-dashoffset" dur="0.6s" repeatCount="indefinite" values="44;0"/>').replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="14 30"')
    escena = tubo + burbujas + brota(helice, 260, 730, 0.25, dur) + aparece(flujo, 1.0)
    escena = zoom(escena, 600, 720, [0, dur], [0.96, 1.06], dur, SUAVE)
    return Plano(uid, dur, cap, actores=[(escena, None)], atmosfera=motas(20) + destello(2.0, LILA, 0.4, 0.5),
                 rotulos=[rotulo("UN CLON", 305, 96, caja="#6a3ab0", t=1.4)], vineta=0.6, foco=(600, 720), t_foto=2.8)


def S021():
    """Contrapicado con la lanza en alto (las máquinas se calman) y primer plano final a cámara."""
    uid, dur = "S021", DUR["S021"]
    t = 1.85
    cap = valle(uid, 1000, dur, True, True, (512, 560))
    def manada(ojo):
        return (luz(830, 1000, 250, 250, ojo, 0.55) + luz(170, 1050, 230, 230, ojo, 0.55)
                + en(860, 1190, atronador(ojo, 0, 0.3, False), 0.66, espejo=True) + en(150, 1200, ciervo(ojo, False, 0, 0.2), 0.86))

    bestia, calma = manada(ROJO), manada(AZUL)
    monte = p_("M 180 1600 C 250 1300 380 1180 520 1190 C 680 1180 790 1300 860 1600 Z", "#4a7a38", 8)
    abajo = QUIETO.con(brazo_b=((30, 24), (34, 66)), mano_b="puno", mano_a="puno", objeto="lanza",
                       pierna_a=((14, 0), (8, 0)), pierna_b=((14, 0), (8, 0)))
    alta = abajo.con(brazo_b=((108, 14), (170, 8)), brazo_a=((30, 0), (16, 10)), torso=-5, cabeza_baja=-8)
    h = Actor(ALOY, abajo, Vista(giro=10, picado=-16), "determinacion", borde="#ffe0a0", luz=1, parpadeos=(),
              claves=[(0.15, {}), (0.65, {"pose": alta, "expresion": "furia"})])
    onda = "".join(f'<circle cx="630" cy="590" r="20" fill="none" stroke="#bff4ff" stroke-width="22" opacity="0">'
                   f'<animate attributeName="r" begin="{f(0.7 + i * 0.2)}s" dur="0.9s" values="20;900"/>'
                   f'<animate attributeName="opacity" begin="{f(0.7 + i * 0.2)}s" dur="0.9s" values="1;0"/></circle>' for i in range(3))
    uno = (cap.fondo + cap.medio + se_va(bestia, 0.95, 0.25) + aparece(calma, 0.95, 0.25) + monte
           + actor_suelto(uid, 0, h, Encuadre(495, 1420, 0.9), dur) + aparece(luz(630, 590, 240, 240, "#dff8ff", 1), 0.65, 0.15) + onda)
    cap2 = valle(uid + "b", 920, dur, True, True, (220, 560))
    z = Actor(ALOY, QUIETO.con(cabeza_giro=20), Vista(giro=-6), "neutral", (0.8, 0), borde="#ffd090", luz=1, parpadeos=(t + 1.6,),
              claves=[(t + 0.15, {}), (t + 0.7, {"mirada": (0, 0), "pose": QUIETO.con(cabeza_baja=4)}),
                      (t + 1.5, {"expresion": SERENA, "pose": QUIETO.con(cabeza_ladeo=8)})])
    ez = encuadrar("primer", z.esqueleto(), x=512, ajuste=0.68, dy=400)
    dos = (cap2.fondo + cap2.medio + en(880, 1030, ciervo(AZUL, True, 0, 0.7), 0.45, espejo=True)
           + zoom(actor_suelto(uid, 1, z, ez, dur), 512, 850, [0, t, dur], [1.0, 1.0, 1.1], dur, SUAVE))
    return Plano(uid, dur, esc.Capas(""), delante=se_va(uno, t, 0.2) + aparece(dos, t, 0.2), camara=0,
                 atmosfera=atm.polvo(21, 34, "#fff0c0", 200, 1300, 0.9) + destello(t - 0.1, "#fff6e0", 0.9, 0.5),
                 rotulos=[rotulo("¿QUERRÍAS\nSABERLO?", 345, 80, caja="#d4561f", t=t + 0.9)],
                 vineta=0.55, t_foto=3.9)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ================================================================ hojas de reparto

HOJAS = ("aloy", "rost", "sobeck", "maquina", "encapuchado")


def hoja_personaje(nombre):
    suelo = 1270
    fondo = "#f1e8d8"

    def una(p, x, s, uid, giro=8, expr="determinacion", pose=QUIETO):
        return sombra(x, suelo + 10, 170 * s, 0.2) + figura(p, pose, x, suelo, s, uid, giro, expr)

    if nombre == "aloy":
        cuerpo = una(ALOY_N, 250, 0.82, "han", 14, "feliz") + una(ALOY, 672, 1.24, "haa", -10, SERENA)
        cuerpo += _foco_grande(250, 420, 0.62, 4.0)
    elif nombre == "rost":
        cuerpo = una(ROST, 512, 1.2, "hro", 8, "neutral")
    elif nombre == "sobeck":
        cuerpo = una(SOBECK, 512, 1.24, "hso", 8, SERENA)
    elif nombre == "encapuchado":
        lanza = QUIETO.con(brazo_b=((26, 16), (20, 70)), mano_b="puno", objeto="lanza", mano_a="puno")
        cuerpo = una(ENCAPUCHADO, 512, 1.2, "hen", 8, "furia", lanza)
    else:
        fondo = "#cfe2ea"
        cuerpo = (en(300, 860, cuellilargo(AZUL, 0), 0.56) + en(690, 800, atronador(ROJO, 0, 0.0, False), 0.5)
                  + sombra(400, 1280, 260, 0.2) + en(400, 1280, ciervo(AZUL, False, 0), 1.0))
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{fondo}"/>{cuerpo}</svg>')


def aligerar(svg):
    """Los trazados animados pesan por sus decimales: con uno se ven igual."""
    return re.sub(r'(?:d|values)="M [^"]*"', lambda m: re.sub(r"-?\d+\.\d+", lambda n: f(float(f"{float(n[0]):.1f}")), m[0]), svg)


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
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=6, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
