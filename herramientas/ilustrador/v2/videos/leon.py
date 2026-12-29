"""
«Resident Evil: la historia de Leon»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/leon.py                  # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/leon.py S003 claire hoja # algo suelto

Salida: data/ilustraciones/resident_evil_la_historia_de_leon/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Los dos tiempos se distinguen por paleta y vestuario: 1998 es noche azul con
fuego y luces de sirena (Leon de uniforme); 2004 es niebla ocre y verdosa (Leon
con cazadora de cuero).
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
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, suave, escribir,  # noqa: E402
                     transforma, anima, ciclo, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "resident_evil_la_historia_de_leon"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-29" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, X1 = esc.X0, esc.X1

ROJO98 = "#d8343f"
ORO04 = "#d9b25a"
MORADO = "#5b2a86"


# ================================================================ reparto

LEON98 = Personaje("leon", piel="#efc6a6", pelo=("flequillo", "#dcb45c"), ojos="#3f7fae",
                   superior="militar", color="#31508c", interior="#1c2746", pantalon="#26365e",
                   zapatos="#14131a", mandibula="fina", corpulencia=1.0, accesorios=("chaleco",))
LEON04 = LEON98.con(superior="cuero", color="#6e4327", interior="#26252c", pantalon="#343a46",
                    zapatos="#2a1b14", accesorios=("cuello_piel",), corpulencia=1.04)
CLAIRE = Personaje("claire", piel="#f2c9ab", pelo=("coleta", "#7a4222"), ojos="#3b7a68", superior="cuero",
                   color="#cc2433", interior="#23222a", pantalon="#33415f", zapatos="#4a2a1c",
                   mandibula="fina", corpulencia=0.88, accesorios=("pestanas",))
ASHLEY = Personaje("ashley", piel="#f6d0b4", pelo=("bob", "#f0d070"), ojos="#4a8ac0", superior="jersey",
                   color="#f07f22", pantalon="#eec4a8", zapatos="#6a3a22", mandibula="fina",
                   corpulencia=0.84, accesorios=("pestanas", "falda"))
ZOMBI = Personaje("zombi", piel="#93b86c", pelo=("puntas", "#3d3a2e"), ojos="#d8cf3f", superior="camisa",
                  color="#8b8577", interior="#4f5b43", pantalon="#45455a", zapatos="#2a241e",
                  mandibula="redonda", corpulencia=1.0, accesorios=("ojeras", "parches"))
ZOMBI_B = ZOMBI.con(piel="#7fae7a", pelo=("calvo", "#4a4438"), superior="traje", color="#4a4658",
                    interior="#b9b59f", corbata="#6e2b30", corpulencia=1.14)
ZOMBI_C = ZOMBI.con(piel="#a3bb72", pelo=("melena", "#4b2f26"), superior="camiseta", color="#8d5368",
                    corpulencia=0.86, mandibula="fina")
ALDEANO = Personaje("aldeano", piel="#d29a72", pelo=("corto", "#2a1d16"), ojos="#e5231c", superior="camisa",
                    color="#8d7a58", interior="#c9b98f", pantalon="#4c4032", zapatos="#2f2318",
                    mandibula="cuadrada", corpulencia=1.14, barba="sombra",
                    accesorios=("boina", "ojos_rojos", "chaleco_pueblo", "cejotas"))
ALDEANO_B = ALDEANO.con(piel="#c58b66", color="#6f7356", barba="completa", pelo=("corto", "#8d877c"),
                        corpulencia=1.02)
ALDEANA = ALDEANO.con(piel="#d8a582", color="#5a4a5e", pelo=("melena", "#4a4038"), barba="", mandibula="redonda",
                      corpulencia=0.95, accesorios=("ojos_rojos", "panuelo_cabeza", "falda_negra"))
SECTARIO = Personaje("sectario", piel="#c7b4b0", pelo=("calvo", "#cfc8c8"), ojos="#e0c23a", superior="abrigo",
                     color="#5b2a86", interior="#2e1247", pantalon="#3a1a58", zapatos="#1a0d28",
                     mandibula="fina", corpulencia=1.08, barba="perilla", accesorios=("capucha", "tunica"))
SECTA_B = SECTARIO.con(color="#3f1c60", barba="", piel="#b7a6ac", corpulencia=1.0)
AGENTE = Personaje("agente", piel="#e3b493", pelo=("corto", "#241a14"), superior="traje", color="#23252f",
                   interior="#eef0f4", corbata="#101014", pantalon="#1d1f28", zapatos="#0e0e12",
                   corpulencia=1.14, accesorios=("gafas_sol",))
AGENTE_B = AGENTE.con(piel="#9a6444", pelo=("rapado", "#120d0a"), corpulencia=1.08)

MIEDO_FUERTE = replace(cara.EXPRESIONES["miedo"], boca_abajo=32, boca_ancho=36, pupila=0.45)
ZOMBIE_CARA = replace(cara.EXPRESIONES["sorpresa"], ceja_int=8, ceja_ext=12, ceja_arco=0, parpado=0.42,
                      parpado_ang=-0.25, pupila=0.55, boca_ancho=34, comisura_a=14, comisura_b=2,
                      boca_arriba=-6, boca_abajo=34, dientes=0.7, frente=0)
RUGIDO = replace(cara.EXPRESIONES["furia"], boca_abajo=36, boca_ancho=46, apretados=0, parpado=0.05,
                 pupila=0.9)
SONRISA = replace(cara.EXPRESIONES["determinacion"], comisura_a=-2, comisura_b=-15, boca_ancho=34,
                  ceja_ext=-14, parpado=0.28)
TIBURON = replace(cara.EXPRESIONES["feliz"], ceja_int=14, ceja_ext=-12, parpado=0.42, parpado_inf=0.2,
                  boca_ancho=46, comisura_a=-18, comisura_b=-14, boca_arriba=2, boca_abajo=26, apretados=1)


# ---------------------------------------------------------------- rasgos que la librería no trae

for _est, _v in (("flequillo", (13, -62, 30)), ("coleta", (12, -62, 8)), ("bob", (17, -60, 34))):
    cara._PELOS[_est] = _v

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso


def _camino(pts, s, dx=70):
    """Puntos (x, y, peso) que se desplazan con el giro de la cabeza."""
    return [(x + dx * s * k, y) for x, y, k in pts]


def _flequillo(p, psi, o):
    s = math.sin(psi)
    color = p.pelo[1]
    delante = 1 if math.cos(psi) > -0.2 else 0
    # cortina larga que cruza la frente y tapa medio ojo derecho
    mecha = _camino([(-46, -112, .4), (10, -130, .3), (68, -112, .5), (104, -68, .4), (110, -16, .3),
                     (102, 40, .3), (90, 70, .3), (84, 26, .5), (62, 6, .9), (68, -16, 1), (40, -38, 1),
                     (6, -50, 1), (-30, -52, 1), (-12, -74, .8), (-44, -88, .6)], s)
    corta = _camino([(-44, -110, .4), (-84, -88, .3), (-106, -42, .2), (-108, 10, .2), (-94, 54, .2),
                     (-90, 14, .4), (-74, -24, .8), (-62, -52, .9), (-30, -84, .7)], s)

    def poli(q):
        return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in q) + " Z"

    brillo = _camino([(-20, -112, .4), (30, -112, .5), (72, -82, .7)], s)
    return G(N("path", d=poli(corta), fill=color, stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round",
               opacity=delante),
             N("path", d=suave(mecha, tension=0.55), fill=color, stroke=TINTA, stroke_width=o,
               stroke_linejoin="round", opacity=delante),
             N("path", d=suave(brillo, cerrado=False), fill="none", stroke=claro(color, 0.4), stroke_width=o * 1.2,
               stroke_linecap="round", opacity=delante * 0.9))


def pelo_delante(p, psi, o):
    base = _pelo_delante_base(p, psi, o)
    estilo, color = p.pelo
    s = math.sin(psi)
    if estilo == "flequillo":
        return G(base, _flequillo(p, psi, o))
    if estilo in ("coleta", "bob"):
        ver = 1 if math.cos(psi) > -0.2 else 0
        q = _camino([(-70, -88, .4), (-20, -116, .4), (50, -108, .5), (86, -66, .5), (70, -34, .8),
                     (36, -56, 1), (-4, -50, 1), (-44, -62, 1), (-78, -36, .7)], s, 60)
        return G(base, N("path", d=suave(q, tension=0.8), fill=color, stroke=TINTA, stroke_width=o * 0.8,
                         stroke_linejoin="round", opacity=ver),
                 N("path", d=suave(_camino([(-46, -98, .5), (4, -102, .6), (52, -86, .7)], s, 60), cerrado=False),
                   fill="none", stroke=claro(color, 0.35), stroke_width=o, stroke_linecap="round", opacity=ver))
    return base


def pelo_detras(p, psi):
    estilo, color = p.pelo
    s = math.sin(psi)
    if "capucha" in p.accesorios:
        pts = [(-128, 40), (-134, -60), (-84 - 20 * s, -138), (-10 - 40 * s, -168), (80 - 20 * s, -140),
               (134, -60), (128, 40), (150, 120), (-150, 120)]
        return N("path", d=suave(pts), fill=oscuro(p.color, 0.35), stroke=TINTA, stroke_width=8)
    if estilo == "flequillo":
        pts = [(-102, -40), (-60, -112), (20, -122), (90, -90), (108, -20), (104 - 20 * s, 66),
               (60 - 30 * s, 72), (-60 - 30 * s, 72), (-104 - 20 * s, 66)]
        return N("path", d=suave(pts), fill=oscuro(color, 0.22), stroke=TINTA, stroke_width=7)
    if estilo == "bob":
        pts = [(-112, -40), (-64, -118), (16 - 10 * s, -130), (94, -94), (118 - 8 * s, -20),
               (128 - 26 * s, 76), (92 - 30 * s, 104), (40, 92), (-40, 92), (-92 - 26 * s, 104),
               (-128 - 20 * s, 76)]
        return N("path", d=suave(pts), fill=oscuro(color, 0.16), stroke=TINTA, stroke_width=7)
    if estilo == "coleta":
        # la coleta asoma por el lado contrario al que mira y se balancea
        lado = -1 if s >= -0.05 else 1
        x0 = -s * 74 + lado * 20
        d = (f"M {f(x0)} -96 C {f(x0 + lado * 96)} -128 {f(x0 + lado * 164)} -46 {f(x0 + lado * 130)} 40 "
             f"C {f(x0 + lado * 112)} 86 {f(x0 + lado * 140)} 118 {f(x0 + lado * 160)} 132 "
             f"C {f(x0 + lado * 84)} 140 {f(x0 + lado * 60)} 76 {f(x0 + lado * 82)} 14 "
             f"C {f(x0 + lado * 92)} -30 {f(x0 + lado * 60)} -52 {f(x0)} -48 Z")
        goma = (f"M {f(x0 + lado * 62)} -108 C {f(x0 + lado * 50)} -84 {f(x0 + lado * 50)} -70 "
                f"{f(x0 + lado * 58)} -48")
        return G(N("path", d=d, fill=color, stroke=TINTA, stroke_width=7, stroke_linejoin="round"),
                 N("path", d=goma, fill="none", stroke=TINTA, stroke_width=26, stroke_linecap="round"),
                 N("path", d=goma, fill="none", stroke="#e8455a", stroke_width=15, stroke_linecap="round"),
                 extra=ciclo("rotate", ["0 0 -70", f"{lado * 5} 0 -70", "0 0 -70"], 1.6))
    return _pelo_detras_base(p, psi)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    ver = 1 if c > -0.1 else 0
    extra = []
    if p.pelo[0] == "bob":       # los mechones laterales van por delante de la oreja
        for lado in (-1, 1):
            x0 = lado * 98 - 34 * s
            d = (f"M {f(x0 - lado * 22)} -70 Q {f(x0 + lado * 26)} -40 {f(x0 + lado * 20)} 30 "
                 f"Q {f(x0 + lado * 22)} 76 {f(x0 - lado * 6)} 92 Q {f(x0 - lado * 2)} 40 {f(x0 - lado * 16)} 6 "
                 f"Q {f(x0 - lado * 10)} -36 {f(x0 - lado * 22)} -70 Z")
            extra.append(N("path", d=d, fill=p.pelo[1], stroke=TINTA, stroke_width=o * 0.9,
                           stroke_linejoin="round", opacity=1 if math.cos(lado * 1.2 + psi) > -0.3 else 0))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 25 * k
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -14 l {f(lado * 14)} -9 M {f(xo)} -5 l {f(lado * 14)} -2",
                           fill="none", stroke=TINTA, stroke_width=o * 0.8, stroke_linecap="round", opacity=vis))
    if "cejotas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.42, psi, 87)
            extra.append(N("path", d=f"M {f(x - lado * 26 * k)} -30 L {f(x + lado * 30 * k)} -48", fill="none",
                           stroke=oscuro(p.pelo[1], 0.3), stroke_width=o * 2.1, stroke_linecap="round",
                           opacity=vis))
    if "ojos_rojos" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            extra.append(N("circle", cx=x, cy=-4, r=30, fill="#ff2a1a", opacity=0.22 * vis,
                           extra='<animate attributeName="opacity" dur="1.3s" repeatCount="indefinite" '
                                 f'values="{0.12 * vis};{0.38 * vis};{0.12 * vis}"/>'))
            extra.append(N("circle", cx=x, cy=-4, r=7, fill="#ff3a24", opacity=vis))
    if "parches" in ac:
        x, k, vis = cara._proy(-0.6, psi, 90)
        extra.append(N("path", d=f"M {f(x - 16 * k)} 40 l {f(34 * k)} 16 M {f(x - 6 * k)} 36 l -7 20 "
                                 f"M {f(x + 9 * k)} 43 l -7 20", fill="none", stroke="#46603a",
                       stroke_width=o * 0.8, stroke_linecap="round", opacity=vis))
    if "boina" in ac:
        extra.append(N("path", d=f"M -112 -56 C -140 -112 -60 -146 {f(6 + 20 * s)} -144 C 92 -144 150 -106 "
                                 f"112 -60 C 60 -86 -50 -88 -112 -56 Z", fill="#22212b", stroke=TINTA,
                       stroke_width=o * 1.2, stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(10 + 30 * s)} -142 l 6 -20", fill="none", stroke=TINTA,
                       stroke_width=o * 2, stroke_linecap="round"))
    if "panuelo_cabeza" in ac:
        extra.append(N("path", d="M -112 -28 C -124 -154 124 -154 112 -28 Q 0 -100 -112 -28 Z", fill="#2b2634",
                       stroke=TINTA, stroke_width=o * 1.2))
    if "capucha" in ac:
        cx = 46 * s
        fuera = (f"M -124 92 C -156 -60 -96 -160 {f(-30 * s)} -170 C 96 -160 156 -60 124 92 "
                 f"C 120 112 96 112 92 98")
        hueco = (f"C {f(122 + cx * .3)} 20 {f(100 + cx)} -86 {f(cx)} -92 "
                 f"C {f(-100 + cx)} -86 {f(-122 + cx * .3)} 20 -92 98 C -96 112 -120 112 -124 92 Z")
        extra.append(N("path", d=fuera + " " + hueco, fill=p.color, stroke=TINTA, stroke_width=o * 1.2,
                       stroke_linejoin="round"))
        extra.append(N("path", d=f"M 92 98 C {f(122 + cx * .3)} 20 {f(100 + cx)} -86 {f(cx)} -92 "
                                 f"C {f(-100 + cx)} -86 {f(-122 + cx * .3)} 20 -92 98", fill="none",
                       stroke="#d9a93c", stroke_width=o * 1.5, stroke_linecap="round", opacity=ver))
    return G(_accesorios_base(p, psi, o), *extra)


def _poli(esq, pts, z=50):
    anc = esq.p.corpulencia
    q = [esq.xy(esq._torso((x * anc, y, z if len(e) == 0 else e[0]))) for x, y, *e in pts]
    return "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z"


def _torso(esq, uid, o, luz):
    p = esq.p
    ac = p.accesorios
    base = _torso_base(esq, uid, o, luz)
    g = math.radians(esq.vista.giro)
    visto = 1 if math.cos(g) > 0.2 else 0
    capas = [base]

    def forma(pts, fill, z=50, borde=0.7, op=visto):
        capas.append(N("path", d=_poli(esq, pts, z), fill=fill, stroke=TINTA, stroke_width=o * borde,
                       stroke_linejoin="round", opacity=op))

    if "chaleco" in ac:
        forma([(-62, 168), (-24, 172), (0, 142), (24, 172), (62, 168), (56, 90), (60, 34), (-60, 34), (-56, 90)],
              "#222a42")
        forma([(-52, 96), (-10, 96), (-10, 56), (-52, 56)], "#2e3858", 56, 0.5)
        forma([(10, 96), (52, 96), (52, 56), (10, 56)], "#2e3858", 56, 0.5)
        forma([(-58, 16), (58, 16), (58, -8), (-58, -8)], "#15131a", 52, 0.6)
        forma([(-12, 17), (12, 17), (12, -9), (-12, -9)], "#c9ced8", 56, 0.5)
        forma([(20, 150), (34, 158), (48, 150), (46, 126), (34, 116), (22, 126)], "#e8c35a", 58, 0.6)
        forma([(-50, 144), (-14, 144), (-14, 124), (-50, 124)], "#e8e4da", 58, 0.4)
        for x in (-56, 56):
            forma([(x - 20, 178), (x + 20, 180), (x + 22, 160), (x - 22, 158)], "#222a42", 30, 0.6, 1)
    if "chaleco_pueblo" in ac:
        for lado in (-1, 1):
            forma([(lado * 62, 172), (lado * 26, 176), (lado * 12, 110), (lado * 22, 20), (lado * 62, 16)],
                  "#4a3424")
        forma([(-66, 10), (66, 10), (68, -14), (-68, -14)], "#8e2f2a", 52)
    if "cuello_piel" in ac:
        # cuello de borrego: dos solapas de pelo rizado sobre los hombros
        rnd = random.Random(5)
        for lado in (-1, 1):
            puntos = [(lado * 14, 200), (lado * 46, 210), (lado * 76, 194), (lado * 88, 170), (lado * 62, 152),
                      (lado * 38, 130), (lado * 18, 156)]
            q = []
            for (x0, y0), (x1, y1) in zip(puntos, puntos[1:] + puntos[:1]):
                q += [(x0, y0), ((x0 + x1) / 2 + rnd.uniform(-9, 9), (y0 + y1) / 2 + rnd.uniform(-9, 9))]
            pts = [esq.xy(esq._torso((x * p.corpulencia, y, 44))) for x, y in q]
            capas.append(N("path", d=suave(pts, tension=1.1), fill="#e8d3a6", stroke=TINTA, stroke_width=o * 0.9,
                           stroke_linejoin="round", opacity=visto))
            for x, y in ((lado * 44, 184), (lado * 62, 172), (lado * 34, 160)):
                a = esq.xy(esq._torso((x * p.corpulencia, y, 46)))
                capas.append(N("path", d=f"M {f(a[0] - 8)} {f(a[1])} q 8 -10 16 0", fill="none",
                               stroke="#a8895c", stroke_width=o * 0.6, stroke_linecap="round", opacity=visto))
    if "parches" in ac:
        forma([(-46, 96), (-12, 108), (-4, 72), (-22, 80), (-28, 62), (-40, 78)], p.piel, 54, 0.6)
        forma([(20, 36), (52, 42), (44, 10), (24, 14)], "#5d5a40", 52, 0.6)
    if "falda" in ac or "falda_negra" in ac:
        negra = "falda_negra" in ac
        largo = -190 if negra else -100
        ancho = 112 if negra else 104
        forma([(-58, 14), (58, 14), (ancho, largo), (36, largo - 8), (-36, largo - 8), (-ancho, largo)],
              "#2b2634" if negra else "#4a6a5a", 40, 1.1, 1)
        if not negra:
            for x in (-60, -20, 20, 60):
                forma([(x * .7 - 5, 10), (x * .7 + 5, 10), (x * 1.45 + 8, largo + 2), (x * 1.45 - 8, largo + 2)],
                      "#c8a24a", 42, 0, 1)
            for y, a in ((-34, 72), (-72, 90)):
                forma([(-a, y), (a, y), (a + 2, y - 9), (-a - 2, y - 9)], "#22342c", 43, 0, 1)
    if "tunica" in ac:
        forma([(-66, 24), (66, 24), (118, -296), (40, -304), (-40, -304), (-118, -296)], p.color, 34, 1.1, 1)
        forma([(-13, 176), (13, 176), (22, -298), (-22, -298)], "#d9a93c", 52, 0.6)
        forma([(-64, 24), (64, 24), (66, -4), (-66, -4)], "#d9a93c", 46, 0.6, 1)
        for y in (110, -70, -150, -230):
            forma([(0, y + 16), (12, y), (0, y - 16), (-12, y)], "#8e1f3a", 56, 0.5)
    return G(*capas)


cara._accesorios = _accesorios
cara.pelo_delante = pelo_delante
cara.pelo_detras = pelo_detras
rig._torso = _torso


# ================================================================ utilidades

def entra(t, dx, dy, dur, largo=0.55):
    return transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, LLEGA)


def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({f(s)})">{contenido}</g>'


def aparece(svg, t, fundido=0.2, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.7, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, mas=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" '
            f'font-size="{tam}" fill="{color}"{b}{mas}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1):
    """Personaje sin rig animado: figurantes, retratos y siluetas."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, False)
    return en(x, y, escribir([arbol]), s)


