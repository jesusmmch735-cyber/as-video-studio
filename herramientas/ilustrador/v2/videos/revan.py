"""
«La historia de Revan»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/revan.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/revan.py S003 malak hoja

Salida: data/ilustraciones/kotor_la_historia_de_revan/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
"""
import json
import math
import random
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, suave,  # noqa: E402
                     escribir, transforma, ciclo, ciclo_attr, LLEGA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "kotor_la_historia_de_revan"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-03" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r_ = esc._rect
p_ = esc._path
grad = esc._grad
Capas = esc.Capas

AZUL = "#3fb4ff"
ROJO = "#ff3b3b"
AMARILLO = "#ffd92e"
VERDE = "#58e06a"
METAL = "#a3a9b6"
ROJO_CAPA = "#9c2028"
NEGRO = "#23222e"


# ================================================================ reparto

# el protagonista: la misma cara con y sin la máscara
HEROE = Personaje("heroe", piel="#e8b594", pelo=("corto", "#6b4326"), ojos="#4a6a86", superior="republica",
                  color="#b8863c", interior="#3a3f4c", pantalon="#4a4438", zapatos="#2a2019",
                  mandibula="cuadrada", corpulencia=1.06, barba="sombra", accesorios=("republica",))
REVAN = HEROE.con(nombre="revan", superior="sith", color=NEGRO, interior=ROJO_CAPA, pantalon="#1c1b26",
                  zapatos="#14131b", accesorios=("mascara",))
BASTILA = Personaje("bastila", piel="#f3ccb2", pelo=("corto", "#5a3318"), ojos="#4f7590", superior="tunica",
                    color="#86552f", interior="#d9bf94", pantalon="#4a3324", zapatos="#2e1f16",
                    mandibula="fina", corpulencia=0.86, accesorios=("monos", "pestanas"))
MALAK = Personaje("malak", piel="#ded6d2", pelo=("calvo", "#ded6d2"), ojos="#e8b21a", superior="sith",
                  color="#8a2a24", interior="#1b1a24", pantalon="#1c1b26", zapatos="#111018",
                  mandibula="cuadrada", corpulencia=1.24, accesorios=("tatuajes", "mandibula"))
ANCIANO = Personaje("anciano", piel="#e6b999", pelo=("melena", "#d9d6d0"), ojos="#4a5a6a", superior="tunica",
                    color="#a88a62", interior="#e4d6b8", pantalon="#5a4632", zapatos="#33261a",
                    corpulencia=1.04, barba="completa", accesorios=())
MAESTRA = Personaje("maestra", piel="#a8704e", pelo=("engominado", "#1f1512"), ojos="#3a2a1c", superior="tunica",
                    color="#6d5a48", interior="#cbb592", pantalon="#4a3a2c", zapatos="#2a1f16",
                    mandibula="fina", corpulencia=0.9, accesorios=("monos1", "pestanas"))
CALVO = Personaje("calvo", piel="#8fc47a", pelo=("calvo", "#8fc47a"), ojos="#3a2a10", superior="tunica",
                  color="#7a6244", interior="#d8c8a4", pantalon="#4a3a28", zapatos="#2a2016",
                  mandibula="redonda", corpulencia=0.96, accesorios=("orejas",))

# ================================================================ rasgos que la librería no trae

_cabeza_base = cara.cabeza
_pelo_detras_base = cara.pelo_detras
_accesorios_base = cara._accesorios
_torso_base = rig._torso


def _capucha_fondo(psi, o):
    s = math.sin(psi)
    pts = [(-138, 70), (-132, -54), (-78, -136), (4 - 20 * s, -166), (82, -134), (134, -52), (140, 70),
           (96, 126), (-96, 126)]
    return N("path", d=suave(pts), fill=NEGRO, stroke=TINTA, stroke_width=o * 1.3)


def _capucha_frente(psi, o):
    """El borde de la capucha: cúpula por fuera, hueco para la cara por dentro y ribete rojo."""
    s = math.sin(psi)
    cx = 40 * s
    fuera = suave([(-138, 80), (-134, -50), (-80, -138), (cx * 0.4, -172), (82, -136), (136, -48), (140, 80),
                   (104, 124), (60, 130), (86, 40), (80, -44), (cx + 34, -86), (cx, -98), (cx - 34, -86),
                   (-80, -44), (-86, 40), (-60, 130), (-104, 124)], tension=0.75)
    hueco = suave([(-60, 130), (-86, 40), (-80, -44), (cx - 34, -86), (cx, -98), (cx + 34, -86), (80, -44),
                   (86, 40), (60, 130)], cerrado=False, tension=0.75)
    return G(N("path", d=fuera, fill=NEGRO, stroke=TINTA, stroke_width=o * 1.3, stroke_linejoin="round"),
             N("path", d=hueco, fill="none", stroke=ROJO_CAPA, stroke_width=13, stroke_linecap="round"),
             N("path", d=f"M {f(-100)} -30 Q -90 -112 -20 -146", fill="none", stroke="#4a485c",
               stroke_width=9, stroke_linecap="round"))


def mascara_nodo(psi, o, brillo=True):
    """La máscara de metal: placa gris, marcas rojas y visor en T."""
    s = math.sin(psi)
    cx = 52 * s
    k = 0.45 + 0.55 * abs(math.cos(psi))

    def p(x, y):
        return (cx + x * k, y)

    def forma(pts, fill, borde=0.9, t=0.6, **mas):
        return N("path", d=suave([p(*q) for q in pts], tension=t), fill=fill, stroke=TINTA,
                 stroke_width=o * borde, stroke_linejoin="round", **mas)

    placa = [(-62, -66), (0, -86), (62, -66), (76, -18), (66, 40), (42, 88), (0, 112), (-42, 88), (-66, 40),
             (-76, -18)]
    piezas = [
        forma(placa, METAL, 1.3, 0.55),
        forma([(2, -86), (62, -66), (76, -18), (66, 40), (42, 88), (2, 112)], "#848a9a", 0.01, 0.55),
        forma([(-13, -84), (0, -88), (13, -84), (9, -34), (0, -28), (-9, -34)], ROJO_CAPA),
    ]
    for l in (-1, 1):
        piezas.append(forma([(l * 68, -2), (l * 30, 12), (l * 24, 62), (l * 40, 82), (l * 62, 42)],
                            ROJO_CAPA, 0.8, 0.4))
    piezas += [
        forma([(-62, -34), (-22, -28), (0, -22), (22, -28), (62, -34), (58, -8), (18, -2), (10, 8),
               (9, 62), (0, 70), (-9, 62), (-10, 8), (-18, -2), (-58, -8)], "#0b0a14", 0.9, 0.25),
        N("path", d=f"M {f(cx - 54 * k)} -18 L {f(cx - 20 * k)} -13", fill="none", stroke="#ff6a5a",
          stroke_width=6, stroke_linecap="round",
          extra=ciclo_attr("opacity", [1, 0.35, 1], 1.8) if brillo else ""),
        N("path", d=f"M {f(cx + 54 * k)} -18 L {f(cx + 20 * k)} -13", fill="none", stroke="#ff6a5a",
          stroke_width=6, stroke_linecap="round",
          extra=ciclo_attr("opacity", [1, 0.35, 1], 1.8) if brillo else ""),
        N("path", d=f"M {f(cx - 48 * k)} -56 Q {f(cx - 24 * k)} -74 {f(cx - 8 * k)} -74", fill="none",
          stroke="#eef0f6", stroke_width=7, stroke_linecap="round", opacity=0.85),
        N("path", d=f"M {f(cx - 20 * k)} 86 L {f(cx)} 96 L {f(cx + 20 * k)} 86", fill="none", stroke=TINTA,
          stroke_width=o * 0.8, stroke_linecap="round"),
    ]
    return G(*piezas)


def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    ac = p.accesorios
    if "mascara" in ac:
        return G(N("ellipse", cx=0, cy=0, rx=92, ry=112, fill="#100f1a"),
                 mascara_nodo(psi, o), _capucha_frente(psi, o))
    base = _cabeza_base(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)
    if "orejas" in ac:
        orejas = [N("path", d=f"M {l * 90} -20 Q {l * 180} -50 {l * 196} -10 Q {l * 150} 18 {l * 90} 26 Z",
                    fill=p.piel, stroke=TINTA, stroke_width=o) for l in (-1, 1)]
        return G(*orejas, base)
    return base


