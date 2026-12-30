"""
«Dishonored: la historia de Corvo»: 19 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/corvo.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/corvo.py S007 emily      # algo suelto

Salida: data/ilustraciones/dishonored_la_historia_de_corvo/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
Paleta sepia azulada, el verde enfermizo de la plaga y el azul del aceite de ballena.
"""
import json
import math
import random
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, suave, lerp, capsula,  # noqa: E402
                     transforma, ciclo, ciclo_attr, escribir, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "dishonored_la_historia_de_corvo"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-07" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
X0, X1 = esc.X0, esc.X1
ANCHO = X1 - X0

VERDE = "#a8d05a"
ACEITE = "#5ad8ff"
ORO = "#d9a93a"
METAL = "#a9a49a"
AZUL = "#2647a8"
SEPIA = "#c9a878"


# ================================================================ reparto

CORVO = Personaje("corvo", piel="#d8a07c", pelo=("corvo", "#2a1d1a"), ojos="#4a3626", superior="abrigo",
                  color="#43343a", interior="#8a8478", pantalon="#2b2a35", zapatos="#1d1719",
                  mandibula="cuadrada", corpulencia=1.08, accesorios=("barba_corta", "abrigo_largo", "marca"))
CORVO_MASCARA = CORVO.con(accesorios=("barba_corta", "abrigo_largo", "marca", "mascara"))
CORVO_PRESO = CORVO.con(superior="camisa", color="#8c8674", interior="#6f695a", pantalon="#5a5446",
                        accesorios=("barba_corta", "ojeras"))
EMPERATRIZ = Personaje("emperatriz", piel="#f3cdb4", pelo=("raya", "#7a4626"), ojos="#3f6a8a",
                       superior="abrigo", color=AZUL, interior="#f4efe4", pantalon=AZUL, zapatos="#1a1c3a",
                       mandibula="fina", corpulencia=0.86, accesorios=("vestido", "mono", "corona", "pestanas"))
EMPERATRIZ_SIN = EMPERATRIZ.con(accesorios=("vestido", "mono", "pestanas"))
EMILY = Personaje("emily", piel="#f6d3bc", pelo=("melena", "#5e3620"), ojos="#4a2e1e", superior="abrigo",
                  color="#f6f3ea", interior="#dfe6f4", pantalon="#f6f3ea", zapatos="#3a2a2a",
                  mandibula="redonda", corpulencia=0.76, accesorios=("vestido_corto", "pestanas", "flequillo"))
EMILY_REINA = EMILY.con(accesorios=("vestido_corto", "pestanas", "flequillo", "corona"))
BURROWS = Personaje("burrows", piel="#d9b7a0", pelo=("calvo", "#b9a496"), ojos="#4a5a5a", superior="traje",
                    color="#1c1a22", interior="#2a2730", corbata="#1c1a22", pantalon="#16151c",
                    zapatos="#0e0d12", mandibula="fina", corpulencia=0.96, accesorios=("cuello_alto", "arrugas"))
FORASTERO = Personaje("forastero", piel="#e8d8d4", pelo=("raya", "#2b1f24"), ojos="#000000",
                      superior="abrigo", color="#5a4636", interior="#c9c4bc", pantalon="#2a2b36",
                      zapatos="#17141a", mandibula="fina", corpulencia=0.9, accesorios=("ojos_negros",))
ALMIRANTE = Personaje("almirante", piel="#dca98a", pelo=("corto", "#ece9e2"), ojos="#3a4a6a",
                      superior="militar", color="#24406e", interior="#e8e2d2", pantalon="#1d2a48",
                      zapatos="#141018", mandibula="cuadrada", corpulencia=1.18, barba="completa",
                      accesorios=("charreteras", "arrugas"))
NOBLE = Personaje("noble", piel="#eec4a8", pelo=("engominado", "#c9a25a"), ojos="#5a6a3a", superior="camisa",
                  color="#e8e2d6", interior="#f4f0e6", pantalon="#3a2a3a", zapatos="#20161c",
                  mandibula="fina", corpulencia=0.92, accesorios=("chaleco",))
BARQUERO = Personaje("barquero", piel="#c8926e", pelo=("corto", "#8a8078"), ojos="#3a4a4a", superior="abrigo",
                     color="#5c6450", interior="#b8a888", pantalon="#3a3830", zapatos="#241c16",
                     mandibula="cuadrada", corpulencia=1.02, barba="sombra", accesorios=("gorra_b", "arrugas"))
ASESINO = Personaje("asesino", piel="#3a2a34", pelo=("calvo", "#2a1e28"), superior="abrigo", color="#2a2430",
                    interior="#1a161e", pantalon="#201c26", zapatos="#100e14", corpulencia=1.04,
                    accesorios=("mascara_asesino", "capucha", "abrigo_largo"))


# ---------------------------------------------------------------- rasgos que la librería no trae

_acc_base = cara._accesorios
_pelo_base = cara.pelo_delante
_detras_base = cara.pelo_detras
_ojo_base = cara._ojo
_torso_base = rig._torso
_brazo_base = rig._brazo

cara._PELOS["corvo"] = (14, -60, 18)


def _camino(d, color, borde, op=1, **mas):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op, **mas)


def _linea(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _pelo_delante(p, psi, o):
    if "capucha" in p.accesorios:
        return G()
    return _pelo_base(p, psi, o)


def _pelo_detras(p, psi):
    s = math.sin(psi)
    if "mono" in p.accesorios:
        return G(N("ellipse", cx=-30 * s, cy=-112, rx=62, ry=50, fill=p.pelo[1], stroke=TINTA, stroke_width=7),
                 N("ellipse", cx=-78 * s, cy=20, rx=90, ry=84, fill=oscuro(p.pelo[1], 0.18),
                   opacity=1 if math.cos(psi) > -0.2 else 0))
    if p.pelo[0] == "corvo":
        pts = [(-104 - 8 * s, -40), (-60, -112), (20 - 10 * s, -126), (90, -92), (110 - 8 * s, -20),
               (106 - 20 * s, 56), (76 - 30 * s, 76), (-76 - 24 * s, 80), (-108 - 20 * s, 50)]
        return N("path", d=suave(pts), fill=oscuro(p.pelo[1], 0.2), stroke=TINTA, stroke_width=7)
    return _detras_base(p, psi)


def _ojo(lado, psi, e, p, mirada, uid, o, parpadeo):
    nodo = _ojo_base(lado, psi, e, p, mirada, uid, o, parpadeo)
    if "ojos_negros" in p.accesorios:
        pila = [nodo]
        while pila:
            n = pila.pop()
            if n.a.get("fill") in ("#fbf8f0", "#ffffff"):
                n.a["fill"] = "#05040a" if n.a.get("fill") == "#fbf8f0" else "#8a86b0"
            pila += n.hijos
    return nodo


def mascara_nodo(psi, o, brillo_=True):
    """La máscara de calavera de metal con lentes, en coordenadas de cabeza."""
    s, c = math.sin(psi), math.cos(psi)
    k = max(0.45, abs(c))
    cx = 62 * s
    frente = 1 if c > -0.15 else 0
    pts = [(-88, -38), (-44, -56), (0, -50), (44, -56), (88, -38), (80, 26), (50, 50), (48, 96), (20, 118),
           (-20, 118), (-48, 96), (-50, 50), (-80, 26)]
    out = [N("path", d=suave([(cx + x * k, y) for x, y in pts], tension=0.55), fill=METAL, stroke=TINTA,
             stroke_width=o * 1.3, stroke_linejoin="round", opacity=frente),
           _camino(f"M {f(cx - 8 * k)} -48 L {f(cx + 8 * k)} -48 L {f(cx + 5 * k)} -6 L {f(cx - 5 * k)} -6 Z", "#c9c4b6", o * .6, frente)]
    for lado in (-1, 1):
        x, q, vis = cara._proy(lado * 0.46, psi, 82)
        out += [N("ellipse", cx=x, cy=-4, rx=31 * q, ry=31, fill="#5c5448", stroke=TINTA, stroke_width=o, opacity=vis),
                N("ellipse", cx=x, cy=-4, rx=21 * q, ry=21, fill="#ffd45a", stroke=TINTA, stroke_width=o * .7, opacity=vis,
                  extra=ciclo_attr("fill", ["#ffd45a", "#fff2b0", "#ffd45a"], 1.4) if brillo_ else ""),
                N("circle", cx=x - 7 * q, cy=-12, r=6, fill="#ffffff", opacity=vis),
                _linea(f"M {f(x - 30 * q)} -36 Q {f(x)} -50 {f(x + 30 * q)} -36", "#6e675a", o * 1.4, vis),
                _linea(f"M {f(cx + lado * 82 * k)} 14 L {f(cx + lado * 30 * k)} 52", "#6e675a", o * 1.6, frente)]
    out.append(_camino(f"M {f(cx)} 24 L {f(cx - 13 * k)} 46 Q {f(cx)} 40 {f(cx + 13 * k)} 46 Z", "#1d1a18", 0, frente))
    out.append(_camino(f"M {f(cx - 36 * k)} 62 Q {f(cx)} 54 {f(cx + 36 * k)} 62 L {f(cx + 30 * k)} 94 Q {f(cx)} 104 {f(cx - 30 * k)} 94 Z",
                       "#4a443c", o * .8, frente))
    for i in (-2, -1, 0, 1, 2):
        x = cx + i * 13 * k
        out.append(_linea(f"M {f(x)} 63 L {f(x)} 96", "#d6d0c0", o * .9, frente))
    for x, y in ((-70, -30), (70, -30), (-64, 22), (64, 22), (0, 110), (-30, -44), (30, -44)):
        out.append(N("circle", cx=cx + x * k, cy=y, r=5, fill="#e4ded0", stroke=TINTA, stroke_width=2, opacity=frente))
    return G(*out)


def _barba_corta(p, psi):
    s = math.sin(psi)
    cx = 62 * s
    k = max(0.36, abs(math.cos(psi)))
    col = p.pelo[1]
    frente = 1 if math.cos(psi) > -0.1 else 0

    def x(v):
        return f(cx + v * k)

    d = (f"M {x(-82)} 30 C {x(-76)} 74 {x(-48)} 108 {x(0)} 110 C {x(48)} 108 {x(76)} 74 {x(82)} 30 "
         f"C {x(62)} 66 {x(36)} 42 {x(0)} 46 C {x(-36)} 42 {x(-62)} 66 {x(-82)} 30 Z "
         f"M {x(-34)} 62 C {x(-24)} 96 {x(24)} 96 {x(34)} 62 C {x(14)} 52 {x(-14)} 52 {x(-34)} 62 Z")
    return N("path", d=d, fill=col, fill_rule="evenodd", opacity=0.82 * frente)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    out = []
    if "barba_corta" in ac:
        out.append(_barba_corta(p, psi))
    out.append(_acc_base(p, psi, o))
    if "arrugas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.45, psi, 88)
            out.append(_linea(f"M {f(x - 16 * k)} 22 q {f(16 * k)} 9 {f(32 * k)} 0", oscuro(p.piel, 0.34), o * .65, vis))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85)
            out.append(_linea(f"M {f(x + lado * 24 * k)} -16 l {f(lado * 13 * k)} -9 M {f(x + lado * 25 * k)} -6 l {f(lado * 13 * k)} -2",
                              TINTA, o * .8, vis))
    if "flequillo" in ac:
        out.append(_camino(f"M {f(cx * .5 - 84)} -58 Q {f(cx)} -122 {f(cx * .5 + 84)} -58 L {f(cx + 46)} -50 L {f(cx + 30)} -68 "
                           f"L {f(cx + 8)} -48 L {f(cx - 12)} -66 L {f(cx - 34)} -50 L {f(cx - 50)} -66 Z", p.pelo[1], o * .7, frente))
    if "corona" in ac:
        x = 14 * s
        out.append(_camino(f"M {f(x - 58)} -104 L {f(x - 66)} -168 L {f(x - 32)} -134 L {f(x)} -184 L {f(x + 32)} -134 "
                           f"L {f(x + 66)} -168 L {f(x + 58)} -104 Q {f(x)} -124 {f(x - 58)} -104 Z", "#f0c23b", o * 1.1))
        for dx, dy, col in ((0, -134, "#d8303c"), (-36, -122, ACEITE), (36, -122, ACEITE)):
            out.append(N("circle", cx=x + dx, cy=dy, r=9, fill=col, stroke=TINTA, stroke_width=3))
    if "gorra_b" in ac:
        out.append(_camino(f"M -108 -48 C -108 -148 108 -148 108 -48 Q {f(cx * .4)} -74 -108 -48 Z", "#3a3a34", o * 1.2))
        out.append(_camino(f"M {f(-60 + 70 * s)} -58 Q {f(120 * s)} -74 {f(60 + 70 * s)} -58 Q {f(100 * s)} -30 {f(-60 + 70 * s)} -58 Z",
                           "#24241f", o, frente))
    if "mascara" in ac:
        out.append(mascara_nodo(psi, o))
    if "capucha" in ac:
        out.append(_camino(f"M -124 70 C -150 -100 -80 -160 {f(10 * s)} -158 C 90 -160 150 -100 124 70 L 92 74 "
                           f"C {f(108 + cx * .2)} -30 {f(cx + 70)} -86 {f(cx)} -84 C {f(cx - 70)} -86 {f(-108 + cx * .2)} -30 -92 74 Z",
                           "#2a2430", o * 1.2))
    if "mascara_asesino" in ac:
        out.append(_camino(f"M {f(cx - 70)} -34 Q {f(cx)} -52 {f(cx + 70)} -34 L {f(cx + 52)} 60 Q {f(cx)} 124 {f(cx - 52)} 60 Z",
                           "#5a5058", o, frente))
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 80)
            out.append(N("circle", cx=x, cy=-6, r=22 * k, fill="#ff5a4a", stroke=TINTA, stroke_width=o, opacity=vis))
        out.append(N("circle", cx=cx, cy=64, r=26, fill="#2a242c", stroke=TINTA, stroke_width=o, opacity=frente))
    return G(*out)


