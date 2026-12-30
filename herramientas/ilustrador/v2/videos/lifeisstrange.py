"""
«Life is Strange: la elección de Max»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/lifeisstrange.py              # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/lifeisstrange.py S003 chloe   # algo suelto

Salida: data/ilustraciones/life_is_strange_la_historia_de_max/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Atardecer dorado de acuarela para el pueblo; verde gris para la tormenta.
"""
import json
import math
import random
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, suave, escribir, lerp,  # noqa: E402
                     transforma, anima, ciclo, ciclo_attr, union, LLEGA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "life_is_strange_la_historia_de_max"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-02" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

p_ = esc._path
r_ = esc._rect
grad = esc._grad
X0, X1 = esc.X0, esc.X1

AZUL_PELO = "#2e86e0"
ROSA = "#e2574c"


# ================================================================ reparto

MAX = Personaje("max", piel="#f3c9ac", pelo=("melena", "#7a4a2a"), ojos="#3f78a8", superior="sudadera",
                color="#8b919c", interior="#f4f1e2", pantalon="#3f5578", zapatos="#6a3f36",
                mandibula="fina", corpulencia=0.84, accesorios=("max", "pecas", "pestanas", "camara"))
MAX_SIN_CAMARA = MAX.con(accesorios=("max", "pecas", "pestanas"))
CHLOE = Personaje("chloe", piel="#f1c5aa", pelo=("corto", AZUL_PELO), ojos="#2f6fb8", superior="camiseta",
                  color="#2b2c38", interior="#e8e4da", pantalon="#34405c", zapatos="#1c181c",
                  mandibula="fina", corpulencia=0.88, accesorios=("chloe", "pestanas", "cadena"))
RACHEL = Personaje("rachel", piel="#f2c6a2", pelo=("melena", "#e8bd58"), ojos="#5a7a4a", superior="camisa",
                   color="#a84a5a", interior="#f0e6da", pantalon="#4a5a7a", zapatos="#5a3a28",
                   mandibula="fina", corpulencia=0.86, accesorios=("pluma", "pestanas"))
JEFFERSON = Personaje("jefferson", piel="#e4b494", pelo=("raya", "#2e231e"), ojos="#4a3a2c", superior="traje",
                      color="#3c3a48", interior="#e9e6df", corbata="#242230", pantalon="#2a2933",
                      zapatos="#141218", mandibula="cuadrada", corpulencia=1.06, barba="sombra",
                      accesorios=("pasta",))
NATHAN = Personaje("nathan", piel="#f0ccb4", pelo=("engominado", "#8a6236"), ojos="#5a7488", superior="abrigo",
                   color="#c32f32", interior="#e8e4da", pantalon="#2f3242", zapatos="#d8d4cc",
                   mandibula="fina", corpulencia=0.94, accesorios=("ojeras",))
# de niñas: Chloe todavía no se había teñido
MAX_NINA = MAX.con(nombre="max_nina", color="#d8805a", corpulencia=0.72, accesorios=("max", "pecas", "pestanas"))
CHLOE_NINA = CHLOE.con(nombre="chloe_nina", pelo=("melena", "#b9703a"), color="#4a86a8", corpulencia=0.74,
                       accesorios=("pestanas",))

SONRISA = replace(cara.EXPRESIONES["feliz"], boca_abajo=17, boca_ancho=32)
PICARA = replace(cara.EXPRESIONES["desprecio"], comisura_a=-2, comisura_b=-20, parpado=0.3, boca_ancho=36,
                 boca_abajo=9, dientes=1, ceja_int=2, ceja_ext=-12)
FALSA = replace(cara.EXPRESIONES["feliz"], parpado=0.3, parpado_inf=0.04, ceja_int=8, ceja_ext=-14,
                boca_ancho=42, comisura_a=-13, comisura_b=-17, boca_abajo=14, apretados=1)
TRISTE_SONRIE = replace(cara.EXPRESIONES["tristeza"], comisura_a=-9, comisura_b=-9, boca_abajo=6, parpado=0.36,
                        boca_arriba=0, lagrima=1)
PENA = replace(cara.EXPRESIONES["tristeza"], lagrima=0)


# ================================================================ rasgos que la librería no trae

_acc_base = cara._accesorios
_atras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo


