"""
«Hades: la historia de Zagreus»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/zagreus.py                # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/zagreus.py S003 nix hoja  # algo suelto

Salida: data/ilustraciones/hades_la_historia_de_zagreus/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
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
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, mezcla, suave, capsula,  # noqa: E402
                     escribir, transforma, ciclo, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "hades_la_historia_de_zagreus"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-04" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
ORO = "#f0c23b"
ROJO = "#c01f2c"
X0, X1 = esc.X0, esc.X1


# ================================================================ reparto

ZAGREUS = Personaje("zagreus", piel="#b87750", pelo=("puntas", "#17131a"), ojos="#d8242a",
                    superior="toga", color="#b01f2a", pantalon="#b87750", zapatos="#b87750",
                    mandibula="fina", corpulencia=1.02, accesorios=("hetero", "laurel", "llamas", "capa"))
HADES = Personaje("hades", piel="#b7b3c1", pelo=("melena", "#15121a"), ojos="#e0461a",
                  superior="tunica", color="#6c1420", pantalon="#4a0e18", zapatos="#1b1216",
                  mandibula="cuadrada", corpulencia=1.38, barba="completa",
                  accesorios=("corona_fuego", "barba_larga"))
PERSEFONE = Personaje("persefone", piel="#f4d0bb", pelo=("melena", "#7c4524"), ojos="#3f7d44",
                      superior="tunica", color="#3f9457", pantalon="#3f9457", zapatos="#c99a3a",
                      mandibula="fina", corpulencia=0.86, accesorios=("pestanas", "flores"))
NIX = Personaje("nix", piel="#8a64ae", pelo=("melena", "#1b123c"), ojos="#dbe8ff",
                superior="tunica", color="#3d2c80", pantalon="#3d2c80", zapatos="#140f2c",
                mandibula="fina", corpulencia=0.92, accesorios=("pestanas", "cuernos_luna", "estrellas"))
ZEUS = Personaje("zeus", piel="#e8b896", pelo=("melena", "#eef0f6"), ojos="#3f8ad8",
                 superior="tunica", color="#f3ecdc", pantalon="#f3ecdc", zapatos="#c99a3a",
                 mandibula="cuadrada", corpulencia=1.22, barba="completa", accesorios=("barba_larga",))
ATENEA = Personaje("atenea", piel="#f1cbab", pelo=("melena", "#8a5a2a"), ojos="#3f7f9a",
                   superior="tunica", color="#f4efe2", pantalon="#f4efe2", zapatos="#c99a3a",
                   mandibula="fina", corpulencia=0.9, accesorios=("casco", "pestanas"))
POSEIDON = Personaje("poseidon", piel="#d9a27e", pelo=("melena", "#2f79b8"), ojos="#1f5fa0",
                     superior="tunica", color="#2a8a96", pantalon="#2a8a96", zapatos="#1c5a66",
                     mandibula="cuadrada", corpulencia=1.24, barba="completa", accesorios=("barba_larga",))
class Actor(rig.Actor):
    """El actor de la librería con menos muestras intermedias, para que el SVG pese poco."""
    pasos = 2

    def fotogramas_clave(self, pasos=None):
        return super().fotogramas_clave(pasos or self.pasos)


class Ciclista(Actor):
    """Carreras y caminatas: muchas claves muy juntas, sin muestras intermedias."""
    pasos = 1


BEBE = Personaje("bebe", piel="#c99577", pelo=("corto", "#17131a"), ojos="#d8242a", mandibula="redonda",
                 accesorios=("hetero",))


# ---------------------------------------------------------------- rasgos que la librería no trae

_ojo_base = cara._ojo
_acc_base = cara._accesorios
_torso_base = rig._torso
_pierna_base = rig._pierna
_figura_base = rig.figura


def _ojo(lado, psi, e, p, mirada, uid, o, parpadeo):
    """Heterocromía: rojo a la izquierda de la pantalla, verde a la derecha."""
    if "hetero" in p.accesorios:
        p = p.con(ojos="#e0262c" if lado < 0 else "#27c464")
    return _ojo_base(lado, psi, e, p, mirada, uid, o, parpadeo)


def _llama_d(cx, base, ancho, alto, puntas=5, semilla=0):
    """Contorno de una llama de varias lenguas, apoyada en `base`."""
    rnd = random.Random(semilla)
    x0 = cx - ancho / 2
    paso = ancho / puntas
    d = f"M {f(x0)} {f(base)} "
    for i in range(puntas):
        centro = 1 - abs((i + 0.5) / puntas - 0.5) * 1.1
        h = alto * centro * rnd.uniform(0.75, 1.15)
        px = x0 + paso * (i + 0.5) + rnd.uniform(-0.3, 0.5) * paso
        d += (f"C {f(x0 + paso * i - paso * .25)} {f(base - h * .5)} {f(px - paso * .1)} {f(base - h * .65)} {f(px)} {f(base - h)} "
              f"C {f(px - paso * .05)} {f(base - h * .6)} {f(x0 + paso * (i + 1.3))} {f(base - h * .45)} "
              f"{f(x0 + paso * (i + 1))} {f(base - (h * .22 if i < puntas - 1 else 0))} ")
    return d + f"Q {f(cx)} {f(base + alto * .22)} {f(x0)} {f(base)} Z"


def _baile(periodo, desfase=0.0):
    return ciclo("scale", ["1 1", "0.93 1.14", "1.06 0.9", "1 1"], periodo, desfase)


def _nodo_llama(base, ancho, alto, color, semilla, o=0.0, periodo=0.6, cx=0):
    """La llama como `Nodo`, para colgarla de un cuerpo o una cabeza que se anima."""
    n = N("path", d=_llama_d(0, 0, ancho, alto, 5, semilla), fill=color,
          stroke=TINTA if o else "none", stroke_width=o, stroke_linejoin="round")
    return N("g", [N("g", [n], extra=_baile(periodo, semilla * 0.17))], transform=f"translate({f(cx)} {f(base)})")


def _accesorios(p, psi, o):
    ac = p.accesorios
    s = math.sin(psi)
    extra = []
    pt = lambda lado, rad=92: cara._proy(lado, psi, rad)
    if "laurel" in ac:
        # dos ramas de hojas doradas que suben desde las sienes
        for lado in (-1, 1):
            for i in range(6):
                x = lado * (104 - i * 17) + 18 * s
                y = -46 - 50 * math.sin((i + 1) / 7 * math.pi / 2 + 0.15)
                giro = lado * (-62 + i * 12)
                hoja = N("path", d="M 0 14 C -15 4 -12 -18 0 -28 C 12 -18 15 4 0 14 Z",
                         fill="#f2c945" if i % 2 else "#d99a1f", stroke=TINTA, stroke_width=o * 0.55,
                         stroke_linejoin="round")
                extra.append(T("translate", f"{f(x)} {f(y)}", T("rotate", f(giro), hoja)))
    if "corona_fuego" in ac:
        extra.append(G(_nodo_llama(-92, 210, 130, "#e0461a", 3, o * .8, 0.65, 8 * s),
                       _nodo_llama(-96, 150, 92, "#ff9a22", 4, 0, 0.5, 8 * s),
                       _nodo_llama(-98, 80, 52, "#ffd23f", 6, 0, 0.4, 8 * s)))
        extra.append(N("path", d=f"M -98 -78 Q {f(30 * s)} -126 98 -78 L 92 -60 Q {f(30 * s)} -104 -92 -60 Z",
                       fill="#2a1a20", stroke=ORO, stroke_width=o * .7, stroke_linejoin="round"))
    if "barba_larga" in ac:
        cx = 74 * s
        col = p.pelo[1]
        extra.append(N("path", d=(f"M {f(cx - 66)} 82 C {f(cx - 82)} 134 {f(cx - 40)} 140 {f(cx - 34)} 172 "
                                  f"C {f(cx - 14)} 154 {f(cx - 6)} 168 {f(cx)} 196 C {f(cx + 6)} 168 {f(cx + 14)} 154 {f(cx + 34)} 172 "
                                  f"C {f(cx + 40)} 140 {f(cx + 82)} 134 {f(cx + 66)} 82 Q {f(cx)} 118 {f(cx - 66)} 82 Z"),
                       fill=col, stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(cx - 30)} 118 q 6 22 2 36 M {f(cx + 30)} 118 q -6 22 -2 36 M {f(cx)} 126 v 40",
                       fill="none", stroke=claro(col, 0.25), stroke_width=o * .7, stroke_linecap="round"))
    if "flores" in ac:
        for i, (x, y, rr, col) in enumerate(((-88, -68, 24, "#ff7fa8"), (-50, -102, 19, "#fff2f4"),
                                             (-6, -116, 16, "#ffd23f"), (86, -70, 22, "#ff9ec0"))):
            x += 14 * s
            pet = [N("circle", cx=x + rr * .62 * math.cos(a), cy=y + rr * .62 * math.sin(a), r=rr * .52, fill=col,
                     stroke=TINTA, stroke_width=o * .45) for a in [k * math.tau / 5 - 1.2 for k in range(5)]]
            extra.append(G(*pet, N("circle", cx=x, cy=y, r=rr * .34, fill="#f0a818", stroke=TINTA, stroke_width=o * .4)))
    if "cuernos_luna" in ac:
        for lado in (-1, 1):
            x = lado * 58 + 20 * s
            d = (f"M {f(x - lado * 8)} -96 C {f(x + lado * 60)} -110 {f(x + lado * 80)} -186 {f(x + lado * 30)} -232 "
                 f"C {f(x + lado * 46)} -180 {f(x + lado * 24)} -142 {f(x - lado * 26)} -122 Z")
            extra.append(N("path", d=d, fill="#e8ecff", stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        extra.append(N("circle", cx=26 * s, cy=-82, r=9, fill="#e8ecff", stroke=TINTA, stroke_width=o * .6))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = pt(lado * 0.43, 85)
            xo = x + lado * 24 * k
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -20 l {f(lado * 15 * k)} -7 M {f(xo)} -12 l {f(lado * 15 * k)} -1",
                           fill="none", stroke=TINTA, stroke_width=o * .9, stroke_linecap="round", opacity=vis))
    if "casco" in ac:
        extra.append(N("path", d=f"M {f(-92 - 20 * s)} -118 C -60 -206 80 -206 {f(96 - 30 * s)} -104 L {f(70 - 20 * s)} -112 C 40 -156 -40 -156 {f(-70 - 10 * s)} -112 Z",
                       fill=ROJO, stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        extra.append(N("path", d="M -112 -38 C -122 -172 122 -172 112 -38 L 92 -52 C 60 -74 24 -76 0 -62 C -24 -76 -60 -74 -92 -52 Z",
                       fill="#e8b33c", stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(80 * s)} -62 V -30 M -90 -92 Q 0 -126 90 -92", fill="none",
                       stroke="#8a6420", stroke_width=o * 1.4, stroke_linecap="round"))
    return G(_acc_base(p, psi, o), *extra)


def _xy(esq, x, y, z):
    return esq.xy(esq._torso((x, y, z)))


def _poli(esq, puntos, color, o, **mas):
    q = [_xy(esq, *p) for p in puntos]
    return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=color,
             stroke=TINTA, stroke_width=o, stroke_linejoin="round", **mas)


def _curva(esq, puntos, color, ancho, **mas):
    q = [_xy(esq, *p) for p in puntos]
    return N("path", d=suave(q, cerrado=False), fill="none", stroke=color, stroke_width=ancho,
             stroke_linecap="round", stroke_linejoin="round", **mas)


def _falda(esq, color, o, largo=96, vuelo=1.0):
    a = esq.p.corpulencia
    return _poli(esq, [(-58 * a, 8, 24), (0, 12, 50), (58 * a, 8, 24), (82 * a * vuelo, -largo, 20),
                       (34 * a, -largo - 14, 46), (0, -largo + 2, 50), (-34 * a, -largo - 14, 46),
                       (-82 * a * vuelo, -largo, 20)], color, o * 1.2)


def _torso(esq, uid, o, luz):
    p = esq.p
    a = p.corpulencia
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
    if p.superior == "toga":
        esq.p = p.con(color=p.piel, superior="desnudo")
        base = _torso_base(esq, uid, o, luz)
        esq.p = p
        hijos = [base,
                 _curva(esq, [(-56 * a, 128, 44), (-30 * a, 112, 52), (-4, 124, 54)], oscuro(p.piel, .3), o * .8, opacity=frente),
                 # la toga cruza del hombro izquierdo a la cadera derecha
                 _poli(esq, [(-70 * a, 184, 20), (-26, 194, 36), (64 * a, 70, 44), (70 * a, 0, 30),
                             (-66 * a, 0, 30), (-78 * a, 100, 34)], p.color, o * 1.2),
                 _curva(esq, [(-26, 192, 40), (20, 134, 54), (62 * a, 72, 48)], ORO, o * 2.2),
                 _curva(esq, [(-50 * a, 150, 46), (-6, 70, 54), (16 * a, 8, 50)], oscuro(p.color, .3), o * 1.1),
                 _falda(esq, p.color, o, 112, 1.0)]
        for x in (-34, 8, 44):
            hijos.append(_curva(esq, [(x * a * .7, -10, 52), (x * a * 1.2, -100, 46)], oscuro(p.color, .32), o))
        hijos.append(_curva(esq, [(-80 * a, -104, 22), (0, -104, 52), (80 * a, -104, 22)], ORO, o * 2))
        hijos.append(_curva(esq, [(-64 * a, 6, 30), (0, -2, 54), (64 * a, 6, 30)], TINTA, 34))
        hijos.append(_curva(esq, [(-64 * a, 6, 30), (0, -2, 54), (64 * a, 6, 30)], "#4a2a1c", 24))
        x, y = _xy(esq, 0, -2, 58)
        hijos.append(N("circle", cx=x, cy=y, r=18, fill=ORO, stroke=TINTA, stroke_width=o, opacity=frente))
        x, y = _xy(esq, -64 * a, 178, 26)
        hijos.append(N("circle", cx=x, cy=y, r=34, fill=ORO, stroke=TINTA, stroke_width=o * 1.2))
        hijos.append(N("circle", cx=x, cy=y, r=14, fill="#7a1220", stroke=TINTA, stroke_width=o * .7))
        return G(*hijos)
    base = _torso_base(esq, uid, o, luz)
    if p.superior != "tunica":
        return base
    filo = {"hades": ORO, "nix": "#b9c6ff", "persefone": "#f3e08a"}.get(p.nombre, ORO)
    largo = min(262, max(90, esq.pelvis[1] - 24))
    hijos = [base, _falda(esq, p.color, o, largo, 0.96)]
    for x in (-30, 6, 38):
        hijos.append(_curva(esq, [(x * a * .6, -20, 52), (x * a * 1.25, -largo + 30, 44)], oscuro(p.color, 0.26), o * 1.1))
    hijos.append(_curva(esq, [(-80 * a, -largo + 8, 22), (0, -largo + 8, 52), (80 * a, -largo + 8, 22)], filo, o * 2.2))
    hijos.append(_curva(esq, [(-62 * a, 30, 34), (0, 24, 52), (62 * a, 30, 34)], filo, o * 2.6))
    hijos.append(_curva(esq, [(-40 * a, 190, 30), (0, 138, 54), (40 * a, 190, 30)], filo, o * 2.0))
    x, y = _xy(esq, -56 * a, 176, 34)
    hijos.append(N("circle", cx=x, cy=y, r=16 * a, fill=filo, stroke=TINTA, stroke_width=o, opacity=frente))
    if p.nombre == "hades":
        x, y = _xy(esq, 0, 124, 60)
        craneo = [N("circle", cx=x, cy=y, r=27, fill="#e9e4da", stroke=TINTA, stroke_width=o, opacity=frente),
                  N("rect", x=x - 14, y=y + 18, width=28, height=18, rx=5, fill="#e9e4da", stroke=TINTA,
                    stroke_width=o, opacity=frente),
                  N("circle", cx=x - 10, cy=y, r=7, fill="#8a1420", opacity=frente),
                  N("circle", cx=x + 10, cy=y, r=7, fill="#8a1420", opacity=frente)]
        hijos += craneo
    if "estrellas" in p.accesorios:
        rnd = random.Random(4)
        for i in range(16):
            x, y = _xy(esq, rnd.uniform(-52, 52) * a, rnd.uniform(-225, 130), 56)
            hijos.append(N("circle", cx=x, cy=y, r=rnd.uniform(3, 6.5), fill="#eef2ff", opacity=frente,
                           extra=f'<animate attributeName="opacity" dur="{rnd.uniform(1, 2.2):.1f}s" '
                                 f'repeatCount="indefinite" values="1;0.2;1"/>' if i % 2 and frente else ""))
    return G(*hijos)


def _pierna(esq, n, o, luz):
    base = _pierna_base(esq, n, o, luz)
    if "llamas" not in esq.p.accesorios:
        return base
    t = esq.proy(esq.piernas3[n][2])
    k = t[2]
    semilla = 11 if n == "a" else 17
    detras = T("translate", f"{f(t[0])} {f(t[1] + 30 * k)}",
               _nodo_llama(0, 116 * k, 130 * k, "#e8461a", semilla, o * .8, 0.55))
    delante = T("translate", f"{f(t[0])} {f(t[1] + 36 * k)}",
                G(_nodo_llama(0, 92 * k, 70 * k, "#ff9a22", semilla + 1, 0, 0.45),
                  _nodo_llama(0, 56 * k, 40 * k, "#ffe05a", semilla + 2, 0, 0.35)))
    return G(detras, base, delante)


def _capa_nodo(esq, o):
    a = esq.p.corpulencia
    pts = [(-62 * a, 188, -30), (62 * a, 188, -30), (104 * a, 40, -60), (150 * a, -170, -70),
           (80 * a, -140, -70), (40 * a, -200, -70), (-20, -150, -70), (-86 * a, -190, -70), (-92 * a, 40, -55)]
    q = [_xy(esq, *p) for p in pts]
    cx, cy = _xy(esq, 0, 180, -30)
    ala = N("path", d=suave(q, tension=0.5), fill="#8c121e", stroke=TINTA, stroke_width=o * 1.6,
            stroke_linejoin="round")
    pliegues = [_curva(esq, [(x * a * .4, 160, -40), (x * a, -130, -60)], "#5a0a14", o * 1.4) for x in (-60, 20, 92)]
    ondea = ciclo("skewX", ["0", "3", "0", "-2", "0"], 1.7)
    # ondea alrededor de los hombros: se lleva el origen allí y se devuelve
    return T("translate", f"{f(cx)} {f(cy)}",
             N("g", [T("translate", f"{f(-cx)} {f(-cy)}", ala, *pliegues)], extra=ondea))


def _figura(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    arbol = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    if "capa" not in esq.p.accesorios:
        return arbol
    psi = (orden or rig._orden(esq))[3]
    capa = _capa_nodo(esq, o)
    return G(arbol, capa) if math.cos(psi) < -0.3 else G(capa, arbol)


cara._ojo = _ojo
cara._accesorios = _accesorios
rig._torso = _torso
rig._pierna = _pierna
rig.figura = _figura


# ================================================================ utilidades

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4, desde=1):
    return (f'<g opacity="{desde}"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" values="{desde};0"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.6, dur=0.3):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def at(x, y, svg, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{svg}</g>'


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return at(x, y, escribir([arbol]), s)


def actor_svg(uid, actor, enc, dur):
    """El SVG de un actor para envolverlo en más de un grupo."""
    return Plano(uid, dur)._actor(0, actor, enc)


def llama(uid, x, y, s=1.0, semilla=1, brillo=True, cols=("#d8401a", "#ff8a22", "#ffd23f")):
    out = atm.brillo(uid + f"f{semilla}", x, y - 60 * s, 170 * s, 190 * s, cols[1], 0.55) if brillo else ""
    for i, (w, h, per, borde) in enumerate(((150, 210, 0.8, 6), (104, 150, 0.62, 0), (56, 84, 0.47, 0))):
        b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
        out += (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>{_baile(per, semilla * .13 + i * .2)}'
                f'<path d="{_llama_d(0, 0, w, h, 4, semilla + i)}" fill="{cols[i]}"{b}/></g></g>')
    return out


FUEGO_VERDE = ("#3a8a2a", "#9ad632", "#f2f27a")


def cielo(uid, hz, paradas):
    return (esc._grad(f"{uid}cielo", paradas)
            + r(X0, hz + 60, X1 - X0, H, paradas[-1][1])
            + r(X0, -200, X1 - X0, hz + 280, f"url(#{uid}cielo)"))


def columna(x, base, alto, ancho=90, color="#c9b497", rota=False):
    top = base - alto
    out = r(x - ancho * .7, base - 26, ancho * 1.4, 34, color, 6)
    if rota:
        out += p_(f"M {x - ancho / 2} {base - 26} V {top + 20} L {x - ancho * .2} {top + 56} L {x} {top} "
                  f"L {x + ancho * .24} {top + 44} L {x + ancho / 2} {top + 10} V {base - 26} Z", color, 6)
    else:
        out += r(x - ancho / 2, top, ancho, alto - 26, color, 6)
        out += r(x - ancho * .74, top - 34, ancho * 1.48, 38, color, 6, 6)
    for dx in (-.22, .08, .3):
        out += p_(f"M {x + ancho * dx} {top + 60} V {base - 40}", borde=ancho * .09, color=oscuro(color, 0.28))
    return out


def rio(uid, y, color="#c2101f", claro_="#ff5a4a", fondo=None, alto=None, n=26, semilla=3, hondo="#5a0410"):
    """Río con crestas que se desplazan y burbujas."""
    y1 = y + (alto or (H + 200 - y))

    def onda(yy, amp, paso, col, per, sentido, grosor=0):
        d = f"M {X0 - 240} {yy} "
        x = X0 - 240
        while x < X1 + 240:
            d += f"q {paso / 4} {-amp} {paso / 2} 0 q {paso / 4} {amp} {paso / 2} 0 "
            x += paso
        d += f"V {y1} H {X0 - 240} Z"
        b = f' stroke="{col}" stroke-width="{grosor}"' if grosor else ""
        return (f'<g>{ciclo("translate", ["0 0", f"{paso * sentido} 0"], per, curvas="0.33 0.33 0.66 0.66")}'
                f'<path d="{d}" fill="{fondo or col if grosor else col}"{b}/></g>')

    out = (f'<g>{p_(f"M {X0} {y} H {X1} V {y1} H {X0} Z", color)}{onda(y, 18, 240, color, 3.2, 1)}'
           + onda(y + 70, 14, 200, mezcla(color, hondo, .4), 2.6, -1) + onda(y + 190, 16, 240, mezcla(color, hondo, .75), 3.6, 1))
    rnd = random.Random(semilla)
    for i in range(n):
        x, yy = rnd.uniform(60, 960), rnd.uniform(y + 10, min(y1, H) - 40)
        w = rnd.uniform(24, 90)
        out += (f'<path d="M {f(x)} {f(yy)} q {f(w / 2)} -10 {f(w)} 0" fill="none" stroke="{claro_}" stroke-width="6" '
                f'stroke-linecap="round" opacity="0.2"><animate attributeName="opacity" dur="{rnd.uniform(1, 2.4):.1f}s" '
                f'repeatCount="indefinite" values="0.15;0.9;0.15"/></path>')
    for i in range(8):
        x, yy, per = rnd.uniform(80, 940), rnd.uniform(y + 40, min(y1, H) - 80), rnd.uniform(1.2, 2.4)
        out += (f'<circle cx="{f(x)}" cy="{f(yy)}" r="4" fill="none" stroke="{claro_}" stroke-width="4">'
                f'<animate attributeName="r" dur="{per:.1f}s" repeatCount="indefinite" values="2;18"/>'
                f'<animate attributeName="opacity" dur="{per:.1f}s" repeatCount="indefinite" values="0.9;0"/></circle>')
    return out + "</g>"


def gotas(semilla, x0, x1, y0, y1, n=26, color="#ffb4a8", caida=260):
    """Gotas que escurren: van cayendo en bucle y se apagan."""
    rnd = random.Random(semilla)
    out = ""
    d = "M 0 -16 C 4 -6 10 0 10 7 C 10 13 5 17 0 17 C -5 17 -10 13 -10 7 C -10 0 -4 -6 0 -16 Z"
    for _ in range(n):
        x, y, s, per = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(.5, 1.1), rnd.uniform(.7, 1.3)
        b = rnd.uniform(0, per)
        out += (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>'
                f'<path d="{d}" fill="{color}" stroke="{TINTA}" stroke-width="3"/>'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(per)}s" begin="{f(-b)}s" '
                f'repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines="{ARRANCA}" values="0 0;0 {caida}"/>'
                f'<animate attributeName="opacity" dur="{f(per)}s" begin="{f(-b)}s" repeatCount="indefinite" '
                f'keyTimes="0;0.7;1" values="1;1;0"/></g></g>')
    return out


def chorro(x, y, t, n=20, color="#ff7a6a", semilla=2, alcance=1.0):
    """Salpicadura: gotas que saltan hacia fuera en `t`."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        a = math.radians(rnd.uniform(-170, -10))
        d = rnd.uniform(130, 390) * alcance
        rr = rnd.uniform(9, 24)
        out += aparece(
            f'<circle cx="{x}" cy="{y}" r="{f(rr)}" fill="{color}" stroke="{TINTA}" stroke-width="4">'
            f'<animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="0.8s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;0.55;1" keySplines="{LLEGA};{ARRANCA}" '
            f'values="0 0;{f(math.cos(a) * d * .7)} {f(math.sin(a) * d)};{f(math.cos(a) * d)} {f(math.sin(a) * d * .3 + 160)}"/>'
            f'<animate attributeName="opacity" begin="{f(t + .5)}s" dur="0.35s" fill="freeze" values="1;0"/></circle>', t, .05)
    return out


