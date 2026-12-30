"""
«Tekken: la historia de Kazuya Mishima»: 18 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/kazuya.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/kazuya.py S007 hojas      # algo suelto

Salida: data/ilustraciones/tekken_la_historia_de_kazuya/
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

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, mezcla, oscuro, claro, union, escribir,  # noqa: E402
                     transforma, ciclo, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "tekken_la_historia_de_kazuya"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-06" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
ROJO = "#d3222a"
MORADO = "#8a3fd0"
LILA = "#c98bff"
ORO = "#f0c23b"


class Actor(rig.Actor):
    """Con tres intermedios por gesto en vez de cinco: se ve igual y el SVG pesa mucho menos."""

    pasos = 3

    def fotogramas_clave(self, pasos=None):
        return super().fotogramas_clave(pasos or self.pasos)


# ================================================================ reparto

PIEL_K = "#e6ac84"
KAZUYA = Personaje("kazuya", piel=PIEL_K, pelo=("flecha", "#17131c"), ojos="#3a2418",
                   superior="desnudo", color=PIEL_K, pantalon="#f2efe6", zapatos=PIEL_K,
                   mandibula="cuadrada", corpulencia=1.2,
                   accesorios=("cicatriz_pecho", "guantes", "cejas_duras"))
_PIEL_D = mezcla(PIEL_K, "#8b6aa8", 0.3)
DIABLO = KAZUYA.con(nombre="diablo", piel=_PIEL_D, color=_PIEL_D, zapatos=_PIEL_D,
                    accesorios=("cicatriz_pecho", "guantes", "cejas_duras", "diablo"))
NINO = Personaje("kazuya_nino", piel="#f0bd98", pelo=("flechita", "#17131c"), ojos="#3a2418",
                 superior="kimono", color="#2f5f9e", interior="#f4f1e8", corbata="#17131c",
                 pantalon="#27467a", zapatos="#f0bd98", mandibula="redonda", corpulencia=0.82,
                 accesorios=("cabezon",))
NINO_HERIDO = NINO.con(nombre="herido", accesorios=("cabezon", "vendas"))
PIEL_H = "#d29672"
HEIHACHI = Personaje("heihachi", piel=PIEL_H, pelo=("picos", "#b9bcc6"), ojos="#2c2024",
                     superior="kimono", color="#2b2832", interior=PIEL_H, corbata="#a8222a",
                     pantalon="#221f29", zapatos=PIEL_H, mandibula="cuadrada", corpulencia=1.24,
                     accesorios=("bigote", "anciano"))


# ---------------------------------------------------------------- rasgos que la librería no trae

cara._PELOS.update({"flecha": (14, -68, 6), "flechita": (12, -62, 4), "picos": (0, -96, 8)})
cara.EXPRESIONES["cruel"] = cara.Expresion(
    ceja_int=12, ceja_ext=-14, ceja_arco=2, parpado=0.3, parpado_ang=0.22, parpado_inf=0.3, pupila=0.85,
    boca_ancho=40, comisura_a=-4, comisura_b=-18, boca_arriba=-2, boca_abajo=20, dientes=1,
    apretados=0.9, ceno=0.7, surcos=0.9)

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_cabeza_base = cara.cabeza
_pelo_detras_base = cara.pelo_detras
_ojo_base = cara._ojo
_torso_base = rig._torso
_brazo_base = rig._brazo


def _pelo_delante(p, psi, o):
    estilo, color = p.pelo
    s = math.sin(psi)
    if estilo == "picos":
        hijos = []
        for lado in (-1, 1):
            a = lado * math.pi / 2 + psi
            bx = 96 * math.sin(a) - 16 * s
            d = 1 if math.sin(a) >= 0 else -1
            pts = [(bx - d * 16, -78), (bx + d * 16, -104), (bx + d * 92, -188), (bx + d * 52, -116),
                   (bx + d * 72, -104), (bx + d * 34, -66), (bx + d * 44, -36), (bx + d * 10, -14),
                   (bx + d * 2, 16), (bx - d * 10, -20)]
            hijos.append(N("path", d="M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z",
                           fill=color, stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"))
            hijos.append(N("path", d=f"M {f(bx + d * 8)} -74 L {f(bx + d * 58)} -140 M {f(bx + d * 10)} -48 L {f(bx + d * 40)} -78",
                           fill="none", stroke=oscuro(color, 0.3), stroke_width=o * 0.8, stroke_linecap="round"))
        hijos.append(N("path", d=f"M {f(-52 + 34 * s)} -86 Q {f(-24 + 34 * s)} -106 {f(14 + 34 * s)} -102",
                       fill="none", stroke="#fff4e0", stroke_width=o * 1.5, stroke_linecap="round", opacity=0.55))
        return G(*hijos)
    if estilo in ("flecha", "flechita"):
        k = 1.0 if estilo == "flecha" else 0.6

        def x_(x, y):
            alto = max(0, -y - 60) / 140
            return (x - 58 * s * alto, -100 + (y + 100) * (k if y < -100 else 1))

        fuera = [(-98, -22), (-116, -88), (-136, -156), (-88, -136), (-92, -204), (-40, -156), (-18, -232),
                 (16, -164), (60, -222), (64, -152), (124, -188), (100, -122), (142, -124), (108, -82), (98, -22)]
        dentro = [(82, -58), (56, -82), (22, -78), (0, -54), (-22, -78), (-56, -82), (-82, -58)]
        if math.cos(psi) < -0.3:
            dentro = [(72, 50), (36, 68), (0, 58), (-36, 68), (-72, 50)]
        else:
            dentro = [(x + 40 * s, y) for x, y in dentro]
        pts = [x_(*q) for q in fuera] + dentro
        brillo = [x_(*q) for q in ((-60, -116), (-66, -170), (-36, -128), (-6, -184), (10, -130), (48, -180), (44, -122))]
        return G(N("path", d="M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z", fill=color,
                   stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"),
                 N("path", d="M " + " L ".join(f"{f(x)} {f(y)}" for x, y in brillo), fill="none",
                   stroke=claro(color, 0.28), stroke_width=o * 0.9, stroke_linecap="round", stroke_linejoin="round"))
    return _pelo_delante_base(p, psi, o)


def _ojo(lado, psi, e, p, mirada, uid, o, parpadeo):
    if "diablo" not in p.accesorios or lado != 1:
        return _ojo_base(lado, psi, e, p, mirada, uid, o, parpadeo)
    cx, kk, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(math.sin(psi)))
    base = _ojo_base(lado, psi, e, p.con(ojos="#ff1420"), mirada, uid, o, None)
    halo = [N("circle", cx=cx, cy=-6, r=rad, fill="#ff1f2a", opacity=op * vis) for rad, op in
            ((50, 0.14), (36, 0.2))]
    nucleo = N("ellipse", cx=cx, cy=-5, rx=17 * kk, ry=12, fill="#ff2430", opacity=vis)
    punto = N("circle", cx=cx - 3, cy=-8, r=5, fill="#fff2d0", opacity=vis)
    pulso = '<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;0.45;1"/>'
    return G(base, nucleo, punto, G(*halo, extra=pulso))


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    extra = []
    nx = 82 * s
    if "cejas_duras" in ac:
        extra.append(N("path", d=f"M {f(nx - 9)} -40 L {f(nx - 4)} -27 M {f(nx + 9)} -40 L {f(nx + 4)} -27",
                       fill="none", stroke=oscuro(p.piel, 0.45), stroke_width=o * 0.8, stroke_linecap="round",
                       opacity=1 if c > 0.2 else 0))
    if "bigote" in ac:
        x = 74 * s
        d = (f"M {f(x)} 36 C {f(x - 22)} 28 {f(x - 46)} 38 {f(x - 62)} 70 C {f(x - 74)} 82 {f(x - 62)} 90 {f(x - 52)} 80 "
             f"C {f(x - 38)} 56 {f(x - 18)} 52 {f(x)} 50 C {f(x + 18)} 52 {f(x + 38)} 56 {f(x + 52)} 80 "
             f"C {f(x + 62)} 90 {f(x + 74)} 82 {f(x + 62)} 70 C {f(x + 46)} 38 {f(x + 22)} 28 {f(x)} 36 Z")
        extra.append(N("path", d=d, fill="#d3d5dc", stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round",
                       opacity=1 if c > -0.1 else 0))
    if "anciano" in ac:
        d = (f"M {f(nx - 44)} -78 Q {f(nx)} -90 {f(nx + 44)} -78 M {f(nx - 34)} -94 Q {f(nx)} -104 {f(nx + 34)} -94 "
             f"M {f(nx - 62)} 16 q 10 10 26 8 M {f(nx + 62)} 16 q -10 10 -26 8")
        extra.append(N("path", d=d, fill="none", stroke=oscuro(p.piel, 0.36), stroke_width=o * 0.7,
                       stroke_linecap="round", opacity=1 if c > 0.2 else 0))
    if "vendas" in ac:
        extra.append(N("path", d=f"M -97 -44 Q {f(20 * s)} -80 97 -60 L 99 -36 Q {f(20 * s)} -54 -99 -20 Z",
                       fill="#f3efe2", stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round"))
        x, k, vis = cara._proy(0.62, psi, 90)
        extra.append(G(N("path", d=f"M {f(x - 16 * k)} 30 L {f(x + 16 * k)} 48 M {f(x + 16 * k)} 30 L {f(x - 16 * k)} 48",
                         fill="none", stroke=TINTA, stroke_width=o * 4, stroke_linecap="round"),
                       N("path", d=f"M {f(x - 16 * k)} 30 L {f(x + 16 * k)} 48 M {f(x + 16 * k)} 30 L {f(x - 16 * k)} 48",
                         fill="none", stroke="#f0d9b0", stroke_width=o * 2.4, stroke_linecap="round"), opacity=vis))
        x, k, vis = cara._proy(-0.66, psi, 90)
        extra.append(N("path", d=f"M {f(x - 14 * k)} 24 l {f(22 * k)} 14 M {f(x - 18 * k)} 38 l {f(16 * k)} 10",
                       fill="none", stroke="#a8503e", stroke_width=o * 0.8, stroke_linecap="round", opacity=vis))
    if "diablo" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.5, psi, 90)
            d = (f"M {f(x - lado * 24 * k)} -74 C {f(x - lado * 4 * k)} -124 {f(x + lado * 24 * k)} -156 "
                 f"{f(x + lado * 92 * k)} -176 C {f(x + lado * 58 * k)} -142 {f(x + lado * 44 * k)} -104 {f(x + lado * 26 * k)} -66 Z")
            extra.append(N("path", d=d, fill="#d9c2f2", stroke=TINTA, stroke_width=o * 1.2,
                           stroke_linejoin="round", opacity=1 if math.cos(lado * 0.5 + psi) > -0.3 else 0))
        x, k, vis = cara._proy(0.55, psi, 92)
        extra.append(N("path", d=f"M {f(x + 2 * k)} -74 L {f(x + 14 * k)} -50 L {f(x + 4 * k)} -46 M {f(x)} 22 L {f(x + 16 * k)} 44 "
                                 f"L {f(x + 6 * k)} 66", fill="none", stroke=MORADO, stroke_width=o * 1.3,
                       stroke_linecap="round", stroke_linejoin="round", opacity=vis))
    return G(_accesorios_base(p, psi, o), *extra)


def _cabeza(p, *a, **kw):
    n = _cabeza_base(p, *a, **kw)
    if "cabezon" in p.accesorios:
        return T("translate", "0 -16", T("scale", "1.2", n))
    return n


def _pelo_detras(p, psi):
    n = _pelo_detras_base(p, psi)
    if "cabezon" in p.accesorios:
        return T("translate", "0 -16", T("scale", "1.2", n))
    return n


def _trazo(esq, puntos, color, ancho, **mas):
    return rig._trazo(esq, puntos, color, ancho, **mas)


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    hijos = [base]
    frente = math.cos(math.radians(esq.vista.giro)) > 0.2
    if p.superior == "kimono":
        if frente:
            hondo = 34
            v = [(196, -0.72), (190, 0), (196, 0.72), (120, 0.36), (hondo, 0.0), (120, -0.36)]
            hijos.append(rig._forma(esq, v, p.interior, o))
            if "anciano" in p.accesorios:
                linea = oscuro(p.piel, 0.36)
                hijos.append(_trazo(esq, [(136, -0.42), (118, -0.2), (126, 0)], linea, o * .9))
                hijos.append(_trazo(esq, [(126, 0), (118, 0.2), (136, 0.42)], linea, o * .9))
                hijos.append(_trazo(esq, [(122, 0), (60, 0)], linea, o * .8))
            borde = claro(p.color, 0.22) if "anciano" not in p.accesorios else p.corbata
            for lado in (-1, 1):
                hijos.append(_trazo(esq, [(198, lado * 0.78), (132, lado * 0.45), (hondo - 8, 0.0)], TINTA, 24))
                hijos.append(_trazo(esq, [(198, lado * 0.78), (132, lado * 0.45), (hondo - 8, 0.0)], borde, 15))
        cinto = [(12, -1.6), (6, 0), (12, 1.6)]
        hijos.append(_trazo(esq, cinto, TINTA, 34))
        hijos.append(_trazo(esq, cinto, p.corbata, 23))
        if frente:
            hijos.append(_trazo(esq, [(6, 0.05), (-44, -0.26)], p.corbata, 17))
            hijos.append(_trazo(esq, [(6, 0.05), (-50, 0.24)], p.corbata, 17))
    elif "cicatriz_pecho" in p.accesorios:
        linea = oscuro(p.piel, 0.34)
        if frente:
            hijos.append(_trazo(esq, [(142, -0.85), (110, -0.5), (108, -0.2), (124, -0.02)], linea, o * .9))
            hijos.append(_trazo(esq, [(124, 0.02), (108, 0.2), (110, 0.5), (142, 0.85)], linea, o * .9))
            hijos.append(_trazo(esq, [(122, 0), (60, 0), (18, 0)], linea, o * .7))
            for h in (82, 58, 36):
                hijos.append(_trazo(esq, [(h, -0.4), (h - 4, 0), (h, 0.4)], linea, o * .65))
            corte = [(168, -0.62), (146, -0.34), (138, -0.3), (112, -0.02), (104, 0.0), (80, 0.34), (54, 0.52)]
            hijos.append(_trazo(esq, corte, "#9a4640", 17))
            hijos.append(_trazo(esq, corte, "#f2b5a2", 7))
            hijos.append(_trazo(esq, [(132, -0.06), (100, -0.3)], "#9a4640", 10))
        cinto = [(2, -1.6), (-4, 0), (2, 1.6)]
        hijos.append(_trazo(esq, cinto, TINTA, 32))
        hijos.append(_trazo(esq, cinto, "#1d1a22", 22))
        if frente:
            hijos.append(_trazo(esq, [(-6, 0.0), (-58, -0.24)], "#1d1a22", 16))
            hijos.append(_trazo(esq, [(-6, 0.0), (-62, 0.22)], "#1d1a22", 16))
    return G(*hijos)


def _brazo(esq, n, o, luz):
    p = esq.p
    base = _brazo_base(esq, n, o, luz)
    if "guantes" not in p.accesorios:
        return base
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    M, C = (m[0], m[1]), (c[0], c[1])
    ang = math.atan2(M[1] - C[1], M[0] - C[0])
    if math.hypot(M[0] - C[0], M[1] - C[1]) < 12:
        ang = math.pi / 2
    lado = -1 if n == "a" else 1
    espejo = (1 if math.cos(ang) >= 0 else -1) if abs(math.cos(ang)) > 0.35 else -lado
    k = m[2] * (0.92 + 0.08 * p.corpulencia) * 1.18
    ux, uy = math.cos(ang), math.sin(ang)
    muneca = (M[0] - ux * 34, M[1] - uy * 34)
    return G(base, union([(muneca, 21 * m[2], M, 21 * m[2])], "#a3141c", o),
             manos.mano(getattr(esq.pose, "mano_" + n), M, ang, espejo, k, ROJO, o, "#7a0f18"))


cara._accesorios = _accesorios
cara._ojo = _ojo
cara.cabeza = _cabeza
cara.pelo_delante = _pelo_delante
cara.pelo_detras = _pelo_detras
rig._torso = _torso
rig._brazo = _brazo


# ================================================================ utilidades

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def aparece(svg, t, fundido=0.25, hasta=1):
    """Invisible hasta `t`."""
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4):
    return (f'<g><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'values="1;0"/>{svg}</g>')


def en(svg, x, y, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{svg}</g>'


def destello(t, color="#e8f0ff", op=0.6, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, respira=True, mirada=(0, 0)):
    """Un personaje sin gesto (figurantes, siluetas, hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def silueta(svg, uid, color="#0c0a18", op=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    m = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-600" y="-900" width="2400" height="2800" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def suelto(uid, actor, enc, dur):
    return Plano(uid + "x", dur)._actor(0, actor, enc)


def entra(dur, dx, dy, t=0.55):
    return transforma("translate", [0, t], [f"{dx} {dy}", "0 0"], dur, LLEGA)


def poli(pts):
    return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"


def rayo(semilla, x0, y0, x1, y1, t, color="#dfe8ff", halo="#7f9bff", ancho=9, repite=0.0):
    """Relámpago quebrado con una rama; parpadea en `t` (y cada `repite` segundos)."""
    rnd = random.Random(semilla)
    pts = [(x0, y0)]
    for i in range(1, 8):
        u = i / 8
        pts.append((x0 + (x1 - x0) * u + rnd.uniform(-46, 46), y0 + (y1 - y0) * u + rnd.uniform(-20, 20)))
    pts.append((x1, y1))
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts)
    q = pts[3]
    d += f" M {f(q[0])} {f(q[1])} l {f(rnd.uniform(40, 90))} {f(rnd.uniform(50, 90))} l {f(rnd.uniform(-20, 40))} {f(rnd.uniform(50, 80))}"
    trazos = (p_(d, borde=ancho * 4, color=halo, op=0.28) + p_(d, borde=ancho * 1.8, color=halo, op=0.7)
              + p_(d, borde=ancho * 0.7, color=color))
    bucle = f'dur="{f(repite)}s" repeatCount="indefinite"' if repite else 'dur="1.3s" fill="freeze"'
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" {bucle} calcMode="linear" '
            f'keyTimes="0;0.05;0.12;0.18;0.42;0.6;1" values="0;1;0.25;1;0.7;0;0"/>{trazos}</g>')