def _accesorios(p, psi, o):
    ac = p.accesorios
    s = math.sin(psi)
    frente = 1 if math.cos(psi) > 0.2 else 0
    hijos = [_acc_base(p, psi, o)]
    color = p.pelo[1]

    def mecha(pts, t=0.7, vis=1, fill=None):
        return N("path", d=suave([(x + 40 * s * k, y) for x, y, k in pts], tension=t), fill=fill or color,
                 stroke=TINTA, stroke_width=o * 0.75, stroke_linejoin="round", opacity=vis)

    if "pecas" in ac:
        for lado in (-1, 1):
            for dx, dy in ((0, 25), (13, 32), (-10, 34), (6, 42), (22, 25)):
                x, k, vis = cara._proy(lado * 0.5 + lado * dx / 100, psi, 90)
                hijos.append(N("circle", cx=x, cy=dy, r=3.2, fill="#b46a48", opacity=0.8 * vis))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = x + lado * 24 * k
            hijos.append(N("path", d=f"M {f(a)} -12 l {f(lado * 11 * k)} -8 M {f(a + lado * 2 * k)} -4 l {f(lado * 11 * k)} -3",
                           fill="none", stroke=TINTA, stroke_width=o * 0.75, stroke_linecap="round",
                           opacity=vis * 0.9))
    if "max" in ac:
        # flequillo de lado y los dos mechones que caen hasta el hombro
        hijos.append(mecha([(-90, -46, .2), (-66, -100, .3), (10, -122, .4), (78, -94, .4), (92, -42, .3),
                            (62, -60, .8), (30, -52, 1), (38, -74, .9), (-6, -54, 1), (-52, -38, .8)], 0.6, frente))
        for lado in (-1, 1):
            x = lado * (98 - 6 * abs(s))
            vis = 1 if math.cos(lado * math.pi / 2 + psi) > -0.35 else 0
            hijos.append(N("path", d=f"M {f(x - lado * 16)} -52 C {f(x + lado * 16)} -10 {f(x - lado * 2)} 50 "
                                     f"{f(x + lado * 14)} 98 C {f(x - lado * 4)} 90 {f(x - lado * 14)} 92 {f(x - lado * 22)} 82 "
                                     f"C {f(x - lado * 8)} 40 {f(x - lado * 6)} -6 {f(x - lado * 24)} -44 Z",
                           fill=color, stroke=TINTA, stroke_width=o * 0.75, stroke_linejoin="round", opacity=vis))
        hijos.append(N("path", d=f"M {f(-44 + 40 * s)} -98 q 40 -18 84 2", fill="none", stroke=claro(color, 0.3),
                       stroke_width=o, stroke_linecap="round", opacity=frente))
    if "chloe" in ac:
        for lado in (-1, 1):
            x = lado * (97 - 6 * abs(s))
            vis = 1 if math.cos(lado * math.pi / 2 + psi) > -0.35 else 0
            hijos.append(N("path", d=f"M {f(x - lado * 14)} -56 C {f(x + lado * 18)} -30 {f(x + lado * 4)} 20 "
                                     f"{f(x + lado * 18)} 60 C {f(x - lado * 2)} 56 {f(x - lado * 8)} 66 {f(x - lado * 24)} 70 "
                                     f"C {f(x - lado * 6)} 30 {f(x - lado * 10)} -16 {f(x - lado * 26)} -46 Z",
                           fill=color, stroke=TINTA, stroke_width=o * 0.75, stroke_linejoin="round", opacity=vis))
        hijos.append(N("path", d="M -110 -52 C -122 -188 96 -200 112 -96 C 126 -82 122 -60 110 -48 Q 0 -88 -110 -52 Z",
                       fill="#201f2a", stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
        hijos.append(N("path", d="M -110 -56 Q 0 -96 110 -54", fill="none", stroke="#37364a", stroke_width=20,
                       stroke_linecap="round"))
        hijos.append(N("path", d="M -70 -128 Q -34 -158 22 -156", fill="none", stroke="#4a4960",
                       stroke_width=o * 1.1, stroke_linecap="round"))
        hijos.append(mecha([(-74, -68, .6), (-20, -88, .8), (48, -74, .8), (80, -42, .4), (44, -56, .9),
                            (30, -36, 1), (10, -62, 1), (-28, -52, .9), (-46, -66, .8)], 0.55, frente))
    if "pluma" in ac:
        # melena suelta a los dos lados y raya al costado
        hijos.append(mecha([(-86, -50, .2), (-58, -104, .3), (-8, -118, .4), (-30, -74, .8), (-62, -38, .8)], 0.7, frente))
        for lado in (-1, 1):
            x = lado * (98 - 6 * abs(s))
            vis = 1 if math.cos(lado * math.pi / 2 + psi) > -0.35 else 0
            hijos.append(N("path", d=f"M {f(x - lado * 14)} -54 C {f(x + lado * 22)} -6 {f(x - lado * 8)} 56 "
                                     f"{f(x + lado * 22)} 122 C {f(x - lado * 2)} 112 {f(x - lado * 20)} 114 {f(x - lado * 24)} 96 "
                                     f"C {f(x - lado * 6)} 50 {f(x - lado * 4)} -4 {f(x - lado * 24)} -46 Z",
                           fill=color, stroke=TINTA, stroke_width=o * 0.75, stroke_linejoin="round", opacity=vis))
    if "pluma" in ac:
        x, k, vis = cara._proy(1.5, psi, 104)
        hijos.append(N("path", d=f"M {f(x)} 24 q 22 30 14 78 q -30 -22 -20 -58 Z", fill="#3fb0c8", stroke=TINTA,
                       stroke_width=o * 0.7, stroke_linejoin="round"))
        hijos.append(N("path", d=f"M {f(x)} 24 q 12 34 12 70", fill="none", stroke="#e8f6ff", stroke_width=4))
        hijos.append(N("circle", cx=x, cy=24, r=7, fill="#f0c23b", stroke=TINTA, stroke_width=3))
    if "pasta" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi)
            hijos.append(N("rect", x=x - 35 * k, y=-31, width=70 * k, height=48, rx=12, fill="#d5ecff",
                           fill_opacity=0.16, stroke="#15121c", stroke_width=o * 2.1, opacity=vis))
            hijos.append(N("path", d=f"M {f(x - 20 * k)} -12 l {f(14 * k)} -12", fill="none", stroke="#ffffff",
                           stroke_width=o * 0.9, stroke_linecap="round", opacity=vis * 0.9))
        x = 80 * s
        hijos.append(N("path", d=f"M {f(x - 10)} -16 Q {f(x)} -24 {f(x + 10)} -16", fill="none", stroke="#15121c",
                       stroke_width=o * 1.8))
    return G(*hijos)


def _pelo_detras(p, psi):
    s = math.sin(psi)
    color = p.pelo[1]
    if "max" in p.accesorios:
        pts = [(-108, -36), (-70, -110), (0, -126), (76, -108), (110, -36), (118 - 20 * s, 70),
               (132 - 26 * s, 112), (80 - 30 * s, 122), (30, 100), (-40, 104), (-84 - 30 * s, 124),
               (-134 - 24 * s, 110), (-116 - 20 * s, 66)]
    elif "chloe" in p.accesorios:
        pts = [(-108, -36), (-70, -104), (0, -118), (76, -104), (110, -36), (112 - 20 * s, 40),
               (122 - 26 * s, 84), (76 - 30 * s, 76), (0, 66), (-76 - 30 * s, 80), (-124 - 24 * s, 86),
               (-112 - 20 * s, 34)]
    else:
        return _atras_base(p, psi)
    return N("path", d=suave(pts, tension=0.75), fill=oscuro(color, 0.14), stroke=TINTA, stroke_width=7,
             stroke_linejoin="round")


def _torso(esq, uid, o, luz):
    base = _torso_base(esq, uid, o, luz)
    p, ac = esq.p, esq.p.accesorios
    if not ("max" in ac or "chloe" in ac):
        return base
    extra = []
    camiseta = p.interior
    panel = [(188, -0.5), (176, 0), (188, 0.5), (110, 0.48), (10, 0.44), (-14, 0), (10, -0.44), (110, -0.48)]
    extra.append(rig._forma(esq, panel, camiseta, o))
    if "max" in ac:
        # el dibujo de la camiseta: una mariposa
        for lado in (-1, 1):
            extra.append(rig._forma(esq, [(128, lado * 0.02), (156, lado * 0.34), (130, lado * 0.36),
                                          (126, lado * 0.14), (104, lado * 0.24), (110, lado * 0.02)], "#3f8a86", o * 0.5))
        extra.append(rig._trazo(esq, [(146, 0), (110, 0)], TINTA, o * 0.8))
    else:
        # calavera estampada
        extra.append(rig._forma(esq, [(126, -0.36), (146, 0), (126, 0.36), (88, 0.3), (78, 0.16), (54, 0.14),
                                      (54, -0.14), (78, -0.16), (88, -0.3)], "#2b2c38", o * 0.5))
        for lado in (-1, 1):
            (x, y), v = rig._punto_torso(esq, 108, lado * 0.15, 1.04)
            extra.append(N("circle", cx=x, cy=y, r=9, fill="#e8e4da", opacity=v))
    for lado in (-1, 1):
        extra.append(rig._trazo(esq, [(194, lado * 0.62), (110, lado * 0.52), (-16, lado * 0.48)],
                                oscuro(p.color, 0.42) if "max" in ac else "#55566a", o * 1.5))
    if "cadena" in ac:
        extra.append(rig._trazo(esq, [(190, -0.32), (146, 0), (190, 0.32)], "#c9ccd8", 5))
    if "camara" in ac:
        for lado in (-1, 1):
            extra.append(rig._trazo(esq, [(188, lado * 0.62), (130, lado * 0.5), (90, lado * 0.42)], "#4a4656", 8))
        extra.append(rig._forma(esq, [(92, -0.56), (98, 0), (92, 0.56), (30, 0.54), (30, -0.54)], "#f1ede2", o))
        extra.append(rig._forma(esq, [(44, -0.54), (44, 0.54), (30, 0.54), (30, -0.54)], "#3a3844", o * 0.5))
        (x, y), v = rig._punto_torso(esq, 66, 0, 1.12)
        extra.append(N("circle", cx=x, cy=y, r=23, fill="#2b2d3a", stroke=TINTA, stroke_width=o, opacity=v))
        extra.append(N("circle", cx=x, cy=y, r=11, fill="#5ab0e0", opacity=v))
        for i, c in enumerate(("#e2574c", "#f0a23b", "#58b86a")):
            (x, y), v = rig._punto_torso(esq, 84 - 0 * i, -0.42 + 0.09 * i, 1.1)
            extra.append(N("circle", cx=x, cy=y, r=5, fill=c, opacity=v))
    return G(base, *extra)


def _brazo(esq, n, o, luz):
    base = _brazo_base(esq, n, o, luz)
    if "chloe" not in esq.p.accesorios or n != "a":
        return base
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    tinta = []
    for a, b, ini, fin, ancho in ((H_, C, 0.55, 0.96, 24), (C, M, 0.08, 0.74, 20)):
        p0, p1 = lerp(a, b, ini), lerp(a, b, fin)
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        largo = math.hypot(dx, dy) or 1
        nx, ny = -dy / largo * ancho * 0.6, dx / largo * ancho * 0.6
        d = f"M {f(p0[0])} {f(p0[1])}"
        for i in range(1, 7):
            q = lerp(p0, p1, i / 6)
            s = 1 if i % 2 else -1
            m_ = lerp(p0, p1, (i - 0.5) / 6)
            d += f" Q {f(m_[0] + nx * s)} {f(m_[1] + ny * s)} {f(q[0])} {f(q[1])}"
        tinta.append(N("path", d=d, fill="none", stroke="#245a6a", stroke_width=9, stroke_linecap="round"))
        for t, col in ((0.3, "#c0405a"), (0.7, "#245a6a")):
            q = lerp(p0, p1, t)
            tinta.append(N("circle", cx=q[0], cy=q[1], r=8.5, fill=col, opacity=0.95))
    return G(base, *tinta)


cara._accesorios = _accesorios
cara.pelo_detras = _pelo_detras
rig._torso = _torso
rig._brazo = _brazo


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def mueve(contenido, tiempos, valores, dur, curvas=LLEGA):
    return g(contenido, transforma("translate", tiempos, valores, dur, curvas))


def escala_en(x, y, contenido, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{transforma("scale", tiempos, valores, dur, curvas)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{contenido}</g></g></g>')


def vaiven(contenido, dx=5, dy=7, periodo=2.0, fase=0.0):
    return g(contenido, ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0"], periodo, fase))


def gira(x, y, contenido, periodo, sentido=1):
    """Giro continuo alrededor de (x, y)."""
    return (f'<g transform="translate({f(x)} {f(y)})"><g><animateTransform attributeName="transform" type="rotate" '
            f'from="0" to="{360 * sentido}" dur="{f(periodo)}s" repeatCount="indefinite"/>'
            f'<g transform="translate({f(-x)} {f(-y)})">{contenido}</g></g></g>')


def opac(contenido, tiempos, valores, dur):
    return f'<g opacity="{valores[0]}">{anima("opacity", tiempos, valores, dur)}{contenido}</g>'


def destello(t, color="#fff1c0", op=0.75, dur=0.4):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, ancho=0, fuente="Arial Black, Arial", extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    a = f' textLength="{ancho}" lengthAdjust="spacingAndGlyphs"' if ancho else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{fuente}" font-weight="900" '
            f'font-size="{tam}" fill="{color}"{b}{a}{extra}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def forma(d, fill, borde=8, op=1, extra=""):
    return p_(d, fill, borde, TINTA, op, extra)


def linea(d, color, ancho, op=1, extra=""):
    return p_(d, "none", ancho, color, op, extra)


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1, respira=False):
    """Personaje sin gesto: retratos, fotos y hojas."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    return en(x, y, escribir([rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)]), s)


def busto(p, cx, cy, alto, uid, expr="neutral", giro=0, pose=None, mirada=(0, 0)):
    """Personaje colocado por la cabeza: ojos en (cx, cy) y `alto` de coronilla a barbilla."""
    pose = pose or POSES["de_pie"]
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    s = alto / (e.marca("barbilla")[1] - e.marca("coronilla")[1])
    ex, ey = e.marca("ojos")
    return fijo(p, pose, cx - ex * s, cy - ey * s, s, uid, giro, expr, mirada)


def silueta_color(contenido, color, uid):
    v = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    matriz = " ".join(f"0 0 0 0 {c:.3f}" for c in v) + " 0 0 0 1 0"
    return (f'<defs><filter id="{uid}sil" x="-40%" y="-40%" width="180%" height="180%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{matriz}"/></filter></defs>'
            f'<g filter="url(#{uid}sil)">{contenido}</g>')


def brazo_suelto(x, y, ang, s, piel, manga, forma_="sujeta", espejo=1, largo=560):
    """Mano grande con su manga, en primer plano; `ang` hacia donde apuntan los dedos."""
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    atras = (x - ux * largo, y - uy * largo)
    m = escribir([union([(atras, 62 * s, (x - ux * 16 * s, y - uy * 16 * s), 34 * s)], manga, 9)])
    mano = escribir([G(manos.mano(forma_, (x, y), a, espejo, 2.5 * s, piel, 9, oscuro(piel, 0.2)))])
    return m + mano


# ---------------------------------------------------------------- cielo, mar, pueblo

def acuarela(uid, semilla, colores, y0, y1, n=14, op=0.34):
    """Manchas blandas de acuarela sobre el cielo."""
    rnd = random.Random(semilla)
    out = (f'<defs><filter id="{uid}acu" x="-50%" y="-80%" width="200%" height="260%">'
           f'<feTurbulence type="fractalNoise" baseFrequency="0.013" numOctaves="2" seed="{semilla}" result="n"/>'
           f'<feDisplacementMap in="SourceGraphic" in2="n" scale="80" xChannelSelector="R" yChannelSelector="G"/>'
           f'<feGaussianBlur stdDeviation="7"/></filter></defs>')
    for i in range(n):
        x, y = rnd.uniform(-60, W + 60), rnd.uniform(y0, y1)
        out += (f'<g filter="url(#{uid}acu)"><ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rnd.uniform(110, 290))}" '
                f'ry="{f(rnd.uniform(26, 78))}" fill="{colores[i % len(colores)]}" opacity="{op}"/></g>')
    return out


def cielo(uid, c1, c2, c3, hz):
    return grad(f"{uid}cielo", [(0, c1), (0.6, c2), (1, c3)]) + r_(X0, -200, X1 - X0, hz + 210, f"url(#{uid}cielo)")


def ocaso(uid, hz, sol=(720, 620), semilla=4):
    return (cielo(uid, "#4a4a8a", "#e8845a", "#ffd488", hz)
            + atm.brillo(uid + "sol", sol[0], sol[1], 340, 340, "#fff0b0", 0.95)
            + circ(sol[0], sol[1], 82, "#fff2c2")
            + acuarela(uid, semilla, ("#ffb07a", "#f27a7a", "#ffe0a0", "#a86aa8"), 160, hz - 200, 13, 0.4))


def mar(uid, hz, c1="#d97a6a", c2="#2f3a6a", brillos="#ffe2a0", semilla=5):
    rnd = random.Random(semilla)
    out = grad(f"{uid}mar", [(0, c1), (1, c2)]) + r_(X0, hz, X1 - X0, H - hz + 200, f"url(#{uid}mar)")
    for i in range(70):
        y = hz + 10 + rnd.random() ** 1.6 * (H - hz)
        x = rnd.uniform(X0, X1)
        largo = 20 + (y - hz) * 0.12
        out += (f'<g opacity="{f(rnd.uniform(0.3, 0.8))}">{linea(f"M {f(x)} {f(y)} h {f(largo)}", brillos, 4)}'
                f'{ciclo("translate", ["0 0", "26 0", "0 0"], rnd.uniform(1.8, 3.4), rnd.random())}</g>')
    return out


def pino(x, y, h, color, borde=0):
    d = f"M {f(x)} {f(y - h)}"
    for i, k in enumerate((0.72, 0.46, 0.2)):
        an = h * (0.14 + 0.07 * i)
        d += f" L {f(x + an)} {f(y - h * k)} L {f(x + an * 0.45)} {f(y - h * k)}"
    d += f" L {f(x + h * 0.33)} {f(y)} L {f(x - h * 0.33)} {f(y)}"
    for i, k in reversed(list(enumerate((0.72, 0.46, 0.2)))):
        an = h * (0.14 + 0.07 * i)
        d += f" L {f(x - an * 0.45)} {f(y - h * k)} L {f(x - an)} {f(y - h * k)}"
    return forma(d + " Z", color, borde)


def bosque(semilla, y, n, h, color, x0=X0, x1=X1):
    rnd = random.Random(semilla)
    return "".join(pino(x0 + (x1 - x0) * (i + rnd.random() * 0.6) / n, y + rnd.uniform(-12, 18),
                        h * rnd.uniform(0.7, 1.25), mezcla_(color, rnd)) for i in range(n))


def mezcla_(color, rnd):
    return oscuro(color, rnd.uniform(0, 0.18))


def casa(x, y, w, h, pared, techo, luz="#ffe08a", borde=6):
    out = r_(x - w / 2, y - h, w, h, pared, borde)
    out += forma(f"M {f(x - w * 0.62)} {f(y - h)} L {f(x)} {f(y - h - w * 0.42)} L {f(x + w * 0.62)} {f(y - h)} Z", techo, borde)
    for dx in (-0.27, 0.1):
        out += r_(x + w * dx, y - h * 0.68, w * 0.18, h * 0.26, luz, borde * 0.6)
    out += r_(x - w * 0.07, y - h * 0.34, w * 0.15, h * 0.34, oscuro(techo, 0.3), borde * 0.6)
    return out


def pueblo(y, semilla=8, s=1.0, apagado=0.0, luz="#ffe08a"):
    rnd = random.Random(semilla)
    paredes = ("#e8c9a0", "#b9d0c4", "#e59a86", "#f0e0bc", "#9fb6cc")
    techos = ("#8a4a4a", "#4a5a7a", "#6a3f56", "#7a5a3a")
    out = ""
    for fila, yy, k in ((0, y - 70 * s, 0.72), (1, y, 1.0)):
        x = -40 + fila * 60
        while x < W + 60:
            w = rnd.uniform(105, 160) * s * k
            pared, techo = rnd.choice(paredes), rnd.choice(techos)
            if apagado:
                pared, techo = oscuro(pared, apagado), oscuro(techo, apagado)
            out += casa(x, yy, w, rnd.uniform(70, 125) * s * k, pared, techo, luz, 5)
            x += w * rnd.uniform(1.18, 1.45)
    return out


def faro(x, y, s=1.0, luz=True, uid="faro", apagado=0.0):
    c1, c2 = oscuro("#f4efe4", apagado), oscuro("#c4464a", apagado)
    out = forma("M -62 0 L -40 -330 L 40 -330 L 62 0 Z", c1, 7)
    for y0, y1, a, b in ((-255, -185, 45, 50), (-110, -40, 54, 59)):
        out += forma(f"M {-a} {y0} L {a} {y0} L {b} {y1} L {-b} {y1} Z", c2, 4)
    out += (r_(-56, -346, 112, 18, "#34364a", 6) + r_(-32, -404, 64, 58, "#ffe9a0", 6)
            + forma("M -46 -404 Q 0 -470 46 -404 Z", c2, 6) + linea("M 0 -404 V -346", TINTA, 5)
            + r_(-13, -48, 26, 48, "#3a3044", 5, 12))
    if luz:
        out = (f'<g transform="translate(0 -375)"><g>'
               + ciclo("scale", ["1 1", "-1 1", "1 1"], 3.4)
               + f'<path d="M 0 -12 L 640 -96 L 640 90 L 0 12 Z" fill="#fff2b0" opacity="0.28"/></g></g>'
               + out + atm.brillo(uid + "fl", 0, -375, 110, 110, "#ffe9a0", 0.85))
    return en(x, y, out, s)


def acantilado(d_top, color="#6a4a52", cesped="#8a8a4a"):
    """Roca con un filo de hierba: `d_top` es el perfil superior (puntos)."""
    pts = " L ".join(f"{x} {y}" for x, y in d_top)
    cuerpo = forma(f"M {pts} L {d_top[-1][0]} {H + 200} L {d_top[0][0]} {H + 200} Z", color, 9)
    return cuerpo + linea(f"M {pts}", cesped, 30) + linea(f"M {pts}", TINTA, 6)


def cartel_pueblo(x, y, s=1.0, giro=0):
    out = (r_(-190, -10, 20, 260, "#5a3a28", 7) + r_(170, -10, 20, 260, "#5a3a28", 7)
           + r_(-240, -150, 480, 190, "#2f6a5a", 10, 18) + r_(-224, -134, 448, 158, "none", 0, 12)
           + texto(0, -86, "Bienvenidos a", 34, "#f4ecd2", fuente="Georgia, serif")
           + texto(0, -18, "ARCADIA BAY", 58, "#ffffff", 8, 390))
    return en(x, y, out, s, giro)


# ---------------------------------------------------------------- tormenta

def cielo_tormenta(uid, hz, semilla=9):
    rnd = random.Random(semilla)
    out = (cielo(uid, "#161c24", "#3e5650", "#9aa882", hz)
           + acuarela(uid, semilla, ("#1c2a2c", "#5f7a68", "#2a3a44", "#8a9a7a"), 80, hz - 250, 18, 0.55))
    for i in range(7):
        x, y = -80 + i * 190, 120 + rnd.uniform(-60, 60)
        nube = "".join(circ(x + dx, y + dy, rr, "#27333a") for dx, dy, rr in
                       ((0, 0, 110), (100, 24, 90), (-95, 34, 80), (40, -40, 78)))
        out += g(nube, ciclo("translate", ["0 0", f"{46 if i % 2 else -46} 8", "0 0"], 3.4, i * 0.4))
    return out


def tornado(uid, x, y0, y1, ancho_arriba, ancho_abajo, semilla=2, color="#4a5654"):
    """Embudo de bandas que ondulan y giran, con escombros dando vueltas."""
    rnd = random.Random(semilla)
    n = 17
    izq, der, bandas = [], [], ""
    for i in range(n):
        t = i / (n - 1)
        y = y0 + (y1 - y0) * t
        an = ancho_abajo + (ancho_arriba - ancho_abajo) * (1 - t) ** 1.7
        cx = x + math.sin(t * 5.2) * 40 * (1 - t * 0.3)
        izq.append((cx - an / 2, y))
        der.append((cx + an / 2, y))
    cuerpo = suave(izq + der[::-1], tension=0.8)
    for i in range(n):
        (a, y), (b, _) = izq[i], der[i]
        an = b - a
        col = claro(color, 0.18 if i % 2 else 0.02)
        d = f"M {f(a)} {f(y - 8)} Q {f((a + b) / 2)} {f(y + an * 0.2)} {f(b)} {f(y - 8)}"
        bandas += (f'<g>{ciclo("translate", ["-10 0", "12 0", "-10 0"], 0.9, i * 0.11)}'
                   f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(14 + an * 0.04)}" stroke-linecap="round" '
                   f'stroke-dasharray="{f(an * 0.5)} {f(an * 0.14)}"><animate attributeName="stroke-dashoffset" '
                   f'dur="{f(rnd.uniform(0.55, 0.9))}s" repeatCount="indefinite" values="0;{f(-an * 0.64)}"/></path></g>')
    out = (atm.brillo(uid + "tb", x, y0 + 40, ancho_arriba * 0.9, 190, "#1a2428", 0.95)
           + f'<path d="{cuerpo}" fill="{color}" stroke="{TINTA}" stroke-width="8"/>' + bandas)
    for i in range(20):
        t = rnd.random()
        k = int(t * (n - 1))
        (a, y), (b, _) = izq[k], der[k]
        a, b = a - 60, b + 60
        tam = rnd.uniform(10, 30)
        trozo = forma(f"M {f(-tam)} {f(-tam * .4)} L {f(tam * .8)} {f(-tam * .7)} L {f(tam)} {f(tam * .5)} L {f(-tam * .5)} {f(tam * .6)} Z",
                      rnd.choice(("#7a4a3a", "#b9a88a", "#3a3a44", "#8a5a4a")), 4)
        per = rnd.uniform(1.1, 2.1)
        out += en(0, y, g(gira(0, 0, trozo, per * 0.6), ciclo("translate", [f"{f(a)} 0", f"{f(b)} -24", f"{f(a)} 0"], per, rnd.random() * 2)))
    out += atm.humo(uid + "p", x + math.sin(5.2) * 28, y1, "#8a927e", 8, 150, 1.6, 1.8)
    return out


def rayo(x, y, semilla, t, dur):
    rnd = random.Random(semilla)
    d = f"M {x} {y}"
    for i in range(6):
        x += rnd.uniform(-46, 46)
        y += rnd.uniform(50, 90)
        d += f" L {f(x)} {f(y)}"
    cuerpo = linea(d, "#d8ffe8", 14, 0.5) + linea(d, "#ffffff", 5)
    return opac(cuerpo, [0, t, t + 0.04, t + 0.12, t + 0.18, t + 0.4], [0, 0, 1, 0.2, 1, 0], dur)


def escombros(semilla, n, y0, y1, velocidad=1.6):
    """Hojas, tablas y papeles que cruzan el cuadro con el viento."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        y, tam, per = rnd.uniform(y0, y1), rnd.uniform(8, 22), velocidad * rnd.uniform(0.7, 1.4)
        col = rnd.choice(("#c9a04a", "#8a5a3a", "#d8d2c0", "#5a6a3a"))
        hoja = forma(f"M {f(-tam)} 0 Q 0 {f(-tam * .8)} {f(tam)} 0 Q 0 {f(tam * .8)} {f(-tam)} 0 Z", col, 3)
        out += en(0, y, g(gira(0, 0, hoja, per * 0.4), ciclo("translate", [f"-120 0", f"{W + 120} {f(rnd.uniform(-160, 80))}"],
                                                            per, rnd.random() * per, "0 0 1 1")))
    return out


def nieve(semilla, n=80):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y, rad = rnd.uniform(-40, W + 40), rnd.uniform(-1200, H), rnd.uniform(4, 11)
        per = rnd.uniform(3.2, 5.5)
        out += (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="#ffffff" opacity="{f(rnd.uniform(0.6, 1))}">'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(per)}s" repeatCount="indefinite" '
                f'values="0 0;{f(rnd.uniform(-60, 60))} 600;0 1200"/></circle>')
    return out


# ---------------------------------------------------------------- mariposa, fotos, rebobinado

def mariposa(x, y, s, uid, periodo=0.5, giro=0):
    ala = (forma("M 6 -8 C 30 -96 126 -124 136 -68 C 142 -30 90 -2 10 4 Z", "#2a8cf0", 8)
           + forma("M 8 6 C 80 2 120 34 100 72 C 76 106 24 74 6 16 Z", "#1f6ad0", 8)
           + linea("M 14 -10 Q 66 -50 112 -76 M 14 12 Q 52 34 80 64", "#9fe0ff", 7)
           + circ(108, -64, 10, "#eafaff") + circ(86, 52, 8, "#eafaff"))
    bate = ciclo("scale", ["1 1", "0.34 1", "1 1"], periodo)
    cuerpo = (f"<g>{bate}{ala}</g><g transform=\"scale(-1 1)\"><g>{bate}{ala}</g></g>"
              + forma("M -9 -22 Q 0 -34 9 -22 L 7 44 Q 0 58 -7 44 Z", "#1a1a30", 4)
              + linea("M -4 -26 Q -16 -58 -34 -64 M 4 -26 Q 16 -58 34 -64", TINTA, 6))
    return en(x, y, atm.brillo(uid + "mp", 0, 0, 190, 170, "#6ac8ff", 0.55) + cuerpo, s, giro)


def polaroid(x, y, s, giro, foto, uid, pie=""):
    """Foto instantánea de 400 x 470; `foto` se dibuja en un cuadrado de -180..180."""
    cid = f"{uid}pl"
    out = (r_(-188, -214, 400, 470, "#05040f", 0, 10, op=0.28) + r_(-200, -230, 400, 470, "#f8f4e8", 8, 10)
           + f'<clipPath id="{cid}"><rect x="-176" y="-206" width="352" height="352"/></clipPath>'
           + f'<g clip-path="url(#{cid})"><g transform="translate(0 -30)">{foto}</g></g>'
           + r_(-176, -206, 352, 352, "none", 6))
    if pie:
        out += texto(0, 206, pie, 40, "#3a3048", fuente="Bradley Hand, Segoe Print, Comic Sans MS, cursive")
    return en(x, y, out, s, giro)


def foto_dos(uid, fondo="faro"):
    """Las dos juntas, dentro de una foto."""
    if fondo == "faro":
        bg = (cielo(uid + "fc", "#5a5a9a", "#e8845a", "#ffd488", 60) + r_(-200, 60, 400, 160, "#7a7a4a")
              + faro(100, 90, 0.42, False, uid))
    else:
        bg = r_(-200, -200, 400, 400, "#bfe4ea") + r_(-200, 80, 400, 130, "#8abf6a") + circ(110, -110, 44, "#ffe27a")
    a, b = (MAX_SIN_CAMARA, CHLOE) if fondo == "faro" else (MAX_NINA, CHLOE_NINA)
    return (bg + busto(a, -66, -16, 150, uid + "f1", SONRISA, 12, POSES["de_pie"].con(cabeza_ladeo=10))
            + busto(b, 70, -34, 156, uid + "f2", SONRISA if fondo != "faro" else PICARA, -12,
                    POSES["de_pie"].con(cabeza_ladeo=-9)))


def espiral(x, y, r1, color, ancho, vueltas=3.4, op=1):
    pts = []
    n = int(vueltas * 24)
    for i in range(n + 1):
        t = i / n
        a = t * vueltas * 2 * math.pi
        rr = 14 + r1 * t
        pts.append(f"{f(x + rr * math.cos(a))} {f(y + rr * math.sin(a))}")
    return linea("M " + " L ".join(pts), color, ancho, op)


def rebobinado(x, y, uid, dur, t0=0.0, radio=760):
    """La distorsión del tiempo: espirales que giran al revés y anillos que se cierran."""
    cuerpo = (gira(x, y, espiral(x, y, radio, "#ffffff", 9, 3.2, 0.42), 2.2, -1)
              + gira(x, y, espiral(x, y, radio * 0.86, "#7ae8ff", 16, 2.4, 0.34), 1.5, -1)
              + gira(x, y, espiral(x, y, radio * 0.7, "#ff7ac8", 12, 2.8, 0.3), 1.1, -1))
    for i in range(4):
        cuerpo += (f'<circle cx="{f(x)}" cy="{f(y)}" r="60" fill="none" stroke="#e8fbff" stroke-width="7" opacity="0">'
                   f'<animate attributeName="r" dur="1.2s" begin="{f(t0 + i * 0.3)}s" repeatCount="indefinite" '
                   f'calcMode="spline" keyTimes="0;1" keySplines="0.55 0 0.85 0.4" values="{radio};40"/>'
                   f'<animate attributeName="opacity" dur="1.2s" begin="{f(t0 + i * 0.3)}s" repeatCount="indefinite" '
                   f'values="0;0.8;0"/></circle>')
    return opac(cuerpo, [0, t0, t0 + 0.3], [0, 0, 1], dur) if t0 else cuerpo


def negativo(tiempos, valores, dur):
    """Invierte los colores de todo lo pintado debajo."""
    return (f'<rect width="{W}" height="{H}" fill="#ffffff" opacity="{valores[0]}" style="mix-blend-mode:difference">'
            f'{anima("opacity", tiempos, valores, dur)}</rect>')


def icono_rebobinar(x, y, s, dur, t=0.2):
    out = circ(0, 0, 76, "#1a1a36", 7, 0.86)
    for dx in (-22, 26):
        out += forma(f"M {dx + 20} -34 L {dx - 24} 0 L {dx + 20} 34 Z", "#ffffff", 5)
    pulso = g(out, ciclo("scale", ["1 1", "1.1 1.1", "1 1"], 0.7))
    return en(x, y, escala_en(0, 0, pulso, [0, t, t + 0.35], ["0 0", "0 0", "1 1"], dur), s)


def fogonazo(x, y, s):
    pts = []
    for i in range(18):
        a = i * math.pi / 9
        rr = (150 if i % 2 == 0 else 58) * (1.25 if i % 6 == 0 else 1)
        pts.append(f"{f(rr * math.cos(a))} {f(rr * math.sin(a))}")
    d = "M " + " L ".join(pts) + " Z"
    return en(x, y, forma(d, "#ffd23a", 9) + en(0, 0, forma(d, "#fff7d0", 0), 0.56) + circ(0, 0, 30, "#ffffff"), s)


# ---------------------------------------------------------------- interiores

def bano(uid, hz=900, tono="#9fc0bc"):
    """Baño del instituto: azulejos, puertas de cubículo, lavabos y espejo."""
    out = r_(X0, -200, X1 - X0, hz + 200, tono)
    for y in range(-120, hz, 74):
        out += linea(f"M {X0} {y} H {X1}", oscuro(tono, 0.22), 5)
    for i, y in enumerate(range(-120, hz, 74)):
        for x in range(X0 + (i % 2) * 60, X1, 120):
            out += linea(f"M {x} {y} v 74", oscuro(tono, 0.22), 5)
    out += r_(X0, hz - 330, X1 - X0, 44, "#3f6a78", 5)
    suelo = r_(X0, hz, X1 - X0, H - hz + 200, "#6a6a7e", 8)
    for x in range(-600, 1700, 170):
        suelo += linea(f"M {f(512 + (x - 512) * 0.55)} {hz} L {f(512 + (x - 512) * 2.1)} {H + 100}", "#4a4a60", 5)
    for y in (hz + 90, hz + 220, hz + 400):
        suelo += linea(f"M {X0} {y} H {X1}", "#4a4a60", 5)
    return out + suelo


def cubiculos(x0, n, y_suelo, an=190, alto=560, color="#4f7f86"):
    out = ""
    for i in range(n):
        x = x0 + i * an
        out += (r_(x, y_suelo - alto, an - 10, alto - 50, color, 8, 6) + r_(x + 18, y_suelo - alto + 30, an - 46, alto - 120, claro(color, 0.08), 4, 4)
                + circ(x + an - 40, y_suelo - alto * 0.48, 11, "#d8dce4", 4) + r_(x + 8, y_suelo - 52, 14, 52, "#c8ccd4", 4))
    return out


def lavabo(x, y, s=1.0):
    return en(x, y, r_(-130, -350, 260, 250, "#cfe8f4", 9, 10) + linea("M -100 -150 L -20 -320 M -40 -130 L 40 -300", "#ffffff", 14, 0.7)
              + forma("M -140 0 H 140 Q 126 90 0 92 Q -126 90 -140 0 Z", "#eef2f6", 9) + r_(-20, 90, 40, 150, "#dfe4ea", 7)
              + linea("M 0 0 V -50 H 34 V -30", "#a8b0bc", 16), s)


def aula(uid, hz=880):
    """Aula de fotografía: paredes cálidas, fotos colgadas con pinzas y ventanal al atardecer."""
    out = r_(X0, -200, X1 - X0, hz + 200, "#d9a878")
    out += (r_(600, 200, 420, 470, "#ffd488", 10) + atm.brillo(uid + "v", 790, 420, 420, 420, "#fff0b0", 0.75)
            + bosque(3, 668, 6, 150, "#8a6a4a", 610, 1010) + linea("M 810 200 V 670 M 600 430 H 1020", "#6a4a38", 16))
    rnd = random.Random(11)
    for fila, y in enumerate((330, 520, 705)):
        out += linea(f"M -40 {y - 80} Q 260 {y - 40} 560 {y - 80}", "#5a3a2a", 6)
        for i, x in enumerate((40, 180, 320, 460)):
            yy = y - 62 + rnd.uniform(-4, 16)
            cie = rnd.choice(("#8fd0ff", "#f2b07a", "#b9a0d8", "#9fd0b0"))
            foto = (r_(-52, -6, 104, 122, "#f8f4e8", 5) + r_(-42, 4, 84, 84, cie)
                    + forma("M -42 88 L -10 44 L 16 70 L 30 54 L 42 88 Z", oscuro(cie, 0.4), 0) + circ(20, 22, 10, "#fff2c2")
                    + r_(-7, -18, 14, 28, "#c8924a", 4))
            out += en(x, yy, foto, 1.0, rnd.uniform(-7, 7))
    out += r_(X0, hz, X1 - X0, H - hz + 200, "#8a5a40", 8)
    for x in range(-500, 1600, 190):
        out += linea(f"M {f(512 + (x - 512) * 0.6)} {hz} L {f(512 + (x - 512) * 2)} {H + 100}", "#6a4030", 5)
    return out


def cartel_desaparecida(x, y, s, uid, giro=0):
    cid = f"{uid}des"
    out = (r_(-188, -250, 400, 540, "#05040f", 0, 8, op=0.3) + r_(-200, -266, 400, 540, "#f6efdc", 8, 8)
           + texto(0, -200, "DESAPARECIDA", 46, "#c0303a", ancho=360)
           + f'<clipPath id="{cid}"><rect x="-150" y="-172" width="300" height="300"/></clipPath>'
           + f'<g clip-path="url(#{cid})">' + r_(-150, -172, 300, 300, "#f0b890")
           + busto(RACHEL, 0, -20, 190, uid + "ra", SONRISA, -10, POSES["de_pie"].con(cabeza_ladeo=8)) + "</g>"
           + r_(-150, -172, 300, 300, "none", 6)
           + texto(0, 192, "RACHEL AMBER", 44, "#1c1830", ancho=340)
           + linea("M -130 222 H 130 M -96 246 H 96", "#8a8274", 8)
           + r_(-40, -288, 80, 36, "#e8d8a0", 0, 2, op=0.85))
    return en(x, y, out, s, giro)


def carpeta_roja(x, y, s, giro, uid):
    out = (forma("M -190 -110 H -60 L -36 -140 H 190 V 120 H -190 Z", "#a8222e", 9)
           + r_(-176, -96, 352, 228, "#d8343c", 8, 8)
           + r_(-110, -40, 220, 84, "#f4ecd8", 6, 4) + texto(0, 18, "ALUMNAS", 40, "#3a1a20", ancho=190)
           + linea("M 130 -96 V 132", "#f0d06a", 12))
    return en(x, y, out, s, giro)


def camara_foto(x, y, s, giro=0, ranura=""):
    out = (r_(-96, -70, 192, 140, "#f1ede2", 9, 22) + r_(-96, 30, 192, 40, "#3a3844", 6, 8)
           + circ(0, -4, 48, "#2b2d3a", 8) + circ(0, -4, 27, "#5ab0e0", 4) + circ(-9, -13, 9, "#ffffff")
           + r_(46, -58, 36, 26, "#cfd8e8", 5, 5) + r_(-80, -58, 40, 18, "#2b2d3a", 4, 4)
           + "".join(r_(-80 + i * 11, 40, 11, 20, c) for i, c in enumerate(("#e2574c", "#f0a23b", "#f0d23b", "#58b86a", "#3f86c8"))))
    return en(x, y, ranura + out, s, giro)


def pistola_temblorosa(contenido):
    return g(contenido, ciclo("translate", ["0 0", "5 -4", "-4 3", "3 4", "0 0"], 0.34))


# ================================================================ planos

def S001():
    """Gancho: Max alza la mano a cámara y el tiempo se enrolla a su alrededor."""
    uid, dur = "S001", DUR["S001"]
    fondo = (cielo(uid + "c", "#2a2458", "#b8587a", "#ffc47a", 1500)
             + acuarela(uid, 6, ("#ffb07a", "#7a5ab8", "#ffe0a0"), 100, 1300, 16, 0.42))
    medio = rebobinado(560, 800, uid, dur)
    rnd = random.Random(4)
    for i, (x, y, gi) in enumerate(((150, 520, -18), (880, 480, 22), (110, 1010, 14), (900, 1080, -20))):
        cont = (cielo(f"{uid}m{i}", "#6a6aa8", "#e8845a", "#ffd488", 60) + bosque(i, 130, 5, 130, "#3a3a44", -200, 200))
        foto = polaroid(0, 0, 0.4, gi, cont, f"{uid}p{i}")
        medio += en(x, y, mueve(gira(0, 0, foto, 9 + i, -1), [0, 0.9, dur],
                                [f"{f((x - 512) * 0.5)} {f((y - 800) * 0.5)}", "0 0", f"{f((512 - x) * 0.1)} {f((800 - y) * 0.1)}"], dur))
    base = POSES["de_pie"].con(brazo_b=((20, 20), (8, 60)), mano_b="abierta", cabeza_baja=6)
    alza = base.con(brazo_b=((56, 44), (34, 150)), cabeza_baja=2, cabeza_ladeo=-6)
    mx = Actor(MAX, base, Vista(giro=8), "determinacion", (0.1, 0), borde="#7ae8ff", luz=1, parpadeos=(2.2,),
               claves=[(0.05, {}), (0.6, {"pose": alza})])
    enc = Encuadre(430, 1900, 2.25)
    mx_ref = Actor(MAX, alza, Vista(giro=8)).esqueleto()
    hx, hy = enc.punto(mx_ref.marca("mano_b"))
    aura = opac(atm.brillo(uid + "mano", hx, hy - 60, 190, 190, "#aef4ff", 0.9) + gira(hx, hy - 60, espiral(hx, hy - 60, 150, "#ffffff", 7, 2.4), 0.8, -1),
                [0, 0.35, 0.7], [0, 0, 1], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(mx, enc)], delante=aura,
                 atmosfera=negativo([0, 0.62, 0.7, 0.92], [0, 0, 0.85, 0], dur) + atm.polvo(1, 36, "#e8fbff", 250, 1300, 0.9),
                 rotulos=[icono_rebobinar(512, 310, 1.0, dur, 0.35)], vineta=0.6, foco=(470, 800), t_foto=1.9)


def S002():
    """Detalle: las dos fotos que tiene que elegir, Chloe o el pueblo."""
    uid, dur = "S002", DUR["S002"]
    fondo = (grad(uid + "w", [(0, "#4a2c30"), (1, "#8a5a40")]) + r_(X0, -200, X1 - X0, H + 400, f"url(#{uid}w)")
             + "".join(linea(f"M {X0} {y} H {X1}", "#3a2024", 7) for y in range(130, 1600, 190))
             + atm.brillo(uid + "l", 512, 620, 620, 620, "#ffd488", 0.45))
    chloe = (r_(-200, -200, 400, 400, "#7ab0d8") + circ(0, -40, 190, "#a8d0ea")
             + busto(CHLOE, 0, -18, 224, uid + "ch", PICARA, -10, POSES["de_pie"].con(cabeza_ladeo=-7)))
    villa = (cielo(uid + "v", "#5a5a9a", "#e8845a", "#ffd488", 50) + circ(-70, -60, 44, "#fff2c2")
             + mar(uid + "vm", 40) + en(-256 * 0.6, 0, pueblo(170, 3, 0.62), 0.6)
             + acantilado([(60, 70), (130, 40), (210, 56)]) + faro(130, 46, 0.36, False, uid))
    a = mueve(polaroid(300, 680, 0.95, -8, chloe, uid + "a", "ella"), [0, 0.5, dur], ["-520 60", "0 0", "0 -26"], dur)
    b = mueve(polaroid(722, 750, 0.95, 8, villa, uid + "b", "el pueblo"), [0, 0.15, 0.7, dur], ["520 -40", "520 -40", "0 0", "0 22"], dur)
    manos_ = (mueve(brazo_suelto(160, 955, -62, 0.8, MAX.piel, MAX.color, "sujeta", 1), [0, 0.5, dur], ["-520 60", "0 0", "0 -26"], dur)
              + mueve(brazo_suelto(872, 1015, -118, 0.8, MAX.piel, MAX.color, "sujeta", -1), [0, 0.15, 0.7, dur], ["520 -40", "520 -40", "0 0", "0 22"], dur))
    duda = escala_en(512, 380, g(texto(512, 420, "¿?", 130, "#ffe27a", 20), ciclo("translate", ["0 0", "0 -16", "0 0"], 1.1)),
                     [0, 0.9, 1.25], ["0 0", "0 0", "1 1"], dur)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(a + b + manos_ + duda, None)],
                 atmosfera=atm.polvo(2, 30, "#ffe9b0", 250, 1250, 0.8), vineta=0.68, foco=(512, 700), t_foto=2.2)


