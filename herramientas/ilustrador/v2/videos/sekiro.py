"""
«Sekiro: la historia del Lobo»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/sekiro.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/sekiro.py S007 kuro hoja  # algo suelto

Salida: data/ilustraciones/sekiro_la_historia_del_lobo/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
Motivos: la bufanda roja hecha jirones, las hojas de otoño, los juncos y los pétalos.
"""
import copy
import json
import math
import random
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, suave, lerp, capsula,  # noqa: E402
                     transforma, ciclo, escribir, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "sekiro_la_historia_del_lobo"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-04" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path

ROJO = "#c0272d"
ROJO_OSC = "#7e1620"
ORO = "#d9a93a"
ACERO = "#c9d0de"
HIERRO = "#6b6f7e"
MADERA = "#9a6638"
MADERA_OSC = "#5e3a22"


# ================================================================ reparto

LOBO = Personaje("lobo", piel="#dca784", pelo=("engominado", "#75655a"), ojos="#3a2a22",
                 superior="shinobi", color="#736a62", interior="#b7a58a", pantalon="#4a3b30",
                 zapatos="#221b18", mandibula="cuadrada", corpulencia=1.02, barba="sombra",
                 accesorios=("coleta", "bufanda", "protesis", "vaina", "tajo_ojo"))
LOBO_MANCO = LOBO.con(accesorios=("coleta", "bufanda", "manco", "vaina", "tajo_ojo"))
# antes de perderlo, el brazo es de carne
LOBO_SANO = LOBO.con(accesorios=("coleta", "bufanda", "vaina", "tajo_ojo"))
LOBO_NINO = LOBO.con(nombre="lobo_nino", barba="", corpulencia=0.8, mandibula="redonda",
                     pelo=("engominado", "#5c4a40"), accesorios=("coleta",))
LOBO_ESCULTOR = LOBO.con(barba="completa", accesorios=("coleta", "protesis", "tajo_ojo", "arrugas"))
KURO = Personaje("kuro", piel="#f1cdb0", pelo=("raya", "#17131c"), ojos="#4a2e26", superior="kimono_k",
                 color="#f4efe2", interior="#d9a93a", pantalon="#c79a3c", zapatos="#3a2a24",
                 mandibula="redonda", corpulencia=0.84, accesorios=("mono_kuro",))
GENICHIRO = Personaje("genichiro", piel="#d29c7a", pelo=("engominado", "#15121a"), ojos="#3a2018",
                      superior="armadura", color="#24222e", interior="#8a2a34", pantalon="#1b1a22",
                      zapatos="#121016", mandibula="cuadrada", corpulencia=1.12,
                      accesorios=("coleta_alta", "cinta", "vaina"))
BUHO = Personaje("buho", piel="#c4946e", pelo=("melena", "#e8e6de"), ojos="#c98a1e", superior="buho",
                 color="#4a3c34", interior="#8a6a44", pantalon="#2e2622", zapatos="#1c1614",
                 mandibula="cuadrada", corpulencia=1.4, barba="completa",
                 accesorios=("mascara", "capa_plumas", "arrugas"))
ESCULTOR = Personaje("escultor", piel="#c08d68", pelo=("calvo", "#b9b4aa"), ojos="#4a3a30", superior="monje",
                     color="#8a6238", interior="#c9b48a", pantalon="#4e3c2c", zapatos="#2a1e16",
                     mandibula="redonda", corpulencia=1.0, barba="completa",
                     accesorios=("capucha", "arrugas", "manco"))
SOLDADO = Personaje("soldado", piel="#c99670", pelo=("corto", "#1a1418"), superior="armadura",
                    color="#7a2a2a", interior="#d9b05a", pantalon="#33242a", zapatos="#1d1718",
                    corpulencia=1.06, accesorios=("jingasa", "vaina"))
SOLDADO2 = SOLDADO.con(nombre="soldado2", piel="#b98460", barba="sombra")

SERENO = cara.Expresion(ceja_int=-10, ceja_ext=6, ceja_arco=5, parpado=0.16, parpado_ang=-0.2,
                        boca_ancho=22, comisura_a=2, comisura_b=2)
PAZ = cara.Expresion(ceja_int=-9, ceja_ext=2, ceja_arco=10, parpado=1.0, parpado_inf=0.45,
                     boca_ancho=30, comisura_a=-10, comisura_b=-10, boca_arriba=0, boca_abajo=6)
CERRADOS = cara.Expresion(ceja_int=0, ceja_ext=4, parpado=1.0, parpado_inf=0.4, boca_ancho=24,
                          comisura_a=4, comisura_b=4)
CODICIA = cara.Expresion(ceja_int=18, ceja_ext=-14, ceja_arco=2, parpado=0.3, parpado_ang=0.4,
                         parpado_inf=0.2, pupila=0.7, boca_ancho=34, ceno=1)


# ---------------------------------------------------------------- rasgos que la librería no trae

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna


def _camino(d, color, borde, op=1, **mas):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op, **mas)


def _linea(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _pelo_delante(p, psi, o):
    if "capucha" in p.accesorios:
        return G()
    return _pelo_delante_base(p, psi, o)


def _vaiven(d1, d2, per, fase=0.0):
    return (f'<animate attributeName="d" dur="{f(per)}s" begin="{f(-fase)}s" repeatCount="indefinite" '
            f'calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" '
            f'values="{d1};{d2};{d1}"/>')


def _pelo_detras(p, psi):
    s = math.sin(psi)
    ac = p.accesorios
    col = p.pelo[1]
    if "capucha" in ac:
        d = (f"M {f(-134 - 8 * s)} 132 C {f(-164)} -20 {f(-110)} -150 {f(8 * s)} -172 "
             f"C {f(110)} -150 {f(164)} -20 {f(134 - 8 * s)} 132 Q 0 180 {f(-134 - 8 * s)} 132 Z")
        return _camino(d, oscuro(p.color, 0.3), 7)
    if "coleta" in ac:                       # recogido, con la melena larga que vuela
        lado = -1 if s > 0.12 else 1
        def mata(v):
            return (f"M {f(lado * 30)} -108 C {f(lado * 120)} -130 {f(lado * 150)} -30 {f(lado * (168 + v))} {f(40 - v * .4)} "
                    f"C {f(lado * (178 + v))} 96 {f(lado * (210 + v))} 116 {f(lado * (232 + v * 1.4))} {f(128 - v)} "
                    f"C {f(lado * 176)} 150 {f(lado * 128)} 120 {f(lado * 118)} 76 L {f(lado * (112 + v * .5))} 132 "
                    f"C {f(lado * 74)} 96 {f(lado * 78)} 20 {f(lado * 40)} -40 Z")
        return G(N("path", d=mata(0), fill=oscuro(col, 0.12), stroke=TINTA, stroke_width=7,
                   stroke_linejoin="round", extra=_vaiven(mata(0), mata(30), 1.7)),
                 _camino("M -108 -20 C -126 60 -112 108 -82 118 L -60 30 Z M 108 -20 C 126 60 112 108 82 118 L 60 30 Z",
                         oscuro(col, 0.18), 6))
    if "coleta_alta" in ac:
        def cola(v):
            return (f"M -18 -118 C -40 -196 {f(60 + v)} -212 {f(122 + v)} -150 C {f(150 + v)} -116 {f(146 + v)} -70 "
                    f"{f(170 + v)} -44 C {f(116 + v * .5)} -56 100 -104 62 -116 Z")
        return N("path", d=cola(0), fill=col, stroke=TINTA, stroke_width=7, extra=_vaiven(cola(0), cola(18), 1.5))
    return _pelo_detras_base(p, psi)


def _mascara(p, psi, o):
    """Media máscara de búho: pico de hierro y plumas talladas; los ojos quedan libres."""
    s = math.sin(psi)
    nx = 76 * s
    sil = cara.silueta(psi, p.mandibula)
    x = lambda i, m=1.04: sil[i][0] * m
    d = (f"M {f(x(4))} 24 L {f(x(5))} 60 L {f(x(6))} {f(sil[6][1] + 4)} Q {f(nx + 50)} 110 {f(nx)} 112 "
         f"Q {f(nx - 50)} 110 {f(x(10))} {f(sil[10][1] + 4)} L {f(x(11))} 60 L {f(x(12, 1.0))} 24 "
         f"Q {f(nx - 48)} 16 {f(nx)} 30 Q {f(nx + 48)} 16 {f(x(4))} 24 Z")
    fr = 1 if math.cos(psi) > 0.2 else 0
    return G(
        _camino(d, "#4b352a", o * 1.2),
        _camino(f"M {f(nx - 30)} 22 Q {f(nx)} 8 {f(nx + 30)} 22 Q {f(nx + 24)} 66 {f(nx + 2)} 94 "
                f"Q {f(nx - 22)} 66 {f(nx - 30)} 22 Z", "#c7a15a", o, fr),
        _linea(f"M {f(nx + 2)} 30 L {f(nx + 2)} 80", "#8a6a30", o, fr),
        _linea(f"M {f(nx - 76)} 48 q 20 2 32 20 M {f(nx - 70)} 74 q 18 2 30 16 M {f(nx + 76)} 48 q -20 2 -32 20 "
               f"M {f(nx + 70)} 74 q -18 2 -30 16", "#8a6a4a", o * 1.2, fr))


def _capucha(p, psi, o):
    s = math.sin(psi)
    sil = cara.silueta(psi, p.mandibula)
    fuera = [(sil[i][0] * (1.22 if i in (12, 3, 4) else 1.14), sil[i][1] * 1.16 - 8) for i in (11, 12, 13, 0, 1, 2, 3, 4, 5)]
    cx = 60 * s
    dentro = [(sil[5][0] * .95, 58), (sil[4][0] * .92, -10), (cx + 62, -58), (cx, -48), (cx - 62, -58),
              (sil[12][0] * .92, -10), (sil[11][0] * .95, 58)]
    return G(N("path", d=suave(fuera + dentro, tension=0.55), fill=p.color, stroke=TINTA, stroke_width=o * 1.1,
               stroke_linejoin="round"),
             N("path", d=f"M {f(cx - 62)} -58 Q {f(cx)} -36 {f(cx + 62)} -58 Q {f(cx)} -70 {f(cx - 62)} -58 Z",
               fill=TINTA, opacity=0.45),
             _linea(f"M {f(cx * .5)} -152 Q {f(cx * .8)} -112 {f(cx)} -70", claro(p.color, 0.18), o))


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    col = p.pelo[1]
    out = [_accesorios_base(p, psi, o)]
    if "tajo_ojo" in ac:
        x, k, vis = cara._proy(-0.44, psi, 92)
        out.append(_linea(f"M {f(x - 6 * k)} -64 L {f(x + 10 * k)} 34", "#a0604c", o * 0.9, vis))
    if "arrugas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.45, psi, 88)
            out.append(_linea(f"M {f(x - 17 * k)} 23 q {f(17 * k)} 9 {f(34 * k)} 0", oscuro(p.piel, 0.36), o * 0.65, vis))
        out.append(_linea(f"M {f(cx - 34)} -68 q 34 -10 68 0", oscuro(p.piel, 0.3), o * 0.6, frente))
    if "coleta" in ac:
        x = -30 * s
        out.append(_camino(f"M {f(x - 26)} -110 C {f(x - 52)} -160 {f(x - 4)} -184 {f(x + 30)} -164 C {f(x + 52)} -144 {f(x + 40)} -118 {f(x + 22)} -108 Z", col, o))
        out.append(_linea(f"M {f(x - 30)} -118 Q {f(x)} -102 {f(x + 28)} -116", ROJO_OSC, o * 2.2))
        # mechones sueltos que caen a los lados
        for lado in (-1, 1):
            x0 = cx * .5 + lado * 82
            out.append(_camino(f"M {f(x0 - lado * 30)} -86 C {f(x0 + lado * 16)} -70 {f(x0 + lado * 20)} -10 {f(x0 + lado * 4)} 44 "
                               f"C {f(x0 + lado * 2)} 0 {f(x0 - lado * 8)} -46 {f(x0 - lado * 48)} -82 Z", col, o * .6))
    if "mono_kuro" in ac:
        x = -30 * s
        out.append(_camino(f"M {f(x - 30)} -112 C {f(x - 50)} -176 {f(x + 50)} -176 {f(x + 30)} -112 Z", col, o))
        out.append(_linea(f"M {f(x - 30)} -118 Q {f(x)} -102 {f(x + 30)} -118", ORO, o * 2.4))
        out.append(_camino(f"M {f(cx - 60)} -86 Q {f(cx - 20)} -40 {f(cx - 6)} -66 Q {f(cx + 22)} -40 {f(cx + 62)} -82 Q {f(cx)} -118 {f(cx - 60)} -86 Z", col, o * .6, frente))
    if "coleta_alta" in ac:
        out.append(_linea(f"M {f(-20 * s - 24)} -124 Q {f(-20 * s)} -110 {f(-20 * s + 24)} -124", ROJO, o * 2.4))
    if "cinta" in ac:
        out.append(_camino(f"M -100 -62 Q {f(cx * .4)} -92 100 -62 L 98 -42 Q {f(cx * .4)} -72 -98 -42 Z", "#e9e4da", o))
    if "mascara" in ac:
        out.append(_mascara(p, psi, o))
    if "capucha" in ac:
        out.append(_capucha(p, psi, o))
    if "jingasa" in ac:
        out.append(_camino(f"M -156 -48 Q {f(20 * s)} -204 156 -48 Q {f(20 * s)} -94 -156 -48 Z", "#2a2630", o * 1.2))
        out.append(_linea(f"M {f(12 * s)} -126 L {f(30 * s)} -84", ORO, o * 1.6))
        out.append(N("circle", cx=18 * s, cy=-104, r=15, fill=ROJO, stroke=TINTA, stroke_width=o))
    return G(*out)


def _xyz(esq, x, y, z):
    return esq.xy(esq._torso((x, y, z)))


def _poli(esq, puntos, color, o, **mas):
    q = [_xyz(esq, *p) for p in puntos]
    return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=color, stroke=TINTA,
             stroke_width=o, stroke_linejoin="round", **mas)


