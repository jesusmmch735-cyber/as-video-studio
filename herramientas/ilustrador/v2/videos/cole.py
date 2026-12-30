"""
«inFamous: la historia de Cole MacGrath»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/cole.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/cole.py S003 trish hoja # algo suelto

Salida: data/ilustraciones/infamous_la_historia_de_cole/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Empire City en cuarentena: gris azulado, con el azul eléctrico de Cole y el rojo
de Kessler. Fan-art en el estilo propio del canal.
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

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, suave, escribir,  # noqa: E402
                     transforma, anima, ciclo, union, LLEGA, SUAVE, ARRANCA)
from v2.camara import Encuadre  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "infamous_la_historia_de_cole"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-07" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, X1 = esc.X0, esc.X1

AZUL = "#2aa8ff"
CIAN = "#8fe6ff"
ROJO = "#ff2f3e"
ROJO_O = "#a3121f"
AMARILLO = "#f2c230"
ORO = "#f0c23b"
NOCHE = "#141a2c"
BLANCO = "#f4f8ff"


# ================================================================ reparto

COLE = Personaje("cole", piel="#dba57e", pelo=("rapado", "#3a2a22"), ojos="#4a78a8", superior="cole",
                 color="#3d4a63", interior=AMARILLO, pantalon="#3b4050", zapatos="#2a231f",
                 mandibula="cuadrada", corpulencia=1.02, barba="sombra", accesorios=("mochila",))
COLE_DOLOR = COLE.con(accesorios=())
KESSLER = Personaje("kessler", piel="#d6b29a", pelo=("rapado", "#a9a9b2"), ojos=ROJO, superior="gabardina",
                    color="#22202b", interior="#4a1c24", pantalon="#1c1b24", zapatos="#100e14",
                    mandibula="cuadrada", corpulencia=1.12, barba="completa",
                    accesorios=("arrugas", "ojos_rojos"))
TRISH = Personaje("trish", piel="#f3cbae", pelo=("melena", "#efc85a"), ojos="#3f7a5a", superior="enfermera",
                  color="#9fd3d6", pantalon="#8cc2c8", zapatos="#f0f0f4", mandibula="fina",
                  corpulencia=0.86, accesorios=("pestanas", "cofia"))
ZEKE = Personaje("zeke", piel="#e8b493", pelo=("engominado", "#1d1512"), ojos="#3a2a1a", superior="hawaiana",
                 color="#d9483c", interior="#f4e9c8", pantalon="#8a7a58", zapatos="#4a2e1c",
                 mandibula="redonda", corpulencia=1.34, barba="sombra", accesorios=("gafas_sol",))
MEDICO = Personaje("medico", piel="#d9a882", pelo=("corto", "#2a1d18"), superior="bata", color="#f2f4f8",
                   interior="#3f8f86", pantalon="#3f6a72", zapatos="#232028", corpulencia=0.96)
CIVIL = Personaje("civil", piel="#b97f58", pelo=("melena", "#2c1a12"), superior="abrigo", color="#8a6a58",
                  interior="#d8cfc0", pantalon="#3c3a4c", mandibula="fina", corpulencia=0.9,
                  accesorios=("pestanas",))
NINA = Personaje("nina", piel="#d8a27c", pelo=("puntas", "#3a2416"), superior="camiseta", color="#c25a4a",
                 pantalon="#44506a", mandibula="redonda", corpulencia=0.9)
BANDA = Personaje("banda", piel="#8a6a58", pelo=("calvo", "#4a4038"), superior="sudadera", color="#4a3f35",
                  interior="#7a2a24", pantalon="#2e2a2c", zapatos="#171418", corpulencia=1.08,
                  accesorios=("panuelo",))

LLORA = replace(cara.EXPRESIONES["tristeza"], parpado=0.4, apretados=1, dientes=0.6, boca_abajo=8,
                boca_ancho=30, ceno=0.5)
CERRADOS = replace(cara.EXPRESIONES["tristeza"], parpado=0.92, lagrima=0, boca_abajo=4, boca_arriba=-2)
GRITO = replace(cara.EXPRESIONES["furia"], boca_abajo=40, boca_arriba=-18, boca_ancho=40, apretados=0)
SONRISA_FRIA = replace(cara.EXPRESIONES["desprecio"], ceja_int=16, ceja_ext=-10, comisura_b=-15, ceno=0.6)


# ---------------------------------------------------------------- rasgos que la librería no trae

_accesorios_base = cara._accesorios
_torso_base = rig._torso
_brazo_base = rig._brazo


def _accesorios(p, psi, o):
    ac = p.accesorios
    s = math.sin(psi)
    ver = 1 if math.cos(psi) > -0.1 else 0
    extra = []
    if "arrugas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 30 * k
            extra.append(N("path", d=f"M {f(xo)} -10 l {f(lado * 13 * k)} -6 M {f(x - 18 * k)} 24 "
                                     f"q {f(18 * k)} 8 {f(36 * k)} 0", fill="none", stroke=oscuro(p.piel, 0.38),
                           stroke_width=o * 0.6, stroke_linecap="round", opacity=vis * 0.85))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 25 * k
            extra.append(N("path", d=f"M {f(xo - lado * 3)} -16 l {f(lado * 11)} -7", fill="none", stroke=TINTA,
                           stroke_width=o * 0.8, stroke_linecap="round", opacity=vis))
    if "ojos_rojos" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            late = ('<animate attributeName="opacity" dur="0.5s" repeatCount="indefinite" '
                    'calcMode="discrete" values="0.45;0.2;0.55;0.3"/>') if vis else ""
            extra.append(N("ellipse", cx=x, cy=-6, rx=34 * k, ry=28, fill=ROJO, opacity=0.4 * vis, extra=late))
            a = x + lado * 24 * k
            zig = [f"M {f(a)} -8 l {f(lado * 16)} -14 l {f(-lado * 4)} 14 l {f(lado * 24)} -10",
                   f"M {f(a)} -8 l {f(lado * 20)} -2 l {f(-lado * 8)} -16 l {f(lado * 26)} -6",
                   f"M {f(a)} -8 l {f(lado * 12)} 14 l {f(lado * 8)} -20 l {f(lado * 20)} 8"]
            chispa = (f'<animate attributeName="d" dur="0.36s" repeatCount="indefinite" calcMode="discrete" '
                      f'values="{";".join(zig)}"/>')
            extra.append(N("path", d=zig[0], fill="none", stroke=ROJO, stroke_width=o * 1.2,
                           stroke_linecap="round", stroke_linejoin="round", opacity=vis, extra=chispa))
    if "cofia" in ac:
        x = 34 * s
        extra.append(N("path", d=f"M {f(x - 58)} -96 L {f(x - 44)} -148 Q {f(x)} -162 {f(x + 44)} -148 "
                                 f"L {f(x + 58)} -96 Q {f(x)} -116 {f(x - 58)} -96 Z", fill="#f8fafc",
                       stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(x - 6)} -146 h 12 v 10 h 10 v 12 h -10 v 10 h -12 v -10 h -10 v -12 h 10 Z",
                       fill=ROJO, opacity=ver))
    if "panuelo" in ac:
        x = 46 * s
        extra.append(N("path", d=f"M {f(x - 92)} 24 Q {f(x)} 8 {f(x + 92)} 24 L {f(x + 50)} 96 Q {f(x)} 140 "
                                 f"{f(x - 50)} 96 Z", fill="#8c2a26", stroke=TINTA, stroke_width=o * 1.2,
                       stroke_linejoin="round", opacity=ver))
    return G(_accesorios_base(p, psi, o), *extra)


def _poli(esq, pts, fill, o, z=52, op=1, borde=0.8):
    anc = esq.p.corpulencia
    q = [esq.xy(esq._torso((x * anc, y, z))) for x, y in pts]
    return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=fill,
             stroke=TINTA, stroke_width=o * borde, stroke_linejoin="round", opacity=op)


def _torso(esq, uid, o, luz):
    p = esq.p
    sup = p.superior
    visto = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
    if sup == "cole":
        # chaqueta abierta sobre la camiseta amarilla, con la correa y la bolsa de mensajero
        base = _torso_base(replace_esq(esq, superior="camiseta", color=p.interior), uid, o, luz)
        d = rig._silueta_torso(esq)
        cid = f"{uid}cj"
        solapas = []
        for s in (-1, 1):
            solapas.append(rig._forma(esq, [(200, s * 0.55), (196, s * 1.6), (-24, s * 1.6), (-24, s * 0.62),
                                            (80, s * 0.45), (150, s * 0.4)], p.color, o))
            solapas.append(rig._trazo(esq, [(196, s * 0.62), (156, s * 0.5), (120, s * 0.66)],
                                      claro(p.color, 0.28), o * 1.2))
        if visto:
            chaqueta = G(N("clipPath", [N("path", d=d)], id=cid), G(*solapas, clip_path=f"url(#{cid})"))
        else:
            chaqueta = G(N("path", d=d, fill=p.color, stroke=TINTA, stroke_width=1.6 * o),
                         rig._trazo(esq, [(190, math.pi), (80, math.pi), (-20, math.pi)], oscuro(p.color, 0.3), o))
        capas = [base, chaqueta]
        if "mochila" in p.accesorios:
            correa = [(196, -0.85), (130, -0.25), (70, 0.35), (8, 1.05)] if visto else \
                     [(196, math.pi - 0.85), (130, math.pi - 0.2), (70, math.pi + 0.4), (8, math.pi + 1.0)]
            capas.append(rig._trazo(esq, correa, TINTA, 30))
            capas.append(rig._trazo(esq, correa, "#8a7350", 20))
            bx = 66 if visto else -40
            z = 56 if visto else -62
            capas.append(_poli(esq, [(bx - 26, 46), (bx + 50, 52), (bx + 54, -26), (bx - 22, -34)], "#7a6440", o, z, 1, 1.3))
            capas.append(_poli(esq, [(bx - 26, 46), (bx + 50, 52), (bx + 40, 14), (bx - 16, 10)], "#94794c", o, z + 4, 1, 1))
        return G(*capas)
    if sup == "gabardina":
        base = _torso_base(replace_esq(esq, superior="abrigo"), uid, o, luz)
        cuello = [rig._forma(esq, [(214, s * 0.5), (206, s * 1.2), (160, s * 0.92), (150, s * 0.45)],
                             claro(p.color, 0.1), o) for s in (-1, 1)]
        ca, cb = (esq.proy(esq.piernas3[n][0]) for n in "ab")
        ra, rb = (esq.proy(esq.piernas3[n][1]) for n in "ab")
        anc = p.corpulencia
        faldon = []
        for lado, c, rod in ((-1, ca, ra), (1, cb, rb)):
            faldon.append(N("path", d=(f"M {f(c[0] - lado * 30)} {f(c[1] - 24)} L {f(c[0] + lado * 36 * anc)} {f(c[1] - 24)} "
                                       f"L {f(rod[0] + lado * 62 * anc)} {f(rod[1] + 66)} L {f(rod[0] - lado * 4)} {f(rod[1] + 52)} Z"),
                            fill=p.color, stroke=TINTA, stroke_width=1.6 * o, stroke_linejoin="round"))
        cinto = rig._trazo(esq, [(8, -1.6), (2, 0), (8, 1.6)], "#3a3644", 18)
        return G(*faldon, base, *cuello, cinto)
    if sup == "enfermera":
        base = _torso_base(replace_esq(esq, superior="camiseta"), uid, o, luz)
        escote = rig._trazo(esq, [(194, -0.6), (150, 0), (194, 0.6)], "#f8fafc", o * 2)
        cruz = []
        if visto:
            cruz = [rig._forma(esq, [(142, 0.3), (142, 0.56), (128, 0.56), (128, 0.72), (108, 0.72), (108, 0.56),
                                     (94, 0.56), (94, 0.3), (108, 0.3), (108, 0.14), (128, 0.14), (128, 0.3)],
                               "#e0313c", o * 0.7)]
        return G(base, escote, *cruz)
    if sup == "hawaiana":
        base = _torso_base(replace_esq(esq, superior="camisa"), uid, o, luz)
        flores = []
        for h, lat, c in ((160, -0.8, "#f4e9c8"), (118, 0.7, "#f2c230"), (72, -0.55, "#3fae8c"), (40, 0.8, "#f4e9c8"),
                          (10, -0.9, "#f2c230"), (150, 0.95, "#3fae8c"), (20, 0.25, "#f4e9c8"), (110, -1.1, "#f2c230")):
            q, v = rig._punto_torso(esq, h, lat, 1.03)
            flores += [N("circle", cx=q[0] + 12 * math.cos(a), cy=q[1] + 12 * math.sin(a), r=9, fill=c, opacity=v)
                       for a in (i * math.tau / 5 for i in range(5))]
            flores.append(N("circle", cx=q[0], cy=q[1], r=6, fill="#7a2a1c", opacity=v))
        return G(base, *flores)
    if sup == "bata":
        base = _torso_base(replace_esq(esq, superior="abrigo"), uid, o, luz)
        return G(base, rig._trazo(esq, [(196, -0.6), (140, -0.3), (100, 0.1), (116, 0.55)], "#3a4256", o * 1.5))
    return _torso_base(esq, uid, o, luz)


def replace_esq(esq, **cambios):
    """El mismo esqueleto vistiendo otra prenda, para reutilizar el torso de la librería."""
    otro = rig.Esqueleto(esq.p, esq.pose, esq.vista)
    otro.p = esq.p.con(**cambios)
    return otro


def _brazo(esq, n, o, luz):
    if esq.p.superior in ("hawaiana", "enfermera"):
        return _brazo_base(replace_esq(esq, superior="camiseta"), n, o, luz)
    return _brazo_base(esq, n, o, luz)


cara._accesorios = _accesorios
rig._torso = _torso
rig._brazo = _brazo

# menos muestras por gesto: así cada SVG se queda holgado de peso
_fotogramas_base = Actor.fotogramas_clave
Actor.fotogramas_clave = lambda self, pasos=2: _fotogramas_base(self, pasos)


def aligerar(svg):
    """Un decimal basta en las coordenadas; los tiempos y las escalas (< 10) no se tocan."""
    return re.sub(r"(\d{2,}\.\d)\d+", r"\1", svg)


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def escala_en(x, y, contenido, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{transforma("scale", tiempos, valores, dur, curvas)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{contenido}</g></g></g>')


def mueve(contenido, tiempos, valores, dur, curvas=LLEGA):
    return g(contenido, transforma("translate", tiempos, valores, dur, curvas))


def vaiven(contenido, dx=5, dy=7, periodo=2.0, fase=0.0):
    return g(contenido, ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0"], periodo, fase))


def opaco(contenido, tiempos, valores, dur, curvas=SUAVE):
    return f'<g opacity="{valores[0]}">{anima("opacity", tiempos, valores, dur, curvas)}{contenido}</g>'


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.75, dur=0.4):
    return (f'<rect x="-100" y="-100" width="{W + 200}" height="{H + 200}" fill="{color}" opacity="0">'
            f'<animate attributeName="opacity" begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" '
            f'values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, ancho=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    a = f' textLength="{ancho}" lengthAdjust="spacingAndGlyphs"' if ancho else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" '
            f'font-size="{tam}" fill="{color}"{b}{a}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def forma(d, fill, borde=8, op=1, extra=""):
    return p_(d, fill, borde, TINTA, op, extra)


def cartel(x, y, w, h, t, tam, fondo="#2b2f45", color="#f4f2ea", borde=9):
    return r(x - w / 2, y - h / 2, w, h, fondo, borde, 10) + texto(x, y + tam * 0.36, t, tam, color)


def capas(fondo, medio="", frente=""):
    return esc.Capas(fondo, medio, frente)


def esqueleto(actor, i=-1):
    return actor.esqueleto(actor.estados()[i][1])


def poner(actor, x, y, s, ref="cabeza"):
    """Encuadre que deja la marca `ref` del actor (pose final) en (x, y)."""
    mx, my = actor.esqueleto().marca(ref)
    return Encuadre(x - mx * s, y - my * s, s)


def punto(actor, enc, marca, i=-1):
    return enc.punto(esqueleto(actor, i).marca(marca))


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1, respira=False):
    """Personaje sin gesto (figurantes, fotos y retratos), con los pies en (x, y)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    return en(x, y, escribir([rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)]), s)