def S003():
    """General: Max llega andando a Arcadia Bay al atardecer."""
    uid, dur = "S003", DUR["S003"]
    fondo = ocaso(uid + "o", 800, (270, 600), 12) + mar(uid + "m", 790)
    medio = (acantilado([(560, 850), (690, 690), (790, 650), (1180, 690)], "#7a4a5a", "#7a7a42") + faro(850, 660, 0.66, True, uid)
             + bosque(5, 720, 7, 130, "#3f4a3a", 880, 1180) + pueblo(910, 14, 0.9)
             + r_(X0, 905, X1 - X0, 800, "#7a7048", 8)
             + forma("M 400 910 L 560 910 L 900 1700 L 80 1700 Z", "#5a5466", 7)
             + linea("M 482 940 L 488 1010 M 492 1070 L 500 1180 M 506 1260 L 520 1420", "#ffe27a", 12)
             + bosque(8, 1010, 3, 420, "#2f4438", -100, 180) + bosque(9, 990, 2, 340, "#2f4438", 890, 1120)
             + cartel_pueblo(752, 940, 0.66, 3))
    anda_a = POSES["caminar"].con(torso=2, cabeza_giro=14)
    anda_b = anda_a.con(pierna_a=anda_a.pierna_b, pierna_b=anda_a.pierna_a, brazo_a=anda_a.brazo_b, brazo_b=anda_a.brazo_a)
    mira = anda_a.con(pierna_a=((5, 0), (2, 0)), pierna_b=((5, 0), (2, 0)), brazo_a=((10, 0), (6, 6)),
                      brazo_b=((10, 0), (6, 6)), cabeza_giro=-22, cabeza_baja=-8)
    mx = Actor(MAX, anda_a, Vista(giro=14), SONRISA, borde="#ffc870", luz=-1,
               claves=[(0.4, {"pose": anda_b}), (0.8, {"pose": anda_a}), (1.2, {"pose": anda_b}),
                       (1.7, {"pose": mira, "mirada": (-0.4, -0.4)})])
    enc = encuadrar("general", mx.esqueleto(), 370, 0.82, 160)
    ma = math.radians(0)
    maleta = en(0, 0, "")
    entra = transforma("translate", [0, 1.7], ["-80 -20", "0 0"], dur, SUAVE)
    gaviotas = "".join(g(linea(f"M {x - 24} {y} q 12 -14 24 0 q 12 -14 24 0", TINTA, 6),
                         ciclo("translate", ["0 0", "60 -20", "0 0"], 3.2, x / 300)) for x, y in ((500, 470), (600, 420), (430, 540)))
    return Plano(uid, dur, esc.Capas(fondo, medio + gaviotas, ""), actores=[(mx, enc, entra)],
                 atmosfera=atm.polvo(3, 34, "#ffe9a0", 300, 1350, 0.8),
                 rotulos=[rotulo("MAX CAULFIELD", 310, 72, t=0.3)], vineta=0.5, foco=(470, 800), t_foto=2.4)