def _curva(esq, puntos, color, ancho, **mas):
    q = [_xyz(esq, *p) for p in puntos]
    return N("path", d=suave(q, cerrado=False), fill="none", stroke=color, stroke_width=ancho,
             stroke_linecap="round", stroke_linejoin="round", **mas)


def _falda(esq, color, o, largo, vuelo=1.0, pliegues=True):
    a = esq.p.corpulencia
    z = 1 if math.cos(math.radians(esq.vista.giro)) >= 0 else -1
    pts = [(-62 * a, 8, 26 * z), (0, 12, 50 * z), (62 * a, 8, 26 * z), (90 * a * vuelo, -largo, 24 * z),
           (30 * a, -largo - 12, 54 * z), (-30 * a, -largo - 12, 54 * z), (-90 * a * vuelo, -largo, 24 * z)]
    out = [_poli(esq, pts, color, o * 1.2)]
    if pliegues:
        for x in (-30, 30):
            out.append(_curva(esq, [(x * a, 6, 50 * z), (x * a * 1.3, -largo - 6, 54 * z)], oscuro(color, 0.45), o))
    return G(*out)


def _jirones(color, lado, largo, o, per, fase):
    """Una cola de bufanda rota que ondea desde (0,0) hacia `lado`."""
    def d(v):
        s = lado
        return (f"M 0 -16 C {f(s * largo * .3)} {f(-44 - v)} {f(s * largo * .62)} {f(14 + v)} {f(s * largo)} {f(-22 - v * 1.4)} "
                f"L {f(s * largo * .84)} {f(4 - v)} L {f(s * largo * 1.04)} {f(22 - v)} L {f(s * largo * .76)} {f(22 + v * .3)} "
                f"L {f(s * largo * .86)} {f(52 + v * .6)} C {f(s * largo * .56)} {f(42 + v)} {f(s * largo * .28)} {f(4 - v * .5)} 0 26 Z")
    return N("path", d=d(0), fill=color, stroke=TINTA, stroke_width=o, stroke_linejoin="round",
             extra=_vaiven(d(0), d(34), per, fase))


def _bufanda_cola(esq, o):
    lado = -1 if esq.vista.giro >= 0 else 1
    a = esq.p.corpulencia
    x, y = _xyz(esq, lado * 30 * a, 180, -30)
    return T("translate", f"{f(x)} {f(y)}",
             _jirones(ROJO_OSC, lado, 215, o, 1.25, 0.5),
             _jirones(ROJO, lado, 270, o, 1.6, 0.0))


def _bufanda_cuello(esq, o):
    a = esq.p.corpulencia
    fr = 1 if math.cos(math.radians(esq.vista.giro)) > -0.2 else 0
    out = []
    for h, col, gr in ((176, ROJO, 38), (148, ROJO_OSC, 24)):
        pts = [(192, -1.7), (h - 16, -0.7), (h - 24, 0.1), (h - 14, 0.9), (192, 1.7)]
        out.append(rig._trazo(esq, pts, TINTA, gr + 12))
        out.append(rig._trazo(esq, pts, col, gr))
    out.append(_poli(esq, [(24 * a, 158, 54), (58 * a, 152, 50), (66 * a, 78, 58), (46 * a, 96, 60), (34 * a, 66, 60)],
                     ROJO, o, opacity=fr))
    return G(*out)


def _plumas(esq, o, delante):
    """La capa del Búho: hileras de plumas en punta."""
    a = esq.p.corpulencia
    out = []
    if not delante:
        out.append(_poli(esq, [(-92 * a, 176, -20), (92 * a, 176, -20), (150 * a, -60, -50), (118 * a, -130, -50),
                               (80 * a, -96, -50), (40 * a, -160, -50), (0, -112, -50), (-40 * a, -160, -50),
                               (-80 * a, -96, -50), (-118 * a, -130, -50), (-150 * a, -60, -50)], "#382b28", o * 1.3))
        for x in (-110, -60, 60, 110):
            out.append(_curva(esq, [(x * a * .6, 150, -40), (x * a, -100, -50)], "#6a5448", o * 1.2))
        return G(*out)
    for lado in (-1, 1):
        for i, (x, y, col) in enumerate(((104, 126, "#4e3d34"), (80, 148, "#6a5446"), (56, 166, "#8a7060"), (32, 178, "#a89078"))):
            out.append(_poli(esq, [(lado * (x - 34) * a, y + 26, 46), (lado * (x + 18) * a, y + 18, 30),
                                   (lado * (x + 26) * a, y - 52, 34), (lado * (x + 2) * a, y - 24, 52),
                                   (lado * (x - 6) * a, y - 64, 54), (lado * (x - 22) * a, y - 18, 56)], col, o * .8))
    return G(*out)


def _torso(esq, uid, o, luz):
    p = esq.p
    t = p.superior
    base = _torso_base(esq, uid, o, luz)
    a = p.corpulencia
    ac = p.accesorios
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > -0.1 else 0
    antes, hijos = [], []
    if "capa_plumas" in ac:
        antes.append(_plumas(esq, o, False))
    if "vaina" in ac:                                    # la vaina, cruzada por detrás
        q0, q1 = _xyz(esq, -40 * a, 6, -40), _xyz(esq, -186 * a, -100, -60)
        antes.append(_linea(f"M {f(q0[0])} {f(q0[1])} L {f(q1[0])} {f(q1[1])}", TINTA, 28))
        antes.append(_linea(f"M {f(q0[0])} {f(q0[1])} L {f(q1[0])} {f(q1[1])}", "#3a1e1c", 16))
    if "bufanda" in ac:
        antes.append(_bufanda_cola(esq, o))
    if t == "shinobi":
        antes.append(_falda(esq, p.color, o, 112, 0.9))
        hijos.append(rig._forma(esq, [(188, -1.1), (150, -0.2), (100, -0.5), (14, -0.9), (10, -1.5), (150, -1.4)], "#6b4c36", o))
        hijos.append(rig._forma(esq, [(188, 1.1), (150, 0.2), (100, 0.5), (14, 0.9), (10, 1.5), (150, 1.4)], "#6b4c36", o))
        hijos.append(rig._trazo(esq, [(196, -0.7), (140, 0.0), (80, 0.35)], p.interior, 14))
        hijos.append(rig._trazo(esq, [(196, 0.7), (160, 0.22), (140, 0.0)], p.interior, 12))
        hijos.append(rig._trazo(esq, [(176, -1.2), (90, -0.2), (16, 0.9)], "#38291e", 16))
        hijos.append(rig._trazo(esq, [(10, -1.55), (4, 0), (10, 1.55)], TINTA, 34))
        hijos.append(rig._trazo(esq, [(10, -1.55), (4, 0), (10, 1.55)], "#4a3626", 24))
        q = _xyz(esq, -34 * a, -4, 52)
        hijos.append(N("circle", cx=q[0], cy=q[1], r=15, fill=MADERA, stroke=TINTA, stroke_width=o * .7, opacity=frente))
    elif t == "kimono_k":
        antes.append(_falda(esq, p.color, o, 170, 0.66, False))
        for s in (-1, 1):
            antes.append(_curva(esq, [(s * 50 * a, -150, 44), (s * 20 * a, -176, 50)], ORO, o * 2.6))
        hijos.append(rig._trazo(esq, [(196, -0.75), (130, 0.0), (50, 0.55)], TINTA, 26))
        hijos.append(rig._trazo(esq, [(196, -0.75), (130, 0.0), (50, 0.55)], p.interior, 17))
        hijos.append(rig._trazo(esq, [(196, 0.75), (150, 0.25), (130, 0.0)], p.interior, 15))
        hijos.append(rig._trazo(esq, [(24, -1.55), (18, 0), (24, 1.55)], TINTA, 50))
        hijos.append(rig._trazo(esq, [(24, -1.55), (18, 0), (24, 1.55)], p.interior, 40))
        hijos.append(rig._trazo(esq, [(22, -1.5), (16, 0), (22, 1.5)], ROJO, 8))
    elif t == "armadura":
        antes.append(_falda(esq, p.color, o, 112))
        hijos.append(rig._forma(esq, [(176, -0.85), (162, 0), (176, 0.85), (130, 1.3), (20, 1.15), (6, 0), (20, -1.15), (130, -1.3)], p.color, o * 1.3))
        for h in (128, 96, 64, 34):
            hijos.append(rig._trazo(esq, [(h, -1.2), (h - 6, 0), (h, 1.2)], "#55536a", o * 1.6))
            for lat in (-0.6, 0, 0.6):
                hijos.append(rig._trazo(esq, [(h - 10, lat), (h - 24, lat)], p.interior, 7))
        hijos.append(rig._trazo(esq, [(192, -0.7), (152, 0), (192, 0.7)], p.interior, 15))
        hijos.append(rig._trazo(esq, [(8, -1.55), (2, 0), (8, 1.55)], TINTA, 30))
        hijos.append(rig._trazo(esq, [(8, -1.55), (2, 0), (8, 1.55)], p.interior, 19))
        q = _xyz(esq, 0, 112, 60)
        hijos.append(N("circle", cx=q[0], cy=q[1], r=17, fill=ORO, stroke=TINTA, stroke_width=o * .7, opacity=frente))
    elif t == "buho":
        antes.append(_falda(esq, p.color, o, 150, 0.95))
        hijos.append(rig._trazo(esq, [(196, -0.75), (130, 0.0), (50, 0.55)], TINTA, 30))
        hijos.append(rig._trazo(esq, [(196, -0.75), (130, 0.0), (50, 0.55)], p.interior, 20))
        hijos.append(rig._trazo(esq, [(12, -1.55), (6, 0), (12, 1.55)], TINTA, 40))
        hijos.append(rig._trazo(esq, [(12, -1.55), (6, 0), (12, 1.55)], "#8a2a28", 28))
    elif t == "monje":
        antes.append(_falda(esq, p.color, o, 130, 0.9))
        hijos.append(rig._trazo(esq, [(196, -0.75), (130, 0.0), (60, 0.55)], p.interior, 16))
        hijos.append(rig._trazo(esq, [(12, -1.55), (6, 0), (12, 1.55)], "#3c2c1e", 24))
        for lat in (-0.7, -0.35, 0, 0.35, 0.7):          # las cuentas
            q, v = rig._punto_torso(esq, 150 - 34 * (1 - abs(lat)), lat, 1.08)
            hijos.append(N("circle", cx=q[0], cy=q[1], r=11, fill="#4a2a1c", stroke=TINTA, stroke_width=3, opacity=v))
    else:
        return base
    if "capa_plumas" in ac:
        hijos.append(_plumas(esq, o, True))
    if "bufanda" in ac:
        hijos.append(_bufanda_cuello(esq, o))
    return G(*antes, base, *hijos)


def _espada(mx, my, ang, k, o, largo=300, filo="#e8edf6", halo=None):
    ca, sa = math.cos(ang), math.sin(ang)

    def tr(x, y):
        return (mx + (x * ca - y * sa) * k, my + (x * sa + y * ca) * k)

    def poli(pts, color, borde=o, op=1):
        q = [tr(*p) for p in pts]
        return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=color,
                 stroke=TINTA if borde else "none", stroke_width=borde, stroke_linejoin="round", opacity=op)

    pts = [(20, -10)] + [(20 + largo * u, -10 - 26 * u * u) for u in (0.35, 0.65, 0.88)]
    pts += [(36 + largo, -40)] + [(20 + largo * u, 9 - 26 * u * u) for u in (0.88, 0.65, 0.35)] + [(20, 9)]
    brillo = [poli([(10, -30), (20 + largo * .6, -38), (56 + largo, -48), (20 + largo * .6, 16), (10, 26)], halo, 0, .35)] if halo else []
    return G(*brillo, poli(pts, filo, o * 1.1),
             poli([(24, -2), (20 + largo * .55, -9), (20 + largo * .55, -5), (24, 2)], "#ffffff", 0),
             poli([(-58, -10), (10, -10), (10, 10), (-58, 10)], "#24202e"),
             poli([(-46, -10), (-36, -10), (-26, 10), (-36, 10)], "#d8cfc0", 0),
             poli([(-22, -10), (-12, -10), (-2, 10), (-12, 10)], "#d8cfc0", 0),
             poli([(10, -23), (22, -23), (22, 23), (10, 23)], ORO))


