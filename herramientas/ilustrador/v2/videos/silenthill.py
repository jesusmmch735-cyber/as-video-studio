"""
«Silent Hill 2: la carta de Mary»: 19 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/silenthill.py                  # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/silenthill.py S003 maria hoja  # algo suelto

Salida: data/ilustraciones/silent_hill_2_la_historia_de_james/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Terror psicológico en clave cartoon: niebla en capas, óxido, linterna y ceniza.
La violencia nunca se enseña; se sugiere con sombras, fundidos y objetos.
"""
import json
import math
import random
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, suave, capsula, escribir,  # noqa: E402
                     transforma, ciclo, LLEGA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "silent_hill_2_la_historia_de_james"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-02" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, X1 = esc.X0, esc.X1

OXIDO = "#8e3b28"
OXIDO_CLARO = "#b45a34"
NIEBLA = "#c9ccc8"
PAPEL = "#efe6cf"
MANO_ESCRITA = "'Bradley Hand', 'Noteworthy', 'Segoe Print', cursive"


# ================================================================ reparto

JAMES = Personaje("james", piel="#e9bf9f", pelo=("james", "#a5824c"), ojos="#4f7386", superior="militar",
                  color="#606b3a", interior="#f0ede2", pantalon="#404b5e", zapatos="#33271d",
                  mandibula="cuadrada", corpulencia=1.0, accesorios=("ojeras", "bolsillos"))
MARY = Personaje("mary", piel="#f2cbb0", pelo=("bob", "#6b3f27"), ojos="#4c6b52", superior="camiseta",
                 color="#8ea2b6", pantalon="#f2cbb0", zapatos="#57372a", mandibula="fina",
                 corpulencia=0.86, accesorios=("pestanas", "vestido"))
MARY_ENFERMA = MARY.con(piel="#e4dcd4", color="#dde6ea", pantalon="#e4dcd4", ojos="#66756a",
                        accesorios=("pestanas", "ojeras"))
MARIA = Personaje("maria", piel="#f2c7a9", pelo=("bob", "#dcb45a"), ojos="#4c6b52", superior="camiseta",
                  color="#e2628f", pantalon="#f2c7a9", zapatos="#6b2436", mandibula="fina",
                  corpulencia=0.86, accesorios=("pestanas", "mechas", "falda_corta", "mariposa", "gargantilla"))

CANSADO = replace(cara.EXPRESIONES["neutral"], ceja_int=-7, ceja_ext=6, ceja_arco=2, parpado=0.38,
                  parpado_ang=-0.15, comisura_a=5, comisura_b=5, boca_ancho=25)
ATONITO = replace(cara.EXPRESIONES["sorpresa"], boca_abajo=17, boca_arriba=-7, pupila=0.62, ceja_int=-24,
                  ceja_ext=-6)
PANICO = replace(cara.EXPRESIONES["miedo"], boca_abajo=33, boca_ancho=36, pupila=0.45)
CULPA = replace(cara.EXPRESIONES["tristeza"], parpado=0.46, ceja_int=-20, comisura_a=12, comisura_b=12,
                boca_abajo=2, boca_arriba=-5)
CERRADOS = replace(CULPA, parpado=1.0, parpado_inf=0.55, lagrima=1)
ALIVIO = replace(cara.EXPRESIONES["tristeza"], ceja_int=-15, ceja_ext=8, parpado=0.28, comisura_a=-7,
                 comisura_b=-7, boca_ancho=30, boca_arriba=2, boca_abajo=8, lagrima=1)
DULCE = replace(cara.EXPRESIONES["feliz"], boca_ancho=33, boca_abajo=20, parpado=0.12, parpado_inf=0.24)
COQUETA = replace(cara.EXPRESIONES["feliz"], ceja_int=-4, ceja_ext=-12, parpado=0.36, parpado_inf=0.2,
                  boca_ancho=34, comisura_a=-6, comisura_b=-16, boca_abajo=18)
ENFERMA = replace(cara.EXPRESIONES["tristeza"], parpado=0.56, ceja_int=-14, boca_ancho=20, boca_arriba=-7,
                  boca_abajo=6, lagrima=0)


# ---------------------------------------------------------------- rasgos que la librería no trae

cara._PELOS["james"] = (14, -63, 6)
cara._PELOS["bob"] = (17, -60, 34)

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso


def _camino(pts, s, dx=60):
    return [(x + dx * s * k, y) for x, y, k in pts]


def pelo_delante(p, psi, o):
    base = _pelo_delante_base(p, psi, o)
    estilo, color = p.pelo
    s = math.sin(psi)
    ver = 1 if math.cos(psi) > -0.2 else 0
    if estilo == "james":
        # flequillo corto, peinado de lado y algo descuidado
        q = _camino([(-78, -78, .5), (-40, -108, .4), (18, -118, .4), (66, -96, .6), (82, -60, .6),
                     (60, -62, .9), (54, -36, 1), (38, -62, 1), (16, -44, 1), (6, -68, 1), (-22, -50, 1),
                     (-32, -72, 1), (-62, -56, .9), (-62, -74, .8)], s)
        return G(base, N("path", d=suave(q, tension=0.45), fill=color, stroke=TINTA, stroke_width=o * 0.75,
                         stroke_linejoin="round", opacity=ver),
                 N("path", d=suave([(-101, -22), (-70, -96), (0, -116), (70, -96), (101, -22), (92, 40), (62, 72),
                                    (34, 62), (12, 82), (-12, 64), (-36, 80), (-64, 66), (-92, 40)], tension=0.6),
                   fill=color, stroke=TINTA, stroke_width=o, stroke_linejoin="round",
                   opacity=1 if math.cos(psi) < -0.5 else 0),
                 N("path", d=suave(_camino([(-34, -96, .6), (6, -104, .6), (44, -90, .7)], s), cerrado=False),
                   fill="none", stroke=claro(color, 0.35), stroke_width=o, stroke_linecap="round", opacity=ver))
    if estilo == "bob":
        q = _camino([(-70, -88, .4), (-20, -116, .4), (50, -108, .5), (86, -66, .5), (70, -34, .8),
                     (36, -56, 1), (-4, -50, 1), (-44, -62, 1), (-78, -36, .7)], s)
        mechas = []
        if "mechas" in p.accesorios:
            for pts, c in (([(-50, -100), (-60, -82), (-68, -60)], "#8a5a30"),
                           ([(-6, -110), (0, -88), (-10, -58)], "#fbe7a8"),
                           ([(38, -104), (52, -82), (52, -56)], "#8a5a30")):
                mechas.append(N("path", d=suave(_camino([(x, y, .8) for x, y in pts], s), cerrado=False),
                                fill="none", stroke=c, stroke_width=o * 1.5, stroke_linecap="round", opacity=ver))
        return G(base, N("path", d=suave(q, tension=0.8), fill=color, stroke=TINTA, stroke_width=o * 0.8,
                         stroke_linejoin="round", opacity=ver),
                 N("path", d=suave(_camino([(-46, -98, .5), (4, -102, .6), (52, -86, .7)], s), cerrado=False),
                   fill="none", stroke=claro(color, 0.35), stroke_width=o, stroke_linecap="round", opacity=ver),
                 *mechas)
    return base


def pelo_detras(p, psi):
    estilo, color = p.pelo
    s = math.sin(psi)
    if estilo == "bob":
        pts = [(-112, -40), (-64, -118), (16 - 10 * s, -130), (94, -94), (118 - 8 * s, -20),
               (128 - 26 * s, 76), (92 - 30 * s, 104), (40, 92), (-40, 92), (-92 - 26 * s, 104),
               (-128 - 20 * s, 76)]
        return N("path", d=suave(pts), fill=oscuro(color, 0.16), stroke=TINTA, stroke_width=7)
    return _pelo_detras_base(p, psi)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s = math.sin(psi)
    extra = []
    if p.pelo[0] == "bob":
        for lado in (-1, 1):
            x0 = lado * 98 - 34 * s
            d = (f"M {f(x0 - lado * 22)} -70 Q {f(x0 + lado * 26)} -40 {f(x0 + lado * 20)} 30 "
                 f"Q {f(x0 + lado * 22)} 76 {f(x0 - lado * 6)} 92 Q {f(x0 - lado * 2)} 40 {f(x0 - lado * 16)} 6 "
                 f"Q {f(x0 - lado * 10)} -36 {f(x0 - lado * 22)} -70 Z")
            ver = 1 if math.cos(lado * 1.2 + psi) > -0.3 else 0
            extra.append(N("path", d=d, fill=p.pelo[1], stroke=TINTA, stroke_width=o * 0.9,
                           stroke_linejoin="round", opacity=ver))
            if "mechas" in ac:
                extra.append(N("path", d=f"M {f(x0)} -40 Q {f(x0 + lado * 14)} 10 {f(x0 + lado * 4)} 66",
                               fill="none", stroke="#8a5a30", stroke_width=o * 1.3, stroke_linecap="round",
                               opacity=ver))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 25 * k
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -14 l {f(lado * 14)} -9 M {f(xo)} -5 l {f(lado * 14)} -2",
                           fill="none", stroke=TINTA, stroke_width=o * 0.8, stroke_linecap="round", opacity=vis))
    if "guino" in ac:
        # el ojo derecho (de pantalla) se cierra en un guiño a los 0,75 s
        x, k, vis = cara._proy(0.43, psi, 85 - 12 * abs(s))
        tapa = (f'<animate attributeName="opacity" begin="0s" dur="{f(DUR["S009"])}s" fill="freeze" calcMode="discrete" '
                f'keyTimes="0;{0.75 / DUR["S009"]:.3f};{1.9 / DUR["S009"]:.3f}" values="0;1;0"/>')
        extra.append(G(N("ellipse", cx=x, cy=-7, rx=33 * k, ry=29, fill=p.piel),
                       N("path", d=f"M {f(x - 27 * k)} -10 Q {f(x)} 10 {f(x + 27 * k)} -10 M {f(x + 27 * k)} -10 "
                                   f"l 13 -5 M {f(x + 20 * k)} -3 l 11 5", fill="none", stroke=TINTA,
                         stroke_width=o * 1.2, stroke_linecap="round"),
                       opacity=0, extra=tapa))
    return G(_accesorios_base(p, psi, o), *extra)


def _poli(esq, pts, z=50):
    anc = esq.p.corpulencia
    q = [esq.xy(esq._torso((x * anc, y, z))) for x, y in pts]
    return "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z"


def _torso(esq, uid, o, luz):
    p = esq.p
    ac = p.accesorios
    capas = [_torso_base(esq, uid, o, luz)]
    visto = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0

    def forma(pts, fill, z=50, borde=0.7, op=visto):
        capas.append(N("path", d=_poli(esq, pts, z), fill=fill, stroke=TINTA, stroke_width=o * borde,
                       stroke_linejoin="round", opacity=op))

    if "bolsillos" in ac:
        # bolsillos de la chaqueta y la carta asomando en el del pecho
        forma([(18, 122), (26, 168), (56, 160), (48, 118)], PAPEL, 52, 0.6)
        forma([(12, 124), (58, 120), (57, 84), (14, 86)], oscuro(p.color, 0.1), 54, 0.6)
        forma([(10, 132), (60, 128), (59, 116), (12, 119)], claro(p.color, 0.1), 56, 0.6)
        forma([(-58, 120), (-14, 124), (-14, 88), (-57, 86)], oscuro(p.color, 0.1), 54, 0.6)
        forma([(-60, 128), (-12, 132), (-12, 119), (-59, 116)], claro(p.color, 0.1), 56, 0.6)
        for lado in (-1, 1):
            forma([(lado * 24, 44), (lado * 60, 42), (lado * 62, 8), (lado * 24, 8)], oscuro(p.color, 0.1), 50, 0.5)
    if "mariposa" in ac:
        # vientre al aire con el tatuaje
        forma([(-55, 58), (55, 58), (62, 8), (-62, 8)], p.piel, 44, 0.6, 1)
        for lado in (-1, 1):
            forma([(18, 34), (18 + lado * 22, 52), (18 + lado * 24, 36), (18 + lado * 6, 30)], "#3f4f8e", 52, 0.45)
            forma([(18, 30), (18 + lado * 18, 26), (18 + lado * 14, 12), (18 + lado * 3, 18)], "#6b79b8", 52, 0.4)
        forma([(16, 46), (20, 46), (20, 14), (16, 14)], TINTA, 54, 0.1)
    if "falda_corta" in ac:
        forma([(-60, 16), (60, 16), (88, -84), (30, -94), (-30, -94), (-88, -84)], "#8d2f36", 40, 1.1, 1)
        forma([(-61, 18), (61, 18), (64, 2), (-64, 2)], "#38202a", 46, 0.6, 1)
        forma([(-10, 18), (10, 18), (10, 2), (-10, 2)], "#d9b25a", 52, 0.5)
    if "vestido" in ac:
        forma([(-58, 30), (58, 30), (100, -138), (34, -148), (-34, -148), (-100, -138)], p.color, 40, 1.1, 1)
        forma([(-60, 36), (60, 36), (62, 14), (-62, 14)], oscuro(p.color, 0.22), 44, 0.6, 1)
        for x in (-42, 0, 42):
            forma([(x * 0.8, 10), (x * 1.5 - 4, -138), (x * 1.5 + 4, -138)], oscuro(p.color, 0.16), 42, 0)
    if "gargantilla" in ac:
        forma([(-26, 204), (26, 204), (26, 192), (-26, 192)], "#2a1a22", 40, 0.4)
    return G(*capas)


cara._accesorios = _accesorios
cara.pelo_delante = pelo_delante
cara.pelo_detras = pelo_detras
rig._torso = _torso


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def mover(t, de, a, dur, largo=0.55, curva=LLEGA):
    return transforma("translate", [0, t, t + largo], [de, de, a], dur, curva)


