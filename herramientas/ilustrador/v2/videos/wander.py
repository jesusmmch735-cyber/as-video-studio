"""
«Shadow of the Colossus: la historia de Wander»: 23 planos verticales y las
hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/wander.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/wander.py S003 mono     # solo esos

Salida: data/ilustraciones/shadow_of_the_colossus_la_historia_de_wander/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Todo lo que la librería no trae (túnica, vestido, máscara, cuernos, espada,
caballo, colosos, templo, sombras) se define aquí y solo vale en este proceso.
"""
import json
import math
import random
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, mezcla, capsula, lerp, escribir,  # noqa: E402
                     anima, transforma, ciclo, ciclo_attr, SUAVE, LLEGA, ARRANCA)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "shadow_of_the_colossus_la_historia_de_wander"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-02" / NOMBRE / "planos.json"
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2) for p in json.loads(_TANDA.read_text("utf-8"))["planos"]}


# ================================================================== reparto

def wander(n=0):
    """El mismo joven en seis estados: `n` de 0 (entero) a 5 (poseído, con cuernos)."""
    t = n / 5
    acc = []
    if n >= 2:
        acc.append("ojeras")
    if n >= 3:
        acc.append("ojeras_hondas")
    if n >= 4:
        acc.append("venas")
    if n >= 5:
        acc.append("cuernos")
    return Personaje(
        "wander", piel=mezcla("#f0c5a0", "#a4a1b2", t ** 0.85), pelo=("puntas", mezcla("#8a5630", "#0c0a10", t)),
        ojos=mezcla("#5a3a22", "#d4f6fa", max(0, (n - 1) / 4)), superior="tunica_w",
        color=mezcla("#cfa971", "#675a60", t * 0.85), interior=mezcla("#efe2c4", "#8d8590", t * 0.8),
        pantalon=mezcla("#8a6a4a", "#3c343e", t), zapatos=mezcla("#5a3a24", "#201a20", t),
        mandibula="fina", corpulencia=0.88, accesorios=tuple(acc))


MONO = Personaje("mono", piel="#f3d3be", pelo=("raya", "#17111a"), ojos="#5a4436", superior="vestido_m",
                 color="#f4f1ea", interior="#ffffff", pantalon="#eeeae0", zapatos="#d9cdb8",
                 mandibula="fina", corpulencia=0.82, accesorios=("melenita", "pestanas"))
EMON = Personaje("emon", piel="#b98a68", pelo=("calvo", "#2a201c"), superior="tunica_emon",
                 color="#4a5a5e", interior="#b8433a", pantalon="#3a464c", zapatos="#2a1c16",
                 mandibula="cuadrada", corpulencia=1.12, accesorios=("mascara",))
GUERRERO = Personaje("guerrero", piel="#c49472", pelo=("corto", "#1c1412"), superior="guerrero",
                     color="#6a4a3a", interior="#b8433a", pantalon="#3e3430", zapatos="#2a1c16",
                     mandibula="cuadrada", corpulencia=1.08, accesorios=("casco",))
GUERRERO_B = GUERRERO.con(color="#4c4a42", pantalon="#343230", piel="#d8a884")


# ---------------------------------------------------------------- expresiones

CERRADOS = Expresion(ceja_int=-6, parpado=1.0, parpado_inf=0.36, boca_ancho=18, comisura_a=0, comisura_b=0)
VACIO = Expresion(ceja_int=-4, ceja_ext=4, ceja_arco=2, parpado=0.4, parpado_inf=0.08, pupila=0.45,
                  boca_ancho=22, comisura_a=6, comisura_b=6)
MONSTRUO = Expresion(ceja_int=18, ceja_ext=-12, ceja_arco=2, parpado=0.18, parpado_ang=0.4, pupila=0.35,
                     boca_ancho=26, comisura_a=6, comisura_b=6, ceno=1)
PAZ = Expresion(ceja_int=-10, ceja_ext=2, ceja_arco=8, parpado=0.2, parpado_inf=0.2, boca_ancho=26,
                comisura_a=-7, comisura_b=-7, boca_abajo=5)


# ============================================================= ropa y rasgos

_torso_base, _figura_base, _brazo_base, _acc_base = rig._torso, rig.figura, rig._brazo, cara._accesorios


def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return esc._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return esc._rect(x, y, w, h, fill, borde, rx, extra, op)


def _c(x, y, r, fill, borde=0, extra="", op=1, color=TINTA):
    b = f' stroke="{color}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def _e(x, y, rx, ry, fill, borde=0, op=1, extra="", color=TINTA):
    b = f' stroke="{color}" stroke-width="{borde}"' if borde else ""
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{f(op)}">'
            f'{extra}</ellipse>')


