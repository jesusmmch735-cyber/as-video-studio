"""
«The Witcher 3: Geralt y Ciri»: 18 planos verticales y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/geralt.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/geralt.py S003 ciri     # solo esos

Salida: data/ilustraciones/the_witcher_3_la_historia_de_geralt_y_ciri/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
"""
import json
import math
import random
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, capsula, escribir, anima,  # noqa: E402
                     transforma, ciclo, lerp, suave, SUAVE, LLEGA, ARRANCA)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "the_witcher_3_la_historia_de_geralt_y_ciri"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-03" / NOMBRE / "planos.json"
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2) for p in json.loads(_TANDA.read_text("utf-8"))["planos"]}


@dataclass
class Actor(rig.Actor):
    """Actor con menos fotogramas intermedios por gesto: el SVG pesa la mitad."""
    pasos: int = 2

    def fotogramas_clave(self):
        return super().fotogramas_clave(self.pasos)


# ================================================================== reparto

GERALT = Personaje("geralt", piel="#e2b08e", pelo=("corto", "#eceae2"), ojos="#f2b41c",
                   superior="cuero", color="#4b3830", interior="#2c2a30", pantalon="#35302f",
                   zapatos="#2a1c14", mandibula="cuadrada", corpulencia=1.14, barba="corta",
                   accesorios=("coleta", "gato", "cicatriz_ojo", "medallon", "espadas", "hombreras"))
CIRI = Personaje("ciri", piel="#f2c6a8", pelo=("melena", "#c3bfba"), ojos="#2fa36a",
                 superior="camisa", color="#f3efe4", interior="#e6e0d2", pantalon="#4c372c",
                 zapatos="#35231a", mandibula="fina", corpulencia=0.88,
                 accesorios=("pelo_ciri", "pestanas", "cicatriz_mejilla", "cinto", "espada"))
CIRI_BRUJA = CIRI.con(accesorios=CIRI.accesorios + ("medallon",))
CIRI_NINA = CIRI.con(color="#c9b48e", interior="#efe4cc", mandibula="redonda", corpulencia=0.74,
                     accesorios=("pelo_nina", "pestanas", "cinto", "nina"))
YENNEFER = Personaje("yennefer", piel="#f4d4c4", pelo=("melena", "#17121c"), ojos="#9b4fe0",
                     superior="abrigo", color="#201c2a", interior="#f4f0ea", pantalon="#17141f",
                     zapatos="#121016", mandibula="fina", corpulencia=0.86,
                     accesorios=("pelo_yen", "pestanas", "falda", "gargantilla"))
CAZADOR = Personaje("cazador", piel="#9fb4c4", pelo=("calvo", "#20242f"), ojos="#7fe8ff",
                    superior="militar", color="#232733", interior="#3a4254", pantalon="#1b1e28",
                    zapatos="#101218", mandibula="cuadrada", corpulencia=1.2,
                    accesorios=("yelmo", "hombreras", "capa"))


# ---------------------------------------------------------------- expresiones

CERRADOS = Expresion(ceja_int=-4, parpado=1.0, parpado_inf=0.36, boca_ancho=22, comisura_a=2, comisura_b=2)
SERENO = Expresion(ceja_int=-9, ceja_ext=-2, ceja_arco=8, parpado=0.3, parpado_inf=0.26,
                   boca_ancho=30, comisura_a=-9, comisura_b=-9, boca_abajo=3)
ORGULLO = Expresion(ceja_int=-12, ceja_ext=4, ceja_arco=7, parpado=0.34, parpado_inf=0.34,
                    boca_ancho=34, comisura_a=-12, comisura_b=-12, boca_arriba=-2, boca_abajo=10, dientes=0.6)
ALERTA = Expresion(ceja_int=14, ceja_ext=-10, ceja_arco=3, parpado=0.12, parpado_ang=0.3, pupila=0.75,
                   boca_ancho=26, comisura_a=6, comisura_b=6, ceno=0.8)
JADEO = Expresion(ceja_int=-14, ceja_ext=6, ceja_arco=5, parpado=0.06, pupila=0.7, boca_ancho=28,
                  comisura_a=6, comisura_b=6, boca_arriba=-10, boca_abajo=20, dientes=0.7, sudor=1)


# ============================================================= ropa y rasgos
# Lo que la librería no trae (coleta, barba blanca, pupila de gato, espadas,
# medallón, yelmos, faldas) se pinta encima de lo suyo, solo en este proceso.
# Cada forma existe en todas las poses para que SMIL pueda interpolar.

_torso_base, _figura_base, _brazo_base = rig._torso, rig.figura, rig._brazo
_acc_base, _barba_base, _ojo_base = cara._accesorios, cara._barba, cara._ojo
_pd_base, _pt_base, _cabeza_base = cara.pelo_delante, cara.pelo_detras, cara.cabeza


def _cam(d, color, o, borde=1.0, op=1):
    return N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * borde, stroke_linejoin="round", opacity=op)


def _lin(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _ojo(lado, psi, e, p, mirada, uid, o, parpadeo):
    g = _ojo_base(lado, psi, e, p, mirada, uid, o, parpadeo)
    if "gato" in p.accesorios:
        pendientes = [g]
        while pendientes:
            n = pendientes.pop()
            pendientes.extend(n.hijos)
            if n.tag == "ellipse" and n.a.get("fill") == p.ojos:
                n.a["rx"], n.a["ry"] = n.a["rx"] * 1.2, n.a["ry"] * 1.2
            elif n.tag == "ellipse" and n.a.get("fill") == TINTA:
                n.a["rx"], n.a["ry"] = n.a["rx"] * 0.42, n.a["ry"] * 1.9
    return g


def _barba(p, psi, e):
    if p.barba != "corta":
        return _barba_base(p, psi, e)
    s = math.sin(psi)
    cx, yb = 80 * s, 58 + e.boca_abajo * 0.7
    color = p.pelo[1]
    d = suave([(-118, -6), (-92, 10), (-72, 42), (cx - 40, 39), (cx - 18, 36), (cx, 41), (cx + 18, 36),
               (cx + 40, 39), (72, 42), (92, 10), (118, -6), (124, 140), (-124, 140)])
    hueco = suave([(cx - 34, 56), (cx, 47), (cx + 34, 56), (cx + 25, yb + 12), (cx - 25, yb + 12)])
    pelos = (f"M {f(cx - 40)} {f(yb + 24)} l 3 12 M {f(cx - 12)} {f(yb + 30)} l 1 13 M {f(cx + 20)} {f(yb + 27)} l -2 12 "
             f"M {f(cx - 66)} 66 l 5 11 M {f(cx + 66)} 66 l -5 11")
    return G(N("path", d=d + " " + hueco, fill=color, fill_rule="evenodd", stroke="#a9a69e", stroke_width=3),
             N("path", d=pelos, fill="none", stroke="#a9a69e", stroke_width=4, stroke_linecap="round"))


def pelo_detras(p, psi):
    color, s, ac = p.pelo[1], math.sin(psi), p.accesorios
    if "coleta" in ac:
        x = -52 * s
        d = (f"M {f(x + 40)} -70 C {f(x + 138)} -76 {f(x + 162)} 10 {f(x + 132)} 72 "
             f"C {f(x + 120)} 108 {f(x + 140)} 138 {f(x + 158)} 160 C {f(x + 100)} 156 {f(x + 76)} 112 {f(x + 88)} 60 "
             f"C {f(x + 96)} 16 {f(x + 82)} -18 {f(x + 30)} -30 Z")
        return G(_cam(d, color, 8),
                 _lin(f"M {f(x + 100)} -40 Q {f(x + 140)} 10 {f(x + 112)} 76 M {f(x + 104)} 90 L {f(x + 126)} 138", "#b7b4ac", 5),
                 _lin(f"M {f(x + 76)} -54 Q {f(x + 98)} -36 {f(x + 102)} -10", "#5a3428", 15))
    if "pelo_ciri" in ac:
        d = suave([(-108 - 6 * s, -40), (-70, -108), (0, -124), (74, -108), (110 - 6 * s, -40), (118 - 20 * s, 56),
                   (86 - 24 * s, 80), (0 - 24 * s, 70), (-88 - 24 * s, 80), (-118 - 20 * s, 56)])
        detras = 1 if math.cos(psi) < -0.1 else 0
        return G(_cam(d, oscuro(color, 0.2) if not detras else color, 8),
                 _lin("M 4 -112 Q -54 -44 -70 58 M 4 -112 Q -4 -28 -14 62 M 4 -112 Q 58 -48 72 56", oscuro(color, 0.3), 8, detras),
                 _lin("M -40 -100 Q -72 -72 -82 -34", claro(color, 0.5), 8, detras),
                 _cam("M -84 56 L -66 104 L -46 70 L -24 112 L -4 72 L 20 108 L 40 70 L 62 100 L 82 56 Z",
                      color, 7, 1, detras),
                 _cam("M -30 -52 C -42 -92 42 -96 34 -52 C 30 -22 -26 -20 -30 -52 Z", oscuro(color, 0.1), 8, 1, detras),
                 _lin("M -20 -62 Q 4 -44 24 -68", oscuro(color, 0.34), 7, detras),
                 _lin("M -24 -30 Q 2 -16 30 -30", "#4a2c1a", 14, detras))
    if "pelo_nina" in ac:
        d = suave([(-108 - 8 * s, -40), (-64, -112), (10 - 10 * s, -126), (90, -92), (112 - 8 * s, -20),
                   (128 - 30 * s, 110), (112 - 40 * s, 210), (60 - 44 * s, 176), (0 - 40 * s, 196),
                   (-64 - 44 * s, 174), (-116 - 38 * s, 212), (-132 - 26 * s, 108)])
        return G(_cam(d, oscuro(color, 0.14), 8))
    if "pelo_yen" in ac:
        rizos = [(-104, -20, 40), (-122, 36, 42), (-112, 96, 46), (-128, 154, 38), (-78, 140, 40),
                 (104, -20, 40), (122, 36, 42), (112, 96, 46), (128, 154, 38), (78, 140, 40)]
        base = suave([(-104, -40), (-40, -122), (60, -116), (112, -30), (140, 110), (100, 180), (0, 130),
                      (-100, 180), (-140, 110)])
        return G(_cam(base, color, 9), *[N("circle", cx=x - 30 * s, cy=y, r=r, fill=color, stroke=TINTA, stroke_width=7)
                                         for x, y, r in rizos])
    return _pt_base(p, psi)


def pelo_delante(p, psi, o):
    color, s, ac = p.pelo[1], math.sin(psi), p.accesorios
    cx = 68 * s
    if "coleta" in ac:
        casco = (f"M -102 -2 C -118 -82 -66 -128 4 -126 C 74 -126 118 -84 102 -2 L {f(86 + 6 * s)} -34 "
                 f"C 80 -64 {f(50 + cx)} -82 {f(20 + cx)} -74 Q {f(4 + cx)} -86 {f(-16 + cx)} -76 "
                 f"C {f(-50 + cx)} -82 -80 -64 {f(-86 + 6 * s)} -34 Z")
        mechones = []
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 1.05, psi, 100)
            mechones.append(_cam(f"M {f(x - 14 * lado)} -62 Q {f(x + 14 * lado)} -14 {f(x + 2 * lado)} 34 "
                                 f"Q {f(x - 6 * lado)} -4 {f(x - 26 * lado)} -36 Z", color, o * 0.8, 1, vis))
        rayas = (f"M {f(-4 + cx)} -88 Q {f(-30 + cx * 0.5)} -116 -44 -112 M {f(14 + cx)} -88 Q {f(40 + cx * 0.5)} -114 58 -106 "
                 f"M -82 -54 Q -78 -90 -54 -104 M 84 -56 Q 82 -86 66 -98")
        detras = 1 if math.cos(psi) < -0.1 else 0
        nuca = ("M -102 4 C -122 -80 -66 -126 0 -126 C 66 -126 122 -80 102 4 C 98 48 70 74 40 72 "
                "Q 0 92 -40 72 C -70 74 -98 48 -102 4 Z")
        return G(_cam(casco, color, o), _lin(rayas, "#b7b4ac", o * 0.7), *mechones, _cam(nuca, color, o, 1, detras),
                 _lin("M -40 -60 Q -20 0 0 58 M 40 -60 Q 20 0 0 58", "#b7b4ac", o, detras))
    if "pelo_ciri" in ac or "pelo_nina" in ac:
        largo = 74 if "pelo_ciri" in ac else 92
        d = (f"M -106 {largo} C -132 -20 -92 -126 0 -128 C 92 -126 132 -20 106 {largo} "
             f"Q 92 {largo - 16} 84 {largo - 4} C 96 24 90 -28 {f(70 + cx)} -46 "
             f"C {f(30 + cx)} -40 {f(-4 + cx)} -58 {f(-28 + cx)} -84 C {f(-40 + cx)} -52 {f(-66 + cx)} -34 "
             f"-84 -16 C -94 14 -92 46 -84 {largo - 4} Q -92 {largo - 16} -106 {largo} Z")
        detras = 1 if math.cos(psi) < -0.1 else 0
        nuca = (f"M -104 0 C -118 -84 -66 -126 0 -126 C 66 -126 118 -84 104 0 L {largo + 30} {largo} "
                f"L 74 {largo - 14} L 48 {largo + 6} L 22 {largo - 12} L -4 {largo + 6} L -30 {largo - 12} "
                f"L -58 {largo + 6} L -80 {largo - 14} L {-largo - 30} {largo} Z")
        return G(_cam(d, color, o), _cam(nuca, color, o, 1, detras),
                 _lin(f"M 6 -112 Q -40 -50 -54 {largo - 20} M 6 -112 Q 4 -30 -4 {largo - 22} M 6 -112 Q 52 -52 62 {largo - 24}",
                      oscuro(color, 0.24), o * 1.2, detras),
                 _lin(f"M {f(-28 + cx)} -86 Q {f(20 + cx)} -92 {f(62 + cx)} -62 M -88 -40 Q -76 -86 -38 -106",
                      oscuro(color, 0.22), o * 0.8),
                 _lin(f"M {f(-10 + cx)} -112 Q {f(30 + cx)} -112 {f(58 + cx)} -92", claro(color, 0.5), o))
    if "pelo_yen" in ac:
        d = (f"M -108 20 C -130 -80 -70 -132 0 -132 C 70 -132 130 -80 108 20 C 92 -10 90 -40 {f(62 + cx)} -52 "
             f"C {f(30 + cx)} -46 {f(4 + cx)} -62 {f(-4 + cx)} -82 C {f(-22 + cx)} -54 {f(-60 + cx)} -52 -80 -30 "
             f"C -94 -12 -98 6 -108 20 Z")
        rizos = [N("circle", cx=x + 6 * s, cy=y, r=r, fill=color, stroke=TINTA, stroke_width=o * 0.6)
                 for x, y, r in ((-92, -62, 25), (-62, -104, 26), (-22, -124, 26), (26, -124, 26), (68, -102, 26),
                                 (94, -60, 25), (-108, 4, 22), (108, 4, 22), (-110, 46, 20), (110, 46, 20))]
        return G(*rizos, _cam(d, color, o),
                 _lin(f"M {f(-54 + cx)} -88 q 22 -20 42 -2 M {f(22 + cx)} -98 q 24 -10 36 14", "#5a4a78", o))
    return _pd_base(p, psi, o)


