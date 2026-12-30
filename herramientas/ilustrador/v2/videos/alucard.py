"""
«Castlevania: la historia de Alucard»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/alucard.py                  # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/alucard.py S003 shaft hoja  # algo suelto

Salida: data/ilustraciones/castlevania_sotn_la_historia_de_alucard/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
"""
import json
import math
import random
import re
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import N, G, T, H, W, TINTA, f, oscuro, claro, mezcla, suave, lerp, capsula, escribir, transforma, ciclo, ciclo_attr, LLEGA, ARRANCA, SUAVE  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "castlevania_sotn_la_historia_de_alucard"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-06" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
X0, X1 = esc.X0, esc.X1

ROJO = "#a3172f"
ORO = "#d9aa4a"
PLATA = "#d6dbee"
LUNA = "#f4ecd2"
PIEDRA = "#3a3260"
NOCHE = "#0e0c2a"
VIOLETA = "#9a5cff"


# ================================================================ reparto

ALUCARD = Personaje("alucard", piel="#efe0dc", pelo=("alucard", "#d3d8ec"), ojos="#c8942e", superior="abrigo",
                    color="#211d34", interior="#ece8f2", pantalon="#1a1728", zapatos="#0f0d18",
                    mandibula="fina", corpulencia=0.97, accesorios=("capa", "gotico", "espada"))
DRACULA = Personaje("dracula", piel="#d8c8cf", pelo=("dracula", "#17121f"), ojos="#e51d33", superior="abrigo",
                    color="#2a1830", interior="#7e1228", pantalon="#1d1224", zapatos="#0f0a14",
                    mandibula="cuadrada", corpulencia=1.24, barba="completa", accesorios=("capa", "gotico", "bigote"))
LISA = Personaje("lisa", piel="#f6d3bd", pelo=("lisa", "#eec35e"), ojos="#3f7392", superior="vestido",
                 color="#b9855e", interior="#f4e8d2", pantalon="#9a6c4c", zapatos="#4a2c1e",
                 mandibula="fina", corpulencia=0.84)
RICHTER = Personaje("richter", piel="#e3ac86", pelo=("richter", "#6b3d20"), ojos="#2f5f8a", superior="abrigo",
                    color="#34488c", interior="#e9e0cc", pantalon="#4a3a46", zapatos="#4a2a1a",
                    mandibula="cuadrada", corpulencia=1.1, accesorios=("cinta", "gotico"))
MARIA = Personaje("maria", piel="#f5cdb0", pelo=("maria", "#f3d066"), ojos="#3d7a58", superior="vestido",
                  color="#2f8a5c", interior="#f7f4ea", pantalon="#e8e4da", zapatos="#2f5a44",
                  mandibula="redonda", corpulencia=0.82)
SHAFT = Personaje("shaft", piel="#8c7a96", pelo=("shaft", "#2b2150"), ojos="#f7e27a", superior="abrigo",
                  color="#35285c", interior="#1a1230", pantalon="#261c44", zapatos="#140e26",
                  mandibula="fina", corpulencia=1.02, accesorios=("capucha", "gotico", "ojeras"))
ALDEANO = Personaje("aldeano", piel="#d9a37e", pelo=("corto", "#4a3020"), superior="camisa", color="#8a5a3a",
                    interior="#d8c8a8", pantalon="#4a3a30", mandibula="redonda", corpulencia=1.08)
ALDEANA = Personaje("aldeana", piel="#efc2a0", pelo=("melena", "#5a2f1c"), superior="vestido", color="#7a4a5a",
                    interior="#e8dcc4", pantalon="#6a3a4a", mandibula="fina", corpulencia=0.88)
NINO = Personaje("nino", piel="#f0c4a0", pelo=("rizos", "#8a5a2a"), superior="camiseta", color="#5a7a4a",
                 pantalon="#4a3a4a", mandibula="redonda", corpulencia=0.82)


# ================================================================ rasgos y ropa propios

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_figura_base = rig.figura

MELANCOLIA = replace(cara.EXPRESIONES["neutral"], ceja_int=-9, ceja_ext=5, parpado=0.3, comisura_a=4, comisura_b=4)

PROPIOS = ("alucard", "dracula", "lisa", "richter", "maria", "shaft")


def _cam(d, color, o=7, borde=1.0, op=1):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=o * borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op)


def _lin(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _pelo_delante(p, psi, o):
    estilo, color = p.pelo
    if estilo not in PROPIOS:
        return _pelo_delante_base(p, psi, o)
    s, c = math.sin(psi), math.cos(psi)
    if estilo == "shaft":
        # el borde de la capucha enmarca la cara y la deja en sombra
        d = (f"M {f(-138 + 10 * s)} 96 C {f(-156)} -60 {f(-96)} -168 {f(14 * s)} -172 C {f(96)} -168 {f(156)} -60 {f(138 + 10 * s)} 96 "
             f"L {f(100 + 30 * s)} 92 C {f(108 + 34 * s)} -20 {f(78 + 50 * s)} -76 {f(44 * s)} -82 "
             f"C {f(-78 + 50 * s)} -76 {f(-108 + 34 * s)} -20 {f(-100 + 30 * s)} 92 Z")
        atras = math.cos(psi) < -0.3
        if atras:
            d = "M -140 110 C -158 -60 -96 -176 0 -186 C 96 -176 158 -60 140 110 Q 0 150 -140 110 Z"
        return G(_cam(d, color, o, 1.2), _lin(f"M {f(-110 + 20 * s)} -68 Q {f(14 * s)} -176 {f(110 + 20 * s)} -68", claro(color, 0.25), o * 1.4))
    luz = claro(color, 0.45)
    base = _pelo_delante_base(p.con(pelo=("raya", color)), psi, o)
    if c < -0.3:
        return base
    hijos = [base]
    x = 60 * s
    if estilo == "alucard":
        for k in (-1, 1):
            hijos.append(_cam(f"M {f(x + k * 4)} -112 C {f(x + k * 60)} -108 {f(x + k * 104)} -62 {f(k * 106 + 24 * s)} -6 "
                              f"C {f(k * 120 + 20 * s)} 60 {f(k * 92 + 16 * s)} 130 {f(k * 112 + 10 * s)} 224 "
                              f"C {f(k * 64 + 16 * s)} 160 {f(k * 82 + 24 * s)} 70 {f(k * 80 + 40 * s)} -2 "
                              f"C {f(x + k * 66)} -54 {f(x + k * 28)} -72 {f(x + k * 6)} -76 Z", color, o, 0.9))
            hijos.append(_lin(f"M {f(x + k * 30)} -98 C {f(x + k * 92)} -66 {f(k * 100 + 20 * s)} 30 {f(k * 96 + 12 * s)} 150", luz, o * 0.8, 0.8))
    elif estilo == "dracula":
        hijos = [base,
                 _cam(f"M {f(x - 30)} -100 L {f(x)} -62 L {f(x + 30)} -100 Z", color, o, 0.0)]
        for k in (-1, 1):
            hijos.append(_cam(f"M {f(x + k * 40)} -108 C {f(k * 120 + 20 * s)} -80 {f(k * 116 + 20 * s)} 40 {f(k * 116 + 8 * s)} 160 "
                              f"C {f(k * 90 + 20 * s)} 90 {f(k * 88 + 30 * s)} -6 {f(x + k * 56)} -66 Z", color, o, 0.9))
            hijos.append(_lin(f"M {f(x + k * 58)} -92 C {f(k * 102 + 20 * s)} -50 {f(k * 104 + 20 * s)} 30 {f(k * 104 + 10 * s)} 100", "#5a4a78", o * 0.9))
    elif estilo == "lisa":
        for k in (-1, 1):
            hijos.append(_cam(f"M {f(x)} -110 C {f(x + k * 74)} -108 {f(k * 116 + 20 * s)} -50 {f(k * 104 + 20 * s)} 40 "
                              f"C {f(k * 122 + 12 * s)} 100 {f(k * 90 + 12 * s)} 130 {f(k * 104 + 10 * s)} 176 "
                              f"C {f(k * 70 + 20 * s)} 130 {f(k * 98 + 24 * s)} 60 {f(k * 82 + 34 * s)} 6 "
                              f"C {f(x + k * 72)} -48 {f(x + k * 28)} -62 {f(x)} -78 Z", color, o, 0.9))
        hijos.append(_lin(f"M {f(x - 46)} -92 Q {f(x)} -108 {f(x + 46)} -92", luz, o, 0.9))
    elif estilo == "maria":
        hijos.append(_cam(f"M {f(x - 92)} -30 C {f(x - 102)} -124 {f(x + 40)} -148 {f(x + 98)} -74 C {f(x + 110)} -50 {f(x + 108)} -20 {f(x + 100)} -6 "
                          f"C {f(x + 84)} -54 {f(x + 50)} -62 {f(x + 26)} -84 C {f(x + 10)} -56 {f(x - 30)} -48 {f(x - 56)} -54 "
                          f"C {f(x - 66)} -40 {f(x - 80)} -30 {f(x - 92)} -30 Z", color, o, 0.9))
        hijos.append(_lin(f"M {f(x - 70)} -60 Q {f(x - 50)} -112 {f(x + 8)} -116 M {f(x + 30)} -112 Q {f(x + 74)} -90 {f(x + 92)} -46 M {f(x - 30)} -72 Q {f(x - 4)} -90 {f(x + 14)} -112", claro(color, 0.5), o * 0.9, 0.9))
        hijos.append(N("circle", cx=x + 62, cy=-88, r=15, fill="#f7f4ea", stroke=TINTA, stroke_width=o * 0.7))
        hijos.append(N("circle", cx=x + 62, cy=-88, r=6, fill="#2f8a5c"))
    elif estilo == "richter":
        hijos.append(_cam(f"M {f(x - 100)} -40 L {f(x - 112)} -96 L {f(x - 76)} -92 L {f(x - 70)} -138 L {f(x - 36)} -116 "
                          f"L {f(x - 4)} -152 L {f(x + 24)} -118 L {f(x + 68)} -140 L {f(x + 70)} -100 L {f(x + 112)} -98 L {f(x + 100)} -46 "
                          f"Q {f(x)} -96 {f(x - 100)} -40 Z", color, o, 1.0))
    return G(*hijos)


def _pelo_detras(p, psi):
    if p.pelo[0] in PROPIOS:
        return G()                 # la melena larga va como capa de la figura
    return _pelo_detras_base(p, psi)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    extra = [_accesorios_base(p, psi, o)]
    if "bigote" in ac and frente:
        col = p.pelo[1]
        extra.append(_cam(f"M {f(cx)} 36 C {f(cx - 20)} 30 {f(cx - 42)} 40 {f(cx - 54)} 74 C {f(cx - 32)} 54 {f(cx - 14)} 52 {f(cx)} 46 "
                          f"C {f(cx + 14)} 52 {f(cx + 32)} 54 {f(cx + 54)} 74 C {f(cx + 42)} 40 {f(cx + 20)} 30 {f(cx)} 36 Z", col, o, 0.6))
        extra.append(_cam(f"M {f(cx - 46)} 92 Q {f(cx)} 82 {f(cx + 46)} 92 Q {f(cx + 30)} 136 {f(cx)} 168 Q {f(cx - 30)} 136 {f(cx - 46)} 92 Z", col, o, 0.8))
    if "cinta" in ac:
        d = f"M -106 -58 Q {f(18 * s)} -84 106 -58 L 107 -36 Q {f(18 * s)} -62 -107 -36 Z"
        extra.append(_cam(d, "#2f8cf0", o, 0.9))
        k = -1 if s >= 0 else 1
        x = k * 104
        cola = _cam(f"M {x} -52 Q {x + k * 52} -50 {x + k * 74} -8 L {x + k * 56} -2 Q {x + k * 36} -34 {x} -38 Z "
                    f"M {x} -44 Q {x + k * 30} -6 {x + k * 34} 44 L {x + k * 16} 40 Q {x + k * 14} 2 {x - k * 4} -32 Z", "#2f8cf0", o, 0.8)
        extra.append(G(cola, extra=ciclo("translate", ["0 0", f"{k * 6} -6", "0 0"], 0.9)))
    return G(*extra)


def _falda(esq, color, hasta, ancho, o, abierta=False, ribete=ORO):
    """Faldón desde la cintura hasta las rodillas (1) o los tobillos (2)."""
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    fa, fb = esq.xy(esq.piernas3["a"][hasta]), esq.xy(esq.piernas3["b"][hasta])
    izq, der = (a, fa), (b, fb)
    if izq[0][0] > der[0][0]:
        izq, der = der, izq
    y0 = min(a[1], b[1]) - 16
    y1 = max(fa[1], fb[1]) + (-14 if hasta == 2 else -6)
    x0, x1 = izq[0][0] - 28, der[0][0] + 28
    bx0, bx1 = min(izq[1][0], x0 + 10) - ancho, max(der[1][0], x1 - 10) + ancho
    mx = (x0 + x1) / 2
    pico = y0 + 30 if abierta else y1 + 12
    hueco = 22 if abierta else 0
    d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} Q {f((x1 + bx1) / 2 + 10)} {f((y0 + y1) / 2)} {f(bx1)} {f(y1)} "
         f"Q {f((bx1 + mx) / 2)} {f(y1 + 14)} {f(mx + hueco)} {f(y1 + 6)} L {f(mx)} {f(pico)} "
         f"L {f(mx - hueco)} {f(y1 + 6)} Q {f((bx0 + mx) / 2)} {f(y1 + 14)} {f(bx0)} {f(y1)} "
         f"Q {f((x0 + bx0) / 2 - 10)} {f((y0 + y1) / 2)} {f(x0)} {f(y0)} Z")
    orla = (f"M {f(bx0 + 4)} {f(y1 - 10)} Q {f((bx0 + mx) / 2)} {f(y1 + 4)} {f(mx - hueco)} {f(y1 - 4)} "
            f"M {f(mx + hueco)} {f(y1 - 4)} Q {f((bx1 + mx) / 2)} {f(y1 + 4)} {f(bx1 - 4)} {f(y1 - 10)}")
    pl = (f"M {f(x0 + 24)} {f(y0 + 24)} L {f((bx0 + mx) / 2 - 6)} {f(y1 - 8)} "
          f"M {f(x1 - 24)} {f(y0 + 24)} L {f((bx1 + mx) / 2 + 6)} {f(y1 - 8)}")
    return G(_cam(d, color, o, 1.2), _lin(pl, claro(color, 0.14), o * 1.2), _lin(orla, ribete, o * 1.4))


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    ac = p.accesorios
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
    if p.superior == "vestido":
        corta = p.nombre == "maria"
        det = [rig._forma(esq, [(196, -0.9), (188, 0), (196, 0.9), (140, 0.5), (112, 0), (140, -0.5)], p.interior, o),
               rig._trazo(esq, [(72, -1.5), (66, 0), (72, 1.5)], "#f7f4ea" if corta else "#6a3f2a", 16)]
        if not corta:
            det.append(rig._forma(esq, [(58, -0.5), (58, 0.5), (-20, 0.8), (-20, -0.8)], p.interior, o))
        falda = _falda(esq, p.color, 1 if corta else 2, 30, o, False, p.interior)
        if corta:
            falda = G(_falda(esq, p.interior, 1, 40, o, False, p.interior), falda)
        return G(falda, base, *det)
    if "gotico" not in ac:
        return base
    ribete = {"alucard": ORO, "dracula": ROJO, "richter": "#e9e0cc", "shaft": "#8a6ad8"}[p.nombre]
    largo = 1 if p.nombre == "richter" or esq.pose.pierna_a[0][1] > 40 or esq.pose.pierna_a[1][1] < -40 else 2
    falda = _falda(esq, p.color, largo, 22, o, p.nombre != "shaft", ribete)
    det = [rig._trazo(esq, [(20, -1.55), (14, 0), (20, 1.55)], TINTA, 26),
           rig._trazo(esq, [(20, -1.55), (14, 0), (20, 1.55)], "#5a3522", 17)]
    q = esq.xy(esq._torso((0, 16, 54)))
    det.append(N("rect", x=q[0] - 15, y=q[1] - 14, width=30, height=28, rx=6, fill=ORO, stroke=TINTA, stroke_width=o * 0.8, opacity=frente))
    for h in (116, 82, 50):
        for lat in (-0.36, 0.36):
            q, v = rig._punto_torso(esq, h, lat)
            det.append(N("circle", cx=q[0], cy=q[1], r=6, fill=ORO, stroke=TINTA, stroke_width=2.5, opacity=v))
    if p.nombre == "alucard":
        det.append(rig._forma(esq, [(192, -0.2), (192, 0.2), (150, 0.34), (120, 0.04), (150, -0.34)], "#f2f0f8", o))
        det.append(rig._trazo(esq, [(170, 0), (140, 0)], ROJO, 10))
    if p.nombre == "richter":
        det.append(rig._trazo(esq, [(176, -1.3), (100, -0.2), (24, 0.9)], "#8a2a22", 18))
    espada = G()
    if "espada" in ac and not esq.pose.mano_b == "sujeta":
        a, b = esq.xy(esq._torso((-66, 20, 30))), esq.xy(esq._torso((-108, -190, 10)))
        d = f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}"
        espada = G(_lin(d, TINTA, 30), _lin(d, "#4a2a5a", 18),
                   _lin(f"M {f(a[0] - 26)} {f(a[1] + 8)} L {f(a[0] + 26)} {f(a[1] - 8)}", TINTA, 20),
                   _lin(f"M {f(a[0] - 24)} {f(a[1] + 7)} L {f(a[0] + 24)} {f(a[1] - 7)}", ORO, 11),
                   _lin(f"M {f(a[0])} {f(a[1])} L {f(a[0] + 8)} {f(a[1] - 46)}", TINTA, 20),
                   _lin(f"M {f(a[0])} {f(a[1])} L {f(a[0] + 8)} {f(a[1] - 44)}", PLATA, 10))
    return G(falda, base, *det, espada)