def _cuernos(psi, o):
    s = math.sin(psi)
    hijos = []
    for lado in (-1, 1):
        x = lado * 62 + 26 * s
        d = (f"M {f(x - 24 * lado)} -88 C {f(x - 8 * lado)} -140 {f(x + 22 * lado)} -172 {f(x + 58 * lado)} -184 "
             f"C {f(x + 40 * lado)} -150 {f(x + 36 * lado)} -112 {f(x + 22 * lado)} -72 Z")
        hijos.append(N("path", d=d, fill="#d9cdb4", stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"))
        hijos.append(N("path", d=f"M {f(x)} -112 q {f(14 * lado)} -2 {f(26 * lado)} 4 M {f(x + 14 * lado)} -138 "
                                 f"q {f(12 * lado)} -2 {f(20 * lado)} 4", fill="none", stroke="#8a7c66",
                       stroke_width=o * 0.8, stroke_linecap="round"))
    return G(*hijos)


def _mascara(psi, o):
    """Máscara de madera tallada con penacho: la cara de Lord Emon."""
    s = math.sin(psi)
    x = 56 * s
    frente = 1 if math.cos(psi) > 0.2 else 0
    plumas = []
    for i, (dx, dy, c) in enumerate(((-96, -150, "#b8433a"), (-58, -190, "#e0c58a"), (-6, -214, "#b8433a"),
                                     (50, -192, "#e0c58a"), (92, -148, "#b8433a"))):
        plumas.append(N("path", d=f"M {f(x * 0.5 + dx * 0.35 - 20)} -96 Q {f(x * 0.5 + dx - 26)} {f(dy + 30)} "
                                  f"{f(x * 0.5 + dx)} {f(dy)} Q {f(x * 0.5 + dx + 30)} {f(dy + 44)} "
                                  f"{f(x * 0.5 + dx * 0.35 + 20)} -96 Z", fill=c, stroke=TINTA,
                        stroke_width=o, stroke_linejoin="round"))
    tabla = (f"M {f(x - 94)} -96 Q {f(x)} -132 {f(x + 94)} -96 L {f(x + 84)} 40 Q {f(x + 50)} 112 {f(x)} 138 "
             f"Q {f(x - 50)} 112 {f(x - 84)} 40 Z")
    ojos = "".join(f"M {f(x + l * 20)} -14 Q {f(x + l * 46)} -44 {f(x + l * 72)} -30 Q {f(x + l * 52)} 2 {f(x + l * 20)} -14 Z "
                   for l in (-1, 1))
    return G(*plumas,
             N("path", d=tabla, fill="#caa574", stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round", opacity=frente),
             N("path", d=f"M {f(x - 72)} -52 Q {f(x - 40)} -78 {f(x - 10)} -50 M {f(x + 72)} -52 Q {f(x + 40)} -78 {f(x + 10)} -50 "
                         f"M {f(x)} -104 v 50", fill="none", stroke="#7a3a2a", stroke_width=o * 2, stroke_linecap="round",
               opacity=frente),
             N("path", d=ojos, fill="#1a0e10", stroke="#7a3a2a", stroke_width=o, opacity=frente),
             N("path", d=f"M {f(x)} -30 L {f(x - 14)} 44 L {f(x + 14)} 44 Z", fill="#b98e5e", stroke=TINTA,
               stroke_width=o * 0.7, opacity=frente),
             N("path", d=f"M {f(x - 40)} 76 Q {f(x)} 62 {f(x + 40)} 76 M {f(x - 66)} 14 l 20 18 M {f(x + 66)} 14 l -20 18 "
                         f"M {f(x - 24)} 100 q 24 10 48 0", fill="none", stroke="#7a3a2a", stroke_width=o * 1.6,
               stroke_linecap="round", opacity=frente))


def _rasgos(p, psi, o):
    hijos = [_acc_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    frente = 1 if math.cos(psi) > 0.2 else 0
    x = 80 * s
    if "ojeras_hondas" in ac:
        for lado in (-1, 1):
            ex, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            hijos.append(N("path", d=f"M {f(ex - 24 * k)} 18 Q {f(ex)} 46 {f(ex + 24 * k)} 18 Q {f(ex)} 30 {f(ex - 24 * k)} 18 Z",
                           fill="#5a3a66", opacity=0.6 * vis))
    if "venas" in ac:
        d = (f"M {f(x - 78)} 64 l 12 -14 l -2 -14 M {f(x - 66)} 50 l 14 -2 M {f(x + 76)} 68 l -14 -16 l 4 -16 "
             f"M {f(x + 62)} 52 l -12 -4 M {f(x - 58)} -74 l 10 14 l -4 10")
        hijos.append(N("path", d=d, fill="none", stroke="#3a2a48", stroke_width=o * 0.8, stroke_linecap="round",
                       stroke_linejoin="round", opacity=0.85 * frente))
    if "cuernos" in ac:
        hijos.append(_cuernos(psi, o))
    if "melenita" in ac:
        c = p.pelo[1]
        for lado in (-1, 1):
            bx = lado * 100 - 16 * s
            d = (f"M {f(bx - 40 * lado)} -98 C {f(bx + 14 * lado)} -84 {f(bx + 22 * lado)} -10 {f(bx + 18 * lado)} 66 "
                 f"Q {f(bx + 14 * lado)} 92 {f(bx - 18 * lado)} 84 C {f(bx - 4 * lado)} 30 {f(bx - 12 * lado)} -30 {f(bx - 52 * lado)} -62 Z")
            hijos.append(N("path", d=d, fill=c, stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        hijos.append(N("path", d=f"M {f(-60 + 40 * s)} -96 Q {f(-10 + 40 * s)} -112 {f(50 + 40 * s)} -96", fill="none",
                       stroke=claro(c, 0.3), stroke_width=o, stroke_linecap="round"))
    if "pestanas" in ac:
        for lado in (-1, 1):
            ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = ex + lado * 24 * ek
            hijos.append(N("path", d=f"M {f(a)} -10 l {f(lado * 11 * ek)} -8 M {f(a)} -2 l {f(lado * 12 * ek)} -2",
                           fill="none", stroke=TINTA, stroke_width=o * 0.75, stroke_linecap="round", opacity=ev * 0.9))
    if "casco" in ac:
        cx = 14 * s
        hijos.append(N("path", d=f"M {f(cx - 108)} -40 C {f(cx - 112)} -168 {f(cx + 112)} -168 {f(cx + 108)} -40 "
                                 f"Q {f(cx)} -86 {f(cx - 108)} -40 Z", fill="#8a7a62", stroke=TINTA,
                       stroke_width=o * 1.2))
        hijos.append(N("path", d=f"M {f(cx)} -136 L {f(cx)} -176 M {f(cx - 100)} -62 Q {f(cx)} -104 {f(cx + 100)} -62",
                       fill="none", stroke="#b8433a", stroke_width=o * 2.4, stroke_linecap="round"))
    if "mascara" in ac:
        hijos.append(_mascara(psi, o))
    return G(*hijos)


def _ropa(esq, uid, o, luz):
    g = _torso_base(esq, uid, o, luz)
    p, t = esq.p, esq.p.superior
    dentro = g.hijos[3].hijos
    if t == "tunica_w":
        dentro.append(rig._forma(esq, [(198, -0.66), (190, 0), (198, 0.66), (132, 0.04)], p.interior, o))
        for s in (-1, 1):   # la esclavina que cae de los hombros
            dentro.append(rig._forma(esq, [(196, s * 0.66), (132, s * 0.05), (116, s * 0.34), (140, s * 1.5), (200, s * 1.4)],
                                     oscuro(p.color, 0.16), o))
        correa = [(184, 1.1), (110, 0.3), (10, -0.95)]
        dentro.append(rig._trazo(esq, correa, TINTA, 24))
        dentro.append(rig._trazo(esq, correa, "#4a3020", 16))
        cinto = [(16, -1.55), (8, 0), (16, 1.55)]
        dentro.append(rig._trazo(esq, cinto, TINTA, 36))
        dentro.append(rig._trazo(esq, cinto, "#6a4228", 26))
        q, v = rig._punto_torso(esq, 8, 0, 1.08)
        dentro.append(N("circle", cx=q[0], cy=q[1], r=15, fill="#c9a456", stroke=TINTA, stroke_width=4, opacity=v))
    elif t == "vestido_m":
        dentro.append(rig._trazo(esq, [(194, -0.8), (170, 0), (194, 0.8)], "#c9bfae", o * 1.6))
        dentro.append(rig._trazo(esq, [(52, -1.55), (48, 0), (52, 1.55)], "#c4b08a", 12))
    elif t == "tunica_emon":
        for s in (-1, 1):
            dentro.append(rig._forma(esq, [(200, s * 0.4), (196, s * 1.5), (110, s * 1.3), (70, s * 0.2)],
                                     "#7a2f2a", o))
        dentro.append(rig._trazo(esq, [(190, 0), (20, 0)], "#e0c58a", 16))
        for h in (150, 108, 66):
            q, v = rig._punto_torso(esq, h, 0, 1.1)
            dentro.append(N("circle", cx=q[0], cy=q[1], r=11, fill="#7fc8b8", stroke=TINTA, stroke_width=4, opacity=v))
        cinto = [(14, -1.55), (8, 0), (14, 1.55)]
        dentro.append(rig._trazo(esq, cinto, TINTA, 38))
        dentro.append(rig._trazo(esq, cinto, "#b8433a", 28))
    elif t == "guerrero":
        for h in (150, 112, 74):
            dentro.append(rig._trazo(esq, [(h, -1.55), (h - 8, 0), (h, 1.55)], "#a8946c", 16))
        dentro.append(rig._trazo(esq, [(190, -0.8), (40, 0.9)], p.interior, 22))
    return g


def _falda(esq, color, y0_extra, y1_extra, ancho, o, ribete):
    """Faldón desde la cintura; `y1_extra` mide desde los tobillos (negativo sube)."""
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    ta, tb = esq.xy(esq.piernas3["a"][2]), esq.xy(esq.piernas3["b"][2])
    y0, y1 = (a[1] + b[1]) / 2 + y0_extra, max(ta[1], tb[1]) + y1_extra
    cx, cx1 = (a[0] + b[0]) / 2, (ta[0] + tb[0]) / 2
    w0 = 62 * esq.p.corpulencia
    d = (f"M {f(cx - w0)} {f(y0)} L {f(cx + w0)} {f(y0)} C {f(cx + w0 + 14)} {f(y0 + 40)} {f(cx1 + ancho)} {f(y1 - 40)} {f(cx1 + ancho)} {f(y1)} "
         f"Q {f(cx1)} {f(y1 + 26)} {f(cx1 - ancho)} {f(y1)} C {f(cx1 - ancho)} {f(y1 - 40)} {f(cx - w0 - 14)} {f(y0 + 40)} {f(cx - w0)} {f(y0)} Z")
    borde = f"M {f(cx1 - ancho + 4)} {f(y1 - 14)} Q {f(cx1)} {f(y1 + 10)} {f(cx1 + ancho - 4)} {f(y1 - 14)}"
    pliegues = (f"M {f(cx - 18)} {f(y0 + 36)} L {f(cx1 - ancho * 0.45)} {f(y1 - 4)} "
                f"M {f(cx + 22)} {f(y0 + 36)} L {f(cx1 + ancho * 0.5)} {f(y1 - 6)}")
    return G(N("path", d=d, fill=color, stroke=TINTA, stroke_width=2 * o, stroke_linejoin="round"),
             N("path", d=d, fill=color),
             N("path", d=pliegues, fill="none", stroke=oscuro(color, 0.22), stroke_width=o * 1.4, stroke_linecap="round"),
             N("path", d=borde, fill="none", stroke=ribete, stroke_width=o * 2.2, stroke_linecap="round"))


def _figura(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    g = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    p, t = esq.p, esq.p.superior
    if t == "tunica_w":
        g.hijos.insert(4, _falda(esq, p.color, -34, -130, 96, o, oscuro(p.color, 0.28)))
    elif t == "vestido_m":
        g.hijos.insert(4, _falda(esq, p.color, -34, -6, 92, o, "#cfc4b0"))
    elif t == "tunica_emon":
        g.hijos.insert(4, _falda(esq, p.color, -34, -4, 112, o, "#e0c58a"))
    elif t == "guerrero":
        g.hijos.insert(4, _falda(esq, p.color, -34, -120, 92, o, p.interior))
    return g


def espada_local(o=6, luz=True):
    """La espada antigua: empuñadura en el origen y hoja hacia -y (≈ 290)."""
    out = ""
    if luz:
        out += _p("M -16 -40 L -16 -262 L 0 -300 L 16 -262 L 16 -40 Z", "none", 20, "#ffe9a0", 0.55,
                  ciclo_attr("opacity", [0.3, 0.8, 0.3], 1.3))
    return (out + _p("M -13 -34 L -13 -258 L 0 -292 L 13 -258 L 13 -34 Z", "#eef4f6", o)
            + _p("M 0 -40 L 0 -262", "none", o * 0.8, "#9fb6c0")
            + _p("M -46 -40 Q 0 -54 46 -40 L 42 -24 Q 0 -34 -42 -24 Z", "#b89a52", o)
            + _r(-9, -28, 18, 58, "#4a3020", o, 6) + _c(0, 40, 13, "#b89a52", o))


def arco_local(o=6):
    d = "M 0 -190 C 74 -140 74 -50 26 0 C 74 50 74 140 0 190"
    return (_p(d, "none", 22) + _p(d, "none", 13, "#9a6a3a") + _p("M 0 -190 L 0 190", "none", 4, "#f2ead6")
            + _r(16, -26, 22, 52, "#4a3020", o, 8))


def _brazo(esq, n, o, luz):
    base = _brazo_base(esq, n, o, luz)
    obj = esq.pose.objeto
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    ang = math.degrees(math.atan2(m[1] - c[1], m[0] - c[0]))
    d = math.radians(ang)
    q = (m[0] + math.cos(d) * 26, m[1] + math.sin(d) * 26)
    detras = []
    if n == "b" and obj.startswith("espada"):
        giro = {"espada_arriba": 8, "espada": ang + 90, "espada_abajo": 172, "espada_cruz": -58}[obj.split("+")[0]]
        detras.append(T("translate", f"{f(q[0])} {f(q[1])}", T("rotate", f(giro), N("g", extra=espada_local(o)))))
    if n == "a" and obj.endswith("+arco"):
        detras.append(T("translate", f"{f(q[0] - 26)} {f(q[1])}", T("rotate", "8", N("g", extra=arco_local(o)))))
    return G(*detras, base)


rig._torso, rig.figura, rig._brazo = _ropa, _figura, _brazo
cara._accesorios = _rasgos


# ============================================================ piezas comunes

def _lienzo(uid, *colores):
    paradas = [(i / (len(colores) - 1), c) for i, c in enumerate(colores)]
    return esc._grad(f"{uid}bg", paradas) + _r(-200, -240, W + 400, H + 480, f"url(#{uid}bg)")


def capas(fondo, medio="", frente=""):
    return esc.Capas(fondo, medio, frente)


def en(x, y, svg, s=1.0, giro=0, espejo=False):
    sx = -s if espejo else s
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(sx)} {f(s)})">{svg}</g>'


def mov(svg, tiempos, valores, dur, curvas=SUAVE):
    return f'<g>{transforma("translate", tiempos, valores, dur, curvas)}{svg}</g>'


def gira(svg, cx, cy, tiempos, angulos, dur, curvas=SUAVE):
    return f'<g>{transforma("rotate", tiempos, [f"{a} {cx} {cy}" for a in angulos], dur, curvas)}{svg}</g>'


def zoom(svg, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})"><g>{transforma("scale", tiempos, [str(v) for v in valores], dur, curvas)}'
            f'<g transform="translate({f(-cx)} {f(-cy)})">{svg}</g></g></g>')


def desde(t, svg, dur, fundido=0.3, hasta=None):
    """Aparece en `t` (y, si hay `hasta`, se va en ese instante)."""
    ts, vs = [0, t, t + fundido], [0, 0, 1]
    if hasta is not None:
        ts, vs = ts + [hasta, hasta + fundido], vs + [1, 0]
    return f'<g opacity="0">{anima("opacity", ts, vs, dur)}{svg}</g>'


def se_va(t, svg, dur, fundido=0.3):
    return f'<g>{anima("opacity", [0, t, t + fundido], [1, 1, 0], dur)}{svg}</g>'


def destello(t, dur, color="#fff4cc", pico=0.7):
    return (f'<rect x="-200" y="-240" width="{W + 400}" height="{H + 480}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.08, t + 0.45], [0, 0, pico, 0], dur)}</rect>')


def sombra(x, y, rx, op=0.35):
    return _e(x, y + 6, rx, rx * 0.14, "#1a1420", 0, op)


def cuerpo(uid, dur, actor, enc):
    return Plano(uid, dur)._actor(0, actor, enc)


def figura(uid, p, pose, x, y, s, giro=0, expr="neutral", luz=-1, mirada=(0, 0), picado=0, respira=True):
    """Un personaje sin gesto, para componerlo donde haga falta."""
    a = Actor(p, pose, Vista(giro=giro, picado=picado), expr, mirada, parpadeos=(), respira=respira, luz=luz)
    return cuerpo(uid, 3.0, a, Encuadre(x, y, s))


def quieto(p, pose, giro=0, expr="neutral", **k):
    return Actor(p, pose, Vista(giro=giro), expr, **k)


def rayo_luz(uid, x0, y0, x1, y1, a0, a1, color="#fff2bc", op=0.55, pulso=1.6):
    """Haz de luz: estrecho arriba (ancho `a0`) y abierto abajo (`a1`)."""
    gid = f"{uid}rayo{int(x1)}{int(a1)}"
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{color}" stop-opacity="0.95"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0.15"/></linearGradient></defs>'
            f'<g opacity="{op}">{ciclo_attr("opacity", [op, min(1, op * 1.45), op], pulso)}'
            f'<path d="M {f(x0 - a0)} {f(y0)} L {f(x0 + a0)} {f(y0)} L {f(x1 + a1)} {f(y1)} L {f(x1 - a1)} {f(y1)} Z" fill="url(#{gid})"/>'
            f'<path d="M {f(x0 - a0 * .35)} {f(y0)} L {f(x0 + a0 * .35)} {f(y0)} L {f(x1 + a1 * .4)} {f(y1)} L {f(x1 - a1 * .4)} {f(y1)} Z" '
            f'fill="url(#{gid})"/></g>')


def motas(semilla, cx, cy, rx, ry, n=30, color="#fff2bc", sube=200):
    """Partículas de luz que suben y se apagan."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry)
        p, r = rnd.uniform(1.6, 3.2), rnd.uniform(2.5, 6)
        b = rnd.uniform(0, p)
        out += (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{color}" opacity="0">'
                f'<animate attributeName="cy" dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite" values="{f(y)};{f(y - sube)}"/>'
                f'<animate attributeName="opacity" dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite" values="0;1;0"/></circle>')
    return out


def cielo(uid, hz, paradas=("#59677c", "#9c9a8e", "#d8c28a", "#f1dca2"), sol=(720, 420), nubes="#f4e2b4", radio=74):
    """Cielo enorme de oro desvaído con nubes largas que derivan."""
    out = [_lienzo(uid, *paradas)]
    if sol:
        out.append(atm.brillo(uid + "sol", sol[0], sol[1], 440, 380, "#ffe6a6", 0.8))
        out.append(_c(sol[0], sol[1], radio, "#fff3cc", op=0.9))
    if nubes:
        rnd = random.Random(len(uid) + hz)
        for i in range(6):
            y = hz - 620 + i * 90 + rnd.uniform(-30, 30)
            x, rx = rnd.uniform(-60, 1080), rnd.uniform(170, 330)
            out.append(f'<g opacity="{0.55 - i * 0.05:.2f}">{ciclo("translate", ["0 0", "34 0", "0 0"], 7 + i, i)}'
                       + _e(x, y, rx, 17 + i, nubes) + _e(x + rx * .3, y + 20, rx * .6, 12, nubes) + "</g>")
    return "".join(out)


def cordillera(semilla, y, alto, color, borde=0, x0=-240, x1=1270, meseta=True):
    rnd = random.Random(semilla)
    x, d = x0, f"M {x0} {y + 700} L {x0} {y}"
    while x < x1:
        w, h = rnd.randint(90, 220), rnd.uniform(0.35, 1.0) * alto
        if meseta and rnd.random() < 0.5:
            d += f" L {x + w * 0.22} {y - h} L {x + w * 0.7} {y - h * 0.92} L {x + w} {y - h * 0.15}"
        else:
            d += f" L {x + w * 0.5} {y - h} L {x + w} {y - h * 0.1}"
        x += w
    return _p(d + f" L {x} {y + 700} Z", color, borde)


def loma(semilla, y, alto, color, borde=6, fondo=1900):
    rnd = random.Random(semilla)
    d = f"M -240 {y}"
    x = -240
    while x < 1270:
        w = rnd.randint(230, 420)
        d += f" q {w / 2} {-rnd.uniform(0.3, 1.2) * alto} {w} {rnd.uniform(-14, 14):.0f}"
        x += w
    return _p(d + f" L {x} {fondo} L -240 {fondo} Z", color, borde)


def hierba(semilla, y0, y1, n=70, color="#4a5236", alto=44):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = rnd.uniform(-100, 1120), rnd.uniform(y0, y1)
        h = alto * rnd.uniform(0.5, 1.2) * (0.5 + 0.5 * (y - y0) / max(1, y1 - y0))
        mece = ciclo("rotate", [f"-3 {x:.0f} {y:.0f}", f"5 {x:.0f} {y:.0f}", f"-3 {x:.0f} {y:.0f}"],
                     rnd.uniform(2.0, 3.2), rnd.uniform(0, 2))
        out += (f'<g>{mece}<path d="M {f(x - 12)} {f(y)} q 4 {f(-h * .5)} {f(-6)} {f(-h)} q 16 {f(h * .4)} 18 {f(h)} '
                f'q 2 {f(-h * .6)} {f(16)} {f(-h * .8)} q -4 {f(h * .4)} -4 {f(h * .8)} Z" fill="{color}"/></g>')
    return out


def llanura(uid, hz, sol=(720, 440), semilla=3, niebla_=True):
    """La llanura inmensa: montañas lejanas, lomas y niebla."""
    fondo = cielo(uid, hz, sol=sol) + cordillera(semilla, hz - 10, 230, "#a5a193") + cordillera(semilla + 1, hz + 20, 140, "#8b907f")
    medio = loma(semilla + 2, hz + 40, 50, "#8d9468", 0) + loma(semilla + 3, hz + 170, 60, "#737d50", 6)
    if niebla_:
        medio += atm.niebla(uid, semilla, hz + 50, "#e8ddb8", 0.55, 5)
    medio += loma(semilla + 4, hz + 380, 46, "#5c663f", 7) + hierba(semilla, hz + 420, hz + 700, 60)
    return fondo, medio


# ---------------------------------------------------------------- Agro

def agro(x, y, s, paso=0.0, crin="#07050b", espejo=False, fase=0.0, borde=5, manos_arriba=False):
    """
    Agro de perfil mirando a la derecha; `y` es el suelo. `paso` > 0 es el
    periodo de la zancada (0 = quieta). Lomo para el jinete en (-6, -184).
    """
    negro, lejos, brillo_ = "#221c2a", "#120e18", "#4a4060"

    def pata(cx, cy, amp, desf, color):
        d = (f"M {cx - 18} {cy} C {cx - 14} {cy + 30} {cx - 2} {cy + 48} {cx - 7} {cy + 64} L {cx - 8} {cy + 112} "
             f"L {cx + 9} {cy + 112} L {cx + 9} {cy + 66} C {cx + 14} {cy + 48} {cx + 24} {cy + 26} {cx + 20} {cy} Z")
        casco = f"M {cx - 11} {cy + 108} L {cx + 11} {cy + 108} L {cx + 18} {cy + 126} L {cx - 13} {cy + 126} Z"
        anim = ciclo("rotate", [f"{-amp} {cx} {cy}", f"{amp} {cx} {cy}", f"{-amp} {cx} {cy}"], paso, desf) if paso else ""
        return f"<g>{anim}{_p(d, color, borde)}{_p(casco, '#3a2f2c', borde)}</g>"

    out = pata(-76, -126, 24, fase, lejos) + pata(72, -124, 24, fase + paso * .5, lejos)
    cola = ("M -108 -176 C -176 -188 -204 -126 -196 -40 C -186 -66 -176 -62 -170 -36 C -158 -70 -152 -66 -146 -50 "
            "C -148 -110 -134 -134 -108 -142 Z")
    out += (f'<g>{ciclo("rotate", ["-4 -108 -166", "9 -108 -166", "-4 -108 -166"], paso or 2.2, fase)}{_p(cola, crin, borde)}</g>')
    cuerpo_ = ("M -120 -156 C -116 -200 -64 -198 -22 -182 C 16 -172 44 -188 76 -192 C 112 -190 136 -162 124 -130 "
               "C 110 -96 60 -100 10 -94 C -44 -88 -106 -88 -120 -124 Z")
    cuello = "M 56 -178 C 92 -214 108 -254 138 -272 L 172 -250 C 152 -218 150 -168 116 -130 Z"
    cabeza = ("M 132 -272 C 146 -294 176 -286 190 -264 L 226 -222 C 238 -204 224 -188 204 -192 L 176 -212 "
              "C 154 -224 134 -246 132 -272 Z")
    encima = _p(cuello, negro, borde) + _p(cuerpo_, negro, borde) + _p(cabeza, negro, borde)
    encima += _p("M 142 -278 L 142 -316 L 166 -282 Z", negro, borde) + _p("M 160 -280 L 174 -312 L 180 -272 Z", negro, borde)
    encima += _p("M -100 -176 C -76 -186 -48 -180 -30 -170 M 62 -180 C 88 -182 108 -170 116 -150", "none", 6, brillo_, 0.9)
    melena = ("M 156 -290 C 120 -292 96 -254 74 -218 C 56 -190 30 -186 8 -178 C 30 -176 42 -172 46 -162 C 28 -154 14 -146 6 -132 "
              "C 34 -148 58 -146 70 -154 C 62 -136 62 -122 68 -108 C 82 -146 104 -160 112 -190 C 122 -222 130 -248 154 -262 Z")
    encima += f'<g>{ciclo("skewX", ["0", "-3", "0"], paso or 1.8, fase)}{""}</g>'
    encima += (f'<g transform="translate(120 -220)"><g>{ciclo("rotate", ["-3", "6", "-3"], paso or 1.9, fase + .2)}'
               f'<g transform="translate(-120 220)">{_p(melena, crin, borde)}'
               f'{_p("M 138 -272 C 112 -256 96 -222 66 -196 M 118 -228 C 102 -200 84 -186 62 -172", "none", 4, brillo_)}</g></g></g>')
    encima += _e(178, -252, 7, 9, "#f4efe2", 3) + _c(179, -251, 4.5, "#241410")
    encima += _c(214, -204, 4, "#08060c") + _p("M 222 -214 L 170 -226 M 170 -226 L 150 -268", "none", 6, "#7a4a2a")
    encima += _p("M -40 -186 Q -6 -200 42 -186 L 36 -140 L -34 -142 Z", "#8a3a30", borde)
    encima += _p("M -34 -150 L 34 -148", "none", 7, "#d8b46a")
    out += pata(-94, -122, 27, fase + paso * .12, negro) + pata(94, -122, 27, fase + paso * .62, negro)
    bote = ciclo("translate", ["0 0", "0 -9", "0 0"], paso, fase) if paso else ciclo("translate", ["0 0", "0 -3", "0 0"], 2.4, fase)
    out += f"<g>{bote}{encima}</g>"
    return en(x, y, out, s, 0, espejo)


def jinete(uid, x, y, s, p=None, paso=0.0, fase=0.0, carga=False, espejo=False, expr="determinacion"):
    """Wander a lomos de Agro (y, si `carga`, con Mono envuelta delante)."""
    p = p or wander(0)
    pose = POSES["sentado"].con(brazo_a=((10, 40), (4, 74)), brazo_b=((10, 40), (4, 74)), mano_a="puno",
                                mano_b="puno", torso=10, pierna_a=((8, 66), (6, 0)), pierna_b=((8, 66), (6, 0)))
    a = Actor(p, pose, Vista(giro=82), expr, parpadeos=(), respira=False, luz=1)
    k = 0.44
    cint = a.esqueleto().marca("cintura")
    rider = cuerpo(uid, 3.0, a, Encuadre(-18 - cint[0] * k, -188 - cint[1] * k, k))
    fardo = ""
    if carga:
        fardo = (_p("M 40 -226 C 70 -238 118 -226 150 -196 C 164 -178 152 -160 134 -166 C 104 -156 62 -176 34 -194 Z", "#f4f1ea", 5)
                 + _p("M 92 -222 q 6 26 -6 46 M 126 -204 q 4 20 -6 34", "none", 4, "#cfc4b0")
                 + _c(38, -234, 27, "#f0d8c8", 5)
                 + _p("M 8 -222 C 0 -270 58 -286 68 -244 C 50 -262 30 -258 26 -238 C 22 -224 22 -214 18 -206 Z", "#17111a", 4)
                 + _p("M 34 -234 q 7 5 14 0 M 52 -236 q 6 4 10 -1", "none", 3))
    bote = ciclo("translate", ["0 0", "0 -9", "0 0"], paso, fase) if paso else ""
    encima = f"<g>{bote}{rider}{fardo}</g>"
    return agro(x, y, s, paso, espejo=espejo, fase=fase) + en(x, y, encima, s, 0, espejo)


# ---------------------------------------------------------------- colosos

PIEDRA = dict(piedra="#8d8a80", sombra="#66645f", luz="#aaa596", pelo="#5a5138", pelo2="#736646",
              runa="#8ff4ff", ojo="#ffb648", tinta=TINTA)


def paleta_niebla(k, niebla_="#c9bc94"):
    return {n: (mezcla(v, niebla_, k) if n not in ("runa", "ojo") else v) for n, v in PIEDRA.items()}


def mechones(semilla, x0, x1, y, alto, c, borde, tinta):
    """Mata de pelo: erizada por arriba y colgando en mechones desiguales, con vetas."""
    rnd = random.Random(semilla)
    n = max(3, int((x1 - x0) / 34))
    paso = (x1 - x0) / n
    lomo = min(58, (x1 - x0) * 0.2)
    d = f"M {f(x0)} {f(y)}"
    for i in range(n):
        u = (i + 0.5) / n
        h = y - 14 - lomo * math.sin(math.pi * u)
        d += f" L {f(x0 + paso * (i + .2))} {f(h - rnd.uniform(4, 26))} L {f(x0 + paso * (i + .8))} {f(h + rnd.uniform(0, 14))}"
    d += f" L {f(x1)} {f(y)}"
    vetas = ""
    for i in range(n, 0, -1):
        xa = x0 + paso * i
        punta = y + alto * rnd.uniform(.3, 1.3)
        d += f" Q {f(xa - paso * .1)} {f(y + alto * .2)} {f(xa - paso * .5 + rnd.uniform(-12, 12))} {f(punta)} L {f(xa - paso)} {f(y + rnd.uniform(-6, 14))}"
        vetas += f"M {f(xa - paso * .5)} {f(y - rnd.uniform(14, 36))} l {f(rnd.uniform(-8, 8))} {f(alto * rnd.uniform(.3, .55))} "
    return (f'<path d="{d} Z" fill="{c}" stroke="{tinta}" stroke-width="{f(borde)}" stroke-linejoin="round"/>'
            f'<path d="{vetas}" fill="none" stroke="{oscuro(c, 0.3)}" stroke-width="{f(borde * .8)}" stroke-linecap="round"/>')


def runa(uid, x, y, r, c="#8ff4ff", t=0.0, apaga=None, dur=4.0):
    """Sello que brilla en el punto débil."""
    d = (f"M {f(x)} {f(y - r)} L {f(x)} {f(y + r)} M {f(x - r * .72)} {f(y - r * .45)} Q {f(x)} {f(y + r * .2)} {f(x + r * .72)} {f(y - r * .45)} "
         f"M {f(x - r * .5)} {f(y + r * .62)} L {f(x + r * .5)} {f(y + r * .62)}")
    g = (atm.brillo(f"{uid}ru{int(r)}", x, y, r * 2.6, r * 2.6, c, 0.85)
         + f'<g>{ciclo_attr("opacity", [1, 0.55, 1], 1.1, t)}'
         + f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r * 1.28)}" fill="none" stroke="{c}" stroke-width="{f(r * .12)}"/>'
         + _p(d, "none", r * .2, "#e8ffff") + "</g>")
    if apaga is not None:
        g = se_va(apaga, g, dur, 0.25)
    return g


def coloso(uid, x, y, s, pal=PIEDRA, anda=0.0, fase=0.0, runas=True, ojos=True):
    """
    Gigante de piedra de frente, ≈1000 de alto, con los pies en (x, y).
    `anda` es el periodo del bamboleo.
    """
    c = pal
    t = c["tinta"]
    b = max(5, 8)

    def roca(d, col):
        return f'<path d="{d}" fill="{col}" stroke="{t}" stroke-width="{b}" stroke-linejoin="round"/>'

    def grieta(d):
        return f'<path d="{d}" fill="none" stroke="{c["sombra"]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'

    def pierna(lado):
        m = lado
        g = roca(f"M {m * 40} -420 L {m * 190} -430 L {m * 205} -250 L {m * 170} -225 L {m * 60} -240 Z", c["sombra"])
        g += roca(f"M {m * 62} -250 L {m * 196} -260 L {m * 224} -40 L {m * 252} 0 L {m * 56} 0 L {m * 68} -60 Z", c["piedra"])
        g += roca(f"M {m * 56} -276 L {m * 204} -288 L {m * 210} -226 L {m * 130} -200 L {m * 52} -224 Z", c["luz"])
        g += mechones(3 + lado, min(m * 56, m * 206), max(m * 56, m * 206), -412, 80, c["pelo"], 6, t)
        g += grieta(f"M {m * 130} -180 l {m * -18} 44 l {m * 26} 30 M {m * 90} -40 h {m * 130}")
        if anda:
            g = (f'<g>{ciclo("translate", ["0 0", "0 -34", "0 0", "0 0"], anda, fase + (anda / 2 if lado > 0 else 0))}{g}</g>')
        return g

    def brazo(lado):
        m = lado
        g = roca(f"M {m * 190} -790 L {m * 320} -740 L {m * 372} -530 L {m * 268} -500 L {m * 214} -640 Z", c["sombra"])
        g += roca(f"M {m * 262} -546 L {m * 392} -562 L {m * 430} -330 L {m * 300} -300 Z", c["piedra"])
        g += roca(f"M {m * 288} -350 L {m * 436} -368 L {m * 458} -240 L {m * 420} -196 L {m * 392} -236 L {m * 366} -188 L {m * 334} -232 L {m * 300} -206 Z", c["luz"])
        g += mechones(7 + lado, min(m * 260, m * 385), max(m * 260, m * 385), -532, 66, c["pelo2"], 6, t)
        g += grieta(f"M {m * 330} -500 l {m * 26} 60 l {m * -12} 50 M {m * 300} -330 l {m * 130} -16")
        if anda:
            g = gira(g, m * 200, -760, [0, anda / 2, anda], [0, 4 * m, 0], anda) if False else (
                f'<g>{ciclo("rotate", [f"0 {m * 220} -750", f"{m * 4} {m * 220} -750", f"0 {m * 220} -750"], anda, fase)}{g}</g>')
        return g

    pecho = "M -228 -800 L -110 -872 L 112 -866 L 232 -796 L 206 -590 L 130 -520 L 150 -412 L -148 -418 L -128 -524 L -204 -590 Z"
    cabeza = "M -92 -912 L -62 -984 L 52 -990 L 96 -916 L 76 -826 L 0 -792 L -76 -828 Z"
    out = pierna(-1) + pierna(1) + brazo(-1) + brazo(1)
    out += roca(pecho, c["piedra"])
    out += f'<path d="M 30 -864 L 112 -866 L 232 -796 L 206 -590 L 130 -520 L 150 -412 L 40 -414 L 70 -560 Z" fill="{c["sombra"]}" opacity="0.75"/>'
    out += roca("M -156 -760 L -10 -724 L -28 -606 L -140 -636 Z", c["luz"]) + roca("M 22 -724 L 160 -766 L 142 -640 L 36 -608 Z", c["piedra"])
    out += grieta("M -60 -590 l 34 40 l -16 48 M 90 -590 l -22 52 M -190 -740 l 46 20 M 0 -700 v 90")
    out += mechones(11, -150, 150, -478, 112, c["pelo"], 6, t)
    out += mechones(12, -250, -88, -792, 104, c["pelo2"], 6, t) + mechones(13, 88, 250, -792, 104, c["pelo2"], 6, t)
    out += roca("M -268 -806 L -186 -892 L -92 -858 L -112 -786 Z", c["luz"]) + roca("M 268 -806 L 186 -892 L 92 -858 L 112 -786 Z", c["piedra"])
    out += roca(cabeza, c["luz"]) + mechones(14, -80, 80, -832, 90, c["pelo"], 6, t)
    out += roca("M -100 -932 L -46 -952 L 0 -926 L 46 -952 L 104 -932 L 90 -894 L 0 -902 L -86 -894 Z", c["sombra"])
    if ojos:
        for m in (-1, 1):
            out += atm.brillo(f"{uid}oj{m + 1}", m * 40, -878, 58, 40, c["ojo"], 0.9)
            out += (f'<path d="M {m * 18} -880 L {m * 62} -892 L {m * 56} -868 Z" fill="{c["ojo"]}">'
                    f'{ciclo_attr("opacity", [1, 0.6, 1], 1.4)}</path>')
    if runas:
        out += runa(uid, 0, -965, 20, c["runa"]) + runa(uid, -90, -668, 34, c["runa"], 0.4)
    bambo = ciclo("rotate", ["-1.2", "1.2", "-1.2"], anda, fase) if anda else ciclo("translate", ["0 0", "0 -6", "0 0"], 3.2, fase)
    return en(x, y, f"<g>{bambo}{out}</g>", s)


def escombros(semilla, x, y, t0, dur, n=26, ancho=420, pal=PIEDRA):
    """Bloques que se desploman y rebotan al caer."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        r = rnd.uniform(24, 74)
        xi, yi = x + rnd.uniform(-ancho * .5, ancho * .5), y - rnd.uniform(220, 760)
        xf, yf = x + rnd.uniform(-ancho, ancho), y - rnd.uniform(0, 90)
        pts = " L ".join(f"{f(r * math.cos(a) * rnd.uniform(.7, 1.1))} {f(r * math.sin(a) * rnd.uniform(.7, 1.1))}"
                         for a in [2 * math.pi * k / 6 for k in range(6)])
        col = rnd.choice((pal["piedra"], pal["luz"], pal["sombra"]))
        t = t0 + rnd.uniform(0, 0.35)
        cae = transforma("translate", [0, t, t + 0.7, t + 0.85, t + 1.0],
                         [f"{f(xi)} {f(yi)}", f"{f(xi)} {f(yi)}", f"{f(xf)} {f(yf)}", f"{f(xf)} {f(yf - 30)}", f"{f(xf)} {f(yf)}"],
                         dur, [SUAVE, ARRANCA, LLEGA, ARRANCA])
        giro = transforma("rotate", [0, t, t + 0.85], [0, 0, f(rnd.uniform(-160, 160))], dur, ARRANCA)
        out += f'<g>{cae}<g>{giro}<path d="M {pts} Z" fill="{col}" stroke="{pal["tinta"]}" stroke-width="7" stroke-linejoin="round"/></g></g>'
    return out


def nube_polvo(uid, x, y, t0, dur, n=12, color="#d8c9a2", ancho=360):
    rnd = random.Random(int(x) + n)
    out = ""
    for i in range(n):
        xx = x + rnd.uniform(-ancho, ancho)
        r = rnd.uniform(70, 150)
        t = t0 + rnd.uniform(0, 0.3)
        out += (f'<circle cx="{f(xx)}" cy="{f(y + rnd.uniform(-70, 40))}" r="10" fill="{color}" opacity="0">'
                f'{anima("r", [0, t, t + 1.4], [10, 10, r], dur, LLEGA)}'
                f'{anima("cx", [0, t, t + 1.4], [xx, xx, xx + (xx - x) * .35], dur, LLEGA)}'
                f'{anima("opacity", [0, t, t + 0.25, dur], [0, 0, 0.92, 0.6], dur)}</circle>')
    return out


# ---------------------------------------------------------------- sombras

def zarcillo(p0, p1, t0, dur, ancho=26, onda=120, llega=0.8, fase=0.0):
    """Sombra negra que sale de `p0` y busca `p1`, ondulando."""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0
    largo = math.hypot(dx, dy) or 1
    nx, ny = -dy / largo, dx / largo

    def d(k):
        return (f"M {f(x0)} {f(y0)} C {f(x0 + dx * .33 + nx * onda * k)} {f(y0 + dy * .33 + ny * onda * k)} "
                f"{f(x0 + dx * .66 - nx * onda * k)} {f(y0 + dy * .66 - ny * onda * k)} {f(x1)} {f(y1)}")

    onda_ = (f'<animate attributeName="d" dur="1.6s" begin="{f(-fase)}s" repeatCount="indefinite" '
             f'values="{d(1)};{d(-0.5)};{d(1)}"/>')
    traza = (f'<animate attributeName="stroke-dashoffset" dur="{f(dur)}s" fill="freeze" keyTimes="0;{f(t0 / dur)};{f(min(0.99, (t0 + llega) / dur))};1" '
             'values="100;100;0;0"/>')
    out = ""
    for w, col, op in ((ancho * 1.9, "#4a2a6a", 0.55), (ancho, "#0a0610", 1), (ancho * .35, "#05030a", 1)):
        out += (f'<path d="{d(1)}" pathLength="100" fill="none" stroke="{col}" stroke-width="{f(w)}" stroke-linecap="round" '
                f'stroke-dasharray="100 100" stroke-dashoffset="100" opacity="{op}">{traza}{onda_}</path>')
    return desde(t0, out, dur, 0.05)


def jirones(semilla, x, y, rx, ry, n=14, r=40, sube=180, color="#0c0814"):
    """Humo negro que se desprende."""
    rnd = random.Random(semilla)
    gid = f"jg{semilla}_{int(x)}_{int(y)}_{color[1:]}"
    out = (f'<defs><radialGradient id="{gid}"><stop offset="0.25" stop-color="{color}" stop-opacity="1"/>'
           f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>')
    for _ in range(n):
        xx, yy = x + rnd.uniform(-rx, rx), y + rnd.uniform(-ry, ry)
        p = rnd.uniform(1.4, 2.6)
        b, rr = rnd.uniform(0, p), r * rnd.uniform(.5, 1.3)
        out += (f'<circle cx="{f(xx)}" cy="{f(yy)}" r="{f(rr)}" fill="url(#{gid})" opacity="0">'
                f'<animate attributeName="cy" dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite" values="{f(yy)};{f(yy - sube)}"/>'
                f'<animate attributeName="r" dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite" values="{f(rr)};{f(rr * .25)}"/>'
                f'<animate attributeName="opacity" dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite" values="0;0.85;0"/></circle>')
    return out


def dormin(uid, x, y, s, ojos=True, color="#120b1e"):
    """La sombra gigante con cuernos; `y` es la base y mide ≈900."""
    d = ("M -420 60 C -330 -60 -380 -200 -300 -330 C -262 -402 -286 -470 -230 -520 C -190 -556 -150 -560 -120 -590 "
         "C -170 -640 -170 -720 -130 -760 C -96 -794 -40 -806 0 -806 C 40 -806 96 -794 130 -760 C 170 -720 170 -640 120 -590 "
         "C 150 -560 190 -556 230 -520 C 286 -470 262 -402 300 -330 C 380 -200 330 -60 420 60 Z")
    cuernos = ""
    for m in (-1, 1):
        cuernos += (f'<path d="M {m * 92} -766 C {m * 190} -790 {m * 262} -860 {m * 250} -992 C {m * 338} -900 {m * 330} -730 '
                    f'{m * 130} -674 Z" fill="{color}" stroke="#7a52b0" stroke-width="9" stroke-linejoin="round"/>')
    out = atm.brillo(uid + "aura", 0, -430, 560, 640, "#6a3a9a", 0.65)
    out += cuernos
    out += (f'<path d="{d}" fill="{color}" stroke="#7a52b0" stroke-width="9" stroke-linejoin="round">'
            f'</path>')
    out += jirones(5, -250, -200, 140, 170, 12, 60, 240, color) + jirones(6, 250, -200, 140, 170, 12, 60, 240, color)
    out += jirones(7, 0, -520, 200, 60, 8, 44, 220, color)
    if ojos:
        for m in (-1, 1):
            out += atm.brillo(f"{uid}do{m + 1}", m * 58, -684, 90, 60, "#e8f8ff", 0.9)
            out += (f'<path d="M {m * 22} -676 Q {m * 58} -716 {m * 108} -708 Q {m * 82} -668 {m * 22} -676 Z" fill="#f4fdff">'
                    f'{ciclo_attr("opacity", [1, 0.7, 1], 0.9)}</path>')
    bambo = ciclo("scale", ["1 1", "1.03 1.02", "1 1"], 2.2)
    return en(x, y, f"<g>{bambo}{out}</g>", s)


# ---------------------------------------------------------------- templo

def templo(uid, hz=900, luz=True, tono="#2a2a34", claraboya=(512, 170)):
    """El santuario: nave altísima, columnas, óculo en el techo y suelo de losas."""
    pared = tono
    fondo = [_lienzo(uid, oscuro(pared, 0.45), pared, claro(pared, 0.12))]
    cx, cy = claraboya
    # el ábside y sus arcos
    fondo.append(_p(f"M 200 {hz} L 200 560 C 200 250 824 250 824 560 L 824 {hz} Z", claro(pared, 0.16), 7))
    fondo.append(_p(f"M 272 {hz} L 272 580 C 272 330 752 330 752 580 L 752 {hz} Z", claro(pared, 0.07), 5))
    for x, w, k in ((-120, 130, 0.02), (70, 100, 0.12), (854, 100, 0.12), (1014, 130, 0.02)):
        col = claro(pared, 0.14 + k)
        fondo.append(_r(x, -120, w, hz + 130, col, 7))
        for i in (0.25, 0.5, 0.75):
            fondo.append(_p(f"M {x + w * i} -100 L {x + w * i} {hz - 40}", "none", 5, oscuro(col, 0.25)))
        fondo.append(_r(x - 16, hz - 46, w + 32, 60, claro(col, 0.08), 7, 8) + _r(x - 14, 150, w + 28, 44, claro(col, 0.08), 7, 8))
    medio = [_r(-200, hz, W + 400, H - hz + 300, mezcla(pared, "#6a5f52", 0.45))]
    for i, y in enumerate((hz + 40, hz + 110, hz + 210, hz + 350, hz + 540)):
        medio.append(_p(f"M -200 {y} L 1220 {y}", "none", 4 + i, oscuro(pared, 0.3), 0.8))
    for x in range(-600, 1700, 210):
        medio.append(_p(f"M {512 + (x - 512) * 0.42} {hz} L {x} {H + 100}", "none", 4, oscuro(pared, 0.3), 0.7))
    if luz:
        fondo.append(atm.brillo(uid + "oc", cx, cy, 300, 220, "#fff0b8", 0.9) + _e(cx, cy, 116, 44, "#fff8da", 7))
        medio.append(_e(512, hz + 130, 330, 80, "#ffeab0", 0, 0.35))
    return "".join(fondo), "".join(medio)


def altar(x, y, s=1.0):
    """Mesa de piedra: la superficie queda en y - 150*s."""
    g = (_p("M -300 -150 L 300 -150 L 276 -112 L -276 -112 Z", "#c4bba4", 7)
         + _p("M -250 -112 L 250 -112 L 232 -14 L -232 -14 Z", "#8d8674", 7)
         + _p("M -290 -14 L 290 -14 L 304 18 L -304 18 Z", "#a89f8a", 7))
    for i in range(-3, 4):
        g += _p(f"M {i * 62} -92 v 56 m -16 -30 h 32", "none", 6, "#6a6454")
    return en(x, y, g, s)


MONO_PALIDA = MONO.con(piel="#e6d3d0")


def mono_tumbada(uid, x, y, s, expr=CERRADOS):
    """Mono dormida, tendida boca arriba de lado a lado; (x, y) es su centro."""
    pose = Pose(brazo_a=((8, 4), (-28, 40)), brazo_b=((8, 4), (-28, 40)), pierna_a=((3, 0), (1, 0)),
                pierna_b=((3, 0), (1, 0)))
    a = Actor(MONO_PALIDA, pose, Vista(giro=14), expr, parpadeos=(), respira=False, luz=1)
    fig = cuerpo(uid, 3.0, a, Encuadre(0, 372 * s, s))
    respira = ciclo("translate", ["0 0", "0 -5", "0 0"], 2.8)
    return en(x, y, f"<g>{respira}<g transform=\"rotate(-90)\">{fig}</g></g>")


def idolo(uid, x, y, s, t, dur, i=0):
    """Estatua de coloso en su hornacina; en `t` se le encienden ojos y sello."""
    k = i % 4
    cabezas = ("M -30 -128 L 30 -128 L 40 -96 L -40 -96 Z", "M -44 -104 L -26 -148 L 0 -112 L 26 -148 L 44 -104 L 28 -94 L -28 -94 Z",
               "M 0 -150 L 36 -112 L 26 -92 L -26 -92 L -36 -112 Z", "M -36 -130 Q 0 -160 36 -130 L 30 -94 L -30 -94 Z")
    g = (_p("M -76 20 L -76 -116 Q 0 -196 76 -116 L 76 20 Z", "#24222c", 6)
         + _p("M -56 0 L -48 -76 L -22 -96 L 22 -96 L 48 -76 L 56 0 L 24 0 L 14 -34 L -14 -34 L -24 0 Z", "#8d8a80", 6)
         + _p(cabezas[k], "#aaa596", 6) + _r(-72, 4, 144, 30, "#6a675c", 6, 4))
    luces = (atm.brillo(f"{uid}id{i}", 0, -90, 110, 120, "#8ff4ff", 0.75)
             + _c(-13, -112, 7, "#eaffff") + _c(13, -112, 7, "#eaffff") + _p("M 0 -82 v 40 M -18 -68 h 36", "none", 7, "#bff8ff"))
    return en(x, y, g + desde(t, luces, dur, 0.18), s)


# ================================================================== planos
# Cada plano cuenta su `texto`; la gramática de cámara alterna de uno a otro.

def S001():
    """Contrapicado: Wander alza la espada y detrás se levanta un coloso."""
    uid, dur = "S001", DUR["S001"]
    fondo = cielo(uid, 1100, ("#38445c", "#7d7a78", "#cfae74", "#f0d596"), (790, 700))
    medio = mov(coloso(uid + "k", 700, 1290, 0.9, paleta_niebla(0.18), anda=1.8), [0, 1.1], ["0 120", "0 0"], dur, LLEGA)
    medio += atm.niebla(uid, 8, 1190, "#e4d2a4", 0.8, 7)
    arriba = POSES["decidido"].con(brazo_b=((150, 30), (176, 12)), mano_b="puno", objeto="espada_arriba", cabeza_baja=2,
                                   brazo_a=((22, 6), (12, 14)))
    abajo = arriba.con(brazo_b=((60, 40), (96, 30)))
    a = Actor(wander(0), abajo, Vista(giro=-16, picado=-10), "determinacion", (0.1, -0.1), borde="#ffe49a", luz=1,
              claves=[(0.15, {}), (0.75, {"pose": arriba, "expresion": "furia"})], parpadeos=(1.7,))
    enc = Encuadre(315, 1625, 1.3)
    delante = (destello(0.75, dur, pico=0.55)
               + desde(0.75, atm.brillo(uid + "f", 598, 520, 190, 190, "#fff6c8", 0.95)
                       + _p("M 598 440 L 611 508 L 679 520 L 611 533 L 598 602 L 585 533 L 517 520 L 585 508 Z", "#fffbe8"), dur, 0.1, hasta=1.7))
    return Plano(uid, dur, capas(fondo, medio), actores=[(a, enc)], delante=delante,
                 atmosfera=atm.polvo(4, 30, "#ffe9b8", 300, 1250, 0.7), foco=(512, 700), t_foto=1.25,
                 rotulos=[rotulo("16 COLOSOS", 300, 84, t=0.55)])


def S002():
    """Primerísimo: el mismo rostro se vuelve el del monstruo."""
    uid, dur = "S002", DUR["S002"]
    fondo = _lienzo(uid, "#3a3250", "#5a4a58", "#2a1c34") + desde(0.5, _lienzo(uid + "n", "#0e0818", "#2c1440", "#08050e"), dur, 1.2)
    medio = atm.brillo(uid + "a", 512, 640, 560, 620, "#8a4ac0", 0.55)
    pose = POSES["de_pie"].con(cabeza_baja=8)
    fin = POSES["de_pie"].con(cabeza_baja=15)
    antes = Actor(wander(0), pose, Vista(giro=6), "determinacion", (0, 0), parpadeos=(), luz=1,
                  claves=[(0.4, {}), (1.5, {"pose": fin})])
    luego = Actor(wander(5), pose, Vista(giro=6), "determinacion", (0, 0), parpadeos=(), luz=1, borde="#b37aff",
                  claves=[(0.4, {}), (1.5, {"pose": fin, "expresion": MONSTRUO})])
    enc = encuadrar("primer", luego.esqueleto(), x=512, dy=150)
    a2 = desde(0.45, cuerpo(uid + "m", dur, luego, enc), dur, 0.9)
    ex, ey = enc.punto(luego.esqueleto().marca("ojos"))
    brillos = desde(1.35, "".join(atm.brillo(f"{uid}o{i}", ex + i * 112, ey + 30, 100, 62, "#c8fbff", 0.85) for i in (-1, 1)), dur, 0.2)
    zar = "".join(zarcillo((x0, y0), (x1, y1), 0.15 + i * 0.12, dur, 34, 110, 1.0, i * .3) for i, (x0, y0, x1, y1) in enumerate(
        ((-40, 1420, 260, 990), (1060, 1380, 770, 960), (-60, 640, 190, 760), (1080, 700, 850, 740))))
    return Plano(uid, dur, capas(fondo, medio), actores=[(antes, enc), (a2, None)],
                 delante=brillos + zar, atmosfera=jirones(3, 512, 1520, 440, 60, 16, 90, 260),
                 mover=ciclo("translate", ["0 0", "3 -1", "-3 1", "2 1", "0 0"], 0.4), vineta=0.82,
                 foco=(512, 640), t_foto=2.0)


def S003():
    """Gran general: el puente interminable hacia la tierra prohibida."""
    uid, dur = "S003", DUR["S003"]
    fondo = cielo(uid, 720, sol=(512, 540)) + cordillera(4, 740, 170, "#aca68f")
    # el santuario a lo lejos, al final del puente
    fondo += (atm.brillo(uid + "t", 512, 620, 220, 200, "#fff0c0", 0.7)
              + _p("M 420 750 L 436 640 L 472 640 L 478 560 L 500 540 L 512 470 L 524 540 L 546 560 L 552 640 L 588 640 L 604 750 Z", "#8d8878", 5)
              + _p("M 494 750 v -60 q 18 -30 36 0 v 60 Z", "#4a4640"))
    abismo = _r(-200, 750, W + 400, 1100, "#9c9a86") + atm.niebla(uid, 5, 900, "#e4dab8", 0.85, 7) + atm.niebla(uid, 9, 1180, "#d8ceb0", 0.8, 6)
    puente = ""
    for i in range(7):
        u = i / 6
        y = 760 + 640 * u ** 1.7
        ancho = 26 + 470 * u ** 1.7
        for m in (-1, 1):
            px = 512 + m * ancho * 0.82
            puente += _p(f"M {f(px - 8 - 40 * u)} {f(y)} L {f(px + 8 + 40 * u)} {f(y)} L {f(px + 6 + 26 * u)} 1800 L {f(px - 6 - 26 * u)} 1800 Z", "#77725f", 5)
    puente += _p("M 486 748 L 538 748 L 1010 1560 L 14 1560 Z", "#b3a988", 8)
    for i in range(1, 9):
        u = (i / 9) ** 1.8
        y, w = 748 + 812 * u, 26 + 472 * u
        puente += _p(f"M {f(512 - w)} {f(y)} L {f(512 + w)} {f(y)}", "none", 3 + 5 * u, "#857d64")
    for m in (-1, 1):
        puente += _p(f"M {512 + m * 26} 748 L {512 + m * 500} 1560 L {512 + m * 450} 1560 L {512 + m * 24} 748 Z", "#8b8369", 5)
    viaj = jinete(uid + "j", 0, 0, 0.92, carga=True, paso=0.95)
    viaj = f'<g transform="translate(490 1140)">{viaj}</g>'
    viaj = mov(viaj, [0, dur], ["-60 34", "55 -22"], dur, "0.3 0.2 0.7 0.8")
    return Plano(uid, dur, capas(fondo, abismo + puente + sombra(505, 1140, 150) + viaj), actores=[],
                 atmosfera=atm.niebla(uid + "f", 2, 1420, "#e8dfc0", 0.6, 5) + atm.polvo(7, 24, "#fff0c8", 300, 1200, 0.6),
                 foco=(512, 700), t_foto=1.6, vineta=0.45,
                 rotulos=[rotulo("LA TIERRA\nPROHIBIDA", 330, 76, t=0.5)])


def S004():
    """Detalle cercano: el rostro de Mono, sin vida, sobre la piedra."""
    uid, dur = "S004", DUR["S004"]
    fondo = _lienzo(uid, "#5a5e6a", "#8a8474", "#4a463e")
    for i, y in enumerate((300, 560, 840, 1120, 1380)):
        fondo += _p(f"M -100 {y} Q 512 {y + 26} 1120 {y - 8}", "none", 7, "#4a463e", 0.55)
        fondo += _p(f"M {140 + i * 170} {y} v 240", "none", 6, "#4a463e", 0.45)
    medio = rayo_luz(uid, 820, -200, 500, 900, 40, 300, op=0.4, pulso=2.4)
    a = Actor(MONO_PALIDA, POSES["de_pie"].con(cabeza_ladeo=4), Vista(giro=-6), CERRADOS, parpadeos=(), luz=1, borde="#fff0c0",
              claves=[(1.2, {}), (2.4, {"pose": POSES["de_pie"].con(cabeza_ladeo=-3)})])
    enc = encuadrar("primer", a.esqueleto(), x=512, ajuste=0.9, dy=200)
    cx, cy = enc.punto(a.esqueleto().marca("cabeza"))
    fig = f'<g transform="rotate(-38 {f(cx)} {f(cy)})">{cuerpo(uid + "m", dur, a, enc)}</g>'
    pelos = ""
    petalos = ""
    rnd = random.Random(4)
    for i in range(14):
        x, y = rnd.uniform(80, 950), rnd.uniform(160, 1100)
        petalo = en(x, y, _p("M -22 0 C -8 -18 14 -16 24 0 C 12 12 -8 14 -22 0 Z", "#e8a8b0", 3), rnd.uniform(.7, 1.2), rnd.uniform(0, 180))
        petalos += (f'<g>{mov(petalo, [0, dur], ["0 0", f"{rnd.uniform(-90, -30):.0f} {rnd.uniform(60, 160):.0f}"], dur)}</g>')
    return Plano(uid, dur, capas(fondo, medio), actores=[(fig, None)], delante=pelos + petalos,
                 atmosfera=motas(3, 512, 900, 380, 200, 18, sube=140), foco=(512, 700), t_foto=1.5,
                 rotulos=[rotulo("MONO", 300, 100, caja="#f4f1ea", color="#ffffff", t=0.35, estilo="trazo")])


def S005():
    """Gran general del santuario: la voz baja con la luz."""
    uid, dur = "S005", DUR["S005"]
    fondo, medio = templo(uid, 930)
    haz = rayo_luz(uid, 512, 170, 512, 1080, 90, 260, op=0.5)
    ondas = ""
    for i in range(5):
        t = 0.2 + i * 0.55
        ondas += (f'<ellipse cx="512" cy="330" rx="40" ry="14" fill="none" stroke="#fff6c8" stroke-width="9" opacity="0">'
                  f'{anima("rx", [0, t, t + 1.1], [40, 40, 430], dur, LLEGA)}{anima("ry", [0, t, t + 1.1], [14, 14, 150], dur, LLEGA)}'
                  f'{anima("cy", [0, t, t + 1.1], [220, 220, 560], dur, LLEGA)}'
                  f'{anima("opacity", [0, t, t + 0.1, t + 1.1], [0, 0, 0.9, 0], dur)}</ellipse>')
    voz = desde(0.4, atm.brillo(uid + "v", 512, 300, 170, 150, "#fffbe0", 0.95), dur, 0.6)
    mesa = altar(512, 1090, 0.8) + mono_tumbada(uid + "m", 512, 952, 0.36)
    a = Actor(wander(0), POSES["de_pie"].con(cabeza_baja=2), Vista(giro=168), "sorpresa", parpadeos=(), luz=1,
              borde="#fff0b0", claves=[(0.5, {}), (1.4, {"pose": POSES["de_pie"].con(cabeza_baja=-22, brazo_a=((20, 4), (16, 10)),
                                                                                    brazo_b=((20, 4), (16, 10)))})])
    enc = Encuadre(300, 1330, 0.54)
    return Plano(uid, dur, capas(fondo, medio + haz + ondas + voz + mesa),
                 actores=[(sombra(300, 1330, 100, 0.5), None), (a, enc)],
                 atmosfera=motas(5, 512, 800, 150, 260, 26) + atm.polvo(2, 24, "#fff2c0", 200, 1100, 0.6),
                 foco=(512, 700), t_foto=2.0, vineta=0.7,
                 rotulos=[rotulo("DORMIN", 410, 96, caja="#2a1c3a", color="#fff2bc", t=1.2)])


def S006():
    """Sobre el hombro de Wander: la luz promete devolverle la vida."""
    uid, dur = "S006", DUR["S006"]
    fondo, medio = templo(uid, 800, claraboya=(640, 130))
    haz = rayo_luz(uid, 640, 130, 660, 830, 70, 200, op=0.6)
    mesa = altar(700, 990, 0.9) + mono_tumbada(uid + "m", 700, 814, 0.5)
    luz = (desde(0.5, atm.brillo(uid + "p", 660, 780, 230, 130, "#fffbe0", 0.9), dur, 1.0)
           + motas(9, 660, 780, 200, 40, 34, sube=300))
    a = Actor(wander(0), POSES["de_pie"].con(cabeza_baja=4, cabeza_ladeo=-4), Vista(giro=138), "tristeza", parpadeos=(), luz=1,
              borde="#fff0b0", claves=[(0.8, {}), (1.9, {"pose": POSES["de_pie"].con(cabeza_baja=-10, cabeza_ladeo=3,
                                                                               brazo_b=((30, 40), (20, 80)), mano_b="abierta")})])
    enc = encuadrar("sobre_hombro", a.esqueleto(), x=232, ajuste=0.98, dy=90)
    return Plano(uid, dur, capas(fondo, medio + haz + mesa + luz), actores=[(a, enc)],
                 atmosfera=atm.polvo(12, 30, "#fff2c0", 200, 1100, 0.7), foco=(650, 760), t_foto=2.0, vineta=0.72)


def S007():
    """La pared de los dieciséis ídolos, que se van encendiendo."""
    uid, dur = "S007", DUR["S007"]
    fondo = _lienzo(uid, "#14121e", "#33303e", "#1a1822")
    for y in range(-40, 1600, 190):
        fondo += _p(f"M -100 {y} h 1220", "none", 5, "#0e0c16", 0.7)
    medio = _p("M 130 1330 L 130 560 C 160 440 860 440 894 560 L 894 1330 Z", "#4a4652", 8)
    for i in range(16):
        fila, col = divmod(i, 4)
        medio += idolo(uid, 224 + col * 192, 700 + fila * 180, 0.9, 0.25 + i * 0.16, dur, i)
    haz = rayo_luz(uid, 512, -200, 512, 640, 40, 250, op=0.3)
    plano = zoom(medio + haz, 512, 900, [0, 0.3, dur], [1.1, 1.08, 1.0], dur, SUAVE)
    return Plano(uid, dur, capas(fondo, plano), actores=[], atmosfera=atm.polvo(21, 24, "#bff8ff", 500, 1300, 0.6),
                 camara=0, t_foto=3.0, vineta=0.66,
                 rotulos=[rotulo("EL PRECIO", 320, 100, caja="#d8343f", t=0.3)])


def S008():
    """Gran general de la llanura: colosos caminando entre la niebla."""
    uid, dur = "S008", DUR["S008"]
    fondo, medio = llanura(uid, 860, sol=(300, 560), semilla=11, niebla_=False)
    lejos = mov(coloso(uid + "c", 250, 960, 0.34, paleta_niebla(0.62), anda=2.6, runas=False), [0, dur], ["-20 0", "30 0"], dur)
    grande = mov(coloso(uid + "a", 720, 1100, 0.72, paleta_niebla(0.22), anda=2.2), [0, dur], ["60 0", "-30 0"], dur, "0.3 0.2 0.7 0.8")
    delante = atm.niebla(uid, 6, 1060, "#e8ddb8", 0.85, 7)
    yo = jinete(uid + "j", 205, 1240, 0.40, paso=0.0)
    return Plano(uid, dur, capas(fondo, lejos + atm.niebla(uid + "z", 3, 930, "#e8ddb8", 0.7, 5) + medio.split("<defs>")[0]
                                 + grande + delante + loma(31, 1230, 40, "#56603c", 7) + hierba(31, 1280, 1560, 60) + sombra(205, 1242, 80) + yo),
                 actores=[], atmosfera=atm.polvo(8, 24, "#fff0c8", 300, 1200, 0.5), foco=(600, 800), t_foto=1.6, vineta=0.45)


def S009():
    """Plano americano: espada, arco y Agro a su lado."""
    uid, dur = "S009", DUR["S009"]
    fondo, medio = llanura(uid, 760, sol=(820, 380), semilla=21)
    yegua = mov(agro(720, 1330, 2.05, espejo=True), [0, 1.9, 2.7], ["300 0", "300 0", "0 0"], dur, LLEGA)
    nada = POSES["decidido"].con(brazo_b=((20, 20), (10, 30)), brazo_a=((18, 10), (10, 24)), objeto="")
    espada = nada.con(brazo_b=((60, 26), (138, 18)), mano_b="puno", objeto="espada_arriba")
    arco = espada.con(brazo_a=((38, 34), (58, 60)), mano_a="puno", objeto="espada_arriba+arco")
    p = wander(0)
    antes = Actor(p, nada.con(objeto="espada_arriba", brazo_b=((24, 14), (20, 30))), Vista(giro=14), "determinacion", (0.3, 0), parpadeos=(1.3,), borde="#ffe49a", luz=1,
                  claves=[(0.3, {}), (0.9, {"pose": espada.con(objeto="espada_arriba")})])
    con_arco = Actor(p, espada.con(objeto="espada_arriba+arco"), Vista(giro=14), "determinacion", (0.3, 0), parpadeos=(), borde="#ffe49a", luz=1,
                     claves=[(1.25, {}), (1.75, {"pose": arco}), (2.6, {}), (3.3, {"pose": arco.con(cabeza_giro=24), "expresion": "neutral",
                                                                                 "mirada": (0.7, 0)})])
    enc = Encuadre(345, 1500, 1.0)
    a1 = f'<g>{anima("opacity", [0, 1.3, 1.34], [1, 1, 0], dur)}{cuerpo(uid + "a", dur, antes, enc)}</g>'
    a2 = desde(1.3, cuerpo(uid + "b", dur, con_arco, enc), dur, 0.04)
    hoja_x, hoja_y = 500, 590
    haz = desde(0.9, rayo_luz(uid + "g", hoja_x, hoja_y, 1010, 170, 8, 60, op=0.7), dur, 0.3)
    haz += desde(0.9, atm.brillo(uid + "h", hoja_x, hoja_y, 120, 120, "#fff6c8", 0.95), dur, 0.15, hasta=1.9)
    return Plano(uid, dur, capas(fondo, medio), actores=[(yegua, None), (a1, None), (a2, None)], delante=haz,
                 atmosfera=atm.polvo(9, 26, "#fff0c8", 300, 1250, 0.6), foco=(450, 700), t_foto=3.4, vineta=0.5,
                 rotulos=[rotulo("AGRO", 310, 96, t=2.4, x=690)])


def S010():
    """Contrapicado: Wander, diminuto, trepa por la espalda peluda del coloso."""
    uid, dur = "S010", DUR["S010"]
    fondo = cielo(uid, 1300, ("#465a78", "#8a98a0", "#d2c49a", "#efe0b0"), (170, 300))
    fondo += cordillera(41, 1360, 160, "#a9a48e")
    ladera = "M 250 1700 C 200 1300 250 960 330 760 C 390 590 420 450 560 380 C 640 340 720 360 752 300 L 830 262 L 912 290 L 952 390 L 900 450 C 1020 520 1120 700 1140 1000 L 1180 1700 Z"
    mont = _p(ladera, "#8d8a80", 10)
    mont += _p("M 830 262 L 912 290 L 952 390 L 900 450 L 806 420 L 752 300 Z", "#aaa596", 9)
    mont += atm.brillo(uid + "o", 790, 372, 60, 44, "#ffb648", 0.95) + _p("M 764 364 L 818 366 L 802 392 Z", "#ffc455")
    for d in ("M 420 1420 L 560 1320 L 700 1350 L 690 1500 L 500 1560 Z", "M 800 900 L 960 860 L 1060 1000 L 980 1130 L 830 1080 Z",
              "M 340 1150 L 430 1060 L 500 1130 L 460 1240 Z"):
        mont += _p(d, "#aaa596", 9)
    for i, (x0, x1, y, h, c) in enumerate(((330, 700, 640, 110, "#736646"), (380, 760, 780, 130, "#5a5138"), (300, 640, 920, 120, "#736646"),
                                          (420, 780, 1060, 130, "#5a5138"), (470, 800, 500, 100, "#5a5138"), (640, 930, 560, 110, "#736646"),
                                          (290, 600, 1270, 140, "#5a5138"), (720, 1100, 1240, 150, "#736646"))):
        mont += f'<g>{ciclo("skewX", ["0", "0.5", "0"], 2.0, i * .3)}</g>' + mechones(i, x0, x1, y, h, c, 7, TINTA)
    mont += runa(uid, 640, 440, 40, t=0.2)
    sube = Pose(brazo_a=((150, 10), (176, 8)), brazo_b=((78, 16), (148, 10)), mano_a="puno", mano_b="puno",
                pierna_a=((36, 20), (8, -40)), pierna_b=((12, 6), (6, -10)), cabeza_baja=-10)
    sube2 = sube.con(brazo_a=sube.brazo_b, brazo_b=sube.brazo_a, pierna_a=sube.pierna_b, pierna_b=sube.pierna_a)
    a = Actor(wander(1), sube, Vista(giro=172), "determinacion", parpadeos=(), respira=False, borde="#ffe49a", luz=1,
              claves=[(0.5, {"pose": sube2}), (1.0, {"pose": sube}), (1.5, {"pose": sube2}), (2.0, {"pose": sube}),
                      (2.5, {"pose": sube2})])
    enc = Encuadre(515, 1130, 0.40)
    trepa = mov(cuerpo(uid + "w", dur, a, enc), [0, 0.5, 1.0, 1.5, 2.0, 2.5, dur],
                ["0 90", "4 52", "8 16", "14 -20", "20 -56", "26 -90", "30 -110"], dur)
    mont += trepa
    sacude = f'<g>{ciclo("rotate", ["0 700 1600", "0.9 700 1600", "0 700 1600", "-0.6 700 1600", "0 700 1600"], 2.4)}{mont}</g>'
    return Plano(uid, dur, capas(fondo, sacude), actores=[], delante="",
                 atmosfera=atm.niebla(uid, 14, 1400, "#e8ddb8", 0.75, 7) + atm.polvo(15, 30, "#d8cba0", 500, 1400, 0.8),
                 foco=(640, 600), t_foto=1.7, vineta=0.45)


def S011():
    """Detalle: las dos manos hunden la espada en el sello del punto débil."""
    uid, dur = "S011", DUR["S011"]
    fondo = _lienzo(uid, "#4a463c", "#6a6456", "#38342c")
    fondo += _p("M -100 560 L 330 500 L 560 660 L 1120 560 M 200 1540 L 330 1240 L 300 1080 M 760 1540 L 700 1220 L 1120 1100",
                "none", 12, "#2a2620", 0.8)
    pelos = ""
    for i, (x0, x1, y) in enumerate(((-80, 420, 250), (600, 1110, 330), (-80, 300, 700), (740, 1110, 780), (-80, 460, 1230), (560, 1110, 1330))):
        pelos += f'<g>{ciclo("translate", ["0 0", "8 6", "0 0"], 0.9, i * .2)}{mechones(i + 3, x0, x1, y, 190, "#5a5138" if i % 2 else "#736646", 8, TINTA)}</g>'
    sello = runa(uid, 512, 1040, 150, t=0.1)
    p = wander(1)
    manos_ = ""
    from v2 import manos as _mm
    brazo_i = (escribir([G(N("path", d=capsula((170, 180), 92, (420, 500), 64), fill=p.color, stroke=TINTA, stroke_width=9),
                          N("path", d=capsula((400, 478), 72, (436, 518), 68), fill="#6a4228", stroke=TINTA, stroke_width=9),
                          _mm.mano("puno", (446, 528), 0.68, 1, 3.2, p.piel, 9, oscuro(p.piel, 0.2)))]))
    brazo_d = (escribir([G(N("path", d=capsula((880, 130), 92, (620, 400), 64), fill=p.color, stroke=TINTA, stroke_width=9),
                          N("path", d=capsula((640, 380), 72, (604, 420), 68), fill="#6a4228", stroke=TINTA, stroke_width=9),
                          _mm.mano("puno", (598, 424), 2.46, -1, 3.2, p.piel, 9, oscuro(p.piel, 0.2)))]))
    espada = en(512, 540, espada_local(5, True), 1.75, 180)
    golpe = f'<g>{transforma("translate", [0, 0.55, 0.85], ["0 -230", "0 -270", "0 0"], dur, [SUAVE, ARRANCA])}{espada}{brazo_i}{brazo_d}</g>'
    estalla = ""
    rnd = random.Random(11)
    for i in range(18):
        ang = 2 * math.pi * i / 18
        r = rnd.uniform(320, 520)
        estalla += (f'<path d="M 512 1040 L {f(512 + r * math.cos(ang - .05))} {f(1040 + r * math.sin(ang - .05))} '
                    f'L {f(512 + r * math.cos(ang + .05))} {f(1040 + r * math.sin(ang + .05))} Z" fill="#dffcff"/>')
    estalla = desde(0.85, zoom(estalla, 512, 1040, [0, 0.85, 1.2], [0.2, 0.2, 1], dur), dur, 0.08, hasta=1.7)
    # la piedra se raja en luz alrededor del sello
    rajas = ""
    for d in ("M 650 1100 L 760 1150 L 800 1240 L 920 1290 L 1000 1420", "M 374 1100 L 270 1140 L 220 1250 L 90 1300 L 40 1420",
              "M 660 990 L 790 940 L 840 850 L 980 830 L 1100 750", "M 364 990 L 240 930 L 190 820 L 60 800 L -60 720",
              "M 530 1210 L 500 1320 L 560 1400 L 520 1560"):
        rajas += (_p(d, "none", 24, "#8ff4ff", 0.35) + _p(d, "none", 9, "#eaffff"))
    rajas = desde(0.9, rajas, dur, 0.25)
    return Plano(uid, dur, capas(fondo, pelos + sello), actores=[(rajas, None), (estalla, None), (golpe, None)],
                 delante=destello(0.85, dur, "#e8fdff", 0.75), vineta=0.6,
                 mover=transforma("translate", [0, 0.85, 0.92, 1.0, 1.08, 1.2], ["0 0", "0 0", "14 16", "-12 -10", "8 8", "0 0"], dur),
                 foco=(512, 900), t_foto=1.9)


def S012():
    """El coloso se derrumba en piedra y polvo, y sueltan sombras."""
    uid, dur = "S012", DUR["S012"]
    fondo, medio = llanura(uid, 900, sol=(230, 540), semilla=51, niebla_=False)
    cae = coloso(uid + "k", 540, 1170, 0.8, runas=False, ojos=True)
    cae = f'<g>{transforma("translate", [0, 0.25, 2.0], ["0 0", "0 20", "110 560"], dur, [SUAVE, ARRANCA])}' \
          f'{gira(cae, 540, 1170, [0, 0.25, 2.0], [0, -3, 24], dur, ARRANCA)}</g>'
    cae = se_va(1.7, cae, dur, 0.4)
    rocas = desde(0.5, escombros(7, 540, 1180, 0.55, dur, 30, 340), dur, 0.1)
    polvo_ = nube_polvo(uid, 540, 1190, 0.9, dur, 13)
    negras = "".join(zarcillo((x0, 1110), (x1, y1), 0.8 + i * 0.1, dur, 30, 100, 0.8, i * .27) for i, (x0, x1, y1) in enumerate(
        ((440, 200, 480), (520, 420, 350), (580, 680, 420), (660, 870, 600), (400, 150, 800))))
    return Plano(uid, dur, capas(fondo, medio + cae + rocas + polvo_ + negras), actores=[],
                 delante="", atmosfera=desde(1.2, jirones(12, 540, 1050, 260, 80, 16, 46, 420), dur, 0.4),
                 mover=ciclo("translate", ["0 0", "6 3", "-5 -3", "4 2", "0 0"], 0.35),
                 foco=(540, 800), t_foto=1.55, vineta=0.55)


def S013():
    """Plano medio: las sombras le entran en el pecho y le cambian la cara."""
    uid, dur = "S013", DUR["S013"]
    fondo = _lienzo(uid, "#4a4c5c", "#8a8272", "#4a4438") + cordillera(61, 900, 200, "#6c685c") + loma(62, 980, 60, "#4a4a3a")
    quieto_ = Pose(brazo_a=((34, 12), (20, 26)), brazo_b=((34, 12), (20, 26)), mano_a="abierta", mano_b="abierta", cabeza_baja=8, torso=4)
    sacude = quieto_.con(brazo_a=((58, -4), (66, 10)), brazo_b=((58, -4), (66, 10)), torso=-14, cabeza_baja=-18)
    claves = [(0.55, {}), (1.0, {"pose": sacude, "expresion": "dolor"})]
    a = Actor(wander(1), quieto_, Vista(giro=10), "miedo", parpadeos=(), claves=list(claves), borde="#b37aff", luz=1)
    b = Actor(wander(3), quieto_, Vista(giro=10), "miedo", parpadeos=(), claves=list(claves), borde="#b37aff", luz=1)
    enc = encuadrar("medio", a.esqueleto(), x=512, ajuste=0.9, dy=80)
    cx, cy = enc.punto(a.esqueleto().marca("pecho"))
    negras = "".join(zarcillo(p0, (cx + dx, cy + dy), 0.1 + i * 0.1, dur, 32, 70, 0.8, i * .23) for i, (p0, dx, dy) in enumerate(
        (((-60, 820), -30, -10), ((1080, 780), 30, -20), ((-60, 1000), -40, 20), ((1080, 960), 40, 10), ((140, 1600), -10, 40),
         ((900, 1600), 15, 40))))
    herida = desde(0.9, atm.brillo(uid + "p", cx, cy, 130, 130, "#2a0a40", 0.95) + jirones(2, cx, cy, 40, 30, 10, 30, 120), dur, 0.3)
    return Plano(uid, dur, capas(fondo), actores=[(a, enc), (desde(1.0, cuerpo(uid + "o", dur, b, enc), dur, 1.0), None)],
                 delante=negras + herida + destello(1.0, dur, "#3a1060", 0.55),
                 mover=ciclo("translate", ["0 0", "5 -2", "-5 2", "3 1", "0 0"], 0.22), foco=(512, 760), t_foto=2.2, vineta=0.75)


def S014():
    """Primer plano: con cada victoria, más pálido y con la mirada más vacía."""
    uid, dur = "S014", DUR["S014"]
    fondo = (_lienzo(uid, "#9a8a70", "#c2ac7c", "#6a5a48")
             + desde(1.1, _lienzo(uid + "b", "#6a6a74", "#8a8684", "#3e3a42"), dur, 1.0)
             + desde(2.6, _lienzo(uid + "c", "#2c2a3c", "#514a60", "#1a1624"), dur, 1.0))
    medio = atm.niebla(uid, 7, 900, "#e8ddb8", 0.4, 6)
    enc = None
    pose = POSES["de_pie"].con(cabeza_baja=5)
    capas_ = []
    for i, (n, expr, t) in enumerate(((1, "determinacion", 0), (2, "tristeza", 0.95), (3, VACIO, 2.05), (4, VACIO, 3.15))):
        a = Actor(wander(n), pose, Vista(giro=-8), expr, (0, 0.05), parpadeos=(0.5,) if i == 0 else (), luz=1,
                  borde="#e8d8ff", claves=[(t, {}), (dur, {"pose": pose.con(cabeza_baja=9)})])
        enc = enc or encuadrar("primer", a.esqueleto(), x=512, dy=60)
        svg = cuerpo(f"{uid}e{i}", dur, a, enc)
        capas_.append(svg if i == 0 else desde(t, svg, dur, 0.55))
    cuenta = ""
    for i in range(16):
        x = 148 + i * 46.5
        cuenta += _p(f"M {x} 250 l 14 -26 l 14 26 l -14 26 Z", "#2a2630", 5)
        cuenta += desde(0.3 + i * 0.23, _p(f"M {x} 250 l 14 -26 l 14 26 l -14 26 Z", "#8ff4ff", 5)
                        + atm.brillo(f"{uid}k{i}", x + 14, 250, 36, 48, "#8ff4ff", 0.7), dur, 0.12)
    return Plano(uid, dur, capas(fondo, medio), actores=[(c, None) for c in capas_], delante="",
                 atmosfera=jirones(8, 512, 1560, 460, 40, 12, 90, 260), foco=(512, 650), t_foto=4.3, vineta=0.7,
                 rotulos=[cuenta])


def _abismo_fondo(uid, hz=700, tono=0):
    fondo = cielo(uid, hz, ("#3c4258", "#77747a", "#b8a47a", "#d8c492"), (250, 400))
    fondo += cordillera(71, hz + 60, 300, "#8a8578") + cordillera(72, hz + 140, 180, "#6e6a62")
    medio = _r(-200, hz + 150, W + 400, 1200, "#4a4852")
    medio += atm.niebla(uid, 4, hz + 260, "#b8b0a0", 0.85, 7) + atm.niebla(uid + "b", 9, hz + 520, "#8a8490", 0.6, 6)
    for x0, x1 in ((-200, 60), (960, 1220)):
        medio += _p(f"M {x0} {hz} L {x1} {hz - 60} L {x1 + 30} 1700 L {x0} 1700 Z", "#3a3740", 8)
    return fondo, medio


def _tramo(x0, x1, y, grosor=110, roto_der=False, roto_izq=False):
    """Tramo del puente de piedra; los extremos rotos quedan dentados."""
    der = f"L {x1} {y} l -30 34 l 22 26 l -34 {grosor - 60}" if roto_der else f"L {x1} {y} L {x1} {y + grosor}"
    izq = f"L {x0 + 34} {y + grosor} l -30 -40 l 26 -30 Z" if roto_izq else f"L {x0} {y + grosor} Z"
    g = _p(f"M {x0} {y} {der} {izq}", "#8d8774", 8) + _p(f"M {x0} {y} L {x1} {y} L {x1 - 6} {y + 26} L {x0 + 6} {y + 26} Z", "#b3ab90", 6)
    for x in range(int(x0) + 70, int(x1) - 30, 120):
        g += _p(f"M {x} {y + 30} v {grosor - 36}", "none", 5, "#5e5a4c")
    return g


def S015():
    """General: galopan por el puente, que empieza a partirse."""
    uid, dur = "S015", DUR["S015"]
    fondo, medio = _abismo_fondo(uid, 720)
    pilares = "".join(_p(f"M {x - 46} 1070 L {x + 46} 1070 L {x + 66} 1800 L {x - 66} 1800 Z", "#5e5a4c", 7) for x in (150, 870))
    cae = f'<g>{transforma("translate", [0, 1.5, 2.6], ["0 0", "0 0", "-40 520"], dur, ARRANCA)}{gira(_tramo(-200, 420, 990, 110, roto_der=True), 100, 1040, [0, 1.5, 2.6], [0, 0, -22], dur, ARRANCA)}</g>'
    puente = pilares + cae + _tramo(420, 1240, 990, 110, roto_izq=True)
    grietas = desde(0.9, _p("M 420 990 l 26 34 l -18 22 l 30 40 M 560 992 l -14 30 l 24 18", "none", 9, "#1a1610"), dur, 0.1)
    cascotes = desde(1.3, escombros(15, 330, 1620, 1.35, dur, 12, 120), dur, 0.1)
    yo = f'<g transform="translate(0 0)">{jinete(uid + "j", 0, 0, 1.18, wander(4), paso=0.5, expr="miedo")}</g>'
    yo = mov(yo, [0, dur], ["300 992", "690 992"], dur, "0.3 0.2 0.6 0.9")
    return Plano(uid, dur, capas(fondo, medio + puente + grietas + cascotes + yo), actores=[],
                 atmosfera=atm.polvo(33, 36, "#d8cba0", 600, 1300, 0.8),
                 mover=ciclo("translate", ["0 0", "4 3", "-4 -2", "3 2", "0 0"], 0.3), foco=(600, 850), t_foto=1.8, vineta=0.55)


def S016():
    """Picado cercano: Agro lo lanza a tierra firme y el puente se la lleva."""
    uid, dur = "S016", DUR["S016"]
    fondo = _lienzo(uid, "#6e6a72", "#8a8690", "#2a2634")
    fondo += atm.niebla(uid, 2, 700, "#c8c0b0", 0.7, 6) + atm.niebla(uid + "b", 3, 1150, "#6a6478", 0.8, 6)
    orilla = _p("M 560 620 L 1220 560 L 1220 1800 L 660 1800 L 640 1100 L 600 930 L 640 790 Z", "#6a6456", 10)
    orilla += _p("M 560 620 L 1220 560 L 1220 700 L 600 760 Z", "#a89f82", 9)
    tablero = _p("M -200 880 L 430 800 L 396 860 L 446 910 L 390 960 L 420 1010 L -200 1100 Z", "#8d8774", 9)
    tablero += _p("M -200 880 L 430 800 L 412 836 L -200 920 Z", "#b3ab90", 7)
    yegua = agro(250, 860, 1.55, paso=0.4)
    yegua = gira(yegua, 250, 760, [0, 0.45, 0.8, 2.2], [0, -20, -8, 44], dur, [SUAVE, SUAVE, ARRANCA])
    hunde = f'<g>{transforma("translate", [0, 0.7, 2.4], ["0 0", "0 10", "-70 640"], dur, [SUAVE, ARRANCA])}{gira(tablero, 0, 950, [0, 0.7, 2.4], [0, 0, -17], dur, ARRANCA)}{yegua}</g>'
    pose = Pose(brazo_a=((100, 50), (128, 60)), brazo_b=((80, 60), (100, 70)), mano_a="abierta", mano_b="abierta",
                pierna_a=((26, 40), (10, -40)), pierna_b=((14, -30), (8, -70)), torso=8, cabeza_giro=-30)
    a = Actor(wander(4), pose, Vista(giro=52), "miedo", (-0.8, 0.3), parpadeos=(), borde="#ffe0a0", luz=1)
    vuela = cuerpo(uid + "w", dur, a, Encuadre(0, 250, 0.56))
    vuela = gira(vuela, 0, 40, [0, 0.35, 1.2], [-30, -10, 46], dur, LLEGA)
    vuela = (f'<g>{transforma("translate", [0, 0.35, 0.8, 1.35], ["420 610", "500 520", "620 430", "720 505"], dur, [SUAVE, SUAVE, LLEGA])}'
             f'{vuela}</g>')
    lineas = desde(0.4, _p("M 440 640 Q 560 500 700 470 M 470 720 Q 590 590 700 570", "none", 10, "#f4eeda", 0.8), dur, 0.15, hasta=1.3)
    cascotes = desde(0.7, escombros(19, 300, 1560, 0.75, dur, 18, 200), dur, 0.1)
    return Plano(uid, dur, capas(fondo, orilla + cascotes + hunde + lineas), actores=[(vuela, None)],
                 delante=atm.niebla(uid + "c", 5, 1420, "#8a8498", 0.9, 7),
                 atmosfera=atm.polvo(35, 30, "#d8cba0", 500, 1200, 0.8), foco=(560, 760), t_foto=1.55, vineta=0.62)


def S017():
    """El último coloso cae y en la cresta asoman jinetes."""
    uid, dur = "S017", DUR["S017"]
    fondo = cielo(uid, 800, ("#4a2e48", "#9a5a58", "#e09a62", "#f6d08a"), (512, 660)) + cordillera(81, 830, 210, "#7a5864")
    cae = coloso(uid + "k", 420, 1150, 0.78, paleta_niebla(0.14, "#c08070"), runas=False)
    cae = f'<g>{transforma("translate", [0, 0.4, 2.5], ["0 0", "0 10", "-130 640"], dur, [SUAVE, ARRANCA])}{gira(cae, 420, 1150, [0, 0.4, 2.5], [0, 2, -26], dur, ARRANCA)}</g>'
    cresta = "M -200 900 C 100 880 300 960 520 900 C 700 850 860 800 1220 780 L 1220 1800 L -200 1800 Z"
    jin = ""
    for i, (x, y, s) in enumerate(((640, 862, 0.42), (770, 826, 0.48), (900, 806, 0.54))):
        figura_ = agro(x, y, s, paso=0.6, crin="#1c0c14", espejo=True, fase=i * .2)
        jinete_ = (_p(f"M {x - 14 * s} {y - 186 * s} C {x - 20 * s} {y - 300 * s} {x + 46 * s} {y - 300 * s} {x + 42 * s} {y - 186 * s} Z", "#1c0c14")
                   + _c(x + 12 * s, y - 284 * s, 30 * s, "#1c0c14")
                   + _p(f"M {x - 40 * s} {y - 210 * s} L {x - 26 * s} {y - 420 * s}", "none", 6, "#1c0c14")
                   + _p(f"M {x - 26 * s} {y - 420 * s} l -10 28 l 20 -2 Z", "#e8d8b0"))
        grupo = f'<filter id="{uid}s{i}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0 0 0 0 0.11  0 0 0 0 0.05  0 0 0 0 0.09  0 0 0 1 0"/></filter><g filter="url(#{uid}s{i})">{figura_}</g>{jinete_}'
        jin += desde(0.4 + i * 0.2, mov(grupo, [0, 0.4 + i * 0.2, 1.2 + i * 0.2], ["120 60", "120 60", "0 0"], dur, LLEGA), dur, 0.25)
    medio = cae + desde(0.6, escombros(27, 330, 1330, 0.7, dur, 24, 300), dur, 0.1) + nube_polvo(uid, 340, 1340, 1.1, dur, 11, "#d8a884", 320)
    frente = _p(cresta, "#4a2630", 9) + jin + atm.niebla(uid, 6, 1060, "#e8b088", 0.55, 5)
    piedras = desde(1.4, escombros(29, 250, 1380, 1.4, dur, 8, 200), dur, 0.1)
    return Plano(uid, dur, capas(fondo, medio, ""), actores=[(frente + piedras, None)],
                 atmosfera=atm.polvo(37, 30, "#ffd8a0", 400, 1200, 0.7),
                 mover=transforma("translate", [0, 1.4, 1.5, 1.6, 1.7, 1.85], ["0 0", "0 0", "0 18", "0 -12", "0 8", "0 0"], dur),
                 foco=(560, 800), t_foto=1.6, vineta=0.6)


def lanza(x, y, alto, giro=0):
    g = _p(f"M 0 0 V {-alto}", "none", 16) + _p(f"M 0 0 V {-alto}", "none", 8, "#8a6a44")
    g += _p(f"M 0 {-alto - 64} L 18 {-alto - 10} L 0 {-alto + 4} L -18 {-alto - 10} Z", "#d8d4c4", 6)
    return en(x, y, g, 1, giro)


def antorcha(uid, x, y, s=1.0):
    llama = ("M 0 -10 C -34 -30 -30 -66 -6 -96 C -8 -70 8 -66 10 -82 C 34 -56 34 -28 0 -10 Z")
    return en(x, y, _r(-9, -8, 18, 130, "#6a4428", 5, 4) + atm.brillo(uid + "an", 0, -48, 130, 130, "#ffb050", 0.8)
              + f'<g>{ciclo("scale", ["1 1", "0.9 1.14", "1.08 0.92", "1 1"], 0.45)}{_p(llama, "#ff9a3a", 6)}{_p("M 0 -14 C -16 -26 -12 -46 2 -60 C 16 -44 18 -26 0 -14 Z", "#ffe27a")}</g>', s)


def S018():
    """Plano americano: Lord Emon y su gente llegan."""
    uid, dur = "S018", DUR["S018"]
    fondo = cielo(uid, 760, ("#3a2a48", "#7a4a5a", "#c87c58", "#f0b878"), (820, 620)) + cordillera(91, 800, 200, "#5c3e54")
    medio = loma(92, 860, 40, "#6a4040") + _tramo(-200, 1240, 1400, 130)
    atras = ""
    for i, (x, s, p, g) in enumerate(((165, 0.74, GUERRERO_B, 10), (860, 0.76, GUERRERO, -12), (320, 0.68, GUERRERO, 6), (720, 0.68, GUERRERO_B, -6))):
        fig = figura(f"{uid}g{i}", p, POSES["decidido"].con(brazo_b=((40, 20), (76, 40))), x, 1240 + (40 if i < 2 else 0), s, g, "furia", mirada=(0, 0))
        con_lanza = lanza(x + 108 * s, 1240, 640 * s, 4) + fig
        atras += mov(con_lanza, [0, 0.2 + i * 0.1, 1.0 + i * 0.1], ["0 50", "0 50", "0 0"], dur, LLEGA)
    atras += antorcha(uid + "a", 122, 800, 1.1) + antorcha(uid + "b", 925, 790, 1.1)
    base = POSES["decidido"].con(brazo_a=((18, 4), (10, 14)), brazo_b=((18, 4), (10, 14)))
    senala = base.con(brazo_b=((40, 62), (58, 74)), mano_b="senala", torso=4)
    a = Actor(EMON, base, Vista(giro=-6), "neutral", parpadeos=(), borde="#ffc890", luz=1,
              claves=[(1.2, {}), (1.9, {"pose": senala})])
    enc = encuadrar("americano", a.esqueleto(), x=512, ajuste=0.9, dy=250)
    llega = mov(cuerpo(uid + "e", dur, a, enc), [0, 1.0], ["0 90", "0 0"], dur, LLEGA)
    return Plano(uid, dur, capas(fondo, medio), actores=[(atras, None), (llega, None)],
                 atmosfera=atm.polvo(39, 34, "#ffc890", 400, 1250, 0.8), foco=(512, 720), t_foto=2.4, vineta=0.6,
                 rotulos=[rotulo("LORD EMON", 300, 90, caja="#7fc8b8", t=0.9)])


def S019():
    """El secreto: los dieciséis sellos sujetaban la sombra y se van rompiendo."""
    uid, dur = "S019", DUR["S019"]
    fondo = _lienzo(uid, "#100c1a", "#241a34", "#0a0810")
    for r in (270, 420, 560):
        fondo += _c(512, 790, r, "none", 5, op=0.35, color="#8a7aa8")
    fondo += atm.brillo(uid + "h", 512, 800, 330, 390, "#a874e0", 0.75)
    prisionero = dormin(uid + "d", 512, 1050, 0.5, ojos=False)
    medio = zoom(prisionero, 512, 830, [0, 1.6, 2.6, dur], [0.55, 0.6, 1.05, 1.18], dur, SUAVE)
    medio += desde(2.1, en(512, 1050, "".join(atm.brillo(f"{uid}o{m + 1}", m * 29, -342, 54, 38, "#e8f8ff", 0.95)
                                               + _p(f"M {m * 11} -338 Q {m * 30} -362 {m * 56} -356 Q {m * 42} -332 {m * 11} -338 Z", "#f4fdff")
                                               for m in (-1, 1)), 1.0), dur, 0.3)
    sellos, cadenas = "", ""
    for i in range(16):
        ang = -math.pi / 2 + 2 * math.pi * i / 16
        x, y = 512 + 370 * math.cos(ang), 790 + 420 * math.sin(ang)
        t = 0.45 + ((i * 7) % 16) * 0.14
        cadena = _p(f"M 512 790 L {f(x)} {f(y)}", "none", 9, "#8ff4ff", 0.75) + _p(f"M 512 790 L {f(x)} {f(y)}", "none", 3, "#eaffff")
        cadenas += se_va(t, cadena, dur, 0.15)
        gigante = coloso(f"{uid}m{i}", 0, 66, 0.135, runas=False, ojos=False)
        luz_ = se_va(t, atm.brillo(f"{uid}s{i}", 0, 0, 90, 90, "#8ff4ff", 0.8), dur, 0.15)
        ojos_ = se_va(t, _c(0, -52, 7, "#8ff4ff") + _p("M 0 -30 V 8 M -12 -18 H 12", "none", 7, "#eaffff"), dur, 0.15)
        rota = desde(t, _p("M -10 -76 L 12 -30 L -10 4 L 10 62", "none", 9, "#0a0810"), dur, 0.08)
        sellos += f'<g transform="translate({f(x)} {f(y)})">{luz_}{gigante}{ojos_}{rota}</g>'
    return Plano(uid, dur, capas(fondo, medio), actores=[(cadenas + sellos, None)],
                 delante="".join(destello(0.45 + k * 0.56, dur, "#b8f8ff", 0.14) for k in range(4)),
                 atmosfera=atm.polvo(41, 30, "#c8a8ff", 300, 1300, 0.6), foco=(512, 790), t_foto=2.5, vineta=0.55)


def S020():
    """Contrapicado: la sombra con cuernos se alza detrás de Wander."""
    uid, dur = "S020", DUR["S020"]
    fondo, medio = templo(uid, 1020, luz=False, tono="#2c2038")
    sombra_ = dormin(uid + "d", 570, 1220, 0.85)
    sombra_ = mov(sombra_, [0, 1.3], ["0 620", "0 0"], dur, LLEGA)
    a = Actor(wander(4), POSES["de_pie"].con(cabeza_baja=2), Vista(giro=-18, picado=-8), "determinacion", (0, 0), parpadeos=(),
              borde="#c89aff", luz=1,
              claves=[(1.1, {}), (1.8, {"pose": POSES["de_pie"].con(cabeza_giro=40, cabeza_baja=-12, brazo_a=((34, 14), (22, 34)),
                                                                   brazo_b=((34, 14), (22, 34)), mano_a="abierta", mano_b="abierta"),
                                        "expresion": "miedo", "mirada": (0.8, -0.6)})])
    enc = Encuadre(275, 1520, 0.92)
    return Plano(uid, dur, capas(fondo, medio + sombra_), actores=[(a, enc)],
                 delante="", atmosfera=jirones(9, 512, 1450, 520, 80, 20, 80, 340) + atm.polvo(43, 26, "#c8a8ff", 300, 1200, 0.6),
                 mover=ciclo("translate", ["0 0", "4 2", "-4 -2", "0 0"], 0.4), foco=(540, 560), t_foto=2.3, vineta=0.66,
                 rotulos=[rotulo("LIBRE", 320, 110, caja="#6a3a9a", t=1.5)])


def S021():
    """General: la sombra lo envuelve, lo levanta y le brotan los cuernos."""
    uid, dur = "S021", DUR["S021"]
    fondo = _lienzo(uid, "#160a24", "#3c1c58", "#0a0612")
    medio = atm.brillo(uid + "a", 512, 700, 520, 760, "#a868e0", 0.6)
    medio += _p("M 320 -200 L 704 -200 L 640 1300 L 384 1300 Z", "#0c0616", 0, op=0.9) + jirones(14, 512, 1200, 200, 140, 26, 90, 900)
    cuelga = Pose(brazo_a=((48, -6), (60, 4)), brazo_b=((48, -6), (60, 4)), mano_a="abierta", mano_b="abierta",
                  pierna_a=((10, -4), (6, -24)), pierna_b=((6, 8), (4, -10)), torso=-6, cabeza_baja=16)
    arco = cuelga.con(brazo_a=((84, -16), (112, 0)), brazo_b=((84, -16), (112, 0)), torso=-18, cabeza_baja=-20)
    claves = [(0.3, {}), (1.1, {"pose": arco, "expresion": "dolor"}), (2.0, {}), (2.6, {"pose": arco.con(cabeza_baja=14, torso=-6), "expresion": MONSTRUO})]
    a = Actor(wander(3), cuelga, Vista(giro=8), "miedo", parpadeos=(), claves=list(claves), borde="#c89aff", luz=1)
    b = Actor(wander(5), cuelga, Vista(giro=8), "miedo", parpadeos=(), claves=list(claves), borde="#c89aff", luz=1)
    enc = Encuadre(512, 1180, 1.02)
    ex, ey = enc.punto(b.esqueleto().marca("pecho"))
    negras = "".join(zarcillo(p0, (ex + dx, ey + dy), 0.05 + i * 0.09, dur, 30, 150, 0.7, i * .2) for i, (p0, dx, dy) in enumerate(
        (((-60, 300), -40, -30), ((1080, 300), 40, -30), ((-60, 1150), -30, 80), ((1080, 1150), 30, 80), ((300, 1600), -20, 130), ((724, 1600), 20, 130))))
    fig = cuerpo(uid + "a", dur, a, enc) + desde(1.1, cuerpo(uid + "b", dur, b, enc), dur, 0.5)
    sube = mov(fig, [0, 0.3, 1.6], ["0 60", "0 60", "0 -50"], dur)
    return Plano(uid, dur, capas(fondo, medio + negras), actores=[(sombra(512, 1340, 180, 0.6), None), (sube, None)],
                 delante=destello(1.1, dur, "#d8b8ff", 0.65), atmosfera=jirones(15, 512, 1300, 300, 50, 14, 60, 300),
                 mover=ciclo("translate", ["0 0", "6 -3", "-6 3", "3 2", "0 0"], 0.18), foco=(512, 720), t_foto=2.0, vineta=0.75)


def S022():
    """Picado sobre el estanque: la luz de la espada lo traga y lo sella."""
    uid, dur = "S022", DUR["S022"]
    fondo = _lienzo(uid, "#3a3a46", "#5c5850", "#2a2830")
    for r in (640, 540):
        fondo += _e(512, 800, r, r * 0.82, "none", 6, 0.6, color="#24222a")
    for i in range(16):
        ang = 2 * math.pi * i / 16
        fondo += _p(f"M {f(512 + 480 * math.cos(ang))} {f(800 + 400 * math.sin(ang))} L {f(512 + 900 * math.cos(ang))} {f(800 + 760 * math.sin(ang))}", "none", 5, "#24222a", 0.7)
    estanque = _e(512, 800, 440, 360, "#8a8674", 10) + _e(512, 800, 380, 305, "#bfe8ec", 8) + atm.brillo(uid + "l", 512, 800, 380, 310, "#ffffff", 0.95)
    remolino = ""
    for i in range(6):
        ang = i * 60
        remolino += (f'<path d="M 0 0 C 70 -30 200 -10 260 90 C 290 140 300 200 270 250 C 250 170 180 90 100 66 C 50 52 14 34 0 0 Z" '
                     f'fill="{"#14081e" if i % 2 else "#4a2070"}" transform="rotate({ang})"/>')
    vortice = (f'<g transform="translate(512 800) scale(1 0.82)"><g><animateTransform attributeName="transform" type="rotate" dur="1.8s" '
               f'repeatCount="indefinite" values="0;360"/>{remolino}</g></g>')
    vortice = zoom(vortice, 512, 800, [0, 0.4, 2.2], [1.1, 1.0, 0.2], dur, SUAVE)
    vortice = se_va(2.0, vortice, dur, 0.4)
    preso = Actor(wander(5), Pose(brazo_a=((120, 10), (150, 8)), brazo_b=((120, 10), (150, 8)), mano_a="abierta", mano_b="abierta",
                                 cabeza_baja=-8), Vista(giro=4, picado=30), "dolor", parpadeos=(), respira=False, luz=1)
    cae = cuerpo(uid + "w", dur, preso, Encuadre(0, 190, 0.5))
    cae = (f'<g transform="translate(512 800)"><g>{transforma("scale", [0, 0.5, 2.0], ["1", "0.95", "0.05"], dur, [SUAVE, ARRANCA])}'
           f'<g>{transforma("rotate", [0, 0.5, 2.0], [0, 14, 230], dur, ARRANCA)}{cae}</g></g></g>')
    cae = se_va(1.85, cae, dur, 0.25)
    sella = desde(2.0, _e(512, 800, 380, 305, "#8ff4ff", 0, 0.35) + en(512, 800, runa(uid + "s", 0, 0, 160), 1), dur, 0.25)
    b = Actor(EMON, POSES["de_pie"].con(brazo_b=((30, 80), (20, 96)), mano_b="abierta", torso=12, cabeza_baja=14), Vista(giro=62, picado=14),
              "neutral", parpadeos=(), luz=1, borde="#bff8ff")
    emon = figura("S022e", EMON, b.pose, 195, 1400, 0.7, 62, picado=14)
    vuela = en(0, 0, espada_local(6, True), 0.8, 0)
    vuela = (f'<g>{transforma("translate", [0, 0.25, 0.9], ["270 1020", "340 940", "512 810"], dur, [SUAVE, ARRANCA])}'
             f'{gira(vuela, 0, 0, [0, 0.25, 0.9], [20, 40, 176], dur, SUAVE)}</g>')
    vuela = se_va(0.95, vuela, dur, 0.2)
    return Plano(uid, dur, capas(fondo, estanque + vortice + cae + sella), actores=[(emon, None), (vuela, None)],
                 delante=destello(0.95, dur, "#ffffff", 0.7) + destello(2.0, dur, "#c8fcff", 0.6),
                 atmosfera=motas(45, 512, 850, 340, 200, 30, "#dffcff", 260), foco=(512, 800), t_foto=1.25, vineta=0.62,
                 rotulos=[rotulo("SELLADO", 300, 96, caja="#d8343f", t=2.05)])


def S023():
    """Mono abre los ojos, bañada por la luz."""
    uid, dur = "S023", DUR["S023"]
    fondo, medio = templo(uid, 1000, tono="#6a6258", claraboya=(512, 150))
    haz = rayo_luz(uid, 512, 150, 512, 1300, 120, 430, op=0.55, pulso=2.2)
    mesa = altar(512, 1490, 1.5)
    cerr = POSES["de_pie"].con(cabeza_baja=14, cabeza_ladeo=-8, brazo_a=((8, 10), (-6, 40)), brazo_b=((8, 10), (-6, 40)))
    alza = cerr.con(cabeza_baja=-2, cabeza_ladeo=4)
    a = Actor(MONO, cerr, Vista(giro=-8), CERRADOS, (0, 0), parpadeos=(2.9,), borde="#fff2bc", luz=1,
              claves=[(0.5, {}), (1.4, {"pose": alza, "expresion": PAZ}), (2.3, {}), (2.8, {"mirada": (0.0, -0.05)})])
    enc = encuadrar("primer", a.esqueleto(), x=512, ajuste=0.82, dy=260)
    brillo_ = desde(1.0, atm.brillo(uid + "c", 512, 760, 480, 520, "#fff6d0", 0.45), dur, 1.0)
    return Plano(uid, dur, capas(fondo, medio + haz + brillo_), actores=[(a, enc)],
                 atmosfera=motas(47, 512, 1100, 420, 200, 36, sube=380), foco=(512, 700), t_foto=3.4, vineta=0.55,
                 rotulos=[rotulo("¿Y TÚ?", 320, 110, t=1.9)])


PLANOS = {f.__name__: f for f in (S001, S002, S003, S004, S005, S006, S007, S008, S009, S010, S011, S012, S013, S014, S015,
                                  S016, S017, S018, S019, S020, S021, S022, S023)}


# ================================================================== hojas

HOJAS = ("wander", "mono", "agro", "dormin", "emon", "coloso")


def hoja_personaje(nombre):
    """Retrato de cuerpo entero sobre fondo liso."""
    uid = "h" + nombre
    fondo = _r(-160, -200, W + 320, H + 400, "#e9ebe4")
    if nombre == "wander":
        pose = POSES["decidido"].con(brazo_b=((30, 10), (20, 36)), objeto="espada_arriba", cabeza_baja=2)
        extra = sombra(512, 1340, 250, 0.18) + figura(uid, wander(0), pose, 512, 1340, 1.35, 8, "determinacion")
    elif nombre == "mono":
        extra = sombra(512, 1340, 230, 0.18) + figura(uid, MONO, POSES["de_pie"], 512, 1340, 1.38, 6, PAZ)
    elif nombre == "emon":
        extra = sombra(512, 1340, 250, 0.18) + figura(uid, EMON, POSES["de_pie"], 512, 1340, 1.32, 6)
    elif nombre == "agro":
        extra = sombra(470, 1150, 330, 0.18) + agro(486, 1150, 1.85)
    elif nombre == "dormin":
        fondo = _r(-160, -200, W + 320, H + 400, "#cfc8d8")
        extra = dormin(uid, 512, 1300, 1.0)
    else:
        extra = sombra(512, 1330, 390, 0.18) + coloso(uid, 512, 1330, 0.9)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{fondo}{extra}</svg>'


def main(argv):
    ids = [a for a in argv if a in PLANOS] if argv else list(PLANOS)
    hojas = [a for a in argv if a in HOJAS] if argv else list(HOJAS)
    desconocidos = [a for a in argv if a not in PLANOS and a not in HOJAS]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    SALIDA.mkdir(parents=True, exist_ok=True)
    if ids:
        render.producir([PLANOS[i]() for i in ids], SALIDA, video=False)
    if hojas:
        import tempfile
        with render.Navegador() as nav, tempfile.TemporaryDirectory() as tmp:
            for n in hojas:
                ruta = Path(tmp) / f"{n}.svg"
                ruta.write_text(hoja_personaje(n), encoding="utf-8")
                render.png(nav, ruta, SALIDA / f"{n}.png", 0.5)
                print(n, "ok", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