def nube(x, y, s, color, per=8, dx=40, borde="#e8b86a"):
    d = "M -190 36 C -214 -30 -120 -60 -90 -28 C -80 -100 40 -112 62 -34 C 104 -76 196 -40 184 36 Z"
    return (f'<g transform="translate({x} {y}) scale({s})"><g>{ciclo("translate", ["0 0", f"{dx} 0", "0 0"], per)}'
            f'<path d="{d}" fill="{color}" stroke="{borde}" stroke-width="6"/></g></g>')


def estrellas(semilla, n, y0, y1, color="#eef2ff"):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        out += (f'<circle cx="{f(rnd.uniform(0, W))}" cy="{f(rnd.uniform(y0, y1))}" r="{f(rnd.uniform(1.5, 4))}" fill="{color}">'
                f'<animate attributeName="opacity" dur="{rnd.uniform(1.2, 3):.1f}s" repeatCount="indefinite" values="1;0.2;1"/></circle>')
    return out


def mosaico(uid, y, color, junta, paso=96):
    """Suelo en perspectiva con juntas."""
    out = r(X0, y, X1 - X0, H + 200 - y, color)
    yy, h = y, 26
    while yy < H + 100:
        out += p_(f"M {X0} {yy} H {X1}", borde=5, color=junta)
        yy += h
        h *= 1.35
    for i in range(-9, 10):
        out += p_(f"M {512 + i * paso * .6} {y} L {512 + i * paso * 2.6} {H + 100}", borde=5, color=junta)
    return out