def silueta(contenido, color, uid, op=1.0):
    """Tiñe de un color plano todo lo que reciba."""
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    matriz = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<defs><filter id="{uid}sil" x="-30%" y="-30%" width="160%" height="160%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{matriz}"/></filter></defs>'
            f'<g filter="url(#{uid}sil)" opacity="{op}">{contenido}</g>')


def sombrear(contenido, uid, k=0.5):
    """Oscurece hacia el azul de la noche sin perder la cara ni el color."""
    return (f'<defs><filter id="{uid}osc" x="-20%" y="-20%" width="140%" height="140%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{k} 0 0 0 0  0 {k} 0 0 0  '
            f'0 0 {k} 0 0.1  0 0 0 1 0"/></filter></defs><g filter="url(#{uid}osc)">{contenido}</g>')


def mano_que_apunta(x, y, s, piel, manga):
    """Puño visto de frente con el índice hacia la cámara: señala a quien mira."""
    borde = f'stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"'
    out = (f'<path d="M 30 40 L 300 560 L 90 600 L -70 90 Z" fill="{manga}" {borde}/>'
           f'<path d="M -96 70 Q 0 20 80 44 L 104 110 Q 10 96 -66 140 Z" fill="{oscuro(manga, 0.2)}" {borde}/>'
           f'<path d="M -96 -40 C -110 40 -60 104 10 96 C 90 90 120 30 108 -46 C 90 -110 -70 -112 -96 -40 Z" fill="{piel}" {borde}/>')
    for i, cx in enumerate((-2, 46, 88)):
        out += f'<ellipse cx="{cx}" cy="{40 + i * 3}" rx="27" ry="43" fill="{piel}" {borde}/>'
    out += (f'<path d="M -108 -6 C -90 -40 -30 -10 6 26 C 24 50 0 72 -22 56 C -50 34 -116 40 -108 -6 Z" fill="{claro(piel, 0.08)}" {borde}/>'
            f'<circle cx="-30" cy="-58" r="54" fill="{claro(piel, 0.1)}" {borde}/>'
            f'<path d="M -56 -72 Q -30 -98 -4 -72 Q -30 -56 -56 -72 Z" fill="{claro(piel, 0.45)}" stroke="{TINTA}" stroke-width="5"/>'
            f'<path d="M -66 -32 Q -30 -12 8 -34" fill="none" stroke="{oscuro(piel, 0.35)}" stroke-width="6" stroke-linecap="round"/>')
    return en(x, y, out, s)


def vaiven(dx=6, dy=4, periodo=1.6, fase=0.0):
    return ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0", f"{-dx} {-dy}", "0 0"], periodo, fase)


def paraguas(x, y, rad, giro=0.0, palabra=False, brillo_uid=""):
    """El logo de Umbrella: octógono de ocho gajos rojos y blancos."""
    pts = [(rad * math.cos(math.radians(a - 112.5)), rad * math.sin(math.radians(a - 112.5)))
           for a in range(0, 360, 45)]
    out = ""
    for i in range(8):
        a, b = pts[i], pts[(i + 1) % 8]
        out += (f'<path d="M 0 0 L {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])} Z" '
                f'fill="{"#d3202c" if i % 2 == 0 else "#f4f2ee"}" stroke="{TINTA}" stroke-width="{f(rad * 0.04)}" '
                f'stroke-linejoin="round"/>')
    out += ('<path d="M ' + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) +
            f' Z" fill="none" stroke="{TINTA}" stroke-width="{f(rad * 0.1)}" stroke-linejoin="round"/>')
    if palabra:
        out += texto(0, rad * 1.45, "UMBRELLA", f(rad * 0.38), "#f4f2ee", f(rad * 0.09))
    luz = atm.brillo(brillo_uid, x, y, rad * 2.2, rad * 2.2, "#ff3a44", 0.5) if brillo_uid else ""
    return luz + en(x, y, out, 1.0, giro)


def fuego(x, y, s, semilla):
    rnd = random.Random(semilla)
    out = ""
    for color, k in (("#e8452a", 1.0), ("#ff9a2a", 0.68), ("#ffd760", 0.38)):
        d = (f"M {f(-60 * k)} 0 C {f(-80 * k)} {f(-60 * k)} {f(-30 * k)} {f(-70 * k)} {f(-34 * k)} {f(-140 * k)} "
             f"C {f(0)} {f(-100 * k)} {f(6 * k)} {f(-150 * k)} {f(14 * k)} {f(-190 * k)} "
             f"C {f(30 * k)} {f(-110 * k)} {f(58 * k)} {f(-118 * k)} {f(48 * k)} {f(-70 * k)} "
             f"C {f(86 * k)} {f(-60 * k)} {f(70 * k)} {f(-10 * k)} {f(60 * k)} 0 Z")
        out += (f'<g>{ciclo("scale", ["1 1", "0.9 1.2", "1.08 0.88", "1 1"], rnd.uniform(0.5, 0.8), rnd.random())}'
                f'<path d="{d}" fill="{color}"/></g>')
    return en(x, y, out, s)


def luces_sirena(uid, y=500, op=0.5):
    """Barrido rojo y azul que se alterna."""
    def lado(x, color, fase):
        return (f'<g>{atm.brillo(uid + color[1:3], x, y, 520, 600, color, op)}'
                f'<animate attributeName="opacity" dur="0.9s" begin="{fase}s" repeatCount="indefinite" '
                f'calcMode="spline" keyTimes="0;0.5;1" keySplines="{SUAVE};{SUAVE}" values="1;0.1;1"/></g>')
    return lado(60, "#ff2a3a", 0) + lado(964, "#2a6aff", -0.45)


def pistola_suelta(x, y, s, giro=0):
    d = "M 0 -18 L 104 -18 L 104 2 L 52 4 L 44 12 L 34 54 L 4 50 L 14 8 L 0 4 Z"
    return en(x, y, f'<path d="{d}" fill="#3a3f50" stroke="{TINTA}" stroke-width="7" stroke-linejoin="round"/>'
                    f'<path d="M 8 -11 H 96" stroke="#9aa3bd" stroke-width="5" stroke-linecap="round"/>', s, giro)


