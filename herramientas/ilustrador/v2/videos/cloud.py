"""
«Final Fantasy VII: la historia de Cloud», plano a plano (fan art cartoon).

    .venv/bin/python herramientas/ilustrador/v2/videos/cloud.py [S003 cloud ...]

Sin argumentos genera todos los planos (SVG + PNG), las hojas de personaje y
la hoja de contacto. Peinados, ropa, armas y escenarios propios viven aquí y
se enganchan a la librería sin tocar sus ficheros.
"""
import json
import math
import random
import re
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, mezcla, union, anima, transforma, ciclo,
                     ciclo_attr, escribir, SUAVE, LLEGA, ARRANCA)  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "final_fantasy_vii_la_historia_de_cloud"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-02" / NOMBRE / "planos.json"
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2) for p in json.loads(_TANDA.read_text("utf-8"))["planos"]}


# ================================================================== reparto

CLOUD = Personaje("cloud", piel="#f4cdac", pelo=("cloud", "#f4d04a"), ojos="#2fc4ff", superior="soldado",
                  color="#3b2a5e", interior="#2a1d44", pantalon="#35275a", zapatos="#3a2a20",
                  mandibula="fina", corpulencia=1.02, accesorios=("buster",))
ZACK = Personaje("zack", piel="#e9b894", pelo=("zack", "#17141f"), ojos="#3fb4f0", superior="soldado",
                 color="#2c2a44", interior="#1c1a2e", pantalon="#2a2842", zapatos="#2a1c18",
                 mandibula="cuadrada", corpulencia=1.1, accesorios=("buster", "cicatriz"))
AERITH = Personaje("aerith", piel="#f8d7bf", pelo=("aerith", "#8a4f2c"), ojos="#3fa86a", superior="florista",
                   color="#c4333f", interior="#f092ac", pantalon="#f092ac", zapatos="#7a4a2a",
                   mandibula="fina", corpulencia=0.84, accesorios=("pestanas",))
SEFIROT = Personaje("sefirot", piel="#f1d9cc", pelo=("sefirot", "#d9dee8"), ojos="#4dff8a", superior="gabardina",
                    color="#1a1822", interior="#e8c9b8", pantalon="#16141d", zapatos="#0e0d13",
                    mandibula="fina", corpulencia=1.04, accesorios=("viento",))
TIFA = Personaje("tifa", piel="#f3caab", pelo=("tifa", "#1d1720"), ojos="#a8483a", superior="tirantes",
                 color="#f6f4ee", interior="#f6f4ee", pantalon="#eabc9c", zapatos="#8c2f33",
                 mandibula="fina", corpulencia=0.88, accesorios=("pestanas",))
BARRET = Personaje("barret", piel="#8a5a3e", pelo=("barret", "#15100e"), ojos="#3a2418", superior="chaleco",
                   color="#54603e", interior="#d9d4c4", pantalon="#3e4632", zapatos="#2a201a",
                   mandibula="cuadrada", corpulencia=1.34, barba="completa", accesorios=("canon",))
RECLUTA = Personaje("recluta", piel="#f4cdac", pelo=("corto", "#d9b440"), ojos="#2fc4ff", superior="soldado",
                    color="#4a5a78", interior="#36435c", pantalon="#3a4660", zapatos="#232330",
                    mandibula="fina", corpulencia=0.96, accesorios=("casco",))
TROPA = RECLUTA.con(color="#3d3466", pantalon="#2c2650", accesorios=("casco", "visor"))
REBELDE = Personaje("rebelde", piel="#d9a882", pelo=("corto", "#3a2418"), superior="chaleco",
                    color="#7a3a30", pantalon="#33384a", mandibula="redonda", corpulencia=1.02,
                    accesorios=("gorro",))


# ================================================================ expresiones

CERRADOS = Expresion(ceja_int=-8, ceja_ext=0, parpado=1.0, parpado_inf=0.36, boca_ancho=18,
                     comisura_a=0, comisura_b=0)
PAZ = Expresion(ceja_int=-10, ceja_ext=2, ceja_arco=10, parpado=1.0, parpado_inf=0.36, boca_ancho=28,
                comisura_a=-9, comisura_b=-9, boca_abajo=6)
DULCE = Expresion(ceja_int=-10, ceja_ext=-2, ceja_arco=10, parpado=0.12, parpado_inf=0.25, boca_ancho=28,
                  comisura_a=-9, comisura_b=-9, boca_abajo=10, dientes=0.6)
LOCO = Expresion(ceja_int=14, ceja_ext=-18, ceja_arco=8, parpado=0.02, parpado_inf=0.24, pupila=0.55,
                 boca_ancho=44, comisura_a=-14, comisura_b=-16, boca_arriba=-4, boca_abajo=26,
                 dientes=1, ceno=1, surcos=1)
FRIO = Expresion(ceja_int=9, ceja_ext=-6, parpado=0.36, parpado_ang=0.25, boca_ancho=26,
                 comisura_a=-2, comisura_b=-8)
SERENO = Expresion(ceja_int=-4, ceja_ext=-2, parpado=0.18, boca_ancho=28, comisura_a=-6, comisura_b=-8,
                   boca_abajo=3)


# ==================================================================== armas

def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return esc._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return esc._rect(x, y, w, h, fill, borde, rx, extra, op)


def _e(x, y, rx, ry, fill, borde=0, op=1, extra="", color=TINTA):
    b = f' stroke="{color}" stroke-width="{borde}"' if borde else ""
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{f(op)}">'
            f'{extra}</ellipse>')


def buster(o=7):
    """La espada enorme: empuñadura en el origen y hoja hacia -y (≈ 400)."""
    return (_p("M -34 -52 L -34 -352 L 30 -428 L 34 -418 L 34 -52 Z", "#c9d3de", o)
            + _p("M -20 -60 L -20 -346 L 18 -392 L 18 -60 Z", "#9aa8ba")
            + _p("M -28 -70 L -28 -340", "none", o * 0.9, "#f4f9ff")
            + _e(0, -92, 9, 9, "#2a3040", o * 0.6) + _e(0, -124, 9, 9, "#2a3040", o * 0.6)
            + _r(-44, -54, 88, 26, "#8a7440", o, 6)
            + _r(-11, -30, 22, 80, "#7a2f30", o, 7)
            + _p("M -11 -10 L 11 2 M -11 12 L 11 24", "none", o * 0.6)
            + _e(0, 56, 13, 13, "#8a7440", o))


def katana(o=6):
    return (_p("M -7 -30 C -12 -200 -4 -400 30 -560 C 16 -400 10 -200 9 -30 Z", "#e9f1f8", o * 0.8)
            + _p("M 1 -40 C -2 -200 2 -380 22 -520", "none", o * 0.5, "#9fb2c4")
            + _e(0, -28, 22, 9, "#8a8f9c", o) + _r(-8, -24, 16, 110, "#2a2430", o, 6)
            + _p("M -8 0 L 8 14 M -8 28 L 8 42 M -8 56 L 8 70", "none", o * 0.7, "#b9b4c4"))


def cesta():
    flores = "".join(_e(x, y, 13, 13, "#ffd83a", 4) + _e(x, y, 4, 4, "#e8861f")
                     for x, y in ((-30, 34), (-6, 24), (20, 32), (36, 44), (-18, 46), (8, 46)))
    return (_p("M -42 56 C -40 -12 40 -12 42 56", "none", 17) + _p("M -42 56 C -40 -12 40 -12 42 56", "none", 9, "#a9743c")
            + flores + _p("M -52 54 L 52 54 L 38 108 L -38 108 Z", "#b9803f", 6)
            + _p("M -44 72 L 44 72 M -40 90 L 40 90 M -20 56 L -16 106 M 20 56 L 16 106", "none", 4, "#7a4f22"))


def _cesta_nodo(x, y, k):
    return T("translate", f"{f(x)} {f(y)}", T("scale", f(k), N("g", extra=cesta())))


# ============================================================ ropa y rasgos

_torso_base, _figura_base, _brazo_base = rig._torso, rig.figura, rig._brazo
_acc_base, _delante_base, _detras_base, _ojo_base = cara._accesorios, cara.pelo_delante, cara.pelo_detras, cara._ojo

MIOS = ("cloud", "zack", "aerith", "sefirot", "tifa", "barret")


def _poli(puntos, s, corre=40):
    """Polígono de pelo: lo que cae sobre la cara se corre con el giro."""
    d = ""
    for i, (x, y) in enumerate(puntos):
        k = corre if -90 < x < 90 and y > -90 else corre * 0.3
        d += f"{'M' if not i else 'L'} {f(x + k * s)} {f(y)} "
    return d + "Z"


def _mecha(d, color, o, **mas):
    return N("path", d=d, fill=color, stroke=TINTA, stroke_width=o, stroke_linejoin="round", **mas)


def _linea(d, color, ancho, **mas):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round", **mas)


_CLOUD_D = [(-108, 6), (-100, 52), (-84, 8), (-74, -16), (-62, 0), (-50, -58), (-28, -24), (-14, -68),
            (6, -32), (20, -72), (50, -26), (58, -68), (80, -18), (90, -50), (102, 46), (108, -8),
            (150, -36), (118, -70), (170, -110), (108, -108), (132, -180), (66, -134), (62, -212),
            (14, -142), (-34, -206), (-48, -134), (-118, -174), (-94, -106), (-168, -108), (-112, -70),
            (-152, -36), (-106, -30)]
_ZACK_D = [(-104, 2), (-96, 36), (-88, -14), (-74, -40), (-58, -66), (-30, -74), (-12, -68), (16, -10),
           (16, -70), (44, -70), (70, -60), (86, -30), (96, 40), (106, -12),
           (128, 16), (118, -56), (156, -62), (106, -104), (140, -144), (72, -134), (82, -184),
           (20, -144), (-12, -186), (-48, -138), (-104, -168), (-94, -112), (-154, -112), (-108, -68),
           (-148, -16), (-110, -26), (-128, 46), (-106, 30)]


def _pelo_delante(p, psi, o):
    estilo, color = p.pelo
    if estilo not in MIOS:
        return _delante_base(p, psi, o)
    s = math.sin(psi)
    luz = claro(color, 0.4)
    if estilo in ("cloud", "zack"):
        pts = _CLOUD_D if estilo == "cloud" else _ZACK_D
        if math.cos(psi) < -0.2:   # de espaldas el flequillo es nuca: mismos puntos, más abajo
            pts = [(x, 74 + (i % 2) * 24 if -90 < x < 104 and -76 < y < 60 else y) for i, (x, y) in enumerate(pts)]
            s = 0.0
        return G(_mecha(_poli(pts, s), color, o),
                 _linea(f"M {f(-60 + 30 * s)} -112 L {f(-24 + 30 * s)} -168 M {f(14 + 30 * s)} -112 L {f(56 + 30 * s)} -164 "
                        f"M {f(64 + 20 * s)} -90 L {f(124 + 20 * s)} -108", luz, o * 1.3, opacity=0.85))
    if estilo == "barret":
        return G(_mecha(_poli([(-98, -34), (-100, -92), (-76, -128), (76, -128), (100, -92), (98, -34),
                               (78, -66), (40, -74), (0, -68), (-40, -74), (-78, -66)], s, 20), color, o))
    c = 26 * s
    raya = {"aerith": 0, "tifa": 24, "sefirot": 0}[estilo]
    if math.cos(psi) < -0.2:       # de espaldas: la melena tapa la cabeza entera (mismas órdenes)
        casco = ("M -108 20 C -128 -90 -70 -134 0 -128 C 80 -134 128 -90 108 20 C 108 50 100 70 86 86 "
                 "C 70 96 50 100 30 96 C 20 100 10 102 0 100 C -20 104 -50 100 -70 92 C -92 80 -100 60 -104 44 "
                 "C -106 36 -108 28 -108 20 Z")
        return G(_mecha(casco, color, o),
                 _linea("M -62 -100 Q -30 -120 -4 -116 M 36 -112 Q 72 -100 90 -66", luz, o * 1.2, opacity=0.85))
    casco = (f"M {f(-108 + c * .2)} 10 C {f(-128)} -90 {f(-70 + c)} -134 {f(raya + c)} -128 "
             f"C {f(80 + c)} -134 {f(128)} -90 {f(108 + c * .2)} 10 C {f(98 + c)} -40 {f(70 + c)} -50 {f(46 + c)} -66 "
             f"C {f(30 + c)} -74 {f(raya + 8 + c)} -84 {f(raya + c)} -100 "
             f"C {f(raya - 14 + c)} -74 {f(-50 + c)} -66 {f(-78 + c)} -44 C {f(-92 + c)} -30 {f(-100 + c * .3)} -8 {f(-108 + c * .2)} 10 Z")
    return G(_mecha(casco, color, o),
             _linea(f"M {f(-62 + c)} -100 Q {f(-30 + c)} -120 {f(-4 + c)} -116 M {f(36 + c)} -112 Q {f(72 + c)} -100 {f(90 + c)} -66",
                    luz, o * 1.2, opacity=0.85))


def _cortina(s, largo, ancho, abre):
    """Melena trasera: de la coronilla hasta `largo`, con las puntas abiertas."""
    return (f"M {f(-70)} -112 C {f(-10 - 20 * s)} -140 {f(40 - 20 * s)} -134 {f(84)} -108 "
            f"C {f(ancho)} -60 {f(ancho - 10 - 40 * s)} {f(largo * 0.4)} {f(ancho + abre - 50 * s)} {f(largo)} "
            f"L {f(ancho * 0.5 - 40 * s)} {f(largo * 0.86)} L {f(ancho * 0.3 + abre * 0.5 - 50 * s)} {f(largo * 1.06)} "
            f"L {f(-10 - 40 * s)} {f(largo * 0.86)} L {f(-ancho * 0.45 + abre * 0.4 - 50 * s)} {f(largo * 1.02)} "
            f"L {f(-ancho * 0.6 - 40 * s)} {f(largo * 0.84)} L {f(-ancho - 10 + abre * 0.3 - 40 * s)} {f(largo * 0.94)} "
            f"C {f(-ancho + 4 - 30 * s)} {f(largo * 0.4)} {f(-ancho - 6)} -60 -70 -112 Z")


