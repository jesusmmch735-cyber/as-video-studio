"""
«Red Dead Redemption 2: la historia de Arthur Morgan»: 20 planos verticales y
las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/arthur.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/arthur.py S003 dutch    # solo esos

Salida: data/ilustraciones/red_dead_redemption_2_la_historia_de_arthur/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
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
NOMBRE = "red_dead_redemption_2_la_historia_de_arthur"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-30" / NOMBRE / "planos.json"
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2) for p in json.loads(_TANDA.read_text("utf-8"))["planos"]}


# ================================================================== reparto

ARTHUR = Personaje("arthur", piel="#d9a178", pelo=("corto", "#6b4226"), ojos="#3f6f8c",
                   superior="camisa", color="#9dc0de", interior="#cdd9e2", pantalon="#57453a",
                   zapatos="#4a2c1a", mandibula="cuadrada", corpulencia=1.12, barba="corta",
                   accesorios=("sombrero_gris", "chaleco", "cinturon"))
ARTHUR_ENFERMO = ARTHUR.con(piel="#d9c0ae", accesorios=ARTHUR.accesorios + ("enfermo",))
ARTHUR_NINO = ARTHUR.con(pelo=("puntas", "#9a6a3a"), color="#b7a888", pantalon="#6a5a48",
                         barba="", corpulencia=0.82, mandibula="redonda", accesorios=("tirantes",))
DUTCH = Personaje("dutch", piel="#dcab87", pelo=("engominado", "#151018"), ojos="#2e1c12",
                  superior="camisa", color="#efe9da", interior="#f7f2e6", pantalon="#2c2833",
                  zapatos="#141016", mandibula="fina", corpulencia=1.06,
                  accesorios=("bigote_fino", "raya_pelo", "chaleco", "leontina", "cinturon"))
MICAH = Personaje("micah", piel="#e0aa8c", pelo=("melena", "#c2a45e"), ojos="#6a7a4a",
                  superior="abrigo", color="#6a4a34", interior="#a8503e", pantalon="#3a3436",
                  zapatos="#2a1c14", mandibula="fina", corpulencia=0.98, barba="sombra",
                  accesorios=("sombrero_blanco", "bigote_caido"))
JOHN = Personaje("john", piel="#d3a07c", pelo=("melena", "#171216"), ojos="#4a3a2a",
                 superior="camisa", color="#8a4a38", interior="#c9b596", pantalon="#343a4a",
                 zapatos="#2a1a12", mandibula="cuadrada", corpulencia=1.0, barba="sombra",
                 accesorios=("sombrero_negro", "cicatrices", "chaleco", "cinturon"))
ABIGAIL = Personaje("abigail", piel="#edc2a0", pelo=("melena", "#4a2c1c"), ojos="#4a6a5a",
                    superior="abrigo", color="#7a5a86", interior="#efe4cc", pantalon="#5a4266",
                    zapatos="#3a2418", mandibula="fina", corpulencia=0.84,
                    accesorios=("falda", "pestanas"))
JACK = Personaje("jack", piel="#efc6a6", pelo=("puntas", "#4a2c1a"), ojos="#3a2a1a", superior="camisa",
                 color="#c9a45a", interior="#efe4cc", pantalon="#4a4a5a", zapatos="#3a2418",
                 mandibula="redonda", corpulencia=0.82, accesorios=("tirantes",))
PINKERTON = Personaje("pinkerton", piel="#e3ad8c", pelo=("corto", "#3a2416"), ojos="#3a4a5a",
                      superior="traje", color="#33353f", interior="#efeade", corbata="#101014",
                      pantalon="#2a2b33", zapatos="#111014", mandibula="cuadrada", corpulencia=1.1,
                      accesorios=("bombin", "bigote"))
PINKERTON_B = PINKERTON.con(piel="#c48c68", pelo=("corto", "#17110d"), color="#4a3e34",
                            pantalon="#362e28", mandibula="redonda", corpulencia=1.18)
PINKERTON_C = PINKERTON.con(piel="#eec3a6", pelo=("corto", "#8a4a22"), color="#2e3848",
                            pantalon="#232b38", mandibula="fina", corpulencia=0.98)
DEUDOR = Personaje("deudor", piel="#d8cdb4", pelo=("raya", "#7a6650"), ojos="#6a7a7a", superior="camisa",
                   color="#a8a084", interior="#cfc8b0", pantalon="#6a5c48", zapatos="#3a2c1e",
                   mandibula="fina", corpulencia=0.86, barba="sombra", accesorios=("tirantes", "enfermo"))
MEDICO = Personaje("medico", piel="#e6b696", pelo=("calvo", "#b8b0a4"), ojos="#4a5a6a", superior="traje",
                   color="#e9e6da", interior="#f7f4ea", corbata="#3a3440", pantalon="#4a4048",
                   zapatos="#2a1c14", mandibula="redonda", corpulencia=1.06,
                   accesorios=("gafas", "laterales", "bigote"))
# los amigos que se quedan atrás: sin nombre en pantalla
AMIGO_A = Personaje("amigoA", piel="#dcae90", pelo=("raya", "#c8c2b6"), superior="camisa", color="#7a7056",
                    interior="#d8d0ba", pantalon="#4a4036", mandibula="fina", corpulencia=0.96,
                    accesorios=("chaleco", "bigote_gris"))
AMIGO_B = Personaje("amigoB", piel="#8a5a3c", pelo=("rapado", "#17110d"), superior="camisa", color="#5a7a64",
                    interior="#d8d0ba", pantalon="#38342e", corpulencia=1.0,
                    accesorios=("sombrero_cuero", "tirantes"))
AMIGO_C = Personaje("amigoC", piel="#efc4a4", pelo=("melena", "#a05a2a"), superior="abrigo", color="#5a7090",
                    interior="#e8e0cc", pantalon="#46546a", mandibula="fina", corpulencia=0.84,
                    accesorios=("falda", "pestanas"))


# ---------------------------------------------------------------- expresiones

CERRADOS = Expresion(ceja_int=-4, parpado=1.0, parpado_inf=0.36, boca_ancho=22, comisura_a=2, comisura_b=2)
SERENO = Expresion(ceja_int=-9, ceja_ext=-2, ceja_arco=8, parpado=0.36, parpado_inf=0.28,
                   boca_ancho=30, comisura_a=-8, comisura_b=-8, boca_abajo=3)
PAZ = replace(SERENO, parpado=1.0, parpado_inf=0.36)
CANSADO = Expresion(ceja_int=-12, ceja_ext=8, ceja_arco=3, parpado=0.46, parpado_ang=-0.25,
                    boca_ancho=25, comisura_a=8, comisura_b=8, boca_abajo=2)
RATA = Expresion(ceja_int=5, ceja_ext=-15, ceja_arco=9, parpado=0.48, parpado_ang=0.08, parpado_inf=0.34,
                 pupila=0.7, boca_ancho=42, comisura_a=-7, comisura_b=-23, boca_arriba=1,
                 boca_abajo=17, dientes=1, apretados=0.6, surcos=0.7)
CARISMA = Expresion(ceja_int=-2, ceja_ext=-14, ceja_arco=12, parpado=0.22, parpado_inf=0.2,
                    boca_ancho=34, comisura_a=-10, comisura_b=-12, boca_arriba=-4, boca_abajo=22, dientes=1)
TOS = Expresion(ceja_int=-8, ceja_ext=10, parpado=0.95, parpado_inf=0.5, boca_ancho=22, boca_arriba=-14,
                boca_abajo=26, ceno=1, surcos=1, frente=0.4)


# ============================================================= ropa y rasgos
# La librería no trae sombreros, chaleco, bigotes, falda ni revólver: se pintan
# encima de lo suyo, solo en este proceso. Cada forma existe en todas las poses
# (lo oculto va con opacidad 0) para que SMIL pueda interpolar.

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


_CHALECOS = {"arthur": "#4a3428", "dutch": "#8c2634", "john": "#2e2a2c", "amigoA": "#4a5a52"}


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


rig._torso, rig.figura = _torso, _figura
cara._accesorios, cara._barba = _accesorios, _barba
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


def boca_de(actor, enc):
    """Dónde cae la boca de un actor en el lienzo."""
    esq = actor.esqueleto()
    cx, cy, ce, _ = esq.proy(esq.cabeza3)
    psi = math.radians(actor.vista.giro + actor.pose.cabeza_giro)
    return enc.punto((cx + 86 * math.sin(psi) * ce, cy + 62 * ce))


def tos(x, y, dx, dy, tiempos, dur, semilla=3, color="#eef2dc", r=16):
    """Nubecillas que salen de la boca en cada golpe de tos (sin sangre)."""
    rnd = random.Random(semilla)
    out = ""
    for t in tiempos:
        for i in range(7):
            tx, ty = dx * rnd.uniform(.5, 1.1), dy + rnd.uniform(-70, 70)
            rr = rnd.uniform(r * .5, r * 1.4)
            a, b = t + i * 0.02, t + 0.6 + i * 0.03
            out += (f'<g opacity="0">{anima("opacity", [0, a, a + 0.08, b], [0, 0, 0.85, 0], dur)}'
                    f'<g>{transforma("translate", [0, a, b], ["0 0", "0 0", f"{f(tx)} {f(ty)}"], dur, LLEGA)}'
                    f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rr)}" fill="{color}" stroke="#8a8a70" stroke-width="3"/></g></g>')
    return out


def panuelo(x, y, s=1.0, giro=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">'
            + _p("M -74 -46 Q -20 -70 30 -54 Q 74 -48 66 -2 Q 82 40 40 52 L 18 96 L -4 52 Q -50 62 -66 24 Q -90 -6 -74 -46 Z",
                 "#f4efe2", 7)
            + _p("M -40 -30 Q -10 -4 -20 30 M 14 -40 Q 30 -6 20 30", borde=5, color="#b9b0a0") + "</g>")


def revolver_en_mano(x, y, ang, s=1.0, voltear=False):
    sy = -s if voltear else s
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({ang}) scale({f(s)} {f(sy)})">'
            + _p("M -10 -6 L 14 -4 L 4 46 L -26 42 Z", "#8a5230", 6) + _r(26, -26, 96, 20, "#8d93a6", 6, 3)
            + _p("M -14 -24 L 40 -28 L 42 4 L -10 6 Z", "#5a6076", 6) + _r(6, -24, 32, 26, "#a9aebd", 5, 7) + "</g>")


def bolsa(x, y, s=1.0, signo=True):
    d = ("M -26 -62 Q -10 -46 0 -46 Q 10 -46 26 -62 L 34 -40 Q 92 0 82 54 Q 74 86 0 88 Q -74 86 -82 54 "
         "Q -92 0 -34 -40 Z")
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">' + _p(d, "#b98d55", 8)
            + _p("M -36 -40 Q 0 -26 36 -40", borde=12, color="#6a3a22")
            + (_t(0, 46, "$", 76, "#3a5a2a") if signo else "") + "</g>")


def billete_volando(x, y, giro, t, dx, dy, dur):
    b = (_r(-44, -22, 88, 44, "#a9c486", 5, 5) + _c(0, 0, 13, "#d8e6b8", 3)
         + _t(0, 8, "$", 22, "#3a5a2a"))
    return (f'<g transform="translate({f(x)} {f(y)})"><g>'
            f'{transforma("translate", [0, t, dur], ["0 0", "0 0", f"{dx} {dy}"], dur, "0.3 0.3 0.6 1")}<g>'
            f'{ciclo("rotate", [str(giro - 24), str(giro + 24), str(giro - 24)], 0.9, x % 7 / 7)}{b}</g></g></g>')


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
           periodo=0.56, fase=0.0, detras=False, borde=6, quieto_=False):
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
        j += _c(30, -310, 4.5, TINTA) + _p("M 0 -296 Q 14 -268 40 -288 L 44 -298 Q 26 -292 0 -296 Z", "#6b4226", 4)
    out += f"<g>{bote}{encima}{j}</g>"
    volteo = f"scale({f(-s if detras else s)} {f(s)})"
    return f'<g transform="translate({f(x)} {f(y)}) {volteo}">{out}</g>'


def hoguera(uid, x, y, s=1.0):
    llamas = ""
    for d, c, p in (("M -60 0 C -70 -60 -30 -80 -28 -140 C 0 -100 4 -120 14 -180 C 34 -110 76 -80 60 0 Z", "#d8481e", .55),
                    ("M -38 0 C -44 -40 -14 -54 -10 -96 C 8 -66 18 -76 24 -108 C 34 -70 48 -50 38 0 Z", "#f29a2a", .42),
                    ("M -20 0 C -22 -24 -4 -32 0 -58 C 10 -34 24 -26 20 0 Z", "#ffdf6a", .34)):
        llamas += f'<g>{ciclo("scale", ["1 1", "0.9 1.16", "1.06 0.9", "1 1"], p)}{_p(d, c, 5 if c == "#d8481e" else 0)}</g>'
    lenos = _p("M -80 16 L 70 -18", borde=34) + _p("M -80 16 L 70 -18", borde=22, color="#6a4028") \
        + _p("M 80 16 L -70 -18", borde=34) + _p("M 80 16 L -70 -18", borde=22, color="#7a4a2c")
    chispas = ""
    rnd = random.Random(int(x))
    for i in range(14):
        per = rnd.uniform(1.0, 2.0)
        comun = f'dur="{per:.2f}s" begin="{-rnd.uniform(0, per):.2f}s" repeatCount="indefinite"'
        cx = rnd.uniform(-40, 40)
        chispas += (f'<circle cx="{f(cx)}" cy="-60" r="{rnd.uniform(3, 6):.1f}" fill="#ffd27a">'
                    f'<animate attributeName="cy" {comun} values="-60;{rnd.uniform(-420, -240):.0f}"/>'
                    f'<animate attributeName="cx" {comun} values="{f(cx)};{f(cx + rnd.uniform(-90, 90))}"/>'
                    f'<animate attributeName="opacity" {comun} values="1;0"/></circle>')
    return (atm.brillo(uid, x, y - 60 * s, 380 * s, 300 * s, "#ff9a3a", 0.7)
            + f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{lenos}{llamas}{chispas}</g>')


def tienda(x, base, w, h, color):
    return (_p(f"M {x - w / 2} {base} L {x} {base - h} L {x + w / 2} {base} Z", color, 8)
            + _p(f"M {x} {base - h * .8} L {x - w * .15} {base} L {x + w * .15} {base} Z", oscuro(color, .55), 6)
            + _p(f"M {x} {base - h} L {x} {base - h - 40}", borde=10, color="#4a3020"))


def campamento(uid, hz=880):
    """Campamento de noche entre pinos."""
    rnd = random.Random(11)
    fondo = [_lienzo(uid, "#141233", "#2d2552", "#6a3f62")]
    for _ in range(50):
        fondo.append(f'<circle cx="{rnd.uniform(0, W):.0f}" cy="{rnd.uniform(0, hz - 260):.0f}" r="{rnd.uniform(1, 2.8):.1f}" fill="#fff0d0">'
                     f'<animate attributeName="opacity" dur="{rnd.uniform(1.4, 3):.1f}s" repeatCount="indefinite" values="0.9;0.2;0.9"/></circle>')
    fondo.append(_c(830, 330, 54, "#f4ead0") + _c(850, 316, 48, "#241e48", op=0.92))
    medio = (montanas(hz - 60, 5, 330, "#3a3262", "#a9a0c8") + bosque(3, hz, 300, "#1e2238", 13)
             + _r(-160, hz - 6, W + 320, 800, "#3b2a30", 7)
             + tienda(130, hz + 40, 330, 250, "#a98a64") + tienda(920, hz + 70, 300, 230, "#8a7458"))
    return "".join(fondo), medio


def atardecer(uid, hz=860, sol=(760, -210), semilla=4, pradera=True):
    """Cielo cálido, montañas nevadas y pradera."""
    fondo = cielo(uid, hz, ("#4a3468", "#b5516a", "#ee8a54", "#ffd58a"), (sol[0], hz + sol[1]))
    medio = (montanas(hz - 30, semilla, 360, "#7a4a70") + loma(hz + 10, semilla + 1, 60, "#8a4a4a")
             + bosque(semilla + 2, hz + 20, 120, "#4a2c3c", 7, -80, 340))
    if pradera:
        medio += loma(hz + 90, semilla + 3, 40, "#b9743c") + loma(hz + 260, semilla + 5, 30, "#8c5530")
    return fondo, medio


def fachada(x, base, w, h, color, rotulo_="", puerta=True):
    """Casa de madera del Oeste con falsa fachada."""
    top = base - h
    out = _p(f"M {x} {base} V {top + 40} H {x + w * .2} V {top} H {x + w * .8} V {top + 40} H {x + w} V {base} Z", color, 8)
    for y in range(int(top + 70), int(base), 34):
        out += _p(f"M {x + 6} {y} H {x + w - 6}", borde=4, color=oscuro(color, .28))
    if rotulo_:
        out += _r(x + w * .12, top + 56, w * .76, 76, "#e8d2a0", 7, 6) + _t(x + w / 2, top + 112, rotulo_, 54, "#5a2a1c")
    out += _r(x - 20, base - h * .44, w + 40, 34, oscuro(color, .3), 7, 4)
    for px in (x - 6, x + w - 14):
        out += _r(px, base - h * .44 + 30, 22, h * .44 - 30, oscuro(color, .2), 6)
    if puerta:
        out += _r(x + w * .38, base - h * .3, w * .24, h * .3, "#2c1a18", 7)
    for wx in (x + w * .1, x + w * .7):
        out += _r(wx, base - h * .3, w * .2, h * .16, "#ffc466", 7, 4) + _p(f"M {wx + w * .1} {base - h * .3} v {h * .16}", borde=5)
    return out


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


# =================================================================== planos

def S001():
    """Gancho: primer plano de Arthur; detrás, los suyos le dan la espalda y se van."""
    u, dur = "S001", DUR["S001"]
    f_, m = atardecer(u, 900, sol=(800, -300))
    andar = POSES["caminar"].con(torso=4)
    idos = ""
    for i, (p, x, s, t) in enumerate(((DUTCH, 690, 0.8, 0.0), (MICAH, 868, 0.74, 0.14))):
        a = quieto(p, andar, 180, parpadeos=(), penumbra=0.4, borde="#ffb060", luz=1, fase=t,
                   claves=[(0.45, {"pose": andar.espejo()}), (0.9, {"pose": andar}), (1.35, {"pose": andar.espejo()}),
                           (1.8, {"pose": andar}), (2.25, {"pose": andar.espejo()}), (2.7, {"pose": andar})])
        fig = sombra(x, 1190, 120 * s) + cuerpo(f"{u}i{i}", dur, a, Encuadre(x, 1190, s))
        idos += mov(fig, [0, dur], ["0 0", f"{22 + i * 16} -58"], dur, "0.2 0.2 0.6 1")
    base = POSES["de_pie"].con(cabeza_baja=22, cabeza_ladeo=-3)
    arriba = base.con(cabeza_baja=6, cabeza_ladeo=2)
    a = Actor(ARTHUR, base, Vista(giro=-14), CERRADOS, borde="#ffc060", luz=1, parpadeos=(2.3,),
              claves=[(0.12, {}), (0.55, {"pose": arriba, "expresion": "tristeza", "mirada": (0.1, 0.0)}),
                      (1.6, {}), (2.1, {"pose": arriba.con(cabeza_giro=22), "mirada": (0.8, 0.0),
                                       "expresion": "determinacion"}), (2.8, {})])
    enc = encuadrar("primer", a.esqueleto(), x=336, ajuste=0.74, dy=330)
    zoom = transforma("translate", [0, 0.6, dur], ["0 26", "0 0", "0 -18"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), detras=idos, actores=[(a, enc, zoom)],
                 atmosfera=atm.polvo(1, 40, "#ffd9a0", 300, 1300, 0.8),
                 rotulos=[rotulo("ARTHUR MORGAN", 290, 76, t=0.55)], vineta=0.66, foco=(380, 760), t_foto=1.4)


def S002():
    """1899: la banda cruza la pradera a caballo bajo las montañas."""
    u, dur = "S002", DUR["S002"]
    hz = 800
    f_ = cielo(u, hz, ("#3f3a72", "#c25a62", "#f49a58", "#ffdf96"), (300, hz - 250))
    m = (montanas(hz, 8, 470, "#6e4672") + loma(hz + 30, 3, 70, "#8c4c4c") + bosque(9, hz + 40, 130, "#4a2a3e", 8, 560, 1100)
         + loma(hz + 120, 4, 26, "#c0803e") + bandada(2, 600, 420, dur) + maleza(3, 1010, 16, "#8a5228", 44))
    banda = ""
    for i, (x, y, s, fase) in enumerate(((700, 990, 0.62, 0.0), (486, 1040, 0.78, 0.17), (232, 1110, 0.96, 0.34))):
        banda += sombra(x, y, 150 * s, .3) + polvareda(i, x - 90 * s, y - 8) + jinete(x, y, s, fase=fase)
    mover = transforma("translate", [0, dur], ["-120 6", "110 -4"], dur, "0.3 0.2 0.7 0.8")
    return Plano(u, dur, capas(f_, m, maleza(5, 1500, 14, "#3a1c22", 190)), actores=[(banda, None)], mover=mover,
                 atmosfera=atm.polvo(2, 30, "#ffe0a8", 500, 1300, 0.7), vineta=0.55, foco=(512, 900), t_foto=1.5)


def S003():
    """Dutch huye del banco con el botín mientras le disparan."""
    u, dur = "S003", DUR["S003"]
    hz = 960
    f_ = cielo(u, hz, ("#6a4a70", "#d87a58", "#f6b868", "#ffe2a0"), (170, 420))
    m = (montanas(hz - 80, 12, 300, "#9a6272") + _r(-160, hz - 40, W + 320, 800, "#c8955a", 7)
         + fachada(40, hz, 290, 500, "#8a5a44") + fachada(590, hz, 420, 640, "#a2664a", "BANCO")
         + fachada(354, hz - 40, 190, 320, "#7a6450"))
    for y in (1090, 1240, 1420):
        m += _p(f"M -100 {y} Q 300 {y - 26} 700 {y} T 1200 {y - 10}", borde=10, color="#a8743f", op=0.8)
    tiros = (fogonazo(u + "f", 812, 790, (0.25, 1.1, 2.1), dur, 62) + fogonazo(u + "g", 950, 700, (0.7, 1.65, 2.6), dur, 46))
    base = POSES["correr"].con(brazo_a=((22, 40), (16, 96)), mano_a="puno", brazo_b=((42, -14), (60, 40)),
                               mano_b="sujeta", cabeza_giro=4)
    otro = base.con(pierna_a=base.pierna_b, pierna_b=base.pierna_a)
    atras = base.con(cabeza_giro=62)
    a = Actor(DUTCH, base, Vista(giro=-42), "miedo", borde="#ffb060", luz=1, parpadeos=(1.9,),
              claves=[(0.3, {"pose": otro}), (0.6, {"pose": base}), (0.9, {"pose": otro}),
                      (1.3, {"pose": atras, "expresion": "furia", "mirada": (0.8, 0)}),
                      (1.7, {"pose": otro.con(cabeza_giro=62)}), (2.1, {"pose": atras}),
                      (2.5, {"pose": otro, "expresion": "miedo", "mirada": (-0.3, 0)}), (2.9, {"pose": base}),
                      (3.3, {"pose": otro})])
    enc = encuadrar("americano", a.esqueleto(), x=478, ajuste=0.93, dy=130)
    mano = enc.punto(a.esqueleto().marca("mano_b"))
    botin = bolsa(mano[0] + 6, mano[1] + 62, 1.05)
    billetes = "".join(billete_volando(mano[0] + 30, mano[1] - 10, g, t, dx, dy, dur) for g, t, dx, dy in
                       ((10, 0.05, 250, -150), (-30, 0.35, 190, 60), (40, 0.7, 330, -20), (-12, 1.2, 160, -260),
                        (22, 1.7, 280, 170), (-40, 2.3, 220, -90)))
    entra = transforma("translate", [0, 0.6, dur], ["130 0", "0 0", "-60 8"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), detras=tiros + sombra(470, 1420, 250), actores=[(a, enc, entra)],
                 delante=mov(botin + billetes, [0, 0.6, dur], ["130 0", "0 0", "-60 8"], dur, LLEGA),
                 atmosfera=polvareda(7, 620, 1340, 14, "#e6bc84", 260) + atm.polvo(3, 26, "#ffe0a8", 500, 1300),
                 rotulos=[rotulo("DUTCH", 310, 96, caja="#d8404a", t=0.35)], vineta=0.6, foco=(470, 800), t_foto=1.0)


def S004():
    """Arthur, su pistolero; recuerdo: Dutch tiende la mano a un niño."""
    u, dur = "S004", DUR["S004"]
    f_, m = atardecer(u, 1080, sol=(250, -260), semilla=14, pradera=False)
    m += loma(1190, 6, 30, "#7a4530")
    base = POSES["decidido"].con(mano_b="pistola", brazo_b=((20, 6), (10, 20)), cabeza_baja=2)
    saca = base.con(brazo_b=((30, 26), (26, 150)), cabeza_baja=10, cabeza_giro=-6)
    a = Actor(ARTHUR, base, Vista(giro=20), "neutral", borde="#ffc060", luz=-1, parpadeos=(1.4,),
              claves=[(0.15, {}), (0.8, {"pose": saca, "expresion": "determinacion"}), (1.8, {})])
    enc = encuadrar("contrapicado", a.esqueleto(), x=470, ajuste=0.9, dy=90)
    ahora = sombra(470, 1500, 260) + cuerpo(u + "h", dur, a, enc)

    # el recuerdo, en sepia, entra cuando la voz llega a «lo recogió»
    t = 2.05
    fondo = (cielo(u + "r", 880, ("#5a3a2a", "#a86a40", "#dca566", "#f4d9a0"), (520, 560), "#e8c090")
             + montanas(860, 21, 300, "#8a5c42", "#ecd8b4") + fachada(-90, 900, 290, 430, "#7a5038")
             + fachada(830, 900, 290, 380, "#6a4430") + _r(-160, 880, W + 320, 900, "#a87848", 7)
             + maleza(8, 940, 12, "#6a4a28", 40) + _r(20, 1020, 150, 120, "#6a452c", 8, 8)
             + _p("M 20 1060 h 150 M 20 1100 h 150", borde=6))
    pd = POSES["de_pie"].con(torso=16, cabeza_baja=14, brazo_b=((6, 10), (8, 20)))
    tiende = pd.con(brazo_b=((30, 46), (58, 60)), mano_b="abierta", cabeza_ladeo=8)
    d = Actor(DUTCH, pd, Vista(giro=36), CARISMA, parpadeos=(3.4,), luz=1, borde="#ffd890",
              claves=[(t + 0.1, {}), (t + 0.9, {"pose": tiende})])
    nb = POSES["de_pie"].con(cabeza_baja=14, cabeza_giro=0, brazo_a=((8, 10), (-20, 40)))
    alza = nb.con(cabeza_baja=-10, brazo_a=((20, 50), (30, 80)), mano_a="abierta")
    n = Actor(ARTHUR_NINO, nb, Vista(giro=-40), "miedo", mirada=(0, 0.6), parpadeos=(3.0,), luz=1,
              claves=[(t + 0.8, {}), (t + 1.6, {"pose": alza, "expresion": "sorpresa", "mirada": (-0.4, -0.7)})])
    antes = (fondo + sombra(360, 1300, 200) + cuerpo(u + "d", dur, d, Encuadre(360, 1300, 1.18))
             + sombra(700, 1300, 120) + cuerpo(u + "n", dur, n, Encuadre(700, 1300, 0.86)))
    sepia = _r(-160, -200, W + 320, H + 400, "#7a4a18", op=0.2)
    marco = _r(20, -20, W - 40, H + 40, "none", 0) + (
        f'<rect x="104" y="200" width="816" height="1190" rx="36" fill="none" stroke="#f4e2b8" '
        f'stroke-width="12" opacity="0.75"/>')
    recuerdo = desde(t, antes + sepia + marco + destello(t, dur, "#ffe8b0", 0.8), dur, 0.18)
    return Plano(u, dur, capas(f_, m), actores=[(ahora, None), (recuerdo, None)],
                 atmosfera=atm.polvo(4, 34, "#ffe0a8", 300, 1300), vineta=0.66, foco=(512, 800), t_foto=3.7)


def S005():
    """Dutch, de noche junto al fuego, promete un último golpe."""
    u, dur = "S005", DUR["S005"]
    f_, m = campamento(u, 920)
    base = POSES["de_pie"].con(brazo_b=((30, 26), (50, 70)), mano_b="abierta", brazo_a=((20, 10), (-10, 50)),
                               mano_a="abierta", cabeza_baja=4)
    alza = base.con(brazo_b=((50, 30), (112, 40)), brazo_a=((50, 30), (112, 40)), cabeza_baja=-2, cabeza_ladeo=-6)
    a = Actor(DUTCH, base, Vista(giro=-10), "neutral", borde="#ff9a40", luz=1, parpadeos=(1.7,),
              claves=[(0.1, {}), (0.75, {"pose": alza, "expresion": CARISMA}), (1.4, {}),
                      (1.8, {"pose": alza.con(cabeza_giro=-14, cabeza_ladeo=4), "mirada": (-0.4, 0)})])
    enc = encuadrar("contrapicado", a.esqueleto(), x=450, ajuste=0.84, dy=140)
    oyentes = ""
    for i, (p, x, s) in enumerate(((JOHN, 120, 0.95), (AMIGO_A, 930, 0.9))):
        o = quieto(p, POSES["de_pie"], 160 if i == 0 else 200, penumbra=0.6, parpadeos=(), fase=i)
        oyentes += cuerpo(f"{u}o{i}", dur, o, Encuadre(x, 1800, s * 1.15))
    return Plano(u, dur, capas(f_, m), actores=[(a, enc)], delante=oyentes + hoguera(u + "h", 776, 1370, 1.0),
                 atmosfera=_r(0, 0, W, H, "#ff7a2a", op=0.07), vineta=0.7, foco=(450, 760), t_foto=1.3)


def S006():
    """La vida prometida: Arthur a caballo mira un valle libre, con su rancho."""
    u, dur = "S006", DUR["S006"]
    hz = 780
    f_ = cielo(u, hz, ("#5a86c0", "#a8c4d8", "#ffd8a0", "#ffedb8"), (512, hz - 190), "#fff0d8", 96)
    for i, a in enumerate(range(-80, 90, 22)):
        ra = math.radians(a)
        f_ += _p(f"M 512 {hz - 190} L {f(512 + 900 * math.sin(ra - .05))} {f(hz - 190 - 900 * math.cos(ra - .05))} "
                 f"L {f(512 + 900 * math.sin(ra + .05))} {f(hz - 190 - 900 * math.cos(ra + .05))} Z", "#fff6cc", op=0.16)
    m = (montanas(hz, 31, 320, "#7a86b0") + loma(hz + 40, 7, 60, "#6e9a58") + loma(hz + 140, 9, 60, "#8aa850")
         + _p(f"M 560 {hz + 40} C 640 {hz + 110} 360 {hz + 180} 470 {hz + 250} C 560 {hz + 310} 440 {hz + 380} 380 {hz + 440} "
              f"L 640 {hz + 440} C 620 {hz + 360} 700 {hz + 300} 600 {hz + 240} C 520 {hz + 180} 720 {hz + 120} 578 {hz + 40} Z",
              "#7cc4dc", 6)
         + bosque(12, hz + 100, 110, "#3f6a44", 6, -60, 260) + bosque(13, hz + 120, 130, "#3f6a44", 5, 820, 1100))
    # el rancho
    m += (_r(690, hz + 96, 150, 96, "#b9764a", 7) + _p(f"M 672 {hz + 100} L 765 {hz + 30} L 858 {hz + 100} Z", "#8a3a30", 7)
          + _r(744, hz + 132, 40, 60, "#4a2a1c", 5) + _r(808, hz + 50, 22, 40, "#7a5a48", 5)
          + atm.humo(u, 819, hz + 46, "#fff6ea", 5, 220, 2.6, 0.6))
    for x in range(620, 940, 46):
        m += _p(f"M {x} {hz + 232} v -42", borde=9, color="#5a3a24")
    m += _p(f"M 616 {hz + 204} H 934", borde=7, color="#5a3a24") + bandada(6, 360, 470, dur, 8, "#3a3a5a")
    risco = _p(f"M -160 1290 C 80 1190 300 1170 480 1200 C 560 1214 600 1270 660 1340 C 720 1430 800 1500 900 {H + 200} L -160 {H + 200} Z",
               "#5a3426", 8)
    yo = (sombra(300, 1196, 190) + jinete(290, 1204, 1.28, pelaje="#8a4c2a", ropa="#9dc0de", sombrero="#8b8a8c",
                                          piel="#d9a178", quieto_=True, borde=6))
    sube = transforma("translate", [0, 0.8, dur], ["0 34", "0 0", "14 -6"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m, risco + maleza(15, 1250, 9, "#8a6a30", 60, -40, 520)),
                 actores=[(f"<g>{sube}{risco}{yo}</g>", None)],
                 atmosfera=atm.polvo(6, 30, "#fff0b8", 400, 1300), vineta=0.45, foco=(600, 820), t_foto=2.0)


def _cartel(uid, x, y, giro, cifra, t, dur, p=DUTCH):
    """Cartel de busca y captura que se clava de un golpe en `t`."""
    cara_ = escribir([cara.cabeza(p, 0.1, "desprecio", (0, 0), f"{uid}c", 7, -1)])
    cid = f"{uid}marco"
    d = "M -190 -250 L -120 -258 L 40 -246 L 188 -256 L 196 -60 L 184 120 L 194 262 L 30 250 L -90 264 L -192 252 L -184 40 Z"
    g = (_p(d, "#ead7a8", 9) + _t(0, -176, "SE BUSCA", 62, "#4a2014")
         + f'<clipPath id="{cid}"><rect x="-120" y="-152" width="240" height="262"/></clipPath>'
         + _r(-120, -152, 240, 262, "#c9a86e", 7)
         + f'<g clip-path="url(#{cid})">' + _e(0, 122, 108, 66, "#5a3a2a", 6)
         + f'<g transform="translate(0 28) scale(0.6)">{cara_}</g></g>'
         + _t(0, 196, cifra, 76, "#8c1f1a") + _c(0, -232, 13, "#9aa0b0", 5))
    return (f'<g transform="translate({x} {y}) rotate({giro})"><g opacity="0">'
            f'{anima("opacity", [0, t, t + 0.08], [0, 0, 1], dur)}<g>'
            f'{transforma("scale", [0, t, t + 0.22, t + 0.34], [1.7, 1.7, 0.95, 1], dur, LLEGA)}{g}</g></g></g>')


def S007():
    """Cada golpe, peor: la recompensa sube cartel a cartel y cae una sombra con bombín."""
    u, dur = "S007", DUR["S007"]
    pared = tablones(u, -160, -200, W + 320, H + 400, "#8a5432", 160)
    carteles = (_cartel(u + "1", 300, 480, -7, "$500", 0.05, dur) + _cartel(u + "2", 724, 540, 6, "$1.000", 0.5, dur)
                + _cartel(u + "3", 420, 1010, -3, "$5.000", 1.0, dur))
    sombra_ = ("M 690 1700 L 700 1150 Q 640 1120 650 1030 Q 560 1030 556 990 Q 600 966 660 962 C 654 830 912 830 906 962 "
               "Q 968 966 1012 990 Q 1008 1030 918 1030 Q 930 1120 870 1150 Q 1050 1190 1140 1330 L 1180 1700 Z")
    som = (f'<g opacity="0.88">{transforma("translate", [0, 1.35, 2.3], ["520 260", "520 260", "-60 20"], dur, LLEGA)}'
           f'{_p(sombra_, "#1c0a14")}</g>')
    tiemblo = transforma("translate", [0, 0.27, 0.34, 0.72, 0.79, 1.22, 1.29, 1.4],
                         ["0 0", "0 0", "0 16", "0 0", "0 -14", "0 0", "0 18", "0 0"], dur)
    return Plano(u, dur, capas(pared), actores=[(f"<g>{tiemblo}{carteles}</g>", None)],
                 delante=som, atmosfera=atm.polvo(8, 24, "#ffd9a0", 300, 1300, 0.6), vineta=0.75,
                 foco=(500, 800), t_foto=2.4)


def S008():
    """Los Pinkerton avanzan en bloque, vistos desde abajo."""
    u, dur = "S008", DUR["S008"]
    f_ = cielo(u, 1100, ("#2a1438", "#7a2a44", "#d85a3a", "#ffae5a"), (512, 690), "#5a1e3a", 130, "#ffcf7a")
    m = (montanas(1080, 41, 300, "#4a1e40", "#c98a90") + bosque(42, 1110, 200, "#2a1030", 15)
         + _r(-160, 1100, W + 320, 700, "#6a3428", 8))
    actores = []
    for i, (p, x, y, s, g) in enumerate(((PINKERTON_B, 214, 1400, 1.0, 22), (PINKERTON_C, 830, 1390, 1.0, -22))):
        paso = POSES["caminar"].con(cabeza_baja=8, torso=3)
        a = Actor(p, paso, Vista(giro=g, picado=-12), "desprecio", borde="#ff8a50", luz=1 if x > 500 else -1,
                  parpadeos=(), fase=i,
                  claves=[(0.55, {"pose": paso.espejo()}), (1.1, {"pose": paso}), (1.65, {"pose": paso.espejo()}),
                          (2.2, {"pose": paso}), (2.75, {"pose": paso.espejo()})])
        actores.append((a, Encuadre(x, y, s), transforma("translate", [0, dur], ["0 -20", "0 36"], dur)))
    base = POSES["caminar"].con(brazo_b=((12, 10), (10, 24)), mano_b="pistola", cabeza_baja=12, torso=2)
    para = POSES["decidido"].con(mano_b="pistola", brazo_b=((20, 22), (14, 46)), cabeza_baja=8)
    jefe = Actor(PINKERTON, base, Vista(giro=-8, picado=-12), "desprecio", borde="#ff8a50", luz=1, parpadeos=(1.9,),
                 claves=[(0.4, {"pose": base.espejo().con(mano_a="puno", mano_b="pistola")}), (0.8, {"pose": base}),
                         (1.45, {"pose": para, "expresion": "determinacion"})])
    enc = encuadrar("contrapicado", jefe.esqueleto(), x=512, ajuste=0.8, dy=260)
    actores.append((jefe, enc, transforma("translate", [0, 0.9, dur], ["0 -46", "0 0", "0 14"], dur, LLEGA)))
    return Plano(u, dur, capas(f_, m), actores=actores,
                 atmosfera=polvareda(3, 250, 1420, 10, "#c8745a", -200) + polvareda(4, 780, 1420, 10, "#c8745a", 200)
                 + atm.polvo(9, 24, "#ffb070", 500, 1300),
                 rotulos=[rotulo("PINKERTON", 290, 90, color="#ffffff", caja="#2b2a33", t=0.3)],
                 vineta=0.66, foco=(512, 760), t_foto=1.9)


def S009():
    """Cobrando una deuda, un hombre enfermo le tose en la cara."""
    u, dur = "S009", DUR["S009"]
    hz = 930
    f_ = cielo(u, hz, ("#7a86a8", "#c8a89a", "#f0cc90", "#f8e2b0"), (860, 440), "#f4e0cc", 70)
    m = (montanas(hz - 30, 51, 260, "#9a8292") + loma(hz + 20, 52, 40, "#b08a50") + _r(-160, hz + 20, W + 320, 800, "#a87a48", 7)
         + tablones(u, 690, 330, 400, 640, "#8a6a4c", 80) + _p("M 660 340 L 890 210 L 1120 340 Z", "#6a4438", 8)
         + _r(770, 540, 160, 420, "#3a2418", 8) + _r(50, 800, 16, 190, "#6a4a30", 6) + _r(190, 780, 16, 210, "#6a4a30", 6)
         + _p("M -40 830 L 330 812 M -40 890 L 330 876", borde=16, color="#7a5636") + maleza(53, 1020, 14, "#7a6030", 46))
    golpes = (0.9, 1.7, 2.6)
    # Arthur con la libreta de deudas
    ab = POSES["de_pie"].con(brazo_a=((14, 26), (-20, 84)), mano_a="sujeta", torso=4, cabeza_baja=6)
    echa = ab.con(torso=-12, cabeza_giro=-20, cabeza_ladeo=-8, brazo_b=((46, 40), (90, 60)), mano_b="abierta")
    a = Actor(ARTHUR, ab, Vista(giro=44), "desprecio", parpadeos=(0.4,), luz=-1,
              claves=[(0.95, {}), (1.3, {"pose": echa, "expresion": "dolor"}), (2.2, {}),
                      (2.7, {"pose": echa.con(cabeza_giro=-30)}), (3.3, {}),
                      (3.8, {"pose": ab.con(torso=-4), "expresion": "furia"})])
    db = POSES["de_pie"].con(torso=8, cabeza_baja=10, brazo_a=((20, 40), (-20, 90)), mano_a="puno")
    tose = db.con(torso=30, cabeza_baja=2, brazo_b=((40, 40), (60, 90)), mano_b="abierta")
    d = Actor(DEUDOR, db, Vista(giro=-48), CANSADO, parpadeos=(), luz=1,
              claves=[(0.5, {"expresion": CANSADO}), (0.75, {"pose": db.con(torso=-6), "expresion": CERRADOS}),
                      (0.95, {"pose": tose, "expresion": TOS}), (1.4, {"pose": db.con(torso=12)}),
                      (1.55, {"pose": db.con(torso=-2)}), (1.75, {"pose": tose}), (2.3, {"pose": db.con(torso=14)}),
                      (2.45, {"pose": db}), (2.65, {"pose": tose}), (3.3, {}),
                      (3.9, {"pose": db.con(torso=18, cabeza_baja=20), "expresion": CANSADO})])
    ea, ed = Encuadre(292, 1400, 1.12), Encuadre(716, 1400, 1.06)
    qa = Actor(DEUDOR, tose, Vista(giro=-48))
    bx, by = boca_de(qa, ed)
    libreta = ""
    mano = ea.punto(Actor(ARTHUR, echa, Vista(giro=44)).esqueleto().marca("mano_a"))
    ini = ea.punto(Actor(ARTHUR, ab, Vista(giro=44)).esqueleto().marca("mano_a"))
    tapa = _r(-44, -58, 88, 116, "#7a3428", 8, 8) + _r(-30, -46, 62, 92, "#ead7a8", 4) \
        + _p("M -20 -26 h 42 M -20 -4 h 42 M -20 18 h 28", borde=5, color="#8a6a50")
    libreta = mov(f'<g transform="translate({f(ini[0] + 26)} {f(ini[1] - 10)}) rotate(12)">{tapa}</g>',
                  [0, 0.95, 1.3], ["0 0", "0 0", f"{f(mano[0] - ini[0])} {f(mano[1] - ini[1])}"], dur)
    return Plano(u, dur, capas(f_, m), detras=sombra(292, 1400, 190) + sombra(716, 1400, 170),
                 actores=[(a, ea), (d, ed)], delante=libreta + tos(bx - 20, by, -250, -40, golpes, dur),
                 atmosfera=atm.polvo(10, 26, "#ffe8c0", 500, 1300), vineta=0.6, foco=(480, 640), t_foto=2.0)


def S010():
    """En la consulta, meses después: por encima del hombro de Arthur, el médico lee."""
    u, dur = "S010", DUR["S010"]
    pared = tablones(u, -160, -200, W + 320, 1360, "#7a8a72", 110)
    fondo = pared + _r(-160, 1150, W + 320, 700, "#6a4030", 8)
    m = (_r(84, 390, 250, 330, "#5a3a28", 9, 10) + _r(104, 410, 210, 290, "#f2d9a0", 5)
         + _p("M 209 410 V 700 M 104 555 H 314", borde=12, color="#5a3a28")
         + _r(660, 560, 340, 26, "#5a3a28", 7) + _r(660, 760, 340, 26, "#5a3a28", 7))
    rnd = random.Random(5)
    for y in (560, 760):
        x = 676
        while x < 930:
            w, h = rnd.randint(36, 58), rnd.randint(70, 130)
            c = rnd.choice(("#c98a4a", "#5a8a8a", "#8a5a8a", "#a8b46a"))
            m += _r(x, y - h, w, h, c, 6, 10) + _r(x + w * .28, y - h - 22, w * .44, 26, c, 5) + _r(x + 5, y - h * .6, w - 10, h * .3, "#ead7a8", 3)
            x += w + 14
    # el calendario pierde las hojas: han pasado meses
    cal = _r(412, 380, 200, 230, "#f4eeda", 8, 8) + _r(412, 380, 200, 60, "#a8382e", 8, 8)
    m += cal + _t(512, 560, "1899", 56, "#3a2418")
    for i, mes in enumerate(("MARZO", "MAYO", "JULIO", "AGOSTO")):
        t = 0.1 + i * 0.3
        hoja = _r(418, 446, 188, 158, "#f4eeda", 5, 4) + _t(512, 544, mes, 44, "#3a2418")
        if i < 3:
            m_h = (f'<g opacity="0">{anima("opacity", [0, max(0.0, t - 0.3), max(0.01, t - 0.29), t + 0.25, t + 0.45], [1 if i == 0 else 0, 1 if i == 0 else 0, 1, 1, 0], dur)}'
                   f'<g>{transforma("translate", [0, t, t + 0.45], ["0 0", "0 0", f"{150 - i * 130} 420"], dur, ARRANCA)}{hoja}</g></g>')
        else:
            m_h = desde(t - 0.3, hoja, dur, 0.02)
        cal_h = m_h
        m += cal_h
    base = POSES["de_pie"].con(brazo_a=((16, 36), (-36, 96)), brazo_b=((16, 36), (-36, 96)), mano_a="sujeta",
                               mano_b="sujeta", cabeza_baja=22)
    mira = base.con(cabeza_baja=6, cabeza_ladeo=-9)
    d = Actor(MEDICO, base, Vista(giro=-14), "neutral", mirada=(0, 0.6), parpadeos=(1.6,),
              claves=[(0.7, {}), (1.25, {"pose": mira, "expresion": CANSADO, "mirada": (-0.6, 0.1)})])
    ed = Encuadre(590, 1540, 1.22)
    c = [ed.punto(d.esqueleto().marca(n)) for n in ("mano_a", "mano_b")]
    mx, my = (c[0][0] + c[1][0]) / 2, (c[0][1] + c[1][1]) / 2
    papel = (f'<g transform="translate({f(mx)} {f(my - 20)}) rotate(-4)">' + _r(-74, -84, 148, 176, "#f8f4e6", 7, 6)
             + _p("M -50 -50 h 100 M -50 -20 h 100 M -50 10 h 70", borde=7, color="#8a8a90")
             + _p("M -30 44 h 60 M 0 30 v 30", borde=12, color="#b4302a") + "</g>")
    fig = cuerpo(u + "d", dur, d, ed) + papel
    ab = POSES["de_pie"].con(cabeza_baja=4)
    a = Actor(ARTHUR, ab, Vista(giro=148), "neutral", parpadeos=(), penumbra=0.28, borde="#ffd890", luz=-1,
              claves=[(1.2, {}), (1.9, {"pose": ab.con(cabeza_baja=18, cabeza_ladeo=-6)})])
    ea = encuadrar("sobre_hombro", a.esqueleto(), x=214, ajuste=1.0, dy=90)
    return Plano(u, dur, capas(fondo, m), actores=[(fig, None), (a, ea)],
                 atmosfera=atm.polvo(11, 22, "#fff0c8", 300, 1100, 0.6), vineta=0.66, foco=(600, 760), t_foto=1.8)


def S011():
    """Tuberculosis: primerísimo, se apaga el color y tose en el pañuelo."""
    u, dur = "S011", DUR["S011"]
    fondo = _lienzo(u, "#232640", "#4a4258", "#6a5260") + atm.brillo(u + "l", 800, 420, 480, 480, "#e8c090", 0.55)
    base = POSES["de_pie"].con(cabeza_baja=4)
    baja = base.con(cabeza_baja=20, cabeza_ladeo=-6)
    tose = base.con(cabeza_baja=28, torso=12, cabeza_ladeo=-9)
    a = Actor(ARTHUR_ENFERMO, base, Vista(giro=12), "sorpresa", mirada=(0, 0), borde="#c8d8ff", luz=-1,
              parpadeos=(0.3,),
              claves=[(0.25, {}), (0.8, {"pose": baja, "expresion": CANSADO, "mirada": (0.1, 0.7)}), (1.5, {}),
                      (1.9, {"pose": tose, "expresion": TOS, "mirada": (0, 0)}), (2.2, {"pose": baja}),
                      (2.45, {"pose": tose}), (2.9, {}),
                      (3.5, {"pose": baja, "expresion": "tristeza", "mirada": (0.5, 0.2)})])
    enc = encuadrar("primer", a.esqueleto(), x=496, ajuste=1.02, dy=190)
    bx, by = boca_de(Actor(ARTHUR_ENFERMO, tose, Vista(giro=12)), enc)
    mano = (antebrazo((bx + 250, by + 560), (bx + 112, by + 96), ARTHUR.color, ARTHUR_ENFERMO.piel, 2.5, "puno", 1)
            + panuelo(bx + 14, by + 22, 1.5, -8))
    mano = mov(mano, [0, 1.35, 1.85, 2.2, 2.45, 2.7], ["220 640", "220 640", "0 0", "0 20", "-4 -6", "0 0"], dur, LLEGA)
    frio = (f'<rect width="{W}" height="{H}" fill="#3a5a7a" opacity="0">'
            f'{anima("opacity", [0, 0.3, 1.2], [0, 0, 0.16], dur)}</rect>')
    return Plano(u, dur, capas(fondo), actores=[(a, enc)],
                 delante=mano + tos(bx - 30, by + 10, -260, 30, (1.9, 2.45), dur, 8),
                 atmosfera=frio + atm.polvo(12, 30, "#dfe6ff", 300, 1300, 0.6), vineta=0.8, foco=(500, 760), t_foto=2.55)


def S012():
    """Micah, con su sonrisa de rata, visto desde el escondite de Arthur."""
    u, dur = "S012", DUR["S012"]
    f_, m = campamento(u, 950)
    base = POSES["de_pie"].con(brazo_a=((12, 20), (-30, 70)), brazo_b=((12, 20), (-30, 70)), mano_a="sujeta",
                               mano_b="sujeta", cabeza_baja=14)
    mira = base.con(cabeza_baja=6, cabeza_ladeo=10, cabeza_giro=-14)
    a = Actor(MICAH, base, Vista(giro=8), "neutral", mirada=(0.8, 0.2), borde="#ff9a40", luz=1, parpadeos=(1.9,),
              claves=[(0.15, {"mirada": (-0.8, 0.0)}), (0.6, {"mirada": (0.8, 0.0)}),
                      (1.2, {"pose": mira, "expresion": RATA, "mirada": (0.3, 0.1)})])
    enc = encuadrar("medio", a.esqueleto(), x=580, ajuste=0.93, dy=250)
    tronco = (_p("M -160 -200 L 150 -200 C 120 200 190 520 140 900 C 120 1180 170 1420 230 1750 L -160 1750 Z", "#24141c", 9)
              + _p("M 50 -100 q -30 300 20 560 M 100 700 q 24 300 -10 560", borde=10, color="#43262a"))
    ar = quieto(ARTHUR_ENFERMO, POSES["de_pie"].con(cabeza_giro=10), 138, parpadeos=(), penumbra=0.55,
                borde="#ff9a40", luz=1)
    ea = encuadrar("sobre_hombro", ar.esqueleto(), x=196, ajuste=0.92, dy=230)
    asoma = mov(cuerpo(u + "r", dur, ar, ea) + tronco, [0, 0.8, dur], ["-90 0", "0 0", "16 0"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), detras=hoguera(u + "h", 880, 1180, 0.7), actores=[(a, enc), (asoma, None)],
                 atmosfera=atm.polvo(13, 20, "#ffb070", 400, 1300, 0.6),
                 rotulos=[rotulo("MICAH", 300, 100, caja="#efe6cc", color="#ffffff", t=0.35, x=600)],
                 vineta=0.74, foco=(580, 760), t_foto=1.8)


def _abrazo_fuego(u, dur):
    f_, m = campamento(u + "c", 900)
    d = quieto(DUTCH, POSES["de_pie"].con(brazo_b=((66, 20), (88, 34)), mano_b="abierta", cabeza_ladeo=6,
                                          cabeza_giro=14), 18, CARISMA, borde="#ff9a40", luz=1, parpadeos=(0.9,))
    mi = quieto(MICAH, POSES["brazos_cruzados"].con(cabeza_ladeo=-8, cabeza_giro=-8), -16, RATA,
                borde="#ff9a40", luz=-1, parpadeos=())
    fig = (f_ + m + sombra(360, 1270, 170) + sombra(700, 1270, 150)
           + cuerpo(u + "mi", dur, mi, Encuadre(700, 1270, 1.05))
           + cuerpo(u + "du", dur, d, Encuadre(360, 1270, 1.1)) + hoguera(u + "h1", 880, 1330, 0.8))
    return fig


def S013():
    """El favorito de Dutch... cobra a escondidas de los Pinkerton."""
    u, dur = "S013", DUR["S013"]
    t = 1.55
    antes = _abrazo_fuego(u, dur)
    noche = (_lienzo(u + "n", "#0e1630", "#24344e", "#48586a") + _c(790, 360, 70, "#e8f0e0")
             + atm.brillo(u + "luna", 790, 360, 340, 340, "#cfe0ff", 0.5) + bosque(61, 940, 520, "#14222e", 9)
             + _r(-160, 920, W + 320, 900, "#232c30", 8) + bosque(62, 1010, 260, "#0d171e", 4, -100, 240)
             + atm.niebla(u, 63, 960, "#8aa0b0", 0.35, 5))
    pb = POSES["de_pie"].con(brazo_a=((14, 40), (10, 84)), mano_a="sujeta", cabeza_baja=8)
    da = pb.con(brazo_a=((30, 56), (60, 80)), torso=7)
    pk = Actor(PINKERTON, pb, Vista(giro=52), "desprecio", borde="#bcd4ff", luz=1, parpadeos=(),
               claves=[(t + 0.2, {}), (t + 0.8, {"pose": da})])
    mb = POSES["de_pie"].con(brazo_b=((18, 20), (8, 50)), mano_b="abierta", cabeza_baja=12)
    toma = mb.con(brazo_b=((30, 56), (60, 80)), torso=6, cabeza_baja=8)
    mira = toma.con(cabeza_giro=34, cabeza_ladeo=-8)
    mi = Actor(MICAH, mb, Vista(giro=-48), "neutral", mirada=(-0.3, 0.4), borde="#bcd4ff", luz=-1, parpadeos=(),
               claves=[(t + 0.2, {}), (t + 0.8, {"pose": toma, "expresion": RATA}), (t + 1.1, {}),
                       (t + 1.5, {"pose": mira, "mirada": (0.3, 0)})])
    ep, em = Encuadre(286, 1320, 1.08), Encuadre(724, 1320, 1.04)
    h1 = ep.punto(Actor(PINKERTON, da, Vista(giro=52)).esqueleto().marca("mano_a"))
    h2 = em.punto(Actor(MICAH, toma, Vista(giro=-48)).esqueleto().marca("mano_b"))
    h0 = ep.punto(Actor(PINKERTON, pb, Vista(giro=52)).esqueleto().marca("mano_a"))
    saco = mov(bolsa(h0[0] + 14, h0[1] + 36, 0.82), [0, t + 0.2, t + 0.8, t + 1.0, t + 1.3],
               ["0 0", "0 0", f"{f(h1[0] - h0[0])} {f(h1[1] - h0[1])}", f"{f(h1[0] - h0[0])} {f(h1[1] - h0[1])}",
                f"{f(h2[0] - h0[0] - 24)} {f(h2[1] - h0[1])}"], dur)
    despues = (noche + sombra(286, 1320, 170) + sombra(724, 1320, 160) + cuerpo(u + "pk", dur, pk, ep)
               + cuerpo(u + "mm", dur, mi, em) + saco)
    cambio = desde(t, despues, dur, 0.16) + destello(t, dur, "#cfe0ff", 0.55)
    return Plano(u, dur, actores=[(antes, None), (cambio, None)],
                 atmosfera=atm.polvo(14, 22, "#dfe8ff", 500, 1300, 0.5),
                 rotulos=[rotulo("SOPLÓN", 320, 108, caja="#d8404a", t=t + 0.45)], vineta=0.7, foco=(512, 760), t_foto=3.3)


def S014():
    """Arthur lo acusa; Dutch le vuelve la cara."""
    u, dur = "S014", DUR["S014"]
    fondo = (_lienzo(u, "#4a2c30", "#6a3c30") + _r(-160, 420, W + 320, 1600, "#8a5034")
             + loma(520, 71, 30, "#7a452e", 0) + loma(900, 72, 20, "#9a5c38", 0))
    rnd = random.Random(73)
    m = "".join(_e(rnd.uniform(0, W), rnd.uniform(520, 1500), rnd.uniform(10, 28), rnd.uniform(6, 12),
                   "#5a3022", 0, 0.7) for _ in range(40)) + maleza(74, 620, 10, "#5a4a28", 40)
    ab = POSES["de_pie"].con(torso=6, cabeza_baja=2, brazo_b=((16, 20), (10, 40)))
    acusa = ab.con(brazo_b=((60, 50), (84, 46)), mano_b="senala", torso=12)
    a = Actor(ARTHUR_ENFERMO, ab, Vista(giro=46, picado=18), "determinacion", parpadeos=(), luz=-1, borde="#ffb060",
              claves=[(0.45, {"pose": acusa, "expresion": "furia"}), (1.6, {}),
                      (2.2, {"pose": ab.con(torso=2, cabeza_baja=16), "expresion": "tristeza"})])
    db = POSES["brazos_cruzados"].con(cabeza_giro=-6)
    gira = db.con(cabeza_giro=42, cabeza_baja=-4, torso=-4)
    d = Actor(DUTCH, db, Vista(giro=-30, picado=18), "neutral", mirada=(-0.6, 0), parpadeos=(), luz=1, borde="#ffb060",
              claves=[(0.7, {}), (1.25, {"pose": gira, "expresion": CERRADOS}), (2.0, {"expresion": "desprecio"})])
    ea, ed = Encuadre(280, 1330, 1.14), Encuadre(726, 1270, 1.14)
    mr = quieto(MICAH, POSES["brazos_cruzados"], -30, RATA, parpadeos=(), penumbra=0.18)
    detras = sombra(556, 930, 110) + cuerpo(u + "mc", dur, mr, Encuadre(556, 930, 0.66))
    return Plano(u, dur, capas(fondo, m), detras=detras + sombra(280, 1330, 190) + sombra(726, 1270, 180),
                 actores=[(a, ea), (d, ed)], atmosfera=atm.polvo(15, 24, "#ffd0a0", 400, 1300),
                 vineta=0.66, foco=(512, 720), t_foto=1.6)


def S015():
    """Dutch y Micah siguen adelante; los amigos se van quedando atrás, uno a uno."""
    u, dur = "S015", DUR["S015"]
    hz = 790
    f_ = cielo(u, hz, ("#2e2a52", "#7a4a66", "#c87a66", "#f0b888"), (160, 540), "#c890a0", 66)
    m = (montanas(hz, 81, 360, "#5a4068") + loma(hz + 30, 82, 40, "#7a5058") + _r(-160, hz + 60, W + 320, 900, "#9a6844", 7)
         + _p(f"M 440 {hz + 60} L 584 {hz + 60} L 1040 1700 L -20 1700 Z", "#b88456", 7) + maleza(83, 900, 9, "#6a4a30", 40, 0, 300)
         + maleza(84, 900, 9, "#6a4a30", 40, 740, 1040))
    atras = ""
    for i, (p, x, y, s, t) in enumerate(((AMIGO_A, 236, 990, 0.62, 0.9), (AMIGO_C, 516, 940, 0.58, 1.7),
                                        (AMIGO_B, 800, 990, 0.62, 2.5))):
        a = quieto(p, POSES["de_pie"].con(cabeza_baja=10), 12 - i * 12, "tristeza", parpadeos=(0.4 + i * 0.3,), fase=i)
        fig = sombra(x, y, 90 * s * 1.6) + cuerpo(f"{u}f{i}", dur, a, Encuadre(x, y, s))
        atras += (f'<g>{anima("opacity", [0, t, t + 0.55], [1, 1, 0.12], dur)}'
                  f'{mov(fig, [0, t, t + 0.6], ["0 0", "0 0", "0 -26"], dur)}</g>')
    delante = []
    paso = POSES["caminar"].con(torso=3)
    for i, (p, x, g, ex) in enumerate(((DUTCH, 310, -12, "desprecio"), (MICAH, 726, 14, RATA))):
        pose = paso if i == 0 else paso.espejo()
        a = Actor(p, pose, Vista(giro=g), ex, borde="#ffa060", luz=-1 if i == 0 else 1, parpadeos=(1.3 + i,),
                  claves=[(0.5, {"pose": pose.espejo()}), (1.0, {"pose": pose}), (1.5, {"pose": pose.espejo()}),
                          (2.0, {"pose": pose}), (2.5, {"pose": pose.espejo()}), (3.0, {"pose": pose}),
                          (3.5, {"pose": pose.espejo()})])
        delante.append((a, Encuadre(x, 1500, 1.08), transforma("translate", [0, dur], ["0 -34", f"{-16 + i * 32} 34"], dur, "0.3 0.2 0.7 0.8")))
    return Plano(u, dur, capas(f_, m), detras=atras, actores=delante,
                 atmosfera=polvareda(85, 512, 1500, 12, "#d8a878", 220) + atm.polvo(16, 24, "#ffd8b0", 400, 1300),
                 vineta=0.62, foco=(512, 800), t_foto=1.25)


def S016():
    """Enfermo, Arthur levanta la cabeza y decide."""
    u, dur = "S016", DUR["S016"]
    f_ = cielo(u, 1100, ("#2a2250", "#6a3a62", "#c0584e", "#f6a45a"), (790, 760), "#a85a68", 100)
    m = (montanas(1120, 91, 620, "#48305c", "#d8b4c4") + bosque(92, 1180, 260, "#22142e", 13)
         + loma(1230, 93, 30, "#4a2428"))
    base = POSES["de_pie"].con(cabeza_baja=28, torso=14, brazo_a=((12, 26), (-44, 80)), mano_a="puno",
                               brazo_b=((10, 4), (6, 10)))
    firme = POSES["decidido"].con(cabeza_baja=-2, torso=-3, brazo_a=((22, 30), (-30, 116)), mano_a="puno")
    a = Actor(ARTHUR_ENFERMO, base, Vista(giro=-18), CANSADO, mirada=(0, 0.6), borde="#ffb060", luz=1,
              parpadeos=(1.9,),
              claves=[(0.25, {}), (0.55, {"pose": base.con(cabeza_baja=34, torso=19), "expresion": TOS}),
                      (0.9, {"pose": base}), (1.75, {"pose": firme, "expresion": "determinacion", "mirada": (-0.3, -0.1)})])
    enc = encuadrar("contrapicado", a.esqueleto(), x=500, ajuste=0.93, dy=50)
    return Plano(u, dur, capas(f_, m), actores=[(a, enc)],
                 atmosfera=atm.polvo(17, 44, "#ffc890", 300, 1400, 0.85), vineta=0.66, foco=(500, 700), t_foto=2.6)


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


def S017():
    """John, Abigail y el pequeño Jack, junto a su carreta."""
    u, dur = "S017", DUR["S017"]
    f_, m = atardecer(u, 880, sol=(220, -220), semilla=24)
    m += _carreta(750, 1040, 0.95) + maleza(95, 1100, 12, "#6a4224", 50)
    jb = POSES["de_pie"].con(cabeza_baja=2)
    jn = jb.con(brazo_b=((56, 8), (52, 30)), mano_b="abierta", cabeza_giro=16, cabeza_ladeo=5)
    john = Actor(JOHN, jb, Vista(giro=10), "neutral", borde="#ffc060", luz=-1, parpadeos=(0.8,),
                 claves=[(0.3, {}), (1.0, {"pose": jn, "expresion": "determinacion", "mirada": (0.5, 0)})])
    ab = POSES["de_pie"].con(brazo_a=((10, 14), (-30, 40)), cabeza_giro=-4)
    abi = Actor(ABIGAIL, ab, Vista(giro=-16), "miedo", borde="#ffc060", luz=-1, parpadeos=(1.9,),
                claves=[(0.8, {}), (1.5, {"pose": ab.con(cabeza_giro=-24, cabeza_ladeo=-8), "expresion": "tristeza",
                                          "mirada": (-0.6, 0)})])
    jk = POSES["de_pie"].con(cabeza_baja=2)
    jack = Actor(JACK, jk, Vista(giro=-4), "neutral", borde="#ffc060", luz=-1, parpadeos=(1.2,),
                 claves=[(1.0, {}), (1.6, {"pose": jk.con(cabeza_baja=-10, cabeza_ladeo=10), "expresion": "tristeza",
                                           "mirada": (-0.5, -0.5)})])
    detras = sombra(330, 1340, 170) + sombra(712, 1330, 170) + sombra(535, 1400, 100)
    entra = transforma("translate", [0, 0.55, dur], ["0 70", "0 -6", "0 0"], dur, LLEGA)
    return Plano(u, dur, capas(f_, m), detras=detras,
                 actores=[(john, Encuadre(316, 1340, 1.04), entra), (abi, Encuadre(716, 1330, 0.98), entra),
                          (jack, Encuadre(532, 1400, 0.66), entra)],
                 atmosfera=atm.polvo(18, 26, "#ffe0a8", 400, 1300),
                 rotulos=[rotulo("JOHN MARSTON", 320, 78, caja="#f0c23b", t=0.3)], vineta=0.6, foco=(512, 800), t_foto=1.7)


def S018():
    """Le entrega su dinero a John; luego se queda, revólver en mano, mientras John escapa."""
    u, dur = "S018", DUR["S018"]
    t = 2.05
    f_, m = atardecer(u + "a", 900, sol=(512, -200), semilla=34)
    ab = POSES["de_pie"].con(brazo_b=((22, 20), (6, 60)), mano_b="sujeta", cabeza_baja=6)
    da = ab.con(brazo_b=((24, 62), (64, 82)), torso=8)
    a = Actor(ARTHUR_ENFERMO, ab, Vista(giro=50), CANSADO, borde="#ffc060", luz=1, parpadeos=(0.5,),
              claves=[(0.2, {}), (0.95, {"pose": da, "expresion": SERENO})])
    jb = POSES["de_pie"].con(cabeza_baja=4, brazo_a=((12, 10), (-10, 30)))
    toma = jb.con(brazo_a=((24, 62), (64, 82)), mano_a="abierta", torso=8, cabeza_baja=14)
    j = Actor(JOHN, jb, Vista(giro=-50), "sorpresa", borde="#ffc060", luz=-1, parpadeos=(1.5,),
              claves=[(0.55, {}), (1.15, {"pose": toma, "expresion": "tristeza", "mirada": (-0.2, 0.6)}), (1.6, {}),
                      (1.95, {"pose": toma.con(cabeza_baja=-2), "mirada": (-0.7, -0.2)})])
    ea, ej = Encuadre(290, 1500, 1.34), Encuadre(742, 1500, 1.3)
    h0 = ea.punto(Actor(ARTHUR_ENFERMO, ab, Vista(giro=50)).esqueleto().marca("mano_b"))
    h1 = ea.punto(Actor(ARTHUR_ENFERMO, da, Vista(giro=50)).esqueleto().marca("mano_b"))
    h2 = ej.punto(Actor(JOHN, toma, Vista(giro=-50)).esqueleto().marca("mano_a"))
    dx, dy = h1[0] - h0[0], h1[1] - h0[1]
    saco = mov(bolsa(h0[0] + 18, h0[1] + 30, 1.0), [0, 0.2, 0.95, 1.2, 1.55],
               ["0 0", "0 0", f"{f(dx)} {f(dy)}", f"{f(dx)} {f(dy)}", f"{f(h2[0] - h0[0] - 36)} {f(h2[1] - h0[1])}"], dur)
    entrega = (f_ + m + cuerpo(u + "ar", dur, a, ea) + cuerpo(u + "jo", dur, j, ej) + saco)

    g, h = cielo(u + "b", 820, ("#1c1840", "#4a2a5a", "#a84a52", "#f09458"), (800, 640), "#8a4a68", 80), ""
    h = (montanas(840, 101, 420, "#3a2852", "#c8a4bc") + loma(880, 102, 40, "#4a2a3a") + _r(-160, 900, W + 320, 900, "#6a3e30", 7)
         + bosque(103, 920, 180, "#22132a", 5, -100, 260) + maleza(104, 1000, 12, "#4a2a24", 50))
    huye = (polvareda(105, 560, 990, 10, "#b8786a", -150) + jinete(640, 990, 0.84, pelaje="#5a2c22", ropa="#8a4a38",
                                                             sombrero="#1c1820", piel="#d3a07c", periodo=0.45))
    huye = mov(huye, [0, t, dur], ["0 20", "0 20", "210 -30"], dur, "0.3 0.2 0.6 1")
    roca = _p("M -160 1700 L -160 1230 L 40 1190 L 190 1240 L 270 1380 L 300 1700 Z", "#3a2030", 9)
    pb = POSES["arma_baja"]
    dispara = POSES["apuntar"].con(torso=3)
    atras = Actor(ARTHUR_ENFERMO, pb, Vista(giro=-118), "determinacion", borde="#ffb060", luz=1, parpadeos=(),
                  claves=[(t + 0.15, {}), (t + 0.65, {"pose": dispara}), (t + 0.9, {"pose": dispara.con(torso=-4)}),
                          (t + 1.1, {"pose": dispara}), (t + 1.5, {"pose": dispara.con(torso=-4)}),
                          (t + 1.7, {"pose": dispara})])
    eq = Encuadre(505, 1570, 1.08)
    px, py = eq.punto(Actor(ARTHUR_ENFERMO, dispara, Vista(giro=-118)).esqueleto().marca("mano_b"))
    tiros = fogonazo(u + "t", px - 120, py - 32, (t + 0.8, t + 1.4), dur, 74)
    lejos = fogonazo(u + "l", 110, 860, (t + 0.45, t + 1.1, t + 1.9), dur, 34) + fogonazo(u + "m", 200, 930, (t + 0.95, t + 1.65), dur, 28)
    cubre = g + h + huye + lejos + roca + cuerpo(u + "bk", dur, atras, eq) + tiros
    cambio = desde(t, cubre, dur, 0.18) + destello(t, dur, "#ffd8a0", 0.6)
    return Plano(u, dur, actores=[(entrega, None), (cambio, None)],
                 atmosfera=atm.polvo(19, 30, "#ffd0a0", 400, 1300), vineta=0.66, foco=(512, 800), t_foto=3.5)


def _cumbre(uid, sol_y, dur, t0=0.0):
    """El sol asoma tras la cordillera, visto desde la cima."""
    cie = cielo(uid, 900, ("#2e2c66", "#8a4a7a", "#f08460", "#ffd488"), None, "#ffb0a0")
    sube = transforma("translate", [0, t0, dur], [f"0 120", "0 120", "0 -40"], dur, "0.3 0.2 0.5 1")
    sol = (f'<g>{sube}' + atm.brillo(uid + "s", 720, sol_y, 620, 520, "#ffcf6a", 0.95) + _c(720, sol_y, 112, "#fff0b0")
           + "</g>")
    valle = (montanas(940, 111, 340, "#8a5484") + loma(980, 112, 40, "#6a3c64") + atm.niebla(uid, 113, 990, "#ffc4a0", 0.6, 6)
             + bosque(114, 1100, 150, "#4a2448", 14))
    return cie + sol, valle


def S019():
    """El duelo con Micah en la nieve; después, sentado en la cima ante el amanecer."""
    u, dur = "S019", DUR["S019"]
    t = 2.2
    noche = (cielo(u + "n", 900, ("#12183a", "#2e3a66", "#66608a", "#b08494"), None, "#7a78a8")
             + montanas(900, 121, 460, "#2c3460", "#aab4d8") + _r(-160, 890, W + 320, 900, "#b9c2e0", 8)
             + bosque(122, 950, 250, "#1c2444", 4, -100, 180) + bosque(123, 950, 250, "#1c2444", 4, 860, 1140)
             + loma(1240, 124, 24, "#a4aed0"))
    ab = POSES["de_pie"].con(torso=8, brazo_b=((18, 20), (10, 40)), mano_b="puno", mano_a="puno")
    embiste = POSES["punetazo"].con(torso=18)
    a = Actor(ARTHUR_ENFERMO, ab, Vista(giro=58), "determinacion", borde="#bcd4ff", luz=-1, parpadeos=(),
              claves=[(0.55, {}), (1.0, {"pose": embiste, "expresion": "furia"}), (1.45, {"pose": embiste.con(torso=8)}),
                      (1.8, {"pose": embiste})])
    mb = POSES["arma_baja"].con(cabeza_baja=6)
    cae = mb.con(torso=-22, cabeza_giro=28, brazo_a=((60, 10), (70, 30)))
    mi = Actor(MICAH, mb, Vista(giro=-58), RATA, borde="#bcd4ff", luz=1, parpadeos=(),
               claves=[(0.85, {}), (1.2, {"pose": cae, "expresion": "sorpresa"})])
    duelo = (noche + sombra(300, 1260, 180, .3) + sombra(736, 1260, 170, .3)
             + mov(cuerpo(u + "a", dur, a, Encuadre(300, 1260, 1.02)), [0, 0.5, 1.0], ["-60 0", "0 0", "46 0"], dur, ARRANCA)
             + mov(cuerpo(u + "m", dur, mi, Encuadre(736, 1260, 1.0)), [0, 0.95, 1.4], ["0 0", "0 0", "70 0"], dur, LLEGA)
             + destello(1.02, dur, "#ffffff", 0.55)
             + atm.polvo(125, 60, "#ffffff", 0, 1500, 0.9))

    cie, valle = _cumbre(u + "c", 700, dur, t)
    roca = (_p("M -160 1080 C 60 1056 260 1092 470 1076 C 620 1066 700 1090 760 1130 L 800 1190 L 740 1260 L 800 1360 "
               "L 720 1500 L 760 1750 L -160 1750 Z", "#3c2036", 9)
            + _p("M -160 1080 C 60 1056 260 1092 470 1076 C 620 1066 700 1090 760 1130 L 700 1140 C 520 1108 260 1132 -160 1120 Z", "#8a4a52", 6)
            + _p("M 120 1180 l 90 70 l -20 120 M 560 1160 l -60 100 l 70 130", borde=8, color="#24102a")
            + maleza(126, 1086, 9, "#5a3030", 44, -40, 200))
    sentado = Pose(pierna_a=((6, 84), (4, 66)), pierna_b=((9, 112), (4, 24)), brazo_a=((18, -26), (12, -8)),
                   brazo_b=((12, 34), (6, 84)), torso=-9, cabeza_baja=-2)
    calma = sentado.con(torso=-14, cabeza_baja=-6, cabeza_ladeo=-4)
    s_ = Actor(ARTHUR_ENFERMO, sentado, Vista(giro=66), SERENO, mirada=(0.5, -0.1), borde="#ffd060", luz=1,
               parpadeos=(t + 0.9,),
               claves=[(t + 0.8, {}), (dur - 0.4, {"pose": calma, "expresion": PAZ})])
    cima = (cie + valle + bandada(127, 420, 520, dur, 6) + roca
            + cuerpo(u + "s", dur, s_, Encuadre(318, 1100, 1.05)))
    cima = mov(cima, [0, t, dur], ["0 24", "0 24", "0 -8"], dur, LLEGA)
    cambio = desde(t, cima, dur, 0.4) + destello(t, dur, "#ffe0b0", 0.6)
    return Plano(u, dur, actores=[(duelo, None), (cambio, None)],
                 atmosfera=atm.polvo(19, 30, "#fff0c8", 300, 1300), vineta=0.55, foco=(520, 820), t_foto=4.4)


def S020():
    """La pregunta: Arthur mira a cámara; al fondo, sus amigos cabalgan libres."""
    u, dur = "S020", DUR["S020"]
    cie, valle = _cumbre(u, 640, dur)
    colina = loma(1010, 131, 20, "#5a2c4a")
    libres = ""
    for i, (x, y, s) in enumerate(((800, 1000, 0.46), (650, 1012, 0.4), (520, 1004, 0.3))):
        libres += jinete(x, y, s, pelaje="#2a1030", ropa="#2a1030", sombrero="#2a1030", piel="#2a1030",
                         fase=i * 0.19, borde=4)
    libres = mov(libres, [0, dur], ["-20 0", "90 -4"], dur, "0.3 0.2 0.7 0.8")
    base = POSES["de_pie"].con(cabeza_giro=26, cabeza_baja=4)
    frente_ = base.con(cabeza_giro=0, cabeza_baja=2, cabeza_ladeo=-7)
    a = Actor(ARTHUR, base, Vista(giro=10), SERENO, mirada=(0.7, 0), borde="#ffd060", luz=1, parpadeos=(1.8,),
              claves=[(0.1, {}), (0.7, {"pose": frente_, "mirada": (0, 0), "expresion": "neutral"}), (1.3, {}),
                      (1.9, {"pose": frente_.con(cabeza_baja=9, cabeza_ladeo=-3), "expresion": SERENO}), (2.3, {}),
                      (2.8, {"pose": frente_.con(cabeza_baja=0, cabeza_ladeo=-9)})])
    enc = encuadrar("primer", a.esqueleto(), x=340, ajuste=0.72, dy=420)
    acerca = transforma("translate", [0, 0.7, dur], ["-24 20", "0 0", "12 -16"], dur, LLEGA)
    return Plano(u, dur, capas(cie, valle + colina), detras=libres, actores=[(a, enc, acerca)],
                 atmosfera=atm.polvo(20, 36, "#fff0c0", 300, 1300, 0.85),
                 rotulos=[rotulo("¿Y TÚ?", 310, 104, t=0.9)], vineta=0.58, foco=(360, 820), t_foto=2.4)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ============================================================= hojas reparto

HOJAS = ("arthur", "dutch", "john", "micah", "pinkerton", "abigail_jack")


def hoja_personaje(nombre):
    fondo = _r(-160, -200, W + 320, H + 400, "#e9ebe4")

    def figura_(uid, p, pose, x, y, s, giro, expr):
        a = Actor(p, pose, Vista(giro=giro), expr, parpadeos=(), respira=False)
        return sombra(x, y, 165 * s, .18) + cuerpo(uid, 2.0, a, Encuadre(x, y, s))

    if nombre == "abigail_jack":
        figs = (figura_("ab", ABIGAIL, POSES["de_pie"].con(brazo_a=((10, 14), (-30, 40))), 400, 1280, 1.18, 10, SERENO)
                + figura_("jk", JACK, POSES["de_pie"], 706, 1280, 0.76, -10, "feliz"))
    else:
        p, pose, giro, expr = {
            "arthur": (ARTHUR, POSES["decidido"].con(mano_b="pistola", brazo_b=((20, 6), (10, 20))), 14, "determinacion"),
            "dutch": (DUTCH, POSES["hablar"], -12, CARISMA),
            "john": (JOHN, POSES["de_pie"], 12, "determinacion"),
            "micah": (MICAH, POSES["brazos_cruzados"], -10, RATA),
            "pinkerton": (PINKERTON, POSES["arma_baja"], 16, "desprecio"),
        }[nombre]
        figs = figura_(nombre, p, pose, 512, 1280, 1.25, giro, expr)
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
