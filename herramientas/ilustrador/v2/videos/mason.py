"""
«Call of Duty Black Ops: la historia de Alex Mason»: 21 planos verticales y las
hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/mason.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/mason.py S003 reznov   # algo suelto

Salida: data/ilustraciones/call_of_duty_black_ops_la_historia_de_mason/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Paleta de Guerra Fría (gris, verde militar, azul) con acentos rojos. El motivo
que se repite son los números: flotan, parpadean y llenan las pantallas. El
giro reutiliza a propósito el plano de la misión (S014 → S015) para que
Reznov se desvanezca y Mason se quede solo en el mismo encuadre.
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
                     transforma, ciclo, LLEGA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "call_of_duty_black_ops_la_historia_de_mason"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-30" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, X1 = esc.X0, esc.X1

ROJO = "#c8252f"
VERDE = "#4d5a38"
FOSFORO = "#8dffa8"


# ================================================================ reparto

MASON = Personaje("mason", piel="#e8b795", pelo=("corto", "#5a3a22"), ojos="#3f6f8f", superior="militar",
                  color="#5c6842", interior="#3c4330", pantalon="#3d4436", zapatos="#1d1812",
                  mandibula="cuadrada", corpulencia=1.06, barba="sombra", accesorios=("ojeras", "chaleco"))
MASON_PRESO = MASON.con(superior="abrigo", color="#75726b", interior="#4a4844", pantalon="#54524d",
                        accesorios=("ojeras", "numero_preso"))
MASON_SILLA = MASON.con(superior="camiseta", color="#8b8e86", accesorios=("ojeras",))
REZNOV = Personaje("reznov", piel="#dca98a", pelo=("corto", "#9a9a98"), ojos="#4a6478", superior="abrigo",
                   color="#4f4a35", interior="#35322a", pantalon="#3a3629", zapatos="#17130f",
                   mandibula="cuadrada", corpulencia=1.14, barba="completa", accesorios=("ushanka", "gaban"))
DRAGOVICH = Personaje("dragovich", piel="#e3c0ab", pelo=("engominado", "#c4c6cc"), ojos="#55463a",
                      superior="militar", color="#3f4b3a", interior="#e9e6dc", pantalon="#333d31",
                      zapatos="#0f0d0c", mandibula="cuadrada", corpulencia=1.12,
                      accesorios=("ojo_cristal", "medallas"))
INTERROGADOR = Personaje("interrogador", piel="#c99a80", pelo=("raya", "#1c1612"), ojos="#2a2420",
                         superior="traje", color="#2a2d38", interior="#c9ccd4", corbata="#15151a",
                         pantalon="#23252f", zapatos="#0d0c10", corpulencia=1.1)
SOLDADO = Personaje("soldado", piel="#b9855f", pelo=("corto", "#1d1410"), ojos="#2a1d14", superior="militar",
                    color="#57603a", interior="#3a4028", pantalon="#424a2e", zapatos="#1a150e",
                    barba="sombra", accesorios=("gorra_verde",))


# ---------------------------------------------------------------- rasgos que la librería no trae

_accesorios_base = cara._accesorios
_torso_base = rig._torso


def _accesorios(p, psi, o):
    extra = []
    s = math.sin(psi)
    ac = p.accesorios
    if "ojo_cristal" in ac:
        x, k, vis = cara._proy(0.43, psi, 85 - 12 * abs(s))
        extra.append(N("circle", cx=x, cy=-4, r=11.5, fill="#cfeaf2", stroke="#5d8190",
                       stroke_width=o * 0.55, opacity=vis))
        extra.append(N("circle", cx=x, cy=-4, r=3.2, fill="#7fa6b5", opacity=vis))
        extra.append(N("circle", cx=x - 4, cy=-9, r=3.6, fill="#ffffff", opacity=vis))
        extra.append(N("path", d=f"M {f(x + 6 * k)} -62 L {f(x + 1 * k)} -40 M {f(x - 2 * k)} 22 L {f(x - 9 * k)} 52",
                       fill="none", stroke="#a4584e", stroke_width=o * 1.1, stroke_linecap="round", opacity=vis))
    if "ushanka" in ac:
        piel_, forro = "#4b3a2c", "#8d7a62"
        for lado in (-1, 1):
            x = lado * 100 - 18 * s
            extra.append(N("path", d=f"M {f(x - 22)} -66 C {f(x - 34)} -10 {f(x - 24 + lado * 8)} 46 {f(x + lado * 6)} 52 "
                                     f"C {f(x + 28 + lado * 8)} 46 {f(x + 32)} -10 {f(x + 22)} -66 Z",
                           fill=forro, stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        extra.append(N("path", d="M -112 -62 C -128 -178 128 -178 112 -62 Q 0 -92 -112 -62 Z", fill=piel_,
                       stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
        extra.append(N("path", d="M -116 -62 Q 0 -112 116 -62 L 108 -98 Q 0 -142 -108 -98 Z", fill=forro,
                       stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        x = 34 * s
        extra.append(N("path", d=f"M {f(x)} -132 l 7 15 l 16 1 l -12 11 l 4 16 l -15 -9 l -15 9 l 4 -16 l -12 -11 l 16 -1 Z",
                       fill=ROJO, stroke=TINTA, stroke_width=o * 0.6, stroke_linejoin="round",
                       opacity=1 if math.cos(psi) > 0.2 else 0))
    if "gorra_verde" in ac:
        extra.append(N("path", d="M -110 -52 L -96 -124 Q 0 -146 96 -124 L 110 -52 Q 0 -80 -110 -52 Z",
                       fill="#4a5230", stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(-60 + 70 * s)} -62 Q {f(110 * s)} -82 {f(60 + 70 * s)} -62 "
                                 f"Q {f(100 * s)} -36 {f(-60 + 70 * s)} -62 Z", fill="#333a20",
                       stroke=TINTA, stroke_width=o))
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
        for lado in (-1, 1):
            forma([(lado * 66, 176), (lado * 30, 182), (lado * 9, 118), (lado * 7, 6), (lado * 66, 4),
                   (lado * 60, 90)], "#8a7a52")
            forma([(lado * 17, 86), (lado * 58, 86), (lado * 58, 40), (lado * 17, 40)], "#6e6040", 56, 0.6)
            forma([(lado * 17, 90), (lado * 58, 90), (lado * 58, 74), (lado * 17, 74)], "#9d8d63", 58, 0.5)
            forma([(lado * 24, 156), (lado * 52, 156), (lado * 52, 124), (lado * 24, 124)], "#6e6040", 56, 0.5)
        forma([(-68, 16), (68, 16), (68, -6), (-68, -6)], "#2b241a", 56, 0.6)
        forma([(-13, 18), (13, 18), (13, -8), (-13, -8)], "#b8a26a", 60, 0.5)
    if "numero_preso" in ac:
        forma([(12, 140), (62, 140), (62, 108), (12, 108)], "#d9d4c4", 56, 0.5)
        for i, x in enumerate((20, 30, 40, 50)):
            forma([(x, 132 - i % 2 * 6), (x + 5, 132 - i % 2 * 6), (x + 5, 115), (x, 115)], TINTA, 58, 0)
    if "gaban" in ac:
        forma([(-66, 20), (66, 20), (96, -150), (8, -156), (0, -40), (-8, -156), (-96, -150)], p.color, 30, 1.1, 1)
        forma([(-68, 26), (68, 26), (68, 2), (-68, 2)], "#241b12", 54, 0.6, 1)
        forma([(-14, 27), (14, 27), (14, 1), (-14, 1)], "#c9a24a", 60, 0.5)
        for lado in (-1, 1):
            forma([(lado * 30, 190), (lado * 66, 182), (lado * 40, 150), (lado * 20, 166)], ROJO, 52, 0.5)
            for y in (130, 90, 54):
                forma([(lado * 22 - 6, y), (lado * 22, y + 6), (lado * 22 + 6, y), (lado * 22, y - 6)],
                      "#c9a24a", 56, 0.4)
    if "medallas" in ac:
        for lado in (-1, 1):
            forma([(lado * 44, 190), (lado * 92, 176), (lado * 90, 158), (lado * 46, 170)], "#e0b23c", 30, 0.7, 1)
            forma([(lado * 14, 194), (lado * 34, 188), (lado * 22, 160), (lado * 8, 174)], ROJO, 56, 0.5)
        for fila, y in enumerate((142, 108)):
            for i, x in enumerate((-64, -42, -20)):
                forma([(x, y), (x + 16, y), (x + 16, y - 9), (x, y - 9)],
                      (ROJO, "#3f6fae", "#e0b23c")[(i + fila) % 3], 56, 0.4)
                forma([(x + 2, y - 14), (x + 8, y - 11), (x + 14, y - 14), (x + 14, y - 24), (x + 8, y - 28),
                       (x + 2, y - 24)], "#f0c85a", 58, 0.4)
        forma([(34, 124), (42, 110), (58, 108), (46, 98), (50, 82), (34, 92), (18, 82), (22, 98), (10, 108),
               (26, 110)], "#f0c85a", 58, 0.5)
        forma([(-68, 20), (68, 20), (68, -2), (-68, -2)], "#1b140e", 56, 0.6, 1)
        forma([(-15, 21), (15, 21), (15, -3), (-15, -3)], "#e0b23c", 62, 0.5)
    return G(*capas)


cara._accesorios = _accesorios
rig._torso = _torso


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({f(s)})">{contenido}</g>'


def entra(t, dx, dy, dur, largo=0.55):
    return transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, LLEGA)


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4, desde=1):
    return (f'<g opacity="{desde}"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="{desde};0"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.7, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, mas="", fuente="Arial Black, Arial"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{fuente}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}{mas}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1):
    """Figurante sin gesto: respira poco y no necesita claves."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    return en(x, y, escribir([rig.figura(e, expr, mirada, uid, o, luz, None, None, False)]), s)


def vivo(uid, actor, enc, dur):
    """El SVG animado de un actor, para envolverlo (fundidos, recortes, tintes)."""
    return Plano(uid, dur)._actor(0, actor, enc)


def _matriz(svg, uid, m):
    return (f'<defs><filter id="{uid}" x="-30%" y="-30%" width="160%" height="160%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter></defs>'
            f'<g filter="url(#{uid})">{svg}</g>')


def silueta(svg, uid, color="#0c0c18"):
    v = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return _matriz(svg, uid + "sil", " ".join(f"0 0 0 0 {c:.3f}" for c in v) + " 0 0 0 1 0")


def fantasma(svg, uid):
    """El color de lo que no está: azul lavado, casi sin contraste."""
    return _matriz(svg, uid + "fan", "0.25 0.35 0.1 0 0.12  0.25 0.45 0.1 0 0.2  0.25 0.4 0.3 0 0.3  0 0 0 1 0")


def oscurecer(svg, uid, k=0.55):
    return _matriz(svg, uid + "osc", f"{k} 0 0 0 0  0 {k} 0 0 0  0 0 {k} 0 0.07  0 0 0 1 0")


