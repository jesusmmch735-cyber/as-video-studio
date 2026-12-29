"""
«The Last of Us: la historia de Joel»: los 22 planos y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/joel.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/joel.py S003 ellie    # solo esos

Salida: data/ilustraciones/the_last_of_us_la_historia_de_joel/
"""
import json
import math
import os
import random
import sys
import tempfile
from pathlib import Path

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))

from v2 import atmosfera as atm, cara, escenarios, render, rig  # noqa: E402
from v2.atmosfera import brillo, humo, niebla, polvo  # noqa: E402
from v2.base import N, G, TINTA, W, H, f, ciclo, transforma, anima, oscuro, claro, lerp, escribir, union  # noqa: E402
from v2 import manos  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo, FUENTE  # noqa: E402

RAIZ = Path(AQUI).parents[3]
NOMBRE = "the_last_of_us_la_historia_de_joel"
TANDA = RAIZ / "data" / "tandas" / "2026-12-29" / NOMBRE
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2) for p in json.loads((TANDA / "planos.json").read_text("utf-8"))["planos"]}


# ================================================================== reparto

JOEL = Personaje("joel", piel="#d9a178", pelo=("corto", "#5c4a3c"), ojos="#5a4a34", superior="camisa",
                 color="#6b7a52", interior="#8c8474", pantalon="#4a5266", zapatos="#4a3524",
                 mandibula="cuadrada", corpulencia=1.12, barba="completa",
                 accesorios=("canas", "mochila"))
# el mismo Joel veinte años antes: sin canas y sin mochila
JOEL_JOVEN = JOEL.con(nombre="joel_joven", pelo=("corto", "#4a2f1e"), accesorios=())
ELLIE = Personaje("ellie", piel="#f0c4a0", pelo=("corto", "#6e4026"), ojos="#4f7a4a", superior="abrigo",
                  color="#8c4a3a", interior="#c9c0a0", pantalon="#3f4a5e", zapatos="#4a3a30",
                  mandibula="fina", corpulencia=0.78, accesorios=("coleta", "pecas", "mochila"))
SARAH = Personaje("sarah", piel="#f2c9aa", pelo=("melena", "#9a6634"), ojos="#4a6a86", superior="camiseta",
                  color="#7e9ab8", pantalon="#8a7a96", zapatos="#e6ded0", mandibula="fina",
                  corpulencia=0.72, accesorios=("pestanas",))
SOLDADO = Personaje("soldado", piel="#c99a78", pelo=("rapado", "#1c1a14"), superior="militar",
                    color="#4f5638", interior="#3a3f2a", pantalon="#3e442e", zapatos="#1a1a14",
                    mandibula="cuadrada", corpulencia=1.14, accesorios=("casco", "mascara"))
INFECTADO = Personaje("infectado", piel="#9fa97c", pelo=("puntas", "#3c3a28"), ojos="#e0c23c",
                      superior="camisa", color="#6a6350", interior="#8c8a6a", pantalon="#4a4636",
                      zapatos="#2a241a", mandibula="redonda", corpulencia=1.0, accesorios=("hongos",))
MEDICO = Personaje("medico", piel="#e2b596", pelo=("raya", "#5a4a3a"), ojos="#3a4a5a", superior="abrigo",
                   color="#e6ebe4", interior="#6a9a8a", pantalon="#5a8a7e", zapatos="#d8d8d0",
                   mandibula="fina", corpulencia=0.98, accesorios=("mascarilla", "gorro_qx"))
REPARTO = {"joel": JOEL, "ellie": ELLIE, "sarah": SARAH, "soldado": SOLDADO,
           "infectado": INFECTADO, "medico": MEDICO}

LUC_A = Personaje("lucA", piel="#8a5a3c", pelo=("rapado", "#17110f"), superior="militar", color="#54603e",
                  interior="#b9a878", pantalon="#3c3a2c", zapatos="#1c1810", corpulencia=1.06,
                  accesorios=("panuelo",))
LUC_B = Personaje("lucB", piel="#e8b890", pelo=("melena", "#2a1a14"), superior="abrigo", color="#77603c",
                  interior="#4a4a3a", pantalon="#38402e", zapatos="#241c14", mandibula="fina",
                  corpulencia=0.88, accesorios=("banda", "pestanas"))
LUC_C = Personaje("lucC", piel="#d6a27e", pelo=("corto", "#3a2c1e"), superior="militar", color="#6a5a3a",
                  interior="#99906a", pantalon="#2f3326", zapatos="#1c1810", corpulencia=1.12,
                  barba="perilla", accesorios=("gorra_luc",))

DORMIDA = Expresion(ceja_int=-4, ceja_ext=0, ceja_arco=6, parpado=1.0, parpado_inf=0.36, boca_ancho=18,
                    comisura_a=0, comisura_b=0, boca_abajo=4)
ROTO = Expresion(ceja_int=-24, ceja_ext=12, ceja_arco=1, parpado=0.5, parpado_ang=-0.4, boca_ancho=34,
                 comisura_a=14, comisura_b=14, boca_arriba=-8, boca_abajo=18, dientes=0.8, apretados=1,
                 ceno=0.8, lagrima=1)
DUDA = Expresion(ceja_int=-14, ceja_ext=8, ceja_arco=4, parpado=0.3, parpado_ang=-0.15, parpado_inf=0.14,
                 boca_ancho=21, comisura_a=6, comisura_b=-1, ceno=0.3)
SONRISA = Expresion(ceja_int=-8, ceja_ext=-6, ceja_arco=10, parpado=0.16, parpado_inf=0.34,
                    boca_ancho=32, comisura_a=-11, comisura_b=-11, boca_abajo=3)


# ============================================================= ropa y rasgos
# La librería no trae canas, coleta, pecas, máscara de gas, hongos ni mochila:
# se pintan encima de lo suyo, solo en este proceso. Cada forma existe en todas
# las poses (lo oculto va con opacidad 0) para que SMIL pueda interpolar.

_torso_base, _figura_base = rig._torso, rig.figura
_acc_base, _atras_base, _barba_base = cara._accesorios, cara.pelo_detras, cara._barba
GRIS = "#bdb5aa"


def _barba(p, psi, e):
    if "canas" not in p.accesorios:
        return _barba_base(p, psi, e)
    s = math.sin(psi)
    cx, yb = 80 * s, 58 + e.boca_abajo * 0.7
    canas = (f"M {f(cx - 30)} {f(yb + 28)} l 5 20 M {f(cx - 8)} {f(yb + 34)} l 1 22 M {f(cx + 18)} {f(yb + 30)} l -4 20 "
             f"M {f(cx - 62)} 62 l 8 18 M {f(cx + 62)} 62 l -8 18 M {f(cx + 40)} {f(yb + 16)} l -2 16")
    return G(_barba_base(p.con(pelo=("corto", "#8f857a")), psi, e),
             N("path", d=canas, fill="none", stroke="#d8d2c6", stroke_width=5, stroke_linecap="round"))


def _bigote(x, y, color, o, vis):
    return N("path", d=f"M {f(x)} {f(y)} C {f(x + 20)} {f(y - 8)} {f(x + 36)} {f(y + 2)} {f(x + 44)} {f(y + 20)} "
                       f"C {f(x + 28)} {f(y + 10)} {f(x + 14)} {f(y + 9)} {f(x)} {f(y + 8)} "
                       f"C {f(x - 14)} {f(y + 9)} {f(x - 28)} {f(y + 10)} {f(x - 44)} {f(y + 20)} "
                       f"C {f(x - 36)} {f(y + 2)} {f(x - 20)} {f(y - 8)} {f(x)} {f(y)} Z",
             fill=color, stroke=TINTA, stroke_width=o * 0.5, opacity=vis)


def _hongo(x, y, r, giro, color, o):
    """Seta con tallo corto y sombrero moteado, apuntando hacia `giro` grados."""
    return T("translate", f"{f(x)} {f(y)}", T("rotate", giro,
             N("path", d=f"M {f(-r * .3)} 6 L {f(-r * .22)} {f(-r * .7)} L {f(r * .22)} {f(-r * .7)} L {f(r * .3)} 6 Z",
               fill="#e6d6a8", stroke=TINTA, stroke_width=o * 0.7),
             N("path", d=f"M {f(-r)} {f(-r * .6)} C {f(-r)} {f(-r * 1.9)} {f(r)} {f(-r * 1.9)} {f(r)} {f(-r * .6)} "
                         f"C {f(r * .4)} {f(-r * .38)} {f(-r * .4)} {f(-r * .38)} {f(-r)} {f(-r * .6)} Z",
               fill=color, stroke=TINTA, stroke_width=o * 0.85, stroke_linejoin="round"),
             N("circle", cx=-r * .38, cy=-r * 1.1, r=r * .15, fill="#f4e3b0"),
             N("circle", cx=r * .3, cy=-r * 1.3, r=r * .11, fill="#f4e3b0")))


def T(tipo, valor, *hijos):
    n = N("g", list(hijos))
    n.a["_t"] = (tipo, valor)
    return n