def S004():
    """Medio: Max dispara su cámara instantánea en el aula de fotografía y sale la foto."""
    uid, dur = "S004", DUR["S004"]
    medio = aula(uid, 930)
    pose = POSES["de_pie"].con(brazo_a=((20, 30), (50, 130)), brazo_b=((20, 30), (50, 130)), mano_a="sujeta",
                               mano_b="sujeta", cabeza_ladeo=6)
    asoma = pose.con(cabeza_ladeo=17, cabeza_giro=6, brazo_a=((30, 30), (60, 126)), brazo_b=((12, 30), (38, 130)))
    mx = Actor(MAX_SIN_CAMARA, pose, Vista(giro=-8), "neutral", (0, 0), borde="#ffd488", luz=1, parpadeos=(2.0,),
               claves=[(0.9, {}), (1.5, {"pose": asoma, "expresion": SONRISA})])
    enc = encuadrar("medio", mx.esqueleto(), 480, 0.96, 130)

    def centro(p):
        e = Actor(MAX_SIN_CAMARA, p, Vista(giro=-8)).esqueleto()
        a, b = enc.punto(e.marca("mano_a")), enc.punto(e.marca("mano_b"))
        return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 36)

    (ax, ay), (bx, by) = centro(pose), centro(asoma)
    contenido = r_(-200, -200, 400, 400, "#ffd488") + busto(MAX_SIN_CAMARA, 0, -10, 200, uid + "sf", SONRISA, 14)
    sale = polaroid(0, 0, 0.45, 0, opac(contenido, [0, 1.5, 2.3], [0, 0, 1], dur), uid + "pl")
    ranura = mueve(sale, [0, 0.72, 1.4], ["0 40", "0 40", "0 190"], dur, SUAVE)
    cam = mueve(camara_foto(bx, by, 1.05, -4, en(0, 0, ranura)), [0, 0.9, 1.5], [f"{f(ax - bx)} {f(ay - by)}"] * 2 + ["0 0"], dur, SUAVE)
    flash = atm.brillo(uid + "fl", ax + 66, ay - 46, 320, 320, "#ffffff", 1.0)
    return Plano(uid, dur, esc.Capas("", medio, ""), actores=[(mx, enc), (cam, None)],
                 delante=opac(flash, [0, 0.3, 0.36, 0.75], [0, 0, 1, 0], dur),
                 atmosfera=destello(0.32, "#ffffff", 0.8, 0.45) + atm.polvo(4, 30, "#ffe9b0", 250, 1300, 0.7),
                 vineta=0.52, foco=(480, 700), t_foto=2.2)


