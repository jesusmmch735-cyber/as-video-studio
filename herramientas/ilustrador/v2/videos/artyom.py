"""
«Metro 2033: la historia de Artyom»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/artyom.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/artyom.py S007 oscuro     # algo suelto

Salida: data/ilustraciones/metro_2033_la_historia_de_artyom/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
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
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, suave, capsula,  # noqa: E402
                     escribir, transforma, ciclo, ciclo_attr, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "metro_2033_la_historia_de_artyom"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-03" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r_ = esc._rect
p_ = esc._path
grad = esc._grad
Capas = esc.Capas

FUEGO = "#ffb13d"
NIEVE = "#e8eef4"
OJOS = "#bff6ff"
NEGRO = "#15131f"


# ================================================================ reparto

ARTYOM = Personaje("artyom", piel="#eebd98", pelo=("corto", "#6b4527"), ojos="#47718a", superior="militar",
                   color="#5d6741", interior="#8d8a7a", pantalon="#424436", zapatos="#2b221b",
                   mandibula="cuadrada", corpulencia=0.98, accesorios=("linterna", "mascara_cuello"))
ARTYOM_MASCARA = ARTYOM.con(nombre="artyom_mascara", accesorios=("linterna", "mascara"))
ARTYOM_VISION = ARTYOM.con(nombre="artyom_vision", accesorios=("linterna",))
HUNTER = Personaje("hunter", piel="#d9a987", pelo=("calvo", "#4a3a30"), ojos="#5d6d76", superior="abrigo",
                   color="#2e303b", interior="#54504a", pantalon="#26272d", zapatos="#141216",
                   mandibula="cuadrada", corpulencia=1.17, barba="sombra",
                   accesorios=("rapado", "cicatrizon", "gabardina"))
LIDER = Personaje("lider_polis", piel="#e3b193", pelo=("corto", "#c3c5ca"), ojos="#566270", superior="militar",
                  color="#6d5a44", interior="#cfc5ad", pantalon="#3d3b35", zapatos="#211b16",
                  mandibula="cuadrada", corpulencia=1.12, accesorios=("boina", "bigote"))
GUARDIA = Personaje("guardia", piel="#d8a27f", pelo=("rizos", "#2a211d"), superior="militar", color="#6a4c3a",
                    pantalon="#35323a", corpulencia=1.02, barba="completa")
VECINA = Personaje("vecina", piel="#efc3a6", pelo=("melena", "#8d5a32"), superior="abrigo", color="#8a4650",
                   pantalon="#474252", mandibula="fina", corpulencia=0.86)
VIEJO = Personaje("viejo", piel="#e2b398", pelo=("raya", "#d5d3cc"), superior="sudadera", color="#4f6672",
                  pantalon="#48413a", corpulencia=0.94, barba="completa")
BANDIDO = Personaje("bandido", piel="#c99271", pelo=("rapado", "#1d1715"), superior="cuero", color="#3a2a28",
                    pantalon="#2b2b30", corpulencia=1.12, barba="sombra", accesorios=("panuelo",))

CERRADOS = replace(cara.EXPRESIONES["neutral"], parpado=1.0, parpado_inf=0.2, boca_ancho=22)
ASOMBRO = replace(cara.EXPRESIONES["sorpresa"], pupila=0.95, boca_abajo=20, boca_arriba=-10, frente=1,
                  ceja_int=-22, ceja_ext=-6)
LOCURA = replace(cara.EXPRESIONES["miedo"], pupila=0.4, boca_ancho=40, boca_arriba=-14, boca_abajo=34,
                 dientes=1, comisura_a=-6, comisura_b=12, ceja_int=-26, ceja_ext=12)
CULPA = replace(cara.EXPRESIONES["tristeza"], parpado=0.45, lagrima=1)


# ================================================================ rasgos propios

_accesorios_base = cara._accesorios
_torso_base = rig._torso


def _mascara(psi, o, cx):
    """Máscara de gas: goma, dos visores (los ojos se ven a través) y el filtro."""
    c = math.cos(psi)
    if c < -0.1:
        return G()
    k = max(0.5, c)
    goma = "#3d4236"
    d = (f"M {f(cx - 84 * k)} -34 Q {f(cx - 46 * k)} -58 {f(cx)} -32 Q {f(cx + 46 * k)} -58 {f(cx + 84 * k)} -34 "
         f"Q {f(cx + 94 * k)} 30 {f(cx + 56 * k)} 82 Q {f(cx)} 134 {f(cx - 56 * k)} 82 "
         f"Q {f(cx - 94 * k)} 30 {f(cx - 84 * k)} -34 Z")
    hueco = ""
    visores = []
    for lado in (-1, 1):
        x = cx + lado * 41 * k
        rx, ry = 33 * k, 30
        hueco += (f" M {f(x - rx)} -6 C {f(x - rx)} 34 {f(x + rx)} 34 {f(x + rx)} -6 "
                  f"C {f(x + rx)} -46 {f(x - rx)} -46 {f(x - rx)} -6 Z")
        visores += [N("ellipse", cx=x, cy=-6, rx=rx, ry=ry, fill="#a9e2ff", fill_opacity=0.14,
                      stroke=TINTA, stroke_width=o * 2.1),
                    N("ellipse", cx=x, cy=-6, rx=rx, ry=ry, fill="none", stroke="#8f9a86", stroke_width=o),
                    N("path", d=f"M {f(x - rx * 0.6)} -16 Q {f(x - rx * 0.4)} -28 {f(x)} -30", fill="none",
                      stroke="#ffffff", stroke_width=o * 0.9, stroke_linecap="round", opacity=0.8)]
    filtro = [N("circle", cx=cx, cy=68, r=33, fill="#6f776a", stroke=TINTA, stroke_width=o * 1.3),
              N("circle", cx=cx, cy=68, r=19, fill="#2a2d28", stroke=TINTA, stroke_width=o * 0.7),
              N("path", d=f"M {f(cx - 14)} 60 h 28 M {f(cx - 17)} 68 h 34 M {f(cx - 14)} 76 h 28", fill="none",
                stroke="#9aa294", stroke_width=o * 0.6, stroke_linecap="round")]
    for lado in (-1, 1):
        x = cx + lado * 62 * k
        filtro += [N("circle", cx=x, cy=66, r=21, fill="#8a8f7e", stroke=TINTA, stroke_width=o),
                   N("circle", cx=x, cy=66, r=9, fill="#565c4e", stroke=TINTA, stroke_width=o * 0.6)]
    return G(N("path", d=d + hueco, fill=goma, fill_rule="evenodd", stroke=TINTA, stroke_width=o * 1.2,
               stroke_linejoin="round"),
             N("path", d=f"M {f(cx - 84 * k)} -30 L -104 -52 M {f(cx + 84 * k)} -30 L 104 -52", fill="none",
               stroke=TINTA, stroke_width=o * 2.4, stroke_linecap="round"),
             *visores, *filtro)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    ver = 1 if c > 0.2 else 0
    extra = []
    if "rapado" in ac:
        extra.append(N("path", d="M -92 -44 C -92 -132 92 -132 92 -44 C 60 -84 -60 -84 -92 -44 Z", fill="#6b5648",
                       opacity=0.28))
        extra.append(N("path", d="M -48 -88 Q -20 -102 14 -98", fill="none", stroke="#fff1e2",
                       stroke_width=o * 1.4, stroke_linecap="round", opacity=0.55))
    if "cicatrizon" in ac:
        x, k, vis = cara._proy(0.55, psi, 92)
        extra.append(N("path", d=f"M {f(x - 6 * k)} -82 L {f(x + 6 * k)} -44 M {f(x + 4 * k)} 16 L {f(x + 16 * k)} 48",
                       fill="none", stroke="#a14f45", stroke_width=o * 1.5, stroke_linecap="round", opacity=vis))
        extra.append(N("path", d=f"M {f(x - 10 * k)} -70 l {f(17 * k)} -5 M {f(x - 5 * k)} -56 l {f(17 * k)} -5 "
                                 f"M {f(x + 2 * k)} 32 l {f(17 * k)} -5",
                       fill="none", stroke="#a14f45", stroke_width=o * 0.7, stroke_linecap="round", opacity=vis))
    if "bigote" in ac:
        extra.append(N("path", d=f"M {f(cx)} 40 C {f(cx - 18)} 34 {f(cx - 40)} 42 {f(cx - 50)} 62 "
                                 f"C {f(cx - 30)} 52 {f(cx - 12)} 54 {f(cx)} 50 C {f(cx + 12)} 54 {f(cx + 30)} 52 "
                                 f"{f(cx + 50)} 62 C {f(cx + 40)} 42 {f(cx + 18)} 34 {f(cx)} 40 Z",
                       fill="#d7d9dd", stroke=TINTA, stroke_width=o * 0.8, opacity=ver))
    if "boina" in ac:
        extra.append(N("path", d="M -104 -60 C -150 -100 -90 -158 10 -150 C 110 -146 150 -112 112 -70 "
                                 "C 60 -92 -40 -90 -104 -60 Z", fill="#8c2b32", stroke=TINTA, stroke_width=o * 1.2))
        extra.append(N("path", d=f"M {f(cx - 100 + 20 * c)} -68 Q {f(cx)} -96 {f(cx + 96 - 10 * c)} -76",
                       fill="none", stroke="#4d151a", stroke_width=o * 2.2, stroke_linecap="round"))
        extra.append(N("circle", cx=cx - 34 * c, cy=-108, r=11, fill="#e8c35a", stroke=TINTA, stroke_width=o * 0.8))
    if "panuelo" in ac:
        extra.append(N("path", d=f"M {f(cx - 92)} 26 Q {f(cx)} 8 {f(cx + 92)} 26 L {f(cx + 46)} 100 "
                                 f"L {f(cx)} 132 L {f(cx - 46)} 100 Z", fill="#8a2f35", stroke=TINTA,
                       stroke_width=o * 1.2, opacity=ver))
    if "mascara" in ac:
        extra.append(_mascara(psi, o, cx))
    return G(_accesorios_base(p, psi, o), *extra)


def _torso(esq, uid, o, luz):
    p = esq.p
    ac = p.accesorios
    capas = [_torso_base(esq, uid, o, luz)]
    frente = math.cos(math.radians(esq.vista.giro)) > -0.2
    if "gabardina" in ac:
        anc = p.corpulencia
        cad = [esq.proy(esq.piernas3[n][0]) for n in "ab"]
        rod = [esq.proy(esq.piernas3[n][1]) for n in "ab"]
        izq, der = sorted(zip(cad, rod), key=lambda par: par[0][0] + par[1][0])
        a = (izq[0][0] - 44 * anc, izq[0][1] - 26)
        b = (der[0][0] + 44 * anc, der[0][1] - 26)
        c = (der[1][0] + 56 * anc, der[1][1] + 60)
        d = (izq[1][0] - 56 * anc, izq[1][1] + 60)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        n_ = ((c[0] + d[0]) / 2, (c[1] + d[1]) / 2)
        capas.append(N("path", d=f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])} L {f(c[0])} {f(c[1])} "
                                 f"Q {f(n_[0])} {f(n_[1] + 30)} {f(d[0])} {f(d[1])} Z",
                       fill=p.color, stroke=TINTA, stroke_width=o * 1.4, stroke_linejoin="round"))
        capas.append(N("path", d=f"M {f(m[0])} {f(m[1] + 30)} L {f(n_[0])} {f(n_[1] + 12)}", fill="none",
                       stroke=TINTA, stroke_width=o * 1.1, stroke_linecap="round"))
        capas.append(rig._trazo(esq, [(4, -1.4), (0, 0), (4, 1.4)], "#15141a", o * 3))
    if "linterna" in ac:
        # correa del fusil cruzada y la linterna colgada del pecho
        capas.append(rig._trazo(esq, [(182, -0.85), (104, 0.05), (10, 0.95)], "#3a2b1e", o * 3.2))
        if frente:
            (x, y), vis = rig._punto_torso(esq, 108, -0.5, 1.12)
            capas += [N("circle", cx=x, cy=y, r=42, fill="#fff2b0", opacity=0.22 * vis),
                      N("rect", x=x - 21, y=y - 26, width=42, height=52, rx=11, fill="#2c2f36", stroke=TINTA,
                        stroke_width=o, opacity=vis),
                      N("circle", cx=x, cy=y - 2, r=15, fill="#fff3b8", stroke=TINTA, stroke_width=o * 0.8,
                        opacity=vis, extra=ciclo_attr("r", [15, 17, 15], 1.3))]
        else:
            capas.append(rig._trazo(esq, [(182, math.pi - 0.8), (100, math.pi), (10, math.pi + 0.8)], "#3a2b1e",
                                    o * 3.2))
    if "mascara_cuello" in ac and frente:
        (x, y), vis = rig._punto_torso(esq, 30, 0.62, 1.18)
        capas += [N("path", d=f"M {f(x - 34)} {f(y - 26)} Q {f(x)} {f(y - 44)} {f(x + 34)} {f(y - 26)} "
                              f"Q {f(x + 40)} {f(y + 30)} {f(x)} {f(y + 40)} Q {f(x - 40)} {f(y + 30)} "
                              f"{f(x - 34)} {f(y - 26)} Z", fill="#3d4236", stroke=TINTA, stroke_width=o,
                    opacity=vis),
                  N("circle", cx=x - 14, cy=y - 8, r=13, fill="#a9d3e6", stroke=TINTA, stroke_width=o,
                    opacity=vis),
                  N("circle", cx=x + 16, cy=y - 8, r=13, fill="#a9d3e6", stroke=TINTA, stroke_width=o,
                    opacity=vis),
                  N("circle", cx=x + 1, cy=y + 20, r=15, fill="#6f776a", stroke=TINTA, stroke_width=o, opacity=vis)]
    return G(*capas)


cara._accesorios = _accesorios
rig._torso = _torso

_clave_base = rig.Actor.fotogramas_clave
# tres intermedios por gesto bastan y dejan cada SVG en un peso razonable
rig.Actor.fotogramas_clave = lambda self, pasos=3: _clave_base(self, pasos)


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


def vaiven(contenido, dx=0, dy=14, periodo=2.4, fase=0.0):
    return g(contenido, ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0"], periodo, fase))


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" values="1;0"/>{svg}</g>')


def destello(t, color="#ffffff", op=0.8, dur=0.45):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" calcMode="spline" keyTimes="0;0.2;1" '
            f'keySplines="{LLEGA};{SUAVE}" values="0;{op};0"/></rect>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def elip(x, y, rx, ry, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} '
            f'opacity="{f(op)}">{extra}</ellipse>')


def poli(pts, fill, borde=7, op=1, extra=""):
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
    return p_(d, fill, borde, op=op, extra=extra)


def trazo(d, color, ancho, op=1, extra="", borde=0):
    """Línea gruesa; con `borde` lleva contorno de tinta."""
    base = p_(d, "none", ancho + borde * 2) if borde else ""
    return base + p_(d, "none", ancho, color, op, extra)


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes, hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def act(uid, actor, enc, dur):
    return Plano(uid, dur)._actor(0, actor, enc)


def cielo(uid, paradas, y1=H + 200):
    return grad(f"{uid}cielo", paradas) + r_(-160, -200, W + 320, y1 + 200, f"url(#{uid}cielo)")


def txt(x, y, t, tam, color="#1d2a4a", borde=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="Arial Black, Arial" '
            f'font-weight="900" font-size="{f(tam)}" fill="{color}"{b}>{t}</text>')


def suelo_sombra(x, y, rx, op=0.35):
    return elip(x, y, rx, rx * 0.17, "#000000", 0, op)


def nevada(uid, semilla, n=90, op=0.85):
    """Copos que caen en bucle sin costura."""
    rnd = random.Random(semilla)
    periodo = H + 100
    out = ""
    for capa, (dur, rad) in enumerate(((9.0, 3.5), (6.5, 6.0))):
        copos = ""
        for _ in range(n // 2):
            x, y, r = rnd.uniform(-60, W + 160), rnd.uniform(0, periodo), rad * rnd.uniform(0.6, 1.3)
            copos += circ(x, y, r, NIEVE) + circ(x + 120, y - periodo, r, NIEVE)
        out += (f'<g opacity="{op - capa * 0.15:.2f}">{copos}<animateTransform attributeName="transform" '
                f'type="translate" dur="{dur}s" repeatCount="indefinite" values="0 0;-120 {periodo}"/></g>')
    return out


# ---------------------------------------------------------------- objetos

def fogata(uid, x, y, s=1.0, fase=0.0):
    halo = atm.brillo(uid + "fh", x, y - 40 * s, 300 * s, 260 * s, FUEGO, 0.6)
    leno = (trazo("M -90 6 L 70 -28", "#6b4024", 26, borde=7) + trazo("M 90 6 L -70 -28", "#825030", 26, borde=7))
    llamas = ""
    for i, (color, k) in enumerate((("#ff6a2b", 1.0), (FUEGO, 0.72), ("#ffe58a", 0.44))):
        d = "M -62 -10 C -84 -80 -30 -90 -34 -168 C 4 -130 -4 -100 24 -118 C 26 -150 44 -160 46 -178 " \
            "C 74 -120 86 -60 58 -10 Z"
        llama = p_(d, color, 6 if i == 0 else 0)
        llamas += en(0, -8 * i, g(llama, ciclo("scale", [f"{k} {k}", f"{k * 0.9} {k * 1.16}", f"{k * 1.06} {k * 0.9}",
                                                           f"{k} {k}"], 0.7 + 0.13 * i, fase + 0.2 * i)))
    chispas = "".join(
        circ(dx, -90, 5, "#ffd66b", 0, 1, ciclo_attr("cy", [-90, -300 - 30 * j], 1.3 + 0.3 * j, j * 0.5)
             + ciclo_attr("opacity", [1, 0], 1.3 + 0.3 * j, j * 0.5))
        for j, dx in enumerate((-30, 24, 4, -8)))
    piedras = "".join(elip(px, 14, 30, 19, "#4b4650", 7) for px in (-78, -28, 28, 78))
    return halo + en(x, y, leno + llamas + piedras + chispas, s)


def tienda(x, y, w, h, color):
    c = (poli([(-w / 2, 0), (-w * 0.08, -h), (w * 0.1, -h), (w / 2, 0)], color, 8)
         + poli([(-w * 0.2, 0), (0, -h * 0.72), (w * 0.2, 0)], "#ffcf74", 6)
         + poli([(-w * 0.2, 0), (0, -h * 0.72), (-w * 0.06, 0)], oscuro(color, 0.25), 6)
         + p_(f"M {-w * 0.34} {-h * 0.42} l {w * 0.1} {h * 0.06} M {w * 0.3} {-h * 0.3} l {w * 0.08} {-h * 0.02}",
              borde=6, color=oscuro(color, 0.4)))
    return en(x, y, c)


def tendedero(uid, x0, x1, y):
    cuerda = trazo(f"M {x0} {y} Q {(x0 + x1) / 2} {y + 50} {x1} {y}", "#c9b79a", 5)
    ropa = ""
    colores = ("#a24b4b", "#d9d2c0", "#4f7190", "#8a8f5a")
    for i, c in enumerate(colores):
        t = (i + 0.7) / (len(colores) + 0.4)
        x = x0 + (x1 - x0) * t
        yy = y + 100 * t * (1 - t)
        forma = (poli([(-34, 0), (34, 0), (52, 30), (32, 40), (30, 90), (-30, 90), (-32, 40), (-52, 30)], c, 6)
                 if i % 2 == 0 else r_(-24, 0, 48, 104, c, 6, 6))
        ropa += en(x, yy, g(forma, ciclo("rotate", ["-3", "3", "-3"], 2.6, i * 0.5)))
    return cuerda + ropa


def fusil(x, y, s=1.0, ang=0.0):
    """Fusil improvisado: tubos, cinta y madera. El cañón apunta a +x."""
    c = (poli([(-190, -6), (-96, -22), (-90, 16), (-170, 46), (-196, 40)], "#7a5232", 7)
         + r_(-100, -26, 150, 44, "#4a4e57", 7, 8) + r_(40, -20, 170, 18, "#6d727c", 7, 6)
         + r_(40, 2, 110, 14, "#555a63", 6, 6) + r_(-30, 16, 40, 76, "#343740", 7, 8)
         + r_(-68, -44, 80, 18, "#2c2f36", 6, 8)
         + "".join(r_(xx, -30, 18, 54, "#b9a06a", 5, 4) for xx in (-78, 58)) + r_(206, -22, 18, 24, "#2a2c33", 6, 4))
    return en(x, y, c, s, ang)


def fusil_espalda(enc, giro_signo=1):
    """El fusil asomando tras el hombro de un actor colocado en `enc`."""
    return fusil(enc.x + 92 * enc.s * giro_signo, enc.y - 500 * enc.s, enc.s * 0.95, -68 * giro_signo
                 - (0 if giro_signo > 0 else 44))


def mano_oscura(uid, x, y, s=1.0, giro=0, halo=True):
    """La mano negra abierta, de dedos larguísimos. (x, y) es la palma."""
    brillo = atm.brillo(uid + "mh", x, y - 40 * s, 300 * s, 320 * s, "#8fe9ff", 0.5) if halo else ""
    dedos = ((-70, 10, -176, -96), (-42, -40, -96, -250), (0, -56, -2, -292), (44, -40, 88, -256),
             (66, 0, 156, -160))
    d = [capsula((x0 * 1.0, y0), 34, (x1, y1), 16) for x0, y0, x1, y1 in dedos]
    d += [capsula((0, 0), 90, (0, 40), 76), capsula((0, 40), 60, (26, 760), 52)]
    cuerpo = "".join(p_(x_, NEGRO, 18, "#8a7ee0") for x_ in d) + "".join(p_(x_, NEGRO) for x_ in d)
    luces = "".join(trazo(f"M {f(x0 - 8)} {y0 - 20} L {f(x0 + (x1 - x0) * 0.8 - 8)} {f(y0 + (y1 - y0) * 0.8)}",
                          "#6a63b8", 9, 0.8) for x0, y0, x1, y1 in dedos)
    palma = trazo("M -48 6 Q 0 46 50 2", "#4a4478", 9)
    return brillo + en(x, y, cuerpo + luces + palma, s, giro)


def oscuro_fig(uid, x, y, s=1.0, sereno=False, tiende=0, fase=0.0, ojos=True, borde="#7d72d6"):
    """
    Un Oscuro: alto, delgado, negro brillante. (x, y) son los pies; mide ~900.
    `tiende` = ±1 alarga ese brazo hacia delante con la mano abierta.
    Amenazante: encorvado y ojos rasgados. Sereno: erguido y ojos redondos.
    """
    hy = -790 if sereno else -752
    formas = []
    for lado in (-1, 1):
        formas += [capsula((lado * 36, -420), 30, (lado * 62, -220), 18),
                   capsula((lado * 62, -220), 18, (lado * 50, -14), 13),
                   capsula((lado * 50, -12), 17, (lado * 92, 0), 9)]
    formas += [capsula((0, -640), 74, (0, -520), 40), capsula((0, -520), 40, (0, -420), 56),
               capsula((0, -650), 26, (0, hy + 60), 20)]
    manos_ = []
    for lado in (-1, 1):
        hombro = (lado * 78, -648)
        if tiende == lado:
            codo, muneca = (lado * 160, -530), (lado * 252, -566)
            dirs = ((66, -46), (84, -16), (86, 16), (72, 44), (20, -62))
        else:
            ab = 128 if sereno else 176
            codo, muneca = (lado * ab, -470), (lado * (ab + (2 if sereno else 26)), -262)
            dirs = ((-30, 74), (-6, 96), (20, 92), (42, 68))
        formas += [capsula(hombro, 27, codo, 16), capsula(codo, 16, muneca, 12)]
        for dx, dy in dirs:
            manos_.append(capsula(muneca, 13, (muneca[0] + lado * dx, muneca[1] + dy), 6))
    todo = formas + manos_
    cuerpo = "".join(p_(d, NEGRO, 13, borde) for d in todo) + "".join(p_(d, NEGRO) for d in todo)
    reflejos = (trazo("M -52 -644 Q -44 -580 -20 -528", "#8c84e0", 10, 0.75)
                + trazo("M -40 -404 L -60 -240", "#5d57a8", 8, 0.8) + trazo("M 40 -404 L 58 -270", "#5d57a8", 8, 0.5))
    craneo = (f"M 0 {hy - 118} C 92 {hy - 118} 108 {hy - 34} 82 {hy + 22} C 62 {hy + 66} 30 {hy + 90} 0 {hy + 90} "
              f"C -30 {hy + 90} -62 {hy + 66} -82 {hy + 22} C -108 {hy - 34} -92 {hy - 118} 0 {hy - 118} Z")
    cab = p_(craneo, NEGRO, 13, borde) + p_(craneo, NEGRO) + trazo(
        f"M -56 {hy - 74} Q -26 {hy - 102} 14 {hy - 100}", "#b7b0ff", 11, 0.8)
    if ojos:
        cab += atm.brillo(uid + "ob", 0, hy, 170, 90, OJOS, 0.55)
        for lado in (-1, 1):
            if sereno:
                ojo = elip(lado * 38, hy, 28, 34, OJOS) + circ(lado * 34, hy - 8, 9, "#ffffff")
            else:
                ojo = p_(f"M {lado * 8} {hy + 12} C {lado * 18} {hy - 4} {lado * 52} {hy - 26} {lado * 70} {hy - 30} "
                         f"C {lado * 72} {hy} {lado * 44} {hy + 26} {lado * 8} {hy + 12} Z", OJOS)
            cab += g(ojo, ciclo_attr("opacity", [1, 0.7, 1], 1.7, fase + 0.3))
    if sereno:
        cab += trazo(f"M -16 {hy + 54} Q 0 {hy + 62} 16 {hy + 54}", "#8c84e0", 6, 0.9)
    todo_ = cuerpo + reflejos + g(cab, ciclo("rotate", [f"-3 0 {hy + 90}", f"3 0 {hy + 90}", f"-3 0 {hy + 90}"],
                                             4.2, fase))
    return en(x, y, vaiven(todo_, 0, 9, 3.1, fase), s)


def mutante(uid, x, y, s=1.0, fase=0.0, mira=1):
    """Perro sin pelo de cartoon, a la carrera. (x, y) son las patas; mira a la derecha."""
    piel, osc = "#b98a86", "#8a605f"

    def pata(px, py, ang, color):
        forma = (trazo("M 0 0 L 18 54 L 2 104", color, 26, borde=7) + elip(12, 106, 24, 13, color, 6))
        return en(px, py, g(forma, ciclo("rotate", [f"{ang}", f"{-ang}", f"{ang}"], 0.42, fase)))

    cuerpo = (pata(-70, -112, 30, osc) + pata(96, -112, -30, osc)
              + trazo("M -130 -150 Q -200 -170 -214 -232", piel, 18, borde=7)
              + p_("M -142 -140 C -130 -218 -30 -214 30 -188 C 66 -220 136 -212 146 -156 C 150 -92 96 -76 40 -100 "
                   "C -10 -76 -130 -72 -142 -140 Z", piel, 9)
              + p_("M -40 -190 q 12 30 4 60 M -6 -192 q 14 28 6 56 M -80 -186 q 10 26 2 52", borde=6, color=osc)
              + pata(-104, -112, -30, piel) + pata(72, -112, 30, piel))
    cabeza_ = (poli([(112, -226), (92, -306), (160, -250)], piel, 8) + poli([(176, -236), (214, -296), (212, -212)], piel, 8)
               + p_("M 102 -182 C 108 -262 210 -262 232 -204 L 292 -186 C 298 -168 286 -156 268 -156 "
                    "L 220 -150 C 190 -106 106 -116 102 -182 Z", piel, 9)
               + p_("M 176 -150 L 270 -154 C 262 -112 204 -100 176 -150 Z", "#5a1f2a", 7)
               + poli([(196, -151), (208, -132), (220, -152)], "#fff6df", 4)
               + poli([(238, -153), (248, -136), (258, -154)], "#fff6df", 4)
               + circ(182, -206, 17, "#ffe14d", 6) + circ(188, -205, 6, TINTA)
               + trazo("M 156 -234 L 202 -220", TINTA, 9) + circ(288, -180, 11, "#4c2a30", 5))
    todo = cuerpo + g(cabeza_, ciclo("rotate", ["-5 120 -170", "6 120 -170", "-5 120 -170"], 0.84, fase))
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s * mira)} {f(s)})">'
            f'{vaiven(todo, 0, 22, 0.42, fase)}</g>')


def bocadillo(uid, x, y, w, h, t, color="#cfefff", contenido="", dur=4.0, fase=0.0):
    """Susurro: un bocadillo de borde ondulado que entra escalando."""
    pts = []
    for i in range(28):
        a = 2 * math.pi * i / 28
        k = 1.12 if i % 2 else 0.92
        pts.append((math.cos(a) * w / 2 * k, math.sin(a) * h / 2 * k))
    ondas = (trazo(f"M {-w * 0.3} {-h * 0.12} q {w * 0.075} {-h * 0.16} {w * 0.15} 0 t {w * 0.15} 0 t {w * 0.15} 0 "
                   f"t {w * 0.15} 0 M {-w * 0.22} {h * 0.16} q {w * 0.075} {-h * 0.16} {w * 0.15} 0 t {w * 0.15} 0 "
                   f"t {w * 0.15} 0", "#4b4a86", 10) if not contenido else contenido)
    c = p_(suave(pts), color, 8) + ondas
    c = escala_en(0, 0, vaiven(c, 0, 12, 1.9, fase), [t, t + 0.35], ["0.3", "1"], dur)
    return en(x, y, aparece(c, t, 0.2, 0.95))


def anillos(x, y, color, n=4, r1=420, periodo=1.6, ancho=12, aplasta=1.0):
    """Ondas mentales que salen de un punto."""
    out = ""
    for i in range(n):
        b = periodo * i / n
        out += (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="20" ry="20" fill="none" stroke="{color}" stroke-width="{ancho}" '
                f'opacity="0">' + ciclo_attr("rx", [20, r1], periodo, b) + ciclo_attr("ry", [20, r1 * aplasta], periodo, b)
                + ciclo_attr("opacity", [0.9, 0], periodo, b) + "</ellipse>")
    return out


# ---------------------------------------------------------------- escenarios

def tunel(uid, vx=512, vy=640, luz=FUEGO, fuerza=0.55):
    """Túnel circular con dovelas, raíles y cables que fugan a (vx, vy)."""
    f_ = r_(-160, -200, W + 320, H + 400, "#0d0d18")
    for i in range(9, -1, -1):
        k = 0.12 + 0.135 * i ** 1.35
        rx, ry = 440 * k, 500 * k
        cx, cy = vx + (512 - vx) * min(1, k / 1.6), vy + (700 - vy) * min(1, k / 1.6)
        tono = mezcla("#4a4350", "#14131f", min(1, i / 9)) if i else "#6a5a5c"
        f_ += elip(cx, cy, rx, ry, "#0d0d18" if i == 0 else oscuro(tono, 0.25), 0)
        f_ += (f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="none" stroke="{tono}" '
               f'stroke-width="{f(10 + 28 * k)}"/>')
    # los anillos se pintan de fuera adentro para que el fondo quede encima
    anillos_ = ""
    for i in range(10, -1, -1):
        k = (0.14, 0.2, 0.28, 0.37, 0.48, 0.62, 0.79, 0.98, 1.2, 1.46, 1.76)[i]
        cx, cy = vx + (512 - vx) * min(1, k / 1.6), vy + (690 - vy) * min(1, k / 1.6)
        tono = mezcla("#1a1826", "#574c57", min(1, k / 1.1))
        anillos_ += elip(cx, cy, 460 * k, 540 * k, tono, 0)
        anillos_ += elip(cx, cy, 460 * k - 26 * k, 540 * k - 30 * k, mezcla("#12111d", "#2c2735", min(1, k)), 0)
        for a in (200, 235, 270, 305, 340):
            r = math.radians(a)
            anillos_ += circ(cx + 447 * k * math.cos(r), cy + 525 * k * math.sin(r), 7 * k + 1, "#8a7d80")
    f_ = r_(-160, -200, W + 320, H + 400, "#2a2532") + anillos_
    f_ += elip(vx, vy, 64, 76, "#07070d") + atm.brillo(uid + "fd", vx, vy + 30, 190, 170, luz, fuerza)
    suelo = poli([(vx - 40, vy + 70), (vx + 40, vy + 70), (1220, H + 80), (-200, H + 80)], "#1d1a22", 0)
    via = ""
    for i in range(14):
        u = (i / 13) ** 2.1
        y = vy + 92 + (H - vy - 60) * u
        xm = vx + (512 - vx) * u
        w = 34 + 330 * u
        via += r_(xm - w, y, 2 * w, 6 + 30 * u, "#4a3426", 3 + 3 * u, 3)
    for lado in (-1, 1):
        via += poli([(vx + lado * 22, vy + 80), (vx + lado * 27, vy + 80), (512 + lado * 278, H + 80),
                     (512 + lado * 232, H + 80)], "#9298a8", 4)
    cables = "".join(trazo(f"M {vx + sx * 50} {vy + dy * 0.1} Q {512 + sx * 300} {vy + dy * 0.8} "
                           f"{512 + sx * 620} {vy + dy * 1.3}", "#0a0911", 14) for sx in (-1, 1) for dy in (-120, 40))
    return f_, suelo + via + cables


def farol(uid, x, y, s=1.0, fase=0.0):
    return (atm.brillo(uid + "fa", x, y, 210 * s, 200 * s, FUEGO, 0.6, parpadeo=2.6 + fase)
            + en(x, y, trazo("M 0 -70 V -30", "#111118", 8) + r_(-22, -32, 44, 62, "#ffd98a", 7, 12)
                 + r_(-28, -42, 56, 16, "#33303a", 6, 5) + r_(-28, 26, 56, 14, "#33303a", 6, 5), s))


def estacion(uid, hz=980, cartel="VDNJ", cx=512):
    """Andén abovedado convertido en poblado."""
    f_ = cielo(uid, [(0, "#1c1521"), (0.55, "#47303a"), (1, "#241a24")])
    for i, (rx, ry, c) in enumerate(((760, 860, "#33252f"), (640, 720, "#493440"), (520, 590, "#3a2a36"))):
        f_ += elip(512, hz, rx, ry, c, 10)
    for x in (-10, 226, 798, 1034):
        f_ += r_(x - 40, 420, 80, hz - 420, "#6b5258", 8) + r_(x - 58, 392, 116, 44, "#806368", 8, 8)
    f_ += atm.brillo(uid + "am", 512, hz - 90, 560, 380, FUEGO, 0.45)
    if cartel:
        f_ += (r_(cx - 150, 520, 300, 88, "#b73a3a", 9, 14) + txt(cx, 584, cartel, 56, "#fff3e0")
               + trazo(f"M {cx - 112} 520 L {cx - 120} 330 M {cx + 112} 520 L {cx + 120} 330", "#1a141c", 8))
    m = r_(-160, hz, W + 320, H - hz + 200, "#3a2b31", 9)
    m += "".join(p_(f"M {x} {hz} L {512 + (x - 512) * 2.1} {H + 100}", borde=5, color="#533d44")
                 for x in range(-80, 1150, 170))
    m += p_(f"M -100 {hz + 120} H 1130 M -100 {hz + 330} H 1130", borde=5, color="#533d44")
    return f_, m


def ruinas(uid, x, base, w, h, semilla, color="#6f7784"):
    """Bloque soviético desventrado, con ventanas negras y nieve encima."""
    rnd = random.Random(semilla)
    top = [(x, base)]
    n = 6
    for i in range(n + 1):
        xx = x + w * i / n
        yy = base - h * rnd.uniform(0.7, 1.0)
        top += [(xx, yy), (min(x + w, xx + w / n * 0.5), yy + rnd.uniform(-20, 30))]
    top.append((x + w, base))
    out = poli(top, color, 6)
    for yy in range(int(base - h * 0.62), int(base - 30), 56):
        for xx in range(int(x + 20), int(x + w - 34), 48):
            if rnd.random() < 0.8:
                out += r_(xx, yy, 22, 32, "#232733" if rnd.random() < 0.85 else "#3b4150", 3)
    out += "".join(trazo(f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", NIEVE, 12)
                   for a, b in zip(top[1:-2:2], top[2:-1:2]))
    return out


def superficie(uid, hz=1000, semilla=3):
    f_ = cielo(uid, [(0, "#4d5766"), (0.55, "#9aa3ad"), (1, "#c2c4bd")])
    f_ += atm.brillo(uid + "so", 720, 420, 300, 260, "#e9f2c0", 0.6)
    f_ += ruinas(uid, -80, hz, 230, 320, semilla, "#8b929d") + ruinas(uid, 300, hz, 210, 230, semilla + 1, "#98a0a9")
    f_ += ruinas(uid, 720, hz, 260, 360, semilla + 2, "#8b929d")
    m = ruinas(uid, -140, hz + 60, 300, 440, semilla + 3, "#646c79") + ruinas(uid, 870, hz + 60, 300, 420,
                                                                               semilla + 4, "#646c79")
    m += p_(f"M -160 {hz + 30} Q 200 {hz - 40} 470 {hz + 30} Q 760 {hz + 90} 1190 {hz} L 1190 {H + 200} "
            f"L -160 {H + 200} Z", NIEVE, 8)
    m += p_(f"M -160 {hz + 260} Q 260 {hz + 170} 560 {hz + 270} Q 860 {hz + 340} 1190 {hz + 220} L 1190 {H + 200} "
            f"L -160 {H + 200} Z", "#cdd8e4", 7)
    m += niebla_(uid, semilla, hz - 20)
    return f_, m


def niebla_(uid, semilla, y, color="#d7dde2"):
    return atm.niebla(uid, semilla, y, color, 0.45, 4)


def senal_radiacion(x, y, s=1.0):
    c = circ(0, 0, 92, "#ffd23f", 10)
    for a in (90, 210, 330):
        a0, a1 = math.radians(a - 30), math.radians(a + 30)
        c += p_(f"M {f(22 * math.cos(a0))} {f(-22 * math.sin(a0))} L {f(72 * math.cos(a0))} {f(-72 * math.sin(a0))} "
                f"A 72 72 0 0 0 {f(72 * math.cos(a1))} {f(-72 * math.sin(a1))} "
                f"L {f(22 * math.cos(a1))} {f(-22 * math.sin(a1))} A 22 22 0 0 1 {f(22 * math.cos(a0))} "
                f"{f(-22 * math.sin(a0))} Z", TINTA)
    c += circ(0, 0, 13, TINTA)
    return en(x, y, c, s)


def torre(uid, x, base, alto, parpadeo=True):
    """La torre de televisión: fuste de hormigón, góndola y antena a franjas."""
    s = alto / 1000
    c = poli([(-120, 0), (-52, -150), (-30, -300), (-17, -660), (17, -660), (30, -300), (52, -150), (120, 0),
              (66, 0), (30, -110), (0, -130), (-30, -110), (-66, 0)], "#a9adb4", 6)
    c += p_("M 4 -132 L 30 -300 L 17 -660 L 4 -660 Z", "#7f848f")
    for y, w, h in ((-660, 116, 34), (-694, 86, 26), (-722, 62, 30), (-548, 60, 20)):
        c += r_(-w / 2, y - h, w, h, "#c6c9ce", 5, 8) + r_(-w / 2 + 8, y - h * 0.68, w - 16, h * 0.34, "#3c4354")
    for i in range(9):
        c += r_(-9 + i * 0.6, -782 - i * 26, 18 - i * 1.2, 26, "#c9473f" if i % 2 == 0 else "#eef0f2", 3)
    c += trazo("M 0 -1012 V -1040", TINTA, 5)
    if parpadeo:
        c += atm.brillo(uid + "tl", 0, -1042, 60, 60, "#ff4a4a", 0.95, parpadeo=1.6) + circ(0, -1042, 9, "#ff5a55", 3)
    return en(x, base, c, s)


def nido(uid, x, y, s=1.0, ojos=True):
    """Invernadero del jardín botánico, roto, con el nido negro dentro."""
    c = atm.brillo(uid + "ni", 0, -90, 320, 220, "#8f7dff", 0.55)
    c += p_("M -210 0 C -210 -250 210 -250 210 0 Z", "#2e3a4a", 8, op=0.92)
    c += p_("M -150 0 C -150 -170 -110 -186 -70 -190 M -74 0 Q -70 -150 0 -188 M 0 0 V -188 M 74 0 Q 70 -150 0 -188 "
            "M 150 0 C 150 -150 110 -180 80 -186 M -196 -76 Q 0 -118 196 -76", borde=8, color="#9fc3c9")
    c += p_("M -40 -189 L -20 -130 L 6 -158 L 30 -110 L 52 -184", "#8c96a6", 6)
    for i, (px, py, rx) in enumerate(((-120, -40, 52), (-20, -54, 70), (100, -38, 56))):
        c += elip(px, py, rx, rx * 0.85, NEGRO, 6)
        c += trazo(f"M {px - rx * 0.6} {py - 8} Q {px - rx * 0.4} {py - rx * 0.66} {px} {py - rx * 0.66}", "#7d72d6", 7)
        if ojos:
            c += g(elip(px - 12, py - 6, 7, 10, OJOS) + elip(px + 14, py - 6, 7, 10, OJOS),
                   ciclo_attr("opacity", [1, 0.25, 1], 2.1, i * 0.7))
    c += r_(-240, -6, 480, 26, "#59636f", 7, 6)
    return en(x, y, c, s)


def polis_sala(uid, hz=1000):
    f_ = cielo(uid, [(0, "#4b3b2e"), (0.5, "#a9824f"), (1, "#6e5134")])
    for x in (140, 512, 884):
        f_ += p_(f"M {x - 170} {hz} V 560 C {x - 170} 300 {x + 170} 300 {x + 170} 560 V {hz} Z", "#c69c62", 9)
        f_ += p_(f"M {x - 126} {hz} V 580 C {x - 126} 370 {x + 126} 370 {x + 126} 580 V {hz} Z", "#7a5b3b", 7)
    for x in (-46, 326, 698, 1070):
        f_ += r_(x - 46, 470, 92, hz - 470, "#e8d6b2", 8) + r_(x - 64, 434, 128, 46, "#f4e5c4", 8, 8)
        f_ += p_(f"M {x - 18} 488 V {hz - 20} M {x + 18} 488 V {hz - 20}", borde=6, color="#c3ad85")
        f_ += r_(x - 62, hz - 46, 124, 46, "#cbb58c", 8, 6)
    for x in (326, 698):
        f_ += trazo(f"M {x} -100 V 280", TINTA, 7) + atm.brillo(uid + "ch", x, 330, 230, 200, "#fff0b5", 0.75)
        f_ += p_(f"M {x - 80} 300 Q {x} 372 {x + 80} 300", "none", 18, "#f3cd62")
        f_ += "".join(circ(x + dx, 296 + (80 - abs(dx)) * 0.4, 12, "#fff4c8", 5) for dx in (-80, -40, 0, 40, 80))
    m = r_(-160, hz, W + 320, H - hz + 200, "#8d6c4b", 9)
    m += "".join(p_(f"M {x} {hz} L {512 + (x - 512) * 2.1} {H + 100}", borde=5, color="#a98560")
                 for x in range(-80, 1150, 150))
    m += p_(f"M -100 {hz + 110} H 1130 M -100 {hz + 300} H 1130", borde=5, color="#a98560")
    return f_, m


# ================================================================ planos

def S001():
    """Gancho: el fogonazo blanco de los misiles en la cara de Artyom."""
    d, u = DUR["S001"], "s001"
    f_, m = superficie(u, 1080, 5)
    f_ += r_(-160, -200, W + 320, H + 400, "#1b2140", op=0.45)
    estelas = ""
    for i, (x, y, t) in enumerate(((150, 640, 0.05), (890, 560, 0.3), (820, 820, 0.9))):
        estelas += aparece(trazo(f"M {x + 120} -80 L {x} {y}", "#fff4cf", 16), t, 0.2)
        estelas += aparece(atm.brillo(f"{u}e{i}", x, y, 240, 220, "#ffffff", 1.0), t + 0.15, 0.2)
    a = Actor(ARTYOM, POSES["de_pie"].con(cabeza_baja=6), Vista(giro=-8), "determinacion",
              claves=[(0.45, {}), (0.85, {"expresion": "miedo", "pose": POSES["de_pie"].con(cabeza_baja=-3)}),
                      (1.6, {}), (2.1, {"expresion": "tristeza"})], borde="#ffffff")
    enc = encuadrar("primer", a.esqueleto(), 512, 0.93, 150)
    cuerpo = fusil_espalda(enc) + act(u + "a", a, enc, d)
    cuerpo = escala_en(512, 900, cuerpo, [0, 0.4, d], ["1.18", "1", "1.07"], d)
    return Plano("S001", d, Capas(f_ + estelas, m, ""), delante=cuerpo,
                 atmosfera=nevada(u, 1, 60) + destello(0.18, "#ffffff", 0.8, 0.6) + destello(1.5, "#fff2d0", 0.45, 0.5),
                 rotulos=[rotulo("ARTYOM", 318, 108, t=0.55)], vineta=0.6, t_foto=1.35)


def S002():
    """Una mano negra tendida hacia cámara; detrás, la luz blanca se traga a quien la ofrece."""
    d, u = DUR["S002"], "s002"
    f_ = cielo(u, [(0, "#10122c"), (0.6, "#2b2c63"), (1, "#141532")])
    f_ += atm.brillo(u + "b", 512, 520, 560, 560, "#8fdcff", 0.45)
    fig = oscuro_fig(u + "o", 512, 1420, 1.12, sereno=True, fase=0.2)
    mano = mueve(mano_oscura(u + "m", 560, 1010, 0.92, -12), [0, 0.55], ["40 260", "0 0"], d)
    mano = escala_en(560, 940, mano, [0.55, d], ["1", "1.1"], d, SUAVE)
    blanco = (aparece(atm.brillo(u + "w", 512, 360, 900, 900, "#ffffff", 1.0), 1.35, 1.2))
    return Plano("S002", d, Capas(f_ + atm.polvo(2, 34, "#bfefff", 250, 1200), "", ""),
                 delante=fig + blanco + mano, atmosfera=destello(2.35, "#ffffff", 0.95, 0.75),
                 vineta=0.6, t_foto=1.45)


def S003():
    """La guerra: hongo sobre Moscú y la gente bajando a la boca del metro."""
    d, u = DUR["S003"], "s003"
    f_ = cielo(u, [(0, "#2a1530"), (0.5, "#b5452f"), (0.8, "#f59a3c"), (1, "#ffd27a")], 1000)
    nube = ""
    for cx, cy, rad in ((-130, -420, 86), (130, -420, 86), (-70, -478, 108), (74, -480, 100), (0, -520, 112),
                        (0, -436, 120)):
        nube += circ(cx, cy, rad + 9, TINTA)
    for cx, cy, rad in ((-130, -420, 86), (130, -420, 86), (-70, -478, 108), (74, -480, 100), (0, -520, 112),
                        (0, -436, 120)):
        nube += circ(cx, cy, rad, "#ff9a3c")
    nube += circ(-20, -470, 76, "#ffc457") + circ(30, -500, 46, "#ffe08a")
    hongo = (atm.brillo(u + "h", 0, -420, 470, 420, "#ffe28a", 0.9)
             + p_("M -84 0 C -40 -110 -34 -240 -56 -390 L 56 -390 C 34 -240 40 -110 84 0 Z", "#e8763a", 9)
             + nube + elip(0, -270, 150, 30, "none", 9))
    f_ += en(512, 930, escala_en(0, 0, hongo, [0, d], ["0.55 0.45", "1.08 1.08"], d, "0.2 0.7 0.4 1"))
    m = ruinas(u, -90, 990, 250, 330, 11, "#3b2b40") + ruinas(u, 150, 990, 170, 210, 12, "#4a3245")
    m += ruinas(u, 700, 990, 170, 240, 13, "#4a3245") + ruinas(u, 860, 990, 250, 360, 14, "#3b2b40")
    m += r_(-160, 960, W + 320, H - 700, "#2a2033", 8)
    # boca de metro con escaleras que bajan
    boca = (poli([(300, 1070), (724, 1070), (790, 1330), (234, 1330)], "#0c0a14", 10)
            + "".join(trazo(f"M {300 - i * 14} {1094 + i * 46} H {724 + i * 14}", "#6e5a72", 12) for i in range(5))
            + r_(276, 930, 22, 150, "#59606e", 7) + r_(726, 930, 22, 150, "#59606e", 7)
            + r_(276, 902, 472, 56, "#2c3348", 8, 10) + circ(512, 930, 46, "#d8424c", 8)
            + txt(512, 953, "M", 66, "#ffffff"))
    gente = ""
    for i, (x0, x1, p, s) in enumerate(((60, 330, VECINA, 0.36), (170, 420, GUARDIA, 0.4), (960, 640, VIEJO, 0.38),
                                        (880, 560, ARTYOM.con(accesorios=()), 0.27))):
        fig = figura(p, POSES["correr"], 0, 0, s, f"{u}g{i}", 62 if x1 > x0 else -62, "miedo")
        gente += (f'<g>{transforma("translate", [0, d], [f"{x0} {1100 + i * 14}", f"{x1} {1130 + i * 14}"], d, "0.3 0.2 0.6 1")}'
                  + vaiven(fig, 0, 16, 0.4, i * 0.13) + "</g>")
    return Plano("S003", d, Capas(f_, m + boca, ""), delante=gente,
                 atmosfera=atm.polvo(3, 40, "#ffd089", 500, 1300) + destello(0.05, "#fff6d0", 0.95, 0.75),
                 rotulos=[rotulo("MOSCÚ, 2033", 322, 88, t=0.35)], vineta=0.5, t_foto=2.2)


def S004():
    """Corte del suelo: arriba la ciudad muerta, abajo la gente viviendo en el túnel."""
    d, u = DUR["S004"], "s004"
    f_ = cielo(u, [(0, "#4d5766"), (0.3, "#9aa3ad"), (0.45, "#c2c4bd"), (1, "#c2c4bd")])
    f_ += atm.brillo(u + "so", 720, 420, 300, 260, "#e9f2c0", 0.6)
    arriba = (ruinas(u, -60, 640, 260, 300, 21) + torre(u, 762, 636, 390) + ruinas(u, 300, 640, 200, 200, 22)
              + ruinas(u, 880, 640, 220, 270, 23) + r_(-160, 626, W + 320, 54, NIEVE, 8))
    tierra = r_(-160, 680, W + 320, H, "#3d2c2b", 8)
    rnd = random.Random(4)
    tierra += "".join(elip(rnd.uniform(0, W), rnd.uniform(700, 790), rnd.uniform(14, 34), 13, "#57413c", 5)
                      for _ in range(16))
    hueco = p_("M 20 1260 V 980 C 20 760 1004 760 1004 980 V 1260 Z", "#2a2030", 34, "#8b7f86")
    hueco += p_("M 20 1260 V 980 C 20 760 1004 760 1004 980 V 1260 Z", "#2a2030")
    hueco += atm.brillo(u + "c", 512, 1120, 540, 300, FUEGO, 0.6)
    via = r_(20, 1196, 984, 70, "#1d1820", 7) + "".join(r_(x, 1202, 44, 20, "#4a3426", 4) for x in range(40, 990, 84))
    via += trazo("M 20 1200 H 1004", "#9298a8", 9, borde=4)
    pueblo = (tienda(206, 1196, 250, 180, "#5d6b52") + tienda(840, 1196, 240, 170, "#7a4f56")
              + tendedero(u, 250, 520, 940)
              + figura(VECINA, POSES["de_pie"].con(brazo_b=((60, 40), (100, 50))), 390, 1194, 0.34, u + "v", 20, "neutral")
              + figura(VIEJO, POSES["sentado"], 650, 1194, 0.34, u + "j", -40, "neutral")
              + figura(GUARDIA, POSES["de_pie"], 748, 1194, 0.33, u + "g", -30, "neutral")
              + fogata(u, 540, 1190, 0.62) + farol(u, 120, 900, 0.7) + farol(u, 905, 905, 0.7, 0.4))
    escena = arriba + tierra + hueco + via + pueblo
    escena = escala_en(512, 620, escena, [0, d], ["1.0", "1.0"], d)
    cam = mueve(escena, [0, 0.9, d], ["0 170", "0 0", "0 -26"], d, SUAVE)
    return Plano("S004", d, Capas(f_, "", ""), delante=cam, atmosfera=nevada(u, 4, 26, 0.6),
                 vineta=0.45, camara=0, t_foto=2.0)


def S005():
    """Cada estación con su bandera y su barrera; después, la escalera a la superficie prohibida."""
    d, u = DUR["S005"], "s005"
    corte = 2.35
    f_, m = estacion(u, 1060, "")

    def bandera(x, color, emblema):
        tela = p_("M 0 0 Q 70 -24 130 4 T 240 0 V 130 Q 190 110 130 134 T 0 130 Z", color, 8) + emblema
        return (trazo(f"M {x} 1070 V 420", "#8d8f98", 14, borde=6)
                + en(x + 6, 440, g(tela, ciclo("skewY", ["-4", "4", "-4"], 1.8, x / 500))))

    paises = (bandera(120, "#b73a3a", circ(116, 66, 30, "#ffd23f", 6))
              + bandera(640, "#3f7d5a", poli([(116, 36), (142, 96), (90, 96)], "#f4f1e4", 6)))
    sacos = "".join(elip(x + (y % 2) * 46, 1150 - y * 50, 62, 30, "#9a875f", 7)
                    for y in range(2) for x in range(70, 930, 108))
    guardias = (figura(GUARDIA, POSES["brazos_cruzados"], 300, 1140, 0.72, u + "g1", 18, "desprecio")
                + figura(VECINA.con(superior="militar", color="#3f6450"), POSES["de_pie"], 742, 1140, 0.68,
                         u + "g2", -22, "determinacion"))
    a = f_ + m + paises + guardias + sacos
    a = escala_en(512, 900, a, [0, corte], ["1.0", "1.08"], d, SUAVE)
    # la superficie, vista desde el pie de la escalera
    sf, sm = superficie(u + "s", 760, 15)
    fuera = sf + sm + nevada(u, 7, 60)
    marco = ('<path fill-rule="evenodd" fill="#2a222c" stroke="' + TINTA + '" stroke-width="12" '
             'd="M -200 -200 H 1220 V 1750 H -200 Z M 170 1000 V 520 C 170 140 854 140 854 520 V 1000 Z"/>')
    marco += p_("M 170 1000 V 520 C 170 140 854 140 854 520 V 1000", "none", 30, "#7d7480")
    escalones = "".join(poli([(170 - i * 40, 1000 + i * 74), (854 + i * 40, 1000 + i * 74),
                              (880 + i * 40, 1074 + i * 74), (144 - i * 40, 1074 + i * 74)],
                             mezcla("#77707c", "#2b2430", i / 6), 8) for i in range(6))
    miran = (figura(VIEJO, POSES["de_pie"].con(cabeza_baja=-10), 240, 1420, 0.82, u + "m1", 150, "miedo")
             + figura(VECINA, POSES["de_pie"].con(cabeza_baja=-10), 800, 1430, 0.84, u + "m2", -150, "miedo"))
    b = fuera + marco + escalones + senal_radiacion(512, 420, 1.0) + miran
    b = escala_en(512, 640, b, [corte, d], ["1.12", "1"], d)
    b = f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(corte)}s"/>{b}</g>'
    return Plano("S005", d, Capas(a, "", ""), delante=b + destello(corte - 0.06, "#e8f2d0", 0.85, 0.4),
                 vineta=0.5, camara=0, t_foto=3.6)


def S006():
    """Artyom junto a la hoguera de su estación, la última de la línea."""
    d, u = DUR["S006"], "s006"
    f_, m = estacion(u, 960, "VDNJ", 730)
    m += tienda(150, 1050, 330, 270, "#5d6b52") + tienda(910, 1040, 300, 240, "#7a4f56")
    m += tendedero(u, 20, 350, 610) + farol(u, 190, 520, 0.9)
    vecinos = (figura(VIEJO, POSES["sentado"], 165, 1100, 0.52, u + "v", 40, "neutral")
               + figura(VECINA, POSES["de_pie"], 872, 1050, 0.55, u + "w", -30, "neutral"))
    base = POSES["sentado"].con(brazo_a=((14, 34), (8, 70)), brazo_b=((14, 34), (8, 70)), mano_a="abierta",
                                mano_b="abierta", torso=8)
    a = Actor(ARTYOM, base, Vista(giro=14), "neutral", mirada=(0.3, 0.6),
              claves=[(1.2, {}), (1.8, {"pose": base.con(cabeza_giro=26, cabeza_baja=-4), "mirada": (0.8, 0),
                                        "expresion": "miedo"})], borde=FUEGO)
    enc = Encuadre(478, 1165, 1.22)
    caja = r_(360, 918, 240, 140, "#6b4a2e", 9, 10) + p_("M 366 930 L 594 1046 M 594 930 L 366 1046", borde=9, color="#4a3220")
    cuerpo = suelo_sombra(478, 1168, 200) + caja + fusil(330, 990, 0.9, -76) + act(u + "a", a, enc, d)
    todo = vecinos + cuerpo + fogata(u, 700, 1190, 1.0)
    todo = escala_en(512, 900, todo, [0, d], ["1.0", "1.08"], d, SUAVE)
    return Plano("S006", d, Capas(f_, m, ""), delante=todo, atmosfera=atm.polvo(6, 30, "#ffd089", 500, 1200),
                 vineta=0.55, t_foto=2.6)


def S007():
    """Contrapicado: de la boca del túnel salen las siluetas con los ojos encendidos."""
    d, u = DUR["S007"], "s007"
    f_, m = tunel(u, 512, 780, "#8f7dff", 0.75)
    figs = ""
    for i, (x, y, s, t) in enumerate(((268, 1130, 0.66, 0.35), (772, 1150, 0.7, 0.55), (512, 1320, 1.04, 0.0))):
        fig = oscuro_fig(f"{u}o{i}", x, y, s, sereno=False, fase=i * 0.6)
        figs += aparece(escala_en(512, 780, fig, [t, d], ["0.8", "1.1" if i == 2 else "1.04"], d, "0.3 0.1 0.6 1"),
                        t, 0.4)
    return Plano("S007", d, Capas(f_, m, ""), delante=figs,
                 atmosfera=atm.niebla(u, 7, 1200, "#6e62b8", 0.5, 5) + destello(0.05, "#8f7dff", 0.35, 0.5),
                 rotulos=[rotulo("LOS OSCUROS", 318, 84, t=0.45, caja="#d8424c")], vineta=0.7, t_foto=2.0)


def S008():
    """La voz entra en la cabeza de un guardia: ondas, ecos de la mano negra."""
    d, u = DUR["S008"], "s008"
    f_, m = tunel(u, 760, 560, "#8f7dff", 0.6)
    sombra = aparece(oscuro_fig(u + "o", 830, 1080, 1.0, sereno=False), 0.0, 0.5, 0.92)
    ondas = anillos(512, 600, "#b7a8ff", 4, 640, 1.5, 16)
    ecos = ""
    for i, (x, y, giro, s) in enumerate(((180, 640, 48, 0.55), (860, 930, -56, 0.5), (190, 1100, 62, 0.42))):
        ecos += aparece(vaiven(mano_oscura(f"{u}m{i}", x, y, s, giro, False), 16, 10, 1.3, i * 0.4),
                        0.25 + i * 0.3, 0.3, 0.7)
    agarra = POSES["manos_cabeza"]
    a = Actor(GUARDIA, POSES["de_pie"], Vista(giro=10), "neutral",
              claves=[(0.2, {}), (0.75, {"pose": agarra, "expresion": "miedo"}),
                      (1.6, {"expresion": "dolor", "pose": agarra.con(cabeza_ladeo=8, torso=12)})], borde="#b7a8ff")
    enc = encuadrar("primer", a.esqueleto(), 470, 0.86, 130)
    cuerpo = act(u + "g", a, enc, d)
    cuerpo = g(cuerpo, ciclo("translate", ["-7 0", "7 0", "-7 0"], 0.16))
    cuerpo = escala_en(512, 800, cuerpo, [0, d], ["1.0", "1.1"], d, SUAVE)
    return Plano("S008", d, Capas(f_, m, ""), detras=sombra + ondas, delante=cuerpo + ecos,
                 vineta=0.7, t_foto=1.9)


def S009():
    """Picado: el guardia cae de rodillas, fuera de sí; el mundo gira y los demás se apartan."""
    d, u = DUR["S009"], "s009"
    suelo = cielo(u, [(0, "#1a1530"), (0.5, "#332a48"), (1, "#1c1830")])
    suelo += "".join(trazo(f"M {512 + (x - 512) * 0.35} 120 L {512 + (x - 512) * 1.9} 1600", "#453a5e", 6)
                     for x in range(-200, 1300, 170))
    suelo += "".join(trazo(f"M -100 {y} H 1124", "#453a5e", 6) for y in (330, 500, 720, 990, 1300))
    pts, esp = [], ""
    for k in range(2):
        pts = []
        for i in range(150):
            a, r = i * 0.17 + k * math.pi, 14 + i * 3.7
            pts.append((r * math.cos(a), r * math.sin(a) * 0.8))
        esp += trazo("M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts), "#a893ff" if k else "#6fd6e8", 16, 0.5)
    espiral = en(512, 930, g(esp, ciclo("rotate", ["0", "-360"], 4.0, curvas="0 0 1 1")))
    acecha = oscuro_fig(u + "o", 215, 760, 0.6, sereno=False)
    rodillas = POSES["de_rodillas"].con(brazo_a=((112, 8), (206, 4)), brazo_b=((112, 8), (206, 4)),
                                        mano_a="abierta", mano_b="abierta")
    a = Actor(GUARDIA, rodillas.con(brazo_a=((60, 30), (130, 30)), brazo_b=((60, 30), (130, 30))),
              Vista(giro=-10, picado=30), "miedo",
              claves=[(0.45, {"pose": rodillas, "expresion": LOCURA}),
                      (1.7, {"pose": rodillas.con(cabeza_ladeo=-20, torso=10), "mirada": (0.9, -0.4)})])
    enc = Encuadre(512, 1190, 1.02)
    huyen = (figura(VECINA, POSES["manos_arriba"], 140, 1190, 0.45, u + "v", 30, "miedo")
             + figura(VIEJO, POSES["de_pie"].con(torso=-10), 896, 1180, 0.45, u + "j", -30, "sorpresa"))
    cuerpo = suelo_sombra(512, 1192, 230, 0.5) + g(act(u + "g", a, enc, d),
                                                  ciclo("translate", ["-8 0", "8 0", "-8 0"], 0.18))
    cuerpo = escala_en(512, 900, cuerpo, [0, d], ["1.04", "1.14"], d, SUAVE)
    mundo = g(suelo + espiral + acecha + huyen, "")
    mundo = escala_en(512, 768, g(mundo, transforma("rotate", [0, d], ["-5 512 768", "8 512 768"], d, SUAVE)),
                      [0, d], ["1.18", "1.18"], d)
    return Plano("S009", d, Capas(mundo, "", ""), delante=cuerpo, vineta=0.75, camara=0, t_foto=1.85)


def mapa_metro(uid, x, y, w, h, d, t=0.6):
    """Plano del metro: líneas de colores, la estación de Artyom arriba y Polis en el centro."""
    c = r_(x, y, w, h, "#d9cba8", 9, 16)
    cx, cy = x + w / 2, y + h * 0.56
    c += (f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(w * 0.23)}" ry="{f(h * 0.22)}" fill="none" stroke="#8a5a3c" stroke-width="12"/>')
    for d_, col in ((f"M {x + 40} {y + 50} L {cx} {cy} L {x + w - 50} {y + h - 40}", "#c9473f"),
                    (f"M {x + w - 40} {y + 60} L {cx} {cy} L {x + 40} {y + h - 50}", "#3f7d5a"),
                    (f"M {x + 30} {cy + 30} L {cx} {cy} L {x + w - 30} {cy - 40}", "#3b64a8")):
        c += trazo(d_, col, 13)
    ox, oy = x + w - 46, y + 62
    ruta = f"M {ox} {oy} L {cx} {cy}"
    largo = math.hypot(ox - cx, oy - cy)
    c += (f'<path d="{ruta}" fill="none" stroke="#ffd23f" stroke-width="16" stroke-linecap="round" '
          f'stroke-dasharray="{f(largo)}" stroke-dashoffset="{f(largo)}"><animate attributeName="stroke-dashoffset" '
          f'begin="{f(t)}s" dur="1.2s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" '
          f'values="{f(largo)};0"/></path>')
    c += circ(ox, oy, 20, "#ffffff", 8) + circ(cx, cy, 30, "#ffd23f", 8) + circ(cx, cy, 11, TINTA)
    c += atm.brillo(uid + "po", cx, cy, 130, 120, "#fff1a0", 0.7)
    c += r_(cx - 92, cy + 42, 184, 62, "#1d2a4a", 7, 10) + txt(cx, cy + 89, "POLIS", 44, "#ffd23f")
    return c


def S010():
    """Hunter le entrega sus placas y le señala Polis en el plano del metro."""
    d, u = DUR["S010"], "s010"
    f_, m = estacion(u, 1150, "")
    mapa = mueve(mapa_metro(u, 440, 385, 480, 410, d, 1.7), [0, 0.45], ["90 0", "0 0"], d)
    hb = POSES["de_pie"].con(cabeza_baja=6, ladeo=2)
    da = Pose(brazo_b=((24, 40), (44, 86)), mano_b="sujeta", cabeza_baja=8, torso=8)
    hunter = Actor(HUNTER, hb, Vista(giro=34), "determinacion", mirada=(0.4, 0.2),
                   claves=[(0.4, {}), (1.1, {"pose": da}), (2.6, {}), (3.3, {"mirada": (0.9, -0.3)})],
                   borde=FUEGO)
    art = Actor(ARTYOM, POSES["de_pie"], Vista(giro=-42), "neutral", mirada=(-0.5, -0.4),
                claves=[(1.2, {}), (1.9, {"pose": POSES["de_pie"].con(brazo_a=((20, 38), (26, 84)),
                                                                   mano_a="abierta", cabeza_baja=2),
                                          "expresion": "sorpresa"}),
                        (2.8, {"expresion": "determinacion"})], borde=FUEGO, fase=0.8)
    e_h, e_a = Encuadre(290, 1500, 1.36), Encuadre(780, 1610, 1.2)
    cuerpos = fusil_espalda(e_a, 1) + act(u + "a", art, e_a, d) + act(u + "h", hunter, e_h, d)
    mh = e_h.punto(Actor(HUNTER, da, Vista(giro=34)).esqueleto().marca("mano_b"))
    placas = (trazo("M 0 0 q -20 40 -8 70 M 0 0 q 22 36 26 66", "#cfd4dc", 6)
              + r_(-34, 62, 44, 70, "#c7ccd6", 7, 14) + r_(4, 60, 44, 70, "#aab1bf", 7, 14)
              + p_("M -26 86 h 28 M -26 104 h 28", borde=5, color="#6d7482"))
    placas = aparece(en(mh[0] + 14, mh[1] + 4, g(placas, ciclo("rotate", ["-7", "7", "-7"], 1.8))), 1.0, 0.2)
    todo = escala_en(512, 900, cuerpos + placas, [0, d], ["1.0", "1.06"], d, SUAVE)
    return Plano("S010", d, Capas(f_, m, ""), detras=mapa + farol(u, 140, 520, 0.9), delante=todo,
                 rotulos=[rotulo("HUNTER", 318, 96, t=0.35)], vineta=0.55, t_foto=2.95)


def S011():
    """Sobre el hombro de Artyom: Hunter se pierde en la oscuridad del túnel."""
    d, u = DUR["S011"], "s011"
    f_, m = tunel(u, 570, 640, "#ff9f4a", 0.4)
    lejos = figura(HUNTER, POSES["caminar"], 0, 0, 0.82, u + "h", 180, "neutral", respira=False)
    hunter = (f'<g>{transforma("translate", [0, 0.3, d], ["580 1215", "578 1190", "570 800"], d, "0.3 0.1 0.6 1")}'
              f'<g>{transforma("scale", [0, 0.3, d], ["1", "0.95", "0.3"], d, "0.3 0.1 0.6 1")}'
              f'<g>{lejos}<animate attributeName="opacity" begin="1.3s" dur="1.5s" fill="freeze" values="1;0"/>'
              '</g></g></g>')
    humo_ = aparece(atm.niebla(u, 11, 830, "#181624", 0.85, 5), 0.9, 1.4)
    art = Actor(ARTYOM, POSES["de_pie"], Vista(giro=158), "tristeza",
                claves=[(1.0, {}), (1.8, {"pose": POSES["de_pie"].con(brazo_b=((60, 40), (96, 46)), mano_b="abierta",
                                                                   torso=4)})], borde=FUEGO, penumbra=0.25)
    enc = Encuadre(236, 1860, 1.72)
    cuerpo = fusil_espalda(enc, 1) + act(u + "a", art, enc, d)
    cuerpo = mueve(cuerpo, [0, 0.5, d], ["-50 0", "0 0", "14 0"], d)
    linterna = atm.brillo(u + "li", 570, 960, 250, 330, "#ffe9a8", 0.32, parpadeo=1.9)
    return Plano("S011", d, Capas(f_, m, ""), detras=linterna + hunter + humo_, delante=cuerpo,
                 atmosfera=atm.polvo(11, 30, "#d8c9a8", 400, 1100), vineta=0.75, t_foto=1.35)


def S012():
    """A la carrera por el túnel, con los perros detrás y bandidos apostados."""
    d, u = DUR["S012"], "s012"
    f_, m = tunel(u, 300, 560, "#ffb46a", 0.55)
    band = ""
    for i, (x, y, s, giro) in enumerate(((850, 800, 0.56, -62), (680, 700, 0.34, -55))):
        b = figura(BANDIDO, POSES["apuntar"], x, y, s, f"{u}b{i}", giro, "furia", respira=True)
        band += aparece(b, 0.7 + i * 0.5, 0.25)
        esq = rig.Esqueleto(BANDIDO, POSES["apuntar"], Vista(giro=giro))
        mx, my = esq.marca("mano_b")
        band += aparece(fusil(x + mx * s, y + my * s, s * 0.62, 182), 0.7 + i * 0.5, 0.25)
        band += en(x + mx * s - 130 * s, y + my * s - 8 * s,
                   destello_boca(f"{u}f{i}", s * 1.3, 1.5 + i * 0.9))
    sacos = "".join(elip(x, y, 66, 30, "#7d6d52", 7) for x, y in ((800, 818), (900, 816), (852, 778)))
    perros = ""
    for i, (x0, x1, y, s) in enumerate(((-160, 250, 950, 0.62), (-250, 330, 1225, 0.9))):
        perros += (f'<g>{transforma("translate", [0, d], [f"{x0} 0", f"{x1 - 40} 0"], d, "0.3 0.3 0.7 0.8")}'
                   + mutante(f"{u}p{i}", 120, y, s, i * 0.17) + "</g>")
    art = Actor(ARTYOM, POSES["correr"].con(cabeza_giro=-14), Vista(giro=44), "miedo",
                claves=[(1.7, {}), (2.3, {"expresion": "determinacion", "pose": POSES["correr"]})], borde=FUEGO)
    enc = Encuadre(585, 1215, 1.02)
    haz = (grad(u + "haz", [(0, "#fff4c0"), (1, "#3a3040")], 1, 0)
           + poli([(600, 730), (1140, 590), (1140, 1010)], f"url(#{u}haz)", 0, 0.28))
    corre = haz + fusil(540, 830, 0.85, -30) + act(u + "a", art, enc, d)
    corre = (f'<g>{transforma("translate", [0, 0.6, d], ["-90 0", "0 0", "90 0"], d, "0.3 0.3 0.6 1")}'
             + vaiven(suelo_sombra(575, 1220, 160) + corre, 0, 24, 0.4) + "</g>")
    rayas = "".join(
        f'<path d="M 1200 {y} h 200" stroke="#cfc3d8" stroke-width="7" stroke-linecap="round" opacity="0.45">'
        + ciclo("translate", ["0 0", "-1500 0"], 0.5 + 0.07 * i, i * 0.11, curvas="0 0 1 1") + "</path>"
        for i, y in enumerate((300, 470, 640, 1280, 1360)))
    return Plano("S012", d, Capas(f_, m, ""), detras=band + sacos, delante=perros + corre, atmosfera=rayas,
                 vineta=0.6, t_foto=2.1)


def destello_boca(uid, s, t):
    """Fogonazo breve en la boca de un arma (sin proyectil a la vista)."""
    c = atm.brillo(uid + "fb", 0, 0, 130, 100, "#ffd66b", 1.0) + poli(
        [(20, 0), (-20, -12), (-70, -46), (-50, -8), (-100, 0), (-50, 10), (-70, 46), (-20, 12)], "#fff1a8", 6)
    return (f'<g opacity="0" transform="scale({f(s)})"><animate attributeName="opacity" begin="{f(t)}s" dur="0.5s" '
            f'keyTimes="0;0.1;0.35;0.5;0.8;1" values="0;1;0;1;0;0"/>{c}</g>')


def S013():
    """En Polis, el jefe despliega el plan: la torre sobre la mesa."""
    d, u = DUR["S013"], "s013"
    f_, m = polis_sala(u, 1040)
    cartel = (r_(362, 330, 300, 100, "#1d2a4a", 9, 14) + txt(512, 405, "POLIS", 68, "#ffd23f"))
    senala = Pose(brazo_a=((8, 12), (-10, 40)), brazo_b=((30, 40), (20, 80)), mano_b="senala", torso=12,
                  cabeza_baja=8)
    jefe = Actor(LIDER, POSES["de_pie"], Vista(giro=28), "determinacion", mirada=(0.6, 0.1),
                 claves=[(0.3, {}), (1.0, {"pose": senala, "mirada": (0.5, 0.6)}), (2.4, {}),
                         (2.9, {"pose": senala.con(cabeza_baja=-2), "mirada": (0.9, 0)})])
    art = Actor(ARTYOM, POSES["de_pie"].con(cabeza_baja=14), Vista(giro=-30), "neutral", mirada=(-0.4, 0.6),
                claves=[(1.4, {}), (2.2, {"expresion": "determinacion",
                                          "pose": POSES["de_pie"].con(cabeza_baja=2), "mirada": (-0.8, 0)})], fase=0.9)
    e_j, e_a = Encuadre(258, 1430, 1.2), Encuadre(772, 1440, 1.14)
    cuerpos = act(u + "j", jefe, e_j, d) + fusil_espalda(e_a, 1) + act(u + "a", art, e_a, d)
    mesa = (poli([(70, 990), (954, 990), (1040, 1150), (-16, 1150)], "#6b4a2e", 10)
            + r_(-16, 1150, 1056, 70, "#4a3220", 10) + r_(40, 1220, 60, 400, "#3d2a1c", 9)
            + r_(924, 1220, 60, 400, "#3d2a1c", 9)
            + poli([(250, 1006), (770, 1006), (830, 1136), (190, 1136)], "#e3d5b0", 7))
    plano_ = (trazo("M 260 1100 Q 380 1040 500 1090 T 760 1050", "#3b64a8", 9)
              + trazo("M 340 1010 L 300 1130 M 620 1010 L 700 1130", "#a9966c", 7)
              + circ(718, 1090, 34, "none", 0) + trazo("M 694 1068 L 744 1116 M 744 1068 L 694 1116", "#c9473f", 14))
    maqueta = torre(u, 508, 1090, 330)
    maqueta = mueve(maqueta, [0.7, 1.2], ["0 40", "0 0"], d)
    arco = (f'<path d="M 508 760 Q 690 700 718 1070" fill="none" stroke="#c9473f" stroke-width="11" '
            f'stroke-linecap="round" stroke-dasharray="26 22" opacity="0">'
            f'<set attributeName="opacity" to="1" begin="2.3s"/>' + ciclo_attr("stroke-dashoffset", [96, 0], 0.8, curvas="0 0 1 1") + "</path>")
    todo = cuerpos + mesa + plano_ + aparece(maqueta, 0.7, 0.3) + arco
    todo = escala_en(512, 960, todo, [0, d], ["1.0", "1.07"], d, SUAVE)
    return Plano("S013", d, Capas(f_, m + cartel, ""), delante=todo, atmosfera=atm.polvo(13, 26, "#fff0c0"),
                 vineta=0.45, t_foto=2.9)


def S014():
    """La torre de Ostánkino en la nieve, Artyom diminuto y el nido marcado a lo lejos."""
    d, u = DUR["S014"], "s014"
    f_, m = superficie(u, 1010, 30)
    f_ += torre(u, 310, 1040, 860)
    nid = nido(u, 750, 1080, 0.72)
    mira = (circ(0, 0, 118, "none", 0) + f'<circle r="118" fill="none" stroke="#ff3b44" stroke-width="12" stroke-dasharray="58 30"/>'
            + trazo("M -160 0 H -88 M 88 0 H 160 M 0 -160 V -88 M 0 88 V 160", "#ff3b44", 12))
    mira = en(750, 1005, aparece(escala_en(0, 0, g(mira, ciclo("rotate", ["0", "90"], 1.6, curvas="0 0 1 1")),
                                          [0.7, 1.15], ["2.2", "1"], d), 0.7, 0.15))
    onda = aparece(anillos(310, 1040 - 1042 * 0.86, "#ff5a55", 3, 250, 1.4, 9), 0.2, 0.3)
    paso = figura(ARTYOM_MASCARA, POSES["caminar"], 0, 0, 0.3, u + "a", 130, "determinacion")
    paso = (f'<g>{transforma("translate", [0, d], ["150 1210", "250 1170"], d, "0.3 0.3 0.7 0.7")}'
            + vaiven(paso, 0, 10, 0.62) + "</g>")
    todo = nid + mira + paso
    escena = escala_en(400, 800, m + onda + todo, [0, d], ["1.0", "1.07"], d, SUAVE)
    return Plano("S014", d, Capas(f_, "", ""), delante=escena, atmosfera=nevada(u, 14, 110),
                 rotulos=[rotulo("TORRE\nOSTÁNKINO", 350, 66, t=0.35, x=662)], vineta=0.5, t_foto=2.2)


def S015():
    """Primerísimo con la máscara puesta: la visión deforma todo y la voz susurra."""
    d, u = DUR["S015"], "s015"
    f_ = cielo(u, [(0, "#12102c"), (0.5, "#3c2d6e"), (1, "#141233")])
    esp = ""
    for i in range(7):
        esp += (f'<ellipse cx="512" cy="660" rx="{150 + i * 105}" ry="{170 + i * 118}" fill="none" '
                f'stroke="{"#7a63c9" if i % 2 else "#3f8fa8"}" stroke-width="26" opacity="0.45">'
                + ciclo_attr("rx", [150 + i * 105, 200 + i * 105, 150 + i * 105], 1.7, i * 0.24) + "</ellipse>")
    ecos = ""
    for i, (x, y, giro, s) in enumerate(((150, 700, 36, 0.85), (900, 640, -40, 0.8), (880, 1180, -70, 0.6))):
        ecos += aparece(escala_en(x, y, vaiven(mano_oscura(f"{u}m{i}", x, y, s, giro), 18, 14, 1.8, i * 0.5),
                                  [0.2 + i * 0.45, 0.8 + i * 0.45], ["0.6", "1"], d), 0.2 + i * 0.45, 0.4, 0.85)
    a = Actor(ARTYOM_MASCARA, POSES["de_pie"], Vista(giro=4), "neutral", mirada=(0, 0),
              claves=[(0.5, {"expresion": "miedo"}), (1.3, {"mirada": (-0.9, 0)}), (2.3, {"mirada": (0.9, -0.2)}),
                      (3.2, {"expresion": "dolor", "mirada": (0, 0), "pose": POSES["de_pie"].con(cabeza_ladeo=9)})],
              borde="#9fe8ff")
    enc = encuadrar("primerisimo", a.esqueleto(), 512, 0.76, 250)
    cuerpo = act(u + "a", a, enc, d)
    fantasma = (f'<g opacity="0.22"><g>{ciclo("translate", ["-34 0", "34 0", "-34 0"], 1.3)}'
                + act(u + "a2", a, enc, d) + "</g></g>")
    cuerpo = escala_en(512, 800, fantasma + cuerpo, [0, 0.4, d], ["1.1", "1", "1.08"], d)
    susurros = (bocadillo(u + "b1", 250, 340, 300, 190, 0.6, dur=d)
                + bocadillo(u + "b2", 790, 390, 250, 165, 1.5, "#d9ccff", dur=d, fase=0.6)
                + bocadillo(u + "b3", 200, 1110, 230, 150, 2.4, dur=d, fase=1.1))
    return Plano("S015", d, Capas(f_ + esp, "", ""), delante=ecos + cuerpo + susurros,
                 vineta=0.65, t_foto=3.0)


def misil(x0, y0, x1, y1, t0, t1, dur, s=1.0):
    """Un misil que cae de (x0, y0) a (x1, y1) dejando estela."""
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    largo = math.hypot(x1 - x0, y1 - y0)
    estela = (f'<path d="M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}" fill="none" stroke="#f4f1ea" stroke-width="{f(26 * s)}" '
              f'stroke-linecap="round" opacity="0.7" stroke-dasharray="{f(largo)}" stroke-dashoffset="{f(largo)}">'
              f'<animate attributeName="stroke-dashoffset" begin="{f(t0)}s" dur="{f(t1 - t0)}s" fill="freeze" '
              f'calcMode="spline" keyTimes="0;1" keySplines="0.4 0.1 0.8 0.7" values="{f(largo)};0"/></path>')
    cuerpo = (atm.brillo(f"mi{int(x0)}{int(y1)}", -60, 0, 90, 56, FUEGO, 1.0)
              + poli([(-48, -13), (-70, -32), (-24, -13)], "#c9473f", 5)
              + poli([(-48, 13), (-70, 32), (-24, 13)], "#c9473f", 5) + r_(-52, -14, 90, 28, "#e4e6ea", 6, 8)
              + p_("M 38 -14 Q 76 0 38 14 Z", "#c9473f", 6))
    cabeza_ = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(t0)}s" end="{f(t1)}s"/>'
               f'<g>{transforma("translate", [0, t0, t1], [f"{x0} {y0}", f"{x0} {y0}", f"{x1} {y1}"], dur, "0.4 0.1 0.8 0.7")}'
               f'<g transform="rotate({f(ang)}) scale({f(s)})">{cuerpo}</g></g></g>')
    return estela + cabeza_


def S016():
    """Desde lo alto de la torre: los misiles bajan sobre el nido en destellos blancos."""
    d, u = DUR["S016"], "s016"
    f_ = cielo(u, [(0, "#1d2647"), (0.55, "#5a6488"), (1, "#a7a9b8")], 640)
    f_ += ruinas(u, -100, 700, 260, 190, 41, "#565e76") + ruinas(u, 420, 690, 190, 130, 42, "#6a7288")
    f_ += ruinas(u, 850, 700, 260, 210, 43, "#565e76")
    m = r_(-160, 670, W + 320, H, "#c7d2df", 8)
    rnd = random.Random(16)
    m += "".join(r_(rnd.uniform(-40, 1000), rnd.uniform(700, 1100), rnd.uniform(40, 120), rnd.uniform(20, 46),
                    "#8994a6", 5, 4) for _ in range(26))
    nid = nido(u, 620, 940, 0.86)
    misiles = (misil(-40, 120, 590, 850, 0.0, 1.25, d, 1.0) + misil(380, -80, 690, 880, 0.35, 1.65, d, 0.85)
               + misil(1080, 60, 540, 900, 0.7, 2.0, d, 0.75))
    flashes = ""
    for i, (x, y, t, r) in enumerate(((590, 850, 1.25, 260), (700, 880, 1.65, 300), (520, 890, 2.0, 420))):
        luz = atm.brillo(f"{u}x{i}", 0, 0, r, r * 0.8, "#ffffff", 1.0) + circ(0, 0, r * 0.28, "#ffffff")
        flashes += en(x, y, aparece(escala_en(0, 0, luz, [t, t + 0.5, d], ["0.15", "1", "1.25"], d), t, 0.08))
    baranda = (r_(-160, 1215, W + 320, 420, "#3b414f", 10) + trazo("M -100 1130 H 1130", "#8b929c", 34, borde=8)
               + "".join(trazo(f"M {x} 1140 V 1225", "#6b7280", 24, borde=8) for x in range(20, 1100, 190)))
    art = Actor(ARTYOM_MASCARA, POSES["de_pie"].con(brazo_b=((24, 50), (30, 96)), mano_b="sujeta"), Vista(giro=150),
                "determinacion", claves=[(0.4, {}), (2.1, {}), (2.7, {"pose": POSES["de_pie"].con(cabeza_baja=12,
                                                                                               torso=6)})],
                borde="#fff2d0")
    enc = Encuadre(232, 1720, 1.34)
    cuerpo = fusil_espalda(enc, 1) + act(u + "a", art, enc, d)
    escena = m + nid + misiles + flashes
    escena = escala_en(620, 880, escena, [0, 1.25, d], ["1.0", "1.04", "1.14"], d, SUAVE)
    tiembla = g(escena, transforma("translate", [1.95, 2.0, 2.07, 2.14, 2.21, 2.3],
                                   ["0 0", "-18 6", "15 -8", "-10 5", "6 -2", "0 0"], d))
    return Plano("S016", d, Capas(f_, tiembla, ""), delante=baranda + cuerpo,
                 atmosfera=nevada(u, 16, 60) + destello(2.0, "#ffffff", 0.85, 0.8), vineta=0.45, camara=0,
                 t_foto=1.45)


def S017():
    """Los ojos de Artyom, muy cerca: en ellos aparece el Oscuro, sereno."""
    d, u = DUR["S017"], "s017"
    f_ = cielo(u, [(0, "#eef7ff"), (0.5, "#bfd8f5"), (1, "#7f93cf")])
    f_ += atm.brillo(u + "b", 512, 640, 620, 700, "#ffffff", 0.9)
    a = Actor(ARTYOM_VISION, POSES["de_pie"], Vista(giro=0), "dolor", mirada=(0, 0), parpadeos=(1.1,),
              claves=[(0.45, {"expresion": "determinacion"}), (1.0, {}), (1.7, {"expresion": ASOMBRO}),
                      (2.6, {}), (3.3, {"expresion": "tristeza"})], borde="#ffffff")
    enc = encuadrar("primerisimo", a.esqueleto(), 512, 0.9, 150)
    cuerpo = act(u + "a", a, enc, d)
    # el reflejo: una figura diminuta de ojos grandes dentro de cada pupila
    head = a.esqueleto().marca("cabeza")
    cx, cy = enc.punto(head)
    k = enc.s * a.esqueleto().proy(a.esqueleto().cabeza3)[2]
    reflejo = ""
    for i, lado in enumerate((-1, 1)):
        ex = cx + lado * 85 * math.sin(0.43) * k
        ey = cy - 3 * k
        mini = oscuro_fig(f"{u}r{i}", 0, 92, 0.115, sereno=True, ojos=True, borde="#9fe8ff")
        reflejo += aparece(en(ex, ey, mini, k / 3.6), 2.0, 0.6)
    todo = escala_en(cx, cy, cuerpo + reflejo, [0, 0.5, 1.7, d], ["1.0", "1.03", "1.05", "1.2"], d, SUAVE)
    silueta = aparece(oscuro_fig(u + "o", 880, 1330, 0.9, sereno=True, ojos=True, borde="#9fe8ff"), 1.8, 1.0, 0.4)
    return Plano("S017", d, Capas(f_ + silueta, "", ""), delante=todo,
                 atmosfera=destello(0.05, "#ffffff", 0.95, 0.7) + atm.polvo(17, 40, "#ffffff", 250, 1200),
                 vineta=0.35, t_foto=3.0)


def fondo_paz(uid):
    f_ = cielo(uid, [(0, "#1b2457"), (0.45, "#6e6aa8"), (0.75, "#f2b37a"), (1, "#c98a72")])
    f_ += atm.brillo(uid + "so", 512, 800, 640, 520, "#ffe9b0", 0.85)
    rnd = random.Random(8)
    f_ += "".join(circ(rnd.uniform(40, 980), rnd.uniform(60, 600), rnd.uniform(2, 4.5), "#ffffff", 0, 0.9,
                       ciclo_attr("opacity", [1, 0.2, 1], rnd.uniform(1.6, 3), rnd.uniform(0, 2))) for _ in range(40))
    return f_


def S018():
    """La visión, por fin clara: el Oscuro tiende la mano y Artyom acerca la suya."""
    d, u = DUR["S018"], "s018"
    f_ = fondo_paz(u)
    fig = oscuro_fig(u + "o", 270, 1450, 1.08, sereno=True, tiende=1, borde="#d9ccff")
    fig = mueve(fig, [0, 0.6], ["-60 0", "0 0"], d)
    tiende = Pose(brazo_a=((40, 40), (70, 60)), mano_a="abierta", cabeza_baja=-8, torso=4)
    a = Actor(ARTYOM_VISION, POSES["de_pie"].con(cabeza_baja=-8), Vista(giro=-48), ASOMBRO, mirada=(-0.6, -0.4),
              claves=[(1.2, {}), (2.4, {"pose": tiende, "expresion": "tristeza"})], borde="#ffe9b0")
    enc = Encuadre(775, 1520, 1.3)
    cuerpo = act(u + "a", a, enc, d)
    # donde casi se tocan los dedos
    mano = enc.punto(Actor(ARTYOM_VISION, tiende, Vista(giro=-48)).esqueleto().marca("mano_a"))
    ox, oy = 270 + 252 * 1.08 + 80, 1450 - 566 * 1.08
    luz = en((mano[0] + ox) / 2, (mano[1] + oy) / 2,
             aparece(vaiven(atm.brillo(u + "t", 0, 0, 170, 150, "#ffffff", 0.95), 0, 8, 1.4), 2.3, 0.6))
    paz = (circ(0, 0, 52, "none", 0) + f'<circle r="52" fill="none" stroke="#3b3f86" stroke-width="12"/>'
           + trazo("M 0 -50 V 50 M 0 0 L -36 36 M 0 0 L 36 36", "#3b3f86", 12))
    susurro = bocadillo(u + "b", 330, 420, 300, 230, 1.9, "#eafaff", paz, d)
    escena = fig + cuerpo + luz
    escena = escala_en(512, 800, escena, [0, d], ["1.0", "1.06"], d, SUAVE)
    return Plano("S018", d, Capas(f_ + atm.polvo(18, 46, "#fff6d8", 300, 1300), "", ""),
                 delante=escena + susurro, rotulos=[rotulo("PEDÍAN PAZ", 300, 78, t=2.9, x=640)],
                 vineta=0.45, t_foto=3.7)


def S019():
    """La voz serena llega a una mente humana y se vuelve ruido que la rompe."""
    d, u = DUR["S019"], "s019"
    f_ = cielo(u, [(0, "#161a40"), (0.55, "#33305f"), (1, "#3d1f38")])
    f_ += atm.brillo(u + "i", 160, 700, 420, 560, "#8fe9ff", 0.45) + atm.brillo(u + "d", 850, 700, 420, 560, "#ff4a5e", 0.45)
    fig = oscuro_fig(u + "o", 200, 1270, 0.82, sereno=True, tiende=1, borde="#9fe8ff")

    def onda(y, color, t, i):
        suave_ = "M 0 0 q 22 -34 44 0 t 44 0 t 44 0"
        rota = "M 132 0 l 22 -40 l 22 70 l 20 -84 l 22 92 l 20 -68 l 18 30"
        c = trazo(suave_, "#aef2ff", 13) + aparece(trazo(rota, color, 13), 0.45, 0.2)
        return (f'<g opacity="0">{ciclo_attr("opacity", [0, 1, 1, 0], 1.5, t)}'
                f'<g>{ciclo("translate", [f"330 {y}", f"440 {y}"], 1.5, t, curvas="0.3 0 0.7 1")}{c}</g></g>')

    ondas = "".join(onda(y, "#ff5a6e", t, i) for i, (y, t) in enumerate(((600, 0.0), (710, 0.5), (820, 1.0))))
    agarra = POSES["manos_cabeza"]
    a = Actor(GUARDIA, POSES["de_pie"], Vista(giro=-34), "neutral",
              claves=[(0.5, {}), (1.2, {"pose": agarra, "expresion": "miedo"}),
                      (2.3, {"expresion": "dolor", "pose": agarra.con(torso=14, cabeza_ladeo=-10)}),
                      (3.4, {"expresion": LOCURA, "pose": agarra.con(torso=4, cabeza_ladeo=12)})], borde="#ff7a8a")
    enc = Encuadre(762, 1330, 1.12)
    cuerpo = g(act(u + "g", a, enc, d), ciclo("translate", ["-6 0", "6 0", "-6 0"], 0.17))
    cx, cy = 762, 620
    grietas = ""
    for i, ang in enumerate((-150, -100, -55, -10)):
        r = math.radians(ang)
        p0 = (cx + 150 * math.cos(r), cy + 150 * math.sin(r))
        pts = [p0]
        for j in range(1, 4):
            rr = 150 + 45 * j
            a2 = r + (0.12 if j % 2 else -0.12)
            pts.append((cx + rr * math.cos(a2), cy + rr * math.sin(a2)))
        grietas += aparece(trazo("M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts), "#fff0d0", 12, borde=6),
                           2.1 + i * 0.18, 0.12)
    voz = bocadillo(u + "b", 330, 360, 270, 180, 0.25, "#d9f8ff", dur=d)
    escena = fig + cuerpo + ondas + grietas
    escena = escala_en(512, 800, escena, [0, d], ["1.0", "1.06"], d, SUAVE)
    suelo = r_(-160, 1262, W + 320, 400, "#231c3a", 9)
    return Plano("S019", d, Capas(f_, suelo, ""), delante=escena + voz, vineta=0.6, t_foto=3.0)


def S020():
    """Solo en la nieve ante el nido arrasado, la máscara en la mano. La pregunta."""
    d, u = DUR["S020"], "s020"
    f_, m = superficie(u, 900, 50)
    f_ += r_(-160, -200, W + 320, H + 400, "#2a2350", op=0.45)
    f_ += torre(u, 892, 930, 520)
    humo_ = (atm.humo(u + "h1", 360, 850, "#3c3a4c", 7, 420, 3.6, 1.5)
             + atm.humo(u + "h2", 520, 860, "#55536a", 6, 340, 4.1, 1.3))
    ruina = (elip(440, 900, 260, 56, "#59566a", 8)
             + p_("M 240 890 Q 260 760 330 750 M 400 880 L 420 770 L 470 800 M 540 885 Q 620 800 640 890", "none", 14,
                  TINTA) + p_("M 200 896 Q 300 830 380 880 Q 470 820 560 876 Q 620 840 690 896 Z", "#2c2a3a", 8))
    fantasma = oscuro_fig(u + "o", 432, 900, 0.66, sereno=True, tiende=1, borde="#bfefff")
    fantasma = (f'<g opacity="0"><animate attributeName="opacity" begin="0.3s" dur="{f(d - 0.3)}s" fill="freeze" '
                f'keyTimes="0;0.25;0.6;1" values="0;0.85;0.8;0.2"/>'
                + mueve(fantasma, [0.3, d], ["0 0", "0 -60"], d, SUAVE) + "</g>")
    hundido = POSES["de_pie"].con(cabeza_baja=18, torso=10, brazo_b=((20, 8), (18, 16)), mano_b="sujeta")
    a = Actor(ARTYOM_VISION, POSES["de_pie"], Vista(giro=14), "tristeza", mirada=(0, -0.2),
              claves=[(0.6, {}), (1.6, {"pose": hundido, "expresion": CULPA, "mirada": (0, 0.7)}),
                      (2.4, {}), (3.1, {"pose": hundido.con(cabeza_baja=-2, torso=2), "mirada": (0, 0),
                                        "expresion": CULPA})], borde="#dfe8ff")
    enc = Encuadre(600, 1400, 1.06)
    cuerpo = act(u + "a", a, enc, d)
    mx, my = enc.punto(Actor(ARTYOM_VISION, hundido, Vista(giro=14)).esqueleto().marca("mano_b"))
    colgada = en(0, 0, trazo("M 0 0 v 34", "#2b2a22", 9) + p_("M -52 34 Q 0 12 52 34 Q 56 104 0 122 Q -56 104 -52 34 Z",
                                                           "#3d4236", 8)
                 + circ(-22, 58, 18, "#a9d3e6", 8) + circ(22, 58, 18, "#a9d3e6", 8) + circ(0, 96, 21, "#6f776a", 8), 0.95)
    colgada = en(mx, my, aparece(g(colgada, ciclo("rotate", ["-8", "8", "-8"], 2.2)), 1.3, 0.3))
    huellas = "".join(elip(600 + (i % 2) * 40 - 20 + i * 3, 1420 + i * 52, 26, 11, "#a7b6c9") for i in range(3))
    todo = huellas + suelo_sombra(600, 1402, 150, 0.22) + cuerpo + colgada
    todo = escala_en(512, 900, todo, [0, 0.6, d], ["1.08", "1.04", "1.0"], d)
    return Plano("S020", d, Capas(f_, m + humo_ + ruina + fantasma, ""), delante=todo,
                 atmosfera=nevada(u, 20, 90) + destello(0.0, "#ffffff", 0.7, 0.7),
                 rotulos=[rotulo("¿TÚ QUÉ\nHARÍAS?", 362, 92, t=2.4, caja="#d8424c")], vineta=0.55, t_foto=3.6)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

HOJAS = ("artyom", "hunter", "oscuro", "mutante", "lider_polis")


def hoja_personaje(nombre):
    suelo = 1290
    fondo = "#eef0f4"
    sombras = ((512, 180),)
    if nombre == "artyom":
        cuerpo = (fusil(420, 700, 1.0, -68) + figura(ARTYOM, POSES["de_pie"], 330, suelo, 1.18, "hpa", 12, "determinacion")
                  + figura(ARTYOM_MASCARA, POSES["de_pie"], 760, suelo, 1.02, "hpb", -14, "determinacion"))
        sombras = ((330, 170), (760, 150))
    elif nombre == "hunter":
        cuerpo = figura(HUNTER, POSES["de_pie"], 512, suelo, 1.45, "hhu", 14, "determinacion")
    elif nombre == "lider_polis":
        cuerpo = figura(LIDER, POSES["brazos_cruzados"], 512, suelo, 1.4, "hli", 12, "determinacion")
    elif nombre == "oscuro":
        cuerpo = oscuro_fig("hos", 512, suelo, 1.12, sereno=True, tiende=1)
        sombras = ((512, 150),)
    else:
        cuerpo = mutante("hmu", 470, 1010, 1.8)
        suelo = 1010
        sombras = ((500, 300),)
    suelos = "".join(f'<ellipse cx="{x}" cy="{suelo + 8}" rx="{rx}" ry="30" fill="#000000" opacity="0.16"/>'
                     for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{fondo}"/>{suelos}{cuerpo}</svg>')


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for k in planos:
            plano = PLANOS[k]()
            svg = SALIDA / f"{k}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{k}.png", plano.foto())
            print(k, f"{svg.stat().st_size // 1024} KB", flush=True)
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