def actor_svg(uid, i, actor, enc, dur):
    """El actor ya escrito, para poder fundirlo o desplazarlo entero."""
    return Plano(uid, dur)._actor(i, actor, enc)


# ================================================================ efectos


# ================================================================ escenarios comunes

def cielo(uid, c1, c2, c3, hz):
    return (grad(uid, [(0, c1), (0.55, c2), (1, c3)]) + r(X0, -200, X1 - X0, hz + 220, f"url(#{uid})")
            + r(X0, hz + 18, X1 - X0, H + 200 - hz, c3))


def estrellas(semilla, n=40, hasta=700):
    rnd = random.Random(semilla)
    return "".join(circ(rnd.uniform(0, W), rnd.uniform(0, hasta), rnd.uniform(1, 2.6), "#fff6dc",
                        0, round(rnd.uniform(.4, .9), 2)) for _ in range(n))


# ================================================================ efectos propios

def rayo(x0, y0, x1, y1, semilla, color=AZUL, ancho=14, desvio=38, n=7, periodo=0.34):
    """Rayo quebrado entre dos puntos, que cambia de forma a saltos."""
    rnd = random.Random(semilla)
    dx, dy = x1 - x0, y1 - y0
    largo = math.hypot(dx, dy) or 1
    nx, ny = -dy / largo, dx / largo
    ds = []
    for _ in range(4):
        d = f"M {f(x0)} {f(y0)} "
        for i in range(1, n):
            k = rnd.uniform(-desvio, desvio) + (desvio * 0.5 if i % 2 else -desvio * 0.5)
            d += f"L {f(x0 + dx * i / n + nx * k)} {f(y0 + dy * i / n + ny * k)} "
        d += f"L {f(x1)} {f(y1)}"
        ds.append(d)
    anim = (f'<animate attributeName="d" dur="{f(periodo)}s" repeatCount="indefinite" calcMode="discrete" '
            f'values="{";".join(ds)}"/>')
    luz = claro(color, 0.35)
    return (p_(ds[0], borde=ancho * 2.4, color=color, op=0.28, extra=anim) + p_(ds[0], borde=ancho, color=color, extra=anim)
            + p_(ds[0], borde=ancho * 0.55, color=luz, extra=anim) + p_(ds[0], borde=ancho * 0.22, color="#ffffff", extra=anim))


def electrico(uid, x, y, rad, semilla, color=AZUL, n=6, halo=0.75, grueso=1.0):
    """Chisporroteo alrededor de (x, y): rayos cortos y un halo que late."""
    rnd = random.Random(semilla)
    out = atm.brillo(uid + f"e{semilla}", x, y, rad * 1.7, rad * 1.7, color, halo)
    for k in range(n):
        a = math.tau * (k + rnd.random() * 0.5) / n
        out += rayo(x + rad * .15 * math.cos(a), y + rad * .15 * math.sin(a),
                    x + rad * 1.2 * math.cos(a), y + rad * 1.2 * math.sin(a), semilla * 31 + k,
                    color, 8 * grueso, rad * 0.22, 5, 0.26 + 0.05 * (k % 3))
    return out


def electrico_mano(uid, actor, enc, marca, semilla, dur, tiempos=None, rad=70, color=AZUL, n=6):
    x, y = punto(actor, enc, marca)
    c = electrico(uid, x, y, rad, semilla, color, n)
    if tiempos:
        x0, y0 = punto(actor, enc, marca, 0)
        c = mueve(c, [0] + list(tiempos), [f"{f(x0 - x)} {f(y0 - y)}"] * 2 + ["0 0"], dur, SUAVE)
    return c


def parpadea(svg, periodo=0.7, valores="1;0.35;1;0.8;1", fase=0.0):
    return (f'<g><animate attributeName="opacity" dur="{f(periodo)}s" begin="{f(-fase)}s" repeatCount="indefinite" '
            f'calcMode="discrete" values="{valores}"/>{svg}</g>')


def tiembla(svg, desde, hasta, dur, fuerza=14, semilla=5):
    """Sacudida de cámara entre dos instantes."""
    rnd = random.Random(semilla)
    ts, vs = [0.0, desde], ["0 0", "0 0"]
    n = 10
    for i in range(1, n):
        k = 1 - i / n
        ts.append(desde + (hasta - desde) * i / n)
        vs.append(f"{f(rnd.uniform(-1, 1) * fuerza * k)} {f(rnd.uniform(-1, 1) * fuerza * k)}")
    ts.append(hasta)
    vs.append("0 0")
    return mueve(svg, ts, vs, dur, SUAVE)


def onda(x, y, r0, r1, t, d, color=CIAN, ancho=30, achata=1.0):
    """Anillo que se expande y se apaga (onda de choque)."""
    comun = f'begin="{f(t)}s" dur="{f(d)}s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}"'
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{r0}" ry="{f(r0 * achata)}" fill="none" stroke="{color}" '
            f'stroke-width="{ancho}" opacity="0"><set attributeName="opacity" to="1" begin="{f(t)}s"/>'
            f'<animate attributeName="rx" {comun} values="{r0};{r1}"/>'
            f'<animate attributeName="ry" {comun} values="{f(r0 * achata)};{f(r1 * achata)}"/>'
            f'<animate attributeName="stroke-width" {comun} values="{ancho};4"/>'
            f'<animate attributeName="opacity" begin="{f(t + d * 0.6)}s" dur="{f(d * 0.4)}s" fill="freeze" values="1;0"/></ellipse>')


def ceniza(semilla, n=60, color="#c3cad8", op=0.55):
    return atm.polvo(semilla, n, color, 200, 1350, op)


# ================================================================ escenarios propios

def ruinas(y_base, semilla, hmin, hmax, color, luz="#ffd27a", densidad=0.1, ancho=(90, 170), borde=0,
           x0=X0, x1=X1):
    """Edificios partidos: la coronación a dentelladas y alguna ventana con fuego."""
    rnd = random.Random(semilla)
    out, x = "", x0
    while x < x1:
        w, h = rnd.randint(*ancho), rnd.randint(hmin, hmax)
        y = y_base - h
        c = mezcla(color, "#000000", rnd.uniform(0, 0.14))
        d = f"M {x} {y_base + 6} V {y + rnd.randint(0, 40)} "
        for i in range(1, 5):
            d += f"L {x + w * i / 5:.0f} {y + rnd.randint(-30, 70)} "
        d += f"L {x + w} {y + rnd.randint(0, 40)} V {y_base + 6} Z"
        out += p_(d, c, borde, TINTA)
        for wy in range(int(y) + 90, int(y_base) - 24, 46):
            for wx in range(x + 16, x + w - 26, 34):
                azar = rnd.random()
                if azar < densidad:
                    out += r(wx, wy, 14, 22, luz, op=round(rnd.uniform(.55, .95), 2))
                elif azar < 0.45:
                    out += r(wx, wy, 14, 22, "#0d1020", op=0.55)
        x += w + rnd.randint(-10, 14)
    return out


def cables(semilla, puntos, comba=90, chispa=True, uid="c"):
    """Cables colgando entre edificios; alguno suelta chispas."""
    rnd = random.Random(semilla)
    out = ""
    for i, (a, b) in enumerate(zip(puntos, puntos[1:])):
        cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + comba + rnd.uniform(-20, 40)
        out += p_(f"M {a[0]} {a[1]} Q {cx} {cy} {b[0]} {b[1]}", borde=7, color="#0b0d18")
        if i % 2 == 0:
            mx, my = (a[0] + 2 * cx + b[0]) / 4, (a[1] + 2 * cy + b[1]) / 4
            out += p_(f"M {f(mx)} {f(my)} q 14 46 -6 92", borde=6, color="#0b0d18")
            if chispa:
                out += parpadea(electrico(f"{uid}k{i}", mx - 6, my + 94, 26, semilla + i, AZUL, 4, 0.7, 0.55),
                                0.9, "1;0;1;1;0;0;1", i * 0.21)
    return out


def coche_volcado(x, y, s=1.0, color="#5a6478", giro=0):
    d = forma("M -190 -10 Q -186 -66 -130 -72 L -92 -72 L -60 -20 L 70 -20 L 110 -72 L 140 -72 Q 196 -66 190 -10 Z",
              oscuro(color, 0.2), 8)
    d = forma("M -196 -74 Q -200 -128 -150 -130 L 150 -130 Q 202 -124 196 -74 Z", color, 8) + \
        forma("M -96 -74 L -62 -14 Q 0 -2 72 -14 L 112 -74 Z", oscuro(color, 0.3), 8) + \
        forma("M -74 -66 L -52 -24 L -6 -22 L -6 -66 Z", "#1a2238", 5) + forma("M 12 -66 L 12 -22 L 62 -24 L 92 -66 Z", "#1a2238", 5)
    for cx in (-126, 126):
        d += circ(cx, -138, 42, "#14131c", 8) + circ(cx, -138, 17, "#8b93a8", 5)
    d += p_("M -180 -96 H 180", borde=6, color=oscuro(color, 0.35))
    return en(x, y, d, s, giro)