def _xyz(esq, x, y, z):
    return esq.xy(esq._torso((x, y, z)))


def _poli(esq, puntos, color, o, **mas):
    q = [_xyz(esq, *p) for p in puntos]
    return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=color, stroke=TINTA,
             stroke_width=o, stroke_linejoin="round", **mas)


def _falda(esq, color, o, largo, vuelo=1.0, abierta=False):
    a = esq.p.corpulencia
    z = 1 if math.cos(math.radians(esq.vista.giro)) >= 0 else -1
    if abierta:                                   # faldones de abrigo, abiertos por delante
        out = []
        for s in (-1, 1):
            out.append(_poli(esq, [(s * 64 * a, 8, 22 * z), (s * 8 * a, 6, 50 * z), (s * 34 * a, -largo + 10, 52 * z),
                                   (s * 70 * a * vuelo, -largo - 16, 30 * z), (s * 98 * a * vuelo, -largo + 6, -10 * z)], color, o * 1.2))
        return G(*out)
    pts = [(-62 * a, 14, 26 * z), (0, 18, 50 * z), (62 * a, 14, 26 * z), (98 * a * vuelo, -largo, 24 * z),
           (34 * a, -largo - 12, 54 * z), (-34 * a, -largo - 12, 54 * z), (-98 * a * vuelo, -largo, 24 * z)]
    out = [_poli(esq, pts, color, o * 1.2)]
    for x in (-32, 0, 32):
        q0, q1 = _xyz(esq, x * a * .7, 0, 52 * z), _xyz(esq, x * a * 1.7, -largo - 4, 56 * z)
        out.append(_linea(f"M {f(q0[0])} {f(q0[1])} L {f(q1[0])} {f(q1[1])}", oscuro(color, 0.28), o))
    return G(*out)


def _torso(esq, uid, o, luz):
    p = esq.p
    ac = p.accesorios
    base = _torso_base(esq, uid, o, luz)
    antes, hijos = [], []
    a = p.corpulencia
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > -0.1 else 0
    if "abrigo_largo" in ac:
        antes.append(_falda(esq, p.color, o, 190, 1.0, True))
        hijos.append(rig._trazo(esq, [(176, -1.1), (90, -0.1), (14, 0.9)], "#231a1c", 17))
        hijos.append(rig._trazo(esq, [(8, -1.55), (2, 0), (8, 1.55)], TINTA, 28))
        hijos.append(rig._trazo(esq, [(8, -1.55), (2, 0), (8, 1.55)], "#6b4a30", 17))
        for h, lat in ((2, 0.0), (90, -0.1)):
            q, v = rig._punto_torso(esq, h, lat, 1.1)
            hijos.append(N("rect", x=q[0] - 14, y=q[1] - 13, width=28, height=26, rx=5, fill=METAL, stroke=TINTA,
                           stroke_width=o * .7, opacity=v))
    if "vestido" in ac:
        antes.append(_falda(esq, p.color, o, 285, 1.25))
        hijos.append(rig._trazo(esq, [(194, -0.8), (150, 0), (194, 0.8)], ORO, 9))
        hijos.append(rig._trazo(esq, [(24, -1.55), (16, 0), (24, 1.55)], ORO, 20))
        q, v = rig._punto_torso(esq, 140, 0.0, 1.1)
        hijos.append(N("circle", cx=q[0], cy=q[1], r=14, fill=ACEITE, stroke=ORO, stroke_width=6, opacity=v))
    if "vestido_corto" in ac:
        antes.append(_falda(esq, p.color, o, 175, 1.2))
        hijos.append(rig._trazo(esq, [(30, -1.55), (24, 0), (30, 1.55)], "#8aa6d8", 18))
    if "cuello_alto" in ac:
        hijos.append(rig._forma(esq, [(232, -0.95), (206, -0.25), (196, 0), (206, 0.25), (232, 0.95), (182, 0.8), (168, 0), (182, -0.8)],
                                "#24212c", o))
        for h in (140, 100, 60):
            q, v = rig._punto_torso(esq, h, 0.0, 1.08)
            hijos.append(N("circle", cx=q[0], cy=q[1], r=7, fill=ORO, stroke=TINTA, stroke_width=3, opacity=v))
    if "charreteras" in ac:
        for s in (-1, 1):
            q = _xyz(esq, s * 82 * a, 172, 8)
            hijos.append(N("ellipse", cx=q[0], cy=q[1], rx=36, ry=17, fill=ORO, stroke=TINTA, stroke_width=o))
            hijos.append(_linea(" ".join(f"M {f(q[0] + i * 14)} {f(q[1] + 10)} l 0 20" for i in (-2, -1, 0, 1, 2)), ORO, 6))
        for h, lat in ((130, -0.45), (112, -0.45)):
            q, v = rig._punto_torso(esq, h, lat, 1.08)
            hijos.append(N("circle", cx=q[0], cy=q[1], r=9, fill="#d8303c" if h > 120 else "#f0c23b", stroke=TINTA, stroke_width=3, opacity=v))
    if "chaleco" in ac:
        for s in (-1, 1):
            hijos.append(rig._forma(esq, [(188, s * .5), (120, s * .22), (70, s * .04), (4, s * .06), (0, s * 1.3), (130, s * 1.35), (182, s * .95)],
                                    "#7a2a58", o))
        for h in (64, 38, 12):
            q, v = rig._punto_torso(esq, h, 0.1, 1.08)
            hijos.append(N("circle", cx=q[0], cy=q[1], r=7, fill=ORO, stroke=TINTA, stroke_width=3, opacity=v))
        hijos.append(rig._forma(esq, [(190, -.2), (172, 0), (190, .2), (146, .08), (146, -.08)], "#d8c06a", o))
    return G(*antes, base, *hijos) if frente or antes else base


def sello(x, y, s, o=5, halo=True):
    """La marca del Forastero, centrada en (x, y)."""
    out = []
    if halo:
        out.append(N("circle", cx=x, cy=y, r=40 * s, fill=ACEITE, opacity=0.3,
                     extra=ciclo_attr("opacity", [0.18, 0.5, 0.18], 1.1)))
    d = (f"M {f(x)} {f(y - 24 * s)} L {f(x + 17 * s)} {f(y)} L {f(x)} {f(y + 24 * s)} L {f(x - 17 * s)} {f(y)} Z "
         f"M {f(x - 30 * s)} {f(y - 12 * s)} L {f(x + 30 * s)} {f(y + 12 * s)} M {f(x)} {f(y - 36 * s)} L {f(x)} {f(y + 36 * s)}")
    out += [_linea(d, "#0b5a8a", o * 1.9), _linea(d, "#c8f6ff", o)]
    return G(*out)


def _brazo(esq, n, o, luz):
    base = _brazo_base(esq, n, o, luz)
    if "marca" not in esq.p.accesorios or n != "b":
        return base
    _, c, m = (esq.proy(q) for q in esq.brazos3[n])
    d = math.hypot(m[0] - c[0], m[1] - c[1]) or 1
    x, y = m[0] + (m[0] - c[0]) / d * 17, m[1] + (m[1] - c[1]) / d * 17
    return G(base, sello(x, y, 0.55 * m[2], 4))


cara._accesorios = _accesorios
cara.pelo_delante = _pelo_delante
cara.pelo_detras = _pelo_detras
cara._ojo = _ojo
rig._torso = _torso
rig._brazo = _brazo

# cada gesto se muestrea en menos pasos que de fábrica: el SVG pesa mucho menos y el ojo no lo nota
_fotogramas_base = rig.Actor.fotogramas_clave
rig.Actor.fotogramas_clave = lambda self, pasos=2: _fotogramas_base(self, pasos)


# ---------------------------------------------------------------- poses

DE_PIE = POSES["de_pie"]
FIRME = POSES["decidido"]
EN_GUARDIA = FIRME.con(brazo_a=((20, 30), (-10, 70)), brazo_b=((24, 6), (30, 26)), mano_b="puno",
                       pierna_a=((14, -6), (10, -10)), pierna_b=((14, 8), (10, 2)))
SENTADO = POSES["sentado"]
COPA_ALZA = DE_PIE.con(brazo_a=((26, 34), (-148, 30)), mano_a="sujeta")


# ================================================================ utilidades

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def en(x, y, hijos, s=1.0, giro=0):
    g = f" rotate({f(giro)})" if giro else ""
    return f'<g transform="translate({f(x)} {f(y)}){g} scale({f(s)})">{hijos}</g>'


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return en(cx, cy, anim("scale", tiempos, [str(v) for v in valores], dur, en(-cx, -cy, hijos), curvas))


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.25):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def destello(t, color="#d8f4ff", op=0.6, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True, picado=0, fase=0.0):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro, picado=picado))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira, fase)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def sombra(x, y, rx, op=0.4):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.16)}" fill="#0c0812" opacity="{op}"/>'


def cielo(uid, hz, paradas):
    return (esc._grad(f"{uid}cielo", paradas) + r(X0, hz - 4, X1 - X0, H, paradas[-1][1])
            + r(X0, -200, X1 - X0, hz + 204, f"url(#{uid}cielo)"))


def humo_negro(uid, x, y, t, s=1.0, semilla=3):
    """El estallido de humo de un teletransporte: bocanadas que se abren y se deshacen."""
    rnd = random.Random(semilla)
    g = f"{uid}hn{semilla}_{int(x)}_{int(t * 100)}"
    out = "<defs>" + "".join(
        f'<radialGradient id="{g}{i}"><stop offset="0" stop-color="{c}"/><stop offset="0.6" stop-color="{c}" stop-opacity="0.9"/>'
        f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for i, c in enumerate(("#0d0a14", "#1d1628", "#3a2c56"))) + "</defs>"
    for i in range(16):
        a = rnd.uniform(0, math.tau)
        d = rnd.uniform(60, 190) * s
        dx, dy = math.cos(a) * d * .7, math.sin(a) * d * 1.3 - 40 * s
        rad = rnd.uniform(44, 92) * s
        dur = rnd.uniform(0.8, 1.2)
        col = f"url(#{g}{rnd.randrange(3)})"
        out += (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{col}" opacity="0">'
                f'<animate attributeName="opacity" begin="{f(t)}s" dur="{f(dur)}s" fill="freeze" keyTimes="0;0.15;1" values="0;0.95;0"/>'
                f'<animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="{f(dur)}s" fill="freeze" '
                f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0 0;{f(dx)} {f(dy)}"/></circle>')
    return out


def chispas(semilla, cx, cy, rx, ry, n=16, color=ACEITE, s=1.0):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry)
        d = rnd.uniform(0.8, 1.8)
        out += en(x, y, f'<path d="M 0 -16 L 4 -4 L 16 0 L 4 4 L 0 16 L -4 4 L -16 0 L -4 -4 Z" fill="{color}" opacity="0">'
                        f'<animate attributeName="opacity" dur="{f(d)}s" begin="{f(-rnd.uniform(0, d))}s" repeatCount="indefinite" values="0;1;0"/></path>',
                  s * rnd.uniform(0.6, 1.4))
    return out


def rata(x, y, s, direccion=1, fase=0.0, col="#4a3e44"):
    """Rata de dibujo, mirando hacia `direccion`, con la cola que colea."""
    cola = "M -46 -6 C -78 -4 -82 -34 -112 -24"
    cola2 = "M -46 -6 C -78 -30 -86 0 -112 -6"
    cuerpo = (f'<path d="{cola}" fill="none" stroke="#d08a8a" stroke-width="8" stroke-linecap="round">'
              f'<animate attributeName="d" dur="0.42s" begin="{f(-fase)}s" repeatCount="indefinite" values="{cola};{cola2};{cola}"/></path>'
              f'<path d="M -52 0 C -54 -42 -6 -50 22 -36 C 44 -42 58 -26 70 -10 C 60 4 40 6 18 6 L -30 8 C -44 10 -52 6 -52 0 Z" '
              f'fill="{col}" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round"/>'
              f'<circle cx="26" cy="-40" r="11" fill="#c98a8e" stroke="{TINTA}" stroke-width="5"/>'
              f'<circle cx="46" cy="-23" r="5" fill="{VERDE}"/><circle cx="70" cy="-10" r="5" fill="#e8a0a0"/>'
              f'<path d="M -32 6 l -8 10 M -10 8 l 6 9 M 24 6 l -6 10 M 40 4 l 8 9" stroke="{TINTA}" stroke-width="6" stroke-linecap="round"/>')
    bote = f'<g>{ciclo("translate", ["0 0", "0 -9", "0 0"], 0.3, fase)}{cuerpo}</g>'
    return en(x, y, f'<g transform="scale({direccion} 1)">{bote}</g>', s)