def _yelmo(p, psi, o):
    """Yelmo cerrado con pinchos de hielo y los ojos encendidos."""
    s = math.sin(psi)
    cx = 66 * s
    hielo = "#bfefff"
    pinchos = []
    for bx, by, tx, ty, w in ((-96, -60, -170, -128, 20), (-66, -104, -110, -196, 18), (-22, -124, -30, -232, 18),
                              (26, -124, 40, -214, 16), (70, -102, 122, -188, 18), (98, -56, 176, -118, 20)):
        pinchos.append(_cam(f"M {f(bx - w)} {f(by + 14)} L {f(tx)} {f(ty)} L {f(bx + w)} {f(by - 4)} Z", hielo, o * 0.8))
    casco = ("M -112 -20 C -116 -106 -62 -138 0 -138 C 62 -138 116 -106 112 -20 L 110 52 L 72 112 L 24 126 "
             "L 0 112 L -24 126 L -72 112 L -110 52 Z")
    visera = f"M {f(-88 + cx)} -34 L {f(cx)} -12 L {f(88 + cx)} -34 L {f(74 + cx)} 8 L {f(cx)} 22 L {f(-74 + cx)} 8 Z"
    ojos = []
    for lado in (-1, 1):
        x, k, vis = cara._proy(lado * 0.46, psi, 82)
        ojos += [N("ellipse", cx=x, cy=-6, rx=30 * k, ry=19, fill="#38b8e8", opacity=0.45 * vis),
                 _cam(f"M {f(x - 22 * k)} {f(-6 - lado * 9)} L {f(x + 22 * k)} {f(-6 + lado * 9)} L {f(x)} 8 Z",
                      "#d8fbff", o * 0.4, 1, vis)]
    return G(*pinchos, _cam(casco, "#2a2f40", o * 1.2), _cam(visera, "#0c0e16", o * 0.6),
             _lin(f"M {f(cx)} -136 L {f(cx)} -16 M {f(cx)} 26 L {f(cx)} 104", "#5a6684", o * 1.4),
             _lin(f"M {f(-36 + cx)} 52 l 6 44 M {f(36 + cx)} 52 l -6 44 M {f(-14 + cx)} 46 l 2 48 M {f(14 + cx)} 46 l -2 48",
                  "#0c0e16", o),
             _lin("M -96 -52 Q -80 -108 -34 -126", "#7a88a8", o * 1.2), *ojos)


def _accesorios(p, psi, o):
    hijos = [_acc_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    frente = 1 if math.cos(psi) > 0.2 else 0
    if "cicatriz_ojo" in ac:
        x, k, vis = cara._proy(0.43, psi, 85 - 12 * abs(s))
        for d in (f"M {f(x - 4 * k)} -64 L {f(x + 6 * k)} -30", f"M {f(x + 10 * k)} 20 L {f(x + 17 * k)} 48"):
            hijos.append(_lin(d, "#a85a48", o * 1.3, vis * frente))
    if "cicatriz_mejilla" in ac:
        x, k, vis = cara._proy(-0.66, psi, 94)
        hijos.append(_lin(f"M {f(x - 4 * k)} 16 Q {f(x + 12 * k)} 32 {f(x + 18 * k)} 58", "#b8564c", o * 1.3, vis * frente))
    if "pestanas" in ac:
        for lado in (-1, 1):
            ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = ex + lado * 24 * ek
            hijos.append(_lin(f"M {f(a)} -10 l {f(lado * 11 * ek)} -8 M {f(a)} -2 l {f(lado * 12 * ek)} -2",
                              TINTA, o * 0.75, ev * 0.9))
    if "yelmo" in ac:
        hijos.append(_yelmo(p, psi, o))
    return G(*hijos)


def _medallon(x, y, o, vis=1, k=1.0):
    """La cabeza de lobo de plata, colgada de su cadena."""
    cab = [(-17, -20), (-7, -9), (7, -9), (17, -20), (18, 0), (8, 12), (0, 20), (-8, 12), (-18, 0)]
    d = "M " + " L ".join(f"{f(x + a * k)} {f(y + b * k)}" for a, b in cab) + " Z"
    ojos = f"M {f(x - 9 * k)} {f(y - 2 * k)} l {f(6 * k)} {f(3 * k)} M {f(x + 9 * k)} {f(y - 2 * k)} l {f(-6 * k)} {f(3 * k)}"
    return G(N("circle", cx=x, cy=y, r=26 * k, fill="#6d7488", stroke=TINTA, stroke_width=o * 0.7, opacity=vis),
             _cam(d, "#e4e9f4", o * 0.6, 1, vis), _lin(ojos, TINTA, o * 0.7, vis))


def _torso(esq, uid, o, luz):
    g = _torso_base(esq, uid, o, luz)
    p, ac = esq.p, esq.p.accesorios
    dentro = g.hijos[3].hijos
    if "espadas" in ac:
        for s in (-1, 1):
            dentro.append(rig._trazo(esq, [(196, s * 0.95), (110, s * 0.2), (30, -s * 0.9)], TINTA, 21))
            dentro.append(rig._trazo(esq, [(196, s * 0.95), (110, s * 0.2), (30, -s * 0.9)], "#8a5a34", 14))
        for h, lat in ((160, -0.62), (160, 0.62), (64, -0.56), (64, 0.56)):
            q, v = rig._punto_torso(esq, h, lat, 1.05)
            dentro.append(N("circle", cx=q[0], cy=q[1], r=6, fill="#c9cede", stroke=TINTA, stroke_width=2, opacity=v))
    if "cinto" in ac or "espadas" in ac:
        cinto = [(0, -1.55), (-8, -0.7), (-10, 0), (-8, 0.7), (0, 1.55)]
        dentro.append(rig._trazo(esq, cinto, TINTA, 25))
        dentro.append(rig._trazo(esq, cinto, "#6a4026", 18))
        q, v = rig._punto_torso(esq, -9, 0, 1.05)
        dentro.append(N("rect", x=q[0] - 14, y=q[1] - 11, width=28, height=22, rx=5, fill="#c9a45a",
                        stroke=TINTA, stroke_width=3, opacity=v))
    if "gargantilla" in ac:
        dentro.append(rig._trazo(esq, [(192, -0.5), (186, 0), (192, 0.5)], "#14101a", 13))
        q, v = rig._punto_torso(esq, 176, 0, 1.06)
        dentro.append(N("circle", cx=q[0], cy=q[1], r=10, fill="#b06cff", stroke=TINTA, stroke_width=3, opacity=v))
    if "medallon" in ac:
        dentro.append(rig._trazo(esq, [(194, -0.6), (160, -0.3), (128, 0), (160, 0.3), (194, 0.6)], "#c9cede", 6))
        q, v = rig._punto_torso(esq, 120, 0, 1.12)
        dentro.append(_medallon(q[0], q[1], o, v))
    return g


def _brazo(esq, n, o, luz):
    base = _brazo_base(esq, n, o, luz)
    p = esq.p
    if "hombreras" not in p.accesorios:
        return base
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    hielo = "yelmo" in p.accesorios
    metal = "#353c52" if hielo else "#3a2b26"
    extra = [N("path", d=capsula(lerp(C, M, 0.3), 21, lerp(C, M, 0.86), 19), fill="#454c66" if hielo else "#6a4830",
               stroke=TINTA, stroke_width=o * 0.8),
             N("path", d=capsula(H_, 34, lerp(H_, C, 0.3), 28), fill=metal, stroke=TINTA, stroke_width=o)]
    dx = -1 if n == "a" else 1
    if hielo:
        for ax, ay, bx in ((-4, -76, 0.2), (28, -58, 0.9)):
            extra.append(_cam(f"M {f(H_[0] - 14)} {f(H_[1] - 20)} L {f(H_[0] + dx * ax)} {f(H_[1] + ay)} "
                              f"L {f(H_[0] + 14)} {f(H_[1] - 14)} Z", "#bfefff", o * 0.7))
    else:
        extra.append(N("circle", cx=H_[0], cy=H_[1] - 4, r=7, fill="#c9cede", stroke=TINTA, stroke_width=o * 0.5))
    return G(base, *extra)


def _falda(esq, o):
    p = esq.p
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    ta, tb = esq.xy(esq.piernas3["a"][2]), esq.xy(esq.piernas3["b"][2])
    y0, y1 = (a[1] + b[1]) / 2 - 30, max(ta[1], tb[1]) - 30
    cx = (a[0] + b[0]) / 2
    w0, w1 = 58 * p.corpulencia, 138 * p.corpulencia
    d = (f"M {f(cx - w0)} {f(y0)} L {f(cx + w0)} {f(y0)} C {f(cx + w0 + 30)} {f(y0 + 80)} {f(cx + w1)} {f(y1 - 70)} {f(cx + w1)} {f(y1)} "
         f"Q {f(cx)} {f(y1 + 30)} {f(cx - w1)} {f(y1)} C {f(cx - w1)} {f(y1 - 70)} {f(cx - w0 - 30)} {f(y0 + 80)} {f(cx - w0)} {f(y0)} Z")
    blanco = (f"M {f(cx - 8)} {f(y0 + 6)} L {f(cx + 8)} {f(y0 + 6)} L {f(cx + w1 * 0.36)} {f(y1 + 12)} "
              f"L {f(cx - w1 * 0.36)} {f(y1 + 12)} Z")
    return G(_cam(d, p.color, 2 * o), _cam(blanco, p.interior, o))


def _espada_espalda(esq, lado, o):
    """Vaina cruzada a la espalda; la empuñadura asoma sobre el hombro."""
    a = esq.xy(esq._torso((-lado * 74, 6, -52)))
    b = esq.xy(esq._torso((lado * 92, 196, -52)))
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    ux, uy = math.cos(ang), math.sin(ang)
    c = (b[0] + ux * 86, b[1] + uy * 86)
    g0 = (b[0] - uy * 30, b[1] + ux * 30)
    g1 = (b[0] + uy * 30, b[1] - ux * 30)
    acero = "#d8deee" if lado > 0 else "#c9a45a"
    return G(N("path", d=capsula(a, 13, b, 19), fill="#3a2a24", stroke=TINTA, stroke_width=o),
             N("path", d=capsula(b, 10, c, 10), fill="#6a3a26", stroke=TINTA, stroke_width=o),
             N("path", d=capsula(g0, 8, g1, 8), fill=acero, stroke=TINTA, stroke_width=o),
             N("circle", cx=c[0] + ux * 8, cy=c[1] + uy * 8, r=15, fill=acero, stroke=TINTA, stroke_width=o))


def _figura(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    g = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    ac = esq.p.accesorios
    if "falda" in ac:
        g.hijos.insert(4, _falda(esq, o))
    espalda = math.cos(math.radians(esq.vista.giro)) < -0.3
    detras, delante = [], []
    if "capa" in ac:
        a, b = esq.xy(esq._torso((-100, 180, -40))), esq.xy(esq._torso((100, 180, -40)))
        x0, x1, y0 = min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1])
        d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} C {f(x1 + 70)} {f(y0 + 150)} {f(x1 + 70)} -120 {f(x1 + 118)} -30 "
             f"L {f(x1 + 56)} -70 L {f(x1 + 30)} -6 L {f((x0 + x1) / 2)} -80 L {f(x0 - 30)} -6 L {f(x0 - 56)} -70 "
             f"L {f(x0 - 118)} -30 C {f(x0 - 70)} -120 {f(x0 - 70)} {f(y0 + 150)} {f(x0)} {f(y0)} Z")
        (delante if espalda else detras).append(_cam(d, "#161a2a", o * 1.3))
    if "espadas" in ac:
        (delante if espalda else detras).extend(_espada_espalda(esq, s, o) for s in (-1, 1))
    if "espada" in ac:
        (delante if espalda else detras).append(_espada_espalda(esq, 1, o))
    if not detras and not delante:
        return g
    return G(G(*detras), g, G(*delante))


def _cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    k = 1.16 if "nina" in p.accesorios else 1.0
    return T_escala(k, _cabeza_base(p, psi, expr, mirada, uid, o / k, luz, parpadeo, baja, psi_ref))


def T_escala(k, nodo):
    n = N("g", [nodo])
    n.a["_t"] = ("scale", f(k))
    return n


rig._torso, rig.figura, rig._brazo = _torso, _figura, _brazo
cara._accesorios, cara._barba, cara._ojo = _accesorios, _barba, _ojo
cara.pelo_delante, cara.pelo_detras, cara.cabeza = pelo_delante, pelo_detras, _cabeza


# ============================================================ piezas comunes

def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return esc._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return esc._rect(x, y, w, h, fill, borde, rx, extra, op)


def _c(x, y, r, fill, borde=0, extra="", op=1, color=TINTA):
    b = f' stroke="{color}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def _e(x, y, rx, ry, fill, borde=0, op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{f(op)}"/>'


def _lienzo(uid, *colores):
    paradas = [(i / (len(colores) - 1), c) for i, c in enumerate(colores)]
    return esc._grad(f"{uid}bg", paradas) + _r(-160, -200, W + 320, H + 400, f"url(#{uid}bg)")


def mov(svg, tiempos, valores, dur, curvas=SUAVE):
    return f'<g>{transforma("translate", tiempos, valores, dur, curvas)}{svg}</g>'


def zoom(svg, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})"><g>{transforma("scale", tiempos, [str(v) for v in valores], dur, curvas)}'
            f'<g transform="translate({f(-cx)} {f(-cy)})">{svg}</g></g></g>')


def desde(t, svg, dur, fundido=0.25, hasta=None, fin=0.0):
    """Aparece en `t` (y, si hay `hasta`, se va en ese instante)."""
    if t <= 0 and hasta is not None:
        return f'<g>{anima("opacity", [0, hasta, hasta + fundido], [1, 1, fin], dur)}{svg}</g>'
    ts, vs = [0, t, t + fundido], [0, 0, 1]
    if hasta is not None:
        ts, vs = ts + [hasta, hasta + fundido], vs + [1, fin]
    return f'<g opacity="0">{anima("opacity", ts, vs, dur)}{svg}</g>'


def destello(t, dur, color="#eaffff", pico=0.7):
    return (f'<rect x="-160" y="-200" width="{W + 320}" height="{H + 400}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.06, t + 0.4], [0, 0, pico, 0], dur)}</rect>')


def cuerpo(uid, dur, actor, enc):
    """Un actor suelto (con su propio prefijo de ids) para componerlo a mano."""
    return Plano(uid, dur)._actor(0, actor, enc)


def quieto(p, pose, giro=0, expr="neutral", **k):
    k.setdefault("parpadeos", ())
    return Actor(p, pose, Vista(giro=giro), expr, **k)


def sombra(x, y, rx, op=0.35):
    return _e(x, y + 6, rx, rx * .14, "#0e0a1a", 0, op)


def capas(fondo, medio="", frente=""):
    return esc.Capas(fondo, medio, frente)