def _pelo_detras(p, psi):
    estilo, color = p.pelo
    if estilo not in MIOS:
        return _detras_base(p, psi)
    s = math.sin(psi)
    fondo = oscuro(color, 0.2)
    if estilo in ("cloud", "zack") and math.cos(psi) < -0.2:
        return G()                 # de espaldas iría por delante y taparía los picos
    if estilo == "sefirot":
        viento = "viento" in p.accesorios
        a, b = _cortina(s, 500, 148, 20), _cortina(s, 470, 150, 150 if viento else 26)
        ciclo_ = ciclo_attr("d", [a, b, a], 1.7 if viento else 4.0)
        return G(_mecha(a, fondo, 7, extra=ciclo_),
                 _linea(f"M -96 -20 C -112 110 -100 240 -124 370 M 96 -20 C 112 110 110 250 150 390", claro(color, 0.3), 9, opacity=0.6))
    if estilo == "tifa":
        a, b = _cortina(s, 280, 124, 6), _cortina(s, 272, 126, 38)
        return G(_mecha(a, fondo, 7, extra=ciclo_attr("d", [a, b, a], 2.6)))
    if estilo == "aerith":
        return G(_mecha(_cortina(s, 120, 116, 8), fondo, 7))
    if estilo == "zack":
        return G(_mecha(_poli([(-100, -40), (-168, 10), (-124, 20), (-160, 84), (-102, 62), (-96, 112), (-50, 60),
                               (60, 60), (96, 108), (100, 60), (152, 80), (122, 20), (160, -4), (100, -40)], -s, 30), fondo, 7))
    if estilo == "cloud":
        return G(_mecha(_poli([(-100, -40), (-146, -4), (-110, 4), (-130, 54), (-90, 40), (-60, 66), (60, 66),
                               (92, 40), (136, 46), (112, 4), (148, -14), (100, -40)], -s, 30), fondo, 7))
    return G()


def _lazo(x, y, k=1.0, o=6, color="#f0588c"):
    d = (f"M {f(x)} {f(y)} C {f(x - 26 * k)} {f(y - 40 * k)} {f(x - 70 * k)} {f(y - 34 * k)} {f(x - 62 * k)} {f(y)} "
         f"C {f(x - 66 * k)} {f(y + 30 * k)} {f(x - 24 * k)} {f(y + 26 * k)} {f(x)} {f(y)} "
         f"C {f(x + 24 * k)} {f(y + 26 * k)} {f(x + 66 * k)} {f(y + 30 * k)} {f(x + 62 * k)} {f(y)} "
         f"C {f(x + 70 * k)} {f(y - 34 * k)} {f(x + 26 * k)} {f(y - 40 * k)} {f(x)} {f(y)} Z")
    return G(_mecha(d, color, o), N("circle", cx=x, cy=y, r=13 * k, fill=claro(color, 0.2), stroke=TINTA, stroke_width=o * 0.8))


def _rasgos(p, psi, o):
    hijos = [_acc_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    estilo, color = p.pelo
    if estilo == "aerith":
        if "sin_lazo" not in ac:
            hijos.append(_lazo(58 - 40 * s, -122, 1.0, o))
        for lado in (-1, 1):
            x = lado * 92 + 14 * s
            d = (f"M {f(x - 4 * lado)} -66 C {f(x + 26 * lado)} -20 {f(x + 2 * lado)} 40 {f(x + 18 * lado)} 112 "
                 f"C {f(x - 14 * lado)} 76 {f(x - 8 * lado)} 20 {f(x - 24 * lado)} -46 Z")
            hijos.append(_mecha(d, color, o))
        bx = -100 + 26 * s
        for i in range(4):
            hijos.append(N("ellipse", cx=bx - 12 * i + (9 if i % 2 else -5), cy=84 + 36 * i, rx=28 - i * 2.5, ry=25,
                           fill=color, stroke=TINTA, stroke_width=o))
        hijos.append(_lazo(bx - 42, 222, 0.6, o))
    elif estilo in ("sefirot", "tifa"):
        ver = 1 if math.cos(psi) > -0.2 else 0
        largo = 290 if estilo == "sefirot" else 170
        for lado in (-1, 1):
            x = lado * 92 + 18 * s
            d = (f"M {f(x - 72 * lado)} -112 C {f(x + 2 * lado)} -96 {f(x + 30 * lado)} -20 {f(x + 14 * lado)} 60 "
                 f"C {f(x + 4 * lado)} 140 {f(x + 40 * lado)} {f(largo * 0.7)} {f(x + 26 * lado)} {f(largo)} "
                 f"C {f(x - 2 * lado)} {f(largo * 0.6)} {f(x - 26 * lado)} 100 {f(x - 8 * lado)} 34 "
                 f"C {f(x)} -30 {f(x - 24 * lado)} -74 {f(x - 72 * lado)} -112 Z")
            hijos.append(_mecha(d, color, o, opacity=ver))
        if estilo == "sefirot":
            # dos flecos largos que caen partidos sobre la frente
            for lado in (-1, 1):
                d = (f"M {f(26 * s)} -126 C {f(lado * 30 + 26 * s)} -104 {f(lado * 66 + 30 * s)} -80 {f(lado * 80 + 30 * s)} -12 "
                     f"C {f(lado * 40 + 30 * s)} -54 {f(lado * 14 + 30 * s)} -70 {f(26 * s)} -126 Z")
                hijos.append(_mecha(d, color, o * 0.8, opacity=ver))
    if "pestanas" in ac:
        for lado in (-1, 1):
            ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = ex + lado * 24 * ek
            hijos.append(_linea(f"M {f(a)} -10 l {f(lado * 11 * ek)} -8 M {f(a)} -2 l {f(lado * 12 * ek)} -2",
                                TINTA, o * 0.75, opacity=ev * 0.9))
    if "casco" in ac:
        c = 14 * s
        hijos.append(_mecha(f"M {f(c - 118)} -28 C {f(c - 126)} -180 {f(c + 126)} -180 {f(c + 118)} -28 "
                            f"Q {f(c)} -76 {f(c - 118)} -28 Z", p.color, o * 1.2))
        hijos.append(_linea(f"M {f(c - 104)} -54 Q {f(c)} -100 {f(c + 104)} -54", claro(p.color, 0.3), o * 2))
    if "visor" in ac:
        hijos.append(N("rect", x=-80 + 60 * s, y=-30, width=160, height=44, rx=20, fill="#2a1520",
                       stroke=TINTA, stroke_width=o))
        hijos.append(_linea(f"M {f(-60 + 60 * s)} -10 h 120", "#ff5648", o * 2.2))
    return G(*hijos)


def _ojo(lado, psi, e, p, mirada, uid, o, parpadeo):
    g = _ojo_base(lado, psi, e, p, mirada, uid, o, parpadeo)
    if p.pelo[0] == "sefirot":
        pila = [g]
        while pila:                                 # pupila de serpiente
            n = pila.pop()
            if n.tag == "ellipse" and n.a.get("fill") == TINTA:
                n.a["rx"] *= 0.36
                n.a["ry"] *= 1.75
            pila.extend(n.hijos)
    return g


def _falda(esq, color, y1_extra, ancho, o, ribete, abierta=False, vuelo=0):
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    ta, tb = esq.xy(esq.piernas3["a"][2]), esq.xy(esq.piernas3["b"][2])
    y0, y1 = (a[1] + b[1]) / 2 - 30, max(ta[1], tb[1]) + y1_extra
    y1 = max(y1, y0 + 80)
    cx, cx1 = (a[0] + b[0]) / 2, (ta[0] + tb[0]) / 2
    w0 = 60 * esq.p.corpulencia
    partes = []
    lados = (-1, 1) if abierta else (0,)
    for s in lados:
        if s:
            v = vuelo if s > 0 else 0
            d = (f"M {f(cx + s * 8)} {f(y0)} L {f(cx + s * w0)} {f(y0)} C {f(cx + s * (w0 + 16))} {f(y0 + 50)} "
                 f"{f(cx1 + s * ancho + v)} {f(y1 - 60)} {f(cx1 + s * (ancho + 8) + v * 1.6)} {f(y1 - v * 0.4)} "
                 f"Q {f(cx1 + s * ancho * 0.7 + v)} {f(y1 + 10)} {f(cx1 + s * ancho * 0.45)} {f(y1)} Z")
        else:
            d = (f"M {f(cx - w0)} {f(y0)} L {f(cx + w0)} {f(y0)} C {f(cx + w0 + 14)} {f(y0 + 40)} {f(cx1 + ancho)} {f(y1 - 40)} "
                 f"{f(cx1 + ancho)} {f(y1)} Q {f(cx1)} {f(y1 + 26)} {f(cx1 - ancho)} {f(y1)} "
                 f"C {f(cx1 - ancho)} {f(y1 - 40)} {f(cx - w0 - 14)} {f(y0 + 40)} {f(cx - w0)} {f(y0)} Z")
        partes.append(_mecha(d, color, o * 1.6))
    if not abierta:
        partes.append(_linea(f"M {f(cx - 18)} {f(y0 + 36)} L {f(cx1 - ancho * 0.45)} {f(y1 - 4)} "
                             f"M {f(cx + 22)} {f(y0 + 36)} L {f(cx1 + ancho * 0.5)} {f(y1 - 6)}", oscuro(color, 0.22), o * 1.4))
        partes.append(_linea(f"M {f(cx1 - ancho + 4)} {f(y1 - 14)} Q {f(cx1)} {f(y1 + 10)} {f(cx1 + ancho - 4)} {f(y1 - 14)}",
                             ribete, o * 2.2))
    return G(*partes)


def _ropa(esq, uid, o, luz):
    p, t = esq.p, esq.p.superior
    g = _torso_base(esq, uid, o, luz)
    dentro = g.hijos[-1].hijos
    frente = math.cos(math.radians(esq.vista.giro)) > 0
    if t == "soldado":
        dentro.append(rig._trazo(esq, [(196, -0.5), (150, 0), (196, 0.5)], TINTA, o * 1.2))
        for sg in (-1, 1):   # correajes del peto
            dentro.append(rig._trazo(esq, [(190, sg * 0.85), (110, sg * 0.55), (20, sg * 0.5)], "#5a4030", 18))
        cinto = [(18, -1.55), (10, 0), (18, 1.55)]
        dentro.append(rig._trazo(esq, cinto, TINTA, 40))
        dentro.append(rig._trazo(esq, cinto, "#5a4030", 30))
        q, v = rig._punto_torso(esq, 12, 0, 1.08)
        dentro.append(N("rect", x=q[0] - 20, y=q[1] - 15, width=40, height=30, rx=6, fill="#c9a456",
                        stroke=TINTA, stroke_width=4, opacity=v))
    elif t == "florista":
        dentro.append(rig._forma(esq, [(196, -0.5), (188, 0), (196, 0.5), (120, 0.42), (80, 0), (120, -0.42)], p.interior, o))
        dentro.append(rig._forma(esq, [(78, -1.6), (70, 0), (78, 1.6), (-30, 1.6), (-30, -1.6)], p.interior, o))
        for h in (150, 116):
            q, v = rig._punto_torso(esq, h, 0, 1.08)
            dentro.append(N("circle", cx=q[0], cy=q[1], r=6, fill="#c9a456", stroke=TINTA, stroke_width=3, opacity=v))
        dentro.append(rig._trazo(esq, [(22, -1.55), (16, 0), (22, 1.55)], "#a8743c", 14))
    elif t == "tirantes":
        dentro.append(rig._forma(esq, [(200, -0.5), (150, 0), (200, 0.5)], p.piel, o))
        for sg in (-1, 1):
            dentro.append(rig._forma(esq, [(202, sg * 1.5), (190, sg * 0.8), (150, sg * 1.1), (140, sg * 1.6)], p.piel, o))
            dentro.append(rig._trazo(esq, [(190, sg * 0.55), (100, sg * 0.62), (12, sg * 0.5)], "#23212e", 13))
        dentro.append(rig._forma(esq, [(34, -1.6), (30, 0), (34, 1.6), (-30, 1.6), (-30, -1.6)], "#1c1a24", o))
    elif t == "gabardina":
        dentro.append(rig._forma(esq, [(196, -0.6), (188, 0), (196, 0.6), (40, 0.05)], p.interior, o))
        for sg in (-1, 1):
            dentro.append(rig._trazo(esq, [(186, sg * 0.75), (110, sg * 0.2), (60, -sg * 0.35)], "#4a4658", 12))
        dentro.append(rig._trazo(esq, [(30, -1.55), (22, 0), (30, 1.55)], "#6e6a7c", 18))
    elif t == "chaleco":
        dentro.append(rig._forma(esq, [(196, -0.7), (188, 0), (196, 0.7), (100, 0.34), (30, 0.2), (30, -0.2), (100, -0.34)],
                                 p.interior, o))
        dentro.append(rig._trazo(esq, [(190, -1.1), (90, 0.1), (20, 1.0)], "#2f2a20", 22))
        dentro.append(rig._trazo(esq, [(16, -1.55), (8, 0), (16, 1.55)], "#4a3626", 26))
    return g


def _hombrera(esq, n, o):
    """Hombrera de metal; va en el brazo para que no la tape."""
    q = esq.xy(esq.brazos3[n][0])
    sg = -1 if n == "a" else 1
    metal = "#a9b4c6" if esq.p.superior == "soldado" else "#8b8fa2"
    d = (f"M {f(q[0] - sg * 34)} {f(q[1] - 18)} C {f(q[0] - sg * 10)} {f(q[1] - 58)} {f(q[0] + sg * 52)} {f(q[1] - 38)} "
         f"{f(q[0] + sg * 46)} {f(q[1] + 24)} Q {f(q[0] + sg * 8)} {f(q[1] + 6)} {f(q[0] - sg * 34)} {f(q[1] - 18)} Z")
    return G(_mecha(d, metal, o * 1.3),
             _linea(f"M {f(q[0] - sg * 14)} {f(q[1] - 27)} Q {f(q[0] + sg * 24)} {f(q[1] - 30)} "
                    f"{f(q[0] + sg * 36)} {f(q[1] - 2)}", "#eef3fa", o))


def _brazo(esq, n, o, luz):
    p = esq.p
    sin_manga = p.superior in ("soldado", "tirantes", "chaleco")
    canon = "canon" in p.accesorios and n == "b"
    if sin_manga:
        esq.p = p.con(superior="camiseta", color=p.piel)
    base = _brazo_base(esq, n, o, luz)
    esq.p = p
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    ang = math.atan2(m[1] - c[1], m[0] - c[0])
    q = (m[0] + math.cos(ang) * 26, m[1] + math.sin(ang) * 26)
    hijos, detras = [base], []
    k = m[2]
    if p.superior in ("soldado", "tirantes"):
        ini = (c[0] + (m[0] - c[0]) * 0.42, c[1] + (m[1] - c[1]) * 0.42)
        guante = "#2a2432" if p.superior == "soldado" else "#2c2834"
        hijos.append(union([(ini, 23 * k, (m[0], m[1]), 20 * k), ((m[0], m[1]), 20 * k, q, 21 * k)], guante, o * 0.8))
        hijos.append(_linea(f"M {f(ini[0] - 16)} {f(ini[1])} L {f(ini[0] + 16)} {f(ini[1])}",
                            "#c9a456" if p.superior == "soldado" else "#c4383c", o * 1.6))
    if canon:
        fin = (m[0] + math.cos(ang) * 100, m[1] + math.sin(ang) * 100)
        ini = (c[0] + (m[0] - c[0]) * 0.1, c[1] + (m[1] - c[1]) * 0.1)
        hijos.append(union([(ini, 40 * k, fin, 34 * k)], "#767e90", o))
        nx, ny = -math.sin(ang), math.cos(ang)
        rayas = ""
        for u in (0.3, 0.58, 0.86):
            x, y = ini[0] + (fin[0] - ini[0]) * u, ini[1] + (fin[1] - ini[1]) * u
            rayas += f"M {f(x - nx * 38)} {f(y - ny * 38)} L {f(x + nx * 38)} {f(y + ny * 38)} "
        hijos.append(_linea(rayas, "#3a4050", o * 2))
        hijos.append(N("circle", cx=fin[0], cy=fin[1], r=22 * k, fill="#1a1c24", stroke="#aab2c4", stroke_width=o * 1.4))
    obj = esq.pose.objeto
    if n == "b" and obj.startswith(("buster", "katana")):
        nombre, _, giro = obj.partition(":")
        arma = buster() if nombre == "buster" else katana()
        detras.append(T("translate", f"{f(q[0])} {f(q[1])}",
                        T("rotate", giro or f(math.degrees(ang) + 90), N("g", extra=arma))))
    if n == "b" and obj == "cesta":
        hijos.append(_cesta_nodo(q[0], q[1] - 6, 0.95))
    if (p.superior == "soldado" and n == "a") or p.superior == "gabardina":
        hijos.append(_hombrera(esq, n, o))
    return G(*detras, *hijos)


def ala(x, y, k=1.0, sentido=1, batir=True):
    """Ala negra de plumas largas; nace en (x, y) y se abre hacia `sentido`."""
    d = ("M 0 0 C 60 -150 190 -250 340 -270 C 326 -230 316 -212 300 -196 L 372 -190 C 340 -156 320 -142 292 -130 "
         "L 356 -106 C 318 -80 290 -72 262 -66 L 312 -30 C 270 -18 240 -16 214 -16 L 250 26 C 206 30 176 26 154 18 "
         "L 170 64 C 96 70 40 46 0 0 Z")
    plumas = ("M 40 -34 C 130 -130 210 -190 300 -230 M 60 -16 C 150 -80 230 -130 320 -172 "
              "M 80 0 C 160 -40 230 -70 310 -96 M 90 18 C 150 0 200 -8 270 -28")
    anim = ciclo("rotate", ["0", "-9", "0"], 1.6) if batir else ""
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(k * sentido)} {f(k)})"><g>{anim}'
            + _p(d, "#14101c", 10) + _p(plumas, "none", 8, "#3d3556") + "</g></g>")


