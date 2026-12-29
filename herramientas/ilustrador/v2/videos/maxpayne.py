"""
«Max Payne: la historia de Max»: los 21 planos y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/maxpayne.py             # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/maxpayne.py S003 horne  # solo esos

Salida: data/ilustraciones/max_payne_la_historia_de_max/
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
from v2.atmosfera import brillo, humo, niebla  # noqa: E402
from v2.base import (N, G, TINTA, W, H, f, anima, transforma, ciclo, oscuro, claro,  # noqa: E402
                     capsula, suave, escribir)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo, FUENTE  # noqa: E402

RAIZ = Path(AQUI).parents[3]
NOMBRE = "max_payne_la_historia_de_max"
TANDA = RAIZ / "data" / "tandas" / "2027-01-01" / NOMBRE
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2)
       for p in json.loads((TANDA / "planos.json").read_text("utf-8"))["planos"]}

AMBAR, ROJO, VIAL = "#ffb84a", "#ff3348", "#38b8ff"


# ============================================================== reparto

MAX = Personaje("max", piel="#e6b592", pelo=("engominado", "#15141d"), ojos="#3f6f9e",
                superior="cuero", color="#1d1c26", interior="#8b93a8", pantalon="#2b2f45",
                zapatos="#14110f", mandibula="cuadrada", corpulencia=1.1, barba="sombra")
MAX_POLI = MAX.con(accesorios=("placa",))
MICHELLE = Personaje("michelle", piel="#f2c9ab", pelo=("melena", "#7a4526"), ojos="#4c7a4a",
                     superior="camisa", color="#d97f8c", interior="#f6e3d6", pantalon="#4a5578",
                     zapatos="#5a3a34", mandibula="fina", corpulencia=0.82)
ALEX = Personaje("alex", piel="#d9a680", pelo=("raya", "#6b4328"), ojos="#4a3326", superior="abrigo",
                 color="#b18f5e", interior="#e8e4da", corbata="#3a4a6a", pantalon="#4a4038",
                 zapatos="#2a1d16", mandibula="redonda", corpulencia=1.12, accesorios=("bigote",))
HORNE = Personaje("horne", piel="#f4d3bd", pelo=("raya", "#f0cf6a"), ojos="#5fc4e8", superior="traje",
                  color="#f1f2f6", interior="#c9d6e8", corbata="#dfe3ee", pantalon="#e6e8ef",
                  zapatos="#d8dbe4", mandibula="fina", corpulencia=0.84, accesorios=("mono",))
MATON = Personaje("maton", piel="#c9a08a", pelo=("puntas", "#3a2a3a"), ojos="#e0202a", superior="cuero",
                  color="#4a2f3f", interior="#2a2a33", pantalon="#35323f", zapatos="#15121a",
                  mandibula="cuadrada", corpulencia=1.14, barba="sombra", accesorios=("rojos",))
MATON2 = MATON.con(nombre="maton2", piel="#a8795c", pelo=("rapado", "#141014"), superior="abrigo",
                   color="#33463c", corpulencia=1.22, barba="perilla")
MATON3 = MATON.con(nombre="maton3", piel="#e0bba6", pelo=("melena", "#5a3a22"), superior="chandal",
                   color="#45406a", corpulencia=0.95, mandibula="fina", barba="")
WODEN = Personaje("woden", piel="#e3bfa8", pelo=("corto", "#d8d8de"), ojos="#4a5560", superior="traje",
                  color="#2d2b3a", interior="#eceae4", corbata="#6d2433", pantalon="#262431",
                  zapatos="#0f0e14", mandibula="redonda", corpulencia=1.02, accesorios=("mayor",))
POLI = Personaje("poli", piel="#d8a785", pelo=("corto", "#3a2a1e"), superior="militar", color="#2b4274",
                 interior="#c9d4e8", pantalon="#22325a", zapatos="#12131a", corpulencia=1.12,
                 accesorios=("gorra_poli", "placa"))
SOLDADO = Personaje("soldado", piel="#c99a76", pelo=("rapado", "#2a1e16"), superior="militar",
                    color="#4f5c3c", interior="#7b8460", pantalon="#46523a", zapatos="#1d1a12",
                    corpulencia=1.15, accesorios=("casco",))
CIENTIFICO = Personaje("cientifico", piel="#e8c4a8", pelo=("calvo", "#8a8a90"), superior="abrigo",
                       color="#e8edf2", interior="#8fa6c0", pantalon="#3c4258", zapatos="#1a1a22",
                       corpulencia=0.95, accesorios=("gafas",))
MAFIOSO = Personaje("mafioso", piel="#d49c74", pelo=("engominado", "#20181a"), superior="traje",
                    color="#3a3048", corbata="#8f1f2e", pantalon="#2a2436", zapatos="#0c0c12",
                    corpulencia=1.18, accesorios=("fedora",))

REPARTO = {"max": MAX, "michelle": MICHELLE, "alex": ALEX, "horne": HORNE, "matones": MATON,
           "woden": WODEN}

# expresiones propias
CENO = Expresion(ceja_int=13, ceja_ext=-7, ceja_arco=2, parpado=0.28, parpado_ang=0.24, parpado_inf=0.14,
                 boca_ancho=29, comisura_a=6, comisura_b=5, ceno=0.8)
MEDIA = Expresion(ceja_int=8, ceja_ext=-8, ceja_arco=5, parpado=0.32, parpado_ang=0.14, parpado_inf=0.25,
                  boca_ancho=34, comisura_a=-1, comisura_b=-15, boca_abajo=5, surcos=0.6)
ROTO = Expresion(ceja_int=-18, ceja_ext=12, ceja_arco=1, parpado=0.6, parpado_ang=-0.35,
                 boca_ancho=26, comisura_a=12, comisura_b=12, boca_arriba=-4, boca_abajo=8,
                 ceno=0.6, lagrima=1)
GELIDA = Expresion(ceja_int=7, ceja_ext=-10, ceja_arco=8, parpado=0.44, parpado_ang=0.16, pupila=0.75,
                   boca_ancho=24, comisura_a=2, comisura_b=-8)
DULCE = Expresion(ceja_int=-9, ceja_ext=-6, ceja_arco=12, parpado=0.12, parpado_inf=0.26, boca_ancho=33,
                  comisura_a=-11, comisura_b=-11, boca_abajo=11, dientes=0.8)


# ============================================================ rasgos que la librería no trae
# (se envuelven en este proceso, sin tocar los ficheros compartidos; lo que no
# se ve va con opacidad 0 para que todas las poses tengan la misma estructura)

_accesorios_base, _pelo_detras_base, _torso_base = cara._accesorios, cara.pelo_detras, rig._torso


def _accesorios(p, psi, o):
    hijos = [_accesorios_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    frente = 1 if math.cos(psi) > 0.2 else 0
    x = 80 * s
    if "rojos" in ac:
        for lado in (-1, 1):
            ex, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            hijos.append(N("ellipse", cx=ex, cy=-6, rx=34 * k, ry=28, fill="#ff1f2e", opacity=0.32 * vis))
            hijos.append(N("circle", cx=ex, cy=-4, r=6.5, fill="#ff5a4a", opacity=vis))
            hijos.append(N("path", d=f"M {f(ex - 24 * k)} 20 Q {f(ex)} 30 {f(ex + 24 * k)} 20", fill="none",
                           stroke="#8a2f45", stroke_width=o, stroke_linecap="round", opacity=0.8 * vis))
    if "bigote" in ac:
        hijos.append(N("path", d=f"M {f(x)} 37 C {f(x + 20)} 29 {f(x + 40)} 40 {f(x + 48)} 60 C {f(x + 30)} 53 "
                                 f"{f(x + 14)} 53 {f(x)} 49 C {f(x - 14)} 53 {f(x - 30)} 53 {f(x - 48)} 60 "
                                 f"C {f(x - 40)} 40 {f(x - 20)} 29 {f(x)} 37 Z", fill=p.pelo[1], stroke=TINTA,
                       stroke_width=o * 0.6, opacity=frente))
    if "mayor" in ac:
        hijos.append(N("path", d=f"M {f(x - 40)} -62 Q {f(x)} -70 {f(x + 40)} -62 M {f(x - 26)} 34 Q {f(x - 42)} 46 "
                                 f"{f(x - 44)} 66 M {f(x + 26)} 34 Q {f(x + 42)} 46 {f(x + 44)} 66 "
                                 f"M {f(x - 66)} 12 l 14 8 M {f(x + 66)} 12 l -14 8",
                       fill="none", stroke=oscuro(p.piel, 0.36), stroke_width=o * 0.6,
                       stroke_linecap="round", opacity=frente))
    if p.nombre in ("horne", "michelle"):
        cx, k, vis = cara._proy(0, psi, 86)
        labio = "#c0203c" if p.nombre == "horne" else "#d9606e"
        hijos.append(N("path", d=f"M {f(cx - 24 * k)} 56 Q {f(cx - 10 * k)} 45 {f(cx)} 51 Q {f(cx + 10 * k)} 45 "
                                 f"{f(cx + 24 * k)} 56 Q {f(cx)} 52 {f(cx - 24 * k)} 56 Z", fill=labio,
                       opacity=vis))
        for lado in (-1, 1):
            ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            px = ex + lado * 22 * ek
            hijos.append(N("path", d=f"M {f(px - lado * 8 * ek)} -16 Q {f(px + lado * 8 * ek)} -18 "
                                     f"{f(px + lado * 17 * ek)} -28 Q {f(px + lado * 10 * ek)} -8 {f(px)} -7 Z",
                           fill=TINTA, opacity=ev))
            a = lado * math.pi / 2 + psi
            hijos.append(N("circle", cx=101 * math.sin(a) * 0.95, cy=36, r=9,
                           fill="#cfefff" if p.nombre == "horne" else "#f0c23b", stroke=TINTA,
                           stroke_width=o * 0.5, opacity=1 if math.cos(a) > -0.1 else 0))
    if "gorra_poli" in ac:
        hijos += [N("path", d="M -112 -48 C -120 -156 120 -156 112 -48 Q 0 -70 -112 -48 Z", fill="#26406e",
                    stroke=TINTA, stroke_width=o * 1.2),
                  N("path", d=f"M {f(-76 + 70 * s)} -56 Q {f(130 * s)} -72 {f(76 + 70 * s)} -56 "
                              f"Q {f(110 * s)} -28 {f(-76 + 70 * s)} -56 Z", fill="#151a2c", stroke=TINTA,
                    stroke_width=o),
                  N("circle", cx=90 * s, cy=-102, r=17, fill="#f0c23b", stroke=TINTA, stroke_width=o * 0.6)]
    if "casco" in ac:
        hijos.append(N("path", d="M -116 -36 C -126 -176 126 -176 116 -36 Q 0 -74 -116 -36 Z", fill="#3f4a30",
                       stroke=TINTA, stroke_width=o * 1.2))
    if "fedora" in ac:
        hijos += [N("path", d="M -84 -74 C -92 -176 -30 -168 0 -148 C 30 -168 92 -176 84 -74 Z", fill="#2b2732",
                    stroke=TINTA, stroke_width=o * 1.2),
                  N("path", d="M -84 -96 Q 0 -78 84 -96 L 86 -74 Q 0 -58 -86 -74 Z", fill="#7a1f2a"),
                  N("ellipse", cx=20 * s, cy=-70, rx=148, ry=22, fill="#2b2732", stroke=TINTA,
                    stroke_width=o * 1.2)]
    return G(*hijos)


def _pelo_detras(p, psi):
    s = math.sin(psi)
    if p.nombre == "horne":          # moño alto recogido
        x = -48 * s
        return G(N("ellipse", cx=x, cy=-122, rx=56, ry=44, fill=p.pelo[1], stroke=TINTA, stroke_width=7),
                 N("path", d=f"M {f(x - 34)} -130 Q {f(x)} -160 {f(x + 34)} -132 M {f(x - 28)} -108 "
                             f"Q {f(x + 6)} -132 {f(x + 30)} -112", fill="none", stroke=oscuro(p.pelo[1], 0.3),
                   stroke_width=5, stroke_linecap="round"))
    if p.nombre == "michelle":       # melena larga
        pts = [(-106 - 8 * s, -40), (-62, -114), (20 - 10 * s, -128), (92, -94), (114 - 8 * s, -20),
               (128 - 30 * s, 92), (132 - 60 * s, 186), (74 - 60 * s, 214), (40 - 40 * s, 146),
               (-40 - 30 * s, 146), (-76 - 50 * s, 214), (-136 - 40 * s, 186), (-124 - 24 * s, 90)]
        return N("path", d=suave(pts), fill=oscuro(p.pelo[1], 0.12), stroke=TINTA, stroke_width=7)
    return _pelo_detras_base(p, psi)


def _torso(esq, uid, o, luz):
    base = _torso_base(esq, uid, o, luz)
    if "placa" not in esq.p.accesorios:
        return base
    (x, y), v = rig._punto_torso(esq, 112, 0.72, 1.06)
    k = 1.25
    escudo = (f"M {f(x)} {f(y - 24 * k)} L {f(x + 21 * k)} {f(y - 15 * k)} Q {f(x + 20 * k)} {f(y + 16 * k)} "
              f"{f(x)} {f(y + 27 * k)} Q {f(x - 20 * k)} {f(y + 16 * k)} {f(x - 21 * k)} {f(y - 15 * k)} Z")
    return G(base, N("path", d=escudo, fill="#f3c84e", stroke=TINTA, stroke_width=o * 0.8, opacity=v),
             N("circle", cx=x, cy=y, r=9 * k, fill="#fff0b0", stroke=TINTA, stroke_width=o * 0.4, opacity=v))


cara._accesorios, cara.pelo_detras, rig._torso = _accesorios, _pelo_detras, _torso


# ============================================================ piezas propias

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


def nieve(semilla, n=110, r=5.0, op=0.85, velocidad=260, viento=-0.55, color="#eef4ff"):
    """Ventisca sin costura: cada copo se repite un periodo más arriba; además se mece."""
    rnd = random.Random(semilla)
    periodo = H + 200
    dx = viento * periodo
    grupos = {0.6: "", 1.0: "", 1.6: ""}
    for i in range(n):
        x, y = rnd.uniform(-60, W + 60 - min(0, dx)), rnd.uniform(0, periodo)
        k = (0.6, 0.6, 1.0, 1.0, 1.6)[i % 5]
        for yy, xx in ((y - 100, x), (y - 100 - periodo, x - dx)):
            grupos[k] += f"M {f(xx)} {f(yy)} h 0.1 "
    out = ""
    for j, (k, d) in enumerate(grupos.items()):
        dur = periodo / (velocidad * (0.7 + k * 0.45))
        mece = ciclo("translate", ["0 0", f"{f(14 * k)} 0", "0 0"], 1.7 + j * 0.5, j * 0.6)
        out += (f'<g>{mece}<g><path d="{d}" fill="none" stroke="{color}" stroke-width="{f(r * 2 * k)}" '
                f'stroke-linecap="round" opacity="{f(op * (1 if k < 1.5 else 0.75))}"/>'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" '
                f'repeatCount="indefinite" values="0 0;{f(dx)} {periodo}"/></g></g>')
    return out


def rachas(semilla, n=16, op=0.3):
    """Ráfagas de viento de la tormenta."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        y, l = rnd.uniform(120, 1350), rnd.uniform(90, 240)
        dur = rnd.uniform(0.7, 1.3)
        out += (f'<g><path d="M 0 {f(y)} q {f(l / 2)} -18 {f(l)} {f(l * 0.22)}" fill="none" stroke="#e8f0ff" '
                f'stroke-width="4" stroke-linecap="round" opacity="{op}"/><animateTransform attributeName="transform" '
                f'type="translate" dur="{f(dur)}s" begin="{f(-rnd.uniform(0, dur))}s" repeatCount="indefinite" '
                f'values="1150 -100;-400 220"/></g>')
    return out


