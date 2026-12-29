"""
«Red Dead Redemption: la historia de John Marston»: 19 planos verticales y las
hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/marston.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/marston.py S003 ross     # solo esos

Salida: data/ilustraciones/red_dead_redemption_la_historia_de_john_marston/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Las piezas del Oeste (sombreros, chaleco, paisaje, caballos) son copia de las del
otro vídeo de la saga para que John y Dutch se vean igual en los dos; no se
importan porque cada vídeo cambia la librería en su propio proceso.
"""
import json
import math
import random
import sys
import tempfile
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, union, escribir, anima,  # noqa: E402
                     transforma, ciclo, lerp, suave, SUAVE, LLEGA, ARRANCA)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo, FUENTE  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "red_dead_redemption_la_historia_de_john_marston"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-01" / NOMBRE / "planos.json"
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2) for p in json.loads(_TANDA.read_text("utf-8"))["planos"]}


# ================================================================== reparto
# John y Dutch mantienen cara, pelo, sombrero y paleta del otro vídeo de la saga.

JOHN = Personaje("john", piel="#d3a07c", pelo=("melena", "#171216"), ojos="#4a3a2a",
                 superior="cuero", color="#8a4a38", interior="#c9b596", pantalon="#343a4a",
                 zapatos="#2a1a12", mandibula="cuadrada", corpulencia=1.0, barba="sombra",
                 accesorios=("sombrero_negro", "cicatrices", "chaleco", "cinturon"))
DUTCH = Personaje("dutch", piel="#dcab87", pelo=("engominado", "#151018"), ojos="#2e1c12",
                  superior="abrigo", color="#3b3448", interior="#efe9da", pantalon="#2c2833",
                  zapatos="#141016", mandibula="fina", corpulencia=1.06, barba="sombra",
                  accesorios=("bigote_fino", "raya_pelo", "canas", "chaleco", "leontina", "cinturon"))
# el Dutch joven del recuerdo, tal cual en el otro vídeo
DUTCH_JOVEN = DUTCH.con(superior="camisa", color="#efe9da", interior="#f7f2e6", barba="",
                        accesorios=("bigote_fino", "raya_pelo", "chaleco", "leontina", "cinturon"))
JOHN_NINO = JOHN.con(pelo=("puntas", "#171216"), superior="camisa", color="#b7a888", pantalon="#6a5a48", barba="", corpulencia=0.8,
                     mandibula="redonda", accesorios=("tirantes",))
ABIGAIL = Personaje("abigail", piel="#edc2a0", pelo=("raya", "#5a341e"), ojos="#4a6a5a",
                    superior="abrigo", color="#5f7f9a", interior="#efe4cc", pantalon="#4a6480",
                    zapatos="#3a2418", mandibula="fina", corpulencia=0.84,
                    accesorios=("mono", "falda", "delantal", "pestanas"))
JACK = Personaje("jack", piel="#efc6a6", pelo=("puntas", "#3a2216"), ojos="#3a2a1a", superior="camisa",
                 color="#c9a45a", interior="#efe4cc", pantalon="#4a4a5a", zapatos="#3a2418",
                 mandibula="redonda", corpulencia=0.82, accesorios=("tirantes",))
JACK_ADULTO = Personaje("jack_adulto", piel="#dcab87", pelo=("melena", "#2c1a12"), ojos="#3a2a1a",
                        superior="cuero", color="#5a4a3a", interior="#c9b596", pantalon="#3a3440",
                        zapatos="#2a1a12", mandibula="cuadrada", corpulencia=0.98, barba="sombra",
                        accesorios=("sombrero_negro", "cinturon"))
ROSS = Personaje("ross", piel="#e0b096", pelo=("corto", "#8f8a86"), ojos="#6a8aa8", superior="traje",
                 color="#33353f", interior="#efeade", corbata="#101014", pantalon="#2a2b33",
                 zapatos="#111014", mandibula="cuadrada", corpulencia=1.06,
                 accesorios=("bombin", "bigote_cano", "arrugas"))
ROSS_VIEJO = ROSS.con(superior="camisa", color="#b7a27c", interior="#d8d0ba", pantalon="#5a5040",
                      pelo=("corto", "#d8d4ce"), accesorios=("sombrero_cuero", "bigote_cano", "arrugas", "tirantes"))
AGENTE = ROSS.con(piel="#c48c68", pelo=("corto", "#17110d"), color="#4a3e34", pantalon="#362e28",
                  mandibula="redonda", corpulencia=1.16, accesorios=("bombin", "bigote"))
AGENTE_B = AGENTE.con(piel="#eec3a6", pelo=("corto", "#8a4a22"), color="#2e3848", pantalon="#232b38",
                      mandibula="fina", corpulencia=0.98, accesorios=("bombin",))
BILL = Personaje("bill", piel="#d8987a", pelo=("corto", "#5a3018"), ojos="#4a3420", superior="camisa",
                 color="#6f6a3c", interior="#b9a878", pantalon="#4a3a30", zapatos="#241810",
                 mandibula="redonda", corpulencia=1.34, barba="corta",
                 accesorios=("sombrero_cuero", "bigote_caido", "tirantes", "cinturon"))
JAVIER = Personaje("javier", piel="#c08660", pelo=("melena", "#141014"), ojos="#2a1a10", superior="abrigo",
                   color="#2a2438", interior="#e8dcc0", pantalon="#2a2438", zapatos="#3a1c14",
                   mandibula="fina", corpulencia=0.94, barba="sombra",
                   accesorios=("bigote_fino", "perilla_j", "charro", "cinturon"))


# ---------------------------------------------------------------- expresiones

CERRADOS = Expresion(ceja_int=-4, parpado=1.0, parpado_inf=0.36, boca_ancho=22, comisura_a=2, comisura_b=2)
SERENO = Expresion(ceja_int=-9, ceja_ext=-2, ceja_arco=8, parpado=0.36, parpado_inf=0.28,
                   boca_ancho=30, comisura_a=-8, comisura_b=-8, boca_abajo=3)
PAZ = replace(SERENO, parpado=1.0, parpado_inf=0.36)
CANSADO = Expresion(ceja_int=-12, ceja_ext=8, ceja_arco=3, parpado=0.46, parpado_ang=-0.25,
                    boca_ancho=25, comisura_a=8, comisura_b=8, boca_abajo=2)
CARISMA = Expresion(ceja_int=-2, ceja_ext=-14, ceja_arco=12, parpado=0.22, parpado_inf=0.2,
                    boca_ancho=34, comisura_a=-10, comisura_b=-12, boca_arriba=-4, boca_abajo=22, dientes=1)


# ============================================================= ropa y rasgos
# La librería no trae sombreros, chaleco, bigotes, falda ni revólver: se pintan
# encima de lo suyo, solo en este proceso.

_torso_base, _figura_base = rig._torso, rig.figura
_acc_base, _barba_base = cara._accesorios, cara._barba


def _barba(p, psi, e):
    if p.barba != "corta":
        return _barba_base(p, psi, e)
    s = math.sin(psi)
    cx, yb = 80 * s, 58 + e.boca_abajo * 0.7
    color = mezcla(p.pelo[1], p.piel, 0.12)
    d = suave([(-118, -6), (-92, 8), (-72, 40), (cx - 40, 38), (cx - 18, 36), (cx, 41), (cx + 18, 36),
               (cx + 40, 38), (72, 40), (92, 8), (118, -6), (124, 140), (-124, 140)])
    hueco = suave([(cx - 34, 56), (cx, 47), (cx + 34, 56), (cx + 25, yb + 12), (cx - 25, yb + 12)])
    pelos = (f"M {f(cx - 40)} {f(yb + 24)} l 3 12 M {f(cx - 12)} {f(yb + 30)} l 1 13 M {f(cx + 20)} {f(yb + 27)} l -2 12 "
             f"M {f(cx - 66)} 66 l 5 11 M {f(cx + 66)} 66 l -5 11")
    return G(N("path", d=d + " " + hueco, fill=color, fill_rule="evenodd"),
             N("path", d=pelos, fill="none", stroke=claro(color, 0.22), stroke_width=4, stroke_linecap="round"))


