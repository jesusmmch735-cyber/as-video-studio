"""
«BioShock Infinite: la historia de Booker»: 21 planos verticales y las hojas de
reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/booker.py              # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/booker.py S003 booker  # algo suelto

Salida: data/ilustraciones/bioshock_infinite_la_historia_de_booker/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Dos mundos: Columbia, ciudad que flota en las nubes (cielo azul y luz dorada),
y el apartamento de 1893, oscuro y lluvioso.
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
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, suave, escribir, lerp, union,  # noqa: E402
                     capsula, transforma, anima, ciclo, LLEGA, SUAVE, ARRANCA)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "bioshock_infinite_la_historia_de_booker"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-06" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

p_ = esc._path
r_ = esc._rect
grad = esc._grad
X0, X1 = esc.X0, esc.X1

ORO = "#e7b64a"
PIEL_B = "#e8b590"
PIEL_E = "#f6d1b8"


# ================================================================ reparto

BOOKER = Personaje("booker", piel=PIEL_B, pelo=("corto", "#4a2f20"), ojos="#4a6a6a", superior="chaleco",
                   color="#e3dccb", interior="#5a4132", corbata="#7a2a2a", pantalon="#3c3432",
                   zapatos="#2a1c16", mandibula="cuadrada", corpulencia=1.06, barba="sombra",
                   accesorios=("cicatriz", "despeinado", "ad"))
ELIZABETH = Personaje("elizabeth", piel=PIEL_E, pelo=("raya", "#33211c"), ojos="#2f86e0", superior="vestido",
                      color="#2f5fa8", interior="#f3efe6", pantalon="#2f5fa8", zapatos="#2a1c22",
                      mandibula="fina", corpulencia=0.84, accesorios=("mono", "pestanas", "camafeo", "dedal"))
COMSTOCK = Personaje("comstock", piel="#e6bda4", pelo=("engominado", "#eeeae2"), ojos="#8fc4e8",
                     superior="tunica", color="#f2eee2", interior="#d9b25a", pantalon="#e4dfd0",
                     zapatos="#8a7a64", mandibula="cuadrada", corpulencia=1.06, accesorios=("profeta", "ojeras"))

FANATICO = replace(cara.EXPRESIONES["furia"], parpado=0.04, pupila=0.62, ceja_int=10, ceja_ext=-14,
                   boca_abajo=20, boca_ancho=26, dientes=0.6, apretados=0)
SERENO = replace(cara.EXPRESIONES["neutral"], parpado=0.96, ceja_int=-6, ceja_ext=2, comisura_a=-5,
                 comisura_b=-5)
DUDA = replace(cara.EXPRESIONES["miedo"], boca_abajo=8, boca_ancho=20, dientes=0)
SONRIE = replace(cara.EXPRESIONES["feliz"], boca_abajo=15, boca_ancho=30)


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

    if "despeinado" in ac:
        hijos.append(mecha([(-90, -56, .2), (-92, -100, .2), (-64, -96, .3), (-52, -138, .3), (-22, -108, .4),
                            (4, -146, .4), (24, -110, .4), (62, -134, .3), (58, -100, .3), (96, -98, .2),
                            (80, -70, .3), (40, -86, .6), (-20, -78, .8), (-60, -74, .5)], 0.35, 1))
        hijos.append(mecha([(-26, -92, .8), (16, -96, .8), (34, -70, 1), (22, -46, 1), (14, -66, 1),
                            (-8, -74, .9)], 0.5, frente))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = x + lado * 24 * k
            hijos.append(N("path", d=f"M {f(a)} -12 l {f(lado * 11 * k)} -8 M {f(a + lado * 2 * k)} -4 "
                                     f"l {f(lado * 11 * k)} -3", fill="none", stroke=TINTA,
                           stroke_width=o * 0.75, stroke_linecap="round", opacity=vis * 0.9))
    if "mono" in ac:
        # flequillo partido y dos mechones sueltos junto a las orejas
        hijos.append(mecha([(-92, -42, .2), (-70, -96, .3), (-10, -122, .4), (-18, -92, .8), (-38, -60, .8),
                            (-70, -40, .5)], 0.7, frente))
        hijos.append(mecha([(-24, -118, .4), (42, -116, .4), (84, -82, .3), (94, -36, .2), (64, -56, .6),
                            (20, -76, .9), (-14, -96, .9)], 0.7, frente))
        for lado in (-1, 1):
            x = lado * (98 - 6 * abs(s))
            vis = 1 if math.cos(lado * math.pi / 2 + psi) > -0.35 else 0
            hijos.append(N("path", d=f"M {f(x - lado * 10)} -40 C {f(x + lado * 8)} 0 {f(x - lado * 14)} 40 "
                                     f"{f(x + lado * 4)} 80", fill="none", stroke=color, stroke_width=11,
                           stroke_linecap="round", opacity=vis))
    if "camafeo" in ac:
        x = 26 * s
        hijos.append(N("path", d=f"M {f(x - 46)} 100 Q {f(x)} 134 {f(x + 46)} 100", fill="none", stroke=TINTA,
                       stroke_width=17, stroke_linecap="round"))
        hijos.append(N("ellipse", cx=x + 20 * s, cy=124, rx=15, ry=19, fill=ORO, stroke=TINTA, stroke_width=o * 0.8))
        hijos.append(N("ellipse", cx=x + 20 * s, cy=124, rx=8, ry=12, fill="#f6e6d8"))
    if "profeta" in ac:
        x = 46 * s
        barba = [(-104, 4), (-86, 34), (-52, 50), (-30, 42), (0, 46), (30, 42), (52, 50), (86, 34), (104, 4),
                 (112, 86), (88, 150), (62, 142), (54, 212), (26, 196), (6, 262), (-18, 204), (-46, 226),
                 (-58, 156), (-90, 164), (-112, 90)]
        hijos.append(N("path", d=suave([(bx + x * (1 - abs(bx) / 150), by) for bx, by in barba], tension=0.55),
                       fill="#f6f3ec", stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"))
        cx = 80 * s
        hijos.append(N("path", d=f"M {f(cx - 26)} 66 Q {f(cx)} 82 {f(cx + 26)} 66 Q {f(cx)} 70 {f(cx - 26)} 66 Z",
                       fill="#5a1c26", stroke=TINTA, stroke_width=o * 0.6, opacity=frente))
        hijos.append(N("path", d=f"M {f(cx)} 42 C {f(cx + 28)} 36 {f(cx + 52)} 56 {f(cx + 58)} 84 "
                                 f"C {f(cx + 34)} 66 {f(cx + 14)} 64 {f(cx)} 58 C {f(cx - 14)} 64 {f(cx - 34)} 66 "
                                 f"{f(cx - 58)} 84 C {f(cx - 52)} 56 {f(cx - 28)} 36 {f(cx)} 42 Z",
                       fill="#ffffff", stroke=TINTA, stroke_width=o * 0.8, opacity=frente))
        hijos.append(N("path", d=f"M {f(x - 44)} 118 q 10 40 -2 70 M {f(x)} 128 q 8 50 4 90 "
                                 f"M {f(x + 44)} 118 q -6 40 6 66", fill="none", stroke="#b9b5ae",
                       stroke_width=o, stroke_linecap="round"))
    return G(*hijos)


def _pelo_detras(p, psi):
    if "mono" not in p.accesorios:
        return _atras_base(p, psi)
    s = math.sin(psi)
    color = p.pelo[1]
    return G(N("circle", cx=-70 * s + 40 * (1 - abs(s)), cy=-104, r=54, fill=color, stroke=TINTA, stroke_width=7),
             N("path", d=suave([(-106, -30), (-70, -106), (0, -122), (70, -106), (106, -30), (100 - 20 * s, 44),
                                (60 - 30 * s, 70), (0, 50), (-60 - 30 * s, 70), (-100 - 20 * s, 44)]),
               fill=oscuro(color, 0.15), stroke=TINTA, stroke_width=7),
             N("path", d=f"M {f(16 - 70 * s)} -138 q 26 -18 50 0", fill="none", stroke="#2f5fa8",
               stroke_width=13, stroke_linecap="round"))


def _falda(esq, color, o, ancho, ribete):
    """Falda o túnica de la cintura a los tobillos."""
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    fa, fb = esq.xy(esq.piernas3["a"][2]), esq.xy(esq.piernas3["b"][2])
    izq, der = sorted([(a, fa), (b, fb)], key=lambda t: t[0][0])
    y0, y1 = min(a[1], b[1]) - 14, max(fa[1], fb[1]) - 6
    x0, x1 = izq[0][0] - 24, der[0][0] + 24
    bx0, bx1 = min(izq[1][0], x0) - ancho, max(der[1][0], x1) + ancho
    mx = (x0 + x1) / 2
    d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} Q {f((x1 + bx1) / 2 + 14)} {f((y0 + y1) / 2)} {f(bx1)} {f(y1)} "
         f"Q {f(mx)} {f(y1 + 28)} {f(bx0)} {f(y1)} Q {f((x0 + bx0) / 2 - 14)} {f((y0 + y1) / 2)} {f(x0)} {f(y0)} Z")
    return G(N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
             N("path", d=f"M {f(x0 + 22)} {f(y0 + 26)} L {f((bx0 + mx) / 2 - 10)} {f(y1)} M {f(x1 - 22)} {f(y0 + 26)} "
                         f"L {f((bx1 + mx) / 2 + 10)} {f(y1)} M {f(mx)} {f(y0 + 60)} L {f(mx)} {f(y1 + 6)}",
               fill="none", stroke=oscuro(color, 0.22), stroke_width=o * 1.2, stroke_linecap="round"),
             N("path", d=f"M {f(bx0 + 6)} {f(y1 - 14)} Q {f(mx)} {f(y1 + 14)} {f(bx1 - 6)} {f(y1 - 14)}",
               fill="none", stroke=ribete, stroke_width=o * 2))


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    t = p.superior
    forma, trazo = rig._forma, rig._trazo
    if t == "chaleco":
        capas = [base]
        for s in (-1, 1):
            capas.append(forma(esq, [(190, s * 0.62), (150, s * 0.4), (96, s * 0.08), (0, s * 0.05), (-4, s * 0.8),
                                     (20, s * 1.5), (150, s * 1.45), (188, s * 1.0)], p.interior, o))
        for h in (80, 48, 18):
            q, v = rig._punto_torso(esq, h, 0.12, 1.05)
            capas.append(N("circle", cx=q[0], cy=q[1], r=6, fill=ORO, stroke=TINTA, stroke_width=2, opacity=v))
        for s in (-1, 1):
            capas.append(forma(esq, [(196, s * 0.55), (168, s * 0.42), (176, s * 0.08), (192, s * 0.06)],
                               claro(p.color, 0.35), o))
        # la corbata floja, desviada
        capas.append(forma(esq, [(166, -0.02), (166, 0.18), (154, 0.22), (150, 0.02)], p.corbata, o))
        capas.append(forma(esq, [(152, 0.06), (150, 0.2), (86, 0.34), (70, 0.22), (80, 0.06)], p.corbata, o))
        return G(*capas)
    if t == "vestido":
        corse = forma(esq, [(146, -0.82), (132, -0.3), (150, 0), (132, 0.3), (146, 0.82), (80, 0.78), (6, 0.86),
                            (-14, 0), (6, -0.86), (80, -0.78)], p.interior, o)
        lazos = [trazo(esq, [(h, -0.2), (h - 26, 0.2)], "#2f5fa8", o) for h in (122, 92, 62, 32)]
        lazos += [trazo(esq, [(h, 0.2), (h - 26, -0.2)], "#2f5fa8", o) for h in (122, 92, 62, 32)]
        return G(_falda(esq, p.color, o, 62, p.interior), base, corse, *lazos,
                 trazo(esq, [(2, -1.55), (-4, 0), (2, 1.55)], "#22304a", 14))
    if t == "tunica":
        capas = [_falda(esq, p.color, o, 44, p.interior), base]
        for s in (-1, 1):
            capas.append(forma(esq, [(196, s * 0.66), (190, s * 0.34), (-10, s * 0.3), (-10, s * 0.62)],
                               p.interior, o))
            q, v = rig._punto_torso(esq, 70, s * 0.46, 1.08)
            capas.append(N("path", d=f"M {f(q[0])} {f(q[1] - 16)} v 36 M {f(q[0] - 11)} {f(q[1] - 5)} h 22",
                           fill="none", stroke="#7a5a1a", stroke_width=6, stroke_linecap="round", opacity=v))
        capas.append(trazo(esq, [(6, -1.55), (0, 0), (6, 1.55)], p.interior, 18))
        return G(*capas)
    return base


def _brazo(esq, n, o, luz):
    """Brazo de la librería, con la manga de Booker remangada, «AD» y el dedal."""
    base = _brazo_base(esq, n, o, luz)
    p, ac = esq.p, esq.p.accesorios
    if not ("ad" in ac or "dedal" in ac):
        return base
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    C, M = (c[0], c[1]), (m[0], m[1])
    r_c, r_m = 21 * anc * c[2], 16 * anc * m[2]
    ang = math.atan2(M[1] - C[1], M[0] - C[0])
    if math.hypot(M[0] - C[0], M[1] - C[1]) < 12:
        ang = math.pi / 2
    lado = -1 if n == "a" else 1
    espejo = (1 if math.cos(ang) >= 0 else -1) if abs(math.cos(ang)) > 0.35 else -lado
    k = m[2] * (0.92 + 0.08 * p.corpulencia)

    def tr(x, y):
        x, y = x * k, y * espejo * k
        return (M[0] + x * math.cos(ang) - y * math.sin(ang), M[1] + x * math.sin(ang) + y * math.cos(ang))

    if "ad" in ac:
        a = lerp(C, M, 0.3)
        r_a = r_c + (r_m - r_c) * 0.3
        extra = [N("path", d=capsula(a, r_a, M, r_m * 1.04), fill=p.piel, stroke=TINTA, stroke_width=o * 0.9),
                 N("path", d=capsula(a, r_a, M, r_m * 1.04), fill=p.piel),
                 N("path", d=capsula(lerp(C, M, 0.22), r_a * 1.22, lerp(C, M, 0.34), r_a * 1.2),
                   fill=oscuro(p.color, 0.12), stroke=TINTA, stroke_width=o * 0.6)]
        q = tr(21, 7)
        extra.append(N("text", texto="AD", x=q[0], y=q[1], text_anchor="middle", font_family="Arial Black",
                       font_weight=900, font_size=19 * k, fill="#7a2420", opacity=1 if n == "b" else 0))
        return G(*base.hijos[:-1], *extra[:3], base.hijos[-1], extra[3])
    forma = getattr(esq.pose, "mano_" + n)
    px, py = {"relajada": (38, 13), "abierta": (43, 25), "sujeta": (34, 17)}.get(forma, (30, 13))
    q = tr(px, py)
    dedal = N("circle", cx=q[0], cy=q[1], r=9 * k, fill="#c9d2e0", stroke=TINTA, stroke_width=o * 0.7,
              opacity=1 if n == "b" else 0)
    return G(*base.hijos, dedal)


cara._accesorios = _accesorios
cara.pelo_detras = _pelo_detras
rig._torso = _torso
rig._brazo = _brazo


def bucle(p, a, b, x, y, s, uid, giro, expr, periodo, mirada=(0, 0), desfase=0.0, luz=-1, corta=False):
    """Zancada que se repite: pesa lo mismo dure lo que dure el plano."""
    medio = rig._entre_poses(a, b, 0.5)
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    orden = rig._orden(rig.Esqueleto(p, a, Vista(giro=giro)))
    arboles = [rig.figura(rig.Esqueleto(p, q, Vista(giro=giro)), expr, mirada, uid, o, luz, None, orden, False)
               for q in ((a, b, a) if corta else (a, medio, b, medio, a))]
    cuerpo = escribir(arboles, [periodo * i / (len(arboles) - 1) for i in range(len(arboles))], periodo, "0.4 0.2 0.6 0.8")
    cuerpo = cuerpo.replace(f'dur="{f(periodo)}s" fill="freeze"',
                            f'dur="{f(periodo)}s" begin="{f(-desfase)}s" repeatCount="indefinite"')
    bote = ciclo("translate", ["0 0", f"0 {f(-16 * s)}", "0 0"], periodo / 2, desfase)
    return g(en(x, y, cuerpo, s), bote)


class Ligero(Actor):
    """Actor con menos intermedios: los gestos repetidos (correr, andar) pesan demasiado."""

    def fotogramas_clave(self, pasos=2):
        return super().fotogramas_clave(pasos)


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


def opac(contenido, tiempos, valores, dur):
    return f'<g opacity="{valores[0]}">{anima("opacity", tiempos, valores, dur)}{contenido}</g>'


def destello(t, color="#fff6d8", op=0.75, dur=0.45):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, extra="", fuente="Arial Black, Arial"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{fuente}" font-weight="900" '
            f'font-size="{tam}" fill="{color}"{b}{extra}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def forma(d, fill, borde=8, op=1, extra=""):
    return p_(d, fill, borde, TINTA, op, extra)


def linea(d, color, ancho, op=1, extra=""):
    return p_(d, "none", ancho, color, op, extra)


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1, respira=False):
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


def tinte(contenido, color, uid, mezcla_=1.0):
    """Silueta de un solo color (sombras, figuras sin revelar)."""
    v = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    matriz = " ".join(f"0 0 0 0 {c:.3f}" for c in v) + f" 0 0 0 {mezcla_} 0"
    return (f'<defs><filter id="{uid}sil" x="-40%" y="-40%" width="180%" height="180%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{matriz}"/></filter></defs>'
            f'<g filter="url(#{uid}sil)">{contenido}</g>')


def fondo_grad(uid, paradas):
    return grad(uid, paradas) + r_(X0, -200, X1 - X0, H + 400, f"url(#{uid})")


# ---------------------------------------------------------------- Columbia

def nube(x, y, s, color="#ffffff", op=1.0, deriva=40, periodo=7.0):
    d = ("M -190 40 C -240 36 -236 -30 -170 -34 C -168 -94 -80 -108 -46 -66 C -26 -140 90 -140 104 -60 "
         "C 160 -92 226 -46 196 -6 C 250 4 236 48 190 44 Z")
    return en(x, y, vaiven(f'<path d="{d}" fill="{color}" opacity="{op}"/>'
                           f'<path d="M -170 40 Q 0 8 190 40 Q 0 66 -170 40 Z" fill="#c4dcf2" opacity="{op * 0.7}"/>',
                           deriva, 4, periodo, x % 3), s)


def cielo(uid, hz=1100):
    out = fondo_grad(uid + "cielo", [(0, "#2a7ed6"), (0.45, "#6cbcf0"), (0.75, "#ffe3a6"), (1, "#ffcf8a")])
    return out + atm.brillo(uid + "sol", 860, 330, 420, 420, "#fff3bc", 0.95) + circ(860, 330, 66, "#fff8d6")


def helice(x, y, s=1.0, fase=0.0):
    pala = ('<ellipse cx="0" cy="0" rx="72" ry="11" fill="#8a6a3a" stroke="#0f0e26" stroke-width="5">'
            f'<animate attributeName="rx" dur="0.24s" begin="{f(-fase)}s" repeatCount="indefinite" '
            'values="72;14;72"/></ellipse>')
    return en(x, y, r_(-7, -34, 14, 34, "#5a4632", 4) + pala + circ(0, 0, 10, ORO, 4), s)


def bandera(x, y, s=1.0):
    ondas_ = ["M 0 0 Q 26 -12 52 0 T 104 0 L 104 56 Q 78 68 52 56 T 0 56 Z",
              "M 0 0 Q 26 12 52 0 T 104 0 L 104 56 Q 78 44 52 56 T 0 56 Z"]
    anim = (f'<animate attributeName="d" dur="1.1s" repeatCount="indefinite" '
            f'values="{ondas_[0]};{ondas_[1]};{ondas_[0]}"/>')
    tela = (f'<path d="{ondas_[0]}" fill="#c8303a" stroke="{TINTA}" stroke-width="5">{anim}</path>'
            + r_(0, 2, 40, 26, "#1f3f7a") + circ(20, 15, 6, "#ffffff"))
    return en(x, y, linea("M 0 -8 V 130", TINTA, 9) + tela + circ(0, -12, 8, ORO, 4), s)


def globo(x, y, s=1.0, color="#c8454a", fase=0.0):
    cuerpo = (linea("M -30 62 L -14 130 M 30 62 L 14 130", "#4a3a2a", 4)
              + forma("M 0 -88 C 66 -88 86 -36 74 6 C 62 50 26 64 0 76 C -26 64 -62 50 -74 6 C -86 -36 -66 -88 0 -88 Z",
                      color, 7)
              + forma("M 0 -88 C 30 -74 36 30 0 76 C -36 30 -30 -74 0 -88 Z", "#f4e2b8", 4)
              + r_(-22, 126, 44, 28, "#8a5a34", 6, 4))
    return en(x, y, vaiven(cuerpo, 0, 14, 2.6, fase), s)


def edificio(x, y, w, h, color, tipo, luz="#fff1c0"):
    """Edificio de 1900 con base en (x, y): frontón, cúpula o torre."""
    out = r_(x - w / 2, y - h, w, h, color, 6)
    out += r_(x - w / 2 - 8, y - h - 14, w + 16, 16, claro(color, 0.3), 5)
    if tipo == "cupula":
        out += (forma(f"M {f(x - w * 0.4)} {f(y - h - 14)} C {f(x - w * 0.4)} {f(y - h - w * 0.62)} "
                      f"{f(x + w * 0.4)} {f(y - h - w * 0.62)} {f(x + w * 0.4)} {f(y - h - 14)} Z", "#4f9a8a", 6)
                + r_(x - 6, y - h - w * 0.68, 12, w * 0.18, ORO, 4))
    elif tipo == "fronton":
        out += forma(f"M {f(x - w * 0.56)} {f(y - h - 14)} L {f(x)} {f(y - h - w * 0.4)} L {f(x + w * 0.56)} "
                     f"{f(y - h - 14)} Z", "#e8dcc0", 6) + circ(x, y - h - w * 0.16, w * 0.07, ORO, 4)
    else:
        out += (forma(f"M {f(x - w * 0.36)} {f(y - h - 14)} L {f(x)} {f(y - h - w * 0.9)} L {f(x + w * 0.36)} "
                      f"{f(y - h - 14)} Z", "#a8503e", 6))
    n = max(2, int(w // 40))
    for i in range(n):
        cx = x - w / 2 + w * (i + 0.5) / n
        for wy in range(int(y - h + 20), int(y - 60), 52):
            out += r_(cx - 9, wy, 18, 30, luz, 3, 8)
        out += r_(cx - 6, y - 52, 12, 52, "#f4ead2", 3)
    return out


def isla(uid, x, y, s, semilla, alto=1.0, globos=True, banderas=True):
    """Manzana flotante: edificios sobre plataforma, con hélices y globos."""
    rnd = random.Random(semilla)
    out = ""
    if globos:
        out += globo(-250, -290 * alto, 0.85, "#c8454a", 0.3) + globo(262, -240 * alto, 0.7, "#3a6ab0", 1.4)
        out += linea(f"M -236 {-170 * alto} L -200 10 M 250 {-150 * alto} L 200 10", "#4a3a2a", 4)
    tipos = ["torre", "cupula", "fronton"]
    for i, (dx, w, h) in enumerate(((-140, 120, 190), (130, 126, 170), (-8, 156, 130))):
        out += edificio(dx, 0, w, h * alto * rnd.uniform(0.85, 1.15),
                        ("#d9a66a", "#c8765a", "#e8d2a4")[(i + semilla) % 3], tipos[(i + semilla) % 3])
    if banderas:
        out += bandera(206, -120, 0.7)
    out += r_(-240, -6, 480, 34, "#e4d3ac", 7, 8)
    out += forma("M -224 28 L 224 28 L 150 100 L 70 118 L 0 168 L -60 120 L -160 96 Z", "#8a6a54", 7)
    out += linea("M -150 62 L -60 80 M 30 60 L 150 56", "#5a4438", 6)
    out += helice(-130, 130, 1.0, 0.05) + helice(120, 126, 1.0, 0.13)
    return en(x, y, vaiven(out, 0, 12, 3.6, semilla % 3), s)


def riel(d, ancho=16):
    return (linea(d, TINTA, ancho + 12) + linea(d, "#c99a44", ancho)
            + linea(d, "#ffe6a0", ancho * 0.3, 0.9))


def columbia(uid, semilla=1):
    """Fondo de Columbia: cielo, islas lejanas y nubes."""
    fondo = cielo(uid)
    fondo += nube(190, 640, 0.75, op=0.9) + nube(860, 820, 0.95, op=0.9, deriva=-40)
    fondo += f'<g opacity="0.8">{isla(uid + "l1", 180, 760, 0.45, semilla, 1.1)}{isla(uid + "l2", 850, 590, 0.34, semilla + 1)}</g>'
    medio = nube(120, 1180, 1.5, deriva=60) + nube(900, 1250, 1.7, deriva=-60) + nube(500, 1420, 2.2, deriva=30)
    return fondo, medio


# ---------------------------------------------------------------- interiores y objetos

def apartamento(uid, hz=900, lluvia=True):
    """1893: papel pintado oscuro, ventana con lluvia y lámpara de aceite."""
    out = fondo_grad(uid + "ap", [(0, "#14182a"), (1, "#2a2a3c")])
    out += "".join(linea(f"M {x} -200 V {hz}", "#1b1f33", 26) for x in range(-160, 1250, 120))
    vx, vy, vw, vh = 110, 330, 270, 380
    cid = f"{uid}vent"
    fuera = r_(vx, vy, vw, vh, "#2f4670")
    fuera += "".join(r_(vx + i * 54, vy + vh - a, 50, a, "#1a2744") for i, a in enumerate((140, 210, 100, 180, 130)))
    if lluvia:
        fuera += atm.lluvia(3, 60, 40, 3, 0.75, 900)
    out += (f'<clipPath id="{cid}">{r_(vx, vy, vw, vh, "#000")}</clipPath><g clip-path="url(#{cid})">{fuera}</g>'
            + r_(vx, vy, vw, vh, "none", 18) + linea(f"M {vx + vw / 2} {vy} v {vh} M {vx} {vy + vh / 2} h {vw}", TINTA, 12)
            + r_(vx - 20, vy + vh, vw + 40, 28, "#3a2a24", 7))
    out += r_(X0, hz, X1 - X0, H - hz + 300, "#33241f", 9)
    out += "".join(linea(f"M {X0} {y} H {X1}", "#231815", 6) for y in range(hz + 70, H + 100, 90))
    return out


def lampara(uid, x, y, s=1.0):
    llama = ('<path d="M 0 -96 C 20 -72 16 -52 0 -48 C -16 -52 -16 -72 0 -96 Z" fill="#ffd25a">'
             '<animate attributeName="opacity" dur="0.5s" repeatCount="indefinite" values="1;0.7;1;0.85;1"/></path>')
    return (en(x, y, atm.brillo(uid + "lm", 0, -70, 270, 270, "#ffb45a", 0.55)
               + forma("M -34 0 L 34 0 L 24 -40 L -24 -40 Z", "#8a6a34", 6)
               + forma("M -26 -40 C -46 -70 -20 -110 -14 -128 L 14 -128 C 20 -110 46 -70 26 -40 Z", "#ffe7b0", 5, 0.55)
               + llama, s))


def bebe(x, y, s=1.0, giro=0, dormido=False):
    """Anna envuelta en su manta rosa; (x, y) es el centro del bulto."""
    out = forma("M -70 -30 C -40 -70 70 -60 104 -6 C 128 36 70 74 0 68 C -70 64 -108 14 -70 -30 Z", "#f2a9b8", 7)
    out += linea("M -30 30 Q 30 0 96 24 M 6 62 Q 40 34 82 44", "#c97888", 7)
    out += circ(-44, -30, 50, "#f8d3bc", 7)
    out += linea("M -66 -74 q 22 -24 40 -2 q -14 -4 -16 10", "#4a2f20", 7)
    if dormido:
        out += linea("M -70 -34 q 12 10 24 0 M -38 -34 q 12 10 24 0", TINTA, 5)
    else:
        for ex in (-60, -26):
            out += (circ(ex, -34, 11, "#ffffff", 3) + circ(ex + 1, -33, 7.5, "#2f86e0") + circ(ex + 1, -33, 3.5, TINTA)
                    + circ(ex - 2, -37, 2.5, "#ffffff"))
    out += circ(-72, -14, 9, "#ee8a86", op=0.5) + circ(-18, -14, 9, "#ee8a86", op=0.5)
    out += linea("M -50 -6 q 7 7 16 0", "#8a3a3a", 5)
    return en(x, y, out, s, giro)


def cuna(x, y, s=1.0, con_bebe=True, mece=True):
    barrotes = "".join(r_(bx, -96, 16, 100, "#8a5a34", 5, 6) for bx in range(-128, 130, 44))
    cont = (r_(-146, -110, 292, 40, "#3a2a44", 0) + (bebe(-6, -112, 1.05, -4) if con_bebe else "")
            + forma("M -156 -96 Q 0 -60 156 -96 L 140 14 Q 0 40 -140 14 Z", "#a8704a", 8, 0.0)
            + barrotes + r_(-160, -108, 320, 22, "#a8704a", 6, 10) + r_(-148, 0, 296, 26, "#a8704a", 6, 10)
            + linea("M -180 44 Q 0 96 180 44", TINTA, 24) + linea("M -180 44 Q 0 96 180 44", "#8a5a34", 12))
    if mece:
        cont = g(cont, ciclo("rotate", ["-3", "3", "-3"], 2.2))
    return en(x, y, cont, s)


def mano_grande(uid, x, y, s, piel, manga, marca="", corto=False, dedal="", giro=0):
    """
    Dorso de una mano en primer plano, dedos arriba. `marca` son las iniciales;
    con `corto` al meñique le falta la punta y `dedal` es el SMIL del dedal.
    """
    o = 9
    dedos = [((-92, -40), (-118, -250), 38), ((-30, -52), (-34, -296), 39), ((34, -52), (44, -276), 38),
             ((92, -38), (122, -160 if corto else -214), 31)]
    formas = [((0, 190), 112, (0, 60), 118), ((-62, 110), 62, (-90, -34), 46), ((62, 110), 56, (90, -30), 36),
              ((0, 90), 84, (0, -36), 82)]
    formas += [(a, r + 6, b, r - 6) for a, b, r in dedos]
    formas += [((-92, 130), 48, (-188, -6), 38), ((-188, -6), 38, (-204, -92), 30)]
    out = escribir([union([((0, 520), 116, (0, 220), 96)], manga, o)])
    out += escribir([union(formas, piel, o)])
    for a, b, r in dedos[:-1] if corto else dedos:
        mx, my = lerp(a, b, 0.45)
        out += linea(f"M {f(mx - r * 0.6)} {f(my)} q {f(r * 0.6)} 9 {f(r * 1.2)} 0", oscuro(piel, 0.3), 6)
        ux, uy = lerp(a, b, 0.97)
        out += (f'<ellipse cx="{f(ux)}" cy="{f(uy + 8)}" rx="{f(r * 0.48)}" ry="{f(r * 0.66)}" fill="#f8dcd0" '
                f'stroke="{oscuro(piel, 0.34)}" stroke-width="5"/>')
    if corto:
        out += linea("M 104 -172 q 18 -10 34 0", oscuro(piel, 0.42), 7)
    out += linea("M -60 30 Q -34 8 -20 30 M 6 22 Q 26 4 44 24 M 56 40 Q 74 24 90 42", oscuro(piel, 0.26), 6)
    if marca:
        out += texto(2, 150, marca, 118, "#8a2a26", extra=f' stroke="#5a1614" stroke-width="3" opacity="0.92"')
    if dedal:
        cap = (forma("M 92 -122 L 98 -200 C 102 -236 150 -234 150 -196 L 146 -120 Z", "#c9d2e0", 8)
               + linea("M 100 -140 h 42 M 100 -158 h 44", "#8894a8", 6)
               + "".join(circ(112 + 12 * (i % 3), -208 + 13 * (i // 3), 3.6, "#8894a8") for i in range(9))
               + linea("M 108 -190 v 40", "#ffffff", 7))
        out += g(cap, dedal)
    return en(x, y, out, s, giro)


def faro(uid, x, y, s=1.0, luz=True, periodo=3.4):
    c1, c2 = "#f4efe4", "#c4464a"
    out = forma("M -62 0 L -40 -330 L 40 -330 L 62 0 Z", c1, 7)
    for y0, y1, a, b in ((-255, -185, 45, 50), (-110, -40, 54, 59)):
        out += forma(f"M {-a} {y0} L {a} {y0} L {b} {y1} L {-b} {y1} Z", c2, 4)
    out += (r_(-56, -346, 112, 18, "#34364a", 6) + r_(-32, -404, 64, 58, "#ffe9a0", 6)
            + forma("M -46 -404 Q 0 -470 46 -404 Z", c2, 6) + r_(-13, -48, 26, 48, "#3a3044", 5, 12))
    if luz:
        haz = (f'<g transform="translate(0 -375)"><g>{ciclo("scale", ["1 1", "-1 1", "1 1"], periodo)}'
               f'<path d="M 0 -12 L 520 -84 L 520 78 L 0 12 Z" fill="#fff2b0" opacity="0.24"/></g></g>')
        out = haz + out + atm.brillo(uid + "fl", 0, -375, 110, 110, "#ffe9a0", 0.85)
    return en(x, y, out, s)


def mar(uid, hz, c1="#3a5a8a", c2="#0e1638", brillos="#ffe2a0", semilla=5, n=60):
    rnd = random.Random(semilla)
    out = grad(f"{uid}mar", [(0, c1), (1, c2)]) + r_(X0, hz, X1 - X0, H - hz + 200, f"url(#{uid}mar)")
    for _ in range(n):
        y = hz + 10 + rnd.random() ** 1.5 * (H - hz)
        x = rnd.uniform(X0, X1)
        largo = 20 + (y - hz) * 0.12
        out += (f'<g opacity="{f(rnd.uniform(0.3, 0.8))}">{linea(f"M {f(x)} {f(y)} h {f(largo)}", brillos, 4)}'
                f'{ciclo("translate", ["0 0", "26 0", "0 0"], rnd.uniform(1.8, 3.4), rnd.random())}</g>')
    return out


def agua_delante(uid, y, color="#3f86a8", op=0.88, amp=22):
    """Lámina de agua en primer término que ondea sin costura."""
    d = f"M -400 {y}"
    for i in range(10):
        x = -400 + i * 200
        d += f" Q {x + 50} {y - amp} {x + 100} {y} T {x + 200} {y}"
    borde = d
    d += f" L 1600 {H + 300} L -400 {H + 300} Z"
    cont = (f'<path d="{d}" fill="{color}" opacity="{op}"/>' + linea(borde, "#d8f4ff", 9, 0.9))
    return g(cont, ciclo("translate", ["0 0", "100 8", "200 0"], 2.6, curvas="0 0 1 1"))


def grieta(uid, cx, cy, rx, ry, interior, t, dur):
    """Rasgadura en el aire que se abre y enseña otro mundo."""
    rnd = random.Random(7)
    pts = []
    n = 26
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1.0 + rnd.uniform(0.02, 0.18) if i % 2 else rnd.uniform(0.74, 0.92)
        pts.append((rx * k * math.cos(a), ry * k * math.sin(a)))
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
    borde = (f'<path d="{d}" fill="none" stroke="#8ff0ff" stroke-width="44" opacity="0.4" stroke-linejoin="round">'
             f'<animate attributeName="opacity" dur="0.45s" repeatCount="indefinite" values="0.45;0.2;0.45"/></path>'
             f'<path d="{d}" fill="none" stroke="#e8feff" stroke-width="14" stroke-linejoin="round"/>')
    chispas = ""
    for i in range(16):
        a = rnd.uniform(0, 2 * math.pi)
        x, y = rx * math.cos(a), ry * math.sin(a)
        p = rnd.uniform(0.6, 1.3)
        chispas += (f'<g>{ciclo("translate", ["0 0", f"{f(x * 0.35)} {f(y * 0.25)}"], p, rnd.random(), "0.16 1 0.3 1")}'
                    f'<circle cx="{f(x)}" cy="{f(y)}" r="{rnd.uniform(4, 9):.1f}" fill="#e8feff">'
                    f'<animate attributeName="opacity" dur="{p:.2f}s" repeatCount="indefinite" values="1;0"/></circle></g>')
    cuerpo = (f'<clipPath id="{uid}gr"><path d="{d}"/></clipPath><g clip-path="url(#{uid}gr)">{interior}</g>'
              + borde + chispas)
    abre = transforma("scale", [0, t, t + 0.35, t + 0.9, dur], ["0 0.05", "0 0.05", "0.08 1", "1 1", "1.05 1.03"], dur, LLEGA)
    return f'<g transform="translate({f(cx)} {f(cy)})"><g>{abre}{borde if False else cuerpo}</g></g>'


def paris(uid):
    """El mundo del otro lado: otra ciudad, de noche y con neones."""
    out = fondo_grad(uid + "par", [(0, "#241048"), (1, "#c0507a")])
    rnd = random.Random(2)
    out += "".join(circ(rnd.uniform(-300, 300), rnd.uniform(-420, 0), rnd.uniform(2, 4), "#fff") for _ in range(26))
    out += circ(130, -230, 60, "#ffe9b8")
    out += forma("M -20 -250 L 0 -250 Q 14 60 90 250 L 44 250 Q -10 120 -64 250 L -110 250 Q -34 60 -20 -250 Z", "#120a26", 0)
    out += linea("M -56 70 H 36 M -36 -50 H 16 M -10 -250 V -310", "#120a26", 16)
    out += "".join(r_(x, h, 76, 500, "#160c30") for x, h in ((-300, 130), (-214, 190), (100, 180), (188, 120)))
    out += "".join(r_(x, y, 14, 20, "#ffd45a") for x in (-276, -190, 122, 210) for y in range(220, 340, 46))
    out += (f'<g>{r_(-190, -110, 150, 62, "none", 0, 12)}<rect x="-190" y="-110" width="150" height="62" rx="12" '
            f'fill="#1a0a2a" stroke="#ff4fa0" stroke-width="8"/>{texto(-115, -65, "CINE", 42, "#7ff0ff")}'
            f'<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;0.5;1;1"/></g>')
    return out


def songbird(uid, x, y, s, ojo="#ff3a2e", aletea=1.1):
    """Pájaro mecánico: cobre remachado, alas de lamas y un ojo que brilla. Mira a la izquierda."""
    cobre, hierro, cuero = "#a8703c", "#4a5a68", "#7a4634"

    def ala(dx, dy, color, escala, fase, sentido):
        lamas = ""
        for i in range(6):
            a = -100 + i * 21
            largo = 380 - i * 30
            ex, ey = largo * math.cos(math.radians(a)), largo * math.sin(math.radians(a))
            nx, ny = -ey / largo * 46, ex / largo * 46
            lamas += forma(f"M 0 0 Q {f(ex * 0.5 - nx)} {f(ey * 0.5 - ny)} {f(ex)} {f(ey)} "
                           f"Q {f(ex * 0.6 + nx)} {f(ey * 0.6 + ny)} 0 30 Z",
                           color if i % 2 else claro(color, 0.14), 8)
            lamas += circ(ex * 0.34, ey * 0.34 + 8, 7, ORO, 3)
        lamas += circ(0, 10, 44, hierro, 9) + circ(0, 10, 16, ORO, 6)
        bate = ciclo("rotate", [f"{-16 * sentido}", f"{20 * sentido}", f"{-16 * sentido}"], aletea, fase)
        return en(dx, dy, g(lamas, bate), escala)

    out = ala(70, -60, oscuro(hierro, 0.25), 0.82, 0.12, 1)
    for i, a in enumerate((-14, 6, 26)):
        out += en(200, 40, forma("M 0 -24 L 250 -10 Q 280 8 250 24 L 0 24 Z", cuero if i != 1 else cobre, 8), 1.0, a)
    out += forma("M -90 -20 C -60 -130 180 -120 240 20 C 270 130 90 180 -10 150 C -100 120 -120 60 -90 -20 Z", cobre, 10)
    out += forma("M -40 30 C 20 -30 140 -10 160 70 C 130 150 -10 150 -40 30 Z", cuero, 8)
    out += linea("M -18 50 L 140 70 M 0 100 L 120 112", "#d9b25a", 5, 0.9)
    out += "".join(circ(cx, cy, 8, ORO, 3) for cx, cy in ((-60, -30), (-10, -76), (60, -90), (130, -68), (196, -20), (226, 44)))
    for dx in (-20, 90):
        out += linea(f"M {dx} 150 l -14 70 l -44 26 m 44 -26 l 6 44 m -6 -44 l 40 34", TINTA, 26)
        out += linea(f"M {dx} 150 l -14 70 l -44 26 m 44 -26 l 6 44 m -6 -44 l 40 34", hierro, 12)
    cabeza = (forma("M -20 40 C -60 -20 -90 -60 -130 -70 L -60 -120 C -20 -90 20 -60 30 0 Z", hierro, 9)
              + forma("M -200 -176 C -100 -220 -40 -150 -60 -80 C -80 -20 -190 -20 -224 -84 Z", cobre, 10)
              + forma("M -212 -128 C -310 -150 -370 -96 -360 -34 C -330 -70 -300 -80 -276 -72 L -214 -70 Z", ORO, 9)
              + forma("M -214 -66 L -296 -52 C -268 -20 -232 -26 -202 -48 Z", "#c48a34", 8)
              + forma("M -130 -196 L -60 -262 L -80 -188 L -10 -212 L -62 -150 Z", cuero, 8)
              + circ(-148, -112, 60, hierro, 10) + circ(-148, -112, 42, "#141020", 6)
              + atm.brillo(uid + "ojo", -148, -112, 130, 130, ojo, 0.85)
              + f'<circle cx="-148" cy="-112" r="30" fill="{ojo}"><animate attributeName="r" dur="0.8s" '
                f'repeatCount="indefinite" values="30;34;30"/></circle>' + circ(-160, -124, 9, "#ffffff"))
    out += g(cabeza, ciclo("rotate", ["-4", "4", "-4"], 1.6))
    out += ala(110, -20, hierro, 1.0, 0.0, 1)
    return en(x, y, out, s)


def lineas_velocidad(semilla, n=16, color="#ffffff", y0=260, y1=1300, dx=-1400):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y, l = rnd.uniform(200, 1500), rnd.uniform(y0, y1), rnd.uniform(90, 240)
        p = rnd.uniform(0.4, 0.8)
        out += (f'<g opacity="{f(rnd.uniform(0.35, 0.75))}">{linea(f"M {f(x)} {f(y)} h {f(l)}", color, 6)}'
                f'<animateTransform attributeName="transform" type="translate" dur="{p:.2f}s" '
                f'begin="{-rnd.random() * p:.2f}s" repeatCount="indefinite" values="0 0;{dx} {f(-dx * 0.14)}"/></g>')
    return out


def sobre_entra(x, y, s, giro, contenido, t, desde, dur):
    return mueve(en(x, y, contenido, s, giro), [0, t, t + 0.6, dur], [desde, desde, "0 0", "0 -14"], dur)


# ================================================================ planos

def S001():
    """Gancho: Booker se desliza por el riel a toda velocidad."""
    uid, dur = "S001", DUR["S001"]
    fondo, medio = columbia(uid, 3)
    base = POSES["de_pie"].con(brazo_a=((148, 14), (176, 10)), mano_a="puno", brazo_b=((44, 30), (30, 60)),
                               mano_b="puno", pierna_a=((14, -10), (10, -76)), pierna_b=((10, 44), (6, -16)),
                               torso=12, cabeza_baja=4)
    bk = Ligero(BOOKER, base.con(ladeo=10), Vista(giro=16), "determinacion", (0.5, 0), borde="#ffd98a", luz=1,
               parpadeos=(1.7,), claves=[(0.1, {}), (0.7, {"pose": base.con(ladeo=-6)}),
                                         (1.5, {"pose": base.con(ladeo=4, cabeza_baja=8), "expresion": "furia"})])
    ref = Actor(BOOKER, base.con(ladeo=4), Vista(giro=16)).esqueleto()
    enc = Encuadre(580, 1440, 1.12)
    mx, my = enc.punto(ref.marca("mano_a"))
    # el gancho va prendido del riel y los dos entran a la vez
    gancho = (riel(f"M {f(mx - 1000)} {f(my + 44)} L {f(mx + 1000)} {f(my - 164)}", 20)
              + linea(f"M {f(mx)} {f(my + 20)} C {f(mx - 60)} {f(my - 40)} {f(mx + 20)} {f(my - 112)} {f(mx + 52)} {f(my - 50)}", TINTA, 30)
              + linea(f"M {f(mx)} {f(my + 20)} C {f(mx - 60)} {f(my - 40)} {f(mx + 20)} {f(my - 112)} {f(mx + 52)} {f(my - 50)}", "#aab4c4", 14))
    chispas = "".join(f'<g>{ciclo("translate", ["0 0", f"{-90 - 26 * i} {30 + (i % 3) * 34}"], 0.34, i * 0.06, ARRANCA)}'
                      f'{circ(mx + 20, my - 70, 8, "#fff2a0")}</g>' for i in range(7))
    actor = Plano(uid, dur)._actor(0, bk, enc)
    cuerpo = mueve(actor + gancho + chispas, [0, 0.6, dur],
                   ["230 -48", "0 0", "-60 12"], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cuerpo, None)],
                 atmosfera=lineas_velocidad(1, 18), rotulos=[rotulo("BOOKER DEWITT", 340, 72, t=0.35)],
                 vineta=0.45, foco=(560, 760), t_foto=1.7)


def S002():
    """Medio: Booker, y a su espalda crece la sombra del profeta."""
    uid, dur = "S002", DUR["S002"]
    fondo = fondo_grad(uid + "p", [(0, "#3a1220"), (0.55, "#a8402e"), (1, "#2a0c14")])
    fondo += atm.brillo(uid + "l", 620, 640, 640, 640, "#ffb04a", 0.7)
    sombra = (tinte(busto(COMSTOCK, 620, 596, 488, uid + "cf", FANATICO), "#ffc46a", uid + "f", 0.9)
              + tinte(busto(COMSTOCK, 634, 608, 470, uid + "cs", FANATICO), "#14040c", uid + "s"))
    ojos = "".join(f'{atm.brillo(uid + "o" + str(x), x, 608, 66, 42, "#ffdd66", 1)}'
                   f'<ellipse cx="{x}" cy="608" rx="22" ry="11" fill="#fff2a0"/>' for x in (543, 725))
    # la barba larga se adivina en la sombra: es lo que delata al profeta
    pts = [(-104, 4), (-86, 34), (-52, 50), (-30, 42), (0, 46), (30, 42), (52, 50), (86, 34), (104, 4),
           (112, 86), (88, 150), (62, 142), (54, 212), (26, 196), (6, 262), (-18, 204), (-46, 226),
           (-58, 156), (-90, 164), (-112, 90)]
    bigote = ("M 0 42 C 28 36 52 56 58 84 C 34 66 14 64 0 58 C -14 64 -34 66 -58 84 "
              "C -52 56 -28 36 0 42 Z")
    barba = en(628, 606, f'<path d="{suave(pts, tension=0.55)}" fill="#5a3038" stroke="#e09060" stroke-width="4" '
                         f'stroke-linejoin="round"/><path d="{bigote}" fill="#8a5450" stroke="#e09060" stroke-width="3"/>', 1.9)
    medio = escala_en(620, 1000, sombra + barba + opac(ojos, [0, 0.8, 1.15], [0, 0, 1], dur), [0, 0.05, 1.5, dur],
                      ["0.72 0.72", "0.72 0.72", "1.04 1.04", "1.08 1.08"], dur)
    base = POSES["de_pie"].con(cabeza_baja=4)
    bk = Actor(BOOKER, base, Vista(giro=-20), "determinacion", (-0.4, 0), borde="#ffb060", luz=1, parpadeos=(0.3,),
               claves=[(0.7, {}), (1.3, {"pose": base.con(cabeza_giro=24, cabeza_baja=-2), "expresion": DUDA,
                                         "mirada": (0.9, -0.3)})])
    enc = encuadrar("medio", bk.esqueleto(), x=310, ajuste=0.82, dy=310)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(bk, enc)],
                 atmosfera=atm.polvo(4, 30, "#ffcf80", 260, 1300, 0.8), vineta=0.7, foco=(512, 700), t_foto=1.8)


def S003():
    """General picado: 1912, el despacho de un detective sin un centavo."""
    uid, dur = "S003", DUR["S003"]
    hz = 820
    fondo = apartamento(uid, hz)
    medio = (r_(690, 380, 270, 450, "#4a2f24", 9) + r_(720, 420, 210, 150, "#c9b48a", 7)
             + texto(825, 470, "DeWITT", 36, "#2a1c14") + texto(825, 512, "DETECTIVE", 30, "#2a1c14")
             + circ(718, 630, 13, ORO, 5))
    sentado = POSES["sentado"].con(brazo_a=((18, 30), (-24, 82)), brazo_b=((20, 20), (-6, 62)),
                                   mano_a="relajada", mano_b="relajada", torso=14, cabeza_baja=20)
    mira = sentado.con(torso=4, cabeza_giro=34, cabeza_baja=2)
    bk = Actor(BOOKER, sentado, Vista(giro=10, picado=9), "tristeza", (0, 0.4), borde="#ffb45a", luz=-1,
               parpadeos=(0.4, 2.9), claves=[(1.5, {}), (2.2, {"pose": mira, "expresion": "sorpresa", "mirada": (0.9, 0.3)})])
    enc = Encuadre(390, 1230, 0.82)
    silla = r_(265, 700, 250, 420, "#3a2420", 9, 40)
    mesa = (forma("M 90 995 L 690 995 L 740 1070 L 40 1070 Z", "#7a4a2e", 9) + r_(40, 1070, 700, 60, "#5a3420", 9)
            + r_(80, 1130, 60, 300, "#4a2a1a", 9) + r_(640, 1130, 60, 300, "#4a2a1a", 9))
    cosas = (en(190, 995, forma("M -26 0 V -110 L -10 -140 V -176 H 10 V -140 L 26 -110 V 0 Z", "#4f8a5a", 7)
                + r_(-22, -90, 44, 44, "#e8dcc0", 4))
             + en(330, 1030, r_(-80, -30, 160, 68, "#efe6d0", 6, 4) + texto(0, 20, "DEUDA", 38, "#b4242a"), 1.0, -8)
             + en(500, 1026, r_(-76, -28, 152, 62, "#e4dac2", 6, 4) + texto(0, 18, "PAGUE", 34, "#b4242a"), 1.0, 11)
             + lampara(uid, 645, 1010, 1.0))
    carta = (forma("M -86 -44 H 86 V 44 H -86 Z", "#f2e6c4", 7) + linea("M -86 -44 L 0 14 L 86 -44", TINTA, 6)
             + circ(0, 12, 18, "#a8242c", 5))
    sobre = mueve(en(830, 1120, carta, 1.15, -12), [0, 0.7, 1.45, dur], ["420 60", "420 60", "0 0", "-12 0"], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio + silla, ""), actores=[(bk, enc), (mesa + cosas + sobre, None)],
                 rotulos=[rotulo("1912", 320, 124, t=0.2)], atmosfera=atm.polvo(3, 20, "#ffd9a0", 500, 1100, 0.6),
                 vineta=0.72, foco=(450, 800), t_foto=2.7)


def S004():
    """Detalle: la nota del encargo y la foto de la chica."""
    uid, dur = "S004", DUR["S004"]
    fondo = fondo_grad(uid + "m", [(0, "#4a2c20"), (1, "#7a4a2c")])
    fondo += "".join(linea(f"M {X0} {y} q 500 {30 if y % 2 else -24} {X1 - X0} 0", "#3a2018", 6) for y in range(100, 1600, 171))
    fondo += atm.brillo(uid + "l", 700, 500, 700, 700, "#ffc26a", 0.45)
    nota = (forma("M -270 -190 L 270 -176 L 260 190 L -262 180 Z", "#f2e8ca", 8)
            + texto(0, -96, "TRAE A LA CHICA", 46, "#1c1830") + texto(0, -18, "Y SALDARÁS", 46, "#1c1830")
            + texto(0, 50, "LA DEUDA", 58, "#b4242a")
            + linea("M -180 110 H 150 M -180 142 H 60", "#8a7a5a", 6))
    foto = (r_(-150, -185, 300, 372, "#f6f1e2", 8, 8) + r_(-126, -162, 252, 278, "#c9a878", 5)
            + f'<clipPath id="{uid}f"><rect x="-126" y="-162" width="252" height="278"/></clipPath>'
            + f'<g clip-path="url(#{uid}f)">{busto(ELIZABETH, 0, -30, 168, uid + "e", SONRIE, -8)}</g>'
            + r_(-126, -162, 252, 278, "none", 6) + texto(0, 165, "LA CHICA", 36, "#3a2a1c"))
    n_ = sobre_entra(500, 555, 1.12, -4, nota, 0.0, "-700 80", dur)
    f2 = sobre_entra(590, 980, 1.15, 7, foto, 0.9, "640 260", dur)
    mano = mueve(mano_grande(uid + "h", 235, 1190, 0.82, BOOKER.piel, BOOKER.color, "AD", giro=38),
                 [0, 0.3, 1.0, 1.7, dur], ["-260 300", "-260 300", "0 0", "24 -20", "30 -24"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(n_ + f2 + mano, None)],
                 atmosfera=atm.polvo(5, 24, "#ffd9a0", 260, 1250, 0.6), vineta=0.66, foco=(540, 760), t_foto=2.6)


def S005():
    """Elizabeth tras los barrotes de su torre."""
    uid, dur = "S005", DUR["S005"]
    fondo = fondo_grad(uid + "t", [(0, "#8a7a78"), (1, "#5a4a58")])
    fondo += esc.ladrillos(uid, -100, -100, 1224, 1700, "#a89484", "#6a5a58", 1.7)
    arco = "M 162 1210 V 620 C 162 340 862 340 862 620 V 1210 Z"
    dentro = fondo_grad(uid + "in", [(0, "#ffdc9a"), (1, "#b86a5a")]) + atm.brillo(uid + "in", 512, 640, 420, 420, "#fff3c8", 0.8)
    a = POSES["de_pie"].con(brazo_b=((24, 40), (20, 150)), brazo_a=((24, 40), (20, 150)), mano_a="sujeta",
                            mano_b="sujeta", cabeza_baja=12)
    el = Actor(ELIZABETH, a, Vista(giro=-6), "tristeza", (0, 0.5), parpadeos=(0.3, 2.4),
               claves=[(0.8, {}), (1.5, {"pose": a.con(cabeza_baja=-2, cabeza_ladeo=7), "expresion": "neutral",
                                         "mirada": (0.2, -0.2)})])
    enc = encuadrar("primer", el.esqueleto(), x=512, ajuste=0.6, dy=330)
    actor = Plano(uid, dur)._actor(0, el, enc)
    medio = (f'<clipPath id="{uid}v"><path d="{arco}"/></clipPath><g clip-path="url(#{uid}v)">{dentro}'
             f'{actor}</g>')
    rejas = "".join(linea(f"M {x} 380 V 1210", TINTA, 30) + linea(f"M {x} 380 V 1210", "#5a5a6e", 16)
                    for x in (222, 318, 706, 802))
    rejas += linea("M 170 1080 H 854", TINTA, 36) + linea("M 170 1080 H 854", "#5a5a6e", 20)
    medio += f'<g clip-path="url(#{uid}v)">{rejas}</g>'
    medio += linea(arco, TINTA, 46) + linea(arco, "#d9c4a0", 26) + r_(110, 1200, 804, 60, "#d9c4a0", 9, 10)
    candado = (linea("M -30 -20 V -52 C -30 -92 30 -92 30 -52 V -20", TINTA, 24) + linea("M -30 -20 V -52 C -30 -92 30 -92 30 -52 V -20", "#aab4c4", 12)
               + r_(-52, -28, 104, 88, ORO, 8, 14) + circ(0, 8, 11, TINTA) + linea("M 0 8 V 36", TINTA, 9))
    medio += en(512, 1160, g(candado, ciclo("rotate", ["-9", "9", "-9"], 1.3)))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), atmosfera=atm.polvo(6, 34, "#fff0c0", 300, 1200, 0.8),
                 rotulos=[rotulo("ELIZABETH", 320, 84, t=0.3)], vineta=0.62, foco=(512, 760), t_foto=2.2)


def S006():
    """Gran general: Columbia entera flotando."""
    uid, dur = "S006", DUR["S006"]
    fondo = cielo(uid) + nube(160, 420, 0.7, op=0.9) + nube(640, 300, 0.5, op=0.85, deriva=-30)
    fondo += f'<g opacity="0.85">{isla(uid + "a", 250, 520, 0.36, 2)}{isla(uid + "b", 700, 560, 0.3, 4)}</g>'
    medio = (riel("M -200 1010 C 150 850 330 1090 520 960 S 900 780 1300 900", 12)
             + mueve(isla(uid + "c", 780, 830, 0.66, 5), [0, dur], ["60 30", "-20 -16"], dur, SUAVE)
             + mueve(isla(uid + "d", 320, 1040, 0.95, 7), [0, dur], ["-50 70", "10 -10"], dur, LLEGA))
    zepelin = (forma("M -130 0 C -100 -66 90 -66 140 0 C 90 66 -100 66 -130 0 Z", "#e8d2a4", 7)
               + forma("M -126 -8 L -180 -46 L -160 0 L -180 46 L -126 8 Z", "#c8454a", 6)
               + r_(-30, 54, 70, 26, "#8a5a34", 6, 8) + linea("M -90 -30 Q 0 -52 90 -30 M -100 24 Q 0 50 100 24", "#a8845a", 5))
    medio += mueve(en(120, 690, zepelin, 0.75), [0, dur], ["0 0", "330 -30"], dur, "0.3 0.3 0.7 0.7")
    frente = nube(40, 1400, 1.9, deriva=90, periodo=5) + nube(1010, 1330, 1.6, deriva=-90, periodo=5)
    aves = "".join(mueve(linea(f"M {x} {y} q 16 -18 32 0 q 16 -18 32 0", TINTA, 7), [0, dur], ["0 0", "-160 -60"], dur, SUAVE)
                   for x, y in ((760, 400), (840, 450), (900, 385)))
    return Plano(uid, dur, esc.Capas(fondo, medio + aves, frente), vineta=0.4, foco=(512, 800), t_foto=2.0)


def S007():
    """Contrapicado: el profeta Comstock alza los brazos ante su pueblo."""
    uid, dur = "S007", DUR["S007"]
    fondo = cielo(uid)
    rayos = "".join(f'<path d="M 0 0 L {f(1200 * math.cos(a - 0.09))} {f(1200 * math.sin(a - 0.09))} '
                    f'L {f(1200 * math.cos(a + 0.09))} {f(1200 * math.sin(a + 0.09))} Z" fill="#fff0b0" opacity="0.4"/>'
                    for a in (i * math.pi / 8 for i in range(16)))
    fondo += (f'<g transform="translate(512 640)"><g>{ciclo("rotate", ["0", "11", "22"], 6, curvas="0 0 1 1")}{rayos}</g></g>'
              + atm.brillo(uid + "h", 512, 640, 440, 440, "#fff6cc", 0.95))
    medio = bandera(110, 640, 1.5) + bandera(812, 560, 1.4)
    a = POSES["de_pie"].con(cabeza_baja=6)
    alza = a.con(brazo_a=((104, 24), (150, 30)), brazo_b=((104, 24), (150, 30)), mano_a="abierta", mano_b="abierta",
                 cabeza_baja=8)
    cs = Actor(COMSTOCK, a, Vista(giro=-4, picado=-13), FANATICO, (0, 0.3), borde="#ffd46a", luz=-1, parpadeos=(),
               claves=[(0.15, {}), (0.85, {"pose": alza})])
    enc = Encuadre(512, 1430, 1.12)
    balcon = (r_(150, 1150, 724, 46, "#efe4c8", 9, 10)
              + "".join(r_(x, 1196, 36, 130, "#d9c8a4", 7, 14) for x in range(182, 850, 82))
              + r_(130, 1320, 764, 50, "#efe4c8", 9, 8))
    rnd = random.Random(9)
    pueblo = ""
    for i in range(13):
        x = -20 + i * 88 + rnd.uniform(-16, 16)
        y = 1420 + rnd.uniform(-20, 30) + (i % 2) * 40
        cab = circ(x, y, 42, "#2a1c2c") + forma(f"M {f(x - 66)} {f(y + 180)} Q {f(x)} {f(y + 10)} {f(x + 66)} {f(y + 180)} Z", "#2a1c2c", 0)
        if i % 3 == 0:
            cab += r_(x - 30, y - 74, 60, 40, "#2a1c2c") + r_(x - 48, y - 40, 96, 12, "#2a1c2c")
        pueblo += vaiven(cab, 0, 14, 0.9, i * 0.13)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cs, enc), (balcon + pueblo, None)],
                 rotulos=[rotulo("COMSTOCK", 310, 92, t=0.45)], vineta=0.5, foco=(512, 700), t_foto=1.9)


def S008():
    """Medio: Comstock ante el cartel en el que proclama a Elizabeth su hija."""
    uid, dur = "S008", DUR["S008"]
    fondo = fondo_grad(uid + "p", [(0, "#f0c873"), (1, "#a8603c")])
    fondo += "".join(linea(f"M {x} -100 V 1600", "#c8884a", 30, 0.5) for x in range(-100, 1200, 150))
    cartel = (r_(372, 300, 520, 800, "#8a2a2e", 12, 12) + r_(402, 450, 460, 620, "#f2e2bc", 7)
              + atm.brillo(uid + "c", 632, 700, 270, 270, "#ffd86a", 0.95)
              + f'<clipPath id="{uid}c"><rect x="402" y="450" width="460" height="620"/></clipPath>'
              + f'<g clip-path="url(#{uid}c)">{busto(ELIZABETH, 650, 700, 290, uid + "e", "neutral", -10)}</g>'
              + r_(402, 450, 460, 620, "none", 7) + texto(632, 418, "MI HIJA", 92, "#ffe7a0", 14))
    medio = escala_en(632, 700, cartel, [0, 0.45, dur], ["0.86 0.86", "1 1", "1.04 1.04"], dur)
    a = POSES["de_pie"].con(brazo_b=((24, 20), (20, 50)), mano_b="abierta")
    senala = a.con(brazo_b=((84, 6), (112, 10)), mano_b="abierta", cabeza_giro=-6)
    pecho = a.con(brazo_b=((84, 6), (112, 10)), brazo_a=((18, 40), (-70, 70)), mano_a="abierta", cabeza_ladeo=-6)
    cs = Ligero(COMSTOCK, a, Vista(giro=14), FANATICO, (-0.2, 0), borde="#fff0b0", luz=1, parpadeos=(1.9,),
               claves=[(0.1, {}), (0.7, {"pose": senala}), (1.2, {}), (1.8, {"pose": pecho, "expresion": SONRIE})])
    enc = encuadrar("medio", cs.esqueleto(), x=268, ajuste=0.76, dy=390)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cs, enc)],
                 atmosfera=atm.polvo(8, 30, "#fff0c0", 260, 1250, 0.7), vineta=0.66, foco=(512, 700), t_foto=2.1)


def S009():
    """General: la puerta de la celda se abre y Booker la saca."""
    uid, dur = "S009", DUR["S009"]
    hz = 1040
    fondo = esc.ladrillos(uid, -100, -100, 1224, hz + 100, "#8a7486", "#54405a", 1.6)
    fondo += r_(X0, hz, X1 - X0, 700, "#7a4e3a", 9) + "".join(linea(f"M 512 {hz} L {x} 1620", "#5a3628", 6) for x in range(-300, 1400, 200))
    vano = "M 470 1055 V 560 C 470 370 870 370 870 560 V 1055 Z"
    medio = (f'<clipPath id="{uid}v"><path d="{vano}"/></clipPath><g clip-path="url(#{uid}v)">{cielo(uid + "c")}'
             f'{nube(690, 800, 0.8)}{isla(uid + "i", 700, 900, 0.4, 3)}</g>' + linea(vano, TINTA, 40) + linea(vano, "#c9b290", 22))
    medio += atm.brillo(uid + "luz", 670, 760, 420, 520, "#fff0c0", 0.55)
    hoja_ = ("".join(linea(f"M {x} 470 V 1050", TINTA, 24) + linea(f"M {x} 470 V 1050", "#6a6a80", 12) for x in range(486, 872, 64))
             + linea("M 476 560 H 864 M 476 960 H 864", TINTA, 28) + linea("M 476 560 H 864 M 476 960 H 864", "#6a6a80", 15))
    puerta = (f'<g transform="translate(866 0)"><g>{transforma("scale", [0, 0.1, 0.8, dur], ["1 1", "1 1", "0.1 1", "0.08 1"], dur, ARRANCA)}'
              f'<g transform="translate(-866 0)">{hoja_}</g></g></g>')
    a = POSES["de_pie"].con(brazo_b=((40, 40), (60, 70)), mano_b="puno", torso=8)
    tiende = a.con(brazo_b=((46, 44), (66, 56)), mano_b="abierta", torso=2, cabeza_baja=2)
    bk = Actor(BOOKER, a, Vista(giro=42), "determinacion", (0.6, 0), borde="#ffe0a0", luz=1, parpadeos=(1.6,),
               claves=[(0.2, {}), (0.9, {"pose": tiende, "expresion": "neutral"})])
    b = POSES["de_pie"].con(brazo_a=((10, 4), (8, 10)), cabeza_baja=6)
    sale = b.con(brazo_a=((40, 40), (60, 70)), mano_a="abierta", cabeza_baja=-2, cabeza_ladeo=6)
    el = Actor(ELIZABETH, b, Vista(giro=-30), DUDA, (-0.5, 0), borde="#fff0c0", luz=1, parpadeos=(0.9,), fase=0.5,
               claves=[(0.9, {}), (1.7, {"pose": sale, "expresion": SONRIE})])
    paso = transforma("translate", [0, 0.8, 1.8, dur], ["80 -20", "80 -20", "0 0", "-12 0"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio + puerta, ""),
                 actores=[(bk, Encuadre(262, 1250, 0.96)), (el, Encuadre(672, 1235, 0.92), paso)],
                 atmosfera=atm.polvo(9, 30, "#fff0c0", 300, 1200, 0.8) + destello(0.75, "#fff6d8", 0.5),
                 vineta=0.66, foco=(512, 800), t_foto=2.3)


def S010():
    """Primer plano: Elizabeth rasga el aire y se ve otro mundo."""
    uid, dur = "S010", DUR["S010"]
    fondo, medio = columbia(uid, 6)
    hueco = grieta(uid, 690, 760, 250, 420, paris(uid), 0.3, dur)
    a = POSES["de_pie"].con(brazo_b=((30, 30), (40, 100)), mano_b="abierta")
    abre = a.con(brazo_b=((80, 38), (100, 40)), brazo_a=((22, 30), (20, 70)), mano_a="abierta", cabeza_giro=14,
                 cabeza_ladeo=-4, torso=4)
    el = Ligero(ELIZABETH, a, Vista(giro=24), "determinacion", (0.7, 0), borde="#9ff4ff", luz=1, parpadeos=(1.8,),
               claves=[(0.1, {}), (0.8, {"pose": abre}), (1.6, {"expresion": "sorpresa"})])
    enc = encuadrar("medio", el.esqueleto(), x=300, ajuste=0.86, dy=240)
    luz = opac(atm.brillo(uid + "lz", 620, 760, 520, 620, "#8ff0ff", 0.55), [0, 0.4, 1.1, dur], [0, 0, 1, 0.8], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio + luz + hueco, ""), actores=[(el, enc)],
                 atmosfera=destello(0.65, "#dffcff", 0.6), vineta=0.55, foco=(600, 760), t_foto=2.0)


def S011():
    """Huida: los dos corren y Songbird se les echa encima."""
    uid, dur = "S011", DUR["S011"]
    fondo = cielo(uid) + nube(180, 420, 0.8) + nube(860, 700, 1.0, deriva=-50)
    fondo += f'<g opacity="0.8">{isla(uid + "a", 180, 850, 0.4, 2)}</g>'
    medio = nube(100, 1230, 1.5) + nube(900, 1300, 1.7, deriva=-60)
    medio += r_(-200, 1150, 1400, 50, "#e4d3ac", 9) + r_(-200, 1200, 1400, 70, "#8a6a54", 9)
    medio += "".join(mueve(linea(f"M {x} 1152 l -30 46", "#a8906a", 8), [0, dur], ["0 0", "700 0"], dur, "0 0 1 1") for x in range(-800, 1100, 140))
    ave = mueve(songbird(uid, 650, 665, 1.08, "#ff3a2e", 0.9), [0, 0.2, 1.5, 2.6, dur],
                ["420 -330", "420 -330", "0 0", "-20 30", "-70 74"], dur, SUAVE)

    def corre(p, id_, x, sc, giro, expr, fase):
        a = POSES["correr"].con(cabeza_giro=10)
        b = a.con(pierna_a=a.pierna_b, pierna_b=a.pierna_a, brazo_a=a.brazo_b, brazo_b=a.brazo_a)
        return bucle(p, a, b, x, 1158, sc, uid + id_, giro, expr, 0.6, (-0.4, 0), fase)

    pareja = mueve(corre(ELIZABETH, "e", 250, 0.7, -60, "miedo", 0.15) + corre(BOOKER, "b", 540, 0.74, -66,
                   "determinacion", 0), [0, dur], ["90 0", "-20 0"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(ave + pareja, None)],
                 atmosfera=lineas_velocidad(2, 12, "#ffffff", 850, 1300, -1500),
                 rotulos=[rotulo("SONGBIRD", 300, 92, caja="#c8303a", t=1.0)], vineta=0.55,
                 foco=(512, 760), t_foto=2.6)


def S012():
    """Detalle: el dedal se levanta y falta la punta del meñique."""
    uid, dur = "S012", DUR["S012"]
    fondo = fondo_grad(uid + "f", [(0, "#f6c98a"), (1, "#6a5a8a")])
    fondo += atm.brillo(uid + "l", 512, 900, 620, 620, "#fff0c0", 0.7)
    medio = ""
    dedal = transforma("translate", [0, 0.9, 1.7, dur], ["0 0", "0 0", "70 -120", "78 -132"], dur, SUAVE)
    mano = mueve(mano_grande(uid + "h", 440, 1090, 1.3, ELIZABETH.piel, ELIZABETH.color, corto=True, dedal=dedal, giro=6),
                 [0, 0.6, dur], ["0 240", "0 0", "0 -22"], dur)
    a6 = math.radians(6)
    px = 440 + 1.3 * (124 * math.cos(a6) + 162 * math.sin(a6))
    py = 1090 + 1.3 * (124 * math.sin(a6) - 162 * math.cos(a6))
    aro = (f'<circle r="66" fill="none" stroke="{TINTA}" stroke-width="22"/>'
           f'<circle r="66" fill="none" stroke="#ff3a2e" stroke-width="12"/>')
    punto = opac(f'<g transform="translate({f(px)} {f(py)})">{g(aro, ciclo("scale", ["1 1", "1.16 1.16", "1 1"], 0.8))}</g>',
                 [0, 1.7, 1.95], [0, 0, 1], dur)
    # Booker lo mira desde la viñeta de arriba
    ojos = (f'<clipPath id="{uid}o"><rect x="132" y="250" width="760" height="250" rx="30"/></clipPath>'
            f'<g clip-path="url(#{uid}o)">{r_(100, 240, 840, 270, "#7ab8e8")}')
    a = POSES["de_pie"]
    bk = Actor(BOOKER, a, Vista(giro=0), "neutral", (0.3, 0.2), parpadeos=(0.5,), respira=False,
               claves=[(1.2, {}), (1.8, {"expresion": "sorpresa", "mirada": (0.4, 0.8), "pose": a.con(cabeza_baja=8)})])
    esq = rig.Esqueleto(BOOKER, a, Vista())
    s = 3.0
    ex, ey = esq.marca("ojos")
    enc = Encuadre(512 - ex * s, 388 - ey * s, s)
    ojos += Plano(uid, dur)._actor(1, bk, enc) + "</g>"
    ojos += r_(132, 250, 760, 250, "none", 16, 30)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(mano + punto + mueve(ojos, [0, 0.5, dur], ["-900 0", "0 0", "0 0"], dur), None)],
                 atmosfera=atm.polvo(10, 24, "#ffffff", 560, 1250, 0.6), vineta=0.55, foco=(512, 800), t_foto=2.9)


def S013():
    """De un primer plano en Columbia al recuerdo: el apartamento de 1893."""
    uid, dur = "S013", DUR["S013"]
    hz = 900
    fondo = apartamento(uid, hz) + lampara(uid, 640, 920, 1.0)
    medio = r_(560, 920, 190, 34, "#5a3420", 8, 6) + r_(580, 954, 22, 240, "#4a2a1a", 8) + r_(706, 954, 22, 240, "#4a2a1a", 8)
    medio += cuna(810, 1150, 0.82)
    sentado = POSES["sentado"].con(brazo_a=((20, 40), (-44, 112)), brazo_b=((20, 40), (-44, 112)), mano_a="abierta",
                                   mano_b="abierta", torso=22, cabeza_baja=20)
    silla = r_(255, 760, 220, 380, "#3a2420", 9, 40)
    medio += silla + fijo(BOOKER, sentado, 370, 1230, 0.8, uid + "s", 18, "tristeza", (0, 0.5), respira=True)
    medio += "".join(en(x, y, r_(-58, -22, 116, 46, "#e8dcc0", 6, 4) + texto(0, 12, "DEUDA", 28, "#b4242a"), 1.0, gi)
                     for x, y, gi in ((200, 1240, -16), (520, 1270, 12), (330, 1320, 4)))
    # capa del presente: los ojos de Booker, que se deshacen en el recuerdo
    hoy = fondo_grad(uid + "h", [(0, "#4aa0e0"), (1, "#ffd99a")])
    a = POSES["de_pie"]
    bk = Actor(BOOKER, a, Vista(), "neutral", (0, 0), parpadeos=(), claves=[
        (0.2, {}), (0.85, {"expresion": "sorpresa", "pose": a.con(cabeza_baja=6)})])
    enc = encuadrar("primerisimo", bk.esqueleto(), x=512, ajuste=1.0, dy=110)
    hoy += Plano(uid, dur)._actor(2, bk, enc)
    presente = opac(escala_en(512, 640, hoy, [0, 1.2, 1.9], ["1 1", "1.18 1.18", "1.5 1.5"], dur), [0, 1.25, 1.85], [1, 1, 0], dur)
    lluvia = opac(atm.lluvia(13, 60, 44, 3, 0.22, 1100), [0, 1.3, 1.9], [0, 0, 1], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), delante="",
                 atmosfera=lluvia + presente + destello(1.35, "#dfe8ff", 0.7, 0.55),
                 rotulos=[rotulo("20 AÑOS ATRÁS", 290, 72, caja="#c9d4ee", t=1.8)], vineta=0.7, foco=(500, 800),
                 t_foto=3.2)


def desconocido(uid, x, y, s, color="#07070f"):
    """El desconocido de la puerta: Comstock todavía en sombra."""
    a = POSES["de_pie"].con(brazo_a=((26, 40), (20, 90)), brazo_b=((14, 6), (10, 16)), mano_a="abierta")
    cuerpo = fijo(COMSTOCK, a, 0, 0, 1.0, uid, -28)
    sombrero = r_(-96, -830, 180, 100, color, 0, 10) + r_(-148, -742, 290, 30, color, 0, 14)
    return en(x, y, tinte(cuerpo, color, uid) + sombrero, s)


def S014():
    """Americano: Booker entrega a su hija en la puerta."""
    uid, dur = "S014", DUR["S014"]
    hz = 1050
    fondo = apartamento(uid, hz)
    puerta = "M 590 1090 V 380 H 920 V 1090 Z"
    medio = (f'<path d="{puerta}" fill="#3a4a74"/>'
             f'<clipPath id="{uid}p"><path d="{puerta}"/></clipPath><g clip-path="url(#{uid}p)">{atm.lluvia(14, 70, 46, 3, 0.6, 1200)}'
             f'{atm.brillo(uid + "f", 760, 640, 260, 330, "#c9dcff", 0.75)}</g>' + linea(puerta, TINTA, 34) + linea(puerta, "#6a4632", 18))
    medio += cuna(170, 1190, 0.7, con_bebe=False)
    extrano = mueve(desconocido(uid + "d", 800, 1250, 0.86), [0, 0.9, dur], ["90 0", "0 0", "-12 0"], dur)
    a = POSES["de_pie"].con(brazo_a=((10, 46), (-36, 100)), brazo_b=((14, 40), (-20, 96)), mano_a="sujeta",
                            mano_b="sujeta", cabeza_baja=20)
    entrega = a.con(brazo_a=((20, 60), (30, 88)), brazo_b=((36, 56), (60, 74)), torso=8, cabeza_baja=12)
    bk = Actor(BOOKER, a, Vista(giro=32), "tristeza", (0.2, 0.6), borde="#9fb8ff", luz=1, parpadeos=(0.6, 2.8),
               claves=[(1.3, {}), (2.3, {"pose": entrega, "mirada": (0.5, 0.3)})])
    enc = Encuadre(310, 1330, 1.04)
    nina = mueve(bebe(470, 870, 0.95, -8), [0, 1.3, 2.3, dur], ["-60 16", "-60 16", "62 -8", "78 -10"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(extrano, None), (bk, enc), (nina, None)],
                 rotulos=[rotulo("ANNA", 330, 100, caja="#f2a9b8", t=1.0)], vineta=0.66, foco=(500, 800), t_foto=2.8)


def S015():
    """Contrapicado medio: la sombra se ilumina y es Comstock, con la niña en brazos."""
    uid, dur = "S015", DUR["S015"]
    fondo = fondo_grad(uid + "f", [(0, "#0a0c1c"), (1, "#2a3054")])
    fondo += atm.brillo(uid + "l", 512, 560, 520, 620, "#b8ccff", 0.6)
    medio = atm.lluvia(15, 80, 46, 3, 0.35, 1300)
    a = POSES["de_pie"].con(brazo_a=((18, 40), (-50, 96)), brazo_b=((18, 40), (-50, 96)), mano_a="sujeta",
                            mano_b="sujeta", cabeza_baja=10)
    cs = Actor(COMSTOCK, a, Vista(giro=-8, picado=-10), "neutral", (0, 0.5), borde="#a8c4ff", luz=1, parpadeos=(),
               claves=[(0.6, {}), (1.4, {"expresion": FANATICO, "mirada": (0, 0.1), "pose": a.con(cabeza_baja=2)})])
    enc = encuadrar("medio", cs.esqueleto(), x=512, ajuste=0.9, dy=230)
    actor = Plano(uid, dur)._actor(0, cs, enc)
    grupo = actor
    esq = cs.esqueleto()
    mx, my = enc.punto(lerp(esq.marca("mano_a"), esq.marca("mano_b"), 0.5))
    nina = vaiven(bebe(mx - 6, my - 6, 1.05, -10, True), 0, 6, 2.2)
    negro = opac(tinte(desconocido_estatico(uid, enc, a), "#05050c", uid + "n"), [0, 0.5, 1.2], [1, 1, 0], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(grupo + negro + nina, None)],
                 atmosfera=destello(0.75, "#e8f0ff", 0.8), vineta=0.72, foco=(512, 700), t_foto=2.6)


def desconocido_estatico(uid, enc, pose):
    cuerpo = fijo(COMSTOCK, pose, enc.x, enc.y, enc.s, uid + "de", -8)
    esq = rig.Esqueleto(COMSTOCK, pose, Vista(giro=-8))
    cx, cy = enc.punto(esq.marca("coronilla"))
    s = enc.s
    return cuerpo + r_(cx - 90 * s, cy - 70 * s, 180 * s, 110 * s, TINTA, 0, 10) + r_(cx - 150 * s, cy + 20 * s, 300 * s, 34 * s, TINTA, 0, 14)


def S016():
    """Primerísimo: la barba del profeta se borra y debajo está Booker."""
    uid, dur = "S016", DUR["S016"]
    fondo = fondo_grad(uid + "f", [(0, "#2a1650"), (1, "#8a2a3a")])
    fondo += atm.brillo(uid + "l", 512, 640, 620, 620, "#ffd46a", 0.6)
    viejo = busto(COMSTOCK, 512, 660, 600, uid + "c", "neutral")
    joven = busto(BOOKER, 512, 660, 600, uid + "b", "neutral")
    t0, t1 = 0.35, 1.7

    def corte(id_, y_vals, h_vals):
        return (f'<clipPath id="{uid}{id_}"><rect x="-200" y="{y_vals[0]}" width="1400" height="{h_vals[0]}">'
                f'{anima("y", [0, t0, t1], [y_vals[0], y_vals[0], y_vals[1]], dur)}'
                f'{anima("height", [0, t0, t1], [h_vals[0], h_vals[0], h_vals[1]], dur)}</rect></clipPath>')

    cuerpo = (corte("a", (-200, 1560), (2000, 240)) + f'<g clip-path="url(#{uid}a)">{viejo}</g>'
              + corte("b", (-200, -200), (0, 1760)) + f'<g clip-path="url(#{uid}b)">{joven}</g>')
    raya = opac(mueve(atm.brillo(uid + "r", 512, 0, 560, 46, "#ffffff", 1) + linea("M -100 0 H 1124", "#ffffff", 10),
                      [0, t0, t1], ["0 240", "0 240", "0 1560"], dur, SUAVE), [0, t0, t0 + 0.1, t1 - 0.1, t1], [0, 0, 1, 1, 0], dur)
    medio = escala_en(512, 700, cuerpo, [0, dur], ["1 1", "1.07 1.07"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(medio + raya, None)],
                 rotulos=[rotulo("ES ÉL", 320, 104, caja="#c8303a", t=1.75)], vineta=0.66, foco=(512, 700), t_foto=0.99)


def S017():
    """Partido en dos: la bebé de la cuna y la joven son la misma."""
    uid, dur = "S017", DUR["S017"]
    arriba = (f'<clipPath id="{uid}a"><path d="M -100 -100 H 1124 V 690 L -100 830 Z"/></clipPath><g clip-path="url(#{uid}a)">'
              + apartamento(uid, 900, False) + atm.brillo(uid + "l", 512, 520, 420, 320, "#ffc27a", 0.7)
              + en(512, 570, bebe(0, 0, 2.3, -6)) + atm.lluvia(17, 50, 40, 3, 0.3, 1000) + "</g>")
    a = POSES["de_pie"].con(cabeza_baja=4)
    el = Actor(ELIZABETH, a, Vista(giro=0), DUDA, (0, -0.6), parpadeos=(0.4,),
               claves=[(0.8, {}), (1.4, {"mirada": (0, 0), "expresion": "sorpresa", "pose": a.con(cabeza_baja=-2)})])
    esq = el.esqueleto()
    s = 2.0
    ex, ey = esq.marca("ojos")
    enc = Encuadre(512 - ex * s, 990 - ey * s, s)
    abajo = (f'<clipPath id="{uid}b"><path d="M -100 830 L 1124 690 V 1700 H -100 Z"/></clipPath><g clip-path="url(#{uid}b)">'
             + cielo(uid + "c") + nube(120, 1100, 1.1) + nube(930, 1000, 0.9)
             + f'{Plano(uid, dur)._actor(0, el, enc)}</g>')
    corte = linea("M -100 830 L 1124 690", TINTA, 34) + linea("M -100 830 L 1124 690", "#ffe27a", 18)
    igual = escala_en(850, 724, circ(850, 724, 74, "#ffe27a", 12) + texto(850, 757, "=", 104, TINTA), [0, 0.5, 0.85],
                      ["0 0", "0 0", "1 1"], dur)
    escena = (mueve(arriba, [0, 0.55, dur], ["-260 -200", "0 0", "0 0"], dur)
              + mueve(abajo, [0, 0.55, dur], ["260 220", "0 0", "0 0"], dur) + corte + igual)
    return Plano(uid, dur, esc.Capas("", "", ""), actores=[(escena, None)],
                 rotulos=[rotulo("ANNA", 290, 90, caja="#f2a9b8", t=0.7)], vineta=0.5, camara=0, t_foto=1.9)


def noche_faros(uid, hz, semilla=3):
    fondo = fondo_grad(uid + "c", [(0, "#0a1236"), (0.4, "#2a2a6a"), (0.62, "#8a5a8a"), (1, "#8a5a8a")])
    rnd = random.Random(semilla)
    for _ in range(50):
        fondo += (f'<circle cx="{f(rnd.uniform(0, W))}" cy="{f(rnd.uniform(0, hz - 140))}" r="{rnd.uniform(1.4, 3.6):.1f}" fill="#fff6dc">'
                  f'<animate attributeName="opacity" dur="{rnd.uniform(1.2, 2.8):.1f}s" repeatCount="indefinite" values="1;0.25;1"/></circle>')
    return fondo


def S018():
    """General: Elizabeth guía a Booker de la mano hacia el faro."""
    uid, dur = "S018", DUR["S018"]
    hz = 800
    fondo = noche_faros(uid, hz) + mar(uid, hz)
    medio = (forma("M 560 830 Q 760 700 980 830 Z", "#2a2444", 7) + faro(uid, 780, 770, 0.9, True, 2.6)
             + forma("M 660 830 L 800 830 L 640 1700 L 60 1700 Z", "#7a5a44", 9)
             + "".join(linea(f"M {f(660 - 600 * k)} {f(830 + 870 * k)} H {f(800 - 160 * k)}", "#4a3428", 7) for k in (0.08, 0.18, 0.3, 0.45, 0.62)))
    fant = opac(escala_en(230, 640, busto(COMSTOCK, 230, 600, 270, uid + "c", "miedo"), [0, dur], ["1 1", "0.8 0.8"], dur, SUAVE),
                [0, 0.5, 2.2], [0.62, 0.55, 0.0], dur)
    a = POSES["caminar"].con(brazo_b=((40, -30), (52, -20)), mano_b="abierta", cabeza_giro=-44)
    b = a.con(pierna_a=a.pierna_b, pierna_b=a.pierna_a)
    pa = a.con(pierna_a=a.pierna_b, pierna_b=a.pierna_a)
    c = POSES["caminar"].con(brazo_a=((48, 40), (60, 50)), mano_a="abierta", cabeza_baja=6)
    d = c.con(pierna_a=c.pierna_b, pierna_b=c.pierna_a)
    pareja = mueve(bucle(ELIZABETH, a, pa, 650, 1120, 0.6, uid + "e", 30, "determinacion", 0.9, (-0.5, 0), 0, 1, True)
                   + bucle(BOOKER, c, d, 360, 1240, 0.74, uid + "b", 38, "tristeza", 0.9, (0.4, 0), 0.45, 1, True),
                   [0, dur], ["-36 30", "30 -34"], dur, "0.3 0.2 0.7 0.8")
    return Plano(uid, dur, esc.Capas(fondo, medio + fant, ""),
                 actores=[(pareja, None)],
                 atmosfera=atm.niebla(uid, 4, 1300, "#b8a8e0", 0.35, 5), vineta=0.6, foco=(700, 700), t_foto=1.3)


def S019():
    """Picado: el río del bautismo; el agua le devuelve la cara de Comstock."""
    uid, dur = "S019", DUR["S019"]
    fondo = fondo_grad(uid + "c", [(0, "#ffd27a"), (0.3, "#f2a46a"), (1, "#f2a46a")])
    fondo += atm.brillo(uid + "sol", 512, 250, 520, 360, "#fff6c8", 0.95)
    rnd = random.Random(19)
    for i in range(15):
        x = -40 + i * 80
        h = rnd.uniform(120, 250)
        fondo += forma(f"M {f(x - 60)} 560 L {x} {f(560 - h)} L {f(x + 60)} 560 Z", "#5a5a34" if i % 2 else "#6a6a3a", 6)
    fondo += r_(X0, 540, X1 - X0, 1200, "#3f8a9a", 8) + mar(uid + "r", 548, "#d8b078", "#1f5068", "#fff2c0", 19, 46)
    a = POSES["de_pie"].con(brazo_a=((20, 6), (16, 10)), brazo_b=((20, 6), (16, 10)), cabeza_baja=4)
    bk = Actor(BOOKER, a, Vista(giro=-6, picado=14), "neutral", (0, -0.2), borde="#fff0b0", luz=-1, parpadeos=(0.3,),
               claves=[(0.9, {}), (1.8, {"pose": a.con(cabeza_baja=24), "expresion": DUDA, "mirada": (0, 0.9)})])
    enc = Encuadre(512, 1330, 1.02)
    reflejo = busto(COMSTOCK, 512, 1190, 330, uid + "cs", FANATICO)
    reflejo = (f'<ellipse cx="512" cy="1220" rx="300" ry="240" fill="#173a52" opacity="0.55"/>'
               f'<clipPath id="{uid}ref"><ellipse cx="512" cy="1230" rx="300" ry="240"/></clipPath>'
               f'<g clip-path="url(#{uid}ref)"><g opacity="0.82">{vaiven(reflejo, 14, 0, 1.3)}</g>'
               + "".join(linea(f"M 200 {y} q 65 -16 130 0 t 130 0 t 130 0 t 130 0", "#bfe8f0", 6, 0.55) for y in range(1090, 1480, 62))
               + "</g>")
    ondas = "".join(f'<ellipse cx="512" cy="980" rx="140" ry="30" fill="none" stroke="#e8fbff" stroke-width="7" opacity="0">'
                    f'<animate attributeName="rx" begin="{t}s" dur="1.8s" repeatCount="indefinite" values="120;420"/>'
                    f'<animate attributeName="ry" begin="{t}s" dur="1.8s" repeatCount="indefinite" values="30;100"/>'
                    f'<animate attributeName="opacity" begin="{t}s" dur="1.8s" repeatCount="indefinite" values="0.9;0"/></ellipse>'
                    for t in (0, 0.6, 1.2))
    actor = Plano(uid, dur)._actor(0, bk, enc)
    cuerpo = (f'<clipPath id="{uid}w"><rect x="-100" y="-100" width="1224" height="1080"/></clipPath>'
              f'<g clip-path="url(#{uid}w)">{actor}</g>')
    ref = opac(reflejo, [0, 0.7, 1.6], [0, 0, 1], dur)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(ondas + cuerpo + ref, None)],
                 atmosfera=atm.polvo(19, 30, "#fff2c0", 250, 900, 0.9), vineta=0.55, foco=(512, 850), t_foto=2.6)


def S020():
    """Medio: Booker cierra los ojos; el agua sube y todo se va a blanco."""
    uid, dur = "S020", DUR["S020"]
    fondo = fondo_grad(uid + "c", [(0, "#8ab8e8"), (0.45, "#ffe2b0"), (1, "#ffe2b0")])
    fondo += atm.brillo(uid + "sol", 512, 480, 560, 460, "#ffffff", 0.9) + mar(uid, 800, "#e8c890", "#2a6078", "#ffffff", 20)
    medio = ""
    for x, giro, nombre in ((190, 26, "a"), (834, -26, "b")):
        medio += fijo(ELIZABETH, POSES["de_pie"].con(cabeza_baja=12), x, 1330, 0.95, uid + nombre, giro, "tristeza",
                      (0.4 if giro > 0 else -0.4, 0.4), respira=True)
    a = POSES["de_pie"].con(brazo_a=((14, 6), (8, 10)), brazo_b=((14, 6), (8, 10)))
    bk = Actor(BOOKER, a.con(cabeza_baja=8), Vista(), "tristeza", (0, 0.4), borde="#ffffff", luz=-1, parpadeos=(),
               claves=[(0.4, {}), (1.3, {"pose": a.con(cabeza_baja=-8), "expresion": SERENO, "mirada": (0, 0)})])
    enc = encuadrar("medio", bk.esqueleto(), x=512, ajuste=0.84, dy=250)
    agua = mueve(agua_delante(uid, 1120), [0, 0.9, 3.0, dur], ["0 60", "0 40", "0 -190", "0 -230"], dur, SUAVE)
    blanco = (f'<rect width="{W}" height="{H}" fill="#ffffff" opacity="0">'
              f'{anima("opacity", [0, 2.6, 3.55], [0, 0, 0.96], dur)}</rect>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(bk, enc), (agua, None)],
                 atmosfera=atm.polvo(20, 40, "#ffffff", 250, 1100, 0.95) + blanco, vineta=0.4, foco=(512, 700),
                 t_foto=2.3)


def S021():
    """Gran general: infinitos faros e infinitas Elizabeth."""
    uid, dur = "S021", DUR["S021"]
    hz = 700
    fondo = noche_faros(uid, hz, 21) + mar(uid, hz, "#6a5a9a", "#0e1638", "#ffe2a0", 21)
    medio = ""
    rnd = random.Random(21)
    filas = ((706, 0.2, 9), (770, 0.34, 6), (880, 0.56, 4))
    for n, (y, s, cuantos) in enumerate(filas):
        for i in range(cuantos):
            x = 100 + (824 / max(1, cuantos - 1)) * i + rnd.uniform(-18, 18)
            if n == 2 and i in (1, 2):
                continue
            medio += forma(f"M {f(x - 110 * s)} {y} Q {f(x)} {f(y - 40 * s)} {f(x + 110 * s)} {y} Z", "#1c1a36", 4)
            medio += faro(f"{uid}{n}{i}", x, y - 14 * s, s, (i + n) % 2 == 0, 2.4 + (i % 3) * 0.4)
    una = fijo(ELIZABETH, POSES["de_pie"], 0, 0, 1.0, uid + "e", 0, SERENO)
    medio += f'<defs><g id="{uid}eli">{una}</g></defs>'
    gente = ""
    for i, (x, y, s) in enumerate(((190, 930, 0.24), (390, 905, 0.22), (640, 905, 0.22), (850, 930, 0.24),
                                   (130, 1090, 0.42), (330, 1050, 0.36), (700, 1050, 0.36), (900, 1090, 0.42),
                                   (270, 1270, 0.6), (760, 1270, 0.6), (512, 1190, 0.52))):
        fig = (f'<ellipse cx="{x}" cy="{y}" rx="{f(170 * s)}" ry="{f(34 * s)}" fill="#cfe4ff" opacity="0.35"/>'
               f'<use href="#{uid}eli" transform="translate({x} {y}) scale({s})"/>')
        gente += opac(vaiven(fig, 0, 6, 2.4, i * 0.3), [0, 0.1 + i * 0.09, 0.45 + i * 0.09], [0, 0, 1], dur)
    blanco = (f'<rect width="{W}" height="{H}" fill="#ffffff" opacity="0">'
              f'{anima("opacity", [0, 3.55, 4.3], [0, 0, 1], dur)}</rect>')
    acerca = escala_en(512, 760, medio + gente, [0, dur], ["1.12 1.12", "1 1"], dur, "0.2 0.4 0.4 1")
    return Plano(uid, dur, esc.Capas(fondo, acerca, ""), atmosfera=atm.polvo(22, 36, "#fff6dc", 250, 1200, 0.8) + blanco,
                 rotulos=[rotulo("¿LO ADIVINASTE?", 340, 72, t=1.9)], vineta=0.55, foco=(512, 760), t_foto=2.9)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ================================================================ hojas de reparto

def _lamina(cuerpo, color="#e6e8ec", sombras=((512, 250),)):
    suelos = "".join(f'<ellipse cx="{x}" cy="1310" rx="{rx}" ry="30" fill="#05040f" opacity="0.18"/>' for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{color}"/>{suelos}{cuerpo}</svg>')


def hoja_personaje(nombre):
    pie = POSES["de_pie"]
    uid = "hoja" + nombre
    if nombre == "booker":
        pose = pie.con(brazo_b=((24, 30), (26, 120)), mano_b="puno")
        return _lamina(fijo(BOOKER, pose, 512, 1300, 1.4, uid, 8, "determinacion")
                       + mano_grande(uid + "h", 850, 1100, 0.45, BOOKER.piel, BOOKER.color, "AD", giro=-8))
    if nombre == "elizabeth":
        pose = pie.con(brazo_b=((30, 24), (20, 60)), mano_b="abierta")
        return _lamina(fijo(ELIZABETH, pose, 470, 1300, 1.4, uid, -8, SONRIE)
                       + mano_grande(uid + "h", 850, 1100, 0.45, ELIZABETH.piel, ELIZABETH.color, corto=True,
                                     dedal=" ", giro=8))
    if nombre == "comstock":
        return _lamina(fijo(COMSTOCK, pie, 512, 1300, 1.4, uid, -8, FANATICO))
    if nombre == "anna":
        return _lamina(cuna(512, 1150, 2.2, mece=False), sombras=((512, 400),))
    if nombre == "songbird":
        return _lamina(songbird(uid, 560, 800, 1.0, "#ff3a2e"), "#dfe6ee", ((560, 260),))
    raise KeyError(nombre)


HOJAS = ("booker", "elizabeth", "comstock", "songbird", "anna")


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
            print(k, "ok", svg.stat().st_size // 1024, "KB", flush=True)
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
