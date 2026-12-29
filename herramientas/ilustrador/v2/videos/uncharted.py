"""
«Uncharted 4: la mentira de Sam»: los 19 planos y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/uncharted.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/uncharted.py S003 sam      # solo esos

Salida: data/ilustraciones/uncharted_4_la_historia_de_nathan_drake/
"""
import json
import math
import os
import random
import sys
import tempfile
from pathlib import Path

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))

from v2 import atmosfera as atm, cara, escenarios, manos, render, rig  # noqa: E402
from v2.atmosfera import brillo, humo, niebla, polvo  # noqa: E402
from v2.base import (N, G, T, TINTA, W, H, f, suave, ciclo, transforma, anima, oscuro, claro,  # noqa: E402
                     lerp, escribir, union)
from v2.camara import Encuadre  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo, FUENTE  # noqa: E402

RAIZ = Path(AQUI).parents[3]
NOMBRE = "uncharted_4_la_historia_de_nathan_drake"
TANDA = RAIZ / "data" / "tandas" / "2026-12-31" / NOMBRE
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2)
       for p in json.loads((TANDA / "planos.json").read_text("utf-8"))["planos"]}


# ================================================================== reparto

NATE = Personaje("nate", piel="#e9b08a", pelo=("revuelto", "#6a4126"), ojos="#3d6a86", superior="henley",
                 color="#e4d6b4", interior="#b9a888", pantalon="#5a6248", zapatos="#4a3020",
                 mandibula="cuadrada", corpulencia=1.04, barba="sombra", accesorios=("funda",))
SAM = Personaje("sam", piel="#dea37e", pelo=("engominado", "#3a2418"), ojos="#6a5a32", superior="cuero",
                color="#6e3f22", interior="#3f4a52", pantalon="#34384a", zapatos="#2a1a14",
                mandibula="cuadrada", corpulencia=1.08, barba="recortada", accesorios=("anillo",))
ELENA = Personaje("elena", piel="#f4c6a4", pelo=("coleta", "#eec457"), ojos="#3f8a9a", superior="camiseta",
                  color="#2f8078", pantalon="#8a7a52", zapatos="#5a3a22", mandibula="fina",
                  corpulencia=0.86, accesorios=("pestanas",))
RAFE = Personaje("rafe", piel="#f0c8ac", pelo=("engominado", "#17131a"), ojos="#4a6a5a", superior="abrigo",
                 color="#6a1f34", interior="#f4eee0", pantalon="#26242e", zapatos="#111016",
                 mandibula="fina", corpulencia=0.98, accesorios=("panuelo_oro",))
HIJA = Personaje("hija", piel="#f0bc98", pelo=("melena", "#8a5428"), ojos="#3d6a86", superior="sudadera",
                 color="#e2734a", interior="#f4eee0", pantalon="#3f5a7a", zapatos="#e8e0d0",
                 mandibula="redonda", corpulencia=0.8, accesorios=("pestanas", "pecas"))
MERC = Personaje("merc", piel="#c9906c", pelo=("rapado", "#17110f"), superior="militar", color="#3c4434",
                 interior="#23281e", pantalon="#2a2e22", zapatos="#111008", corpulencia=1.16)
REPARTO = {"nate": NATE, "sam": SAM, "elena": ELENA, "rafe": RAFE, "hija": HIJA}

SONRISA = Expresion(ceja_int=-6, ceja_ext=-8, ceja_arco=10, parpado=0.16, parpado_inf=0.3,
                    boca_ancho=34, comisura_a=-8, comisura_b=-13, boca_abajo=8)
PICARA = Expresion(ceja_int=8, ceja_ext=-12, ceja_arco=8, parpado=0.32, parpado_inf=0.18,
                   boca_ancho=34, comisura_a=2, comisura_b=-16, boca_abajo=6, dientes=0.6)
CULPA = Expresion(ceja_int=-20, ceja_ext=10, ceja_arco=2, parpado=0.42, parpado_ang=-0.35,
                  boca_ancho=25, comisura_a=10, comisura_b=8, boca_arriba=-5, boca_abajo=8, ceno=0.3)
DOLIDA = Expresion(ceja_int=8, ceja_ext=6, ceja_arco=2, parpado=0.34, parpado_ang=0.12,
                   boca_ancho=25, comisura_a=11, comisura_b=11, boca_abajo=5, ceno=0.7)
DUDA = Expresion(ceja_int=-14, ceja_ext=4, ceja_arco=10, parpado=0.14, boca_ancho=26, comisura_a=-3, comisura_b=-10, boca_abajo=7)


# ============================================================= ropa y rasgos
# Lo que la librería no trae (pelo revuelto, coleta, barba recortada, henley
# remangada, funda, anillo, pañuelo) se pinta encima, solo en este proceso. Cada
# forma existe en todas las poses para que SMIL pueda interpolar.

cara._PELOS["revuelto"] = (17, -60, 8)
cara._PELOS["coleta"] = (12, -62, 8)

_torso_base, _brazo_base = rig._torso, rig._brazo
_acc_base, _delante_base = cara._accesorios, cara.pelo_delante
_atras_base, _barba_base = cara.pelo_detras, cara._barba


def _camino(pts, s, dx):
    return [(x + dx * s * k, y) for x, y, k in pts]


def pelo_delante(p, psi, o):
    base = _delante_base(p, psi, o)
    estilo, color = p.pelo
    s = math.sin(psi)
    ver = 1 if math.cos(psi) > -0.2 else 0
    if estilo == "revuelto":
        # mechones desordenados arriba y un flequillo corto que cae a un lado
        q = _camino([(-84, -78, .3), (-92, -112, .3), (-62, -108, .3), (-52, -142, .4), (-24, -122, .4),
                     (2, -150, .5), (22, -124, .5), (54, -142, .5), (60, -114, .5), (94, -112, .3),
                     (86, -76, .5), (60, -66, .8), (48, -84, .8), (26, -52, 1), (12, -80, 1),
                     (-20, -62, 1), (-28, -84, .9), (-60, -66, .7)], s, 50)
        d = suave(q, tension=0.45)
        brillo_ = _camino([(-44, -108, .4), (-6, -122, .5), (44, -110, .6)], s, 50)
        return G(base, N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 0.8,
                         stroke_linejoin="round", opacity=ver),
                 N("path", d=suave(brillo_, cerrado=False), fill="none", stroke=claro(color, 0.32),
                   stroke_width=o, stroke_linecap="round", opacity=ver))
    if estilo == "coleta":
        q = _camino([(-70, -88, .4), (-20, -116, .4), (50, -108, .5), (86, -66, .5), (70, -34, .8),
                     (36, -56, 1), (-4, -50, 1), (-44, -62, 1), (-78, -36, .7)], s, 60)
        return G(base, N("path", d=suave(q, tension=0.8), fill=color, stroke=TINTA, stroke_width=o * 0.8,
                         stroke_linejoin="round", opacity=ver),
                 N("path", d=suave(_camino([(-46, -98, .5), (4, -102, .6), (52, -86, .7)], s, 60), cerrado=False),
                   fill="none", stroke=claro(color, 0.4), stroke_width=o, stroke_linecap="round", opacity=ver))
    return base


def pelo_detras(p, psi):
    estilo, color = p.pelo
    if estilo != "coleta":
        return _atras_base(p, psi)
    s = math.sin(psi)
    lado = -1 if s >= -0.05 else 1
    x0 = -s * 74 + lado * 20
    d = (f"M {f(x0)} -96 C {f(x0 + lado * 96)} -128 {f(x0 + lado * 164)} -46 {f(x0 + lado * 130)} 40 "
         f"C {f(x0 + lado * 112)} 86 {f(x0 + lado * 140)} 118 {f(x0 + lado * 160)} 132 "
         f"C {f(x0 + lado * 84)} 140 {f(x0 + lado * 60)} 76 {f(x0 + lado * 82)} 14 "
         f"C {f(x0 + lado * 92)} -30 {f(x0 + lado * 60)} -52 {f(x0)} -48 Z")
    return G(N("path", d=d, fill=color, stroke=TINTA, stroke_width=7, stroke_linejoin="round"),
             extra=ciclo("rotate", ["0 0 -70", f"{lado * 5} 0 -70", "0 0 -70"], 1.6))


def _barba(p, psi, e):
    if p.barba != "recortada":
        return _barba_base(p, psi, e)
    cx = 80 * math.sin(psi)
    yb = 58 + e.boca_abajo * 0.7
    d = suave([(-118, 24), (-88, 48), (cx - 48, 52), (cx - 22, 40), (cx, 45), (cx + 22, 40),
               (cx + 48, 52), (88, 48), (118, 24), (120, 140), (-120, 140)])
    hueco = suave([(cx - 38, 58), (cx, 49), (cx + 38, 58), (cx + 28, yb + 15), (cx - 28, yb + 15)])
    return N("path", d=d + " " + hueco, fill=oscuro(p.pelo[1], 0.1), fill_rule="evenodd", opacity=0.72)


def _accesorios(p, psi, o):
    hijos = [_acc_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = x + lado * 24 * k
            hijos.append(N("path", d=f"M {f(a)} -12 l {f(lado * 12 * k)} -9 M {f(a)} -3 l {f(lado * 13 * k)} -2",
                           fill="none", stroke=TINTA, stroke_width=o * 0.75, stroke_linecap="round", opacity=vis))
    if "pecas" in ac:
        for lado in (-1, 1):
            for dx, dy in ((0, 27), (13, 35), (-9, 37)):
                x, k, vis = cara._proy(lado * 0.5 + lado * dx / 100, psi, 90)
                hijos.append(N("circle", cx=x, cy=dy, r=3.4, fill="#b06a48", opacity=0.85 * vis))
    return G(*hijos)


def _torso(esq, uid, o, luz):
    base = _torso_base(esq, uid, o, luz)
    ac, p = esq.p.accesorios, esq.p
    extra = []
    if p.superior == "henley":
        extra.append(rig._trazo(esq, [(190, 0), (150, 0), (108, 0)], TINTA, o * 0.7))
        for h in (170, 146, 122):
            q, v = rig._punto_torso(esq, h, 0.11, 1.03)
            extra.append(N("circle", cx=q[0], cy=q[1], r=4.2, fill="#5a4636", opacity=v))
    if "funda" in ac:
        for s in (-1, 1):
            tira = [(194, s * 0.7), (150, s * 0.82), (112, s * 0.98), (80, s * 1.35)]
            extra.append(rig._trazo(esq, tira, TINTA, 22))
            extra.append(rig._trazo(esq, tira, "#6a3c1e", 13))
        (hx, hy), v = rig._punto_torso(esq, 78, -1.0, 1.06)
        extra.append(N("path", d=f"M {f(hx - 17)} {f(hy - 26)} L {f(hx + 17)} {f(hy - 24)} L {f(hx + 11)} {f(hy + 34)} "
                                 f"L {f(hx - 10)} {f(hy + 34)} Z", fill="#7a4622", stroke=TINTA,
                       stroke_width=o * 0.8, stroke_linejoin="round", opacity=v))
        extra.append(N("rect", x=hx - 11, y=hy - 42, width=22, height=20, rx=4, fill="#343847", stroke=TINTA,
                       stroke_width=o * 0.7, opacity=v))
    if "panuelo_oro" in ac:
        (hx, hy), v = rig._punto_torso(esq, 132, 0.62, 1.05)
        extra.append(N("path", d=f"M {f(hx - 16)} {f(hy)} L {f(hx - 4)} {f(hy - 18)} L {f(hx + 3)} {f(hy - 6)} "
                                 f"L {f(hx + 14)} {f(hy - 16)} L {f(hx + 17)} {f(hy)} Z", fill="#f0c23b",
                       stroke=TINTA, stroke_width=o * 0.6, stroke_linejoin="round", opacity=v))
        extra.append(rig._trazo(esq, [(188, -0.42), (140, -0.12), (100, 0)], "#e8b93a", 6))
    return G(base, G(*extra, clip_path=f"url(#{uid}t)"))


def _brazo(esq, n, o, luz):
    p = esq.p
    if p.superior == "henley":
        g = _brazo_base(esq, n, o, luz)          # manga larga, fundida con el hombro
        c, m = (esq.proy(q) for q in esq.brazos3[n][1:])
        C, M = (c[0], c[1]), (m[0], m[1])
        anc = 0.55 + 0.45 * p.corpulencia
        r_c, r_m = 21 * anc * c[2], 16 * anc * m[2]
        # remangada: el puño de la muñeca se cambia por el antebrazo desnudo y la vuelta al codo
        g.hijos[-2] = union([(lerp(C, M, 0.42), r_c * 0.82, M, r_m * 1.02)], p.piel, o * 0.8,
                            sombra=(oscuro(p.piel, 0.22), -luz * 0.5, 0.25))
        # la vuelta de la manga: una banda cruzada al brazo, bajo el codo
        d = math.hypot(M[0] - C[0], M[1] - C[1]) or 1
        ux, uy = (M[0] - C[0]) / d, (M[1] - C[1]) / d
        x, y, a = C[0] + (M[0] - C[0]) * 0.3, C[1] + (M[1] - C[1]) * 0.3, r_c * 0.72
        g.hijos[-1:-1] = [union([((x - uy * a, y + ux * a), r_c * 0.36, (x + uy * a, y - ux * a), r_c * 0.36)],
                                oscuro(p.color, 0.1), o * 0.6)]
        return g
    g = _brazo_base(esq, n, o, luz)
    if "anillo" in p.accesorios and n == "b":
        c, m = (esq.proy(q) for q in esq.brazos3[n][1:])
        d = math.hypot(m[0] - c[0], m[1] - c[1]) or 1
        x, y = m[0] + (m[0] - c[0]) / d * 25, m[1] + (m[1] - c[1]) / d * 25
        g.hijos.append(N("circle", cx=x, cy=y, r=7, fill="#f4c83e", stroke=TINTA, stroke_width=o * 0.5))
    return g


rig._torso, rig._brazo = _torso, _brazo
cara._accesorios, cara.pelo_delante, cara.pelo_detras, cara._barba = _accesorios, pelo_delante, pelo_detras, _barba


# ============================================================ piezas comunes

def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return escenarios._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return escenarios._rect(x, y, w, h, fill, borde, rx, extra, op)


def _c(x, y, r, fill, borde=0, extra="", op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def _e(x, y, rx, ry, fill, borde=0, op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{f(op)}"/>'


def _t(x, y, texto, tam, color="#ffffff", borde=0, giro=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke"' if borde else ""
    g = f' transform="rotate({giro} {f(x)} {f(y)})"' if giro else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{FUENTE}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}{g}>{texto}</text>')


def _lienzo(uid, *colores):
    paradas = [(i / (len(colores) - 1), c) for i, c in enumerate(colores)]
    return escenarios._grad(f"{uid}bg", paradas) + _r(-160, -200, W + 320, H + 400, f"url(#{uid}bg)")


def _mueve(dur, tiempos, valores, contenido, curva="0.16 1 0.3 1"):
    return f'<g>{transforma("translate", tiempos, valores, dur, curva)}{contenido}</g>'


def _aparece(dur, t, contenido, largo=0.25, hasta=1):
    return f'<g opacity="0">{anima("opacity", [0, t, min(dur, t + largo)], [0, 0, hasta], dur)}{contenido}</g>'


def _destello(t, dur, color="#fff0c0", pico=0.7):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.05, t + 0.32], [0, 0, pico, 0], dur)}</rect>')