def _figura(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    g = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    p, t = esq.p, esq.p.superior
    atras = math.cos(math.radians(esq.vista.giro)) < -0.3
    if t == "florista":
        rodillas = esq.pose.pierna_a[1][1] < -60
        g.hijos.insert(4, _falda(esq, p.interior, 14 if rodillas else -6, 180 if rodillas else 100, o, "#d96a8a"))
    elif t == "gabardina":
        g.hijos.insert(4, _falda(esq, p.color, 6, 112, o, "", abierta=True, vuelo=40 if "viento" in p.accesorios else 0))
    elif t == "tirantes":
        g.hijos.insert(4, _falda(esq, "#1c1a24", -178, 82, o, "#4a4658"))
    if "buster" in p.accesorios:
        q = esq.xy(esq._torso((34, 110, 0 if not atras else -70)))
        sg = 1 if not atras else -1
        espada = T("translate", f"{f(q[0] + 62 * sg)} {f(q[1] - 100)}", T("rotate", f(218 * sg), N("g", extra=buster())))
        # la empuñadura asoma sobre el hombro y la hoja baja en diagonal tras la espalda
        g.hijos.insert(len(g.hijos) - 2 if atras else 0, espada)
    if "ala" in p.accesorios:
        q = esq.xy(esq._torso((30, 150, -50)))
        g.hijos.insert(0, G(N("g", extra=ala(q[0], q[1], 1.05, 1))))
    return g


rig._torso, rig.figura, rig._brazo = _ropa, _figura, _brazo
cara._accesorios, cara.pelo_delante, cara.pelo_detras, cara._ojo = _rasgos, _pelo_delante, _pelo_detras, _ojo


# ============================================================ piezas comunes

def lienzo(uid, *colores):
    paradas = [(f(i / (len(colores) - 1)), c) for i, c in enumerate(colores)]
    return esc._grad(f"{uid}bg", paradas) + _r(-200, -240, W + 400, H + 480, f"url(#{uid}bg)")


def capas(fondo, medio="", frente=""):
    return esc.Capas(fondo, medio, frente)


def en(x, y, svg, s=1.0, giro=0, espejo=False):
    sx = -s if espejo else s
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(sx)} {f(s)})">{svg}</g>'


def mov(svg, tiempos, valores, dur, curvas=SUAVE):
    return f'<g>{transforma("translate", tiempos, valores, dur, curvas)}{svg}</g>'


def zoom(svg, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})"><g>{transforma("scale", tiempos, [str(v) for v in valores], dur, curvas)}'
            f'<g transform="translate({f(-cx)} {f(-cy)})">{svg}</g></g></g>')


def desde(t, svg, dur, fundido=0.3, hasta=None):
    ts, vs = [0, t, t + fundido], [0, 0, 1]
    if hasta is not None:
        ts, vs = ts + [hasta, hasta + fundido], vs + [1, 0]
    return f'<g opacity="0">{anima("opacity", ts, vs, dur)}{svg}</g>'


def se_va(t, svg, dur, fundido=0.3):
    return f'<g>{anima("opacity", [0, t, t + fundido], [1, 1, 0], dur)}{svg}</g>'


def destello(t, dur, color="#ffffff", pico=0.8, cae=0.45):
    return (f'<rect x="-200" y="-240" width="{W + 400}" height="{H + 480}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.08, t + cae], [0, 0, pico, 0], dur)}</rect>')


def sombra(x, y, rx, op=0.35):
    return _e(x, y + 6, rx, rx * 0.14, "#0c0a18", 0, op)


def silueta(svg, color="#0d0b1c"):
    """Todo de un color: sale más barato que un filtro y queda igual."""
    return re.sub(r'(fill|stroke)="#[0-9a-fA-F]{6}"', rf'\1="{color}"', svg)


def figura(uid, p, pose, x, y, s, giro=0, expr="neutral", luz=-1, mirada=(0, 0), picado=0, respira=True, parpadeo=()):
    a = Actor(p, pose, Vista(giro=giro, picado=picado), expr, mirada, parpadeos=parpadeo, respira=respira, luz=luz)
    return Plano(uid, 4.0)._actor(0, a, Encuadre(x, y, s))


def motas(semilla, cx, cy, rx, ry, n=30, color="#aaffd0", sube=200):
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


def haz(uid, x0, y0, x1, y1, a0, a1, color="#fff2bc", op=0.5, pulso=1.8):
    gid = f"{uid}haz{int(x1)}{int(a1)}"
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{color}" stop-opacity="0.95"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0.12"/></linearGradient></defs>'
            f'<g opacity="{op}">{ciclo_attr("opacity", [op, min(1, op * 1.4), op], pulso)}'
            f'<path d="M {f(x0 - a0)} {f(y0)} L {f(x0 + a0)} {f(y0)} L {f(x1 + a1)} {f(y1)} L {f(x1 - a1)} {f(y1)} Z" fill="url(#{gid})"/></g>')


def llama(x, y, ancho, alto, semilla, color="#ff8a2a", borde=0):
    rnd = random.Random(semilla)

    def d(j):
        pts = [(x - ancho / 2, y), (x - ancho * 0.42, y - alto * (0.35 + j[0])), (x - ancho * 0.22, y - alto * 0.3),
               (x - ancho * 0.08 + j[1] * ancho, y - alto * (0.85 + j[2])), (x + ancho * 0.08, y - alto * 0.45),
               (x + ancho * 0.3 + j[3] * ancho, y - alto * (0.65 + j[4])), (x + ancho / 2, y)]
        return "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + " Z"

    vs = [d([rnd.uniform(-0.14, 0.14) for _ in range(5)]) for _ in range(3)]
    return _p(vs[0], color, borde, extra=ciclo_attr("d", vs + [vs[0]], rnd.uniform(0.55, 0.85)))


def fuego(x, y, ancho, alto, semilla):
    return (llama(x, y, ancho, alto, semilla, "#e0431f") + llama(x, y, ancho * 0.72, alto * 0.72, semilla + 1, "#ff922b")
            + llama(x, y, ancho * 0.42, alto * 0.42, semilla + 2, "#ffe066"))


def brasas(semilla, n=40, color="#ffb347", y0=500, y1=1400):
    return motas(semilla, 512, (y0 + y1) / 2, 460, (y1 - y0) / 2, n, color, 300)


def flor(x, y, r, fase=0.0):
    petalos = "".join(_e(x + r * math.cos(a), y + r * math.sin(a) * 0.7, r * 0.8, r * 0.62, "#ffd83a", 3)
                      for a in (i * math.tau / 5 - 1.57 for i in range(5)))
    return (f'<g>{ciclo("translate", ["0 0", f"{f(r * 0.35)} 0", "0 0"], 2.4, fase)}'
            + _p(f"M {f(x)} {f(y)} q 4 {f(r * 2)} -2 {f(r * 3.4)}", "none", 6, "#3f7a3a")
            + petalos + _e(x, y, r * 0.45, r * 0.4, "#e8861f", 3) + "</g>")


def campo_flores(semilla, x0, x1, y0, y1, n, r=(12, 24)):
    rnd = random.Random(semilla)
    pts = sorted(((rnd.uniform(x0, x1), rnd.uniform(y0, y1)) for _ in range(n)), key=lambda q: q[1])
    return "".join(flor(x, y, r[0] + (r[1] - r[0]) * (y - y0) / (y1 - y0), rnd.uniform(0, 2)) for x, y in pts)


def pluma(x, y, t, dur, dx, dy, giro=200, k=1.0):
    d = "M 0 -34 C 16 -18 14 16 0 34 C -12 14 -14 -16 0 -34 Z"
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(k)})"><g opacity="0">{anima("opacity", [0, t, t + 0.1], [0, 0, 1], dur)}'
            f'<g>{transforma("translate", [0, t, dur], ["0 0", "0 0", f"{f(dx)} {f(dy)}"], dur, [SUAVE, LLEGA])}'
            f'<g>{transforma("rotate", [0, t, dur], [0, 0, giro], dur)}' + _p(d, "#14101c", 4) + "</g></g></g></g>")


# ============================================================== escenarios

def reactor(uid, x, y, k=1.0, fase=0.0, luz=True):
    """Reactor de Mako: tambor de acero, chimeneas y boca verde."""
    cuerpo = (_r(-110, -260, 220, 270, "#242a3c", 7) + _r(-132, -292, 264, 46, "#31394e", 7, 12)
              + _r(-92, -420, 42, 140, "#1c2132", 7) + _r(50, -390, 42, 110, "#1c2132", 7)
              + _p("M -110 -180 H 110 M -110 -80 H 110", "none", 7, "#11141f"))
    verde = "".join(_r(-84 + i * 46, -160, 26, 66, "#5dffa6", 4, 8, ciclo_attr("opacity", [0.55, 1, 0.55], 1.5, fase + i * 0.25))
                    for i in range(4))
    out = f'<g transform="translate({f(x)} {f(y)}) scale({f(k)})">{cuerpo}{verde}'
    if luz:
        out += atm.brillo(f"{uid}rea{int(x)}", 0, -300, 190, 150, "#4dffa0", 0.55)
        out += atm.humo(f"{uid}re{int(x)}", -70, -420, "#5ad6a0", 4, 230, 3.4, 0.8)
    return out + "</g>"


def midgar(uid, hz=900, reactores=((180, 1.0), (850, 0.85)), semilla=4):
    fondo = lienzo(uid, "#070a18", "#0e2430", "#1f5a4c") + esc.edificios(hz - 70, semilla, 90, 320, "#12273a", "#8ff0c0", 0.14)
    medio = "".join(reactor(uid, x, hz, k, i * 0.4) for i, (x, k) in enumerate(reactores))
    medio += esc.edificios(hz + 40, semilla + 3, 30, 130, "#0d1626", "#ffd77a", 0.12, borde=5)
    medio += _r(-200, hz + 30, W + 400, H, "#141a28", 8)
    medio += _p(f"M -200 {hz + 90} H 1230 M -200 {hz + 200} H 1230 M 260 {hz + 90} L 90 {H} M 760 {hz + 90} L 940 {H}",
                "none", 7, "#2a3450")
    return capas(fondo, medio)