def _pelo_detras(p, psi):
    ac = p.accesorios
    s = math.sin(psi)
    if "mascara" in ac:
        return _capucha_fondo(psi, 7)
    if "monos" in ac or "monos1" in ac:
        color = p.pelo[1]
        sitios = [(-98, -80), (98, -80)] if "monos" in ac else [(-10, -126)]
        piezas = []
        for x, y in sitios:
            x -= 26 * s
            piezas += [N("circle", cx=x, cy=y, r=43, fill=color, stroke=TINTA, stroke_width=8),
                       N("path", d=f"M {f(x - 22)} {y} Q {f(x)} {y - 30} {f(x + 22)} {y - 4} "
                                   f"Q {f(x)} {y + 24} {f(x - 10)} {y + 2}", fill="none",
                         stroke=claro(color, 0.3), stroke_width=7, stroke_linecap="round")]
        return G(*piezas)
    return _pelo_detras_base(p, psi)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s = math.sin(psi)
    extra = []
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 24 * k
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -20 l {f(lado * 14 * k)} -8 M {f(xo)} -11 l "
                                     f"{f(lado * 14 * k)} -1", fill="none", stroke=TINTA, stroke_width=o * 0.9,
                           stroke_linecap="round", opacity=vis))
    if "monos" in ac:
        # dos mechones sueltos que enmarcan la cara
        for lado in (-1, 1):
            x = lado * 90 + 20 * s
            extra.append(N("path", d=f"M {f(x)} -50 Q {f(x + lado * 22)} 14 {f(x + lado * 2)} 70 "
                                     f"Q {f(x + lado * 6)} 20 {f(x - lado * 18)} -34 Z",
                           fill=p.pelo[1], stroke=TINTA, stroke_width=o * 0.8, stroke_linejoin="round"))
    # al girar la cabeza, tatuajes y mandíbula se desplazan menos y se estrechan para no salirse
    gx, k = 46 * s, 1 - 0.38 * abs(s)
    if "tatuajes" in ac and math.cos(psi) > -0.2:
        def q(x, y):
            return f"{f(gx + x * k)} {y}"
        d = (f"M {q(-8, -104)} L {q(-16, -76)} L {q(-40, -62)} M {q(8, -104)} L {q(16, -76)} L {q(40, -62)} "
             f"M {q(0, -104)} L {q(0, -56)} M {q(-92, -30)} L {q(-70, -44)} L {q(-66, -68)} M {q(92, -30)} "
             f"L {q(70, -44)} L {q(66, -68)} M {q(-90, 8)} L {q(-66, 24)} M {q(90, 8)} L {q(66, 24)}")
        extra.append(N("path", d=d, fill="none", stroke="#4a4f7a", stroke_width=9, stroke_linecap="round",
                       stroke_linejoin="round"))
    if "mandibula" in ac and math.cos(psi) > 0.1:
        def q(x, y):
            return f"{f(gx + x * k)} {y}"
        d = (f"M {q(-82, 34)} Q {q(-40, 52)} {q(-20, 40)} Q {q(0, 34)} {q(20, 40)} Q {q(40, 52)} {q(82, 34)} "
             f"L {q(72, 80)} L {q(40, 112)} Q {q(0, 122)} {q(-40, 112)} L {q(-72, 80)} Z")
        extra += [
            N("path", d=d, fill=METAL, stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
            N("path", d=f"M {q(-34, 66)} L {q(34, 66)} M {q(-28, 82)} L {q(28, 82)} M {q(-20, 97)} L {q(20, 97)}",
              fill="none", stroke="#4b5163", stroke_width=8, stroke_linecap="round"),
            N("path", d=f"M {q(-70, 46)} Q {q(-52, 60)} {q(-46, 90)}", fill="none", stroke="#eef0f6",
              stroke_width=7, stroke_linecap="round"),
            N("circle", cx=gx - 62 * k, cy=62, r=7, fill="#4b5163"),
            N("circle", cx=gx + 62 * k, cy=62, r=7, fill="#4b5163"),
        ]
    return G(_accesorios_base(p, psi, o), *extra)


def _falda(esq, color, o, largo=1.0):
    """Faldón de la túnica: de la cintura a las rodillas, siguiendo las piernas."""
    a = esq.xy(esq._torso((-62 * esq.p.corpulencia, 6, 30)))
    b = esq.xy(esq._torso((62 * esq.p.corpulencia, 6, 30)))
    rodillas = []
    for n in "ab":
        cad, rod = esq.piernas3[n][0], esq.piernas3[n][1]
        q = esq.xy(tuple(c + (r - c) * largo for c, r in zip(cad, rod)))
        rodillas.append(q)
    ra, rb = sorted(rodillas)
    d = (f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])} L {f(rb[0] + 46)} {f(rb[1] + 34)} "
         f"L {f((ra[0] + rb[0]) / 2 + 8)} {f((ra[1] + rb[1]) / 2 + 14)} L {f(ra[0] - 46)} {f(ra[1] + 34)} Z")
    return N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 1.3, stroke_linejoin="round")


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    frente = math.cos(math.radians(esq.vista.giro)) > -0.2
    forma, trazo = rig._forma, rig._trazo
    if p.superior == "republica":
        capas = [base]
        if frente:
            capas += [
                forma(esq, [(196, -0.5), (176, 0), (196, 0.5), (150, 0.24), (134, 0), (150, -0.24)], p.interior, o),
                forma(esq, [(150, -1.0), (146, -0.5), (20, 0.5), (20, 0.86), (44, 0.9)], "#5a3a20", o),
                forma(esq, [(128, 0.36), (130, 0.8), (102, 0.78), (100, 0.38)], p.interior, o),
                trazo(esq, [(122, 0.46), (122, 0.7)], "#e0503a", 8),
                forma(esq, [(14, -1.1), (16, 0), (14, 1.1), (-12, 1.1), (-14, 0), (-12, -1.1)], "#3c2c1e", o),
                forma(esq, [(14, -0.14), (14, 0.14), (-12, 0.14), (-12, -0.14)], "#d6b25a", o),
            ]
        for l in (-1, 1):
            q = esq.xy(esq._torso((l * 74 * p.corpulencia, 168, 4)))
            capas.append(N("ellipse", cx=q[0], cy=q[1], rx=28, ry=19, fill="#6d7486", stroke=TINTA,
                           stroke_width=o * 1.2))
        return G(*capas)
    if p.superior == "tunica":
        capas = [_falda(esq, oscuro(p.color, 0.06), o, 1.05), base]
        if frente:
            capas += [
                forma(esq, [(198, -0.66), (188, 0), (198, 0.66), (130, 0.3), (80, 0), (130, -0.3)], p.interior, o),
                trazo(esq, [(196, -0.72), (130, -0.34), (40, 0.3), (0, 0.4)], oscuro(p.color, 0.35), 17),
                trazo(esq, [(196, 0.72), (130, 0.34), (80, 0)], oscuro(p.color, 0.35), 17),
                forma(esq, [(22, -1.3), (24, 0), (22, 1.3), (-12, 1.3), (-14, 0), (-12, -1.3)], "#3f2b1c", o),
                forma(esq, [(20, -0.14), (20, 0.14), (-10, 0.14), (-10, -0.14)], "#cfa94c", o),
            ]
        return G(*capas)
    if p.superior == "sith":
        capas = [_falda(esq, oscuro(p.color, 0.18) if p.color != NEGRO else "#1d1c27", o, 1.3), base]
        if frente:
            placa = claro(p.color, 0.1)
            capas += [
                forma(esq, [(190, -0.75), (196, 0), (190, 0.75), (112, 0.5), (90, 0), (112, -0.5)], placa, o),
                forma(esq, [(70, -0.5), (76, 0), (70, 0.5), (30, 0.36), (24, 0), (30, -0.36)], p.interior, o),
                forma(esq, [(14, -1.2), (18, 0), (14, 1.2), (-16, 1.2), (-18, 0), (-16, -1.2)], "#4a4e5e", o),
                forma(esq, [(16, -0.16), (16, 0.16), (-16, 0.16), (-16, -0.16)], METAL, o),
                forma(esq, [(14, -0.12), (14, 0.12), (-108, 0.16), (-116, 0), (-108, -0.16)], ROJO_CAPA, o),
            ]
        for l in (-1, 1):
            q = esq.xy(esq._torso((l * 78 * p.corpulencia, 172, 0)))
            capas.append(N("ellipse", cx=q[0], cy=q[1], rx=40, ry=28, fill=claro(p.color, 0.18), stroke=TINTA,
                           stroke_width=o * 1.2))
        return G(*capas)
    return base


cara.cabeza = cabeza
cara.pelo_detras = _pelo_detras
cara._accesorios = _accesorios
rig._torso = _torso
# tres muestras por gesto en vez de cinco: el movimiento es el mismo y el SVG pesa bastante menos
rig.Actor.fotogramas_clave.__defaults__ = (3,)


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def mueve(contenido, tiempos, valores, dur, curvas=LLEGA):
    return g(contenido, transforma("translate", tiempos, valores, dur, curvas))