def destello(t, dur, color=ROJO, pico=0.55):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.05, t + 0.35], [0, 0, pico, 0], dur)}</rect>')


def pulso(uid, x, y, rx, ry, color, periodo=1.3, op=0.7, desfase=0.0):
    """Resplandor que late (sirenas, neones, viales)."""
    return (f'<g>{brillo(uid, x, y, rx, ry, color, op)}<animate attributeName="opacity" dur="{f(periodo)}s" '
            f'begin="{f(-desfase)}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
            f'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="1;0.35;1"/></g>')


def aparece(contenido, t, dur, fundido=0.12):
    return f'<g>{anima("opacity", [0, t, t + fundido], [0, 0, 1], dur)}{contenido}</g>'


def entra(t, dx, dy, dur, largo=0.45):
    """Entrada que desplaza y aparece."""
    return (transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur,
                       "0.16 1 0.3 1")
            + anima("opacity", [0, t, t + largo * 0.5], [0, 0, 1], dur))


def mueve(contenido, tiempos, valores, dur, curvas="0.65 0 0.35 1"):
    return f'<g>{transforma("translate", tiempos, valores, dur, curvas)}{contenido}</g>'


def golpe(contenido, x, y, t, dur):
    """Sello que cae de golpe: encoge y aparece a la vez."""
    return (f'<g transform="translate({f(x)} {f(y)})"><g>'
            f'{transforma("scale", [0, t, t + 0.18, t + 0.28], [2.4, 2.4, 0.94, 1], dur, "0.55 0 0.85 0.4")}'
            f'{aparece(contenido, t, dur, 0.1)}</g></g>')


def vineta_comic(x=104, y=236, w=816, h=960, color="#f4efe2"):
    """Marco de viñeta de novela gráfica: lo de fuera queda en tinta."""
    fuera = (f"M -200 -200 H {W + 200} V {H + 200} H -200 Z "
             f"M {x} {y + 12} L {x + w} {y - 8} L {x + w - 6} {y + h + 6} L {x + 8} {y + h - 10} Z")
    marco = f"M {x} {y + 12} L {x + w} {y - 8} L {x + w - 6} {y + h + 6} L {x + 8} {y + h - 10} Z"
    return (f'<path d="{fuera}" fill="#0b0a1a" fill-rule="evenodd"/>'
            + p_(marco, borde=26) + p_(marco, borde=10, color=color))


def sombra_suelo(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y + 8)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#05040f" opacity="{op}"/>'


def mano_grande(muneca, codo, forma="sujeta", escala=4.0, espejo=1, p=MAX, manga=None, o=8, angulo=None):
    """Antebrazo y mano en primer plano, para los planos de detalle."""
    manga = manga or p.color
    ang = math.atan2(muneca[1] - codo[1], muneca[0] - codo[0]) if angulo is None else angulo
    r = 17 * escala
    tubo = capsula(codo, r * 1.5, muneca, r)
    puno = capsula((muneca[0] - math.cos(ang) * r * 0.9, muneca[1] - math.sin(ang) * r * 0.9), r * 1.16,
                   muneca, r * 1.12)
    return (p_(tubo, manga, o * 1.6) + p_(puno, claro(manga, 0.1), o)
            + escribir([manos.mano(forma, muneca, ang, espejo, escala, p.piel, o, oscuro(p.piel, 0.2))]))


def foto_papel(uid, p, x, y, w, h, giro, pie="", expr="neutral", fondo="#c9b48a", extra=""):
    """Fotografía en papel de un personaje, con su misma cabeza."""
    cab = escribir([cara.cabeza(p, 0.1, expr, (0, 0), f"{uid}av", 5, -1)])
    atras = escribir([cara.pelo_detras(p, 0.1)])
    k = w / 300
    alto = h - (64 * k if pie else 24 * k)
    cid = f"{uid}fc"
    ropa = (p_("M -150 260 Q -140 120 -50 104 L 50 104 Q 140 120 150 260 Z", p.color, 8)
            + p_("M -34 106 L 0 176 L 34 106 Z", p.interior, 6))
    dentro = (r_(-w / 2 + 14 * k, -h / 2 + 14 * k, w - 28 * k, alto - 14 * k, fondo)
              + f'<g transform="translate(0 {f(-h / 2 + alto * 0.5)}) scale({f(k * 0.82)})">{atras}{ropa}{cab}</g>')
    nombre = t_(0, h / 2 - 18 * k, pie, 36 * k, TINTA) if pie else ""
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)})">'
            + r_(-w / 2 + 12, -h / 2 + 16, w, h, "#05040f", op=0.4) + r_(-w / 2, -h / 2, w, h, "#f4efe2", 7, 6)
            + f'<defs><clipPath id="{cid}"><rect x="{f(-w / 2 + 14 * k)}" y="{f(-h / 2 + 14 * k)}" '
              f'width="{f(w - 28 * k)}" height="{f(alto - 14 * k)}"/></clipPath></defs>'
            + f'<g clip-path="url(#{cid})">{dentro}</g>' + nombre + extra + "</g>")


def vial(uid, x, y, s=1.0, giro=0, brilla=True):
    """El vial azul de la Valquiria; (x, y) es su centro."""
    cid = f"{uid}vl{int(x)}_{int(y)}"
    cuerpo = "M -34 -86 H 34 V 76 Q 34 112 0 112 Q -34 112 -34 76 Z"
    burbujas = "".join(
        f'<circle cx="{dx}" cy="90" r="{r}" fill="#d9f4ff" opacity="0.85">'
        f'<animate attributeName="cy" dur="{d}s" begin="-{d / 3:.2f}s" repeatCount="indefinite" values="96;-34"/>'
        '</circle>' for dx, r, d in ((-14, 7, 1.3), (10, 5, 1.0), (2, 9, 1.7)))
    halo = pulso(f"{uid}vh{int(x)}_{int(y)}", 0, 10, 150, 190, VIAL, 1.4, 0.8) if brilla else ""
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{halo}'
            + f'<defs><clipPath id="{cid}"><path d="{cuerpo}"/></clipPath></defs>'
            + p_(cuerpo, "#dff3ff", op=0.5)
            + f'<g clip-path="url(#{cid})">{r_(-40, -40, 80, 160, VIAL)}{r_(-40, -40, 80, 14, "#a8e4ff")}'
              f'{burbujas}</g>'
            + p_(cuerpo, borde=10) + p_("M -18 -56 V 70", borde=9, color="#ffffff", op=0.7)
            + r_(-42, -116, 84, 32, "#8b93a8", 8, 8) + r_(-24, -136, 48, 22, "#c2c8d8", 7, 6) + "</g>")


def farola(uid, x, base, alto=620, lado=1):
    lx, ly = x + lado * 70, base - alto
    return (p_(f"M {x} {base} V {ly + 30} q 0 -34 {lado * 70} -30", borde=18, color="#0d0c1a")
            + p_(f"M {lx - 34} {ly + 14} L {lx - 190} {base} L {lx + 190} {base} L {lx + 34} {ly + 14} Z",
                 "#ffd98a", op=0.14)
            + brillo(uid, lx, ly + 16, 170, 150, AMBAR, 0.9)
            + p_(f"M {lx - 40} {ly + 22} Q {lx} {ly - 30} {lx + 40} {ly + 22} Z", "#2a2840", 7)
            + c_(lx, ly + 24, 17, "#fff0c0", 4)
            + p_(f"M {lx - 40} {ly - 2} Q {lx} {ly - 34} {lx + 40} {ly - 2}", borde=12, color="#eef4ff"))


def suelo_nevado(y, semilla=1, color="#8d9cc4"):
    rnd = random.Random(semilla)
    out = (p_(f"M -160 {y} Q 250 {y - 26} 560 {y + 4} Q 860 {y + 30} 1180 {y - 8} V {H + 200} H -160 Z", color, 7)
           + p_(f"M -160 {y + 150} Q 300 {y + 100} 640 {y + 170} Q 900 {y + 220} 1180 {y + 140} V {H + 200} "
                f"H -160 Z", claro(color, 0.14)))
    for _ in range(26):
        x, yy = rnd.uniform(-60, 1080), rnd.uniform(y + 40, H)
        out += f'<ellipse cx="{f(x)}" cy="{f(yy)}" rx="{rnd.randint(14, 44)}" ry="7" fill="#ffffff" opacity="0.4"/>'
    return out