# ---------------------------------------------------------------- escenarios del inframundo

def casa_hades(uid, hz=900, estigia=True, puerta=True):
    """Salón rojo y negro con columnas, braseros y el río Estigia al pie."""
    fondo = (cielo(uid, hz, [(0, "#0d0308"), (0.55, "#35060f"), (1, "#8a1420")])
             + atm.brillo(uid + "h", 512, hz - 250, 560, 560, "#ff3a28", 0.55))
    if puerta:
        fondo += (p_(f"M 322 {hz} V {hz - 420} Q 512 {hz - 660} 702 {hz - 420} V {hz} Z", "#1a0308", 12)
                  + p_(f"M 372 {hz} V {hz - 400} Q 512 {hz - 570} 652 {hz - 400} V {hz} Z", "#7a101c", 8)
                  + atm.brillo(uid + "pu", 512, hz - 220, 200, 320, "#ff6a3a", 0.6))
    for x in (40, 215, 809, 984):
        fondo += columna(x, hz + 6, 640 if x in (40, 984) else 560, 86 if x in (40, 984) else 66, "#3c1420")
    for x, y in ((128, hz - 420), (896, hz - 420)):
        fondo += p_(f"M {x - 54} {y - 170} H {x + 54} V {y + 120} L {x} {y + 74} L {x - 54} {y + 120} Z", "#8a1220", 7)
        fondo += f'<circle cx="{x}" cy="{y - 40}" r="28" fill="none" stroke="{ORO}" stroke-width="9"/>'
    medio = mosaico(uid, hz, "#22090f", "#5a1a22")
    medio += p_(f"M 432 {hz} H 592 L 790 {H + 100} H 234 Z", "#35123a", 7) + p_(
        f"M 452 {hz} L 300 {H + 100} M 572 {hz} L 724 {H + 100}", borde=8, color=ORO, op=0.7)
    for i, x in enumerate((96, 928)):
        medio += p_(f"M {x - 52} {hz + 10} L {x - 66} {hz - 66} H {x + 66} L {x + 52} {hz + 10} Z", "#6a4a24", 7)
        medio += llama(uid, x, hz - 64, 0.85, 21 + i)
    if estigia:
        medio += rio(uid, 1210)
    return esc.Capas(fondo, medio, atm.polvo(8, 26, "#ff8a5a", 300, 1300, 0.7))


def tartaro(uid, hz=900):
    """Laberinto de piedra verde-dorado con fuegos verdes."""
    fondo = (cielo(uid, hz, [(0, "#06140c"), (0.55, "#173a1e"), (1, "#8a8a2a")])
             + atm.brillo(uid + "t", 512, hz - 280, 520, 480, "#c8e04a", 0.55)
             + esc.ladrillos(uid + "a", X0, hz - 330, 420, 330, "#3a5a32", "#16260f", 1.3)
             + esc.ladrillos(uid + "b", 744, hz - 420, 420, 420, "#3a5a32", "#16260f", 1.3)
             + esc.ladrillos(uid + "c", 280, hz - 190, 464, 190, "#4e6a34", "#1c2e12", 1.0))
    for x, y, w in ((X0, hz - 340, 420), (744, hz - 430, 420), (280, hz - 204, 464)):
        fondo += r(x, y, w, 22, "#c8a84a", 7)
    medio = mosaico(uid, hz, "#2e4426", "#16260f", 110)
    for i, (x, y, s) in enumerate(((120, hz + 20, .8), (910, hz + 10, .95), (380, hz - 204, .45), (660, hz - 204, .45))):
        medio += llama(uid, x, y, s, 31 + i, True, FUEGO_VERDE)
    return esc.Capas(fondo, medio, atm.polvo(5, 30, "#e8f07a", 300, 1300, 0.8))


def asfodelo(uid, hz=820):
    """Ríos de lava naranja con islotes de roca."""
    fondo = (cielo(uid, hz, [(0, "#1c0604"), (0.55, "#8a2408"), (1, "#ffb02a")])
             + atm.brillo(uid + "a", 512, hz - 80, 640, 380, "#ffd23f", 0.7)
             + p_(f"M {X0} {hz} L -40 {hz - 250} L 90 {hz - 170} L 180 {hz - 380} L 300 {hz - 120} L 420 {hz} Z", "#4a140a", 7)
             + p_(f"M 610 {hz} L 720 {hz - 190} L 800 {hz - 140} L 880 {hz - 420} L 1000 {hz - 200} L {X1} {hz - 260} V {hz} Z", "#4a140a", 7)
             + atm.humo(uid, 180, hz - 360, "#2a100a", 5, 300, 3.6, 1.4) + atm.humo(uid, 880, hz - 400, "#2a100a", 5, 300, 4.1, 1.4))
    medio = rio(uid, hz, "#ff7a10", "#ffe98a", hondo="#a82404", semilla=9, n=30)
    return esc.Capas(fondo, medio, atm.polvo(9, 40, "#ffd27a", 200, 1400, 0.95))


def roca(x, y, w, h=120, color="#3a1810"):
    return (p_(f"M {x - w / 2} {y} Q {x - w * .3} {y - 26} {x} {y - 18} Q {x + w * .34} {y - 30} {x + w / 2} {y} "
               f"L {x + w * .34} {y + h} L {x - w * .1} {y + h * .8} L {x - w * .36} {y + h * 1.1} Z", color, 8)
            + p_(f"M {x - w / 2 + 14} {y} Q {x} {y - 24} {x + w / 2 - 14} {y}", borde=9, color="#ff9a3a"))


def flor(x, y, s, col, per=2.0, fase=0.0):
    pet = "".join(f'<circle cx="{f(13 * math.cos(k * math.tau / 5))}" cy="{f(13 * math.sin(k * math.tau / 5))}" r="11" '
                  f'fill="{col}" stroke="{TINTA}" stroke-width="3"/>' for k in range(5))
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>{ciclo("rotate", ["-7", "7", "-7"], per, fase)}'
            f'<path d="M 0 0 Q 6 26 0 50" fill="none" stroke="#2f7a3a" stroke-width="7"/>{pet}'
            f'<circle r="8" fill="#ffc21f" stroke="{TINTA}" stroke-width="3"/></g></g>')


def flores(semilla, n, y0, y1, x0=30, x1=1000, s=1.0):
    rnd = random.Random(semilla)
    pts = sorted((rnd.uniform(y0, y1), rnd.uniform(x0, x1)) for _ in range(n))
    return "".join(flor(x, y, s * (.55 + .75 * (y - y0) / max(1, y1 - y0)),
                        rnd.choice(("#ff7fa8", "#fff2f4", "#ffd23f", "#b58cff", "#ff6a5a")),
                        rnd.uniform(1.6, 2.8), rnd.random()) for y, x in pts)


def arbol(x, base, s, flor_="#ffc4d8"):
    out = p_("M -26 0 Q -10 -130 -40 -230 L -8 -214 L 0 -280 L 18 -200 L 56 -240 Q 16 -130 28 0 Z", "#6a4230", 8)
    for cx, cy, rr in ((-86, -270, 74), (10, -340, 92), (92, -266, 70), (-10, -262, 76)):
        out += f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{flor_}" stroke="{TINTA}" stroke-width="7"/>'
    for cx, cy in ((-70, -300), (20, -380), (80, -290), (-6, -270), (40, -330)):
        out += f'<circle cx="{cx}" cy="{cy}" r="13" fill="#fff2f6"/>'
    return at(x, base, out, s)


def nieve(semilla, n=70):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y, rr, per = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(3, 8), rnd.uniform(3.5, 7)
        out += (f'<circle cx="{f(x)}" cy="-20" r="{f(rr)}" fill="#ffffff" opacity="0.9">'
                f'<animate attributeName="cy" dur="{f(per)}s" begin="{f(-y / H * per)}s" repeatCount="indefinite" values="-20;{H + 20}"/>'
                f'<animate attributeName="cx" dur="{f(per / 2)}s" repeatCount="indefinite" values="{f(x)};{f(x + 28)};{f(x)}"/></circle>')
    return out


def superficie(uid, hz=860, arboles=True):
    """Amanecer, nieve y flores: el contraste con el inframundo."""
    sol_y = hz - 190
    rayos = "".join(p_(f"M 512 {sol_y} L {f(512 + 900 * math.cos(a - .06))} {f(sol_y + 900 * math.sin(a - .06))} "
                       f"L {f(512 + 900 * math.cos(a + .06))} {f(sol_y + 900 * math.sin(a + .06))} Z", "#fff6d0", op=0.22)
                    for a in [math.pi + i * math.pi / 8 for i in range(1, 8)])
    fondo = (cielo(uid, hz, [(0, "#4a6ac8"), (0.45, "#c88ac0"), (0.75, "#ffb488"), (1, "#ffe9a8")])
             + f'<g>{rayos}<animate attributeName="opacity" dur="3s" repeatCount="indefinite" values="0.6;1;0.6"/></g>'
             + atm.brillo(uid + "s", 512, sol_y, 420, 360, "#fff2b0", 0.95)
             + anim("translate", [0, 3], ["0 80", "0 0"], 6, f'<circle cx="512" cy="{sol_y}" r="112" fill="#fff0a0"/>', SUAVE)
             + p_(f"M {X0} {hz} L 40 {hz - 260} L 190 {hz - 110} L 300 {hz - 220} L 470 {hz} Z", "#a8a8dc", 7)
             + p_(f"M 560 {hz} L 740 {hz - 280} L 860 {hz - 130} L 980 {hz - 230} L {X1} {hz} Z", "#a8a8dc", 7)
             + p_(f"M -2 {hz - 190} L 40 {hz - 260} L 96 {hz - 204} L 60 {hz - 214} L 40 {hz - 190} L 20 {hz - 214} Z", "#ffffff", 5)
             + p_(f"M 694 {hz - 208} L 740 {hz - 280} L 790 {hz - 210} L 756 {hz - 226} L 738 {hz - 200} L 718 {hz - 228} Z", "#ffffff", 5))
    medio = (p_(f"M {X0} {hz} Q 260 {hz - 60} 520 {hz + 10} Q 800 {hz + 50} {X1} {hz - 30} V {H + 200} H {X0} Z", "#f2f4ff", 8)
             + p_(f"M {X0} {hz + 210} Q 340 {hz + 130} 620 {hz + 230} Q 870 {hz + 300} {X1} {hz + 200} V {H + 200} H {X0} Z", "#7cc46a", 8))
    if arboles:
        medio += arbol(90, hz + 60, 1.05) + arbol(950, hz + 40, .9, "#ffdce8")
    medio += flores(6, 40, hz + 260, 1500)
    return esc.Capas(fondo, medio, nieve(3, 46))