def nieve(semilla, n=70, color="#eef6ff", dur=6.0, viento=60, rmin=2.5, rmax=6, op=0.85):
    """Copos que caen y se repiten sin costura."""
    rnd = random.Random(semilla)
    periodo = H + 100
    copos = ""
    for _ in range(n):
        x, y, r = rnd.uniform(-120, W + 40), rnd.uniform(0, periodo), rnd.uniform(rmin, rmax)
        o = f(op * rnd.uniform(0.5, 1))
        copos += (f'<circle cx="{f(x)}" cy="{f(y - 60)}" r="{f(r)}" fill="{color}" opacity="{o}"/>'
                  f'<circle cx="{f(x - viento)}" cy="{f(y - 60 - periodo)}" r="{f(r)}" fill="{color}" opacity="{o}"/>')
    return (f'<g>{copos}<animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" '
            f'repeatCount="indefinite" values="0 0;{viento} {periodo}"/></g>')


def chispas(semilla, cx, cy, rx, ry, n=20, color="#c8ff9a", s=1.0):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry)
        r, p = rnd.uniform(5, 13) * s, rnd.uniform(0.7, 1.5)
        d = (f"M {f(x)} {f(y - r * 2)} Q {f(x)} {f(y)} {f(x + r)} {f(y)} Q {f(x)} {f(y)} {f(x)} {f(y + r * 2)} "
             f"Q {f(x)} {f(y)} {f(x - r)} {f(y)} Q {f(x)} {f(y)} {f(x)} {f(y - r * 2)} Z")
        out += (f'<path d="{d}" fill="{color}"><animate attributeName="opacity" dur="{p:.2f}s" '
                f'begin="{-rnd.uniform(0, p):.2f}s" repeatCount="indefinite" values="0;1;0"/></path>')
    return out


def montanas(y, semilla, alto, color, nieve_="#eef2fb", borde=6, x0=-200, x1=1220):
    rnd = random.Random(semilla)
    x, pts, cimas = x0, [(x0, y)], []
    while x < x1:
        w, h = rnd.uniform(200, 330), rnd.uniform(alto * .6, alto)
        cimas.append((x, x + w * .5, x + w, h))
        pts += [(x + w * .5, y - h), (x + w, y - h * .3)]
        x += w
    d = "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + f" L {f(x)} {f(y + 60)} L {x0} {f(y + 60)} Z"
    out = _p(d, color, borde)
    for i, (a, m, b, h) in enumerate(cimas):
        ant = y if i == 0 else y - cimas[i - 1][3] * .3
        sig, k = y - h * .3, 0.36
        izq = (m + (a - m) * k, y - h + (ant - (y - h)) * k)
        der = (m + (b - m) * k, y - h + (sig - (y - h)) * k)
        out += _p(f"M {f(izq[0])} {f(izq[1])} L {f(m)} {f(y - h)} L {f(der[0])} {f(der[1])} "
                  f"L {f(lerp(der, izq, .2)[0])} {f(der[1] - h * .02)} L {f(m + 6)} {f(der[1] + h * .05)} "
                  f"L {f(lerp(der, izq, .72)[0])} {f(izq[1] - h * .05)} Z", nieve_)
        out += _p(f"M {f(m)} {f(y - h)} L {f(m + (b - m) * .7)} {f(y - h * .25)} L {f(m + (b - m) * .1)} {f(y)} Z",
                  TINTA, op=0.16)
    return out


def suelo(y, color, semilla=3, alto=26, borde=7):
    rnd = random.Random(semilla)
    x, d = -200, f"M -200 {f(y)}"
    while x < 1220:
        w = rnd.uniform(220, 380)
        d += f" Q {f(x + w / 2)} {f(y - rnd.uniform(-alto, alto * 2))} {f(x + w)} {f(y)}"
        x += w
    return _p(d + f" L {f(x)} {H + 250} L -200 {H + 250} Z", color, borde)


def pino(x, base, alto, color="#1e2c34", con_nieve=False):
    out = _r(x - alto * .025, base - alto * .15, alto * .05, alto * .16, "#2e221c", 4)
    for k, w in ((0.0, .26), (.24, .21), (.46, .16), (.66, .11)):
        y = base - alto * .1 - alto * k
        out += _p(f"M {f(x - alto * w)} {f(y)} L {f(x)} {f(y - alto * .34)} L {f(x + alto * w)} {f(y)} Z", color, 6)
        if con_nieve:
            out += _p(f"M {f(x - alto * w * .45)} {f(y - alto * .19)} L {f(x)} {f(y - alto * .34)} "
                      f"L {f(x + alto * w * .45)} {f(y - alto * .19)} Q {f(x)} {f(y - alto * .14)} "
                      f"{f(x - alto * w * .45)} {f(y - alto * .19)} Z", "#e8eef8")
    return out


def pinos(semilla, base, alto, color, n=14, x0=-80, x1=1100, con_nieve=False):
    rnd = random.Random(semilla)
    paso = (x1 - x0) / n
    return "".join(pino(x0 + i * paso + rnd.uniform(-20, 20), base + rnd.uniform(-12, 12),
                        alto * rnd.uniform(.65, 1.1), color, con_nieve) for i in range(n))


def arbol_muerto(x, base, alto, semilla, color="#1c2420", borde=6):
    rnd = random.Random(semilla)
    ramas = []

    def rama(px, py, ang, largo, grosor, nivel):
        qx, qy = px + math.sin(ang) * largo, py - math.cos(ang) * largo
        mx, my = (px + qx) / 2 + rnd.uniform(-largo * .18, largo * .18), (py + qy) / 2
        ramas.append((f"M {f(px)} {f(py)} Q {f(mx)} {f(my)} {f(qx)} {f(qy)}", grosor))
        if nivel:
            for s in (-1, 1):
                rama(qx, qy, ang + s * rnd.uniform(.35, .95), largo * rnd.uniform(.55, .75), grosor * .55, nivel - 1)

    rama(x, base, rnd.uniform(-.15, .15), alto * .5, alto * .09, 3)
    out = "".join(_p(d, borde=g + borde * 2, color=TINTA) for d, g in ramas)
    return out + "".join(_p(d, borde=g, color=color) for d, g in ramas)


def casa(x, base, w, h, muro, tejado, alto_t):
    out = _r(x, base - h, w, h, muro, 6)
    for dx in (0.18, 0.5, 0.82):
        out += _r(x + w * dx - 5, base - h, 10, h, "#5a3a2a")
    out += _p(f"M {f(x - 18)} {f(base - h + 6)} L {f(x + w / 2)} {f(base - h - alto_t)} L {f(x + w + 18)} {f(base - h + 6)} Z", tejado, 7)
    out += _p(f"M {f(x + w / 2)} {f(base - h - alto_t)} L {f(x + w + 18)} {f(base - h + 6)} L {f(x + w / 2)} {f(base - h + 6)} Z",
              TINTA, op=0.2)
    for wx in (x + w * .22, x + w * .62):
        out += _r(wx, base - h * .66, w * .17, h * .22, "#ffd27a", 5, 4)
    return out


def ciudad(uid, hz):
    """Ciudad medieval de tejados rojos junto al agua."""
    out = _lienzo(uid + "c", "#4a5a86", "#a98a9c", "#f0c49a")
    out += montanas(hz - 120, 41, 260, "#6a6488")
    for x, w, h in ((150, 90, 520), (760, 76, 440)):
        out += _r(x, hz - h, w, h, "#b9a48c", 7)
        out += _p(f"M {x - 14} {hz - h} L {x + w / 2} {hz - h - 150} L {x + w + 14} {hz - h} Z", "#a8382e", 7)
        out += _r(x + w / 2 - 10, hz - h + 36, 20, 44, "#3a2a3a", 5, 10)
    for i, x in enumerate(range(-90, 1100, 170)):
        out += casa(x, hz - 90 - (i % 3) * 22, 140, 170 + (i % 2) * 50, "#d8c4a0", "#b4432f", 120)
    for i, x in enumerate(range(-160, 1100, 230)):
        out += casa(x, hz + 40 + (i % 2) * 20, 185, 150 + (i % 3) * 30, "#e8d6ae", "#c24e34", 140)
    out += _r(-160, hz + 40, W + 320, 800, "#6a5c5a", 7)
    for y in range(int(hz + 90), 1600, 70):
        for x in range(-100 + (y % 140) // 2, 1100, 120):
            out += _e(x, y, 44, 17, "#80706c", 0, 0.7)
    return out


def pantano(uid, hz):
    f_ = _lienzo(uid + "p", "#26343a", "#4c6258", "#9aa878")
    f_ += atm.brillo(uid + "pl", 760, 420, 280, 280, "#e8f0c0", 0.6) + _c(760, 420, 70, "#e6ecc4")
    m = pinos(uid.__len__() + 4, hz - 30, 220, "#3c5248", 15)
    for i, (x, h) in enumerate(((70, 560), (270, 340), (720, 400), (960, 620))):
        m += arbol_muerto(x, hz + 50, h, 11 + i, "#2a342c", 5)
    m += _r(-160, hz + 30, W + 320, 900, "#34483c", 6)
    rnd = random.Random(8)
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(hz + 80, 1500)
        m += (f'<path d="M {f(x - 60)} {f(y)} q 60 {rnd.choice((-8, 8))} 120 0" fill="none" stroke="#7a9878" stroke-width="5" '
              f'stroke-linecap="round" opacity="0.5">{ciclo("translate", ["-12 0", "14 0", "-12 0"], rnd.uniform(2.5, 4))}</path>')
    return f_ + m


def fortaleza(x, base, s, piedra="#7a7e96", uid="f"):
    """Kaer Morhen: murallas melladas y torres desmochadas."""
    out = ""
    def torre(tx, w, h, rota):
        d = f"M {tx} 0 L {tx} {-h}"
        d += (f" L {tx + w * .2} {-h - 34} L {tx + w * .38} {-h + 8} L {tx + w * .6} {-h - 58} L {tx + w * .78} {-h - 6} L {tx + w} {-h - 26}"
              if rota else "".join(f" L {tx + w * i / 5} {-h - (30 if i % 2 else 0)} L {tx + w * (i + 1) / 5} {-h - (30 if i % 2 else 0)}" for i in range(5)))
        d += f" L {tx + w} 0 Z"
        o = _p(d, piedra, 7) + _p(f"M {tx + w * .62} 0 L {tx + w * .62} {-h + 4} L {tx + w} {-h - 14} L {tx + w} 0 Z", TINTA, op=0.2)
        for j in range(3):
            o += _r(tx + w * .34, -h + 50 + j * 76, 18, 36, "#ffcf6a" if j == 1 else "#232338", 4, 9)
        return o
    out += torre(-230, 100, 210, True) + torre(130, 96, 260, False)
    out += _p("M -150 0 L -150 -130 L -118 -130 L -118 -160 L -80 -160 L -80 -126 L -40 -140 L -20 -104 L 30 -130 L 60 -160 "
              "L 100 -160 L 100 -130 L 150 -130 L 150 0 Z", mezcla(piedra, "#000000", 0.1), 7)
    out += torre(-60, 120, 320, True)
    out += _p("M -28 0 L -28 -60 Q 2 -96 32 -60 L 32 0 Z", "#1c1a2a", 6)
    for y, a, b in ((-40, -130, -60), (-90, 60, 120), (-200, -40, 10)):
        out += _p(f"M {a} {y} H {b}", borde=4, color=oscuro(piedra, .35))
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{out}</g>'


def kaer(uid, hz):
    f_ = _lienzo(uid + "k", "#232a52", "#55608e", "#b9bfd8")
    f_ += montanas(hz - 90, 5, 560, "#5a648c")
    pico = (f"M -160 {hz + 40} L 120 {hz - 250} L 300 {hz - 190} L 392 {hz - 400} L 660 {hz - 400} "
            f"L 760 {hz - 230} L 900 {hz - 290} L 1200 {hz + 40} Z")
    m = (_p(pico, "#4a4e70", 8)
         + _p(f"M 120 {hz - 250} L 210 {hz - 222} L 180 {hz - 150} Z M 392 {hz - 400} L 470 {hz - 392} L 420 {hz - 300} Z "
              f"M 900 {hz - 290} L 990 {hz - 196} L 890 {hz - 210} Z", "#e8eef8")
         + fortaleza(528, hz - 396, 0.92, uid=uid))
    return f_, m


def luz_escarcha(uid, x, base, ancho, dur, t=0.0):
    """La torre de luz helada que sube del suelo y se come el cielo."""
    gid = f"{uid}esc"
    out = (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0">'
           '<stop offset="0" stop-color="#8fe4ff" stop-opacity="0"/><stop offset="0.3" stop-color="#9fe8ff" stop-opacity="0.75"/>'
           '<stop offset="0.5" stop-color="#ffffff" stop-opacity="1"/><stop offset="0.7" stop-color="#9fe8ff" stop-opacity="0.75"/>'
           '<stop offset="1" stop-color="#8fe4ff" stop-opacity="0"/></linearGradient></defs>')
    haz = atm.brillo(uid + "h1", x, base - 520, ancho * 1.8, 900, "#8fdcff", 0.65)
    haz += f'<rect x="{f(x - ancho)}" y="-300" width="{f(ancho * 2)}" height="{f(base + 300)}" fill="url(#{gid})"/>'
    haz += f'<rect x="{f(x - ancho * .2)}" y="-300" width="{f(ancho * .4)}" height="{f(base + 300)}" fill="#ffffff" opacity="0.9">{ciclo("translate", ["-6 0", "7 0", "-6 0"], 0.7)}</rect>'
    for i in range(5):
        y = base - 80 - i * 190
        rx = ancho * (0.9 + i * 0.28)
        haz += (f'<g opacity="0.8">{ciclo("translate", ["0 0", "0 -46", "0 0"], 1.8, i * 0.3)}'
                f'<path d="M {f(x - rx)} {f(y)} Q {f(x)} {f(y + rx * .28)} {f(x + rx)} {f(y)}" fill="none" stroke="#e8fbff" '
                f'stroke-width="{f(9 - i)}" stroke-linecap="round"/></g>')
    rnd = random.Random(19)
    for i in range(-4, 5):
        h = rnd.uniform(90, 210) * (1 - abs(i) * 0.1)
        bx = x + i * ancho * .34
        haz += _p(f"M {f(bx - 34)} {f(base + 20)} L {f(bx + i * 12)} {f(base - h)} L {f(bx + 30)} {f(base + 20)} Z", "#cdf4ff", 6)
    return out + (zoom(haz, x, base, [0, t, t + 0.9, dur], ["0.2 1", "0.2 1", "1 1", "1.14 1"], dur) if t >= 0 else haz)


def cielo_escarcha(uid, hz):
    out = _lienzo(uid + "s", "#070a1e", "#14285a", "#5a86b8")
    rnd = random.Random(23)
    for _ in range(50):
        out += (f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(0, hz - 200):.0f}" r="{rnd.uniform(1, 3):.1f}" fill="#e8f6ff">'
                f'<animate attributeName="opacity" dur="{rnd.uniform(1.2, 3):.1f}s" repeatCount="indefinite" values="0.9;0.2;0.9"/></circle>')
    return out