# ---------------------------------------------------------------- capa y melena

_LARGOS = {"alucard": (340, 150), "dracula": (230, 138), "lisa": (240, 138), "richter": (120, 122),
           "maria": (96, 128)}


def _melena(esq, fase):
    p = esq.p
    largo, ancho = _LARGOS[p.pelo[0]]
    color = p.pelo[1]
    psi = math.radians(esq.vista.giro + esq.pose.cabeza_giro)
    s = math.sin(psi)
    atras = math.cos(psi) < -0.3
    cx, cy, ce, _ = esq.proy(esq.cabeza3)
    k = -46 * s
    a = ancho * (0.76 if atras else 1.0)
    pts = [(0, -122), (70, -104), (108, -52), (a - 14 + k * 0.3, 30), (a + k * 0.5, largo * 0.55),
           (a + 8 + k, largo), (a * 0.56 + k, largo * 0.8), (a * 0.36 + k, largo * 1.06), (k, largo * 0.84),
           (-a * 0.36 + k, largo * 1.08), (-a * 0.56 + k, largo * 0.8), (-a - 8 + k, largo * 0.98),
           (-a + k * 0.5, largo * 0.55), (-a + 14 + k * 0.3, 30), (-108, -52), (-70, -104)]
    d = suave(pts, tension=0.75)
    fondo = oscuro(color, 0.04 if atras else 0.2)
    mechas = "".join(f"M {f(x * 0.45)} -20 C {f(x * 0.8)} {f(largo * 0.3)} {f(x * 0.55 + k)} {f(largo * 0.55)} {f(x + k)} {f(largo * 0.82)} "
                     for x in ((-84, -56, -28, 0, 28, 56, 84) if atras else (-132, -114, -92, 92, 114, 132)))
    periodo = 2.6 + 0.4 * fase
    brillo_ = ""
    if atras:
        brillo_ = _cam(f"M {f(8)} -108 C 84 -92 {f(a * 0.8)} 60 {f(a * 0.82 + k)} {f(largo * 0.78)} L {f(a * 0.36 + k)} {f(largo * 0.96)} C 56 {f(largo * 0.5)} 40 -20 8 -108 Z",
                       oscuro(color, 0.2), 0, 0.0, 0.75)
    else:
        brillo_ = G()
    ondea = ciclo("skewX", ["-3.2", "3.6", "-3.2"], periodo, fase, "0.45 0 0.55 1")
    return T("translate", f"{f(cx)} {f(cy)}",
             T("scale", f(ce),
               G(N("path", d=d, fill=fondo, stroke=TINTA, stroke_width=8, stroke_linejoin="round"), brillo_,
                 _lin(mechas, claro(color, 0.3), 7, 0.75), _lin(mechas.replace("-20 C", "40 C"), oscuro(color, 0.25), 5, 0.6), extra=ondea)))


def _capa(esq, fase):
    """La capa: forro rojo si se ve de frente, paño negro si se ve de espaldas; ondea."""
    p = esq.p
    atras = math.cos(math.radians(esq.vista.giro)) < -0.3
    hi, hd = esq.xy(esq._torso((-84, 176, -26))), esq.xy(esq._torso((84, 176, -26)))
    if hi[0] > hd[0]:
        hi, hd = hd, hi
    cu = esq.xy(esq._torso((0, 190, -26)))
    ox, oy = cu
    sentado = esq.pose.pierna_a[0][1] > 40
    ab = 200 if not sentado else 150
    viento = -math.sin(math.radians(esq.vista.giro)) * 90
    y = -34
    pts = [hi, (ox, oy - 14), hd, (hd[0] + 56, (hd[1] + y) * 0.55), (ox + ab + viento, y), (ox + ab * 0.55 + viento, y - 34),
           (ox + ab * 0.2 + viento, y + 6), (ox - ab * 0.22 + viento, y - 30), (ox - ab * 0.6 + viento, y + 4),
           (ox - ab + viento, y - 12), (hi[0] - 56, (hi[1] + y) * 0.55)]
    rel = [(q[0] - ox, q[1] - oy) for q in pts]
    d = suave(rel, tension=0.6)
    negro, rojo = "#171426", "#8e1630"
    tela = negro if atras else rojo
    pliegues = (f"M {f(rel[0][0] * 0.6)} {f(rel[0][1] + 60)} Q {f(rel[9][0] * 0.62)} {f(rel[9][1] * 0.6)} {f(rel[8][0] * 0.8)} {f(rel[8][1] - 24)} "
                f"M {f(rel[2][0] * 0.6)} {f(rel[2][1] + 60)} Q {f(rel[4][0] * 0.62)} {f(rel[4][1] * 0.6)} {f(rel[6][0] * 1.3)} {f(rel[6][1] - 28)}")
    bordes = (f"M {f(rel[0][0])} {f(rel[0][1])} Q {f(rel[10][0] - 20)} {f(rel[10][1])} {f(rel[9][0])} {f(rel[9][1])} "
              f"M {f(rel[2][0])} {f(rel[2][1])} Q {f(rel[3][0] + 20)} {f(rel[3][1])} {f(rel[4][0])} {f(rel[4][1])}")
    onda = ciclo("skewX", ["-2.6", "3", "-2.6"], 2.2 + 0.3 * fase, fase, "0.45 0 0.55 1")
    cuello = G(*[_cam(f"M {f(k * 30)} 20 L {f(k * 134)} -104 Q {f(k * 126)} -10 {f(k * 92)} 36 Z", "#b01c38", 7)
                 for k in (-1, 1)])
    return T("translate", f"{f(ox)} {f(oy)}",
             G(G(N("path", d=d, fill=tela, stroke=TINTA, stroke_width=9, stroke_linejoin="round"),
                 _lin(pliegues, oscuro(tela, 0.4) if not atras else "#37305a", 14),
                 _lin(bordes, negro if not atras else "#c8223e", 22 if not atras else 16), extra=onda),
               cuello))


def _figura(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    base = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    p = esq.p
    atras = math.cos(math.radians(esq.vista.giro + esq.pose.cabeza_giro)) < -0.3
    capa = _capa(esq, fase) if "capa" in p.accesorios else G()
    melena = _melena(esq, fase) if p.pelo[0] in _LARGOS else G()
    if atras:
        return G(base, capa, melena)
    return G(capa, melena, base)


cara._accesorios = _accesorios
cara.pelo_delante = _pelo_delante
cara.pelo_detras = _pelo_detras
rig._torso = _torso
rig.figura = _figura


def _menos_muestras(actor, pasos=3):
    """Con capa y melena cada pose pesa mucho: menos intermedios por gesto bastan."""
    return _fotogramas_base(actor, getattr(actor, "pasos", pasos))


_fotogramas_base = rig.Actor.fotogramas_clave
rig.Actor.fotogramas_clave = _menos_muestras


def aligerar(svg):
    """Deja las coordenadas de los trazos con un solo decimal (los tiempos no se tocan)."""
    def recorta(m):
        return re.sub(r"(\d+\.\d)\d+", r"\1", m.group(0))
    return re.sub(r'(?:\bd="[^"]*"|values="M [^"]*")', recorta, svg)


# ================================================================ utilidades

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, [str(v) for v in valores], dur,
                   f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas) + "</g>")


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def destello(t, color="#e8e4ff", op=0.6, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True, fase=0.0, picado=0):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro, picado=picado))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira, fase)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def silueta(svg, uid, color="#140c26", op=1.0, mezcla_=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    k = 1 - mezcla_
    m = " ".join(f"{k if j == 0 else 0} {k if j == 1 else 0} {k if j == 2 else 0} 0 {v * mezcla_:.3f}"
                 for j, v in enumerate(rgb)) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1700" height="2200" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def sombra(x, y, rx, op=0.45):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.15)}" fill="#06040f" opacity="{op}"/>'


def cabeza_px(actor, enc):
    """Centro de la cabeza y escala en el lienzo (pose de referencia)."""
    esq = actor.esqueleto()
    cx, cy, ce, _ = esq.proy(esq.cabeza3)
    x, y = enc.punto((cx, cy))
    return x, y, ce * enc.s, math.radians(actor.vista.giro + esq.pose.cabeza_giro)


def ojos_brillan(uid, actor, enc, color, t=0.0, fuerza=1.0, baja=None):
    """Halo que late sobre los dos ojos."""
    x, y, k, psi = cabeza_px(actor, enc)
    dy = (actor.esqueleto().pose.cabeza_baja * 0.9) if baja is None else baja
    out = ""
    for lado in (-1, 1):
        ex, ancho, vis = cara._proy(lado * 0.43, psi)
        if not vis:
            continue
        px, py = x + ex * k, y + (-6 + dy) * k
        out += atm.brillo(f"{uid}oj{lado + 1}", px, py, 62 * k * fuerza, 48 * k * fuerza, color, 0.95)
        out += (f'<ellipse cx="{f(px)}" cy="{f(py)}" rx="{f(12 * k * ancho)}" ry="{f(12 * k)}" fill="{color}">'
                f'{ciclo_attr("opacity", [1, 0.45, 1], 0.9)}</ellipse>'
                f'<circle cx="{f(px - 3 * k)}" cy="{f(py - 4 * k)}" r="{f(3.5 * k)}" fill="#ffffff"/>')
    return aparece(out, t, 0.3) if t else out


def mano_px(actor, enc, lado="b"):
    return enc.punto(actor.esqueleto().marca("mano_" + lado))


def espada(x, y, ang, largo=360, s=1.0):
    """Espada empuñada en (x, y); `ang` en grados, 0 hacia arriba."""
    hoja = (p_(f"M -17 -34 L -13 {-largo} L 0 {-largo - 46} L 13 {-largo} L 17 -34 Z", PLATA, 7)
            + p_(f"M 0 -44 L 0 {-largo - 16}", borde=6, color="#8a92b8"))
    mango = (r(-11, -30, 22, 76, "#3a2244", 6, 8) + p_("M -62 -44 Q 0 -18 62 -44 L 58 -24 Q 0 -2 -58 -24 Z", ORO, 7)
             + f'<circle cx="0" cy="54" r="15" fill="{ROJO}" stroke="{TINTA}" stroke-width="6"/>')
    return en(x, y, hoja + mango, s, ang)


def latigo(x, y, puntos, ancho=16, t=None, dur=3.0):
    """Látigo desde la mano (x, y) por los puntos relativos dados (dos tramos cúbicos)."""
    a, b, c, d_, e_, g_ = puntos
    d = (f"M {f(x)} {f(y)} C {f(x + a[0])} {f(y + a[1])} {f(x + b[0])} {f(y + b[1])} {f(x + c[0])} {f(y + c[1])} "
         f"C {f(x + d_[0])} {f(y + d_[1])} {f(x + e_[0])} {f(y + e_[1])} {f(x + g_[0])} {f(y + g_[1])}")
    trazo = ""
    if t is not None:
        trazo = (f'<animate attributeName="stroke-dashoffset" begin="{f(t)}s" dur="0.4s" fill="freeze" calcMode="spline" '
                 f'keyTimes="0;1" keySplines="{LLEGA}" values="2600;0"/>')
    out = ""
    for col, w in ((TINTA, ancho + 10), ("#8a5426", ancho)):
        dash = ' stroke-dasharray="2600" stroke-dashoffset="2600"' if t is not None else ""
        out += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{dash}>{trazo}</path>')
    out += f'<circle cx="{f(x)}" cy="{f(y)}" r="17" fill="#5a3018" stroke="{TINTA}" stroke-width="6"/>'
    return out


def murcielago(x, y, s=1.0, fase=0.0, color="#0c0820", vuelo=None, dur=4.0):
    """Murciélago que aletea; `vuelo` = (dx, dy) que recorre durante el plano."""
    ala = ("M 8 -4 C 30 -38 70 -46 116 -26 C 100 -16 96 -4 96 10 C 82 -4 68 -2 62 14 C 50 0 38 2 34 20 "
           "C 26 8 16 8 8 12 Z")
    per = 0.34 + 0.05 * (fase % 1)
    alas = ""
    for k in (1, -1):
        bate = ciclo("rotate", [str(-26 * k), str(30 * k), str(-26 * k)], per, fase, "0.45 0 0.55 1")
        alas += f'<g>{bate}<g transform="scale({k} 1)">{p_(ala, color, 3, "#6a4ab0")}</g></g>'
    cuerpo = (p_("M -11 -12 L -14 -34 L -3 -20 L 3 -20 L 14 -34 L 11 -12 C 18 4 8 24 0 28 C -8 24 -18 4 -11 -12 Z", color, 3, "#6a4ab0")
              + '<circle cx="-5" cy="-9" r="2.6" fill="#ff4a5a"/><circle cx="5" cy="-9" r="2.6" fill="#ff4a5a"/>')
    bicho = f'<g>{ciclo("translate", ["0 0", "0 -14", "0 0"], per * 2, fase)}{alas}{cuerpo}</g>'
    if vuelo:
        bicho = anim("translate", [0, dur], ["0 0", f"{f(vuelo[0])} {f(vuelo[1])}"], dur, bicho, "0.2 0.5 0.5 1")
    return en(x, y, bicho, s)


def bandada(semilla, n, x0, y0, x1, y1, dur, s=(0.4, 1.0), vuelo=(160, -120)):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        out += murcielago(rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(*s), rnd.uniform(0, 1),
                          vuelo=(vuelo[0] * rnd.uniform(0.4, 1.4), vuelo[1] * rnd.uniform(0.4, 1.4)), dur=dur)
    return out


def estrellas(semilla, y1, n=60):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, y, rr = rnd.uniform(-40, W + 40), rnd.uniform(0, y1), rnd.uniform(1.2, 3.4)
        an = ciclo_attr("opacity", [0.95, 0.2, 0.95], rnd.uniform(1.4, 3), rnd.uniform(0, 2)) if i % 3 == 0 else ""
        out += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rr)}" fill="#f1ecff" opacity="0.85">{an}</circle>'
    return out