def cielo(uid, paradas, y1=900):
    return (esc._grad(uid + "cielo", paradas)
            + r(esc.X0, -200, esc.X1 - esc.X0, y1 + 200, f"url(#{uid}cielo)")
            + r(esc.X0, y1 - 1, esc.X1 - esc.X0, H - y1 + 200, paradas[-1][1]))


def nubes(semilla, y0, y1, color, n=9, op=1.0):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, y = rnd.uniform(-60, 1080), rnd.uniform(y0, y1)
        forma = "".join(f'<ellipse cx="{f(x + dx)}" cy="{f(y + dy)}" rx="{f(rx)}" ry="{f(rx * 0.46)}" fill="{color}"/>'
                        for dx, dy, rx in ((0, 0, 140), (110, 18, 100), (-104, 22, 96), (34, -34, 90)))
        d = rnd.uniform(30, 70) * (1 if i % 2 else -1)
        out += f'<g opacity="{f(op * rnd.uniform(0.6, 1))}">{ciclo("translate", ["0 0", f"{f(d)} 0", "0 0"], rnd.uniform(6, 10))}{forma}</g>'
    return out


def mar(y, semilla, color="#16324f", espuma="#cfe6f2", capas=4, paso=150, hondo=1700):
    """Mar embravecido: olas con cresta que van y vienen, cada capa a su ritmo."""
    rnd = random.Random(semilla)
    out = ""
    alto_capa = 90
    for i in range(capas):
        yy = y + i * alto_capa * (0.7 + 0.28 * i)
        p = paso * (1 + 0.28 * i)
        a = 34 + 14 * i
        x, d, crestas = -500.0, f"M -500 {f(yy)}", ""
        while x < 1500:
            h = a * rnd.uniform(0.7, 1.25)
            d += f" Q {f(x + p * 0.55)} {f(yy - h * 0.4)} {f(x + p * 0.72)} {f(yy - h)} Q {f(x + p * 0.8)} {f(yy - h * 0.2)} {f(x + p)} {f(yy)}"
            crestas += (f"M {f(x + p * 0.42)} {f(yy - h * 0.34)} Q {f(x + p * 0.62)} {f(yy - h * 0.62)} {f(x + p * 0.72)} {f(yy - h)} "
                        f"Q {f(x + p * 0.79)} {f(yy - h * 0.5)} {f(x + p * 0.9)} {f(yy - h * 0.22)} ")
            x += p
        d += f" V {hondo} H -500 Z"
        sentido = 1 if i % 2 else -1
        out += (f'<g>{ciclo("translate", ["0 0", f"{f(sentido * p * 0.55)} {f(12 + 4 * i)}", "0 0"], 2.2 + 0.35 * i, i * 0.4)}'
                + p_(d, mezcla(color, "#050a18", i * 0.13), 6)
                + p_(crestas, borde=9 + i * 2, color=espuma, op=0.8) + "</g>")
    return out


def espuma(x, y, t, s=1.0, color="#e4f4fb"):
    """Salpicón: gotas que saltan y caen en `t`."""
    rnd = random.Random(int(x * 7 + y))
    gotas = "".join(f'<circle cx="{f(rnd.uniform(-90, 90))}" cy="{f(-rnd.uniform(0, 150) * (1 - 0.3 * (i % 2)))}" '
                    f'r="{f(rnd.uniform(7, 17))}" fill="{color}"/>' for i in range(22))
    base = f'<ellipse rx="110" ry="30" fill="{color}" opacity="0.85"/>'
    sube = transforma("scale", [t, t + 0.35, t + 1.0], ["0.2 0.1", "1 1.3", "1.3 0.5"], 30, LLEGA)
    return en(se_va(aparece(f"<g>{sube}{base}{gotas}</g>", t, 0.08), t + 0.75, 0.45), x, y, s)