def escala_en(x, y, contenido, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{transforma("scale", tiempos, valores, dur, curvas)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{contenido}</g></g></g>')


def vaiven(contenido, dx=0, dy=14, periodo=2.4, fase=0.0):
    return g(contenido, ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0"], periodo, fase))


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def destello(t, color="#ffffff", op=0.7, dur=0.4):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" values="0;{op};0" keyTimes="0;0.2;1"/></rect>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def elip(x, y, rx, ry, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} '
            f'opacity="{f(op)}">{extra}</ellipse>')


def grosor(s):
    return max(3.6, min(9.5, 3.0 + s * 2.3)) / s


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes, sombras, hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    arbol = rig.figura(e, expr, mirada, uid, grosor(s), luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def act(uid, actor, enc, dur):
    return Plano(uid, dur)._actor(0, actor, enc)


def silueta(svg, uid, color="#0d0a22", op=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    m = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1700" height="2200" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def holo(svg, uid, op=0.85):
    """Holograma azul: el dibujo en tonos de azul, con líneas de barrido (sin desenfoques)."""
    m = ("0.10 0.20 0.05 0 0.05  0.30 0.55 0.15 0 0.25  0.35 0.65 0.20 0 0.45  0 0 0 1 0")
    return (f'<defs><filter id="{uid}hf" filterUnits="userSpaceOnUse" x="-600" y="-600" width="2300" height="2800" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<pattern id="{uid}lp" width="20" height="14" patternUnits="userSpaceOnUse">'
            f'<rect width="20" height="14" fill="#fff"/><rect y="9" width="20" height="5" fill="#777"/>'
            f'<animateTransform attributeName="patternTransform" type="translate" dur="0.9s" '
            f'repeatCount="indefinite" values="0 0;0 -14"/></pattern>'
            f'<mask id="{uid}lm" maskUnits="userSpaceOnUse" x="-600" y="-600" width="2300" height="2800">'
            f'<rect x="-600" y="-600" width="2300" height="2800" fill="url(#{uid}lp)"/></mask></defs>'
            f'<g opacity="{op}"><g mask="url(#{uid}lm)"><g filter="url(#{uid}hf)">{svg}</g></g></g>')


def capa(actor, enc, color=ROJO_CAPA, forro="#5e1119", vuelo=1.0):
    """Capa que cuelga de los hombros, detrás del actor, ondeando."""
    esq = actor.esqueleto()
    a, b = esq.xy(esq.brazos3["a"][0]), esq.xy(esq.brazos3["b"][0])
    c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    w = 150 * vuelo * actor.personaje.corpulencia
    suelo = -24
    d1 = (f"M {f(c[0] - 80)} {f(c[1] - 26)} L {f(c[0] + 80)} {f(c[1] - 26)} C {f(c[0] + 120)} {f(c[1] + 130)} "
          f"{f(c[0] + w)} {f(suelo - 160)} {f(c[0] + w + 40)} {suelo} Q {f(c[0] + w * .4)} {suelo - 40} "
          f"{f(c[0])} {suelo + 6} Q {f(c[0] - w * .5)} {suelo - 36} {f(c[0] - w - 30)} {suelo} "
          f"C {f(c[0] - w)} {f(suelo - 160)} {f(c[0] - 120)} {f(c[1] + 130)} {f(c[0] - 80)} {f(c[1] - 26)} Z")
    d2 = (f"M {f(c[0] - 80)} {f(c[1] - 26)} L {f(c[0] + 80)} {f(c[1] - 26)} C {f(c[0] + 130)} {f(c[1] + 130)} "
          f"{f(c[0] + w + 30)} {f(suelo - 170)} {f(c[0] + w + 90)} {suelo - 30} Q {f(c[0] + w * .4)} {suelo - 4} "
          f"{f(c[0])} {suelo - 20} Q {f(c[0] - w * .5)} {suelo} {f(c[0] - w + 10)} {suelo + 4} "
          f"C {f(c[0] - w + 20)} {f(suelo - 160)} {f(c[0] - 120)} {f(c[1] + 130)} {f(c[0] - 80)} {f(c[1] - 26)} Z")
    anim = ciclo_attr("d", [d1, d2, d1], 2.2)
    pliegues = (f"M {f(c[0] - 66)} {f(c[1] + 20)} Q {f(c[0] - 104)} {f(c[1] + 200)} {f(c[0] - w * .72)} {suelo - 20} "
                f"M {f(c[0] + 66)} {f(c[1] + 20)} Q {f(c[0] + 104)} {f(c[1] + 200)} {f(c[0] + w * .74)} {suelo - 20}")
    return (f'<g transform="{enc.transform()}"><path d="{d1}" fill="{color}" stroke="{TINTA}" '
            f'stroke-width="{f(grosor(enc.s) * 2)}" stroke-linejoin="round">{anim}</path>'
            f'<path d="{pliegues}" fill="none" stroke="{forro}" stroke-width="22" stroke-linecap="round"/></g>')


def mano_pos(actor, enc, n="b"):
    """Centro del puño en el lienzo (la marca da la muñeca)."""
    esq = actor.esqueleto()
    c, m = esq.xy(esq.brazos3[n][1]), esq.xy(esq.brazos3[n][2])
    largo = math.hypot(m[0] - c[0], m[1] - c[1]) or 1
    return enc.punto((m[0] + (m[0] - c[0]) / largo * 22, m[1] + (m[1] - c[1]) / largo * 22))


def sable(x, y, ang, largo, color, t=0.15, doble=False, a=20, puno=None, s=1.0, respira=True):
    """
    Espada de luz en el lienzo: halo de trazos cada vez más finos y opacos.
    `ang` en grados (-90 = hacia arriba); `puno` = color de piel del puño.
    """
    def hoja(signo, ini):
        x1, x2 = signo * ini, signo * (ini + largo)
        capas = "".join(
            f'<path d="M {f(x1)} 0 H {f(x2)}" stroke="{c}" stroke-width="{f(a * k)}" stroke-linecap="round" '
            f'opacity="{op}"/>'
            for c, k, op in ((color, 4.6, 0.1), (color, 3.0, 0.2), (color, 1.9, 0.45), (color, 1.25, 1),
                             ("#ffffff", 0.55, 1)))
        return (f'<g>{transforma("scale", [0, t, t + 0.35], ["0.02 1", "0.02 1", "1 1"], 4.0, LLEGA)}'
                f'{capas}{ciclo_attr("opacity", [1, 0.86, 1], 0.24)}</g>')

    mitad = a * 2.6 if doble else a * 1.8
    cuerpo = hoja(1, mitad) + (hoja(-1, mitad) if doble else "")
    cuerpo += r_(-mitad, -a * 0.55, mitad * 2, a * 1.1, "#8b91a2", 6, a * 0.3)
    for k in (-0.6, -0.2, 0.6):
        cuerpo += r_(mitad * k - 5, -a * 0.62, 10, a * 1.24, "#3b3f4d")
    out = en(x, y, cuerpo, s, ang)
    if puno:
        out += en(x, y, r_(-25, -30, 50, 60, puno, 6, 20)
                  + p_("M -8 -26 V 6 M 9 -26 V 6", borde=4, color=oscuro(puno, 0.35)), s, ang)
    return vaiven(out, 0, 4, 2.6) if respira else out


# ---------------------------------------------------------------- fondos y objetos

def cielo(uid, paradas, y1=H + 200):
    return grad(f"{uid}cielo", paradas) + r_(-160, -200, W + 320, y1 + 200, f"url(#{uid}cielo)")


def estrellas(semilla, n=140, y0=-100, y1=1500, brillan=18):
    rnd = random.Random(semilla)
    out = []
    for i in range(n):
        x, y = rnd.uniform(-100, W + 100), rnd.uniform(y0, y1)
        rad = rnd.uniform(1.2, 3.4)
        extra = ciclo_attr("opacity", [1, 0.2, 1], rnd.uniform(1.2, 3), rnd.uniform(0, 2)) if i < brillan else ""
        out.append(circ(x, y, rad * (1.6 if i < brillan else 1), "#ffffff", 0, rnd.uniform(0.4, 0.95), extra))
    return "".join(out)


def planeta(uid, x, y, rad, c1, c2, semilla=2):
    rnd = random.Random(semilla)
    m = "".join(elip(x + rnd.uniform(-rad, rad), y + rnd.uniform(-rad, rad), rnd.uniform(rad * .15, rad * .5),
                     rnd.uniform(rad * .05, rad * .17), "#ffffff", 0, rnd.uniform(0.12, 0.3)) for _ in range(12))
    return (atm.brillo(uid, x, y, rad * 1.35, rad * 1.35, c1, 0.55)
            + grad(f"{uid}pl", [(0, c1), (1, c2)], 1, 1)
            + f'<clipPath id="{uid}plc">{circ(x, y, rad, "#fff")}</clipPath>'
            + circ(x, y, rad, f"url(#{uid}pl)")
            + f'<g clip-path="url(#{uid}plc)">{m}' + circ(x + rad * .45, y + rad * .35, rad * 1.05, "#05041a", 0, 0.45)
            + "</g>" + f'<circle cx="{x}" cy="{y}" r="{rad}" fill="none" stroke="{TINTA}" stroke-width="7"/>')


def sol(uid, x, y, rad):
    """El sol rojo: corona que late y manchas."""
    out = atm.brillo(uid, x, y, rad * 2.3, rad * 2.3, "#ff5a2a", 0.75)
    out += g(atm.brillo(uid + "c", x, y, rad * 1.45, rad * 1.45, "#ffb03a", 0.95),
             ciclo_attr("opacity", [1, 0.7, 1], 1.8))
    out += grad(f"{uid}sol", [(0, "#ffd45a"), (0.55, "#ff6a26"), (1, "#a81b24")], 1, 1)
    out += circ(x, y, rad, f"url(#{uid}sol)", 8)
    rnd = random.Random(int(x))
    for _ in range(16):
        a, d = rnd.uniform(0, 6.28), rnd.uniform(0, rad * 0.8)
        out += elip(x + d * math.cos(a), y + d * math.sin(a), rnd.uniform(14, 46), rnd.uniform(8, 22),
                    rnd.choice(["#ffe07a", "#c4301e"]), 0, 0.55)
    return out


def crucero_sith(x, y, s, giro=0, luces="#ff5a4a"):
    """Nave Sith propia: cuña oscura con dos puntas y motores rojos."""
    d = (p_("M 190 0 L -70 -54 L -150 -92 L -130 -30 L -168 0 L -130 30 L -150 92 L -70 54 Z", "#4c5066", 9)
         + p_("M 190 0 L -70 54 L -150 92 L -130 30 L -168 0 Z", "#353849")
         + p_("M 120 0 L -90 -14 V 14 Z", "#6a6f88", 5) + r_(-96, -38, 46, 20, "#5d6178", 6, 5))
    for i in range(5):
        d += circ(-60 + i * 34, -20 + i * 3, 4.5, luces)
    for yy in (-34, 34):
        d += elip(-164, yy, 34, 12, "#ff7a4a", 0, 0.5) + elip(-152, yy, 14, 9, "#ffd0a0")
    return en(x, y, d, s, giro)


def nave_republica(x, y, s, giro=0):
    """Nave de la República propia: casco claro y alargado, franjas rojas y alas."""
    d = (p_("M -90 -30 L -190 -170 L -110 -176 L 40 -40 Z", "#b9bfcc", 9)
         + p_("M -90 30 L -200 150 L -130 166 L 40 40 Z", "#8e95a6", 9)
         + p_("M -330 -48 Q -100 -84 150 -46 L 330 -10 Q 350 0 330 12 L 150 48 Q -100 84 -330 48 Z", "#d5d9e2", 10)
         + p_("M -330 8 Q -60 30 338 6 L 330 12 L 150 48 Q -100 84 -330 48 Z", "#9aa1b2")
         + p_("M -250 -54 L -220 56 M -190 -62 L -164 66", borde=15, color="#b8352f")
         + p_("M 40 -62 L 110 -96 L 170 -90 L 190 -44 Z", "#c3c8d4", 8))
    for i in range(9):
        d += r_(-130 + i * 40, -14, 18, 12, "#2a3a66", 3, 3)
    for yy in (-30, 30):
        d += elip(-352, yy, 60, 18, "#4fc3ff", 0, 0.55) + elip(-336, yy, 20, 16, "#dff6ff", 0, 1,
                                                              ciclo_attr("rx", [20, 30, 20], 0.5))
    return en(x, y, d, s, giro)


def laser(x0, y0, x1, y1, color, periodo, fase, g_=12):
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    bala = elip(0, 0, g_ * 4, g_ * 0.9, color, 0, 0.35) + elip(0, 0, g_ * 3, g_ * 0.45, color) + elip(
        g_, 0, g_ * 1.4, g_ * 0.2, "#ffffff")
    return (f'<g><animateTransform attributeName="transform" type="translate" dur="{f(periodo)}s" '
            f'begin="{f(-fase)}s" repeatCount="indefinite" values="{x0} {y0};{x1} {y1}"/>'
            f'<g transform="rotate({f(ang)})">{bala}</g></g>')


def bola_fuego(x, y, rad, t, dur, uid):
    rnd = random.Random(int(x + y))
    out = ""
    for k, color in enumerate(("#ff5a1f", "#ffa32b", "#ffe58a")):
        e = 1 - k * 0.27
        pts = []
        for i in range(16):
            a = i * math.pi / 8
            rr = rad * e * (1.0 if i % 2 else rnd.uniform(1.25, 1.55))
            pts.append((rr * math.cos(a), rr * math.sin(a)))
        out += g(f'<path d="{suave(pts, tension=0.6)}" fill="{color}" stroke="{TINTA}" '
                 f'stroke-width="{7 if k == 0 else 0}"/>', ciclo("scale", ["1", "1.1", "0.95", "1"], 0.6, k * 0.2))
    return en(x, y, g(atm.brillo(uid, 0, 0, rad * 2.6, rad * 2.6, "#ffb45a", 0.8) + out,
                      transforma("scale", [0, t, t + 0.4, dur], ["0", "0", "1", "1.22"], dur, LLEGA)))


def forja(uid, x, y, s, dur):
    """La Forja Estelar: núcleo, anillo y tres grandes brazos curvos, con fundición encendida."""
    ori = "#8c93a8"
    out = f'<path d="M -330 0 A 330 100 0 0 1 330 0" fill="none" stroke="{TINTA}" stroke-width="52"/>'
    out += f'<path d="M -330 0 A 330 100 0 0 1 330 0" fill="none" stroke="#565d74" stroke-width="36"/>'
    for giro in (0, 120, 240):
        brazo = (p_("M -40 -60 C -90 -200 -60 -330 70 -420 C 20 -330 10 -200 46 -60 Z", ori, 10)
                 + p_("M -20 -90 C -50 -200 -30 -300 40 -380", borde=10, color="#5a6076")
                 + p_("M -46 -190 H 18 M -48 -260 H 14", borde=9, color="#ffb45a"))
        out += en(0, 0, brazo, 1, giro)
    out += circ(0, 0, 130, "#6c7288", 11) + circ(-16, -16, 100, ori) + circ(0, 0, 66, "#2a2038", 8)
    out += circ(0, 0, 46, "#ffb03a", 0, 1, ciclo_attr("r", [46, 56, 46], 1.2))
    out += atm.brillo(uid, 0, 0, 170, 170, "#ffcf6a", 0.85)
    out += f'<path d="M -330 0 A 330 100 0 0 0 330 0" fill="none" stroke="{TINTA}" stroke-width="56"/>'
    out += f'<path d="M -330 0 A 330 100 0 0 0 330 0" fill="none" stroke="{ori}" stroke-width="40"/>'
    out += (f'<path d="M -330 0 A 330 100 0 0 0 330 0" fill="none" stroke="#ffd27a" stroke-width="10" '
            f'stroke-dasharray="20 44">' + ciclo_attr("stroke-dashoffset", [128, 0], 1.0, curvas="0 0 1 1") + "</path>")
    return en(x, y, out, s, -8)


def mamparo(uid, hz=900, tono="#27304c", alarma=True, semilla=5, ventana=True):
    """Interior de nave: paneles, ojo de buey al espacio y luz de alarma."""
    f_ = cielo(uid, [(0, oscuro(tono, 0.35)), (1, tono)])
    m = ""
    for x in (-150, 190, 720, 1060):
        m += r_(x, -200, 90, hz + 200, oscuro(tono, 0.25), 7)
        m += r_(x + 36, 320, 18, 420, "#ff5a4a" if alarma else "#8fd8ff", 0, 9, ciclo_attr(
            "opacity", [1, 0.2, 1], 0.9, x / 900), 0.9)
    if ventana:
        cid = f"{uid}ojo"
        m += (f'<clipPath id="{cid}">{circ(512, 470, 200, "#fff")}</clipPath>' + circ(512, 470, 232, "#59617c", 10)
              + circ(512, 470, 200, "#060a1e", 8) + f'<g clip-path="url(#{cid})">{estrellas(semilla, 60, 270, 670, 8)}'
              + crucero_sith(0, 0, 0.001) + mueve(crucero_sith(560, 430, 0.55, 165), [0, 3.5], ["80 -10", "-70 20"],
                                                    4.0, "0.3 0.1 0.6 1")
              + laser(700, 420, 300, 560, ROJO, 0.7, 0.2, 7) + laser(720, 500, 300, 380, VERDE, 0.9, 0.5, 7)
              + "</g>" + circ(512, 470, 200, "none", 9))
        for a in range(8):
            m += circ(512 + 216 * math.cos(a * .785), 470 + 216 * math.sin(a * .785), 9, "#2a3048", 4)
    m += r_(-160, hz, W + 320, H, oscuro(tono, 0.45), 8)
    for x in (-500, -120, 260, 512, 764, 1144, 1520):
        m += p_(f"M {512 + (x - 512) * .22} {hz + 4} L {x} {H + 160}", borde=5, color=oscuro(tono, 0.65))
    for y in (hz + 80, hz + 230, hz + 450):
        m += p_(f"M -160 {y} H 1180", borde=5, color=oscuro(tono, 0.65))
    if alarma:
        m += g(atm.brillo(uid, 512, 40, 800, 520, "#ff3a30", 0.55), ciclo_attr("opacity", [1, 0.25, 1], 1.1))
    return Capas(f_, m, atm.polvo(semilla, 18, "#ffd0b0", 260, 1200, 0.6))


def templo(uid, hz=950, semilla=8):
    """Ruinas antiguas: columnas rotas, arco y suelo de losas."""
    f_ = cielo(uid, [(0, "#0b1230"), (0.6, "#1c3a5c"), (1, "#2a5466")]) + estrellas(semilla, 70, -100, 600)
    m = p_(f"M 150 {hz} V 520 Q 512 160 874 520 V {hz} H 790 V 540 Q 512 300 234 540 V {hz} Z", "#3b4a58", 9)
    for x, h, w in ((-60, 760, 150), (120, 420, 90), (810, 520, 96), (950, 800, 150)):
        m += r_(x, hz - h, w, h, "#4c5a66", 9, 6) + p_(f"M {x} {hz - h} l {w * .4} -40 l {w * .3} 26 l {w * .3} -34 "
                                                      f"v 48 Z", "#4c5a66", 8)
        for k in range(1, 4):
            m += p_(f"M {x + w * k / 4} {hz - h + 30} V {hz - 16}", borde=6, color="#33404c")
    m += r_(-160, hz, W + 320, H, "#26333c", 8)
    for y in (hz + 70, hz + 190, hz + 380):
        m += p_(f"M -160 {y} H 1180", borde=5, color="#182028")
    for x in (-300, 100, 512, 924, 1320):
        m += p_(f"M {512 + (x - 512) * .25} {hz + 6} L {x} {H + 100}", borde=5, color="#182028")
    return Capas(f_, m, atm.polvo(semilla, 30, "#aee8ff", 300, 1300, 0.7))


def consejo(uid, hz=880):
    """Sala del consejo: ventanales de atardecer, columnas cálidas y suelo en círculo."""
    f_ = cielo(uid, [(0, "#ffcf7a"), (0.55, "#f08a4a"), (1, "#7a3a3a")])
    rnd = random.Random(3)
    x = -140
    while x < 1180:
        w, h = rnd.randint(60, 120), rnd.randint(100, 330)
        f_ += r_(x, hz - 100 - h, w, h + 100, "#b0624a", 0, 20)
        x += w + 10
    m = p_(f"M -200 -200 H 1220 V 260 Q 512 90 -200 260 Z", "#6e4030", 9)
    for x in (-90, 200, 512 + 170, 990):
        m += r_(x, 150, 80, hz - 150, "#9a5c3c", 9, 8) + r_(x + 14, 190, 16, hz - 230, "#c98452", 0, 8)
        m += r_(x - 18, 150, 116, 46, "#b8764a", 8, 8)
    m += r_(-160, hz, W + 320, H, "#7a4630", 9)
    for rx, ry in ((560, 250), (420, 186), (240, 108)):
        m += f'<ellipse cx="512" cy="{hz + 240}" rx="{rx}" ry="{ry}" fill="none" stroke="#c9905a" stroke-width="12"/>'
    m += atm.brillo(uid, 512, 420, 620, 520, "#fff0c0", 0.5)
    return Capas(f_, m, atm.polvo(7, 34, "#ffe9b8", 250, 1200, 0.8))


def mapa_estelar(uid, cx, cy, s, dur):
    """Holograma azul de estrellas y rutas."""
    rnd = random.Random(17)
    pts = [(rnd.uniform(-240, 240), rnd.uniform(-170, 170)) for _ in range(16)]
    out = atm.brillo(uid, 0, 0, 380, 300, AZUL, 0.55)
    for k in (1.0, 0.66, 0.34):
        out += (f'<ellipse rx="{f(290 * k)}" ry="{f(210 * k)}" fill="none" stroke="#8fe0ff" stroke-width="4" '
                f'stroke-dasharray="26 14" opacity="0.7">'
                + ciclo_attr("stroke-dashoffset", [80, 0], 1.6 + k, curvas="0 0 1 1") + "</ellipse>")
    ruta = [(-210, 110), (-90, 30), (-20, 80), (60, -40), (170, -70)]
    d = "M " + " L ".join(f"{x} {y}" for x, y in ruta)
    out += (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round" '
            f'stroke-dasharray="700" stroke-dashoffset="700"><animate attributeName="stroke-dashoffset" begin="0.3s" '
            f'dur="1.3s" fill="freeze" values="700;0"/></path>')
    for i, (x, y) in enumerate(pts):
        out += circ(x, y, rnd.uniform(5, 11), "#dff8ff", 0, 1, ciclo_attr("opacity", [1, 0.3, 1], rnd.uniform(1, 2.4), i * .17))
    for i, (x, y) in enumerate(ruta):
        out += aparece(circ(x, y, 20, "none", 0, 1) + f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#ffffff" '
                       f'stroke-width="6"/>' + circ(x, y, 9, "#ffffff"), 0.3 + i * 0.26, 0.2)
    out += aparece(atm.brillo(uid + "f", 170, -70, 90, 90, "#ffe070", 0.95) + circ(170, -70, 17, "#ffe070", 4), 1.6, 0.3)
    return en(cx, cy, escala_en(0, 0, out, [0, 0.6], ["0.3", "1"], dur), s)


def mascara_suelta(x, y, s, giro=0, uid="m"):
    """La máscara sola (objeto), a escala de la cabeza."""
    return en(x, y, escribir([mascara_nodo(0.0, 6 / max(1, s) + 2)]), s, giro)


def chispas(semilla, cx, cy, n=18, r0=40, r1=260, color="#fff2a0", t0=0.3, periodo=0.8):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        a = rnd.uniform(0, 6.28)
        x0, y0 = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
        x1, y1 = cx + r1 * math.cos(a), cy + r1 * math.sin(a)
        b = t0 + rnd.uniform(0, periodo)
        out += (f'<circle cx="{f(x0)}" cy="{f(y0)}" r="{f(rnd.uniform(4, 8))}" fill="{color}" opacity="0">'
                f'<animate attributeName="cx" begin="{f(b)}s" dur="{periodo}s" repeatCount="indefinite" values="{f(x0)};{f(x1)}"/>'
                f'<animate attributeName="cy" begin="{f(b)}s" dur="{periodo}s" repeatCount="indefinite" values="{f(y0)};{f(y1)}"/>'
                f'<animate attributeName="opacity" begin="{f(b)}s" dur="{periodo}s" repeatCount="indefinite" values="1;0"/></circle>')
    return out


def sombra(x, y, rx, op=0.5):
    return elip(x, y, rx, rx * 0.14, "#05040f", 0, op)


GUARDIA = POSES["de_pie"].con(brazo_b=((24, 34), (14, 96)), mano_b="puno", brazo_a=((18, 10), (10, 30)),
                              mano_a="puno", pierna_a=((14, 0), (8, 0)), pierna_b=((14, 0), (8, 0)))


# ================================================================ planos

def S001():
    d = DUR["S001"]
    u = "s001"
    f_ = cielo(u, [(0, "#0a1436"), (1, "#1c2a5c")]) + estrellas(1, 90)
    f_ += r_(512, -200, 700, 2000, "#2a060e") + atm.brillo(u, 900, 700, 460, 700, "#ff3030", 0.65) + atm.brillo(
        u + "a", 110, 700, 420, 700, AZUL, 0.55)
    h = Actor(HEROE, POSES["de_pie"].con(cabeza_baja=4), Vista(giro=0), "neutral",
              claves=[(0.35, {}), (0.9, {"expresion": "miedo"}), (2.3, {"expresion": "sorpresa"})],
              parpadeos=(0.25,), borde="#8fd8ff", luz=-1)
    enc = encuadrar("primer", h.esqueleto(), 512, 1.08, 80)
    cuerpo = act(u + "h", h, enc, d)
    # la mitad derecha es Revan: el mismo encuadre, recortado por el centro
    v = Actor(REVAN, POSES["de_pie"].con(cabeza_baja=4), Vista(giro=0), parpadeos=(), borde="#ff5a4a", luz=1)
    rv = act(u + "v", v, enc, d)
    corte = (f'<clipPath id="{u}mit"><rect x="514" y="-100" width="700" height="1800">'
             f'<animate attributeName="x" dur="{f(d)}s" fill="freeze" calcMode="spline" keyTimes="0;0.06;0.34;1" '
             f'keySplines="{SUAVE};{LLEGA};{SUAVE}" values="1100;1100;514;494"/></rect></clipPath>')
    linea = (f'<g><path d="M 514 -100 V 1700" stroke="#ffffff" stroke-width="12"/><path d="M 514 -100 V 1700" '
             f'stroke="{ROJO}" stroke-width="34" opacity="0.4"/><animateTransform attributeName="transform" '
             f'type="translate" dur="{f(d)}s" fill="freeze" calcMode="spline" keyTimes="0;0.06;0.34;1" '
             f'keySplines="{SUAVE};{LLEGA};{SUAVE}" values="590 0;590 0;0 0;-20 0"/></g>')
    delante = escala_en(512, 700, cuerpo + corte + f'<g clip-path="url(#{u}mit)">{r_(-100, -100, 1300, 1800, "#2a060e")}'
                        f'{atm.brillo(u + "b", 760, 700, 420, 640, "#ff3030", 0.75)}{rv}</g>' + linea,
                        [0, d], ["1", "1.07"], d, "0.3 0.1 0.4 1")
    return Plano("S001", d, Capas(f_, "", atm.polvo(1, 30, "#ffb0a0", 250, 1300, 0.8)), delante=delante,
                 rotulos=[rotulo("¿QUIÉN ERES?", 292, 74, t=0.9)], atmosfera=destello(1.05, "#ff4030", 0.5),
                 vineta=0.75, t_foto=d * 0.8)


def S002():
    d = DUR["S002"]
    u = "s002"
    f_ = cielo(u, [(0, "#05071c"), (0.6, "#1a1650"), (1, "#3a1c58")]) + estrellas(2, 200, -100, 1600, 30)
    f_ += planeta(u, 760, 1180, 420, "#5fb0c8", "#1c2c66", 6) + circ(180, 330, 56, "#e6c8a0", 6) + atm.brillo(
        u + "g", 280, 620, 460, 260, "#9a5ac8", 0.4)
    flota = ""
    for i, (x, y, s) in enumerate(((150, 430, 0.34), (420, 380, 0.27), (780, 470, 0.3), (240, 590, 0.46),
                                   (700, 650, 0.55), (880, 330, 0.2), (80, 790, 0.3), (600, 290, 0.17))):
        flota += mueve(crucero_sith(x, y, s, -14), [0, d], ["-90 26", f"{40 + s * 80} {-12 - s * 20}"], d,
                       "0.2 0.3 0.6 1")
    grande = mueve(crucero_sith(470, 900, 1.45, -14), [0, 0.9, d], ["-560 150", "-60 20", "70 -18"], d,
                   f"{LLEGA}".split(";")[0])
    return Plano("S002", d, Capas(f_, flota, ""), delante=grande, vineta=0.65, t_foto=d * 0.7)


def S003():
    d = DUR["S003"]
    u = "s003"
    f_ = cielo(u, [(0, "#120616"), (0.55, "#47101e"), (1, "#8a2420")]) + estrellas(3, 90, -100, 900)
    # la galaxia: espirales de puntos que él tiene bajo la mano
    rnd = random.Random(33)
    gal = atm.brillo(u, 0, 0, 430, 250, "#b08cff", 0.65) + atm.brillo(u + "n", 0, 0, 140, 90, "#fff1cf", 0.95)
    for b in range(3):
        for i in range(70):
            t = i / 70
            a = b * 2.094 + t * 5.0 + rnd.uniform(-0.2, 0.2)
            rr = 30 + 420 * t
            gal += circ(rr * math.cos(a), rr * math.sin(a) * 0.45, rnd.uniform(4, 10) * (1.2 - t * 0.6),
                        rnd.choice(["#ffffff", "#bfe3ff", "#ffd9a0"]))
    # los puntos conquistados se tiñen de rojo
    for i in range(26):
        t = rnd.uniform(0.1, 1)
        a = rnd.uniform(0, 6.28)
        gal += aparece(circ(400 * t * math.cos(a), 400 * t * math.sin(a) * .45, 13, ROJO, 4), 0.3 + i * 0.06, 0.15)
    galaxia = g(gal, ciclo("rotate", ["-4", "4", "-4"], 5))
    v = Actor(REVAN, GUARDIA.con(brazo_a=((40, 30), (62, 66)), mano_a="abierta", brazo_b=((30, 10), (20, 30)),
                                 pierna_a=((16, 0), (10, 0)), pierna_b=((16, 0), (10, 0))),
              Vista(giro=8, picado=-13), claves=[(0.2, {"pose": GUARDIA}), (1.0, {"pose": GUARDIA.con(
                  brazo_a=((62, 34), (96, 70)), mano_a="abierta", brazo_b=((30, 10), (20, 30)),
                  pierna_a=((16, 0), (10, 0)), pierna_b=((16, 0), (10, 0)))})], parpadeos=(), borde="#ff6a5a", luz=1)
    enc = encuadrar("contrapicado", v.esqueleto(), 512, 0.9, 200)
    mx, my = mano_pos(v, enc, "b")
    gx, gy = mano_pos(v, enc, "a")
    cuerpo = (capa(v, enc, vuelo=1.25) + act(u + "v", v, enc, d)
              + sable(mx, my, -86, 420, ROJO, 0.35, a=18, puno="#2a2834")
              + aparece(en(max(270, gx), gy - 120, galaxia, 0.46), 0.5, 0.6))
    return Plano("S003", d, Capas(f_, "", atm.polvo(3, 30, "#ff9a7a", 250, 1300, 0.8)),
                 delante=escala_en(512, 1100, cuerpo, [0, 0.7, d], ["0.9", "1", "1.04"], d),
                 rotulos=[rotulo("DARTH REVAN", 296, 78, caja="#c8323c", t=0.45)], vineta=0.7, t_foto=d * 0.8)


def S004():
    d = DUR["S004"]
    u = "s004"
    cap = mamparo(u, 620, "#3a2844", True, 14, ventana=True)
    suelo_y = 1150
    centro = sombra(512, suelo_y + 6, 180)
    v = Actor(REVAN, POSES["de_rodillas"].con(torso=4, cabeza_baja=-6, brazo_a=((20, 10), (10, 20)),
                                              brazo_b=((20, 10), (10, 20))), Vista(giro=0, picado=18),
              claves=[(0.5, {}), (1.3, {"pose": POSES["de_rodillas"].con(torso=24, cabeza_baja=24, ladeo=9,
                                                                        brazo_a=((12, 30), (-30, 60)),
                                                                        brazo_b=((26, 4), (16, 10)))})], parpadeos=())
    enc = Encuadre(512, suelo_y + 40, 1.14)
    centro += bola_fuego(790, 560, 80, 0.45, d, u + "x") + bola_fuego(220, 640, 56, 0.9, d, u + "y")
    centro += capa(v, enc, vuelo=1.3) + act(u + "v", v, enc, d) + chispas(4, 512, 900, 16, 90, 330, "#ffe29a", 0.5)
    jedis = ""
    for k, (p, x, y, s, giro, col, ang) in enumerate((
            (ANCIANO, 170, 1170, 0.9, 40, AZUL, -46), (MAESTRA, 856, 1160, 0.86, -40, VERDE, -134),
            (CALVO, 512, 730, 0.56, 0, AZUL, -68))):
        j = Actor(p, GUARDIA.con(cabeza_baja=8), Vista(giro=giro, picado=12), "determinacion",
                  parpadeos=(1.2 + k * .3,), fase=k * .6)
        e = Encuadre(x, y, s)
        mx, my = mano_pos(j, e, "b")
        fig = sombra(x, y + 8, 110 * s) + act(f"{u}j{k}", j, e, d) + sable(mx, my, ang, 300 * s, col, 0.2 + k * .12,
                                                                          a=16 * s + 3, puno=p.piel, s=1.0)
        dx = {0: -260, 1: 260, 2: 0}[k]
        jedis_k = mueve(fig, [0, 0.55], [f"{dx} {-220 if k == 2 else 0}", "0 0"], d)
        if k == 2:
            centro = jedis_k + centro
        else:
            jedis += jedis_k
    return Plano("S004", d, cap, delante=centro + jedis, atmosfera=destello(0.45, "#ffffff", 0.75),
                 vineta=0.72, t_foto=d * 0.75)


def S005():
    d = DUR["S005"]
    u = "s005"
    f_ = cielo(u, [(0, "#07122c"), (0.6, "#123a62"), (1, "#0a1c3c")]) + estrellas(5, 50)
    f_ += atm.brillo(u, 512, 520, 620, 620, "#7fd8ff", 0.55)
    for i in range(4):
        f_ += (f'<circle cx="512" cy="640" r="100" fill="none" stroke="#bff0ff" stroke-width="7" opacity="0">'
               f'<animate attributeName="r" begin="{f(i * 0.4 - 0.4)}s" dur="1.6s" repeatCount="indefinite" values="120;640"/>'
               f'<animate attributeName="opacity" begin="{f(i * 0.4 - 0.4)}s" dur="1.6s" repeatCount="indefinite" values="0.8;0"/></circle>')
    h = Actor(HEROE, POSES["de_pie"].con(cabeza_ladeo=6), Vista(giro=0), "dolor",
              claves=[(0.9, {}), (1.9, {"expresion": cara.Expresion(parpado=1.0, ceja_int=-4, boca_ancho=22),
                                        "pose": POSES["de_pie"].con(cabeza_ladeo=-6, cabeza_baja=10)})],
              parpadeos=(), borde="#9ae8ff", luz=1)
    enc = encuadrar("primer", h.esqueleto(), 512, 0.9, 200)
    cara_ = act(u + "h", h, enc, d)
    # la mano de un maestro Jedi que baja sobre la frente
    mano = (p_("M -74 -560 L -96 -180 Q 0 -140 96 -180 L 74 -560 Z", "#a88a62", 11)
            + p_("M -40 -500 L -50 -200", borde=16, color="#7a6244") + r_(-98, -204, 196, 56, "#5a4632", 9, 20))
    for x, largo, ang in ((-62, 120, 16), (-22, 150, 5), (20, 148, -5), (60, 118, -16)):
        mano += en(x, -40, r_(-22, -10, 44, largo, "#e6b999", 9, 22), 1, ang)
    mano += r_(-86, -150, 172, 134, "#e6b999", 9, 54) + en(84, -100, r_(-24, -10, 48, 104, "#e6b999", 9, 24), 1, -44)
    mano = mueve(en(512, 372, atm.brillo(u + "m", 0, 70, 220, 170, "#aef0ff", 0.95) + mano, 0.82),
                 [0, 0.55], ["0 -240", "0 0"], d)
    # los recuerdos se rompen en esquirlas que escapan
    rnd = random.Random(55)
    trozos = ""
    for i in range(16):
        lado = -1 if i % 2 else 1
        x0, y0 = 512 + lado * rnd.uniform(130, 230), rnd.uniform(520, 800)
        x1, y1 = 512 + lado * rnd.uniform(380, 520), y0 - rnd.uniform(60, 420)
        t = 0.45 + i * 0.09
        col = rnd.choice(["#dff6ff", "#8fd8ff", "#ff8a7a"])
        forma = p_("M -30 -22 L 34 -12 L 12 30 Z", col, 6)
        if i % 4 == 0:
            forma = r_(-48, -36, 96, 72, "#bfe8ff", 6, 8) + escribir([mascara_nodo(0, 9, False)]).join(
                ('<g transform="scale(0.26)">', "</g>"))
        trozos += (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="1.6s" fill="freeze" '
                   f'keyTimes="0;0.15;0.75;1" values="0;1;1;0"/><g><animateTransform attributeName="transform" '
                   f'type="translate" begin="{f(t)}s" dur="1.6s" fill="freeze" calcMode="spline" keyTimes="0;1" '
                   f'keySplines="0.3 0.2 0.6 1" values="{f(x0)} {f(y0)};{f(x1)} {f(y1)}"/><g>'
                   f'{ciclo("rotate", ["-25", "25", "-25"], 1.4, i * .1)}{forma}</g></g></g>')
    return Plano("S005", d, Capas(f_, "", atm.polvo(5, 30, "#cff4ff", 250, 1300, 0.9)),
                 delante=cara_ + mano + trozos, vineta=0.78, t_foto=d * 0.55)


def S006():
    d = DUR["S006"]
    u = "s006"
    f_ = cielo(u, [(0, "#0e1a34"), (0.6, "#2c4a74"), (1, "#22385c")])
    m = ""
    for i in range(6):
        x = -130 + i * 230
        m += r_(x, -200, 56, 1200, "#1b2c4e", 6) + r_(x + 80, 300, 100, 600, "#35568a", 5, 20)
    m += r_(-160, 1000, W + 320, 800, "#1a2642", 8)
    h = Actor(HEROE, POSES["de_pie"].con(cabeza_baja=2), Vista(giro=-12), "neutral",
              claves=[(1.2, {}), (1.9, {"pose": POSES["de_pie"].con(brazo_b=((62, 16), (196, 10)), mano_b="abierta",
                                                                   pierna_a=((9, 0), (6, 0)),
                                                                   pierna_b=((9, 0), (6, 0))),
                                        "expresion": "determinacion"})], borde="#9fd0ff")
    enc = encuadrar("medio", h.esqueleto(), 470, 0.86, 330)
    cuerpo = act(u + "h", h, enc, d)
    # la credencial nueva: foto, nombre tachado y sello
    foto = figura(HEROE, POSES["de_pie"], 0, 0, 1.0, u + "f", 0, "neutral", respira=False)
    card = (atm.brillo(u, 512, 420, 520, 270, AZUL, 0.45) + r_(150, 262, 724, 330, "#e9f4ff", 10, 30)
            + r_(150, 262, 724, 76, "#2f5fa8", 8, 30)
            + f'<text x="512" y="319" text-anchor="middle" font-family="Arial Black, Arial" font-size="46" '
              f'fill="#ffffff">REPÚBLICA</text>'
            + r_(190, 366, 180, 196, "#9fc2ee", 7, 14)
            + f'<clipPath id="{u}ft">{r_(190, 366, 180, 196, "#fff", 0, 14)}</clipPath>'
            + f'<g clip-path="url(#{u}ft)">{en(280, 854, foto, 0.66)}</g>'
            + f'<text x="404" y="424" font-family="Arial Black, Arial" font-size="50" fill="{TINTA}">SOLDADO</text>'
            + r_(406, 452, 420, 22, "#8aa0bc", 0, 11) + r_(406, 498, 330, 22, "#8aa0bc", 0, 11))
    sello = (f'<g transform="translate(736 522) rotate(-12)">'
             + aparece(escala_en(0, 0, r_(-112, -42, 224, 84, "none", 0, 14)
                                 + f'<rect x="-112" y="-42" width="224" height="84" rx="14" fill="#fff" stroke="#c8323c" stroke-width="10"/>'
                                 + f'<text y="17" text-anchor="middle" font-family="Arial Black, Arial" font-size="48" fill="#c8323c">NUEVO</text>',
                                 [0, 1.9, 2.15], ["2", "2", "1"], d), 1.9, 0.15) + "</g>")
    card = escala_en(512, 430, card + sello, [0, 0.55], ["0.2", "1"], d)
    return Plano("S006", d, Capas(f_, m, atm.polvo(6, 24, "#cfe4ff", 250, 1300, 0.7)),
                 delante=cuerpo + vaiven(card, 0, 10, 2.8), vineta=0.65, t_foto=d * 0.8)


def S007():
    d = DUR["S007"]
    u = "s007"
    cap = mamparo(u, 1010, "#27304c", True, 7, ventana=False)
    cap.medio += (r_(70, 340, 240, 280, "#1a2038", 9, 30) + r_(96, 366, 188, 228, "#070b20", 5, 20)
                  + estrellas(71, 20, 380, 580, 4).replace('cx="', 'data-x="', 0))
    # litera
    cama = (r_(40, 560, 70, 640, "#59617c", 9, 20) + r_(70, 940, 900, 100, "#6d7694", 10, 24)
            + r_(110, 888, 830, 80, "#cfd6e8", 9, 30) + r_(120, 830, 250, 90, "#eef1f8", 9, 42)
            + r_(110, 1036, 36, 190, "#3a415a", 8) + r_(890, 1036, 36, 190, "#3a415a", 8))
    tumbado = POSES["sentado"].con(torso=-58, cabeza_baja=-4, brazo_a=((14, -20), (6, 10)),
                                   brazo_b=((14, -20), (6, 10)))
    sentado = POSES["sentado"].con(torso=12, cabeza_giro=-38, brazo_b=((44, 34), (172, 20)), mano_b="abierta",
                                   brazo_a=((18, 6), (10, 30)))
    h = Actor(HEROE, tumbado, Vista(giro=58), cara.Expresion(parpado=1.0),
              claves=[(0.3, {}), (0.6, {"expresion": "sorpresa"}), (1.4, {"pose": sentado}),
                      (2.2, {"expresion": "miedo"})], parpadeos=(), borde="#ff8a7a", luz=1)
    enc = Encuadre(450, 1180, 1.42)
    manta = (p_("M 484 930 Q 640 862 940 884 L 956 1180 Q 760 1140 700 1200 Q 600 1170 478 1204 Z", "#8a3a3a", 10)
             + p_("M 530 936 Q 700 890 920 912 M 610 960 Q 590 1070 560 1180 M 780 930 Q 810 1030 800 1140", borde=9,
                  color="#6a2a2c"))
    return Plano("S007", d, cap, delante=cama + act(u + "h", h, enc, d) + manta,
                 atmosfera=destello(0.3, "#ff5040", 0.35) + destello(1.9, "#ff5040", 0.3), vineta=0.72, t_foto=d * 0.8)


def S008():
    d = DUR["S008"]
    u = "s008"
    f_ = cielo(u, [(0, "#06071c"), (0.55, "#201448"), (1, "#3c1a3a")]) + estrellas(8, 170, -100, 1600, 26)
    f_ += planeta(u, 110, 1300, 380, "#c8825a", "#3a1c3c", 9)
    atras = (mueve(crucero_sith(840, 330, 0.62, 150), [0, d], ["70 -20", "-30 14"], d, "0.3 0.2 0.6 1")
             + mueve(crucero_sith(130, 420, 0.38, 24), [0, d], ["-50 0", "26 10"], d, "0.3 0.2 0.6 1")
             + mueve(crucero_sith(850, 1180, 0.45, 205), [0, d], ["40 20", "-20 -6"], d, "0.3 0.2 0.6 1"))
    rayos = (laser(800, 350, 560, 720, ROJO, 0.55, 0.0) + laser(880, 370, 380, 690, ROJO, 0.7, 0.3)
             + laser(150, 440, 380, 700, ROJO, 0.65, 0.15) + laser(840, 1150, 560, 790, VERDE, 0.6, 0.4)
             + laser(400, 720, 40, 300, AZUL, 0.8, 0.2, 9))
    nave = (nave_republica(490, 750, 1.2, 12)
            + bola_fuego(300, 660, 46, 0.15, d, u + "a") + bola_fuego(690, 830, 40, 0.8, d, u + "b")
            + bola_fuego(520, 750, 62, 1.7, d, u + "c")
            + atm.humo(u, 300, 690, "#4a3a52", 6, 360, 2.0, 1.3) + atm.humo(u + "2", 690, 800, "#4a3a52", 5, 300, 1.8))
    nave = g(nave, ciclo("translate", ["0 0", "9 -7", "-7 5", "0 0"], 0.5, curvas="0.4 0 0.6 1"))
    nave = mueve(nave, [0, d], ["-30 -20", "30 26"], d, "0.3 0.1 0.6 1")
    return Plano("S008", d, Capas(f_, atras, atm.polvo(8, 26, "#ffb08a", 300, 1300, 0.9)),
                 delante=nave + rayos, atmosfera=destello(1.7, "#ffc070", 0.55), vineta=0.6, t_foto=d * 0.7)


def S009():
    d = DUR["S009"]
    u = "s009"
    cap = mamparo(u, 940, "#2c4258", False, 9, ventana=False)
    cap.medio += (r_(250, 240, 524, 700, "#1f3044", 9, 40) + atm.brillo(u, 512, 560, 380, 440, "#aee4ff", 0.4)
                  + f'<ellipse cx="512" cy="1150" rx="430" ry="120" fill="none" stroke="#8fd8ff" stroke-width="10" opacity="0.6"/>')
    b = Actor(BASTILA, GUARDIA.con(brazo_b=((34, 14), (38, 84)), brazo_a=((20, 6), (12, 20))), Vista(giro=26),
              "determinacion", parpadeos=(1.1, 2.9), borde="#ffe880", luz=1)
    h = Actor(HEROE, GUARDIA.espejo().con(brazo_a=((34, 14), (40, 84)), torso=5), Vista(giro=-26),
              "neutral", claves=[(1.2, {}), (1.9, {"expresion": "determinacion"})], borde="#9fe0ff", fase=0.8)
    eb = Encuadre(236, 1260, 1.14)
    eh = Encuadre(806, 1260, 1.18)
    bx, by = mano_pos(b, eb, "b")
    hx, hy = mano_pos(h, eh, "a")
    # las hojas suben en aspa: el cruce sale de los dos puños y los dos ángulos
    ang_b, ang_h = -62, -118
    tb, th = math.tan(math.radians(ang_b)), math.tan(math.radians(ang_h))
    cx = (hy - by + tb * bx - th * hx) / (tb - th)
    cruce = (cx, by + tb * (cx - bx))
    largo = math.hypot(cruce[0] - bx, cruce[1] - by) + 150
    cuerpo_b = act(u + "b", b, eb, d) + sable(bx, by, ang_b, largo - 40, AMARILLO, 0.35, True, 17,
                                                 BASTILA.piel)
    cuerpo_h = act(u + "h", h, eh, d) + sable(hx, hy, ang_h, largo, AZUL, 0.9, a=17, puno=HEROE.piel)
    choque = aparece(atm.brillo(u + "ch", cruce[0], cruce[1], 130, 130, "#ffffff", 0.95), 1.35, 0.15) + chispas(
        9, cruce[0], cruce[1], 14, 20, 170, "#fff2a0", 1.3, 0.55)
    return Plano("S009", d, cap, delante=(mueve(cuerpo_b, [0, 0.55], ["-200 0", "0 0"], d)
                                          + mueve(cuerpo_h, [0, 0.7], ["200 0", "0 0"], d) + choque),
                 rotulos=[rotulo("BASTILA", 296, 78, t=0.35, x=330)], vineta=0.62, t_foto=d * 0.8)


def S010():
    d = DUR["S010"]
    u = "s010"
    cap = mamparo(u, 900, "#2c3458", False, 10, ventana=False)
    cap.medio += atm.brillo(u, 512, 560, 620, 520, "#8a7cff", 0.45)
    b = Actor(BASTILA, POSES["de_pie"], Vista(giro=20), "neutral",
              claves=[(1.1, {}), (1.7, {"expresion": "sorpresa", "pose": POSES["manos_arriba"].con(
                  brazo_a=((30, 30), (80, 80)), brazo_b=((12, 4), (8, 14)))})], parpadeos=(0.8,))
    fondo_b = sombra(225, 1010, 100) + act(u + "b", b, Encuadre(225, 1005, 0.8), d)
    h = Actor(HEROE, POSES["de_pie"].con(brazo_b=((20, 40), (30, 60)), mano_b="abierta"), Vista(giro=-14, picado=-9),
              "determinacion", claves=[(0.3, {}), (1.2, {"pose": POSES["de_pie"].con(
                  brazo_b=((66, 40), (112, 52)), mano_b="abierta", brazo_a=((18, 0), (10, 8)), mano_a="puno")}),
                  (2.2, {"expresion": "sorpresa"})], borde="#c8b8ff", luz=1)
    enc = encuadrar("medio", h.esqueleto(), 560, 0.9, 270)
    cosas = ""
    caja = (r_(-70, -60, 140, 120, "#a8823e", 9, 10) + p_("M -70 -60 L 70 60 M 70 -60 L -70 60", borde=8, color="#6a5026"))
    bidon = r_(-48, -70, 96, 140, "#5d7a8c", 9, 26) + p_("M -48 -30 H 48 M -48 30 H 48", borde=8, color="#33475a")
    casco = p_("M -70 30 C -76 -80 76 -80 70 30 Z", "#c6ccd8", 9) + p_("M -44 -6 H 44", borde=16, color="#16101c")
    for i, (obj, x, y, s, giro) in enumerate(((caja, 190, 350, 0.95, -14), (bidon, 830, 420, 1.0, 22),
                                              (casco, 430, 350, 0.95, -20), (caja, 870, 830, 0.7, 30),
                                              (bidon, 640, 320, 0.6, -40))):
        t = 0.35 + i * 0.18
        obj_ = en(0, 0, obj, s, giro)
        sube = mueve(vaiven(g(obj_, ciclo("rotate", ["-9", "9", "-9"], 2.4, i * .4)), 0, 24, 2.0, i * .3),
                     [0, t, t + 0.9], [f"0 {1150 - y}", f"0 {1150 - y}", "0 0"], d)
        halo = aparece(atm.brillo(f"{u}o{i}", 0, 0, 140 * s, 130 * s, "#a8a0ff", 0.75), t + 0.2, 0.4)
        cosas += en(x, y, mueve(halo, [0, t, t + 0.9], [f"0 {1150 - y}", f"0 {1150 - y}", "0 0"], d) + sube)
    mx, my = mano_pos(h, enc, "b")
    onda = aparece(atm.brillo(u + "f", mx, my, 130, 130, "#c8c0ff", 0.9), 1.1, 0.3) + chispas(
        10, mx, my, 12, 40, 190, "#dcd4ff", 1.1, 0.9)
    return Plano("S010", d, cap, delante=fondo_b + cosas + act(u + "h", h, enc, d) + onda,
                 vineta=0.7, t_foto=d * 0.82)


def S011():
    d = DUR["S011"]
    u = "s011"
    cap = templo(u, 1120, 11)
    # la mano del protagonista entra desde abajo y toca la ruta
    manga = (p_("M 180 520 L 36 170 L 168 108 L 420 460 Z", "#b8863c", 12)
             + p_("M 36 170 L 168 108 L 196 160 L 62 224 Z", "#6d7486", 10))
    piel = HEROE.piel
    mano = manga + en(96, 140, r_(-70, -112, 140, 150, piel, 10, 52), 1, -28)
    mano += en(46, 56, r_(-30, -200, 60, 214, piel, 10, 30), 1, -32)
    for x, y in ((104, 34), (142, 56), (168, 90)):
        mano += en(x, y, r_(-27, -54, 54, 100, piel, 10, 27), 1, -26)
    mano += en(24, 140, r_(-28, -110, 56, 128, piel, 10, 28), 1, -66)
    fx, fy = 682, 540
    punta = en(fx + 110, fy + 190, mano)
    punta = mueve(punta, [0, 0.8, d], ["230 420", "0 0", "-14 -16"], d)
    toque = aparece(atm.brillo(u + "t", fx, fy, 120, 120, "#ffffff", 0.95), 0.85, 0.15) + chispas(
        11, fx, fy, 14, 20, 150, "#bff0ff", 0.85, 0.7)
    base = (p_("M 400 1180 L 344 940 H 680 L 624 1180 Z", "#556472", 10) + elip(512, 940, 190, 46, "#6c7d8c", 9)
            + elip(512, 936, 120, 26, "#bff0ff", 0, 1) + p_("M 430 936 L 230 380 H 794 L 594 936 Z", AZUL, op=0.16))
    return Plano("S011", d, cap, delante=base + mapa_estelar(u, 512, 540, 1.18, d) + punta + toque,
                 vineta=0.72, t_foto=d * 0.82)


def _fabricados(u, dur, n=7):
    """Cazas que salen en fila de la Forja."""
    out = ""
    for i in range(n):
        t = i * 0.42 - 0.6
        out += (f'<g><animateTransform attributeName="transform" type="translate" dur="2.9s" begin="{f(t - 2.3)}s" '
                f'repeatCount="indefinite" values="470 760;-160 1190"/>{crucero_sith(0, 0, 0.26, 146)}</g>')
    return out


def S012():
    d = DUR["S012"]
    u = "s012"
    f_ = cielo(u, [(0, "#14050e"), (0.55, "#3c0c18"), (1, "#14060e")]) + estrellas(12, 120, -100, 1600, 20)
    f_ += sol(u, 880, 340, 300)
    est = escala_en(500, 720, forja(u + "f", 500, 720, 0.92, d), [0, d], ["0.88", "1.06"], d, "0.3 0.1 0.4 1")
    frente = (_fabricados(u, d) + mueve(crucero_sith(780, 1120, 0.7, 196), [0, d], ["80 20", "-60 -10"], d,
                                        "0.3 0.2 0.6 1"))
    return Plano("S012", d, Capas(f_, est, atm.polvo(12, 24, "#ffb07a", 300, 1300, 0.9)), delante=frente, vineta=0.6, t_foto=d * 0.7)


def _vision(u, x, y, rad, contenido, t, fase):
    cid = f"{u}vc"
    cuerpo = (atm.brillo(u + "b", x, y, rad * 1.5, rad * 1.5, AZUL, 0.75)
              + f'<clipPath id="{cid}">{circ(x, y, rad, "#fff")}</clipPath>' + circ(x, y, rad, "#0c2a5a")
              + f'<g clip-path="url(#{cid})">{en(x, y, contenido)}</g>'
              + f'<circle cx="{x}" cy="{y}" r="{rad}" fill="none" stroke="#bff0ff" stroke-width="11"/>')
    return vaiven(escala_en(x, y, aparece(cuerpo, t, 0.3), [0, t, t + 0.5], ["0.3", "0.3", "1"], 4.0), 8, 16, 2.6, fase)


def S013():
    d = DUR["S013"]
    u = "s013"
    f_ = cielo(u, [(0, "#04102a"), (0.6, "#0e2850"), (1, "#081430")]) + estrellas(13, 80)
    f_ += atm.brillo(u, 512, 560, 640, 640, "#2a6ac8", 0.55)
    ruina = p_("M -140 90 V -30 Q 0 -150 140 -30 V 90 H 96 V -20 Q 0 -96 -96 -20 V 90 Z", "#8fc8e8", 6) + r_(
        -160, 90, 320, 90, "#5a94bc", 6)
    est = en(0, 0, forja(u + "f", 0, 0, 0.27, d))
    v = figura(REVAN, POSES["de_pie"], 0, 340, 0.75, u + "r", 0, respira=False)
    visiones = (_vision(u + "1", 230, 430, 150, ruina, 0.35, 0.0) + _vision(u + "2", 800, 470, 150, est, 0.75, 0.9)
                + _vision(u + "3", 512, 330, 126, holo(v, u + "h", 1.0), 1.3, 1.6))
    h = Actor(HEROE, POSES["de_pie"].con(cabeza_baja=4, mano_a="abierta", mano_b="abierta"), Vista(giro=0),
              "neutral", claves=[(0.4, {}), (1.1, {"pose": POSES["manos_cabeza"].con(cabeza_baja=6, torso=4),
                                                   "expresion": "miedo"}), (2.3, {"expresion": "dolor"})],
              borde="#8fe0ff", luz=1, parpadeos=())
    enc = encuadrar("medio", h.esqueleto(), 512, 0.98, 320)
    cuerpo = g(act(u + "h", h, enc, d), ciclo("translate", ["0 0", "7 0", "-7 0", "0 0"], 0.3, curvas="0.4 0 0.6 1"))
    return Plano("S013", d, Capas(f_, "", atm.polvo(13, 30, "#aee8ff", 250, 1300, 0.9)),
                 delante=visiones + cuerpo, atmosfera=destello(1.3, "#9ae0ff", 0.4), vineta=0.75, t_foto=d * 0.8)


def S014():
    d = DUR["S014"]
    u = "s014"
    f_ = cielo(u, [(0, "#1a0510"), (0.6, "#4a0d18"), (1, "#2a0812")]) + estrellas(14, 60)
    f_ += sol(u, 512, 500, 270)
    m = forja(u + "f", 170, 640, 0.3, d)
    for x, dx in ((60, -70), (964, 70)):
        m += p_(f"M {x} -200 L {x + dx} 1700", borde=110) + p_(f"M {x} -200 L {x + dx} 1700", borde=88, color="#2a2036")
    m += p_("M -200 150 Q 512 40 1224 150 V -200 H -200 Z", "#20182c", 10)
    malo = Actor(MALAK, GUARDIA.con(brazo_a=((22, 0), (14, 10))), Vista(giro=-10, picado=-13), "desprecio",
                 claves=[(1.2, {}), (1.9, {"expresion": "furia", "pose": GUARDIA.con(brazo_a=((40, 30), (30, 80)),
                                                                                     mano_a="abierta")})],
                 borde="#ff6a4a", luz=1, parpadeos=(0.9,))
    enc = encuadrar("contrapicado", malo.esqueleto(), 500, 0.9, 185)
    mx, my = mano_pos(malo, enc, "b")
    cuerpo = (capa(malo, enc, "#1b1a24", "#3a3850", 1.25) + act(u + "m", malo, enc, d)
              + sable(mx, my, -74, 500, ROJO, 0.5, a=20, puno="#2a2834"))
    return Plano("S014", d, Capas(f_, m, atm.polvo(14, 30, "#ff8a6a", 300, 1300, 0.9)),
                 delante=escala_en(512, 1150, cuerpo, [0, 0.8, d], ["0.88", "1", "1.05"], d),
                 rotulos=[rotulo("DARTH MALAK", 292, 74, caja="#c8323c", t=0.4)],
                 atmosfera=destello(0.5, "#ff3030", 0.45), vineta=0.7, t_foto=d * 0.82)


def S015():
    d = DUR["S015"]
    u = "s015"
    f_ = cielo(u, [(0, "#0c0616"), (0.6, "#3a0c1c"), (1, "#14060e")]) + estrellas(15, 80)
    f_ += atm.brillo(u, 600, 560, 620, 620, "#c8242e", 0.55)
    # la sombra de lo que fue: Revan enorme detrás del soldado
    rv = Actor(REVAN, POSES["de_pie"], Vista(giro=-6), parpadeos=(), respira=False, borde="#ff5a4a", luz=1)
    er = Encuadre(570, 1760, 2.06)
    gigante = capa(rv, er, vuelo=1.1) + act(u + "r", rv, er, d)
    gigante = aparece(mueve(gigante, [0, 0.8, 2.2], ["0 160", "0 160", "0 0"], d), 0.8, 1.1, 0.8)
    h = Actor(HEROE, POSES["de_pie"].con(cabeza_baja=6), Vista(giro=-20), "neutral",
              claves=[(0.9, {}), (1.6, {"expresion": "sorpresa", "pose": POSES["suplicar"].con(
                  brazo_a=((20, 30), (50, 70)), brazo_b=((20, 30), (50, 70)), cabeza_baja=-4)}),
                  (2.9, {"expresion": "miedo"})], borde="#ffb0a0", luz=1)
    hh = act(u + "h", h, Encuadre(668, 1640, 1.42), d)
    malo = Actor(MALAK, POSES["senalar"].con(brazo_b=((48, 46), (80, 46))), Vista(giro=42), "furia",
                 claves=[], parpadeos=(), borde="#ff6a5a", penumbra=0.22, luz=1)
    em = Encuadre(170, 1850, 1.72)
    frente = act(u + "m", malo, em, d)
    return Plano("S015", d, Capas(f_, gigante, atm.polvo(15, 30, "#ff9a7a", 250, 1300, 0.8)),
                 delante=hh + mueve(frente, [0, 0.6], ["-240 40", "0 0"], d),
                 atmosfera=destello(0.85, "#ff3a30", 0.6), vineta=0.75, t_foto=d * 0.85)


def S016():
    d = DUR["S016"]
    u = "s016"
    cap = consejo(u, 800)
    jedis = ""
    for k, (p, x, y, s, giro, br) in enumerate(((ANCIANO, 196, 1120, 0.9, 30, "hablar"),
                                                (MAESTRA, 836, 1120, 0.86, -32, "brazos_cruzados"))):
        j = Actor(p, POSES["de_pie"], Vista(giro=giro), "neutral",
                  claves=[(0.6 + k * .2, {}), (1.4 + k * .2, {"pose": POSES[br], "expresion": "determinacion"})],
                  parpadeos=(1.0 + k * .5, 3.0 + k * .2), fase=k * .7, borde="#ffe0a0")
        jedis += sombra(x, y + 8, 110 * s) + act(f"{u}j{k}", j, Encuadre(x, y, s), d)
    # holograma del soldado: sus recuerdos fluyen hacia la flota Sith
    cabeza_h = figura(HEROE, POSES["de_pie"], 0, 0, 1.0, u + "h", 0, "neutral", respira=False)
    busto = (f'<clipPath id="{u}bu"><rect x="332" y="300" width="360" height="520"/></clipPath>'
             f'<g clip-path="url(#{u}bu)">{en(512, 1430, cabeza_h, 1.35)}</g>')
    proy = (p_("M 420 1100 L 310 420 H 714 L 604 1100 Z", AZUL, op=0.22) + atm.brillo(u + "p", 512, 600, 280, 320, AZUL, 0.75)
            + p_("M 430 1190 L 446 1090 H 578 L 594 1190 Z", "#6a4432", 9) + elip(512, 1090, 110, 30, "#9ae0ff", 8))
    holo_ = vaiven(holo(busto, u + "ho", 0.95), 0, 12, 2.6)
    objetivo = (r_(690, 280, 240, 170, "#0d2a55", 8, 20)
                + crucero_sith(805, 365, 0.55, -8, "#ffffff")
                + f'<circle cx="810" cy="365" r="66" fill="none" stroke="#ff4a40" stroke-width="9">'
                + ciclo_attr("r", [66, 54, 66], 0.9) + "</circle>"
                + p_("M 810 284 V 320 M 810 410 V 446 M 728 365 H 764 M 856 365 H 892", borde=9, color="#ff4a40"))
    flujo = ""
    for i in range(10):
        t = i * 0.17
        forma = r_(-17, -13, 34, 26, "#dff6ff", 5, 5)
        flujo += (f'<g opacity="0"><animate attributeName="opacity" begin="{f(1.9 + t)}s" dur="1.7s" repeatCount="indefinite" '
                  f'values="0;1;1;0"/><animateTransform attributeName="transform" type="translate" begin="{f(1.9 + t)}s" '
                  f'dur="1.7s" repeatCount="indefinite" values="560 500;680 280;800 350"/>{forma}</g>')
    panel = aparece(escala_en(810, 365, objetivo, [0, 1.6, 2.1], ["0.3", "0.3", "1"], d), 1.6, 0.25)
    return Plano("S016", d, cap, delante=jedis + proy + escala_en(512, 1090, holo_, [0, 0.7], ["0.2 0.1", "1 1"], d)
                 + flujo + panel, vineta=0.55, t_foto=d * 0.82)


def S017():
    d = DUR["S017"]
    u = "s017"
    f_ = cielo(u, [(0, "#0c0610"), (0.6, "#2c0812"), (1, "#0c0408")])
    f_ += atm.brillo(u, 512, 660, 640, 640, "#e0242e", 0.7)
    for i in range(5):
        f_ += p_(f"M {100 + i * 210} -200 L {-160 + i * 340} 1700", borde=34, color="#3a0c14", op=0.7)
    piel = HEROE.piel

    def mano(l):
        out = p_(f"M {l * 330} 720 L {l * 140} 280 L {l * 272} 210 L {l * 560} 640 Z", "#b8863c", 13)
        out += p_(f"M {l * 140} 280 L {l * 272} 210 L {l * 304} 264 L {l * 170} 340 Z", "#6d7486", 11)
        out += en(l * 196, 200, r_(-74, -94, 148, 190, piel, 11, 56), 1, l * -24)
        return out

    def dedos(l):
        out = ""
        for y, x in ((70, 196), (132, 204), (192, 198)):
            out += en(l * x, y, r_(-64, -29, 128, 58, piel, 10, 29), 1, l * 10)
        out += en(l * 148, 250, r_(-30, -90, 60, 126, piel, 10, 30), 1, l * -52)
        return out

    mask = mascara_suelta(0, 0, 3.1, 0, u)
    grupo = en(512, 650, mano(-1) + mano(1) + mask + dedos(-1) + dedos(1))
    grupo = escala_en(512, 650, mueve(grupo, [0, 0.7], ["0 190", "0 0"], d), [0, d], ["0.96", "1.1"], d, "0.3 0.1 0.4 1")
    ojos = aparece(atm.brillo(u + "o1", 402, 600, 130, 60, "#ff3a2a", 0.95)
                   + atm.brillo(u + "o2", 622, 600, 130, 60, "#ff3a2a", 0.95), 1.0, 0.5)
    return Plano("S017", d, Capas(f_, "", atm.polvo(17, 36, "#ff7a5a", 250, 1300, 0.9)), delante=grupo + ojos,
                 vineta=0.8, t_foto=d * 0.75)


def S018():
    d = DUR["S018"]
    u = "s018"
    izq = (cielo(u + "a", [(0, "#0a2a5c"), (1, "#2a6ab8")]) + atm.brillo(u + "a", 250, 760, 430, 700, "#bff0ff", 0.6)
           + estrellas(18, 50, 0, 1200, 8))
    der = (cielo(u + "b", [(0, "#1c0308"), (1, "#7a1018")]) + atm.brillo(u + "b", 780, 760, 430, 700, "#ff5030", 0.6))
    h = Actor(HEROE, GUARDIA.espejo(), Vista(giro=14), "determinacion", borde="#bff0ff", luz=-1)
    v = Actor(REVAN, GUARDIA, Vista(giro=-14), parpadeos=(), borde="#ff5a4a", luz=1, fase=0.9)
    eh, ev = Encuadre(286, 1310, 1.14), Encuadre(744, 1310, 1.14)
    hx, hy = mano_pos(h, eh, "a")
    vx, vy = mano_pos(v, ev, "b")
    a = (act(u + "h", h, eh, d) + sable(hx, hy, -100, 420, AZUL, 0.2, a=18, puno=HEROE.piel))
    b = (capa(v, ev, vuelo=0.85) + act(u + "v", v, ev, d)
         + sable(vx, vy, -80, 420, ROJO, 0.7, a=18, puno="#2a2834"))
    corte = (f'<clipPath id="{u}i"><path d="M -100 -100 H 560 L 464 1700 H -100 Z"/></clipPath>'
             f'<clipPath id="{u}d"><path d="M 560 -100 H 1200 V 1700 H 464 Z"/></clipPath>')
    escena = (corte + f'<g clip-path="url(#{u}i)">{mueve(izq + a, [0, 0.55], ["0 -340", "0 0"], d)}</g>'
              + f'<g clip-path="url(#{u}d)">{mueve(der + b, [0, 0.55], ["0 340", "0 0"], d)}</g>'
              + p_("M 560 -100 L 464 1700", borde=26) + p_("M 560 -100 L 464 1700", borde=12, color="#ffffff"))
    return Plano("S018", d, Capas(cielo(u, [(0, "#0c0610"), (1, "#0c0610")]), "", ""), delante=escena,
                 atmosfera=atm.polvo(18, 30, "#ffffff", 250, 1300, 0.6), vineta=0.6, t_foto=d * 0.82)


def S019():
    d = DUR["S019"]
    u = "s019"
    f_ = cielo(u, [(0, "#07183c"), (0.55, "#1c4a86"), (1, "#0c1c40")]) + estrellas(19, 140, -100, 1600, 24)
    f_ += sol(u, 900, 300, 170)
    est = g(forja(u + "f", 512, 620, 0.78, d), ciclo("translate", ["0 0", "10 -8", "-8 7", "0 0"], 0.35,
                                                        curvas="0.4 0 0.6 1"))
    boom = (bola_fuego(400, 540, 70, 0.25, d, u + "a") + bola_fuego(660, 700, 84, 0.6, d, u + "b")
            + bola_fuego(512, 620, 190, 1.3, d, u + "c"))
    luz_ = aparece(atm.brillo(u + "l", 512, 620, 700, 700, "#dff6ff", 0.95), 1.5, 0.5, 0.85)
    onda = (f'<circle cx="512" cy="620" r="50" fill="none" stroke="#ffffff" stroke-width="20" opacity="0">'
            f'<animate attributeName="r" begin="1.5s" dur="1.4s" fill="freeze" calcMode="spline" keyTimes="0;1" '
            f'keySplines="{LLEGA}" values="60;760"/><animate attributeName="opacity" begin="1.5s" dur="1.4s" '
            f'fill="freeze" values="1;0"/></circle>')
    rnd = random.Random(19)
    restos = ""
    for i in range(18):
        a = rnd.uniform(0, 6.28)
        x1, y1 = 512 + 620 * math.cos(a), 620 + 620 * math.sin(a)
        restos += (f'<g opacity="0"><set attributeName="opacity" to="1" begin="1.35s"/><animateTransform '
                   f'attributeName="transform" type="translate" begin="1.35s" dur="2.2s" fill="freeze" '
                   f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="512 620;{f(x1)} {f(y1)}"/>'
                   f'{p_("M -26 -14 L 22 -22 L 30 14 L -12 24 Z", "#6c7288", 6)}</g>')
    # la nave que escapa
    huye = mueve(nave_republica(0, 0, 0.55, 154), [0, 0.3, d], ["600 760", "600 790", "250 1110"], d,
                 "0.3 0.1 0.6 1")
    return Plano("S019", d, Capas(f_, est, ""), delante=boom + luz_ + onda + restos + huye,
                 atmosfera=destello(1.35, "#ffffff", 0.8), vineta=0.55, t_foto=1.22)


def S020():
    d = DUR["S020"]
    u = "s020"
    f_ = cielo(u, [(0, "#070a18"), (1, "#10142a")])
    f_ += atm.brillo(u + "a", 80, 1000, 640, 700, "#2f7ae0", 0.6)
    f_ += g(atm.brillo(u + "r", 960, 860, 640, 760, "#e0242e", 0.75), ciclo_attr("opacity", [0.5, 1, 0.5], 2.0))
    suelo = ""
    for rx in (520, 370, 220):
        suelo += f'<ellipse cx="512" cy="1150" rx="{rx}" ry="{rx * 0.4}" fill="none" stroke="#4a5070" stroke-width="10"/>'
    h = Actor(HEROE, POSES["de_pie"].con(brazo_b=((12, 28), (-6, 70)), mano_b="sujeta", cabeza_baja=16),
              Vista(giro=0, picado=20), "tristeza",
              claves=[(0.7, {}), (1.6, {"pose": POSES["de_pie"].con(brazo_b=((12, 28), (-6, 70)), mano_b="sujeta",
                                                                   cabeza_baja=-14),
                                        "expresion": cara.Expresion(ceja_int=-4, ceja_ext=-2, parpado=0.1,
                                                                    boca_ancho=24, comisura_a=2)})],
              borde="#ff6a5a", luz=1)
    enc = encuadrar("picado", h.esqueleto(), 480, 1.36, -20)
    cuerpo = sombra(470, enc.punto((0, 0))[1] + 8, 200) + act(u + "h", h, enc, d)
    mx, my = mano_pos(h, enc, "b")
    mascara_ = atm.brillo(u + "m", mx, my + 20, 150, 150, "#ff3a2a", 0.8) + mascara_suelta(mx + 6, my + 38, 1.15, 10, u)
    escena = escala_en(512, 700, cuerpo + vaiven(mascara_, 0, 5, 2.6), [0, d], ["1", "1.14"], d, "0.3 0.1 0.4 1")
    return Plano("S020", d, Capas(f_, suelo, atm.polvo(20, 30, "#c8d0ff", 250, 1300, 0.8)), delante=escena,
                 rotulos=[rotulo("¿Y TÚ?", 310, 100, t=1.3)], vineta=0.75, t_foto=d * 0.85)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

HOJAS = ("revan", "bastila", "malak", "jedi")


def hoja_personaje(nombre):
    suelo = 1300
    partes, sombras = "", []
    if nombre == "revan":
        h = Actor(HEROE, POSES["de_pie"], Vista(giro=12), "determinacion", parpadeos=())
        v = Actor(REVAN, POSES["de_pie"], Vista(giro=-12), parpadeos=())
        eh, ev = Encuadre(286, suelo, 1.2), Encuadre(744, suelo, 1.2)
        partes = act("hrh", h, eh, 4) + capa(v, ev, vuelo=0.8) + act("hrv", v, ev, 4)
        sombras = [(286, 160), (744, 190)]
    elif nombre == "bastila":
        b = Actor(BASTILA, GUARDIA.con(brazo_b=((34, 30), (30, 90))), Vista(giro=10), "determinacion", parpadeos=())
        e = Encuadre(470, suelo, 1.4)
        x, y = mano_pos(b, e, "b")
        partes = act("hba", b, e, 4) + sable(x, y, -62, 250, AMARILLO, -1, True, 19, BASTILA.piel, respira=False)
        sombras = [(470, 200)]
    elif nombre == "malak":
        m = Actor(MALAK, GUARDIA.con(brazo_b=((34, 20), (30, 70))), Vista(giro=-10), "desprecio", parpadeos=())
        e = Encuadre(470, suelo, 1.36)
        x, y = mano_pos(m, e, "b")
        partes = capa(m, e, "#1b1a24", "#3a3850", 1.0) + act("hma", m, e, 4) + sable(
            x, y, -68, 470, ROJO, -1, a=20, puno="#2a2834", respira=False)
        sombras = [(470, 230)]
    else:
        partes = (figura(CALVO, POSES["brazos_cruzados"], 512, suelo - 90, 1.0, "hjc", 0)
                  + figura(ANCIANO, POSES["hablar"], 250, suelo, 1.12, "hja", 16)
                  + figura(MAESTRA, POSES["de_pie"], 780, suelo, 1.08, "hjm", -16))
        sombras = [(250, 160), (780, 150), (512, 120)]
    suelos = "".join(f'<ellipse cx="{x}" cy="1310" rx="{rx}" ry="30" fill="#cfd3dc"/>' for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef0f4"/>{suelos}{partes}</svg>')


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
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
            render.png(nav, tmp, SALIDA / f"{k}.png", 2.0)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