def vaiven(dx=6, dy=4, periodo=1.6, fase=0.0):
    return ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0", f"{-dx} {-dy}", "0 0"], periodo, fase)


MONO = "Courier New, Courier, monospace"


def numeros(semilla, n, x0, x1, y0, y1, color=FOSFORO, tam=(40, 84), op=0.9, t0=0.0, escalon=0.0, evitar=None):
    """Dígitos sueltos que cambian, parpadean y flotan. `evitar` = (x0, y0, x1, y1)."""
    rnd = random.Random(semilla)
    out, hechos = "", []
    for _ in range(n * 30):
        if len(hechos) >= n:
            break
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        t = rnd.uniform(*tam)
        if evitar and evitar[0] < x < evitar[2] and evitar[1] < y < evitar[3]:
            continue
        if any(abs(x - a) < (t + b) * 0.5 and abs(y - c) < (t + b) * 0.55 for a, c, b in hechos):
            continue
        hechos.append((x, y, t))
        per = rnd.uniform(0.35, 0.8)
        cifras, fase = "", rnd.random()
        for k in range(3):
            vals = ";".join("1" if j == k else "0" for j in range(3))
            cifras += (f'<text text-anchor="middle" font-family="{MONO}" font-weight="700" font-size="{f(t)}" '
                       f'fill="{color}" opacity="{1 if k == 0 else 0}">{rnd.randint(0, 9)}'
                       f'<animate attributeName="opacity" dur="{f(per)}s" begin="{f(-fase)}s" '
                       f'repeatCount="indefinite" calcMode="discrete" values="{vals}"/></text>')
        cuerpo = (f'<g transform="translate({f(x)} {f(y)})"><g>'
                  f'{ciclo("translate", ["0 0", "0 -16", "0 0"], rnd.uniform(2, 3.4), rnd.random() * 2)}'
                  f'<g opacity="{f(op * rnd.uniform(0.55, 1))}">{cifras}</g></g></g>')
        out += aparece(cuerpo, t0 + escalon * len(hechos), 0.18) if (t0 or escalon) else cuerpo
    return out


def pantalla(uid, x, y, w, h, semilla, color=FOSFORO, filas=5, cols=6, apaga=None):
    """Monitor de tubo lleno de cifras que se refrescan."""
    rnd = random.Random(semilla)
    tam = min(h / (filas + 0.6), w / (cols * 0.72))
    lienzos = ""
    for k in range(3):
        cifras = "".join(
            f'<text x="{f(x + w / 2)}" y="{f(y + (i + 1) * h / (filas + 0.6))}" text-anchor="middle" '
            f'font-family="{MONO}" font-weight="700" font-size="{f(tam)}" fill="{color}">'
            f'{" ".join(str(rnd.randint(0, 9)) for _ in range(max(2, cols // 2 + 1)))}</text>'
            for i in range(filas))
        vals = ";".join("1" if j == k else "0" for j in range(3))
        lienzos += (f'<g opacity="{1 if k == 0 else 0}">{cifras}<animate attributeName="opacity" dur="0.9s" '
                    f'repeatCount="indefinite" calcMode="discrete" values="{vals}"/></g>')
    if apaga is not None:
        lienzos = se_va(lienzos, apaga, 0.15)
    return (r(x - 16, y - 16, w + 32, h + 32, "#2b2f38", 8, 18) + r(x, y, w, h, "#07170f", 5, 10)
            + atm.brillo(uid, x + w / 2, y + h / 2, w * 0.8, h * 0.8, color, 0.2) + lienzos)