def patrulla(uid, x, y, s=1.0, dur=4.0):
    """Coche de la policía de Raccoon City, de perfil mirando a la derecha."""
    out = (f'<ellipse cx="0" cy="8" rx="330" ry="24" fill="#05040f" opacity="0.5"/>'
           f'<path d="M -310 -40 L -306 -116 L -196 -132 L -120 -210 L 96 -210 L 176 -132 L 296 -112 '
           f'L 318 -64 L 312 -30 L -306 -30 Z" fill="#20232e" stroke="{TINTA}" stroke-width="10" stroke-linejoin="round"/>'
           f'<path d="M -128 -128 L -84 -192 L -16 -192 L -16 -128 Z M 6 -128 L 6 -192 L 82 -192 L 138 -128 Z" '
           f'fill="#8fc4e8" stroke="{TINTA}" stroke-width="8" stroke-linejoin="round"/>'
           f'<path d="M -150 -118 L 150 -118 L 150 -34 L -150 -34 Z" fill="#e9e9ee" stroke="{TINTA}" stroke-width="7"/>'
           + texto(0, -70, "R.P.D.", 46, "#1c2746")
           + f'<circle cx="0" cy="-48" r="9" fill="#e8c35a" stroke="{TINTA}" stroke-width="4"/>')
    for i, color in ((-1, "#ff2a3a"), (1, "#2a6aff")):
        out += (f'<g>{atm.brillo(uid + str(i), i * 34, -232, 190, 130, color, 0.85)}'
                f'<rect x="{i * 34 - 32}" y="-240" width="64" height="30" rx="8" fill="{color}" stroke="{TINTA}" stroke-width="7"/>'
                f'<animate attributeName="opacity" dur="0.7s" begin="{0 if i < 0 else -0.35}s" repeatCount="indefinite" '
                f'values="1;0.25;1"/></g>')
    for rx in (-200, 204):
        out += (f'<circle cx="{rx}" cy="-30" r="62" fill="#14131a" stroke="{TINTA}" stroke-width="9"/>'
                f'<circle cx="{rx}" cy="-30" r="30" fill="#aab0c0" stroke="{TINTA}" stroke-width="6"/>'
                f'<circle cx="{rx}" cy="-30" r="9" fill="#3a3f50"/>')
    out += f'<ellipse cx="310" cy="-84" rx="14" ry="20" fill="#fff3b0" stroke="{TINTA}" stroke-width="6"/>'
    out += (f'<path d="M 320 -90 L 640 -150 L 640 20 L 320 -70 Z" fill="#fff3b0" opacity="0.2"/>')
    return en(x, y, out, s)


# ================================================================ escenarios

def cielo98(uid, hz, semilla=4, llamas=True):
    """Raccoon City de noche: cielo azul que se enciende por abajo."""
    fondo = (grad(uid + "c98", [(0, "#070b22"), (0.55, "#1b2560"), (0.85, "#8a3550"), (1, "#f07038")])
             + r(X0, -100, X1 - X0, hz + 110, f"url(#{uid}c98)")
             + circ(810, 420, 70, "#e8ecd8") + circ(786, 402, 14, "#cfd4c0") + circ(830, 446, 10, "#cfd4c0")
             + atm.brillo(uid + "lu", 810, 420, 220, 220, "#b8c8ff", 0.4)
             + esc.edificios(hz - 30, semilla, 140, 380, "#232c5e", "#ffd77a", 0.16, ancho=(56, 100)))
    medio = (esc.edificios(hz + 6, semilla + 7, 80, 260, "#151a3a", "#ffb060", 0.22, ancho=(80, 150))
             + r(X0, hz + 6, X1 - X0, H - hz, "#12142c"))
    if llamas:
        for i, (x, s) in enumerate(((120, 0.75), (420, 0.45), (900, 0.9))):
            medio += (atm.humo(f"{uid}h{i}", x, hz - 140 * s, "#2a2438", 5, 420, 3.4 + i * 0.5, 1.5)
                      + atm.brillo(uid + f"f{i}", x, hz - 70, 240 * s, 220 * s, "#ff7a2a", 0.7)
                      + fuego(x, hz - 20, s, i + semilla))
    return fondo, medio


def suelo(y, color, lineas=None):
    out = r(X0, y, X1 - X0, H - y + 100, color) + p_(f"M {X0} {y} H {X1}", borde=8)
    if lineas:
        for i in range(1, 6):
            yy = y + 24 * i * i
            out += p_(f"M {X0} {yy} H {X1}", borde=4, color=lineas, op=0.6)
    return out


def estatua(x, y, s=1.0):
    """La diosa del vestíbulo: mármol, cántaro al hombro y pedestal."""
    m, sm = "#c7c9d6", "#9a9db4"

    def forma(d, fill=m):
        return f'<path d="{d}" fill="{fill}" stroke="{TINTA}" stroke-width="7" stroke-linejoin="round"/>'

    out = (forma("M -150 0 L -140 -46 L 140 -46 L 150 0 Z", sm) + forma("M -108 -46 L -100 -190 L 100 -190 L 108 -46 Z")
           + forma("M -124 -190 L -124 -214 L 124 -214 L 124 -190 Z", sm)
           + f'<circle cx="0" cy="-118" r="34" fill="{sm}" stroke="{TINTA}" stroke-width="6"/>'
           + forma("M -92 -214 C -60 -300 -70 -360 -40 -470 L 44 -470 C 62 -380 50 -300 90 -214 Z")
           + f'<path d="M -30 -440 C -46 -340 -30 -290 -60 -218 M 6 -430 C 16 -330 2 -290 22 -218 M 30 -400 C 40 -320 34 -270 62 -218" '
             f'fill="none" stroke="{sm}" stroke-width="10" stroke-linecap="round"/>'
           + forma("M -40 -466 C -44 -500 -20 -512 0 -512 C 30 -512 48 -494 44 -466 Z")
           + f'<path d="M 34 -486 C 100 -500 110 -560 62 -590 M -34 -482 C -80 -520 -40 -570 40 -586" fill="none" '
             f'stroke="{TINTA}" stroke-width="34" stroke-linecap="round"/>'
           + f'<path d="M 34 -486 C 100 -500 110 -560 62 -590 M -34 -482 C -80 -520 -40 -570 40 -586" fill="none" '
             f'stroke="{m}" stroke-width="20" stroke-linecap="round"/>'
           + f'<circle cx="0" cy="-542" r="34" fill="{m}" stroke="{TINTA}" stroke-width="7"/>'
           + f'<path d="M -34 -548 C -30 -590 30 -590 34 -548 C 16 -566 -14 -566 -34 -548 Z" fill="{sm}" stroke="{TINTA}" stroke-width="5"/>'
           + forma("M 26 -640 C 20 -612 40 -576 70 -574 C 104 -572 118 -606 110 -634 C 100 -648 96 -648 96 -668 "
                   "L 50 -670 C 50 -650 34 -654 26 -640 Z", "#d5b46a"))
    return en(x, y, out, s)


def vestibulo(uid, hz=900, puerta=True):
    """Comisaría por dentro: mármol, columnas, galería y el escudo."""
    fondo = (grad(uid + "v", [(0, "#14172f"), (1, "#3a3a5e")]) + r(X0, -100, X1 - X0, hz + 110, f"url(#{uid}v)"))
    for x in range(X0, X1, 74):
        fondo += r(x, 250, 8, hz - 250, "#ffffff", op=0.03)
    # galería alta
    fondo += r(X0, 330, X1 - X0, 34, "#4a3a44", 6)
    for x in range(X0 + 20, X1, 46):
        fondo += r(x, 250, 14, 82, "#5a4752", 4)
    fondo += r(X0, 236, X1 - X0, 20, "#6a5460", 5)
    for x in (60, 964):
        fondo += (r(x - 46, 364, 92, hz - 364, "#6e6c8a", 7) + r(x - 62, 364, 124, 34, "#8a88a8", 6)
                  + r(x - 62, hz - 40, 124, 40, "#8a88a8", 6) + r(x - 18, 400, 12, hz - 440, "#9a98b8", op=0.6))
    medio = suelo(hz, "#2b2a45")
    for i in range(-8, 9):
        medio += p_(f"M {512 + i * 70} {hz} L {512 + i * 300} {H}", borde=4, color="#4a4870")
    for k in (30, 90, 190, 340, 540):
        medio += p_(f"M {X0} {hz + k} H {X1}", borde=4, color="#4a4870")
    return fondo, medio


def pueblo(uid, hz=880, semilla=8):
    """Pueblo español en 2004: casas de piedra, tejas, campanario y niebla ocre."""
    rnd = random.Random(semilla)
    fondo = (grad(uid + "p", [(0, "#4c5244"), (0.6, "#8f8a62"), (1, "#c9b877")])
             + r(X0, -100, X1 - X0, hz + 110, f"url(#{uid}p)")
             + atm.brillo(uid + "sol", 200, 470, 260, 260, "#f4e6a8", 0.5)
             + p_(f"M {X0} {hz - 180} Q 140 {hz - 380} 380 {hz - 230} Q 620 {hz - 400} {X1} {hz - 210} L {X1} {hz} L {X0} {hz} Z", "#6a6b50"))
    # campanario
    fondo += (r(690, hz - 440, 124, 440, "#77705a", 5)
              + p_(f"M 676 {hz - 440} L 752 {hz - 540} L 828 {hz - 440} Z", "#6a4434", 5)
              + p_(f"M 722 {hz - 350} V {hz - 390} a 30 30 0 0 1 60 0 V {hz - 350} Z", "#2e2a20", 5)
              + p_(f"M 752 {hz - 540} v -46 M 736 {hz - 570} h 32", borde=7, color="#2e2a20"))
    medio = ""
    for x, w, h in ((-60, 250, 300), (190, 180, 230), (640, 200, 240), (850, 260, 330)):
        c = rnd.choice(("#9a8a66", "#a8936a", "#8d8266"))
        y = hz - h
        medio += r(x, y, w, h, c, 7)
        medio += p_(f"M {x - 24} {y + 6} L {x + w / 2} {y - 96} L {x + w + 24} {y + 6} Z", "#7a4a32", 7)
        for k in range(1, 4):
            medio += p_(f"M {x - 24 + k * 24} {y + 6 - k * 24} H {x + w + 24 - k * 24}", borde=4, color="#5a3424")
        for _ in range(9):
            px, py = x + rnd.uniform(14, w - 60), y + rnd.uniform(20, h - 30)
            medio += r(px, py, rnd.uniform(30, 52), 20, oscuro(c, 0.14), rx=8, op=0.8)
        for k in (0.2, 0.62):
            medio += (r(x + w * k, y + 56, 46, 64, "#2e271c", 6)
                      + p_(f"M {x + w * k + 23} {y + 56} v 64 M {x + w * k} {y + 88} h 46", borde=4, color="#5a4a30"))
    medio += suelo(hz, "#6d6346")
    for _ in range(60):
        px, py = rnd.uniform(-40, W + 40), rnd.uniform(hz + 20, H - 40)
        k = (py - hz) / 500 + 0.5
        medio += f'<ellipse cx="{f(px)}" cy="{f(py)}" rx="{f(26 * k)}" ry="{f(11 * k)}" fill="#7d7354" stroke="#4e4630" stroke-width="4"/>'
    return fondo, medio


def cuervo(x, y, s, fase):
    ala = ciclo("scale", ["1 1", "1 -0.4", "1 1"], 0.5, fase)
    return en(x, y, f'<g>{ala}<path d="M 0 0 Q -30 -30 -66 -8 Q -34 -12 0 12 Q 34 -12 66 -8 Q 30 -30 0 0 Z" fill="{TINTA}"/></g>', s)


def castillo(x, y, s, color="#2a1c3a", ventanas="#ffb040"):
    def torre(tx, w, h):
        out = (r(tx - w / 2, -h, w, h, color, 6)
               + p_(f"M {tx - w / 2 - 14} {-h} L {tx} {-h - w * 1.15} L {tx + w / 2 + 14} {-h} Z", oscuro(color, 0.3), 6)
               + p_(f"M {tx} {-h - w * 1.15} v -30 l 40 12 l -40 14", "#7a1f3a", 4))
        for k in (0.75, 0.45):
            out += p_(f"M {tx - 11} {-h * k + 34} v -30 a 11 11 0 0 1 22 0 v 30 Z", ventanas, 4)
        return out

    muro = f"M -240 0 V -190 " + " ".join(f"h 34 v -30 h 34 v 30" for _ in range(7)) + " h 4 V 0 Z"
    out = (torre(-70, 100, 420) + torre(70, 84, 330) + p_(muro, color, 6) + torre(-250, 92, 290) + torre(250, 92, 310)
           + p_("M -50 0 V -80 a 50 50 0 0 1 100 0 V 0 Z", "#0d0816", 6))
    return en(x, y, out, s)


def plaga(x, y, s, semilla=0, uid="pl"):
    """El parásito: bicho morado cartoon con patas y un ojo, sin nada de asco."""
    patas = ""
    for i, lado in enumerate((-1, -1, -1, 1, 1, 1)):
        k = i % 3
        x0, y0 = lado * 40, -20 + k * 26
        d = f"M {x0} {y0} Q {lado * (104 + k * 6)} {y0 - 40 + k * 14} {lado * (112 - k * 8)} {y0 + 34 + k * 16}"
        patas += (f'<g>{ciclo("rotate", [f"0 {x0} {y0}", f"{lado * 14} {x0} {y0}", f"0 {x0} {y0}"], 0.5, i * 0.13)}'
                  f'<path d="{d}" fill="none" stroke="{TINTA}" stroke-width="24" stroke-linecap="round"/>'
                  f'<path d="{d}" fill="none" stroke="#8a3fa8" stroke-width="12" stroke-linecap="round"/></g>')
    cuerpo = (f'<ellipse cx="0" cy="6" rx="62" ry="52" fill="#a04cc0" stroke="{TINTA}" stroke-width="9"/>'
              f'<path d="M -34 36 q 34 20 68 0 M -46 18 q 46 22 92 0" fill="none" stroke="#6c2a8a" stroke-width="8" stroke-linecap="round"/>'
              f'<circle cx="0" cy="-12" r="26" fill="#ffe13c" stroke="{TINTA}" stroke-width="7"/>'
              f'<ellipse cx="0" cy="-12" rx="6" ry="19" fill="{TINTA}"/>')
    return en(x, y, f'<g>{ciclo("translate", ["0 0", "0 -12", "0 0"], 0.9, semilla)}'
                    f'{atm.brillo(uid, 0, 0, 170, 150, "#c060ff", 0.55)}{patas}{cuerpo}</g>', s)