def luna(uid, x, y, rad, halo="#b79bff", color=LUNA):
    out = atm.brillo(uid + "lu", x, y, rad * 1.9, rad * 1.9, halo, 0.75)
    out += f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{color}"/>'
    for dx, dy, k in ((-0.42, -0.3, 0.2), (0.3, 0.1, 0.27), (-0.14, 0.46, 0.13), (0.42, -0.45, 0.1), (-0.56, 0.2, 0.08)):
        out += f'<circle cx="{f(x + dx * rad)}" cy="{f(y + dy * rad)}" r="{f(k * rad)}" fill="{mezcla(color, "#b9a98a", 0.45)}" opacity="0.7"/>'
    return out


def cielo(uid, paradas, y0=-200, y1=H + 200):
    return esc._grad(f"{uid}cielo", paradas) + r(X0 - 200, y0, X1 - X0 + 400, y1 - y0, f"url(#{uid}cielo)")


NOCHE_GRAD = [(0, "#0b0a26"), (0.45, "#24215a"), (0.75, "#54307a"), (1, "#8a2a56")]


def castillo(color="#161036", borde="#6a54b0", luz="#ffc85a", semilla=4):
    """El castillo de Drácula, con la base centrada en (0, 0); mide unos 640 x 700."""
    rnd = random.Random(semilla)
    out = p_("M -420 60 C -340 -10 -300 0 -240 -70 L -180 -110 L -90 -96 L 0 -130 L 110 -104 L 200 -116 L 260 -60 C 320 0 360 -10 430 60 L 430 200 L -420 200 Z",
             oscuro(color, 0.3), 6, borde)

    def torre(x, base, w, h, aguja, ventanas=2):
        t = r(x - w / 2, base - h, w, h, color) + p_(f"M {x - w / 2} {base - h} V {base} M {x + w / 2} {base - h} V {base}", borde=4, color=borde)
        t += r(x - w / 2 - 10, base - h - 4, w + 20, 18, color) + p_(f"M {x - w / 2 - 10} {base - h - 4} h {w + 20}", borde=4, color=borde)
        t += p_(f"M {x - w / 2 - 14} {base - h - 4} Q {x - w * 0.18} {base - h - aguja * 0.45} {x} {base - h - aguja} "
                f"Q {x + w * 0.18} {base - h - aguja * 0.45} {x + w / 2 + 14} {base - h - 4} Z", oscuro(color, 0.2), 4, borde)
        t += p_(f"M {x} {base - h - aguja} v -34 m -10 10 h 20", borde=4, color=borde)
        for i in range(ventanas):
            vy = base - h + 36 + i * 64
            vx = x - 9 + rnd.uniform(-6, 6)
            an = ciclo_attr("opacity", [1, 0.55, 1], rnd.uniform(1.1, 2.4), rnd.uniform(0, 2))
            t += p_(f"M {f(vx)} {f(vy + 34)} v -20 q 9 -20 18 0 v 20 Z", luz, extra=an)
        return t

    out += torre(-250, -40, 70, 210, 150) + torre(252, -40, 66, 250, 170) + torre(-170, -70, 56, 330, 190, 3)
    out += torre(164, -80, 60, 300, 160, 3)
    muro = "M -160 -90 L -160 -300"
    for i in range(8):
        muro += f" h 20 v -24 h 20 v 24"
    out += p_(muro + " L 160 -90 Z", color, 4, borde)
    out += torre(0, -250, 116, 250, 230, 3) + torre(-84, -270, 46, 150, 140, 1) + torre(84, -270, 46, 180, 150, 1)
    out += p_("M -52 -90 V -180 Q 0 -250 52 -180 V -90 Z", "#5a1c3a", 6, borde)
    for x in (-112, -76, 62, 98):
        out += p_(f"M {x} -170 v -34 q 8 -20 16 0 v 34 Z", luz, extra=ciclo_attr("opacity", [1, 0.5, 1], 1.3 + abs(x) / 100))
    return out


def vitral(uid, x, y, w, h, semilla, rota=0):
    """Ventana ojival con vidrios de colores; (x, y) es el centro de la base."""
    rnd = random.Random(semilla)
    marco = f"M {-w / 2} 0 V {-h * 0.62} Q {-w / 2} {-h * 0.9} 0 {-h} Q {w / 2} {-h * 0.9} {w / 2} {-h * 0.62} V 0 Z"
    cid = f"{uid}vit{int(x)}_{int(y)}"
    vidrios = ""
    filas, cols = 7, 3
    for i in range(filas):
        for j in range(cols):
            a, b = -w / 2 + j * w / cols, -h + i * h / filas
            c = rnd.choice(("#6a2fb0", "#a3172f", "#2f4fb8", "#c9466a", "#4a2a86", "#d9963a"))
            vidrios += p_(f"M {f(a)} {f(b)} h {f(w / cols)} v {f(h / filas)} h {f(-w / cols)} Z", c, 6)
    cruz = f"M 0 {-h} V 0 M {-w / 2} {-h * 0.62} H {w / 2}"
    roseta = f'<circle cx="0" cy="{f(-h * 0.7)}" r="{f(w * 0.24)}" fill="#e8b44a" stroke="{TINTA}" stroke-width="7"/>'
    return en(x, y, atm.brillo(uid + f"v{int(x)}", 0, -h / 2, w * 1.25, h * 0.85, "#a060ff", 0.55)
              + f'<clipPath id="{cid}"><path d="{marco}"/></clipPath><g clip-path="url(#{cid})">{vidrios}</g>'
              + p_(cruz, borde=9) + roseta + p_(marco, borde=26, color="#6a5a8e") + p_(marco, borde=7), 1, rota)


def vela(uid, x, y, s=1.0, fase=0.0):
    llama = "M 0 -46 C 8 -28 18 -18 12 -4 Q 0 8 -12 -4 C -18 -18 -5 -26 0 -46 Z"
    out = atm.brillo(uid + f"ve{int(x)}_{int(y)}", 0, -20, 90, 100, "#ffac4a", 0.6)
    out += r(-9, 0, 18, 62, "#e8dcc4", 5, 4)
    out += (f'<g>{ciclo("scale", ["1 1", "0.86 1.2", "1.08 0.9", "1 1"], 0.7, fase)}'
            f'{p_(llama, "#ffab2e", 4)}{p_("M 0 -24 C 5 -14 8 -8 5 -2 Q 0 4 -5 -2 C -8 -8 -3 -13 0 -24 Z", "#fff0a8")}</g>')
    return en(x, y, out, s)


def candelabro(uid, x, y, s=1.0):
    """Pie de hierro con tres velas; (x, y) es la base."""
    hierro = (p_("M -56 0 Q 0 -40 56 0 M 0 -16 V -330 M -74 -340 Q -70 -270 0 -276 Q 70 -270 74 -340", borde=22)
              + p_("M -56 0 Q 0 -40 56 0 M 0 -16 V -330 M -74 -340 Q -70 -270 0 -276 Q 70 -270 74 -340", borde=10, color="#b08a3a"))
    return en(x, y, hierro + vela(uid + "a", -74, -402, 1, 0.1) + vela(uid + "b", 0, -392, 1.1, 0.4) + vela(uid + "c", 74, -402, 1, 0.7), s)


def suelo(uid, hz, c1="#2a2148", c2="#161130", alfombra=True):
    out = r(X0, hz, X1 - X0, H - hz + 200, c1, 6)
    y, alto, i = hz, 26.0, 0
    while y < H + 100:
        w = alto * 3.6
        x, j = 512 - w * 12, i % 2
        while x < X1:
            if j % 2 == 0 and x + w > X0:
                out += p_(f"M {f(x)} {f(y)} h {f(w)} l {f((x + w - 512) * 0.14)} {f(alto)} h {f(-w * 1.14)} Z", c2)
            x, j = x + w, j + 1
        y, alto, i = y + alto, alto * 1.34, i + 1
    if alfombra:
        out += p_(f"M 420 {hz} L 604 {hz} L 880 {H + 100} L 144 {H + 100} Z", "#7e1230", 6)
        out += p_(f"M 440 {hz} L 188 {H + 100} M 584 {hz} L 836 {H + 100}", borde=9, color=ORO)
    return out


def salon(uid, hz=900, semilla=3, ventanas=(150, 512, 874), alto=520, alfombra=True):
    fondo = cielo(uid, [(0, "#120e30"), (1, "#2c2252")])
    fondo += esc.ladrillos(uid, X0, -100, X1 - X0, hz + 110, "#332a56", "#1a1438", 1.3)
    for i, x in enumerate(ventanas):
        fondo += vitral(uid, x, hz - 140, 190, alto, semilla + i)
    medio = suelo(uid, hz, alfombra=alfombra)
    for x in (-20, 318, 706, 1044):
        medio += (r(x - 40, -100, 80, hz + 100, "#453a70", 7) + r(x - 22, -100, 14, hz + 100, "#5a4d8a")
                  + r(x - 56, hz - 40, 112, 46, "#54477f", 7))
    return fondo, medio


def caracol(uid, x, base, alto=900, rad=230, color="#4a3d74"):
    """Escalera de caracol en torno a una columna."""
    out_atras, out_delante = "", ""
    n = 26
    for i in range(n):
        a = i * 0.52
        y = base - i * alto / n
        dx, prof = math.cos(a) * rad, math.sin(a)
        y1 = y + prof * 34
        x2, y2 = x + math.cos(a + 0.55) * rad, y - alto / n + math.sin(a + 0.55) * 34
        c = mezcla(color, "#0c0820", 0.45 - 0.45 * (prof + 1) / 2)
        peld = (p_(f"M {f(x)} {f(y)} L {f(x + dx)} {f(y1)} L {f(x2)} {f(y2)} L {f(x)} {f(y - alto / n)} Z", claro(c, 0.14), 5)
                + p_(f"M {f(x)} {f(y)} L {f(x + dx)} {f(y1)} v 26 L {f(x)} {f(y + 26)} Z", c, 5)
                + p_(f"M {f(x + dx)} {f(y1)} v -84", borde=7, color="#b08a3a"))
        if prof < 0:
            out_atras += peld
        else:
            out_delante += peld
    columna = r(x - 34, base - alto - 80, 68, alto + 120, "#3a2f62", 7) + r(x - 18, base - alto - 80, 12, alto + 120, "#5a4d8a")
    return out_atras + columna + out_delante