def _aro(a, b, u, radio, medio, color, o):
    """Una abrazadera de hierro atravesada en el tramo a→b, a la altura `u`."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    largo = math.hypot(dx, dy) or 1
    ux, uy = dx / largo, dy / largo
    x, y = lerp(a, b, u)
    q = [(x + ux * i * medio - uy * j * radio, y + uy * i * medio + ux * j * radio)
         for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    return N("path", d="M " + " L ".join(f"{f(px)} {f(py)}" for px, py in q) + " Z", fill=color, stroke=TINTA,
             stroke_width=o, stroke_linejoin="round")


def _brazo(esq, n, o, luz):
    p = esq.p
    ac = p.accesorios
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    if "manco" in ac and n == "b":                       # la manga vacía, plana, que el viento levanta
        r_ = 27 * anc
        x, y = H_
        lado = 1 if x >= esq.xy(esq._torso((0, 150, 0)))[0] else -1

        def manga(v):
            s_ = lado
            return (f"M {f(x - s_ * r_ * .4)} {f(y - r_)} C {f(x + s_ * 60)} {f(y - 30)} {f(x + s_ * 86)} {f(y + 24 - v)} {f(x + s_ * 128)} {f(y + 30 - v * 1.6)} "
                    f"L {f(x + s_ * 104)} {f(y + 54 - v)} L {f(x + s_ * 136)} {f(y + 80 - v * 1.4)} L {f(x + s_ * 108)} {f(y + 80 - v)} "
                    f"L {f(x + s_ * 120)} {f(y + 118 - v)} C {f(x + s_ * 68)} {f(y + 92 - v * .5)} {f(x + s_ * 20)} {f(y + 64)} {f(x - s_ * r_ * .6)} {f(y + r_)} Z")
        return N("path", d=manga(0), fill=claro(p.color, 0.12), stroke=TINTA, stroke_width=o * 1.4, stroke_linejoin="round",
                 extra=_vaiven(manga(0), manga(34), 1.3))
    protesis = "protesis" in ac and n == "b"
    if protesis:
        otro = copy.copy(esq)
        otro.p = p.con(piel=HIERRO)
        base = _brazo_base(otro, n, o, luz)
    else:
        base = _brazo_base(esq, n, o, luz)
    antes, despues = [], []
    tipo, _, resto = esq.pose.objeto.partition(":")
    grados, _, mano_ = resto.partition(":")
    if tipo in ("katana", "mortal") and n == (mano_ or "a"):
        ang = math.radians(float(grados)) if grados else math.atan2(M[1] - C[1], M[0] - C[0]) - 1.2
        antes.append(_espada(M[0] + math.cos(ang) * 22, M[1] + math.sin(ang) * 22, ang, m[2], o,
                             filo="#ff9a8a" if tipo == "mortal" else "#e8edf6", halo=ROJO if tipo == "mortal" else None))
    if tipo == "arco" and n == "b":
        x, y = M
        d = (f"M {f(x - 34)} {f(y - 310)} C {f(x + 60)} {f(y - 250)} {f(x + 12)} {f(y - 90)} {f(x)} {f(y)} "
             f"C {f(x - 8)} {f(y + 70)} {f(x + 34)} {f(y + 160)} {f(x - 34)} {f(y + 210)}")
        antes += [_linea(f"M {f(x - 34)} {f(y - 308)} L {f(x - 34)} {f(y + 208)}", "#fff4e0", 6),
                  _linea(d, TINTA, 40), _linea(d, "#c2452a", 24), _linea(d, "#f0c060", 6)]
    if tipo == "cincel" and n == "a":
        d = f"M {f(M[0] - 8)} {f(M[1] - 8)} l 92 46"
        antes += [_linea(d, TINTA, 30), _linea(d, MADERA_OSC, 18),
                  _camino(f"M {f(M[0] + 80)} {f(M[1] + 26)} l 60 16 l -14 36 l -52 -30 Z", ACERO, o)]
    if protesis:                                         # madera y hierro sobre la manga
        a, b = lerp(C, M, -0.05), lerp(C, M, 0.82)
        despues.append(N("path", d=capsula(a, 25 * anc * c[2], b, 22 * anc * m[2]), fill=MADERA, stroke=TINTA, stroke_width=o * 1.2))
        for u in (0.1, 0.56, 0.94):
            r_ = (25 - 3 * u) * anc * c[2] + 3
            despues.append(_aro(a, b, u, r_, 6, HIERRO, o * .7))
        q = lerp(a, b, 0.33)
        despues.append(N("path", d=f"M {f(lerp(a, b, .24)[0])} {f(lerp(a, b, .24)[1])} L {f(lerp(a, b, .46)[0])} {f(lerp(a, b, .46)[1])}",
                         fill="none", stroke=claro(MADERA, 0.35), stroke_width=7, stroke_linecap="round"))
        despues.append(N("circle", cx=q[0], cy=q[1], r=7, fill=ORO, stroke=TINTA, stroke_width=3))
        despues.append(N("circle", cx=C[0], cy=C[1], r=19 * anc, fill=HIERRO, stroke=TINTA, stroke_width=o))
        despues.append(N("circle", cx=C[0], cy=C[1], r=7 * anc, fill=ORO, stroke=TINTA, stroke_width=o * .5))
    if p.superior == "armadura":
        a, b = lerp(C, M, 0.2), lerp(C, M, 0.84)
        despues.append(N("path", d=capsula(a, 21 * anc * c[2], b, 17.5 * anc * m[2]), fill="#3a3848", stroke=TINTA, stroke_width=o))
        q0, q1 = lerp(H_, C, -0.04), lerp(H_, C, 0.62)
        despues.append(N("path", d=capsula(q0, 37 * anc, q1, 33 * anc), fill=p.color, stroke=TINTA, stroke_width=o * 1.3))
        dx, dy = q1[0] - q0[0], q1[1] - q0[1]
        largo = math.hypot(dx, dy) or 1
        nx, ny = -dy / largo * 31 * anc, dx / largo * 31 * anc
        for u in (0.3, 0.62, 0.94):
            x, y = lerp(q0, q1, u)
            despues.append(N("path", d=f"M {f(x - nx)} {f(y - ny)} L {f(x + nx)} {f(y + ny)}", fill="none",
                             stroke=p.interior, stroke_width=7, stroke_linecap="round"))
    elif p.superior in ("kimono_k", "buho", "monje", "shinobi") and not protesis:
        ancho = {"kimono_k": 34, "buho": 30, "monje": 29, "shinobi": 24}[p.superior]
        despues.append(N("path", d=capsula(lerp(C, M, 0.0), 23 * anc, lerp(C, M, 0.62), ancho * anc), fill=p.color,
                         stroke=TINTA, stroke_width=o))
        if p.superior == "kimono_k":
            q0, q1 = lerp(C, M, 0.62), lerp(C, M, 0.66)
            despues.append(N("path", d=capsula(q0, ancho * anc * .9, q1, ancho * anc * .9), fill=ORO, stroke=TINTA, stroke_width=o * .7))
        if p.superior == "shinobi":
            despues.append(N("path", d=capsula(lerp(C, M, 0.58), 19 * anc, lerp(C, M, 0.82), 17 * anc), fill="#4a3626", stroke=TINTA, stroke_width=o))
    return G(*antes, base, *despues)


def _pierna(esq, n, o, luz):
    p = esq.p
    base = _pierna_base(esq, n, o, luz)
    if p.superior not in ("armadura", "shinobi", "buho"):
        return base
    _, rod, t = (esq.proy(q) for q in esq.piernas3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    R, T_ = (rod[0], rod[1]), (t[0], t[1])
    a, b = lerp(R, T_, 0.18), lerp(R, T_, 0.86)
    col = "#2e2c3a" if p.superior == "armadura" else "#6b5644"
    d = f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}"
    return G(base, N("path", d=capsula(a, 27 * anc * rod[2], b, 21 * anc * t[2]), fill=col, stroke=TINTA, stroke_width=o),
             N("path", d=d, fill="none", stroke=p.interior, stroke_width=7, stroke_linecap="round"))


cara._accesorios = _accesorios
cara.pelo_delante = _pelo_delante
cara.pelo_detras = _pelo_detras
rig._torso = _torso
rig._brazo = _brazo
rig._pierna = _pierna

# cada gesto se muestrea en menos pasos que de fábrica: el SVG pesa la mitad y el ojo no lo nota
_fotogramas_base = rig.Actor.fotogramas_clave
rig.Actor.fotogramas_clave = lambda self, pasos=2: _fotogramas_base(self, pasos)


# ---------------------------------------------------------------- poses

DE_PIE = POSES["de_pie"]
FIRME = POSES["decidido"]
EN_GUARDIA = FIRME.con(brazo_a=((14, 40), (-30, 76)), brazo_b=((30, 20), (20, 70)), mano_a="puno", mano_b="puno",
                       pierna_a=((16, -10), (12, -16)), pierna_b=((16, 20), (12, 4)), torso=7, objeto="katana:-112")
ARRODILLADO = DE_PIE.con(pierna_a=((8, 84), (3, -2)), pierna_b=((8, -4), (4, -90)), torso=14,
                         brazo_a=((26, 40), (-6, 62)), brazo_b=((12, 22), (-4, 52)), mano_a="puno", cabeza_baja=16)


# ================================================================ utilidades

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, [str(v) for v in valores], dur,
                   f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas) + "</g>")


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.2):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.6, dur=0.3):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def entra(dur, dx, dy, t=0.6):
    return transforma("translate", [0, t], [f"{dx} {dy}", "0 0"], dur, LLEGA)


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True, picado=0, fase=0.0):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro, picado=picado))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira, fase)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def ligero(actor):
    """Gestos en un solo tramo: para planos con varios actores, que si no pesan de más."""
    actor.fotogramas_clave = lambda pasos=1: _fotogramas_base(actor, 1)
    return actor


def suelto(uid, actor, enc, dur):
    return Plano(uid, dur)._actor(0, actor, enc)


def silueta(svg, uid, color="#1a1020", op=1.0, mezcla_=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    k = 1 - mezcla_
    m = " ".join(f"{k if j == 0 else 0} {k if j == 1 else 0} {k if j == 2 else 0} 0 {v * mezcla_:.3f}"
                 for j, v in enumerate(rgb)) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-600" y="-900" width="2300" height="3300" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def sombra(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#0c0812" opacity="{op}"/>'


def cielo(uid, hz, paradas):
    return (esc._grad(f"{uid}cielo", paradas) + r(esc.X0, hz - 4, esc.X1 - esc.X0, H, paradas[-1][1])
            + r(esc.X0, -200, esc.X1 - esc.X0, hz + 204, f"url(#{uid}cielo)"))


def disco(uid, x, y, rad, color="#fff0c4", halo="#ffd07a", op=0.8):
    return atm.brillo(uid + "as", x, y, rad * 3.2, rad * 3.2, halo, op) + f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{color}"/>'


def luna(uid, x, y, rad, color="#f4f0dc", halo="#b8c8ff"):
    return (disco(uid, x, y, rad, color, halo, 0.7)
            + "".join(f'<circle cx="{f(x + dx * rad)}" cy="{f(y + dy * rad)}" r="{f(k * rad)}" fill="#cfc8b4" opacity="0.45"/>'
                      for dx, dy, k in ((-.34, -.28, .18), (.38, .22, .26), (.2, -.5, .09), (-.3, .42, .11))))


def montes(y, semilla, alto, color, borde=5):
    rnd = random.Random(semilla)
    d, x = f"M {esc.X0} {y} ", esc.X0
    while x < esc.X1:
        w = rnd.randint(190, 320)
        d += (f"Q {x + w * .3} {f(y - rnd.uniform(.3, .6) * alto)} {x + w * .5} {f(y - rnd.uniform(.6, 1) * alto)} "
              f"Q {x + w * .75} {f(y - rnd.uniform(.2, .5) * alto)} {x + w} {f(y - rnd.uniform(0, .25) * alto)} ")
        x += w
    return p_(d + f"L {x} {y + 40} L {esc.X0} {y + 40} Z", color, borde)


_HOJA = "M 0 -24 Q 8 -10 22 -12 Q 14 0 24 8 Q 8 8 4 22 Q -2 8 -18 12 Q -12 0 -22 -10 Q -8 -8 0 -24 Z"
_PETALO = "M 0 -18 C 14 -14 16 6 3 18 L 0 10 L -3 18 C -16 6 -14 -14 0 -18 Z"


def hojas(semilla, n=18, x0=-200, x1=1100, y0=-100, y1=1300, s=(0.8, 1.6), colores=("#d8442a", "#b8262a", "#e8902a"),
          viento=460, per=(2.6, 4.4), forma=_HOJA):
    """Hojas (o pétalos) que caen de lado con el viento; ya van a media caída al empezar."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        d = rnd.uniform(*per)
        fase = rnd.uniform(0, d)
        dx, dy = viento * rnd.uniform(.7, 1.3), rnd.uniform(220, 480)
        giro = rnd.choice((-1, 1)) * 360
        out += (f'<g transform="translate({f(x - dx / 2)} {f(y - dy / 2)})"><g>'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(d)}s" begin="{f(-fase)}s" '
                f'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines="0.4 0.1 0.6 0.9;0.4 0.1 0.6 0.9" '
                f'values="0 0;{f(dx * .55)} {f(dy * .38)};{f(dx)} {f(dy)}"/>'
                f'<animate attributeName="opacity" dur="{f(d)}s" begin="{f(-fase)}s" repeatCount="indefinite" '
                f'keyTimes="0;0.1;0.9;1" values="0;1;1;0"/>'
                f'<g transform="scale({f(rnd.uniform(*s))})"><path d="{forma}" fill="{rnd.choice(colores)}" stroke="{TINTA}" stroke-width="3">'
                f'<animateTransform attributeName="transform" type="rotate" dur="{f(d * .6)}s" begin="{f(-fase)}s" '
                f'repeatCount="indefinite" values="0;{giro}"/></path></g></g></g>')
    return out


def petalos(semilla, n=30, viento=200, **mas):
    return hojas(semilla, n, viento=viento, colores=("#ffd0da", "#ff9ab0", "#fff0f2"), forma=_PETALO, **mas)


def juncos(semilla, y, n, alto=260, x0=-60, x1=1090, color="#f0c45a", sombra_="#b8802e", amp=9, jitter=30):
    """Matas de juncos que se mecen todas hacia el mismo lado, cada una a su compás."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1) + rnd.uniform(-30, 30)
        yy = y + rnd.uniform(-jitter, jitter)
        tallos, plumas = "", ""
        for k in range(6):
            dx = rnd.uniform(-46, 46)
            h = alto * rnd.uniform(.6, 1.1)
            tx, ty = dx * 1.9 + alto * .12, -h
            tallos += f"M {f(dx * .35)} 0 Q {f(dx * .5)} {f(ty * .65)} {f(tx)} {f(ty)} "
            if k % 2 == 0:
                plumas += (f"M {f(tx - 8)} {f(ty + 26)} Q {f(tx - 20)} {f(ty - 24)} {f(tx + 46)} {f(ty - 22)} "
                           f"Q {f(tx + 18)} {f(ty - 4)} {f(tx - 8)} {f(ty + 26)} Z ")
        ancho = max(3.0, alto * .028)
        g = (f'<path d="{tallos}" fill="none" stroke="{sombra_ if i % 3 else color}" stroke-width="{f(ancho)}" stroke-linecap="round"/>'
             f'<path d="{plumas}" fill="{color}" stroke="{sombra_}" stroke-width="{f(ancho * .5)}" stroke-linejoin="round"/>')
        out += (f'<g transform="translate({f(x)} {f(yy)})"><g>'
                + ciclo("skewX", ["0", f(-amp), "0"], rnd.uniform(1.7, 2.6), (x / 700) % 2) + g + "</g></g>")
    return out


def bambu(semilla, n, base, color, nudo, ancho=(22, 40), borde=5, hueco=None):
    """Cañas de bambú que cimbrean; `hueco` = franja de x que queda despejada."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = -60 + 1140 * i / max(1, n - 1) + rnd.uniform(-30, 30)
        if hueco and hueco[0] < x < hueco[1]:
            continue
        w = rnd.uniform(*ancho)
        g = r(-w / 2, -1500, w, 1520, color, borde)
        for k in range(1, 9):
            yy = -k * rnd.uniform(160, 180)
            g += p_(f"M {f(-w / 2 - 4)} {f(yy)} h {f(w + 8)}", borde=8, color=nudo)
            if k % 2 and rnd.random() < .7:
                s = rnd.choice((-1, 1))
                g += p_(f"M {f(s * w / 2)} {f(yy)} q {s * 50} -34 {s * 110} -10 q {-s * 50} 4 {-s * 110} 10 "
                        f"M {f(s * w / 2)} {f(yy)} q {s * 30} 10 {s * 72} 52 q {-s * 50} -12 {-s * 72} -52", nudo, 3)
        out += (f'<g transform="translate({f(x)} {f(base)})"><g>'
                + ciclo("rotate", ["-0.7", "0.9", "-0.7"], rnd.uniform(2.6, 3.8), rnd.uniform(0, 2)) + g + "</g></g>")
    return out