def marea(semilla, n, y0, y1, direccion=1, per=(2.2, 3.6), s=(0.6, 1.5)):
    """Una marea de ratas que corretea de lado a lado, más grandes cuanto más cerca."""
    rnd = random.Random(semilla)
    ratas = []
    for i in range(n):
        ratas.append(y0 + (y1 - y0) * (i + rnd.random()) / n)
    out = ""
    for y in ratas:
        k = s[0] + (s[1] - s[0]) * (y - y0) / max(1, y1 - y0)
        d = rnd.uniform(*per)
        fase = rnd.uniform(0, d)
        a, b = (-200, W + 200) if direccion > 0 else (W + 200, -200)
        col = rnd.choice(("#4a3e44", "#5a4a42", "#38313c"))
        out += (f'<g><animateTransform attributeName="transform" type="translate" dur="{f(d)}s" begin="{f(-fase)}s" '
                f'repeatCount="indefinite" values="{a} 0;{b} 0"/>{rata(0, y, k, direccion, fase % .3, col)}</g>')
    return out


def tanque(uid, x, base, s=1.0):
    """Tanque de aceite de ballena: hierro, remaches y el azul que late."""
    out = (atm.brillo(uid + "tq", x, base - 120 * s, 200 * s, 220 * s, ACEITE, 0.6)
           + en(x, base, r(-70, -230, 140, 230, "#4a4a58", 8, 34) + r(-44, -196, 88, 150, ACEITE, 7, 28)
                + f'<rect x="-30" y="-182" width="22" height="118" rx="11" fill="#e8fcff" opacity="0.7">{ciclo_attr("opacity", [0.3, 0.9, 0.3], 1.6, x % 1.6)}</rect>'
                + r(-82, -240, 164, 30, "#2e2c38", 7, 10) + r(-82, -22, 164, 30, "#2e2c38", 7, 10) + r(-84, -130, 168, 18, "#6a6470", 6), s))
    return out


def casas(semilla, base, hmin, hmax, color, luz="#ffcf7a", ancho=(90, 160), x0=X0, x1=X1, borde=5, vent=0.4):
    """Fachadas victorianas con tejados a dos aguas y ventanas."""
    rnd = random.Random(semilla)
    out, x = "", x0
    while x < x1:
        w, h = rnd.randint(*ancho), rnd.randint(hmin, hmax)
        y = base - h
        if rnd.random() < .6:
            out += r(x + w * .66, y - w * .42, w * .14, w * .4, color, borde)
        out += p_(f"M {x} {base + 4} V {y} L {x + w / 2} {y - w * rnd.uniform(.35, .6)} L {x + w} {y} V {base + 4} Z", color, borde)
        for wy in range(int(y) + 16, base - 40, 58):
            for wx in range(int(x) + 18, int(x + w) - 34, 40):
                if rnd.random() < vent:
                    out += p_(f"M {wx} {wy + 32} v -22 q 9 -12 18 0 v 22 Z", luz, 3, op=round(rnd.uniform(.55, 1), 2))
        x += w - 4
    return out


def ballenero(x, y, s, color="#241c28"):
    mastil = "".join(p_(f"M {mx} -40 V {-h}", borde=12, color=color) + p_(f"M {mx - 70} {-h + 40} H {mx + 70} M {mx - 56} {-h + 110} H {mx + 56}", borde=8, color=color)
                     + p_(f"M {mx - 70} {-h + 40} Q {mx} {-h + 64} {mx + 70} {-h + 40} L {mx + 56} {-h + 110} Q {mx} {-h + 90} {mx - 56} {-h + 110} Z",
                          "#8a7a68", 4) for mx, h in ((-110, 300), (60, 370)))
    casco = p_("M -270 -70 L 250 -60 L 320 -120 L 290 -10 Q 240 40 180 40 L -210 40 Q -270 10 -270 -70 Z", color, 7)
    return en(x, y, f'<g>{ciclo("rotate", ["-1.5", "1.5", "-1.5"], 3.4)}{mastil}{casco}{p_("M -240 -40 H 280", borde=12, color="#6a3a34")}</g>', s)


def agua(uid, hz, c1="#3a5670", c2="#111a30", brillos=SEPIA, semilla=5, n=60):
    rnd = random.Random(semilla)
    out = esc._grad(f"{uid}mar", [(0, c1), (1, c2)]) + r(X0, hz, X1 - X0, H - hz + 200, f"url(#{uid}mar)")
    for _ in range(n):
        y = hz + 12 + rnd.random() ** 1.5 * (H - hz)
        x = rnd.uniform(X0, X1)
        out += (f'<g opacity="{f(rnd.uniform(0.3, 0.7))}">{p_(f"M {f(x)} {f(y)} h {f(20 + (y - hz) * 0.12)}", borde=5, color=brillos)}'
                f'{ciclo("translate", ["0 0", "26 0", "0 0"], rnd.uniform(1.8, 3.4), rnd.random())}</g>')
    return out


def adoquines(y, c="#4a4450", semilla=4):
    """Calle empedrada en perspectiva."""
    rnd = random.Random(semilla)
    out = r(X0, y, X1 - X0, H - y + 200, oscuro(c, .4))
    fila, yy = 0, y + 4
    while yy < H + 40:
        k = 0.45 + (yy - y) / (H - y + 1)
        ancho, alto = 92 * k, 40 * k
        x = X0 - (ancho / 2 if fila % 2 else 0)
        while x < X1:
            out += r(x + 3, yy, ancho - 6, alto - 5, oscuro(c, rnd.uniform(0, .2)), 0, 14 * k)
            x += ancho
        yy += alto
        fila += 1
    return out + p_(f"M {X0} {y} H {X1}", borde=6)


def dunwall(uid, hz=900, calle=True, semilla=3, noche=False):
    paradas = ([(0, "#121a30"), (0.6, "#2c3a54"), (1, "#7a6a5a")] if noche
               else [(0, "#2a3550"), (0.55, "#6a7086"), (1, "#d8bc8a")])
    fondo = (cielo(uid, hz, paradas) + atm.brillo(uid + "sol", 760, hz - 300, 260, 260, "#f4d8a0", 0.6)
             + casas(semilla, hz - 60, 140, 300, "#5a5468" if not noche else "#2c2a44", vent=.25, borde=3))
    # torre del reloj
    tc = "#454056" if not noche else "#211f36"
    fondo += (r(150, hz - 560, 110, 520, tc, 6) + p_(f"M 140 {hz - 560} L 205 {hz - 690} L 270 {hz - 560} Z", tc, 6)
              + f'<circle cx="205" cy="{hz - 500}" r="38" fill="#f0dca8" stroke="{TINTA}" stroke-width="7"/>'
              + p_(f"M 205 {hz - 500} v -26 M 205 {hz - 500} l 18 10", borde=6))
    for x, h in ((390, 470), (640, 540), (900, 420)):
        fondo += (p_(f"M {x - 26} {hz} L {x - 18} {hz - h} H {x + 18} L {x + 26} {hz} Z", tc, 5)
                  + r(x - 24, hz - h - 14, 48, 22, "#7a4a40", 5)
                  + atm.humo(uid + f"h{x}", x, hz - h - 20, "#b0a498", 6, 300, 3.0, 1.1))
    medio = casas(semilla + 1, hz + 20, 100, 230, "#38303e" if not noche else "#1a1830", ancho=(110, 190), x1=230)
    medio += casas(semilla + 2, hz + 20, 110, 240, "#38303e" if not noche else "#1a1830", ancho=(110, 190), x0=800)
    if calle:
        medio += adoquines(hz + 20)
    return fondo, medio


def farol(uid, x, base, alto=460):
    return (p_(f"M {x} {base} V {base - alto}", borde=20) + p_(f"M {x} {base} V {base - alto}", borde=9, color="#4a4a5a")
            + atm.brillo(uid + "fa", x, base - alto - 30, 130, 130, "#ffd07a", 0.8, parpadeo=2.6)
            + p_(f"M {x - 26} {base - alto} L {x - 34} {base - alto - 56} H {x + 34} L {x + 26} {base - alto} Z", "#ffdf90", 7)
            + p_(f"M {x - 44} {base - alto - 56} L {x} {base - alto - 92} L {x + 44} {base - alto - 56} Z", "#2a2834", 6))


def salon(uid, hz=1020, c1="#4a4a68", cortina=AZUL):
    """Salón de la torre de Dunwall: ventanal, columnas y cortinas."""
    fondo = (cielo(uid, hz, [(0, oscuro(c1, .35)), (1, c1)])
             + p_(f"M 312 {hz} V 520 Q 512 260 712 520 V {hz} Z", "#d8c49a", 14)
             + casas(9, hz, 90, 220, "#8a7a78", ancho=(70, 110), x0=326, x1=640, borde=3, vent=.2)
             + p_(f"M 512 392 V {hz} M 312 620 H 712 M 312 820 H 712", borde=12, color="#3a3044"))
    medio = ""
    for x in (150, 874):
        medio += (r(x - 54, 180, 108, hz - 180, "#b8a890", 8) + p_(f"M {x - 20} 200 V {hz - 20} M {x + 22} 200 V {hz - 20}", borde=6, color="#8a7a68")
                  + r(x - 72, hz - 40, 144, 46, "#a89478", 7, 8))
    for s, x in ((1, 214), (-1, 810)):
        medio += p_(f"M {x} 200 q {s * 130} 60 {s * 100} 260 q {-s * 30} 200 {s * 10} {hz - 470} L {x} {hz} Z", cortina, 8)
        medio += p_(f"M {x + s * 8} 640 q {s * 46} 26 {s * 78} -6", borde=18, color=ORO)
    medio += r(X0, hz, X1 - X0, H, "#6a4a3a", 7)
    medio += p_(f"M 380 {hz} L 180 {H + 100} H 844 L 644 {hz} Z", "#8a2a34", 8) + p_(f"M 410 {hz} L 250 {H + 100} M 614 {hz} L 774 {H + 100}", borde=10, color=ORO)
    return fondo, medio


def pub(uid, hz=1000):
    fondo = r(X0, -200, ANCHO, H + 400, "#3a2a26")
    fondo += "".join(p_(f"M {x} -200 V {hz}", borde=6, color="#24181a") for x in range(-100, W + 140, 116))
    # ventana al río
    fondo += (r(96, 330, 300, 330, "#1a2a48", 16, 14) + casas(4, 560, 40, 130, "#2a3656", ancho=(50, 80), x0=110, x1=360, borde=0, vent=.4)
              + r(104, 560, 284, 92, "#2a5068") + p_("M 246 330 V 660 M 96 480 H 396", borde=14, color="#5a3a26"))
    fondo += r(590, 430, 400, 24, "#5a3a26", 7)
    for i, c in enumerate(("#3f7a5a", "#8a3a3a", "#c89a3a", "#3f5a8a", "#3f7a5a", "#8a3a3a")):
        x = 612 + i * 60
        fondo += p_(f"M {x} 430 v -76 q 2 -14 10 -18 v -26 h 14 v 26 q 10 4 12 18 v 76 Z", c, 5)
    lamp = ""
    for x in (230, 780):
        lamp += (p_(f"M {x} -200 V 210", borde=8) + atm.brillo(uid + f"l{x}", x, 270, 250, 260, "#ffc060", 0.65)
                 + p_(f"M {x - 40} 250 L {x - 24} 205 H {x + 24} L {x + 40} 250 Z", "#2a2028", 7)
                 + f'<circle cx="{x}" cy="262" r="17" fill="#ffe0a0">{ciclo_attr("r", [15, 20, 15], 1.3, x % 1)}</circle>')
    medio = lamp + r(X0, hz, ANCHO, H, "#4a3024", 8)
    medio += "".join(p_(f"M {x} {hz} L {512 + (x - 512) * 2.1} {H + 200}", borde=4, color="#2a1a14") for x in range(-100, W + 200, 130))
    return fondo, medio