def tubo(uid, x, y, w, h, criatura=True, fase=0.0):
    """Cilindro de cultivo con líquido verde, burbujas y una sombra con ojos."""
    out = (atm.brillo(uid, x, y - h / 2, w * 1.5, h * 0.8, "#4affa0", 0.5)
           + r(x - w / 2, y - h, w, h, "#2fae7a", 8, rx=30, op=0.75))
    if criatura:
        k = w / 240
        bicho = (f'<path d="M -50 -150 C -110 -90 -90 10 -46 50 C -80 110 -40 170 -20 190 L -6 90 L 16 186 C 60 150 72 100 46 60 '
                 f'C 104 40 104 -80 54 -140 C 30 -200 -30 -200 -50 -150 Z" fill="#12402f" stroke="{TINTA}" stroke-width="7"/>'
                 f'<path d="M 54 -60 C 110 -20 116 60 92 110 L 116 96 M 92 110 L 86 138 M -60 -40 C -96 10 -90 60 -70 80" fill="none" '
                 f'stroke="#12402f" stroke-width="20" stroke-linecap="round"/>'
                 f'<ellipse cx="-20" cy="-132" rx="13" ry="8" fill="#ff3a24"/><ellipse cx="26" cy="-132" rx="13" ry="8" fill="#ff3a24"/>')
        out += en(x, y - h * 0.5, f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 2.2, fase)}{bicho}</g>', k)
    rnd = random.Random(int(x))
    for i in range(9):
        bx, p = x + rnd.uniform(-w * 0.36, w * 0.36), rnd.uniform(1.2, 2.4)
        out += (f'<circle cx="{f(bx)}" cy="{f(y - 30)}" r="{f(rnd.uniform(4, 11))}" fill="#c9ffe4" opacity="0.7">'
                f'<animate attributeName="cy" dur="{f(p)}s" begin="{f(-rnd.random() * p)}s" repeatCount="indefinite" '
                f'values="{f(y - 30)};{f(y - h + 40)}"/></circle>')
    out += r(x - w * 0.36, y - h + 30, w * 0.09, h - 70, "#ffffff", rx=10, op=0.3)
    for yy, alto in ((y - h - 34, 56), (y - 24, 64)):
        out += r(x - w / 2 - 20, yy, w + 40, alto, "#5a617a", 8, rx=12)
    return out


def laboratorio(uid, hz=950, color="#0e1a2e"):
    fondo = (grad(uid + "l", [(0, "#060b16"), (1, color)]) + r(X0, -100, X1 - X0, hz + 110, f"url(#{uid}l)"))
    for x in range(X0, X1, 150):
        fondo += r(x, 0, 6, hz, "#2c4a68", op=0.5)
    for y in range(240, hz, 170):
        fondo += r(X0, y, X1 - X0, 5, "#2c4a68", op=0.5)
    medio = suelo(hz, "#141c30", "#2c4a68")
    return fondo, medio


def mapa_cientifico(x, y, s, uid):
    """Científico pequeño con bata, para el corte del subsuelo."""
    p = Personaje("sabio", pelo=("calvo", "#cfcfcf"), superior="abrigo", color="#eef0f4", pantalon="#3a4560",
                  accesorios=("gafas",))
    return fijo(p, POSES["hablar"], x, y, s, uid, 20, "desprecio")


# ================================================================ planos

def S001():
    """Gancho: el novato se gira y el horror se le viene encima."""
    uid, dur = "S001", DUR["S001"]
    fondo, medio = cielo98(uid, 1000, 4)
    zs = ""
    for i, (p, x, y, s, t) in enumerate(((ZOMBI_C, 250, 1010, 0.68, 0.3), (ZOMBI, 790, 1000, 0.66, 0.1),
                                         (ZOMBI, 140, 1270, 1.08, 0.0), (ZOMBI_B, 892, 1250, 1.1, 0.2))):
        pose = POSES["de_pie"].con(brazo_a=((20, 70), (4, 92)), brazo_b=((14, 88), (10, 70)), mano_a="abierta",
                                   cabeza_ladeo=16 if i % 2 else -14, torso=10)
        z = fijo(p, pose, x, y, s, f"{uid}z{i}", 20 if x < 512 else -20, ZOMBIE_CARA)
        sube = transforma("translate", [t, dur], ["0 0", f"{f((512 - x) * 0.07)} 34"], dur, SUAVE)
        zs += g(g(sombrear(z, f"{uid}z{i}", 0.55 if s > 1 else 0.42), vaiven(9, 5, 1.3, i * 0.3)), sube)
    base = POSES["de_pie"].con(brazo_a=((16, 6), (8, 14)), brazo_b=((16, 6), (8, 14)))
    leon = Actor(LEON98, base.con(cabeza_giro=-22, cabeza_ladeo=-4), Vista(giro=4), "neutral", (-0.8, 0),
                 parpadeos=(2.4,), borde="#ff7a3a", luz=1, claves=[
                     (0.15, {}),
                     (0.5, {"pose": base.con(cabeza_giro=6, cabeza_ladeo=6, cabeza_baja=-4), "expresion": "sorpresa",
                            "mirada": (0, 0)}),
                     (1.2, {}),
                     (1.7, {"pose": base.con(cabeza_giro=-4, cabeza_ladeo=-3, cabeza_baja=3),
                            "expresion": MIEDO_FUERTE, "mirada": (0.1, -0.1)})])
    enc = encuadrar("primer", leon.esqueleto(), x=505, ajuste=0.76, dy=110)
    tiemblo = ciclo("translate", ["0 0", "3 -1", "-3 1", "2 1", "0 0"], 0.36)
    return Plano(uid, dur, esc.Capas(fondo, medio + zs, ""), actores=[(leon, enc, tiemblo)],
                 atmosfera=luces_sirena(uid, 700, 0.3) + atm.polvo(3, 40, "#ffb060", 250, 1300, 0.9),
                 vineta=0.72, foco=(512, 650), t_foto=2.3)


def S002():
    """Contrapicado: Leon, recién llegado, junto a la patrulla."""
    uid, dur = "S002", DUR["S002"]
    fondo, medio = cielo98(uid, 1040, 12, llamas=False)
    medio += suelo(1040, "#1b1e3a", "#343a66") + patrulla(uid, 130, 1180, 1.02)
    base = POSES["decidido"].con(mano_a="puno", mano_b="puno")
    saluda = base.con(brazo_b=((72, 34), (206, 30)), mano_b="abierta", cabeza_ladeo=-4)
    leon = Actor(LEON98, base, Vista(giro=-16, picado=-12), "determinacion", (-0.1, 0),
                 borde="#6aa0ff", luz=-1, parpadeos=(0.55,), claves=[
                     (0.2, {}), (0.8, {"pose": saluda, "expresion": "feliz"})])
    enc = encuadrar("contrapicado", leon.esqueleto(), x=610, ajuste=0.92, dy=250)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(leon, enc, entra(0, 0, 90, dur))],
                 atmosfera=atm.lluvia(7, 90, 40, 2.5, 0.3, 1500) + luces_sirena(uid, 900, 0.22),
                 rotulos=[rotulo("1998\nLEON KENNEDY", 340, 78, color="#ffffff", caja=ROJO98, t=0.3)],
                 vineta=0.62, foco=(600, 750), t_foto=2.0)


def S003():
    """Gran general: la patrulla llega a la comisaría."""
    uid, dur = "S003", DUR["S003"]
    fondo, medio = cielo98(uid, 960, 21)
    piedra = "#59587a"
    ed = (r(190, 500, 644, 460, piedra, 8) + p_("M 170 500 L 512 350 L 854 500 Z", "#6c6a90", 8)
          + r(60, 610, 140, 350, oscuro(piedra, 0.2), 7) + r(824, 610, 140, 350, oscuro(piedra, 0.2), 7)
          + circ(512, 446, 38, "#e9e6d0", 6) + p_("M 512 446 V 420 M 512 446 L 532 456", borde=6))
    for x in (220, 320, 650, 750):
        for y in (560, 720):
            encendida = (x + y) % 3 != 0
            ed += r(x, y, 58, 96, "#ffd070" if encendida else "#1a1c34", 6, rx=4)
            ed += p_(f"M {x + 29} {y} v 96 M {x} {y + 40} h 58", borde=5)
    ed += (r(248, 510, 528, 46, "#1c2746", 6, rx=8) + texto(512, 545, "RACCOON POLICE DEPT.", 32, "#f4ecd0")
           + p_("M 424 960 V 750 a 88 88 0 0 1 176 0 V 960 Z", "#24182a", 9)
           + p_("M 446 960 V 756 a 66 66 0 0 1 132 0 V 960 Z", "#ffca6a", 5) + p_("M 512 692 V 960", borde=8)
           + atm.brillo(uid + "pu", 512, 860, 200, 190, "#ffca6a", 0.6))
    for x in (400, 624):
        ed += r(x - 16, 630, 32, 330, "#8a88ae", 6) + circ(x, 620, 22, "#ffe9a0", 5)
    for i in range(3):
        ed += r(380 - i * 30, 960 + i * 24, 264 + i * 60, 26, "#7a789c", 5)
    medio += ed + suelo(1036, "#1a1c36") + p_(f"M {X0} 1190 H {X1}", borde=10, color="#c9b23a", op=0.7)
    coche = g(patrulla(uid, 300, 1170, 0.82),
              transforma("translate", [0, 1.7], ["-560 0", "0 0"], dur, "0.2 0.7 0.2 1"))
    zombi = silueta(fijo(ZOMBI, POSES["caminar"].con(cabeza_ladeo=18, torso=14), 915, 1045, 0.3, uid + "z", -70,
                         ZOMBIE_CARA), "#0c0e22", uid)
    zombi = g(zombi, transforma("translate", [0, dur], ["40 0", "-50 0"], dur))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=zombi, actores=[(coche, None)],
                 atmosfera=atm.niebla(uid, 6, 1060, "#6a70b0", 0.35, 5) + atm.lluvia(11, 90, 34, 2, 0.28, 1300),
                 vineta=0.6, foco=(512, 720), t_foto=2.6)


def _zombi_actor(p, giro, expr, ladeo, fase, t, dur):
    base = POSES["caminar"].con(brazo_a=((16, 62), (6, 84)), brazo_b=((20, 80), (8, 70)), mano_a="abierta",
                                mano_b="relajada", cabeza_ladeo=ladeo, torso=12)
    otra = base.con(brazo_a=((16, 80), (6, 74)), brazo_b=((20, 62), (8, 90)), cabeza_ladeo=-ladeo * 0.4)
    claves, k, i = [(t, {})], t + 0.55, 0
    while k < dur - 0.1:
        claves.append((k, {"pose": otra if i % 2 == 0 else base}))
        k, i = k + 0.55, i + 1
    return Actor(p, base, Vista(giro=giro), expr, (0, 0), claves=claves, fase=fase, parpadeos=(1.1 + fase,),
                 borde="#7aff8a", luz=1)


def S004():
    """General: el virus de Umbrella; los zombis entran en el vestíbulo."""
    uid, dur = "S004", DUR["S004"]
    fondo, medio = vestibulo(uid, 930)
    # portalón abierto a la ciudad, con el anuncio de Umbrella
    f2, m2 = cielo98(uid + "p", 930, 30)
    arco = "M 270 930 V 620 a 242 242 0 0 1 484 0 V 930 Z"
    logo = g(paraguas(512, 385, 92, 0, True, uid + "um"), entra(0.05, 0, -40, dur, 0.4))
    fondo += (f'<defs><clipPath id="{uid}arco"><path d="{arco}"/></clipPath></defs>'
              f'<g clip-path="url(#{uid}arco)">{f2}{m2}</g>'
              + p_(arco, "none", 26, "#8a88a8") + p_(arco, "none", 8))
    fondo += logo
    medio += estatua(905, 1010, 0.62)
    tiempos = ((ZOMBI_C, 240, 1105, 0.7, 22, 0.0), (ZOMBI_B, 750, 1135, 0.76, -20, 0.5), (ZOMBI, 470, 1310, 0.92, 8, 0.2))
    actores = []
    for i, (p, x, y, s, giro, fase) in enumerate(tiempos):
        a = _zombi_actor(p, giro, ZOMBIE_CARA, 16 if i != 1 else -15, fase, 0.0, dur)
        avanza = transforma("translate", [0, dur], [f"0 {-46 - i * 6}", "0 20"], dur, "0.3 0.1 0.7 0.9")
        actores.append((a, Encuadre(x, y, s), avanza))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=actores,
                 atmosfera=(atm.niebla(uid, 9, 1180, "#5aff8a", 0.34, 6, 90)
                            + atm.polvo(5, 40, "#9affb0", 400, 1300, 0.8)),
                 vineta=0.68, foco=(512, 700), t_foto=2.4)


def foto_hermano(uid, x, y, s, giro):
    chris = Personaje("chris", pelo=("corto", "#5a3a22"), superior="militar", color="#4f6b4a", mandibula="cuadrada")
    out = (f'<rect x="-92" y="-108" width="184" height="226" rx="8" fill="#f4f0e4" stroke="{TINTA}" stroke-width="8"/>'
           f'<defs><clipPath id="{uid}fh"><rect x="-76" y="-92" width="152" height="152"/></clipPath></defs>'
           f'<g clip-path="url(#{uid}fh)">{r(-76, -92, 152, 152, "#8fb0c8")}'
           f'<path d="M -80 70 C -70 0 -30 4 0 4 C 30 4 70 0 80 70 Z" fill="#4f6b4a" stroke="{TINTA}" stroke-width="6"/>'
           + en(0, -22, escribir([cara.cabeza(chris, 0.1, "feliz", (0, 0), uid + "ch", 7, -1)]), 0.52) + "</g>"
           + texto(0, 98, "¿CHRIS?", 30, "#2a2430"))
    return en(x, y, out, s, giro)


def S005():
    """Medio a dos: Leon cubre; Claire enseña la foto de su hermano."""
    uid, dur = "S005", DUR["S005"]
    fondo, medio = vestibulo(uid, 940)
    fondo += atm.brillo(uid + "lu", 512, 620, 420, 420, "#8a9aff", 0.35)
    medio += estatua(505, 965, 0.78)
    pl = POSES["de_pie"].con(brazo_a=((14, 8), (6, 30)), brazo_b=((13, 4), (10, 12)), mano_b="pistola",
                             cabeza_giro=14)
    leon = Actor(LEON98, pl.con(cabeza_giro=-24), Vista(giro=26), "determinacion", (-0.6, 0), borde="#6aa0ff",
                 luz=-1, parpadeos=(2.0, 4.1), claves=[(1.2, {}), (1.8, {"pose": pl, "mirada": (0.8, 0)}),
                                                       (3.2, {"expresion": "neutral"})])
    foto_pose = POSES["de_pie"].con(brazo_a=((20, 36), (-6, 118)), mano_a="sujeta", brazo_b=((10, 4), (8, 20)),
                                    cabeza_ladeo=-6)
    claire = Actor(CLAIRE, foto_pose.con(cabeza_baja=14), Vista(giro=-18), "tristeza", (-0.3, 0.6),
                   borde="#ff9a5a", luz=1, fase=0.7, parpadeos=(1.0, 3.6), claves=[
                       (1.3, {}), (2.0, {"pose": foto_pose, "expresion": "determinacion", "mirada": (-0.3, 0)})])
    enc_l = Encuadre(262, 1560, 1.2)
    enc_c = Encuadre(745, 1545, 1.18)
    mano = enc_c.punto(claire.esqueleto().marca("mano_a"))
    foto = g(foto_hermano(uid, mano[0] - 8, mano[1] - 74, 1.0, -7), entra(0.5, 0, 90, dur))
    foto = aparece(foto, 0.5, 0.15)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(leon, enc_l, entra(0, -220, 0, dur)), (claire, enc_c, entra(0.15, 220, 0, dur))],
                 delante=foto, atmosfera=atm.polvo(8, 30, "#cfd8ff", 300, 1200, 0.6),
                 rotulos=[rotulo("CLAIRE REDFIELD", 318, 66, caja=ROJO98, t=0.9)],
                 vineta=0.62, foco=(512, 700), t_foto=3.2)