def estallido(uid, x, y, t, dur, color="#8dff9a", r=520):
    """Destello verde de los saltos de Ciri: halo y anillos que se abren."""
    out = atm.brillo(uid, x, y, r, r, color, 0.85)
    for i, rr in enumerate((0.34, 0.52, 0.72)):
        out += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r * rr)}" fill="none" stroke="{color}" stroke-width="{14 - i * 4}" opacity="0.8"/>'
    return desde(t, zoom(out, x, y, [0, t, t + 0.55], [0.1, 0.1, 1], dur), dur, 0.12)


def estela(puntos, t, dur, color="#7dff8a", ancho=34, dibuja=0.6):
    """Trazo verde que se dibuja siguiendo el salto."""
    d = suave(puntos, cerrado=False)
    out = ""
    for w, col, op in ((ancho * 2.2, color, 0.25), (ancho, color, 0.75), (ancho * 0.3, "#f0ffe8", 1)):
        out += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(w)}" stroke-linecap="round" opacity="{op}" '
                f'stroke-dasharray="3000" stroke-dashoffset="3000">'
                f'{anima("stroke-dashoffset", [0, t, t + dibuja], [3000, 3000, 1200], dur)}</path>')
    return out


def espada(x, y, giro, s=1.0, hoja="#d8e0f0", guarda="#c9cede"):
    """Espada con la empuñadura en (x, y) y la hoja hacia arriba."""
    d = (_p("M -20 -36 L -16 -420 L 0 -468 L 16 -420 L 20 -36 Z", hoja, 7)
         + _p("M 0 -50 L 0 -430", borde=6, color="#8a94b0")
         + _p("M -76 -40 Q 0 -56 76 -40 L 70 -18 Q 0 -30 -70 -18 Z", guarda, 7)
         + _r(-13, -22, 26, 96, "#6a3a26", 7, 8) + _c(0, 92, 22, guarda, 7))
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{d}</g>'


def brillo_filo(x, y, t, dur, s=1.0):
    d = f"M 0 -{60 * s} Q 0 0 {44 * s} 0 Q 0 0 0 {60 * s} Q 0 0 -{44 * s} 0 Q 0 0 0 -{60 * s} Z"
    return (f'<g transform="translate({f(x)} {f(y)})">'
            + desde(t, zoom(_p(d, "#ffffff"), 0, 0, [0, t, t + 0.18, t + 0.6], [0.1, 0.1, 1.3, 0.55], dur), dur, 0.1)
            + "</g>")


# ================================================================== monturas

def caballo(x, y, s, pelaje="#8a4626", crin="#3a1c10", periodo=0.52, hueso=False, quieto_=False,
            manta="#7a2f2a", borde=6, mirando=1, ligero=False):
    """Caballo de perfil; `y` es el suelo. Devuelve (detrás del jinete, delante)."""
    def pata(cx, cy, amp, desf, color):
        d = f"M {cx - 17} {cy} L {cx - 6} {cy + 62} L {cx - 9} {cy + 112} L {cx + 11} {cy + 114} L {cx + 9} {cy + 60} L {cx + 19} {cy} Z"
        casco = f"M {cx - 11} {cy + 108} L {cx + 13} {cy + 108} L {cx + 19} {cy + 128} L {cx - 13} {cy + 128} Z"
        giro = "" if quieto_ else ciclo("rotate", [f"{-amp} {cx} {cy}", f"{amp} {cx} {cy}", f"{-amp} {cx} {cy}"],
                                        periodo, desf)
        extra = _p(f"M {cx} {cy + 8} L {cx + 1} {cy + 60} L {cx + 1} {cy + 108}", borde=6, color="#dfe6ee") if hueso else ""
        return f"<g>{giro}{_p(d, color, borde)}{_p(casco, '#140c10', borde)}{extra}</g>"

    lejos = oscuro(pelaje, 0.35)
    atras = pata(-78, -124, 24, 0.0, lejos) + pata(74, -122, 24, periodo * .5, lejos)
    mece = "" if quieto_ else ciclo("rotate", ["-6 -110 -160", "10 -110 -160", "-6 -110 -160"], periodo)
    atras += f"<g>{mece}{_p('M -112 -168 C -176 -176 -200 -106 -182 -40 C -164 -96 -138 -104 -114 -130 Z', crin, borde)}</g>"
    cuerpo_ = ("M -118 -158 C -112 -196 -60 -192 -20 -180 C 20 -168 50 -186 76 -190 C 110 -188 130 -160 120 -130 "
               "C 108 -100 60 -104 10 -100 C -40 -96 -100 -92 -116 -122 Z")
    cuello = "M 62 -176 C 96 -214 112 -250 136 -268 L 168 -244 C 150 -216 144 -170 114 -134 Z"
    cabeza = "M 130 -268 C 144 -288 168 -282 184 -262 L 222 -218 C 232 -204 220 -190 204 -194 L 168 -218 C 150 -228 132 -244 130 -268 Z"
    tronco = (_p(cuello, pelaje, borde) + _p(cuerpo_, pelaje, borde) + _p(cabeza, pelaje, borde)
              + _p("M 142 -274 L 144 -310 L 164 -278 Z", pelaje, borde)
              + _p("M 136 -272 C 106 -264 86 -226 54 -192 L 70 -198 L 66 -184 C 96 -198 118 -224 134 -246 Z", crin, borde))
    if hueso:
        marfil = "#dfe6ee"
        tronco += "".join(_p(f"M {cx} -172 Q {cx + 20} -140 {cx + 2} -108", borde=9, color=marfil) for cx in range(-70, 70, 28))
        tronco += _p("M -96 -168 Q -20 -186 84 -178 M 82 -184 L 144 -256", borde=10, color=marfil)
        tronco += _p("M 140 -270 C 158 -282 176 -266 190 -248 L 216 -214 L 204 -204 L 172 -230 C 154 -236 142 -252 140 -270 Z", marfil, 4)
        tronco += _c(166, -250, 11, "#0c1018") + _c(166, -250, 5, "#9af0ff")
    else:
        tronco += (_p("M 184 -262 L 222 -218 C 232 -204 220 -190 204 -194 L 190 -202 Z", "#e8d8c4", 4)
                   + _c(170, -252, 7, TINTA) + _c(172, -255, 2.4, "#ffffff")
                   + _p("M 204 -206 Q 150 -186 60 -200", borde=5, color="#2a160c"))
        tronco += _p("M -40 -186 Q 6 -198 50 -186 L 44 -136 L -34 -138 Z", manta, borde)
        tronco += _p("M -26 -190 Q 8 -206 40 -190 L 34 -174 L -20 -174 Z", "#4a2a18", borde)
    delante = pata(-92, -122, 26, periodo * .12, pelaje) + pata(90, -124, 26, periodo * .62, pelaje)
    bote = "" if quieto_ else ciclo("translate", ["0 0", "0 -10", "0 0"], periodo)
    pre = f'<g transform="translate({f(x)} {f(y)}) scale({f(s * mirando)} {f(s)})">'
    return pre + atras + "</g>", pre + f"{delante}<g>{bote}{tronco}</g></g>", bote


MONTADO = Pose(pierna_a=((14, 64), (6, -12)), pierna_b=((14, 64), (6, -12)), brazo_a=((12, 26), (6, 78)),
               brazo_b=((12, 26), (6, 78)), mano_a="puno", mano_b="puno", torso=12)


def montado(uid, dur, p, x, y, s, expr="determinacion", periodo=0.52, giro=62, pose=MONTADO, **k):
    """Un jinete del rig sentado en `caballo(x, y, s)`."""
    a = Actor(p, pose, Vista(giro=giro), expr, parpadeos=(1.6,), respira=False, **k)
    esq = a.esqueleto()
    sr = s * 0.46
    pelvis = esq.xy(esq.pelvis)
    enc = Encuadre(x - 2 * s - pelvis[0] * sr, y - 188 * s - pelvis[1] * sr, sr)
    bote = "" if not periodo else ciclo("translate", ["0 0", f"0 {f(-10 * s)}", "0 0"], periodo)
    return f"<g>{bote}{cuerpo(uid, dur, a, enc)}</g>"


# =================================================================== planos

def S001():
    """Gancho: Geralt galopa sobre Sardinilla por un campo en guerra; recuerda a su hija."""
    u, dur = "S001", DUR["S001"]
    hz = 930
    f_ = _lienzo(u, "#2a1430", "#8a2e2c", "#f08a3a") + atm.brillo(u + "i", 800, hz - 100, 620, 420, "#ffb24a", 0.8)
    f_ += montanas(hz - 90, 17, 260, "#5a2a3e", "#c98a86")
    m = ""
    for i, x in enumerate((-60, 130, 760, 930)):
        h = 130 + (i % 2) * 60
        m += _p(f"M {x} {hz} V {hz - h} L {x + 80} {hz - h - 110} L {x + 160} {hz - h} V {hz} Z", "#2a1424", 7)
        m += _p(f"M {x + 40} {hz - h - 20} q 30 -90 60 -40 q 30 -50 40 40 Z", "#ff8a2a", 5)
        m += atm.humo(u + str(i), x + 90, hz - h - 90, "#1e1420", 5, 460, 3.0, 1.5)
    rnd = random.Random(4)
    for _ in range(11):
        x, h, giro = rnd.uniform(0, W), rnd.uniform(90, 200), rnd.uniform(-24, 24)
        m += (f'<g transform="translate({f(x)} {hz + 46}) rotate({f(giro)})">' + _p(f"M 0 0 V {f(-h)}", borde=9, color="#1c0e18")
              + _p(f"M -8 {f(-h)} L 0 {f(-h - 30)} L 8 {f(-h)} Z", "#c9cede", 4) + "</g>")
    for x, c in ((250, "#2c4a8a"), (690, "#1c1420")):
        m += _p(f"M {x} {hz + 20} V {hz - 260}", borde=12)
        m += _p(f"M {x} {hz - 260} q 50 -26 96 0 t 60 4 l -26 40 l 30 34 q -60 -22 -90 4 t -70 4 Z", c, 6)
    m += suelo(hz, "#4a2420", 12, 14) + suelo(1150, "#38181c", 13, 18) + suelo(1360, "#24101a", 14, 26)
    atras, delante, _ = caballo(470, 1240, 1.95, periodo=0.5)
    jinete = montado(u + "g", dur, GERALT, 470, 1240, 1.95, "determinacion", 0.5, borde="#ffb060", luz=1)
    polvo_ = ""
    for i in range(12):
        per = 0.6 + (i % 5) * 0.12
        polvo_ += (f'<circle cx="260" cy="1200" r="12" fill="#c98a5a" opacity="0"><animate attributeName="cx" dur="{f(per)}s" '
                   f'begin="{f(-i * .11)}s" repeatCount="indefinite" values="{250 + i * 14};{-20 + i * 9}"/>'
                   f'<animate attributeName="cy" dur="{f(per)}s" begin="{f(-i * .11)}s" repeatCount="indefinite" values="1205;{1100 + i * 7}"/>'
                   f'<animate attributeName="r" dur="{f(per)}s" begin="{f(-i * .11)}s" repeatCount="indefinite" values="10;52"/>'
                   f'<animate attributeName="opacity" dur="{f(per)}s" begin="{f(-i * .11)}s" repeatCount="indefinite" values="0.85;0"/></circle>')
    galope = mov(sombra(480, 1244, 380) + polvo_ + atras + delante + jinete, [0, 0.7, dur], ["-260 0", "-10 0", "70 -6"], dur, LLEGA)
    # el recuerdo de la niña, cuando la voz llega a «su hija adoptiva»
    t = 2.45
    cx, cy = 290, 390
    nina = quieto(CIRI_NINA, POSES["de_pie"], -8, "feliz", parpadeos=(3.4,))
    esq = nina.esqueleto()
    enc = encuadrar("primer", esq, x=cx, ajuste=0.36, dy=cy - 340)
    recuerdo = (atm.brillo(u + "r", cx, cy, 300, 300, "#d8ffe0", 0.7)
                + f'<defs><clipPath id="{u}burb"><circle cx="{cx}" cy="{cy}" r="160"/></clipPath></defs>'
                + f'<g clip-path="url(#{u}burb)">' + _r(cx - 170, cy - 170, 340, 340, "#8ab8c4")
                + cuerpo(u + "n", dur, nina, enc) + "</g>"
                + _c(cx, cy, 160, "none", 16) + _c(cx, cy, 160, "none", 7, color="#eafff0"))
    recuerdo = desde(t, zoom(recuerdo, cx, cy, [0, t, t + 0.35, t + 0.55], [0.3, 0.3, 1.1, 1], dur), dur, 0.2)
    return Plano(u, dur, capas(f_, m), actores=[(galope, None), (recuerdo, None)],
                 atmosfera=atm.polvo(1, 50, "#ffb050", 200, 1400, 0.95), vineta=0.6, foco=(470, 900), t_foto=3.6)


def bosque_niebla(uid, hz, tono=("#141c30", "#2c4452", "#6a8a8c")):
    f_ = _lienzo(uid + "b", *tono) + atm.brillo(uid + "bl", 780, 340, 300, 300, "#d8f0e8", 0.6) + _c(780, 340, 66, "#dcece4")
    m = pinos(31, hz - 60, 520, "#32505a", 11) + atm.niebla(uid, 2, hz - 120, "#9ab8b8", 0.5)
    m += pinos(32, hz + 60, 640, "#1c3038", 6, -200, 300) + pinos(33, hz + 70, 700, "#1c3038", 5, 760, 1240)
    m += suelo(hz + 40, "#1a2a28", 5, 20)
    return f_, m


def S002():
    """Geralt, brujo: contrapicado desenvainando la espada de plata ante un monstruo."""
    u, dur = "S002", DUR["S002"]
    f_, m = bosque_niebla(u, 960)
    # el monstruo que acecha detrás
    bicho = (_p("M 560 1080 C 540 800 620 640 700 600 L 640 440 L 760 560 Q 820 540 870 560 L 990 420 L 940 610 "
                "C 1060 680 1110 860 1090 1080 Z", "#0e1018", 8)
             + _p("M 690 790 L 740 850 L 772 806 L 812 870 L 850 808 L 884 860 L 940 790 Q 880 930 800 925 Q 730 920 690 790 Z", "#d8e0d0", 6))
    for x in (738, 872):
        bicho += (atm.brillo(u + f"o{x}", x, 690, 80, 60, "#ff5a3a", 0.9)
                  + f'<g>{_p(f"M {x - 30} 672 L {x + 30} 692 Q {x} 722 {x - 30} 672 Z" if x < 800 else f"M {x + 30} 672 L {x - 30} 692 Q {x} 722 {x + 30} 672 Z", "#ffb23a", 6)}</g>')
    bicho = desde(0.5, mov(bicho, [0, 0.5, 2.2], ["60 90", "60 90", "0 0"], dur, LLEGA), dur, 0.7)
    base = POSES["decidido"].con(brazo_a=((20, 6), (14, 30)), brazo_b=((66, 20), (168, 10)), mano_b="puno",
                                 cabeza_baja=6, cabeza_giro=10)
    saca = base.con(brazo_b=((40, 50), (70, 70)), brazo_a=((24, 30), (-30, 66)), cabeza_baja=8, cabeza_giro=-6)
    a = Actor(GERALT, base, Vista(giro=-14), "neutral", borde="#a8f0e0", luz=1, parpadeos=(2.6,),
              claves=[(0.2, {}), (0.9, {"pose": saca, "expresion": "determinacion"}), (2.6, {}),
                      (dur, {"pose": saca.con(cabeza_baja=10)})])
    enc = encuadrar("contrapicado", a.esqueleto(), x=380, ajuste=0.84, dy=230)
    mano = enc.punto(a.esqueleto().marca("mano_b"))
    hoja = espada(mano[0], mano[1], 22, 1.0)
    hoja = desde(0.62, mov(hoja, [0, 0.62, 1.0], ["-60 -150", "-60 -150", "0 0"], dur, LLEGA), dur, 0.1)
    return Plano(u, dur, capas(f_, m), detras=bicho, actores=[(a, enc)],
                 delante=hoja + brillo_filo(mano[0] + 130, mano[1] - 320, 1.2, dur, 1.2),
                 atmosfera=atm.niebla(u + "n", 7, 1360, "#a8c8c0", 0.45, 5) + atm.polvo(2, 26, "#c8f0e0", 300, 1300, 0.6),
                 rotulos=[rotulo("GERALT DE RIVIA", 300, 76, t=0.3)], vineta=0.66, foco=(440, 800), t_foto=2.4)