def vacio(uid, semilla=8):
    """El Vacío: cielo oscuro sin horizonte, rocas que flotan y una ballena a lo lejos."""
    rnd = random.Random(semilla)
    fondo = cielo(uid, 1500, [(0, "#05061a"), (0.45, "#1c2a54"), (0.75, "#4a5a86"), (1, "#141636")])
    fondo += atm.brillo(uid + "v", 512, 620, 520, 560, "#8fc8ff", 0.5)
    ballena = ("M -150 0 C -120 -56 40 -66 110 -24 Q 150 -4 182 -20 Q 190 -54 230 -62 Q 218 -26 204 -12 Q 230 -4 240 18 "
               "Q 200 16 180 2 Q 130 30 80 34 C -20 52 -130 46 -150 0 Z")
    fondo += anim("translate", [0, 6], ["0 0", "-90 10"], 6, en(760, 300, p_(ballena, "#101a3a", op=.85), .9), SUAVE)

    def roca(x, y, s, col, fase, per):
        d = "M -100 -12 L -52 -34 L 20 -28 L 96 -40 L 112 -4 L 62 34 L 30 92 L 2 52 L -34 68 L -62 24 Z"
        t = p_("M -100 -12 L -52 -34 L 20 -28 L 96 -40 L 112 -4 L 40 -12 L -40 -6 Z", claro(col, .22), 0)
        return en(x, y, f'<g>{ciclo("translate", ["0 0", "0 -22", "0 0"], per, fase)}{p_(d, col, 7)}{t}</g>', s)

    for x, y, s in ((140, 420, .6), (880, 560, .8), (300, 700, .35), (690, 860, .4), (90, 900, .9)):
        fondo += roca(x, y, s, "#2a2c50", rnd.random() * 3, rnd.uniform(2.6, 3.8))
    medio = roca(940, 1090, 1.3, "#1c1c36", 1.0, 3.2) + roca(60, 1220, 1.6, "#1c1c36", 0.4, 3.6)
    return fondo, medio, roca


def faro_torre(uid, x, y, s=1.0, periodo=3.4):
    c1, c2 = "#e8e2d8", "#a8424a"
    out = p_("M -62 0 L -40 -330 L 40 -330 L 62 0 Z", c1, 7)
    for y0, y1, a, b in ((-255, -185, 45, 50), (-110, -40, 54, 59)):
        out += p_(f"M {-a} {y0} L {a} {y0} L {b} {y1} L {-b} {y1} Z", c2, 4)
    out += (r(-56, -346, 112, 18, "#34364a", 6) + r(-32, -404, 64, 58, "#ffe9a0", 6)
            + p_("M -46 -404 Q 0 -470 46 -404 Z", c2, 6))
    haz = (f'<g transform="translate(0 -375)"><g>{ciclo("scale", ["1 1", "-1 1", "1 1"], periodo)}'
           f'<path d="M 0 -12 L 700 -110 L 700 100 L 0 12 Z" fill="#fff2b0" opacity="0.22"/></g></g>')
    return en(x, y, haz + out + atm.brillo(uid + "fl", 0, -375, 120, 120, "#ffe9a0", 0.9), s)


def isla_noche(uid, hz=900):
    rnd = random.Random(31)
    fondo = cielo(uid, hz, [(0, "#070b22"), (0.6, "#1c2c56"), (1, "#54688a")])
    for i in range(50):
        fondo += (f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(0, hz - 200)}" r="{rnd.uniform(1, 2.8):.1f}" fill="#fff6dc">'
                  f'{ciclo_attr("opacity", [0.9, 0.2, 0.9], round(rnd.uniform(1.5, 3), 1))}</circle>')
    fondo += atm.brillo(uid + "lu", 180, 330, 190, 190, "#c8d8ff", .6) + '<circle cx="180" cy="330" r="58" fill="#f0eedc"/>'
    medio = agua(uid, hz, "#2a4668", "#080e22", "#b8d0f0")
    return fondo, medio


def roca_isla(x, y, s=1.0):
    return en(x, y, p_("M -330 70 Q -250 -30 -140 -26 Q -60 -74 50 -46 Q 180 -70 250 -14 Q 310 6 340 70 Q 0 130 -330 70 Z", "#242238", 9)
              + p_("M -250 6 Q -120 -30 -60 -4 M 70 -30 Q 170 -36 220 0", borde=7, color="#4a4a68"), s)


def mano_grande(x, y, s, piel="#d8a07c", giro=-90, o=8, forma="abierta"):
    from v2 import manos
    arbol = manos.mano(forma, (0, 0), 0, 1, 1.0, piel, o / s, oscuro(piel, 0.2))
    return en(x, y, escribir([arbol]), s, giro)


def copa(x, y, s=1.0, liquido="#8a2038"):
    return en(x, y, p_("M -34 -70 H 34 Q 34 -8 0 -4 Q -34 -8 -34 -70 Z", "#d8ecf4", 7)
              + p_("M -30 -52 H 30 Q 27 -12 0 -10 Q -27 -12 -30 -52 Z", liquido)
              + p_("M 0 -4 V 36 M -26 40 H 26", borde=13) + p_("M 0 -4 V 36 M -26 40 H 26", borde=6, color="#d8ecf4")
              + p_("M -22 -62 q 0 34 14 48", borde=5, color="#ffffff"), s)


def cab(actor, enc):
    """Centro y escala de la cabeza de un actor, en el lienzo."""
    e = actor.esqueleto()
    c = e.proy(e.cabeza3)
    x, y = enc.punto((c[0], c[1]))
    return x, y, enc.s * c[2]


def ligero(actor):
    """Gestos en un solo tramo: para ciclos largos o varios actores, que si no pesan de más."""
    actor.fotogramas_clave = lambda pasos=1: _fotogramas_base(actor, 1)
    return actor


def suelto(uid, i, actor, enc, dur):
    return Plano(uid + "s", dur)._actor(i, actor, enc)     # ids propios, sin chocar con `actores`


# ================================================================ planos

def S001():
    """Gancho: primer plano de Corvo acorralado; dedos que lo acusan y el retrato de la emperatriz."""
    uid, dur = "S001", DUR["S001"]
    fondo = (r(X0, -200, ANCHO, H + 400, "#2a1c30") + atm.brillo(uid + "r", 620, 820, 700, 800, "#c8384a", 0.75)
             + casas(12, 1360, 300, 620, "#22172a", "#c86a4a", vent=.25))
    cuadro = (r(-150, -190, 300, 370, ORO, 10, 14) + r(-122, -162, 244, 314, "#5a6a92", 7)
              + f'<clipPath id="{uid}cu"><rect x="-122" y="-162" width="244" height="314"/></clipPath>'
              + f'<g clip-path="url(#{uid}cu)">{figura(EMPERATRIZ, DE_PIE, 0, 466, .72, uid + "j", 8, "neutral", respira=False)}</g>'
              + p_("M 50 -196 L 156 -90", borde=52, color="#0c0a10"))
    cuadro = en(268, 440, f'<g>{ciclo("rotate", ["-7", "-4", "-7"], 2.8)}{cuadro}</g>', .92)
    base = DE_PIE.con(cabeza_baja=6)
    corvo = Actor(CORVO, base, Vista(giro=-6), "sorpresa", (0, 0), borde="#ff7a6a", luz=1, parpadeos=(1.7,),
                  claves=[(0.1, {}), (0.45, {"pose": base.con(cabeza_ladeo=-7), "mirada": (-0.9, 0.1)}),
                          (1.2, {}), (1.6, {"pose": base.con(cabeza_ladeo=6), "mirada": (0.9, 0.1)}),
                          (2.5, {}), (3.0, {"pose": base.con(cabeza_baja=12), "expresion": "dolor", "mirada": (0, 0)})])
    enc = Encuadre(596, 1900, 1.66)
    dedos = ""
    for i, (x, y, giro, t) in enumerate(((150, 920, -8, .05), (880, 700, 188, .35), (890, 1130, 200, .65), (140, 1240, -26, .9))):
        dx = -440 if x < 500 else 440
        mano = (p_("M -520 -62 H 0 V 62 H -520 Z", "#16121c", 9) + p_("M -40 -66 H 0 V 66 H -40 Z", "#e8e2d8", 7) + mano_grande(0, 0, 3.0, "#8a6a72", 0, forma="senala"))
        dedos += anim("translate", [0, t, t + .35], [f"{dx} 0", f"{dx} 0", "0 0"], dur, en(x, y, mano, 1, giro))
    zc = zoom(suelto(uid, 0, corvo, enc, dur), 596, 800, [0, .4, dur], [1.12, 1.0, 1.07], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=cuadro, actores=[(zc, None)], delante=dedos,
                 atmosfera=atm.polvo(1, 26, "#ffb0a0", 250, 1300, .8),
                 rotulos=[rotulo("ACUSADO", 300, 92, caja="#c8303c", t=1.5, x=628)], vineta=0.6, foco=(596, 760), t_foto=2.3)


def S002():
    """Americano: Corvo, firme, delante de su emperatriz."""
    uid, dur = "S002", DUR["S002"]
    fondo, medio = salon(uid, 1060)
    jes = Actor(EMPERATRIZ, DE_PIE.con(brazo_a=((14, 30), (-30, 70)), brazo_b=((14, 30), (-30, 70))), Vista(giro=-22), "neutral",
                (-0.5, 0), luz=-1, penumbra=0.1, fase=.9, parpadeos=(1.1,),
                claves=[(1.0, {}), (1.6, {"expresion": "feliz"})])
    corvo = Actor(CORVO, EN_GUARDIA, Vista(giro=14), "neutral", (0, 0), borde="#ffe0a0", luz=1, parpadeos=(2.2,),
                  claves=[(0.05, {"pose": DE_PIE}), (0.55, {"pose": EN_GUARDIA}), (1.5, {}), (2.0, {"pose": EN_GUARDIA.con(cabeza_giro=-26), "mirada": (-.8, 0)})])
    entra = transforma("translate", [0, .5], ["-90 0", "0 0"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(710, 1240, 150) + sombra(390, 1400, 220),
                 actores=[(jes, Encuadre(716, 1235, .93)), (corvo, Encuadre(380, 1420, 1.3), entra)],
                 atmosfera=atm.polvo(2, 30, "#fff0c0", 250, 1200, .8),
                 rotulos=[rotulo("CORVO ATTANO", 320, 82, caja="#3a5ab0", t=.3)], vineta=0.55, foco=(470, 700), t_foto=2.8)


def S003():
    """Gran general: Dunwall entre chimeneas, el ballenero, los tanques azules y la marea de ratas."""
    uid, dur = "S003", DUR["S003"]
    fondo, _ = dunwall(uid, 860, False)
    medio = (agua(uid, 860, "#4a6a72", "#16283a") + ballenero(640, 900, .72)
             + p_(f"M {X0} 1010 H {X1} V 1060 H {X0} Z", "#2e2832", 7) + adoquines(1056)
             + farol(uid, 330, 1070, 330) + tanque(uid + "a", 188, 1100, 1.0) + tanque(uid + "b", 846, 1082, .85))
    nubes = atm.niebla(uid, 33, 1040, VERDE, 0.33, 6)
    ratas = zoom(marea(303, 20, 1085, 1250, 1, (2.4, 3.8), (.55, 1.05)) + marea(304, 18, 1150, 1500, -1, (1.8, 3.0), (.8, 1.7)),
                 512, 1300, [0, .6], [1.05, 1.0], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), delante=ratas,
                 atmosfera=nubes + atm.polvo(3, 46, VERDE, 500, 1400, .8),
                 rotulos=[rotulo("DUNWALL", 320, 112, caja="#5a7a30", t=.35)], vineta=0.55, foco=(512, 900), t_foto=2.4)


def glorieta(uid, hz=980):
    fondo, _ = dunwall(uid, 780, False, 7)
    medio = agua(uid, 780, "#6a8a94", "#2a4050", "#f0e0c0")
    medio += p_(f"M -140 {hz} Q 512 {hz - 80} 1164 {hz} V {H + 200} H -140 Z", "#9a9084", 8)
    medio += "".join(p_(f"M {x} {hz - 36} L {512 + (x - 512) * 2.2} {H + 100}", borde=5, color="#6a625c") for x in range(0, 1100, 130))
    for x in (130, 330, 694, 894):
        medio += r(x - 26, 420, 52, hz - 450, "#e0d6c4", 7) + r(x - 42, hz - 50, 84, 34, "#c8bca8", 6, 6) + r(x - 40, 406, 80, 28, "#c8bca8", 6, 6)
    medio += p_("M 66 410 H 958 L 880 340 Q 512 130 144 340 Z", "#5a7a80", 9) + p_("M 66 410 H 958", borde=20, color="#c8bca8")
    return fondo, medio