def S006():
    """Sobre el hombro: Leon descubre lo que hay en los tubos."""
    uid, dur = "S006", DUR["S006"]
    fondo, medio = laboratorio(uid, 1010)
    fondo += tubo(uid + "t1", 150, 1000, 190, 520, True, 0.9) + tubo(uid + "t3", 935, 1000, 170, 470, True, 1.5)
    medio += tubo(uid + "t2", 625, 1035, 320, 690, True, 0.0)
    medio += paraguas(625, 265, 66, 0, False, uid + "um")
    medio += r(458, 1010, 334, 58, "#d9c23a", 7, rx=8) + texto(625, 1052, "ARMA BIOLÓGICA", 31, TINTA)
    base = POSES["de_pie"].con(brazo_a=((8, 4), (6, 8)), brazo_b=((14, 10), (10, 30)))
    leon = Actor(LEON98, base.con(cabeza_giro=0), Vista(giro=132), "sorpresa", (0.4, -0.3), borde="#4affa0", luz=1,
                 claves=[(0.5, {}), (1.4, {"pose": base.con(cabeza_giro=-54, cabeza_baja=-6, torso=-4)})])
    enc = Encuadre(292, 1810, 1.5)
    zoom = transforma("translate", [0, dur], ["-20 30", "14 -8"], dur)
    ojos = aparece(destello(1.1, "#ff3a24", 0.28, 0.5), 0)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(leon, enc, zoom)],
                 atmosfera=atm.niebla(uid, 12, 1090, "#4affb0", 0.3, 5) + ojos,
                 vineta=0.7, foco=(625, 640), t_foto=2.4)


def S007():
    """Corte del terreno: la ciudad arriba y el laboratorio escondido debajo."""
    uid, dur = "S007", DUR["S007"]
    fondo, medio = cielo98(uid, 520, 41, llamas=False)
    medio += suelo(520, "#2a2038")
    medio += r(X0, 520, X1 - X0, 46, "#3a3e5a", 6)
    rnd = random.Random(7)
    for i in range(70):
        medio += (f'<ellipse cx="{f(rnd.uniform(-40, 1060))}" cy="{f(rnd.uniform(590, 1500))}" rx="{f(rnd.uniform(14, 40))}" '
                  f'ry="{f(rnd.uniform(9, 20))}" fill="#453252" opacity="0.8"/>')
    cueva = r(96, 700, 832, 500, "#0f2236", 12, rx=34)
    for x in range(160, 900, 96):
        cueva += r(x, 710, 5, 480, "#2c4a68", op=0.6)
    cueva += r(96, 1130, 832, 70, "#1c2c48", 8, rx=20)
    cueva += tubo(uid + "a", 235, 1130, 140, 300, True, 0.0) + tubo(uid + "b", 800, 1130, 140, 300, True, 1.0)
    cueva += paraguas(512, 786, 58, 0, False, uid + "um")
    cueva += texto(512, 894, "UMBRELLA", 46, "#f4f2ee", 9)
    cueva += mapa_cientifico(420, 1138, 0.29, uid + "c1") + mapa_cientifico(608, 1138, 0.28, uid + "c2")
    # pozo de ascensor desde la calle
    pozo = (r(470, 540, 84, 164, "#141020", 7)
            + g(r(480, 540, 64, 56, "#e8c35a", 6, rx=8), transforma("translate", [0.1, 1.6], ["0 0", "0 106"], dur)))
    medio += pozo + g(cueva, entra(0, 0, 40, dur, 0.4))
    flecha = aparece(g(en(300, 620, f'<path d="M -30 -50 H 30 V 0 H 62 L 0 66 L -62 0 H -30 Z" fill="#f0c23b" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"/>'),
                       ciclo("translate", ["0 0", "0 24", "0 0"], 0.8)), 0.4)
    flecha += aparece(g(en(724, 620, f'<path d="M -30 -50 H 30 V 0 H 62 L 0 66 L -62 0 H -30 Z" fill="#f0c23b" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"/>'),
                        ciclo("translate", ["0 0", "0 24", "0 0"], 0.8, 0.4)), 0.55)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=flecha,
                 atmosfera=atm.polvo(6, 24, "#9affc8", 750, 1150, 0.7), vineta=0.55, foco=(512, 900), camara=1,
                 t_foto=2.0)


def S008():
    """Huida: Leon y Claire corren hacia la cámara entre alarmas."""
    uid, dur = "S008", DUR["S008"]
    # túnel de evacuación en perspectiva
    cx, cy = 512, 640
    fondo = r(X0, -100, X1 - X0, H + 200, "#171020")
    for i, k in enumerate((1.0, 0.76, 0.56, 0.4, 0.28, 0.18)):
        w, h = 1180 * k, 1460 * k
        fondo += (r(cx - w / 2, cy - h * 0.5, w, h, mezcla("#2c2238", "#0c0814", i / 6), 9, rx=60 * k)
                  + r(cx - w / 2 + 16, cy - h * 0.5 + 24 * k, w - 32, 18 * k, "#ff3a2a", rx=8,
                      extra='<animate attributeName="opacity" dur="0.6s" begin="' + f(-i * 0.1) +
                            's" repeatCount="indefinite" values="1;0.2;1"/>'))
    fondo += (r(cx - 70, cy - 110, 140, 220, "#ffcf7a", 7, rx=20) + atm.brillo(uid + "s", cx, cy, 250, 300, "#ffb060", 0.8)
              + fuego(cx, cy + 108, 0.7, 3))
    medio = suelo(1180, "#1f1828", "#3a2e4a")
    cartel = (r(312, 260, 400, 104, "#14090c", 9, rx=16) + texto(512, 335, "EVACUAR", 64, "#ff4a3a")
              )
    medio += f'<g>{cartel}<animate attributeName="opacity" dur="0.7s" repeatCount="indefinite" values="1;0.55;1"/></g>'

    def corre(p, giro, expr, fase, mirada):
        a = POSES["correr"]
        b = a.espejo().con(mano_a="puno", mano_b="puno")
        claves, t, i = [], 0.3, 0
        while t < dur - 0.05:
            claves.append((t, {"pose": b if i % 2 == 0 else a}))
            t, i = t + 0.3, i + 1
        return Actor(p, a, Vista(giro=giro), expr, mirada, claves=claves, fase=fase, respira=False,
                     borde="#ff5a3a", luz=1, parpadeos=(1.6,))

    leon = corre(LEON98, 34, "determinacion", 0.0, (0.3, 0))
    claire = corre(CLAIRE, -30, "miedo", 0.4, (-0.3, 0))
    acerca = transforma("translate", [0, dur], ["0 -70", "0 30"], dur, "0.4 0.2 0.8 0.8")
    bote = ciclo("translate", ["0 0", "0 -20", "0 0"], 0.3, suma=True)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(claire, Encuadre(735, 1245, 0.96), acerca + bote),
                          (leon, Encuadre(335, 1340, 1.12), acerca + bote)],
                 atmosfera=(luces_sirena(uid, 800, 0.26) + atm.polvo(14, 50, "#ffb060", 300, 1400, 0.9)),
                 vineta=0.66, foco=(512, 640), t_foto=1.5)


def misil(x, y, s, giro):
    out = (f'<g>{ciclo("scale", ["1 1", "0.86 1.3", "1 1"], 0.18)}'
           f'<path d="M -34 -120 C -60 -210 -20 -250 0 -330 C 20 -250 60 -210 34 -120 Z" fill="#ff9a2a"/>'
           f'<path d="M -18 -120 C -28 -170 -8 -190 0 -240 C 8 -190 28 -170 18 -120 Z" fill="#ffe9a0"/></g>'
           f'<path d="M -40 -40 L -90 -130 L -40 -112 Z M 40 -40 L 90 -130 L 40 -112 Z" fill="#d3202c" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"/>'
           f'<path d="M -42 -120 H 42 V 70 C 42 120 18 156 0 176 C -18 156 -42 120 -42 70 Z" fill="#e9eaf0" stroke="{TINTA}" stroke-width="10" stroke-linejoin="round"/>'
           f'<path d="M -42 46 H 42 V 70 C 42 120 18 156 0 176 C -18 156 -42 120 -42 70 Z" fill="#d3202c" stroke="{TINTA}" stroke-width="8"/>'
           f'<rect x="-42" y="-60" width="84" height="22" fill="#2b2d42"/><rect x="-22" y="-110" width="13" height="210" rx="6" fill="#ffffff" opacity="0.7"/>')
    return en(x, y, out, s, giro)


def S009():
    """Gran general: el misil cae sobre Raccoon City."""
    uid, dur = "S009", DUR["S009"]
    fondo = (grad(uid + "c", [(0, "#140c2e"), (0.55, "#5a2450"), (1, "#f58a3a")])
             + r(X0, -100, X1 - X0, 1100, f"url(#{uid}c)"))
    medio = (atm.brillo(uid + "ci", 512, 960, 620, 200, "#ffb050", 0.8)
             + esc.edificios(990, 51, 60, 200, "#2a1c44", "#ffd77a", 0.3, ancho=(36, 74))
             + r(478, 760, 68, 230, "#2a1c44") + p_("M 470 760 L 512 700 L 554 760 Z", "#2a1c44")
             + paraguas(512, 810, 26, 0)
             + esc.edificios(1010, 52, 30, 120, "#180f2c", "#ffb060", 0.28, ancho=(30, 70)))
    for i, x in enumerate((190, 800)):
        medio += atm.humo(f"{uid}h{i}", x, 900, "#20142c", 5, 340, 3.0, 1.1) + fuego(x, 968, 0.35, i + 5)
    medio += p_(f"M {X0} 1000 Q 200 970 420 1020 Q 700 1070 {X1} 990 L {X1} {H} L {X0} {H} Z", "#140c24", 8)
    medio += p_(f"M {X0} 1210 Q 300 1150 560 1230 Q 820 1300 {X1} 1220 L {X1} {H} L {X0} {H} Z", "#0a0614")
    estela = (f'<path d="M 990 60 L 590 590" stroke="#e8d8e8" stroke-width="44" stroke-linecap="round" opacity="0.4" '
              f'stroke-dasharray="680" stroke-dashoffset="680"><animate attributeName="stroke-dashoffset" dur="1.9s" '
              f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.4 0.2 0.8 0.8" values="680;220"/></path>')
    cohete = g(misil(570, 645, 0.95, 37), transforma("translate", [0, 1.9, dur], ["330 -440", "0 0", "-60 80"], dur,
                                                     "0.4 0.2 0.8 0.8"))
    # los dos supervivientes lo ven desde la loma
    mira = POSES["de_pie"]
    duo = silueta(fijo(LEON98, mira, 225, 1240, 0.44, uid + "l", 160)
                  + fijo(CLAIRE, mira.con(brazo_a=((40, 20), (130, 40))), 350, 1250, 0.4, uid + "cl", 195),
                  "#06030c", uid)
    loma = atm.brillo(uid + "du", 285, 1130, 220, 200, "#ff9a4a", 0.6)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=estela + cohete + loma + duo,
                 atmosfera=destello(dur - 0.5, "#fff4d0", 0.9, 0.5),
                 rotulos=[rotulo("RACCOON CITY", 300, 78, caja=ROJO98, t=0.2)],
                 vineta=0.6, foco=(512, 850), t_foto=1.75)


def S010():
    """Americano: el gobierno le cierra el paso; detrás, el hongo de fuego."""
    uid, dur = "S010", DUR["S010"]
    fondo = (grad(uid + "c", [(0, "#160d30"), (0.6, "#8a3a3a"), (1, "#f5a040")])
             + r(X0, -100, X1 - X0, 1140, f"url(#{uid}c)") + atm.brillo(uid + "ex", 512, 640, 480, 500, "#ffd060", 0.85))
    hongo = (f'<path d="M 450 900 C 474 760 468 680 470 620 C 360 640 300 560 350 500 C 310 420 420 360 470 400 '
             f'C 490 330 620 340 630 410 C 720 390 760 500 680 530 C 720 610 630 650 556 616 C 556 690 552 770 580 900 Z" '
             f'fill="#f08a34" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"/>'
             f'<path d="M 420 500 C 400 430 500 400 540 440 C 600 420 660 480 610 520 C 560 570 460 560 420 500 Z" fill="#ffd25a"/>')
    fondo += g(hongo, ciclo("translate", ["0 0", "0 -14", "0 0"], 2.4))
    medio = (esc.edificios(940, 61, 40, 160, "#2a142a", "#ffb060", 0.2, ancho=(40, 80))
             + suelo(930, "#24141f") + p_("M -60 1500 L 440 930 H 590 L 1090 1500 Z", "#35222e", 7))
    brazo_al_hombro = POSES["de_pie"].con(brazo_b=((58, 44), (80, 40)), mano_b="abierta")
    ag1 = Actor(AGENTE, POSES["de_pie"], Vista(giro=28), "neutral", (0.6, 0), borde="#ffb060", luz=1,
                claves=[(0.5, {}), (1.1, {"pose": brazo_al_hombro, "expresion": "desprecio"})], parpadeos=())
    ag2 = Actor(AGENTE_B, POSES["brazos_cruzados"], Vista(giro=-28), "neutral", (-0.6, 0), borde="#ffb060", luz=-1,
                fase=0.9, parpadeos=(), claves=[(1.8, {}), (2.3, {"pose": POSES["brazos_cruzados"].con(cabeza_baja=12)})])
    base = POSES["de_pie"].con(brazo_a=((12, 2), (8, 8)), brazo_b=((12, 2), (8, 8)), mano_a="puno", mano_b="puno")
    leon = Actor(LEON98, base, Vista(giro=0), "determinacion", (0, 0), borde="#ff8a3a", luz=1,
                 parpadeos=(0.9, 3.0), claves=[
                     (0.9, {}), (1.3, {"pose": base.con(cabeza_giro=-24), "expresion": "sorpresa", "mirada": (-0.9, -0.2)}),
                     (2.0, {}), (2.5, {"pose": base.con(cabeza_giro=22, cabeza_baja=4), "expresion": "miedo",
                                       "mirada": (0.9, -0.2)})])
    sello = g(en(512, 345, f'<rect x="-270" y="-62" width="540" height="124" rx="14" fill="#f4ecd0" stroke="{TINTA}" stroke-width="9"/>'
                           + texto(0, 22, "SABE DEMASIADO", 48, "#c0202c"), 1.0, -4),
              transforma("translate", [0, 1.7, 2.0], ["0 -40", "0 -40", "0 0"], dur, LLEGA))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(leon, Encuadre(512, 1350, 1.0)),
                          (ag1, Encuadre(208, 1420, 1.16), entra(0.0, -200, 0, dur)),
                          (ag2, Encuadre(822, 1420, 1.16), entra(0.15, 200, 0, dur))],
                 atmosfera=atm.polvo(21, 45, "#ffb070", 250, 1300, 0.8),
                 rotulos=[aparece(sello, 1.7, 0.12)], vineta=0.64, foco=(512, 750), t_foto=2.9)