def _bano_escena(uid, hz=880):
    return bano(uid, hz) + cubiculos(560, 3, hz + 40) + lavabo(210, hz - 120, 0.9)


def S005():
    """Sobre el hombro: Max, escondida, ve a Nathan apuntar a una chica; fogonazo que se congela."""
    uid, dur = "S005", DUR["S005"]
    medio = _bano_escena(uid, 900)
    tiro = min(3.7, dur - 1.0)
    pose = POSES["apuntar"].con(brazo_b=((6, 66), (-8, 92)))
    nathan = Actor(NATHAN, pose, Vista(giro=-62), "furia", (-0.6, 0), parpadeos=(), borde="#bfe8ff", luz=1,
                   claves=[(1.2, {}), (1.6, {"expresion": "miedo"}), (2.6, {"expresion": "furia"})])
    enc_n = Encuadre(760, 1220, 0.99)
    e = Actor(NATHAN, pose, Vista(giro=-62)).esqueleto()
    gx, gy = enc_n.punto(e.marca("mano_b"))
    ella = silueta_color(fijo(CHLOE.con(accesorios=()), POSES["suplicar"], 0, 0, 0.9, uid + "ch", 62), "#1c2038", uid)
    ella = en(478, 1180, mueve(ella, [0, 0.9, 1.6], ["40 0", "40 0", "-16 0"], dur, SUAVE))
    mx = Actor(MAX_SIN_CAMARA, POSES["de_pie"].con(cabeza_giro=10), Vista(giro=162), "miedo", penumbra=0.18,
               respira=True, borde="#9fd8ff", luz=1)
    enc_m = Encuadre(185, 2070, 1.95)
    puerta = r_(-140, -200, 262, 1900, "#2f545c", 10) + r_(92, -200, 18, 1900, "#4f7f86", 6)
    bala = opac(fogonazo(gx - 104, gy - 12, 0.62), [0, tiro, tiro + 0.06], [0, 0, 1], dur)
    bala = g(bala, "")
    mari = mueve(mariposa(0, 0, 0.42, uid, 0.42, -12),
                 [0, 1.3, 2.5, tiro, dur], ["900 640", "560 520", "430 640", "530 560", "530 560"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas("", medio, ""), actores=[(ella, None), (pistola_temblorosa(""), None),
                 (nathan, enc_n, ciclo("translate", ["0 0", "4 -3", "-3 2", "0 0"], 0.3)), (mari, None), (bala, None), (mx, enc_m)],
                 delante=puerta + "".join(linea(f"M {x} 760 q {dx} 130 {dx * 2} 250", claro(MAX.pelo[1], 0.2), 9, 0.7)
                                        for x, dx in ((150, -18), (200, -2), (250, 16))),
                 atmosfera=destello(tiro, "#ffffff", 0.9, 0.5) + atm.polvo(5, 24, "#d8f0ff", 250, 1200, 0.6),
                 vineta=0.72, foco=(560, 720), t_foto=tiro + 0.6)


def S006():
    """Contrapicado: Max extiende la mano y el mundo se invierte."""
    uid, dur = "S006", DUR["S006"]
    medio = bano(uid, 1080) + cubiculos(-60, 2, 1120) + cubiculos(700, 2, 1120)
    base = POSES["decidido"].con(brazo_b=((14, 10), (8, 30)), mano_b="abierta", torso=2)
    alza = base.con(brazo_b=((52, 62), (30, 122)), torso=8, cabeza_baja=8, cabeza_ladeo=-5)
    mx = Actor(MAX, base.con(), Vista(giro=14, picado=-13), "miedo", (0.4, 0), borde="#7ae8ff", luz=1, parpadeos=(),
               claves=[(0.1, {}), (0.62, {"pose": alza, "expresion": "determinacion"})])
    enc = Encuadre(420, 1630, 1.5)
    e = Actor(MAX, alza, Vista(giro=14, picado=-13)).esqueleto()
    hx, hy = enc.punto(e.marca("mano_b"))
    hy -= 40
    onda = rebobinado(hx, hy, uid, dur, 0.55, 900)
    mano_luz = opac(atm.brillo(uid + "h", hx, hy, 200, 200, "#c8faff", 0.95), [0, 0.4, 0.75], [0, 0, 1], dur)
    mari = mueve(mariposa(0, 0, 0.34, uid, 0.9, 18), [0, 0.6, dur], ["130 640", "170 600", "240 780"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas("", medio, ""), actores=[(mx, enc), (mari, None)], delante=mano_luz + onda,
                 atmosfera=negativo([0, 0.68, 0.8, 1.5, 1.8], [0, 0, 1, 1, 0.0], dur) + destello(0.66, "#e8fbff", 0.6, 0.35),
                 vineta=0.55, foco=(560, 640), t_foto=2.2)


def S007():
    """Detalle: la bala vuelve al cañón, el fogonazo se encoge y la mariposa vuela hacia atrás."""
    uid, dur = "S007", DUR["S007"]
    fondo = (bano(uid, 1180, "#7aa0b8") + atm.brillo(uid + "c", 460, 760, 560, 560, "#c8f4ff", 0.5))
    fondo = fondo + rebobinado(520, 720, uid, dur, 0.0, 720)
    mano = brazo_suelto(770, 800, 180, 0.86, NATHAN.piel, NATHAN.color, "pistola", -1, 520)
    mano = pistola_temblorosa(mano)
    mano = mueve(mano, [0, 0.4, 1.9, 2.5], ["-20 -34", "-20 -34", "0 0", "50 46"], dur, SUAVE)
    boca = (515, 724)
    bala = forma("M -30 -17 H 16 Q 46 0 16 17 H -30 Z", "#f0c23b", 7)
    estela = "".join(linea(f"M 44 {y} h {l}", "#eafaff", 8, 0.8) for y, l in ((-18, 90), (0, 150), (18, 70)))
    vuelo = mueve(en(0, 0, estela + bala), [0, 0.2, 1.6], [f"130 {boca[1] - 60}", f"130 {boca[1] - 60}", f"{boca[0]} {boca[1]}"],
                  dur, "0.6 0 0.9 0.6")
    vuelo = opac(vuelo, [0, 1.55, 1.7], [1, 1, 0], dur)
    flash = escala_en(boca[0] - 60, boca[1], fogonazo(boca[0] - 60, boca[1], 1.05), [0, 0.6, 1.9], ["1.15 1.15", "1 1", "0 0"], dur, SUAVE)
    humo = opac(atm.humo(uid + "h", boca[0] - 40, boca[1] - 20, "#dfe6f0", 6, 200, 1.4, 0.8), [0, 1.4, 2.1], [1, 1, 0], dur)
    mari = mueve(mariposa(0, 0, 0.72, uid, 0.36, 10), [0, 1.2, dur], ["860 520", "650 500", "230 470"], dur, SUAVE)
    trozos = ""
    rnd = random.Random(7)
    for i in range(18):
        x, y = rnd.uniform(100, 920), rnd.uniform(880, 1180)
        d = forma(f"M -14 -8 L 16 -12 L 4 16 Z", "#e8fbff", 4)
        trozos += en(512 - 60, 724, mueve(d, [0, 0.3, 2.0 + rnd.random() * 0.4], [f"{f(x - 452)} {f(y - 724)}"] * 2 + ["0 0"], dur, SUAVE))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(trozos + mano + humo + flash + vuelo + mari, None)],
                 atmosfera=negativo([0, 0.05, 0.3], [0.9, 0.9, 0], dur),
                 rotulos=[icono_rebobinar(512, 300, 0.95, dur, 0.1)], vineta=0.58, foco=(500, 720), t_foto=1.0)