def salida(uid, hz=900):
    """La puerta de salida: roca roja y, al fondo, la nieve y el amanecer."""
    hueco = f"M 210 {hz} V {hz - 420} Q 512 {hz - 760} 814 {hz - 420} V {hz} Z"
    dentro = (cielo(uid + "c", hz, [(0, "#6a7ad8"), (0.6, "#ffb488"), (1, "#fff0b8")])
              + atm.brillo(uid + "s", 512, hz - 250, 300, 300, "#fff6c0", 1.0)
              + p_(f"M 200 {hz - 90} Q 360 {hz - 190} 520 {hz - 110} Q 690 {hz - 200} 830 {hz - 110} V {hz} H 200 Z", "#f2f4ff", 6)
              + nieve(11, 40))
    fondo = (r(X0, -200, X1 - X0, hz + 200, "#2a0a10")
             + f'<defs><clipPath id="{uid}hueco"><path d="{hueco}"/></clipPath></defs>'
             + f'<g clip-path="url(#{uid}hueco)">{dentro}</g>'
             + p_(hueco, borde=22, color="#7a3040") + p_(hueco, borde=8)
             + columna(150, hz + 4, 500, 80, "#5a2430", True) + columna(874, hz + 4, 500, 80, "#5a2430", True))
    medio = mosaico(uid, hz, "#3a1620", "#1c080e") + atm.brillo(uid + "l", 512, hz + 60, 380, 120, "#fff0c0", 0.5)
    return esc.Capas(fondo, medio, atm.polvo(12, 24, "#fff0c0", 300, 1200, 0.8))


def noche(uid, hz=980):
    """El dominio de Nix: cielo morado, luna y niebla."""
    fondo = (cielo(uid, hz, [(0, "#070520"), (0.55, "#241452"), (1, "#5a2a80")])
             + estrellas(14, 80, 60, hz - 60)
             + atm.brillo(uid + "lu", 730, 430, 300, 300, "#cfd8ff", 0.6)
             + f'<path d="M 790 300 A 150 150 0 1 0 800 560 A 120 120 0 1 1 790 300 Z" fill="#f4f0ff" stroke="{TINTA}" stroke-width="7"/>')
    medio = (r(X0, hz, X1 - X0, H + 200 - hz, "#1a0e3a", 7)
             + columna(90, hz + 20, 600, 80, "#3a2a6a") + columna(940, hz + 20, 560, 74, "#3a2a6a"))
    return esc.Capas(fondo, medio, atm.niebla(uid, 4, hz + 40, "#a88ae8", 0.5, 6, 90))


def contador(uid, valores, y, dur, tam=92):
    """El contador de intentos: cada número sustituye al anterior de un golpe."""
    out = ""
    for i, (t, n) in enumerate(valores):
        rot = rotulo(f"INTENTO {n}", y, tam, "#ffffff", ROJO, t=t)
        if i + 1 < len(valores):
            rot = f'<g>{rot}<set attributeName="opacity" to="0" begin="{f(valores[i + 1][0])}s" fill="freeze"/></g>'
        out += rot
    return out


# ================================================================ planos

def S001():
    """Gancho, primer plano: Zagreus rompe la superficie del Estigia; el contador se dispara."""
    uid, dur = "S001", DUR["S001"]
    escena = casa_hades(uid, 1000, estigia=False, puerta=True)
    base = POSES["de_pie"].con(cabeza_baja=8, brazo_a=((20, 10), (10, 20)), brazo_b=((20, 10), (10, 20)),
                               mano_a="puno", mano_b="puno")
    cerrado = replace(cara.EXPRESIONES["dolor"], parpado=1, lagrima=0, parpado_inf=0.4)
    z = Actor(ZAGREUS, base.con(cabeza_baja=22), Vista(giro=10), cerrado, borde="#ff6a3a", luz=1, parpadeos=(), claves=[
        (0.25, {}), (0.75, {"pose": base.con(cabeza_baja=-4), "expresion": "sorpresa"}),
        (1.5, {"pose": base.con(cabeza_baja=10, cabeza_ladeo=-5), "expresion": "determinacion"}),
        (3.2, {}), (3.9, {"pose": base.con(cabeza_baja=14), "expresion": "furia"})])
    enc = encuadrar("primer", rig.Esqueleto(ZAGREUS, base, z.vista), x=512, ajuste=0.8, dy=250)
    sube = transforma("translate", [0, 0.6, 0.95], ["0 620", "0 -34", "0 0"], dur, [LLEGA, "0.45 0 0.55 1"])
    agua = rio(uid + "w", 1225, semilla=5)
    return Plano(uid, dur, escena, actores=[(z, enc, sube)],
                 delante=agua + chorro(170, 1225, 0.2, 10, semilla=4, alcance=0.6) + chorro(860, 1225, 0.3, 10, semilla=8, alcance=0.6)
                 + gotas(2, 230, 800, 960, 1080, 16, "#ffb4a8", 200),
                 atmosfera=destello(0.0, "#ff2a1a", 0.55, 0.4),
                 rotulos=[contador(uid, [(0.2, 1), (1.0, 2), (1.5, 9), (1.95, 37), (2.4, 88), (2.85, 156), (3.35, 300)], 340, dur)],
                 vineta=0.65, foco=(512, 760), t_foto=4.0)


def S002():
    """General en contrapicado: Hades, enorme en su trono; Zagreus pequeño ante él."""
    uid, dur = "S002", DUR["S002"]
    escena = casa_hades(uid, 1080, estigia=False, puerta=False)
    trono = (p_("M 250 1080 V 470 Q 380 500 400 380 L 512 500 L 624 380 Q 644 500 774 470 V 1080 Z", "#2a0d14", 12)
             + p_("M 310 1080 V 560 Q 512 470 714 560 V 1080 Z", "#5a0c18", 8)
             + r(200, 900, 130, 190, "#3a141c", 10, 16) + r(694, 900, 130, 190, "#3a141c", 10, 16)
             + p_("M 160 1090 H 864 V 1150 H 160 Z", "#3a141c", 10) + p_("M 100 1150 H 924 V 1220 H 100 Z", "#2a0d14", 10)
             + llama(uid, 265, 902, .55, 51) + llama(uid, 759, 902, .55, 55))
    sentado = POSES["de_pie"].con(brazo_a=((26, 14), (-4, 60)), brazo_b=((26, 14), (-4, 60)), mano_a="puno", mano_b="puno",
                                  cabeza_baja=14)
    h = Actor(HADES, sentado, Vista(giro=0, picado=-12), "neutral", (0, 0.4), borde="#ff6a2a", luz=1, claves=[
        (0.6, {}), (1.4, {"expresion": "desprecio", "pose": sentado.con(cabeza_baja=20, cabeza_ladeo=-5)}),
        (2.6, {}), (3.3, {"expresion": "furia"})])
    e_h = Encuadre(512, 1110, 1.02)
    zag = Actor(ZAGREUS, POSES["decidido"], Vista(giro=155), "determinacion", borde="#ffb35a", luz=1, claves=[
        (1.0, {}), (1.7, {"pose": POSES["decidido"].con(brazo_b=((24, 20), (20, 50)))})])
    entra = transforma("translate", [0, 0.8], ["-120 30", "0 0"], dur, LLEGA)
    return Plano(uid, dur, escena, detras=trono,
                 actores=[(h, e_h, transforma("translate", [0, 0.7], ["0 50", "0 0"], dur, LLEGA)),
                          (zag, Encuadre(200, 1410, 0.66), entra)],
                 rotulos=[rotulo("HADES", 330, 100, t=0.5, caja=ROJO)],
                 vineta=0.6, foco=(512, 700), t_foto=3.4)


def _brazo_detalle(mx, my, ang, piel, manga=None, k=4.6, forma="sujeta", espejo=1, largo=620, o=7, ancho=1.0):
    """Antebrazo y mano grandes que entran en cuadro; `ang` es hacia dónde apuntan los dedos."""
    a = math.radians(ang)
    codo = (mx - math.cos(a) * largo, my - math.sin(a) * largo)
    out = p_(capsula(codo, 90 * ancho, (mx, my), 17 * k * ancho), piel, 12)
    if manga:
        medio = (mx - math.cos(a) * largo * .45, my - math.sin(a) * largo * .45)
        out += p_(capsula(codo, 120 * ancho, medio, 96 * ancho), manga, 12)
    return out + escribir([manos.mano(forma, (mx, my), a, espejo, k, piel, o, oscuro(piel, .2))])


def S003():
    """Detalle: unas manos despliegan un pergamino secreto con el retrato de una mujer."""
    uid, dur = "S003", DUR["S003"]
    fondo = (r(X0, -200, X1 - X0, H + 400, "#1a060c") + atm.brillo(uid + "a", 512, 650, 620, 660, "#ff8a3a", 0.55)
             + columna(90, 1300, 900, 120, "#2e0e18") + columna(940, 1300, 900, 120, "#2e0e18")
             + llama(uid, 110, 420, .8, 61) + llama(uid, 915, 440, .8, 65))
    retrato = (f'<circle cx="0" cy="-20" r="150" fill="#d9b577" stroke="#8a5a2a" stroke-width="10"/>'
               + p_("M -96 100 C -130 -20 -100 -140 0 -142 C 100 -140 130 -20 96 100 Z", "#6a3a22", 7)
               + '<circle cx="0" cy="-30" r="70" fill="#f4d0bb" stroke="#0f0e26" stroke-width="7"/>'
               + p_("M -74 -46 Q -30 -122 74 -56 Q 20 -76 -10 -66 Q -40 -40 -74 -46 Z", "#6a3a22", 6)
               + p_("M -32 -30 q 14 8 28 0 M 8 -30 q 14 8 28 0 M -16 6 q 16 12 32 0", borde=6)
               + p_("M -88 118 Q 0 20 88 118 Z", "#3f9457", 7)
               + "".join(flor(x, y, .9, c, 2.0) for x, y, c in ((-70, -102, "#ff7fa8"), (60, -108, "#fff2f4"))))
    papel = (p_("M -250 -290 H 250 V 290 Q 0 330 -250 290 Z", "#f0dcae", 10)
             + r(-280, -340, 560, 62, "#d9b97a", 10, 30) + r(-280, 280, 560, 62, "#d9b97a", 10, 30)
             + retrato
             + "".join(p_(f"M {-170 + (i % 2) * 20} {y} q 60 -12 120 0 t 130 0 t 70 0", borde=7, color="#8a6a42")
                       for i, y in enumerate((190, 232))))
    duda = aparece('<text x="0" y="20" text-anchor="middle" font-family="Arial Black, Impact" font-size="240" '
                   'fill="#ffd23f" stroke="#0f0e26" stroke-width="28" paint-order="stroke">?</text>', 1.35, .2)
    duda = f'<g transform="translate(650 440)">{anim("scale", [1.35, 1.7], ["0.4", "1"], dur, duda)}</g>'
    pergamino = at(512, 690, anim("scale", [0, 0.55], ["1 0.12", "1 1"], dur, papel))
    manos_ = (_brazo_detalle(268, 1000, -62, ZAGREUS.piel, "#b01f2a", 4.6, "sujeta", 1, 640)
              + _brazo_detalle(756, 1000, -118, ZAGREUS.piel, None, 4.6, "sujeta", -1, 640))
    tiembla = ciclo("translate", ["0 0", "5 -9", "0 0", "-5 6", "0 0"], 1.6)
    medio = f'<g>{tiembla}{atm.brillo(uid + "p", 512, 690, 420, 460, "#ffe9a8", 0.6)}{pergamino}{manos_}</g>'
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(medio, None)], delante=duda,
                 atmosfera=destello(0.5, "#ffe9a8", 0.45) + atm.polvo(3, 34, "#ffd27a", 200, 1300, 0.8),
                 vineta=0.65, foco=(512, 660), t_foto=2.3)


