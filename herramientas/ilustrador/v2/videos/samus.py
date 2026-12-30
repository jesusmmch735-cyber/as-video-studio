"""
«Super Metroid: Samus y el bebé Metroide»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/samus.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/samus.py S003 ridley     # algo suelto

Salida: data/ilustraciones/super_metroid_la_historia_de_samus/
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
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, mezcla, suave, capsula, union,  # noqa: E402
                     escribir, transforma, ciclo, ciclo_attr, LLEGA, ARRANCA, SUAVE)
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "super_metroid_la_historia_de_samus"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-06" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r_ = esc._rect
p_ = esc._path
grad = esc._grad
Capas = esc.Capas

NARANJA = "#f28a1c"
ROJO = "#cf3a2c"
AMARILLO = "#f8c332"
VISOR = "#5dffb0"
CANON = "#4e8a6c"
VERDE = "#7dffa6"
MORADO = "#7b3fb8"


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0, sx=1):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s * sx)} {f(s)})">{contenido}</g>'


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


def se_va(svg, t, fundido=0.4, desde=1):
    return (f'<g opacity="{desde}"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" values="{desde};0"/>{svg}</g>')


def destello(t, color="#d8f6ff", op=0.7, dur=0.4):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def elip(x, y, rx, ry, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} '
            f'opacity="{f(op)}">{extra}</ellipse>')


def cielo(uid, paradas):
    return grad(f"{uid}cielo", paradas) + r_(-200, -240, W + 400, H + 480, f"url(#{uid}cielo)")


def estrellas(semilla, n=140, y0=-100, y1=1500, brillan=18):
    rnd = random.Random(semilla)
    out = []
    for i in range(n):
        x, y = rnd.uniform(-100, W + 100), rnd.uniform(y0, y1)
        rad = rnd.uniform(1.2, 3.6)
        extra = ciclo_attr("opacity", [1, 0.2, 1], rnd.uniform(1.2, 3), rnd.uniform(0, 2)) if i < brillan else ""
        out.append(circ(x, y, rad * (1.6 if i < brillan else 1), "#ffffff", 0, rnd.uniform(0.4, 0.95), extra))
    return "".join(out)


def chispas(semilla, cx, cy, n=30, color="#ffd35a", t=0.2, radio=300, dur=0.9, lado=(8, 20)):
    """Partículas que salen disparadas desde un punto y se apagan."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        a, d = rnd.uniform(0, 2 * math.pi), rnd.uniform(radio * 0.35, radio)
        s = rnd.uniform(*lado)
        ti = t + rnd.uniform(0, 0.25)
        out += (f'<rect x="{f(cx - s / 2)}" y="{f(cy - s / 2)}" width="{f(s)}" height="{f(s)}" rx="3" '
                f'fill="{color}" opacity="0"><animate attributeName="opacity" begin="{f(ti)}s" dur="{f(dur)}s" '
                f'fill="freeze" keyTimes="0;0.1;0.7;1" values="0;1;1;0"/><animateTransform '
                f'attributeName="transform" type="translate" begin="{f(ti)}s" dur="{f(dur)}s" fill="freeze" '
                f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" '
                f'values="0 0;{f(d * math.cos(a))} {f(d * math.sin(a))}"/></rect>')
    return out


