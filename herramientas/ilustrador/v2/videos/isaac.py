"""
«Dead Space: la historia de Isaac Clarke»: 21 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/isaac.py                  # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/isaac.py S009 isaac hoja  # algo suelto

Salida: data/ilustraciones/dead_space_la_historia_de_isaac/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
Terror en clave cartoon: los cortes son destellos y siluetas que caen.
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
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, suave, capsula,  # noqa: E402
                     escribir, transforma, ciclo, ciclo_attr, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "dead_space_la_historia_de_isaac"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-02" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r_ = esc._rect
p_ = esc._path
grad = esc._grad
Capas = esc.Capas

AZUL = "#4fd8ff"
VERDE = "#5cff8a"
ROJO = "#ff2d3f"
TRAJE = "#8d6f4d"
TRAJE_OSC = "#4c3b2c"
OXIDO = "#a8542a"


# ================================================================ reparto

ISAAC = Personaje("isaac", piel="#e6b794", pelo=("corto", "#5a3b24"), ojos="#4f6f86", superior="ingeniero",
                  color=TRAJE, pantalon="#5a4a39", zapatos="#2f2a26", mandibula="cuadrada", corpulencia=1.3,
                  accesorios=("casco_isaac", "traje"))
ISAAC_SIN = ISAAC.con(nombre="isaac_sin", barba="completa", accesorios=("traje",))
NICOLE = Personaje("nicole", piel="#f1c9ae", pelo=("mono", "#6b3c22"), ojos="#3f6b4f", superior="medica",
                   color="#e8eef2", interior="#3fa6a0", pantalon="#3c8f8c", zapatos="#d8dee4",
                   mandibula="fina", corpulencia=0.86, accesorios=("pestanas",))
NICOLE_MONSTRUO = NICOLE.con(nombre="nicole_m", piel="#b9c0ab", ojos="#ffd23f", accesorios=("ojeras", "venas"))
TRIPULANTE = Personaje("tripulante", piel="#d9a989", pelo=("rapado", "#2b1f18"), superior="ingeniero",
                       color="#51606b", pantalon="#384650", zapatos="#1c2024", corpulencia=1.05,
                       accesorios=())

LLORA = replace(cara.EXPRESIONES["tristeza"], parpado=0.22, boca_ancho=30, boca_arriba=-7, boca_abajo=12,
                dientes=0.4, lagrima=1, ceja_int=-22)
SUPLICA = replace(LLORA, boca_abajo=20, pupila=0.8, parpado=0.08)
DESPIDE = replace(cara.EXPRESIONES["tristeza"], parpado=0.34, boca_ancho=32, comisura_a=-6, comisura_b=-6,
                  boca_abajo=10, dientes=0.7, lagrima=1)
GUIA = replace(cara.EXPRESIONES["neutral"], comisura_a=-7, comisura_b=-7, ceja_arco=10, parpado=0.18)
ALIVIO = replace(cara.EXPRESIONES["neutral"], parpado=1.0, boca_ancho=24, boca_arriba=-4, boca_abajo=13,
                 ceja_int=-10, ceja_ext=4)
MONSTRUO = replace(cara.EXPRESIONES["furia"], boca_ancho=50, boca_arriba=-20, boca_abajo=48, apretados=0,
                   dientes=1, pupila=0.45, parpado=0.05)


# ================================================================ rasgos que la librería no trae

cara._PELOS["mono"] = (15, -58, 10)
_cabeza_base = cara.cabeza
_accesorios_base = cara._accesorios
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna

# instante en que la barra de vida de la espalda pierde un segmento, por actor
VIDA = {}

_CASCO_F = [(0, -130), (62, -120), (108, -82), (122, -20), (112, 46), (94, 96), (52, 122), (0, 130),
            (-52, 122), (-94, 96), (-112, 46), (-122, -20), (-108, -82), (-62, -120)]
_CASCO_P = [(-4, -132), (58, -118), (100, -80), (122, -30), (118, 30), (108, 84), (76, 116), (28, 124),
            (-24, 114), (-68, 100), (-104, 56), (-118, -8), (-108, -72), (-66, -118)]


def casco_nodo(psi, uid, o, color=TRAJE):
    """El casco: cúpula abombada, careta y tres rendijas azules en rejilla."""
    s, c = math.sin(psi), math.cos(psi)
    w = abs(s) ** 1.4
    perfil = _CASCO_P if s >= 0 else [(-x, y) for x, y in [_CASCO_P[0]] + _CASCO_P[:0:-1]]
    sil = suave([(a + (b - a) * w, u + (v - u) * w) for (a, u), (b, v) in zip(_CASCO_F, perfil)], tension=0.75)
    ver = 1 if c > -0.25 else 0
    cx = 76 * s
    k = 0.5 + 0.5 * max(0.0, c)

    def poli(pts):
        return "M " + " L ".join(f"{f(cx + x * k)} {f(y)}" for x, y in pts) + " Z"

    careta = [(-90, -66), (-40, -86), (40, -86), (90, -66), (96, 30), (62, 92), (22, 106), (-22, 106),
              (-62, 92), (-96, 30)]
    rendijas = []
    for y, ancho, alto in ((-46, 76, 19), (-10, 70, 19), (26, 58, 19)):
        d = poli([(-ancho, y), (-10, y + 5), (10, y + 5), (ancho, y), (ancho - 8, y + alto),
                  (0, y + alto + 6), (-ancho + 8, y + alto)])
        rendijas += [
            N("path", d=d, fill="none", stroke=AZUL, stroke_width=15, stroke_linejoin="round",
              opacity=0.34 * ver, extra=ciclo_attr("stroke-width", [12, 24, 12], 1.6)),
            N("path", d=d, fill="#9eeeff", stroke=TINTA, stroke_width=o * 0.55, stroke_linejoin="round",
              opacity=ver),
        ]
    rejas = " ".join(f"M {f(cx + x * k)} -52 L {f(cx + x * k)} 52" for x in (-34, 0, 34))
    atras = 1 if c < -0.25 else 0
    nx = -30 * s
    nuca = [
        N("path", d=f"M {f(nx - 70)} -40 Q {f(nx)} -66 {f(nx + 70)} -40 L {f(nx + 62)} 62 Q {f(nx)} 92 "
                    f"{f(nx - 62)} 62 Z", fill=oscuro(color, 0.2), stroke=TINTA, stroke_width=o,
          stroke_linejoin="round", opacity=atras),
        N("path", d=f"M {f(nx)} -118 L {f(nx)} -56", fill="none", stroke=TINTA, stroke_width=o * 0.9, opacity=atras),
        N("path", d=" ".join(f"M {f(nx - 36)} {y} L {f(nx + 36)} {y}" for y in (-14, 12, 38)), fill="none",
          stroke="#2a2521", stroke_width=o * 2, stroke_linecap="round", opacity=atras),
    ]
    orejas = []
    for lado in (-1, 1):
        a = lado * 1.62 + psi
        ox = 112 * math.sin(a)
        rx = 11 + 18 * abs(s)
        v = 1 if math.cos(a) > -0.25 else 0
        orejas.append(N("ellipse", cx=ox, cy=16, rx=rx, ry=34, fill=oscuro(color, 0.3), stroke=TINTA,
                        stroke_width=o, opacity=v))
        orejas.append(N("ellipse", cx=ox, cy=16, rx=rx * 0.42, ry=12, fill="#9eeeff", opacity=v))
    return G(
        N("path", d=sil, fill=color, stroke=TINTA, stroke_width=o * 1.35, stroke_linejoin="round"),
        N("path", d=f"M {f(-66 + 30 * s)} -108 Q {f(30 * s)} -138 {f(66 + 30 * s)} -108", fill="none",
          stroke=claro(color, 0.35), stroke_width=o * 1.6, stroke_linecap="round"),
        N("path", d=f"M {f(30 * s)} -128 L {f(cx)} -86", fill="none", stroke=TINTA, stroke_width=o * 0.9),
        N("ellipse", cx=-62 + 30 * s, cy=-92, rx=15, ry=9, fill=OXIDO, opacity=0.8),
        N("ellipse", cx=74 * c, cy=70, rx=10, ry=15, fill=OXIDO, opacity=0.7 * abs(c)),
        N("path", d=poli(careta), fill="#2a2521", stroke=TINTA, stroke_width=o, stroke_linejoin="round",
          opacity=ver),
        *rendijas,
        N("path", d=rejas, fill="none", stroke="#2a2521", stroke_width=o * 0.9, opacity=ver),
        N("path", d=f"M {f(cx - 52 * k)} 62 L {f(cx - 34 * k)} 88 M {f(cx + 52 * k)} 62 L {f(cx + 34 * k)} 88",
          fill="none", stroke=claro(color, 0.2), stroke_width=o * 1.2, stroke_linecap="round", opacity=ver),
        *nuca,
        *orejas)


def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    if "casco_isaac" in p.accesorios:
        return casco_nodo(psi, uid, o, p.color)
    return _cabeza_base(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)


def _pelo_detras(p, psi):
    if p.pelo[0] != "mono":
        return _pelo_detras_base(p, psi)
    color = p.pelo[1]
    s, c = math.sin(psi), math.cos(psi)
    x = -92 * s
    y = -108 if c > -0.3 else -40
    return G(N("circle", cx=x, cy=y, r=46, fill=color, stroke=TINTA, stroke_width=7),
             N("path", d=f"M {f(x - 26)} {y - 12} Q {f(x)} {y - 36} {f(x + 24)} {y - 14}", fill="none",
               stroke=claro(color, 0.3), stroke_width=7, stroke_linecap="round"),
             N("path", d=suave([(-104 - 6 * s, -30), (-70, -100), (0 - 10 * s, -118), (70, -100),
                                (104 - 6 * s, -30), (84, 40), (-84, 40)]),
               fill=oscuro(color, 0.15), stroke=TINTA, stroke_width=6))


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
    if "venas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.62, psi, 92)
            extra.append(N("path", d=f"M {f(x)} -52 l {f(-10 * lado)} 16 l {f(4 * lado)} 14 M {f(x + 6 * lado)} 26 "
                                     f"l {f(-16 * lado)} 18 l {f(2 * lado)} 24 M {f(x - 10 * lado)} 44 l {f(-12 * lado)} 4",
                           fill="none", stroke="#5c3a6e", stroke_width=o * 0.8, stroke_linecap="round",
                           opacity=vis))
    return G(_accesorios_base(p, psi, o), *extra)


def _placa(esq, pts, color, o, borde=0.9):
    return rig._forma(esq, pts, color, o * borde / 0.7)


def _columna_vida(esq, uid, o):
    """La columna verde de la espalda: la barra de vida. Solo se ve desde atrás o de lado."""
    g = math.radians(esq.vista.giro)
    ver = 1 if math.cos(g) < 0.45 else 0
    pts = [rig._punto_torso(esq, h, math.pi, 1.22 if math.cos(g) > -0.5 else 1.04)[0]
           for h in (186, 154, 122, 90, 58, 26, -4)]
    piezas = [N("path", d=suave(pts, cerrado=False), fill="none", stroke=TINTA, stroke_width=34,
                stroke_linecap="round", opacity=ver)]
    caida = VIDA.get(uid)
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        d = f"M {f(a[0] + (b[0] - a[0]) * .18)} {f(a[1] + (b[1] - a[1]) * .18)} " \
            f"L {f(a[0] + (b[0] - a[0]) * .82)} {f(a[1] + (b[1] - a[1]) * .82)}"
        apaga = ""
        if caida and i < len(caida):
            apaga = (f'<animate attributeName="stroke" begin="{f(caida[i])}s" dur="0.3s" fill="freeze" '
                     f'values="{VERDE};#ffffff;#23402c"/>')
        piezas.append(N("path", d=d, fill="none", stroke=VERDE, stroke_width=36, stroke_linecap="round",
                        opacity=0.25 * ver))
        piezas.append(N("path", d=d, fill="none", stroke=VERDE, stroke_width=20, stroke_linecap="round",
                        opacity=ver, extra=apaga))
    return G(*piezas)


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    if p.superior == "medica":
        cruz = []
        q, v = rig._punto_torso(esq, 130, 0.62, 1.03)
        cruz.append(N("rect", x=q[0] - 15, y=q[1] - 5, width=30, height=10, fill="#e03a46", opacity=v))
        cruz.append(N("rect", x=q[0] - 5, y=q[1] - 15, width=10, height=30, fill="#e03a46", opacity=v))
        return G(base,
                 rig._forma(esq, [(198, -0.62), (190, 0), (198, 0.62), (128, 0.02)], p.interior, o),
                 rig._trazo(esq, [(200, -0.9), (158, -0.5), (124, 0)], "#9fb0bd", o * 1.4),
                 rig._trazo(esq, [(200, 0.9), (158, 0.5), (124, 0), (-20, 0)], "#9fb0bd", o * 1.4),
                 rig._trazo(esq, [(46, -1.0), (44, -0.66), (46, -0.34)], "#9fb0bd", o * 1.2),
                 *cruz)
    if p.superior != "ingeniero":
        return base
    col, cl, osc = p.color, claro(p.color, 0.16), oscuro(p.color, 0.3)
    frente = math.cos(math.radians(esq.vista.giro)) > -0.2
    capas = [base]
    if frente:
        capas += [
            _placa(esq, [(180, -0.9), (188, 0), (180, 0.9), (116, 0.82), (96, 0), (116, -0.82)], cl, o),
            _placa(esq, [(160, -0.3), (160, 0.3), (132, 0.26), (132, -0.26)], "#2a2521", o, 0.7),
            rig._trazo(esq, [(146, -0.2), (146, 0.2)], AZUL, o * 1.2),
            _placa(esq, [(90, -0.5), (90, 0.5), (34, 0.42), (26, 0), (34, -0.42)], col, o),
            rig._trazo(esq, [(72, -0.34), (72, 0.34)], TINTA, o * 0.8),
            rig._trazo(esq, [(52, -0.34), (52, 0.34)], TINTA, o * 0.8),
            _placa(esq, [(104, -1.0), (112, -0.74), (98, -0.66), (90, -0.92)], OXIDO, o, 0.4),
            _placa(esq, [(70, 0.66), (76, 0.9), (52, 0.98), (48, 0.74)], OXIDO, o, 0.4),
        ]
        for s in (-1, 1):
            for h in (170, 108):
                q, v = rig._punto_torso(esq, h, s * 0.72, 1.04)
                capas.append(N("circle", cx=q[0], cy=q[1], r=6, fill="#d8c49c", stroke=TINTA,
                               stroke_width=o * 0.4, opacity=v))
    else:
        pi = math.pi
        capas += [
            _placa(esq, [(184, pi - 0.95), (192, pi), (184, pi + 0.95), (92, pi + 0.8), (76, pi),
                         (92, pi - 0.8)], cl, o),
            _placa(esq, [(150, pi - 0.85), (150, pi - 0.5), (92, pi - 0.5), (92, pi - 0.85)], osc, o),
            _placa(esq, [(150, pi + 0.5), (150, pi + 0.85), (92, pi + 0.85), (92, pi + 0.5)], osc, o),
            _placa(esq, [(58, pi - 0.6), (62, pi + 0.6), (30, pi + 0.56), (28, pi - 0.56)], OXIDO, o, 0.4),
        ]
    # cinturón ancho y cuello blindado, por delante y por detrás
    centro = 0 if frente else math.pi
    capas += [
        _placa(esq, [(22, centro - 1.4), (26, centro), (22, centro + 1.4), (-16, centro + 1.4), (-20, centro),
                     (-16, centro - 1.4)], osc, o),
        _placa(esq, [(20, centro - 0.24), (20, centro + 0.24), (-14, centro + 0.24), (-14, centro - 0.24)],
               "#c9a557", o, 0.6),
        _columna_vida(esq, uid, o),
    ]
    c = esq.xy(esq._torso((0, 190, 0)))
    anc = 0.55 + 0.45 * p.corpulencia
    capas.append(N("ellipse", cx=c[0], cy=c[1] + 4, rx=64 * anc, ry=22, fill=osc, stroke=TINTA, stroke_width=o))
    return G(*capas)


def _cortadora(M, ang, k, o):
    """La cortadora de plasma: cuerpo amarillo de minero con tres miras azules."""
    cuerpo = (N("path", d="M -6 -20 L 46 -30 L 108 -30 L 122 -18 L 122 14 L 62 18 L 40 46 L 8 40 L 18 12 L -6 8 Z",
                fill="#e0a32b", stroke=TINTA, stroke_width=o, stroke_linejoin="round"),
              N("path", d="M 48 -16 L 104 -16 L 104 0 L 48 2 Z", fill="#3a3f4a", stroke=TINTA, stroke_width=o * .6),
              N("path", d="M 122 -24 L 142 -24 L 142 18 L 122 18 Z", fill="#3a3f4a", stroke=TINTA,
                stroke_width=o * .8))
    miras = [N("circle", cx=142, cy=y, r=7, fill="#bff4ff", stroke=AZUL, stroke_width=4) for y in (-17, -3, 11)]
    return rig.T("translate", f"{f(M[0])} {f(M[1])}",
                 rig.T("rotate", f(math.degrees(ang)), rig.T("scale", f(k), G(*cuerpo, *miras))))


def _brazo(esq, n, o, luz):
    p = esq.p
    if "traje" not in p.accesorios:
        return _brazo_base(esq, n, o, luz)
    # la mano de la librería es de piel: con el traje puesto va enguantada
    esq.p = p.con(piel="#4a3d30")
    base = _brazo_base(esq, n, o, luz)
    esq.p = p
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia

    def entre(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    q1, q2 = entre(h, c, -0.04), entre(h, c, 0.34)
    a, b = entre(c, m, 0.18), entre(c, m, 0.9)
    piezas = [
        base,
        N("path", d=capsula(a, 26 * anc * c[2], b, 25 * anc * m[2]), fill=p.color, stroke=TINTA, stroke_width=o),
        N("path", d=capsula(entre(c, m, 0.34), 7, entre(c, m, 0.72), 7), fill=OXIDO),
        N("circle", cx=c[0], cy=c[1], r=18 * anc * c[2], fill=oscuro(p.color, 0.32), stroke=TINTA,
          stroke_width=o * 0.8),
        N("path", d=capsula((q1[0], q1[1] - 8), 40 * anc * h[2], q2, 28 * anc * h[2]), fill=claro(p.color, 0.1),
          stroke=TINTA, stroke_width=o),
        N("circle", cx=q1[0], cy=q1[1] - 14, r=8, fill="#d8c49c", stroke=TINTA, stroke_width=o * 0.4),
    ]
    ang = math.atan2(m[1] - c[1], m[0] - c[0])
    if "cortadora" in p.accesorios and n == "b":
        piezas.append(_cortadora((m[0], m[1]), ang, 1.25 * m[2], o))
    return G(*piezas)


def _pierna(esq, n, o, luz):
    p = esq.p
    base = _pierna_base(esq, n, o, luz)
    if "traje" not in p.accesorios:
        return base
    c, rod, t = (esq.proy(q) for q in esq.piernas3[n])

    def entre(a, b, k):
        return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)

    anc = 0.55 + 0.45 * p.corpulencia
    return G(
        base,
        N("path", d=capsula(entre(c, rod, 0.2), 31 * anc * c[2], entre(c, rod, 0.7), 27 * anc * rod[2]),
          fill=p.color, stroke=TINTA, stroke_width=o),
        N("path", d=capsula(entre(rod, t, 0.2), 27 * anc * rod[2], entre(rod, t, 0.98), 30 * anc * t[2]),
          fill=oscuro(p.color, 0.18), stroke=TINTA, stroke_width=o),
        N("path", d=capsula(entre(rod, t, 0.36), 7, entre(rod, t, 0.66), 6), fill=OXIDO),
        N("circle", cx=rod[0], cy=rod[1], r=20 * anc * rod[2], fill=claro(p.color, 0.14), stroke=TINTA,
          stroke_width=o))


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
    """Un personaje sin gesto (figurantes, hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def act(uid, actor, enc, dur):
    """El SVG de un actor, para envolverlo en los grupos que haga falta."""
    return Plano(uid, dur)._actor(0, actor, enc)


def cielo(uid, paradas, y1=H + 200):
    return grad(f"{uid}cielo", paradas) + r_(-160, -200, W + 320, y1 + 200, f"url(#{uid}cielo)")


def estrellas(semilla, n=110, y0=-100, y1=1500, brillan=14):
    rnd = random.Random(semilla)
    out = []
    for i in range(n):
        x, y = rnd.uniform(-100, W + 100), rnd.uniform(y0, y1)
        rad = rnd.uniform(1.2, 3.4)
        extra = ciclo_attr("opacity", [1, 0.2, 1], rnd.uniform(1.2, 3), rnd.uniform(0, 2)) if i < brillan else ""
        out.append(circ(x, y, rad * (1.6 if i < brillan else 1), "#ffffff", 0, rnd.uniform(0.4, 0.95), extra))
    return "".join(out)


def silueta_oscura(svg, uid, color="#0b0716", op=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    m = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1700" height="2200" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def azulado(svg, uid, op=0.95):
    """Tinte de holograma: un solo feColorMatrix, barato de montar."""
    return (f'<filter id="{uid}az" filterUnits="userSpaceOnUse" x="-400" y="-400" width="1900" height="2400" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="'
            f'0.16 0.34 0.06 0 0.1  0.22 0.55 0.1 0 0.2  0.24 0.6 0.14 0 0.34  0 0 0 1 0"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}az)">{svg}</g></g>')


def interferencia(semilla, x0, x1, y0, y1, color="#bff4ff", n=7):
    """Franjas que saltan: la señal rota."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        y = rnd.uniform(y0, y1)
        h = rnd.uniform(5, 24)
        dur = rnd.uniform(0.7, 1.6)
        ys = ";".join(f(rnd.uniform(y0, y1)) for _ in range(5))
        out += (f'<rect x="{x0}" y="{f(y)}" width="{x1 - x0}" height="{f(h)}" fill="{color}" opacity="0">'
                f'<animate attributeName="opacity" dur="{f(dur)}s" repeatCount="indefinite" calcMode="discrete" '
                f'values="0;0.45;0;0;0.3;0"/><animate attributeName="y" dur="{f(dur)}s" repeatCount="indefinite" '
                f'calcMode="discrete" values="{ys}"/></rect>')
    return out


def barrido(uid, x0, y0, w, h, color="#06243a", op=0.32):
    """Líneas de barrido que suben, recortadas a un rectángulo."""
    return (f'<defs><pattern id="{uid}lin" width="20" height="14" patternUnits="userSpaceOnUse">'
            f'<rect y="9" width="20" height="5" fill="{color}"/>'
            f'<animateTransform attributeName="patternTransform" type="translate" dur="0.9s" '
            f'repeatCount="indefinite" values="0 0;0 -14"/></pattern></defs>'
            f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#{uid}lin)" opacity="{op}"/>')


def pixeles(semilla, x0, x1, y0, y1, n, color, t0=0.0, t1=1.0, dur=1.4, dx=(-80, 80), dy=(-260, -60),
            lado=(10, 26)):
    """Cuadraditos que se desprenden de una zona."""
    rnd = random.Random(semilla)
    out = []
    for i in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        a = rnd.uniform(*lado)
        mx, my = rnd.uniform(*dx), rnd.uniform(*dy)
        t = t0 + (t1 - t0) * (i / n)
        out.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(a)}" height="{f(a)}" fill="{color}" opacity="0">'
                   f'<animate attributeName="opacity" begin="{f(t)}s" dur="{f(dur)}s" fill="freeze" '
                   f'keyTimes="0;0.15;0.7;1" values="0;1;1;0"/>'
                   f'<animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="{f(dur)}s" '
                   f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{ARRANCA}" '
                   f'values="0 0;{f(mx)} {f(my)}"/></rect>')
    return "".join(out)


def parpadeo_luz(svg, periodo=2.1, fase=0.0, bajo=0.12):
    """Un foco que falla."""
    return (f'<g>{svg}<animate attributeName="opacity" dur="{f(periodo)}s" begin="{f(-fase)}s" '
            f'repeatCount="indefinite" calcMode="discrete" keyTimes="0;0.4;0.44;0.5;0.54;0.82;0.86" '
            f'values="1;{bajo};1;{bajo};0.8;{bajo};1"/></g>')


def alarma(uid, x, y, periodo=1.3, fase=0.0, radio=300):
    halo = atm.brillo(uid, x, y, radio, radio * 0.8, ROJO, 0.75)
    return (f'<g>{halo}<animate attributeName="opacity" dur="{f(periodo)}s" begin="{f(-fase)}s" '
            f'repeatCount="indefinite" values="0.15;1;0.15"/></g>'
            + r_(x - 30, y - 18, 60, 36, "#ff5560", 7, 16) + r_(x - 42, y + 14, 84, 16, "#2a2f3d", 6, 6))


def vapor(uid, x, y, escala=1.0, alto=300, color="#b9c6d8"):
    return atm.humo(uid, x, y, color, 5, alto, 2.6, escala)


# ================================================================ decorados

def pasillo(uid, hz=780, semilla=3, rojo=True):
    """Pasillo metálico en perspectiva: costillas, rejilla, luces que fallan y alarma."""
    cx = 512
    f_ = cielo(uid, [(0, "#070a14"), (1, "#0b1020")])
    f_ += r_(cx - 90, hz - 190, 180, 270, "#03040a", 8, 30)
    m = ""
    cortes = [(1.0, "#27324a"), (0.68, "#222c42"), (0.47, "#1c2539"), (0.33, "#161e30"), (0.23, "#111828")]

    def marco(k):
        w, arriba, abajo = 760 * k, hz - 900 * k, hz + 700 * k
        return [(cx - w * .62, arriba), (cx + w * .62, arriba), (cx + w, arriba + 300 * k),
                (cx + w, abajo - 200 * k), (cx + w * .66, abajo), (cx - w * .66, abajo),
                (cx - w, abajo - 200 * k), (cx - w, arriba + 300 * k)]

    def poli(pts):
        return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"

    for i, (k, col) in enumerate(cortes):
        sig = cortes[i + 1][0] if i + 1 < len(cortes) else 0.16
        m += f'<path d="{poli(marco(k))} {poli(marco(sig))}" fill="{col}" fill-rule="evenodd" ' \
             f'stroke="{TINTA}" stroke-width="{f(5 + 7 * k)}" stroke-linejoin="round"/>'
        medio = (k + sig) / 2
        a, b = marco(medio)[0], marco(medio)[1]
        luz = p_(f"M {f(cx - 90 * medio)} {f(a[1])} L {f(cx + 90 * medio)} {f(a[1])}", borde=26 * medio,
                 color="#cfe9ff") + atm.brillo(f"{uid}t{i}", cx, a[1], 300 * medio, 190 * medio, "#a9d4ff", 0.8)
        m += parpadeo_luz(luz, 1.7 + i * 0.5, i * 0.37)
        for lado in (-1, 1):
            x = cx + lado * 760 * medio * 0.93
            m += r_(x - 16 * medio, hz - 210 * medio, 32 * medio, 330 * medio, "#0e1322", 4, 10)
            m += r_(x - 7 * medio, hz - 180 * medio, 14 * medio, 90 * medio, "#ffb54a", 0, 6,
                    ciclo_attr("opacity", [1, 0.25, 1], 1.4 + i * 0.3, i * 0.2))
    # suelo de rejilla
    for x in (-380, -130, 130, 380):
        m += p_(f"M {f(cx + x * .17)} {f(hz + 110)} L {f(cx + x * 1.7)} {f(hz + 700)}", borde=6, color="#0a0e1a")
    for y in (hz + 170, hz + 260, hz + 390, hz + 560):
        k = (y - hz) / 700
        m += p_(f"M {f(cx - 500 * k)} {y} L {f(cx + 500 * k)} {y}", borde=5, color="#0a0e1a")
    if rojo:
        m += alarma(f"{uid}al", 150, hz - 420, 1.2, 0, 330) + alarma(f"{uid}ar", 874, hz - 420, 1.2, 0.6, 330)
    m += vapor(f"{uid}v1", 120, hz + 330, 1.3, 380) + vapor(f"{uid}v2", 930, hz + 240, 1.1, 330)
    return Capas(f_, m, atm.niebla(uid, semilla, hz + 560, "#7f93b8", 0.3, 4))


def planeta_roto(uid, x, y, rad, semilla=5, deriva=True):
    """Un planeta al que le falta un bocado, con los pedazos flotando."""
    cl = f"{uid}pl"
    muesca = [(x + rad * a, y + rad * b) for a, b in
              ((0.12, -1.3), (0.02, -0.62), (0.36, -0.42), (0.2, -0.04), (0.6, 0.08), (0.52, 0.42), (1.35, 0.5),
               (1.4, -1.35))]
    hueco = "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in muesca) + " Z"
    out = atm.brillo(uid, x, y, rad * 1.55, rad * 1.55, "#ff7a4a", 0.45)
    out += grad(f"{cl}g", [(0, "#e8895a"), (0.6, "#9a3f36"), (1, "#3a1424")], 0.8, 1)
    out += (f'<mask id="{cl}m" maskUnits="userSpaceOnUse" x="{f(x - rad * 2)}" y="{f(y - rad * 2)}" '
            f'width="{f(rad * 4)}" height="{f(rad * 4)}"><rect x="{f(x - rad * 2)}" y="{f(y - rad * 2)}" '
            f'width="{f(rad * 4)}" height="{f(rad * 4)}" fill="#fff"/><path d="{hueco}" fill="#000"/></mask>'
            f'<clipPath id="{cl}c">{circ(x, y, rad, "#fff")}</clipPath>')
    rnd = random.Random(semilla)
    manchas = "".join(elip(x + rnd.uniform(-rad, rad), y + rnd.uniform(-rad, rad), rnd.uniform(rad * .15, rad * .45),
                           rnd.uniform(rad * .05, rad * .15), "#5c1d26", 0, 0.55) for _ in range(9))
    borde = "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in muesca[1:6])
    out += (f'<g mask="url(#{cl}m)">{circ(x, y, rad, f"url(#{cl}g)")}<g clip-path="url(#{cl}c)">{manchas}'
            f'{p_(borde, borde=26, color="#ffb14a")}{p_(borde, borde=8, color="#fff0b0")}</g>'
            f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="none" stroke="{TINTA}" stroke-width="7"/></g>')
    for i, (a, b, t) in enumerate(((0.62, -0.62, 0.24), (1.0, -0.3, 0.15), (0.45, -0.95, 0.12),
                                   (1.12, -0.78, 0.19), (0.88, 0.04, 0.09), (0.3, -0.66, 0.07))):
        pts = [(rad * t * (1 + rnd.uniform(-.35, .35)) * math.cos(j * 1.047),
                rad * t * (1 + rnd.uniform(-.35, .35)) * math.sin(j * 1.047)) for j in range(6)]
        roca = p_("M " + " L ".join(f"{f(px)} {f(py)}" for px, py in pts) + " Z", "#8a3d34", 6)
        out += en(x + a * rad, y + b * rad,
                  vaiven(roca, 14 if i % 2 else -12, 10, 2.6 + i * 0.4, i * 0.3) if deriva else roca)
    return out


def ishimura(uid, dur, apaga=True):
    """La nave minera: casco larguísimo con torres, costillas y ventanas que se apagan."""
    casco = (p_("M -430 -20 L -330 -74 L 180 -92 L 300 -60 L 430 -52 L 446 -10 L 300 14 L 160 60 L -300 56 "
                "L -430 30 Z", "#56617a", 9)
             + p_("M -430 30 L -300 56 L 160 60 L 300 14 L 446 -10 L 430 8 L 300 40 L 165 96 L -296 92 Z",
                  "#333c54", 7)
             + p_("M -250 -74 L -220 -150 L -100 -156 L -60 -82 Z", "#4a546d", 8)
             + p_("M 40 -86 L 58 -196 L 100 -200 L 112 -130 L 176 -126 L 190 -90 Z", "#616d88", 8)
             + p_("M -160 58 L -120 150 L 0 146 L 40 60 Z", "#404963", 8)
             + p_("M 80 -200 V -262 M -165 -156 V -208", borde=8, color="#8c97b0")
             + p_("M -430 -20 L -494 -34 L -500 34 L -430 30 Z", "#2a3146", 8))
    for x in range(-300, 300, 74):
        casco += p_(f"M {x} -78 L {x + 8} 58", borde=6, color="#2b3349")
    rnd = random.Random(9)
    vent = ""
    n = 0
    for fila, y in enumerate((-48, -18, 24)):
        for x in range(-380, 380, 34):
            if rnd.random() < 0.55:
                extra = ""
                if apaga:
                    t = 0.3 + (x + 380) / 760 * (dur - 1.4) + rnd.uniform(-.1, .1)
                    extra = (f'<animate attributeName="fill" begin="{f(t)}s" dur="0.25s" fill="freeze" '
                             f'values="#ffd98a;#ffffff;#1a2033"/>')
                    n += 1
                vent += r_(x, y, 13, 8, "#ffd98a", 0, 2, extra)
    propul = "".join(atm.brillo(f"{uid}pr{i}", -505, y, 90, 26, "#7fd0ff", 0.9, 1.4 + i * .3)
                     for i, y in enumerate((-14, 18)))
    roja = circ(80, -262, 12, ROJO, 4, 1, ciclo_attr("opacity", [1, 0.1, 1], 0.9))
    return casco + vent + propul + roja


def efigie(uid, x, y, s, runas=None, brillo=0.8):
    """El obelisco: dos espiras retorcidas, roja y negra, con runas que se encienden."""
    out = atm.brillo(uid, x, y - 330 * s, 330 * s, 470 * s, ROJO, brillo * 0.7, 2.6)
    negra = ("M -96 0 C -130 -120 30 -200 -40 -330 C -100 -450 -10 -520 26 -640 C 40 -690 70 -720 96 -742 "
             "C 70 -680 78 -630 56 -570 C 20 -470 -20 -430 24 -330 C 90 -200 -30 -130 10 0 Z")
    roja = ("M -10 0 C 40 -120 -110 -210 -34 -340 C 20 -440 -60 -530 -52 -610 C -48 -660 -66 -700 -92 -726 "
            "C -30 -700 -6 -650 -12 -590 C -16 -510 96 -450 46 -330 C -10 -200 130 -130 98 0 Z")
    cuerpo = (p_(negra, "#241019", 10) + p_(roja, "#9c1f2a", 10)
              + p_("M -30 -60 C -10 -130 -70 -210 -36 -290 M -12 -370 C 12 -440 -40 -510 -38 -590", borde=9,
                   color="#e05a55")
              + p_("M 60 -40 C 90 -110 40 -170 20 -230", borde=8, color="#e05a55"))
    glifos = [(46, -56, "M -14 14 L 0 -16 L 14 14 M -8 2 H 8"), (-52, -108, "M -12 -12 L 12 12 M -12 12 V -2"),
              (30, -170, "M 0 -16 V 16 M -12 -6 L 12 6"), (-28, -250, "M -12 0 A 12 12 0 1 0 12 0 M 0 -14 V 4"),
              (20, -390, "M -12 -14 H 12 L -12 14 H 12"), (-38, -470, "M -10 -12 L 10 0 L -10 12"),
              (8, -560, "M 0 -14 L 12 0 L 0 14 L -12 0 Z")]
    for i, (rx, ry, d) in enumerate(glifos):
        r = (p_(d, borde=17, color=ROJO, op=0.5) + p_(d, borde=7, color="#ffd0a0"))
        if runas is not None:
            r = aparece(r, runas + i * 0.16, 0.2)
        out_r = f'<g>{r}<animate attributeName="opacity" dur="{f(1.4 + i * .17)}s" repeatCount="indefinite" ' \
                f'values="1;0.55;1"/></g>'
        cuerpo += en(rx, ry, out_r, 1.15)
    return out + en(x, y, cuerpo, s)


def pedestal(x, y, s=1.0):
    return en(x, y, p_("M -200 120 L -150 10 H 150 L 200 120 Z", "#4a2a2e", 9)
              + elip(0, 8, 150, 34, "#6b3b3a", 9) + elip(0, 4, 92, 18, "#1c0a10", 6)
              + p_("M -130 60 H 130", borde=7, color="#ff7a4a", op=0.8)
              + p_("M -250 180 L -208 110 H 208 L 250 180 Z", "#3a1f26", 9), s)


def superficie(uid, hz=950, semilla=4, roto=(760, 400, 150)):
    """El planeta rojo: cielo sucio con la luna partida, agujas de roca y polvo."""
    rnd = random.Random(semilla)
    f_ = (cielo(uid, [(0, "#14061a"), (0.4, "#4a1426"), (0.63, "#b04a34")]) + estrellas(semilla, 60, -100, 450, 8)
          + (planeta_roto(f"{uid}r", *roto) if roto else ""))
    m = ""
    for x, h, w in ((-80, 260, 190), (110, 150, 130), (700, 170, 150), (860, 330, 160), (1030, 220, 140)):
        m += p_(f"M {x} {hz + 20} L {x + w * .35} {hz - h} L {x + w * .5} {hz - h * .66} L {x + w * .72} "
                f"{hz - h * .86} L {x + w} {hz + 20} Z", "#3f1622", 7)
    m += p_(f"M -160 {hz} Q 220 {hz - 44} 512 {hz + 4} T 1200 {hz - 16} L 1200 {H + 200} L -160 {H + 200} Z",
            "#6a2a2a", 8)
    for _ in range(22):
        x, y = rnd.uniform(-60, W + 60), rnd.uniform(hz + 60, H)
        rr = rnd.uniform(14, 44) * (0.6 + (y - hz) / 700)
        m += elip(x, y, rr * 1.6, rr * 0.45, "#48181f", 5)
    m += p_(f"M 90 {H} L 190 {hz + 260} L 150 {hz + 190} L 230 {hz + 80}", borde=8, color="#2a0d14")
    m += p_(f"M 960 {H} L 860 {hz + 300} L 900 {hz + 200} L 820 {hz + 90}", borde=8, color="#2a0d14")
    return Capas(f_, m, atm.niebla(uid, semilla, hz + 330, "#d8704a", 0.34, 4)
                 + atm.polvo(semilla, 30, "#ffb98a", 350, 1350, 0.8))


def puente(uid, hz=900, semilla=9):
    """Puente vacío: ventanal al espacio, pantallas con estática y una silla volcada."""
    f_ = cielo(uid, [(0, "#040713"), (1, "#101a33")]) + estrellas(semilla, 80, 0, hz)
    f_ += planeta_roto(f"{uid}r", 790, 560, 130)
    m = p_("M -160 -200 H 1184 V 270 Q 512 170 -160 270 Z", "#1b2438", 9)
    for x, dx in ((170, -60), (854, 60)):
        m += p_(f"M {x} 230 L {x + dx} {hz}", borde=46) + p_(f"M {x} 230 L {x + dx} {hz}", borde=30, color="#2b3651")
    m += r_(-160, hz, W + 320, 800, "#141b2b", 9)
    return Capas(f_, m, "")


def interior(uid, paradas, hz=1000, suelo="#1a2133"):
    """Pared de paneles lisos para cabinas, camarotes y enfermería."""
    f_ = cielo(uid, paradas)
    m = ""
    for x in range(-150, 1180, 230):
        m += r_(x, 130, 206, hz - 160, "#ffffff", 5, 30, op=0.07)
    m += r_(-160, hz, W + 320, 800, suelo, 8)
    return Capas(f_, m, "")


# ================================================================ necromorfos

PALIDO = "#b9b7a2"
PALIDO_OSC = "#85826f"


def necro(uid, x, y, s=1.0, fase=0.0, espejo=False, piel=PALIDO, cabeza_svg=None, brazo_alto=0.0):
    """
    Silueta retorcida: piernas dobladas al revés, torso jorobado y dos cuchillas
    de hueso sobre los hombros. `y` es el suelo. Sin heridas ni sangre.
    """
    osc = oscuro(piel, 0.28)
    piernas = (p_(capsula((-34, -230), 34, (-92, -130), 20), osc, 8) + p_(capsula((-92, -130), 20, (-62, -8), 13), osc, 8)
               + p_("M -62 -14 L -118 6 L -52 6 Z", osc, 7)
               + p_(capsula((34, -230), 34, (100, -148), 21), piel, 8) + p_(capsula((100, -148), 21, (70, -8), 13), piel, 8)
               + p_("M 70 -16 L 128 6 L 56 6 Z", piel, 7))
    torso = (p_("M -46 -214 C -96 -282 -122 -390 -70 -446 C -20 -492 60 -480 86 -420 C 112 -356 70 -292 48 -216 "
                "Q 0 -192 -46 -214 Z", piel, 9)
             + p_("M 40 -462 C 92 -440 108 -370 74 -300 C 56 -262 50 -240 46 -220 C 40 -290 58 -360 40 -462 Z", osc,
                  op=0.85)
             + p_("M -52 -380 Q -6 -356 40 -384 M -58 -340 Q -10 -316 36 -344 M -48 -300 Q -8 -280 30 -302",
                  borde=7, color=osc)
             + p_("M -78 -440 l -26 -34 l 40 14 M -40 -470 l -8 -44 l 34 36", piel, 7))
    cuchillas = ""
    for lado in (-1, 1):
        cod = (lado * 170, -470 - (brazo_alto if lado > 0 else 0))
        mano = (lado * 205, -340 - brazo_alto * 1.6 if lado > 0 else -340)
        br = (p_(capsula((lado * 62, -408), 26, cod, 17), piel if lado > 0 else osc, 8)
              + p_(capsula(cod, 17, mano, 14), piel if lado > 0 else osc, 8)
              + p_(f"M {mano[0] - 14} {mano[1] - 6} Q {mano[0] + lado * 92} {mano[1] + 30} {mano[0] + lado * 30} "
                   f"{mano[1] + 196} Q {mano[0] + lado * 40} {mano[1] + 70} {mano[0] - 10 * lado} {mano[1] + 16} Z",
                   "#e9e2c8", 8))
        cuchillas += (f'<g>{ciclo("rotate", [f"0 {lado * 62} -408", f"{lado * 9} {lado * 62} -408", f"0 {lado * 62} -408"], 0.9 + fase * .3, fase)}'
                      f'{br}</g>')
    if cabeza_svg is None:
        ojos = "".join(atm.brillo(f"{uid}o{i}", ox, -4, 30, 24, "#ffd23f", 0.9) + elip(ox, -4, 11, 8, "#ffe66a", 4)
                       for i, ox in enumerate((-26, 24)))
        cabeza_svg = (p_("M -54 -18 C -58 -70 50 -78 56 -22 C 62 20 36 34 30 54 L -24 58 C -30 34 -58 20 -54 -18 Z",
                         piel, 8)
                      + p_("M -30 24 L -20 50 L -8 30 L 4 54 L 16 30 L 28 48 L 34 20 Z", "#2a1018", 6) + ojos)
    cab = en(-14, -482, g(cabeza_svg, ciclo("rotate", ["-14", "-6", "-19", "-14"], 1.3, fase)))
    cuerpo = piernas + g(torso + cuchillas + cab, ciclo("translate", ["0 0", "0 -12", "0 0"], 1.5, fase))
    esp = ' scale(-1 1)' if espejo else ''
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)}){esp}">{cuerpo}</g>'


def cabeza_nicole(uid, expr=MONSTRUO, p=NICOLE_MONSTRUO, giro=0.0, o=7.0):
    arbol_atras = cara.pelo_detras(p, math.radians(giro))
    arbol = cara.cabeza(p, math.radians(giro), expr, (0, 0), uid, o, -1, None, 0.0)
    return escribir([arbol_atras]) + escribir([arbol])


# ================================================================ planos

def S001():
    d = DUR["S001"]
    u = "s001"
    f_ = cielo(u, [(0, "#05061a"), (0.55, "#141a48"), (1, "#2a1440")]) + estrellas(1, 90)
    rnd = random.Random(1)
    for i in range(16):
        x, y = rnd.uniform(-60, 1080), rnd.uniform(150, 1400)
        f_ += (f'<path d="M {f(x)} {f(y)} h 120" stroke="#cfe0ff" stroke-width="5" stroke-linecap="round" '
               f'opacity="0.5"><animateTransform attributeName="transform" type="translate" dur="{f(rnd.uniform(.5, .9))}s" '
               f'begin="{f(-rnd.uniform(0, .8))}s" repeatCount="indefinite" values="900 0;-1100 0"/></path>')
    a = Actor(ISAAC, POSES["de_pie"].con(cabeza_baja=6), Vista(giro=14), claves=[(0.25, {}), (1.1, {"pose": POSES["de_pie"].con(cabeza_giro=-12, cabeza_baja=-4)})],
              borde="#ff8a5a", luz=1)
    enc = encuadrar("primer", a.esqueleto(), 512, 0.94, 120)
    casco_ = act(u + "a", a, enc, d)
    zoom = escala_en(512, 760, casco_, [0, 0.45, d], ["0.86", "1", "1.07"], d)
    ojos_y = enc.punto(a.esqueleto().marca("ojos"))[1]
    fogonazo = aparece(atm.brillo(u, 512, ojos_y, 400, 230, AZUL, 0.55, 2.2), 0.3, 0.3)
    return Plano("S001", d, Capas(f_, planeta_roto(u + "p", 900, 360, 130), ""), delante=zoom + fogonazo,
                 rotulos=[rotulo("ISAAC CLARKE", 310, 80, t=0.4)], vineta=0.7, t_foto=d * 0.72)


def S002():
    d = DUR["S002"]
    u = "s002"
    esc_ = interior(u, [(0, "#0a0f22"), (1, "#1b2547")], 1150)
    esc_.fondo += atm.brillo(u, 512, 700, 600, 560, AZUL, 0.35)
    busto = figura(NICOLE, POSES["de_pie"], 512, 1500, 1.26, u + "n", 0, GUIA, respira=True)
    foto = (r_(232, 410, 560, 650, "#0d3a5c", 0, 26, op=0.92)
            + f'<clipPath id="{u}fc"><rect x="232" y="410" width="560" height="650" rx="26"/></clipPath>'
            + f'<g clip-path="url(#{u}fc)">' + se_va(azulado(busto, u + "h"), 1.25, 0.6)
            + se_va(barrido(u, 232, 410, 560, 650), 1.9) + "</g>")
    marco = (f'<rect x="232" y="410" width="560" height="650" rx="26" fill="none" stroke="{AZUL}" stroke-width="12"/>'
             + p_("M 214 470 V 392 H 292 M 810 470 V 392 H 732 M 214 1000 V 1078 H 292 M 810 1000 V 1078 H 732",
                  borde=13, color="#e8fbff"))
    vacio = aparece(f'<text x="512" y="730" text-anchor="middle" font-family="Arial Black" font-size="66" '
                    f'fill="#ff5f6b" stroke="{TINTA}" stroke-width="10" paint-order="stroke">SIN SEÑAL</text>', 1.65, 0.2)
    humo_px = pixeles(2, 330, 690, 520, 980, 70, "#bff4ff", 1.0, 1.8, 0.9, (-190, 190), (-300, -60))
    # los dos guanteletes que sostienen la pantalla: palma fuera, pulgar sobre el borde
    manos_ = ""
    for x, lado in ((232, -1), (792, 1)):
        def q(dx, y):
            return f"{x + lado * dx} {y}"
        manos_ += (p_(f"M {q(10, 1120)} L {q(130, 1110)} L {q(250, 1720)} L {q(40, 1720)} Z", TRAJE, 11)
                   + p_(f"M {q(40, 1330)} L {q(168, 1318)}", borde=36, color=TRAJE_OSC)
                   + p_(f"M {q(-6, 1150)} C {q(-30, 1060)} {q(-34, 930)} {q(-6, 880)} C {q(30, 830)} {q(112, 850)} "
                        f"{q(126, 930)} C {q(150, 1030)} {q(160, 1100)} {q(134, 1160)} Z", "#4a3d30", 11)
                   + p_(f"M {q(-20, 930)} L {q(46, 936)} M {q(-24, 990)} L {q(48, 996)} M {q(-22, 1050)} "
                        f"L {q(44, 1054)}", borde=8)
                   + p_(capsula((x + lado * 66, 1110), 42, (x - lado * 70, 998), 30), "#6e5a45", 10)
                   + elip(x + lado * 86, 960, 26, 34, OXIDO, 6)
                   + p_(f"M {q(-2, 1140)} L {q(136, 1150)}", borde=30, color=TRAJE))
    tiembla = g(foto + interferencia(22, 232, 792, 430, 1030) + marco + vacio + manos_,
                transforma("translate", [0, 0.5, 1.1, d], ["0 70", "0 0", "0 0", "0 26"], d))
    return Plano("S002", d, esc_, delante=tiembla + humo_px, vineta=0.75, t_foto=d * 0.45)


def S003():
    d = DUR["S003"]
    u = "s003"
    f_ = (cielo(u, [(0, "#060a1c"), (1, "#17264a")]) + estrellas(3, 70, 100, 900)
          + planeta_roto(u + "p", 820, 560, 120))
    m = en(720, 700, vaiven(ishimura(u, d, False), 0, 10, 3.0), 0.42)
    m += p_("M -160 -200 H 1184 V 200 Q 512 120 -160 200 Z", "#232c44", 9)
    for x, dx in ((60, -50), (964, 50)):
        m += p_(f"M {x} 170 L {x + dx} 960", borde=60) + p_(f"M {x} 170 L {x + dx} 960", borde=42, color="#37435f")
    m += p_("M -160 940 Q 512 870 1184 940 V 1800 H -160 Z", "#1b2338", 9)
    for i in range(16):
        m += r_(20 + i * 62, 965 + (i % 3) * 8, 36, 18, ["#7fe6ff", "#ffcf5a", "#6dffa0", "#ff6f7d"][i % 4], 4, 5,
                ciclo_attr("opacity", [1, 0.25, 1], 0.9 + (i % 5) * .3, i * .17))
    a = Actor(ISAAC_SIN, Pose(brazo_a=((12, 8), (8, 12)), brazo_b=((20, 30), (6, 132)), mano_b="puno",
                              pierna_a=((10, 0), (7, 0)), pierna_b=((10, 0), (7, 0))), Vista(giro=20),
              "neutral", claves=[(0.7, {}), (1.4, {"expresion": GUIA,
                                                   "pose": Pose(brazo_a=((12, 8), (8, 12)), brazo_b=((24, 36), (8, 146)),
                                                                mano_b="puno", pierna_a=((10, 0), (7, 0)),
                                                                pierna_b=((10, 0), (7, 0)), cabeza_giro=-8)})],
              parpadeos=(1.0, 2.8), borde=AZUL)
    enc = encuadrar("americano", a.esqueleto(), 390, 0.97, 150)
    mano = enc.punto(a.esqueleto().marca("mano_b"))
    llave = en(mano[0] + 6, mano[1] - 16,
               p_("M -14 90 L -14 -70 C -52 -86 -54 -140 -16 -156 L -16 -116 L 16 -116 L 16 -156 C 54 -140 52 -86 14 -70 "
                  "L 14 90 Z", "#c3cbd8", 9) + p_("M 0 -50 V 70", borde=8, color="#8992a5"), 0.95, 18)
    panel = (r_(600, 560, 330, 370, "#0d3a5c", 0, 20, op=0.9)
             + f'<rect x="600" y="560" width="330" height="370" rx="20" fill="none" stroke="{AZUL}" stroke-width="8"/>'
             + en(765, 700, ishimura(u + "m", d, False), 0.29)
             + r_(636, 790, 258, 18, "#133a55", 4, 9)
             + r_(636, 790, 0, 18, AZUL, 0, 9, f'<animate attributeName="width" begin="0.8s" dur="1.6s" fill="freeze" '
                                              f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="0;258"/>')
             + '<g font-family="Arial Black" text-anchor="middle" fill="#e8fbff">'
               '<text x="765" y="622" font-size="40">ORDEN</text>'
               '<text x="765" y="884" font-size="38" fill="#ffd36a">REPARAR</text></g>'
             + barrido(u, 600, 560, 330, 370, op=0.2))
    panel_ = en(-22, 0, escala_en(765, 745, panel, [0, 0.35, 0.75], ["0.1 0.05", "0.1 0.05", "1 1"], d))
    delante = panel_ + llave
    return Plano("S003", d, Capas(f_, m, atm.polvo(3, 20, "#cfe8ff", 300, 1200, 0.6)), actores=[(a, enc)],
                 delante=delante, rotulos=[rotulo("INGENIERO", 330, 78, t=0.5)], vineta=0.65, t_foto=d * 0.75)


def S004():
    d = DUR["S004"]
    u = "s004"
    f_ = (cielo(u, [(0, "#04051a"), (0.55, "#161246"), (1, "#3a1636")]) + estrellas(4, 140)
          + planeta_roto(u + "p", 370, 1110, 330))
    nave = en(530, 690, vaiven(ishimura(u, d, True), 0, 14, 3.6), 0.96, -9)
    nave = g(nave, transforma("translate", [0, d], ["40 -14", "-24 8"], d, "0.3 0.1 0.6 1"))
    lanza = (p_("M -46 0 L -16 -20 L 34 -14 L 52 0 L 34 14 L -16 20 Z", "#d8b25a", 7)
             + elip(14, -4, 14, 7, "#9eeeff", 4) + atm.brillo(u + "l", -62, 0, 66, 22, "#ffb45a", 0.95, 0.9))
    lanz = g(en(0, 0, lanza, 1.1, -34), transforma("translate", [0, d], ["150 1150", "390 930"], d, "0.3 0.2 0.5 1"))
    return Plano("S004", d, Capas(f_, nave, atm.polvo(4, 20, "#aabbff", 300, 1200, 0.5)), delante=lanz,
                 rotulos=[rotulo("USG ISHIMURA", 320, 80, t=0.35)], vineta=0.6, t_foto=d * 0.45)


def S005():
    d = DUR["S005"]
    u = "s005"
    esc_ = interior(u, [(0, "#1c4a5a"), (0.6, "#2f6d74"), (1, "#173a46")], 1120, "#16323c")
    m = (r_(70, 500, 250, 330, "#0d2630", 9, 24) + p_("M 92 700 H 150 l 20 -70 l 30 130 l 24 -96 l 18 36 H 300",
                                                     borde=9, color="#6dffa0")
         + r_(720, 430, 250, 520, "#cfe4ea", 9, 18) + p_("M 720 600 H 970 M 720 780 H 970", borde=8, color="#8fb0ba")
         + p_("M 790 488 h 34 v -34 h 36 v 34 h 34 v 36 h -34 v 34 h -36 v -34 h -34 Z", "#e03a46", 7))
    for i, x in enumerate((750, 800, 850, 900)):
        m += r_(x, 670 - (i % 2) * 30, 32, 90 + (i % 2) * 30, ["#7fe6ff", "#ffcf5a", "#6dffa0", "#ff8a95"][i], 6, 10)
    m += parpadeo_luz(r_(300, 140, 420, 40, "#e8fbff", 7, 18) + atm.brillo(u, 512, 190, 420, 260, "#cfffff", 0.6), 3.4)
    esc_.medio += m
    base = dict(brazo_a=((12, 16), (-30, 86)), mano_a="sujeta", pierna_a=((6, 0), (3, 0)), pierna_b=((6, 0), (3, 0)))
    a = Actor(NICOLE, Pose(**base, brazo_b=((14, 20), (-20, 100)), mano_b="sujeta", cabeza_baja=18), Vista(giro=34),
              "neutral", claves=[(0.5, {}), (1.3, {"pose": Pose(**base, brazo_b=((20, 24), (30, 150)), mano_b="abierta",
                                                              cabeza_giro=-30, cabeza_ladeo=7),
                                                  "expresion": "feliz", "mirada": (-0.2, 0)})], parpadeos=(1.9,))
    enc = encuadrar("medio", a.esqueleto(), 500, 0.96, 190)
    mano = enc.punto(a.esqueleto().marca("mano_a"))
    tabla = en(mano[0] + 34, mano[1] - 14, r_(-72, -100, 144, 196, "#2a3348", 9, 16)
               + r_(-56, -82, 112, 156, "#9eeeff", 4, 8) + p_("M -36 -50 H 36 M -36 -20 H 24 M -36 10 H 32", borde=8,
                                                              color="#17506a"), 1.0, -8)
    return Plano("S005", d, esc_, actores=[(a, enc)], delante=tabla,
                 rotulos=[rotulo("NICOLE", 330, 90, caja="#4fd8ff", t=0.4)], vineta=0.55, t_foto=d * 0.75)


def _pantalla_video(uid, x, y, w, h, contenido, borde=AZUL):
    """Ventana holográfica con su contenido recortado, barrido e interferencias."""
    return (r_(x, y, w, h, "#0b2f4d", 0, 34)
            + f'<clipPath id="{uid}vc"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34"/></clipPath>'
            + f'<g clip-path="url(#{uid}vc)">{contenido}{barrido(uid, x, y, w, h)}'
            + interferencia(len(uid) + w, x, x + w, y, y + h, n=8) + "</g>"
            + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="none" stroke="{borde}" stroke-width="12"/>'
            + f'<rect x="{x - 16}" y="{y - 16}" width="{w + 32}" height="{h + 32}" rx="46" fill="none" '
              f'stroke="{borde}" stroke-width="4" opacity="0.45"/>')


def S006():
    d = DUR["S006"]
    u = "s006"
    f_ = cielo(u, [(0, "#04060f"), (1, "#0d1630")]) + atm.brillo(u, 512, 760, 660, 700, AZUL, 0.4, 2.4)
    a = Actor(NICOLE, POSES["de_pie"].con(cabeza_ladeo=-7, cabeza_baja=8), Vista(giro=-8), LLORA,
              claves=[(0.5, {}), (1.0, {"expresion": SUPLICA, "pose": POSES["de_pie"].con(cabeza_ladeo=6, cabeza_baja=-4)}),
                      (1.7, {"expresion": LLORA, "pose": POSES["de_pie"].con(cabeza_ladeo=10, cabeza_baja=12)})],
              parpadeos=(1.3,))
    enc = encuadrar("primerisimo", a.esqueleto(), 512, 0.62, 300)
    rostro = azulado(act(u + "a", a, enc, d), u + "h", 0.97)
    salto = g(rostro, '<animateTransform attributeName="transform" type="translate" dur="1.4s" repeatCount="indefinite" '
                      'calcMode="discrete" keyTimes="0;0.5;0.54;0.58;0.8;0.83" values="0 0;26 0;-18 0;0 0;0 -12;0 0"/>')
    ui = (circ(176, 366, 20, ROJO, 5, 1, ciclo_attr("opacity", [1, 0.2, 1], 0.9))
          + '<text x="214" y="382" font-family="Arial Black" font-size="42" fill="#e8fbff">MENSAJE DE NICOLE</text>'
          + r_(180, 1100, 664, 16, "#123a58", 4, 8)
          + r_(180, 1100, 90, 16, "#e8fbff", 0, 8, f'<animate attributeName="width" dur="{f(d)}s" fill="freeze" values="70;270"/>'))
    pantalla = _pantalla_video(u, 112, 300, 800, 850, salto + ui)
    return Plano("S006", d, Capas(f_, "", atm.polvo(6, 26, "#bff4ff", 250, 1300, 0.7)),
                 delante=escala_en(512, 725, pantalla, [0, 0.4, d], ["0.88 0.05", "1 1", "1.04 1.04"], d),
                 vineta=0.75, camara=0, t_foto=d * 0.62)


def S007():
    d = DUR["S007"]
    u = "s007"
    esc_ = pasillo(u, 800)
    atras = Pose(brazo_a=((10, 14), (8, 26)), brazo_b=((12, 10), (10, 30)), mano_a="puno", mano_b="puno",
                 pierna_a=((5, -14), (4, -26)), pierna_b=((5, 16), (4, 4)))
    a = Actor(ISAAC, atras, Vista(giro=168), claves=[
        (0.5, {"pose": atras.con(pierna_a=((5, 16), (4, 4)), pierna_b=((5, -14), (4, -26)))}),
        (1.1, {"pose": atras.con(cabeza_giro=0)}),
        (1.9, {"pose": atras.con(cabeza_giro=-52, torso=2)})], parpadeos=())
    enc = Encuadre(512, 1200, 0.72)
    sombra = elip(512, 1206, 130, 24, "#000000", 0, 0.6)
    persona = sombra + act(u + "a", a, enc, d)
    avanza = escala_en(512, 1200, persona, [0, d], ["1.08", "0.9"], d, "0.3 0.1 0.5 1")
    cartel = aparece(r_(372, 400, 280, 62, "#10070c", 6, 12)
                     + '<text x="512" y="445" text-anchor="middle" font-family="Arial Black" font-size="38" fill="#ff5f6b">'
                       'CUBIERTA 0</text>', 0.2, 0.2)
    return Plano("S007", d, esc_, detras=cartel, delante=avanza, vineta=0.7, foco=(512, 760), t_foto=d * 0.72)


def S008():
    d = DUR["S008"]
    u = "s008"
    f_ = (cielo(u, [(0, "#12040a"), (0.55, "#5a0d1a"), (1, "#12040a")])
          + parpadeo_luz(atm.brillo(u, 512, 650, 520, 620, "#ff4a3a", 0.85), 1.5, 0, 0.35))
    m = ""
    for x in (-60, 250, 774, 1084):
        m += r_(x - 46, -200, 92, 1500, "#1a0b14", 9) + p_(f"M {x - 46} 420 h 92 M {x - 46} 800 h 92", borde=10, color="#32121f")
    m += p_("M -160 -200 H 1184 V 160 L 760 300 H 260 L -160 160 Z", "#140a12", 9)
    m += r_(-160, 1150, W + 320, 700, "#170a11", 9)
    # el tripulante de uniforme se retuerce y queda convertido
    hombre = silueta_oscura(figura(TRIPULANTE, POSES["de_pie"], 290, 1180, 0.82, u + "t", 0, respira=False), u + "h", "#1d0c16")
    hombre = escala_en(290, 1180, se_va(hombre, 1.3, 0.35), [0, 0.6, 0.85, 1.1, 1.4],
                       ["1 1", "1 1", "1.18 0.92", "0.86 1.1", "1.2 0.96"], d, SUAVE)
    nuevo = aparece(necro(u + "n1", 290, 1180, 0.8, 0.2), 1.3, 0.3)
    fondo_n = necro(u + "n2", 830, 1130, 0.64, 0.7, True, "#9a9886")
    salta = necro(u + "n3", 600, 1330, 1.2, 0.0, False, "#c7c4ac", brazo_alto=70)
    salta = g(salta, transforma("translate", [0, 0.5, 1.6, 2.2, d], ["60 130", "40 100", "20 40", "0 -18", "0 0"], d, LLEGA))
    delante = hombre + nuevo + fondo_n + salta
    esc_ = Capas(f_, m + vapor(u + "v", 90, 1200, 1.4, 420, "#c98a92") + vapor(u + "w", 940, 1160, 1.2, 380, "#c98a92"),
                 atm.niebla(u, 8, 1330, "#b04a5a", 0.45, 4))
    return Plano("S008", d, esc_, delante=delante, rotulos=[rotulo("NECROMORFOS", 310, 78, caja="#ff5560", t=0.9)],
                 vineta=0.7, t_foto=d * 0.8)


def S009():
    d = DUR["S009"]
    u = "s009"
    esc_ = pasillo(u, 720, 9, True)
    pose = Pose(brazo_a=((10, 56), (-26, 78)), brazo_b=((18, 80), (8, 92)), mano_a="puno", mano_b="puno",
                pierna_a=((12, -14), (10, -22)), pierna_b=((12, 22), (10, 4)), torso=8)
    retro = pose.con(brazo_b=((18, 96), (8, 118)), torso=-2)
    armado = ISAAC.con(accesorios=ISAAC.accesorios + ("cortadora",))
    a = Actor(armado, pose, Vista(giro=138), claves=[(0.75, {}), (0.9, {"pose": retro}), (1.3, {"pose": pose}),
                                                    (2.25, {}), (2.4, {"pose": retro}), (2.9, {"pose": pose})],
              parpadeos=(), borde="#9ad8ff", luz=1)
    enc = Encuadre(300, 1530, 1.23)
    VIDA[u + "a0"] = [3.1, 3.5]
    boca = enc.punto(a.esqueleto().marca("mano_b"))
    boca = (boca[0] + 150, boca[1] - 22)

    def disparo(t, x, y):
        luz = "".join(p_(f"M {boca[0]} {boca[1] + k} L {x} {y + k * 2.2}", borde=13, color=AZUL, op=0.75)
                      + p_(f"M {boca[0]} {boca[1] + k} L {x} {y + k * 2.2}", borde=5, color="#ffffff")
                      for k in (-16, 0, 16))
        luz += atm.brillo(f"{u}f{int(t * 10)}", x, y, 190, 190, "#bff4ff", 1.0)
        estrella = "M 0 -96 L 14 -20 L 66 -52 L 26 -2 L 92 16 L 20 22 L 44 80 L 2 34 L -30 88 L -20 24 L -86 36 L -30 2 L -74 -48 L -16 -22 Z"
        luz += en(x, y, p_(estrella, "#e8fbff", 0) + circ(0, 0, 30, "#ffffff"), 0.8)
        return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="0.5s" fill="freeze" '
                f'keyTimes="0;0.08;0.6;1" values="0;1;1;0"/>{luz}</g>')

    # el de delante recibe el primer corte y cae de lado; el otro, el segundo
    cae = necro(u + "n1", 690, 1010, 0.92, 0.1, True, brazo_alto=40)
    cae = (f'<g><animateTransform attributeName="transform" type="rotate" begin="1s" dur="0.8s" fill="freeze" '
           f'calcMode="spline" keyTimes="0;1" keySplines="{ARRANCA}" values="0 760 1010;78 760 1010"/>'
           f'{se_va(cae, 1.6, 0.5)}</g>')
    otro = necro(u + "n2", 860, 1080, 0.76, 0.8, False, "#a8a692")
    otro = (f'<g><animateTransform attributeName="transform" type="translate" begin="2.5s" dur="0.7s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{ARRANCA}" values="0 0;90 280"/>{se_va(otro, 2.8, 0.45)}</g>')
    cuchilla = (p_("M 0 0 Q 80 30 30 180 Q 40 60 -14 20 Z", "#e9e2c8", 8))
    vuela = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="0.92s"/><animateTransform '
             f'attributeName="transform" type="translate" begin="0.92s" dur="1.3s" fill="freeze" calcMode="spline" '
             f'keyTimes="0;1" keySplines="0.2 0.4 0.6 1" values="780 640;990 420"/><g>{ciclo("rotate", ["0", "180", "360"], 0.8)}'
             f'{se_va(cuchilla, 1.9, 0.3)}</g></g>')
    detras = cae + otro
    delante = disparo(0.82, 690, 660) + disparo(2.32, 850, 780) + vuela
    return Plano("S009", d, esc_, detras=detras, actores=[(a, enc)], delante=delante, vineta=0.65,
                 atmosfera=destello(0.82, "#d8f6ff", 0.3, 0.25) + destello(2.32, "#d8f6ff", 0.25, 0.25),
                 t_foto=1.12)


def S010():
    d = DUR["S010"]
    u = "s010"
    f_ = cielo(u, [(0, "#0a0410"), (0.6, "#2b0a18"), (1, "#12060c")])
    m = ""
    for x in (-40, 150, 874, 1064):
        m += r_(x - 50, -200, 100, 1450, "#1c1220", 9) + p_(f"M {x - 50} 300 l 100 120 M {x + 50} 700 l -100 120", borde=12, color="#2e1d32")
    m += p_("M -160 260 H 1184 M -160 180 H 1184", borde=18, color="#1c1220")
    for x, dx in ((250, -170), (774, 170)):
        m += p_(f"M {x} -100 L {x + dx * .6} 1180 H {x + dx * 1.4} Z", "#ff5560", op=0.09)
    m += r_(-160, 1100, W + 320, 700, "#190d14", 9)
    for x in (-300, 80, 512, 944, 1320):
        m += p_(f"M {512 + (x - 512) * .45} 1105 L {x} 1700", borde=6, color="#0c060a")
    cubo = efigie(u + "e", 560, 1130, 1.04, 0.35) + p_("M 390 1190 L 430 1110 H 690 L 730 1190 Z", "#3a2a36", 9)
    a = Actor(ISAAC, POSES["de_pie"].con(cabeza_baja=-4), Vista(giro=146), claves=[(0.8, {}), (1.6, {"pose": POSES["de_pie"].con(cabeza_baja=-24, torso=-4)})],
              parpadeos=(), borde="#ff5a50", luz=1)
    yo = elip(260, 1262, 120, 22, "#000000", 0, 0.6) + act(u + "a", a, Encuadre(260, 1260, 0.6), d)
    return Plano("S010", d, Capas(f_, m, atm.niebla(u, 10, 1260, "#a0303c", 0.45, 5) + atm.polvo(10, 30, "#ff9a8a", 300, 1200, 0.7)),
                 delante=escala_en(560, 700, cubo, [0, d], ["1", "1.08"], d, "0.3 0.1 0.5 1") + yo,
                 rotulos=[rotulo("LA EFIGIE", 310, 84, caja="#ff5560", t=0.8)], vineta=0.75, t_foto=d * 0.82)


def S011():
    d = DUR["S011"]
    u = "s011"
    esc_ = superficie(u, 960, 11, (800, 330, 120))
    grua = (p_("M 80 1010 L 150 330 L 196 330 L 230 1010 Z", "#8a7a3a", 9)
            + p_("M 96 870 L 214 750 M 112 740 L 200 620 M 126 610 L 190 500 M 136 490 L 184 400", borde=9, color="#4a4220")
            + p_("M 120 330 L 700 300 L 700 344 L 150 380 Z", "#b59a3a", 9)
            + r_(56, 270, 130, 76, "#8a7a3a", 9, 12) + circ(620, 322, 26, "#3a3a44", 8))
    cable = (f'<path d="M 620 322 L 620 500" stroke="{TINTA}" stroke-width="12"><animate attributeName="d" begin="0.2s" dur="{f(d - 0.4)}s" '
             f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="M 620 322 L 620 640;M 620 322 L 620 460"/></path>')
    pieza = efigie(u + "e", 620, 1040, 0.56) + p_("M 570 640 L 620 612 L 670 640", borde=10, color="#c9ced8")
    sube = g(pieza, transforma("translate", [0, 0.2, d - 0.2], ["0 0", "0 0", "0 -190"], d, SUAVE))
    base = pedestal(620, 1040, 0.9) + aparece(atm.brillo(u + "g", 620, 1040, 210, 120, "#ffb45a", 0.95), 0.6, 0.6)
    peon = []
    for i, (x, y, s, giro, pose) in enumerate(((350, 1250, 0.6, 50, POSES["manos_arriba"]), (850, 1200, 0.55, -60, POSES["senalar"].espejo()),
                                               (220, 1150, 0.45, 40, POSES["de_pie"]))):
        peon.append(elip(x, y + 6, 90 * s * 1.6, 18 * s, "#2a0d14", 0, 0.7)
                    + figura(TRIPULANTE.con(color=("#c98a3a", "#6b7f8c", "#c98a3a")[i]), pose, x, y, s, f"{u}w{i}", giro, "miedo"))
    rocas = pixeles(11, 480, 760, 1010, 1070, 30, "#c9663f", 0.4, 1.8, 0.9, (-90, 90), (-120, 60))
    return Plano("S011", d, esc_, delante=base + cable + grua + sube + rocas + "".join(peon), vineta=0.6,
                 foco=(620, 800), t_foto=d * 0.6)


def _nicole_fantasma(svg, uid, op=0.7):
    """Nicole translúcida: tinte frío leve, halo y parpadeos."""
    return (f'<g>{atm.brillo(uid, 0, 0, 1, 1, AZUL, 0)}<g opacity="{op}"><animate attributeName="opacity" dur="1.7s" '
            f'repeatCount="indefinite" calcMode="discrete" keyTimes="0;0.6;0.63;0.67;0.7;0.9;0.93" '
            f'values="{op};{op * .35};{op};{op * .5};{op};{op * .4};{op}"/>{svg}</g></g>')


def S012():
    d = DUR["S012"]
    u = "s012"
    esc_ = pasillo(u, 700, 12, False)
    esc_.medio += parpadeo_luz(atm.brillo(u + "x", 690, 700, 380, 600, AZUL, 0.6), 2.6, 0, 0.5)
    senala = Pose(brazo_b=((60, 40), (86, 28)), mano_b="senala", brazo_a=((10, 4), (8, 10)), cabeza_giro=-42, cabeza_ladeo=-5)
    n = Actor(NICOLE, Pose(cabeza_giro=-44), Vista(giro=10), GUIA,
              claves=[(0.5, {}), (1.2, {"pose": senala, "mirada": (-0.4, 0)})], parpadeos=(2.2,))
    fantasma = act(u + "n", n, Encuadre(630, 1300, 1.06), d)
    fantasma = _nicole_fantasma(azulado(fantasma, u + "h", 1.0), u + "f", 0.78)
    flota = vaiven(fantasma + pixeles(12, 560, 780, 700, 1250, 40, "#bff4ff", 0.2, 2.6, 1.0, (-60, 60), (-200, -60), (8, 18)), 0, 12, 2.2)
    i = Actor(ISAAC, Pose(brazo_a=((12, 6), (8, 18)), brazo_b=((14, 10), (10, 30)), mano_a="puno", mano_b="puno",
                          cabeza_giro=20), Vista(giro=34), claves=[(0.9, {}), (1.7, {"pose": Pose(brazo_a=((12, 6), (8, 18)), brazo_b=((24, 34), (20, 70)), mano_a="puno", mano_b="abierta", cabeza_giro=36, torso=5)})],
              parpadeos=(), borde=AZUL, luz=1)
    yo = act(u + "i", i, Encuadre(285, 1420, 1.04), d)
    return Plano("S012", d, esc_, delante=flota + yo, vineta=0.65, foco=(660, 700), t_foto=d * 0.62)


def S013():
    d = DUR["S013"]
    u = "s013"
    esc_ = superficie(u, 900, 13, (220, 420, 110))
    base = pedestal(800, 1090, 0.92) + atm.brillo(u + "g", 800, 1080, 190, 100, "#ffb45a", 0.85, 1.9)
    pose = Pose(brazo_b=((20, 80), (12, 96)), mano_b="abierta", brazo_a=((12, 40), (-20, 70)), mano_a="puno",
                pierna_a=((6, -20), (5, -32)), pierna_b=((6, 24), (5, 6)), torso=8)
    a = Actor(ISAAC, pose, Vista(giro=62), claves=[(0.8, {"pose": pose.con(pierna_a=((6, 16), (5, 0)), pierna_b=((6, -16), (5, -28)))}),
                                                  (1.6, {"pose": pose})], parpadeos=(), borde="#ffb07a", luz=1)
    enc = Encuadre(230, 1260, 0.82)
    mano = (370, 830)
    piedra = g(efigie(u + "e", 640, 940, 0.46), transforma("translate", [0, d], ["-50 24", "70 -16"], d, SUAVE))
    rayo = ""
    for k, amp in enumerate((-46, 0, 46)):
        rayo += (f'<path d="M {mano[0]} {mano[1]} Q 490 {740 + amp} 610 {780 + amp}" fill="none" stroke="{AZUL}" stroke-width="{13 - abs(k - 1) * 5}" '
                 f'stroke-linecap="round" stroke-dasharray="44 20" opacity="0.85">{ciclo_attr("stroke-dashoffset", [128, 0], 0.5, curvas="0 0 1 1")}</path>')
    rayo = aparece(rayo + atm.brillo(u + "m", mano[0], mano[1], 80, 80, AZUL, 0.95), 0.15, 0.2)
    yo = elip(230, 1266, 140, 24, "#2a0d14", 0, 0.7) + g(act(u + "a", a, enc, d), transforma("translate", [0, d], ["-40 0", "24 0"], d, SUAVE))
    return Plano("S013", d, esc_, delante=base + piedra + rayo + yo,
                 rotulos=[rotulo("DEVOLVERLA", 310, 78, t=0.35)], vineta=0.6, t_foto=d * 0.55)


def S014():
    d = DUR["S014"]
    u = "s014"
    esc_ = superficie(u, 940, 14, None)
    t = 1.0
    onda = ""
    for i, col in enumerate(("#ffffff", "#9eeeff", "#ffd9a0")):
        onda += (f'<ellipse cx="330" cy="1030" rx="10" ry="4" fill="none" stroke="{col}" stroke-width="18" opacity="0">'
                 f'<animate attributeName="rx" begin="{f(t + i * .18)}s" dur="1.2s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="10;900"/>'
                 f'<animate attributeName="ry" begin="{f(t + i * .18)}s" dur="1.2s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="4;250"/>'
                 f'<animate attributeName="opacity" begin="{f(t + i * .18)}s" dur="1.2s" fill="freeze" values="1;0"/></ellipse>')
    piedra = efigie(u + "e", 330, 1040, 0.8, brillo=0.7)
    piedra = g(piedra, transforma("translate", [0, 0.25, 0.95], ["0 -150", "0 -150", "0 0"], d, ARRANCA))
    calma = aparece(atm.brillo(u + "c", 330, 620, 800, 800, "#3a7ad0", 0.55), t + 0.2, 0.9)
    caen = ""
    for i, (x, y, s) in enumerate(((130, 1060, 0.46), (930, 930, 0.44), (560, 960, 0.34))):
        n = necro(f"{u}n{i}", x, y, s, i * .4, i == 1, "#8a6a62")
        caen += (f'<g><animateTransform attributeName="transform" type="translate" begin="{f(t + .25 + i * .12)}s" dur="0.7s" fill="freeze" '
                 f'calcMode="spline" keyTimes="0;1" keySplines="{ARRANCA}" values="0 0;0 {f(230 * s)}"/>'
                 f'{escala_en(x, y, se_va(n, t + .6 + i * .12, .45), [0, t + .25 + i * .12, t + .95 + i * .12], ["1 1", "1 1", "1.2 0.1"], d, ARRANCA)}</g>')
    # Isaac en plano medio y de frente: la herramienta baja cuando todo se calma
    armado = ISAAC.con(accesorios=ISAAC.accesorios + ("cortadora",))
    pose = Pose(brazo_b=((22, 26), (4, 40)), mano_b="puno", brazo_a=((16, 6), (12, 16)), mano_a="puno",
                cabeza_baja=-6)
    a = Actor(armado, pose, Vista(giro=-24), claves=[(1.5, {}), (2.4, {"pose": pose.con(
        brazo_b=((10, 6), (2, 14)), cabeza_baja=16, torso=5)})], parpadeos=(), borde="#ffb07a", luz=1)
    yo = act(u + "a", a, encuadrar("medio", a.esqueleto(), 645, 0.82, 350), d)
    return Plano("S014", d, esc_, detras=calma, delante=caen + pedestal(330, 1040) + piedra + onda + yo, vineta=0.65,
                 atmosfera=destello(t, "#e8fbff", 0.75, 0.6), t_foto=d * 0.5)


def S015():
    d = DUR["S015"]
    u = "s015"
    f_ = cielo(u, [(0, "#05071a"), (1, "#131a3a")]) + atm.brillo(u, 600, 620, 620, 520, AZUL, 0.35)
    m = ""
    for x in (60, 1000):
        m += r_(x - 70, -100, 140, 1500, "#10162a", 9) + r_(x - 8, 420, 16, 340, AZUL, 0, 8, ciclo_attr("opacity", [.6, .15, .6], 2.2, x / 400))
    busto = figura(NICOLE, POSES["de_pie"].con(cabeza_ladeo=8, cabeza_baja=5), 585, 1400, 1.35, u + "n", -12, DESPIDE)
    ui = (r_(300, 828, 570, 24, "#123a58", 4, 12)
          + r_(300, 828, 200, 24, "#6dffa0", 0, 12, f'<animate attributeName="width" begin="0.3s" dur="{f(d - 1.4)}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="200;570"/>'))
    pantalla = _pantalla_video(u, 270, 300, 630, 580, azulado(busto, u + "h") + ui)
    pantalla = escala_en(585, 590, pantalla, [0, 0.45, d], ["0.8 0.1", "1 1", "1.05 1.05"], d)
    a = Actor(ISAAC, POSES["de_pie"].con(cabeza_baja=2), Vista(giro=160), claves=[(1.2, {}), (2.2, {"pose": POSES["de_pie"].con(cabeza_baja=18, torso=3)})],
              parpadeos=(), borde=AZUL, luz=1)
    yo = act(u + "a", a, Encuadre(215, 1860, 1.62), d)
    lleno = aparece('<text x="640" y="950" text-anchor="middle" font-family="Arial Black" font-size="48" fill="#6dffa0" '
                    f'stroke="{TINTA}" stroke-width="10" paint-order="stroke">COMPLETO 100 %</text>', d - 1.0, 0.2)
    return Plano("S015", d, Capas(f_, m, atm.polvo(15, 24, "#bff4ff", 250, 1200, 0.6)), detras=pantalla + lleno, delante=yo,
                 vineta=0.7, camara=1, foco=(585, 600), t_foto=d * 0.82)


def S016():
    d = DUR["S016"]
    u = "s016"
    f_ = cielo(u, [(0, "#02030a"), (1, "#0a1024")]) + atm.brillo(u, 512, 700, 540, 640, AZUL, 0.28)
    base = Pose(brazo_b=((30, 40), (158, 40)), mano_b="abierta", cabeza_ladeo=-9, cabeza_baja=2)
    a = Actor(NICOLE, base, Vista(giro=6), DESPIDE,
              claves=[(0.45, {"pose": base.con(brazo_b=((30, 40), (188, 36)))}), (0.9, {"pose": base.con(brazo_b=((30, 40), (148, 40)))}),
                      (1.35, {"pose": base.con(brazo_b=((30, 40), (184, 36)))}),
                      (2.0, {"pose": base.con(brazo_b=((28, 70), (6, 112)), cabeza_ladeo=-4, cabeza_baja=12), "expresion": LLORA})],
              parpadeos=(1.6,))
    enc = encuadrar("primer", a.esqueleto(), 490, 0.72, 250)
    ella = azulado(act(u + "a", a, enc, d), u + "h")
    pantalla = _pantalla_video(u, 150, 310, 724, 880, ella)
    # la señal se apaga: la ventana se cierra en una raya y queda un punto
    fin = d - 0.95
    apagada = escala_en(512, 750, pantalla, [0, fin, fin + 0.22, fin + 0.45], ["1 1", "1 1", "1.06 0.006", "0.001 0.006"], d, ARRANCA)
    punto = aparece(atm.brillo(u + "p", 512, 750, 130, 40, "#ffffff", 0.95), fin + 0.35, 0.1)
    return Plano("S016", d, Capas(f_, "", atm.polvo(16, 24, "#7fbfd8", 250, 1300, 0.6)), delante=apagada + se_va(punto, fin + 0.6, 0.35),
                 vineta=0.8, camara=0, t_foto=d * 0.42)


def S017():
    d = DUR["S017"]
    u = "s017"
    f_ = (cielo(u, [(0, "#10040c"), (0.6, "#3a0c18"), (1, "#12060c")]))
    m = efigie(u + "e", 800, 1090, 0.92, brillo=1.0)
    m += p_("M -160 1085 H 1184 V 1800 H -160 Z", "#170b12", 9)
    for x in (-200, 160, 512, 864, 1220):
        m += p_(f"M {512 + (x - 512) * .4} 1090 L {x} 1700", borde=6, color="#0c060a")
    i = Actor(ISAAC, POSES["de_pie"].con(cabeza_giro=10), Vista(giro=20), claves=[(0.7, {}), (1.6, {"pose": POSES["de_pie"].con(
        cabeza_giro=46, brazo_b=((40, 50), (60, 60)), mano_b="abierta", torso=5)})], parpadeos=(), borde="#ff5a50", luz=1)
    yo = elip(270, 1262, 150, 26, "#000000", 0, 0.6) + act(u + "i", i, Encuadre(270, 1255, 0.95), d)
    n = Actor(NICOLE, Pose(cabeza_giro=-30, cabeza_ladeo=-6), Vista(giro=-20), GUIA, parpadeos=(1.0,))
    ella = _nicole_fantasma(azulado(act(u + "n", n, Encuadre(575, 1255, 0.92), d), u + "h", 1.0), u + "f", 0.8)
    ella = se_va(ella, 1.2, 1.3)
    rnd = random.Random(17)
    hilos = ""
    for k in range(70):
        x, y = rnd.uniform(500, 660), rnd.uniform(640, 1230)
        t = 0.9 + rnd.uniform(0, 1.3)
        hilos += (f'<circle cx="0" cy="0" r="{f(rnd.uniform(5, 13))}" fill="{"#ff4a55" if k % 3 else "#bff4ff"}" opacity="0">'
                  f'<animate attributeName="opacity" begin="{f(t)}s" dur="1s" fill="freeze" keyTimes="0;0.15;0.8;1" values="0;1;1;0"/>'
                  f'<animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="1s" fill="freeze" calcMode="spline" '
                  f'keyTimes="0;1" keySplines="{ARRANCA}" values="{f(x)} {f(y)};{f(800 + rnd.uniform(-40, 40))} {f(rnd.uniform(560, 800))}"/></circle>')
    return Plano("S017", d, Capas(f_, m, atm.niebla(u, 17, 1260, "#8a2a38", 0.4, 4)), delante=yo + ella + hilos,
                 rotulos=[rotulo("ALUCINACIÓN", 310, 78, caja="#ff5560", t=1.1)], vineta=0.75, t_foto=d * 0.42)


def S018():
    d = DUR["S018"]
    u = "s018"
    esc_ = superficie(u, 1060, 18, None)
    esc_.fondo += parpadeo_luz(atm.brillo(u + "x", 512, 500, 700, 600, ROJO, 0.7), 2.4, 0, 0.55)
    piedra = efigie(u + "e", 512, 1060, 1.08)
    piedra = escala_en(512, 1060, piedra, [0, d], ["1", "1.1"], d, "0.3 0.1 0.5 1")
    pose = Pose(brazo_a=((58, 30), (110, 40)), brazo_b=((50, 40), (30, 90)), mano_a="relajada", mano_b="relajada",
                pierna_a=((6, -18), (4, -30)), pierna_b=((6, 22), (4, 6)), cabeza_baja=16, cabeza_ladeo=14)
    a = Actor(ISAAC, pose, Vista(giro=30), claves=[(0.8, {"pose": pose.con(brazo_a=((44, 40), (60, 70)), brazo_b=((66, 30), (114, 30)), cabeza_ladeo=-12)}),
                                                  (1.6, {"pose": pose}), (2.4, {"pose": pose.con(cabeza_ladeo=-8)})],
              parpadeos=(), borde="#ff5a50", luz=1)
    enc = Encuadre(255, 1300, 0.66)
    e = rig.Esqueleto(ISAAC, pose, Vista(giro=30))
    hilos = ""
    for nombre, origen in (("mano_a", (500, 300)), ("cabeza", (516, 380)), ("mano_b", (540, 450))):
        px, py = enc.punto(e.marca(nombre))
        d_ = f"M {origen[0]} {origen[1]} Q {(origen[0] + px) / 2} {(origen[1] + py) / 2 - 130} {f(px)} {f(py)}"
        hilos += (p_(d_, borde=16, color=ROJO, op=0.35)
                  + f'<path d="{d_}" fill="none" stroke="#ff8a70" stroke-width="6" stroke-dasharray="40 14" stroke-linecap="round">'
                  + ciclo_attr("stroke-dashoffset", [0, 108], 0.8, curvas="0 0 1 1") + "</path>")
    yo = elip(255, 1308, 110, 20, "#1c060a", 0, 0.7) + act(u + "a", a, enc, d)
    return Plano("S018", d, esc_, delante=pedestal(512, 1060, 1.2) + piedra + aparece(hilos, 0.2, 0.4) + yo,
                 vineta=0.75, t_foto=d * 0.6)


def _lanzadera(uid):
    return (p_("M -170 -20 L -90 -68 L 60 -62 Q 150 -44 180 0 Q 140 36 60 44 L -90 50 L -170 24 Z", "#c9a45a", 9)
            + p_("M -90 50 L 60 44 Q 140 36 180 0 L 150 4 L -90 14 Z", "#8a6c34", 0)
            + p_("M -60 -64 L -140 -140 L -100 -142 L 10 -64 Z", "#a8864a", 8)
            + p_("M -50 46 L -130 112 L -84 112 L 20 44 Z", "#a8864a", 8)
            + p_("M 50 -52 Q 116 -42 142 -8 L 56 -8 Z", "#9eeeff", 7)
            + r_(-200, -30, 40, 62, "#4a4a58", 8, 8)
            + p_("M -60 -20 H 20", borde=9, color=OXIDO))


def S019():
    d = DUR["S019"]
    u = "s019"
    f_ = (cielo(u, [(0, "#03041a"), (0.6, "#120f40"), (1, "#3a1230")]) + estrellas(19, 130)
          + planeta_roto(u + "p", 300, 1130, 300))
    llama = (p_("M -200 -24 Q -420 0 -200 26 Q -250 2 -200 -24 Z", "#ffb45a", 6)
             + p_("M -200 -12 Q -310 2 -200 14 Z", "#fff0b0") + atm.brillo(u + "l", -260, 0, 170, 70, "#ff9a4a", 0.9))
    llama = g(llama, '<animate attributeName="opacity" dur="0.18s" repeatCount="indefinite" values="1;0.7;1"/>')
    estela = f'<path d="M 120 1100 Q 330 900 560 740" fill="none" stroke="#ffd9a0" stroke-width="16" stroke-linecap="round" stroke-dasharray="40 30" opacity="0.45">{ciclo_attr("stroke-dashoffset", [140, 0], 0.7, curvas="0 0 1 1")}</path>'
    nave = en(0, 0, vaiven(llama + _lanzadera(u), 0, 10, 1.4), 0.9, -32)
    nave = g(nave, transforma("translate", [0, 0.8, d], ["360 900", "560 740", "690 620"], d, "0.3 0.3 0.6 1"))
    rocas = ""
    rnd = random.Random(19)
    for i in range(9):
        x, y, r = rnd.uniform(100, 960), rnd.uniform(520, 1250), rnd.uniform(16, 46)
        roca = p_(f"M {-r} 0 L {-r * .4} {-r * .8} L {r * .7} {-r * .6} L {r} {r * .2} L {r * .1} {r * .8} Z", "#7a3530", 6)
        rocas += en(x, y, g(g(roca, ciclo("rotate", ["0", "180", "360"], rnd.uniform(4, 8), 0, "0 0 1 1")),
                            transforma("translate", [0, d], ["0 0", f"{f(-rnd.uniform(40, 130))} {f(rnd.uniform(20, 90))}"], d, "0.3 0.3 0.6 1")))
    return Plano("S019", d, Capas(f_, rocas, atm.polvo(19, 22, "#aabbff", 300, 1200, 0.5)), delante=estela + nave,
                 rotulos=[rotulo("SOLO", 320, 96, t=0.6)], vineta=0.6, t_foto=d * 0.45)


def _cabina(uid, semilla=20):
    f_ = cielo(uid, [(0, "#0a1024"), (1, "#1c2a44")])
    m = (r_(130, 190, 764, 560, "#03051a", 14, 90) + f'<clipPath id="{uid}win"><rect x="130" y="190" width="764" height="560" rx="90"/></clipPath>'
         + f'<g clip-path="url(#{uid}win)">{estrellas(semilla, 60, 200, 740, 8)}'
         + mueve(planeta_roto(uid + "p", 760, 330, 90), [0, 4.5], ["0 0", "40 -20"], 4.5, SUAVE) + "</g>"
         + p_("M 512 190 V 750", borde=34, color="#2b3651") + p_("M 512 190 V 750", borde=8, color="#46557a"))
    for x in (-10, 930):
        m += r_(x, 300, 104, 640, "#2a3352", 9, 30)
        for i in range(5):
            m += r_(x + 26, 360 + i * 74, 52, 30, ["#ffcf5a", "#6dffa0", "#7fe6ff", "#6dffa0", "#ff6f7d"][i], 5, 8,
                    ciclo_attr("opacity", [1, .3, 1], 1.1 + i * .3, i * .2))
    m += p_("M -160 1100 Q 512 1030 1184 1100 V 1800 H -160 Z", "#161e34", 9)
    return f_, m


def S020():
    d = DUR["S020"]
    u = "s020"
    f_, m = _cabina(u)
    asiento = p_("M 130 1600 L 170 760 Q 180 620 320 620 Q 460 620 470 760 L 520 1600 Z", "#3b2a30", 11)
    abajo = Pose(brazo_a=((12, 20), (-20, 70)), brazo_b=((14, 26), (-30, 96)), mano_a="relajada", mano_b="puno",
                 cabeza_baja=10, torso=6)
    alivio = abajo.con(cabeza_baja=-10, torso=-5, cabeza_ladeo=-7)
    a = Actor(ISAAC_SIN, abajo, Vista(giro=10), "dolor",
              claves=[(0.4, {}), (1.3, {"pose": alivio, "expresion": ALIVIO}), (2.3, {"pose": alivio.con(cabeza_ladeo=-3, torso=-3)}),
                      (2.9, {"expresion": "neutral"})], parpadeos=())
    enc = encuadrar("medio", a.esqueleto(), 330, 0.92, 260)
    yo = act(u + "a", a, enc, d)
    # el casco, ya en la mano
    casco_ = escribir([casco_nodo(math.radians(-18), u + "c", 7)])
    casco_ = en(560, 1175, casco_, 1.05, 14)
    # arranca puesto sobre la cabeza y baja hasta la mano
    cx, cy = enc.punto(a.esqueleto(a.estados()[0][1]).marca("cabeza"))
    casco_ = escala_en(560, 1175, casco_, [0, 0.25, 1.0], [f(enc.s * 1.04), f(enc.s * 1.04), "1"], d, SUAVE)
    sube_ = f"{f(cx - 560)} {f(cy - 1175)}"
    casco_ = g(casco_, transforma("translate", [0, 0.25, 0.6, 1.0], [sube_, sube_, f"{f(cx - 420)} {f(cy - 1300)}", "0 0"], d, SUAVE))
    aliento = ""
    boca = (enc.x + 40, enc.y + a.esqueleto().marca("barbilla")[1] * enc.s - 40)
    for i, t in enumerate((1.3, 2.3)):
        aliento += (f'<ellipse cx="{f(boca[0])}" cy="{f(boca[1])}" rx="14" ry="10" fill="#dff3ff" opacity="0">'
                    f'<animate attributeName="opacity" begin="{f(t)}s" dur="1s" fill="freeze" keyTimes="0;0.3;1" values="0;0.55;0"/>'
                    f'<animate attributeName="rx" begin="{f(t)}s" dur="1s" fill="freeze" values="14;90"/>'
                    f'<animate attributeName="cx" begin="{f(t)}s" dur="1s" fill="freeze" values="{f(boca[0])};{f(boca[0] + 120)}"/></ellipse>')
    # detrás se levanta una silueta con la cara de Nicole
    t = d - 1.85
    cab = cabeza_nicole(u + "n", MONSTRUO, NICOLE_MONSTRUO, -10, 6)
    monstruo = necro(u + "m", 0, 482, 1.0, 0.3, False, "#8d8c7c", cabeza_svg=en(0, 0, cab, 0.9), brazo_alto=60)
    monstruo = en(720, 860, monstruo, 0.98)
    sombra = silueta_oscura(monstruo.replace(u, u + "z"), u + "s", "#07040c")   # copia con ids propios
    monstruo = (se_va(sombra, t + 0.8, 0.35) + aparece(monstruo, t + 0.8, 0.35))
    ojos = atm.brillo(u + "o", 706, 848, 120, 70, "#ffd23f", 0.6, 0.9)
    sube = g(monstruo + aparece(ojos, t + 0.5, 0.3),
             transforma("translate", [0, t, t + 0.85, d], ["60 760", "60 760", "0 0", "-30 -20"], d, LLEGA))
    rojo = aparece(alarma(u + "al", 512, 150, 0.7, 0, 560), t + 0.6, 0.2)
    return Plano("S020", d, Capas(f_, m + rojo + asiento, ""), detras=sube, delante=yo + casco_ + aliento, vineta=0.7,
                 camara=1, foco=(400, 700), t_foto=d * 0.9)


def S021():
    d = DUR["S021"]
    u = "s021"
    corte = 1.35
    f_, m = _cabina(u, 21)
    cab = cabeza_nicole(u + "n", MONSTRUO, NICOLE_MONSTRUO, 4, 5)
    monstruo = necro(u + "m", 0, 482, 1.0, 0.0, False, "#a9a794", cabeza_svg=en(0, 0, cab, 1.3), brazo_alto=90)
    monstruo = en(512, 690, monstruo, 1.45)
    salta = escala_en(512, 690, monstruo, [0, 0.4, corte], ["0.62", "0.9", "1.7"], d, ARRANCA)
    salta = g(salta, transforma("translate", [0, 0.4, 0.8, corte], ["130 60", "0 0", "-14 30", "0 100"], d, SUAVE))
    delante = atm.brillo(u + "r", 512, 700, 700, 800, ROJO, 0.45, 0.7) + salta
    # corte a negro; en la oscuridad queda el casco, con la visera encendida
    casco_ = en(512, 830, escribir([casco_nodo(0.0, u + "c", 6)]), 1.55)
    negro = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(corte)}s"/>'
             f'<rect x="-10" y="-10" width="{W + 20}" height="{H + 20}" fill="#030208"/>'
             + aparece(atm.brillo(u + "v", 512, 830, 420, 380, AZUL, 0.3, 2.2) + casco_, corte + 0.5, 0.9, 0.85)
             + "</g>")
    final = rotulo("¿Y TÚ?", 360, 110, t=corte + 0.7)
    return Plano("S021", d, Capas(f_, m + alarma(u + "al", 512, 150, 0.6, 0, 600), ""), delante=delante,
                 rotulos=[negro, final], vineta=0.6, t_foto=1.0)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ================================================================ hojas de reparto

HOJAS = ("isaac", "nicole", "efigie", "necromorfo")


def hoja_personaje(nombre):
    suelo = 1280
    fondo = "#eef0f4"
    if nombre == "isaac":
        cuerpo = (figura(ISAAC, POSES["decidido"], 330, suelo, 1.08, "hjc", 16)
                  + figura(ISAAC_SIN, POSES["de_pie"], 750, suelo, 1.08, "hjs", -16, "neutral"))
        cuerpo += figura(ISAAC, POSES["de_pie"], 560, 520, 0.46, "hje", 180)
        sombras = ((330, 180), (750, 180))
    elif nombre == "nicole":
        fondo = "#16284a"
        cuerpo = (figura(NICOLE, POSES["hablar"], 340, suelo, 1.3, "hni", 10, GUIA)
                  + _nicole_fantasma(azulado(figura(NICOLE, POSES["de_pie"], 760, suelo, 1.12, "hnh", -16, DESPIDE), "hnz", 1.0),
                                     "hnf", 0.75))
        sombras = ((340, 180), (760, 150))
    elif nombre == "efigie":
        fondo = "#1a0a14"
        cuerpo = efigie("hef", 512, 1180, 1.24) + pedestal(512, 1180, 1.1)
        sombras = ()
    else:
        fondo = "#2a1420"
        cuerpo = necro("hne", 370, suelo, 1.05, 0.0) + necro("hne2", 780, suelo, 0.72, 0.5, True, "#9a9886")
        sombras = ((370, 220), (780, 150))
    suelos = "".join(f'<ellipse cx="{x}" cy="1290" rx="{rx}" ry="30" fill="#000000" opacity="0.18"/>' for x, rx in sombras)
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