def _sombrero(psi, color, o, banda, ala=1.0, copa=1.0):
    """Sombrero vaquero: ala curvada, copa hendida y la sombra que echa en la frente."""
    s = math.sin(psi)
    x, a, h = 14 * s, 166 * ala, 118 * copa
    sombra = (f"M {f(x - 100)} -66 Q {f(x)} -84 {f(x + 100)} -66 L {f(x + 96)} -48 Q {f(x)} -64 {f(x - 96)} -48 Z")
    ala_d = (f"M {f(x - a)} -100 C {f(x - a * .98)} -64 {f(x - 80)} -54 {f(x + 24 * s)} -60 "
             f"C {f(x + 80)} -54 {f(x + a * .98)} -64 {f(x + a)} -100 "
             f"C {f(x + a * .74)} -88 {f(x + 108)} -92 {f(x + 90)} -100 L {f(x - 90)} -100 "
             f"C {f(x - 108)} -92 {f(x - a * .74)} -88 {f(x - a)} -100 Z")
    copa_d = (f"M {f(x - 94)} -78 C {f(x - 96)} -130 {f(x - 82)} {f(-78 - h)} {f(x - 48)} {f(-78 - h)} "
              f"C {f(x - 26)} {f(-78 - h)} {f(x - 14 + 10 * s)} {f(-60 - h)} {f(x + 16 * s)} {f(-60 - h)} "
              f"C {f(x + 14 + 10 * s)} {f(-60 - h)} {f(x + 26)} {f(-78 - h)} {f(x + 48)} {f(-78 - h)} "
              f"C {f(x + 82)} {f(-78 - h)} {f(x + 96)} -130 {f(x + 94)} -78 Q {f(x)} -100 {f(x - 94)} -78 Z")
    cinta = f"M {f(x - 92)} -92 Q {f(x)} -114 {f(x + 92)} -92"
    return G(N("path", d=sombra, fill="#3a1c22", opacity=0.3),
             N("path", d=copa_d, fill=color, stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
             N("path", d=cinta, fill="none", stroke=TINTA, stroke_width=26, stroke_linecap="round"),
             N("path", d=cinta, fill="none", stroke=banda, stroke_width=17, stroke_linecap="round"),
             N("path", d=ala_d, fill=color, stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
             N("path", d=f"M {f(x - a * .8)} -80 Q {f(x)} -62 {f(x + a * .8)} -80", fill="none",
               stroke=oscuro(color, 0.25), stroke_width=o, stroke_linecap="round"),
             N("path", d=f"M {f(x - 58)} {f(-60 - h)} q -16 18 -18 46", fill="none", stroke=claro(color, 0.3),
               stroke_width=o * 1.2, stroke_linecap="round", opacity=0.8))


def _bombin(psi, o):
    x = 14 * math.sin(psi)
    color = "#2b2a33"
    return G(N("path", d=f"M {f(x - 96)} -70 C {f(x - 98)} -218 {f(x + 98)} -218 {f(x + 96)} -70 Z", fill=color,
               stroke=TINTA, stroke_width=o * 1.2),
             N("path", d=f"M {f(x - 94)} -92 Q {f(x)} -112 {f(x + 94)} -92", fill="none", stroke="#5a2430",
               stroke_width=18),
             N("path", d=f"M {f(x - 132)} -82 C {f(x - 126)} -48 {f(x - 70)} -70 {f(x)} -72 "
                         f"C {f(x + 70)} -70 {f(x + 126)} -48 {f(x + 132)} -82 C {f(x + 90)} -96 {f(x - 90)} -96 {f(x - 132)} -82 Z",
               fill=color, stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
             N("path", d=f"M {f(x - 60)} -156 q 18 -26 46 -30", fill="none", stroke="#6a6878", stroke_width=o * 1.4,
               stroke_linecap="round"))


def _bigote(x, y, color, o, vis, largo=44, caida=20, grosor=8):
    return N("path", d=f"M {f(x)} {f(y)} C {f(x + 20)} {f(y - 8)} {f(x + largo - 8)} {f(y + 2)} {f(x + largo)} {f(y + caida)} "
                       f"C {f(x + 28)} {f(y + grosor + 2)} {f(x + 14)} {f(y + grosor + 1)} {f(x)} {f(y + grosor)} "
                       f"C {f(x - 14)} {f(y + grosor + 1)} {f(x - 28)} {f(y + grosor + 2)} {f(x - largo)} {f(y + caida)} "
                       f"C {f(x - largo + 8)} {f(y + 2)} {f(x - 20)} {f(y - 8)} {f(x)} {f(y)} Z",
             fill=color, stroke=TINTA, stroke_width=o * 0.5, opacity=vis)


def _accesorios(p, psi, o):
    hijos = [_acc_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    frente = 1 if math.cos(psi) > 0.2 else 0
    x = 80 * s
    if "enfermo" in ac:
        for lado in (-1, 1):
            ex, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            hijos.append(N("path", d=f"M {f(ex - 25 * k)} 14 Q {f(ex)} 36 {f(ex + 25 * k)} 14 Q {f(ex)} 24 {f(ex - 25 * k)} 14 Z",
                           fill="#8a4a78", opacity=0.55 * vis))
        hijos.append(N("path", d=f"M {f(x - 66)} 26 l 12 24 M {f(x + 66)} 26 l -12 24", fill="none",
                       stroke="#a07a72", stroke_width=o, stroke_linecap="round", opacity=0.6 * frente))
    if "cicatrices" in ac:
        lx, k, vis = cara._proy(0.62, psi, 94)
        for d in (f"M {f(lx - 16 * k)} 14 L {f(lx + 14 * k)} 46", f"M {f(lx - 24 * k)} 30 L {f(lx + 2 * k)} 56",
                  f"M {f(x - 14)} 0 L {f(x + 16)} 14"):
            hijos.append(N("path", d=d, fill="none", stroke="#9c4a42", stroke_width=o * 0.9,
                           stroke_linecap="round", opacity=vis * frente))
    if "bigote_fino" in ac:
        hijos.append(_bigote(x, 40, p.pelo[1], o, frente, largo=38, caida=8, grosor=4))
    if "bigote_caido" in ac:
        hijos.append(_bigote(x, 38, oscuro(p.pelo[1], 0.2), o, frente, largo=48, caida=42, grosor=11))
    if "bigote_gris" in ac:
        hijos.append(_bigote(x, 39, "#c8c2b6", o, frente, grosor=11))
    if "pestanas" in ac:
        for lado in (-1, 1):
            ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = ex + lado * 24 * ek
            hijos.append(N("path", d=f"M {f(a)} -10 l {f(lado * 11 * ek)} -8 M {f(a)} -2 l {f(lado * 12 * ek)} -2",
                           fill="none", stroke=TINTA, stroke_width=o * 0.75, stroke_linecap="round", opacity=ev * 0.9))
    if "raya_pelo" in ac:
        hijos.append(N("path", d=f"M {f(-34 + 56 * s)} -76 Q {f(-40 + 50 * s)} -100 {f(-24 + 40 * s)} -117", fill="none",
                       stroke="#e8c4a8", stroke_width=o * 0.9, stroke_linecap="round"))
        hijos.append(N("path", d=f"M {f(-18 + 46 * s)} -96 q 40 -18 78 8 M {f(-4 + 46 * s)} -110 q 30 -8 52 8",
                       fill="none", stroke="#6a6486", stroke_width=o * 0.8, stroke_linecap="round"))
    if "sombrero_gris" in ac:
        hijos.append(_sombrero(psi, "#8b8a8c", o, "#4a3426"))
    if "sombrero_blanco" in ac:
        hijos.append(_sombrero(psi, "#eee6d2", o, "#7a5a3a", ala=1.08, copa=1.08))
    if "sombrero_negro" in ac:
        hijos.append(_sombrero(psi, "#25222a", o, "#8a3a30", copa=0.94))
    if "sombrero_cuero" in ac:
        hijos.append(_sombrero(psi, "#7a5434", o, "#2c1c12", ala=0.94))
    if "bombin" in ac:
        hijos.append(_bombin(psi, o))
    return G(*hijos)


_CHALECOS = {"arthur": "#4a3428", "dutch": "#8c2634", "john": "#2e2a2c"}


def _torso(esq, uid, o, luz):
    g = _torso_base(esq, uid, o, luz)
    p = esq.p
    dentro = g.hijos[3].hijos
    if "chaleco" in p.accesorios:
        color = _CHALECOS.get(p.nombre, "#4a3428")
        for s in (-1, 1):
            dentro.append(rig._forma(esq, [(200, s * 0.62), (130, s * 0.34), (58, s * 0.03), (4, s * 0.02),
                                           (-24, s * 0.34), (-20, s * 1.0), (-22, s * 1.55), (90, s * 1.55),
                                           (182, s * 1.45)], color, o))
            dentro.append(rig._trazo(esq, [(46, s * 0.34), (44, s * 0.82)], claro(color, 0.25), o * 0.9))
        for h in (46, 24, 3):
            q, v = rig._punto_torso(esq, h, 0.12, 1.04)
            dentro.append(N("circle", cx=q[0], cy=q[1], r=5.5, fill="#d8b45a", stroke=TINTA,
                            stroke_width=2, opacity=v))
    if "leontina" in p.accesorios:
        dentro.append(rig._trazo(esq, [(40, 0.1), (20, 0.34), (38, 0.66)], "#e8c35a", 6))
        dentro.append(rig._forma(esq, [(194, -0.2), (194, 0.2), (176, 0.06), (150, 0.16), (146, -0.02),
                                       (154, -0.16), (176, -0.06)], "#1c1820", o))
    if "tirantes" in p.accesorios:
        for s in (-1, 1):
            dentro.append(rig._trazo(esq, [(194, s * 0.6), (110, s * 0.5), (-12, s * 0.42)], TINTA, 17))
            dentro.append(rig._trazo(esq, [(194, s * 0.6), (110, s * 0.5), (-12, s * 0.42)], "#7a4a30", 11))
    if "cinturon" in p.accesorios:
        cinto = [(-2, -1.55), (-10, -0.7), (-12, 0), (-10, 0.7), (-2, 1.55)]
        dentro.append(rig._trazo(esq, cinto, TINTA, 25))
        dentro.append(rig._trazo(esq, cinto, "#7a4a28", 18))
        q, v = rig._punto_torso(esq, -11, 0, 1.05)
        dentro.append(N("rect", x=q[0] - 14, y=q[1] - 11, width=28, height=22, rx=5, fill="#e0bc5c",
                        stroke=TINTA, stroke_width=3, opacity=v))
    return g


def _falda(esq, o):
    p = esq.p
    a = esq.xy(esq.piernas3["a"][0])
    b = esq.xy(esq.piernas3["b"][0])
    ta, tb = esq.xy(esq.piernas3["a"][2]), esq.xy(esq.piernas3["b"][2])
    y0, y1 = (a[1] + b[1]) / 2 - 30, max(ta[1], tb[1]) - 34
    cx = (a[0] + b[0]) / 2
    w0, w1 = 58 * p.corpulencia, 130 * p.corpulencia
    d = (f"M {f(cx - w0)} {f(y0)} L {f(cx + w0)} {f(y0)} C {f(cx + w0 + 30)} {f(y0 + 80)} {f(cx + w1)} {f(y1 - 70)} {f(cx + w1)} {f(y1)} "
         f"Q {f(cx)} {f(y1 + 30)} {f(cx - w1)} {f(y1)} C {f(cx - w1)} {f(y1 - 70)} {f(cx - w0 - 30)} {f(y0 + 80)} {f(cx - w0)} {f(y0)} Z")
    pliegues = (f"M {f(cx - 20)} {f(y0 + 40)} Q {f(cx - 40)} {f(y1 - 80)} {f(cx - 56)} {f(y1 + 4)} "
                f"M {f(cx + 24)} {f(y0 + 46)} Q {f(cx + 50)} {f(y1 - 90)} {f(cx + 62)} {f(y1 + 2)}")
    return G(N("path", d=d, fill=p.pantalon, stroke=TINTA, stroke_width=2 * o, stroke_linejoin="round"),
             N("path", d=d, fill=p.pantalon),
             N("path", d=pliegues, fill="none", stroke=oscuro(p.pantalon, 0.35), stroke_width=o * 1.6,
               stroke_linecap="round"))


def _figura(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    g = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    if "falda" in esq.p.accesorios:
        g.hijos.insert(4, _falda(esq, o))     # sobre las piernas, bajo el torso
    return g


def _revolver(tr, escala, o):
    def poli(pts, fill, borde=True):
        q = [tr(a - 8, b + 12) for a, b in pts]     # asentado en el puño
        d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in q) + " Z"
        return N("path", d=d, fill=fill, stroke=TINTA if borde else "none",
                 stroke_width=o * 1.2 if borde else 0, stroke_linejoin="round")

    return G(poli([(16, -16), (34, -14), (26, 32), (2, 30), (6, 6)], "#8a5230"),
             poli([(58, -38), (132, -38), (134, -23), (58, -23)], "#8d93a6"),
             poli([(124, -46), (130, -46), (132, -38), (122, -38)], "#8d93a6"),
             poli([(14, -36), (30, -48), (36, -38), (58, -40), (60, -12), (18, -12)], "#5a6076"),
             poli([(34, -37), (56, -37), (56, -17), (34, -17)], "#a9aebd"),
             poli([(62, -35), (128, -35), (128, -31), (62, -31)], "#e4e7ef", False))


_acc_oeste, _torso_oeste = _accesorios, _torso


def _rasgos(p, psi, o):
    hijos = [_accesorios(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    frente = 1 if math.cos(psi) > 0.2 else 0
    x = 80 * s
    if "canas" in ac:
        hijos.append(N("path", d=f"M {f(-88 + 24 * s)} -40 q -4 -28 14 -50 M {f(88 + 24 * s)} -40 q 4 -28 -14 -50 "
                                 f"M {f(-40 + 44 * s)} -112 q 30 -10 62 0 M {f(-8 + 44 * s)} -98 q 34 -8 56 8",
                       fill="none", stroke="#b9b6c4", stroke_width=o * 1.5, stroke_linecap="round"))
    if "arrugas" in ac:
        hijos.append(N("path", d=f"M {f(x - 34)} -62 q 34 -8 68 0 M {f(x - 58)} 22 l -12 14 M {f(x + 58)} 22 l 12 14",
                       fill="none", stroke="#9c6a5c", stroke_width=o * 0.7, stroke_linecap="round",
                       opacity=0.8 * frente))
    if "bigote_cano" in ac:
        hijos.append(_bigote(x, 38, "#c6c2bc", o, frente, largo=52, caida=24, grosor=13))
    if "perilla_j" in ac:
        hijos.append(N("path", d=f"M {f(x - 16)} 82 Q {f(x)} 76 {f(x + 16)} 82 Q {f(x + 10)} 112 {f(x)} 118 "
                                 f"Q {f(x - 10)} 112 {f(x - 16)} 82 Z", fill=p.pelo[1], opacity=frente))
    if "mono" in ac:
        mx = -62 * s
        hijos.append(N("circle", cx=mx, cy=-128, r=42, fill=p.pelo[1], stroke=TINTA, stroke_width=o))
        hijos.append(N("path", d=f"M {f(mx - 26)} -132 q 22 -26 48 -8 M {f(mx - 30)} -112 q 30 14 60 -2", fill="none",
                       stroke=claro(p.pelo[1], 0.3), stroke_width=o, stroke_linecap="round"))
        hijos.append(N("path", d=f"M {f(mx - 34)} -103 q 34 14 68 0", fill="none", stroke="#c8504a",
                       stroke_width=o * 2, stroke_linecap="round"))
    return G(*hijos)


def _ropa(esq, uid, o, luz):
    g = _torso(esq, uid, o, luz)
    p = esq.p
    dentro = g.hijos[3].hijos
    if "delantal" in p.accesorios:
        dentro.append(rig._forma(esq, [(96, -0.5), (96, 0.5), (-24, 0.9), (-24, -0.9)], "#efe6d0", o))
    if "charro" in p.accesorios:
        for s in (-1, 1):
            for h, lat in ((150, 0.82), (112, 0.62), (74, 0.5)):
                dentro.append(rig._trazo(esq, [(h + 14, s * lat), (h, s * (lat + 0.28)), (h - 14, s * lat),
                                               (h, s * (lat - 0.14))], "#e8c35a", 6))
            dentro.append(rig._trazo(esq, [(40, s * 0.2), (8, s * 0.7), (6, s * 1.2)], "#e8c35a", 6))
        dentro.append(rig._forma(esq, [(196, -0.62), (196, 0.62), (146, 0.02)], "#b8323a", o))
    return g


def _falda_delantal(esq, o):
    g = _falda(esq, o)
    if "delantal" not in esq.p.accesorios:
        return g
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    pie = max(esq.xy(esq.piernas3["a"][2])[1], esq.xy(esq.piernas3["b"][2])[1])
    cx, y0, y1 = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 26, pie - 90
    d = (f"M {f(cx - 46)} {f(y0)} L {f(cx + 46)} {f(y0)} L {f(cx + 68)} {f(y1)} Q {f(cx)} {f(y1 + 22)} "
         f"{f(cx - 68)} {f(y1)} Z")
    return G(g, N("path", d=d, fill="#efe6d0", stroke=TINTA, stroke_width=o, stroke_linejoin="round"))


def _figura_final(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    g = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    if "falda" in esq.p.accesorios:
        g.hijos.insert(4, _falda_delantal(esq, o))     # sobre las piernas, bajo el torso
    return g


rig._torso, rig.figura = _ropa, _figura_final
cara._accesorios, cara._barba = _rasgos, _barba
manos._pistola = _revolver


# ============================================================ piezas comunes

def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return esc._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return esc._rect(x, y, w, h, fill, borde, rx, extra, op)


def _c(x, y, r, fill, borde=0, extra="", op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def _e(x, y, rx, ry, fill, borde=0, op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{f(op)}"/>'


def _t(x, y, texto, tam, color="#ffffff", borde=0, fuente=FUENTE):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{fuente}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}>{texto}</text>')


def _lienzo(uid, *colores):
    paradas = [(i / (len(colores) - 1), c) for i, c in enumerate(colores)]
    return esc._grad(f"{uid}bg", paradas) + _r(-160, -200, W + 320, H + 400, f"url(#{uid}bg)")


def mov(svg, tiempos, valores, dur, curvas=SUAVE):
    return f'<g>{transforma("translate", tiempos, valores, dur, curvas)}{svg}</g>'


def desde(t, svg, dur, fundido=0.25, hasta=None):
    """Aparece en `t` (y, si hay `hasta`, se va en ese instante)."""
    ts, vs = [0, t, t + fundido], [0, 0, 1]
    if hasta is not None:
        ts, vs = ts + [hasta, hasta + fundido], vs + [1, 0]
    return f'<g opacity="0">{anima("opacity", ts, vs, dur)}{svg}</g>'


def destello(t, dur, color="#fff0c0", pico=0.6):
    return (f'<rect x="-160" y="-200" width="{W + 320}" height="{H + 400}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.05, t + 0.32], [0, 0, pico, 0], dur)}</rect>')


def estrella(x, y, r1, r2, n, color, borde=0, giro=0.0):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n + giro
        rr = r1 if i % 2 == 0 else r2
        pts.append(f"{f(x + rr * math.cos(a))} {f(y + rr * math.sin(a))}")
    return _p("M " + " L ".join(pts) + " Z", color, borde)


def fogonazo(uid, x, y, tiempos, dur, r=70):
    out = ""
    for i, t in enumerate(tiempos):
        nucleo = estrella(x, y, r, r * 0.4, 8, "#ffd23e", 6, i) + estrella(x, y, r * 0.55, r * 0.25, 6, "#fffbe8")
        out += (f'<g opacity="0">{anima("opacity", [0, t, t + 0.04, t + 0.16, t + 0.24], [0, 0, 1, 1, 0], dur)}'
                + atm.brillo(f"{uid}{i}", x, y, r * 2.6, r * 2.6, "#ffcf5a", 0.8) + nucleo + "</g>")
    return out


def cuerpo(uid, dur, actor, enc):
    """Un actor suelto (con su propio prefijo de ids) para componerlo a mano."""
    return Plano(uid, dur)._actor(0, actor, enc)


def quieto(p, pose, giro=0, expr="neutral", **k):
    return Actor(p, pose, Vista(giro=giro), expr, **k)


def sombra(x, y, rx, op=0.35):
    return _e(x, y + 6, rx, rx * .14, "#1a0c14", 0, op)


def antebrazo(codo, muneca, manga, piel, s, forma="abierta", espejo=1):
    """Antebrazo y mano en coordenadas del lienzo, para pasar por DELANTE."""
    o = 6 * s
    ang = math.atan2(muneca[1] - codo[1], muneca[0] - codo[0])
    return escribir([G(union([(codo, 30 * s, muneca, 22 * s)], manga, o, sombra=(oscuro(manga, .3), 0, .5)),
                       union([(lerp(codo, muneca, .88), 25 * s, muneca, 25 * s)], oscuro(manga, .16), o * .6),
                       manos.mano(forma, muneca, ang, espejo, s * 1.2, piel, o, oscuro(piel, .2)))])


def revolver_en_mano(x, y, ang, s=1.0, voltear=False):
    sy = -s if voltear else s
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({ang}) scale({f(s)} {f(sy)})">'
            + _p("M -10 -6 L 14 -4 L 4 46 L -26 42 Z", "#8a5230", 6) + _r(26, -26, 96, 20, "#8d93a6", 6, 3)
            + _p("M -14 -24 L 40 -28 L 42 4 L -10 6 Z", "#5a6076", 6) + _r(6, -24, 32, 26, "#a9aebd", 5, 7) + "</g>")


# ============================================================== paisaje

def cielo(uid, hz, paradas, sol=None, nubes="#f6b48a", radio=86, color_sol="#ffe6a0"):
    out = [_lienzo(uid, *paradas)]
    if sol:
        sx, sy = sol
        out.append(atm.brillo(uid + "sol", sx, sy, 460, 420, "#ffd27a", 0.85))
        out.append(_c(sx, sy, radio, color_sol))
    if nubes:
        for i, (y, x, rx) in enumerate(((hz - 640, 220, 230), (hz - 520, 780, 270), (hz - 370, 330, 180))):
            out.append(f'<g opacity="{0.55 - i * 0.1:.2f}">{ciclo("translate", ["0 0", "36 0", "0 0"], 7 + i, i)}'
                       + _e(x, y, rx, 24, nubes) + _e(x + 70, y + 24, rx * .66, 17, nubes) + "</g>")
    return "".join(out)


def montanas(y, semilla, alto, color, nieve="#f3e3e0", borde=6, x0=-200, x1=1220):
    """Cordillera con las cumbres nevadas."""
    rnd = random.Random(semilla)
    x, pts, cimas = x0, [(x0, y)], []
    while x < x1:
        w = rnd.uniform(180, 300)
        h = rnd.uniform(alto * .6, alto)
        cimas.append((x, x + w * .5, x + w, h))
        pts += [(x + w * .5, y - h), (x + w, y - h * .3)]
        x += w
    d = "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + f" L {f(x)} {f(y + 60)} L {x0} {f(y + 60)} Z"
    out = _p(d, color, borde)
    for i, (a, m, b, h) in enumerate(cimas):
        ant = y if i == 0 else y - cimas[i - 1][3] * .3
        sig = y - h * .3
        k = 0.36
        izq = (m + (a - m) * k, y - h + (ant - (y - h)) * k)
        der = (m + (b - m) * k, y - h + (sig - (y - h)) * k)
        out += _p(f"M {f(izq[0])} {f(izq[1])} L {f(m)} {f(y - h)} L {f(der[0])} {f(der[1])} "
                  f"L {f(lerp(der, izq, .2)[0])} {f(der[1] - h * .02)} L {f(m + 6)} {f(der[1] + h * .05)} "
                  f"L {f(lerp(der, izq, .72)[0])} {f(izq[1] - h * .05)} Z", nieve)
        out += _p(f"M {f(m)} {f(y - h)} L {f(m + (b - m) * .7)} {f(y - h * .25)} L {f(m + (b - m) * .1)} {f(y)} Z",
                  TINTA, op=0.14)
    return out


def loma(y, semilla, alto, color, borde=6):
    rnd = random.Random(semilla)
    d = f"M -200 {f(y)}"
    x = -200
    while x < 1220:
        w = rnd.uniform(280, 440)
        d += f" Q {f(x + w / 2)} {f(y - rnd.uniform(alto * .4, alto) * 2)} {f(x + w)} {f(y)}"
        x += w
    return _p(d + f" L {f(x)} {H + 200} L -200 {H + 200} Z", color, borde)


def pino(x, base, alto, color="#3a3a3a", nieve=False):
    out = _r(x - alto * .025, base - alto * .15, alto * .05, alto * .16, "#3a2a1e", 4)
    for k, w in ((0.0, .26), (.24, .21), (.46, .16), (.66, .11)):
        y = base - alto * .1 - alto * k
        out += _p(f"M {f(x - alto * w)} {f(y)} L {f(x)} {f(y - alto * .34)} L {f(x + alto * w)} {f(y)} Z", color, 6)
        if nieve:
            out += _p(f"M {f(x - alto * w * .45)} {f(y - alto * .19)} L {f(x)} {f(y - alto * .34)} "
                      f"L {f(x + alto * w * .45)} {f(y - alto * .19)} Q {f(x)} {f(y - alto * .14)} "
                      f"{f(x - alto * w * .45)} {f(y - alto * .19)} Z", "#f3e8ea")
    return out


def bosque(semilla, base, alto, color, n=14, x0=-80, x1=1100):
    rnd = random.Random(semilla)
    paso = (x1 - x0) / n
    return "".join(pino(x0 + i * paso + rnd.uniform(-20, 20), base + rnd.uniform(-12, 12),
                        alto * rnd.uniform(.65, 1.1), color) for i in range(n))


def maleza(semilla, y, n, color="#7a5a30", alto=60, x0=-60, x1=1090):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, h = rnd.uniform(x0, x1), rnd.uniform(alto * .5, alto)
        d = "".join(f"M {f(x + dx)} {f(y)} q {f(dx * .5)} {f(-h * .7)} {f(dx * 1.4)} {f(-h)} " for dx in (-14, -4, 6, 16))
        out += (f'<g>{ciclo("skewX", ["0", "0.6", "0"], 2.4, i % 5 / 5)}'
                + _p(d, borde=6, color=color if i % 3 else claro(color, .18)) + "</g>")
    return out


def bandada(semilla, x, y, dur, n=7, color="#3a1c30"):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        bx, by = x + rnd.uniform(-110, 110), y + rnd.uniform(-60, 60)
        out += (f'<g transform="translate({f(bx)} {f(by)})"><path d="M -18 0 Q -9 -12 0 0 Q 9 -12 18 0" fill="none" '
                f'stroke="{color}" stroke-width="5" stroke-linecap="round"><animate attributeName="d" '
                f'dur="{rnd.uniform(.5, .8):.2f}s" repeatCount="indefinite" values="M -18 0 Q -9 -12 0 0 Q 9 -12 18 0;'
                f'M -18 -6 Q -9 2 0 0 Q 9 2 18 -6;M -18 0 Q -9 -12 0 0 Q 9 -12 18 0"/></path></g>')
    return f'<g>{transforma("translate", [0, dur], ["0 0", "110 -46"], dur, "0.3 0.2 0.7 0.8")}{out}</g>'


def polvareda(semilla, x, y, n=8, color="#e8c08a", dx=-120, op=0.7):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        per = rnd.uniform(.7, 1.3)
        comun = f'dur="{per:.2f}s" begin="{-rnd.uniform(0, per):.2f}s" repeatCount="indefinite"'
        cx, cy = x + rnd.uniform(-40, 40), y + rnd.uniform(-8, 12)
        out += (f'<circle cx="{f(cx)}" cy="{f(cy)}" r="10" fill="{color}" opacity="0">'
                f'<animate attributeName="cx" {comun} values="{f(cx)};{f(cx + dx * rnd.uniform(.6, 1.4))}"/>'
                f'<animate attributeName="cy" {comun} values="{f(cy)};{f(cy - rnd.uniform(20, 60))}"/>'
                f'<animate attributeName="r" {comun} values="8;{rnd.uniform(28, 46):.0f}"/>'
                f'<animate attributeName="opacity" {comun} keyTimes="0;0.2;1" values="0;{op};0"/></circle>')
    return out


def jinete(x, y, s, pelaje="#2a1426", ropa="#2a1426", sombrero="#2a1426", piel="#2a1426",
           periodo=0.56, fase=0.0, detras=False, borde=6, quieto_=False, montado=True):
    """
    Caballo de perfil mirando a la derecha, con jinete. `y` es el suelo. Con
    todos los colores iguales queda en silueta.
    """
    def pata(cx, cy, amp, desf, color):
        d = f"M {cx - 17} {cy} L {cx - 6} {cy + 62} L {cx - 9} {cy + 112} L {cx + 11} {cy + 114} L {cx + 9} {cy + 60} L {cx + 19} {cy} Z"
        casco = f"M {cx - 11} {cy + 108} L {cx + 13} {cy + 108} L {cx + 19} {cy + 128} L {cx - 13} {cy + 128} Z"
        giro = "" if quieto_ else ciclo("rotate", [f"{-amp} {cx} {cy}", f"{amp} {cx} {cy}", f"{-amp} {cx} {cy}"],
                                        periodo, fase + desf)
        return f"<g>{giro}{_p(d, color, borde)}{_p(casco, '#1c0f14', borde)}</g>"

    lejos = oscuro(pelaje, 0.35)
    silueta_ = pelaje == ropa
    crin = oscuro(pelaje, 0.45) if not silueta_ else pelaje
    out = pata(-78, -124, 28, 0.0, lejos) + pata(74, -122, 28, periodo * .5, lejos)
    cola = ("M -112 -168 C -168 -170 -190 -110 -178 -56 C -160 -96 -138 -104 -116 -132 Z")
    mece = "" if quieto_ else ciclo("rotate", ["-6 -110 -160", "10 -110 -160", "-6 -110 -160"], periodo, fase)
    out += f"<g>{mece}{_p(cola, crin, borde)}</g>"
    cuerpo_ = ("M -118 -158 C -112 -196 -60 -192 -20 -180 C 20 -168 50 -186 76 -190 C 110 -188 130 -160 120 -130 "
               "C 108 -100 60 -104 10 -100 C -40 -96 -100 -92 -116 -122 Z")
    cuello = "M 62 -176 C 96 -214 112 -250 136 -268 L 168 -244 C 150 -216 144 -170 114 -134 Z"
    cabeza = ("M 130 -268 C 144 -288 168 -282 184 -262 L 222 -218 C 232 -204 220 -190 204 -194 L 168 -218 "
              "C 150 -228 132 -244 130 -268 Z")
    oreja = "M 142 -274 L 144 -308 L 164 -278 Z"
    bote = "" if quieto_ else ciclo("translate", ["0 0", "0 -12", "0 0"], periodo / 1, fase)
    encima = _p(cuello, pelaje, borde) + _p(cuerpo_, pelaje, borde) + _p(cabeza, pelaje, borde) + _p(oreja, pelaje, borde)
    encima += _p("M 136 -270 C 110 -262 90 -226 62 -196 C 92 -204 118 -224 134 -246 Z", crin, borde)
    if not silueta_:
        encima += _c(170, -254, 6, TINTA) + _p("M 168 -240 L 120 -190", borde=5, color="#4a2a18")
        encima += _p("M -34 -184 Q 6 -196 46 -184 L 40 -140 L -30 -142 Z", "#7a2f2a", borde)
    # jinete
    j = _p("M -30 -186 C -34 -240 -20 -276 8 -282 C 36 -282 46 -244 40 -186 Z", ropa, borde)
    j += _p("M 8 -252 L 62 -222 L 92 -218", borde=28, color=TINTA if not silueta_ else ropa) + _p("M 8 -252 L 62 -222 L 92 -218", borde=18, color=ropa)
    j += _c(14, -306, 30, piel, borde)
    j += _p("M -44 -320 Q 14 -304 74 -322 Q 56 -330 42 -332 C 44 -370 30 -374 18 -362 C 4 -376 -14 -368 -12 -332 Q -28 -330 -44 -320 Z",
            sombrero, borde)
    pierna = "M -4 -190 L 46 -154 L 36 -92 L 56 -86"
    j += _p(pierna, borde=34, color=TINTA if not silueta_ else ropa) + _p(pierna, borde=23, color="#3a2a2a" if not silueta_ else ropa)
    out += pata(-92, -122, 30, periodo * .12, pelaje) + pata(90, -124, 30, periodo * .62, pelaje)
    if not silueta_:
        # perfil del jinete: ojo y barba
        j += _c(30, -310, 4.5, TINTA)
    out += f"<g>{bote}{encima}{j if montado else ''}</g>"
    volteo = f"scale({f(-s if detras else s)} {f(s)})"
    return f'<g transform="translate({f(x)} {f(y)}) {volteo}">{out}</g>'


def atardecer(uid, hz=860, sol=(760, -210), semilla=4, pradera=True):
    """Cielo cálido, montañas nevadas y pradera."""
    fondo = cielo(uid, hz, ("#4a3468", "#b5516a", "#ee8a54", "#ffd58a"), (sol[0], hz + sol[1]))
    medio = (montanas(hz - 30, semilla, 360, "#7a4a70") + loma(hz + 10, semilla + 1, 60, "#8a4a4a")
             + bosque(semilla + 2, hz + 20, 120, "#4a2c3c", 7, -80, 340))
    if pradera:
        medio += loma(hz + 90, semilla + 3, 40, "#b9743c") + loma(hz + 260, semilla + 5, 30, "#8c5530")
    return fondo, medio


def tablones(uid, x, y, w, h, color, ancho=110, vertical=True):
    rnd = random.Random(9)
    out = _r(x, y, w, h, color)
    pos = x if vertical else y
    fin = x + w if vertical else y + h
    while pos < fin:
        c = mezcla(color, "#000000", rnd.uniform(0, .14))
        out += _r(pos, y, ancho - 4, h, c) if vertical else _r(x, pos, w, ancho - 4, c)
        d = f"M {pos} {y} v {h}" if vertical else f"M {x} {pos} h {w}"
        out += _p(d, borde=6, color=oscuro(color, .45))
        for _ in range(3):
            a, b = (pos + rnd.uniform(16, ancho - 30), y + rnd.uniform(0, h)) if vertical else \
                (x + rnd.uniform(0, w), pos + rnd.uniform(14, ancho - 20))
            out += _p(f"M {f(a)} {f(b)} " + ("q 9 40 0 90" if vertical else "q 40 9 90 0"), borde=4,
                      color=oscuro(color, .28), op=0.8)
        pos += ancho
    return out


def capas(fondo, medio="", frente=""):
    return esc.Capas(fondo, medio, frente)


def _carreta(x, y, s=1.0):
    lona = "M -200 -110 C -210 -300 -140 -330 0 -326 C 150 -330 214 -290 200 -110 Z"
    g = _p(lona, "#e8d8b4", 9) + _p("M -110 -318 Q -134 -210 -122 -114 M 0 -326 v 214 M 110 -318 Q 136 -210 124 -114",
                                    borde=7, color="#a8946c")
    g += _r(-220, -116, 440, 86, "#7a4a2c", 9, 8) + _p("M -212 -88 H 212 M -212 -60 H 212", borde=5, color="#4a2a18")
    for cx in (-140, 140):
        g += _c(cx, -16, 70, "none", 0) + _p(f"M {cx - 70} -16 a 70 70 0 1 0 140 0 a 70 70 0 1 0 -140 0 Z", borde=26) \
            + _p(f"M {cx - 70} -16 a 70 70 0 1 0 140 0 a 70 70 0 1 0 -140 0 Z", borde=14, color="#9a643a")
        for k in range(4):
            a = math.pi * k / 4
            g += _p(f"M {f(cx - 64 * math.cos(a))} {f(-16 - 64 * math.sin(a))} L {f(cx + 64 * math.cos(a))} {f(-16 + 64 * math.sin(a))}",
                    borde=9, color="#9a643a")
        g += _c(cx, -16, 15, "#4a2a18", 6)
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


# ============================================================= piezas propias

def cerca(x0, x1, y, alto=120, paso=110, color="#8a5a38"):
    """Valla de corral: postes y dos travesaños."""
    out = ""
    for dy in (alto * .78, alto * .4):
        out += _r(x0, y - dy, x1 - x0, alto * .14, color, 6, 6)
    x = x0 + 8
    while x < x1:
        out += _r(x, y - alto, alto * .18, alto + 10, oscuro(color, .12), 6, 6)
        x += paso
    return out


def casa(x, base, s=1.0, color="#a8684a"):
    """Casa de madera con porche."""
    g = _r(-190, -240, 380, 240, color, 8) + _p("M -228 -232 L 0 -390 L 228 -232 Z", "#6a3a34", 9)
    for y in range(-206, 0, 36):
        g += _p(f"M -186 {y} H 186", borde=4, color=oscuro(color, .28))
    g += _r(80, -390, 46, 90, "#8a5a4a", 7)
    g += _r(-42, -150, 84, 150, "#3a2018", 7)
    for wx in (-154, 74):
        g += _r(wx, -170, 80, 78, "#ffcf78", 7, 4) + _p(f"M {wx + 40} -170 v 78 M {wx} -131 h 80", borde=5)
    g += _r(-214, -206, 428, 26, "#5a3228", 7)
    for px in (-204, -74, 56, 186):
        g += _r(px, -182, 18, 182, "#7a4a32", 6)
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{g}</g>'


def granero(x, base, s=1.0, color="#9a3c30"):
    g = _p("M -180 0 V -230 L -110 -330 L 0 -372 L 110 -330 L 180 -230 V 0 Z", color, 9)
    for k in range(-150, 180, 50):
        g += _p(f"M {k} -6 V -226", borde=4, color=oscuro(color, .3))
    g += _p("M -196 -224 L -118 -340 L 0 -386 L 118 -340 L 196 -224", borde=20, color="#e8d8b4")
    g += _r(-78, -180, 156, 180, "#4a2018", 8) + _p("M -78 -180 L 78 0 M 78 -180 L -78 0", borde=12, color="#e8d8b4")
    g += _r(-30, -286, 60, 54, "#3a1c14", 7)
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{g}</g>'


def rancho(uid, hz=880, sol=(512, -240), semilla=4, cielo_=("#4a3468", "#b5516a", "#ee8a54", "#ffd58a")):
    """Cielo, montañas, casa, granero y corral."""
    fondo = cielo(uid, hz, cielo_, (sol[0], hz + sol[1]))
    medio = (montanas(hz - 30, semilla, 330, "#7a4a70") + loma(hz + 10, semilla + 1, 50, "#8a4a4a")
             + _r(-160, hz + 40, W + 320, 900, "#b9743c", 7) + casa(230, hz + 90, 0.86) + granero(850, hz + 80, 0.84)
             + cerca(420, 660, hz + 100, 90, 80) + maleza(semilla + 9, hz + 230, 14, "#7a5028", 46)
             + loma(hz + 420, semilla + 5, 24, "#8c5530"))
    return fondo, medio


def cactus(x, base, s=1.0, color="#4f7a4a"):
    d = ["M 0 0 V -230", "M 0 -120 H -62 V -186", "M 0 -90 H 58 V -170"]
    g = "".join(_p(p, borde=52) for p in d) + "".join(_p(p, borde=38, color=color) for p in d)
    g += _p("M -6 -214 V -10 M -62 -176 V -126 M 58 -160 V -96", borde=5, color=claro(color, .25))
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{g}</g>'


def adobe(x, base, w, h, color="#e2b98a"):
    out = _r(x, base - h, w, h, color, 8, 14)
    for i in range(int(w // 60)):
        out += _r(x + 24 + i * 60, base - h + 18, 24, 18, "#6a4028", 5, 6)
    out += _p(f"M {x + w * .38} {base} V {base - h * .42} Q {x + w * .5} {base - h * .62} {x + w * .62} {base - h * .42} V {base} Z",
              "#5a2c1c", 7)
    return out + _r(x + w * .1, base - h * .56, w * .18, h * .18, "#5a2c1c", 6, 6)


def mexico(uid, hz=900):
    """Pueblo de adobe bajo un sol blanco."""
    fondo = cielo(uid, hz, ("#7fb4cc", "#bcd8d4", "#f4e8c4", "#fff2d0"), (250, 440), "#ffffff", 96, "#ffffff")
    medio = (loma(hz, 201, 90, "#c8865a") + adobe(-60, hz + 30, 300, 250) + adobe(720, hz + 20, 360, 310, "#d8a476")
             + adobe(300, hz - 10, 230, 170, "#d0a07a") + _r(-160, hz + 20, W + 320, 900, "#dcae70", 7)
             + cactus(610, hz + 40, 0.8) + cactus(80, hz + 190, 1.0))
    for y in (hz + 190, hz + 340, hz + 520):
        medio += _p(f"M -100 {y} Q 300 {y - 26} 700 {y} T 1200 {y - 10}", borde=10, color="#b8864e", op=0.8)
    return fondo, medio


def nevada(uid, hz=900):
    """Montañas nevadas para Dutch."""
    fondo = cielo(uid, hz, ("#2c3a66", "#6a76a4", "#c8a8b4", "#f4d0b4"), None, "#c8b4cc")
    medio = (montanas(hz - 40, 121, 540, "#56628e", "#eef0fa") + montanas(hz + 70, 127, 300, "#414a72", "#dfe4f4")
             + _r(-160, hz + 110, W + 320, 900, "#b9c2e0", 8))
    for i, (x, a) in enumerate(((40, 330), (150, 240), (905, 300), (1010, 380))):
        medio += pino(x, hz + 150 + i % 2 * 20, a, "#1c2444", True)
    medio += loma(hz + 330, 124, 24, "#a4aed0")
    return fondo, medio


def nieve_cae(uid, semilla=9, n=60):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, r, per = rnd.uniform(-60, W + 160), rnd.uniform(2.5, 7), rnd.uniform(3, 6)
        out += (f'<circle cx="{f(x)}" cy="-20" r="{f(r)}" fill="#ffffff" opacity="0.85">'
                f'<animate attributeName="cy" dur="{f(per)}s" begin="{f(-rnd.uniform(0, per))}s" repeatCount="indefinite" values="-20;1560"/>'
                f'<animate attributeName="cx" dur="{f(per)}s" begin="{f(-rnd.uniform(0, per))}s" repeatCount="indefinite" values="{f(x)};{f(x - 180)}"/></circle>')
    return out


def retrato(uid, p, x, y, w, h, fondo="#d9bd86", expr="neutral", giro=0, sepia=True):
    """Cabeza y hombros recortados en un marco: carteles y fotografías."""
    s = w / 330
    a = quieto(p, POSES["de_pie"], giro, expr, parpadeos=(), respira=False)
    fig = cuerpo(uid, 2.0, a, Encuadre(x + w / 2, y + 14 + 752 * s, s))
    velo = _r(x, y, w, h, "#a87038", op=0.26) if sepia else ""
    return (f'<defs><clipPath id="{uid}cl"><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"/></clipPath></defs>'
            f'<g clip-path="url(#{uid}cl)">{_r(x, y, w, h, fondo)}{fig}{velo}</g>'
            + _r(x, y, w, h, "none", 7))


def cartel(uid, p, cx, cy, nombre, giro=0.0, s=1.0, expr="desprecio"):
    """Cartel de SE BUSCA con el retrato."""
    g = (_r(-132, -190, 264, 390, "#ead7a8", 8, 6) + _t(0, -134, "SE BUSCA", 44, "#5a2a1c")
         + retrato(uid, p, -102, -112, 204, 214, expr=expr) + _t(0, 152, nombre, 46, "#8a1f16")
         + _p("M -80 174 h 160", borde=7, color="#8a6a40") + _c(0, -190, 12, "#8d93a6", 5))
    return f'<g transform="translate({f(cx)} {f(cy)}) rotate({f(giro)}) scale({f(s)})">{g}</g>'


def soldado(x, y, s=1.0, color="#1c1020", espejo=False, fase=0.0):
    """Soldado en silueta: sombrero de campaña, fusil al hombro."""
    g = _p("M -30 0 L -22 -120 L -4 -120 L 0 -70 L 4 -120 L 22 -120 L 30 0 L 12 0 L 0 -60 L -12 0 Z", color, 6)
    g += _p("M -36 -116 Q -44 -214 -18 -224 L 18 -224 Q 44 -214 36 -116 Z", color, 6)
    g += _c(0, -250, 30, color, 6) + _p("M -52 -266 Q 0 -256 52 -266 L 26 -276 Q 20 -318 0 -318 Q -20 -318 -26 -276 Z", color, 6)
    g += _p("M -48 -130 L 62 -262", borde=20) + _p("M -48 -130 L 62 -262", borde=10, color=color)
    k = -s if espejo else s
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(k)} {f(s)})"><g>'
            f'{ciclo("translate", ["0 0", "0 -5", "0 0"], 1.4, fase)}{g}</g></g>')


def coche_epoca(s_rueda=True):
    """Automóvil negro de 1911 mirando a la izquierda, en coordenadas propias (suelo en 0)."""
    detras = (_p("M -40 -250 L -40 -470 Q 80 -500 250 -468 L 268 -250", borde=20, color=TINTA)
              + _p("M -64 -462 Q 90 -520 278 -464 L 272 -438 Q 90 -482 -58 -436 Z", "#2a2530", 9))
    cuerpo_ = (_p("M -300 -130 L -296 -250 Q -240 -276 -150 -266 L -130 -280 L -48 -284 L -40 -222 L 40 -222 "
                  "L 70 -286 Q 210 -306 290 -276 L 300 -130 Z", "#23202c", 9)
               + _r(-318, -262, 28, 120, "#c89a48", 7, 6) + _p("M -280 -246 h 120 M -280 -220 h 120", borde=6, color="#4a4658")
               + _p("M 80 -264 Q 180 -280 270 -256", borde=7, color="#6a6680")
               + _c(-322, -232, 26, "#ffe8a0", 7) + _r(-200, -132, 400, 26, "#4a3428", 7, 8))
    ruedas = ""
    for cx in (-216, 206):
        radios = "".join(_p(f"M {f(-70 * math.cos(a))} {f(-70 * math.sin(a))} L {f(70 * math.cos(a))} {f(70 * math.sin(a))}",
                            borde=10, color="#c89a48") for a in (0, 0.63, 1.26, 1.89, 2.52))
        giro = ciclo("rotate", ["0", "-180", "-360"], 0.8, curvas="0 0 1 1") if s_rueda else ""
        ruedas += (f'<g transform="translate({cx} -92)">' + _c(0, 0, 90, "#15121c") + _c(0, 0, 68, "#3a2c28", 6)
                   + f"<g>{giro}{radios}</g>" + _c(0, 0, 18, "#c89a48", 6) + "</g>")
    return detras, cuerpo_ + ruedas


def libro(x, y, s=1.0, giro=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({f(s)})">'
            + _r(-46, -58, 92, 112, "#8a2f2a", 8, 8) + _r(-30, -46, 66, 88, "#f4ead0", 4, 3)
            + _r(-46, -58, 20, 112, "#6a201c", 6, 6) + _p("M -14 -24 h 38 M -14 -4 h 38 M -14 16 h 24", borde=5, color="#8a6a50")
            + "</g>")


def tumba(x, base, nombre, s=1.0):
    """Lápida de piedra con cruz y el montículo de tierra."""
    g = (_p("M -84 0 V -180 Q -84 -262 0 -262 Q 84 -262 84 -180 V 0 Z", "#b9b0b4", 9)
         + _p("M 46 -236 Q 72 -216 72 -176 V -8", borde=14, color="#8a8090")
         + _p("M 0 -232 V -166 M -24 -210 H 24", borde=13, color="#5a5060")
         + _t(0, -106, nombre, 34, "#2a1c2c") + _p("M -40 -76 h 80", borde=6, color="#6a6070")
         + _p("M -130 26 Q 0 -54 130 26 Z", "#6a4430", 8))
    flores = "".join(_c(fx, fy, 11, c, 4) for fx, fy, c in ((-52, -2, "#f0c23b"), (-30, -12, "#e8e4f0"), (-8, 0, "#d8564a")))
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{g}{flores}</g>'


def negro(t0, t1, dur):
    return (f'<rect x="-160" y="-200" width="{W + 320}" height="{H + 400}" fill="#0a0610" opacity="0">'
            f'{anima("opacity", [0, t0, t1], [0, 0, 1], dur)}</rect>')


def punto(actor, enc, marca):
    return enc.punto(actor.esqueleto().marca(marca))


# =================================================================== planos

def S001():
    """Gancho: John acorralado; los agentes detrás y una mano que le planta un revólver."""
    u, dur = "S001", DUR["S001"]
    fondo = cielo(u, 1000, ("#2a1430", "#7a2a40", "#d8603a", "#ffb45a"), (170, 640), "#b85a58")
    m = montanas(960, 4, 380, "#4a2244", "#d8a0a0") + _r(-160, 990, W + 320, 700, "#5a2c28", 8)
    atras = ""
    for i, (p, x, g) in enumerate(((AGENTE, 196, 24), (ROSS, 796, -26))):
        a = quieto(p, POSES["brazos_cruzados"], g, "desprecio", parpadeos=(), penumbra=0.5, borde="#ff8a50",
                   luz=1 if x > 500 else -1, fase=i)
        atras += mov(cuerpo(f"{u}g{i}", dur, a, Encuadre(x, 1230, 1.22)), [0, 0.7], ["0 50", "0 0"], dur, LLEGA)
    base = POSES["de_pie"].con(cabeza_baja=18)
    alza = base.con(cabeza_baja=2, cabeza_ladeo=-5)
    a = Actor(JOHN, base, Vista(giro=-8), "determinacion", mirada=(0, 0.6), borde="#ffb060", luz=1, parpadeos=(2.2,),
              claves=[(0.1, {}), (0.45, {"pose": alza, "expresion": "furia", "mirada": (0, 0)}), (1.3, {}),
                      (1.8, {"pose": alza.con(cabeza_giro=24), "mirada": (0.8, 0.1), "expresion": "determinacion"})])
    enc = encuadrar("primer", a.esqueleto(), x=470, ajuste=0.6, dy=500)
    zoom = transforma("translate", [0, 0.5, dur], ["0 34", "0 0", "0 -20"], dur, LLEGA)
    arma = (antebrazo((1190, 1450), (850, 1290), "#2b2a33", ROSS.piel, 2.3, "sujeta", -1)
            + revolver_en_mano(822, 1260, 188, 2.0, True))
    arma = mov(arma, [0, 0.3, 0.75, dur], ["420 120", "420 120", "0 0", "-30 -8"], dur, LLEGA)
    return Plano(u, dur, capas(fondo, m), detras=atras, actores=[(a, enc, zoom)], delante=arma,
                 atmosfera=destello(0.45, dur, "#ffd0a0", 0.35) + atm.polvo(1, 36, "#ffd0a0", 300, 1300, 0.7),
                 rotulos=[rotulo("JOHN MARSTON", 300, 78, t=0.5)], vineta=0.68, foco=(470, 800), t_foto=1.2)


def S002():
    """La foto de la banda sobre la mesa; el sello rojo acaba cayendo sobre John."""
    u, dur = "S002", DUR["S002"]
    fondo = tablones(u, -160, -200, W + 320, H + 400, "#6a442c", 150, False) + atm.brillo(u + "l", 420, 560, 620, 560, "#ffcf80", 0.5)
    foto = _r(92, 330, 840, 830, "#efe2c0", 10, 12)
    for i, (p, x, y, nombre) in enumerate(((DUTCH, 130, 368, "DUTCH"), (BILL, 532, 368, "BILL"),
                                           (JAVIER, 130, 762, "JAVIER"), (JOHN, 532, 762, "JOHN"))):
        foto += retrato(f"{u}r{i}", p, x, y, 362, 330) + _t(x + 181, y + 374, nombre, 40, "#4a2a1c")
    foto = f'<g transform="rotate(-3 512 745)">{foto}</g>'
    t = 1.15
    cruz = "M 560 790 L 868 1064 M 868 790 L 560 1064"
    equis = desde(t, f'<g opacity="0.88">{_p(cruz, borde=34)}{_p(cruz, borde=20, color="#c8262e")}</g>', dur, 0.08)
    mano = (antebrazo((1340, 1520), (1010, 1190), "#2b2a33", ROSS.piel, 2.4, "puno", 1)
            + _r(930, 1090, 130, 80, "#7a4a2c", 9, 14) + _r(920, 1160, 150, 44, "#c8262e", 9, 8))
    mano = mov(mano, [0, 0.55, t - 0.08, t + 0.25, dur], ["200 200", "-160 -260", "-280 -240", "-280 -240", "160 180"], dur)
    temblor = transforma("translate", [0, t, t + 0.07, t + 0.14, t + 0.24], ["0 0", "0 0", "-12 14", "8 -6", "0 0"], dur)
    mesa = f"<g>{temblor}{foto}{equis}</g>" + revolver_en_mano(150, 1270, -18, 1.7)
    acerca = (f'<g transform="translate(512 760)"><g>{transforma("scale", [0, dur], ["0.96", "1.05"], dur)}'
              f'<g transform="translate(-512 -760)">{mesa}{mano}</g></g></g>')
    return Plano(u, dur, capas(fondo), actores=[(acerca, None)], atmosfera=atm.polvo(2, 26, "#ffe0a8", 300, 1200, 0.6),
                 vineta=0.72, foco=(512, 745), t_foto=2.0)


def S003():
    """1911: John cuelga el cinturón con el revólver en el poste del rancho."""
    u, dur = "S003", DUR["S003"]
    f_, m = rancho(u, 860, sol=(230, -240), semilla=24, cielo_=("#6a78b0", "#e89a7a", "#ffc878", "#ffeab0"))
    poste = cerca(640, 1180, 1340, 330, 150, "#8a6038")
    base = POSES["de_pie"].con(brazo_b=((40, 30), (74, 52)), mano_b="sujeta", cabeza_giro=24, cabeza_baja=8)
    suelta = POSES["de_pie"].con(cabeza_giro=-22, cabeza_baja=-3)
    a = Actor(JOHN, base, Vista(giro=14), CANSADO, mirada=(0.6, 0.4), borde="#ffd080", luz=-1, parpadeos=(1.9,),
              claves=[(0.3, {}), (0.95, {"pose": base.con(brazo_b=((58, 34), (96, 46))), "expresion": "neutral"}),
                      (1.2, {}), (2.0, {"pose": suelta, "expresion": SERENO, "mirada": (-0.6, -0.2)})])
    enc = encuadrar("americano", a.esqueleto(), x=420, ajuste=0.88, dy=240)
    ini = punto(Actor(JOHN, base, Vista(giro=14)), enc, "mano_b")
    correa = "M -84 0 Q 0 58 84 0"
    cinto = (_p(correa, borde=40) + _p(correa, borde=26, color="#7a4a28")
             + _p("M 22 24 L 84 14 L 74 150 L 40 160 Z", "#5a321c", 8)
             + _p("M 40 26 Q 34 -20 62 -30 L 84 -18 L 76 26 Z", "#8a5230", 7) + _r(44, 8, 34, 24, "#8d93a6", 6, 6)
             + "".join(_r(x, y, 13, 26, "#e0bc5c", 5, 4) for x, y in ((-64, 8), (-40, 18), (-16, 22)))
             + _r(-98, -16, 28, 32, "#e0bc5c", 6, 6))
    cinto = f"<g>{cinto}</g>"
    fin = (750, 1045)
    colgado = mov(f'<g transform="translate({f(ini[0])} {f(ini[1] - 6)})">{cinto}</g>', [0, 0.45, 1.15, 1.35],
                  ["0 0", "0 0", f"{f(fin[0] - ini[0])} {f(fin[1] - ini[1])}", f"{f(fin[0] - ini[0])} {f(fin[1] - ini[1] + 8)}"], dur)
    return Plano(u, dur, capas(f_, m), detras=sombra(420, 1420, 210) + poste, actores=[(a, enc)], delante=colgado,
                 atmosfera=atm.polvo(3, 30, "#fff0c0", 400, 1300, 0.7),
                 vineta=0.55, foco=(500, 800), t_foto=2.4)


def S004():
    """El rancho: John, Abigail saludando y Jack con su libro."""
    u, dur = "S004", DUR["S004"]
    f_, m = rancho(u, 790, sol=(512, -300), semilla=34, cielo_=("#5a6aa8", "#d8847a", "#ffb868", "#ffe4a4"))
    jb = POSES["de_pie"].con(cabeza_giro=14)
    john = Actor(JOHN, jb, Vista(giro=12), "feliz", borde="#ffd080", luz=1, parpadeos=(0.9, 3.0),
                 claves=[(0.3, {}), (0.9, {"pose": jb.con(cabeza_ladeo=7, cabeza_giro=24), "mirada": (0.6, 0)})])
    ab = POSES["de_pie"].con(brazo_a=((10, 14), (-30, 40)))
    saluda = ab.con(brazo_b=((70, 20), (158, 20)), mano_b="abierta", cabeza_ladeo=-7)
    abi = Actor(ABIGAIL, ab, Vista(giro=-14), "feliz", borde="#ffd080", luz=1, parpadeos=(2.4,),
                claves=[(1.2, {}), (1.65, {"pose": saluda}), (2.0, {"pose": saluda.con(brazo_b=((70, 20), (186, 20)))}),
                        (2.35, {"pose": saluda}), (2.9, {"pose": ab.con(cabeza_giro=-14)})])
    jk = POSES["de_pie"].con(brazo_a=((16, 30), (-40, 92)), brazo_b=((16, 30), (-40, 92)), mano_a="sujeta",
                             mano_b="sujeta", cabeza_baja=20)
    jack = Actor(JACK, jk, Vista(giro=-4), "neutral", mirada=(0, 0.6), borde="#ffd080", luz=1, parpadeos=(1.4,),
                 claves=[(2.6, {}), (3.1, {"pose": jk.con(cabeza_baja=-2, cabeza_ladeo=8), "expresion": "feliz",
                                           "mirada": (0, 0)})])
    ej, ea, ek = Encuadre(262, 1330, 0.92), Encuadre(756, 1330, 0.9), Encuadre(510, 1400, 0.72)
    a1, a2 = punto(jack, ek, "mano_a"), punto(jack, ek, "mano_b")
    tomo = libro((a1[0] + a2[0]) / 2, (a1[1] + a2[1]) / 2 - 8, 0.82)
    detras = sombra(262, 1330, 150) + sombra(756, 1330, 150) + sombra(510, 1400, 110)
    return Plano(u, dur, capas(f_, m), detras=detras, actores=[(john, ej), (abi, ea), (jack, ek)], delante=tomo,
                 atmosfera=atm.polvo(4, 28, "#fff0c0", 400, 1300, 0.6),
                 vineta=0.55, foco=(512, 850), t_foto=3.3)


def S005():
    """Los federales se llevan a Abigail y a Jack en un automóvil."""
    u, dur = "S005", DUR["S005"]
    f_, m = rancho(u, 640, sol=(820, -200), semilla=44, cielo_=("#3a2c5a", "#8a3c58", "#d86a48", "#f4a860"))
    m += _p("M -160 1010 Q 400 940 1200 1060 L 1200 1330 Q 400 1180 -160 1300 Z", "#9a6438", 7)
    atrasc, delantec = coche_epoca()
    ab = POSES["de_pie"].con(brazo_a=((30, 40), (90, 60)), mano_a="abierta", cabeza_baja=4)
    abi = Actor(ABIGAIL, ab, Vista(giro=34), "miedo", mirada=(0.7, 0), parpadeos=(2.2,), luz=1,
                claves=[(1.0, {}), (1.6, {"pose": ab.con(brazo_a=((60, 30), (140, 50)), cabeza_giro=14),
                                          "expresion": "tristeza"})])
    jk = POSES["de_pie"].con(cabeza_baja=2)
    jack = Actor(JACK, jk, Vista(giro=28), "miedo", mirada=(0.7, 0), parpadeos=(1.3,), luz=1,
                 claves=[(1.4, {}), (2.0, {"pose": jk.con(cabeza_giro=18, cabeza_ladeo=-8)})])
    # el coche, en coordenadas propias: los pasajeros van entre la capota y la carrocería
    pasajeros = cuerpo(u + "ab", dur, abi, Encuadre(48, 62, 0.64)) + cuerpo(u + "jk", dur, jack, Encuadre(190, 40, 0.6))
    conductor = quieto(AGENTE, POSES["de_pie"].con(cabeza_baja=4), -40, "desprecio", parpadeos=())
    pasajeros = cuerpo(u + "cd", dur, conductor, Encuadre(-100, 62, 0.62)) + pasajeros
    # por debajo de la carrocería no asoman piernas
    dentro = (atrasc + f'<defs><clipPath id="{u}caja"><rect x="-420" y="-700" width="840" height="540"/></clipPath></defs>'
              f'<g clip-path="url(#{u}caja)">{pasajeros}</g>' + delantec)
    auto = f'<g transform="translate(440 1160) scale(1.1)">{dentro}</g>'
    auto = mov(auto, [0, 1.0, dur], ["0 0", "0 0", "-220 -24"], dur, "0.5 0.05 0.7 0.7")
    rb = POSES["de_pie"].con(cabeza_giro=-30, brazo_a=((10, 4), (6, 10)))
    ross = Actor(ROSS, rb, Vista(giro=-24), "desprecio", mirada=(-0.5, 0), borde="#ff9a60", luz=1, parpadeos=(),
                 claves=[(0.3, {}), (0.8, {"pose": rb.con(brazo_a=((62, 30), (86, 30)), mano_a="senala")}),
                         (2.3, {}), (2.9, {"pose": rb.con(cabeza_giro=4), "mirada": (0, 0)})])
    polvo_ = desde(1.0, polvareda(5, 800, 1140, 18, "#e0b080", 240, 0.85), dur, 0.3)
    return Plano(u, dur, capas(f_, m), detras=sombra(470, 1150, 360) + polvo_,
                 actores=[(auto, None), (ross, Encuadre(826, 1450, 0.96))],
                 atmosfera=atm.polvo(5, 30, "#ffd0a0", 400, 1300, 0.7), vineta=0.64, foco=(450, 850), t_foto=1.5)


def S006():
    """El trato: por encima del hombro de John, Ross le enseña la foto de su familia."""
    u, dur = "S006", DUR["S006"]
    f_, m = rancho(u, 940, sol=(130, -300), semilla=54, cielo_=("#2a2450", "#6a3458", "#b85048", "#e88c50"))
    base = POSES["de_pie"].con(brazo_b=((14, 20), (-20, 80)), mano_b="sujeta", cabeza_baja=4)
    ensena = base.con(brazo_b=((20, 52), (18, 86)), cabeza_baja=10, cabeza_ladeo=-6)
    a = Actor(ROSS, base, Vista(giro=-12), "desprecio", borde="#ff9a60", luz=1, parpadeos=(2.4,),
              claves=[(0.2, {}), (0.85, {"pose": ensena}), (2.1, {}),
                      (2.6, {"pose": ensena.con(cabeza_ladeo=8, cabeza_baja=6)})])
    enc = encuadrar("medio", a.esqueleto(), x=610, ajuste=0.84, dy=200)
    ini = punto(Actor(ROSS, base, Vista(giro=-12)), enc, "mano_b")
    fin = punto(Actor(ROSS, ensena, Vista(giro=-12)), enc, "mano_b")
    foto = (_r(-150, -112, 300, 224, "#efe2c0", 9, 8) + retrato(u + "a", ABIGAIL, -136, -98, 134, 196, expr="tristeza")
            + retrato(u + "j", JACK, 2, -98, 134, 196, expr="miedo"))
    foto = f'<g transform="translate({f(ini[0] - 20)} {f(ini[1] - 80)}) rotate(-5)">{foto}</g>'
    foto = mov(foto, [0, 0.2, 0.85], ["0 0", "0 0", f"{f(fin[0] - ini[0])} {f(fin[1] - ini[1])}"], dur)
    jb = POSES["de_pie"].con(cabeza_baja=2)
    j = Actor(JOHN, jb, Vista(giro=146), "neutral", parpadeos=(), penumbra=0.1, borde="#ffc080", luz=1,
              claves=[(1.2, {}), (1.9, {"pose": jb.con(cabeza_baja=20, cabeza_ladeo=-8)})])
    ej = encuadrar("sobre_hombro", j.esqueleto(), x=150, ajuste=0.88, dy=290)
    cuerpo_ross = cuerpo(u + "r", dur, a, enc) + foto
    return Plano(u, dur, capas(f_, m), actores=[(cuerpo_ross, None), (j, ej)],
                 atmosfera=atm.polvo(6, 24, "#ffc890", 300, 1300, 0.6),
                 rotulos=[rotulo("EDGAR ROSS", 300, 78, caja="#2b2a33", x=560, t=0.3)], vineta=0.68,
                 foco=(580, 800), t_foto=1.7)


def S007():
    """Detalle: los tres carteles de su antigua banda, clavados uno tras otro."""
    u, dur = "S007", DUR["S007"]
    fondo = tablones(u, -160, -200, W + 320, H + 400, "#8a5a36", 130) + atm.brillo(u + "l", 760, 420, 520, 520, "#ffd890", 0.5)
    out = ""
    for i, (p, x, y, g, nombre, t) in enumerate(((BILL, 300, 500, -6, "BILL", 0.05), (JAVIER, 726, 540, 5, "JAVIER", 0.55),
                                                 (DUTCH, 500, 930, -2, "DUTCH", 1.05))):
        c = cartel(f"{u}c{i}", p, 0, 0, nombre, g, 1.12)
        golpe = transforma("scale", [0, t, t + 0.18, t + 0.3], ["1.6", "1.6", "0.95", "1"], dur, LLEGA)
        out += desde(t, f'<g transform="translate({x} {y})"><g>{golpe}{c}</g></g>', dur, 0.08)
    mano = (antebrazo((1280, 1600), (900, 1300), "#8a4a38", JOHN.piel, 2.5, "puno", 1)
            + revolver_en_mano(860, 1270, 212, 1.6, True))
    mano = mov(mano, [0, 1.35, 1.9, dur], ["380 300", "380 300", "-20 -20", "-40 -30"], dur, LLEGA)
    return Plano(u, dur, capas(fondo), actores=[(out, None)], delante=mano,
                 atmosfera=destello(1.05, dur, "#fff0c0", 0.3) + atm.polvo(7, 26, "#ffe0a8", 300, 1200, 0.6),
                 vineta=0.72, foco=(512, 700), t_foto=2.3)


def S008():
    """Bill, en lo alto del fuerte, recibe a John a tiros."""
    u, dur = "S008", DUR["S008"]
    fondo = cielo(u, 900, ("#4a5a98", "#c87a70", "#f4a860", "#ffdc98"), (130, 520))
    muro = _r(120, 1000, 1100, 500, "#b8825a", 9)
    for x in range(120, 1180, 150):
        muro += _r(x, 940, 90, 70, "#b8825a", 9, 8)
    for y in range(1070, 1440, 74):
        for x in range(150 + (y % 148) // 2, 1100, 170):
            muro += _p(f"M {x} {y} h 90", borde=6, color="#8a5a40")
    muro += _r(150, 700, 190, 800, "#a8724e", 9) + _r(130, 660, 230, 70, "#b8825a", 9, 8) + _r(212, 770, 66, 90, "#3a2018", 8, 30)
    m = montanas(880, 12, 280, "#9a5a6a") + muro + _r(-160, 1440, W + 320, 500, "#a86c40", 8)
    base = POSES["apuntar"].con(torso=8, brazo_b=((24, 62), (20, 56)), brazo_a=((4, 44), (-24, 46)))
    tira = base.con(torso=-2)
    bill = Actor(BILL, base, Vista(giro=-38, picado=-12), "furia", borde="#ffc070", luz=-1, parpadeos=(),
                 claves=[(0.45, {}), (0.6, {"pose": tira}), (0.85, {"pose": base}), (1.35, {}), (1.5, {"pose": tira}),
                         (1.75, {"pose": base}), (2.3, {}), (2.45, {"pose": tira}), (2.7, {"pose": base})])
    eb = Encuadre(650, 1005, 0.84)
    px, py = punto(Actor(BILL, base, Vista(giro=-38, picado=-12)), eb, "mano_b")
    tiros = fogonazo(u + "f", px - 112, py - 26, (0.45, 1.35, 2.3, 3.2), dur, 66)
    jb = Pose(pierna_a=((9, 60), (3, -60)), pierna_b=((9, 20), (3, -88)), torso=30, cabeza_baja=-4,
              brazo_a=((20, 30), (-10, 80)), brazo_b=((30, 40), (30, 130)), mano_b="pistola", mano_a="puno")
    agacha = jb.con(torso=44, cabeza_baja=18)
    john = Actor(JOHN, jb, Vista(giro=62), "determinacion", borde="#ffc070", luz=-1, parpadeos=(1.9,),
                 claves=[(0.5, {}), (0.75, {"pose": agacha, "expresion": "dolor"}), (1.2, {}),
                         (1.8, {"pose": jb.con(torso=20), "expresion": "determinacion"}), (2.45, {}),
                         (2.65, {"pose": agacha}), (3.1, {"pose": jb})])
    roca = _p("M 420 1700 L 446 1270 L 560 1180 L 660 1230 L 760 1190 L 860 1300 L 900 1700 Z", "#6a4038", 9) \
        + _p("M 470 1280 L 560 1200 L 660 1250", borde=10, color="#9a685a")
    impactos = ""
    for i, (x, y, t) in enumerate(((500, 1230, 0.55), (610, 1205, 1.45), (545, 1250, 2.4))):
        impactos += desde(t, estrella(x, y, 46, 18, 7, "#fff0b0", 5, i), dur, 0.03, t + 0.14)
        impactos += desde(t, polvareda(80 + i, x, y, 6, "#e8c8a0", 60, 0.9), dur, 0.05, t + 0.7)
    ej = Encuadre(262, 1510, 1.08)
    return Plano(u, dur, capas(fondo, m), detras=sombra(650, 1005, 130) + cuerpo(u + "b", dur, bill, eb) + tiros,
                 actores=[(john, ej)], delante=roca + impactos,
                 atmosfera=atm.polvo(8, 34, "#ffe0a8", 400, 1300),
                 vineta=0.62,
                 foco=(560, 800), t_foto=1.4)


def S009():
    """Persecución a caballo hasta México; después, Javier Escuella."""
    u, dur = "S009", DUR["S009"]
    t = 2.05
    f_, m = mexico(u, 880)
    caza = ""
    for i, (x, y, s, ropa, somb, pelaje) in enumerate(((700, 1090, 0.98, "#6f6a3c", "#7a5434", "#4a3028"),
                                                      (290, 1260, 1.24, "#8a4a38", "#25222a", "#7a4a2c"))):
        caza += sombra(x, y, 150 * s, .3) + polvareda(90 + i, x - 100 * s, y - 8, 12, "#f0d4a0", -180, 0.85) \
            + jinete(x, y, s, pelaje=pelaje, ropa=ropa, sombrero=somb, piel="#d3a07c", periodo=0.46, fase=i * 0.2)
    caza = mov(caza, [0, t + 0.3], ["-170 10", "150 -14"], dur, "0.3 0.2 0.7 0.8")
    antes = f_ + m + caza
    g2, h2 = mexico(u + "b", 760)
    base = POSES["caminar"].con(cabeza_giro=40, brazo_b=((20, 20), (14, 60)), mano_b="pistola")
    gira = POSES["de_pie"].con(cabeza_giro=0, cabeza_baja=6, torso=4, brazo_b=((30, 30), (40, 80)), mano_b="pistola")
    jv = Actor(JAVIER, base, Vista(giro=-26), "miedo", mirada=(0.8, 0), borde="#ffffff", luz=-1, parpadeos=(3.5,),
               claves=[(t + 0.25, {}), (t + 0.85, {"pose": gira, "expresion": "desprecio", "mirada": (0, 0)})])
    ev = encuadrar("medio", jv.esqueleto(), x=500, ajuste=0.84, dy=230)
    despues = g2 + h2 + cuerpo(u + "jv", dur, jv, ev)
    cambio = desde(t, despues, dur, 0.14) + destello(t, dur, "#ffffff", 0.6)
    return Plano(u, dur, actores=[(antes, None), (cambio, None)],
                 atmosfera=atm.polvo(9, 30, "#ffffff", 400, 1300, 0.7),
                 vineta=0.45, foco=(512, 850), t_foto=3.5)


def S010():
    """Dutch en la nieve; el recuerdo: el hombre que crió a John."""
    u, dur = "S010", DUR["S010"]
    t = 2.6
    f_, m = nevada(u, 900)
    base = POSES["de_pie"].con(cabeza_baja=14, cabeza_giro=-22)
    mira = POSES["de_pie"].con(cabeza_baja=2, cabeza_giro=4, cabeza_ladeo=6)
    a = Actor(DUTCH, base, Vista(giro=-10), "tristeza", mirada=(-0.6, 0.2), borde="#dfe8ff", luz=-1, parpadeos=(1.7,),
              claves=[(0.4, {}), (1.3, {"pose": mira, "expresion": "desprecio", "mirada": (0, 0)})])
    enc = encuadrar("medio", a.esqueleto(), x=470, ajuste=0.83, dy=270)
    ahora = f_ + m + mov(cuerpo(u + "d", dur, a, enc), [0, t], ["0 16", "0 -12"], dur)

    fondo = (cielo(u + "r", 900, ("#5a3a2a", "#a86a40", "#dca566", "#f4d9a0"), (520, 600), "#e8c090")
             + montanas(880, 21, 300, "#8a5c42", "#ecd8b4") + _r(-160, 900, W + 320, 900, "#a87848", 7)
             + casa(90, 920, 0.8, "#8a5a38") + maleza(8, 960, 12, "#6a4a28", 40))
    pd = POSES["de_pie"].con(torso=14, cabeza_baja=14, brazo_b=((6, 10), (8, 20)))
    tiende = pd.con(brazo_b=((30, 46), (60, 62)), mano_b="abierta", cabeza_ladeo=8)
    d = Actor(DUTCH_JOVEN, pd, Vista(giro=36), CARISMA, parpadeos=(), luz=1, borde="#ffd890",
              claves=[(t + 0.15, {}), (t + 0.8, {"pose": tiende})])
    nb = POSES["de_pie"].con(cabeza_baja=12)
    sube = nb.con(cabeza_baja=-14, brazo_a=((30, 50), (70, 70)), mano_a="abierta")
    n = Actor(JOHN_NINO, nb, Vista(giro=-40), "tristeza", parpadeos=(), luz=1, borde="#ffd890",
              claves=[(t + 0.8, {}), (t + 1.6, {"pose": sube, "expresion": "sorpresa", "mirada": (-0.3, -0.6)})])
    marco = _r(100, 236, 824, 1240, "none", 0, 24, f'', 1).replace('fill="none"', 'fill="none" stroke="#f4e4bc" stroke-width="12"')
    antes = (fondo + sombra(360, 1330, 180) + sombra(700, 1330, 110) + cuerpo(u + "dj", dur, d, Encuadre(360, 1330, 1.04))
             + cuerpo(u + "n", dur, n, Encuadre(700, 1330, 0.8))
             + _r(-160, -200, W + 320, H + 400, "#8a5428", op=0.2) + marco)
    cambio = desde(t, antes, dur, 0.3) + destello(t, dur, "#ffe8c0", 0.55)
    nieve = f'<g>{anima("opacity", [0, t, t + 0.3], [1, 1, 0], dur)}{nieve_cae(u)}</g>'
    return Plano(u, dur, actores=[(ahora, None), (cambio, None)], atmosfera=nieve,
                 rotulos=[f'<g>{anima("opacity", [0, t, t + 0.15], [1, 1, 0], dur)}'
                          f'{rotulo("DUTCH VAN DER LINDE", 300, 60, caja="#d8404a", t=0.3)}</g>'],
                 vineta=0.62, foco=(480, 800), t_foto=2.2)


def _risco(x1=640, y=1180):
    return (_p(f"M -160 {y} L {x1} {y} L {x1 + 30} {y + 70} L {x1 - 40} {y + 150} L {x1 - 10} 1750 L -160 1750 Z",
               "#4a4a68", 9)
            + _p(f"M -160 {y} L {x1} {y} L {x1 + 14} {y + 34} Q {x1 - 200} {y + 70} -160 {y + 36} Z", "#eef0fa", 7)
            + _p(f"M {x1 - 120} {y + 110} l -40 130 l 60 110 M 140 {y + 90} l 50 160", borde=8, color="#2c2c48"))


def S011():
    """Dutch acorralado al borde; por encima del hombro de John, que le apunta."""
    u, dur = "S011", DUR["S011"]
    f_, m = nevada(u, 850)
    m += _p("M 40 1260 L 110 1120 L 700 1110 L 780 1270 L 700 1700 L 100 1700 Z", "#4a4a68", 9) \
        + _p("M 40 1260 L 110 1120 L 700 1110 L 780 1270 Q 420 1200 40 1260 Z", "#e4e8f8", 7)
    base = POSES["de_pie"].con(brazo_a=((30, 20), (50, 40)), brazo_b=((30, 20), (50, 40)), mano_a="abierta",
                               mano_b="abierta")
    abre = base.con(brazo_a=((62, 18), (100, 30)), brazo_b=((62, 18), (100, 30)), cabeza_ladeo=-8)
    senala = base.con(brazo_a=((20, 14), (20, 30)), brazo_b=((50, 56), (70, 74)), mano_b="senala", torso=8,
                      mano_a="abierta")
    a = Actor(DUTCH, base, Vista(giro=12), "tristeza", borde="#ffd0b0", luz=1, parpadeos=(1.3,),
              claves=[(0.25, {}), (0.8, {"pose": abre, "expresion": CARISMA}), (1.2, {"pose": abre.con(cabeza_baja=8)}),
                      (1.7, {"pose": abre, "expresion": "desprecio"}), (2.4, {"pose": senala, "expresion": "furia"}),
                      (3.1, {"pose": senala.con(cabeza_ladeo=8, torso=2)}), (3.8, {"pose": senala})])
    ed = Encuadre(390, 1190, 0.94)
    jb = POSES["apuntar"].con(cabeza_baja=2)
    j = Actor(JOHN, jb, Vista(giro=-152), "determinacion", parpadeos=(), penumbra=0.14, borde="#ffc8a0", luz=-1,
              claves=[(1.6, {}), (2.1, {"pose": jb.con(cabeza_ladeo=6)})])
    ej = encuadrar("sobre_hombro", j.esqueleto(), x=730, ajuste=0.78, dy=360)
    ahogo = mov(cuerpo(u + "d", dur, a, ed), [0, dur], ["-10 0", "14 -6"], dur)
    return Plano(u, dur, capas(f_, m), detras=sombra(390, 1190, 150), actores=[(ahogo, None), (j, ej)],
                 atmosfera=nieve_cae(u, 11, 70), vineta=0.64, foco=(420, 760), t_foto=2.8)


def S012():
    """«Un monstruo nuevo» en los ojos de Dutch; después se deja caer al vacío."""
    u, dur = "S012", DUR["S012"]
    t = 1.6
    cerca_ = cielo(u, 1100, ("#1c2448", "#4a5080", "#8a7090", "#c89a98"), None, "#9a88ac") \
        + montanas(1200, 131, 600, "#343c64", "#c8cce4")
    base = POSES["de_pie"].con(cabeza_baja=8)
    a = Actor(DUTCH, base, Vista(giro=8), "desprecio", mirada=(0.2, 0), borde="#c8d8ff", luz=-1, parpadeos=(1.2,),
              claves=[(0.3, {}), (0.9, {"pose": base.con(cabeza_baja=-2, cabeza_ladeo=-9), "expresion": "tristeza",
                                        "mirada": (-0.1, -0.5)})])
    enc = encuadrar("primerisimo", a.esqueleto(), x=512, ajuste=0.74, dy=300)
    primero = cerca_ + mov(cuerpo(u + "p", dur, a, enc), [0, t], ["0 24", "0 -16"], dur)

    f_, m = nevada(u + "n", 800)
    abismo = m + atm.niebla(u + "a", 132, 1400, "#e0e4f8", 0.85, 8) + _risco(470, 1000)
    pie = POSES["de_pie"].con(brazo_a=((80, 10), (96, 10)), brazo_b=((80, 10), (96, 10)), mano_a="abierta",
                              mano_b="abierta", cabeza_baja=-10)
    cae = pie.con(brazo_a=((120, 30), (140, 30)), brazo_b=((110, 30), (128, 30)), pierna_a=((14, 30), (8, 0)),
                  pierna_b=((10, 14), (4, -20)))
    d = Actor(DUTCH, pie, Vista(giro=-6), "desprecio", borde="#ffd0b0", luz=1, parpadeos=(),
              claves=[(t + 0.55, {}), (t + 1.1, {"pose": cae, "expresion": PAZ})])
    fig = cuerpo(u + "d", dur, d, Encuadre(0, 0, 0.72))
    # gira hacia atrás sobre los pies y se pierde en la niebla
    caida = (f'<g transform="translate(455 1000)"><g>'
             f'{transforma("translate", [0, t + 0.55, t + 1.2, dur], ["0 0", "0 0", "120 60", "330 900"], dur, ARRANCA)}<g>'
             f'{transforma("rotate", [0, t + 0.4, t + 1.2, dur], ["0", "-6", "52", "128"], dur, ARRANCA)}{fig}</g></g></g>')
    jb = POSES["arma_baja"]
    john = Actor(JOHN, jb, Vista(giro=70), "determinacion", parpadeos=(), borde="#ffd0b0", luz=1,
                 claves=[(t + 0.6, {}), (t + 1.2, {"pose": jb.con(torso=12, cabeza_baja=12), "expresion": "sorpresa"})])
    john_ = cuerpo(u + "j", dur, john, Encuadre(170, 1000, 0.66))
    niebla_ = atm.niebla(u + "b", 133, 1560, "#eef0fa", 0.9, 7)
    segundo = f_ + abismo + sombra(170, 1000, 90) + john_ + caida + niebla_
    cambio = desde(t, segundo, dur, 0.12) + destello(t, dur, "#e0e8ff", 0.6)
    return Plano(u, dur, actores=[(primero, None), (cambio, None)], atmosfera=nieve_cae(u, 12, 60),
                 vineta=0.66, foco=(512, 760), t_foto=2.55)


def S013():
    """De vuelta en casa: John carga heno, Abigail lo mira y Jack lee en la valla."""
    u, dur = "S013", DUR["S013"]
    f_, m = rancho(u, 780, sol=(840, -340), semilla=64, cielo_=("#4a86c0", "#8ec0d8", "#ffd898", "#fff0c0"))
    m += cerca(560, 1120, 1130, 170, 130) + jinete(120, 1050, 0.6, pelaje="#8a5430", montado=False, quieto_=True)
    jk = Pose(pierna_a=((10, 80), (4, 4)), pierna_b=((12, 80), (6, 16)), brazo_a=((16, 36), (-36, 96)),
              brazo_b=((16, 36), (-36, 96)), mano_a="sujeta", mano_b="sujeta", cabeza_baja=18)
    jack = Actor(JACK, jk, Vista(giro=-16), "feliz", mirada=(0, 0.6), parpadeos=(2.0,), borde="#ffe0a0", luz=1,
                 claves=[(2.4, {}), (3.0, {"pose": jk.con(cabeza_baja=2), "mirada": (-0.7, 0)})])
    ek = Encuadre(800, 1150, 0.68)
    a1, a2 = punto(jack, ek, "mano_a"), punto(jack, ek, "mano_b")
    ab = POSES["de_pie"].con(brazo_a=((16, 24), (-40, 80)), brazo_b=((16, 24), (-40, 80)))
    abi = Actor(ABIGAIL, ab, Vista(giro=28), "feliz", parpadeos=(1.1,), borde="#ffe0a0", luz=1,
                claves=[(1.6, {}), (2.2, {"pose": ab.con(cabeza_ladeo=10)})])
    carga = POSES["de_pie"].con(brazo_a=((18, 40), (-6, 96)), brazo_b=((18, 40), (-6, 96)), mano_a="sujeta",
                                mano_b="sujeta", torso=-4)
    baja = POSES["de_pie"].con(brazo_a=((14, 40), (0, 56)), brazo_b=((14, 40), (0, 56)), mano_a="sujeta",
                               mano_b="sujeta", torso=24, cabeza_baja=-6)
    claves = [(0.6, {"pose": baja, "expresion": "determinacion"}), (1.3, {"pose": carga, "expresion": "feliz"}),
              (2.1, {"pose": baja}), (2.9, {"pose": carga}), (3.7, {"pose": carga.con(cabeza_ladeo=-7, cabeza_giro=16)})]
    john = Actor(JOHN, carga, Vista(giro=20), "feliz", borde="#ffe0a0", luz=1, parpadeos=(1.8, 3.9), claves=claves)
    ej = Encuadre(430, 1420, 1.04)
    pos = []
    for pose in (carga, baja):
        q = Actor(JOHN, pose, Vista(giro=20))
        h1, h2 = punto(q, ej, "mano_a"), punto(q, ej, "mano_b")
        pos.append(((h1[0] + h2[0]) / 2, (h1[1] + h2[1]) / 2))
    bala = _r(-135, -74, 270, 148, "#e0b450", 9, 18)
    bala += "".join(_p(f"M {x} -56 q 10 50 -4 112", borde=5, color="#a87c28") for x in range(-108, 130, 30))
    bala += _p("M -60 -74 v 148 M 60 -74 v 148", borde=11, color="#7a4a28")
    d = [f"{f(pos[i][0])} {f(pos[i][1] - 10)}" for i in (0, 1, 0, 1, 0, 0)]
    heno = f'<g>{transforma("translate", [0, 0.6, 1.3, 2.1, 2.9, 3.7], d, dur)}{bala}</g>'
    return Plano(u, dur, capas(f_, m),
                 detras=sombra(178, 1220, 110) + cuerpo(u + "ab", dur, abi, Encuadre(178, 1220, 0.72))
                 + cuerpo(u + "jk", dur, jack, ek) + libro((a1[0] + a2[0]) / 2, (a1[1] + a2[1]) / 2 - 8, 0.7)
                 + sombra(430, 1420, 220),
                 actores=[(john, ej)], delante=heno,
                 atmosfera=atm.polvo(13, 34, "#fff4c8", 400, 1300, 0.8), vineta=0.45, foco=(450, 850), t_foto=1.5)


def S014():
    """Ross no ha terminado: John sigue en su lista."""
    u, dur = "S014", DUR["S014"]
    pared = tablones(u, -160, -200, W + 320, H + 400, "#3c3040", 140)
    luz = atm.brillo(u + "l", 880, 520, 560, 700, "#d8783c", 0.6)
    base = POSES["de_pie"].con(cabeza_baja=16, cabeza_giro=-18)
    alza = POSES["de_pie"].con(cabeza_baja=6)
    a = Actor(ROSS, base, Vista(giro=-8), "desprecio", mirada=(-0.7, 0.6), borde="#ff8a50", luz=1, parpadeos=(3.4,),
              claves=[(0.35, {}), (1.0, {"pose": alza, "mirada": (0, 0)}), (2.3, {}),
                      (2.9, {"pose": alza.con(cabeza_baja=12, cabeza_ladeo=-6), "expresion": "determinacion"})])
    enc = encuadrar("primer", a.esqueleto(), x=610, ajuste=0.72, dy=230)
    t = 1.9
    c = cartel(u + "c", JOHN, 0, 0, "JOHN", 0, 1.05, "neutral")
    aro = (f'<ellipse cx="0" cy="-6" rx="138" ry="148" fill="none" stroke="#c8262e" stroke-width="18" '
           f'stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900" transform="rotate(-90 0 -6)">'
           f'{anima("stroke-dashoffset", [0, t + 0.6, t + 1.3], [900, 900, 0], dur)}</ellipse>')
    hoja = f'<g transform="translate(268 1020) rotate(-8)">{c}{aro}</g>' \
        + antebrazo((-150, 1650), (144, 1230), "#2b2a33", ROSS.piel, 2.1, "sujeta", 1)
    hoja = mov(hoja, [0, t, t + 0.55], ["-160 760", "-160 760", "0 0"], dur, LLEGA)
    zoom = transforma("translate", [0, 0.6, dur], ["36 0", "0 0", "-18 -8"], dur, LLEGA)
    return Plano(u, dur, capas(pared, luz), actores=[(a, enc, zoom)], delante=hoja,
                 atmosfera=atm.humo(u + "h", 900, 1150, "#b8a8b8", 6, 620, 3.6, 1.2), vineta=0.78,
                 foco=(600, 700), t_foto=3.5)


def S015():
    """Gran general: un ejército rodea el rancho."""
    u, dur = "S015", DUR["S015"]
    fondo = cielo(u, 700, ("#2a1438", "#7a2a44", "#d85a3a", "#ffae5a"), (512, 600), "#a84a58", 100)
    m = (montanas(690, 141, 300, "#4a1e40", "#c98a90") + _r(-160, 690, W + 320, 1100, "#9a5434", 8)
         + loma(760, 142, 20, "#8a4a32") + casa(430, 900, 0.56) + granero(660, 892, 0.56) + cerca(330, 790, 950, 60, 60))
    ejercito = ""

    def fila(puntos, t0, dx, dy):
        out = ""
        for i, (x, y, s, esp) in enumerate(puntos):
            t = t0 + i * 0.07
            out += desde(t, mov(sombra(x, y, 50 * s) + soldado(x, y, s, espejo=esp, fase=i * 0.23),
                                [0, t, t + 0.7], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, LLEGA), dur, 0.15)
        return out

    lejos = [(x, 760 + (x % 3) * 8, 0.28, x > 512) for x in range(40, 1040, 62)]
    ejercito += fila(lejos, 0.0, 0, 30)
    ejercito += fila([(x, y, 0.56, False) for x, y in ((90, 930), (170, 1010), (110, 1100), (230, 1140))], 0.5, -160, 0)
    ejercito += fila([(x, y, 0.56, True) for x, y in ((934, 920), (850, 1000), (920, 1090), (800, 1150))], 0.6, 160, 0)
    ejercito += fila([(x, 1400 + (i % 2) * 40, 0.98, x > 512) for i, x in enumerate((100, 280, 460, 650, 830, 1000))],
                     1.1, 0, 180)
    jinetes = "".join(jinete(x, 850, 0.3, fase=i * 0.2, borde=4) for i, x in enumerate((110, 230)))
    jinetes = mov(jinetes, [0, dur], ["-110 0", "40 0"], dur)
    return Plano(u, dur, capas(fondo, m), actores=[(jinetes + ejercito, None)],
                 atmosfera=polvareda(3, 180, 1120, 10, "#c8745a", -160) + polvareda(4, 870, 1100, 10, "#c8745a", 160)
                 + atm.polvo(15, 30, "#ffb070", 400, 1300), vineta=0.68, foco=(512, 880), t_foto=2.7)


def _portico(x, y, w, h, uid):
    """La puerta abierta de un granero vista desde dentro, con el atardecer fuera."""
    fuera = (cielo(uid, y + h - 120, ("#5a3468", "#c85a54", "#f49a50", "#ffd880"), (x + w * .6, y + h - 290), "#e88a70")
             + montanas(y + h - 130, 151, 190, "#6a3458", "#e8c0b0", 6, x - 80, x + w + 80)
             + _r(x - 40, y + h - 140, w + 80, 200, "#b0683c", 7))
    return (f'<defs><clipPath id="{uid}p"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
            f'<g clip-path="url(#{uid}p)">{fuera}</g>')


def S016():
    """John saca a Abigail y a Jack por la puerta de atrás."""
    u, dur = "S016", DUR["S016"]
    pared = tablones(u, -160, -200, W + 320, H + 400, "#6a3c2a", 120)
    hueco = _portico(520, 420, 400, 780, u + "x") + _r(520, 420, 400, 780, "none", 12) \
        + jinete(770, 1130, 0.7, pelaje="#3a1c28", ropa="#3a1c28", sombrero="#3a1c28", piel="#3a1c28",
                 montado=False, quieto_=True)
    suelo = _r(-160, 1200, W + 320, 600, "#8a5a34", 8) + _p("M 520 1200 L 920 1200 L 760 1700 L 200 1700 Z", "#e89a50", op=0.45)
    heno = "".join(_r(x, y, 200, 110, "#c89a40", 8, 16) for x, y in ((-60, 1050), (-20, 940), (110, 1080)))
    urge = POSES["de_pie"].con(brazo_b=((62, 30), (88, 28)), mano_b="senala", cabeza_giro=-26, torso=8)
    base = POSES["de_pie"].con(brazo_b=((26, 40), (40, 70)), mano_b="abierta", cabeza_giro=-20, torso=4)
    john = Actor(JOHN, base, Vista(giro=14), "miedo", mirada=(-0.3, 0), borde="#ffc060", luz=1, parpadeos=(1.9,),
                 claves=[(0.15, {}), (0.6, {"pose": urge, "expresion": "determinacion", "mirada": (0.6, 0)}),
                         (1.6, {}), (2.1, {"pose": urge.con(cabeza_giro=18), "mirada": (0.4, 0)})])
    ab = POSES["de_pie"].con(brazo_a=((30, 40), (-30, 90)), cabeza_ladeo=-6)
    abi = Actor(ABIGAIL, ab, Vista(giro=-26), "miedo", mirada=(-0.7, -0.2), borde="#ffc060", luz=1, parpadeos=(0.7,),
                claves=[(0.9, {}), (1.6, {"pose": ab.con(cabeza_ladeo=10, cabeza_baja=12), "expresion": "tristeza"})])
    jk = POSES["de_pie"].con(cabeza_baja=-6)
    jack = Actor(JACK, jk, Vista(giro=-20), "miedo", mirada=(-0.6, -0.5), borde="#ffc060", luz=1, parpadeos=(1.3,),
                 claves=[(1.3, {}), (1.9, {"pose": jk.con(cabeza_ladeo=10), "expresion": "tristeza"})])
    huyen = (sombra(690, 1320, 130) + cuerpo(u + "ab", dur, abi, Encuadre(650, 1320, 0.92))
             + sombra(840, 1350, 90) + cuerpo(u + "jk", dur, jack, Encuadre(834, 1350, 0.74)))
    huyen = mov(huyen, [0, 1.2, dur], ["-30 14", "-10 6", "34 -18"], dur)
    return Plano(u, dur, capas(pared, hueco + suelo + heno), detras=huyen + sombra(264, 1420, 200),
                 actores=[(john, Encuadre(268, 1420, 1.1))],
                 atmosfera=atm.polvo(16, 36, "#ffd8a0", 400, 1300, 0.8), vineta=0.72, foco=(560, 800), t_foto=1.4)


def S017():
    """Desde dentro del granero: John sale solo hacia la fila de soldados."""
    u, dur = "S017", DUR["S017"]
    fx, fy, fw, fh = 176, 330, 672, 920
    fuera = _portico(fx, fy, fw, fh, u + "x")
    linea = ""
    for i, x in enumerate(range(fx + 20, fx + fw, 78)):
        linea += soldado(x, fy + fh - 190 - (i % 2) * 10, 0.42, "#4a1c34", espejo=x > 512, fase=i * 0.31)
    for i, x in enumerate(range(fx + 46, fx + fw, 116)):
        linea += soldado(x, fy + fh - 40 - (i % 2) * 18, 0.66, espejo=x > 512, fase=i * 0.19)
    fuera += f'<g>{linea}</g>'
    marco = tablones(u + "a", -160, -200, fx + 160, H + 400, "#2a1620", 110) \
        + tablones(u + "b", fx + fw, -200, W + 160 - fx - fw, H + 400, "#2a1620", 110) \
        + tablones(u + "c", fx, -200, fw, fy + 200, "#2a1620", 110, False) \
        + _r(fx, fy + fh, fw, 600, "#3a2020") + _p(f"M {fx} {fy + fh} L {fx + fw} {fy + fh} L {W + 100} 1700 L -100 1700 Z", "#b8643c", op=0.45) \
        + _r(fx, fy, fw, fh, "none", 14)
    hojas = ""
    for x, sent in ((fx - 130, 1), (fx + fw, -1)):
        hoja = _r(x, fy, 130, fh, "#4a2618", 10) + _p(f"M {x} {fy} L {x + 130} {fy + fh} M {x + 130} {fy} L {x} {fy + fh}",
                                                    borde=14, color="#6a3c28")
        hojas += mov(hoja, [0, 0.8], [f"{sent * 210} 0", "0 0"], dur, LLEGA)
    paso = POSES["caminar"].con(brazo_b=((14, 6), (12, 20)), mano_b="pistola", torso=2)
    quieto_j = POSES["decidido"].con(mano_b="pistola", brazo_b=((20, 4), (12, 14)), cabeza_baja=2)
    a = Actor(JOHN, paso, Vista(giro=172), "determinacion", borde="#ffc060", luz=1, parpadeos=(), penumbra=0.35,
              claves=[(0.45, {"pose": paso.espejo().con(mano_a="puno", mano_b="pistola")}), (0.9, {"pose": paso}),
                      (1.4, {"pose": quieto_j})])
    john = mov(sombra(512, 1330, 150, 0.5) + cuerpo(u + "j", dur, a, Encuadre(512, 1350, 0.86)),
               [0, 1.5], ["0 70", "0 -30"], dur, "0.3 0.2 0.5 1")
    tiros = ""
    for i, (x, t) in enumerate(((236, 1.95), (740, 2.05), (816, 2.15), (312, 2.25), (690, 2.35), (262, 2.45))):
        tiros += fogonazo(f"{u}t{i}", x, fy + fh - 196, (t,), dur, 40)
    return Plano(u, dur, capas(fuera, marco + hojas), actores=[(john, None)], delante=tiros,
                 atmosfera=atm.polvo(17, 30, "#ffd8a0", 400, 1300, 0.7) + destello(2.3, dur, "#fff0c0", 0.5)
                 + negro(2.55, dur - 0.1, dur), vineta=0.66, foco=(512, 850), t_foto=2.12)


def _rio(uid, hz=800):
    f_ = cielo(uid, hz, ("#5a78b0", "#b8a8b8", "#f4c890", "#ffe8b8"), (860, hz - 330))
    m = (montanas(hz - 20, 161, 280, "#7a6a90") + bosque(162, hz + 30, 170, "#3c5a48", 12)
         + _r(-160, hz + 20, W + 320, 220, "#5a92ac", 7))
    for i, y in enumerate((hz + 60, hz + 110, hz + 170)):
        m += (f'<g>{ciclo("translate", ["0 0", "40 0", "0 0"], 3.0, i * 0.7)}'
              + _p(f"M {60 + i * 90} {y} h 130 M {520 - i * 60} {y + 14} h 100 M {800 - i * 30} {y - 6} h 90", borde=6, color="#cfe8ee")
              + "</g>")
    m += _p(f"M -160 {hz + 240} Q 500 {hz + 190} 1200 {hz + 250} L 1200 1750 L -160 1750 Z", "#9a7448", 8)
    m += maleza(163, hz + 300, 14, "#5a6a30", 60)
    return f_, m


def S018():
    """Años después: Jack, ya adulto, encuentra a Ross pescando en el río."""
    u, dur = "S018", DUR["S018"]
    f_, m = _rio(u, 800)
    rb = POSES["de_pie"].con(brazo_a=((14, 40), (6, 86)), brazo_b=((14, 40), (6, 86)), mano_a="sujeta", mano_b="sujeta")
    ross = Actor(ROSS_VIEJO, rb, Vista(giro=44), "neutral", parpadeos=(), borde="#ffe0a0", luz=1,
                 claves=[(2.5, {}), (3.1, {"pose": rb.con(cabeza_giro=-70), "expresion": "sorpresa", "mirada": (-0.6, 0)})])
    er = Encuadre(758, 1070, 0.58)
    h = punto(ross, er, "mano_b")
    cana = _p(f"M {f(h[0] - 10)} {f(h[1])} Q {f(h[0] + 90)} {f(h[1] - 110)} {f(h[0] + 170)} {f(h[1] - 120)}", borde=9) \
        + _p(f"M {f(h[0] + 170)} {f(h[1] - 120)} V 990", borde=3, color="#f4f4f0")
    jb = POSES["de_pie"].con(cabeza_baja=14, cabeza_giro=4)
    a = Actor(JACK_ADULTO, jb, Vista(giro=18), "determinacion", mirada=(0, 0.4), borde="#ffe0a0", luz=1,
              parpadeos=(3.2,),
              claves=[(0.2, {}), (0.9, {"pose": jb.con(cabeza_baja=2, cabeza_giro=0), "mirada": (0, 0)}), (2.0, {}),
                      (2.6, {"pose": jb.con(cabeza_baja=6, cabeza_giro=40), "mirada": (0.8, 0.1)})])
    enc = encuadrar("medio", a.esqueleto(), x=390, ajuste=0.83, dy=300)
    entra = transforma("translate", [0, 0.7, dur], ["-150 14", "0 0", "26 -8"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), detras=sombra(770, 1060, 80) + cuerpo(u + "r", dur, ross, er) + cana,
                 actores=[(a, enc, entra)], atmosfera=atm.polvo(18, 26, "#fff0c0", 400, 1300, 0.6),
                 rotulos=[rotulo("JACK MARSTON", 300, 78, t=0.35)], vineta=0.55, foco=(400, 800), t_foto=2.9)


def S019():
    """El disparo en el río; las dos tumbas y Jack con el sombrero de su padre."""
    u, dur = "S019", DUR["S019"]
    t = 1.45
    f_, m = _rio(u, 760)
    jb = POSES["arma_baja"]
    apunta = POSES["apuntar"]
    j = Actor(JACK_ADULTO, jb, Vista(giro=62), "furia", borde="#ffc060", luz=1, parpadeos=(),
              claves=[(0.15, {}), (0.65, {"pose": apunta}), (0.82, {"pose": apunta.con(torso=-6)}), (1.1, {"pose": apunta})])
    rb = POSES["de_pie"].con(brazo_a=((40, 20), (80, 30)), mano_a="abierta", torso=-6)
    r = Actor(ROSS_VIEJO, rb, Vista(giro=-60), "miedo", borde="#ffc060", luz=-1, parpadeos=(),
              claves=[(0.5, {}), (1.0, {"pose": rb.con(torso=-16, cabeza_baja=10), "expresion": "sorpresa"})])
    ej, er = Encuadre(280, 1270, 0.82), Encuadre(766, 1250, 0.76)
    px, py = punto(Actor(JACK_ADULTO, apunta, Vista(giro=62)), ej, "mano_b")
    duelo = (f_ + m + sombra(280, 1270, 140) + sombra(766, 1250, 130) + cuerpo(u + "j", dur, j, ej)
             + cuerpo(u + "r", dur, r, er) + fogonazo(u + "f", px + 90, py - 24, (0.8,), dur, 80)
             + destello(0.82, dur, "#ffffff", 0.55) + bandada(19, 520, 520, dur, 9))

    cie = cielo(u + "t", 940, ("#35306a", "#9a4a70", "#f08458", "#ffd488"), (250, 800), "#e8908a", 100)
    colina = (montanas(960, 171, 340, "#7a4a80") + loma(1010, 172, 30, "#6a3c58")
              + _p("M -160 1250 Q 300 1050 620 1120 Q 900 1180 1200 1110 L 1200 1750 L -160 1750 Z", "#7a4a30", 9)
              + maleza(173, 1270, 16, "#5a3a28", 54)
              + tumba(586, 1150, "JOHN", 1.12) + tumba(808, 1186, "ABIGAIL", 1.08))
    pie = POSES["de_pie"].con(cabeza_baja=20, cabeza_giro=26)
    mira = POSES["de_pie"].con(cabeza_baja=4, cabeza_giro=-6, cabeza_ladeo=-6)
    k = Actor(JACK_ADULTO, pie, Vista(giro=22), "tristeza", mirada=(0.6, 0.5), borde="#ffd060", luz=-1,
              parpadeos=(t + 0.5, 4.2),
              claves=[(t + 0.9, {}), (t + 1.6, {"pose": mira, "expresion": "determinacion", "mirada": (0, 0)})])
    ek = Encuadre(292, 1400, 1.06)
    final = (cie + colina + bandada(174, 640, 480, dur, 6) + sombra(292, 1400, 200)
             + cuerpo(u + "k", dur, k, ek))
    final = mov(final, [0, t, dur], ["0 30", "0 30", "0 -14"], dur, "0.3 0.2 0.5 1")
    cambio = desde(t, final, dur, 0.35) + destello(t, dur, "#ffe0b0", 0.5)
    return Plano(u, dur, actores=[(duelo, None), (cambio, None)],
                 atmosfera=atm.polvo(20, 34, "#fff0c0", 300, 1300, 0.8),
                 rotulos=[rotulo("¿Y TÚ?", 330, 112, t=3.0)], vineta=0.58, foco=(480, 850), t_foto=4.4)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ============================================================= hojas reparto

HOJAS = ("john", "abigail", "jack", "ross", "dutch", "bill", "javier")


def hoja_personaje(nombre):
    fondo = _r(-160, -200, W + 320, H + 400, "#e9ebe4")

    def figura_(uid, p, pose, x, y, s, giro, expr):
        a = Actor(p, pose, Vista(giro=giro), expr, parpadeos=(), respira=False)
        return sombra(x, y, 165 * s, .18) + cuerpo(uid, 2.0, a, Encuadre(x, y, s))

    if nombre == "jack":
        con_libro = POSES["de_pie"].con(brazo_a=((16, 30), (-40, 92)), mano_a="sujeta")
        a = Actor(JACK, con_libro, Vista(giro=10))
        h = punto(a, Encuadre(314, 1280, 0.96), "mano_a")
        figs = (figura_("jk", JACK, con_libro, 314, 1280, 0.96, 10, "feliz") + libro(h[0] + 6, h[1] - 6, 1.0)
                + figura_("ja", JACK_ADULTO, POSES["de_pie"], 706, 1280, 1.06, -10, "determinacion"))
    else:
        p, pose, giro, expr = {
            "john": (JOHN, POSES["de_pie"], 12, "determinacion"),
            "abigail": (ABIGAIL, POSES["de_pie"].con(brazo_a=((10, 14), (-30, 40))), 12, SERENO),
            "ross": (ROSS, POSES["brazos_cruzados"], -10, "desprecio"),
            "dutch": (DUTCH, POSES["hablar"], -12, CANSADO),
            "bill": (BILL, POSES["decidido"].con(mano_b="pistola", brazo_b=((24, 6), (14, 20))), 12, "furia"),
            "javier": (JAVIER, POSES["arma_baja"], 16, "desprecio"),
        }[nombre]
        figs = figura_(nombre, p, pose, 512, 1280, 1.22, giro, expr)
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