def farallon(x_borde, y_cima, lado=-1, color="#2c2a3e", semilla=4, hondo=1750):
    """El acantilado: la pared de roca cuyo borde está en (x_borde, y_cima). `lado` = hacia dónde se extiende."""
    rnd = random.Random(semilla)
    fuera = x_borde + lado * 900
    pts = [(fuera, y_cima + 26), (x_borde + lado * 420, y_cima - 6), (x_borde + lado * 170, y_cima + 10), (x_borde, y_cima)]
    y, x = y_cima, x_borde
    for i, (dy, dx) in enumerate(((46, 30), (60, -66), (110, -20), (90, -84), (150, 10), (130, -60), (200, 30), (260, -40))):
        y += dy
        x = x_borde - lado * dx + rnd.uniform(-14, 14)
        pts.append((x, y))
    pts += [(x - lado * 40, hondo), (fuera, hondo)]
    out = p_(poli(pts), color, 9)
    for i in range(9):
        yy = y_cima + 80 + i * 95 + rnd.uniform(-20, 20)
        xx = x_borde + lado * rnd.uniform(60, 300)
        out += p_(f"M {f(xx)} {f(yy)} l {f(lado * 60)} {f(-34)} l {f(lado * 36)} {f(52)} l {f(lado * 80)} {f(-10)}",
                  borde=7, color=oscuro(color, 0.45))
        out += p_(f"M {f(xx)} {f(yy + 10)} l {f(-lado * 26)} {f(70)} l {f(lado * 50)} {f(26)}", borde=6,
                  color=claro(color, 0.14))
    cima = [(fuera, y_cima + 26), (x_borde + lado * 420, y_cima - 6), (x_borde + lado * 170, y_cima + 10), (x_borde, y_cima),
            (x_borde + lado * 14, y_cima + 30), (x_borde + lado * 240, y_cima + 42), (fuera, y_cima + 60)]
    out += p_(poli(cima), "#3c5a4a", 7)
    for i in range(14):
        gx = x_borde + lado * (14 + i * 34)
        out += p_(f"M {f(gx)} {f(y_cima + 8)} q {f(-lado * 4)} -18 {f(-lado * 18)} -26 M {f(gx)} {f(y_cima + 8)} q 2 -14 10 -22",
                  borde=5, color="#4f7a5c")
    return out


def tormenta(uid, horizonte, rayos=((790, 0.15, 31), (240, 1.4, 17))):
    fondo = cielo(uid, [(0, "#0b0e22"), (0.55, "#243055"), (1, "#5a6a8c")], horizonte)
    fondo += atm.brillo(uid + "lz", 700, horizonte - 250, 520, 300, "#8aa4d8", 0.45)
    fondo += nubes(3, -40, 240, "#151a33", 9) + nubes(8, 220, 420, "#242c4c", 6, 0.85)
    for x, t, sem in rayos:
        fondo += rayo(sem, x + 40, 60, x - 30, horizonte, t, repite=2.6)
    return fondo


def lluvia(semilla=5, op=0.35):
    return atm.lluvia(semilla, 110, 52, 3, op, viento=-0.3)


def dojo(uid, hz=880):
    pared = r(esc.X0, -200, esc.X1 - esc.X0, hz + 210, "#5a3a26")
    for i, x in enumerate((-40, 250, 540, 830)):
        pared += r(x, 250, 250, hz - 300, "#f0dcae", 9)
        for k in range(1, 4):
            pared += p_(f"M {f(x + k * 62)} 250 V {hz - 50}", borde=6, color="#7a5a3a")
        for k in range(1, 6):
            pared += p_(f"M {x} {f(250 + k * 90)} H {x + 250}", borde=6, color="#7a5a3a")
    for x in (-20, 262, 762, 1044):
        pared += r(x - 24, 120, 48, hz - 120, "#3a2318", 8)
    pared += r(esc.X0, 190, esc.X1 - esc.X0, 56, "#3a2318", 8) + r(esc.X0, hz - 52, esc.X1 - esc.X0, 56, "#3a2318", 8)
    pergamino = (r(412, 262, 200, 360, "#f7eed6", 9) + r(394, 248, 236, 26, "#8a1f24", 7, 10) + r(394, 612, 236, 26, "#8a1f24", 7, 10)
                 + "".join(f'<text x="512" y="{y}" text-anchor="middle" font-family="\'Hiragino Mincho ProN\', serif" '
                           f'font-size="130" font-weight="900" fill="#1b1420">{c}</text>' for c, y in (("三", 415), ("島", 560))))
    fondo = pared + pergamino + atm.brillo(uid + "do", 512, 480, 620, 520, "#ffcf7a", 0.3)
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#8a5c36", 9)
    for x in range(-700, 1800, 170):
        medio += p_(f"M {f(512 + (x - 512) * .45)} {hz + 4} L {x} {H + 120}", borde=5, color="#5c3a22")
    for y in (hz + 110, hz + 300):
        medio += p_(f"M -140 {y} H 1180", borde=4, color="#5c3a22")
    return esc.Capas(fondo, medio, atm.polvo(12, 26, "#ffe0a0", 300, 1200, 0.6))


def torre(uid, hz=1150):
    """La sede de la empresa de noche, vista desde abajo."""
    fondo = (cielo(uid, [(0, "#060920"), (0.6, "#1a1f48"), (1, "#5a3a68")], hz)
             + '<circle cx="190" cy="330" r="66" fill="#eef0ff"/>' + atm.brillo(uid + "lu", 190, 330, 210, 210, "#aab4ff", 0.55)
             + esc.edificios(hz, 6, 160, 460, "#1c2046", densidad=0.26))
    medio = p_(f"M 470 {hz + 60} L 560 210 L 880 160 L 1030 {hz + 60} Z", "#1d2a4c", 10)
    medio += p_(f"M 560 210 L 880 160 L 860 120 L 590 162 Z", "#2e4070", 9) + p_("M 720 132 V 0", borde=10, color="#2e4070")
    medio += '<circle cx="720" cy="12" r="12" fill="#ff3030"><animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;0.1;1"/></circle>'
    rnd = random.Random(12)
    for fila in range(19):
        y = 250 + fila * 48
        u = (y - 180) / (hz - 180)
        x0, x1 = 556 - 80 * u + 18, 890 + 128 * u - 18
        for i in range(8):
            x = x0 + (x1 - x0) * i / 8
            if 2 <= i <= 4 and 3 <= fila <= 14:
                continue
            luz = "#ffd67a" if rnd.random() < 0.55 else "#34497a"
            medio += p_(f"M {f(x)} {y} h {f((x1 - x0) / 8 - 12)} l 2 28 h {f(-(x1 - x0) / 8 + 10)} Z", luz, 0)
    cartel = r(646, 470, 108, 545, "#12081a", 9, 18)
    for i, letra in enumerate("MISHIMA"):
        cartel += (f'<text x="700" y="{538 + i * 74}" text-anchor="middle" font-family="\'Arial Black\', sans-serif" '
                   f'font-weight="900" font-size="66" fill="#ff4a4a">{letra}</text>')
    medio += atm.brillo(uid + "ne", 700, 742, 190, 360, "#ff2a3a", 0.5, 2.2) + cartel
    medio += r(esc.X0, hz + 40, esc.X1 - esc.X0, H, "#10112a", 9)
    return esc.Capas(fondo, medio, "")


def publico(semilla, y, color, n=15, s=1.0):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = -90 + i * 1200 / n + rnd.uniform(-14, 14)
        brazos = (p_(f"M {f(x - 30 * s)} {f(y + 40 * s)} l {f(-22 * s)} {f(-66 * s)} M {f(x + 30 * s)} {f(y + 40 * s)} l {f(22 * s)} {f(-66 * s)}",
                     borde=18 * s, color=color) if rnd.random() < 0.35 else "")
        out += (f'<g>{ciclo("translate", ["0 0", f"0 {f(-18 * s)}", "0 0"], rnd.uniform(.6, 1.1), rnd.uniform(0, 1))}'
                f'{brazos}<circle cx="{f(x)}" cy="{f(y)}" r="{f(29 * s)}" fill="{color}"/>'
                f'<path d="M {f(x - 46 * s)} {f(y + 100 * s)} Q {f(x - 42 * s)} {f(y + 24 * s)} {f(x)} {f(y + 24 * s)} '
                f'Q {f(x + 42 * s)} {f(y + 24 * s)} {f(x + 46 * s)} {f(y + 100 * s)} Z" fill="{color}"/></g>')
    return out


def foco(uid, x, y, xs, ys, ancho, color="#fff0c0", op=0.2, per=3.4):
    d = f"M {f(x - 16)} {y} L {f(x + 16)} {y} L {f(xs + ancho)} {ys} L {f(xs - ancho)} {ys} Z"
    giro = (f'<animateTransform attributeName="transform" type="rotate" dur="{f(per)}s" repeatCount="indefinite" '
            f'calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" '
            f'values="-5 {x} {y};6 {x} {y};-5 {x} {y}"/>')
    return (f'<g>{giro}{p_(d, color, op=op)}<circle cx="{x}" cy="{y}" r="30" fill="#fffbe8"/>'
            + atm.brillo(uid + f"f{x}", x, y, 100, 100, color, 0.8) + "</g>")


def arena(uid, hz=860, luces=True):
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#160f2a") + atm.brillo(uid + "ar", 512, hz - 200, 700, 520, "#b0442a", 0.45)
    for i, (y, col, s) in enumerate(((hz - 250, "#2c1c42", 0.66), (hz - 180, "#241636", 0.78), (hz - 100, "#1a0f2a", 0.92))):
        fondo += r(esc.X0, y + 50 * s, esc.X1 - esc.X0, 160, col) + publico(20 + i, y, col, 17 - 2 * i, s)
    rnd = random.Random(9)
    for i in range(14):
        x, y = rnd.uniform(60, 960), rnd.uniform(hz - 270, hz - 60)
        fondo += (f'<circle cx="{f(x)}" cy="{f(y)}" r="7" fill="#ffffff" opacity="0"><animate attributeName="opacity" '
                  f'dur="{f(rnd.uniform(1.1, 2.2))}s" begin="{f(rnd.uniform(0, 1.5))}s" repeatCount="indefinite" '
                  f'keyTimes="0;0.06;0.16;1" values="0;1;0;0"/></circle>')
    medio = p_(f"M -140 {hz + 40} H 1180 V {H + 100} H -140 Z", "#7a2430", 10)
    medio += p_(f"M 80 {hz + 90} H 944 L 1160 {H + 60} H -140 Z", "#c99a62", 10)
    medio += p_(f"M 512 {hz + 190} m -270 0 a 270 76 0 1 0 540 0 a 270 76 0 1 0 -540 0", borde=14, color="#8a5a36")
    medio += p_(f"M -140 {hz + 40} H 1180", borde=20, color=ORO)
    if luces:
        medio += (foco(uid, 110, 190, 330, hz + 260, 180, op=0.14, per=3.1)
                  + foco(uid, 914, 190, 690, hz + 260, 180, op=0.14, per=3.8))
    return esc.Capas(fondo, medio, atm.polvo(44, 30, "#ffe0a0", 240, 1300, 0.7))


