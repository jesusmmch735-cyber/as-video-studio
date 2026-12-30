"""
«Cuphead: el trato con el Diablo»: 19 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/cuphead.py                # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/cuphead.py S003 kettle    # algo suelto

Salida: data/ilustraciones/cuphead_la_historia_de_cuphead/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art en el cartoon del canal, como homenaje a los dibujos de los años 30:
ni logos ni material del juego.

Las tazas, la tetera, el diablo y el dado usan las poses, expresiones y gestos
de la librería; aquí solo cambian las proporciones y cómo se pintan cabeza,
torso, brazos de goma y piernas (se sustituyen funciones de `rig` y `cara` solo
para los personajes marcados como «goma»).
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
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, capsula, union, escribir,  # noqa: E402
                     transforma, ciclo, ciclo_attr, lerp, LLEGA, SUAVE, ARRANCA)
from v2.camara import Encuadre  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "cuphead_la_historia_de_cuphead"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-05" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, ANCHO = esc.X0, esc.X1 - esc.X0

CREMA = "#fbf3df"
ROJO = "#d8362f"
AZUL = "#2e6fd0"
ORO = "#f4bf35"
NEGRO = "#1b1720"
MORADO = "#6c3ba0"
QUIETO = POSES["de_pie"]


# ================================================================ reparto

def _taza(nombre, pantalon):
    return Personaje(nombre, piel=NEGRO, pelo=("calvo", NEGRO), ojos=TINTA, superior="goma",
                     color=NEGRO, pantalon=pantalon, zapatos="#a4552a", corpulencia=1.0,
                     accesorios=("goma", nombre))


CUPHEAD = _taza("cuphead", ROJO)
MUGMAN = _taza("mugman", AZUL)
KETTLE = Personaje("kettle", piel="#5a3a2a", pelo=("calvo", "#5a3a2a"), ojos=TINTA, superior="goma",
                   color="#3f6a58", pantalon="#6a4a34", zapatos="#3a241a", corpulencia=1.12,
                   accesorios=("goma", "kettle"))
DIABLO = Personaje("diablo", piel="#241a2e", pelo=("calvo", "#241a2e"), ojos="#ffd83a", superior="goma",
                   color="#241a2e", pantalon="#241a2e", zapatos="#120c18", corpulencia=1.35,
                   accesorios=("goma", "diablo"))
REY = Personaje("rey_dado", piel=NEGRO, pelo=("calvo", NEGRO), ojos=TINTA, superior="goma",
                color=MORADO, pantalon="#502a7c", zapatos="#1c1426", corpulencia=1.05,
                accesorios=("goma", "rey"))


def _goma(p):
    return "goma" in p.accesorios


def _es(p, nombre):
    return nombre in p.accesorios


# ================================================================ rig de goma

_init_base = rig.Esqueleto.__init__
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna
_cabeza_base = cara.cabeza
_detras_base = cara.pelo_detras


def _init(self, p, pose, vista):
    if not _goma(p):
        return _init_base(self, p, pose, vista)
    self.p, self.pose, self.vista = p, pose, vista
    largo = 1.18 if _es(p, "diablo") or _es(p, "rey") else 1.0
    piernas, bajo = {}, None
    for n, lado in (("a", -1), ("b", 1)):
        muslo, espinilla = getattr(pose, "pierna_" + n)
        cadera = (lado * 34, 170 * largo, 0)
        rodilla = rig._mas(cadera, rig._dir(lado, muslo), 80 * largo)
        tobillo = rig._mas(rodilla, rig._dir(lado, espinilla), 76 * largo)
        piernas[n] = [cadera, rodilla, tobillo]
        b = min(tobillo[1] - 24, rodilla[1] - 30)
        bajo = b if bajo is None else min(bajo, b)
    self.caida = bajo
    self.piernas3 = {n: [rig._mas(q, (0, -bajo, 0)) for q in v] for n, v in piernas.items()}
    self.pelvis = (0, 170 * largo - bajo, 0)
    self.brazos3 = {}
    for n, lado in (("a", -1), ("b", 1)):
        h, c = getattr(pose, "brazo_" + n)
        hombro = (lado * 52 * p.corpulencia, 96, 0)
        codo = rig._mas(hombro, rig._dir(lado, h), 94 * largo)
        muneca = rig._mas(codo, rig._dir(lado, c), 88 * largo)
        self.brazos3[n] = [self._torso(q) for q in (hombro, codo, muneca)]
    self.cuello3 = self._torso((0, 118, 0))
    self.cabeza3 = self._torso((0, 232, 8))


def _cam(d, color, o=7, borde=1.0, op=1):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=o * borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op)


def _lin(d, color, ancho, op=1, **mas):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op, **mas)


def _pt(q):
    return f"{f(q[0])} {f(q[1])}"


def _manguera(a, b, c, color, ancho, o, luz_borde=None):
    """Extremidad de goma: una sola curva que pasa por el codo, sin articulación."""
    ctrl = (b[0] * 2.3 - (a[0] + c[0]) * 0.65, b[1] * 2.3 - (a[1] + c[1]) * 0.65)
    d = f"M {_pt(a)} Q {_pt(ctrl)} {_pt(c)}"
    hijos = [_lin(d, TINTA, ancho + 2 * o), _lin(d, color, ancho)]
    if luz_borde:
        hijos.append(_lin(d, luz_borde, ancho * 0.22, 0.8))
    return G(*hijos)


def _torso(esq, uid, o, luz):
    p = esq.p
    if not _goma(p):
        return _torso_base(esq, uid, o, luz)
    g = math.sin(math.radians(esq.vista.giro))
    alto = esq.xy(esq._torso((0, 112, 0)))
    medio = esq.xy(esq._torso((0, 52, 0)))
    bajo = esq.xy(esq._torso((0, 6, 0)))
    k = p.corpulencia
    hijos = []
    if _es(p, "diablo"):
        cola = esq.xy(esq._torso((0, 10, -20)))
        dx = 1 if g <= 0.3 else -1
        d = (f"M 0 0 C {f(dx * 130)} 60 {f(dx * 250)} 20 {f(dx * 200)} -70 "
             f"C {f(dx * 180)} -120 {f(dx * 214)} -170 {f(dx * 250)} -176")
        punta = (f"M {f(dx * 236)} -150 L {f(dx * 322)} -190 L {f(dx * 238)} -218 "
                 f"Q {f(dx * 258)} -182 {f(dx * 236)} -150 Z")
        gira = N("g", [_lin(d, TINTA, 32), _lin(d, "#4a2d66", 18), _cam(punta, "#c22d4a", o)],
                 extra=ciclo("rotate", ["-7", "9", "-7"], 1.7))
        hijos.append(N("g", [gira], transform=f"translate({_pt(cola)})"))
        hijos += [union([(alto, 62 * k, medio, 40 * k), (medio, 40 * k, bajo, 42 * k)], p.color, o),
                  _lin(f"M {f(alto[0] - 58)} {f(alto[1] + 2)} Q {f(alto[0] - 66)} {f(medio[1])} "
                       f"{f(medio[0] - 40)} {f(medio[1] + 24)}", "#7a55a8", 9, 0.9)]
        return G(*hijos)
    if _es(p, "rey"):
        cx = alto[0] + 30 * g
        hijos.append(union([(alto, 58, medio, 46), (medio, 46, bajo, 52)], p.color, o,
                           sombra=(oscuro(p.color, 0.3), -luz * 0.5, 0)))
        pechera = (f"M {f(cx - 30)} {f(alto[1] - 30)} L {f(cx + 30)} {f(alto[1] - 30)} "
                   f"L {f(cx)} {f(medio[1] + 14)} Z")
        solapas = (f"M {f(cx - 42)} {f(alto[1] - 34)} L {f(cx - 30)} {f(alto[1] + 12)} L {f(cx)} {f(medio[1] + 16)} "
                   f"M {f(cx + 42)} {f(alto[1] - 34)} L {f(cx + 30)} {f(alto[1] + 12)} L {f(cx)} {f(medio[1] + 16)}")
        pajarita = (f"M {f(cx)} {f(alto[1] - 22)} L {f(cx - 40)} {f(alto[1] - 42)} V {f(alto[1] - 4)} Z "
                    f"M {f(cx)} {f(alto[1] - 22)} L {f(cx + 40)} {f(alto[1] - 42)} V {f(alto[1] - 4)} Z")
        botones = f"M {f(cx)} {f(medio[1] + 32)} l 0.1 0 M {f(cx)} {f(medio[1] + 58)} l 0.1 0"
        hijos += [_cam(pechera, CREMA, o, 0.8), _lin(solapas, "#3a1c5c", 13),
                  _cam(pajarita, ROJO, o, 0.9), _lin(botones, TINTA, 20), _lin(botones, ORO, 13)]
        return G(*hijos)
    if _es(p, "kettle"):
        cx = alto[0] + 26 * g
        hijos.append(union([(alto, 62, medio, 56), (medio, 56, bajo, 62)], p.color, o,
                           sombra=(oscuro(p.color, 0.3), -luz * 0.5, 0)))
        hijos += [_lin(f"M {f(cx - 34)} {f(alto[1] - 30)} L {f(cx)} {f(medio[1])} L {f(cx + 34)} {f(alto[1] - 30)}", CREMA, 17),
                  _lin(f"M {f(cx)} {f(medio[1])} L {f(cx)} {f(bajo[1] + 30)}", TINTA, o * 0.8),
                  _lin(f"M {f(cx + 14)} {f(medio[1] + 16)} l 0.1 0 M {f(cx + 14)} {f(medio[1] + 44)} l 0.1 0", ORO, 14)]
        return G(*hijos)
    # las tazas: camiseta negra y pantalón corto con dos botones
    frente = math.cos(math.radians(esq.vista.giro))
    cx = medio[0] + 34 * g
    cint = lerp(medio, bajo, 0.62)
    perneras = [(esq.xy(esq.piernas3[n][0]), esq.xy(lerp3(esq.piernas3[n][0], esq.piernas3[n][1], 0.52)))
                for n in "ab"]
    hijos.append(union([(alto, 40, medio, 45), (medio, 45, (bajo[0], bajo[1] - 8), 46)], p.color, o))
    x, y, yb = cint[0], cint[1], bajo[1] + 16
    calzon = (f"M {f(x - 47)} {f(y)} Q {f(x)} {f(y + 10)} {f(x + 47)} {f(y)} C {f(x + 60)} {f(y + 20)} {f(bajo[0] + 62)} {f(yb - 20)} "
              f"{f(bajo[0] + 56)} {f(yb)} Q {f(bajo[0])} {f(yb + 20)} {f(bajo[0] - 56)} {f(yb)} "
              f"C {f(bajo[0] - 62)} {f(yb - 20)} {f(x - 60)} {f(y + 20)} {f(x - 47)} {f(y)} Z")
    hijos.append(union([(a, 27, b, 26) for a, b in perneras], p.pantalon, o))
    hijos.append(_cam(calzon, p.pantalon, o, 1.0))
    hijos += [N("path", d=capsula(lerp(a, b, 0.25), 22, lerp(a, b, 0.85), 22), fill=p.pantalon) for a, b in perneras]
    botones = f"M {f(cx - 19)} {f(y + 22)} l 0.1 8 M {f(cx + 19)} {f(y + 22)} l 0.1 8"
    ver = 1 if frente > 0.55 else 0
    hijos += [_lin(botones, TINTA, 23, ver), _lin(botones, CREMA, 14, ver)]
    return G(*hijos)


def lerp3(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def _brazo(esq, n, o, luz):
    p = esq.p
    if not _goma(p):
        return _brazo_base(esq, n, o, luz)
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    lado = -1 if n == "a" else 1
    diablo, rey, kettle = _es(p, "diablo"), _es(p, "rey"), _es(p, "kettle")
    ancho = (31 if diablo else 34 if rey else 40 if kettle else 26) * m[2]
    hijos = [_manguera(H_, C, M, p.color, ancho, o, "#7a55a8" if diablo else None)]
    ux, uy = M[0] - C[0], M[1] - C[1]
    ang = math.atan2(uy, ux) if math.hypot(ux, uy) > 12 else math.pi / 2
    ux, uy = math.cos(ang), math.sin(ang)
    forma = getattr(esq.pose, "mano_" + n)
    espejo = (1 if ux >= 0 else -1) if abs(ux) > 0.35 else -lado
    if kettle and n == ("b" if esq.pose.mano_b == "puno" else "a" if esq.pose.mano_a == "puno" else ""):
        px = M[0] + 14
        baston = f"M {f(px)} -8 L {f(M[0])} {f(M[1] - 30)} Q {f(M[0] - 6)} {f(M[1] - 70)} {f(M[0] - 40)} {f(M[1] - 48)}"
        hijos += [_lin(baston, TINTA, 22 + o), _lin(baston, "#b57a3c", 16)]
    guante = "#2c2038" if diablo else "#fdfbf2"
    sombra = "#7a55a8" if diablo else "#b9b4a8"
    escala = (1.28 if diablo else 1.2 if rey or kettle else 1.3) * m[2]
    hijos.append(manos.mano(forma, M, ang, espejo, escala, guante, o, sombra))
    if not diablo:
        puno = (M[0] - ux * 4, M[1] - uy * 4)
        a = (puno[0] - uy * 25, puno[1] + ux * 25)
        b = (puno[0] + uy * 25, puno[1] - ux * 25)
        d = f"M {_pt(a)} L {_pt(b)}"
        hijos += [_lin(d, TINTA, 22 + o), _lin(d, "#fdfbf2", 19)]
    return G(*hijos)


def _pierna(esq, n, o, luz):
    p = esq.p
    if not _goma(p):
        return _pierna_base(esq, n, o, luz)
    c, rd, t = (esq.proy(q) for q in esq.piernas3[n])
    C, R, Tb = (c[0], c[1]), (rd[0], rd[1]), (t[0], t[1])
    taza = _es(p, "cuphead") or _es(p, "mugman")
    color = p.color if taza else p.pantalon
    ancho = 30 if taza else 36
    lado = -1 if n == "a" else 1
    q = esq.piernas3[n][2]
    abre = math.radians(30)
    punta = esq.xy((q[0] + lado * math.sin(abre) * 66, q[1] - 6, q[2] + math.cos(abre) * 66))
    base = (Tb[0], Tb[1] + 8)
    talon = (base[0] - (punta[0] - base[0]) * 0.2, base[1])
    zap = union([(talon, 24, punta, 31), (Tb, 17, base, 25)], p.zapatos, o)
    brillo = _lin(f"M {f(punta[0] - 10)} {f(punta[1] - 15)} q 10 -4 18 4", claro(p.zapatos, 0.45), 7)
    return G(_manguera(C, R, Tb, color, ancho, o), zap, brillo)


_figura_base = rig.figura


def _figura(esq, expr, mirada, uid, o, *a, **k):
    arbol = _figura_base(esq, expr, mirada, uid, o, *a, **k)
    if _goma(esq.p):
        arbol.hijos[3] = G()      # la cadera de la librería asoma por los lados del cuerpo de goma
    return arbol


rig.figura = _figura


# ---------------------------------------------------------------- cabezas

def _parpadeo(svg, cx, cy, parpadeo):
    if not parpadeo:
        return svg
    tiempos, dur = parpadeo
    ts, vs = [0.0], ["1 1"]
    for t in tiempos:
        ts += [t, t + 0.07, t + 0.19]
        vs += ["1 1", "1 0.08", "1 1"]
    interior = G(svg, transform=f"translate({f(-cx)} {f(-cy)})")
    return G(G(interior, extra=transforma("scale", ts, vs, dur)), transform=f"translate({f(cx)} {f(cy)})")


def _elipse(cx, cy, rx, ry):
    kx, ky = rx * 0.5523, ry * 0.5523
    return (f"M {f(cx)} {f(cy - ry)} C {f(cx + kx)} {f(cy - ry)} {f(cx + rx)} {f(cy - ky)} {f(cx + rx)} {f(cy)} "
            f"C {f(cx + rx)} {f(cy + ky)} {f(cx + kx)} {f(cy + ry)} {f(cx)} {f(cy + ry)} "
            f"C {f(cx - kx)} {f(cy + ry)} {f(cx - rx)} {f(cy + ky)} {f(cx - rx)} {f(cy)} "
            f"C {f(cx - rx)} {f(cy - ky)} {f(cx - kx)} {f(cy - ry)} {f(cx)} {f(cy - ry)} Z")


def _ojo_pastel(cx, cy, rx, ry, lado, e, mirada, piel, uid, parpadeo, vis, o):
    """Ojo de los años 30: óvalo alto con la pupila a la que le falta una porción."""
    cid = f"{uid}oj{lado + 1}"
    px = cx + mirada[0] * rx * 0.3 - lado * rx * 0.08
    py = cy + mirada[1] * ry * 0.25 + ry * 0.12
    prx, pry = rx * 0.66 * e.pupila ** 0.5, ry * 0.68 * e.pupila ** 0.5
    corte = f"M {f(px)} {f(py)} L {f(px + prx * 0.45)} {f(py - pry * 1.35)} L {f(px + prx * 1.6)} {f(py - pry * 0.5)} Z"
    cierre = max(0.0, min(1.0, e.parpado - 0.1))
    arriba = cy - ry - 4
    yi = arriba + (cierre + max(0, e.parpado_ang) * 0.55) * 2 * ry
    yo = arriba + (cierre + max(0, -e.parpado_ang) * 0.55) * 2 * ry
    xi, xo = cx - lado * (rx + 8), cx + lado * (rx + 8)
    sup = f"M {f(xi)} {f(arriba - 8)} L {f(xo)} {f(arriba - 8)} L {f(xo)} {f(yo)} L {f(xi)} {f(yi)} Z"
    yb = cy + ry + 4 - e.parpado_inf * ry * 1.3
    inf = (f"M {f(cx - rx - 8)} {f(yb + 8)} Q {f(cx)} {f(yb - 16)} {f(cx + rx + 8)} {f(yb + 8)} "
           f"L {f(cx + rx + 8)} {f(cy + ry + 30)} L {f(cx - rx - 8)} {f(cy + ry + 30)} Z")
    d = _elipse(cx, cy, rx, ry)
    ojo = G(N("clipPath", [N("path", d=d)], id=cid),
            N("path", d=d, fill="#fffdf4"),
            G(N("path", d=_elipse(px, py, prx, pry), fill=TINTA),
              N("path", d=corte, fill="#fffdf4"),
              N("path", d=sup, fill=piel), _lin(f"M {f(xi)} {f(yi)} L {f(xo)} {f(yo)}", TINTA, o),
              N("path", d=inf, fill=piel, stroke=TINTA, stroke_width=o * 0.8),
              clip_path=f"url(#{cid})"),
            N("path", d=d, fill="none", stroke=TINTA, stroke_width=o * 0.95),
            opacity=vis)
    return _parpadeo(ojo, cx, cy, parpadeo)


def _boca_goma(cx, y, e, uid, o, vis, ancho=1.0):
    w = e.boca_ancho * 1.45 * ancho
    a = (cx - w, y + e.comisura_a)
    b = (cx + w, y + e.comisura_b)
    arr, aba = y + e.boca_arriba * 0.8, y + e.boca_abajo * 1.5
    d = (f"M {_pt(a)} C {f(a[0] + w * .35)} {f(arr)} {f(b[0] - w * .35)} {f(arr)} {_pt(b)} "
         f"C {f(b[0] - w * .1)} {f(aba + 8)} {f(a[0] + w * .1)} {f(aba + 8)} {_pt(a)} Z")
    cid = f"{uid}bg"
    alto = max(0.0, aba - arr)
    medio = (arr * 0.7 + aba * 0.3)
    rejilla = "".join(f"M {f(cx + k * w)} {f(arr - 20)} v {f(alto + 40)} " for k in (-0.5, 0, 0.5))
    return G(N("clipPath", [N("path", d=d)], id=cid),
             N("path", d=d, fill="#5a1420"),
             G(N("ellipse", cx=cx, cy=aba + 4, rx=w * 0.55, ry=alto * 0.4, fill="#e8606a", opacity=1 - e.apretados),
               N("rect", x=cx - w - 6, y=arr - 22, width=2 * w + 12, height=18 + alto * 0.34 * e.dientes, fill="#fffdf4"),
               N("rect", x=cx - w - 6, y=medio, width=2 * w + 12, height=alto, fill="#fffdf4", opacity=e.apretados),
               _lin(rejilla, "#7a6a72", 3, e.apretados),
               clip_path=f"url(#{cid})"),
             N("path", d=d, fill="none", stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"),
             _lin(f"M {f(a[0] - 7)} {f(a[1] - 7)} Q {f(a[0] - 2)} {f(a[1] + 2)} {f(a[0] + 2)} {f(a[1] + 11)} "
                  f"M {f(b[0] + 7)} {f(b[1] - 7)} Q {f(b[0] + 2)} {f(b[1] + 2)} {f(b[0] - 2)} {f(b[1] + 11)}", TINTA, o * 0.7),
             opacity=vis)


def _cejas(cx, sep, y, e, o, vis, color=TINTA, grosor=1.6, largo=28):
    hijos = []
    for lado in (-1, 1):
        xi, xo = cx + lado * (sep - largo * 0.8), cx + lado * (sep + largo * 0.9)
        yi, yo = y + e.ceja_int, y + e.ceja_ext
        d = f"M {f(xi)} {f(yi)} Q {f((xi + xo) / 2)} {f((yi + yo) / 2 - e.ceja_arco - 8)} {f(xo)} {f(yo)}"
        hijos.append(_lin(d, color, o * grosor, vis))
    return G(*hijos)


def _lagrimas(cx, sep, e, vis):
    gota = "M 0 -20 C 6 -6 15 0 15 9 C 15 19 8 24 0 24 C -8 24 -15 19 -15 9 C -15 0 -6 -6 0 -20 Z"
    hijos = []
    for i, lado in enumerate((-1, 1)):
        cae = ('<animateTransform attributeName="transform" type="translate" dur="0.9s" '
               f'begin="{f(-i * 0.45)}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" '
               'keySplines="0.55 0 0.85 0.4" values="0 0;' + str(lado * 30) + ' 90"/>')
        hijos.append(N("g", [N("g", [N("path", d=gota, fill="#8fd0ff", stroke=TINTA, stroke_width=5)], extra=cae)],
                       transform=f"translate({f(cx + lado * (sep + 26))} 34)"))
    return G(*hijos, opacity=e.lagrima * vis)


def _sudor(x, y, e):
    gota = "M 0 -22 C 6 -8 14 -2 14 8 C 14 18 8 22 0 22 C -8 22 -14 18 -14 8 C -14 -2 -6 -8 0 -22 Z"
    cae = ('<animateTransform attributeName="transform" type="translate" dur="1.1s" repeatCount="indefinite" '
           'calcMode="spline" keyTimes="0;1" keySplines="0.55 0 0.85 0.4" values="0 -10;0 44"/>')
    return G(N("g", [N("g", [N("path", d=gota, fill="#8fd0ff", stroke=TINTA, stroke_width=5)], extra=cae)],
               transform=f"translate({f(x)} {f(y)})"), opacity=e.sudor)


def _cabeza_taza(p, psi, e, mirada, uid, o, parpadeo):
    mug = _es(p, "mugman")
    w, wb = (138, 126) if mug else (114, 92)
    top, bot = -104, 104
    paja = AZUL if mug else ROJO
    c = math.cos(psi)
    cx = 46 * math.sin(psi)
    vis = 1 if c > 0.05 else 0
    # asa: queda hacia la espalda
    ax = -w * (c if abs(c) > 0.35 else 0.35)
    s = -1 if ax < 0 else 1
    asa = (f"M {f(ax * 0.8)} -62 C {f(ax + s * 82)} -88 {f(ax + s * 86)} 52 {f(ax * 0.7)} 58")
    hijos = [_lin(asa, TINTA, 42), _lin(asa, CREMA, 27), _lin(asa, "#d9cdb0", 8)]
    cuerpo = (f"M {f(-w)} {top} C {f(-w)} -20 {f(-w)} 40 {f(-wb)} 68 C {f(-wb + 16)} {bot + 4} -40 {bot + 10} 0 {bot + 10} "
              f"C 40 {bot + 10} {f(wb - 16)} {bot + 4} {f(wb)} 68 C {f(w)} 40 {f(w)} -20 {f(w)} {top} Z")
    cid = f"{uid}tz"
    sombra = (f"M {f(w * 0.45)} {top} C {f(w * 0.72)} 0 {f(w * 0.5)} 80 {f(-w * 0.2)} {bot + 20} "
              f"L {f(w + 30)} {bot + 20} L {f(w + 30)} {top} Z")
    hijos += [N("path", d=cuerpo, fill=CREMA),
              N("clipPath", [N("path", d=cuerpo)], id=cid),
              G(N("path", d=sombra, fill="#dfd1b2"), clip_path=f"url(#{cid})"),
              N("path", d=cuerpo, fill="none", stroke=TINTA, stroke_width=o * 1.25, stroke_linejoin="round"),
              _lin(f"M {f(-w + 22)} -62 C {f(-w + 18)} -20 {f(-w + 22)} 16 {f(-w + 34)} 46", "#ffffff", 13)]
    # boca de la taza, leche y pajita
    hijos += [N("ellipse", cx=0, cy=top, rx=w, ry=30, fill=CREMA, stroke=TINTA, stroke_width=o * 1.2),
              N("ellipse", cx=0, cy=top + 2, rx=w - 17, ry=19, fill="#cdbb97", stroke=TINTA, stroke_width=o * 0.6),
              N("ellipse", cx=0, cy=top + 6, rx=w - 30, ry=13, fill="#fffaf0")]
    bx = 34 + 24 * math.sin(psi)
    d = f"M {f(bx)} {top + 6} L {f(bx + 26)} -184 Q {f(bx + 34)} -214 {f(bx + 70)} -216"
    hijos += [_lin(d, TINTA, 38), _lin(d, CREMA, 25),
              _lin(d, paja, 25, stroke_dasharray="17 16", stroke_linecap_="butt")]
    # cara
    sep = 40
    rasgos = [_cejas(cx, sep, -52, e, o, vis, largo=22)]
    for lado in (-1, 1):
        rasgos.append(_ojo_pastel(cx + lado * sep, -6, 26, 34, lado, e, mirada, CREMA, uid, parpadeo, vis, o))
    rasgos += [N("ellipse", cx=cx - 74, cy=40, rx=19, ry=12, fill="#f08a78", opacity=0.55 * vis),
               N("ellipse", cx=cx + 74, cy=40, rx=19, ry=12, fill="#f08a78", opacity=0.55 * vis),
               _boca_goma(cx, 58, replace(e, boca_abajo=min(e.boca_abajo, 28)), uid, o, vis, 0.92),
               N("ellipse", cx=cx * 1.3, cy=31, rx=26, ry=20, fill="#e23b32", stroke=TINTA, stroke_width=o, opacity=vis),
               N("ellipse", cx=cx * 1.3 - 9, cy=24, rx=8, ry=5, fill="#ffc0b0", opacity=vis),
               _lagrimas(cx, sep, e, vis), _sudor(-w - 16, -40, e)]
    return G(*hijos, *rasgos)


def _cabeza_kettle(p, psi, e, mirada, uid, o, parpadeo):
    cobre, sombra_c = "#d8894a", "#b0632f"
    c = math.cos(psi)
    cx = 50 * math.sin(psi)
    vis = 1 if c > 0.05 else 0
    lado = 1 if math.sin(psi) >= -0.05 else -1
    arco = "M -92 -68 C -112 -212 112 -212 92 -68"
    pico = (f"M {f(lado * 96)} 22 C {f(lado * 156)} 12 {f(lado * 146)} -52 {f(lado * 186)} -82 "
            f"L {f(lado * 208)} -58 C {f(lado * 182)} -30 {f(lado * 194)} 54 {f(lado * 104)} 74 Z")
    cuerpo = ("M -80 -88 C -150 -40 -148 60 -112 96 C -76 128 76 128 112 96 C 148 60 150 -40 80 -88 "
              "C 40 -106 -40 -106 -80 -88 Z")
    cid = f"{uid}kt"
    hijos = [_lin(arco, TINTA, 34), _lin(arco, "#4a2e24", 20),
             _cam(pico, cobre, o, 1.2),
             N("path", d=cuerpo, fill=cobre),
             N("clipPath", [N("path", d=cuerpo)], id=cid),
             G(N("ellipse", cx=108, cy=30, rx=56, ry=150, fill=sombra_c), clip_path=f"url(#{cid})"),
             N("path", d=cuerpo, fill="none", stroke=TINTA, stroke_width=o * 1.25),
             _lin("M -108 -34 C -120 -2 -118 30 -106 52", "#ffd9a8", 14),
             _cam("M -84 -86 C -70 -138 70 -138 84 -86 C 40 -104 -40 -104 -84 -86 Z", sombra_c, o, 1.1),
             N("circle", cx=0, cy=-140, r=20, fill="#3a241a", stroke=TINTA, stroke_width=o)]
    rasgos = []
    for s in (-1, 1):
        rasgos.append(_ojo_pastel(cx + s * 36, -30, 22, 29, s, e, mirada, cobre, uid, parpadeo, vis, o))
    bigote = (f"M {f(cx)} 26 C {f(cx + 30)} 6 {f(cx + 70)} 24 {f(cx + 122)} 8 C {f(cx + 124)} 44 {f(cx + 108)} 50 {f(cx + 96)} 52 "
              f"C {f(cx + 96)} 74 {f(cx + 68)} 76 {f(cx + 54)} 64 C {f(cx + 42)} 84 {f(cx + 12)} 74 {f(cx)} 52 "
              f"C {f(cx - 12)} 74 {f(cx - 42)} 84 {f(cx - 54)} 64 C {f(cx - 68)} 76 {f(cx - 96)} 74 {f(cx - 96)} 52 "
              f"C {f(cx - 108)} 50 {f(cx - 124)} 44 {f(cx - 122)} 8 C {f(cx - 70)} 24 {f(cx - 30)} 6 {f(cx)} 26 Z")
    boca_op = 1 if e.boca_abajo - e.boca_arriba > 14 else 0
    ceja = _cejas(cx, 38, -72, e, o, vis, TINTA, 3.4, 24)
    ceja2 = _cejas(cx, 38, -72, e, o, vis, "#f6f4ee", 2.0, 24)
    rasgos += [ceja, ceja2,
               N("ellipse", cx=cx, cy=78, rx=26, ry=6 + max(0, e.boca_abajo) * 0.7, fill="#5a1420",
                 stroke=TINTA, stroke_width=o, opacity=vis * boca_op),
               _cam(bigote, "#f6f4ee", o, 1.0, vis),
               _lin(f"M {f(cx - 80)} 38 q 18 10 34 6 M {f(cx + 46)} 44 q 18 4 34 -6", "#c4c0b4", 6, vis),
               N("ellipse", cx=cx * 1.3, cy=12, rx=23, ry=19, fill="#e2685a", stroke=TINTA, stroke_width=o, opacity=vis),
               _lagrimas(cx, 36, e, vis), _sudor(-138, -50, e)]
    return G(*hijos, *rasgos)


def _cabeza_diablo(p, psi, e, mirada, uid, o, parpadeo):
    cx = 46 * math.sin(psi)
    vis = 1 if math.cos(psi) > 0.05 else 0
    base, filo = p.piel, "#7a55a8"
    hijos = []
    for s in (-1, 1):
        cuerno = (f"M {f(s * 46)} -92 C {f(s * 128)} -108 {f(s * 176)} -168 {f(s * 140)} -262 "
                  f"C {f(s * 214)} -206 {f(s * 208)} -76 {f(s * 100)} -44 Z")
        oreja = f"M {f(s * 104)} -18 L {f(s * 196)} -48 Q {f(s * 160)} 22 {f(s * 106)} 40 Z"
        hijos += [_cam(cuerno, "#3b2450", o, 1.35),
                  _lin(f"M {f(s * 154)} -238 C {f(s * 190)} -188 {f(s * 182)} -112 {f(s * 124)} -76", "#b07ae0", 10),
                  _lin(f"M {f(s * 130)} -122 q {f(s * 24)} 10 {f(s * 46)} 4 M {f(s * 100)} -96 q {f(s * 24)} 14 {f(s * 50)} 14", TINTA, 7),
                  _cam(oreja, base, o, 1.2)]
    craneo = ("M -112 -24 C -112 -100 -64 -124 0 -124 C 64 -124 112 -100 112 -24 C 138 20 128 76 72 108 "
              "C 40 134 16 140 0 162 C -16 140 -40 134 -72 108 C -128 76 -138 20 -112 -24 Z")
    hijos += [N("path", d=craneo, fill=base, stroke=TINTA, stroke_width=o * 1.3),
              _lin("M -100 -42 C -88 -92 -48 -110 -8 -112", filo, 10),
              _lin("M -114 22 C -112 56 -96 78 -74 92", filo, 9),
              _cam("M -22 -122 Q -4 -176 22 -152 Q 8 -150 20 -122 Z", base, o)]
    rasgos = []
    for s in (-1, 1):
        ex, ey = cx + s * 46, -34
        alto = 30 * (1.15 - max(0, e.parpado - 0.1) * 0.9)
        d = (f"M {f(ex - s * 36)} {f(ey + 10 + e.parpado_ang * 14)} Q {f(ex - s * 8)} {f(ey - alto)} {f(ex + s * 42)} {f(ey - 20)} "
             f"Q {f(ex + s * 30)} {f(ey + alto)} {f(ex - s * 36)} {f(ey + 10 + e.parpado_ang * 14)} Z")
        px, py = ex + mirada[0] * 12, ey - 3 + mirada[1] * 8
        k = e.pupila ** 0.5
        rombo = f"M {f(px)} {f(py - 24 * k)} L {f(px + 11 * k)} {f(py)} L {f(px)} {f(py + 24 * k)} L {f(px - 11 * k)} {f(py)} Z"
        ojo = G(N("path", d=d, fill=p.ojos, stroke=TINTA, stroke_width=o * 1.2),
                N("path", d=rombo, fill="#1a0c14"),
                N("circle", cx=px - 5, cy=py - 9, r=4, fill="#ffffff"), opacity=vis)
        rasgos.append(_parpadeo(ojo, ex, ey, parpadeo))
    rasgos.append(_cejas(cx, 46, -76, e, o, vis, filo, 2.2, 30))
    # la sonrisa de oreja a oreja
    abre = max(8.0, (e.boca_abajo - e.boca_arriba) * 1.5)
    cae = (e.comisura_a + e.comisura_b) / 2
    a, b = (cx - 100, 30 + cae * 2.2), (cx + 100, 30 + cae * 2.2)
    d = (f"M {_pt(a)} C {f(cx - 40)} {f(62 - cae)} {f(cx + 40)} {f(62 - cae)} {_pt(b)} "
         f"C {f(cx + 68)} {f(72 + abre * 1.25 - cae * 2)} {f(cx - 68)} {f(72 + abre * 1.25 - cae * 2)} {_pt(a)} Z")
    cid = f"{uid}bd"
    dientes = f"M {f(cx - 104)} {f(a[1] - 6)} "
    for i in range(1, 11):
        x = cx - 104 + 20.8 * i
        dientes += f"L {f(x - 10.4)} {f(74 - cae * 0.6)} L {f(x)} {f(48 - cae * 0.4)} "
    dientes += f"L {f(cx + 104)} 0 L {f(cx - 104)} 0 Z"
    rasgos += [G(N("clipPath", [N("path", d=d)], id=cid),
                 N("path", d=d, fill="#8a1830"),
                 G(N("path", d=dientes, fill="#fff6dc", stroke=TINTA, stroke_width=4),
                   N("ellipse", cx=cx, cy=78 + abre - cae, rx=56, ry=20, fill="#e0485a"),
                   clip_path=f"url(#{cid})"),
                 N("path", d=d, fill="none", stroke=TINTA, stroke_width=o * 1.4, stroke_linejoin="round"),
                 _lin(f"M {f(a[0] - 8)} {f(a[1] - 12)} Q {f(a[0] - 4)} {f(a[1] + 2)} {f(a[0] + 4)} {f(a[1] + 12)} "
                      f"M {f(b[0] + 8)} {f(b[1] - 12)} Q {f(b[0] + 4)} {f(b[1] + 2)} {f(b[0] - 4)} {f(b[1] + 12)}", filo, o),
                 opacity=vis),
               _cam(f"M {f(cx - 14)} 6 Q {f(cx)} -4 {f(cx + 14)} 6 Q {f(cx + 4)} 28 {f(cx)} 28 Q {f(cx - 4)} 28 {f(cx - 14)} 6 Z",
                    "#b02c50", o, 0.9, vis)]
    return G(*hijos, *rasgos)


_PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)],
         4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
         6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def _cabeza_rey(p, psi, e, mirada, uid, o, parpadeo):
    cx = 42 * math.sin(psi)
    vis = 1 if math.cos(psi) > 0.05 else 0
    lado = "M 108 -88 L 156 -128 L 156 66 L 108 108 Z"
    techo = "M -108 -88 L -60 -128 L 156 -128 L 108 -88 Z"
    hijos = [_cam(lado, "#d8d0bc", o, 1.25), _cam(techo, "#fffaf0", o, 1.25),
             N("rect", x=-112, y=-92, width=224, height=204, rx=30, fill=CREMA, stroke=TINTA, stroke_width=o * 1.3)]
    for x, y in ((132, -62), (132, -10), (132, 42)):
        hijos.append(N("ellipse", cx=x, cy=y, rx=8, ry=13, fill=TINTA))
    for x, y in ((-24, -108), (64, -108)):
        hijos.append(N("ellipse", cx=x, cy=y, rx=17, ry=8, fill=TINTA))
    for x, y in ((-86, -66), (86, -66), (-86, 86), (86, 86)):
        hijos.append(N("circle", cx=x, cy=y, r=11, fill=TINTA))
    rasgos = []
    astuto = replace(e, parpado=max(e.parpado, 0.38))
    for s in (-1, 1):
        rasgos.append(_ojo_pastel(cx + s * 34, -28, 22, 30, s, astuto, mirada, CREMA, uid, parpadeo, vis, o))
    bigote = (f"M {f(cx)} 30 C {f(cx + 30)} 16 {f(cx + 52)} 44 {f(cx + 90)} 14 C {f(cx + 74)} 58 {f(cx + 26)} 54 {f(cx)} 40 "
              f"C {f(cx - 26)} 54 {f(cx - 74)} 58 {f(cx - 90)} 14 C {f(cx - 52)} 44 {f(cx - 30)} 16 {f(cx)} 30 Z")
    rasgos += [_cejas(cx, 34, -68, e, o, vis, largo=22, grosor=1.8),
               _boca_goma(cx, 62, e, uid, o, vis, 0.95),
               _cam(bigote, NEGRO, o, 0.6, vis),
               N("ellipse", cx=cx * 1.3, cy=12, rx=18, ry=15, fill="#e2685a", stroke=TINTA, stroke_width=o, opacity=vis)]
    return G(*hijos, *rasgos)


def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    if not _goma(p):
        return _cabeza_base(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)
    e = cara.expresion(expr)
    fn = (_cabeza_kettle if _es(p, "kettle") else _cabeza_diablo if _es(p, "diablo")
          else _cabeza_rey if _es(p, "rey") else _cabeza_taza)
    return T("translate", f"0 {f(baja * 0.6)}", fn(p, psi, e, mirada, uid, o, parpadeo))


def pelo_detras(p, psi):
    return G() if _goma(p) else _detras_base(p, psi)


rig.Esqueleto.__init__ = _init
rig._torso = _torso
rig._brazo = _brazo
rig._pierna = _pierna
cara.cabeza = cabeza
cara.pelo_detras = pelo_detras


# ================================================================ utilidades

class Actor(rig.Actor):
    """Menos intermedios por gesto: con easing de goma bastan y el SVG pesa menos."""

    def fotogramas_clave(self, pasos=3):
        return super().fotogramas_clave(pasos)


class Ciclico(Actor):
    """Para pasos y saltos repetidos: solo las poses extremas, o el SVG se dispara."""

    def fotogramas_clave(self, pasos=1):
        return super().fotogramas_clave(pasos)


def suelto(uid, i, actor, enc, dur):
    return Plano(uid, dur)._actor(i, actor, enc)


def pies(x, y, s):
    return Encuadre(x, y, s)


def cabeza_en(actor, x, y, s):
    """Encuadre que deja el centro de la cabeza del actor en (x, y)."""
    e = actor.esqueleto()
    c = e.xy(e.cabeza3)
    return Encuadre(x - c[0] * s, y - c[1] * s, s)


def mano_en(actor, enc, n="b", estado=None):
    e = actor.esqueleto(estado)
    return enc.punto(e.xy(e.brazos3[n][2]))


def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, [str(v) for v in valores], dur, curvas)}{hijos}</g>"


def en(x, y, hijos, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{hijos}</g>'


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, valores, dur, f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas)
            + "</g>")


def rebote(svg, x, y, periodo=0.8, desfase=0.0, k=0.035):
    """Estirar y aplastar desde los pies: el vaivén de los dibujos antiguos."""
    v = ["1 1", f"{f(1 + k)} {f(1 - k)}", "1 1", f"{f(1 - k * 0.7)} {f(1 + k * 0.7)}", "1 1"]
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{ciclo("scale", v, periodo, desfase)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{svg}</g></g></g>')


def salta(svg, x, y, t, dur, desde=(0, -700)):
    """Entrada a lo goma: cae, se aplasta, se estira y se asienta."""
    cae = anim("translate", [0, t, t + 0.3], [f"{desde[0]} {desde[1]}", f"{desde[0]} {desde[1]}", "0 0"], dur,
               f'<g transform="translate({f(x)} {f(y)})">'
               + anim("scale", [0, t + 0.22, t + 0.34, t + 0.5, t + 0.66, t + 0.82],
                      ["0.85 1.2", "0.85 1.2", "1.25 0.76", "0.9 1.13", "1.06 0.95", "1 1"], dur,
                      f'<g transform="translate({f(-x)} {f(-y)})">{svg}</g>', SUAVE) + "</g>", ARRANCA)
    return cae


def aparece(svg, t, fundido=0.2, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.3):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def brota(svg, x, y, t, dur):
    """Aparece creciendo desde un punto, con rebote."""
    return aparece(f'<g transform="translate({f(x)} {f(y)})">'
                   + anim("scale", [0, t, t + 0.22, t + 0.36, t + 0.5], [0.05, 0.05, 1.18, 0.92, 1], dur,
                          f'<g transform="translate({f(-x)} {f(-y)})">{svg}</g>', SUAVE) + "</g>", t, 0.12)


def destello(t, color="#fff6d0", op=0.8, dur=0.4):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def sombra(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.15)}" fill="#0e0a1a" opacity="{op}"/>'


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}" opacity="{f(op)}"{b}>{extra}</circle>'


def elip(x, y, rx, ry, fill, borde=0, op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" opacity="{f(op)}"{b}/>'


def texto(x, y, t, tam, color, borde=0, giro=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" stroke-linejoin="round" paint-order="stroke"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" transform="rotate({giro} {f(x)} {f(y)})" '
            f'font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="{tam}" fill="{color}"{b}>{t}</text>')


def rayos(cx, cy, color, op, n=18, vuelta=24):
    d = ""
    for i in range(n):
        a = 2 * math.pi * i / n
        b = a + math.pi / n
        d += (f"M {f(cx)} {f(cy)} L {f(cx + 1700 * math.cos(a))} {f(cy + 1700 * math.sin(a))} "
              f"L {f(cx + 1700 * math.cos(b))} {f(cy + 1700 * math.sin(b))} Z ")
    return (f'<g opacity="{op}"><path d="{d}" fill="{color}"/>'
            f'<animateTransform attributeName="transform" type="rotate" dur="{f(vuelta)}s" repeatCount="indefinite" '
            f'values="0 {f(cx)} {f(cy)};360 {f(cx)} {f(cy)}"/></g>')


def estrella(x, y, k, color="#fff6c0", periodo=1.1, desfase=0.0):
    d = f"M 0 {f(-k)} Q 3 -3 {f(k)} 0 Q 3 3 0 {f(k)} Q -3 3 {f(-k)} 0 Q -3 -3 0 {f(-k)} Z"
    return en(x, y, f'<g>{ciclo("scale", [0.25, 1, 0.25], periodo, desfase)}'
                    f'<path d="{d}" fill="{color}" stroke="{TINTA}" stroke-width="3"/></g>')


def chispas(semilla, cx, cy, rx, ry, n=14, color="#fff6c0", k=22):
    rnd = random.Random(semilla)
    return "".join(estrella(cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry), rnd.uniform(k * 0.5, k),
                            color, rnd.uniform(0.7, 1.5), rnd.uniform(0, 1.5)) for _ in range(n))


def nota_grano(semilla, n=26):
    """Motas y rayas de película vieja, que saltan de sitio."""
    rnd = random.Random(semilla)
    d = ""
    for _ in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        d += f"M {f(x)} {f(y)} l {f(rnd.uniform(-3, 3))} {f(rnd.choice((1, 2, 2, 34)))} "
    return (f'<g opacity="0.28"><path d="{d}" fill="none" stroke="#fff4d8" stroke-width="4" stroke-linecap="round"/>'
            '<animateTransform attributeName="transform" type="translate" dur="0.5s" calcMode="discrete" '
            'repeatCount="indefinite" values="0 0;-140 260;90 -310;210 130;-60 -90"/></g>')


def dado(x, y, lado, cara_, giro=0, color="#fffaf0"):
    d = r(-lado / 2, -lado / 2, lado, lado, color, lado * 0.055, lado * 0.18)
    d += r(-lado / 2 + lado * 0.06, lado * 0.28, lado * 0.88, lado * 0.16, "#d9cfb8", 0, lado * 0.08)
    for i, j in _PIPS[cara_]:
        d += circ(i * lado * 0.26, j * lado * 0.26, lado * 0.095, ROJO if cara_ == 1 else TINTA)
    return en(x, y, d, 1, giro)


def ficha(x, y, color, rad=34):
    return (elip(x, y, rad, rad * 0.42, color, 5)
            + f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rad * 0.62)}" ry="{f(rad * 0.25)}" fill="none" stroke="#fff6e0" stroke-width="5" stroke-dasharray="12 10"/>')


def pila(x, y, n, color, rad=36):
    return "".join(ficha(x + (i % 2) * 4, y - i * 15, color, rad) for i in range(n))


def bombillas(puntos, rad=13, color="#ffe58a"):
    """Luces que se persiguen: la mitad encendida y la otra mitad, a destiempo."""
    out = ""
    for fase in (0, 1):
        g = "".join(circ(x, y, rad, color, 4) + circ(x, y, rad * 1.9, color, 0, 0.22) for x, y in puntos[fase::2])
        out += (f'<g>{g}<animate attributeName="opacity" dur="0.6s" begin="{-0.3 * fase}s" repeatCount="indefinite" '
                'calcMode="discrete" values="1;0.35"/></g>')
    return out


def ruleta(x, y, rad, periodo=5.0):
    g = circ(0, 0, rad + 20, "#7a4422", 9)
    n = 16
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        g += p_(f"M 0 0 L {f(rad * math.cos(a))} {f(rad * math.sin(a))} A {rad} {rad} 0 0 1 "
                f"{f(rad * math.cos(b))} {f(rad * math.sin(b))} Z", ROJO if i % 2 else NEGRO, 3)
    g += circ(0, 0, rad * 0.52, "#b07a3a", 7) + circ(0, 0, rad * 0.16, ORO, 6)
    g += p_(f"M {-rad * 0.5} 0 H {rad * 0.5} M 0 {-rad * 0.5} V {rad * 0.5}", borde=10, color=ORO)
    return en(x, y, f'<g><animateTransform attributeName="transform" type="rotate" dur="{periodo}s" '
                    f'repeatCount="indefinite" values="0;360"/>{g}</g>')


def llama(x, y, k, desfase=0.0, color="#ff7a1e"):
    g = (p_("M -60 0 C -80 -70 -20 -90 -30 -170 C 20 -130 14 -90 30 -76 C 44 -100 40 -118 54 -130 C 84 -80 80 -30 58 0 Z", color, 7)
         + p_("M -32 0 C -40 -40 -4 -50 -6 -94 C 24 -60 38 -40 30 0 Z", "#ffd34a"))
    return en(x, y, f'<g>{ciclo("scale", ["1 1", "0.9 1.18", "1.08 0.9", "1 1"], 0.55, desfase)}{g}</g>', k)


def disparo(uid, x0, y0, x1, y1, t, dur, vuelo=0.34, color="#4fd8ff", k=1.0):
    """Proyectil de energía con estela que sale en `t` y revienta al llegar."""
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    largo = math.hypot(x1 - x0, y1 - y0)
    bala = (atm.brillo(uid + "bb", 0, 0, 74, 74, color, 0.95)
            + p_("M -170 0 Q -60 -30 0 -30 Q 34 -30 34 0 Q 34 30 0 30 Q -60 30 -170 0 Z", color, 6)
            + p_("M -90 0 Q -30 -15 2 -15 Q 20 -15 20 0 Q 20 15 2 15 Q -30 15 -90 0 Z", "#ffffff"))
    viaje = anim("translate", [0, t, t + vuelo], ["0 0", "0 0", f"{f(largo)} 0"], dur,
                 f"<g>{bala}</g>", "0.3 0 0.7 1")
    vivo = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(t)}s" end="{f(t + vuelo)}s"/>{viaje}</g>')
    boca = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(t)}s" end="{f(t + 0.14)}s"/>'
            + estrella(0, 0, 70, "#eafcff", 0.3) + "</g>")
    golpe = brota(explosion(0, 0, 90, color), 0, 0, t + vuelo, dur)
    return en(x0, y0, vivo + boca, k, ang) + en(x1, y1, se_va(golpe, t + vuelo + 0.3, 0.2), k)


def explosion(x, y, rad, color="#4fd8ff"):
    pts = []
    for i in range(18):
        a = math.pi * 2 * i / 18
        k = rad if i % 2 == 0 else rad * 0.55
        pts.append(f"{f(x + k * math.cos(a))} {f(y + k * math.sin(a))}")
    return p_("M " + " L ".join(pts) + " Z", color, 8) + circ(x, y, rad * 0.38, "#ffffff")


def nube(x, y, k=1.0, color="#fdf6e4"):
    d = ("M -110 30 C -150 30 -150 -30 -104 -30 C -110 -86 -30 -100 -8 -58 C 14 -110 110 -90 98 -34 "
         "C 150 -40 152 30 104 30 Z")
    return en(x, y, f'<g>{ciclo("translate", ["0 0", "26 0", "0 0"], 5.0, x / 300)}{p_(d, color, 7)}</g>', k)


def alma(x, y, k, mug=False, desfase=0.0, paja=False):
    """El alma de un deudor: un fantasmita azulado con carita."""
    g = (atm.brillo(f"al{int(x)}_{int(y)}{int(desfase * 10)}", 0, 0, 120, 130, "#9af0ff", 0.75)
         + p_("M -52 -10 C -52 -92 52 -92 52 -10 C 52 24 34 40 46 76 C 18 66 14 44 0 68 C -14 44 -22 68 -46 74 "
              "C -34 40 -52 24 -52 -10 Z", "#d4fbff", 7, op=0.95)
         + elip(-18, -28, 9, 15, TINTA) + elip(18, -28, 9, 15, TINTA) + elip(0, 6, 11, 14 if mug else 9, TINTA))
    if paja:
        tubo = "M 10 -66 L 26 -112 L 50 -116"
        g += (elip(0, -66, 36, 10, "#a8dce8", 5) + p_(tubo, borde=19) + p_(tubo, borde=11, color=AZUL if mug else ROJO)
              + circ(0, -10, 9, "#e23b32", 4))
    return en(x, y, f'<g>{ciclo("translate", ["0 0", "0 -22", "0 0"], 1.3, desfase)}{g}</g>', k)


def contrato(x, y, k=1.0, giro=0):
    g = (p_("M -70 -92 H 70 V 80 Q 52 100 36 82 Q 18 100 0 82 Q -18 100 -36 82 Q -52 100 -70 80 Z", "#f0dca8", 7)
         + p_("M -46 -44 H 46 M -46 -16 H 46 M -46 12 H 30", borde=8, color="#8a7250")
         + p_("M -46 -68 H 46", borde=13, color=TINTA) + circ(32, 48, 20, ROJO, 5))
    return en(x, y, g, k, giro)


# ================================================================ jefes

def flor(x, y, k, uid, herida=None, dur=4.0):
    """La flor gigante con cara, plantada en (x, y)."""
    g = ""
    tallo = "M 0 0 C -50 -100 60 -190 0 -330"
    g += p_(tallo, borde=62) + p_(tallo, borde=46, color="#3f9a46")
    for s, gr in ((-1, "-9;10;-9"), (1, "10;-9;10")):
        hoja_ = p_(f"M 0 0 C {s * 70} -80 {s * 180} -70 {s * 210} -130 C {s * 196} -20 {s * 100} 40 0 0 Z", "#4fb356", 9)
        hoja_ += p_(f"M {s * 14} -6 Q {s * 110} -40 {s * 180} -100", borde=7, color="#2c7a36")
        g += en(0, -130, f'<g><animateTransform attributeName="transform" type="rotate" dur="1.1s" repeatCount="indefinite" values="{gr}"/>{hoja_}</g>')
    petalos = ""
    for i in range(12):
        petalos += f'<g transform="rotate({i * 30})">{p_("M -50 -120 C -100 -250 100 -250 50 -120 Z", "#ffb62e" if i % 2 else "#f8902a", 9)}</g>'
    cab = f'<g>{ciclo("rotate", ["-4", "4", "-4"], 1.6)}{petalos}</g>'
    cab += circ(0, 0, 148, "#ffe27a", 10)
    for s in (-1, 1):
        cab += elip(s * 52, -34, 36, 46, "#fffdf4", 8) + elip(s * 42, -22, 18, 28, TINTA)
        cab += p_(f"M {s * 42} -22 l {s * -2} -34 l {s * 24} 14 Z", "#fffdf4")
        cab += p_(f"M {s * 106} -108 L {s * 16} -68", borde=22)
    boca = "M -92 34 Q 0 66 92 34 Q 70 126 0 128 Q -70 126 -92 34 Z"
    cab += p_(boca, "#7a1830", 10)
    cab += p_("M -76 44 L -52 76 L -30 54 L -8 84 L 14 56 L 36 82 L 56 52 L 78 42 Q 0 66 -76 44 Z", "#fffdf4", 5)
    g += en(0, -420, f'<g>{ciclo("translate", ["0 0", "0 16", "0 0"], 0.9)}{cab}</g>')
    g += elip(0, 6, 120, 30, "#6a4226", 8)
    return en(x, y, g, k)


def dragon(x, y, k, uid):
    """Cabeza y cuello de un dragón verde que asoma, mirando a la izquierda."""
    verde, panza = "#4ea84a", "#d8e27a"
    ala = "M 90 -30 C 160 -230 330 -250 380 -190 C 330 -180 340 -130 350 -100 C 300 -130 280 -90 290 -50 C 240 -80 200 -40 200 10 Z"
    g = en(0, 0, f'<g>{ciclo("rotate", ["-6", "10", "-6"], 0.8)}{p_(ala, "#2f7a48", 10)}</g>')
    cuello = "M 60 300 C 40 190 190 160 150 30 C 130 -40 40 -60 0 -40"
    g += p_(cuello, borde=150) + p_(cuello, borde=132, color=verde)
    g += p_("M 26 300 C 8 190 150 160 116 40", borde=34, color=panza)
    for px, py, gr in ((186, 190, 70), (210, 90, 90), (176, -20, 40), (80, -116, 5)):
        g += en(px, py, p_("M -30 20 L 0 -46 L 30 20 Z", "#f0a030", 8), 1, gr)
    cab = (p_("M 40 -100 C 80 -180 150 -170 170 -200 C 180 -130 130 -90 80 -70 Z", "#e8d8a0", 9)
           + p_("M 90 -60 C 90 -140 -30 -150 -70 -90 C -110 -100 -220 -80 -240 -20 C -250 30 -180 30 -120 20 "
                "C -60 30 -10 70 50 50 C 100 30 100 -20 90 -60 Z", verde, 11)
           + p_("M -236 14 C -190 110 -80 100 -20 52 C -80 40 -150 20 -236 14 Z", verde, 11)
           + p_("M -224 18 C -170 66 -90 76 -40 52 C -100 36 -150 26 -224 18 Z", "#8a1c30", 7)
           + p_("M -200 18 l 16 30 l 14 -26 l 18 32 l 18 -28 l 18 28", "#fffdf4", 5)
           + elip(-20, -76, 38, 44, "#fffdf4", 9) + elip(-32, -68, 17, 26, TINTA)
           + p_("M -32 -68 l -4 -34 l 24 16 Z", "#fffdf4")
           + p_("M -76 -124 L 22 -116", borde=22) + circ(-200, -44, 11, TINTA) + circ(-156, -52, 9, TINTA))
    g += f'<g>{ciclo("translate", ["0 0", "-18 14", "0 0"], 1.0)}{cab}</g>'
    return en(x, y, g, k)


def barco_pirata(x, y, k, uid):
    """El barco pirata con cara en el casco."""
    madera, osc = "#a8602e", "#7a4220"
    g = p_("M 0 -90 V -430 M 130 -90 V -340", borde=28) + p_("M 0 -90 V -430 M 130 -90 V -340", borde=16, color=osc)
    g += p_("M -150 -390 C -60 -420 60 -420 140 -390 C 110 -320 110 -240 150 -180 C 50 -160 -70 -160 -160 -180 C -120 -250 -120 -320 -150 -390 Z", "#f3e6c4", 10)
    g += circ(-6, -300, 42, "#fffdf4", 7) + circ(-22, -304, 11, TINTA) + circ(12, -304, 11, TINTA)
    g += p_("M -28 -268 H 16 M -20 -272 v 16 M -6 -272 v 16 M 8 -272 v 16", borde=6)
    g += p_("M -50 -250 L 44 -196 M 44 -250 L -50 -196", borde=16, color="#4a3a44")
    g += f'<g>{ciclo("scale", ["1 1", "0.86 1.08", "1 1"], 0.5)}{p_("M 2 -430 L 96 -404 L 2 -374 Z", ROJO, 8)}</g>'
    casco = "M -260 -110 L -150 -130 H 180 L 230 -200 L 270 -190 C 260 -40 180 70 60 84 H -90 C -200 70 -250 -20 -260 -110 Z"
    g += p_(casco, madera, 12)
    g += p_("M -236 -40 C -120 -26 120 -26 250 -60 M -196 34 C -100 48 100 48 190 20", borde=7, color=osc)
    for s, ex in ((1, -130), (-1, 20)):
        g += elip(ex, -62, 40, 46, "#fffdf4", 9) + elip(ex - 8, -54, 17, 26, TINTA)
        g += p_(f"M {ex - 8} -54 l -2 -34 l 24 16 Z", "#fffdf4")
        g += p_(f"M {ex - s * 50} -126 L {ex + s * 40} -98", borde=20)
    g += p_("M -190 6 Q -60 -20 100 2 Q 40 70 -60 68 Q -150 62 -190 6 Z", "#5a1420", 10)
    g += p_("M -168 2 l 20 30 l 24 -38 l 26 34 l 26 -36 l 26 34 l 26 -34 l 24 28 l 18 -22", "#fffdf4", 6)
    olas = "M -340 70 Q -280 30 -220 70 T -100 70 T 20 70 T 140 70 T 260 70 T 340 70 V 110 Q 0 180 -340 110 Z"
    barca = f'<g>{ciclo("rotate", ["-3", "3", "-3"], 1.8)}{g}</g>'
    mar = f'<g>{ciclo("translate", ["0 0", "-40 0", "0 0"], 1.6)}{p_(olas, "#2c7ab0", 9)}</g>'
    return en(x, y, barca + mar, k)


# ================================================================ escenarios

def colinas(uid, hz=900, cielo=("#57b7d8", "#f6e2a8")):
    g = grad(f"{uid}ci", [(0, cielo[0]), (1, cielo[1])]) + r(X0, -200, ANCHO, hz + 300, f"url(#{uid}ci)")
    g += nube(200, 330, 0.9) + nube(830, 500, 0.7)
    g += p_(f"M {X0} {hz} C 20 {hz - 260} 300 {hz - 270} 440 {hz - 20} C 600 {hz - 330} 940 {hz - 320} {X0 + ANCHO} {hz - 60} V {H + 200} H {X0} Z", "#7fbf6a", 8)
    g += p_(f"M {X0} {hz + 60} C 180 {hz - 80} 380 {hz - 30} 540 {hz + 60} C 720 {hz - 60} 940 {hz - 70} {X0 + ANCHO} {hz + 30} V {H + 200} H {X0} Z", "#57a24e", 9)
    for x, y in ((90, hz + 150), (930, hz + 120), (840, hz + 340), (170, hz + 380)):
        flores = "".join(elip(22 * math.cos(a), 22 * math.sin(a), 17, 17, "#fdf6e4", 4) for a in
                         [i * math.pi / 3 for i in range(6)]) + circ(0, 0, 17, ORO, 4)
        g += p_(f"M {x} {y} v 70", borde=10, color="#2c7a36") + en(x, y, f'<g>{ciclo("rotate", ["-14", "14", "-14"], 1.2, x / 500)}{flores}</g>')
    return g


def casino_int(uid, hz=1020, ruletas=True, tono=("#7a1f34", "#3a0e26")):
    g = grad(f"{uid}pa", [(0, tono[1]), (1, tono[0])]) + r(X0, -200, ANCHO, hz + 200, f"url(#{uid}pa)")
    for x in range(-100, 1150, 130):
        g += p_(f"M {x} -200 V {hz}", borde=44, color="#8e2a40", op=0.45)
    if ruletas:
        g += ruleta(150, 560, 130) + ruleta(890, 500, 110, 6.5)
    for s, x in ((1, X0), (-1, X0 + ANCHO)):
        cort = (f"M {x} -200 H {x + s * 330} C {x + s * 310} 100 {x + s * 200} 260 {x + s * 170} 420 "
                f"C {x + s * 220} 700 {x + s * 200} 900 {x + s * 220} {hz} H {x} Z")
        g += p_(cort, "#c22a3a", 9)
        g += p_(f"M {x + s * 240} -200 C {x + s * 210} 100 {x + s * 140} 260 {x + s * 140} 420 "
                f"C {x + s * 170} 700 {x + s * 140} 860 {x + s * 160} {hz}", borde=22, color="#8a1430")
        g += circ(x + s * 180, 430, 30, ORO, 7)
    g += bombillas([(x, 190 + 80 * math.sin((x - 60) / 900 * math.pi) * -1) for x in range(60, 1000, 82)])
    g += r(X0, hz, ANCHO, H, "#2a1a2e", 0)
    ys = [hz, hz + 60, hz + 140, hz + 250, hz + 400, hz + 620]
    for j, (y0, y1) in enumerate(zip(ys, ys[1:])):
        for i in range(-7, 8):
            if (i + j) % 2:
                k0, k1 = 1 + (y0 - hz) / 260, 1 + (y1 - hz) / 260
                g += p_(f"M {f(512 + i * 90 * k0)} {y0} H {f(512 + (i + 1) * 90 * k0)} L {f(512 + (i + 1) * 90 * k1)} {y1} "
                        f"H {f(512 + i * 90 * k1)} Z", "#e8d8b0", op=0.85)
    g += p_(f"M {X0} {hz} H {X0 + ANCHO}", borde=16, color=ORO)
    return g


def mesa(y, borde="#8a5a2a", tapete="#1f7a52"):
    """Mesa de juego vista de frente: tapete desde `y` hacia abajo."""
    return (p_(f"M -60 {y + 50} C 180 {y - 40} 844 {y - 40} 1084 {y + 50} V {H + 200} H -60 Z", borde, 10)
            + p_(f"M -10 {y + 80} C 220 {y + 4} 804 {y + 4} 1034 {y + 80} V {H + 200} H -10 Z", tapete, 8)
            + f'<path d="M 50 {y + 150} C 300 {y + 80} 724 {y + 80} 974 {y + 150}" fill="none" stroke="#f0e4b8" stroke-width="7" opacity="0.6"/>')


def casita_int(uid, hz=1040):
    g = r(X0, -200, ANCHO, hz + 200, "#e8b86a")
    for x in range(-100, 1150, 120):
        g += p_(f"M {x} -200 V {hz}", borde=36, color="#dca452", op=0.6)
    vista = (r(90, 330, 320, 380, "#8ad0e0") + p_("M 90 620 Q 170 500 260 610 Q 340 490 410 580 V 710 H 90 Z", "#6ab05a", 7)
             + circ(330, 410, 44, "#ffe070", 6))
    g += f'<clipPath id="{uid}ve"><rect x="90" y="330" width="320" height="380" rx="150"/></clipPath>'
    g += f'<g clip-path="url(#{uid}ve)">{vista}</g>'
    g += r(90, 330, 320, 380, "none", 26, 150) + r(90, 330, 320, 380, "none", 0, 150)
    g += p_("M 250 330 V 710 M 90 520 H 410", borde=16, color="#7a4a26")
    g += r(640, 420, 420, 34, "#8a5a30", 8, 8)
    for i, (x, c) in enumerate(((690, "#c2462c"), (800, "#3a7aa0"), (910, "#5a8a48"))):
        g += p_(f"M {x - 36} 420 C {x - 52} 350 {x - 22} 340 {x - 20} 322 H {x + 20} C {x + 22} 340 {x + 52} 350 {x + 36} 420 Z", c, 7)
    g += r(X0, hz, ANCHO, H, "#9a5c30", 0) + p_(f"M {X0} {hz} H {X0 + ANCHO}", borde=14)
    for y in (hz + 90, hz + 210, hz + 370):
        g += p_(f"M {X0} {y} H {X0 + ANCHO}", borde=7, color="#70401e")
    g += elip(512, hz + 210, 420, 120, "#c2462c", 9) + elip(512, hz + 210, 320, 86, "#e8a040", 7)
    return g


def infierno(uid, hz=1040):
    g = grad(f"{uid}in", [(0, "#24081c"), (0.7, "#8a1c24"), (1, "#e8601c")]) + r(X0, -200, ANCHO, hz + 200, f"url(#{uid}in)")
    g += atm.brillo(uid + "fu", 512, hz - 80, 640, 520, "#ffb030", 0.65)
    for x, h_ in ((10, 640), (180, 470), (850, 500), (1010, 660)):
        g += p_(f"M {x - 75} {hz + 30} L {x - 50} {hz - h_ + 40} H {x + 50} L {x + 75} {hz + 30} Z", "#3a1028", 9)
        g += r(x - 70, hz - h_, 140, 40, "#5a1830", 8, 10) + llama(x, hz - h_, 0.55, x / 700)
    for i, x in enumerate(range(20, 1060, 115)):
        g += llama(x, hz + 16, 1.05 + 0.4 * ((i * 7) % 3) / 2, i * 0.17, "#f25a1c")
    g += r(X0, hz, ANCHO, H, "#2a0c1c", 0) + p_(f"M {X0} {hz} H {X0 + ANCHO}", borde=16, color="#ff8a2a")
    for y in (hz + 110, hz + 260):
        g += p_(f"M {X0} {y} H {X0 + ANCHO}", borde=8, color="#4a1830")
    return g


def casino_ext(uid):
    g = grad(f"{uid}ni", [(0, "#10123a"), (1, "#6a2a6a")]) + r(X0, -200, ANCHO, H + 200, f"url(#{uid}ni)")
    rnd = random.Random(9)
    for _ in range(26):
        g += estrella(rnd.uniform(40, 980), rnd.uniform(40, 500), rnd.uniform(8, 16), "#fff6d0", rnd.uniform(1, 2.4), rnd.random())
    g += circ(150, 320, 66, "#fdf2c4", 7)
    for s, x in ((1, 250), (-1, 774)):
        haz = f"M {x} 700 L {x - s * 330} -100 L {x - s * 150} -100 Z"
        g += en(x, 700, f'<g>{ciclo("rotate", [str(-9 * s), str(9 * s), str(-9 * s)], 2.6)}{en(-x, -700, p_(haz, "#ffe9a0", op=0.16))}</g>')
    g += p_("M 150 1100 V 640 Q 512 470 874 640 V 1100 Z", "#8a2440", 11)
    g += p_("M 40 1100 V 760 L 150 700 V 1100 Z M 984 1100 V 760 L 874 700 V 1100 Z", "#651a34", 10)
    g += dado(300, 560, 130, 5, -14) + dado(726, 556, 130, 2, 16)
    g += r(232, 596, 560, 170, "#f4bf35", 11, 40) + r(256, 618, 512, 126, "#3a0e26", 7, 28)
    g += texto(512, 716, "CASINO", 100, "#ffe58a", 12)
    g += bombillas([(x, 596) for x in range(272, 780, 56)] + [(x, 766) for x in range(272, 780, 56)], 10)
    g += p_("M 366 1100 V 920 C 366 760 658 760 658 920 V 1100 Z", "#ffd860", 12)
    g += atm.brillo(uid + "pu", 512, 960, 260, 260, "#fff0a0", 0.75)
    g += r(X0, 1096, ANCHO, H, "#2c1a34", 0) + p_(f"M {X0} 1096 H {X0 + ANCHO}", borde=14)
    g += p_(f"M 366 1100 H 658 L 800 {H} H 224 Z", "#c22a3a", 9)
    for x in (210, 814):
        g += p_(f"M {x} 1100 V 880", borde=24) + p_(f"M {x} 1100 V 880", borde=13, color=ORO) + circ(x, 866, 30, "#ffe58a", 7) + atm.brillo(uid + f"fa{x}", x, 866, 120, 120, "#ffe58a", 0.7, 1.7)
    return g


def mapa_islas(uid):
    g = r(X0, -200, ANCHO, H + 400, "#3f9fc0")
    rnd = random.Random(12)
    olas = "".join(f"M {f(rnd.uniform(0, 1000))} {f(rnd.uniform(60, 1500))} q 18 -18 36 0 q 18 18 36 0 " for _ in range(40))
    g += f'<g>{ciclo("translate", ["0 0", "26 0", "0 0"], 3.0)}{p_(olas, borde=6, color="#bfe8f0", op=0.6)}</g>'
    for d, c in (("M 90 560 C 40 400 250 340 370 420 C 500 380 540 520 450 590 C 470 700 300 760 220 690 C 100 700 60 640 90 560 Z", "#8cc25c"),
                 ("M 590 470 C 610 350 800 330 870 420 C 990 430 990 590 890 630 C 870 740 700 730 660 650 C 560 620 550 530 590 470 Z", "#d8b860"),
                 ("M 120 930 C 110 820 280 800 380 860 C 520 830 640 860 690 930 C 830 900 960 990 900 1100 C 960 1260 760 1380 560 1320 C 380 1420 120 1330 150 1190 C 40 1110 60 990 120 930 Z", "#7ab85a")):
        g += f'<path d="{d}" fill="none" stroke="#e8f8f8" stroke-width="44" opacity="0.55"/>' + p_(d, c, 10)
    camino = "M 260 600 C 380 520 540 640 700 520 C 800 620 640 760 560 900 C 500 990 380 960 330 1050"
    g += (f'<path d="{camino}" fill="none" stroke="#7a3a20" stroke-width="15" stroke-linecap="round" stroke-dasharray="6 34">'
          '<animate attributeName="stroke-dashoffset" dur="0.8s" repeatCount="indefinite" values="40;0"/></path>')
    for x, y in ((150, 500), (190, 480), (420, 500), (860, 530), (820, 690), (170, 1000), (850, 1060), (800, 960)):
        g += p_(f"M {x} {y} v 40", borde=12, color="#6a4226") + circ(x, y - 8, 34, "#3f8a48", 7)
    for x, y in ((730, 440), (790, 480)):
        g += p_(f"M {x - 60} {y + 50} L {x} {y - 50} L {x + 60} {y + 50} Z", "#a87848", 8) + p_(f"M {x - 20} {y - 17} L {x} {y - 50} L {x + 20} {y - 17} Z", "#fdf6e4", 5)
    return g


def casita(x, y, k):
    g = (r(-110, -130, 220, 130, "#f0d8a0", 9) + p_("M -150 -120 C -100 -270 100 -270 150 -120 Z", "#c2462c", 10)
         + r(40, -250, 40, 70, "#8a5a30", 8) + r(-30, -80, 60, 80, "#7a4a26", 7, 28)
         + circ(-70, -76, 24, "#8ad0e0", 7) + circ(70, -76, 24, "#8ad0e0", 7))
    return en(x, y, g + atm.humo("hm", 62, -260, "#f6f0e4", 4, 170, 2.4, 0.7), k)


def _plano(uid, fondo, contenido, **k):
    """Todos los planos comparten las motas de película por encima."""
    atmos = k.pop("atmosfera", "") + nota_grano(int(uid[1:]))
    return Plano(uid, DUR[uid], esc.Capas(fondo), actores=[(contenido, None)], atmosfera=atmos,
                 vineta=k.pop("vineta", 0.55), **k)


def brazos(a=None, b=None, mano_a=None, mano_b=None, **mas):
    base = QUIETO
    c = dict(mas)
    if a:
        c["brazo_a"] = a
    if b:
        c["brazo_b"] = b
    if mano_a:
        c["mano_a"] = mano_a
    if mano_b:
        c["mano_b"] = mano_b
    return base.con(**c)


FELIZ = cara.EXPRESIONES["feliz"]
RISA = replace(FELIZ, boca_abajo=36, boca_ancho=42)
MALO = replace(FELIZ, ceja_int=18, ceja_ext=-14, parpado=0.22, parpado_ang=0.45, comisura_a=-18,
               comisura_b=-18, boca_abajo=30)
SUPLICA = replace(cara.EXPRESIONES["tristeza"], boca_abajo=14, boca_arriba=-8, dientes=0.3, lagrima=1)
EN_JARRAS = brazos(((44, 0), (-62, 6)), ((44, 0), (-62, 6)), "puno", "puno")


# ================================================================ planos

def S001():
    """Gancho: el Diablo se cierne sobre la mesa; caen los dados y salen dos unos."""
    uid, dur = "S001", DUR["S001"]
    fondo = casino_int(uid, 1100, True, ("#9a1c2c", "#2a0820")) + atm.brillo(uid + "r", 512, 520, 520, 560, "#ff6a30", 0.7)
    d = Actor(DIABLO, brazos(((70, 30), (110, 40)), ((70, 30), (110, 40)), "abierta", "abierta", torso=8),
              Vista(giro=0, picado=-10), MALO, (0, 0.6), parpadeos=(2.6,),
              claves=[(0.45, {"expresion": replace(MALO, boca_abajo=44),
                              "pose": brazos(((96, 40), (150, 40)), ((96, 40), (150, 40)), "abierta", "abierta", torso=14)}),
                      (2.6, {}), (3.0, {"expresion": MALO, "pose": brazos(((76, 40), (120, 46)), ((76, 40), (120, 46)), "abierta", "abierta", torso=10)})])
    enc = cabeza_en(d, 512, 560, 1.34)
    diablo = zoom(suelto(uid, 0, d, enc, dur), 512, 600, [0, 0.45, dur], [0.86, 1.02, 1.1], dur)
    hermanos = ""
    for i, (p, x, g) in enumerate(((CUPHEAD, 215, 30), (MUGMAN, 815, -30))):
        a = Actor(p, brazos(((30, 30), (110, 60)), ((30, 30), (110, 60)), "abierta", "abierta", torso=-6), Vista(giro=g),
                  "miedo", (0.5 if i == 0 else -0.5, -0.7), fase=i)
        hermanos += rebote(suelto(uid, 1 + i, a, pies(x, 1215, 0.62), dur), x, 1215, 0.22, i * 0.1, 0.018)
    dados = ""
    for i, (x, giro, t) in enumerate(((408, -12, 0.0), (616, 14, 0.16))):
        cae = anim("translate", [0, t, t + 0.55, t + 0.72, t + 0.9],
                   [f"{-160 + 320 * i} -900", f"{-160 + 320 * i} -900", "0 0", "0 -70", "0 0"], dur,
                   f'<g transform="translate({x} 1100)">'
                   + anim("rotate", [0, t, t + 0.9], [-500 + 1000 * i, -500 + 1000 * i, 0], dur, dado(0, 0, 150, 1, giro))
                   + "</g>", SUAVE)
        dados += cae
    return _plano(uid, fondo, diablo + mesa(1010) + hermanos + dados + destello(1.1, "#ff2a20", 0.45, 0.6),
                  atmosfera=atm.polvo(1, 26, "#ffd090", 200, 1200, 0.8), t_foto=1.8, vineta=0.65)


def S002():
    """Medio: los dos hermanos caen en escena, rebotan y saludan."""
    uid, dur = "S002", DUR["S002"]
    fondo = r(X0, -200, ANCHO, H + 400, "#f2c14e") + rayos(512, 800, "#e8803a", 0.85) + circ(512, 800, 390, "#fbe6ae", 9)
    fondo += elip(512, 1330, 640, 180, "#7a3a20", 10)
    out = ""
    for i, (p, x, g, t) in enumerate(((CUPHEAD, 318, 12, 0.0), (MUGMAN, 716, -12, 0.14))):
        lado = "a" if i == 0 else "b"
        saluda = brazos(**{lado: ((104, 14), (170, 14)), "mano_" + lado: "abierta"})
        saluda2 = brazos(**{lado: ((104, 14), (132, 14)), "mano_" + lado: "abierta"})
        a = Actor(p, saluda, Vista(giro=g), "feliz", (0, 0), fase=i, parpadeos=(1.7 + i * 0.3,),
                  claves=[(0.8, {}), (1.1, {"pose": saluda2, "expresion": RISA}), (1.4, {"pose": saluda}),
                          (1.7, {"pose": saluda2}), (2.0, {"pose": saluda, "expresion": FELIZ})])
        cuerpo = rebote(suelto(uid, i, a, pies(x, 1185, 1.02), dur), x, 1185, 0.66, i * 0.2, 0.04)
        out += sombra(x, 1215, 150) + salta(cuerpo, x, 1185, t, dur)
    return _plano(uid, fondo, out + chispas(2, 512, 560, 440, 200, 8),
                  rotulos=[rotulo("CUPHEAD\nY MUGMAN", 355, 78, t=0.55)], t_foto=2.5, vineta=0.4)


def S003():
    """Gran general: el mapa de las islas y, delante, el abuelo Kettle con los chicos."""
    uid, dur = "S003", DUR["S003"]
    fondo = mapa_islas(uid)
    isla = brota(casita(250, 610, 0.9), 250, 610, 0.1, dur)
    k = Actor(KETTLE, brazos(((86, 20), (150, 20)), ((30, 14), (16, 40)), "abierta", "puno", cabeza_ladeo=-4), Vista(giro=14),
              replace(FELIZ, parpado_inf=0.08), (0.2, 0), parpadeos=(2.2,),
              claves=[(1.5, {}), (1.85, {"pose": brazos(((86, 20), (118, 20)), ((30, 14), (16, 40)), "abierta", "puno", cabeza_ladeo=6)}),
                      (2.2, {"pose": brazos(((86, 20), (158, 20)), ((30, 14), (16, 40)), "abierta", "puno", cabeza_ladeo=-4)}),
                      (2.55, {"pose": brazos(((86, 20), (118, 20)), ((30, 14), (16, 40)), "abierta", "puno", cabeza_ladeo=6)})])
    abuelo = salta(rebote(suelto(uid, 0, k, pies(590, 1205, 1.12), dur), 590, 1205, 1.3, 0, 0.025), 590, 1205, 0.45, dur)
    chicos = ""
    for i, (p, x, g, s) in enumerate(((CUPHEAD, 265, 24, 0.66), (MUGMAN, 830, -26, 0.63))):
        a = Actor(p, brazos(((24, 0), (50, 20)), ((24, 0), (50, 20))), Vista(giro=g), "feliz", (0.5 - i, -0.3), fase=i + 0.5)
        chicos += sombra(x, 1215, 90) + brota(rebote(suelto(uid, 1 + i, a, pies(x, 1205, s), dur), x, 1205, 0.6, i * 0.25), x, 1205, 1.05 + i * 0.15, dur)
    cuerpo = zoom(isla + sombra(590, 1218, 170) + chicos + abuelo, 512, 800, [0, dur], [1.0, 1.05], dur, SUAVE)
    return _plano(uid, fondo, cuerpo, t_foto=2.3, vineta=0.45)


def S004():
    """Primer plano: el abuelo advierte con el dedo; en su nube, el casino tachado."""
    uid, dur = "S004", DUR["S004"]
    fondo = casita_int(uid, 1150)
    bocadillo = (p_("M 70 330 C 50 200 260 170 330 230 C 420 190 540 270 500 370 C 560 470 450 560 350 530 "
                    "C 260 600 100 560 120 480 C 30 470 30 370 70 330 Z", "#fdf6e4", 10)
                 + en(285, 390, p_("M -150 90 V -30 Q 0 -110 150 -30 V 90 Z", "#8a2440", 9) + r(-92, -34, 184, 56, ORO, 7, 14)
                      + texto(0, 9, "CASINO", 34, "#3a0e26") + p_("M -36 90 V 62 C -36 24 36 24 36 62 V 90 Z", "#ffd860", 7)
                      + dado(-104, -66, 58, 5, -16) + dado(104, -66, 58, 2, 16)))
    aspa = (circ(285, 392, 140, "none", 0) + f'<circle cx="285" cy="392" r="146" fill="none" stroke="{TINTA}" stroke-width="42"/>'
            f'<circle cx="285" cy="392" r="146" fill="none" stroke="#ff3428" stroke-width="26"/>'
            + p_("M 182 289 L 388 495", borde=42) + p_("M 182 289 L 388 495", borde=26, color="#ff3428"))
    nubec = brota(en(56, 0, bocadillo), 476, 580, 0.05, dur) + brota(en(56, 0, aspa), 341, 380, 1.15, dur)
    regano = replace(cara.EXPRESIONES["furia"], boca_abajo=20, boca_arriba=-6, apretados=0, ceja_int=18)
    habla = replace(regano, boca_abajo=30, boca_arriba=-10)
    arriba = brazos(((16, 10), (10, 30)), ((74, 36), (164, 24)), "puno", "abierta", cabeza_ladeo=5, torso=6)
    fuera = arriba.con(brazo_b=((74, 36), (136, 30)), cabeza_ladeo=-5)
    k = Actor(KETTLE, arriba, Vista(giro=-16), regano, (-0.3, 0.1), parpadeos=(1.9,),
              claves=[(0.25, {"pose": fuera, "expresion": habla}), (0.55, {"pose": arriba, "expresion": regano}),
                      (0.85, {"pose": fuera, "expresion": habla}), (1.15, {"pose": arriba, "expresion": regano}),
                      (1.5, {"pose": fuera, "expresion": habla}), (1.9, {"pose": arriba, "expresion": regano})])
    enc = cabeza_en(k, 590, 790, 1.56)
    cuerpo = zoom(suelto(uid, 0, k, enc, dur), 620, 800, [0, dur], [1.0, 1.07], dur, SUAVE)
    return _plano(uid, fondo, cuerpo + nubec, atmosfera=atm.polvo(4, 18, "#fff0c0", 200, 1300, 0.7), t_foto=2.4)


def S005():
    """General: de noche, los dos se cuelan corriendo por la puerta del casino."""
    uid, dur = "S005", DUR["S005"]
    fondo = casino_ext(uid)
    out = ""
    for i, (p, x0, x1) in enumerate(((CUPHEAD, 150, 430), (MUGMAN, -60, 250))):
        corre = POSES["correr"].con(torso=16)
        otra = corre.espejo()
        a = Ciclico(p, corre, Vista(giro=62), "feliz" if i == 0 else "miedo", (0.8, 0), fase=i,
                  claves=[(k * 0.25, {"pose": otra if k % 2 else corre}) for k in range(1, 12)])
        cuerpo = suelto(uid, i, a, pies(0, 0, 0.7), dur)
        paso = f'<g>{ciclo("translate", ["0 0", "0 -34", "0 0"], 0.24, i * 0.12)}{cuerpo}</g>'
        ruta = anim("translate", [0, 0.5 + i * 0.1, 1.5 + i * 0.2, dur - 0.3],
                    [f"{x0} 1200", f"{x0 + 90} 1200", f"{x1} 1185", f"{x1 + 90 + 40 * i} 1150"], dur, paso, SUAVE)
        out += ruta
    polvo_ = "".join(brota(nube(150 + i * 90, 1190 - (i % 2) * 20, 0.34), 150 + i * 90, 1190, 0.35 + i * 0.25, dur) for i in range(3))
    return _plano(uid, fondo, se_va(polvo_, 1.9, 0.6) + out, atmosfera=atm.niebla(uid, 5, 1300, "#8a5a9a", 0.3), t_foto=1.7)


def S006():
    """Medio en picado: racha de sietes; las fichas se amontonan y los dos lo celebran."""
    uid, dur = "S006", DUR["S006"]
    fondo = casino_int(uid, 1000)
    out = ""
    for i, (p, x, g) in enumerate(((CUPHEAD, 310, 14), (MUGMAN, 715, -14))):
        arriba = brazos(((110, 10), (170, 10)), ((110, 10), (170, 10)), "puno", "puno", cabeza_ladeo=-6 + 12 * i)
        abajo = arriba.con(brazo_a=((80, 20), (130, 30)), brazo_b=((80, 20), (130, 30)))
        a = Ciclico(p, arriba, Vista(giro=g, picado=8), RISA, (0, 0.2), fase=i,
                  claves=[(k * 0.4 + i * 0.1, {"pose": abajo if k % 2 else arriba}) for k in range(1, 8)])
        cuerpo = suelto(uid, i, a, pies(x, 1050, 0.92), dur)
        out += f'<g>{ciclo("translate", ["0 0", "0 -50", "0 0"], 0.66, i * 0.33)}{cuerpo}</g>'
    frente = mesa(880)
    montones = ""
    for i, (x, y, n, c, t) in enumerate(((170, 1060, 4, ROJO, 0.1), (265, 1110, 7, AZUL, 0.55), (845, 1070, 5, "#2e9a5a", 1.0),
                                          (750, 1135, 9, ORO, 1.45), (130, 1180, 6, ORO, 1.9), (900, 1180, 7, ROJO, 2.3))):
        montones += brota(pila(x, y, n, c, 48), x, y, t, dur)
    dados = ""
    for x, c, gr, t in ((430, 5, -10, 0.0), (594, 2, 12, 0.1)):
        dados += (f'<g>{transforma("translate", [0, t, t + 0.3, t + 0.45, t + 0.58], ["0 -620", "0 -620", "0 0", "0 -46", "0 0"], dur, SUAVE)}'
                  + dado(x, 1085, 134, c, gr) + "</g>")
    lluvia_ = ""
    rnd = random.Random(6)
    for i in range(16):
        x, per = rnd.uniform(90, 940), rnd.uniform(1.1, 2.0)
        lluvia_ += (f'<g><animateTransform attributeName="transform" type="translate" dur="{f(per)}s" begin="{f(-rnd.uniform(0, per))}s" '
                    f'repeatCount="indefinite" values="0 -100;0 1000"/>{ficha(x, 0, rnd.choice((ORO, ORO, ROJO, AZUL)), 26)}</g>')
    return _plano(uid, fondo, lluvia_ + out + frente + montones + dados + chispas(6, 512, 600, 440, 300, 10),
                  t_foto=2.4, vineta=0.5)


def S007():
    """Contrapicado: el Diablo se alza entre humo; King Dice presenta la apuesta."""
    uid, dur = "S007", DUR["S007"]
    fondo = casino_int(uid, 1150, False, ("#4a1a5a", "#14061e")) + atm.brillo(uid + "a", 560, 520, 560, 620, "#c84ad0", 0.6)
    fondo += rayos(590, 560, "#7a2a80", 0.35, 14, 30)
    d = Actor(DIABLO, brazos(((24, 20), (-70, 60)), ((24, 20), (-70, 60)), "puno", "puno"), Vista(giro=-8, picado=-16),
              MALO, (-0.3, 0.6), parpadeos=(2.5,),
              claves=[(0.9, {}), (1.5, {"expresion": replace(MALO, boca_abajo=42),
                                        "pose": brazos(((24, 20), (-70, 60)), ((60, 56), (100, 60)), "puno", "abierta", torso=12, cabeza_ladeo=8)})])
    enc = cabeza_en(d, 610, 560, 1.22)
    diablo = anim("translate", [0, 0.6], ["0 620", "0 0"], dur, suelto(uid, 0, d, enc, dur))
    rey = Actor(REY, brazos(((20, 20), (-60, 60)), ((10, 0), (8, 0)), "abierta"), Vista(giro=24), "desprecio", (0.6, -0.4), fase=0.7,
                claves=[(1.2, {}), (1.7, {"pose": brazos(((60, 30), (120, 40)), ((70, 30), (112, 40)), "abierta", "abierta", torso=10),
                                          "expresion": "feliz"})])
    criado = salta(rebote(suelto(uid, 1, rey, pies(305, 1215, 0.84), dur), 215, 1215, 0.8), 215, 1215, 0.25, dur, (-600, 0))
    humo_ = "".join(nube(x, 1140 + (i % 2) * 50, 1.2 + (i % 3) * 0.2, "#b88ad0") for i, x in enumerate((300, 520, 760, 960)))
    return _plano(uid, fondo, diablo + humo_ + sombra(305, 1225, 120) + criado + chispas(7, 610, 700, 380, 330, 9, "#ffc0ff"),
                  rotulos=[rotulo("EL DIABLO", 290, 88, caja="#e8403a", t=0.75)], t_foto=2.4, vineta=0.65)


def S008():
    """Sobre el hombro: los dos de espaldas ante el casino entero, que sería suyo."""
    uid, dur = "S008", DUR["S008"]
    fondo = casino_int(uid, 960, False, ("#8a3a2a", "#3a1420")) + rayos(512, 620, "#ffd060", 0.4, 20, 26)
    fondo += atm.brillo(uid + "o", 512, 640, 460, 460, "#ffe58a", 0.8)
    premio = ruleta(512, 540, 170, 3.6)
    premio += bombillas([(512 + 222 * math.cos(i * math.pi / 8), 540 + 222 * math.sin(i * math.pi / 8)) for i in range(16)], 12)
    oro = ""
    rnd = random.Random(8)
    for x, y, n in ((170, 960, 12), (270, 990, 7), (760, 990, 9), (862, 960, 14), (380, 950, 5), (660, 955, 6)):
        oro += pila(x, y, n, ORO, 50)
    for _ in range(14):
        oro += ficha(rnd.uniform(120, 900), rnd.uniform(975, 1030), ORO, 36)
    for x, y in ((190, 560), (840, 620)):
        saco = (p_("M -70 80 C -110 20 -60 -50 -30 -56 L -44 -86 H 44 L 30 -56 C 60 -50 110 20 70 80 Z", "#c89858", 9)
                + p_("M -36 -56 H 36", borde=13, color="#7a4a26") + texto(0, 48, "$", 84, "#3a6a34"))
        oro += brota(f'<g>{ciclo("translate", ["0 0", "0 -20", "0 0"], 1.4, x / 500)}{en(x, y, saco)}</g>', x, y, 0.4 + x / 1500, dur)
    llave = brota(en(512, 830, circ(-80, 0, 46, ORO, 10) + circ(-80, 0, 18, "#7a1f34", 7) + p_("M -36 0 H 130 M 80 0 V 46 M 120 0 V 40", borde=34)
                     + p_("M -36 0 H 130 M 80 0 V 46 M 120 0 V 40", borde=18, color=ORO), 1, -10), 512, 830, 1.5, dur)
    out = ""
    for i, (p, x, g) in enumerate(((CUPHEAD, 290, 160), (MUGMAN, 760, 202))):
        a = Actor(p, brazos(((14, 0), (8, 0)), ((14, 0), (8, 0))), Vista(giro=g), "sorpresa", fase=i, parpadeos=(),
                  claves=[(1.7, {}), (2.1, {"pose": brazos(((100, 0), (160, 0)), ((100, 0), (160, 0)), "puno", "puno")})])
        out += rebote(suelto(uid, i, a, pies(x, 1420, 1.12), dur), x, 1420, 0.9, i * 0.4, 0.028)
    escena = zoom(premio + oro + llave + chispas(8, 512, 640, 430, 320, 18), 512, 640, [0, 2.4], [0.82, 1.05], dur)
    return _plano(uid, fondo, escena + out, t_foto=2.6, vineta=0.55)


def S009():
    """Primer plano: el Diablo aprieta en sus manos las dos almas."""
    uid, dur = "S009", DUR["S009"]
    fondo = r(X0, -200, ANCHO, H + 400, "#3a0a1a") + rayos(512, 620, "#8a1424", 0.7, 16, 40)
    fondo += atm.brillo(uid + "f", 512, 1200, 660, 520, "#ff8a20", 0.75)
    junta = brazos(((40, 40), (-10, 80)), ((40, 40), (-10, 80)), "abierta", "abierta", torso=8)
    d = Actor(DIABLO, junta, Vista(giro=0), replace(MALO, boca_abajo=20), (0, 0.8), parpadeos=(2.4,),
              claves=[(0.9, {}), (1.5, {"expresion": replace(MALO, boca_abajo=48, comisura_a=-22, comisura_b=-22),
                                        "pose": junta.con(cabeza_baja=12, cabeza_ladeo=-7)}), (2.4, {}),
                      (2.8, {"pose": junta.con(cabeza_ladeo=7, cabeza_baja=6)})])
    enc = cabeza_en(d, 512, 560, 1.78)
    cara_ = zoom(suelto(uid, 0, d, enc, dur), 512, 560, [0, dur], [1.0, 1.08], dur, SUAVE)
    almas = ""
    for i, (x, mug) in enumerate(((255, False), (775, True))):
        garra = en(x, 1140, escribir([manos.mano("abierta", (0, 90), -math.pi / 2, 1 if i == 0 else -1, 2.7, "#2c2038", 8, "#7a55a8")]))
        sube = anim("translate", [0, 0.1, 0.7], [f"{200 - 400 * i} 320", f"{200 - 400 * i} 320", "0 0"], dur, alma(x, 930, 1.5, mug, i * 0.6, True))
        almas += sube + garra
    return _plano(uid, fondo, cara_ + llama(60, 1330, 1.4, 0.1) + llama(964, 1330, 1.5, 0.3) + almas,
                  atmosfera=atm.polvo(9, 30, "#ffb050", 200, 1400, 0.9), t_foto=2.2, vineta=0.65)


def S010():
    """Medio y detalle: Cuphead lanza; los dados vuelan a cámara y salen dos unos."""
    uid, dur = "S010", DUR["S010"]
    fondo = casino_int(uid, 900, True, ("#5a1834", "#22081e"))
    atras = brazos(((10, 0), (6, 0)), ((100, -40), (170, -30)), "puno", "puno", torso=-10)
    lanza = brazos(((40, 0), (-20, 20)), ((50, 74), (30, 84)), "puno", "abierta", torso=18)
    ll = dict(ceja_int=-20, ceja_ext=8, boca_abajo=30, boca_arriba=-16)
    a = Actor(CUPHEAD, atras, Vista(giro=-8), "determinacion", (0, 0.5), parpadeos=(),
              claves=[(0.25, {}), (0.55, {"pose": lanza}), (1.35, {}),
                      (1.6, {"expresion": replace(cara.EXPRESIONES["miedo"], **ll),
                             "pose": brazos(((70, 30), (175, 20)), ((70, 30), (175, 20)), "abierta", "abierta")})])
    chico = suelto(uid, 0, a, pies(512, 1045, 1.22), dur)
    dados = ""
    for i, (x, giro) in enumerate(((388, -13), (640, 11))):
        t = 0.45 + i * 0.08
        vuela = anim("translate", [0, t, t + 0.55, t + 0.68, t + 0.8],
                     [f"{660 - x} 660", f"{660 - x} 660", "0 0", "0 -44", "0 0"], dur,
                     f'<g transform="translate({x} 1100)">'
                     + anim("scale", [0, t, t + 0.55], [0.3, 0.3, 1], dur,
                            anim("rotate", [0, t, t + 0.8], [-620, -620, 0], dur, dado(0, 0, 210, 1, giro), SUAVE), SUAVE)
                     + "</g>", SUAVE)
        dados += aparece(vuela, t, 0.02)
    golpe = destello(1.35, "#ff2a20", 0.5, 0.55)
    marco = aparece(atm.brillo(uid + "ro", 512, 1100, 500, 220, "#ff3020", 0.6), 1.4, 0.3)
    return _plano(uid, fondo, chico + mesa(930) + marco + dados + golpe, t_foto=2.4, vineta=0.65)


def S011():
    """Picado: de rodillas y llorando; la sombra del Diablo y su mano con el trato."""
    uid, dur = "S011", DUR["S011"]
    fondo = r(X0, -200, ANCHO, H + 400, "#4a1628")
    for i in range(-8, 10):
        fondo += p_(f"M {512 + i * 70} -200 L {512 + i * 210} {H + 200}", borde=6, color="#6a2440")
    for y in (260, 420, 640, 920, 1280):
        fondo += p_(f"M {X0} {y} H {X0 + ANCHO}", borde=6, color="#6a2440")
    fondo += atm.brillo(uid + "lz", 512, 980, 520, 440, "#ffb060", 0.55)
    proyect = ("M 250 -200 C 300 80 330 180 400 250 C 330 250 260 190 250 100 C 180 220 240 350 390 400 "
               "C 360 500 420 560 512 580 C 604 560 664 500 634 400 C 784 350 844 220 774 100 C 764 190 694 250 624 250 "
               "C 694 180 724 80 774 -200 Z")
    sombra_d = (f'<g transform="translate(512 -200)"><g>{ciclo("scale", ["1 1", "1.06 1.05", "1 1"], 2.0)}'
                f'<g transform="translate(-512 200)">{p_(proyect, "#100410", op=0.82)}</g></g></g>')
    sombra_d += "".join(p_(f"M {x - 44} 270 L {x} 250 L {x + 44} 270 L {x} 292 Z", "#ffd83a") for x in (452, 572))
    sombra_d += p_("M 424 380 Q 512 470 600 380 Q 512 420 424 380 Z", "#fff0c0")
    out = ""
    for i, (p, x, g) in enumerate(((CUPHEAD, 285, 26), (MUGMAN, 730, -26))):
        ruega = POSES["de_rodillas"].con(brazo_a=((20, 50), (-30, 140)), brazo_b=((20, 50), (-30, 140)), mano_a="relajada", mano_b="relajada")
        ruega2 = ruega.con(brazo_a=((40, 50), (60, 150)), brazo_b=((40, 50), (60, 150)), cabeza_ladeo=-9 + 18 * i)
        a = Ciclico(p, ruega, Vista(giro=g, picado=18), SUPLICA, (0.4 - 0.8 * i, -0.9), fase=i, parpadeos=(),
                  claves=[(k * 0.45 + i * 0.12, {"pose": ruega2 if k % 2 else ruega}) for k in range(1, 8)])
        cuerpo = suelto(uid, i, a, pies(x, 1190, 1.04), dur)
        out += sombra(x, 1205, 150, 0.45) + rebote(cuerpo, x, 1190, 0.3, i * 0.15, 0.015)
    garra = (escribir([union([((560, -640), 80, (40, -190), 52)], "#2c2038", 9)])
             + escribir([manos.mano("sujeta", (0, -210), math.radians(124), 1, 2.3, "#2c2038", 8, "#7a55a8")]))
    oferta = garra + contrato(20, 0, 1.3, -6) + atm.brillo(uid + "co", 20, 0, 200, 210, "#ffe58a", 0.45)
    baja = anim("translate", [0, 1.5, 2.1], ["512 -200", "512 -200", "512 720"], dur, oferta, LLEGA)
    return _plano(uid, fondo, sombra_d + out + baja, atmosfera=atm.polvo(11, 20, "#ffb060", 300, 1300, 0.6), t_foto=2.6, vineta=0.7)


def S012():
    """Detalle: el pergamino del trato con los deudores; el dedo del Diablo los señala."""
    uid, dur = "S012", DUR["S012"]
    fondo = r(X0, -200, ANCHO, H + 400, "#5a2c1e")
    for y in range(-100, 1700, 150):
        fondo += p_(f"M {X0} {y} C 300 {y + 40} 700 {y - 40} {X0 + ANCHO} {y + 16}", borde=7, color="#3a180e", op=0.7)
    fondo += atm.brillo(uid + "v", 512, 760, 640, 760, "#ffcf70", 0.55)
    hoja_ = (p_("M 150 260 C 300 230 700 290 874 250 L 884 1190 C 700 1230 320 1160 140 1200 Z", "#f2dca4", 11)
             + r(120, 224, 784, 66, "#d8b878", 10, 33) + r(114, 1168, 796, 66, "#d8b878", 10, 33))
    hoja_ += texto(512, 482, "DEUDORES", 66, "#5a1c14")
    hoja_ += p_("M 260 506 H 764", borde=9, color="#5a1c14")
    for i, (y, icono) in enumerate(((622, flor(0, 96, 0.24, uid + "fl")), (840, dragon(10, 0, 0.36, uid + "dr")),
                                    (1052, barco_pirata(0, 40, 0.29, uid + "ba")))):
        hoja_ += elip(330, y, 134, 104, "#e8c884", 7)
        hoja_ += f'<clipPath id="{uid}c{i}"><ellipse cx="330" cy="{y}" rx="130" ry="100"/></clipPath>'
        hoja_ += f'<g clip-path="url(#{uid}c{i})">{en(330, y, icono)}</g>'
        hoja_ += p_(f"M 510 {y - 34} H 790 M 510 {y + 10} H 750 M 510 {y + 54} H 700", borde=14, color="#8a6a40", op=0.85)
        marca = p_("M -46 -46 L 46 46 M 46 -46 L -46 46", borde=34) + p_("M -46 -46 L 46 46 M 46 -46 L -46 46", borde=20, color=ROJO)
        hoja_ += brota(en(810, y + 14, marca), 810, y + 14, 1.0 + i * 0.55, dur)
    dedo = (escribir([union([((200, 110), 70, (720, 420), 100)], "#2c2038", 9)])
            + escribir([manos.mano("senala", (200, 110), math.radians(211), 1, 2.5, "#2c2038", 8, "#7a55a8")]))
    mov = anim("translate", [0, 0.35, 0.9, 1.45, 2.0, 2.6],
               ["900 900", "640 520", "640 520", "640 750", "640 750", "640 990"], dur, dedo, SUAVE)
    llamas = llama(80, 1420, 1.1, 0.2) + llama(950, 1400, 1.2, 0.5)
    cuerpo = zoom(hoja_ + mov, 512, 740, [0, dur], [1.0, 1.07], dur, SUAVE)
    return _plano(uid, fondo, cuerpo + llamas, rotulos=[rotulo("EL TRATO", 300, 76, caja="#f0c23b", t=0.3)], t_foto=2.9, vineta=0.65)


def S013():
    """Medio: Kettle les acerca la poción; Cuphead apunta con el dedo y dispara."""
    uid, dur = "S013", DUR["S013"]
    fondo = casita_int(uid, 1100)
    da = brazos(((66, 40), (96, 50)), ((24, 10), (20, 30)), "puno", "puno", torso=6)
    k = Actor(KETTLE, da.con(brazo_a=((20, 20), (20, 40))), Vista(giro=-20), "feliz", (-0.5, 0),
              claves=[(0.2, {}), (0.7, {"pose": da}), (2.1, {}), (2.5, {"expresion": "sorpresa", "pose": da.con(torso=-8, cabeza_ladeo=-10)})])
    enck = pies(785, 1195, 1.0)
    abuelo = suelto(uid, 0, k, enck, dur)
    quieto = brazos(((20, 0), (30, 20)), ((20, 0), (30, 20)))
    apunta = brazos(((40, 0), (-40, 40)), ((112, 6), (132, 6)), "puno", "senala", torso=4, ladeo=-4)
    c = Actor(CUPHEAD, quieto, Vista(giro=24), "sorpresa", (0.7, -0.2), fase=0.4,
              claves=[(0.9, {}), (1.4, {"expresion": "determinacion", "pose": apunta, "mirada": (0.8, -0.3)}),
                      (2.3, {}), (2.45, {"expresion": "feliz", "pose": apunta.con(brazo_b=((128, 6), (156, 6)))}),
                      (2.8, {"pose": apunta})])
    encc = pies(285, 1195, 1.08)
    chico = rebote(suelto(uid, 1, c, encc, dur), 300, 1195, 0.7)
    mx, my = mano_en(c, encc, "b")
    hx, hy = mano_en(k, enck, "a")
    pocion = (atm.brillo(uid + "po", 0, 10, 130, 130, "#6affc8", 0.9)
              + p_("M -22 -76 H 22 V -34 C 76 -16 72 66 0 68 C -72 66 -76 -16 -22 -34 Z", "#d8fff0", 9, op=0.92)
              + p_("M -52 8 C -30 -6 24 22 52 6 C 56 44 30 58 0 58 C -30 58 -56 44 -52 8 Z", "#2ee8a0")
              + r(-27, -100, 54, 28, "#a8643a", 7, 8) + estrella(30, -30, 17, "#ffffff", 0.7))
    frasco = anim("translate", [0, 0.2, 0.75], [f"{f(hx + 110)} {f(hy + 40)}", f"{f(hx + 110)} {f(hy + 40)}", f"{f(hx - 10)} {f(hy - 56)}"],
                  dur, f'<g>{ciclo("rotate", ["-8", "8", "-8"], 0.9)}{pocion}</g>')
    tiros = "".join(disparo(uid + f"d{i}", mx + 66, my - 40, 600 + i * 40, 330 + (i % 2) * 70, 1.55 + i * 0.5, dur) for i in range(4))
    return _plano(uid, fondo, sombra(300, 1210, 140) + sombra(785, 1210, 150) + abuelo + frasco + chico + tiros,
                  atmosfera=atm.polvo(13, 22, "#c0ffe0", 300, 1200, 0.8), t_foto=2.25, vineta=0.55)


def S014():
    """General: en el jardín, los dos acribillan a la flor gigante."""
    uid, dur = "S014", DUR["S014"]
    fondo = colinas(uid, 980)
    golpes = [0.55 + i * 0.36 for i in range(8)]
    ts, vs = [0.0], ["0 0"]
    for t in golpes:
        ts += [t + 0.3, t + 0.34]
        vs += ["0 0", "22 -8"]
    boss = f'<g>{transforma("translate", ts, vs, dur, SUAVE)}{flor(700, 1120, 1.04, uid)}</g>'
    boss = anim("translate", [0, 0.45], ["0 700", "0 0"], dur, boss)
    out, tiros = "", ""
    apunta = brazos(((40, 0), (-40, 40)), ((110, 6), (120, 6)), "puno", "senala", ladeo=-6)
    salto = apunta.con(pierna_a=((40, 0), (-20, -30)), pierna_b=((30, 20), (6, -20)))
    for i, (p, x, y, s) in enumerate(((CUPHEAD, 225, 1200, 0.66), (MUGMAN, 400, 1215, 0.59))):
        a = Ciclico(p, apunta, Vista(giro=34), "determinacion", (0.7, -0.5), fase=i,
                  claves=[(0.4, {}), (1.0, {"pose": salto if i == 0 else apunta}), (1.7, {"pose": apunta if i == 0 else salto}),
                          (2.4, {"pose": salto if i == 0 else apunta}), (3.0, {"pose": apunta})])
        enc = pies(x, y, s)
        brinco = f'<g>{ciclo("translate", ["0 0", "0 -60", "0 0"], 0.72, i * 0.36)}{suelto(uid, i, a, enc, dur)}</g>'
        out += sombra(x, y + 14, 80) + brinco
        mx, my = mano_en(a, enc, "b")
        for j, t in enumerate(golpes[i::2]):
            tiros += disparo(uid + f"d{i}{j}", mx + 56, my - 34, 640 + (j % 3) * 60 - i * 30, 620 + (j % 2) * 120 + i * 50, t, dur, 0.3,
                             "#4fd8ff" if i == 0 else "#ffe04a", 0.7)
    return _plano(uid, fondo, boss + out + tiros, t_foto=1.8, vineta=0.45)


def S015():
    """Pantalla partida: arriba el dragón, abajo el barco pirata, cada uno a su golpe."""
    uid, dur = "S015", DUR["S015"]
    arriba = (r(X0, -200, ANCHO, 1000, "#e8904a") + rayos(700, 450, "#f4b85a", 0.6, 16, 30) + nube(220, 250, 0.8) + nube(880, 700, 0.7))
    abajo = (r(X0, 780, ANCHO, H, "#2a4a8a") + circ(160, 920, 60, "#fdf2c4", 7) + nube(820, 900, 0.8, "#7a9ad0")
             + r(X0, 1200, ANCHO, H, "#1c5a8a"))
    d = anim("translate", [0, 0.4], ["600 0", "0 0"], dur, dragon(610, 520, 1.0, uid))
    b = anim("translate", [0, 1.15, 1.55], ["-800 40", "-800 40", "0 0"], dur, barco_pirata(620, 1150, 0.8, uid))
    out = ""
    apunta = brazos(((30, 0), (-20, 30)), ((100, 6), (104, 6)), "puno", "senala", ladeo=-4)
    tiros = ""
    for i, (p, x, y, t0) in enumerate(((CUPHEAD, 205, 745, 0.55), (MUGMAN, 210, 1215, 1.7))):
        a = Actor(p, apunta, Vista(giro=38), "determinacion", (0.8, -0.2), fase=i)
        enc = pies(x, y, 0.62)
        chico = rebote(suelto(uid, i, a, enc, dur), x, y, 0.36, i * 0.18, 0.03)
        chico = salta(chico, x, y, i * 1.2, dur, (-400, 0))
        out += chico
        mx, my = mano_en(a, enc, "b")
        for j in range(3):
            tiros += disparo(uid + f"d{i}{j}", mx + 52, my - 8, 470 + j * 30, (430 if i == 0 else 1050) + j * 34, t0 + j * 0.42, dur, 0.28,
                             "#4fd8ff" if i == 0 else "#ffe04a", 0.62)
    clip = (f'<clipPath id="{uid}ar"><path d="M -200 -200 H 1300 V 750 L -200 830 Z"/></clipPath>'
            f'<clipPath id="{uid}ab"><path d="M -200 830 L 1300 750 V 1800 H -200 Z"/></clipPath>')
    raya = p_("M -60 823 L 1090 767", borde=34) + p_("M -60 823 L 1090 767", borde=18, color="#fdf2c4")
    contenido = (clip + f'<g clip-path="url(#{uid}ar)">{arriba}{d}</g><g clip-path="url(#{uid}ab)">{abajo}{b}</g>'
                 + raya + out + tiros)
    return _plano(uid, "", contenido, t_foto=1.92, vineta=0.45)


def S016():
    """Americano: vuelven triunfantes con el fajo de contratos y el casino al fondo."""
    uid, dur = "S016", DUR["S016"]
    fondo = en(512, 620, en(-512, -760, casino_ext(uid)), 0.86)
    fondo = r(X0, -200, ANCHO, H + 400, "#1c1a4a") + fondo + r(X0, 908, ANCHO, H, "#3a2040") + p_(f"M 390 908 H 634 L 900 {H} H 124 Z", "#c22a3a", 9)
    out = ""
    for i, (p, x, g, s) in enumerate(((MUGMAN, 690, -12, 1.02), (CUPHEAD, 338, 12, 1.08))):
        paso = POSES["caminar"].con(torso=2)
        lado = "a" if p is CUPHEAD else "b"
        carga = {"brazo_" + lado: ((100, 10), (168, 10)), "mano_" + lado: "puno"}
        una, otra = paso.con(**carga), paso.espejo().con(**carga)
        a = Ciclico(p, una, Vista(giro=g), "determinacion" if p is CUPHEAD else "feliz", (0, 0), fase=i,
                    claves=[(k * 0.42 + i * 0.1, {"pose": otra if k % 2 else una}) for k in range(1, 10)])
        enc = pies(x, 1225, s)
        mx, my = mano_en(a, enc, lado)
        fajo = "".join(contrato(mx + dx, my - 70, 0.68, giro) for dx, giro in ((-36, -26), (36, 24), (0, -2)))
        dedos = escribir([manos.mano("puno", (mx, my + 16), -math.pi / 2, 1 if lado == "a" else -1, 1.3, "#fdfbf2", 7, "#b9b4a8")])
        cuerpo = f'<g>{ciclo("translate", ["0 0", "0 -20", "0 0"], 0.42, i * 0.2)}{suelto(uid, i, a, enc, dur)}{fajo}{dedos}</g>'
        out += sombra(x, 1235, 150) + cuerpo
    hojas = ""
    for i, (x, y) in enumerate(((140, 560), (880, 480), (520, 380))):
        hojas += f'<g>{ciclo("translate", ["0 0", "24 -40", "0 0"], 1.8, i * 0.6)}{contrato(x, y, 0.6, -20 + i * 24)}</g>'
    cuerpo = zoom(out, 512, 1220, [0, dur], [0.88, 1.04], dur, SUAVE)
    return _plano(uid, fondo, hojas + cuerpo + chispas(16, 512, 620, 430, 260, 12), t_foto=2.2, vineta=0.55)


def S017():
    """Sobre el hombro: de espaldas, rompen el trato y apuntan al Diablo gigante."""
    uid, dur = "S017", DUR["S017"]
    fondo = infierno(uid, 1050)
    d = Actor(DIABLO, brazos(((34, 20), (-60, 40)), ((34, 20), (-60, 40)), "puno", "puno"), Vista(giro=0, picado=-14), MALO, (0, 0.8),
              claves=[(1.0, {}), (1.45, {"expresion": "sorpresa", "pose": brazos(((34, 20), (-60, 40)), ((34, 20), (-60, 40)), "puno", "puno", torso=-8)}),
                      (1.9, {"expresion": "furia", "pose": brazos(((80, 30), (150, 30)), ((80, 30), (150, 30)), "abierta", "abierta", torso=16)})])
    enc = cabeza_en(d, 512, 540, 1.3)
    diablo = zoom(suelto(uid, 0, d, enc, dur), 512, 700, [0, 1.8, 2.3, dur], [0.94, 0.96, 1.14, 1.18], dur, SUAVE)
    roto = ""
    for s, x in ((-1, 470), (1, 554)):
        mitad = (p_(f"M 0 -92 H {s * 70} V 80 H 0 L {-s * 8} 40 L {s * 12} 0 L {-s * 10} -40 Z", "#f0dca8", 7)
                 + p_(f"M {s * 18} -40 H {s * 56} M {s * 18} -8 H {s * 56}", borde=8, color="#8a7250"))
        vuela = anim("translate", [0, 0.5, 1.5], [f"{x} 900", f"{x} 900", f"{x + s * 120} 1215"], dur,
                     anim("rotate", [0, 0.5, 1.5], [0, 0, s * 34], dur, mitad, SUAVE), SUAVE)
        roto += en(0, 0, vuela)
    out, tiros = "", ""
    for i, (p, x, g) in enumerate(((CUPHEAD, 262, 152), (MUGMAN, 764, 208))):
        lado = "a" if i == 0 else "b"
        apunta = brazos(**{lado: ((84, 16), (158, 16)), "mano_" + lado: "senala"})
        a = Actor(p, brazos(((14, 0), (8, 0)), ((14, 0), (8, 0)), "puno", "puno"), Vista(giro=g), "determinacion", fase=i, parpadeos=(),
                  claves=[(0.55, {}), (1.05, {"pose": apunta})])
        enc_ = pies(x, 1330, 1.05)
        out += rebote(suelto(uid, 1 + i, a, enc_, dur), x, 1330, 0.6, i * 0.3, 0.022)
        mx, my = mano_en(a, enc_, lado)
        brilla = atm.brillo(uid + f"g{i}", mx + (14 if i == 0 else -14), my - 70, 100, 100, "#4fd8ff" if i == 0 else "#ffe04a", 0.95)
        tiros += aparece(brilla + estrella(mx + (14 if i == 0 else -14), my - 74, 46, "#eafcff", 0.45, i * 0.2), 1.2)
    return _plano(uid, fondo, diablo + out + roto + tiros, atmosfera=atm.polvo(17, 34, "#ffb050", 200, 1400, 0.9), t_foto=2.6, vineta=0.6)


def S018():
    """Detalle y fondo: el Diablo vencido; los contratos arden y suben las almas."""
    uid, dur = "S018", DUR["S018"]
    fondo = infierno(uid, 940)
    ko = replace(cara.EXPRESIONES["dolor"], parpado=0.45, pupila=0.5, boca_abajo=22, comisura_a=16, comisura_b=16)
    d = Actor(DIABLO, brazos(((80, 10), (100, 20)), ((60, 0), (30, 10)), "abierta", "abierta", cabeza_ladeo=-20, torso=-14,
                             pierna_a=((40, 60), (10, 0)), pierna_b=((40, 60), (10, 0))), Vista(giro=10), ko, (0.6, 0.6), parpadeos=())
    caido = suelto(uid, 0, d, pies(330, 960, 0.78), dur)
    caido = anim("translate", [0, 0.3, 0.45, 0.6], ["40 -260", "0 14", "0 -16", "0 0"], dur, caido, SUAVE)
    c = d.esqueleto().xy(d.esqueleto().cabeza3)
    hx, hy = 330 + c[0] * 0.78, 960 + c[1] * 0.78
    mareo = "".join(f'<g><animateTransform attributeName="transform" type="rotate" dur="1.3s" begin="{-i * 0.43:.2f}s" repeatCount="indefinite" '
                    f'values="0;360"/>{estrella(120, 0, 30, ORO, 0.7, i * 0.2)}</g>' for i in range(3))
    mareo = en(hx, hy - 190, f'<g transform="scale(1 0.34)">{mareo}</g>')
    hoguera = ""
    for i, (x, y, g) in enumerate(((410, 1120, -28), (615, 1125, 24), (512, 1085, 4))):
        hoguera += contrato(x, y, 1.6, g)
    hoguera += aparece("".join(llama(x, 1225, k, i * 0.13) for i, (x, k) in enumerate(((350, 0.9), (450, 1.3), (550, 1.5), (650, 1.1), (710, 0.75)))), 0.6, 0.35)
    hoguera = atm.brillo(uid + "ho", 512, 1100, 380, 300, "#ffc040", 0.7) + hoguera
    almas = ""
    for i, (x, t) in enumerate(((660, 1.1), (830, 1.35), (560, 1.75), (750, 2.05), (890, 2.4), (170, 2.5))):
        sube = anim("translate", [0, t, t + 1.3], ["0 0", "0 0", f"{(i % 3 - 1) * 40} {-620 + (i % 3) * 90}"], dur,
                    alma(x if i != 5 else 160, 1020, 0.85, i % 2 == 0, i * 0.4), LLEGA)
        almas += aparece(sube, t, 0.2)
    chicos = ""
    for i, (p, x, g) in enumerate(((CUPHEAD, 195, 30), (MUGMAN, 828, -30))):
        a = Actor(p, brazos(((110, 10), (170, 10)), ((110, 10), (170, 10)), "puno", "puno"), Vista(giro=g), RISA, (0.4 - 0.8 * i, 0.3), fase=i)
        chicos += (f'<g>{ciclo("translate", ["0 0", "0 -46", "0 0"], 0.62, i * 0.3)}'
                   + suelto(uid, 1 + i, a, pies(x, 1225, 0.66), dur) + "</g>")
    return _plano(uid, fondo, caido + mareo + hoguera + almas + chicos + destello(0.6, "#ffd060", 0.5, 0.45),
                  atmosfera=atm.polvo(18, 30, "#ffd070", 200, 1400, 0.9), t_foto=2.7, vineta=0.55)


def S019():
    """Los deudores libres celebran y, a mitad, Cuphead tiende los dados a la cámara."""
    uid, dur = "S019", DUR["S019"]
    t = 1.25
    libres = colinas(uid, 960)
    for i, (x, y, k) in enumerate(((190, 600, 1.2), (400, 430, 1.0), (640, 500, 1.25), (850, 660, 1.1), (300, 820, 1.0), (720, 860, 1.15), (512, 700, 1.3))):
        sube = anim("translate", [0, t + 0.3], ["0 260", "0 0"], dur, alma(x, y, k, i % 2 == 0, i * 0.35))
        libres += sube
    libres += chispas(19, 512, 600, 430, 320, 14, "#ffffff")
    fondo = r(X0, -200, ANCHO, H + 400, "#3a1650") + rayos(512, 700, "#6a2a80", 0.75, 18, 26)
    fondo += atm.brillo(uid + "f", 512, 720, 560, 640, "#ffd070", 0.65)
    ofrece = brazos(((34, 0), (-64, 20)), ((74, 40), (132, 40)), "puno", "abierta", cabeza_ladeo=-6)
    a = Actor(CUPHEAD, brazos(((34, 0), (-64, 20)), ((20, 20), (10, 40)), "puno", "abierta"), Vista(giro=-6), "desprecio", (0, 0), parpadeos=(2.6,),
              claves=[(t + 0.15, {}), (t + 0.6, {"pose": ofrece, "expresion": replace(FELIZ, ceja_int=10, ceja_ext=-16, parpado=0.2)}),
                      (t + 1.5, {}), (t + 1.8, {"pose": ofrece.con(cabeza_ladeo=9)})])
    enc = cabeza_en(a, 440, 715, 1.45)
    chico = suelto(uid, 0, a, enc, dur)
    mx, my = mano_en(a, enc, "b", a.estados()[-1][1])
    tira = (atm.brillo(uid + "d", mx, my - 80, 190, 160, "#ffe58a", 0.8)
            + f'<g>{ciclo("translate", ["0 0", "0 -26", "0 0"], 0.9)}{dado(mx - 52, my - 110, 104, 1, -14)}</g>'
            + f'<g>{ciclo("translate", ["0 -26", "0 0", "0 -26"], 0.9)}{dado(mx + 66, my - 84, 104, 6, 16)}</g>')
    tira = aparece(anim("translate", [0, t + 0.45, t + 0.8], ["0 -300", "0 -300", "0 0"], dur, tira), t + 0.5)
    reto = fondo + zoom(chico, 450, 700, [0, t, dur], [1.0, 1.0, 1.1], dur, SUAVE) + tira + chispas(20, 512, 560, 440, 260, 8)
    contenido = se_va(libres, t, 0.2) + aparece(reto, t, 0.2) + destello(t - 0.08, "#ffffff", 0.75, 0.4)
    return _plano(uid, "", contenido, rotulos=[rotulo("¿Y TÚ?", 312, 108, caja="#f0c23b", t=t + 0.35)], t_foto=2.8, vineta=0.55)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ================================================================ hojas de reparto

HOJAS = ("cuphead", "mugman", "kettle", "diablo", "rey_dado", "jefes")


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral"):
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, (0, 0), uid, o, -1, None, None, False)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def hoja_personaje(nombre):
    fondo = r(0, 0, W, H, "#f1e8d8")
    if nombre == "jefes":
        cuerpo = flor(270, 720, 0.72, "hj") + dragon(690, 560, 0.82, "hj") + barco_pirata(512, 1240, 1.0, "hj")
    else:
        p, giro, expr, pose, s = {
            "cuphead": (CUPHEAD, 10, "feliz", brazos(((20, 0), (30, 10)), ((100, 14), (170, 14)), mano_b="abierta"), 1.7),
            "mugman": (MUGMAN, -10, "feliz", brazos(((100, 14), (170, 14)), ((20, 0), (30, 10)), "abierta"), 1.6),
            "kettle": (KETTLE, 10, "feliz", brazos(((20, 0), (30, 10)), ((30, 14), (16, 40)), mano_b="puno"), 1.65),
            "diablo": (DIABLO, -8, MALO, EN_JARRAS, 1.4),
            "rey_dado": (REY, 10, "desprecio", brazos(((50, 20), (-60, 50)), ((60, 30), (120, 40)), "puno", "abierta"), 1.5),
        }[nombre]
        x = 470 if nombre == "diablo" else 512
        cuerpo = sombra(x, 1300, 250, 0.2) + figura(p, pose, x, 1280, s, "h" + nombre, giro, expr)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">{fondo}{cuerpo}</svg>')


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
            svg.write_text(plano.svg(), encoding="utf-8")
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
