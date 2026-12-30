"""
«Watch Dogs: la historia de Aiden Pearce»: 18 planos verticales y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/aiden.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/aiden.py S003 aiden      # algo suelto

Salida: data/ilustraciones/watch_dogs_la_historia_de_aiden_pearce/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
Motivos: Chicago de noche con lluvia, datos flotando, fichas de perfil sobre las
cabezas y ondas que salen del teléfono.
"""
import json
import math
import random
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, lerp, capsula,  # noqa: E402
                     transforma, anima, ciclo, ciclo_attr, escribir, LLEGA, SUAVE)
from v2.camara import Encuadre  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "watch_dogs_la_historia_de_aiden_pearce"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-05" / NOMBRE / "planos.json"
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2) for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
CIAN = "#4fd8ff"
ROJO = "#ff4350"
AMBAR = "#ffc53d"
MONO = "Menlo, 'Courier New', monospace"
FUERTE = "'Arial Black', Arial, sans-serif"


# ================================================================ reparto

AIDEN = Personaje("aiden", piel="#e6b28e", pelo=("corto", "#3b2a20"), ojos="#4f8a72", superior="abrigo",
                  color="#7a5232", interior="#2c303c", pantalon="#272c3e", zapatos="#1c1512",
                  mandibula="cuadrada", corpulencia=1.06, barba="sombra",
                  accesorios=("gorra_a", "panuelo", "gabardina"))
LENA = Personaje("lena", piel="#f5cbab", pelo=("raya", "#6f4326"), ojos="#4f8a72", superior="camiseta",
                 color="#f0b13c", pantalon="#4a5890", zapatos="#a8323c", mandibula="redonda",
                 corpulencia=0.72, accesorios=("coletas", "vestido", "pestanas"))
NICKY = Personaje("nicky", piel="#f0c3a2", pelo=("melena", "#7a4a2a"), ojos="#4f8a72", superior="abrigo",
                  color="#8a3656", interior="#ecdfcd", pantalon="#34405c", zapatos="#2a1a16",
                  mandibula="fina", corpulencia=0.86, accesorios=("pestanas",))
MAURICE = Personaje("maurice", piel="#c9936f", pelo=("engominado", "#17100e"), ojos="#3a2416", superior="cuero",
                    color="#2b2831", interior="#9a3b34", pantalon="#3a3d4c", zapatos="#141014",
                    mandibula="fina", corpulencia=0.96, barba="perilla", accesorios=("ojeras",))
QUINN = Personaje("quinn", piel="#eec3ab", pelo=("raya", "#e4e2dc"), ojos="#5c8fb0", superior="traje",
                  color="#21453a", interior="#efe9da", corbata="#c29a3a", pantalon="#1b352e",
                  zapatos="#1c110c", mandibula="redonda", corpulencia=1.02, accesorios=("arrugas",))
DAMIEN = Personaje("damien", piel="#e8b595", pelo=("puntas", "#b4602a"), ojos="#566a2c", superior="militar",
                   color="#4f5f3c", interior="#20202a", pantalon="#33313c", zapatos="#1a1614",
                   mandibula="cuadrada", corpulencia=1.0, barba="completa", accesorios=("gafas",))
POLICIA = Personaje("policia", piel="#d8a785", pelo=("corto", "#3a2a1e"), superior="militar", color="#2b4274",
                    interior="#8fa6d8", pantalon="#1f2c4c", corpulencia=1.12, accesorios=("gorra_poli",))
ALCALDE = Personaje("alcalde", piel="#efc4a4", pelo=("calvo", "#9a8f86"), superior="traje", color="#4a4e62",
                    interior="#f2efe6", corbata="#b02a36", pantalon="#3a3e50", mandibula="redonda",
                    corpulencia=1.2, accesorios=("banda",))
REPARTO = {"aiden": AIDEN, "lena": LENA, "nicky": NICKY, "maurice": MAURICE, "quinn": QUINN, "damien": DAMIEN}


# ---------------------------------------------------------------- rasgos propios

_accesorios_base, _pelo_detras_base = cara._accesorios, cara.pelo_detras
_torso_base, _brazo_base = rig._torso, rig._brazo


def _panuelo(p, psi, o):
    """Pañuelo que tapa nariz y boca, ceñido a la mandíbula, con pico sobre el pecho."""
    sil = cara.silueta(psi, p.mandibula)
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    vis = 1 if c > -0.3 else 0
    izq = lerp(sil[12], sil[11], 0.55)
    bajo = [(x * 1.06, y * 1.05 + 2) for x, y in sil[4:12]]
    der = bajo[0]
    izq = (izq[0] * 1.06, max(20, izq[1]))
    d = (f"M {f(izq[0])} {f(izq[1])} Q {f((izq[0] + cx) / 2)} 30 {f(cx - 14)} 27 "
         f"Q {f(cx)} 20 {f(cx + 14)} 27 Q {f((der[0] + cx) / 2)} 30 {f(der[0])} {f(der[1])} "
         + " ".join(f"L {f(x)} {f(y)}" for x, y in bajo[1:]) + " Z")
    pico = (f"M {f(cx * .5 - 74)} 86 Q {f(cx * .6 - 34)} 130 {f(cx * .7)} 164 "
            f"Q {f(cx * .6 + 34)} 130 {f(cx * .5 + 74)} 86 Z")
    pliegues = (f"M {f(cx - 62)} 56 Q {f(cx)} 74 {f(cx + 62)} 54 M {f(cx - 42)} 84 Q {f(cx + 4)} 100 "
                f"{f(cx + 46)} 80 M {f(cx * .7 - 16)} 122 Q {f(cx * .7)} 136 {f(cx * .7 + 20)} 120")
    rombos = "".join(f"M {f(cx + dx)} {y - 7} l 7 7 l -7 7 l -7 -7 Z "
                     for dx, y in ((-44, 72), (-14, 52), (22, 82), (48, 62), (-6, 112)))
    return G(N("path", d=pico, fill="#232c44", stroke=TINTA, stroke_width=o, stroke_linejoin="round",
               opacity=vis),
             N("path", d=d, fill="#2f3a58", stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round",
               opacity=vis),
             N("path", d=rombos, fill="#8fa6cc", opacity=0.55 * vis),
             N("path", d=pliegues, fill="none", stroke="#161c30", stroke_width=o * 0.8,
               stroke_linecap="round", opacity=vis),
             N("path", d=f"M {f(cx - 70)} 34 Q {f(cx - 30)} 44 {f(cx - 8)} 33", fill="none", stroke="#6d7fa8",
               stroke_width=o * 0.7, stroke_linecap="round", opacity=vis))