def lava(y, semilla, hondo=1700):
    rnd = random.Random(semilla)
    out = ""
    for i, (col, dy, per) in enumerate((("#d8361a", 0, 2.6), ("#ff7a1f", 60, 3.2), ("#ffb52e", 210, 2.2))):
        x, d = -400.0, f"M -400 {y + dy}"
        while x < 1450:
            d += f" q {f(60)} {f(-rnd.uniform(16, 40))} {f(120)} 0 q {f(50)} {f(rnd.uniform(10, 26))} {f(100)} 0"
            x += 220
        d += f" V {hondo} H -400 Z"
        out += f'<g>{ciclo("translate", ["0 0", f"{f(70 if i % 2 else -70)} 10", "0 0"], per)}{p_(d, col, 6 if i < 2 else 0)}</g>'
    for _ in range(16):
        x, yy, p = rnd.uniform(40, 980), rnd.uniform(y + 40, y + 330), rnd.uniform(0.9, 1.9)
        out += (f'<circle cx="{f(x)}" cy="{f(yy)}" r="4" fill="#ffd23f" stroke="#fff0a8" stroke-width="3">'
                f'<animate attributeName="r" dur="{f(p)}s" begin="{f(-rnd.uniform(0, p))}s" repeatCount="indefinite" '
                f'keyTimes="0;0.85;1" values="3;{f(rnd.uniform(14, 30))};0"/></circle>')
    return out


def chispas(semilla, n=40, y0=200, y1=1300):
    return atm.polvo(semilla, n, "#ffb35a", y0, y1, 0.95)


def ascuas(semilla, n=26, y=1250, alto=900):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, p = rnd.uniform(60, 960), rnd.uniform(1.6, 3.4)
        out += (f'<circle cx="{f(x)}" cy="{y}" r="{f(rnd.uniform(3, 7))}" fill="#ffc04a">'
                f'<animate attributeName="cy" dur="{f(p)}s" begin="{f(-rnd.uniform(0, p))}s" repeatCount="indefinite" values="{y};{f(y - alto)}"/>'
                f'<animate attributeName="opacity" dur="{f(p)}s" begin="{f(-rnd.uniform(0, p))}s" repeatCount="indefinite" values="0;1;0"/></circle>')
    return out


def crater(uid, hz=800, borde_y=1000):
    """La boca del volcán: paredes de roca y lava al fondo."""
    fondo = (cielo(uid, [(0, "#12040c"), (0.55, "#4a0c14"), (1, "#e8501a")], hz)
             + atm.humo(uid, 250, hz - 200, "#170810", 7, 620, 5.0, 2.8) + atm.humo(uid, 800, hz - 240, "#170810", 7, 620, 4.2, 2.8)
             + atm.brillo(uid + "cr", 512, hz, 640, 420, "#ff8a1f", 0.85))
    fondo += p_(f"M -140 {hz - 330} L 60 {hz - 260} L 130 {hz - 130} L 250 {hz - 60} L 320 {hz + 80} H -140 Z", "#2e1218", 9)
    fondo += p_(f"M 1180 {hz - 380} L 960 {hz - 250} L 890 {hz - 110} L 760 {hz - 40} L 700 {hz + 80} H 1180 Z", "#2e1218", 9)
    medio = lava(hz + 60, 3)
    for x, lado in ((-20, 1), (1044, -1)):
        medio += p_(f"M {x - lado * 160} {hz - 100} L {x + lado * 80} {hz - 20} L {x + lado * 170} {hz + 200} L {x + lado * 110} {hz + 420} "
                    f"L {x + lado * 200} 1700 H {x - lado * 160} Z", "#1c0a10", 10)
        medio += p_(f"M {x + lado * 80} {hz - 20} L {x + lado * 170} {hz + 200} L {x + lado * 110} {hz + 420}", borde=8, color="#ff7a1f", op=0.8)
    return esc.Capas(fondo, medio, "")


def cornisa(x0, x1, y, color="#24101a", hondo=1750, pico=True):
    """Lengua de roca sobre la lava, con el filo iluminado."""
    d = f"M {x0} {y + 10} L {(x0 + x1) / 2} {y - 6} L {x1} {y} L {x1 - 34} {y + 66} L {x1 - 120} {y + 130} L {x1 - 140} {hondo} H {x0} Z"
    out = p_(d, color, 10) + p_(f"M {x0} {y + 10} L {(x0 + x1) / 2} {y - 6} L {x1} {y}", borde=9, color="#ff8a3a")
    rnd = random.Random(int(x1 + y))
    for i in range(7):
        x, yy = rnd.uniform(max(x0, -40) + 30, x1 - 170), y + 50 + i * 60
        out += p_(f"M {f(x)} {f(yy)} l 56 -22 l 30 40 l 62 -4", borde=7, color="#4a2028")
    return out


def rayos_morados(semilla, puntos, t=0.2):
    out = ""
    for i, (x0, y0, x1, y1) in enumerate(puntos):
        out += rayo(semilla + i, x0, y0, x1, y1, t + i * 0.23, "#f4e0ff", "#a24cff", 7, repite=1.0 + 0.17 * i)
    return out


def ala(lado, color="#5b2a92"):
    """Ala membranosa con la raíz en (0,0); `lado` -1 izquierda, 1 derecha."""
    d = ("M 0 0 C 50 -120 150 -250 330 -330 C 320 -270 332 -240 372 -204 C 420 -150 430 -90 424 -20 "
         "C 380 -66 340 -74 300 -40 C 298 6 290 50 262 96 C 236 40 196 30 150 54 C 140 90 120 116 86 140 C 82 80 50 46 0 40 Z")
    huesos = "M 0 10 C 60 -110 160 -230 330 -330 M 90 -130 C 200 -170 300 -150 424 -20 M 90 -110 C 170 -90 240 -20 262 96 M 60 -60 C 90 -20 100 70 86 140"
    return (f'<g transform="scale({lado} 1)">' + p_(d, color, 12) + p_(huesos, borde=20) + p_(huesos, borde=10, color="#a566e0") + "</g>")


def alas(x, y, s, dur, t=0.0, abre=0.5, aletea=1.4):
    """Las dos alas, que se despliegan en `t` y luego aletean despacio."""
    out = ""
    for lado in (-1, 1):
        despliega = transforma("rotate", [t, t + abre], [str(lado * 62), "0"], dur, LLEGA)
        crece = transforma("scale", [t, t + abre], ["0.2 0.5", "1 1"], dur, LLEGA)
        vaiven = ciclo("rotate", ["0", str(lado * 7), "0"], aletea)
        out += f'<g transform="translate({f(x + lado * 40 * s)} {f(y)}) scale({f(s)})"><g>{despliega}<g>{crece}<g>{vaiven}{ala(lado)}</g></g></g></g>'
    return aparece(out, t, 0.1) if t else out


def lomo(actor_p, pose, vista, enc):
    """Punto de la espalda, a la altura de los omóplatos, en el lienzo."""
    e = rig.Esqueleto(actor_p, pose, vista)
    return enc.punto(e.xy(e._torso((0, 150, -30))))


def punto(p, pose, vista, enc, marca):
    return enc.punto(rig.Esqueleto(p, pose, vista).marca(marca))


def caida(svg_local, x0, y0, x1, y1, g0, g1, t0, t1, dur, s0=1.0, s1=0.6, curva="0.45 0 0.9 0.7"):
    """Una figura (centrada en el origen) que cae girando y se aleja."""
    mueve = transforma("translate", [t0, t1], [f"{x0} {y0}", f"{x1} {y1}"], dur, curva)
    gira = transforma("rotate", [t0, t1], [str(g0), str(g1)], dur, SUAVE)
    achica = transforma("scale", [t0, t1], [str(s0), str(s1)], dur, curva)
    return f'<g transform="translate({x0} {y0})">{mueve}<g>{gira}<g>{achica}{svg_local}</g></g></g>'


CAE = POSES["de_pie"].con(brazo_a=((120, 10), (150, 20)), brazo_b=((100, -20), (70, 10)), mano_a="abierta", mano_b="abierta",
                          pierna_a=((26, 40), (14, -50)), pierna_b=((20, -20), (30, -70)), cabeza_ladeo=14)


def cayendo(p, s, uid, color="#0c0a18", filo="", gr=0):
    """Silueta de quien cae, centrada en su cintura; con `filo`, un halo para que se lea."""
    cuerpo = silueta(figura(p, CAE, 0, 320 * s, s, uid, gr, "sorpresa", respira=False), uid, color)
    halo = atm.brillo(uid + "h", 0, -60 * s, 330 * s, 420 * s, filo, 0.75) if filo else ""
    return halo + cuerpo


DECIDIDO = POSES["decidido"]
CRUZA = POSES["brazos_cruzados"]


# ================================================================ planos

def S001():
    """Gancho: desde el borde, Heihachi ha soltado al niño, que cae girando hacia el mar."""
    uid, dur = "S001", DUR["S001"]
    fondo = tormenta(uid, 900, ((800, 0.1, 31), (560, 1.7, 7)))
    medio = mar(960, 2)
    extiende = DECIDIDO.con(brazo_b=((86, 30), (92, 40)), mano_b="abierta", torso=8, cabeza_giro=14, cabeza_baja=18)
    baja = extiende.con(brazo_b=((14, 10), (10, 20)), mano_b="puno", cabeza_baja=22)
    he = Actor(HEIHACHI, extiende, Vista(giro=36), "cruel", (0.5, 0.6), borde="#bcd2ff", luz=1,
               claves=[(1.3, {}), (2.2, {"pose": baja})])
    roca_ = farallon(440, 780, -1, "#322e46")
    nino = cayendo(NINO, 0.66, uid + "n", "#0a0814", "#dbe8ff", 20)
    cae = caida(nino, 660, 640, 750, 1040, -18, 150, 0.0, 3.3, dur, 1.12, 0.45, "0.3 0.2 0.8 0.7")
    cae = se_va(cae, 3.3, 0.2) + espuma(762, 1050, 3.3, 0.8)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=roca_, actores=[(he, Encuadre(270, 788, 0.82))],
                 delante=cae, atmosfera=lluvia(5, 0.38) + destello(0.12, op=0.75) + destello(1.72, op=0.45),
                 vineta=0.58, foco=(560, 720), t_foto=1.5)


def S002():
    """Contrapicado: Heihachi, brazos cruzados, delante de la torre de su empresa."""
    uid, dur = "S002", DUR["S002"]
    he = Actor(HEIHACHI, CRUZA.con(cabeza_baja=-4), Vista(giro=14, picado=-13), "desprecio", borde="#ff6a6a", luz=1,
               claves=[(0.5, {}), (1.2, {"expresion": "cruel", "pose": CRUZA.con(cabeza_baja=4)})])
    enc = Encuadre(322, 1700, 1.34)
    return Plano(uid, dur, torre(uid), actores=[(he, enc, entra(dur, -150, 60))],
                 atmosfera=atm.polvo(6, 24, "#c8d0ff", 200, 1300, 0.6) + atm.niebla(uid, 4, 1330, "#8a6ab8", 0.3, 5),
                 rotulos=[rotulo("HEIHACHI\nMISHIMA", 345, 84, t=0.35)], vineta=0.55, foco=(520, 640), t_foto=2.4)