def S004():
    """General: los asesinos aparecen en humo negro alrededor de la emperatriz y cae su corona."""
    uid, dur = "S004", DUR["S004"]
    fondo, medio = glorieta(uid)
    susto = DE_PIE.con(brazo_a=((30, 36), (-30, 118)), brazo_b=((46, 30), (110, 50)), mano_a="abierta", mano_b="abierta", torso=-8)
    jes = Actor(EMPERATRIZ_SIN, DE_PIE, Vista(giro=8), "neutral", (0, 0), borde="#ffe8c0", parpadeos=(),
                claves=[(0.25, {}), (0.6, {"pose": susto, "expresion": "miedo", "mirada": (-.9, 0)}), (1.1, {}),
                        (1.4, {"mirada": (.9, 0), "pose": susto.con(cabeza_giro=26)}), (2.2, {}), (2.6, {"pose": susto.con(cabeza_baja=14, cabeza_giro=10)})])
    ataque = DE_PIE.con(brazo_b=((60, 40), (80, 60)), brazo_a=((20, 10), (10, 40)), mano_a="puno", mano_b="puno", torso=14,
                        pierna_a=((16, -16), (10, -26)), pierna_b=((16, 26), (10, 4)))
    humos, actores = "", [(ligero(jes), Encuadre(512, 1190, .92))]
    for i, (x, y, s, giro, t, pose) in enumerate(((190, 1220, .98, 46, .15, ataque), (850, 1225, 1.0, -46, .75, ataque.espejo()),
                                                  (700, 1020, .66, -30, 1.3, ataque.espejo()))):
        a = Actor(ASESINO, pose, Vista(giro=giro), "furia", luz=1 if giro < 0 else -1, borde="#c87aff", parpadeos=(), fase=i * .7)
        humos += humo_negro(uid, x, y - 360 * s, t, s * 1.15, 40 + i)
        actores.append((aparece(suelto(uid, i + 1, ligero(a), Encuadre(x, y, s), dur), t + .15, .2), None))
    actores = actores[:1] + [actores[3], actores[1], actores[2]]
    ex, ey = 512, 1190 - .92 * 720
    corona = p_("M -60 20 L -68 -44 L -32 -10 L 0 -62 L 32 -10 L 68 -44 L 60 20 Q 0 2 -60 20 Z", "#f0c23b", 7) + '<circle cx="0" cy="-10" r="10" fill="#d8303c"/>'
    cae = anim("translate", [0, 1.7, 2.1, 2.7, 2.95, 3.15], [f"{ex} {ey}", f"{ex} {ey}", f"{ex + 50} {ey - 50}", "640 1220", "662 1178", "680 1224"], dur,
               anim("rotate", [0, 1.7, 3.15], ["0", "0", "400"], dur, corona, SUAVE), SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(512, 1192, 140), actores=actores,
                 delante=humos + cae, atmosfera=atm.niebla(uid, 4, 1230, "#3a2a50", .5, 5) + destello(.15, "#2a1040", .5, .3),
                 vineta=0.6, foco=(512, 800), t_foto=2.55)


def S005():
    """Sobre el hombro: Corvo estira el brazo mientras un asesino se lleva a Emily entre humo."""
    uid, dur = "S005", DUR["S005"]
    fondo, medio = glorieta(uid, 960)
    preso = DE_PIE.con(brazo_b=((40, 56), (-42, 100)), brazo_a=((24, 0), (20, 20)), mano_b="abierta", torso=6)
    asesino = Actor(ASESINO, preso, Vista(giro=-18), "furia", borde="#c87aff", parpadeos=(), luz=-1)
    grito = DE_PIE.con(brazo_a=((70, 40), (100, 40)), brazo_b=((60, 46), (112, 46)), mano_a="abierta", mano_b="abierta", cabeza_ladeo=-8)
    emily = Actor(EMILY, grito, Vista(giro=-20), "miedo", (-.8, 0), borde="#ffffff", luz=-1, parpadeos=(), respira=False,
                  claves=[(0.2, {}), (0.55, {"pose": grito.con(brazo_a=((92, 60), (86, 56)), cabeza_ladeo=10)}), (0.95, {}),
                          (1.3, {"pose": grito}), (1.7, {"pose": grito.con(brazo_a=((92, 60), (86, 56)), cabeza_ladeo=8)})])
    t = 2.45
    presa = (suelto(uid, 0, asesino, Encuadre(668, 1180, .92), dur) + suelto(uid, 1, emily, Encuadre(556, 1070, .66), dur))
    presa = se_va(anim("translate", [0, 1.4, t], ["0 0", "0 0", "90 -40"], dur, presa, SUAVE), t + .15, .3)
    alcanza = DE_PIE.con(brazo_a=((112, 24), (118, 20)), mano_a="abierta", torso=10, cabeza_ladeo=8, cabeza_giro=-60)
    corvo = Actor(CORVO, DE_PIE, Vista(giro=154), "furia", borde="#ffd9a0", luz=1, penumbra=.22, parpadeos=(),
                  claves=[(0.05, {}), (0.6, {"pose": alcanza}), (1.6, {}), (2.0, {"pose": alcanza.con(torso=16, brazo_a=((122, 26), (126, 22)))})])
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(660, 1184, 150),
                 actores=[(presa, None), (corvo, Encuadre(250, 1600, 1.34), transforma("translate", [0, .5], ["-70 30", "0 0"], dur, LLEGA))],
                 delante=humo_negro(uid, 650, 800, .02, .8, 8) + humo_negro(uid, 660, 800, t - .1, 2.0, 9),
                 atmosfera=atm.niebla(uid, 5, 1200, "#3a2a50", .5, 5) + destello(t, "#3a1860", .6, .4),
                 rotulos=[rotulo("EMILY", 320, 100, caja="#4a7ac0", t=.5, x=600)], vineta=0.6, foco=(600, 760), t_foto=1.5)


def S006():
    """Contrapicado: Burrows señala al espectador."""
    uid, dur = "S006", DUR["S006"]
    fondo, medio = salon(uid, 1180, "#4a5a52", "#5a1f2a")
    acusa = DE_PIE.con(brazo_b=((48, 40), (88, 34)), mano_b="senala", brazo_a=((18, -8), (-20, 60)), torso=6, cabeza_baja=8)
    bu = Actor(BURROWS, DE_PIE.con(cabeza_baja=14), Vista(giro=-8, picado=-14), "desprecio", (0, .3), borde=VERDE, luz=1, parpadeos=(1.8,),
               claves=[(0.15, {}), (0.6, {"pose": acusa, "expresion": "furia"}), (1.5, {}), (1.9, {"pose": acusa.con(cabeza_ladeo=8), "expresion": "desprecio"})])
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(bu, Encuadre(500, 1640, 1.6), transforma("translate", [0, .45], ["0 90", "0 0"], dur, LLEGA))],
                 atmosfera=atm.brillo(uid + "g", 512, 1500, 700, 600, VERDE, .28) + atm.polvo(6, 26, VERDE, 250, 1300, .7),
                 rotulos=[rotulo("BURROWS", 300, 104, caja="#5a6a3a", t=.35)], vineta=0.65, foco=(500, 700), t_foto=1.6)


def S007():
    """General: Burrows se alza sobre el estrado; abajo, Corvo encadenado entre rejas."""
    uid, dur = "S007", DUR["S007"]
    fondo, medio = salon(uid, 900, "#3a2a3a", "#6a1c28")
    estandarte = ""
    for x in (300, 724):
        estandarte += anim("translate", [0, .5 if x < 500 else .7], ["0 -500", "0 0"], dur,
                           p_(f"M {x - 62} 180 H {x + 62} V 600 L {x} 540 L {x - 62} 600 Z", "#8a2230", 8)
                           + f'<circle cx="{x}" cy="340" r="36" fill="{ORO}" stroke="{TINTA}" stroke-width="7"/>'
                           + p_(f"M {x - 16} 352 V 326 L {x} 340 L {x + 16} 326 V 352 Z", "#3a1a20", 4))
    tarima = r(250, 900, 524, 70, "#8a6a4a", 8) + r(200, 966, 624, 66, "#6a4a36", 8)
    trono = p_("M 396 900 V 520 Q 512 400 628 520 V 900 Z", "#c89a3a", 9) + p_("M 424 900 V 540 Q 512 454 600 540 V 900 Z", "#7a1c2a", 6)
    arriba = DE_PIE.con(brazo_a=((76, 20), (128, 30)), brazo_b=((76, 20), (128, 30)), mano_a="abierta", mano_b="abierta", cabeza_baja=4)
    bu = Actor(BURROWS, DE_PIE, Vista(giro=0), "desprecio", (0, .4), borde="#ffcf7a", luz=1, parpadeos=(1.9,),
               claves=[(0.5, {}), (1.1, {"pose": arriba, "expresion": "feliz"})])
    reja = "".join(p_(f"M {x} 1010 V 1600", borde=30) + p_(f"M {x} 1010 V 1600", borde=15, color="#6a6a7a") for x in range(40, 1060, 138))
    reja += p_("M -40 1030 H 1070", borde=36) + p_("M -40 1030 H 1070", borde=19, color="#6a6a7a")
    corvo = figura(CORVO_PRESO, DE_PIE.con(cabeza_baja=16, brazo_a=((20, 40), (-40, 70)), brazo_b=((20, 40), (-40, 70)), mano_a="puno", mano_b="puno"),
                   385, 1760, 1.08, uid + "c", 20, "dolor", 1)
    preso = anim("translate", [0, .2, .9], ["0 200", "0 200", "0 0"], dur, corvo + anim("translate", [0, .4, .65], ["0 -700", "0 -700", "0 0"], dur, reja, ARRANCA))
    return Plano(uid, dur, esc.Capas(fondo, medio + estandarte + trono + tarima, ""), actores=[(bu, Encuadre(512, 912, .72))], delante=preso,
                 atmosfera=atm.polvo(7, 30, "#ffd890", 250, 1100, .8) + destello(.65, "#ffffff", .35, .3),
                 rotulos=[rotulo("LORD REGENTE", 300, 82, caja="#c8303c", t=1.1)], vineta=0.6, foco=(512, 700), t_foto=1.9)


def prision(uid, hz=1040):
    fondo = esc.ladrillos(uid, X0, -200, ANCHO, hz + 200, "#4a4a58", "#24242e", 1.3)
    fondo += (p_("M 150 300 h 130 v 150 h -130 Z", "#243456", 12) + p_("M 184 300 v 150 M 216 300 v 150 M 248 300 v 150", borde=10)
              + f'<path d="M 150 450 L 0 {hz} H 330 L 280 450 Z" fill="#9ab8e0" opacity="0.16"/>')
    medio = r(X0, hz, ANCHO, H, "#34323e", 8) + "".join(p_(f"M {x} {hz} L {512 + (x - 512) * 2} {H + 100}", borde=4, color="#22202a") for x in range(-60, 1100, 150))
    return fondo, medio


def S008():
    """Picado suave: la reja se abre y Corvo corre hacia los rebeldes que lo esperan con la llave."""
    uid, dur = "S008", DUR["S008"]
    fondo, medio = prision(uid, 900)
    salida = (p_("M 560 900 V 450 Q 730 280 900 450 V 900 Z", "#f0c878", 16) + atm.brillo(uid + "s", 730, 640, 330, 380, "#ffd890", .8))
    alm = figura(ALMIRANTE, DE_PIE.con(brazo_a=((40, 40), (60, 70)), mano_a="sujeta"), 690, 935, .6, uid + "al", -18, "determinacion", 1)
    nob = figura(NOBLE, DE_PIE.con(brazo_b=((60, 30), (130, 30)), mano_b="abierta"), 830, 925, .57, uid + "no", -24, "neutral", 1, fase=.8)
    llave = en(622, 700, f'<g>{ciclo("rotate", ["-24", "24", "-24"], 1.1)}<circle cx="0" cy="20" r="20" fill="none" stroke="{TINTA}" stroke-width="18"/>'
                         f'<circle cx="0" cy="20" r="20" fill="none" stroke="{ORO}" stroke-width="9"/>{p_("M 0 40 V 100 H 22 M 0 80 H 18", borde=18)}{p_("M 0 40 V 100 H 22 M 0 80 H 18", borde=9, color=ORO)}</g>')
    corre = POSES["correr"]
    paso = corre.espejo()
    claves = [(0.6, {})]
    t, i = 0.6, 0
    while t < 2.8:
        t += .34
        claves.append((t, {"pose": paso if i % 2 == 0 else corre}))
        i += 1
    corvo = Actor(CORVO_PRESO, corre, Vista(giro=58, picado=10), "determinacion", borde="#ffd890", luz=1, parpadeos=(), claves=claves)
    mueve = transforma("translate", [0, .5, 3.4], ["-60 0", "-60 0", "200 -60"], dur, SUAVE)
    puerta = "".join(p_(f"M {x} 380 V 1180", borde=28) + p_(f"M {x} 380 V 1180", borde=14, color="#7a7a8a") for x in (14, 74, 134, 194, 254))
    puerta += p_("M 0 430 H 268 M 0 790 H 268 M 0 1130 H 268", borde=30) + p_("M 0 430 H 268 M 0 790 H 268 M 0 1130 H 268", borde=15, color="#7a7a8a")
    reja = en(92, 0, anim("scale", [0, .1, .65], ["1 1", "1 1", "0.3 1"], dur, puerta, SUAVE))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=salida + sombra(690, 938, 80) + sombra(830, 930, 80) + alm + nob + llave,
                 actores=[(ligero(corvo), Encuadre(400, 1225, .84), mueve)], delante=reja,
                 atmosfera=atm.polvo(8, 34, "#ffd890", 300, 1200, .8), vineta=0.65, foco=(600, 760), t_foto=2.2)