def valla(y, semilla=2, x0=X0, x1=X1, s=1.0):
    """Barrera militar de hormigón con alambre de espino."""
    out = ""
    x = x0
    while x < x1:
        out += forma(f"M {x} {y} L {x + 22 * s} {y - 96 * s} H {x + 178 * s} L {x + 200 * s} {y} Z", "#7b8296", 7)
        out += forma(f"M {x + 40 * s} {y - 74 * s} h {32 * s} l {-30 * s} {54 * s} h {-32 * s} Z", AMARILLO, 0, 0.9)
        out += forma(f"M {x + 108 * s} {y - 74 * s} h {32 * s} l {-30 * s} {54 * s} h {-32 * s} Z", AMARILLO, 0, 0.9)
        out += p_(f"M {x + 100 * s} {y - 96 * s} V {y - 200 * s}", borde=9 * s, color="#2a2e3e")
        x += 206 * s
    for k in (130, 182):
        d = ""
        xx = x0
        while xx < x1:
            d += f"M {f(xx)} {f(y - k * s)} q {f(24 * s)} {f(-34 * s)} {f(48 * s)} 0 q {f(-22 * s)} {f(30 * s)} {f(-10 * s)} 0 "
            xx += 44 * s
        out += p_(d, borde=4 * s, color="#aab2c6")
    return out


def puente(uid, y, color="#232a44", luces_=True, escala=1.0):
    """Puente colgante: dos torres, cables y farolas."""
    out = ""
    t1, t2, alto = 215, 815, 470 * escala
    out += p_(f"M {X0} {y - 110} Q 40 {y - 140} {t1} {y - alto} Q 515 {y + 30} {t2} {y - alto} Q 990 {y - 140} {X1} {y - 110}",
              borde=11, color=color)
    for x in range(-80, 1120, 62):
        if x < t1:
            u = (x - X0) / (t1 - X0)
            cy = (y - 110) * (1 - u) ** 2 + 2 * u * (1 - u) * (y - 140) + u * u * (y - alto)
        elif x > t2:
            u = (x - t2) / (X1 - t2)
            cy = (y - alto) * (1 - u) ** 2 + 2 * u * (1 - u) * (y - 140) + u * u * (y - 110)
        else:
            u = (x - t1) / (t2 - t1)
            cy = (y - alto) * (1 - u) ** 2 + 2 * u * (1 - u) * (y + 30) + u * u * (y - alto)
        out += p_(f"M {x} {f(cy)} V {y}", borde=4, color=color)
    for x in (t1, t2):
        out += r(x - 36, y - alto - 24, 24, alto + 150, color, 6) + r(x + 12, y - alto - 24, 24, alto + 150, color, 6)
        out += r(x - 44, y - alto - 40, 88, 30, color, 6) + r(x - 36, y - alto * 0.55, 72, 22, color, 5)
        out += parpadea(circ(x, y - alto - 56, 10, ROJO, 3), 1.2, "1;0.2")
    out += r(X0, y, X1 - X0, 44, color, 7)
    if luces_:
        out += "".join(circ(x, y + 22, 6, "#ffe0a0", 0, 0.9) for x in range(-100, 1100, 76))
    return out


def fondo_noche(uid, hz, semilla=4, c=("#0b1124", "#22345a", "#56708f")):
    fondo = cielo(uid + "c", *c, hz) + estrellas(semilla, 28, 520)
    fondo += atm.brillo(uid + "lu", 800, 320, 170, 170, "#cfe0ff", 0.45) + circ(800, 320, 48, "#e9eefb")
    return fondo


def columnas_humo(uid, puntos, color="#3b4258"):
    return "".join(atm.humo(uid + f"hu{i}", x, y, color, 6, 420, 3.0 + i * 0.4, 1.5) for i, (x, y) in enumerate(puntos))


def llama(x, y, s, semilla=1):
    """Fuego pequeño en el suelo: tres lenguas que laten."""
    out = atm.brillo(f"ll{semilla}", x, y - 30 * s, 90 * s, 80 * s, "#ff9a3a", 0.7)
    for k, (col, a) in enumerate((("#e8532a", 1.0), ("#ff9a2f", 0.72), ("#ffe06a", 0.45))):
        ds = [f"M {f(x - 46 * s * a)} {y} Q {f(x - 50 * s * a)} {f(y - 40 * s * a)} {f(x + dx * s)} {f(y - 110 * s * a)} "
              f"Q {f(x + 56 * s * a)} {f(y - 36 * s * a)} {f(x + 46 * s * a)} {y} Z" for dx in (-16, 12, -2)]
        out += forma(ds[0], col, 5 if k == 0 else 0,
                     extra=f'<animate attributeName="d" dur="{0.5 + k * 0.11}s" repeatCount="indefinite" '
                           f'values="{";".join(ds + [ds[0]])}"/>')
    return out


def bestia(uid, x, base, alto, ojos=True, halo=True):
    """La Bestia: gigante de fuego y energía, visto en silueta."""
    k = alto / 1000

    def P(px, py):
        return f"{f(x + px * k)} {f(base - py * k)}"

    cuerpo = (f"M {P(-190, 0)} L {P(-170, 260)} L {P(-210, 420)} L {P(-330, 380)} L {P(-420, 170)} L {P(-480, 190)} "
              f"L {P(-440, 250)} L {P(-520, 250)} L {P(-440, 330)} L {P(-390, 560)} Q {P(-330, 720)} {P(-180, 730)} "
              f"L {P(-230, 830)} L {P(-130, 800)} Q {P(-120, 900)} {P(-190, 1010)} Q {P(-60, 960)} {P(-50, 900)} "
              f"Q {P(0, 920)} {P(50, 900)} Q {P(60, 960)} {P(190, 1010)} Q {P(120, 900)} {P(130, 800)} L {P(230, 830)} "
              f"L {P(180, 730)} Q {P(330, 720)} {P(390, 560)} L {P(440, 330)} L {P(520, 250)} L {P(440, 250)} "
              f"L {P(480, 190)} L {P(420, 170)} L {P(330, 380)} L {P(210, 420)} L {P(170, 260)} L {P(190, 0)} "
              f"L {P(60, 0)} L {P(0, 240)} L {P(-60, 0)} Z")
    out = ""
    if halo:
        out += atm.brillo(uid + "bh", x, base - 560 * k, 640 * k, 640 * k, "#ff6a1f", 0.85)
    llamas = ""
    rnd = random.Random(9)
    for px, py in ((-390, 560), (-300, 690), (-180, 730), (-190, 1000), (190, 1000), (180, 730), (300, 690),
                   (390, 560), (-440, 330), (440, 330), (0, 900)):
        ds = [f"M {P(px - 60, py - 40)} Q {P(px - 50 + rnd.randint(-30, 30), py + 80)} {P(px + rnd.randint(-50, 50), py + rnd.randint(90, 190))} "
              f"Q {P(px + 50, py + 60)} {P(px + 60, py - 40)} Z" for _ in range(3)]
        llamas += forma(ds[0], "#ff7a1f", 0, 0.9,
                        f'<animate attributeName="d" dur="{rnd.uniform(.6, 1.1):.2f}s" repeatCount="indefinite" '
                        f'values="{";".join(ds + [ds[0]])}"/>')
    out += llamas
    out += p_(cuerpo, "#1a0b14", max(6, 24 * k), "#ff8a2a") + p_(cuerpo, "#1a0b14")
    grietas = (f"M {P(0, 760)} L {P(-40, 640)} L {P(20, 560)} L {P(-30, 440)} L {P(10, 330)} L {P(0, 240)} "
               f"M {P(20, 560)} L {P(140, 620)} L {P(250, 560)} L {P(360, 420)} "
               f"M {P(-40, 640)} L {P(-160, 600)} L {P(-260, 650)} L {P(-360, 470)} "
               f"M {P(-30, 440)} L {P(-120, 380)} L {P(-110, 200)} M {P(10, 330)} L {P(110, 280)} L {P(100, 90)}")
    out += parpadea(p_(grietas, borde=max(4, 22 * k), color="#ff6a1f") + p_(grietas, borde=max(2, 8 * k), color="#ffd76a"),
                    0.9, "1;0.7;1;0.85")
    out += atm.brillo(uid + "bn", x, base - 600 * k, 150 * k, 170 * k, "#ffc04a", 0.85)
    if ojos:
        for s in (-1, 1):
            out += atm.brillo(uid + f"bo{s}", x + s * 52 * k, base - 850 * k, 70 * k, 50 * k, "#ffe27a", 0.95)
            out += forma(f"M {P(s * 22, 838)} L {P(s * 92, 872)} L {P(s * 70, 834)} Z", "#fff3b0", 0)
    return out


def ciudad_dia(uid, hz=880):
    """Empire City antes de la explosión: tarde fría con el puente al fondo."""
    fondo = cielo(uid + "c", "#3c5a86", "#7d9ec0", "#d8c9b4", hz)
    fondo += atm.brillo(uid + "s", 190, 340, 220, 220, "#ffe6b0", 0.6) + circ(190, 340, 56, "#fff1cc")
    fondo += esc.edificios(hz - 70, 11, 200, 480, "#8294b4", "#e8f0fa", 0.3, ancho=(60, 110), parpadean=0)
    medio = puente(uid, hz - 30, "#3e4d70", False, 0.82)
    medio += r(X0, hz + 14, X1 - X0, H, "#47587a", 8)
    medio += esc.edificios(hz + 90, 17, 70, 190, "#35425f", "#ffe0a0", 0.3, x0=X0, x1=150, ancho=(80, 130), borde=5,
                           parpadean=0)
    medio += r(X0, hz + 130, X1 - X0, 500, "#6e7486", 9) + r(X0, hz + 130, X1 - X0, 40, "#9aa0b0", 6)
    medio += p_("".join(f"M {x} {hz + 170} l -80 480 " for x in range(-40, 1300, 190)), borde=5, color="#5a6074")
    return fondo, medio