def S003():
    """General en el dojo: un golpe de Heihachi y tres rivales salen volando."""
    uid, dur = "S003", DUR["S003"]
    guardia = DECIDIDO.con(brazo_a=((30, 20), (30, 100)), brazo_b=((30, -10), (20, 70)), pierna_a=((22, 0), (10, 0)),
                           pierna_b=((22, 0), (10, 0)))
    golpe = guardia.con(brazo_b=((88, 40), (92, 46)), brazo_a=((40, -10), (20, 110)), ladeo=8, torso=8)
    he = Actor(HEIHACHI, guardia, Vista(giro=6), "cruel", borde="#ffd08a", luz=1, respira=False,
               claves=[(0.25, {}), (0.55, {"pose": golpe}), (1.7, {}), (2.3, {"pose": guardia})])
    enc = Encuadre(470, 1200, 0.9)
    vuelan = ""
    for i, (x0, y0, x1, y1, g1, s) in enumerate(((700, 860, 800, 560, 115, 0.56), (240, 920, 205, 620, -100, 0.52),
                                                 (740, 1090, 830, 1040, 92, 0.56))):
        sil = cayendo(HEIHACHI.con(pelo=("corto", "#111111"), accesorios=()), s, uid + f"r{i}", "#1a0e18")
        vuelan += caida(sil, x0, y0, x1, y1, 0, g1, 0.5 + 0.08 * i, 1.5 + 0.2 * i, dur, 1, 0.9, "0.16 1 0.3 1")
    impacto = en(p_("M 0 -130 L 30 -40 L 120 -70 L 56 6 L 130 56 L 34 46 L 20 140 L -24 50 L -110 90 L -50 8 L -128 -40 L -34 -36 Z",
                    "#fff3b0", 9), 752, 790)
    impacto = se_va(aparece(impacto, 0.5, 0.06), 0.85, 0.25)
    sombra = '<ellipse cx="470" cy="1205" rx="210" ry="30" fill="#1a0e08" opacity="0.45"/>'
    return Plano(uid, dur, dojo(uid), detras=sombra + vuelan, actores=[(he, enc)], delante=impacto,
                 atmosfera=destello(0.5, "#fff1c0", 0.7, 0.3), vineta=0.55, foco=(512, 760), t_foto=1.0)


def S004():
    """Medio a dos: el pequeño Kazuya en primer término; detrás, al borde, se cierne su padre."""
    uid, dur = "S004", DUR["S004"]
    fondo = tormenta(uid, 940, ((880, 0.9, 41),))
    # la meseta del acantilado: suelo de verdad bajo los pies, y el mar al otro lado del filo
    medio = mar(930, 6)
    medio += p_("M -140 1085 L 500 1068 L 890 1082 L 955 1108 L 905 1180 L 940 1290 L 870 1420 L 900 1700 H -140 Z", "#3a3450", 10)
    medio += p_("M -140 1085 L 500 1068 L 890 1082 L 955 1108 L 870 1126 L 500 1114 L -140 1134 Z", "#3c5a4a", 7)
    for x, y in ((120, 1220), (520, 1330), (760, 1200), (320, 1440)):
        medio += p_(f"M {x} {y} l 70 -24 l 34 36 l 74 -6", borde=7, color="#1f1b30")
    mira = DECIDIDO.con(torso=14, cabeza_baja=16, cabeza_giro=16)
    he = Actor(HEIHACHI, CRUZA, Vista(giro=20, picado=-12), "desprecio", (0.5, 0.6), borde="#bcd2ff", luz=1,
               claves=[(1.2, {}), (2.0, {"pose": mira, "expresion": "cruel"})])
    pie = POSES["de_pie"].con(brazo_a=((18, 20), (-20, 60)), brazo_b=((18, 20), (-20, 60)), cabeza_baja=2)
    ni = Actor(NINO, pie, Vista(giro=-8), "tristeza", borde="#bcd2ff", luz=1, claves=[
        (0.5, {}), (1.0, {"expresion": "miedo", "pose": pie.con(cabeza_giro=-30, cabeza_baja=-8)}),
        (2.4, {}), (2.9, {"pose": pie.con(cabeza_giro=0)})])
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(he, Encuadre(330, 1250, 1.12), entra(dur, -90, 0)), (ni, Encuadre(668, 1420, 0.9), entra(dur, 0, 90))],
                 atmosfera=lluvia(15, 0.34) + destello(0.92, op=0.5),
                 rotulos=[rotulo("KAZUYA\n5 AÑOS", 350, 82, t=0.5, x=700)], vineta=0.6, foco=(600, 800), t_foto=2.0)


def S005():
    """Picado sobre el hombro: Heihachi mira al fondo del barranco, donde el niño se pierde."""
    uid, dur = "S005", DUR["S005"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#1d3a5a") + mar(250, 11, "#1d4468", capas=6, paso=110)
    fondo += atm.brillo(uid + "ab", 560, 760, 420, 520, "#02050e", 0.8)
    paredes = ""
    rnd = random.Random(2)
    for lado, x in ((1, -140), (-1, 1164)):
        pts = [(x, -100), (x + lado * 340, -100)]
        for i, (y, dx) in enumerate(((180, 300), (330, 360), (520, 270), (700, 330), (880, 250), (1100, 340), (1300, 280))):
            pts.append((x + lado * (dx + rnd.uniform(-20, 20)), y))
        pts += [(x + lado * 330, 1700), (x, 1700)]
        paredes += p_(poli(pts), "#2a2740", 10)
        for y in (260, 450, 640, 830, 1010):
            paredes += p_(f"M {x + lado * 250} {y} l {-lado * 90} -40 l {-lado * 50} 34", borde=8, color="#141226")
            paredes += p_(f"M {x + lado * 260} {y + 14} l {-lado * 40} 74", borde=7, color="#474468")
    olas = "".join(f'<ellipse cx="560" cy="780" rx="40" ry="18" fill="none" stroke="#dbeefa" stroke-width="7" opacity="0">'
                   f'<animate attributeName="rx" begin="{2.6 + k * .3}s" dur="1.4s" values="20;190"/>'
                   f'<animate attributeName="ry" begin="{2.6 + k * .3}s" dur="1.4s" values="10;80"/>'
                   f'<animate attributeName="opacity" begin="{2.6 + k * .3}s" dur="1.4s" values="1;0"/></ellipse>' for k in range(3))
    nino = cayendo(NINO, 0.8, uid + "n", "#0a0814", "#eef4ff")
    cae = caida(nino, 560, 520, 575, 800, 0, 210, 0.0, 2.7, dur, 1.0, 0.3, "0.2 0.5 0.5 1")
    cae = olas + se_va(cae, 2.7, 0.25) + espuma(560, 785, 2.7, 0.45)
    espalda = POSES["de_pie"].con(torso=14, cabeza_baja=20, cabeza_giro=16)
    he = Actor(HEIHACHI, espalda, Vista(giro=166, picado=14), "cruel", borde="#bcd2ff", luz=1, claves=[
        (1.5, {}), (2.4, {"pose": espalda.con(cabeza_giro=48, cabeza_baja=10)})])
    roca_ = p_("M -140 1190 L 130 1120 L 330 1170 L 470 1290 L 520 1700 H -140 Z", "#17142a", 11)
    return Plano(uid, dur, esc.Capas(fondo, paredes, ""), detras=cae + roca_, actores=[(he, Encuadre(214, 1700, 1.3))],
                 atmosfera=lluvia(25, 0.3), vineta=0.66, foco=(560, 760), t_foto=1.5)


def S006():
    """Primerísimo: el niño sobrevive, vendado y con el mar detrás; la mirada pasa del dolor al odio."""
    uid, dur = "S006", DUR["S006"]
    fondo = tormenta(uid, 760, ((860, 2.3, 51),))
    medio = mar(800, 14, capas=4)
    base = POSES["de_pie"].con(cabeza_baja=14)
    ni = Actor(NINO_HERIDO, base, Vista(giro=10), "dolor", borde="#bcd2ff", luz=1, parpadeos=(0.6,), claves=[
        (0.3, {}), (1.0, {"expresion": "tristeza", "pose": base.con(cabeza_baja=18, cabeza_ladeo=-8)}),
        (1.8, {}), (2.5, {"expresion": "furia", "pose": base.con(cabeza_baja=6)})])
    enc = encuadrar("primerisimo", ni.esqueleto(), x=500, ajuste=0.64, dy=330)
    ira = aparece(atm.brillo(uid + "od", 505, 720, 620, 560, "#e81c2a", 0.6), 2.2, 0.7)
    acerca = transforma("translate", [0, 0.45, 2.2, 2.7], ["0 110", "0 14", "0 0", "0 -16"], dur, SUAVE)
    rocas = (p_("M -140 1180 L 60 1040 L 220 1110 L 300 1240 L 250 1700 H -140 Z", "#201c32", 10)
             + p_("M 1180 1110 L 960 1030 L 830 1140 L 790 1260 L 850 1700 H 1180 Z", "#201c32", 10))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=ira + rocas, actores=[(ni, enc)], mover=acerca,
                 atmosfera=lluvia(35, 0.36) + destello(2.3, "#ff8a8a", 0.4, 0.5), vineta=0.66, foco=(505, 700), t_foto=3.0)


def S007():
    """Medio a dos: el Kazuya adulto ante una sombra enorme con cuernos que le ofrece la mano."""
    uid, dur = "S007", DUR["S007"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#0d0618") + atm.brillo(uid + "so", 700, 560, 520, 640, "#7a2ac0", 0.75)
             + atm.humo(uid, 620, 1200, "#3a1260", 7, 800, 4.2, 3.0) + atm.humo(uid, 900, 1200, "#3a1260", 7, 800, 5.1, 3.0))
    suelo = r(esc.X0, 1190, esc.X1 - esc.X0, H, "#160b24", 8)
    ofrece = POSES["de_pie"].con(brazo_a=((20, 40), (-10, 70)), brazo_b=((24, 10), (30, 20)), mano_a="abierta", cabeza_baja=14)
    estira = ofrece.con(brazo_a=((56, 40), (74, 60)))
    ente = Encuadre(720, 1420, 1.34)
    sombra = silueta(figura(DIABLO, estira, 0, 0, 1, uid + "e", -26, "cruel", respira=False), uid + "e", "#1e0a38")
    ojos = ""
    cab = rig.Esqueleto(DIABLO, estira, Vista(giro=-26)).marca("cabeza")
    ex, ey = ente.punto(cab)
    for dx in (-58, 16):
        ojos += (atm.brillo(uid + f"oj{dx + 60}", ex + dx, ey, 66, 44, "#ff2030", 0.95)
                 + p_(f"M {ex + dx - 34} {ey - 14} L {ex + dx + 32} {ey + 2} Q {ex + dx} {ey + 22} {ex + dx - 34} {ey - 14} Z", "#ff3a3a", 0))
    bx, by = lomo(DIABLO, estira, Vista(giro=-26), ente)
    ente_svg = (silueta(alas(bx, by, 0.9, dur), uid + "al", "#2a1050") + en(sombra, 720, 1420, 1.34) + ojos)
    ente_svg = f'<g>{ciclo("translate", ["0 0", "0 -18", "0 0"], 2.0)}{ente_svg}</g>'
    ente_svg = aparece(anim("translate", [0, 0.8], ["160 40", "0 0"], dur, ente_svg), 0.0, 0.5)
    base = DECIDIDO.con(cabeza_giro=18, cabeza_baja=6)
    toma = base.con(brazo_b=((50, 60), (60, 76)), mano_b="abierta", cabeza_baja=10, torso=6)
    ka = Actor(KAZUYA, base, Vista(giro=34), "determinacion", (0.5, 0), borde="#c98bff", luz=1, claves=[
        (0.6, {}), (1.4, {"pose": toma, "expresion": "furia"})])
    chispa = aparece(atm.brillo(uid + "ch", 500, 900, 170, 170, LILA, 0.95)
                     + rayos_morados(61, ((500, 900, 390, 760), (500, 900, 610, 1040)), 1.4), 1.3, 0.2)
    return Plano(uid, dur, esc.Capas(fondo, suelo, ""), detras=ente_svg, actores=[(ka, Encuadre(276, 1410, 1.1), entra(dur, -130, 0))],
                 delante=chispa, atmosfera=atm.niebla(uid, 9, 1260, "#8a3fd0", 0.4, 5) + atm.polvo(8, 30, LILA, 250, 1250, 0.8),
                 vineta=0.62, foco=(520, 720), t_foto=2.0)