def iglesia_ruinas(uid, hz=900):
    fondo = lienzo(uid, "#20314a", "#4a5a6e", "#8a8272")
    muro = [_p(f"M -200 {hz} V 200 L -20 250 L 60 160 L 150 300 L 230 250 V {hz} Z", "#4e4a52", 8),
            _p(f"M 1230 {hz} V 130 L 1070 220 L 990 130 L 900 330 L 800 280 V {hz} Z", "#4e4a52", 8)]
    for x in (250, 512, 774):
        muro.append(_p(f"M {x - 105} {hz} V 520 Q {x} 300 {x + 105} 520 V {hz} Z", "#2c3348", 9))
        muro.append(_p(f"M {x - 80} {hz} V 540 Q {x} 370 {x + 80} 540 V {hz} Z", "#6e86a0", 0, op=0.55))
        muro.append(_p(f"M {x} 410 V {hz} M {x - 80} 640 H {x + 80}", "none", 10, "#2c3348"))
    muro.append(_r(-200, hz, W + 400, H, "#57402f", 8))
    muro.append(_p(f"M -200 {hz + 110} H 1230 M -200 {hz + 260} H 1230 M 200 {hz} L 40 {H} M 824 {hz} L 984 {H}", "none", 6, "#38281e"))
    muro.append(_e(512, hz + 180, 420, 150, "#3f6a38", 0))
    muro.append(haz(uid, 700, -100, 500, hz + 240, 60, 260, "#fff2bc", 0.5))
    muro.append(campo_flores(9, 130, 900, hz + 60, hz + 300, 34))
    frente = campo_flores(19, -60, 260, 1330, 1500, 9, (24, 40)) + campo_flores(23, 760, 1080, 1330, 1500, 9, (24, 40))
    return capas(fondo, "".join(muro), frente + motas(31, 512, 900, 300, 320, 22, "#fff3c4", 180))


def casa_llamas(x, y, w, h, semilla):
    return (_r(x - w / 2, y - h, w, h, "#2a1418", 8)
            + _p(f"M {x - w / 2 - 30} {y - h} L {x} {y - h - w * 0.55} L {x + w / 2 + 30} {y - h} Z", "#1c0c12", 8)
            + _r(x - w * 0.3, y - h * 0.7, w * 0.22, h * 0.3, "#ffb13b", 6,
                 extra=ciclo_attr("fill", ["#ffb13b", "#ff6a21", "#ffb13b"], 0.7))
            + _r(x + w * 0.1, y - h * 0.7, w * 0.22, h * 0.3, "#ff6a21", 6,
                 extra=ciclo_attr("fill", ["#ff6a21", "#ffc44d", "#ff6a21"], 0.6))
            + fuego(x - w * 0.16, y - h - w * 0.22, w * 0.6, h * 0.95, semilla)
            + fuego(x + w * 0.3, y - h + 8, w * 0.44, h * 0.6, semilla + 5))


def nibelheim(uid, hz=900):
    fondo = (lienzo(uid, "#1a0812", "#6e1a18", "#e0641f")
             + _p(f"M -200 {hz} V 620 L 90 420 L 260 610 L 470 330 L 700 620 L 880 470 L 1230 700 V {hz} Z", "#3a0f18", 0)
             + atm.brillo(uid + "f", 512, hz - 80, 700, 380, "#ffb13b", 0.75)
             + atm.humo(uid + "h1", 180, hz - 420, "#2a1016", 6, 520, 4.0, 1.8)
             + atm.humo(uid + "h2", 830, hz - 390, "#2a1016", 6, 520, 4.4, 1.8))
    medio = (casa_llamas(130, hz + 20, 250, 250, 3) + casa_llamas(900, hz + 20, 260, 280, 13)
             + casa_llamas(350, hz - 40, 150, 150, 23) + casa_llamas(690, hz - 40, 160, 170, 33)
             + _r(-200, hz, W + 400, H, "#2a0d10", 8) + _e(512, hz + 150, 300, 80, "#7a2a16", 0, 0.7))
    frente = fuego(-10, H + 20, 300, 330, 41) + fuego(1040, H + 20, 300, 370, 51) + brasas(8, 46)
    return capas(fondo, medio, frente)


def tubo(uid, x, y, w, h, contenido="", fase=0.0):
    rnd = random.Random(int(x + y))
    burbujas = ""
    for _ in range(7):
        bx, p = x + rnd.uniform(-w * 0.36, w * 0.36), rnd.uniform(1.6, 3.0)
        burbujas += (f'<circle cx="{f(bx)}" cy="{f(y - 20)}" r="{f(rnd.uniform(4, 11))}" fill="#d6ffe8" opacity="0.7">'
                     f'<animate attributeName="cy" dur="{f(p)}s" begin="{f(-rnd.uniform(0, p))}s" repeatCount="indefinite" '
                     f'values="{f(y - 20)};{f(y - h + 30)}"/></circle>')
    return (atm.brillo(f"{uid}tb{int(x)}", x, y - h / 2, w * 1.1, h * 0.65, "#3dff94", 0.45)
            + _r(x - w / 2, y - h, w, h, "#1f9e66", 8, w * 0.28)
            + _r(x - w * 0.38, y - h + 20, w * 0.76, h - 40, "#3fd68c", 0, w * 0.22,
                 ciclo_attr("opacity", [0.55, 0.9, 0.55], 2.2, fase))
            + contenido + burbujas
            + _p(f"M {f(x - w * 0.3)} {f(y - h + 60)} V {f(y - 60)}", "none", 12, "#e8fff4", 0.55)
            + _r(x - w / 2 - 20, y - h - 30, w + 40, 48, "#3a4256", 8, 10) + _r(x - w / 2 - 20, y - 14, w + 40, 56, "#3a4256", 8, 10))


def laboratorio(uid, hz=960, tubos=(110, 330, 890)):
    fondo = lienzo(uid, "#060d14", "#0d2228", "#12312e")
    fondo += _p("M -200 300 H 1230 M -200 370 H 1230 M 60 -200 V 300 M 620 -200 V 300", "none", 16, "#1c3440")
    medio = "".join(tubo(uid, x, hz - 40, 150, 440, fase=i * 0.6) for i, x in enumerate(tubos))
    medio += _r(-200, hz, W + 400, H, "#141c26", 8) + _p(f"M -200 {hz + 130} H 1230 M 300 {hz} L 140 {H} M 720 {hz} L 880 {H}",
                                                           "none", 6, "#26364a")
    return capas(fondo, medio)


def cristal(x, y, w, h, giro=0, color="#3f8fd8"):
    d = f"M {f(-w / 2)} 0 L {f(-w * 0.6)} {f(-h * 0.72)} L 0 {f(-h)} L {f(w * 0.6)} {f(-h * 0.7)} L {f(w / 2)} 0 Z"
    return en(x, y, _p(d, color, 7) + _p(f"M 0 {f(-h)} L {f(w * 0.12)} 0 M {f(-w * 0.6)} {f(-h * 0.72)} L {f(w * 0.12)} {f(-h * 0.55)}",
                                         "none", 5, "#bfe8ff", 0.8)
              + _p(f"M {f(-w / 2)} 0 L {f(-w * 0.6)} {f(-h * 0.72)} L 0 {f(-h)} L {f(w * 0.12)} 0 Z", "#8fd0ff", op=0.35), 1, giro)


def agua(y, semilla=5, n=18, color="#9fdcff"):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, yy, w = rnd.uniform(-40, 1000), rnd.uniform(y + 30, H), rnd.uniform(40, 130)
        out += (f'<g opacity="0.45">{ciclo("translate", ["0 0", "30 0", "0 0"], rnd.uniform(2.4, 4), rnd.uniform(0, 3))}'
                + _p(f"M {f(x)} {f(yy)} h {f(w)}", "none", 6, color) + "</g>")
    return out


def onda(x, y, t, dur, rx=240, color="#d8f2ff", n=3):
    out = ""
    for i in range(n):
        t0 = t + i * 0.3
        if t0 + 0.2 >= dur:
            break
        out += (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="4" ry="1" fill="none" stroke="{color}" stroke-width="7" opacity="0">'
                f'{anima("rx", [0, t0, dur], [4, 4, rx], dur, [SUAVE, LLEGA])}{anima("ry", [0, t0, dur], [1, 1, rx * 0.26], dur, [SUAVE, LLEGA])}'
                f'{anima("opacity", [0, t0, t0 + 0.05, min(dur, t0 + 1.4)], [0, 0, 1, 0], dur)}</ellipse>')
    return out


def templo(uid, hz=880, altar=True):
    fondo = (lienzo(uid, "#071233", "#123a78", "#3f8fc8") + atm.brillo(uid + "l", 512, 420, 460, 520, "#cfeeff", 0.55)
             + "".join(cristal(x, hz, w, h, g, "#2a5ea8") for x, w, h, g in
                       ((300, 90, 420, -6), (420, 60, 560, 2), (610, 70, 600, -3), (730, 96, 400, 7))))
    medio = "".join(cristal(x, hz + 20, w, h, g) for x, w, h, g in
                    ((-10, 150, 640, 8), (140, 110, 470, -7), (890, 120, 500, 6), (1040, 160, 690, -8)))
    medio += _r(-200, hz, W + 400, H, "#0f3560", 6) + agua(hz)
    if altar:
        medio += (_e(512, hz + 250, 300, 82, "#5a86b8", 8) + _e(512, hz + 228, 300, 82, "#a8cbe8", 8)
                  + _e(512, hz + 224, 215, 56, "none", 6, color="#4a78ac"))
    return capas(fondo, medio, motas(77, 512, 900, 440, 380, 26, "#bfeaff", 160))