def corriente(semilla, x0, y0, x1, y1, color, n=16, periodo=0.9, rad=11, curva=90):
    """Energía que viaja de (x0,y0) a (x1,y1) en bolitas."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        c = rnd.uniform(-curva, curva)
        mx, my = (x0 + x1) / 2 + c, (y0 + y1) / 2 - abs(c) * 0.6
        rr = rad * rnd.uniform(0.6, 1.4)
        out += (f'<circle r="{f(rr)}" fill="{color}"><animateMotion dur="{f(periodo)}s" '
                f'begin="{f(-periodo * i / n)}s" repeatCount="indefinite" '
                f'path="M {f(x0)} {f(y0)} Q {f(mx)} {f(my)} {f(x1)} {f(y1)}"/>'
                + ciclo_attr("opacity", [0.3, 1, 0.3], periodo, periodo * i / n) + "</circle>")
    return out


def corazon(x, y, s, t=0.0, color="#ff6f9c", dy=-90):
    d = "M 0 22 C -34 -2 -34 -34 -13 -34 C -4 -34 0 -26 0 -20 C 0 -26 4 -34 13 -34 C 34 -34 34 -2 0 22 Z"
    cuerpo = f'<path d="{d}" fill="{color}" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round"/>'
    return en(x, y, aparece(g(cuerpo, f'<animateTransform attributeName="transform" type="translate" '
                                      f'begin="{f(t)}s" dur="1.6s" fill="freeze" values="0 0;10 {dy}"/>'), t, 0.2), s)


def plasma_rayo(uid, x0, y0, x1, y1, color, ancho=50, t=0.0, dur_entra=0.18, nucleo="#ffffff"):
    """Rayo que se dispara de un punto a otro (se dibuja con stroke-dash)."""
    largo = math.hypot(x1 - x0, y1 - y0)
    out = ""
    for w, col, op in ((ancho * 1.9, color, 0.3), (ancho, color, 0.95), (ancho * 0.4, nucleo, 1)):
        out += (f'<path d="M {f(x0)} {f(y0)} L {f(x1)} {f(y1)}" fill="none" stroke="{col}" stroke-width="{f(w)}" '
                f'stroke-linecap="round" opacity="{op}" stroke-dasharray="{f(largo)} {f(largo * 2)}" '
                f'stroke-dashoffset="{f(largo)}"><animate attributeName="stroke-dashoffset" begin="{f(t)}s" '
                f'dur="{f(dur_entra)}s" fill="freeze" values="{f(largo)};0"/>'
                + ciclo_attr("stroke-width", [w, w * 1.18, w], 0.22) + "</path>")
    return aparece(out, t, 0.05)


# ================================================================ Samus

# poses: brazo_a es el del cañón (a la izquierda de la pantalla de frente; el
# cercano de perfil). Ángulos desde la vertical; + abre (frente) o avanza (perfil).
REPOSO = dict(ba=(14, 8), bb=(16, 6), pa=(8, 3), pb=(8, 3), inc=0, cab=0, carga=0.25)


def pose(**c):
    p = dict(REPOSO)
    p.update(c)
    return p


HEROE = pose(ba=(28, 12), bb=(32, -26), pa=(14, 6), pb=(14, 6))
APUNTA_F = pose(ba=(84, 96), bb=(30, -20), pa=(20, 6), pb=(18, 6), carga=1.0)


def _v(o, ang, largo, lado=1):
    a = math.radians(ang)
    return (o[0] + lado * math.sin(a) * largo, o[1] + math.cos(a) * largo)


def _pieza(d, color, o, **mas):
    return N("path", d=d, fill=color, stroke=TINTA, stroke_width=o, stroke_linejoin="round",
             stroke_linecap="round", **mas)


def _linea(d, color, o, op=1.0):
    return N("path", d=d, fill="none", stroke=color, stroke_width=o, stroke_linejoin="round",
             stroke_linecap="round", opacity=op)


def _elipse(c, rx, ry, color, o=0.0, op=1.0, extra=""):
    a = dict(cx=c[0], cy=c[1], rx=rx, ry=ry, fill=color, opacity=op, extra=extra)
    if o:
        a.update(stroke=TINTA, stroke_width=o)
    return N("ellipse", **a)


def _canon(codo, boca, o, carga, uid):
    """El cañón: tubo grueso verde con anillos y boca que se carga."""
    dx, dy = boca[0] - codo[0], boca[1] - codo[1]
    lar = math.hypot(dx, dy) or 1
    ux, uy = dx / lar, dy / lar
    ang = math.degrees(math.atan2(uy, ux))

    def pt(k, lat):
        return (codo[0] + dx * k - uy * lat, codo[1] + dy * k + ux * lat)

    def anillo(k, ancho, color):
        a, b = pt(k, ancho), pt(k, -ancho)
        return _linea(f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", color, 14)

    cuerpo = [pt(0.05, 36), pt(0.35, 56), pt(0.95, 50), pt(1.02, 30), pt(1.02, -30), pt(0.95, -50),
              pt(0.35, -56), pt(0.05, -36)]
    return G(
        _pieza("M " + " L ".join(f"{f(x)} {f(y)}" for x, y in cuerpo) + " Z", CANON, o * 1.1),
        _linea(f"M {f(pt(0.3, 34)[0])} {f(pt(0.3, 34)[1])} L {f(pt(0.9, 30)[0])} {f(pt(0.9, 30)[1])}",
               claro(CANON, 0.35), 12),
        anillo(0.45, 46, TINTA), anillo(0.45, 40, "#a8e8c0"),
        anillo(0.82, 44, TINTA), anillo(0.82, 38, AMARILLO),
        T("translate", f"{f(boca[0])} {f(boca[1])}",
          T("rotate", ang,
            _elipse((0, 0), 16, 36, "#1c2d27", o),
            _elipse((3, 0), 9, 22, VISOR, 0, min(1.0, carga + 0.15)),
            G(_elipse((14, 0), 44, 44, VISOR, 0, carga * 0.35),
              _elipse((10, 0), 24, 24, "#eafff4", 0, carga * 0.8),
              extra=ciclo("scale", ["1", "1.22", "1"], 0.45)))))


def _hombrera(c, r, o, lado, frente=True):
    cx, cy = c
    return G(
        _elipse(c, r, r * 0.96, NARANJA, o * 1.25),
        _linea(f"M {f(cx - r * 0.72)} {f(cy - r * 0.28)} Q {f(cx - r * 0.45)} {f(cy - r * 0.82)} {f(cx + r * 0.1)} "
               f"{f(cy - r * 0.76)}", claro(NARANJA, 0.45), o * 1.8),
        _pieza(f"M {f(cx - r * 0.93)} {f(cy + r * 0.22)} Q {f(cx)} {f(cy + r * 0.6)} {f(cx + r * 0.93)} "
               f"{f(cy + r * 0.22)} Q {f(cx + r * 0.7)} {f(cy + r * 0.86)} {f(cx)} {f(cy + r * 0.94)} "
               f"Q {f(cx - r * 0.7)} {f(cy + r * 0.86)} {f(cx - r * 0.93)} {f(cy + r * 0.22)} Z",
               oscuro(NARANJA, 0.22), o * 0.8),
        _elipse((cx + lado * r * 0.2, cy - r * 0.06), r * 0.3, r * 0.3, ROJO, o * 0.9, 1 if frente else 0),
        _elipse((cx + lado * r * 0.2 - r * 0.08, cy - r * 0.14), r * 0.09, r * 0.09, "#ffb0a0", 0,
                1 if frente else 0))


def _bota(tobillo, rodilla, o, mira=0.0):
    x, y = tobillo
    return G(
        union([(((rodilla[0] + x) / 2, (rodilla[1] + y) / 2), 40, (x, y - 8), 56)], NARANJA, o),
        _pieza(f"M {f(x - 58)} {f(y - 18)} Q {f(x)} {f(y - 40)} {f(x + 58)} {f(y - 18)} L {f(x + 68 + mira)} "
               f"{f(y + 30)} Q {f(x + mira)} {f(y + 46)} {f(x - 68 + mira)} {f(y + 30)} Z", ROJO, o * 1.1),
        _linea(f"M {f(x - 44)} {f(y - 14)} Q {f(x)} {f(y - 30)} {f(x + 44)} {f(y - 14)}", AMARILLO, 12))


def _puno(c, o):
    x, y = c
    return G(_elipse((x, y), 34, 36, ROJO, o),
             _linea(f"M {f(x - 16)} {f(y + 8)} l 6 18 M {f(x + 4)} {f(y + 12)} l 2 18", TINTA, o * 0.7))


# ---------------------------------------------------------------- casco y cara

def casco(vista, uid, o, visor=VISOR, brillo_t=0.2, ladeo_visor=0.0):
    """El casco en coordenadas de cabeza (radio ~100). vista: f, 34, l, e."""
    dx = {"f": 0, "34": 30, "l": 62, "e": 0}[vista]
    frente = vista != "e"
    perfil = vista == "l"
    cupula = ("M -112 14 C -122 -84 -74 -134 0 -134 C 74 -134 122 -84 112 14 C 110 66 74 108 36 120 "
              "L -36 120 C -74 108 -110 66 -112 14 Z")
    out = [_pieza(cupula, ROJO, o * 1.25),
           _linea("M -84 -74 C -66 -110 -36 -122 -6 -122", claro(ROJO, 0.4), o * 1.8),
           _pieza(f"M {f(-26 + dx * 0.5)} -133 Q {f(dx * 0.5)} -140 {f(26 + dx * 0.5)} -133 L {f(14 + dx * 0.7)} -62 "
                  f"L {f(-14 + dx * 0.7)} -62 Z", AMARILLO, o * 0.9)]
    if frente:
        ancho = 62 if perfil else 96
        x0, x1 = dx - ancho, min(116, dx + ancho)
        mascara = (f"M {f(x0 - 10)} -52 Q {f(dx)} -84 {f(x1 + 2)} -52 L {f(x1 - 6)} 34 Q {f(x1 - 20)} 92 "
                   f"{f(dx + 26)} 108 L {f(dx - 26)} 108 Q {f(x0 + 10)} 92 {f(x0 - 2)} 34 Z")
        vis = (f"M {f(x0 + 6)} -40 Q {f(dx)} -62 {f(x1 - 4)} -40 L {f(x1 - 14)} -4 Q {f(dx + 40)} 6 {f(dx + 22)} 4 "
               f"L {f(dx + 17)} 62 L {f(dx - 17)} 62 L {f(dx - 22)} 4 Q {f(dx - 40)} 6 {f(x0 + 16)} -4 Z")
        out += [
            _pieza(mascara, NARANJA, o),
            _elipse((dx, -6), ancho * 1.15, 62, visor, 0, 0.16),
            _pieza(vis, visor, o * 1.1),
            N("clipPath", [N("path", d=vis)], id=f"{uid}vis"),
            G(N("path", d=f"M {f(x0)} -4 Q {f(dx)} -22 {f(x1)} -4 L {f(x1)} 70 L {f(x0)} 70 Z",
                fill="#0f7a5a", opacity=0.55),
              G(N("path", d="M -30 -80 L 4 -80 L -34 70 L -68 70 Z M 18 -80 L 30 -80 L -8 70 L -20 70 Z",
                  fill="#ffffff", opacity=0.7),
                extra=f'<animateTransform attributeName="transform" type="translate" begin="{f(brillo_t)}s" '
                      f'dur="2.4s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.45;1" '
                      f'keySplines="0.45 0 0.55 1;0 0 1 1" values="{f(dx - 180)} 0;{f(dx + 220)} 0;{f(dx + 220)} 0"/>'),
              clip_path=f"url(#{uid}vis)"),
            _linea(f"M {f(x0 + 26)} -34 Q {f(dx - 30)} -46 {f(dx - 8)} -46", "#effff8", o * 1.2),
            _linea(f"M {f(dx - 30)} 80 L {f(dx + 30)} 80 M {f(dx - 20)} 94 L {f(dx + 20)} 94", TINTA, o * 0.8),
        ]
    else:
        out += [_linea("M 0 -134 L 0 120", TINTA, o),
                _pieza("M -60 40 L 60 40 L 44 100 L -44 100 Z", NARANJA, o)]
    for lado in (-1, 1):
        ver = 0 if (perfil and lado > 0) else 1
        ex = -18 if perfil else lado * 108
        out.append(_elipse((ex, 16), 24 if perfil else 16, 34, AMARILLO, o, ver))
        out.append(_elipse((ex, 16), 10, 16, "#2a4a3c", 0, ver))
    return G(*out)


SAMUS_CARA = Personaje("samus", piel="#f4cbab", pelo=("calvo", "#e9bc53"), ojos="#2f8f9c",
                       mandibula="fina", accesorios=())
PELO = "#f2c552"


def cara_samus(vista, uid, o, expr="neutral", mirada=(0, 0)):
    """La Samus sin casco: rubia con coleta."""
    psi = {"f": 0.0, "34": 0.38, "l": 1.1, "e": math.pi}[vista]
    s = math.sin(psi)
    lado_c = -1 if vista != "l" else -0.9
    coleta = _pieza("M " + " ".join((
        f"{f(lado_c * 60)} -106 C {f(lado_c * 190)} -150 {f(lado_c * 208)} -10 {f(lado_c * 160)} 56",
        f"C {f(lado_c * 144)} 104 {f(lado_c * 164)} 136 {f(lado_c * 196)} 156",
        f"C {f(lado_c * 108)} 164 {f(lado_c * 96)} 92 {f(lado_c * 114)} 30",
        f"C {f(lado_c * 126)} -24 {f(lado_c * 110)} -58 {f(lado_c * 60)} -106 Z")), PELO, o * 1.1)
    detras = _pieza("M -102 -30 C -114 -100 -60 -132 0 -132 C 60 -132 114 -100 102 -30 L 106 50 "
                    "Q 84 70 70 44 L -70 44 Q -84 70 -106 50 Z", oscuro(PELO, 0.18), o)
    cab = cara.cabeza(SAMUS_CARA, psi, expr, mirada, uid, o, -1, None)
    pestanas = []
    for lado in (-1, 1):
        x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
        xo = x + lado * 24 * k
        pestanas.append(_linea(f"M {f(xo - lado * 4)} -20 l {f(lado * 14 * k)} -8 M {f(xo)} -11 l {f(lado * 14 * k)} -1",
                               TINTA, o * 0.9, vis))
    cx = 60 * s
    flequillo = _pieza(f"M -106 2 C -124 -96 -66 -144 4 -142 C 82 -140 122 -90 106 2 C 98 -30 86 -48 70 -58 "
                       f"C {f(66 + cx * 0.4)} -40 {f(40 + cx)} -34 {f(26 + cx)} -36 C {f(40 + cx)} -52 {f(34 + cx)} -66 "
                       f"{f(30 + cx)} -74 C {f(6 + cx)} -48 {f(-50 + cx)} -40 -76 -56 C -92 -40 -98 -20 -106 2 Z",
                       PELO, o * 1.1)
    mechon = _pieza("M -100 -30 C -112 30 -92 62 -108 100 C -76 86 -72 40 -80 -20 Z", PELO, o * 0.9)
    goma = _elipse((-90, -92), 18, 22, ROJO, o)
    reflejo = _linea("M -56 -108 C -36 -124 -8 -128 16 -124", claro(PELO, 0.5), o * 1.8)
    return G(coleta, detras, cab, *pestanas, mechon, flequillo, reflejo, goma)


# ---------------------------------------------------------------- cuerpo

def _samus_frente(p, uid, o, cabeza_nodo, espalda=False):
    lados = {"a": -1, "b": 1}
    if espalda:
        lados = {"a": 1, "b": -1}
    pies, piernas = {}, {}
    for n, lado in lados.items():
        muslo, esp = p["p" + n]
        cadera = (lado * 52, -300)
        rod = _v(cadera, muslo, 148, lado)
        tob = _v(rod, esp, 138, lado)
        piernas[n] = (cadera, rod, tob)
    base = max(t[1] for _, _, t in piernas.values()) + 36
    base = max(base, max(r[1] for _, r, _ in piernas.values()) + 40)
    dy = -base
    inc = p["inc"]

    def P(q):
        return (q[0], q[1] + dy)

    brazos = {}
    for n, lado in lados.items():
        h, c = p["b" + n]
        hom = (lado * 132 + inc * 0.6, -486 + dy)
        codo = _v(hom, h, 106, lado)
        mano = _v(codo, c, 112, lado)
        brazos[n] = (hom, codo, mano)

    partes_piernas = []
    for n in ("a", "b"):
        cad, rod, tob = (P(q) for q in piernas[n])
        partes_piernas.append(G(
            union([(cad, 46, rod, 34)], NARANJA, o),
            _bota(tob, rod, o, lados[n] * 8),
            _elipse(rod, 40, 34, AMARILLO, o),
            _elipse(rod, 15, 13, ROJO, o * 0.6)))

    ix = inc * 0.6

    def Q(x, y):
        return f"{f(x + ix * min(1, (-y - 300) / 200))} {f(y + dy)}"

    pelvis = _pieza(f"M {Q(-82, -352)} L {Q(82, -352)} L {Q(90, -296)} Q {Q(40, -262)} {Q(0, -262)} "
                    f"Q {Q(-40, -262)} {Q(-90, -296)} Z", ROJO, o * 1.1)
    cintura = _pieza(f"M {Q(-58, -412)} L {Q(58, -412)} L {Q(72, -340)} L {Q(-72, -340)} Z", "#8a2b30", o)
    pecho = _pieza(f"M {Q(-118, -520)} Q {Q(0, -556)} {Q(118, -520)} Q {Q(124, -440)} {Q(76, -398)} "
                   f"Q {Q(0, -374)} {Q(-76, -398)} Q {Q(-124, -440)} {Q(-118, -520)} Z", NARANJA, o * 1.2)
    if not espalda:
        detalle = G(
            _pieza(f"M {Q(-98, -508)} Q {Q(0, -486)} {Q(98, -508)} Q {Q(86, -444)} {Q(0, -424)} "
                   f"Q {Q(-86, -444)} {Q(-98, -508)} Z", ROJO, o * 0.9),
            _elipse((ix, -466 + dy), 27, 27, AMARILLO, o),
            _elipse((ix, -466 + dy), 13, 13, VISOR, 0, 1, ciclo_attr("opacity", [1, 0.45, 1], 1.4)),
            _pieza(f"M {Q(-36, -346)} L {Q(36, -346)} L {Q(20, -300)} L {Q(-20, -300)} Z", AMARILLO, o * 0.8),
            _linea(f"M {Q(-44, -396)} L {Q(44, -396)} M {Q(-48, -374)} L {Q(48, -374)}", TINTA, o * 0.7))
    else:
        detalle = G(
            _pieza(f"M {Q(-76, -520)} L {Q(76, -520)} L {Q(58, -418)} L {Q(-58, -418)} Z", ROJO, o),
            _elipse((ix - 30, -468 + dy), 17, 17, VISOR, o * 0.6),
            _elipse((ix + 30, -468 + dy), 17, 17, VISOR, o * 0.6),
            _pieza(f"M {Q(-60, -350)} L {Q(60, -350)} L {Q(48, -318)} L {Q(-48, -318)} Z", AMARILLO, o * 0.8),
            _linea(f"M {Q(0, -412)} L {Q(0, -350)}", TINTA, o))
    cuello = _pieza(f"M {Q(-58, -566)} L {Q(58, -566)} L {Q(74, -522)} L {Q(-74, -522)} Z", AMARILLO, o)

    brazos_svg = {}
    for n in ("a", "b"):
        hom, codo, mano = brazos[n]
        if n == "a":
            boca = (codo[0] + (mano[0] - codo[0]) * 1.28, codo[1] + (mano[1] - codo[1]) * 1.28)
            brazos_svg[n] = G(union([(hom, 40, codo, 32)], oscuro(NARANJA, 0.1), o),
                              _elipse(codo, 34, 34, AMARILLO, o), _canon(codo, boca, o, p["carga"], uid))
        else:
            med = ((codo[0] + mano[0]) / 2, (codo[1] + mano[1]) / 2)
            brazos_svg[n] = G(union([(hom, 40, codo, 32)], oscuro(NARANJA, 0.1), o),
                              union([(codo, 34, med, 44), (med, 44, mano, 30)], NARANJA, o),
                              _elipse(codo, 34, 34, AMARILLO, o), _puno(mano, o))
    hombreras = [_hombrera(brazos[n][0], 84, o, lados[n], not espalda) for n in ("a", "b")]
    cabeza = T("translate", f"{f(ix)} {f(-612 + dy)}",
               T("rotate", p["cab"], T("scale", 0.86, cabeza_nodo)))
    return G(*partes_piernas, pelvis, cintura, pecho, detalle, cuello,
             brazos_svg["b"], brazos_svg["a"], cabeza if espalda else G(), *hombreras,
             G() if espalda else cabeza)


def _samus_perfil(p, uid, o, cabeza_nodo):
    """Perfil mirando a la derecha; el cañón es el brazo cercano."""
    piernas = {}
    for n, x in (("a", 10), ("b", -12)):
        muslo, esp = p["p" + n]
        cad = (x, -300)
        rod = _v(cad, muslo, 148)
        tob = _v(rod, esp, 138)
        piernas[n] = (cad, rod, tob)
    base = max(max(t[1] + 36, r[1] + 40) for _, r, t in piernas.values())
    dy = -base
    ix = p["inc"]

    def P(q):
        return (q[0], q[1] + dy)

    def Q(x, y):
        return f"{f(x + ix * max(0, min(1.2, (-y - 300) / 200)))} {f(y + dy)}"

    legs = {}
    for n in ("a", "b"):
        cad, rod, tob = (P(q) for q in piernas[n])
        col = NARANJA if n == "a" else oscuro(NARANJA, 0.28)
        legs[n] = G(union([(cad, 46, rod, 34)], col, o), _bota(tob, rod, o, 22), _elipse(rod, 36, 34, AMARILLO, o))
    brazos = {}
    for n, x in (("a", -6), ("b", 14)):
        h, c = p["b" + n]
        hom = (x + ix * 0.95, -486 + dy)
        codo = _v(hom, h, 106)
        mano = _v(codo, c, 112)
        brazos[n] = (hom, codo, mano)
    hom, codo, mano = brazos["b"]
    lejos = G(union([(hom, 38, codo, 30), (codo, 34, mano, 30)], oscuro(NARANJA, 0.28), o), _puno(mano, o),
              _hombrera((hom[0] + 26, hom[1] - 8), 66, o, 1, False))
    pelvis = _pieza(f"M {Q(-62, -356)} L {Q(60, -356)} Q {Q(78, -300)} {Q(40, -268)} L {Q(-36, -266)} "
                    f"Q {Q(-80, -292)} {Q(-62, -356)} Z", ROJO, o * 1.1)
    cintura = _pieza(f"M {Q(-44, -414)} L {Q(48, -414)} L {Q(56, -346)} L {Q(-54, -346)} Z", "#8a2b30", o)
    mochila = _pieza(f"M {Q(-58, -548)} Q {Q(-132, -520)} {Q(-112, -430)} Q {Q(-96, -392)} {Q(-52, -404)} Z",
                     ROJO, o)
    pecho = _pieza(f"M {Q(-72, -524)} Q {Q(10, -560)} {Q(76, -522)} Q {Q(116, -456)} {Q(52, -400)} "
                   f"Q {Q(0, -386)} {Q(-50, -404)} Q {Q(-92, -462)} {Q(-72, -524)} Z", NARANJA, o * 1.2)
    luz = _elipse((64 + ix * 0.8, -462 + dy), 16, 22, VISOR, o * 0.8)
    cuello = _pieza(f"M {Q(-40, -566)} L {Q(46, -566)} L {Q(58, -520)} L {Q(-52, -520)} Z", AMARILLO, o)
    hom, codo, mano = brazos["a"]
    boca = (codo[0] + (mano[0] - codo[0]) * 1.28, codo[1] + (mano[1] - codo[1]) * 1.28)
    cerca = G(union([(hom, 40, codo, 32)], NARANJA, o), _elipse(codo, 34, 34, AMARILLO, o),
              _canon(codo, boca, o, p["carga"], uid))
    cabeza = T("translate", f"{f(ix * 1.1 + 4)} {f(-612 + dy)}",
               T("rotate", p["cab"], T("scale", 0.86, cabeza_nodo)))
    return G(lejos, mochila, legs["b"], legs["a"], pelvis, cintura, pecho, luz, cuello, cabeza, cerca,
             _hombrera((brazos["a"][0][0], brazos["a"][0][1] - 4), 80, o, 1))


def samus(uid, x, y, s, claves, dur, vista="f", cabeza="casco", expr="neutral", espejo=False,
          respira=True, visor=VISOR, mirada=(0, 0)):
    """
    Samus colocada con los pies en (x, y). `claves` = [(t, pose), ...] o una pose.
    vista: f (frente), 34, l (perfil), e (espalda). cabeza: casco | cara.
    `expr` puede ser una lista, una expresión por clave.
    """
    if isinstance(claves, dict):
        claves = [(0, claves)]
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    exprs = expr if isinstance(expr, list) else [expr] * len(claves)
    arboles = []
    for i, (_, p) in enumerate(claves):
        cab = (casco(vista, uid, o / 0.86, visor) if cabeza == "casco"
               else cara_samus(vista, uid, o / 0.86, exprs[i], mirada))
        if vista == "l":
            arboles.append(_samus_perfil(p, uid, o, cab))
        else:
            arboles.append(_samus_frente(p, uid, o, cab, vista == "e"))
    tiempos = [t for t, _ in claves]
    if len(arboles) > 1 and tiempos[-1] < dur:
        tiempos, arboles = tiempos + [dur], arboles + [arboles[-1]]
    cuerpo = escribir(arboles, tiempos if len(arboles) > 1 else None, dur, SUAVE)
    if respira:
        cuerpo = g(cuerpo, ciclo("translate", ["0 0", "0 -7", "0 0"], 2.2))
    return en(x, y, cuerpo, s, 0, -1 if espejo else 1)


def sombra(x, y, rx, op=0.45):
    return elip(x, y, rx, rx * 0.17, "#08051a", 0, op)


def cabeza_suelta(uid, x, y, s, vista="f", cabeza="casco", expr="neutral", visor=VISOR, mirada=(0, 0)):
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    n = casco(vista, uid, o, visor) if cabeza == "casco" else cara_samus(vista, uid, o, expr, mirada)
    return en(x, y, escribir([n]), s)


# ================================================================ Metroide

def metroide(uid, x, y, r, fase=0.0, color="#63f08c", nucleo="#ff3d4f", rebote=16, periodo=1.5,
             colmillos=True, halo=True, op=0.66):
    """Medusa translúcida con núcleos rojos y colmillos; late, flota y rebota."""
    o = max(4.0, min(10.0, 3 + r / 40))
    k = r / 100
    gid = f"{uid}met"
    cupula = ("M -108 10 C -112 -76 -60 -112 0 -112 C 60 -112 112 -76 108 10 C 106 48 82 62 58 52 "
              "C 40 78 14 70 0 58 C -14 70 -40 78 -58 52 C -82 62 -106 48 -108 10 Z")
    garras = ""
    if colmillos:
        for lado, x0, largo, giro in ((-1, -66, 1.0, 1.1), (-1, -28, 0.8, 0.6), (1, 28, 0.8, 0.6), (1, 66, 1.0, 1.1)):
            d = (f"M {x0 - 17} 38 C {x0 - 14 + lado * 30} {66 * largo} {x0 + lado * 34} {104 * largo} "
                 f"{x0 - lado * 6} {126 * largo} C {x0 + lado * 8} {96 * largo} {x0 + lado * 2} 74 {x0 + 17} 38 Z")
            garra = (f'<path d="{d}" fill="#f6e9c4" stroke="{TINTA}" stroke-width="{f(o / k)}" '
                     f'stroke-linejoin="round"/>')
            garras += (f'<g>{ciclo("rotate", [f"0 {x0} 40", f"{lado * 11 * giro} {x0} 40", f"0 {x0} 40"], 0.9, fase)}'
                       f'{garra}</g>')
    nucleos = ""
    for i, (nx, ny, nr) in enumerate(((-36, -36, 29), (36, -36, 29), (0, 8, 33))):
        nucleos += (circ(nx, ny, nr * 1.45, nucleo, 0, 0.28) + circ(nx, ny, nr, nucleo, o * 0.8 / k)
                    + circ(nx, ny + 4, nr * 0.55, oscuro(nucleo, 0.35), 0, 0.8)
                    + circ(nx - nr * 0.35, ny - nr * 0.35, nr * 0.26, "#ffd9de"))
    membrana = (
        f'<radialGradient id="{gid}" cx="0.45" cy="0.3" r="0.8"><stop offset="0" stop-color="{claro(color, 0.5)}" '
        f'stop-opacity="{op * 0.7:.2f}"/><stop offset="1" stop-color="{oscuro(color, 0.15)}" '
        f'stop-opacity="{min(1, op + 0.2):.2f}"/></radialGradient>')
    cuerpo = (garras + f"<defs>{membrana}</defs>"
              + nucleos + f'<path d="{cupula}" fill="url(#{gid})" stroke="{TINTA}" stroke-width="{f(o * 1.2 / k)}"/>'
              + f'<path d="M -78 -36 C -70 -76 -40 -94 -8 -96" fill="none" stroke="#f0fff4" '
                f'stroke-width="13" stroke-linecap="round" opacity="0.85"/>'
              + circ(58, -62, 9, "#f0fff4", 0, 0.85) + circ(-70, 16, 7, "#e8ffef", 0, 0.5)
              + circ(74, 6, 10, "#e8ffef", 0, 0.4))
    latido = g(cuerpo, ciclo("scale", ["1 1", "1.07 0.92", "0.96 1.05", "1 1"], periodo, fase))
    out = en(0, 0, latido, k)
    if halo:
        out = atm.brillo(uid + "h", 0, 0, r * 2.1, r * 2.0, color, 0.5) + out
    return en(x, y, g(out, ciclo("translate", ["0 0", f"0 {-rebote}", "0 0"], periodo * 0.86, fase)))


# ================================================================ Ridley

PIEL_R = "#8b46b8"
ALA_R = "#c0509a"


def _p(d, color, o=8, op=1.0):
    a = f' opacity="{op}"' if op != 1 else ""
    return (f'<path d="{d}" fill="{color}" stroke="{TINTA}" stroke-width="{o}" stroke-linejoin="round" '
            f'stroke-linecap="round"{a}/>')


def _ala(lado):
    d = (f"M 0 0 C {lado * 60} -130 {lado * 170} -250 {lado * 350} -270 C {lado * 320} -200 {lado * 330} -150 "
         f"{lado * 360} -90 C {lado * 300} -110 {lado * 270} -80 {lado * 270} -30 C {lado * 220} -70 "
         f"{lado * 180} -40 {lado * 170} 16 C {lado * 130} -30 {lado * 90} -10 {lado * 60} 44 Z")
    huesos = (f"M 8 -6 C {lado * 80} -130 {lado * 180} -235 {lado * 345} -268 M {lado * 90} -140 L {lado * 270} -34 "
              f"M {lado * 70} -112 L {lado * 172} 12 M {lado * 120} -186 L {lado * 355} -92")
    return (_p(d, ALA_R, 9) + f'<path d="{huesos}" fill="none" stroke="{PIEL_R}" stroke-width="17" '
            f'stroke-linecap="round"/>'
            f'<path d="{huesos}" fill="none" stroke="{TINTA}" stroke-width="4" stroke-linecap="round" opacity="0.5"/>'
            + _p(f"M {lado * 350} -270 L {lado * 392} -300 L {lado * 366} -250 Z", "#f4e3b0", 6))


def ridley(uid, x, y, s, t_boca=0.6, dur=4.0, carga="", bate=0.9, espejo=False):
    """Dragón espacial de frente-3/4 mirando a la izquierda. (x, y) = centro del pecho."""
    alas = ""
    for lado in (-1, 1):
        giro = [f"0", f"{lado * 16}", "0"]
        alas += en(lado * 60, -70, g(_ala(lado), ciclo("rotate", giro, bate)))
    cola_d = "M 40 150 C 190 270 310 210 290 90 C 280 30 330 -10 390 10"
    cola = (f'<g>{ciclo("rotate", ["0 40 150", "8 40 150", "-4 40 150", "0 40 150"], 1.8)}'
            f'<path d="{cola_d}" fill="none" stroke="{TINTA}" stroke-width="66" stroke-linecap="round"/>'
            f'<path d="{cola_d}" fill="none" stroke="{PIEL_R}" stroke-width="50" stroke-linecap="round"/>'
            + _p("M 380 -16 L 466 -26 L 420 14 L 462 64 L 376 36 Z", "#e8d8a0", 8) + "</g>")
    piernas = ""
    for lado in (-1, 1):
        piernas += (_p(f"M {lado * 40} 100 Q {lado * 150} 120 {lado * 120} 210 L {lado * 90} 270 L {lado * 56} 262 "
                       f"L {lado * 74} 200 Q {lado * 30} 180 {lado * 20} 140 Z", oscuro(PIEL_R, 0.15), 9)
                    + _p(f"M {lado * 50} 250 L {lado * 40} 316 L {lado * 72} 276 L {lado * 90} 326 "
                         f"L {lado * 104} 272 L {lado * 144} 302 L {lado * 118} 250 Z", "#f4e3b0", 7))
    torso = (_p("M -100 -90 C -40 -140 60 -130 100 -80 C 130 20 100 130 40 170 C 0 190 -50 170 -80 130 "
                "C -130 50 -130 -30 -100 -90 Z", PIEL_R, 10)
             + _p("M -64 -60 C -20 -90 30 -80 48 -50 C 70 30 50 110 8 150 C -40 130 -80 40 -64 -60 Z",
                  "#d9a0e0", 6)
             + f'<path d="M -60 -20 Q -10 4 44 -18 M -60 30 Q -10 54 50 32 M -46 80 Q -6 102 34 84" fill="none" '
               f'stroke="{TINTA}" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
    cuello = _p("M -90 -60 C -120 -140 -120 -200 -70 -230 L 40 -210 C 30 -160 50 -120 60 -96 Z", PIEL_R, 10)
    mandib = (_p("M -34 -176 C -90 -150 -170 -156 -262 -176 C -232 -136 -170 -112 -100 -116 C -54 -118 -20 -138 "
                 "4 -168 Z", oscuro(PIEL_R, 0.12), 9)
              + "".join(_p(f"M {xx} -{yy} l 11 -30 l 13 30 Z", "#fffbe8", 4)
                        for xx, yy in ((-238, 165), (-204, 154), (-168, 148), (-132, 146), (-96, 150))))
    boca_in = _p("M -262 -214 C -180 -200 -100 -190 -24 -200 L -34 -168 C -110 -140 -180 -150 -262 -176 Z",
                 "#4a0f34", 7)
    abre = (f'<g>{transforma("rotate", [0, t_boca, t_boca + 0.2, t_boca + 0.9, t_boca + 1.2], ["0 -10 -175", "0 -10 -175", "-15 -10 -175", "-15 -10 -175", "-5 -10 -175"], dur, SUAVE)}'
            f'{mandib}</g>')
    craneo = _p("M 48 -250 C 40 -330 -30 -356 -86 -330 C -120 -316 -136 -290 -170 -276 L -268 -244 "
                "C -286 -232 -284 -214 -262 -210 L -100 -198 C -40 -196 20 -206 48 -250 Z", PIEL_R, 10)
    dientes = "".join(_p(f"M {xx} {yy} l 12 34 l 13 -32 Z", "#fffbe8", 4)
                      for xx, yy in ((-250, -213), (-214, -209), (-178, -206), (-142, -203), (-106, -200)))
    cuernos = ""
    for d in ("M 10 -318 C 70 -384 140 -382 190 -420 C 172 -340 108 -304 42 -274 Z",
              "M -46 -340 C -30 -400 20 -440 74 -470 C 52 -408 30 -364 8 -318 Z",
              "M 36 -268 C 90 -290 140 -280 190 -292 C 148 -236 90 -228 42 -228 Z"):
        cuernos += _p(d, "#e8d8a0", 8)
    ojo = (_p("M -126 -292 Q -84 -318 -44 -296 Q -68 -258 -116 -270 Z", "#ffe23a", 7)
           + elip(-84, -282, 7, 17, TINTA) + circ(-94, -290, 5, "#fff")
           + atm.brillo(uid + "o", -84, -284, 70, 50, "#ffe23a", 0.55)
           + f'<path d="M -140 -318 L -40 -306" fill="none" stroke="{TINTA}" stroke-width="15" stroke-linecap="round"/>'
           + circ(-252, -236, 6, TINTA))
    brazos = ""
    for lado, dx in ((-1, -20), (1, 20)):
        brazos += (f'<path d="M {lado * 76} -40 Q {lado * 170 + dx} 0 {lado * 70 + dx} 66" fill="none" stroke="{TINTA}" '
                   f'stroke-width="52" stroke-linecap="round"/><path d="M {lado * 76} -40 Q {lado * 170 + dx} 0 '
                   f'{lado * 70 + dx} 66" fill="none" stroke="{PIEL_R}" stroke-width="36" stroke-linecap="round"/>')
    garras = ""
    for lado in (-1, 1):
        cx = lado * 52
        garras += (circ(cx, 72, 26, PIEL_R, 8)
                   + _p(f"M {cx - lado * 8} 56 q {-lado * 52} 0 {-lado * 58} 34 q {lado * 24} -18 {lado * 50} -10 Z",
                        "#f4e3b0", 6)
                   + _p(f"M {cx - lado * 2} 80 q {-lado * 40} 14 {-lado * 38} 46 q {lado * 14} -22 {lado * 42} -24 Z",
                        "#f4e3b0", 6))
    cabeza = g(cuernos + boca_in + abre + craneo + dientes + ojo, ciclo("translate", ["0 0", "-6 10", "0 0"], 1.6))
    cuerpo = alas + cola + piernas + torso + cuello + cabeza + brazos + carga + garras
    return en(x, y, g(cuerpo, ciclo("translate", ["0 0", "0 -18", "0 0"], bate)), s, 0, -1 if espejo else 1)


# ================================================================ Cerebro Madre

ROSA = "#e2849a"


def cerebro(uid, x, y, s, t_furia=None):
    """El cerebro con su ojo; (x, y) = centro."""
    o = 9
    d = suave([(-200, 0), (-196, -80), (-140, -130), (-66, -122), (0, -156), (72, -126), (146, -136), (200, -76),
               (206, 4), (168, 70), (96, 96), (40, 84), (-30, 112), (-110, 92), (-170, 62)], tension=1.2)
    circ_ = (f"M -160 -60 c 30 -40 70 -10 50 20 c -16 26 20 46 46 22 M -60 -110 c -10 40 40 40 46 12 "
             f"M 30 -130 c -20 36 24 60 52 36 c 22 -20 60 -6 50 28 M 150 -80 c -34 14 -30 60 14 56 "
             f"M -180 20 c 34 -20 60 6 44 36 M 130 40 c 30 -20 56 4 40 30")
    cuerpo = (atm.brillo(uid, 0, 0, 330, 260, "#ff7aa8", 0.5) + _p(d, ROSA, o * 1.3)
              + f'<path d="{circ_}" fill="none" stroke="{oscuro(ROSA, 0.45)}" stroke-width="13" stroke-linecap="round"/>'
              + f'<path d="M -150 -90 C -110 -124 -70 -118 -40 -132" fill="none" stroke="{claro(ROSA, 0.45)}" '
                f'stroke-width="17" stroke-linecap="round"/>'
              + elip(0, 24, 88, 76, "#6b1d3c", o) + elip(0, 24, 68, 56, "#fff4d6", o * 0.8)
              + g(circ(0, 24, 34, "#e8402c", 7) + elip(0, 24, 9, 30, TINTA) + circ(-12, 12, 8, "#fff"),
                  ciclo("translate", ["0 0", "-18 2", "14 -4", "0 0"], 2.2))
              + _p("M -96 -4 Q 0 -74 96 -4 Q 40 -26 0 -26 Q -40 -26 -96 -4 Z", oscuro(ROSA, 0.2), 8))
    return en(x, y, g(cuerpo, ciclo("scale", ["1 1", "1.04 0.97", "1 1"], 1.1)), s)


def tanque(uid, x, y, s):
    """Cerebro Madre en su tanque de cristal; (x, y) = base."""
    base = (_p("M -270 0 L -240 -90 H 240 L 270 0 Z", "#46506e", 10) + _p("M -210 -90 H 210 V -130 H -210 Z",
                                                                          "#6c7798", 9)
            + "".join(circ(-170 + i * 85, -44, 16, VERDE, 6, 1, ciclo_attr("opacity", [1, 0.3, 1], 1.1, i * 0.2))
                      for i in range(5)))
    vidrio = (r_(-236, -560, 472, 430, "#2f8f70", 0, 40, op=0.5) + cerebro(uid, 0, -340, 0.98)
              + r_(-236, -560, 472, 430, "#9dffd0", 0, 40, op=0.13)
              + f'<rect x="-236" y="-560" width="472" height="430" rx="40" fill="none" stroke="{TINTA}" stroke-width="12"/>'
              + p_("M -190 -510 V -180", borde=22, color="#e8fff4", op=0.45)
              + "".join(circ(-180 + i * 74, -150, 9 + i % 3 * 4, "#d8fff0", 0, 0.7,
                             f'<animate attributeName="cy" dur="{f(1.6 + i % 3 * 0.4)}s" begin="{f(-i * 0.3)}s" '
                             f'repeatCount="indefinite" values="-150;-540"/>') for i in range(6)))
    tapa = _p("M -250 -560 H 250 L 210 -640 H -210 Z", "#46506e", 10)
    return en(x, y, base + vidrio + tapa, s)


def madre_mecanica(uid, x, y, s, boca_t=None):
    """El cerebro ya levantado sobre su cuerpo mecánico; (x, y) = pies."""
    metal, osc = "#6c7798", "#454c6c"
    patas = ""
    for lado in (-1, 1):
        patas += (_p(f"M {lado * 60} -360 L {lado * 190} -250 L {lado * 140} -100 L {lado * 100} -108 "
                     f"L {lado * 130} -240 L {lado * 30} -300 Z", osc, 10)
                  + _p(f"M {lado * 80} -110 H {lado * 190} L {lado * 230} 0 H {lado * 50} Z", metal, 10)
                  + circ(lado * 164, -250, 34, "#9aa6c8", 9) + circ(lado * 164, -250, 12, VERDE, 4))
    torso = (_p("M -170 -640 H 170 L 120 -380 L 60 -300 H -60 L -120 -380 Z", metal, 11)
             + _p("M -110 -600 H 110 L 70 -430 H -70 Z", osc, 8)
             + "".join(f'<path d="M -80 {yy} H 80" fill="none" stroke="{VERDE}" stroke-width="11" '
                       f'stroke-linecap="round">{ciclo_attr("opacity", [1, 0.25, 1], 0.8, i * 0.2)}</path>'
                       for i, yy in enumerate((-560, -520, -480))))
    brazos = ""
    for lado in (-1, 1):
        d = f"M {lado * 150} -610 Q {lado * 310} -590 {lado * 290} -440"
        brazos += g(p_(d, borde=62) + p_(d, borde=44, color=osc)
                    + _p(f"M {lado * 250} -460 L {lado * 340} -440 L {lado * 350} -340 L {lado * 310} -390 "
                         f"L {lado * 290} -320 L {lado * 270} -392 L {lado * 232} -346 Z", "#c9d2ea", 9),
                    ciclo("rotate", [f"0 {lado * 150} -610", f"{lado * -9} {lado * 150} -610",
                                     f"0 {lado * 150} -610"], 1.4, lado * 0.3))
    tubos = ""
    for lado in (-1, 1):
        d = f"M {lado * 100} -630 C {lado * 260} -730 {lado * 240} -760 {lado * 140} -800"
        tubos += p_(d, borde=40) + p_(d, borde=24, color="#c8607c")
    cuello = _p("M -74 -640 L -50 -740 H 50 L 74 -640 Z", "#c8607c", 9)
    return en(x, y, patas + tubos + brazos + torso + cuello + cerebro(uid, 0, -830, 1.0), s)


# ================================================================ científicos

_BATA = dict(superior="abrigo", color="#eef2f7", interior="#7fb6d8", pantalon="#3b4664", zapatos="#1d2033")
CIENT_A = Personaje("cient_a", piel="#e9bfa0", pelo=("corto", "#8a8f99"), ojos="#3a3a3a", mandibula="cuadrada",
                    accesorios=("gafas",), **_BATA)
CIENT_B = Personaje("cient_b", piel="#a9714f", pelo=("rizos", "#2a1c16"), ojos="#3a2418", mandibula="redonda",
                    corpulencia=0.92, **_BATA)


def figura(p, p_o, x, y, s, uid, giro=0, expr="neutral", espejo=False):
    e = rig.Esqueleto(p, p_o, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, (0, 0), uid, o, -1, None, None, True)
    return en(x, y, escribir([arbol]), s, 0, -1 if espejo else 1)


# ================================================================ escenarios y objetos

def cueva(uid, semilla, hz=1000, lava=True, cristal="#c58bff"):
    """Cavernas alienígenas: estalactitas, cristales y lava."""
    rnd = random.Random(semilla)
    fondo = cielo(uid, [(0, "#1a0c36"), (0.55, "#4a2270"), (1, "#7a2f6c")])
    fondo += atm.brillo(uid, 512, 760, 600, 500, "#b05ad0", 0.45)
    lejos = ""
    for i in range(9):
        x = -160 + i * 165 + rnd.uniform(-30, 30)
        lejos += p_(f"M {x - 80} {hz} Q {x - 30} {hz - rnd.uniform(200, 420)} {x} {hz - rnd.uniform(260, 480)} "
                    f"Q {x + 40} {hz - rnd.uniform(150, 300)} {x + 100} {hz} Z", "#3a1a5e")
    fondo += lejos
    for i in range(10):
        x = -140 + i * 140 + rnd.uniform(-30, 30)
        h = rnd.uniform(130, 330)
        fondo += p_(f"M {x - 75} -240 L {x + 75} -240 L {x + 14} {h} Q {x} {h + 26} {x - 14} {h} Z", "#24104a", 7)
    medio = p_(f"M -200 {hz} Q 100 {hz - 46} 330 {hz - 4} T 760 {hz + 6} T 1220 {hz - 22} V {H + 240} H -200 Z",
               "#2a1248", 9)
    for i, (x, y, k) in enumerate(((60, hz + 10, 1.1), (950, hz - 6, 1.3), (850, hz + 90, 0.6), (170, hz + 130, 0.5))):
        medio += atm.brillo(f"{uid}k{i}", x, y - 80 * k, 140 * k, 150 * k, cristal, 0.6)
        for dx, alto, inc in ((-44, 110, -30), (0, 180, 4), (42, 130, 36)):
            medio += p_(f"M {x + dx * k - 26 * k} {y} L {x + (dx + inc) * k - 16 * k} {y - alto * k * 0.8} "
                        f"L {x + (dx + inc) * k} {y - alto * k} L {x + (dx + inc) * k + 18 * k} {y - alto * k * 0.78} "
                        f"L {x + dx * k + 26 * k} {y} Z", cristal, 7)
            medio += p_(f"M {x + dx * k} {y} L {x + (dx + inc) * k} {y - alto * k}", borde=6, color="#f0d8ff", op=0.8)
    frente = ""
    if lava:
        yl = hz + 250
        medio += atm.brillo(uid + "l", 512, yl + 40, 720, 220, "#ff7a1a", 0.8)
        d = f"M -200 {yl} Q -50 {yl - 30} 100 {yl} T 400 {yl} T 700 {yl} T 1000 {yl} T 1300 {yl} V {H + 240} H -200 Z"
        medio += g(p_(d, "#ff6a1f", 9) + p_(f"M -200 {yl + 36} Q -50 {yl + 6} 100 {yl + 36} T 400 {yl + 36} "
                                           f"T 700 {yl + 36} T 1000 {yl + 36} T 1300 {yl + 36}", borde=18,
                                           color="#ffc53a"),
                   ciclo("translate", ["0 0", "-90 6", "0 0"], 3.0))
        for i in range(7):
            x = rnd.uniform(60, 960)
            medio += circ(x, yl + 60, rnd.uniform(9, 20), "#ffc53a", 5, 1,
                          ciclo_attr("r", [3, 22, 3], rnd.uniform(1.1, 2), rnd.random()))
    return Capas(fondo, medio, frente)


def laboratorio(uid, hz=1010, alarma=False, dano=False):
    """La estación científica: ventanal, paneles y suelo; con alarma, en rojo."""
    pared = "#4a1830" if alarma else "#243a62"
    osc = "#2c0c20" if alarma else "#172746"
    fondo = cielo(uid, [(0, "#05071c"), (1, "#1c1c4a")]) + estrellas(5, 70, 250, 800)
    fondo += (circ(800, 560, 130, "#8a5ad0", 8) + elip(800, 560, 230, 44, "#ffb060", 6, 0.55))
    m = p_(f"M -200 -240 H 1224 V {hz} H -200 Z M 150 300 Q 150 250 210 250 H 814 Q 874 250 874 300 V 700 "
           f"Q 874 750 814 750 H 210 Q 150 750 150 700 Z", pared, extra="")
    m = m.replace('fill="', 'fill-rule="evenodd" fill="', 1)
    m += (f'<rect x="150" y="250" width="724" height="500" rx="60" fill="none" stroke="{TINTA}" stroke-width="26"/>'
          f'<rect x="150" y="250" width="724" height="500" rx="60" fill="none" stroke="#8494be" stroke-width="12"/>'
          + p_("M 512 250 V 750", borde=22, color=TINTA) + p_("M 512 250 V 750", borde=10, color="#8494be"))
    for x in (-60, 40, 930, 1030):
        m += r_(x, -200, 60, hz + 200, osc, 7)
    for i in range(10):
        m += r_(-140 + i * 136, 800, 96, 20, "#ff5a5a" if alarma else "#7fe6ff", 5, 8,
                ciclo_attr("opacity", [1, 0.2, 1], 0.7 + i % 3 * 0.3, i * 0.17))
    m += r_(-200, hz, W + 400, H, osc, 9)
    for x in (-500, -100, 260, 512, 764, 1124, 1520):
        m += p_(f"M {512 + (x - 512) * .25} {hz + 6} L {x} {H + 200}", borde=6, color="#0c1226")
    for y in (hz + 90, hz + 250):
        m += p_(f"M -200 {y} H 1224", borde=6, color="#0c1226")
    frente = ""
    if alarma:
        for i, x in enumerate((120, 904)):
            m += (circ(x, 220, 40, "#ff3b3b", 9) + "<g>" + atm.brillo(f"{uid}al{i}", x, 220, 420, 400, "#ff2a2a", 0.85)
                  + ciclo_attr("opacity", [1, 0.15, 1], 0.8, i * 0.4) + "</g>")
        frente = (f'<rect x="-200" y="-240" width="1424" height="2016" fill="#ff1a2a" opacity="0.1">'
                  + ciclo_attr("opacity", [0.03, 0.18, 0.03], 0.8) + "</rect>")
    if dano:
        m += p_("M 230 250 L 300 360 L 270 430 L 350 520 M 300 360 L 380 340", borde=10, color="#e8f2ff")
        m += p_(f"M -40 {hz + 60} L 90 {hz - 10} L 150 {hz + 70} L 60 {hz + 90} Z", "#59647e", 9)
        m += p_(f"M 830 {hz + 120} L 930 {hz + 30} L 1040 {hz + 100} L 940 {hz + 160} Z", "#59647e", 9)
    return Capas(fondo, m, frente)


def capsula_vidrio(uid, x, y, s, dentro="", rota=False):
    """Cápsula de laboratorio; (x, y) = base."""
    base = (_p("M -190 0 L -160 -70 H 160 L 190 0 Z", "#59647e", 9) + _p("M -140 -70 H 140 V -104 H -140 Z",
                                                                         "#8a95b8", 8)
            + circ(-60, -34, 14, VERDE, 5, 1, ciclo_attr("opacity", [1, .3, 1], 1.0))
            + circ(0, -34, 14, AMARILLO, 5) + circ(60, -34, 14, "#ff6f7d", 5))
    vidrio = "M -140 -104 V -330 C -140 -470 140 -470 140 -330 V -104 Z"
    if rota:
        vidrio = "M -140 -104 V -240 L -100 -190 L -70 -270 L -30 -180 L 10 -230 L 60 -170 L 100 -280 L 140 -220 V -104 Z"
    v = (f'<path d="{vidrio}" fill="#8fd8ff" opacity="0.22"/>' + dentro
         + f'<path d="{vidrio}" fill="none" stroke="{TINTA}" stroke-width="10" stroke-linejoin="round"/>'
         + f'<path d="{vidrio}" fill="none" stroke="#d8f4ff" stroke-width="4" stroke-linejoin="round"/>')
    if not rota:
        v += p_("M -108 -140 V -320 Q -104 -390 -50 -410", borde=18, color="#ffffff", op=0.55)
    else:
        for dx in (-200, -150, 150, 210):
            v += _p(f"M {dx} 8 l 26 -30 l 14 36 Z", "#bfeaff", 5)
    return en(x, y, base + v, s)


def nave(uid, x, y, s, giro=0, llama=True):
    """La nave de Samus: naranja, redondeada y con cristal verde. Morro a la derecha."""
    fuego = ""
    if llama:
        for dy in (-26, 30):
            fuego += en(-176, dy, g(_p("M 0 -26 Q -90 -14 -170 0 Q -90 14 0 26 Z", "#ff8a2a", 6)
                                    + _p("M 0 -13 Q -48 -7 -96 0 Q -48 7 0 13 Z", "#ffe58a", 0),
                                    ciclo("scale", ["1 1", "1.3 0.85", "0.8 1.1", "1 1"], 0.28)))
    cuerpo = (atm.brillo(uid, -200, 0, 190, 80, "#ffa030", 0.8) + fuego
              + _p("M -180 -46 C -130 -96 20 -108 100 -70 C 180 -40 228 -12 232 6 C 200 40 90 60 -20 62 "
                   "C -110 64 -170 40 -180 20 Z", NARANJA, 10)
              + _p("M -180 14 C -60 34 110 30 232 6 C 200 40 90 60 -20 62 C -110 64 -170 40 -180 14 Z", ROJO, 8)
              + _p("M -10 -84 C 60 -90 120 -66 150 -36 C 100 -22 30 -26 -16 -38 Z", VISOR, 8)
              + p_("M 10 -72 Q 50 -78 90 -64", borde=10, color="#effff8")
              + _p("M -150 -56 L -196 -112 L -96 -80 Z", ROJO, 8) + _p("M -90 40 L -150 108 L 20 56 Z", AMARILLO, 8)
              + circ(-96, -20, 20, AMARILLO, 7) + circ(-96, -20, 8, "#2a4a3c"))
    return en(x, y, cuerpo, s, giro)


def huevo(uid, x, y, s, t_abre, dur):
    """Huevo de Metroide: se agrieta y la mitad de arriba salta."""
    brillo_ = atm.brillo(uid, 0, -90, 210, 200, VERDE, 0.6)
    abajo = _p("M -110 -90 L -76 -112 L -40 -84 L 0 -116 L 40 -82 L 76 -110 L 110 -90 C 112 -36 74 10 0 10 "
               "C -74 10 -112 -36 -110 -90 Z", "#cfe8a0", 10)
    arriba = _p("M -110 -90 C -106 -176 -60 -240 0 -240 C 60 -240 106 -176 110 -90 L 76 -110 L 40 -82 L 0 -116 "
                "L -40 -84 L -76 -112 Z", "#cfe8a0", 10) + circ(-40, -170, 16, "#8fbf5a") + circ(34, -140, 22, "#8fbf5a")
    manchas = circ(-52, -36, 18, "#8fbf5a") + circ(40, -24, 12, "#8fbf5a")
    grieta = aparece(p_("M -90 -100 L -50 -130 L -20 -100 L 14 -150 L 40 -116 L 90 -104", borde=8), 0.2, 0.15)
    tapa = g(g(arriba + se_va(grieta, t_abre, 0.05),
               transforma("rotate", [0, 0.2, 0.3, 0.4, 0.5, 0.6, t_abre, t_abre + 0.45],
                          ["0 0 -100", "0 0 -100", "-5 0 -100", "6 0 -100", "-6 0 -100", "0 0 -100", "0 0 -100",
                           "52 0 -100"], dur)),
             transforma("translate", [0, t_abre, t_abre + 0.45], ["0 0", "0 0", "90 -150"], dur, LLEGA))
    return en(x, y, brillo_ + tapa + abajo + manchas, s)


def vegetacion(semilla, hz):
    """Flora rara de Zebes: bulbos, frondas y ojos."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(11):
        x = -40 + i * 108 + rnd.uniform(-30, 30)
        h = rnd.uniform(90, 250)
        col = rnd.choice(["#3f9e6a", "#2f7f8a", "#8a4fb0"])
        tip = rnd.choice(["#ff9a3c", "#b8ff6a", "#ff6fb0"])
        d = f"M {f(x)} {hz + 40} C {f(x - 50)} {f(hz - h * 0.5)} {f(x + 60)} {f(hz - h * 0.6)} {f(x + 8)} {f(hz - h)}"
        out += g(p_(d, borde=30) + p_(d, borde=18, color=col) + circ(x + 8, hz - h, 26, tip, 7)
                 + circ(x, hz - h - 8, 7, "#fff6d0"),
                 ciclo("rotate", [f"0 {f(x)} {hz}", f"{f(rnd.uniform(-5, 5))} {f(x)} {hz}", f"0 {f(x)} {hz}"],
                       rnd.uniform(1.8, 3), rnd.random()))
    return out