def S008():
    """Primer plano: el Gen despierta; ojo rojo, cuernos, alas y rayos morados."""
    uid, dur = "S008", DUR["S008"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#10041e") + atm.brillo(uid + "g", 512, 640, 660, 760, "#9a2ae0", 0.8))
    fondo += "".join(p_(f"M 512 640 L {f(512 + 1200 * math.cos(a - .07))} {f(640 + 1200 * math.sin(a - .07))} "
                        f"L {f(512 + 1200 * math.cos(a + .07))} {f(640 + 1200 * math.sin(a + .07))} Z", "#b45cff", op=0.13)
                     for a in (k * math.pi / 7 for k in range(14)))
    fondo += rayos_morados(71, ((110, 100, 230, 760), (930, 90, 800, 800), (80, 900, 300, 1300), (950, 840, 760, 1300)), 0.3)
    base = POSES["de_pie"].con(cabeza_baja=18)
    alza = DECIDIDO.con(cabeza_baja=4, brazo_a=((30, 10), (20, 40)), brazo_b=((30, 10), (20, 40)))
    antes = Actor(KAZUYA, base, Vista(giro=-8), "determinacion", borde=LILA, luz=1, parpadeos=(), claves=[(0.3, {}), (0.7, {"expresion": "dolor"})])
    despues = Actor(DIABLO, base, Vista(giro=-8), "dolor", borde=LILA, luz=1, parpadeos=(), claves=[
        (0.8, {}), (1.4, {"pose": alza, "expresion": "cruel"})])
    enc = encuadrar("primer", rig.Esqueleto(KAZUYA, alza, Vista(giro=-8)), x=512, ajuste=0.66, dy=290)
    a = f'<g>{suelto(uid + "a", antes, enc, dur)}<set attributeName="opacity" to="0" begin="0.75s" fill="freeze"/></g>'
    b = f'<g opacity="0"><set attributeName="opacity" to="1" begin="0.75s" fill="freeze"/>{suelto(uid + "d", despues, enc, dur)}</g>'
    bx, by = lomo(DIABLO, alza, Vista(giro=-8), enc)
    tiembla = transforma("translate", [0, 0.55, 0.65, 0.75, 0.85, 0.95], ["0 0", "0 0", "10 -6", "-9 5", "6 3", "0 0"], dur)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=alas(bx, by - 290, 1.5, dur, 0.8, 0.55),
                 actores=[(a + b, None)], mover=tiembla,
                 atmosfera=destello(0.72, "#e8c0ff", 0.85, 0.5) + atm.polvo(9, 36, LILA, 250, 1300, 0.9),
                 vineta=0.6, foco=(512, 700), t_foto=2.0)


def S009():
    """General: Heihachi en la tarima abre el torneo bajo la pancarta y los focos."""
    uid, dur = "S009", DUR["S009"]
    escena = arena(uid, 900)
    tela = p_("M 90 228 Q 512 262 934 228 L 934 488 Q 512 524 90 488 Z", "#a81c26", 11)
    tela += p_("M 112 252 Q 512 286 912 252 L 912 464 Q 512 500 112 464 Z", borde=8, color=ORO)
    for texto, y, tam in (("EL REY DEL PUÑO", 358, 68), ("DE HIERRO", 450, 80)):
        ancho = 690 if y == 358 else 500
        tela += (f'<text x="512" y="{y}" text-anchor="middle" font-family="\'Arial Black\', sans-serif" font-weight="900" '
                 f'font-size="{tam}" textLength="{ancho}" lengthAdjust="spacingAndGlyphs" fill="#fff3c8" stroke="{TINTA}" '
                 f'stroke-width="11" paint-order="stroke">{texto}</text>')
    cuerdas = p_("M 130 236 L 60 40 M 894 236 L 964 40", borde=8, color="#c9b48a")
    pancarta = anim("translate", [0, 0.6], ["0 -420", "0 0"], dur, cuerdas + tela)
    tarima = (p_("M 270 1040 H 754 L 800 1200 H 224 Z", "#3a2440", 11) + r(250, 1010, 524, 46, ORO, 10, 14)
              + '<circle cx="512" cy="1126" r="50" fill="#d8a23a" stroke="#0f0e26" stroke-width="9"/>')
    quieto = POSES["de_pie"].con(brazo_a=((20, 0), (14, 8)), brazo_b=((20, 0), (14, 8)))
    abre = POSES["de_pie"].con(brazo_a=((100, 10), (142, 20)), brazo_b=((100, 10), (142, 20)), mano_a="abierta", mano_b="abierta",
                               cabeza_baja=-4)
    he = Actor(HEIHACHI, quieto, Vista(giro=0, picado=-6), "desprecio", borde="#ffe0a0", luz=1, claves=[
        (0.5, {}), (1.1, {"pose": abre, "expresion": "cruel"}), (2.6, {"pose": abre}),
        (3.2, {"pose": abre.con(cabeza_giro=16)})])
    confeti = "".join(f'<rect x="{f(random.Random(i).uniform(70, 950))}" y="-40" width="16" height="28" rx="3" '
                      f'fill="{(ORO, ROJO, "#4aa8ff", "#ffffff")[i % 4]}"><animateTransform attributeName="transform" '
                      f'type="translate" begin="{f(1.1 + (i % 9) * .13)}s" dur="{f(2 + (i % 5) * .3)}s" values="0 0;{(i % 7 - 3) * 30} 1500" '
                      f'fill="freeze"/></rect>' for i in range(30))
    return Plano(uid, dur, escena, detras=tarima, actores=[(he, Encuadre(512, 1016, 0.72))], delante=confeti + pancarta,
                 atmosfera=destello(1.1, "#fff1c0", 0.5, 0.4), vineta=0.55, foco=(512, 700), t_foto=2.4)