def opac(svg, tiempos, valores, dur, inicial=None):
    """Grupo cuya opacidad pasa por `valores` en los instantes `tiempos` (empiezan en 0)."""
    kt, v = [t / dur for t in tiempos], list(valores)
    if kt[-1] < 1:
        kt.append(1)
        v.append(v[-1])
    spl = ";".join([SUAVE] * (len(kt) - 1))
    return (f'<g opacity="{v[0] if inicial is None else inicial}"><animate attributeName="opacity" dur="{f(dur)}s" '
            f'fill="freeze" calcMode="spline" keyTimes="{";".join(f"{min(1, k):.4f}" for k in kt)}" '
            f'keySplines="{spl}" values="{";".join(f(x) for x in v)}"/>{svg}</g>')


def vaiven(dx=6, dy=4, periodo=1.6, fase=0.0):
    return ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0", f"{-dx} {-dy}", "0 0"], periodo, fase)


def circ(x, y, rad, fill, borde=0, op=1, extra="", color=TINTA):
    b = f' stroke="{color}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def elipse(x, y, rx, ry, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{op}">{extra}</ellipse>'


def texto(x, y, t, tam, color="#ffffff", borde=0, fuente="Arial Black, Arial", peso=900, mas="", ancla="middle"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="{fuente}" font-weight="{peso}" '
            f'font-size="{tam}" fill="{color}"{b}{mas}>{t}</text>')


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1, picado=0):
    """Personaje sin rig animado: figurantes, retratos y siluetas."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro, picado=picado))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, False)
    return en(x, y, escribir([arbol]), s)


def busto(p, x, y, s, uid, psi=0.0, expr="neutral", mirada=(0, 0), hombros=True, parpadeo=None):
    """Cabeza y hombros, para fotos, pantallas y la cama."""
    cuerpo = escribir([cara.pelo_detras(p, psi)])
    if hombros:
        cuerpo += p_("M -150 260 C -150 140 -80 112 0 112 C 80 112 150 140 150 260 Z", p.color, 9)
        cuerpo += p_("M -28 70 L -30 122 Q 0 150 30 122 L 28 70 Z", oscuro(p.piel, 0.14), 7)
    cuerpo += escribir([cara.cabeza(p, psi, expr, mirada, uid, 7.5, -1, parpadeo)])
    return en(x, y, cuerpo, s)


def teñir(contenido, color, uid, op=1.0):
    """Silueta de un color plano."""
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    matriz = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<defs><filter id="{uid}sil" x="-40%" y="-40%" width="180%" height="180%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{matriz}"/></filter></defs>'
            f'<g filter="url(#{uid}sil)" opacity="{op}">{contenido}</g>')


def borroso(contenido, uid, desv):
    return (f'<defs><filter id="{uid}bl" filterUnits="userSpaceOnUse" x="-1200" y="-1600" width="3400" height="3600">'
            f'<feGaussianBlur stdDeviation="{f(desv)}"/></filter></defs><g filter="url(#{uid}bl)">{contenido}</g>')


# ---------------------------------------------------------------- niebla, ceniza y luz

def niebla(uid, semilla, y, op=0.6, n=7, color=NIEBLA, rx=(260, 460), ry=(60, 130), deriva=130, alto=70):
    """Banco de niebla: masas blandas que se desplazan y respiran."""
    rnd = random.Random(semilla)
    gid = f"{uid}nb{semilla}"
    out = (f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
           f'<stop offset="0.55" stop-color="{color}" stop-opacity="{f(op * 0.6)}"/>'
           f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>')
    for i in range(n):
        x = -60 + (W + 120) * i / max(1, n - 1) + rnd.uniform(-90, 90)
        d = deriva * (1 if i % 2 else -1) * rnd.uniform(0.6, 1.2)
        out += (f'<g><ellipse cx="{f(x)}" cy="{f(y + rnd.uniform(-alto, alto))}" rx="{f(rnd.uniform(*rx))}" '
                f'ry="{f(rnd.uniform(*ry))}" fill="url(#{gid})"/>'
                f'{ciclo("translate", ["0 0", f"{f(d)} {f(rnd.uniform(-20, 20))}", "0 0"], rnd.uniform(5, 8), rnd.uniform(0, 4))}</g>')
    return out


def velo(uid, color=NIEBLA, arriba=0.0, abajo=0.3, y0=0, y1=H):
    gid = f"{uid}velo{int(y0)}_{int(y1)}"
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{color}" stop-opacity="{arriba}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="{abajo}"/></linearGradient></defs>'
            f'<rect x="{X0}" y="{f(y0)}" width="{X1 - X0}" height="{f(y1 - y0)}" fill="url(#{gid})"/>')


def ceniza(semilla, n=55, op=0.85, color="#e6e4de"):
    """Copos que caen girando."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, rad = rnd.uniform(0, W), rnd.uniform(3, 8)
        dur = rnd.uniform(4.5, 8.5)
        dx = rnd.uniform(-90, 60)
        c = color if i % 5 else "#8a8580"
        copo = (f'<path d="M {f(-rad)} 0 L {f(-rad * 0.2)} {f(-rad * 0.7)} L {f(rad)} {f(-rad * 0.1)} '
                f'L {f(rad * 0.1)} {f(rad * 0.6)} Z" fill="{c}" opacity="{f(op * rnd.uniform(0.45, 1))}">'
                f'{ciclo("rotate", ["0", "180", "360"], rnd.uniform(1.2, 2.8), 0, "0.4 0.3 0.6 0.7")}</path>')
        out += (f'<g><animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" '
                f'begin="{f(-rnd.uniform(0, dur))}s" repeatCount="indefinite" '
                f'values="{f(x)} -40;{f(x + dx * 0.3)} 520;{f(x + dx * 0.8)} 1040;{f(x + dx)} 1580"/>{copo}</g>')
    return out


def haz(uid, x0, y0, x1, y1, ancho, color="#fff3c4", op=0.55, tiembla=True):
    """Cono de linterna."""
    gid = f"{uid}haz{int(x0)}"
    a = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(a), math.cos(a)
    d = (f"M {f(x0 + nx * 12)} {f(y0 + ny * 12)} L {f(x1 + nx * ancho)} {f(y1 + ny * ancho)} "
         f"Q {f(x1 + math.cos(a) * ancho * 0.6)} {f(y1 + math.sin(a) * ancho * 0.6)} {f(x1 - nx * ancho)} {f(y1 - ny * ancho)} "
         f"L {f(x0 - nx * 12)} {f(y0 - ny * 12)} Z")
    anim = ciclo("rotate", [f"0 {f(x0)} {f(y0)}", f"3 {f(x0)} {f(y0)}", f"0 {f(x0)} {f(y0)}",
                            f"-2 {f(x0)} {f(y0)}", f"0 {f(x0)} {f(y0)}"], 2.4) if tiembla else ""
    return (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{f(x0)}" y1="{f(y0)}" '
            f'x2="{f(x1)}" y2="{f(y1)}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0.05"/></linearGradient></defs>'
            f'<g style="mix-blend-mode:screen">{anim}<path d="{d}" fill="url(#{gid})"/>'
            f'{circ(x0, y0, 16, "#fffbe6")}{atm.brillo(uid + "hz", x0, y0, 70, 70, color, 0.9)}</g>')