def arce(x, base, s, semilla, per=3.0):
    """Arce de otoño: tronco torcido y copa de manchas que respira con el viento."""
    rnd = random.Random(semilla)
    tronco = p_("M -34 0 C -10 -130 -40 -220 -90 -300 L -64 -318 C -20 -260 0 -230 4 -210 C 20 -290 60 -330 110 -360 L 126 -338 "
                "C 60 -290 30 -230 36 0 Z", "#3a1c22", 7)
    copa = ""
    for i, col in enumerate(("#8a1e22", "#b8342a", "#d8602a", "#e8982e")):
        for _ in range(10 - i * 2):
            cx, cy = rnd.uniform(-190 + i * 14, 200), rnd.uniform(-500, -300 - i * 26)
            rad = rnd.uniform(44, 80 - i * 8)
            pts = []
            for k in range(14):
                a = k / 14 * math.tau
                rr = rad * (1.0 if k % 2 == 0 else 0.66)
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * .72))
            copa += p_("M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + " Z", col, 4 if i == 0 else 0)
    return (f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{tronco}<g>'
            + ciclo("translate", ["0 0", "10 3", "0 0"], per, semilla % 3) + copa + "</g></g>")


def castillo(x, base, s, muro="#efe6d4", teja="#33263a", luz="#ffb03a"):
    """Torre japonesa de tres pisos con tejados curvos, sobre base de piedra."""
    out = p_("M -270 0 L -200 -130 H 200 L 270 0 Z", "#5e4c52", 8)
    out += p_("M -228 -76 H 228 M -250 -36 H 250 M -100 -130 L -130 0 M 90 -130 L 120 0", borde=4, color="#342a32")
    y = -130
    for w, h in ((180, 116), (136, 104), (94, 92)):
        out += r(-w, y - h, 2 * w, h, muro, 7)
        for k in range(-2, 3):
            out += r(k * w * .36 - 13, y - h + 30, 26, 46, luz, 5)
        t = y - h
        out += p_(f"M {-w - 82} {t - 6} Q {-w - 20} {t + 6} {-w + 14} {t - 62} H {w - 14} Q {w + 20} {t + 6} {w + 82} {t - 6} "
                  f"Q {w} {t + 30} 0 {t + 18} Q {-w} {t + 30} {-w - 82} {t - 6} Z", teja, 8)
        y = t - 44
    out += p_(f"M -96 {y - 14} L 0 {y - 92} L 96 {y - 14} Z", teja, 8)
    out += p_(f"M -28 {y - 86} q -30 -6 -34 -34 M 28 {y - 86} q 30 -6 34 -34", borde=10, color=ORO)
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{out}</g>'


def buda(x, base, s, madera="#a8743e", halo=True, cara_=True, borde=7):
    """Estatua de Buda sentado, tallada en madera."""
    osc = oscuro(madera, 0.3)
    g = ""
    if halo:
        g += p_("M -92 -190 C -96 -340 96 -340 92 -190 C 90 -120 -90 -120 -92 -190 Z", osc, borde)
    g += p_("M -128 0 Q -120 -34 -80 -34 H 80 Q 120 -34 128 0 Q 0 22 -128 0 Z", osc, borde)
    g += p_("M -108 -30 Q -118 -74 -58 -84 L -50 -150 Q -46 -188 0 -190 Q 46 -188 50 -150 L 58 -84 Q 118 -74 108 -30 Q 0 -8 -108 -30 Z", madera, borde)
    g += p_("M -44 -150 Q 0 -100 28 -40 M 30 -170 Q 6 -140 -4 -112 M -80 -58 Q 0 -30 80 -58", borde=5, color=osc)
    g += f'<ellipse cx="0" cy="-80" rx="30" ry="15" fill="{claro(madera, .12)}" stroke="{TINTA}" stroke-width="5"/>'
    g += f'<circle cx="0" cy="-232" r="48" fill="{madera}" stroke="{TINTA}" stroke-width="{borde}"/>'
    g += f'<circle cx="0" cy="-282" r="18" fill="{madera}" stroke="{TINTA}" stroke-width="{borde}"/>'
    g += p_("M -46 -246 Q 0 -274 46 -246", borde=6, color=osc)
    g += f'<ellipse cx="-50" cy="-224" rx="10" ry="24" fill="{madera}" stroke="{TINTA}" stroke-width="5"/>'
    g += f'<ellipse cx="50" cy="-224" rx="10" ry="24" fill="{madera}" stroke="{TINTA}" stroke-width="5"/>'
    if cara_:
        g += p_("M -28 -234 q 11 8 22 0 M 6 -234 q 11 8 22 0 M -12 -206 q 12 8 24 0 M 0 -230 v 14", borde=5)
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{g}</g>'


def vela(uid, x, y, s=1.0, fase=0.0):
    llama = p_("M 0 -40 Q 18 -16 10 -4 Q 0 6 -10 -4 Q -18 -16 0 -40 Z", "#ffc23a", 4)
    return (atm.brillo(uid + "v", x, y - 20, 110 * s, 110 * s, "#ffb04a", 0.55)
            + f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">' + r(-12, 0, 24, 56, "#efe6d0", 4)
            + f'<g>{ciclo("scale", ["1 1", "0.85 1.18", "1.08 0.9", "1 1"], .7, fase)}{llama}</g></g>')


def estandarte(x, y, h, color="#8a1e24", emblema="#f4ead6", fase=0.0):
    """Bandera vertical con el emblema del clan (un rombo), con la base en (x, y)."""
    w, lh, top = h * .24, h * .58, -h

    def d(v):
        return (f"M 4 {f(top)} Q {f(w * .5)} {f(top - v * .6)} {f(w + v * .4)} {f(top + 6)} "
                f"Q {f(w + v)} {f(top + lh * .5)} {f(w + v * .5)} {f(top + lh)} Q {f(w * .5)} {f(top + lh + v)} 4 {f(top + lh)} Z")

    paño = (f'<path d="{d(0)}" fill="{color}" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            f'<animate attributeName="d" dur="1.5s" begin="{f(-fase)}s" repeatCount="indefinite" values="{d(0)};{d(w * .22)};{d(0)}"/></path>')
    cy, k = top + lh * .34, w * .28
    marca = p_(f"M {f(w * .55)} {f(cy - k)} l {f(k)} {f(k)} l {f(-k)} {f(k)} l {f(-k)} {f(-k)} Z", emblema, 4)
    return (f'<g transform="translate({f(x)} {f(y)})">' + p_(f"M 0 0 V {f(top - 14)}", borde=14)
            + p_(f"M 0 0 V {f(top - 14)}", borde=7, color="#3a2418") + paño + marca + "</g>")


def llama(x, y, s, fase=0.0, t0=None):
    g = (p_("M -60 0 Q -80 -80 -30 -140 Q -34 -90 -6 -110 Q -20 -190 34 -250 Q 24 -170 56 -140 Q 90 -80 56 0 Z", "#e8562a", 6)
         + p_("M -32 0 Q -40 -60 -6 -96 Q -2 -60 14 -72 Q 12 -120 34 -140 Q 30 -90 44 -60 Q 52 -28 30 0 Z", "#ffc23a"))
    cuerpo = (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>'
              + ciclo("scale", ["1 1", "0.9 1.16", "1.08 0.92", "1 1"], .8, fase) + g + "</g></g>")
    return cuerpo if t0 is None else aparece(cuerpo, t0, 0.5)


def rayo(x0, y0, x1, y1, semilla, t, per=1.1, ancho=16):
    """Un relámpago quebrado que chasquea dos veces por periodo."""
    rnd = random.Random(semilla)
    pts = [(x0, y0)]
    for i in range(1, 7):
        u = i / 7
        pts.append((x0 + (x1 - x0) * u + rnd.uniform(-56, 56), y0 + (y1 - y0) * u + rnd.uniform(-18, 18)))
    pts.append((x1, y1))
    d = "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts)
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(per)}s" repeatCount="indefinite" '
            f'calcMode="discrete" keyTimes="0;0.16;0.24;0.4" values="1;0.25;1;0"/>'
            + p_(d, borde=ancho * 2.6, color="#6ab8ff", op=0.45) + p_(d, borde=ancho, color="#bfe6ff")
            + p_(d, borde=ancho * .4, color="#ffffff") + "</g>")


def tajo(x, y, rad, a0, a1, t, dur=0.22, color="#ffffff", ancho=44):
    """El arco de luz de un corte: se dibuja de golpe y se desvanece."""
    p0 = (x + rad * math.cos(math.radians(a0)), y + rad * math.sin(math.radians(a0)))
    p1 = (x + rad * math.cos(math.radians(a1)), y + rad * math.sin(math.radians(a1)))
    d = f"M {f(p0[0])} {f(p0[1])} A {rad} {rad} 0 0 {1 if a1 > a0 else 0} {f(p1[0])} {f(p1[1])}"
    largo = abs(math.radians(a1 - a0)) * rad
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linecap="round" '
            f'stroke-dasharray="{f(largo)} {f(largo * 2)}" stroke-dashoffset="{f(largo)}" opacity="0">'
            f'<set attributeName="opacity" to="1" begin="{f(t)}s" fill="freeze"/>'
            f'<animate attributeName="stroke-dashoffset" begin="{f(t)}s" dur="{f(dur)}s" fill="freeze" values="{f(largo)};0"/>'
            f'<animate attributeName="opacity" begin="{f(t + dur + .15)}s" dur="0.4s" fill="freeze" values="1;0"/></path>')


# ---------------------------------------------------------------- escenarios

def monte_ashina(uid, hz=900, torre=(690, 760, 0.62), arder=False):
    """El castillo de Ashina entre nubes, sobre su peñasco."""
    cols = [(0, "#5a2a3e"), (0.45, "#b8503a"), (0.75, "#e89a4a"), (1, "#f6dcae")]
    if arder:
        cols = [(0, "#1a0c18"), (0.45, "#5a1a20"), (0.8, "#c04a24"), (1, "#f09a3a")]
    x, y, s = torre
    fondo = (cielo(uid, hz, cols) + disco(uid, 230, 480, 92, "#ffe8b0") + montes(hz - 40, 11, 330, "#8a4a52" if not arder else "#3a1622")
             + montes(hz + 10, 23, 200, "#63303e" if not arder else "#2a1018"))
    medio = (p_(f"M {x - 330} {H} L {x - 210} {y + 90} L {x - 170} {y - 6} H {x + 180} L {x + 230} {y + 130} L {x + 340} {H} Z", "#3c222e", 8)
             + p_(f"M {x - 190} {y + 60} l 60 90 l -30 70 M {x + 150} {y + 40} l -40 120", borde=6, color="#62404a")
             + castillo(x, y, s)
             + atm.niebla(uid, 31, y + 60, "#f6ece0", 0.85 if not arder else 0.3, 7, 90)
             + r(esc.X0, hz + 120, 1320, H, "#34202c", 7)
             + atm.niebla(uid, 32, hz + 100, "#f6ece0", 0.75 if not arder else 0.25, 6, 80))
    return esc.Capas(fondo, medio, "")


def templo(uid, hz=880, amanecer=False):
    """El templo derruido: pared rota, vigas, Budas y velas."""
    fondo = (cielo(uid, hz, [(0, "#8a86b8"), (0.5, "#f0a878"), (1, "#fff0d0")] if amanecer else
                   [(0, "#0c1030"), (0.6, "#28305a"), (1, "#5a5a80")])
             + (disco(uid, 512, 640, 120, "#fff6d8", "#ffd27a", 0.9) if amanecer else luna(uid, 760, 390, 76))
             + montes(hz - 80, 41, 260, "#9a6a80" if amanecer else "#1a1e3e") + atm.niebla(uid, 42, hz - 120, "#fff4e4" if amanecer else "#6a78a8", 0.7, 6))
    pared, viga = "#5a3628", "#3a201a"
    medio = (p_(f"M {esc.X0} -200 H 250 L 214 120 L 262 210 L 190 300 L 240 420 L 180 520 L 214 {hz} H {esc.X0} Z", pared, 9)
             + p_(f"M 1180 -200 H 800 L 846 90 L 790 200 L 860 330 L 800 420 L 850 {hz} H 1180 Z", pared, 9)
             + "".join(r(x, -200, 46, hz + 210, viga, 8) for x in (96, 872))
             + p_("M -140 130 L 1180 180 L 1180 236 L -140 186 Z", viga, 8)
             + r(esc.X0, hz, 1320, H, "#6a4634", 8)
             + "".join(p_(f"M {x} {hz} L {f(512 + (x - 512) * 2.2)} 1600", borde=6, color="#3e261c") for x in range(-100, 1200, 140)))
    medio += buda(120, hz + 30, .82, "#8a5c34", cara_=True) + buda(906, hz + 20, .72, "#9a6a3a") + buda(268, hz - 30, .42, "#74492c", False)
    medio += vela(uid + "a", 236, hz - 20, .9) + vela(uid + "b", 804, hz - 30, .8, .3)
    return esc.Capas(fondo, medio, "")