def S010():
    """Detalle: el premio; un puño de hierro dorado rodeado de maletines y monedas."""
    uid, dur = "S010", DUR["S010"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#1c0d28") + atm.brillo(uid + "p", 512, 620, 640, 640, "#ffb52e", 0.7)
    rayos_ = "".join(p_(f"M 0 0 L {f(1100 * math.cos(a - .08))} {f(1100 * math.sin(a - .08))} L {f(1100 * math.cos(a + .08))} "
                        f"{f(1100 * math.sin(a + .08))} Z", "#ffd96a", op=0.16) for a in (k * math.pi / 8 for k in range(16)))
    rayos_ = (f'<g transform="translate(512 620)"><g><animateTransform attributeName="transform" type="rotate" dur="14s" '
              f'repeatCount="indefinite" values="0;360"/>{rayos_}</g></g>')
    foco_ = (foco(uid, 130, 170, 440, 1100, 170, op=0.16, per=2.8) + foco(uid, 894, 170, 590, 1100, 170, op=0.16, per=3.3))
    mesa = p_("M -140 1080 H 1180 V 1700 H -140 Z", "#5a1a2a", 10) + p_("M -140 1080 H 1180", borde=20, color=ORO)
    ORO2, SOMBRA = "#f7c83a", "#c48f1c"
    puno = (p_("M 436 830 L 420 700 L 604 700 L 588 830 Z", ORO2, 11)                                  # muñeca
            + r(330, 440, 366, 280, ORO2, 12, 76)                                                     # palma
            + "".join(r(330 + i * 92, 372, 90, 200, ORO2, 11, 42) for i in range(4))                  # nudillos
            + p_("M 340 610 Q 330 520 420 530 L 640 548 Q 700 580 650 640 L 470 662 Q 380 690 340 610 Z", ORO2, 11)  # pulgar
            + p_("M 650 640 Q 690 600 696 540 L 696 660 Q 690 716 620 720 L 470 720 L 470 662 Z", SOMBRA, 0)
            + p_("M 352 420 Q 356 394 386 392 M 444 420 Q 448 394 478 392 M 356 470 V 520", borde=14, color="#fff3b8")
            + r(404, 830, 216, 60, SOMBRA, 11, 16) + p_("M 380 890 H 644 L 690 1010 H 334 Z", "#4a3050", 11)
            + r(300, 1010, 424, 80, "#2e1e38", 11, 14) + r(400, 930, 224, 50, ORO2, 8, 8))
    entra_ = anim("translate", [0, 0.6], ["0 520", "0 0"], dur, anim("scale", [0, 0.6], ["1", "1"], dur, puno))

    def maletin(x, y, s, t):
        m = (r(-150, -40, 300, 190, "#4a2e1e", 11, 20) + p_("M -130 -40 L -150 -170 H 150 L 130 -40 Z", "#6a4430", 11))
        for i in range(3):
            for k in range(2):
                m += (r(-128 + i * 88, -34 + k * 52, 78, 42, "#8ccf78", 6, 6)
                      + f'<circle cx="{-89 + i * 88}" cy="{-13 + k * 52}" r="13" fill="#4a8a4a"/>')
        return anim("translate", [t, t + 0.5], [f"{-520 if x < 512 else 520} 0", "0 0"], dur, en(m, x, y, s))

    monedas = ""
    rnd = random.Random(10)
    for i in range(26):
        x, y = rnd.choice((rnd.uniform(90, 360), rnd.uniform(660, 940))), rnd.uniform(1110, 1240)
        t = 0.3 + rnd.uniform(0, 1.1)
        moneda = (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="36" ry="17" fill="{ORO2}" stroke="{TINTA}" stroke-width="7"/>'
                  f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="18" ry="7" fill="none" stroke="{SOMBRA}" stroke-width="5"/>')
        monedas += aparece(anim("translate", [t, t + 0.45], ["0 -900", "0 0"], dur, moneda, ARRANCA), t, 0.05)
    chisp = "M 0 -60 L 10 -10 L 60 0 L 10 10 L 0 60 L -10 10 L -60 0 L -10 -10 Z"
    brillos = "".join(f'<g transform="translate({x} {y})"><g>{ciclo("scale", ["0.2", "1", "0.2"], p, d)}{p_(chisp, "#ffffff", 4)}</g></g>'
                      for x, y, p, d in ((350, 390, 1.1, 0), (700, 520, 1.4, .5), (520, 760, 0.9, .3)))
    return Plano(uid, dur, esc.Capas(fondo, rayos_ + mesa, ""),
                 actores=[(maletin(215, 930, 0.82, 0.25) + maletin(812, 960, 0.76, 0.45) + entra_ + monedas + aparece(brillos, 0.6, 0.2), None)],
                 delante=foco_, atmosfera=atm.polvo(10, 34, "#ffe9a0", 250, 1300, 0.9) + destello(0.55, "#fff1c0", 0.6, 0.4),
                 vineta=0.55, foco=(512, 640), t_foto=2.0)


def S011():
    """Americano: Kazuya tumba rivales uno tras otro y al final señala a su padre en el palco."""
    uid, dur = "S011", DUR["S011"]
    escena = arena(uid, 840)
    guardia = DECIDIDO.con(brazo_a=((30, 30), (20, 120)), brazo_b=((30, 20), (20, 100)), pierna_a=((14, -10), (8, -14)),
                           pierna_b=((16, 20), (8, 4)))
    g1 = guardia.con(brazo_b=((66, 56), (76, 66)), ladeo=10, torso=10)
    g2 = guardia.con(brazo_a=((66, 56), (76, 66)), ladeo=-10, torso=10)
    senala = POSES["senalar"].con(brazo_b=((100, 30), (112, 30)), brazo_a=((16, 0), (10, 10)), mano_a="puno", cabeza_giro=26, cabeza_baja=2)
    ka = Actor(KAZUYA, guardia, Vista(giro=8), "furia", borde="#ffe0a0", luz=1, respira=False, claves=[
        (2.3, {}), (2.9, {"pose": senala, "expresion": "determinacion"})])
    enc = Encuadre(350, 1530, 1.16)
    cortes = [0, 0.45, 0.75, 1.05, 1.35, 1.65, 2.25]
    poses_ = [guardia, g1, guardia, g2, guardia, g1]
    pelea = ""
    for nombre, pose in (("g", guardia), ("i", g1), ("d", g2)):
        visto = ";".join("1" if q is pose else "0" for q in poses_)
        pelea += (f'<g opacity="0"><animate attributeName="opacity" dur="2.25s" calcMode="discrete" '
                  f'keyTimes="{";".join(f"{t / 2.25:.3f}" for t in cortes[:-1])}" values="{visto}"/>'
                  + figura(KAZUYA, pose, enc.x, enc.y, enc.s, uid + nombre, 8, "furia", 1, False) + "</g>")
    pelea = f'<g>{pelea}<set attributeName="opacity" to="0" begin="2.25s" fill="freeze"/></g>'
    final = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="2.25s" fill="freeze"/>'
             f'{suelto(uid + "k", ka, enc, dur)}</g>')
    rival = cayendo(KAZUYA.con(pelo=("corto", "#111111"), accesorios=()), 0.7, uid + "r", "#0d0818", "#ff9a5a")
    vuelan = f'<defs><g id="{uid}rival">{rival}</g></defs>'
    golpes = ""
    for i, (x0, x1, y1, g, t) in enumerate(((650, 1000, 620, 120, 0.45), (260, 20, 600, -115, 1.05), (690, 960, 1010, 100, 1.65))):
        v = caida(f'<use href="#{uid}rival"/>', x0, 900, x1, y1, 0, g, t, t + 0.75, dur, 1, 0.75, LLEGA)
        vuelan += aparece(se_va(v, t + 0.8, 0.3), max(0.01, t - 0.45), 0.2)
        x = 640 if x1 > x0 else 210
        impacto = en(p_("M 0 -100 L 24 -30 L 96 -54 L 44 4 L 104 44 L 26 36 L 16 110 L -20 40 L -90 70 L -40 6 L -100 -30 L -26 -28 Z",
                        "#fff3b0", 8), x, 880)
        golpes += se_va(aparece(impacto, t, 0.05), t + 0.18, 0.2)
    palco = r(700, 760, 260, 40, ORO, 9, 10) + p_("M 716 800 H 944 L 920 880 H 740 Z", "#4a1a2a", 9)
    padre = figura(HEIHACHI, CRUZA, 828, 764, 0.42, uid + "h", -20, "cruel")
    luz_padre = aparece(atm.brillo(uid + "hp", 828, 610, 220, 280, "#fff1c0", 0.85), 2.6, 0.3)
    return Plano(uid, dur, escena, detras=palco + luz_padre + padre + vuelan, actores=[(pelea + final, None)], delante=golpes,
                 atmosfera=destello(0.45, "#fff1c0", 0.4, 0.25) + destello(1.05, "#fff1c0", 0.4, 0.25) + destello(1.65, "#fff1c0", 0.4, 0.25),
                 vineta=0.55, foco=(560, 760), t_foto=3.6)


def S012():
    """Picado: Heihachi cae de rodillas en la arena y Kazuya, con media sonrisa, se le echa encima."""
    uid, dur = "S012", DUR["S012"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#c99a62") + atm.brillo(uid + "l", 512, 800, 560, 620, "#ffe6a8", 0.8)
    fondo += "".join(f'<ellipse cx="512" cy="900" rx="{rx}" ry="{f(rx * .55)}" fill="none" stroke="#8a5a36" stroke-width="14"/>' for rx in (330, 560))
    fondo += r(esc.X0, -200, esc.X1 - esc.X0, 470, "#1a0f2a") + publico(33, 130, "#342250", 14, 0.9) + publico(34, 210, "#2a1a42", 12, 1.0)
    fondo += p_("M -140 290 H 1180", borde=26, color=ORO)
    pie = DECIDIDO.con(brazo_b=((40, 40), (20, 90)), cabeza_baja=16, cabeza_giro=14)
    golpe = pie.con(brazo_b=((50, 70), (40, 84)), torso=18)
    ka = Actor(KAZUYA, golpe, Vista(giro=26, picado=20), "furia", (0.4, 0.5), borde="#ffe0a0", luz=1, respira=False, claves=[
        (1.3, {}), (1.9, {"pose": DECIDIDO.con(cabeza_baja=16, cabeza_giro=16), "expresion": "cruel"})])
    ka.pasos = 2
    enc_k = Encuadre(326, 1150, 1.0)
    lanza = transforma("translate", [0, 0.15, 0.4], ["-70 -20", "-70 -20", "0 0"], dur, ARRANCA)
    kazuya_ = f'<g>{lanza}{suelto(uid + "k", ka, enc_k, dur)}</g>'
    de_pie = POSES["de_pie"].con(brazo_a=((40, 20), (30, 60)), brazo_b=((40, 20), (30, 60)))
    rod = POSES["de_rodillas"].con(brazo_a=((24, 30), (10, 40)), brazo_b=((60, 30), (20, 60)), mano_b="abierta", torso=20,
                                   cabeza_baja=2, cabeza_giro=-22)
    he = Actor(HEIHACHI, de_pie, Vista(giro=-34, picado=20), "sorpresa", (-0.4, -0.6), borde="#ffe0a0", parpadeos=(), claves=[
        (0.4, {}), (0.8, {"pose": rod, "expresion": "dolor"})])
    sombras = ('<ellipse cx="330" cy="1150" rx="190" ry="44" fill="#5a3418" opacity="0.5"/>'
               '<ellipse cx="740" cy="1200" rx="200" ry="44" fill="#5a3418" opacity="0.5"/>')
    polvo_ = aparece(atm.niebla(uid, 12, 1200, "#f4dcb0", 0.8, 4, 120), 0.7, 0.3)
    impacto = en(p_("M 0 -110 L 26 -34 L 104 -60 L 48 4 L 112 48 L 28 40 L 18 120 L -22 44 L -96 76 L -44 6 L -110 -34 L -28 -30 Z",
                    "#fff3b0", 9), 600, 720)
    impacto = se_va(aparece(impacto, 0.4, 0.05), 0.65, 0.2)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=sombras,
                 actores=[(he, Encuadre(742, 1205, 0.98)), (kazuya_, None)], delante=impacto + polvo_,
                 atmosfera=destello(0.4, "#ffffff", 0.75, 0.3), vineta=0.6, foco=(512, 800), t_foto=2.2)


def S013():
    """El mismo acantilado, desde el mar y mirando hacia arriba: ahora cae el padre."""
    uid, dur = "S013", DUR["S013"]
    fondo = tormenta(uid, 1080, ((230, 0.15, 81), (880, 1.5, 83)))
    fondo += '<circle cx="330" cy="650" r="150" fill="#e8ecff" opacity="0.9"/>' + atm.brillo(uid + "lu", 330, 650, 340, 340, "#aab8ff", 0.55)
    fondo += nubes(19, 700, 780, "#1b2140", 3, 0.8)
    roca_ = farallon(628, 540, 1, "#262238", 4)
    arriba = silueta(figura(KAZUYA, CRUZA.con(cabeza_baja=24, cabeza_giro=-18), 738, 546, 0.4, uid + "k", -24, "desprecio"),
                     uid + "k", "#07060f")
    ojo = atm.brillo(uid + "oj", 728, 314, 24, 16, "#ff2a30", 0.95)
    medio_mar = mar(1090, 16, capas=3)
    padre = cayendo(HEIHACHI, 0.62, uid + "h", "#09070f", "#dbe8ff", -20)
    cae = caida(padre, 500, 600, 290, 1070, -20, -168, 0.0, 2.3, dur, 1.1, 0.62, "0.3 0.2 0.85 0.7")
    cae = se_va(cae, 2.3, 0.2) + espuma(292, 1090, 2.3, 1.2)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=roca_ + arriba + ojo, actores=[(cae, None)], delante=medio_mar,
                 atmosfera=lluvia(45, 0.34) + destello(0.17, op=0.55),
                 rotulos=[rotulo("EL MISMO\nACANTILADO", 345, 74, t=0.3, x=400)], vineta=0.55, foco=(560, 700), t_foto=1.1)


def S014():
    """Primer plano: Heihachi vuelve empapado; se encienden los focos del segundo torneo y sonríe."""
    uid, dur = "S014", DUR["S014"]
    escena = arena(uid, 1040, luces=False)
    luces = (foco(uid + "i", 110, 230, 380, 1200, 220, "#ffcf70", 0.28, 3.0)
             + foco(uid + "d", 914, 230, 640, 1200, 220, "#ffcf70", 0.28, 3.7))
    luces = aparece(luces + atm.brillo(uid + "b", 512, 620, 620, 640, "#ff8a2a", 0.55), 1.7, 0.15)
    base = POSES["de_pie"].con(cabeza_baja=26)
    he = Actor(HEIHACHI, base, Vista(giro=-8), "dolor", borde="#ffb35a", luz=1, parpadeos=(), claves=[
        (0.4, {}), (1.0, {"expresion": "furia", "pose": base.con(cabeza_baja=6)}),
        (2.4, {}), (3.1, {"expresion": "cruel", "pose": base.con(cabeza_baja=12, cabeza_ladeo=-7)})])
    enc = encuadrar("primer", rig.Esqueleto(HEIHACHI, base.con(cabeza_baja=8), Vista(giro=-8)), x=512, ajuste=0.7, dy=300)
    oscuro_ = se_va(f'<rect width="{W}" height="{H}" fill="#04030c" opacity="0.5"/>', 1.7, 0.2)
    gotas = "".join(f'<path d="M {x} {y} q 12 18 0 28 q -12 -10 0 -28 Z" fill="#cfe8ff" stroke="{TINTA}" stroke-width="3">'
                    f'<animateTransform attributeName="transform" type="translate" dur="{p}s" repeatCount="indefinite" values="0 0;0 190"/>'
                    f'<animate attributeName="opacity" dur="{p}s" repeatCount="indefinite" values="0;1;0"/></path>'
                    for x, y, p in ((330, 620, 1.3), (696, 640, 1.7), (440, 850, 1.1), (590, 870, 1.5)))
    return Plano(uid, dur, escena, detras=luces, actores=[(he, enc, entra(dur, 0, 110))], delante=se_va(gotas, 2.4, 0.5),
                 atmosfera=oscuro_ + destello(1.7, "#fff1c0", 0.6, 0.35), vineta=0.62, foco=(512, 720), t_foto=3.5)