def S008():
    """Primer plano: la chica es Chloe, de brazos tatuados y media sonrisa."""
    uid, dur = "S008", DUR["S008"]
    fondo = (cielo(uid + "c", "#1a2a5a", "#2e6ab0", "#9fd4e8", 1500)
             + acuarela(uid, 21, ("#4aa0e0", "#a870c8", "#bfeaff"), 100, 1300, 16, 0.45)
             + atm.brillo(uid + "h", 512, 640, 520, 560, "#d8f4ff", 0.55))
    medio = "".join(mueve(mariposa(0, 0, 0.3, uid + str(i), 0.45 + i * 0.07, gi), [0, dur], [f"{x} {y}", f"{x + dx} {y - 120}"], dur, SUAVE)
                    for i, (x, y, dx, gi) in enumerate(((160, 640, 50, -20), (880, 860, -40, 16))))
    base = POSES["de_pie"].con(brazo_a=((10, 8), (6, 14)), brazo_b=((10, 8), (6, 10)), cabeza_ladeo=2)
    posa = base.con(brazo_a=((48, 34), (-18, 146)), mano_a="puno", cabeza_ladeo=-9, cabeza_baja=4, ladeo=-3)
    ch = Actor(CHLOE, base, Vista(giro=-12), "neutral", (0.2, 0), borde="#8fe0ff", luz=1, parpadeos=(3.0,),
               claves=[(0.15, {}), (0.75, {"pose": posa, "expresion": PICARA, "mirada": (0, 0)})])
    enc = encuadrar("medio", ch.esqueleto(), 540, 1.12, 130)
    entra = transforma("translate", [0, 0.5], ["0 90", "0 0"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(ch, enc, entra)],
                 atmosfera=atm.polvo(8, 30, "#e8fbff", 250, 1300, 0.8),
                 rotulos=[rotulo("CHLOE PRICE", 300, 72, caja="#2e86e0", t=0.35)], vineta=0.55, foco=(540, 650), t_foto=2.0)


def S009():
    """Picado: la vieja foto de las dos niñas y las hojas de cinco años que se arrancan."""
    uid, dur = "S009", DUR["S009"]
    fondo = (r_(X0, -200, X1 - X0, H + 400, "#9a6a4a")
             + "".join(linea(f"M {X0} {y} q 500 {30 if y % 3 else -30} {X1 - X0} 0", "#7a4a34", 6) for y in range(60, 1600, 130))
             + atm.brillo(uid + "l", 420, 640, 700, 700, "#ffe0a0", 0.55))
    foto = polaroid(512, 680, 1.36, -5, foto_dos(uid + "n", "nina"), uid, "Max y Chloe")
    foto = escala_en(512, 680, foto, [0, 0.6, dur], ["1.14 1.14", "1 1", "1.05 1.05"], dur, SUAVE)
    hojas = ""
    for i, anio in enumerate((2012, 2011, 2010, 2009, 2008)):
        h = (r_(-80, -74, 160, 148, "#f8f4e8", 7, 8) + r_(-80, -74, 160, 44, "#c4464a", 6, 8)
             + texto(0, 40, str(anio + 0), 46, "#2b2440"))
        t = 0.2 + (4 - i) * 0.3
        suelta = mueve(g(h, transforma("rotate", [0, t, t + 0.6], [0, 0, 70 if i % 2 else -70], dur, "0.55 0 0.85 0.4")),
                       [0, t, t + 0.6], ["0 0", "0 0", f"{420 if i % 2 else -760} {-160 + i * 30}"], dur, "0.55 0 0.85 0.4")
        hojas += en(810 - i * 3, 1150 - i * 4, suelta, 0.84, 5 - i * 2)
    pegatina = forma("M 0 -44 L 13 -13 L 46 -10 L 20 12 L 29 45 L 0 26 L -29 45 L -20 12 L -46 -10 L -13 -13 Z", "#f0c23b", 7)
    pegatinas = en(170, 1120, vaiven(pegatina, 0, 8, 1.6), 1.0, -12) + en(880, 520, vaiven(pegatina, 0, 8, 1.9), 0.7, 14)
    return Plano(uid, dur, esc.Capas(fondo, pegatinas, ""), actores=[(foto + hojas, None)],
                 atmosfera=atm.polvo(9, 34, "#ffe9b0", 250, 1300, 0.8),
                 vineta=0.66, foco=(512, 700), t_foto=1.9)


def S010():
    """Americano: Max y Chloe de noche, con linterna, ante los carteles de Rachel."""
    uid, dur = "S010", DUR["S010"]
    fondo = (cielo(uid + "c", "#0c1236", "#2a2f66", "#6a4a80", 1000) + atm.brillo(uid + "lu", 140, 360, 150, 150, "#cfd9ff", 0.6)
             + circ(140, 360, 50, "#f3f1dc") + bosque(31, 940, 11, 420, "#1a2440") + r_(X0, 930, X1 - X0, 800, "#242848", 8))
    tablon = r_(250, 360, 524, 660, "#8a6a48", 10, 10) + r_(280, 1020, 36, 500, "#5a3a28", 8) + r_(708, 1020, 36, 500, "#5a3a28", 8)
    tablon += en(330, 480, r_(-60, -70, 120, 150, "#dfd8c0", 6) + linea("M -40 -30 H 40 M -40 0 H 40 M -40 30 H 20", "#8a8274", 7), 1, -12)
    cart = cartel_desaparecida(520, 620, 0.92, uid, 2)
    cart = escala_en(520, 620, cart, [0, 0.55, dur], ["0.9 0.9", "1 1", "1.04 1.04"], dur, SUAVE)
    hilo = (f'<path d="M 330 390 L 520 385 L 735 920" fill="none" stroke="#e2303a" stroke-width="7" stroke-dasharray="700">'
            f'{anima("stroke-dashoffset", [0, 1.0, 2.2], [700, 700, 0], dur)}</path>' + circ(330, 390, 14, "#e2303a", 4) + circ(735, 920, 14, "#e2303a", 4))
    medio = tablon + cart + hilo
    p_max = POSES["de_pie"].con(brazo_b=((16, 40), (-14, 92)), mano_b="sujeta", cabeza_giro=16)
    mx = Actor(MAX_SIN_CAMARA, p_max, Vista(giro=28), "determinacion", (0.6, 0), borde="#ffe9a0", luz=1, fase=0.4,
               claves=[(1.6, {}), (2.4, {"expresion": "sorpresa", "pose": p_max.con(cabeza_giro=24, cabeza_baja=-5)})])
    p_ch = POSES["de_pie"].con(brazo_b=((12, 10), (8, 20)), brazo_a=((8, 6), (6, 8)), cabeza_baja=4, cabeza_giro=-10)
    ch = Actor(CHLOE, p_ch, Vista(giro=-30), PENA, (-0.6, 0), borde="#9fc8ff", luz=-1, parpadeos=(0.9, 1.9),
               claves=[(2.2, {}), (3.0, {"pose": p_ch.con(brazo_a=((30, 40), (-30, 96)), cabeza_baja=12), "expresion": "tristeza"})])
    enc_m = Encuadre(232, 1550, 1.1)
    enc_c = Encuadre(805, 1545, 1.1)
    e = mx.esqueleto()
    lx, ly = enc_m.punto(e.marca("mano_b"))
    haz = (f'<g><path d="M {f(lx + 20)} {f(ly - 12)} L 660 500 L 720 830 Z" fill="#fff2b0" opacity="0.28"/>'
           f'{ciclo("translate", ["0 0", "0 -14", "0 0"], 1.8)}</g>')
    linterna = en(lx + 14, ly - 6, r_(-34, -20, 60, 40, "#3a3c4e", 7, 8) + r_(20, -28, 26, 56, "#c8ccd8", 6, 6), 1.0, -28)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(mx, enc_m), (ch, enc_c), (haz + linterna, None)],
                 atmosfera=atm.polvo(10, 26, "#fff2b0", 300, 1200, 0.7) + atm.niebla(uid, 10, 1230, "#8a8ac8", 0.4, 5),
                 vineta=0.66, foco=(512, 700), t_foto=3.1)


def S011():
    """Contrapicado sobre el hombro: el profesor Jefferson sonríe en su cuarto oscuro."""
    uid, dur = "S011", DUR["S011"]
    fondo = r_(X0, -200, X1 - X0, H + 400, "#2a0f1c") + atm.brillo(uid + "r", 640, 430, 620, 620, "#e2303a", 0.75, parpadeo=3.0)
    medio = linea("M -40 470 Q 300 520 1080 440", "#14060c", 8)
    for i, x in enumerate((100, 250, 400, 860, 1000)):
        y = 490 + (8 if i % 2 else 0)
        medio += g(en(x, y, r_(-52, 0, 104, 128, "#e8c8c0", 6) + r_(-40, 12, 80, 80, "#7a2a36") + r_(-7, -12, 14, 26, "#c8924a", 4), 1, -5 + i * 3),
                   ciclo("translate", ["0 0", "5 0", "0 0"], 2.4, i * 0.3))
    sombra = silueta_color(fijo(JEFFERSON, POSES["de_pie"], 800, 1700, 2.1, uid + "so"), "#12040a", uid + "so")
    medio += opac(mueve(sombra, [0, dur], ["40 40", "-20 -10"], dur, SUAVE), [0, 0.2, 1.2], [0, 0, 0.75], dur)
    base = POSES["de_pie"].con(brazo_b=((20, 26), (-20, 100)), mano_b="sujeta", cabeza_baja=12)
    sube = base.con(brazo_b=((34, 34), (-26, 128)), cabeza_baja=2, cabeza_ladeo=-7)
    jf = Actor(JEFFERSON, base, Vista(giro=-14, picado=-10), "neutral", (-0.3, 0.2), borde="#ff5a5a", luz=1, parpadeos=(2.6,),
               claves=[(0.5, {}), (1.4, {"pose": sube, "expresion": FALSA, "mirada": (-0.5, 0.3)})])
    enc = encuadrar("medio", jf.esqueleto(), 610, 1.03, 150)
    e = Actor(JEFFERSON, sube, Vista(giro=-14, picado=-10)).esqueleto()
    cx, cy = enc.punto(e.marca("mano_b"))
    e0 = Actor(JEFFERSON, base, Vista(giro=-14, picado=-10)).esqueleto()
    c0x, c0y = enc.punto(e0.marca("mano_b"))
    cam = mueve(camara_foto(cx + 20, cy - 56, 0.9, -8), [0, 0.5, 1.4], [f"{f(c0x - cx)} {f(c0y - cy)}"] * 2 + ["0 0"], dur, SUAVE)
    mx = Actor(MAX_SIN_CAMARA, POSES["de_pie"], Vista(giro=150), "miedo", penumbra=0.2, borde="#ff5a5a", luz=1)
    enc_m = Encuadre(140, 2060, 1.8)
    carp = mueve(carpeta_roja(360, 1150, 0.9, -12, uid), [0, 1.8, 2.5], ["0 380", "0 380", "0 0"], dur)
    reflejo = opac(linea("M 540 560 l 30 -22 M 680 552 l 30 -22", "#ffffff", 9), [0, 2.6, 2.75, 3.1], [0, 0, 1, 0], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(jf, enc), (cam, None), (mx, enc_m), (carp, None)],
                 atmosfera=destello(2.9, "#ffffff", 0.75, 0.4) + atm.polvo(11, 22, "#ff9a9a", 250, 1200, 0.6),
                 rotulos=[rotulo("PROF. JEFFERSON", 300, 64, caja="#a8222e", t=0.35)],
                 vineta=0.72, foco=(600, 620), t_foto=2.5)