def S009():
    """Contrapicado en el Vacío: el Forastero flota, con los brazos cruzados atrás; Corvo lo mira desde abajo."""
    uid, dur = "S009", DUR["S009"]
    fondo, medio, roca = vacio(uid)
    pose = DE_PIE.con(brazo_a=((20, -30), (-20, -10)), brazo_b=((20, -30), (-20, -10)), pierna_b=((8, 14), (4, -30)), cabeza_baja=10)
    fo = Actor(FORASTERO, pose, Vista(giro=10, picado=-8), "neutral", (0, .5), borde="#8fd8ff", luz=1, parpadeos=(),
               claves=[(0.9, {}), (1.6, {"pose": pose.con(cabeza_ladeo=12, cabeza_giro=-10), "mirada": (-.5, .7)}), (2.4, {}),
                       (2.9, {"expresion": "desprecio", "pose": pose.con(cabeza_ladeo=10)})])
    flota = ('<animateTransform attributeName="transform" type="translate" dur="2.8s" repeatCount="indefinite" calcMode="spline" '
             'keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0 0;0 -28;0 0"/>')
    cuerpo = aparece(suelto(uid, 0, fo, Encuadre(560, 1100, .96), dur), .35, .5)
    abajo = figura(CORVO_PRESO, DE_PIE.con(cabeza_baja=-16), 170, 1580, 1.0, uid + "c", 142, "sorpresa", 1)
    jirones = humo_negro(uid, 560, 620, .15, 2.2, 19)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=jirones, actores=[(f"<g>{flota}{cuerpo}</g>", None)],
                 delante=roca(170, 1420, 2.2, "#14142a", .2, 3.0) + abajo,
                 atmosfera=atm.polvo(9, 44, "#bfe8ff", 250, 1350, .9),
                 rotulos=[rotulo("EL FORASTERO", 300, 82, caja="#2a4a7a", t=1.0)], vineta=0.6, foco=(560, 620), t_foto=2.4)


def S010():
    """Detalle: el dorso de la mano izquierda; la marca se dibuja a fuego azul."""
    uid, dur = "S010", DUR["S010"]
    fondo, medio, _ = vacio(uid, 21)
    manga = p_("M 330 1600 L 396 1100 H 648 L 760 1600 Z", CORVO.color, 12) + r(384, 1070, 276, 80, "#6b4a30", 10, 18) + r(486, 1080, 72, 60, METAL, 8, 8)
    # dorso de la mano izquierda: el pulgar queda a la derecha
    piel = CORVO.piel
    dedos = "".join(f'<path d="M {x} 780 L {x2} {y2}" fill="none" stroke="{TINTA}" stroke-width="{g + 22}" stroke-linecap="round"/>'
                    for x, x2, y2, g in ((396, 344, 530, 70), (466, 446, 420, 76), (550, 552, 398, 78), (626, 660, 450, 74)))
    dedos += f'<path d="M 630 960 Q 740 900 776 760" fill="none" stroke="{TINTA}" stroke-width="116" stroke-linecap="round"/>'
    palma = "M 362 760 Q 420 700 520 716 Q 640 712 670 780 Q 700 920 640 1090 H 404 Q 350 940 362 760 Z"
    mano = dedos + p_(palma, piel, 22) + "".join(
        f'<path d="M {x} 780 L {x2} {y2}" fill="none" stroke="{piel}" stroke-width="{g}" stroke-linecap="round"/>'
        for x, x2, y2, g in ((396, 344, 530, 70), (466, 446, 420, 76), (550, 552, 398, 78), (626, 660, 450, 74)))
    mano += (f'<path d="M 630 960 Q 740 900 776 760" fill="none" stroke="{piel}" stroke-width="94" stroke-linecap="round"/>'
             + p_(palma, piel) + p_("M 410 740 q 24 -16 48 0 M 496 724 q 26 -16 52 0 M 588 736 q 22 -14 44 4 M 352 610 l 44 -10 M 420 540 l 50 -6 M 528 524 l 50 0 M 620 566 l 48 10",
                                    borde=8, color=oscuro(piel, .35)))
    d = ("M 512 800 L 580 884 L 512 980 L 444 884 Z M 402 846 L 622 930 M 512 752 L 512 1032 "
         "M 452 800 Q 512 850 572 800 M 462 990 L 512 956 L 562 990")
    trazo = "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{g}" stroke-linecap="round" stroke-linejoin="round" '
                    f'stroke-dasharray="1800" stroke-dashoffset="1800"><animate attributeName="stroke-dashoffset" begin="0.45s" dur="1.5s" fill="freeze" '
                    f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1800;0"/></path>' for c, g in (("#0b5a8a", 30), ("#4ac8f0", 18), ("#f0feff", 7)))
    luz = aparece(atm.brillo(uid + "m", 512, 884, 380, 380, ACEITE, .85), .5, 1.4)
    # el dedo del Forastero que toca y se retira
    dedo = p_("M 1100 700 L 900 760", borde=190) + p_("M 1100 700 L 900 760", borde=168, color=FORASTERO.color) + mano_grande(880, 768, 3.2, FORASTERO.piel, 162, forma="senala")
    dedo = anim("translate", [0, .45, 1.4, 2.1], ["200 -80", "-80 70", "-80 70", "300 -130"], dur, dedo, SUAVE)
    onda = (f'<circle cx="512" cy="884" r="40" fill="none" stroke="#c8f6ff" stroke-width="16" opacity="0">'
            f'<animate attributeName="r" begin="1.95s" dur="0.8s" fill="freeze" values="40;620"/>'
            f'<animate attributeName="opacity" begin="1.95s" dur="0.8s" fill="freeze" values="0.9;0"/></circle>')
    todo = zoom(manga + mano + luz + trazo, 512, 860, [0, 1.9, 2.15, dur], [1.0, 1.04, 1.12, 1.16], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), delante=todo + dedo + onda + aparece(chispas(10, 512, 800, 340, 400, 22), 1.6),
                 atmosfera=atm.polvo(10, 30, "#bfe8ff", 250, 1300, .9) + destello(1.95, "#d8f8ff", .6, .4), vineta=0.6, foco=(512, 884), t_foto=2.7)


def S011():
    """Primerísimo: la máscara de metal baja sobre la cara de Corvo y las lentes se encienden."""
    uid, dur = "S011", DUR["S011"]
    fondo, _ = dunwall(uid, 1200, False, 11, True)
    corvo = Actor(CORVO, DE_PIE.con(cabeza_baja=6), Vista(giro=10), "determinacion", (0, 0), borde=ACEITE, luz=1, parpadeos=(), respira=False,
                  claves=[(0.2, {}), (0.7, {"expresion": "furia"})])
    enc = Encuadre(500, 2090, 2.0)
    x, y, s = cab(corvo, enc)
    psi = math.radians(10)
    mask = en(x, y + 6.0 * s * .9, escribir([mascara_nodo(psi, 7 / s * 1.2)]), s)
    baja = anim("translate", [0, .3, .95], ["0 -820", "0 -700", "0 0"], dur, mask, ARRANCA)
    lentes = "".join(atm.brillo(uid + f"l{l}", x + cara._proy(l * .46, psi, 82)[0] * s, y + 1 * s, 130, 130, "#ffd45a", .9) for l in (-1, 1))
    cuerpo = zoom(suelto(uid, 0, corvo, enc, dur) + baja + aparece(lentes, 1.15, .25, .8), x, y, [0, .95, 1.1, dur], [1.0, 1.0, 1.07, 1.1], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(cuerpo, None)],
                 atmosfera=atm.lluvia(11, 70, op=.3) + destello(.95, "#fff0c0", .5, .3), vineta=0.65, foco=(x, y), camara=0, t_foto=2.0)


def S012():
    """Picado sobre los tejados: Corvo ve a los tres conspiradores a través del muro y caen uno a uno."""
    uid, dur = "S012", DUR["S012"]
    fondo, _ = dunwall(uid, 700, False, 13, True)
    muro = esc.ladrillos(uid, 70, 470, 884, 440, "#3a3048", "#1c1828", 1.1) + r(50, 440, 924, 46, "#2a2438", 8) + r(70, 470, 884, 440, "none", 8)
    medio = muro
    for i, (x, p, expr) in enumerate(((240, NOBLE, "sorpresa"), (512, BURROWS, "miedo"), (784, ALMIRANTE.con(nombre="guardia", accesorios=(), barba="", color="#5a2a30", pelo=("rapado", "#3a2a22")), "miedo"))):
        fig = figura(p, DE_PIE, x, 1006, .62, uid + f"c{i}", -12 + i * 12, expr, 1)
        rayosx = (f'<filter id="{uid}x{i}" filterUnits="userSpaceOnUse" x="-600" y="-900" width="2200" height="2600" color-interpolation-filters="sRGB">'
                  f'<feColorMatrix type="matrix" values="0.45 0.3 0.1 0 0.45  0.35 0.3 0.1 0 0.28  0.1 0.1 0.1 0 0.02  0 0 0 1 0"/></filter>'
                  f'<g filter="url(#{uid}x{i})">{fig}</g>')
        t = .7 + i * .55
        marco = atm.brillo(uid + f"b{i}", x, 700, 150, 250, "#ffc040", .55) + rayosx
        medio += aparece(se_va(marco, t + .1, .3), .05 + i * .1, .25)
        medio += humo_negro(uid, x, 710, t, .9, 60 + i)
        aspa = "M -70 -90 L 70 90 M 70 -90 L -70 90"
        medio += aparece(en(x, 690, p_(aspa, borde=40) + p_(aspa, borde=22, color="#e8404a")), t + .25, .12)
    tejado = p_(f"M -140 1130 L 330 1010 L 760 1100 L 1180 990 V 1700 H -140 Z", "#1a1626", 10)
    tejado += "".join(p_(f"M {x} {1060 + (x % 3) * 20} l -60 560", borde=6, color="#3a3450") for x in range(0, 1200, 90))
    agacha = DE_PIE.con(pierna_a=((28, 84), (8, -20)), pierna_b=((14, 10), (4, -92)), torso=26, brazo_a=((20, 40), (6, 66)), brazo_b=((60, 30), (96, 50)),
                        mano_b="puno", cabeza_baja=-6, cabeza_giro=-42)
    corvo = Actor(CORVO_MASCARA, agacha, Vista(giro=122, picado=12), "determinacion", borde=ACEITE, luz=1, parpadeos=(),
                  claves=[(0.5, {}), (0.8, {"pose": agacha.con(cabeza_giro=-78)}), (1.4, {"pose": agacha}), (1.9, {"pose": agacha.con(cabeza_giro=-10)})])
    enc = Encuadre(250, 1330, .9)
    hx, hy, hs = cab(corvo, enc)
    ojos = aparece(atm.brillo(uid + "o", hx + 66 * hs, hy, 50, 40, "#ffd45a", .8), .1)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=tejado, actores=[(corvo, enc)], delante=ojos,
                 atmosfera=atm.niebla(uid, 12, 1020, "#7a86b0", .3, 5) + atm.lluvia(12, 60, op=.25), vineta=0.6, foco=(512, 700), t_foto=1.55)


def S013():
    """General: Corvo trae a Emily de la mano hasta el pub de los rebeldes, junto al río."""
    uid, dur = "S013", DUR["S013"]
    hz = 940
    fondo, _ = dunwall(uid, hz - 160, False, 17, True)
    medio = agua(uid, hz - 160, "#3a5068", "#141c30", "#ffd890")
    medio += p_(f"M -140 {hz} H 1164 V {H + 200} H -140 Z", "#3a3038", 8) + adoquines(hz, "#54485a")
    pubf = (r(560, 450, 400, 500, "#5a3a34", 9) + p_("M 530 460 L 760 290 L 990 460 Z", "#34242c", 9)
            + r(586, 500, 350, 86, "#2a1c20", 7, 10)
            + f'<text x="761" y="562" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="52" fill="{ORO}">HOUND PITS</text>'
            + atm.brillo(uid + "p", 720, 800, 300, 300, "#ffb850", .75) + r(650, 680, 140, 270, "#ffd078", 9, 8)
            + r(830, 660, 90, 130, "#ffd078", 8, 6) + p_("M 875 660 V 790 M 830 725 H 920", borde=8))
    medio += pubf + farol(uid, 88, 990, 420)
    anda = POSES["caminar"]
    otro = anda.espejo()

    def pasos(a, b, per):
        cl, t, i = [], 0.0, 0
        while t < dur - .9:
            t += per * 1.3
            cl.append((t, {"pose": b if i % 2 == 0 else a}))
            i += 1
        return cl

    pc, pc2 = anda.con(brazo_b=((24, 6), (20, 12)), mano_b="sujeta"), otro.con(brazo_b=((24, 6), (20, 12)), mano_b="sujeta")
    pe, pe2 = anda.con(brazo_a=((40, 4), (60, 10)), mano_a="sujeta", cabeza_ladeo=-6), otro.con(brazo_a=((40, 4), (60, 10)), mano_a="sujeta", cabeza_ladeo=-2)
    corvo = Actor(CORVO, pc, Vista(giro=40), "neutral", borde="#ffc870", luz=1, claves=pasos(pc, pc2, .46), parpadeos=(1.7,))
    emily = Actor(EMILY, pe, Vista(giro=28), "feliz", (-.5, -.6), borde="#ffc870", luz=1, claves=pasos(pe, pe2, .36), parpadeos=(2.5,))
    mueve = transforma("translate", [0, dur - .6], ["-20 0", "140 0"], dur, SUAVE)
    ec, ee = Encuadre(240, 1225, .82), Encuadre(440, 1225, .56)
    par = sombra(240, 1228, 120) + sombra(440, 1228, 80) + suelto(uid, 0, ligero(corvo), ec, dur) + suelto(uid, 1, ligero(emily), ee, dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(f"<g>{mueve}{par}</g>", None)],
                 delante=marea(13, 4, 1290, 1420, -1, (2.6, 3.4), (.8, 1.1)),
                 atmosfera=atm.niebla(uid, 13, 990, "#8a96b8", .3, 5), vineta=0.6, foco=(600, 760), t_foto=2.3)