def estrella(x, y, r1, r2, n, color, borde=0, giro=0.0):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n + giro
        r = r1 if i % 2 == 0 else r2
        pts.append(f"{f(x + r * math.cos(a))} {f(y + r * math.sin(a))}")
    return _p("M " + " L ".join(pts) + " Z", color, borde)


def fogonazo(uid, x, y, t, dur, r=90):
    nucleo = estrella(x, y, r, r * 0.42, 9, "#ffd23e", 7) + estrella(x, y, r * 0.55, r * 0.26, 7, "#fffbe8")
    return (f'<g opacity="0">{anima("opacity", [0, t, t + 0.04, t + 0.2, t + 0.32], [0, 0, 1, 0.9, 0], dur)}'
            + brillo(uid, x, y, r * 3, r * 3, "#ffcf5a", 0.85) + nucleo + "</g>")


def cuerpo(uid, dur, actor, enc):
    """Un actor suelto (con su propio prefijo de ids) para componerlo a mano."""
    return Plano(uid, dur)._actor(0, actor, enc)


def en(actor, x, y, s):
    """Encuadre que pone el centro de la cabeza (pose final) en (x, y)."""
    c = actor.esqueleto().marca("cabeza")
    return Encuadre(x - c[0] * s, y - c[1] * s, s)


def silueta(uid, contenido, color):
    r, g, b = (int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return (f'<defs><filter id="{uid}sil" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB">'
            f'<feColorMatrix type="matrix" values="0 0 0 0 {r:.3f}  0 0 0 0 {g:.3f}  0 0 0 0 {b:.3f}  0 0 0 1 0"/>'
            f'</filter></defs><g filter="url(#{uid}sil)">{contenido}</g>')


def sombra(x, y, rx, op=0.35):
    return _e(x, y + 6, rx, rx * .14, "#0a0610", 0, op)


def antebrazo(codo, muneca, manga, piel, s, forma="abierta", espejo=1):
    """Antebrazo y mano en coordenadas del lienzo, para pasar por delante."""
    o = 5.5 * s
    ang = math.atan2(muneca[1] - codo[1], muneca[0] - codo[0])
    return escribir([G(union([(codo, 34 * s, muneca, 20 * s)], manga, o, sombra=(oscuro(manga, .3), 0, .5)),
                       manos.mano(forma, muneca, ang, espejo, s, piel, o, oscuro(piel, .2)))])


def llama(x, y, s, fase=0.0):
    partes = ""
    for d, c, p in (("M -60 0 C -70 -60 -30 -80 -28 -140 C 0 -100 4 -120 14 -180 C 34 -110 76 -80 60 0 Z", "#e0591c", .55),
                    ("M -38 0 C -44 -40 -14 -54 -10 -96 C 8 -66 18 -76 24 -108 C 34 -70 48 -50 38 0 Z", "#f7a02a", .42),
                    ("M -20 0 C -22 -24 -4 -32 0 -58 C 10 -34 24 -26 20 0 Z", "#ffe16a", .34)):
        partes += f'<g>{ciclo("scale", ["1 1", "0.9 1.18", "1.08 0.9", "1 1"], p, fase)}{_p(d, c, 5 if c == "#e0591c" else 0)}</g>'
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{partes}</g>'


def moneda(x, y, r, giro=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)})">' + _e(0, 0, r, r * .62, "#f2bc2e", 5)
            + _e(0, -2, r * .62, r * .34, "#ffdd6a") + "</g>")


def monton(x, y, w, h, semilla, n=60):
    """Montículo de oro: la masa y encima monedas sueltas."""
    rnd = random.Random(semilla)
    out = _p(f"M {f(x - w)} {f(y)} C {f(x - w * .6)} {f(y - h * 1.3)} {f(x + w * .5)} {f(y - h * 1.5)} {f(x + w)} {f(y)} Z",
             "#d99a1c", 7)
    for _ in range(n):
        u, v = rnd.uniform(-.9, .9), rnd.random()
        out += moneda(x + u * w, y - (1 - u * u) * h * v, rnd.uniform(15, 24), rnd.uniform(-35, 35))
    for i in range(5):
        bx, by = x + rnd.uniform(-.6, .6) * w, y - rnd.uniform(.3, .8) * h
        out += destello_oro(bx, by, rnd.uniform(14, 26), i * 0.37)
    return out


def destello_oro(x, y, r, fase):
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{ciclo("scale", ["0 0", "1 1", "0 0"], 1.4, fase)}'
            + estrella(0, 0, r, r * .22, 4, "#fffbe0") + "</g></g>")


def cruz_avery(x, y, s=1.0, giro=0):
    """La cruz de Avery: oro, remates redondos, gema roja."""
    cuerpo_ = ("M -20 -120 H 20 V -52 H 78 V -12 H 20 V 120 H -20 V -12 H -78 V -52 H -20 Z")
    out = _p(cuerpo_, "#f2bc2e", 9) + _p("M -8 -110 V 108 M -68 -32 H 68", borde=7, color="#ffdf74")
    for px, py in ((0, -124), (-82, -32), (82, -32), (0, 124)):
        out += _c(px, py, 19, "#f2bc2e", 8)
    out += _c(0, -32, 21, "#c02a3c", 8) + _c(-6, -39, 6, "#ffb0b8")
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{out}</g>'


def calavera(x, y, s, color="#5a3a22"):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
            + _p("M -60 40 L 60 100 M 60 40 L -60 100", borde=16, color=color)
            + _p("M -48 0 C -52 -68 52 -68 48 0 C 48 22 30 26 28 44 H -28 C -30 26 -48 22 -48 0 Z", "#f0e2bc", 8, color)
            + _c(-19, -4, 12, color) + _c(19, -4, 12, color) + _p("M 0 12 l -8 14 h 16 Z", color) + "</g>")


def pergamino(x, y, w, h, giro=0, interior=""):
    d = (f"M {f(-w / 2)} {f(-h / 2 + 18)} Q {f(-w / 4)} {f(-h / 2 - 8)} 0 {f(-h / 2 + 10)} T {f(w / 2)} {f(-h / 2 + 6)} "
         f"L {f(w / 2 - 12)} 0 L {f(w / 2)} {f(h / 2 - 14)} Q {f(w / 4)} {f(h / 2 + 12)} 0 {f(h / 2 - 6)} T "
         f"{f(-w / 2)} {f(h / 2 - 2)} L {f(-w / 2 + 14)} {f(h * .1)} Z")
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)})">' + _p(d, "#1a0e10", 0, op=.35)
            + _p(d, "#e8cf94", 9) + _p(f"M {f(-w / 2 + 40)} {f(-h / 2 + 40)} H {f(w / 2 - 44)} V {f(h / 2 - 40)} "
                                      f"H {f(-w / 2 + 40)} Z", borde=4, color="#b9955a") + interior + "</g>")


def isla_mapa(x, y, s):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
            + _p("M -90 10 C -100 -50 -40 -40 -20 -66 C 20 -90 50 -40 86 -36 C 110 0 70 30 40 36 C 0 70 -70 50 -90 10 Z",
                 "#b9b46a", 6) + "</g>")


def aspa(x, y, r, color="#b8242c", ancho=18):
    d = f"M {f(x - r)} {f(y - r)} L {f(x + r)} {f(y + r)} M {f(x + r)} {f(y - r)} L {f(x - r)} {f(y + r)}"
    return _p(d, borde=ancho + 9, color=TINTA) + _p(d, borde=ancho, color=color)


def retrato(uid, p, x, y, s, expr="neutral", psi=0.0, mirada=(0, 0)):
    """Busto para fotos y retratos: hombros y cabeza del personaje."""
    hombros = _p("M -130 190 C -128 108 -60 92 0 92 C 60 92 128 108 130 190 Z", p.color, 9)
    cab = escribir([G(cara.pelo_detras(p, psi), cara.cabeza(p, psi, expr, mirada, uid, 6.5, -1))])
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{hombros}{cab}</g>'


def palmera(x, y, alto, giro=1, color="#2f7a48", tronco="#8a5a34", fase=0.0):
    tx, ty = x + giro * alto * .16, y - alto
    out = _p(f"M {f(x - 20)} {f(y)} Q {f(x - 6)} {f(y - alto * .55)} {f(tx - 9)} {f(ty)} L {f(tx + 11)} {f(ty)} "
             f"Q {f(x + 26)} {f(y - alto * .55)} {f(x + 24)} {f(y)} Z", tronco, 7)
    hojas = ""
    for i, (dx, dy) in enumerate(((-.42, .06), (-.3, -.18), (0, -.27), (.3, -.18), (.44, .08), (-.22, .2), (.24, .22))):
        ex, ey = tx + dx * alto, ty + dy * alto
        cx, cy = tx + dx * alto * .4, ty + dy * alto * .4 - alto * .17
        hojas += _p(f"M {f(tx)} {f(ty)} Q {f(cx)} {f(cy)} {f(ex)} {f(ey)} Q {f(cx + 8)} {f(cy + alto * .13)} {f(tx)} {f(ty + 14)} Z",
                    claro(color, .1) if i % 2 else color, 6)
    return (out + f'<g>{ciclo("rotate", [f"-2 {f(tx)} {f(ty)}", f"2 {f(tx)} {f(ty)}", f"-2 {f(tx)} {f(ty)}"], 3.0, fase)}'
            + hojas + _c(tx - 14, ty + 14, 17, "#7a4a24", 6) + _c(tx + 18, ty + 16, 17, "#7a4a24", 6) + "</g>")