def carnet(uid, x, y, s, giro):
    out = (f'<rect x="-230" y="-290" width="460" height="580" rx="30" fill="#1d2440" stroke="{TINTA}" stroke-width="12"/>'
           f'<rect x="-204" y="-264" width="408" height="528" rx="18" fill="#f1ead4" stroke="{TINTA}" stroke-width="6"/>'
           + texto(0, -200, "GOBIERNO DE EE. UU.", 29, "#1d2440")
           + f'<defs><clipPath id="{uid}ft"><rect x="-130" y="-170" width="260" height="280"/></clipPath></defs>'
           f'<g clip-path="url(#{uid}ft)">{r(-130, -170, 260, 280, "#8a9ab8")}'
           f'<path d="M -140 120 C -130 10 -60 20 0 20 C 60 20 130 10 140 120 Z" fill="#23252f" stroke="{TINTA}" stroke-width="7"/>'
           f'<path d="M -30 24 L 0 110 L 30 24 Z" fill="#eef0f4"/><path d="M -10 28 H 10 L 16 100 L 0 114 L -16 100 Z" fill="#101014"/>'
           + en(0, -48, escribir([cara.pelo_detras(LEON98, 0.12)]) +
                escribir([cara.cabeza(LEON98, 0.12, "determinacion", (0, 0), uid + "cb", 7, -1)]), 0.9)
           + "</g>" + r(-130, -170, 260, 280, "none", 7)
           + texto(0, 164, "L. S. KENNEDY", 40, "#1d2440"))
    return en(x, y, out, s, giro)


def S011():
    """Detalle: sobre la mesa, la placa queda atrás y cae el sello de agente."""
    uid, dur = "S011", DUR["S011"]
    mesa = (grad(uid + "m", [(0, "#4a2f22"), (1, "#22140f")]) + r(X0, -100, X1 - X0, H + 200, f"url(#{uid}m)"))
    for i, y in enumerate(range(120, H, 190)):
        mesa += p_(f"M {X0} {y} C 300 {y - 30} 600 {y + 30} {X1} {y}", borde=5, color="#2a1810", op=0.7)
    mesa += atm.brillo(uid + "lamp", 512, 640, 640, 700, "#ffd890", 0.5)
    carpeta = en(500, 720, f'<path d="M -330 -430 H -100 L -60 -470 H 180 L 220 -430 H 330 V 420 H -330 Z" fill="#c9a35a" stroke="{TINTA}" stroke-width="10" stroke-linejoin="round"/>', 1.0, -5)
    placa_vieja = en(225, 1190, f'<path d="M 0 -120 L 100 -78 L 92 40 C 76 100 30 130 0 144 C -30 130 -76 100 -92 40 L -100 -78 Z" '
                                f'fill="#c9b06a" stroke="{TINTA}" stroke-width="10"/><circle r="42" fill="#31508c" stroke="{TINTA}" stroke-width="7"/>'
                     + texto(0, -60, "R.P.D.", 36, TINTA), 1.0, -18)
    placa_vieja = g(placa_vieja, transforma("translate", [0.3, 1.0], ["150 -130", "0 0"], dur, LLEGA))
    car = g(carnet(uid, 512, 690, 0.98, 4), transforma("translate", [0, 0.5], ["700 80", "0 0"], dur, LLEGA))
    tinta = en(530, 975, f'<g opacity="0.95"><rect x="-285" y="-78" width="570" height="156" rx="16" fill="#f4ecd0" fill-opacity="0.55" stroke="#c0202c" stroke-width="16"/>'
               + texto(0, -4, "AGENTE", 66, "#c0202c") + texto(0, 62, "SECRETO", 66, "#c0202c") + "</g>", 1.0, -11)
    tinta = aparece(tinta, 1.15, 0.05)
    sello = (f'<rect x="-170" y="-40" width="340" height="80" rx="14" fill="#2b2d42" stroke="{TINTA}" stroke-width="10"/>'
             f'<rect x="-56" y="-220" width="112" height="190" rx="24" fill="#8a5a34" stroke="{TINTA}" stroke-width="10"/>'
             f'<circle cx="0" cy="-240" r="78" fill="#a06a3e" stroke="{TINTA}" stroke-width="10"/>')
    sello = g(en(530, 975, sello, 1.0, -11),
              transforma("translate", [0, 0.7, 1.15, 1.35, 1.9], ["200 -820", "90 -440", "0 0", "0 0", "380 -620"], dur,
                         [SUAVE, ARRANCA, SUAVE, SUAVE]))
    mover = transforma("translate", [1.14, 1.2, 1.28, 1.36], ["0 0", "0 16", "0 -8", "0 0"], dur)
    return Plano(uid, dur, esc.Capas(mesa, carpeta, ""), actores=[(placa_vieja + car + tinta + sello, None)],
                 mover=mover, atmosfera=atm.polvo(31, 24, "#ffe2a8", 300, 1200, 0.7),
                 vineta=0.66, foco=(512, 720), t_foto=2.6)


def foto_ashley(uid, x, y, s, giro):
    out = (f'<rect x="-150" y="-175" width="300" height="380" rx="10" fill="#f6f2e6" stroke="{TINTA}" stroke-width="9"/>'
           f'<defs><clipPath id="{uid}fa"><rect x="-128" y="-154" width="256" height="270"/></clipPath></defs>'
           f'<g clip-path="url(#{uid}fa)">{r(-128, -154, 256, 270, "#8cc0d8")}'
           f'<path d="M -140 140 C -126 28 -60 40 0 40 C 60 40 126 28 140 140 Z" fill="#f07f22" stroke="{TINTA}" stroke-width="7"/>'
           + en(0, -28, escribir([cara.pelo_detras(ASHLEY, 0.0)]) +
                escribir([cara.cabeza(ASHLEY, 0.0, "feliz", (0, 0), uid + "as", 7, -1)]), 0.86)
           + "</g>" + r(-128, -154, 256, 270, "none", 6) + texto(0, 176, "ASHLEY", 48, "#2a2430"))
    return en(x, y, out, s, giro)


def S012():
    """2004: Leon, ya con cazadora, enseña la foto de la desaparecida."""
    uid, dur = "S012", DUR["S012"]
    fondo, medio = pueblo(uid, 900, 3)
    escena = esc.desenfocar(esc.Capas(fondo, medio, ""), uid, 4)
    pose = POSES["de_pie"].con(brazo_b=((30, 40), (8, 128)), mano_b="sujeta", brazo_a=((12, 0), (8, 10)),
                               mano_a="puno")
    leon = Actor(LEON04, pose.con(cabeza_baja=16, cabeza_giro=12), Vista(giro=12), "determinacion", (0.7, 0.6),
                 borde="#ffe9a0", luz=-1, parpadeos=(2.6,), claves=[
                     (1.5, {}), (2.2, {"pose": pose.con(cabeza_baja=2, cabeza_giro=-6), "mirada": (-0.1, 0)})])
    enc = encuadrar("medio", leon.esqueleto(), x=400, ajuste=0.94, dy=170)
    mano = enc.punto(leon.esqueleto().marca("mano_b"))
    foto = g(foto_ashley(uid, min(mano[0] + 20, 752), mano[1] - 90, 1.02, 6), entra(0.8, 260, 120, dur))
    foto = aparece(foto, 0.8, 0.12)
    return Plano(uid, dur, escena, actores=[(leon, enc, entra(0, -130, 0, dur))], delante=foto,
                 atmosfera=(atm.niebla(uid, 3, 1100, "#e8dca0", 0.5, 6) + atm.polvo(12, 30, "#f4e6a8", 300, 1200, 0.7)),
                 rotulos=[rotulo("6 AÑOS DESPUÉS", 320, 70, color="#ffffff", caja="#8a7a34", t=0.2)],
                 vineta=0.6, foco=(512, 700), t_foto=3.2)


def horca(x, y, s=1.0, giro=0):
    d = "M 0 190 V -180 M -58 -290 V -215 Q -58 -176 0 -178 Q 58 -176 58 -215 V -290 M 0 -178 V -296"
    out = (f'<path d="{d}" fill="none" stroke="{TINTA}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<path d="M 0 190 V -180" stroke="#8a5a34" stroke-width="16" stroke-linecap="round"/>'
           f'<path d="M -58 -288 V -215 Q -58 -176 0 -178 Q 58 -176 58 -215 V -288 M 0 -178 V -294" fill="none" '
           f'stroke="#9aa0ac" stroke-width="14" stroke-linecap="round"/>')
    return en(x, y, out, s, giro)


HORCA_POSE = POSES["de_pie"].con(brazo_b=((24, 24), (16, 76)), mano_b="puno", brazo_a=((18, 4), (10, 18)),
                                 mano_a="puno", cabeza_baja=8, torso=6)


def S013():
    """General: Ashley encerrada tras las rejas en un pueblo de España."""
    uid, dur = "S013", DUR["S013"]
    fondo, medio = pueblo(uid, 930, 15)
    # casona con la ventana enrejada
    casa = (r(330, 340, 600, 600, "#a08e66", 9)
            + p_("M 296 350 L 630 220 L 964 350 Z", "#7a4a32", 9))
    rnd = random.Random(3)
    for _ in range(24):
        casa += r(rnd.uniform(345, 860), rnd.uniform(360, 900), 56, 24, "#8a7a56", rx=9, op=0.8)
    casa += r(460, 420, 330, 330, "#2a2016", 14, rx=10) + atm.brillo(uid + "v", 625, 590, 180, 180, "#ffc060", 0.75)
    medio += casa
    asustada = POSES["de_pie"].con(brazo_a=((34, 30), (164, 40)), brazo_b=((34, 30), (164, 40)), mano_a="puno",
                                   mano_b="puno")
    ash = Actor(ASHLEY, asustada.con(cabeza_giro=-16), Vista(giro=0), "miedo", (-0.8, 0.3), borde="#ffc060", luz=1,
                parpadeos=(1.0,), claves=[(0.8, {}), (1.4, {"pose": asustada.con(cabeza_giro=18), "mirada": (0.8, 0.4)}),
                                              (2.3, {}), (2.8, {"pose": asustada.con(cabeza_baja=-4), "mirada": (0, 0)})])
    enc = Encuadre(625, 1205, 0.92)
    ventana = (f'<defs><clipPath id="{uid}ven"><rect x="460" y="420" width="330" height="330"/></clipPath></defs>'
               f'<g clip-path="url(#{uid}ven)">{Plano(uid + "as", dur)._actor(0, ash, enc)}</g>')
    rejas = "".join(r(x, 416, 16, 340, "#3a3a42", 5, rx=7) for x in (474, 760))
    rejas += r(452, 734, 346, 24, "#3a3a42", 5, rx=8) + r(440, 752, 370, 34, "#6a4a30", 7)
    rejas += "".join(r(x, 416, 11, 330, "#3a3a42", 4, rx=5) for x in (536, 706))
    cartel = (r(236, 560, 24, 400, "#5a3a22", 6) + p_("M 130 488 H 380 L 426 540 L 380 592 H 130 Z", "#c9a266", 8)
              + texto(264, 560, "ESPAÑA", 56, "#3a2414"))
    alde = POSES["de_pie"].con(brazo_b=((24, 24), (16, 76)), mano_b="puno", mano_a="puno", cabeza_baja=8)
    guardia = Actor(ALDEANO, alde, Vista(giro=28), "furia", (0.5, 0), borde="#f4e6a8", luz=-1, parpadeos=(2.2,),
                    claves=[(1.8, {}), (2.4, {"pose": alde.con(cabeza_giro=-30), "mirada": (-0.5, 0)})])
    enc_g = Encuadre(250, 1300, 0.86)
    mano = enc_g.punto(guardia.esqueleto().marca("mano_b"))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=ventana + rejas + cartel,
                 actores=[(horca(mano[0] + 6, mano[1], 1.0, 4), None), (guardia, enc_g)],
                 delante=cuervo(300, 330, 0.8, 0) + cuervo(420, 280, 0.55, 0.2),
                 atmosfera=atm.niebla(uid, 7, 1180, "#e8dca0", 0.46, 6),
                 vineta=0.62, foco=(625, 620), t_foto=2.7)


def S014():
    """Primerísimo: los ojos rojos del aldeano y la Plaga detrás."""
    uid, dur = "S014", DUR["S014"]
    fondo, medio = pueblo(uid, 960, 23)
    escena = esc.desenfocar(esc.Capas(fondo, medio, ""), uid, 9)
    base = POSES["de_pie"].con(cabeza_baja=12)
    ald = Actor(ALDEANO, base, Vista(giro=10), "neutral", (0, 0), borde="#c060ff", luz=1, parpadeos=(),
                claves=[(0.4, {}), (0.9, {"pose": base.con(cabeza_ladeo=-12, cabeza_baja=16), "expresion": "furia"}),
                        (2.2, {}), (2.55, {"pose": base.con(cabeza_ladeo=6, cabeza_baja=8), "expresion": RUGIDO})])
    enc = encuadrar("primerisimo", ald.esqueleto(), x=500, ajuste=0.74, dy=250)
    bicho = g(plaga(806, 620, 1.0, 0.2, uid + "pl"), transforma("translate", [0.9, 1.6], ["260 220", "0 0"], dur, LLEGA))
    bicho = aparece(bicho, 0.9, 0.1)
    return Plano(uid, dur, escena, actores=[(ald, enc)], delante=bicho,
                 mover=ciclo("translate", ["0 0", "4 -2", "-4 2", "0 0"], 0.5),
                 atmosfera=atm.niebla(uid, 8, 1300, "#b88aff", 0.35, 5) + atm.polvo(17, 26, "#d8a8ff", 300, 1200, 0.8),
                 rotulos=[rotulo("LAS PLAGAS", 310, 90, caja="#8a3fa8", t=1.6)],
                 vineta=0.74, foco=(500, 700), t_foto=2.0)