def ojo_gato(uid, cx, cy, lado, dur):
    """Ojo de brujo en gran detalle: iris ámbar y pupila que se estrecha."""
    d = (f"M {cx - 166} {cy + 6} C {cx - 100} {cy - 92} {cx + 60} {cy - 100} {cx + 166} {cy - 16} "
         f"C {cx + 80} {cy + 92} {cx - 90} {cy + 96} {cx - 166} {cy + 6} Z")
    if lado > 0:
        d = (f"M {cx - 166} {cy - 16} C {cx - 60} {cy - 100} {cx + 100} {cy - 92} {cx + 166} {cy + 6} "
             f"C {cx + 90} {cy + 96} {cx - 80} {cy + 92} {cx - 166} {cy - 16} Z")
    pupila = (f'<ellipse cx="{cx}" cy="{cy}" rx="44" ry="70" fill="{TINTA}">'
              f'{anima("rx", [0, 0.15, 0.75, 2.2, 2.6], [44, 44, 11, 11, 20], dur)}</ellipse>')
    iris = (_c(cx, cy, 80, "#f2b41c", 7) + _c(cx, cy, 58, "#ffd84a")
            + "".join(_p(f"M {f(cx + 46 * math.cos(a))} {f(cy + 46 * math.sin(a))} L {f(cx + 76 * math.cos(a))} {f(cy + 76 * math.sin(a))}",
                         borde=5, color="#b87a0a") for a in [i * math.pi / 7 for i in range(14)])
            + pupila + _c(cx - 30, cy - 34, 17, "#ffffff") + _c(cx + 26, cy + 28, 7, "#ffffff"))
    ceja = (f"M {cx - lado * 190} {cy - 118} Q {cx} {cy - 190} {cx + lado * 176} {cy - 88} "
            f"L {cx + lado * 166} {cy - 54} Q {cx} {cy - 130} {cx - lado * 182} {cy - 82} Z")
    ojo = (f'<defs><clipPath id="{uid}oj{lado + 1}"><path d="{d}"/></clipPath></defs>' + _p(d, "#f8f2e6", 9)
           + f'<g clip-path="url(#{uid}oj{lado + 1})">{iris}</g>' + _p(d, borde=14) + _p(ceja, "#eceae2", 8))
    return ojo


def S003():
    """Detalle: ojos de gato arriba, las dos espadas que se cruzan abajo."""
    u, dur = "S003", DUR["S003"]
    piel = GERALT.piel
    banda = _r(-160, 220, W + 320, 450, piel)
    banda += _p("M 500 220 L 470 670 L 1200 670 L 1200 220 Z", oscuro(piel, 0.0))
    banda += _p("M 512 340 Q 484 480 440 560 Q 500 588 540 556", borde=9, color=oscuro(piel, 0.42))
    ojos = ojo_gato(u, 290, 470, -1, dur) + ojo_gato(u, 734, 470, 1, dur)
    cicatriz = _p("M 706 262 L 734 366 M 752 560 L 772 646", borde=13, color="#a85a48")
    pelo = (_p("M -40 220 L 1064 220 L 1064 330 Q 1010 262 940 270 Q 970 230 860 232 L 200 232 Q 90 240 130 290 Q 40 270 -40 350 Z", "#eceae2", 9)
            + _p("M 100 232 Q 60 300 30 420 Q 20 300 -40 380 L -40 220 Z", "#eceae2", 8))
    marco = _r(-160, 214, W + 320, 12, TINTA) + _r(-160, 664, W + 320, 16, TINTA)
    cara_ = zoom(banda + ojos + cicatriz + pelo, 512, 470, [0, 0.5, dur], [1.18, 1.0, 1.06], dur) + marco
    f_ = _lienzo(u, "#0c0a18", "#2a1c34", "#12101e") + atm.brillo(u + "a", 512, 960, 520, 380, "#f2b41c", 0.4)
    t = 1.5
    acero = mov(espada(300, 1130, 40, 1.0, "#c4ccdc", "#c9a45a"), [0, t, t + 0.35], ["-760 420", "-760 420", "0 0"], dur, LLEGA)
    plata = mov(espada(724, 1130, -40, 1.0, "#f0f6ff", "#d8deee"), [0, t + 0.15, t + 0.5], ["760 420", "760 420", "0 0"], dur, LLEGA)
    armas = (desde(t, acero + plata, dur, 0.1)
             + brillo_filo(512, 880, t + 0.55, dur, 2.0) + desde(t + 0.75, escribir([_medallon(512, 1120, 8, 1, 2.6)]), dur, 0.3))
    return Plano(u, dur, capas(f_), detras=cara_, actores=[(armas, None)],
                 atmosfera=destello(t + 0.52, dur, "#fff4d0", 0.45) + atm.polvo(3, 30, "#ffd27a", 700, 1400, 0.8),
                 vineta=0.5, camara=1, foco=(512, 600), t_foto=2.9)


def S004():
    """Hace años: Geralt entrena a la pequeña Ciri en Kaer Morhen; su poder despierta."""
    u, dur = "S004", DUR["S004"]
    f_, m = kaer(u, 880)
    m += suelo(880, "#c9cfe4", 9, 16) + pino(40, 940, 320, "#2c3c50", True) + pino(990, 960, 380, "#2c3c50", True)
    m += suelo(1180, "#dfe4f4", 10, 24)
    t = 2.55
    guardia = POSES["de_pie"].con(pierna_a=((10, 30), (4, -40)), pierna_b=((10, 62), (4, -30)), torso=14, cabeza_baja=12,
                                  brazo_a=((18, 26), (20, 76)), brazo_b=((28, 44), (50, 74)), mano_b="abierta")
    g = Actor(GERALT, guardia, Vista(giro=44), SERENO, mirada=(0.4, 0.3), parpadeos=(1.4,), luz=1,
              claves=[(0.3, {}), (1.0, {"pose": guardia.con(brazo_b=((40, 50), (76, 66)), cabeza_baja=6)}),
                      (t + 0.2, {}), (t + 0.8, {"pose": guardia.con(torso=2, cabeza_baja=2), "expresion": "sorpresa"})])
    ataca = POSES["de_pie"].con(pierna_a=((14, -10), (10, -16)), pierna_b=((14, 30), (10, 4)), torso=8,
                                brazo_a=((20, 30), (30, 76)), brazo_b=((60, 30), (150, 20)), mano_a="puno", mano_b="puno")
    golpe = ataca.con(brazo_b=((44, 66), (68, 80)), torso=18)
    n = Actor(CIRI_NINA, ataca, Vista(giro=-42), "determinacion", parpadeos=(2.0,), luz=1,
              claves=[(0.25, {}), (0.6, {"pose": golpe}), (1.05, {"pose": ataca}), (1.45, {"pose": golpe}),
                      (1.9, {"pose": ataca}), (t, {}), (t + 0.5, {"pose": golpe.con(torso=4), "expresion": "sorpresa"})])
    enc_g, enc_n = Encuadre(300, 1270, 0.94), Encuadre(706, 1270, 0.92)

    def palo(uid_):
        tramos = [(0.0, ataca), (0.25, ataca), (0.6, golpe), (1.05, ataca), (1.45, golpe), (1.9, ataca), (t, ataca),
                  (t + 0.5, golpe.con(torso=4))]
        pos, ang = [], []
        for tt, pose in tramos:
            esq = n.esqueleto(dict(pose=pose, expresion="neutral", mirada=(0, 0)))
            q = enc_n.punto(esq.marca("mano_b"))
            pos.append(f"{f(q[0])} {f(q[1])}")
            ang.append("-20" if pose is ataca else "-86")
        ts = [tt for tt, _ in tramos]
        madera = _p("M -9 20 L -8 -190 Q 0 -206 8 -190 L 9 20 Z", "#b9874e", 6) + _r(-34, -18, 68, 16, "#8a5a30", 6, 6)
        return (f'<g>{transforma("translate", ts, pos, dur)}<g>{transforma("rotate", ts, ang, dur)}{madera}</g></g>')

    mano = enc_n.punto(n.esqueleto().marca("pecho"))
    poder = (estallido(u + "v", mano[0], mano[1], t, dur, "#7dff9a", 340) + desde(t + 0.1, chispas(7, mano[0], mano[1] - 40, 220, 280, 22), dur))
    escena = (sombra(300, 1272, 170) + sombra(706, 1272, 120) + cuerpo(u + "g", dur, g, enc_g) + poder
              + cuerpo(u + "n", dur, n, enc_n) + palo(u))
    return Plano(u, dur, capas(f_, m), actores=[(escena, None)],
                 atmosfera=nieve(4, 60, dur=7) + destello(t, dur, "#d8ffd8", 0.55), vineta=0.55, foco=(560, 900), t_foto=3.7)


def espectro(uid, dur, x, y, s, giro=0, pose=None, penumbra=0.0, fase=0.0):
    pose = pose or POSES["decidido"]
    a = Actor(CAZADOR, pose, Vista(giro=giro), "neutral", parpadeos=(), fase=fase, penumbra=penumbra)
    return cuerpo(uid, dur, a, Encuadre(x, y, s))


def jinete_hueso(uid, dur, x, y, s, periodo=0.6, mirando=1, con_espada=False):
    atras, delante, _ = caballo(x, y, s, pelaje="#1c2434", crin="#9ac8e0", periodo=periodo, hueso=True, mirando=mirando)
    a = Actor(CAZADOR, MONTADO, Vista(giro=62 * mirando), "neutral", parpadeos=(), respira=False)
    esq = a.esqueleto()
    sr = s * 0.46
    pelvis = esq.xy(esq.pelvis)
    enc = Encuadre(x - 2 * s * mirando - pelvis[0] * sr, y - 188 * s - pelvis[1] * sr, sr)
    bote = ciclo("translate", ["0 0", f"0 {f(-10 * s)}", "0 0"], periodo)
    return atras + delante + f"<g>{bote}{cuerpo(uid, dur, a, enc)}</g>"


def S005():
    """Ciri, ya mayor, huye por el bosque; la escarcha y los jinetes vienen detrás."""
    u, dur = "S005", DUR["S005"]
    f_, m = bosque_niebla(u, 940, ("#0a1228", "#1e3a5c", "#6aa0b8"))
    lejos = atm.brillo(u + "h", 800, 760, 420, 330, "#9ae8ff", 0.75)
    lejos += jinete_hueso(u + "j", dur, 800, 1010, 1.12, 0.55, -1) + jinete_hueso(u + "k", dur, 185, 860, 0.72, 0.6, 1)
    lejos = desde(0.35, mov(lejos, [0, 0.35, dur], ["120 0", "120 0", "-40 16"], dur, "0.2 0.4 0.6 1"), dur, 0.5)
    a1 = POSES["correr"]
    a2 = a1.con(brazo_a=a1.brazo_b, brazo_b=a1.brazo_a, pierna_a=a1.pierna_b, pierna_b=a1.pierna_a)
    mira = 62
    a = Actor(CIRI, a1, Vista(giro=20), JADEO, borde="#a8f0ff", luz=1, parpadeos=(1.9,),
              pasos=1, claves=[(0.28, {"pose": a2}), (0.56, {"pose": a1}), (0.84, {"pose": a2}),
                      (1.25, {"pose": a2.con(cabeza_giro=mira), "mirada": (0.9, 0), "expresion": "miedo"}),
                      (1.6, {"pose": a1.con(cabeza_giro=mira)}),
                      (2.0, {"pose": a2, "mirada": (0, 0), "expresion": JADEO}), (2.4, {"pose": a1}),
                      (2.8, {"pose": a2}), (3.2, {"pose": a1}), (3.6, {"pose": a2}), (4.0, {"pose": a1})])
    enc = encuadrar("americano", a.esqueleto(), x=450, ajuste=0.84, dy=190)
    llega = transforma("translate", [0, 0.6, dur], ["-90 -20", "30 0", "10 14"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), detras=lejos, actores=[(a, enc, llega)],
                 atmosfera=nieve(9, 46, dur=3.4, viento=-260) + atm.niebla(u + "n", 4, 1380, "#bfeaff", 0.55, 5),
                 vineta=0.62, foco=(480, 760), t_foto=1.7)


def portal_hielo(uid, x, y, rx, ry):
    out = atm.brillo(uid, x, y, rx * 1.5, ry * 1.4, "#7fe0ff", 0.85) + _e(x, y, rx * .7, ry * .7, "#e8fcff", 0, 0.75)
    for i, k in enumerate((1.0, 0.82, 0.62)):
        out += (f'<g transform="translate({f(x)} {f(y)}) scale(1 {f(ry / rx)})"><g>{ciclo("rotate", ["0", "180", "360"], 5 - i, curvas="0 0 1 1")}'
                f'<circle r="{f(rx * k)}" fill="none" stroke="#bff0ff" stroke-width="{16 - i * 3}" stroke-linecap="round" '
                f'stroke-dasharray="{f(rx * k * 1.2)} {f(rx * k * .5)}"/></g></g>')
    return out