def _accesorios(p, psi, o):
    hijos = [_acc_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    frente = 1 if math.cos(psi) > 0.2 else 0
    x = 80 * s
    if p.nombre.startswith("joel"):
        hijos.append(_bigote(x, 40, "#9a9084" if "canas" in ac else p.pelo[1], o, frente))
    if "canas" in ac:
        for lado in (-1, 1):
            lx, k, vis = cara._proy(lado * 1.12, psi, 98)
            hijos.append(N("path", d=f"M {f(lx)} -46 q {f(-lado * 4)} 18 {f(-lado * 2)} 38 M {f(lx - lado * 13 * k)} -60 "
                                     f"q {f(lado * 6)} 16 {f(lado * 4)} 34", fill="none", stroke=GRIS,
                           stroke_width=7, stroke_linecap="round", opacity=vis))
        hijos.append(N("path", d=f"M {f(-30 + 34 * s)} -96 q 24 -14 52 -4 M {f(8 + 34 * s)} -82 q 20 -6 34 6",
                       fill="none", stroke=GRIS, stroke_width=6, stroke_linecap="round", opacity=0.9))
        hijos.append(N("path", d=f"M {f(x - 42)} -60 Q {f(x)} -68 {f(x + 42)} -60 M {f(x - 62)} 12 l 14 8 "
                                 f"M {f(x + 62)} 12 l -14 8", fill="none", stroke=oscuro(p.piel, 0.34),
                       stroke_width=o * 0.6, stroke_linecap="round", opacity=frente))
    if "pecas" in ac:
        for lado in (-1, 1):
            for dx, dy in ((0, 26), (14, 34), (-10, 36), (8, 46), (24, 26)):
                lx, k, vis = cara._proy(lado * 0.5 + lado * dx / 100, psi, 90)
                hijos.append(N("circle", cx=lx, cy=dy, r=3.4, fill="#b06a48", opacity=0.85 * vis))
        hijos.append(N("path", d=f"M {f(x - 12)} 4 l 2 0 M {f(x + 10)} 7 l 2 0", stroke="#b06a48",
                       stroke_width=6, stroke_linecap="round", opacity=frente))
    if "pestanas" in ac or "pecas" in ac:
        for lado in (-1, 1):
            ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = ex + lado * 24 * ek
            hijos.append(N("path", d=f"M {f(a)} -10 l {f(lado * 11 * ek)} -8 M {f(a)} -2 l {f(lado * 12 * ek)} -2",
                           fill="none", stroke=TINTA, stroke_width=o * 0.75, stroke_linecap="round",
                           opacity=ev * 0.9))
    if "coleta" in ac:
        # flequillo de lado y goma de la coleta
        hijos.append(N("path", d=f"M {f(-88 + 60 * s)} -30 C {f(-80 + 60 * s)} -78 {f(-20 + 60 * s)} -100 {f(52 + 60 * s)} -80 "
                                 f"C {f(14 + 60 * s)} -76 {f(-40 + 60 * s)} -62 {f(-60 + 60 * s)} -38 "
                                 f"C {f(-70 + 60 * s)} -26 {f(-80 + 60 * s)} -16 {f(-90 + 60 * s)} -4 Z",
                       fill=p.pelo[1], stroke=TINTA, stroke_width=o * 0.6, stroke_linejoin="round",
                       opacity=frente))
    if "casco" in ac:
        hijos.append(N("path", d="M -122 -26 C -130 -170 130 -170 122 -26 Q 0 -70 -122 -26 Z", fill="#59613f",
                       stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
        hijos.append(N("path", d="M -122 -30 Q 0 -74 122 -30", fill="none", stroke="#3a402a", stroke_width=14))
    if "mascara" in ac:
        hijos.append(N("path", d=f"M {f(x - 80)} -30 C {f(x - 40)} -48 {f(x + 40)} -48 {f(x + 80)} -30 "
                                 f"C {f(x + 92)} 40 {f(x + 60)} 118 {f(x)} 124 C {f(x - 60)} 118 {f(x - 92)} 40 {f(x - 80)} -30 Z",
                       fill="#33372c", stroke=TINTA, stroke_width=o * 1.2, opacity=frente))
        for lado in (-1, 1):
            hijos.append(N("circle", cx=x + lado * 36, cy=-4, r=29, fill="#c8d8a0", stroke=TINTA,
                           stroke_width=o * 1.3, opacity=frente))
            hijos.append(N("path", d=f"M {f(x + lado * 36 - 16)} -12 l 14 -12", stroke="#ffffff", stroke_width=7,
                           stroke_linecap="round", opacity=frente))
        hijos.append(N("circle", cx=x, cy=76, r=33, fill="#1d2018", stroke=TINTA, stroke_width=o, opacity=frente))
        hijos.append(N("path", d=f"M {f(x - 18)} 66 h 36 M {f(x - 22)} 78 h 44 M {f(x - 18)} 90 h 36",
                       stroke="#6a705a", stroke_width=5, stroke_linecap="round", opacity=frente))
    if "hongos" in ac:
        hijos.append(N("path", d="M -96 -70 C -110 -150 110 -160 100 -66 Q 40 -92 0 -74 Q -50 -96 -96 -70 Z",
                       fill="#c4804a", stroke=TINTA, stroke_width=o))
        for hx, hy, r, a, c in ((-84, -86, 32, -48, "#b4543a"), (-30, -120, 44, -14, "#d8974a"),
                                (42, -116, 36, 20, "#b4543a"), (90, -74, 30, 58, "#d8974a"),
                                (8, -108, 24, 4, "#e2b254"), (-108, -20, 22, -84, "#d8974a")):
            hijos.append(_hongo(hx, hy, r, a, c, o))
        hijos.append(N("path", d=f"M {f(x - 74)} 6 q 10 26 2 52 M {f(x + 70)} 30 q -12 16 -8 40",
                       fill="none", stroke="#d8974a", stroke_width=9, stroke_linecap="round", opacity=frente))
    if "mascarilla" in ac:
        hijos.append(N("path", d=f"M {f(x - 66)} 22 Q {f(x)} 6 {f(x + 66)} 22 L {f(x + 52)} 94 Q {f(x)} 122 {f(x - 52)} 94 Z",
                       fill="#9fd0c8", stroke=TINTA, stroke_width=o, stroke_linejoin="round", opacity=frente))
        hijos.append(N("path", d=f"M {f(x - 50)} 46 Q {f(x)} 36 {f(x + 50)} 46 M {f(x - 50)} 68 Q {f(x)} 60 {f(x + 50)} 68 "
                                 f"M {f(x - 66)} 24 L {f(x - 98)} 0 M {f(x + 66)} 24 L {f(x + 98)} 0",
                       fill="none", stroke="#4a7a72", stroke_width=4, opacity=frente))
    if "gorro_qx" in ac:
        hijos.append(N("path", d="M -108 -46 C -124 -170 124 -170 108 -46 Q 0 -86 -108 -46 Z", fill="#6fa89a",
                       stroke=TINTA, stroke_width=o * 1.2))
    if "panuelo" in ac:
        hijos.append(N("path", d="M -108 -40 C -108 -150 108 -150 108 -40 Q 0 -80 -108 -40 Z", fill="#8a7a3a",
                       stroke=TINTA, stroke_width=o * 1.2))
    if "banda" in ac:
        hijos.append(N("path", d="M -100 -52 Q 0 -92 100 -52", fill="none", stroke="#b0803a", stroke_width=22,
                       stroke_linecap="round"))
    if "gorra_luc" in ac:
        hijos.append(N("path", d="M -108 -46 C -110 -150 110 -150 108 -46 Z", fill="#4a5434", stroke=TINTA,
                       stroke_width=o * 1.2))
        hijos.append(N("path", d=f"M {f(-70 + 70 * s)} -52 Q {f(130 * s)} -68 {f(70 + 70 * s)} -52 "
                                 f"Q {f(110 * s)} -24 {f(-70 + 70 * s)} -52 Z", fill="#333a24", stroke=TINTA,
                       stroke_width=o))
    return G(*hijos)


def _pelo_detras(p, psi):
    base = _atras_base(p, psi)
    if "coleta" not in p.accesorios:
        return base
    s = math.sin(psi)
    c = p.pelo[1]
    # asoma por detrás de la nuca: al lado contrario de donde mira
    k = -1 if s > 0.25 else 1
    x0 = 0 if math.cos(psi) <= -0.3 else 46

    def q(dx, y):
        return f"{f(k * (x0 + dx))} {f(y)}"

    d = (f"M {q(-6, -96)} C {q(70, -124)} {q(108, -30)} {q(78, 40)} C {q(70, 70)} {q(80, 92)} {q(98, 102)} "
         f"C {q(40, 110)} {q(22, 60)} {q(40, 10)} C {q(56, -36)} {q(30, -62)} {q(-18, -66)} Z")
    return G(base, N("path", d=d, fill=oscuro(c, 0.12), stroke=TINTA, stroke_width=7, stroke_linejoin="round"),
             N("path", d=f"M {q(30, -98)} L {q(54, -70)}", stroke="#4f7a6a", stroke_width=16, stroke_linecap="round"))


def _torso(esq, uid, o, luz):
    base = _torso_base(esq, uid, o, luz)
    p, ac = esq.p, esq.p.accesorios
    extra = []
    if p.nombre.startswith("joel"):
        osc, cl = oscuro(p.color, 0.36), "#c2a564"
        for lat in (-1.15, -0.8, -0.45, 0.45, 0.8, 1.15, 2.2, 2.75, -2.2, -2.75):
            extra.append(rig._trazo(esq, [(170, lat), (80, lat), (-18, lat)], osc, 9, stroke_opacity=0.8))
            extra.append(rig._trazo(esq, [(170, lat + 0.16), (80, lat + 0.16), (-18, lat + 0.16)], cl, 2.6))
        for h in (146, 104, 62, 20):
            for a, b in ((-1.15, -0.45), (0.45, 1.15), (2.1, 2.9), (-2.9, -2.1)):
                extra.append(rig._trazo(esq, [(h, a), (h - 3, (a + b) / 2), (h, b)], osc, 10, stroke_opacity=0.75))
                extra.append(rig._trazo(esq, [(h - 14, a), (h - 17, (a + b) / 2), (h - 14, b)], cl, 2.6))
    if "mochila" in ac:
        for s in (-1, 1):
            tira = [(194, s * 0.82), (150, s * 0.9), (104, s * 0.86), (64, s * 1.15)]
            extra.append(rig._trazo(esq, tira, TINTA, 27))
            extra.append(rig._trazo(esq, tira, "#5c4a2c", 17))
        (hx, hy), v = rig._punto_torso(esq, 112, -0.88, 1.04)
        extra.append(N("rect", x=hx - 10, y=hy - 9, width=20, height=18, rx=4, fill="#b79a5a", stroke=TINTA,
                       stroke_width=o * 0.5, opacity=v))
    return G(base, G(*extra, clip_path=f"url(#{uid}t)"))


def _mochila(esq, o):
    """El bulto de la mochila: por detrás de la figura o, de espaldas, encima."""
    anc = esq.p.corpulencia
    a, ea = esq.xy(esq._torso((0, 164, -46))), 1
    b = esq.xy(esq._torso((0, 24, -52)))
    g = math.radians(esq.vista.giro)
    w = 96 * anc * (0.8 + 0.2 * abs(math.cos(g)))
    color = "#6a5a34" if esq.p.nombre.startswith("joel") else "#56683c"
    d = (f"M {f(a[0] - w * .8)} {f(a[1])} C {f(a[0] - w * .7)} {f(a[1] - 56 * ea)} {f(a[0] + w * .7)} {f(a[1] - 56 * ea)} "
         f"{f(a[0] + w * .8)} {f(a[1])} C {f(a[0] + w * 1.12)} {f(a[1] + 40)} {f(b[0] + w * 1.1)} {f(b[1] - 20)} "
         f"{f(b[0] + w * .8)} {f(b[1] + 14)} C {f(b[0] + w * .3)} {f(b[1] + 34)} {f(b[0] - w * .3)} {f(b[1] + 34)} "
         f"{f(b[0] - w * .8)} {f(b[1] + 14)} C {f(b[0] - w * 1.1)} {f(b[1] - 20)} {f(a[0] - w * 1.12)} {f(a[1] + 40)} "
         f"{f(a[0] - w * .8)} {f(a[1])} Z")
    atras = 1 if math.cos(g) < -0.3 else 0
    m = esq.xy(esq._torso((0, 70, -54)))
    return G(N("path", d=d, fill=color, stroke=TINTA, stroke_width=2 * o, stroke_linejoin="round"),
             N("path", d=d, fill=color),
             N("path", d=f"M {f(m[0] - w * .55)} {f(m[1])} q {f(w * .55)} 22 {f(w * 1.1)} 0 l -8 52 q {f(-w * .47)} 16 {f(-w * .94)} 0 Z",
               fill=oscuro(color, 0.2), stroke=TINTA, stroke_width=o, opacity=atras),
             N("path", d=f"M {f(a[0] - w * .7)} {f(a[1] + 8)} q {f(w * .7)} 36 {f(w * 1.4)} 0",
               fill="none", stroke=oscuro(color, 0.4), stroke_width=o * 1.4, opacity=atras))


def _figura(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    g = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    if "mochila" in esq.p.accesorios:
        ref = (orden or rig._orden(esq))[3]
        g.hijos.insert(5 if math.cos(ref) < -0.3 else 0, _mochila(esq, o))
    return g


rig._torso, rig.figura = _torso, _figura
cara._accesorios, cara.pelo_detras, cara._barba = _accesorios, _pelo_detras, _barba


# ============================================================ piezas comunes

def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return escenarios._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return escenarios._rect(x, y, w, h, fill, borde, rx, extra, op)


def _c(x, y, r, fill, borde=0, extra="", op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def _e(x, y, rx, ry, fill, borde=0, op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{f(op)}"/>'


def _t(x, y, texto, tam, color="#ffffff", borde=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{FUENTE}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}>{texto}</text>')


def _lienzo(uid, *colores):
    paradas = [(i / (len(colores) - 1), c) for i, c in enumerate(colores)]
    return escenarios._grad(f"{uid}bg", paradas) + _r(-160, -160, W + 320, H + 320, f"url(#{uid}bg)")


def _op(t, largo, dur, de=0, a=1):
    return anima("opacity", [0, t, min(dur, t + largo)], [de, de, a], dur)


def _destello(t, dur, color="#fff0c0", pico=0.75):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.05, t + 0.32], [0, 0, pico, 0], dur)}</rect>')


def estrella(x, y, r1, r2, n, color, borde=0, giro=0.0):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n + giro
        r = r1 if i % 2 == 0 else r2
        pts.append(f"{f(x + r * math.cos(a))} {f(y + r * math.sin(a))}")
    return _p("M " + " L ".join(pts) + " Z", color, borde)


def fogonazo(uid, x, y, t, dur, r=90, resto=False):
    fin = [0.9, 0.7] if resto else [0, 0]
    nucleo = estrella(x, y, r, r * 0.42, 9, "#ffd23e", 7) + estrella(x, y, r * 0.55, r * 0.26, 7, "#fffbe8")
    return (f'<g opacity="0">{anima("opacity", [0, t, t + 0.04, t + 0.28, t + 0.5], [0, 0, 1, *fin], dur)}'
            + brillo(uid, x, y, r * 3, r * 3, "#ffcf5a", 0.85) + nucleo + "</g>")


def escena(uid, svg_fondo, medio="", frente=""):
    return escenarios.Capas(svg_fondo, medio, frente)


def arbol(x, base, alto, color="#3f4a2a", tronco="#4a3626", fase=0.0, semilla=1):
    rnd = random.Random(semilla)
    copa = "".join(_c(rnd.uniform(-alto * .26, alto * .26), -alto + rnd.uniform(-alto * .12, alto * .18),
                      rnd.uniform(alto * .14, alto * .22), color, 6) for _ in range(7))
    relleno = "".join(_c(rnd.uniform(-alto * .2, alto * .2), -alto + rnd.uniform(-alto * .1, alto * .14),
                         rnd.uniform(alto * .1, alto * .16), color) for _ in range(6))
    luz = "".join(_c(rnd.uniform(-alto * .2, alto * .1), -alto - rnd.uniform(0, alto * .12),
                     rnd.uniform(alto * .04, alto * .07), claro(color, 0.14)) for _ in range(5))
    return (f'<g transform="translate({f(x)} {f(base)})">'
            + _p(f"M {f(-alto * .05)} 0 L {f(-alto * .025)} {f(-alto * .8)} L {f(alto * .025)} {f(-alto * .8)} L {f(alto * .05)} 0 Z",
                 tronco, 6)
            + f'<g>{ciclo("rotate", [f"-0.8 0 {-alto * .5:.0f}", f"0.8 0 {-alto * .5:.0f}", f"-0.8 0 {-alto * .5:.0f}"], 3.2, fase)}'
            + copa + relleno + luz + "</g></g>")


def pino(x, base, alto, color="#2e3a2a", nieve=False):
    out = _r(x - alto * .025, base - alto * .15, alto * .05, alto * .16, "#3a2a1e", 4)
    for i, (k, w) in enumerate(((0.0, .26), (.24, .21), (.46, .16), (.66, .11))):
        y = base - alto * .1 - alto * k
        out += _p(f"M {f(x - alto * w)} {f(y)} L {f(x)} {f(y - alto * .34)} L {f(x + alto * w)} {f(y)} Z", color, 6)
        if nieve:
            out += _p(f"M {f(x - alto * w * .45)} {f(y - alto * .19)} L {f(x)} {f(y - alto * .34)} "
                      f"L {f(x + alto * w * .45)} {f(y - alto * .19)} Q {f(x)} {f(y - alto * .14)} {f(x - alto * w * .45)} {f(y - alto * .19)} Z",
                      "#e8eef0")
    return out


def maleza(semilla, y, n, color="#46532c", alto=70, x0=-60, x1=1090):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, h = rnd.uniform(x0, x1), rnd.uniform(alto * .5, alto)
        d = "".join(f"M {f(x + dx)} {f(y)} q {f(dx * .5)} {f(-h * .7)} {f(dx * 1.4)} {f(-h)} " for dx in (-14, -4, 6, 16))
        out += _p(d, borde=7, color=color if i % 3 else claro(color, .16))
    return out


def edificio_roto(x, base, w, h, color, semilla, hiedra=True):
    """Bloque con la azotea partida, ventanas negras y vegetación encima."""
    rnd = random.Random(semilla)
    top = base - h
    d = (f"M {f(x)} {f(base)} V {f(top + rnd.uniform(0, 40))} L {f(x + w * .22)} {f(top - 26)} L {f(x + w * .38)} {f(top + 36)} "
         f"L {f(x + w * .55)} {f(top + 4)} L {f(x + w * .74)} {f(top + 54)} L {f(x + w)} {f(top + rnd.uniform(0, 30))} V {f(base)} Z")
    out = _p(d, color, 7)
    for wy in range(int(top + 74), int(base - 30), 56):
        for wx in range(int(x + 16), int(x + w - 30), 40):
            if rnd.random() < 0.82:
                out += _r(wx, wy, 22, 32, oscuro(color, 0.45), 3)
    if hiedra:
        for _ in range(3):
            hx = x + rnd.uniform(0.05, 0.95) * w
            hy = top + rnd.uniform(10, 70)
            for k in range(rnd.randint(7, 16)):
                out += _c(hx + rnd.uniform(-22, 22), hy + k * 17, rnd.uniform(10, 22),
                          rnd.choice(("#5c6b36", "#6e7c3c", "#4a5a2e")))
        for k in range(6):
            out += _c(x + rnd.uniform(0, w), base - rnd.uniform(0, 26), rnd.uniform(22, 40), "#52602f", 5)
    return out


def bandada(semilla, x, y, dur, n=7, color="#2a2a22"):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        bx, by = x + rnd.uniform(-90, 90), y + rnd.uniform(-60, 60)
        out += (f'<g transform="translate({f(bx)} {f(by)})"><path d="M -18 0 Q -9 -12 0 0 Q 9 -12 18 0" fill="none" '
                f'stroke="{color}" stroke-width="5" stroke-linecap="round">'
                f'<animate attributeName="d" dur="{rnd.uniform(.5, .8):.2f}s" repeatCount="indefinite" '
                f'values="M -18 0 Q -9 -12 0 0 Q 9 -12 18 0;M -18 -6 Q -9 2 0 0 Q 9 2 18 -6;M -18 0 Q -9 -12 0 0 Q 9 -12 18 0"/></path></g>')
    return f'<g>{transforma("translate", [0, dur], ["0 0", "120 -50"], dur, "0.3 0.2 0.7 0.8")}{out}</g>'


def ocaso(uid, hz, semilla=3, sol=(720, -200), edificios=True, alto=1.0):
    """Cielo verde-ocre de atardecer con la ciudad comida por las plantas."""
    f_ = [_lienzo(uid, "#3d4a44", "#7d7e58", "#d2a455", "#e8bd6a")]
    sx, sy = sol[0], hz + sol[1]
    f_.append(brillo(uid, sx, sy, 420, 360, "#ffdf8a", 0.85))
    f_.append(_c(sx, sy, 76, "#ffe6a2"))
    for i, (y, op) in enumerate(((hz - 560, .5), (hz - 430, .35))):
        f_.append(f'<g opacity="{op}">{ciclo("translate", ["0 0", "34 0", "0 0"], 7, i)}'
                  + _e(200 + i * 560, y, 250, 26, "#f0d9a0") + _e(300 + i * 540, y + 26, 190, 20, "#f0d9a0") + "</g>")
    m = []
    if edificios:
        rnd = random.Random(semilla)
        x = -100
        while x < 1100:
            w, h = rnd.randint(80, 150), rnd.randint(int(150 * alto), int(420 * alto))
            m.append(edificio_roto(x, hz, w, h, "#8a8660", semilla + x, hiedra=False))
            x += w - 6
        m.append(niebla(uid, semilla, hz - 60, "#e0c078", 0.5, 4))
    return "".join(f_), "".join(m)


def suelo(y, color="#5a5236", lineas=True):
    out = _r(-160, y, W + 320, H - y + 220, color, 8)
    if lineas:
        for x in range(-500, 1600, 230):
            out += _p(f"M {f(512 + (x - 512) * .5)} {y} L {f(512 + (x - 512) * 1.6)} 1600", borde=5,
                      color=oscuro(color, .25), op=.7)
    return out


def sombra(x, y, rx, op=0.35):
    return _e(x, y + 6, rx, rx * .14, "#0a0c06", 0, op)


def cuerpo(uid, dur, actor, enc):
    """Un actor suelto (con su propio prefijo de ids) para componerlo a mano."""
    return Plano(uid, dur)._actor(0, actor, enc)


def acostado(uid, dur, actor, cx, cy, s, giro):
    """El actor girado alrededor de su pelvis: en brazos, en una camilla o en la nieve."""
    pel = actor.esqueleto().marca("cintura")
    fig = cuerpo(uid, dur, actor, Encuadre(-pel[0] * s, -pel[1] * s, s))
    return f'<g transform="translate({f(cx)} {f(cy)}) rotate({f(giro)})">{fig}</g>'


def antebrazo(codo, muneca, manga, piel, s, forma="abierta", espejo=1):
    """Antebrazo y mano en coordenadas del lienzo, para pasar por DELANTE."""
    o = 5.5 * s
    ang = math.atan2(muneca[1] - codo[1], muneca[0] - codo[0])
    return escribir([G(union([(codo, 27 * s, muneca, 20 * s)], manga, o, sombra=(oscuro(manga, .3), 0, .5)),
                       union([(lerp(codo, muneca, .9), 23 * s, muneca, 23 * s)], oscuro(manga, .16), o * .6),
                       manos.mano(forma, muneca, ang, espejo, s, piel, o, oscuro(piel, .2)))])


# los antebrazos de quien carga: los mismos del actor, repintados sobre la carga
CARGA = dict(brazo_a=((26, 16), (-52, 70)), brazo_b=((26, 16), (-52, 70)), mano_a="abierta", mano_b="abierta")


def delante_de_la_carga(actor, enc):
    """Para un actor quieto (`respira=False`): antebrazos y manos en su sitio exacto."""
    esq, p = actor.esqueleto(), actor.personaje
    out = ""
    for n, espejo in (("a", 1), ("b", -1)):
        codo, mun = (enc.punto(esq.xy(q)) for q in esq.brazos3[n][1:])
        out += antebrazo(codo, mun, p.color, p.piel, enc.s * 1.0, "relajada", espejo)
    return out


def centro_manos(actor, enc):
    esq = actor.esqueleto()
    return lerp(enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b")), 0.5)


def fusil(x, y, ang, s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)}) scale({f(s)} {f(s * (-1 if 90 < ang % 360 < 270 else 1))})">'
            + _p("M -96 -6 L -22 -22 L -10 10 L -86 36 Z", "#4a3a26", 7) + _r(-24, -24, 140, 34, "#343a30", 7, 6)
            + _r(112, -18, 118, 14, "#22261e", 5, 3) + _p("M 44 8 Q 56 60 90 72 L 108 54 Q 78 40 74 4 Z", "#22261e", 6)
            + _r(208, -34, 10, 18, "#22261e", 4) + _r(20, -40, 66, 14, "#22261e", 5, 5) + "</g>")


def linterna(x, y, ang, largo=900, ancho=180):
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    return _p(f"M {f(x)} {f(y)} L {f(x + ux * largo + px * ancho)} {f(y + uy * largo + py * ancho)} "
              f"L {f(x + ux * largo - px * ancho)} {f(y + uy * largo - py * ancho)} Z", "#fff6c8", op=0.2)


def emblema(x, y, s=1.0, color="#e2b23c"):
    """La luciérnaga de los rebeldes."""
    g = (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">')
    alas = "".join(_p(f"M {sx * 14} -14 C {sx * 90} -96 {sx * 150} -40 {sx * 118} 4 C {sx * 90} 34 {sx * 40} 16 {sx * 14} 2 Z",
                      color, 7) for sx in (-1, 1))
    cuerpo_ = (_e(0, 14, 24, 54, color, 7) + _c(0, -52, 17, color, 7) + _p("M -8 -66 L -28 -98 M 8 -66 L 28 -98", borde=8, color=color)
               + _p("M -20 26 H 20 M -16 44 H 16", borde=7, color=TINTA))
    return g + alas + cuerpo_ + "</g>"


def esporas(semilla, n=26, y0=240, y1=1250):
    return polvo(semilla, n, "#e8d27a", y0, y1, 0.85)


def llama(x, y, s, fase=0.0):
    partes = ""
    for d, c, p in (("M -60 0 C -70 -60 -30 -80 -28 -140 C 0 -100 4 -120 14 -180 C 34 -110 76 -80 60 0 Z", "#d8581e", .55),
                    ("M -38 0 C -44 -40 -14 -54 -10 -96 C 8 -66 18 -76 24 -108 C 34 -70 48 -50 38 0 Z", "#f29a2a", .42),
                    ("M -20 0 C -22 -24 -4 -32 0 -58 C 10 -34 24 -26 20 0 Z", "#ffdf6a", .34)):
        partes += f'<g>{ciclo("scale", ["1 1", "0.9 1.16", "1.06 0.9", "1 1"], p, fase)}{_p(d, c, 5 if c == "#d8581e" else 0)}</g>'
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{partes}</g>'


# =================================================================== planos

def S001():
    """Gancho: Joel, con Ellie dormida contra el pecho; detrás, el mundo entero ardiendo."""
    u, dur = "S001", DUR["S001"]
    f_, m = ocaso(u, 940, 4, sol=(790, -330), alto=1.3)
    f_ += _r(-160, -160, W + 320, H + 320, "#3a1c10", op=0.28)
    m += "".join(llama(x, 945, s, x % 3) + humo(u, x, 800, "#2c2620", 6, 520, 2.8, 1.5)
                 for x, s in ((90, 1.3), (900, 1.6)))
    base = POSES["de_pie"].con(cabeza_baja=14, cabeza_ladeo=6, **CARGA)
    j = Actor(JOEL, base, Vista(giro=8), "tristeza", (0.2, 0.6), borde="#ffc060", luz=1, parpadeos=(),
              respira=False,
              claves=[(0.2, {}), (1.0, {"pose": base.con(cabeza_baja=6, cabeza_ladeo=-2),
                                        "expresion": "determinacion", "mirada": (0.0, -0.05)}),
                      (2.6, {}), (3.3, {"pose": base.con(cabeza_baja=10)})])
    enc = Encuadre(540, 1780, 1.66)
    mx, my = centro_manos(j, enc)
    e_ = Actor(ELLIE, POSES["de_pie"].con(cabeza_ladeo=-6, cabeza_baja=6, brazo_a=((8, 0), (4, 6))), Vista(giro=6),
               DORMIDA, borde="#ffc060", luz=1, parpadeos=(), respira=False)
    nina = acostado(u + "e", dur, e_, mx + 20, my - 40, 1.12, -58)
    brazos = delante_de_la_carga(j, enc)
    empuja = transforma("translate", [0, 0.5, dur], ["0 56", "0 8", "0 -16"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, escena(u, f_, m), actores=[(j, enc), (nina + brazos, None)], mover=empuja,
                 atmosfera=esporas(1, 34) + polvo(7, 24, "#ff9a3a", 300, 1300, 0.9),
                 rotulos=[rotulo("JOEL", 320, 100, t=0.35)], vineta=0.66, foco=(520, 700), t_foto=1.9)


def pueblo_noche(uid):
    f_ = [_lienzo(uid, "#0e1424", "#2a2036", "#8a3a22", "#d8702a"),
          _c(180, 340, 54, "#f4ead0"), _c(162, 326, 11, "#d8cdb0"), brillo(uid, 180, 340, 190, 190, "#f4ead0", 0.4),
          brillo(uid, 720, 800, 600, 420, "#ff8a2a", 0.8)]
    rnd = random.Random(2)
    for x in range(-120, 1100, 150):
        h = rnd.randint(110, 190)
        f_.append(_p(f"M {x} 900 V {900 - h} L {x + 66} {900 - h - 70} L {x + 132} {900 - h} V 900 Z", "#2a1a24", 6))
    m = []
    for x, w, h, arde in ((-90, 340, 290, False), (700, 380, 320, True)):
        y = 980 - h
        m.append(_r(x, y, w, h, "#4a3434", 8))
        m.append(_p(f"M {x - 26} {y} L {x + w / 2} {y - 150} L {x + w + 26} {y} Z", "#32222a", 8))
        for i in range(2):
            wx = x + 54 + i * (w - 180)
            m.append(_r(wx, y + 70, 76, 96, "#ffc25a" if arde else "#1a1420", 7))
            m.append(_p(f"M {wx + 38} {y + 70} v 96 M {wx} {y + 118} h 76", borde=6))
        if arde:
            m.append(llama(x + 100, y - 40, 1.4) + llama(x + 270, y - 30, 1.8, 0.3) + llama(x + 92, y + 166, .7, .5)
                     + humo(uid, x + 190, y - 210, "#241c22", 7, 520, 2.8, 1.8))
    m.append(suelo(980, "#2b2430", False))
    m.append(_p("M 390 980 L 634 980 L 900 1600 H 124 Z", "#38303c", 6))
    for y, k in ((1040, 14), (1150, 20), (1310, 28)):
        m.append(_p(f"M 512 {y} v {k * 4}", borde=k, color="#c9a44a"))
    return "".join(f_), "".join(m)


def coche_policia(x, y, s=1.0):
    luces = (_r(-50, -196, 50, 24, "#e83a3a", 5, 6, extra='<animate attributeName="fill" dur="0.5s" repeatCount="indefinite" calcMode="discrete" values="#ff4a4a;#6a1a1a"/>')
             + _r(0, -196, 50, 24, "#3a6ae8", 5, 6, extra='<animate attributeName="fill" dur="0.5s" repeatCount="indefinite" calcMode="discrete" values="#1a2a6a;#5a9aff"/>'))
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">' + sombra(0, 0, 220, .5) + luces
            + _p("M -130 -92 L -94 -170 H 90 L 138 -92 Z", "#c8c4bc", 8) + _p("M -100 -98 L -76 -150 H -8 V -98 Z M 8 -98 V -150 H 74 L 106 -98 Z", "#2a3450", 5)
            + _r(-210, -98, 420, 84, "#23232e", 8, 30) + _r(-70, -96, 140, 78, "#d8d4cc", 5, 6)
            + _c(-130, -14, 42, "#17151a", 8) + _c(130, -14, 42, "#17151a", 8) + _c(-130, -14, 16, "#8a8a92", 4)
            + _c(130, -14, 16, "#8a8a92", 4) + brillo("pol", 200, -60, 90, 60, "#fff2b0", 0.9) + "</g>")


def S002():
    """General: la primera noche del brote, el pueblo arde y la gente huye."""
    u, dur = "S002", DUR["S002"]
    f_, m = pueblo_noche(u)
    gente = []
    for i, (p, x, y, s, giro, desde) in enumerate((
            (LUC_B.con(color="#7a4a5a", accesorios=()), 390, 1130, .5, -55, 250),
            (LUC_A.con(color="#4a6a80", accesorios=()), 570, 1180, .58, -40, 300),
            (LUC_C.con(color="#8a6a3a", accesorios=()), 250, 1230, .66, -50, 340))):
        corre = POSES["correr"]
        a = Actor(p, corre, Vista(giro=giro), "miedo", borde="#ff9a4a", luz=1, parpadeos=(), fase=i * .4,
                  claves=[(t, {"pose": q}) for t, q in zip((0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5),
                                                           (corre.espejo(), corre) * 5)])
        mueve = transforma("translate", [0, dur], [f"{desde * .5} 0", f"{-desde * .5} {16 + i * 8}"], dur, "0.3 0.2 0.7 0.8")
        gente.append(f'<g>{mueve}{sombra(x, y, 80 * s, .5)}{cuerpo(u + f"g{i}", dur, a, Encuadre(x, y, s))}</g>')
    auto = f'<g>{transforma("translate", [0, 0.6, dur], ["90 0", "20 0", "-6 0"], dur, "0.16 1 0.3 1")}{coche_policia(790, 1120, .82)}</g>'
    return Plano(u, dur, escena(u, f_, m), actores=[(auto + "".join(gente), None)],
                 atmosfera=polvo(2, 46, "#ffa23a", 300, 1300, 0.9) + niebla(u, 2, 1010, "#8a4a3a", 0.35, 4),
                 mover=transforma("translate", [0, 0.35, 0.45, 0.55, 0.65], ["0 0", "-10 6", "8 -5", "-4 2", "0 0"], dur),
                 vineta=0.62, foco=(512, 800), t_foto=1.5)


def S003():
    """Contrapicado: el hongo brota de la cabeza de un hombre."""
    u, dur = "S003", DUR["S003"]
    f_ = [_lienzo(u, "#121a14", "#33402a", "#8a7a30"), brillo(u, 512, 620, 560, 620, "#d8d050", 0.55)]
    # matas de setas en las esquinas
    for x, y, r, giro, col in ((60, 1190, 96, 12, "#7a6428"), (190, 1300, 70, -14, "#6e4a2a"), (-10, 1350, 110, 34, "#5e5424"),
                               (960, 1170, 104, -16, "#7a6428"), (850, 1300, 66, 12, "#6e4a2a"), (1030, 1340, 100, -38, "#5e5424")):
        f_.append(f'<g transform="translate({x} {y})">{escribir([_hongo(0, 0, r, giro, col, 7)])}</g>')
    base = POSES["de_pie"].con(cabeza_baja=18, cabeza_ladeo=-8, brazo_a=((20, 10), (8, 30)), brazo_b=((20, 10), (8, 30)))
    monstruo = POSES["de_pie"].con(cabeza_baja=-4, cabeza_ladeo=16, torso=10, brazo_a=((38, 44), (86, 62)),
                                   brazo_b=((48, 40), (110, 50)), mano_a="abierta", mano_b="abierta")
    a = Actor(INFECTADO, base, Vista(giro=-8, picado=-12), "dolor", borde="#e8e060", luz=1, parpadeos=(),
              respira=False,
              claves=[(0.15, {}), (0.7, {"pose": base.con(cabeza_ladeo=14)}), (0.95, {}),
                      (1.45, {"pose": monstruo, "expresion": "furia"}), (1.9, {}),
                      (2.3, {"pose": monstruo.con(cabeza_ladeo=-12, torso=16)})])
    enc = Encuadre(512, 1720, 1.42)
    # las setas gordas revientan junto a la cabeza
    c = a.esqueleto().marca("cabeza")
    hx, hy = enc.punto(c)
    brotes = ""
    for i, (dx, dy, r, giro, col, t) in enumerate(((-150, -70, 56, -62, "#b4543a", .45), (162, -46, 62, 64, "#d8974a", .75),
                                                   (-180, 90, 40, -96, "#d8974a", 1.05), (90, -160, 46, 28, "#b4543a", 1.25))):
        seta = escribir([_hongo(0, 0, r, giro, col, 8)])
        brotes += (f'<g transform="translate({f(hx + dx)} {f(hy + dy)})"><g>'
                   f'{transforma("scale", [0, t, t + 0.3], [0, 0, 1], dur, "0.3 1.4 0.5 1")}{seta}</g></g>')
    crece = transforma("translate", [0, 1.0, 1.5, dur], ["0 70", "0 40", "0 0", "0 -12"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, escena(u, "".join(f_)), actores=[(a, enc), (brotes, None)], mover=crece,
                 atmosfera=esporas(3, 60) + _destello(1.4, dur, "#d8e060", 0.35), vineta=0.74, foco=(512, 650),
                 t_foto=2.3)


def S004():
    """Sobre el hombro de Joel: el soldado le corta el paso y aprieta el gatillo."""
    u, dur = "S004", DUR["S004"]
    f_ = [_lienzo(u, "#0c1220", "#26304a", "#70402a"), brillo(u, 860, 760, 420, 420, "#ff7a2a", 0.7),
          brillo(u, 560, 460, 360, 360, "#cfe0ff", 0.25)]
    rnd = random.Random(4)
    for x in range(-100, 1100, 190):
        h = rnd.randint(160, 300)
        f_.append(_p(f"M {x} 900 V {900 - h} L {x + 84} {900 - h - 80} L {x + 170} {900 - h} V 900 Z", "#151622", 6))
    f_.append(llama(900, 900, 1.8) + llama(60, 910, 1.1, .4) + humo(u, 900, 700, "#201a24", 6, 500, 2.6, 1.6))
    m = suelo(890, "#232430", False)
    for x in range(-60, 1100, 120):
        m += _p(f"M {x} 890 V 790", borde=14, color="#2a2a34")
    m += _p("M -100 810 C 200 830 700 790 1100 815 M -100 850 C 300 830 700 870 1100 850", borde=7, color="#3a3a46")
    firme = POSES["de_pie"].con(brazo_a=((8, 48), (-34, 82)), brazo_b=((24, 26), (-52, 78)), mano_a="sujeta",
                                mano_b="sujeta", pierna_a=((12, 0), (8, 0)), pierna_b=((12, 0), (8, 0)), cabeza_baja=6)
    sol = Actor(SOLDADO, firme.con(brazo_a=((10, 20), (-20, 40)), brazo_b=((20, 8), (-20, 40))), Vista(giro=-6),
                "neutral", borde="#ff9a4a", luz=1, parpadeos=(), respira=False,
                claves=[(0.15, {}), (0.75, {"pose": firme}), (1.55, {}), (1.68, {"pose": firme.con(torso=-6)}),
                        (2.0, {"pose": firme})])
    enc = Encuadre(660, 1270, 1.0)
    esq = sol.esqueleto()
    a, b = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    gx, gy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    ang = 158
    arma_ = fusil(gx + 26, gy - 6, ang, 1.0)
    boca = (gx + 26 + 222 * math.cos(math.radians(ang)), gy - 6 + 222 * math.sin(math.radians(ang)))
    sube = transforma("translate", [0, 0.15, 0.75], ["0 110", "0 110", "0 0"], dur, "0.16 1 0.3 1")
    arma_ = f"<g>{sube}{arma_}</g>"
    luz = f'<g>{ciclo("rotate", [f"-3 {f(boca[0])} {f(boca[1])}", f"3 {f(boca[0])} {f(boca[1])}", f"-3 {f(boca[0])} {f(boca[1])}"], 1.7)}{linterna(boca[0], boca[1], 152, 800, 190)}</g>'
    # en primer término, Joel de espaldas cubre con el brazo a Sarah, que mira al soldado
    jp = POSES["de_pie"].con(brazo_b=((44, 30), (50, 56)), mano_b="abierta")
    j = Actor(JOEL_JOVEN, jp, Vista(giro=156), "miedo", penumbra=0.45, borde="#cfe0ff", luz=-1, parpadeos=(),
              claves=[(1.55, {}), (1.85, {"pose": jp.con(torso=14, cabeza_baja=14, brazo_b=((62, 30), (74, 50)))})])
    huye = POSES["de_pie"].con(brazo_a=((12, 40), (-40, 90)), brazo_b=((12, 40), (-40, 90)), mano_a="puno", mano_b="puno",
                               cabeza_baja=4, cabeza_giro=-30)
    sa = Actor(SARAH, huye, Vista(giro=52), "miedo", (0.5, 0), borde="#ff9a4a", luz=1, parpadeos=(0.4,),
               claves=[(0.5, {}), (1.0, {"pose": huye.con(cabeza_giro=4)}), (1.55, {}),
                       (1.8, {"pose": huye.con(cabeza_giro=-46, cabeza_baja=18, torso=10), "expresion": ROTO})])
    return Plano(u, dur, escena(u, "".join(f_), m),
                 actores=[(sol, Encuadre(660, 1270, 1.0)), (luz + arma_, None), (j, Encuadre(150, 1760, 1.3)), (sa, Encuadre(372, 1500, 0.92))],
                 delante=fogonazo(u + "f", boca[0], boca[1], 1.55, dur, 110, resto=True),
                 atmosfera=polvo(4, 30, "#ff9a3a", 300, 1250, 0.7) + _destello(1.55, dur, "#fff4cc", 0.95),
                 mover=transforma("translate", [0, 1.55, 1.62, 1.72, 1.85], ["0 0", "0 0", "-16 10", "10 -6", "0 0"], dur),
                 vineta=0.66, foco=(560, 640), t_foto=1.25)


def S005():
    """Picado: Joel de rodillas abraza a Sarah. La luz del disparo se apaga."""
    u, dur = "S005", DUR["S005"]
    f_ = [_lienzo(u, "#121a22", "#2a3036", "#3a3428")]
    for i in range(70):
        rnd = random.Random(500 + i)
        x, y = rnd.uniform(-60, 1080), rnd.uniform(200, 1500)
        f_.append(_e(x, y, rnd.uniform(14, 46), rnd.uniform(6, 14), "#47483a", 0, .55))
    f_.append(maleza(5, 420, 24, "#2e3a26", 90) + _p("M -100 420 L 1120 380", borde=10, color="#1c2024"))
    f_.append(brillo(u, 512, 900, 520, 520, "#c8a060", 0.45))
    f_.append(f'<g>{_op(0.0, 1.4, dur, 1, 0)}' + brillo(u, 900, 330, 520, 420, "#fff0c0", 1.0) + "</g>")
    f_.append(brillo(u, 80, 500, 380, 380, "#ff7a2a", 0.5, parpadeo=2.2))
    reza = POSES["de_rodillas"].con(torso=8, cabeza_baja=10, cabeza_ladeo=-6, **CARGA)
    j = Actor(JOEL_JOVEN, reza, Vista(giro=6, picado=22), "miedo", (0.0, 0.7), borde="#ffb060", luz=-1,
              parpadeos=(), respira=False,
              claves=[(0.3, {}), (1.2, {"pose": reza.con(cabeza_baja=22, cabeza_ladeo=-18),
                                        "expresion": ROTO}), (1.9, {}),
                      (2.6, {"pose": reza.con(cabeza_baja=28, cabeza_ladeo=-12)})])
    enc = Encuadre(560, 1340, 1.3)
    mx, my = centro_manos(j, enc)
    sa = Actor(SARAH, POSES["de_pie"].con(cabeza_ladeo=6, brazo_a=((6, 0), (4, 6)), brazo_b=((6, 0), (4, 6)),
                                          pierna_a=((4, 30), (3, -50)), pierna_b=((4, 44), (3, -40))),
               Vista(giro=-6), DORMIDA, borde="#ffb060", luz=-1, parpadeos=(), respira=False)
    nina = acostado(u + "s", dur, sa, mx + 30, my - 26, 1.02, -70)
    brazos = delante_de_la_carga(j, enc)
    mece = ciclo("rotate", ["-1.2 540 1100", "1.2 540 1100", "-1.2 540 1100"], 2.6)
    j_svg = cuerpo(u + "j", dur, j, enc)
    grupo = sombra(540, 1300, 250, .55) + f"<g>{mece}{j_svg}{nina}{brazos}</g>"
    return Plano(u, dur, escena(u, "".join(f_)), actores=[(grupo, None)],
                 atmosfera=polvo(5, 26, "#ffa23a", 250, 1200, 0.6) + niebla(u, 5, 1330, "#5a5a60", 0.4, 5)
                 + _destello(0.0, dur, "#fff4cc", 0.85),
                 mover=transforma("translate", [0, dur], ["0 34", "0 -20"], dur, "0.3 0.1 0.4 1"),
                 rotulos=[rotulo("SARAH", 320, 92, caja="#8fa9c4", t=0.55)], vineta=0.72, foco=(470, 800),
                 t_foto=2.4)


def S006():
    """Medio: Joel, canoso, cuela un paquete por un callejón de noche."""
    u, dur = "S006", DUR["S006"]
    esc = escenarios.callejon(u, 780, 11, paleta=dict(cielo1="#232c26", cielo2="#9a8a4a", pared="#6a5a40",
                                                      junta="#32281c", suelo1="#3e4030", suelo2="#14160e",
                                                      neon="#e0a040", neon2="#8aa060"))
    esc = escenarios.desenfocar(esc, u, 4)
    abajo = POSES["de_pie"].con(brazo_a=((22, 36), (-40, 72)), brazo_b=((22, 36), (-40, 72)), mano_a="sujeta",
                                mano_b="sujeta", cabeza_baja=12)
    j = Actor(JOEL, abajo, Vista(giro=-10), "determinacion", (0.0, 0.4), borde="#e8b860", luz=1, parpadeos=(2.0,),
              respira=False,
              claves=[(0.35, {}), (1.0, {"pose": abajo.con(cabeza_giro=-48, cabeza_baja=4), "mirada": (-0.9, 0)}),
                      (1.6, {}), (2.2, {"pose": abajo.con(cabeza_giro=34, cabeza_baja=6), "mirada": (0.8, 0)}),
                      (2.6, {}), (3.1, {"pose": abajo.con(cabeza_baja=6), "mirada": (0, 0), "expresion": "desprecio"})])
    enc = Encuadre(512, 1570, 1.34)
    a, b = enc.punto(j.esqueleto().marca("mano_a")), enc.punto(j.esqueleto().marca("mano_b"))
    cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    paquete = (_r(cx - 150, cy - 84, 300, 172, "#a8834e", 9, 14) + _p(f"M {cx} {cy - 84} v 172 M {cx - 150} {cy - 6} h 300", borde=18, color="#5a4428")
               + _r(cx - 126, cy - 62, 96, 42, "#e8dcb8", 5, 4) + _t(cx - 78, cy - 30, "ZC-3", 28, TINTA)
               + _r(cx + 36, cy + 16, 90, 50, "#8a3a2a", 5, 4) + _t(cx + 81, cy + 52, "!", 40, "#f0e6c8"))
    dedos = (antebrazo((cx - 270, cy + 90), (cx - 164, cy + 40), JOEL.color, JOEL.piel, 1.4, "sujeta", 1)
             + antebrazo((cx + 270, cy + 90), (cx + 164, cy + 40), JOEL.color, JOEL.piel, 1.4, "sujeta", -1))
    entra = transforma("translate", [0, 0.55], ["-150 0", "0 0"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, esc, actores=[(f"<g>{entra}{cuerpo(u + 'j', dur, j, enc)}{paquete}{dedos}</g>", None)],
                 atmosfera=polvo(6, 24, "#ffe0a0", 250, 1150, 0.6) + niebla(u, 6, 1300, "#8a8a5a", 0.3, 4),
                 vineta=0.7, foco=(512, 620), t_foto=2.3)


def S007():
    """Gran general: Boston devorada por el bosque; Joel, una figura solitaria."""
    u, dur = "S007", DUR["S007"]
    f_, m = ocaso(u, 985, 12, sol=(640, -300), alto=1.1)
    m += (edificio_roto(-60, 1000, 270, 640, "#4f5240", 1) + edificio_roto(150, 990, 150, 380, "#65664a", 2)
          + edificio_roto(810, 1000, 290, 700, "#484a3a", 3) + edificio_roto(700, 980, 140, 330, "#6a684a", 4))
    # torre vencida apoyada en la de al lado
    torre = edificio_roto(0, 0, 130, 560, "#5c5c44", 9)
    m += f'<g transform="translate(330 1000) rotate(14)">{torre}</g>'
    m += suelo(980, "#565a32", False)
    m += _p("M 450 980 L 574 980 L 820 1600 H 204 Z", "#6a6248", 7)
    for x, y, k in ((500, 1040, 40), (560, 1140, 64), (420, 1250, 90)):
        m += _p(f"M {x} {y} l {k} 14 l {-k // 2} 26 l {k} 20", borde=6, color="#2c2a1c")
    for x, a, fa in ((230, 210, 0), (760, 250, 1.3), (70, 300, .7), (990, 280, 2)):
        m += arbol(x, 1040, a, fase=fa, semilla=int(x))
    auto = (sombra(0, 0, 130, .5)
            + _p("M -80 -58 L -54 -108 H 46 L 84 -58 Z", "#8a5a34", 7) + _p("M -60 -64 L -42 -96 H -6 V -64 Z M 8 -64 V -96 H 36 L 62 -64 Z", "#2a2e22", 4)
            + _r(-128, -62, 256, 56, "#8a5a34", 7, 20) + _c(-74, -4, 27, "#1c1a12", 6) + _c(78, -4, 27, "#1c1a12", 6)
            + "".join(_c(x, y, r, "#5c6b36", 4) for x, y, r in ((-30, -110, 18), (-6, -116, 22), (20, -108, 15), (104, -50, 18))))
    m += f'<g transform="translate(270 1130)">{auto}</g>'
    m += maleza(7, 1030, 34, "#48562a", 50) + maleza(8, 1220, 22, "#3a4622", 80)
    anda = POSES["caminar"]
    j = Actor(JOEL, anda, Vista(giro=180), "neutral", borde="#ffd880", luz=1, parpadeos=(),
              claves=[(t, {"pose": q}) for t, q in zip((0.45, 0.9, 1.35, 1.8, 2.25), (anda.espejo(), anda) * 3)])
    fig = cuerpo(u + "j", dur, j, Encuadre(520, 1200, 0.34))
    aleja = transforma("translate", [0, dur], ["0 30", "0 -40"], dur, "0.3 0.2 0.7 0.8")
    return Plano(u, dur, escena(u, f_, m), actores=[(f"<g>{aleja}{sombra(520, 1200, 60, .5)}{fig}</g>", None)],
                 delante=bandada(7, 290, 520, dur), atmosfera=polvo(7, 36, "#ffe9a8", 400, 1300, 0.8),
                 rotulos=[rotulo("BOSTON, 2033", 330, 76, caja="#c9a44a", t=0.4)], vineta=0.52, foco=(520, 850),
                 t_foto=1.8)


def S008():
    """Detalle: el encargo. Un mapa, la ruta al oeste y la foto de la chica."""
    u, dur = "S008", DUR["S008"]
    mesa = _lienzo(u, "#4a3422", "#2c1e14")
    for x in range(-100, 1200, 190):
        mesa += _p(f"M {x} -100 L {x - 60} 1700", borde=6, color="#21160e")
    mesa += brillo(u, 512, 720, 620, 640, "#ffd890", 0.55)
    papel = (_p("M 92 430 L 930 392 L 952 1096 L 108 1128 Z", "#d8c690", 8)
             + _p("M 372 414 L 396 1116 M 652 404 L 676 1106", borde=4, color="#a8945c"))
    # silueta esquemática de Norteamérica
    papel += _p("M 150 560 L 260 520 L 420 550 L 560 520 L 650 580 L 720 560 L 780 500 L 870 520 L 856 610 "
                "L 790 700 L 800 790 L 760 860 L 790 960 L 752 964 L 700 880 L 580 900 L 500 990 L 440 920 "
                "L 330 880 L 230 870 L 170 760 Z", "#a8ac6a", 7)
    papel += _p("M 330 590 q 40 90 10 190 M 560 560 q -30 150 20 300 M 420 680 q 90 40 180 10", borde=4, color="#7a8a6a")
    ruta = "M 826 584 C 700 620 640 760 520 720 C 420 690 380 760 260 730"
    papel += (f'<path d="{ruta}" fill="none" stroke="#a8342a" stroke-width="14" stroke-linecap="round" '
              f'stroke-dasharray="900" stroke-dashoffset="900">{anima("stroke-dashoffset", [0, 0.25, 1.7], [900, 900, 0], dur)}</path>')
    papel += (_c(826, 584, 22, "#a8342a", 7) + _t(786, 470, "BOSTON", 46, "#3a2a18", 0))
    equis = _p("M 228 698 L 292 762 M 292 698 L 228 762", borde=24, color="#a8342a")
    papel += f'<g opacity="0">{_op(1.65, 0.15, dur)}{equis}{_t(262, 836, "OESTE", 48, "#3a2a18")}</g>'
    foto = (_r(-118, -146, 236, 300, "#f2ecda", 8, 8) + _r(-100, -128, 200, 214, "#8a9a6a", 5))
    cab = escribir([G(cara.pelo_detras(ELLIE, 0.1), cara.cabeza(ELLIE, 0.1, "desprecio", (0, 0), f"{u}ft", 6, -1))])
    cid = f"{u}fc"
    foto += (f'<defs><clipPath id="{cid}"><rect x="-100" y="-128" width="200" height="214"/></clipPath></defs>'
             f'<g clip-path="url(#{cid})">' + _e(0, 110, 100, 62, ELLIE.color, 6)
             + f'<g transform="translate(-8 -16) scale(0.68)">{cab}</g></g>' + _t(0, 134, "14 AÑOS", 36, TINTA))
    cae = (transforma("translate", [0, 0.45, 0.8], ["380 -620", "380 -620", "0 0"], dur, "0.3 0.1 0.3 1"))
    foto = f'<g transform="translate(626 900)"><g>{cae}<g transform="rotate(8)">{_r(-106, -130, 236, 300, "#0a0804", op=.35)}{foto}</g></g></g>'
    mano_luc = antebrazo((-90, 1330), (200, 1130), LUC_A.color, LUC_A.piel, 2.0, "senala", 1)
    mano_joel = antebrazo((1130, 1300), (900, 1140), JOEL.color, JOEL.piel, 2.0, "abierta", -1)
    mueve_a = transforma("translate", [0, 0.1, 0.7, 1.4, 2.1], ["-220 160", "-220 160", "0 0", "0 0", "70 -40"], dur)
    mueve_b = transforma("translate", [0, 1.4, 2.1], ["200 130", "200 130", "0 0"], dur, "0.16 1 0.3 1")
    emb = f'<g opacity="0.85">{emblema(222, 1020, 0.55, "#8a6a24")}</g>'
    return Plano(u, dur, escena(u, mesa), actores=[(papel + emb + foto + f"<g>{mueve_a}{mano_luc}</g><g>{mueve_b}{mano_joel}</g>", None)],
                 atmosfera=polvo(8, 18, "#ffe2a8", 250, 1150, 0.6),
                 mover=transforma("translate", [0, dur], ["0 26", "0 -20"], dur, "0.3 0.1 0.4 1"),
                 vineta=0.72, foco=(520, 760), t_foto=2.4)


def S009():
    """Primer plano: Ellie, brazos cruzados y ceja de «¿tú eres mi escolta?»."""
    u, dur = "S009", DUR["S009"]
    f_, m = ocaso(u, 860, 21, sol=(170, -250), alto=1.15)
    m += (edificio_roto(-80, 990, 260, 520, "#4f5240", 11) + edificio_roto(820, 990, 280, 560, "#55563e", 12)
          + arbol(900, 1040, 330, semilla=5) + suelo(980, "#545a32", False) + maleza(9, 1040, 30, alto=70))
    esc = escenarios.desenfocar(escena(u, f_, m), u, 4)
    base = POSES["brazos_cruzados"].con(cabeza_baja=8, cabeza_ladeo=-4)
    e_ = Actor(ELLIE, base, Vista(giro=14), "desprecio", (0.6, -0.1), borde="#ffd880", luz=-1, parpadeos=(1.0, 2.7),
               claves=[(0.3, {}), (0.95, {"pose": base.con(cabeza_baja=-4, cabeza_ladeo=10), "mirada": (0.0, 0.0)}),
                       (1.9, {}), (2.4, {"pose": base.con(cabeza_baja=2, cabeza_ladeo=4), "expresion": SONRISA})])
    enc = encuadrar("medio", e_.esqueleto(), x=500, ajuste=1.0, dy=130)
    entra = transforma("translate", [0, 0.5], ["200 0", "0 0"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, esc, actores=[(e_, enc, entra)], atmosfera=polvo(9, 30, "#ffe9a8", 250, 1200, 0.8),
                 rotulos=[rotulo("ELLIE", 320, 104, caja="#c9764a", t=0.3)], vineta=0.6, foco=(512, 700), t_foto=2.7)


def S010():
    """Detalle: Ellie se sube la manga; ahí están las marcas del mordisco."""
    u, dur = "S010", DUR["S010"]
    f_ = [_lienzo(u, "#232c22", "#4a5236", "#6a5c34"), brillo(u, 700, 500, 480, 480, "#d8c060", 0.4)]
    inf = escribir([cara.cabeza(INFECTADO, -0.3, "furia", (-0.5, 0.3), f"{u}inf", 6, -1)])
    hombros = _p("M -190 300 Q -160 110 0 100 Q 160 110 190 300 Z", INFECTADO.color, 8)
    lanza = transforma("translate", [0, 0.1, 0.55, dur], ["260 -40", "260 -40", "0 0", "-30 20"], dur, "0.16 1 0.3 1")
    sombra_inf = (f'<g transform="translate(720 520) scale(1.5)"><g>{lanza}<g opacity="0.86">{hombros}{inf}</g>'
                  f'{_e(0, 30, 230, 250, "#10140c", 0, 0.38)}</g></g>')
    f_.append(f'<g>{_op(1.5, 0.9, dur, 1, 0.45)}{sombra_inf}</g>')
    piel = ELLIE.piel
    brazo_ = (_p("M -200 1290 L 230 980 L 420 1180 L -60 1560 Z", ELLIE.color, 10)
              + _p("M 240 1010 C 360 900 560 800 720 730 L 800 872 C 660 930 500 1030 380 1150 Z", piel, 10)
              + _p("M 370 1120 C 500 1010 660 920 790 858 L 800 872 C 660 930 500 1030 380 1150 Z", oscuro(piel, .14)))
    mano = escribir([manos.mano("puno", (748, 806), -0.5, -1, 3.5, piel, 9, oscuro(piel, .2))])
    # el mordisco: dos arcos de dientes, ya cerrados en cicatriz
    marca = ""
    for k, signo in enumerate((-1, 1)):
        for i in range(-4, 5):
            x = i * 21
            y = signo * (58 - abs(i) ** 2 * 2.6)
            marca += _e(x, y, 8.5, 13 - abs(i) * .9, "#8a3a3a", 4)
    marca = (brillo(u, 0, 0, 190, 140, "#e8704a", 0.6, parpadeo=1.4) + _e(0, 0, 116, 82, "#c8705a", 0, 0.34) + marca
             + _p("M -84 10 q 20 -12 36 2 M 40 -14 q 24 10 46 -4", borde=4, color="#b05a4a"))
    late = transforma("scale", [0, 0.85, 1.1, 1.35, 1.6], [1, 1, 1.13, 1, 1.08], dur)
    marca = f'<g transform="translate(540 936) rotate(-30)"><g>{late}{marca}</g></g>'
    # la otra mano tira de la manga hacia atrás
    tira = transforma("translate", [0, 0.1, 0.8], ["120 -92", "120 -92", "0 0"], dur, "0.45 0 0.3 1")
    manga = (_p("M 210 940 C 280 890 340 900 380 950 C 420 1010 460 1090 430 1180 C 360 1210 300 1190 270 1140 Z", ELLIE.color, 10)
             + _p("M 262 950 C 320 1000 370 1080 384 1160 M 232 1000 C 280 1040 310 1100 320 1150", borde=9, color=oscuro(ELLIE.color, .35))
             + antebrazo((40, 560), (250, 850), ELLIE.color, piel, 2.0, "sujeta", -1))
    sube = transforma("translate", [0, 0.6], ["-70 90", "0 0"], dur, "0.16 1 0.3 1")
    grupo = f"<g>{sube}{brazo_}{mano}{marca}<g>{tira}{manga}</g></g>"
    return Plano(u, dur, escena(u, "".join(f_)), actores=[(grupo, None)], atmosfera=esporas(10, 30),
                 vineta=0.7, foco=(540, 880), t_foto=2.1)


def S011():
    """Primerísimo: Ellie abre los ojos. Las esporas la rodean y no le hacen nada."""
    u, dur = "S011", DUR["S011"]
    f_ = [_lienzo(u, "#1c2a20", "#54602e", "#c09a40"), brillo(u, 512, 640, 620, 720, "#fff0a0", 0.75)]
    rayos = "".join(_p(f"M 512 660 L {f(512 + 1200 * math.cos(a))} {f(660 + 1200 * math.sin(a))} "
                       f"L {f(512 + 1200 * math.cos(a + .11))} {f(660 + 1200 * math.sin(a + .11))} Z", "#fff6c0", op=.13)
                    for a in [i * math.pi / 8 for i in range(16)])
    f_.append(f'<g>{ciclo("rotate", ["0 512 660", "22.5 512 660"], 3.0, curvas="0 0 1 1")}{rayos}</g>')
    base = POSES["de_pie"].con(cabeza_baja=14)
    e_ = Actor(ELLIE, base, Vista(giro=-8), DORMIDA, borde="#ffe680", luz=1, parpadeos=(),
               claves=[(0.3, {}), (0.8, {"pose": base.con(cabeza_baja=2), "expresion": "determinacion"}),
                       (1.8, {}), (2.3, {"pose": base.con(cabeza_baja=-4), "expresion": SONRISA})])
    enc = encuadrar("primer", e_.esqueleto(), x=500, ajuste=0.9, dy=220)
    crece = transforma("translate", [0, dur], ["0 34", "0 -16"], dur, "0.3 0.1 0.4 1")
    halo = (f'<circle cx="512" cy="760" r="120" fill="none" stroke="#fff6b0" stroke-width="16" opacity="0">'
            f'{anima("r", [0, 0.85, 1.9], [160, 160, 640], dur)}{anima("opacity", [0, 0.85, 1.0, 1.9], [0, 0, .85, 0], dur)}</circle>')
    return Plano(u, dur, escena(u, "".join(f_)), detras=halo, actores=[(e_, enc, crece)],
                 atmosfera=esporas(11, 46),
                 vineta=0.62, foco=(512, 660), t_foto=2.6)


def S012():
    """General: los Luciérnagas ante su emblema, con sus faroles."""
    u, dur = "S012", DUR["S012"]
    pared = (_lienzo(u, "#2a2c22", "#4a4630") + escenarios.ladrillos(u, -160, -100, W + 320, 1150, "#5c5238", "#332c1e", 1.2)
             + _r(-160, -160, W + 320, 1220, "#12140c", op=.35) + brillo(u, 512, 560, 540, 480, "#ffd060", 0.6, parpadeo=2.6))
    pinta = f'<g>{_op(0.15, 0.55, dur)}{emblema(512, 520, 1.3)}</g>'
    pinta += (_t(512, 650, "BUSCA LA LUZ", 48, "#e2b23c", 8))
    hiedra = ""
    rnd = random.Random(12)
    for x0 in (30, 110, 930, 1010):
        for k in range(30):
            hiedra += _c(x0 + rnd.uniform(-44, 44), 150 + k * 27, rnd.uniform(14, 30), rnd.choice(("#52602f", "#6e7c3c", "#41502a")))
    m = pared + pinta + hiedra + suelo(1040, "#3a382a", False)
    actores = []
    armado = POSES["de_pie"].con(brazo_a=((10, 40), (-50, 76)), brazo_b=((22, 22), (-58, 66)), mano_a="sujeta",
                                 mano_b="sujeta", pierna_a=((10, 0), (7, 0)), pierna_b=((10, 0), (7, 0)))
    farol_p = POSES["de_pie"].con(brazo_b=((46, 34), (110, 48)), mano_b="sujeta", pierna_a=((7, 0), (4, 0)))
    for i, (p, x, y, s, giro, pose, t) in enumerate(((LUC_A, 228, 1190, .7, 20, armado, .1),
                                                     (LUC_C, 800, 1200, .72, -20, farol_p, .3),
                                                     (LUC_B, 512, 1270, .8, 0, POSES["brazos_cruzados"], .55))):
        a = Actor(p, pose.con(cabeza_baja=8), Vista(giro=giro), "determinacion", borde="#ffd060",
                  luz=1 if x < 512 else -1, parpadeos=(), fase=i * .7,
                  claves=[(1.0 + i * .2, {}), (1.6 + i * .2, {"pose": pose.con(cabeza_baja=-4)})])
        enc = Encuadre(x, y, s)
        entra = transforma("translate", [0, t, t + .45], [f"{(x - 512) * .6} 60", f"{(x - 512) * .6} 60", "0 0"], dur, "0.16 1 0.3 1")
        extra = ""
        if p is LUC_A:
            h1, h2 = enc.punto(a.esqueleto().marca("mano_a")), enc.punto(a.esqueleto().marca("mano_b"))
            extra = fusil((h1[0] + h2[0]) / 2 - 10, (h1[1] + h2[1]) / 2, -34, .72)
        if p is LUC_C:
            h = enc.punto(a.esqueleto().marca("mano_b"))
            extra = (brillo(u, h[0], h[1] + 56, 170, 170, "#ffd060", .85, parpadeo=1.7)
                     + _p(f"M {h[0]} {h[1]} v 26", borde=8) + _r(h[0] - 24, h[1] + 24, 48, 66, "#ffe27a", 7, 10)
                     + _r(h[0] - 30, h[1] + 22, 60, 12, "#4a4a3a", 5) + _r(h[0] - 30, h[1] + 86, 60, 14, "#4a4a3a", 5))
        actores.append((f"<g>{entra}{sombra(x, y, 110 * s, .5)}{cuerpo(u + f'l{i}', dur, a, enc)}{extra}</g>", None))
    bichos = ""
    for i in range(22):
        x, y = rnd.uniform(90, 940), rnd.uniform(420, 1150)
        bichos += (f'<g transform="translate({f(x)} {f(y)})"><g>{ciclo("translate", ["0 0", f"{rnd.randint(-40, 40)} {rnd.randint(-50, 20)}", "0 0"], rnd.uniform(2, 4), rnd.uniform(0, 3))}'
                   + brillo(f"{u}b{i}", 0, 0, 22, 22, "#f8ff80", .9, parpadeo=round(rnd.uniform(1.2, 2.4), 2)) + _c(0, 0, 4, "#fcffd0") + "</g></g>")
    return Plano(u, dur, escena(u, m), actores=actores, delante=bichos,
                 rotulos=[rotulo("LOS LUCIÉRNAGAS", 320, 68, t=0.35)], vineta=0.66, foco=(512, 700), t_foto=2.3)


def laboratorio(uid):
    out = [_lienzo(uid, "#2a3a36", "#51645a"), brillo(uid, 512, 500, 620, 520, "#d8f0c0", 0.4)]
    for x in range(-80, 1100, 140):
        out.append(_p(f"M {x} -100 V 1000", borde=4, color="#3c4e48"))
    for y in range(160, 1000, 140):
        out.append(_p(f"M -160 {y} H 1200", borde=4, color="#3c4e48"))
    for y in (660, 850):
        out.append(_r(-160, y, 440, 18, "#7a6a48", 6))
        for i, x in enumerate(range(-30, 260, 66)):
            out.append(_r(x, y - 70 - (i % 2) * 20, 40, 70 + (i % 2) * 20, ("#8ab0a0", "#c8a860", "#9a8ab0")[i % 3], 5, 12))
    return "".join(out)


def S013():
    """Contrapicado: el médico alza el vial; en la pizarra, ella = cura."""
    u, dur = "S013", DUR["S013"]
    f_ = laboratorio(u)
    pizarra = (_r(622, 420, 360, 420, "#1e3028", 12, 14) + _r(640, 440, 324, 380, "#24382e", 0, 8))
    trazos = (_c(724, 540, 46, "none") + f'<circle cx="724" cy="540" r="46" fill="none" stroke="#e8f0e0" stroke-width="8"/>'
              + _p("M 660 690 Q 660 600 724 596 Q 788 600 788 690", borde=8, color="#e8f0e0")
              + _p("M 808 590 H 866 M 846 568 L 870 590 L 846 612", borde=9, color="#e2b23c"))
    cura = _p("M 900 536 v 100 M 850 586 h 100", borde=26, color="#8ac86a")
    pizarra += f'<g>{_op(0.3, 0.5, dur)}{trazos}</g><g opacity="0">{_op(1.2, 0.3, dur)}{cura}{_t(806, 770, "¿CURA?", 58, "#e8f0e0")}</g>'
    bajo = POSES["de_pie"].con(brazo_b=((30, 30), (60, 60)), mano_b="sujeta", cabeza_baja=14)
    alto = POSES["de_pie"].con(brazo_b=((66, 30), (148, 36)), mano_b="sujeta", cabeza_baja=-8, cabeza_ladeo=8)
    a = Actor(MEDICO, bajo, Vista(giro=14, picado=-12), "neutral", (0.3, 0.3), borde="#d8ffb0", luz=1,
              parpadeos=(2.2,), respira=False,
              claves=[(0.25, {}), (1.1, {"pose": alto, "expresion": "determinacion", "mirada": (0.8, -0.5)})])
    enc = Encuadre(375, 1620, 1.3)
    esq0 = a.esqueleto(a.estados()[0][1])
    p0 = enc.punto(esq0.marca("mano_b"))
    p1 = enc.punto(a.esqueleto().marca("mano_b"))
    vial = (brillo(u, 0, -60, 190, 210, "#d8ff70", 0.9, parpadeo=1.9)
            + _r(-30, -134, 60, 168, "#e8f8f0", 8, 26, op=.85)
            + f'<g>{ciclo("translate", ["0 0", "0 -8", "0 0"], 1.1)}' + _r(-22, -76, 44, 100, "#b8e840", 0, 18) + "</g>"
            + _r(-36, -160, 72, 34, "#8a8a80", 7, 8) + _p("M -16 -112 v 90", borde=8, color="#ffffff", op=.8))
    pasos = 6
    ts = [0.25 + 0.85 * i / pasos for i in range(pasos + 1)]
    vs = []
    for i in range(pasos + 1):
        k = i / pasos
        k = k * k * (3 - 2 * k)
        pt = enc.punto(a.esqueleto(dict(pose=rig._entre_poses(bajo, alto.con(mano_b=alto.mano_b), k),
                                        expresion="neutral", mirada=(0, 0))).marca("mano_b"))
        vs.append(f"{f(pt[0] + 18)} {f(pt[1] - 24)}")
    mueve = transforma("translate", ts, vs, dur, "0.333 0.333 0.667 0.667")
    return Plano(u, dur, escena(u, f_, pizarra), actores=[(a, enc), (f"<g>{mueve}{vial}</g>", None)],
                 atmosfera=polvo(13, 24, "#e8ffc0", 250, 1150, 0.7), vineta=0.66, foco=(560, 620), t_foto=2.0)


def cruz(x, y, s, giro):
    return (f'<g transform="translate({x} {y}) rotate({giro}) scale({s})">' + _r(-18, -220, 36, 220, "#8a6a44", 8, 4)
            + _r(-82, -170, 164, 34, "#8a6a44", 8, 4) + _p("M -20 -148 l 40 -18 M -18 -164 l 38 26", borde=6, color="#c9a46a")
            + _e(0, 2, 96, 24, "#5a4a2c", 7) + "</g>")


def S014():
    """Americano de espaldas: Joel ante dos cruces mientras pasan las estaciones."""
    u, dur = "S014", DUR["S014"]

    def paisaje(k, cielo, monte, piso, copa, nieve=False):
        uid = f"{u}{k}"
        s = _lienzo(uid, *cielo) + brillo(uid, 760, 620, 360, 300, "#ffe0a0", 0.7) + _c(760, 620, 62, "#ffe8b0")
        s += _p("M -160 840 L 140 640 L 340 790 L 560 600 L 820 800 L 1000 700 L 1200 840 Z", monte, 6)
        s += _r(-160, 830, W + 320, 900, piso, 7)
        for x, a in ((70, 330), (190, 230), (910, 300)):
            s += arbol(x, 900, a, copa, fase=x % 3, semilla=x) if not nieve else pino(x, 900, a + 90, copa, True)
        return s

    fondos = paisaje("a", ("#52665a", "#c8b070"), "#6a7650", "#66703a", "#5e7032")
    oton = paisaje("b", ("#4a4438", "#d88a48"), "#7a5a3c", "#7a5c30", "#b0602a")
    inv = paisaje("c", ("#3a4654", "#c8d0d0"), "#8a9aa4", "#dfe6e6", "#33463a", True)
    fondos += f'<g opacity="0">{_op(1.0, 0.5, dur)}{oton}</g><g opacity="0">{_op(2.25, 0.6, dur)}{inv}</g>'
    hojas = ""
    rnd = random.Random(14)
    for i in range(34):
        x, y = rnd.uniform(0, 1100), rnd.uniform(-500, 200)
        col = rnd.choice(("#c8702a", "#e0a03a", "#a0481e"))
        hojas += (f'<g transform="translate({f(x)} {f(y)})"><path d="M -14 0 Q 0 -14 14 0 Q 0 14 -14 0 Z" fill="{col}" stroke="{TINTA}" stroke-width="3">'
                  f'{transforma("translate", [0, 1.0, dur], ["0 0", "0 0", f"{rnd.randint(-240, -60)} {rnd.randint(1100, 1700)}"], dur, "0.3 0.2 0.7 0.8")}</path></g>')
    nieve = ""
    for i in range(80):
        x, y, r = rnd.uniform(0, 1040), rnd.uniform(-900, 200), rnd.uniform(3, 7)
        nieve += _c(x, y, r, "#ffffff")
    nieve = (f'<g opacity="0">{_op(2.25, 0.3, dur)}<g>{transforma("translate", [0, 2.2, dur], ["0 0", "0 0", "-60 1100"], dur, "0.3 0.2 0.7 0.8")}{nieve}</g></g>')
    tumbas = cruz(660, 1110, 1.1, -5) + cruz(866, 1060, 0.86, 7) + maleza(14, 1140, 20, "#5a5a30", 46)
    base = POSES["de_pie"].con(cabeza_baja=6)
    j = Actor(JOEL, base, Vista(giro=152), "tristeza", borde="#ffd890", luz=1, parpadeos=(),
              claves=[(0.4, {}), (1.4, {"pose": base.con(cabeza_baja=24, torso=9)}), (2.6, {}),
                      (3.4, {"pose": base.con(cabeza_baja=14, cabeza_giro=-38, torso=4)})])
    enc = Encuadre(300, 1300, 0.98)
    return Plano(u, dur, escena(u, fondos), detras=tumbas, actores=[(j, enc)], atmosfera=hojas + nieve,
                 mover=transforma("translate", [0, dur], ["-14 0", "14 0"], dur, "0.3 0.2 0.7 0.8"),
                 vineta=0.6, foco=(512, 760), t_foto=1.85)


def arco(x, y, ang, s, tension, cargado=True):
    """Arco con la cuerda tirada; la flecha (si está puesta) apunta a `ang` grados."""
    tx = -20 - 80 * tension
    madera = "M -20 -200 Q 76 -110 30 0 Q 76 110 -20 200"
    flecha = (_p(f"M {tx} 0 H 150", borde=14) + _p(f"M {tx} 0 H 150", borde=6, color="#c9a46a")
              + _p("M 140 -20 L 188 0 L 140 20 Z", "#8a9098", 6)
              + _p(f"M {tx} 0 l -26 -22 h 30 l 20 22 l -20 22 h -30 Z", "#b0402a", 5))
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)}) scale({f(s)})">'
            + _p(madera, borde=26) + _p(madera, borde=14, color="#9a6a3a")
            + _p(f"M -20 -200 L {tx} 0 L -20 200", borde=5, color="#efe8d6") + (flecha if cargado else "") + "</g>")


def S015():
    """Medio en la nieve: Joel herido en el suelo y Ellie, de pie ante él, tensa el arco."""
    u, dur = "S015", DUR["S015"]
    f_ = [_lienzo(u, "#2c3848", "#7a8a94", "#d8c8a0"), brillo(u, 840, 640, 420, 340, "#ffe0a8", 0.7)]
    for i, x in enumerate(range(-60, 1120, 130)):
        f_.append(pino(x, 850, 320 + (i * 97) % 170, "#4a5e5a", True))
    m = _r(-160, 840, W + 320, 900, "#dde5e8", 7)
    m += pino(-10, 1010, 620, "#2a3c34", True) + pino(1040, 990, 560, "#2a3c34", True)
    m += _p("M -160 940 Q 200 900 520 950 T 1200 930", borde=8, color="#b8c8d0")
    jp = POSES["de_pie"].con(cabeza_ladeo=-10, cabeza_baja=4, brazo_b=((24, 20), (-70, 60)), mano_b="abierta")
    j = Actor(JOEL, jp, Vista(giro=-16), "dolor", borde="#ffe0a8", luz=1, parpadeos=(), respira=False,
              claves=[(1.5, {}), (2.0, {"expresion": DUDA, "mirada": (0.7, -0.4)})])
    herido = (_e(540, 1185, 320, 56, "#9ab0bc", 0, .8) + acostado(u + "j", dur, j, 540, 1130, 0.87, 80))
    apunta = POSES["de_pie"].con(brazo_a=((34, 70), (-16, 86)), brazo_b=((76, 30), (78, 24)), mano_a="puno",
                                 mano_b="puno", pierna_a=((15, -8), (10, -14)), pierna_b=((16, 14), (10, 2)), cabeza_baja=4)
    tensa = apunta.con(brazo_a=((72, 20), (-60, 40)), torso=-3)
    e_ = Actor(ELLIE, apunta, Vista(giro=-24), "determinacion", (-0.7, 0), borde="#ffe0a8", luz=1, parpadeos=(),
               respira=False,
               claves=[(0.2, {}), (1.0, {"pose": tensa, "expresion": "furia"}), (2.2, {}),
                       (2.35, {"pose": apunta.con(brazo_a=((80, 0), (-50, 30)), torso=4)}), (2.8, {})])
    enc = Encuadre(400, 1080, 0.86)
    mano = enc.punto(e_.esqueleto(e_.estados()[2][1]).marca("mano_b"))
    mx, my = mano[0] - 6, mano[1] - 8
    cargada = (f'<g>{anima("opacity", [0, 2.22, 2.25], [1, 1, 0], dur)}{arco(mx, my, 182, 0.9, 0.9)}</g>'
               f'<g opacity="0">{anima("opacity", [0, 2.22, 2.25], [0, 0, 1], dur)}{arco(mx, my, 182, 0.9, 0, False)}</g>')
    flecha = (f'<g opacity="0">{anima("opacity", [0, 2.22, 2.25, 2.6, 2.7], [0, 0, 1, 1, 0], dur)}<g>'
              f'{transforma("translate", [0, 2.24, 2.6], ["0 0", "0 0", "-700 -24"], dur, "0.3 0 0.7 1")}'
              + _p(f"M {mx + 40} {my} h -170", borde=14) + _p(f"M {mx + 40} {my} h -170", borde=6, color="#c9a46a")
              + _p(f"M {mx - 120} {my - 18} l -46 18 l 46 18 Z", "#8a9098", 6) + "</g></g>")
    nevada = (atm.lluvia(15, 90, 4, 9, 0.85, 260, -0.3, "#ffffff"))
    entra = transforma("translate", [0, 0.55], ["-140 0", "0 0"], dur, "0.16 1 0.3 1")
    ellie_svg = f"<g>{entra}{sombra(400, 1080, 130, .25)}{cuerpo(u + 'e', dur, e_, enc)}{cargada}</g>"
    return Plano(u, dur, escena(u, "".join(f_), m), actores=[(ellie_svg + herido, None)], delante=flecha,
                 atmosfera=nevada + niebla(u, 15, 1260, "#ffffff", 0.45, 5), vineta=0.55, foco=(430, 760), t_foto=1.7)


def S016():
    """Dos en plano medio, sentados junto al fuego: Joel se ríe y le revuelve el pelo."""
    u, dur = "S016", DUR["S016"]
    f_ = [_lienzo(u, "#1c2630", "#4a5444", "#c08a46"), brillo(u, 512, 960, 640, 420, "#ffb050", 0.6)]
    rnd = random.Random(16)
    f_ += [_c(rnd.uniform(0, 1024), rnd.uniform(160, 620), rnd.uniform(1.4, 3.4), "#fff6dc",
              extra=f'<animate attributeName="opacity" dur="{rnd.uniform(1.4, 3):.1f}s" repeatCount="indefinite" values="0.9;0.2;0.9"/>')
           for _ in range(60)]
    # recuerdo: la cara de Sarah entre las estrellas
    cab = escribir([G(cara.pelo_detras(SARAH, 0.15), cara.cabeza(SARAH, 0.15, SONRISA, (0.3, 0.5), f"{u}sa", 4, -1))])
    for i, x in enumerate(range(-80, 1140, 120)):
        f_.append(pino(x, 950, 270 + (i * 83) % 190, "#202c24"))
    f_.append(f'<g opacity="0">{anima("opacity", [0, 0.8, 2.0], [0, 0, 0.5], dur)}<g transform="translate(512 450) scale(1.2)">{cab}</g></g>')
    m = _r(-160, 930, W + 320, 800, "#3c3a24", 7) + maleza(16, 990, 30, "#2e3a1e", 56)
    tronco = (_r(80, 1070, 864, 112, "#5a3e28", 9, 52) + _e(890, 1126, 40, 52, "#8a6a44", 7)
              + _p("M 140 1104 h 260 M 520 1150 h 280", borde=7, color="#3a2818"))
    sentado = POSES["sentado"]
    jb = sentado.con(cabeza_giro=26, cabeza_baja=8)
    mano = jb.con(brazo_b=((82, 20), (112, 24)), mano_b="abierta", cabeza_ladeo=10, cabeza_baja=2)
    j = Actor(JOEL, jb, Vista(giro=20), "neutral", (0.6, 0.1), borde="#ffb050", luz=1, parpadeos=(0.6,),
              claves=[(0.5, {}), (1.2, {"pose": mano, "expresion": SONRISA}), (1.6, {"pose": mano.con(brazo_b=((88, 20), (104, 24)))}),
                      (2.0, {"pose": mano}), (2.4, {"pose": mano.con(brazo_b=((88, 20), (104, 24))), "expresion": "feliz"}),
                      (2.8, {"pose": mano})])
    eb = sentado.con(cabeza_giro=-20, brazo_a=((10, 30), (-40, 80)), brazo_b=((10, 30), (-40, 80)))
    e_ = Actor(ELLIE, eb, Vista(giro=-18), "neutral", (-0.6, -0.2), borde="#ffb050", luz=-1, parpadeos=(), fase=1.1,
               claves=[(0.9, {}), (1.5, {"pose": eb.con(cabeza_ladeo=-14, cabeza_baja=10), "expresion": "feliz"}),
                       (2.2, {}), (2.6, {"pose": eb.con(cabeza_ladeo=-8, cabeza_baja=4), "expresion": "feliz"})])
    hoguera = (brillo(u, 512, 1200, 320, 190, "#ffa030", .85, parpadeo=1.3)
               + _p("M 420 1250 L 610 1200 M 424 1204 L 606 1252", borde=42) + _p("M 420 1250 L 610 1200 M 424 1204 L 606 1252", borde=26, color="#6a4428")
               + llama(512, 1228, 1.0) + polvo(161, 18, "#ffc050", 850, 1180, .9))
    return Plano(u, dur, escena(u, "".join(f_), m), detras=tronco,
                 actores=[(j, Encuadre(318, 1390, 0.98)), (e_, Encuadre(712, 1390, 0.94)), (hoguera, None)],
                 atmosfera=polvo(16, 20, "#ffd080", 400, 1200, 0.7),
                 mover=transforma("translate", [0, dur], ["0 24", "0 -18"], dur, "0.3 0.1 0.4 1"),
                 vineta=0.66, foco=(512, 820), t_foto=3.0)


def S017():
    """Gran general: los dos, de espaldas, ante el hospital de los Luciérnagas."""
    u, dur = "S017", DUR["S017"]
    f_, m = ocaso(u, 900, 31, sol=(170, -210), alto=0.6)
    m += _r(208, 400, 608, 540, "#8f8a68", 9) + _r(150, 610, 724, 330, "#9c9672", 9)
    m += _r(380, 340, 264, 80, "#8f8a68", 9)
    for y in (450, 540):
        for x in range(232, 780, 78):
            m += _r(x, y, 48, 56, "#ffd878" if (x + y) % 5 == 0 else "#2e3226", 5)
    for y in (650, 750):
        for x in range(178, 850, 92):
            if not 430 < x < 580:
                m += _r(x, y, 58, 64, "#ffd878" if (x + y) % 3 == 0 else "#2e3226", 5)
    m += (_p("M 474 356 h 76 v 0", borde=4) + _p("M 512 356 v 52 M 486 382 h 52", borde=20, color="#b0382e")
          + _r(316, 624, 392, 74, "#e8e0c0", 8, 8) + _t(512, 676, "HOSPITAL", 52, "#3a3a2a")
          + _r(442, 790, 140, 150, "#262a1e", 8) + _p("M 512 790 v 150", borde=6) + brillo(u, 512, 860, 120, 120, "#ffd878", .7, parpadeo=2.4)
          + emblema(300, 838, .46, "#e2b23c"))
    for x in (170, 236, 780, 850):
        for k in range(12):
            m += _c(x + (k * 37) % 40 - 20, 610 + k * 28, 18 + (k * 7) % 12, "#52602f" if k % 2 else "#6e7c3c")
    m += arbol(60, 970, 320, semilla=4) + arbol(980, 960, 360, fase=1.5, semilla=8)
    m += suelo(940, "#5a5a36", False) + _p("M 446 940 H 578 L 790 1600 H 234 Z", "#77705a", 7) + maleza(17, 990, 34, alto=56)
    actores = []
    for i, (p, x, s) in enumerate(((JOEL, 430, .56), (ELLIE, 606, .48))):
        anda = POSES["caminar"] if i == 0 else POSES["caminar"].espejo()
        a = Actor(p, anda, Vista(giro=180), "neutral", borde="#ffd880", luz=-1, parpadeos=(), fase=i * .5,
                  claves=[(t, {"pose": q}) for t, q in zip((0.45, 0.9, 1.35, 1.8, 2.25), (anda.espejo(), anda) * 3)])
        fig = cuerpo(u + f"w{i}", dur, a, Encuadre(x, 1210, s))
        actores.append((f"{sombra(x, 1210, 130 * s, .45)}{fig}", None))
    grupo = "".join(x[0] for x in actores)
    avanza = transforma("translate", [0, dur], ["0 24", "0 -34"], dur, "0.3 0.2 0.7 0.8")
    return Plano(u, dur, escena(u, f_, m), actores=[(f"<g>{avanza}{grupo}</g>", None)],
                 delante=bandada(17, 760, 300, dur, 5), atmosfera=polvo(17, 30, "#ffe9a8", 400, 1300, 0.8),
                 vineta=0.55, foco=(512, 700), t_foto=1.7)


def S018():
    """Sobre el hombro de Joel: el médico señala la radiografía; tras el cristal, Ellie en la camilla."""
    u, dur = "S018", DUR["S018"]
    f_ = [_lienzo(u, "#27322c", "#45544a"), brillo(u, 300, 400, 420, 380, "#d8f0d0", 0.3)]
    for x in range(-60, 1100, 170):
        f_.append(_p(f"M {x} -100 V 1100", borde=4, color="#33423a"))
    # ventana al quirófano
    vx, vy = 92, 320
    ventana = _r(vx - 18, vy - 18, 486, 456, "#8a9a88", 9, 12) + _r(vx, vy, 450, 420, "#16241f", 6, 6)
    ventana += (_p(f"M {vx + 225} {vy} v 66", borde=16, color="#6a7a70") + _e(vx + 225, vy + 92, 96, 34, "#c8d0c0", 7)
                + _e(vx + 225, vy + 104, 64, 14, "#fffbe0") + _p(f"M {vx + 160} {vy + 112} L {vx + 40} {vy + 330} H {vx + 410} L {vx + 290} {vy + 112} Z", "#fffbe0", op=.2))
    cid = f"{u}ven"
    nina = Actor(ELLIE, POSES["de_pie"].con(cabeza_ladeo=6), Vista(giro=8), DORMIDA, luz=1, parpadeos=(), fase=.5)
    camilla = (_r(vx + 20, vy + 318, 410, 46, "#b8c4bc", 7, 14) + _p(f"M {vx + 70} {vy + 364} v 60 M {vx + 380} {vy + 364} v 60", borde=14)
               + _e(vx + 80, vy + 300, 66, 26, "#e8eee8", 6))
    cuerpo_e = acostado(u + "e", dur, nina, vx + 240, vy + 290, 0.54, -90)
    sabana = _p(f"M {vx + 188} {vy + 264} Q {vx + 290} {vy + 244} {vx + 420} {vy + 280} V {vy + 326} H {vx + 176} Z", "#cfe0d4", 7)
    monitor = (_r(vx + 300, vy + 22, 132, 92, "#0c1610", 6, 8)
               + f'<path d="M {vx + 308} {vy + 70} h 26 l 10 -28 l 12 52 l 10 -24 h 58" fill="none" stroke="#7ae87a" stroke-width="6" '
                 f'stroke-dasharray="190"><animate attributeName="stroke-dashoffset" dur="1.1s" repeatCount="indefinite" values="190;0"/></path>')
    ventana += (f'<defs><clipPath id="{cid}"><rect x="{vx}" y="{vy}" width="450" height="420"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})">{camilla}{cuerpo_e}{sabana}</g>{monitor}'
                + _p(f"M {vx + 30} {vy + 200} L {vx + 190} {vy + 30} M {vx + 40} {vy + 280} L {vx + 120} {vy + 190}", borde=12, color="#ffffff", op=.16))
    # radiografía del cerebro tomado por el hongo
    radio = (_r(600, 296, 356, 330, "#d8e4e0", 10, 12) + _r(618, 314, 320, 294, "#0e2028", 0, 6)
             + _p("M 700 560 C 660 520 648 450 690 404 C 740 354 850 356 880 420 C 906 470 880 520 850 532 L 846 590 L 772 590 L 766 556 Z", "#3a6a78", 6))
    manchas = "".join(_c(x, y, r, "#e8d860") for x, y, r in ((760, 440, 22), (800, 420, 14), (740, 470, 12), (818, 462, 18), (780, 488, 11), (846, 430, 9)))
    radio += f'<g opacity="0">{anima("opacity", [0, 0.6, 1.1, 1.6, 2.1], [0, 0, 1, .5, 1], dur)}{manchas}</g>'
    piso = suelo(1060, "#4a5248", False)
    senala = POSES["de_pie"].con(brazo_b=((104, 24), (150, 10)), mano_b="senala", cabeza_baja=6)
    baja = POSES["de_pie"].con(brazo_a=((12, 20), (-30, 60)), brazo_b=((12, 20), (-30, 60)), cabeza_baja=18, cabeza_ladeo=-6)
    med = Actor(MEDICO, senala, Vista(giro=-22), "neutral", (-0.5, 0.1), borde="#d8f0d0", luz=-1, parpadeos=(1.3, 3.4),
                respira=False,
                claves=[(1.7, {}), (2.5, {"pose": baja, "expresion": "tristeza", "mirada": (-0.4, 0.5)})])
    jp = POSES["de_pie"].con(mano_a="puno", mano_b="puno")
    j = Actor(JOEL, jp, Vista(giro=148), "furia", penumbra=0.42, borde="#d8f0d0", luz=1, parpadeos=(),
              claves=[(2.3, {}), (2.9, {"pose": jp.con(brazo_a=((22, 0), (14, 8)), brazo_b=((22, 0), (14, 8)), cabeza_giro=14, cabeza_baja=-4)}),
                      (3.4, {"pose": jp.con(brazo_a=((28, 8), (16, 30)), brazo_b=((28, 8), (16, 30)), cabeza_giro=14, torso=6)})])
    return Plano(u, dur, escena(u, "".join(f_), ventana + radio + piso),
                 actores=[(med, Encuadre(690, 1420, 1.06)), (j, Encuadre(215, 1800, 1.34))],
                 atmosfera=polvo(18, 16, "#e8ffe0", 250, 1100, 0.5),
                 mover=transforma("translate", [0, 0.4, 2.4, dur], ["0 40", "0 10", "0 -4", "0 -20"], dur, "0.3 0.1 0.4 1"),
                 vineta=0.68, foco=(420, 560), t_foto=2.0)


def S019():
    """Contrapicado: Joel revienta las puertas y entra, con la alarma girando."""
    u, dur = "S019", DUR["S019"]
    f_ = [_lienzo(u, "#1c241e", "#39443a")]
    for x0, x1 in ((-160, 150), (874, 1180)):
        f_.append(_r(x0, -100, x1 - x0, 1500, "#46544a", 8))
    luz = _r(150, 250, 724, 990, "#d8d8a8", 10) + brillo(u, 512, 700, 420, 560, "#fff4c0", .9)
    for y in range(330, 1000, 140):
        luz += _p(f"M {330 - (y - 330) * .2} {y} H {694 + (y - 330) * .2}", borde=8, color="#a8a880")
    puertas = ""
    for x0, dx, lado in ((150, -1, -1), (512, 1, 1)):
        hoja = (_r(x0, 250, 362, 990, "#6a7a6c", 10) + _c(x0 + 181, 520, 70, "#2a3a34", 12) + _r(x0 + (240 if lado < 0 else 60), 760, 62, 220, "#9aa89a", 8, 12)
                + _p(f"M {x0 + 30} 1120 h 300", borde=14, color="#4a5a4c"))
        eje = 150 if lado < 0 else 874
        abre = transforma("scale", [0, 0.3, 0.55, 0.75], ["1 1", "1 1", "0.16 1", "0.24 1"], dur, "0.16 1 0.3 1")
        puertas += f'<g transform="translate({eje} 0)"><g>{abre}<g transform="translate({-eje} 0)">{hoja}</g></g></g>'
    cartel = _r(282, 150, 460, 86, "#2a1414", 8, 10) + _t(512, 212, "QUIRÓFANO", 58, "#ff8a70")
    piso = suelo(1240, "#38423a")
    base = POSES["de_pie"].con(brazo_a=((20, 30), (10, 60)), brazo_b=((20, 30), (10, 60)), mano_a="abierta", mano_b="abierta", cabeza_baja=10, torso=12)
    entra = POSES["decidido"].con(cabeza_baja=14, pierna_a=((13, 8), (9, 0)), pierna_b=((13, -6), (9, -10)), torso=6)
    j = Actor(JOEL, base, Vista(giro=-6, picado=-13), "furia", borde="#ff5a40", luz=1, parpadeos=(), respira=False,
              claves=[(0.3, {}), (0.9, {"pose": entra}), (1.6, {}), (2.2, {"pose": entra.con(cabeza_baja=22, cabeza_ladeo=-4)})])
    enc = Encuadre(512, 1500, 1.2)
    avanza = (transforma("translate", [0, 0.4, 1.4, dur], ["0 -60", "0 -60", "0 0", "0 34"], dur, "0.3 0.1 0.4 1"))
    alarma = (f'<rect width="{W}" height="{H}" fill="#ff2a20" opacity="0"><animate attributeName="opacity" dur="0.9s" '
              'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0;0.2;0"/></rect>')
    sirena = brillo(u, 90, 300, 190, 190, "#ff3a2a", 1.0, parpadeo=1.1) + _e(90, 300, 40, 34, "#ff5a40", 8)
    polvo_golpe = humo(u, 190, 1240, "#c8c8b0", 5, 260, 1.8, 1.3) + humo(u, 850, 1240, "#c8c8b0", 5, 260, 2.0, 1.3)
    return Plano(u, dur, escena(u, "".join(f_), luz + puertas + cartel + piso + sirena),
                 actores=[(j, enc, avanza)], delante=polvo_golpe,
                 atmosfera=alarma + _destello(0.32, dur, "#fff4c0", .7),
                 mover=transforma("translate", [0, 0.3, 0.38, 0.46, 0.56], ["0 0", "0 0", "-18 10", "12 -8", "0 0"], dur),
                 rotulos=[rotulo("JAMÁS", 370, 104, color="#ffffff", caja="#b0382e", t=0.75)], vineta=0.7,
                 foco=(512, 650), t_foto=2.3)


def S020():
    """General del pasillo en perspectiva: Joel avanza con Ellie dormida en brazos."""
    u, dur = "S020", DUR["S020"]
    cx, cy = 512, 640
    f_ = [_lienzo(u, "#141c18", "#2a342c")]
    f_.append(_p(f"M -160 -100 L {cx - 130} {cy - 190} H {cx + 130} L 1180 -100 Z", "#36453c", 8))
    f_.append(_p(f"M -160 -100 L {cx - 130} {cy - 190} V {cy + 190} L -160 1600 Z", "#5a6a58", 8))
    f_.append(_p(f"M 1180 -100 L {cx + 130} {cy - 190} V {cy + 190} L 1180 1600 Z", "#4c5c4c", 8))
    f_.append(_p(f"M -160 1600 L {cx - 130} {cy + 190} H {cx + 130} L 1180 1600 Z", "#7a7e66", 8))
    f_.append(_r(cx - 130, cy - 190, 260, 380, "#d8d0a0", 8) + _p(f"M {cx} {cy - 190} v 380", borde=8)
              + brillo(u, cx, cy, 260, 330, "#fff0b0", .85))
    for lado in (-1, 1):
        for a, b in ((0.22, 0.4), (0.55, 0.8)):
            def pt(k, yy):
                return (cx + lado * (130 + k * 560), cy + yy * (1 + k * 3.2))
            p1, p2, p3, p4 = pt(a, -120), pt(b, -120), pt(b, 190), pt(a, 190)
            f_.append(_p(f"M {p1[0]} {p1[1]} L {p2[0]} {p2[1]} L {p3[0]} {p3[1]} L {p4[0]} {p4[1]} Z", "#39473c", 7))
        f_.append(_p(f"M {cx + lado * 130} {cy + 70} L {cx + lado * 700} {cy + 330}", borde=14, color="#9aa078"))
    for k in (0.1, 0.34, 0.72):
        w = 60 + k * 250
        y = cy - 190 - k * 500
        f_.append(_r(cx - w / 2, y, w, 14 + k * 34, "#e8f0c8", 5, 6,
                     extra=f'<animate attributeName="opacity" dur="{1.3 + k}s" repeatCount="indefinite" calcMode="discrete" values="1;1;0.35;1"/>'))
    for y in (900, 1020, 1200, 1450):
        f_.append(_p(f"M {cx - 130 - (y - 830) * .8} {y} H {cx + 130 + (y - 830) * .8}", borde=5, color="#5a604a"))
    lleva = POSES["caminar"].con(torso=3, cabeza_baja=6, **CARGA)
    otro = lleva.con(pierna_a=lleva.pierna_b, pierna_b=lleva.pierna_a)
    quieta = lleva.con(pierna_a=((7, 0), (4, 0)), pierna_b=((7, 0), (4, 0)))
    j = Actor(JOEL, lleva, Vista(giro=0), "determinacion", borde="#ff7a5a", luz=-1, parpadeos=(), respira=False,
              claves=[(0.5, {"pose": otro}), (1.0, {"pose": lleva}), (1.5, {"pose": otro}), (2.0, {"pose": quieta})])
    enc = Encuadre(512, 1250, 1.02)
    mx, my = centro_manos(j, enc)
    nina = Actor(ELLIE, POSES["de_pie"].con(cabeza_ladeo=8, brazo_a=((10, 0), (6, 0)), brazo_b=((6, 0), (4, 6)),
                                            pierna_a=((4, 40), (3, -40)), pierna_b=((4, 56), (3, -30))),
                 Vista(giro=6), DORMIDA, borde="#ff7a5a", luz=-1, parpadeos=(), respira=False)
    ell = acostado(u + "e", dur, nina, mx + 24, my - 24, 0.8, -68)
    grupo = cuerpo(u + "j", dur, j, enc) + ell + delante_de_la_carga(j, enc)
    acerca = (f'<g transform="translate(512 900)"><g>{transforma("scale", [0, dur], [0.8, 1.06], dur, "0.3 0.2 0.7 0.8")}'
              f'<g transform="translate(-512 -900)">{sombra(512, 1262, 170, .5)}<g>'
              f'{ciclo("translate", ["0 0", "0 -12", "0 0"], 0.62)}{grupo}</g></g></g></g>')
    alarma = (f'<rect width="{W}" height="{H}" fill="#ff2a20" opacity="0"><animate attributeName="opacity" dur="1.3s" '
              'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0;0.16;0"/></rect>')
    return Plano(u, dur, escena(u, "".join(f_)), actores=[(acerca, None)],
                 atmosfera=humo(u, 140, 1300, "#a8b098", 5, 420, 3.0, 1.5) + humo(u, 900, 1300, "#a8b098", 5, 420, 3.4, 1.5) + alarma,
                 vineta=0.72, foco=(512, 700), t_foto=2.4)


def bosque_pasa(uid, dur, hz=760, velocidad=1.0):
    """Bosque al atardecer que corre por detrás de las ventanillas."""
    out = _lienzo(uid, "#48604e", "#9a9258", "#e0a852") + brillo(uid, 700, hz - 230, 420, 340, "#ffe090", 0.8)
    for k, (col, alto, seg) in enumerate((("#6a7248", 250, 5.0), ("#3c4a2e", 380, 2.2))):
        tira = "".join(pino(x, hz + 40 + k * 60, alto + (abs(x) * 37) % 140, col) for x in range(-1200, 1200, 150))
        out += (f'<g>{ciclo("translate", ["0 0", "1200 0"], seg / velocidad, curvas="0 0 1 1")}{tira}</g>')
    return out


def S021():
    """Interior del coche: Ellie despierta en el asiento; Joel, al volante, contesta sin mirarla."""
    u, dur = "S021", DUR["S021"]
    f_ = bosque_pasa(u, dur, 800)
    marco = (_p("M -160 -160 H 1200 V 340 Q 512 270 -160 340 Z", "#2a2418", 10)
             + _p("M -160 -160 L 90 300 L 40 1000 L -160 1100 Z", "#2a2418", 10)
             + _p("M 1184 -160 L 934 300 L 984 1000 L 1184 1100 Z", "#2a2418", 10)
             + _r(-160, 930, W + 320, 800, "#3a3020", 8))
    espejo = (_p("M 512 250 v 110", borde=18) + _r(400, 350, 224, 76, "#1c1a14", 9, 24) + _r(416, 362, 192, 52, "#8a9a6a", 4, 14))
    asientos = ""
    for x in (120, 564):
        asientos += (_r(x + 90, 420, 160, 130, "#6a4e34", 9, 44) + _r(x, 550, 340, 660, "#5a4230", 9, 80)
                     + _p(f"M {x + 90} 580 v 520 M {x + 250} 580 v 520", borde=7, color="#3a2a1c"))
    sj = POSES["sentado"].con(brazo_a=((20, 46), (-6, 86)), brazo_b=((20, 46), (-6, 86)), mano_a="puno", mano_b="puno")
    j = Actor(JOEL, sj, Vista(giro=14), "tristeza", (0.0, 0.0), borde="#ffd080", luz=1, parpadeos=(0.8,), respira=False,
              claves=[(1.0, {}), (1.7, {"pose": sj.con(cabeza_giro=40, cabeza_baja=6), "mirada": (0.8, 0.1)}), (2.4, {}),
                      (3.0, {"pose": sj.con(cabeza_giro=-4, cabeza_baja=12), "mirada": (0.0, 0.4)})])
    se = POSES["sentado"].con(cabeza_ladeo=20, cabeza_baja=14, brazo_a=((10, 20), (-30, 60)), brazo_b=((10, 20), (-30, 60)))
    desp = se.con(cabeza_ladeo=-6, cabeza_baja=0, cabeza_giro=-30, torso=6)
    e_ = Actor(ELLIE, se, Vista(giro=-10), DORMIDA, (-0.8, 0), borde="#ffd080", luz=-1, parpadeos=(), respira=False,
               claves=[(0.35, {}), (0.7, {"expresion": "tristeza"}), (1.3, {"pose": desp, "expresion": "sorpresa"}),
                       (2.3, {}), (2.9, {"expresion": DUDA})])
    salpicadero = (_p("M -160 1130 Q 512 1050 1200 1130 V 1700 H -160 Z", "#2c241a", 10)
                   + _p("M -160 1170 Q 512 1096 1200 1170", borde=8, color="#57462e")
                   + _r(470, 1180, 170, 90, "#17140e", 7, 14) + _p("M 490 1225 h 130", borde=7, color="#e0a852"))
    volante = (f'<circle cx="300" cy="1180" r="152" fill="none" stroke="{TINTA}" stroke-width="54"/>'
               f'<circle cx="300" cy="1180" r="152" fill="none" stroke="#4a3a28" stroke-width="36"/>'
               + _p("M 160 1190 H 440 M 300 1190 V 1320", borde=32))
    manos_ = (antebrazo((150, 990), (190, 1086), JOEL.color, JOEL.piel, 1.15, "puno", 1)
              + antebrazo((452, 990), (410, 1086), JOEL.color, JOEL.piel, 1.15, "puno", -1))
    bache = ciclo("translate", ["0 0", "0 7", "0 0"], 0.55)
    interior = (f'<g>{bache}{asientos}{cuerpo(u + "j", dur, j, Encuadre(300, 1350, 1.08))}'
                f'{cuerpo(u + "e", dur, e_, Encuadre(732, 1340, 1.06))}'
                + _p("M 668 950 L 872 1150", borde=34) + _p("M 668 950 L 872 1150", borde=20, color="#1c1a14")
                + f'{salpicadero}{volante}{manos_}</g>')
    return Plano(u, dur, escena(u, f_, marco + espejo), actores=[(interior, None)],
                 atmosfera=polvo(21, 24, "#ffe0a0", 300, 1100, 0.6), vineta=0.66, foco=(512, 700), t_foto=1.9,
                 mover="")


def S022():
    """Primer plano de Ellie en el bosque: mira a Joel y no termina de creerle."""
    u, dur = "S022", DUR["S022"]
    f_, _ = ocaso(u, 960, 3, sol=(820, -360), edificios=False)
    for i, x in enumerate(range(-60, 1120, 140)):
        f_ += pino(x, 960, 330 + (i * 89) % 190, "#566040")
    m = _r(-160, 940, W + 320, 800, "#5a5630", 7) + maleza(22, 1000, 30, alto=60) + pino(980, 1080, 760, "#2c3a26")
    esc = escenarios.desenfocar(escena(u, f_, m), u, 5)
    jp = POSES["de_pie"].con(cabeza_baja=6)
    j = Actor(JOEL, jp, Vista(giro=-24), SONRISA, (-0.7, 0.1), borde="#ffd080", luz=1, parpadeos=(2.4,), fase=1.0,
              claves=[(1.1, {}), (1.9, {"pose": jp.con(cabeza_baja=16, cabeza_giro=28), "expresion": "tristeza",
                                        "mirada": (0.5, 0.5)})])
    eb = POSES["de_pie"].con(cabeza_baja=6, cabeza_giro=26, cabeza_ladeo=-4)
    e_ = Actor(ELLIE, eb, Vista(giro=2), "neutral", (0.85, -0.15), borde="#ffd080", luz=1, parpadeos=(1.2,),
               claves=[(0.4, {}), (1.0, {"pose": eb.con(cabeza_baja=12), "expresion": DUDA}), (1.8, {}),
                       (2.3, {"pose": eb.con(cabeza_baja=16, cabeza_giro=10), "mirada": (0.1, 0.7)}), (2.9, {}),
                       (3.4, {"pose": eb.con(cabeza_baja=6, cabeza_giro=16, cabeza_ladeo=-9), "mirada": (0.8, -0.1)})])
    enc_e = encuadrar("primer", e_.esqueleto(), x=350, ajuste=0.86, dy=300)
    enc_j = Encuadre(745, 1420, 1.0)
    mover = transforma("translate", [0, 0.5, dur], ["26 20", "8 6", "-22 -14"], dur, "0.3 0.1 0.4 1")
    return Plano(u, dur, esc, actores=[(j, enc_j), (e_, enc_e)], mover=mover,
                 atmosfera=polvo(22, 34, "#ffe9a8", 250, 1250, 0.85),
                 rotulos=[rotulo("¿Y TÚ?", 330, 104, caja="#c9a44a", t=2.2)], vineta=0.66, foco=(400, 800), t_foto=3.3)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 23)}