def S015():
    """Contrapicado: tres aldeanos colgados de hilos, moviéndose a la vez."""
    uid, dur = "S015", DUR["S015"]
    fondo = (grad(uid + "c", [(0, "#1c0c2e"), (0.55, "#54406a"), (1, "#a89a68")])
             + r(X0, -100, X1 - X0, 1200, f"url(#{uid}c)") + atm.brillo(uid + "g", 512, 280, 520, 340, "#c060ff", 0.55)
             + castillo(512, 1010, 0.7, "#3a2c48", "#c9a040"))
    medio = suelo(1060, "#4a4034", "#6a5c44")
    # la mano que mueve los hilos, con manga de la secta
    mano = (f'<path d="M 250 -120 L 440 250 H 590 L 780 -120 Z" fill="{MORADO}" stroke="{TINTA}" stroke-width="10"/>'
            f'<rect x="420" y="228" width="190" height="42" rx="12" fill="#d9a93c" stroke="{TINTA}" stroke-width="8"/>'
            f'<path d="M 440 270 C 420 330 440 372 468 360 L 476 320 C 480 390 516 396 524 328 C 534 396 570 392 568 322 '
            f'C 590 366 624 344 588 270 Z" fill="#c7b4b0" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"/>')
    cruz = r(250, 372, 524, 34, "#8a5a34", 8, rx=14) + r(492, 340, 40, 100, "#8a5a34", 8, rx=14)
    control = g(mano + cruz, ciclo("rotate", ["-4 512 300", "4 512 300", "-4 512 300"], 1.2))
    actores, hilos = [], ""
    brinco = ["0 0", "0 -24", "0 0", "0 -14", "0 0"]
    for i, (p, x, y, s, giro) in enumerate(((ALDEANA, 225, 1215, 0.72, 16), (ALDEANO_B, 800, 1215, 0.72, -16),
                                            (ALDEANO, 512, 1290, 0.82, 0))):
        base = POSES["de_pie"].con(brazo_a=((76, 20), (30, 20)), brazo_b=((34, 20), (130, 20)), mano_a="relajada",
                                   mano_b="abierta", cabeza_ladeo=14, pierna_a=((16, 0), (4, 0)))
        otra = base.con(brazo_a=((34, 20), (130, 20)), brazo_b=((76, 20), (30, 20)), cabeza_ladeo=-14,
                        pierna_a=((5, 0), (2, 0)), pierna_b=((16, 0), (4, 0)))
        a = Actor(p, base, Vista(giro=giro, picado=-10), "neutral", (0, 0), fase=i * 0.3, parpadeos=(), respira=False,
                  borde="#c060ff", luz=1, claves=[(0.45, {"pose": otra}), (0.9, {"pose": base}),
                                                  (1.35, {"pose": otra}), (1.8, {"pose": base}),
                                                  (2.25, {"pose": otra})])
        enc = Encuadre(x, y, s)
        esq = a.esqueleto(dict(pose=base))
        esq2 = a.esqueleto(dict(pose=otra))
        for marca, dx in (("mano_a", -30), ("cabeza", 0), ("mano_b", 30)):
            p1, p2 = enc.punto(esq.marca(marca)), enc.punto(esq2.marca(marca))
            if marca == "cabeza":
                p1, p2 = (p1[0], p1[1] - 100 * s), (p2[0], p2[1] - 100 * s)
            x_arriba = 512 + (x - 512) * 0.74 + dx * 1.4
            d1 = f"M {f(x_arriba)} 400 L {f(p1[0])} {f(p1[1])}"
            d2 = f"M {f(x_arriba)} 400 L {f(p2[0])} {f(p2[1])}"
            anim = anima("d", [0, 0.45, 0.9, 1.35, 1.8, 2.25], [d1, d2, d1, d2, d1, d2], dur)
            hilos += (f'<path d="{d1}" fill="none" stroke="{TINTA}" stroke-width="8" opacity="0.7">{anim}</path>'
                      f'<path d="{d1}" fill="none" stroke="#f4e9ff" stroke-width="3.5">{anim}</path>')
        actores.append((a, enc))
    mover = ciclo("translate", brinco, 1.2)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=actores, delante=hilos, mover=mover,
                 detras=control, atmosfera=atm.niebla(uid, 14, 1200, "#d8c8a0", 0.4, 5),
                 vineta=0.66, foco=(512, 620), t_foto=1.8)


def baculo(x, y, s=1.0):
    out = (f'<path d="M 0 300 V -250" stroke="{TINTA}" stroke-width="34" stroke-linecap="round"/>'
           f'<path d="M 0 300 V -250" stroke="#6a4a2a" stroke-width="18" stroke-linecap="round"/>'
           f'<path d="M 0 -240 C -80 -260 -78 -370 0 -384 C 44 -390 70 -360 66 -330" fill="none" stroke="{TINTA}" stroke-width="34" stroke-linecap="round"/>'
           f'<path d="M 0 -240 C -80 -260 -78 -370 0 -384 C 44 -390 70 -360 66 -330" fill="none" stroke="#d9a93c" stroke-width="17" stroke-linecap="round"/>'
           + atm.brillo("bac" + str(int(x)), 4, -312, 100, 100, "#e060ff", 0.85)
           + circ(4, -312, 30, "#c94adf", 7) + circ(-4, -320, 8, "#ffffff"))
    return en(x, y, out, s)


def presidente(uid, x, y, s):
    p = Personaje("presidente", pelo=("raya", "#c9c6c0"), superior="traje", color="#2c3a5e", mandibula="cuadrada")
    out = (f'<rect x="-150" y="-190" width="300" height="380" rx="12" fill="#d9a93c" stroke="{TINTA}" stroke-width="10"/>'
           f'<defs><clipPath id="{uid}pr"><rect x="-120" y="-160" width="240" height="268"/></clipPath></defs>'
           f'<g clip-path="url(#{uid}pr)">{r(-120, -160, 240, 268, "#7a8ab0")}'
           f'<path d="M -130 130 C -120 30 -56 40 0 40 C 56 40 120 30 130 130 Z" fill="#2c3a5e" stroke="{TINTA}" stroke-width="7"/>'
           f'<path d="M -28 42 L 0 116 L 28 42 Z" fill="#eef0f4"/><path d="M -9 46 H 9 L 14 108 H -14 Z" fill="#b0202c"/>'
           + en(0, -30, escribir([cara.cabeza(p, 0.0, "neutral", (0, 0), uid + "pc", 7, -1)]), 0.82) + "</g>"
           + r(-120, -160, 240, 268, "none", 6) + r(-134, 118, 268, 56, "#2a1c10", 5, rx=8)
           + texto(0, 157, "PRESIDENTE", 34, "#f4e2a8"))
    return en(x, y, out, s)


def S016():
    """El líder de la secta: la muestra del parásito y el presidente atado a sus hilos."""
    uid, dur = "S016", DUR["S016"]
    fondo = (grad(uid + "c", [(0, "#12061f"), (1, "#3a1a4a")]) + r(X0, -100, X1 - X0, H + 200, f"url(#{uid}c)"))
    for x in (130, 470, 900):
        fondo += p_(f"M {x - 90} 900 V 380 Q {x - 90} 250 {x} 200 Q {x + 90} 250 {x + 90} 380 V 900 Z", "#1c0c2a", 10, "#5a3a6a")
    for i, x in enumerate((300, 940)):
        fondo += (atm.brillo(f"{uid}v{i}", x, 780, 150, 190, "#ffb040", 0.7) + r(x - 14, 800, 28, 120, "#d8cfae", 5)
                  + fuego(x, 802, 0.3, i))
    medio = suelo(1100, "#1e0f2a", "#3a2450")
    cuadro = g(presidente(uid, 770, 660, 0.94), transforma("translate", [1.6, 2.3], ["360 0", "0 0"], dur, LLEGA))
    hilos = "".join(f'<path d="M {a} 280 L {b} {c}" stroke="#e8c8ff" stroke-width="5" fill="none"/>'
                    for a, b, c in ((720, 690, 500), (770, 772, 484), (820, 854, 500)))
    hilos += r(690, 254, 160, 30, "#8a5a34", 7, rx=12)
    hilos = aparece(g(hilos, ciclo("translate", ["0 0", "7 0", "-7 0", "0 0"], 1.1)), 2.4, 0.3)
    medio += aparece(cuadro, 1.6, 0.1) + hilos
    # «infectarla»: la foto de Ashley, el objetivo, aparece antes que la del padre
    ella = g(foto_ashley(uid, 330, 338, 0.68, -7), entra(0.5, -420, 0, dur))
    medio += aparece(ella, 0.5, 0.1)
    pose = POSES["de_pie"].con(brazo_a=((34, 20), (22, 70)), mano_a="puno", brazo_b=((40, 34), (60, 96)), mano_b="sujeta",
                               cabeza_baja=10)
    jefe = Actor(SECTARIO, pose, Vista(giro=16, picado=-10), "desprecio", (0.1, 0.1), borde="#e060ff", luz=1,
                 parpadeos=(1.3,), claves=[(0.9, {}), (1.5, {"pose": pose.con(cabeza_giro=18, cabeza_baja=14),
                                                             "expresion": TIBURON, "mirada": (0.8, 0)})])
    enc = Encuadre(366, 1360, 1.12)
    esq = jefe.esqueleto()
    ma, mb = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    frasco = (atm.brillo(uid + "fr", 0, -20, 110, 130, "#d060ff", 0.8)
              + f'<rect x="-44" y="-96" width="88" height="138" rx="30" fill="#bfe8ff" fill-opacity="0.45" stroke="{TINTA}" stroke-width="8"/>'
              + f'<rect x="-30" y="-122" width="60" height="30" rx="8" fill="#8a8fa0" stroke="{TINTA}" stroke-width="7"/>'
              + plaga(0, -24, 0.3, 0.1, uid + "pf"))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(baculo(ma[0] - 56, ma[1] - 10, 1.05), None, entra(0, 0, 100, dur)),
                          (jefe, enc, entra(0, 0, 100, dur))],
                 delante=g(en(mb[0] + 18, mb[1] - 14, frasco, 1.0, 8), entra(0, 0, 100, dur)),
                 atmosfera=atm.niebla(uid, 18, 1220, "#a860d0", 0.4, 5) + atm.polvo(25, 30, "#e0a8ff", 300, 1200, 0.8),
                 vineta=0.68, foco=(400, 680), t_foto=3.6)


def venas(x, y, s, lado, t):
    d = (f"M 0 0 L {24 * lado} -26 L {18 * lado} -60 M {24 * lado} -26 L {56 * lado} -36 M 6 -10 L {44 * lado} 4 L {70 * lado} -4")
    return aparece(en(x, y, f'<path d="{d}" fill="none" stroke="#7a2aa0" stroke-width="10" stroke-linecap="round" '
                            f'stroke-linejoin="round" stroke-dasharray="90" stroke-dashoffset="90">'
                            f'<animate attributeName="stroke-dashoffset" begin="{f(t)}s" dur="0.8s" fill="freeze" values="90;0"/></path>', s), t, 0.1)


def S017():
    """Pantalla partida en diagonal: Leon y Ashley notan el parásito."""
    uid, dur = "S017", DUR["S017"]
    izq = f"M {X0} -100 H 560 L 464 {H + 100} H {X0} Z"
    der = f"M 560 -100 H {X1} V {H + 100} H 464 Z"
    fondo = (grad(uid + "a", [(0, "#1e2a1e"), (1, "#6a6a38")]) + p_(izq, f"url(#{uid}a)")
             + grad(uid + "b", [(0, "#2a1038"), (1, "#7a3a6a")]) + p_(der, f"url(#{uid}b)")
             + atm.brillo(uid + "l", 260, 640, 320, 430, "#d8e870", 0.35)
             + atm.brillo(uid + "r", 780, 640, 320, 430, "#e060ff", 0.35))
    base = POSES["de_pie"]
    leon = Actor(LEON04, base, Vista(giro=16), "neutral", (0.2, 0), borde="#b060ff", luz=1, parpadeos=(0.6,),
                 claves=[(0.35, {}), (0.9, {"pose": base.con(cabeza_baja=14, cabeza_ladeo=-9), "expresion": "dolor"}),
                         (2.0, {"pose": base.con(cabeza_baja=8, cabeza_ladeo=-4)})])
    ash = Actor(ASHLEY, base, Vista(giro=-16), "neutral", (-0.2, 0), borde="#b060ff", luz=-1, fase=0.6,
                parpadeos=(0.9,), claves=[(0.7, {}),
                                          (1.25, {"pose": base.con(cabeza_baja=6, cabeza_ladeo=9), "expresion": "miedo"}),
                                          (2.2, {"pose": base.con(cabeza_baja=10, cabeza_ladeo=6)})])
    enc_l = Encuadre(312, 1700, 1.52)
    enc_a = Encuadre(734, 1715, 1.54)
    corte = lambda ident, d, c: (f'<defs><clipPath id="{ident}"><path d="{d}"/></clipPath></defs>'
                                 f'<g clip-path="url(#{ident})">{c}</g>')
    pl = Plano(uid + "x", dur)
    gente = (corte(uid + "ci", izq, g(pl._actor(0, leon, enc_l), entra(0, -120, 0, dur)))
             + corte(uid + "cd", der, g(pl._actor(1, ash, enc_a), entra(0.1, 120, 0, dur))))
    raya = p_(f"M 560 -100 L 464 {H + 100}", borde=22, color=TINTA) + p_(f"M 560 -100 L 464 {H + 100}", borde=9, color="#d060ff")
    marcas = venas(212, 862, 0.95, 1, 1.0) + venas(830, 872, 0.95, -1, 1.35)
    ojos_rojos = aparece(destello(1.6, "#8a20b0", 0.35, 0.6), 0)
    bicho = plaga(512, 330, 0.72, 0.3, uid + "pl")
    bicho = g(bicho, entra(0.2, 0, -260, dur))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(gente + raya + marcas, None)], delante=bicho,
                 atmosfera=atm.polvo(27, 36, "#d8a8ff", 300, 1300, 0.8) + ojos_rojos,
                 vineta=0.64, foco=(512, 700), t_foto=2.3)