def zebes(uid, hz=1020):
    fondo = cielo(uid, [(0, "#1d0d40"), (0.45, "#5a2a7a"), (0.7, "#d0603a")]) + estrellas(12, 60, -100, 500)
    fondo += circ(790, 430, 110, "#b8f08a", 8) + elip(790, 430, 190, 40, "#f0a050", 5, 0.6)
    for x, h, w in ((-80, 360, 260), (210, 260, 200), (620, 300, 240), (890, 420, 260)):
        fondo += p_(f"M {x} {hz} L {x + w * .35} {hz - h} L {x + w * .5} {hz - h * .8} L {x + w * .65} {hz - h * .94} "
                    f"L {x + w} {hz} Z", "#3c1a58", 7)
    m = vegetacion(3, hz - 20)
    m += p_(f"M -200 {hz} Q 200 {hz - 40} 512 {hz + 4} T 1220 {hz - 14} V {H + 240} H -200 Z", "#31215a", 9)
    rnd = random.Random(8)
    for _ in range(18):
        x, y = rnd.uniform(-60, 1080), rnd.uniform(hz + 60, H - 60)
        m += elip(x, y, rnd.uniform(24, 70), rnd.uniform(8, 18), "#1f143e", 5)
    return Capas(fondo, m, atm.niebla(uid, 4, hz + 40, "#4fd08a", 0.3, 4))