def noche_bambu(uid, hz=1000, moon=(700, 440, 130)):
    fondo = cielo(uid, hz, [(0, "#05122a"), (0.55, "#14405a"), (1, "#3a8a88")]) + luna(uid, *moon)
    fondo += bambu(5, 16, hz + 20, "#123a44", "#1f5a5c", (14, 24), 0)
    medio = r(esc.X0, hz, 1320, H, "#0e2428", 7) + bambu(9, 9, hz + 80, "#2a6a52", "#4a9a6a", (30, 46), 6, (170, 860))
    return esc.Capas(fondo, medio + atm.niebla(uid, 45, hz, "#8ac0c0", 0.45, 6), "")


def campo_juncos(uid, hz=880, moon=(512, 520, 210)):
    """El campo de juncos dorados bajo la luna."""
    fondo = (cielo(uid, hz, [(0, "#0a0c2a"), (0.55, "#33305e"), (1, "#a8705a")]) + luna(uid, *moon, color="#fff0c0", halo="#ffd878")
             + montes(hz, 61, 170, "#3a2444") + montes(hz + 8, 62, 80, "#2a1a36"))
    medio = (r(esc.X0, hz, 1320, H, "#8a6028", 7)
             + juncos(5, hz + 40, 20, 100, color="#c89a48", sombra_="#7a5a28", jitter=20)
             + juncos(6, hz + 140, 15, 150, color="#e0b052", sombra_="#9a7030")
             + juncos(7, hz + 270, 11, 210))
    return esc.Capas(fondo, medio, "")


def kanji_resurreccion(x, y, s, t):
    """回生 trazado a mano (sin depender de ninguna fuente), trazo a trazo."""
    trazos = ["M -200 -86 V 92", "M -200 -86 H -30 V 92", "M -200 80 H -30", "M -150 -38 V 38",
              "M -150 -38 H -80 V 38", "M -150 30 H -80",
              "M 86 -96 Q 66 -44 32 -14", "M 70 -46 H 190", "M 58 18 H 180", "M 30 88 H 208", "M 118 -100 V 88"]
    out = ""
    for i, d in enumerate(trazos):
        t0 = t + i * 0.07
        for ancho, color in ((40, TINTA), (22, "#ff3a3a"), (8, "#ffd8c8")):
            out += (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linecap="round" '
                    f'stroke-linejoin="round" opacity="0"><set attributeName="opacity" to="1" begin="{f(t0)}s" fill="freeze"/></path>')
    return (aparece(atm.brillo("kjb", x, y, 340 * s, 220 * s, "#ff2a2a", 0.75), t, .4)
            + f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{out}</g>')


# ================================================================ planos

def S001():
    """El juramento: el Lobo de rodillas ante Kuro, bajo la luna; caen pétalos."""
    uid, dur = "S001", DUR["S001"]
    escena = noche_bambu(uid, 1000, (600, 420, 190))
    lobo = Actor(LOBO, ARRODILLADO.con(objeto="katana:100"), Vista(giro=54), "determinacion", borde="#ff9a7a", luz=1,
                 parpadeos=(3.3,),
                 claves=[(0.1, {}), (0.6, {"pose": ARRODILLADO.con(cabeza_baja=30, torso=22, objeto="katana:92")}),
                         (2.2, {}), (2.9, {"pose": ARRODILLADO.con(cabeza_baja=2, objeto="katana:96"), "expresion": "tristeza"})])
    kuro = Actor(KURO, DE_PIE.con(brazo_a=((8, 16), (-30, 70)), brazo_b=((8, 16), (-30, 70)), mano_a="sujeta", mano_b="sujeta"),
                 Vista(giro=-32), SERENO, (-.5, .4), borde="#cfe4ff", luz=-1, parpadeos=(1.3, 3.9),
                 claves=[(2.4, {}), (3.1, {"pose": DE_PIE.con(cabeza_baja=12, cabeza_ladeo=-7, brazo_a=((8, 16), (-30, 70)),
                                                           brazo_b=((8, 16), (-30, 70)), mano_a="sujeta", mano_b="sujeta")})])
    return Plano(uid, dur, escena, detras=sombra(330, 1250, 190) + sombra(722, 1210, 110),
                 actores=[(kuro, Encuadre(716, 1204, .98), entra(dur, 40, 0, .5)),
                          (lobo, Encuadre(318, 1262, 1.22), entra(dur, -90, 30, .45))],
                 delante=juncos(101, 1420, 10, 160, color="#2e6a50", sombra_="#16382e"),
                 atmosfera=petalos(102, 34, y0=0) + destello(0.05, "#ffffff", 0.55, 0.35),
                 vineta=0.55, foco=(560, 760), t_foto=3.6)


def S002():
    """Contrapicado: el Lobo, en lo alto de una roca, con Ashina entre nubes detrás."""
    uid, dur = "S002", DUR["S002"]
    escena = monte_ashina(uid, 1000, (760, 800, 0.56))
    roca = (p_("M -140 1600 V 1250 L 90 1140 L 250 1180 L 420 1100 L 640 1150 L 700 1250 L 660 1600 Z", "#2a1822", 9)
            + p_("M 250 1180 L 300 1330 M 420 1100 L 470 1220 L 600 1280", borde=7, color="#5a3a44"))
    base = EN_GUARDIA.con(objeto="katana:118", brazo_a=((20, 12), (14, 30)), brazo_b=((30, 24), (4, 82)), cabeza_baja=2)
    lobo = Actor(LOBO, base, Vista(giro=24, picado=-13), "determinacion", (.5, 0), borde="#ffc070", luz=1, parpadeos=(2.2,),
                 claves=[(0.3, {}), (1.4, {"pose": base.con(cabeza_giro=14, cabeza_baja=6)})])
    esq = lobo.esqueleto()
    enc = encuadrar("contrapicado", esq, x=420, ajuste=0.8, dy=200)
    return Plano(uid, dur, escena, detras=arce(1000, 1180, .9, 3) + roca, actores=[(lobo, enc, entra(dur, 0, 80, .5))],
                 atmosfera=hojas(202, 9, y0=700, viento=520) + atm.niebla(uid, 203, 1380, "#f6e0d0", 0.5, 5),
                 rotulos=[rotulo("JAPÓN SENGOKU", 320, 74, t=0.4, caja=ROJO)],
                 vineta=0.55, foco=(460, 700), t_foto=2.6)


def S003():
    """El Búho, enorme, ante el Lobo niño arrodillado."""
    uid, dur = "S003", DUR["S003"]
    escena = noche_bambu(uid, 960, (260, 420, 130))
    pose = FIRME.con(cabeza_baja=14, brazo_a=((24, 10), (-50, 76)), brazo_b=((24, 10), (-50, 76)))
    buho = Actor(BUHO, pose, Vista(giro=-24, picado=-6), "desprecio", (-.6, .6), borde="#8ad8d0", luz=-1, parpadeos=(2.0,),
                 claves=[(0.5, {}), (1.4, {"pose": FIRME.con(cabeza_baja=18, brazo_a=((40, 40), (20, 70)), mano_a="senala",
                                                              brazo_b=((24, 10), (-50, 76))), "expresion": "determinacion"})])
    nino = Actor(LOBO_NINO, ARRODILLADO.con(mano_a="puno"), Vista(giro=60), "neutral", (.5, -.3), borde="#ffd9a0", luz=1,
                 parpadeos=(1.1, 3.0),
                 claves=[(1.6, {}), (2.3, {"pose": ARRODILLADO.con(cabeza_baja=28, torso=26)})])
    return Plano(uid, dur, escena, detras=sombra(680, 1230, 230) + sombra(270, 1250, 120),
                 actores=[(buho, Encuadre(668, 1228, 1.12), entra(dur, 50, -30, .5)),
                          (nino, Encuadre(262, 1262, .84), entra(dur, -60, 0, .5))],
                 delante=juncos(301, 1430, 9, 150, color="#2e6a50", sombra_="#16382e"),
                 atmosfera=hojas(302, 12, viento=-360, colores=("#8a6a50", "#5a4438", "#b0987a")) + atm.niebla(uid, 303, 1300, "#8ac0c0", 0.4, 5),
                 vineta=0.62, foco=(600, 560), t_foto=2.6)


def S004():
    """Primer plano de Kuro, el Heredero Divino, con un halo dorado."""
    uid, dur = "S004", DUR["S004"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#4a1c24") + atm.brillo(uid + "a", 512, 640, 700, 700, "#ffcf60", 0.9)
             + f'<g transform="translate(512 660)"><g>{ciclo("rotate", ["0", "26"], 9)}'
             + "".join(p_(f"M 0 0 L {f(1100 * math.cos(a))} {f(1100 * math.sin(a))} L {f(1100 * math.cos(a + .11))} {f(1100 * math.sin(a + .11))} Z",
                          "#ffe29a", op=0.16) for a in [i * math.tau / 14 for i in range(14)]) + "</g></g>")
    base = DE_PIE.con(cabeza_baja=8)
    kuro = Actor(KURO, base, Vista(giro=-10), SERENO, (0, .5), borde="#ffe0a0", luz=1, parpadeos=(0.3, 3.0),
                 claves=[(0.9, {}), (1.5, {"pose": base.con(cabeza_baja=0, cabeza_ladeo=4), "mirada": (0, 0)})])
    enc = encuadrar("primer", rig.Esqueleto(KURO, base, kuro.vista), x=512, ajuste=0.84, dy=230)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(kuro, enc, entra(dur, 0, 90, .5))],
                 atmosfera=petalos(402, 14, y0=0) + atm.polvo(403, 30, "#fff0b0", 300, 1300, 0.9),
                 rotulos=[rotulo("KURO", 320, 92, t=0.35)],
                 vineta=0.55, foco=(512, 700), t_foto=2.4)


def S005():
    """Detalle: en las manos de Kuro, la sangre brilla y una rama seca vuelve a florecer."""
    uid, dur = "S005", DUR["S005"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#1c0e1a") + atm.brillo(uid + "a", 512, 760, 640, 640, "#ff3a3a", 0.55)
             + atm.brillo(uid + "b", 512, 300, 500, 400, "#5a3a7a", 0.5))
    mangas = ""
    for s in (-1, 1):
        x = 512 + s * 250
        d = capsula((512 + s * 560, 1600), 190, (x + s * 20, 1090), 112)
        mangas += p_(d, "#f4efe2", 10) + p_(capsula((x + s * 40, 1120), 116, (x + s * 10, 1070), 108), ORO, 8)
    manos_ = "".join(escribir([manos.mano("abierta", (512 + s * 240, 1060), math.radians(-90 - s * 58), s, 3.5, KURO.piel, 2.4, "#b88a70")])
                     for s in (-1, 1))
    pulso = (f'<g transform="translate(512 920)"><g>{ciclo("scale", ["1", "1.25", "1"], 0.9)}'
             + atm.brillo(uid + "p", 0, 0, 300, 220, "#ff4a3a", 0.95) + "</g></g>"
             + '<ellipse cx="512" cy="950" rx="70" ry="34" fill="#ff5a4a"/><ellipse cx="494" cy="940" rx="24" ry="10" fill="#ffd8c8"/>')
    rama_d = "M 512 946 C 500 830 540 760 506 660 C 490 600 520 530 540 470 M 510 700 C 440 660 420 600 360 580 M 514 770 C 590 730 610 660 690 640 M 506 620 C 450 580 450 520 420 470 M 520 560 C 580 540 600 480 640 450"
    rama = p_(rama_d, borde=30) + p_(rama_d, borde=16, color="#6a4434")
    flores = ""
    for i, (x, y, k) in enumerate(((540, 462, 1.3), (356, 578, 1.1), (692, 638, 1.2), (420, 466, 1.0), (642, 448, 1.1),
                                   (500, 640, .8), (596, 704, .8), (430, 632, .85), (470, 534, .9))):
        petal = "".join(f'<g transform="rotate({a})"><path d="M 0 0 C -28 -14 -24 -46 -6 -48 L 0 -38 L 6 -48 C 24 -46 28 -14 0 0 Z" '
                        f'fill="#ffd0da" stroke="{TINTA}" stroke-width="4"/></g>' for a in range(0, 360, 72))
        t = 0.55 + i * 0.17
        flores += (f'<g transform="translate({x} {y}) scale({k})"><g transform="scale(0)">'
                   + transforma("scale", [0, t, t + .25, t + .4], ["0", "0", "1.3", "1"], dur, LLEGA)
                   + petal + '<circle r="10" fill="#f0c23b"/></g></g>')
    crece = zoom(rama, 512, 946, [0.05, 0.7], [0.55, 1.0], dur)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=mangas + manos_ + pulso + crece + flores,
                 atmosfera=petalos(502, 10, y0=200, viento=140) + atm.polvo(503, 36, "#ffb0a0", 300, 1200, 0.9),
                 vineta=0.66, foco=(512, 760), t_foto=2.8)


