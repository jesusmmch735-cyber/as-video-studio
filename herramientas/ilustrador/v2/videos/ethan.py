"""
«Resident Evil Village: la historia de Ethan Winters»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/ethan.py                  # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/ethan.py S003 mia hoja    # algo suelto

Salida: data/ilustraciones/resident_evil_village_la_historia_de_ethan/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

La cara de Ethan va siempre en sombra, de espaldas o fuera de cuadro; solo se ve
en la fotografía del último plano.
"""
import json
import math
import random
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, detalle, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, suave, capsula, escribir,  # noqa: E402
                     transforma, ciclo, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "resident_evil_village_la_historia_de_ethan"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-04" / NOMBRE / "planos.json"
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2)
       for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, X1 = esc.X0, esc.X1


# ================================================================ reparto

ETHAN = Personaje("ethan", piel="#e8bd9c", pelo=("corto", "#5b3a22"), ojos="#4a6a7a", superior="cuero",
                  color="#7a4f2e", interior="#8f8b82", pantalon="#3a4560", zapatos="#2a1d14",
                  mandibula="cuadrada", corpulencia=1.06, accesorios=("sombra", "venda"))
ETHAN_OJOS = ETHAN.con(accesorios=("sombra", "brillo_ojos", "venda"))
ETHAN_FOTO = ETHAN.con(accesorios=())                    # el único con la cara a la vista
MIA = Personaje("mia", piel="#f0c6a8", pelo=("bob", "#6a3f24"), ojos="#5a6a3a", superior="camisa",
                color="#4f7f86", interior="#e9e2d0", pantalon="#34405c", zapatos="#3a2418",
                mandibula="fina", corpulencia=0.87, accesorios=("pestanas",))
ROSE = Personaje("rose", piel="#f4cdb2", pelo=("melena", "#5e3a22"), ojos="#4a7a8a", superior="sudadera",
                 color="#7a4a86", interior="#f0d9c0", pantalon="#2c2f42", zapatos="#1d1a24",
                 mandibula="fina", corpulencia=0.82, accesorios=("pestanas",))
MIRANDA = Personaje("miranda", piel="#c9b8b4", pelo=("calvo", "#17131f"), ojos="#e8c35a", superior="abrigo",
                    color="#221b2e", interior="#3a2a48", pantalon="#17131f", zapatos="#0d0a12",
                    mandibula="fina", corpulencia=1.02, accesorios=("mascara", "tunica"))
DIMITRESCU = Personaje("dimitrescu", piel="#f1dcd2", pelo=("bob", "#17121a"), ojos="#e0b43a", superior="abrigo",
                       color="#f1ece0", interior="#d9d0c0", pantalon="#e6dfd0", zapatos="#2a1d22",
                       mandibula="fina", corpulencia=1.02,
                       accesorios=("pestanas", "labios", "sombrero_ancho", "vestido"))
CHRIS = Personaje("chris", piel="#dba47e", pelo=("rapado", "#2b1f16"), ojos="#3f5a6a", superior="militar",
                  color="#4d5648", interior="#23262a", pantalon="#343a34", zapatos="#191713",
                  mandibula="cuadrada", corpulencia=1.3, barba="sombra", accesorios=("chaleco",))


# ================================================================ rasgos que la librería no trae

cara._PELOS["bob"] = (17, -60, 34)

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo


def _camino(pts, s, dx=60):
    return [(x + dx * s * k, y) for x, y, k in pts]


def pelo_delante(p, psi, o):
    base = _pelo_delante_base(p, psi, o)
    estilo, color = p.pelo
    if estilo != "bob":
        return base
    s = math.sin(psi)
    ver = 1 if math.cos(psi) > -0.2 else 0
    q = _camino([(-70, -88, .4), (-20, -116, .4), (50, -108, .5), (86, -66, .5), (70, -34, .8),
                 (36, -56, 1), (-4, -50, 1), (-44, -62, 1), (-78, -36, .7)], s)
    brillo = _camino([(-46, -98, .5), (4, -102, .6), (52, -86, .7)], s)
    return G(base, N("path", d=suave(q, tension=0.8), fill=color, stroke=TINTA, stroke_width=o * 0.8,
                     stroke_linejoin="round", opacity=ver),
             N("path", d=suave(brillo, cerrado=False), fill="none", stroke=claro(color, 0.35), stroke_width=o,
               stroke_linecap="round", opacity=ver))


def pelo_detras(p, psi):
    estilo, color = p.pelo
    s = math.sin(psi)
    if "mascara" in p.accesorios:
        # corona de plumas alrededor de la cabeza
        pts = []
        for i in range(17):
            a = math.radians(150 + i * 15)
            largo = 196 if i % 2 == 0 else 128
            pts.append((math.cos(a) * largo * 0.95 - 16 * s, math.sin(a) * largo - 6))
        pts += [(110, 92), (-110, 92)]
        d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
        return N("path", d=d, fill="#2a2038", stroke=TINTA, stroke_width=8, stroke_linejoin="round")
    if estilo == "bob":
        pts = [(-112, -40), (-64, -118), (16 - 10 * s, -130), (94, -94), (118 - 8 * s, -20),
               (128 - 26 * s, 76), (92 - 30 * s, 104), (40, 92), (-40, 92), (-92 - 26 * s, 104),
               (-128 - 20 * s, 76)]
        return N("path", d=suave(pts), fill=oscuro(color, 0.16), stroke=TINTA, stroke_width=7)
    return _pelo_detras_base(p, psi)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    ver = 1 if c > -0.1 else 0
    extra = []
    if p.pelo[0] == "bob":
        for lado in (-1, 1):
            x0 = lado * 98 - 34 * s
            d = (f"M {f(x0 - lado * 22)} -70 Q {f(x0 + lado * 26)} -40 {f(x0 + lado * 20)} 30 "
                 f"Q {f(x0 + lado * 22)} 76 {f(x0 - lado * 6)} 92 Q {f(x0 - lado * 2)} 40 {f(x0 - lado * 16)} 6 "
                 f"Q {f(x0 - lado * 10)} -36 {f(x0 - lado * 22)} -70 Z")
            extra.append(N("path", d=d, fill=p.pelo[1], stroke=TINTA, stroke_width=o * 0.9,
                           stroke_linejoin="round", opacity=1 if math.cos(lado * 1.2 + psi) > -0.3 else 0))
    if "sombra" in ac:
        # visera de sombra de la frente a la nariz: se ven boca y mentón, nunca los ojos
        sil = cara.silueta(psi, p.mandibula)
        arriba = [sil[k] for k in (12, 13, 0, 1, 2, 3, 4)]
        x = 70 * s

        borde = suave(arriba + [(sil[4][0] * 0.55 + x * 0.3, 66), (x, 58), (sil[12][0] * 0.55 + x * 0.3, 66)],
                      tension=0.7)
        paradas = [N("stop", offset=a, stop_color="#1b1636", stop_opacity=b)
                   for a, b in ((0, 1), (0.68, 1), (0.82, 0.62), (1, 0))]
        extra.append(N("linearGradient", paradas, id="ethsombra", x1=0, y1=0, x2=0, y2=1))
        extra.append(N("path", d=borde, fill="url(#ethsombra)", opacity=ver))
        extra.append(N("path", d=suave(sil), fill="none", stroke=TINTA, stroke_width=o * 1.15, opacity=0.85))
        extra.append(pelo_delante(p, psi, o))
        if "brillo_ojos" in ac:
            for lado in (-1, 1):
                ex, k, vis = cara._proy(lado * 0.43, psi, 82)
                extra.append(N("ellipse", cx=ex, cy=-4, rx=15 * k, ry=7, fill="#cfe8ff", opacity=vis))
                extra.append(N("circle", cx=ex, cy=-4, r=4.5, fill=TINTA, opacity=vis))
    if "labios" in ac:
        x = 80 * s
        extra.append(N("path", d=f"M {f(x - 24)} 58 Q {f(x - 10)} 46 {f(x)} 54 Q {f(x + 10)} 46 {f(x + 24)} 58 "
                                 f"Q {f(x)} 76 {f(x - 24)} 58 Z", fill="#b51f3a", stroke=TINTA,
                       stroke_width=o * 0.6, opacity=ver))
    if "mascara" in ac:
        x = 62 * s
        d = (f"M {f(x - 92)} -48 Q {f(x - 40)} -74 {f(x)} -52 Q {f(x + 40)} -74 {f(x + 92)} -48 "
             f"Q {f(x + 86)} 30 {f(x + 36)} 52 Q {f(x + 20 + 60 * s)} 100 {f(x + 110 * s)} 154 "
             f"Q {f(x - 20 + 60 * s)} 100 {f(x - 36)} 52 Q {f(x - 86)} 30 {f(x - 92)} -48 Z")
        extra.append(N("path", d=d, fill="#141019", stroke=TINTA, stroke_width=o * 1.2,
                       stroke_linejoin="round", opacity=ver))
        extra.append(N("path", d=f"M {f(x)} -46 L {f(x + 100 * s)} 140 M {f(x - 78)} -40 Q {f(x - 40)} -54 {f(x - 8)} -36 "
                                 f"M {f(x + 78)} -40 Q {f(x + 40)} -54 {f(x + 8)} -36",
                       fill="none", stroke="#6b5d86", stroke_width=o, stroke_linecap="round", opacity=ver))
        for lado in (-1, 1):
            ex = x + lado * 40
            extra.append(N("path", d=f"M {f(ex - 24)} {-12 - lado * 7} Q {f(ex)} -30 {f(ex + 24)} {-12 + lado * 7} "
                                     f"Q {f(ex)} 6 {f(ex - 24)} {-12 - lado * 7} Z",
                           fill="#ffd45a", stroke=TINTA, stroke_width=o * 0.7, opacity=ver))
            extra.append(N("ellipse", cx=ex, cy=-10, rx=4, ry=10, fill=TINTA, opacity=ver))
        # pico de ave sobre la nariz
        extra.append(N("path", d=f"M {f(x - 17)} -8 Q {f(x)} -24 {f(x + 17)} -8 Q {f(x + 10 + 60 * s)} 48 {f(x + 80 * s)} 96 "
                                 f"Q {f(x - 10 + 50 * s)} 44 {f(x - 17)} -8 Z",
                       fill="#3b2f4e", stroke=TINTA, stroke_width=o, stroke_linejoin="round", opacity=ver))
        extra.append(N("path", d="M -34 -96 L 0 -150 L 34 -96 L 0 -62 Z", fill="#c9a24a", stroke=TINTA,
                       stroke_width=o))
    if "sombrero_ancho" in ac:
        x = -10 * s
        extra.append(N("path", d=f"M {f(x - 96)} -78 C {f(x - 100)} -200 {f(x + 100)} -200 {f(x + 96)} -78 Z",
                       fill="#141119", stroke=TINTA, stroke_width=o * 1.2))
        extra.append(N("path", d=f"M {f(x - 210)} -62 C {f(x - 190)} -122 {f(x - 70)} -112 {f(x)} -112 "
                                 f"C {f(x + 90)} -112 {f(x + 200)} -130 {f(x + 214)} -92 "
                                 f"C {f(x + 190)} -54 {f(x + 80)} -72 {f(x)} -72 "
                                 f"C {f(x - 80)} -72 {f(x - 180)} -28 {f(x - 210)} -62 Z",
                       fill="#1c1824", stroke=TINTA, stroke_width=o * 1.3, stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(x - 90)} -124 Q {f(x)} -138 {f(x + 90)} -124", fill="none",
                       stroke="#f1ece0", stroke_width=14))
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

    if "chaleco" in ac:
        forma([(-62, 168), (-24, 172), (0, 142), (24, 172), (62, 168), (56, 90), (60, 14), (-60, 14), (-56, 90)],
              "#22261f")
        for x in (-52, 10):
            forma([(x, 78), (x + 42, 78), (x + 42, 36), (x, 36)], "#3a4034", 56, 0.5)
        forma([(-58, 16), (58, 16), (58, -8), (-58, -8)], "#15131a", 52, 0.6)
    if "tunica" in ac:
        forma([(-66, 40), (66, 40), (130, -292), (72, -268), (40, -306), (0, -272), (-40, -306), (-72, -268),
               (-130, -292)], p.color, 34, 1.1, 1)
        for fila, y in enumerate((-40, -120, -200)):
            ancho = 74 + fila * 17
            for i in range(-2, 3):
                x = i * ancho / 2.6
                forma([(x - 20, y), (x, y - 62), (x + 20, y), (x, y - 14)], "#3a2d50", 50, 0.45, 1)
        forma([(-10, 180), (10, 180), (16, -250), (-16, -250)], "#c9a24a", 54, 0.6)
        for lado in (-1, 1):
            forma([(lado * 30, 204), (lado * 120, 196), (lado * 98, 150), (lado * 124, 128), (lado * 74, 128),
                   (lado * 80, 90), (lado * 36, 150)], "#140f1c", 30, 0.8, 1)
    if "vestido" in ac:
        forma([(-58, 30), (58, 30), (86, -150), (132, -292), (0, -310), (-132, -292), (-86, -150)],
              p.color, 36, 1.2, 1)
        for x in (-60, -20, 26, 66):
            capas.append(N("path", d="M " + " L ".join(
                f"{f(a)} {f(b)}" for a, b in (esq.xy(esq._torso((x * 0.6, -10, 56))), esq.xy(esq._torso((x * 1.6, -280, 56))))),
                fill="none", stroke="#bfb6a6", stroke_width=o * 0.8, stroke_linecap="round"))
        forma([(-44, 24), (44, 24), (46, 0), (-46, 0)], "#2a2430", 56, 0.5)
        forma([(-30, 172), (30, 172), (0, 118)], p.piel, 54, 0.5)
        forma([(-10, 128), (0, 142), (10, 128), (0, 108)], "#e8c35a", 60, 0.5)
    return G(*capas)