def S004():
    """Medio: Nix con el niño Zagreus de la mano; ella baja la mirada, él se vuelve."""
    uid, dur = "S004", DUR["S004"]
    escena = noche(uid, 1060)
    mano = POSES["de_pie"].con(brazo_b=((44, 30), (34, 50)), mano_b="abierta", cabeza_ladeo=6)
    n = Actor(NIX, mano, Vista(giro=20), "feliz", (0.5, 0.4), borde="#b9c6ff", luz=1, claves=[
        (0.9, {}), (1.6, {"pose": mano.con(cabeza_baja=16, cabeza_giro=-6), "expresion": "tristeza", "mirada": (0.2, 0.5)})])
    nino_pose = POSES["de_pie"].con(brazo_a=((90, 30), (130, 40)), mano_a="abierta", cabeza_baja=-10, cabeza_giro=-22)
    zn = Actor(ZAGREUS, nino_pose, Vista(giro=-20), "feliz", (-0.4, -0.4), borde="#b9c6ff", luz=-1, claves=[
        (1.0, {}), (1.7, {"pose": POSES["de_pie"].con(cabeza_giro=20, cabeza_baja=4, brazo_a=((12, 8), (8, 14))),
                          "expresion": "sorpresa", "mirada": (0.4, 0)})])
    e_n = Encuadre(385, 1270, 1.04)
    return Plano(uid, dur, escena,
                 actores=[(n, e_n, transforma("translate", [0, 0.6], ["-80 0", "0 0"], dur, LLEGA)),
                          (zn, Encuadre(700, 1270, 0.68), transforma("translate", [0, 0.7], ["90 20", "0 0"], dur, LLEGA))],
                 detras=atm.brillo(uid + "n", 390, 800, 340, 560, "#8a6ae8", 0.55),
                 atmosfera=atm.polvo(4, 40, "#dbe4ff", 200, 1300, 0.85),
                 vineta=0.6, foco=(512, 720), t_foto=2.6)


def S005():
    """Primer plano: Perséfone entre flores, como una visión que se deshace."""
    uid, dur = "S005", DUR["S005"]
    escena = superficie(uid, 940, arboles=False)
    base = POSES["de_pie"].con(cabeza_ladeo=7)
    p = Actor(PERSEFONE, base, Vista(giro=-14), "feliz", borde="#fff0b0", luz=-1, claves=[
        (1.2, {}), (2.0, {"pose": base.con(cabeza_ladeo=-4, cabeza_giro=14), "expresion": "tristeza", "mirada": (0.5, 0)})])
    enc = encuadrar("primer", p.esqueleto(), x=512, ajuste=0.9, dy=300)
    marco = (flores(21, 18, 1250, 1450, s=2.1) + flores(22, 6, 520, 1000, 40, 150, 1.7)
             + flores(23, 6, 520, 1000, 880, 990, 1.7))
    niebla_ = aparece(r(X0, -200, X1 - X0, H + 400, "#2a0c2a", op=0.55) + atm.niebla(uid, 5, 880, "#b88ac8", 0.95, 8, 200)
                      + atm.niebla(uid, 6, 640, "#b88ac8", 0.7, 6, 160), 2.55, 0.8)
    return Plano(uid, dur, escena, actores=[(p, enc, transforma("translate", [0, 0.6], ["0 70", "0 0"], dur, LLEGA))],
                 delante=marco, atmosfera=niebla_ + destello(0.0, "#ffffff", 0.8, 0.5),
                 rotulos=[rotulo("PERSÉFONE", 330, 96, t=0.4, caja="#3f9457")],
                 vineta=0.55, foco=(512, 700), t_foto=2.0)


def S006():
    """Contrapicado: Hades se cierne, niega con el dedo y el retrato arde."""
    uid, dur = "S006", DUR["S006"]
    escena = casa_hades(uid, 1150, estigia=False)
    base = POSES["de_pie"].con(brazo_b=((60, 40), (158, 40)), mano_b="senala", cabeza_baja=16, torso=6)
    h = Actor(HADES, base.con(brazo_b=((20, 10), (20, 30))), Vista(giro=-8, picado=-16), "desprecio", (0, 0.5),
              borde="#ff6a2a", luz=1, claves=[
                  (0.15, {}), (0.6, {"pose": base, "expresion": "furia"}),
                  (1.1, {"pose": base.con(brazo_b=((76, 40), (178, 30)), cabeza_giro=-10)}),
                  (1.55, {"pose": base.con(brazo_b=((48, 40), (138, 40)), cabeza_giro=10)}),
                  (2.0, {"pose": base.con(cabeza_baja=20, torso=12)})])
    enc = encuadrar("contrapicado", rig.Esqueleto(HADES, base, h.vista), x=500, ajuste=0.92, dy=90)
    papel = (r(-90, -120, 180, 240, "#f0dcae", 9, 8) + '<circle cy="-24" r="48" fill="#f4d0bb" stroke="#0f0e26" stroke-width="7"/>'
             + p_("M -52 -38 Q 0 -108 52 -38 Q 10 -62 -52 -38 Z", "#7c4524", 6) + p_("M -56 82 Q 0 6 56 82 Z", "#3f9457", 7)
             + flor(-42, -68, .9, "#ff7fa8") + flor(40, -70, .8, "#fff2f4"))
    arde = (at(255, 990, papel, 1.35, -14)
            + aparece(llama(uid, 185, 1180, 1.0, 71) + llama(uid, 330, 1170, .75, 75), 0.9, .35)
            + aparece(at(255, 990, r(-95, -125, 190, 250, "#2a0c08", rx=8), 1.35, -14), 1.6, 1.2, .75))
    return Plano(uid, dur, escena, actores=[(h, enc)], delante=arde, mover=ciclo("translate", ["0 0", "0 4", "0 0"], 0.4),
                 atmosfera=destello(0.6, "#ff2a1a", 0.45) + atm.polvo(6, 30, "#ff8a3a", 300, 1300, 0.9),
                 vineta=0.68, foco=(500, 650), t_foto=1.9)


def S007():
    """General: Zagreus aprieta el puño, se gira y echa a correr, con los pies ardiendo."""
    uid, dur = "S007", DUR["S007"]
    escena = casa_hades(uid, 930, estigia=False)
    base = POSES["decidido"]
    alza = base.con(brazo_b=((42, 30), (150, 36)), mano_b="puno", cabeza_baja=2)
    z = Actor(ZAGREUS, base, Vista(giro=20), "determinacion", borde="#ffb35a", luz=1, claves=[
        (0.3, {}), (0.95, {"pose": alza, "expresion": "furia"}), (1.9, {"pose": alza})])
    e_z = Encuadre(512, 1220, 1.0)
    corre = Ciclista(ZAGREUS, POSES["correr"], Vista(giro=150), "determinacion", borde="#ffb35a", luz=1, respira=False, claves=[
        *[(2.0 + i * .26, {"pose": POSES["correr"].espejo() if i % 2 else POSES["correr"]}) for i in range(1, 9)]])
    a = f'<g>{actor_svg(uid + "a", z, e_z, dur)}<set attributeName="opacity" to="0" begin="2.2s" fill="freeze"/></g>'
    b = ('<g opacity="0"><set attributeName="opacity" to="1" begin="2.2s" fill="freeze"/><g transform="translate(512 900)">'
         + anim("translate", [2.2, dur], ["0 320", "0 -30"], dur,
                anim("scale", [2.2, dur], ["0.98", "0.5"], dur,
                     actor_svg(uid + "b", corre, Encuadre(0, 0, 1.0), dur), "0.3 0 0.7 1"), "0.3 0 0.7 1")
         + "</g></g>")
    entra = transforma("translate", [0, 0.5], ["0 60", "0 0"], dur, LLEGA)
    return Plano(uid, dur, escena, actores=[(f"<g>{entra}{a}{b}</g>", None)],
                 atmosfera=destello(2.2, "#ffb35a", 0.5) + atm.polvo(7, 30, "#ff9a4a", 300, 1300, 0.9),
                 vineta=0.55, foco=(512, 700), t_foto=1.6)


def _rayo_mano(x, y, s=1.0):
    d = "M 34 -190 L -40 -30 L 6 -34 L -34 120 L 62 -70 L 16 -64 L 70 -190 Z"
    return at(x, y, f'<g>{p_(d, "#ffe65a", 9)}<animate attributeName="opacity" dur="0.5s" repeatCount="indefinite" '
                    'values="1;0.6;1;1"/></g>', s)


def _tridente(x, y, s=1.0):
    d = "M 0 230 V -130 M -58 -200 V -140 Q -56 -100 0 -100 Q 56 -100 58 -140 V -200 M 0 -100 V -220"
    return at(x, y, p_(d, borde=30) + p_(d, borde=16, color=ORO), s)


def S008():
    """Gran general: Zeus, Atenea y Poseidón en nubes doradas lanzan sus bendiciones a Zagreus."""
    uid, dur = "S008", DUR["S008"]
    fondo = (cielo(uid, 900, [(0, "#2a3a9a"), (0.5, "#e8a050"), (1, "#ffe9a8")])
             + atm.brillo(uid + "o", 512, 330, 700, 560, "#fff2b0", 0.9)
             + "".join(nube(x, y, s, "#ffd98a", 7 + i, 30) for i, (x, y, s) in enumerate(((80, 260, .8), (940, 300, .9)))))
    dioses = ""
    gestos = (
        (POSEIDON, 205, 830, .64, 18, "determinacion", ((44, 36), (70, 66)), "puno", "mano_b"),
        (ZEUS, 512, 660, .7, 0, "feliz", ((80, 26), (150, 40)), "puno", "mano_b"),
        (ATENEA, 815, 830, .64, -18, "neutral", ((30, 56), (20, 84)), "abierta", "mano_b"))
    manos_ = {}
    for i, (p, x, y, s, giro, expr, brazo, forma, marca) in enumerate(gestos):
        pose = POSES["de_pie"].con(brazo_b=brazo, mano_b=forma, brazo_a=((20, 30), (10, 70)), mano_a="abierta")
        esq = rig.Esqueleto(p, pose, Vista(giro=giro))
        q = Encuadre(x, y, s).punto(esq.marca(marca))
        manos_[p.nombre] = q
        cuerpo = figura(p, pose, x, y, s, uid + p.nombre, giro, expr, 1)
        extra = ""
        if p is ZEUS:
            extra = _rayo_mano(q[0] + 8, q[1] - 6, .8)
        if p is POSEIDON:
            otra = Encuadre(x, y, s).punto(esq.marca("mano_a"))
            delante_ = _tridente(otra[0] - 18, otra[1] - 10, .8)
            cuerpo += delante_
        g = anim("translate", [0, 0.5 + i * .12], [f"0 {-90}", "0 0"], dur,
                 f'<g>{ciclo("translate", ["0 0", "0 -14", "0 0"], 2.2, i * .5)}{extra}{cuerpo}'
                 + nube(x, y - 40, .82, "#ffe9a8", 6, 10) + "</g>")
        dioses += g
    suelo = (p_(f"M {X0} 1180 Q 512 1110 {X1} 1180 V {H + 200} H {X0} Z", "#4a1420", 8)
             + columna(70, 1200, 260, 60, "#7a3a3a", True) + columna(950, 1200, 300, 60, "#7a3a3a", True))
    mira = POSES["de_pie"].con(cabeza_baja=-16, brazo_a=((60, 20), (130, 30)), brazo_b=((60, 20), (130, 30)),
                               mano_a="abierta", mano_b="abierta")
    z = Actor(ZAGREUS, POSES["de_pie"].con(cabeza_baja=-16), Vista(giro=0), "sorpresa", (0, -0.6), borde="#fff0b0", luz=1,
              claves=[(0.6, {}), (1.3, {"pose": mira}), (2.6, {}), (3.2, {"expresion": "determinacion",
                                                                          "pose": mira.con(cabeza_baja=2)})])
    e_z = Encuadre(512, 1310, 0.72)
    destino = e_z.punto(rig.Esqueleto(ZAGREUS, mira, z.vista).marca("pecho"))
    orbes = ""
    for i, (nombre, col) in enumerate((("poseidon", "#4ad8ff"), ("zeus", "#ffe23a"), ("atenea", "#7aff9a"))):
        x, y = manos_[nombre]
        t = 1.0 + i * .5
        bola = (atm.brillo(uid + f"or{i}", 0, 0, 96, 96, col, 1.0)
                + f'<circle r="30" fill="{col}" stroke="#ffffff" stroke-width="9"/>')
        viaje = (f'<animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="1s" fill="freeze" '
                 f'calcMode="spline" keyTimes="0;1" keySplines="0.5 0 0.3 1" values="{f(x)} {f(y)};{f(destino[0])} {f(destino[1])}"/>')
        orbes += aparece(se_va(f'<g transform="translate({f(x)} {f(y)})">{viaje}{bola}</g>', t + 1.0, .2), t - .5, .3)
    aura = aparece(atm.brillo(uid + "au", destino[0], destino[1], 230, 320, "#fff6c0", 0.85), 2.0, 1.0)
    return Plano(uid, dur, esc.Capas(fondo, suelo, ""), detras=dioses + aura, actores=[(z, e_z)], delante=orbes,
                 atmosfera=destello(3.0, "#fff6c0", 0.45) + atm.polvo(8, 46, "#fff0a0", 200, 1300, 0.9),
                 vineta=0.5, foco=(512, 700), t_foto=2.3)