def tubo(x0, y0, x1, y1, grosor=90, uid="t", i=0):
    """Tubo de cristal con líquido verde que burbujea."""
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    lar = math.hypot(x1 - x0, y1 - y0)
    out = (atm.brillo(f"{uid}{i}", lar / 2, 0, lar / 2, grosor * 1.6, VERDE, 0.35)
           + r_(0, -grosor / 2, lar, grosor, "#1f7a58", 9, grosor / 4)
           + r_(8, -grosor / 4, lar - 16, grosor / 2, "#4ff09a", 0, grosor / 4, op=0.75)
           + p_(f"M 14 {-grosor * 0.28} H {lar - 14}", borde=9, color="#dcffec", op=0.7))
    for k in range(5):
        out += circ(0, (k % 3 - 1) * grosor * 0.16, 7 + k % 3 * 3, "#e8fff2", 0, 0.8,
                    f'<animate attributeName="cx" dur="1.8s" begin="{f(-k * 0.36)}s" repeatCount="indefinite" '
                    f'values="10;{f(lar - 10)}"/>')
    for k in (0.0, 0.5, 1.0):
        out += r_(lar * k - 18, -grosor / 2 - 10, 36, grosor + 20, "#4a4470", 8, 8)
    return en(x0, y0, out, 1, ang)