def noche_ny(uid, hz=840, semilla=5, empire=True):
    """Nueva York de noche bajo la nevada: azul frío con ventanas ámbar."""
    out = [lienzo(uid, "#070b24", "#1c2a5c", "#4a5c94"),
           brillo(uid, 512, hz - 80, 700, 300, "#8fa8e8", 0.4),
           escenarios.edificios(hz - 10, semilla, 200, 520, "#27346a", "#ffcf7a", 0.18, ancho=(52, 100),
                                parpadean=3)]
    if empire:
        x = 700
        out.append(p_(f"M {x} {hz} V {hz - 520} h 24 v -60 h 22 v -50 h 14 v -80 h 8 v 80 h 14 v 50 h 22 v 60 h 24 "
                      f"V {hz} Z", "#1d2756", 6))
        out += [r_(x + 14 + i * 24, hz - 500 + j * 34, 8, 14, "#ffcf7a", op=0.75)
                for i in range(4) for j in range(10) if (i * 7 + j * 3) % 4]
    out.append(niebla(uid, semilla, hz - 60, "#8fa0d8", 0.35, 5))
    out.append(escenarios.edificios(hz + 4, semilla + 3, 90, 300, "#151c40", "#ffc25a", 0.3, parpadean=3))
    return "".join(out)


def pared_interior(uid, suelo_y, pared="#3a4274", suelo="#241c30"):
    out = [escenarios._grad(f"{uid}pared", [(0, oscuro(pared, 0.5)), (1, pared)]),
           r_(-160, -200, W + 320, suelo_y + 200, f"url(#{uid}pared)")]
    out += [p_(f"M {x} -100 V {suelo_y}", borde=30, color=claro(pared, 0.08), op=0.35)
            for x in range(-80, 1150, 112)]
    out.append(r_(-160, suelo_y - 26, W + 320, 30, oscuro(pared, 0.5), 5))
    out.append(r_(-160, suelo_y, W + 320, H - suelo_y + 200, suelo, 6))
    out += [p_(f"M {f(512 + (x - 512) * 0.45)} {suelo_y} L {x} {H + 100}", borde=4, color=oscuro(suelo, 0.4))
            for x in range(-700, 1800, 190)]
    return "".join(out)


def puerta_roja(uid, x, y, w, h, abre=0.45, anim=""):
    """Puerta entreabierta con luz roja detrás; (x, y) es la esquina superior izquierda."""
    hoja = w * (1 - abre)
    return (brillo(uid, x + w / 2, y + h / 2, w * 1.5, h * 0.85, ROJO, 0.7)
            + r_(x - 22, y - 22, w + 44, h + 22, "#1a1430", 9, 6) + r_(x, y, w, h, "#d8233c")
            + p_(f"M {x + hoja} {y} L {x + w} {y} L {x + w} {y + h} L {x + hoja} {y + h} Z", "#ff5a52")
            + f'<g>{anim}' + p_(f"M {x} {y} L {x + hoja} {y + 26} L {x + hoja} {y + h - 18} L {x} {y + h} Z",
                                "#4a2a2e", 9)
            + p_(f"M {x + 18} {y + 52} L {x + hoja - 18} {y + 66} V {y + h * 0.45} L {x + 18} {y + h * 0.45} Z "
                 f"M {x + 18} {y + h * 0.55} H {x + hoja - 18} V {y + h - 50} L {x + 18} {y + h - 34} Z", borde=7)
            + c_(x + hoja - 24, y + h * 0.52, 12, AMBAR, 5) + "</g>"
            + p_(f"M {x + hoja} {y + h} L {x + w} {y + h} L {x + w + 190} {y + h + 280} L {x + hoja - 130} {y + h + 280} Z",
                 "#ff3a4a", op=0.22))


def cuna(uid, x, y, s=1.0, luz=True):
    """Cuna vacía; (x, y) es el suelo bajo su centro."""
    out = f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">' + sombra_suelo(0, 0, 250, 0.45)
    out += r_(-206, -250, 412, 170, "#5a3a48", 9, 18)
    out += p_("M -176 -214 Q 0 -250 176 -214 L 176 -150 Q 0 -126 -176 -150 Z", "#e9eefb", 7)      # colchón
    out += p_("M -40 -214 Q 40 -236 122 -206 L 150 -160 Q 60 -138 -24 -160 Z", "#9fc4f2", 6)      # mantita
    for bx in range(-182, 200, 52):
        out += r_(bx - 9, -282, 18, 214, "#e8c9a0", 6, 9)
    out += r_(-214, -298, 428, 30, "#f2d8b0", 8, 14) + r_(-214, -104, 428, 34, "#f2d8b0", 8, 14)
    for bx in (-214, 184):
        out += r_(bx, -330, 30, 330, "#d8b285", 8, 12) + c_(bx + 15, -340, 24, "#f2d8b0", 7)
    return out + "</g>"


def movil_cuna(x, y, s=1.0):
    """El móvil de estrellas, girando despacio sobre la cuna."""
    cuelgan = ""
    for dx, l, col in ((-90, 90, "#ffd77a"), (0, 140, "#9fc4f2"), (90, 100, "#ff9ab0")):
        cuelgan += p_(f"M {dx} 0 v {l}", borde=4)
        pts = " L ".join(f"{f(dx + (26 if i % 2 == 0 else 11) * math.sin(i * math.pi / 5))} "
                         f"{f(l + 22 - (26 if i % 2 == 0 else 11) * math.cos(i * math.pi / 5))}" for i in range(10))
        cuelgan += p_(f"M {pts} Z", col, 5)
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">' + p_("M 0 -160 V 0", borde=6)
            + f'<g>{ciclo("rotate", [-7, 7, -7], 3.2)}' + p_("M -100 0 H 100", borde=12) + cuelgan + "</g></g>")


def coche(uid, x, y, s=1.0, color="#1b1a26", policia=False, voltear=False):
    """Sedán de perfil, morro a la derecha; (x, y) es el suelo bajo su centro."""
    def rueda(cx):
        return (c_(cx, -58, 62, "#0d0c14", 8) + c_(cx, -58, 30, "#b8bfd2", 6)
                + f'<g transform="translate({cx} -58)"><g>{ciclo("rotate", [0, 180, 360], 0.5, curvas="0.3 0.3 0.7 0.7")}'
                + p_("M -26 0 H 26 M 0 -26 V 26", borde=8) + "</g></g>")
    cuerpo = ("M -340 -58 L -344 -160 Q -338 -180 -300 -182 L -180 -192 L -116 -280 Q -106 -292 -80 -292 L 80 -292 "
              "Q 108 -290 124 -270 L 180 -192 L 320 -166 Q 356 -156 354 -120 L 346 -56 Z")
    extra = ""
    if policia:
        extra = (r_(-200, -168, 330, 96, "#e8edf6", 6, 8) + t_(-35, -98, "POLICÍA", 58, "#1d2c56")
                 + pulso(f"{uid}sr", -70, -312, 210, 150, ROJO, 0.55, 0.85)
                 + pulso(f"{uid}sa", 60, -312, 210, 150, "#3a7aff", 0.55, 0.85, 0.27)
                 + r_(-96, -322, 90, 34, "#ff3a4a", 6, 8) + r_(2, -322, 90, 34, "#3a7aff", 6, 8))
    esc = f"scale({f(-s if voltear else s)} {f(s)})"
    if voltear and policia:
        extra = extra.replace('<text x="-35"', '<text transform="matrix(-1 0 0 1 -70 0)" x="-35"')
    return (f'<g transform="translate({f(x)} {f(y)}) {esc}">' + sombra_suelo(0, -8, 380, 0.45)
            + p_(cuerpo, color, 9)
            + p_("M -160 -196 L -104 -270 H -20 V -196 Z M 6 -196 V -270 H 92 L 150 -196 Z", "#3a4a7a", 7)
            + p_("M -96 -292 Q 0 -316 96 -292", borde=16, color="#eef4ff") + extra
            + r_(312, -148, 40, 22, "#fff2b0", 5, 8) + r_(-344, -154, 26, 30, "#ff3a5c", 5, 6)
            + p_("M 352 -138 L 640 -200 L 640 -40 Z", "#ffe6a0", op=0.2)
            + rueda(-210) + rueda(214) + "</g>")


def helicoptero(uid):
    """Centrado en (0,0), mirando a la derecha; cabina oscura, no se ve a nadie."""
    rotor = ('<g transform="translate(0 -188)"><g><animateTransform attributeName="transform" type="scale" '
             'dur="0.16s" repeatCount="indefinite" values="1 1;0.18 1;1 1"/>'
             + r_(-390, -11, 780, 22, "#10121c", 6, 11) + "</g></g>")
    cola = ('<g transform="translate(-430 -40)"><g><animateTransform attributeName="transform" type="rotate" '
            'dur="0.24s" repeatCount="indefinite" values="0;360"/>'
            + r_(-70, -8, 140, 16, "#10121c", 5, 8) + r_(-8, -70, 16, 140, "#10121c", 5, 8) + "</g></g>")
    return (p_("M -150 -40 L -430 -62 L -440 -22 L -160 60 Z", "#d5d9e4", 9)
            + p_("M -450 -130 L -396 -58 L -440 -46 Z", "#d5d9e4", 8) + p_("M 0 -130 V -186", borde=20)
            + p_("M -180 -70 C -150 -150 110 -160 200 -90 C 280 -30 270 80 170 108 H -110 C -170 90 -200 0 -180 -70 Z",
                 "#eef0f6", 10)
            + p_("M 118 -118 C 200 -104 250 -40 250 6 H 118 Z", "#2a3a62", 8)
            + r_(-110, -94, 180, 90, "#2a3a62", 8, 16) + p_("M -170 40 H 250", borde=16, color="#3a4a7a")
            + p_("M -90 108 L -120 164 M 110 108 L 140 164 M -200 170 H 190 Q 224 168 236 144", borde=18)
            + rotor + cola)


def estrella(x, y, r1, r2, n, color, borde=0, giro=0.0):
    pts = " L ".join(f"{f(x + (r1 if i % 2 == 0 else r2) * math.cos(math.pi * i / n + giro))} "
                     f"{f(y + (r1 if i % 2 == 0 else r2) * math.sin(math.pi * i / n + giro))}" for i in range(n * 2))
    return p_(f"M {pts} Z", color, borde)


def explosion(uid, x, y, t, dur, r=170):
    bola = (estrella(x, y, r, r * 0.62, 11, "#e8542a", 9)
            + estrella(x, y + 8, r * 0.7, r * 0.45, 9, "#ffa52e", 0, 0.3)
            + estrella(x, y + 14, r * 0.4, r * 0.26, 7, "#ffe98a", 0, 0.1))
    nubes = "".join(c_(x + dx * r, y + dy * r, rr * r, "#2b2838", 6) for dx, dy, rr in
                    ((-0.55, -0.55, 0.36), (0.1, -0.85, 0.44), (0.66, -0.48, 0.32)))
    cascotes = "".join(
        f'<g>{transforma("translate", [0, t, t + 0.8], ["0 0", "0 0", f"{f(dx)} {f(dy)}"], dur, "0.16 1 0.3 1")}'
        f'{aparece(r_(x - 16, y - 10, 34, 18, "#1c1a22", 4, 3), t, dur)}</g>'
        for dx, dy in ((-r * 1.6, -r), (r * 1.5, -r * 0.8), (-r * 1.2, r * 0.5), (r * 1.2, -r * 1.3), (r * 0.2, -r * 1.7)))
    cuerpo = brillo(uid, x, y, r * 2.6, r * 2.3, "#ff8a2a", 0.85) + nubes + bola
    return aparece(
        f'<g transform="translate({f(x)} {f(y)})"><g>'
        f'{transforma("scale", [0, t, t + 0.35], [0.15, 0.15, 1], dur, "0.16 1 0.3 1")}'
        f'<g transform="translate({f(-x)} {f(-y)})"><g>{ciclo("translate", ["0 0", "0 -9", "0 0"], 0.7)}'
        f'{cuerpo}</g></g></g></g>{cascotes}' + humo(uid, x, y - r * 0.4, "#3a3642", 6, r * 3, 2.2, r / 110),
        t, dur, 0.05)