def S009():
    """Americano en el Tártaro: una llamarada verde lo alcanza, destello rojo y se deshace."""
    uid, dur = "S009", DUR["S009"]
    escena = tartaro(uid, 930)
    guardia = POSES["arma_baja"].con(mano_b="puno")
    golpe = POSES["de_pie"].con(torso=-18, cabeza_baja=-10, brazo_a=((100, 20), (140, 20)), brazo_b=((80, 30), (110, 40)),
                                mano_a="abierta", mano_b="abierta", ladeo=-8)
    z = Actor(ZAGREUS, guardia, Vista(giro=30), "determinacion", borde="#d8f04a", luz=1, respira=False, claves=[
        (0.45, {}), (0.8, {"pose": golpe, "expresion": "dolor"}), (1.7, {"pose": golpe.con(torso=-26, ladeo=-14)})])
    enc = encuadrar("americano", z.esqueleto(), x=450, ajuste=0.86, dy=180)
    cae = (transforma("translate", [0, 0.5, 0.9, 1.3, 2.3], ["0 0", "0 0", "-80 -20", "-90 0", "-110 420"], dur,
                      [SUAVE, LLEGA, SUAVE, ARRANCA]))
    cuerpo = se_va(actor_svg(uid, z, enc, dur), 1.55, 0.6)
    fuego = anim("translate", [0.1, 0.7], ["620 -60", "0 0"], dur,
                 llama(uid, 700, 930, 1.4, 81, True, FUEGO_VERDE), ARRANCA)
    fuego = se_va(fuego, 1.55, 0.5)
    ascuas = aparece("".join(
        f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rr)}" fill="{c}"><animateTransform attributeName="transform" type="translate" '
        f'begin="1.5s" dur="1.4s" fill="freeze" values="0 0;{f((x - 400) * .5)} {f(dy)}"/></circle>'
        for x, y, rr, c, dy in [(random.Random(i).uniform(230, 560), random.Random(i + 50).uniform(650, 1150),
                                 random.Random(i + 99).uniform(6, 18), ("#ffe9a0", "#ffb02a")[i % 2],
                                 random.Random(i + 7).uniform(40, 360)) for i in range(34)]), 1.5, .2)
    rojo = (f'<rect width="{W}" height="{H}" fill="#c00a14" opacity="0"><animate attributeName="opacity" begin="0.75s" '
            f'dur="1.9s" fill="freeze" keyTimes="0;0.1;0.35;0.75;1" values="0;0.75;0.12;0.2;0.6"/></rect>')
    return Plano(uid, dur, escena, actores=[(f"<g>{cae}{cuerpo}</g>", None)], delante=fuego + ascuas,
                 atmosfera=rojo, vineta=0.65, foco=(480, 750), t_foto=1.35)


def S010():
    """General en la casa: sale del Estigia chorreando y su padre ni se inmuta."""
    uid, dur = "S010", DUR["S010"]
    escena = casa_hades(uid, 800, estigia=False)
    seco = POSES["de_pie"].con(brazo_a=((12, 6), (8, 12)), brazo_b=((12, 6), (8, 12)), cabeza_baja=6)
    mesa = (r(590, 790, 360, 190, "#4a1a1c", 9, 10) + r(570, 760, 400, 42, "#7a3228", 9, 8)
            + r(620, 710, 90, 54, "#f0dcae", 6) + r(628, 690, 90, 24, "#f0dcae", 6) + r(860, 676, 44, 88, "#f0dcae", 6)
            + llama(uid, 882, 678, .28, 3, True))
    h = Actor(HADES, POSES["de_pie"].con(cabeza_baja=18, brazo_a=((20, 30), (-10, 70))), Vista(giro=-25),
              "desprecio", (-0.2, 0.6), borde="#ff6a2a", luz=1, claves=[
                  (1.5, {}), (2.1, {"pose": POSES["de_pie"].con(cabeza_baja=4, cabeza_giro=-16, brazo_a=((20, 30), (-10, 70))),
                                    "mirada": (-0.7, 0.1)})])
    sacude = seco.con(cabeza_ladeo=10, cabeza_baja=2)
    z = Actor(ZAGREUS, seco.con(cabeza_baja=20, torso=12), Vista(giro=16), "tristeza", borde="#ff5a4a", luz=1, claves=[
        (0.7, {}), (1.3, {"pose": seco, "expresion": "desprecio"}), (2.2, {"pose": sacude}),
        (2.5, {"pose": sacude.con(cabeza_ladeo=-10)}), (2.8, {"pose": seco.con(cabeza_baja=2), "expresion": "determinacion"})])
    e_z = Encuadre(340, 1250, 0.95)
    emerge = transforma("translate", [0, 1.3], ["0 520", "0 0"], dur, "0.3 0.6 0.4 1")
    orilla = rio(uid + "w", 1150, semilla=12)
    ondas = "".join(f'<ellipse cx="340" cy="1180" rx="60" ry="14" fill="none" stroke="#ff7a6a" stroke-width="9">'
                    f'<animate attributeName="rx" begin="{f(-i * .5)}s" dur="1.5s" repeatCount="indefinite" values="60;330"/>'
                    f'<animate attributeName="ry" begin="{f(-i * .5)}s" dur="1.5s" repeatCount="indefinite" values="14;70"/>'
                    f'<animate attributeName="opacity" begin="{f(-i * .5)}s" dur="1.5s" repeatCount="indefinite" values="1;0"/></ellipse>'
                    for i in range(3))
    return Plano(uid, dur, escena,
                 actores=[(h, Encuadre(760, 1010, 0.66)), (mesa, None), (z, e_z, emerge)],
                 delante=orilla + ondas + gotas(5, 210, 480, 780, 1000, 26, "#ffb4a8", 220) + chorro(340, 1180, 0.2, 14, alcance=0.55),
                 atmosfera=destello(0.0, "#ff2a1a", 0.7, 0.45), vineta=0.55, foco=(440, 760), t_foto=2.0)


def S011():
    """Medio lateral en el Asfódelo: salta de roca en roca; el contador sigue subiendo."""
    uid, dur = "S011", DUR["S011"]
    escena = asfodelo(uid, 820)
    rocas = roca(170, 1190, 330, 140) + roca(860, 1070, 340, 150) + roca(560, 920, 170, 70)
    corre = POSES["correr"]
    vuelo = corre.con(pierna_a=((6, -40), (4, -110)), pierna_b=((6, 82), (4, 30)), torso=14,
                      brazo_a=((60, 30), (120, 40)), brazo_b=((50, -50), (60, -10)))
    z = Ciclista(ZAGREUS, corre, Vista(giro=62), "determinacion", borde="#ffd23f", luz=1, respira=False, claves=[
        (0.35, {"pose": corre.espejo()}), (0.6, {"pose": corre}), (1.2, {"pose": vuelo, "expresion": "furia"}),
        (1.9, {"pose": corre.con(torso=28), "expresion": "determinacion"}), (2.3, {"pose": corre.espejo()}),
        (2.65, {"pose": corre})])
    salto = transforma("translate", [0, 0.6, 1.25, 1.9, dur], ["-90 40", "20 20", "240 -240", "420 -110", "470 -110"], dur,
                       ["0.3 0 0.7 1", "0.3 0.6 0.6 1", "0.4 0 0.7 0.4", "0.3 0.3 0.6 1"])
    return Plano(uid, dur, escena, detras=rocas, actores=[(z, Encuadre(245, 1190, 0.86), salto)],
                 atmosfera=atm.niebla(uid, 8, 1320, "#ff8a2a", 0.55, 5, 90),
                 rotulos=[contador(uid, [(0.15, 301), (0.9, 302), (1.6, 303), (2.3, 304)], 330, dur, 84)],
                 vineta=0.55, foco=(512, 800), t_foto=1.35)


def cabecita(p, x, y, s, uid, expr="determinacion"):
    e = cara.cabeza(p, 0, expr, (0, -0.4), uid, 7, -1, None, 0)
    return at(x, y, escribir([cara.pelo_detras(p, 0)]) + escribir([e]), s)


def S012():
    """Detalle del mapa: el camino sube un poco más con cada intento."""
    uid, dur = "S012", DUR["S012"]
    fondo = r(X0, -200, X1 - X0, H + 400, "#1a0a0c")
    zonas = (("#cfe0ff", "#ffd8a8", 215, 420), ("#4fd88a", "#8af0a0", 420, 640), ("#ff8a1a", "#d8500c", 640, 880),
             ("#4a6a30", "#2c441e", 880, 1215))
    mapa = ""
    for i, (c1, c2, y0, y1) in enumerate(zonas):
        mapa += esc._grad(f"{uid}z{i}", [(0, c1), (1, c2)]) + r(96, y0, 832, y1 - y0, f"url(#{uid}z{i})", 9)
    mapa += (p_("M 560 330 L 640 236 L 720 320 L 760 280 L 830 340", borde=10, color="#ffffff")
             + '<circle cx="200" cy="300" r="54" fill="#fff0a0" stroke="#0f0e26" stroke-width="7"/>'
             + "".join(columna(x, 630, 110, 34, "#f4f8e8") for x in (720, 790, 860))
             + "".join(p_(f"M {x} 830 q 50 -30 100 0 t 100 0", borde=12, color="#ffe98a") for x in (130, 640))
             + llama(uid, 190, 1180, .7, 91, True, FUEGO_VERDE) + llama(uid, 840, 1190, .8, 93, True, FUEGO_VERDE)
             + esc.ladrillos(uid + "l", 660, 920, 220, 120, "#5a7a3a", "#22340f", .8))
    for nombre, y, x, col in (("SALIDA", 392, 790, "#ffffff"), ("ELÍSEO", 490, 250, "#ffffff"),
                              ("ASFÓDELO", 710, 280, "#ffffff"), ("TÁRTARO", 1180, 512, "#ffffff")):
        mapa += (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial Black, Impact" font-size="46" fill="{col}" '
                 f'stroke="#0f0e26" stroke-width="11" paint-order="stroke">{nombre}</text>')
    camino = "M 512 1090 C 250 1040 270 930 470 880 C 700 830 750 750 560 690 C 340 630 330 550 500 520 C 640 490 650 450 600 430"
    mapa += p_(camino, borde=30) + p_(camino, borde=14, color="#fff2c8")
    pts = [(512, 1090), (470, 880), (560, 690), (500, 520), (600, 430)]
    equis = ""
    for i, (x, y) in enumerate(pts[1:4]):
        t = 0.55 + i * 0.6
        d = "M -34 -34 L 34 34 M 34 -34 L -34 34"
        equis += at(x, y, aparece(anim("scale", [t, t + .25], ["2.2", "1"], dur, p_(d, borde=34) + p_(d, borde=17, color="#ff2a2a")), t, .1))
    tiempos, valores = [0.0], [f"{pts[0][0]} {pts[0][1]}"]
    for i, (x, y) in enumerate(pts[1:]):
        t = 0.55 + i * 0.6
        tiempos.append(t)
        valores += [f"{x} {y}"]
    marca = (f'<g transform="translate({pts[0][0]} {pts[0][1]})">{transforma("translate", tiempos, valores, dur, SUAVE)}'
             + atm.brillo(uid + "m", 0, -50, 140, 140, "#ffffff", 0.9)
             + p_("M 0 10 L -30 -34 H 30 Z", ORO, 7)
             + f'<circle cy="-86" r="70" fill="#b01f2a" stroke="#0f0e26" stroke-width="10"/>'
             + cabecita(ZAGREUS, 0, -78, .5, uid + "h") + "</g>")
    acerca = anim("scale", [0, 0.5], ["1.12", "1"], dur, f'<g transform="translate(-512 -715)">{mapa}{equis}{marca}</g>')
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(at(512, 715, acerca), None)],
                 atmosfera=destello(0.55, "#ff2a1a", 0.35) + destello(1.15, "#ff2a1a", 0.35),
                 vineta=0.45, camara=0, t_foto=2.6)