def S006():
    """El ejército de espectros sale de su portal; su jefe, en primer término."""
    u, dur = "S006", DUR["S006"]
    f_ = _lienzo(u, "#040714", "#0e1c3c", "#2c5a7c") + portal_hielo(u + "p", 512, 640, 400, 440)
    m = montanas(1000, 61, 240, "#14223c", "#7aa8c8") + suelo(990, "#1a2c48", 61, 14)
    tropa = f'<defs><g id="{u}sol">{espectro(u + "t", dur, 0, 0, 1.0)}</g></defs>'
    for fila, (y, sc, n) in enumerate(((990, 0.34, 9), (1045, 0.44, 6))):
        for i in range(n):
            x = 60 + i * (910 / (n - 1)) + (fila * 17)
            t = 0.15 + abs(i - n // 2) * 0.12 + fila * 0.2
            uno = f'<g transform="translate({f(x)} {y}) scale({sc})"><use href="#{u}sol"/></g>'
            tropa += desde(t, mov(uno, [0, t, dur], ["0 -30", "0 -30", "0 30"], dur), dur, 0.35)
    guardias = (jinete_hueso(u + "l", dur, 150, 1200, 1.0, 1.1, 1) + jinete_hueso(u + "r", dur, 890, 1200, 1.0, 1.2, -1))
    pose = POSES["decidido"].con(brazo_b=((40, 26), (110, 40)), mano_b="puno", brazo_a=((24, 0), (12, 12)),
                                 pierna_a=((17, 0), (10, 0)), pierna_b=((17, 0), (10, 0)))
    alza = pose.con(brazo_b=((64, 30), (158, 20)), cabeza_baja=-4)
    a = Actor(CAZADOR, pose, Vista(giro=-6), "neutral", parpadeos=(), borde="#9ae8ff", luz=1,
              claves=[(0.5, {}), (1.2, {"pose": alza}), (3.0, {}), (dur, {"pose": alza.con(cabeza_baja=8)})])
    enc = encuadrar("contrapicado", a.esqueleto(), x=500, ajuste=0.74, dy=330)
    mano = [enc.punto(a.esqueleto(dict(pose=p, expresion="neutral", mirada=(0, 0))).marca("mano_b")) for p in (pose, alza)]
    hoja = (f'<g>{transforma("translate", [0, 0.5, 1.2], [f"{f(mano[0][0])} {f(mano[0][1])}"] * 2 + [f"{f(mano[1][0])} {f(mano[1][1])}"], dur)}'
            + espada(0, 0, 14, 0.78, "#bfefff", "#5a6a94") + "</g>")
    sube = transforma("translate", [0, 0.8, dur], ["0 90", "0 0", "0 -14"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), detras=tropa + guardias, actores=[(a, enc, sube)], delante=hoja,
                 atmosfera=nieve(6, 70, "#d8f4ff", 4.0, 120) + atm.niebla(u + "n", 5, 1330, "#9ad8f0", 0.6, 6),
                 rotulos=[rotulo("LA CACERÍA SALVAJE", 300, 70, color="#ffffff", caja="#2f6f9c", t=0.4)],
                 vineta=0.66, foco=(512, 700), t_foto=2.4)


def S007():
    """Ciri salta entre tres mundos dejando una estela verde; una mano espectral la busca."""
    u, dur = "S007", DUR["S007"]
    f_ = _lienzo(u, "#0c1024", "#0c1024")
    # mundo 1: desierto de dos soles; mundo 2: isla nevada; mundo 3: ciudad del futuro
    a = (_r(-160, 200, 1350, 420, "#f2a24a") + _c(220, 420, 58, "#ffe6a0") + _c(350, 370, 30, "#fff4d0")
         + _p("M -160 560 Q 200 470 520 560 T 1190 540 L 1190 640 L -160 640 Z", "#c8702e", 7)
         + _p("M 700 540 L 790 400 L 880 540 Z", "#a8562a", 7))
    b = (_r(-160, 620, 1350, 420, "#8ab8dc") + montanas(1010, 71, 330, "#4a6a90") + _r(-160, 970, 1350, 80, "#2c4a72", 6))
    c = _r(-160, 1040, 1350, 700, "#2a1450") + esc.edificios(1500, 77, 130, 380, "#4a2478", "#5affee", 0.34)
    c += _c(830, 1140, 60, "#ff6ad0")
    mundos = (mov(a, [0, 0.5], ["-1100 0", "0 0"], dur, LLEGA) + mov(b, [0, 0.5], ["1100 0", "0 0"], dur, LLEGA)
              + mov(c, [0, 0.5], ["-1100 0", "0 0"], dur, LLEGA)
              + _p("M -160 640 L 1190 590 M -160 1010 L 1190 1070", borde=22))
    salta = Pose(brazo_a=((76, 30), (120, 40)), brazo_b=((60, -20), (40, 10)), mano_a="abierta", mano_b="puno",
                 pierna_a=((10, 62), (6, -40)), pierna_b=((14, -34), (10, -70)), torso=16)
    ciri = Actor(CIRI, salta, Vista(giro=34), "determinacion", parpadeos=(), borde="#a8ffb0", luz=1, respira=True,
                 claves=[(1.6, {}), (2.2, {"pose": salta.con(brazo_a=((90, 40), (150, 20)), cabeza_giro=-24), "mirada": (-0.6, 0)})])
    pasos = [(230, 560, 0.3), (720, 900, 0.34), (430, 1190, 0.62)]
    escena = estela([(-60, 470), (230, 470), (520, 640), (720, 790), (640, 940), (430, 970), (400, 1040)], 0.55, dur, dibuja=1.3)
    # las dos huellas fantasma de los saltos anteriores
    for i, (x, y, s) in enumerate(pasos[:2]):
        fig = cuerpo(f"{u}f{i}", dur, Actor(CIRI, salta, Vista(giro=34), "determinacion", parpadeos=()), Encuadre(x, y, s))
        t = 0.6 + i * 0.55
        escena += desde(t, estallido(f"{u}e{i}", x, y - 130, t, dur, "#8dff9a", 190) + f'<g opacity="0.75">{fig}</g>', dur, 0.15)
    t = 1.75
    x, y, s = 420, 1250, 0.86
    principal = cuerpo(u + "c", dur, ciri, Encuadre(x, y, s))
    escena += estallido(u + "e", x, 960, t, dur, "#8dff9a", 390) + desde(t, zoom(principal, x, 960, [0, t, t + 0.4], [0.5, 0.5, 1], dur), dur, 0.2)
    escena += desde(t, chispas(12, x, 950, 260, 300, 24), dur)
    return Plano(u, dur, capas(f_), detras=mundos, actores=[(escena, None)],
                 atmosfera=destello(t, dur, "#d8ffd8", 0.5), vineta=0.45, foco=(512, 800), t_foto=3.0)


def S008():
    """Gran general: Geralt sigue el rastro verde por el pantano y después por la ciudad."""
    u, dur = "S008", DUR["S008"]
    t = 1.8
    hz = 870
    escenas = pantano(u, hz) + desde(t, ciudad(u, hz), dur, 0.35)
    atras, delante, _ = caballo(0, 0, 0.82, periodo=1.1)
    andar = POSES["caminar"].con(cabeza_baja=14, brazo_a=((8, -20), (8, 0)))
    g = Actor(GERALT, andar, Vista(giro=66), ALERTA, mirada=(0.5, 0.6), parpadeos=(1.2,), luz=1, pasos=1,
              claves=[(i * 0.45, {"pose": andar.espejo() if i % 2 else andar}) for i in range(1, 9)])
    pareja = (sombra(0, 0, 170) + atras + delante + sombra(240, 40, 90)
              + cuerpo(u + "g", dur, g, Encuadre(245, 40, 0.56)))
    pareja = f'<g transform="scale(1.2)">{pareja}</g>'
    paso = f'<g>{transforma("translate", [0, dur], ["285 1160", "400 1170"], dur, "0.3 0.2 0.7 0.8")}{pareja}</g>'
    rastro = ""
    rnd = random.Random(5)
    for i in range(10):
        x, y = 760 + i * 24 + rnd.uniform(-8, 8), 1215 - i * 32 + (i % 2) * 22
        r = 1 - i * 0.06
        huella = (atm.brillo(f"{u}h{i}", x, y, 62 * r, 34 * r, "#7dff9a", 0.95)
                  + _e(x, y, 17 * r, 9 * r, "#e8ffe0") + _e(x + 20 * r, y - 5, 6 * r, 5 * r, "#e8ffe0"))
        rastro += desde(0.1 + i * 0.16, huella, dur, 0.25)
    return Plano(u, dur, capas(escenas), detras=rastro, actores=[(paso, None)],
                 delante=desde(0.6, chispas(13, 880, 960, 80, 160, 14), dur),
                 atmosfera=atm.niebla(u + "n", 8, 1290, "#c8e0b0", 0.35, 5) + destello(t, dur, "#e8ffd8", 0.4),
                 vineta=0.55, foco=(560, 950), t_foto=1.45)


def isla_nevada(uid, hz):
    f_ = _lienzo(uid + "i", "#2c3a66", "#7a8ab4", "#e8c8b8")
    f_ += montanas(hz - 10, 81, 470, "#56688e")
    mar = _r(-160, hz - 10, W + 320, 900, "#33567c", 6)
    rnd = random.Random(82)
    for _ in range(30):
        x, y = rnd.uniform(0, W), rnd.uniform(hz + 20, 1500)
        mar += (f'<path d="M {f(x - 30)} {f(y)} q 30 -14 60 0" fill="none" stroke="#a8c8e8" stroke-width="5" stroke-linecap="round" '
                f'opacity="0.6">{ciclo("translate", ["-14 0", "16 3", "-14 0"], rnd.uniform(2, 3.4))}</path>')
    acantilado = (_p(f"M 420 {hz + 70} L 520 {hz - 150} L 610 {hz - 130} L 690 {hz - 300} L 820 {hz - 250} L 900 {hz - 340} "
                     f"L 1200 {hz - 180} L 1200 {hz + 90} Z", "#46506e", 8)
                  + _p(f"M 520 {hz - 150} L 610 {hz - 130} L 690 {hz - 300} L 820 {hz - 250} L 900 {hz - 340} L 1200 {hz - 180} "
                       f"L 1200 {hz - 130} L 900 {hz - 270} L 810 {hz - 200} L 700 {hz - 240} L 620 {hz - 80} L 540 {hz - 100} Z", "#eef2fb", 6)
                  + pinos(83, hz - 260, 130, "#24384a", 4, 700, 1100, True)
                  + casa(760, hz + 20, 130, 90, "#8a6a52", "#d8dcea", 80))
    muelle = _p(f"M 470 {hz + 76} L 800 {hz + 60} L 800 {hz + 96} L 470 {hz + 112} Z", "#7a5434", 7)
    muelle += "".join(_r(x, hz + 100, 22, 90, "#5a3a24", 6) for x in (490, 610, 730))
    return f_, mar + acantilado + muelle


def S009():
    """Sobre el hombro: llega a la isla y ella se le escapa en un destello."""
    u, dur = "S009", DUR["S009"]
    f_, m = isla_nevada(u, 830)
    t = 1.25
    x, y, s = 640, 910, 0.4
    ella = quieto(CIRI, POSES["correr"], 130, "miedo")
    figura_ = cuerpo(u + "c", dur, ella, Encuadre(x, y, s))
    vision = (desde(0, figura_, dur, 0.2, hasta=t)
              + estallido(u + "e", x, y - 150, t - 0.15, dur, "#8dff9a", 260)
              + estela([(x, y - 140), (x + 100, y - 240), (x + 230, y - 250), (x + 420, y - 400)], t, dur, ancho=26)
              + desde(t, chispas(14, x, y - 160, 120, 180, 22), dur))
    base = POSES["de_pie"].con(cabeza_giro=6)
    alarga = base.con(brazo_b=((60, 40), (100, 56)), mano_b="abierta", torso=8)
    g = Actor(GERALT, base, Vista(giro=152), "determinacion", parpadeos=(), borde="#ffd8b0", luz=1,
              claves=[(t - 0.3, {}), (t + 0.45, {"pose": alarga})])
    enc = encuadrar("sobre_hombro", g.esqueleto(), x=270, ajuste=0.9, dy=90)
    entra = transforma("translate", [0, 0.7], ["-90 30", "0 0"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), detras=vision, actores=[(g, enc, entra)],
                 atmosfera=nieve(15, 60, dur=5, viento=90), rotulos=[rotulo("SKELLIGE", 300, 88, t=0.3)],
                 vineta=0.55, foco=(600, 750), t_foto=1.22)


def S010():
    """La cabaña de la isla: Ciri duerme bajo la maldición; Geralt la despierta."""
    u, dur = "S010", DUR["S010"]
    t = 3.0
    f_ = _r(-160, -200, W + 320, H + 400, "#3a2a2c") + esc.ladrillos(u, -160, -200, W + 320, 1260, "#4c3a36", "#221a20", 1.6)
    ventana = (_r(590, 290, 270, 330, "#8ab0d8", 16, 10) + montanas(610, 91, 190, "#4a5a84", x0=590, x1=600)
               + _p("M 590 610 L 660 480 L 730 560 L 790 440 L 860 560 L 860 620 L 590 620 Z", "#5a6a94", 6)
               + _p("M 725 290 V 620 M 590 450 H 860", borde=14) + atm.brillo(u + "v", 725, 450, 330, 360, "#bcd8ff", 0.4))
    suelo_ = _r(-160, 1150, W + 320, 700, "#2a1c1e", 7)
    cama = (_r(46, 900, 56, 330, "#6a4228", 8, 14) + _r(924, 990, 50, 240, "#6a4228", 8, 14)
            + _r(80, 1040, 870, 150, "#7a4c2e", 8, 18) + _r(96, 1002, 840, 80, "#e8e0d0", 8, 34))
    almohada = _e(224, 985, 140, 56, "#f4efe4", 8)
    # Ciri tumbada boca arriba, con la cabeza a la izquierda
    quieta = POSES["de_pie"]
    sin_espada = CIRI.con(accesorios=tuple(a for a in CIRI.accesorios if a != "espada"))
    ciri = Actor(sin_espada, quieta, Vista(giro=0), CERRADOS, parpadeos=(), respira=False, luz=1,
                 claves=[(t, {}), (t + 0.35, {"expresion": "sorpresa"}), (t + 1.3, {"expresion": "sorpresa"}),
                         (t + 1.9, {"expresion": SERENO})])
    s = 0.95
    tumbada = (f'<g transform="translate({f(210 + 610 * s)} 945) rotate(-90)">'
               + cuerpo(u + "c", dur, ciri, Encuadre(0, 0, s)) + "</g>")
    manta = (_p("M 440 940 Q 560 870 700 912 Q 840 930 934 960 L 946 1120 Q 700 1150 440 1124 Q 470 1030 440 940 Z", "#8a3a3a", 8)
             + _p("M 440 940 Q 560 870 700 912 Q 840 930 934 960 L 934 984 Q 780 944 700 940 Q 570 906 470 968 Z", "#b9584c")
             + _p("M 560 960 q 20 70 0 140 M 760 970 q 30 60 10 130", borde=8, color="#5a2228"))
    arrod = POSES["de_pie"].con(pierna_a=((9, 62), (3, -66)), pierna_b=((9, 8), (3, -88)), torso=26, cabeza_baja=16,
                                brazo_a=((20, 50), (6, 78)), brazo_b=((12, 40), (20, 66)), mano_a="abierta")
    g = Actor(GERALT, arrod, Vista(giro=-30), "tristeza", mirada=(-0.4, 0.5), parpadeos=(1.7,), luz=1, borde="#bcd8ff",
              claves=[(1.4, {}), (2.3, {"pose": arrod.con(torso=34, brazo_a=((30, 60), (-10, 88))), "expresion": SERENO}),
                      (t + 0.2, {}), (t + 1.0, {"pose": arrod.con(torso=14, cabeza_baja=6), "expresion": ORGULLO})])
    geralt = cuerpo(u + "g", dur, g, Encuadre(640, 1230, 1.06))
    # la maldición: jirones violetas que se deshacen al despertar
    jirones = ""
    rnd = random.Random(10)
    for i in range(7):
        x = 150 + i * 118
        y = 900 + rnd.uniform(-40, 30)
        jirones += (f'<g>{ciclo("translate", ["0 0", f"{rnd.randint(-20, 20)} -34", "0 0"], 2.2, i * .31)}'
                    + atm.brillo(f"{u}m{i}", x, y, 130, 74, "#b04cff", 0.65)
                    + _p(f"M {x - 60} {f(y)} q 30 -50 60 -6 t 66 -10", borde=8, color="#c98aff", op=0.85) + "</g>")
    jirones = f'<g>{transforma("translate", [0, t, t + 1.0], ["0 0", "0 0", "0 -260"], dur, ARRANCA)}<g>{anima("opacity", [0, t, t + 0.9], [1, 1, 0], dur)}{jirones}</g></g>'
    luz = atm.brillo(u + "d", 260, 900, 270, 210, "#fff0b8", 0.3)
    escena = (geralt + cama + almohada + tumbada + manta + jirones + desde(t, luz + chispas(16, 300, 760, 230, 90, 14, "#fff6c0"), dur, 0.5))
    vela = (_r(898, 800, 30, 90, "#e8e0d0", 6, 6) + atm.brillo(u + "l", 913, 770, 200, 200, "#ffb24a", 0.65, parpadeo=1.7)
            + _p("M 913 800 q -20 -26 0 -54 q 20 28 0 54 Z", "#ffd25a", 5) + _r(870, 890, 90, 20, "#6a4228", 6, 6))
    return Plano(u, dur, capas(f_, ventana + suelo_ + vela), actores=[(escena, None)],
                 atmosfera=atm.polvo(21, 28, "#ffe8b0", 300, 1200, 0.7) + destello(t, dur, "#fff4d0", 0.35),
                 vineta=0.6, foco=(360, 920), t_foto=5.2)


def hojas_magicas(uid, x, y, dur, color="#c57aff"):
    out = atm.brillo(uid, x, y, 130, 130, color, 0.95)
    out += f'<g transform="translate({f(x)} {f(y)})"><g>{ciclo("rotate", ["0", "180", "360"], 1.4, curvas="0 0 1 1")}'
    out += "".join(_p(f"M 0 0 Q {f(50 * math.cos(a))} {f(50 * math.sin(a))} {f(72 * math.cos(a + .9))} {f(72 * math.sin(a + .9))}",
                      borde=9, color="#f0dcff") for a in (0, 2.1, 4.2)) + "</g></g>"
    return out


def S011():
    """Kaer Morhen: Geralt y Ciri espalda contra espalda; los espectros los rodean."""
    u, dur = "S011", DUR["S011"]
    f_, m = kaer(u, 790)
    m += suelo(800, "#b9c0da", 31, 12)
    yen = quieto(YENNEFER, POSES["senalar"].con(brazo_b=((70, 40), (110, 30)), mano_b="abierta"), -10, "determinacion")
    y_fig = cuerpo(u + "y", dur, yen, Encuadre(190, 710, 0.46))
    m += _p("M 70 734 L 96 700 L 290 696 L 324 744 L 300 790 L 100 790 Z", "#6a6e8a", 7) + y_fig
    esq_y = yen.esqueleto()
    mano_y = Encuadre(190, 710, 0.46).punto(esq_y.marca("mano_b"))
    m += hojas_magicas(u + "ym", mano_y[0] + 16, mano_y[1] - 6, dur)
    enemigos = ""
    for i, (x, y, s, desde_x) in enumerate(((70, 1030, 0.52, -240), (960, 1030, 0.52, 240), (850, 920, 0.38, 200))):
        pose = POSES["decidido"].con(brazo_b=((50, 30), (130, 30)), mano_b="puno")
        fig = espectro(f"{u}e{i}", dur, x, y, s, 30 if x < 500 else -30, pose, fase=i * .4)
        q = Actor(CAZADOR, pose, Vista(giro=30 if x < 500 else -30)).esqueleto().marca("mano_b")
        fig += espada(x + q[0] * s, y + q[1] * s, 24 if x < 500 else -24, s * 0.8, "#bfefff", "#5a6a94")
        enemigos += mov(sombra(x, y, 130 * s) + fig, [0, 1.1, dur], [f"{desde_x} 0", "0 0", f"{-desde_x * .15} 8"], dur, LLEGA)
    guardia = POSES["de_pie"].con(pierna_a=((16, -10), (10, -14)), pierna_b=((18, 20), (12, -2)), torso=6,
                                  brazo_a=((20, 30), (-10, 70)), brazo_b=((22, 34), (26, 84)), mano_a="puno", mano_b="puno",
                                  cabeza_baja=6)
    sube = guardia.con(brazo_b=((30, 40), (48, 112)), torso=10)
    g = Actor(GERALT, guardia.espejo(), Vista(giro=-32), "determinacion", parpadeos=(2.0,), borde="#ffc070", luz=-1, pasos=1,
              claves=[(0.3, {}), (0.8, {"pose": sube.espejo(), "expresion": "furia"}), (2.6, {}), (3.0, {"pose": guardia.espejo()}), (3.4, {"pose": sube.espejo()})])
    c = Actor(CIRI, guardia, Vista(giro=34), "determinacion", parpadeos=(1.5,), borde="#a8f0ff", luz=1, pasos=1,
              claves=[(0.55, {}), (1.05, {"pose": sube}), (2.5, {}), (2.85, {"pose": sube.con(torso=20), "expresion": "furia"})])
    enc_g, enc_c = Encuadre(350, 1280, 0.96), Encuadre(632, 1280, 0.93)

    def arma(a, enc, mano, claves, **k):
        ts, pos, ang = [], [], []
        for tt, pose, an in claves:
            q = enc.punto(a.esqueleto(dict(pose=pose, expresion="neutral", mirada=(0, 0))).marca(mano))
            ts.append(tt)
            pos.append(f"{f(q[0])} {f(q[1])}")
            ang.append(str(an))
        return f'<g>{transforma("translate", ts, pos, dur)}<g>{transforma("rotate", ts, ang, dur)}{espada(0, 0, 0, 0.82, **k)}</g></g>'

    ge, se = guardia.espejo(), sube.espejo()
    hoja_g = arma(g, enc_g, "mano_a", [(0, ge, -52), (0.3, ge, -52), (0.8, se, -30), (2.6, se, -30), (3.0, ge, -70), (3.4, se, -30)])
    hoja_c = arma(c, enc_c, "mano_b", [(0, guardia, 52), (0.55, guardia, 52), (1.05, sube, 24), (2.5, sube, 24),
                                       (2.85, sube.con(torso=20), 50)], hoja="#eef4ff")
    heroes = (sombra(350, 1282, 180) + sombra(632, 1282, 170) + cuerpo(u + "g", dur, g, enc_g) + cuerpo(u + "c", dur, c, enc_c)
              + hoja_g + hoja_c + brillo_filo(200, 720, 0.85, dur, 1.1) + brillo_filo(850, 750, 2.9, dur, 1.3))
    return Plano(u, dur, capas(f_, m + suelo(1200, "#dfe4f4", 32, 20)), detras=enemigos, actores=[(heroes, None)],
                 atmosfera=nieve(17, 80, dur=4.4, viento=-140),
                 vineta=0.56, foco=(512, 860), t_foto=2.3)


def S012():
    """Gran general: la Escarcha Blanca se alza y ellos, diminutos, la miran."""
    u, dur = "S012", DUR["S012"]
    hz = 960
    f_ = cielo_escarcha(u, hz)
    m = montanas(hz, 33, 300, "#1e3058", "#b8d8f4") + luz_escarcha(u, 560, hz - 10, 100, dur, 0.25)
    m += suelo(hz + 10, "#9ab4d8", 41, 16) + fortaleza(130, hz + 20, 0.55, "#3a4264", u) + pinos(42, hz + 40, 180, "#1c2a46", 5, 800, 1120, True)
    roca = _p("M -160 1190 Q 80 1100 300 1140 L 560 1186 L 700 1290 L 760 1700 L -160 1700 Z", "#17203c", 9)
    roca += _p("M -160 1190 Q 80 1100 300 1140 L 560 1186 L 520 1212 Q 260 1164 80 1164 L -160 1230 Z", "#cfe0f8", 5)
    heroes = ""
    for uid_, p, x, s, giro, fase in (("g", GERALT, 250, 0.54, 156, 0.0), ("c", CIRI, 420, 0.48, 166, 0.5)):
        pose = POSES["de_pie"].con(cabeza_baja=-8)
        a = quieto(p, pose, giro, "miedo", fase=fase, borde="#a8ecff", luz=1,
                   claves=[(1.4, {}), (2.3, {"pose": pose.con(cabeza_giro=26 if p is GERALT else -30)})])
        heroes += sombra(x, 1170, 110 * s) + cuerpo(u + uid_, dur, a, Encuadre(x, 1170, s))
    escarcha_suelo = "".join(_p(f"M {x} {y} l 24 -{h} l 22 {h} Z", "#dcf6ff", 5) for x, y, h in
                             ((620, 1150, 60), (690, 1190, 90), (790, 1240, 70), (880, 1180, 110), (760, 1100, 50)))
    escarcha_suelo = desde(1.0, mov(escarcha_suelo, [0, 1.0, 2.2], ["90 40", "90 40", "0 0"], dur, LLEGA), dur, 0.5)
    return Plano(u, dur, capas(f_, m), detras=escarcha_suelo + roca, actores=[(heroes, None)],
                 atmosfera=nieve(19, 90, "#e8f8ff", 3.6, -300),
                 rotulos=[rotulo("ESCARCHA BLANCA", 300, 74, color="#ffffff", caja="#3a8ac4", t=0.55)],
                 vineta=0.55, foco=(560, 800), t_foto=2.4)


def mundo(uid, cx, cy, r, mar, tierra, t, dur):
    """Un mundo que la escarcha congela en `t`."""
    clip = f'<defs><clipPath id="{uid}cl"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
    manchas = (_p(f"M {cx - r} {cy - r * .2} q {r * .5} {-r * .6} {r * .8} {-r * .1} q {r * .2} {r * .5} {-r * .3} {r * .6} z "
                  f"M {cx + r * .1} {cy + r * .2} q {r * .6} {-r * .4} {r * .9} {r * .1} q {-r * .2} {r * .7} {-r * .7} {r * .5} z", tierra))
    vivo = (atm.brillo(uid + "a", cx, cy, r * 1.5, r * 1.5, mar, 0.6) + _c(cx, cy, r, mar) + clip
            + f'<g clip-path="url(#{uid}cl)"><g>{ciclo("translate", ["-14 0", "14 0", "-14 0"], 3.0)}{manchas}</g>'
            + _c(cx + r * .45, cy + r * .4, r, "#060a20", op=0.32) + "</g>" + _c(cx, cy, r, "none", 9))
    hielo = _c(cx, cy, r, "#cdeeff") + f'<g clip-path="url(#{uid}cl)">{manchas.replace(tierra, "#f4fbff")}' + _c(cx + r * .45, cy + r * .4, r, "#4a7ab0", op=0.35) + "</g>"
    grietas = _p(f"M {cx - r} {cy - r * .1} L {cx - r * .4} {cy + r * .1} L {cx - r * .1} {cy - r * .3} L {cx + r * .3} {cy + r * .15} "
                 f"L {cx + r} {cy - r * .05} M {cx - r * .1} {cy - r * .3} L {cx + r * .05} {cy - r} M {cx + r * .3} {cy + r * .15} L {cx + r * .1} {cy + r}",
                 borde=9, color="#2a4a7a")
    picos = "".join(_p(f"M {f(cx + r * math.cos(a - .14))} {f(cy + r * math.sin(a - .14))} L {f(cx + r * 1.34 * math.cos(a))} "
                       f"{f(cy + r * 1.34 * math.sin(a))} L {f(cx + r * math.cos(a + .14))} {f(cy + r * math.sin(a + .14))} Z", "#e8faff", 6)
                    for a in [i * math.pi / 4 + .3 for i in range(8)])
    helado = picos + hielo + grietas + _c(cx, cy, r, "none", 9)
    return vivo + desde(t, zoom(helado, cx, cy, [0, t, t + 0.3, t + 0.45], [0.7, 0.7, 1.1, 1], dur), dur, 0.2)


def S013():
    """Detalle cósmico: un mundo tras otro se congela y se agrieta."""
    u, dur = "S013", DUR["S013"]
    f_ = cielo_escarcha(u, 1700)
    haz = (f'<g transform="rotate(-24 512 760)">' + luz_escarcha(u, 512, 1900, 80, dur, -1) + "</g>")
    haz = mov(haz, [0, 0.9], ["-620 0", "0 0"], dur, LLEGA)
    mundos = ""
    for uid_, cx, cy, r, mar, tierra, t in (("a", 270, 400, 150, "#3a8ad8", "#5ab84a", 0.55),
                                            ("b", 740, 700, 190, "#d8702a", "#f2b23a", 1.35),
                                            ("c", 310, 1070, 170, "#8a4ac8", "#e86ac0", 2.1)):
        flota = ciclo("translate", ["0 0", "0 -16", "0 0"], 2.8, cx % 7 / 3)
        mundos += f'<g>{flota}{mundo(u + uid_, cx, cy, r, mar, tierra, t, dur)}</g>'
    mundos = zoom(mundos, 512, 760, [0, 0.5, dur], [0.86, 1.0, 1.06], dur)
    return Plano(u, dur, capas(f_), detras=haz, actores=[(mundos, None)],
                 atmosfera=nieve(23, 70, "#e8f8ff", 3.0, -420) + destello(2.1, dur, "#eaffff", 0.45),
                 vineta=0.55, foco=(512, 700), t_foto=1.85)


def S014():
    """Primer plano: Ciri mira la luz y decide entrar."""
    u, dur = "S014", DUR["S014"]
    f_ = cielo_escarcha(u, 1100)
    m = montanas(1120, 45, 360, "#1e3058", "#b8d8f4") + luz_escarcha(u, 850, 1150, 110, dur, -1) + suelo(1130, "#8aa8d0", 46, 14)
    base = POSES["de_pie"].con(cabeza_baja=12, cabeza_giro=-8)
    alza = base.con(cabeza_baja=-2, cabeza_giro=30)
    frente_ = base.con(cabeza_baja=4, cabeza_giro=4)
    a = Actor(CIRI, base, Vista(giro=6), "tristeza", mirada=(0, 0.4), parpadeos=(0.3, 2.9), borde="#c8f4ff", luz=1,
              claves=[(0.25, {}), (0.95, {"pose": alza, "expresion": "miedo", "mirada": (0.8, -0.2)}), (1.9, {}),
                      (2.5, {"pose": frente_, "expresion": "determinacion", "mirada": (0, 0)}),
                      (3.2, {}), (dur, {"pose": frente_.con(cabeza_baja=8)})])
    enc = encuadrar("primer", a.esqueleto(), x=440, ajuste=0.92, dy=40)
    acerca = transforma("translate", [0, 0.8, dur], ["-20 26", "0 0", "14 -12"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), actores=[(a, enc, acerca)],
                 atmosfera=nieve(25, 46, "#eefaff", 3.8, -260, 3, 9) + atm.brillo(u + "r", 940, 700, 420, 620, "#bff0ff", 0.34),
                 vineta=0.6, foco=(460, 700), t_foto=3.2)


def S015():
    """Geralt la suelta: sus manos se separan y ella camina hacia la luz."""
    u, dur = "S015", DUR["S015"]
    hz = 900
    f_ = cielo_escarcha(u, hz)
    m = montanas(hz, 47, 320, "#22365e", "#b8d8f4") + luz_escarcha(u, 900, hz + 20, 96, dur, -1) + suelo(hz, "#9ab4d8", 48, 14) + suelo(1190, "#c4d6f0", 49, 20)
    t = 1.6
    da = POSES["de_pie"].con(brazo_b=((48, 24), (70, 34)), mano_b="abierta", torso=6, cabeza_baja=2)
    suelta = da.con(brazo_b=((14, 8), (10, 24)), torso=0, cabeza_baja=18, mano_b="abierta")
    asiente = suelta.con(cabeza_baja=4)
    g = Actor(GERALT, da, Vista(giro=42), "tristeza", mirada=(0.5, 0), parpadeos=(1.1, 3.2), borde="#c8f4ff", luz=1,
              claves=[(t, {}), (t + 0.8, {"pose": suelta, "expresion": "dolor"}), (t + 1.4, {}),
                      (t + 2.1, {"pose": asiente, "expresion": SERENO})])
    dc = da.espejo().con(cabeza_baja=2)
    va = POSES["de_pie"].con(brazo_a=((14, -10), (10, 0)), brazo_b=((10, 14), (6, 20)))
    c = Actor(CIRI, dc, Vista(giro=-42), "tristeza", mirada=(-0.5, 0), parpadeos=(0.9,), borde="#c8f4ff", luz=1,
              claves=[(t, {}), (t + 0.7, {"pose": va.con(cabeza_giro=-14), "expresion": SERENO})])
    s = 1.04
    eg, ec = g.esqueleto(dict(pose=da, expresion="neutral", mirada=(0, 0))), c.esqueleto(dict(pose=dc, expresion="neutral", mirada=(0, 0)))
    mg, mc = eg.marca("mano_b"), ec.marca("mano_a")
    xg = 290
    enc_g = Encuadre(xg, 1330, s)
    q = enc_g.punto(mg)
    enc_c = Encuadre(q[0] + 16 - mc[0] * s, q[1] + 2 - mc[1] * s, s)
    ella = f'<g>{transforma("translate", [0, t + 0.3, dur], ["0 0", "0 0", "50 -14"], dur, "0.45 0 0.55 1")}{cuerpo(u + "c", dur, c, enc_c)}</g>'
    par = sombra(xg, 1332, 180) + cuerpo(u + "g", dur, g, enc_g) + ella
    par = zoom(par, q[0], 800, [0, 0.6, dur], [1.08, 1.0, 1.0], dur)
    return Plano(u, dur, capas(f_, m), actores=[(par, None)],
                 atmosfera=nieve(27, 70, "#eefaff", 4.2, -220), vineta=0.6, foco=(520, 760), t_foto=1.45)


def S016():
    """General: Ciri entra en la Escarcha de espaldas y la deshace en un fogonazo verde."""
    u, dur = "S016", DUR["S016"]
    t = 2.15
    hz = 960
    f_ = cielo_escarcha(u, hz)
    amanece = _lienzo(u + "am", "#2a3a6a", "#b06a8c", "#ffc87a")
    m = montanas(hz, 51, 280, "#22365e", "#cfe4f8")
    torre = desde(0, luz_escarcha(u, 512, hz + 20, 170, dur, -1), dur, 0.5, hasta=t + 0.1)
    m2 = suelo(hz + 10, "#9ab4d8", 52, 14) + suelo(1230, "#c4d6f0", 53, 20)
    a1 = POSES["caminar"].con(torso=2, brazo_a=((12, 20), (10, 30)), brazo_b=((12, -16), (10, 0)))
    abre = POSES["de_pie"].con(brazo_a=((80, 20), (112, 20)), brazo_b=((80, 20), (112, 20)), mano_a="abierta", mano_b="abierta",
                               pierna_a=((13, 0), (9, 0)), pierna_b=((13, 0), (9, 0)))
    c = Actor(CIRI, a1, Vista(giro=180), "determinacion", parpadeos=(), borde="#a8ffb0", luz=1,
              claves=[(0.4, {"pose": a1.espejo()}), (0.8, {"pose": a1}), (1.2, {"pose": a1.espejo()}), (1.5, {"pose": a1}),
                      (t, {"pose": abre})])
    fig = cuerpo(u + "c", dur, c, Encuadre(0, 0, 1.0))
    anda = (f'<g>{transforma("translate", [0, 1.7], ["512 1330", "512 1140"], dur, "0.3 0.2 0.6 1")}'
            f'<g>{transforma("scale", [0, 1.7], ["1.0", "0.74"], dur, "0.3 0.2 0.6 1")}{fig}</g></g>')
    verde = estallido(u + "e", 512, 860, t, dur, "#8dff9a", 640)
    rayos = ""
    for i in range(14):
        a = i * math.tau / 14
        rayos += _p(f"M 512 860 L {f(512 + 900 * math.cos(a - .05))} {f(860 + 900 * math.sin(a - .05))} "
                    f"L {f(512 + 900 * math.cos(a + .05))} {f(860 + 900 * math.sin(a + .05))} Z", "#e8ffd8", op=0.42)
    rayos = desde(t, f'<g transform="translate(512 860)"><g>{ciclo("rotate", ["0", "8", "0"], 2.4)}<g transform="translate(-512 -860)">{rayos}</g></g></g>',
                  dur, 0.2, hasta=t + 0.9, fin=0.35)
    esquirlas = ""
    rnd = random.Random(54)
    for i in range(16):
        a = rnd.uniform(0, math.tau)
        d = rnd.uniform(340, 600)
        esquirlas += (f'<g>{transforma("translate", [0, t, t + 0.9], ["512 800", "512 800", f"{f(512 + d * math.cos(a))} {f(800 + d * math.sin(a))}"], dur, LLEGA)}'
                      f'<g>{ciclo("rotate", ["0", "180", "360"], 1.6, i * .1, "0 0 1 1")}{_p("M -10 24 L 2 -34 L 16 16 Z", "#e8faff", 5)}</g></g>')
    fin = desde(t + 0.2, amanece + montanas(hz, 51, 280, "#6a5a86", "#ffe8d8"), dur, 0.6)
    return Plano(u, dur, capas(f_, m + fin + torre + m2), detras=verde + rayos + desde(t, esquirlas, dur, 0.1),
                 actores=[(anda, None)],
                 atmosfera=nieve(29, 60, "#eefaff", 4.0, -160) + destello(t, dur, "#f0fff0", 0.95),
                 vineta=0.5, foco=(512, 860), t_foto=1.35)


def S017():
    """Sobre el hombro de Geralt: ella vuelve entre la luz y a él se le ilumina la cara."""
    u, dur = "S017", DUR["S017"]
    hz = 900
    f_ = _lienzo(u, "#33437a", "#c2788c", "#ffd290") + atm.brillo(u + "s", 640, 640, 480, 480, "#fff0b0", 0.9)
    m = montanas(hz, 55, 300, "#6a5a86", "#ffe8d8") + suelo(hz, "#d8cce0", 56, 14) + suelo(1180, "#efe4ee", 57, 20)
    a1 = POSES["caminar"].con(torso=2, brazo_a=((10, 18), (8, 30)), brazo_b=((10, -14), (8, 0)))
    para = POSES["de_pie"].con(cabeza_ladeo=8, brazo_b=((20, 20), (16, 40)))
    c = Actor(CIRI, a1, Vista(giro=-6), SERENO, parpadeos=(2.2,), borde="#fff0b0", luz=1,
              claves=[(0.35, {"pose": a1.espejo()}), (0.7, {"pose": a1}), (1.05, {"pose": a1.espejo()}), (1.4, {"pose": a1}),
                      (1.9, {"pose": para, "expresion": "feliz"})])
    fig = cuerpo(u + "c", dur, c, Encuadre(0, 0, 1.0))
    viene = (f'<g>{transforma("translate", [0, 1.9], ["640 980", "650 1220"], dur, "0.35 0.2 0.5 1")}'
             f'<g>{transforma("scale", [0, 1.9], ["0.45", "0.82"], dur, "0.35 0.2 0.5 1")}{fig}</g></g>')
    salida = estallido(u + "e", 640, 760, 0.05, dur, "#b8ff9a", 340) + desde(0.1, chispas(31, 640, 780, 230, 330, 22), dur)
    base = POSES["de_pie"].con(cabeza_baja=14, cabeza_giro=8)
    alza = base.con(cabeza_baja=0, cabeza_giro=22)
    g = Actor(GERALT, base, Vista(giro=146), "tristeza", parpadeos=(), borde="#ffe0a0", luz=1,
              claves=[(0.3, {}), (1.0, {"pose": alza, "expresion": "sorpresa"}), (2.0, {"expresion": "sorpresa"}),
                      (2.6, {"expresion": ORGULLO})])
    enc = encuadrar("sobre_hombro", g.esqueleto(), x=236, ajuste=0.9, dy=150)
    return Plano(u, dur, capas(f_, m), detras=salida + viene, actores=[(g, enc)],
                 atmosfera=atm.polvo(33, 46, "#fff4c0", 250, 1300, 0.95), vineta=0.52, foco=(600, 780), t_foto=2.6)


def S018():
    """Ciri se pone el medallón de bruja; Geralt sonríe. La pregunta."""
    u, dur = "S018", DUR["S018"]
    f_, m = kaer(u, 960)
    f_ = _lienzo(u + "am", "#3a4a80", "#c27c90", "#ffd694") + montanas(880, 5, 520, "#6c5e8c", "#ffeadc")
    m += suelo(970, "#d8d0e4", 61, 16)
    t = 0.95
    ofrece = POSES["de_pie"].con(brazo_a=((12, 34), (-30, 112)), brazo_b=((12, 34), (-30, 112)), mano_a="sujeta",
                                 mano_b="sujeta", cabeza_baja=14)
    puesto = POSES["de_pie"].con(brazo_a=((10, 4), (6, 8)), brazo_b=((14, 30), (-48, 106)), mano_b="puno", cabeza_baja=2,
                                 cabeza_ladeo=4, mano_a="relajada")
    c = Actor(CIRI, ofrece, Vista(giro=-8), SERENO, mirada=(0, 0.5), parpadeos=(2.1,), borde="#fff0b0", luz=1,
              claves=[(0.2, {}), (t, {"pose": puesto, "expresion": "determinacion", "mirada": (0, 0)}), (1.9, {}),
                      (2.4, {"pose": puesto.con(cabeza_ladeo=-6), "expresion": "feliz"})])
    g = Actor(GERALT, POSES["de_pie"].con(cabeza_giro=22, cabeza_ladeo=6), Vista(giro=20), SERENO, mirada=(0.6, 0.1),
              parpadeos=(1.3,), borde="#fff0b0", luz=1,
              claves=[(t + 0.3, {}), (t + 1.1, {"expresion": ORGULLO, "pose": POSES["de_pie"].con(cabeza_giro=26, cabeza_baja=6, cabeza_ladeo=10)})])
    enc_g = encuadrar("medio", g.esqueleto(), x=305, ajuste=0.78, dy=170)
    enc_c = encuadrar("medio", c.esqueleto(), x=680, ajuste=0.8, dy=270)
    # el medallón baja a su pecho mientras ella lo sujeta
    pecho = [enc_c.punto(rig._punto_torso(c.esqueleto(dict(pose=p, expresion="neutral", mirada=(0, 0))), 118, 0, 1.12)[0])
             for p in (ofrece, puesto)]
    mani = enc_c.punto(c.esqueleto(dict(pose=ofrece, expresion="neutral", mirada=(0, 0))).marca("mano_b"))
    colgante = (f'<g>{transforma("translate", [0, 0.2, t], [f"{f(pecho[1][0])} {f(mani[1] + 40)}"] * 2 + [f"{f(pecho[1][0])} {f(pecho[1][1])}"], dur)}'
                + _p("M -44 -96 Q -20 -40 0 -18 Q 20 -40 44 -96", borde=12) + _p("M -44 -96 Q -20 -40 0 -18 Q 20 -40 44 -96", borde=6, color="#e4e9f4")
                + escribir([_medallon(0, 0, 7, 1, 1.45)]) + "</g>")
    par = (cuerpo(u + "g", dur, g, enc_g) + cuerpo(u + "c", dur, c, enc_c) + colgante
           + brillo_filo(pecho[1][0] + 30, pecho[1][1] - 26, t + 0.15, dur, 1.1))
    par = mov(par, [0, 0.7, dur], ["0 30", "0 0", "0 -12"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), actores=[(par, None)],
                 atmosfera=nieve(35, 36, "#fff8f0", 7.0, 40) + atm.polvo(36, 30, "#fff0c0", 300, 1300, 0.85),
                 rotulos=[rotulo("¿Y TÚ?", 300, 104, t=1.6)], vineta=0.52, foco=(520, 780), t_foto=2.9)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 19)}