def esposas(actor, enc):
    """Grilletes en las muñecas del actor, respirando con sus brazos."""
    esq = actor.esqueleto()
    pts = []
    for n in "ab":
        codo, mun = esq.xy(esq.brazos3[n][1]), esq.xy(esq.brazos3[n][2])
        ux, uy = codo[0] - mun[0], codo[1] - mun[1]
        largo = math.hypot(ux, uy) or 1
        x, y = enc.punto((mun[0] + ux / largo * 14, mun[1] + uy / largo * 14))
        pts.append((x, y, math.degrees(math.atan2(uy, ux))))
    s = enc.s
    (x1, y1, _), (x2, y2, _) = pts
    cadena = f"M {f(x1)} {f(y1)} Q {f((x1 + x2) / 2)} {f((y1 + y2) / 2 + 46 * s)} {f(x2)} {f(y2)}"
    out = (p_(cadena, borde=17 * s) + p_(cadena, borde=9 * s, color="#c9d2e4")
           + p_(cadena, borde=17 * s, color=TINTA, op=0.6).replace('stroke-linecap="round"',
                                                                  f'stroke-linecap="butt" stroke-dasharray="3 {f(15 * s)}"'))
    for x, y, ang in pts:
        aro = r_(-11 * s, -25 * s, 22 * s, 50 * s, "#c9d2e4", 5 * s, 8 * s)
        out += f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)})">{aro}</g>'
    return (f'<g>{out}<animateTransform attributeName="transform" type="translate" dur="2.6s" '
            f'begin="{f(-actor.fase)}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
            f'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0 0;0 {f(-4 * s)};0 0"/></g>')


def silueta(x, y, s, color="#140a1e", sombrero=False, gorra=False, espejo=1, brazo=False):
    out = (p_("M -34 0 L -24 -140 L 24 -140 L 34 0 L 12 0 L 0 -100 L -12 0 Z", color, 4)
           + p_("M -40 -130 Q -52 -250 0 -256 Q 52 -250 40 -130 Z", color, 4) + c_(0, -290, 36, color, 4))
    if sombrero:
        out += p_("M -38 -300 Q -36 -350 0 -340 Q 36 -350 38 -300 Z", color, 4) + p_("M -58 -302 H 58", borde=13, color=color)
    if gorra:
        out += p_("M -40 -300 Q 0 -350 40 -300 Z", color, 4) + p_("M 10 -302 H 56", borde=10, color=color)
    if brazo:
        out += p_("M 24 -220 L 100 -226", borde=24, color=color) + p_("M 90 -226 h 46 M 96 -222 v 16", borde=10)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s * espejo)} {f(s)})">{out}</g>'


def emblema_estrella(x, y, r, color="#d8dcc0"):
    pts = " L ".join(f"{f(x + (r if i % 2 == 0 else r * 0.42) * math.sin(i * math.pi / 5))} "
                     f"{f(y - (r if i % 2 == 0 else r * 0.42) * math.cos(i * math.pi / 5))}" for i in range(10))
    return c_(x, y, r * 1.3, "#2f3a2a", 7) + p_(f"M {pts} Z", color, 4)


def persona(p, pose, enc_x, enc_y, s, giro=0, expr="neutral", **mas):
    """Actor colocado por los pies."""
    kw = dict(parpadeos=(1.5,), borde="#9fb8ff")
    kw.update(mas)
    return (Actor(p, POSES[pose] if isinstance(pose, str) else pose, Vista(giro=giro), expr, **kw),
            Encuadre(enc_x, enc_y, s))


# =================================================================== planos

def S001():
    """Gancho, primer plano: Max levanta la vista bajo la nieve mientras estalla el rojo."""
    u, dur = "S001", DUR["S001"]
    f_ = noche_ny(u, 1000, 8) + pulso(f"{u}r", 990, 700, 520, 620, ROJO, 1.1, 0.75)
    m = farola(f"{u}fa", 90, 1260, 800, 1)
    esc = escenarios.desenfocar(capas(f_, m), u, 5)
    base = POSES["decidido"].con(cabeza_baja=18, cabeza_ladeo=-4)
    a = Actor(MAX, base, Vista(giro=10), ROTO, (0.0, 0.5), borde="#ff5a64", luz=1, parpadeos=(0.2,),
              claves=[(0.15, {}), (0.95, {"pose": base.con(cabeza_baja=6, cabeza_ladeo=0), "expresion": CENO,
                                          "mirada": (0.0, 0.0)}), (1.5, {}),
                      (2.1, {"expresion": "furia", "pose": base.con(cabeza_baja=12, cabeza_ladeo=0)})])
    enc = encuadrar("primer", a.esqueleto(), x=512, ajuste=0.93, dy=130)
    return Plano(u, dur, esc, actores=[(a, enc)],
                 atmosfera=nieve(1, 90, 6) + destello(0.08, dur, ROJO, 0.6) + destello(1.5, dur, ROJO, 0.28),
                 rotulos=[rotulo("MAX PAYNE", 312, 92, t=0.3)], vineta=0.7, foco=(512, 700), t_foto=1.45)