def meteoro(uid, x, y, r, t=None, dur=4.0, rompe=False):
    """El meteorito: roca en brasa con cola y vetas que laten."""
    rnd = random.Random(int(r))
    pts = [(x + r * rnd.uniform(0.86, 1.08) * math.cos(i * math.tau / 14), y + r * rnd.uniform(0.86, 1.08) * math.sin(i * math.tau / 14))
           for i in range(14)]
    cola = (f"M {f(x - r * 0.7)} {f(y - r * 0.7)} C {f(x + r * 0.4)} {f(y - r * 1.9)} {f(x + r * 1.4)} {f(y - r * 2.1)} {f(x + r * 2.3)} {f(y - r * 2.3)} "
            f"C {f(x + r * 1.7)} {f(y - r * 1.3)} {f(x + r * 1.5)} {f(y - r * 0.3)} {f(x + r * 0.7)} {f(y + r * 0.7)} Z")
    crat = "".join(_e(x + r * a, y + r * b, r * c, r * c * 0.75, "#4a1420", 6) for a, b, c in
                   ((-0.4, -0.3, 0.2), (0.3, 0.1, 0.27), (-0.15, 0.48, 0.14), (0.36, -0.5, 0.11)))
    vetas = (f"M {f(x - r * 0.8)} {f(y + r * 0.1)} L {f(x - r * 0.3)} {f(y + r * 0.15)} L {f(x - r * 0.1)} {f(y - r * 0.2)} "
             f"L {f(x + r * 0.15)} {f(y - r * 0.55)} M {f(x - r * 0.3)} {f(y + r * 0.15)} L {f(x - r * 0.45)} {f(y + r * 0.65)} "
             f"M {f(x + r * 0.55)} {f(y + r * 0.05)} L {f(x + r * 0.85)} {f(y + r * 0.3)}")
    return (atm.brillo(uid + "met", x, y, r * 2.1, r * 2.1, "#ff6a1f", 0.8)
            + _p(cola, "#ff7a26", 0, op=0.75, extra=ciclo_attr("opacity", [0.55, 0.9, 0.55], 0.8))
            + _p("M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + " Z", "#8a2c24", 10) + crat
            + _p(vetas, "none", max(6, r * 0.06), "#ffc04a", extra=ciclo_attr("opacity", [0.5, 1, 0.5], 0.9)))


def cielo_rojo(uid, hz=1000, ciudad=True):
    fondo = lienzo(uid, "#1e0410", "#7a1220", "#e0532a")
    for i in range(5):
        fondo += (f'<g opacity="0.5">{ciclo("translate", ["0 0", "-50 0", "0 0"], 6 + i, i)}'
                  + _e(120 + i * 230, 250 + (i * 137) % 420, 270, 34, "#3a0814") + "</g>")
    medio = ""
    if ciudad:
        medio = esc.edificios(hz, 12, 70, 230, "#22060f", "#ffb04a", 0.12, borde=5) + _r(-200, hz - 4, W + 400, H, "#16040c")
    return capas(fondo, medio)


def planeta(uid, x, y, r):
    """El planeta con venas de Mako que se ven latir."""
    venas = ""
    rnd = random.Random(6)
    for i in range(11):
        a = -math.pi * (0.1 + 0.8 * i / 10)
        px, py = x, y
        d = f"M {f(px)} {f(py)}"
        for k in (0.35, 0.65, 0.97):
            aa = a + rnd.uniform(-0.18, 0.18)
            d += f" L {f(x + r * k * math.cos(aa))} {f(y + r * k * math.sin(aa))}"
        venas += _p(d, "none", 12, "#7dffb8", extra=ciclo_attr("opacity", [0.3, 1, 0.3], 1.4, i * 0.17))
    return (atm.brillo(uid + "pl", x, y, r * 1.35, r * 1.35, "#3dff9c", 0.55)
            + _e(x, y, r, r, "#163f5c", 10) + _e(x - r * 0.3, y - r * 0.62, r * 0.34, r * 0.16, "#2f6e4e", 0)
            + _e(x + r * 0.38, y - r * 0.55, r * 0.26, r * 0.2, "#2f6e4e", 0) + venas)


# ==================================================================== planos

def S001():
    """Primer plano de Cloud: se lleva la mano a la sien y los recuerdos se le rompen encima."""
    uid, dur = "S001", DUR["S001"]
    fondo = lienzo(uid, "#0b0a24", "#1c2450", "#0f3d3a") + atm.brillo(uid + "c", 512, 760, 620, 700, "#45e0a8", 0.45)
    rnd = random.Random(4)
    trozos = ""
    sitios = ((210, 560, 1.05, -14), (820, 540, 1.0, 12), (170, 1130, 0.9, 9), (850, 1110, 1.05, -10),
              (130, 850, 0.6, 20), (900, 820, 0.55, -18))
    for i, (x, y, k, g) in enumerate(sitios):
        cid = f"{uid}tz{i}"
        d = "M -100 -130 L 80 -150 L 120 40 L 20 150 L -115 80 Z"
        if i in (0, 3):
            dentro = figura(uid + f"z{i}", ZACK, POSES["de_pie"], 0, 640 * 0.6, 0.6, 0, "feliz", respira=False)
        elif i == 1:
            dentro = _r(-160, -180, 320, 360, "#c2471f") + fuego(0, 150, 220, 250, 70)
        else:
            dentro = _r(-160, -180, 320, 360, ["#2b4f86", "#7a3a5e", "#3a6a58"][i % 3])
        pieza = (f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">{_r(-160, -180, 320, 360, "#c9a878")}{dentro}</g>'
                 + _p(d, "none", 12) + _p(d, "none", 5, "#e8f6ff"))
        dx, dy = (512 - x) * 0.75, (800 - y) * 0.75
        flota = f'<g>{ciclo("translate", ["0 0", f"0 {f(rnd.uniform(14, 28))}", "0 0"], rnd.uniform(2, 3), i * 0.4)}{pieza}</g>'
        llega = (f'<g>{transforma("translate", [0, 0.55], [f"{f(dx)} {f(dy)}", "0 0"], dur, LLEGA)}'
                 f'<g>{transforma("rotate", [0, 0.6], [-g * 3, 0], dur, LLEGA)}{flota}</g></g>')
        trozos += en(x, y, llega, k, g)
    base = Pose(brazo_a=((14, 4), (10, 6)), brazo_b=((14, 4), (10, 6)))
    sien = base.con(brazo_b=((50, 40), (196, 14)), mano_b="abierta", cabeza_ladeo=8, cabeza_baja=8)
    a = Actor(CLOUD, base, Vista(giro=6), "sorpresa",
              claves=[(0.3, {}), (1.1, {"pose": sien, "expresion": "dolor"}), (2.3, {}),
                      (2.9, {"pose": sien.con(cabeza_baja=0, cabeza_ladeo=3), "expresion": "miedo"})],
              parpadeos=(2.45,))
    enc = encuadrar("primer", a.esqueleto(), x=512, ajuste=0.64, dy=380)
    return Plano(uid, dur, capas(fondo, trozos), actores=[(a, enc)], atmosfera=motas(3, 512, 1100, 460, 300, 24),
                 rotulos=[rotulo("CLOUD STRIFE", 295, 92, t=0.35)], foco=(512, 800), t_foto=1.9)


def S002():
    """Americano en Midgar: el mercenario cruza los brazos y una moneda vuela."""
    uid, dur = "S002", DUR["S002"]
    base = POSES["decidido"]
    pose = base.con(brazo_b=((14, 36), (-62, 74)), mano_b="puno", cabeza_ladeo=-6, ladeo=3)
    a = Actor(CLOUD, base, Vista(giro=-18), "neutral",
              claves=[(0.2, {}), (0.9, {"pose": pose, "expresion": "desprecio"}), (2.0, {}),
                      (2.5, {"pose": pose.con(cabeza_baja=-4)})], parpadeos=(1.7,))
    enc = encuadrar("americano", a.esqueleto(), x=430, ajuste=1.04, dy=60)
    moneda = (_e(0, 0, 40, 40, "#f4c542", 8) + _e(0, 0, 22, 22, "none", 6, color="#a87d1c"))
    giro = (f'<g>{ciclo("scale", ["1 1", "0.15 1", "1 1"], 0.42)}{moneda}</g>')
    vuela = en(800, 930, f'<g>{transforma("translate", [0, 0.1, 0.8, 1.6, 2.2], ["0 0", "0 0", "0 -380", "0 -60", "0 -100"], dur, [SUAVE, LLEGA, ARRANCA, LLEGA])}{giro}</g>')
    bolsa = en(800, 1000, _p("M -40 -50 C -110 10 -120 100 0 108 C 120 100 110 10 40 -50 Z", "#8a6434", 9)
               + _p("M -52 -48 H 52", "none", 16, "#3a2a18") + _p("M -34 -54 L -48 -100 L 0 -74 L 48 -100 L 34 -54 Z", "#8a6434", 9)
               + _p("M -22 16 Q 0 -6 22 14 Q -26 40 22 52 Q 0 74 -24 56 M 0 -8 V 76", "none", 9, "#f4c542"))
    return Plano(uid, dur, midgar(uid, 880, ((150, 0.95), (880, 0.75))), actores=[(a, enc)],
                 delante=mov(bolsa, [0, 0.45], ["300 0", "0 0"], dur, LLEGA) + vuela,
                 atmosfera=motas(12, 512, 1150, 460, 260, 18), foco=(430, 640), t_foto=1.25)


def _soldado_def(uid):
    return f'<defs><g id="{uid}tropa">{figura(uid + "tr", TROPA, POSES["decidido"], 0, 0, 1.0, 0, "determinacion", respira=False)}</g></defs>'


def S003():
    """Picado general: la torre de Shinra y filas de soldados; la élite en el centro."""
    uid, dur = "S003", DUR["S003"]
    fondo = (lienzo(uid, "#0a0d22", "#1a2a4a", "#2f6a66") + esc.edificios(760, 8, 80, 260, "#15253c", "#8ff0c0", 0.14))
    torre = (_p("M 342 780 L 372 300 L 430 260 L 448 90 H 576 L 594 260 L 652 300 L 682 780 Z", "#2a3450", 9)
             + _p("M 448 90 L 512 -20 L 576 90 Z", "#3a466a", 9)
             + "".join(_r(396 + (i % 3) * 88, 330 + (i // 3) * 62, 56, 30, "#8fe8ff", 4, 4,
                          ciclo_attr("opacity", [0.4, 1, 0.4], 1.6 + (i % 4) * 0.3, i * 0.2)) for i in range(18))
             + atm.brillo(uid + "t", 512, 140, 300, 260, "#7fd8ff", 0.5))
    focos = "".join(f'<g>{ciclo("rotate", [f"{-s * 9} {x} 780", f"{s * 9} {x} 780", f"{-s * 9} {x} 780"], 3.2)}'
                    + haz(uid, x, 780, x + s * 90, 60, 14, 80, "#cfe8ff", 0.28) + "</g>" for x, s in ((150, 1), (880, -1)))
    suelo = _r(-200, 776, W + 400, H, "#1c2238", 8) + _p(f"M -200 900 H 1230 M -200 1100 H 1230 M 380 776 L 120 {H} M 644 776 L 904 {H}", "none", 7, "#343c5c")
    filas = ""
    for fila, (y, s, n) in enumerate(((900, 0.36, 6), (1030, 0.45, 5), (1200, 0.56, 4))):
        paso = 150 + fila * 34
        for i in range(n):
            x = 512 + (i - (n - 1) / 2) * paso
            if fila == 2 and i in (1, 2):
                continue
            u = f'<use href="#{uid}tropa" transform="translate({f(x)} {y}) scale({s})"/>'
            filas += sombra(x, y, 110 * s) + mov(u, [0.05 * i + fila * 0.12, 0.6 + 0.05 * i + fila * 0.12], ["0 -46", "0 0"], dur, LLEGA)
    elite = (sombra(512, 1330, 170) + atm.brillo(uid + "e", 512, 1030, 300, 380, "#8fe8ff", 0.5)
             + figura(uid + "e", CLOUD.con(nombre="elite", pelo=("corto", "#2a2030"), color="#4a2f7a", accesorios=("buster",)),
                      POSES["decidido"], 512, 1335, 0.86, 0, "determinacion"))
    elite = mov(elite, [0.2, 0.9], ["0 90", "0 0"], dur, LLEGA)
    return Plano(uid, dur, capas(fondo, focos + torre + suelo + _soldado_def(uid)), detras=filas + elite,
                 rotulos=[rotulo("SOLDADO", 310, 96, color="#ffffff", caja="#3f7fd8", t=0.5)],
                 foco=(512, 700), t_foto=2.6)


def S004():
    """Contrapicado: Avalancha planta cara; Barret alza el brazo-ametralladora."""
    uid, dur = "S004", DUR["S004"]
    bajo = Pose(brazo_a=((22, 6), (10, 20)), brazo_b=((20, 10), (16, 30)), mano_a="puno", pierna_a=((14, 0), (10, 0)),
                pierna_b=((14, 0), (10, 0)))
    alto = bajo.con(brazo_b=((128, 16), (174, 10)), brazo_a=((34, 20), (-10, 80)), cabeza_baja=-4)
    b = Actor(BARRET, bajo, Vista(giro=-10, picado=-10), "determinacion",
              claves=[(0.15, {}), (0.75, {"pose": alto, "expresion": "furia"})], parpadeos=(2.2,))
    c = Actor(CLOUD, POSES["decidido"], Vista(giro=24, picado=-10), "determinacion", parpadeos=(1.6,), fase=0.7)
    r = Actor(REBELDE, POSES["brazos_cruzados"], Vista(giro=-30, picado=-10), "determinacion", parpadeos=(2.8,), fase=1.3)
    actores = [(r, Encuadre(460, 1220, 0.84)), (c, Encuadre(255, 1420, 1.06)), (b, Encuadre(665, 1450, 1.16))]
    disparos = ""
    q = b.esqueleto().brazos3["b"]
    c_, m_ = b.esqueleto().xy(q[1]), b.esqueleto().xy(q[2])
    ang = math.atan2(m_[1] - c_[1], m_[0] - c_[0])
    cx, cy = actores[2][1].punto((m_[0] + math.cos(ang) * 150, m_[1] + math.sin(ang) * 150))
    for i, t in enumerate((0.85, 1.05, 1.25, 2.2, 2.4)):
        estrella = "M 0 -74 L 18 -22 L 72 -34 L 34 6 L 58 56 L 8 32 L -22 72 L -24 22 L -74 10 L -28 -12 L -48 -62 L -8 -30 Z"
        disparos += desde(t, en(cx + (i % 2) * 14, cy, _p(estrella, "#ffd447", 7) + _e(0, 0, 24, 24, "#fff6cc"), 0.9, i * 37), dur, 0.03, t + 0.09)
    return Plano(uid, dur, midgar(uid, 960, ((110, 1.25), (930, 1.1)), 9), actores=actores, delante=disparos,
                 atmosfera=motas(5, 512, 1200, 460, 200, 18, "#ffd07a"),
                 rotulos=[rotulo("AVALANCHA", 312, 92, caja="#d8473a", t=0.4)], foco=(540, 700), t_foto=1.9)


def S005():
    """Gran general: los reactores chupan el Mako del planeta por tuberías que laten."""
    uid, dur = "S005", DUR["S005"]
    fondo = lienzo(uid, "#04040f", "#0b1430", "#142044")
    rnd = random.Random(15)
    fondo += "".join(_e(rnd.uniform(0, W), rnd.uniform(0, 900), 3, 3, "#ffffff", 0, rnd.uniform(0.3, 0.9)) for _ in range(46))
    tubos = ""
    for i, (x0, x1) in enumerate(((300, 190), (512, 512), (724, 836))):
        y1 = 520 if x1 == 512 else 640
        d = f"M {x0} {980 if x0 == 512 else 1030} C {x0} 800 {x1} 830 {x1} {y1}"
        tubos += _p(d, "none", 60) + _p(d, "none", 40, "#2f8a66")
        tubos += (f'<path d="{d}" fill="none" stroke="#b8ffd8" stroke-width="20" stroke-linecap="round" stroke-dasharray="26 62">'
                  f'<animate attributeName="stroke-dashoffset" dur="0.8s" repeatCount="indefinite" values="88;0"/></path>')
    torres = (atm.brillo(uid + "h", 512, 560, 620, 380, "#2a6a78", 0.8) + reactor(uid, 190, 690, 0.95)
              + reactor(uid, 836, 690, 0.95, 0.5) + reactor(uid, 512, 560, 0.8, 0.9))
    mundo = planeta(uid, 512, 1350, 500)
    apaga = f'<rect x="-200" y="820" width="{W + 400}" height="800" fill="#04040f" opacity="0">{anima("opacity", [0.4, dur], [0, 0.42], dur)}</rect>'
    return Plano(uid, dur, capas(fondo, mundo + tubos + apaga + torres), atmosfera=motas(16, 512, 1000, 300, 200, 26, "#8dffc0", 340),
                 foco=(512, 900), t_foto=1.8)


def S006():
    """Sobre el hombro de Cloud: Aerith, entre las flores, le ofrece una."""
    uid, dur = "S006", DUR["S006"]
    base = Pose(brazo_a=((12, 10), (8, 30)), brazo_b=((18, 26), (10, 70)), mano_b="sujeta", objeto="cesta")
    da = base.con(brazo_a=((26, 46), (30, 84)), mano_a="sujeta", cabeza_ladeo=-10, torso=7)
    a = Actor(AERITH, base, Vista(giro=-22), "feliz",
              claves=[(0.25, {}), (1.0, {"pose": da, "expresion": DULCE})], parpadeos=(1.9,))
    enc = encuadrar("americano", a.esqueleto(), x=610, ajuste=1.03, dy=130)
    mx, my = enc.punto(a.esqueleto().marca("mano_a"))
    mano = desde(0.55, en(mx - 6, my - 40, flor(0, 0, 26)), dur, 0.3)
    c = Actor(CLOUD, POSES["de_pie"], Vista(giro=168), "neutral", parpadeos=(), fase=0.5)
    enc_c = Encuadre(150, 1900, 1.72)
    return Plano(uid, dur, esc.desenfocar(iglesia_ruinas(uid, 820), uid, 3), actores=[(a, enc), (c, enc_c)],
                 delante=mano, rotulos=[rotulo("AERITH", 310, 100, caja="#e85a86", t=0.45)], foco=(610, 700), t_foto=1.9)


def _cetra(x, y, s, t, dur, i):
    """Silueta de un antepasado que se deshace en luz."""
    d = ("M -46 -250 C -60 -330 60 -330 46 -250 C 80 -232 96 -190 104 -130 L 128 30 L 82 30 L 86 0 L 108 200 "
         "H -108 L -86 0 L -82 30 L -128 30 L -104 -130 C -96 -190 -80 -232 -46 -250 Z")
    cuerpo = _p(d, "#a8ffd8", 8, "#ffffff", 0.8)
    return en(x, y, f'<g>{anima("opacity", [0, t, t + 0.55], [0.95, 0.95, 0.0], dur)}'
                    f'<g>{transforma("translate", [0, t, t + 0.55], ["0 0", "0 0", "0 -90"], dur)}{cuerpo}</g></g>'
                    f'<g>{motas(100 + i, 0, 0, 80, 170, 10, "#c9ffe4", 260)}</g>', s)


def S007():
    """General frontal: los Cetra se desvanecen uno a uno y solo queda ella."""
    uid, dur = "S007", DUR["S007"]
    fondo = (lienzo(uid, "#041a22", "#0a3f42", "#177a62") + atm.brillo(uid + "a", 512, 850, 560, 700, "#9affd2", 0.5))
    vias = "".join(_p(f"M -100 {y} C 200 {y - 180} 420 {y + 150} 640 {y - 40} S 960 {y - 100} 1130 {y - 20}", "none", w, "#8dffcf", 0.3,
                      ciclo_attr("stroke-width", [w, w * 2, w], 2.6, w * 0.1)) for y, w in ((380, 10), (640, 16), (1200, 14)))
    gente = "".join(_cetra(x, y, s, t, dur, i) for i, (x, y, s, t) in enumerate(
        ((160, 850, 0.8, 0.35), (860, 850, 0.8, 0.8), (310, 760, 0.62, 1.25), (714, 760, 0.62, 1.65), (512, 690, 0.5, 2.0))))
    suelo = _e(512, 1330, 430, 90, "#0c4a40", 6) + campo_flores(44, 200, 830, 1270, 1390, 18, (10, 18))
    base = Pose(brazo_a=((14, 30), (-50, 92)), brazo_b=((14, 30), (-50, 92)), mano_a="puno", mano_b="puno")
    a = Actor(AERITH, base, Vista(giro=0), "neutral",
              claves=[(0.3, {}), (1.0, {"expresion": CERRADOS, "pose": base.con(cabeza_baja=10)}), (2.0, {}),
                      (2.6, {"expresion": "tristeza", "pose": base.con(cabeza_baja=0)})], parpadeos=())
    return Plano(uid, dur, capas(fondo, vias + gente + suelo), actores=[(a, Encuadre(512, 1330, 1.08))],
                 atmosfera=motas(48, 512, 1150, 440, 220, 24, "#c9ffe4", 320), foco=(512, 800), t_foto=1.35)


def S008():
    """Contrapicado: Sefirot surge de la niebla, abre el ala y el pelo ondea."""
    uid, dur = "S008", DUR["S008"]
    fondo = (lienzo(uid, "#030812", "#0b2a2c", "#1f6b4a") + atm.brillo(uid + "m", 512, 520, 430, 430, "#9dffb8", 0.55)
             + _e(512, 520, 250, 250, "#d9ffe0", 0, 0.85))
    medio = (_p("M -200 1200 V 940 L 60 860 L 170 930 L 260 800 L 330 940 H 720 L 800 820 L 880 920 L 1000 850 L 1230 960 V 1200 Z", "#061410", 8)
             + atm.niebla(uid, 4, 1180, "#5ad69a", 0.5))
    base = Pose(brazo_a=((14, 4), (10, 8)), brazo_b=((26, 8), (18, 20)), mano_b="puno", pierna_a=((10, 0), (7, 0)),
                pierna_b=((10, 0), (7, 0)), cabeza_baja=16, objeto="katana:146")
    alza = base.con(cabeza_baja=2, brazo_b=((40, 14), (30, 34)))
    a = Actor(SEFIROT, base, Vista(giro=14, picado=-14), CERRADOS,
              claves=[(0.45, {}), (1.0, {"expresion": FRIO, "pose": alza})], parpadeos=())
    enc = encuadrar("contrapicado", a.esqueleto(), x=450, ajuste=0.72, dy=240)
    q = enc.punto(a.esqueleto().xy(a.esqueleto()._torso((30, 150, -50))))
    abre = en(q[0], q[1], zoom(ala(0, 0, 1.3, 1), 0, 0, [0.1, 0.9], [0.12, 1], dur))
    plumas = "".join(pluma(820 + 30 * i, 500 + 110 * i, 0.7 + 0.2 * i, dur, -260 - 40 * i, 380, 260, 0.8) for i in range(4))
    sube = mov(f'<g>{anima("opacity", [0, 0.5], [0, 1], dur)}{abre}</g>', [0, 0.6], ["0 40", "0 0"], dur, LLEGA)
    return Plano(uid, dur, capas(fondo, medio), detras=sube, actores=[(a, enc)], delante=plumas,
                 atmosfera=motas(81, 512, 1200, 460, 200, 22, "#8dffb0", 340),
                 rotulos=[rotulo("SEFIROT", 305, 104, color="#ffffff", caja="#2f8f5a", t=0.55)],
                 foco=(512, 700), t_foto=1.8)


def S009():
    """Gran general: Nibelheim arde; Sefirot se vuelve entre las llamas y Cloud lo ve."""
    uid, dur = "S009", DUR["S009"]
    base = Pose(brazo_b=((24, 4), (16, 10)), mano_b="puno", objeto="katana:158")
    s = Actor(SEFIROT, base.con(cabeza_baja=6), Vista(giro=140), FRIO,
              claves=[(1.0, {}), (1.9, {"pose": base.con(cabeza_giro=-112, cabeza_baja=6)})], parpadeos=())
    llamas_det = fuego(400, 1100, 200, 240, 91) + fuego(640, 1100, 220, 270, 95)
    nino = Actor(CLOUD.con(nombre="cloudnino", accesorios=()), Pose(brazo_a=((26, 0), (14, 10)), brazo_b=((26, 0), (14, 10)),
                                                                    mano_a="abierta", mano_b="puno"),
                 Vista(giro=152), "miedo", parpadeos=(), claves=[(0.5, {}), (1.1, {"pose": Pose(brazo_a=((34, 20), (60, 70)), brazo_b=((16, 0), (10, 8)), mano_a="abierta", torso=9)})])
    frente = fuego(512, 1190, 190, 90, 97)
    return Plano(uid, dur, nibelheim(uid, 900), detras=llamas_det,
                 actores=[(s, Encuadre(570, 1140, 0.86)), (nino, Encuadre(225, 1420, 0.88))], delante=frente,
                 foco=(540, 850), t_foto=2.8)


def _feto(x, y):
    """El niño encogido que flota en el tubo: piel clara y pelo plateado."""
    piel = "#f6dccb"
    return en(x, y, _p("M -10 -20 C 62 -30 84 62 50 108 C 26 140 -46 138 -62 100 C -70 80 -40 76 -14 84 C 8 70 -34 40 -10 -20 Z", piel, 8)
              + _p("M 40 60 C 6 66 -30 90 -46 104 M -2 12 C -40 24 -50 48 -28 58", "none", 22)
              + _p("M 40 60 C 6 66 -30 90 -46 104 M -2 12 C -40 24 -50 48 -28 58", "none", 11, piel)
              + _e(-12, -62, 62, 60, piel, 8)
              + _p("M -74 -58 C -78 -150 52 -156 54 -66 C 62 -34 48 -10 38 -4 C 40 -40 30 -70 14 -84 C -14 -66 -46 -84 -74 -58 Z", "#e6ebf4", 7)
              + _p("M -46 -52 q 13 9 26 0 M 0 -52 q 11 8 22 0 M -20 -26 q 10 6 20 0", "none", 6), 1.15)


def S010():
    """Americano de perfil: Sefirot apoya la mano en el tubo donde flota un niño de pelo plateado."""
    uid, dur = "S010", DUR["S010"]
    esc_ = laboratorio(uid, 1080, (70, 250))
    nino = f'<g>{ciclo("translate", ["0 0", "0 26", "0 0"], 2.6)}{_feto(690, 780)}</g>'
    gran = tubo(uid, 690, 1150, 330, 740, nino)
    expediente = en(690, 400, _r(-180, -46, 360, 92, "#e8e2cc", 8, 8)
                    + f'<text x="0" y="18" text-anchor="middle" font-family="Arial Black, sans-serif" font-size="48" fill="{TINTA}">PROYECTO S</text>')
    base = Pose(brazo_a=((12, 4), (8, 8)), brazo_b=((12, 4), (8, 8)))
    toca = base.con(brazo_b=((24, 66), (20, 96)), mano_b="abierta", torso=8, cabeza_baja=6)
    a = Actor(SEFIROT.con(accesorios=()), base, Vista(giro=58), "neutral",
              claves=[(0.2, {}), (1.1, {"pose": toca, "expresion": "sorpresa"}), (2.3, {}),
                      (3.0, {"pose": toca.con(cabeza_baja=16), "expresion": "tristeza"})], parpadeos=(1.8,))
    enc = encuadrar("americano", a.esqueleto(), x=300, ajuste=0.96, dy=200)
    halo = desde(1.1, atm.brillo(uid + "toque", 540, 860, 150, 150, "#d8fff0", 0.85), dur, 0.4)
    return Plano(uid, dur, esc_, detras=gran + mov(expediente, [0.1, 0.6], ["0 -200", "0 0"], dur, LLEGA),
                 actores=[(a, enc)], delante=halo, atmosfera=motas(10, 690, 900, 200, 300, 20, "#c9ffe4", 220),
                 foco=(540, 800), t_foto=2.0)


def _criatura(uid, dur):
    """El ser alienígena: cabeza pálida ladeada, un ojo y zarcillos."""
    zarc = ""
    for i, (x, l) in enumerate(((-110, 260), (-60, 330), (0, 290), (60, 340), (112, 250))):
        a = f"M {x} 30 C {x - 60} 120 {x + 50} 200 {x - 20} {l}"
        b = f"M {x} 30 C {x + 50} 120 {x - 60} 200 {x + 26} {l}"
        zarc += _p(a, "none", 34, extra=ciclo_attr("d", [a, b, a], 1.6 + i * 0.2))
        zarc += _p(a, "none", 22, "#8a5a9a", extra=ciclo_attr("d", [a, b, a], 1.6 + i * 0.2))
    cabeza = (_p("M -130 -40 C -150 -200 130 -220 140 -50 C 146 40 60 96 0 96 C -70 96 -124 46 -130 -40 Z", "#b7a4c8", 9)
              + _p("M -100 -120 C -20 -90 -30 -20 -112 10 M 30 -176 C 10 -110 60 -80 126 -100", "none", 9, "#7a5a8a")
              + _e(40, -26, 44, 30, "#2a0c28", 8) + _e(40, -26, 14, 26, "#ff3f8e", 0, 1, ciclo_attr("rx", [14, 4, 14], 1.2)))
    return f'<g>{ciclo("rotate", ["-5", "5", "-5"], 3.0)}{zarc}{cabeza}</g>'


def S011():
    """Primerísimo de Sefirot: la sonrisa se tuerce y detrás flota el ser del que salió."""
    uid, dur = "S011", DUR["S011"]
    fondo = lienzo(uid, "#12051e", "#3a0f3c", "#0d3a34")
    gran = tubo(uid, 512, 1000, 560, 860, en(512, 420, _criatura(uid, dur), 1.05))
    a = Actor(SEFIROT.con(accesorios=()), Pose(cabeza_baja=4), Vista(giro=-4), "neutral",
              claves=[(0.35, {}), (1.0, {"expresion": LOCO, "pose": Pose(cabeza_baja=16, cabeza_ladeo=-9)}), (1.7, {}),
                      (2.2, {"pose": Pose(cabeza_baja=12, cabeza_ladeo=7)})], parpadeos=())
    enc = encuadrar("primer", a.esqueleto(), x=520, ajuste=0.72, dy=520)
    tinte = f'<rect x="-200" y="-240" width="{W + 400}" height="{H + 480}" fill="#c0124a" opacity="0">{anima("opacity", [0, 0.9, 1.1, 1.3, 1.5], [0, 0, 0.3, 0.05, 0.2], dur)}</rect>'
    return Plano(uid, dur, capas(fondo, gran), actores=[(a, enc)], delante=tinte,
                 atmosfera=motas(111, 512, 1200, 460, 200, 18, "#ff8ac0", 260), foco=(512, 900), t_foto=1.8)


def S012():
    """Gran general: el meteorito cae sobre la ciudad y Sefirot lo llama desde una viga."""
    uid, dur = "S012", DUR["S012"]
    met = meteoro(uid, 660, 450, 205)
    cae = mov(zoom(met, 660, 450, [0, dur], [0.55, 1.08], dur, SUAVE), [0, dur], ["130 -190", "-20 30"], dur)
    viga = _p("M -200 1190 L 470 1150 L 500 1186 L 470 1226 L -200 1270 Z", "#0c040a", 8) + _p("M 60 1250 L 130 1600 M 250 1236 L 160 1600", "none", 30, "#0c040a")
    base = Pose(brazo_b=((20, 6), (14, 10)), objeto="katana:150")
    llama_ = base.con(brazo_a=((120, 26), (146, 18)), mano_a="abierta", cabeza_baja=-10)
    a = Actor(SEFIROT, base, Vista(giro=22), FRIO, claves=[(0.2, {}), (1.0, {"pose": llama_})], parpadeos=())
    e = Encuadre(270, 1188, 0.56)
    negro = silueta(Plano(uid + "s", dur)._actor(0, a, e), "#12060c")
    contorno = atm.brillo(uid + "cz", 280, 960, 220, 300, "#ffb057", 0.7)
    ojos = desde(1.0, atm.brillo(uid + "oj", 278, 850, 40, 26, "#6dffa0", 1.0), dur, 0.3)
    return Plano(uid, dur, cielo_rojo(uid, 1180), detras=cae + viga + contorno + negro + ojos,
                 atmosfera=brasas(12, 36, "#ff9a3a", 600, 1300), foco=(560, 600), t_foto=2.0)


def S013():
    """Contrapicado: Sefirot asciende con los brazos abiertos y un aro de luz: quiere ser dios."""
    uid, dur = "S013", DUR["S013"]
    rayos = "".join(f'<path d="M 512 640 L {f(512 + 1400 * math.cos(a - 0.06))} {f(640 + 1400 * math.sin(a - 0.06))} '
                    f'L {f(512 + 1400 * math.cos(a + 0.06))} {f(640 + 1400 * math.sin(a + 0.06))} Z" fill="#ffd9a0"/>'
                    for a in (i * math.tau / 16 for i in range(16)))
    rayos = f'<g opacity="0.3"><g>{ciclo("rotate", ["0 512 640", "22.5 512 640"], 2.4, curvas="0.4 0.4 0.6 0.6")}{rayos}</g></g>'
    f_ = cielo_rojo(uid, 1350, False)
    fondo = f_.fondo + meteoro(uid, 830, 380, 120) + rayos + atm.brillo(uid + "d", 512, 640, 520, 520, "#fff0c0", 0.75)
    base = Pose(brazo_a=((18, 0), (12, 6)), brazo_b=((18, 0), (12, 6)), pierna_a=((4, -6), (2, -22)), pierna_b=((6, 0), (4, -8)),
                cabeza_baja=10)
    abre = base.con(brazo_a=((88, 14), (112, 12)), brazo_b=((88, 14), (112, 12)), mano_a="abierta", mano_b="abierta", cabeza_baja=-6)
    a = Actor(SEFIROT, base, Vista(giro=0, picado=-14), CERRADOS,
              claves=[(0.15, {}), (1.0, {"pose": abre, "expresion": LOCO})], parpadeos=())
    enc = Encuadre(512, 1300, 0.95)
    q = enc.punto(a.esqueleto().xy(a.esqueleto()._torso((0, 150, -50))))
    alas = en(q[0], q[1], zoom(ala(30, 0, 1.3, 1) + ala(-30, 0, 1.3, -1), 0, 0, [0.2, 1.1], [0.25, 1], dur))
    aro = en(512, 470, f'<g>{transforma("scale", [0, 0.9, 1.4], ["0", "0", "1"], dur, LLEGA)}'
             + _e(0, 0, 190, 56, "none", 26) + _e(0, 0, 190, 56, "none", 14, color="#ffe070") + "</g>")
    sube = transforma("translate", [0, dur], ["0 110", "0 -30"], dur)
    cuerpo = Plano(uid, dur)._actor(0, a, enc)
    nubes = atm.niebla(uid, 13, 1420, "#ff8a52", 0.55, 7)
    return Plano(uid, dur, capas(fondo), detras=f'<g>{sube}{alas}{cuerpo}{aro}</g>' + nubes,
                 atmosfera=brasas(13, 30, "#ffe6a0", 500, 1400), foco=(512, 640), t_foto=1.9)


def S014():
    """General en el templo de cristal: Aerith se arrodilla en el altar y junta las manos."""
    uid, dur = "S014", DUR["S014"]
    base = POSES["de_rodillas"].con(brazo_a=((14, 20), (-20, 60)), brazo_b=((14, 20), (-20, 60)))
    reza = base.con(brazo_a=((12, 34), (-46, 102)), brazo_b=((12, 34), (-46, 102)), mano_a="puno", mano_b="puno",
                    cabeza_baja=14)
    a = Actor(AERITH, base, Vista(giro=-12), "neutral",
              claves=[(0.15, {}), (0.95, {"pose": reza, "expresion": CERRADOS})], parpadeos=())
    luz = haz(uid, 512, -150, 512, 1110, 50, 250, "#e8f6ff", 0.4)
    ondas = onda(512, 1140, 0.3, dur, 420, n=5)
    return Plano(uid, dur, templo(uid, 880), detras=luz + ondas, actores=[(a, Encuadre(512, 1150, 0.92))],
                 delante=desde(1.1, atm.brillo(uid + "m", 512, 850, 120, 120, "#ffffff", 0.8), dur, 0.6),
                 foco=(512, 850), t_foto=1.9)


def S015():
    """Detalle: las manos sostienen la materia blanca, que despierta y sube en anillos."""
    uid, dur = "S015", DUR["S015"]
    fondo = lienzo(uid, "#061030", "#123a6e", "#2a7aa8") + atm.brillo(uid + "a", 512, 760, 640, 640, "#bff4e0", 0.5)
    fondo += "".join(cristal(x, 1560, w, h, g, "#1f4c8c") for x, w, h, g in ((60, 170, 760, 8), (970, 180, 820, -9)))

    def mano(lado):
        brazo = _p(f"M {512 + lado * 560} 1700 L {512 + lado * 150} 1100", "none", 190) \
            + _p(f"M {512 + lado * 560} 1700 L {512 + lado * 150} 1100", "none", 170, "#c4333f") \
            + _p(f"M {512 + lado * 190} 1150 L {512 + lado * 130} 1076", "none", 132) \
            + _p(f"M {512 + lado * 190} 1150 L {512 + lado * 130} 1076", "none", 114, "#f8d7bf")
        cuenco = (f"M {512 + lado * 190} 1010 C {512 + lado * 210} 1120 {512 + lado * 80} 1150 {512 + lado * 4} 1140 "
                  f"L {512 + lado * 4} 1040 C {512 + lado * 70} 1060 {512 + lado * 130} 1020 {512 + lado * 140} 930 "
                  f"C {512 + lado * 144} 892 {512 + lado * 196} 894 {512 + lado * 196} 940 Z")
        dedos = "".join(_p(f"M {512 + lado * a} {b} L {512 + lado * c} {d}", "none", 50)
                        + _p(f"M {512 + lado * a} {b} L {512 + lado * c} {d}", "none", 34, "#f8d7bf")
                        for a, b, c, d in ((168, 960, 150, 870), (130, 1020, 74, 990), (92, 1062, 30, 1040)))
        return brazo + _p(cuenco, "#f8d7bf", 10) + dedos

    anillos = "".join(
        f'<circle cx="512" cy="790" r="70" fill="none" stroke="#d8fff0" stroke-width="9" opacity="0">'
        f'<animate attributeName="r" dur="1.8s" begin="{f(0.4 + i * 0.45)}s" repeatCount="indefinite" values="80;380"/>'
        f'<animate attributeName="opacity" dur="1.8s" begin="{f(0.4 + i * 0.45)}s" repeatCount="indefinite" values="0;0.9;0"/></circle>'
        for i in range(4))
    orbe = (atm.brillo(uid + "o", 512, 790, 290, 290, "#ffffff", 0.95) + _e(512, 790, 104, 104, "#e9fff6", 9)
            + _e(512, 790, 70, 70, "#ffffff", 0, 0.9, ciclo_attr("r", [60, 74, 60], 1.0))
            + _p("M 448 750 Q 470 704 520 710", "none", 14, "#ffffff"))
    orbe = f'<g>{transforma("translate", [0, 0.2, 2.2], ["0 130", "0 130", "0 -90"], dur)}{ciclo("translate", ["0 0", "0 -14", "0 0"], 1.8)}{orbe}</g>'
    columna = desde(0.9, haz(uid, 512, -200, 512, 800, 130, 40, "#d8fff0", 0.55), dur, 0.8)
    manos_ = mov(mano(-1) + mano(1), [0, 0.5], ["0 90", "0 0"], dur, LLEGA)
    return Plano(uid, dur, capas(fondo), detras=columna + anillos + manos_ + orbe,
                 atmosfera=motas(15, 512, 900, 360, 260, 34, "#e8fff6", 360), foco=(512, 800), t_foto=2.0)


def S016():
    """
    La pérdida, sin sangre: la katana baja en silueta sobre Aerith ante Cloud; fundido a blanco,
    ella sonríe con los ojos cerrados y su lazo cae al agua.
    """
    uid, dur = "S016", DUR["S016"]
    corte = 2.35
    f1 = templo(uid, 900)
    reza = POSES["de_rodillas"].con(brazo_a=((12, 34), (-46, 102)), brazo_b=((12, 34), (-46, 102)), mano_a="puno",
                                    mano_b="puno", cabeza_baja=14)
    contraluz = atm.brillo(uid + "cl", 620, 640, 420, 620, "#f4fbff", 0.95)
    aer = silueta(figura(uid + "a", AERITH, reza, 640, 1160, 0.72, -30, CERRADOS, respira=False))
    cae = Pose(brazo_a=((40, 40), (6, 66)), brazo_b=((30, 30), (-8, 40)), mano_b="puno", pierna_a=((14, -10), (8, -50)),
               pierna_b=((10, 30), (4, -40)), cabeza_baja=16, torso=10)
    sef = silueta(figura(uid + "s", SEFIROT, cae, 630, 800, 0.62, -12, FRIO, respira=False))
    # el ala negra y la hoja, grandes, para que se le reconozca en silueta
    alas = silueta(ala(600, 520, 0.95, -1) + ala(660, 520, 0.95, 1))
    hoja_ = (_p("M 596 560 L 596 930 L 618 1000 L 626 930 L 626 560 Z", "#0d0b1c", 9, "#f4fbff")
             + _p("M 560 548 H 662 M 611 548 V 470", "none", 22, "#0d0b1c"))
    sef = alas + sef + hoja_
    sef = mov(sef, [0, 0.2, 1.95, 2.3], ["0 -460", "0 -380", "0 -40", "0 30"], dur, [SUAVE, ARRANCA, SUAVE])
    estela = desde(0.3, _p("M 630 -200 L 630 300", "none", 44, "#dff6ff", 0.45), dur, 0.3)
    corre = Pose(brazo_a=((30, 60), (50, 88)), brazo_b=((16, -40), (14, 20)), mano_a="abierta", mano_b="puno",
                 pierna_a=((4, -28), (3, -70)), pierna_b=((4, 44), (3, -4)), torso=18, cabeza_baja=-8)
    c = Actor(CLOUD, POSES["de_pie"], Vista(giro=58), "sorpresa", parpadeos=(),
              claves=[(0.4, {}), (1.3, {"pose": corre, "expresion": "miedo"})])
    enc_c = Encuadre(205, 1350, 0.82)
    grito = mov(Plano(uid + "c", dur)._actor(0, c, enc_c), [0, 0.5, 2.3], ["-70 0", "-50 0", "40 0"], dur)
    parte1 = se_va(corte, contraluz + aer + estela + sef + grito, dur, 0.1)
    # segunda parte: su sonrisa y el lazo que cae al agua
    a2 = figura(uid + "p", AERITH.con(accesorios=("pestanas", "sin_lazo")), Pose(cabeza_ladeo=-9, cabeza_baja=3), 512, 1540, 1.28, -6, PAZ)
    agua2 = (_r(-200, 1150, W + 400, H, "#123f70", 8) + agua(1150, 16, 16)
             + onda(700, 1240, corte + 1.25, dur, 300, n=3))
    lazo = _lazo(0, 0, 1.5, 7)
    lazo_svg = escribir([lazo])
    caida = (f'<g>{transforma("translate", [0, corte, corte + 0.45, corte + 0.85, corte + 1.25, corte + 1.7], ["800 420", "800 420", "720 640", "790 860", "700 1230", "700 1255"], dur, [SUAVE, SUAVE, SUAVE, SUAVE, SUAVE])}'
             f'<g>{transforma("rotate", [0, corte, corte + 0.45, corte + 0.85, corte + 1.25], [-24, -24, 22, -20, 4], dur)}{lazo_svg}</g></g>')
    parte2 = desde(corte, lienzo(uid + "b", "#bfe4ff", "#5a9ad0", "#1d4a84") + atm.brillo(uid + "p2", 512, 640, 520, 560, "#ffffff", 0.8)
                   + a2 + agua2 + caida, dur, 0.1)
    return Plano(uid, dur, f1, detras=parte1 + parte2, delante=destello(corte - 0.12, dur, "#ffffff", 1.0, 0.7),
                 atmosfera=motas(16, 512, 1100, 460, 260, 18, "#e8f8ff", 220), foco=(560, 700), t_foto=1.75, camara=1)


def S017():
    """Medio: Cloud ante un espejo roto que le devuelve a un recluta con casco."""
    uid, dur = "S017", DUR["S017"]
    fondo = lienzo(uid, "#0a0c1e", "#1a2040", "#2a2448") + atm.brillo(uid + "a", 700, 700, 480, 620, "#8ab4ff", 0.35)
    marco = "M 510 440 Q 710 340 930 440 L 930 1270 L 510 1270 Z"
    recluta = figura(uid + "r", RECLUTA, Pose(brazo_a=((12, 0), (8, 4)), brazo_b=((12, 0), (8, 4))), 718, 1440, 1.1, -14, "miedo",
                     parpadeo=(1.9,))
    cid = f"{uid}esp"
    grietas = ("M 690 620 L 600 470 M 690 620 L 870 500 M 690 620 L 928 760 M 690 620 L 560 800 L 512 900 "
               "M 690 620 L 730 520 L 720 400 M 560 800 L 640 900 M 870 500 L 850 620 L 928 760")
    espejo = (f'<clipPath id="{cid}"><path d="{marco}"/></clipPath>' + _p(marco, "#5a7ab0")
              + f'<g clip-path="url(#{cid})">{recluta}' + _p("M 540 1100 L 800 420", "none", 60, "#ffffff", 0.14) + "</g>"
              + _p(marco, "none", 30) + _p(marco, "none", 16, "#b89a58")
              + f'<path d="{grietas}" fill="none" stroke="#eef6ff" stroke-width="7" stroke-linejoin="round" stroke-dasharray="1400" stroke-dashoffset="1400">'
                f'{anima("stroke-dashoffset", [0.9, 1.35], [1400, 0], dur, LLEGA)}</path>')
    base = Pose(brazo_a=((12, 4), (8, 8)), brazo_b=((12, 4), (8, 8)))
    mira = base.con(brazo_b=((40, 34), (184, 20)), mano_b="abierta", cabeza_baja=6, torso=4)
    a = Actor(CLOUD, base, Vista(giro=34), "neutral",
              claves=[(0.4, {}), (1.3, {"pose": mira, "expresion": "miedo"}), (2.4, {}),
                      (2.9, {"expresion": "tristeza", "pose": mira.con(cabeza_baja=14)})], parpadeos=(0.7,))
    enc = encuadrar("medio", a.esqueleto(), x=290, ajuste=0.9, dy=260)
    suelo = _r(-200, 1270, W + 400, H, "#141428", 8)
    trozos = "".join(en(x, y, mov(_p("M -30 -20 L 34 -6 L -6 34 Z", "#8ab4e8", 6), [t, t + 0.6], ["0 -220", "0 0"], dur, ARRANCA), k)
                     for x, y, k, t in ((520, 1290, 1.0, 1.3), (880, 1310, 0.8, 1.5), (640, 1330, 0.6, 1.7)))
    return Plano(uid, dur, capas(fondo, espejo + suelo), actores=[(a, enc)], delante=desde(1.35, trozos, dur, 0.1),
                 atmosfera=atm.polvo(17, 22, "#cfe0ff"), foco=(600, 700), t_foto=2.3)


def S018():
    """Recuerdo dorado: el hueco que ocupaba Cloud se revela como Zack, riendo y con la espada."""
    uid, dur = "S018", DUR["S018"]
    fondo = (lienzo(uid, "#4a2a5a", "#d8724a", "#ffd58a") + atm.brillo(uid + "s", 512, 760, 620, 620, "#fff0c0", 0.85)
             + "".join(_e(x, y, rx, 30, "#ffc89a", 0, 0.6) for x, y, rx in ((160, 520, 200), (860, 640, 230), (240, 880, 260))))
    medio = (_p("M -200 1150 C 100 1040 260 1120 460 1080 C 700 1030 880 1110 1230 1060 V 1700 H -200 Z", "#5a3040", 8))
    pose = Pose(brazo_a=((16, 6), (10, 14)), brazo_b=((60, 20), (168, 16)), mano_b="puno", cabeza_ladeo=-7,
                pierna_a=((10, 0), (7, 0)), pierna_b=((10, 0), (7, 0)), objeto="buster:38")
    ladea = pose.con(cabeza_ladeo=6, torso=3)
    zk = ZACK.con(accesorios=("cicatriz",))
    z = Actor(zk, pose, Vista(giro=-10, picado=-6), "feliz", claves=[(1.6, {}), (2.4, {"pose": ladea}), (2.9, {}), (3.5, {"pose": pose})],
              parpadeos=(2.7,))
    enc = encuadrar("contrapicado", z.esqueleto(), x=470, ajuste=0.84, dy=300)
    cl = Actor(CLOUD.con(accesorios=()), pose, Vista(giro=-10, picado=-6), "feliz", parpadeos=())
    antes = se_va(0.85, Plano(uid + "cl", dur)._actor(0, cl, enc), dur, 0.7)
    ahora = desde(0.75, Plano(uid + "zk", dur)._actor(0, z, enc), dur, 0.55)
    barrido = (f'<g>{transforma("translate", [0, 0.55, 1.5], ["0 900", "0 900", "0 -900"], dur)}'
               f'<rect x="-200" y="600" width="1430" height="70" fill="#fff6d0" opacity="0.75"/></g>')
    cl_lejos = desde(1.6, _e(816, 560, 120, 120, "#2a1c48", 10)
                     + f'<clipPath id="{uid}med"><circle cx="816" cy="560" r="115"/></clipPath><g clip-path="url(#{uid}med)">'
                     + figura(uid + "m", CLOUD.con(accesorios=()), POSES["de_pie"], 816, 970, 0.66, -10, "sorpresa") + "</g>"
                     + _e(816, 560, 120, 120, "none", 10), dur, 0.4)
    return Plano(uid, dur, capas(fondo, medio), detras=antes + ahora, delante=barrido + cl_lejos,
                 atmosfera=motas(18, 512, 1100, 460, 260, 26, "#fff2bc", 260),
                 rotulos=[rotulo("ZACK", 305, 110, caja="#e08a2a", t=0.95)], foco=(512, 750), t_foto=2.3)


def S019():
    """Americano: Tifa se agacha y le tiende la mano a Cloud, sentado y hundido."""
    uid, dur = "S019", DUR["S019"]
    fondo = (lienzo(uid, "#141a3a", "#2f4a6e", "#6aa0a0") + atm.brillo(uid + "l", 660, 560, 460, 520, "#ffe6b0", 0.65))
    medio = (esc.edificios(980, 19, 60, 260, "#1f3350", "#ffd77a", 0.16) + _r(-200, 976, W + 400, H, "#27304a", 8)
             + haz(uid, 800, -100, 560, 1280, 40, 300, "#fff0c8", 0.3))
    pie = Pose(brazo_a=((14, 0), (8, 6)), brazo_b=((14, 0), (8, 6)))
    tiende = pie.con(brazo_a=((30, 56), (50, 84)), mano_a="abierta", torso=20, cabeza_ladeo=8, cabeza_baja=8,
                     pierna_a=((8, 16), (5, -8)), pierna_b=((10, -8), (8, -14)))
    t = Actor(TIFA, pie, Vista(giro=-34), "tristeza",
              claves=[(0.2, {}), (1.1, {"pose": tiende, "expresion": DULCE})], parpadeos=(2.3,))
    hundido = POSES["sentado"].con(brazo_a=((12, 24), (-10, 56)), brazo_b=((14, 10), (8, 20)), cabeza_baja=22, torso=14)
    alza = hundido.con(brazo_b=((34, 60), (48, 96)), mano_b="abierta", cabeza_baja=-10, torso=2)
    c = Actor(CLOUD.con(accesorios=()), hundido, Vista(giro=52), "tristeza",
              claves=[(1.2, {}), (2.4, {"pose": alza, "expresion": "sorpresa"}), (3.2, {}), (3.8, {"expresion": SERENO})],
              parpadeos=(0.8,))
    espada = en(130, 1210, buster(9), 1.2, 168)
    enc_t = Encuadre(690, 1270, 1.02)
    enc_c = Encuadre(285, 1330, 0.98)
    return Plano(uid, dur, capas(fondo, medio), detras=espada + sombra(690, 1270, 170) + sombra(285, 1270, 170),
                 actores=[(c, enc_c), (t, enc_t)], atmosfera=motas(19, 560, 1000, 380, 300, 22, "#ffe9b0", 200),
                 foco=(512, 800), t_foto=2.7)


def S020():
    """El final: Cloud derriba a Sefirot y la oración de Aerith frena el meteorito."""
    uid, dur = "S020", DUR["S020"]
    f_ = cielo_rojo(uid, 1220)
    met = meteoro(uid, 770, 420, 165)
    met = mov(met, [0, 1.6, 2.1], ["90 -110", "0 0", "14 -20"], dur, [LLEGA, SUAVE])
    ora = figura(uid + "a", AERITH, Pose(brazo_a=((14, 34), (-48, 100)), brazo_b=((14, 34), (-48, 100)), mano_a="puno",
                                         mano_b="puno", cabeza_baja=12), 250, 1280, 1.22, 18, CERRADOS)
    aerith = desde(0.9, atm.brillo(uid + "ae", 250, 640, 300, 380, "#b8ffd8", 0.9)
                   + f'<g opacity="0.9">{silueta_suave(ora)}</g>', dur, 0.8)
    vias = ""
    for i, (x0, cx) in enumerate(((60, 300), (330, 430), (560, 640), (960, 940))):
        d = f"M {x0} 1500 C {x0 - 80} 1000 {cx + 120} 900 {660 + i * 30} {520 + i * 26}"
        vias += (f'<path d="{d}" fill="none" stroke="#9dffd0" stroke-width="{22 - i * 2}" stroke-linecap="round" stroke-dasharray="1600" stroke-dashoffset="1600" opacity="0.8">'
                 f'{anima("stroke-dashoffset", [1.4 + i * 0.12, 2.7 + i * 0.12], [1600, 0], dur)}</path>')
    escudo = desde(2.2, atm.brillo(uid + "es", 700, 500, 330, 300, "#d8fff0", 0.9)
                   + _p("M 540 420 C 520 560 640 690 820 660", "none", 30, "#eafff5"), dur, 0.35)
    atras = Pose(brazo_a=((100, -10), (130, -16)), brazo_b=((70, -16), (96, -30)), mano_a="abierta", mano_b="abierta",
                 pierna_a=((14, 26), (6, -10)), pierna_b=((12, 48), (4, 10)), torso=-30, cabeza_baja=-14, cabeza_ladeo=10)
    s = figura(uid + "s", SEFIROT, atras, 720, 1340, 0.76, -40, "dolor")
    s = mov(s, [0, 0.55, 1.5, dur], ["0 0", "0 0", "20 -20", "90 -70"], dur, [SUAVE, LLEGA, SUAVE])
    s = f'<g>{anima("opacity", [0, 2.6, 4.4], [1, 1, 0.1], dur)}{s}</g>'
    carga = Pose(brazo_a=((40, 20), (150, 30)), brazo_b=((104, 6), (164, -4)), mano_a="puno", mano_b="puno",
                 pierna_a=((12, -20), (8, -40)), pierna_b=((12, 34), (6, 2)), torso=-6, objeto="buster:-30")
    tajo = carga.con(brazo_a=((30, 60), (10, 90)), brazo_b=((60, 66), (66, 92)), torso=20, objeto="buster:108")
    carga = carga.con(objeto="buster:-30")
    c = Actor(CLOUD.con(accesorios=()), carga, Vista(giro=30), "furia", parpadeos=(),
              claves=[(0.25, {}), (0.6, {"pose": tajo})])
    enc = Encuadre(375, 1330, 0.76)
    arco = desde(0.45, _p("M 430 700 C 660 720 790 900 720 1160 C 720 960 620 800 430 700 Z", "#ffffff", 0, op=0.92), dur, 0.08, 1.2)
    plumas = "".join(pluma(740, 960 + 20 * i, 0.6 + i * 0.08, dur, dx, dy, 300, 0.9)
                     for i, (dx, dy) in enumerate(((180, -200), (100, -300), (190, 40), (40, -240), (150, -90), (-30, -330))))
    return Plano(uid, dur, capas(f_.fondo, f_.medio), detras=met + aerith + vias + escudo + s + plumas,
                 actores=[(c, enc)], delante=arco + destello(0.55, dur, "#ffffff", 0.8) + destello(2.25, dur, "#c9ffe6", 0.55),
                 atmosfera=motas(20, 512, 1150, 460, 260, 30, "#b8ffd8", 420), foco=(520, 800), t_foto=2.9)


def silueta_suave(svg):
    """Aparición: el mismo dibujo teñido hacia la luz verde."""
    return re.sub(r'(fill|stroke)="(#[0-9a-fA-F]{6})"', lambda m: f'{m[1]}="{mezcla(m[2], "#b8ffd8", 0.45)}"', svg)


def S021():
    """Primer plano de cierre: Cloud mira a cámara; detrás asoma la sombra de Zack."""
    uid, dur = "S021", DUR["S021"]
    f_ = cielo_rojo(uid, 1200)
    fondo = (lienzo(uid, "#10142e", "#4a2a52", "#d8624a") + atm.brillo(uid + "a", 512, 700, 600, 600, "#ffd9a0", 0.5)
             + mov(meteoro(uid, 880, 560, 62), [0, dur], ["0 0", "24 -30"], dur))
    zk = figura(uid + "z", ZACK.con(accesorios=()), Pose(cabeza_ladeo=8), 785, 1640, 1.3, -14, "feliz")
    zk = desde(0.6, f'<g opacity="0.65">{silueta_suave(zk)}</g>', dur, 1.0)
    a = Actor(CLOUD, Pose(cabeza_baja=12), Vista(giro=8), "neutral",
              claves=[(0.15, {}), (0.8, {"pose": Pose(cabeza_baja=2, cabeza_ladeo=-5), "expresion": "sorpresa"}), (1.5, {}),
                      (2.3, {"pose": Pose(cabeza_baja=4, cabeza_ladeo=6), "expresion": SERENO})], parpadeos=(1.8,))
    enc = encuadrar("primer", a.esqueleto(), x=360, ajuste=0.68, dy=450)
    return Plano(uid, dur, capas(fondo, f_.medio), detras=zk, actores=[(a, enc)],
                 atmosfera=motas(21, 512, 1150, 460, 260, 22, "#ffe9b0", 260),
                 rotulos=[rotulo("¿LO SABÍAS?", 310, 104, t=0.6)], foco=(440, 850), t_foto=2.7)


PLANOS = {f_.__name__: f_ for f_ in (S001, S002, S003, S004, S005, S006, S007, S008, S009, S010, S011, S012, S013,
                                     S014, S015, S016, S017, S018, S019, S020, S021)}


# ==================================================================== hojas

HOJAS = ("cloud", "aerith", "sefirot", "tifa", "zack", "barret")


def hoja_personaje(nombre):
    uid = "h" + nombre
    fondo = _r(-160, -200, W + 320, H + 400, "#e9ebe4")
    firme = Pose(pierna_a=((9, 0), (6, 0)), pierna_b=((9, 0), (6, 0)), brazo_a=((18, 0), (10, 6)), brazo_b=((18, 0), (10, 6)))
    p, pose, expr, s = {
        "cloud": (CLOUD, firme.con(mano_a="puno", mano_b="puno"), "determinacion", 1.3),
        "aerith": (AERITH, firme.con(brazo_b=((22, 24), (14, 70)), mano_b="sujeta", objeto="cesta"), DULCE, 1.32),
        "sefirot": (SEFIROT.con(accesorios=("ala",)), firme.con(brazo_b=((30, 8), (20, 20)), mano_b="puno", objeto="katana:167"), FRIO, 1.18),
        "tifa": (TIFA, firme.con(brazo_a=((20, 30), (-30, 100)), mano_a="puno", mano_b="puno"), "determinacion", 1.32),
        "zack": (ZACK, firme, "feliz", 1.3),
        "barret": (BARRET, firme.con(brazo_b=((44, 24), (60, 50)), mano_a="puno"), "determinacion", 1.2),
    }[nombre]
    cuerpo = figura(uid, p, pose, 500, 1340, s, 8, expr)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'{fondo}{sombra(500, 1340, 240, 0.18)}{cuerpo}</svg>')


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in HOJAS]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    ids = [a for a in argv if a in PLANOS] if argv else list(PLANOS)
    hojas = [a for a in argv if a in HOJAS] if argv else list(HOJAS)
    SALIDA.mkdir(parents=True, exist_ok=True)
    if ids:
        render.producir([PLANOS[i]() for i in ids], SALIDA, video=False)
    if hojas:
        with render.Navegador() as nav, tempfile.TemporaryDirectory() as tmp:
            for n in hojas:
                ruta = Path(tmp) / f"{n}.svg"
                ruta.write_text(hoja_personaje(n), encoding="utf-8")
                render.png(nav, ruta, SALIDA / f"{n}.png", 0.5)
                print(n, "ok", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