def S012():
    """Picado: nieva sobre el césped en pleno verano y el cristal del mundo se agrieta."""
    uid, dur = "S012", DUR["S012"]
    fondo = (grad(uid + "c", [(0, "#8ac860"), (1, "#3f7a46")]) + r_(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)"))
    medio = forma("M 330 -200 C 520 300 180 700 420 1700 L 700 1700 C 420 700 760 300 520 -200 Z", "#d8b078", 7)
    rnd = random.Random(12)
    for _ in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(150, 1450)
        if 330 < x < 680:
            continue
        c = rnd.choice(("#ffd23a", "#f27a9a", "#ffffff", "#e2574c"))
        medio += "".join(circ(x + 12 * math.cos(k * 1.256), y + 12 * math.sin(k * 1.256), 9, c, 3) for k in range(5)) + circ(x, y, 8, "#f0a23b", 3)
    medio += (r_(690, 900, 300, 34, "#a8703c", 7, 8) + r_(690, 946, 300, 34, "#a8703c", 7, 8)
              + r_(710, 980, 22, 90, "#5a3a28", 6) + r_(946, 980, 22, 90, "#5a3a28", 6))
    medio += opac(r_(X0, -200, X1 - X0, H + 400, "#dfefff"), [0, 0.5, dur], [0, 0, 0.34], dur)
    base = POSES["de_pie"].con(cabeza_baja=14)
    arriba = base.con(brazo_b=((46, 20), (96, 56)), mano_b="abierta", brazo_a=((22, 14), (16, 24)), cabeza_baja=-18)
    mx = Actor(MAX, base, Vista(giro=-14, picado=24), "neutral", (0, 0), borde="#e8f6ff", luz=1,
               claves=[(0.5, {}), (1.3, {"pose": arriba, "expresion": "sorpresa", "mirada": (0, -0.8)}),
                       (2.6, {}), (3.3, {"expresion": "miedo"})])
    enc = Encuadre(470, 1420, 1.3)
    sombra = f'<ellipse cx="470" cy="1350" rx="200" ry="50" fill="#05040f" opacity="0.28"/>'
    grietas = ("M 860 250 L 760 420 L 800 520 L 690 640", "M 760 420 L 640 450 L 590 540", "M 800 520 L 920 640 L 900 780",
               "M 690 640 L 720 760", "M 860 250 L 960 330 L 1030 300")
    crac = "".join(f'<path d="{d}" fill="none" stroke="#f4fbff" stroke-width="9" stroke-linejoin="round" stroke-dasharray="600">'
                   f'{anima("stroke-dashoffset", [0, 2.3 + i * 0.08, 2.6 + i * 0.1], [600, 600, 0], dur, LLEGA)}</path>'
                   for i, d in enumerate(grietas))
    crac = opac(crac, [0, 2.28, 2.34], [0, 0, 1], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio + sombra, ""), actores=[(mx, enc)], delante=nieve(12, 90),
                 atmosfera=crac + destello(2.35, "#ffffff", 0.45, 0.3),
                 vineta=0.5, foco=(512, 700), t_foto=3.2)


def S013():
    """Gran general: eclipse sobre el mar y, como una visión, el tornado."""
    uid, dur = "S013", DUR["S013"]
    fondo = (cielo(uid + "c", "#0a0a24", "#3a2050", "#c0603a", 900)
             + opac(r_(X0, -200, X1 - X0, 1110, "#e8a060"), [0, 0.2, 1.3], [0.75, 0.75, 0], dur))
    sol = (atm.brillo(uid + "cor", 330, 430, 290, 290, "#ffd9a0", 0.95) + circ(330, 430, 96, "#fff2c2")
           + mueve(circ(330, 430, 98, "#0c0a1e"), [0, 0.15, 1.3], ["-240 -90", "-200 -76", "0 0"], dur, SUAVE))
    medio = (sol + mar(uid + "m", 900, "#8a4050", "#14183a", "#ffb07a")
             + acantilado([(-160, 960), (40, 900), (240, 910), (330, 1010)], "#2a1c34", "#2a3430") + faro(160, 905, 0.8, True, uid))
    vision = tornado(uid, 730, 340, 930, 470, 56, 13, "#8a9ab0")
    ondas = "".join(f'<circle cx="730" cy="620" r="40" fill="none" stroke="#d8e8ff" stroke-width="6" opacity="0">'
                    f'<animate attributeName="r" begin="{f(1.4 + i * 0.35)}s" dur="1.2s" repeatCount="indefinite" values="40;420"/>'
                    f'<animate attributeName="opacity" begin="{f(1.4 + i * 0.35)}s" dur="1.2s" repeatCount="indefinite" values="0.8;0"/></circle>'
                    for i in range(3))
    medio += opac(vision, [0, 1.4, 1.55, 1.75, 2.0, 2.6], [0, 0, 0.7, 0.2, 0.55, 0.85], dur) + ondas
    mx = silueta_color(fijo(MAX_SIN_CAMARA, POSES["de_pie"], 0, 0, 0.34, uid + "mx", 160), "#0c0a1e", uid + "mx")
    pie = en(430, 1190, mx)
    roca = acantilado([(250, 1230), (420, 1185), (560, 1215), (700, 1330)], "#1c1228", "#232c28")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(roca + pie, None)],
                 atmosfera=atm.polvo(13, 30, "#ffd0a0", 250, 1200, 0.6) + destello(1.45, "#e8f0ff", 0.5, 0.3),
                 vineta=0.62, foco=(520, 700), t_foto=3.1)


def S014():
    """Contrapicado desde la calle: el tornado real se echa encima de Arcadia Bay."""
    uid, dur = "S014", DUR["S014"]
    fondo = cielo_tormenta(uid + "t", 1100, 14) + rayo(170, 180, 3, 0.9, dur) + rayo(860, 240, 8, 2.6, dur)
    embudo = tornado(uid, 512, 210, 1000, 900, 150, 15)
    embudo = escala_en(512, 1000, embudo, [0, dur], ["0.74 0.74", "1.1 1.1"], dur, "0.45 0 0.75 1")
    casas = en(0, 0, pueblo(1150, 40, 1.25, 0.35))
    techo = forma("M -90 0 L 0 -80 L 90 0 Z", "#7a3a3a", 8)
    vuelan = "".join(mueve(gira(0, 0, c, 1.6 + i * 0.4), [0, t, t + 1.6, dur], [f"{x} {y}"] * 2 + [f"{x2} {y2}"] * 2, dur, "0.55 0 0.85 0.6")
                     for i, (c, t, x, y, x2, y2) in enumerate((
                         (techo, 0.6, 230, 1010, 520, 420), (casa(0, 40, 110, 76, "#b9d0c4", "#4a5a7a"), 1.3, 830, 1030, 560, 520))))
    medio = embudo + casas + vuelan + r_(X0, 1145, X1 - X0, 600, "#2a3032", 8)
    cartel_ = g(cartel_pueblo(0, 0, 0.72, 0), ciclo("rotate", ["-7", "4", "-7"], 0.8))
    medio += en(280, 1190, cartel_, 1.0, -8)
    gente = ""
    for i, (p, x, s) in enumerate(((MAX_NINA, 700, 0.3), (NATHAN, 800, 0.34))):
        sil = silueta_color(fijo(p, POSES["correr"], 0, 0, s, f"{uid}g{i}", 80), "#10161a", f"{uid}g{i}")
        gente += en(x, 1280, mueve(sil, [0, dur], ["-60 0", "190 0"], dur, SUAVE))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(gente, None)], delante=escombros(14, 26, 300, 1300, 1.5),
                 atmosfera=atm.lluvia(14, 90, op=0.3, viento=-0.5),
                 vineta=0.62, foco=(512, 760), t_foto=2.6)


def S015():
    """Primerísimo: Max comprende; detrás, el recuerdo de Chloe en el baño se desvanece."""
    uid, dur = "S015", DUR["S015"]
    fondo = cielo_tormenta(uid + "t", 1500, 22) + rayo(880, 200, 5, 1.4, dur)
    recuerdo = (atm.brillo(uid + "r", 720, 470, 330, 360, "#bfe8ff", 0.75)
                + busto(CHLOE, 745, 470, 330, uid + "ch", TRISTE_SONRIE, -16, POSES["de_pie"].con(cabeza_ladeo=-9)))
    recuerdo = opac(mueve(recuerdo, [0, dur], ["40 30", "-10 -40"], dur, SUAVE), [0, 0.3, 1.2, 2.8, dur], [0, 0, 0.62, 0.55, 0.2], dur)
    mari = mueve(mariposa(0, 0, 0.45, uid, 0.6, -14), [0, dur], ["110 640", "250 340"], dur, SUAVE)
    pose = POSES["de_pie"].con(cabeza_baja=12, cabeza_ladeo=6)
    mx = Actor(MAX_SIN_CAMARA, pose, Vista(giro=-8), "determinacion", (0.3, 0.3), borde="#a8e8c0", luz=1, parpadeos=(0.5,),
               claves=[(0.5, {}), (1.3, {"expresion": "sorpresa", "mirada": (0, -0.1), "pose": pose.con(cabeza_baja=0, cabeza_ladeo=0)}),
                       (2.1, {}), (2.8, {"expresion": "tristeza", "mirada": (0.2, 0.4)})])
    e = mx.esqueleto()
    enc = encuadrar("primer", e, 420, 1.04, 300)
    entra = transforma("translate", [0, dur], ["0 36", "0 -14"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, recuerdo, ""), actores=[(mari, None), (mx, enc, entra)],
                 delante=escombros(15, 10, 250, 1300, 2.0), atmosfera=atm.lluvia(15, 70, op=0.35, viento=-0.4),
                 vineta=0.66, foco=(420, 800), t_foto=3.2)


def S016():
    """Detalle: la mariposa azul del baño aletea y su remolino se convierte en el tornado."""
    uid, dur = "S016", DUR["S016"]
    fondo = bano(uid, 1150, "#5f7f84")
    espejo = (f'<clipPath id="{uid}esp"><rect x="150" y="230" width="724" height="640" rx="20"/></clipPath>'
              + r_(132, 212, 760, 676, "#c8ccd4", 10, 30)
              + f'<g clip-path="url(#{uid}esp)">{cielo_tormenta(uid + "t", 880, 24)}'
              + escala_en(560, 850, tornado(uid, 560, 300, 850, 480, 50, 16), [0, 0.3, 2.2], ["0 0", "0.1 0.2", "1 1"], dur, SUAVE)
              + en(0, 0, pueblo(880, 17, 0.6, 0.45)) + rayo(260, 240, 12, 1.9, dur) + "</g>"
              + linea("M 180 560 L 330 260 M 190 700 L 420 250", "#ffffff", 16, 0.25))
    pila = (forma("M 60 1000 H 964 Q 930 1180 512 1190 Q 94 1180 60 1000 Z", "#e8eef4", 10)
            + r_(40, 964, 944, 46, "#f4f8fc", 9, 18) + linea("M 190 964 V 880 H 262 V 912", "#a8b0bc", 30))
    ondas = "".join(f'<ellipse cx="600" cy="900" rx="20" ry="8" fill="none" stroke="#bfe8ff" stroke-width="7" opacity="0">'
                    f'<animate attributeName="rx" begin="{f(i * 0.3)}s" dur="1.2s" repeatCount="indefinite" values="20;360"/>'
                    f'<animate attributeName="ry" begin="{f(i * 0.3)}s" dur="1.2s" repeatCount="indefinite" values="8;110"/>'
                    f'<animate attributeName="opacity" begin="{f(i * 0.3)}s" dur="1.2s" repeatCount="indefinite" values="0.9;0"/></ellipse>'
                    for i in range(4))
    mari = mueve(mariposa(0, 0, 1.15, uid, 0.5, -8), [0, 1.0, dur], ["640 920", "600 890", "520 820"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, espejo + pila, ""), actores=[(ondas + mari, None)],
                 atmosfera=atm.polvo(16, 26, "#bfe8ff", 250, 1250, 0.8),
                 rotulos=[rotulo("EFECTO MARIPOSA", 300, 66, caja="#2e86e0", t=0.55)], vineta=0.6, foco=(560, 760), t_foto=2.5)


