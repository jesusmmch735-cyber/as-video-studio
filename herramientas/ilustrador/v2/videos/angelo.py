"""
«Mafia: la historia de Tommy Angelo»: los 21 planos y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/angelo.py             # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/angelo.py S003 sam    # solo esos

Salida: data/ilustraciones/mafia_la_historia_de_tommy_angelo/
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

from v2 import cara, escenarios, manos, render, rig  # noqa: E402
from v2.atmosfera import brillo, humo, lluvia, niebla, polvo, salpicaduras  # noqa: E402
from v2.base import (N, G, TINTA, W, H, f, anima, transforma, ciclo, oscuro, claro,  # noqa: E402
                     capsula, escribir)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo, FUENTE  # noqa: E402

RAIZ = Path(AQUI).parents[3]
NOMBRE = "mafia_la_historia_de_tommy_angelo"
TANDA = RAIZ / "data" / "tandas" / "2027-01-01" / NOMBRE
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2)
       for p in json.loads((TANDA / "planos.json").read_text("utf-8"))["planos"]}

AMBAR, ORO, ROJO, CREMA = "#ffad3b", "#f2b824", "#e8433a", "#f4e8cc"
TAXI = "#f4b71f"


# ================================================= rasgos que la librería no trae
# (se envuelven en este proceso, sin tocar los ficheros compartidos; lo que no
# se ve va con opacidad 0 para que todas las poses tengan la misma estructura)

_accesorios_base, _pelo_detras_base = cara._accesorios, cara.pelo_detras
_torso_base, _brazo_base = rig._torso, rig._brazo

SOMBREROS = {"fedora_cafe": ("#5a3a22", "#1d120c"), "fedora_negro": ("#1b181c", "#6d1f22"),
             "fedora_gris": ("#80808a", "#22222a"), "fedora_oliva": ("#4a4430", "#1c180f")}


def _bigote(x, color, o, vis, largo=1.0):
    k = largo
    return N("path", d=f"M {f(x)} 38 C {f(x + 20 * k)} 30 {f(x + 40 * k)} 40 {f(x + 50 * k)} 60 "
                       f"C {f(x + 30 * k)} 54 {f(x + 14)} 53 {f(x)} 49 C {f(x - 14)} 53 {f(x - 30 * k)} 54 "
                       f"{f(x - 50 * k)} 60 C {f(x - 40 * k)} 40 {f(x - 20 * k)} 30 {f(x)} 38 Z",
             fill=color, stroke=TINTA, stroke_width=o * 0.6, opacity=vis)


def _accesorios(p, psi, o):
    hijos = [_accesorios_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    frente = 1 if math.cos(psi) > 0.2 else 0
    x = 80 * s
    if "mayor" in ac:
        hijos.append(N("path", d=f"M {f(x - 40)} -60 Q {f(x)} -68 {f(x + 40)} -60 M {f(x - 26)} 34 Q {f(x - 42)} 46 "
                                 f"{f(x - 44)} 66 M {f(x + 26)} 34 Q {f(x + 42)} 46 {f(x + 44)} 66 "
                                 f"M {f(x - 68)} 10 l 15 8 M {f(x + 68)} 10 l -15 8 M {f(x - 68)} 22 l 13 3 "
                                 f"M {f(x + 68)} 22 l -13 3",
                       fill="none", stroke=oscuro(p.piel, 0.36), stroke_width=o * 0.6,
                       stroke_linecap="round", opacity=frente))
    if "bigote" in ac:
        hijos.append(_bigote(x, "#8d8780" if "canas" in ac else p.pelo[1], o, frente))
    if "mujer" in ac:
        cx, k, vis = cara._proy(0, psi, 86)
        hijos.append(N("path", d=f"M {f(cx - 24 * k)} 56 Q {f(cx - 10 * k)} 45 {f(cx)} 51 Q {f(cx + 10 * k)} 45 "
                                 f"{f(cx + 24 * k)} 56 Q {f(cx)} 52 {f(cx - 24 * k)} 56 Z", fill="#c0383c",
                       opacity=vis))
        for lado in (-1, 1):
            ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            px = ex + lado * 22 * ek
            hijos.append(N("path", d=f"M {f(px - lado * 8 * ek)} -16 Q {f(px + lado * 8 * ek)} -18 "
                                     f"{f(px + lado * 17 * ek)} -28 Q {f(px + lado * 10 * ek)} -8 {f(px)} -7 Z",
                           fill=TINTA, opacity=ev))
    if "gorra_taxi" in ac:          # gorra plana de taxista
        hijos += [N("path", d=f"M {f(-118)} -54 C {f(-128)} -128 {f(-60 + 10 * s)} -162 {f(12 * s)} -160 "
                              f"C {f(80 + 10 * s)} -160 {f(134)} -124 {f(116)} -54 Q 0 -86 -118 -54 Z",
                    fill="#6e5a44", stroke=TINTA, stroke_width=o * 1.2),
                  N("path", d=f"M {f(-96 + 68 * s)} -66 Q {f(120 * s)} -92 {f(96 + 68 * s)} -66 "
                              f"Q {f(104 * s)} -34 {f(-96 + 68 * s)} -66 Z", fill="#4a3a2c", stroke=TINTA,
                    stroke_width=o),
                  N("path", d=f"M {f(-60 + 20 * s)} -118 Q {f(20 * s)} -150 {f(72 + 20 * s)} -120", fill="none",
                    stroke="#3d2f22", stroke_width=o * 0.7, stroke_linecap="round"),
                  N("circle", cx=16 * s, cy=-156, r=10, fill="#4a3a2c", stroke=TINTA, stroke_width=o * 0.6)]
    for nombre, (col, cinta) in SOMBREROS.items():
        if nombre in ac:
            hijos += [N("path", d="M -86 -74 C -94 -176 -32 -172 0 -150 C 32 -172 94 -176 86 -74 Z", fill=col,
                        stroke=TINTA, stroke_width=o * 1.2),
                      N("path", d="M -86 -98 Q 0 -80 86 -98 L 88 -72 Q 0 -56 -88 -72 Z", fill=cinta),
                      N("path", d="M -40 -148 Q 0 -126 40 -148", fill="none", stroke=oscuro(col, 0.45),
                        stroke_width=o * 0.8, stroke_linecap="round"),
                      N("ellipse", cx=18 * s, cy=-70, rx=146, ry=21, fill=col, stroke=TINTA,
                        stroke_width=o * 1.2),
                      N("path", d=f"M {f(18 * s - 120)} -78 Q {f(18 * s)} -92 {f(18 * s + 120)} -78", fill="none",
                        stroke=claro(col, 0.22), stroke_width=o * 0.6, stroke_linecap="round")]
    return G(*hijos)


def _pelo_detras(p, psi):
    s = math.sin(psi)
    if "coletas" in p.accesorios:
        return G(*[N("ellipse", cx=l * 112 - 40 * s, cy=2, rx=36, ry=52, fill=p.pelo[1], stroke=TINTA,
                     stroke_width=7) for l in (-1, 1)])
    return _pelo_detras_base(p, psi)


def _torso(esq, uid, o, luz):
    base = _torso_base(esq, uid, o, luz)
    p, ac = esq.p, esq.p.accesorios
    fuera, dentro = [], []
    if "rayas" in ac:
        for lat in (-1.3, -1.0, -0.72, -0.48, 0.48, 0.72, 1.0, 1.3):
            dentro.append(rig._trazo(esq, [(158, lat), (70, lat), (-20, lat)], claro(p.color, 0.3), 2.8))
    if "chaleco_punto" in ac:        # chaleco de punto sobre la camisa
        lana = "#8a6a2e"
        dentro.append(N("path", d=rig._silueta_torso(esq), fill=lana, stroke=TINTA, stroke_width=o))
        dentro.append(rig._forma(esq, [(202, -0.62), (112, 0), (202, 0.62), (196, 0)], p.color, o))
        for lat in (-0.9, -0.5, 0.5, 0.9):
            for h in (132, 92, 52, 14):
                dentro.append(rig._forma(esq, [(h + 17, lat), (h, lat + 0.13), (h - 17, lat), (h, lat - 0.13)],
                                         "#c29a4c", o * 0.4))
        dentro.append(rig._trazo(esq, [(198, -0.66), (112, 0), (198, 0.66)], "#5a421a", 11))
        dentro.append(rig._trazo(esq, [(-8, -1.5), (-12, 0), (-8, 1.5)], "#5a421a", 16))
        for h in (84, 56, 28):
            (bx, by), v = rig._punto_torso(esq, h, 0.0, 1.03)
            dentro.append(N("circle", cx=bx, cy=by, r=6, fill=CREMA, stroke=TINTA, stroke_width=2, opacity=v))
    if "faldon" in ac:               # faldón de gabardina hasta la rodilla
        pts = [esq.xy(esq._torso((x * p.corpulencia, h, 34))) for x, h in
               ((-66, 20), (-102, -145), (-34, -156), (34, -156), (102, -145), (66, 20))]
        fuera.append(N("path", d="M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z", fill=p.color,
                       stroke=TINTA, stroke_width=o * 1.4, stroke_linejoin="round"))
        fuera.append(rig._trazo(esq, [(22, -1.5), (16, 0), (22, 1.5)], oscuro(p.color, 0.45), 15))
        fuera.append(rig._trazo(esq, [(8, 0.0), (-70, 0.02), (-154, 0.05)], oscuro(p.color, 0.45), o * 0.9))
    if "panuelo" in ac:
        dentro.append(rig._forma(esq, [(130, 0.64), (148, 0.74), (132, 0.86), (144, 0.96), (126, 1.0)], CREMA, o))
    if "vestido" in ac:
        pts = [esq.xy(esq._torso((x * p.corpulencia, h, 34))) for x, h in
               ((-62, 30), (-118, -150), (0, -168), (118, -150), (62, 30))]
        fuera.append(N("path", d="M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z", fill=p.color,
                       stroke=TINTA, stroke_width=o * 1.4, stroke_linejoin="round"))
    return G(base, G(*dentro, clip_path=f"url(#{uid}t)"), *fuera)


def _brazo(esq, n, o, luz):
    base = _brazo_base(esq, n, o, luz)
    if "anillo" not in esq.p.accesorios or n != "b":
        return base
    c, m = (esq.proy(q) for q in esq.brazos3[n][1:])
    ang = math.atan2(m[1] - c[1], m[0] - c[0])
    x, y = m[0] + math.cos(ang) * 30, m[1] + math.sin(ang) * 30
    return G(base, N("circle", cx=x, cy=y, r=9, fill="#ffd34d", stroke=TINTA, stroke_width=3),
             N("circle", cx=x, cy=y, r=4, fill=ROJO))


cara._accesorios, cara.pelo_detras, rig._torso, rig._brazo = _accesorios, _pelo_detras, _torso, _brazo


# ================================================================== reparto

TOMMY = Personaje("tommy", piel="#eab48c", pelo=("engominado", "#6a3f22"), ojos="#3f6070", superior="cuero",
                  color="#7a5130", interior="#e8dcc0", pantalon="#43372c", zapatos="#24170f",
                  mandibula="cuadrada", corpulencia=1.02, accesorios=("gorra_taxi",))
TOMMY_TRAJE = TOMMY.con(superior="traje", color="#6b3f24", interior="#efe4cc", corbata="#7c1f22",
                        pantalon="#55321e", accesorios=("fedora_cafe", "rayas", "panuelo"))
TOMMY_SIN = TOMMY_TRAJE.con(accesorios=("rayas",))
TOMMY_VIEJO = TOMMY.con(superior="camisa", color="#e9e3d3", pelo=("raya", "#c8c6c2"), pantalon="#66604e",
                        zapatos="#4a3020", accesorios=("mayor", "chaleco_punto"))
TOMMY_PADRE = TOMMY_VIEJO.con(pelo=("engominado", "#7a5a40"), accesorios=("chaleco_punto",))
SALIERI = Personaje("salieri", piel="#dca985", pelo=("engominado", "#77726c"), ojos="#32241c", superior="traje",
                    color="#17151a", interior="#eee6d2", corbata="#8a1c22", pantalon="#141216",
                    zapatos="#0a090c", mandibula="redonda", corpulencia=1.2,
                    accesorios=("mayor", "bigote", "anillo", "panuelo"))
PAULIE = Personaje("paulie", piel="#e6ae88", pelo=("engominado", "#141012"), ojos="#3a2a1c", superior="traje",
                   color="#83838e", interior="#ece7da", corbata="#2f4a3a", pantalon="#6c6c78",
                   zapatos="#1a1410", mandibula="redonda", corpulencia=1.06, accesorios=())
PAULIE_SOMBRERO = PAULIE.con(accesorios=("fedora_gris",))
SAM = Personaje("sam", piel="#d8a37e", pelo=("corto", "#2a1c14"), ojos="#2c2018", superior="traje",
                color="#2b2a38", interior="#d9d2c0", corbata="#5a4a22", pantalon="#242330",
                zapatos="#0e0c10", mandibula="cuadrada", corpulencia=1.14, accesorios=("fedora_negro",))
SICARIO = Personaje("sicario", piel="#c9987a", pelo=("corto", "#1c1412"), ojos="#3a1c14", superior="abrigo",
                    color="#4a4a3c", interior="#b8b09c", corbata="#241c18", pantalon="#25241f",
                    zapatos="#0c0a08", mandibula="cuadrada", corpulencia=1.14, barba="sombra",
                    accesorios=("fedora_negro", "faldon"))
SICARIO2 = SICARIO.con(nombre="sicario2", piel="#dcae90", color="#3b3430", mandibula="fina", corpulencia=1.0,
                       barba="", accesorios=("fedora_oliva", "faldon", "bigote"))
DETECTIVE = Personaje("detective", piel="#e2ae8c", pelo=("corto", "#b8652a"), ojos="#4a5a5a", superior="abrigo",
                      color="#b4935f", interior="#e8e2d2", corbata="#3a3040", pantalon="#4a4032",
                      zapatos="#2a1c12", mandibula="redonda", corpulencia=1.2,
                      accesorios=("fedora_gris", "faldon", "bigote", "mayor"))
ESPOSA = Personaje("sarah", piel="#f1c6a6", pelo=("melena", "#3a1f16"), ojos="#4a6a3a", superior="camisa",
                   color="#3e7a72", interior="#f2e6d0", pantalon="#3e7a72", zapatos="#6a2a22",
                   mandibula="fina", corpulencia=0.82, accesorios=("mujer", "vestido"))
HIJA = Personaje("hija", piel="#f3caa8", pelo=("melena", "#6a3f22"), ojos="#3f6070", superior="camiseta",
                 color="#d8503c", interior="#f2e6d0", pantalon="#d8503c", zapatos="#3a1c14",
                 mandibula="redonda", corpulencia=0.84, accesorios=("vestido", "coletas"))
CAJERO = Personaje("cajero", piel="#f0c2a0", pelo=("calvo", "#9a9088"), superior="camisa", color="#d9d3c0",
                   pantalon="#3a3832", mandibula="redonda", corpulencia=1.1, accesorios=("gafas", "bigote"))

REPARTO = {"tommy": TOMMY, "salieri": SALIERI, "paulie": PAULIE, "sam": SAM, "sicarios": SICARIO,
           "detective": DETECTIVE}

CALCULA = Expresion(ceja_int=10, ceja_ext=-12, ceja_arco=9, parpado=0.48, parpado_ang=0.16, pupila=0.75,
                    boca_ancho=28, comisura_a=2, comisura_b=-10)
SONRIE = Expresion(ceja_int=-8, ceja_ext=-6, ceja_arco=11, parpado=0.12, parpado_inf=0.3, boca_ancho=36,
                   comisura_a=-13, comisura_b=-13, boca_abajo=13, dientes=1)
DUDA = Expresion(ceja_int=-14, ceja_ext=4, ceja_arco=4, parpado=0.26, parpado_ang=-0.18, boca_ancho=22,
                 comisura_a=7, comisura_b=2, boca_abajo=2, frente=0.7)


# ============================================================ piezas básicas

def p_(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return escenarios._path(d, fill, borde, color, op, extra)


def r_(x, y, w, h, fill, borde=0, rx=0, op=1, extra=""):
    return escenarios._rect(x, y, w, h, fill, borde, rx, extra, op)


def c_(x, y, r, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def t_(x, y, texto, tam, color="#ffffff", borde=0, ancla="middle", ancho=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke"' if borde else ""
    a = f' textLength="{ancho}" lengthAdjust="spacingAndGlyphs"' if ancho else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="{FUENTE}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}{a}>{texto}</text>')


def lienzo(uid, *colores, clave="bg"):
    paradas = [(i / (len(colores) - 1), c) for i, c in enumerate(colores)]
    return escenarios._grad(f"{uid}{clave}", paradas) + r_(-160, -200, W + 320, H + 400, f"url(#{uid}{clave})")


def capas(fondo="", medio="", frente=""):
    return escenarios.Capas(fondo, medio, frente)


def aparece(contenido, t, dur, fundido=0.12):
    return f'<g>{anima("opacity", [0, t, t + fundido], [0, 0, 1], dur)}{contenido}</g>'


def entra(t, dx, dy, dur, largo=0.45):
    return (transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur,
                       "0.16 1 0.3 1")
            + anima("opacity", [0, t, t + largo * 0.5], [0, 0, 1], dur))


def mueve(contenido, tiempos, valores, dur, curvas="0.65 0 0.35 1"):
    return f'<g>{transforma("translate", tiempos, valores, dur, curvas)}{contenido}</g>'


def golpe(contenido, x, y, t, dur):
    return (f'<g transform="translate({f(x)} {f(y)})"><g>'
            f'{transforma("scale", [0, t, t + 0.18, t + 0.28], [2.2, 2.2, 0.94, 1], dur, "0.55 0 0.85 0.4")}'
            f'{aparece(contenido, t, dur, 0.1)}</g></g>')


def destello(t, dur, color="#ffe2a0", pico=0.5):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.05, t + 0.3], [0, 0, pico, 0], dur)}</rect>')


def pulso(uid, x, y, rx, ry, color, periodo=1.3, op=0.7, desfase=0.0):
    return (f'<g>{brillo(uid, x, y, rx, ry, color, op)}<animate attributeName="opacity" dur="{f(periodo)}s" '
            f'begin="{f(-desfase)}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
            f'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="1;0.55;1"/></g>')


def estrella(x, y, r1, r2, n, color, borde=0, giro=0.0):
    pts = " L ".join(f"{f(x + (r1 if i % 2 == 0 else r2) * math.cos(math.pi * i / n + giro))} "
                     f"{f(y + (r1 if i % 2 == 0 else r2) * math.sin(math.pi * i / n + giro))}" for i in range(n * 2))
    return p_(f"M {pts} Z", color, borde)


def fogonazo(uid, x, y, r, tiempos, dur, giro=0.0):
    """Destello de disparo: se enciende un instante en cada `tiempos`."""
    out = ""
    for i, t in enumerate(tiempos):
        if t + 0.2 >= dur:
            continue
        out += (f'<g opacity="0">{anima("opacity", [0, t, t + 0.03, t + 0.13, t + 0.19], [0, 0, 1, 1, 0], dur)}'
                f'{brillo(f"{uid}{i}", x, y, r * 2.6, r * 2.3, "#ffc53a", 0.95)}'
                f'{estrella(x, y, r, r * 0.36, 9, "#fff3b8", 5, giro + i * 0.4)}</g>')
    return out


def sombra_suelo(x, y, rx, op=0.45):
    return f'<ellipse cx="{f(x)}" cy="{f(y + 8)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#050302" opacity="{op}"/>'


def grado(color="#ff9a26", op=0.16):
    """Viraje ámbar de toda la escena: unifica la paleta sepia."""
    return f'<rect width="{W}" height="{H}" fill="{color}" opacity="{op}" style="mix-blend-mode:soft-light"/>'


def agua(semilla, y0=1150, n=110):
    """Lluvia en dos planos y salpicaduras sobre el asfalto."""
    return (lluvia(semilla, n, 44, 3, 0.34, 1500, -0.2, "#e8d9b8")
            + lluvia(semilla + 1, 26, 80, 5, 0.3, 2100, -0.2, "#fff0d0")
            + salpicaduras(semilla, y0, y0 + 260, 22, "#e8d2a8"))


def mano_grande(muneca, codo, forma, escala, espejo, p, o=8, angulo=None, manga=None):
    manga = manga or p.color
    ang = math.atan2(muneca[1] - codo[1], muneca[0] - codo[0]) if angulo is None else angulo
    r = 17 * escala
    puno = capsula((muneca[0] - math.cos(ang) * r * 1.1, muneca[1] - math.sin(ang) * r * 1.1), r * 1.2,
                   muneca, r * 1.14)
    return (p_(capsula(codo, r * 1.6, muneca, r), manga, o * 1.6) + p_(puno, CREMA, o)
            + escribir([manos.mano(forma, muneca, ang, espejo, escala, p.piel, o, oscuro(p.piel, 0.2))]))


def busto(uid, p, x, y, s, expr="neutral", psi=0.0, mirada=(0, 0), giro=0.0):
    """Cabeza y hombros sueltos (ventanillas, fotos); (x, y) es el centro de la cabeza."""
    cab = escribir([cara.cabeza(p, psi, expr, mirada, f"{uid}bu", 6, -1)])
    atras = escribir([cara.pelo_detras(p, psi)])
    ropa = (p_("M -150 270 Q -144 130 -52 102 L 52 102 Q 144 130 150 270 Z", p.color, 9)
            + p_("M -38 104 L 0 190 L 38 104 Z", p.interior, 6)
            + p_("M -10 112 L 10 112 L 16 176 L 0 200 L -16 176 Z", p.corbata, 5))
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{atras}{ropa}{cab}</g>'


def punto(actor, enc, marca):
    return enc.punto(actor.esqueleto().marca(marca))


# ================================================================== vehículos

def rueda(cx, cy, r, gira=True, rota=False):
    radios = "".join(f"M 0 0 L {f(r * 0.6 * math.cos(a))} {f(r * 0.6 * math.sin(a))} "
                     for a in (i * math.pi / 5 for i in range(10)))
    anim = ciclo("rotate", [0, 180, 360], 0.55, curvas="0.3 0.3 0.7 0.7") if gira else ""
    return (c_(cx, cy, r, "#100c0a", 9) + c_(cx, cy, r * 0.68, CREMA, 6) + c_(cx, cy, r * 0.56, "#3a2a1c")
            + f'<g transform="translate({f(cx)} {f(cy)})"><g>{anim}' + p_(radios, borde=6, color="#e8cf98")
            + "</g></g>" + c_(cx, cy, r * 0.17, "#d8a648", 5))


def coche30(uid, x, y, s=1.0, color=TAXI, taxi=False, gira=True, roto=False, voltear=False, dentro="",
            faros=True):
    """
    Sedán de los años treinta de perfil, morro a la derecha; (x, y) es el suelo
    bajo su centro. `dentro` se pinta en las ventanillas (ocupantes).
    """
    oscuro_ = oscuro(color, 0.42)
    cabina = "M -250 -150 L -244 -344 Q -236 -384 -186 -386 L 66 -386 Q 108 -382 120 -348 L 156 -214 L 160 -150 Z"
    capo = "M 140 -150 L 140 -236 L 320 -218 Q 344 -212 346 -180 L 350 -100 L 140 -100 Z"
    vent = ("M -216 -238 L -212 -336 Q -208 -354 -184 -354 H -82 V -238 Z "
            "M -56 -238 V -354 H 58 Q 80 -352 88 -332 L 116 -238 Z")
    cid = f"{uid}vent"
    out = [sombra_suelo(0, -6, 430, 0.55)]
    if faros and not roto:
        out.append(p_("M 372 -200 L 760 -290 L 760 -40 Z", "#ffe6a0", op=0.16)
                   + brillo(f"{uid}faro", 380, -196, 120, 100, "#ffd773", 0.9))
    out += [p_(cabina, color, 10),
            p_("M -256 -352 Q -100 -420 92 -370", borde=22, color=TINTA),
            p_("M -256 -352 Q -100 -420 92 -370", borde=10, color="#2a1d14"),
            f'<defs><clipPath id="{cid}"><path d="{vent}"/></clipPath></defs>',
            p_(vent, "#2a1c14"),
            f'<g clip-path="url(#{cid})">{r_(-230, -370, 360, 150, "#e8a840", op=0.22)}{dentro}'
            f'{p_("M -196 -230 L -130 -370 H -106 L -172 -230 Z M 10 -230 L 70 -370 H 86 L 26 -230 Z", "#fff3d0", op=0.25)}</g>',
            p_(vent, borde=10),
            p_(capo, color, 10),
            p_("M 190 -212 V -130 M 214 -209 V -130 M 238 -207 V -130 M 262 -204 V -130", borde=8, color=oscuro_),
            r_(-262, -222, 420, 92, color, 9, 14),
            p_("M -70 -222 V -134 M 60 -222 V -134", borde=6),
            p_("M -44 -196 h 34", borde=10, color="#e8cf98"),
            r_(338, -222, 28, 126, "#d8a648", 8, 8),
            p_("M 346 -212 V -108 M 356 -212 V -108", borde=3, color="#6a4a18"),
            r_(-282, -124, 660, 30, "#1d130d", 8, 14),
            p_("M -368 -80 Q -358 -196 -252 -198 Q -150 -196 -130 -96 L -128 -94 Q -180 -150 -254 -150 "
               "Q -330 -148 -368 -80 Z", oscuro_, 9),
            p_("M 132 -96 Q 154 -190 250 -196 Q 350 -196 386 -90 Q 330 -148 256 -148 Q 180 -150 132 -96 Z",
               oscuro_, 9),
            c_(330, -214, 30, "#d8a648", 8), c_(338, -214, 19, "#fff2b8" if not roto else "#3a2a1c"),
            c_(-282, -222, 56, "#100c0a", 8), c_(-282, -222, 30, CREMA, 5)]
    if taxi:
        out.append("".join(r_(-262 + i * 28, -176 + (i % 2) * 18, 28, 18, TINTA) for i in range(15)))
        out.append(r_(-130, -446, 138, 52, CREMA, 8, 10) + t_(-61, -406, "TAXI", 40, TINTA,
                                                              ancho=104))
        if voltear:
            out[-1] = f'<g transform="matrix(-1 0 0 1 -122 0)">{out[-1]}</g>'
    if roto:
        out.append(p_("M -180 -340 L -140 -300 L -176 -270 M -140 -300 L -96 -320 M -140 -300 L -110 -256 "
                      "M 20 -350 L 40 -300 L -10 -262 M 40 -300 L 86 -280 M 40 -300 L 60 -246", borde=7,
                      color="#fff3d0"))
        out.append(p_("M -200 -200 L -150 -176 L -176 -150 M 70 -204 L 40 -176 L 80 -154", borde=8))
        out.append(estrella(338, -214, 40, 14, 7, CREMA, 4))
    out.append(rueda(-250, -80, 80, gira) + rueda(258, -80, 80, gira and not roto))
    esc = f"scale({f(-s if voltear else s)} {f(s)})"
    return f'<g transform="translate({f(x)} {f(y)}) {esc}">{"".join(out)}</g>'


def reflejo(x, y, color, ancho=40, alto=260, op=0.4):
    """Reflejo vertical de una luz en el asfalto mojado; tiembla."""
    d = "".join(f"M {f(x - ancho / 2 + (i % 3) * 9)} {f(y + i * alto / 9)} h {f(ancho * (1 - i / 14))} "
                for i in range(9))
    return (f'<g>{ciclo("translate", ["0 0", "9 0", "-6 0", "0 0"], 1.4 + (x % 7) / 10)}'
            + p_(d, borde=11, color=color, op=op) + "</g>")


def neon(uid, x, y, texto, tam, color, ancho, parpadeo=2.3):
    base = (f'x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{FUENTE}" font-weight="900" '
            f'font-size="{tam}" textLength="{ancho}" lengthAdjust="spacingAndGlyphs" fill="none"')
    return (brillo(uid, x, y - tam * 0.35, ancho * 0.75, tam * 1.4, color, 0.6)
            + f'<g><text {base} stroke="{TINTA}" stroke-width="{tam * 0.22:.0f}">{texto}</text>'
              f'<text {base} stroke="{color}" stroke-width="{tam * 0.12:.0f}">{texto}</text>'
              f'<text {base} stroke="#fff6e0" stroke-width="{tam * 0.035:.0f}">{texto}</text>'
              f'<animate attributeName="opacity" dur="{f(parpadeo)}s" repeatCount="indefinite" calcMode="discrete" '
              'keyTimes="0;0.6;0.63;0.67;0.7" values="1;0.5;1;0.75;1"/></g>')


# ================================================================= escenarios

def suelo_mojado(y, color="#17100c"):
    out = r_(-160, y, W + 320, H - y + 300, color, 6)
    out += r_(-160, y, W + 320, 26, "#4a3422", 5)
    rnd = random.Random(int(y))
    for _ in range(46):
        x, yy = rnd.uniform(-100, 1100), rnd.uniform(y + 50, H)
        out += p_(f"M {f(x)} {f(yy)} h {rnd.randint(30, 150)}", borde=5, color="#8a6438", op=0.35)
    return out


def calle(uid, suelo=1000, semilla=5, faroles=True):
    """Calle de Lost Heaven de noche: ladrillo, escaparates encendidos y asfalto mojado."""
    f_ = (lienzo(uid, "#0b0706", "#2a1a10", "#7a4a20")
          + escenarios.edificios(suelo - 170, semilla, 260, 620, "#3a2516", "#ffc560", 0.22, ancho=(80, 140))
          + niebla(f"{uid}n", semilla, suelo - 250, "#c8863a", 0.4, 5)
          + escenarios.edificios(suelo - 6, semilla + 2, 140, 330, "#1a100a", "#ffb23e", 0.26, ancho=(110, 180),
                                 borde=4))
    m = suelo_mojado(suelo)
    if faroles:
        for i, x in enumerate((40, 990)):
            m += (p_(f"M {x} {suelo} V {suelo - 520}", borde=18, color="#0c0806")
                  + brillo(f"{uid}fl{i}", x, suelo - 540, 190, 170, AMBAR, 0.95)
                  + p_(f"M {x - 30} {suelo - 520} L {x - 42} {suelo - 572} H {x + 42} L {x + 30} {suelo - 520} Z",
                       "#ffe3a0", 8)
                  + p_(f"M {x - 54} {suelo - 572} L {x} {suelo - 610} L {x + 54} {suelo - 572} Z", "#1c120c", 8)
                  + reflejo(x, suelo + 40, AMBAR, 60, 320, 0.5))
    return f_, m


def pared(uid, suelo, base="#4a2a18", suelo_col="#1d120c", paneles=True):
    out = [escenarios._grad(f"{uid}pared", [(0, "#0e0806"), (0.55, base), (1, oscuro(base, 0.2))]),
           r_(-160, -200, W + 320, suelo + 200, f"url(#{uid}pared)")]
    if paneles:
        for x in range(-90, 1150, 190):
            out.append(r_(x, suelo - 330, 160, 290, oscuro(base, 0.34), 7, 8)
                       + r_(x + 26, suelo - 300, 108, 230, oscuro(base, 0.18), 5, 6))
        out.append(r_(-160, suelo - 356, W + 320, 26, "#8a5a2a", 6))
    out.append(r_(-160, suelo, W + 320, H - suelo + 300, suelo_col, 7))
    out += [p_(f"M {f(512 + (x - 512) * 0.4)} {suelo} L {x} {H + 100}", borde=4, color="#070403")
            for x in range(-700, 1800, 200)]
    return "".join(out)


def lampara(uid, x, y, ancho=150, luz=0.75):
    k = ancho / 150
    mece = ciclo("rotate", [f"-3 {x} -100", f"3 {x} -100", f"-3 {x} -100"], 3.4)
    return (f'<g>{mece}' + p_(f"M {x} -100 V {y}", borde=7)
            + p_(f"M {x - 60 * k} {y + 10} L {x - 260 * k} {y + 640} H {x + 260 * k} L {x + 60 * k} {y + 10} Z",
                 "#ffcf70", op=0.1)
            + brillo(uid, x, y + 50, 230 * k, 190 * k, AMBAR, luz)
            + p_(f"M {x - 78 * k} {y + 40} Q {x - 70 * k} {y - 30 * k} {x} {y - 36 * k} "
                 f"Q {x + 70 * k} {y - 30 * k} {x + 78 * k} {y + 40} Z", "#2f4a32", 9)
            + p_(f"M {x - 60 * k} {y + 42} Q {x} {y + 70 * k} {x + 60 * k} {y + 42} Z", "#fff0b8", 6) + "</g>")


def botella(x, y, color="#7a4a18", s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
            + p_("M -26 0 V -96 Q -26 -124 -10 -134 V -172 H 10 V -134 Q 26 -124 26 -96 V 0 Z", color, 6)
            + r_(-20, -76, 40, 44, CREMA, 4, 4) + r_(-12, -184, 24, 16, "#d8a648", 4, 3)
            + p_("M -15 -92 V -16", borde=6, color="#ffe9b0", op=0.55) + "</g>")


def estanteria(y, x0=-40, x1=1060, semilla=3):
    rnd = random.Random(semilla)
    out = r_(x0, y, x1 - x0, 20, "#8a5a2a", 6)
    x = x0 + 40
    while x < x1 - 30:
        out += botella(x, y, rnd.choice(["#7a4a18", "#3f5a2a", "#8a2a1c", "#a8701c"]), rnd.uniform(0.5, 0.68))
        x += rnd.randint(52, 74)
    return out


def bar(uid, suelo=1000, mostrador=True):
    f_ = pared(uid, suelo, "#5a3018", paneles=False)
    f_ += brillo(f"{uid}fondo", 512, 620, 620, 420, "#ffab3a", 0.55)
    f_ += estanteria(520, semilla=3) + estanteria(690, semilla=9) + estanteria(860, semilla=4)
    m = lampara(f"{uid}l1", 180, 250, 130) + lampara(f"{uid}l2", 850, 250, 130)
    if mostrador:
        m += (r_(-160, suelo - 70, W + 320, 44, "#a8622a", 8, 8) + r_(-160, suelo - 28, W + 320, 320, "#4a2412", 8)
              + "".join(r_(x, suelo + 20, 200, 220, "#5e3018", 7, 10) for x in range(-100, 1100, 240)))
    return f_, m


def marmol(uid, suelo=1000):
    f_ = lienzo(uid, "#3a2a1c", "#a8875c", "#d8bc8a")
    rnd = random.Random(11)
    for _ in range(26):
        x, y = rnd.uniform(0, 1024), rnd.uniform(200, suelo)
        f_ += p_(f"M {f(x)} {f(y)} q 40 {rnd.randint(-30, 40)} 90 {rnd.randint(0, 60)} t 80 30", borde=3,
                 color="#f4e4c0", op=0.5)
    f_ += (r_(-160, 180, W + 320, 84, "#6a4a2a", 9) + r_(232, 182, 560, 80, "#1c120c", 8, 8)
           + t_(512, 242, "BANCO", 62, "#f2c35a", ancho=300))
    for x in (20, 244, 724, 948):
        f_ += (r_(x, 300, 90, suelo - 340, "#e8d2a4", 9) + "".join(
            p_(f"M {x + 24 + i * 21} 320 V {suelo - 60}", borde=5, color="#b49464") for i in range(3))
               + r_(x - 22, 268, 134, 42, "#c9a870", 8, 8) + r_(x - 22, suelo - 46, 134, 46, "#c9a870", 8, 6))
    m = r_(-160, suelo, W + 320, H - suelo + 300, "#4a3626", 7)
    for i, x in enumerate(range(-600, 1800, 220)):
        m += p_(f"M {f(512 + (x - 512) * 0.4)} {suelo} L {x} {H + 100}", borde=5, color="#c9a870", op=0.55)
    m += "".join(p_(f"M -160 {y} H 1184", borde=5, color="#c9a870", op=0.45)
                 for y in (suelo + 70, suelo + 180, suelo + 340))
    return f_, m


def billete(x, y, giro, s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">'
            + r_(-64, -32, 128, 64, "#a9bf7a", 6, 6) + r_(-52, -22, 104, 44, "none", 3, 4)
            + c_(0, 0, 18, "#d8e2b4", 4) + t_(0, 10, "$", 30, "#3f5a2a") + "</g>")


def saco(x, y, s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
            + p_("M -26 -116 Q -110 -40 -84 12 Q -60 42 0 42 Q 60 42 84 12 Q 110 -40 26 -116 L 44 -160 "
                 "Q 0 -142 -44 -160 Z", "#c9a46a", 9)
            + p_("M -32 -114 H 32", borde=16, color="#5a3a1c") + t_(0, 10, "$", 86, "#3f5a2a") + "</g>")


def fedora_suelta(x, y, s, col="#80808a", cinta="#22222a", giro=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">'
            + '<ellipse cx="0" cy="14" rx="170" ry="30" fill="#050302" opacity="0.5"/>'
            + p_("M -150 0 Q -140 -30 0 -32 Q 140 -30 150 0 Q 120 34 0 36 Q -120 34 -150 0 Z", col, 9)
            + p_("M -86 -6 C -94 -112 -32 -108 0 -86 C 32 -108 94 -112 86 -6 Q 0 16 -86 -6 Z", col, 9)
            + p_("M -87 -34 Q 0 -14 87 -34 L 86 -8 Q 0 14 -86 -8 Z", cinta)
            + p_("M -40 -84 Q 0 -62 40 -84", borde=7, color=oscuro(col, 0.45)) + "</g>")


def thompson(x, y, ang, s=1.0):
    """Metralleta de tambor; (x, y) es la empuñadura y `ang` hacia dónde apunta."""
    espejo = -1 if abs(ang) > 90 else 1
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)}) scale({f(s)} {f(s * espejo)})">'
            + p_("M -34 -18 L -128 -4 L -136 40 L -112 44 L -40 14 Z", "#8a5226", 7)
            + r_(-40, -30, 140, 38, "#3a3634", 7, 8) + r_(98, -22, 82, 18, "#2a2624", 6, 4)
            + p_("M 108 -22 V -4 M 122 -22 V -4 M 136 -22 V -4", borde=4, color="#8a847c")
            + p_("M -8 8 L -18 52 L 8 56 L 18 8 Z", "#8a5226", 6)
            + p_("M 76 6 L 84 52 L 106 50 L 100 6 Z", "#8a5226", 6)
            + c_(46, 30, 36, "#2e2a28", 7) + c_(46, 30, 19, "#565049", 4) + c_(46, 30, 5, "#cfc8bc")
            + p_("M -30 -24 H 90", borde=4, color="#a8a098") + "</g>")


_EMPUNA = Pose(brazo_a=((20, 20), (-30, 76)), brazo_b=((26, 8), (-38, 52)), mano_a="puno", mano_b="puno",
               pierna_a=((12, -10), (8, -16)), pierna_b=((12, 16), (8, 0)), torso=4, cabeza_baja=8)


def armado(p, x, pie, s, giro, t_tiros, dur, uid, expr="desprecio", ang=None, **extra):
    """Sicario con la metralleta a la cadera. Devuelve (actor, encuadre) y el SVG del arma con fogonazos."""
    a = Actor(p, _EMPUNA, Vista(giro=giro), expr, parpadeos=(), **extra)
    enc = Encuadre(x, pie, s)
    esq = a.esqueleto()
    ma, mb = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    lado = 1 if giro >= 0 else -1
    cx, cy = (ma[0] + mb[0]) / 2, (ma[1] + mb[1]) / 2 - 8 * s
    ang = ang if ang is not None else (6 if lado > 0 else 174)
    largo = 196 * s
    bx, by = cx + math.cos(math.radians(ang)) * largo, cy + math.sin(math.radians(ang)) * largo
    arma = thompson(cx, cy, ang, s * 1.15)
    if t_tiros:
        retro = transforma("translate", [0] + [t + k for t in t_tiros for k in (0, 0.05, 0.16)],
                           ["0 0"] + [v for _ in t_tiros for v in ("0 0", f"{-14 * lado} 0", "0 0")], dur)
        arma = f"<g>{retro}{arma}</g>" + fogonazo(f"{uid}fg", bx, by, 74 * s, t_tiros, dur)
    return (a, enc), arma


# ===================================================================== planos

def S001():
    """Gancho, primer plano: Tommy al volante, una sacudida y sus ojos se van al asiento de atrás."""
    u, dur = "S001", DUR["S001"]
    f_ = lienzo(u, "#0c0807", "#3a2212", "#8a5220")
    f_ += neon(f"{u}ne", 232, 610, "BAR", 112, "#ff6a3a", 220) + neon(f"{u}nf", 790, 700, "CLUB", 80, "#ffc23a", 220, 3.1)
    f_ += "".join(mueve(brillo(f"{u}lz{i}", x, y, 70, 70, c, 0.9), [0, dur], ["0 0", f"{dx} 30"], dur)
                  for i, (x, y, c, dx) in enumerate(((60, 820, AMBAR, -240), (330, 500, "#ff8a3a", -300),
                                                     (900, 480, AMBAR, -280), (1080, 880, "#ff6a3a", -320))))
    f_ = f'<g>{f_}</g>' + lluvia(3, 90, 40, 3, 0.4, 1300, -0.35, "#e8d2a8")
    m = (p_("M -160 -200 H 1184 V 230 Q 512 150 -160 230 Z", "#120b07", 10)
         + p_("M -160 -200 H 50 L 6 1200 H -160 Z", "#120b07", 10)
         + p_("M 1184 -200 H 974 L 1018 1200 H 1184 Z", "#120b07", 10)
         + r_(408, 196, 208, 62, "#1c120c", 8, 22) + r_(428, 208, 168, 38, "#c9944a", 4, 12, 0.55))
    base = POSES["de_pie"].con(brazo_a=((20, 34), (-4, 96)), brazo_b=((20, 34), (-4, 96)), mano_a="puno",
                               mano_b="puno")
    a = Actor(TOMMY, base, Vista(giro=0), "neutral", borde=AMBAR, luz=1, parpadeos=(0.2,),
              claves=[(0.15, {}), (0.55, {"pose": base.con(cabeza_baja=-4, ladeo=-3), "expresion": "sorpresa",
                                           "mirada": (0.0, -0.1)}),
                      (1.3, {}), (1.9, {"pose": base.con(cabeza_giro=24, cabeza_baja=4), "expresion": "miedo",
                                        "mirada": (0.95, 0.0)}),
                      (3.0, {}), (3.5, {"pose": base.con(cabeza_giro=6, cabeza_baja=10), "expresion": "determinacion",
                                        "mirada": (0.0, 0.0)})])
    enc = Encuadre(512, 1650, 1.4)
    volante = ('<g transform="translate(512 1400)"><g>'
               + transforma("rotate", [0, 0.2, 0.6, 1.1, dur], [-16, -16, 14, -4, 6], dur)
               + '<circle r="300" fill="none" stroke="#0f0e26" stroke-width="76"/>'
                 '<circle r="300" fill="none" stroke="#5a3418" stroke-width="56"/>'
               + p_("M -290 0 H 290 M 0 0 V 290", borde=40, color="#3a2212") + c_(0, 0, 66, "#d8a648", 9) + "</g></g>")
    sacude = transforma("translate", [0, 0.12, 0.26, 0.4, 0.56], ["0 0", "-26 10", "18 -8", "-8 4", "0 0"], dur)
    return Plano(u, dur, capas(f_, m), actores=[(a, enc, sacude)], delante=volante,
                 atmosfera=destello(0.12, dur, "#ffd27a", 0.55) + grado(),
                 rotulos=[rotulo("TOMMY ANGELO", 372, 80, "#ffffff", "#8a4a14", t=0.35)],
                 mover=transforma("scale", [0, dur], ["1", "1"], dur), foco=(512, 700), vineta=0.74, t_foto=2.4)


def S002():
    """Gran general: Lost Heaven bajo la lluvia, 1930, con la ley seca haciendo de las suyas."""
    u, dur = "S002", DUR["S002"]
    f_, m = calle(u, 940, 8)
    cartel = (p_("M 250 520 V 590 M 774 520 V 590", borde=16)
              + r_(150, 262, 724, 270, "#e9d6a8", 11, 14) + r_(172, 284, 680, 226, "none", 5, 8)
              + t_(512, 386, "LOST HEAVEN", 86, "#3a1c0c", ancho=620)
              + p_("M 210 408 H 814", borde=7, color="#8a2a1c")
              + t_(512, 494, "1930", 90, "#8a2a1c", ancho=240))
    f_ += f'<g>{entra(0.1, 0, -60, dur, 0.6)}{cartel}</g>'
    f_ += brillo(f"{u}cl", 512, 560, 440, 80, AMBAR, 0.5)
    puerta = (r_(20, 640, 250, 300, "#2a160c", 9, 8) + r_(120, 700, 110, 240, "#ffb23e", 7, 6)
              + neon(f"{u}bn", 190, 680, "BAR", 62, "#ff5a3a", 150)
              + r_(750, 640, 260, 300, "#2a160c", 9, 8) + r_(786, 720, 190, 130, "#ffc560", 7, 6)
              + neon(f"{u}ho", 832, 696, "HOTEL", 52, "#ffc23a", 180, 2.9))
    far = mueve(coche30(f"{u}c2", 0, 0, 0.5, "#4a1c16", gira=True, voltear=True), [0, dur],
                ["1020 990", "170 990"], dur, "0.2 0.3 0.7 0.8")
    cerca = mueve(coche30(f"{u}tx", 0, 0, 0.82, TAXI, taxi=True), [0, 0.1, 2.4, dur],
                  ["-300 1150", "-300 1150", "370 1150", "400 1150"], dur, "0.16 0.7 0.3 1")
    alza = POSES["de_pie"].con(brazo_b=((60, 40), (170, 30)), mano_b="puno", cabeza_baja=6)
    baja = alza.con(brazo_b=((24, 46), (10, 80)), torso=14)
    poli = Actor(SICARIO.con(nombre="guardia", color="#2b3448", pantalon="#222a3c",
                             accesorios=("fedora_negro", "faldon")), alza, Vista(giro=-34), "desprecio",
                 parpadeos=(), claves=[(0.5, {}), (0.75, {"pose": baja}), (1.3, {"pose": alza}), (1.55, {"pose": baja}),
                                       (2.1, {"pose": alza}), (2.35, {"pose": baja})])
    barril = ('<g transform="translate(720 1215)">' + sombra_suelo(0, 0, 90)
              + p_("M -62 -150 Q -90 -75 -62 0 H 62 Q 90 -75 62 -150 Z", "#8a5226", 9)
              + p_("M -74 -112 H 74 M -76 -40 H 76", borde=14, color="#3a3634")
              + r_(-70, -102, 140, 50, CREMA, 6, 6)
              + t_(0, -65, "LICOR", 36, "#8a1c18", ancho=112) + p_("M -30 -150 L -6 -126 L -22 -112 L 8 -96", borde=9)
              + "</g>")
    pe = Encuadre(850, 1205, 0.5)
    ts, sitio, giro = [], [], []
    for t, est in poli.estados():
        mx, my = pe.punto(poli.esqueleto(est).marca("mano_b"))
        ts.append(t)
        sitio.append(f"{f(mx)} {f(my)}")
        giro.append(-52 if est["pose"].torso < 10 else -150)
    hoja = (p_("M 0 0 L 130 0", borde=22) + p_("M 0 0 L 130 0", borde=11, color="#b97a3a")
            + p_("M 112 -10 L 152 -16 Q 176 -52 146 -62 L 108 -50 Z", "#c9ced6", 7))
    hacha = (f'<g>{transforma("translate", ts, sitio, dur)}<g>{transforma("rotate", ts, giro, dur)}{hoja}</g></g>')
    vertido = ('<ellipse cx="650" cy="1228" rx="10" ry="4" fill="#c98a2a" opacity="0.85">'
               f'{anima("rx", [0, 0.6, 2.6], [10, 10, 130], dur)}{anima("ry", [0, 0.6, 2.6], [4, 4, 24], dur)}</ellipse>')
    return Plano(u, dur, capas(f_, m + puerta), detras=far,
                 actores=[(poli, pe)], delante=cerca + hacha + vertido + barril, atmosfera=agua(2, 1050, 130) + grado(), foco=(512, 700),
                 vineta=0.7, t_foto=2.6)


def S003():
    """Americano contrapicado: el taxista honrado saluda con la gorra junto a su taxi."""
    u, dur = "S003", DUR["S003"]
    f_, m = calle(u, 930, 17, faroles=False)
    m += (p_("M 150 1000 V 300", borde=20, color="#0c0806") + brillo(f"{u}fl", 150, 290, 260, 240, AMBAR, 0.95)
          + p_("M 120 310 L 106 250 H 194 L 180 310 Z", "#ffe3a0", 8)
          + r_(104, 372, 152, 104, "#e9d6a8", 9, 10) + t_(180, 414, "PARADA", 30, "#3a1c0c", ancho=122)
          + t_(180, 456, "TAXI", 40, "#8a2a1c", ancho=100))
    m += coche30(f"{u}tx", 690, 1110, 1.02, TAXI, taxi=True, gira=False, voltear=True)
    base = POSES["de_pie"].con(cabeza_baja=2)
    saluda = base.con(brazo_b=((88, 26), (196, 30)), mano_b="sujeta", cabeza_ladeo=7, cabeza_baja=6)
    a = Actor(TOMMY, base, Vista(giro=14, picado=-10), "feliz", borde=AMBAR, luz=-1, parpadeos=(0.7, 2.5),
              claves=[(0.3, {}), (0.95, {"pose": saluda}), (1.7, {}), (2.1, {"pose": saluda.con(cabeza_baja=16),
                      "expresion": SONRIE}), (2.6, {}), (3.2, {"pose": base.con(brazo_b=((20, 30), (30, 80)),
                      mano_b="abierta"), "expresion": "feliz"})])
    enc = encuadrar("americano", a.esqueleto(), x=360, ajuste=0.9, dy=130)
    return Plano(u, dur, capas(f_, m), actores=[(a, enc, entra(0.0, -90, 0, dur, 0.55))],
                 atmosfera=agua(3, 1100, 80) + grado(), foco=(430, 640), vineta=0.66, t_foto=1.5)


def S004():
    """General: dos hombres de traje, heridos, se lanzan al taxi; Tommy se vuelve sobresaltado."""
    u, dur = "S004", DUR["S004"]
    f_, m = calle(u, 870, 29)
    cab = busto(f"{u}tm", TOMMY, 84, -262, 0.42, "sorpresa", -0.7, (-0.9, 0.0))
    puerta = ('<g transform="translate(590 1070) scale(0.95)">'
              + p_("M -250 -130 L -330 -150 L -326 -372 L -252 -350 Z", TAXI, 10)
              + p_("M -310 -340 L -268 -330 L -268 -230 L -312 -236 Z", "#2a1c14", 7) + "</g>")
    taxi = f'<g>{transforma("translate", [0, 1.1, 1.2, 1.35, 1.55], ["0 0", "0 0", "0 14", "0 -6", "0 0"], dur)}' \
        + coche30(f"{u}tx", 590, 1070, 0.95, TAXI, taxi=True, gira=False, dentro=cab) + puerta + "</g>"
    herido = Pose(brazo_a=((8, 36), (-70, 62)), brazo_b=((14, -40), (20, 10)), mano_a="abierta", mano_b="puno",
                  pierna_a=((4, -28), (3, -84)), pierna_b=((4, 46), (3, -6)), torso=22, cabeza_baja=4)
    otro = herido.con(pierna_a=herido.pierna_b, pierna_b=herido.pierna_a)
    paulie = Actor(PAULIE_SOMBRERO, herido, Vista(giro=62), "dolor", borde=AMBAR, luz=1, parpadeos=(),
                   claves=[(0.3, {"pose": otro}), (0.6, {"pose": herido}), (0.9, {"pose": otro}),
                           (1.2, {"pose": herido.con(torso=34, cabeza_baja=-14)})])
    sam = Actor(SAM, otro, Vista(giro=52), "dolor", borde=AMBAR, luz=1, parpadeos=(),
                claves=[(0.45, {"pose": herido}), (0.9, {"pose": otro}), (1.4, {"pose": herido}),
                        (1.9, {"pose": herido.con(torso=12, cabeza_giro=-56), "expresion": "miedo",
                               "mirada": (-0.9, 0.0)})])
    corre = lambda t, dx: transforma("translate", [0, t], [f"{dx} 0", "0 0"], dur, "0.3 0.5 0.4 1")
    return Plano(u, dur, capas(f_, m), detras=taxi,
                 actores=[(sam, Encuadre(182, 1225, 0.8), corre(1.5, -330)),
                          (paulie, Encuadre(350, 1235, 0.66), corre(1.1, -420))],
                 delante="".join(aparece(p_(f"M {x} {y} l -30 -30 M {x + 32} {y - 16} l -6 -44 M {x - 16} {y + 34} l -44 -6",
                                            borde=11, color="#fff0b0"), t, dur) for x, y, t in
                                 ((92, 870, 1.5), (318, 950, 1.2))),
                 atmosfera=agua(4, 1100, 110) + grado(), foco=(420, 760), vineta=0.68, t_foto=2.3)


def S005():
    """Picado de persecución: el taxi huye y detrás los sicarios disparan desde un coche negro."""
    u, dur = "S005", DUR["S005"]
    f_ = lienzo(u, "#120b08", "#2a190d", "#160e09")
    f_ += escenarios.edificios(520, 41, 140, 330, "#2a1a10", "#ffb23e", 0.3, ancho=(90, 160), borde=4)
    calzada = (p_("M -200 520 H 1220 V 1750 H -200 Z", "#1c130d", 8) + p_("M -200 520 H 1220", borde=26, color="#5a4028")
               + "".join(reflejo(x, 540, c, 80, 420, 0.4) for x, c in ((110, AMBAR), (520, "#ff6a3a"), (900, AMBAR))))
    rayas = "".join(f'<rect x="{i * 320}" y="880" width="170" height="20" rx="8" fill="#c9a054" opacity="0.6"/>'
                    for i in range(-1, 6))
    rayas = (f'<g>{rayas}<animateTransform attributeName="transform" type="translate" dur="0.3s" '
             f'repeatCount="indefinite" values="0 0;-320 0"/></g>')
    vel = "".join(p_(f"M {x} {y} h {l}", borde=8, color="#ffe3a0", op=0.35)
                  for x, y, l in ((40, 600, 220), (600, 660, 300), (200, 1220, 260), (700, 1300, 220), (-20, 980, 180)))
    vel = f'<g>{vel}{ciclo("translate", ["300 0", "-300 0"], 0.35, curvas="0.2 0.2 0.8 0.8")}</g>'
    t_tiros = (0.25, 0.55, 0.85, 1.45, 1.75, 2.4, 2.7)
    sic = busto(f"{u}s1", SICARIO, -10, -282, 0.46, "furia", 0.6, (0.8, 0))
    negro = (coche30(f"{u}ne", 0, 0, 0.74, "#231c1c", dentro=sic, faros=True))
    tirador = (busto(f"{u}s2", SICARIO2, -10, -340, 0.44, "furia", 0.7, (0.8, 0), 8)
               + p_(capsula((0, -270), 26, (80, -276), 18), SICARIO2.color, 8)
               + thompson(96, -292, -4, 0.82) + fogonazo(f"{u}fg", 262, -306, 66, t_tiros, dur))
    persigue = mueve(negro + tirador, [0, 0.1, 1.6, dur], ["160 800", "160 800", "330 815", "350 810"], dur)
    cab = busto(f"{u}tm", TOMMY, 84, -262, 0.42, "miedo", 0.5, (0.9, 0))
    atras = busto(f"{u}pa", PAULIE_SOMBRERO, -130, -250, 0.36, "miedo", -0.9, (-0.9, 0))
    taxi = coche30(f"{u}tx", 0, 0, 0.8, TAXI, taxi=True, dentro=atras + cab)
    bote = ciclo("translate", ["0 0", "0 -12", "0 0"], 0.28)
    huye = mueve(f"<g>{bote}{taxi}</g>", [0, 0.5, 1.6, dur], ["520 1130", "560 1140", "590 1150", "620 1155"], dur)
    chispas = fogonazo(f"{u}ch", 350, 1010, 30, (0.6, 1.8, 2.75), dur, 0.3)
    escena = f'<g transform="rotate(-7 512 900)">{calzada}{rayas}{vel}{persigue}{huye}{chispas}</g>'
    return Plano(u, dur, capas(f_, escena), atmosfera=agua(5, 1100, 120) + destello(0.25, dur, "#ffd27a", 0.4)
                 + destello(1.45, dur, "#ffd27a", 0.3) + grado(), foco=(512, 860), vineta=0.66, t_foto=1.78)


def S006():
    """Sobre el hombro de Tommy: Don Salieri le mira, le mide y asiente."""
    u, dur = "S006", DUR["S006"]
    f_, m = bar(u, 1060, mostrador=False)
    esc = escenarios.desenfocar(capas(f_, m), u, 4)
    base = POSES["brazos_cruzados"].con(cabeza_baja=8, cabeza_giro=-10)
    sal = Actor(SALIERI, base, Vista(giro=-14), CALCULA, (-0.5, 0.1), borde=AMBAR, luz=-1, parpadeos=(1.6,),
                claves=[(0.5, {}), (1.1, {"pose": base.con(cabeza_baja=20)}), (1.6, {"pose": base.con(cabeza_baja=6)}),
                        (2.4, {"pose": base.con(cabeza_baja=8, cabeza_ladeo=-6), "expresion": "desprecio",
                               "mirada": (-0.8, 0.0)})])
    e_sal = encuadrar("medio", sal.esqueleto(), x=610, ajuste=0.88, dy=175)
    tom = Actor(TOMMY, POSES["de_pie"].con(cabeza_baja=4), Vista(giro=148), "neutral", borde=AMBAR, luz=1,
                parpadeos=(), penumbra=0.25)
    e_tom = Encuadre(215, 1850, 1.45)
    hx, hy = 880, 1070
    mesa = (r_(330, 1150, 860, 60, "#a8622a", 9, 12) + r_(350, 1206, 820, 500, "#3f1f10", 9)
            + p_(f"M {hx - 50} 1140 Q {hx} 1176 {hx + 70} 1140 Z", "#c9b48a", 8)
            + p_(f"M {hx - 30} 1128 L {hx + 76} 1104", borde=28) + p_(f"M {hx - 30} 1128 L {hx + 76} 1104", borde=17, color="#8a5226")
            + c_(hx + 80, 1103, 11, "#ff7a2a", 4) + humo(f"{u}hu", hx + 82, 1090, "#e8d8b8", 6, 420, 3.0, 1.0)
            + botella(1000, 1152, "#8a2a1c", 1.1))
    return Plano(u, dur, esc, actores=[(sal, e_sal), (tom, e_tom, entra(0.0, -110, 30, dur, 0.55))], delante=mesa,
                 atmosfera=grado(), rotulos=[rotulo("DON SALIERI", 340, 84, CREMA, "#6d1a1c", t=0.3)],
                 foco=(600, 640), vineta=0.72, t_foto=2.0)


def S007():
    """Detalle: la mano del anillo empuja un sobre lleno de billetes hacia Tommy."""
    u, dur = "S007", DUR["S007"]
    f_ = lienzo(u, "#2a160a", "#6a3816", "#3a1c0c")
    f_ += "".join(p_(f"M -100 {y} Q 380 {y - 26} 1140 {y + 14}", borde=6, color="#4a260e") for y in range(60, 1600, 112))
    f_ += brillo(f"{u}lz", 512, 640, 640, 640, "#ffbb4a", 0.7)
    cosas = (botella(130, 430, "#8a2a1c", 1.5) + c_(900, 360, 96, "#8a5a2a", 10) + c_(900, 360, 70, "#c9801c")
             + p_("M 862 330 Q 900 300 938 330", borde=12, color="#ffe3a0", op=0.8))
    fajos = "".join(billete(512 + dx, 660 + dy, g, 1.75) for dx, dy, g in ((-74, -92, -16), (6, -112, 2), (86, -88, 17)))
    sobre = (r_(300, 610, 424, 250, "#c9a46a", 10, 14) + p_("M 300 624 L 512 752 L 724 624", borde=9)
             + p_("M 300 852 L 450 724 M 724 852 L 574 724", borde=7) + c_(512, 752, 30, "#8a1c22", 7)
             + t_(512, 764, "S", 34, CREMA))
    mano_s = (mano_grande((724, 560), (1140, 190), "senala", 2.9, -1, SALIERI, angulo=math.radians(137))
              + f'<g transform="translate(668 604) rotate(-43)">' + r_(-14, -30, 28, 56, "#ffd34d", 6, 10)
              + c_(0, -2, 10, ROJO, 4) + "</g>")
    empuja = mueve(fajos + sobre + mano_s, [0, 0.1, 1.2, dur], ["150 -150", "150 -150", "0 0", "-14 14"], dur,
                   "0.3 0.1 0.2 1")
    toma = mueve(mano_grande((262, 1030), (-20, 1440), "abierta", 2.9, -1, TOMMY), [0, 0.8, 1.7, dur],
                 ["-200 260", "-200 260", "20 -90", "34 -110"], dur, "0.3 0.1 0.2 1")
    brilla = "".join(aparece(estrella(x, y, 34, 7, 4, "#fff6cc"), t, dur, 0.1) for x, y, t in
                     ((690, 560, 1.25), (330, 590, 1.6)))
    return Plano(u, dur, capas(f_, cosas), detras=empuja + toma + brilla, atmosfera=grado("#ff9a26", 0.1),
                 foco=(512, 720), vineta=0.72, t_foto=1.9)


def S008():
    """Primer plano: Tommy dice que no con la cabeza y la mano; a mitad, la noche se hace día."""
    u, dur = "S008", DUR["S008"]
    noche = lienzo(u, "#0e0907", "#3a2212", "#8a5220") + escenarios.edificios(1180, 53, 200, 560, "#22150c", "#ffb23e", 0.24)
    dia = (lienzo(u, "#8aa0a0", "#e8c488", "#d89a50", clave="dia") + brillo(f"{u}sol", 860, 420, 380, 380, "#fff0b0", 1)
           + escenarios.edificios(1180, 53, 200, 560, "#9a6a40", "#fff0c0", 0.2, parpadean=0))
    esc = escenarios.desenfocar(capas(noche + aparece(dia, 1.75, dur, 0.5), ""), u, 5)
    no = POSES["de_pie"].con(brazo_b=((52, 46), (178, 46)), mano_b="abierta", cabeza_baja=4)
    a = Actor(TOMMY, POSES["de_pie"], Vista(giro=0), DUDA, borde=AMBAR, luz=1, parpadeos=(0.2,),
              claves=[(0.35, {"pose": no.con(cabeza_giro=-20), "expresion": DUDA}),
                      (0.65, {"pose": no.con(cabeza_giro=20)}), (0.95, {"pose": no.con(cabeza_giro=-16)}),
                      (1.25, {"pose": no.con(cabeza_giro=10)}), (1.55, {"pose": no.con(cabeza_baja=8)}), (2.0, {}),
                      (2.45, {"pose": no.con(cabeza_baja=-2, cabeza_giro=-6), "expresion": DUDA,
                              "mirada": (-0.4, -0.2)})])
    enc = encuadrar("primer", a.esqueleto(), x=500, ajuste=0.8, dy=190)
    return Plano(u, dur, esc, actores=[(a, enc)], atmosfera=grado(), foco=(512, 700), vineta=0.66,
                 mover=transforma("translate", [0, 0.4], ["0 50", "0 0"], dur, "0.16 1 0.3 1"), t_foto=2.6)


def S009():
    """General de día: los rivales revientan el taxi a golpes de bate; Tommy retrocede."""
    u, dur = "S009", DUR["S009"]
    f_ = lienzo(u, "#5a4a3a", "#c9925a", "#e8b878")
    f_ += escenarios.edificios(760, 61, 120, 390, "#9a6a42", "#3a2414", 0.35, ancho=(100, 170), borde=4, parpadean=0)
    m = (p_("M -160 750 H 1184 V 1750 H -160 Z", "#7a5a3c", 8) + p_("M -160 750 H 1184", borde=26, color="#c9a070")
         + "".join(p_(f"M {x} {y} h {l}", borde=7, color="#5a3f28", op=0.6)
                   for x, y, l in ((80, 1220, 200), (500, 1300, 140), (760, 1180, 180), (240, 1020, 90))))
    golpes = (0.55, 1.35, 2.15, 2.95)
    tiemb = transforma("translate", [0] + [t + k for t in golpes for k in (0, 0.06, 0.2)],
                       ["0 0"] + [v for _ in golpes for v in ("0 0", "-16 8", "0 0")], dur)
    taxi = f"<g>{tiemb}" + coche30(f"{u}tx", 470, 965, 0.86, TAXI, taxi=True, gira=False, roto=True) + "</g>"
    m += humo(f"{u}h", 690, 760, "#3a2a22", 8, 440, 2.8, 1.4) + taxi
    arriba = POSES["de_pie"].con(brazo_a=((40, 40), (170, 20)), brazo_b=((60, 30), (196, 20)), mano_a="puno",
                                 mano_b="puno", torso=-6, pierna_a=((12, -12), (8, -16)), pierna_b=((12, 18), (8, 2)))
    abajo = arriba.con(brazo_a=((20, 70), (-10, 84)), brazo_b=((24, 74), (0, 90)), torso=18)
    actores, delante = [], ""
    for i, (p, x, s, giro, t0) in enumerate(((SICARIO, 868, 0.76, -40, 0.55), (SICARIO2, 156, 0.72, 40, 1.35))):
        claves = []
        for t in (t0, t0 + 1.6):
            claves += [(t - 0.2, {"pose": arriba}), (t, {"pose": abajo}), (t + 0.45, {"pose": arriba})]
        a = Actor(p, arriba, Vista(giro=giro), "furia", borde="#ffe0a0", luz=-1 if x > 512 else 1,
                  claves=[c for c in claves if c[0] < dur], parpadeos=())
        e = Encuadre(x, 1060 + i * 10, s)
        actores.append((a, e))
        # el bate sigue a la mano derecha del sicario en cada golpe
        vals, ts = [], []
        for t, est in a.estados():
            esq = a.esqueleto(est)
            mx, my = e.punto(esq.marca("mano_a" if x > 512 else "mano_b"))
            alto = est["pose"].torso < 0
            ang = (-70 if x > 512 else -110) if alto else (122 if x > 512 else 58)
            ts.append(t)
            vals.append((mx, my, ang))
        bate = p_("M -20 0 L 150 0", borde=30) + p_("M -20 0 L 60 0", borde=16, color="#8a5226") \
            + p_("M 50 0 L 150 0", borde=28) + p_("M 50 0 L 150 0", borde=18, color="#b97a3a")
        delante += (f'<g>{transforma("translate", ts, [f"{f(v[0])} {f(v[1])}" for v in vals], dur)}<g>'
                    f'{transforma("rotate", ts, [v[2] for v in vals], dur)}{bate}</g></g>')
    huye = POSES["manos_cabeza"].con(torso=-4, cabeza_giro=-14, pierna_a=((8, -18), (5, -30)),
                                     pierna_b=((8, 24), (5, 6)))
    tom = Actor(TOMMY, POSES["de_pie"], Vista(giro=-8), "sorpresa", borde="#ffe0a0", luz=1, parpadeos=(),
                claves=[(0.55, {}), (1.0, {"pose": huye, "expresion": "miedo"}), (2.2, {}),
                        (2.8, {"pose": huye.con(cabeza_giro=30), "mirada": (0.9, 0.0)})])
    cristales = "".join(
        f'<g opacity="0">{anima("opacity", [0, t, t + 0.05, t + 0.55], [0, 0, 1, 0], dur)}'
        f'<g>{transforma("translate", [0, t, t + 0.55], ["0 0", "0 0", f"{dx} {dy}"], dur, "0.16 1 0.3 1")}'
        f'{estrella(x, y, 30, 9, 5, "#fff3d0", 4)}</g></g>'
        for t in golpes for x, y, dx, dy in ((420, 680, -110, -90), (480, 700, 60, -130), (620, 740, 140, -60)))
    return Plano(u, dur, capas(f_, m), actores=actores + [(tom, Encuadre(512, 1250, 0.72))],
                 delante=delante + cristales, atmosfera=destello(0.55, dur, "#fff0c0", 0.35) + grado(),
                 foco=(512, 760), vineta=0.66, t_foto=1.6)


def S010():
    """Sobre el hombro: Tommy corre hacia la puerta del bar de Salieri, que se abre con su silueta."""
    u, dur = "S010", DUR["S010"]
    f_ = lienzo(u, "#0a0605", "#1c100a", "#4a2a14")
    fachada = (escenarios.ladrillos(u, 90, 120, 844, 880, "#5a2a18", "#2a140c") + r_(90, 120, 844, 880, "none", 10)
               + r_(214, 250, 596, 150, "#1c100a", 10, 16)
               + neon(f"{u}n", 512, 362, "BAR SALIERI", 80, "#ff7a2a", 520)
               + r_(130, 520, 160, 250, "#ffc560", 10, 8) + p_("M 210 520 V 770 M 130 645 H 290", borde=10)
               + r_(734, 520, 160, 250, "#ffc560", 10, 8) + p_("M 814 520 V 770 M 734 645 H 894", borde=10)
               + p_("M 330 476 H 694 L 730 540 H 294 Z", "#2f4a32", 9))
    vano = r_(362, 556, 300, 450, "#ffcf6a", 10) + brillo(f"{u}v", 512, 780, 380, 420, "#ffb23e", 0.8)
    hoja = (f'<g>{transforma("translate", [0, 0.5, 1.4], ["0 0", "0 0", "-262 0"], dur)}'
            + r_(362, 556, 300, 450, "#3a1c0e", 10) + r_(396, 596, 232, 160, "#5a2e16", 7, 8)
            + r_(396, 800, 232, 170, "#5a2e16", 7, 8) + c_(626, 786, 14, "#d8a648", 6) + "</g>")
    cid = f"{u}vano"
    hoja = f'<defs><clipPath id="{cid}"><rect x="362" y="556" width="300" height="450"/></clipPath></defs>' \
        f'<g clip-path="url(#{cid})">{hoja}</g>'
    sal = Actor(SALIERI, POSES["de_pie"].con(brazo_b=((40, 30), (60, 50)), mano_b="abierta"), Vista(giro=0),
                CALCULA, penumbra=0.45, borde="#ffd27a", parpadeos=(), respira=False)
    esc_sal = escribir([rig.figura(sal.esqueleto(), CALCULA, (0, 0), f"{u}sl", 7, -1, None, respira=False)])
    esc_sal = f'<g opacity="0.92" transform="translate(512 996) scale(0.56)">{esc_sal}</g>'
    pelda = (r_(322, 1000, 380, 34, "#a8825a", 8) + r_(286, 1032, 452, 36, "#8a6a48", 8))
    m = fachada + vano + aparece(esc_sal, 0.7, dur, 0.4) + hoja + suelo_mojado(1062) + pelda \
        + reflejo(512, 1100, "#ffc560", 200, 340, 0.55) + reflejo(210, 1090, "#ff7a2a", 80, 260, 0.45)
    corre = POSES["correr"].con(torso=12, cabeza_baja=-6)
    a = Actor(TOMMY, corre, Vista(giro=162), "miedo", borde="#ffb23e", luz=1, parpadeos=(),
              claves=[(0.3, {"pose": corre.espejo()}), (0.6, {"pose": corre}), (0.9, {"pose": corre.espejo()}),
                      (1.2, {"pose": corre}), (1.5, {"pose": corre.espejo()}), (1.8, {"pose": corre}),
                      (2.6, {"pose": POSES["de_pie"].con(cabeza_giro=62, torso=4), "expresion": "miedo",
                             "mirada": (0.9, 0.0)})])
    avanza = (transforma("translate", [0, 2.4], ["-130 130", "0 0"], dur, "0.3 0.4 0.4 1"))
    sombras = "".join(
        f'<g>{transforma("translate", [0, 2.0, 3.2], [f"{d} 0", f"{d} 0", "0 0"], dur, "0.16 1 0.3 1")}'
        + p_(f"M {x - 90} 1600 Q {x - 100} 1180 {x - 30} 1130 Q {x - 60} 1060 {x - 40} 1040 L {x - 90} 1034 "
             f"L {x - 40} 1010 Q {x - 30} 940 {x} 940 Q {x + 30} 940 {x + 40} 1010 L {x + 90} 1034 L {x + 40} 1040 "
             f"Q {x + 60} 1060 {x + 30} 1130 Q {x + 100} 1180 {x + 90} 1600 Z", "#050302", 0) + "</g>"
        for x, d in ((940, 320), (80, -320)))
    return Plano(u, dur, capas(f_, m), actores=[(a, Encuadre(290, 1680, 1.3), avanza)], delante=sombras,
                 atmosfera=agua(10, 1080, 120) + grado(), foco=(512, 700), vineta=0.68, t_foto=1.75)


def S011():
    """Contrapicado: Tommy ya viste el traje y el fedora; Salieri le palmea el hombro; los años pasan."""
    u, dur = "S011", DUR["S011"]
    f_, m = bar(u, 1120, mostrador=False)
    f_ += r_(-160, -200, W + 320, H + 400, "#1c0e06", op=0.25)
    esc = escenarios.desenfocar(capas(f_, m), u, 3)

    def anio(a):
        return (r_(-112, -112, 224, 224, "#f4e8cc", 9, 14) + r_(-112, -112, 224, 62, "#8a2a1c", 9, 14)
                + t_(0, -66, "AÑO", 38, CREMA) + t_(0, 62, a, 84, "#2a160a", ancho=184))
    hojas = ""
    for i, a in enumerate(("1930", "1932", "1935", "1938")):
        hoja = anio(a)
        if i < 3:
            t = 0.5 + i * 0.6
            hoja = (f'<g>{anima("opacity", [0, t, t + 0.5], [1, 1, 0], dur)}'
                    f'<g>{transforma("translate", [0, t, t + 0.5], ["0 0", "0 0", "-190 170"], dur, "0.55 0 0.85 0.4")}'
                    f'<g>{transforma("rotate", [0, t, t + 0.5], [0, 0, -60], dur)}{hoja}</g></g></g>')
        hojas = hoja + hojas
    cal = f'<g transform="translate(206 410) rotate(-5)">{hojas}</g>'
    pose = POSES["de_pie"].con(brazo_a=((18, 8), (-8, 34)), mano_a="puno", cabeza_baja=2,
                               pierna_a=((9, 0), (5, 0)), pierna_b=((9, 0), (5, 0)))
    ala = pose.con(brazo_b=((74, 34), (190, 34)), mano_b="sujeta", cabeza_baja=14, cabeza_ladeo=6)
    a = Actor(TOMMY_TRAJE, pose, Vista(giro=10, picado=-12), "determinacion", borde=AMBAR, luz=1, parpadeos=(1.2,),
              claves=[(0.8, {}), (1.5, {"pose": ala}), (2.4, {}),
                      (3.1, {"pose": pose.con(cabeza_baja=0), "expresion": "desprecio"})])
    enc = encuadrar("contrapicado", a.esqueleto(), x=420, ajuste=0.88, dy=240)
    palma = POSES["de_pie"].con(brazo_a=((62, 30), (96, 42)), mano_a="abierta", cabeza_baja=6, cabeza_giro=-16)
    sal = Actor(SALIERI, POSES["de_pie"], Vista(giro=-20, picado=-10), CALCULA, (-0.6, 0.0), borde="#ff8a3a",
                luz=-1, penumbra=0.12, parpadeos=(3.6,),
                claves=[(1.7, {}), (2.4, {"pose": palma, "expresion": SONRIE}), (2.9, {"pose": palma.con(torso=4)}),
                        (3.3, {"pose": palma})])
    e_sal = encuadrar("contrapicado", sal.esqueleto(), x=772, ajuste=0.8, dy=300)
    return Plano(u, dur, esc, actores=[(sal, e_sal, entra(1.4, 200, 0, dur, 0.6)), (a, enc)],
                 delante=f'<g>{entra(0.0, 0, -60, dur, 0.4)}{cal}</g>', atmosfera=grado(), foco=(470, 640),
                 vineta=0.72, t_foto=3.4)


def S012():
    """Primerísimo de Salieri: la sonrisa se le tuerce y media cara cae en sombra."""
    u, dur = "S012", DUR["S012"]
    f_ = lienzo(u, "#0a0503", "#2a1308", "#4a220c")
    f_ += brillo(f"{u}lz", 180, 500, 560, 660, "#ff9a2a", 0.6)
    f_ += "".join(r_(x, y, 230, 170, "#4a2a14", 9, 8) + p_(f"M {x} {y} l 230 170 M {x + 230} {y} l -230 170", borde=8,
                                                            color="#2a160a")
                  for x, y in ((-40, 1010), (-60, 830), (850, 940), (880, 760), (870, 1120)))
    esc = escenarios.desenfocar(capas(f_, ""), u, 3)
    a = Actor(SALIERI, POSES["de_pie"].con(cabeza_baja=2), Vista(giro=-10), SONRIE, (0.0, 0.0), borde="#ffad3b",
              luz=1, parpadeos=(0.4,),
              claves=[(0.6, {}), (1.5, {"pose": POSES["de_pie"].con(cabeza_baja=12), "expresion": CALCULA}),
                      (2.1, {}), (2.6, {"mirada": (0.9, 0.1)})])
    enc = encuadrar("primerisimo", a.esqueleto(), x=520, ajuste=0.8, dy=170)
    sombra = (f'<g>{anima("opacity", [0, 0.7, 2.0], [0, 0, 0.55], dur)}'
              f'<defs><linearGradient id="{u}so" x1="0" y1="0" x2="1" y2="0"><stop offset="0.45" stop-color="#050200" '
              f'stop-opacity="0"/><stop offset="0.66" stop-color="#050200" stop-opacity="1"/></linearGradient></defs>'
              f'<rect width="{W}" height="{H}" fill="url(#{u}so)"/></g>')
    puro_h = humo(f"{u}hu", 196, 1120, "#e8d0a8", 6, 620, 2.6, 1.3)
    acerca = transforma("scale", [0, dur], ["1", "1"], dur)
    return Plano(u, dur, esc, actores=[(a, enc)], mover=acerca, delante=puro_h, atmosfera=sombra + grado(),
                 foco=(520, 640), vineta=0.78, t_foto=2.3)


def S013():
    """Detalle en picado: bajo las botellas de la caja asoman paquetes de polvo blanco."""
    u, dur = "S013", DUR["S013"]
    f_ = lienzo(u, "#120a05", "#2a180b", "#140b05")
    f_ += "".join(p_(f"M -100 {y} L 1140 {y - 50}", borde=7, color="#3a220e") for y in range(100, 1700, 170))
    f_ += brillo(f"{u}lz", 512, 720, 620, 700, "#ffbb4a", 0.6)
    caja = (r_(128, 380, 768, 760, "#8a5a2c", 12, 12) + r_(184, 436, 656, 648, "#2a160a", 10, 6)
            + "".join(p_(f"M {x} {y} h 0.1", borde=22, color="#2a160a") for x in (156, 868) for y in (408, 1112))
            + "".join(p_(f"M {184 + (i * 83) % 610} {460 + (i * 137) % 590} l {46 if i % 2 else -40} 34", borde=6,
                         color="#d8a648", op=0.8) for i in range(40)))
    paq = ""
    for j in range(3):
        for i in range(3):
            x, y = 214 + i * 204, 624 + j * 148
            paq += (r_(x, y, 188, 130, "#f7f3e8", 9, 16) + p_(f"M {x + 94} {y + 4} V {y + 126} M {x + 4} {y + 66} H {x + 184}",
                                                               borde=8, color="#b08a50")
                    + c_(x + 94, y + 66, 17, "#8a1c22", 5))
    botellas = "".join(f'<g transform="translate({x} 650) rotate(180)">{botella(0, 0, "#9a6018", 1.0)}</g>'
                       for x in (260, 360, 670, 770))
    tabla = (r_(204, 620, 620, 470, "#6a4018", 9, 6) + "".join(p_(f"M 204 {y} H 824", borde=7) for y in (736, 854, 972))
             + t_(514, 906, "WHISKY", 92, "#2a160a", ancho=420))
    levanta = (f'<g>{transforma("translate", [0, 0.15, 1.0], ["0 0", "0 0", "70 -760"], dur, "0.4 0 0.2 1")}'
               f'<g>{transforma("rotate", [0, 0.15, 1.0], ["0 514 850", "0 514 850", "16 514 850"], dur)}{tabla}'
               + "</g></g>")
    mano = mueve(mano_grande((640, 1000), (900, 1500), "sujeta", 2.7, 1, TOMMY_SIN), [0, 0.9, 1.6, 2.2, dur],
                 ["360 420", "360 420", "0 0", "34 -60", "40 -70"], dur, "0.3 0.1 0.2 1")
    rnd = random.Random(13)
    polvillo = (p_("M 392 790 Q 500 748 560 820 Q 650 800 640 872 Q 700 930 588 936 Q 520 990 448 930 Q 340 934 392 866 "
                   "Q 346 812 392 790 Z", "#ffffff", 8)
                + p_("M 440 800 l 62 40 l -30 34 l 70 38", borde=9, color="#b08a50")
                + "".join(c_(512 + rnd.uniform(-200, 210), 870 + rnd.uniform(-120, 150), rnd.uniform(4, 12), "#ffffff")
                          for _ in range(46)))
    nubecilla = humo(f"{u}po", 512, 860, "#ffffff", 6, 220, 2.2, 1.0)
    return Plano(u, dur, capas(f_, caja + paq + polvillo + botellas), detras=nubecilla + levanta + mano,
                 atmosfera=grado(), foco=(512, 760), vineta=0.72, t_foto=2.3)


def S014():
    """Americano: Tommy y Paulie atracan el banco; el cajero levanta las manos."""
    u, dur = "S014", DUR["S014"]
    f_, m = marmol(u, 960)
    cajero = Actor(CAJERO, POSES["de_pie"], Vista(giro=0), "sorpresa", parpadeos=(),
                   claves=[(0.3, {}), (0.7, {"pose": POSES["manos_arriba"], "expresion": "miedo"})])
    most = (r_(330, 850, 364, 34, "#8a5a2a", 9, 8) + r_(348, 882, 328, 200, "#5a3418", 9)
            + r_(384, 916, 256, 130, "#6e4220", 6, 8) + t_(512, 1000, "CAJA", 52, "#f2c35a", ancho=150)
            + "".join(p_(f"M {x} 500 V 850", borde=14, color="#3a2410") for x in (340, 424, 600, 684))
            + p_("M 340 500 H 684", borde=18, color="#3a2410"))
    apunta = POSES["apuntar"]
    tom = Actor(TOMMY_TRAJE, POSES["arma_baja"], Vista(giro=34), "determinacion", borde="#ffe0a0", luz=1,
                parpadeos=(2.2,), claves=[(0.15, {}), (0.6, {"pose": apunta.con(cabeza_giro=-6)}), (1.8, {}),
                                          (2.3, {"pose": apunta.con(cabeza_giro=-30), "mirada": (0.0, 0.0)})])
    saco_pose = Pose(brazo_a=((20, 20), (-4, 62)), brazo_b=((66, 20), (150, 30)), mano_a="puno", mano_b="puno",
                     pierna_a=((12, 0), (7, 0)), pierna_b=((12, 0), (7, 0)))
    pau = Actor(PAULIE_SOMBRERO, POSES["de_pie"], Vista(giro=-20), SONRIE, borde="#ffe0a0", luz=-1,
                parpadeos=(1.4,), claves=[(0.2, {}), (0.8, {"pose": saco_pose}), (1.5, {}),
                                          (1.9, {"pose": saco_pose.con(cabeza_ladeo=9, torso=-4)}), (2.4, {}),
                                          (2.8, {"pose": saco_pose})])
    e_t = Encuadre(225, 1290, 0.95)
    e_p = Encuadre(744, 1290, 0.84)
    # la pistola de Tommy va en la mano del actor; el saco de Paulie, en la izquierda
    mx, my = punto(pau, e_p, "mano_b")
    mx = min(mx, 850)
    bolsa = aparece(saco(mx + 6, my + 130, 0.95), 0.75, dur, 0.15)
    lluvia_billetes = "".join(
        f'<g>{transforma("translate", [0, t, dur], [f"{x} -120", f"{x} -120", f"{x + dx} 1500"], dur, "0.3 0.3 0.7 0.7")}'
        f'{billete(0, 0, g, 0.62)}</g>' for x, dx, g, t in ((800, 60, 24, 0.5), (660, -40, -30, 1.0),
                                                            (900, -70, 50, 1.4), (720, 80, -14, 2.0)))
    # el mostrador tapa las piernas del cajero: va con él, antes que los atracadores
    most = aparece(most, 0.0, dur, 0.01)
    return Plano(u, dur, capas(f_, m),
                 actores=[(cajero, Encuadre(512, 1090, 0.62)), (most, None),
                          (tom, e_t, entra(0.0, -150, 0, dur, 0.4)), (pau, e_p, entra(0.1, 170, 0, dur, 0.45))],
                 delante=bolsa + lluvia_billetes, atmosfera=grado(),
                 rotulos=[rotulo("PAULIE", 336, 88, "#ffffff", "#54545e", t=1.0, x=730)],
                 foco=(512, 700), vineta=0.66, t_foto=2.45)


def S015():
    """Picado: el sombrero de Paulie en el suelo del banco y Tommy de rodillas."""
    u, dur = "S015", DUR["S015"]
    f_ = lienzo(u, "#140d09", "#2e2118", "#4a3626")
    suelo = "".join(p_(f"M {f(512 + (x - 512) * 0.35)} -100 L {x} 1700", borde=6, color="#8a6a48", op=0.45)
                    for x in range(-900, 2000, 250))
    suelo += "".join(p_(f"M -100 {y} H 1140", borde=6, color="#8a6a48", op=0.4) for y in (330, 500, 720, 1000, 1360))
    ventana = p_("M 420 -40 L 640 -40 L 1000 1360 L 300 1360 Z", "#ffd27a", op=0.14)
    rejas = p_("M 494 -40 L 540 1360 M 566 -40 L 770 1360 M 420 560 L 830 520", borde=16, color="#140d09", op=0.35)
    billetes = "".join(billete(x, y, g, s) for x, y, g, s in
                       ((180, 900, 24, 0.8), (900, 760, -40, 0.66), (830, 1190, 12, 0.95), (140, 1200, -18, 1.0),
                        (700, 520, 33, 0.5), (300, 560, -8, 0.5), (520, 1270, 46, 0.9)))
    vuela = (f'<g>{transforma("translate", [0, 1.8], ["60 -700", "0 0"], dur, "0.3 0.3 0.4 1")}'
             f'<g>{ciclo("rotate", ["-14 640 960", "14 640 960", "-14 640 960"], 1.1)}{billete(640, 960, 8, 0.8)}</g></g>')
    base = POSES["de_rodillas"].con(cabeza_baja=14, brazo_a=((12, 26), (-10, 46)), brazo_b=((12, 26), (-10, 46)))
    llora = base.con(cabeza_baja=26, torso=14, brazo_a=((14, 34), (-20, 40)))
    a = Actor(TOMMY_TRAJE.con(accesorios=("rayas", "panuelo")), base, Vista(giro=26, picado=22), "tristeza",
              (0.6, 0.7), borde="#ffd27a", luz=1, parpadeos=(0.9,),
              claves=[(0.5, {}), (1.4, {"pose": llora}), (2.1, {}), (2.6, {"pose": llora.con(cabeza_baja=34)})])
    enc = Encuadre(300, 1110, 0.98)
    sombrero = golpe(fedora_suelta(0, 0, 1.1, giro=-9), 680, 1080, 0.05, dur)
    suyo = fedora_suelta(165, 1150, 0.62, "#5a3a22", "#1d120c", 12)
    foco_ = brillo(f"{u}fo", 680, 1060, 270, 170, "#ffd27a", 0.55)
    return Plano(u, dur, capas(f_, suelo + ventana + rejas + billetes + foco_),
                 detras=sombra_suelo(300, 1120, 180, 0.55), actores=[(a, enc)], delante=suyo + sombrero + vuela,
                 atmosfera=polvo(15, 26, "#ffe2a8", 300, 1150, 0.6) + grado("#c87820", 0.18), foco=(620, 960),
                 vineta=0.82, t_foto=2.2)


def S016():
    """Primer plano: Tommy, acorralado; detrás de la persiana cruzan las sombras de la familia; habla."""
    u, dur = "S016", DUR["S016"]
    f_ = pared(u, 1300, "#4a3420", paneles=False)
    cid = f"{u}ven"
    ventana = r_(96, 250, 832, 820, "#d89a3a", 12, 6)

    def sombra(x, s):
        return (f'<g transform="translate({x} 930) scale({s})">'
                + p_("M -170 0 Q -170 -300 -60 -330 Q -100 -380 -86 -420 L -168 -434 Q -100 -446 -84 -450 "
                     "Q -90 -580 0 -580 Q 90 -580 84 -450 Q 100 -446 168 -434 L 86 -420 Q 100 -380 60 -330 "
                     "Q 170 -300 170 200 Z", "#2a1406") + "</g>")
    cruzan = (mueve(sombra(140, 1.05), [0, 0.1, dur], ["-260 0", "-260 0", "70 0"], dur, "0.3 0.3 0.6 1")
              + mueve(sombra(884, 0.96), [0, 0.3, dur], ["260 0", "260 0", "-60 0"], dur, "0.3 0.3 0.6 1"))
    persiana = "".join(r_(96, y, 832, 22, "#3a220e", op=0.75) for y in range(262, 1060, 62))
    ventana += (f'<defs><clipPath id="{cid}"><rect x="96" y="250" width="832" height="820"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})">{cruzan}{persiana}</g>' + r_(96, 250, 832, 820, "none", 22, 6)
                + p_("M 512 250 V 1070", borde=26))
    base = POSES["de_pie"].con(cabeza_baja=8)
    a = Actor(TOMMY_TRAJE, base, Vista(giro=-6), "miedo", (0.8, 0.0), borde=AMBAR, luz=-1, parpadeos=(1.1,),
              claves=[(0.25, {"mirada": (-0.9, 0.0), "pose": base.con(cabeza_giro=-18)}), (0.8, {}),
                      (1.2, {"mirada": (0.9, 0.0), "pose": base.con(cabeza_giro=18)}), (1.55, {}),
                      (2.1, {"mirada": (0.0, 0.2), "pose": base.con(cabeza_baja=16), "expresion": "determinacion"}),
                      (2.35, {"expresion": "sorpresa"}), (2.6, {"expresion": "determinacion"}),
                      (2.85, {"expresion": "sorpresa"})])
    enc = encuadrar("primer", a.esqueleto(), x=500, ajuste=0.8, dy=225)
    micro = (p_("M 812 1420 V 1150 Q 812 1090 740 1080", borde=26) + p_("M 812 1420 V 1150 Q 812 1090 740 1080", borde=12, color="#8a847c")
             + r_(656, 1030, 104, 130, "#565049", 10, 46)
             + "".join(p_(f"M 668 {y} H 748", borde=7, color="#cfc8bc") for y in (1062, 1090, 1118)))
    return Plano(u, dur, capas(f_, ventana), actores=[(a, enc)], delante=micro, atmosfera=grado(),
                 foco=(512, 700), vineta=0.74, t_foto=2.3)


def S017():
    """Medio a dos en comisaría: trato cerrado con el detective Norman bajo la lámpara."""
    u, dur = "S017", DUR["S017"]
    f_ = pared(u, 1100, "#5a4a30", paneles=False)
    f_ += (r_(262, 250, 500, 116, "#1c2430", 10, 12) + t_(512, 334, "POLICÍA", 72, "#f2d27a", ancho=360)
           + r_(60, 430, 250, 330, "#a8875c", 9, 6)
           + "".join(r_(82 + (i % 2) * 112, 452 + (i // 2) * 100, 96, 80, "#e9d6a8", 6, 3) for i in range(6))
           + r_(770, 450, 210, 480, "#4a4a42", 10, 8)
           + "".join(r_(786, 470 + i * 114, 178, 96, "#5e5e54", 6, 6) + p_(f"M 846 {518 + i * 114} h 58", borde=12)
                     for i in range(4)))
    esc = capas(f_, lampara(f"{u}l", 512, 420, 130, 0.8))
    da = POSES["de_pie"].con(brazo_b=((16, 34), (-6, 86)), mano_b="abierta", cabeza_giro=14)
    nor = Actor(DETECTIVE, POSES["de_pie"].con(cabeza_giro=14), Vista(giro=40), "neutral", (0.6, 0.0),
                borde=AMBAR, luz=1, parpadeos=(0.9,),
                claves=[(0.25, {}), (0.85, {"pose": da}), (1.2, {"pose": da.con(cabeza_baja=14)}),
                        (1.5, {"pose": da.con(cabeza_baja=2)}), (1.9, {"expresion": "desprecio"})])
    tom = Actor(TOMMY_TRAJE, POSES["de_pie"].con(cabeza_baja=14, cabeza_giro=-14), Vista(giro=-40), "tristeza",
                (-0.4, 0.4), borde=AMBAR, luz=-1, parpadeos=(2.0,),
                claves=[(0.6, {}), (1.2, {"pose": da.espejo().con(cabeza_giro=-14, cabeza_baja=8),
                                          "expresion": "determinacion", "mirada": (-0.6, 0.0)})])
    e_n = encuadrar("medio", nor.esqueleto(), x=262, ajuste=0.64, dy=330)
    e_t = encuadrar("medio", tom.esqueleto(), x=762, ajuste=0.64, dy=330)
    mesa = (r_(-160, 1120, W + 320, 50, "#8a5a2a", 9, 8) + r_(-160, 1166, W + 320, 500, "#3f2410", 9)
            + p_("M 366 1134 L 632 1126 L 664 1216 L 340 1228 Z", "#c9a46a", 9)
            + t_(502, 1194, "TESTIMONIO", 34, "#2a160a", ancho=240))
    placa = golpe(estrella(0, 0, 62, 34, 7, "#f2c35a", 8) + c_(0, 0, 24, "#ffe39a", 6), 512, 610, 1.25, dur)
    trato = aparece(brillo(f"{u}tr", 512, 940, 190, 170, "#ffd27a", 0.8), 1.2, dur, 0.2)
    return Plano(u, dur, esc, actores=[(nor, e_n, entra(0.0, -100, 0, dur, 0.4)), (tom, e_t, entra(0.1, 100, 0, dur, 0.4))],
                 delante=mesa + trato + placa, atmosfera=grado(), foco=(512, 760), vineta=0.7, t_foto=1.9)


def S018():
    """Detalle: el periódico cae girando sobre la mesa: Salieri, entre rejas."""
    u, dur = "S018", DUR["S018"]
    f_ = lienzo(u, "#2a170a", "#5a3416", "#24130a")
    f_ += "".join(p_(f"M -100 {y} Q 500 {y + 30} 1140 {y - 16}", borde=6, color="#3f220e") for y in range(80, 1600, 130))
    f_ += brillo(f"{u}lz", 420, 620, 640, 700, "#ffbb4a", 0.55)
    foto = (r_(-290, -90, 580, 470, "#8a7a60", 9)
            + f'<defs><clipPath id="{u}fc"><rect x="-290" y="-90" width="580" height="470"/></clipPath></defs>'
            + f'<g clip-path="url(#{u}fc)">' + busto(f"{u}sl", SALIERI, 0, 110, 1.2, "tristeza", 0.0, (0, 0.5))
            + "".join(f'<g>{transforma("translate", [0, 0.75 + i * 0.07, 1.0 + i * 0.07], ["0 -520", "0 -520", "0 0"], dur, "0.55 0 0.85 0.4")}'
                      + p_(f"M {x} -110 V 400", borde=30) + p_(f"M {x} -110 V 400", borde=14, color="#9a948a") + "</g>"
                      for i, x in enumerate((-232, -116, 0, 116, 232)))
            + "</g>" + r_(-290, -90, 580, 470, "none", 10))
    diario = (r_(-346, -402, 724, 880, "#050302", 0, 6, 0.4) + r_(-362, -420, 724, 880, "#e9dcb8", 10, 6)
              + t_(0, -344, "LOST HEAVEN DIARIO", 52, "#2a160a", ancho=640)
              + p_("M -326 -318 H 326 M -326 -304 H 326", borde=6, color="#2a160a")
              + t_(0, -172, "¡SALIERI CAE!", 118, "#8a1c18", ancho=650)
              + foto
              + "".join(p_(f"M {x} {y} h {250 - (y * 3 + x) % 60}", borde=11, color="#6a5a40") for x in (-320, 50)
                        for y in (408, 434)))
    cae = (f'<g transform="translate(512 700)"><g>{transforma("scale", [0, 0.7], [0.15, 1], dur, "0.16 1 0.3 1")}'
           f'<g>{transforma("rotate", [0, 0.7, dur], [-540, -4, -2], dur, "0.16 1 0.3 1")}{diario}</g></g></g>')
    esposas = (p_("M 800 1150 q 80 -30 100 40 q 10 80 -70 80 q -70 -10 -60 -70", borde=30)
               + p_("M 800 1150 q 80 -30 100 40 q 10 80 -70 80 q -70 -10 -60 -70", borde=16, color="#b8b0a0"))
    return Plano(u, dur, capas(f_, esposas), detras=cae, atmosfera=destello(1.2, dur, "#fff0c0", 0.3) + grado(),
                 foco=(512, 640), vineta=0.68, t_foto=2.3)


def S019():
    """Americano cálido: Tommy, su mujer y su hija ante la casa; el buzón estrena apellido."""
    u, dur = "S019", DUR["S019"]
    f_ = lienzo(u, "#c9805a", "#f0b468", "#ffdc9a") + brillo(f"{u}sol", 850, 420, 420, 420, "#fff0b0", 1)
    casa = (p_("M 130 560 L 450 330 L 770 560 Z", "#8a3a24", 11) + r_(176, 556, 548, 370, "#ead2a4", 11)
            + r_(230, 640, 120, 150, "#ffd27a", 9, 6) + p_("M 290 640 V 790 M 230 715 H 350", borde=8)
            + r_(560, 640, 120, 150, "#ffd27a", 9, 6) + p_("M 620 640 V 790 M 560 715 H 680", borde=8)
            + r_(398, 660, 106, 266, "#7a4a24", 9, 6) + c_(484, 800, 9, "#f2c35a", 4)
            + r_(600, 350, 56, 120, "#6a3a28", 9) + humo(f"{u}h", 628, 344, "#f4e4c4", 5, 200, 3.4, 0.8))
    m = casa + r_(-160, 920, W + 320, 800, "#8a8a3a", 8) + p_("M 410 926 L 494 926 L 640 1650 L 250 1650 Z", "#d8b074", 8)
    m += "".join(c_(x, y, 9, c, 4) for x, y, c in ((110, 1180, CREMA), (190, 1240, "#e8734a"), (900, 1210, CREMA),
                                                    (830, 1290, "#f2c35a")))
    buzon = ('<g transform="translate(838 1150)">' + p_("M 0 160 V -40", borde=26) + p_("M 0 160 V -40", borde=14, color="#8a5a2a")
             + p_("M -84 -40 V -110 Q -84 -160 0 -160 Q 84 -160 84 -110 V -40 Z", "#3a5a6a", 10) + "</g>")
    nombre = ('<g transform="translate(838 1060)">'
              + f'<g>{transforma("scale", [0, 1.1, 1.35, 1.6], ["1 1", "1 1", "1 0.02", "1 1"], dur)}'
              + r_(-76, -36, 152, 62, "#f4e8cc", 7, 8)
              + f'<g>{anima("opacity", [0, 1.34, 1.36], [1, 1, 0], dur)}{t_(0, 8, "ANGELO", 30, "#8a1c18", ancho=124)}'
              + p_("M -66 -4 H 66", borde=7, color=TINTA) + "</g>"
              + aparece(t_(0, 8, "SMITH", 32, "#1c3a5a", ancho=118), 1.35, dur, 0.02) + "</g></g>")
    mano_t = POSES["de_pie"].con(brazo_a=((48, 16), (50, 24)), mano_a="abierta", cabeza_giro=-14, cabeza_ladeo=-6)
    tom = Actor(TOMMY_PADRE, POSES["de_pie"], Vista(giro=-6), SONRIE, borde="#fff0b0", luz=1, parpadeos=(1.3,),
                claves=[(0.5, {}), (1.2, {"pose": mano_t, "mirada": (-0.5, 0.3)})])
    sar = Actor(ESPOSA, POSES["de_pie"].con(cabeza_giro=16, cabeza_ladeo=6), Vista(giro=14), SONRIE, (0.5, 0.0),
                borde="#fff0b0", luz=1, parpadeos=(0.6, 2.2),
                claves=[(1.4, {}), (2.0, {"pose": POSES["de_pie"].con(cabeza_giro=20, cabeza_ladeo=12)})])
    saluda = POSES["de_pie"].con(brazo_b=((110, 10), (170, 16)), mano_b="abierta")
    hija = Actor(HIJA, POSES["de_pie"], Vista(giro=0), "feliz", borde="#fff0b0", luz=1, parpadeos=(1.9,),
                 claves=[(0.2, {}), (0.6, {"pose": saluda}), (0.9, {"pose": saluda.con(brazo_b=((100, 10), (140, 16)))}),
                         (1.2, {"pose": saluda}), (1.5, {"pose": saluda.con(brazo_b=((100, 10), (140, 16)))}),
                         (1.8, {"pose": saluda})])
    actores = [(sar, Encuadre(240, 1335, 0.98)), (tom, Encuadre(590, 1345, 1.08)),
               (hija, Encuadre(420, 1360, 0.68), entra(0.0, 0, 40, dur, 0.4))]
    return Plano(u, dur, capas(f_, m), detras="".join(sombra_suelo(x, y, r, 0.35) for x, y, r in
                                                        ((240, 1335, 140), (590, 1345, 170), (420, 1360, 100))),
                 actores=actores, delante=buzon + nombre,
                 atmosfera=polvo(19, 34, "#fff0b8", 300, 1150, 0.7) + grado("#ff9a26", 0.1), foco=(470, 760),
                 vineta=0.55, t_foto=2.2)


def jardin(uid, hz=800):
    f_ = (lienzo(uid, "#7cb4d0", "#cfe4d8", "#ffe9b4") + brillo(f"{uid}sol", 170, 330, 420, 420, "#fff6c8", 1)
          + c_(170, 330, 74, "#fff2b0"))
    for i, (x, y, k) in enumerate(((330, 290, 1.0), (800, 420, 0.8))):
        nube = "".join(c_(x + dx * k, y + dy * k, r * k, "#fffaf0") for dx, dy, r in ((-60, 10, 44), (0, -8, 62), (66, 14, 40)))
        f_ += mueve(nube, [0, 5], ["0 0", f"{40 if i else -40} 0"], 5)
    rnd = random.Random(20)
    f_ += "".join(c_(x, hz - 150 + rnd.randint(-30, 40), rnd.randint(70, 130), "#4f7a3a", 7) for x in range(-40, 1120, 130))
    valla = r_(-160, hz - 118, W + 320, 22, "#f4f0e4", 6) + r_(-160, hz - 40, W + 320, 22, "#f4f0e4", 6)
    for x in range(-140, 1180, 62):
        if 404 < x < 590:
            continue
        valla += p_(f"M {x} {hz + 10} V {hz - 150} L {x + 20} {hz - 178} L {x + 40} {hz - 150} V {hz + 10} Z", "#fbf7ec", 6)
    valla += (p_(f"M 590 {hz + 10} L 660 {hz + 40} V {hz - 130} L 590 {hz - 160} Z", "#fbf7ec", 7)
              + r_(392, hz - 200, 30, 214, "#fbf7ec", 7, 6) + r_(578, hz - 200, 30, 214, "#fbf7ec", 7, 6))
    m = (r_(-160, hz, W + 320, H - hz + 300, "#7a9a3a", 8)
         + p_(f"M 440 {hz + 6} L 560 {hz + 6} L 740 1700 L 300 1700 Z", "#d8b880", 8) + valla)
    for _ in range(60):
        x, y = rnd.uniform(-60, 1080), rnd.uniform(hz + 60, 1500)
        m += p_(f"M {f(x)} {f(y)} l -9 -18 M {f(x)} {f(y)} l 4 -24 M {f(x)} {f(y)} l 14 -15", borde=5, color="#4f6a22")
    m += "".join(c_(x, y, 13, c, 4) + c_(x, y, 4, "#ffd34d") for x, y, c in
                 ((80, hz + 80, "#e8534a"), (130, hz + 110, "#fbf7ec"), (60, hz + 150, "#f2a0b0"),
                  (930, hz + 90, "#fbf7ec"), (975, hz + 130, "#e8534a")))
    return f_, m


def chorro(uid, x, y, dx, dy, alto=150):
    """Agua de la manguera: arco que fluye y gotas donde cae."""
    d = f"M {f(x)} {f(y)} Q {f(x + dx * 0.55)} {f(y - alto)} {f(x + dx)} {f(y + dy)}"
    fluye = ('<animate attributeName="stroke-dashoffset" dur="0.3s" repeatCount="indefinite" values="0;-60"/>')
    return (p_(d, borde=24, color="#8fd0e8", op=0.55)
            + f'<path d="{d}" fill="none" stroke="#e8fbff" stroke-width="10" stroke-linecap="round" '
              f'stroke-dasharray="36 24">{fluye}</path>'
            + salpicaduras(len(uid), y + dy - 10, y + dy + 10, 1) +
            "".join(f'<circle cx="{f(x + dx + a)}" cy="{f(y + dy)}" r="7" fill="#e8fbff">'
                    f'<animate attributeName="cy" dur="{d_}s" repeatCount="indefinite" values="{f(y + dy)};{f(y + dy - 46)};{f(y + dy + 8)}"/>'
                    f'<animate attributeName="cx" dur="{d_}s" repeatCount="indefinite" values="{f(x + dx)};{f(x + dx + a)}"/></circle>'
                    for a, d_ in ((-46, 0.5), (-14, 0.62), (28, 0.55), (58, 0.7))))


def S020():
    """General: mañana de sol, Tommy riega y dos hombres de traje cruzan la puerta de la valla."""
    u, dur = "S020", DUR["S020"]
    f_, m = jardin(u, 780)
    riega = POSES["de_pie"].con(brazo_b=((20, 46), (-6, 80)), brazo_a=((16, 30), (-34, 70)), mano_a="puno",
                                mano_b="sujeta", cabeza_baja=12, cabeza_giro=10)
    a = Actor(TOMMY_VIEJO, riega, Vista(giro=34), SONRIE, (0.4, 0.5), borde="#fff6c8", luz=-1, parpadeos=(1.0, 3.4),
              claves=[(1.0, {"pose": riega.con(torso=4, cabeza_giro=16)}), (2.0, {"pose": riega}),
                      (3.0, {}), (3.6, {"pose": riega.con(cabeza_giro=-30, cabeza_baja=-2), "expresion": "sorpresa",
                                        "mirada": (-0.7, -0.2)})])
    enc = Encuadre(320, 1200, 0.86)
    mx, my = punto(a, enc, "mano_b")
    boq = (p_(f"M {f(mx - 20)} {f(my - 2)} L {f(mx + 62)} {f(my + 6)}", borde=30)
           + p_(f"M {f(mx - 20)} {f(my - 2)} L {f(mx + 62)} {f(my + 6)}", borde=17, color="#d8a648"))
    mang = f"M {f(mx - 16)} {f(my)} C {f(mx - 120)} {f(my + 90)} 420 1240 240 1220 S 0 1180 -140 1260"
    manguera = p_(mang, borde=28) + p_(mang, borde=16, color="#3f8a4a")
    hombres, sombras = [], ""
    for i, (p, x, t) in enumerate(((SICARIO, 640, 0.2), (SICARIO2, 850, 0.45))):
        paso = POSES["caminar"]
        cl = [(t + 0.45 * k, {"pose": paso.espejo() if k % 2 else paso}) for k in range(1, 7)]
        cl.append((t + 3.15, {"pose": POSES["de_pie"].con(cabeza_baja=8)}))
        h = Actor(p.con(color="#22202a" if i == 0 else "#38322c", pantalon="#1c1a20"), paso, Vista(giro=-14),
                  "neutral", claves=[c for c in cl if c[0] < dur], parpadeos=(), penumbra=0.18)
        av = (transforma("translate", [0, t, t + 3.0], ["-50 -190", "-50 -190", "0 0"], dur, "0.3 0.2 0.6 1"))
        esc_ = transforma("translate", [0, dur], ["0 0", "0 0"], dur)
        hombres.append((h, Encuadre(x, 1060 + i * 30, 0.66), av))
        sombras += f'<g>{av}{sombra_suelo(x, 1060 + i * 30, 90, 0.35)}</g>'
    return Plano(u, dur, capas(f_, m), detras=sombras + sombra_suelo(320, 1205, 130, 0.35),
                 actores=hombres + [(a, enc)],
                 delante=manguera + boq + chorro(u, mx + 62, my + 6, 250, 190, 120),
                 atmosfera=polvo(20, 26, "#fff6c8", 300, 1150, 0.7) + grado("#ffb030", 0.12), foco=(470, 760),
                 vineta=0.45, t_foto=3.0)


def S021():
    """Plano medio: llegan sus sombras, a Tommy se le cae la manguera y todo se funde."""
    u, dur = "S021", DUR["S021"]
    f_, m = jardin(u, 900)
    esc = escenarios.desenfocar(capas(f_, m), u, 5)
    riega = POSES["de_pie"].con(brazo_b=((34, 40), (20, 96)), mano_b="sujeta", cabeza_giro=-20, cabeza_baja=2)
    suelta = POSES["de_pie"].con(brazo_b=((24, 10), (12, 18)), mano_b="abierta", cabeza_baja=-2)
    a = Actor(TOMMY_VIEJO, riega, Vista(giro=-8), "sorpresa", (-0.7, -0.2), borde="#fff6c8", luz=-1, parpadeos=(3.2,),
              claves=[(0.9, {}), (1.5, {"pose": riega.con(cabeza_giro=0, cabeza_baja=6), "expresion": DUDA,
                                        "mirada": (0.0, 0.0)}),
                      (1.9, {}), (2.35, {"pose": suelta}), (2.9, {}),
                      (3.6, {"pose": suelta.con(cabeza_baja=12), "expresion": DUDA})])
    enc = Encuadre(500, 1290, 1.18)
    ini = a.esqueleto(a.estados()[0][1])
    mx, my = enc.punto(ini.marca("mano_b"))
    mang = "M 0 0 C -90 100 -230 140 -700 150"
    tubo = p_(mang, borde=32) + p_(mang, borde=19, color="#3f8a4a")
    boq = (p_("M -18 -4 L 74 -10", borde=36) + p_("M -18 -4 L 74 -10", borde=22, color="#d8a648"))
    cae = (f'<g>{transforma("translate", [0, 2.0, 2.65, 2.85, 3.05], [f"{f(mx)} {f(my)}", f"{f(mx)} {f(my)}", f"{f(mx - 150)} 1290", f"{f(mx - 160)} 1240", f"{f(mx - 166)} 1282"], dur, "0.55 0 0.85 0.4")}{tubo}'
           f'<g>{transforma("rotate", [0, 2.0, 2.8], [-14, -14, 24], dur)}{boq}'
           f'<g>{anima("opacity", [0, 2.0, 2.4], [1, 1, 0], dur)}{chorro(u, 74, -10, 190, 130, 130)}</g></g></g>')
    sombras = ""
    for x, d, t in ((138, -300, 0.3), (886, 300, 0.55)):
        sombras += (f'<g>{transforma("translate", [0, t, t + 1.2], [f"{d} 0", f"{d} 0", "0 0"], dur, "0.16 1 0.3 1")}'
                    + p_(f"M {x - 200} 1700 Q {x - 210} 1030 {x - 80} 980 Q {x - 110} 920 {x - 96} 860 "
                         f"L {x - 180} 846 Q {x - 120} 822 {x - 90} 826 Q {x - 100} 700 {x} 696 Q {x + 100} 700 {x + 90} 826 "
                         f"Q {x + 120} 822 {x + 180} 846 L {x + 96} 860 Q {x + 110} 920 {x + 80} 980 "
                         f"Q {x + 210} 1030 {x + 200} 1700 Z", "#0c0806", 0) + "</g>")
    fundido = (f'<rect width="{W}" height="{H}" fill="#050302" opacity="0">'
               f'{anima("opacity", [0, 3.9, dur - 0.3], [0, 0, 0.9], dur)}</rect>')
    return Plano(u, dur, esc, actores=[(a, enc)], delante=cae + sombras,
                 atmosfera=polvo(21, 20, "#fff6c8", 300, 1150, 0.6) + grado("#ffb030", 0.12) + fundido,
                 rotulos=[rotulo("¿Y TÚ?", 326, 108, "#ffffff", "#8a4a14", t=3.3)], foco=(512, 700),
                 vineta=0.6, t_foto=3.85)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ============================================================= hojas reparto

def hoja_personaje(uid):
    fondo = r_(-160, -200, W + 320, H + 400, "#efe4cc")
    sombra = sombra_suelo(512, 1262, 230, 0.2)
    pose, giro, expr = {
        "tommy": (POSES["de_pie"], 12, "neutral"), "salieri": (POSES["brazos_cruzados"], -12, CALCULA),
        "paulie": (POSES["de_pie"].con(brazo_a=((20, 4), (14, 12))), 12, SONRIE),
        "sam": (POSES["de_pie"], -12, "neutral"), "sicarios": (_EMPUNA, 20, "desprecio"),
        "detective": (POSES["brazos_cruzados"], 12, "determinacion"),
    }[uid]
    if uid == "sicarios":
        (a, e), arma = armado(SICARIO, 512, 1250, 1.3, 20, (), 2.0, uid, ang=10, respira=False)
        actores, delante = [(a, e)], arma
    else:
        actor = Actor(REPARTO[uid], pose, Vista(giro=giro), expr, parpadeos=(), respira=False)
        escala = 1.14 if uid == "paulie" else 1.3
        actores, delante = [(actor, Encuadre(512, 1250, escala))], ""
    return Plano(uid, 2.0, capas(fondo + sombra), actores=actores, delante=delante, camara=0, vineta=0.0,
                 t_foto=0.01)


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in REPARTO]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in REPARTO] or ([] if argv else list(REPARTO))
    SALIDA.mkdir(parents=True, exist_ok=True)
    with render.Navegador() as nav, tempfile.TemporaryDirectory() as tmp:
        for uid in hojas:
            svg = Path(tmp) / f"{uid}.svg"
            svg.write_text(hoja_personaje(uid).svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{uid}.png", 0.01)
            print(uid, "ok", flush=True)
        for sid in planos:
            plano = PLANOS[sid]()
            svg = SALIDA / f"{sid}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{sid}.png", plano.foto())
            print(sid, "ok", flush=True)
    hechos = [SALIDA / f"{s}.png" for s in PLANOS if (SALIDA / f"{s}.png").exists()]
    if hechos:
        render.hoja_de_contacto(hechos, SALIDA / "hoja.png", columnas=7, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