def S018():
    """General: la máquina arranca el parásito a Ashley; Leon maneja la palanca."""
    uid, dur = "S018", DUR["S018"]
    fondo, medio = laboratorio(uid, 1050, "#14283a")
    maquina = (r(130, 290, 70, 760, "#4a5068", 8, rx=16) + r(540, 290, 70, 760, "#4a5068", 8, rx=16)
               + r(110, 250, 520, 90, "#656d8a", 9, rx=30) + r(316, 336, 108, 80, "#8a92b0", 8, rx=12)
               + p_("M 300 416 H 440 L 412 462 H 328 Z", "#c9ced8", 8)
               + r(150, 1010, 440, 80, "#656d8a", 9, rx=20)
               + r(244, 660, 252, 350, "#333a54", 9, rx=40))
    for i, y in enumerate(range(420, 940, 90)):
        maquina += circ(165, y, 14, "#4affd0", 4, extra=f'<animate attributeName="opacity" dur="0.6s" begin="{-i * 0.1}s" repeatCount="indefinite" values="1;0.2;1"/>')
        maquina += circ(575, y, 14, "#4affd0", 4, extra=f'<animate attributeName="opacity" dur="0.6s" begin="{-i * 0.13}s" repeatCount="indefinite" values="0.2;1;0.2"/>')
    medio += maquina
    haz = (f'<path d="M 344 462 H 396 L 470 830 H 270 Z" fill="#7affee" opacity="0.12">'
           f'<animate attributeName="opacity" dur="0.3s" repeatCount="indefinite" values="0.16;0.06;0.16"/></path>')
    haz = aparece(haz + atm.brillo(uid + "hz", 370, 680, 180, 300, "#7affee", 0.12), 0.35, 0.2)
    sent = POSES["sentado"].con(cabeza_baja=-10, mano_a="puno", mano_b="puno")
    ash = Actor(ASHLEY, sent, Vista(giro=0), "dolor", (0, 0), borde="#7affee", luz=1, parpadeos=(),
                claves=[(1.5, {}), (2.1, {"pose": sent.con(cabeza_baja=2), "expresion": "sorpresa", "mirada": (0, -0.7)})])
    bicho = g(plaga(370, 560, 0.62, 0.0, uid + "pl"),
              transforma("translate", [0, 0.6, 1.7], ["0 300", "0 280", "0 -50"], dur, SUAVE))
    bicho = aparece(bicho, 0.7, 0.2)
    palanca_pose = POSES["de_pie"].con(brazo_a=((30, 50), (60, 80)), mano_a="puno", brazo_b=((10, 4), (8, 14)),
                                       cabeza_giro=-10)
    leon = Actor(LEON04, palanca_pose.con(brazo_a=((100, 20), (140, 30))), Vista(giro=-30), "determinacion", (-0.6, 0),
                 borde="#7affee", luz=-1, claves=[(0.1, {}), (0.55, {"pose": palanca_pose})], parpadeos=(1.8,))
    enc_l = Encuadre(815, 1265, 0.82)
    mano = enc_l.punto(leon.esqueleto().marca("mano_a"))
    consola = r(650, 960, 180, 260, "#4a5068", 9, rx=18) + circ(700, 1010, 16, "#ff4a3a", 5) + circ(760, 1010, 16, "#ffd23a", 5)
    pal = (f'<path d="M 690 970 L {f(mano[0])} {f(mano[1])}" stroke="{TINTA}" stroke-width="28" stroke-linecap="round"/>'
           f'<path d="M 690 970 L {f(mano[0])} {f(mano[1])}" stroke="#c9ced8" stroke-width="13" stroke-linecap="round"/>'
           + circ(mano[0], mano[1], 30, "#d3202c", 7))
    tiembla = ciclo("translate", ["0 0", "5 0", "-5 1", "0 0"], 0.16)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(ash, Encuadre(370, 1140, 0.82), tiembla), (consola + pal, None), (leon, enc_l)],
                 delante=haz + bicho, atmosfera=destello(1.7, "#c8fff4", 0.6, 0.5) + atm.polvo(29, 30, "#a8ffe8", 300, 1200, 0.8),
                 vineta=0.66, foco=(420, 650), t_foto=1.5)


def S019():
    """Gran general: amanecer, el castillo arde y los dos se van en moto de agua."""
    uid, dur = "S019", DUR["S019"]
    fondo = (grad(uid + "c", [(0, "#3a5a9a"), (0.5, "#f08a6a"), (1, "#ffe09a")])
             + r(X0, -100, X1 - X0, 1000, f"url(#{uid}c)")
             + atm.brillo(uid + "s", 790, 860, 420, 320, "#fff0b0", 0.9) + circ(790, 850, 96, "#fff3c0"))
    medio = (p_(f"M {X0} 880 L 40 700 Q 200 610 400 720 L 500 880 Z", "#4a3450", 8)
             + atm.humo(uid + "h1", 230, 440, "#3a2438", 7, 420, 3.2, 1.8)
             + castillo(240, 690, 0.66, "#3a2444")
             + atm.brillo(uid + "ex", 240, 560, 260, 240, "#ff8a2a", 0.85)
             + fuego(150, 560, 0.9, 1) + fuego(300, 640, 0.75, 2) + fuego(230, 440, 0.6, 3))
    mar = grad(uid + "m", [(0, "#c97a6a"), (0.2, "#3a6a9a"), (1, "#16304e")]) + r(X0, 870, X1 - X0, 800, f"url(#{uid}m)")
    mar += p_(f"M {X0} 870 H {X1}", borde=6)
    rnd = random.Random(19)
    olas = ""
    for i in range(46):
        y = rnd.uniform(890, 1480)
        x = rnd.uniform(-100, 1100)
        k = (y - 840) / 400
        olas += p_(f"M {f(x)} {f(y)} q {f(30 * k)} {f(-12 * k)} {f(64 * k)} 0", borde=f(5 * k + 2), color="#bfe0f4", op=0.7)
    mar += g(olas, ciclo("translate", ["0 0", "-60 0", "0 0"], 2.6))
    medio += mar
    # la moto de agua con los dos encima
    sent = POSES["sentado"]
    conduce = sent.con(brazo_a=((12, 40), (6, 80)), brazo_b=((12, 40), (6, 80)), mano_a="puno", mano_b="puno", torso=8)
    abraza = sent.con(brazo_a=((20, 56), (-14, 92)), brazo_b=((74, 20), (170, 20)), mano_b="abierta", torso=8,
                      cabeza_ladeo=-8)
    ash = Actor(ASHLEY, sent, Vista(giro=34), "feliz", (0.3, 0), borde="#ffd080", luz=1, fase=0.5,
                claves=[(0.6, {}), (1.3, {"pose": abraza})])
    leon = Actor(LEON04, conduce, Vista(giro=42), SONRISA, (0.4, 0), borde="#ffd080", luz=1, parpadeos=(2.1,))
    casco = (f'<path d="M -330 -20 C -300 -120 -200 -130 -60 -120 L 80 -130 L 130 -200 L 190 -200 L 200 -130 C 300 -110 370 -70 420 -36 '
             f'C 350 50 250 70 -240 66 Z" fill="#d3303a" stroke="{TINTA}" stroke-width="10" stroke-linejoin="round"/>'
             f'<path d="M -300 -24 C -120 -50 150 -50 380 -30" fill="none" stroke="#f4f2ee" stroke-width="22" stroke-linecap="round"/>'
             f'<path d="M 130 -196 L 108 -252 M 92 -252 H 140" stroke="{TINTA}" stroke-width="20" stroke-linecap="round"/>')
    casco = en(520, 1140, casco, 0.94)
    estela = ""
    for i in range(16):
        ex, ey, rr = 190 - i * 24, 1150 + (i % 3) * 14 - i * 3, 24 + (i % 4) * 9
        estela += circ(ex, ey, rr, "#eaf8ff", 0, 0.85,
                       f'<animate attributeName="r" dur="0.5s" begin="{-i * 0.07}s" repeatCount="indefinite" values="{rr * 0.5};{rr * 1.3};{rr * 0.5}"/>')
    avanza = (transforma("translate", [0, 2.4], ["-380 -20", "0 0"], dur, "0.15 0.7 0.3 1")
              + ciclo("translate", ["0 0", "0 -16", "0 0"], 0.7, suma=True))
    espuma = "".join(circ(x, 1178 + (x % 3) * 6, 26 + x % 17, "#eaf8ff", 0, 0.9) for x in range(260, 900, 52))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(estela, None), (ash, Encuadre(385, 1150, 0.8), avanza),
                          (leon, Encuadre(600, 1160, 0.88), avanza), (casco, None, avanza), (espuma, None, avanza)],
                 atmosfera=atm.polvo(33, 30, "#ffe9b0", 300, 1200, 0.8),
                 vineta=0.46, foco=(512, 750), t_foto=3.3)


def S020():
    """Primer plano final: Leon señala a quien mira; los dos tiempos a su espalda."""
    uid, dur = "S020", DUR["S020"]
    izq = f"M {X0} -100 H 512 V {H + 100} H {X0} Z"
    der = f"M 512 -100 H {X1} V {H + 100} H 512 Z"
    f98, m98 = cielo98(uid + "n", 1000, 71)
    f04, m04 = pueblo(uid + "p", 1000, 31)
    z = silueta(fijo(ZOMBI, POSES["manos_arriba"].con(cabeza_ladeo=16), 130, 1250, 0.76, uid + "z", 20, ZOMBIE_CARA),
                "#0a0d24", uid + "z")
    a = fijo(ALDEANO_B, HORCA_POSE, 905, 1265, 0.74, uid + "a", -22, "furia")
    fondo = (f'<defs><clipPath id="{uid}i"><path d="{izq}"/></clipPath><clipPath id="{uid}d"><path d="{der}"/></clipPath></defs>'
             f'<g clip-path="url(#{uid}i)">{f98}{m98}{g(z, vaiven(8, 4, 1.4))}</g>'
             f'<g clip-path="url(#{uid}d)">{f04}{m04}{horca(975, 1040, 0.9, 6)}{g(a, vaiven(7, 4, 1.7, 0.4))}</g>'
             + p_("M 512 -100 V 1700", borde=14, color=TINTA))
    base = POSES["de_pie"].con(brazo_a=((12, 4), (8, 12)), mano_a="puno", cabeza_baja=8, cabeza_ladeo=-3)
    senala = base.con(cabeza_baja=5, cabeza_ladeo=4, torso=4)
    leon = Actor(LEON04, base, Vista(giro=-8), "determinacion", (0, 0), borde="#ffe0a0", luz=-1, parpadeos=(1.9,),
                 claves=[(0.25, {}), (0.85, {"pose": senala, "expresion": SONRISA})])
    enc = encuadrar("primer", leon.esqueleto(), x=465, ajuste=0.72, dy=220)
    mano = g(mano_que_apunta(0, 0, 1.0, LEON04.piel, LEON04.color),
             transforma("translate", [0, 0.3, 0.8], ["1010 1400", "960 1330", "720 1050"], dur, LLEGA))
    mano = g(mano, ciclo("translate", ["0 0", "-8 -10", "0 0"], 1.1))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(leon, enc)], delante=mano,
                 atmosfera=atm.polvo(37, 34, "#ffd0a0", 300, 1300, 0.8),
                 rotulos=[rotulo("¿Y TÚ?", 320, 108, t=0.5)],
                 vineta=0.66, foco=(512, 700), t_foto=2.2)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

def _lamina(uid, cuerpo, color, sombras):
    suelos = "".join(f'<ellipse cx="{x}" cy="1310" rx="{rx}" ry="30" fill="#05040f" opacity="0.18"/>' for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{color}"/>{suelos}{cuerpo}</svg>')


def hoja_personaje(nombre):
    pie = POSES["de_pie"]
    uid = "hoja" + nombre
    if nombre == "leon":
        cuerpo = (fijo(LEON98, pie, 290, 1300, 1.12, uid + "a", 8, "determinacion")
                  + fijo(LEON04, pie, 735, 1300, 1.12, uid + "b", -8, SONRISA)
                  + texto(290, 1420, "1998", 60, "#1c2746") + texto(735, 1420, "2004", 60, "#5a3a22"))
        return _lamina(uid, cuerpo, "#eef0f4", ((290, 190), (735, 190)))
    cuerpo = ""
    if nombre == "claire":
        cuerpo = fijo(CLAIRE, pie, 512, 1300, 1.4, uid, 10, "determinacion")
    elif nombre == "ashley":
        cuerpo = fijo(ASHLEY, pie, 512, 1300, 1.38, uid, -8, "feliz")
    elif nombre == "zombi":
        pose = pie.con(brazo_a=((16, 62), (6, 84)), brazo_b=((20, 76), (8, 70)), mano_a="abierta", cabeza_ladeo=14, torso=8)
        cuerpo = fijo(ZOMBI, pose, 512, 1300, 1.36, uid, 22, ZOMBIE_CARA)
    elif nombre == "aldeano":
        enc_x, enc_y, s = 480, 1300, 1.34
        esq = rig.Esqueleto(ALDEANO, HORCA_POSE, Vista(giro=10))
        mx, my = esq.marca("mano_b")
        cuerpo = horca(enc_x + mx * s, enc_y + my * s, 1.5) + fijo(ALDEANO, HORCA_POSE, enc_x, enc_y, s, uid, 10, "furia")
    elif nombre == "sectario":
        pose = pie.con(brazo_a=((24, 24), (10, 74)), mano_a="puno")
        esq = rig.Esqueleto(SECTARIO, pose, Vista(giro=10))
        mx, my = esq.marca("mano_a")
        cuerpo = baculo(512 + mx * 1.3 - 80, 1300 + my * 1.3, 1.3) + fijo(SECTARIO, pose, 512, 1300, 1.3, uid, 10, "desprecio")
    return _lamina(uid, cuerpo, "#eef0f4", ((512, 250),))


HOJAS = ("leon", "claire", "ashley", "zombi", "aldeano", "sectario")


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
            print(k, "ok", flush=True)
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