def guarida(uid, hz=1040, semilla=6):
    fondo = cielo(uid, [(0, "#0a1622"), (0.6, "#16323a"), (1, "#251440")])
    fondo += atm.brillo(uid, 512, 700, 600, 600, "#35c97e", 0.35)
    for i in range(6):
        fondo += r_(-120 + i * 240, -240, 90, hz + 240, "#12202c", 6)
    m = ""
    for i, (x0, y0, x1, y1, gr) in enumerate(((50, -200, 50, 700, 84), (974, -200, 974, 800, 96),
                                             (-160, 260, 260, 200, 52), (760, 330, 1200, 280, 56),
                                             (190, 620, 190, hz, 60), (850, 700, 850, hz, 56))):
        m += tubo(x0, y0, x1, y1, gr, uid, i)
    m += r_(-200, hz, W + 400, H, "#1c1634", 9)
    for i in range(-4, 9):
        m += p_(f"M {512 + (i * 150 - 200) * 0.45} {hz + 6} L {i * 250 - 200} {H + 200}", borde=6, color="#0c0a1c")
    for y in (hz + 80, hz + 220):
        m += p_(f"M -200 {y} H 1224", borde=6, color="#0c0a1c")
    m += p_(f"M -200 {hz + 30} H 1224", borde=14, color=VERDE, op=0.55)
    return Capas(fondo, m, atm.niebla(uid, semilla, hz + 90, "#4ff09a", 0.35, 4))


def radial(uid, cx, cy, c1, c2, rayos="#ffffff", op=0.12, dur=6.0):
    """Fondo de héroe: degradado y rayos que giran despacio."""
    d = ""
    for i in range(16):
        a, b = i * math.pi / 8, i * math.pi / 8 + math.pi / 18
        d += f"M {cx} {cy} L {f(cx + 1500 * math.cos(a))} {f(cy + 1500 * math.sin(a))} " \
             f"L {f(cx + 1500 * math.cos(b))} {f(cy + 1500 * math.sin(b))} Z "
    return (cielo(uid, [(0, c1), (1, c2)]) + f'<g><path d="{d}" fill="{rayos}" opacity="{op}"/>'
            f'<animateTransform attributeName="transform" type="rotate" dur="{f(dur * 6)}s" repeatCount="indefinite" '
            f'values="0 {cx} {cy};360 {cx} {cy}"/></g>' + atm.brillo(uid + "r", cx, cy, 500, 500, claro(c1, 0.4), 0.7))