def capas(fondo, medio="", frente=""):
    return escenarios.Capas(fondo, medio, frente)


# ================================================================ escenarios

def buhardilla(uid, puerta=None, reliquias=True):
    """El desván de los recuerdos: tejado de madera, ventana redonda y reliquias."""
    f_ = [_lienzo(uid, "#8a4a30", "#c9804a", "#a86238")]
    for x in range(-140, 1200, 110):
        f_.append(_p(f"M {x} -200 V 1120", borde=6, color="#7a4028", op=.55))
    m = []
    # ventana redonda con atardecer
    m.append(brillo(uid, 512, 470, 430, 380, "#ffd27a", .75))
    m.append(_c(512, 470, 150, "#ffcf6a", 0) + _c(512, 520, 62, "#fff1c0")
             + _p("M 363 500 Q 450 470 520 505 T 661 490", borde=8, color="#e8904a")
             + _c(512, 470, 150, "none", 26) + _c(512, 470, 150, "none").replace('fill="none"', 'fill="none" stroke="#6a3a22" stroke-width="14"')
             + _p("M 512 320 V 620 M 362 470 H 662", borde=14))
    # vigas del tejado
    m.append(_p("M -160 470 L 512 40 L 1184 470 L 1184 -220 L -160 -220 Z", "#4a2418", 10))
    m.append(_p("M -160 470 L 512 40 L 1184 470", borde=44) + _p("M -160 470 L 512 40 L 1184 470", borde=28, color="#7a4428"))
    if reliquias:
        for y in (700, 880):
            for x0 in (-60, 760):
                m.append(_r(x0, y, 330, 24, "#6a3a22", 7, 5))
        m.append(_p("M 84 700 L 96 640 C 70 620 74 570 118 566 C 162 570 166 620 140 640 L 152 700 Z", "#f2bc2e", 7)
                 + _c(104, 600, 8, TINTA) + _c(132, 600, 8, TINTA))                   # ídolo de oro
        m.append(_p("M 196 700 C 160 670 168 620 204 612 L 200 590 H 232 L 228 612 C 264 620 272 670 236 700 Z", "#3f8a86", 7))
        m.append(_c(840, 660, 38, "#d9b25a", 8) + _c(840, 660, 24, "#f4eee0", 4) + _p("M 828 672 L 854 646", borde=7, color="#c02a3c"))
        m.append(_r(910, 610, 74, 90, "#e8cf94", 7, 4) + aspa(948, 656, 14, ancho=8))
        m.append(cruz_avery(120, 828, .38))
        for i, c in enumerate(("#8a2f3a", "#2f5a7a", "#6a7a3a", "#8a6a2a")):
            m.append(_r(820 + i * 34, 804 - i * 5 % 14, 30, 76 + i * 5 % 14, c, 6))
    if puerta:
        x = puerta
        m.append(_r(x - 190, 430, 380, 800, "#3a1c14", 10, 12))
        m.append(_r(x - 160, 462, 320, 768, "#ffe4a0", 8))
        m.append(brillo(uid + "p", x, 760, 380, 560, "#fff0b8", .85))
    m.append(_r(-160, 1120, W + 320, 700, "#6a3a24", 9))
    for y in (1180, 1260, 1370):
        m.append(_p(f"M -160 {y} H 1184", borde=5, color="#4a2416"))
    fr = (_r(-90, 1310, 300, 300, "#8a5a30", 10, 8) + _p("M -70 1330 L 190 1500 M 190 1330 L -70 1500", borde=12, color="#6a3c1e")
          + _r(840, 1370, 300, 300, "#7a4a28", 10, 8) + _p("M 862 1390 H 1100", borde=12, color="#5a3018"))
    return capas("".join(f_), "".join(m), fr)


def carcel(uid, hz=900, focos=True):
    """Patio de la prisión de noche: muro, alambre, torre y focos que barren."""
    f_ = [_lienzo(uid, "#0b1232", "#1c2a58", "#34467a")]
    rnd = random.Random(8)
    for _ in range(36):
        f_.append(_c(rnd.uniform(0, W), rnd.uniform(0, 520), rnd.uniform(1.2, 2.8), "#fff6dc", op=rnd.uniform(.4, 1)))
    f_.append(_c(850, 300, 52, "#f3f1dc") + brillo(uid, 850, 300, 170, 170, "#cfd9ff", .45))
    m = [_r(-160, hz - 330, W + 320, 340, "#4a4f72", 9), escenarios.ladrillos(uid, -150, hz - 320, W + 300, 320, "#474c70", "#353a5a", 1.2)]
    for x in range(-90, 1100, 190):
        m.append(_r(x, hz - 230, 80, 106, "#141830", 7, 6) + _p(f"M {x + 26} {hz - 230} v 106 M {x + 54} {hz - 230} v 106", borde=7, color="#8a90b8"))
    alambre = "".join(f"M {x} {hz - 350} a 26 26 0 1 1 30 0 " for x in range(-150, 1180, 40))
    m.append(_p(alambre + f"M -160 {hz - 340} H 1190", borde=5, color="#aab0d0"))
    # torre de vigilancia
    m.append(_p(f"M 50 {hz - 330} L 80 {hz - 540} M 220 {hz - 330} L 190 {hz - 540} M 66 {hz - 440} L 206 {hz - 440}", borde=18)
             + _r(52, hz - 640, 168, 104, "#2a2f4e", 8, 6) + _r(72, hz - 620, 128, 46, "#ffd77a", 5)
             + _p(f"M 30 {hz - 638} L 136 {hz - 712} L 242 {hz - 638} Z", "#1c2038", 8))
    if focos:
        for i, (x, y, a, b) in enumerate(((136, hz - 590, -8, 26), (990, hz - 500, 34, -6))):
            sx = 1 if x < 500 else -1
            haz = (_p(f"M {x} {y} L {x + sx * 1200} {y + 320} L {x + sx * 1200} {y + 640} Z", "#fff6c0", op=.2)
                   + brillo(uid, x, y, 90, 90, "#fff6c0", .95))
            m.append(f'<g>{ciclo("rotate", [f"{a} {x} {y}", f"{b} {x} {y}", f"{a} {x} {y}"], 2.6, i)}{haz}</g>')
    m.append(_r(-160, hz, W + 320, H - hz + 260, "#2a2d46", 9))
    for y, x in ((hz + 70, 120), (hz + 170, 640), (hz + 300, 300), (hz + 420, 800)):
        m.append(_e(x, y, 150, 17, "#3c4066"))
    fr = _p("M -120 1330 L 190 1310 L 230 1620 L -120 1620 Z", "#0a0c1c", 9) + _p("M 880 1360 L 1150 1340 V 1620 H 850 Z", "#0a0c1c", 9)
    return capas("".join(f_), "".join(m), fr)


