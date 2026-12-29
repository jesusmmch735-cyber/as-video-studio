"""
«Halo: el Jefe Maestro y Cortana»: 22 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/halo.py                    # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/halo.py S013 alien hoja    # algo suelto

Salida: data/ilustraciones/halo_la_historia_del_jefe_maestro/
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

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, suave, capsula, union,  # noqa: E402
                     escribir, transforma, ciclo, ciclo_attr, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "halo_la_historia_del_jefe_maestro"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-31" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r_ = esc._rect
p_ = esc._path
grad = esc._grad
Capas = esc.Capas

OLIVA = "#66752f"
OLIVA_OSC = "#465220"
ORO = "#f0a92b"
CIAN = "#7fe6ff"
MORADO = "#7d3fae"
PLASMA_AZUL = "#4fc3ff"
PLASMA_MORADO = "#c25cff"


# ================================================================ reparto

JEFE = Personaje("jefe", piel="#2c2f36", pelo=("calvo", "#2c2f36"), superior="mjolnir", color=OLIVA,
                 pantalon="#33383b", zapatos=OLIVA_OSC, mandibula="cuadrada", corpulencia=1.3,
                 accesorios=("casco_mj", "armadura"))
# el mismo hombre sin casco: rapado, muy pálido
JOHN = JEFE.con(nombre="john", piel="#ecd2bf", pelo=("rapado", "#5b4534"), ojos="#4f7fa6",
                accesorios=("armadura",))
NINO = Personaje("nino", piel="#f0c6a6", pelo=("rapado", "#6b4a32"), ojos="#4f7fa6", superior="camiseta",
                 color="#aeb6c2", pantalon="#6b7385", zapatos="#2b2f3d", mandibula="redonda",
                 corpulencia=0.82)
CADETE = NINO.con(nombre="cadete", ojos="#4a3326")
OFICIAL = Personaje("oficial", piel="#d9a989", pelo=("corto", "#8d8a86"), ojos="#3a3a3a", superior="militar",
                    color="#27324f", interior="#c9d0dc", pantalon="#1f2740", zapatos="#111322",
                    corpulencia=1.12, accesorios=("gorra_oficial",))
SOLDADO = Personaje("soldado", piel="#b98763", pelo=("rapado", "#2b1f18"), superior="militar",
                    color="#4a5a63", interior="#2c363c", pantalon="#37444b", zapatos="#1a1d22",
                    corpulencia=1.14, accesorios=("casco_tropa",))
CORTANA = Personaje("cortana", piel="#72cdf4", pelo=("bob", "#3f8fd4"), ojos="#e8fdff", superior="holo",
                    color="#62bdec", pantalon="#57b0e4", zapatos="#3f95d0", mandibula="fina",
                    corpulencia=0.82, accesorios=("pestanas", "circuitos"))
CORTANA_FRIA = CORTANA.con(nombre="cortana_fria", piel="#8fb0ff", pelo=("bob", "#4a55c8"),
                           color="#6f8cf5", pantalon="#6580e8", zapatos="#4c5cc4",
                           accesorios=("pestanas", "circuitos", "frios"))
ELITE = Personaje("elite", piel="#8a7263", pelo=("calvo", "#8a7263"), ojos="#ffd23f", superior="elite",
                  color=MORADO, pantalon="#4a2a63", zapatos="#3b2150", corpulencia=1.26,
                  accesorios=("elite", "armadura"))
GRUNT = Personaje("grunt", piel="#7c8a96", pelo=("calvo", "#7c8a96"), ojos="#ffd23f", superior="grunt",
                  color="#e8782c", pantalon="#4b5566", zapatos="#3a4050", corpulencia=1.2,
                  accesorios=("grunt",))


# el torso que va debajo de un casco suelto y grande
CUERPO = JEFE.con(nombre="cuerpo", accesorios=("sin_cabeza", "armadura"))


FRIA = replace(cara.EXPRESIONES["desprecio"], parpado=0.3, ceja_int=12, ceja_ext=-10, comisura_a=0,
               comisura_b=-14)
ROTA = replace(cara.EXPRESIONES["tristeza"], parpado=0.42, lagrima=0)
DOLOR_GLITCH = replace(cara.EXPRESIONES["dolor"], lagrima=0)


# ================================================================ rasgos que la librería no trae

cara._PELOS["bob"] = (20, -54, 54)
_cabeza_base = cara.cabeza
_accesorios_base = cara._accesorios
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna


def _interp(a, b, w):
    return [(x + (u - x) * w, y + (v - y) * w) for (x, y), (u, v) in zip(a, b)]


_YELMO_F = [(0, -134), (66, -122), (112, -80), (124, -22), (116, 46), (92, 98), (46, 128), (0, 134),
            (-46, 128), (-92, 98), (-116, 46), (-124, -22), (-112, -80), (-66, -122)]
_YELMO_P = [(-6, -134), (62, -120), (104, -78), (126, -26), (120, 36), (106, 86), (70, 116), (26, 120),
            (-24, 112), (-70, 100), (-106, 50), (-120, -12), (-108, -74), (-66, -120)]


def casco_nodo(psi, uid, o, color=OLIVA, visor=1.0, reflejo="", brillo_t=0.2):
    """El casco del Jefe Maestro en coordenadas de cabeza (radio ~100)."""
    s, c = math.sin(psi), math.cos(psi)
    w = abs(s) ** 1.4
    perfil = _YELMO_P if s >= 0 else [(-x, y) for x, y in [_YELMO_P[0]] + _YELMO_P[:0:-1]]
    sil = suave(_interp(_YELMO_F, perfil, w), tension=0.7)
    ver = 1 if c > -0.3 else 0
    cx = 82 * s
    k = 0.5 + 0.5 * max(0.0, c)

    def vis(pts, crece=1.0):
        return "M " + " L ".join(f"{f(cx + x * k * crece)} {f(y * crece - 6)}" for x, y in pts) + " Z"

    visor_pts = [(-96, -40), (-52, -58), (0, -50), (52, -58), (96, -40), (90, 4), (48, 40), (20, 30),
                 (0, 34), (-20, 30), (-48, 40), (-90, 4)]
    marco = vis([(x * 1.09, y * 1.14) for x, y in visor_pts])
    dv = vis(visor_pts)
    cid, vid, gid = f"{uid}yc", f"{uid}yv", f"{uid}yg"
    barrido = (f'<g transform="translate(-260 0)"><animateTransform attributeName="transform" type="translate" '
               f'begin="{f(brillo_t)}s" dur="2.6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.45;1" '
               f'keySplines="0.45 0 0.55 1;0 0 1 1" values="-200 0;240 0;240 0"/>'
               f'<path d="M -30 -80 L 8 -80 L -30 60 L -68 60 Z" fill="#fff8d8" opacity="0.75"/>'
               f'<path d="M 24 -80 L 36 -80 L -2 60 L -14 60 Z" fill="#fff8d8" opacity="0.6"/></g>')
    cresta = [(-30, -132), (30, -132), (38, -96), (20, -72), (-20, -72), (-38, -96)]
    lx = 40 * s
    boca = [(-58, 62), (-26, 52), (26, 52), (58, 62), (40, 108), (-40, 108)]
    orejas = []
    for lado in (-1, 1):
        a = lado * 1.62 + psi
        ox = 112 * math.sin(a)
        rx = 10 + 20 * abs(s)
        orejas.append(N("ellipse", cx=ox, cy=8, rx=rx, ry=36, fill=oscuro(color, 0.25), stroke=TINTA,
                        stroke_width=o, opacity=1 if math.cos(a) > -0.25 else 0))
        orejas.append(N("ellipse", cx=ox, cy=8, rx=rx * 0.4, ry=14, fill="#2a2e33",
                        opacity=1 if math.cos(a) > -0.25 else 0))
    return G(
        N("path", d=sil, fill=color, stroke=TINTA, stroke_width=o * 1.35, stroke_linejoin="round"),
        N("clipPath", [N("path", d=sil)], id=cid),
        G(N("path", d="M 40 -150 C 20 -60 90 40 30 150 L 200 150 L 200 -150 Z", fill=oscuro(color, 0.35),
            opacity=0.8),
          N("path", d="M -92 -76 C -70 -112 -40 -122 -20 -122", fill="none", stroke=claro(color, 0.32),
            stroke_width=o * 1.6, stroke_linecap="round"),
          clip_path=f"url(#{cid})"),
        N("path", d="M " + " L ".join(f"{f(x * (0.8 + 0.2 * k) + lx)} {f(y)}" for x, y in cresta) + " Z",
          fill=claro(color, 0.1), stroke=TINTA, stroke_width=o * 0.8, stroke_linejoin="round"),
        N("path", d=f"M {f(lx)} -126 L {f(lx)} -80", fill="none", stroke=TINTA, stroke_width=o * 0.6),
        N("path", d=marco, fill="#23262b", stroke=TINTA, stroke_width=o, stroke_linejoin="round", opacity=ver),
        N("path", d=f"M {f(-70 + 20 * s)} 106 Q {f(30 * s)} 132 {f(70 + 20 * s)} 106", fill="none",
          stroke=oscuro(color, 0.5), stroke_width=o),
        N("path", d="M " + " L ".join(f"{f(cx + x * k)} {f(y)}" for x, y in boca) + " Z",
          fill=oscuro(color, 0.18), stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round", opacity=ver),
        N("path", d=" ".join(f"M {f(cx + x * k)} 68 L {f(cx + x * 0.7 * k)} 96" for x in (-30, -10, 10, 30)),
          fill="none", stroke=TINTA, stroke_width=o * 0.8, stroke_linecap="round", opacity=ver),
        G(N("defs", extra=f'<linearGradient id="{gid}" x1="0" y1="0" x2="0.25" y2="1">'
                          f'<stop offset="0" stop-color="#fff0a8"/><stop offset="0.45" stop-color="#f3a626"/>'
                          f'<stop offset="1" stop-color="#8d430c"/></linearGradient>'),
          N("clipPath", [N("path", d=dv)], id=vid),
          N("path", d=dv, fill=f"url(#{gid})"),
          G(N("path", d=f"M {f(cx - 100 * k)} 10 Q {f(cx)} -14 {f(cx + 100 * k)} 14 L {f(cx + 100 * k)} 50 "
                        f"L {f(cx - 100 * k)} 50 Z", fill="#5d2a0a", opacity=0.45),
            G(extra=f'<g transform="translate({f(cx)} 0)">{reflejo}{barrido}</g>'),
            clip_path=f"url(#{vid})"),
          N("path", d=dv, fill="none", stroke=TINTA, stroke_width=o, stroke_linejoin="round"),
          opacity=ver * visor),
        *orejas)


def casco(x, y, s, uid, giro=0.0, ladeo=0.0, reflejo="", color=OLIVA, brillo_t=0.2):
    """El casco suelto, ya en el lienzo, con su cuello."""
    arbol = casco_nodo(math.radians(giro), uid, max(3.6, min(9.5, 3 + s * 1.2)) / s, color, 1.0, reflejo, brillo_t)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(ladeo)}) scale({f(s)})">{escribir([arbol])}</g>'


def _cabeza_elite(p, psi, e, uid, o):
    s, c = math.sin(psi), math.cos(psi)
    cx = 74 * s
    k = 0.6 + 0.4 * max(0.0, c)
    ver = 1 if c > -0.25 else 0
    abre = max(0.0, min(1.0, (e.boca_abajo + 4) / 30))

    def poli(pts, fill, borde=1.0, op=1, t=0.45):
        return N("path", d=suave([(x, y) for x, y in pts], tension=t), fill=fill, stroke=TINTA,
                 stroke_width=o * borde, stroke_linejoin="round", opacity=op)

    cresta = poli([(-24 - 40 * s, -136), (24 - 40 * s, -136), (64, -116), (104 + 12 * s, -40), (80, -52),
                   (44, -100), (-44, -100), (-80, -52), (-104 + 12 * s, -40), (-64, -116)], p.color, 1.2, 1, 0.25)
    craneo = poli([(0, -122), (60, -100), (86, -46), (74, 8), (46, 40), (0, 46), (-46, 40), (-74, 8),
                   (-86, -46), (-60, -100)], p.piel, 1.2)
    frente = poli([(-78 + 20 * s, -62), (-30 + 30 * s, -100), (30 + 30 * s, -100), (78 + 20 * s, -62),
                   (44 + 40 * s, -48), (cx, -36), (-44 + 40 * s, -48)], p.color, 0.9, 1, 0.3)
    garganta = poli([(cx - 40 * k, 18), (cx + 40 * k, 18), (cx + 26 * k, 66 + 30 * abre),
                     (cx - 26 * k, 66 + 30 * abre)], "#3d1220", 0.8, ver, 0.5)
    mandib = []
    for lado in (-1, 1):
        for alto, largo, abierto in ((14, 70, 66), (44, 96, 24)):
            x0 = cx + lado * (54 if alto < 40 else 24) * k
            x1 = x0 + lado * abierto * (0.4 + abre) * k
            y1 = alto + largo - 10 * abre
            mandib.append(N("path", d=f"M {f(x0 - 17 * k)} {alto - 6} Q {f(x1 + lado * 24 * k)} {f(y1 - 40)} "
                                      f"{f(x1 - lado * 8 * k)} {f(y1 + 6)} Q {f(x0 - lado * 2)} {f(y1 - 32)} "
                                      f"{f(x0 - lado * 22 * k)} {alto + 14} Z",
                            fill=p.piel, stroke=TINTA, stroke_width=o, stroke_linejoin="round", opacity=ver))
            mandib.append(N("path", d=f"M {f(x0 - lado * 12 * k)} {alto + 22} l {f(lado * 2)} 12 l {f(lado * 7)} -9 "
                                      f"M {f(x1 - lado * 6 * k)} {f(y1 - 26)} l {f(-lado * 9)} 7 l {f(lado * 9)} 6",
                            fill="#f4ecd8", stroke=TINTA, stroke_width=o * 0.5, opacity=ver))
    ojos = []
    for lado in (-1, 1):
        x, q, vis = cara._proy(lado * 0.5, psi, 70)
        ojos.append(N("path", d=f"M {f(x - 24 * q)} {-28 - lado * 8} L {f(x + 24 * q)} {-28 + lado * 8} "
                                f"Q {f(x)} 8 {f(x - 24 * q)} {-28 - lado * 8} Z",
                      fill=p.ojos, stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round", opacity=vis))
        ojos.append(N("ellipse", cx=x, cy=-19, rx=4 * q, ry=9, fill=TINTA, opacity=vis))
    return G(cresta, craneo, garganta, *mandib, frente, *ojos)


def _cabeza_grunt(p, psi, e, uid, o):
    s, c = math.sin(psi), math.cos(psi)
    cx = 70 * s
    ver = 1 if c > -0.25 else 0
    ojos = []
    for lado in (-1, 1):
        x, q, vis = cara._proy(lado * 0.52, psi, 76)
        ojos.append(N("ellipse", cx=x, cy=-22, rx=25 * q, ry=24, fill="#fbf8f0", stroke=TINTA,
                      stroke_width=o * 0.9, opacity=vis))
        ojos.append(N("circle", cx=x + 3 * s, cy=-20, r=9 * (0.6 + 0.4 * e.pupila), fill=p.ojos, stroke=TINTA,
                      stroke_width=o * 0.8, opacity=vis))
    return G(
        N("path", d=suave([(0, -108), (70, -86), (102, -20), (90, 52), (46, 92), (0, 100), (-46, 92),
                           (-90, 52), (-102, -20), (-70, -86)]), fill=p.piel, stroke=TINTA, stroke_width=o * 1.2),
        N("path", d=f"M {f(-58 + 30 * s)} -80 Q {f(30 * s)} -112 {f(58 + 30 * s)} -80", fill="none",
          stroke=claro(p.piel, 0.25), stroke_width=o * 1.4, stroke_linecap="round"),
        *ojos,
        N("path", d=f"M {f(cx - 54)} 16 Q {f(cx)} -2 {f(cx + 54)} 16 L {f(cx + 36)} 84 Q {f(cx)} 104 "
                    f"{f(cx - 36)} 84 Z", fill="#c9d2dc", stroke=TINTA, stroke_width=o, opacity=ver),
        N("path", d=" ".join(f"M {f(cx + x)} 40 L {f(cx + x)} 72" for x in (-20, 0, 20)), fill="none",
          stroke="#4b5566", stroke_width=o * 1.3, stroke_linecap="round", opacity=ver))


def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    ac = p.accesorios
    if "sin_cabeza" in ac:
        return G()
    if "casco_mj" in ac:
        return casco_nodo(psi, uid, o, p.color)
    if "elite" in ac:
        return _cabeza_elite(p, psi, cara.expresion(expr), uid, o)
    if "grunt" in ac:
        return _cabeza_grunt(p, psi, cara.expresion(expr), uid, o)
    return _cabeza_base(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)


def _pelo_detras(p, psi):
    if p.pelo[0] != "bob":
        return _pelo_detras_base(p, psi)
    color = p.pelo[1]
    s = math.sin(psi)
    pts = [(-108 - 6 * s, -40), (-64, -114), (16 - 10 * s, -128), (90, -94), (112 - 8 * s, -24),
           (118 - 30 * s, 50), (96 - 40 * s, 92), (44 - 40 * s, 62), (-44 - 30 * s, 64),
           (-98 - 30 * s, 94), (-120 - 20 * s, 48)]
    return N("path", d=suave(pts), fill=oscuro(color, 0.2), stroke=TINTA, stroke_width=7)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s = math.sin(psi)
    extra = []
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 24 * k
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -20 l {f(lado * 14 * k)} -8 M {f(xo)} -11 l "
                                     f"{f(lado * 14 * k)} -1", fill="none", stroke=TINTA, stroke_width=o * 0.9,
                           stroke_linecap="round", opacity=vis))
    if "circuitos" in ac:
        x, k, vis = cara._proy(0.62, psi, 92)
        extra.append(N("path", d=f"M {f(x + 14 * k)} 18 l {f(-12 * k)} 14 l 0 24 l {f(-10 * k)} 12",
                       fill="none", stroke="#eaffff", stroke_width=o * 0.8, stroke_linecap="round", opacity=vis))
        extra.append(N("circle", cx=x + 14 * k, cy=18, r=6, fill="#eaffff", opacity=vis))
    if "frios" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xi, xo = x - lado * 25 * k, x + lado * 28 * k
            d = f"M {f(xi)} 2 Q {f(x)} -20 {f(xo)} -16 Q {f(x + lado * 8 * k)} 14 {f(xi)} 2 Z"
            extra.append(N("ellipse", cx=x, cy=-5, rx=34 * k, ry=17, fill="#8ffcff", opacity=0.3 * vis,
                           extra=ciclo_attr("ry", [15, 24, 15], 1.3)))
            extra.append(N("path", d=d, fill="#dffcff", stroke=TINTA, stroke_width=o * 0.9,
                           stroke_linejoin="round", opacity=vis))
            extra.append(N("ellipse", cx=x, cy=-5, rx=4 * k, ry=9, fill="#2a3fd0", opacity=vis))
    if "gorra_oficial" in ac:
        extra.append(N("path", d="M -114 -58 L -126 -128 Q 0 -178 126 -128 L 114 -58 Z", fill="#1f2a48",
                       stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(-96 + 40 * s)} -62 Q {f(80 * s)} -26 {f(96 + 40 * s)} -62 "
                                 f"Q {f(80 * s)} -74 {f(-96 + 40 * s)} -62 Z", fill="#0f1426", stroke=TINTA,
                       stroke_width=o))
        extra.append(N("circle", cx=80 * s, cy=-100, r=16, fill="#e8c35a", stroke=TINTA, stroke_width=o))
    if "casco_tropa" in ac:
        extra.append(N("path", d="M -118 -28 C -128 -166 128 -166 118 -28 L 90 -56 Q 0 -74 -90 -56 Z",
                       fill="#55666f", stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
    return G(_accesorios_base(p, psi, o), *extra)


def _placa(esq, pts, color, o, borde=0.9):
    return rig._forma(esq, pts, color, o * borde / 0.7)


def _torso(esq, uid, o, luz):
    p = esq.p
    ac = p.accesorios
    base = _torso_base(esq, uid, o, luz)
    giro = esq.vista.giro
    if "armadura" in ac:
        col, cl = p.color, claro(p.color, 0.14)
        osc = oscuro(p.color, 0.22)
        if math.cos(math.radians(giro)) > -0.2:
            capas = [
                base,
                _placa(esq, [(180, -0.86), (186, -0.3), (168, 0), (186, 0.3), (180, 0.86), (132, 0.82),
                             (112, 0.3), (122, 0), (112, -0.3), (132, -0.82)], cl, o),
                rig._trazo(esq, [(166, 0), (124, 0)], TINTA, o),
                _placa(esq, [(98, -0.44), (104, 0), (98, 0.44), (48, 0.36), (40, 0), (48, -0.36)], col, o),
                rig._trazo(esq, [(78, -0.4), (80, 0), (78, 0.4)], TINTA, o * 0.7),
                _placa(esq, [(18, -0.86), (22, 0), (18, 0.86), (-14, 0.86), (-18, 0), (-14, -0.86)], osc, o),
                _placa(esq, [(16, -0.2), (16, 0.2), (-14, 0.2), (-14, -0.2)], cl, o, 0.7),
                _placa(esq, [(204, -0.8), (184, -0.34), (176, 0), (184, 0.34), (204, 0.8), (190, 0.9),
                             (160, 0), (190, -0.9)], osc, o),
            ]
            if p.superior == "elite":
                capas.append(_placa(esq, [(154, -0.14), (162, 0), (154, 0.14), (138, 0)], PLASMA_AZUL, o, 0.6))
            else:
                capas.append(_placa(esq, [(152, -0.68), (152, -0.46), (142, -0.46), (142, -0.68)], ORO, o, 0.5))
        else:
            pi = math.pi
            capas = [
                base,
                _placa(esq, [(182, pi - 0.8), (190, pi), (182, pi + 0.8), (116, pi + 0.6), (102, pi),
                             (116, pi - 0.6)], cl, o),
                _placa(esq, [(150, pi - 0.3), (150, pi + 0.3), (64, pi + 0.24), (64, pi - 0.24)], osc, o),
                _placa(esq, [(18, pi - 0.86), (22, pi), (18, pi + 0.86), (-14, pi + 0.86), (-18, pi),
                             (-14, pi - 0.86)], col, o),
            ]
        return G(*capas)
    if p.superior == "holo":
        linea = "#e2fdff"
        trazos = [[(180, -0.4), (150, -0.1), (112, -0.1), (90, -0.45), (40, -0.45), (6, -0.2)],
                  [(172, 0.55), (140, 0.3), (86, 0.3), (60, 0.55), (10, 0.55)],
                  [(130, -0.8), (108, -0.55), (70, -0.8)]]
        capas = [base]
        for t in trazos:
            capas.append(rig._trazo(esq, t, linea, o * 0.9, stroke_dasharray="46 8",
                                    extra=ciclo_attr("stroke-dashoffset", [108, 0], 1.6, curvas="0 0 1 1")))
            q, v = rig._punto_torso(esq, t[-1][0], t[-1][1], 1.02)
            capas.append(N("circle", cx=q[0], cy=q[1], r=6, fill=linea, opacity=v))
        return G(*capas)
    if p.superior == "grunt":
        lado = -1 if math.sin(math.radians(giro)) >= 0 else 1
        c = esq.xy(esq._torso((0, 120, 0)))
        tanque = N("path", d=f"M {f(c[0] - 88)} {f(c[1] + 40)} L {f(c[0] + lado * 46)} {f(c[1] - 236)} "
                             f"L {f(c[0] + 88)} {f(c[1] + 40)} Z", fill="#8a93a4", stroke=TINTA,
                   stroke_width=o * 1.3, stroke_linejoin="round")
        punta = N("circle", cx=c[0] + lado * 46, cy=c[1] - 228, r=15, fill="#7dff9a", stroke=TINTA,
                  stroke_width=o, extra=ciclo_attr("opacity", [1, 0.35, 1], 0.9))
        return G(tanque, punta, base,
                 _placa(esq, [(176, -0.8), (184, 0), (176, 0.8), (70, 0.6), (50, 0), (70, -0.6)],
                        claro(p.color, 0.12), o))
    return base


def _brazo(esq, n, o, luz):
    p = esq.p
    base = _brazo_base(esq, n, o, luz)
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia

    def entre(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    if "armadura" in p.accesorios:
        q1, q2 = entre(h, c, -0.02), entre(h, c, 0.36)
        a, b = entre(c, m, 0.2), entre(c, m, 0.84)
        return G(
            base,
            N("path", d=capsula(a, 27 * anc * c[2], b, 23 * anc * m[2]), fill=p.color, stroke=TINTA,
              stroke_width=o),
            N("path", d=capsula(entre(c, m, 0.34), 7, entre(c, m, 0.7), 7), fill=claro(p.color, 0.22)),
            N("circle", cx=c[0], cy=c[1], r=17 * anc * c[2], fill=oscuro(p.color, 0.3), stroke=TINTA,
              stroke_width=o * 0.8),
            N("path", d=capsula((q1[0], q1[1] - 6), 37 * anc * h[2], q2, 28 * anc * h[2]), fill=p.color,
              stroke=TINTA, stroke_width=o * 1.2),
            N("path", d=capsula((q1[0], q1[1] - 18), 15 * anc, entre(q1, q2, 0.5), 11 * anc),
              fill=claro(p.color, 0.18)))
    if p.superior == "holo":
        d = f"M {f(h[0])} {f(h[1])} L {f(c[0])} {f(c[1])} L {f(m[0])} {f(m[1])}"
        return G(base,
                 N("path", d=d, fill="none", stroke="#e2fdff", stroke_width=o * 0.8, stroke_linecap="round",
                   stroke_linejoin="round", stroke_dasharray="34 14",
                   extra=ciclo_attr("stroke-dashoffset", [96, 0], 1.4, curvas="0 0 1 1")),
                 N("circle", cx=c[0], cy=c[1], r=7, fill="#e2fdff"))
    return base


def _pierna(esq, n, o, luz):
    p = esq.p
    base = _pierna_base(esq, n, o, luz)
    c, rod, t = (esq.proy(q) for q in esq.piernas3[n])

    def entre(a, b, k):
        return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)

    anc = 0.55 + 0.45 * p.corpulencia
    if "armadura" in p.accesorios:
        return G(
            base,
            N("path", d=capsula(entre(c, rod, 0.18), 32 * anc * c[2], entre(c, rod, 0.72), 27 * anc * rod[2]),
              fill=p.color, stroke=TINTA, stroke_width=o),
            N("path", d=capsula(entre(rod, t, 0.18), 27 * anc * rod[2], entre(rod, t, 0.96), 24 * anc * t[2]),
              fill=p.color, stroke=TINTA, stroke_width=o),
            N("path", d=capsula(entre(rod, t, 0.3), 7, entre(rod, t, 0.72), 6), fill=claro(p.color, 0.2)),
            N("circle", cx=rod[0], cy=rod[1], r=19 * anc * rod[2], fill=claro(p.color, 0.1), stroke=TINTA,
              stroke_width=o))
    if p.superior == "holo":
        d = f"M {f(c[0])} {f(c[1])} L {f(rod[0])} {f(rod[1])} L {f(t[0])} {f(t[1])}"
        return G(base,
                 N("path", d=d, fill="none", stroke="#e2fdff", stroke_width=o * 0.8, stroke_linecap="round",
                   stroke_linejoin="round", stroke_dasharray="40 16",
                   extra=ciclo_attr("stroke-dashoffset", [112, 0], 1.8, curvas="0 0 1 1")))
    return base


cara.cabeza = cabeza
cara.pelo_detras = _pelo_detras
cara._accesorios = _accesorios
rig._torso = _torso
rig._brazo = _brazo
rig._pierna = _pierna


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


def se_va(svg, t, fundido=0.4, desde=1):
    return (f'<g opacity="{desde}"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" values="{desde};0"/>{svg}</g>')


def destello(t, color="#d8f6ff", op=0.7, dur=0.4):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def elip(x, y, rx, ry, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} '
            f'opacity="{f(op)}">{extra}</ellipse>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes, sombras, hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def act(uid, actor, enc, dur):
    """El SVG de un actor, para envolverlo en los grupos que haga falta."""
    return Plano(uid, dur)._actor(0, actor, enc)


def silueta(svg, uid, color="#0d0a22", op=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    m = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1700" height="2200" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def holo(svg, uid, op=0.94, glow=CIAN, radio=18, lineas=True):
    """Holograma: halo de luz alrededor y líneas de barrido que suben."""
    filtro = (f'<filter id="{uid}hg" filterUnits="userSpaceOnUse" x="-600" y="-600" width="2300" height="2800" '
              f'color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="6"/>'
              f'<feGaussianBlur stdDeviation="{radio}" result="b"/><feFlood flood-color="{glow}"/>'
              f'<feComposite in2="b" operator="in" result="h"/><feMerge><feMergeNode in="h"/><feMergeNode in="h"/>'
              f'<feMergeNode in="SourceGraphic"/></feMerge></filter>')
    masc = ""
    attr = ""
    if lineas:
        masc = (f'<pattern id="{uid}lp" width="20" height="14" patternUnits="userSpaceOnUse">'
                f'<rect width="20" height="14" fill="#ffffff"/><rect y="9" width="20" height="5" fill="#9a9a9a"/>'
                f'<animateTransform attributeName="patternTransform" type="translate" dur="0.9s" '
                f'repeatCount="indefinite" values="0 0;0 -14"/></pattern>'
                f'<mask id="{uid}lm" maskUnits="userSpaceOnUse" x="-600" y="-600" width="2300" height="2800">'
                f'<rect x="-600" y="-600" width="2300" height="2800" fill="url(#{uid}lp)"/></mask>')
        attr = f' mask="url(#{uid}lm)"'
    return (f'<defs>{filtro}{masc}</defs><g opacity="{op}"><g filter="url(#{uid}hg)"><g{attr}>{svg}</g></g></g>')


def pixeles(semilla, x0, x1, y0, y1, n, color, t0=0.0, t1=1.0, dur=1.4, dx=(-80, 80), dy=(-260, -60),
            lado=(10, 30), llegan=False):
    """Cuadraditos que se desprenden de una zona (o, con `llegan`, que acuden a ella)."""
    rnd = random.Random(semilla)
    out = []
    for i in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        a = rnd.uniform(*lado)
        mx, my = rnd.uniform(*dx), rnd.uniform(*dy)
        t = t0 + (t1 - t0) * (i / n)
        ini, fin = (f"{f(mx)} {f(my)}", "0 0") if llegan else ("0 0", f"{f(mx)} {f(my)}")
        vis = "0;1;1;0.0" if not llegan else "0;1;1;0"
        out.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(a)}" height="{f(a)}" fill="{color}" opacity="0">'
                   f'<animate attributeName="opacity" begin="{f(t)}s" dur="{f(dur)}s" fill="freeze" '
                   f'keyTimes="0;0.15;0.7;1" values="{vis}"/>'
                   f'<animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="{f(dur)}s" '
                   f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA if llegan else ARRANCA}" '
                   f'values="{ini};{fin}"/></rect>')
    return "".join(out)


# ---------------------------------------------------------------- fondos y objetos

def cielo(uid, paradas, y1=H + 200):
    return grad(f"{uid}cielo", paradas) + r_(-160, -200, W + 320, y1 + 200, f"url(#{uid}cielo)")


def estrellas(semilla, n=140, y0=-100, y1=1500, brillan=18):
    rnd = random.Random(semilla)
    out = []
    for i in range(n):
        x, y = rnd.uniform(-100, W + 100), rnd.uniform(y0, y1)
        rad = rnd.uniform(1.2, 3.6)
        extra = ciclo_attr("opacity", [1, 0.2, 1], rnd.uniform(1.2, 3), rnd.uniform(0, 2)) if i < brillan else ""
        out.append(circ(x, y, rad * (1.6 if i < brillan else 1), "#ffffff", 0, rnd.uniform(0.4, 0.95), extra))
    return "".join(out)


def planeta(uid, x, y, rad, c1, c2, manchas="#ffffff", semilla=2):
    rnd = random.Random(semilla)
    m = ""
    for _ in range(12):
        m += elip(x + rnd.uniform(-rad, rad), y + rnd.uniform(-rad, rad), rnd.uniform(rad * .15, rad * .5),
                  rnd.uniform(rad * .05, rad * .17), manchas, 0, rnd.uniform(0.12, 0.3))
    return (atm.brillo(uid, x, y, rad * 1.35, rad * 1.35, c1, 0.55)
            + grad(f"{uid}pl{int(x)}", [(0, c1), (1, c2)], 1, 1)
            + f'<clipPath id="{uid}plc{int(x)}">{circ(x, y, rad, "#fff")}</clipPath>'
            + circ(x, y, rad, f"url(#{uid}pl{int(x)})")
            + f'<g clip-path="url(#{uid}plc{int(x)})">{m}'
            + circ(x + rad * 0.45, y + rad * 0.35, rad * 1.05, "#05041a", 0, 0.45) + "</g>"
            + f'<circle cx="{x}" cy="{y}" r="{rad}" fill="none" stroke="{TINTA}" stroke-width="7"/>')


def anillo(uid, cx, cy, rx, ry, ancho, giro=-18, parte="todo"):
    """El anillo Halo: cara interior con tierra y mar, canto metálico por fuera."""
    atras = f"M {f(-rx)} 0 A {f(rx)} {f(ry)} 0 0 1 {f(rx)} 0"
    delante = f"M {f(-rx)} 0 A {f(rx)} {f(ry)} 0 0 0 {f(rx)} 0"
    out = []
    if parte in ("todo", "atras"):
        # la mitad lejana enseña la cara interior: mar, islas y nubes
        out += [p_(atras, borde=ancho + 16, color=TINTA), p_(atras, borde=ancho, color="#3d8fc4"),
                f'<path d="{atras}" fill="none" stroke="#62a35a" stroke-width="{f(ancho * .62)}" '
                f'stroke-dasharray="90 70 40 50 130 60"/>',
                f'<path d="{atras}" fill="none" stroke="#e8f6ff" stroke-width="{f(ancho * .16)}" '
                f'stroke-dasharray="40 90 20 130" opacity="0.8">'
                + ciclo_attr("stroke-dashoffset", [560, 0], 9, curvas="0 0 1 1") + "</path>"]
    if parte in ("todo", "delante"):
        out += [p_(delante, borde=ancho + 16, color=TINTA), p_(delante, borde=ancho, color="#8b94a8"),
                p_(delante, borde=ancho * 0.3, color="#5d667c"),
                f'<path d="{delante}" fill="none" stroke="#c9d3e4" stroke-width="{f(ancho * .14)}" '
                f'stroke-dasharray="4 46"/>',
                f'<path d="{delante}" fill="none" stroke="#8fe8ff" stroke-width="7" stroke-dasharray="30 120">'
                + ciclo_attr("stroke-dashoffset", [300, 0], 2.4, curvas="0 0 1 1") + "</path>"]
    return en(cx, cy, "".join(out), 1, giro)


def bola_fuego(x, y, rad, t, dur_total, uid):
    """Explosión: tres capas que crecen y se quedan hirviendo."""
    rnd = random.Random(int(x + y))
    out = ""
    for k, color in enumerate(("#ff5a1f", "#ffa32b", "#ffe58a")):
        esc_k = 1 - k * 0.27
        pts = []
        for i in range(16):
            a = i * math.pi / 8
            rr = rad * esc_k * (1.0 if i % 2 else rnd.uniform(1.25, 1.55))
            pts.append((rr * math.cos(a), rr * math.sin(a)))
        d = suave(pts, tension=0.6)
        capa = g(f'<path d="{d}" fill="{color}" stroke="{TINTA}" stroke-width="{8 if k == 0 else 0}"/>',
                 ciclo("scale", ["1", "1.08", "0.96", "1"], 0.7, k * 0.2))
        out += capa
    return (atm.brillo(uid, x, y, rad * 2.6, rad * 2.6, "#ffb45a", 0.0) +
            en(x, y, g(out, transforma("scale", [0, t, t + 0.35, dur_total], ["0", "0", "1", "1.25"],
                                       dur_total, LLEGA))))


def plasma(x0, y0, x1, y1, color, periodo, fase, grosor=26):
    """Proyectil de plasma que cruza de (x0,y0) a (x1,y1) una y otra vez."""
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    bala = (elip(0, 0, grosor * 2.6, grosor * 0.9, color, 0, 0.35) + elip(0, 0, grosor * 1.8, grosor * 0.5, color)
            + elip(grosor * 0.5, 0, grosor * 0.8, grosor * 0.26, "#ffffff"))
    return (f'<g><animateTransform attributeName="transform" type="translate" dur="{f(periodo)}s" '
            f'begin="{f(-fase)}s" repeatCount="indefinite" values="{x0} {y0};{x1} {y1}"/>'
            f'<g transform="rotate({f(ang)})">{bala}</g></g>')


def campo(uid, semilla=4, hz=830):
    """Mundo alienígena de noche: dos lunas, agujas de roca y naves moradas."""
    rnd = random.Random(semilla)
    f_ = (cielo(uid, [(0, "#150c38"), (0.45, "#3d1d6e"), (0.6, "#8a3f97")]) + estrellas(semilla, 70, -100, 560)
          + planeta(uid, 760, 420, 150, "#9fd8ff", "#38417e", semilla=semilla)
          + circ(230, 300, 52, "#d9b8ff", 6))
    for _ in range(3):
        f_ += atm.humo(uid, rnd.randint(60, 960), hz, "#241040", 6, 520, rnd.uniform(4, 6), 2.0)
    m = ""
    for x, h, w in ((-60, 300, 150), (120, 190, 110), (600, 170, 100), (820, 330, 140), (1000, 210, 120)):
        m += p_(f"M {x} {hz + 20} L {x + w * .4} {hz - h} L {x + w * .55} {hz - h * .7} L {x + w * .7} {hz - h * .85} "
                f"L {x + w} {hz + 20} Z", "#2c1751", 6)
    def nave(n):
        return (p_("M -130 0 Q -60 -54 40 -36 Q 120 -24 150 6 Q 40 2 10 34 Q -40 6 -130 0 Z", "#6b2f9a", 7)
                + elip(-20, -12, 40, 9, "#d68bff") + atm.brillo(f"{uid}n{n}", 0, 20, 60, 20, PLASMA_MORADO, 0.8))

    m += vaiven(en(300, 500, nave(1), 0.9), 30, 14, 3.4) + vaiven(en(640, 610, nave(2), 0.5), -20, 10, 2.8, 1)
    m += p_(f"M -160 {hz} Q 200 {hz - 40} 512 {hz + 10} T 1200 {hz - 20} L 1200 {H + 200} L -160 {H + 200} Z",
            "#24163f", 8)
    for _ in range(26):
        x, y = rnd.uniform(-60, W + 60), rnd.uniform(hz + 50, H)
        rr = rnd.uniform(12, 46) * (0.6 + (y - hz) / 700)
        m += elip(x, y, rr * 1.6, rr * 0.45, "#170e2c", 5)
    for x, y, col in ((150, hz + 90, PLASMA_AZUL), (880, hz + 200, PLASMA_MORADO)):
        m += atm.brillo(uid, x, y, 170, 70, col, 0.8, 1.7) + atm.humo(uid, x, y, "#5a3a86", 5, 220, 2.6, 0.9)
    return Capas(f_, m, atm.polvo(semilla, 26, "#d9a8ff", 500, 1400, 0.8))


def hangar(uid, hz=860, semilla=3):
    """Base militar futurista de noche: cerchas, focos y portón."""
    f_ = cielo(uid, [(0, "#0d1530"), (0.55, "#27406a"), (1, "#27406a")])
    m = r_(-160, -200, W + 320, hz + 200, "#22365c")
    for i in range(7):
        x = -140 + i * 208
        m += r_(x, -200, 44, hz + 200, "#172644", 6) + r_(x + 56, 360, 134, hz - 380, "#2b4572", 4, 8)
    m += r_(262, 250, 500, hz - 250, "#0f1c38", 9, 30) + r_(288, 278, 448, hz - 290, "#3d5f8f", 6, 20)
    for y in range(330, hz - 40, 74):
        m += p_(f"M 290 {y} H 734", borde=5, color="#24406a")
    for y in (120, 210):
        m += p_(f"M -160 {y} H 1180", borde=20, color="#101c36")
    for x in (170, 854):
        m += (atm.brillo(uid, x, 250, 130, 100, "#dff3ff", 0.9)
              + p_(f"M {x - 40} 250 L {x - 190} {hz + 60} L {x + 190} {hz + 60} L {x + 40} 250 Z", "#cfeaff",
                   op=0.1) + r_(x - 54, 214, 108, 40, "#e8f7ff", 7, 12))
    m += r_(-160, hz, W + 320, H, "#2a3348", 7)
    for x in (-500, -120, 260, 512, 764, 1144, 1520):
        m += p_(f"M {512 + (x - 512) * .22} {hz + 4} L {x} {H + 160}", borde=5, color="#1b2234")
    for y in (hz + 70, hz + 200, hz + 400):
        m += p_(f"M -160 {y} H 1180", borde=5, color="#1b2234")
    m += p_(f"M -160 {hz + 34} H 1180", borde=14, color="#d8a52a", op=0.7)
    return Capas(f_, m, atm.polvo(semilla, 24, "#cfe8ff", 260, 1100, 0.6))


def puente(uid, hz=900, semilla=9, tono="#1b2547", ventana=True, extra=""):
    """Puente de una nave: ventanal al espacio y consolas."""
    f_ = cielo(uid, [(0, "#070a1d"), (1, "#141c3c")]) + estrellas(semilla, 110, 0, hz)
    f_ += planeta(uid, 840, 640, 130, "#5ec0d8", "#1c3f70", semilla=5) + extra
    m = ""
    if ventana:
        m += p_(f"M -160 -200 H 1184 V 250 Q 512 150 -160 250 Z", tono, 9)
        m += p_(f"M -160 {hz - 120} Q 512 {hz - 190} 1184 {hz - 120} V {H + 200} H -160 Z", tono, 9)
        for x, dx in ((150, -60), (874, 60)):
            m += p_(f"M {x} 215 L {x + dx} {hz - 130}", borde=44) + p_(f"M {x} 215 L {x + dx} {hz - 130}",
                                                                     borde=28, color=claro(tono, 0.12))
    else:
        m += p_(f"M -160 {hz - 120} Q 512 {hz - 190} 1184 {hz - 120} V {H + 200} H -160 Z", tono, 9)
    rnd = random.Random(semilla)
    for i in range(20):
        x = -20 + i * 56
        y = hz - 80 + rnd.uniform(-10, 14)
        col = rnd.choice(["#7fe6ff", "#ffcf5a", "#6dffa0", "#ff6f7d"])
        m += r_(x, y, 34, 16, col, 4, 4, ciclo_attr("opacity", [1, 0.25, 1], rnd.uniform(0.8, 2.4), rnd.random()))
    m += p_(f"M -160 {hz + 60} H 1184", borde=8, color="#0d1228")
    return Capas(f_, m, "")


def consola(uid, x, y, s=1.0, color=CIAN):
    """Peana con proyector holográfico; `y` es la superficie de proyección."""
    return en(x, y, atm.brillo(uid, 0, -30, 250, 120, color, 0.7)
              + p_("M -150 30 L -200 250 H 200 L 150 30 Z", "#3a466e", 9)
              + p_("M -90 60 L -110 250 H 110 L 90 60 Z", "#2a3356", 6)
              + elip(0, 24, 190, 46, "#56648f", 9) + elip(0, 10, 134, 28, "#18203c", 7)
              + elip(0, 8, 100, 18, color, 0, 0.9, ciclo_attr("opacity", [0.9, 0.5, 0.9], 1.2))
              + p_("M -96 6 L -170 -330 H 170 L 96 6 Z", color, op=0.09), s)


def galaxia(uid, cx, cy, dur):
    rnd = random.Random(21)
    out = atm.brillo(uid, cx, cy, 430, 300, "#b08cff", 0.55) + atm.brillo(uid, cx, cy, 150, 110, "#fff1cf", 0.9)
    for brazo in range(3):
        pts = []
        for i in range(20):
            t = i / 19
            a = brazo * 2.094 + t * 5.2
            rr = 40 + 440 * t
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.68))
        d_ = suave(pts, cerrado=False)
        apaga = (f'<animate attributeName="opacity" begin="1.2s" dur="{f(dur - 1.6)}s" fill="freeze" '
                 f'values="0.42;0.06"/>')
        out += (f'<path d="{d_}" fill="none" stroke="#a98cff" stroke-width="54" stroke-linecap="round" '
                f'opacity="0.42">{apaga}</path>')
    puntos = []
    for brazo in range(3):
        for i in range(150):
            t = i / 150
            a = brazo * 2.094 + t * 5.2 + rnd.uniform(-0.25, 0.25)
            rr = 40 + 440 * t + rnd.uniform(-20, 20)
            x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.68
            col = rnd.choice(["#ffffff", "#bfe3ff", "#ffd9a0", "#e3b8ff"])
            puntos.append((x, y, rnd.uniform(4, 11) * (1.2 - t * 0.5), col, math.hypot(x - cx, (y - cy) / 0.68)))
    for x, y, rad, col, dist in puntos:
        t = 0.75 + dist / 480 * (dur - 1.3)
        apaga = (f'<animate attributeName="opacity" begin="{f(t)}s" dur="0.3s" fill="freeze" values="0.95;0.1"/>'
                 f'<animate attributeName="fill" begin="{f(t)}s" dur="0.3s" fill="freeze" values="{col};#4a3b6a"/>')
        out += circ(x, y, rad, col, 0, 0.95, apaga)
    return out


def guardian(uid, x, y, s, fase=0.0, ojo=CIAN):
    """Máquina gigante: torre con alas de placas que flota."""
    alas = ""
    for lado in (-1, 1):
        alas += p_(f"M {lado * 46} -90 L {lado * 232} -190 L {lado * 190} -92 L {lado * 66} -40 Z", "#59647e", 9)
        alas += p_(f"M {lado * 52} -28 L {lado * 260} -54 L {lado * 176} 26 L {lado * 58} 26 Z", "#454f68", 9)
        alas += p_(f"M {lado * 48} 44 L {lado * 164} 84 L {lado * 96} 130 L {lado * 40} 98 Z", "#59647e", 9)
        alas += p_(f"M {lado * 74} -96 L {lado * 184} -158", borde=10, color=ojo)
    cuerpo = (p_("M 0 -220 L 52 -130 L 44 80 L 14 260 L 0 300 L -14 260 L -44 80 L -52 -130 Z", "#69758f", 9)
              + p_("M 0 -220 L 52 -130 L 44 80 L 14 260 L 0 300 Z", "#4a546e")
              + p_("M -26 -110 L 26 -110 L 0 -60 Z", ojo, 6) + p_("M 0 -40 V 180", borde=9, color=ojo)
              + atm.brillo(uid, 0, -92, 90, 70, ojo, 0.9, 2.1 + fase))
    return en(x, y, vaiven(alas + cuerpo, 0, 26, 3.0, fase), s)


def fragmento_nave(x, y, s, giro):
    return en(x, y, p_("M -90 -20 L 20 -50 L 80 -6 L 40 40 L -60 30 Z", "#59647e", 8)
              + p_("M -60 -6 H 30", borde=7, color="#2b3248"), s, giro)


def reflejo_cortana(uid, x=0, y=4, s=0.13, entra=0.3, expr="neutral"):
    """Cortana diminuta, para verla dentro del visor."""
    cuerpo = figura(CORTANA, POSES["de_pie"].con(brazo_a=((16, 6), (10, 16)), mano_a="abierta"), 0, 360, 1.0,
                    uid, 0, expr)
    cuerpo = en(x, y, cuerpo, s)
    placa = elip(x, y, 190 * s, 420 * s, "#0d3a66", 0, 0.8)
    return aparece(placa + holo(cuerpo, uid + "h", 1.0, "#d8fbff", 5, False), entra, 0.5)


# ================================================================ planos

def S001():
    d = DUR["S001"]
    u = "s001"
    f_ = (cielo(u, [(0, "#0a0b26"), (0.6, "#2a1c5c"), (1, "#5a2f7a")]) + estrellas(1, 130)
          + anillo(u, 512, 420, 640, 190, 46, -16, "atras"))
    rf = reflejo_cortana(u + "r", -34, -8, 0.16, 0.45, "feliz")
    cuerpo = figura(CUERPO, POSES["de_pie"], 512, 2290, 3.0, u + "c", 0)
    cabeza_ = casco(512, 660, 2.75, u + "h", 6, -3, rf, brillo_t=0.05)
    # los hombros quedan abajo y el casco grande encima del de la figura
    delante = (escala_en(512, 760, cabeza_, [0, 0.55, d], ["0.9", "1", "1.05"], d)
               + atm.brillo(u, 200, 900, 230, 320, CIAN, 0.4, 2.3))
    esc_ = Capas(f_, mueve(cuerpo, [0, 0.6], ["0 90", "0 0"], d) + "", atm.polvo(1, 30, "#bfe9ff", 250, 1300, 0.8))
    return Plano("S001", d, esc_, delante=delante, rotulos=[rotulo("JEFE MAESTRO", 300, 78, t=0.3)],
                 vineta=0.7, t_foto=d * 0.75)


def _guantelete(x, y, s, giro):
    """Palma abierta del guante blindado, vista desde arriba."""
    out = p_("M -190 620 L -150 180 H 150 L 210 620 Z", OLIVA, 11)
    out += p_("M -96 600 L -74 230 H 74 L 110 600 Z", claro(OLIVA, 0.12), 8)
    out += r_(-166, 146, 332, 62, OLIVA_OSC, 10, 22)
    out += p_("M -180 -30 C -200 90 -150 170 -90 170 H 110 C 170 160 200 80 188 -30 C 90 -76 -90 -76 -180 -30 Z",
              "#33373f", 11)
    for i, (xx, alto) in enumerate(((-134, 150), (-44, 190), (46, 184), (134, 140))):
        dedo = capsula((xx, -20), 43, (xx * 1.18, -20 - alto), 34)
        out += p_(dedo, "#33373f", 10)
        out += p_(capsula((xx * 1.05, -20 - alto * .42), 30, (xx * 1.14, -20 - alto * .82), 25), OLIVA, 7)
    out += p_(capsula((-168, 70), 52, (-296, -44), 36), "#33373f", 10) + p_(capsula((-200, 42), 34, (-270, -24), 26),
                                                                            OLIVA, 7)
    out += elip(0, 44, 100, 62, OLIVA_OSC, 9) + elip(0, 40, 60, 36, "#1f2730", 6)
    out += elip(0, 40, 40, 22, CIAN, 0, 1, ciclo_attr("opacity", [1, 0.55, 1], 1.1))
    return en(x, y, out, s, giro)


def S002():
    d = DUR["S002"]
    u = "s002"
    esc_ = puente(u, 960, 12)
    esc_ = esc.desenfocar(esc_, u, 9)
    mano_ = mueve(_guantelete(512, 1100, 0.86, -6), [0, 0.5], ["60 180", "0 0"], d)
    actor = Actor(CORTANA, POSES["hablar"], Vista(giro=14), "neutral", claves=[(0.9, {}), (1.4, {"expresion": "feliz"})],
                  parpadeos=(1.8,))
    enc = Encuadre(512, 1112, 0.93)
    c = holo(act(u + "c", actor, enc, d), u + "h")
    sube = escala_en(512, 1112, c, [0, 0.12, 0.7], ["0.2 0", "0.2 0", "1 1"], d)
    delante = (mano_ + atm.brillo(u, 512, 1110, 230, 100, CIAN, 0.95)
               + p_("M 440 1120 L 250 470 H 774 L 584 1120 Z", CIAN, op=0.13)
               + aparece(sube, 0.12, 0.2)
               + pixeles(2, 380, 640, 500, 1080, 46, "#bff4ff", 0.1, 0.7, 0.9, (-160, 160), (80, 300), (8, 22), True))
    for i, rad in enumerate((150, 210)):
        delante += (f'<ellipse cx="512" cy="1112" rx="{rad}" ry="{rad * .22}" fill="none" stroke="{CIAN}" '
                    f'stroke-width="7" stroke-dasharray="60 34" opacity="0.8">'
                    + ciclo_attr("stroke-dashoffset", [0, 188 if i else -188], 2.2, curvas="0 0 1 1") + "</ellipse>")
    return Plano("S002", d, esc_, delante=delante, vineta=0.65)


def S003():
    d = DUR["S003"]
    u = "s003"
    f_ = (cielo(u, [(0, "#0b1030"), (0.55, "#3a3270"), (0.66, "#8a5a80")]) + estrellas(3, 80, -100, 640)
          + circ(190, 440, 62, "#f4ecd0", 6) + atm.brillo(u, 190, 440, 170, 170, "#f4ecd0", 0.5))
    m = esc.edificios(880, 7, 80, 250, "#241f48", densidad=0.18)
    # transporte militar con la rampa abierta y luz dentro
    nave = (p_("M 620 500 Q 700 360 900 380 L 1140 420 V 880 H 640 Q 590 700 620 500 Z", "#3f4a63", 10)
            + p_("M 660 470 Q 720 410 850 412 L 850 500 L 650 530 Z", "#ffd98a", 8)
            + p_("M 690 600 H 880 V 880 H 690 Z", "#ffe7ae", 10)
            + p_("M 690 880 L 560 990 H 900 L 880 880 Z", "#2c344a", 9)
            + p_("M 600 420 L 420 330 L 470 310 L 700 380 Z", "#2c344a", 9)
            + atm.brillo(u, 785, 740, 260, 260, "#ffdf9a", 0.75)
            + circ(1000, 470, 14, "#ff4d5a", 5, 1, ciclo_attr("opacity", [1, 0.1, 1], 0.8)))
    m += nave + r_(-160, 878, W + 320, 800, "#1c1c38", 8)
    for y in (960, 1080, 1260):
        m += p_(f"M -160 {y} H 1180", borde=5, color="#10102a")
    esc_ = Capas(f_, m, atm.niebla(u, 3, 1330, "#8d86c8", 0.5, 5) + atm.polvo(3, 20, "#d8d0ff", 500, 1200, 0.6))
    a = figura(SOLDADO, POSES["caminar"], 230, 1150, 0.98, u + "a", 52, "neutral")
    b = figura(SOLDADO, POSES["caminar"].espejo(), 640, 1100, 0.9, u + "b", 60, "desprecio")
    nino = Actor(NINO, Pose(brazo_a=((14, -10), (8, 0)), brazo_b=((14, 30), (10, 44)), mano_b="abierta",
                            pierna_a=((4, -16), (3, -30)), pierna_b=((4, 18), (3, 6)), cabeza_giro=-84,
                            cabeza_baja=-4, torso=4),
                 Vista(giro=50), "miedo", parpadeos=(1.2, 2.6))
    n_svg = act(u + "n", nino, Encuadre(434, 1150, 0.7), d)
    brazo = p_(capsula((272, 830), 26, (400, 905), 21), SOLDADO.color, 8) + circ(408, 911, 24, SOLDADO.piel, 7)
    grupo = (b + n_svg + a + brazo)
    sombra = elip(230, 1158, 120, 20, "#0a0a1c", 0, 0.6) + elip(440, 1156, 90, 16, "#0a0a1c", 0, 0.6) + \
        elip(640, 1106, 100, 17, "#0a0a1c", 0, 0.6)
    delante = mueve(sombra + grupo, [0, d], ["-70 0", "60 0"], d, "0.3 0.2 0.6 1")
    return Plano("S003", d, esc_, delante=delante, rotulos=[rotulo("JOHN-117", 320, 84, t=0.35)], vineta=0.65,
                 t_foto=d * 0.5)


def S004():
    d = DUR["S004"]
    u = "s004"
    esc_ = hangar(u, 850)
    # el plano del supersoldado se proyecta en el portón, detrás del elegido
    plano_mj = figura(JEFE, POSES["decidido"], 512, 1090, 1.28, u + "g", 0, respira=False)
    plano_mj = (f'<filter id="{u}az" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1700" height="2200" '
                f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0.25 0.25 0.1 0 0.05 '
                f'0.45 0.55 0.2 0 0.2  0.5 0.6 0.3 0 0.35  0 0 0 1 0"/></filter><g filter="url(#{u}az)">{plano_mj}</g>')
    sombra = aparece(holo(plano_mj, u + "hg", 1.0, CIAN, 8), 0.25, 0.7, 0.85)
    sombra = escala_en(512, 1090, sombra, [0, 0.2, 1.3], ["0.6", "0.6", "1"], d)
    fila = ""
    for i, (x, s) in enumerate(((150, 0.6), (330, 0.6), (694, 0.6), (874, 0.6))):
        fila += elip(x, 1102, 66, 13, "#0c1020", 0, 0.6)
        fila += figura(CADETE.con(piel=("#f0c6a6", "#b9805c", "#e3b290", "#8a5a3e")[i]), POSES["de_pie"], x, 1100, s,
                       f"{u}k{i}", 0, "neutral" if i % 2 else "tristeza")
    john = Actor(NINO, POSES["de_pie"], Vista(giro=0), "miedo",
                 claves=[(0.9, {}), (1.5, {"expresion": "determinacion", "pose": POSES["decidido"]})],
                 parpadeos=(2.2,), borde=CIAN)
    elegido = elip(512, 1172, 90, 18, "#0c1020", 0, 0.6) + act(u + "j", john, Encuadre(512, 1170, 0.74), d)
    foco = aparece(p_("M 452 -100 L 360 1180 H 664 L 572 -100 Z", "#e8fbff", op=0.16), 0.15, 0.4)
    laser = (r_(350, 560, 324, 9, "#bff4ff", 0, 4) + r_(350, 576, 324, 4, CIAN, 0, 2))
    laser = aparece(g(laser, transforma("translate", [0, 0.3, 1.4, 2.2], ["0 0", "0 0", "0 560", "0 120"], d, SUAVE)),
                    0.3, 0.2, 0.85)
    delante = fila + foco + elegido + laser
    return Plano("S004", d, esc_, detras=sombra, delante=delante, vineta=0.7, t_foto=1.8)


def S005():
    d = DUR["S005"]
    u = "s005"
    f_ = (cielo(u, [(0, "#10163a"), (0.55, "#3b4f86"), (1, "#c97a52")]) + estrellas(5, 40, -100, 400)
          + atm.brillo(u, 512, 700, 520, 560, "#ffd9a0", 0.55))
    rayos = ""
    for a in range(-70, 71, 20):
        x = 512 + 1300 * math.sin(math.radians(a))
        rayos += p_(f"M 512 820 L {f(x - 70)} -300 L {f(x + 70)} -300 Z", "#ffe7bd", op=0.09)
    m = g(rayos) + esc.edificios(1080, 8, 80, 240, "#1f2346", densidad=0.1)
    m += r_(-160, 1076, W + 320, 600, "#171a33", 8)
    esc_ = Capas(f_, m, atm.niebla(u, 5, 1250, "#e8b48a", 0.5, 6) + atm.humo(u, 120, 1220, "#c9a49a", 6, 500, 3.4, 1.4)
                 + atm.humo(u, 920, 1220, "#c9a49a", 6, 460, 3.0, 1.4))
    pose = POSES["decidido"].con(brazo_a=((20, 4), (12, 8)), brazo_b=((24, 22), (-8, 66)), mano_b="puno",
                                 cabeza_baja=0)
    jefe = Actor(JEFE, POSES["de_pie"].con(cabeza_baja=26, torso=6), Vista(giro=-16, picado=-13), "neutral",
                 claves=[(0.35, {}), (1.25, {"pose": pose})], borde="#ffd9a0", parpadeos=())
    enc = encuadrar("contrapicado", jefe.esqueleto(), 512, 0.92, 80)
    svg = act(u + "j", jefe, enc, d)
    cuerpo = mueve(svg, [0, 0.9, d], ["0 70", "0 0", "0 -16"], d)
    ox, oy = enc.punto(jefe.esqueleto().marca("ojos"))
    estrella = en(ox - 60, oy - 20, g(p_("M 0 -90 Q 8 -8 90 0 Q 8 8 0 90 Q -8 8 -90 0 Q -8 -8 0 -90 Z", "#fffbe0"),
                                      transforma("scale", [0, 1.45, 1.75, 2.2], ["0", "0", "1", "0.2"], d, LLEGA)))
    return Plano("S005", d, esc_, delante=cuerpo + estrella, vineta=0.7, t_foto=1.75)


def S006():
    d = DUR["S006"]
    u = "s006"
    esc_ = hangar(u, 830, 6)
    tarima = (p_("M 250 880 H 774 L 850 990 H 174 Z", "#3c4763", 9) + r_(174, 990, 676, 70, "#2a3350", 9)
              + p_("M 210 1024 H 814", borde=12, color="#d8a52a"))
    jefe = figura(JEFE, POSES["decidido"], 512, 935, 0.72, u + "j", 0)
    foco = (p_("M 450 -100 L 300 940 H 724 L 574 -100 Z", "#fff5d8", op=0.2) + atm.brillo(u, 512, 660, 260, 340,
                                                                                         "#ffedc0", 0.55))
    tropa = ""
    salta = POSES["de_pie"].con(brazo_b=((84, 20), (172, 10)), mano_b="puno")
    saluda = POSES["de_pie"].con(brazo_b=((88, 26), (-64, 30)), mano_b="abierta")
    for i, (x, y, s, pose, giro) in enumerate((
            (330, 1190, 0.56, saluda, 160), (694, 1190, 0.56, saluda.espejo(), 200),
            (80, 1330, 0.98, salta, 150), (962, 1330, 0.98, salta.espejo(), 210),
            (270, 1500, 1.06, saluda, 162), (760, 1500, 1.06, salta, 196))):
        fig = figura(SOLDADO, pose, x, y, s, f"{u}t{i}", giro, respira=False)
        tropa += g(fig, ciclo("translate", ["0 0", "0 -22", "0 0"], 0.9 + (i % 3) * 0.17, i * 0.23))
    delante = foco + tarima + mueve(jefe, [0, 0.55], ["0 -46", "0 0"], d) + mueve(tropa, [0, 0.6], ["0 120", "0 0"], d)
    return Plano("S006", d, esc_, delante=delante, vineta=0.75)


def _grunt(x, y, s, uid, giro, expr="miedo", pose=None):
    pose = pose or Pose(brazo_a=((30, 30), (60, 70)), brazo_b=((30, 50), (20, 90)), mano_b="puno",
                        pierna_a=((16, 0), (8, 0)), pierna_b=((16, 0), (8, 0)), torso=10)
    return figura(GRUNT, pose, x, y, s, uid, giro, expr)


def S007():
    d = DUR["S007"]
    u = "s007"
    esc_ = campo(u, 4, 830)
    elite = figura(ELITE, POSES["apuntar"].espejo(), 800, 1150, 0.84, u + "e", -40, "furia")
    aliens = (_grunt(930, 1010, 0.38, u + "g2", -30, "furia") + elite + _grunt(620, 1180, 0.46, u + "g1", -40))
    tiros = (plasma(760, 720, -80, 600, PLASMA_MORADO, 0.9, 0.1, 22) + plasma(880, 840, -80, 900, PLASMA_AZUL, 1.1, 0.6, 20)
             + plasma(1150, 420, 100, 800, PLASMA_AZUL, 1.3, 0.3, 16))
    jefe = Actor(JEFE, POSES["de_pie"].con(cabeza_giro=10), Vista(giro=20), "neutral",
                 claves=[(0.4, {}), (1.0, {"pose": POSES["senalar"].con(brazo_b=((40, 50), (60, 70)), mano_b="abierta",
                                                                        cabeza_giro=26, cabeza_baja=6)})],
                 borde=PLASMA_MORADO, parpadeos=())
    j = act(u + "j", jefe, Encuadre(255, 1210, 0.93), d)
    cort = Actor(CORTANA, POSES["hablar"], Vista(giro=-22), "feliz", parpadeos=(2.0,), borde="")
    c = holo(act(u + "c", cort, Encuadre(520, 770, 0.5), d), u + "h")
    c = aparece(vaiven(c, 0, 14, 2.2), 0.95, 0.35)
    llega = pixeles(7, 470, 580, 450, 760, 40, "#bff4ff", 0.65, 1.15, 0.8, (-200, 120), (-160, 160), (8, 20), True)
    delante = aliens + tiros + j + atm.brillo(u, 520, 772, 120, 34, CIAN, 0.9) + c + llega
    return Plano("S007", d, esc_, delante=delante, rotulos=[rotulo("CORTANA", 320, 82, caja="#3fc4f0", t=1.0)],
                 vineta=0.65, t_foto=d * 0.7)


def S008():
    d = DUR["S008"]
    u = "s008"
    esc_ = esc.desenfocar(campo(u, 8, 900), u, 12)
    dentro = (r_(-160, -90, 320, 180, "#123a66", 0, 0, "", 0.5) + reflejo_cortana(u + "r", 4, -6, 0.19, 0.55, "feliz"))
    rejilla = ""
    for y in range(-60, 60, 16):
        rejilla += p_(f"M -130 {y} H 130", borde=2, color=CIAN, op=0.45)
    hombros = figura(CUERPO, POSES["de_pie"], 420, 2150, 2.75, u + "b", 62, respira=False)
    cab = casco(512, 700, 3.0, u + "c", 52, 4, dentro + rejilla, brillo_t=1.4)
    # el chip entra por la nuca y la señal sube hasta el visor
    ruta = "M 70 1060 C 160 1040 150 900 250 860 S 300 700 420 690 L 560 680"
    senal = (f'<path d="{ruta}" fill="none" stroke="{TINTA}" stroke-width="24" stroke-linecap="round"/>'
             f'<path d="{ruta}" fill="none" stroke="{CIAN}" stroke-width="11" stroke-linecap="round" '
             f'stroke-dasharray="60 26">' + ciclo_attr("stroke-dashoffset", [172, 0], 0.6, curvas="0 0 1 1")
             + "</path>")
    chip = en(150, 990, r_(-48, -66, 96, 132, "#2b3658", 9, 14) + r_(-28, -44, 56, 76, CIAN, 6, 8,
                                                                     ciclo_attr("opacity", [1, 0.4, 1], 0.7))
              + p_("M -30 46 v 26 M 0 46 v 26 M 30 46 v 26", borde=9, color="#e8c35a"), 1, -24)
    entra = mueve(chip, [0, 0.55], ["-220 90", "0 0"], d)
    delante = (mueve(hombros + cab, [0, 0.5, d], ["50 0", "0 0", "-14 0"], d) + aparece(senal, 0.45, 0.25, 0.9) + entra
               + pixeles(8, 120, 260, 900, 1060, 18, "#bff4ff", 0.4, 1.8, 1.0, (100, 280), (-300, -100), (8, 18)))
    return Plano("S008", d, esc_, delante=delante, vineta=0.7, t_foto=d * 0.75)


def S009():
    d = DUR["S009"]
    u = "s009"
    f_ = (cielo(u, [(0, "#060a20"), (0.6, "#14285a"), (1, "#2c5a7a")]) + estrellas(9, 160)
          + planeta(u, 920, 330, 210, "#d8a0ff", "#3a2a72", semilla=9))
    ring = anillo(u, 500, 610, 540, 250, 92, -20)
    ring = escala_en(500, 610, ring, [0, d], ["0.86", "1.04"], d, "0.3 0.1 0.4 1")
    roca = p_("M -160 1140 Q 80 1070 250 1110 L 520 1060 Q 640 1100 700 1180 L 1180 1230 V 1700 H -160 Z",
              "#151a33", 9) + p_("M -100 1190 Q 120 1140 260 1160 L 510 1110", borde=7, color="#3f6f94")
    esc_ = Capas(f_, ring, atm.niebla(u, 9, 1150, "#5aa0c8", 0.35, 5))
    jefe = figura(JEFE, POSES["de_pie"], 330, 1110, 0.55, u + "j", 182)
    cort = holo(figura(CORTANA, POSES["senalar"], 510, 1020, 0.36, u + "c", 160, "sorpresa"), u + "h", 0.95, CIAN, 10)
    delante = (roca + jefe + atm.brillo(u, 510, 1030, 90, 28, CIAN, 0.9)
               + aparece(vaiven(cort, 0, 12, 2.0), 0.3, 0.4))
    return Plano("S009", d, esc_, delante=delante, rotulos=[], vineta=0.6, foco=(500, 610), t_foto=d * 0.75)


def S010():
    d = DUR["S010"]
    u = "s010"
    f_ = cielo(u, [(0, "#08041a"), (0.5, "#1c0f42"), (1, "#0a0620")]) + estrellas(10, 90, brillan=8)
    gal = galaxia(u, 512, 720, d)
    ring = anillo(u, 512, 720, 140, 62, 26, -18)
    ondas = ""
    for t, color, ancho in ((0.6, "#ffffff", 22), (0.78, "#8fffd8", 12), (0.96, "#8fe8ff", 7)):
        ondas += (f'<ellipse cx="512" cy="720" rx="100" ry="68" fill="none" stroke="{color}" stroke-width="{ancho}" '
                  f'opacity="0"><animate attributeName="rx" begin="{f(t)}s" dur="{f(d - 0.9)}s" fill="freeze" '
                  f'values="100;640"/><animate attributeName="ry" begin="{f(t)}s" dur="{f(d - 0.9)}s" fill="freeze" '
                  f'values="68;436"/><animate attributeName="opacity" begin="{f(t)}s" dur="{f(d - 0.6)}s" '
                  f'fill="freeze" keyTimes="0;0.1;0.75;1" values="0;0.95;0.6;0"/></ellipse>')
    nucleo = en(512, 720, g(circ(0, 0, 60, "#eafff8") + circ(0, 0, 36, "#ffffff"),
                            transforma("scale", [0, 0.4, 0.6, d], ["0.3", "1.6", "1", "0.8"], d)))
    esc_ = Capas(f_, gal, "")
    delante = ondas + ring + nucleo + destello(0.42, "#eafff8", 0.8, 0.5)
    return Plano("S010", d, esc_, delante=delante, vineta=0.65, foco=(512, 720), t_foto=d * 0.36)


def S011():
    d = DUR["S011"]
    u = "s011"
    f_ = cielo(u, [(0, "#090c26"), (1, "#1f2b5e")]) + estrellas(11, 150)
    # la Tierra, a salvo, abajo
    tierra = (atm.brillo(u, 512, 1640, 940, 780, "#6fd0ff", 0.55) + circ(512, 1650, 640, "#2f7fd8", 10))
    rnd = random.Random(111)
    for x, y, rx, ry in ((300, 1130, 170, 80), (660, 1100, 150, 56), (790, 1270, 170, 100), (450, 1300, 110, 120)):
        pts = []
        for i in range(14):
            a = i * math.pi / 7
            k = rnd.uniform(0.55, 1.15)
            pts.append((x + rx * k * math.cos(a), y + ry * k * math.sin(a)))
        tierra += p_(suave(pts, tension=0.7), "#4fae5c", 6)
    tierra += p_("M 210 1160 Q 420 1090 560 1150 M 560 1040 Q 700 1010 850 1100", borde=16, color="#eaf8ff", op=0.8)
    medio = ""
    mitad_a = en(0, 0, anillo(u + "a", 512, 500, 330, 150, 58, -14, "delante"))
    mitad_b = en(0, 0, anillo(u + "b", 512, 500, 330, 150, 58, -14, "atras"))
    medio += mueve(mitad_b, [0, 0.45, d], ["0 0", "0 0", "-90 -90"], d, SUAVE)
    medio += bola_fuego(512, 500, 150, 0.45, d, u)
    medio += mueve(mitad_a, [0, 0.45, d], ["0 0", "0 0", "70 100"], d, SUAVE)
    for i, (x, y, dx, dy, s) in enumerate(((420, 430, -280, -120, 0.7), (620, 440, 290, -150, 0.6),
                                           (560, 580, 260, 190, 0.8), (440, 590, -300, 160, 0.55),
                                           (520, 390, 40, -240, 0.45))):
        medio += aparece(mueve(fragmento_nave(x, y, s, i * 70), [0, 0.45, d], ["0 0", "0 0", f"{dx} {dy}"], d),
                         0.45, 0.1)
    nave = (p_("M -110 -10 Q -60 -60 30 -52 L 110 -20 Q 130 8 90 20 L -90 24 Z", "#7a8a52", 8)
            + p_("M 20 -44 L 82 -20 L 24 -16 Z", ORO, 5) + p_("M -50 20 L -100 60 L -20 40 Z", "#55613a", 7)
            + elip(-130, 6, 50, 17, "#ffb45a", 0, 0.9, ciclo_attr("rx", [50, 74, 50], 0.25)))
    huye = mueve(en(0, 0, nave, 1.1, 20), [0, 0.3, d * 0.85], ["300 640", "340 660", "690 910"], d, SUAVE)
    esc_ = Capas(f_, medio, "")
    delante = tierra + huye + destello(0.45, "#fff1c0", 0.85, 0.55)
    return Plano("S011", d, esc_, delante=delante, vineta=0.55, foco=(512, 500), t_foto=d * 0.55)


def S012():
    d = DUR["S012"]
    u = "s012"
    esc_ = puente(u, 930, 14, "#221c44")
    circ_r = 2 * math.pi * 250
    reloj = (circ(512, 620, 250, "#0d1634", 9, 0.75)
             + f'<circle cx="512" cy="620" r="250" fill="none" stroke="#24385f" stroke-width="34"/>'
             + f'<g transform="rotate(-90 512 620)"><circle cx="512" cy="620" r="250" fill="none" stroke="#ff5b63" '
             f'stroke-width="34" stroke-dasharray="{f(circ_r)}">'
             f'<animate attributeName="stroke-dashoffset" begin="0.15s" dur="{f(d - 0.6)}s" fill="freeze" '
             f'calcMode="spline" keyTimes="0;1" keySplines="0.3 0 0.5 1" values="0;{f(circ_r * 0.93)}"/></circle></g>')
    for i in range(7):
        a = math.radians(i * 360 / 7 - 90)
        x, y = 512 + 300 * math.cos(a), 620 + 300 * math.sin(a)
        reloj += circ(x, y, 24, "#7fe6ff", 6, 1,
                      f'<animate attributeName="fill" begin="{f(0.3 + i * 0.22)}s" dur="0.15s" fill="freeze" '
                      f'values="#7fe6ff;#ff5b63"/>')
    pose = POSES["de_pie"].con(brazo_a=((14, 10), (10, 18)), brazo_b=((14, 10), (10, 18)), cabeza_baja=8)
    cort = Actor(CORTANA, pose, Vista(giro=10), "neutral",
                 claves=[(0.5, {}), (1.2, {"expresion": "tristeza",
                                           "pose": POSES["de_pie"].con(brazo_b=((20, 30), (-40, 90)), mano_b="abierta",
                                                                       cabeza_baja=16, cabeza_ladeo=9)})],
                 parpadeos=(1.7,))
    c = holo(act(u + "c", cort, Encuadre(512, 1115, 0.84), d), u + "h")
    delante = mueve(reloj, [0, 0.45], ["0 -60", "0 0"], d) + consola(u, 512, 1112, 0.9) + c
    return Plano("S012", d, esc_, delante=delante, rotulos=[rotulo("7 AÑOS", 300, 92, caja="#ff5b63", t=0.3)],
                 vineta=0.65)


def S013():
    d = DUR["S013"]
    u = "s013"
    f_ = cielo(u, [(0, "#120a2e"), (1, "#3a0f36")])
    rnd = random.Random(13)
    m = ""
    for i in range(34):
        x, y = rnd.uniform(-100, 900), rnd.uniform(180, 1350)
        col = rnd.choice(["#ff4d6a", "#3fd8ff", "#c25cff"])
        m += r_(x, y, rnd.uniform(60, 330), rnd.uniform(8, 34), col, 0, 0,
                f'<animate attributeName="opacity" dur="{f(rnd.uniform(0.4, 1.1))}s" repeatCount="indefinite" '
                f'calcMode="discrete" keyTimes="0;0.3;0.5;0.8" values="0.5;0;0.35;0.1"/>', 0.35)
    for x, y in ((150, 420), (830, 560), (170, 1010)):
        tri = (p_("M 0 -70 L 78 62 H -78 Z", "#ff4d6a", 9) + r_(-9, -30, 18, 50, "#ffffff", 0, 6)
               + circ(0, 40, 11, "#ffffff"))
        m += aparece(en(x, y, g(tri, ciclo("scale", ["1", "1.14", "1"], 0.6, x / 900))), 0.15 + x / 2400, 0.15)
    cort = Actor(CORTANA, POSES["de_pie"].con(brazo_a=((100, 30), (196, 16)), brazo_b=((100, 30), (196, 16)),
                                              mano_a="abierta", mano_b="abierta", cabeza_ladeo=-8),
                 Vista(giro=8), "miedo",
                 claves=[(0.6, {}), (1.0, {"expresion": DOLOR_GLITCH,
                                           "pose": POSES["manos_cabeza"].con(cabeza_ladeo=10, cabeza_baja=16)})],
                 parpadeos=())
    esq = cort.esqueleto()
    enc = encuadrar("primer", esq, 512, 0.9, 70)
    c = act(u + "c", cort, enc, d)
    tiembla = g(c, ciclo("translate", ["0 0", "7 -3", "-8 2", "4 4", "0 0"], 0.45))
    cuerpo = holo(tiembla, u + "h", 0.97)
    cortes = f'<defs><g id="{u}yo">{cuerpo}</g>'
    franjas = ((470, 54, 80, 0.55), (710, 40, -100, 0.8), (880, 70, 60, 0.35), (330, 30, -60, 1.1))
    for i, (y, h, _, _) in enumerate(franjas):
        cortes += f'<clipPath id="{u}cl{i}"><rect x="-200" y="{y}" width="1500" height="{h}"/></clipPath>'
    cortes += "</defs>"
    glitch = cortes + f'<use href="#{u}yo"/>'
    for i, (y, h, dx, t) in enumerate(franjas):
        glitch += (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="0.7s" '
                   f'repeatCount="indefinite" calcMode="discrete" keyTimes="0;0.6" values="1;0"/>'
                   f'<g transform="translate({dx} 0)"><g clip-path="url(#{u}cl{i})">'
                   + r_(-200, y, 1500, h, "#210d34") + f'<use href="#{u}yo"/></g></g></g>')
    entra = escala_en(512, 750, glitch, [0, 0.5, d], ["0.86", "1", "1.07"], d)
    esc_ = Capas(f_, m, "")
    return Plano("S013", d, esc_, delante=entra, vineta=0.7, t_foto=d * 0.72)


def S014():
    d = DUR["S014"]
    u = "s014"
    esc_ = esc.desenfocar(puente(u, 940, 16, "#141d3a"), u, 5)
    cort = Actor(CORTANA, POSES["de_pie"].con(cabeza_baja=14, cabeza_ladeo=10), Vista(giro=-24), "tristeza",
                 claves=[(1.6, {}), (2.3, {"mirada": (-0.5, -0.3),
                                           "pose": POSES["de_pie"].con(brazo_a=((20, 40), (30, 80)), mano_a="abierta",
                                                                       cabeza_baja=0, cabeza_ladeo=6)})],
                 parpadeos=(1.1, 3.0))
    c = holo(act(u + "c", cort, Encuadre(660, 1045, 0.82), d), u + "h")
    parpadea = (f'<g><animate attributeName="opacity" dur="1.7s" repeatCount="indefinite" calcMode="discrete" '
                f'keyTimes="0;0.5;0.56;0.64;0.7;0.9" values="0.95;0.35;0.85;0.2;0.75;0.5"/>{c}</g>')
    caen = pixeles(14, 560, 760, 560, 1000, 30, "#bff4ff", 0.1, 2.6, 1.5, (-40, 90), (60, 240), (8, 18))
    # sobre el hombro: el Jefe de espaldas, enorme en primer término, tiende la mano
    jefe = Actor(JEFE, POSES["de_pie"].con(cabeza_giro=8), Vista(giro=152), "neutral",
                 claves=[(1.2, {}), (2.0, {"pose": POSES["de_pie"].con(brazo_b=((76, 20), (96, 40)), mano_b="abierta",
                                                                       cabeza_giro=12, cabeza_baja=10)})],
                 borde=CIAN, parpadeos=(), penumbra=0.18)
    j = act(u + "j", jefe, Encuadre(215, 2010, 2.05), d)
    delante = (consola(u, 660, 1042, 0.95) + parpadea + caen
               + mueve(j, [0, 0.6, d], ["-130 40", "0 0", "34 0"], d))
    return Plano("S014", d, esc_, delante=delante, vineta=0.75, t_foto=d * 0.72)


def S015():
    d = DUR["S015"]
    u = "s015"
    f_ = cielo(u, [(0, "#1a0b22"), (0.55, "#62182e"), (1, "#c2502a")])
    m = ""
    for x in (-60, 1060):
        m += p_(f"M {x} -100 L {x + (150 if x < 0 else -150)} 500 L {x} 1100", borde=60, color="#1a1430")
    m += bola_fuego(820, 420, 190, 0.1, d, u + "a") + bola_fuego(960, 800, 120, 0.5, d, u + "b")
    for i, (x, y, s) in enumerate(((640, 300, 0.7), (900, 240, 0.5), (760, 1010, 0.8))):
        m += mueve(fragmento_nave(x, y, s, i * 50), [0, d], ["0 0", f"{-90 - i * 30} {60 - i * 50}"], d, SUAVE)
    m += p_("M -160 1120 H 1180 V 1700 H -160 Z", "#2a1c30", 9)
    for x in (-60, 260, 600, 940):
        m += p_(f"M {x} 1122 L {x - 90} 1600", borde=8, color="#170f1f")
    esc_ = Capas(f_, m, atm.humo(u, 940, 1250, "#3a2030", 6, 700, 2.8, 2.2)
                 + atm.polvo(15, 40, "#ffcf7a", 250, 1350, 1))
    jefe = Actor(JEFE, POSES["de_rodillas"].con(brazo_a=((40, 20), (70, 40)), mano_a="abierta", cabeza_baja=-8),
                 Vista(giro=52), "neutral", borde=CIAN, parpadeos=())
    j = elip(230, 1180, 160, 26, "#0f0a18", 0, 0.6) + act(u + "j", jefe, Encuadre(225, 1175, 0.82), d)
    escudo = (atm.brillo(u, 540, 720, 230, 600, CIAN, 0.75)
              + p_("M 590 230 Q 800 720 590 1200", borde=40, color=CIAN, op=0.45)
              + p_("M 590 230 Q 800 720 590 1200", borde=15, color="#e8fdff"))
    escudo = escala_en(600, 720, escudo, [0, 0.35, 0.8], ["0.2 0", "0.2 0", "1 1"], d)
    cort = Actor(CORTANA, POSES["de_pie"], Vista(giro=58), "determinacion",
                 claves=[(0.55, {"pose": POSES["empujon"].con(brazo_a=((62, 62), (70, 84)),
                                                             brazo_b=((40, 66), (30, 96)), cabeza_giro=-6)})],
                 parpadeos=())
    c = holo(act(u + "c", cort, Encuadre(490, 1150, 1.05), d), u + "h", 0.97, "#bff4ff", 26)
    tiros = (plasma(1150, 640, 700, 700, PLASMA_MORADO, 0.5, 0.0, 28) + plasma(1150, 900, 690, 800, PLASMA_AZUL, 0.62, 0.3, 24))
    delante = j + escudo + mueve(c, [0, 0.45], ["150 0", "0 0"], d) + tiros + destello(0.55, "#d8f6ff", 0.55, 0.45)
    return Plano("S015", d, esc_, delante=delante, vineta=0.6, t_foto=d * 0.68)


def S016():
    d = DUR["S016"]
    u = "s016"
    f_ = cielo(u, [(0, "#070b22"), (1, "#202a52")]) + estrellas(16, 120) + planeta(u, 940, 260, 170, "#6a86c8", "#1a2450")
    esc_ = Capas(f_, "", atm.polvo(16, 34, "#bff4ff", 250, 1300, 0.7))
    hombros = figura(CUERPO, POSES["de_pie"], 150, 1900, 2.15, u + "b", 56, respira=False)
    yelmo = casco(268, 760, 2.15, u + "y", 56, 6, brillo_t=0.3)
    cort = Actor(CORTANA, POSES["de_pie"].con(cabeza_ladeo=-12, cabeza_baja=8), Vista(giro=-44), "tristeza",
                 claves=[(0.4, {"expresion": "feliz"})], parpadeos=())
    enc = encuadrar("primer", cort.esqueleto(), 730, 0.74, 150)
    c = holo(act(u + "c", cort, enc, d), u + "h")
    # su mano, sobre el visor
    brazo = (p_(capsula((640, 1180), 46, (440, 830), 32), CORTANA.color, 9)
             + p_("M 636 1170 L 448 840", borde=8, color="#e2fdff")
             + circ(426, 806, 46, CORTANA.piel, 9))
    for dx, dy in ((-70, -40), (-44, -76), (-4, -88), (36, -66)):
        brazo += p_(capsula((426, 806), 17, (426 + dx, 806 + dy), 13), CORTANA.piel, 7)
    brazo += circ(426, 806, 36, CORTANA.piel)
    mano_ = holo(brazo, u + "m", 0.96, CIAN, 12)
    # se borra de abajo arriba, a cuadros
    rnd = random.Random(61)
    huecos = ""
    lado = 52
    for fila in range(0, 22):
        y = 1500 - fila * lado
        for col in range(-5, 13):
            x = 560 + col * lado
            t = 0.5 + fila / 19 * (d - 0.5) + rnd.uniform(-0.2, 0.35)
            huecos += (f'<rect x="{x}" y="{y}" width="{lado + 1}" height="{lado + 1}" fill="#000000" opacity="0">'
                       f'<animate attributeName="opacity" begin="{f(max(0.05, t))}s" dur="0.1s" fill="freeze" '
                       f'values="0;1"/></rect>')
    mascara = (f'<mask id="{u}px" maskUnits="userSpaceOnUse" x="-200" y="-200" width="1500" height="1900">'
               f'<rect x="-200" y="-200" width="1500" height="1900" fill="#ffffff"/>{huecos}</mask>')
    cuerpo = f'<defs>{mascara}</defs><g mask="url(#{u}px)">{c}{mano_}</g>'
    vuelan = ""
    for k in range(6):
        y = 1330 - k * 150
        vuelan += pixeles(160 + k, 540, 930, y - 80, y + 70, 30, "#bff4ff" if k % 2 else "#5fc8ff",
                          0.3 + k / 7 * (d - 0.8), 0.6 + k / 7 * (d - 0.6), 1.2, (-60, 160), (-340, -80), (14, 40))
    delante = (mueve(hombros + yelmo, [0, 0.6], ["-60 0", "0 0"], d) + atm.brillo(u, 720, 700, 320, 440, CIAN, 0.45)
               + cuerpo + vuelan)
    return Plano("S016", d, esc_, delante=delante, vineta=0.65, t_foto=d * 0.5)


def S017():
    d = DUR["S017"]
    u = "s017"
    f_ = cielo(u, [(0, "#16233a"), (1, "#3a5570")])
    m = ""
    for x in range(-160, 1200, 190):
        m += r_(x, -200, 176, 1150, "#2c4560", 6, 14) + r_(x + 24, 360, 128, 12, "#8fe8ff", 0, 6, "", 0.6)
    m += p_("M -160 180 H 1180", borde=46, color="#1b2b42") + r_(-160, 1040, W + 320, 700, "#1f2a3e", 8)
    m += (atm.brillo(u, 512, 200, 420, 260, "#f2fbff", 0.85) + p_("M 390 200 L 180 1100 H 844 L 634 200 Z", "#eaf8ff",
                                                                  op=0.1) + elip(512, 196, 150, 42, "#f2fbff", 8))
    m += elip(512, 1180, 330, 70, "#4a5a7a", 9) + elip(512, 1158, 270, 52, "#6c7fa4", 7)
    for x, y in ((150, 900), (874, 900)):
        m += r_(x - 70, y, 140, 190, "#3a4d6e", 9, 14) + r_(x - 50, y + 20, 100, 66, "#0d2038", 6, 8)
        m += p_(f"M {x - 42} {y + 56} l 18 0 l 10 -24 l 16 40 l 12 -16 l 24 0", borde=6, color="#6dffa0")
    esc_ = Capas(f_, m, atm.humo(u, 130, 1330, "#cfe8ff", 5, 340, 2.6, 1.3) + atm.humo(u, 900, 1330, "#cfe8ff", 5, 340, 3.0, 1.3))
    base = JOHN.con(accesorios=("armadura",))
    actor = Actor(base, POSES["de_pie"].con(cabeza_baja=4), Vista(giro=180), "neutral",
                  claves=[(1.0, {}), (2.0, {"pose": POSES["de_pie"].con(cabeza_baja=16, cabeza_ladeo=6)})],
                  parpadeos=())
    enc = Encuadre(512, 1255, 1.12)
    j = act(u + "j", actor, enc, d)
    hx, hy = enc.punto(actor.esqueleto().marca("cabeza"))

    def garra(x0, y0, x1, y1, lado):
        codo = ((x0 + x1) / 2 + lado * 60, (y0 + y1) / 2 - 80)
        out = ""
        for a, b in (((x0, y0), codo), (codo, (x1, y1))):
            out += p_(f"M {a[0]} {a[1]} L {b[0]} {b[1]}", borde=50) + p_(f"M {a[0]} {a[1]} L {b[0]} {b[1]}", borde=32,
                                                                          color="#e8a93a")
        out += circ(codo[0], codo[1], 32, "#8a93a4", 9) + circ(x1, y1, 30, "#8a93a4", 9)
        out += p_(f"M {x1} {y1 - 26} q {-lado * 60} -6 {-lado * 62} 34 M {x1} {y1 + 26} q {-lado * 60} 14 {-lado * 62} -14",
                  borde=20, color="#aeb6c6")
        return out

    # el casco sube agarrado por los brazos del taller
    yelmo = casco(hx, hy - 4, 1.2, u + "y", 180)
    brazos = garra(-90, 420, hx - 140, hy - 4, -1) + garra(1114, 420, hx + 140, hy - 4, 1)
    sube = mueve(yelmo + brazos, [0, 0.45, 1.8], ["0 0", "0 0", "0 -205"], d, SUAVE)
    placa = (p_("M -60 -36 Q 0 -66 60 -36 L 50 40 H -50 Z", OLIVA, 9) + p_("M -30 -20 H 30", borde=10,
                                                                             color=claro(OLIVA, 0.2)))
    fuera = (mueve(garra(-90, 820, 190, 860, -1) + en(220, 870, placa, 1.2, -30), [0, 0.3, 2.2],
                   ["170 0", "150 0", "-60 -40"], d, SUAVE)
             + mueve(garra(1114, 830, 834, 870, 1) + en(804, 880, placa, 1.2, 30), [0, 0.4, 2.4],
                     ["-170 0", "-150 0", "60 -40"], d, SUAVE))
    delante = j + fuera + sube + destello(0.45, "#eaf8ff", 0.4, 0.4)
    return Plano("S017", d, esc_, delante=delante, vineta=0.75, t_foto=1.9)


def _ojo_cerca(u, cx, cy, lado, d):
    """Un ojo grande, cansado, con párpado pesado y la pupila que tiembla."""
    xi, xo = cx - lado * 118, cx + lado * 128
    alm = (f"M {xi} {cy + 8} C {cx - lado * 70} {cy - 78} {cx + lado * 70} {cy - 62} {xo} {cy + 20} "
           f"C {cx + lado * 64} {cy + 72} {cx - lado * 60} {cy + 76} {xi} {cy + 8} Z")
    iris = (circ(cx, cy + 14, 52, "#4f7fa6", 8) + circ(cx, cy + 14, 28, TINTA) + circ(cx - 18, cy - 4, 13, "#ffffff")
            + circ(cx + 22, cy + 30, 6, "#ffffff")
            + aparece(r_(cx + 8, cy - 8, 11, 11, CIAN) + r_(cx + 26, cy - 18, 8, 8, CIAN) + r_(cx + 30, cy + 2, 6, 6, CIAN),
                      0.9, 0.4))
    iris = g(iris, ciclo("translate", ["0 0", "3 1", "-2 2", "1 -1", "0 0"], 0.9, lado * 0.1))
    parpado = (f"M {xi - lado * 8} {cy + 12} C {cx - lado * 70} {cy - 80} {cx + lado * 70} {cy - 64} {xo + lado * 8} {cy + 24}"
               f" C {cx + lado * 70} {cy - 34} {cx - lado * 60} {cy - 32} {xi - lado * 8} {cy + 12} Z")
    return (f'<clipPath id="{u}o{lado + 1}"><path d="{alm}"/></clipPath>'
            + p_(alm, "#f6eee8") + f'<g clip-path="url(#{u}o{lado + 1})">{iris}'
            + p_(f"M {xi} {cy + 40} Q {cx} {cy + 92} {xo} {cy + 44} L {xo} {cy + 90} L {xi} {cy + 90} Z", "#d88a8a",
                 op=0.6)
            + "</g>" + p_(alm, borde=10)
            + p_(parpado, "#dbb7a4", 9)
            + p_(f"M {cx - lado * 90} {cy + 92} Q {cx} {cy + 122} {cx + lado * 100} {cy + 90}", borde=10,
                 color="#9a6a7e", op=0.75)
            + p_(f"M {cx - lado * 70} {cy + 116} Q {cx + lado * 5} {cy + 138} {cx + lado * 70} {cy + 118}", borde=6,
                 color="#9a6a7e", op=0.5))


def S018():
    d = DUR["S018"]
    u = "s018"
    f_ = cielo(u, [(0, "#0b1224"), (1, "#1c2a44")]) + atm.brillo(u, 512, 660, 620, 520, "#9fd8ff", 0.35)
    piel = "#ecd2bf"
    # la cara: solo la franja de los ojos, entre el casco y el cuello de la armadura
    cara_ = (p_("M 132 380 H 892 L 870 930 H 154 Z", piel, 10)
             + p_("M 700 380 H 892 L 870 930 H 660 Q 760 660 700 380 Z", "#c99f92", op=0.6)
             + _ojo_cerca(u, 332, 700, -1, d) + _ojo_cerca(u, 692, 700, 1, d)
             + p_("M 196 640 Q 290 560 462 618", borde=34, color="#5b4534")
             + p_("M 828 640 Q 734 560 562 618", borde=34, color="#5b4534")
             + p_("M 494 620 q -6 -40 4 -70 M 532 620 q 6 -40 -4 -70", borde=7, color="#a87868")
             + p_("M 506 700 Q 486 820 470 860 Q 512 896 556 862", borde=9, color="#a87868")
             + p_("M 742 540 L 796 648", borde=11, color="#b8776a")
             + p_("M 750 570 l 30 -16 M 770 610 l 30 -16", borde=6, color="#b8776a"))
    lagrima = ("M 0 -34 C 8 -14 24 2 24 18 C 24 34 13 44 0 44 C -13 44 -24 34 -24 18 C -24 2 -8 -14 0 -34 Z")
    gota = en(392, 772, aparece(g(p_(lagrima, "#bfe3ff", 7) + circ(-8, 14, 6, "#ffffff"),
                                  transforma("translate", [0, 1.4, d], ["0 0", "0 0", "-10 118"], d, ARRANCA)), 1.0, 0.4))
    agua = aparece(p_("M 250 752 Q 330 790 424 752", borde=13, color="#cdeaff"), 0.8, 0.5, 0.95)
    # párpados que bajan en un parpadeo lento
    cierra = ""
    for cx in (332, 692):
        cid = f"{u}p{cx}"
        cierra += (f'<clipPath id="{cid}"><path d="M {cx - 126} 708 C {cx - 70} 622 {cx + 70} 622 {cx + 126} 712 '
                   f'C {cx + 70} 776 {cx - 70} 776 {cx - 126} 708 Z"/></clipPath><g clip-path="url(#{cid})">'
                   f'<rect x="{cx - 130}" y="460" width="260" height="170" fill="#dbb7a4" stroke="{TINTA}" '
                   f'stroke-width="12"><animate attributeName="y" dur="{f(d)}s" fill="freeze" keyTimes="0;0.6;0.7;0.82;1" '
                   f'values="450;450;610;450;450"/></rect></g>')
    # casco levantado arriba y gorjal abajo
    arriba = (p_("M 90 200 Q 512 70 934 200 L 960 420 L 884 480 L 870 540 L 824 470 Q 512 420 200 470 L 154 540 "
                 "L 140 480 L 64 420 Z", OLIVA, 12)
              + p_("M 640 112 Q 830 140 934 200 L 960 420 L 884 480 L 870 540 L 824 470 L 700 450 Z", OLIVA_OSC)
              + p_("M 176 322 Q 512 230 848 322 L 824 432 Q 512 376 200 432 Z", "#f3a626", 10)
              + p_("M 214 340 Q 420 278 560 280", borde=16, color="#fff0a8")
              + p_("M 440 108 H 584 L 564 226 H 460 Z", claro(OLIVA, 0.1), 9))
    abajo = (p_("M 60 830 Q 140 940 330 952 L 436 912 H 588 L 694 952 Q 884 940 964 830 L 1060 1700 H -40 Z", OLIVA, 12)
             + p_("M 290 1010 Q 512 1060 734 1010 L 700 1150 Q 512 1190 324 1150 Z", claro(OLIVA, 0.1), 10)
             + p_("M 694 952 Q 884 940 964 830 L 1060 1700 H 700 Z", OLIVA_OSC, op=0.8)
             + p_("M 410 1064 v 60 M 470 1074 v 68 M 554 1074 v 68 M 614 1064 v 60", borde=14, color=OLIVA_OSC))
    casco_sube = mueve(arriba, [0, 0.6], ["0 250", "0 0"], d, SUAVE)
    cuerpo = cara_ + agua + cierra + gota + casco_sube + abajo
    zoom = escala_en(512, 700, cuerpo, [0, d], ["1", "1.1"], d, "0.3 0.1 0.4 1")
    esc_ = Capas(f_, "", "")
    return Plano("S018", d, esc_, delante=zoom, vineta=0.85, camara=0,
                 atmosfera=atm.polvo(18, 18, "#cfe8ff", 260, 1250, 0.6), t_foto=d * 0.55)


def S019():
    d = DUR["S019"]
    u = "s019"
    f_ = cielo(u, [(0, "#050816"), (0.6, "#0f1838"), (1, "#16244a")])
    m = ""
    for x in range(-120, 1200, 176):
        m += r_(x, -200, 124, 1250, "#101a38", 6, 10)
        m += r_(x + 54, 260 + (x % 3) * 60, 16, 420, CIAN, 0, 8, ciclo_attr("opacity", [0.1, 0.5, 0.1], 2.2, x / 500), 0.3)
    m += r_(-160, 1040, W + 320, 700, "#0b1128", 8)
    for x in (-400, -40, 240, 512, 784, 1064, 1420):
        m += p_(f"M {512 + (x - 512) * .25} 1044 L {x} 1700", borde=5, color="#1c2a52")
    m += elip(600, 1120, 240, 56, "#24345f", 9) + elip(600, 1108, 150, 32, CIAN, 6)
    columna = (p_("M 480 1108 L 360 -100 H 840 L 720 1108 Z", CIAN, op=0.14)
               + p_("M 545 1108 L 500 -100 H 700 L 655 1108 Z", "#dffcff", op=0.14)
               + atm.brillo(u, 600, 1110, 300, 90, CIAN, 0.95))
    esc_ = Capas(f_, m, atm.niebla(u, 19, 1200, "#4f9ac8", 0.4, 5) + atm.polvo(19, 30, "#bff4ff", 250, 1300, 0.8))
    cort = Actor(CORTANA, POSES["de_pie"].con(brazo_a=((40, 8), (30, 20)), brazo_b=((40, 8), (30, 20)),
                                             mano_a="abierta", mano_b="abierta", cabeza_baja=16),
                 Vista(giro=-8), "neutral",
                 claves=[(1.6, {}), (2.4, {"pose": POSES["de_pie"].con(brazo_a=((46, 10), (40, 24)),
                                                                      brazo_b=((46, 10), (40, 24)),
                                                                      mano_a="abierta", mano_b="abierta",
                                                                      cabeza_baja=-2), "mirada": (-0.3, 0.3)})],
                 parpadeos=())
    c = holo(act(u + "c", cort, Encuadre(600, 1010, 0.86), d), u + "h", 0.97, CIAN, 24)
    nace = escala_en(600, 960, aparece(c, 0.7, 0.5), [0, 0.7, 1.5], ["0.5 1.3", "0.5 1.3", "1 1"], d)
    junta = pixeles(19, 500, 700, 380, 930, 130, "#bff4ff", 0.05, 1.0, 1.0, (-420, 320), (-260, 420), (10, 30), True)
    jefe = Actor(JEFE, POSES["de_pie"].con(cabeza_baja=14), Vista(giro=158), "neutral",
                 claves=[(1.0, {}), (1.8, {"pose": POSES["de_pie"].con(cabeza_baja=-18)})], borde=CIAN, parpadeos=())
    j = elip(215, 1232, 110, 18, "#04060f", 0, 0.7) + act(u + "j", jefe, Encuadre(215, 1230, 0.56), d)
    delante = columna + vaiven(nace, 0, 16, 2.4) + junta + j
    return Plano("S019", d, esc_, delante=delante,
                 rotulos=[rotulo("MESES DESPUÉS", 300, 74, t=0.25)], vineta=0.75, t_foto=d * 0.78)


def S020():
    d = DUR["S020"]
    u = "s020"
    f_ = cielo(u, [(0, "#05061c"), (0.6, "#1a1c66"), (1, "#3b2a8a")])
    rnd = random.Random(20)
    m = ""
    for i in range(26):
        x = rnd.uniform(-100, 1100)
        y0 = rnd.uniform(200, 900)
        m += (f'<path d="M {f(x)} 1600 V {f(y0 + 200)} l {rnd.choice((-60, 60))} -60 V {f(y0)}" fill="none" '
              f'stroke="#7d8cff" stroke-width="6" stroke-dasharray="90 70" opacity="0.45">'
              + ciclo_attr("stroke-dashoffset", [320, 0], rnd.uniform(1.0, 2.2), curvas="0 0 1 1") + "</path>"
              + circ(x + 0, y0, 9, "#bfc8ff", 0, 0.6))
    cort = Actor(CORTANA_FRIA, POSES["de_pie"].con(cabeza_baja=12), Vista(giro=-12, picado=-10), ROTA,
                 claves=[(0.9, {}), (1.6, {"expresion": FRIA, "pose": POSES["de_pie"].con(cabeza_baja=-2,
                                                                                         cabeza_ladeo=-9)})],
                 parpadeos=(), borde="#c9f4ff", luz=1)
    enc = encuadrar("primer", cort.esqueleto(), 512, 1.0, 90)
    c = holo(act(u + "c", cort, enc, d), u + "h", 0.97, "#8a9bff", 30)
    entra = escala_en(512, 760, mueve(c, [0, 0.6], ["0 90", "0 0"], d), [0, d], ["0.94", "1.08"], d, "0.3 0.1 0.4 1")
    esc_ = Capas(f_, m, atm.polvo(20, 30, "#aab6ff", 250, 1300, 0.8))
    return Plano("S020", d, esc_, delante=entra, vineta=0.8, t_foto=d * 0.75)


def _cara_cielo(uid, x, y, s, expr=FRIA):
    cab = figura(CORTANA_FRIA, POSES["de_pie"], 0, 0, 1.0, uid, 0, expr, respira=False)
    return holo(en(x, y, cab, s), uid + "h", 1.0, "#8a9bff", 22)


def S021():
    d = DUR["S021"]
    u = "s021"
    f_ = cielo(u, [(0, "#1d0612"), (0.45, "#8a1c2c"), (0.66, "#e85a32")]) + estrellas(21, 40, -100, 400)
    rostro = _cara_cielo(u + "c", 512, 1760, 2.05)
    cielo_cara = (f'<defs><linearGradient id="{u}fade" x1="0" y1="0" x2="0" y2="1">'
                  f'<stop offset="0.48" stop-color="#fff"/><stop offset="0.62" stop-color="#000"/></linearGradient>'
                  f'<mask id="{u}fm" maskUnits="userSpaceOnUse" x="-200" y="-200" width="1500" height="1900">'
                  f'<rect x="-200" y="-200" width="1500" height="1900" fill="url(#{u}fade)"/></mask></defs>'
                  f'<g mask="url(#{u}fm)">{rostro}</g>')
    f_ += aparece(cielo_cara, 0.15, 0.9, 0.82)
    m = esc.edificios(1090, 12, 90, 300, "#2a0f22", "#ffb45a", 0.16)
    m += r_(-160, 1086, W + 320, 600, "#1c0a18", 8)
    maq = (mueve(guardian(u + "a", 170, 760, 0.72, 0.2), [0, d], ["0 230", "0 -20"], d, "0.3 0.2 0.5 1")
           + mueve(guardian(u + "b", 852, 800, 0.72, 0.9), [0, d], ["0 300", "0 -30"], d, "0.3 0.2 0.5 1")
           + mueve(guardian(u + "c2", 512, 940, 0.5, 0.5), [0, d], ["0 260", "0 0"], d, "0.3 0.2 0.5 1"))
    rayos = ""
    for x0, x1, t in ((170, 80, 1.0), (852, 930, 1.5), (512, 470, 2.1)):
        linea = p_(f"M {x0} 780 L {x1} 1100", borde=20, color=CIAN, op=0.8) + p_(f"M {x0} 780 L {x1} 1100", borde=7,
                                                                               color="#ffffff")
        rayos += aparece(linea + atm.brillo(u, x1, 1100, 110, 70, CIAN, 0.95), t, 0.2)
    esc_ = Capas(f_, m, atm.niebla(u, 21, 1200, "#e8603a", 0.4, 5))
    return Plano("S021", d, esc_, delante=maq + rayos, vineta=0.6, t_foto=d * 0.75)


def S022():
    d = DUR["S022"]
    u = "s022"
    f_ = cielo(u, [(0, "#05071f"), (0.55, "#22206a"), (0.8, "#8a3a6a")]) + estrellas(22, 130, -100, 800)
    m = (mueve(guardian(u + "a", 130, 620, 0.42, 0.1), [0, d], ["0 40", "0 -20"], d, SUAVE)
         + mueve(guardian(u + "b", 910, 560, 0.36, 0.8), [0, d], ["0 30", "0 -30"], d, SUAVE))
    cort = Actor(CORTANA_FRIA, POSES["de_pie"].con(cabeza_baja=14), Vista(giro=-6, picado=-8), FRIA,
                 claves=[(1.0, {}), (1.9, {"pose": POSES["senalar"].con(brazo_b=((30, 60), (16, 84)), mano_b="abierta",
                                                                        cabeza_baja=16)})], parpadeos=())
    c = holo(act(u + "c", cort, Encuadre(560, 1680, 1.78), d), u + "h", 0.9, "#8a9bff", 28)
    gigante = mueve(c, [0, 1.0, d], ["0 110", "0 0", "0 -20"], d)
    roca = p_("M -160 1210 Q 90 1100 300 1150 L 520 1120 Q 640 1180 760 1280 L 1180 1330 V 1700 H -160 Z", "#0d0c20", 9)
    jefe = Actor(JEFE, POSES["de_pie"], Vista(giro=172), "neutral",
                 claves=[(0.9, {}), (1.6, {"pose": POSES["decidido"].con(cabeza_baja=-12)})], borde="#8a9bff",
                 parpadeos=())
    j = act(u + "j", jefe, Encuadre(280, 1205, 0.62), d)
    esc_ = Capas(f_, m + gigante, atm.polvo(22, 36, "#bfc8ff", 250, 1300, 0.8))
    return Plano("S022", d, esc_, delante=roca + j, rotulos=[rotulo("¿Y TÚ?", 300, 92, t=1.6)], vineta=0.65,
                 t_foto=d * 0.75)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 23)}


# ================================================================ hojas de reparto

HOJAS = ("jefe", "cortana", "alien")


def hoja_personaje(nombre):
    suelo = 1280
    extra = ""
    if nombre == "jefe":
        cuerpo = (figura(JEFE, POSES["decidido"], 420, suelo, 1.24, "hje", 10)
                  + figura(NINO, POSES["de_pie"], 830, suelo, 0.66, "hni", -14, "neutral"))
        sombras = ((420, 250), (830, 90))
    elif nombre == "cortana":
        cuerpo = holo(figura(CORTANA, POSES["hablar"], 512, suelo, 1.36, "hco", 8, "feliz"), "hcoh", 0.97, CIAN, 16)
        sombras = ((512, 200),)
        extra = ""
    else:
        cuerpo = (figura(ELITE, POSES["decidido"], 390, suelo, 1.18, "hel", 14, "furia")
                  + _grunt(800, suelo, 0.74, "hgr", -18, "miedo"))
        sombras = ((390, 250), (800, 130))
    suelos = "".join(f'<ellipse cx="{x}" cy="1290" rx="{rx}" ry="30" fill="#cfd3dc"/>' for x, rx in sombras)
    fondo = "#1c2448" if nombre == "cortana" else "#eef0f4"
    if nombre == "cortana":
        suelos = '<ellipse cx="512" cy="1290" rx="220" ry="34" fill="#2f4a7a"/>'
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{fondo}"/>{suelos}{cuerpo}{extra}</svg>')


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
            print(k, "ok", flush=True)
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