def llamas(uid, x, y, w, s=1.0, n=7, semilla=5):
    rnd = random.Random(semilla)
    out = atm.brillo(uid + "ll", x, y - 60 * s, w, w * 0.75, "#ff6a2a", 0.85, parpadeo=1.6)
    for i in range(n):
        xi = x + (i / max(1, n - 1) - 0.5) * w * 0.9
        h = rnd.uniform(90, 200) * s * (1 - abs(i / max(1, n - 1) - 0.5))
        for col, k in (("#e0451a", 1.0), ("#ffa22e", 0.66), ("#ffe37a", 0.34)):
            d = (f"M 0 {f(-h * k)} C {f(14 * s * k)} {f(-h * 0.6 * k)} {f(46 * s * k)} {f(-h * 0.3 * k)} {f(30 * s * k)} 0 "
                 f"Q 0 16 {f(-30 * s * k)} 0 C {f(-46 * s * k)} {f(-h * 0.3 * k)} {f(-12 * s * k)} {f(-h * 0.55 * k)} 0 {f(-h * k)} Z")
            out += (f'<g transform="translate({f(xi)} {f(y)})"><g>'
                    f'{ciclo("scale", ["1 1", "0.9 1.18", "1.08 0.9", "1 1"], rnd.uniform(0.5, 0.8), rnd.uniform(0, 1))}'
                    f'{p_(d, col, 4 if k == 1 else 0)}</g></g>')
    return out


def antorcha_mano(uid, x, y, s=1.0):
    return (p_(f"M {x} {y + 150 * s} L {x} {y}", borde=24 * s) + p_(f"M {x} {y + 150 * s} L {x} {y}", borde=13 * s, color="#6a3f22")
            + llamas(uid, x, y, 60 * s, s * 0.8, 2, int(abs(x))))


def chispas(semilla, x, y, n, t, color="#ffe9a8", radio=380):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        a, d = rnd.uniform(0, math.tau), rnd.uniform(0.35, 1) * radio
        forma = p_(f"M 0 {-rnd.uniform(14, 34):.0f} L 9 0 L 0 {rnd.uniform(8, 18):.0f} L -9 0 Z", color, 3)
        out += (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="1.1s" fill="freeze" values="1;1;0" keyTimes="0;0.6;1"/>'
                f'<g><animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="1.1s" fill="freeze" '
                f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="{f(x)} {f(y)};{f(x + d * math.cos(a))} {f(y + d * math.sin(a))}"/>'
                f'<g transform="rotate({rnd.uniform(0, 360):.0f})">{forma}</g></g></g>')
    return out