def S006():
    """General: dos soldados de Ashina se llevan a Kuro hacia el castillo."""
    uid, dur = "S006", DUR["S006"]
    escena = monte_ashina(uid, 860, (512, 700, 0.66))
    camino_ = p_("M 450 990 Q 520 1090 300 1600 H 860 Q 590 1100 574 990 Z", "#8a5a48", 7)
    escena.medio += camino_
    paso = DE_PIE.con(pierna_a=((6, 16), (3, 2)), pierna_b=((6, -12), (3, -24)))
    s1 = Actor(SOLDADO, paso.con(brazo_b=((40, 20), (60, 40)), mano_b="puno"), Vista(giro=22), "desprecio", borde="#ffc070", luz=1,
               claves=[(0.5, {}), (1.1, {"pose": paso.con(pierna_a=paso.pierna_b, pierna_b=paso.pierna_a, brazo_b=((40, 20), (60, 40)), mano_b="puno")}),
                       (1.7, {"pose": paso.con(brazo_b=((40, 20), (60, 40)), mano_b="puno")})])
    s2 = Actor(SOLDADO2, paso.con(brazo_a=((40, 20), (60, 40)), mano_a="puno"), Vista(giro=-22), "determinacion", borde="#ffc070", luz=-1,
               claves=[(0.5, {}), (1.1, {"pose": paso.con(pierna_a=paso.pierna_b, pierna_b=paso.pierna_a, brazo_a=((40, 20), (60, 40)), mano_a="puno")}),
                       (1.7, {"pose": paso.con(brazo_a=((40, 20), (60, 40)), mano_a="puno")})])
    kuro = Actor(KURO, DE_PIE, Vista(giro=0), "miedo", borde="#ffe0a0", luz=1, parpadeos=(2.4,),
                 claves=[(1.2, {}), (2.0, {"pose": DE_PIE.con(cabeza_giro=34, cabeza_ladeo=6), "mirada": (.8, 0), "expresion": "tristeza"})])
    band = estandarte(60, 1110, 560, fase=0) + estandarte(850, 1060, 500, fase=.6)
    return Plano(uid, dur, escena, detras=band + sombra(240, 1200, 130) + sombra(790, 1200, 130) + sombra(512, 1240, 100),
                 actores=[(ligero(s1), Encuadre(232, 1196, .86), entra(dur, -40, 30, .5)),
                          (ligero(s2), Encuadre(792, 1196, .86), entra(dur, 40, 30, .5)),
                          (ligero(kuro), Encuadre(512, 1240, .86), entra(dur, 0, 46, .5))],
                 atmosfera=hojas(602, 16, viento=420) + atm.polvo(603, 24, "#ffd0a0", 500, 1300, 0.7),
                 vineta=0.55, foco=(512, 760), t_foto=2.8)


def S007():
    """Sobre el hombro del Lobo: al fondo, en los juncos, le espera Genichiro."""
    uid, dur = "S007", DUR["S007"]
    escena = campo_juncos(uid, 860, (660, 500, 220))
    pose = FIRME.con(objeto="arco", brazo_b=((62, 20), (70, 40)), mano_b="puno", cabeza_baja=8)
    gen = Actor(GENICHIRO, pose, Vista(giro=-18), "desprecio", (-.3, .2), borde="#ffe090", luz=-1, parpadeos=(),
                claves=[(1.4, {}), (2.1, {"pose": pose.con(cabeza_baja=14), "expresion": "determinacion"})])
    lobo = Actor(LOBO_SANO, EN_GUARDIA.con(objeto="katana:-64", cabeza_giro=4), Vista(giro=150), "furia", borde="#ffd878",
                 luz=1, penumbra=0.18, parpadeos=(),
                 claves=[(0.2, {}), (1.2, {"pose": EN_GUARDIA.con(objeto="katana:-50", torso=14, cabeza_giro=8)})])
    return Plano(uid, dur, escena, detras=rayo(580, 100, 640, 820, 71, 1.6, 1.3, 12) + sombra(668, 1062, 120),
                 actores=[(gen, Encuadre(668, 1066, .74), entra(dur, 0, 24, .5)),
                          (lobo, Encuadre(250, 1640, 1.45), entra(dur, -130, 40, .5))],
                 delante=juncos(701, 1470, 9, 260),
                 atmosfera=hojas(702, 12, viento=-520) + atm.niebla(uid, 703, 1120, "#e0b888", 0.35, 5) + destello(1.6, "#bfe6ff", 0.3, 0.3),
                 vineta=0.55, foco=(620, 640), t_foto=2.9)


def S008():
    """El corte: un arco de luz, el brazo se pierde (solo manga vacía) y el Lobo cae."""
    uid, dur = "S008", DUR["S008"]
    escena = campo_juncos(uid, 900, (720, 460, 150))
    corte = 0.95
    alto = EN_GUARDIA.con(brazo_a=((100, 30), (148, 20)), brazo_b=((60, 40), (20, 90)), objeto="katana:-112")
    bajo = EN_GUARDIA.con(brazo_a=((40, 60), (30, 60)), brazo_b=((30, 30), (-10, 80)), torso=18, objeto="katana:146")
    gen = Actor(GENICHIRO, alto, Vista(giro=44), "furia", borde="#ffe090", luz=-1, parpadeos=(),
                claves=[(corte - .2, {}), (corte + .08, {"pose": bajo}), (2.4, {}), (3.0, {"pose": DE_PIE.con(objeto="katana:104", cabeza_baja=12), "expresion": "desprecio"})])
    antes = Actor(LOBO_SANO, EN_GUARDIA.con(objeto="katana:-58"), Vista(giro=-34), "determinacion", borde="#ffd878", luz=1, parpadeos=(),
                  claves=[(corte - .1, {})])
    cae = DE_PIE.con(pierna_a=((8, 76), (3, -10)), pierna_b=((8, 6), (4, -84)), torso=30, cabeza_baja=22,
                     brazo_a=((30, 36), (10, 30)), brazo_b=((24, 10), (10, 10)), mano_a="abierta")
    desp = Actor(LOBO_MANCO, cae.con(torso=8, cabeza_baja=0), Vista(giro=-34), "dolor", borde="#ffd878", luz=1, parpadeos=(),
                 claves=[(corte + .15, {}), (corte + .9, {"pose": cae}), (2.6, {}), (3.3, {"pose": cae.con(torso=46, cabeza_baja=28), "expresion": CERRADOS})])
    enc_l = Encuadre(662, 1232, 1.08)
    lobo = (se_va(suelto(uid + "la", ligero(antes), enc_l, dur), corte, .05)
            + aparece(suelto(uid + "ld", ligero(desp), enc_l, dur), corte, .05))
    return Plano(uid, dur, escena,
                 detras=rayo(130, 60, 250, 760, 81, 0.1, 1.2) + sombra(290, 1210, 150) + sombra(710, 1240, 170),
                 actores=[(f"<g>{entra(dur, 40, 0, .4)}{lobo}</g>", None),
                          (ligero(gen), Encuadre(218, 1190, .92), entra(dur, -60, 0, .4))],
                 delante=juncos(801, 1420, 10, 190) + tajo(540, 830, 280, 220, 380, corte, .16, ancho=50),
                 atmosfera=hojas(802, 16, viento=-520) + destello(corte, "#ffffff", 0.85, 0.4)
                 + aparece(r(0, 0, W, H, "#0a0414"), 2.9, .9, .4),
                 rotulos=[rotulo("GENICHIRO", 310, 84, t=0.25, caja=ROJO)],
                 vineta=0.6, foco=(512, 820), t_foto=2.1)


def S009():
    """Primerísimo: el Lobo abre los ojos, brilla la sangre y aparece 回生."""
    uid, dur = "S009", DUR["S009"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#12060e") + aparece(atm.brillo(uid + "a", 512, 900, 760, 760, "#e8202a", 0.85), 0.25, 1.0)
             + atm.brillo(uid + "b", 512, 900, 500, 500, "#5a1a3a", 0.7))
    base = DE_PIE.con(cabeza_baja=6)
    lobo = Actor(LOBO_MANCO, base, Vista(giro=8), CERRADOS, borde="#ff4a3a", luz=1, parpadeos=(),
                 claves=[(0.95, {}), (1.2, {"expresion": "sorpresa", "pose": base.con(cabeza_baja=0)}), (1.9, {}),
                         (2.4, {"expresion": "determinacion", "pose": base.con(cabeza_baja=8)})])
    enc = encuadrar("primer", rig.Esqueleto(LOBO_MANCO, base, lobo.vista), x=512, ajuste=0.86, dy=310)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(lobo, enc, entra(dur, 0, 60, .45))],
                 delante=kanji_resurreccion(512, 370, 1.05, 0.35),
                 atmosfera=petalos(902, 16, y0=200, viento=80) + atm.polvo(903, 46, "#ff6a5a", 200, 1400, 0.9) + destello(0.95, "#ff5a4a", 0.55, 0.45),
                 vineta=0.62, foco=(512, 800), t_foto=2.5)


def _protesis_grande(t0, dur):
    """El brazo de madera y hierro en grande, con sus armas saliendo una a una."""
    a, b = (-250, 90), (170, -40)
    g = p_(capsula(a, 96, b, 74), MADERA, 10)
    for u in (0.08, 0.5, 0.93):
        (x, y), r_ = lerp(a, b, u), 96 - 22 * u + 8
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        g += f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)})">{r(-19, -r_, 38, 2 * r_, HIERRO, 8, 8)}</g>'
    g += p_("M -186 40 L -70 6 M -180 118 L -40 74 M 20 -36 L 92 -56", borde=9, color=claro(MADERA, .3))
    g += "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{ORO}" stroke="{TINTA}" stroke-width="5"/>'
                 for x, y in ((-228, 58), (-214, 128), (-40, 0), (-24, 66), (150, -74), (164, -4)))
    mano = escribir([manos.mano("abierta", (b[0] + 66, b[1] - 20), math.radians(-18), 1, 3.0, HIERRO, 2.6, "#3a3d4a")])

    def sale(svg, x, y, t):
        return (f'<g transform="translate({x} {y})"><g transform="scale(0)">'
                + transforma("scale", [0, t, t + .2, t + .34], ["0", "0", "1.2", "1"], dur, LLEGA) + svg + "</g></g>")

    estrella = "".join(f'<g transform="rotate({k * 45})">' + p_("M -16 -30 L 0 -126 L 16 -30 Z", ACERO, 7) + "</g>" for k in range(8))
    shuriken = (p_("M 0 90 V 0", borde=30) + p_("M 0 90 V 0", borde=16, color=HIERRO)
                + f'<g>{ciclo("rotate", ["0", "360"], 1.1, curvas="0 0 1 1")}{estrella}<circle r="36" fill="{HIERRO}" stroke="{TINTA}" stroke-width="7"/></g>')
    hacha = (p_("M 0 110 L 20 -90", borde=36) + p_("M 0 110 L 20 -90", borde=20, color=MADERA_OSC)
             + p_("M 14 -96 C 80 -190 170 -130 164 -30 C 118 -66 74 -50 8 -36 Z", ACERO, 8))
    fuego = (p_(capsula((0, 30), 30, (30, -20), 26), HIERRO, 7) + llama(40, -34, .78, .2))
    return (g + mano + sale(shuriken, -240, -90, t0 + .25) + sale(f'<g transform="scale(1.2)">{hacha}</g>', 6, -112, t0 + .7) + sale(fuego, 230, -120, t0 + 1.15))


def S010():
    """El Escultor entrega el brazo prostético; las armas van saliendo."""
    uid, dur = "S010", DUR["S010"]
    escena = templo(uid, 900)
    pose = DE_PIE.con(brazo_a=((30, 40), (20, 82)), mano_a="abierta", cabeza_baja=8)
    esc_ = Actor(ESCULTOR, pose, Vista(giro=14), SERENO, (0, .5), borde="#ffc070", luz=-1, parpadeos=(0.9, 3.0),
                 claves=[(0.6, {}), (1.5, {"pose": pose.con(cabeza_baja=2, cabeza_ladeo=-6), "expresion": "neutral", "mirada": (0, 0)})])
    enc = encuadrar("medio", rig.Esqueleto(ESCULTOR, pose, esc_.vista), x=500, ajuste=0.9, dy=60)
    brazo = (f'<g transform="translate(512 1100) scale(1.02) rotate(-6)">'
             + anim("translate", [0, .55], ["-420 120", "0 0"], dur, _protesis_grande(0.3, dur)) + "</g>")
    return Plano(uid, dur, escena, actores=[(esc_, enc, entra(dur, 0, 60, .45))], delante=brazo,
                 atmosfera=atm.polvo(1002, 34, "#ffd890", 300, 1300, 0.8) + destello(0.5, "#ffe0a0", 0.35, 0.3),
                 vineta=0.6, foco=(512, 800), t_foto=2.3)


def S011():
    """El Lobo abre la celda y tiende la mano de hierro a Kuro."""
    uid, dur = "S011", DUR["S011"]
    fondo = (cielo(uid, 1020, [(0, "#1a0e1c"), (1, "#3c2430")]) + r(262, 300, 500, 720, "#c8905a", 10)
             + atm.brillo(uid + "a", 512, 620, 430, 560, "#ffd27a", 0.9) + r(262, 300, 500, 30, "#5a3020", 7))
    medio = r(esc.X0, 1020, 1320, H, "#3a2224", 8)
    for x in range(-100, 1200, 130):
        medio += p_(f"M {x} 1020 L {f(512 + (x - 512) * 2.3)} 1600", borde=6, color="#241416")
    medio += r(214, 250, 54, 780, "#4a2a1e", 8) + r(756, 250, 54, 780, "#4a2a1e", 8) + r(190, 230, 650, 70, "#4a2a1e", 8)
    medio += vela(uid + "a", 130, 560, 1.1) + vela(uid + "b", 900, 560, 1.1, .4)
    reja = "".join(r(x, 310, 22, 710, "#5a3424", 6) for x in range(268, 520, 62)) + r(262, 520, 250, 26, "#6a4030", 6) + r(262, 820, 250, 26, "#6a4030", 6)
    reja = anim("translate", [0, .1, 1.0], ["120 0", "120 0", "-250 0"], dur, reja, SUAVE)
    kuro = Actor(KURO, DE_PIE, Vista(giro=-26), "sorpresa", (-.5, -.3), borde="#ffe0a0", luz=1, parpadeos=(1.9,),
                 claves=[(1.0, {}), (1.8, {"pose": DE_PIE.con(brazo_a=((30, 44), (20, 66)), mano_a="abierta", cabeza_baja=-4), "expresion": "feliz"})])
    tiende = ARRODILLADO.con(brazo_b=((24, 50), (30, 80)), mano_b="abierta", brazo_a=((14, 14), (-6, 40)), cabeza_baja=0, torso=8)
    lobo = Actor(LOBO, ARRODILLADO.con(cabeza_baja=6), Vista(giro=48), "determinacion", (.5, -.2), borde="#ffc070", luz=1,
                 claves=[(0.4, {}), (1.3, {"pose": tiende, "expresion": "neutral"})])
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(630, 1140, 110) + sombra(300, 1240, 180),
                 actores=[(kuro, Encuadre(636, 1140, .9), entra(dur, 40, 0, .6)),
                          ("<g>" + reja + "</g>", None),
                          (lobo, Encuadre(282, 1240, 1.04), entra(dur, -90, 0, .5))],
                 atmosfera=atm.polvo(1102, 30, "#ffe0a0", 300, 1200, 0.8) + petalos(1103, 6, y0=100, viento=260),
                 vineta=0.66, foco=(512, 700), t_foto=2.4)