def S002():
    """Detalle: la foto familiar, un cerco rojo que la marca como objetivo y el hilo hasta quien mandó."""
    u, dur = "S002", DUR["S002"]
    f_ = lienzo(u, "#1b2148", "#2a2440", "#14101f")
    f_ += "".join(p_(f"M -100 {y} Q 512 {y + 14} 1140 {y - 8}", borde=6, color="#3a3052") for y in range(120, 1600, 150))
    m = pulso(f"{u}lz", 300, 420, 520, 460, AMBAR, 2.4, 0.45)
    foto = (f'<g transform="translate(400 700) rotate(-6)">'
            + r_(-262, -288, 560, 610, "#05040f", op=0.45) + r_(-280, -310, 560, 610, "#f4efe2", 8, 8)
            + r_(-252, -282, 504, 500, "#d9a86a", 6)
            + c_(150, -180, 70, "#ffe0a0", op=0.7) + "</g>")
    mm = escribir([cara.pelo_detras(MICHELLE, 0.1)]) + p_("M -150 280 Q -140 120 -50 104 L 50 104 Q 140 120 150 280 Z",
                                                          MICHELLE.color, 8)
    mm += escribir([cara.cabeza(MICHELLE, 0.1, DULCE, (0, 0), f"{u}mi", 5, -1)])
    bebe = (p_("M -62 40 Q -78 -40 0 -46 Q 78 -40 62 40 Q 40 130 0 138 Q -40 130 -62 40 Z", "#9fc4f2", 7)
            + c_(0, 4, 40, "#f6d2b8", 6) + p_("M -18 2 q 8 7 16 0 M 4 2 q 8 7 16 0 M -8 24 q 8 7 16 0", borde=4))
    cid = f"{u}fcl"
    familia = (f'<g transform="translate(400 700) rotate(-6)"><defs><clipPath id="{cid}">'
               f'<rect x="-252" y="-282" width="504" height="500"/></clipPath></defs><g clip-path="url(#{cid})">'
               f'<g transform="translate(-60 -50) scale(1.05)">{mm}</g>'
               f'<g transform="translate(116 96) rotate(12) scale(1.05)">{bebe}</g></g>'
               + t_(0, 276, "MI FAMILIA", 50, "#3a2a4a") + "</g>")
    cerco = ('<ellipse cx="398" cy="692" rx="304" ry="388" fill="none" stroke="#ff2a40" stroke-width="22" '
             'stroke-linecap="round" stroke-dasharray="2300" transform="rotate(-100 398 692)">'
             f'{anima("stroke-dashoffset", [0, 0.25, 1.1], [2300, 2300, 60], dur)}</ellipse>')
    hilo = (f'<path d="M 660 496 C 730 410 710 370 790 330" fill="none" stroke="#ff2a40" stroke-width="9" '
            f'stroke-linecap="round" stroke-dasharray="320">'
            f'{anima("stroke-dashoffset", [0, 1.1, 1.6], [320, 320, 0], dur)}</path>')
    sombra = (f'<g transform="translate(786 336) rotate(8)">' + r_(-116, -132, 232, 270, "#f4efe2", 7, 6)
              + r_(-98, -114, 196, 198, "#2a2a44", 5)
              + p_("M -80 84 Q -70 -4 0 -6 Q 70 -4 80 84 Z", "#0d0c18") + c_(0, -38, 44, "#0d0c18")
              + t_(0, -14, "?", 90, "#ff3348", 8) + t_(0, 122, "¿QUIÉN?", 36, TINTA) + "</g>")
    fr = (mano_grande((850, 1185), (1140, 1490), "senala", 3.6, -1, angulo=math.radians(-138))
          + vial(u, 196, 1150, 0.9, -64))
    contenido = (f'<g transform="translate(52 0)">{foto}{familia}{cerco}</g>'
                 + aparece(sombra, 1.3, dur, 0.25) + hilo + c_(660, 496, 17, "#d8343f", 6))
    mover = transforma("translate", [0, 0.6], ["0 36", "0 0"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, capas(f_, m), detras=f"<g>{mover}{contenido}</g>",
                 delante=f'<g>{entra(0.1, 160, 200, dur, 0.5)}{fr}</g>',
                 atmosfera=nieve(22, 34, 4, 0.35), vineta=0.7, foco=(440, 660), t_foto=2.1)


def S003():
    """General: Max, policía, vuelve a casa bajo la nevada; la puerta está abierta y sale luz roja."""
    u, dur = "S003", DUR["S003"]
    f_ = noche_ny(u, 760, 14)
    casa = [p_("M 470 1090 V 250 H 1180 V 1090 Z", "#4a3150", 9),
            escenarios.ladrillos(u, 478, 290, 696, 800, "#5a3858", "#2e1c38", 0.9),
            r_(450, 244, 760, 56, "#2e2448", 8), p_("M 446 244 Q 700 214 1200 236 V 262 H 446 Z", "#eef4ff", 6)]
    for x, y, on in ((530, 350, True), (900, 350, False), (530, 560, False)):
        casa.append(r_(x, y, 130, 160, AMBAR if on else "#171a38", 9, 4) + p_(f"M {x + 65} {y} v 160 M {x} {y + 80} h 130", borde=7)
                    + r_(x - 14, y + 160, 158, 22, "#eef4ff", 6, 8))
    casa.append(puerta_roja(f"{u}pr", 760, 600, 200, 350, 0.25,
                            anima("opacity", [0, 0.1], [1, 1], dur)))
    for i in range(4):
        casa.append(r_(730 - i * 34, 950 + i * 36, 260 + i * 68, 36, "#8d9cc4", 7, 4)
                    + r_(724 - i * 34, 944 + i * 36, 272 + i * 68, 14, "#eef4ff", 4, 7))
    m = f'<g transform="translate(-60 0)">{"".join(casa)}</g>' + suelo_nevado(1086, 3) + farola(f"{u}fa", 150, 1120, 640, 1)
    a = Actor(MAX_POLI, POSES["caminar"], Vista(giro=62), CENO, (0.6, -0.2), borde="#ff5a64", luz=1,
              claves=[(1.4, {}), (2.1, {"pose": POSES["de_pie"].con(cabeza_baja=-8), "expresion": "sorpresa"})])
    enc = Encuadre(460, 1170, 0.74)
    camina = transforma("translate", [0, 0.05, 1.9], ["-210 0", "-210 0", "0 0"], dur, "0.3 0.2 0.3 1")
    pasos = "".join(aparece(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="10" fill="#4a5a8a"/>', t, dur)
                    for x, y, t in ((110, 1192, 0.1), (180, 1178, 0.4), (260, 1194, 0.8), (340, 1180, 1.2)))
    return Plano(u, dur, capas(f_, m), detras=pasos + sombra_suelo(460, 1166, 110),
                 actores=[(a, enc, camina)], atmosfera=nieve(3, 150, 4.5) + pulso(f"{u}pp", 800, 780, 340, 380, ROJO, 1.6, 0.3),
                 foco=(760, 760), vineta=0.66, t_foto=2.6)


def S004():
    """Sobre el hombro de Max: la casa llena de matones con los ojos rojos y armados."""
    u, dur = "S004", DUR["S004"]
    f_ = pared_interior(u, 960, "#6a2a48")
    m = [pulso(f"{u}l", 512, 420, 640, 520, ROJO, 0.9, 0.55),
         r_(130, 440, 210, 150, "#2f4a68", 10, 4) + p_("M 150 570 L 215 500 L 260 548 L 290 515 L 320 570 Z", "#c9d8f0"),
         r_(700, 400, 180, 230, "#171a38", 10, 4) + p_("M 790 400 v 230 M 700 515 h 180", borde=8),
         r_(720, 820, 280, 150, "#4a2a3a", 9, 30), p_("M 60 1000 l 150 -40 30 60 -160 50 Z", "#7a5a40", 7),
         p_("M 828 1010 l 60 -10 20 70 -70 14 Z", "#7a5a40", 7)]
    actores = []
    sh = []
    for i, (p, x, y, s, giro, pose, t, expr) in enumerate((
            (MATON2, 790, 1210, 0.95, -28, "arma_baja", 0.05, "furia"),
            (MATON3, 262, 1150, 0.86, 26, "decidido", 0.25, "feliz"),
            (MATON, 535, 1220, 1.02, -6, "apuntar", 0.15, "furia"))):
        base = POSES[pose].con(torso=10, cabeza_baja=8)
        giro_fin = Actor(p, base, Vista(giro=giro), expr, borde="#ff4658", luz=1 if x < 512 else -1,
                         parpadeos=(), fase=i * 0.7,
                         claves=[(0.6 + t, {}), (1.2 + t, {"pose": base.con(cabeza_ladeo=(-9, 10, -6)[i], torso=15)})])
        sh.append(sombra_suelo(x, y, 130))
        actores.append((giro_fin, Encuadre(x, y, s), entra(t, (160, -160, 0)[i], 30, dur, 0.4)))
    hombro = Actor(MAX_POLI, POSES["de_pie"].con(cabeza_baja=2), Vista(giro=158), CENO, borde="#ff4658", luz=1,
                   penumbra=0.35, parpadeos=())
    enc = Encuadre(130, 1800, 1.45)
    mano = mano_grande((858, 1270), (1080, 1600), "pistola", 3.0, -1, angulo=math.radians(-124))
    return Plano(u, dur, capas(f_, "".join(m)), detras="".join(sh),
                 actores=actores + [(hombro, enc, entra(0.05, -120, 40, dur, 0.5))],
                 delante=f'<g>{entra(0.3, 90, 200, dur, 0.5)}{mano}</g>',
                 atmosfera=destello(0.2, dur, ROJO, 0.4) + nieve(4, 20, 3.5, 0.3), vineta=0.72,
                 foco=(540, 640), t_foto=1.9)


def S005():
    """Picado: Max cae de rodillas junto a la cuna vacía; la puerta deja entrar la luz roja."""
    u, dur = "S005", DUR["S005"]
    f_ = pared_interior(u, 760, "#2e3a70", "#1f1a34")
    vent = (r_(130, 270, 250, 320, "#18245a", 12, 4)
            + f'<svg x="130" y="270" width="250" height="320" viewBox="0 0 250 320" overflow="hidden">{nieve(55, 40, 3, 0.9, 130)}</svg>'
            + p_("M 255 270 v 320 M 130 430 h 250", borde=10) + r_(112, 586, 286, 26, "#e8c9a0", 7, 8))
    m = (vent + puerta_roja(f"{u}pr", 690, 320, 230, 480, 0.4) + movil_cuna(440, 560, 0.9)
         + cuna(u, 400, 990, 1.0))
    chupete = (f'<g transform="translate(206 1140) rotate(-18)">' + c_(0, 0, 26, "#ff9ab0", 6)
               + c_(0, 0, 10, "#f6e3d6", 4) + p_("M 24 0 q 30 -20 40 0 q -10 24 -40 8", borde=9) + "</g>")
    marco = (f'<g transform="translate(470 1180) rotate(14)">' + r_(-66, -48, 132, 96, "#d8b285", 7, 6)
             + r_(-48, -32, 96, 64, "#c9d8f0", 4) + p_("M -30 -20 L 4 6 L -8 30 M 4 6 L 36 -16", borde=4) + "</g>")
    base = POSES["de_rodillas"].con(torso=14, cabeza_baja=8, brazo_a=((12, 10), (6, 24)), brazo_b=((12, 10), (6, 24)),
                                    mano_a="abierta", mano_b="abierta")
    a = Actor(MAX_POLI, base.con(torso=2, cabeza_baja=-4), Vista(giro=-34, picado=14), "miedo", (-0.8, 0.0),
              borde="#ff4658", luz=1, parpadeos=(),
              claves=[(0.5, {}), (1.5, {"pose": base, "expresion": ROTO, "mirada": (-0.3, 0.5)}), (2.4, {}),
                      (3.6, {"pose": base.con(torso=20, cabeza_baja=18, cabeza_ladeo=-8)})])
    enc = Encuadre(732, 1190, 0.98)
    cae = transforma("translate", [0, 0.5, 1.1], ["0 -80", "0 -80", "0 0"], dur, "0.55 0 0.85 0.4")
    return Plano(u, dur, capas(f_, m), detras=chupete + marco + sombra_suelo(732, 1176, 150, 0.5),
                 actores=[(a, enc, cae)], atmosfera=nieve(5, 14, 3, 0.25), vineta=0.8, foco=(480, 800), t_foto=3.0)


def S006():
    """Primerísimo plano: un matón de ojos rojos alza el vial azul."""
    u, dur = "S006", DUR["S006"]
    f_ = lienzo(u, "#0a1236", "#1c2660", "#3a1c48")
    f_ += pulso(f"{u}r", 180, 560, 420, 460, ROJO, 1.0, 0.5) + pulso(f"{u}b", 800, 900, 520, 560, VIAL, 1.6, 0.55)
    base = POSES["de_pie"].con(cabeza_baja=12, cabeza_ladeo=-6)
    a = Actor(MATON, base, Vista(giro=14), CENO, (0.3, 0.2), borde="#38b8ff", luz=1, parpadeos=(),
              claves=[(0.7, {}), (1.4, {"expresion": "furia", "mirada": (0.9, 0.4)}), (2.6, {}),
                      (3.2, {"expresion": "feliz", "mirada": (0.0, 0.0), "pose": base.con(cabeza_ladeo=8)})])
    enc = encuadrar("primer", a.esqueleto(), x=420, ajuste=0.94, dy=200)
    fr = (vial(u, 752, 856, 1.55, 10)
          + mano_grande((800, 1010), (990, 1500), "puno", 3.1, 1, MATON, angulo=math.radians(-112)))
    sube = entra(0.15, 60, 340, dur, 0.6)
    return Plano(u, dur, capas(f_), actores=[(a, enc)], delante=f"<g>{sube}{fr}</g>",
                 atmosfera=nieve(6, 40, 4.5, 0.5), rotulos=[rotulo("VALQUIRIA", 318, 96, "#ffffff", "#1f78c8", t=1.9)],
                 vineta=0.75, foco=(520, 760), t_foto=3.3)


def S007():
    """Americano: Max ingresa en la brigada antidroga, con la placa puesta."""
    u, dur = "S007", DUR["S007"]
    esc = escenarios.oficina(u, 760, paleta=dict(pared="#34487a", suelo="#1d2244", mesa="#5a3a34", luz=AMBAR))
    cartel = (f'<g>{entra(0.15, 0, -60, dur, 0.45)}' + r_(150, 262, 724, 168, "#14254a", 10, 16)
              + r_(166, 278, 692, 136, "none", 0, 10) + t_(512, 336, "BRIGADA", 58, "#ffffff", 0)
              + t_(512, 400, "ANTIDROGA", 66, "#ffcf5a", 0, ancho=560) + "</g>")
    corcho = (r_(116, 500, 200, 250, "#8a6a48", 9, 6)
              + "".join(r_(x, y, 62, 74, "#f4efe2", 4) + c_(x + 31, y + 28, 15, "#4a4a6a") for x, y in ((134, 520), (226, 534), (150, 636), (232, 650)))
              + p_("M 165 548 L 256 562 L 181 664 L 262 678", borde=4, color=ROJO))
    base = POSES["decidido"].con(cabeza_baja=2)
    a = Actor(MAX_POLI, POSES["de_pie"], Vista(giro=-8), CENO, borde=AMBAR, luz=1, parpadeos=(1.6,),
              claves=[(0.4, {}), (1.0, {"pose": base}), (1.5, {}),
                      (2.0, {"pose": base.con(cabeza_baja=10), "expresion": "determinacion"})])
    enc = encuadrar("americano", a.esqueleto(), x=470, ajuste=0.9, dy=150)
    otro = Actor(POLI, POSES["brazos_cruzados"], Vista(giro=-30), "neutral", luz=1, penumbra=0.45, borde=AMBAR,
                 parpadeos=(), fase=1.0)
    x_b, y_b = enc.punto(rig._punto_torso(a.esqueleto(), 112, 0.72, 1.06)[0])
    brilla = golpe(estrella(0, 0, 40, 9, 4, "#fff6c0"), x_b + 12, y_b - 22, 1.3, dur)
    return Plano(u, dur, capas(esc.fondo, esc.medio + corcho + cartel), actores=[(otro, Encuadre(830, 1330, 1.0)), (a, enc, entra(0.0, -90, 0, dur, 0.5))],
                 delante=brilla, atmosfera=nieve(7, 12, 3, 0.2), vineta=0.66, foco=(512, 640), t_foto=1.9)


def S008():
    """Gran general: encubierto, Max sigue el rastro de viales por una estación de metro abandonada."""
    u, dur = "S008", DUR["S008"]
    f_ = lienzo(u, "#0a0f2c", "#1d2a52", "#2e3a5e")
    boveda = [p_("M -60 1000 V 560 Q 512 60 1084 560 V 1000 Z", "#2b3a66", 10)]
    for i in range(1, 9):
        y = 560 + i * 45
        boveda.append(p_(f"M -60 {y} H 1084", borde=4, color="#1b2448"))
    for r in (150, 260):
        boveda.append(p_(f"M {512 - r} 900 V 700 Q 512 {700 - r * 1.5} {512 + r} 700 V 900 Z", "#151c3c" if r == 260 else "#06081a", 9))
    boveda.append(pulso(f"{u}tn", 512, 720, 200, 220, VIAL, 1.8, 0.55))
    boveda.append(r_(370, 410, 284, 76, "#e8e2cc", 8, 10) + t_(512, 466, "METRO", 56, TINTA))
    anden = [p_("M -160 900 H 1184 V 1700 H -160 Z", "#353a58", 8), p_("M -160 900 H 1184", borde=18, color="#c9a84a"),
             p_("M 432 900 L 80 1700 M 592 900 L 944 1700", borde=12, color="#1b1c30")]
    for x in (130, 894):
        anden.append(r_(x - 34, 420, 68, 700, "#4a5684", 9) + r_(x - 54, 400, 108, 44, "#6674a4", 8, 6)
                     + p_(f"M {x - 14} 470 V 1080", borde=8, color="#2e3862"))
    anden.append(brillo(f"{u}fo", 512, 560, 380, 240, AMBAR, 0.35, parpadeo=1.3))
    cajas = ""
    for x, y in ((200, 960), (262, 1010), (760, 940)):
        cajas += r_(x, y, 112, 86, "#7a5a3a", 7, 4) + vial(u, x + 56, y - 12, 0.32)
    rastro = "".join(golpe(vial(f"{u}r{i}", 0, 0, 0.26, g), x, y, 0.2 + i * 0.28, dur)
                     for i, (x, y, g) in enumerate(((150, 1210, -70), (270, 1170, 60), (680, 1090, -50), (600, 1010, 66))))
    maton = [persona(MATON2, "brazos_cruzados", 790, 1060, 0.46, -35, "desprecio", penumbra=0.3, parpadeos=()),
             persona(MATON3, "de_pie", 240, 940, 0.34, 30, "neutral", penumbra=0.35, parpadeos=())]
    a, enc = persona(MAX, "caminar", 480, 1155, 0.6, 58, CENO, borde="#38b8ff")
    camina = transforma("translate", [0, 0.05, dur - 0.2], ["-170 14", "-170 14", "40 -10"], dur, "0.3 0.1 0.5 1")
    cid = f"{u}inset"
    placa = (p_("M 0 -62 L 54 -40 Q 52 40 0 70 Q -52 40 -54 -40 Z", "#f3c84e", 9) + c_(0, -2, 22, "#fff0b0", 5)
             + t_(0, 44, "NYPD", 24, TINTA))
    solapa = (p_("M 250 240 L 470 240 L 470 600 L 318 600 L 372 420 L 304 392 Z", "#1d1c26", 10)
              + p_("M 372 420 L 420 600", borde=8, color="#3a3950"))
    guarda = transforma("translate", [0, 1.1, 2.3], ["0 0", "0 0", "120 6"], dur)
    inset = (f'<defs><clipPath id="{cid}"><path d="M 244 250 L 786 236 L 776 600 L 252 588 Z"/></clipPath></defs>'
             f'<g clip-path="url(#{cid})">' + r_(230, 220, 580, 400, "#3a4a7a") + r_(470, 220, 340, 400, "#1d1c26")
             + p_("M 470 220 L 560 620 L 470 620 Z", "#8b93a8", 8)
             + f'<g>{guarda}<g transform="translate(428 368) rotate(-8) scale(1.4)">{placa}</g>'
             + mano_grande((332, 530), (130, 700), "sujeta", 2.4, -1, angulo=math.radians(-48)) + "</g>"
             + f'<g transform="translate(178 0)">{solapa}</g></g>'
             + p_("M 244 250 L 786 236 L 776 600 L 252 588 Z", borde=22)
             + p_("M 244 250 L 786 236 L 776 600 L 252 588 Z", borde=8, color="#f4efe2"))
    return Plano(u, dur, capas(f_, "".join(boveda) + "".join(anden) + cajas), detras=rastro,
                 actores=maton + [(a, enc, camina)], delante=f'<g>{entra(0.2, 0, -90, dur, 0.45)}{inset}</g>',
                 atmosfera=niebla(u, 8, 1040, "#8fa0d8", 0.3, 5) + nieve(8, 16, 3, 0.25),
                 vineta=0.75, foco=(512, 800), t_foto=1.35)


def S009():
    """Medio a dos: Alex Balder, el único que conoce la tapadera, se lo dice en voz baja."""
    u, dur = "S009", DUR["S009"]
    f_ = noche_ny(u, 900, 31, empire=False)
    esc = escenarios.desenfocar(capas(f_, farola(f"{u}fa", 40, 1400, 1000, 1)), u, 4)
    base = POSES["de_pie"].con(cabeza_baja=4, cabeza_giro=-12)
    calla = base.con(brazo_a=((62, 34), (78, 40)), mano_a="abierta", cabeza_ladeo=-7, torso=5)
    alex = Actor(ALEX, base, Vista(giro=-24), "neutral", (-0.6, 0.0), borde=AMBAR, luz=-1, parpadeos=(0.9, 2.6),
                 claves=[(0.5, {}), (1.1, {"pose": calla, "expresion": "determinacion"}), (2.4, {}),
                         (3.0, {"mirada": (0.9, 0.0)})])
    maxa = Actor(MAX, POSES["de_pie"].con(cabeza_baja=6), Vista(giro=52), CENO, (0.6, 0.0), borde="#8fa8ff", luz=1,
                 parpadeos=(1.7,), claves=[(1.6, {}), (2.0, {"pose": POSES["de_pie"].con(cabeza_baja=14)}),
                                           (2.4, {"pose": POSES["de_pie"].con(cabeza_baja=4)})])
    e_alex = encuadrar("medio", alex.esqueleto(), x=660, ajuste=0.86, dy=250)
    e_max = encuadrar("medio", maxa.esqueleto(), x=250, ajuste=0.84, dy=330)
    return Plano(u, dur, esc, actores=[(maxa, e_max), (alex, e_alex, entra(0.05, 220, 0, dur, 0.45))],
                 atmosfera=nieve(9, 80, 5), rotulos=[rotulo("ALEX BALDER", 318, 82, t=0.9)],
                 vineta=0.68, foco=(560, 720), t_foto=2.0)


def S010():
    """Detalle: el retrato de Alex con crespón y el sello de culpable cayendo sobre la ficha de Max."""
    u, dur = "S010", DUR["S010"]
    f_ = lienzo(u, "#141c44", "#241c36", "#100c1a")
    f_ += "".join(p_(f"M -100 {y} Q 512 {y - 16} 1140 {y + 6}", borde=6, color="#342a4c") for y in range(160, 1600, 170))
    m = (pulso(f"{u}r", 40, 500, 520, 640, ROJO, 0.8, 0.6) + pulso(f"{u}b", 990, 500, 520, 640, "#2a6aff", 0.8, 0.6, 0.4))
    crespon = (p_("M 40 -222 L 190 -72 L 190 -130 L 98 -222 Z", "#0b0a12", 6))
    alex = foto_papel(f"{u}al", ALEX, 350, 540, 390, 490, -7, "ALEX BALDER", "neutral", "#a8a8b8", crespon)
    ficha = foto_papel(f"{u}mx", MAX, 660, 865, 420, 520, 6, "MAX PAYNE", CENO, "#c9b48a")
    rayas = "".join(p_(f"M 470 {y} h 380", borde=3, color="#8a7a5a", op=0.6) for y in range(690, 940, 50))
    sello = (f'<g transform="rotate(-14)">' + r_(-270, -74, 540, 148, "#f4efe2", 0, 14, op=0.55)
             + r_(-270, -74, 540, 148, "none", 0, 14)
             + p_("M -270 -60 Q -270 -74 -256 -74 H 256 Q 270 -74 270 -60 V 60 Q 270 74 256 74 H -256 Q -270 74 -270 60 Z",
                  borde=18, color="#d8162c")
             + t_(0, 36, "CULPABLE", 100, "#d8162c", 0, ancho=470) + "</g>")
    return Plano(u, dur, capas(f_, m),
                 detras=f'<g>{entra(0.0, -200, -40, dur, 0.4)}{alex}</g><g>{entra(0.5, 260, 60, dur, 0.4)}'
                        f'{ficha}</g>',
                 delante=golpe(sello, 604, 950, 1.55, dur),
                 atmosfera=nieve(10, 30, 4, 0.4) + destello(1.73, dur, ROJO, 0.4), vineta=0.66,
                 foco=(512, 720), t_foto=2.6)


def S011():
    """Contrapicado: Max corre hacia nosotros; a un lado la policía, al otro la mafia."""
    u, dur = "S011", DUR["S011"]
    f_ = noche_ny(u, 760, 42)
    m = (suelo_nevado(880, 11) + farola(f"{u}fa", 540, 900, 520, -1)
         + mueve(coche(f"{u}po", 330, 925, 0.62, "#27345e", True), [0, 0.1, 2.4], ["-300 0", "-300 0", "20 0"], dur, "0.16 1 0.3 1")
         + mueve(coche(f"{u}ma", 724, 930, 0.62, "#15121c", voltear=True), [0, 0.6, 2.9], ["300 0", "300 0", "-20 0"], dur, "0.16 1 0.3 1"))
    gente = [persona(POLI, "apuntar", 164, 1150, 0.58, 40, "furia", luz=1, borde=ROJO, parpadeos=()),
             persona(MAFIOSO, "apuntar", 836, 1150, 0.58, -40, "desprecio", luz=-1, borde=AMBAR, parpadeos=())]
    corre = POSES["correr"].con(torso=14, cabeza_baja=2, cabeza_giro=8)
    a = Actor(MAX, corre, Vista(giro=14, picado=-10), CENO, borde="#ff5a64", luz=1, parpadeos=(),
              claves=[(0.45, {"pose": corre.espejo()}), (0.9, {"pose": corre}), (1.35, {"pose": corre.espejo()}),
                      (1.8, {"pose": corre}), (2.25, {"pose": corre.espejo()}), (2.7, {"pose": corre}),
                      (3.4, {"expresion": "furia", "mirada": (-0.9, 0.0),
                             "pose": corre.con(cabeza_giro=-34)})])
    enc = Encuadre(512, 1270, 1.02)
    avanza = (f'<animateTransform attributeName="transform" type="translate" dur="0.45s" repeatCount="indefinite" '
              f'values="0 0;0 -20;0 0"/>')
    tiros = "".join(
        f'<g opacity="0">{anima("opacity", [0, t, t + 0.04, t + 0.2], [0, 0, 1, 0], dur)}'
        f'{brillo(f"{u}fg{x}_{int(t * 10)}", x, y, 140, 140, "#ffcf5a", 0.9)}{estrella(x, y, 56, 22, 9, "#fff2b0", 6)}</g>'
        for x, y, t in ((270, 1000, 1.1), (728, 1000, 1.9), (270, 1000, 3.2), (728, 1000, 3.6)))
    return Plano(u, dur, capas(f_, m), actores=gente + [(a, enc, avanza)], detras=sombra_suelo(512, 1262, 180, 0.45),
                 delante=tiros, atmosfera=nieve(11, 130, 5, 0.85, 340, -0.8) + rachas(11, 10), vineta=0.66,
                 foco=(512, 760), t_foto=2.0)


def S012():
    """Sobre el hombro: siguiendo los viales, Max llega a la puerta del laboratorio."""
    u, dur = "S012", DUR["S012"]
    f_ = pared_interior(u, 930, "#2a3a58", "#20243c")
    puerta = [pulso(f"{u}l", 620, 620, 520, 560, VIAL, 1.8, 0.6), r_(380, 300, 500, 650, "#56617e", 11, 14),
              r_(420, 340, 420, 610, "#0c2a4e", 8)]
    for y in (480, 620, 760):
        puerta.append(r_(420, y, 420, 16, "#8b93a8", 5))
        puerta += [vial(u, x, y - 46, 0.38) for x in range(474, 800, 74)]
    hojas = (mueve(r_(420, 340, 210, 610, "#6b7696", 9) + p_("M 600 380 V 910", borde=10), [0, 0.2, 1.4], ["0 0", "0 0", "-176 0"], dur)
             + mueve(r_(630, 340, 210, 610, "#6b7696", 9) + p_("M 660 380 V 910", borde=10), [0, 0.2, 1.4], ["0 0", "0 0", "176 0"], dur))
    cid = f"{u}vano"
    puerta.append(f'<defs><clipPath id="{cid}"><rect x="420" y="340" width="420" height="610"/></clipPath></defs>'
                  f'<g clip-path="url(#{cid})">{hojas}</g>')
    franjas = "".join(p_(f"M {x} 252 h 36 l -36 48 h -36 Z", "#f0c23b") for x in range(416, 920, 72))
    puerta.append(r_(380, 252, 500, 48, "#1a1a26", 8) + franjas)
    rastro = "".join(golpe(vial(f"{u}r{i}", 0, 0, 0.36, g), x, y, 0.1 + i * 0.22, dur)
                     for i, (x, y, g) in enumerate(((470, 1190, 72), (590, 1100, -60), (560, 1020, 74), (630, 978, -80))))
    base = POSES["de_pie"].con(cabeza_giro=10)
    a = Actor(MAX, base, Vista(giro=148), CENO, borde="#38b8ff", luz=1, parpadeos=(),
              claves=[(1.1, {}), (1.9, {"pose": base.con(cabeza_giro=44, cabeza_ladeo=6)})])
    enc = Encuadre(225, 1760, 1.38)
    return Plano(u, dur, capas(f_, "".join(puerta)), detras=rastro, actores=[(a, enc, entra(0.0, -100, 30, dur, 0.7))],
                 atmosfera=niebla(u, 12, 960, "#7ac8ff", 0.3, 4) + nieve(12, 12, 3, 0.2), vineta=0.72,
                 foco=(630, 620), t_foto=2.4)


def S013():
    """General: laboratorio militar; el proyecto secreto del que salió la droga."""
    u, dur = "S013", DUR["S013"]
    f_ = pared_interior(u, 1000, "#3a4a3c", "#1e261f")
    cuba = (pulso(f"{u}c", 512, 760, 420, 500, VIAL, 1.5, 0.7)
            + r_(362, 560, 300, 450, "#bfeaff", 10, 90, op=0.45) + r_(380, 640, 264, 356, VIAL, 0, 66)
            + "".join(f'<circle cx="{x}" cy="980" r="{r}" fill="#e4f8ff" opacity="0.85"><animate attributeName="cy" '
                      f'dur="{d}s" begin="-{d * k:.2f}s" repeatCount="indefinite" values="980;660"/></circle>'
                      for x, r, d, k in ((440, 16, 1.8, 0.1), (500, 9, 1.3, 0.5), (560, 20, 2.3, 0.7), (600, 11, 1.5, 0.3)))
            + p_("M 404 610 V 940", borde=18, color="#ffffff", op=0.6)
            + r_(340, 520, 344, 70, "#59634a", 10, 16) + r_(340, 976, 344, 76, "#59634a", 10, 16)
            + p_("M 362 540 C 200 500 200 260 120 200 M 662 540 C 824 500 824 260 904 200", borde=26, color="#232a1e"))
    mesa = ""
    for x in (84, 768):
        mesa += r_(x, 900, 190, 26, "#8b93a8", 7, 6) + p_(f"M {x + 20} 924 v 120 M {x + 170} 924 v 120", borde=14)
        mesa += "".join(vial(u, x + 40 + i * 55, 860, 0.3) for i in range(3))
    emblema = emblema_estrella(512, 410, 56) + r_(236, 250, 552, 74, "#1a2016", 8, 10) + t_(512, 304, "EJÉRCITO · EE. UU.", 48, "#d8dcc0", 0, ancho=500)
    soldado = persona(SOLDADO, "de_pie", 196, 1215, 0.82, 22, "neutral", borde="#38b8ff", luz=1)
    base = POSES["de_pie"].con(brazo_a=((14, 30), (-20, 90)), mano_a="sujeta", cabeza_baja=8)
    cien = Actor(CIENTIFICO, base, Vista(giro=-30), "neutral", borde="#38b8ff", luz=1, parpadeos=(0.8,),
                 claves=[(0.9, {}), (1.7, {"pose": base.con(cabeza_baja=-4, cabeza_giro=26), "expresion": "desprecio"})])
    sello = (r_(-280, -62, 560, 124, "#f4efe2", 0, 12, op=0.92)
             + p_("M -280 -62 H 280 V 62 H -280 Z", borde=16, color="#d8162c")
             + t_(0, 31, "ALTO SECRETO", 80, "#d8162c", 0, ancho=510))
    return Plano(u, dur, capas(f_, emblema + cuba + mesa), actores=[soldado, (cien, Encuadre(822, 1215, 0.8))],
                 delante=golpe(f'<g transform="rotate(-8)">{sello}</g>', 512, 1110, 0.8, dur),
                 atmosfera=niebla(u, 13, 1060, "#7ac8ff", 0.28, 4) + nieve(13, 10, 3, 0.2), vineta=0.7,
                 foco=(512, 700), t_foto=1.9)


def S014():
    """Viñeta de recuerdo, plano medio: Michelle junto a la cuna descubre una carpeta que no era para ella."""
    u, dur = "S014", DUR["S014"]
    f_ = pared_interior(u, 1010, "#c98a5e", "#7a4a3a")
    vent = (r_(170, 340, 240, 300, "#27346a", 12, 4)
            + f'<svg x="170" y="340" width="240" height="300" viewBox="0 0 240 300" overflow="hidden">{nieve(56, 34, 3, 0.9, 120)}</svg>'
            + p_("M 290 340 v 300 M 170 490 h 240", borde=10))
    m = (vent + brillo(f"{u}am", 780, 420, 460, 420, "#ffd98a", 0.75) + movil_cuna(740, 560, 0.8)
         + cuna(u, 750, 1150, 0.86))
    lee = Pose(brazo_a=((14, 24), (-30, 90)), brazo_b=((14, 24), (-30, 90)), mano_a="sujeta", mano_b="sujeta",
               cabeza_baja=14)
    a = Actor(MICHELLE, lee.con(cabeza_baja=2, cabeza_giro=26, cabeza_ladeo=8), Vista(giro=10), DULCE, (0.6, 0.0),
              borde="#ffd98a", luz=1, parpadeos=(0.5,),
              claves=[(0.7, {}), (1.3, {"pose": lee, "expresion": "neutral", "mirada": (0.0, 0.7)}), (1.7, {}),
                      (2.2, {"pose": lee.con(cabeza_baja=6), "expresion": "sorpresa", "mirada": (0.0, 0.2)})])
    enc = encuadrar("medio", a.esqueleto(), x=420, ajuste=0.82, dy=130)
    ax, ay = enc.punto(a.esqueleto().marca("mano_a"))
    bx, by = enc.punto(a.esqueleto().marca("mano_b"))
    cx, cy = (ax + bx) / 2, (ay + by) / 2 - 30
    carpeta = (f'<g transform="translate({f(cx)} {f(cy)}) rotate(-4)">' + p_("M -150 -92 H -46 L -24 -66 H 150 V 96 H -150 Z", "#c9a46a", 9)
               + r_(-118, -46, 236, 116, "#f4efe2", 6, 4) + t_(0, 6, "PROYECTO", 36, "#b3162c", 0)
               + t_(0, 48, "VALQUIRIA", 36, "#b3162c", 0) + "</g>")
    dedos = "".join(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="24" ry="34" fill="{MICHELLE.piel}" stroke="{TINTA}" stroke-width="7"/>'
                    for x, y in ((cx - 150, cy + 30), (cx + 150, cy + 30)))
    return Plano(u, dur, capas(f_, m), actores=[(a, enc)],
                 delante=f'<g>{entra(0.45, 0, 150, dur, 0.5)}{carpeta}{dedos}</g>',
                 atmosfera=vineta_comic(), vineta=0.45, foco=(480, 700), t_foto=2.5)


def S015():
    """Detalle: los documentos del proyecto en sus manos, dentro de la viñeta del recuerdo."""
    u, dur = "S015", DUR["S015"]
    f_ = lienzo(u, "#8a5236", "#5a3326", "#32190f")
    f_ += "".join(p_(f"M -100 {y} Q 512 {y + 20} 1140 {y - 10}", borde=6, color="#6d3f2a") for y in range(100, 1600, 130))
    m = brillo(f"{u}am", 260, 380, 520, 480, "#ffd98a", 0.6)
    hoja2 = (f'<g transform="translate(548 706) rotate(11)">' + r_(-280, -350, 560, 700, "#d9d2c0", 8, 6) + "</g>")
    lineas = "".join(p_(f"M -230 {y} H {230 - (y * 7) % 130}", borde=13, color="#4a4658") for y in range(-60, 270, 46))
    tachas = r_(-150, -28, 190, 36, "#14121c") + r_(20, 110, 170, 36, "#14121c") + r_(-230, 202, 150, 36, "#14121c")
    doc = (f'<g transform="translate(500 700) rotate(-4)">' + r_(-268, -338, 560, 710, "#05040f", op=0.35)
           + r_(-280, -355, 560, 710, "#f4efe2", 8, 6) + emblema_estrella(-184, -266, 42)
           + t_(56, -276, "EJÉRCITO", 52, "#2f3a2a") + t_(56, -222, "CONFIDENCIAL", 38, "#2f3a2a")
           + p_("M -240 -190 H 240", borde=8) + t_(0, -118, "PROYECTO VALQUIRIA", 46, TINTA, 0, ancho=480)
           + lineas + tachas
           + f'<g transform="translate(150 250)">{vial(u, 0, 0, 0.5, 14, False)}</g></g>')
    sello = (f'<g transform="rotate(-16)">' + r_(-200, -56, 400, 112, "#f4efe2", 0, 10, op=0.5)
             + p_("M -200 -56 H 200 V 56 H -200 Z", borde=14, color="#d8162c")
             + t_(0, 28, "SECRETO", 76, "#d8162c", 0, ancho=350) + "</g>")
    manos_ = (mano_grande((168, 1010), (-60, 1420), "sujeta", 3.2, -1, MICHELLE, angulo=math.radians(-44))
              + mano_grande((856, 1010), (1090, 1420), "sujeta", 3.2, 1, MICHELLE, angulo=math.radians(-136)))
    tiembla = ciclo("translate", ["0 0", "5 -4", "-3 3", "0 0"], 0.5)
    sube = transforma("translate", [0, 0.6], ["0 120", "0 0"], dur, "0.16 1 0.3 1")
    sombra = (f'<path d="M -100 -100 H 420 L 300 420 L -100 520 Z" fill="#0b0a1a" opacity="0">'
              f'{anima("opacity", [0, 1.6, 2.4], [0, 0, 0.45], dur)}</path>')
    return Plano(u, dur, capas(f_, m),
                 detras=f"<g>{sube}<g>{tiembla}{hoja2}{doc}{golpe(sello, 500, 830, 1.0, dur)}{manos_}</g></g>",
                 delante=sombra, atmosfera=vineta_comic(), vineta=0.45, foco=(500, 640), t_foto=2.3)


def S016():
    """Contrapicado: Nicole Horne, de blanco, en lo alto de su torre."""
    u, dur = "S016", DUR["S016"]
    f_ = lienzo(u, "#050a22", "#16245a", "#3a4e8c")
    f_ += escenarios.edificios(1190, 61, 100, 360, "#111a42", "#ffc25a", 0.34, ancho=(50, 100))
    f_ += nieve(61, 80, 3.5, 0.7, 180)
    m = "".join(r_(x, -200, 26, 1500, "#0d1230", 7) for x in (-10, 236, 764, 1008))
    m += r_(-160, 560, 1350, 22, "#0d1230", 6)
    m += r_(-160, 1190, 1350, 500, "#141024", 8)
    base = POSES["brazos_cruzados"].con(cabeza_baja=2, cabeza_giro=34)
    a = Actor(HORNE, base, Vista(giro=-18, picado=-15), GELIDA, (0.8, 0.0), borde="#8fd8ff", luz=1,
              parpadeos=(2.3,),
              claves=[(0.4, {}), (1.3, {"pose": base.con(cabeza_giro=8, cabeza_baja=10), "mirada": (0.0, 0.3)}),
                      (2.6, {}), (3.4, {"expresion": "desprecio", "pose": base.con(cabeza_giro=6, cabeza_baja=12, cabeza_ladeo=-7)})])
    enc = encuadrar("contrapicado", a.esqueleto(), x=512, ajuste=0.82, dy=235)
    mesa = (p_("M -160 1270 L 120 1200 H 904 L 1184 1270 V 1700 H -160 Z", "#241a3a", 10)
            + p_("M -160 1270 L 120 1200 H 904 L 1184 1270", borde=10, color="#6ac8ff")
            + vial(u, 196, 1160, 0.6) + vial(u, 300, 1185, 0.45)
            + r_(400, 1222, 350, 82, "#0d1230", 7, 10) + t_(575, 1280, "AESIR CORP.", 40, "#bfe8ff", 0, ancho=300))
    sube = transforma("translate", [0, 0.8], ["0 60", "0 0"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, capas(f_, m), actores=[(a, enc, sube)], delante=mesa,
                 atmosfera=destello(0.05, dur, "#cfe8ff", 0.4),
                 rotulos=[rotulo("NICOLE HORNE", 310, 80, "#ffffff", "#1f4a9a", t=1.5)], vineta=0.7,
                 foco=(512, 640), t_foto=3.5)


def S017():
    """Gran general: Max, diminuto, ante el rascacielos en plena ventisca."""
    u, dur = "S017", DUR["S017"]
    f_ = lienzo(u, "#040718", "#141f4c", "#40528a")
    f_ += escenarios.edificios(1080, 71, 120, 420, "#1a2454", "#ffc25a", 0.2)
    torre = [p_("M 352 1080 L 392 420 H 448 V 330 H 576 V 420 H 632 L 672 1080 Z", "#141a3c", 10),
             p_("M 512 330 V 222", borde=12), pulso(f"{u}an", 512, 226, 80, 80, ROJO, 0.9, 0.95)]
    for j in range(17):
        for i in range(5):
            x, y = 418 + i * 40, 500 + j * 34
            if (i * 5 + j * 7) % 6:
                torre.append(r_(x, y, 24, 18, "#8fd8ff" if (i + j) % 5 else "#ffcf7a", op=0.45 + ((i + j) % 4) * 0.15))
    torre.append(r_(432, 436, 160, 50, "#0b0f28", 6, 8) + t_(512, 474, "AESIR", 40, "#bfe8ff", 0, ancho=124))
    torre.append(r_(470, 992, 84, 88, AMBAR, 8, 6))
    rayo = (p_("M 830 -20 L 780 200 L 828 208 L 748 420 L 790 300 L 744 292 L 790 -20 Z", "#eaf6ff", 4, "#8fc8ff"))
    rayo = (f'<g opacity="0">{anima("opacity", [0, 0.25, 0.3, 0.42, 0.5, 0.75], [0, 0, 1, 0.2, 1, 0], dur)}{rayo}</g>')
    m = rayo + "".join(torre) + suelo_nevado(1076, 17) + farola(f"{u}fa", 150, 1150, 420, 1) + farola(f"{u}fb", 880, 1150, 420, -1)
    pasos = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.34:.0f}" fill="#4a5a8a"/>'
                    for x, y, r in ((452, 1320, 26), (510, 1284, 22), (474, 1246, 19), (520, 1218, 16)))
    base = POSES["decidido"].con(cabeza_baja=-10)
    a = Actor(MAX, POSES["caminar"], Vista(giro=172), CENO, borde="#8fd8ff", luz=1, parpadeos=(),
              claves=[(0.9, {}), (1.7, {"pose": base})])
    camina = transforma("translate", [0, 0.05, 1.7], ["-16 90", "-16 90", "0 0"], dur, "0.3 0.2 0.3 1")
    return Plano(u, dur, capas(f_, m), detras=pasos + sombra_suelo(504, 1205, 80),
                 actores=[(a, Encuadre(504, 1205, 0.46), camina)],
                 atmosfera=nieve(17, 190, 5, 0.9, 330, -0.8) + rachas(17, 16) + destello(0.3, dur, "#cfe8ff", 0.45),
                 foco=(512, 620), vineta=0.66, t_foto=2.2)


def S018():
    """Sobre el hombro, en la azotea: Max dispara y el helicóptero estalla."""
    u, dur = "S018", DUR["S018"]
    f_ = lienzo(u, "#060a22", "#182452", "#3c4c84")
    f_ += escenarios.edificios(1010, 81, 60, 260, "#141c44", "#ffc25a", 0.3, ancho=(40, 80))
    m = (p_("M -160 960 H 1184 V 1700 H -160 Z", "#4a5480", 9) + p_("M -160 960 H 1184", borde=20, color="#eef4ff")
         + '<ellipse cx="640" cy="1090" rx="330" ry="86" fill="none" stroke="#f0c23b" stroke-width="16"/>'
         + p_("M 582 1050 V 1134 M 698 1050 V 1134 M 582 1092 H 698", borde=16, color="#f0c23b")
         + "".join(pulso(f"{u}bz{x}", x, y, 44, 44, ROJO, 0.8, 0.95, x % 7 / 10) + c_(x, y, 9, "#ffb0b0", 4)
                   for x, y in ((316, 1090), (964, 1090), (640, 1004))))
    t = 1.05
    heli = (f'<g>{transforma("translate", [0, t, t + 0.5, dur], ["560 500", "540 440", "580 540", "640 760"], dur, "0.45 0 0.55 1")}'
            f'<g>{transforma("rotate", [0, t, t + 0.7, dur], [-4, -4, 18, 38], dur)}'
            f'<g transform="scale(-0.62 0.62)">{helicoptero(u)}</g></g></g>')
    base = POSES["apuntar"].con(cabeza_baja=-8, cabeza_giro=14, brazo_a=((122, 36), (146, 40)),
                                brazo_b=((12, 6), (8, 14)), mano_a="pistola", mano_b="puno")
    a = Actor(MAX, base, Vista(giro=140), CENO, borde="#ffa54a", luz=1, parpadeos=(),
              claves=[(t - 0.2, {}), (t - 0.08, {"pose": base.con(torso=-4)}), (t + 0.3, {"pose": base})])
    enc = Encuadre(260, 1660, 1.3)
    esq = a.esqueleto()
    mx, my = enc.punto(esq.marca("mano_a"))
    tiro = (f'<g opacity="0">{anima("opacity", [0, t - 0.25, t - 0.2, t], [0, 0, 1, 0], dur)}'
            f'{brillo(f"{u}fg", mx + 40, my - 60, 190, 190, "#ffcf5a", 0.95)}'
            f'{estrella(mx + 40, my - 60, 90, 36, 9, "#fff2b0", 7)}</g>')
    return Plano(u, dur, capas(f_, m), detras=heli + explosion(u, 700, 400, t, dur, 150),
                 actores=[(a, enc, entra(0.0, -80, 40, dur, 0.4))], delante=tiro,
                 atmosfera=nieve(18, 130, 5, 0.85, 340, -0.8) + rachas(18, 12) + destello(t, dur, "#ffd08a", 0.75),
                 foco=(600, 480), vineta=0.64, t_foto=1.55)


_ATADO = Pose(brazo_a=((14, 26), (-36, 82)), brazo_b=((14, 26), (-36, 82)), mano_a="puno", mano_b="puno")


def S019():
    """Plano medio: esposado entre dos policías, Max sonríe."""
    u, dur = "S019", DUR["S019"]
    f_ = noche_ny(u, 900, 19, empire=False)
    esc = escenarios.desenfocar(capas(f_, coche(f"{u}po", 750, 1010, 0.7, "#27345e", True)), u, 3)
    esc.medio += pulso(f"{u}r", 40, 640, 380, 520, ROJO, 0.7, 0.6) + pulso(f"{u}b", 990, 640, 380, 520, "#2a6aff", 0.7, 0.6, 0.35)
    base = _ATADO.con(cabeza_baja=16)
    a = Actor(MAX, base, Vista(giro=0), CENO, (0.0, 0.5), borde="#8fd8ff", luz=1, parpadeos=(0.3,),
              claves=[(0.9, {}), (1.6, {"pose": _ATADO.con(cabeza_baja=2, cabeza_ladeo=-5), "expresion": MEDIA,
                                        "mirada": (0.0, 0.0)})])
    enc = encuadrar("medio", a.esqueleto(), x=512, ajuste=0.9, dy=60)
    polis = []
    for x, giro, expr in ((138, 30, "neutral"), (890, -30, "desprecio")):
        p = Actor(POLI, POSES["de_pie"].con(cabeza_baja=4), Vista(giro=giro), expr, luz=-1 if x > 512 else 1,
                  penumbra=0.4, borde=ROJO if x < 512 else "#3a7aff", parpadeos=(), fase=x / 500)
        polis.append((p, encuadrar("medio", p.esqueleto(), x=x, ajuste=0.8, dy=120)))
    return Plano(u, dur, esc, actores=polis + [(a, enc)], delante=esposas(a, enc),
                 atmosfera=nieve(19, 100, 5.5), foco=(512, 620), vineta=0.66, t_foto=2.4)


def S020():
    """Gran general desde detrás de Max: a lo lejos, Alfred Woden asiente junto a su coche."""
    u, dur = "S020", DUR["S020"]
    f_ = noche_ny(u, 760, 52)
    m = (suelo_nevado(880, 20) + farola(f"{u}fa", 920, 1010, 640, -1)
         + coche(f"{u}lim", 650, 960, 0.6, "#0e0d16", voltear=False))
    base = POSES["de_pie"].con(brazo_b=((20, 8), (12, 16)), mano_b="puno", cabeza_baja=-2, cabeza_giro=-10)
    woden = Actor(WODEN, base, Vista(giro=-16), "neutral", borde=AMBAR, luz=1, parpadeos=(2.4,),
                  claves=[(1.2, {}), (1.7, {"pose": base.con(cabeza_baja=18)}), (2.2, {"pose": base}),
                          (2.6, {"pose": base.con(cabeza_baja=14), "expresion": "desprecio"}), (3.1, {"pose": base})])
    e_w = Encuadre(742, 1090, 0.62)
    mx, my = e_w.punto(woden.esqueleto().marca("mano_b"))
    baston = (p_(f"M {f(mx)} {f(my - 6)} L {f(mx + 14)} 1092", borde=17) + p_(f"M {f(mx)} {f(my - 6)} L {f(mx + 14)} 1092", borde=8, color="#8a5a34")
              + p_(f"M {f(mx - 20)} {f(my - 8)} Q {f(mx)} {f(my - 30)} {f(mx + 20)} {f(my - 8)}", borde=14, color="#f3c84e"))
    mira = POSES["de_pie"].con(cabeza_giro=14)
    a = Actor(MAX, mira.con(cabeza_baja=12), Vista(giro=146), CENO, borde=AMBAR, luz=1, parpadeos=(),
              claves=[(0.5, {}), (1.1, {"pose": mira.con(cabeza_giro=30)}), (2.4, {}),
                      (3.0, {"pose": mira.con(cabeza_giro=34, cabeza_ladeo=7)})])
    enc = Encuadre(230, 1780, 1.42)
    halo = pulso(f"{u}hw", 742, 820, 230, 320, AMBAR, 2.2, 0.55)
    return Plano(u, dur, capas(f_, m + halo), detras=sombra_suelo(742, 1084, 100) + baston,
                 actores=[(woden, e_w, entra(0.2, 60, 0, dur, 0.6)), (a, enc, entra(0.0, -90, 30, dur, 0.5))],
                 atmosfera=nieve(20, 110, 5) + rachas(20, 6, 0.2), foco=(720, 800), vineta=0.66, t_foto=2.8)


def S021():
    """Primerísimo: Max, esposado bajo la nieve, nos mira y pregunta con media sonrisa."""
    u, dur = "S021", DUR["S021"]
    f_ = noche_ny(u, 1000, 23)
    f_ += pulso(f"{u}r", 40, 820, 460, 600, ROJO, 0.9, 0.55) + pulso(f"{u}b", 990, 820, 460, 600, "#2a6aff", 0.9, 0.55, 0.45)
    esc = escenarios.desenfocar(capas(f_, farola(f"{u}fa", 930, 1260, 780, -1)), u, 5)
    base = _ATADO.con(cabeza_baja=10, cabeza_giro=-22)
    a = Actor(MAX, base, Vista(giro=0), CENO, (-0.7, 0.0), borde=AMBAR, luz=1, parpadeos=(2.2,),
              claves=[(0.2, {}), (0.8, {"pose": _ATADO.con(cabeza_baja=6), "mirada": (0.0, 0.0)}), (1.4, {}),
                      (2.1, {"pose": _ATADO.con(cabeza_baja=8, cabeza_ladeo=8), "expresion": MEDIA})])
    enc = encuadrar("primer", a.esqueleto(), x=512, ajuste=0.84, dy=180)
    acerca = transforma("translate", [0, dur], ["0 24", "0 -10"], dur)
    return Plano(u, dur, esc, actores=[(a, enc)], mover=acerca, atmosfera=nieve(21, 90, 6.5),
                 rotulos=[rotulo("¿Y TÚ?", 330, 104, t=0.35)], foco=(512, 700), vineta=0.74, t_foto=2.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ============================================================= hojas reparto

def hoja_personaje(uid):
    fondo = r_(-160, -200, W + 320, H + 400, "#e9ebf0")
    sombra = sombra_suelo(512, 1262, 230, 0.2)
    pose, giro, expr = {
        "max": (POSES["decidido"], 12, CENO), "michelle": (POSES["de_pie"], -12, DULCE),
        "alex": (POSES["de_pie"], 12, "neutral"), "horne": (POSES["brazos_cruzados"], -12, GELIDA),
        "matones": (POSES["decidido"].con(torso=8, cabeza_baja=8), 12, "furia"),
        "woden": (POSES["de_pie"].con(brazo_b=((20, 8), (12, 16)), mano_b="puno"), -12, "neutral"),
    }[uid]
    actor = Actor(REPARTO[uid], pose, Vista(giro=giro), expr, parpadeos=(), respira=False)
    enc = Encuadre(512, 1250, 1.3)
    delante = ""
    if uid == "woden":
        mx, my = enc.punto(actor.esqueleto().marca("mano_b"))
        d = f"M {f(mx)} {f(my)} L {f(mx + 26)} 1256"
        delante = p_(d, borde=30) + p_(d, borde=16, color="#8a5a34") + p_(
            f"M {f(mx - 34)} {f(my - 6)} Q {f(mx)} {f(my - 46)} {f(mx + 34)} {f(my - 6)}", borde=24, color="#f3c84e")
    return Plano(uid, 2.0, capas(fondo + sombra), actores=[(actor, enc)], delante=delante, camara=0,
                 vineta=0.0, t_foto=0.01)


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