def arco_ruina(x, y, w, h, color):
    d = (f"M {x} {y} V {y - h + 50} L {x + 16} {y - h} L {x + 40} {y - h + 26} L {x + 60} {y - h + 6} L {x + 70} {y - h * .66} "
         f"Q {x + w / 2} {y - h * 1.02} {x + w - 70} {y - h * .66} L {x + w - 52} {y - h + 40} L {x + w - 20} {y - h + 16} "
         f"L {x + w} {y - h + 70} V {y} H {x + w - 70} V {y - h * .46} Q {x + w / 2} {y - h * .86} {x + 70} {y - h * .46} V {y} Z")
    out = _p(d, color, 8)
    for i in range(1, int(h // 70)):
        out += _p(f"M {x + 6} {y - i * 70} h 56 M {x + w - 62} {y - i * 70 - 30} h 56", borde=5, color=oscuro(color, .35))
    return out


def escocia(uid, hz=900):
    """Ruinas de una catedral escocesa entre niebla verde."""
    f_ = [_lienzo(uid, "#34564e", "#6f9a7c", "#c9d8a0"), brillo(uid, 720, 430, 420, 340, "#f4f0b8", .7),
          _p(f"M -160 {hz - 120} L 120 {hz - 330} L 330 {hz - 190} L 600 {hz - 380} L 880 {hz - 210} L 1190 {hz - 320} V {hz} H -160 Z", "#4f7a66", 0, op=.8)]
    m = [arco_ruina(-70, hz + 10, 340, 560, "#8a9488"), arco_ruina(690, hz + 10, 400, 490, "#7a857c"),
         niebla(uid, 4, hz - 120, "#c8f0b0", .7, 6), arco_ruina(350, hz - 40, 250, 300, "#97a294"),
         _r(-160, hz, W + 320, H - hz + 260, "#4a6a3c", 9)]
    rnd = random.Random(6)
    for _ in range(46):
        x, y = rnd.uniform(-60, 1080), rnd.uniform(hz + 20, 1500)
        m.append(_p(f"M {f(x - 14)} {f(y)} l 6 -30 l 8 24 l 6 -36 l 8 42", borde=5, color="#7a9a4a"))
    for x, y in ((130, hz + 50), (900, hz + 90)):
        m.append(_p(f"M {x - 34} {y} V {y - 90} Q {x} {y - 130} {x + 34} {y - 90} V {y} Z", "#a0a89c", 7)
                 + _p(f"M {x} {y - 96} v 46 M {x - 18} {y - 80} h 36", borde=6))
    m.append(niebla(uid, 9, hz + 40, "#b8e8a0", .55, 5))
    fr = _p("M -120 1340 Q 60 1250 190 1370 L 250 1620 H -120 Z", "#1f3428", 10) + _p("M 850 1400 Q 990 1270 1150 1360 V 1620 H 800 Z", "#1f3428", 10)
    return capas("".join(f_), "".join(m), fr)


def bodega(uid, hz=900):
    """El vientre del barco pirata: cuadernas, cañones, oro y fuego."""
    f_ = [_lienzo(uid, "#2a0e14", "#7a2a18", "#d86a20"), brillo(uid, 512, 560, 640, 560, "#ffb030", .75)]
    m = []
    for x in range(-150, 1200, 150):
        m.append(_p(f"M {x} -200 V {hz}", borde=8, color="#3a1610", op=.7))
    for x in (-20, 1044):
        s = 1 if x < 500 else -1
        d = f"M {x} -200 C {x + s * 40} 300 {x + s * 40} 700 {x + s * 110} {hz}"
        m.append(_p(d, borde=96) + _p(d, borde=76, color="#6a3418"))
    m.append(_r(-160, 250, W + 320, 66, "#5a2a14", 9))
    m.append(llama(190, hz - 10, 2.5, .1) + llama(850, hz - 20, 2.9, .4) + llama(420, hz - 60, 1.4, .2) + llama(640, hz - 50, 1.7, .6))
    m.append(humo(uid, 190, hz - 400, "#2a141a", 6, 500, 2.6, 1.7) + humo(uid, 860, hz - 450, "#2a141a", 6, 500, 3.0, 1.9))
    m.append(_r(-160, hz, W + 320, H - hz + 260, "#4a2210", 9))
    for y in (hz + 90, hz + 210, hz + 360):
        m.append(_p(f"M -160 {y} H 1190", borde=6, color="#2a1008"))
    m.append(monton(70, hz + 70, 270, 190, 3, 50) + monton(960, hz + 60, 290, 220, 5, 56))
    fr = monton(-20, 1520, 300, 210, 7, 40) + monton(1040, 1530, 320, 240, 11, 40) + llama(990, 1390, 1.1, .7)
    return capas("".join(f_), "".join(m), fr)


def lluvia_oro(semilla, dur, n=16):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, p, d = rnd.uniform(80, 940), rnd.uniform(1.1, 1.9), rnd.uniform(0, 1.8)
        out += (f'<g transform="translate({f(x)} 0)"><g>'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(p)}s" begin="-{f(d)}s" '
                f'repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.45 0 0.8 0.6" values="0 -80;{f(rnd.uniform(-60, 60))} 1400"/>'
                + moneda(0, 0, rnd.uniform(14, 24), rnd.uniform(-40, 40)) + "</g></g>")
    return out


def playa(uid, hz=800):
    """La casa en la playa al atardecer."""
    f_ = [_lienzo(uid, "#5a3f86", "#e86a6a", "#ffb35a", "#ffd98a"), brillo(uid, 300, hz - 40, 460, 340, "#ffe29a", .9),
          _c(300, hz - 20, 120, "#fff0b0")]
    for i, (y, x) in enumerate(((300, 180), (420, 700), (520, 360))):
        f_.append(f'<g opacity=".55">{ciclo("translate", ["0 0", "36 0", "0 0"], 6, i)}' + _e(x, y, 190, 20, "#ffd0b0") + _e(x + 80, y + 22, 130, 15, "#ffd0b0") + "</g>")
    m = [_r(-160, hz, W + 320, 190, "#3f6a9a", 7)]
    rnd = random.Random(12)
    for i in range(40):
        x, y = rnd.uniform(-60, 1040), rnd.uniform(hz + 14, hz + 170)
        m.append(f'<path d="M {f(x)} {f(y)} h {f(rnd.uniform(30, 80))}" stroke="{"#ffd98a" if 140 < x < 460 else "#8fc0e0"}" stroke-width="6" stroke-linecap="round">'
                 f'{ciclo("translate", ["0 0", "24 0", "0 0"], rnd.uniform(1.6, 2.8), i * .1)}</path>')
    m.append(_p(f"M -160 {hz + 190} Q 420 {hz + 150} 1190 {hz + 200} V 1800 H -160 Z", "#e8b86a", 9))
    m.append(_p(f"M -160 {hz + 195} Q 420 {hz + 155} 1190 {hz + 205}", borde=14, color="#fff0d8"))
    # la casa sobre pilotes
    for x in (660, 760, 880, 970):
        m.append(_r(x, hz + 70, 22, 190, "#6a3c24", 6))
    m.append(_r(620, hz - 190, 420, 280, "#3f9a94", 9) + _p(f"M 590 {hz - 180} L 830 {hz - 340} L 1070 {hz - 180} Z", "#8a3a34", 9)
             + _r(670, hz - 120, 96, 110, "#ffe29a", 8) + _r(830, hz - 120, 100, 210, "#6a3c24", 8)
             + _p(f"M 718 {hz - 120} v 110 M 670 {hz - 66} h 96", borde=6) + _r(590, hz + 80, 470, 30, "#8a5a34", 7)
             + brillo(uid + "v", 718, hz - 66, 110, 110, "#ffe29a", .8))
    m.append(palmera(90, hz + 260, 620, 1, "#2a5a46", "#6a3c2a", .4))
    fr = palmera(1100, 1620, 520, -1, "#1c3a34", "#3a2018", 1.1)
    return capas("".join(f_), "".join(m), fr)


# =================================================================== planos

def S001():
    """Gancho: Nate se vuelve y en el umbral, a contraluz, está su hermano."""
    u, dur = "S001", DUR["S001"]
    esc = buhardilla(u, puerta=740, reliquias=True)
    sp = POSES["de_pie"].con(brazo_a=((14, 0), (8, 6)), brazo_b=((14, 0), (8, 6)))
    s_ = Actor(SAM, sp, Vista(giro=-10), "neutral", parpadeos=(), respira=False)
    sam = cuerpo(u + "s", dur, s_, en(s_, 750, 640, .98))
    sam = silueta(u, sam, "#24101c")
    sam = _aparece(dur, 1.6, _mueve(dur, [0, 1.6, 2.8], ["90 0", "90 0", "0 0"], sam), .45)
    base = POSES["de_pie"].con(cabeza_baja=8, cabeza_giro=-22)
    n = Actor(NATE, base, Vista(giro=-6), "neutral", (-0.5, 0.2), borde="#ffcf6a", luz=1, parpadeos=(0.7,),
              claves=[(0.15, {}), (0.7, {"pose": base.con(cabeza_giro=4, cabeza_baja=2), "mirada": (0.1, 0)}), (1.7, {}),
                      (2.2, {"pose": base.con(cabeza_giro=34, cabeza_baja=-5, torso=-4), "expresion": "sorpresa",
                             "mirada": (0.95, -0.05)})])
    enc = en(n, 340, 720, 1.9)
    return Plano(u, dur, esc, actores=[(sam, None), (n, enc)],
                 atmosfera=polvo(1, 40, "#ffe9a8", 220, 1300, .85) + _destello(1.62, dur, "#fff4c8", .45),
                 rotulos=[rotulo("NATHAN DRAKE", 320, 82, t=0.3)], vineta=.62, foco=(470, 720), t_foto=3.4)


def S002():
    """General: Nate guarda la aventura en un baúl y Elena le coge del brazo."""
    u, dur = "S002", DUR["S002"]
    esc = buhardilla(u)
    np_ = POSES["de_pie"].con(brazo_b=((34, 8), (44, 14)), mano_b="relajada", cabeza_giro=14, cabeza_ladeo=5)
    n = Actor(NATE, np_.con(brazo_a=((20, 40), (-10, 70)), mano_a="sujeta", cabeza_giro=-16, cabeza_baja=12), Vista(giro=14),
              "neutral", (-.4, .5), borde="#ffcf6a", luz=1,
              claves=[(0.5, {}), (1.2, {"pose": np_.con(cabeza_baja=2), "expresion": SONRISA, "mirada": (.7, 0)})])
    ep = POSES["de_pie"].con(brazo_a=((30, 12), (38, 28)), mano_a="relajada", cabeza_giro=-14, cabeza_ladeo=-6)
    e = Actor(ELENA, ep.con(cabeza_giro=0, brazo_a=((8, 0), (6, 6))), Vista(giro=-14), "feliz", (-.6, 0), borde="#ffcf6a",
              luz=1, fase=.7, claves=[(1.1, {}), (1.9, {"pose": ep, "expresion": SONRISA})])
    enc_n, enc_e = en(n, 355, 650, 1.02), en(e, 640, 685, 1.02)
    # el baúl de las aventuras, que se cierra
    baul = (_r(140, 1070, 320, 150, "#8a4a24", 10, 14) + _p("M 140 1110 H 460 M 206 1070 V 1220 M 394 1070 V 1220", borde=14, color="#d9a53a")
            + _r(276, 1090, 48, 52, "#f2bc2e", 8, 8))
    tapa = (f'<g>{transforma("rotate", [0, 0.6, 1.2], ["-62 140 1070", "-62 140 1070", "0 140 1070"], dur, "0.55 0 0.85 0.4")}'
            + _p("M 134 1076 Q 140 996 300 990 Q 460 996 466 1076 Z", "#9a5a2c", 10) + _p("M 206 1076 V 1000 M 394 1076 V 1000", borde=14, color="#d9a53a") + "</g>")
    tesoro = moneda(230, 1062, 24) + moneda(290, 1056, 26, 20) + cruz_avery(372, 1040, .42, 24) + destello_oro(250, 1040, 26, .2)
    d = "M 0 34 C -70 -10 -52 -62 -20 -58 C -8 -56 -2 -48 0 -38 C 2 -48 8 -56 20 -58 C 52 -62 70 -10 0 34 Z"
    amor = f'<g transform="translate(505 470)"><g>{ciclo("scale", ["1 1", "1.14 1.14", "1 1"], 0.9)}{_p(d, "#e8455a", 8)}</g></g>'
    anillos = _mueve(dur, [0, 2.0, 2.6], ["0 40", "0 40", "0 0"], _aparece(dur, 2.0, amor))
    return Plano(u, dur, esc, actores=[(n, enc_n), (e, enc_e), (tesoro + tapa + baul + anillos, None)],
                 atmosfera=polvo(2, 34, "#ffe9a8", 220, 1300, .85),
                 rotulos=[rotulo("ELENA", 300, 82, caja="#f0c23b", t=1.6, x=660)], vineta=.6, foco=(500, 760), t_foto=2.9)


def S003():
    """Contrapicado: Sam entra por la puerta, sonrisa de hermano mayor."""
    u, dur = "S003", DUR["S003"]
    esc = buhardilla(u, puerta=512, reliquias=True)
    base = POSES["de_pie"].con(brazo_a=((18, 0), (8, 8)), brazo_b=((18, 0), (8, 8)), cabeza_baja=2)
    saluda = base.con(brazo_b=((74, 16), (150, 24)), mano_b="abierta", cabeza_ladeo=-8, ladeo=-3)
    s = Actor(SAM, base, Vista(giro=10, picado=-13), PICARA, borde="#fff0b0", luz=1, parpadeos=(1.3,),
              claves=[(0.2, {}), (0.95, {"pose": saluda}), (1.4, {}), (1.75, {"pose": saluda.con(brazo_b=((66, 16), (170, 24)))}),
                      (2.1, {"pose": saluda})])
    enc = en(s, 505, 650, 1.55)
    entra = f'{transforma("scale", [0, 0.8, dur], ["0.9", "1", "1.04"], dur, "0.16 1 0.3 1")}'
    sombra_ = _p("M 360 1180 L 660 1180 L 900 1600 H 130 Z", "#2a1008", op=.4)
    cont = f'<g transform="translate(512 900)"><g>{entra}<g transform="translate(-512 -900)">{cuerpo(u + "s", dur, s, enc)}</g></g></g>'
    return Plano(u, dur, esc, actores=[(sombra_ + cont, None)],
                 atmosfera=polvo(3, 40, "#fff0b8", 250, 1300, .9),
                 rotulos=[rotulo("SAM DRAKE", 310, 90, caja="#f0c23b", t=0.45)], vineta=.66, foco=(512, 650), t_foto=1.75)


def S004():
    """Detalle: la foto de los dos hermanos, con su cinta de luto, en las manos de Nate."""
    u, dur = "S004", DUR["S004"]
    f_ = [atm.mesa(u, "#8a5230") if hasattr(atm, "mesa") else _lienzo(u, "#8a5230", "#5a3018")]
    foto = (_r(-330, -300, 660, 560, "#7a4a22", 11, 16) + _r(-292, -262, 584, 484, "#d8b878", 6)
            + _c(0, -110, 190, "#ecd8a0")
            + retrato(u + "rn", NATE, 130, -10, 1.12, SONRISA, -.22)
            + retrato(u + "rs", SAM, -130, -34, 1.18, PICARA, .22)
            + _r(-292, 172, 584, 50, "#f4eee0", 6) + _t(0, 210, "SAM Y NATE", 40, "#5a3018"))
    cinta = _p("M 150 -302 L 232 -302 L 334 -196 L 334 -112 Z", "#14101a", 7)
    foto_g = (f'<g transform="translate(512 700)"><g>{transforma("rotate", [0, 0.5, dur], ["-9", "-3", "-1"], dur, "0.16 1 0.3 1")}'
              f'<g>{transforma("scale", [0, 0.5, dur], ["0.86", "0.95", "1.02"], dur, "0.16 1 0.3 1")}{foto}{cinta}</g></g></g>')
    manos_ = (antebrazo((-190, 1330), (190, 945), NATE.color, NATE.piel, 2.1, "sujeta", 1)
              + antebrazo((1214, 1330), (835, 945), NATE.color, NATE.piel, 2.1, "sujeta", -1))
    manos_ = f'<g>{ciclo("translate", ["0 0", "4 -7", "-3 3", "0 0"], 1.9)}{manos_}</g>'
    return Plano(u, dur, capas("".join(f_)), actores=[(foto_g + manos_, None)],
                 atmosfera=polvo(4, 26, "#ffe9b0", 220, 1300, .7),
                 rotulos=[rotulo("15 AÑOS", 300, 96, color="#ffffff", caja="#c8323c", t=1.3)], vineta=.7,
                 foco=(512, 700), t_foto=2.7)


def S005():
    """Gran general: la fuga de la cárcel de Panamá bajo los focos."""
    u, dur = "S005", DUR["S005"]
    esc = carcel(u, 880)
    corre = POSES["correr"]
    actores = []
    for i, (p, x, y, s, expr) in enumerate(((SAM, 640, 1120, .6, "determinacion"), (NATE, 400, 1170, .66, "miedo"))):
        a = Actor(p, corre, Vista(giro=66), expr, borde="#fff0b0", luz=1, parpadeos=(), respira=False, fase=i * .3,
                  claves=[(t, {"pose": q}) for t, q in zip((0.22, 0.44, 0.66, 0.88, 1.1, 1.32, 1.54, 1.76, 1.98, 2.2, 2.42, 2.64, 2.86),
                                                           ((corre.espejo(), corre) * 7))])
        luz = _e(x, y + 6, 120, 26, "#fff6c0", 0, .35) + sombra(x, y, 80)
        actores.append((_mueve(dur, [0, dur], [f"{-170 - i * 30} 0", "130 0"], luz + cuerpo(u + f"c{i}", dur, a, Encuadre(x, y, s)),
                               "0.3 0.2 0.7 0.8"), None))
    sirena = (f'<rect width="{W}" height="{H}" fill="#e0303a" opacity="0">'
              f'<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="0;0.16;0"/></rect>')
    return Plano(u, dur, esc, actores=actores, atmosfera=sirena + polvo(5, 18, "#cfd9ff", 500, 1300, .6),
                 rotulos=[rotulo("PANAMÁ", 330, 100, color="#ffffff", caja="#2f7fd0", t=0.3)], vineta=.66,
                 foco=(512, 900), t_foto=1.54)


def S006():
    """Sobre el hombro de Nate: fogonazos arriba y la silueta de Sam que cae a la oscuridad."""
    u, dur = "S006", DUR["S006"]
    f_ = [_lienzo(u, "#060a20", "#131d44", "#27325c"), brillo(u, 600, 620, 420, 500, "#dfe8ff", .7),
          _c(600, 600, 250, "#8aa0d8", op=.35)]
    m = []
    # la azotea y, debajo, el vacío
    m.append(_p("M -160 930 H 380 L 420 990 V 1700 H -160 Z", "#1c2140", 10) + _p("M 760 900 H 1190 V 1700 H 720 L 730 960 Z", "#1c2140", 10))
    for x in range(-140, 370, 90):
        m.append(_p(f"M {x} 930 v -96", borde=13, color="#0c1028"))
    m.append(_p("M -160 846 H 370", borde=13, color="#0c1028"))
    # silueta de Sam cayendo hacia atrás
    cae = POSES["de_pie"].con(brazo_a=((110, 20), (150, 30)), brazo_b=((96, 40), (128, 40)), mano_a="abierta", mano_b="abierta",
                              pierna_a=((20, 46), (10, -20)), pierna_b=((14, 16), (8, -40)), torso=-22, cabeza_baja=-10)
    s = Actor(SAM, cae, Vista(giro=14), "dolor", parpadeos=(), respira=False, borde="#cfe0ff", luz=1, penumbra=.5)
    pel = s.esqueleto().marca("cintura")
    fig = cuerpo(u + "s", dur, s, Encuadre(-pel[0] * .86, -pel[1] * .86, .86))
    cae_g = (f'<g>{transforma("translate", [0, 0.6, dur], ["590 700", "594 712", "640 1150"], dur, "0.55 0 0.85 0.5")}'
             f'<g>{transforma("rotate", [0, 0.6, dur], ["-6", "14", "62"], dur, "0.45 0 0.8 0.6")}{fig}</g></g>')
    tiros = (fogonazo(u + "f1", 150, 520, 0.2, dur, 74) + fogonazo(u + "f2", 930, 640, 0.5, dur, 62)
             + fogonazo(u + "f3", 110, 700, 0.85, dur, 56))
    # Nate de espaldas, estirando el brazo
    np_ = POSES["de_pie"].con(brazo_a=((104, 24), (116, 30)), mano_a="abierta", torso=10, ladeo=8)
    n = Actor(NATE, POSES["de_pie"].con(brazo_a=((20, 20), (30, 40))), Vista(giro=154), "miedo", penumbra=.3,
              borde="#dfe8ff", luz=1, parpadeos=(), claves=[(0.1, {}), (0.75, {"pose": np_}), (1.3, {}),
                                                         (1.8, {"pose": np_.con(torso=22, cabeza_baja=8)})])
    enc = en(n, 300, 880, 1.38)
    return Plano(u, dur, capas("".join(f_), "".join(m)), actores=[(tiros + cae_g, None), (n, enc)],
                 atmosfera=_destello(0.22, dur, "#fff4d0", .28) + _destello(0.52, dur, "#fff4d0", .2)
                 + humo(u, 170, 520, "#8a90b0", 5, 220, 1.8, .8) + polvo(6, 24, "#cfd9ff", 250, 1200, .6),
                 mover=transforma("translate", [0, 0.2, 0.28, 0.36, 0.5, 0.58, 0.7], ["0 0", "0 0", "-12 6", "9 -5", "0 0", "7 4", "0 0"], dur),
                 vineta=.8, foco=(600, 700), t_foto=0.92)


def S007():
    """Sam, en plano medio tras los barrotes, con la sombra del capo encima."""
    u, dur = "S007", DUR["S007"]
    f_ = [_lienzo(u, "#1c2448", "#4a4a6a", "#6a5a5a"), escenarios.ladrillos(u, -160, -200, W + 320, 1500, "#5a5a7a", "#3c3c5c", 1.7)]
    f_.append(brillo(u, 330, 620, 520, 520, "#ffcf8a", .6))
    # la sombra del capo: sombrero, puro y dedo que señala
    capo = ("M 640 1200 L 650 760 C 660 690 700 660 740 650 C 706 620 700 560 710 520 L 640 510 C 650 486 690 478 716 476 "
            "C 718 390 750 372 800 372 C 850 372 882 390 884 476 C 910 478 950 486 960 510 L 890 520 C 900 560 894 620 862 650 "
            "C 960 670 1000 720 1020 800 V 1200 Z M 700 760 L 500 700 L 420 690 L 424 660 L 520 660 L 720 690 Z")
    sombra_c = (_p(capo, "#0c0818", op=.74) + _p("M 712 590 L 640 602", borde=16, color="#0c0818")
                + _c(636, 603, 11, "#ff7a2a") + humo(u, 630, 590, "#c9cbd6", 4, 200, 2.4, .6))
    f_.append(_mueve(dur, [0, 0.9, 1.9, dur], ["260 40", "260 40", "0 0", "-30 0"], _aparece(dur, 0.9, sombra_c, .6), "0.3 0 0.3 1"))
    base = POSES["hablar"].con(cabeza_ladeo=-4)
    a = Actor(SAM, base.con(brazo_a=((12, 10), (20, 40))), Vista(giro=18), "neutral", (.2, 0), borde="#ffcf8a", luz=-1,
              claves=[(0.2, {}), (0.8, {"pose": base}), (1.4, {"pose": base.con(brazo_a=((26, 30), (66, 76)), cabeza_ladeo=6), "expresion": CULPA}),
                      (2.2, {}), (2.8, {"pose": base.con(brazo_a=((20, 20), (30, 50)), cabeza_giro=26), "expresion": "miedo", "mirada": (.95, -.1)})])
    enc = en(a, 360, 640, 1.6)
    barrotes = ""
    for x in (40, 196, 828, 984):
        barrotes += _p(f"M {x} -200 V 1700", borde=40) + _p(f"M {x - 6} -200 V 1700", borde=12, color="#8a90b0")
    barrotes += _r(-160, 1200, W + 320, 60, "#3a3c58", 9)
    return Plano(u, dur, capas("".join(f_)), actores=[(a, enc)], delante=barrotes,
                 atmosfera=polvo(7, 30, "#ffe0b0", 220, 1300, .6), vineta=.7, foco=(420, 650), t_foto=3.0)


def S008():
    """Detalle: el mapa de Avery, la cruz, el oro y una daga clavada en la foto de Sam."""
    u, dur = "S008", DUR["S008"]
    f_ = [_lienzo(u, "#7a4424", "#5a2c18")]
    for x in range(-100, 1200, 170):
        f_.append(_p(f"M {x} -200 V 1700", borde=7, color="#3a1a0c"))
    f_.append(brillo(u, 512, 620, 640, 640, "#ffd07a", .7))
    interior = (isla_mapa(-180, 120, 1.3) + isla_mapa(200, -200, 1.0) + calavera(-190, -170, 1.15)
                + _p("M -130 -90 C 0 -60 -80 60 40 90 C 140 110 130 0 220 40", borde=10, color="#8a3a22")
                .replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="22 20"')
                + aspa(230, 60, 40))
    mapa = _mueve(dur, [0, 0.45], ["-90 60", "0 0"], pergamino(512, 690, 780, 640, -4, interior))
    cruz = _mueve(dur, [0, 0.2, 0.7], ["0 -90", "0 -90", "0 0"], cruz_avery(315, 840, 1.0, -18) + destello_oro(352, 750, 40, .2))
    foto = (f'<g transform="translate(720 850) rotate(9)">' + _r(-130, -150, 260, 300, "#f4eee0", 9, 8)
            + _r(-108, -130, 216, 216, "#c9a870", 5) + f'<clipPath id="{u}fc"><rect x="-108" y="-130" width="216" height="216"/></clipPath>'
            + f'<g clip-path="url(#{u}fc)">' + retrato(u + "rs", SAM, 0, -20, .82, "miedo") + "</g>" + _t(0, 130, "SAM", 44, "#3a1a0c") + "</g>")
    daga = (_p("M -16 -10 L 16 -10 L 8 110 L 0 134 L -8 110 Z", "#dfe6f0", 7) + _r(-58, -34, 116, 26, "#d9a53a", 7, 9)
            + _r(-17, -128, 34, 96, "#4a1c1c", 7, 8) + _c(0, -142, 20, "#d9a53a", 7))
    daga = (f'<g transform="translate(810 665) rotate(20)"><g>'
            f'{transforma("translate", [0, 1.15, 1.35, 1.45, 1.55], ["120 -900", "120 -900", "0 12", "0 -6", "0 0"], dur, "0.55 0 0.85 0.4")}{daga}</g></g>')
    monedas = "".join(moneda(x, y, r, g) for x, y, r, g in ((130, 1010, 46, 10), (200, 1080, 40, -20), (100, 1120, 34, 30),
                                                             (900, 1100, 44, -14), (850, 470, 30, 22), (930, 540, 26, -30), (520, 1090, 38, 8)))
    return Plano(u, dur, capas("".join(f_)), actores=[(mapa + cruz + foto + daga + monedas, None)],
                 atmosfera=_destello(1.34, dur, "#ff5a3a", .35) + polvo(8, 26, "#ffe9b0", 220, 1300, .7),
                 mover=transforma("translate", [0, 1.35, 1.42, 1.5, 1.6], ["0 0", "0 0", "-10 8", "7 -4", "0 0"], dur),
                 rotulos=[rotulo("HENRY AVERY", 300, 86, color="#ffffff", caja="#7a2c24", t=0.3)], vineta=.66,
                 foco=(512, 700), t_foto=2.2)


def S009():
    """Americano: Nate le cuenta una mentira a Elena mientras Sam espera en la ventana."""
    u, dur = "S009", DUR["S009"]
    f_ = [_lienzo(u, "#c98a52", "#e8b070", "#b9744a")]
    for x in range(-100, 1150, 120):
        f_.append(_p(f"M {x} -200 V 1100", borde=30, color="#f0c088", op=.35))
    # ventana por la que asoma Sam
    f_.append(_r(330, 560, 360, 410, "#2a2448", 0) + brillo(u, 512, 700, 220, 240, "#ff9a7a", .5))
    sp = POSES["de_pie"].con(brazo_b=((36, 30), (164, 40)), mano_b="abierta", cabeza_ladeo=-6)
    s = Actor(SAM, sp, Vista(giro=4), PICARA, borde="#ff9a7a", luz=1, parpadeos=(1.4,),
              claves=[(1.6, {}), (2.1, {"pose": sp.con(brazo_b=((60, 20), (150, 30)), cabeza_ladeo=8)}), (2.6, {"pose": sp})])
    sam = cuerpo(u + "s", dur, s, en(s, 510, 725, .66))
    f_.append(f'<clipPath id="{u}vent"><rect x="330" y="560" width="360" height="410"/></clipPath>'
              f'<g clip-path="url(#{u}vent)">' + _mueve(dur, [0, 0.9, 1.7], ["240 0", "240 0", "0 0"], sam) + "</g>")
    f_.append(_r(330, 560, 360, 410, "none", 26) + _r(330, 560, 360, 410, "none").replace('fill="none"', 'fill="none" stroke="#f4e4c8" stroke-width="12"'))
    m = [_r(-160, 1100, W + 320, 700, "#7a4a2c", 9)]
    for y in (1180, 1300):
        m.append(_p(f"M -160 {y} H 1190", borde=5, color="#5a3018"))
    base = POSES["hablar"].con(cabeza_giro=18)
    n = Actor(NATE, base.con(brazo_a=((10, 0), (8, 6))), Vista(giro=30), SONRISA, (.6, 0), borde="#ffd08a", luz=-1,
              claves=[(0.2, {}), (0.8, {"pose": base.con(brazo_a=((30, 24), (80, 60)))}),
                      (1.5, {"pose": base.con(brazo_a=((20, 0), (168, 10)), mano_a="abierta", cabeza_ladeo=8), "mirada": (-.5, -.6)}),
                      (2.6, {}), (3.2, {"pose": base.con(brazo_a=((20, 30), (60, 70)), cabeza_giro=16), "mirada": (.7, 0)})])
    ep = POSES["brazos_cruzados"].con(cabeza_giro=-16, cabeza_ladeo=-6)
    e = Actor(ELENA, POSES["de_pie"].con(cabeza_giro=-14), Vista(giro=-30), "neutral", (-.6, 0), borde="#ffd08a", luz=-1, fase=.8,
              claves=[(1.0, {}), (1.8, {"pose": ep, "expresion": SONRISA})])
    enc_n, enc_e = en(n, 275, 700, 1.2), en(e, 750, 735, 1.2)
    # el globo con la mentira: un trabajo aburrido en un barco grúa
    globo = (_p("M 270 250 H 760 Q 790 250 790 280 V 480 Q 790 510 760 510 H 420 L 320 566 L 344 510 H 270 Q 240 510 240 480 V 280 Q 240 250 270 250 Z", "#fdfaf0", 9)
             + _r(290, 440, 460, 34, "#4a90c0", 0) + _p("M 360 440 L 390 400 H 560 L 590 440 Z", "#c8503c", 7)
             + _r(430, 366, 70, 34, "#e8e4da", 6) + _p("M 520 400 V 300 L 640 290 M 640 290 V 350", borde=10)
             + _r(620, 348, 40, 34, "#d9a53a", 6) + _t(515, 294, "", 10))
    aspa_ = _aparece(dur, 2.9, _r(330, 326, 370, 104, "#fdfaf0", 0, op=.6) + '<g transform="rotate(-9 515 380)">'
                     + _r(318, 326, 394, 104, "none", 0, 16).replace('fill="none"', 'fill="none" stroke="#c8242c" stroke-width="14"')
                     + _t(515, 404, "MENTIRA", 68, "#c8242c") + "</g>", .12)
    globo = (f'<g transform="translate(320 566)"><g>{transforma("scale", [0, 0.6, 0.95], ["0", "0", "1"], dur, "0.34 0.9 0.4 1")}'
             f'<g transform="translate(-320 -566)">{_aparece(dur, 0.6, globo, 0.2)}{aspa_}</g></g></g>')
    return Plano(u, dur, capas("".join(f_), "".join(m)), actores=[(n, enc_n), (e, enc_e), (globo, None)],
                 atmosfera=polvo(9, 24, "#ffe9b0", 220, 1300, .7), vineta=.58, foco=(512, 700), t_foto=3.15)


def S010():
    """El viaje en el mapa: Escocia, Madagascar y la isla, con los perseguidores detrás."""
    u, dur = "S010", DUR["S010"]
    f_ = [_lienzo(u, "#3f6a7a", "#2a4a66")]
    for y in range(140, 1500, 90):
        for x in range(-60, 1100, 200):
            f_.append(_p(f"M {x + (y % 180) // 2} {y} q 24 -18 48 0 q 24 18 48 0", borde=6, color="#6a9aa8", op=.45))

    def parada(x, y, t, contenido, nombre, cielo):
        cid = f"{u}p{int(x)}"
        d = (f'<clipPath id="{cid}"><circle cx="0" cy="0" r="146"/></clipPath>' + _c(8, 10, 154, "#0c1c28", op=.5)
             + _c(0, 0, 146, cielo) + f'<g clip-path="url(#{cid})">{contenido}</g>'
             + _c(0, 0, 146, "none").replace('fill="none"', f'fill="none" stroke="{TINTA}" stroke-width="22"')
             + _c(0, 0, 146, "none").replace('fill="none"', 'fill="none" stroke="#f4e4b8" stroke-width="11"')
             + _r(-138, 112, 276, 62, "#f0c23b", 7, 12) + _t(0, 156, nombre, 38, "#ffffff", 8))
        return (f'<g transform="translate({x} {y})"><g>{transforma("scale", [0, t, t + 0.35], ["0.25", "0.25", "1"], dur, "0.34 0.9 0.4 1")}'
                f'{_aparece(dur, t, d, 0.15)}</g></g>')

    esco = (arco_ruina(-120, 90, 170, 190, "#8a9488") + arco_ruina(50, 90, 110, 130, "#7a857c")
            + _r(-160, 80, 320, 90, "#4a6a3c") + niebla(u + "e", 3, 70, "#c8f0b0", .8, 3))
    baobab = "".join(f'<g transform="translate({x} 90) scale({s})">' + _p("M -30 0 C -20 -50 -24 -90 -16 -130 H 16 C 24 -90 20 -50 30 0 Z", "#8a4a30", 8)
                     + _e(-34, -140, 40, 22, "#3f7a3a", 7) + _e(34, -144, 40, 22, "#3f7a3a", 7) + _e(0, -158, 36, 22, "#4f8a42", 7) + "</g>"
                     for x, s in ((-62, .9), (64, .68)))
    mada = _c(60, -60, 34, "#fff0b0") + _r(-160, 80, 320, 90, "#c87a38") + baobab
    isla = (_p("M -110 90 L -20 -80 L 20 -80 L 110 90 Z", "#4a6a4a", 8) + _p("M -30 -60 L -20 -80 L 20 -80 L 32 -58 L 8 -46 Z", "#e8e4da", 5)
            + palmera(-90, 96, 120, 1) + palmera(96, 100, 100, -1) + _r(-160, 90, 320, 90, "#3f8aa8"))
    ruta = "M 300 410 C 500 260 720 420 700 640 C 710 880 520 960 340 870"
    linea = (f'<path d="{ruta}" fill="none" stroke="{TINTA}" stroke-width="24" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100">'
             f'{anima("stroke-dashoffset", [0, 0.1, 2.9], [100, 100, 0], dur, "0.3 0.2 0.5 1")}</path>'
             f'<path d="{ruta}" fill="none" stroke="#ffd23e" stroke-width="12" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100">'
             f'{anima("stroke-dashoffset", [0, 0.1, 2.9], [100, 100, 0], dur, "0.3 0.2 0.5 1")}</path>')

    def viajero(retraso, contenido):
        return (f'<g opacity="0">{anima("opacity", [0, retraso, retraso + 0.2], [0, 0, 1], dur)}'
                f'<animateMotion dur="{f(dur)}s" fill="freeze" calcMode="spline" keyTimes="0;{f(retraso / dur)};1" '
                f'keyPoints="0;0;{f(1 if retraso < .5 else .77)}" keySplines="0.3 0.2 0.5 1;0.3 0.2 0.5 1" path="{ruta}"/>{contenido}</g>')

    hermanos = (_c(0, 0, 76, "#f0c23b", 9) + f'<clipPath id="{u}h"><circle r="70"/></clipPath><g clip-path="url(#{u}h)">'
                + retrato(u + "vs", SAM, -30, 6, .42, "determinacion", .2) + retrato(u + "vn", NATE, 30, 14, .42, "miedo", -.2) + "</g>")
    ellos = viajero(0.1, hermanos)
    malos = viajero(1.0, _c(0, 0, 56, "#c8323c", 9) + _r(-32, -8, 64, 30, "#16121e", 0, 9) + _p("M -18 -8 L -8 -28 H 16 L 24 -8 Z", "#16121e")
                    + _c(-18, 24, 11, "#16121e", 4) + _c(18, 24, 11, "#16121e", 4))
    medio = (linea + malos + parada(300, 410, 0.15, esco, "ESCOCIA", "#8ab89a") + parada(700, 640, 1.0, mada, "MADAGASCAR", "#f0a868")
             + parada(340, 870, 2.0, isla, "LA ISLA", "#8ad0e8"))
    brujula = (f'<g transform="translate(800 1110)">' + _c(0, 0, 90, "#f4e4b8", 9) + f'<g>{ciclo("rotate", ["-18", "22", "-18"], 2.2)}'
               + _p("M 0 -70 L 18 0 H -18 Z", "#c8323c", 7) + _p("M 0 70 L 18 0 H -18 Z", "#2a3450", 7) + "</g>" + _c(0, 0, 10, "#d9a53a", 5) + "</g>")
    return Plano(u, dur, capas("".join(f_), brujula), actores=[(medio + ellos, None)], vineta=.6,
                 foco=(512, 640), t_foto=4.0)


def S011():
    """Contrapicado: Rafe Adler, con sus mercenarios entre la niebla."""
    u, dur = "S011", DUR["S011"]
    esc = escocia(u, 960)
    matones = []
    for i, (x, desde) in enumerate(((180, -200), (850, 200))):
        a = Actor(MERC, POSES["arma_baja"], Vista(giro=24 if x < 500 else -24), "neutral", parpadeos=(), respira=False)
        g = silueta(u + f"m{i}", cuerpo(u + f"m{i}", dur, a, Encuadre(x, 1130, .74)), "#1c332c")
        matones.append((_mueve(dur, [0, 0.3 + i * .2, 1.4 + i * .2], [f"{desde} 0", f"{desde} 0", "0 0"], g), None))
    base = POSES["de_pie"].con(brazo_a=((14, 0), (8, 6)), brazo_b=((14, 0), (8, 6)), cabeza_baja=-4)
    soberbio = POSES["brazos_cruzados"].con(cabeza_baja=-9, cabeza_ladeo=9, ladeo=-3)
    r = Actor(RAFE, base, Vista(giro=-16, picado=-13), "neutral", (-.3, .5), borde="#d8ffb0", luz=1, parpadeos=(1.7,),
              claves=[(0.15, {}), (0.9, {"pose": soberbio, "expresion": "desprecio", "mirada": (.1, .3)}), (2.0, {}),
                      (2.5, {"pose": soberbio.con(cabeza_ladeo=-6, cabeza_giro=14), "mirada": (.6, .3)})])
    enc = en(r, 520, 650, 1.5)
    nb = f'<g>{niebla(u, 21, 1150, "#c8f0b0", .6, 5)}</g>'
    return Plano(u, dur, esc, actores=matones + [(r, enc)], atmosfera=nb + polvo(11, 26, "#e8ffc0", 300, 1300, .7),
                 mover=transforma("translate", [0, 0.6, dur], ["0 60", "0 8", "0 -14"], dur, "0.16 1 0.3 1"),
                 rotulos=[rotulo("RAFE ADLER", 310, 90, color="#ffffff", caja="#7a1f3a", t=0.5)], vineta=.66,
                 foco=(512, 650), t_foto=2.8)


def S012():
    """Sobre el hombro de Nate: Elena lo ha encontrado y lo mira dolida."""
    u, dur = "S012", DUR["S012"]
    esc = escenarios.desenfocar(escocia(u, 900), u, 5)
    base = POSES["de_pie"].con(brazo_a=((10, 0), (6, 6)), brazo_b=((10, 0), (6, 6)))
    cruza = POSES["brazos_cruzados"].con(cabeza_ladeo=-7, cabeza_baja=4, cabeza_giro=-8)
    e = Actor(ELENA, base, Vista(giro=-18), "sorpresa", (-.6, 0), borde="#d8ffb0", luz=1, parpadeos=(2.4,),
              claves=[(0.3, {}), (1.1, {"pose": cruza, "expresion": DOLIDA}), (2.4, {}),
                      (3.0, {"pose": cruza.con(cabeza_ladeo=9, cabeza_giro=14, cabeza_baja=10), "mirada": (.3, .5), "expresion": "tristeza"})])
    enc_e = en(e, 660, 660, 1.34)
    llega = _mueve(dur, [0, 0.8], ["150 0", "0 0"], cuerpo(u + "e", dur, e, enc_e))
    np_ = POSES["de_pie"].con(cabeza_baja=2)
    n = Actor(NATE, np_, Vista(giro=150), "miedo", penumbra=.25, borde="#d8ffb0", luz=1, parpadeos=(),
              claves=[(1.2, {}), (1.9, {"pose": np_.con(cabeza_baja=18, torso=8, brazo_a=((10, 10), (20, 40)))})])
    enc_n = en(n, 215, 800, 1.6)
    return Plano(u, dur, esc, actores=[(llega, None), (n, enc_n)],
                 atmosfera=niebla(u, 31, 1180, "#b8e8a0", .5, 4) + polvo(12, 20, "#e8ffc0", 300, 1200, .6),
                 rotulos=[rotulo("¿UN TRABAJO, EH?", 320, 68, color="#ffffff", caja="#2f8078", t=1.4, x=540)],
                 vineta=.64, foco=(600, 660), t_foto=2.3)


def S013():
    """Primer plano: Sam confiesa, la mirada al suelo."""
    u, dur = "S013", DUR["S013"]
    f_ = [_lienzo(u, "#1a0c1c", "#4a1c28", "#8a3a20"), brillo(u, 800, 640, 560, 660, "#ff9a3a", .7),
          brillo(u, 120, 900, 380, 420, "#5a6ad0", .4)]
    for i, (x, y) in enumerate(((100, 1250), (940, 1230), (860, 1400))):
        f_.append(llama(x, y, 1.6, i * .3))
    base = POSES["de_pie"].con(cabeza_baja=4)
    s = Actor(SAM, base, Vista(giro=14), "neutral", (0, 0), borde="#ff9a3a", luz=1, parpadeos=(0.6, 2.2),
              claves=[(0.2, {}), (1.0, {"pose": base.con(cabeza_baja=18, cabeza_ladeo=9), "expresion": CULPA, "mirada": (-.3, .8)}),
                      (1.9, {}), (2.6, {"pose": base.con(cabeza_baja=8, cabeza_ladeo=-3, cabeza_giro=-8), "mirada": (-.55, .05)})])
    enc = en(s, 512, 650, 2.7)
    return Plano(u, dur, escenarios.desenfocar(capas("".join(f_)), u, 4), actores=[(s, enc)],
                 atmosfera=polvo(13, 34, "#ffb050", 220, 1300, .85), vineta=.74, foco=(512, 700), t_foto=3.0)


def capo_carton(uid):
    """El capo que nunca existió: una figura de cartón con su palo detrás."""
    d = ("M -150 0 L -140 -250 C -130 -300 -90 -320 -52 -326 C -76 -346 -82 -380 -78 -404 L -128 -412 C -120 -430 -90 -436 -70 -438 "
         "C -70 -500 -50 -520 0 -520 C 50 -520 70 -500 70 -438 C 90 -436 120 -430 128 -412 L 78 -404 C 82 -380 76 -346 52 -326 "
         "C 90 -320 130 -300 140 -250 L 150 0 Z")
    return (_p("M -16 -10 V 150", borde=34, color="#c89a5a") + _p(d, "#c89a5a", 0) + _p(d, borde=26, color="#e8c890")
            + _p(d, borde=10) + f'<g transform="scale(0.9) translate(0 -20)">' + _p(d, "#1c1426") + "</g>"
            + _t(0, -150, "?", 190, "#f4e4c8", 14) + _t(0, -40, "CAPO", 62, "#ffffff", 12))


def S014():
    """Dos en plano americano: Nate furioso y Sam con las manos abiertas; el capo cae."""
    u, dur = "S014", DUR["S014"]
    esc = bodega(u, 930)
    capo = (f'<g transform="translate(512 940)"><g>{transforma("rotate", [0, 0.25, 0.55, 0.75, 1.25], ["0", "-5", "4", "-3", "22"], dur, "0.55 0 0.85 0.4")}'
            f'<g transform="translate(0 -10) scale(0.94)">{capo_carton(u)}</g></g></g>')
    sp = POSES["de_pie"].con(brazo_a=((24, 34), (62, 66)), brazo_b=((24, 34), (62, 66)), mano_a="abierta", mano_b="abierta",
                             cabeza_baja=10, cabeza_giro=14, torso=4)
    s = Actor(SAM, sp.con(brazo_a=((10, 0), (8, 6)), brazo_b=((10, 0), (8, 6))), Vista(giro=28), CULPA, (.6, .2), borde="#ffb040",
              luz=1, claves=[(0.3, {}), (1.0, {"pose": sp}), (2.0, {}), (2.6, {"pose": sp.con(cabeza_baja=18, torso=-4), "mirada": (.2, .8)})])
    grita = POSES["senalar"].espejo().con(brazo_a=((48, 58), (72, 56)), torso=8, cabeza_giro=-16, cabeza_baja=4,
                                          brazo_b=((20, 0), (10, 10)), mano_b="puno")
    n = Actor(NATE, POSES["decidido"].con(cabeza_giro=-14), Vista(giro=-24), "sorpresa", (-.6, 0), borde="#ffb040", luz=-1, fase=.6,
              claves=[(0.8, {}), (1.45, {"pose": grita, "expresion": "furia"}), (2.4, {}),
                      (2.9, {"pose": grita.con(torso=14, brazo_a=((52, 62), (76, 60)))})])
    enc_s, enc_n = en(s, 245, 700, 1.16), en(n, 790, 690, 1.16)
    return Plano(u, dur, esc, actores=[(capo, None), (s, enc_s), (n, enc_n)],
                 atmosfera=polvo(14, 40, "#ffb040", 220, 1300, .9) + _destello(1.3, dur, "#ffb060", .3),
                 rotulos=[rotulo("NO HABÍA CAPO", 320, 84, color="#ffffff", caja="#c8323c", t=1.2)], vineta=.66,
                 foco=(512, 700), t_foto=2.3)


def S015():
    """Picado: Sam en su celda, rodeado de quince años de cruces y mapas."""
    u, dur = "S015", DUR["S015"]
    f_ = [_lienzo(u, "#2a2a44", "#5a4a50", "#4a3a44"), escenarios.ladrillos(u, -160, -200, W + 320, 1150, "#6a5a68", "#4a3c4c", 1.5),
          brillo(u, 512, 560, 520, 520, "#ffd07a", .65)]
    # la pared empapelada
    rnd = random.Random(15)
    for x, y, g in ((170, 420, -7), (840, 450, 8), (180, 700, 6), (850, 720, -5)):
        f_.append(pergamino(x, y, 210, 180, g, (cruz_avery(0, 0, .5) if x < 500 and y < 500 or x > 500 and y > 500
                                                else isla_mapa(-10, 0, .7) + aspa(30, 0, 18, ancho=9))))
    f_.append(_p("M 170 420 L 512 330 L 840 450 M 180 700 L 170 420 M 840 450 L 850 720", borde=6, color="#c8323c"))
    marcas = ""
    for i in range(15):
        x, y = 290 + (i % 5) * 96, 250 + (i // 5) * 58
        palo = "".join(f"M {x + k * 14} {y} v 40 " for k in range(4)) + f"M {x - 8} {y + 30} L {x + 52} {y + 8}"
        marcas += _aparece(dur, 0.1 + i * .08, _p(palo, borde=7, color="#f4eee0"), .08)
    m = [marcas, _r(-160, 1040, W + 320, 700, "#3a2e3e", 9), _r(150, 990, 720, 80, "#8a8a70", 9, 20), _r(170, 1068, 30, 120, "#2a2030", 7),
         _r(822, 1068, 30, 120, "#2a2030", 7)]
    for x, y, g in ((180, 1180, 14), (780, 1220, -18), (880, 1120, 10)):
        m.append(pergamino(x, y, 180, 130, g, aspa(0, 0, 20, ancho=10)))
    base = POSES["sentado"].con(brazo_a=((16, 30), (-22, 82)), brazo_b=((16, 30), (-22, 82)), mano_a="sujeta", mano_b="sujeta",
                                cabeza_baja=14)
    s = Actor(SAM, base, Vista(giro=8, picado=24), "determinacion", (0, .5), borde="#ffd07a", luz=1, parpadeos=(1.0,),
              claves=[(0.3, {}), (1.1, {"pose": base.con(cabeza_baja=20)}), (1.6, {}),
                      (2.2, {"pose": base.con(cabeza_baja=-10), "expresion": PICARA, "mirada": (0, -.3)})])
    enc = en(s, 512, 720, 1.2)
    esq = s.esqueleto()
    mx = (enc.punto(esq.marca("mano_a"))[0] + enc.punto(esq.marca("mano_b"))[0]) / 2
    my = (enc.punto(esq.marca("mano_a"))[1] + enc.punto(esq.marca("mano_b"))[1]) / 2
    cruz = brillo(u + "c", mx, my, 150, 150, "#ffe29a", .8) + cruz_avery(mx, my - 10, .72) + destello_oro(mx + 30, my - 80, 34, .3)
    return Plano(u, dur, capas("".join(f_), "".join(m)), actores=[(s, enc), (cruz, None)],
                 atmosfera=polvo(15, 30, "#ffe0b0", 220, 1300, .7), vineta=.72, foco=(512, 700), t_foto=2.5)


def S016():
    """Gran general: Sam solo en el acantilado frente a la isla; a su lado falta alguien."""
    u, dur = "S016", DUR["S016"]
    f_ = [_lienzo(u, "#3a3a7a", "#c05a7a", "#ffa860", "#ffe09a"), brillo(u, 700, 760, 480, 360, "#fff0a8", .9),
          _c(700, 770, 130, "#fff4c0")]
    for i, (x, y) in enumerate(((200, 330), (740, 430), (380, 520))):
        f_.append(f'<g opacity=".5">{ciclo("translate", ["0 0", "30 0", "0 0"], 5, i)}' + _e(x, y, 180, 18, "#ffd0b8") + "</g>")
    m = [_r(-160, 850, W + 320, 800, "#3a5a8a", 7)]
    for i, y in enumerate(range(880, 1300, 44)):
        m.append(f'<path d="M {610 + (i % 3) * 26} {y} h {130 - i * 6}" stroke="#ffd98a" stroke-width="7" stroke-linecap="round">'
                 f'{ciclo("translate", ["0 0", "30 0", "0 0"], 1.8, i * .2)}</path>')
    m.append(_p("M 480 856 C 540 830 570 700 640 660 L 690 700 L 730 640 C 800 690 820 820 920 856 Z", "#2a3450", 8))
    m.append(palmera(566, 846, 110, -1, "#22344a", "#22344a") + palmera(850, 850, 90, 1, "#22344a", "#22344a", .5))
    m.append(_p("M -160 960 L 300 930 L 470 990 L 520 1050 L 470 1110 L 500 1240 L 420 1700 H -160 Z", "#241834", 10))
    base = POSES["de_pie"].con(brazo_a=((12, 0), (6, 8)), brazo_b=((12, 0), (6, 8)), cabeza_giro=8, cabeza_baja=2)
    s = Actor(SAM, base, Vista(giro=158), "tristeza", borde="#ffc060", luz=1, parpadeos=(), penumbra=.3,
              claves=[(0.4, {}), (1.1, {"pose": base.con(cabeza_giro=-44, cabeza_ladeo=-6)})])
    yo = Actor(NATE, base.con(cabeza_giro=0), Vista(giro=170), "neutral", parpadeos=(), respira=False)
    falta = silueta(u + "n", cuerpo(u + "n", dur, yo, Encuadre(400, 968, .64)), "#fff4d0")
    falta = _aparece(dur, 1.2, falta, .8, .55)
    cont = sombra(230, 962, 90, .5) + cuerpo(u + "s", dur, s, Encuadre(230, 962, .66))
    return Plano(u, dur, capas("".join(f_), "".join(m)), actores=[(cont + falta, None)],
                 atmosfera=polvo(16, 30, "#ffe0b0", 250, 1200, .7), vineta=.62, foco=(380, 760),
                 mover="", t_foto=2.4)


def espada(x, y, giro, s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">'
            + _p("M -10 -20 H 10 L 8 -240 L 0 -266 L -8 -240 Z", "#dfe6f0", 7) + _r(-42, -24, 84, 18, "#d9a53a", 7, 8)
            + _r(-11, -8, 22, 56, "#4a1c1c", 6, 6) + _c(0, 56, 13, "#d9a53a", 6) + "</g>")


def S017():
    """Contrapicado: Nate saca a Sam de entre las llamas; Rafe queda vencido bajo el oro."""
    u, dur = "S017", DUR["S017"]
    esc = bodega(u, 940)
    # Rafe vencido, caído a la derecha, con su espada lejos
    rp = POSES["caido"]
    r = Actor(RAFE, POSES["de_pie"].con(torso=6), Vista(giro=-44), "furia", (-.6, 0), borde="#ffb040", luz=-1, parpadeos=(),
              claves=[(0.3, {}), (0.95, {"pose": rp, "expresion": "dolor"})])
    rafe = _mueve(dur, [0, 0.3, 0.95], ["-60 -30", "-50 -26", "0 0"], cuerpo(u + "r", dur, r, Encuadre(735, 1185, .92)))
    oro_rafe = _aparece(dur, 1.0, monton(830, 1235, 190, 100, 21, 30), .25)
    esp = _mueve(dur, [0, 0.4, 1.3], ["-170 -360", "-170 -360", "0 0"], espada(880, 930, 140, 1.0), "0.45 0 0.8 0.6")
    # los dos hermanos
    np_ = POSES["de_pie"].con(brazo_b=((66, 20), (60, 30)), mano_b="abierta", cabeza_giro=16, torso=4,
                              pierna_a=((14, 0), (10, 0)), pierna_b=((14, 0), (10, 0)))
    n = Actor(NATE, np_.con(brazo_b=((40, 60), (20, 80)), mano_a="puno", torso=22, cabeza_giro=26), Vista(giro=8, picado=-10),
              "determinacion", borde="#ffb040", luz=1, parpadeos=(),
              claves=[(1.1, {}), (2.2, {"pose": np_, "mirada": (.4, 0)}), (2.9, {}),
                      (3.4, {"pose": np_.con(cabeza_giro=24, cabeza_baja=4), "expresion": SONRISA})])
    sp = POSES["de_pie"].con(brazo_a=((74, 14), (96, 30)), mano_a="relajada", cabeza_ladeo=-10, cabeza_giro=-16, ladeo=-6)
    s = Actor(SAM, POSES["de_rodillas"].con(cabeza_baja=18), Vista(giro=-8, picado=-10), "dolor", borde="#ffb040", luz=-1, fase=.5,
              parpadeos=(), claves=[(1.1, {}), (2.2, {"pose": sp, "expresion": CULPA, "mirada": (-.5, 0)}), (2.9, {}),
                                    (3.4, {"pose": sp, "expresion": SONRISA})])
    enc_n, enc_s = en(n, 235, 630, 1.1), en(s, 455, 665, 1.08)
    viga = (f'<g>{transforma("translate", [0, 1.1, 2.0], ["0 0", "0 0", "260 560"], dur, "0.45 0 0.8 0.6")}'
            f'<g transform="rotate(-20 560 900)">' + _r(330, 870, 420, 68, "#5a2a14", 10, 10) + _p("M 350 892 H 720", borde=7, color="#3a1608") + "</g></g>")
    return Plano(u, dur, esc, actores=[(rafe + oro_rafe + esp, None), (s, enc_s), (n, enc_n), (viga, None)],
                 delante=lluvia_oro(17, dur, 14), atmosfera=polvo(17, 40, "#ffb040", 220, 1300, .9) + _destello(0.95, dur, "#ffd060", .4),
                 mover=transforma("translate", [0, 0.95, 1.03, 1.11, 1.22], ["0 0", "0 0", "-12 9", "8 -5", "0 0"], dur),
                 vineta=.66, foco=(450, 700), t_foto=3.5)


def S018():
    """General: Nate y Elena vuelven a la casa de la playa, de la mano."""
    u, dur = "S018", DUR["S018"]
    esc = playa(u, 780)
    base = POSES["de_pie"]
    paso_a = POSES["caminar"].con(brazo_a=((10, 14), (8, 20)), brazo_b=((24, 0), (18, 0)))
    paso_b = POSES["caminar"].espejo().con(brazo_a=((24, 0), (18, 0)), brazo_b=((10, 14), (8, 20)), cabeza_giro=0, ladeo=0)
    gente = ""
    for i, (p, x, mano, giro) in enumerate(((NATE, 335, "b", 152), (ELENA, 535, "a", 208))):
        pasos = []
        for k in range(6):
            q = (paso_a if k % 2 == 0 else paso_b)
            tomada = {f"brazo_{mano}": ((26, 0), (18, 0))}
            pasos.append((0.4 * (k + 1), {"pose": q.con(**tomada)}))
        mira = base.con(cabeza_giro=62 if i == 0 else -62, cabeza_ladeo=8 if i == 0 else -8, **{f"brazo_{mano}": ((26, 0), (18, 0))})
        pasos.append((3.1, {"pose": mira}))
        a = Actor(p, pasos[0][1]["pose"], Vista(giro=giro), SONRISA, borde="#ffc060", luz=-1, parpadeos=(), fase=i * .5,
                  claves=pasos)
        gente += sombra(x, 1150, 90, .3) + cuerpo(u + f"g{i}", dur, a, Encuadre(x, 1150, .86 if i == 0 else .83))
    anda = (f'<g transform="translate(435 1150)"><g>{transforma("scale", [0, 2.6, dur], ["1.14", "0.94", "0.92"], dur, "0.3 0.2 0.5 1")}'
            f'<g>{transforma("translate", [0, 2.6, dur], ["-50 50", "60 -30", "70 -34"], dur, "0.3 0.2 0.5 1")}'
            f'<g transform="translate(-435 -1150)">{gente}</g></g></g></g>')
    huellas = "".join(_aparece(dur, 0.2 + i * .3, _e(250 + i * 38 + (i % 2) * 50, 1420 - i * 34, 20, 9, "#b9864a"), .1) for i in range(8))
    return Plano(u, dur, esc, actores=[(huellas + anda, None)], atmosfera=polvo(18, 26, "#ffe0b0", 250, 1200, .7),
                 rotulos=[rotulo("AÑOS DESPUÉS", 320, 82, color="#ffffff", caja="#c8603c", t=2.5)], vineta=.55,
                 foco=(560, 760), t_foto=3.4)


def S019():
    """Cassie, con la foto de Sam en la mano, mira a cámara: ¿y tú?"""
    u, dur = "S019", DUR["S019"]
    esc = escenarios.desenfocar(playa(u, 780), u, 3)
    np_ = POSES["de_pie"].con(cabeza_giro=14, cabeza_ladeo=6, brazo_a=((12, 10), (8, 20)))
    n = Actor(NATE, np_, Vista(giro=14), SONRISA, (.6, .2), borde="#ffc060", luz=-1, parpadeos=(1.1,),
              claves=[(0.3, {}), (1.0, {"pose": np_.con(brazo_b=((40, 30), (76, 66)), mano_b="abierta")}),
                      (2.0, {"pose": np_.con(brazo_b=((30, 34), (50, 60)), mano_b="abierta")}), (2.6, {}),
                      (3.2, {"pose": np_.con(cabeza_baja=6), "mirada": (.8, .3)})])
    ep = POSES["de_pie"].con(cabeza_giro=-14, cabeza_ladeo=-8)
    e = Actor(ELENA, ep, Vista(giro=-16), SONRISA, (-.6, .2), borde="#ffc060", luz=-1, fase=.6,
              claves=[(1.6, {}), (2.2, {"pose": ep.con(cabeza_baja=10, cabeza_ladeo=-2)})])
    enc_n, enc_e = en(n, 245, 570, .96), en(e, 785, 600, .96)
    cp = POSES["contar_dinero"].con(cabeza_baja=14)
    c = Actor(HIJA, cp, Vista(giro=4), "neutral", (0, .8), borde="#ffc060", luz=-1, parpadeos=(0.9, 3.4),
              claves=[(1.2, {}), (2.0, {"pose": cp.con(cabeza_baja=2, cabeza_giro=-14, cabeza_ladeo=-6), "mirada": (-.7, -.2)}),
                      (2.8, {}), (3.4, {"pose": cp.con(cabeza_baja=-2, cabeza_ladeo=9), "expresion": DUDA, "mirada": (0, 0)})])
    enc_c = en(c, 512, 650, 1.62)
    esq = c.esqueleto()
    a, b = enc_c.punto(esq.marca("mano_a")), enc_c.punto(esq.marca("mano_b"))
    fx, fy = 512, (a[1] + b[1]) / 2
    foto = (_r(-135, -110, 270, 220, "#f4eee0", 9, 10) + _r(-114, -90, 228, 160, "#c9a870", 5)
            + f'<clipPath id="{u}fc"><rect x="-114" y="-90" width="228" height="160"/></clipPath>'
            + f'<g clip-path="url(#{u}fc)">' + retrato(u + "rs", SAM, 0, 6, .66, PICARA) + "</g>" + _t(0, 102, "TÍO SAM", 28, "#3a1a0c"))
    foto = f'<g transform="translate({f(fx)} {f(fy + 14)}) rotate(-4)">{foto}</g>'
    dedos = (antebrazo((a[0] - 90, a[1] + 110), (fx - 160, fy + 70), HIJA.color, HIJA.piel, 1.25, "sujeta", 1)
             + antebrazo((b[0] + 90, b[1] + 110), (fx + 160, fy + 70), HIJA.color, HIJA.piel, 1.25, "sujeta", -1))
    foto = f'<g>{ciclo("translate", ["0 0", "0 -6", "0 0"], 2.6)}{foto}{dedos}</g>'
    return Plano(u, dur, esc, actores=[(n, enc_n), (e, enc_e), (c, enc_c), (foto, None)],
                 atmosfera=polvo(19, 30, "#ffe0b0", 250, 1200, .7),
                 rotulos=[rotulo("¿Y TÚ?", 310, 100, color="#ffffff", caja="#c8603c", t=3.0)], vineta=.6,
                 foco=(512, 760), t_foto=4.3)

PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ============================================================= hojas reparto

def hoja_personaje(nombre):
    p = REPARTO[nombre]
    pose, expr, giro = {
        "nate": (POSES["de_pie"].con(brazo_a=((22, 0), (-20, 30)), mano_a="puno"), PICARA, 14),
        "sam": (POSES["de_pie"].con(brazo_b=((20, 0), (6, 10))), PICARA, -14),
        "elena": (POSES["de_pie"].con(brazo_a=((34, 0), (-40, 20)), mano_a="puno"), SONRISA, 12),
        "rafe": (POSES["brazos_cruzados"].con(cabeza_baja=-4), "desprecio", -12),
        "hija": (POSES["de_pie"], "feliz", 10),
    }[nombre]
    a = Actor(p, pose, Vista(giro=giro), expr, parpadeos=(), respira=False)
    s = {"hija": 1.18, "elena": 1.26}.get(nombre, 1.32)
    fondo = _r(-160, -200, W + 320, H + 400, "#e9ebe4") + sombra(512, 1300, 210, .18)
    return Plano(nombre, 2.0, capas(fondo), actores=[(a, Encuadre(512, 1300, s))], camara=0, vineta=0.0)


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in REPARTO]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] if argv else list(PLANOS)
    hojas = [a for a in argv if a in REPARTO] if argv else list(REPARTO)
    SALIDA.mkdir(parents=True, exist_ok=True)
    with render.Navegador() as nav, tempfile.TemporaryDirectory() as tmp:
        for n in hojas:
            svg = Path(tmp) / f"{n}.svg"
            svg.write_text(hoja_personaje(n).svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{n}.png", 0.01)
            print(n, "ok", flush=True)
        for sid in planos:
            plano = PLANOS[sid]()
            svg = SALIDA / f"{sid}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{sid}.png", plano.foto())
            print(sid, "ok", flush=True)
    hechos = [SALIDA / f"{s}.png" for s in PLANOS if (SALIDA / f"{s}.png").exists()]
    if hechos:
        render.hoja_de_contacto(hechos, SALIDA / "hoja.png", columnas=5, ancho=340)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