def S013():
    """Sobre el hombro: Zagreus descarga el golpe y Hades cae de rodillas ante la salida."""
    uid, dur = "S013", DUR["S013"]
    escena = salida(uid, 930)
    firme = POSES["de_pie"].con(brazo_b=((46, 30), (90, 50)), mano_b="puno", brazo_a=((40, 20), (60, 40)), mano_a="puno",
                                cabeza_baja=12)
    cae = POSES["de_rodillas"].con(torso=18, cabeza_baja=20, brazo_a=((30, 30), (10, 40)), brazo_b=((20, 20), (-20, 60)),
                                   mano_a="abierta", mano_b="puno")
    h = Actor(HADES, firme, Vista(giro=-18), "furia", (-0.4, 0), borde="#fff0c0", luz=-1, respira=False, claves=[
        (0.55, {}), (1.05, {"pose": cae, "expresion": "dolor"}), (2.0, {"pose": cae.con(cabeza_baja=6), "expresion": "sorpresa"})])
    alza = POSES["decidido"].con(brazo_a=((100, -10), (170, 0)), mano_a="puno", torso=-4)
    golpe = POSES["decidido"].con(brazo_a=((60, 40), (30, 84)), mano_a="puno", torso=14)
    zp = Actor(ZAGREUS, alza, Vista(giro=160), "furia", borde="#fff0c0", luz=1, respira=False, claves=[
        (0.2, {}), (0.55, {"pose": golpe})])
    e_z = Encuadre(250, 1590, 1.16)

    def espada(pose, giro_hoja):
        q = e_z.punto(rig.Esqueleto(ZAGREUS, pose, zp.vista).marca("mano_a"))
        hoja = (r(-18, -10, 36, 90, "#4a2a1c", 8) + r(-62, -30, 124, 30, ORO, 8, 8)
                + p_("M -30 -30 L -36 -330 L 0 -420 L 36 -330 L 30 -30 Z", "#e8eefc", 10)
                + p_("M 0 -50 V -380", borde=10, color="#ff8a2a"))
        return at(q[0], q[1], hoja, 1.0, giro_hoja)

    e1 = f'<g>{espada(alza, 8)}<set attributeName="opacity" to="0" begin="0.42s" fill="freeze"/></g>'
    e2 = aparece(espada(golpe, 48), 0.42, .05)
    d = "M 150 420 Q 700 420 760 960"
    tajo = "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{g}" stroke-linecap="round" stroke-dasharray="1000 2000" '
                   f'stroke-dashoffset="1100"><animate attributeName="stroke-dashoffset" begin="0.35s" dur="0.3s" fill="freeze" '
                   f'values="1100;0"/><animate attributeName="opacity" begin="0.75s" dur="0.4s" fill="freeze" values="1;0"/></path>'
                   for c, g in (("#ff7a1f", 70), ("#ffd27a", 38), ("#ffffff", 14)))
    hunde = transforma("translate", [0, 0.55, 1.1], ["0 0", "0 0", "40 55"], dur, [SUAVE, ARRANCA])
    return Plano(uid, dur, escena, actores=[(h, Encuadre(640, 1145, 0.86), hunde), (zp, e_z)], delante=e1 + e2 + tajo,
                 mover=(f'<animateTransform attributeName="transform" type="translate" begin="0.55s" dur="0.4s" '
                        f'values="0 0;22 -14;-18 10;10 -6;0 0"/>'),
                 atmosfera=destello(0.55, "#ffffff", 0.9, 0.45), vineta=0.55, foco=(580, 760), t_foto=1.8)


def S014():
    """Gran general: amanecer, nieve y flores; Zagreus sale y Perséfone se vuelve en su jardín."""
    uid, dur = "S014", DUR["S014"]
    escena = superficie(uid, 820)
    boca = (p_("M -140 1180 V 900 Q 40 800 150 960 L 190 1180 Z", "#3a1620", 10)
            + p_("M -100 1180 V 950 Q 30 880 104 990 L 130 1180 Z", "#8a1420", 7) + llama(uid, 30, 1180, .8, 95))
    anda = POSES["caminar"]
    para = POSES["de_pie"].con(brazo_b=((30, 40), (60, 70)), mano_b="abierta")
    z = Ciclista(ZAGREUS, anda, Vista(giro=58), "determinacion", (0.3, -0.2), borde="#ffe27a", luz=1, respira=False, claves=[
        (0.4, {"pose": anda.espejo()}), (0.8, {"pose": anda}), (1.2, {"pose": anda.espejo()}),
        (1.8, {"pose": para, "expresion": "sorpresa"}), (3.0, {}), (3.6, {"expresion": "feliz"})])
    camina = transforma("translate", [0, 1.8], ["-190 40", "0 0"], dur, "0.3 0.3 0.5 1")
    riega = POSES["de_pie"].con(brazo_a=((20, 40), (10, 70)), brazo_b=((20, 40), (10, 70)), mano_a="abierta",
                                mano_b="abierta", cabeza_baja=18, torso=10)
    vuelve = POSES["de_pie"].con(brazo_a=((12, 20), (-50, 110)), mano_a="abierta", cabeza_giro=-6)
    p = Actor(PERSEFONE, riega, Vista(giro=-4), "neutral", (0, 0.5), borde="#ffe27a", luz=1, claves=[
        (1.7, {}), (2.4, {"pose": vuelve, "expresion": "sorpresa", "mirada": (-0.6, 0)}),
        (3.2, {}), (3.8, {"expresion": "feliz"})])
    return Plano(uid, dur, escena, detras=boca,
                 actores=[(z, Encuadre(285, 1185, 0.66), camina), (p, Encuadre(720, 1150, 0.64))],
                 delante=flores(31, 14, 1180, 1300, 560, 900, 1.6),
                 atmosfera=destello(0.0, "#fff6d0", 0.9, 0.7), vineta=0.35, foco=(512, 760), t_foto=3.4)


def S015():
    """Medio: su madre lo sujeta; él se mira la mano mientras pierde el color."""
    uid, dur = "S015", DUR["S015"]
    escena = superficie(uid, 900)
    base = POSES["de_pie"].con(brazo_b=((14, 40), (-20, 80)), mano_b="abierta")
    mira = base.con(brazo_b=((24, 50), (10, 150)), brazo_a=((20, 30), (-30, 80)), cabeza_baja=18, cabeza_giro=14)
    z = Actor(ZAGREUS, base, Vista(giro=12), "feliz", borde="#fff0b0", luz=1, claves=[
        (0.15, {}), (0.8, {"pose": mira, "expresion": "sorpresa", "mirada": (0.5, 0.5)}),
        (1.8, {"expresion": "tristeza"}), (2.6, {"pose": mira.con(torso=8, cabeza_baja=24)})])
    pe_base = POSES["de_pie"].con(cabeza_ladeo=-6, cabeza_giro=-14)
    agarra = pe_base.con(brazo_a=((40, 40), (60, 70)), mano_a="sujeta", cabeza_giro=-18, torso=4)
    pe = Actor(PERSEFONE, pe_base, Vista(giro=-24), "feliz", (-0.5, 0), borde="#fff0b0", luz=-1, claves=[
        (0.6, {}), (1.3, {"pose": agarra, "expresion": "miedo"}), (2.4, {"expresion": "tristeza"})])
    apaga = (f'<filter id="{uid}gris" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}" '
             f'color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values="1">'
             f'<animate attributeName="values" begin="0.9s" dur="1.5s" fill="freeze" values="1;0.08"/></feColorMatrix></filter>')
    cuerpo = apaga + f'<g filter="url(#{uid}gris)">{actor_svg(uid + "z", z, Encuadre(385, 1330, 1.14), dur)}</g>'
    rnd = random.Random(15)
    trozos = ""
    for i in range(34):
        x, y, rr = rnd.uniform(330, 580), rnd.uniform(760, 1010), rnd.uniform(5, 15)
        t = 0.8 + rnd.random() * 1.8
        trozos += aparece(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rr)}" fill="{("#e8e4f4", "#ff6a3a")[i % 4 == 0]}" stroke="#0f0e26" stroke-width="3">'
                          f'<animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="1.4s" fill="freeze" '
                          f'values="0 0;{f(rnd.uniform(-130, 60))} {f(rnd.uniform(-420, -150))}"/>'
                          f'<animate attributeName="opacity" begin="{f(t + .8)}s" dur="0.6s" fill="freeze" values="1;0"/></circle>', t, .1)
    frio = aparece(atm.brillo(uid + "f", 400, 900, 360, 520, "#6a78c8", 0.55), 1.0, 1.4)
    entra = transforma("translate", [0, 0.6], ["110 0", "0 0"], dur, LLEGA)
    return Plano(uid, dur, escena, detras=frio,
                 actores=[(f"<g>{cuerpo}</g>", None), (pe, Encuadre(735, 1310, 1.04), entra)],
                 delante=trozos, vineta=0.5, foco=(480, 790), t_foto=2.3)


def S016():
    """Picado: se derrumba de rodillas en la nieve y las llamas de sus pies se apagan."""
    uid, dur = "S016", DUR["S016"]
    fondo = (r(X0, -200, X1 - X0, H + 400, "#dfe6fa")
             + p_(f"M {X0} -200 H {X1} V 420 Q 700 500 512 430 Q 280 350 {X0} 450 Z", "#b9c6ec", 8)
             + arbol(70, 470, .7) + arbol(960, 440, .75, "#ffdce8")
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="17" fill="#b9c6ec"/>'
                       for x, y in ((180, 560), (260, 650), (200, 750), (290, 850)))
             + flores(51, 14, 1200, 1440, s=1.5) + flores(52, 6, 560, 900, 780, 980, 1.0))
    pie = POSES["de_pie"].con(cabeza_baja=6, torso=6)
    rod = POSES["de_rodillas"].con(torso=16, cabeza_baja=18, brazo_a=((20, 30), (6, 40)), brazo_b=((24, 40), (-30, 90)),
                                   mano_a="abierta", mano_b="abierta")
    z = Actor(ZAGREUS.con(accesorios=("hetero", "laurel", "capa")), pie, Vista(giro=20, picado=24), "dolor", borde="#8aa8ff",
              luz=1, respira=False, parpadeos=(), claves=[(0.15, {}), (1.0, {"pose": rod}),
                                                          (2.1, {"pose": rod.con(torso=28, cabeza_baja=26, ladeo=8)})])
    enc = Encuadre(480, 1230, 1.2)
    apaga = "".join(se_va(llama(uid, x, y, .75, 41 + i), 0.5, 0.9) for i, (x, y) in enumerate(((370, 1215), (610, 1215))))
    humos = aparece(atm.humo(uid, 370, 1200, "#6a6a80", 6, 320, 2.0, 1.1) + atm.humo(uid, 610, 1200, "#6a6a80", 6, 320, 2.3, 1.1), 0.9, .4)
    frio = aparece(r(X0, -200, X1 - X0, H + 400, "#1a2a6a", op=0.4), 0.8, 1.6)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(z, enc)], delante=apaga + humos,
                 atmosfera=frio + nieve(16, 60), vineta=0.6, foco=(490, 820), t_foto=1.9)


def bebe(uid, x, y, s, expr, mirada=(0, 0), piel=None, manta="#f4efe2"):
    """Un recién nacido envuelto, con la cabeza asomando."""
    p = BEBE.con(piel=piel) if piel else BEBE
    cuerpo = (p_("M -130 40 C -150 150 -70 260 0 270 C 80 260 150 150 130 40 Q 0 130 -130 40 Z", manta, 10)
              + p_("M -124 70 Q 0 190 124 90 M -90 190 Q 10 220 92 180", borde=9, color=oscuro(manta, 0.28))
              + p_("M -136 46 C -170 -110 -90 -150 0 -150 C 90 -150 170 -110 136 46 Q 0 140 -136 46 Z", manta, 10))
    cabeza = escribir([cara.cabeza(p, 0, expr, mirada, uid, 8, -1, None, 0)])
    return at(x, y, cuerpo + at(0, -6, cabeza, .92), s)