def manchas(semilla, x0, y0, x1, y1, n=18, color=OXIDO, op=0.6, tam=(12, 46)):
    """Óxido: manchas irregulares con chorretones."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y, t = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(*tam)
        pts = [(x + math.cos(a) * t * rnd.uniform(0.45, 1.1), y + math.sin(a) * t * 0.6 * rnd.uniform(0.45, 1.1))
               for a in (i * math.pi / 4 for i in range(8))]
        c = color if rnd.random() < 0.6 else OXIDO_CLARO
        out += p_(suave(pts), c, op=round(op * rnd.uniform(0.5, 1), 2))
        if rnd.random() < 0.45:
            out += p_(f"M {f(x)} {f(y)} v {f(t * rnd.uniform(1.2, 2.6))}", borde=round(t * 0.18, 1), color=c,
                      op=round(op * 0.7, 2))
    return out


# ================================================================ piezas propias

def recorte(uid, forma, contenido):
    return f'<defs><clipPath id="{uid}"><path d="{forma}"/></clipPath></defs><g clip-path="url(#{uid})">{contenido}</g>'


def piramide(uid, sombra=False, espada=True, aliento=True):
    """
    El del casco de pirámide. Coordenadas locales: pies en (0,0), mide ~970.
    `sombra` = tono plano para verlo a contraluz (conserva el filo del casco).
    """
    def c(color):
        return sombra or color

    piel, delantal, cuero = c("#8a766c"), c("#4b372f"), c("#2c2327")
    metal, metal2, metal3 = c("#74605a"), c("#54423f"), c("#96807a")
    b = 11

    def tubo(a, ra, z, rz, color):
        return (p_(capsula(a, ra, z, rz), color, b * 1.6) + p_(capsula(a, ra, z, rz), color))

    out = ""
    if espada:
        hoja = ("M 225 -330 L 318 -368 L 700 -96 L 734 24 L 588 16 L 232 -250 Z")
        out += (tubo((150, -418), 24, (252, -330), 24, c("#33282a")) + p_(hoja, metal, b)
                + p_("M 276 -320 L 690 -46 L 706 6 L 594 2 L 262 -262 Z", metal2)
                + p_("M 312 -354 L 692 -86", borde=8, color=c("#c3b4ac"))
                + p_("M 224 -388 L 190 -268 L 232 -250 L 268 -370 Z", c("#3a2d2c"), b))
        if not sombra:
            out += recorte(uid + "hoj", hoja, manchas(11, 270, -340, 720, 10, 22, op=0.85, tam=(14, 34)))
    # piernas y botas
    for lado in (-1, 1):
        out += tubo((lado * 66, -370), 62, (lado * 96, -60), 46, cuero)
        out += p_(f"M {lado * 56} -88 L {lado * 140} -84 L {lado * 176} -10 Q {lado * 176} 14 {lado * 140} 14 "
                  f"L {lado * 46} 14 Z", c("#201a1c"), b)
    # torso
    out += p_("M -112 -416 C -150 -520 -196 -600 -178 -672 C -130 -728 130 -728 178 -672 C 196 -600 150 -520 112 -416 Z",
              piel, b)
    if not sombra:
        out += (p_("M -100 -620 Q -50 -588 -4 -622 M 4 -622 Q 50 -588 100 -620 M 0 -600 V -470",
                   borde=8, color="#57463f")
                + p_("M 40 -712 C 160 -690 200 -620 150 -520 C 130 -470 110 -440 100 -420 L 40 -420 Z", "#6c5a53",
                     op=0.7))
    # delantal de cuero hasta las espinillas, con el bajo roto
    out += p_("M -118 -430 L 118 -430 L 168 -120 L 124 -150 L 92 -96 L 44 -140 L 2 -88 L -46 -138 L -90 -100 "
              "L -120 -156 L -170 -112 Z", delantal, b)
    out += p_("M -124 -450 H 124 L 128 -400 H -128 Z", c("#2a2024"), b)
    if not sombra:
        out += (p_("M -56 -400 L -78 -150 M 54 -396 L 80 -160", borde=7, color="#2a1e1c")
                + manchas(7, -110, -340, 110, -150, 12, op=0.75, tam=(12, 36)))
    # brazos: enorme el que arrastra la espada
    out += (tubo((-168, -640), 60, (-214, -500), 42, piel) + tubo((-214, -500), 44, (-216, -366), 32, piel)
            + circ(-216, -344, 42, piel, b)
            + p_("M -246 -336 v 30 M -224 -330 v 34 M -200 -332 v 30", borde=9, color=c("#57463f")))
    out += (tubo((168, -640), 64, (226, -520), 46, piel) + tubo((226, -520), 48, (172, -426), 34, piel)
            + circ(170, -418, 46, piel, b))
    if not sombra:
        out += p_("M -200 -410 l 34 6 M 194 -478 l 40 26", borde=20, color="#35282a")
    # hombrera y cuello
    out += p_("M -96 -700 Q 0 -650 96 -700 L 70 -780 L -70 -780 Z", c("#4f403c"), b)
    casco = ("M -330 -690 L 14 -968 L 196 -726 L 120 -668 L -40 -700 Z")
    cara_a = "M -330 -690 L 14 -968 L -40 -700 Z"
    cara_b = "M 14 -968 L 196 -726 L 120 -668 L -40 -700 Z"
    resp = ciclo("rotate", ["0 0 -720", "-2.2 0 -720", "0 0 -720"], 2.2) if aliento else ""
    cabeza = (p_(casco, metal, b * 1.5) + p_(cara_a, metal3) + p_(cara_b, metal2)
              + p_("M 14 -968 L -40 -700 M -330 -690 L -40 -700 L 120 -668", borde=b) + p_(casco, "none", b))
    if not sombra:
        cabeza += recorte(uid + "cas", casco, manchas(3, -200, -790, -40, -720, 9, op=0.9, tam=(12, 38))
                          + manchas(5, 0, -860, 120, -710, 9, op=0.9, tam=(12, 32)))
        for x, y in ((-270, -705), (-190, -712), (-110, -716), (20, -930), (70, -860), (120, -795), (160, -738),
                     (-36, -736)):
            cabeza += circ(x, y, 9, "#b9a49a", 5)
        cabeza += p_("M -150 -790 L -96 -800 M -168 -766 L -92 -778 M -186 -742 L -88 -756", borde=10,
                     color="#2a1e20")
    cabeza += p_("M -326 -692 L 12 -962", borde=7, color=c("#e0c8bb") if not sombra else "#c9745a")
    return out + g(cabeza, resp)


def criatura(uid, fase=0.0, color="#b4a094"):
    """Sin cara y envuelta en su propia piel. Pies en (0,0), mide ~460."""
    s1, s2 = color, oscuro(color, 0.3)
    cuerpo = ""
    for lado in (-1, 1):
        cuerpo += p_(capsula((lado * 30, -190), 34, (lado * 52, -14), 17), oscuro(color, 0.12), 14)
        cuerpo += p_(capsula((lado * 30, -190), 34, (lado * 52, -14), 17), oscuro(color, 0.12))
        cuerpo += elipse(lado * 60, -6, 30, 13, s2, 7)
    cuerpo += p_("M -40 -180 C -96 -224 -108 -300 -74 -356 C -54 -398 40 -404 72 -362 C 118 -302 92 -224 44 -180 Q 0 -150 -40 -180 Z",
                 s1, 9)
    cuerpo += p_("M 24 -396 C 100 -354 110 -250 44 -180 Q 20 -166 6 -170 C 66 -240 66 -320 24 -396 Z", s2, op=0.75)
    # brazos atrapados bajo la piel y pliegues tirantes
    cuerpo += p_("M -66 -330 C -40 -290 -52 -240 -10 -206 M 62 -336 C 40 -300 58 -250 14 -200", borde=8,
                 color=oscuro(color, 0.45))
    cuerpo += p_("M -58 -300 Q -6 -256 56 -300 M -60 -262 Q 0 -218 54 -258 M -40 -360 Q 0 -336 40 -364",
                 borde=4, color=oscuro(color, 0.38))
    cabeza = (p_("M -36 -376 C -76 -426 -60 -500 2 -508 C 62 -512 82 -448 46 -382 Q 6 -356 -36 -376 Z", s1, 9)
              + p_("M 20 -504 C 70 -486 76 -430 46 -382 L 22 -374 C 50 -420 48 -468 20 -504 Z", s2, op=0.75)
              + p_("M -40 -452 Q -4 -434 46 -458 M -18 -482 Q 8 -440 -2 -382 M -34 -414 Q -4 -402 30 -416",
                   borde=4, color=oscuro(color, 0.4)))
    tic = (f'<animateTransform attributeName="transform" type="rotate" dur="1.7s" begin="{f(-fase)}s" '
           'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.42;0.48;0.54;0.6;1" '
           'keySplines="0.45 0 0.55 1;0.1 0.9 0.2 1;0.1 0.9 0.2 1;0.1 0.9 0.2 1;0.45 0 0.55 1" '
           'values="-6 0 -380;4 0 -380;22 0 -380;-14 0 -380;14 0 -380;-6 0 -380"/>')
    lean = ciclo("rotate", ["-4 0 0", "4 0 0", "-4 0 0"], 2.2, fase)
    return g(cuerpo + g(cabeza, tic), lean)


def mano_suelta(x, y, angulo, espejo, k, manga=JAMES.color, largo=260, forma="sujeta", piel=JAMES.piel):
    """Mano grande en primer término con su manga. `angulo` en grados: hacia dónde apuntan los dedos."""
    a = math.radians(angulo)
    ux, uy = math.cos(a), math.sin(a)
    ini = (x - ux * largo, y - uy * largo)
    puno = (x - ux * 26 * k, y - uy * 26 * k)
    brazo = capsula(ini, 30 * k, puno, 20 * k)
    camisa = capsula((x - ux * 24 * k, y - uy * 24 * k), 17 * k, (x, y), 15 * k)
    mano = escribir([manos.mano(forma, (x, y), a, espejo, k, piel, 9, oscuro(piel, 0.2))])
    return (p_(brazo, manga, 16) + p_(brazo, manga) + p_(camisa, "#f0ede2", 7)
            + p_(capsula((puno[0] - ux * 20 * k, puno[1] - uy * 20 * k), 21 * k, puno, 21 * k), oscuro(manga, 0.18), 7) + mano)


def sobre(x, y, w, giro=0, nombre="James", remite="de Mary"):
    """El sobre de la carta, centrado en (x, y)."""
    h = w * 0.62
    w2, h2 = w / 2, h / 2
    s = (r(-w2 + 10, -h2 + 14, w, h, "#05040f", rx=10, op=0.35) + r(-w2, -h2, w, h, PAPEL, 8, rx=10)
         + p_(f"M {f(-w2)} {f(-h2)} L 0 {f(h * 0.04)} L {f(w2)} {f(-h2)}", borde=6, color="#9a8a6c")
         + p_(f"M {f(-w2)} {f(h2)} L {f(-w * 0.12)} {f(-h * 0.06)} M {f(w2)} {f(h2)} L {f(w * 0.12)} {f(-h * 0.06)}",
              borde=5, color="#b7a789")
         + circ(0, h * 0.04, w * 0.052, OXIDO, 5)
         + texto(0, h * 0.33, nombre, f(w * 0.15), "#2b2633", fuente=MANO_ESCRITA, peso=700)
         + texto(-w * 0.26, -h * 0.28, remite, f(w * 0.075), "#6a4a40", fuente=MANO_ESCRITA, peso=700)
         + manchas(21, -w2 + 30, -h2 + 20, w2 - 30, h2 - 20, 5, "#b59a6a", 0.45, (8, 22)))
    return en(x, y, s, 1, giro)


def cielo(uid, arriba="#6d7376", abajo="#b9bcb6"):
    return grad(f"{uid}cie", [(0, arriba), (1, abajo)]) + r(X0, -100, X1 - X0, H + 200, f"url(#{uid}cie)")


def fachada(x, base, w, h, color, semilla, detalle=True):
    """Casa de pueblo americano abandonada."""
    rnd = random.Random(semilla)
    y = base - h
    out = r(x, y, w, h, color, 6 if detalle else 0)
    if rnd.random() < 0.5:
        out += p_(f"M {x - 14} {y} L {x + w / 2} {y - 66} L {x + w + 14} {y} Z", oscuro(color, 0.14), 6 if detalle else 0)
    else:
        out += r(x - 10, y - 22, w + 20, 26, oscuro(color, 0.14), 6 if detalle else 0)
    hueco = oscuro(color, 0.45)
    for wy in range(int(y) + 36, int(base) - 130, 100):
        for wx in range(int(x) + 26, int(x + w) - 60, 80):
            out += r(wx, wy, 42, 62, hueco, 5 if detalle else 0)
            if detalle and rnd.random() < 0.4:
                out += p_(f"M {wx - 6} {wy + 10} L {wx + 48} {wy + 40} M {wx - 6} {wy + 46} L {wx + 48} {wy + 24}",
                          borde=9, color=oscuro(color, 0.2))
    out += r(x + w * 0.36, base - 112, w * 0.28, 112, hueco, 6 if detalle else 0)
    if detalle:
        out += r(x + 8, base - 148, w - 16, 26, "#5b3a32", 5)
        out += manchas(semilla + 9, x + 10, y + 10, x + w - 10, base - 40, 6, op=0.5, tam=(10, 30))
    return out


def calle(uid, hz=780, semilla=3):
    """Calle mayor vacía tragada por la niebla. -> (fondo, medio)."""
    fondo = cielo(uid, "#7d8486", "#c3c5bf")
    for i, (x, w, h) in enumerate(((150, 120, 250), (290, 90, 170), (420, 80, 300), (560, 110, 190), (700, 130, 270))):
        fondo += fachada(x, hz + 6, w, h, "#9ca09d", semilla + i, False)
    fondo += niebla(uid, semilla + 1, hz - 90, 0.8, 6, ry=(80, 160))
    medio = p_(f"M {X0} {hz} L {X1} {hz} L {X1} {H + 40} L {X0} {H + 40} Z", "#77766f")
    medio += p_(f"M 440 {hz} L 584 {hz} L 1110 {H + 40} L -90 {H + 40} Z", "#4f4e4c", 6)
    for i in range(6):
        t0, t1 = (i / 6) ** 1.7, ((i + 0.55) / 6) ** 1.7
        y0, y1 = hz + 8 + t0 * 760, hz + 8 + t1 * 760
        medio += p_(f"M {512 - 2 - t0 * 16} {f(y0)} L {512 + 2 + t0 * 16} {f(y0)} L {512 + 2 + t1 * 16} {f(y1)} "
                    f"L {512 - 2 - t1 * 16} {f(y1)} Z", "#c2a55c", op=0.75)
    medio += p_(f"M 300 {hz + 250} l 90 34 l -30 46 l 74 50 M 700 {hz + 140} l -52 30 l 30 40", borde=6, color="#2e2c2c")
    medio += manchas(semilla + 2, 150, hz + 80, 880, H - 100, 14, "#6a3f30", 0.45, (14, 50))
    for i, (x, w, h, base) in enumerate(((-90, 250, 470, 1010), (864, 260, 520, 1010))):
        medio += fachada(x, base, w, h, "#6f706d", semilla + 20 + i)
    for x in (262, 770):
        medio += r(x - 7, hz - 250, 14, 340, "#34302f", 4) + p_(f"M {x} {hz - 244} q {30 if x < 512 else -30} -30 {52 if x < 512 else -52} -6",
                                                              borde=9, color="#34302f")
    return fondo, medio


def rotulo_pueblo(uid, x, y, s=1.0):
    """Señal de carretera oxidada con el nombre del pueblo."""
    out = (r(-190, 80, 26, 330, "#4a3a34", 6) + r(164, 80, 26, 330, "#4a3a34", 6)
           + r(-240, -110, 480, 214, "#41564c", 9, rx=18) + r(-222, -92, 444, 178, "none", 0, rx=10)
           + p_("M -222 -82 H 222 M -222 80 H 222", borde=5, color="#d8d5c4")
           + texto(0, -40, "Bienvenido a", 40, "#d8d5c4", fuente="Georgia, serif", peso=700)
           + texto(0, 50, "SILENT HILL", 68, "#f1eedc", 9)
           + manchas(41, -230, -100, 230, 96, 9, op=0.55, tam=(12, 34)))
    return en(x, y, out, s, -3)


def coche_viejo(x, y, s=1.0):
    """Sedán abandonado visto de lado, con la puerta abierta."""
    out = (p_("M -230 -30 L -228 -92 Q -218 -108 -160 -112 L -96 -176 Q -84 -188 -60 -188 L 66 -186 Q 90 -184 108 -166 "
              "L 150 -116 L 220 -104 Q 244 -96 242 -70 L 240 -30 Z", "#5f6f74", 9)
           + p_("M -84 -116 L -44 -170 L 12 -170 L 12 -116 Z M 30 -116 V -170 L 76 -168 L 116 -116 Z", "#aab6b8", 7)
           + p_("M 14 -108 L -46 -130 L -74 -44 L 10 -24 Z", "#516065", 8))
    for wx in (-148, 160):
        out += circ(wx, -30, 44, "#1d1a1e", 8) + circ(wx, -30, 19, "#8d8a86", 6)
    out += manchas(17, -200, -100, 200, -44, 7, op=0.75, tam=(8, 22))
    return en(x, y, out, s)


def vhs(x, y, w, giro=0):
    h = w * 0.6
    s = (r(-w / 2, -h / 2, w, h, "#1d1c23", 9, rx=14)
         + r(-w * 0.42, -h * 0.4, w * 0.84, h * 0.38, PAPEL, 6, rx=6)
         + texto(0, -h * 0.15, "Mary y yo", f(w * 0.11), "#2b2633", fuente=MANO_ESCRITA, peso=700)
         + r(-w * 0.34, h * 0.07, w * 0.68, h * 0.3, "#3a3944", 6, rx=12))
    for cx in (-w * 0.2, w * 0.2):
        s += circ(cx, h * 0.22, h * 0.11, "#e8e4da", 5) + circ(cx, h * 0.22, h * 0.04, TINTA)
    return en(x, y, s, 1, giro)


def tele(uid, x, y, w, h, pantalla, resplandor="#a9c8e8", glitch=True, dur=4.0):
    """Televisor de tubo con mueble de madera; `pantalla` se recorta dentro."""
    m = 46
    px, py, pw, ph = x + m, y + m, w - m * 2 - 90, h - m * 2
    out = atm.brillo(uid + "tv", px + pw / 2, py + ph / 2, pw * 0.95, ph * 0.95, resplandor, 0.5)
    out += p_(f"M {x + w * 0.38} {y} L {x + w * 0.22} {y - 120} M {x + w * 0.5} {y} L {x + w * 0.72} {y - 130}",
              borde=11, color="#8d8a90")
    out += r(x, y, w, h, "#5c3d2a", 11, rx=34) + r(x + 16, y + 16, w - 32, h - 32, "#73503a", 6, rx=24)
    out += r(x + 40, y + h, 40, 46, "#3a271c", 7) + r(x + w - 80, y + h, 40, 46, "#3a271c", 7)
    for i in range(3):
        cy = y + h * 0.2 + i * 70
        out += circ(x + w - 66, cy, 24, "#c9c2b0", 7) + p_(f"M {x + w - 66} {cy} l 12 -16", borde=6)
    for i in range(7):
        out += p_(f"M {x + w - 92} {y + h * 0.66 + i * 17} h 52", borde=7, color="#2c1d14")
    clip = f"{uid}pant"
    out += (f'<defs><clipPath id="{clip}"><rect x="{f(px)}" y="{f(py)}" width="{f(pw)}" height="{f(ph)}" rx="46"/></clipPath></defs>'
            f'<g clip-path="url(#{clip})">{pantalla}')
    for yy in range(int(py), int(py + ph), 9):
        out += f'<path d="M {f(px)} {yy} h {f(pw)}" stroke="#05040f" stroke-width="2.5" opacity="0.22"/>'
    out += (f'<rect x="{f(px)}" y="{f(py - 90)}" width="{f(pw)}" height="60" fill="#ffffff" opacity="0.14">'
            f'<animate attributeName="y" dur="1.7s" repeatCount="indefinite" values="{f(py - 90)};{f(py + ph + 40)}"/></rect>')
    if glitch:
        for i, (fy, t) in enumerate(((0.3, 1.1), (0.72, 1.45), (0.52, 2.3))):
            out += (f'<rect x="{f(px)}" y="{f(py + ph * fy)}" width="{f(pw)}" height="{18 + i * 8}" fill="#e8f0ff" opacity="0">'
                    f'<animate attributeName="opacity" begin="{t}s" dur="0.16s" calcMode="discrete" values="0.55;0"/>'
                    f'<animate attributeName="x" begin="{t}s" dur="0.16s" values="{f(px - 60)};{f(px + 60)}"/></rect>')
    out += "</g>" + r(px, py, pw, ph, "none", 14, rx=46)
    out += p_(f"M {px + 34} {py + 90} Q {px + 36} {py + 32} {px + 104} {py + 30}", borde=14, color="#ffffff", op=0.35)
    return out, (px, py, pw, ph)


def cama(uid, x0, x1, y, color="#dfe4e6"):
    """Cama de hospital de frente y algo ladeada: colchón con sábana arrugada."""
    w = x1 - x0
    out = (r(x0 + 30, y + 140, 26, 200, "#8b939a", 7) + r(x1 - 56, y + 140, 26, 200, "#8b939a", 7)
           + r(x0, y, w, 170, color, 9, rx=36) + r(x0, y + 120, w, 70, "#a9b2b8", 9, rx=18))
    out += p_(f"M {x0 + 60} {y + 50} q {w * 0.2} 34 {w * 0.4} 4 M {x0 + w * 0.55} {y + 90} q {w * 0.15} -40 {w * 0.33} -16 "
              f"M {x0 + w * 0.3} {y + 100} q 60 -10 90 18", borde=6, color="#aab4bd")
    return out


def almohada(x, y, w, giro=0, color="#f2f1ea"):
    h = w * 0.52
    a, b = w / 2, h / 2
    d = (f"M {f(-a)} {f(-b)} C {f(-a * .4)} {f(-b * .72)} {f(a * .4)} {f(-b * .72)} {f(a)} {f(-b)} "
         f"C {f(a * .82)} {f(-b * .3)} {f(a * .82)} {f(b * .3)} {f(a)} {f(b)} "
         f"C {f(a * .4)} {f(b * .76)} {f(-a * .4)} {f(b * .76)} {f(-a)} {f(b)} "
         f"C {f(-a * .82)} {f(b * .3)} {f(-a * .82)} {f(-b * .3)} {f(-a)} {f(-b)} Z")
    s = (p_(d, color, 11)
         + p_(f"M {f(-a * .8)} {f(b * .5)} C {f(-a * .2)} {f(b * .86)} {f(a * .4)} {f(b * .5)} {f(a * .82)} {f(b * .66)} "
              f"C {f(a * .4)} {f(b * .8)} {f(-a * .4)} {f(b * .8)} {f(-a * .86)} {f(b * .82)} Z", "#c5c9cc")
         + p_(f"M {f(a * .5)} {f(-b * .72)} C {f(a * .86)} {f(-b * .3)} {f(a * .86)} {f(b * .3)} {f(a * .94)} {f(b * .9)} "
              f"C {f(a * .6)} {f(b * .66)} {f(a * .56)} {f(-b * .2)} {f(a * .5)} {f(-b * .72)} Z", "#d5d9da")
         + p_(f"M {f(-a * .6)} {f(-b * .52)} Q 0 {f(-b * .36)} {f(a * .5)} {f(-b * .54)}", borde=16, color="#ffffff")
         # la huella hundida en el centro
         + f'<defs><radialGradient id="hueco{int(w)}"><stop offset="0" stop-color="#9fa7b0" stop-opacity="0.95"/>'
           f'<stop offset="1" stop-color="#9fa7b0" stop-opacity="0"/></radialGradient></defs>'
         + elipse(0, -b * 0.02, a * 0.56, b * 0.54, f"url(#hueco{int(w)})")
         + p_(f"M {f(-a * .3)} {f(-b * .1)} Q {f(-a * .08)} {f(b * .2)} {f(a * .26)} {f(b * .04)} "
              f"M {f(-a * .2)} {f(-b * .28)} Q 0 {f(-b * .12)} {f(a * .2)} {f(-b * .3)}", borde=6, color="#a6adb6")
         + p_(f"M {f(-a * .86)} {f(-b * .66)} Q {f(-a * .56)} {f(-b * .3)} {f(-a * .34)} {f(-b * .26)} "
              f"M {f(a * .86)} {f(-b * .6)} Q {f(a * .56)} {f(-b * .34)} {f(a * .36)} {f(-b * .2)} "
              f"M {f(-a * .8)} {f(b * .6)} Q {f(-a * .56)} {f(b * .2)} {f(-a * .34)} {f(b * .2)} "
              f"M {f(a * .8)} {f(b * .56)} Q {f(a * .5)} {f(b * .18)} {f(a * .34)} {f(b * .22)}",
              borde=7, color="#9aa2aa"))
    return en(x, y, s, 1, giro)


def hospital(uid, hz=860, pared="#b9c6c4", noche=False):
    """Habitación de hospital: ventana, gotero y azulejo."""
    fondo = r(X0, -100, X1 - X0, hz + 100, pared) + r(X0, hz - 160, X1 - X0, 16, oscuro(pared, 0.2))
    for x in range(-100, 1150, 96):
        fondo += p_(f"M {x} {hz - 144} V {hz}", borde=4, color=oscuro(pared, 0.14))
    vx, vy = 600, 330
    fondo += r(vx, vy, 290, 320, "#2b3552" if noche else "#eef4f4", 10, rx=8)
    for i in range(9):
        fondo += r(vx + 6, vy + 10 + i * 34, 278, 13, "#8d9ba8" if noche else "#cfd9da", 0, op=0.85)
    fondo += p_(f"M {vx + 145} {vy} v 320", borde=9) + manchas(61, 0, 150, 1000, hz - 180, 7, "#8a7d62", 0.3, (16, 44))
    medio = r(X0, hz, X1 - X0, H - hz + 60, "#6d7a7c") + p_(f"M {X0} {hz} H {X1}", borde=8)
    for x in range(-700, 1800, 150):
        medio += p_(f"M {512 + (x - 512) * 0.45} {hz} L {x} {H}", borde=3, color="#56636a")
    return fondo, medio


def gotero(uid, x, y, s=1.0):
    out = (p_("M 0 0 V 560 M -70 580 L 0 540 L 70 580 M -50 0 H 50", borde=12, color="#8b939a")
           + r(-44, 16, 76, 118, "#cfe4e8", 7, rx=18) + r(-44, 70, 76, 64, "#9fc4d0", 0, rx=18)
           + p_("M -6 134 V 210 C -6 330 90 330 130 400", borde=5, color="#9fc4d0")
           + f'<circle cx="-6" cy="140" r="6" fill="#7fb0c4"><animate attributeName="cy" dur="0.9s" '
             f'repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="0.55 0 0.85 0.4" values="140;196"/></circle>')
    return en(x, y, out, s)


def lago(uid, hz=720):
    """Amanecer en el lago con el muelle en fuga. -> (fondo, medio)."""
    dur = DUR.get(uid, 4)
    fondo = grad(f"{uid}alba", [(0, "#4c5a7c"), (0.55, "#c08f8a"), (1, "#f7d29a")]) + r(X0, -100, X1 - X0, hz + 110, f"url(#{uid}alba)")
    sol = atm.brillo(uid + "sol", 512, hz - 40, 380, 300, "#ffe4a8", 0.95) + circ(512, hz - 40, 92, "#ffeec2")
    fondo += g(sol, transforma("translate", [0, dur], ["0 70", "0 -50"], dur))
    fondo += p_(f"M {X0} {hz} L {X0} {hz - 140} Q 60 {hz - 210} 190 {hz - 120} Q 300 {hz - 60} 400 {hz - 16} "
                f"L 640 {hz - 16} Q 760 {hz - 130} 880 {hz - 150} Q 1010 {hz - 210} {X1} {hz - 130} L {X1} {hz} Z", "#4d5266")
    medio = grad(f"{uid}agua", [(0, "#d9ab8c"), (0.25, "#8a8496"), (1, "#333c58")]) + r(X0, hz, X1 - X0, H - hz + 60, f"url(#{uid}agua)")
    rnd = random.Random(5)
    for i in range(46):
        y = hz + 8 + (i / 46) ** 1.3 * 620
        x = 512 + rnd.uniform(-1, 1) * (60 + (y - hz) * 0.9)
        w = 26 + (y - hz) * 0.14
        medio += (f'<path d="M {f(x - w)} {f(y)} h {f(w * 2)}" stroke="#ffe9b8" stroke-width="{f(3 + (y - hz) * 0.008)}" '
                  f'stroke-linecap="round" opacity="0.7"><animate attributeName="opacity" dur="{rnd.uniform(1.4, 2.8):.1f}s" '
                  f'repeatCount="indefinite" values="0.75;0.15;0.75"/></path>')
    medio += p_(f"M 430 {hz + 150} L 594 {hz + 150} L 900 {H + 60} L 124 {H + 60} Z", "#6b4a37", 9)
    for i in range(1, 11):
        t = (i / 11) ** 1.5
        y = hz + 150 + t * (H - hz - 90)
        medio += p_(f"M {f(430 - 306 * t)} {f(y)} L {f(594 + 306 * t)} {f(y)}", borde=round(3 + 6 * t, 1), color="#38251d")
    for x, y, s in ((424, hz + 160, 0.45), (600, hz + 160, 0.45), (318, hz + 370, 0.8), (706, hz + 370, 0.8)):
        medio += r(x - 18 * s, y - 100 * s, 36 * s, 160 * s, "#4a3226", 6, rx=8)
    return fondo, medio


def habitacion_hotel(uid, hz=900):
    fondo = r(X0, -100, X1 - X0, hz + 100, "#5a5148")
    for x in range(-130, 1180, 74):
        fondo += r(x, -100, 26, hz + 100, "#665b4f")
    fondo += manchas(71, 0, 60, 1020, hz - 100, 16, "#3d2a20", 0.5, (20, 60))
    medio = r(X0, hz, X1 - X0, H - hz + 60, "#3d2f28") + p_(f"M {X0} {hz} H {X1}", borde=8)
    return fondo, medio


def relampago(uid, x, y, rad):
    return atm.brillo(uid + "rl", x, y, rad, rad, "#d9dcc8", 0.35, parpadeo=2.2)


# ================================================================ planos

def _pasos(base, otra, t0, dur, cada):
    claves, k, i = [(t0, {})], t0 + cada, 0
    while k < dur - 0.05:
        claves.append((k, {"pose": otra if i % 2 == 0 else base}))
        k, i = k + cada, i + 1
    return claves


def S001():
    """Gancho: James sostiene la carta y levanta la vista."""
    uid, dur = "S001", DUR["S001"]
    fondo, medio = calle(uid, 760)
    capas = esc.desenfocar(esc.Capas(fondo, medio, ""), uid, 8)
    base = POSES["de_pie"].con(cabeza_baja=10, cabeza_ladeo=-4)
    alza = base.con(cabeza_baja=-2, cabeza_ladeo=3)
    james = Actor(JAMES, base, Vista(giro=6), CANSADO, (0.1, 0.85), parpadeos=(0.28, 2.9), borde="#e8ecea",
                  claves=[(0.5, {}), (1.15, {"pose": alza, "expresion": ATONITO, "mirada": (0, 0)})])
    enc = encuadrar("primer", james.esqueleto(), x=512, ajuste=0.77, dy=120)
    carta = (sobre(512, 1035, 470, -5) + mano_suelta(268, 1090, -18, 1, 2.6, largo=420)
             + mano_suelta(764, 1064, 198, -1, 2.6, largo=420))
    carta = g(g(carta, vaiven(3, 4, 1.3)), mover(0, "0 260", "0 0", dur, 0.6))
    return Plano(uid, dur, capas, actores=[(james, enc)], delante=carta,
                 atmosfera=niebla(uid, 40, 1330, 0.55, 5) + ceniza(1, 45),
                 rotulos=[rotulo("JAMES SUNDERLAND", 300, 63, color="#ffffff", caja=OXIDO, t=0.2)],
                 vineta=0.72, foco=(512, 640), t_foto=2.3)


def S002():
    """La tumba de Mary con su foto; la carta llega al final."""
    uid, dur = "S002", DUR["S002"]
    fondo = cielo(uid, "#5f676c", "#a9ada8")
    for x, s, sem in ((60, 0.9, 1), (940, 1.1, 2)):
        fondo += p_(f"M {x} 860 C {x - 16} 640 {x + 14} 520 {x} 330 M {x} 560 q {-90 * s} -30 {-130 * s} -130 "
                    f"M {x} 480 q {80 * s} -40 {100 * s} -150 M {x - 60} 505 q -30 -50 -20 -110", borde=20, color="#4b4b4b")
    for x, y, w in ((130, 780, 90), (250, 740, 60), (800, 760, 76), (890, 800, 96)):
        fondo += p_(f"M {x - w / 2} {y + 110} V {y} a {w / 2} {w / 2} 0 0 1 {w} 0 V {y + 110} Z", "#80847f", 6)
    fondo += niebla(uid, 5, 830, 0.8, 6)
    medio = r(X0, 1010, X1 - X0, 620, "#4d5148") + p_(f"M {X0} 1010 Q 512 970 {X1} 1010", "#4d5148", 7)
    piedra = ("M 232 1060 V 560 C 232 360 380 300 512 300 C 644 300 792 360 792 560 V 1060 Z")
    medio += p_(piedra, "#8d918e", 11) + p_("M 660 340 C 760 400 792 470 792 560 V 1060 H 690 Z", "#767a79")
    medio += p_("M 232 600 l 70 40 l -20 50 l 46 36", borde=6) + manchas(81, 250, 380, 770, 1000, 9, "#5d6a48", 0.55, (16, 40))
    # foto ovalada de Mary, sonriente
    medio += elipse(512, 535, 142, 172, "#c9a45a", 9) + elipse(512, 535, 122, 152, "#e8cfa0", 6)
    medio += (f'<defs><clipPath id="{uid}ov"><ellipse cx="512" cy="535" rx="119" ry="149"/></clipPath></defs>'
              f'<g clip-path="url(#{uid}ov)">{busto(MARY, 512, 545, 0.86, uid + "m", 0.06, DULCE)}</g>')
    medio += (texto(512, 784, "MARY", 84, "#2f3133", fuente="Georgia, serif", peso=700)
              + texto(512, 850, "SUNDERLAND", 48, "#2f3133", fuente="Georgia, serif", peso=700)
              + texto(512, 915, "† hace 3 años", 42, "#3a3d3f", fuente="Georgia, serif", peso=700))
    medio += r(212, 1056, 600, 62, "#6c706f", 9, rx=10)
    # vela y flores marchitas
    llama = g(p_("M 0 -46 C 22 -18 18 6 0 8 C -18 6 -22 -18 0 -46 Z", "#ffb04a", 5) + p_("M 0 -24 C 9 -10 8 2 0 3 C -8 2 -9 -10 0 -24 Z", "#fff0b0"),
              ciclo("scale", ["1 1", "0.86 1.16", "1.1 0.9", "1 1"], 0.7))
    medio += (atm.brillo(uid + "ve", 270, 990, 130, 130, "#ffb050", 0.7, parpadeo=1.9)
              + r(248, 1000, 44, 92, "#d9d3bc", 7, rx=8) + en(270, 996, llama))
    for i, (x, y, a) in enumerate(((700, 1040, -38), (748, 1050, -10), (790, 1070, 22))):
        medio += (p_(f"M {x - 40} {y + 80} Q {x - 10} {y + 20} {x} {y}", borde=8, color="#4f5a36")
                  + elipse(x, y, 30, 22, "#7a3a36" if i != 1 else "#8a5a44", 6))
    llega = g(g(sobre(530, 1085, 300, 9), vaiven(3, 3, 1.4)),
              transforma("translate", [0, 2.55, 3.25], ["560 -520", "560 -520", "0 0"], dur, "0.2 0.7 0.3 1"))
    llega += opac(atm.brillo(uid + "ca", 530, 1080, 280, 190, "#ffe9b0", 0.7), [0, 3.0, 3.6], [0, 0, 1], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio + llega, ""),
                 atmosfera=niebla(uid, 8, 1200, 0.5, 6) + ceniza(2, 50),
                 vineta=0.7, foco=(512, 620), t_foto=3.6)


def S003():
    """Detalle: la carta, escribiéndose ante los ojos."""
    uid, dur = "S003", DUR["S003"]
    fondo = r(X0, -100, X1 - X0, H + 200, "#33291f")
    for y in range(-60, 1600, 170):
        fondo += p_(f"M {X0} {y} q 400 26 800 0 t 500 0", borde=7, color="#221a13")
    hoja = (r(128, 224, 790, 1050, "#05040f", rx=14, op=0.4) + r(112, 204, 790, 1050, PAPEL, 9, rx=14)
            + manchas(91, 150, 240, 860, 1200, 9, "#c2a56e", 0.4, (18, 60))
            + p_("M 112 640 L 902 622", borde=4, color="#cdbd9a"))
    lineas = (("James:", 230, 350, 76, "start", 0.0), ("Te espero", 507, 470, 92, "middle", 0.25),
              ("en nuestro", 507, 572, 92, "middle", 0.75), ("lugar especial", 507, 676, 92, "middle", 1.25),
              ("en Silent Hill.", 507, 806, 104, "middle", 1.9), ("— Mary", 800, 918, 80, "end", 2.6))
    for i, (t, x, y, tam, ancla, t0) in enumerate(lineas):
        cid = f"{uid}l{i}"
        color = OXIDO if i == 4 else "#2b2a48"
        ancho = tam * len(t) * 0.62
        x0 = x if ancla == "start" else x - ancho / 2 if ancla == "middle" else x - ancho
        anim = (f'<animate attributeName="width" begin="{f(t0)}s" dur="0.55s" fill="freeze" calcMode="spline" '
                f'keyTimes="0;1" keySplines="0.4 0 0.6 1" values="0;{f(ancho + 120)}"/>')
        hoja += (f'<defs><clipPath id="{cid}"><rect x="{f(x0 - 50)}" y="{f(y - tam)}" width="0" height="{f(tam * 1.5)}">{anim}</rect></clipPath></defs>'
                 f'<g clip-path="url(#{cid})">{texto(x, y, t, tam, color, fuente=MANO_ESCRITA, peso=700, ancla=ancla)}</g>')
    # croquis del muelle del lago
    croquis = p_("M 200 1060 Q 330 1010 430 1050 Q 560 990 700 1040 L 830 1030 M 230 1110 h 120 M 650 1100 h 150 "
                 "M 440 1190 L 488 1066 L 548 1066 L 610 1190 M 472 1108 h 90 M 458 1146 h 124 M 486 1066 v -34 M 550 1066 v -34",
                 borde=6, color="#6a5a48")
    hoja += croquis
    dedos = (mano_suelta(128, 1150, -32, 1, 2.5, largo=330) + mano_suelta(892, 1150, 212, -1, 2.5, largo=330))
    cuerpo = g(g(hoja + dedos, vaiven(4, 5, 2.2)),
               transforma("rotate", [0, 0.6, dur], ["-4 512 760", "-1 512 760", "0.6 512 760"], dur, SUAVE))
    zoom = (f'<g transform="translate(512 640)"><g>{transforma("scale", [0, dur], ["1.0", "1.06"], dur)}'
            f'<g transform="translate(-512 -640)">{cuerpo}</g></g></g>')
    return Plano(uid, dur, esc.Capas(fondo, "", ""), delante=zoom, camara=0,
                 atmosfera=niebla(uid, 12, 1440, 0.4, 5) + ceniza(3, 30),
                 vineta=0.66, t_foto=3.4)


def S004():
    """Gran general: James entra andando en el pueblo vacío."""
    uid, dur = "S004", DUR["S004"]
    fondo, medio = calle(uid, 760, 3)
    medio += rotulo_pueblo(uid, 336, 585, 0.86)
    medio += coche_viejo(752, 1090, 0.76)
    medio += niebla(uid, 9, 790, 0.75, 6, ry=(60, 110))
    base = POSES["caminar"]
    otra = base.espejo()
    james = Actor(JAMES, base, Vista(giro=180), "neutral", parpadeos=(), claves=_pasos(base, otra, 0.0, dur, 0.55))
    avanza = transforma("translate", [0, dur], ["0 40", "0 -44"], dur, "0.3 0.2 0.7 0.8")
    sombra = elipse(512, 1170, 90, 18, "#1c1c20", op=0.45)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=g(sombra, avanza),
                 actores=[(james, Encuadre(512, 1175, 0.54), avanza)],
                 atmosfera=(niebla(uid, 14, 1010, 0.42, 6, deriva=190) + niebla(uid, 15, 1350, 0.6, 5, deriva=230)
                            + velo(uid, NIEBLA, 0.25, 0.0, 0, 620) + ceniza(4, 70)),
                 vineta=0.55, foco=(512, 740), t_foto=2.6)


def S005():
    """Sobre el hombro: la linterna descubre a las criaturas."""
    uid, dur = "S005", DUR["S005"]
    fondo, medio = calle(uid, 720, 31)
    fondo = fondo + r(X0, -100, X1 - X0, H + 200, "#1f2a2e", op=0.45)
    medio = medio + r(X0, 700, X1 - X0, H, "#10181c", op=0.45) + niebla(uid, 3, 760, 0.7, 6)
    bichos = ""
    for i, (x, y, s, t, fase) in enumerate(((455, 880, 0.56, 0.45, 0.6), (800, 965, 0.74, 0.9, 1.1),
                                            (605, 1120, 1.18, 0.1, 0.0))):
        cuerpo = criatura(f"{uid}c{i}", fase)
        if i < 2:
            cuerpo = borroso(cuerpo, f"{uid}c{i}", 5 if i == 0 else 2.5)
        sale = opac(cuerpo, [0, t, t + 0.9], [0.0 if i < 2 else 0.25, 0.0 if i < 2 else 0.25, 0.85 if i == 0 else 1], dur)
        acerca = (f'<g transform="translate({x} {y})"><g>{transforma("translate", [0, dur], ["0 -30", "0 46"], dur)}'
                  f'<g>{transforma("scale", [0, t, dur], [f(s * 0.82), f(s * 0.84), f(s * 1.1)], dur)}{sale}</g></g></g>')
        bichos += acerca + niebla(f"{uid}n{i}", 20 + i, y + 10, 0.55, 4, rx=(160, 280), ry=(40, 80), alto=20)
    base = POSES["de_pie"].con(brazo_b=((26, 62), (14, 90)), mano_b="puno", cabeza_ladeo=4)
    james = Actor(JAMES, base, Vista(giro=158), PANICO, parpadeos=(), borde="#fff0b8", luz=1, penumbra=0.25,
                  claves=[(0.5, {}), (1.0, {"pose": base.con(torso=-7, cabeza_ladeo=-3)})])
    enc = encuadrar("sobre_hombro", james.esqueleto(), x=215, ajuste=0.95, dy=60)
    luz = haz(uid, 330, 1000, 660, 690, 270, op=0.85)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=bichos + luz, actores=[(james, enc)],
                 atmosfera=niebla(uid, 17, 1330, 0.45, 5) + ceniza(5, 55),
                 vineta=0.78, foco=(590, 800), t_foto=2.4)


def S006():
    """Medio: James huye mientras la silueta enorme crece a su espalda."""
    uid, dur = "S006", DUR["S006"]
    fondo, medio = calle(uid, 800, 44)
    fondo += r(X0, -100, X1 - X0, 1100, "#4a2a26", op=0.38)
    sombra = teñir(piramide(uid + "p", "#1a1216", aliento=False), "#21161b", uid + "p")
    mons = (f'<g transform="translate(610 1090)"><g>'
            f'{transforma("translate", [0, dur], ["60 -30", "-30 20"], dur)}<g>'
            f'{transforma("scale", [0, 0.2, dur], ["0.62", "0.66", "0.92"], dur)}'
            f'{opac(sombra, [0, 0.9], [0.35, 0.96], dur)}</g></g></g>')
    mons += niebla(uid, 6, 900, 0.7, 6)
    base = POSES["correr"].con(mano_a="abierta", mano_b="puno", torso=14, cabeza_giro=4)
    otra = base.espejo().con(cabeza_giro=4, torso=14, mano_a="abierta", mano_b="puno")
    james = Actor(JAMES, base, Vista(giro=-24), PANICO, (0.4, 0), parpadeos=(), borde="#ffb07a", luz=1,
                  claves=_pasos(base, otra, 0.0, dur, 0.27))
    enc = encuadrar("americano", james.esqueleto(), x=300, ajuste=0.9, dy=250)
    bote = ciclo("translate", ["0 0", "0 -26", "0 0"], 0.27)
    temblor = ciclo("translate", ["0 0", "5 -3", "-4 4", "3 2", "0 0"], 0.3)
    return Plano(uid, dur, esc.Capas(fondo, medio + g(mons, temblor), ""), actores=[(james, enc, bote)],
                 atmosfera=niebla(uid, 16, 1350, 0.65, 5, deriva=260) + ceniza(6, 55),
                 vineta=0.72, foco=(512, 700), t_foto=1.9)


def S007():
    """Contrapicado: el monstruo avanza arrastrando la espada."""
    uid, dur = "S007", DUR["S007"]
    fondo = cielo(uid, "#2a1a1c", "#c9b6a4")
    fondo += atm.brillo(uid + "so", 470, 520, 560, 520, "#e8a878", 0.75)
    for x, w, h, inc in ((-60, 230, 760, 70), (870, 240, 820, -70)):
        fondo += p_(f"M {x} 1150 L {x + inc} {1150 - h} L {x + w + inc} {1150 - h + 60} L {x + w} 1150 Z", "#3a2a2a", 8)
        for k in range(5):
            fondo += r(x + 60 + inc * (1 - k / 5) * 0.8, 1150 - h + 120 + k * 120, 46, 66, "#1d1416", 5)
    medio = p_(f"M {X0} 1100 L {X1} 1100 L {X1} {H + 60} L {X0} {H + 60} Z", "#3b2e2c", 8)
    for x in range(-500, 1600, 210):
        medio += p_(f"M {512 + (x - 512) * 0.3} 1100 L {x} {H}", borde=6, color="#261b1b")
    medio += niebla(uid, 7, 1060, 0.75, 7)
    mons = piramide(uid + "p")
    mons = (f'<g transform="translate(378 1235)"><g>{transforma("translate", [0, dur], ["40 -24", "-6 10"], dur, "0.3 0.2 0.6 1")}'
            f'<g>{transforma("scale", [0, 0.5, dur], ["0.9", "0.92", "1.0"], dur)}'
            f'{g(mons, ciclo("rotate", ["-1.6", "1.6", "-1.6"], 1.5))}</g></g></g>')
    chispas = ""
    rnd = random.Random(8)
    for i in range(22):
        a, d = rnd.uniform(-2.9, -1.2), rnd.uniform(60, 190)
        t = rnd.uniform(0.3, 0.55)
        chispas += (f'<path d="M 0 0 l {f(math.cos(a) * 24)} {f(math.sin(a) * 24)}" stroke="#ffc46a" stroke-width="7" stroke-linecap="round">'
                    f'<animateTransform attributeName="transform" type="translate" dur="{f(t)}s" begin="{f(-rnd.uniform(0, t))}s" '
                    f'repeatCount="indefinite" values="0 0;{f(math.cos(a) * d)} {f(math.sin(a) * d + 40)}"/>'
                    f'<animate attributeName="opacity" dur="{f(t)}s" repeatCount="indefinite" values="1;0"/></path>')
    chispas = en(846, 1192, atm.brillo(uid + "ch", 0, 0, 110, 70, "#ffb050", 0.9, parpadeo=0.8) + chispas)
    return Plano(uid, dur, esc.Capas(fondo, medio + mons, ""), detras=chispas,
                 atmosfera=niebla(uid, 18, 1380, 0.6, 5, deriva=220) + ceniza(7, 60, color="#e8c9b0"),
                 vineta=0.66, foco=(400, 500), t_foto=1.9)


def _parque(uid, hz=800):
    """Mirador junto al lago, con barandilla."""
    fondo = cielo(uid, "#6b7176", "#c6c4bc")
    fondo += p_(f"M {X0} {hz - 80} Q 200 {hz - 190} 420 {hz - 90} Q 700 {hz - 190} {X1} {hz - 100} V {hz} H {X0} Z", "#8c928e")
    fondo += niebla(uid, 2, hz - 60, 0.85, 6)
    medio = r(X0, hz, X1 - X0, 150, "#8d999c") + r(X0, hz + 140, X1 - X0, H, "#66655c")
    medio += p_(f"M {X0} {hz + 30} H {X1} M {X0} {hz + 96} H {X1}", borde=16, color="#3f3836")
    for x in range(-60, 1120, 130):
        medio += r(x, hz + 16, 20, 160, "#3f3836", 4)
    medio += manchas(33, 0, hz + 20, 1000, hz + 120, 14, op=0.8, tam=(8, 18))
    return fondo, medio


def S008():
    """Americano: María aparece; la foto de Mary se coloca a su lado."""
    uid, dur = "S008", DUR["S008"]
    fondo, medio = _parque(uid, 820)
    base = POSES["de_pie"].con(brazo_a=((10, 0), (6, 6)), brazo_b=((30, -6), (-30, 30)), mano_b="puno",
                               cabeza_ladeo=-6, ladeo=-3, pierna_a=((8, 0), (4, 0)), pierna_b=((2, 14), (-2, 2)))
    otra = base.con(cabeza_ladeo=7, ladeo=2)
    maria = Actor(MARIA, base, Vista(giro=-14), "neutral", (-0.4, 0), parpadeos=(1.5,), borde="#f4e8e0",
                  claves=[(0.9, {}), (1.5, {"pose": otra, "expresion": COQUETA, "mirada": (0, 0)})])
    enc = encuadrar("americano", maria.esqueleto(), x=655, ajuste=0.93, dy=70)
    aparece = opac(niebla(uid, 5, 800, 0.9, 5, rx=(200, 320), ry=(160, 260)), [0, 1.1], [1, 0.15], dur)
    foto = (r(-132, -160, 264, 330, "#f4f1e8", 9, rx=10) + r(-108, -136, 216, 236, "#d8b98e", 6)
            + f'<defs><clipPath id="{uid}fo"><rect x="-108" y="-136" width="216" height="236"/></clipPath></defs>'
            + f'<g clip-path="url(#{uid}fo)">{busto(MARY, 0, -10, 0.76, uid + "f", 0.06, DULCE)}</g>'
            + texto(0, 146, "Mary", 48, "#2b2633", fuente=MANO_ESCRITA, peso=700))
    mano = en(258, 770, foto, 1.0, -7) + mano_suelta(196, 1018, -68, 1, 2.2, largo=520)
    mano = g(g(mano, vaiven(3, 4, 1.8)), mover(0.45, "-420 280", "0 0", dur, 0.7))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(maria, enc, mover(0, "30 30", "0 0", dur, 0.8))],
                 delante=mano,
                 atmosfera=aparece + niebla(uid, 19, 1330, 0.55, 5) + ceniza(8, 40),
                 rotulos=[rotulo("MARÍA", 300, 92, color="#ffffff", caja="#c2457a", t=0.35)],
                 vineta=0.6, foco=(560, 640), t_foto=2.4)


def S009():
    """Contrapicado: guiño y beso lanzado."""
    uid, dur = "S009", DUR["S009"]
    fondo = cielo(uid, "#2c2432", "#8a5a6e")
    fondo += atm.brillo(uid + "r", 700, 420, 420, 420, "#ff5a9a", 0.65, parpadeo=1.6)
    for y in (230, 330):
        fondo += p_(f"M 700 {y} c 40 -60 130 -10 0 80 c -130 -90 -40 -140 0 -80 Z", borde=14, color="#ff8ab8", op=0.55)
    for x in (30, 180, 860):
        fondo += r(x, 200, 120, 900, "#3a2a38", 7)
        for k in range(7):
            fondo += r(x + 30, 240 + k * 120, 60, 74, "#1c1420", 5)
    medio = niebla(uid, 4, 930, 0.6, 6, "#d9b8c4")
    jarra = POSES["de_pie"].con(brazo_a=((46, -4), (-56, 18)), mano_a="puno", brazo_b=((26, 46), (168, 62)),
                                mano_b="abierta", ladeo=-7, cabeza_ladeo=11,
                                pierna_a=((3, 0), (1, 0)), pierna_b=((14, 12), (6, 4)))
    beso = jarra.con(brazo_b=((58, 50), (110, 62)), cabeza_ladeo=6, ladeo=-4)
    guapa = MARIA.con(accesorios=MARIA.accesorios + ("guino",))
    maria = Actor(guapa, jarra, Vista(giro=12, picado=-12), COQUETA, (0, 0), parpadeos=(), borde="#ff7ab0", luz=1,
                  claves=[(0.2, {}), (1.0, {"pose": jarra.con(cabeza_ladeo=-2, ladeo=-9)}), (1.35, {}),
                          (1.85, {"pose": beso})])
    enc = encuadrar("contrapicado", maria.esqueleto(), x=468, ajuste=0.82, dy=70)
    corazones = ""
    for i, (dx, dy, t, s) in enumerate(((150, -250, 1.6, 1.0), (260, -130, 1.95, 0.7), (90, -360, 2.2, 0.55))):
        c = p_("M 0 26 C -52 -8 -36 -52 0 -22 C 36 -52 52 -8 0 26 Z", "#e8486e", 7)
        corazones += opac(en(575, 790, g(g(c, ciclo("scale", ["1", "1.15", "1"], 0.6)),
                                          transforma("translate", [0, t, t + 1.0], ["0 0", "0 0", f"{dx} {dy}"], dur, LLEGA)), s * 1.3),
                          [0, t, t + 0.15], [0, 0, 1], dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(maria, enc, mover(0, "-40 26", "0 0", dur, 0.6))],
                 delante=corazones,
                 atmosfera=niebla(uid, 21, 1360, 0.55, 5, "#c9aab8") + ceniza(9, 30),
                 vineta=0.66, foco=(500, 620), t_foto=1.75)


def _pasillo(uid):
    """Pasillo de apartamentos oxidado en fuga."""
    vx, vy = 512, 640
    fondo = r(X0, -100, X1 - X0, H + 200, "#4a3a33")
    fondo += p_(f"M {X0} -100 L 370 450 L 654 450 L {X1} -100 Z", "#2d2523", 8)
    fondo += p_(f"M {X0} {H + 80} L 370 910 L 654 910 L {X1} {H + 80} Z", "#3a302c", 8)
    fondo += r(370, 450, 284, 460, "#5d5149", 8) + r(446, 560, 132, 350, "#141114", 7)
    for k in range(1, 6):
        t = (k / 6) ** 1.8
        fondo += p_(f"M {370 - 500 * t} {910 + 700 * t} L {654 + 500 * t} {910 + 700 * t}", borde=5, color="#221a18")
    for lado in (-1, 1):
        def px(t):
            return vx + lado * (142 + t * 520)
        for t0, t1 in ((0.04, 0.18), (0.3, 0.52), (0.68, 1.0)):
            def techo(t):
                return 450 - t * 560

            def piso(t):
                return 910 + t * 690

            def alto(t, k):
                return piso(t) - (piso(t) - techo(t)) * k
            fondo += p_(f"M {px(t0)} {piso(t0)} L {px(t0)} {alto(t0, .74)} L {px(t1)} {alto(t1, .74)} L {px(t1)} {piso(t1)} Z",
                        "#2a1f1d", 8)
            fondo += circ(px((t0 + t1) / 2 - lado * 0.01), alto((t0 + t1) / 2, .38), 7 + t1 * 10, "#a88a52", 5)
        fondo += manchas(101 + lado, min(px(0), px(1)), 120, max(px(0), px(1)), 1200, 20, op=0.75, tam=(12, 48))
    luz = atm.brillo(uid + "bo", 512, 420, 300, 260, "#e8d8a0", 0.55, parpadeo=1.4)
    fondo += p_("M 512 -100 V 320", borde=6) + luz + circ(512, 340, 24, "#f4e8b0", 6)
    return fondo


def S010():
    """General desde la espalda de James: María se desvanece y vuelve, tres veces."""
    uid, dur = "S010", DUR["S010"]
    fondo = _pasillo(uid)
    pie = POSES["de_pie"].con(cabeza_ladeo=7, pierna_b=((2, 12), (-2, 2)))
    humo = lambda x, y, t: opac(niebla(f"{uid}h{int(x)}", int(x), y, 0.95, 5, "#17121a", rx=(70, 130), ry=(90, 170),
                                       deriva=46, alto=120), [0, t, t + 0.35, t + 1.1],
                                [0, 0, 0.9, 0], dur)

    def aparicion(i, x, y, s, giro, tiempos, valores, expr):
        fig = fijo(MARIA, pie, x, y, s, f"{uid}m{i}", giro, expr)
        base = opac(fig, tiempos, valores, dur)
        return base

    # primera: se apaga en sombra; segunda: otro sitio; tercera: cerca y sonriendo
    ecos = aparicion(0, 420, 965, 0.52, 10, [0, 0.55, 1.15], [1, 1, 0], "neutral")
    ecos += opac(teñir(fijo(MARIA, pie, 420, 965, 0.52, uid + "s0", 10), "#b9a6b4", uid + "s0"),
                 [0, 0.45, 1.0, 1.7], [0, 0, 0.8, 0.46], dur)
    ecos += aparicion(1, 800, 1060, 0.64, -16, [0, 1.35, 1.75, 2.3, 2.8], [0, 0, 1, 1, 0], "neutral")
    ecos += opac(teñir(fijo(MARIA, pie, 800, 1060, 0.64, uid + "s1", -16), "#b9a6b4", uid + "s1"),
                 [0, 2.25, 2.7, 3.4], [0, 0, 0.8, 0.46], dur)
    ecos += aparicion(2, 565, 1175, 0.9, -4, [0, 3.0, 3.5], [0, 0, 1], DULCE)
    ecos += humo(420, 800, 0.55) + humo(800, 850, 2.25)
    # la sombra del casco cruza la pared
    sombra = teñir(piramide(uid + "p", "#0c0910", aliento=False), "#0c0910", uid + "p")
    cruza = opac(g(en(345, 950, sombra, 0.72), transforma("translate", [0, dur], ["-110 0", "70 0"], dur)),
                 [0, 0.5, 1.1, 2.1, 2.6, 3.4], [0.2, 0.82, 0.45, 0.82, 0.45, 0.55], dur)
    james = Actor(JAMES, POSES["de_pie"], Vista(giro=172), "neutral", parpadeos=(), borde="#e8d8a0", penumbra=0.3,
                  claves=[(1.3, {}), (1.9, {"pose": POSES["de_pie"].con(cabeza_ladeo=10, cabeza_giro=18)}),
                          (2.9, {}), (3.4, {"pose": POSES["manos_cabeza"]})])
    return Plano(uid, dur, esc.Capas(fondo, cruza, ""), detras=ecos,
                 actores=[(james, Encuadre(200, 1420, 1.05))],
                 atmosfera=niebla(uid, 23, 1280, 0.4, 5) + ceniza(10, 40) + velo(uid, "#2a1416", 0.0, 0.22),
                 vineta=0.74, foco=(540, 700), t_foto=4.1)


def S011():
    """Detalle: la mano saca la cinta del cajón."""
    uid, dur = "S011", DUR["S011"]
    fondo, medio = habitacion_hotel(uid, 700)
    # ventana al lago
    fondo += (r(560, 250, 350, 330, "#aeb8ba", 11) + p_("M 560 470 Q 650 420 730 466 Q 820 420 910 462 V 580 H 560 Z", "#7f8d90")
              + r(560, 500, 350, 80, "#94a5aa") + niebla(uid, 4, 470, 0.85, 4, rx=(80, 160), ry=(20, 46), deriva=50, alto=24)
              + r(560, 250, 350, 330, "none", 11) + p_("M 735 250 V 580", borde=10)
              + p_("M 540 236 H 930", borde=16, color="#6e2f2a") + p_("M 540 236 q 90 160 6 370 M 930 236 q -90 160 -6 370", borde=34, color="#6e2f2a"))
    # llavero del hotel
    llave = (p_("M 0 -130 V -40", borde=7, color="#8d8a86") + circ(0, -30, 22, "none", 9, color="#c9a45a")
             + p_("M -128 0 L -104 -26 H 130 Q 148 -26 148 -8 V 66 Q 148 84 130 84 H -104 L -128 58 Z", "#8d2f36", 9)
             + texto(12, 28, "HOTEL LAKEVIEW", 26, "#f4ecd0") + texto(12, 66, "312", 34, "#f4ecd0"))
    medio += en(300, 420, g(llave, ciclo("rotate", ["-5 0 -130", "5 0 -130", "-5 0 -130"], 2.2)))
    # cómoda con el cajón abierto
    medio += (r(70, 740, 884, 700, "#6a4632", 11, rx=16) + p_("M 120 800 H 904 L 960 1010 H 64 Z", "#24170f", 10)
              + r(64, 1010, 896, 170, "#7d543b", 11, rx=12) + r(432, 1072, 160, 34, "#c9a45a", 7, rx=17)
              + manchas(111, 90, 1180, 930, 1420, 8, "#3d2a20", 0.6, (16, 40)))
    medio += en(230, 930, r(-90, -36, 180, 72, "#8d2f36", 7, rx=8) + p_("M -74 -8 h 110 M -74 14 h 80", borde=5, color="#d9b25a"), 1, -12)
    cinta = vhs(0, 0, 500, 0) + mano_suelta(235, 120, 208, -1, 2.6, largo=520)
    sube = en(500, 850, g(g(g(cinta, vaiven(3, 4, 1.6)),
                            transforma("rotate", [0, 0.15, 1.1], ["-14", "-14", "-4"], dur, LLEGA)),
                          mover(0.1, "0 90", "0 -110", dur, 1.0)))
    linterna = haz(uid, 80, 320, 520, 800, 260, op=0.35)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), delante=sube + linterna,
                 atmosfera=atm.polvo(11, 45, "#e8e0c0", 300, 1200, 0.8),
                 vineta=0.74, foco=(500, 740), t_foto=2.0)


def S012():
    """La pantalla: Mary saluda en la cinta del último viaje."""
    uid, dur = "S012", DUR["S012"]
    fondo, medio = habitacion_hotel(uid, 1090)
    px, py = 76, 330
    video = (grad(f"{uid}vc", [(0, "#f2c58c"), (1, "#f7e4bc")]) + r(px, py, 800, 800, f"url(#{uid}vc)")
             + p_(f"M {px} 720 Q 250 590 420 700 Q 580 600 860 690 V 800 H {px} Z", "#8a8f8a")
             + r(px, 770, 800, 360, "#86a6b2"))
    for y in (810, 852, 900):
        video += p_(f"M 130 {y} h 90 M 560 {y + 14} h 130", borde=7, color="#e8f0ea")
    video += p_("M 70 960 H 880", borde=22, color="#e8dcc4")
    for x in range(100, 880, 110):
        video += r(x, 960, 18, 200, "#e8dcc4")
    base = POSES["de_pie"].con(brazo_b=((66, 20), (172, 26)), mano_b="abierta", cabeza_ladeo=-7)
    otra = base.con(brazo_b=((66, 20), (206, 26)), cabeza_ladeo=8)
    mary = Actor(MARY, base, Vista(giro=-8), DULCE, parpadeos=(1.3,), borde="#fff0c8",
                 claves=_pasos(base, otra, 0.0, dur, 0.42))
    esq = mary.esqueleto(mary.estados()[0][1])
    enc = encuadrar("medio", esq, x=440, ajuste=0.8, dy=170)
    video += Plano(uid + "v", dur)._actor(0, mary, enc)
    video += (texto(176, 450, "▶ PLAY", 46, "#ffffff", 8, "Courier New, monospace", ancla="start")
              + texto(176, 1010, "NUESTRO VIAJE", 38, "#ffffff", 8, "Courier New, monospace", ancla="start"))
    pant = g(video, ciclo("translate", ["0 0", "0 3", "0 -2", "0 0"], 0.5))
    tv, _ = tele(uid, 40, 300, 944, 800, pant, "#ffd9a0", True, dur)
    empuja = (f'<g transform="translate(470 700)"><g>{transforma("scale", [0, 0.5, dur], ["0.9", "0.96", "1.01"], dur)}'
              f'<g transform="translate(-470 -700)">{tv}</g></g></g>')
    medio += r(0, 1140, 1024, 420, "#4a3020", 10, rx=12)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), delante=empuja,
                 atmosfera=atm.polvo(12, 30, "#ffe9c0", 250, 1300, 0.7),
                 vineta=0.72, foco=(470, 680), t_foto=1.7)


def _mary_en_cama(uid, x, y, s, expr=ENFERMA, tose=True):
    """Mary incorporada en la cama, pálida, con la manta hasta el pecho."""
    cuerpo = almohada(0, -36, 420, 0, "#eef0ea")
    fig = busto(MARY_ENFERMA, 0, 0, 1.0, uid, 0.12, expr, (-0.3, 0.3))
    manta = p_("M -250 190 Q -120 130 0 168 Q 130 130 250 196 L 280 330 H -280 Z", "#8fa3a8", 9)
    manta += p_("M -250 200 Q -120 144 0 182 Q 130 144 250 206", borde=20, color="#eef0ea")
    manos_ = circ(-86, 250, 30, MARY_ENFERMA.piel, 8) + circ(-30, 262, 28, MARY_ENFERMA.piel, 8)
    anim = ""
    if tose:
        anim = ('<animateTransform attributeName="transform" type="translate" dur="1.9s" repeatCount="indefinite" '
                'calcMode="spline" keyTimes="0;0.5;0.56;0.63;0.7;0.8;1" keySplines="0.45 0 0.55 1;0.1 0.9 0.2 1;'
                '0.45 0 0.55 1;0.1 0.9 0.2 1;0.45 0 0.55 1;0.45 0 0.55 1" values="0 0;0 -5;0 18;0 2;0 14;0 0;0 0"/>')
    return en(x, y, cuerpo + g(fig, anim) + manta + manos_, s)


def S013():
    """James de espaldas ante la pantalla: ve a Mary enferma en la cama."""
    uid, dur = "S013", DUR["S013"]
    fondo, medio = habitacion_hotel(uid, 1030)
    fondo += r(X0, -100, X1 - X0, H + 200, "#0b0d18", op=0.62)
    pant = (r(150, 300, 760, 640, "#9fb4b6") + r(150, 700, 760, 250, "#7a8c92")
            + p_("M 600 330 h 190 v 190 h -190 Z M 695 330 v 190", "#dbe8ea", 8)
            + gotero(uid + "g", 270, 420, 0.7) + cama(uid, 250, 760, 690)
            + _mary_en_cama(uid + "m", 505, 540, 0.82)
            + texto(236, 420, "▶ PLAY", 38, "#ffffff", 7, "Courier New, monospace", ancla="start"))
    tv, _ = tele(uid, 122, 270, 780, 610, pant, "#9fc8e8", True, dur)
    medio += r(190, 926, 640, 90, "#3a271c", 10, rx=10) + r(230, 1010, 40, 130, "#2c1d14", 7) + r(750, 1010, 40, 130, "#2c1d14", 7)
    base = POSES["de_pie"].con(brazo_a=((12, 0), (6, 4)), brazo_b=((12, 0), (6, 4)))
    hundido = base.con(torso=12, cabeza_baja=16, cabeza_ladeo=-9, mano_a="puno", mano_b="puno",
                       brazo_a=((19, 6), (10, 8)), brazo_b=((19, 6), (10, 8)))
    james = Actor(JAMES, base, Vista(giro=186), "neutral", parpadeos=(), borde="#bfe0ff", penumbra=0.42, luz=-1,
                  claves=[(1.5, {}), (2.5, {"pose": hundido})])
    enc = encuadrar("medio", james.esqueleto(james.estados()[0][1]), x=610, ajuste=0.72, dy=440)
    flash = (f'<rect width="{W}" height="{H}" fill="#e8f2ff" opacity="0"><animate attributeName="opacity" begin="1.45s" '
             'dur="0.3s" keyTimes="0;0.2;1" values="0;0.5;0"/></rect>')
    return Plano(uid, dur, esc.Capas(fondo, medio + tv, ""), actores=[(james, enc)],
                 atmosfera=flash + atm.polvo(13, 30, "#cfe4ff", 250, 1200, 0.7),
                 vineta=0.8, foco=(512, 560), t_foto=2.8)


def S014():
    """La almohada en primer plano sobre la cama vacía; la sombra de James en la pared."""
    uid, dur = "S014", DUR["S014"]
    fondo, medio = hospital(uid, 850, "#56687a", noche=True)
    fondo += atm.brillo(uid + "lu", 745, 490, 330, 330, "#a9c0ee", 0.55)
    luz = p_("M 600 330 L 890 330 L 520 1020 L 40 940 Z", "#cfe0ff", op=0.13)
    # la sombra crece sobre la pared
    pose = POSES["de_pie"].con(cabeza_baja=18, cabeza_ladeo=10, torso=10, brazo_a=((22, 16), (10, 26)),
                               brazo_b=((22, 16), (10, 26)), mano_a="abierta", mano_b="abierta")
    sombra = borroso(teñir(fijo(JAMES, pose, 0, 0, 1.0, uid + "j", 14), "#0d1020", uid + "j"), uid + "j", 6)
    sombra = (f'<g transform="translate(300 990)"><g>{transforma("translate", [0, dur], ["-60 30", "30 -10"], dur, SUAVE)}'
              f'<g>{transforma("scale", [0, dur], ["0.8", "0.98"], dur, SUAVE)}{opac(sombra, [0, 0.9], [0.25, 0.82], dur)}</g></g></g>')
    # monitor: la línea se queda plana
    mon = (r(-120, -84, 240, 168, "#20242c", 9, rx=18) + r(-100, -64, 200, 128, "#071a14", 5, rx=8))
    mon += (f'<path d="M -96 8 h 22 l 10 -34 l 14 62 l 12 -28 h 30 l 10 -22 l 12 22 h 82" fill="none" stroke="#5affa0" '
            f'stroke-width="6" stroke-linejoin="round" stroke-dasharray="500"><animate attributeName="stroke-dashoffset" dur="0.9s" '
            f'fill="freeze" values="500;0"/><animate attributeName="opacity" begin="1.2s" dur="0.2s" fill="freeze" values="1;0"/></path>'
            + opac(p_("M -96 8 H 96", borde=6, color="#5affa0"), [0, 1.2, 1.4], [0, 0, 1], dur))
    medio = medio + luz + sombra + p_("M 222 560 V 900", borde=12, color="#8b939a") + en(222, 500, mon, 0.9)
    lecho = (r(80, 760, 40, 420, "#8b939a", 8, rx=18) + r(904, 760, 40, 420, "#8b939a", 8, rx=18)
             + p_("M 100 800 H 924", borde=22, color="#8b939a")
             + p_("M 60 880 Q 512 830 964 880 L 1110 1620 H -90 Z", "#c6d0da", 11)
             + p_("M 40 1130 Q 300 1060 520 1140 Q 760 1215 1000 1120 L 1110 1620 H -90 Z", "#93a6bc", 11)
             + p_("M 60 1140 Q 300 1076 520 1154 Q 760 1228 990 1136", borde=28, color="#eef2f4")
             + p_("M 210 940 q 130 50 250 10 M 640 1060 q 130 -50 240 -20 M 180 1300 q 150 -70 260 0 M 600 1340 q 160 40 290 -60",
                  borde=8, color="#7f90a6"))
    lecho += elipse(520, 1030, 350, 70, "#3a4458", op=0.35) + almohada(512, 915, 640, -4)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), delante=lecho,
                 atmosfera=atm.polvo(14, 34, "#dfe8ff", 250, 1100, 0.8) + velo(uid, "#10162c", 0.25, 0.0, 0, 500),
                 vineta=0.76, foco=(512, 860), t_foto=1.9)


def S015():
    """Habitación de hospital: ella sufre, él se hunde de agotamiento."""
    uid, dur = "S015", DUR["S015"]
    fondo, medio = hospital(uid, 900, "#9fb0ae")
    # reloj cuyas agujas corren: pasan los meses
    esfera = circ(0, 0, 96, "#eef0ea", 11)
    for k in range(12):
        esfera += p_("M 0 -82 V -68", borde=7).replace("<path ", f'<path transform="rotate({k * 30})" ')
    for largo, ancho, per in ((70, 8, 1.1), (46, 12, 7.0)):
        esfera += (f'<g><path d="M 0 8 V {-largo}" stroke="{TINTA}" stroke-width="{ancho}" stroke-linecap="round"/>'
                   f'<animateTransform attributeName="transform" type="rotate" dur="{per}s" repeatCount="indefinite" values="0;360"/></g>')
    fondo += en(190, 370, esfera)
    medio += gotero(uid + "g", 935, 500, 1.05)
    medio += r(890, 700, 40, 200, "#8b939a", 6) + cama(uid, 440, 1000, 900)
    medio += _mary_en_cama(uid + "m", 705, 700, 0.95)
    # mesilla con frascos
    medio += r(600, 1100, 180, 200, "#7a5a44", 9, rx=10)
    for i, (x, h) in enumerate(((620, 86), (670, 62), (716, 96))):
        medio += r(x, 1100 - h, 40, h, ("#c9783a", "#e8e4da", "#8d5a2e")[i], 7, rx=8) + r(x + 4, 1088 - h, 32, 16, "#eef0ea", 6)
    medio += (r(130, 960, 260, 36, "#5a4434", 8, rx=8) + r(150, 990, 22, 200, "#5a4434", 6)
              + r(346, 990, 22, 200, "#5a4434", 6) + r(128, 720, 34, 260, "#5a4434", 8, rx=10))
    sentado = POSES["sentado"].con(torso=16, cabeza_baja=12, brazo_a=((12, 26), (-6, 72)), brazo_b=((12, 26), (-6, 72)))
    hundido = sentado.con(torso=26, cabeza_baja=22, cabeza_ladeo=8, brazo_a=((14, 94), (-24, 180)),
                          brazo_b=((14, 94), (-24, 180)), mano_a="abierta", mano_b="abierta")
    james = Actor(JAMES, sentado, Vista(giro=38), CANSADO, (0.6, 0.3), parpadeos=(0.3, 1.2), borde="#e8f2f0",
                  claves=[(1.5, {}), (2.6, {"pose": hundido, "expresion": CERRADOS, "mirada": (0, 0.6)})])
    enc = Encuadre(262, 1180, 1.05)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(james, enc)],
                 atmosfera=atm.polvo(15, 30, "#ffffff", 250, 1200, 0.6) + velo(uid, "#3a4a58", 0.0, 0.28),
                 vineta=0.66, foco=(512, 700), t_foto=3.6)


def S016():
    """Primer plano: del interior de James salen el pueblo y sus monstruos."""
    uid, dur = "S016", DUR["S016"]
    fondo = cielo(uid, "#191418", "#4a3130")
    fondo += atm.brillo(uid + "ox", 512, 640, 600, 560, "#a84a2e", 0.55)

    def sube(svg, x, y, s, t, dx, dy, giro):
        return (f'<g transform="translate({x} {y})"><g>{transforma("translate", [0, t, t + 1.5], [f"{-dx} {-dy}", f"{-dx} {-dy}", "0 0"], dur, LLEGA)}'
                f'<g>{transforma("scale", [0, t, t + 1.5], [f(s * 0.2), f(s * 0.2), f(s)], dur, LLEGA)}'
                f'{g(svg, ciclo("rotate", [f"-{giro}", f"{giro}", f"-{giro}"], 2.6))}</g></g></g>')

    humo_ = niebla(uid, 4, 540, 0.85, 8, "#8d8582", rx=(150, 260), ry=(90, 160), alto=260)
    casas = fachada(-190, 0, 130, 300, "#5d5350", 5) + fachada(-60, 0, 120, 380, "#4d4442", 8) + fachada(70, 0, 130, 260, "#655a54", 11)
    visiones = opac(humo_, [0, 1.0], [0.25, 1], dur)
    visiones += opac(sube(casas, 205, 660, 0.8, 0.15, -230, 260, 3), [0, 0.15, 0.7], [0.2, 0.2, 0.95], dur)
    visiones += opac(sube(teñir(piramide(uid + "p", "#140d12", aliento=False), "#140d12", uid + "p"), 780, 800, 0.6, 0.4, 220, 140, 2),
                     [0, 0.4, 1.0], [0, 0, 0.95], dur)
    visiones += opac(sube(criatura(uid + "c", 0.3), 170, 1000, 0.82, 0.8, -250, 0, 5), [0, 0.8, 1.4], [0, 0, 0.95], dur)
    visiones += opac(sube(criatura(uid + "d", 1.0, "#a48d86"), 905, 1040, 0.7, 1.1, 300, 0, 5), [0, 1.1, 1.7], [0, 0, 0.95], dur)
    base = POSES["de_pie"].con(cabeza_baja=4)
    hunde = base.con(cabeza_baja=14, cabeza_ladeo=-6)
    james = Actor(JAMES, base, Vista(giro=-6), CANSADO, (0, 0), parpadeos=(0.3,), borde="#e0704a", luz=1,
                  claves=[(0.7, {}), (1.7, {"pose": hunde, "expresion": CULPA, "mirada": (0, 0.7)})])
    enc = encuadrar("primer", james.esqueleto(), x=512, ajuste=0.68, dy=290)
    return Plano(uid, dur, esc.Capas(fondo, visiones, ""), actores=[(james, enc, mover(0, "0 40", "0 0", dur, 0.6))],
                 atmosfera=niebla(uid, 25, 1340, 0.6, 6, "#9a8a86") + ceniza(16, 55, color="#d9b8a8"),
                 vineta=0.74, foco=(512, 700), t_foto=2.7)


def S017():
    """Picado: James de rodillas mientras la sombra del castigo lo cubre."""
    uid, dur = "S017", DUR["S017"]
    fondo = r(X0, -100, X1 - X0, H + 200, "#8b8880")
    fondo += p_(f"M 330 -100 H 700 L 1010 {H + 80} H 20 Z", "#66625e", 9)
    rnd = random.Random(17)
    for x in range(-4, 8):
        for y in range(3, 14):
            yy = y * 118 + rnd.uniform(-20, 20)
            xx = 512 + (x - 2) * 150 * (0.55 + yy / 2000) + rnd.uniform(-30, 30)
            fondo += p_(f"M {f(xx)} {f(yy)} q {rnd.uniform(20, 60):.0f} {rnd.uniform(-14, 20):.0f} {rnd.uniform(60, 120):.0f} {rnd.uniform(-8, 14):.0f}",
                        borde=4, color="#4a4644", op=0.7)
    fondo += manchas(121, 80, 350, 940, 1400, 30, op=0.6, tam=(20, 70))
    fondo += p_("M 560 1010 l 90 -60 l 10 -90 l 90 -60 M 470 1080 l -110 40 l -30 100 l -100 40 M 560 1100 l 70 110 l 90 40",
                borde=10, color="#252022")
    for x, y, w, h, gi in ((-30, 300, 190, 260, -16), (860, 260, 200, 300, 16), (-60, 720, 170, 220, -22), (910, 700, 180, 240, 22)):
        fondo += en(x, y, r(0, 0, w, h, "#55504e", 8) + r(20, 24, w - 40, h - 48, "#6b5750", 6)
                    + r(46, 60, 40, 56, "#211c1e", 5) + r(w - 90, 60, 40, 56, "#211c1e", 5), 1, gi)
    fondo += en(215, 1080, rotulo_pueblo(uid, 0, 0, 0.55), 1, -18)
    # la sombra entra desde arriba y lo engulle
    silueta_ = teñir(piramide(uid + "p", "#120c10", aliento=False), "#120c10", uid + "p")
    cae = (f'<g transform="translate(590 290) rotate(168)"><g>{transforma("translate", [0, dur], ["30 120", "-10 -60"], dur, SUAVE)}'
           f'<g>{transforma("scale", [0, 0.2, 2.4], ["0.55", "0.58", "1.02"], dur, SUAVE)}'
           f'{opac(borroso(silueta_, uid + "p", 5), [0, 1.2], [0.5, 0.72], dur)}</g></g></g>')
    base = POSES["de_rodillas"].con(brazo_a=((14, 10), (8, 26)), brazo_b=((14, 10), (8, 26)), mano_a="abierta", mano_b="abierta")
    suplica = base.con(cabeza_baja=-18, brazo_a=((26, 34), (60, 66)), brazo_b=((26, 34), (60, 66)))
    james = Actor(JAMES, base, Vista(giro=10, picado=28), CULPA, (0, 0.6), parpadeos=(0.4,), borde="#e8cfc0",
                  claves=[(0.9, {}), (1.9, {"pose": suplica, "expresion": PANICO, "mirada": (0, -1)})])
    enc = encuadrar("picado", james.esqueleto(james.estados()[0][1]), x=512, ajuste=0.72, dy=320)
    return Plano(uid, dur, esc.Capas(fondo, cae, ""), actores=[(james, enc)],
                 atmosfera=(niebla(uid, 26, 300, 0.55, 6) + niebla(uid, 27, 1400, 0.55, 5) + ceniza(17, 65)),
                 vineta=0.7, foco=(512, 800), t_foto=2.8)


def _carta_en_manos(esq, enc, w, lineas=True):
    a, b = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - w * 0.2
    out = r(-w / 2, -w * 0.62, w, w * 1.24, PAPEL, 7, rx=8)
    if lineas:
        for i in range(6):
            yy = -w * 0.4 + i * w * 0.15
            out += p_(f"M {f(-w * 0.34)} {f(yy)} q {f(w * 0.17)} {f(-w * 0.04)} {f(w * 0.34)} 0 t {f(w * 0.3 if i < 5 else 0)} 0",
                      borde=max(3, round(w * 0.022, 1)), color="#4a4660")
    return en(x, y, out, 1, -4)


def S018():
    """Gran general al amanecer: James lee en el muelle y la niebla se levanta."""
    uid, dur = "S018", DUR["S018"]
    fondo, medio = lago(uid, 700)
    pose = POSES["contar_dinero"].con(cabeza_baja=18, pierna_a=((7, 0), (4, 0)), pierna_b=((7, 0), (4, 0)))
    james = Actor(JAMES, pose, Vista(giro=14), CULPA, (0, 0.8), parpadeos=(1.4,), borde="#ffd08a", luz=1,
                  claves=[(1.6, {}), (2.6, {"pose": pose.con(cabeza_baja=10, cabeza_ladeo=-7), "expresion": ALIVIO})])
    enc = Encuadre(512, 1190, 0.78)
    sube = g(niebla(uid, 2, 700, 0.9, 7, "#e8d8d0") + niebla(uid, 3, 900, 0.6, 6, "#e8d8d0"),
             transforma("translate", [0, 0.2, dur], ["0 0", "0 -10", "0 -330"], dur, "0.3 0.1 0.6 1"))
    niebla_ = opac(sube, [0, 0.6, dur], [1, 0.95, 0.25], dur)
    carta = _carta_en_manos(james.esqueleto(james.estados()[0][1]), enc, 112)
    reflejo = elipse(512, 1194, 110, 20, "#1c1410", op=0.45)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=niebla_ + reflejo, actores=[(james, enc)],
                 delante=carta,
                 atmosfera=niebla(uid, 28, 1400, 0.35, 5, "#e8d8d0") + atm.polvo(18, 40, "#ffe9b8", 300, 1200, 0.9),
                 vineta=0.5, foco=(512, 700), t_foto=2.8)


def S019():
    """Primerísimo: perdonado, James mira a quien mira."""
    uid, dur = "S019", DUR["S019"]
    fondo = grad(f"{uid}al", [(0, "#5a668c"), (0.6, "#d99c88"), (1, "#f9d9a0")]) + r(X0, -100, X1 - X0, H + 200, f"url(#{uid}al)")
    fondo += atm.brillo(uid + "so", 800, 560, 520, 520, "#fff0c0", 0.85)
    # Mary, apenas un recuerdo en la luz
    mary = busto(MARY, 800, 430, 1.35, uid + "m", -0.22, DULCE, hombros=False)
    mary = borroso(mary, uid + "m", 3)
    fondo += opac(g(mary, transforma("translate", [0, dur], ["0 30", "0 -36"], dur)), [0, 0.4, 1.6, 3.0], [0, 0.1, 0.5, 0.3], dur)
    fondo += niebla(uid, 6, 700, 0.45, 6, "#f4e4d8")
    base = POSES["de_pie"].con(cabeza_baja=15, cabeza_ladeo=-6)
    mira = base.con(cabeza_baja=0, cabeza_ladeo=5)
    james = Actor(JAMES, base, Vista(giro=-4), CERRADOS, (0, 0.8), parpadeos=(2.7,), borde="#ffd9a0", luz=1,
                  claves=[(0.45, {"expresion": CULPA}), (1.0, {}), (1.9, {"pose": mira, "expresion": ALIVIO, "mirada": (0, 0)})])
    enc = encuadrar("primer", james.esqueleto(), x=450, ajuste=0.86, dy=90)
    carta = sobre(590, 1140, 320, 8, "James") + mano_suelta(396, 1176, -16, 1, 2.0, largo=380)
    carta = g(carta, vaiven(3, 4, 2.0))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(james, enc)], delante=carta,
                 atmosfera=niebla(uid, 29, 1400, 0.4, 5, "#f4e4d8") + atm.polvo(19, 50, "#fff2c8", 250, 1300, 0.9),
                 vineta=0.55, foco=(470, 620), t_foto=2.9)


PLANOS = {k: v for k, v in globals().items() if len(k) == 4 and k[0] == "S" and k[1:].isdigit()}


# ================================================================ hojas de personaje

def _lamina(uid, cuerpo, sombra=250):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eceae4"/>'
            f'<ellipse cx="512" cy="1310" rx="{sombra}" ry="30" fill="#05040f" opacity="0.18"/>{cuerpo}</svg>')


def hoja_personaje(nombre):
    uid = "hoja" + nombre
    pie = POSES["de_pie"]
    if nombre == "james":
        pose = pie.con(brazo_b=((24, 24), (-10, 66)), mano_b="sujeta")
        esq = rig.Esqueleto(JAMES, pose, Vista(giro=8))
        mx, my = esq.marca("mano_b")
        cuerpo = (fijo(JAMES, pose, 512, 1300, 1.42, uid, 8, CANSADO)
                  + sobre(512 + mx * 1.42 + 6, 1300 + my * 1.42 - 14, 150, -12)
                  + circ(512 + mx * 1.42 - 24, 1300 + my * 1.42 + 8, 20, JAMES.piel, 7))
        return _lamina(uid, cuerpo)
    if nombre == "mary":
        return _lamina(uid, fijo(MARY, pie, 512, 1300, 1.45, uid, -8, DULCE))
    if nombre == "maria":
        pose = pie.con(brazo_a=((46, -4), (-56, 18)), mano_a="puno", ladeo=-4, cabeza_ladeo=7)
        return _lamina(uid, fijo(MARIA, pose, 512, 1300, 1.45, uid, 10, COQUETA))
    if nombre == "piramide":
        return _lamina(uid, en(440, 1300, piramide(uid, aliento=False), 0.82), 330)
    return _lamina(uid, en(512, 1300, criatura(uid), 2.0))


HOJAS = ("james", "mary", "maria", "piramide", "criatura")


def main(argv):
    raros = [a for a in argv if a not in PLANOS and a not in HOJAS and a != "hoja"]
    if raros:
        sys.exit(f"No conozco: {' '.join(raros)}")
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else sorted(PLANOS))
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
