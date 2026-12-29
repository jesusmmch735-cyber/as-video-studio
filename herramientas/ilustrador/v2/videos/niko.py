"""
«GTA IV: la historia de Niko Bellic»: los 21 planos y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/niko.py              # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/niko.py S003 darko   # solo esos

Salida: data/ilustraciones/gta_iv_la_historia_de_niko_bellic/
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

from v2 import atmosfera as atm, cara, detalle, escenarios, render  # noqa: E402
from v2.atmosfera import brillo, humo, niebla, polvo  # noqa: E402
from v2.base import N, G, TINTA, W, H, f, ciclo, transforma, escribir, oscuro, claro, capsula  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import NIKO, DARKO, ROMAN, Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo, FUENTE  # noqa: E402

RAIZ = Path(AQUI).parents[3]
NOMBRE = "gta_iv_la_historia_de_niko_bellic"
TANDA = RAIZ / "data" / "tandas" / "2026-12-28" / NOMBRE
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads((TANDA / "planos.json").read_text("utf-8"))["planos"]}


# ================================================================ sombreros
# La librería no trae casco, ushanka ni gorra plana: se añaden encima de sus
# accesorios, solo en este proceso.

_accesorios_base = cara._accesorios


def _accesorios(p, psi, o):
    hijos = [_accesorios_base(p, psi, o)]
    s = math.sin(psi)
    ac = p.accesorios
    if "casco" in ac:
        hijos.append(N("path", d="M -122 -34 C -128 -176 128 -176 122 -34 Q 0 -66 -122 -34 Z",
                       fill="#4f5a34", stroke=TINTA, stroke_width=o * 1.2))
        hijos.append(N("path", d="M -114 -54 Q 0 -86 114 -54", fill="none", stroke="#343b22",
                       stroke_width=o * 2.4, stroke_linecap="round"))
    if "ushanka" in ac:
        hijos.append(N("path", d="M -112 -42 C -130 -186 130 -186 112 -42 Z", fill="#5b4636",
                       stroke=TINTA, stroke_width=o * 1.2))
        for l in (-1, 1):
            hijos.append(N("path", d=f"M {l * 96} -66 Q {l * 136} -46 {l * 122} 36 Q {l * 104} 46 {l * 94} 18 Z",
                           fill="#8a7058", stroke=TINTA, stroke_width=o))
        hijos.append(N("path", d=f"M -114 -48 Q {f(40 * s)} -92 114 -48 L 108 -86 Q {f(40 * s)} -128 -108 -86 Z",
                       fill="#a58a6c", stroke=TINTA, stroke_width=o))
    if "gorra_plana" in ac:
        hijos.append(N("path", d="M -112 -52 C -124 -138 80 -168 118 -74 Q 0 -96 -112 -52 Z",
                       fill="#2f7a45", stroke=TINTA, stroke_width=o * 1.2))
        hijos.append(N("path", d=f"M {f(-60 + 60 * s)} -72 Q {f(10 + 110 * s)} -100 {f(78 + 50 * s)} -70 "
                                 f"Q {f(10 + 80 * s)} -62 {f(-60 + 60 * s)} -72 Z", fill="#215a32",
                       stroke=TINTA, stroke_width=o))
    return G(*hijos)


cara._accesorios = _accesorios


# ================================================================== reparto

FLORIAN = Personaje(
    "florian", piel="#f2c8a8", pelo=("raya", "#c99a4e"), ojos="#3f6f9e", superior="traje",
    color="#2f5d8c", interior="#f7f5ee", corbata="#e0a532", pantalon="#284a70",
    zapatos="#4a2a1a", mandibula="fina", corpulencia=0.98)

_UNIFORME = dict(superior="militar", color="#5c6640", interior="#8a8f66", pantalon="#4b5234",
                 zapatos="#2a2418")
NIKO_G = NIKO.con(**_UNIFORME)
FLORIAN_G = FLORIAN.con(**_UNIFORME)
DARKO_G = DARKO.con(pelo=("puntas", "#8b8069"), accesorios=(), barba="", **_UNIFORME)

SOLDADO = Personaje("soldado", piel="#dfae8c", pelo=("rapado", "#2e2219"), accesorios=("casco",),
                    mandibula="cuadrada", **_UNIFORME)
SOLDADOS = [SOLDADO, SOLDADO.con(piel="#efc4a4", mandibula="fina", barba="sombra"),
            SOLDADO.con(piel="#c99372", mandibula="redonda", corpulencia=1.1),
            SOLDADO.con(piel="#eab896", barba="completa")]

RUSO = Personaje("ruso", piel="#efc0a0", pelo=("rapado", "#6b5642"), superior="abrigo",
                 color="#4a3a30", interior="#b8323a", pantalon="#26232b", mandibula="redonda",
                 corpulencia=1.24, barba="completa", accesorios=("ushanka",))
IRLANDES = Personaje("irlandes", piel="#f6ccb0", pelo=("corto", "#c65a20"), ojos="#3f7f4a",
                     superior="camisa", color="#2f6b46", interior="#e8e4da", pantalon="#39352e",
                     mandibula="cuadrada", corpulencia=1.06, barba="perilla",
                     accesorios=("gorra_plana",))
ITALIANO = Personaje("italiano", piel="#d9a47e", pelo=("engominado", "#17110f"), superior="traje",
                     color="#2c2a38", interior="#efe8d6", corbata="#c0282f", pantalon="#23222e",
                     mandibula="cuadrada", corpulencia=1.12, accesorios=("cadena",))
AGENTE = Personaje("agente", piel="#e6b996", pelo=("corto", "#4a3a2c"), superior="traje",
                   color="#20222c", corbata="#15151c", interior="#f4f2ea", pantalon="#1c1e28",
                   zapatos="#0f0f14", corpulencia=1.08, accesorios=("gafas_sol",))
AGENTE_B = AGENTE.con(piel="#a87052", pelo=("rapado", "#17110f"), mandibula="redonda")
CHICA = Personaje("chica", piel="#f4cdb4", pelo=("melena", "#e8bd55"), superior="camiseta",
                  color="#e8486a", pantalon="#f2f0ea", zapatos="#a3223f", mandibula="fina",
                  corpulencia=0.82)
CHICA_B = CHICA.con(piel="#c98f6c", pelo=("melena", "#3a1f16"), color="#23b0a8", pantalon="#3a3f6e",
                    accesorios=("gafas_sol",))

FUSIL = Pose(brazo_a=((10, 34), (-44, 72)), brazo_b=((16, 8), (-18, 82)), mano_a="sujeta",
             mano_b="puno", pierna_a=((10, -10), (8, -16)), pierna_b=((10, 18), (8, 2)),
             torso=6, cabeza_baja=4)
AGACHADO = FUSIL.con(pierna_a=((12, 62), (6, -40)), pierna_b=((12, -6), (6, -84)), torso=24,
                     cabeza_baja=-6)
ABRE = POSES["de_pie"].con(brazo_a=((58, 24), (84, 40)), brazo_b=((58, 24), (84, 40)),
                           mano_a="abierta", mano_b="abierta", torso=-4)
RODILLAS = POSES["de_rodillas"]


# ============================================================ piezas propias

def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return escenarios._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return escenarios._rect(x, y, w, h, fill, borde, rx, extra, op)


def _t(x, y, texto, tam, color="#ffffff", borde=0, ancla="middle"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="{FUENTE}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}>{texto}</text>')


def _lienzo(uid, arriba, abajo):
    return (escenarios._grad(f"{uid}bg", [(0, arriba), (1, abajo)])
            + _r(-160, -160, W + 320, H + 320, f"url(#{uid}bg)"))


def _guerra(uid, hz, semilla=5):
    """El bosque de los Balcanes en sepia."""
    return escenarios.guerra(uid, hz=hz, semilla=semilla, paleta=dict(
        cielo1="#2c2118", cielo2="#8a6a44", cielo3="#d8b77c", lejos="#66503a",
        cerca="#3d2f22", suelo="#2a2018"))


def _entra(t, dx, dy, dur, largo=0.45):
    """Entrada que desplaza y aparece."""
    return (transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, "0.16 1 0.3 1")
            + atm_op(t, largo * 0.5, dur))


def atm_op(t, largo, dur, de=0, a=1):
    k0, k1 = max(0.0, t / dur), min(1.0, (t + largo) / dur)
    return (f'<animate attributeName="opacity" dur="{f(dur)}s" fill="freeze" calcMode="spline" '
            f'keyTimes="0;{k0:.4f};{k1:.4f};1" keySplines="0.45 0 0.55 1;0.16 1 0.3 1;0.45 0 0.55 1" '
            f'values="{de};{de};{a};{a}"/>')


def fogonazo(uid, x, y, r, tiempos, dur, giro=0):
    """Destellos de disparo: se encienden un instante en cada `tiempos`."""
    pts = []
    for i in range(14):
        a = math.radians(giro + i * 360 / 14)
        k = r if i % 2 == 0 else r * 0.38
        pts.append(f"{f(x + k * math.cos(a))} {f(y + k * math.sin(a))}")
    kt, vs = [0.0], ["0"]
    for t in tiempos:
        kt += [t / dur, (t + 0.11) / dur]
        vs += ["1", "0"]
    return (f'<g opacity="0"><animate attributeName="opacity" dur="{f(dur)}s" fill="freeze" calcMode="discrete" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in kt)}" values="{";".join(vs)}"/>'
            + brillo(uid, x, y, r * 2.6, r * 2.2, "#ffd36a", 0.9)
            + _p("M " + " L ".join(pts) + " Z", "#fff2b0", 5, "#ff9a2e") + "</g>")


def fusil(enc, esq, largo=1.0):
    """El fusil apoyado en las dos manos de un actor con la pose FUSIL."""
    a, b = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    s = enc.s * largo
    ang = math.degrees(math.atan2(a[1] - b[1], a[0] - b[0]))
    if math.hypot(a[0] - b[0], a[1] - b[1]) < 30 * s:
        ang = 180
    return (f'<g transform="translate({f(b[0])} {f(b[1])}) rotate({f(ang)}) scale({f(s)})">'
            + _p("M -74 -4 L -20 -20 L -10 8 L -66 34 Z", "#6b4428", 6)
            + _r(-22, -22, 130, 30, "#343847", 6, 6)
            + _r(96, -16, 110, 13, "#22242f", 5, 3)
            + _p("M 40 6 Q 54 54 84 64 L 100 48 Q 74 36 70 4 Z", "#22242f", 6)
            + _r(186, -30, 9, 18, "#22242f", 4) + "</g>")


def cucaracha(x, y, giro, escala, ruta, dur, t=0.0):
    patas = "".join(f"M {px} 0 q {px * 0.3} {s * 22} {px * 0.9} {s * 30} " for px in (-18, 0, 18) for s in (-1, 1))
    cuerpo = (_p(patas, borde=5, color="#1c0d08")
              + f'<ellipse cx="0" cy="0" rx="34" ry="18" fill="#5a2a14" stroke="{TINTA}" stroke-width="5"/>'
              + f'<circle cx="36" cy="0" r="11" fill="#3a1a0c" stroke="{TINTA}" stroke-width="4"/>'
              + _p("M -30 0 L 24 0 M -14 -11 q 14 -4 28 0", borde=3, color="#b06a3a")
              + _p("M 44 -5 q 22 -6 32 -22 M 44 5 q 22 6 32 22", borde=3, color="#1c0d08"))
    n = len(ruta) - 1
    anim = (f'<animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" begin="{f(t)}s" '
            f'fill="freeze" calcMode="spline" keyTimes="{";".join(f(i / n) for i in range(n + 1))}" '
            f'keySplines="{";".join(["0.45 0 0.2 1"] * n)}" values="{";".join(f"{a} {b}" for a, b in ruta)}"/>')
    return (f'<g>{anim}<g transform="translate({x} {y}) rotate({giro}) scale({escala})">'
            f'<g>{ciclo("rotate", [-5, 5, -5], 0.22)}{cuerpo}</g></g></g>')


def papel_deuda(x, y, giro, escala=1.0):
    lineas = "".join(f"M -70 {yy} h {140 - (i % 2) * 40} " for i, yy in enumerate((-62, -38, -14, 58, 80)))
    return (f'<g transform="translate({x} {y}) rotate({giro}) scale({escala})">'
            + _r(-95, -110, 190, 220, "#efe9da", 6, 8) + _p(lineas, borde=7, color="#8b8578")
            + _r(-86, -2, 172, 50, "none", 0, 8)
            + f'<rect x="-86" y="-2" width="172" height="50" rx="8" fill="#efe9da" stroke="#c8252e" stroke-width="7"/>'
            + _t(0, 37, "DEUDA", 38, "#c8252e") + "</g>")


def retrato_foto(uid, p, x, y, w, h, giro, nombre="", expr="neutral", fondo="#c9b48a", gris=False):
    """Fotografía en papel de un personaje, con su misma cabeza."""
    cab = escribir([cara.cabeza(p, 0.12, expr, (0, 0), f"{uid}av", 5, -1)])
    atras = escribir([cara.pelo_detras(p, 0.12)])
    k = w / 300
    alto = h - (64 * k if nombre else 24 * k)
    cid = f"{uid}fc"
    filtro = ""
    if gris:
        filtro = (f'<filter id="{uid}sep" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="'
                  '0.45 0.45 0.1 0 0.04  0.36 0.45 0.1 0 0.02  0.28 0.36 0.1 0 0  0 0 0 1 0"/></filter>')
    dentro = (_r(-w / 2 + 14 * k, -h / 2 + 14 * k, w - 28 * k, alto - 14 * k, fondo)
              + f'<g transform="translate(0 {f(-h / 2 + alto * 0.5)}) scale({f(k * 0.82)})">'
              + _p("M -150 260 Q -140 120 -50 104 L 50 104 Q 140 120 150 260 Z", p.color, 8)
              + _p("M -34 106 L 0 176 L 34 106 Z", p.interior, 6)
              + f"{atras}{cab}</g>")
    nom = _t(0, h / 2 - 18 * k, nombre, 40 * k, TINTA) if nombre else ""
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)})">'
            + _r(-w / 2 + 12, -h / 2 + 16, w, h, "#05040f", op=0.4)
            + _r(-w / 2, -h / 2, w, h, "#f4efe2", 7, 6)
            + f'<defs>{filtro}<clipPath id="{cid}"><rect x="{f(-w / 2 + 14 * k)}" y="{f(-h / 2 + 14 * k)}" '
              f'width="{f(w - 28 * k)}" height="{f(alto - 14 * k)}"/></clipPath></defs>'
            + f'<g{f" filter={chr(34)}url(#{uid}sep){chr(34)}" if gris else ""}><g clip-path="url(#{cid})">{dentro}</g></g>'
            + nom + "</g>")


def chincheta(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="17" fill="#d8343f" stroke="{TINTA}" stroke-width="6"/>'
            f'<circle cx="{x - 5}" cy="{y - 5}" r="5" fill="#ff9a9a"/>')


def deportivo(x, y, escala=1.0):
    """Descapotable rojo de perfil; (x, y) es el suelo bajo su centro."""
    def rueda(cx):
        return (f'<circle cx="{cx}" cy="-62" r="66" fill="#15141f" stroke="{TINTA}" stroke-width="8"/>'
                f'<circle cx="{cx}" cy="-62" r="34" fill="#cfd4e4" stroke="{TINTA}" stroke-width="6"/>'
                f'<g transform="translate({cx} -62)"><g>{ciclo("rotate", [0, 180, 360], 0.7, curvas="0.3 0.3 0.7 0.7")}'
                + _p("M -30 0 H 30 M 0 -30 V 30", borde=8) + "</g></g>")

    cuerpo = ("M -360 -66 C -372 -140 -330 -170 -270 -176 L -90 -188 L 60 -186 L 110 -180 "
              "C 220 -166 330 -150 362 -112 C 378 -88 372 -66 352 -54 L -340 -52 Z")
    return (f'<g transform="translate({x} {y}) scale({escala})">'
            f'<ellipse cx="0" cy="2" rx="390" ry="26" fill="#05040f" opacity="0.4"/>'
            + _p("M 40 -186 L 104 -270 L 130 -268 L 116 -180 Z", "#bfe6ff", 8, op=0.9)
            + _p(cuerpo, "#d8343f", 9) + _p("M -346 -120 C -200 -150 120 -148 362 -108", borde=8, color="#ff8a86")
            + _p("M -90 -186 L -96 -62 M 80 -184 Q 96 -110 76 -62", borde=5)
            + _r(326, -124, 40, 24, "#fff2b0", 5, 8) + _r(-366, -128, 26, 30, "#ffb03a", 5, 6)
            + rueda(-228) + rueda(232) + "</g>")


def mansion(uid, hz):
    out = [_lienzo(uid, "#3a2a78", "#ffb36a"), brillo(uid, 512, hz - 280, 620, 520, "#ffe39a", 0.85)]
    for i in range(12):
        a = -math.pi + math.pi * i / 11
        out.append(_p(f"M 512 {hz - 260} L {f(512 + 1200 * math.cos(a - .06))} {f(hz - 260 + 1200 * math.sin(a - .06))} "
                      f"L {f(512 + 1200 * math.cos(a + .06))} {f(hz - 260 + 1200 * math.sin(a + .06))} Z", "#ffe7a8", op=0.16))
    out.append(_r(150, hz - 300, 724, 300, "#fbf0dc", 8))
    out.append(_p(f"M 300 {hz - 300} L 512 {hz - 450} L 724 {hz - 300} Z", "#fbf0dc", 8))
    out.append(_p(f"M 130 {hz - 300} H 894 L 850 {hz - 350} H 174 Z", "#c65a48", 8))
    for x in range(190, 860, 108):
        out.append(_r(x, hz - 250, 56, 90, "#ffd77a", 6, 26))
        out.append(_r(x + 2, hz - 116, 52, 116, "#7a4a3a", 6, 24))
    for x in (340, 430, 594, 684):
        out.append(_r(x - 13, hz - 300, 26, 300, "#ffffff", 6))
    out.append(_r(-160, hz, W + 320, H - hz + 200, "#3f8a5a", 8))
    for x, giro in ((70, -8), (960, 8)):
        palma = "".join(f'<path d="M 0 0 q {dx * 0.5} {dy - 60} {dx} {dy}" fill="none" stroke="#1f6a48" '
                        'stroke-width="30" stroke-linecap="round"/>'
                        for dx, dy in ((-170, 50), (-130, -50), (-20, -100), (120, -60), (170, 40)))
        out.append(_p(f"M {x} {hz + 60} q {giro * 5} -250 {giro * 4} -480", borde=38, color="#5a3a2a")
                   + f'<g transform="translate({x + giro * 4} {hz - 420})"><g>{ciclo("rotate", [-4, 4, -4], 2.4)}{palma}</g></g>')
    return escenarios.Capas("".join(out), "", "")


def furgon(x, y):
    """Furgón negro de costado con la puerta lateral abierta; (x, y) es el suelo."""
    rueda = lambda cx: (f'<circle cx="{cx}" cy="-66" r="72" fill="#0d0d14" stroke="{TINTA}" stroke-width="9"/>'
                        f'<circle cx="{cx}" cy="-66" r="30" fill="#7b7f95" stroke="{TINTA}" stroke-width="6"/>')
    return (f'<g transform="translate({x} {y})">'
            + _p("M -420 -90 V -470 Q -416 -500 -380 -500 H 190 Q 250 -498 290 -430 L 350 -320 "
                 "Q 420 -300 424 -240 V -90 Z", "#23243a", 10)
            + _r(-240, -450, 300, 360, "#07060d", 8, 10)
            + _r(-520, -456, 270, 366, "#2c2e48", 9, 16)
            + _p("M 200 -450 Q 246 -440 272 -398 L 320 -316 H 200 Z", "#8fb4d8", 8)
            + _r(390, -220, 36, 40, "#fff2b0", 6, 8) + rueda(-300) + rueda(260) + "</g>")


def silueta_hombre(x, y, s, color, sombrero=False, fusil_=False, espejo=1):
    """Figura en sombra, para siluetas lejanas."""
    out = (_p("M -30 0 L -22 -140 L 22 -140 L 30 0 L 10 0 L 0 -100 L -10 0 Z", color, 4)
           + _p("M -34 -130 Q -44 -250 0 -256 Q 44 -250 34 -130 Z", color, 4)
           + f'<circle cx="0" cy="-286" r="34" fill="{color}" stroke="{TINTA}" stroke-width="4"/>')
    if sombrero:
        out += _p("M -42 -294 Q 0 -350 42 -294 Z", color, 4)
    if fusil_:
        out += _p("M -26 -170 L 92 -214", borde=15, color=color)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s * espejo)} {f(s)})">{out}</g>'


def mano_con_pistola():
    """La mano de Niko empuñando la pistola de perfil, apuntando a la izquierda."""
    piel = NIKO.piel
    atras = detalle.brazo((1210, 1350), (880, 1070), piel, NIKO.color)
    arma = f'<g transform="translate(650 840) rotate(6) scale(1.08)">{pistola_lado()}</g>'
    palma = detalle.palma((880, 1070), 82, (770, 930), 80, piel)
    dedos = "".join(detalle.dedo([(790, 900 + i * 66), (690, 918 + i * 66), (628 + i * 6, 896 + i * 66)],
                                 (38, 34, 27), piel, una=False) for i in range(3))
    indice = detalle.dedo([(720, 800), (600, 850), (522, 852)], (38, 32, 25), piel)
    pulgar = detalle.dedo([(880, 990), (846, 860), (760, 778)], (50, 40, 31), piel)
    return atras + arma + palma + pulgar + indice + dedos


def pistola_lado(o=10):
    """Pistola grande de perfil apuntando a la izquierda; origen en la empuñadura."""
    return (_p("M -420 -150 H 90 Q 116 -146 112 -116 L 104 -66 H 84 L 150 180 Q 150 204 128 208 L 30 222 "
               "Q 8 222 2 200 L -48 -40 H -330 Q -350 -44 -352 -66 H -420 Z", "#353a4c", o)
            + _r(-420, -150, 522, 74, "#555c74", o, 10)
            + _r(-396, -138, 470, 14, "#aab2cc", 0, 7)
            + _p("M 40 -136 v 48 M 58 -136 v 48 M 76 -136 v 48", borde=8)
            + _p("M -170 -40 Q -180 62 -90 66 L -30 62", borde=20)
            + _p("M -170 -40 Q -180 62 -90 66 L -30 62", borde=9, color="#555c74")
            + _p("M -92 -40 q -10 40 8 62", borde=16)
            + _r(-396, -182, 26, 32, "#353a4c", 7, 4) + _r(66, -176, 34, 26, "#353a4c", 7, 4))


# =================================================================== planos

def S001():
    """Gancho: Niko mira la ciudad y clava los ojos en la cámara."""
    uid, dur = "S001", DUR["S001"]
    escena = escenarios.desenfocar(escenarios.puerto(uid, hz=760), uid, 3)
    base = POSES["decidido"].con(cabeza_baja=2)
    niko = Actor(NIKO, base.con(cabeza_giro=34, cabeza_baja=-4), Vista(giro=6), "determinacion", (0.8, -0.3),
                 borde="#ff5d8a", luz=1, parpadeos=(0.3, 3.6),
                 claves=[(0.25, {}), (0.95, {"pose": base.con(cabeza_baja=8), "mirada": (0.0, 0.0)}),
                         (1.9, {}), (2.4, {"pose": base.con(cabeza_baja=14, cabeza_ladeo=-4), "expresion": "furia"})])
    enc = encuadrar("primer", niko.esqueleto(), x=512, ajuste=0.86, dy=15)
    empuje = (transforma("scale", [0, 0.5, dur], [1, 1.035, 1.09], dur, "0.16 1 0.3 1"))
    mover = transforma("translate", [0, 0.5, dur], ["0 0", "-18 -26", "-46 -66"], dur, "0.16 1 0.3 1") + empuje.replace(
        'fill="freeze"', 'fill="freeze" additive="sum"')
    return Plano(uid, dur, escena, actores=[(niko, enc)], mover=mover,
                 atmosfera=atm.lluvia(4, 60, 40, 3, 0.25, 1500) + niebla(uid, 2, 1320, "#5a5fa8", 0.4, 4),
                 rotulos=[rotulo("NIKO BELLIC", 1100, 90, t=0.5)], vineta=0.7, foco=(512, 620), t_foto=2.9)


def S002():
    """Plano medio: Roman promete el oro y el moro."""
    uid, dur = "S002", DUR["S002"]
    base = POSES["de_pie"].con(brazo_a=((16, 20), (-30, 70)), brazo_b=((16, 20), (-30, 70)),
                               mano_a="abierta", mano_b="abierta")
    abre = ABRE.con(cabeza_ladeo=8)
    roman = Actor(ROMAN, base, Vista(giro=-6), "feliz", borde="#ffd06a", luz=1,
                  claves=[(0.15, {}), (0.75, {"pose": abre}), (1.5, {"pose": abre.con(cabeza_ladeo=-6, torso=2)}),
                          (2.2, {"pose": abre})])
    enc = encuadrar("medio", roman.esqueleto(), x=512, ajuste=0.62, dy=200)
    chispas = "".join(
        f'<g transform="translate({x} {y})"><g opacity="0.95">{ciclo("scale", [0.4, 1.2, 0.4], 1.1, i * 0.23)}'
        + _p("M 0 -34 Q 5 -5 34 0 Q 5 5 0 34 Q -5 5 -34 0 Q -5 -5 0 -34 Z", "#fff6c8", 4, "#e8a52e") + "</g></g>"
        for i, (x, y) in enumerate(((140, 420), (880, 360), (200, 760), (850, 720), (780, 520))))
    return Plano(uid, dur, mansion(uid, 900), actores=[(roman, enc)], delante=chispas,
                 mover=_entra(0, 0, 90, dur), vineta=0.45, foco=(512, 650), t_foto=1.6)


def S003():
    """General: la postal que se imaginó, con descapotable y chicas."""
    uid, dur = "S003", DUR["S003"]
    f_ = [_lienzo(uid, "#241a5c", "#ff8a6a"), brillo(uid, 512, 700, 520, 300, "#ffd27a", 0.85),
          '<circle cx="512" cy="720" r="190" fill="#ffd98a"/>',
          escenarios.edificios(880, 9, 160, 520, "#4a2f6a", "#ffe08a", 0.3),
          escenarios.edificios(900, 14, 80, 250, "#2b1c4a", "#ffd77a", 0.35)]
    m = [_r(-160, 890, W + 320, 800, "#3a3358", 8), _p("M -160 1000 H 1200", borde=10, color="#f0c23b")]
    ladea = POSES["de_pie"].con(brazo_a=((40, 0), (-60, 20)), mano_a="puno", ladeo=5, cabeza_ladeo=10,
                                pierna_b=((14, 6), (-4, 0)))
    saluda = POSES["de_pie"].con(brazo_b=((70, 10), (160, 14)), mano_b="abierta", ladeo=-5, cabeza_ladeo=-9)
    a = Actor(CHICA, ladea, Vista(giro=18), "feliz", claves=[(0.4, {}), (1.1, {"pose": ladea.con(ladeo=9, cabeza_ladeo=14)})],
              borde="#ffc070", luz=1)
    b = Actor(CHICA_B, saluda, Vista(giro=-18), "feliz", fase=0.8, borde="#ffc070",
              claves=[(0.5, {}), (0.95, {"pose": saluda.con(brazo_b=((70, 10), (196, 14)))}), (1.5, {"pose": saluda})])
    coche = f'<g>{_entra(0.0, -520, 0, dur, 0.8)}{deportivo(480, 1200, 1.04)}</g>'
    return Plano(uid, dur, escenarios.Capas("".join(f_), "".join(m), ""),
                 actores=[(a, Encuadre(255, 1095, 0.92)), (b, Encuadre(772, 1085, 0.92)), (coche, None)],
                 atmosfera=polvo(3, 34, "#fff0b0", 250, 1100, 0.85), vineta=0.45, foco=(512, 850), t_foto=1.7)


def S004():
    """Picado: la realidad es un piso con cucarachas y facturas."""
    uid, dur = "S004", DUR["S004"]
    pared, suelo = "#5f5c48", "#4a3328"
    f_ = [_lienzo(uid, oscuro(pared, 0.3), pared), _r(-160, 560, W + 320, 1200, suelo, 8)]
    for x in range(-700, 1800, 170):
        f_.append(_p(f"M {f(512 + (x - 512) * 0.55)} 560 L {f(512 + (x - 512) * 1.35)} 1600", borde=5,
                     color=oscuro(suelo, 0.35)))
    m = [escenarios._ventana_noche(uid, 660, 200, 220, 260, 5),
         _p("M 90 250 q 60 40 40 110 q 60 20 50 90 q -80 30 -120 -20 q -40 -90 30 -180 Z", oscuro(pared, 0.22), op=0.8),
         _p("M 330 180 l 30 90 l -26 60 l 40 100", borde=5, color=oscuro(pared, 0.5)),
         _r(120, 470, 330, 150, "#6e3a34", 9, 30), _r(100, 560, 380, 90, "#532a28", 9, 26),
         _p("M 512 -100 V 270", borde=6), _p("M 456 312 Q 512 232 568 312 Z", "#23303a", 8),
         brillo(uid, 512, 330, 330, 290, "#ffdf8a", 0.55, parpadeo=1.7)]
    for x, y, g, s in ((170, 1000, -18, 1.0), (860, 1010, 15, 0.95), (270, 1190, 24, 0.85), (770, 1210, -9, 1.05),
                       (850, 760, -26, 0.6)):
        m.append(papel_deuda(x, y, g, s))
    base = POSES["de_pie"].con(cabeza_baja=4)
    roman = Actor(ROMAN, base, Vista(giro=10, picado=24), "sorpresa", (0.0, -0.4),
                  claves=[(0.9, {}), (1.6, {"pose": POSES["manos_cabeza"].con(cabeza_baja=-10), "expresion": "miedo",
                                            "mirada": (0.0, -0.6)}),
                          (3.0, {}), (3.5, {"pose": POSES["manos_cabeza"].con(cabeza_baja=6, cabeza_ladeo=9),
                                            "expresion": "tristeza"})])
    cuca = (cucaracha(690, 620, 20, 0.85, [(0, 0), (40, -10), (60, -12), (160, -50)], dur)
            + cucaracha(150, 880, -20, 1.25, [(-60, 30), (60, -10), (80, -14), (200, -30)], dur)
            + cucaracha(900, 1130, 195, 1.45, [(60, 0), (-90, -10), (-100, -12), (-210, -70)], dur)
            + cucaracha(760, 450, -75, 0.6, [(0, 0), (10, -60), (10, -66), (30, -150)], dur)
            + cucaracha(330, 1330, -40, 1.6, [(-80, 40), (50, -40), (60, -46), (120, -100)], dur))
    lluvia_fac = "".join(
        f'<g>{_entra(0.25 + i * 0.4, -60 + i * 20, -620, dur, 0.7)}{papel_deuda(x, y, g, 0.6)}</g>'
        for i, (x, y, g) in enumerate(((180, 560, -14), (850, 590, 19), (220, 790, 10))))
    return Plano(uid, dur, escenarios.Capas("".join(f_), "".join(m), ""),
                 actores=[(roman, Encuadre(512, 1180, 0.97))], delante=cuca + lluvia_fac,
                 atmosfera=polvo(7, 26, "#d8d0a0", 300, 1200, 0.5), vineta=0.66, foco=(512, 800), t_foto=2.3)


def S005():
    """Sobre el hombro del capo: Niko recoge el encargo."""
    uid, dur = "S005", DUR["S005"]
    escena = escenarios.desenfocar(escenarios.piso(uid, hz=760), uid, 4)
    quieto = POSES["de_pie"].con(brazo_a=((10, 4), (6, 8)), cabeza_baja=8)
    coge = quieto.con(brazo_b=((12, 44), (-16, 92)), mano_b="sujeta", cabeza_baja=13)
    niko = Actor(NIKO, quieto, Vista(giro=-22), "determinacion", (-0.5, 0.4), borde="#ffc870", luz=1,
                 claves=[(0.25, {}), (0.9, {"pose": coge}), (1.6, {"pose": coge.con(cabeza_baja=2), "mirada": (-0.8, 0.0)})])
    enc = encuadrar("medio", niko.esqueleto(), x=640, dy=40)
    mano = enc.punto(niko.esqueleto().marca("mano_b"))
    capo = Actor(ITALIANO, POSES["de_pie"].con(brazo_b=((24, 62), (10, 96)), mano_b="sujeta"), Vista(giro=148),
                 penumbra=0.45, borde="#ffb060", luz=1, parpadeos=(), fase=1.1)
    enc_c = encuadrar("sobre_hombro", capo.esqueleto(), x=190, ajuste=0.95, dy=40)
    sobre = (f'<g>{transforma("translate", [0, 0.2, 0.9], ["-230 40", "-230 40", "0 0"], dur, "0.16 1 0.3 1")}'
             f'<g transform="translate({f(mano[0] - 34)} {f(mano[1] + 6)}) rotate(-12)">'
             + detalle.fajo(0, 0, 0, 5, True, 210, 104) + "</g></g>")
    return Plano(uid, dur, escena, actores=[(niko, enc), (capo, enc_c), (sobre, None)],
                 atmosfera=polvo(5, 20, "#ffd98a", 300, 1100, 0.6) + humo(uid, 300, 1000, "#cfc7d8", 6, 520, 2.6, 1.2),
                 vineta=0.66, foco=(600, 650), t_foto=1.8)


def S006():
    """Pantalla partida en tres: un capo por mafia, al compás de la voz."""
    uid, dur = "S006", DUR["S006"]
    bandas = [
        (RUSO, ("#ffffff", "#2f55b0", "#c8252e"), False, "#7a2630", "determinacion", 0.0, 225),
        (IRLANDES, ("#1f9a55", "#ffffff", "#f08a2c"), True, "#1f5a44", "desprecio", 0.75, 560),
        (ITALIANO, ("#1f9a55", "#ffffff", "#c8252e"), True, "#4a2a58", "desprecio", 1.55, 895),
    ]
    piezas = [_r(-160, -160, W + 320, H + 320, "#0d0b1c")]
    for i, (p, bandera, vertical, fondo, expr, t, y) in enumerate(bandas):
        cid = f"{uid}b{i}"
        caja = f"M -40 {y} L 1064 {y - 26} L 1064 {y + 292} L -40 {y + 318} Z"
        x = 300 if i != 1 else 724
        bx = 640 if i != 1 else 130
        flag = f'<g transform="translate({bx} {y + 76}) rotate(-3)">{_r(8, 10, 264, 168, "#05040f", op=0.5)}'
        for k, col in enumerate(bandera):
            flag += _r(k * 88, 0, 88, 168, col) if vertical else _r(0, k * 56, 264, 56, col)
        flag += _r(0, 0, 264, 168, "none", 9) + "</g>"
        base = POSES["de_pie"].con(cabeza_baja=2)
        a = Actor(p, base, Vista(giro=20 if i != 1 else -20), expr, borde="#ffc070", luz=1 if i != 1 else -1,
                  parpadeos=(t + 0.9,), fase=i * 0.7,
                  claves=[(t + 0.15, {}), (t + 0.65, {"pose": base.con(cabeza_baja=12, cabeza_ladeo=(-7, 7, -5)[i])})])
        esq = a.esqueleto()
        c = esq.marca("cabeza")
        s = 0.94
        actor = Plano(f"{uid}b{i}", dur)._actor(0, a, Encuadre(x - c[0] * s, y + 138 - c[1] * s, s))
        rayos = "".join(_p(f"M {x} {y + 150} L {f(x + 900 * math.cos(q))} {f(y + 150 + 900 * math.sin(q))} "
                           f"L {f(x + 900 * math.cos(q + .12))} {f(y + 150 + 900 * math.sin(q + .12))} Z",
                           claro(fondo, 0.14)) for q in [k * math.pi / 7 for k in range(14)])
        piezas.append(_p(caja, claro("#0d0b1c", 0.07), 8))
        entra = _entra(t, -700 if i != 1 else 700, 0, dur, 0.4)
        piezas.append(f'<g>{entra}<clipPath id="{cid}c"><path d="{caja}"/></clipPath>'
                      f'<g clip-path="url(#{cid}c)">{_r(-160, y - 60, W + 320, 420, fondo)}{rayos}{flag}{actor}</g>'
                      f'{_p(caja, borde=14)}</g>')
    return Plano(uid, dur, escenarios.Capas("".join(piezas), "", ""), camara=0, vineta=0.35, t_foto=2.6)


def S007():
    """Detalle: una foto vieja de la unidad y la misma pregunta."""
    uid, dur = "S007", DUR["S007"]
    piel, manga = NIKO.piel, NIKO.color
    fondo = escenarios.desenfocar(escenarios.almacen(uid, hz=800), uid, 12)
    foto = [_r(-330, -262, 660, 524, "#f1e8d2", 9, 10), _r(-304, -236, 608, 448, "#b7a072")]
    foto.append(_p("M -304 60 Q -120 -30 40 40 Q 200 100 304 0 L 304 212 L -304 212 Z", "#8a7450"))
    for i, x in enumerate(range(-250, 290, 100)):
        foto.append(silueta_hombre(x, 214, 0.78 + (i % 2) * 0.08, "#4f4230", sombrero=i != 3))
    foto.append(f'<g transform="translate(50 -44)"><circle r="78" fill="#2a2018" stroke="{TINTA}" stroke-width="7"/>'
                + _t(0, 36, "?", 108, "#f1e8d2") + "</g>")
    foto.append('<circle cx="50" cy="-44" r="102" fill="none" stroke="#d8343f" stroke-width="18" stroke-linecap="round" '
                'stroke-dasharray="641" transform="rotate(-100 50 -44)">'
                f'<animate attributeName="stroke-dashoffset" dur="{f(dur)}s" fill="freeze" calcMode="spline" '
                f'keyTimes="0;{0.5 / dur:.3f};{1.4 / dur:.3f};1" keySplines="0 0 1 1;0.65 0 0.35 1;0 0 1 1" '
                'values="641;641;0;0"/></circle>')
    foto.append(_t(0, 248, "UNIDAD · BALCANES", 30, "#4f4230"))
    mano = ""
    for lado in (-1, 1):
        x = 512 + lado * 330
        mano_l = detalle.brazo((x + lado * 190, 1680), (x + lado * 40, 1180), piel, manga)
        mano_l += detalle.palma((x + lado * 40, 1180), 72, (x - lado * 6, 1050), 80, piel)
        mano += mano_l
    pulgares = "".join(detalle.dedo([(512 + s * 370, 1100), (512 + s * 330, 990), (512 + s * 270, 916)],
                                    (58, 46, 36), piel) for s in (-1, 1))
    todo = (mano + f'<g transform="translate(512 690) rotate(-3)">{"".join(foto)}</g>' + pulgares)
    mover = (_entra(0, 0, 260, dur, 0.5) + ciclo("translate", ["0 0", "4 -7", "0 0"], 2.2, suma=True))
    return Plano(uid, dur, fondo, actores=[(todo, None)], mover=mover,
                 atmosfera=polvo(11, 24, "#ffe2a8", 250, 1150, 0.6), vineta=0.7, foco=(560, 640), t_foto=2.1)


def S008():
    """Gran plano general: la columna avanza por el bosque quemado."""
    uid, dur = "S008", DUR["S008"]
    escena = _guerra(uid, 830)
    marcha = POSES["caminar"].con(brazo_a=FUSIL.brazo_a, brazo_b=FUSIL.brazo_b, mano_a="sujeta", mano_b="puno")
    actores = []
    for i in range(6):
        p = SOLDADOS[i % 4]
        a = Actor(p, marcha, Vista(giro=82), "determinacion", fase=i * 0.45, penumbra=0.62, borde="#ffd9a0", luz=1,
                  parpadeos=())
        s = 0.36 + i * 0.012
        enc = Encuadre(60 + i * 170, 1080 + i * 8, s)
        paso = ciclo("translate", ["0 0", "0 -10", "0 0"], 0.6, i * 0.17)
        actores += [(a, enc, paso), (fusil(enc, a.esqueleto()), None, paso)]
    mover = transforma("translate", [0, dur], ["-110 0", "70 0"], dur, "0.3 0.3 0.7 0.7")
    return Plano(uid, dur, escena, actores=actores, mover=mover,
                 atmosfera=niebla(uid, 8, 1110, "#d8c090", 0.4, 5) + humo(uid, 820, 840, "#3a2a1c", 7, 620, 3.4, 2.2),
                 rotulos=[rotulo("AÑOS 90", 340, 100, t=0.35, caja="#c99a4e")], vineta=0.66, foco=(512, 900))


def S009():
    """Picado: quince hombres en un claro y fogonazos desde todas partes."""
    uid, dur = "S009", DUR["S009"]
    suelo = [_lienzo(uid, "#3d2f20", "#8a6c46")]
    rnd = random.Random(9)
    suelo.append('<ellipse cx="512" cy="780" rx="520" ry="560" fill="#a8885a" opacity="0.6"/>')
    for _ in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        suelo.append(_p(f"M {f(x)} {f(y)} q 20 -14 44 0", borde=5, color="#4a3a26", op=0.7))

    def copa(x, y, r):
        bolas = [(x + math.cos(i * math.pi / 3.5) * r * 0.62, y + math.sin(i * math.pi / 3.5) * r * 0.62, r * 0.48)
                 for i in range(7)] + [(x, y, r * 0.7)]
        borde = "".join(f'<circle cx="{f(a)}" cy="{f(b)}" r="{f(c + 8)}" fill="{TINTA}"/>' for a, b, c in bolas)
        return borde + "".join(f'<circle cx="{f(a)}" cy="{f(b)}" r="{f(c)}" fill="#2a2a16"/>' for a, b, c in bolas)

    copas = [copa(x, y, r) for x, y, r in (
        (40, 300, 140), (10, 640, 120), (30, 980, 150), (90, 1330, 190), (990, 260, 150), (1010, 620, 125),
        (985, 960, 140), (940, 1340, 200), (380, 120, 150), (700, 150, 130), (520, 1480, 180))]
    pos = [(300, 450), (515, 420), (730, 465), (175, 630), (400, 600), (625, 610), (845, 640),
           (285, 790), (512, 780), (735, 805), (165, 955), (390, 940), (640, 945), (850, 965), (512, 1110)]
    poses = [AGACHADO, FUSIL, AGACHADO.con(cabeza_giro=40), FUSIL.con(cabeza_giro=-35)]
    actores = []
    for i, (x, y) in enumerate(pos):
        a = Actor(SOLDADOS[i % 4], poses[i % 4], Vista(giro=(x - 512) / 512 * 130 + (i % 3 - 1) * 25, picado=34),
                  "miedo" if i % 3 else "determinacion", fase=i * 0.19, parpadeos=(), borde="#ffd27a",
                  luz=1 if x < 512 else -1)
        s = 0.27 + (y - 420) / 690 * 0.07
        enc = Encuadre(x, y + 40, s)
        smil = _entra(0.02 * i, int((512 - x) * -0.12), -24, dur, 0.3)
        if i not in (4, 8, 12):          # al final solo quedan tres en pie
            t = 1.35 + (i * 7 % 12) * 0.14
            lado = -1 if x < 512 else 1
            smil += (f'<animateTransform attributeName="transform" type="rotate" additive="sum" dur="{f(dur)}s" '
                     f'fill="freeze" calcMode="spline" keyTimes="0;{t / dur:.3f};{(t + 0.4) / dur:.3f};1" '
                     f'keySplines="0 0 1 1;0.55 0 0.85 0.4;0 0 1 1" '
                     f'values="0 {x} {y + 40};0 {x} {y + 40};{lado * 82} {x} {y + 40};{lado * 82} {x} {y + 40}"/>')
        cuerpo = Plano(f"{uid}s{i}", dur)._actor(0, a, enc) + fusil(enc, a.esqueleto())
        actores.append((f'<g>{cuerpo}</g>', None, smil))
    tiros = ""
    for i, (x, y, g) in enumerate(((150, 360, 0), (860, 340, 20), (130, 800, 8), (890, 800, 35),
                                   (200, 1130, 15), (820, 1140, 5), (330, 270, 27), (700, 280, 11))):
        tiros += fogonazo(f"{uid}f{i}", x, y, 46, [0.45 + (i * 3 % 8) * 0.1 + k * 0.62 for k in range(5)], dur, g)
    destello = (f'<rect width="{W}" height="{H}" fill="#ffd27a" opacity="0"><animate attributeName="opacity" '
                f'dur="{f(dur)}s" calcMode="discrete" keyTimes="0;{0.5 / dur:.3f};{0.62 / dur:.3f};{1.4 / dur:.3f};'
                f'{1.5 / dur:.3f}" values="0;0.28;0;0.22;0"/></rect>')
    humos = "".join(humo(uid, x, y, "#d9c7a0", 6, 240, 2.2, 1.7) for x, y in ((170, 620), (850, 690), (240, 1160), (800, 1100)))
    return Plano(uid, dur, escenarios.Capas("".join(suelo), "".join(copas), ""), actores=actores,
                 delante=tiros, atmosfera=humos + destello,
                 mover=ciclo("translate", ["0 0", "5 -2", "-5 2", "3 3", "0 0"], 0.36),
                 camara=1, vineta=0.66, foco=(512, 780), t_foto=2.33)


def S010():
    """Contrapicado: de quince, quedan Niko, Florian y Darko."""
    uid, dur = "S010", DUR["S010"]
    escena = _guerra(uid, 980, semilla=8)
    atras = ""
    for i, x in enumerate((90, 175, 262, 345, 430, 515, 600, 684, 768, 855, 935, 30)):
        y = 1010 + (i % 3) * 26
        cae = _entra(0.15 + i * 0.05, 0, -90, dur, 0.3)
        atras += (f'<g>{cae}<g transform="translate({x} {y}) rotate({(i * 5 % 9) - 4}) scale(0.8)">'
                  + _p("M 0 20 V -190", borde=17) + _p("M 0 20 V -190", borde=8, color="#8a6c46")
                  + _p("M -46 -178 C -48 -244 48 -244 46 -178 Q 0 -192 -46 -178 Z", "#4f5a34", 7) + "</g></g>")
    pose = FUSIL.con(cabeza_baja=12, torso=4)
    suelta = POSES["de_pie"].con(cabeza_baja=14)
    actores = []
    for p, x, giro, expr, mir, s in ((FLORIAN_G, 250, 24, "miedo", (0.4, 0.3), 0.92),
                                     (DARKO_G, 775, -26, "miedo", (-0.9, 0.5), 0.92)):
        a = Actor(p, suelta, Vista(giro=giro, picado=-10), expr, mir, borde="#ffe0a8", luz=1 if x < 512 else -1,
                  parpadeos=(1.1,), fase=x / 400, claves=[(0.9, {}), (1.6, {"pose": suelta.con(cabeza_baja=6, cabeza_giro=-giro / 2)})])
        actores.append((a, Encuadre(x, 1330, s), _entra(0.1, 0, 70, dur, 0.5)))
    niko = Actor(NIKO_G, pose.con(cabeza_baja=18), Vista(giro=10, picado=-12), "dolor", (0.0, 0.5), borde="#ffe0a8",
                 luz=1, parpadeos=(0.5,),
                 claves=[(0.5, {}), (1.15, {"pose": pose.con(cabeza_baja=2), "expresion": "furia", "mirada": (0.0, -0.1)})])
    enc = Encuadre(512, 1420, 1.1)
    actores += [(niko, enc, _entra(0.0, 0, 90, dur, 0.5)),
                (fusil(enc, niko.esqueleto()), None, _entra(0.0, 0, 90, dur, 0.5))]
    return Plano(uid, dur, escena, detras=atras, actores=actores,
                 atmosfera=(niebla(uid, 6, 1180, "#d8c090", 0.45, 5) + humo(uid, 140, 1050, "#c9b48a", 7, 600, 2.8, 2.2)
                            + humo(uid, 900, 1100, "#c9b48a", 7, 640, 3.1, 2.2) + polvo(12, 30, "#ffd79a", 250, 1150, 0.7)),
                 vineta=0.72, foco=(512, 700), t_foto=1.75)


def S011():
    """Siluetas a contraluz: un mapa a cambio de un fajo."""
    uid, dur = "S011", DUR["S011"]
    f_ = [_lienzo(uid, "#160a14", "#7a2430"), brillo(uid, 512, 720, 560, 560, "#ff6a3a", 0.85)]
    for x in (-40, 60, 170, 860, 960, 1060):
        f_.append(_p(f"M {x} 1200 L {x + 14} 100 M {x + 8} 520 l -60 -90 M {x + 10} 380 l 56 -80", borde=20, color="#1a0a10"))
    f_.append(_r(-160, 1150, W + 320, 600, "#12070d"))
    som = "#140a14"
    vend = silueta_hombre(250, 1180, 2.25, som, sombrero=True)
    ene = silueta_hombre(790, 1180, 2.35, som, sombrero=True, fusil_=True, espejo=-1)
    brazos = (_p("M 270 760 Q 340 850 440 790", borde=54, color=som) + _p("M 770 750 Q 700 850 584 800", borde=54, color=som))
    mapa = (f'<g>{transforma("translate", [0, 0.2, 1.1], ["0 0", "0 0", "150 -60"], dur)}'
            '<g transform="translate(400 772) rotate(-10)">' + _r(-80, -58, 160, 116, "#e8d8a8", 7, 6)
            + _p("M -58 30 Q -20 -40 8 0 T 56 -28", borde=6, color="#8a3f34")
            + _p("M 34 -38 l 28 28 M 62 -38 l -28 28", borde=9, color="#c8252e") + "</g></g>")
    pasta = (f'<g>{transforma("translate", [0, 0.2, 1.1], ["0 0", "0 0", "-150 60"], dur)}'
             + detalle.fajo(624, 800, 8, 5, True, 170, 86) + "</g>")
    interrog = (f'<g transform="translate(262 395)"><g>{_entra(1.35, 0, 70, dur, 0.4)}'
                f'<g>{ciclo("scale", [1, 1.1, 1], 1.0)}{_t(0, 0, "?", 190, "#ffd23b", 22)}</g></g></g>')
    mover = transforma("translate", [0, dur], ["0 26", "0 -14"], dur)
    return Plano(uid, dur, escenarios.Capas("".join(f_), "", ""),
                 actores=[(vend + ene + brazos + mapa + pasta, None)], delante=interrog, mover=mover,
                 atmosfera=niebla(uid, 3, 1180, "#ff6a3a", 0.35, 5) + humo(uid, 512, 1160, "#8a4a48", 7, 700, 3.0, 2.0),
                 vineta=0.72, foco=(512, 780), t_foto=2.0)


def S012():
    """Sobre el hombro de Niko: dos fotos y un hilo rojo."""
    uid, dur = "S012", DUR["S012"]
    f_ = [_lienzo(uid, "#22162a", "#3a2430"), _r(40, 190, 944, 1060, "#9a6b42", 22, 16)]
    rnd = random.Random(12)
    for _ in range(260):
        f_.append(f'<circle cx="{rnd.randint(70, 950)}" cy="{rnd.randint(220, 1220)}" r="{rnd.randint(3, 7)}" fill="#7d5232"/>')
    f_.append(brillo(uid, 512, 420, 620, 560, "#ffe2a0", 0.45, parpadeo=3.3))
    fotos = (f'<g>{_entra(0.3, -40, -90, dur, 0.4)}'
             + retrato_foto(f"{uid}fl", FLORIAN, 320, 500, 340, 420, -5, "FLORIAN", "neutral", "#9fc2dc")
             + chincheta(312, 300) + "</g>"
             + f'<g>{_entra(1.3, 40, -90, dur, 0.4)}'
             + retrato_foto(f"{uid}da", DARKO, 724, 560, 340, 420, 6, "DARKO", "neutral", "#a8ac7c")
             + chincheta(734, 362) + "</g>")
    hilo = ('<path d="M 312 300 Q 500 800 734 362" fill="none" stroke="#e8313c" stroke-width="10" stroke-linecap="round" '
            f'stroke-dasharray="1100"><animate attributeName="stroke-dashoffset" dur="{f(dur)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;{1.7 / dur:.3f};{2.4 / dur:.3f};1" keySplines="0 0 1 1;0.65 0 0.35 1;0 0 1 1" '
            'values="1100;1100;0;0"/></path>')
    nota = (f'<g transform="translate(700 960) rotate(4)">' + _r(-90, -70, 180, 140, "#ffe58a", 6, 6)
            + _t(0, 34, "¿?", 96, "#c8252e") + chincheta(0, -68) + "</g>")
    pose = POSES["de_pie"].con(cabeza_baja=-4)
    niko = Actor(NIKO, pose.con(cabeza_giro=-26), Vista(giro=165), penumbra=0.2, borde="#ffc870", luz=1, parpadeos=(),
                 claves=[(0.4, {}), (1.0, {}), (1.6, {"pose": pose.con(cabeza_giro=22)}), (2.4, {}),
                         (2.9, {"pose": pose.con(cabeza_giro=0, cabeza_ladeo=6)})])
    enc = encuadrar("sobre_hombro", niko.esqueleto(), x=330, ajuste=0.9, dy=250)
    return Plano(uid, dur, escenarios.Capas("".join(f_), fotos + nota + hilo, ""), actores=[(niko, enc)],
                 atmosfera=polvo(14, 22, "#ffe2a8", 250, 1100, 0.55), vineta=0.66, foco=(512, 560), t_foto=2.8)


def S013():
    """Plano medio: Florian, impecable, levanta las manos y era inocente."""
    uid, dur = "S013", DUR["S013"]
    f_ = [_lienzo(uid, "#8fb4c8", "#d8e4e4"),
          escenarios._ventana_noche(uid, 110, 260, 800, 560, 23)]
    m = [_p(f"M {x} 180 q 60 320 0 720 q 70 30 120 0 V 180 Z", "#b8485a", 8) for x in (40, 870)]
    m += [_r(-160, 920, W + 320, 700, "#c9a57a", 8), _r(150, 800, 724, 220, "#efe6d2", 9, 50),
          _r(120, 900, 780, 130, "#ded2ba", 9, 40),
          _p("M 940 920 V 560", borde=12), _p("M 880 580 L 1000 580 L 976 470 L 904 470 Z", "#ffe2a0", 8),
          brillo(uid, 940, 590, 280, 260, "#ffe2a0", 0.6)]
    susto = POSES["manos_arriba"].con(brazo_a=((60, 30), (158, 30)), brazo_b=((60, 30), (158, 30)), torso=-6)
    calma = POSES["de_pie"].con(brazo_a=((20, 30), (-10, 78)), brazo_b=((20, 30), (-10, 78)), mano_a="abierta",
                                mano_b="abierta", cabeza_ladeo=8)
    fl = Actor(FLORIAN, POSES["de_pie"], Vista(giro=-10), "sorpresa", borde="#ffe2a0", luz=1, parpadeos=(1.4, 3.6),
               claves=[(0.25, {}), (0.7, {"pose": susto, "expresion": "miedo"}), (2.0, {}),
                       (2.6, {"pose": calma, "expresion": "tristeza", "mirada": (0.0, 0.1)})])
    enc = encuadrar("medio", fl.esqueleto(), x=512, ajuste=0.95, dy=30)
    return Plano(uid, dur, escenarios.Capas("".join(f_), "".join(m), ""), actores=[(fl, enc)],
                 mover=_entra(0, 110, 0, dur, 0.5), atmosfera=polvo(13, 20, "#ffffff", 250, 1100, 0.5),
                 rotulos=[rotulo("INOCENTE", 1110, 104, caja="#2f9a58", t=2.3)], vineta=0.5, foco=(512, 650), t_foto=3.1)


def S014():
    """Contrapicado: los contactos del gobierno, en su despacho."""
    uid, dur = "S014", DUR["S014"]
    escena = escenarios.oficina(uid, hz=880, paleta=dict(pared="#3f4a68", mesa="#4a3040"))
    bandera = (_p("M 150 1200 V 330", borde=16, color="#c9a54a")
               + f'<g>{ciclo("skewY", [-1.5, 1.5, -1.5], 2.6)}'
               + _p("M 158 340 q 70 20 130 0 v 220 q -60 30 -130 0 Z", "#31457a", 8) + "</g>")
    quieto = POSES["brazos_cruzados"].con(cabeza_baja=10)
    a = Actor(AGENTE, quieto, Vista(giro=16, picado=-16), "neutral", borde="#8fc8ff", luz=-1, parpadeos=(),
              claves=[(0.5, {}), (1.1, {"pose": quieto.con(cabeza_baja=16, cabeza_giro=-18)})])
    habla = POSES["de_pie"].con(brazo_a=((14, 30), (-18, 92)), mano_a="sujeta", cabeza_baja=8)
    b = Actor(AGENTE_B, POSES["de_pie"].con(cabeza_baja=8), Vista(giro=-20, picado=-16), "desprecio", borde="#ffd98a",
              luz=1, parpadeos=(), fase=1.3, claves=[(0.3, {}), (0.95, {"pose": habla})])
    ea, eb = Encuadre(350, 1390, 1.08), Encuadre(718, 1420, 1.12)
    mano = eb.punto(b.esqueleto().marca("mano_a"))
    carpeta = (f'<g>{_entra(0.35, 40, 120, dur, 0.6)}<g transform="translate({f(mano[0])} {f(mano[1] - 30)}) rotate(-8)">'
               + _r(-90, -66, 180, 132, "#d9b26a", 8, 8) + _p("M -90 -66 h 70 l 14 -22 h 56 v 22", "#d9b26a", 8)
               + _r(-70, -18, 140, 40, "#efe9da", 5) + _t(0, 12, "SECRETO", 26, "#c8252e") + "</g></g>")
    return Plano(uid, dur, escena, detras=bandera,
                 actores=[(a, ea, _entra(0, -80, 40, dur)), (b, eb, _entra(0.1, 80, 40, dur)), (carpeta, None)],
                 atmosfera=polvo(15, 18, "#cfe0ff", 250, 1100, 0.45) + humo(uid, 120, 1180, "#aab0c8", 5, 520, 3.0, 1.0),
                 vineta=0.68, foco=(512, 600), t_foto=1.9)


def S015():
    """General: del furgón negro bajan a Darko y se lo dejan delante."""
    uid, dur = "S015", DUR["S015"]
    escena = escenarios.puerto(uid, hz=800, semilla=19)
    muelle = [_r(-160, 900, W + 320, 800, "#2a2b44", 9)]
    muelle += [_p(f"M {x} 902 L {f(512 + (x - 512) * 1.7)} 1600", borde=5, color="#17182c") for x in range(-100, 1200, 160)]
    muelle.append(brillo(uid, 600, 1150, 420, 130, "#ffe7a8", 0.45))
    van = f'<g>{_entra(0, 420, 0, dur, 0.55)}{furgon(640, 1010)}</g>'
    atado = POSES["de_pie"].con(brazo_a=((10, -30), (-34, -20)), brazo_b=((10, -30), (-34, -20)), cabeza_baja=12)
    tropieza = atado.con(torso=30, cabeza_baja=2, pierna_a=((6, -30), (4, -50)), pierna_b=((6, 34), (4, 6)))
    darko = Actor(DARKO, atado, Vista(giro=-20), "miedo", (-0.5, 0.3), borde="#ffe7a8", luz=-1, parpadeos=(1.9,),
                  claves=[(0.8, {}), (1.25, {"pose": tropieza}), (2.2, {"pose": atado.con(torso=14, cabeza_baja=16),
                                                                       "expresion": "tristeza"})])
    empuja = POSES["empujon"]
    ag = Actor(AGENTE, POSES["de_pie"], Vista(giro=-62), borde="#8fc8ff", parpadeos=(), claves=[(0.7, {}), (1.15, {"pose": empuja}),
                                                                                              (2.2, {"pose": POSES["de_pie"]})])
    ag2 = Actor(AGENTE_B, POSES["brazos_cruzados"], Vista(giro=35), borde="#ffd98a", luz=1, parpadeos=(), fase=1.0)
    paso = transforma("translate", [0, 0.8, 1.6], ["90 -30", "90 -30", "0 0"], dur, "0.45 0 0.2 1")
    return Plano(uid, dur, escena, detras="".join(muelle) + van,
                 actores=[(ag, Encuadre(765, 1160, 0.82), paso), (ag2, Encuadre(215, 1150, 0.8), _entra(0, -90, 0, dur)),
                          (darko, Encuadre(490, 1235, 0.95), paso)],
                 atmosfera=niebla(uid, 9, 1260, "#8a90c8", 0.35, 5) + atm.lluvia(6, 50, 36, 2, 0.22, 1400),
                 vineta=0.6, foco=(512, 850), t_foto=2.3)


def S016():
    """Primerísimo plano: Darko, un hombre roto."""
    uid, dur = "S016", DUR["S016"]
    f_ = [_lienzo(uid, "#141c22", "#39433a"), brillo(uid, 180, 420, 420, 520, "#9ab88a", 0.4)]
    for x in range(40, 1100, 230):
        f_.append(_p(f"M {x} -100 V 1600", borde=10, color="#222c2a", op=0.6))
    base = POSES["de_pie"].con(cabeza_baja=18, cabeza_ladeo=-10)
    d = Actor(DARKO, base, Vista(giro=-16), "tristeza", (-0.2, 0.8), borde="#b8e09a", luz=-1, parpadeos=(0.4, 1.0, 3.1),
              claves=[(0.9, {}), (1.6, {"pose": base.con(cabeza_baja=4, cabeza_ladeo=6), "mirada": (0.0, -0.2),
                                        "expresion": cara.mezcla_expresion("tristeza", "miedo", 0.45)}),
                      (2.6, {}), (3.2, {"pose": base.con(cabeza_baja=22, cabeza_ladeo=10), "expresion": "dolor",
                                        "mirada": (0.3, 0.8)})])
    enc = encuadrar("primerisimo", d.esqueleto(), x=520, ajuste=0.84, dy=130)
    return Plano(uid, dur, escenarios.Capas("".join(f_), "", ""), actores=[(d, enc)],
                 mover=ciclo("translate", ["0 0", "5 -1", "-4 1", "3 -2", "0 0"], 0.34),
                 atmosfera=polvo(16, 24, "#cfe8b8", 250, 1200, 0.5) + humo(uid, 880, 1300, "#8a9a88", 6, 820, 3.2, 1.6),
                 vineta=0.82, foco=(520, 660), t_foto=2.2)


def S017():
    """Detalle cenital: las placas de los caídos y los mil dólares."""
    uid, dur = "S017", DUR["S017"]
    mesa = detalle.mesa(uid, "#4a3024")

    def placa(x, y, giro, i):
        cadena = f"M {x} {y - 66} q {-40 + i * 16} -90 {30 - i * 12} -190"
        return (f'<g>{_entra(0.05 + i * 0.07, 0, -240, dur, 0.35)}'
                + _p(cadena, borde=11) + f'<path d="{cadena}" fill="none" stroke="#cfd4e4" stroke-width="6" stroke-dasharray="4 8"/>'
                + f'<g transform="translate({x} {y}) rotate({giro})">' + _r(-52, -82, 104, 164, "#b9c0d0", 7, 40)
                + _p("M -28 -20 h 56 M -28 6 h 56 M -28 32 h 34", borde=7, color="#6a7288")
                + f'<circle cy="-56" r="10" fill="{TINTA}"/></g></g>')

    placas = "".join(placa(x, y, g, i) for i, (x, y, g) in enumerate((
        (170, 520, -20), (290, 440, 8), (170, 1040, 24), (300, 1130, -10), (760, 1140, 15), (880, 1010, -26),
        (870, 480, 18), (750, 430, -12))))
    billetes = "".join(
        f'<g>{_entra(0.2 + i * 0.1, 0, -900, dur, 0.4)}{detalle.billete(512 + ((i * 37) % 80 - 40), 940 - i * 33, ((i * 53) % 34) - 17, 400, 190)}</g>'
        for i in range(10))
    piel = DARKO.piel
    mano = (detalle.brazo((1180, 1330), (900, 910), piel, DARKO.color)
            + detalle.palma((900, 910), 66, (790, 850), 76, piel)
            + "".join(detalle.dedo([(800, 810 + i * 52), (720, 790 + i * 56), (648, 806 + i * 56)], (34, 30, 25), piel, una=False)
                      for i in range(3))
            + detalle.dedo([(850, 880), (770, 970), (680, 968)], (46, 38, 30), piel))
    mano = (f'<g>{transforma("translate", [0, 1.0, 1.6, dur], ["420 120", "420 120", "0 0", "34 8"], dur)}'
            f'<g>{ciclo("translate", ["0 0", "5 -4", "-3 3", "0 0"], 0.3)}{mano}</g></g>')
    return Plano(uid, dur, escenarios.Capas(mesa, placas, ""), actores=[(billetes + mano, None)],
                 atmosfera=polvo(17, 18, "#ffe2a8", 300, 1150, 0.6),
                 rotulos=[rotulo("1.000 $", 320, 130, caja="#d8343f", t=1.0)], vineta=0.66, foco=(512, 760), t_foto=2.1)


def S018():
    """Sobre el hombro de Darko: Niko levanta la pistola bajo la lluvia."""
    uid, dur = "S018", DUR["S018"]
    escena = escenarios.desenfocar(escenarios.callejon(uid, hz=800), uid, 3)
    apunta = POSES["apuntar"].con(cabeza_baja=8, brazo_b=((20, 66), (8, 74)))
    apunta = apunta.con(brazo_a=((13, 2), (8, 8)), mano_a="puno")
    baja = apunta.con(brazo_b=((14, 10), (8, 26)))
    niko = Actor(NIKO, baja, Vista(giro=-30, picado=-6), "determinacion", (-0.5, 0.1), borde="#45e0d0", luz=1,
                 parpadeos=(), claves=[(0.2, {}), (0.85, {"pose": apunta.con(torso=8), "expresion": "furia"}),
                                       (1.2, {"pose": apunta})])
    enc = Encuadre(650, 1420, 1.16)
    d = Actor(DARKO, POSES["de_pie"].con(cabeza_baja=6), Vista(giro=150), penumbra=0.55, borde="#ff5d8a", luz=-1,
              parpadeos=(), claves=[(0.8, {}), (1.2, {"pose": POSES["de_pie"].con(cabeza_baja=-8, cabeza_ladeo=-8, torso=-5)})])
    enc_d = encuadrar("sobre_hombro", d.esqueleto(), x=190, ajuste=0.9, dy=190)
    return Plano(uid, dur, escena, actores=[(niko, enc), (d, enc_d, ciclo("translate", ["0 0", "5 0", "-4 1", "0 0"], 0.28))],
                 atmosfera=atm.lluvia(3, 110, 30, 2, 0.32, 1400) + atm.lluvia(8, 40, 96, 4.5, 0.42, 2500)
                 + atm.salpicaduras(5, 1200, 1500),
                 vineta=0.68, foco=(640, 600), t_foto=1.8)


def S019():
    """Detalle: la mano tiembla en la pistola; diez años de calendario."""
    uid, dur = "S019", DUR["S019"]
    f_ = [_lienzo(uid, "#101230", "#32204a"), brillo(uid, 260, 720, 520, 520, "#45e0d0", 0.35),
          brillo(uid, 900, 500, 400, 500, "#ff4f7d", 0.3)]
    hojas = ""
    for i, ano in enumerate(range(1998, 2009)):
        t = i * 0.17
        ultimo = ano == 2008
        x, y = 512, 390
        hoja = (_r(-150, -112, 300, 224, "#efe9da", 8, 14) + _r(-150, -112, 300, 62, "#c8252e", 8, 14)
                + _p("M -80 -130 v 44 M 80 -130 v 44", borde=16) + _t(0, 66, str(ano), 96, TINTA))
        sale = "" if ultimo else (
            f'<animateTransform attributeName="transform" type="translate" begin="{f(t + 0.16)}s" dur="0.6s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="0.55 0 0.85 0.4" values="0 0;{(-1) ** i * 720} {300 + i * 20}"/>'
            f'<animate attributeName="opacity" begin="{f(t + 0.16)}s" dur="0.6s" fill="freeze" values="1;0"/>')
        hojas = f'<g>{sale}<g transform="translate({x} {y}) rotate({(i % 3 - 1) * 4})">{hoja}</g></g>' + hojas
    mano = f'<g transform="translate(575 880) scale(1.07) translate(-600 -880)">{mano_con_pistola()}</g>'
    tiembla = (ciclo("translate", ["0 0", "7 -5", "-6 4", "4 6", "-5 -3", "0 0"], 0.36))
    mover = _entra(0, 240, 90, dur, 0.45)
    return Plano(uid, dur, escenarios.Capas("".join(f_), hojas, ""), actores=[(f"<g>{tiembla}{mano}</g>", None)], mover=mover,
                 atmosfera=atm.lluvia(19, 70, 44, 3, 0.3, 1600), vineta=0.68, foco=(480, 820), t_foto=2.3)


def S020():
    """General en picado: Niko solo, y los compañeros que no vuelven."""
    uid, dur = "S020", DUR["S020"]
    f_ = [_lienzo(uid, "#10142e", "#2c3054"), _r(-160, 560, W + 320, 1200, "#222642", 8)]
    for x in range(-700, 1800, 190):
        f_.append(_p(f"M {f(512 + (x - 512) * 0.4)} 560 L {f(512 + (x - 512) * 1.5)} 1600", borde=4, color="#13152a"))
    f_.append(brillo(uid, 512, 1090, 380, 190, "#cfe0ff", 0.55))
    fantasmas = ""
    for i, (x, y) in enumerate(((150, 640), (300, 610), (450, 590), (590, 600), (735, 615), (880, 645),
                                (105, 790), (255, 750), (770, 755), (915, 800), (370, 735), (655, 730))):
        t = 0.3 + (i * 5 % 12) * 0.11
        fantasmas += (f'<g opacity="0.8"><animate attributeName="opacity" begin="{f(t)}s" dur="1.1s" fill="freeze" '
                      f'calcMode="spline" keyTimes="0;1" keySplines="0.45 0 0.55 1" values="0.8;0.08"/>'
                      f'<g><animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="1.4s" '
                      f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.55 0 0.85 0.4" values="0 0;0 -90"/>'
                      + silueta_hombre(x, y + 70, 0.66 + (y - 590) / 900, "#a8c4ee", sombrero=True) + "</g></g>")
    base = POSES["arma_baja"].con(cabeza_baja=6)
    niko = Actor(NIKO, base, Vista(giro=14, picado=22), "tristeza", (0.0, -0.3), borde="#cfe0ff", luz=1,
                 claves=[(0.4, {}), (1.5, {"pose": POSES["de_pie"].con(cabeza_baja=18, cabeza_ladeo=-8, torso=8,
                                                                      mano_b="pistola"), "mirada": (0.0, 0.6)})])
    return Plano(uid, dur, escenarios.Capas("".join(f_), fantasmas, ""), actores=[(niko, Encuadre(512, 1170, 0.7))],
                 mover=_entra(0, 0, -40, dur, 0.7),
                 atmosfera=atm.lluvia(9, 100, 34, 2, 0.34, 1300) + atm.salpicaduras(9, 900, 1400),
                 vineta=0.74, foco=(512, 900), t_foto=1.5)


def S021():
    """Subjetivo: la pistola es del que mira y Darko espera de rodillas."""
    uid, dur = "S021", DUR["S021"]
    escena = escenarios.desenfocar(escenarios.callejon(uid, hz=620, semilla=15), uid, 4)
    ruega = RODILLAS.con(brazo_a=((12, 14), (-30, 58)), brazo_b=((12, 14), (-30, 58)), cabeza_baja=16)
    alza = RODILLAS.con(brazo_a=((20, 34), (-36, 92)), brazo_b=((20, 34), (-36, 92)), mano_a="abierta",
                        mano_b="abierta", cabeza_baja=-14, cabeza_ladeo=8)
    d = Actor(DARKO, ruega, Vista(giro=-8, picado=20), "tristeza", (0.0, 0.6), borde="#ff5d8a", luz=-1,
              parpadeos=(0.5, 2.9), claves=[(0.5, {}), (1.4, {"pose": alza, "mirada": (0.0, -0.7)}),
                                            (2.6, {}), (3.1, {"pose": alza.con(cabeza_ladeo=-7), "expresion": "miedo"})])
    enc = Encuadre(470, 1220, 1.22)
    # la misma mano de S019, girada para apuntar al fondo desde el borde de quien mira
    mano = f'<g transform="translate(790 1130) rotate(44) scale(0.82) translate(-650 -840)">{mano_con_pistola()}</g>'
    pulso = ciclo("translate", ["0 0", "5 -4", "-4 3", "3 4", "0 0"], 0.7)
    mano = f'<g>{_entra(0, 160, 260, dur, 0.55)}<g>{pulso}{mano}</g></g>'
    return Plano(uid, dur, escena, actores=[(d, enc), (mano, None)],
                 atmosfera=atm.lluvia(3, 110, 30, 2, 0.3, 1300) + atm.salpicaduras(21, 1180, 1500)
                 + atm.lluvia(8, 30, 90, 4, 0.36, 2300),
                 rotulos=[rotulo("TÚ DECIDES", 310, 100, caja="#d8343f", t=1.6)],
                 vineta=0.72, foco=(490, 700), t_foto=2.3)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ============================================================= hojas reparto

def _hoja_personaje(uid):
    fondo = (f'<rect x="-160" y="-160" width="{W + 320}" height="{H + 320}" fill="#eef0f4"/>'
             f'<ellipse cx="512" cy="1262" rx="{360 if uid == "soldados" else 220}" ry="34" fill="#cfd3dc"/>')
    pose = POSES["de_pie"]
    if uid == "soldados":
        actores = []
        for p, x, y, s, giro in ((SOLDADOS[1], 250, 1210, 1.0, 22), (SOLDADOS[2], 784, 1210, 1.0, -22),
                                 (SOLDADOS[0], 512, 1270, 1.15, 0)):
            a = Actor(p, FUSIL.con(cabeza_baja=0), Vista(giro=giro), "determinacion", parpadeos=())
            enc = Encuadre(x, y, s)
            actores += [(a, enc), (fusil(enc, a.esqueleto()), None)]
    else:
        p, expr, giro = {"niko": (NIKO, "determinacion", 14), "roman": (ROMAN, "feliz", -12),
                         "florian": (FLORIAN, "neutral", 14), "darko": (DARKO, "tristeza", -14)}[uid]
        actores = [(Actor(p, pose, Vista(giro=giro), expr, parpadeos=()), Encuadre(512, 1250, 1.3))]
    return Plano(uid, 2.0, escenarios.Capas(fondo, "", ""), actores=actores, camara=0, vineta=0.0, t_foto=0.01)


HOJAS = ("niko", "roman", "florian", "darko", "soldados")


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in HOJAS]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    SALIDA.mkdir(parents=True, exist_ok=True)
    with render.Navegador() as nav, tempfile.TemporaryDirectory() as tmp:
        for uid in hojas:
            svg = Path(tmp) / f"{uid}.svg"
            svg.write_text(_hoja_personaje(uid).svg(), encoding="utf-8")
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
        render.hoja_de_contacto(hechos, SALIDA / "hoja.png", columnas=7, ancho=320)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