def S015():
    """General en el cráter: desde la cornisa, Heihachi ve caer a Kazuya hacia la lava."""
    uid, dur = "S015", DUR["S015"]
    escena = crater(uid, 840)
    empuja = POSES["empujon"].con(cabeza_baja=14)
    triunfo = CRUZA.con(cabeza_baja=18)
    he = Actor(HEIHACHI, empuja, Vista(giro=44), "cruel", (0.5, 0.6), borde="#ff9a3a", luz=1, respira=False, claves=[
        (0.7, {}), (1.5, {"pose": triunfo})])
    repisa = cornisa(-140, 440, 640)
    ka = cayendo(KAZUYA, 0.62, uid + "k", "#12060c", "#fff0b0", 16)
    cae = caida(ka, 580, 520, 690, 1010, 10, 128, 0.0, 2.4, dur, 1.0, 0.62, "0.35 0.15 0.8 0.7")
    splash = espuma(692, 1030, 2.4, 1.2, "#ffd23f") + aparece(atm.brillo(uid + "sp", 692, 980, 330, 300, "#fff0a0", 0.85), 2.4, 0.15)
    return Plano(uid, dur, escena, detras=repisa, actores=[(he, Encuadre(230, 648, 0.56))],
                 delante=se_va(cae, 2.4, 0.25) + splash,
                 atmosfera=chispas(15, 44) + ascuas(16) + destello(2.4, "#ffcf50", 0.6, 0.5),
                 vineta=0.55, foco=(560, 720), t_foto=1.5)


def S016():
    """Contrapicado: el diablo emerge de la lava con las alas abiertas."""
    uid, dur = "S016", DUR["S016"]
    escena = crater(uid, 960)
    encogido = POSES["de_pie"].con(brazo_a=((10, 20), (-70, 40)), brazo_b=((10, 20), (-70, 40)), mano_a="puno", mano_b="puno",
                                   cabeza_baja=24)
    abierto = DECIDIDO.con(brazo_a=((58, 10), (40, 30)), brazo_b=((58, 10), (40, 30)), cabeza_baja=2,
                           pierna_a=((12, 10), (6, -30)), pierna_b=((8, 0), (4, -8)))
    ka = Actor(DIABLO, encogido, Vista(giro=0, picado=-12), "dolor", borde="#ffb03a", luz=1, respira=False, parpadeos=(), claves=[
        (1.4, {}), (2.1, {"pose": abierto, "expresion": "furia"}), (3.4, {"pose": abierto.con(cabeza_baja=12), "expresion": "cruel"})])
    ka.pasos = 2
    enc = Encuadre(512, 1110, 0.94)
    bx, by = lomo(DIABLO, abierto, Vista(giro=0, picado=-12), enc)
    sube = transforma("translate", [0, 1.9], ["0 620", "0 0"], dur, "0.25 0.5 0.4 1")
    cuerpo = (f'<g>{sube}{alas(bx, by, 1.08, dur, 1.5, 0.6, 1.2)}{suelto(uid + "k", ka, enc, dur)}</g>')
    delante_lava = f'<g>{lava(1120, 8)}</g>'
    salto = espuma(512, 1130, 0.35, 1.9, "#ffd23f")
    aura = aparece(atm.brillo(uid + "au", 512, 640, 500, 620, "#a83cf0", 0.8), 1.4, 0.4)
    return Plano(uid, dur, escena, detras=aura, actores=[(cuerpo, None)],
                 delante=salto + delante_lava + rayos_morados(91, ((110, 260, 300, 780), (920, 240, 730, 800)), 1.7),
                 atmosfera=ascuas(26, 30) + destello(1.55, "#e8c0ff", 0.7, 0.4), vineta=0.52, foco=(512, 640), t_foto=3.1)


def S017():
    """Sobre el hombro: ahora es Heihachi quien está al filo, y retrocede ante su hijo."""
    uid, dur = "S017", DUR["S017"]
    escena = crater(uid, 800)
    repisa = cornisa(-140, 830, 1150)
    firme = POSES["de_pie"].con(brazo_a=((30, 30), (-10, 80)), brazo_b=((30, 30), (-10, 80)), mano_a="abierta", mano_b="abierta", torso=-6)
    teme = firme.con(brazo_a=((60, 40), (110, 60)), brazo_b=((60, 40), (110, 60)), torso=-16, cabeza_baja=4)
    he = Actor(HEIHACHI, firme, Vista(giro=-24), "furia", (-0.4, 0), borde="#ff9a3a", luz=1, claves=[
        (0.7, {}), (1.5, {"pose": teme, "expresion": "miedo"}), (2.6, {"pose": teme}),
        (3.3, {"pose": teme.con(torso=-22), "expresion": "miedo"})])
    he.pasos = 2
    atras = transforma("translate", [0.7, 1.6, 2.6, 3.4], ["0 0", "46 0", "46 0", "80 0"], dur)
    piedras = "".join(aparece(anim("translate", [t, t + 0.9], ["0 0", f"{dx} 420"], dur,
                                   p_(f"M {x} 1150 l 26 -14 l 18 20 l -30 16 Z", "#3a1a22", 6), ARRANCA), t, 0.05)
                      for x, dx, t in ((800, 30, 1.3), (760, 60, 1.6), (816, 10, 3.0)))
    espalda = DECIDIDO.con(cabeza_giro=10, cabeza_baja=10)
    ka = Actor(KAZUYA, espalda, Vista(giro=158), "furia", borde="#ffb03a", luz=1, claves=[
        (1.8, {}), (2.5, {"pose": espalda.con(brazo_b=((64, 30), (150, 30)), mano_b="puno", cabeza_giro=24)})])
    return Plano(uid, dur, escena, detras=repisa + piedras,
                 actores=[(he, Encuadre(668, 1150, 0.82), atras), (ka, Encuadre(274, 1700, 1.4), entra(dur, -130, 0))],
                 atmosfera=chispas(17, 40) + ascuas(18), vineta=0.6, foco=(640, 700), t_foto=2.4)


def S018():
    """Heihachi cae al volcán, visto de lejos; fundido al acantilado, donde Kazuya queda solo ante el recuerdo."""
    uid, dur = "S018", DUR["S018"]
    corte = 1.75
    volcan = crater(uid, 900)
    v = volcan.fondo + volcan.medio + cornisa(-140, 400, 600)
    v += silueta(figura(KAZUYA, CRUZA.con(cabeza_baja=18), 230, 606, 0.4, uid + "k", 40, "neutral"), uid + "k", "#0b0408")
    padre = cayendo(HEIHACHI, 0.44, uid + "h", "#12060c", "#fff0b0", -16)
    v += se_va(caida(padre, 490, 580, 610, 1060, -10, -150, 0.0, 1.45, dur, 1.0, 0.55, "0.35 0.15 0.8 0.7"), 1.45, 0.15)
    v += espuma(612, 1075, 1.45, 0.8, "#ffd23f") + chispas(19, 30)
    # el cierre: el mismo acantilado al amanecer
    a = cielo(uid + "c", [(0, "#1c2452"), (0.5, "#8a5a86"), (0.82, "#f09a6a"), (1, "#ffd69a")], 900)
    a += atm.brillo(uid + "sol", 720, 880, 420, 340, "#ffe2a0", 0.95) + '<circle cx="720" cy="890" r="96" fill="#fff0c4"/>'
    a += nubes(27, 140, 420, "#4a3a6a", 6, 0.7)
    a += mar(905, 22, "#2a4470", "#ffe0c0") + farallon(600, 1070, -1, "#2a2038", 4)
    recuerdo = silueta(figura(NINO, POSES["de_pie"], 500, 1076, 0.42, uid + "n", 150, "neutral"), uid + "n", "#fff2d4", 0.85)
    recuerdo = atm.brillo(uid + "rc", 500, 940, 130, 190, "#fff2c8", 0.8) + recuerdo
    a += aparece(recuerdo, corte + 0.9, 0.6)
    base = POSES["de_pie"].con(cabeza_baja=8)
    ka = Actor(KAZUYA, base, Vista(giro=162), "tristeza", borde="#ffd69a", luz=1, claves=[
        (2.6, {}), (3.5, {"pose": base.con(cabeza_giro=-118, cabeza_baja=2), "expresion": "neutral"})])
    a += suelto(uid + "s", ka, Encuadre(256, 1090, 0.74), dur) + atm.polvo(28, 26, "#ffe9c0", 300, 1250, 0.8)
    cierre = aparece(a, corte, 0.35)
    return Plano(uid, dur, None, actores=[(v + cierre, None)], camara=1,
                 atmosfera=destello(1.45, "#ffcf50", 0.6, 0.45),
                 rotulos=[rotulo("¿PERDÓN?", 330, 100, t=2.5)], vineta=0.55, foco=(512, 760), t_foto=3.7)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 19)}


# ================================================================ hojas de reparto

HOJAS = ("kazuya", "kazuya_nino", "heihachi", "luchadores")


def hoja_personaje(nombre):
    suelo, quieto = 1270, POSES["de_pie"].con(brazo_a=((18, 0), (10, 8)), brazo_b=((18, 0), (10, 8)))
    fondo_ = ""
    if nombre == "kazuya":
        # el hombre y, en pequeño, el que despierta con el Gen
        e = rig.Esqueleto(DIABLO, quieto, Vista(giro=-14))
        bx, by = 790 + e.xy(e._torso((0, 150, -30)))[0] * 0.6, suelo + e.xy(e._torso((0, 150, -30)))[1] * 0.6
        cuerpo = (figura(KAZUYA, DECIDIDO, 376, suelo, 1.14, "hk", 8, "determinacion")
                  + alas(bx, by - 20, 0.6, 30, 0) + figura(DIABLO, quieto, 790, suelo, 0.6, "hd", -14, "cruel"))
        sombra = 320
    elif nombre == "kazuya_nino":
        cuerpo = figura(NINO, quieto, 512, suelo, 1.1, "hn", 10, "neutral")
        sombra = 200
    elif nombre == "heihachi":
        cuerpo = figura(HEIHACHI, DECIDIDO, 512, suelo, 1.16, "hh", 10, "cruel")
        sombra = 290
    else:
        base = KAZUYA.con(pelo=("corto", "#111111"), accesorios=())
        cuerpo = "".join(silueta(figura(base, p, x, suelo, s, f"hl{i}", g, "furia"), f"hl{i}", "#1c1730")
                         for i, (p, x, s, g) in enumerate(((CRUZA, 250, 0.82, 16), (DECIDIDO, 790, 0.82, -16),
                                                           (DECIDIDO.con(brazo_b=((60, 40), (100, 70))), 512, 1.02, 0))))
        sombra = 420
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef0f4"/>'
            f'<ellipse cx="512" cy="1282" rx="{sombra}" ry="34" fill="#cfd3dc"/>{fondo_}{cuerpo}</svg>')


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    todas = not argv or "hojas" in argv
    hojas = [a for a in argv if a in HOJAS] or (list(HOJAS) if todas else [])
    with render.Navegador() as nav:
        for n in planos:
            plano = PLANOS[n]()
            svg = SALIDA / f"{n}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{n}.png", plano.foto())
            print(n, "ok", f"{svg.stat().st_size // 1024} KB", flush=True)
        for n in hojas:
            tmp = SALIDA / f"_{n}.svg"
            tmp.write_text(hoja_personaje(n), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{n}.png", 2.0)
            tmp.unlink()
            print(n, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=6, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