# ================================================================ planos

def S001():
    """Gancho: el casco de cerca y el bebé que llega rebotando a su lado."""
    d, u = DUR["S001"], "s001"
    cab = cabeza_suelta(u + "h", 440, 820, 2.65, "34")
    cuerpo = en(400, 1960, samus(u + "s", 0, 0, 2.3, pose(carga=0), d, cabeza="casco", respira=False), 1)
    cuello = (r_(230, 1010, 300, 200, AMARILLO, 10, 40)
              + _p("M -120 1600 L -60 1250 Q 120 1120 400 1130 Q 680 1120 820 1250 L 880 1600 Z", NARANJA, 12)
              + _p("M 130 1180 Q 400 1260 650 1180 L 590 1330 Q 400 1390 210 1330 Z", ROJO, 9)
              + escribir([_hombrera((0, 1270), 240, 11, 1)]) + escribir([_hombrera((830, 1300), 230, 11, -1)]))
    bebe = metroide(u + "m", 0, 0, 120, rebote=26, periodo=1.1)
    bebe = mueve(mueve(bebe, [0, 0.55, 0.85, 1.1], ["1060 250", "755 480", "790 445", "765 460"], d), [0], ["0 0"], d)
    frente = (escala_en(420, 820, cuello + cab, [0, 0.5, d], ["0.92", "1", "1.07"], d)
              + atm.brillo(u + "v", 560, 620, 240, 220, VERDE, 0.3) + bebe
              + corazon(640, 370, 1.5, 1.0) + corazon(840, 330, 1.0, 1.4))
    esc_ = cueva(u, 1, 1150, lava=True)
    return Plano("S001", d, esc_, delante=frente, atmosfera=atm.polvo(1, 34, "#e8c0ff", 250, 1300, 0.8),
                 t_foto=d * 0.75)


def S002():
    """El bebé enorme vuelca su energía sobre Samus, de rodillas."""
    d, u = DUR["S002"], "s002"
    f_ = radial(u, 512, 500, "#1f8a6a", "#14072e", VERDE, 0.1)
    suelo = p_("M -200 1160 Q 512 1090 1224 1160 V 1800 H -200 Z", "#1c0c36", 10)
    rod = pose(ba=(20, 4), bb=(34, -10), pa=(52, -86), pb=(12, 4), cab=10, carga=0.1)
    alza = pose(ba=(30, 10), bb=(44, -4), pa=(52, -86), pb=(12, 4), cab=-6, carga=0.9)
    sam = samus(u + "s", 512, 1195, 0.8, [(0, rod), (1.0, rod), (2.2, alza)], d)
    haz = (p_("M 420 550 L 604 550 L 690 1000 L 334 1000 Z", VERDE, op=0.2)
           + corriente(2, 512, 530, 512, 800, "#c8ffd8", 22, 0.9, 13, 160))
    bebe = mueve(metroide(u + "m", 512, 400, 185, rebote=20, periodo=1.3), [0, 0.6], ["0 -260", "0 0"], d)
    delante = (sombra(512, 1190, 200) + aparece(atm.brillo(u + "a", 512, 960, 300, 300, VERDE, 0.85), 1.0, 0.8)
               + sam + aparece(haz, 0.45, 0.4) + bebe)
    return Plano("S002", d, Capas(f_, suelo, ""), delante=delante,
                 atmosfera=atm.polvo(2, 34, "#b8ffd0", 250, 1300, 0.9), t_foto=d * 0.72)


def S003():
    """Presentación: cuerpo entero, contrapicado, cañón cargándose."""
    d, u = DUR["S003"], "s003"
    f_ = radial(u, 512, 700, "#ffb03a", "#6a1f66", "#fff0c0", 0.16)
    suelo = (p_("M -200 1150 L 250 1080 H 774 L 1224 1150 V 1800 H -200 Z", "#3a1650", 10)
             + p_("M 250 1080 L 130 1800 M 774 1080 L 900 1800", borde=7, color="#22103a"))
    p0 = pose(ba=(12, 6), bb=(14, 4), carga=0.1)
    p1 = pose(ba=(38, 128), bb=(36, -30), pa=(17, 6), pb=(17, 6), carga=1.0)
    sam = samus(u + "s", 532, 1195, 1.08, [(0, p0), (1.2, p0), (1.8, p1)], d)
    sam = mueve(sam, [0, 0.45, 0.65], ["0 -130", "0 14", "0 0"], d)
    brillos = aparece(chispas(3, 290, 600, 26, VERDE, 1.8, 230, 1.2), 1.7, 0.1)
    return Plano("S003", d, Capas(f_, suelo, ""), delante=sombra(532, 1195, 260) + sam + brillos,
                 rotulos=[rotulo("SAMUS ARAN", 330, 88, caja=NARANJA, t=0.5)],
                 atmosfera=atm.polvo(3, 26, "#ffe6a0", 250, 1300, 0.8), t_foto=d * 0.75)


def S004():
    """De perfil, disparando contra los Metroides de SR388."""
    d, u = DUR["S004"], "s004"
    a = pose(ba=(70, 88), bb=(-20, 40), pa=(34, 10), pb=(-24, -36), inc=16, carga=1.0)
    atras = pose(ba=(62, 96), bb=(-26, 34), pa=(30, 8), pb=(-26, -38), inc=2, carga=0.3)
    claves = [(0, a)]
    for t in (0.5, 1.5, 2.6):
        claves += [(t - 0.15, a), (t, atras), (t + 0.3, a)]
    sam = samus(u + "s", 290, 1180, 0.72, claves, d, "l")
    boca = (548, 828)
    out = sombra(305, 1180, 170) + sam
    for i, (mx, my, r, t) in enumerate(((760, 420, 88, 0.55), (850, 800, 74, 1.55), (600, 590, 66, 2.65))):
        bicho = mueve(metroide(f"{u}m{i}", mx, my, r, i * 0.4, color="#59e07e"), [0, 0.5, t], ["150 -90", "0 0", "-40 30"], d)
        out += se_va(bicho, t + 0.12, 0.1)
        out += se_va(plasma_rayo(u, boca[0], boca[1], mx - 30, my + 20, "#ffb020", 30, t - 0.05), t + 0.3, 0.15)
        out += chispas(i + 40, mx, my, 34, VERDE, t + 0.1, 220, 0.9, (12, 30))
        out += destello(t + 0.1, "#fff4c0", 0.28, 0.3)
        out += aparece(se_va(atm.brillo(f"{u}x{i}", mx, my, 180, 180, "#fff2b0", 1.0), t + 0.35, 0.3), t + 0.08, 0.05)
    out += metroide(u + "m9", 870, 250, 46, 0.7, color="#59e07e")
    return Plano("S004", d, cueva(u, 7, 1110, lava=True, cristal="#7fe0ff"), delante=out,
                 atmosfera=atm.polvo(4, 24, "#e8c0ff", 250, 1300, 0.7), t_foto=1.63)


def S005():
    """Detalle: un Metroide chupa la energía de una célula y engorda."""
    d, u = DUR["S005"], "s005"
    f_ = radial(u, 512, 560, "#5a2a9a", "#12062a", "#c58bff", 0.08)
    halo = (f'<g>{atm.brillo(u + "c", 512, 1030, 320, 210, "#ffd23a", 0.9)}<animate attributeName="opacity" '
            f'begin="0.3s" dur="{f(d - 0.5)}s" fill="freeze" values="1;0.2"/></g>')
    celula = (halo
              + _p("M 330 1090 L 370 960 H 654 L 694 1090 L 654 1180 H 370 Z", "#59647e", 11)
              + r_(396, 990, 232, 120, "#2a2008", 9, 30)
              + r_(408, 1002, 208, 96, "#ffd23a", 0, 22,
                   f'<animate attributeName="width" begin="0.3s" dur="{f(d - 0.6)}s" fill="freeze" values="208;30"/>'
                   f'<animate attributeName="fill" begin="0.3s" dur="{f(d - 0.6)}s" fill="freeze" values="#ffd23a;#e8402c"/>')
              + p_("M 530 1010 L 490 1056 H 524 L 494 1096", borde=13, color="#fff8d0"))
    bicho = metroide(u + "m", 512, 540, 205, rebote=18, periodo=0.9)
    bicho = escala_en(512, 540, bicho, [0, 0.5, d], ["0.8", "0.88", "1.18"], d, SUAVE)
    flujo = corriente(5, 500, 990, 512, 700, "#ffe25a", 30, 0.75, 14, 200)
    return Plano("S005", d, Capas(f_, "", ""), delante=celula + flujo + bicho,
                 atmosfera=atm.polvo(5, 30, "#ffe6a0", 250, 1300, 0.8), t_foto=d * 0.6)


def S006():
    """Sobre el hombro: el huevo se abre y la cría va hacia ella."""
    d, u = DUR["S006"], "s006"
    t = 0.95
    nido = sombra(670, 1090, 200) + huevo(u + "e", 670, 1080, 1.15, t, d)
    cria = metroide(u + "m", 0, 0, 96, rebote=20, periodo=1.0)
    cria = mueve(cria, [0, t, t + 0.55, 2.3, 3.2], ["670 990", "670 990", "690 640", "690 640", "560 640"], d, SUAVE)
    cria = aparece(cria, t, 0.2)
    atras = samus(u + "s", 375, 1690, 1.02, [(0, pose(ba=(18, 8), carga=0.2, cab=-4)),
                                            (2.2, pose(ba=(18, 8), carga=0.2, cab=-4)),
                                            (2.9, pose(ba=(14, 6), carga=0.0, cab=14))], d, "e")
    delante = (nido + cria + chispas(6, 670, 930, 24, "#e8ffb0", t, 250, 1.0) + atras
               + corazon(700, 470, 1.6, 2.9) + corazon(820, 540, 1.1, 3.3) + corazon(600, 420, 0.9, 3.6))
    return Plano("S006", d, cueva(u, 9, 1060, lava=False, cristal="#8fffc0"), delante=delante,
                 atmosfera=atm.polvo(6, 26, "#c8ffd8", 250, 1300, 0.8), t_foto=d * 0.88)


def S007():
    """Sin casco: apunta, duda y baja el cañón mientras la cría se le arrima."""
    d, u = DUR["S007"], "s007"
    a = pose(ba=(76, 150), bb=(22, -10), cab=-2, carga=1.0)
    baja = pose(ba=(16, 6), bb=(20, -6), cab=10, carga=0.0)
    sam = samus(u + "s", 440, 2010, 1.72, [(0, a), (0.9, a), (1.7, baja)], d, "34", "cara",
                ["determinacion", "determinacion", "tristeza"], mirada=(0.7, -0.1))
    cria = metroide(u + "m", 0, 0, 98, rebote=18, periodo=1.1)
    cria = mueve(cria, [0, 0.5, 1.5, 2.4], ["1000 420", "815 560", "815 560", "755 670"], d, SUAVE)
    return Plano("S007", d, cueva(u, 11, 1100, lava=True, cristal="#ffb0e0"), delante=sam + cria
                 + corazon(840, 500, 1.2, 2.3),
                 atmosfera=atm.polvo(7, 24, "#ffd8f0", 250, 1300, 0.7), t_foto=d * 0.85, foco=(440, 600))


def S008():
    """Plano general del laboratorio: la cría en la cápsula y dos científicos."""
    d, u = DUR["S008"], "s008"
    cria = metroide(u + "m", 0, -255, 72, rebote=30, periodo=1.2)
    cap = capsula_vidrio(u + "c", 512, 1130, 1.0, cria)
    escaner = (f'<rect x="372" y="720" width="280" height="14" rx="7" fill="#7fffd0" opacity="0.8">'
               + ciclo_attr("y", [720, 1010, 720], 2.2) + "</rect>")
    ca = figura(CIENT_A, POSES["hablar"], 200, 1180, 0.66, u + "a", 30, "sorpresa")
    cb = figura(CIENT_B, POSES["senalar"], 840, 1180, 0.64, u + "b", -35, "feliz")
    tablet = en(276, 905, _p("M -44 -56 H 44 V 56 H -44 Z", "#1c2a44", 8) + p_("M -28 -26 H 28 M -28 0 H 12 M -28 26 H 24",
                                                                              borde=8, color=VERDE), 1, -10)
    delante = (sombra(512, 1134, 230) + sombra(200, 1182, 100) + sombra(840, 1182, 100)
               + mueve(ca + tablet, [0, 0.5], ["-120 0", "0 0"], d) + mueve(cb, [0, 0.6], ["120 0", "0 0"], d)
               + cap + escaner)
    return Plano("S008", d, laboratorio(u, 1020), delante=delante,
                 rotulos=[rotulo("ESTACIÓN CERES", 305, 64, caja="#3f8fd4", color="#ffffff", t=0.4)],
                 t_foto=d * 0.7)