def _faro_tormenta(uid, fx=190, semilla=26):
    fondo = cielo_tormenta(uid + "t", 900, semilla) + mar(uid + "m", 890, "#5a7266", "#10202a", "#c8d8c0")
    medio = (en(0, 0, pueblo(905, semilla, 0.34, 0.5)) + tornado(uid, 690, 250, 890, 520, 60, semilla)
             + rayo(470, 200, semilla, 1.2, DUR[uid])
             + acantilado([(-160, 960), (60, 920), (420, 940), (640, 1040), (1180, 1070)], "#2f2a38", "#3f5440")
             + faro(fx, 930, 1.05, True, uid, 0.15))
    return fondo, medio


def S017():
    """Americano: en el faro, Chloe le tiende a Max la foto de la mariposa: la vuelta a aquel día."""
    uid, dur = "S017", DUR["S017"]
    fondo, medio = _faro_tormenta(uid, 172, 26)
    p_ch = POSES["de_pie"].con(brazo_a=((12, 8), (8, 16)), cabeza_baja=6, cabeza_giro=-8)
    da = p_ch.con(brazo_a=((46, 30), (62, 40)), mano_a="sujeta", cabeza_baja=2)
    ch = Actor(CHLOE, p_ch, Vista(giro=-32), PENA, (-0.6, 0), borde="#a8e8c0", luz=-1, parpadeos=(1.6,),
               claves=[(0.25, {}), (1.1, {"pose": da})])
    p_mx = POSES["de_pie"].con(brazo_b=((8, 6), (6, 10)), cabeza_baja=14, cabeza_giro=6)
    toma = p_mx.con(brazo_b=((40, 36), (52, 58)), mano_b="sujeta", cabeza_baja=18)
    mx = Actor(MAX_SIN_CAMARA, p_mx, Vista(giro=30), "tristeza", (0.6, 0.4), borde="#a8e8c0", luz=1, fase=0.7,
               claves=[(1.0, {}), (1.8, {"pose": toma})])
    enc_m = Encuadre(285, 1545, 1.12)
    enc_c = Encuadre(755, 1540, 1.12)

    def mano(actor_p, pose, enc, n, giro):
        return enc.punto(Actor(actor_p, pose, Vista(giro=giro)).esqueleto().marca(n))

    a0 = mano(CHLOE, p_ch, enc_c, "mano_a", -32)
    a1 = mano(CHLOE, da, enc_c, "mano_a", -32)
    fin = (a1[0] - 40, a1[1] - 40)
    contenido = r_(-200, -200, 400, 400, "#8ab8c0") + mariposa(0, -10, 1.0, uid + "f", 2.4)
    foto = polaroid(fin[0], fin[1], 0.44, -10, contenido, uid + "pl")
    foto = mueve(foto, [0, 0.25, 1.1], [f"{f(a0[0] - a1[0])} {f(a0[1] - a1[1])}"] * 2 + ["0 0"], dur, SUAVE)
    halo = opac(atm.brillo(uid + "h", fin[0], fin[1], 190, 190, "#aef4ff", 0.9)
                + gira(fin[0], fin[1], espiral(fin[0], fin[1], 180, "#e8fbff", 6, 2.6, 0.8), 1.3, -1), [0, 1.3, 2.0], [0, 0, 1], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(halo, None), (mx, enc_m), (ch, enc_c), (foto, None)],
                 delante=escombros(17, 14, 250, 1300, 1.7), atmosfera=atm.lluvia(17, 80, op=0.32, viento=-0.45),
                 vineta=0.6, foco=(512, 720), t_foto=2.4)


def S018():
    """Primer plano: Chloe sonríe con lágrimas y cierra los ojos mientras el color se apaga."""
    uid, dur = "S018", DUR["S018"]
    fondo, medio = _faro_tormenta(uid, 880, 28)
    cap = esc.desenfocar(esc.Capas(fondo, medio, ""), uid, 9)
    adios = replace(TRISTE_SONRIE, parpado=1.0, parpado_inf=0.3)
    pose = POSES["de_pie"].con(cabeza_ladeo=4, cabeza_baja=2)
    ch = Actor(CHLOE, pose, Vista(giro=12), PENA, (-0.2, 0), borde="#c8f0d8", luz=-1, parpadeos=(),
               claves=[(0.2, {}), (1.0, {"expresion": TRISTE_SONRIE, "mirada": (0, 0)}), (1.7, {}),
                       (2.5, {"expresion": adios, "pose": pose.con(cabeza_ladeo=-8, cabeza_baja=10)})])
    enc = encuadrar("primer", ch.esqueleto(), 512, 1.02, 90)
    entra = transforma("translate", [0, dur], ["0 24", "0 -14"], dur, SUAVE)
    gris = opac(f'<rect width="{W}" height="{H}" fill="#8a92a0" style="mix-blend-mode:saturation"/>', [0, 1.8, dur], [0, 0, 0.85], dur)
    mari = mueve(mariposa(0, 0, 0.4, uid, 0.55, 14), [0, dur], ["900 900", "790 380"], dur, SUAVE)
    return Plano(uid, dur, cap, actores=[(ch, enc, entra)], delante=escombros(18, 8, 250, 1300, 2.2),
                 atmosfera=atm.lluvia(18, 90, op=0.35, viento=-0.4) + gris + mari,
                 vineta=0.66, foco=(512, 700), t_foto=1.5)


def S019():
    """General de espaldas: las dos, de la mano, ven cómo el tornado se come el pueblo."""
    uid, dur = "S019", DUR["S019"]
    fondo = cielo_tormenta(uid + "t", 960, 29) + mar(uid + "m", 900, "#5a7266", "#10202a", "#c8d8c0")
    embudo = tornado(uid, 530, 200, 1000, 700, 90, 19)
    embudo = mueve(embudo, [0, dur], ["150 0", "-30 0"], dur, SUAVE)
    casas = pueblo(1010, 41, 0.62, 0.4)
    rotos = "".join(mueve(gira(0, 0, casa(0, 30, 84, 60, c, "#6a3f56"), 1.4 + i * 0.5),
                          [0, t, t + 1.5, dur], [f"{x} 990"] * 2 + [f"{x2} {y2}"] * 2, dur, "0.55 0 0.85 0.6")
                    for i, (c, t, x, x2, y2) in enumerate((("#e59a86", 0.3, 360, 520, 520), ("#b9d0c4", 1.2, 760, 560, 640))))
    medio = embudo + casas + rotos + rayo(880, 220, 19, 1.0, dur)
    roca = acantilado([(-160, 1140), (120, 1080), (512, 1060), (900, 1085), (1180, 1140)], "#1c1a28", "#34493a")
    ag_m = POSES["de_pie"].con(brazo_b=((26, 4), (30, 6)), cabeza_ladeo=6, cabeza_giro=4)
    ag_c = POSES["de_pie"].con(brazo_a=((26, 4), (30, 6)), cabeza_ladeo=-4)
    junta = ag_m.con(cabeza_ladeo=17, ladeo=3)
    mx = Actor(MAX_SIN_CAMARA, ag_m, Vista(giro=176), "tristeza", borde="#c8f0d8", luz=1, fase=0.3,
               claves=[(0.8, {}), (2.0, {"pose": junta})])
    ch = Actor(CHLOE, ag_c, Vista(giro=184), "tristeza", borde="#c8f0d8", luz=1)
    enc_m = Encuadre(378, 1330, 0.77)
    enc_c = Encuadre(612, 1330, 0.81)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(roca, None), (mx, enc_m), (ch, enc_c)],
                 delante=escombros(19, 30, 250, 1300, 1.3), atmosfera=atm.lluvia(19, 110, op=0.36, viento=-0.55),
                 vineta=0.6, foco=(512, 800), t_foto=2.3)


def S020():
    """Medio: en el faro, frente al tornado, Max enseña la foto de las dos. La pregunta."""
    uid, dur = "S020", DUR["S020"]
    fondo, medio = _faro_tormenta(uid, 172, 30)
    p_mx = POSES["de_pie"].con(brazo_b=((12, 20), (-10, 60)), mano_b="sujeta", cabeza_baja=10)
    alza = p_mx.con(brazo_b=((30, 46), (-34, 112)), cabeza_baja=0, cabeza_ladeo=6)
    mx = Actor(MAX_SIN_CAMARA, p_mx, Vista(giro=10), PENA, (0.3, 0.5), borde="#ffd9a0", luz=1, parpadeos=(2.0,),
               claves=[(0.3, {}), (1.1, {"pose": alza, "mirada": (0, 0), "expresion": TRISTE_SONRIE})])
    ch = Actor(CHLOE, POSES["de_pie"].con(cabeza_ladeo=-10, cabeza_giro=-6), Vista(giro=-20), TRISTE_SONRIE, (-0.2, 0),
               borde="#a8e8c0", luz=-1, parpadeos=(1.1, 2.9), fase=0.8)
    enc_m = Encuadre(350, 1650, 1.45)
    enc_c = Encuadre(718, 1600, 1.45)
    e = Actor(MAX_SIN_CAMARA, alza, Vista(giro=10)).esqueleto()
    e0 = Actor(MAX_SIN_CAMARA, p_mx, Vista(giro=10)).esqueleto()
    hx, hy = enc_m.punto(e.marca("mano_b"))
    ox, oy = enc_m.punto(e0.marca("mano_b"))
    fx, fy = hx + 62, hy - 50
    foto = polaroid(fx, fy, 0.66, 6, foto_dos(uid + "d", "faro"), uid + "pl", "nosotras")
    foto = mueve(foto, [0, 0.3, 1.1], [f"{f(ox - hx)} {f(oy - hy)}"] * 2 + ["0 0"], dur, SUAVE)
    dedo = union([((hx - 92, hy + 60), 27, (hx - 40, hy + 38), 20)], MAX.piel, 7)
    pulgar = mueve(escribir([dedo]), [0, 0.3, 1.1], [f"{f(ox - hx)} {f(oy - hy)}"] * 2 + ["0 0"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(ch, enc_c), (mx, enc_m), (foto + pulgar, None)],
                 delante=escombros(20, 14, 250, 1300, 1.8), atmosfera=atm.lluvia(20, 70, op=0.26, viento=-0.4),
                 rotulos=[rotulo("¿ELLA O EL PUEBLO?", 300, 62, t=1.0)], vineta=0.58, foco=(512, 760), t_foto=2.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de personaje

def hoja_personaje(nombre):
    uid = "hoja" + nombre
    pie = POSES["de_pie"]
    if nombre == "max":
        pose = pie.con(brazo_b=((24, 24), (-6, 74)), mano_b="sujeta")
        esq = rig.Esqueleto(MAX, pose, Vista(giro=8))
        mx, my = esq.marca("mano_b")
        cuerpo = (fijo(MAX, pose, 512, 1300, 1.45, uid, 8, SONRISA)
                  + polaroid(512 + mx * 1.45 + 56, 1300 + my * 1.45 - 20, 0.34, 8, foto_dos(uid + "f"), uid + "pl")
                  + circ(512 + mx * 1.45 + 6, 1300 + my * 1.45, 18, MAX.piel, 6))
    elif nombre == "chloe":
        pose = pie.con(brazo_b=((30, 6), (-42, 14)), ladeo=-3, cabeza_ladeo=-7)
        cuerpo = fijo(CHLOE, pose, 512, 1300, 1.45, uid, -8, PICARA)
    elif nombre == "rachel":
        cuerpo = fijo(RACHEL, pie.con(cabeza_ladeo=6), 512, 1300, 1.45, uid, 8, SONRISA)
    elif nombre == "jefferson":
        cuerpo = fijo(JEFFERSON, POSES["brazos_cruzados"], 512, 1300, 1.42, uid, -8, FALSA)
    else:
        cuerpo = fijo(NATHAN, pie.con(brazo_b=((18, 26), (8, 74)), mano_b="pistola"), 512, 1300, 1.42, uid, 14, "miedo")
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eceae4"/>'
            f'<ellipse cx="512" cy="1308" rx="230" ry="30" fill="#05040f" opacity="0.18"/>{cuerpo}</svg>')


HOJAS = ("chloe", "jefferson", "max", "nathan", "rachel")


def main(argv):
    raros = [a for a in argv if a not in PLANOS and a not in HOJAS and a != "hoja"]
    if raros:
        sys.exit(f"No conozco: {' '.join(raros)}")
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for k in planos:
            plano = PLANOS[k]()
            svg = SALIDA / f"{k}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{k}.png", plano.foto())
            print(k, "ok", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(hoja_personaje(k), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 0)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=400)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