def _brazo(esq, n, o, luz):
    base = _brazo_base(esq, n, o, luz)
    p = esq.p
    if "venda" not in p.accesorios or n != "a":
        return base
    _, c, m = (esq.proy(q) for q in esq.brazos3[n])
    ang = math.atan2(m[1] - c[1], m[0] - c[0])
    if math.hypot(m[0] - c[0], m[1] - c[1]) < 12:
        ang = math.pi / 2
    ux, uy = math.cos(ang), math.sin(ang)
    k = m[2]
    a = (m[0] - ux * 20 * k, m[1] - uy * 20 * k)
    b = (m[0] + ux * 14 * k, m[1] + uy * 14 * k)
    rayas = ""
    for t in (-14, -2, 10):
        x, y = m[0] + ux * t * k, m[1] + uy * t * k
        rayas += (f"M {f(x - uy * 17 * k - ux * 5)} {f(y + ux * 17 * k - uy * 5)} "
                  f"L {f(x + uy * 17 * k + ux * 5)} {f(y - ux * 17 * k + uy * 5)} ")
    return G(base,
             N("path", d=capsula(a, 17 * k, b, 19 * k), fill="#f4f0e6", stroke=TINTA, stroke_width=o * 0.8),
             N("path", d=rayas, fill="none", stroke="#a89f8c", stroke_width=o * 0.7, stroke_linecap="round"))