def cenizas(semilla, x0, y0, x1, y1, n, t, dur, color="#d24a6a"):
    """Partículas que se desprenden y suben: alguien que se deshace."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        ini = t + rnd.uniform(0, max(0.2, dur - t - 1.2))
        c = rnd.choice((color, "#8a5cd0", "#1a1028", "#ffb0b8"))
        tam = rnd.uniform(6, 17)
        out += (f'<g opacity="0"><animate attributeName="opacity" begin="{f(ini)}s" dur="1.3s" fill="freeze" values="0;1;0" keyTimes="0;0.2;1"/>'
                f'<g><animateTransform attributeName="transform" type="translate" begin="{f(ini)}s" dur="1.3s" fill="freeze" '
                f'calcMode="spline" keyTimes="0;1" keySplines="0.45 0 0.8 0.7" values="{f(x)} {f(y)};{f(x + rnd.uniform(40, 200))} {f(y - rnd.uniform(140, 340))}"/>'
                f'<path d="M 0 {f(-tam)} L {f(tam * 0.7)} 0 L 0 {f(tam)} L {f(-tam * 0.7)} 0 Z" fill="{c}"/></g></g>')
    return out


def trono(x, y, s=1.0, color="#5a1430"):
    """Sillón gótico; (x, y) es el suelo bajo su centro."""
    t = (p_("M -230 -40 V -640 L -190 -720 L -150 -650 Q -80 -800 0 -850 Q 80 -800 150 -650 L 190 -720 L 230 -640 V -40 Z", "#2b2046", 9)
         + p_("M -176 -120 V -600 Q -90 -720 0 -780 Q 90 -720 176 -600 V -120 Z", color, 7)
         + p_("M -176 -600 Q 0 -520 176 -600", borde=7, color=ORO)
         + f'<circle cx="0" cy="-780" r="28" fill="{ROJO}" stroke="{ORO}" stroke-width="9"/>')
    for k in (-1, 1):
        t += (f'<circle cx="{k * 190}" cy="-740" r="24" fill="{ORO}" stroke="{TINTA}" stroke-width="7"/>'
              + r(k * 210 - 48, -270, 96, 40, ORO, 8, 14) + r(k * 210 - 28, -232, 56, 232, "#2b2046", 8))
    t += r(-270, -12, 540, 44, "#3a2c60", 8) + r(-190, -190, 380, 70, oscuro(color, 0.15), 8, 20)
    return en(x, y, t, s)


def cuadro(x, y, w, h, contenido, uid):
    cid = f"{uid}cua"
    return (r(x - w / 2 - 22, y - h / 2 - 22, w + 44, h + 44, ORO, 9, 8)
            + f'<clipPath id="{cid}"><rect x="{f(x - w / 2)}" y="{f(y - h / 2)}" width="{f(w)}" height="{f(h)}"/></clipPath>'
            + r(x - w / 2, y - h / 2, w, h, "#3a1630", 6) + f'<g clip-path="url(#{cid})">{contenido}</g>')


# ================================================================ planos

def S001():
    """Gancho: primer plano de Alucard abriendo los ojos; detrás se alza la sombra de Drácula."""
    uid, dur = "S001", DUR["S001"]
    fondo = (cielo(uid, [(0, "#0c0824"), (0.55, "#3a1450"), (1, "#7a1434")]) + estrellas(1, 700)
             + luna(uid, 250, 560, 270, "#c23a6a"))
    dra = figura(DRACULA, POSES["de_pie"], 738, 1760, 1.95, uid + "d", -12, "desprecio", respira=False)
    dra = silueta(dra, uid + "d", "#1c0a2a", 1, 0.62)
    ojosd = ""
    for dx in (-51, 55):
        ojosd += atm.brillo(uid + f"e{dx}", 716 + dx, 1760 - 1.95 * 608, 70, 46, "#ff2a44", 1)
        ojosd += f'<ellipse cx="{716 + dx}" cy="{f(1760 - 1.95 * 608)}" rx="22" ry="11" fill="#ff5a5a"/>'
    sombra_d = anim("translate", [0, 0.9], ["120 260", "0 0"], dur, dra + aparece(ojosd, 0.55, 0.2))
    base = POSES["de_pie"].con(cabeza_baja=14, cabeza_ladeo=-4)
    cerrados = replace(cara.EXPRESIONES["neutral"], parpado=1.0, parpado_inf=0.4, ceja_int=6)
    alu = Actor(ALUCARD, base, Vista(giro=16), cerrados, (0, 0.3), luz=1, borde="#ff5a7a", parpadeos=(2.9,), claves=[
        (0.2, {}), (0.55, {"expresion": "determinacion", "mirada": (0.1, 0), "pose": base.con(cabeza_baja=4, cabeza_ladeo=0)}),
        (1.5, {}), (2.2, {"mirada": (0.85, -0.2), "pose": base.con(cabeza_baja=6, cabeza_giro=20)})])
    enc = encuadrar("primer", alu.esqueleto(), x=360, ajuste=0.74, dy=330)
    cuerpo = zoom(Plano(uid, dur)._actor(0, alu, enc), 360, 850, [0, 0.45, dur], [1.12, 1.0, 1.06], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, sombra_d + bandada(2, 6, 100, 380, 900, 640, dur, (0.4, 0.8)), ""),
                 actores=[(cuerpo, None)], atmosfera=destello(0.45, "#ff8aa0", 0.4) + atm.polvo(3, 24, "#ffb0c0", 250, 1250, 0.6),
                 rotulos=[rotulo("ALUCARD", 300, 96, caja="#d6dbee", color="#ffffff", t=0.6)], vineta=0.6, t_foto=1.4)


def S002():
    """Plano de familia: Drácula a un lado, Lisa al otro y el hijo en medio."""
    uid, dur = "S002", DUR["S002"]
    fondo, medio = salon(uid, 920, 9, (512,), 620)
    fondo += (atm.brillo(uid + "r", 140, 700, 520, 700, "#d81e40", 0.55)
              + atm.brillo(uid + "c", 890, 700, 520, 700, "#ffb457", 0.6))
    medio += candelabro(uid + "i", 100, 1090, 0.9) + candelabro(uid + "d", 930, 1090, 0.9)
    q = POSES["de_pie"]
    dra = Actor(DRACULA, q, Vista(giro=20), "neutral", (0.5, 0.2), fase=0.3, claves=[(1.6, {}), (2.3, {"mirada": (0.8, 0.5), "pose": q.con(cabeza_baja=10, cabeza_giro=10)})])
    lisa = Actor(LISA, q.con(brazo_a=((10, 14), (-18, 58)), brazo_b=((10, 14), (-18, 58))), Vista(giro=-20), "feliz", (-0.5, 0.2), fase=1.1, luz=1)
    alu = Actor(ALUCARD, q, Vista(giro=0), "neutral", parpadeos=(0.7,), claves=[
        (0.4, {}), (1.0, {"mirada": (-0.9, -0.3), "pose": q.con(cabeza_giro=-18)}),
        (1.9, {"mirada": (0.9, -0.3), "expresion": MELANCOLIA, "pose": q.con(cabeza_giro=18)}),
        (2.9, {"mirada": (0, 0), "pose": q.con(cabeza_giro=0, cabeza_baja=4)})])
    actores = [(dra, Encuadre(268, 1105, 0.93)), (lisa, Encuadre(756, 1100, 0.9)), (alu, Encuadre(512, 1225, 0.96))]
    cuerpos = []
    for i, ((a, e), de) in enumerate(zip(actores, ("-150 0", "150 0", "0 90"))):
        g = Plano(uid, dur)._actor(i, a, e)
        t0 = 0.1 * i
        cuerpos.append((aparece(anim("translate", [0, t0 + 0.55], [de, "0 0"], dur, g), t0 * 0.5, 0.3), None))
    return Plano(uid, dur, esc.Capas(fondo, medio + sombra(268, 1110, 150) + sombra(756, 1105, 130) + sombra(512, 1205, 130), ""),
                 actores=cuerpos, atmosfera=atm.polvo(5, 20, "#ffd9a0", 250, 1200, 0.6), vineta=0.6, t_foto=2.4)


def S003():
    """Picado: Lisa, asustada, rodeada de antorchas y dedos que la señalan."""
    uid, dur = "S003", DUR["S003"]
    fondo = cielo(uid, [(0, "#140c2a"), (0.6, "#4a1a3a"), (1, "#b4482a")])
    rnd = random.Random(8)
    for i, x in enumerate(range(-100, 1100, 190)):
        h = rnd.randint(250, 420)
        fondo += r(x, 760 - h, 170, h + 100, "#241436", 6) + p_(f"M {x - 14} {766 - h} L {x + 85} {660 - h} L {x + 184} {766 - h} Z", "#1a0e28", 6)
        fondo += r(x + 66, 800 - h, 34, 52, "#ffb457", 5)
    medio = r(X0, 760, X1 - X0, 900, "#4a2a3e", 6)
    for i in range(90):
        y = 780 + rnd.random() ** 1.2 * 760
        k = 0.4 + (y - 760) / 500
        medio += f'<ellipse cx="{f(rnd.uniform(X0, X1))}" cy="{f(y)}" rx="{f(44 * k)}" ry="{f(14 * k)}" fill="#371e32"/>'
    medio += atm.brillo(uid + "c", 512, 900, 420, 460, "#ffd29a", 0.55)
    q = POSES["de_pie"].con(brazo_a=((14, 28), (-48, 100)), brazo_b=((14, 28), (-48, 100)), mano_a="puno", mano_b="puno")
    lisa = Actor(LISA, q, Vista(giro=-6, picado=18), "miedo", (-0.7, 0), luz=1, parpadeos=(1.5,), claves=[
        (0.35, {}), (0.75, {"mirada": (0.9, 0), "pose": q.con(cabeza_giro=26, torso=-6)}),
        (1.4, {}), (1.8, {"mirada": (-0.9, -0.2), "pose": q.con(cabeza_giro=-24, cabeza_baja=10, torso=-4)})])
    enc = Encuadre(512, 1190, 0.98)
    turba = ""
    for i, (x, y, s, lado) in enumerate(((112, 1215, 0.96, 1), (915, 1225, 0.96, -1), (215, 900, 0.62, 1), (810, 905, 0.62, -1))):
        pose = POSES["senalar"].con(brazo_b=((34, 58), (48, 50)))
        if lado < 0:
            pose = pose.espejo()
        g = figura(ALDEANO if i % 2 == 0 else ALDEANA, pose, x, y + 160 * s, s, f"{uid}t{i}", 24 * lado, "furia", respira=False)
        g = silueta(g, f"{uid}t{i}", "#1a0a18", 1, 0.72)
        xa, ya = x - lado * 66 * s, y - 800 * s
        g += p_(f"M {f(xa)} {f(ya + 500 * s)} L {f(xa)} {f(ya)}", borde=20 * s) + p_(f"M {f(xa)} {f(ya + 500 * s)} L {f(xa)} {f(ya)}", borde=10 * s, color="#7a4a28")
        g += antorcha_mano(f"{uid}an{i}", xa, ya, s)
        turba += anim("translate", [0, 0.3 + 0.1 * i, 2.4], [f"{-lado * 90} 30", "0 0", f"{lado * 30} 0"], dur, g, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio + sombra(512, 1195, 150), ""), actores=[(lisa, enc)],
                 delante=turba, atmosfera=atm.polvo(7, 40, "#ffb050", 200, 1300, 0.9), vineta=0.7, t_foto=1.2)


def S004():
    """General: Drácula de espaldas ante las llamas lejanas; el cielo se enrojece y estallan murciélagos."""
    uid, dur = "S004", DUR["S004"]
    fondo = cielo(uid, [(0, "#0c0a24"), (0.6, "#32163e"), (1, "#7a2030")]) + estrellas(9, 560, 40)
    fondo += aparece(cielo(uid + "r", [(0, "#2a0618"), (0.6, "#8a1030"), (1, "#e2502a")]), 0.9, 1.1, 0.8)
    fondo += luna(uid, 790, 560, 150, "#ff4a5a", "#ffd9c0")
    pueblo = ""
    rnd = random.Random(12)
    for x in range(-60, 1100, 96):
        h = rnd.randint(70, 150)
        pueblo += p_(f"M {x} 960 v {-h} l 46 -52 l 46 52 v {h} Z", "#1c0c24", 4, "#4a1a34")
    fondo += pueblo + llamas(uid + "a", 250, 960, 330, 1.1, 8) + llamas(uid + "b", 600, 950, 150, 0.6, 5, 9)
    fondo += atm.humo(uid, 250, 820, "#3a2438", 7, 460, 3.4, 1.4)
    medio = p_(f"M {X0} 1010 C 160 970 330 1090 512 1090 C 720 1090 860 990 {X1} 1020 L {X1} 1700 L {X0} 1700 Z", "#140a20", 7, "#8a2a40")
    q = POSES["de_pie"]
    puno = POSES["decidido"].con(brazo_b=((70, 20), (150, 20)), cabeza_baja=-8, cabeza_giro=42)
    dra = Actor(DRACULA, q, Vista(giro=178, picado=-6), "furia", (0.6, 0), luz=1, borde="#ff6a3a", parpadeos=(), claves=[
        (0.8, {}), (1.6, {"pose": puno})])
    enc = Encuadre(520, 1225, 1.02)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(dra, enc)],
                 delante=aparece(bandada(14, 8, 90, 460, 300, 800, dur, (0.4, 0.9), (-60, -200))
                 + bandada(16, 8, 720, 640, 920, 860, dur, (0.4, 0.9), (110, -260)), 1.1, 0.2),
                 atmosfera=atm.polvo(15, 34, "#ff8a40", 300, 1300, 0.85),
                 rotulos=[rotulo("VENGANZA", 320, 96, caja=ROJO, t=1.5)], vineta=0.6, t_foto=2.2)


def S005():
    """Americano: Alucard se planta con la espada entre los humanos y la sombra de su padre."""
    uid, dur = "S005", DUR["S005"]
    fondo = (cielo(uid, [(0, "#120c30"), (0.6, "#3a1c52"), (1, "#8a2a40")])
             + atm.brillo(uid + "h", 140, 900, 520, 620, "#ffc060", 0.75)
             + atm.brillo(uid + "d", 900, 660, 480, 620, "#c0142e", 0.7))
    dra = figura(DRACULA, POSES["manos_arriba"].con(brazo_a=((96, 30), (140, 40)), brazo_b=((96, 30), (140, 40))),
                 850, 1180, 1.12, uid + "d", -24, "furia", respira=False)
    ojos = "".join(atm.brillo(uid + f"o{x}", x, 505, 34, 26, "#ff3050", 1) for x in (805, 852))
    medio = anim("translate", [0, 1.8, 2.4, dur], ["0 0", "-30 0", "150 30", "170 40"], dur,
                 silueta(dra, uid + "d", "#220a20", 0.96, 0.82) + ojos, SUAVE)
    medio += r(X0, 1100, X1 - X0, 600, "#241438", 6)
    q = POSES["de_pie"]
    gente = (figura(ALDEANA, q, 100, 1100, 0.62, uid + "g1", 36, "miedo", mirada=(0.8, -0.3), fase=0.3)
             + figura(ALDEANO, q, 215, 1130, 0.7, uid + "g2", 30, "sorpresa", mirada=(0.8, -0.3), fase=0.9)
             + figura(NINO, q, 115, 1215, 0.5, uid + "g3", 36, "miedo", mirada=(0.9, -0.4), fase=1.4))
    medio += gente
    guardia = Pose(brazo_a=((24, 40), (-20, 80)), brazo_b=((34, 62), (18, 96)), mano_a="puno", mano_b="sujeta",
                   pierna_a=((16, -16), (12, -20)), pierna_b=((16, 24), (10, 6)), torso=6, cabeza_baja=6)
    alza = guardia.con(brazo_b=((76, 30), (156, 20)), torso=-4)
    tajo = guardia.con(brazo_b=((40, 80), (60, 92)), torso=20)
    alu = Actor(ALUCARD, guardia, Vista(giro=34), "determinacion", (0.8, -0.1), luz=1, borde="#ff5a7a", parpadeos=(3.6,), claves=[
        (0.5, {}), (1.3, {"pose": alza}), (1.9, {}), (2.2, {"pose": tajo, "expresion": "furia"}), (3.0, {})])
    enc = Encuadre(465, 1330, 1.12)
    # la espada sigue la mano: una posición por cada estado del gesto
    ts, pos, ang = [], [], []
    for t, p, a in ((0.0, guardia, 40), (0.5, guardia, 40), (1.3, alza, -10), (1.9, alza, -10), (2.2, tajo, 108), (3.0, tajo, 108)):
        x, y = enc.punto(rig.Esqueleto(ALUCARD, p, alu.vista).marca("mano_b"))
        ts.append(t)
        pos.append(f"{f(x)} {f(y)}")
        ang.append(str(a))
    arma = anim("translate", ts, pos, dur, anim("rotate", ts, ang, dur, espada(0, 0, 0, 330), SUAVE), SUAVE)
    estela = (f'<g opacity="0"><animate attributeName="opacity" begin="2s" dur="0.6s" values="0;1;0" fill="freeze"/>'
              + p_("M 520 330 C 860 360 980 620 900 920 C 900 640 760 450 520 330 Z", "#f4f2ff") + "</g>")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(alu, enc)], delante=arma + estela,
                 atmosfera=destello(2.15, "#ffffff", 0.7) + atm.polvo(17, 26, "#ffd090", 250, 1250, 0.7), vineta=0.6, t_foto=1.5)


def S006():
    """Picado cenital: Alucard duerme en su ataúd mientras la tapa se cierra; pasan los siglos."""
    uid, dur = "S006", DUR["S006"]
    fondo = esc.ladrillos(uid, X0, -100, X1 - X0, H + 300, "#2c2448", "#16102e", 1.6)
    fondo += atm.brillo(uid + "c", 512, 800, 560, 720, "#7a5ad8", 0.5)
    caja = "M 376 250 L 648 250 L 780 520 L 668 1390 L 356 1390 L 244 520 Z"
    medio = p_("M 362 228 L 662 228 L 808 520 L 690 1420 L 334 1420 L 216 520 Z", "#3a2038", 10) + p_(caja, "#8e1630", 9)
    medio += p_("M 390 276 L 634 276 L 750 526 L 648 1366 L 376 1366 L 274 526 Z", "none", 8, "#5e0c20")
    dormido = Pose(brazo_a=((8, 22), (-92, 30)), brazo_b=((8, 30), (-88, 46)), mano_a="relajada", mano_b="relajada")
    cerrados = replace(cara.EXPRESIONES["neutral"], parpado=1.0, parpado_inf=0.4)
    alu = Actor(ALUCARD.con(accesorios=("gotico",)), dormido, Vista(giro=0, picado=6), cerrados, parpadeos=(), luz=-1)
    enc = Encuadre(512, 1275, 1.03)
    arana = ""
    for x, y, k in ((-20, 200, 1), (1044, 200, -1)):
        hilos = "".join(f"M {x} {y} l {k * 300 * math.cos(a):.0f} {300 * math.sin(a):.0f} " for a in (0, 0.4, 0.8, 1.2, 1.57))
        aros = "".join(f"M {x + k * d} {y} Q {x + k * d * 0.6} {y + d * 0.6} {x} {y + d} " for d in (90, 170, 250))
        arana += p_(hilos + aros, borde=3, color="#b8b0d8", op=0.55)
    velas = "".join(vela(f"{uid}{i}", x, y, 1.15, i * 0.17) for i, (x, y) in enumerate(
        ((150, 560), (178, 820), (135, 1080), (880, 620), (850, 900), (895, 1150))))
    tapa = (p_("M 362 228 L 662 228 L 808 520 L 690 1420 L 334 1420 L 216 520 Z", "#2e1a3a", 11)
            + p_("M 512 360 V 760 M 420 480 H 604", borde=40, color=ORO)
            + p_("M 390 276 L 634 276 L 750 526 L 648 1366 L 376 1366 L 274 526 Z", "none", 9, "#5a3a6a"))
    tapa = anim("translate", [0, 1.0, dur - 0.4], ["760 -60", "600 -40", "46 0"], dur, tapa, "0.45 0 0.55 1")
    zetas = ""
    for i in range(3):
        zetas += (f'<g opacity="0"><animate attributeName="opacity" begin="{f(0.2 + i * 0.6)}s" dur="1.8s" repeatCount="indefinite" values="0;1;0"/>'
                  f'<g><animateTransform attributeName="transform" type="translate" begin="{f(0.2 + i * 0.6)}s" dur="1.8s" repeatCount="indefinite" values="0 0;70 -150"/>'
                  f'<text x="600" y="520" font-family="Arial Black, Arial" font-size="{56 + i * 8}" fill="{PLATA}" stroke="{TINTA}" stroke-width="10" paint-order="stroke">Z</text></g></g>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(alu, enc)], delante=tapa + zetas,
                 detras=velas + arana,
                 atmosfera=atm.polvo(19, 36, "#c8c0f0", 200, 1350, 0.6), vineta=0.7, foco=(512, 700), t_foto=1.7)


def S007():
    """Primerísimo: los ojos de Alucard se abren de golpe en la oscuridad."""
    uid, dur = "S007", DUR["S007"]
    fondo = cielo(uid, [(0, "#0a0820"), (1, "#2a1240")]) + atm.brillo(uid + "a", 820, 500, 520, 620, "#b02a5a", 0.6)
    base = POSES["de_pie"].con(cabeza_ladeo=6)
    cerrados = replace(cara.EXPRESIONES["neutral"], parpado=1.0, parpado_inf=0.4)
    alerta = replace(cara.EXPRESIONES["sorpresa"], boca_abajo=2, boca_arriba=0, boca_ancho=20, pupila=0.8)
    alu = Actor(ALUCARD, base, Vista(giro=-8), cerrados, parpadeos=(), luz=1, borde="#c23a6a", claves=[
        (0.45, {}), (0.75, {"expresion": alerta, "pose": base.con(cabeza_ladeo=0, cabeza_baja=-2)}),
        (1.5, {}), (2.1, {"expresion": "determinacion", "mirada": (0.7, -0.1), "pose": base.con(cabeza_ladeo=-2, cabeza_baja=6)})])
    enc = encuadrar("primerisimo", alu.esqueleto(), x=512, ajuste=0.92, dy=150)
    cuerpo = zoom(Plano(uid, dur)._actor(0, alu, enc), 512, 700, [0, 0.75, dur], [1.0, 1.08, 1.16], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, atm.niebla(uid, 3, 400, "#6a4aa0", 0.4, 5), ""), actores=[(cuerpo, None)],
                 atmosfera=destello(0.6, "#d8c8ff", 0.45) + atm.polvo(21, 26, "#d8d0ff", 200, 1300, 0.7), vineta=0.75, t_foto=1.2)


def S008():
    """Gran general: el castillo emerge de la niebla bajo una luna enorme y salen murciélagos."""
    uid, dur = "S008", DUR["S008"]
    fondo = cielo(uid, NOCHE_GRAD) + estrellas(23, 800, 80) + luna(uid, 512, 590, 330)
    montes = p_(f"M {X0} 1010 L 60 860 L 220 980 L 360 900 L 520 1020 L 700 890 L 840 990 L 1000 870 L {X1} 990 L {X1} 1700 L {X0} 1700 Z", "#251a50", 5, "#5a44a0")
    castle = en(512, 1090, castillo(), 1.02)
    castle = anim("translate", [0, 1.9], ["0 380", "0 0"], dur, castle, "0.16 0.7 0.3 1")
    tiembla = f'<g>{ciclo("translate", ["0 0", "5 1", "-5 0", "3 -1", "0 0"], 0.24)}{castle}</g>'
    frente = (p_(f"M {X0} 1180 C 200 1090 360 1230 540 1160 C 720 1100 860 1200 {X1} 1120 L {X1} 1700 L {X0} 1700 Z", "#0d0924", 6, "#3a2a70")
              + atm.niebla(uid, 5, 1110, "#8a6ad0", 0.65, 8, 130))
    arbol = p_("M 40 1560 C 70 1300 50 1180 90 1040 M 74 1200 L 180 1120 M 66 1300 L -20 1210 M 90 1040 L 60 950 M 90 1040 L 160 970",
               borde=34, color="#07051a")
    rayo = aparece(se_va(p_("M 870 -40 L 800 300 L 860 320 L 770 620 L 800 630 L 740 800", borde=12, color="#e8e0ff"), 0.85, 0.3), 0.55, 0.08)
    return Plano(uid, dur, esc.Capas(fondo + rayo + montes, tiembla, frente + arbol),
                 delante=aparece(bandada(25, 7, 130, 330, 460, 560, dur, (0.3, 0.7), (-60, -180))
                 + bandada(28, 7, 620, 330, 880, 640, dur, (0.3, 0.7), (200, -160)), 0.3, 0.2)
                 + bandada(26, 4, 120, 420, 900, 620, dur, (0.5, 0.8), (-180, -60)),
                 atmosfera=destello(0.55, "#e0d8ff", 0.55), vineta=0.55, foco=(512, 700), t_foto=2.2)


def S009():
    """Sobre el hombro: Alucard, de espaldas, avanza hacia el portón que se abre."""
    uid, dur = "S009", DUR["S009"]
    fondo = cielo(uid, NOCHE_GRAD) + luna(uid, 790, 420, 130)
    fondo += esc.ladrillos(uid, X0, 330, X1 - X0, 700, "#2e2556", "#171034", 1.5)
    for x in (90, 934):
        fondo += r(x - 90, 200, 180, 830, "#241c48", 8) + p_(f"M {x - 116} 208 L {x} -20 L {x + 116} 208 Z", "#181032", 8)
        fondo += p_(f"M {x - 18} 500 v -70 q 18 -40 36 0 v 70 Z", "#ffc85a", 6, extra=ciclo_attr("opacity", [1, 0.55, 1], 1.4))
    hueco = "M 292 1000 V 660 Q 292 470 512 390 Q 732 470 732 660 V 1000 Z"
    interior = p_(hueco, "#7a1438") + atm.brillo(uid + "in", 512, 820, 320, 420, "#ffb04a", 0.9, parpadeo=2.2)
    for i in range(6):
        interior += r(350 + i * 26, 940 - i * 34, 324 - i * 52, 34, mezcla("#8a3a4a", "#3a1230", i / 6), 5)
    hojas = ""
    for k in (-1, 1):
        x = 512 + k * 220
        hoja = (p_(f"M {x} 1000 V 660 Q {x} 470 512 390 V 1000 Z", "#4a2a2e", 9)
                + p_(f"M {x - k * 24} 700 H {512 + k * 14} M {x - k * 24} 860 H {512 + k * 14}", borde=26, color="#1a1020")
                + f'<circle cx="{512 + k * 46}" cy="790" r="28" fill="none" stroke="{ORO}" stroke-width="12"/>')
        hojas += (f'<g transform="translate({x} 0)"><g>'
                  + transforma("scale", [0, 0.2, 1.7], ["1 1", "1 1", "0.16 1"], dur, SUAVE)
                  + f'<g transform="translate({-x} 0)">{hoja}</g></g></g>')
    fondo += interior + hojas + p_(hueco, borde=38, color="#5a4a8a") + p_(hueco, borde=8)
    medio = r(X0, 1000, X1 - X0, 700, "#1d1638", 7)
    medio += p_("M 340 1000 L 684 1000 L 860 1650 L 164 1650 Z", "#3a2c58", 6)
    medio += p_("M 292 1000 L 732 1000 L 840 1200 L 184 1200 Z", "#ffb04a", op=0.18)
    a = POSES["caminar"]
    b = a.con(brazo_a=a.brazo_b, brazo_b=a.brazo_a, pierna_a=a.pierna_b, pierna_b=a.pierna_a)
    pasos = [(0.65 * k, {"pose": b if k % 2 else a}) for k in range(1, int(dur / 0.65) + 1)]
    alu = Actor(ALUCARD, a, Vista(giro=176), "determinacion", respira=False, parpadeos=(), luz=1, borde="#ffa050", claves=pasos)
    cuerpo = Plano(uid, dur)._actor(0, alu, Encuadre(350, 1330, 0.98))
    cuerpo = anim("translate", [0, dur], ["-60 70", "110 -90"], dur, cuerpo, "0.3 0.2 0.7 0.9")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cuerpo, None)],
                 atmosfera=atm.niebla(uid, 6, 1320, "#7a5ac0", 0.5, 6) + atm.polvo(27, 24, "#ffd09a", 400, 1100, 0.6),
                 delante=murcielago(190, 440, 0.9, 0.2, vuelo=(220, -90), dur=dur) + murcielago(720, 330, 0.55, 0.6, vuelo=(-150, -40), dur=dur),
                 vineta=0.65, foco=(512, 800), t_foto=1.2)


def S010():
    """Medio: Richter Belmont al pie de la escalera de caracol, restalla el látigo."""
    uid, dur = "S010", DUR["S010"]
    fondo, medio = salon(uid, 1050, 31, (140,), 560, False)
    medio += caracol(uid, 770, 1100, 1000, 240) + candelabro(uid + "c", 110, 1110, 0.95)
    q = POSES["de_pie"].con(brazo_a=((18, 0), (8, 6)), mano_a="puno", brazo_b=((36, 24), (60, 70)), mano_b="sujeta", cabeza_baja=4)
    carga = q.con(brazo_b=((70, -10), (168, 10)), torso=-6, cabeza_baja=0)
    golpe = q.con(brazo_b=((44, 58), (72, 74)), torso=8, cabeza_baja=8)
    ric = Actor(RICHTER, q, Vista(giro=-8), "determinacion", (-0.1, 0), luz=-1, borde="#8a6aff", claves=[
        (0.6, {}), (1.2, {"pose": carga}), (1.55, {"pose": golpe, "expresion": "desprecio"})])
    enc = encuadrar("medio", ric.esqueleto(), x=450, ajuste=0.84, dy=190)
    x, y = mano_px(ric, enc)
    antes = se_va(latigo(x, y, ((40, 90), (120, 180), (60, 260), (0, 340), (-90, 300), (-130, 380)), 15), 0.9, 0.1)
    crac = latigo(x, y, ((190, -60), (250, 170), (60, 260), (-160, 350), (-360, 150), (-500, 250)), 15, 1.45, dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(ric, enc)],
                 delante=antes + crac + chispas(33, x - 480, y + 240, 14, 1.75, radio=150),
                 atmosfera=destello(1.75, "#fff4d0", 0.4) + atm.polvo(35, 24, "#ffd9a0", 250, 1250, 0.6),
                 rotulos=[rotulo("RICHTER BELMONT", 310, 76, caja="#2f6ad0", t=0.3)], vineta=0.6, t_foto=2.3)


def S011():
    """Contrapicado: Richter, poseído, sentado en el trono de Drácula."""
    uid, dur = "S011", DUR["S011"]
    fondo, medio = salon(uid, 1020, 41, (110, 914), 640)
    retrato = figura(DRACULA, POSES["de_pie"], 835, 1170, 1.0, uid + "r", -10, "desprecio", respira=False)
    retrato = f'<g transform="translate(-20 0)">{retrato}</g>'
    medio += anim("rotate", [0, 0.3], ["0 835 250", "9 835 250"], dur,
                  cuadro(815, 560, 170, 230, retrato, uid)
                  + p_("M 760 480 L 910 660 M 780 460 L 925 610", borde=14, color="#f4eee0"), SUAVE)
    medio += trono(470, 1180, 1.02)
    medio += candelabro(uid + "i", 110, 1200, 1.0) + candelabro(uid + "d", 900, 1230, 0.9)
    q = Pose(pierna_a=((14, 82), (8, 0)), pierna_b=((14, 82), (8, 0)), brazo_a=((34, 14), (10, 74)),
             brazo_b=((34, 14), (10, 74)), mano_a="puno", mano_b="puno", cabeza_baja=10, cabeza_ladeo=-6)
    ric = Actor(RICHTER, q, Vista(giro=10, picado=-10), "desprecio", (0, 0.1), luz=1, borde="#c23a6a", parpadeos=(), claves=[
        (0.7, {}), (1.5, {"expresion": replace(cara.EXPRESIONES["furia"], comisura_a=-10, comisura_b=-10), "pose": q.con(cabeza_baja=14, cabeza_ladeo=2)})])
    enc = Encuadre(470, 1150, 1.04)
    brillo = ojos_brillan(uid, ric, enc, "#ff2a5a", 1.0, 1.1)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(ric, enc)], delante=brillo,
                 atmosfera=destello(1.0, "#ff3a5a", 0.3) + atm.niebla(uid, 7, 1280, "#8a2a6a", 0.45, 6) + atm.polvo(43, 22, "#ff90b0", 300, 1200, 0.6),
                 vineta=0.72, foco=(470, 600), t_foto=2.2)


def S012():
    """Primer plano: María, con un candil, descubre algo y abre los ojos."""
    uid, dur = "S012", DUR["S012"]
    fondo, medio = salon(uid, 1150, 51, (860,), 620, False)
    fondo += atm.brillo(uid + "a", 360, 800, 480, 560, "#7ad09a", 0.3)
    medio += caracol(uid, 120, 1150, 1100, 200)
    q = POSES["de_pie"].con(cabeza_ladeo=5)
    mar = Actor(MARIA, q, Vista(giro=14), "neutral", (-0.4, 0.2), luz=1, borde="#ffc870", parpadeos=(0.5,), claves=[
        (0.6, {"mirada": (-0.9, 0), "pose": q.con(cabeza_giro=-16)}), (1.2, {}),
        (1.55, {"expresion": "sorpresa", "mirada": (0.9, -0.2), "pose": q.con(cabeza_giro=20, cabeza_baja=-4, cabeza_ladeo=-2)})])
    enc = encuadrar("primer", mar.esqueleto(), x=420, ajuste=0.74, dy=230)
    mx, my = 815, 820
    candil = (atm.brillo(uid + "c", mx, my, 260, 280, "#ffd070", 0.85, parpadeo=1.9)
              + p_(f"M {mx} {my - 92} m -34 0 a 34 34 0 1 1 68 0", borde=22) + p_(f"M {mx - 34} {my - 92} a 34 34 0 1 1 68 0", borde=10, color=ORO)
              + r(mx - 60, my - 62, 120, 150, "#ffe9a8", 8, 14) + vela(uid + "v", mx, my + 10, 1.05)
              + p_(f"M {mx - 74} {my - 62} h 148 l -34 -34 h -80 Z M {mx - 72} {my + 88} h 144 v 30 h -144 Z", "#b08a3a", 8)
              + p_(f"M {mx - 56} {my - 60} V {my + 88} M {mx + 56} {my - 60} V {my + 88}", borde=12, color="#b08a3a"))
    hx, hy = mx, my + 138
    brazo = f"M 560 1340 Q 760 1440 850 1260 Q 880 1110 {hx + 6} {hy + 30}"
    mano = (p_(brazo, borde=80) + p_(brazo, borde=64, color=MARIA.color)
            + f'<circle cx="{hx}" cy="{hy + 6}" r="50" fill="{MARIA.piel}" stroke="{TINTA}" stroke-width="9"/>'
            + p_(f"M {hx - 28} {hy - 8} q 24 -12 50 0 M {hx - 30} {hy + 14} q 26 -12 54 0 M {hx - 26} {hy + 34} q 22 -10 44 0", borde=6))
    luz = anim("translate", [0, 0.55], ["120 90", "0 0"], dur, candil + mano)
    cuerpo = zoom(Plano(uid, dur)._actor(0, mar, enc), 500, 850, [0, 1.5, 1.8, dur], [1.0, 1.02, 1.09, 1.11], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cuerpo, None)], delante=luz,
                 atmosfera=atm.polvo(53, 30, "#ffe0a0", 250, 1250, 0.8),
                 rotulos=[rotulo("MARÍA", 320, 92, caja="#2f8a5c", t=0.3)], vineta=0.68, t_foto=2.2)


def _hilos(puntos, t=0.0):
    """Hilos de magia entre pares de puntos, con energía que corre."""
    out = ""
    for x0, y0, x1, y1 in puntos:
        d = f"M {f(x0)} {f(y0)} Q {f((x0 + x1) / 2 + 30)} {f((y0 + y1) / 2 + 20)} {f(x1)} {f(y1)}"
        out += p_(d, borde=16, color=VIOLETA, op=0.45) + p_(d, borde=6, color="#efe0ff")
        out += (f'<path d="{d}" fill="none" stroke="#c99aff" stroke-width="13" stroke-linecap="round" stroke-dasharray="14 60">'
                f'<animate attributeName="stroke-dashoffset" dur="0.5s" repeatCount="indefinite" values="0;74"/></path>')
    return aparece(out, t, 0.35) if t else out


def orbe(uid, x, y, rad=62):
    return (atm.brillo(uid + "or", x, y, rad * 3.2, rad * 3.2, VIOLETA, 0.85, parpadeo=1.4)
            + f'<circle cx="{x}" cy="{y}" r="{rad}" fill="#7a3ae0" stroke="{TINTA}" stroke-width="8"/>'
            + f'<g transform="translate({x} {y})"><g>{ciclo("rotate", ["0", "180", "360"], 1.6, curvas="0.33 0.33 0.67 0.67")}'
            + p_(f"M {-rad * 0.7} 0 C {-rad * 0.3} {-rad * 0.8} {rad * 0.5} {-rad * 0.4} {rad * 0.3} {rad * 0.1} C {rad * 0.1} {rad * 0.6} {-rad * 0.3} {rad * 0.4} {-rad * 0.2} 0",
                 borde=10, color="#e8d0ff") + "</g></g>"
            + f'<circle cx="{x - rad * 0.36}" cy="{y - rad * 0.4}" r="{rad * 0.18}" fill="#ffffff"/>')


def S013():
    """General: Shaft, detrás y en alto, mueve a Richter como a una marioneta."""
    uid, dur = "S013", DUR["S013"]
    fondo = cielo(uid, [(0, "#0a0620"), (0.6, "#2a1050"), (1, "#4a1858")])
    fondo += atm.brillo(uid + "a", 512, 640, 620, 620, VIOLETA, 0.55)
    for i, x in enumerate((90, 934)):
        fondo += vitral(uid, x, 900, 170, 620, 60 + i)
    medio = suelo(uid, 1040, alfombra=False)
    medio += (f'<g transform="translate(512 1150)"><g>{ciclo("scale", ["1 1", "1.05 1.05", "1 1"], 1.6)}'
              f'<ellipse rx="300" ry="74" fill="none" stroke="{VIOLETA}" stroke-width="12"/>'
              f'<ellipse rx="236" ry="56" fill="none" stroke="#e0c8ff" stroke-width="6" stroke-dasharray="24 18"/></g></g>')
    qs = Pose(brazo_a=((64, 40), (96, 70)), brazo_b=((64, 40), (96, 70)), mano_a="abierta", mano_b="abierta", torso=8, cabeza_baja=12)
    sha = Actor(SHAFT, qs, Vista(giro=0, picado=-8), "desprecio", (0, 0.6), parpadeos=(), luz=1, borde="#b98aff", claves=[
        (0.6, {"pose": qs.con(brazo_a=((76, 40), (128, 60)), brazo_b=((54, 40), (78, 70)))}),
        (1.3, {"pose": qs.con(brazo_a=((54, 40), (78, 70)), brazo_b=((76, 40), (128, 60)))}), (2.0, {"pose": qs})])
    es = Encuadre(512, 1010, 0.88)
    qr = Pose(brazo_a=((58, 10), (70, 30)), brazo_b=((58, 10), (70, 30)), mano_a="abierta", mano_b="abierta", cabeza_baja=16, cabeza_ladeo=-12)
    qr2 = qr.con(brazo_a=((98, 10), (140, 30)), brazo_b=((34, 10), (30, 40)), cabeza_ladeo=10)
    qr3 = qr.con(brazo_b=((98, 10), (140, 30)), brazo_a=((34, 10), (30, 40)), cabeza_ladeo=-10)
    ric = Actor(RICHTER, qr, Vista(giro=0), "neutral", parpadeos=(), luz=-1, respira=False, claves=[
        (0.6, {"pose": qr2}), (1.3, {"pose": qr3}), (2.0, {"pose": qr})])
    er = Encuadre(512, 1225, 0.7)
    hilos = ""
    ts = (0.0, 0.6, 1.3, 2.0)
    for lado, k in (("a", 0), ("b", 1)):
        ds = []
        for ps, pr in ((qs, qr), (sha.claves[0][1]["pose"], qr2), (sha.claves[1][1]["pose"], qr3), (qs, qr)):
            x0, y0 = es.punto(rig.Esqueleto(SHAFT, ps, sha.vista).marca("mano_" + lado))
            x1, y1 = er.punto(rig.Esqueleto(RICHTER, pr, ric.vista).marca("mano_" + lado))
            ds.append(f"M {f(x0)} {f(y0)} Q {f((x0 + x1) / 2)} {f((y0 + y1) / 2 + 30)} {f(x1)} {f(y1)}")
        mueve = (f'<animate attributeName="d" dur="{f(dur)}s" fill="freeze" calcMode="spline" '
                 f'keyTimes="{";".join(f"{t / dur:.4f}" for t in ts)};1" keySplines="{";".join([SUAVE] * 4)}" values="{";".join(ds + [ds[-1]])}"/>')
        hilos += (f'<path d="{ds[0]}" fill="none" stroke="{VIOLETA}" stroke-width="18" stroke-linecap="round" opacity="0.5">{mueve}</path>'
                  f'<path d="{ds[0]}" fill="none" stroke="#f0e4ff" stroke-width="6" stroke-linecap="round">{mueve}</path>')
    cs = Plano(uid, dur)._actor(0, sha, es)
    cs = f'<g>{ciclo("translate", ["0 0", "0 -22", "0 0"], 2.4)}{cs}</g>'
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cs, None), (ric, er)],
                 delante=hilos + ojos_brillan(uid + "s", sha, es, "#ffe25a") + ojos_brillan(uid + "r", ric, er, "#ff2a5a")
                 + orbe(uid, 512, 285, 36),
                 atmosfera=atm.polvo(61, 34, "#c9a0ff", 200, 1300, 0.8), vineta=0.65, t_foto=1.0)


def S014():
    """Acción: el tajo de Alucard revienta el orbe y Richter vuelve en sí."""
    uid, dur = "S014", DUR["S014"]
    fondo, medio = salon(uid, 960, 71, (512,), 640, False)
    fondo += atm.brillo(uid + "a", 560, 520, 520, 520, VIOLETA, 0.55)
    carga = Pose(brazo_a=((30, 30), (20, 70)), brazo_b=((66, -20), (140, -20)), mano_a="puno", mano_b="sujeta",
                 pierna_a=((14, -30), (10, -40)), pierna_b=((14, 40), (8, 8)), torso=6)
    tajo = carga.con(brazo_b=((96, 40), (112, 40)), torso=18, brazo_a=((40, -30), (44, -20)))
    baja = POSES["de_pie"].con(brazo_b=((22, 12), (16, 22)), mano_b="sujeta", cabeza_baja=4)
    alu = Actor(ALUCARD, carga, Vista(giro=38), "furia", (0.7, -0.5), luz=1, borde="#c9a0ff", parpadeos=(), claves=[
        (0.55, {}), (0.85, {"pose": tajo}), (1.35, {}), (1.9, {"pose": baja, "expresion": "determinacion"})])
    ea = Encuadre(270, 1215, 0.92)
    ts, pos, ang = [0.0, 0.55, 0.85, 1.35, 1.9], [], []
    for p, a in ((carga, -40), (carga, -40), (tajo, 62), (tajo, 62), (baja, 152)):
        x, y = ea.punto(rig.Esqueleto(ALUCARD, p, alu.vista).marca("mano_b"))
        pos.append(f"{f(x)} {f(y)}")
        ang.append(str(a))
    arma = anim("translate", ts, pos, dur, anim("rotate", ts, ang, dur, espada(0, 0, 0, 330), SUAVE), SUAVE)
    poseido = Pose(brazo_a=((40, 0), (60, 20)), brazo_b=((40, 0), (60, 20)), mano_a="abierta", mano_b="abierta", cabeza_baja=-8)
    libre = POSES["de_rodillas"].con(brazo_a=((20, 30), (-30, 90)), brazo_b=((40, 30), (100, 90)), mano_b="abierta", cabeza_baja=14, torso=10)
    ric = Actor(RICHTER, poseido, Vista(giro=-24), "dolor", (-0.5, 0), luz=-1, parpadeos=(2.8,), claves=[
        (0.95, {}), (1.7, {"pose": libre}), (2.3, {}), (2.8, {"expresion": "sorpresa", "mirada": (-0.8, -0.3), "pose": libre.con(cabeza_baja=0, cabeza_giro=-14)})])
    er = Encuadre(770, 1200, 0.84)
    alu.pasos = ric.pasos = 2
    ox, oy = 650, 490
    onda = (f'<circle cx="{ox}" cy="{oy}" r="40" fill="none" stroke="#f4ecff" stroke-width="26" opacity="0">'
            f'<animate attributeName="opacity" begin="0.85s" dur="0.8s" values="0;1;0" keyTimes="0;0.1;1" fill="freeze"/>'
            f'<animate attributeName="r" begin="0.85s" dur="0.8s" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="40;520" fill="freeze"/></circle>')
    bola = se_va(orbe(uid, ox, oy, 74), 0.85, 0.08)
    trozos = chispas(73, ox, oy, 30, 0.85, "#c9a0ff", 430)
    estela = (f'<g opacity="0"><animate attributeName="opacity" begin="0.7s" dur="0.7s" values="0;1;0" fill="freeze"/>'
              + p_("M 250 270 C 620 250 860 420 860 760 C 760 480 560 360 250 270 Z", "#f4f2ff") + "</g>")
    return Plano(uid, dur, esc.Capas(fondo, medio + sombra(270, 1220, 150) + sombra(770, 1208, 140), ""),
                 actores=[(ric, er), (alu, ea)], delante=bola + arma + estela + onda + trozos
                 + se_va(ojos_brillan(uid + "r", Actor(RICHTER, poseido, ric.vista), er, "#ff2a5a"), 0.9, 0.3),
                 atmosfera=destello(0.82, "#e8d8ff", 0.85, 0.4) + atm.polvo(75, 26, "#c9a0ff", 250, 1250, 0.7), vineta=0.6, t_foto=1.75)


def S015():
    """Plano clave: la imagen se da la vuelta y aparece el castillo invertido, con la luna abajo."""
    uid, dur = "S015", DUR["S015"]
    mundo = (cielo(uid, [(0, "#9a2454"), (0.3, "#54307a"), (0.65, "#24215a"), (1, "#070618")], -700, H + 700)
             .replace('x1="0" y1="0" x2="0" y2="1"', 'x1="0" y1="1" x2="0" y2="0"'))
    mundo += estrellas(81, 1500, 90) + luna(uid, 512, 1200, 250, "#ff8ab0")
    montes = p_(f"M {X0 - 200} -700 L {X0 - 200} 330 L 40 440 L 190 330 L 330 420 L 500 340 L 700 440 L 860 330 L 1000 420 L {X1 + 200} 320 L {X1 + 200} -700 Z", "#160e34", 6, "#6a4ab0")
    castle = f'<g transform="translate(512 390) scale(1.24 -1.14)">{castillo("#3c2674", "#c9a6ff", "#ffc06a")}</g>'
    mundo += montes + castle
    mundo += p_(f"M {X0 - 100} 1420 C 200 1340 380 1460 560 1400 C 760 1340 900 1440 {X1 + 100} 1380 L {X1 + 100} 1900 L {X0 - 100} 1900 Z", "#2a1650", 0)
    giro = anim("rotate", [0, 0.15, 1.15], ["180 512 690", "180 512 690", "360 512 690"], dur, mundo, "0.6 0 0.25 1")
    bichos = (bandada(83, 9, 120, 620, 900, 900, dur, (0.45, 0.9), (150, 260))
              + f'<g transform="translate(0 0)">{murcielago(170, 540, 1.1, 0.3, vuelo=(70, 190), dur=dur)}{murcielago(860, 700, 0.8, 0.7, vuelo=(-90, 160), dur=dur)}</g>')
    return Plano(uid, dur, esc.Capas(giro, "", ""), delante=aparece(bichos, 0.8, 0.3),
                 atmosfera=atm.niebla(uid, 8, 1270, "#9a5ad0", 0.5, 6),
                 rotulos=[rotulo("DEL REVÉS", 300, 90, caja=ROJO, t=1.15)],
                 camara=0, vineta=0.5, t_foto=2.3)


def S016():
    """General contrapicado: en el salón invertido, Drácula abre los ojos en su trono."""
    uid, dur = "S016", DUR["S016"]
    fondo = cielo(uid, [(0, "#140822"), (1, "#3a0e30")])
    fondo += esc.ladrillos(uid, X0, -100, X1 - X0, 1150, "#3a1e44", "#1c0c28", 1.3)
    # el salón está del revés: vitrales, velas y escaleras cuelgan del techo
    for i, x in enumerate((130, 894)):
        fondo += f'<g transform="translate({x} 220) scale(1 -1)">{vitral(uid + str(i), 0, 0, 180, 500, 90 + i)}</g>'
    colgados = "".join(f'<g transform="translate({x} 0) scale(1 -1)">{candelabro(f"{uid}c{x}", 0, 0, s)}</g>'
                       for x, s in ((285, 0.8), (745, 0.8)))
    fondo += colgados
    medio = suelo(uid, 1030) + atm.brillo(uid + "t", 512, 760, 520, 640, "#d01a40", 0.7, parpadeo=2.6)
    medio += trono(512, 1150, 1.06, "#7a1028")
    medio += f'<g transform="translate(-10 0)">{candelabro(uid + "i", 110, 1210, 1.0)}{candelabro(uid + "d", 934, 1210, 1.0)}</g>'
    q = Pose(pierna_a=((16, 80), (8, 0)), pierna_b=((16, 80), (8, 0)), brazo_a=((32, 14), (10, 74)),
             brazo_b=((32, 14), (10, 74)), mano_a="puno", mano_b="puno", cabeza_baja=18)
    cerrados = replace(cara.EXPRESIONES["neutral"], parpado=1.0, parpado_inf=0.4, ceja_int=8)
    alza = q.con(cabeza_baja=2, torso=6)
    dra = Actor(DRACULA, q, Vista(giro=0, picado=-10), cerrados, parpadeos=(), luz=1, borde="#ff3a5a", claves=[
        (0.6, {}), (1.0, {"expresion": "furia", "pose": alza}), (1.8, {}),
        (2.4, {"expresion": replace(cara.EXPRESIONES["furia"], comisura_a=-12, comisura_b=-12)})])
    enc = Encuadre(512, 1135, 1.02)
    cuerpo = zoom(Plano(uid, dur)._actor(0, dra, enc) + ojos_brillan(uid, dra, enc, "#ff1a30", 0.85, 1.15),
                  512, 700, [0, 0.9, dur], [1.0, 1.0, 1.14], dur, "0.3 0 0.4 1")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cuerpo, None)],
                 delante=aparece(bandada(95, 8, 260, 420, 760, 640, dur, (0.4, 0.8), (240, -200)), 1.0, 0.2),
                 atmosfera=destello(0.85, "#ff1a40", 0.5) + atm.niebla(uid, 9, 1300, "#c01a50", 0.45, 6) + atm.polvo(97, 24, "#ff7a90", 250, 1250, 0.7),
                 vineta=0.68, foco=(512, 620), t_foto=2.5)


def S017():
    """Picado: Alucard asesta el golpe; Drácula cae de rodillas y empieza a deshacerse."""
    uid, dur = "S017", DUR["S017"]
    fondo = cielo(uid, [(0, "#22102e"), (1, "#3a1438")])
    medio = suelo(uid, 420, "#3a2450", "#20123a", False)
    medio += f'<g transform="translate(512 940)"><ellipse rx="420" ry="190" fill="none" stroke="{ROJO}" stroke-width="16"/><ellipse rx="350" ry="156" fill="none" stroke="{ORO}" stroke-width="6" stroke-dasharray="28 22"/></g>'
    medio += atm.brillo(uid + "l", 660, 860, 420, 420, "#ffd0e0", 0.45)
    fondo += "".join(vitral(uid, x, 420, 160, 340, 100 + i) for i, x in enumerate((170, 512, 854)))
    carga = Pose(brazo_a=((30, 30), (20, 70)), brazo_b=((66, -20), (140, -20)), mano_a="puno", mano_b="sujeta",
                 pierna_a=((14, -30), (10, -40)), pierna_b=((14, 40), (8, 8)), torso=4)
    tajo = carga.con(brazo_b=((60, 60), (70, 84)), torso=22, brazo_a=((40, -30), (44, -20)))
    baja = POSES["de_pie"].con(brazo_b=((14, 16), (8, 24)), mano_b="sujeta", cabeza_baja=16)
    alu = Actor(ALUCARD, carga, Vista(giro=50, picado=16), "furia", (0.6, 0.3), luz=1, borde="#ff8aa0", parpadeos=(2.6,), claves=[
        (0.35, {}), (0.7, {"pose": tajo}), (1.6, {}), (2.4, {"pose": baja, "expresion": "tristeza"})])
    ea = Encuadre(270, 1190, 0.9)
    ts, pos, ang = [0.0, 0.35, 0.7, 1.6, 2.4], [], []
    for p, a in ((carga, -20), (carga, -20), (tajo, 100), (tajo, 100), (baja, 160)):
        x, y = ea.punto(rig.Esqueleto(ALUCARD, p, alu.vista).marca("mano_b"))
        pos.append(f"{f(x)} {f(y)}")
        ang.append(str(a))
    arma = anim("translate", ts, pos, dur, anim("rotate", ts, ang, dur, espada(0, 0, 0, 300), SUAVE), SUAVE)
    reta = Pose(brazo_a=((80, 20), (130, 40)), brazo_b=((80, 20), (130, 40)), mano_a="abierta", mano_b="abierta", torso=-4)
    cae = POSES["de_rodillas"].con(brazo_a=((18, 24), (-50, 90)), brazo_b=((24, 20), (16, 30)), torso=16, cabeza_baja=10)
    dra = Actor(DRACULA, reta, Vista(giro=-30, picado=16), "furia", (-0.6, 0), luz=-1, parpadeos=(), claves=[
        (0.65, {}), (1.3, {"pose": cae, "expresion": "dolor"}), (2.4, {}),
        (3.0, {"expresion": "tristeza", "mirada": (-0.9, -0.5), "pose": cae.con(cabeza_baja=-6, cabeza_giro=-10)})])
    ed = Encuadre(720, 1170, 0.95)
    alu.pasos = dra.pasos = 2
    estela = (f'<g opacity="0"><animate attributeName="opacity" begin="0.5s" dur="0.6s" values="0;1;0" fill="freeze"/>'
              + p_("M 300 360 C 660 340 880 560 830 900 C 780 600 580 440 300 360 Z", "#f4f2ff") + "</g>")
    return Plano(uid, dur, esc.Capas(fondo, medio + sombra(270, 1195, 150) + sombra(720, 1180, 170), ""),
                 actores=[(dra, ed), (alu, ea)], delante=arma + estela + cenizas(105, 640, 620, 860, 1080, 60, 1.7, dur),
                 atmosfera=destello(0.66, "#ffffff", 0.75), vineta=0.65, t_foto=2.0)


def S018():
    """Recuerdo cálido: Lisa sonríe y le habla."""
    uid, dur = "S018", DUR["S018"]
    fondo = cielo(uid, [(0, "#f7b870"), (0.5, "#fbe0a4"), (1, "#d98a62")])
    fondo += atm.brillo(uid + "s", 512, 620, 700, 700, "#fff8d8", 0.95)
    rayos = "".join(p_(f"M 0 0 L {f(1100 * math.cos(a - 0.08))} {f(1100 * math.sin(a - 0.08))} L {f(1100 * math.cos(a + 0.08))} {f(1100 * math.sin(a + 0.08))} Z", "#fff8dc", op=0.25)
                    for a in (i * math.tau / 12 for i in range(12)))
    fondo += f'<g transform="translate(512 700)"><g>{ciclo("rotate", ["0", "15", "30"], 8, curvas="0.33 0.33 0.67 0.67")}{rayos}</g></g>'
    medio = ""
    rnd = random.Random(111)
    for i in range(46):
        x = rnd.choice((rnd.uniform(-20, 250), rnd.uniform(780, 1040)))
        y = rnd.uniform(960, 1450)
        flor = "".join(f'<circle cx="{f(x + 15 * math.cos(a))}" cy="{f(y + 15 * math.sin(a))}" r="13" fill="{rnd.choice(("#fff2e0", "#ff9ab0", "#ffd25a"))}"/>'
                       for a in (0, 1.26, 2.51, 3.77, 5.03))
        medio += p_(f"M {f(x)} {f(y)} q 8 60 -4 140", borde=8, color="#6a8a44") + flor + f'<circle cx="{f(x)}" cy="{f(y)}" r="8" fill="#d9822a"/>'
    q = POSES["de_pie"].con(cabeza_ladeo=2, brazo_b=((10, 20), (-20, 40)))
    habla = replace(cara.EXPRESIONES["feliz"], boca_abajo=22, parpado=0.14, parpado_inf=0.2)
    dulce = replace(cara.EXPRESIONES["feliz"], boca_abajo=4, boca_arriba=2, parpado=0.2, parpado_inf=0.34, ceja_int=-8)
    claves = [(0.55 + 0.34 * k, {"expresion": habla if k % 2 == 0 else dulce}) for k in range(7)]
    claves[3] = (claves[3][0], {"expresion": dulce, "pose": q.con(cabeza_ladeo=9)})
    claves.append((3.6, {"expresion": replace(dulce, parpado=0.85), "pose": q.con(cabeza_ladeo=10, cabeza_baja=8)}))
    lisa = Actor(LISA, q, Vista(giro=-8), dulce, (0, 0.1), luz=1, borde="#fff0c0", claves=claves)
    enc = encuadrar("primer", lisa.esqueleto(), x=512, ajuste=0.82, dy=260)
    cuerpo = zoom(Plano(uid, dur)._actor(0, lisa, enc), 512, 900, [0, dur], [1.0, 1.09], dur, "0.3 0.1 0.6 1")
    velo = f'<rect width="{W}" height="{H}" fill="#fff4d8" opacity="0.8"><animate attributeName="opacity" dur="0.7s" fill="freeze" values="0.8;0"/></rect>'
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cuerpo, None)],
                 atmosfera=velo + atm.polvo(113, 46, "#fff6c8", 200, 1350, 0.95),
                 rotulos=[rotulo("«NO LOS ODIES»", 310, 84, caja="#e0803a", t=1.4)], vineta=0.45, t_foto=2.7)


def S019():
    """Sobre el hombro de Alucard: Drácula, con lágrimas, le tiende la mano y empieza a desvanecerse."""
    uid, dur = "S019", DUR["S019"]
    fondo, medio = salon(uid, 1000, 121, (200, 824), 640)
    fondo += atm.brillo(uid + "a", 620, 640, 460, 520, "#ffc8a0", 0.45)
    q = POSES["de_pie"].con(cabeza_baja=12)
    tiende = q.con(brazo_a=((58, 40), (66, 66)), mano_a="abierta", cabeza_baja=8, cabeza_ladeo=-6)
    pena = replace(cara.EXPRESIONES["tristeza"], lagrima=1, parpado=0.34, ceja_int=-18)
    dra = Actor(DRACULA, q, Vista(giro=-16), "tristeza", (-0.5, 0.4), luz=-1, borde="#ffb0a0", claves=[
        (0.2, {}), (1.1, {"pose": tiende, "expresion": pena, "mirada": (-0.7, 0.1)}), (1.8, {}),
        (2.4, {"expresion": replace(pena, parpado=0.92, comisura_a=-3, comisura_b=-3)})])
    ed = encuadrar("medio", dra.esqueleto(), x=600, ajuste=0.88, dy=130)
    cuerpo = Plano(uid, dur)._actor(0, dra, ed)
    cuerpo = (f'<g><animate attributeName="opacity" begin="1.9s" dur="{f(dur - 1.9)}s" fill="freeze" values="1;0.6"/>{cuerpo}</g>')
    alu = Actor(ALUCARD, POSES["de_pie"], Vista(giro=158), MELANCOLIA, parpadeos=(), luz=1, borde="#8a7aff", penumbra=0.1)
    ea = Encuadre(200, 1760, 1.5)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cuerpo, None), (alu, ea)],
                 delante=cenizas(123, 520, 560, 850, 1100, 55, 0.9, dur),
                 atmosfera=atm.polvo(125, 24, "#ffd0b0", 250, 1200, 0.7), vineta=0.68, t_foto=1.9)


def S020():
    """Gran general al amanecer: Alucard de espaldas en la colina mientras el castillo se derrumba."""
    uid, dur = "S020", DUR["S020"]
    fondo = cielo(uid, [(0, "#2a2a6a"), (0.3, "#7a4a9a"), (0.52, "#f0788a"), (0.68, "#ffc878"), (1, "#ffe0a0")])
    fondo += anim("translate", [0, dur], ["0 110", "0 -20"], dur,
                  atm.brillo(uid + "s", 700, 920, 600, 480, "#fff0b0", 0.95)
                  + f'<circle cx="700" cy="930" r="120" fill="#fff4c0"/>', "0.3 0.2 0.6 1")
    for x, y, s in ((150, 560, 1.0), (760, 430, 0.8), (430, 700, 0.7)):
        fondo += en(x, y, f'<g>{ciclo("translate", ["0 0", "40 0", "0 0"], 9)}'
                    + p_("M -130 20 C -130 -20 -80 -26 -58 -12 C -50 -58 30 -62 46 -18 C 74 -40 130 -20 130 20 Z", "#ffb0a0", op=0.75) + "</g>", s)
    fondo += p_(f"M {X0} 1010 C 100 930 220 990 330 960 C 460 920 600 1020 760 950 C 900 900 1000 960 {X1} 940 L {X1} 1700 L {X0} 1700 Z", "#8a5a8a", 5)
    castle = castillo("#3a2450", "#c97a9a", "#ffd27a")
    partes = ""
    for i, (x0, x1, dx, dy, ang, t) in enumerate(((-460, -110, -70, 260, -16, 0.5), (-110, 100, 0, 330, 4, 0.9), (100, 460, 90, 240, 19, 0.25))):
        cid = f"{uid}p{i}"
        trozo = f'<clipPath id="{cid}"><rect x="{x0}" y="-900" width="{x1 - x0}" height="1130"/></clipPath><g clip-path="url(#{cid})">{castle}</g>'
        trozo = anim("rotate", [0, t, dur], ["0", "0", str(ang)], dur, trozo, "0.4 0 0.7 0.6")
        partes += anim("translate", [0, t, dur], ["0 0", "0 0", f"{dx} {dy}"], dur, trozo, "0.55 0 0.85 0.6")
    fondo += en(330, 975, partes, 0.8)
    rnd = random.Random(131)
    polvo_ = ""
    for i in range(14):
        x, y = 310 + rnd.uniform(-240, 240), rnd.uniform(930, 1010)
        polvo_ += (f'<circle cx="{f(x)}" cy="{f(y)}" r="20" fill="#d8a0a8" opacity="0.85">'
                   f'<animate attributeName="r" begin="{f(rnd.uniform(0, 1.6))}s" dur="2.4s" fill="freeze" values="20;{rnd.randint(56, 110)}"/></circle>')
    for i in range(30):
        x, y, t = 310 + rnd.uniform(-190, 190), rnd.uniform(560, 860), rnd.uniform(0.2, 2.6)
        polvo_ += (f'<rect x="{f(x)}" y="{f(y)}" width="{rnd.randint(10, 24)}" height="{rnd.randint(10, 24)}" fill="#3a2450" stroke="{TINTA}" stroke-width="3" opacity="0">'
                   f'<set attributeName="opacity" to="1" begin="{f(t)}s"/><animate attributeName="y" begin="{f(t)}s" dur="0.9s" fill="freeze" '
                   f'calcMode="spline" keyTimes="0;1" keySplines="{ARRANCA}" values="{f(y)};{f(y + rnd.uniform(200, 380))}"/></rect>')
    fondo += polvo_
    medio = p_(f"M {X0} 1190 C 180 1150 420 1110 660 1100 C 830 1092 980 1140 {X1} 1180 L {X1} 1700 L {X0} 1700 Z", "#3a2448", 8)
    hierba = ""
    for i in range(70):
        x = rnd.uniform(X0, X1)
        y = 1130 + rnd.random() * 300
        hierba += f"M {f(x)} {f(y + 40)} q 6 -30 {rnd.randint(8, 24)} -46 M {f(x + 12)} {f(y + 40)} q -8 -24 -14 -36 "
    medio += p_(hierba, borde=7, color="#6a3a5a")
    q = POSES["de_pie"]
    alu = Actor(ALUCARD, q, Vista(giro=188), "tristeza", parpadeos=(), luz=1, borde="#ffc070", claves=[
        (1.6, {}), (2.6, {"pose": q.con(cabeza_baja=14)})])
    ea = Encuadre(690, 1185, 0.82)
    fantasma = silueta(figura(DRACULA, q, 370, 1000, 0.95, uid + "d", 0, "tristeza", respira=False), uid + "d", "#fff0d0", 1, 0.7)
    fantasma = (f'<g opacity="0"><animate attributeName="opacity" dur="2.6s" fill="freeze" values="0.5;0.3;0" keyTimes="0;0.5;1"/>'
                f'{anim("translate", [0, 2.6], ["0 0", "0 -120"], dur, fantasma, SUAVE)}</g>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(alu, ea)],
                 delante=cenizas(133, 260, 380, 480, 760, 30, 0.1, 2.8, "#ffe0b0")
                 + bandada(135, 6, 120, 560, 520, 800, dur, (0.3, 0.55), (-240, -200)),
                 atmosfera=atm.polvo(137, 30, "#fff0c0", 250, 1300, 0.85),
                 rotulos=[rotulo("¿Y TÚ?", 310, 100, t=2.0)], vineta=0.45, foco=(512, 800), t_foto=2.6)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

HOJAS = ("alucard", "dracula", "lisa", "richter", "maria", "shaft")


def hoja_personaje(nombre):
    suelo_y = 1300
    p, s, expr = {"alucard": (ALUCARD, 1.18, MELANCOLIA), "dracula": (DRACULA, 1.15, "desprecio"),
                  "lisa": (LISA, 1.24, "feliz"), "richter": (RICHTER, 1.22, "determinacion"),
                  "maria": (MARIA, 1.24, "feliz"), "shaft": (SHAFT, 1.2, "desprecio")}[nombre]
    pose = POSES["de_pie"]
    if nombre == "richter":
        pose = pose.con(brazo_b=((30, 20), (44, 50)), mano_b="sujeta")
    cuerpo = sombra(512, suelo_y + 8, 210, 0.22) + figura(p, pose, 512, suelo_y, s, "h" + nombre, 8, expr)
    e = rig.Esqueleto(p, pose, Vista(giro=8))
    extra = ""
    if nombre == "richter":
        x, y = e.marca("mano_b")
        extra = latigo(512 + x * s, suelo_y + y * s, ((60, 90), (200, 120), (170, 230), (140, 330), (20, 300), (70, 390)), 15)
    if nombre == "shaft":
        extra = orbe("hshaft", 790, 760, 56)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#e9e4f2"/>{cuerpo}{extra}</svg>')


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
            svg.write_text(aligerar(plano.svg()), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{k}.png", plano.foto())
            print(k, "ok", svg.stat().st_size // 1024, "KB", flush=True)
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