def S017():
    """Primer plano de recuerdo: Perséfone llora con el bebé inmóvil en brazos."""
    uid, dur = "S017", DUR["S017"]
    fondo = (cielo(uid, 1100, [(0, "#0c1026"), (0.6, "#222c52"), (1, "#4a5478")])
             + atm.brillo(uid + "l", 512, 420, 420, 420, "#9ab0e8", 0.45)
             + columna(100, 1300, 850, 110, "#2c3456") + columna(930, 1300, 850, 110, "#2c3456"))
    base = POSES["de_pie"].con(cabeza_baja=14, cabeza_ladeo=10, brazo_a=((16, 14), (-34, 60)), brazo_b=((16, 14), (-34, 60)))
    p = Actor(PERSEFONE, base, Vista(giro=10), "tristeza", (0, 0.6), borde="#aac0ff", luz=1, parpadeos=(1.9,), claves=[
        (1.0, {}), (2.2, {"pose": base.con(cabeza_baja=24, cabeza_ladeo=-6), "expresion": "dolor"})])
    enc = Encuadre(540, 1560, 1.72)
    cerrado = replace(cara.EXPRESIONES["neutral"], parpado=1, parpado_inf=0.3, boca_ancho=14)
    nene = bebe(uid + "b", 500, 1045, 1.08, cerrado, piel="#b9aec4", manta="#d8d8ea")
    # solo asoman las manos, a los lados del niño; los brazos son los de ella
    manos_ = "".join(escribir([manos.mano("relajada", (x, 1215), math.radians(ang), esp, 2.5, PERSEFONE.piel, 7,
                                          oscuro(PERSEFONE.piel, .2))])
                     for x, ang, esp in ((352, 14, -1), (648, 166, 1)))
    mece = ciclo("rotate", ["-2 512 1100", "2 512 1100", "-2 512 1100"], 3.0)
    lagrima = gotas(17, 560, 580, 850, 860, 1, "#cfe8ff", 130)
    grupo = actor_svg(uid, p, enc, dur) + f'<g>{mece}{nene}{manos_}</g>'
    entra = transforma("translate", [0, 0.8], ["0 50", "0 0"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(f"<g>{entra}{grupo}</g>", None)], delante=lagrima,
                 atmosfera=r(0, 0, W, H, "#1a2450", op=0.18) + atm.niebla(uid, 7, 1330, "#8a9ad8", 0.5, 5, 80)
                 + atm.polvo(17, 26, "#cfd8ff", 200, 900, 0.6),
                 vineta=0.72, foco=(500, 800), t_foto=2.4)


def S018():
    """Medio: Nix, inclinada sobre la cuna, pone su luz sobre el niño, que abre los ojos."""
    uid, dur = "S018", DUR["S018"]
    escena = noche(uid, 1000)
    base = POSES["de_pie"].con(torso=18, cabeza_baja=14, brazo_a=((30, 56), (6, 80)), brazo_b=((30, 56), (6, 80)),
                               mano_a="abierta", mano_b="abierta")
    n = Actor(NIX, base.con(torso=6), Vista(giro=14), "tristeza", (0, 0.6), borde="#dbe4ff", luz=1, claves=[
        (0.6, {"pose": base}), (1.4, {}), (2.0, {"expresion": "feliz", "pose": base.con(cabeza_ladeo=8)})])
    cuna = (p_("M 300 1040 Q 310 1210 512 1220 Q 714 1210 724 1040 Z", "#4a3a7a", 10)
            + p_("M 330 1060 Q 512 1110 694 1060", borde=12, color=ORO)
            + p_("M 340 1210 Q 512 1270 684 1210", borde=18, color="#8a7ab8"))
    cerrado = replace(cara.EXPRESIONES["neutral"], parpado=1, boca_ancho=14)
    abierto = replace(cara.EXPRESIONES["feliz"], boca_ancho=22, boca_abajo=14)
    nene = (f'<g>{bebe(uid + "a", 512, 1000, .72, cerrado, piel="#b9aec4")}'
            f'<set attributeName="opacity" to="0" begin="1.55s" fill="freeze"/></g>'
            + aparece(bebe(uid + "b", 512, 1000, .72, abierto, (0, -0.5)), 1.55, .06))
    luz = (aparece(atm.brillo(uid + "r", 512, 960, 260, 280, "#f4f0ff", 1.0), 0.7, 0.8, .9))
    orbe = (f'<g transform="translate(512 840)">{anim("translate", [0.6, 1.5], ["0 -40", "0 110"], dur, atm.brillo(uid + "o", 0, 0, 80, 80, "#ffffff", 1.0) + "<circle r=\"22\" fill=\"#ffffff\"/>", SUAVE)}</g>')
    orbe = aparece(se_va(orbe, 1.55, .3), 0.3, .3)
    return Plano(uid, dur, escena, actores=[(n, Encuadre(505, 1262, 1.06))],
                 delante=luz + cuna + nene + orbe,
                 atmosfera=destello(1.55, "#eef0ff", 0.55, 0.5) + atm.polvo(18, 40, "#e8ecff", 300, 1200, 0.95),
                 vineta=0.6, foco=(512, 820), t_foto=2.3)


def S019():
    """General: Perséfone entra en la casa con flores; Hades y Zagreus la reciben."""
    uid, dur = "S019", DUR["S019"]
    escena = casa_hades(uid, 900, estigia=False)
    luz = (p_("M 372 900 V 500 Q 512 330 652 500 V 900 Z", "#ffe9a8", 8)
           + atm.brillo(uid + "l", 512, 700, 380, 460, "#fff2b0", 0.9)
           + p_("M 380 900 L 200 1300 H 824 L 644 900 Z", "#ffe9a8", op=0.3))
    brota = "".join(aparece(flor(x, y, s, c, 2.0, i * .2), 0.5 + i * .2, .3) for i, (x, y, s, c) in enumerate((
        (430, 960, .8, "#ff7fa8"), (600, 1010, .9, "#fff2f4"), (370, 1090, 1.1, "#ffd23f"), (650, 1140, 1.2, "#b58cff"),
        (450, 1190, 1.3, "#ff6a5a"), (560, 1250, 1.4, "#ff7fa8"))))
    anda = POSES["caminar"].con(brazo_a=((30, 30), (20, 80)), brazo_b=((30, 30), (20, 80)), mano_a="abierta", mano_b="abierta")
    abre = POSES["de_pie"].con(brazo_a=((60, 30), (90, 50)), brazo_b=((60, 30), (90, 50)), mano_a="abierta", mano_b="abierta")
    p = Ciclista(PERSEFONE, anda, Vista(giro=0), "feliz", borde="#fff0b0", luz=1, respira=False, claves=[
        (0.45, {"pose": anda.espejo()}), (0.9, {"pose": anda}), (1.5, {"pose": abre})])
    crece = (f'<g transform="translate(512 1080)">'
             + anim("scale", [0, 1.5], ["0.7", "1"], dur, actor_svg(uid + "p", p, Encuadre(0, 0, 0.66), dur), SUAVE) + "</g>")
    h = Actor(HADES, POSES["de_pie"].con(cabeza_giro=14), Vista(giro=28), "sorpresa", (0.5, 0), borde="#ffd27a", luz=1, claves=[
        (1.3, {}), (2.1, {"pose": POSES["de_pie"].con(cabeza_giro=10, brazo_b=((50, 40), (60, 60))), "expresion": "feliz"})])
    zag = Actor(ZAGREUS, POSES["de_pie"].con(cabeza_giro=-14), Vista(giro=-28), "feliz", (-0.5, 0), borde="#ffd27a", luz=-1,
                claves=[(1.0, {}), (1.7, {"pose": POSES["de_pie"].con(cabeza_giro=-10, brazo_a=((76, 30), (130, 40)),
                                                                        mano_a="abierta")})])
    return Plano(uid, dur, escena, detras=luz + brota,
                 actores=[(crece, None), (h, Encuadre(205, 1225, 0.82)), (zag, Encuadre(825, 1225, 0.76))],
                 atmosfera=atm.polvo(19, 50, "#fff0a0", 300, 1300, 0.95), vineta=0.5, foco=(512, 760), t_foto=2.6)


def S020():
    """Primer plano: la familia reunida; Zagreus se vuelve a cámara y te señala."""
    uid, dur = "S020", DUR["S020"]
    escena = casa_hades(uid, 940, estigia=False)
    calor = atm.brillo(uid + "c", 512, 640, 620, 560, "#ffc86a", 0.75)
    h = Actor(HADES, POSES["de_pie"].con(cabeza_ladeo=6, brazo_b=((40, 10), (60, 40))), Vista(giro=20), "neutral", (0.4, 0),
              borde="#ffd27a", luz=1, claves=[(0.6, {}), (1.3, {"expresion": "feliz"})])
    p = Actor(PERSEFONE, POSES["de_pie"].con(cabeza_ladeo=-8, brazo_a=((40, 10), (60, 40))), Vista(giro=-20), "feliz",
              (-0.4, 0), borde="#ffd27a", luz=-1, fase=0.8)
    mira = POSES["de_pie"].con(cabeza_ladeo=-4)
    senala = mira.con(brazo_b=((18, 66), (-14, 92)), mano_b="senala", torso=5, cabeza_ladeo=6)
    z = Actor(ZAGREUS, mira.con(cabeza_giro=-22), Vista(giro=0), "feliz", (-0.5, 0), borde="#ffb35a", luz=1, claves=[
        (1.1, {}), (1.7, {"pose": mira, "expresion": "determinacion", "mirada": (0, 0)}),
        (2.2, {"pose": senala, "expresion": "feliz"})])
    enc = encuadrar("medio", rig.Esqueleto(ZAGREUS, mira, z.vista), x=512, ajuste=1.02, dy=190)
    junta = lambda dx: transforma("translate", [0, 0.8], [f"{dx} 0", "0 0"], dur, LLEGA)
    return Plano(uid, dur, escena, detras=calor,
                 actores=[(h, Encuadre(215, 1220, 0.94), junta(-140)), (p, Encuadre(815, 1210, 0.88), junta(140)),
                          (z, enc, transforma("translate", [0, 0.5], ["0 90", "0 0"], dur, LLEGA))],
                 atmosfera=atm.polvo(20, 40, "#ffe0a0", 300, 1300, 0.9),
                 rotulos=[rotulo("¿Y TÚ?", 330, 108, t=1.9, caja=ROJO)],
                 vineta=0.55, foco=(512, 720), t_foto=3.2)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

HOJAS = ("zagreus", "hades", "persefone", "nix", "olimpicos")


def hoja_personaje(nombre):
    suelo, quieto = 1270, POSES["de_pie"]
    if nombre == "olimpicos":
        alza = quieto.con(brazo_b=((88, 10), (168, 10)), mano_b="puno")
        mano = Encuadre(470, suelo - 40, .96).punto(rig.Esqueleto(ZEUS, alza, Vista()).marca("mano_b"))
        cuerpo = (_tridente(95, 950, 1.0) + figura(POSEIDON, quieto, 200, suelo, .84, "hpo", 14, "determinacion")
                  + figura(ZEUS, alza, 470, suelo - 40, .96, "hze", 0, "feliz")
                  + figura(ATENEA, quieto, 840, suelo, .84, "hat", -14, "neutral")
                  + _rayo_mano(mano[0] + 6, mano[1] - 10, .9))
        sombra = 440
    else:
        p, expr, s, pose = {"zagreus": (ZAGREUS, "determinacion", 1.15, POSES["decidido"]),
                            "hades": (HADES, "desprecio", 1.14, quieto),
                            "persefone": (PERSEFONE, "feliz", 1.22, quieto),
                            "nix": (NIX, "neutral", 1.14, quieto)}[nombre]
        cuerpo = figura(p, pose, 512, suelo, s, "h" + nombre, 10, expr)
        sombra = 260
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef0f4"/>'
            f'<ellipse cx="512" cy="1282" rx="{sombra}" ry="34" fill="#cfd3dc"/>{cuerpo}</svg>')


def aligerar(svg):
    """Los trazados a un decimal: no se nota en pantalla y el SVG pesa bastante menos."""
    return re.sub(r' (d|values)="(M [^"]*)"',
                  lambda m: f' {m[1]}="' + re.sub(r"-?\d+\.\d\d", lambda n: f"{float(n[0]):.1f}", m[2]) + '"', svg)


def main(argv):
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
            render.png(nav, tmp, SALIDA / f"{k}.png", 0)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