def nieve(semilla, n=80, r0=3, r1=8, op=0.85, vel=150):
    rnd = random.Random(semilla)
    periodo = H + 100
    out = ""
    for capa in range(2):
        pts = ""
        for _ in range(n // 2):
            x, y, rad = rnd.uniform(-200, W + 100), rnd.uniform(0, periodo), rnd.uniform(r0, r1)
            for yy, xx in ((y - 50, x), (y - 50 - periodo, x - 140)):
                pts += f'<circle cx="{f(xx)}" cy="{f(yy)}" r="{f(rad)}"/>'
        dur = periodo / (vel * (1 + capa * 0.7))
        out += (f'<g fill="#eef4ff" opacity="{f(op - capa * 0.2)}">{pts}<animateTransform attributeName="transform" '
                f'type="translate" dur="{f(dur)}s" repeatCount="indefinite" values="0 0;140 {periodo}"/></g>')
    return out


def estrellas(semilla, n, y1):
    rnd = random.Random(semilla)
    return "".join(circ(rnd.uniform(0, W), rnd.uniform(-40, y1), rnd.uniform(1, 2.6), "#f4f1e0",
                        extra=f'<animate attributeName="opacity" dur="{rnd.uniform(1.4, 3):.1f}s" '
                              'repeatCount="indefinite" values="0.9;0.2;0.9"/>') for _ in range(n))


def alambrada(y, alto=300, x0=X0, x1=X1, color="#1b1f2b"):
    out = ""
    for x in range(int(x0), int(x1) + 1, 190):
        out += p_(f"M {x} {y} v {-alto} q 0 -30 34 -46", borde=17, color=color)
    for i in range(5):
        yy = y - 40 - i * (alto - 60) / 4
        out += p_(f"M {x0} {yy} " + "q 95 18 190 0 " * (int((x1 - x0) / 190) + 1), borde=5, color=color)
        for x in range(int(x0) + 45, int(x1), 74):
            out += p_(f"M {x - 9} {yy - 4} l 18 22 M {x + 9} {yy - 4} l -18 22", borde=4, color=color)
    return out


def torre(uid, x, base, s=1.0, foco=1):
    out = (p_("M -70 0 L -44 -360 M 70 0 L 44 -360 M -62 -110 L 52 -250 M 62 -110 L -52 -250", borde=15,
              color="#222636")
           + r(-78, -460, 156, 110, "#30374a", 8) + r(-50, -434, 100, 48, "#ffd98a", 6)
           + p_("M -98 -458 L 0 -520 L 98 -458 Z", "#dfe6f2", 8))
    haz = (f'<g transform="translate(0 -405)"><g>'
           f'{ciclo("rotate", [str(18 * foco), str(52 * foco), str(18 * foco)], 3.6)}'
           f'<path d="M 0 0 L -130 820 L 130 820 Z" fill="#fff2c0" opacity="0.16"/></g></g>')
    return en(x, base, out + haz, s)


def gulag(uid, hz=880, semilla=12, cerca=True):
    f_ = (grad(f"{uid}cielo", [(0, "#1a2135"), (0.6, "#47546e"), (1, "#8d9bb0")])
          + r(X0, -200, X1 - X0, hz + 220, f"url(#{uid}cielo)")
          + p_(f"M {X0} {hz - 90} L 90 {hz - 260} L 240 {hz - 120} L 420 {hz - 300} L 640 {hz - 110} "
               f"L 800 {hz - 230} L {X1} {hz - 80} L {X1} {hz} L {X0} {hz} Z", "#59667f"))
    m = ""
    for x, w, h in ((-60, 330, 150), (330, 260, 120), (760, 340, 165)):
        m += (r(x, hz - h, w, h + 20, "#3a3538", 7)
              + p_(f"M {x - 26} {hz - h} L {x + w / 2} {hz - h - 80} L {x + w + 26} {hz - h} Z", "#dfe6f2", 8))
        for i in range(3):
            m += r(x + 36 + i * (w - 100) / 2, hz - h + 40, 34, 40, "#ffcf7a" if (i + x) % 2 == 0 else "#1c1a26", 5)
    m += torre(uid, 660, hz + 10, 0.9)
    m += (p_(f"M {X0} {hz} Q 300 {hz - 34} 560 {hz + 6} Q 820 {hz + 40} {X1} {hz - 6} L {X1} {H + 160} "
             f"L {X0} {H + 160} Z", "#c9d4e6", 6)
          + p_(f"M {X0} {hz + 250} Q 400 {hz + 190} {X1} {hz + 280} L {X1} {H + 160} L {X0} {H + 160} Z", "#a9b7d0", 5))
    if cerca:
        m += alambrada(hz + 60, 260)
    return esc.Capas(f_, m, "")


def palmera(x, y, h, s=1.0, color="#0b1a22"):
    out = p_(f"M {x} {y} q {30 * s} {-h * 0.55} {8 * s} {-h}", borde=34 * s, color=color)
    cx, cy = x + 8 * s, y - h
    hojas = ""
    for dx, dy in ((-200, 40), (-150, -70), (-30, -120), (110, -90), (200, 10), (120, 90), (-110, 110)):
        dx, dy = dx * s, dy * s
        hojas += p_(f"M {cx} {cy} Q {cx + dx * 0.55} {cy + dy - 70 * s} {cx + dx} {cy + dy} "
                    f"Q {cx + dx * 0.45} {cy + dy * 0.45 - 10 * s} {cx} {cy} Z", color)
    return out + f'<g transform="translate({f(cx)} {f(cy)})"><g>{ciclo("rotate", ["-2", "3", "-2"], 2.8)}<g transform="translate({f(-cx)} {f(-cy)})">{hojas}</g></g></g>'


def playa(uid, hz=860):
    f_ = (grad(f"{uid}cielo", [(0, "#07102a"), (0.7, "#1d3b62"), (1, "#5b6f8a")])
          + r(X0, -200, X1 - X0, hz + 210, f"url(#{uid}cielo)") + estrellas(8, 40, hz * 0.55)
          + atm.brillo(uid, 800, 420, 200, 200, "#cfe0ff", 0.5) + circ(800, 420, 60, "#f1efdc"))
    m = (r(X0, hz, X1 - X0, 130, "#12284a", 5)
         + p_(f"M {X0} {hz + 120} Q 420 {hz + 70} {X1} {hz + 140} L {X1} {H + 160} L {X0} {H + 160} Z", "#6d6450", 6))
    for i in range(16):
        x, y = 60 + i * 67 % 900, hz + 24 + i * 31 % 80
        m += (f'<path d="M {x} {y} h 46" stroke="#8fb4e0" stroke-width="5" stroke-linecap="round" opacity="0.6">'
              f'{ciclo("translate", ["0 0", "24 0", "0 0"], 1.6 + i % 4 * 0.3)}</path>')
    m += palmera(80, hz + 150, 560) + palmera(985, hz + 130, 420, 0.8)
    for x in (300, 880):
        m += atm.humo(uid, x, hz + 100, "#98a2b4", 7, 520, 3.4, 1.6)
    return esc.Capas(f_, m, "")


def cuarto(uid, hz=820, pared="#3d4650", suelo="#24262e", pantallas=True, color=FOSFORO, apaga=None, semilla=3):
    """Sala desnuda con una pared de monitores."""
    f_ = esc._habitacion(uid, hz, pared, suelo, oscuro(pared, 0.45))
    for x in range(-100, 1150, 210):
        f_ += p_(f"M {x} -100 V {hz + 160}", borde=6, color=oscuro(pared, 0.4), op=0.7)
    m = ""
    if pantallas:
        k = 0
        for fy in (hz - 560, hz - 330, hz - 100):
            for x in (80, 340, 600, 860):
                if fy == hz - 100 and x in (340, 600):
                    continue
                k += 1
                m += pantalla(f"{uid}p{k}", x - 20, fy, 190, 160, semilla + k, color, 4, 6, apaga)
    return esc.Capas(f_, m, "")


def lampara(uid, x, y, ancho=330, alto=720):
    return (f'<g transform="translate({x} -100)"><g>{ciclo("rotate", ["-3", "3", "-3"], 3.2)}'
            + p_(f"M 0 0 V {y + 100}", borde=8)
            + p_(f"M -66 {y + 160} Q 0 {y + 60} 66 {y + 160} Z", "#2c3a33", 8)
            + p_(f"M -60 {y + 162} L {-ancho} {y + 100 + alto} L {ancho} {y + 100 + alto} L 60 {y + 162} Z",
                 "#fff0c0", op=0.13)
            + atm.brillo(uid, 0, y + 170, 110, 80, "#fff0c0", 0.9)
            + "</g></g>")


def mira(x, y, rad, t, color=ROJO):
    """Retícula que se cierra sobre un objetivo."""
    d = (f"M {-rad} 0 h {rad * 0.55} M {rad} 0 h {-rad * 0.55} M 0 {-rad} v {rad * 0.55} M 0 {rad} v {-rad * 0.55}")
    cuerpo = (f'<circle r="{rad * 0.78}" fill="none" stroke="{TINTA}" stroke-width="22"/>'
              f'<circle r="{rad * 0.78}" fill="none" stroke="{color}" stroke-width="12"/>'
              + p_(d, borde=22) + p_(d, borde=12, color=color))
    escala = transforma("scale", [0, t, t + 0.5], ["2.4", "2.4", "1"], 10, LLEGA)
    return en(x, y, aparece(g(cuerpo, escala), t, 0.15))


def cara_dragovich(uid, x, y, s, expr="desprecio"):
    """Retrato de Dragovich para fotos y expedientes (solo busto)."""
    cid = f"{uid}marco"
    fig = fijo(DRAGOVICH, POSES["de_pie"], 0, 560, 1.0, uid, 0, expr)
    return en(x, y, f'<clipPath id="{cid}"><rect x="-150" y="-180" width="300" height="340"/></clipPath>'
                    f'{r(-150, -180, 300, 340, "#b9ad8c", 0)}<g clip-path="url(#{cid})">{fig}</g>'
                    f'{r(-150, -180, 300, 340, "none", 9)}', s)


def foto(x, y, s, giro, contenido, pie=""):
    cuerpo = r(-180, -215, 360, 470, "#efe9da", 8, 8) + contenido
    if pie:
        cuerpo += texto(0, 224, pie, 34, TINTA)
    return en(x, y, cuerpo, s, giro)


def chincheta(x, y):
    return circ(x, y, 17, ROJO, 6) + circ(x - 5, y - 5, 5, "#ff9aa0")


def silla(x, y, s, parte="detras"):
    """Silla de interrogatorio; los pies del sentado están en (x, y)."""
    madera, metal = "#5a4636", "#8b93a4"
    if parte == "detras":
        out = (r(-150, -560, 300, 420, madera, 9, 22) + r(-118, -528, 236, 330, oscuro(madera, 0.25), 6, 16)
               + r(-175, -200, 350, 62, oscuro(madera, 0.1), 9, 14)
               + p_("M -140 -140 L -170 8 M 140 -140 L 170 8", borde=34) + p_("M -140 -140 L -170 8 M 140 -140 L 170 8", borde=22, color=madera))
        for lx in (-128, 128):
            out += circ(lx, -532, 13, metal, 5)
        out += p_("M -150 -470 C -300 -430 -250 -120 -400 40", borde=12) + p_("M 150 -470 C 300 -420 250 -100 420 40", borde=12)
    else:
        out = ""
    return en(x, y, out, s)


def correa(a, b, ancho=40):
    return (p_(f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", borde=ancho + 14)
            + p_(f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", borde=ancho, color="#6a3f24")
            + r((a[0] + b[0]) / 2 - 22, (a[1] + b[1]) / 2 - 24, 44, 48, "#c9ced8", 6, 6))


SENTADO = POSES["sentado"].con(brazo_a=((26, 6), (12, 70)), brazo_b=((26, 6), (12, 70)),
                               mano_a="puno", mano_b="puno")


def atado(uid, actor, x, y, s, dur):
    """(detrás, actor, delante) de Mason sujeto a la silla."""
    esq = actor.esqueleto()
    enc = Encuadre(x, y, s)
    ma, mb = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    pecho = enc.punto(esq.marca("pecho"))
    delante = (correa((pecho[0] - 100 * s, pecho[1] + 6), (pecho[0] + 100 * s, pecho[1] + 6), 30 * s)
               + correa((ma[0] - 52 * s, ma[1] - 26 * s), (ma[0] + 26 * s, ma[1] - 26 * s), 26 * s)
               + correa((mb[0] - 26 * s, mb[1] - 26 * s), (mb[0] + 52 * s, mb[1] - 26 * s), 26 * s))
    return silla(x, y, s), enc, delante


# ================================================================ planos

ALERTA = replace(cara.EXPRESIONES["miedo"], sudor=0, pupila=0.7, boca_abajo=14)

def S001():
    """Gancho: Mason, ojeroso; el hombre que le habla está solo detrás de sus ojos."""
    uid, dur = "S001", DUR["S001"]
    escena = esc.desenfocar(cuarto(uid, 900, "#263040", "#161a24"), uid, 5)
    base = POSES["decidido"].con(cabeza_baja=6)
    mason = Actor(MASON, base, Vista(giro=-6), "neutral", (0, 0), borde="#7fc4ff", luz=-1, parpadeos=(0.3, 2.9),
                  claves=[(0.5, {}), (1.2, {"expresion": ALERTA, "mirada": (-0.9, -0.1),
                                             "pose": base.con(cabeza_giro=-9, cabeza_ladeo=4)}),
                          (3.0, {}), (3.6, {"mirada": (-0.9, 0.05)})])
    enc = encuadrar("primer", mason.esqueleto(), x=595, ajuste=0.76, dy=190)
    reznov = fijo(REZNOV, POSES["de_pie"], 0, 0, 1.0, uid + "rz", 26, "determinacion", (0.8, 0.1))
    fan = fantasma(reznov, uid + "rz")
    voz = en(268, 1200, fan, 1.28)
    ondas = "".join(
        aparece(f'<path d="M {370 + i * 30} {560 - i * 26} q {44 + i * 8} {50 + i * 26} 0 {100 + i * 52}" fill="none" '
                f'stroke="#9fe8ff" stroke-width="10" stroke-linecap="round">'
                f'<animate attributeName="opacity" dur="0.9s" begin="{i * 0.18}s" repeatCount="indefinite" '
                f'values="0.1;0.95;0.1"/></path>', 1.1) for i in range(3))
    voz = aparece(g(voz, entra(0.1, -90, 0, dur, 0.9)), 0.1, 0.9, 0.9)
    return Plano(uid, dur, escena, detras=voz, actores=[(mason, enc)], delante=ondas,
                 atmosfera=numeros(101, 16, 90, 940, 220, 1250, evitar=(250, 330, 820, 1100), t0=0.01, escalon=0.07),
                 vineta=0.75, foco=(540, 640), t_foto=2.4)


def S002():
    """1961: el agente Mason ante el mapa, expediente de la CIA."""
    uid, dur = "S002", DUR["S002"]
    f_ = esc._habitacion(uid, 840, "#5a6472", "#2e2b30", "#333a46")
    m = (r(120, 420, 784, 430, "#b9b08f", 12, 10)
         + p_("M 210 640 C 300 560 390 560 470 600 C 560 640 660 620 750 700 C 800 740 850 730 870 760 "
              "C 790 780 700 750 640 720 C 540 680 470 700 400 660 C 340 630 280 650 210 640 Z", "#6f7d55", 7)
         + p_("M 210 520 L 470 600 L 780 500", borde=6, color=ROJO) + chincheta(470, 600) + chincheta(210, 520)
         + chincheta(780, 500) + texto(620, 800, "CUBA", 46, "#3a3626")
         + r(-60, 640, 150, 460, "#474d58", 8) + r(930, 660, 160, 440, "#474d58", 8))
    escena = esc.Capas(f_, m, "")
    base = POSES["decidido"]
    mason = Actor(MASON, POSES["de_pie"], Vista(giro=10), "neutral", borde="#cfe0ff", luz=-1,
                  claves=[(0.25, {}), (1.0, {"pose": base.con(cabeza_ladeo=-3), "expresion": "determinacion"})])
    enc = encuadrar("americano", mason.esqueleto(), x=430, ajuste=0.88, dy=150)
    carpeta = (r(-130, -170, 260, 340, "#c9a46a", 9, 10) + r(-108, -196, 110, 36, "#c9a46a", 8, 8)
               + texto(0, -90, "CIA", 76, "#1c2746") + r(-96, -50, 192, 14, "#8a6b40") + r(-96, -16, 150, 14, "#8a6b40")
               + en(0, 80, r(-112, -36, 224, 72, "none", 0) + f'<rect x="-112" y="-36" width="224" height="72" rx="8" fill="none" stroke="{ROJO}" stroke-width="9"/>'
                    + texto(0, 13, "SECRETO", 38, ROJO), 1, -12))
    carpeta = g(en(765, 850, carpeta, 0.92, 7), entra(0.3, 420, 90, dur, 0.6))
    return Plano(uid, dur, escena, actores=[(mason, enc)], delante=carpeta,
                 atmosfera=atm.polvo(5, 30, "#ffe9b8", 250, 1200, 0.6),
                 rotulos=[rotulo("ALEX MASON\n1961", 345, 76, t=0.3)], vineta=0.6, foco=(470, 650), t_foto=2.4)


def S003():
    """Capturado en una playa de Cuba; la imagen se corta a la nieve del gulag."""
    uid, dur = "S003", DUR["S003"]
    escena = playa(uid, 800)
    arr = POSES["manos_arriba"].con(pierna_a=POSES["de_rodillas"].pierna_a, pierna_b=POSES["de_rodillas"].pierna_b)
    mason = Actor(MASON, POSES["de_pie"], Vista(giro=0), "sorpresa", borde="#ffe0a0", luz=1,
                  claves=[(0.15, {}), (0.7, {"pose": arr.con(cabeza_baja=8), "expresion": "tristeza"})])
    enc = Encuadre(512, 1225, 0.92)
    apunta = POSES["apuntar"]
    s1 = silueta(fijo(SOLDADO, apunta, 0, 0, 0.92, uid + "s1", 68), uid + "s1", "#0a1220")
    s2 = silueta(fijo(SOLDADO, apunta.espejo(), 0, 0, 0.92, uid + "s2", -68), uid + "s2", "#0a1220")
    soldados = (g(en(140, 1255, s1), entra(0.05, -220, 0, dur, 0.55))
                + g(en(895, 1255, s2), entra(0.2, 220, 0, dur, 0.55)))
    haz = (f'<g transform="translate(120 100)"><g>{ciclo("rotate", ["-42", "-28", "-42"], 2.4)}'
           '<path d="M 0 0 L -150 1400 L 170 1400 Z" fill="#fff2c0" opacity="0.2"/></g></g>')
    # segunda mitad: tras la alambrada
    t = 1.75
    nevada = gulag(uid + "n", 850, cerca=False)
    preso = fijo(MASON_PRESO, POSES["de_pie"].con(cabeza_baja=12), 0, 0, 1.0, uid + "p", 0, "tristeza")
    panel = (nevada.fondo + nevada.medio + en(512, 1320, preso, 1.02) + alambrada(1250, 620) + nieve(6, 60))
    panel = (f'<g transform="translate({W + 160} 0)">' + transforma("translate", [0, t, t + 0.4],
             [f"{W + 160} 0", f"{W + 160} 0", "0 0"], dur, LLEGA) + panel + p_("M 0 -100 V 1700", borde=26) + "</g>")
    return Plano(uid, dur, escena, detras=haz, actores=[(mason, enc)], delante=soldados,
                 atmosfera=panel + destello(t, "#e8f0ff", 0.55),
                 vineta=0.6, foco=(512, 800), t_foto=1.45)


def S004():
    """En el gulag, por encima del hombro de Mason: Reznov le tiende la mano."""
    uid, dur = "S004", DUR["S004"]
    escena = esc.desenfocar(gulag(uid, 860), uid, 3)
    base = POSES["de_pie"].con(cabeza_baja=2)
    mano = base.con(brazo_a=((16, 52), (-8, 84)), mano_a="abierta", torso=5, cabeza_ladeo=-4)
    reznov = Actor(REZNOV, base, Vista(giro=-16), "determinacion", (-0.3, 0), borde="#e8f0ff", luz=1,
                   claves=[(0.35, {}), (1.05, {"pose": mano, "expresion": "neutral"})])
    enc = encuadrar("medio", reznov.esqueleto(), x=600, ajuste=0.9, dy=165)
    mason = Actor(MASON_PRESO, POSES["de_pie"], Vista(giro=152), "neutral", borde="#9fc4ff", luz=-1,
                  penumbra=0.3, parpadeos=(), fase=1.1,
                  claves=[(0.6, {}), (1.4, {"pose": POSES["de_pie"].con(cabeza_ladeo=6, cabeza_giro=8)})])
    enc_m = Encuadre(215, 1830, 1.55)
    return Plano(uid, dur, escena,
                 actores=[(reznov, enc, entra(0.0, 130, 0, dur, 0.6)), (mason, enc_m)],
                 atmosfera=nieve(21, 90),
                 rotulos=[rotulo("VIKTOR REZNOV", 310, 82, caja=ROJO, color="#ffffff", t=0.35)],
                 vineta=0.55, foco=(600, 700), t_foto=1.9)


def S005():
    """Contrapicado: Reznov, rabioso, con la foto de Dragovich, que acaba tachada."""
    uid, dur = "S005", DUR["S005"]
    escena = esc.desenfocar(gulag(uid, 1050), uid, 5)
    base = POSES["decidido"].con(brazo_a=((14, 12), (-10, 40)), cabeza_baja=8, cabeza_giro=10)
    reznov = Actor(REZNOV, base, Vista(giro=14, picado=-10), "determinacion", (0.5, 0.5), borde="#ff8a70", luz=1,
                   claves=[(0.4, {}), (0.95, {"pose": base.con(cabeza_baja=2, torso=5), "expresion": "furia",
                                              "mirada": (0.2, 0.1)})])
    enc = encuadrar("primer", reznov.esqueleto(), x=350, ajuste=0.84, dy=40)
    retrato = cara_dragovich(uid + "d", 0, -20, 1.0)
    cruz = ""
    for i, d in enumerate(("M -120 -160 L 120 130", "M 120 -160 L -120 130")):
        t = 1.15 + i * 0.22
        cruz += (f'<path d="{d}" fill="none" stroke="{ROJO}" stroke-width="34" stroke-linecap="round" '
                 f'stroke-dasharray="380" stroke-dashoffset="380" opacity="0">'
                 f'<set attributeName="opacity" to="1" begin="{t}s"/>'
                 f'<animate attributeName="stroke-dashoffset" begin="{t}s" dur="0.22s" fill="freeze" '
                 f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="380;0"/></path>')
    puno = (circ(-168, 176, 62, REZNOV.piel, 8) + p_("M -215 165 h 74 M -212 192 h 70", borde=6)
            + p_("M -205 225 L -260 420 L -120 440 L -120 230 Z", REZNOV.color, 8))
    mano = g(foto(0, 0, 1.0, 0, retrato + cruz, "DRAGOVICH") + puno, vaiven(3, 3, 0.5))
    mano = g(en(690, 860, mano, 0.84, 7), entra(0.05, 320, 200, dur, 0.6))
    return Plano(uid, dur, escena, actores=[(reznov, enc)], delante=mano, atmosfera=nieve(31, 70, 3, 9),
                 vineta=0.66, foco=(420, 620), t_foto=2.0)


def S006():
    """El lavado de cerebro: Mason atado y Dragovich, en el laboratorio rojo."""
    uid, dur = "S006", DUR["S006"]
    escena = cuarto(uid, 800, "#4a2430", "#241018", color="#ff7a6a", semilla=40)
    mason = Actor(MASON_SILLA, SENTADO.con(cabeza_baja=2), Vista(giro=0), "dolor", (0.5, -0.3),
                  borde="#ff6a5a", luz=1,
                  claves=[(0.6, {}), (1.4, {"expresion": "miedo"}),
                          (2.6, {"expresion": "neutral", "mirada": (0, 0)})])
    detras_s, enc, correas = atado(uid, mason, 345, 1270, 1.0, dur)
    esq = mason.esqueleto()
    cab = enc.punto(esq.marca("cabeza"))
    cascos = (p_(f"M {cab[0] - 112} {cab[1]} C {cab[0] - 120} {cab[1] - 170} {cab[0] + 120} {cab[1] - 170} "
                 f"{cab[0] + 112} {cab[1]}", borde=26)
              + p_(f"M {cab[0] - 112} {cab[1]} C {cab[0] - 120} {cab[1] - 170} {cab[0] + 120} {cab[1] - 170} "
                   f"{cab[0] + 112} {cab[1]}", borde=13, color="#8b93a4")
              + r(cab[0] - 138, cab[1] - 36, 44, 92, "#2b2f38", 8, 18)
              + r(cab[0] + 94, cab[1] - 36, 44, 92, "#2b2f38", 8, 18)
              + p_(f"M {cab[0] + 118} {cab[1] - 34} C {cab[0] + 170} 300 {cab[0] + 120} 120 {cab[0] + 150} -100", borde=11))
    ondas = "".join(
        f'<circle cx="{f(cab[0])}" cy="{f(cab[1])}" r="120" fill="none" stroke="#ff8a7a" stroke-width="8">'
        f'<animate attributeName="r" dur="1.5s" begin="{i * 0.5}s" repeatCount="indefinite" values="120;340"/>'
        f'<animate attributeName="opacity" dur="1.5s" begin="{i * 0.5}s" repeatCount="indefinite" values="0.8;0"/></circle>'
        for i in range(3))
    base = POSES["de_pie"].con(brazo_a=((14, 0), (-70, 40)), mano_a="puno", cabeza_giro=-10)
    orden = POSES["senalar"].espejo().con(brazo_a=((40, 40), (70, 44)), torso=7, cabeza_giro=-14)
    drago = Actor(DRAGOVICH, base, Vista(giro=-24), "desprecio", (-0.6, 0), borde="#ff5a4a", luz=-1,
                  parpadeos=(), fase=0.7, claves=[(0.7, {}), (1.35, {"pose": orden})])
    enc_d = Encuadre(760, 1270, 1.04)
    return Plano(uid, dur, escena, detras=detras_s + ondas,
                 actores=[(mason, enc), (cascos, None), (correas, None), (drago, enc_d, entra(0.0, 260, 0, dur, 0.6))],
                 atmosfera=numeros(61, 10, 90, 620, 230, 520, "#ff9a8a", (44, 70), t0=1.8, escalon=0.1),
                 rotulos=[rotulo("GENERAL DRAGOVICH", 300, 60, caja=ROJO, t=0.4)],
                 vineta=0.66, foco=(540, 700), t_foto=2.7)


def S007():
    """Primerísimo: los números se le meten en los ojos y la mira se cierra."""
    uid, dur = "S007", DUR["S007"]
    f_ = r(X0, -200, X1 - X0, H + 400, "#140a14") + atm.brillo(uid, 512, 650, 700, 700, "#8e1f2a", 0.7)
    base = POSES["de_pie"]
    mason = Actor(MASON, base.con(cabeza_baja=3), Vista(giro=0), "miedo", (0, 0), borde="#ff4a4a", luz=1,
                  parpadeos=(0.2,), claves=[(0.55, {}), (1.1, {"expresion": "neutral", "pose": base.con(cabeza_baja=7)}),
                                            (1.9, {"expresion": "determinacion"})])
    enc = encuadrar("primerisimo", mason.esqueleto(), x=512, ajuste=0.9, dy=100)
    esq = mason.esqueleto()
    cx, cy, ce, _ = esq.proy(esq.cabeza3)
    ojos = ""
    for lado in (-1, 1):
        x, _, _ = cara._proy(lado * 0.43, 0, 85)
        px, py = enc.punto((cx + x * ce, cy + (-6 + 7 * 0.9) * ce))
        ojos += (atm.brillo(uid + str(lado + 1), px, py, 80, 80, "#ff3a3a", 0.75)
                 + numeros(70 + lado, 1, px - 1, px + 1, py + 14, py + 15, "#ffffff", (44, 45), 1.0))
    return Plano(uid, dur, esc.Capas(f_, numeros(71, 30, 40, 990, 100, 1400, "#ff6a5a", (50, 120), 0.55), ""),
                 actores=[(mason, enc)], delante=aparece(ojos, 0.8, 0.3) + mira(512, 760, 410, 1.5),
                 vineta=0.8, foco=(512, 700), t_foto=2.4)


def S008():
    """Fuga: Mason y Reznov corren por la nieve con la alambrada rota y sirenas."""
    uid, dur = "S008", DUR["S008"]
    escena = gulag(uid, 830, cerca=False)
    valla = alambrada(900, 280, X0, 330) + alambrada(900, 280, 760, X1)
    rota = p_("M 330 860 q 70 30 40 90 M 330 720 q 90 10 110 -40 M 760 800 q -80 40 -50 100", borde=6)
    paso = POSES["correr"]
    otro = paso.con(pierna_a=paso.pierna_b, pierna_b=paso.pierna_a, brazo_a=paso.brazo_b, brazo_b=paso.brazo_a)

    def corre(p, x, s, nombre, expr, fase):
        claves = [(k * 0.36, {"pose": otro if k % 2 else paso}) for k in range(1, int(dur / 0.36) + 1)]
        a = Actor(p, paso, Vista(giro=62), expr, (0.5, 0), claves=claves, parpadeos=(2.2,), respira=False,
                  borde="#ffd0a0", luz=1)
        return a, Encuadre(x, 1215, s), transforma("translate", [0, dur], [f"{-110 - fase} 0", "20 0"], dur, "0.3 0.2 0.7 0.9")

    rez = corre(REZNOV, 705, 0.92, "r", "determinacion", 0)
    mas = corre(MASON_PRESO, 390, 0.88, "m", "miedo", 40)
    alarma = (f'<g>{atm.brillo(uid + "al", 90, 420, 500, 560, "#ff2a2a", 0.55)}'
              f'<animate attributeName="opacity" dur="0.8s" repeatCount="indefinite" values="1;0.1;1"/></g>')
    huellas = "".join(f'<ellipse cx="{80 + i * 100}" cy="{1225 + (i % 2) * 22}" rx="26" ry="9" fill="#8796b4"/>'
                      for i in range(4))
    return Plano(uid, dur, escena, detras=valla + rota + huellas, actores=[rez, mas],
                 atmosfera=alarma + nieve(41, 100, 3, 9, 0.9, 260),
                 vineta=0.55, foco=(540, 800), t_foto=1.9)


def S009():
    """Picado: Mason despierta atado a una silla bajo una única lámpara."""
    uid, dur = "S009", DUR["S009"]
    escena = cuarto(uid, 720, "#2e3a40", "#171b20", semilla=90)
    base = SENTADO.con(cabeza_baja=34, cabeza_ladeo=16, torso=10)
    mason = Actor(MASON_SILLA, base, Vista(giro=10, picado=16), "dolor", (0, 0.5), borde="#fff0c0", luz=-1,
                  parpadeos=(1.75, 2.1), respira=True,
                  claves=[(0.8, {}), (1.5, {"pose": SENTADO.con(cabeza_baja=-4), "expresion": "sorpresa",
                                            "mirada": (0, -0.2)}),
                          (2.3, {"pose": SENTADO.con(cabeza_baja=-2, cabeza_giro=-22), "mirada": (-0.9, 0)}),
                          (3.0, {"pose": SENTADO.con(cabeza_giro=20), "mirada": (0.9, 0), "expresion": "miedo"})])
    detras_s, enc, correas = atado(uid, mason, 512, 1215, 0.94, dur)
    suelo = '<ellipse cx="512" cy="1215" rx="330" ry="90" fill="#fff0c0" opacity="0.16"/>'
    return Plano(uid, dur, escena, detras=suelo + detras_s, actores=[(mason, enc), (correas, None)],
                 delante=lampara(uid, 512, 130, 420, 1000),
                 atmosfera=atm.polvo(91, 34, "#fff0c0", 300, 1200, 0.7), vineta=0.8, foco=(512, 800), t_foto=1.85)


def S010():
    """Dos sombras le gritan desde los lados; detrás, pantallas llenas de números."""
    uid, dur = "S010", DUR["S010"]
    escena = cuarto(uid, 860, "#27343a", "#14181c", semilla=110)
    mason = Actor(MASON_SILLA, POSES["de_pie"].con(cabeza_baja=2), Vista(giro=0), "miedo", (-0.8, -0.2),
                  borde="#8dffa8", luz=-1, parpadeos=(2.3,),
                  claves=[(0.5, {}), (0.9, {"mirada": (-0.9, -0.3)}), (1.4, {}),
                          (1.7, {"mirada": (0.9, -0.3), "expresion": "dolor",
                                 "pose": POSES["de_pie"].con(cabeza_baja=10, cabeza_ladeo=-9)})])
    enc = encuadrar("primer", mason.esqueleto(), x=512, ajuste=0.68, dy=250)
    grito = POSES["senalar"].con(brazo_b=((40, 50), (60, 60)), torso=16, cabeza_baja=2)
    izq = fijo(INTERROGADOR, grito, 0, 0, 1.0, uid + "i", 52, "furia", (0.6, 0))
    der = fijo(INTERROGADOR.con(pelo=("calvo", "#3a302a")), grito.espejo(), 0, 0, 1.0, uid + "d", -52, "furia", (-0.6, 0))
    izq = en(10, 1690, oscurecer(izq, uid + "i", 0.22), 1.45)
    der = en(1014, 1690, oscurecer(der, uid + "d", 0.22), 1.45)
    sombras = (g(g(izq, vaiven(10, 6, 0.55)), entra(0.0, -260, 0, dur, 0.4))
               + g(g(der, vaiven(10, 6, 0.6, 0.2)), entra(0.9, 260, 0, dur, 0.4)))

    def grita(x, y, giro, t):
        d = "M -70 -50 L -10 -14 M -90 20 L -18 18 M -66 86 L -10 48"
        return aparece(en(x, y, p_(d, borde=26) + p_(d, borde=13, color="#ffffff"), 1.0, giro), t, 0.1)

    signos = "".join(aparece(g(texto(x, y, "?", t_, "#ffffff", 20), vaiven(4, 8, 0.8, i * 0.3)), t, 0.12)
                     for i, (x, y, t_, t) in enumerate(((200, 400, 190, 0.5), (830, 380, 230, 1.0), (512, 320, 130, 1.5))))
    return Plano(uid, dur, escena, actores=[(mason, enc)],
                 delante=sombras + grita(300, 700, 180, 0.35) + grita(725, 690, 0, 1.15) + signos,
                 mover=ciclo("translate", ["0 0", "4 -2", "-4 2", "2 1", "0 0"], 0.36),
                 atmosfera=destello(0.35, "#ffffff", 0.3, 0.25), vineta=0.74, foco=(512, 700), t_foto=2.2)


def _mapa_eeuu(x, y, s, fill="#8a9a6a"):
    d = ("M -400 -150 L -300 -190 L -120 -172 L 90 -168 L 150 -130 L 210 -160 L 250 -112 L 300 -128 L 400 -190 "
         "L 420 -140 L 360 -70 L 372 -10 L 310 60 L 320 100 L 260 130 L 300 224 L 268 232 L 214 150 L 130 140 "
         "L 40 150 L -20 230 L -74 178 L -130 168 L -190 120 L -290 112 L -360 50 L -404 -40 Z")
    return en(x, y, p_(d, fill, 10)
              + p_("M -250 -180 V 110 M -100 -170 V 150 M 60 -166 V 145 M 200 -120 V 135 M -380 -20 H 360 M -340 60 H 300",
                   borde=4, color=oscuro(fill, 0.3), op=0.7), s)


def _bombona(x, y, s, t, dur):
    out = (r(-48, -200, 96, 200, "#7a9a2f", 9, 40) + r(-20, -234, 40, 40, "#8b93a4", 8, 6)
           + r(-34, -250, 68, 20, "#3a3f50", 7, 6) + r(-48, -130, 96, 56, "#e8c33c", 6)
           + circ(0, -108, 17, TINTA) + r(-11, -100, 22, 16, TINTA, 0, 4)
           + circ(-7, -110, 4, "#e8c33c") + circ(7, -110, 4, "#e8c33c")
           + r(-32, -186, 14, 44, "#b4d06a", 0, 7))
    return g(en(x, y, out, s), entra(t, 0, -90, dur, 0.4))


def S011():
    """Contrapicado: Dragovich planea el ataque con gas sobre el mapa."""
    uid, dur = "S011", DUR["S011"]
    f_ = esc._habitacion(uid, 1000, "#46302f", "#1f1418") + atm.brillo(uid, 250, 420, 420, 420, "#c8252f", 0.45)
    m = (r(440, 420, 600, 440, "#24323f", 12, 10) + _mapa_eeuu(735, 640, 0.66))
    for i, (x, y) in enumerate(((590, 590), (720, 660), (830, 560), (900, 620))):
        m += aparece(circ(x, y, 18, ROJO, 6) + f'<circle cx="{x}" cy="{y}" r="18" fill="none" stroke="#ff5a4a" stroke-width="7">'
                     '<animate attributeName="r" dur="0.9s" repeatCount="indefinite" values="18;60"/>'
                     '<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;0"/></circle>',
                     0.6 + i * 0.28, 0.12)
    base = POSES["de_pie"].con(brazo_a=((12, 8), (-60, 60)), mano_a="puno", cabeza_ladeo=-3)
    senal = base.con(brazo_b=((62, 20), (112, 24)), mano_b="senala")
    drago = Actor(DRAGOVICH, base, Vista(giro=12, picado=-12), "desprecio", (0, 0), borde="#ff6a4a", luz=1,
                  parpadeos=(), claves=[(0.25, {}), (0.95, {"pose": senal})])
    enc = encuadrar("contrapicado", drago.esqueleto(), x=310, ajuste=0.82, dy=190)
    gas = "".join(_bombona(x, 1300, s, 0.1 + i * 0.18, dur) for i, (x, s) in
                  enumerate(((640, 1.25), (770, 1.45), (905, 1.2))))
    mesa = r(X0, 1280, X1 - X0, 400, "#2a1a14", 10)
    return Plano(uid, dur, esc.Capas(f_, m, ""), actores=[(drago, enc)], delante=mesa + gas,
                 atmosfera=atm.humo(uid, 830, 1000, "#a6d05a", 6, 340, 2.6, 0.9),
                 vineta=0.64, foco=(420, 650), t_foto=2.2)


def S012():
    """Vista cenital: la antena emite cifras sobre Estados Unidos."""
    uid, dur = "S012", DUR["S012"]
    f_ = r(X0, -200, X1 - X0, H + 400, "#0e2036")
    rejilla = "".join(f"M {x} -200 V 1700 " for x in range(-60, 1100, 110)) + \
              "".join(f"M {X0} {y} H {X1} " for y in range(-100, 1700, 110))
    m = p_(rejilla, borde=3, color="#2a4a6e") + _mapa_eeuu(512, 750, 1.05, "#53704a")
    ciudades = ((190, 690), (340, 850), (545, 700), (700, 860), (815, 650))
    ondas = "".join(
        f'<circle cx="512" cy="460" r="20" fill="none" stroke="#ff4a4a" stroke-width="10">'
        f'<animate attributeName="r" dur="1.6s" begin="{i * 0.4}s" repeatCount="indefinite" values="20;620"/>'
        f'<animate attributeName="opacity" dur="1.6s" begin="{i * 0.4}s" repeatCount="indefinite" values="1;0"/></circle>'
        for i in range(4))
    antena = (p_("M -60 170 L 0 -90 L 60 170 M -42 96 L 34 40 M 42 96 L -34 40 M -22 8 L 22 8", borde=22)
              + p_("M -60 170 L 0 -90 L 60 170 M -42 96 L 34 40 M 42 96 L -34 40 M -22 8 L 22 8", borde=11,
                   color="#dfe6f2") + circ(0, -100, 24, ROJO, 8))
    marcas = ""
    for i, (x, y) in enumerate(ciudades):
        t = 0.45 + i * 0.27
        marcas += (p_(f"M 512 460 Q {(512 + x) / 2} {min(y, 460) - 70} {x} {y}", borde=6, color="#ff8a7a", op=0.55)
                   + aparece(atm.brillo(f"{uid}c{i}", x, y, 80, 80, "#ff3a3a", 0.85) + circ(x, y, 19, ROJO, 7)
                             + numeros(130 + i, 1, x - 1, x + 1, y - 46, y - 45, "#ffffff", (64, 65), 1.0), t, 0.12))
    return Plano(uid, dur, esc.Capas(f_, m, ""), detras=ondas,
                 actores=[(marcas, None), (g(en(512, 460, antena), entra(0.0, 0, -200, dur, 0.45)), None)],
                 atmosfera=numeros(121, 12, 90, 940, 960, 1300, "#ff8a7a", (44, 74))
                 + numeros(122, 8, 90, 940, 180, 330, "#ff8a7a", (44, 74)),
                 vineta=0.68, foco=(512, 650), t_foto=2.3)


def _mini_mision(uid, x, y, s, giro, fondo, ropa=MASON):
    """Foto de una misión: Mason y, siempre a su lado, Reznov."""
    cid = f"{uid}m"
    cuerpo = (f'<clipPath id="{cid}"><rect x="-156" y="-190" width="312" height="380"/></clipPath>'
              f'<g clip-path="url(#{cid})">{fondo}'
              + fijo(ropa, POSES["de_pie"], -66, 330, 0.66, uid + "a", 14, "determinacion")
              + fijo(REZNOV, POSES["de_pie"], 74, 334, 0.66, uid + "b", -14, "neutral")
              + "</g>" + r(-156, -190, 312, 380, "none", 7))
    return foto(x, y, s, giro, cuerpo)


def S013():
    """Mason de perfil; sus recuerdos caen como fotos: en todas está Reznov."""
    uid, dur = "S013", DUR["S013"]
    f_ = r(X0, -200, X1 - X0, H + 400, "#16202a") + atm.brillo(uid, 300, 800, 600, 700, "#3f6f8f", 0.6)
    selva = r(-160, -200, 320, 400, "#2e4a30") + palmera(-110, 190, 280, 0.6, "#142a18") + palmera(120, 190, 220, 0.5, "#142a18")
    nevado = r(-160, -200, 320, 400, "#8d9bb0") + r(-160, 80, 320, 130, "#dfe6f2") + alambrada(110, 160, -160, 160)
    noche = r(-160, -200, 320, 400, "#1d3b62") + circ(90, -120, 34, "#f1efdc") + r(-160, 90, 320, 120, "#6d6450")
    fotos = ""
    for i, (x, y, s, giro, fondo, t) in enumerate((
            (730, 470, 0.82, 8, noche, 0.05), (790, 870, 0.8, -6, selva, 0.45), (640, 1180, 0.74, 7, nevado, 0.85))):
        fotos += aparece(g(g(_mini_mision(f"{uid}f{i}", x, y, s, giro, fondo), vaiven(3, 6, 2.0, i * 0.5)),
                           entra(t, 260, -130, dur, 0.5)), t, 0.2)
    base = POSES["de_pie"].con(cabeza_baja=8)
    mason = Actor(MASON, base, Vista(giro=58), "tristeza", (0.5, 0.1), borde="#9fd8ff", luz=1,
                  claves=[(0.5, {}), (1.3, {"pose": base.con(cabeza_baja=-6), "expresion": "sorpresa",
                                             "mirada": (0.8, -0.2)})])
    enc = encuadrar("primer", mason.esqueleto(), x=290, ajuste=0.82, dy=170)
    return Plano(uid, dur, esc.Capas(f_, "", ""), actores=[(mason, enc)], delante=fotos,
                 atmosfera=atm.polvo(131, 34, "#cfe8ff", 250, 1250, 0.7), vineta=0.66, foco=(512, 700), t_foto=1.9)


def _selva(uid, hz=880):
    """Selva al atardecer apagado, el escenario de la misión que se repite."""
    rnd = random.Random(14)
    f_ = (grad(f"{uid}cielo", [(0, "#14241f"), (0.7, "#4f6a45"), (1, "#b9a45e")])
          + r(X0, -200, X1 - X0, hz + 220, f"url(#{uid}cielo)") + atm.brillo(uid, 512, hz - 250, 420, 420, "#ffd27a", 0.55))
    for x in range(-60, 1120, 130):
        f_ += palmera(x, hz + 20, rnd.randint(260, 470), 0.7, "#3c5436")
    m = p_(f"M {X0} {hz} Q 300 {hz - 40} 560 {hz + 8} Q 820 {hz + 50} {X1} {hz - 10} L {X1} {H + 160} "
           f"L {X0} {H + 160} Z", "#2c3a22", 6)
    m += palmera(-20, hz + 120, 640, 1.0, "#14241a") + palmera(1050, hz + 90, 560, 0.9, "#14241a")
    fr = ""
    for x, y, s in ((10, 1420, 1.2), (1010, 1450, 1.4), (150, 1530, 0.9), (870, 1530, 1.0)):
        hojas = "".join(p_(f"M 0 0 Q {dx * 0.3} {dy} {dx} {dy + 40} Q {dx * 0.55} {dy * 0.55} 0 0 Z", "#0d1c12", 7)
                        for dx, dy in ((-190, -190), (-70, -300), (90, -270), (200, -150)))
        fr += en(x, y, g(hojas, ciclo("rotate", ["-3", "3", "-3"], 2.4)), s)
    return esc.Capas(f_, m, fr)


AGACHADO = Pose(pierna_a=((10, 46), (4, -40)), pierna_b=((10, 46), (4, -40)),
                brazo_a=((12, 26), (-6, 64)), brazo_b=((14, 30), (6, 72)),
                mano_a="puno", mano_b="pistola", torso=12, cabeza_baja=2)


def _mision(uid, dur, desvanece=None):
    """
    El plano de la misión: Mason agachado y Reznov señalándole el camino. Es el
    mismo en S014 y S015; en el segundo Reznov se desvanece en `desvanece`.
    """
    quieto = AGACHADO
    mason = Actor(MASON, quieto, Vista(giro=20), "determinacion", (0.6, 0), borde="#ffe0a0", luz=1,
                  claves=[(1.0, {}), (1.5, {"pose": quieto.con(cabeza_giro=16), "mirada": (0.9, -0.1)})]
                  if desvanece is None else
                  [(desvanece, {}), (desvanece + 0.6, {"pose": quieto.con(cabeza_giro=24, cabeza_baja=-4),
                                                        "expresion": "miedo", "mirada": (0.9, -0.1)})])
    enc = Encuadre(325, 1270, 1.12)
    guia = AGACHADO.con(brazo_b=((66, 56), (94, 60)), mano_b="senala", brazo_a=((12, 16), (-20, 60)), mano_a="puno",
                        torso=14, cabeza_giro=-18, cabeza_baja=4)
    antes = guia.con(brazo_b=((20, 30), (10, 60)), cabeza_giro=-30)
    if desvanece is None:
        reznov = Actor(REZNOV, antes, Vista(giro=-20), "determinacion", (-0.6, 0), borde="#ffe0a0", luz=-1,
                       fase=0.8, claves=[(0.15, {}), (0.85, {"pose": guia})])
    else:
        reznov = Actor(REZNOV, guia, Vista(giro=-20), "determinacion", (-0.6, 0), borde="#ffe0a0", luz=-1, fase=0.8)
    svg_r = vivo(uid + "r", reznov, Encuadre(665, 1255, 1.1), dur)
    return mason, enc, svg_r


def S014():
    """En la misión, Reznov va a su lado y le marca el camino."""
    uid, dur = "S014", DUR["S014"]
    mason, enc, reznov = _mision(uid, dur)
    return Plano(uid, dur, _selva(uid), actores=[(reznov, None), (mason, enc)],
                 atmosfera=atm.polvo(141, 40, "#ffe9a0", 250, 1300, 0.8),
                 vineta=0.6, foco=(512, 750), t_foto=2.1)


def S015():
    """El mismo plano: Reznov se desvanece. Luego, su gorro en la nieve del gulag."""
    uid, dur = "S015", DUR["S015"]
    t = 0.45
    mason, enc, reznov = _mision(uid, dur, desvanece=t)
    normal = se_va(reznov, t + 0.25, 0.35)
    espectro = aparece(se_va(fantasma(reznov.replace("S015r", "S015e"), uid + "e"), t + 0.9, 0.7, 0.8), t + 0.2, 0.25)
    rnd = random.Random(15)
    motas = "".join(
        f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rnd.uniform(5, 13))}" fill="#bfe8ff" opacity="0">'
        f'<animate attributeName="opacity" begin="{f(b)}s" dur="1.1s" values="0;1;0"/>'
        f'<animate attributeName="cy" begin="{f(b)}s" dur="1.1s" fill="freeze" values="{f(y)};{f(y - rnd.uniform(130, 330))}"/></circle>'
        for x, y, b in ((rnd.uniform(620, 840), rnd.uniform(640, 1180), t + rnd.uniform(0.2, 0.9)) for _ in range(60)))
    # segunda mitad: murió en el gulag
    t2 = 2.35
    nevada = gulag(uid + "n", 780)
    gorro = (p_("M -150 10 C -170 -150 130 -180 146 -20 Q 0 40 -150 10 Z", "#4b3a2c", 10)
             + p_("M -156 12 Q 0 -40 152 -18 L 140 -70 Q 0 -100 -144 -46 Z", "#8d7a62", 9)
             + p_("M -10 -70 l 9 20 l 22 2 l -17 14 l 6 22 l -20 -12 l -20 12 l 6 -22 l -17 -14 l 22 -2 Z", ROJO, 6)
             + p_("M -200 34 Q -60 -24 60 24 Q 150 -6 220 30 Q 0 80 -200 34 Z", "#eef3fb", 7))
    panel = (nevada.fondo + nevada.medio + '<ellipse cx="512" cy="1130" rx="330" ry="66" fill="#8796b4" opacity="0.6"/>'
             + en(512, 1100, gorro, 1.3) + nieve(151, 90, 4, 10, 0.95, 120))
    panel = aparece(f'<g transform="translate(512 768)"><g>{transforma("scale", [t2, dur], ["1", "1.09"], dur, SUAVE)}'
                    f'<g transform="translate(-512 -768)">{panel}</g></g></g>', t2, 0.35)
    return Plano(uid, dur, _selva(uid), actores=[(normal, None), (espectro, None), (mason, enc)], delante=motas,
                 atmosfera=atm.polvo(141, 40, "#ffe9a0", 250, 1300, 0.8) + panel,
                 rotulos=[rotulo("MURIÓ EN EL GULAG", 320, 60, caja=ROJO, t=t2 + 0.25)],
                 vineta=0.66, foco=(512, 750), t_foto=1.15)


def S016():
    """Dentro de la cabeza de Mason, de perfil, habla Reznov."""
    uid, dur = "S016", DUR["S016"]
    f_ = r(X0, -200, X1 - X0, H + 400, "#0c1424") + atm.brillo(uid, 512, 700, 700, 760, "#2f5f8f", 0.75)
    # perfil de Mason en silueta, mirando a la derecha, con la cabeza como una ventana
    cabeza = ("M 250 1700 L 300 1140 C 190 1050 130 900 130 720 C 130 450 320 280 540 280 C 740 280 870 420 880 600 "
              "C 885 660 870 680 890 720 L 960 830 C 970 858 940 870 890 872 L 888 930 C 900 950 880 962 862 966 "
              "C 885 990 875 1010 860 1022 C 868 1090 830 1120 740 1112 L 660 1104 L 700 1700 Z")
    pelo = ("M 130 720 C 110 420 330 230 560 250 C 760 260 900 400 884 590 C 810 500 790 470 770 420 "
            "C 640 500 420 470 330 560 C 280 610 270 700 250 800 C 200 800 140 790 130 720 Z")
    cid = f"{uid}mente"
    base = POSES["de_pie"].con(cabeza_baja=4)
    reznov = Actor(REZNOV, base, Vista(giro=14), "determinacion", (0.3, 0), parpadeos=(1.2,),
                   claves=[(t_, {"expresion": e}) for t_, e in
                           ((0.3, "determinacion"), (0.55, "furia"), (0.8, "neutral"), (1.05, "furia"),
                            (1.35, "determinacion"), (1.6, "furia"), (1.9, "neutral"), (2.15, "furia"))])
    enc = encuadrar("primer", reznov.esqueleto(), x=495, ajuste=0.66, dy=250)
    dentro = fantasma(vivo(uid + "r", reznov, enc, dur), uid + "r")
    mente = (f'<clipPath id="{cid}"><path d="{cabeza}"/></clipPath>'
             + p_(cabeza, "#18263c") + f'<g clip-path="url(#{cid})">'
             + atm.brillo(uid + "in", 500, 650, 420, 420, "#8fe8ff", 0.55)
             + aparece(g(dentro, entra(0.1, -60, 0, dur, 0.8)), 0.1, 0.6)
             + numeros(161, 10, 180, 860, 890, 1100, "#9fe8ff", (44, 66), 0.7) + "</g>"
             + p_(pelo, "#3a261a", 11) + p_(cabeza, "none", 16) + p_(cabeza, "none", 6, "#8fd8ff")
             + p_("M 800 640 Q 835 622 868 646", borde=13, color="#8fd8ff")
             + p_("M 795 590 Q 840 565 880 596", borde=18, color="#8fd8ff")
             + p_("M 190 790 C 145 730 215 690 245 755 C 265 815 220 860 198 828", borde=13, color="#8fd8ff"))
    ondas = "".join(
        f'<circle cx="512" cy="700" r="380" fill="none" stroke="#6fc8ff" stroke-width="7">'
        f'<animate attributeName="r" dur="1.8s" begin="{i * 0.6}s" repeatCount="indefinite" values="380;660"/>'
        f'<animate attributeName="opacity" dur="1.8s" begin="{i * 0.6}s" repeatCount="indefinite" values="0.7;0"/></circle>'
        for i in range(3))
    return Plano(uid, dur, esc.Capas(f_, ondas, ""), actores=[(mente, None)],
                 atmosfera=atm.polvo(162, 30, "#bfe8ff", 250, 1250, 0.6), vineta=0.6, foco=(520, 650), t_foto=2.0)


def S017():
    """Reznov al oído; Mason, de espaldas, mira la foto de Dragovich con la mira encima."""
    uid, dur = "S017", DUR["S017"]
    escena = gulag(uid, 900, cerca=False)
    escena = esc.desenfocar(esc.Capas(escena.fondo, escena.medio + alambrada(1000, 560), ""), uid, 4)
    retrato = cara_dragovich(uid + "d", 0, 0, 1.0)
    pared = (r(-190, -220, 380, 500, "#efe9da", 9, 8) + retrato + texto(0, 240, "DRAGOVICH", 42, ROJO)
             + chincheta(0, -204))
    pared = g(en(665, 560, pared, 1.04, 3), entra(0.0, 0, -140, dur, 0.5)) + mira(665, 520, 190, 1.5)
    rez = fijo(REZNOV, POSES["de_pie"].con(torso=10, cabeza_ladeo=10), 0, 0, 1.0, uid + "r", 56,
               "determinacion", (0.7, 0.1))
    voz = aparece(g(g(en(225, 1600, fantasma(rez, uid + "r"), 1.3), vaiven(7, 5, 2.2)), entra(0.2, -240, 0, dur, 0.8)),
                  0.2, 0.6, 0.86)
    mason = Actor(MASON, POSES["de_pie"], Vista(giro=158), "neutral", borde="#ff6a4a", luz=1, penumbra=0.15,
                  parpadeos=(), claves=[(0.9, {}), (1.7, {"pose": POSES["decidido"].con(cabeza_baja=2)})])
    enc = Encuadre(495, 1940, 1.5)
    return Plano(uid, dur, escena, detras=pared, actores=[(mason, enc)], delante=voz,
                 atmosfera=nieve(171, 60) + numeros(172, 7, 120, 420, 260, 560, "#9fe8ff", (48, 80), t0=0.5, escalon=0.15),
                 vineta=0.64, foco=(600, 650), t_foto=2.4)


def _barco_radio(uid, x, y, s):
    casco = (p_("M -430 -70 L 440 -90 L 360 60 L -360 60 Z", "#2a3140", 10)
             + p_("M -398 4 L 394 -10 L 360 60 L -360 60 Z", "#7a2a2e", 8)
             + r(-200, -190, 300, 110, "#566072", 8) + r(-150, -270, 170, 84, "#6a7488", 8))
    for i in range(5):
        casco += r(-180 + i * 56, -160, 34, 30, "#ffd98a", 5, 5)
    for i in range(3):
        casco += r(-126 + i * 48, -250, 30, 26, "#8dffa8", 5, 4)
    for mx, alto in ((-300, 420), (-60, 500), (230, 380)):
        base = -80 if mx != -60 else -270
        top = base - alto + (170 if mx == -60 else 0)
        casco += (p_(f"M {mx} {base} V {top}", borde=15) + p_(f"M {mx} {base} V {top}", borde=6, color="#9aa3bd")
                  + p_(f"M {mx - 60} {top + 60} H {mx + 60} M {mx - 42} {top + 112} H {mx + 42}", borde=8)
                  + p_(f"M {mx} {top} L {mx - 120} {base} M {mx} {top} L {mx + 120} {base}", borde=3)
                  + circ(mx, top, 15, ROJO, 6,
                         extra='<animate attributeName="opacity" dur="0.8s" repeatCount="indefinite" values="1;0.2;1"/>'))
    casco += (f'<g transform="translate(300 -150)">{p_("M -10 20 L -10 70", borde=14)}'
              f'<g>{ciclo("rotate", ["-16", "14", "-16"], 2.6)}'
              f'{p_("M -70 -14 Q 0 78 70 -14 Z", "#c9ced8", 8) + p_("M 0 30 L 8 -48", borde=7)}</g></g>')
    return en(x, y, casco, s)


def S018():
    """En el mar, de noche: Mason encuentra el barco que emite las cifras."""
    uid, dur = "S018", DUR["S018"]
    hz = 870
    f_ = (grad(f"{uid}cielo", [(0, "#050b1e"), (0.7, "#173457"), (1, "#466684")])
          + r(X0, -200, X1 - X0, hz + 210, f"url(#{uid}cielo)") + estrellas(18, 46, 600)
          + grad(f"{uid}mar", [(0, "#16375c"), (1, "#050d1c")]))
    ondas = "".join(
        f'<circle cx="530" cy="360" r="20" fill="none" stroke="#8dffa8" stroke-width="8">'
        f'<animate attributeName="r" dur="1.8s" begin="{i * 0.6}s" repeatCount="indefinite" values="20;430"/>'
        f'<animate attributeName="opacity" dur="1.8s" begin="{i * 0.6}s" repeatCount="indefinite" values="0.9;0"/></circle>'
        for i in range(3))
    barco = g(g(_barco_radio(uid, 560, hz, 0.98), vaiven(0, 9, 3.0)), entra(0.0, 110, 0, dur, 2.4))
    m = ondas + r(X0, hz + 20, X1 - X0, H, f"url(#{uid}mar)", 5) + barco
    rnd = random.Random(18)
    for i in range(56):
        x, y = rnd.uniform(-60, 1080), rnd.uniform(hz + 70, H)
        m += (f'<path d="M {f(x)} {f(y)} q 24 -14 50 0" fill="none" stroke="#7fa8d0" stroke-width="6" '
              f'stroke-linecap="round" opacity="0.55">{ciclo("translate", ["0 0", "26 5", "0 0"], rnd.uniform(1.2, 2.4), rnd.random())}</path>')
    foco = (f'<g transform="translate(330 {hz - 180})"><g>{ciclo("rotate", ["58", "24", "58"], 3.4)}'
            '<path d="M 0 0 L -90 820 L 130 820 Z" fill="#fff2c0" opacity="0.16"/></g></g>')
    mason = Actor(MASON, POSES["decidido"], Vista(giro=146), "determinacion", borde="#8dffa8", luz=1,
                  penumbra=0.25, parpadeos=(),
                  claves=[(0.5, {}), (1.4, {"pose": POSES["decidido"].con(cabeza_giro=16)})])
    enc = Encuadre(260, 1700, 1.3)
    return Plano(uid, dur, esc.Capas(f_, m, ""), detras=foco, actores=[(mason, enc, entra(0.0, -90, 60, dur, 0.7))],
                 atmosfera=numeros(181, 14, 90, 940, 220, 560, "#8dffa8", (40, 76), t0=0.4, escalon=0.1)
                 + atm.niebla(uid, 8, 1340, "#5f86a8", 0.4, 5),
                 rotulos=[rotulo("BARCO RUSALKA", 300, 76, t=0.8)], vineta=0.6, foco=(560, 700), t_foto=2.6)


def S019():
    """Apaga la señal (el ataque queda abortado) y Dragovich se hunde en la oscuridad."""
    uid, dur = "S019", DUR["S019"]
    t_corta, t2 = 0.75, 1.75
    escena = cuarto(uid, 760, "#2a3a44", "#141a20", apaga=t_corta, semilla=190)
    abajo = POSES["de_pie"].con(brazo_b=((40, 30), (108, 30)), mano_b="puno", torso=4)
    tira = abajo.con(brazo_b=((24, 40), (50, 60)), torso=14, cabeza_baja=6)
    mason = Actor(MASON, abajo, Vista(giro=28), "determinacion", (0.6, 0), borde="#ff6a5a", luz=1,
                  claves=[(0.45, {}), (t_corta, {"pose": tira, "expresion": "furia"})])
    enc = encuadrar("medio", mason.esqueleto(), x=380, ajuste=0.86, dy=150)
    mano = enc.punto(mason.esqueleto().marca("mano_b"))
    arriba = enc.punto(mason.esqueleto(dict(pose=abajo.con(mano_b="puno"), expresion="neutral",
                                            mirada=(0, 0))).marca("mano_b"))
    px, py = mano[0] + 40, mano[1] + 170
    caja = r(px - 90, py - 40, 180, 230, "#3a404e", 9, 14) + circ(px, py, 22, "#c9ced8", 7)
    brazo = (p_(f"M {f(px)} {f(py)} L {f(arriba[0])} {f(arriba[1])}", borde=32)
             + p_(f"M {f(px)} {f(py)} L {f(arriba[0])} {f(arriba[1])}", borde=18, color="#aab2c2"))
    baja = (f'<g transform="translate({f(px)} {f(py)})"><g>'
            + transforma("rotate", [0.45, t_corta], ["0", str(round(
                math.degrees(math.atan2(mano[1] - py, mano[0] - px) - math.atan2(arriba[1] - py, arriba[0] - px))))],
                dur, SUAVE)
            + f'<g transform="translate({f(-px)} {f(-py)})">{brazo}{circ(arriba[0], arriba[1], 34, ROJO, 9)}</g></g></g>')
    corte = (aparece(en(700, 420, r(-190, -70, 380, 140, "#12060a", 8, 16) + texto(0, 22, "ABORTADO", 58, "#ff5a5a"),
                        1.0, -5), t_corta + 0.15, 0.12))
    # bajo el agua: Dragovich se aleja hacia el fondo
    agua = (grad(f"{uid}agua", [(0, "#2a6a82"), (0.55, "#0d2c46"), (1, "#030814")])
            + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}agua)"))
    for i, x in enumerate((180, 430, 700, 880)):
        agua += (f'<path d="M {x} -100 L {x - 230} 1700 L {x - 10} 1700 L {x + 60} -100 Z" fill="#9fe8ff" opacity="0.1">'
                 f'<animate attributeName="opacity" dur="{2 + i * 0.4}s" repeatCount="indefinite" values="0.05;0.16;0.05"/></path>')
    flota = POSES["manos_arriba"].con(brazo_a=((76, 10), (120, 20)), brazo_b=((60, 30), (130, 10)),
                                     pierna_a=((14, 20), (6, -20)), pierna_b=((8, -6), (4, -30)))
    drago = fijo(DRAGOVICH, flota, 0, 360, 1.0, uid + "dr", -8, "sorpresa")
    cuerpo = oscurecer(drago, uid + "dr", 0.72)
    hunde = (f'<g transform="translate(512 760)"><g>'
             f'{transforma("translate", [t2, dur], ["0 -70", "20 130"], dur, "0.3 0.2 0.6 1")}<g>'
             f'{transforma("rotate", [t2, dur], ["-10", "14"], dur, SUAVE)}<g>'
             f'{transforma("scale", [t2, dur], ["1", "0.74"], dur, SUAVE)}{cuerpo}</g></g></g></g>')
    rnd = random.Random(19)
    burbujas = "".join(
        f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rnd.uniform(7, 24))}" fill="none" stroke="#cdf4ff" stroke-width="5" opacity="0.8">'
        f'<animate attributeName="cy" dur="{f(rnd.uniform(1.6, 2.8))}s" begin="{f(-rnd.uniform(0, 2))}s" '
        f'repeatCount="indefinite" values="{f(y)};{f(y - 500)}"/></circle>'
        for x, y in ((rnd.uniform(300, 730), rnd.uniform(500, 1250)) for _ in range(26)))
    panel = aparece(agua + hunde + burbujas, t2, 0.25)
    return Plano(uid, dur, escena, detras=caja, actores=[(mason, enc), (baja, None)], delante=corte,
                 atmosfera=destello(t_corta, "#ff5a5a", 0.4) + panel,
                 vineta=0.62, foco=(512, 720), t_foto=2.75)