def S012():
    """Sobre el hombro del Lobo: Kuro, serio, le pide algo inesperado."""
    uid, dur = "S012", DUR["S012"]
    escena = noche_bambu(uid, 1100, (610, 560, 280))
    base = DE_PIE.con(cabeza_baja=10)
    firme = DE_PIE.con(brazo_a=((14, 30), (-50, 90)), mano_a="puno", cabeza_baja=2)
    kuro = Actor(KURO, base.con(brazo_a=((8, 10), (4, 10))), Vista(giro=-20), "tristeza", (-.2, .9), borde="#cfe8ff", luz=-1,
                 parpadeos=(1.0, 3.2),
                 claves=[(0.8, {}), (1.5, {"pose": firme, "expresion": "determinacion", "mirada": (-.5, 0)})])
    lobo = Actor(LOBO, DE_PIE, Vista(giro=158), "neutral", borde="#8ad8d0", luz=1, penumbra=0.28, parpadeos=(),
                 claves=[(1.9, {}), (2.6, {"pose": DE_PIE.con(cabeza_ladeo=-9)})])
    enc = encuadrar("medio", rig.Esqueleto(KURO, firme, kuro.vista), x=610, ajuste=0.8, dy=170)
    return Plano(uid, dur, escena, actores=[(kuro, enc, entra(dur, 30, 40, .5)), (lobo, Encuadre(172, 1780, 1.6), entra(dur, -100, 0, .5))],
                 atmosfera=petalos(1202, 16, y0=0, viento=-240) + atm.niebla(uid, 1203, 1340, "#8ac0c0", 0.35, 5),
                 vineta=0.6, foco=(600, 620), t_foto=2.6)


def _dragon(uid):
    """El Dragón: cuerpo de serpiente entre las nubes, cabeza con cuernos y bigotes."""
    d = "M -180 560 C 40 300 260 330 380 480 S 640 700 790 560 S 900 330 720 320"
    g = p_(d, borde=130) + p_(d, borde=112, color="#e8e2d0")
    g += (f'<path d="{d}" fill="none" stroke="#c9b98a" stroke-width="60" stroke-dasharray="8 34"/>'
          f'<path d="{d}" fill="none" stroke="#d9a93a" stroke-width="16"/>')
    cab = (p_("M 40 -40 C 90 -90 150 -70 170 -30 M 20 -60 C 40 -150 110 -160 150 -200 M 60 -110 l -10 -60", borde=30)
           + p_("M 40 -40 C 90 -90 150 -70 170 -30 M 20 -60 C 40 -150 110 -160 150 -200 M 60 -110 l -10 -60", borde=14, color=ORO)
           + p_("M 90 -40 C 40 -100 -60 -84 -110 -20 L -200 6 Q -214 34 -180 46 L -100 40 L -150 92 Q -70 110 -10 76 C 50 90 120 50 90 -40 Z", "#efe9d8", 9)
           + p_("M -190 44 L -100 40 L -146 88 Q -100 80 -60 56 Z", "#8a1e24", 6)
           + p_("M -180 44 l 14 22 l 12 -22 l 14 22 l 12 -22 l 14 20 l 12 -22", "#ffffff", 4)
           + '<ellipse cx="-44" cy="-26" rx="22" ry="14" fill="#ff3a2a" stroke="#0f0e26" stroke-width="7"/><circle cx="-48" cy="-26" r="6" fill="#0f0e26"/>'
           + p_("M -180 2 C -260 -20 -250 -100 -300 -110 M -150 -6 C -190 -60 -150 -120 -190 -160", borde=12, color="#d9a93a"))
    cab = f'<g transform="translate(700 322) scale(1.15)">{cab}</g>'
    return f'<g>{ciclo("translate", ["0 0", "-16 22", "0 0"], 3.4)}{g}{cab}</g>'