def S014():
    """Primer plano: Corvo bebe, la copa cae y todo se vuelve verde; detrás, los rebeldes sonríen."""
    uid, dur = "S014", DUR["S014"]
    fondo, medio = pub(uid, 1000)
    alm = Actor(ALMIRANTE, DE_PIE.con(brazo_a=((18, 20), (-50, 80)), brazo_b=((18, 20), (-50, 80))), Vista(giro=20), "neutral", (.6, .4), luz=1,
                borde="#ffc060", parpadeos=(), claves=[(1.3, {}), (1.9, {"expresion": "desprecio"})])
    nob = Actor(NOBLE, COPA_ALZA, Vista(giro=-24), "neutral", (-.6, .4), luz=-1, borde="#ffc060", parpadeos=(), fase=1.0,
                claves=[(1.5, {}), (2.1, {"expresion": "feliz"})])
    traga = COPA_ALZA.con(cabeza_baja=-10, brazo_a=((32, 56), (-158, 36)))
    mareo = DE_PIE.con(mano_b="relajada", brazo_a=((40, 20), (30, 40)), mano_a="abierta", cabeza_ladeo=17, cabeza_baja=14, torso=8)
    corvo = Actor(CORVO, COPA_ALZA, Vista(giro=8), "neutral", (0, 0), borde="#ffc060", luz=1, parpadeos=(),
                  claves=[(0.1, {}), (0.6, {"pose": traga, "expresion": replace_ojos(.95)}), (1.0, {}),
                          (1.5, {"pose": mareo, "expresion": "dolor", "mirada": (-.7, -.5)}), (2.3, {}),
                          (3.0, {"pose": mareo.con(cabeza_ladeo=-18, cabeza_baja=22), "expresion": replace_ojos(.8), "mirada": (.6, .4)})])
    enc = Encuadre(430, 1810, 1.52)
    manos_ = [enc.punto(corvo.esqueleto({"pose": q, "expresion": "neutral", "mirada": (0, 0)}).marca("mano_a")) for q in (COPA_ALZA, traga)]
    (ax, ay), (bx, by) = ((x + 12, y - 30) for x, y in manos_)
    tiempos = [0, .1, .6, 1.0, 1.25, 2.0]
    puntos = [(ax, ay), (ax, ay), (bx, by), (bx, by), (ax - 20, ay + 20), (max(250, ax - 20), 1200)]
    cae = anim("translate", tiempos, [f"{f(x)} {f(y)}" for x, y in puntos], dur,
               anim("rotate", tiempos, ["0", "0", "32", "32", "-20", "-130"], dur, copa(0, 0, 1.6), SUAVE), SUAVE)
    derrame = aparece("".join(f'<circle cx="{190 + i * 34}" cy="{1190 - (i % 3) * 40}" r="{18 - i * 2}" fill="#8a2038" stroke="{TINTA}" stroke-width="4"/>' for i in range(6)), 1.45, .2)
    veneno = aparece(r(0, 0, W, H, "#4a9a2a", op=.2) + atm.brillo(uid + "v", 430, 900, 640, 760, VERDE, .35), 1.2, .9)
    ondas = "".join(f'<ellipse cx="460" cy="840" rx="300" ry="340" fill="none" stroke="{VERDE}" stroke-width="10" opacity="0">'
                    f'<animate attributeName="rx" begin="{f(1.3 + i * .6)}s" dur="1.6s" repeatCount="indefinite" values="260;700"/>'
                    f'<animate attributeName="ry" begin="{f(1.3 + i * .6)}s" dur="1.6s" repeatCount="indefinite" values="300;800"/>'
                    f'<animate attributeName="opacity" begin="{f(1.3 + i * .6)}s" dur="1.6s" repeatCount="indefinite" values="0.6;0"/></ellipse>' for i in range(3))
    primero = suelto(uid, 0, corvo, enc, dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(alm, Encuadre(770, 1210, .86)), (nob, Encuadre(170, 1190, .82)), (primero, None)],
                 delante=cae + derrame, atmosfera=veneno + ondas,
                 rotulos=[rotulo("TRAICIÓN", 320, 108, caja="#5a8a2a", t=1.6)], vineta=0.65, foco=(430, 800), t_foto=2.7)


def replace_ojos(parpado):
    from dataclasses import replace
    return replace(cara.EXPRESIONES["neutral"], parpado=parpado, boca_ancho=22)


def S015():
    """Contrapicado: Emily en el trono, atada a los hilos que mueven los rebeldes desde arriba."""
    uid, dur = "S015", DUR["S015"]
    fondo = (r(X0, -200, ANCHO, H + 400, "#241a30") + atm.brillo(uid + "c", 512, 920, 560, 620, "#ffd890", .6)
             + "".join(p_(f"M {x} -200 q 60 700 0 {H + 300}", borde=90, color="#5a1c2c") for x in (-30, 1056))
             )
    trono = (p_("M 320 1190 V 640 Q 512 460 704 640 V 1190 Z", "#c89a3a", 10) + p_("M 356 1190 V 670 Q 512 530 668 670 V 1190 Z", "#7a1c2a", 7)
             + r(272, 1050, 480, 76, "#a87a2a", 9, 20) + r(230, 1190, 564, 70, "#5a3a2a", 9) + r(150, 1256, 724, 400, "#3a2620", 9))
    emily = Actor(EMILY, DE_PIE, Vista(giro=0, picado=-6), "miedo", (0, -.6), borde="#ffd890", luz=1, parpadeos=(1.9,))
    arriba = DE_PIE.con(brazo_a=((44, 24), (122, 40)), brazo_b=((12, 20), (30, 60)), mano_a="abierta")
    abajo = DE_PIE.con(brazo_a=((12, 20), (30, 60)), brazo_b=((44, 24), (122, 40)), mano_b="abierta")
    claves, t, i = [], 0.0, 0
    while t < dur - .5:
        t += .6
        claves.append((t, {"pose": arriba if i % 2 else abajo}))
        i += 1
    emily.claves, emily.pose = claves, abajo
    enc = Encuadre(512, 1160, .84)
    ex, ey = 512, 1160
    hilos = ""
    for dx, dy, hx, hy, fase in ((-95, -330, 250, 600, 0), (95, -330, 774, 600, .6), (-40, -640, 320, 580, .3), (40, -640, 704, 580, .9)):
        x0, y0 = ex + dx, ey + dy * .84
        d1, d2 = f"M {hx} {hy} Q {(hx + x0) / 2} {(hy + y0) / 2 + 36} {x0} {y0}", f"M {hx} {hy} Q {(hx + x0) / 2} {(hy + y0) / 2 - 10} {x0} {y0}"
        for col, g in ((TINTA, 9), ("#f4ecd8", 4)):
            hilos += (f'<path d="{d1}" fill="none" stroke="{col}" stroke-width="{g}" stroke-linecap="round">'
                      f'<animate attributeName="d" dur="1.2s" begin="{f(-fase)}s" repeatCount="indefinite" values="{d1};{d2};{d1}"/></path>')
    titeres = ""
    for i, (p, x, giro, t) in enumerate(((ALMIRANTE, 200, 26, .05), (NOBLE, 824, -26, .3))):
        busto = figura(p, DE_PIE.con(brazo_a=((40, 40), (30, 90)), brazo_b=((40, 40), (30, 90)), mano_a="sujeta", mano_b="sujeta", cabeza_baja=16, torso=10),
                       x, 950, .72, uid + f"t{i}", giro, "desprecio", 1 if i else -1, (0, .7), fase=i)
        cruz = p_(f"M {x - 90} 590 H {x + 130} M {x + 20} 540 V 640" if i == 0 else f"M {x - 130} 590 H {x + 90} M {x - 20} 540 V 640", borde=34) + \
            p_(f"M {x - 90} 590 H {x + 130} M {x + 20} 540 V 640" if i == 0 else f"M {x - 130} 590 H {x + 90} M {x - 20} 540 V 640", borde=18, color="#9a6638")
        clip = f'<clipPath id="{uid}k{i}"><rect x="-200" y="-400" width="1500" height="1130"/></clipPath><g clip-path="url(#{uid}k{i})">{busto}</g>'
        titeres += anim("translate", [0, t, t + .6], ["0 -500", "0 -500", "0 0"], dur, f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 1.2, i * .6)}{clip}{cruz}</g>')
    return Plano(uid, dur, esc.Capas(fondo, trono, ""), actores=[(emily, enc)], delante=titeres + hilos,
                 atmosfera=atm.polvo(15, 34, "#ffd890", 250, 1300, .8), vineta=0.6, foco=(512, 800), t_foto=2.3)


def S016():
    """Picado: amanecer con niebla; Corvo se incorpora en la barca mientras el barquero rema."""
    uid, dur = "S016", DUR["S016"]
    fondo = cielo(uid, 620, [(0, "#3a4a68"), (0.6, "#a8908a"), (1, "#f0cc98")]) + atm.brillo(uid + "s", 700, 590, 300, 220, "#ffe0a0", .9) \
        + casas(23, 624, 40, 150, "#5a5468", ancho=(60, 110), borde=3, vent=.2)
    medio = agua(uid, 620, "#8a9a98", "#1c3040", "#f4e0c0", 9, 80)
    detras = p_("M 80 960 Q 512 780 944 940 L 900 1040 Q 512 920 130 1060 Z", "#5a3a28", 10) + p_("M 130 966 Q 512 820 900 946", borde=14, color="#8a6238")
    casco = (p_("M 50 1000 Q 512 1130 980 960 Q 960 1180 800 1310 Q 512 1420 230 1320 Q 80 1180 50 1000 Z", "#7a4e30", 11)
             + p_("M 60 1024 Q 512 1150 972 984", borde=34, color="#a87a48") + p_("M 110 1140 Q 512 1280 920 1100 M 180 1250 Q 512 1370 830 1220", borde=9, color="#5a3820"))
    tumbado = SENTADO.con(torso=-52, cabeza_ladeo=10, brazo_a=((40, -20), (20, 10)), brazo_b=((40, -20), (20, 10)), cabeza_baja=10)
    sent = SENTADO.con(torso=2, brazo_a=((20, 20), (-20, 80)), brazo_b=((30, 40), (-60, 130)), mano_b="abierta", cabeza_ladeo=8, cabeza_baja=6)
    corvo = Actor(CORVO, tumbado, Vista(giro=24, picado=14), replace_ojos(1.0), (0, 0), borde="#ffd9a0", luz=1, parpadeos=(),
                  claves=[(0.6, {}), (1.1, {"expresion": "sorpresa", "mirada": (.8, -.2)}), (1.5, {}), (2.3, {"pose": sent, "expresion": "dolor"}),
                          (3.2, {}), (3.6, {"expresion": "sorpresa", "mirada": (.9, -.3)})])
    remo_a = DE_PIE.con(brazo_a=((12, 60), (-20, 80)), brazo_b=((16, 50), (-30, 70)), mano_a="puno", mano_b="puno", torso=18)
    remo_b = remo_a.con(torso=-4, brazo_a=((12, 30), (-30, 100)), brazo_b=((16, 20), (-40, 90)))
    cl, t, i = [], 0.0, 0
    while t < dur - .8:
        t += .8
        cl.append((t, {"pose": remo_b if i % 2 == 0 else remo_a}))
        i += 1
    bar = Actor(BARQUERO, remo_a, Vista(giro=-34, picado=10), "tristeza", (-.7, .3), borde="#ffd9a0", luz=-1, parpadeos=(2.0,), claves=cl)
    remo = f'<g>{ciclo("rotate", ["-7 700 930", "9 700 930", "-7 700 930"], 1.6)}{p_("M 600 850 L 1010 1180", borde=28)}{p_("M 600 850 L 1010 1180", borde=14, color="#a87a48")}{p_("M 970 1130 L 1070 1200 L 1040 1250 L 950 1175 Z", "#a87a48", 8)}</g>'
    bote = detras + suelto(uid, 0, ligero(bar), Encuadre(742, 1110, .76), dur) + suelto(uid, 1, ligero(corvo), Encuadre(340, 1240, .92), dur) + casco + remo
    mece = f'<g>{ciclo("rotate", ["-1.6 512 1100", "1.6 512 1100", "-1.6 512 1100"], 2.6)}{bote}</g>'
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(mece, None)],
                 delante=atm.niebla(uid, 161, 1320, "#e8dcd0", .45, 5),
                 atmosfera=atm.niebla(uid, 162, 660, "#f0e4d4", .6, 6), vineta=0.55, foco=(512, 900), t_foto=3.0)