def S020():
    """Un tablón de desconocidos con sus cifras: ¿quién más recibió la orden?"""
    uid, dur = "S020", DUR["S020"]
    f_ = esc._habitacion(uid, 980, "#35404a", "#181b22")
    m = r(70, 370, 884, 880, "#7a5c3e", 14, 14)
    gentes = (INTERROGADOR, SOLDADO, DRAGOVICH.con(accesorios=()), MASON.con(accesorios=()),
              REZNOV.con(accesorios=()), INTERROGADOR.con(pelo=("calvo", "#222222")))
    rnd = random.Random(20)
    puntos, fichas = [], ""
    for i, p in enumerate(gentes):
        x, y = 235 + (i % 3) * 277, 570 + (i // 3) * 370
        giro = rnd.uniform(-5, 5)
        cid = f"{uid}f{i}"
        sombra = silueta(fijo(p, POSES["de_pie"], 0, 370, 0.66, cid + "p"), cid + "p", "#141826")
        ficha = (r(-112, -150, 224, 300, "#efe9da", 8, 6) + r(-94, -132, 188, 220, "#a9b0b8", 5)
                 + f'<clipPath id="{cid}"><rect x="-94" y="-132" width="188" height="220"/></clipPath>'
                 + f'<g clip-path="url(#{cid})">{sombra}</g>' + texto(0, 10, "?", 110, "#ffffff", 14))
        ficha += "".join(numeros(200 + i * 7 + k, 1, -54 + k * 36, -53 + k * 36, 134, 135, ROJO, (50, 51), 1.0)
                         for k in range(4))
        fichas += aparece(g(en(x, y, ficha + chincheta(0, -140), 1.0, giro), entra(0.08 + i * 0.16, 0, -70, dur, 0.4)),
                          0.08 + i * 0.16, 0.18)
        puntos.append((x, y - 140))
    hilo = "M " + " L ".join(f"{puntos[i][0]} {puntos[i][1]}" for i in (0, 4, 2, 5, 1, 3))
    hilo = (f'<path d="{hilo}" fill="none" stroke="{ROJO}" stroke-width="8" stroke-linejoin="round" '
            f'stroke-dasharray="2600" stroke-dashoffset="2600"><animate attributeName="stroke-dashoffset" begin="1.2s" '
            f'dur="2s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="2600;0"/></path>')
    return Plano(uid, dur, esc.Capas(f_, m, ""), actores=[(hilo, None), (fichas, None)],
                 delante=lampara(uid, 512, 60, 520, 1100),
                 atmosfera=numeros(201, 8, 100, 920, 1270, 1430, FOSFORO, (48, 80)),
                 vineta=0.7, foco=(512, 750), t_foto=3.6)


def S021():
    """Despacho presidencial en penumbra: Mason mira a quien ve el vídeo."""
    uid, dur = "S021", DUR["S021"]
    hz = 860
    f_ = grad(f"{uid}pared", [(0, "#0c1020"), (1, "#27304a")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}pared)")
    m = ""
    for x in (190, 420, 650):
        d = f"M {x} 1000 V 430 Q {x + 92} 340 {x + 184} 430 V 1000 Z"
        m += p_(d, "#3f5a86", 14) + p_(f"M {x + 92} 390 V 1000 M {x} 640 H {x + 184} M {x} 840 H {x + 184}", borde=10)
        m += p_(f"M {x - 40} 360 C {x + 30} 560 {x - 10} 800 {x + 26} 1040 L {x - 60} 1040 Z", "#41202c", 8)
    for x, col in ((130, "#8a2e3a"), (894, "#2c4a86")):
        m += (p_(f"M {x} 1150 V 420", borde=15) + p_(f"M {x} 1150 V 420", borde=7, color="#b8933a") + circ(x, 408, 18, "#b8933a", 6)
              + p_(f"M {x} 440 q {60 if x < 512 else -60} 90 {18 if x < 512 else -18} 420 q -20 40 {-18 if x < 512 else 18} 30 Z", col, 8))
    # silla vacía y escritorio
    m += (p_("M 560 1090 C 540 800 590 690 690 690 C 790 690 840 800 820 1090 Z", "#2a1a18", 10)
          + r(X0, 1060, X1 - X0, 60, "#4a2a1c", 10, 6) + r(X0, 1115, X1 - X0, 500, "#2c180f", 10)
          + p_("M 770 1060 v -90", borde=12) + p_("M 718 975 q 52 -60 104 0 Z", "#2f6e55", 8)
          + atm.brillo(uid, 770, 1010, 220, 150, "#ffd98a", 0.6))
    base = POSES["de_pie"].con(cabeza_baja=14, cabeza_ladeo=-6)
    mason = Actor(MASON, base, Vista(giro=14), "tristeza", (0, 0.6), borde="#8dffa8", luz=1, parpadeos=(1.3, 3.0),
                  claves=[(0.4, {}), (1.3, {"pose": POSES["de_pie"].con(cabeza_baja=8), "expresion": "determinacion",
                                             "mirada": (0, 0)})])
    enc = encuadrar("primer", mason.esqueleto(), x=360, ajuste=0.64, dy=290)
    sombra = (f'<defs><linearGradient id="{uid}mitad" x1="0" y1="0" x2="1" y2="0"><stop offset="0.35" stop-color="#02030a" '
              f'stop-opacity="0.62"/><stop offset="0.6" stop-color="#02030a" stop-opacity="0"/></linearGradient></defs>'
              f'<rect width="{W}" height="{H}" fill="url(#{uid}mitad)"/>')
    return Plano(uid, dur, esc.Capas(f_, m, ""), actores=[(mason, enc)],
                 atmosfera=sombra + numeros(211, 20, 90, 940, 220, 1300, FOSFORO, (44, 92), 0.85,
                                            t0=0.3, escalon=0.1, evitar=(100, 500, 600, 1090))
                 + atm.polvo(212, 24, "#ffe0a0", 300, 1200, 0.5),
                 rotulos=[rotulo("¿TÚ QUÉ CREES?", 320, 82, t=1.2)], vineta=0.76, foco=(470, 700), t_foto=2.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ================================================================ hojas de reparto

def _lamina(cuerpo, color, sombras):
    suelos = "".join(f'<ellipse cx="{x}" cy="1310" rx="{rx}" ry="30" fill="#05040f" opacity="0.18"/>' for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{color}"/>{suelos}{cuerpo}</svg>')


def hoja_personaje(nombre):
    pie = POSES["de_pie"]
    uid = "hoja" + nombre
    if nombre == "interrogador":
        cuerpo = oscurecer(fijo(INTERROGADOR, pie, 290, 1300, 1.12, uid + "a", 10, "desprecio")
                           + fijo(INTERROGADOR.con(pelo=("calvo", "#3a302a")), pie, 735, 1300, 1.12, uid + "b", -10,
                                  "furia"), uid, 0.42)
        return _lamina(cuerpo, "#e6e8ec", ((290, 190), (735, 190)))
    p, giro, expr = {"mason": (MASON, 8, "determinacion"), "reznov": (REZNOV, -8, "determinacion"),
                     "dragovich": (DRAGOVICH, 8, "desprecio")}[nombre]
    return _lamina(fijo(p, pie, 512, 1300, 1.4, uid, giro, expr), "#e6e8ec", ((512, 250),))


HOJAS = ("mason", "reznov", "dragovich", "interrogador")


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