cara._accesorios = _accesorios
cara.pelo_delante = pelo_delante
cara.pelo_detras = pelo_detras
rig._torso = _torso
rig._brazo = _brazo


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def brota(svg, t, x, y, dur=0.6, desde=0.55, dy=40):
    """Entra creciendo desde (x, y), subiendo y apareciendo."""
    anim = (f'<animateTransform attributeName="transform" type="scale" begin="{f(t)}s" dur="{f(dur)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="{desde};1"/>')
    sube = (f'<animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="{f(dur)}s" '
            f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0 {dy};0 0"/>')
    dentro = f'<g transform="translate({f(x)} {f(y)})"><g>{anim}<g transform="translate({f(-x)} {f(-y)})">{svg}</g></g></g>'
    return aparece(f"<g>{sube}{dentro}</g>", t, 0.3)


def destello(t, color="#fff1c0", op=0.7, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, fuente="Arial Black, Arial"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{fuente}" font-weight="900" '
            f'font-size="{tam}" fill="{color}"{b}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def elipse(x, y, rx, ry, fill, borde=0, op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{op}"/>'


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1):
    """Personaje sin rig animado: figurantes, retratos y siluetas."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, False)
    return en(x, y, escribir([arbol]), s)


def plana(contenido, color, uid, op=1.0):
    """Tiñe de un color plano todo lo que reciba."""
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    matriz = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<defs><filter id="{uid}sil" x="-30%" y="-30%" width="160%" height="160%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{matriz}"/></filter></defs>'
            f'<g filter="url(#{uid}sil)" opacity="{op}">{contenido}</g>')


def ligero(actor, pasos=2):
    """Menos intermedios por gesto: el SVG pesa la mitad y el movimiento no cambia."""
    actor.fotogramas_clave = lambda: Actor.fotogramas_clave(actor, pasos)
    return actor


def mueve(t0, t1, desde, hasta, dur, curva=LLEGA):
    return transforma("translate", [0, t0, t1], [desde, desde, hasta], dur, curva) if t0 > 0 else \
        transforma("translate", [0, t1], [desde, hasta], dur, curva)


def vaiven(dx=4, dy=5, periodo=2.4, fase=0.0):
    return ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0", f"{-dx} {-dy}", "0 0"], periodo, fase)


def copos(semilla, n=80, op=0.85, vel=150, rmax=6, deriva=60):
    """Nevada que se repite sin costura."""
    rnd = random.Random(semilla)
    periodo = H + 100
    puntos = ""
    for _ in range(n):
        x, y, rad = rnd.uniform(-60, W + 60), rnd.uniform(0, periodo), rnd.uniform(2, rmax)
        for yy, xx in ((y, x), (y - periodo, x - deriva)):
            puntos += f'<circle cx="{f(xx)}" cy="{f(yy)}" r="{f(rad)}"/>'
    return (f'<g fill="#eef4ff" opacity="{op}">{puntos}<animateTransform attributeName="transform" type="translate" '
            f'dur="{f(periodo / vel)}s" repeatCount="indefinite" values="0 0;{deriva} {periodo}"/></g>')


def cuervo(x, y, s, fase=0.0, color=TINTA):
    ala = ciclo("scale", ["1 1", "1 -0.35", "1 1"], 0.55, fase)
    return en(x, y, f'<g>{ala}<path d="M 0 0 Q -30 -32 -70 -8 Q -36 -12 -4 12 L 0 24 L 6 12 Q 36 -12 70 -8 '
                    f'Q 30 -32 0 0 Z" fill="{color}"/></g>', s)


def cruz(x, y, s, giro=0, placa=""):
    out = (p_("M -16 0 L -14 -250 L 14 -250 L 16 0 Z", "#5a3d2a", 7)
           + p_("M -84 -196 L 84 -204 L 86 -170 L -82 -162 Z", "#6b4a32", 7)
           + p_("M -16 -250 Q 0 -274 16 -250 Z", "#eef4ff", 5)
           + p_("M -84 -196 Q -40 -214 -14 -200 M 14 -201 Q 50 -218 84 -204", "none", 12, "#eef4ff")
           + p_("M -4 -140 L -2 -30 M 6 -110 L 5 -60 M -60 -184 L -30 -186", "none", 4, "#3a2618"))
    if placa:
        out += r(-56, -138, 112, 40, "#c9a24a", 5, rx=6) + texto(0, -109, placa, 24, "#2a1a10")
    return en(x, y, out, s, giro)


def rama_moho(x, y, ang, largo, ancho, semilla, t, dur_crece=1.2, color="#0c0812", luz="#5a3a78", hijas=2):
    """Zarcillo de moho negro que crece desde (x, y) a partir de `t`."""
    rnd = random.Random(semilla)
    pts, a = [(x, y)], ang
    for _ in range(5):
        a += rnd.uniform(-0.55, 0.55)
        x0, y0 = pts[-1]
        pts.append((x0 + math.cos(a) * largo / 5, y0 + math.sin(a) * largo / 5))
    out = ""
    # tres tramos que se afinan
    for i, (ini, fin, k) in enumerate(((0, 3, 1.0), (2, 5, 0.6), (4, 6, 0.3))):
        d = suave(pts[ini:fin], cerrado=False)
        t0 = t + i * dur_crece * 0.28
        anim = (f'<animate attributeName="stroke-dashoffset" begin="{f(t0)}s" dur="{f(dur_crece * 0.45)}s" '
                f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.3 0 0.4 1" values="1;0"/>')
        for col, w in ((color, ancho * k), (luz, ancho * k * 0.28)):
            out += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(w)}" stroke-linecap="round" '
                    f'pathLength="1" stroke-dasharray="1 2" stroke-dashoffset="1">{anim}</path>')
    for k in range(hijas):
        j = 1 + k * 2
        lado = 1 if k % 2 else -1
        out += rama_moho(pts[j][0], pts[j][1], ang + lado * rnd.uniform(0.7, 1.2), largo * 0.45, ancho * 0.5,
                         semilla * 7 + k + 1, t + dur_crece * 0.2 * j, dur_crece * 0.6, color, luz, 0)
    return out


def mancha(x, y, rad, semilla, color="#0c0812", op=1.0):
    """Cerco de moho: borde blando y unas gotas sueltas alrededor."""
    rnd = random.Random(semilla)
    pts = []
    for i in range(12):
        a = math.tau * i / 12
        k = rad * (rnd.uniform(0.98, 1.18) if i % 2 == 0 else rnd.uniform(0.82, 0.96))
        pts.append((x + math.cos(a) * k, y + math.sin(a) * k * 0.82))
    out = p_(suave(pts), color, 0, op=op)
    for _ in range(6):
        a, d = rnd.uniform(0, math.tau), rad * rnd.uniform(1.15, 1.6)
        out += elipse(x + math.cos(a) * d, y + math.sin(a) * d * 0.82, rad * 0.13, rad * 0.11, color, op=op)
    return out


def bebe(uid, x, y, s=1.0, dormida=False, giro=0, brilla=False, manta="#f2b9c4"):
    """Rose de bebé: arrullo, cabeza grande y un mechón."""
    piel = "#f7d3ba"
    out = atm.brillo(uid + "bb", 0, 20, 190, 190, "#ffe7a0", 0.85) if brilla else ""
    out += (p_("M -86 30 C -110 120 -50 190 10 182 C 80 176 108 100 84 28 C 50 70 -40 74 -86 30 Z", manta, 8)
            + p_("M -70 62 C -20 110 40 100 82 52 M -54 120 C -10 154 40 150 76 110", "none", 6, oscuro(manta, 0.3))
            + elipse(0, -14, 74, 68, piel, 8)
            + p_("M -20 -76 Q -6 -108 22 -92 Q 2 -92 8 -74 Q -8 -88 -20 -76 Z", "#6a4024", 5)
            + elipse(-42, 8, 15, 9, "#e98a86", op=0.55) + elipse(42, 8, 15, 9, "#e98a86", op=0.55))
    for lado in (-1, 1):
        ex = lado * 26
        if dormida:
            out += p_(f"M {ex - 14} -10 Q {ex} 4 {ex + 14} -10", "none", 7)
        else:
            out += (elipse(ex, -12, 13, 16, "#ffffff", 5)
                    + f'<g>{circ(ex, -9, 9, "#3f6f86")}{circ(ex, -9, 4.5, TINTA)}{circ(ex - 3, -13, 3, "#ffffff")}'
                      f'{ciclo("translate", ["0 0", "3 0", "0 0", "-2 1", "0 0"], 3.0)}</g>')
    out += (p_("M -5 8 Q 0 13 5 8", "none", 5) + p_("M -13 28 Q 0 40 13 28", "none", 6)
            + p_("M -78 40 Q -30 78 0 68 Q 34 80 80 38 Q 30 54 0 48 Q -30 56 -78 40 Z", claro(manta, 0.25), 6))
    return en(x, y, out, s, giro)


def foto_marco(x, y, w, h, contenido, uid, pie=""):
    """Fotografía en papel con borde blanco, centrada en (x, y)."""
    cid = f"{uid}fc"
    out = (r(-w / 2 + 14, -h / 2 + 18, w, h, TINTA, rx=14, op=0.5)
           + r(-w / 2, -h / 2, w, h, "#f4efe2", 8, rx=14)
           + f'<clipPath id="{cid}"><rect x="{f(-w / 2 + 28)}" y="{f(-h / 2 + 28)}" width="{f(w - 56)}" '
             f'height="{f(h - 150)}"/></clipPath><g clip-path="url(#{cid})">{contenido}</g>'
           + r(-w / 2 + 28, -h / 2 + 28, w - 56, h - 150, "none", 6))
    if pie:
        out += texto(0, h / 2 - 42, pie, 66, "#2b3a6a", fuente="'Bradley Hand', 'Comic Sans MS', cursive")
    return en(x, y, out)


# ================================================================ decorados

def cielo(uid, hz, paradas):
    return grad(uid, paradas) + r(X0, -200, X1 - X0, hz + 210, f"url(#{uid})")


def montes(y, color, nieve="#dfe8fa", semilla=3, alto=260):
    rnd = random.Random(semilla)
    out, x = "", X0 - 80
    while x < X1:
        w, h = rnd.randint(300, 460), rnd.randint(int(alto * 0.6), alto)
        out += p_(f"M {x} {y} L {x + w / 2} {y - h} L {x + w} {y} Z", color, 5)
        out += p_(f"M {x + w / 2 - w * 0.14} {y - h * 0.72} L {x + w / 2} {y - h} L {x + w / 2 + w * 0.14} {y - h * 0.72} "
                  f"L {x + w / 2 + 20} {y - h * 0.78} L {x + w / 2} {y - h * 0.66} L {x + w / 2 - 28} {y - h * 0.77} Z", nieve)
        x += int(w * 0.62)
    return out


def casita(x, y, s, luz=True, color="#4b3448"):
    out = (r(-90, -130, 180, 130, color, 7)
           + p_("M -122 -116 L 0 -240 L 122 -116 Z", "#2e2338", 7)
           + p_("M -122 -116 L 0 -240 L 122 -116 L 98 -118 L 76 -134 L 40 -122 L 4 -206 L -44 -156 L -70 -122 Z", "#eef4ff", 5)
           + r(-62, -92, 44, 52, "#ffc25a" if luz else "#161028", 6)
           + p_("M -40 -92 V -40 M -62 -66 H -18", borde=4)
           + r(22, -86, 46, 86, "#22182c", 6))
    return en(x, y, out, s)


def castillo_lejos(x, y, s, color="#2b2448"):
    out = ""
    for tx, w, h in ((-150, 70, 220), (-60, 90, 360), (50, 70, 290), (140, 60, 200)):
        out += r(tx - w / 2, -h, w, h, color, 5)
        out += p_(f"M {tx - w / 2 - 12} {-h} L {tx} {-h - w * 1.4} L {tx + w / 2 + 12} {-h} Z", oscuro(color, 0.3), 5)
        out += r(tx - 8, -h + 40, 16, 30, "#ffc25a", rx=8)
    out += r(-200, -110, 380, 110, color, 5)
    return en(x, y, out, s)


def suelo_nieve(uid, hz, c1="#b9c6ea", c2="#5b66a0"):
    return (grad(uid + "sn", [(0, c1), (1, c2)])
            + p_(f"M {X0} {hz} Q 260 {hz - 40} 520 {hz} Q 790 {hz + 34} {X1} {hz - 16} L {X1} {H + 100} L {X0} {H + 100} Z",
                 f"url(#{uid}sn)", 6))


def aldea(uid, hz=900, amanecer=False):
    paradas = ([(0, "#3a3a78"), (0.6, "#d97a78"), (1, "#ffd48a")] if amanecer
               else [(0, "#0d1234"), (0.6, "#2e3a70"), (1, "#7a82b0")])
    fondo = (cielo(uid, hz, paradas) + montes(hz - 20, "#3a4478" if not amanecer else "#7a5a86", semilla=5, alto=330)
             + castillo_lejos(760, hz - 90, 0.8))
    medio = (casita(120, hz + 10, 0.9) + casita(330, hz - 6, 0.66, False) + casita(690, hz - 4, 0.7)
             + casita(920, hz + 16, 0.95, False) + suelo_nieve(uid, hz))
    return fondo, medio


def pantano(uid, hz=940):
    """La granja de Luisiana: verde húmedo, árboles con musgo, casa de tablas y moho."""
    fondo = cielo(uid, hz, [(0, "#0a1612"), (0.6, "#1f3a2c"), (1, "#5a6e3e")])
    fondo += atm.brillo(uid, 800, 400, 210, 210, "#e8f0b0", 0.45) + circ(800, 400, 58, "#d9e2a8")
    rnd = random.Random(12)
    for x in (40, 190, 850, 990):
        fondo += p_(f"M {x - 26} {hz} Q {x - 8} {hz - 300} {x - 40} {hz - 560} L {x + 12} {hz - 540} "
                    f"Q {x + 24} {hz - 300} {x + 30} {hz} Z", "#0e1c16", 5)
        fondo += p_(f"M {x - 14} {hz - 500} Q {x - 130} {hz - 600} {x - 190} {hz - 520} M {x} {hz - 520} "
                    f"Q {x + 100} {hz - 640} {x + 180} {hz - 560}", "none", 22, "#0e1c16")
        for k in range(6):
            mx = x + rnd.uniform(-170, 160)
            my = hz - rnd.uniform(500, 580)
            fondo += g(p_(f"M {f(mx)} {f(my)} q -10 60 6 {rnd.randint(90, 160)} q 4 -60 14 -90 Z", "#3c5436", 0),
                       ciclo("rotate", [f"0 {f(mx)} {f(my)}", f"5 {f(mx)} {f(my)}", f"0 {f(mx)} {f(my)}"],
                             rnd.uniform(2.6, 4)))
    casa = (r(262, hz - 380, 500, 380, "#3d3a2c", 8)
            + p_(f"M 232 {hz - 370} L 420 {hz - 540} L 600 {hz - 540} L 792 {hz - 370} Z", "#252319", 8)
            + "".join(p_(f"M 266 {y} H 758", "none", 3, "#232016") for y in range(hz - 340, hz, 40)))
    for x in (312, 620):
        casa += (r(x, hz - 300, 92, 120, "#e8c45a", 8) + p_(f"M {x + 46} {hz - 300} v 120 M {x} {hz - 240} h 92", borde=6)
                 + atm.brillo(uid + f"v{x}", x + 46, hz - 240, 120, 130, "#e8c45a", 0.45, parpadeo=2.3 + x % 3))
    casa += (r(462, hz - 220, 110, 220, "#141109", 8)
             + r(240, hz - 160, 544, 22, "#57503a", 6)
             + "".join(r(x, hz - 160, 18, 160, "#57503a", 5) for x in (252, 410, 596, 754)))
    medio = casa + mancha(300, hz - 330, 54, 1) + mancha(742, hz - 90, 66, 2) + mancha(560, hz - 420, 40, 3)
    medio += grad(uid + "ag", [(0, "#2c4634"), (1, "#0a140f")]) + r(X0, hz, X1 - X0, H - hz + 100, f"url(#{uid}ag)", 5)
    for i, (x, y, rx) in enumerate(((200, hz + 80, 180), (720, hz + 150, 240), (420, hz + 280, 200), (800, hz + 380, 150))):
        medio += g(elipse(x, y, rx, 9, "#8aa860", op=0.35), ciclo("translate", ["0 0", "30 0", "0 0"], 3 + i * 0.4))
    return fondo, medio


def luciernagas(semilla, n=16, y0=500, y1=1200):
    return atm.polvo(semilla, n, "#d8ff8a", y0, y1, 1.0)


def salon_cuna(uid, hz=800):
    fondo = esc._habitacion(uid, hz, "#8a6448", "#4a2d22", "#4a3024")
    for x in range(-90, 1100, 130):
        fondo += p_(f"M {x} -100 V {hz + 160}", "none", 30, "#9a7454", op=0.45)
    cid = f"{uid}vent"
    vista = (cielo(uid + "vc", hz - 240, [(0, "#101a44"), (1, "#4a5a94")])
             + montes(hz - 180, "#3a4880", semilla=9, alto=200) + r(560, hz - 190, 360, 60, "#c5d2f0")
             + copos(4, 36, 0.8, 120, 4, 30))
    fondo += (f'<clipPath id="{cid}"><rect x="590" y="{hz - 500}" width="300" height="340" rx="120"/></clipPath>'
              f'<g clip-path="url(#{cid})">{vista}</g>'
              + r(590, hz - 500, 300, 340, "none", 18, rx=120)
              + p_(f"M 740 {hz - 500} V {hz - 160} M 590 {hz - 320} H 890", borde=12))
    medio = (atm.brillo(uid, 150, hz - 320, 330, 300, "#ffd27a", 0.7)
             + p_(f"M 96 {hz - 300} L 204 {hz - 300} L 180 {hz - 420} L 120 {hz - 420} Z", "#ffd98a", 8)
             + p_(f"M 150 {hz - 300} V {hz - 170}", "none", 14) + r(70, hz - 170, 180, 360, "#5a3624", 8, rx=12))
    return fondo, medio


def arana(uid, x, y, s, fase=0.0):
    """Lámpara de araña con velas que titilan."""
    out = p_("M 0 -420 V -40", "none", 8, "#7a5a28")
    out += p_("M -190 0 C -150 80 -40 70 0 20 C 40 70 150 80 190 0", "none", 16)
    out += p_("M -190 0 C -150 80 -40 70 0 20 C 40 70 150 80 190 0", "none", 8, "#d9a93c")
    out += p_("M -22 -40 H 22 L 34 30 L 0 66 L -34 30 Z", "#d9a93c", 7)
    for i, vx in enumerate((-190, -104, 104, 190)):
        vy = 0 if abs(vx) > 150 else 42
        out += r(vx - 11, vy - 46, 22, 46, "#f4ecd8", 5)
        out += atm.brillo(uid + f"a{i}", vx, vy - 66, 80, 80, "#ffc25a", 0.6)
        llama = p_(f"M {vx} {vy - 92} Q {vx + 16} {vy - 64} {vx} {vy - 48} Q {vx - 16} {vy - 64} {vx} {vy - 92} Z", "#ffdd6a", 4)
        out += g(llama, ciclo("translate", ["0 0", "2 -3", "-2 1", "0 0"], 0.4, fase + i * 0.1))
    for i in range(9):
        cx = -150 + i * 37.5
        out += p_(f"M {cx} {58 - abs(i - 4) * 6} l 9 18 l -9 18 l -9 -18 Z", "#dff0ff", 3)
    return en(x, y, g(out, ciclo("rotate", ["0 0 -420", "2.4 0 -420", "0 0 -420", "-2.4 0 -420", "0 0 -420"], 4.0, fase)), s)


def salon_castillo(uid, hz=880):
    fondo = cielo(uid, hz, [(0, "#160c22"), (1, "#4a2a46")])
    for x in (60, 340, 620, 900):
        fondo += p_(f"M {x - 100} {hz} V {hz - 420} Q {x - 100} {hz - 600} {x} {hz - 640} Q {x + 100} {hz - 600} "
                    f"{x + 100} {hz - 420} V {hz} Z", "#2a1836", 8)
        fondo += p_(f"M {x - 56} {hz - 180} V {hz - 420} Q {x - 56} {hz - 520} {x} {hz - 560} Q {x + 56} {hz - 520} "
                    f"{x + 56} {hz - 420} V {hz - 180} Z", "#5a6aa8", 6)
        fondo += p_(f"M {x} {hz - 560} V {hz - 180} M {x - 56} {hz - 360} H {x + 56}", borde=6)
    medio = (grad(uid + "su", [(0, "#4a2b3a"), (1, "#1a0e18")]) + r(X0, hz, X1 - X0, H - hz + 100, f"url(#{uid}su)", 6)
             + p_(f"M 430 {hz} L 594 {hz} L 900 {H + 90} L 120 {H + 90} Z", "#8e1f34", 7)
             + p_(f"M 448 {hz} L 180 {H + 90} M 576 {hz} L 840 {H + 90}", "none", 7, "#d9a93c"))
    return fondo, medio


def cueva(uid, hz=900):
    fondo = cielo(uid, H, [(0, "#0b0814"), (0.55, "#261a3a"), (1, "#0d0916")])
    fondo += atm.brillo(uid, 512, 620, 560, 560, "#6a4a9a", 0.55)
    rnd = random.Random(8)
    for i in range(9):
        x = -60 + i * 145
        h = rnd.randint(160, 340)
        fondo += p_(f"M {x - 80} -100 Q {x - 20} {h * 0.4} {x} {h} Q {x + 30} {h * 0.4} {x + 90} -100 Z", "#150f22", 6)
    medio = p_(f"M {X0} {hz + 240} Q 220 {hz + 160} 512 {hz + 250} Q 800 {hz + 320} {X1} {hz + 200} L {X1} {H + 90} "
               f"L {X0} {H + 90} Z", "#120c1c", 8)
    for i, (x, y, rad) in enumerate(((60, 420, 110), (970, 360, 130), (90, 1150, 150), (940, 1100, 130))):
        medio += g(mancha(x, y, rad, 20 + i), ciclo("translate", ["0 0", "0 8", "0 0"], 2.6 + i * 0.3))
    for i, (x, y, a) in enumerate(((-20, 400, 0.3), (1040, 330, 2.8), (-20, 1150, -0.4), (1040, 1100, 3.5))):
        medio += rama_moho(x, y, a, 360, 44, 40 + i, 0.05 + i * 0.1, 1.6)
    return fondo, medio


# ================================================================ planos

def S001():
    """Gancho: la cara en sombra de Ethan abre los ojos mientras el moho lo rodea."""
    uid, dur = "S001", DUR["S001"]
    fondo = cielo(uid, H, [(0, "#0b0f2c"), (0.55, "#39406e"), (1, "#8a90bc")])
    fondo += atm.brillo(uid, 512, 650, 560, 620, "#aab8ff", 0.55) + montes(1010, "#2a3262", semilla=2, alto=380)
    medio = (cruz(150, 1180, 1.5, -7) + cruz(900, 1120, 1.25, 8) + cruz(805, 900, 0.6, -4)
             + cuervo(195, 790, 0.9, 0.2) + cuervo(852, 500, 0.7, 0.5) + suelo_nieve(uid, 1180))
    base = POSES["de_pie"].con(brazo_a=((16, 4), (6, 10)), brazo_b=((16, 4), (6, 10)), cabeza_baja=14)
    ethan = Actor(ETHAN_OJOS, base, Vista(giro=8), "sorpresa", borde="#9fc4ff", luz=1, parpadeos=(0.3, 2.6),
                  claves=[(0.1, {}), (0.55, {"pose": base.con(cabeza_baja=0, cabeza_ladeo=-3)}),
                          (2.4, {}), (3.3, {"pose": base.con(cabeza_baja=4, cabeza_ladeo=5, cabeza_giro=-9)})])
    enc = encuadrar("primer", ethan.esqueleto(), x=512, ajuste=0.84, dy=190)
    acerca = transforma("translate", [0, 0.7], ["0 80", "0 0"], dur, LLEGA)
    moho = ""
    for i, (x, y, a) in enumerate(((-30, 560, 0.25), (1050, 640, 2.95), (-30, 1000, -0.25), (1050, 1060, 3.4),
                                   (-30, 1360, -0.7), (1050, 1380, 3.9))):
        moho += rama_moho(x, y, a, 330 if i < 4 else 300, 40, 3 + i, 0.05 + i * 0.12, 1.5)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(ethan, enc, acerca)], delante=moho,
                 atmosfera=copos(1, 90, 0.85, 170),
                 rotulos=[rotulo("ETHAN WINTERS", 320, 82, t=0.35, caja="#d8343f")],
                 vineta=0.75, foco=(512, 660), t_foto=2.3)


def S002():
    """Recuerdo: Ethan, de espaldas y con linterna, camina hacia la casa del pantano."""
    uid, dur = "S002", DUR["S002"]
    fondo, medio = pantano(uid, 900)
    anda = POSES["caminar"].con(brazo_b=((14, 34), (10, 60)), mano_b="puno")
    otra = anda.con(pierna_a=anda.pierna_b, pierna_b=anda.pierna_a, brazo_a=((8, -18), (6, 8)))
    ethan = Actor(ETHAN, anda, Vista(giro=176), parpadeos=(), borde="#e8f0a0", luz=1,
                  claves=[(0.45, {"pose": otra}), (0.9, {"pose": anda}), (1.35, {"pose": otra}),
                          (1.8, {"pose": anda}), (2.3, {"pose": otra})])
    ligero(ethan)
    enc = Encuadre(360, 1300, 0.78)
    avanza = transforma("translate", [0, dur], ["-30 40", "50 -60"], dur, "0.3 0.1 0.6 0.9")
    haz = (grad(uid + "haz", [(0, "#fff6c0"), (1, "#fff6c0")], 1, 0)
           + f'<g opacity="0.3">{p_("M 440 1000 L 420 620 L 660 720 Z", f"url(#{uid}haz)")}'
           + ciclo("rotate", ["-5 440 1000", "6 440 1000", "-5 440 1000"], 2.4) + "</g>"
           + atm.brillo(uid + "h", 530, 700, 180, 120, "#fff6c0", 0.65))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=haz, actores=[(ethan, enc, avanza)],
                 atmosfera=atm.niebla(uid, 3, 1100, "#8ab08a", 0.4, 6) + luciernagas(2),
                 vineta=0.75, foco=(512, 750), t_foto=2.0)


def S003():
    """Mia en el porche toma la mano de Ethan; dentro, la familia infectada."""
    uid, dur = "S003", DUR["S003"]
    fondo = cielo(uid, H, [(0, "#101c16"), (1, "#33442c")])
    for x in range(-100, 1120, 90):
        fondo += r(x, -100, 84, H + 200, "#2f3124" if (x // 90) % 2 else "#35382a", 5)
    medio = ""
    # ventana con la familia: siluetas de ojos encendidos
    medio += r(540, 290, 390, 480, "#d9c25e", 12, rx=8) + atm.brillo(uid, 735, 520, 300, 320, "#ffe27a", 0.55)
    sombras = ""
    for i, (x, y, k, ladeo) in enumerate(((655, 610, 0.92, -10), (862, 540, 1.0, 12), (772, 690, 0.68, -4))):
        busto = (p_(f"M -110 300 C -108 110 -70 72 -24 62 L 24 62 C 70 72 108 110 110 300 Z", "#172016", 7, "#4a5a38")
                 + elipse(0, 0, 62, 70, "#172016")
                 + p_("M -62 -6 C -74 -104 74 -104 62 -6 C 74 50 60 80 44 88 C 56 20 40 -36 0 -38 C -40 -36 -56 20 -44 88 "
                      "C -60 80 -74 50 -62 -6 Z", "#0d120c", 6, "#4a5a38")
                 + "".join(circ(dx, -2, 10, "#ff9a2a") + circ(dx, -2, 3.5, "#3a1000") for dx in (-22, 22)))
        sombras += g(en(x, y, busto, k, ladeo), vaiven(4, 5, 2.4 + i * 0.4, i * 0.6))
    medio += (f'<clipPath id="{uid}vf"><rect x="540" y="290" width="390" height="480"/></clipPath>'
              f'<g clip-path="url(#{uid}vf)">{brota(sombras, 0.7, 735, 760, 0.9, 0.82, 60)}</g>'
              + p_("M 735 290 V 770 M 540 470 H 930", borde=12) + r(520, 762, 430, 34, "#57503a", 7))
    medio += mancha(150, 330, 120, 4) + mancha(960, 900, 120, 5) + mancha(430, 240, 60, 6)
    medio += rama_moho(120, 330, 1.2, 420, 34, 9, 0.1, 1.8) + rama_moho(960, 900, 3.9, 380, 34, 11, 0.4, 1.8)
    base = POSES["de_pie"].con(brazo_a=((14, 6), (8, 18)), brazo_b=((12, 6), (8, 14)), cabeza_giro=26)
    mira = base.con(brazo_a=((34, 30), (8, 70)), mano_a="abierta", cabeza_giro=-20, cabeza_ladeo=-7)
    mia = Actor(MIA, base, Vista(giro=-6), "miedo", (0.8, 0), borde="#e8f0a0", luz=1, parpadeos=(0.4, 2.9),
                claves=[(0.5, {}), (1.6, {"pose": base.con(cabeza_giro=32, cabeza_baja=-4)}),
                        (2.4, {"pose": mira, "expresion": "tristeza", "mirada": (-0.8, -0.2)})])
    enc_m = encuadrar("medio", mia.esqueleto(), x=385, dy=60)
    ligero(mia, 3)
    tira = POSES["senalar"].espejo().con(brazo_a=((30, 40), (50, 60)), mano_a="abierta", cabeza_giro=14)
    ethan = Actor(ETHAN, tira, Vista(giro=34), borde="#e8f0a0", luz=1, parpadeos=(), fase=0.8)
    enc_e = Encuadre(110, 1700, 1.5)
    entra = transforma("translate", [0, 0.6], ["-130 30", "0 0"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(mia, enc_m, mueve(0, 0.55, "60 20", "0 0", dur)),
                                                                (ethan, enc_e, entra)],
                 atmosfera=luciernagas(5, 14) + atm.niebla(uid, 8, 1330, "#8ab08a", 0.35, 4),
                 vineta=0.7, foco=(480, 640), t_foto=2.9)


def _cuna(x, y):
    """Cuna de madera vista un poco desde arriba: (atrás, delante)."""
    atras = (p_("M -300 -20 Q -300 -150 0 -160 Q 300 -150 300 -20 L 270 80 L -270 80 Z", "#6b3f26", 10)
             + elipse(0, 30, 268, 92, "#f4ecdc", 8))
    delante = p_("M -300 -10 Q -200 100 0 108 Q 200 100 300 -10 L 262 240 Q 0 310 -262 240 Z", "#8a5232", 10)
    for bx in range(-220, 221, 88):
        delante += p_(f"M {bx} {96 - abs(bx) * 0.22} L {bx * 0.9} {266 - abs(bx) * 0.1}", "none", 30, "#a86c42")
    delante += p_("M -300 -10 Q -200 100 0 108 Q 200 100 300 -10", "none", 30) + \
        p_("M -300 -10 Q -200 100 0 108 Q 200 100 300 -10", "none", 16, "#a86c42")
    delante += p_("M -300 270 Q 0 360 300 270", "none", 28, "#5a3420")
    return en(x, y, atras), en(x, y, delante)


def S004():
    """Europa: Mia se asoma a la cuna de Rose; al final, una luz roja en la ventana."""
    uid, dur = "S004", DUR["S004"]
    fondo, medio = salon_cuna(uid, 760)
    base = POSES["de_pie"].con(brazo_a=((22, 30), (-20, 70)), brazo_b=((22, 30), (-20, 70)), torso=24,
                               cabeza_baja=12, cabeza_ladeo=-10, mano_a="abierta", mano_b="abierta")
    alerta = base.con(torso=12, cabeza_baja=-4, cabeza_ladeo=2, cabeza_giro=38)
    mia = Actor(MIA, base, Vista(giro=6), "feliz", (0, 0.7), borde="#ffd27a", luz=-1, parpadeos=(1.3,),
                claves=[(0.3, {}), (1.4, {"pose": base.con(cabeza_ladeo=10)}), (dur - 1.5, {}),
                        (dur - 0.9, {"pose": alerta, "expresion": "miedo", "mirada": (0.9, -0.3)})])
    enc = Encuadre(330, 1290, 1.02)
    ligero(mia, 3)
    atras, delante = _cuna(540, 930)
    nina = g(bebe(uid, 545, 868, 1.18, manta="#f2b9c4"), vaiven(3, 5, 2.2))
    cuna = f'<g>{ciclo("rotate", ["-1.6 540 1250", "1.6 540 1250", "-1.6 540 1250"], 2.6)}{atras}{nina}{delante}</g>'
    alarma = (f'<g opacity="0"><animate attributeName="opacity" begin="{f(dur - 1.4)}s" dur="0.5s" repeatCount="3" '
              f'values="0;1;0"/>{atm.brillo(uid + "al", 760, 420, 520, 520, "#ff2a3a", 0.75)}</g>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(mia, enc), (cuna, None)],
                 delante=alarma, atmosfera=atm.polvo(3, 26, "#ffe2a8", 300, 1100, 0.8),
                 rotulos=[rotulo("ROSE", 310, 96, t=0.5, x=350, caja="#e8708a")],
                 vineta=0.66, foco=(520, 800), t_foto=2.4)


def S005():
    """Puerta reventada: el comando de Chris se lleva a Rose; Ethan, en el suelo, alarga la mano."""
    uid, dur = "S005", DUR["S005"]
    fondo, _ = salon_cuna(uid, 760)
    fondo += r(X0, -200, X1 - X0, H + 300, "#0b0d24", op=0.55)
    vano = (r(250, 250, 524, 700, "#cfe2ff", 14) + atm.brillo(uid, 512, 600, 520, 560, "#e8f2ff", 0.85)
            + p_("M 250 950 L 774 950 L 1010 1536 L 30 1536 Z", "#cfe2ff", 0, op=0.2))
    puerta = en(250, 250, p_("M 0 0 L -150 60 L -150 760 L 0 700 Z", "#5a3624", 10)
                + p_("M -20 90 L -130 130 V 330 L -20 300 Z M -20 380 L -130 410 V 650 L -20 610 Z", "#452a1c", 6))
    puerta = g(puerta, transforma("translate", [0, 0.25], ["150 0", "0 0"], dur, ARRANCA))
    astillas = ""
    rnd = random.Random(4)
    for i in range(14):
        x, y = rnd.uniform(260, 760), rnd.uniform(400, 900)
        trozo = p_(f"M {f(x)} {f(y)} l 46 -10 l -18 22 Z", "#7a4a30", 4)
        astillas += g(trozo, transforma("translate", [0, 1.4], ["0 0", f"{f((x - 512) * 1.3)} {f(rnd.uniform(-120, 260))}"],
                                        dur, "0.1 0.8 0.3 1"))
    comando = ""
    for i, (x, s) in enumerate(((340, 0.68), (706, 0.72))):
        casco = Personaje(f"soldado{i}", pelo=("calvo", "#111111"), accesorios=("gorro",), corpulencia=1.2)
        fig = fijo(casco, POSES["arma_baja"], x, 1000, s, f"{uid}sol{i}", -18 if i else 18)
        lx = x + (-30 if i else 30)
        linterna = (f'<g opacity="0.33">{p_(f"M {lx} 720 L {lx - 330} 1250 L {lx - 90} 1300 Z" if i == 0 else f"M {lx} 720 L {lx + 90} 1300 L {lx + 330} 1250 Z", "#ffffff")}'
                    + ciclo("rotate", [f"-7 {lx} 720", f"8 {lx} 720", f"-7 {lx} 720"], 1.6, i * 0.5) + "</g>")
        comando += plana(fig, "#141838", f"{uid}sol{i}") + linterna + circ(lx, 720, 13, "#ffffff")
    coge = POSES["de_pie"].con(brazo_a=((20, 34), (-52, 72)), brazo_b=((16, 30), (-30, 76)), mano_a="abierta",
                               mano_b="abierta", cabeza_giro=14, pierna_a=((8, -18), (6, -30)),
                               pierna_b=((8, 24), (6, 6)))
    chris = Actor(CHRIS, coge, Vista(giro=14), "determinacion", (0.4, 0.2), borde="#cfe2ff", luz=1, parpadeos=(1.7,),
                  claves=[(0.5, {}), (dur, {"pose": coge.con(cabeza_giro=34, torso=8)})])
    enc_c = Encuadre(560, 1120, 0.86)
    ligero(chris, 3)
    ex, ey = enc_c.punto(chris.esqueleto().marca("pecho"))
    nina = bebe(uid, ex + 6, ey + 22, 0.72, manta="#f2b9c4", giro=-18)
    sale = transforma("translate", [0, 0.9, dur], ["0 0", "0 0", "110 -14"], dur, SUAVE)
    estira = POSES["senalar"].con(brazo_b=((60, 40), (100, 30)), mano_b="abierta", torso=26, cabeza_baja=-10,
                                  pierna_a=((10, 86), (4, 2)), pierna_b=((10, 86), (4, 2)))
    ethan = Actor(ETHAN, estira.con(brazo_b=((30, 40), (30, 50))), Vista(giro=150), borde="#cfe2ff", luz=1,
                  parpadeos=(), claves=[(0.3, {}), (1.2, {"pose": estira})])
    enc_e = Encuadre(210, 1540, 1.12)
    carga = f"<g>{sale}{{}}</g>"
    grupo = [(carga.format(chris_svg(uid, chris, enc_c, dur) + nina), None), (ethan, enc_e)]
    return Plano(uid, dur, esc.Capas(fondo, vano + comando + puerta, ""), actores=grupo,
                 delante=astillas, mover=ciclo("translate", ["0 0", "4 -2", "-4 2", "2 1", "0 0"], 0.4),
                 atmosfera=atm.humo(uid, 260, 1000, "#c9d4f0", 5, 420, 2.4, 1.6)
                 + atm.humo(uid, 770, 1000, "#c9d4f0", 5, 380, 2.8, 1.5) + destello(0.05, "#ffffff", 0.9, 0.45),
                 vineta=0.66, foco=(540, 700), t_foto=1.5)


def chris_svg(uid, actor, enc, dur):
    """El actor ya escrito, para meterlo en un grupo que se mueve con lo que carga."""
    return Plano(uid + "c", dur)._actor(0, actor, enc)


def S006():
    """Gran general: Ethan se levanta en la nieve bajo las cuatro sombras de los señores."""
    uid, dur = "S006", DUR["S006"]
    fondo, medio = aldea(uid, 930)
    senores = ""
    datos = ((170, 620, 1.0, Personaje("s1", pelo=("bob", "#111111"), accesorios=("sombrero_ancho",), corpulencia=1.0)),
             (400, 650, 0.78, Personaje("s2", pelo=("melena", "#111111"), corpulencia=0.8)),
             (630, 650, 0.8, Personaje("s3", pelo=("calvo", "#111111"), corpulencia=1.55)),
             (850, 620, 0.95, Personaje("s4", pelo=("melena", "#111111"), accesorios=("gorra",), corpulencia=1.25)))
    for i, (x, y, s, p) in enumerate(datos):
        pose = POSES["decidido"].con(cabeza_baja=12, torso=12 if i == 2 else 0)
        fig = fijo(p, pose, x, y + 260, s * 0.82, f"{uid}sen{i}")
        col = "#161033"
        cy = y + 260 - 640 * s * 0.82
        ojos = "".join(circ(x + dx, cy, 8, "#ff4a3a") + atm.brillo(f"{uid}oj{i}{dx}", x + dx, cy, 26, 26, "#ff4a3a", 0.8)
                       for dx in (-20, 20))
        senores += brota(g(plana(fig, col, f"{uid}sen{i}", 0.92) + ojos, vaiven(3, 8, 3.0, i * 0.7)),
                         0.7 + i * 0.4, x, y + 200, 0.7, 0.6, 90)
    bruma = atm.niebla(uid, 14, 820, "#8a92c8", 0.75, 6, 60)
    suelo = medio + cruz(120, 1230, 0.9, -8) + cruz(905, 1180, 0.75, 9) + cruz(760, 1050, 0.4, -5)
    tirado = POSES["de_rodillas"].con(brazo_a=((20, 50), (6, 40)), brazo_b=((20, 50), (6, 40)), torso=48,
                                      cabeza_baja=24, mano_a="abierta", mano_b="abierta")
    alza = POSES["de_rodillas"].con(brazo_a=((18, 12), (8, 30)), brazo_b=((18, 12), (8, 30)), torso=-4,
                                    cabeza_baja=-18)
    ethan = Actor(ETHAN_OJOS, tirado, Vista(giro=24), "sorpresa", (0, -0.6), borde="#cfd9ff", luz=1,
                  parpadeos=(0.35,), claves=[(0.3, {}), (1.5, {"pose": alza}), (2.6, {}),
                                             (3.4, {"pose": alza.con(cabeza_giro=-30)})])
    ligero(ethan, 1)
    enc = Encuadre(500, 1230, 0.72)
    huellas = "".join(elipse(500 + 60 * (i % 2) + i * 50, 1260 + i * 52, 30, 11, "#6a76b0", op=0.8) for i in range(5))
    return Plano(uid, dur, esc.Capas(fondo + senores, suelo + huellas, ""), actores=[(ethan, enc)],
                 delante=elipse(505, 1232, 150, 28, "#dfe7fb", op=0.9),
                 atmosfera=bruma + g(cuervo(0, 0, 0.8) , transforma("translate", [0, dur], ["-60 520", "1100 330"], dur))
                 + copos(6, 100, 0.85, 190, 6, 110),
                 vineta=0.62, foco=(512, 760), t_foto=3.0)


def _alas(uid, x, y, s, dur):
    """Alas de moho negro: plumas-zarcillo que se despliegan y laten."""
    out = ""
    for lado in (-1, 1):
        ala = ""
        for i, (a, largo, w) in enumerate(((-74, 470, 92), (-48, 520, 104), (-22, 500, 108), (4, 440, 100), (30, 350, 90), (56, 250, 76))):
            rad = math.radians(a)
            px, py = math.cos(rad) * largo * lado, math.sin(rad) * largo
            nx, ny = -math.sin(rad) * w * lado, math.cos(rad) * w
            d = (f"M 0 0 Q {f(px * 0.5 - nx * 0.7)} {f(py * 0.5 - ny * 0.7)} {f(px)} {f(py)} "
                 f"Q {f(px * 0.62 + nx * 0.8)} {f(py * 0.62 + ny * 0.8)} {f(px * 0.55 + nx * 0.25)} {f(py * 0.55 + ny * 0.25)} "
                 f"Q {f(px * 0.3 + nx)} {f(py * 0.3 + ny)} 0 60 Z")
            ala += p_(d, "#100b18" if i % 2 else "#1b1230", 8)
            ala += p_(f"M 0 10 Q {f(px * 0.45)} {f(py * 0.45)} {f(px * 0.86)} {f(py * 0.86)}", "none", 7, "#5a3a86")
        abre = (f'<animateTransform attributeName="transform" type="scale" dur="0.9s" fill="freeze" calcMode="spline" '
                f'keyTimes="0;1" keySplines="{LLEGA}" values="0.3;1"/>')
        late = ciclo("rotate", ["0", f"{-lado * 4}", "0"], 2.0)
        out += f'<g><g>{late}<g>{abre}{ala}</g></g></g>'
    return en(x, y, out, s)


def S007():
    """Contrapicado: Madre Miranda despliega las alas sobre los cuatro señores."""
    uid, dur = "S007", DUR["S007"]
    fondo = cielo(uid, H, [(0, "#1a0a2e"), (0.55, "#63285a"), (1, "#c0585a")])
    fondo += atm.brillo(uid, 512, 520, 420, 420, "#ffd0b0", 0.6) + circ(512, 520, 250, "#f4ddc8", op=0.9)
    fondo += castillo_lejos(140, 1190, 0.9) + cuervo(180, 420, 0.8, 0.1) + cuervo(880, 520, 0.95, 0.4)
    medio = suelo_nieve(uid, 1200, "#7a6c9a", "#2a2244") + cruz(80, 1300, 0.9, -9) + cruz(950, 1280, 1.0, 8)
    base = POSES["de_pie"].con(brazo_a=((20, 8), (12, 14)), brazo_b=((20, 8), (12, 14)), cabeza_baja=6)
    abre = base.con(brazo_a=((58, 20), (78, 40)), brazo_b=((58, 20), (78, 40)), mano_a="abierta",
                    mano_b="abierta", cabeza_baja=12)
    miranda = Actor(MIRANDA, base, Vista(giro=0, picado=-10), borde="#ffb08a", luz=1, parpadeos=(),
                    claves=[(0.2, {}), (1.1, {"pose": abre}), (2.4, {}), (3.2, {"pose": abre.con(cabeza_ladeo=9)})])
    enc = Encuadre(512, 1125, 0.93)
    ligero(miranda, 3)
    sube = transforma("translate", [0, 0.9], ["0 110", "0 0"], dur, LLEGA)
    alas = g(_alas(uid, 512, 650, 0.96, dur), sube)
    senores = ""
    for i, (x, p) in enumerate(((140, Personaje("m1", pelo=("bob", "#111111"), accesorios=("sombrero_ancho",))),
                                (300, Personaje("m2", pelo=("melena", "#111111"), corpulencia=0.8)),
                                (725, Personaje("m3", pelo=("calvo", "#111111"), corpulencia=1.5)),
                                (890, Personaje("m4", pelo=("melena", "#111111"), accesorios=("gorra",), corpulencia=1.2)))):
        pose = POSES["de_rodillas"].con(cabeza_baja=26, torso=14)
        senores += plana(fijo(p, pose, x, 1300 + 24 * (i in (1, 2)), 0.44, f"{uid}m{i}", 30 if x < 512 else -30),
                         "#0f0a1e", f"{uid}m{i}")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(alas, None), (miranda, enc, sube), (senores, None)],
                 atmosfera=atm.polvo(7, 40, "#ffb0c0", 300, 1250, 0.8) + copos(8, 40, 0.6, 130),
                 rotulos=[rotulo("MADRE MIRANDA", 300, 76, t=0.9, caja="#8a3fb0")],
                 vineta=0.66, foco=(512, 620), t_foto=2.2)


SILUETA = ("M 0 -108 C 46 -108 66 -76 58 -44 C 54 -28 44 -18 32 -12 C 76 0 92 44 82 78 C 66 122 24 118 0 112 "
           "C -24 118 -66 122 -82 78 C -92 44 -76 0 -32 -12 C -44 -18 -54 -28 -58 -44 C -66 -76 -46 -108 0 -108 Z")


def _frasco(uid, x, y, i, t, dur):
    """Frasco de cristal con un cuarto de la silueta de luz de Rose."""
    silueta = ("M 0 -108 C 46 -108 66 -76 58 -44 C 54 -28 44 -18 32 -12 C 76 0 92 44 82 78 C 66 122 24 118 0 112 "
               "C -24 118 -66 122 -82 78 C -92 44 -76 0 -32 -12 C -44 -18 -54 -28 -58 -44 C -66 -76 -46 -108 0 -108 Z")
    qx, qy = ((-1, -1), (1, -1), (-1, 1), (1, 1))[i]
    cid = f"{uid}q{i}"
    trozo = (f'<clipPath id="{cid}"><rect x="{0 if qx > 0 else -100}" y="{0 if qy > 0 else -120}" width="100" height="120"/></clipPath>'
             f'<path d="{SILUETA}" fill="none" stroke="#bfe4ff" stroke-width="5" stroke-dasharray="12 10"/>'
             f'<g clip-path="url(#{cid})">{p_(SILUETA, "#ffe58a", 8, "#ffffff")}</g>')
    out = (atm.brillo(uid + f"f{i}", 0, 0, 220, 240, "#ffd66a", 0.65)
           + p_("M -90 -130 Q -118 -100 -118 -60 V 130 Q -118 168 -80 168 H 80 Q 118 168 118 130 V -60 Q 118 -100 90 -130 Z",
                "#3a4a78", 9, op=0.92)
           + g(trozo, ciclo("translate", ["0 0", "0 -12", "0 0"], 2.0, i * 0.5))
           + p_("M -94 -96 Q -102 -60 -100 100", "none", 14, "#dff4ff", op=0.55)
           + r(-100, -172, 200, 46, "#c9a24a", 9, rx=12) + r(-62, -198, 124, 30, "#8a6a28", 8, rx=8))
    return brota(en(x, y, out), t, x, y + 160, 0.55, 0.4, 90)


def S008():
    """Detalle: cuatro frascos, cada uno con un trozo de la silueta de Rose."""
    uid, dur = "S008", DUR["S008"]
    fondo = cielo(uid, H, [(0, "#0a0a20"), (0.55, "#24204a"), (1, "#0c0a18")])
    fondo += atm.brillo(uid, 512, 680, 560, 620, "#4a5ab0", 0.55)
    for x in (130, 894):
        fondo += p_(f"M {x - 90} 1000 V 340 Q {x} 200 {x + 90} 340 V 1000", "none", 24, "#171434")
    medio = ""
    for y in (590, 1010):
        medio += r(90, y + 156, 844, 42, "#6a6488", 9, rx=10) + r(130, y + 198, 764, 26, "#3f3a5c", 7)
    pos = ((300, 560), (724, 560), (300, 980), (724, 980))
    frascos = "".join(_frasco(uid, x, y, i, 0.05 + i * 0.5, dur) for i, (x, y) in enumerate(pos))
    hilos = aparece(p_("M 300 560 L 724 980 M 724 560 L 300 980", "none", 8, "#ffe9a0", op=0.6), 2.4, 0.6)
    union = brota(atm.brillo(uid + "u", 512, 775, 190, 200, "#fff6c8", 0.95)
                  + en(512, 778, p_(SILUETA, "#ffe58a", 9, "#ffffff"), 0.82), 2.4, 512, 778, 0.8, 0.3, 0)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(hilos + frascos + union, None)],
                 atmosfera=atm.polvo(8, 46, "#ffe9a0", 300, 1250, 0.9),
                 vineta=0.7, foco=(512, 740), t_foto=3.4)


def S009():
    """Ethan, de espaldas en primer término, ante Lady Dimitrescu en el gran salón."""
    uid, dur = "S009", DUR["S009"]
    fondo, medio = salon_castillo(uid, 900)
    medio += arana(uid + "1", 190, 420, 0.82, 0.0) + arana(uid + "2", 860, 350, 0.66, 1.1)
    base = POSES["de_pie"].con(brazo_a=((12, 8), (6, 30)), brazo_b=((24, 20), (20, 70)), cabeza_baja=14,
                               mano_b="abierta")
    agacha = base.con(torso=15, cabeza_baja=20, cabeza_ladeo=-9, brazo_b=((46, 46), (18, 86)))
    dama = Actor(DIMITRESCU, base, Vista(giro=-16, picado=-6), "desprecio", (-0.7, 0.6), borde="#ffc25a", luz=1,
                 parpadeos=(1.2,), claves=[(0.3, {}), (1.6, {"pose": agacha})])
    enc_d = Encuadre(630, 1275, 1.16)
    ligero(dama)
    viene = transforma("translate", [0, dur], ["26 -10", "-34 8"], dur, "0.3 0.1 0.6 0.9")
    corre = POSES["correr"]
    ethan = Actor(ETHAN, POSES["decidido"].con(cabeza_baja=-14, mano_b="puno"), Vista(giro=166),
                  parpadeos=(), borde="#ffc25a", luz=1, claves=[
                      (0.35, {"pose": POSES["decidido"].con(cabeza_baja=-18, ladeo=-5)}),
                      (1.8, {"pose": POSES["decidido"].con(cabeza_baja=-10, ladeo=4)})])
    ligero(ethan)
    enc_e = encuadrar("sobre_hombro", ethan.esqueleto(), x=235, ajuste=0.9, dy=210)
    retro = transforma("translate", [0, 0.5, dur], ["-60 30", "0 0", "-26 14"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(dama, enc_d, viene), (ethan, enc_e, retro)],
                 atmosfera=atm.polvo(9, 34, "#ffd27a", 250, 1200, 0.8),
                 vineta=0.66, foco=(620, 520), t_foto=2.3)


def _engranaje(x, y, rad, dientes, color, periodo, sentido=1):
    pts = []
    for i in range(dientes * 4):
        a = math.tau * i / (dientes * 4)
        k = rad if i % 4 < 2 else rad * 0.8
        pts.append(f"{f(math.cos(a) * k)} {f(math.sin(a) * k)}")
    d = "M " + " L ".join(pts) + " Z"
    giro = (f'<animateTransform attributeName="transform" type="rotate" dur="{f(periodo)}s" repeatCount="indefinite" '
            f'values="0;{360 * sentido}"/>')
    return en(x, y, f'<g>{giro}{p_(d, color, 8)}{circ(0, 0, rad * 0.45, oscuro(color, 0.3), 7)}'
                    f'{p_(f"M {-rad * 0.4} 0 H {rad * 0.4} M 0 {-rad * 0.4} V {rad * 0.4}", "none", 12)}</g>')


def _muneca(x, y, s, pelo, vestido, ladeo, fase):
    out = (p_("M -30 40 L -66 170 L 66 170 L 30 40 Z", vestido, 8)
           + p_("M -28 60 L -76 100 M 28 60 L 76 100", "none", 18, "#e9ddd0")
           + p_("M -24 170 v 44 M 24 170 v 44", "none", 18, "#e9ddd0")
           + elipse(0, -18, 66, 64, "#f1e4d8", 8)
           + p_("M -72 -16 Q -78 -96 0 -96 Q 78 -96 72 -16 Q 40 -62 0 -62 Q -40 -62 -72 -16 Z", pelo, 7))
    for lado in (-1, 1):
        out += circ(lado * 24, -14, 15, "#14101c") + circ(lado * 24 - 5, -19, 4, "#ffffff")
        out += elipse(lado * 40, 12, 11, 7, "#e2818a", op=0.8)
    out += p_("M -12 24 Q 0 16 12 24", "none", 6) + p_("M 20 -64 L 8 -40 L 18 -30", "none", 4)
    cabeza = ciclo("rotate", ["0 0 40", f"{ladeo} 0 40", f"{ladeo} 0 40", "0 0 40"], 2.4, fase)
    return en(x, y, g(out, cabeza), s)


def S010():
    """Pantalla partida: la casa de muñecas arriba y la fábrica oxidada abajo."""
    uid, dur = "S010", DUR["S010"]
    corte = 790
    arriba = cielo(uid + "a", corte, [(0, "#1c1430"), (1, "#5a3a58")])
    casa = (p_("M 150 450 L 512 230 L 874 450 Z", "#6a2f45", 10) + r(185, 450, 654, 300, "#e8cfae", 10)
            + p_("M 512 450 V 750 M 185 600 H 839", borde=10)
            + "".join(r(x, y, 70, 90, "#3a2a52", 7) for x in (250, 706) for y in (480,))
            + r(230, 690, 130, 46, "#8a5a7a", 7, rx=10) + r(680, 660, 110, 76, "#7a5a38", 7)
            + circ(512, 330, 40, "#ffd87a", 8) + atm.brillo(uid + "ojo", 512, 330, 90, 90, "#ffd87a", 0.6))
    arriba += casa + _muneca(350, 600, 0.86, "#b9552e", "#4a8a8a", 24, 0.0) + _muneca(674, 600, 0.86, "#2a1c28", "#b8485e", -28, 1.2)
    abajo = cielo(uid + "b", H, [(0, "#2a1206"), (0.6, "#8a3a14"), (1, "#1c0c08")])
    for x, w, h in ((100, 120, 420), (260, 90, 340), (800, 130, 450)):
        abajo += r(x, 1400 - h, w, h, "#4a2a22", 9) + r(x - 12, 1400 - h - 34, w + 24, 40, "#6a3a26", 8)
        abajo += atm.humo(uid + f"h{x}", x + w / 2, 1400 - h - 50, "#8a7a78", 5, 170, 2.6, 0.9)
    abajo += (r(120, 1190, 780, 400, "#5a2e20", 10)
              + p_("M 120 1190 L 250 1100 V 1190 L 390 1100 V 1190 L 530 1100 V 1190 Z", "#6e3a24", 9)
              + "".join(r(x, 1250, 90, 70, "#ffb03a", 7) for x in (170, 300, 700, 810))
              + _engranaje(520, 1080, 190, 12, "#a8582a", 6) + _engranaje(760, 960, 110, 9, "#8a8a92", 3.4, -1)
              + _engranaje(270, 990, 96, 8, "#c07a30", 3.0, -1))
    rnd = random.Random(6)
    for i in range(24):
        x, y = rnd.uniform(420, 620), rnd.uniform(1180, 1230)
        dx, dy, p = rnd.uniform(-240, 240), rnd.uniform(-160, 120), rnd.uniform(0.5, 1.0)
        abajo += (f'<circle r="6" fill="#ffd45a"><animate attributeName="cx" dur="{f(p)}s" begin="{f(-rnd.random())}s" '
                  f'repeatCount="indefinite" values="{f(x)};{f(x + dx)}"/><animate attributeName="cy" dur="{f(p)}s" '
                  f'begin="{f(-rnd.random())}s" repeatCount="indefinite" values="{f(y)};{f(y + dy)}"/></circle>')
    cid_a, cid_b = f"{uid}ca", f"{uid}cb"
    paneles = (f'<clipPath id="{cid_a}"><rect x="-140" y="-200" width="1300" height="{corte + 200}"/></clipPath>'
               f'<clipPath id="{cid_b}"><rect x="-140" y="{corte}" width="1300" height="900"/></clipPath>')
    sup = g(f'<g clip-path="url(#{cid_a})">{arriba}</g>',
            transforma("translate", [0, 0.55], ["-1100 0", "0 0"], dur, LLEGA))
    inf = g(f'<g clip-path="url(#{cid_b})">{abajo}</g>',
            transforma("translate", [0, 0.9, 1.5], ["1100 0", "1100 0", "0 0"], dur, LLEGA))
    raya = p_(f"M -140 {corte} H 1160", "none", 30) + p_(f"M -140 {corte} H 1160", "none", 12, "#f0c23b")
    base = r(X0, -200, X1 - X0, H + 300, "#120c1c")
    return Plano(uid, dur, esc.Capas(base, paneles + sup + inf + raya, ""),
                 vineta=0.55, camara=0, t_foto=2.6)


def _mano_abierta(piel, manga):
    """Antebrazo y mano izquierda, palma a la vista, sobre fondo de detalle."""
    out = detalle.brazo((70, 1700), (360, 1150), piel, manga)
    for base, medio, punta, r0 in (((300, 940), (270, 800), (258, 690), 46), ((390, 910), (385, 740), (388, 615), 48),
                                   ((475, 920), (495, 765), (520, 655), 46), ((545, 965), (592, 850), (640, 772), 40)):
        out += detalle.dedo([base, medio, punta], (r0, r0 - 6, r0 - 14), piel)
    out += detalle.dedo([(490, 1080), (615, 1040), (700, 945)], (60, 48, 36), piel)
    out += detalle.palma((370, 1140), 100, (430, 960), 150, piel)
    return out


def _vendaje(pathd_extra=""):
    venda = p_("M 250 960 Q 420 870 588 990 L 520 1150 Q 380 1210 262 1130 Z", "#f4f0e6", 10)
    for d in ("M 262 1010 Q 420 940 566 1040", "M 256 1070 Q 410 1010 545 1095", "M 300 930 Q 420 1010 500 1160"):
        venda += p_(d, "none", 8, "#b3a992")
    return venda + pathd_extra


def S011():
    """Un tajo de luz cruza la muñeca (todo blanco) y la mano reaparece, cosida y vendada."""
    uid, dur = "S011", DUR["S011"]
    fondo = cielo(uid, H, [(0, "#1a0f14"), (0.6, "#5a2a1c"), (1, "#1a0c08")])
    fondo += atm.brillo(uid, 512, 800, 600, 640, "#ffb060", 0.4)
    fondo += "".join(p_(f"M {X0} {y} H {X1}", "none", 8, "#2a140e") for y in range(260, 1500, 190))
    mano = _mano_abierta(ETHAN.piel, ETHAN.color)
    venda = aparece(_vendaje(), 0.62, 0.1)
    # puntadas y aguja que cose la venda
    puntadas = ""
    for i in range(6):
        x, y = 290 + i * 50, 1085 + (i % 2) * 6
        puntadas += aparece(p_(f"M {x - 16} {y - 26} L {x + 16} {y + 22} M {x + 16} {y - 26} L {x - 16} {y + 22}",
                               "none", 10, "#8a2a3a"), 0.95 + i * 0.22, 0.1)
    aguja = (p_("M 0 0 L 120 -150", "none", 24) + p_("M 0 0 L 120 -150", "none", 12, "#dfe6f4")
             + elipse(106, -132, 7, 12, TINTA)
             + p_("M 108 -134 C 300 -260 330 40 620 -80", "none", 7, "#8a2a3a"))
    cose = transforma("translate", [0, 0.9, 1.12, 1.34, 1.56, 1.78, 2.0, 2.22, 2.5],
                      ["700 1000", "290 1085", "350 1010", "390 1090", "450 1010", "490 1085", "550 1010",
                       "560 1085", "700 990"], dur, SUAVE)
    cosido = aparece(g(aguja, cose), 0.9, 0.1)
    tajo = (f'<g opacity="0"><animate attributeName="opacity" begin="0.15s" dur="0.45s" keyTimes="0;0.1;0.7;1" values="0;1;1;0"/>'
            + p_("M 20 920 Q 480 1010 1010 1180 Q 500 1070 20 920 Z", "#ffffff", 18, "#ffffff")
            + atm.brillo(uid + "t", 420, 1040, 520, 130, "#ffffff", 0.95) + "</g>")
    sacude = transforma("translate", [0, 0.2, 0.45, 0.6, 0.75], ["0 90", "0 0", "34 -20", "-20 10", "0 0"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(g(mano + venda + puntadas, sacude), None)],
                 delante=tajo + cosido, atmosfera=destello(0.28, "#ffffff", 1.0, 0.5),
                 vineta=0.66, foco=(450, 900), t_foto=2.05)


def S012():
    """Sentado en una caja de la fábrica, abre y cierra la mano vendada sin entenderlo."""
    uid, dur = "S012", DUR["S012"]
    fondo = cielo(uid, H, [(0, "#14101c"), (1, "#4a3030")])
    for x in (-40, 250, 760, 1010):
        fondo += r(x, -100, 70, 1300, "#2c2026", 8)
    fondo += (_engranaje(900, 420, 170, 12, "#5a3424", 14) + _engranaje(90, 640, 130, 10, "#4a2c20", 11, -1)
              + atm.brillo(uid, 620, 300, 340, 620, "#ffd9a0", 0.4)
              + p_("M 560 -100 L 700 -100 L 930 1200 L 360 1200 Z", "#ffe2b0", 0, op=0.1))
    medio = r(X0, 1180, X1 - X0, 500, "#261a1c", 8)
    caja = r(290, 1120, 450, 330, "#8a5a32", 11, rx=10) + p_("M 290 1190 H 740 M 300 1440 L 730 1130", "none", 14, "#5a3820")
    sent = POSES["sentado"].con(brazo_a=((16, 30), (-20, 104)), brazo_b=((14, 20), (-30, 56)), mano_a="abierta",
                                torso=10, cabeza_baja=22, cabeza_giro=-14, pierna_a=((22, 72), (6, -4)),
                                pierna_b=((22, 72), (6, -4)))
    alza = sent.con(brazo_a=((30, 38), (-14, 132)), cabeza_baja=14, cabeza_ladeo=-8)
    ethan = Actor(ETHAN_OJOS, sent, Vista(giro=10), "miedo", (-0.5, 0.5), borde="#ffd9a0", luz=1, parpadeos=(1.5,),
                  claves=[(0.2, {}), (1.1, {"pose": alza}), (2.2, {}), (2.9, {"pose": sent.con(cabeza_giro=4, cabeza_baja=10),
                                                                              "mirada": (0, 0)})])
    enc = encuadrar("medio", ethan.esqueleto(), x=510, ajuste=0.92, dy=110)
    hx, hy = enc.punto(rig.Esqueleto(ETHAN, alza, Vista(giro=10)).marca("mano_a"))
    vena = aparece(rama_moho(hx + 24, hy + 34, 1.1, 90, 13, 5, 1.3, 1.0, hijas=2)
                   + rama_moho(hx - 20, hy + 40, 2.1, 70, 10, 8, 1.6, 1.0, hijas=1), 1.3)
    return Plano(uid, dur, esc.Capas(fondo, medio + caja, ""), actores=[(ethan, enc, mueve(0, 0.5, "0 40", "0 0", dur))],
                 delante=vena, atmosfera=atm.polvo(12, 40, "#ffd9a0", 250, 1250, 0.8),
                 vineta=0.74, foco=(470, 700), t_foto=2.6)


def S013():
    """Picado: la verdad de la granja; Ethan cae sobre las tablas y todo se apaga."""
    uid, dur = "S013", DUR["S013"]
    fondo = cielo(uid, H, [(0, "#1a2418"), (1, "#38402a")])
    medio = ""
    for i, x in enumerate(range(-700, 1800, 190)):
        xa = 512 + (x - 512) * 0.55
        medio += p_(f"M {f(xa)} 200 L {f(xa + 104)} 200 L {x + 190} {H + 60} L {x} {H + 60} Z",
                    "#57482e" if i % 2 else "#4c3f29", 6)
    medio += r(X0, -200, X1 - X0, 480, "#1c2618", 8) + r(130, 30, 180, 250, "#c9d88a", 9) + p_("M 220 30 V 280 M 130 150 H 310", borde=9)
    medio += p_("M 130 280 L 310 280 L 700 1400 L 300 1400 Z", "#e8f0a8", 0, op=0.13)
    medio += mancha(120, 1150, 150, 31) + mancha(910, 520, 130, 32) + mancha(870, 1300, 110, 33) + mancha(520, 270, 80, 34)
    # silueta de quien lo derriba, de pie al fondo
    atacante = Personaje("jefe", pelo=("melena", "#111111"), corpulencia=1.4)
    sombra = plana(fijo(atacante, POSES["decidido"].con(cabeza_baja=14), 760, 620, 0.66, uid + "atq", -20), "#0a0e08", uid + "atq")
    ojos = circ(728, 196, 8, "#ffb02a") + circ(766, 196, 8, "#ffb02a")
    caido = POSES["de_pie"].con(brazo_a=((70, 8), (108, 12)), brazo_b=((40, 4), (24, 20)), mano_a="abierta",
                                mano_b="abierta", pierna_a=((16, 0), (4, 0)), pierna_b=((9, 6), (22, -14)),
                                cabeza_ladeo=16, cabeza_baja=6)
    cuerpo = fijo(ETHAN, caido, 0, 0, 1.02, uid + "eth", 6)
    cae = (f'<g transform="translate(225 1190)"><g>'
           f'<animateTransform attributeName="transform" type="rotate" dur="{f(dur)}s" fill="freeze" calcMode="spline" '
           f'keyTimes="0;{0.9 / dur:.3f};1" keySplines="{ARRANCA};{SUAVE}" values="8;66;66"/>'
           f'<g>{transforma("translate", [0, 0.9], ["120 -90", "0 0"], dur, ARRANCA)}{cuerpo}</g></g></g>')
    apaga = (f'<rect width="{W}" height="{H}" fill="#050805" opacity="0"><animate attributeName="opacity" begin="{f(dur - 1.7)}s" '
             f'dur="1.6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="0;0.4"/></rect>')
    moho = ""
    for i, (x, y, a) in enumerate(((120, 1150, -0.2), (870, 1300, 3.7), (910, 520, 2.5))):
        moho += rama_moho(x, y, a, 420, 36, 50 + i, 1.4 + i * 0.3, 2.2)
    polvo_golpe = aparece(atm.humo(uid + "g", 520, 1160, "#c9bd98", 6, 140, 1.6, 1.3), 0.85, 0.1)
    return Plano(uid, dur, esc.Capas(fondo, medio + brota(sombra + ojos, 1.2, 760, 620, 1.0, 0.85, 30), ""),
                 actores=[(cae, None)], delante=polvo_golpe + moho,
                 atmosfera=apaga + atm.polvo(13, 30, "#e8f0a8", 300, 1200, 0.7) + destello(0.9, "#ffe8c0", 0.55, 0.3),
                 rotulos=[rotulo("LA GRANJA", 370, 82, t=0.3, x=500, caja="#7a8a3a")],
                 vineta=0.7, foco=(500, 850), t_foto=2.9)


def S014():
    """Detalle: la mano inerte en las tablas, el moho la cubre y el pulso vuelve."""
    uid, dur = "S014", DUR["S014"]
    fondo = "".join(r(x, -100, 188, H + 200, "#3c3222" if i % 2 else "#443826", 7)
                    for i, x in enumerate(range(-140, 1200, 188)))
    fondo += atm.brillo(uid, 520, 900, 560, 520, "#7a9a4a", 0.35)
    revive = 2.3
    mano = _mano_abierta("#b9b2a8", ETHAN.color)
    mano_viva = aparece(_mano_abierta(ETHAN.piel, ETHAN.color), revive, 0.6)
    crispa = transforma("rotate", [0, revive, revive + 0.15, revive + 0.3, revive + 0.45, revive + 0.6],
                        ["0 360 1200", "0 360 1200", "-6 360 1200", "4 360 1200", "-4 360 1200", "0 360 1200"], dur)
    moho = ""
    for i, (x, y, a, largo) in enumerate(((-20, 1420, -0.75, 640), (1040, 1250, 3.55, 620), (1040, 700, 2.75, 560),
                                          (-20, 800, 0.35, 420), (700, 1500, -1.9, 520))):
        moho += rama_moho(x, y, a, largo, 46, 60 + i, 0.05 + i * 0.22, 2.0)
    moho = mancha(20, 1400, 160, 61) + mancha(1010, 1240, 150, 62) + moho
    # monitor de pulso: línea plana y, al llegar el moho, latidos
    plano_ = "M 110 470 H 500"
    latido = "M 500 470 h 46 l 24 -110 l 34 190 l 26 -80 h 60 l 24 -110 l 34 190 l 26 -80 h 100"
    pulso = r(90, 320, 844, 270, "#0c1410", 10, rx=24, op=0.9)
    for d, col, t0, t1 in ((plano_, "#ff5a5a", 0.05, revive - 0.2), (latido, "#8aff6a", revive, dur - 0.3)):
        for w, op in ((28, 0.25), (11, 1)):
            pulso += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" opacity="{op}" stroke-linecap="round" '
                      f'stroke-linejoin="round" pathLength="1" stroke-dasharray="1 2" stroke-dashoffset="1">'
                      f'<animate attributeName="stroke-dashoffset" begin="{f(t0)}s" dur="{f(t1 - t0)}s" fill="freeze" '
                      f'values="1;0"/></path>')
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(g(mano + mano_viva, crispa), None)],
                 delante=moho + pulso, atmosfera=destello(revive, "#aaff8a", 0.45, 0.5),
                 vineta=0.72, foco=(450, 900), t_foto=3.6)


def S015():
    """La revelación: el moho negro le sube por la piel mientras él cree seguir siendo humano."""
    uid, dur = "S015", DUR["S015"]
    fondo, medio = cueva(uid, 900)
    base = POSES["de_pie"].con(brazo_a=((16, 24), (-6, 100)), brazo_b=((16, 24), (-6, 100)), mano_a="abierta",
                               mano_b="abierta", cabeza_baja=18)
    alza = base.con(cabeza_baja=-2, cabeza_ladeo=-4, brazo_a=((24, 30), (-4, 118)), brazo_b=((24, 30), (-4, 118)))
    ethan = Actor(ETHAN_OJOS, base, Vista(giro=0), "miedo", (0, 0.6), borde="#b07aff", luz=1, parpadeos=(0.5,),
                  claves=[(0.4, {}), (1.6, {"pose": base.con(cabeza_baja=22, cabeza_giro=-12)}),
                          (2.9, {}), (3.6, {"pose": alza, "mirada": (0, 0)})])
    enc = encuadrar("medio", ethan.esqueleto(), x=512, ajuste=0.96, dy=100)
    ligero(ethan, 2)
    esq = ethan.esqueleto()
    cx, cy = enc.punto(esq.marca("cabeza"))
    px, py = enc.punto(esq.marca("cintura"))
    k = enc.s
    moho = ""
    # sube desde el pecho al cuello, la cara y los brazos
    for i, (x, y, a, largo, w, t) in enumerate((
            (px - 40, py, -1.75, 300, 30, 0.1), (px + 50, py, -1.35, 290, 30, 0.35),
            (cx - 20, cy + 190 * k, -1.9, 150 * k, 17, 0.9), (cx + 30, cy + 180 * k, -1.2, 160 * k, 17, 1.2),
            (cx - 100 * k, cy + 40 * k, -0.5, 110 * k, 14, 1.9), (cx + 100 * k, cy + 30 * k, -2.6, 110 * k, 14, 2.2),
            (px - 90, py - 120, -2.5, 190, 22, 1.5), (px + 90, py - 120, -0.65, 190, 22, 1.7))):
        moho += rama_moho(x, y, a, largo, w, 70 + i, t, 1.3, luz="#8a52c0")
    # copia del mismo actor teñida de moho, destapada de abajo arriba
    cuerpo = f'<g id="{uid}cu">{Plano(uid, dur)._actor(0, ethan, enc)}</g>'
    negro = plana(f'<use href="#{uid}cu"/>', "#130c20", uid + "n")
    aura = atm.brillo(uid + "au", px, py + 130, 330, 430, "#a878e0", 0.7)
    onda = f"M -200 0 " + " ".join(f"q 45 {-50 if i % 2 else 50} 90 0" for i in range(16)) + " V 1400 H -200 Z"
    sube = transforma("translate", [0, 0.3, 2.6, dur], [f"0 {H}", f"0 {H}", f"0 {f(py - 90)}", f"0 {f(py - 190)}"], dur, SUAVE)
    moho = (f'<clipPath id="{uid}onda"><path d="{onda}">{sube}</path></clipPath>'
            f'<g clip-path="url(#{uid}onda)">{negro}</g>') + moho
    for i, (dx, dy, rad, t) in enumerate(((-62, 66, 24, 1.6), (74, 30, 17, 2.1), (20, 118, 26, 1.3), (-20, 190, 36, 1.0))):
        moho += brota(mancha(cx + dx * k, cy + dy * k, rad * k, 90 + i, "#170f26"), t, cx + dx * k, cy + dy * k, 1.2, 0.2, 0)
    motas = ""
    rnd = random.Random(15)
    for i in range(34):
        x, y = px + rnd.uniform(-220, 220), rnd.uniform(cy, py + 200)
        p = rnd.uniform(2.0, 3.5)
        motas += (f'<circle r="{f(rnd.uniform(5, 13))}" cx="{f(x)}" fill="#120c1c"><animate attributeName="cy" dur="{f(p)}s" '
                  f'begin="{f(-rnd.random() * p)}s" repeatCount="indefinite" values="{f(y)};{f(y - 380)}"/>'
                  f'<animate attributeName="opacity" dur="{f(p)}s" begin="{f(-rnd.random() * p)}s" repeatCount="indefinite" '
                  f'values="0;1;0"/></circle>')
    return Plano(uid, dur, esc.Capas(fondo, medio + aparece(aura, 0.8, 1.2), ""), actores=[(cuerpo, None)], delante=moho,
                 atmosfera=aparece(motas, 1.0, 0.8), vineta=0.7, foco=(512, 620), t_foto=4.0)


def S016():
    """Primer plano de la máscara de Miranda sobre el resplandor de Rose."""
    uid, dur = "S016", DUR["S016"]
    fondo, medio = cueva(uid, 900)
    base = POSES["de_pie"].con(brazo_a=((20, 20), (-30, 90)), brazo_b=((20, 20), (-30, 90)), mano_a="abierta",
                               mano_b="abierta", cabeza_baja=6, cabeza_ladeo=-4)
    miranda = Actor(MIRANDA, base, Vista(giro=-12), borde="#ffd66a", luz=-1, parpadeos=(),
                    claves=[(0.3, {}), (1.5, {"pose": base.con(cabeza_baja=16, cabeza_ladeo=10, cabeza_giro=-8)}),
                            (3.2, {"pose": base.con(cabeza_baja=18, cabeza_ladeo=6)})])
    enc = encuadrar("primer", miranda.esqueleto(), x=545, ajuste=0.72, dy=90)
    nina = brota(g(bebe(uid, 390, 1010, 1.25, dormida=True, brilla=True, manta="#f6e2b0"), vaiven(0, 14, 2.2)),
                 0.05, 390, 1010, 0.9, 0.6, 80)
    garras = ""
    for lado in (-1, 1):
        x = 390 + lado * 230
        mano = (p_(f"M {x + lado * 260} 1500 Q {x + lado * 80} 1300 {x} 1130", "none", 96)
                + p_(f"M {x + lado * 260} 1500 Q {x + lado * 80} 1300 {x} 1130", "none", 80, "#221b2e"))
        for i in range(4):
            d = (f"M {x} {1130} Q {x - lado * (40 + i * 26)} {1180 - i * 62} {x - lado * (108 + i * 8)} {1130 - i * 46}")
            mano += p_(d, "none", 40) + p_(d, "none", 26, MIRANDA.piel)
            mano += circ(x - lado * (108 + i * 8), 1130 - i * 46, 9, "#141019")
        garras += g(mano, transforma("translate", [0, 1.8], [f"{lado * 150} 110", "0 0"], dur, SUAVE))
    return Plano(uid, dur, esc.Capas(fondo, medio + _alas(uid, 545, 800, 1.0, dur), ""), actores=[(miranda, enc)],
                 delante=nina + garras, atmosfera=atm.polvo(16, 50, "#ffe29a", 500, 1300, 1.0),
                 vineta=0.66, foco=(450, 800), t_foto=2.6)


def S017():
    """Ethan aprieta a Rose contra el pecho; detrás, Miranda se deshace en plumas."""
    uid, dur = "S017", DUR["S017"]
    fondo, medio = aldea(uid, 900)
    rota = fijo(MIRANDA, POSES["manos_arriba"].con(torso=-14, cabeza_baja=-14, cabeza_ladeo=14), 690, 1010, 0.82,
                uid + "mir", -14)
    cae = (f'<g>{transforma("translate", [0, 0.4, dur], ["0 0", "0 0", "70 -50"], dur)}<g>'
           f'<animate attributeName="opacity" begin="0.5s" dur="2.4s" fill="freeze" values="1;0.12"/>{rota}</g></g>')
    plumas = ""
    rnd = random.Random(17)
    for i in range(46):
        x, y = rnd.uniform(580, 800), rnd.uniform(440, 940)
        dx, dy = rnd.uniform(-60, 340), rnd.uniform(-420, -60)
        t0 = rnd.uniform(0.3, 1.8)
        pluma = p_("M -30 0 Q 0 -18 30 0 Q 0 8 -30 0 Z", "#140f20", 3)
        giro = (f'<animateTransform attributeName="transform" type="rotate" dur="{f(rnd.uniform(0.8, 1.6))}s" '
                f'repeatCount="indefinite" values="0;360"/>')
        plumas += aparece(g(en(x, y, f'<g>{giro}{pluma}</g>', rnd.uniform(0.7, 1.5)),
                            transforma("translate", [0, t0, dur], ["0 0", "0 0", f"{f(dx)} {f(dy)}"], dur, LLEGA)),
                          t0, 0.2)
    rayo = aparece(atm.brillo(uid + "r", 690, 640, 360, 420, "#ffe9b0", 0.9), 0.35, 0.3)
    coge = POSES["de_pie"].con(brazo_a=((20, 36), (-56, 80)), brazo_b=((16, 30), (-40, 84)), mano_a="abierta",
                               mano_b="abierta", cabeza_baja=16, cabeza_ladeo=10)
    ethan = Actor(ETHAN, coge, Vista(giro=20), borde="#ffe9b0", luz=1, parpadeos=(),
                  claves=[(0.5, {}), (1.6, {"pose": coge.con(cabeza_baja=22, cabeza_ladeo=16, torso=8)})])
    enc = encuadrar("americano", ethan.esqueleto(), x=345, ajuste=0.93, dy=170)
    bx, by = enc.punto(ethan.esqueleto().marca("pecho"))
    nina = g(bebe(uid, bx + 40, by + 34, 0.82, brilla=True, giro=-22), vaiven(0, 4, 2.6))
    return Plano(uid, dur, esc.Capas(fondo, medio + rayo + cae, ""), detras=plumas,
                 actores=[(ethan, enc, mueve(0, 0.55, "-90 30", "0 0", dur)), (g(nina, mueve(0, 0.55, "-90 30", "0 0", dur)), None)],
                 atmosfera=copos(17, 60, 0.8, 170) + destello(0.35, "#fff6d0", 0.8, 0.5),
                 vineta=0.62, foco=(450, 700), t_foto=1.9)


def S018():
    """Gran general: solo y de espaldas, camina hacia la masa de moho con el detonador."""
    uid, dur = "S018", DUR["S018"]
    fondo, medio = aldea(uid, 930)
    masa = atm.brillo(uid + "ma", 600, 640, 480, 460, "#d8304a", 0.55)
    masa += p_("M 390 960 C 450 800 500 760 500 620 C 420 600 380 480 450 420 C 470 300 640 270 690 370 C 800 370 830 500 750 580 "
               "C 700 640 730 800 860 960 Z", "#0d0914", 10)
    for i, (a, x, y, largo) in enumerate(((-2.7, 500, 520, 340), (-1.9, 560, 370, 270), (-1.1, 660, 370, 300),
                                          (-0.4, 740, 500, 320), (2.9, 480, 800, 280), (0.3, 750, 800, 280))):
        masa += rama_moho(x, y, a, largo, 62, 80 + i, 0.02 + i * 0.1, 1.2)
    ojo = circ(595, 470, 34, "#ff5a3a", 8) + atm.brillo(uid + "oj", 595, 470, 130, 130, "#ff5a3a", 0.8)
    masa += g(ojo, ciclo("translate", ["0 0", "0 8", "0 0"], 1.4))
    camion = (r(-90, -70, 130, 70, "#3a4232", 7) + r(40, -54, 62, 54, "#4a5440", 7)
              + circ(-52, 4, 22, "#14121c", 6) + circ(70, 4, 22, "#14121c", 6)
              + p_("M -90 -40 L -230 -70 L -230 10 Z", "#fff0b0", 0, op=0.35) + circ(-90, -28, 11, "#fff0b0"))
    huye = g(en(230, 1020, camion, 0.9), transforma("translate", [0, dur], ["40 0", "-90 6"], dur, "0.3 0.1 0.6 0.9"))
    anda = POSES["caminar"].con(brazo_b=((20, 8), (22, 14)), mano_b="puno")
    otra = anda.con(pierna_a=anda.pierna_b, pierna_b=anda.pierna_a, brazo_a=((8, -18), (6, 8)))
    ethan = Actor(ETHAN, anda, Vista(giro=184), parpadeos=(), borde="#ff5a5a", luz=1,
                  claves=[(0.55, {"pose": otra}), (1.1, {"pose": anda}), (1.65, {"pose": otra}), (2.2, {"pose": anda}),
                          (2.8, {"pose": otra})])
    ligero(ethan, 1)
    enc = Encuadre(400, 1300, 0.6)
    avanza = transforma("translate", [0, dur], ["0 30", "55 -70"], dur, "0.3 0.1 0.6 0.9")
    mx, my = enc.punto(ethan.esqueleto().marca("mano_b"))
    led = (r(mx - 17, my - 10, 34, 56, "#8a8a92", 6, rx=8)
           + f'<circle cx="{f(mx)}" cy="{f(my + 4)}" r="10" fill="#ff2a2a"><animate attributeName="opacity" dur="0.5s" '
             f'repeatCount="indefinite" values="1;0.2;1"/></circle>' + atm.brillo(uid + "led", mx, my + 4, 66, 66, "#ff3a3a", 0.8))
    huellas = "".join(elipse(330 + 38 * (i % 2) + i * 4, 1500 - i * 44, 24, 10, "#6a76b0", op=0.8) for i in range(5))
    return Plano(uid, dur, esc.Capas(fondo + masa, medio + huye + huellas, ""),
                 actores=[(ethan, enc, avanza), (g(led, avanza), None)],
                 atmosfera=copos(18, 80, 0.8, 220, 6, 160) + atm.niebla(uid, 18, 1010, "#c05060", 0.35, 4),
                 vineta=0.66, foco=(560, 700), t_foto=1.8)


def S019():
    """El estallido al amanecer; Mia, con la bebé en brazos, lo mira desde lejos."""
    uid, dur = "S019", DUR["S019"]
    fondo, _ = aldea(uid, 940, amanecer=True)
    cx, cy = 440, 760
    rayos = ""
    for i in range(16):
        a, a2 = math.tau * i / 16, math.tau * (i + 0.42) / 16
        rayos += p_(f"M {cx} {cy} L {f(cx + math.cos(a) * 1300)} {f(cy + math.sin(a) * 1300)} "
                    f"L {f(cx + math.cos(a2) * 1300)} {f(cy + math.sin(a2) * 1300)} Z", "#fff2b8")
    estalla = (f'<g transform="translate({cx} {cy})"><g><animateTransform attributeName="transform" type="scale" begin="0.1s" '
               f'dur="1s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0.05;1"/>'
               f'<g><animateTransform attributeName="transform" type="rotate" dur="30s" repeatCount="indefinite" values="0;360"/>'
               f'<g transform="translate({-cx} {-cy})" opacity="0.55">{rayos}</g></g>'
               + atm.brillo(uid + "bo", 0, 0, 430, 430, "#ffffff", 1.0) + circ(0, 0, 150, "#fffdf0")
               + "</g></g>")
    anillo = (f'<circle cx="{cx}" cy="{cy}" r="10" fill="none" stroke="#ffffff" stroke-width="22">'
              f'<animate attributeName="r" begin="0.2s" dur="1.6s" fill="freeze" values="10;900"/>'
              f'<animate attributeName="opacity" begin="0.2s" dur="1.6s" fill="freeze" values="1;0"/></circle>')
    casas = plana(casita(90, 1000, 0.8) + casita(280, 990, 0.56) + casita(640, 985, 0.6) + casita(900, 1010, 0.85)
                  + cruz(180, 1010, 0.45, -8) + cruz(530, 1000, 0.4, 7), "#2a1c38", uid + "cs")
    colina = p_(f"M {X0} 990 Q 300 940 560 1000 Q 820 1050 {X1} 980 L {X1} {H + 90} L {X0} {H + 90} Z", "#3a2a4e", 8)
    trozos = ""
    rnd = random.Random(19)
    for i in range(26):
        a = rnd.uniform(-math.pi, 0)
        d = rnd.uniform(280, 620)
        x1, y1 = cx + math.cos(a) * d, cy + math.sin(a) * d
        trozos += (f'<circle r="{f(rnd.uniform(6, 16))}" fill="#1a1024"><animate attributeName="cx" begin="0.2s" dur="3s" fill="freeze" '
                   f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="{cx};{f(x1)}"/><animate attributeName="cy" '
                   f'begin="0.2s" dur="3s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="{cy};{f(y1)}"/></circle>')
    abraza = POSES["de_pie"].con(brazo_a=((20, 34), (-50, 78)), brazo_b=((18, 30), (-34, 82)), mano_a="abierta",
                                 mano_b="abierta", cabeza_giro=-30, cabeza_baja=-4)
    mia = Actor(MIA, abraza, Vista(giro=-32), "tristeza", (-0.6, 0), borde="#ffe9b0", luz=-1, parpadeos=(2.0,),
                claves=[(0.5, {}), (1.4, {"pose": abraza.con(cabeza_giro=2, cabeza_baja=16, cabeza_ladeo=-10)})])
    enc = Encuadre(715, 1500, 1.04)
    ligero(mia, 3)
    hx, hy = enc.punto(mia.esqueleto().marca("pecho"))
    nina = g(bebe(uid, hx - 16, hy + 40, 0.66, dormida=True, giro=-24), vaiven(0, 4, 2.6))
    return Plano(uid, dur, esc.Capas(fondo + estalla + anillo, casas + colina + trozos, ""),
                 actores=[(mia, enc), (nina, None)],
                 atmosfera=destello(0.1, "#ffffff", 0.95, 0.6) + atm.polvo(19, 60, "#fff2b8", 300, 1300, 1.0),
                 vineta=0.45, foco=(cx, cy), t_foto=1.9)


def _retrato_ethan(uid):
    """Lo que se ve dentro de la foto: la cara de Ethan, por primera y única vez."""
    fondo = (r(-300, -400, 600, 800, "#8ac0e8") + atm.brillo(uid + "fs", -150, -230, 190, 190, "#fff2b8", 1.0)
             + p_("M -300 90 Q -100 20 60 90 Q 180 40 300 80 V 400 H -300 Z", "#7aa86a", 6))
    coge = POSES["de_pie"].con(brazo_a=((20, 36), (-56, 80)), brazo_b=((16, 30), (-40, 84)), mano_a="abierta",
                               mano_b="abierta", cabeza_ladeo=6)
    padre = fijo(ETHAN_FOTO, coge, 0, 510, 1.05, uid + "pa", 0, "feliz", (0, 0))
    nina = bebe(uid + "f", 26, 76, 0.6, giro=-16)
    return fondo + padre + nina


SERENA = replace(cara.EXPRESIONES["determinacion"], ceja_int=-3, ceja_ext=-4, parpado=0.14, parpado_ang=0,
                 comisura_a=-6, comisura_b=-8, ceno=0)


def S020():
    """Rose adolescente da la vuelta a la foto y por fin se ve la cara de su padre."""
    uid, dur = "S020", DUR["S020"]
    fondo, medio = aldea(uid, 900, amanecer=True)
    fondo += atm.brillo(uid + "sol", 190, 520, 420, 420, "#fff2c0", 0.8)
    # los brazos del rig van a la espalda: los que sujetan la foto se dibujan con ella
    base = POSES["de_pie"].con(brazo_a=((4, -70), (2, -76)), brazo_b=((4, -70), (2, -76)), cabeza_baja=20)
    alza = base.con(cabeza_baja=2, cabeza_ladeo=-5)
    rose = Actor(ROSE, base, Vista(giro=10), "tristeza", (0, 0.8), borde="#ffd48a", luz=-1, parpadeos=(0.4, 3.6),
                 claves=[(0.4, {}), (1.3, {"pose": alza, "expresion": SERENA, "mirada": (0, 0)})])
    enc = encuadrar("primer", rose.esqueleto(), x=512, ajuste=0.6, dy=-30)
    cara_foto = foto_marco(0, 0, 600, 700, en(0, -60, _retrato_ethan(uid)), uid, "PAPÁ")
    dorso = (r(-286, -332, 600, 700, TINTA, rx=14, op=0.5) + r(-300, -350, 600, 700, "#e6dcc4", 8, rx=14)
             + "".join(p_(f"M -190 {y} H 190", "none", 7, "#b9ab8c") for y in (-90, 0, 90)))
    # la foto se da la vuelta: primero el dorso y luego, por fin, la cara
    t0, medio_giro = 1.6, 0.28
    voltea = transforma("scale", [0, t0, t0 + medio_giro, t0 + 2 * medio_giro],
                        ["1 1", "1 1", "0.03 1", "1 1"], dur, SUAVE)
    cambia = (f'<set attributeName="opacity" to="{{}}" begin="{f(t0 + medio_giro)}s" fill="freeze"/>')
    foto = (f'<g>{voltea}<g opacity="1">{cambia.format(0)}{dorso}</g>'
            f'<g opacity="0">{cambia.format(1)}{cara_foto}</g></g>')
    mangas, manos = "", ""
    for lado in (-1, 1):
        brazo = f"M {lado * 190} -270 Q {lado * 470} 40 {lado * 318} 200"
        mangas += p_(brazo, "none", 118) + p_(brazo, "none", 98, ROSE.color)
        manos += (elipse(lado * 306, 178, 56, 70, ROSE.piel, 11)
                  + "".join(p_(f"M {lado * 310} {y} L {lado * 252} {y + 12}", "none", w, col)
                            for y in (132, 208) for w, col in ((48, TINTA), (28, ROSE.piel))))
    viaje = (f'<g>{transforma("translate", [0, 0.5, 1.4], ["505 1010", "505 1000", "505 930"], dur, SUAVE)}'
             f'<g transform="scale(0.72)">{mangas}{foto}{manos}</g></g>')
    entra = transforma("translate", [0, 0.5], ["0 60", "0 0"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(rose, enc, entra), (viaje, None)],
                 atmosfera=atm.polvo(20, 46, "#fff2b8", 300, 1300, 1.0) + destello(t0 + medio_giro, "#fff6d8", 0.35, 0.6),
                 vineta=0.55, foco=(512, 660), t_foto=3.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

def _lamina(cuerpo, sombras):
    suelos = "".join(f'<ellipse cx="{x}" cy="1310" rx="{rx}" ry="30" fill="#05040f" opacity="0.18"/>' for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef0f4"/>{suelos}{cuerpo}</svg>')


def hoja_personaje(nombre):
    pie = POSES["de_pie"]
    uid = "hoja" + nombre
    if nombre == "ethan":
        return _lamina(fijo(ETHAN, pie, 512, 1300, 1.4, uid, 8), ((512, 250),))
    if nombre == "mia":
        return _lamina(fijo(MIA, pie, 512, 1300, 1.4, uid, 8, "feliz"), ((512, 230),))
    if nombre == "rose":
        cuerpo = (fijo(ROSE, pie, 370, 1300, 1.32, uid, 10, SERENA)
                  + bebe(uid, 780, 1140, 1.15))
        return _lamina(cuerpo, ((370, 200), (780, 130)))
    if nombre == "miranda":
        cuerpo = en(512, 690, _alas(uid, 0, 0, 0.82, 1).replace('values="0.3;1"', 'values="1;1"'))
        return _lamina(cuerpo + fijo(MIRANDA, pie, 512, 1300, 1.25, uid, 0), ((512, 260),))
    if nombre == "dimitrescu":
        return _lamina(fijo(DIMITRESCU, pie, 512, 1320, 1.38, uid, 8, "desprecio"), ((512, 260),))
    pose = POSES["brazos_cruzados"]
    return _lamina(fijo(CHRIS, pose, 512, 1300, 1.38, uid, 8, "determinacion"), ((512, 260),))


HOJAS = ("ethan", "mia", "rose", "miranda", "dimitrescu", "chris")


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
            print(k, "ok", len(svg.read_bytes()) // 1024, "KB", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(hoja_personaje(k), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 2)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=400)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