def _hueste(semilla, y, n, s, color, x0=-40, x1=1064):
    """Fila de soldados en silueta con casco, escudo y lanza, que marchan."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1) + rnd.uniform(-14, 14)
        g = (p_("M 40 40 V -250", borde=9, color=color) + p_("M 28 -246 L 40 -306 L 52 -246 Z", color)
             + p_("M -46 120 Q -42 -40 0 -44 Q 44 -40 46 120 Z", color) + f'<circle cx="0" cy="-72" r="34" fill="{color}"/>'
             + p_("M -62 -84 Q 0 -168 62 -84 Z", color))
        mov = ciclo("translate", ["0 0", "0 -16", "0 0"], rnd.uniform(.7, 1.0), rnd.uniform(0, 1))
        out += f'<g transform="translate({f(x)} {f(y + rnd.uniform(-10, 10))}) scale({f(s)})"><g>{mov}{g}</g></g>'
    return out


def S013():
    """Gran general: el Dragón en un cielo rojo sobre dos huestes en guerra."""
    uid, dur = "S013", DUR["S013"]
    fondo = (cielo(uid, 980, [(0, "#23060e"), (0.55, "#8a1e22"), (1, "#f08a34")]) + disco(uid, 512, 700, 150, "#ffd98a", "#ff8a3a")
             + _dragon(uid) + montes(980, 131, 200, "#4a1420"))
    medio = (r(esc.X0, 980, 1320, H, "#33101a", 7) + _hueste(132, 960, 16, .42, "#4a1a22") + castillo(150, 1000, .3, "#5a2a30", "#2a0e16")
             + _hueste(133, 1070, 9, .66, "#250a14", -80, 480) + _hueste(134, 1070, 9, .66, "#250a14", 560, 1110))
    medio += "".join(estandarte(x, y, h, c, fase=i * .4) for i, (x, y, h, c) in
                     enumerate(((90, 1180, 360, "#8a1e24"), (430, 1150, 300, "#2a2a3a"), (860, 1190, 380, "#8a1e24"))))
    medio += llama(320, 1180, .7) + llama(720, 1150, .55, .3) + llama(960, 1250, .9, .5)
    cuerpo = zoom(medio, 512, 1000, [0, dur], [1.0, 1.07], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, cuerpo, ""),
                 atmosfera=atm.humo(uid + "a", 250, 1150, "#2a1018", 6, 420, 3.2, 1.3) + atm.humo(uid + "b", 800, 1120, "#2a1018", 6, 440, 3.6, 1.4)
                 + atm.polvo(1302, 60, "#ffa040", 300, 1400, 1.0) + destello(0.05, "#ffb060", 0.5, 0.35),
                 vineta=0.6, foco=(520, 620), t_foto=2.6)


def _objeto(uid, x, y, t, dibujo, halo, dur, fase=0.0):
    g = (atm.brillo(uid, 0, 0, 130, 130, halo, 0.9) + '<circle r="86" fill="none" stroke="#ffe6a0" stroke-width="6" stroke-dasharray="14 18">'
         + '<animateTransform attributeName="transform" type="rotate" dur="7s" repeatCount="indefinite" values="0;360"/></circle>'
         + f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 1.8, fase)}{dibujo}</g>')
    return (f'<g transform="translate({x} {y})"><g transform="scale(0)">'
            + transforma("scale", [0, t, t + .25, t + .4], ["0", "0", "1.25", "1"], dur, LLEGA) + g + "</g></g>")


def S014():
    """Medio: el Lobo reúne los objetos del ritual, que flotan a su alrededor."""
    uid, dur = "S014", DUR["S014"]
    escena = templo(uid, 1000)
    base = DE_PIE.con(brazo_a=((24, 30), (-10, 92)), brazo_b=((24, 30), (-10, 92)), mano_a="abierta", mano_b="abierta", cabeza_baja=14)
    lobo = Actor(LOBO, base, Vista(giro=-10), "neutral", (-.6, -.2), borde="#ffd27a", luz=1, parpadeos=(1.7,),
                 claves=[(0.8, {"mirada": (.6, -.2)}), (1.5, {"mirada": (0, -.8), "expresion": "determinacion", "pose": base.con(cabeza_baja=2)})])
    enc = encuadrar("medio", rig.Esqueleto(LOBO, base, lobo.vista), x=512, ajuste=0.86, dy=190)
    hoja_ = ('<g transform="rotate(-48)">' + escribir([_espada(-52, 14, 0, 0.5, 9, 230, "#ff9a8a", ROJO)]) + "</g>")
    loto = ("".join(f'<g transform="rotate({a})">' + p_("M 0 18 C -34 -6 -24 -50 0 -66 C 24 -50 34 -6 0 18 Z", "#ffb0c4", 6) + "</g>"
                    for a in (-72, 72, -36, 36, 0)) + p_("M -50 20 Q 0 54 50 20 Z", "#4a8a54", 6))
    rollo = (r(-44, -46, 88, 92, "#f4e8c8", 7) + r(-58, -64, 116, 26, "#8a2a2a", 7, 12) + r(-58, 38, 116, 26, "#8a2a2a", 7, 12)
             + p_("M 18 -26 v 52 M -6 -22 v 36 M -28 -26 v 46", borde=8))
    objetos = (_objeto(uid + "a", 200, 640, 0.2, hoja_, "#ff5a3a", dur) + _objeto(uid + "b", 512, 345, 0.65, loto, "#ffb0d0", dur, .5)
               + _objeto(uid + "c", 824, 640, 1.1, rollo, "#ffd27a", dur, 1.0))
    return Plano(uid, dur, escena, actores=[(lobo, enc, entra(dur, 0, 70, .45))], delante=objetos,
                 atmosfera=atm.polvo(1402, 44, "#ffe0a0", 250, 1300, 0.9),
                 vineta=0.62, foco=(512, 700), t_foto=2.3)


def S015():
    """General: el castillo de Ashina arde y sus estandartes caen."""
    uid, dur = "S015", DUR["S015"]
    escena = monte_ashina(uid, 940, (512, 800, 0.82), arder=True)
    fuegos = (llama(350, 690, .75, .1, 0.15) + llama(660, 690, .9, .4, 0.4) + llama(512, 520, .65, .2, 0.8)
              + llama(420, 800, .8, .6, 1.1) + llama(590, 440, .5, .3, 1.4) + llama(300, 830, 1.0, 0, 0.0))

    def cae(x, y, t, ang):
        return (f'<g transform="translate({x} {y})"><g>' + transforma("rotate", [0, t, t + 1.2], ["0", "0", str(ang)], dur, ARRANCA)
                + estandarte(0, 0, 500, fase=x % 2) + "</g></g>")

    huyen = _hueste(151, 1190, 8, .62, "#170810")
    huyen = anim("translate", [0, dur], ["0 0", "-170 0"], dur, huyen, "0.3 0.2 0.7 0.8")
    return Plano(uid, dur, escena, detras=fuegos + cae(150, 1150, 0.5, -74) + cae(860, 1160, 1.1, 70) + huyen
                 + llama(60, 1300, 1.3, .2) + llama(970, 1320, 1.2, .5),
                 atmosfera=atm.humo(uid + "a", 440, 440, "#1c0c14", 7, 420, 3.4, 1.7) + atm.humo(uid + "b", 620, 520, "#2a1418", 7, 460, 3.0, 1.5)
                 + atm.polvo(1502, 60, "#ffb040", 300, 1400, 1.0),
                 vineta=0.62, foco=(512, 700), t_foto=2.3)


def S016():
    """Contrapicado: el Búho alarga la mano hacia el poder; la traición."""
    uid, dur = "S016", DUR["S016"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#1a0814") + atm.brillo(uid + "a", 512, 1180, 800, 800, "#e8402a", 0.85)
             + luna(uid, 780, 330, 120, "#ff8a6a", "#ff3a2a") + montes(1180, 161, 200, "#22060e"))
    base = FIRME.con(cabeza_baja=14, brazo_a=((22, 6), (14, 20)), objeto="katana:104")
    agarra = base.con(brazo_b=((70, 44), (104, 60)), mano_b="abierta", torso=8, cabeza_baja=12, cabeza_ladeo=7)
    buho = Actor(BUHO, base, Vista(giro=-12, picado=-15), CODICIA, (0, .7), borde="#ff6a3a", luz=1, parpadeos=(2.3,),
                 claves=[(0.5, {}), (1.5, {"pose": agarra})])
    enc = encuadrar("contrapicado", rig.Esqueleto(BUHO, base, buho.vista), x=512, ajuste=0.82, dy=280)
    poder = (f'<g transform="translate(806 650)"><g>{ciclo("translate", ["0 0", "0 -22", "0 0"], 1.6)}'
             f'<g>{ciclo("scale", ["1", "1.18", "1"], .9)}{atm.brillo(uid + "p", 0, 0, 190, 190, "#ff3a3a", 1.0)}</g>'
             f'<circle r="52" fill="#d81e2a" stroke="{TINTA}" stroke-width="8"/><ellipse cx="-16" cy="-18" rx="20" ry="13" fill="#ffd0c8"/></g></g>')
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(buho, enc, entra(dur, 0, -70, .5))], delante=aparece(poder, 0.3, .6),
                 atmosfera=hojas(1602, 18, viento=-420, colores=("#8a7060", "#5a4438", "#b0987a")) + atm.niebla(uid, 1603, 1300, "#8a2a30", 0.5, 6)
                 + destello(0.1, "#ff5a3a", 0.5, 0.35),
                 rotulos=[rotulo("TRAICIÓN", 320, 96, t=0.55, caja=ROJO)],
                 vineta=0.66, foco=(512, 660), t_foto=2.6)


def S017():
    """El duelo en los juncos: un destello, y el Búho cae de rodillas ante el Lobo."""
    uid, dur = "S017", DUR["S017"]
    escena = campo_juncos(uid, 880, (512, 540, 230))
    golpe = 0.75
    carga = EN_GUARDIA.con(brazo_a=((90, 40), (140, 30)), objeto="katana:-132", torso=4)
    final = EN_GUARDIA.con(brazo_a=((46, 50), (50, 40)), torso=20, objeto="katana:14", pierna_a=((14, -30), (10, -40)), pierna_b=((14, 40), (10, -4)))
    lobo = Actor(LOBO, carga, Vista(giro=58), "furia", borde="#ffd878", luz=1, parpadeos=(),
                 claves=[(golpe - .2, {}), (golpe + .08, {"pose": final}), (1.7, {}), (2.3, {"pose": EN_GUARDIA.con(brazo_a=((20, 10), (14, 20)), objeto="katana:100"), "expresion": "tristeza"})])
    de_pie = FIRME.con(objeto="katana:-60", brazo_a=((40, 40), (20, 80)), mano_a="puno")
    caido = DE_PIE.con(pierna_a=((8, 84), (3, -2)), pierna_b=((8, -4), (4, -90)), torso=24, cabeza_baja=24,
                       brazo_a=((16, 24), (6, 30)), brazo_b=((16, 24), (6, 30)))
    buho = Actor(BUHO, de_pie, Vista(giro=-48), "furia", borde="#ffd878", luz=-1, parpadeos=(),
                 claves=[(golpe + .1, {}), (golpe + .8, {"pose": caido, "expresion": "dolor"})])
    suelta = (f'<g transform="translate(850 900)"><g>' + transforma("translate", [0, golpe, golpe + .7], ["0 0", "0 0", "60 330"], dur, ARRANCA)
              + "<g>" + transforma("rotate", [0, golpe, golpe + .7], ["0", "0", "260"], dur, SUAVE)
              + aparece(escribir([_espada(-110, 0, 0, .8, 7)]), golpe, .05) + "</g></g></g>")
    return Plano(uid, dur, escena, detras=sombra(276, 1230, 140) + sombra(760, 1230, 190),
                 actores=[(ligero(buho), Encuadre(752, 1232, .9), entra(dur, 40, 0, .4)),
                          (ligero(lobo), Encuadre(268, 1232, .98), transforma("translate", [0, golpe - .15, golpe + .12], ["-170 0", "-120 0", "30 0"], dur, ARRANCA))],
                 delante=suelta + juncos(1701, 1420, 10, 190) + tajo(540, 800, 240, 200, 380, golpe, .16, ancho=46),
                 atmosfera=hojas(1702, 26, viento=600, y0=300, colores=("#a89078", "#6a5446", "#d8c8b0")) + destello(golpe, "#ffffff", 0.8, 0.4),
                 vineta=0.55, foco=(512, 820), t_foto=2.6)


def S018():
    """Primer plano: Kuro cierra los ojos con una sonrisa en paz; los pétalos se lo llevan."""
    uid, dur = "S018", DUR["S018"]
    fondo = (cielo(uid, 1100, [(0, "#2a2460"), (0.5, "#a85a88"), (1, "#ffc8a0")]) + luna(uid, 512, 640, 330, "#fff4e0", "#ffc8d8")
             + montes(1140, 181, 170, "#5a3460"))
    base = DE_PIE.con(cabeza_baja=14)
    kuro = Actor(KURO, base, Vista(giro=6), SERENO, (0, .6), borde="#ffd0e0", luz=1, parpadeos=(0.5,),
                 claves=[(0.9, {}), (1.6, {"pose": base.con(cabeza_baja=2), "mirada": (0, 0)}), (2.5, {}),
                         (3.2, {"pose": base.con(cabeza_baja=4, cabeza_ladeo=8), "expresion": PAZ})])
    enc = encuadrar("primer", rig.Esqueleto(KURO, base, kuro.vista), x=512, ajuste=0.8, dy=200)
    remolino = petalos(1803, 22, y0=800, y1=1400, viento=-300, s=(1.2, 2.4))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(kuro, enc, entra(dur, 0, 50, .5))],
                 atmosfera=petalos(1802, 34, y0=0, viento=320) + aparece(remolino, 2.4, 1.2) + atm.polvo(1804, 30, "#fff0d0", 300, 1300, 0.9)
                 + aparece(atm.brillo(uid + "fin", 512, 900, 700, 800, "#fff4ec", 0.45), 3.3, 1.2),
                 vineta=0.5, foco=(512, 660), t_foto=3.8)


def _bufanda_colgada(x, y, s):
    def d(v, k):
        return (f"M {-30 * k} 0 C {-60 * k} 120 {-20 * k + v} 220 {-58 * k + v * 1.6} 340 L {-30 * k + v} 316 L {-24 * k + v * 1.5} 372 "
                f"L {-2 * k + v} 326 L {16 * k + v * 1.6} 356 C {20 * k + v} 220 {6 * k} 120 {30 * k} 0 Z")

    def cola(col, k, per):
        return (f'<path d="{d(0, k)}" fill="{col}" stroke="{TINTA}" stroke-width="7" stroke-linejoin="round">'
                + _vaiven(d(0, k), d(34, k), per) + "</path>")

    return (f'<g transform="translate({x} {y}) scale({s})"><g transform="translate(34 0) rotate(-6)">{cola(ROJO_OSC, .9, 2.4)}</g>'
            f'{cola(ROJO, 1.1, 1.9)}' + p_("M -52 4 Q 0 -30 66 2 Q 56 34 0 34 Q -52 32 -52 4 Z", ROJO, 7)
            + '<circle cx="4" cy="-8" r="12" fill="#3a2418" stroke="#0f0e26" stroke-width="5"/></g>')


def S019():
    """General al amanecer: el Lobo, ya escultor, talla un Buda; la bufanda cuelga; el recuerdo del viejo."""
    uid, dur = "S019", DUR["S019"]
    escena = templo(uid, 900, amanecer=True)
    sentado = DE_PIE.con(pierna_a=((28, 82), (-40, 10)), pierna_b=((28, 82), (-40, 10)), torso=16, cabeza_baja=20,
                         brazo_a=((34, 30), (30, 66)), brazo_b=((18, 42), (10, 84)), mano_a="puno", mano_b="sujeta", objeto="cincel")
    golpe = sentado.con(brazo_a=((48, 26), (70, 56)))
    claves = [(0.3, {})]
    t = 0.3
    while t + .55 < DUR["S019"]:
        claves += [(t + .3, {"pose": golpe}), (t + .48, {"pose": sentado})]
        t += .62
    lobo = Actor(LOBO_ESCULTOR, golpe, Vista(giro=44), "neutral", (.4, .6), borde="#ffd9a0", luz=1, parpadeos=(1.6, 3.4), claves=claves)
    virutas = "".join(
        f'<path d="M -10 0 q 10 -14 22 0 q -10 6 -22 0 Z" fill="#d8a060" stroke="{TINTA}" stroke-width="3">'
        f'<animateTransform attributeName="transform" type="translate" dur="0.62s" begin="{f(-i * .1)}s" repeatCount="indefinite" '
        f'values="{560 + i * 8} 1010;{600 + i * 22} {960 - i * 10};{640 + i * 30} 1200"/></path>' for i in range(6))
    viejo = figura(ESCULTOR, DE_PIE.con(cabeza_baja=12), 262, 1010, .86, uid + "v", 22, "neutral", respira=False)
    viejo = aparece(silueta(viejo, uid + "s", "#fff4d8", 1, 0.55), 1.7, 1.0, 0.6)
    return Plano(uid, dur, escena, detras=viejo + _bufanda_colgada(800, 500, 1.05) + sombra(350, 1232, 200) + sombra(720, 1210, 140),
                 actores=[(buda(714, 1200, 1.12, "#c08a4c", halo=False), None),
                          (lobo, Encuadre(372, 1226, 1.18), entra(dur, -40, 30, .5))],
                 delante=virutas + vela(uid + "c", 910, 1150, 1.0),
                 atmosfera=petalos(1902, 14, y0=0, viento=240) + atm.polvo(1903, 40, "#fff0c0", 300, 1300, 0.9),
                 vineta=0.5, foco=(512, 800), t_foto=3.2)


def S020():
    """El cierre: en el cielo del amanecer, la sonrisa de Kuro; abajo, el Lobo de espaldas con su talla."""
    uid, dur = "S020", DUR["S020"]
    hz = 1000
    fondo = (cielo(uid, hz, [(0, "#4a4a8a"), (0.5, "#e88a7a"), (1, "#fff0cc")]) + disco(uid, 512, 1000, 170, "#fff6d8", "#ffd27a", 0.9))
    cabeza = figura(KURO, DE_PIE.con(cabeza_ladeo=7), 512, 1800, 1.75, uid + "k", -6, PAZ, respira=False)
    fundido = (f'<linearGradient id="{uid}fg" x1="0" y1="0" x2="0" y2="1"><stop offset="0.66" stop-color="#fff"/>'
               f'<stop offset="0.93" stop-color="#000"/></linearGradient><mask id="{uid}m" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
               f'<rect width="{W}" height="1000" fill="url(#{uid}fg)"/></mask>')
    espiritu = fundido + aparece(f'<g mask="url(#{uid}m)">{cabeza}</g>', 0.15, 1.4, 0.66)
    fondo += f'<g>{entra(dur, 0, 50, 2.0)}{espiritu}</g>' + montes(hz, 201, 190, "#8a5a7a") + atm.niebla(uid, 202, hz - 10, "#fff4e4", 0.8, 7)
    medio = (p_("M -140 1600 V 1180 Q 300 1080 620 1130 Q 900 1160 1180 1110 V 1600 Z", "#3a2030", 9)
             + juncos(203, 1210, 14, 120, color="#e8b860", sombra_="#a87838") + arce(985, 1190, .72, 7))
    poste = r(132, 690, 30, 520, "#4a2a1c", 7) + r(96, 706, 150, 26, "#4a2a1c", 7)
    lobo = Actor(LOBO_ESCULTOR, DE_PIE.con(pierna_a=((28, 82), (-40, 10)), pierna_b=((28, 82), (-40, 10)), cabeza_baja=6),
                 Vista(giro=168), "neutral", borde="#ffd9a0", luz=1, penumbra=0.2, parpadeos=(),
                 claves=[(1.6, {}), (2.6, {"pose": DE_PIE.con(pierna_a=((28, 82), (-40, 10)), pierna_b=((28, 82), (-40, 10)), cabeza_baja=-14)})])
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=poste + _bufanda_colgada(214, 732, .82) + sombra(512, 1262, 170),
                 actores=[(lobo, Encuadre(512, 1268, .84), entra(dur, 0, 40, .5)), (buda(728, 1240, .5, "#b88048", halo=False), None)],
                 delante=juncos(204, 1500, 10, 220),
                 atmosfera=petalos(205, 34, y0=0, viento=300) + atm.polvo(206, 30, "#fff4c8", 300, 1300, 0.9),
                 rotulos=[rotulo("¿Y TÚ?", 320, 100, t=2.2)],
                 vineta=0.45, foco=(512, 700), t_foto=3.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

HOJAS = ("lobo", "kuro", "genichiro", "buho", "escultor")


def hoja_personaje(nombre):
    suelo = 1270
    if nombre == "lobo":
        cuerpo = figura(LOBO, EN_GUARDIA.con(objeto="katana:100", brazo_a=((22, 10), (16, 24)), brazo_b=((34, 14), (20, 50)), mano_b="abierta"),
                        540, suelo, 1.3, "hlobo", 14, "determinacion")
        ancho = 260
    elif nombre == "kuro":
        cuerpo = figura(KURO, DE_PIE, 512, suelo, 1.3, "hkuro", -8, SERENO)
        ancho = 180
    elif nombre == "genichiro":
        pose = FIRME.con(objeto="arco", brazo_b=((28, 20), (20, 60)), mano_b="puno", brazo_a=((22, 10), (16, 24)), mano_a="puno")
        hx, hy = rig.Esqueleto(GENICHIRO, pose, Vista(giro=12)).marca("mano_a")
        cuerpo = (rayo(880, 320, 760, 1100, 3, 0) + figura(GENICHIRO, pose, 470, suelo, 1.24, "hgen", 12, "desprecio")
                  + escribir([_espada(470 + hx * 1.24 - 4, suelo + hy * 1.24 + 14, math.radians(104), 1.1, 5)]))
        ancho = 260
    elif nombre == "buho":
        cuerpo = figura(BUHO, FIRME, 512, suelo, 1.24, "hbuho", -10, "desprecio")
        ancho = 310
    else:
        cuerpo = (buda(806, suelo, 1.0, "#b88048")
                  + figura(ESCULTOR, DE_PIE.con(objeto="cincel", brazo_a=((24, 24), (20, 70)), mano_a="puno"), 410, suelo, 1.26, "hesc", 16, "neutral"))
        ancho = 260
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef0f4"/>{sombra(512, 1286, ancho, .2)}{cuerpo}</svg>')


def aligerar(svg):
    """Los trazados con un decimal: no se nota en pantalla y el fichero pesa mucho menos."""
    def redondo(texto):
        return re.sub(r"-?\d+\.\d+", lambda n: f"{float(n.group()):.1f}".removesuffix(".0"), texto)

    svg = re.sub(r' d="[^"]*"', lambda m: redondo(m.group()), svg)
    # de las animaciones solo se tocan los `values`: redondear los tiempos los rompería
    return re.sub(r'(attributeName="d"[^>]*? values=")([^"]*)', lambda m: m.group(1) + redondo(m.group(2)), svg)


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas_ = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for n in planos:
            plano = PLANOS[n]()
            svg = SALIDA / f"{n}.svg"
            svg.write_text(aligerar(plano.svg()), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{n}.png", plano.foto())
            print(n, "ok", svg.stat().st_size // 1024, "KB", flush=True)
        for n in hojas_:
            tmp = SALIDA / f"_{n}.svg"
            tmp.write_text(hoja_personaje(n), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{n}.png", 0.5)
            tmp.unlink()
            print(n, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