# ============================================================= hojas reparto

def hoja_personaje(nombre):
    p = REPARTO[nombre]
    pose, expr, giro = {
        "joel": (POSES["de_pie"], "determinacion", 14),
        "ellie": (POSES["de_pie"].con(brazo_a=((24, 6), (-30, 24)), mano_a="puno"), SONRISA, -14),
        "sarah": (POSES["de_pie"], "feliz", 12),
        "soldado": (POSES["de_pie"].con(brazo_a=((8, 48), (-34, 82)), brazo_b=((24, 26), (-52, 78)),
                                        mano_a="sujeta", mano_b="sujeta"), "neutral", -8),
        "infectado": (POSES["de_pie"].con(cabeza_ladeo=14, torso=8, brazo_a=((20, 30), (30, 60)),
                                          mano_a="abierta", mano_b="abierta"), "furia", 10),
        "medico": (POSES["de_pie"], "neutral", -12),
    }[nombre]
    a = Actor(p, pose, Vista(giro=giro), expr, parpadeos=(), respira=False)
    s = {"ellie": 1.18, "sarah": 1.1}.get(nombre, 1.34)
    enc = Encuadre(512, 1300, s)
    fondo = _r(-160, -200, W + 320, H + 400, "#e9ebe4") + sombra(512, 1300, 210, .18)
    extra = []
    if nombre == "soldado":
        h1, h2 = enc.punto(a.esqueleto().marca("mano_a")), enc.punto(a.esqueleto().marca("mano_b"))
        ang = math.degrees(math.atan2(h2[1] - h1[1], h2[0] - h1[0]))
        extra = [(fusil(h1[0] + 58, h1[1] + (h2[1] - h1[1]) * .22, ang, 1.15), None)]
    return Plano(nombre, 2.0, escena(nombre, fondo), actores=[(a, enc)] + extra, camara=0, vineta=0.0)


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in REPARTO]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] if argv else list(PLANOS)
    hojas = [a for a in argv if a in REPARTO] if argv else list(REPARTO)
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
        render.hoja_de_contacto(hechos, SALIDA / "hoja.png", columnas=6, ancho=340)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