# ============================================================= hojas reparto

HOJAS = ("geralt", "ciri", "cazador", "yennefer")


def hoja_personaje(nombre):
    fondo = _r(-160, -200, W + 320, H + 400, "#e9ebe4")

    def figura_(uid, p, pose, x, y, s, giro, expr):
        a = Actor(p, pose, Vista(giro=giro), expr, parpadeos=(), respira=False)
        return sombra(x, y, 165 * s, .18) + cuerpo(uid, 2.0, a, Encuadre(x, y, s))

    if nombre == "ciri":
        figs = (figura_("ci", CIRI, POSES["decidido"].con(mano_a="relajada", mano_b="relajada"), 420, 1290, 1.2, 10, "determinacion")
                + figura_("cn", CIRI_NINA, POSES["de_pie"], 800, 1290, 0.74, -12, "feliz"))
    elif nombre == "cazador":
        atras, delante, _ = caballo(560, 1220, 1.55, pelaje="#1c2434", crin="#9ac8e0", hueso=True, quieto_=True)
        figs = atras + delante + figura_("cz", CAZADOR, POSES["decidido"], 350, 1330, 1.1, 14, "neutral")
    elif nombre == "geralt":
        atras, delante, _ = caballo(575, 1200, 1.55, quieto_=True)
        figs = atras + delante + figura_("ge", GERALT, POSES["decidido"], 370, 1330, 1.15, 14, "determinacion")
    else:
        figs = figura_("ye", YENNEFER, POSES["de_pie"].con(brazo_b=((24, 20), (30, 70)), mano_b="abierta"), 512, 1280, 1.25, -10, SERENO)
    return Plano(nombre, 2.0, capas(fondo), actores=[(figs, None)], camara=0, vineta=0.0)


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in HOJAS]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] if argv else list(PLANOS)
    hojas = [a for a in argv if a in HOJAS] if argv else list(HOJAS)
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
        render.hoja_de_contacto(hechos, SALIDA / "hoja.png", columnas=5, ancho=400)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