def tejado(uid, x, y, w, color="#2b3350"):
    """Azotea cercana con pretil y una torre de agua o una antena."""
    out = r(x, y, w, H, color, 9) + r(x - 16, y - 8, w + 32, 40, claro(color, 0.14), 8)
    out += "".join(r(x + 34 + i * 100, y + 90 + j * 130, 44, 70, "#ffd27a" if (i + j) % 3 == 0 else "#111627", 5)
                   for i in range(int((w - 40) // 100)) for j in range(4))
    return out


# ================================================================ primeros planos

def busto(p, uid, cx, cy, s, estados, dur, psi=0.0, ladeo=0.0, parpadeo=None, o=7.5, hombros=True, luz=-1):
    """
    Cabeza grande (con hombros) para los primeros planos.
    `estados` = [(t, expresión, mirada), ...]; `o` es la tinta en px del lienzo.
    """
    arboles = [G(cara.pelo_detras(p, psi), cara.cabeza(p, psi, e, m, uid, o / s, luz, parpadeo, 0, psi))
               for _, e, m in estados]
    if len(arboles) == 1:
        cab = escribir(arboles)
    else:
        cab = escribir(arboles, [t for t, _, _ in estados], dur, SUAVE)
    cuerpo = ""
    if hombros:
        piel = oscuro(p.piel, 0.16)
        cuerpo += forma("M -44 60 L -48 150 Q 0 176 48 150 L 44 60 Z", piel, o / s * 1.4)
        ropa = forma("M -230 300 Q -200 156 -58 132 Q 0 168 58 132 Q 200 156 230 300 L 240 420 H -240 Z", p.color, o / s * 1.6)
        if p.superior == "cole":
            ropa += forma("M -62 136 Q 0 172 62 136 L 86 420 H -86 Z", p.interior, o / s)
            ropa += forma("M -58 132 L -100 170 L -66 228 L -96 420 H -74 L -40 200 Z", claro(p.color, 0.14), o / s)
            ropa += forma("M 58 132 L 100 170 L 66 228 L 96 420 H 74 L 40 200 Z", claro(p.color, 0.14), o / s)
            ropa += p_("M -170 190 L 40 420", borde=40, color=TINTA) + p_("M -170 190 L 40 420", borde=30, color="#8a7350")
        elif p.superior == "gabardina":
            ropa += forma("M -46 140 L 0 250 L 46 140 Q 0 166 -46 140 Z", p.interior, o / s)
            ropa += forma("M -58 128 L -118 118 L -96 230 L -4 300 L -34 180 Z", claro(p.color, 0.12), o / s)
            ropa += forma("M 58 128 L 118 118 L 96 230 L 4 300 L 34 180 Z", claro(p.color, 0.12), o / s)
        cuerpo += ropa
    return en(cx, cy, f'<g transform="rotate({f(ladeo)})">{cuerpo}{cab}</g>', s)


def mano_grande(forma_, x, y, ang, espejo, k, piel, o=9):
    return escribir([manos.mano(forma_, (x, y), math.radians(ang), espejo, k, piel, o, oscuro(piel, 0.2))])


def antebrazo(p0, r0, p1, r1, color, o=10):
    return escribir([union([(p0, r0, p1, r1)], color, o, sombra=(oscuro(color, 0.3), 0.4, 0.2))])


def vineta_recuerdo(uid, x, y, w, h, giro, dentro, fondo="#223058", borde="#f4f6ff"):
    """Una viñeta de la memoria: marco claro y escena recortada dentro (centrada en 0,0)."""
    cid = f"{uid}vr"
    return en(x, y, atm.brillo(uid + "vb", 0, 0, w * 0.75, h * 0.75, CIAN, 0.5)
              + r(-w / 2 - 12, -h / 2 - 12, w + 24, h + 24, borde, 8, 14)
              + f'<clipPath id="{cid}"><rect x="{f(-w / 2)}" y="{f(-h / 2)}" width="{w}" height="{h}" rx="6"/></clipPath>'
              + f'<g clip-path="url(#{cid})">{r(-w / 2, -h / 2, w, h, fondo)}{dentro}</g>'
              + r(-w / 2, -h / 2, w, h, "none", 6, 6), 1.0, giro)


# ================================================================ planos

def S001():
    """Gancho: media cara de Cole, media de Kessler; los ojos rojos se encienden."""
    uid, dur = "S001", DUR["S001"]
    fondo = cielo(uid + "c", "#090c1c", "#14203c", "#1c2a44", 1100)
    fondo += atm.brillo(uid + "a", 120, 720, 640, 720, AZUL, 0.55) + atm.brillo(uid + "r", 900, 720, 640, 720, ROJO, 0.55)
    medio = ruinas(1500, 3, 300, 620, "#161d33", densidad=0.07)
    s, cy = 3.7, 790
    estados_c = [(0, "neutral", (0, 0)), (0.45, "determinacion", (0, 0))]
    estados_k = [(0, "neutral", (0, 0)), (0.45, SONRISA_FRIA, (0, 0))]
    izq = busto(COLE, uid + "c", 512, cy, s, estados_c, dur, parpadeo=((2.2,), dur))
    der = busto(KESSLER, uid + "k", 512, cy, s, estados_k, dur, parpadeo=((2.2,), dur), luz=1)
    grieta = [(540, -100), (486, 330), (548, 520), (480, 700), (540, 900), (488, 1100), (540, 1320), (500, 1640)]
    linea = " L ".join(f"{x} {y}" for x, y in grieta)
    clip = (f'<clipPath id="{uid}iz"><path d="M -200 -100 L {linea} L -200 1640 Z"/></clipPath>'
            f'<clipPath id="{uid}de"><path d="M 1240 -100 L {linea} L 1240 1640 Z"/></clipPath>')
    mitad_i = mueve(f'<g clip-path="url(#{uid}iz)">{izq}</g>', [0, 0.5], ["-170 0", "0 0"], dur)
    mitad_d = mueve(f'<g clip-path="url(#{uid}de)">{der}</g>', [0, 0.5], ["170 0", "0 0"], dur)
    zig = "".join(rayo(*a, *b, 40 + i, (AZUL, ROJO)[i % 2], 15, 24, 4, 0.3) for i, (a, b) in enumerate(zip(grieta, grieta[1:])))
    ojos = aparece(parpadea(atm.brillo(uid + "oj", 512 + 40 * s, cy - 6 * s, 150, 110, ROJO, 0.8)), 0.6, 0.2)
    cuerpo = clip + mitad_i + mitad_d + ojos + aparece(zig, 0.3, 0.15)
    return Plano(uid, dur, capas(fondo, medio), actores=[(tiembla(cuerpo, 0.45, 1.1, dur, 18), None)],
                 atmosfera=destello(0.45, "#dff3ff", 0.6) + ceniza(1, 50),
                 rotulos=[rotulo("¿ÉL MISMO?", 300, 88, caja=ORO, t=0.9)],
                 vineta=0.55, foco=(512, 760), t_foto=2.2)


def S002():
    """General de día: Cole, mensajero, cruza la calle con el paquete en las manos."""
    uid, dur = "S002", DUR["S002"]
    fondo, medio = ciudad_dia(uid, 880)
    anda = POSES["caminar"].con(brazo_a=((12, 30), (-24, 92)), brazo_b=((12, 30), (-24, 92)),
                                mano_a="sujeta", mano_b="sujeta")
    otra = anda.con(pierna_a=anda.pierna_b, pierna_b=anda.pierna_a)
    alto = anda.con(pierna_a=((4, 2), (3, -20)), pierna_b=((4, 4), (3, -4)))
    co = Actor(COLE, anda, Vista(giro=22), "feliz", (0.3, 0), borde="#ffe0b0", luz=-1, parpadeos=(1.6,),
               claves=[(0.45, {"pose": alto}), (0.9, {"pose": otra}), (1.35, {"pose": alto}), (1.8, {"pose": anda}),
                       (2.25, {"pose": alto}), (2.7, {"pose": otra})])
    enc = Encuadre(500, 1240, 1.02)
    cx, cy = punto(co, enc, "mano_a")
    dx, _ = punto(co, enc, "mano_b")
    px = (cx + dx) / 2 + 26
    caja = (r(px - 78, cy - 62, 156, 116, "#c7955a", 8, 8) + r(px - 16, cy - 62, 32, 116, "#e8d3a0", 5)
            + r(px - 66, cy - 46, 40, 28, "#f6f2e4", 4))
    sombra = f'<ellipse cx="500" cy="1246" rx="190" ry="30" fill="#14182c" opacity="0.35"/>'
    entra = mueve(sombra + actor_svg(uid, 0, co, enc, dur) + vaiven(caja, 0, 8, 0.9), [0, 1.6], ["-190 0", "0 0"], dur,
                  "0.25 0.5 0.4 1")
    pajaros = mueve("".join(p_(f"M {x} {y} q 14 -14 28 0 q 14 -14 28 0", borde=6, color="#24304a")
                            for x, y in ((600, 470), (690, 430), (760, 500))), [0, dur], ["0 0", "-200 -40"], dur, SUAVE)
    return Plano(uid, dur, capas(fondo, medio + pajaros), actores=[(entra, None)],
                 atmosfera=atm.polvo(2, 30, "#fff0d0", 300, 1300, 0.6),
                 rotulos=[rotulo("COLE MACGRATH", 300, 72, caja=ORO, t=0.35)],
                 vineta=0.45, foco=(512, 800), t_foto=2.4)


def S003():
    """Detalle: el paquete en sus manos se raja, sale luz azul y estalla."""
    uid, dur = "S003", DUR["S003"]
    fondo = cielo(uid + "c", "#5a78a2", "#93aac6", "#c9c4bc", 1000)
    fondo += ruinas(1180, 8, 300, 620, "#54657f", densidad=0.0, ancho=(150, 240))
    fondo = fondo + r(X0, -200, X1 - X0, H + 400, "#2a3450", op=0.28)
    est = 1.15
    caja = (forma("M 282 640 L 742 640 L 742 940 L 282 940 Z", "#c7955a", 11)
            + forma("M 282 640 L 342 560 L 802 560 L 742 640 Z", "#dcb076", 11)
            + forma("M 742 640 L 802 560 L 802 860 L 742 940 Z", "#a47640", 11)
            + r(472, 640, 80, 300, "#e8d3a0", 7) + forma("M 472 640 L 532 560 L 612 560 L 552 640 Z", "#f0dfb4", 7)
            + r(316, 690, 130, 90, "#f6f2e4", 6, 6) + p_("M 332 718 h 96 M 332 742 h 70", borde=8, color="#55607a")
            + texto(566, 916, "URGENTE", 34, "#a3121f"))
    grietas = "M 512 640 L 486 700 L 540 742 L 496 806 L 552 860 L 514 940 M 540 742 L 640 728 L 690 780 M 496 806 L 400 822 L 360 880"
    crack = aparece(parpadea(p_(grietas, borde=30, color=AZUL, op=0.6) + p_(grietas, borde=14, color=CIAN)
                             + p_(grietas, borde=5, color="#ffffff"), 0.2, "1;0.6;1"), 0.3, 0.2)
    halo = aparece(atm.brillo(uid + "h", 512, 760, 460, 380, AZUL, 0.9), 0.4, 0.6)
    manga = COLE.color
    manos_ = ""
    for lado in (-1, 1):
        bx = 512 + lado * 286
        manos_ += antebrazo((512 + lado * 560, 1460), 108, (bx + lado * 24, 1004), 68, manga)
        manos_ += mano_grande("sujeta", bx + lado * 14, 990, -90 - lado * 22, -lado, 4.2, COLE.piel)
    rayos = "".join(rayo(512, 760, 512 + 520 * math.cos(a), 760 + 520 * math.sin(a), 70 + i, AZUL, 20, 46, 7)
                    for i, a in enumerate((-2.7, -1.9, -1.1, -0.3, 0.5, 2.4, 3.4)))
    boom = escala_en(512, 760, atm.brillo(uid + "b", 512, 760, 620, 640, "#bfefff", 1) + circ(512, 760, 180, "#ffffff"),
                     [0, est, est + 0.45, dur], ["0 0", "0 0", "1.5 1.5", "2.6 2.6"], dur)
    carta = tiembla(halo + caja + crack + manos_, 0.3, est + 0.5, dur, 22)
    return Plano(uid, dur, capas(fondo), actores=[(carta, None)],
                 delante=aparece(rayos, est - 0.15, 0.1) + aparece(boom, est, 0.1),
                 atmosfera=destello(est + 0.05, "#eaffff", 0.9, 0.8) + ceniza(3, 30),
                 vineta=0.5, foco=(512, 760), t_foto=1.0)


def S004():
    """Cenital: la onda de choque circular arrasa las manzanas de la ciudad."""
    uid, dur = "S004", DUR["S004"]
    cx, cy = 512, 800
    t0, t1 = 0.15, 2.3
    fondo = r(X0, -200, X1 - X0, H + 400, "#323a52")
    rnd = random.Random(44)
    manzanas = ""
    paso = 232
    for i, x in enumerate(range(-100, 1150, paso)):
        for j, y in enumerate(range(-20, 1600, paso)):
            mx, my = x + paso / 2, y + paso / 2
            d = math.hypot(mx - cx, my - cy)
            entero = r(x + 24, y + 24, paso - 48, paso - 48, "#8a93aa", 6, 6)
            for bx, by in ((0, 0), (1, 0), (0, 1), (1, 1)):
                tono = rnd.choice(("#a9b2c6", "#7f8aa6", "#b9a794", "#96a0b8"))
                ex, ey = x + 36 + bx * 82, y + 36 + by * 82
                entero += r(ex + 10, ey + 12, 70, 70, "#1e2438", op=0.6) + r(ex, ey, 70, 70, tono, 5, 4)
                entero += r(ex + 20, ey + 20, 24, 24, oscuro(tono, 0.3), 3)
            roto = r(x + 24, y + 24, paso - 48, paso - 48, "#1a1d2a", 6, 6)
            for _ in range(9):
                ex, ey = x + rnd.uniform(34, paso - 70), y + rnd.uniform(34, paso - 70)
                roto += forma(f"M {f(ex)} {f(ey)} l {f(rnd.uniform(16, 44))} {f(rnd.uniform(-8, 16))} "
                              f"l {f(rnd.uniform(-20, 6))} {f(rnd.uniform(14, 36))} Z", rnd.choice(("#4a5068", "#5e5450", "#343a50")), 4)
            if d < 450:
                tg = t0 + (t1 - t0) * (d / 640) ** 1.6
                vivo = f'<g>{anima("opacity", [0, tg, tg + 0.15], [1, 1, 0], dur)}{entero}</g>'
                manzanas += aparece(roto, tg, 0.15) + vivo
                if rnd.random() < 0.5:
                    manzanas += aparece(llama(mx + rnd.uniform(-50, 50), my + 30, 0.55, 200 + i * 20 + j), tg + 0.2, 0.3)
            else:
                manzanas += entero
    calles = p_("".join(f"M {x} -200 V 1700 " for x in range(-100, 1200, paso)), borde=5, color="#e8d38a", op=0.5)
    crater = escala_en(cx, cy, circ(cx, cy, 130, "#0d0e18", 10) + atm.brillo(uid + "cr", cx, cy, 190, 190, AZUL, 0.95),
                       [0, 0.35], ["0.05 0.05", "1 1"], dur)
    frente_ = (f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="#e8fbff" stroke-width="42">'
               f'{anima("r", [0, t0, t1, dur], [30, 30, 470, 510], dur, "0.2 0.6 0.4 1")}</circle>'
               f'<circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{AZUL}" stroke-width="90" opacity="0.4">'
               f'{anima("r", [0, t0, t1, dur], [30, 30, 440, 480], dur, "0.2 0.6 0.4 1")}</circle>')
    rayos = "".join(rayo(cx, cy, cx + 380 * math.cos(a), cy + 380 * math.sin(a), 90 + i, AZUL, 11, 34, 8)
                    for i, a in enumerate(i * math.tau / 6 + 0.3 for i in range(6)))
    suelo = tiembla(calles + manzanas + crater, 0.15, 2.0, dur, 16, 7)
    return Plano(uid, dur, capas(fondo), actores=[(suelo, None)], delante=frente_ + opaco(rayos, [0, 1.6, 2.6], [1, 1, 0.35], dur),
                 atmosfera=destello(0.05, "#eaffff", 0.95, 0.7) + ceniza(4, 40),
                 rotulos=[rotulo("6 MANZANAS", 300, 80, caja=ORO, t=0.6)],
                 vineta=0.6, foco=(cx, cy), t_foto=2.6)


def S005():
    """Contrapicado: Cole se levanta en el cráter con las manos llenas de electricidad."""
    uid, dur = "S005", DUR["S005"]
    fondo = cielo(uid + "c", "#0d1228", "#27406a", "#6a88a8", 1150)
    fondo += atm.brillo(uid + "n", 512, 640, 560, 560, AZUL, 0.5)
    fondo += ruinas(1120, 51, 360, 760, "#222b46", densidad=0.05, ancho=(120, 200))
    medio = columnas_humo(uid, [(120, 900), (900, 840)])
    medio += forma("M -140 1090 L 80 1040 L 190 1100 L 320 1060 L 420 1130 L 620 1130 L 740 1050 L 860 1100 "
                   "L 960 1030 L 1170 1080 V 1700 H -140 Z", "#2a2f45", 10)
    medio += forma("M -140 1240 Q 512 1140 1170 1240 V 1700 H -140 Z", "#181b2a", 9)
    baja = POSES["de_pie"].con(brazo_a=((20, 30), (10, 40)), brazo_b=((20, 30), (10, 40)), torso=26, cabeza_baja=20,
                               pierna_a=((14, 20), (8, -26)), pierna_b=((14, 20), (8, -26)), mano_a="abierta", mano_b="abierta")
    alza = POSES["decidido"].con(brazo_a=((44, 26), (100, 50)), brazo_b=((44, 26), (100, 50)), mano_a="abierta",
                                 mano_b="abierta", cabeza_baja=2)
    co = Actor(COLE, baja, Vista(giro=-8, picado=-16), "dolor", borde=CIAN, luz=1, parpadeos=(),
               claves=[(0.25, {}), (1.15, {"pose": alza, "expresion": "determinacion"})])
    enc = poner(co, 512, 560, 1.28)
    manos_ = (electrico_mano(uid, co, enc, "mano_a", 51, dur, (0.25, 1.15), 92)
              + electrico_mano(uid, co, enc, "mano_b", 52, dur, (0.25, 1.15), 92))
    ax, ay = punto(co, enc, "mano_a")
    bx, by = punto(co, enc, "mano_b")
    arco = aparece(rayo(ax, ay, 120, 1200, 53, AZUL, 11, 30) + rayo(bx, by, 920, 1190, 54, AZUL, 11, 30), 1.2, 0.15)
    return Plano(uid, dur, capas(fondo, medio), actores=[(co, enc)], delante=aparece(manos_, 0.35, 0.3) + arco,
                 atmosfera=destello(1.15, "#bfefff", 0.55) + ceniza(5, 60, CIAN, 0.7),
                 vineta=0.55, foco=(512, 620), t_foto=2.1)


def S006():
    """Gran general: la ciudad en cuarentena tras la valla, con las bandas en la calle."""
    uid, dur = "S006", DUR["S006"]
    fondo = cielo(uid + "c", "#232d44", "#4a5874", "#8a93a4", 900)
    fondo += ruinas(880, 61, 160, 420, "#58647e", densidad=0.03, ancho=(70, 130))
    medio = ruinas(990, 62, 200, 520, "#343c54", densidad=0.08, x0=X0, x1=250, borde=6)
    medio += ruinas(990, 63, 220, 480, "#343c54", densidad=0.08, x0=790, x1=X1, borde=6)
    medio += columnas_humo(uid, [(360, 760), (690, 800), (200, 620)])
    medio += cables(64, [(40, 520), (470, 640), (960, 500), (1170, 600)], 110, True, uid)
    medio += r(X0, 970, X1 - X0, 800, "#4a5068", 9)
    medio += coche_volcado(250, 1010, 0.82, "#8c4a42", -6) + llama(350, 990, 0.9, 61) + llama(300, 1000, 0.6, 62)
    medio += coche_volcado(800, 990, 0.66, "#4e6a84", 7)
    haz = ('<g opacity="0.28"><path d="M 905 470 L 170 1150 L 470 1170 Z" fill="#fff6cc"/>'
           f'{ciclo("translate", ["0 0", "200 0", "0 0"], 3.4)}</g>')
    medio += haz + r(892, 440, 30, 560, "#22263a", 6) + r(870, 420, 80, 60, "#3a4058", 7, 8) + circ(900, 455, 18, "#fff6cc", 4)
    bandas = ""
    for i, (x, y, s, giro, pose) in enumerate((
            (390, 1150, 0.4, 30, POSES["caminar"]), (540, 1120, 0.36, -10, POSES["brazos_cruzados"]),
            (690, 1160, 0.42, -34, POSES["senalar"].espejo()))):
        bandas += fijo(BANDA, pose, x, y, s, f"{uid}b{i}", giro, "furia", respira=True)
    bandas += p_("M 352 1010 L 322 880", borde=16) + p_("M 352 1010 L 322 880", borde=8, color="#9aa4b8")
    medio_frente = valla(1290, 2, -150, 1180, 0.9)
    dron = vaiven(en(560, 560, r(-52, -14, 104, 34, "#2a3044", 7, 12) + p_("M -96 -20 H -40 M 40 -20 H 96", borde=10)
                     + parpadea(circ(0, 4, 9, ROJO), 0.5, "1;0")), 40, 14, 2.2)
    return Plano(uid, dur, capas(fondo, medio), actores=[(mueve(bandas, [0, dur], ["-60 0", "24 0"], dur, SUAVE), None)],
                 delante=medio_frente + dron, atmosfera=atm.niebla(uid, 6, 880, "#aab2c4", 0.35, 4) + ceniza(6, 70),
                 rotulos=[rotulo("CUARENTENA", 300, 84, caja=ORO, t=0.3)],
                 vineta=0.55, foco=(512, 850), t_foto=1.8)


def S007():
    """Sobre el hombro: Cole ve su propia cara en la pantalla gigante; la multitud lo señala."""
    uid, dur = "S007", DUR["S007"]
    fondo = cielo(uid + "c", "#141a30", "#2c3654", "#4a5470", 1000)
    fondo += ruinas(1100, 71, 300, 640, "#272f48", densidad=0.07, borde=6)
    cara_tv = busto(COLE, uid + "tv", 560, 560, 1.45, [(0, "neutral", (0, 0))], dur, o=6)
    pant = (r(250, 300, 620, 520, "#10121e", 12, 20)
            + f'<clipPath id="{uid}p"><rect x="274" y="322" width="572" height="476" rx="8"/></clipPath>'
            + f'<g clip-path="url(#{uid}p)">' + r(274, 322, 572, 476, "#9fb4cc")
            + p_("".join(f"M 274 {y} h 572 " for y in range(380, 800, 70)), borde=5, color="#6c829e") + cara_tv
            + r(274, 732, 572, 66, "#a3121f") + texto(560, 780, "ÚLTIMA HORA", 46, "#ffffff")
            + p_("".join(f"M 274 {y} h 572 " for y in range(330, 800, 18)), borde=4, color="#0d1024", op=0.14)
            + "</g>" + r(420, 820, 90, 360, "#1b1e2e", 8) + r(620, 820, 90, 360, "#1b1e2e", 8))
    sello = escala_en(560, 650, en(560, 640, r(-230, -54, 460, 108, "#f4f4f0", 8, 12) + r(-214, -40, 428, 80, "none", 6, 8)
                                   + texto(0, 26, "CULPABLE", 68, "#c01824"), 1, -9),
                      [0, 0.75, 0.95, 1.1], ["0 0", "2 2", "0.92 0.92", "1 1"], dur)
    gente = ""
    for i, (x, y, s, giro, p) in enumerate(((760, 1275, 0.66, -40, BANDA.con(color="#4a5468", accesorios=())),
                                            (912, 1340, 0.78, -52, CIVIL))):
        g_ = fijo(p, POSES["senalar"].espejo(), x, y, s, f"{uid}g{i}", giro, "furia", respira=True)
        gente += mueve(g_, [0, 0.35 + i * 0.2], ["220 40", "0 0"], dur)
    co = Actor(COLE, POSES["de_pie"].con(cabeza_giro=-6, cabeza_baja=-8), Vista(giro=168), "sorpresa", borde=CIAN,
               luz=1, parpadeos=(), penumbra=0.12,
               claves=[(1.0, {}), (1.7, {"pose": POSES["de_pie"].con(cabeza_giro=62, cabeza_baja=6, cabeza_ladeo=6)})])
    enc = poner(co, 240, 900, 1.55)
    return Plano(uid, dur, capas(fondo, pant), actores=[(gente, None), (co, enc)], delante=sello,
                 atmosfera=destello(0.9, "#ff6a6a", 0.3) + ceniza(7, 40),
                 vineta=0.55, foco=(560, 620), t_foto=2.0)


def S008():
    """Medio: Cole se planta delante de la gente y levanta un escudo de electricidad."""
    uid, dur = "S008", DUR["S008"]
    fondo = cielo(uid + "c", "#1a2442", "#35507a", "#c48a62", 1000)
    fondo += ruinas(1060, 81, 260, 600, "#2c3552", densidad=0.1, borde=6)
    medio = columnas_humo(uid, [(150, 800), (880, 760)]) + r(X0, 1060, X1 - X0, 700, "#3a4058", 9)
    medio += llama(90, 1100, 1.1, 81) + llama(960, 1090, 0.9, 82)
    ab = POSES["de_pie"].con(brazo_b=((34, 30), (30, 60)), mano_b="abierta", cabeza_ladeo=-9, cabeza_baja=-4)
    gente = (fijo(CIVIL, ab.espejo(), 215, 1240, 0.78, uid + "m", 30, "miedo", (0.8, -0.2), respira=True)
             + fijo(NINA, POSES["de_pie"].con(cabeza_baja=-10), 340, 1270, 0.5, uid + "n", 30, "miedo", (0.6, -0.5),
                    respira=True)
             + fijo(MEDICO.con(superior="sudadera", color="#6a7a5a", piel="#8a5a44", pelo=("corto", "#d8d8de")),
                    ab, 850, 1230, 0.68, uid + "a", -30, "miedo", (-0.8, -0.2), respira=True))
    base = POSES["de_pie"].con(cabeza_baja=14)
    cubre = POSES["decidido"].con(brazo_a=((74, 20), (92, 30)), brazo_b=((24, 60), (60, 112)), mano_a="abierta",
                                  mano_b="abierta", cabeza_baja=4)
    co = Actor(COLE, base, Vista(giro=10), "tristeza", (0, 0.4), borde=CIAN, luz=1, parpadeos=(0.5,),
               claves=[(0.5, {}), (1.3, {"pose": cubre, "expresion": "determinacion", "mirada": (0, 0)})])
    enc = poner(co, 560, 560, 1.22)
    manos_ = (electrico_mano(uid, co, enc, "mano_a", 82, dur, (0.5, 1.3), 80)
              + electrico_mano(uid, co, enc, "mano_b", 83, dur, (0.5, 1.3), 80))
    escudo = ""
    for k, (rx, ry) in enumerate(((452, 560), (420, 520))):
        pts = [(540 + rx * math.cos(a), 900 + ry * math.sin(a)) for a in (math.pi + i * math.pi / 6 for i in range(7))]
        escudo += "".join(rayo(*a, *b, 85 + k * 10 + i, AZUL, 11 - 4 * k, 22, 5) for i, (a, b) in enumerate(zip(pts, pts[1:])))
    escudo = atm.brillo(uid + "es", 540, 760, 520, 500, AZUL, 0.35) + escudo
    return Plano(uid, dur, capas(fondo, medio), actores=[(gente, None), (co, enc)],
                 delante=aparece(escudo, 1.35, 0.3) + manos_,
                 atmosfera=destello(1.35, "#bfefff", 0.4) + ceniza(8, 45, "#ffd0a0", 0.6),
                 vineta=0.55, foco=(540, 700), t_foto=2.4)


def S009():
    """Contrapicado: Kessler, en lo alto, alza la mano y la energía roja cae sobre Cole."""
    uid, dur = "S009", DUR["S009"]
    fondo = cielo(uid + "c", "#150a18", "#3e1830", "#8a3040", 1150)
    fondo += atm.brillo(uid + "a", 512, 520, 560, 560, ROJO, 0.55)
    fondo += ruinas(1190, 91, 320, 700, "#2a1a30", densidad=0.04, borde=6)
    medio = cables(92, [(-120, 300), (200, 560), (850, 520), (1170, 280)], 130, False, uid)
    medio += r(190, 1150, 650, 700, "#201a2c", 10) + r(160, 1130, 710, 54, "#3a3048", 9)
    medio += "".join(r(x, y, 60, 90, "#0e0b16", 6) for x in (240, 380, 600, 740) for y in (1240, 1390))
    base = POSES["brazos_cruzados"].con(cabeza_baja=12)
    alza = POSES["de_pie"].con(brazo_b=((70, 40), (138, 36)), mano_b="abierta", brazo_a=((14, -4), (8, -2)),
                               mano_a="puno", cabeza_baja=14, cabeza_ladeo=-6,
                               pierna_a=((10, 0), (7, 0)), pierna_b=((10, 0), (7, 0)))
    ke = Actor(KESSLER, base, Vista(giro=-10, picado=-15), SONRISA_FRIA, (-0.3, 0.5), borde="#ff6a70", luz=1,
               parpadeos=(1.1, 3.6), claves=[(1.0, {}), (1.8, {"pose": alza, "expresion": "furia"})])
    enc = Encuadre(515, 1140, 1.0)
    mano = electrico_mano(uid, ke, enc, "mano_b", 93, dur, (1.0, 1.8), 84, ROJO)
    mx, my = punto(ke, enc, "mano_b")
    # Cole, diminuto abajo, esquiva el golpe
    co = fijo(COLE, POSES["correr"].con(torso=28), 0, 0, 0.3, uid + "co", -50, "dolor")
    cole_ = mueve(en(250, 1255, co), [0, 2.2, 2.7], ["60 0", "60 0", "-90 -10"], dur)
    golpe = aparece(rayo(mx, my, 300, 1200, 94, ROJO, 18, 52, 10) + electrico(uid + "g", 300, 1200, 74, 95, ROJO), 2.1, 0.1)
    golpe2 = aparece(rayo(mx, my, 900, 1040, 96, ROJO, 13, 44, 8) + electrico(uid + "h", 900, 1040, 52, 97, ROJO), 2.9, 0.1)
    return Plano(uid, dur, capas(fondo, medio), actores=[(ke, enc), (cole_, None)], delante=mano + golpe + golpe2,
                 atmosfera=destello(2.1, "#ff6a6a", 0.4) + ceniza(9, 45, "#ff9a9a", 0.6),
                 rotulos=[rotulo("KESSLER", 310, 96, caja="#c01824", color="#ffffff", t=0.5)],
                 vineta=0.55, foco=(512, 700), t_foto=2.7)


def S010():
    """Medio a dos: Kessler alza la mano y una jaula de energía roja atrapa a Trish."""
    uid, dur = "S010", DUR["S010"]
    fondo = cielo(uid + "c", NOCHE, "#2a2a48", "#4a3050", 1100)
    fondo += puente(uid, 1000, "#1a1e34", True, 1.1)
    medio = r(X0, 1100, X1 - X0, 600, "#232438", 9) + atm.brillo(uid + "r", 250, 640, 420, 520, ROJO, 0.45)
    tr_base = POSES["de_pie"].con(brazo_a=((8, 20), (-10, 40)), brazo_b=((14, 6), (10, 20)), cabeza_baja=-4)
    tr_susto = POSES["de_pie"].con(brazo_a=((24, 44), (-40, 118)), brazo_b=((24, 44), (-40, 118)), mano_a="puno",
                                   mano_b="puno", cabeza_ladeo=11, torso=-5, cabeza_giro=-10)
    tr = Actor(TRISH, tr_base, Vista(giro=-8), "neutral", (0, 0), borde="#ff9a9a", luz=-1, parpadeos=(0.4, 2.6),
               claves=[(0.55, {}), (1.05, {"pose": tr_susto, "expresion": "miedo", "mirada": (-0.9, -0.2)})])
    enc_t = poner(tr, 650, 640, 1.16)
    atrapa = POSES["de_pie"].con(brazo_b=((112, 16), (166, 14)), mano_b="abierta", torso=4, cabeza_ladeo=6, cabeza_baja=8)
    ke = Actor(KESSLER, POSES["de_pie"].con(cabeza_baja=8), Vista(giro=28), SONRISA_FRIA, (0.6, 0.2), borde="#ff5a60",
               luz=1, parpadeos=(), claves=[(0.1, {}), (0.8, {"pose": atrapa})])
    enc_k = poner(ke, 240, 500, 1.28)
    entra = mueve(actor_svg(uid, 1, ke, enc_k, dur), [0, 0.8], ["-260 0", "0 0"], dur)
    jaula = ""
    for i, x in enumerate((470, 856, 920)):
        jaula += rayo(x, 380, x + (i - 1) * 14, 1230, 100 + i, ROJO, 12, 24, 10, 0.3)
    jaula += onda(660, 1190, 20, 230, 1.3, 0.7, ROJO, 16, 0.24)
    jaula += f'<ellipse cx="690" cy="1210" rx="230" ry="44" fill="none" stroke="{ROJO}" stroke-width="10"/>'
    return Plano(uid, dur, capas(fondo, medio), actores=[(tr, enc_t), (entra, None)],
                 delante=aparece(jaula, 1.2, 0.2) + electrico_mano(uid, ke, enc_k, "mano_b", 104, dur, (0.1, 0.8), 66, ROJO),
                 atmosfera=destello(1.2, "#ff6a6a", 0.35) + ceniza(10, 35, "#ffb0b0", 0.6),
                 rotulos=[rotulo("TRISH", 300, 96, caja="#f4f6ff", color="#ffffff", t=0.4, x=680, estilo="trazo")],
                 vineta=0.6, foco=(540, 700), t_foto=2.3)


def S011():
    """General: dos azoteas, Trish en una y seis médicos en la otra; Cole en medio duda."""
    uid, dur = "S011", DUR["S011"]
    fondo = fondo_noche(uid, 1000, 11)
    fondo += ruinas(1100, 111, 260, 520, "#222c48", densidad=0.07)
    medio = tejado(uid, -150, 790, 500) + tejado(uid + "b", 610, 790, 560)
    medio += atm.brillo(uid + "t", 190, 660, 220, 260, ROJO, 0.55) + atm.brillo(uid + "m", 815, 660, 280, 260, ROJO, 0.55)
    medio += cables(112, [(340, 800), (620, 800)], 190, True, uid)
    pide = POSES["de_pie"].con(brazo_a=((66, 30), (124, 40)), brazo_b=((20, 30), (-30, 100)), mano_a="abierta",
                               cabeza_ladeo=-7)
    ayuda = POSES["de_pie"].con(brazo_b=((100, 16), (156, 14)), mano_b="abierta", cabeza_ladeo=8)
    trish = fijo(TRISH, pide, 195, 784, 0.46, uid + "tr", 24, "miedo", (0.7, 0.4), respira=True)
    docs = ""
    pieles = ("#d9a882", "#8a5a44", "#e8bc9a", "#b9805a", "#f0c8a8", "#a06a4a")
    for i, (x, y) in enumerate(((708, 752), (810, 752), (912, 752), (660, 790), (762, 790), (866, 790))):
        d = MEDICO.con(piel=pieles[i], pelo=(("corto", "melena", "rapado")[i % 3], ("#2a1d18", "#7a4526", "#1a1210")[i % 3]))
        docs += fijo(d, ayuda if i % 2 else POSES["manos_arriba"], x, y, 0.27, f"{uid}d{i}", -26, "miedo", respira=True)
    marco = lambda x, w: parpadea(f'<ellipse cx="{x}" cy="790" rx="{w}" ry="40" fill="none" stroke="{ROJO}" '
                                  f'stroke-width="10"/>', 0.6, "1;0.3")
    mira_i = POSES["de_pie"].con(cabeza_giro=-58, torso=4, brazo_a=((20, 4), (14, 20)), brazo_b=((20, 4), (14, 20)),
                                 mano_a="puno", mano_b="puno", pierna_a=((12, 0), (9, 0)), pierna_b=((12, 0), (9, 0)))
    mira_d = mira_i.con(cabeza_giro=58)
    co = Actor(COLE, mira_i, Vista(giro=0), "miedo", (-0.8, 0), borde="#ff7a7a", luz=1, parpadeos=(2.4,),
               claves=[(0.6, {}), (1.15, {"pose": mira_d, "mirada": (0.8, 0)}), (1.9, {}),
                       (2.45, {"pose": mira_i, "mirada": (-0.8, 0)})])
    enc = Encuadre(500, 1450, 0.82)
    suelo = tejado(uid + "s", 290, 1420, 420, "#1d2238")
    electr = electrico_mano(uid, co, enc, "mano_a", 113, dur, None, 36) + electrico_mano(uid, co, enc, "mano_b", 114, dur, None, 36)
    return Plano(uid, dur, capas(fondo, medio + marco(195, 130) + marco(815, 185)),
                 actores=[(aparece(trish, 0.1, 0.2), None), (aparece(docs, 0.5, 0.3), None), (suelo, None), (co, enc)],
                 delante=electr, atmosfera=ceniza(11, 45),
                 rotulos=[rotulo("¿ELLA O 6 MÉDICOS?", 330, 62, caja=ORO, t=0.45)],
                 vineta=0.55, foco=(512, 800), t_foto=1.5)


def S012():
    """Detalle: la mano de Trish se suelta de la de Cole y las chispas se apagan."""
    uid, dur = "S012", DUR["S012"]
    fondo = cielo(uid + "c", "#070a18", "#121c36", "#22304e", 1100)
    fondo += atm.brillo(uid + "a", 260, 420, 520, 520, AZUL, 0.35) + ruinas(1650, 121, 300, 640, "#101628", densidad=0.03)
    cornisa_ = forma("M -140 -200 H 330 L 366 250 L 300 420 L -140 520 Z", "#2a3048", 12)
    cornisa_ += p_("M 40 -100 L 120 210 L 70 420 M 120 210 L 280 300", borde=7, color="#171b2c")
    # el brazo de Cole baja desde arriba a la izquierda
    cole_ = antebrazo((-30, 190), 118, (360, 540), 66, COLE.color)
    cole_ += antebrazo((300, 480), 70, (375, 556), 56, oscuro(COLE.color, 0.2))
    cole_ += mano_grande("abierta", 392, 570, 44, 1, 3.9, COLE.piel)
    trish_ = antebrazo((720, 1340), 66, (616, 796), 40, TRISH.piel)
    trish_ += antebrazo((760, 1520), 108, (700, 1220), 76, TRISH.color)
    trish_ += mano_grande("abierta", 622, 790, -126, -1, 3.5, TRISH.piel)
    baja = mueve(trish_, [0, 0.8, 1.1, 2.2, dur], ["-64 -86", "-56 -78", "-24 -34", "70 220", "100 330"], dur,
                 ["0.4 0 0.6 1", ARRANCA, "0.3 0.3 0.7 0.9", SUAVE])
    tira = mueve(cole_, [0, 0.9, 1.6], ["0 0", "-6 -6", "22 20"], dur, SUAVE)
    chispas_ = electrico(uid, 505, 690, 120, 122, AZUL, 8, 0.85)
    chispas_ = opaco(chispas_, [0, 0.9, 1.3, 2.0, 2.6], [1, 1, 0.55, 0.15, 0], dur)
    cae = ""
    rnd = random.Random(12)
    for i in range(16):
        x, y = rnd.uniform(400, 640), rnd.uniform(640, 760)
        cae += (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rnd.uniform(4, 9))}" fill="{CIAN}" opacity="0">'
                f'<animate attributeName="opacity" begin="{f(1.0 + i * 0.07)}s" dur="1.2s" fill="freeze" values="0;1;0"/>'
                f'<animate attributeName="cy" begin="{f(1.0 + i * 0.07)}s" dur="1.2s" fill="freeze" '
                f'calcMode="spline" keyTimes="0;1" keySplines="{ARRANCA}" values="{f(y)};{f(y + rnd.uniform(200, 380))}"/></circle>')
    return Plano(uid, dur, capas(fondo, cornisa_), actores=[(tira, None), (baja, None)], delante=chispas_ + cae,
                 atmosfera=ceniza(12, 40, "#8a98b8", 0.5)
                 + f'<rect x="-100" y="-100" width="1224" height="1736" fill="#05060f" opacity="0">'
                   f'{anima("opacity", [0, 2.2, dur], [0, 0, 0.45], dur)}</rect>',
                 vineta=0.7, foco=(505, 700), t_foto=2.0)


def S013():
    """General en el puente: la descarga azul de Cole vence a Kessler."""
    uid, dur = "S013", DUR["S013"]
    fondo = fondo_noche(uid, 900, 13, ("#0a1026", "#1d3560", "#4a6a8e"))
    fondo += puente(uid, 860, "#19203a", True, 1.0)
    medio = r(X0, 900, X1 - X0, 40, "#141a30") + forma(f"M {X0} 1100 H {X1} V 1700 H {X0} Z", "#3a4058", 10)
    medio += p_("M -140 1140 H 1170 M -140 1330 H 1170", borde=8, color="#23283c")
    medio += p_("M 80 1240 h 160 M 420 1240 h 160 M 760 1240 h 160", borde=12, color="#d8c46a", op=0.8)
    medio += coche_volcado(880, 1110, 0.5, "#4a5a74", 8) + llama(940, 1090, 0.6, 131)
    carga = POSES["punetazo"].con(brazo_a=((20, 40), (6, 80)), brazo_b=((20, -20), (30, 40)), torso=4)
    lanza = POSES["empujon"].con(brazo_a=((46, 60), (80, 40)), brazo_b=((66, 30), (88, 26)), torso=14,
                                 pierna_a=((8, -30), (6, -40)), pierna_b=((8, 36), (6, 4)))
    co = Actor(COLE, carga, Vista(giro=54), "determinacion", (0.5, 0), borde=CIAN, luz=1, parpadeos=(),
               claves=[(0.25, {}), (0.6, {"pose": lanza, "expresion": GRITO})])
    enc = Encuadre(260, 1230, 0.86)
    cae = POSES["caido"].con(torso=-34, brazo_a=((100, -10), (130, -6)), brazo_b=((70, -14), (96, -10)), mano_b="abierta")
    ke = Actor(KESSLER, POSES["decidido"], Vista(giro=-44), "furia", borde=CIAN, luz=-1, parpadeos=(),
               claves=[(0.65, {}), (1.1, {"pose": cae, "expresion": "dolor"})])
    enc_k = Encuadre(680, 1200, 0.8)
    kes = mueve(actor_svg(uid, 1, ke, enc_k, dur), [0, 0.65, 1.3, dur], ["-40 0", "-40 0", "60 -60", "76 -44"], dur,
                [SUAVE, LLEGA, SUAVE])
    bx, by = punto(co, enc, "mano_b")
    tx, ty = 708, 930
    desc = "".join(rayo(bx, by, tx + dx, ty + dy, 133 + i, AZUL, a, 46, 9, 0.24)
                   for i, (dx, dy, a) in enumerate(((0, 0, 30), (30, -70, 12), (20, 80, 12))))
    desc += electrico(uid + "i", tx, ty, 90, 137, CIAN, 8)
    mano = electrico_mano(uid, co, enc, "mano_a", 138, dur, (0.25, 0.6), 62) + electrico_mano(uid, co, enc, "mano_b", 139, dur, (0.25, 0.6), 62)
    esc_ = tiembla(f'<g>{actor_svg(uid, 0, co, enc, dur)}</g>' + kes + mano + aparece(desc, 0.6, 0.08), 0.6, 1.3, dur, 20)
    return Plano(uid, dur, capas(fondo, medio), actores=[(esc_, None)],
                 atmosfera=destello(0.62, "#dff6ff", 0.75, 0.6) + ceniza(13, 45, CIAN, 0.6),
                 vineta=0.5, foco=(540, 900), t_foto=1.4)


def S014():
    """Picado: Kessler tendido; sus recuerdos se desprenden como viñetas."""
    uid, dur = "S014", DUR["S014"]
    fondo = r(X0, -200, X1 - X0, H + 400, "#2b3148")
    fondo += p_("".join(f"M -140 {y} H 1170 " for y in range(60, 1700, 190)), borde=6, color="#1f2438")
    fondo += p_("M 60 1500 L 220 1180 L 170 1040 M 220 1180 L 330 1150 M 980 1340 L 820 1120 L 860 980", borde=7, color="#14182a")
    fondo += atm.brillo(uid + "a", 512, 960, 520, 520, "#7a2a44", 0.6)
    cab = busto(KESSLER, uid + "k", 512, 960, 1.72, [(0, "dolor", (0, -0.6)), (0.9, "dolor", (0, -0.8)),
                                                      (1.8, CERRADOS, (0, -0.4))], dur, ladeo=-14)
    # los tres recuerdos: el joven que huye, el gigante y ella
    huye = fijo(COLE.con(pelo=("rapado", "#77767e"), barba="completa", accesorios=()), POSES["correr"], 0, 0, 0.32,
                uid + "h", -50, "miedo")
    r1 = bestia(uid + "r1", 50, 150, 250) + en(-50, 118, huye)
    r2 = en(0, 150, fijo(TRISH, POSES["de_pie"], 0, 0, 0.36, uid + "t", 0, "feliz"))
    r3 = ruinas(130, 141, 90, 220, "#56627e", densidad=0.15, ancho=(50, 80), x0=-160, x1=160) + llama(-40, 130, 0.8, 142)
    vs = ""
    for i, (x, y, giro, dentro, col, t) in enumerate(((272, 500, -8, r1, "#7a2a2a", 0.3), (740, 440, 7, r2, "#8ab0d8", 0.75),
                                                      (760, 760, 11, r3, "#3a3050", 1.2))):
        v = vineta_recuerdo(f"{uid}{i}", x, y, 300 if i < 2 else 250, 300 if i < 2 else 220, giro, dentro, col)
        v = escala_en(x, y, v, [0, t, t + 0.5], ["0 0", "0 0", "1 1"], dur)
        vs += vaiven(mueve(v, [0, t, t + 0.6], [f"{512 - x} {900 - y}", f"{512 - x} {900 - y}", "0 0"], dur), 0, 12, 2.4, i * 0.6)
    ojos = opaco(electrico(uid + "o", 512, 950, 70, 143, ROJO, 5, 0.3, 0.6), [0, 0.6, 1.8], [0.9, 0.7, 0], dur)
    return Plano(uid, dur, capas(fondo), actores=[(cab, None)], delante=ojos + vs,
                 atmosfera=ceniza(14, 50, "#d8e0f4", 0.6),
                 vineta=0.65, foco=(512, 800), t_foto=2.2)


def S015():
    """Primer plano: la cara de Kessler se funde con la de Cole."""
    uid, dur = "S015", DUR["S015"]
    fondo = cielo(uid + "c", "#0a0f22", "#22305a", "#3a2a50", 1100)
    anillos = ""
    for i, (rad, col, sentido) in enumerate(((440, ROJO, 1), (520, AZUL, -1), (600, "#c8d0f0", 1))):
        anillos += (f'<g transform="translate(512 760)"><g>{ciclo("rotate", ["0", str(180 * sentido), str(360 * sentido)], 5 + i * 2, curvas="0 0 1 1")}'
                    f'<circle r="{rad}" fill="none" stroke="{col}" stroke-width="{20 - i * 4}" stroke-dasharray="190 90 40 70" opacity="0.55"/>'
                    f'</g></g>')
    medio = atm.brillo(uid + "h", 512, 760, 520, 600, CIAN, 0.35) + anillos
    s, cy = 2.9, 700
    viejo = busto(KESSLER, uid + "k", 512, cy, s, [(0, "neutral", (0, 0))], dur, parpadeo=((0.5,), dur))
    joven = busto(COLE, uid + "c", 512, cy, s, [(0, "neutral", (0, 0)), (1.6, "sorpresa", (0, 0))], dur)
    corte = (f'<clipPath id="{uid}w"><rect x="-200" y="-200" width="1424" height="200">'
             f'{anima("height", [0, 0.6, 1.0, 1.45, 2.2], [200, 200, 1005, 1035, 1900], dur)}</rect></clipPath>')
    funde = corte + f'<g clip-path="url(#{uid}w)">{joven}</g>'
    barrido = (f'<g transform="translate(0 0)">{transforma("translate", [0, 0.6, 1.0, 1.45, 2.2], ["0 -330", "0 -330", "0 475", "0 505", "0 1370"], dur)}'
               + rayo(150, 320, 880, 330, 151, CIAN, 14, 30, 9, 0.22) + "</g>")
    return Plano(uid, dur, capas(fondo, medio), actores=[(viejo + funde, None)], delante=opaco(barrido, [0, 0.55, 0.65, 2.1, 2.3], [0, 0, 1, 1, 0], dur),
                 atmosfera=destello(1.2, "#dff6ff", 0.4) + ceniza(15, 40, CIAN, 0.6),
                 rotulos=[rotulo("KESSLER = COLE", 300, 72, caja=ORO, t=1.0)],
                 vineta=0.55, foco=(512, 700), t_foto=1.25)


def S016():
    """Gran general: el futuro, con la Bestia en el horizonte y el Cole mayor huyendo."""
    uid, dur = "S016", DUR["S016"]
    fondo = cielo(uid + "c", "#1a0c18", "#6a2430", "#f08a3a", 960)
    giant = mueve(bestia(uid, 540, 1010, 620), [0, dur], ["0 26", "-14 -6"], dur, "0.3 0.2 0.7 0.8")
    medio = ruinas(1040, 161, 80, 280, "#2a1622", densidad=0.06, x0=X0, x1=340, borde=5)
    medio += ruinas(1040, 162, 80, 260, "#2a1622", densidad=0.06, x0=760, x1=X1, borde=5)
    medio += forma(f"M {X0} 1020 L 240 1000 L 460 1040 L 700 1000 L {X1} 1030 V 1700 H {X0} Z", "#1c101a", 9)
    medio += llama(150, 1080, 0.9, 161) + llama(880, 1110, 1.2, 162) + llama(420, 1050, 0.6, 163)
    viejo = COLE.con(pelo=("rapado", "#8a8890"), barba="completa", color="#3a3442", interior="#a88a3a", accesorios=("arrugas",))
    hx = Actor(viejo, POSES["correr"], Vista(giro=-48), "miedo", borde="#ffb060", luz=1, parpadeos=(),
               claves=[(i * 0.45, {"pose": POSES["correr"].espejo() if i % 2 else POSES["correr"]}) for i in range(1, 6)])
    enc = Encuadre(350, 1235, 0.46)
    huye = mueve(actor_svg(uid, 0, hx, enc, dur), [0, dur], ["110 -10", "-90 14"], dur, "0.3 0.2 0.7 0.8")
    cascotes = "".join(mueve(forma(f"M {x} {y} l 34 8 l -14 30 Z", "#3a2430", 5), [0, dur], ["0 -120", "-40 220"], dur, ARRANCA)
                       for x, y in ((180, 620), (330, 430), (820, 560), (720, 380)))
    return Plano(uid, dur, capas(fondo, giant + medio), actores=[(huye, None)], delante=cascotes,
                 atmosfera=ceniza(16, 90, "#ffb060", 0.8),
                 rotulos=[rotulo("EL FUTURO", 300, 84, caja="#c01824", color="#ffffff", t=0.25)],
                 vineta=0.55, foco=(540, 800), t_foto=1.5)


def S017():
    """Sobre el hombro: Kessler descarga energía roja sobre el Cole joven, que cae de rodillas."""
    uid, dur = "S017", DUR["S017"]
    fondo = cielo(uid + "c", "#100a1a", "#2e1a34", "#5a2a3c", 1100)
    fondo += ruinas(1080, 171, 260, 620, "#241a2e", densidad=0.05, borde=6)
    medio = r(X0, 1080, X1 - X0, 700, "#2a2438", 9) + atm.brillo(uid + "a", 660, 950, 380, 380, ROJO, 0.5)
    medio += columnas_humo(uid, [(900, 900)], "#3a2a40")
    pie = POSES["decidido"].con(torso=4)
    dobla = POSES["de_rodillas"].con(brazo_a=((40, 30), (-30, 100)), brazo_b=((50, 10), (20, 30)), mano_a="puno",
                                     mano_b="abierta", torso=20, cabeza_baja=-4, cabeza_ladeo=-13)
    co = Actor(COLE, pie, Vista(giro=-20), "determinacion", (-0.6, 0), borde="#ff6a70", luz=-1, parpadeos=(),
               claves=[(0.4, {}), (1.1, {"pose": dobla, "expresion": "dolor", "mirada": (-0.3, -0.3)}),
                       (1.6, {}), (2.0, {"pose": dobla.con(torso=12, cabeza_baja=-10), "expresion": GRITO})])
    enc = Encuadre(690, 1270, 1.0)
    apunta = POSES["senalar"].con(brazo_b=((72, 56), (96, 54)), mano_b="abierta", torso=6, cabeza_giro=18)
    ke = Actor(KESSLER, apunta, Vista(giro=146), "furia", borde="#ff5a60", luz=1, parpadeos=(), penumbra=0.18)
    enc_k = Encuadre(230, 1690, 1.55)
    mx, my = punto(ke, enc_k, "mano_b")
    cx, cy = punto(co, enc, "pecho")
    desc = (rayo(mx, my, cx, cy, 172, ROJO, 24, 48, 9, 0.22) + rayo(mx, my, cx + 30, cy - 80, 173, ROJO, 10, 40, 8, 0.3)
            + electrico(uid + "i", cx, cy, 100, 174, ROJO, 8, 0.6))
    mano = electrico(uid + "m", mx, my, 66, 175, ROJO, 6)
    return Plano(uid, dur, capas(fondo, medio), actores=[(co, enc), (ke, enc_k)],
                 delante=aparece(desc, 0.35, 0.1) + mano,
                 atmosfera=destello(0.4, "#ff7a7a", 0.45) + destello(1.8, "#ff7a7a", 0.3) + ceniza(17, 40, "#ff9a9a", 0.6),
                 vineta=0.6, foco=(620, 850), t_foto=1.7)


def S018():
    """Primer plano: Cole alza la vista, preparado; el azul le enciende la cara."""
    uid, dur = "S018", DUR["S018"]
    fondo = cielo(uid + "c", "#08102a", "#16386a", "#2a5a8a", 1100)
    fondo += atm.brillo(uid + "a", 512, 760, 620, 700, AZUL, 0.65)
    lineas = "".join(f"M {f(512 + 420 * math.cos(a))} {f(760 + 420 * math.sin(a))} L {f(512 + 900 * math.cos(a))} {f(760 + 900 * math.sin(a))} "
                     for a in (i * math.tau / 22 for i in range(22)))
    medio = parpadea(p_(lineas, borde=12, color=CIAN, op=0.45), 0.3, "1;0.5;0.85")
    cab = busto(COLE, uid + "c", 512, 730, 3.0, [(0, CERRADOS, (0, 0.6)), (0.35, CERRADOS, (0, 0.6)),
                                                  (0.85, "determinacion", (0, 0))], dur, ladeo=0, luz=1)
    sube = mueve(cab, [0, 0.35, 1.0], ["0 80", "0 74", "0 0"], dur)
    arcos = (rayo(130, 1240, 190, 620, 181, AZUL, 16, 40) + rayo(894, 1260, 850, 560, 182, AZUL, 16, 40)
             + rayo(190, 620, 330, 380, 183, AZUL, 9, 30, 5) + rayo(850, 560, 700, 360, 184, AZUL, 9, 30, 5)
             + electrico(uid + "i", 150, 1180, 90, 185) + electrico(uid + "d", 880, 1190, 90, 186))
    return Plano(uid, dur, capas(fondo, medio), actores=[(sube, None)], delante=aparece(arcos, 0.6, 0.2),
                 atmosfera=destello(0.85, "#dff6ff", 0.45) + ceniza(18, 50, CIAN, 0.7),
                 rotulos=[rotulo("PREPARADO", 300, 88, caja=ORO, t=0.9)],
                 vineta=0.55, foco=(512, 700), t_foto=2.0)


def S019():
    """Americano: Cole lo comprende entre sus recuerdos; detrás asoma la Bestia."""
    uid, dur = "S019", DUR["S019"]
    fondo = cielo(uid + "c", "#0c1228", "#25365c", "#56607e", 1000)
    rojo_ = (f'<g opacity="0">{anima("opacity", [0, 2.3, 3.2], [0, 0, 1], dur)}'
             + cielo(uid + "r", "#1a0a16", "#6a2430", "#e8763a", 1000) + "</g>")
    giant = mueve(bestia(uid, 560, 1500, 900), [0, 2.3, 3.9], ["0 560", "0 560", "0 0"], dur, SUAVE)
    medio = ruinas(1080, 191, 100, 340, "#1c2440", densidad=0.08, x0=X0, x1=360, borde=6)
    medio += ruinas(1080, 192, 100, 320, "#1c2440", densidad=0.08, x0=760, x1=X1, borde=6)
    medio += forma(f"M {X0} 1090 L 300 1060 L 700 1100 L {X1} 1060 V 1700 H {X0} Z", "#141a2e", 9)
    r1 = atm.brillo(uid + "x1", 0, 0, 120, 120, "#ffffff", 1) + onda(0, 0, 10, 120, 0.4, 0.8, CIAN, 16) + ruinas(96, 193, 50, 130, "#222a44", ancho=(40, 60), x0=-120, x1=120)
    r2 = antebrazo((-110, -96), 34, (-20, -22), 20, COLE.color, 6) + mano_grande("abierta", -14, -18, 40, 1, 1.2, COLE.piel, 6) \
        + antebrazo((110, 112), 34, (44, 44), 20, TRISH.color, 6) + mano_grande("abierta", 38, 38, -132, -1, 1.1, TRISH.piel, 6)
    r3 = busto(KESSLER, uid + "v3", 0, -4, 0.72, [(0, SONRISA_FRIA, (0, 0))], dur, o=5)
    vs = ""
    for i, (x, y, giro, dentro, col, t) in enumerate(((212, 560, -9, r1, "#1c4a7a", 0.2), (826, 540, 9, r2, "#2a3050", 0.6),
                                                      (512, 290, 2, r3, "#5a1c2c", 1.3))):
        w, h = (230, 230) if i < 2 else (240, 210)
        v = vineta_recuerdo(f"{uid}{i}", x, y, w, h, giro, dentro, col)
        v = escala_en(x, y, v, [0, t, t + 0.45], ["0 0", "0 0", "1 1"], dur)
        vs += vaiven(v, 0, 10, 2.6, i * 0.7)
    hilos = aparece(rayo(280, 500, 440, 320, 194, ROJO, 8, 18, 6) + rayo(750, 480, 590, 320, 195, ROJO, 8, 18, 6), 1.7, 0.2)
    vs = opaco(hilos + vs, [0, 3.3, 4.2], [1, 1, 0], dur)
    base = POSES["de_pie"].con(cabeza_baja=14, brazo_a=((14, 6), (8, 14)), brazo_b=((14, 6), (8, 14)))
    ve = POSES["de_pie"].con(brazo_a=((30, 40), (-24, 108)), brazo_b=((18, 8), (10, 16)), mano_a="abierta",
                             cabeza_baja=-8, cabeza_ladeo=-6)
    gira = ve.con(cabeza_giro=64, cabeza_baja=-10, brazo_a=((14, 6), (8, 14)))
    co = Actor(COLE, base, Vista(giro=-6), "tristeza", (0, 0.5), borde="#ff9a6a", luz=1, parpadeos=(0.9,),
               claves=[(0.8, {}), (1.5, {"pose": ve, "expresion": "sorpresa", "mirada": (0, -0.6)}), (2.6, {}),
                       (3.2, {"pose": gira, "expresion": "miedo", "mirada": (0.9, -0.2)})])
    enc = poner(co, 420, 750, 1.14)
    return Plano(uid, dur, capas(fondo + rojo_, giant + medio), actores=[(co, enc)], delante=vs,
                 atmosfera=destello(2.4, "#ff9a4a", 0.35) + ceniza(19, 60),
                 rotulos=[rotulo("FUE ÉL", 480, 76, caja="#c01824", color="#ffffff", t=1.9)],
                 vineta=0.55, foco=(500, 700), t_foto=3.3)


def S020():
    """Gran general: la Bestia avanza hacia la ciudad y Cole la espera en el puente."""
    uid, dur = "S020", DUR["S020"]
    fondo = cielo(uid + "c", "#120a1a", "#4a1c30", "#d8662e", 960)
    acerca = escala_en(512, 960, bestia(uid, 512, 970, 500), [0, dur], ["0.78 0.78", "1.34 1.34"], dur, "0.3 0.1 0.7 0.9")
    medio = ruinas(1000, 201, 60, 190, "#3a2030", densidad=0.12, x0=X0, x1=X1, ancho=(60, 100))
    medio += r(X0, 996, X1 - X0, 700, "#1a1220", 0) + puente(uid, 1050, "#150f1e", True, 0.62)
    medio += forma(f"M 330 1094 L 694 1094 L 1040 1700 L -20 1700 Z", "#241a2a", 9)
    medio += p_("M 512 1110 V 1150 M 512 1200 V 1270 M 512 1340 V 1450", borde=13, color="#d8c46a", op=0.7)
    co = Actor(COLE, POSES["decidido"].con(cabeza_baja=-8), Vista(giro=180), "determinacion", borde="#ffb060", luz=1,
               parpadeos=(), claves=[(1.6, {}), (2.5, {"pose": POSES["decidido"].con(
                   brazo_a=((34, 0), (24, 8)), brazo_b=((34, 0), (24, 8)), cabeza_baja=-4,
                   pierna_a=((14, 0), (10, 0)), pierna_b=((14, 0), (10, 0)))})])
    enc = Encuadre(512, 1330, 0.6)
    manos_ = (electrico_mano(uid, co, enc, "mano_a", 202, dur, (1.6, 2.5), 52)
              + electrico_mano(uid, co, enc, "mano_b", 203, dur, (1.6, 2.5), 52))
    halo = atm.brillo(uid + "h", 512, 1130, 210, 260, AZUL, 0.55)
    return Plano(uid, dur, capas(fondo, acerca + medio), actores=[(halo, None), (co, enc)], delante=manos_,
                 atmosfera=destello(0.2, "#ff9a4a", 0.35) + ceniza(20, 90, "#ffb060", 0.8),
                 rotulos=[rotulo("¿TÚ LO HARÍAS?", 300, 80, caja=ORO, t=1.6)],
                 vineta=0.55, foco=(512, 800), t_foto=3.2)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

def hoja_personaje(nombre):
    """Retrato de cuerpo entero sobre fondo liso, con el nombre."""
    uid = "hoja" + nombre
    cab = (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" '
           f'height="{H}" viewBox="0 0 {W} {H}">')
    if nombre == "bestia":
        return (cab + r(0, 0, W, H, "#3a2430") + bestia(uid, 512, 1270, 960)
                + texto(512, 1410, "LA BESTIA", 66, "#ffffff", 12) + "</svg>")
    p, pose, expr, t, fondo = {
        "cole": (COLE, POSES["decidido"].con(brazo_a=((26, 10), (30, 40)), mano_a="abierta"), "determinacion",
                 "COLE MACGRATH", "#dfe8f4"),
        "kessler": (KESSLER, POSES["decidido"], SONRISA_FRIA, "KESSLER", "#efe0e2"),
        "trish": (TRISH, POSES["de_pie"].con(brazo_b=((14, 20), (-30, 90))), "feliz", "TRISH", "#f4eede"),
        "zeke": (ZEKE, POSES["de_pie"].con(brazo_b=((34, 20), (70, 70)), mano_b="abierta"), "feliz", "ZEKE", "#e4f0e4"),
    }[nombre]
    cuerpo = f'<ellipse cx="512" cy="1292" rx="260" ry="30" fill="#05040f" opacity="0.18"/>'
    cuerpo += fijo(p, pose, 512, 1290, 1.4, uid, 8, expr)
    if nombre == "cole":
        e = rig.Esqueleto(p, pose, Vista(giro=8))
        for i, n in enumerate("ab"):
            x, y = e.marca("mano_" + n)
            cuerpo += electrico(uid, 512 + x * 1.4, 1290 + y * 1.4, 66, 210 + i)
    return cab + r(0, 0, W, H, fondo) + cuerpo + texto(512, 1420, t, 62, "#1c2746") + "</svg>"


HOJAS = ("cole", "kessler", "trish", "zeke", "bestia")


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
            svg.write_text(aligerar(plano.svg()), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{k}.png", plano.foto())
            print(k, "ok", svg.stat().st_size // 1024, "KB", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(hoja_personaje(k), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 0.4)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=400)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