def _gorra(psi, o):
    s, c = math.sin(psi), math.cos(psi)
    vis = 1 if c > -0.3 else 0
    return G(
        N("path", d="M -109 -50 C -116 -108 -76 -143 0 -144 C 76 -143 116 -108 109 -50 Q 0 -78 -109 -50 Z",
          fill="#27334f", stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
        N("path", d=f"M {f(40 * s)} -142 Q {f(70 * s - 34)} -110 {f(80 * s - 46)} -68 M {f(40 * s)} -142 "
                    f"Q {f(70 * s + 34)} -110 {f(80 * s + 46)} -68", fill="none", stroke="#3f5078",
          stroke_width=o * 0.7),
        N("circle", cx=40 * s, cy=-143, r=8, fill="#3f5078", stroke=TINTA, stroke_width=o * 0.5),
        N("path", d=f"M {f(-82 + 62 * s)} -62 Q {f(118 * s)} -86 {f(82 + 62 * s)} -62 "
                    f"Q {f(118 * s)} -34 {f(-82 + 62 * s)} -62 Z", fill="#161d31", stroke=TINTA,
          stroke_width=o * 1.1, stroke_linejoin="round", opacity=vis))


def _nuca(p, psi, o):
    """Pelo de la nuca y nudo del pañuelo, que solo se ven de espaldas."""
    s = math.sin(psi)
    vis = 1 if math.cos(psi) < -0.3 else 0
    x = -30 * s
    return G(N("path", d=f"M -100 -52 Q {f(x)} -82 100 -52 Q 98 20 70 58 Q {f(x)} 92 -70 58 Q -98 20 -100 -52 Z",
               fill=p.pelo[1], stroke=TINTA, stroke_width=o, opacity=vis),
             N("path", d=f"M {f(x - 92)} 40 Q {f(x)} 76 {f(x + 92)} 40 L {f(x + 84)} 68 Q {f(x)} 104 {f(x - 84)} 68 Z "
                         f"M {f(x - 6)} 82 l -30 44 l 26 -8 Z M {f(x + 6)} 82 l 34 40 l -28 -6 Z",
               fill="#2f3a58", stroke=TINTA, stroke_width=o * 0.8, stroke_linejoin="round", opacity=vis))


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    out = [_accesorios_base(p, psi, o)]
    sube = next((a for a in ac if a.startswith("sube:")), None)
    if sube:                                  # el pañuelo sube: el gesto de «ponerse la máscara»
        dur, t0, t1 = (float(x) for x in sube[5:].split(","))
        pa = _panuelo(p, psi, o)
        pa.extra = transforma("translate", [0, t0, t1], ["0 86", "0 86", "0 0"], dur, SUAVE)
        out.append(pa)
    elif "panuelo" in ac:
        out.append(_panuelo(p, psi, o))
    if "gorra_a" in ac:
        out.append(_nuca(p, psi, o))
        out.append(_gorra(psi, o))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            out.append(N("path", d=f"M {f(x + lado * 22 * k)} -15 l {f(lado * 12 * k)} -9 "
                                   f"M {f(x + lado * 15 * k)} -23 l {f(lado * 8 * k)} -10", fill="none",
                         stroke=TINTA, stroke_width=o * 0.75, stroke_linecap="round", opacity=vis))
    if "coletas" in ac:                       # flequillo y lazos
        for lado in (-1, 1):
            x, y = lado * 100 - 40 * s, -42
            out.append(N("path", d=f"M {f(x)} {y} l {lado * 30} -18 l -4 34 Z M {f(x)} {y} l {-lado * 22} -22 "
                                   f"l -2 34 Z", fill="#e8455c", stroke=TINTA, stroke_width=o * 0.7,
                         stroke_linejoin="round"))
            out.append(N("circle", cx=x, cy=y, r=10, fill="#ff6a7c", stroke=TINTA, stroke_width=o * 0.6))
    if "arrugas" in ac:
        out.append(N("path", d=f"M {f(cx - 40)} -62 Q {f(cx)} -72 {f(cx + 40)} -62 M {f(cx - 28)} 34 "
                               f"Q {f(cx - 46)} 48 {f(cx - 46)} 70 M {f(cx + 28)} 34 Q {f(cx + 46)} 48 "
                               f"{f(cx + 46)} 70 M {f(cx - 68)} 10 l 14 8 M {f(cx + 68)} 10 l -14 8 "
                               f"M {f(cx - 40)} 22 q 14 8 28 0 M {f(cx + 12)} 22 q 14 8 28 0",
                     fill="none", stroke=oscuro(p.piel, 0.38), stroke_width=o * 0.6,
                     stroke_linecap="round", opacity=frente))
    if "gorra_poli" in ac:
        out += [N("path", d="M -112 -48 C -120 -156 120 -156 112 -48 Q 0 -70 -112 -48 Z", fill="#26406e",
                  stroke=TINTA, stroke_width=o * 1.2),
                N("path", d=f"M {f(-76 + 70 * s)} -56 Q {f(130 * s)} -72 {f(76 + 70 * s)} -56 "
                            f"Q {f(110 * s)} -28 {f(-76 + 70 * s)} -56 Z", fill="#151a2c", stroke=TINTA,
                  stroke_width=o),
                N("circle", cx=90 * s, cy=-102, r=17, fill="#f0c23b", stroke=TINTA, stroke_width=o * 0.6)]
    return G(*out)


def _pelo_detras(p, psi):
    s = math.sin(psi)
    if "coletas" in p.accesorios:
        return G(*[N("path", d=f"M {f(l * 90 - 40 * s)} -52 C {f(l * 170 - 40 * s)} -66 {f(l * 166 - 40 * s)} 40 "
                              f"{f(l * 126 - 40 * s)} 74 C {f(l * 128 - 40 * s)} 30 {f(l * 92 - 40 * s)} 10 "
                              f"{f(l * 90 - 40 * s)} -52 Z", fill=p.pelo[1], stroke=TINTA, stroke_width=7,
                     stroke_linejoin="round") for l in (-1, 1)])
    return _pelo_detras_base(p, psi)


def _torso(esq, uid, o, luz):
    base = _torso_base(esq, uid, o, luz)
    p, ac = esq.p, esq.p.accesorios
    a = p.corpulencia
    frente = math.cos(math.radians(esq.vista.giro)) > -0.1
    fuera = []

    def poli(pts, color, ancho=1.3):
        q = [esq.xy(esq._torso((x * a, h, z))) for x, h, z in pts]
        return N("path", d="M " + " L ".join(f"{f(x)} {f(y)}" for x, y in q) + " Z", fill=color,
                 stroke=TINTA, stroke_width=o * ancho, stroke_linejoin="round")

    if "gabardina" in ac:
        if frente:            # abierta por delante: dos faldones y cuello alzado
            for s in (-1, 1):
                fuera.append(poli([(s * 4, 6, 44), (s * 66, 16, 26), (s * 106, -186, 22), (s * 62, -198, 40),
                                   (s * 26, -182, 46)], p.color if s < 0 else oscuro(p.color, 0.14)))
                fuera.append(poli([(s * 26, 204, 24), (s * 66, 214, 14), (s * 78, 168, 34), (s * 30, 158, 48)],
                                  claro(p.color, 0.12), 1.1))
            fuera.append(rig._trazo(esq, [(8, -1.45), (2, 0), (8, 1.45)], "#3a2416", 17))
            q, v = rig._punto_torso(esq, 3, 0.0, 1.08)
            fuera.append(N("rect", x=q[0] - 13, y=q[1] - 11, width=26, height=22, rx=5, fill="#c9a35a",
                           stroke=TINTA, stroke_width=o * 0.6, opacity=v))
        else:
            fuera.append(poli([(-66, 18, -26), (66, 18, -26), (108, -192, -26), (0, -200, -40),
                               (-108, -192, -26)], p.color))
            fuera.append(poli([(-56, 208, -20), (0, 196, -46), (56, 208, -20), (40, 232, -10), (-40, 232, -10)],
                              claro(p.color, 0.1), 1.1))
            fuera.append(rig._trazo(esq, [(12, 1.7), (6, math.pi), (12, 4.6)], "#3a2416", 17))
            q = [esq.xy(esq._torso((0, h, -42))) for h in (-8, -190)]
            fuera.append(N("path", d=f"M {f(q[0][0])} {f(q[0][1])} L {f(q[1][0])} {f(q[1][1])}", fill="none",
                           stroke=oscuro(p.color, 0.45), stroke_width=o))
    if "vestido" in ac:
        fuera.append(poli([(-60, 36, 34), (60, 36, 34), (110, -120, 26), (0, -138, 46), (-110, -120, 26)],
                          p.color))
    if "banda" in ac:
        fuera.append(rig._trazo(esq, [(188, -1.0), (100, -0.1), (6, 0.9)], "#d8303c", 26))
        fuera.append(rig._trazo(esq, [(188, -1.0), (100, -0.1), (6, 0.9)], "#f4d26a", 6))
    return G(base, *fuera)


def _brazo(esq, n, o, luz):
    base = _brazo_base(esq, n, o, luz)
    if esq.pose.objeto == "telefono" and n == "b":
        for hijo in base.hijos:               # la pantalla del móvil, encendida
            if "_t" in hijo.a and hijo.a["_t"][0] == "translate" and hijo.hijos:
                funda = hijo.hijos[0].hijos[0]
                funda.a["fill"] = "#8ff0ff"
                funda.a["stroke-width"] = o * 1.6
    return base


cara._accesorios, cara.pelo_detras = _accesorios, _pelo_detras
rig._torso, rig._brazo = _torso, _brazo


# ---------------------------------------------------------------- poses y gestos

DE_PIE = POSES["de_pie"]
FIRME = POSES["decidido"]
# el teléfono a la altura del pecho
MOVIL = DE_PIE.con(brazo_b=((14, 20), (-24, 112)), mano_b="sujeta", objeto="telefono", cabeza_baja=6)
# el teléfono en alto, para lanzar la orden
ALTO = DE_PIE.con(brazo_b=((46, 34), (70, 118)), mano_b="sujeta", objeto="telefono",
                  pierna_a=((10, 0), (7, 0)), pierna_b=((10, 0), (7, 0)))

FRIO = Expresion(ceja_int=6, ceja_ext=-10, ceja_arco=9, parpado=0.46, parpado_ang=0.14, parpado_inf=0.26,
                 pupila=0.75, boca_ancho=36, comisura_a=-6, comisura_b=-14)
DUELO = Expresion(ceja_int=-14, ceja_ext=8, ceja_arco=2, parpado=0.34, parpado_ang=-0.28, lagrima=0)
ACERO = Expresion(ceja_int=14, ceja_ext=-8, ceja_arco=2, parpado=0.3, parpado_ang=0.3, parpado_inf=0.2,
                  ceno=1)


def A(p, pose=DE_PIE, giro=0, expr="neutral", claves=(), mirada=(0, 0), pasos=2, picado=0, **k):
    """Actor con los gestos en pocos tramos, para que el SVG pese poco."""
    k.setdefault("parpadeos", (1.5, 3.4))
    actor = Actor(p, pose, Vista(giro=giro, picado=picado), expr, mirada, claves=list(claves), **k)
    base = rig.Actor.fotogramas_clave
    actor.fotogramas_clave = lambda _=pasos: base(actor, pasos)
    return actor


def cabeza_en(actor, x, y, s):
    m = actor.esqueleto().marca("cabeza")
    return Encuadre(x - m[0] * s, y - m[1] * s, s)


def marca(actor, enc, nombre):
    return enc.punto(actor.esqueleto().marca(nombre))


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True, fase=0.0):
    """Un personaje sin gesto (figurantes, fotos y hojas)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira, fase)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def busto(p, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0)):
    """Figurante encuadrado por la cabeza, para fotos y pantallas."""
    m = rig.Esqueleto(p, DE_PIE, Vista(giro=giro)).marca("cabeza")
    return figura(p, DE_PIE, x - m[0] * s, y - m[1] * s, s, uid, giro, expr, mirada=mirada, respira=False)


def recorte(uid, x, y, w, h, contenido, rx=0):
    return (f'<clipPath id="{uid}"><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}"/></clipPath>'
            f'<g clip-path="url(#{uid})">{contenido}</g>')


# ---------------------------------------------------------------- utilidades de escena

def entra(dur, dx, dy, t=0.55):
    return transforma("translate", [0, t], [f"{dx} {dy}", "0 0"], dur, LLEGA)


def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, [str(v) for v in valores], dur,
                   f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas) + "</g>")


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.2):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def brota(x, y, svg, t, dur):
    return aparece(zoom(svg, x, y, [0, t, t + 0.35], [0.4, 0.4, 1], dur), t, 0.2)


def flota(svg, amp=10, per=2.6, fase=0.0):
    return f'<g>{ciclo("translate", ["0 0", f"0 {-amp}", "0 0"], per, fase)}{svg}</g>'


def destello(t, color="#dff6ff", op=0.6, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def sombra(x, y, rx, op=0.4):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#03050c" opacity="{op}"/>'


def texto(x, y, t, tam, color="#ffffff", fuente=FUERTE, ancla="middle", op=1, borde=0, ancho=0):
    b = f' stroke="{TINTA}" stroke-width="{f(borde)}" stroke-linejoin="round" paint-order="stroke"' if borde else ""
    o = f' opacity="{op}"' if op != 1 else ""
    a = f' textLength="{f(ancho)}" lengthAdjust="spacingAndGlyphs"' if ancho else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="{fuente}" font-size="{f(tam)}" '
            f'fill="{color}"{b}{o}{a}>{t}</text>')


def circulo(x, y, rad, color, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{color}"{b} opacity="{f(op)}">{extra}</circle>'


def lluvia(semilla, fuerte=1.0):
    return (atm.lluvia(semilla, int(80 * fuerte), 34, 2, 0.3, 1500) +
            atm.lluvia(semilla + 1, int(34 * fuerte), 70, 4, 0.42, 2100))


def ondas(x, y, t, color=CIAN, rmax=220, n=3, per=1.4, ancho=9):
    """Órdenes que salen del teléfono."""
    out = ""
    for i in range(n):
        b = t + per * i / n
        out += (f'<circle cx="{f(x)}" cy="{f(y)}" r="20" fill="none" stroke="{color}" stroke-width="{ancho}" opacity="0">'
                f'<animate attributeName="r" begin="{f(b)}s" dur="{f(per)}s" repeatCount="indefinite" '
                f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="20;{rmax}"/>'
                f'<animate attributeName="opacity" begin="{f(b)}s" dur="{f(per)}s" repeatCount="indefinite" '
                f'keyTimes="0;0.12;1" values="0;0.95;0"/></circle>')
    return out


def cable(x1, y1, x2, y2, t, dur, color=CIAN, ancho=5, curva=-90):
    """Línea de datos que se traza y deja un pulso corriendo."""
    d = f"M {f(x1)} {f(y1)} Q {f((x1 + x2) / 2)} {f((y1 + y2) / 2 + curva)} {f(x2)} {f(y2)}"
    largo = math.hypot(x2 - x1, y2 - y1) + abs(curva)
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" opacity="0.6" '
            f'stroke-dasharray="{f(largo)}" stroke-dashoffset="{f(largo)}">'
            f'<animate attributeName="stroke-dashoffset" begin="{f(t)}s" dur="0.5s" fill="freeze" calcMode="spline" '
            f'keyTimes="0;1" keySplines="{LLEGA}" values="{f(largo)};0"/></path>'
            + aparece(f'<path d="{d}" fill="none" stroke="#e8fbff" stroke-width="{ancho + 3}" stroke-linecap="round" '
                      f'stroke-dasharray="4 {f(largo / 2)}"><animate attributeName="stroke-dashoffset" dur="1.1s" '
                      f'repeatCount="indefinite" values="{f(largo / 2 + 4)};0"/></path>', t + 0.3, 0.1))


def icono(tipo, x, y, s=1.0, color=CIAN):
    """Iconos de línea: tel, cam, semaforo, candado, wifi, dinero, persona."""
    d = {
        "tel": "M -13 -24 H 13 Q 18 -24 18 -19 V 19 Q 18 24 13 24 H -13 Q -18 24 -18 19 V -19 Q -18 -24 -13 -24 Z M -5 16 H 5",
        "cam": "M -24 -14 H 10 V 14 H -24 Z M 10 -4 L 26 -14 V 14 L 10 4",
        "semaforo": "M -12 -26 H 12 V 26 H -12 Z M -3 -15 h 6 M -3 0 h 6 M -3 15 h 6",
        "candado": "M -18 -2 H 18 V 24 H -18 Z M -11 -2 V -12 C -11 -28 11 -28 11 -12 V -2",
        "wifi": "M -26 -8 Q 0 -30 26 -8 M -17 3 Q 0 -12 17 3 M -8 13 Q 0 6 8 13 M 0 22 h 0.1",
        "dinero": "M 11 -15 C -2 -24 -16 -16 -10 -6 C -4 2 14 0 14 11 C 14 22 -4 24 -13 15 M 0 -28 V 28",
        "persona": "M 0 -24 a 11 11 0 1 0 0.1 0 M -20 24 C -20 -4 20 -4 20 24",
    }[tipo]
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><path d="{d}" fill="none" stroke="{color}" '
            f'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>')


def datos(semilla, n=12, y0=230, y1=900, op=0.75):
    """El motivo: iconos, puntos y hebras de datos flotando sobre la ciudad."""
    rnd = random.Random(semilla)
    tipos = ("tel", "cam", "semaforo", "candado", "wifi", "dinero", "persona")
    out, red = "", []
    for i in range(n):
        x = 90 + (i * 331 + rnd.uniform(0, 120)) % 860
        y = y0 + (i + rnd.random()) * (y1 - y0) / n
        red.append((x, y))
        s = rnd.uniform(0.55, 0.95)
        out += flota(circulo(x, y, 30 * s, "#0b2a4a", 0, 0.65) + icono(tipos[(i + semilla) % 7], x, y, s * 0.75),
                     rnd.uniform(10, 22), rnd.uniform(2.2, 3.6), rnd.uniform(0, 3))
    d = "".join(f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])} " for a, b in zip(red, red[1:]))
    hebras = (f'<path d="{d}" fill="none" stroke="{CIAN}" stroke-width="2" stroke-dasharray="3 14" opacity="0.6">'
              f'<animate attributeName="stroke-dashoffset" dur="1.4s" repeatCount="indefinite" values="34;0"/></path>')
    barras = "".join(f"M {f(rnd.uniform(60, 960))} {f(rnd.uniform(y0, y1))} h {rnd.randint(20, 70)} " for _ in range(22))
    hebras += (f'<g><path d="{barras}" stroke="{CIAN}" stroke-width="4" opacity="0.4"/>'
               f'{ciclo("translate", ["0 0", "26 0", "0 0"], 3.1)}</g>')
    return f'<g opacity="{op}">{hebras}{out}</g>'


def ficha(x, y, nombre, dato, color=CIAN, t=0.4, dur=4.0, hacia=None, w=380):
    """Etiqueta de perfil sobre la cabeza: (x, y) es su centro."""
    h = 116
    x0, y0 = x - w / 2, y - h / 2
    linea = ""
    if hacia:
        linea = aparece(p_(f"M {f(x)} {f(y + h / 2)} L {f(hacia[0])} {f(hacia[1])}", borde=5, color=color)
                        + circulo(hacia[0], hacia[1], 9, color), t + 0.25)
    cuerpo = (r(x0, y0, w, h, "#071a33", rx=10, op=0.92)
              + p_(f"M {f(x0)} {f(y0 + 30)} V {f(y0)} H {f(x0 + 40)} M {f(x0 + w - 40)} {f(y0 + h)} H {f(x0 + w)} V {f(y0 + h - 30)}",
                   borde=7, color=color)
              + r(x0, y0, w, h, "none", rx=10) + p_(f"M {f(x0 + 6)} {f(y0)} H {f(x0 + w - 6)}", borde=3, color=color)
              + circulo(x0 + 56, y, 34, color, 0, 0.25) + icono("persona", x0 + 56, y + 2, 1.0, color)
              + texto(x0 + 104, y - 6, nombre, 40, "#ffffff", ancla="start",
                      ancho=min(w - 122, len(nombre) * 30))
              + texto(x0 + 104, y + 36, dato, 30, color, MONO, "start", ancho=min(w - 122, len(dato) * 18)))
    return linea + brota(x, y, flota(cuerpo, 6, 2.4), t, dur)


# ---------------------------------------------------------------- Chicago

def _ventanas(rnd, x, y, w, h, densidad):
    d = ""
    for wy in range(int(y) + 16, int(y + h) - 12, 26):
        for wx in range(int(x) + 10, int(x + w) - 14, 19):
            if rnd.random() < densidad:
                d += f"M{wx} {wy}h8v12h-8z"
    return d


def skyline(semilla, base, hmin, hmax, color, luz="#ffd77a", densidad=0.3, ancho=(60, 130), borde=0,
            barrios=1):
    """-> (siluetas, [ventanas de cada barrio]): así cada barrio se apaga por separado."""
    rnd = random.Random(semilla)
    casas, luces = "", [""] * barrios
    x = -140
    while x < W + 140:
        w, h = rnd.randint(*ancho), rnd.randint(hmin, hmax)
        y = base - h
        casas += f"M{x} {base + 6}V{y}h{w}V{base + 6}Z"
        if rnd.random() < 0.35:
            casas += f"M{x + w // 4} {y}v-22h{w // 2}v22Z"
        i = min(barrios - 1, max(0, int((x + w / 2) / W * barrios)))
        luces[i] += _ventanas(rnd, x, y, w, h, densidad)
        x += w + rnd.randint(-8, 6)
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return (f'<path d="{casas}" fill="{color}"{b}/>',
            [f'<path d="{d or "M0 0"}" fill="{luz}" opacity="0.85"/>' for d in luces])


def torre_negra(x, base, alto, color="#10162c"):
    """Rascacielos escalonado con dos antenas."""
    a = alto
    d = (f"M {x - 90} {base} V {base - a * .6} H {x - 58} V {base - a * .8} H {x - 30} V {base - a} "
         f"H {x + 32} V {base - a * .84} H {x + 62} V {base - a * .66} H {x + 90} V {base} Z")
    luces = "".join(f"M {x - 72} {y}h 144" for y in range(int(base - a * .56), int(base - 30), 30))
    antenas = p_(f"M {x - 16} {base - a} v -92 M {x + 18} {base - a} v -116", borde=6, color="#c9d6ee")
    return (p_(d, color, 5) + p_(luces, borde=5, color="#8fc8ff", op=0.35) + antenas
            + circulo(x + 18, base - a - 118, 7, ROJO, extra=ciclo_attr("opacity", [1, 0.1, 1], 1.2)))


def torre_cruces(x, base, alto, color="#141c36"):
    """La torre que se estrecha, con sus riostras en aspa."""
    a, w0, w1 = alto, 78, 46
    d = f"M {x - w0} {base} L {x - w1} {base - a} H {x + w1} L {x + w0} {base} Z"
    aspas = ""
    for i in range(4):
        y0, y1 = base - a * i / 4, base - a * (i + 1) / 4
        k0, k1 = w0 + (w1 - w0) * i / 4, w0 + (w1 - w0) * (i + 1) / 4
        aspas += f"M {x - k0} {y0} L {x + k1} {y1} M {x + k0} {y0} L {x - k1} {y1} M {x - k1} {y1} H {x + k1} "
    return (p_(d, color, 5) + p_(aspas, borde=5, color="#7fa6d8", op=0.55)
            + p_(f"M {x - 18} {base - a} v -70 M {x + 18} {base - a} v -70", borde=5, color="#c9d6ee"))


def puente(x0, x1, y, ang, t, dur, color="#8a3f3a"):
    """Puente levadizo de dos hojas que se abren entre sus casetas."""
    medio = (x0 + x1) / 2
    out = ""
    for piv, fin, s in ((x0, medio - 4, -1), (x1, medio + 4, 1)):
        largo = fin - piv
        celosia = "".join(f"M {f(piv + largo * i / 5)} {y} l {f(largo / 10)} -52 l {f(largo / 10)} 52 " for i in range(5))
        hoja = (p_(celosia, borde=13) + p_(celosia, borde=7, color=color)
                + p_(f"M {piv} {y - 52} H {f(fin)}", borde=13) + p_(f"M {piv} {y - 52} H {f(fin)}", borde=7, color=color)
                + r(min(piv, fin), y - 4, abs(largo), 26, color, 6))
        giro = transforma("rotate", [0, t, t + 1.5], [f"0 {piv} {y}", f"0 {piv} {y}", f"{s * ang} {piv} {y}"],
                          dur, SUAVE)
        out += f"<g>{giro}{hoja}</g>"
    for x in (x0 - 34, x1 + 34):
        out += (r(x - 34, y - 130, 68, 190, "#3b3550", 6) + p_(f"M {x - 42} {y - 130} L {x} {y - 178} L {x + 42} {y - 130} Z", "#2a2440", 6)
                + r(x - 14, y - 108, 28, 40, AMBAR, 5) + r(x - 14, y - 40, 28, 40, "#20304a", 5))
    return out


def agua(semilla, y0, y1, color="#071027"):
    rnd = random.Random(semilla)
    out = r(-160, y0, W + 320, y1 - y0, color)
    for tono, n in (("#3f6fb8", 40), ("#ffd77a", 18), (CIAN, 14)):
        d = "".join(f"M {rnd.randint(-60, W)} {rnd.randint(int(y0) + 14, int(min(y1, H)) - 6)}h{rnd.randint(16, 90)}"
                    for _ in range(n))
        out += (f'<g><path d="{d}" stroke="{tono}" stroke-width="5" stroke-linecap="round" opacity="0.55"/>'
                f'{ciclo("translate", ["0 0", f"{rnd.randint(14, 34)} 0", "0 0"], rnd.uniform(2, 3.5))}</g>')
    return out


def cielo(uid, c1="#03040d", c2="#0c1838", c3="#23477a", y=900):
    return (esc._grad(f"{uid}cielo", [(0, c1), (0.6, c2), (1, c3)])
            + r(-160, -200, W + 320, H + 400, c3) + r(-160, -200, W + 320, y + 200, f"url(#{uid}cielo)"))


def chicago(uid, hz=900, semilla=8, rio=True, torres=True):
    lejos, l1 = skyline(semilla, hz, 180, 520, "#14234a", "#8fc8ff", 0.14, ancho=(48, 96))
    cerca, l2 = skyline(semilla + 3, hz + 30, 80, 290, "#0b1129", "#ffd77a", 0.24, ancho=(90, 170), borde=4)
    fondo = cielo(uid, y=hz) + lejos + l1[0]
    if torres:
        fondo += torre_negra(250, hz, 560) + torre_cruces(800, hz, 500)
    medio = cerca + l2[0]
    if rio:
        medio += agua(semilla, hz + 30, H + 200)
    return esc.Capas(fondo, medio, "")


def semaforo(x, y, s=1.0, cambia=1.0, dur=4.0):
    """(x, y) es el centro de la caja; pasa de rojo a verde al hackearlo."""
    cuerpo = r(-52, -130, 104, 260, "#1d2233", 8, 26)
    for i, col in enumerate((ROJO, AMBAR, "#3ff08a")):
        cy = -76 + i * 76
        cuerpo += circulo(0, cy, 30, "#31384e", 6)
        if i != 1:
            v = "1;0" if i == 0 else "0;1"
            cuerpo += (f'<g opacity="{v[0]}"><animate attributeName="opacity" dur="{f(dur)}s" fill="freeze" '
                       f'calcMode="discrete" keyTimes="0;{cambia / dur:.3f}" values="{v}"/>'
                       + circulo(0, cy, 46, col, 0, 0.28) + circulo(0, cy, 28, col, 5) + "</g>")
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{cuerpo}</g>'


def camara_cctv(x, y, s=1.0, t=0.0):
    """Cámara de vigilancia en su brazo, girando."""
    cuerpo = (r(-74, -34, 130, 66, "#d8dde8", 8, 14) + r(-88, -46, 150, 22, "#aab2c4", 7, 8)
              + circulo(66, 0, 30, "#1c2236", 7) + circulo(70, 0, 13, ROJO, 0, 1,
                                                           '<animate attributeName="opacity" dur="0.8s" '
                                                           'repeatCount="indefinite" values="1;0.2;1"/>')
              + circulo(74, -5, 4, "#ffffff"))
    gira = ciclo("rotate", [-14, 18, -14], 2.6, t)
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
            + p_("M -92 -104 V -52 L -20 -26", borde=28) + p_("M -92 -104 V -52 L -20 -26", borde=15, color="#8c95aa")
            + r(-128, -128, 72, 30, "#8c95aa", 7, 8) + f"<g>{gira}{cuerpo}</g></g>")


def coche(uid, x, y, s=1.0, color="#34456e", roto=False, voltear=False):
    """Sedán de perfil, morro a la derecha; (x, y) es el suelo bajo su centro."""
    def rueda(cx):
        return (circulo(cx, -58, 62, "#0d0c14", 8) + circulo(cx, -58, 30, "#b8bfd2", 6)
                + f'<g transform="translate({cx} -58)">' + p_("M -26 0 H 26 M 0 -26 V 26", borde=8) + "</g>")
    cuerpo = ("M -340 -58 L -344 -160 Q -338 -180 -300 -182 L -180 -192 L -116 -280 Q -106 -292 -80 -292 L 80 -292 "
              "Q 108 -290 124 -270 L 180 -192 L 320 -166 Q 356 -156 354 -120 L 346 -56 Z")
    grieta = ""
    if roto:
        grieta = p_("M 56 -236 L 30 -268 M 56 -236 L 100 -250 M 56 -236 L 76 -200 M 56 -236 L 18 -222 "
                    "M 56 -236 L 40 -198 M 34 -240 L 50 -256 L 78 -240 L 66 -216 L 40 -220 Z",
                    borde=4, color="#e8f6ff")
    esc_ = f"scale({f(-s if voltear else s)} {f(s)})"
    return (f'<g transform="translate({f(x)} {f(y)}) {esc_}">' + sombra(0, -4, 380, 0.5) + p_(cuerpo, color, 9)
            + p_("M -160 -196 L -104 -270 H -20 V -196 Z M 6 -196 V -270 H 92 L 150 -196 Z", "#17213f", 7)
            + grieta + p_("M -96 -292 Q 0 -316 96 -292", borde=10, color="#8fa6d8")
            + r(312, -148, 40, 22, "#fff2b0", 5, 8) + r(-344, -154, 26, 30, "#ff3a5c", 5, 6)
            + p_("M 352 -138 L 640 -200 L 640 -40 Z", "#ffe6a0", op=0.2)
            + rueda(-210) + rueda(214) + "</g>")


def estrella(x, y, r1, r2, n, color, borde=0, giro=0.0):
    pts = " L ".join(f"{f(x + (r1 if i % 2 == 0 else r2) * math.cos(math.pi * i / n + giro))} "
                     f"{f(y + (r1 if i % 2 == 0 else r2) * math.sin(math.pi * i / n + giro))}" for i in range(n * 2))
    return p_(f"M {pts} Z", color, borde)


def fogonazo(uid, x, y, t, rad=90):
    cuerpo = (atm.brillo(uid, x, y, rad * 2.6, rad * 2.2, "#ffb84a", 0.9)
              + estrella(x, y, rad, rad * 0.4, 8, "#ffb02e", 6) + estrella(x, y, rad * 0.55, rad * 0.26, 7, "#fff6c8"))
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="0.22s" calcMode="discrete" '
            f'keyTimes="0;0.7" values="1;0"/>{cuerpo}</g>')


def peluche(x, y, s=1.0, giro=-8):
    """El osito de Lena."""
    c, c2 = "#b9824e", "#ecd0a0"
    el = lambda cx, cy, rx, ry, col: (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" '
                                      f'stroke="{TINTA}" stroke-width="7"/>')
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({f(s)})">'
            + el(-78, 92, 42, 30, c) + el(78, 92, 42, 30, c) + el(-82, 92, 18, 17, c2) + el(82, 92, 18, 17, c2)
            + el(0, 40, 70, 74, c) + el(0, 52, 40, 46, c2)
            + el(-76, 22, 26, 44, c) + el(76, 22, 26, 44, c)
            + el(-58, -112, 30, 30, c) + el(58, -112, 30, 30, c) + el(-58, -112, 14, 14, c2) + el(58, -112, 14, 14, c2)
            + el(0, -62, 76, 66, c) + el(0, -38, 34, 27, c2)
            + circulo(-28, -76, 9, TINTA) + circulo(28, -76, 9, TINTA) + circulo(-25, -79, 3, "#ffffff")
            + circulo(31, -79, 3, "#ffffff")
            + p_("M -12 -48 Q 0 -56 12 -48 Q 6 -38 0 -38 Q -6 -38 -12 -48 Z", TINTA)
            + p_("M 0 -38 V -30 M -12 -24 Q 0 -30 12 -24", borde=5)
            + p_("M -46 -6 L 0 10 L 46 -6 L 40 22 L 0 10 L -40 22 Z", "#e8455c", 6) + circulo(0, 10, 11, "#ff6a7c", 6)
            + "</g>")


def manos_movil(uid, pantalla, x=512, y=330, w=470, h=800, dur=4.0, colgar=True):
    """Primer plano de las manos de Aiden sujetando el teléfono; `pantalla` va en coordenadas del lienzo."""
    x0 = x - w / 2
    piel = AIDEN.piel
    out = ""
    for s in (-1, 1):                  # mangas de la gabardina
        base = (x + s * 470, 1660)
        muneca = (x + s * (w / 2 + 40), y + h - 90)
        out += (p_(capsula(base, 150, muneca, 82), AIDEN.color, 12)
                + p_(capsula(lerp(muneca, base, 0.2), 108, muneca, 96), oscuro(AIDEN.color, 0.2), 9))
    out += (r(x0 - 14, y - 14, w + 28, h + 28, "#0a0d18", 10, 62) + r(x0, y, w, h, "#0c1730", 0, 50)
            + recorte(f"{uid}pan", x0, y, w, h, pantalla, 50)
            + r(x0, y, w, h, "none", 0, 50) + r(x - 70, y + 12, 140, 34, "#05070f", 0, 17))
    for s in (-1, 1):                  # dedos por delante del borde
        bx = x + s * (w / 2 + 34)
        out += p_(capsula((bx + s * 40, y + h - 70), 66, (bx, y + h - 150), 52), piel, 9)
        for i in range(3):
            yy = y + h - 330 + i * 82
            out += p_(capsula((bx + s * 34, yy + 34), 40, (x + s * (w / 2 - 22), yy), 30), piel, 8)
        out += p_(capsula((bx + s * 20, y + h + 30), 62, (x + s * (w / 2 - 90), y + h - 12), 38), piel, 9)
    return flota(out, 8, 3.0)


def foto(uid, x, y, w, h, contenido, giro=0, pie="", fondo="#f2c36a"):
    """Recuerdo en papel: marco claro, imagen recortada y pie escrito."""
    x0, y0 = -w / 2, -h / 2
    alto_pie = 76 if pie else 24
    dentro = recorte(uid, x0 + 24, y0 + 24, w - 48, h - 24 - alto_pie,
                     r(x0, y0, w, h, fondo) + contenido)
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro})">' + r(x0 + 14, y0 + 18, w, h, "#02040a", 0, 12, op=0.5)
            + r(x0, y0, w, h, "#f6f1e4", 9, 12) + dentro + r(x0 + 24, y0 + 24, w - 48, h - 24 - alto_pie, "none", 6)
            + (texto(0, y0 + h - 24, pie, 40, "#2a2440", "'Comic Sans MS', 'Marker Felt', cursive") if pie else "")
            + "</g>")


def ladrillo_callejon(uid, hz=900):
    fondo = (r(-160, -200, W + 320, H + 400, "#0a0f24")
             + esc.ladrillos(uid, -160, 120, W + 320, hz - 120, "#34304e", "#15122a", 1.1))
    medio = (r(-160, hz, W + 320, H, "#10142a", 6)
             + p_("M 90 120 V 900 M 90 300 H 250 M 90 520 H 250 M 90 740 H 250", borde=14, color="#0c0a1a")
             + r(720, hz - 190, 290, 200, "#24405a", 8, 8) + r(704, hz - 214, 322, 36, "#31566e", 7, 8))
    return esc.Capas(fondo, medio, "")


# ---------------------------------------------------------------- tamaño

def aligerar(svg):
    """Los trazados con un decimal, o enteros si aun así pesa demasiado."""
    ligero = _redondear(svg, 1)
    return ligero if len(ligero) < 390_000 else _redondear(svg, 0)


def _redondear(svg, decimales):
    def redondo(texto):
        def numero(n):
            t = f"{float(n.group()):.{decimales}f}"
            return t.removesuffix(".0") if decimales else t
        return re.sub(r"-?\d+\.\d+", numero, texto)

    svg = re.sub(r' d="[^"]*"', lambda m: redondo(m.group()), svg)
    # de las animaciones solo se tocan los `values`: redondear los tiempos los rompería
    return re.sub(r'(attributeName="d"[^>]*? values=")([^"]*)', lambda m: m.group(1) + redondo(m.group(2)), svg)


# ================================================================ planos

def S001():
    """Gancho: primer plano de Aiden bajo la lluvia; el móvil se enciende y la ciudad responde."""
    uid, dur = "S001", DUR["S001"]
    escena = chicago(uid, 1080, 8, rio=False)
    sube = DE_PIE.con(brazo_b=((24, 30), (6, 146)), mano_b="sujeta", objeto="telefono", cabeza_baja=5)
    aiden = A(AIDEN, DE_PIE.con(brazo_b=((14, 22), (-10, 90)), mano_b="sujeta", objeto="telefono", cabeza_baja=14),
              -12, ACERO, [(0.45, {"pose": sube, "expresion": "furia"}), (1.2, {"expresion": ACERO})],
              mirada=(0, 0.1), borde="#5fdcff", luz=1, pasos=3, parpadeos=(2.2,))
    enc = cabeza_en(aiden, 440, 690, 2.25)
    mx, my = marca(aiden, enc, "mano_b")
    lena = foto(uid + "f", 800, 560, 250, 300, busto(LENA, 800 - 800, 8, 0.82, uid + "le", 0, "feliz"), 9)
    return Plano(uid, dur, escena, detras=datos(3, 11, 380, 900),
                 actores=[(aiden, enc, entra(dur, 0, 70, 0.4))],
                 delante=ondas(mx, my - 30, 0.45, rmax=330) + brota(800, 560, flota(lena, 12), 1.9, dur),
                 atmosfera=destello(0.45, CIAN, 0.45) + lluvia(101), vineta=0.6, foco=(470, 650),
                 rotulos=[rotulo("AIDEN PEARCE", 300, 82, t=0.15)], t_foto=2.9)


def S002():
    """Gran general: un núcleo central sobre Chicago del que cuelga toda la ciudad."""
    uid, dur = "S002", DUR["S002"]
    lejos, l1 = skyline(21, 860, 110, 330, "#14234a", "#8fc8ff", 0.2, ancho=(46, 90))
    cerca, l2 = skyline(25, 1010, 70, 250, "#0b1129", "#ffd77a", 0.28, ancho=(90, 160), borde=4)
    fondo = cielo(uid, y=900) + lejos + l1[0] + torre_negra(300, 870, 360) + torre_cruces(752, 870, 330)
    medio = (agua(5, 860, 1010) + cerca + l2[0] + agua(9, 1010, H + 200)
             + p_("M -100 1090 H 300 M 720 1090 H 1124", borde=44) + p_("M -100 1090 H 300 M 720 1090 H 1124", borde=30, color="#33406a")
             + puente(330, 690, 1090, 16, 0.8, dur))
    nx, ny = 512, 390
    hexa = lambda k: p_("M " + " L ".join(f"{f(nx + k * math.cos(math.pi / 3 * i))} {f(ny + k * math.sin(math.pi / 3 * i))}"
                                          for i in range(6)) + " Z", "#08294a", 0)
    nodo = (atm.brillo(uid + "n", nx, ny, 300, 260, CIAN, 0.75)
            + f'<g transform="translate({nx} {ny})"><g>{ciclo("rotate", [0, 180, 360], 9, curvas="0.3 0.3 0.7 0.7")}'
            f'<circle r="150" fill="none" stroke="{CIAN}" stroke-width="7" stroke-dasharray="70 34"/></g></g>'
            + hexa(112) + p_("M " + " L ".join(f"{f(nx + 112 * math.cos(math.pi / 3 * i))} {f(ny + 112 * math.sin(math.pi / 3 * i))}"
                                               for i in range(6)) + " Z", borde=10, color=CIAN)
            + circulo(nx, ny - 8, 40, "#bff2ff", 0, 1, ciclo_attr("r", [34, 46, 34], 1.2))
            + texto(nx, ny + 62, "RED CENTRAL", 30, "#e8fbff", borde=7, ancho=196))
    destinos = ((110, 690), (300, 500), (170, 980), (430, 900), (600, 1040), (752, 530), (900, 760), (860, 1000))
    lineas = "".join(cable(nx, ny + 100, x, y, 0.15 + i * 0.14, dur, curva=-40) +
                     brota(x, y, circulo(x, y, 30, "#0b2a4a", 0, 0.95) + icono(
                         ("cam", "tel", "semaforo", "dinero", "wifi", "candado", "persona", "tel")[i], x, y, 0.85), 0.55 + i * 0.14, dur)
                     for i, (x, y) in enumerate(destinos))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=lineas + brota(nx, ny, nodo, 0.05, dur),
                 atmosfera=lluvia(202, 0.8), vineta=0.55, foco=(512, 600), t_foto=2.7)


def S003():
    """Pantalla partida en cuatro, que se encienden al nombrarlas: semáforo, cámara, cuenta y teléfono."""
    uid, dur = "S003", DUR["S003"]
    cajas = ((96, 240), (524, 240), (96, 724), (524, 724))
    w, h = 404, 464

    def panel(i, x, y, color, contenido, t, rot):
        cuerpo = (r(x, y, w, h, "#0a1530", 0, 26) + recorte(f"{uid}p{i}", x, y, w, h, contenido, 26)
                  + r(x, y, w, h, "none", 16, 26) + r(x, y, w, h, "none", 0, 26)
                  + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="none" stroke="{color}" stroke-width="8"/>'
                  + r(x + 20, y + h - 82, w - 40, 62, "#050a1a", 0, 14, op=0.9)
                  + texto(x + w / 2, y + h - 38, rot, 40, color))
        return brota(x + w / 2, y + h / 2, cuerpo, t, dur)

    x, y = cajas[0]
    a = (r(x, y, w, h, "#111d42") + p_(f"M {x + w / 2} {y + 260} V {y + h}", borde=26, color="#39435f")
         + semaforo(x + w / 2, y + 210, 1.15, 0.75, dur) + lluvia(31, 0.3))
    x, y = cajas[1]
    haz = (f'<path d="M {x + 250} {y + 176} L {x - 20} {y + 500} L {x + 330} {y + 500} Z" fill="#ff5a5a" opacity="0.2">'
           f'{ciclo_attr("opacity", [0.1, 0.3, 0.1], 1.3)}</path>')
    b = (esc.ladrillos(uid + "b", x, y, w, h, "#2c2a4a", "#141128") + haz + camara_cctv(x + 204, y + 180, 1.3))
    x, y = cajas[2]
    filas = "".join(r(x + 46, y + 196 + i * 48, 312, 34, "#16305a", 0, 8) + r(x + 62, y + 208 + i * 48, 130 + 30 * (i % 2), 10, "#8fc8ff")
                    + texto(x + 342, y + 222 + i * 48, ("+$900", "-$250", "-$4.800")[i], 26,
                            ("#5ff0a0", "#ff7a7a", "#ff7a7a")[i], MONO, "end") for i in range(3))
    c = (r(x, y, w, h, "#0e2244") + r(x + 46, y + 34, 312, 140, "#1d4f8c", 8, 18) + r(x + 70, y + 62, 58, 44, AMBAR, 5, 8)
         + texto(x + 222, y + 96, "CUENTA", 30, "#dff2ff")
         + se_va(texto(x + 202, y + 152, "$ 84.200", 46, "#ffffff", MONO), 1.9, 0.1)
         + aparece(texto(x + 202, y + 152, "$ 0", 52, "#ff7a7a", MONO), 2.0, 0.1) + filas)
    x, y = cajas[3]
    msg = "".join(brota(x + 202, y + 130 + i * 74,
                        r(x + 140, y + 100 + i * 74, 228, 60, "#e8f6ff", 5, 18) + circulo(x + 172, y + 130 + i * 74, 18, ("#ff7a9a", "#5fd08a", AMBAR)[i], 4)
                        + r(x + 202, y + 118 + i * 74, 140, 9, "#3a4a7a") + r(x + 202, y + 136 + i * 74, 96, 9, "#8a9ac0"), 2.5 + i * 0.22, dur)
                  for i in range(3))
    d = (r(x, y, w, h, "#1a1440") + r(x + 118, y + 36, 270, 340, "#0a0d18", 8, 34) + r(x + 132, y + 56, 242, 300, "#23407a", 0, 20)
         + msg + p_(capsula((x - 20, y + 420), 60, (x + 96, y + 300), 44), AIDEN.color, 8)
         + p_(capsula((x + 96, y + 300), 40, (x + 140, y + 250), 26), AIDEN.piel, 7)
         + ondas(x + 253, y + 80, 2.5, rmax=170, ancho=6))
    paneles = (panel(0, *cajas[0], ROJO, a, 0.0, "SEMÁFOROS") + panel(1, *cajas[1], "#ff9a5a", b, 0.75, "CÁMARAS")
               + panel(2, *cajas[2], "#5ff0a0", c, 1.5, "CUENTAS") + panel(3, *cajas[3], CIAN, d, 2.3, "TELÉFONOS"))
    escena = esc.Capas(r(-160, -200, W + 320, H + 400, "#050816"), datos(5, 14, 180, 1400, 0.35), "")
    return Plano(uid, dur, escena, detras=paneles, atmosfera=lluvia(303, 0.4), vineta=0.45, camara=0, t_foto=3.4)


def S004():
    """Americano: Aiden junto a un cajero; el dinero sale volando hacia su móvil."""
    uid, dur = "S004", DUR["S004"]
    lejos, l1 = skyline(41, 800, 240, 600, "#14234a", "#8fc8ff", 0.16, ancho=(80, 150))
    fondo = cielo(uid, y=800) + lejos + l1[0]
    medio = (r(-160, 800, W + 320, H, "#141a34", 6) + p_("M -100 900 H 1150", borde=8, color="#2f3c66")
             + atm.brillo(uid + "g", 800, 700, 340, 420, CIAN, 0.4))
    cajero = f'<g transform="translate(-30 0)">' + (r(668, 450, 290, 790, "#2a4a7a", 10, 22) + r(694, 484, 238, 84, "#123054", 7, 10) + texto(813, 542, "CAJERO", 42, "#bfeaff")
              + r(700, 600, 226, 190, "#061a30", 8, 12)
              + texto(813, 668, "SALDO", 30, CIAN, MONO)
              + se_va(texto(813, 740, "$9.800", 46, "#ffffff", MONO), 1.5, 0.1)
              + aparece(texto(813, 740, "$0", 58, "#ff6a6a", MONO), 1.6, 0.1)
              + r(720, 830, 186, 70, "#8fa0c4", 6, 8) + "".join(r(734 + i * 56, 842 + j * 26, 40, 18, "#2a3050", 3, 4)
                                                             for i in range(3) for j in range(2))
              + r(716, 940, 194, 30, "#05101e", 6, 8)) + "</g>"
    aiden = A(AIDEN, MOVIL, 38, ACERO, [(0.5, {}), (1.0, {"pose": MOVIL.con(brazo_b=((20, 40), (0, 100)), cabeza_baja=2, cabeza_giro=10),
                                                   "expresion": "determinacion"})],
              mirada=(0.5, 0.35), borde="#6fe0ff", luz=1)
    enc = cabeza_en(aiden, 330, 480, 1.34)
    mx, my = marca(aiden, enc, "mano_b")
    billetes = ""
    for i in range(7):
        t = 0.6 + i * 0.3
        x0, y0 = 760, 940
        b = (r(-46, -24, 92, 48, "#6fd08a", 5, 8) + circulo(0, 0, 15, "#d8ffe0", 3) + texto(0, 8, "$", 24, "#1f6a3a"))
        billetes += (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="0.9s" keyTimes="0;0.1;0.85;1" values="0;1;1;0"/>'
                     f'<animateMotion begin="{f(t)}s" dur="0.9s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.5 0 0.4 1" keyPoints="0;1" '
                     f'path="M {x0} {y0} Q {(x0 + mx) / 2 + (i % 3) * 40} {min(y0, my) - 260 + (i % 3) * 70} {f(mx)} {f(my)}"/>{b}</g>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=datos(7, 8, 250, 620, 0.6) + cajero,
                 actores=[(aiden, enc, entra(dur, -90, 0, 0.5))],
                 delante=cable(mx, my, 670, 690, 0.4, dur, curva=-190) + billetes + ondas(mx, my, 0.5, rmax=140, ancho=7),
                 atmosfera=lluvia(404), vineta=0.55, foco=(480, 640), t_foto=1.75)


def S005():
    """Detalle: en la pantalla abre un archivo prohibido; alguien recibe la orden de ir a por él."""
    uid, dur = "S005", DUR["S005"]
    codigo = "".join(texto(300, 380 + i * 46, t, 26, "#5fd8ff", MONO, "start", 0.5) for i, t in enumerate(
        ("> conectando...", "> banco: acceso", "> copiando datos", "> 41 %", "> 67 %", "> carpeta oculta")))
    archivo = (r(372, 500, 280, 250, "#1b3a66", 8, 18) + p_("M 420 560 h 70 l 24 30 h 90 v 110 h -184 z", AMBAR, 7)
               + texto(512, 730, "PRIVADO", 36, "#ffffff"))
    alarma = (r(262, 330, 500, 800, "#5a0a18") + "".join(p_(f"M 262 {y} H 762", borde=6, color="#ff5a6a", op=0.3) for y in range(350, 1120, 44))
              + p_("M 512 300 L 612 470 H 412 Z", AMBAR, 10) + texto(512, 452, "!", 100, TINTA)
              + texto(512, 560, "ARCHIVO", 62, "#ffffff", borde=10) + texto(512, 636, "PROHIBIDO", 62, "#ff8a92", borde=10)
              + texto(398, 850, "TE HAN VISTO", 30, "#ffffff", MONO))
    dedo = anim("translate", [0, 0.25, 0.9, 1.5, 2.0], ["220 420", "220 420", "0 0", "0 14", "240 520"], dur,
                p_(capsula((760, 1250), 90, (560, 690), 42), AIDEN.piel, 10)
                + p_(capsula((566, 708), 22, (552, 670), 20), claro(AIDEN.piel, 0.2), 5)
                + p_(capsula((900, 1500), 160, (756, 1236), 110), AIDEN.color, 12), SUAVE)
    pantalla = (r(262, 330, 500, 800, "#0a1832") + codigo + archivo
                + aparece(f'<g>{ciclo("translate", ["0 0", "7 0", "-7 0", "0 0"], 0.3)}{alarma}</g>', 1.35, 0.1))
    telefono = manos_movil(uid, pantalla, 512, 250, 500, 690, dur)
    # la orden: una silueta recibe la foto de Aiden
    aviso = (r(540, 690, 390, 450, "#0c0a16", 10, 30)
             + r(562, 716, 346, 78, "#c02a38", 6, 14) + texto(735, 770, "OBJETIVO", 44, "#ffffff")
             + recorte(uid + "ob", 600, 812, 270, 220, r(600, 812, 270, 220, "#2c4064") + busto(AIDEN, 735, 930, 0.82, uid + "ob2"), 16)
             + r(600, 812, 270, 220, "none", 6, 16)
             + p_("M 735 830 V 872 M 735 974 V 1014 M 640 922 H 682 M 788 922 H 830", borde=8, color=ROJO)
             + f'<circle cx="735" cy="922" r="78" fill="none" stroke="{ROJO}" stroke-width="8"/>'
             + texto(735, 1094, "VE A POR ÉL", 38, "#ff8a92"))
    mano = (p_(capsula((1100, 1450), 130, (920, 1150), 76), "#14121c", 12)
            + "".join(p_(capsula((960, y), 42, (900, y - 16), 28), "#2a2533", 8) for y in (900, 985, 1070)))
    orden = anim("translate", [0, 2.55, 3.0], ["620 80", "620 80", "0 0"], dur, aviso + mano)
    escena = esc.Capas(r(-160, -200, W + 320, H + 400, "#060a1c") + atm.brillo(uid + "a", 512, 640, 560, 620, "#1f5a9a", 0.7),
                       datos(11, 10, 200, 1300, 0.4), "")
    return Plano(uid, dur, escena, detras=telefono + dedo + orden,
                 atmosfera=destello(1.35, ROJO, 0.5) + destello(2.9, ROJO, 0.3), vineta=0.6, foco=(512, 620),
                 t_foto=4.0)


def S006():
    """General sobre el hombro del sicario: dispara desde la sombra contra el coche que cruza."""
    uid, dur = "S006", DUR["S006"]
    escena = chicago(uid, 760, 61, rio=False)
    escena.medio += atm.brillo(uid + "cl", 230, 720, 380, 480, "#5a7ad0", 0.55)
    escena.medio += (r(-160, 800, W + 320, H, "#10152c", 6) + p_("M -100 812 H 1150", borde=14, color="#3a4670")
                     + p_("".join(f"M {x} 1010 h 110 " for x in range(-120, 1150, 210)), borde=14, color="#d9d2a8", op=0.6))
    auto = anim("translate", [0, 1.05, 1.9, dur], ["-260 0", "0 0", "90 14", "110 16"], dur,
                anim("rotate", [0, 1.05, 1.35, 1.8], ["0 690 940", "0 690 940", "3 690 940", "-1 690 940"], dur,
                     coche(uid, 650, 960, 0.9, "#4a64a8"), SUAVE)
                + aparece(p_("M 668 790 l -26 -30 M 668 790 l 34 -18 M 668 790 l 10 36 M 668 790 l -38 10 M 668 790 l 30 24",
                             borde=5, color="#f2fbff"), 1.0, 0.05), SUAVE)
    tira = POSES["apuntar"].con(brazo_a=((2, 66), (-20, 84)), brazo_b=((14, 86), (10, 96)), cabeza_baja=2)
    hombre = A(MAURICE, POSES["arma_baja"], 100, "determinacion",
               [(0.15, {}), (0.65, {"pose": tira}), (0.82, {"pose": tira.con(torso=-2)}), (1.0, {"pose": tira}),
                (1.17, {"pose": tira.con(torso=-2)}), (1.35, {"pose": tira})],
               penumbra=0.55, borde="#ff8a5a", luz=1, pasos=2, parpadeos=(), respira=False)
    enc = cabeza_en(hombre, 215, 600, 1.55)
    mx, my = marca(hombre, enc, "mano_b")
    fogs = "".join(fogonazo(f"{uid}f{i}", mx + 165, my - 34, t, 60) + destello(t, "#ffd08a", 0.12, 0.2)
                   for i, t in enumerate((0.78, 1.13, 1.5)))
    negro = (f'<rect width="{W}" height="{H}" fill="#02030a" opacity="0">'
             f'{anima("opacity", [0, 2.3, dur], [0, 0, 0.45], dur)}</rect>')
    return Plano(uid, dur, escena, detras=auto, actores=[(hombre, enc)], delante=fogs,
                 atmosfera=lluvia(606, 1.2) + negro, vineta=0.65, foco=(600, 700), t_foto=1.17)


def S007():
    """El asiento de atrás vacío, el osito y el recuerdo de Lena sonriendo."""
    uid, dur = "S007", DUR["S007"]
    fondo = (r(-160, -200, W + 320, H + 400, "#0b0a18")
             + p_("M 60 250 Q 512 150 964 250 L 1010 760 H 14 Z", "#101f44", 14))
    casas, luz = skyline(71, 760, 80, 300, "#1a2c58", "#ffd77a", 0.2)
    grietas = ""
    rnd = random.Random(7)
    for i in range(13):
        a = i * math.tau / 13 + rnd.uniform(-0.2, 0.2)
        x, y = 180 + math.cos(a) * rnd.uniform(130, 330), 420 + math.sin(a) * rnd.uniform(120, 300)
        grietas += f"M 180 420 L {f((180 + x) / 2 + rnd.uniform(-22, 22))} {f((420 + y) / 2 + rnd.uniform(-22, 22))} L {f(x)} {f(y)} "
    fondo += (recorte(uid + "v", 40, 210, 944, 550, casas + luz[0])
              + p_(grietas, borde=4, color="#cfe6ff", op=0.8) + circulo(180, 420, 22, "#03050c", 5)
              + atm.brillo(uid + "faro", 860, 620, 260, 200, "#fff0b8", 0.55, parpadeo=1.6))
    medio = (p_("M -100 800 Q 240 720 500 800 Q 760 720 1124 800 L 1124 1600 H -100 Z", "#3b3358", 12)
             + p_("M 500 800 V 1600 M 60 900 Q 260 850 450 900 M 560 900 Q 780 850 980 900", borde=8, color="#241e3c")
             + p_("M -100 1180 H 1124 V 1600 H -100 Z", "#2a2444", 12))
    cristales = "".join(p_(f"M {x} {y} l {a} {b} l {c} {d} Z", "#cfeaff", 3, op=0.8) for x, y, a, b, c, d in
                        ((110, 1150, 34, -10, -8, 30), (220, 1200, 22, 14, -26, 6), (840, 1170, 30, 8, -22, 20),
                         (700, 1215, 18, -18, 10, 24)))
    nina = (atm.brillo(uid + "c", 0, 20, 260, 280, "#fff0c0", 0.8)
            + busto(LENA, 0, 18, 1.42, uid + "len", 0, "feliz"))
    recuerdo = (atm.brillo(uid + "h", 470, 700, 500, 480, "#ffc978", 0.5)
                + flota(foto(uid + "f", 468, 688, 500, 580, nina, -5, "Lena, 6 años"), 10, 3.2))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=cristales,
                 delante=brota(468, 688, recuerdo, 0.15, dur)
                 + anim("translate", [0, 0.6], ["80 60", "0 0"], dur, peluche(790, 1040, 1.05, 10)),
                 atmosfera=atm.polvo(707, 40, "#ffe6b0", 300, 1200, 0.8) + lluvia(708, 0.35), vineta=0.65,
                 foco=(470, 680), t_foto=1.8)


def S008():
    """Contrapicado: junto al coche roto, se sube el pañuelo y enciende el teléfono: nace el Vigilante."""
    uid, dur = "S008", DUR["S008"]
    escena = chicago(uid, 1150, 83, rio=False)
    escena.medio += (r(-160, 1150, W + 320, H, "#0d1124", 6) + coche(uid, 190, 1180, 0.8, "#2c3b66", roto=True)
                     + atm.humo(uid + "h", 330, 940, "#8a94b8", 5, 260, 2.6, 0.9))
    quien = AIDEN.con(accesorios=("gorra_a", f"sube:{dur},0.5,1.25", "gabardina"))
    bajo = DE_PIE.con(brazo_b=((14, 16), (-6, 60)), mano_b="sujeta", objeto="telefono", cabeza_baja=16)
    listo = MOVIL.con(brazo_b=((26, 30), (16, 112)), cabeza_baja=0, pierna_a=((12, 0), (8, 0)), pierna_b=((12, 0), (8, 0)))
    aiden = A(quien, bajo, 8, "tristeza", [(0.5, {}), (1.3, {"expresion": ACERO}), (2.0, {"pose": listo})],
              borde="#6fe0ff", luz=1, picado=-12, pasos=3, parpadeos=(2.6,))
    enc = cabeza_en(aiden, 590, 620, 1.4)
    mx, my = marca(aiden, enc, "mano_b")
    return Plano(uid, dur, escena, detras=aparece(datos(13, 10, 420, 900), 2.0, 0.4),
                 actores=[(aiden, enc)], delante=ondas(mx, my - 20, 2.0, rmax=300),
                 atmosfera=destello(2.0, CIAN, 0.35) + lluvia(808, 1.2), vineta=0.6, foco=(560, 620),
                 rotulos=[rotulo("EL VIGILANTE", 300, 84, t=1.3)], t_foto=2.9)


def S009():
    """Picado desde una azotea: desde el móvil salen órdenes a semáforos, cámaras y puente."""
    uid, dur = "S009", DUR["S009"]
    lejos, l1 = skyline(91, 520, 80, 250, "#14234a", "#8fc8ff", 0.22, ancho=(44, 90))
    fondo = cielo(uid, y=520) + lejos + l1[0] + torre_negra(150, 520, 260) + torre_cruces(900, 520, 240)
    rnd = random.Random(92)
    mapa = r(-160, 520, W + 320, H, "#0a1128")
    for fila, (y, h, paso) in enumerate(((540, 60, 110), (640, 90, 150), (780, 130, 200), (970, 180, 270))):
        x = -120 + fila * 30
        while x < 1150:
            w = paso - rnd.randint(30, 50)
            mapa += (p_(f"M {x} {y + h} v {-h * .7} l {w * .12} {-h * .3} h {w * .86} v {h * .7} l {-w * .12} {h * .3} Z", "#111c3e", 4)
                     + p_(f"M {x + w * .12} {y} h {w * .86} l {-w * .12} {h * .3} h {-w * .86} Z", "#1d2e5c", 3)
                     + p_(_ventanas(rnd, x, y + h * .28, w * .86, h * .72, 0.35) or "M0 0", "#ffd77a", op=0.7))
            x += paso
    rio = (p_("M 640 520 C 560 640 900 720 640 880 C 480 990 700 1150 560 1600 H 780 C 900 1150 660 1000 800 900 "
              "C 1060 740 700 640 740 520 Z", "#1c4a86", 6))
    medio = mapa + rio + puente(590, 850, 830, 40, 1.2, dur)
    senal = semaforo(470, 700, 0.42, 1.4, dur) + p_("M 470 754 V 830", borde=12, color="#39435f")
    cam = camara_cctv(300, 540, 0.6, 0.4)
    marcas = ""
    for i, (x, y, t) in enumerate(((880, 650, 1.6), (880, 1010, 2.0), (452, 928, 2.4))):
        hombre = (circulo(x, y - 26, 18, "#e8303c", 5) + p_(f"M {x - 26} {y + 36} C {x - 24} {y - 16} {x + 24} {y - 16} {x + 26} {y + 36} Z", "#e8303c", 5))
        mira = (f'<circle cx="{x}" cy="{y}" r="58" fill="none" stroke="{ROJO}" stroke-width="8"/>'
                + p_(f"M {x} {y - 84} v 40 M {x} {y + 44} v 40 M {x - 84} {y} h 40 M {x + 44} {y} h 40", borde=8, color=ROJO))
        marcas += aparece(hombre, t - 0.2) + aparece(zoom(mira, x, y, [0, t, t + 0.35], [2.4, 2.4, 1], dur), t, 0.15)
    aiden = A(AIDEN, MOVIL, 118, ACERO, [(0.2, {}), (0.75, {"pose": ALTO.con(brazo_b=((24, 72), (10, 112)))})],
              borde="#6fe0ff", luz=1, parpadeos=(), picado=12)
    enc = cabeza_en(aiden, 250, 850, 1.55)
    mx, my = marca(aiden, enc, "mano_b")
    azotea = p_("M -100 1340 L 560 1270 L 700 1600 H -100 Z", "#1a1f38", 10) + p_("M -100 1340 L 560 1270", borde=26, color="#2c3458")
    ordenes = (cable(mx, my, 300, 540, 0.7, dur) + cable(mx, my, 470, 700, 0.9, dur) + cable(mx, my, 720, 800, 1.1, dur))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=ordenes + senal + cam + marcas + azotea,
                 actores=[(aiden, enc)], delante=ondas(mx, my - 24, 0.7, rmax=240),
                 atmosfera=lluvia(909), vineta=0.55, foco=(560, 760), t_foto=2.9)


def S010():
    """Medio de dos: en el callejón, Aiden acorrala a Maurice; el móvil le arranca el nombre."""
    uid, dur = "S010", DUR["S010"]
    escena = ladrillo_callejon(uid, 950)
    escena.fondo += atm.brillo(uid + "l", 640, 260, 420, 620, "#8fc8ff", 0.3)
    escena.medio += camara_cctv(830, 250, 0.7)
    encara = MOVIL.con(brazo_b=((24, 52), (14, 100)), torso=8, cabeza_baja=2, brazo_a=((18, 8), (12, 20)), mano_a="puno")
    aiden = A(AIDEN, MOVIL, 52, ACERO, [(0.2, {}), (0.8, {"pose": encara})], mirada=(0.7, 0), borde="#6fe0ff", luz=1,
              parpadeos=(2.9,))
    arriba = POSES["manos_arriba"].con(torso=-7, cabeza_ladeo=8)
    maurice = A(MAURICE, DE_PIE.con(mano_a="abierta", mano_b="abierta"), -30, "miedo",
                [(0.2, {}), (0.75, {"pose": arriba}), (2.2, {}), (2.8, {"pose": arriba.con(cabeza_baja=14), "expresion": "tristeza"})],
                mirada=(-0.8, 0.1), borde="#ffb080", luz=-1, pasos=3, parpadeos=(1.2, 1.6, 3.5))
    e1 = cabeza_en(aiden, 270, 660, 1.38)
    e2 = cabeza_en(maurice, 748, 700, 1.3)
    mx, my = marca(aiden, e1, "mano_b")
    orden = (r(316, 236, 392, 108, "#3a0a14", 7, 14) + texto(512, 280, "ORDEN DE:", 30, "#ffb0b8", MONO)
             + texto(512, 328, "L. QUINN", 46, "#ffffff"))
    return Plano(uid, dur, escena,
                 actores=[(maurice, e2, entra(dur, 60, 0, 0.45)), (aiden, e1, entra(dur, -110, 0, 0.5))],
                 delante=ficha(728, 430, "MAURICE", "SICARIO", AMBAR, 0.35, dur, w=370)
                 + cable(mx, my, 748, 800, 1.4, dur, curva=130) + ondas(mx, my - 16, 1.2, rmax=150, ancho=7)
                 + brota(512, 290, orden, 2.4, dur),
                 atmosfera=lluvia(1010), vineta=0.6, foco=(520, 660), t_foto=3.4)


def _baston(mx, my, suelo, ang=0):
    return (f'<g transform="rotate({ang} {f(mx)} {f(my)})">' + p_(f"M {f(mx)} {f(my)} L {f(mx + 12)} {f(suelo)}", borde=34)
            + p_(f"M {f(mx)} {f(my)} L {f(mx + 12)} {f(suelo)}", borde=20, color="#6a3d22")
            + circulo(mx, my - 12, 36, "#f3c84e", 8) + circulo(mx - 10, my - 22, 10, "#fff0b0") + "</g>")


def S011():
    """Contrapicado: Lucky Quinn, apoyado en su bastón, sonríe frío en su despacho."""
    uid, dur = "S011", DUR["S011"]
    casas, luz = skyline(111, 820, 80, 380, "#132447", "#8fc8ff", 0.22)
    fondo = (r(-160, -200, W + 320, H + 400, "#1b1410")
             + r(150, 180, 724, 680, "#0a1430", 16) + recorte(uid + "v", 150, 180, 724, 680, cielo(uid, y=700) + casas + luz[0] + lluvia(1111, 0.4))
             + p_("M 512 180 V 860 M 150 520 H 874", borde=18) + r(150, 180, 724, 680, "none", 18)
             + p_("M -100 120 H 150 Q 190 500 100 940 H -100 Z M 1124 120 H 874 Q 834 500 924 940 H 1124 Z", "#5a1620", 10)
             + p_("M 20 140 Q 70 500 20 920 M 1004 140 Q 954 500 1004 920", borde=10, color="#3a0c14"))
    medio = (r(-160, 940, W + 320, H, "#2a1a12", 8)
             + atm.brillo(uid + "l", 130, 760, 330, 380, "#ffb45a", 0.55, parpadeo=2.4))
    pose = DE_PIE.con(brazo_b=((24, 16), (14, 66)), mano_b="puno", brazo_a=((8, 6), (-4, 20)), mano_a="relajada",
                      cabeza_baja=4, pierna_a=((9, 0), (7, 0)), pierna_b=((9, 0), (7, 0)))
    quinn = A(QUINN, pose.con(cabeza_baja=14, cabeza_ladeo=-3), -10, "neutral",
              [(0.3, {}), (1.1, {"pose": pose.con(cabeza_ladeo=7), "expresion": FRIO})],
              mirada=(0.1, 0.15), borde="#ffb060", luz=-1, picado=-12, pasos=3, parpadeos=(1.9,))
    enc = cabeza_en(quinn, 512, 640, 1.55)
    mx, my = marca(quinn, enc, "mano_b")
    baston = _baston(mx, my + 4, 1600)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(quinn, enc, entra(dur, 0, 60, 0.45))],
                 delante=anim("translate", [0, 0.45], ["0 60", "0 0"], dur, baston),
                 atmosfera=atm.humo(uid + "p", 880, 1030, "#c9bda8", 5, 480, 3.0, 1.1), vineta=0.65,
                 rotulos=[rotulo("LUCKY QUINN", 300, 82, caja="#f0c23b", t=0.6)], foco=(512, 640), t_foto=2.4)


def S012():
    """El titiritero: la mano de Quinn mueve con hilos a un policía y al alcalde."""
    uid, dur = "S012", DUR["S012"]
    fondo = (r(-160, -200, W + 320, H + 400, "#120c18") + atm.brillo(uid + "a", 512, 360, 620, 520, "#3a8a6a", 0.45)
             + atm.brillo(uid + "b", 512, 1000, 560, 380, "#6a3a7a", 0.5))
    medio = (p_("M -100 200 H 90 Q 150 700 60 1400 H -100 Z M 1124 200 H 934 Q 874 700 964 1400 H 1124 Z", "#6a1622", 10)
             + r(-160, 1180, W + 320, 500, "#3a2418", 10) + p_("M -100 1240 H 1124 M -100 1330 H 1124", borde=6, color="#22140c"))
    mano = (p_(capsula((512, -120), 150, (512, 280), 96), QUINN.color, 12) + r(410, 254, 204, 54, "#efe9da", 9, 14)
            + p_(capsula((512, 320), 92, (512, 392), 104), QUINN.piel, 10)
            + "".join(p_(capsula((x0, 400), 40, (x1, y1), 27), QUINN.piel, 9) for x0, x1, y1 in
                      ((440, 366, 488), (486, 460, 522), (540, 566, 522), (584, 660, 488)))
            + circulo(566, 468, 19, "#f3c84e", 7)
            + p_("M 404 440 L 620 440", borde=34) + p_("M 404 440 L 620 440", borde=20, color="#8a5a34"))
    mece = lambda svg, ang, fase, px, py: (f'<g>{ciclo("rotate", [f"{-ang} {px} {py}", f"{ang} {px} {py}", f"{-ang} {px} {py}"], 2.4, fase)}'
                                           f'{svg}</g>')
    hilos = lambda pts: (p_("".join(f"M {a} {b} L {f(c)} {f(d)} " for a, b, c, d in pts), borde=9)
                         + p_("".join(f"M {a} {b} L {f(c)} {f(d)} " for a, b, c, d in pts), borde=4, color="#d8f0ff"))
    pose_p = DE_PIE.con(brazo_a=((64, 20), (116, 30)), brazo_b=((24, 10), (30, 20)), mano_a="abierta")
    pose_a = DE_PIE.con(brazo_b=((64, 20), (116, 30)), brazo_a=((24, 10), (30, 20)), mano_b="abierta")
    partes = ""
    for quien, pose, x, giro, uid2, punta, fase, expr in (
            (POLICIA, pose_p, 280, 8, "po", 366, 0.0, "neutral"), (ALCALDE, pose_a, 744, -8, "al", 660, 1.2, "miedo")):
        s = 0.86
        e = rig.Esqueleto(quien, pose, Vista(giro=giro))
        pt = lambda n: (x + e.marca(n)[0] * s, 1180 + e.marca(n)[1] * s)
        cab, ma, mb = pt("coronilla"), pt("mano_a"), pt("mano_b")
        ox = punta + (-40 if x < 512 else 40)
        muneco = (hilos([(punta, 486, *cab), (ox, 440, *ma), (460 if x < 512 else 566, 516, *mb)])
                  + figura(quien, pose, x, 1180, s, uid + uid2, giro, expr, mirada=(0, -0.3)))
        partes += anim("translate", [0, 0.2 + fase * 0.3, 0.9 + fase * 0.3], ["0 40", "0 40", "0 0"], dur,
                       mece(muneco, 1.6, fase, punta, 450))
    rot = lambda x, t, txt: brota(x, 1085, r(x - 140, 1052, 280, 70, "#f4f1e6", 8, 12) + texto(x, 1101, txt, 42, "#1d2440"), t, dur)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=partes + anim("translate", [0, 0.45], ["0 -200", "0 0"], dur, flota(mano, 14, 2.4))
                 + rot(280, 0.45, "POLICÍA") + rot(744, 1.2, "ALCALDE"),
                 atmosfera=atm.polvo(1212, 30, "#d8ffe8", 250, 1100, 0.6), vineta=0.6, foco=(512, 640), t_foto=2.3)


def S013():
    """Primer plano inclinado: Damien, rabioso, delante de sus pantallas, con la foto de ella."""
    uid, dur = "S013", DUR["S013"]
    fondo = r(-160, -200, W + 320, H + 400, "#0b0710")
    pantallas = ""
    rnd = random.Random(13)
    for i, (x, y, w, h) in enumerate(((40, 220, 300, 220), (372, 180, 280, 200), (686, 240, 300, 230),
                                      (20, 480, 260, 260), (744, 510, 260, 280), (60, 780, 300, 220), (690, 830, 300, 220))):
        lineas = "".join(f"M {x + 24} {y + 30 + j * 26} h {rnd.randint(40, w - 60)} " for j in range((h - 40) // 26))
        pantallas += (r(x, y, w, h, "#0c2a22" if i % 2 else "#2a0c18", 10, 10)
                      + p_(lineas, borde=7, color="#5ff0a0" if i % 2 else "#ff5a6a", op=0.6))
    medio = pantallas + atm.brillo(uid + "r", 512, 700, 520, 560, "#ff3a3a", 0.35, parpadeo=1.5)
    muestra = DE_PIE.con(brazo_a=((28, 40), (30, 134)), mano_a="puno", torso=8, cabeza_ladeo=-7)
    damien = A(DAMIEN, muestra.con(brazo_a=((14, 20), (-10, 80)), cabeza_baja=8, torso=0), 12, "desprecio",
               [(0.2, {}), (0.7, {"pose": muestra, "expresion": "furia"}), (1.4, {"pose": muestra.con(cabeza_ladeo=3, torso=12)})],
               borde="#ff5a5a", luz=1, pasos=3, parpadeos=())
    enc = cabeza_en(damien, 440, 690, 1.9)
    nicky = (r(668, 640, 240, 330, "#0a0d18", 9, 30) + recorte(uid + "n", 684, 660, 208, 290, r(684, 660, 208, 290, "#3a5a8a")
             + busto(NICKY, 788, 796, 0.66, uid + "nk", 0, "neutral"), 18)
             + f'<circle cx="788" cy="785" r="86" fill="none" stroke="{ROJO}" stroke-width="8" stroke-dasharray="40 20">'
             f'<animate attributeName="stroke-dashoffset" dur="1.2s" repeatCount="indefinite" values="0;60"/></circle>')
    # la mano con la foto de la hermana va en primer término
    mano = (p_(capsula((1080, 1500), 120, (850, 1090), 66), DAMIEN.color, 11)
            + p_(capsula((850, 1090), 62, (800, 990), 56), DAMIEN.piel, 9)
            + nicky + p_(capsula((882, 1010), 34, (840, 940), 26), DAMIEN.piel, 8))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(damien, enc, entra(dur, -60, 40, 0.45))],
                 delante=anim("translate", [0, 0.5, 1.1], ["260 260", "260 260", "0 0"], dur, mano)
                 + ficha(512, 320, "DAMIEN", "EX SOCIO", ROJO, 0.3, dur, w=380),
                 atmosfera=destello(0.7, ROJO, 0.3) + atm.polvo(1313, 24, "#ffb0b0", 250, 1100, 0.6), vineta=0.65,
                 foco=(480, 660), t_foto=2.3)


def S014():
    """Detalle: el móvil de Aiden. Videollamada de Nicky encerrada y el chantaje de Damien."""
    uid, dur = "S014", DUR["S014"]
    cuarto = (r(262, 230, 500, 900, "#2a2438") + esc.ladrillos(uid + "c", 262, 230, 500, 900, "#3b3450", "#1c1830")
              + atm.brillo(uid + "l", 512, 300, 320, 420, "#ffe0a0", 0.55, parpadeo=1.9)
              + p_("M 512 230 V 300", borde=8) + p_("M 462 340 Q 470 296 512 296 Q 554 296 562 340 Z", "#4a4660", 7))
    miedo = DE_PIE.con(brazo_a=((10, 30), (-60, 116)), brazo_b=((10, 30), (-60, 116)), mano_a="puno", mano_b="puno",
                       cabeza_ladeo=-7, cabeza_baja=4)
    e = rig.Esqueleto(NICKY, miedo, Vista(giro=-6))
    m = e.marca("cabeza")
    nk = figura(NICKY, miedo, 512 - m[0] * 1.25, 600 - m[1] * 1.25, 1.25, uid + "nk", -6, "miedo", mirada=(0.4, -0.2))
    barras = "".join(p_(f"M {x} 230 V 1140", borde=30) + p_(f"M {x} 230 V 1140", borde=16, color="#6a7290") for x in (310, 714))
    rec = (circulo(318, 316, 14, ROJO, 0, 1, ciclo_attr("opacity", [1, 0.1, 1], 0.9))
           + texto(342, 327, "EN VIVO", 30, "#ffffff", MONO, "start", borde=6))
    bocadillo = (r(286, 862, 452, 128, "#c02a38", 8, 30) + texto(512, 914, "TRABAJA PARA MÍ", 40, "#ffffff")
                 + texto(512, 964, "o no la vuelves a ver", 30, "#ffd8dc"))
    pantalla = cuarto + anim("translate", [0, 0.6], ["0 30", "0 0"], dur, nk) + barras + rec + brota(512, 926, bocadillo, 1.1, dur)
    telefono = manos_movil(uid, pantalla, 512, 250, 500, 780, dur)
    escena = esc.Capas(r(-160, -200, W + 320, H + 400, "#070b1c") + atm.brillo(uid + "a", 512, 640, 600, 640, "#8a1a2a", 0.55),
                       datos(17, 9, 250, 1300, 0.3), "")
    return Plano(uid, dur, escena, detras=anim("translate", [0, 0.4], ["0 120", "0 0"], dur, telefono)
                 + ficha(770, 440, "NICKY", "HERMANA", AMBAR, 0.5, dur, w=320),
                 atmosfera=destello(1.1, ROJO, 0.3) + lluvia(1414, 0.4), vineta=0.6, foco=(512, 620), t_foto=2.3)


def S015():
    """Plano clave: Aiden levanta el móvil y Chicago se apaga barrio a barrio; Nicky, libre, a su lado."""
    uid, dur = "S015", DUR["S015"]
    lejos, l1 = skyline(151, 860, 140, 440, "#17284f", "#bfe4ff", 0.34, ancho=(48, 96), barrios=4)
    cerca, l2 = skyline(155, 960, 70, 260, "#0b1129", "#ffd77a", 0.42, ancho=(80, 150), borde=4, barrios=4)
    apagones = (0.7, 1.25, 1.8, 2.35)

    def apaga(svg, t):
        return (f'<g>{svg}<animate attributeName="opacity" dur="{f(dur)}s" fill="freeze" calcMode="discrete" '
                f'keyTimes="0;{(t - .12) / dur:.4f};{(t - .06) / dur:.4f};{t / dur:.4f}" values="1;0.2;0.9;0.04"/></g>')

    fondo = cielo(uid, y=900)
    velo = (f'<rect x="-160" y="-200" width="{W + 320}" height="{H + 400}" fill="#01020a" opacity="0">'
            f'{anima("opacity", [0, 0.7, 2.5], [0, 0, 0.5], dur)}</rect>')
    halos = "".join(se_va(atm.brillo(f"{uid}h{i}", 130 + i * 256, 800, 260, 220, "#ffb45a", 0.5), t, 0.1)
                    for i, t in enumerate(apagones))
    estrellas = "".join(circulo(x, y, 3, "#fff6dc") for x, y in
                        ((90, 250), (210, 420), (330, 210), (460, 470), (640, 260), (770, 430), (900, 230), (560, 190)))
    fondo += velo + aparece(estrellas, 2.6, 0.8) + halos + lejos + "".join(apaga(l1[i], apagones[i]) for i in range(4))
    medio = (cerca + "".join(apaga(l2[i], apagones[i] + 0.1) for i in range(4)) + agua(15, 960, H + 200)
             + puente(360, 700, 1020, 0, 9, dur, "#3a3550"))
    arriba = ALTO.con(brazo_b=((58, 30), (172, 20)))
    aiden = A(AIDEN, MOVIL, -8, ACERO, [(0.15, {}), (0.65, {"pose": arriba}), (2.0, {}),
                                        (2.7, {"pose": arriba.con(brazo_a=((30, 20), (44, 60)), mano_a="abierta", cabeza_giro=-16), "expresion": "neutral"})],
              borde="#6fe0ff", luz=1, pasos=3, parpadeos=(3.6,))
    enc = cabeza_en(aiden, 590, 730, 1.22)
    abraza = DE_PIE.con(brazo_b=((40, 40), (-6, 92)), mano_b="abierta", cabeza_ladeo=10, torso=5)
    nicky = A(NICKY, abraza, 24, "tristeza", [(2.6, {}), (3.3, {"expresion": "feliz"})], borde="#6fe0ff", luz=1, parpadeos=(3.9,))
    e2 = cabeza_en(nicky, 310, 810, 1.16)
    mx, my = marca(aiden, enc, "mano_b")
    entra_n = (transforma("translate", [0, 1.3, 2.0], ["-560 0", "-560 0", "0 0"], dur, LLEGA))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(nicky, e2, entra_n), (aiden, enc)],
                 delante=ondas(mx, my - 24, 0.6, rmax=230, per=1.1, ancho=11),
                 atmosfera=destello(0.7, CIAN, 0.3) + lluvia(1515), vineta=0.55, foco=(480, 700),
                 rotulos=[rotulo("APAGÓN", 300, 104, color="#8ff0ff", caja="#10182e", t=0.7)], t_foto=2.15)


def S016():
    """Pantalla partida: arriba Damien cae de rodillas sin señal; abajo Quinn suelta el bastón."""
    uid, dur = "S016", DUR["S016"]
    arriba = [(-20, 200), (1044, 200), (1044, 640), (-20, 760)]
    abajo = [(-20, 776), (1044, 656), (1044, 1600), (-20, 1600)]
    forma = lambda pts: "M " + " L ".join(f"{a} {b}" for a, b in pts) + " Z"

    def mitad(nombre, pts, contenido):
        return (f'<clipPath id="{uid}{nombre}"><path d="{forma(pts)}"/></clipPath>'
                f'<g clip-path="url(#{uid}{nombre})">{contenido}</g>' + p_(forma(pts), borde=16))

    rendido = POSES["de_rodillas"].con(brazo_a=((20, 10), (14, 24)), brazo_b=((24, 14), (20, 34)), mano_a="abierta",
                                       mano_b="abierta", cabeza_baja=16, torso=14, cabeza_ladeo=8)
    damien = A(DAMIEN, DE_PIE.con(mano_a="abierta", mano_b="abierta"), -14, "furia",
               [(0.15, {}), (0.75, {"pose": rendido, "expresion": "dolor"})], borde="#6fe0ff", luz=-1, parpadeos=(), pasos=3)
    e1 = cabeza_en(damien, 640, 455, 1.06)
    movil = anim("translate", [0, 0.3, 0.9], ["560 440", "560 440", "230 620"], dur,
                 anim("rotate", [0, 0.3, 0.9], ["0", "0", "220"], dur,
                      r(-30, -52, 60, 104, "#8ff0ff", 8, 12) + p_("M -18 -30 L 12 0 L -8 8 L 18 36", borde=5), SUAVE), SUAVE)
    sin = (r(96, 300, 360, 100, "#071a33", 7, 14) + texto(276, 366, "SIN SEÑAL", 46, "#ff8a92"))
    top = (r(-20, 190, 1064, 600, "#10283a") + atm.brillo(uid + "a", 640, 420, 420, 340, CIAN, 0.45)
           + "".join(p_(f"M {x} 200 V 780", borde=4, color="#1f4a62") for x in range(40, 1024, 120))
           + plano_actor(uid + "d", damien, e1, dur) + movil + brota(276, 350, sin, 0.9, dur))
    cae = DE_PIE.con(brazo_a=((12, 40), (-58, 96)), mano_a="puno", brazo_b=((46, 16), (78, 30)), mano_b="abierta",
                     torso=15, cabeza_baja=8, cabeza_ladeo=-12)
    quinn = A(QUINN, DE_PIE.con(brazo_b=((10, 24), (6, 50)), mano_b="abierta"), 12, FRIO,
              [(1.3, {}), (1.9, {"pose": cae, "expresion": "dolor"})], borde="#ff6a6a", luz=1, parpadeos=(), pasos=3)
    e2 = cabeza_en(quinn, 370, 890, 1.12)
    mx, my = marca(quinn, e2, "mano_b")
    pie = f"{f(mx + 82)} 1330"
    baston = anim("rotate", [0, 1.45, 2.2], [f"0 {pie}", f"0 {pie}", f"-84 {pie}"], dur,
                  _baston(mx + 70, 1060, 1330), SUAVE)
    pulso_d = "M 620 990 h 70 l 20 -60 l 30 120 l 24 -60 h 40 h 140"
    monitor = (r(596, 880, 348, 220, "#1a0810", 8, 16)
               + f'<path d="{pulso_d}" fill="none" stroke="#ff5a6a" stroke-width="9" stroke-linejoin="round" stroke-dasharray="520">'
                 f'<animate attributeName="stroke-dashoffset" begin="1s" dur="1.1s" fill="freeze" values="520;0"/></path>'
               + texto(770, 1076, "HACKEADO", 36, "#ff8a92"))
    bottom = (r(-20, 640, 1064, 960, "#2a0f1c") + atm.brillo(uid + "b", 380, 1000, 460, 420, ROJO, 0.45, parpadeo=1.4)
              + r(-20, 1240, 1064, 400, "#160810", 8) + plano_actor(uid + "q", quinn, e2, dur) + baston
              + brota(770, 990, monitor, 0.9, dur))
    return Plano(uid, dur, esc.Capas(r(-160, -200, W + 320, H + 400, "#05060f"), "", ""),
                 detras=anim("translate", [0, 0.4], ["-1100 0", "0 0"], dur, mitad("t", arriba, top))
                 + anim("translate", [0, 0.45, 1.0], ["1100 0", "1100 0", "0 0"], dur, mitad("b", abajo, bottom)),
                 atmosfera=destello(0.75, CIAN, 0.35) + destello(1.9, ROJO, 0.4), vineta=0.5, camara=0, t_foto=2.6)


def plano_actor(uid, actor, enc, dur):
    """Un actor suelto para meterlo dentro de una viñeta."""
    return Plano(uid, dur)._actor(0, actor, enc)


def _muelle(uid, semilla=17):
    lejos, l1 = skyline(semilla, 700, 90, 330, "#132244", "#8fc8ff", 0.18, ancho=(46, 90))
    fondo = cielo(uid, y=700) + lejos + l1[0] + torre_negra(230, 700, 330) + torre_cruces(820, 700, 300)
    medio = (agua(semilla, 700, 1000) + puente(400, 640, 730, 0, 9, 4, "#4a3550")
             + p_("M -160 960 H 1184 V 1700 H -160 Z", "#2b2433", 10)
             + p_("".join(f"M {512 + (x - 512) * .55} 965 L {x} 1650 " for x in range(-500, 1600, 170)), borde=6, color="#15101c")
             + p_("M -100 1050 H 1124 M -100 1190 H 1124 M -100 1390 H 1124", borde=4, color="#15101c", op=0.6)
             + "".join(r(x, 900, 54, 104, "#3a3040", 8, 12) + r(x - 8, 892, 70, 26, "#4c4054", 7, 10) for x in (40, 450, 930))
             + p_("M 67 930 Q 260 1000 477 930 M 477 930 Q 700 1000 957 930", borde=10, color="#8a7a5a"))
    farola = (p_("M 950 1010 V 290 Q 950 260 900 260", borde=18, color="#1a1826")
              + p_("M 900 272 L 700 1180 H 1060 Z", "#ffe7a8", op=0.13)
              + atm.brillo(uid + "f", 896, 280, 130, 110, "#ffdf90", 0.9, parpadeo=2.8))
    return esc.Capas(fondo, medio + farola, "")


def S017():
    """General en el muelle: Aiden frente a Maurice de rodillas; entre los dos, el recuerdo de Lena."""
    uid, dur = "S017", DUR["S017"]
    firme = MOVIL.con(brazo_b=((18, 40), (8, 86)), pierna_a=((12, 0), (9, 0)), pierna_b=((12, 0), (9, 0)), cabeza_baja=6)
    aiden = A(AIDEN, FIRME.con(objeto="telefono", mano_b="sujeta"), 56, ACERO, [(0.5, {}), (1.3, {"pose": firme})],
              mirada=(0.7, 0.2), borde="#6fe0ff", luz=1, parpadeos=(2.7,))
    rodillas = POSES["de_rodillas"].con(brazo_a=((20, 40), (-14, 108)), brazo_b=((20, 40), (-14, 108)), mano_a="abierta",
                                        mano_b="abierta", cabeza_baja=2)
    maurice = A(MAURICE, rodillas, -44, "miedo", [(1.6, {}), (2.3, {"pose": rodillas.con(cabeza_baja=16), "expresion": "tristeza"})],
                mirada=(-0.7, -0.4), borde="#ffd090", luz=1, parpadeos=(1.1, 3.0))
    e1 = Encuadre(250, 1180, 0.93)
    e2 = Encuadre(760, 1190, 0.9)
    nina = busto(LENA, 0, 18, 0.92, uid + "le", 0, "feliz")
    recuerdo = (atm.brillo(uid + "h", 516, 420, 300, 300, "#ffd98a", 0.65)
                + flota(foto(uid + "f", 516, 420, 300, 344, nina, -4, "Lena"), 12, 3.0))
    return Plano(uid, dur, _muelle(uid), detras=sombra(260, 1184, 150) + sombra(750, 1192, 150),
                 actores=[(maurice, e2), (aiden, e1, entra(dur, -90, 0, 0.6))],
                 delante=brota(516, 420, recuerdo, 1.4, dur),
                 atmosfera=atm.niebla(uid, 3, 900, "#8aa0d0", 0.2, 4) + lluvia(1717, 1.3) + atm.salpicaduras(17, 1060, 1400),
                 vineta=0.6, foco=(512, 800), t_foto=2.8)


def S018():
    """Primer plano: Aiden decide. Los ojos pasan de la rabia a la duda; detrás, Maurice espera."""
    uid, dur = "S018", DUR["S018"]
    escena = _muelle(uid, 27)
    espera = POSES["de_rodillas"].con(brazo_a=((20, 40), (-14, 108)), brazo_b=((20, 40), (-14, 108)), mano_a="abierta",
                                      mano_b="abierta")
    atras = figura(MAURICE, espera, 830, 1180, 0.82, uid + "mz", -30, "miedo", mirada=(-0.7, -0.3))
    aiden = A(AIDEN, DE_PIE.con(cabeza_baja=6), 16, ACERO,
              [(0.9, {}), (1.6, {"expresion": DUELO, "mirada": (0.1, 0.55), "pose": DE_PIE.con(cabeza_baja=12, cabeza_ladeo=-6)}),
               (2.6, {}), (3.3, {"expresion": "determinacion", "mirada": (0.0, 0.0), "pose": DE_PIE.con(cabeza_baja=2)})],
              mirada=(0.75, 0.1), borde="#6fe0ff", luz=1, pasos=3, parpadeos=(0.35, 2.45))
    enc = cabeza_en(aiden, 405, 730, 2.45)

    def opcion(x, txt, color, fase):
        return (f'<g>{r(x - 190, 440, 380, 92, "#071a33", 0, 18, op=0.92)}'
                f'<rect x="{x - 190}" y="440" width="380" height="92" rx="18" fill="none" stroke="{color}" stroke-width="8">'
                f'<animate attributeName="stroke-opacity" dur="1.2s" begin="{f(fase)}s" repeatCount="indefinite" values="1;0.25;1"/></rect>'
                + texto(x, 502, txt, 44, color) + "</g>")

    eleccion = (brota(300, 486, opcion(300, "PERDONAR", "#8ff0ff", 0), 2.0, dur)
                + brota(724, 486, opcion(724, "CASTIGAR", "#ff8a92", -0.6), 2.3, dur))
    return Plano(uid, dur, escena, detras=atras,
                 actores=[(aiden, enc, entra(dur, 0, 40, 0.5))], delante=eleccion,
                 atmosfera=lluvia(1818, 1.2), vineta=0.65, foco=(420, 720),
                 rotulos=[rotulo("¿Y TÚ?", 310, 110, caja="#d8303c", t=2.7)], t_foto=3.9)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 19)}


# ================================================================ hojas de reparto

def hoja_personaje(uid):
    pose, giro, expr = {
        "aiden": (DE_PIE.con(brazo_b=((16, 24), (-14, 100)), mano_b="sujeta", objeto="telefono"), 12, ACERO),
        "lena": (DE_PIE, 8, "feliz"), "nicky": (DE_PIE, -10, "neutral"),
        "maurice": (DE_PIE.con(brazo_a=((12, 20), (-40, 90)), brazo_b=((12, 20), (-40, 90))), 12, "miedo"),
        "quinn": (DE_PIE.con(brazo_b=((20, 8), (12, 16)), mano_b="puno"), -12, FRIO),
        "damien": (FIRME, 10, "furia"),
    }[uid]
    s = 1.02 if uid == "lena" else 1.3
    actor = Actor(REPARTO[uid], pose, Vista(giro=giro), expr, parpadeos=(), respira=False)
    enc = Encuadre(512, 1250, s)
    delante = ""
    if uid == "quinn":
        mx, my = enc.punto(actor.esqueleto().marca("mano_b"))
        delante = _baston(mx + 6, my, 1256)
    fondo = r(-160, -200, W + 320, H + 400, "#e4e9f2") + sombra(512, 1266, 230, 0.2)
    return Plano(uid, 2.0, esc.Capas(fondo, "", ""), actores=[(actor, enc)], delante=delante, camara=0,
                 vineta=0.0, t_foto=0.01)


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in REPARTO]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in REPARTO] or ([] if argv else list(REPARTO))
    SALIDA.mkdir(parents=True, exist_ok=True)
    with render.Navegador() as nav:
        for uid in hojas:
            tmp = SALIDA / f"_{uid}.svg"
            tmp.write_text(hoja_personaje(uid).svg(), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{uid}.png", 0.01)
            tmp.unlink()
            print(uid, "ok", flush=True)
        for sid in planos:
            plano = PLANOS[sid]()
            svg = SALIDA / f"{sid}.svg"
            svg.write_text(aligerar(plano.svg()), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{sid}.png", plano.foto())
            print(sid, "ok", svg.stat().st_size // 1024, "KB", flush=True)
    hechos = [SALIDA / f"{s}.png" for s in PLANOS if (SALIDA / f"{s}.png").exists()]
    if hechos:
        render.hoja_de_contacto(hechos, SALIDA / "hoja.png", columnas=6, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