def S009():
    """En la cabina: la pantalla suena con un SOS y Samus gira la cabeza."""
    d, u = DUR["S009"], "s009"
    f_ = cielo(u, [(0, "#060a20"), (1, "#181040")]) + estrellas(9, 110, 0, 800)
    for i in range(14):
        a = i * 0.45
        f_ += (f'<path d="M {f(512 + 120 * math.cos(a))} {f(480 + 120 * math.sin(a))} l {f(90 * math.cos(a))} '
               f'{f(90 * math.sin(a))}" stroke="#bfe0ff" stroke-width="5" stroke-linecap="round" opacity="0">'
               + ciclo_attr("opacity", [0, 0.8, 0], 0.8, i * 0.13) + "</path>")
    marco = (p_("M -200 -240 H 1224 V 1800 H -200 Z M 60 230 L 964 230 L 1040 900 L -16 900 Z", "#2a2250")
             .replace('fill="', 'fill-rule="evenodd" fill="', 1)
             + p_("M 60 230 L 964 230 L 1040 900 L -16 900 Z", borde=28)
             + p_("M 60 230 L 964 230 L 1040 900 L -16 900 Z", borde=12, color="#8a7ac8"))
    consola = p_("M -200 1010 Q 512 930 1224 1010 V 1800 H -200 Z", "#1a1438", 10)
    for i in range(24):
        consola += r_(30 + (i % 12) * 82, 1090 + (i // 12) * 70, 48, 30,
                      ["#7fe6ff", "#ffcf5a", "#6dffa0", "#ff6f7d"][i % 4], 5, 7,
                      ciclo_attr("opacity", [1, 0.25, 1], 0.6 + i % 5 * 0.25, i * 0.11))
    ondas = "".join(f'<circle cx="640" cy="560" r="80" fill="none" stroke="#ff5a5a" stroke-width="12" opacity="0">'
                    + ciclo_attr("r", [90, 330], 1.0, i * 0.33, "0 0 1 1") + ciclo_attr("opacity", [0.9, 0], 1.0, i * 0.33)
                    + "</circle>" for i in range(3))
    cientif = figura(CIENT_A, POSES["hablar"], 0, 0, 1.0, u + "c", 0, "miedo")
    pant = (r_(390, 350, 500, 430, "#0d1c3c", 12, 36)
            + f'<clipPath id="{u}pc"><rect x="402" y="362" width="476" height="406" rx="26"/></clipPath>'
            + f'<g clip-path="url(#{u}pc)">' + en(640, 1180, cientif, 0.82)
            + "".join(r_(402, 372 + i * 40, 476, 7, "#7fe6ff", 0, 0, ciclo_attr("opacity", [0.35, 0.05, 0.35], 0.5, i * 0.07))
                      for i in range(10)) + "</g>"
            + r_(390, 350, 500, 430, "none", 12, 36)
            + f'<g>{ciclo("scale", ["1", "1.08", "1"], 0.6)}</g>')
    sos = en(640, 850, g(r_(-140, -52, 280, 104, "#e8342c", 9, 20)
                         + f'<text y="26" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" '
                           f'font-size="76" fill="#ffffff" stroke="{TINTA}" stroke-width="10" paint-order="stroke">SOS</text>',
                         ciclo("scale", ["1", "1.14", "1"], 0.6)))
    holo = escala_en(640, 560, pant + sos, [0, 0.15, 0.5, 0.65], ["0.05", "0.05", "1.06", "1"], d)
    cab = samus(u + "s", 285, 1880, 1.45, [(0, pose(cab=-10)), (0.7, pose(cab=-10)), (1.2, pose(cab=12))], d, "34")
    delante = ondas + holo + cab
    return Plano("S009", d, Capas(f_, marco + consola, ""), delante=delante,
                 atmosfera=destello(0.2, "#ff3030", 0.3, 0.5) + destello(1.2, "#ff3030", 0.22, 0.5), t_foto=d * 0.7)


def S010():
    """La estación atacada: alarma, cápsula rota y científicos huyendo."""
    d, u = DUR["S010"], "s010"
    corre = POSES["correr"] if "correr" in POSES else POSES["decidido"]
    ca = figura(CIENT_A, corre, 0, 0, 0.62, u + "a", -70, "miedo")
    cb = figura(CIENT_B, corre, 0, 0, 0.58, u + "b", -70, "miedo")
    delante = (capsula_vidrio(u + "c", 560, 1150, 1.0, "", rota=True)
               + atm.humo(u, 540, 1000, "#8a7890", 7, 420, 2.4, 1.4)
               + mueve(sombra(0, 0, 90) + ca, [0, d], ["470 1185", "150 1185"], d, "0.3 0.1 0.6 1")
               + mueve(sombra(0, 0, 90) + cb, [0, d], ["990 1150", "800 1150"], d, "0.3 0.1 0.6 1")
               + chispas(10, 190, 300, 26, "#ffe25a", 0.35, 260, 1.0)
               + chispas(11, 860, 420, 26, "#ffe25a", 1.1, 240, 1.0)
               + destello(0.3, "#ffb060", 0.6, 0.5) + destello(1.5, "#ff6030", 0.4, 0.5))
    sacude = g(delante, ciclo("translate", ["0 0", "-9 5", "8 -4", "-4 3", "0 0"], 0.5))
    return Plano("S010", d, laboratorio(u, 1020, alarma=True, dano=True), delante=sacude, t_foto=d * 0.55)


def S011():
    """Contrapicado de Ridley con la cápsula del bebé entre las garras."""
    d, u = DUR["S011"], "s011"
    f_ = radial(u, 512, 650, "#8a2a7a", "#130524", "#ff8a3a", 0.12)
    f_ += estrellas(11, 80, -100, 700)
    cria = metroide(u + "m", 0, -255, 66, rebote=34, periodo=0.7)
    carga = en(0, 180, capsula_vidrio(u + "c", 0, 0, 0.55, cria, False))
    bicho = ridley(u + "r", 565, 780, 1.08, 0.9, d, carga)
    bicho = mueve(bicho, [0, 0.5, 2.9, d], ["0 -500", "0 0", "0 0", "90 -130"], d, SUAVE)
    delante = bicho + destello(1.0, "#ff6aa0", 0.3, 0.4)
    return Plano("S011", d, Capas(f_, "", ""), delante=delante,
                 rotulos=[rotulo("RIDLEY", 300, 96, caja=MORADO, color="#ffe23a", t=0.35)],
                 atmosfera=atm.polvo(11, 30, "#ffb080", 250, 1300, 0.8), t_foto=d * 0.55)


def _corre(fase):
    """Zancada de perfil: 4 tiempos."""
    ciclo_p = [
        pose(ba=(54, 92), bb=(-44, 10), pa=(50, 22), pb=(-34, -78), inc=34, carga=0.5),
        pose(ba=(46, 88), bb=(-4, 52), pa=(10, -8), pb=(8, -86), inc=34, carga=0.5),
        pose(ba=(40, 86), bb=(48, 96), pa=(-34, -78), pb=(50, 22), inc=34, carga=0.5),
        pose(ba=(46, 88), bb=(-4, 52), pa=(8, -86), pb=(10, -8), inc=34, carga=0.5),
    ]
    return ciclo_p[fase % 4]


def S012():
    """Gran general: corre por Zebes tras la silueta de Ridley que se aleja."""
    d, u = DUR["S012"], "s012"
    claves = [(i * 0.17, _corre(i)) for i in range(int(d / 0.17) + 1)]
    sam = samus(u + "s", 0, 0, 0.66, claves, d, "l", respira=False)
    sam = mueve(sombra(0, 0, 130) + sam, [0, d], ["230 1185", "560 1185"], d, "0.3 0.2 0.7 0.8")
    cria = metroide(u + "m", 0, -255, 66, rebote=20, periodo=0.7, halo=True)
    lejos = ridley(u + "r", 0, 0, 0.42, 0.4, d, en(0, 180, capsula_vidrio(u + "c", 0, 0, 0.55, cria)), 0.6, True)
    lejos = mueve(lejos, [0, d], ["430 640", "735 500"], d, SUAVE)
    nav = en(285, 470, vaiven(nave(u + "n", 0, 0, 0.55, 18), 8, 10, 1.6))
    return Plano("S012", d, zebes(u, 1090), delante=nav + lejos + sam,
                 atmosfera=atm.polvo(12, 24, "#ffe0a0", 500, 1300, 0.7), t_foto=d * 0.62)


def S013():
    """Picado: baja por el pozo de la guarida; las paredes suben a su paso."""
    d, u = DUR["S013"], "s013"
    f_ = cielo(u, [(0, "#10303a"), (1, "#05060f")])
    f_ += atm.brillo(u, 512, 1100, 420, 520, "#35c97e", 0.55)
    pared = ""
    for k in range(-1, 8):
        y = k * 330
        for lado, x in ((-1, 0), (1, 1024)):
            pared += p_(f"M {x - lado * 0} {y} L {x - lado * 210} {y + 60} L {x - lado * 170} {y + 250} "
                        f"L {x} {y + 330} L {x + lado * 200} {y + 330} V {y} Z", "#241a44", 9)
            pared += p_(f"M {x - lado * 186} {y + 90} L {x - lado * 158} {y + 228}", borde=14, color=VERDE, op=0.75)
        pared += tubo(-20, y + 310, 200, y + 250, 46, u, 10 + k)
        pared += tubo(1044, y + 150, 830, y + 210, 46, u, 30 + k)
    pared = mueve(pared, [0, d], ["0 0", "0 -900"], d, "0.3 0.2 0.6 1")
    vel = "".join(f'<path d="M {x} {y} v -190" stroke="#d8fff0" stroke-width="8" stroke-linecap="round" opacity="0.55">'
                  f'<animate attributeName="d" dur="0.45s" begin="{f(-i * 0.09)}s" repeatCount="indefinite" '
                  f'values="M {x} {y + 500} v -190;M {x} {y - 500} v -90"/></path>'
                  for i, (x, y) in enumerate(((300, 700), (720, 560), (390, 1100), (660, 1000), (260, 420))))
    cae = pose(ba=(52, 30), bb=(120, 160), pa=(26, -50), pb=(8, -8), cab=14, carga=0.7)
    sam = samus(u + "s", 0, 0, 0.82, [(0, cae)], d, "34")
    sam = mueve(vaiven(sam, 12, 16, 1.3), [0, 0.7, d], ["500 600", "520 1010", "500 1170"], d, SUAVE)
    eco = atm.brillo(u + "e", 512, 1330, 300, 190, VERDE, 0.8)
    return Plano("S013", d, Capas(f_, pared, ""), delante=eco + vel + sam, vineta=0.8,
                 atmosfera=atm.polvo(13, 26, "#b8ffd0", 250, 1300, 0.8), t_foto=d * 0.55)


def S014():
    """Ella, pequeña y de espaldas; delante, el Metroide gigante que se alza."""
    d, u = DUR["S014"], "s014"
    bicho = metroide(u + "m", 0, 0, 315, rebote=22, periodo=1.7, op=0.7)
    bicho = escala_en(512, 640, mueve(bicho, [0, 1.4], ["512 1120", "512 610"], d, SUAVE),
                      [0, 1.4, d], ["0.82", "1", "1.07"], d, SUAVE)
    sam = samus(u + "s", 310, 1210, 0.54, [(0, pose(ba=(14, 8), cab=0)), (1.1, pose(ba=(14, 8), cab=0)),
                                           (1.7, pose(ba=(30, 40), bb=(40, -14), pa=(18, 6), pb=(20, 4), cab=-8))],
                d, "e")
    delante = bicho + sombra(310, 1210, 140, 0.6) + sam
    return Plano("S014", d, guarida(u, 1060), delante=delante, vineta=0.75,
                 atmosfera=atm.polvo(14, 30, "#b8ffd0", 250, 1300, 0.8), t_foto=d * 0.75)


def S015():
    """El Metroide cae sobre su casco y le chupa la energía."""
    d, u = DUR["S015"], "s015"
    f_ = radial(u, 512, 700, "#8a2468", "#14041f", "#ff6a7a", 0.14)
    sufre = [(0, pose(ba=(40, 100), bb=(50, 150), cab=-4)), (0.6, pose(ba=(40, 100), bb=(50, 150), cab=-4)),
             (0.8, pose(ba=(56, 130), bb=(74, 170), cab=12)), (1.6, pose(ba=(46, 114), bb=(60, 156), cab=-12))]
    sam = samus(u + "s", 460, 2060, 1.55, sufre, d, "34", visor="#ff8a5a")
    bicho = metroide(u + "m", 0, 0, 245, color="#59e07e", rebote=14, periodo=0.55, op=0.62)
    bicho = mueve(bicho, [0, 0.45, 0.7], ["760 -80", "560 560", "545 600"], d, ARRANCA)
    flujo = aparece(corriente(15, 440, 1100, 540, 640, "#ffd23a", 24, 0.7, 15, 230), 0.6, 0.2)
    delante = g(sam + flujo + bicho, ciclo("translate", ["0 0", "-10 6", "9 -5", "-5 4", "0 0"], 0.35))
    return Plano("S015", d, Capas(f_, "", ""), delante=delante, vineta=0.75,
                 atmosfera=destello(0.6, "#ff2a40", 0.45, 0.45) + destello(1.5, "#ff2a40", 0.35, 0.45), t_foto=d * 0.6)


def S016():
    """De perfil: el ataque cesa, la cría le roza el casco y recuerda."""
    d, u = DUR["S016"], "s016"
    f_ = radial(u, 700, 700, "#3fbf8a", "#1a0c38", "#d8ffe8", 0.08)
    suelo = p_("M -200 1150 Q 512 1110 1224 1150 V 1800 H -200 Z", "#1c1440", 10)
    rod = dict(ba=(16, 40), pa=(82, -6), pb=(6, -84), carga=0.0)
    sam = samus(u + "s", 265, 1195, 0.95, [(0, pose(bb=(30, 60), inc=18, cab=16, **rod)),
                                           (1.0, pose(bb=(30, 60), inc=18, cab=16, **rod)),
                                           (1.8, pose(bb=(70, 130), inc=4, cab=-8, **rod))], d, "l")
    grande = metroide(u + "g", 0, 0, 205, rebote=14, periodo=2.0, color="#7dffb0", nucleo="#ff7a9a", op=0.55)
    grande = mueve(grande, [0, 0.4, 1.6, d], ["900 380", "880 400", "640 560", "625 565"], d, SUAVE)
    cria = metroide(u + "c", 0, 0, 56, rebote=8, periodo=0.9)
    burbuja = (circ(0, 0, 115, "#f4fff8", 10, 0.92) + circ(-92, 112, 26, "#f4fff8", 7)
               + circ(-116, 164, 14, "#f4fff8", 6) + cria)
    burbuja = en(300, 370, aparece(escala_en(0, 0, burbuja, [0, 1.6, 2.1], ["0.3", "0.3", "1"], d), 1.6, 0.3))
    delante = (sombra(265, 1195, 210) + sam + grande + burbuja + corazon(480, 560, 1.4, 2.0)
               + corazon(830, 850, 1.1, 2.4))
    return Plano("S016", d, Capas(f_, suelo, ""), delante=delante,
                 atmosfera=atm.polvo(16, 34, "#d8ffe8", 250, 1300, 0.9), t_foto=d * 0.82)


def S017():
    """Batalla final: la Madre dispara y la cría se cruza por delante."""
    d, u = DUR["S017"], "s017"
    f_ = cielo(u, [(0, "#1c0620"), (0.6, "#6a1438"), (1, "#2a0c30")]) + atm.brillo(u, 800, 520, 500, 500, "#ff4a7a", 0.5)
    m = ""
    for i in range(6):
        m += r_(-160 + i * 250, -240, 70, 1300, "#2a0c28", 6)
    m += tubo(-160, 260, 420, 190, 56, u, 1) + tubo(120, -200, 120, 620, 64, u, 2)
    m += r_(-200, 1120, W + 400, 700, "#1a0820", 10) + p_("M -200 1150 H 1224", borde=14, color="#ff4a7a", op=0.5)
    madre = madre_mecanica(u + "mb", 745, 1150, 0.72)
    herida = pose(ba=(24, 70), bb=(-30, 10), pa=(62, -40), pb=(30, -84), inc=10, cab=8, carga=0.1)
    sam = samus(u + "s", 260, 1195, 0.72, [(0, herida)], d, "l")
    t = 0.75
    rayo = plasma_rayo(u, 705, 550, 530, 700, "#ff3a8a", 62, t + 0.25)
    cria = metroide(u + "m", 0, 0, 120, rebote=14, periodo=0.8)
    cria = mueve(cria, [0, t - 0.25, t + 0.25, d], ["-60 480", "200 520", "520 700", "500 710"], d, SUAVE)
    estela = se_va(aparece(p_("M 120 540 Q 300 600 450 680", borde=30, color=VERDE, op=0.55), t - 0.1, 0.15), t + 0.5, 0.3)
    delante = (sombra(745, 1155, 210) + madre + sombra(265, 1190, 150) + sam + rayo + estela + cria
               + chispas(17, 545, 700, 40, "#ff9ac8", t + 0.45, 260, 1.1) + destello(t + 0.45, "#ffd0e8", 0.5, 0.4))
    return Plano("S017", d, Capas(f_, m, ""), delante=delante, vineta=0.65,
                 atmosfera=atm.polvo(17, 24, "#ff9ac8", 250, 1300, 0.8), t_foto=d * 0.62)


def S018():
    """La Madre arriba; la cría pasa su energía a Samus, se vuelve gris y se deshace."""
    d, u = DUR["S018"], "s018"
    f_ = cielo(u, [(0, "#3a0a2c"), (0.6, "#1c0a34"), (1, "#0d0820")]) + atm.brillo(u, 512, 430, 520, 400, "#ff4a7a", 0.5)
    madre = madre_mecanica(u + "mb", 512, 1130, 0.86)
    madre = f'<g opacity="0.93">{madre}</g>'
    suelo = r_(-200, 1150, W + 400, 700, "#120a24", 10)
    rod = pose(ba=(24, 6), bb=(40, -20), pa=(52, -86), pb=(14, 4), cab=10, carga=0.1)
    llena = pose(ba=(52, 100), bb=(48, -30), pa=(52, -86), pb=(14, 4), cab=-4, carga=1.0)
    sam = samus(u + "s", 330, 1210, 0.6, [(0, rod), (1.3, rod), (2.3, llena)], d)
    gris = 1.6
    verde = metroide(u + "v", 0, 0, 132, rebote=10, periodo=1.0)
    ceniza = metroide(u + "g", 0, 0, 132, color="#9a9aa6", nucleo="#6f6a74", rebote=4, periodo=2.0, halo=False)
    cria = se_va(verde, gris, 0.45) + aparece(se_va(ceniza, 2.55, 0.7), gris, 0.45)
    cria = en(700, 800, mueve(cria, [0, gris, d], ["0 0", "0 0", "14 70"], d, SUAVE))
    flujo = se_va(aparece(corriente(18, 690, 820, 340, 920, "#b8ffd0", 30, 0.8, 16, 150), 0.25, 0.3), 2.4, 0.4)
    rnd = random.Random(18)
    polvo_gris = "".join(chispas(180 + i, 700 + rnd.uniform(-90, 90), 830 + rnd.uniform(-90, 90), 14, col,
                                 2.5 + i * 0.12, 200, 1.1, (8, 20))
                         for i, col in enumerate(("#c9c9d4", "#9a9aa6", "#e8e8f0", "#b0b0bc")))
    delante = (sombra(330, 1210, 180) + aparece(atm.brillo(u + "p", 330, 990, 270, 300, VERDE, 0.85), 0.6, 0.9)
               + sam + flujo + cria + polvo_gris)
    return Plano("S018", d, Capas(f_, madre + suelo, ""), delante=delante, vineta=0.7,
                 rotulos=[rotulo("CEREBRO MADRE", 280, 66, caja="#c8385c", t=0.3)],
                 atmosfera=atm.polvo(18, 24, "#c8ffd8", 250, 1300, 0.7), t_foto=1.85)


def S019():
    """El superrayo arrasa a la Madre y Samus gana."""
    d, u = DUR["S019"], "s019"
    f_ = radial(u, 800, 420, "#ffd070", "#3a1060", "#fff4d0", 0.2)
    madre = madre_mecanica(u + "mb", 760, 1000, 0.6)
    madre = se_va(g(madre, ciclo("translate", ["0 0", "14 -6", "-8 6", "0 0"], 0.25)), 2.3, 0.6)
    t = 0.55
    fin = (710, 500)
    boca = (530, 850)
    rayo = ""
    for i, col in enumerate(("#ff4a9a", "#ffd23a", "#4fe8ff")):
        dy = (i - 1) * 40
        rayo += plasma_rayo(u, boca[0], boca[1], fin[0] + dy * 0.7, fin[1] + dy, col, 58, t + i * 0.05)
    firme = pose(ba=(70, 92), bb=(-4, 64), pa=(34, 8), pb=(-32, -34), inc=8, carga=1.0)
    empuja = pose(ba=(64, 98), bb=(-14, 52), pa=(32, 6), pb=(-36, -38), inc=-10, carga=1.0)
    sam = samus(u + "s", 290, 1195, 0.68, [(0, firme), (t, firme), (t + 0.2, empuja), (2.8, firme)], d, "l")
    boom = aparece(atm.brillo(u + "b", fin[0], fin[1], 420, 420, "#fff6c0", 1.0), t + 0.3, 0.3)
    delante = (madre + rayo + boom + chispas(19, 710, 500, 50, "#ffe25a", t + 0.4, 420, 1.3, (10, 30))
               + chispas(20, 710, 560, 40, "#ff9ac8", 1.9, 380, 1.3) + sombra(290, 1195, 160) + sam
               + destello(t + 0.3, "#ffffff", 0.6, 0.5) + destello(2.6, "#fff4d0", 0.75, 0.6))
    suelo = r_(-200, 1170, W + 400, 700, "#1c0c36", 10)
    return Plano("S019", d, Capas(f_, suelo, ""), delante=g(delante, ciclo("translate", ["0 0", "-5 3", "4 -3", "0 0"], 0.3)),
                 atmosfera=atm.polvo(19, 30, "#ffe6a0", 250, 1300, 0.8), t_foto=1.5)


def S020():
    """Gran general: el planeta estalla, la nave escapa y queda el recuerdo."""
    d, u = DUR["S020"], "s020"
    f_ = cielo(u, [(0, "#05061c"), (0.6, "#1a0c40"), (1, "#3a1450")]) + estrellas(20, 170)
    t = 0.35
    planeta = (atm.brillo(u, 330, 1000, 420, 420, "#ff8a3a", 0.8)
               + circ(330, 1000, 250, "#6a3a80", 11) + circ(250, 930, 60, "#3f9e6a") + circ(400, 1080, 84, "#3f9e6a")
               + circ(420, 900, 34, "#3f9e6a")
               + aparece(p_("M 180 850 L 300 990 L 270 1070 L 380 1200 M 300 990 L 450 940 L 570 990", borde=18,
                            color="#ffd23a"), 0.1, 0.2))
    boom = ""
    for k, (col, rad) in enumerate((("#ff5a1f", 330), ("#ffa32b", 240), ("#ffe58a", 140))):
        rnd = random.Random(k + 3)
        pts = []
        for i in range(18):
            a = i * math.pi / 9
            rr = rad * (1.0 if i % 2 else rnd.uniform(1.25, 1.55))
            pts.append((rr * math.cos(a), rr * math.sin(a)))
        boom += g(p_(suave(pts, tension=0.6), col, 9 if k == 0 else 0),
                  ciclo("scale", ["1", "1.09", "0.95", "1"], 0.6, k * 0.2))
    boom = en(330, 1000, aparece(g(boom, transforma("scale", [0, t, t + 0.5, d], ["0.1", "0.1", "1", "1.3"], d, LLEGA)),
                                 t, 0.1))
    escombros = chispas(201, 330, 1000, 50, "#8a5aa0", t + 0.05, 620, 1.5, (18, 48))
    huye = nave(u + "n", 0, 0, 1.05, -28)
    huye = mueve(vaiven(huye, 0, 10, 0.5), [0, 0.3, 1.2, d], ["330 1000", "380 950", "630 710", "660 685"], d, SUAVE)
    huye = escala_en(0, 0, huye, [0], ["1"], d)
    fantasma = metroide(u + "m", 0, 0, 130, rebote=20, periodo=1.3, op=0.45, nucleo="#ff7a9a")
    fantasma = en(330, 600, aparece(escala_en(0, 0, fantasma, [0, 2.0, 2.7], ["0.5", "0.5", "1"], d), 2.0, 0.6, 0.92))
    delante = (se_va(planeta, t + 0.15, 0.3) + boom + escombros + huye + fantasma
               + corazon(470, 500, 1.3, 2.7) + destello(t, "#fff4d0", 0.85, 0.7))
    return Plano("S020", d, Capas(f_, "", ""), delante=delante,
                 rotulos=[rotulo("¿Y TÚ?", 320, 104, t=2.2)],
                 atmosfera=atm.polvo(20, 30, "#ffd0a0", 250, 1300, 0.8), t_foto=d * 0.82)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

HOJAS = ("samus", "metroide", "ridley", "cerebro", "cientificos")


def hoja_personaje(nombre):
    fondo, extra = "#eef0f4", ""
    sombras = lambda x, rx, y=1290: f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="30" fill="#cfd3dc"/>'  # noqa: E731
    if nombre == "samus":
        cuerpo = (sombras(410, 260) + samus("hsa", 410, 1280, 1.26, HEROE, 4, respira=False)
                  + circ(795, 420, 170, "#dfe3ec", 8) + cabeza_suelta("hsb", 815, 420, 0.82, "34", "cara", "feliz"))
    elif nombre == "metroide":
        fondo = "#2a1c4a"
        cuerpo = metroide("hme", 512, 600, 290, rebote=0) + metroide("hmf", 800, 1160, 100, rebote=0)
    elif nombre == "ridley":
        cuerpo = sombras(512, 280, 1210) + ridley("hri", 522, 880, 1.02, 0.1, 4)
    elif nombre == "cerebro":
        fondo = "#dfe2ea"
        cuerpo = sombras(360, 260) + madre_mecanica("hcm", 360, 1280, 0.95) + tanque("hct", 800, 1280, 0.62)
    else:
        cuerpo = (sombras(300, 160) + sombras(730, 150)
                  + figura(CIENT_A, POSES["de_pie"], 300, 1280, 1.18, "hca", 14, "feliz")
                  + figura(CIENT_B, POSES["hablar"], 730, 1280, 1.1, "hcb", -14, "feliz"))
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{fondo}"/>{cuerpo}{extra}</svg>')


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
            print(k, "ok", f"{svg.stat().st_size // 1024} KB", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(hoja_personaje(k), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 0.05)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