def S017():
    """General de noche: el faro en la isla; Corvo llega y Emily corre a sus brazos."""
    uid, dur = "S017", DUR["S017"]
    fondo, medio = isla_noche(uid, 850)
    medio += roca_isla(600, 1070, 1.5) + faro_torre(uid, 700, 1035, 1.55)
    puerta = (r(668, 915, 66, 120, "#1a1420", 7, 26) + aparece(r(668, 915, 66, 120, "#ffd878", 7, 26)
              + atm.brillo(uid + "pu", 700, 975, 170, 170, "#ffd878", .8), .7, .35))
    corre = POSES["correr"].con(brazo_a=((60, 50), (90, 50)), brazo_b=((60, 50), (90, 50)), mano_a="abierta", mano_b="abierta", torso=10)
    cl, t, i = [(0.9, {})], 0.9, 0
    while t < 2.3:
        t += .25
        cl.append((t, {"pose": corre.espejo() if i % 2 == 0 else corre}))
        i += 1
    cl.append((2.8, {"pose": POSES["abrazo"].con(cabeza_baja=-10)}))
    emily = Actor(EMILY, corre, Vista(giro=-52), "feliz", borde="#ffd878", luz=1, claves=cl, parpadeos=())
    ee = transforma("translate", [0, .9, 2.6], ["250 -110", "250 -110", "0 0"], dur, SUAVE)
    ab = DE_PIE.con(brazo_a=((40, 52), (60, 50)), brazo_b=((40, 52), (60, 50)), mano_a="abierta", mano_b="abierta", torso=18, cabeza_baja=8,
                    pierna_a=((8, 30), (4, -40)), pierna_b=((8, -20), (4, -60)))
    corvo = Actor(CORVO_MASCARA, DE_PIE, Vista(giro=52), "neutral", borde=ACEITE, luz=-1, parpadeos=(),
                  claves=[(1.6, {}), (2.4, {"pose": ab})])
    llegada = humo_negro(uid, 270, 950, .15, 1.2, 77)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=puerta + sombra(280, 1205, 130) + sombra(520, 1205, 90),
                 actores=[(aparece(suelto(uid, 0, ligero(corvo), Encuadre(290, 1215, .9), dur), .3, .2), None),
                          (aparece(suelto(uid, 1, ligero(emily), Encuadre(540, 1215, .63), dur), .8, .25), None, ee)],
                 delante=llegada + roca_isla(140, 1400, 1.5) + roca_isla(940, 1430, 1.2),
                 atmosfera=atm.niebla(uid, 17, 1150, "#6a80b0", .3, 5), vineta=0.55, foco=(600, 800), t_foto=3.2)


def S018():
    """Medio: la corona baja sobre Emily; Corvo, detrás, vela por ella junto al faro."""
    uid, dur = "S018", DUR["S018"]
    fondo, medio = isla_noche(uid, 900)
    fondo += atm.brillo(uid + "am", 512, 900, 700, 380, "#ffb870", .7)
    medio += roca_isla(870, 930, .6) + faro_torre(uid, 880, 915, .8, 4.0)
    medio += p_("M -140 1180 Q 512 1090 1164 1180 V 1700 H -140 Z", "#242238", 9)
    corvo = Actor(CORVO, FIRME, Vista(giro=-8), "neutral", (-.2, .5), borde="#ffd9a0", luz=1, parpadeos=(1.3,), fase=.9,
                  claves=[(2.0, {}), (2.7, {"expresion": "feliz", "pose": FIRME.con(cabeza_baja=14, cabeza_ladeo=-6,
                                                                                brazo_b=((36, 46), (-6, 50)), mano_b="abierta")})])
    orgullo = DE_PIE.con(brazo_a=((12, 30), (-44, 80)), brazo_b=((12, 30), (-44, 80)), cabeza_baja=6)
    emily = Actor(EMILY, orgullo, Vista(giro=6), "neutral", (0, 0), borde="#ffd9a0", luz=1, parpadeos=(3.4,),
                  claves=[(1.3, {}), (1.9, {"expresion": "feliz", "pose": orgullo.con(cabeza_baja=-4)})])
    ec, ee = Encuadre(470, 1530, 1.38), Encuadre(540, 1590, 1.08)
    x, y, s = cab(emily, ee)
    corona = escribir([_accesorios_corona(s)])
    baja = anim("translate", [0, .2, 1.3], [f"{f(x)} {f(y - 330)}", f"{f(x)} {f(y - 300)}", f"{f(x)} {f(y)}"], dur, f'<g transform="scale({f(s)})">{corona}</g>', SUAVE)
    luz = atm.brillo(uid + "co", x, y - 130 * s, 180, 150, "#ffe890", .7)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(corvo, ec), (emily, ee)],
                 delante=aparece(luz, 1.25, .3) + baja + aparece(chispas(18, x, y - 130, 200, 130, 14, "#ffe890"), 1.3),
                 atmosfera=atm.polvo(18, 40, "#ffe0a0", 250, 1300, .9) + destello(1.3, "#fff0c0", .35, .4), vineta=0.55, foco=(520, 750), t_foto=3.2)


def _accesorios_corona(s):
    o = 7 / max(1, s)
    hijos = [_camino("M -58 -104 L -66 -172 L -32 -136 L 0 -188 L 32 -136 L 66 -172 L 58 -104 Q 0 -124 -58 -104 Z", "#f0c23b", o * 1.1)]
    for dx, dy, col in ((0, -136, "#d8303c"), (-36, -124, ACEITE), (36, -124, ACEITE)):
        hijos.append(N("circle", cx=dx, cy=dy, r=9, fill=col, stroke=TINTA, stroke_width=3))
    return G(*hijos)


def S019():
    """El secreto (Corvo se lleva el dedo a los labios) y el cierre: los rebeldes te ofrecen una copa."""
    uid, dur = "S019", DUR["S019"]
    t = 1.65
    # primera parte: el secreto
    f1, m1 = isla_noche(uid, 900)
    shh = DE_PIE.con(brazo_a=((0, 45), (-148, 10)), mano_a="senala", cabeza_baja=4)
    corvo = Actor(CORVO, DE_PIE, Vista(giro=10), "neutral", (0, 0), borde="#ffd9a0", luz=1, parpadeos=(),
                  claves=[(0.15, {}), (0.6, {"pose": shh, "expresion": cara.Expresion(ceja_int=-8, ceja_arco=10, parpado=0.25, boca_ancho=26, comisura_a=-9, comisura_b=-9)})])
    emily = figura(EMILY_REINA, DE_PIE.con(cabeza_ladeo=8), 790, 1390, .9, uid + "e", -16, "feliz", -1)
    uno = (f1 + m1 + faro_torre(uid, 150, 960, .9) + roca_isla(160, 990, .8) + emily
           + zoom(suelto(uid, 0, corvo, Encuadre(420, 1700, 1.55), dur), 420, 700, [0, t], [1.0, 1.06], dur, SUAVE))
    # segunda parte: los rebeldes
    f2, m2 = pub(uid + "p", 1000)
    ofrece = DE_PIE.con(brazo_a=((10, 70), (-14, 92)), mano_a="sujeta", cabeza_ladeo=6)
    alm = Actor(ALMIRANTE, DE_PIE.con(brazo_a=((20, 30), (-30, 100)), mano_a="sujeta"), Vista(giro=6), "feliz", (0, 0), borde="#ffc060", luz=1,
                parpadeos=(), claves=[(t + .1, {}), (t + .7, {"pose": ofrece}), (t + 1.6, {}), (t + 2.1, {"expresion": "desprecio", "pose": ofrece.con(cabeza_ladeo=-6)})])
    nob = figura(NOBLE, DE_PIE.con(brazo_a=((40, 20), (-40, 70)), brazo_b=((40, 20), (-40, 70)), cabeza_ladeo=-10), 800, 1330, 1.0, uid + "n", -24, "desprecio", -1, (-.7, 0))
    enc = Encuadre(410, 1680, 1.5)
    mx, my = enc.punto(alm.esqueleto({"pose": ofrece, "expresion": "feliz", "mirada": (0, 0)}).marca("mano_a"))
    vaso = aparece(anim("translate", [0, t + .1, t + .7], [f"{f(mx)} {f(my + 150)}", f"{f(mx)} {f(my + 150)}", f"{f(mx)} {f(my - 30)}"], dur,
                        atm.brillo(uid + "vv", 0, -40, 130, 130, VERDE, .8) + copa(0, 0, 1.7)), t + .1, .2)
    dos = f2 + m2 + nob + suelto(uid, 1, alm, enc, dur) + vaso
    return Plano(uid, dur, esc.Capas(""), delante=se_va(uno, t, .25) + aparece(dos, t, .25),
                 atmosfera=atm.polvo(19, 30, "#ffd890", 250, 1300, .8) + destello(t, "#2a6a1a", .5, .4),
                 rotulos=[se_va(rotulo("SU HIJA", 300, 92, caja="#3a5ab0", t=.5), t, .1), rotulo("¿TÚ CONFIARÍAS?", 300, 80, caja="#5a8a2a", t=t + .5)],
                 vineta=0.55, camara=0, t_foto=3.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ================================================================ hojas de reparto

HOJAS = ("corvo", "emperatriz", "emily", "burrows", "forastero", "rebeldes")


def hoja_personaje(nombre):
    suelo = 1270
    fondo = "#efe6d6"

    def una(p, x, s, uid, giro=8, expr="neutral", pose=DE_PIE):
        return sombra(x, suelo + 10, 170 * s, 0.2) + figura(p, pose, x, suelo, s, uid, giro, expr)

    if nombre == "corvo":
        cuerpo = (una(CORVO, 290, 1.02, "hco", 12, "determinacion", FIRME)
                  + una(CORVO_MASCARA, 730, 1.02, "hcm", -12, "neutral", FIRME.con(brazo_b=((40, 40), (60, 80)), mano_b="puno")))
    elif nombre == "emperatriz":
        cuerpo = una(EMPERATRIZ, 512, 1.22, "hje", 8, "feliz")
    elif nombre == "emily":
        cuerpo = una(EMILY, 512, 1.08, "hem", -10, "feliz")
    elif nombre == "burrows":
        cuerpo = una(BURROWS, 512, 1.28, "hbu", 12, "desprecio")
    elif nombre == "forastero":
        fondo = "#c4cede"
        cuerpo = una(FORASTERO, 512, 1.28, "hfo", -10, "neutral", DE_PIE.con(brazo_a=((20, -30), (-20, -10)), brazo_b=((20, -30), (-20, -10))))
    else:
        cuerpo = una(ALMIRANTE, 300, 1.05, "hal", 14, "determinacion", FIRME) + una(NOBLE, 730, 1.0, "hno", -14, "desprecio", COPA_ALZA) \
            + copa(*_mano(NOBLE, COPA_ALZA, -14, 730, suelo, 1.0), 1.1)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{fondo}"/>{cuerpo}</svg>')


def _mano(p, pose, giro, x, y, s):
    mx, my = rig.Esqueleto(p, pose, Vista(giro=giro)).marca("mano_a")
    return (x + mx * s, y + my * s - 22)


def aligerar(svg, decimales=1):
    """Los trazados con menos decimales: no se nota en pantalla y el fichero pesa mucho menos.

    De las animaciones solo se tocan los `values`: redondear `keyTimes` o `keySplines` rompería los tiempos.
    """
    def redondo(texto):
        return re.sub(r"-?\d+\.\d+", lambda n: f"{float(n.group()):.{decimales}f}", texto).replace(".0 ", " ")

    svg = re.sub(r' d="[^"]*"', lambda m: redondo(m.group()), svg)
    return re.sub(r'(attributeName="d"[^>]*? values=")([^"]*)', lambda m: m.group(1) + redondo(m.group(2)), svg)


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in HOJAS and a != "hoja"]
    if desconocidos:
        raise SystemExit(f"no conozco: {' '.join(desconocidos)}")
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for k in planos:
            plano = PLANOS[k]()
            svg = SALIDA / f"{k}.svg"
            texto = plano.svg()
            ligero_ = aligerar(texto)
            if len(ligero_) > 390_000:                # planos densos: sin decimales
                ligero_ = aligerar(texto, 0)
            svg.write_text(ligero_, encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{k}.png", plano.foto())
            print(k, "ok", svg.stat().st_size // 1024, "KB", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(hoja_personaje(k), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 0.5)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
