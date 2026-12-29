"""
«Batman Arkham: la historia del Caballero de Arkham»: 19 planos verticales y las
hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/jason.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/jason.py S003 joker    # algo suelto

Salida: data/ilustraciones/batman_arkham_la_historia_de_jason_todd/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
La capucha de Batman, el casco del Caballero, la máscara del Espantapájaros, las
capas y los escenarios de Gotham y Arkham se definen aquí, envolviendo la
librería solo dentro de este proceso.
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
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, capsula, suave, escribir,  # noqa: E402
                     transforma, ciclo, LLEGA)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "batman_arkham_la_historia_de_jason_todd"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-29" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
AMBAR = "#ffb83d"
ROJO = "#e8303c"
VERDE_ARKHAM = "#6fbf4a"


# ================================================================ reparto

BATMAN = Personaje("batman", piel="#e2ad8b", pelo=("calvo", "#1a1620"), ojos="#3d5a6c",
                   superior="camiseta", color="#666c7e", pantalon="#4b5061", zapatos="#161824",
                   mandibula="cuadrada", corpulencia=1.18, barba="sombra")
ROBIN = Personaje("robin", piel="#eebd9c", pelo=("corto", "#17131f"), ojos="#3f6f9a",
                  superior="camiseta", color="#c92a33", pantalon="#2f7d46", zapatos="#1f5a34",
                  mandibula="fina", corpulencia=0.86)
JASON = ROBIN.con(nombre="jason", piel="#e6b191", superior="camiseta", color="#22375f",
                  pantalon="#1d2d4e", zapatos="#131a2c", mandibula="cuadrada", corpulencia=1.08)
CABALLERO = JASON.con(nombre="caballero", pelo=("calvo", "#17131f"))
JOKER = Personaje("joker", piel="#f4f3ee", pelo=("engominado", "#3cae45"), ojos="#3f8f3a",
                  superior="traje", color="#6c2e92", interior="#e8d65a", corbata="#2f8f4e",
                  pantalon="#582579", zapatos="#2b1838", mandibula="fina", corpulencia=0.92,
                  accesorios=("ojeras",))
ESPANTA = Personaje("espantapajaros", piel="#b89a68", pelo=("calvo", "#3a2a1a"), superior="camiseta",
                    color="#5d4630", pantalon="#3c3126", zapatos="#221a12", mandibula="fina",
                    corpulencia=0.92)
SOLDADO = Personaje("soldado", piel="#2a2f3f", pelo=("calvo", "#111118"), superior="camiseta",
                    color="#2b3447", pantalon="#252d3e", zapatos="#10131c", corpulencia=1.12)
TIM = ROBIN.con(nombre="robin_nuevo", pelo=("puntas", "#3a2418"), piel="#f4cbae", corpulencia=0.82)

SONRISA = replace(cara.EXPRESIONES["feliz"], ceja_int=10, ceja_ext=-18, ceja_arco=14, parpado=0.1,
                  parpado_inf=0.2, pupila=0.65, boca_ancho=52, comisura_a=-24, comisura_b=-24,
                  boca_arriba=-4, boca_abajo=34, dientes=1, apretados=1)
CARCAJADA = replace(SONRISA, parpado=0.42, boca_arriba=-12, boca_abajo=44, apretados=0.2)
SUSURRO = replace(SONRISA, parpado=0.38, boca_ancho=40, comisura_a=-16, comisura_b=-20,
                  boca_abajo=18)
ODIO = replace(cara.EXPRESIONES["furia"], lagrima=0, parpado=0.28, parpado_ang=0.55)
ROTO = replace(cara.EXPRESIONES["tristeza"], lagrima=1, parpado=0.45)


# ================================================================ rasgos que la librería no trae
# (se envuelven en este proceso, sin tocar los ficheros compartidos)

_cabeza = cara.cabeza
_torso = rig._torso
_brazo = rig._brazo
_pierna = rig._pierna
_figura = rig.figura


def _path_n(d, fill, o=0, op=1, color=TINTA, **mas):
    if o:
        mas.update(stroke=color, stroke_width=o, stroke_linejoin="round", stroke_linecap="round")
    return N("path", d=d, fill=fill, opacity=op, **mas)


def _poli(pts):
    return "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"


def _orejas(psi, color, o, alto, ancho=34):
    s = math.sin(psi)
    out = []
    for lado in (-1, 1):
        a = lado * 0.92 + psi * 0.8
        x = 86 * math.sin(a)
        d = (f"M {f(x - ancho * .6)} -70 L {f(x + lado * 12 + 6 * s)} {f(-alto)} "
             f"L {f(x + ancho * .6)} -62 Z")
        out.append(_path_n(d, color, o))
    return out


def _ojos_capucha(psi, e, o, color="#f4f7ff"):
    """Los ojos blancos de la capucha, con el ceño de la expresión."""
    out = []
    s = math.sin(psi)
    for lado in (-1, 1):
        cx, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
        w = 27 * k
        xi, xo = cx - lado * w, cx + lado * w
        yi = -9 + e.ceja_int * 0.55
        yo = -19 + e.ceja_ext * 0.45
        abre = 25 - e.parpado * 16
        out.append(_path_n(f"M {f(xi)} {f(yi)} C {f(xi + lado * w * .5)} {f(yi - 9)} {f(xo - lado * w * .6)} "
                           f"{f(yo - 3)} {f(xo)} {f(yo)} C {f(xo - lado * w * .25)} {f(yo + abre)} "
                           f"{f(xi + lado * w * .7)} {f(yi + abre * .8)} {f(xi)} {f(yi)} Z", color, o * 0.9, vis))
        out.append(_path_n(f"M {f(xi - lado * 6 * k)} {f(yi - 9)} L {f(xo + lado * 4 * k)} {f(yo - 14)}",
                           "none", o * 2.1, vis, "#090a12"))
    return out


def _capucha(psi, psi_ref, e, o, luz):
    sil = cara.silueta(psi, "cuadrada")
    s, c = math.sin(psi), math.cos(psi)
    g = [(x * 1.035, y * 1.03 - 1) for x, y in sil]
    color = "#232840"
    if math.cos(psi_ref) < -0.2:
        return [*_orejas(psi, color, o, 190), _path_n(suave(g), color, o)]
    cx, k = 80 * s, max(0.3, c)
    boca = [(cx + 66 * k, 62), (cx + 50 * k, 34), (cx + 17 * k, 27), (cx, 38), (cx - 17 * k, 27),
            (cx - 50 * k, 34), (cx - 66 * k, 62)]
    pts = [g[i] for i in (10, 11, 12, 13, 0, 1, 2, 3, 4, 5, 6)] + boca
    brillo = (f"M {f(-70 + 30 * s)} -66 Q {f(-44 + 30 * s)} -100 {f(-4 + 30 * s)} -102")
    return [*_orejas(psi, color, o, 190),
            _path_n(suave(pts, tension=0.55), color, o),
            _path_n(f"M {f(cx - 34 * k)} -36 Q {f(cx)} -18 {f(cx + 34 * k)} -36", "none", o * 1.2, 1, "#0d0f1c"),
            _path_n(f"M {f(cx + 3 * s)} -22 L {f(cx + 26 * s)} 24", "none", o * 0.8, 1, "#0d0f1c"),
            _path_n(brillo, "none", o * 1.4, 0.7, "#5a6390"),
            *_ojos_capucha(psi, e, o)]


def _casco(p, psi, expr, uid, o, luz, psi_ref):
    """Casco del Caballero de Arkham: cerrado, con la visera roja en V."""
    sil = cara.silueta(psi, "cuadrada")
    s, c = math.sin(psi), math.cos(psi)
    azul = "#27406e"
    g = suave([(x * 1.07, y * 1.05) for x, y in sil])
    frente = 1 if math.cos(psi_ref) > -0.2 else 0
    cx, k = 78 * s, max(0.35, c)

    def q(x, y):
        return f"{f(cx + x * k)} {f(y)}"

    visor = (f"M {q(-86, -34)} L {q(-20, -12)} L {q(0, -20)} L {q(20, -12)} L {q(86, -34)} "
             f"L {q(70, 6)} L {q(22, 20)} L {q(0, 10)} L {q(-22, 20)} L {q(-70, 6)} Z")
    morro = f"M {q(-52, 32)} L {q(0, 22)} L {q(52, 32)} L {q(34, 92)} L {q(0, 104)} L {q(-34, 92)} Z"
    rejas = " ".join(f"M {q(dx, 52)} L {q(dx * .7, 82)}" for dx in (-22, -7, 8, 22))
    cresta = f"M {q(-16, -106)} L {q(0, -38)} L {q(16, -106)}"
    glow = (f'<animate attributeName="opacity" dur="1.4s" repeatCount="indefinite" calcMode="spline" '
            f'keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0.25;0.75;0.25"/>')
    return G(
        *_orejas(psi, azul, o, 158, 40),
        _path_n(g, azul, o * 1.2),
        _path_n(f"M {f(-luz * 40)} -106 C {f(-luz * 110)} -60 {f(-luz * 116)} 40 {f(-luz * 50)} 100",
                "none", o * 3.4, 0.5, "#0d1630"),
        _path_n(cresta, "#e9eefb", o * 0.8, frente),
        G(N("path", d=visor, fill=ROJO, stroke=ROJO, stroke_width=22, extra=glow), opacity=frente),
        _path_n(visor, "#ff3b42", o * 1.1, frente),
        _path_n(f"M {q(-66, -22)} L {q(-22, -6)} M {q(30, -8)} L {q(62, -19)}", "none", o * 1.3, frente, "#ffd0c8"),
        _path_n(morro, "#16233f", o, frente),
        _path_n(rejas, "none", o * 0.9, frente, "#8ea4d0"),
        _path_n(f"M {q(-88, 14)} L {q(-60, 40)} L {q(-48, 90)} M {q(88, 14)} L {q(60, 40)} L {q(48, 90)}",
                "none", o * 1.2, frente, "#e9eefb"))


def _saco(psi, expr, uid, o, luz):
    """Cabeza del Espantapájaros: saco cosido, boca de puntadas y sombrero raído."""
    s, c = math.sin(psi), math.cos(psi)
    cx, k = 70 * s, max(0.35, c)
    pts = [(-86, -84), (0, -112), (88, -80), (104, -10), (86, 52), (96, 108), (44, 94), (14, 122),
           (-24, 96), (-70, 116), (-82, 56), (-104, -12)]
    saco = suave([(x + 14 * s, y) for x, y in pts], tension=0.7)

    def q(x, y):
        return f"{f(cx + x * k)} {f(y)}"

    ojos = []
    for lado, rx, ry, y in ((-1, 25, 20, -12), (1, 20, 25, -8)):
        x = cx + lado * 38 * k
        ojos.append(N("ellipse", cx=x, cy=y, rx=(rx + 6) * k, ry=ry + 5, fill="#1a1208", stroke=TINTA,
                      stroke_width=o))
        ojos.append(N("circle", cx=x + 3, cy=y + 2, r=9, fill="#d8ff5a",
                      extra='<animate attributeName="r" dur="1.3s" repeatCount="indefinite" values="8;11;8"/>'))
    boca = f"M {q(-62, 46)} Q {q(-30, 70)} {q(0, 56)} Q {q(30, 44)} {q(64, 56)}"
    puntadas = " ".join(f"M {q(x, y - 15)} L {q(x + 6, y + 15)}"
                        for x, y in ((-50, 55), (-28, 62), (-5, 57), (18, 51), (42, 51)))
    costura = (f"M {q(-6, -100)} L {q(4, -40)} " + " ".join(f"M {q(-14, y)} L {q(14, y - 6)}" for y in (-86, -66, -46)))
    return G(
        _path_n(saco, "#c2a46e", o * 1.2),
        _path_n(f"M {f(-luz * 50)} -96 C {f(-luz * 110)} -40 {f(-luz * 70)} 60 {f(-luz * 80)} 100",
                "none", o * 5, 0.35, "#4a3418"),
        _path_n(costura, "none", o * 0.9),
        *ojos,
        _path_n(boca, "none", o * 2.4, 1, "#1a1208"),
        _path_n(puntadas, "none", o),
        _path_n(f"M {q(52, 8)} L {q(82, 20)} L {q(76, 46)} L {q(48, 34)} Z", "#8f7446", o * 0.8),
        _path_n(f"M -92 92 Q {f(cx)} 122 92 88", "none", o * 2.6, 1, "#5c3d1c"),
        _path_n(f"M {q(10, 110)} l -14 42 M {q(16, 108)} l 16 40", "none", o * 1.5, 1, "#5c3d1c"),
        # sombrero de ala ancha, de copa torcida
        _path_n(f"M -88 -76 C -74 -132 -52 -168 {f(10 + 10 * s)} -176 L {f(84 + 10 * s)} -214 L 66 -158 "
                f"C 80 -132 86 -104 90 -76 Q 0 -100 -88 -76 Z", "#4a3522", o * 1.2),
        _path_n("M -88 -92 Q 0 -114 90 -92 L 90 -76 Q 0 -100 -88 -76 Z", "#2a1c10"),
        _path_n("M -168 -58 Q -96 -102 0 -94 Q 100 -102 170 -60 L 140 -54 L 132 -40 L 114 -58 "
                "Q 0 -84 -112 -56 L -128 -38 L -140 -56 Z", "#5a402a", o * 1.2))


def _pasamontanas(psi, psi_ref, o):
    sil = cara.silueta(psi, "cuadrada")
    s = math.sin(psi)
    cx, k = 78 * s, max(0.35, math.cos(psi))
    frente = 1 if math.cos(psi_ref) > -0.2 else 0
    return G(_path_n(suave([(x * 1.02, y) for x, y in sil]), "#232a3c", o * 1.2),
             _path_n("M -112 -30 C -122 -160 122 -160 112 -30 Q 0 -60 -112 -30 Z", "#38435c", o * 1.2),
             *[_path_n(f"M {f(cx + l * 12 * k)} -12 L {f(cx + l * 62 * k)} -20 L {f(cx + l * 56 * k)} 8 "
                       f"L {f(cx + l * 16 * k)} 10 Z", "#ff3b42", o, frente) for l in (-1, 1)],
             _path_n(f"M {f(cx - 40 * k)} 46 H {f(cx + 40 * k)} M {f(cx - 30 * k)} 64 H {f(cx + 30 * k)}",
                     "none", o, frente, "#56627e"))


def _cabeza_nueva(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    psi_ref = psi if psi_ref is None else psi_ref
    if p.nombre == "caballero":
        return _casco(p, psi, expr, uid, o, luz, psi_ref)
    if p.nombre == "espantapajaros":
        return _saco(psi, expr, uid, o, luz)
    if p.nombre == "soldado":
        return _pasamontanas(psi, psi_ref, o)
    g = _cabeza(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)
    e = cara.expresion(expr)
    s = math.sin(psi)
    frente = 1 if math.cos(psi) > 0.15 else 0
    if p.nombre == "batman":
        g.hijos.append(G(*_capucha(psi, psi_ref, e, o, luz)))
    elif p.nombre in ("robin", "robin_nuevo"):
        # el antifaz va bajo los ojos, dentro del grupo de los rasgos
        rasgos = next(h for h in g.hijos if h.a.get("_t", ("",))[0] == "translate")
        cx, k = 80 * s, max(0.35, math.cos(psi))

        def q(x, y):
            return f"{f(cx + x * k)} {f(y)}"

        d = (f"M {q(-86, -34)} Q {q(-42, -52)} {q(0, -22)} Q {q(42, -52)} {q(86, -34)} "
             f"Q {q(80, 20)} {q(40, 24)} Q {q(16, 24)} {q(0, 6)} Q {q(-16, 24)} {q(-40, 24)} "
             f"Q {q(-80, 20)} {q(-86, -34)} Z")
        rasgos.hijos.insert(3, _path_n(d, "#141422", o * 0.8, frente))
    elif p.nombre == "jason":
        # la J de la mejilla
        x, k, vis = cara._proy(0.66, psi, 92)
        d = (f"M {f(x - 15 * k)} 30 L {f(x + 19 * k)} 30 M {f(x + 6 * k)} 30 L {f(x + 6 * k)} 62 "
             f"Q {f(x + 4 * k)} 80 {f(x - 15 * k)} 69")
        g.hijos.append(G(_path_n(d, "none", o * 2.9, vis, "#7d2430"),
                         _path_n(d, "none", o * 1.3, vis, "#e8767a")))
    elif p.nombre == "joker":
        cx, k, vis = cara._proy(0, psi, 86)
        w = e.boca_ancho * (0.55 + 0.45 * k)
        a, b = (cx - w, 58 + e.comisura_a), (cx + w, 58 + e.comisura_b)
        arr, aba = 58 + e.boca_arriba, 58 + e.boca_abajo
        labios = (f"M {f(a[0])} {f(a[1])} C {f(a[0] + w * .35)} {f(arr)} {f(b[0] - w * .35)} {f(arr)} "
                  f"{f(b[0])} {f(b[1])} C {f(b[0] - w * .25)} {f(aba + 3)} {f(a[0] + w * .25)} {f(aba + 3)} "
                  f"{f(a[0])} {f(a[1])} Z")
        comisuras = (f"M {f(a[0] - 16 * k)} {f(a[1] - 13)} Q {f(a[0] - 4)} {f(a[1])} {f(a[0] + 4)} {f(a[1] + 5)} "
                     f"M {f(b[0] + 16 * k)} {f(b[1] - 13)} Q {f(b[0] + 4)} {f(b[1])} {f(b[0] - 4)} {f(b[1] + 5)}")
        g.hijos.append(G(_path_n(labios, "none", o * 1.9, vis, "#c4182f"),
                         _path_n(comisuras, "none", o * 1.6, vis, "#c4182f")))
        # el tupé verde, alto y echado hacia atrás
        dx = 16 * s
        tupe = (f"M {f(-96 + dx)} -60 C {f(-128 + dx)} -120 {f(-88 + dx)} -138 {f(-66 + dx)} -128 "
                f"C {f(-64 + dx)} -178 {f(10 + dx)} -196 {f(44 + dx)} -160 C {f(84 + dx)} -186 {f(132 + dx)} -138 "
                f"{f(98 + dx)} -62 C {f(92 + dx)} -100 {f(52 + dx)} -108 {f(26 + dx)} -92 "
                f"C {f(-10 + dx)} -68 {f(-60 + dx)} -100 {f(-96 + dx)} -60 Z")
        g.hijos.append(G(_path_n(tupe, p.pelo[1], o),
                         _path_n(f"M {f(-52 + dx)} -126 Q {f(-20 + dx)} -168 {f(30 + dx)} -156 "
                                 f"M {f(56 + dx)} -150 Q {f(90 + dx)} -146 {f(96 + dx)} -106",
                                 "none", o, 0.8, claro(p.pelo[1], 0.4))))
    return g


def _bat(sube=0.0, ancho=1.0):
    """Murciélago del pecho en (x, altura sobre la pelvis)."""
    pts = [(0, 136), (-7, 139), (-10, 152), (-15, 137), (-30, 139), (-66, 158), (-55, 133), (-60, 108),
           (-39, 119), (-25, 106), (-12, 117), (0, 94), (12, 117), (25, 106), (39, 119), (60, 108),
           (55, 133), (66, 158), (30, 139), (15, 137), (10, 152), (7, 139)]
    return [(h + sube, x * ancho / 84) for x, h in pts]


def _torso_nuevo(esq, uid, o, luz):
    base = _torso(esq, uid, o, luz)
    n = esq.p.nombre
    cinto = [(-2, -1.5), (-6, 0), (-2, 1.5)]
    det = []
    if n == "batman":
        det = [rig._trazo(esq, cinto, TINTA, 25), rig._trazo(esq, cinto, AMBAR, 17),
               rig._forma(esq, _bat(), "#0d0e18", o * 0.6),
               *[rig._forma(esq, [(8, a - .13), (8, a + .13), (-20, a + .13), (-20, a - .13)], "#c8862a", o)
                 for a in (-0.7, 0.0, 0.7)],
               rig._trazo(esq, [(70, -0.6), (54, 0), (70, 0.6)], TINTA, o * 0.7)]
    elif n in ("robin", "robin_nuevo"):
        verde = esq.p.pantalon
        det = [rig._forma(esq, [(10, -1.5), (10, 0), (10, 1.5), (-20, 1.4), (-20, 0), (-20, -1.4)], verde, o),
               rig._trazo(esq, cinto, TINTA, 22), rig._trazo(esq, cinto, "#f6c62f", 15),
               *[rig._forma(esq, [(h + 6, -.22), (h + 6, .22), (h - 6, .2), (h - 6, -.2)], "#f6c62f", o * 0.6)
                 for h in (170, 150)],
               rig._forma(esq, [(148 + 28 * math.sin(i * math.pi / 5), -0.56 + 0.34 * math.cos(i * math.pi / 5))
                                for i in range(10)], "#14141c", o * 0.6),
               rig._trazo(esq, [(132, -0.66), (164, -0.66), (162, -0.46), (148, -0.46), (147, -0.66),
                                (148, -0.54), (131, -0.44)], "#f6c62f", 6.5)]
    elif n in ("jason", "caballero"):
        claro_ = "#355388"
        blanco = "#eef2fc"
        a = [(98, -0.42), (166, 0), (98, 0.42)]
        det = [rig._forma(esq, [(188, -0.9), (174, 0), (188, 0.9), (112, 0.86), (78, 0), (112, -0.86)], claro_, o),
               rig._trazo(esq, [(188, -0.95), (104, -0.9), (70, 0), (104, 0.9), (188, 0.95)], blanco, 6),
               rig._trazo(esq, a, TINTA, 23), rig._trazo(esq, a, blanco, 15),
               rig._trazo(esq, [(122, -0.24), (122, 0.24)], blanco, 13),
               rig._trazo(esq, [(52, -0.7), (50, 0), (52, 0.7)], "#7f97c8", 7),
               rig._trazo(esq, [(30, -0.66), (28, 0), (30, 0.66)], "#7f97c8", 7),
               rig._trazo(esq, cinto, TINTA, 26), rig._trazo(esq, cinto, "#10182e", 19),
               rig._forma(esq, [(8, -.2), (8, .2), (-18, .16), (-18, -.16)], blanco, o)]
    elif n == "soldado":
        det = [rig._forma(esq, [(180, -0.9), (172, 0), (180, 0.9), (40, 0.9), (40, -0.9)], "#3b4762", o),
               rig._trazo(esq, [(140, -0.3), (140, 0.3)], "#ff3b42", 9),
               rig._trazo(esq, cinto, TINTA, 22)]
    elif n == "espantapajaros":
        soga = "#b08a4a"
        det = [rig._trazo(esq, [(186, -1.2), (90, 0.1), (8, 1.1)], TINTA, 17),
               rig._trazo(esq, [(186, -1.2), (90, 0.1), (8, 1.1)], soga, 10),
               rig._trazo(esq, cinto, TINTA, 20), rig._trazo(esq, cinto, soga, 13),
               rig._forma(esq, [(98, -0.8), (102, -0.2), (58, -0.16), (54, -0.72)], "#7d6240", o),
               *[rig._trazo(esq, [(h, -0.82), (h, -0.7)], TINTA, 5) for h in (92, 76, 62)]]
    elif n == "joker":
        det = [rig._forma(esq, [(152 + 17 * math.sin(i * math.pi / 4), -0.58 + 0.21 * math.cos(i * math.pi / 4))
                                for i in range(8)], "#ffd23a", o * 0.6)]
    else:
        return base
    return G(base, G(*det, clip_path=f"url(#{uid}t)"))


_GUANTES = {"batman": "#171a29", "robin": "#2f7d46", "robin_nuevo": "#2f7d46", "jason": "#10182e",
            "caballero": "#10182e", "soldado": "#10131c", "joker": "#4a2066"}


def _brazo_nuevo(esq, n, o, luz):
    p = esq.p
    if p.nombre not in _GUANTES:
        return _brazo(esq, n, o, luz)
    guante = _GUANTES[p.nombre]
    esq.p = p.con(piel=guante, superior="camisa")
    try:
        g = _brazo(esq, n, o, luz)
    finally:
        esq.p = p
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    anc = 0.55 + 0.45 * p.corpulencia
    ini = (C[0] + (M[0] - C[0]) * 0.3, C[1] + (M[1] - C[1]) * 0.3)
    extra = []
    if p.nombre != "joker":
        extra.append(_path_n(capsula(ini, 21 * anc * c[2], M, 18 * anc * m[2]), guante, o * 0.8))
    if p.nombre == "batman":
        dx, dy = M[0] - C[0], M[1] - C[1]
        largo = math.hypot(dx, dy) or 1
        lado = -1 if n == "a" else 1
        nx, ny = -dy / largo * lado, dx / largo * lado
        if nx * lado < 0:
            nx, ny = -nx, -ny
        for t in (0.42, 0.62, 0.82):
            bx, by = C[0] + dx * t, C[1] + dy * t
            extra.append(_path_n(_poli([(bx + nx * 15 - dx * .08, by + ny * 15 - dy * .08),
                                        (bx + nx * 40 - dx * .14, by + ny * 40 - dy * .14),
                                        (bx + nx * 15 + dx * .08, by + ny * 15 + dy * .08)]), guante, o * 0.8))
    if p.nombre in ("jason", "caballero", "soldado"):
        borde = "#eef2fc" if p.nombre != "soldado" else "#5a6884"
        extra.append(N("circle", cx=H_[0], cy=H_[1] - 2, r=33 * anc * h[2], fill="#2c4676", stroke=TINTA,
                       stroke_width=o * 1.4))
        extra.append(_path_n(f"M {f(H_[0] - 24 * anc)} {f(H_[1] + 6)} Q {f(H_[0])} {f(H_[1] - 26)} "
                             f"{f(H_[0] + 24 * anc)} {f(H_[1] + 6)}", "none", 7, 1, borde))
        extra.append(_path_n(capsula(C, 14 * anc * c[2], (C[0] + 1, C[1] + 1), 14 * anc * c[2]), borde, o * 0.8))
    g.hijos[-1:-1] = extra
    return g


def _pierna_nueva(esq, n, o, luz):
    g = _pierna(esq, n, o, luz)
    p = esq.p
    if p.nombre not in _GUANTES or p.nombre == "joker":
        return g
    _, rod, tob = (esq.proy(q) for q in esq.piernas3[n])
    R, Tb = (rod[0], rod[1]), (tob[0], tob[1])
    ini = (R[0] + (Tb[0] - R[0]) * 0.35, R[1] + (Tb[1] - R[1]) * 0.35)
    anc = 0.55 + 0.45 * p.corpulencia
    cana = _path_n(capsula(ini, 27 * anc * rod[2], Tb, 22 * anc * tob[2]), p.zapatos, o)
    extra = [cana]
    if p.nombre in ("jason", "caballero", "soldado"):
        extra.append(N("circle", cx=R[0], cy=R[1], r=22 * anc * rod[2], fill="#2c4676", stroke=TINTA,
                       stroke_width=o))
    return G(g, *extra)


# capa: (cara de fuera, forro, borde inferior en picos)
_CAPAS = {"batman": ("#161928", "#232845", True), "robin": ("#1b1a28", "#f6c62f", False),
          "robin_nuevo": ("#1b1a28", "#f6c62f", False), "espantapajaros": ("#3a2c1e", "#4a3826", True)}


def _capa(esq, o):
    p = esq.p
    fuera, forro, picos = _CAPAS[p.nombre]
    atras = math.cos(math.radians(esq.vista.giro)) < -0.3
    anc = p.corpulencia
    hi = esq.xy(esq._torso((-72 * anc, 182, -30)))
    hd = esq.xy(esq._torso((72 * anc, 182, -30)))
    cuello = esq.xy(esq._torso((0, 188, -38)))
    viento = 62 if "viento" in p.accesorios else 0
    px, py = esq.xy((esq.pelvis[0], esq.pelvis[1], esq.pelvis[2] - 46))
    bajo = min(-14.0, py + (330 if p.nombre != "espantapajaros" else 190))
    ancho = (178 if p.nombre == "batman" else 128) * anc
    izq, der = px - ancho - viento * 0.4, px + ancho + viento * 2.2
    medio = (hi[1] + bajo) / 2
    n = 5
    borde = []
    for i in range(1, n + 1):
        x = der + (izq - der) * i / n
        x0 = der + (izq - der) * (i - 1) / n
        sube = -52 if picos else 22
        borde.append(f"Q {f((x + x0) / 2)} {f(bajo + sube)} {f(x)} {f(bajo - (viento * (n - i) / n) * 1.4)}")
    d = (f"M {f(hi[0])} {f(hi[1])} Q {f(cuello[0])} {f(cuello[1] - 18)} {f(hd[0])} {f(hd[1])} "
         f"C {f(hd[0] + 46)} {f(medio - 60)} {f(der + 4)} {f(medio + 40)} {f(der)} {f(bajo - viento * 1.4)} "
         + " ".join(borde) +
         f" C {f(izq - 4)} {f(medio + 40)} {f(hi[0] - 46)} {f(medio - 60)} {f(hi[0])} {f(hi[1])} Z")
    pliegues = (f"M {f(hi[0] - 6)} {f(hi[1] + 40)} Q {f(px - ancho * .62)} {f(medio)} {f(px - ancho * .66)} "
                f"{f(bajo - 40)} M {f(hd[0] + 6)} {f(hd[1] + 40)} Q {f(px + ancho * .66)} {f(medio)} "
                f"{f(px + ancho * .74 + viento)} {f(bajo - 44 - viento)}")
    color = fuera if atras else forro
    ondea = ('<animateTransform attributeName="transform" type="skewX" dur="1.7s" repeatCount="indefinite" '
             'calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" '
             f'values="0;{3.2 if viento else 1.2};0"/>')
    hombro = (hi[0] + hd[0]) / 2, (hi[1] + hd[1]) / 2
    cuerpo = G(_path_n(d, color, o * 1.3), _path_n(pliegues, "none", o * 2, 0.55, oscuro(color, 0.45)))
    return G(G(G(cuerpo, transform=f"translate({f(-hombro[0])} {f(-hombro[1])})"), extra=ondea),
             transform=f"translate({f(hombro[0])} {f(hombro[1])})")


def _figura_con_capa(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    g = _figura(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    if esq.p.nombre in _CAPAS:
        atras = math.cos(math.radians(esq.vista.giro)) < -0.3
        if atras:        # de espaldas la capa tapa torso y brazos, y la cabeza va encima
            cabeza, brazos = g.hijos[5], g.hijos[6]
            g.hijos[5:] = [brazos, _capa(esq, o), cabeza]
        else:
            g.hijos.insert(0, _capa(esq, o))
    return g


cara.cabeza = _cabeza_nueva
rig._torso = _torso_nuevo
rig._brazo = _brazo_nuevo
rig._pierna = _pierna_nueva
rig.figura = _figura_con_capa


# ================================================================ utilidades

def aparece(svg, t, fundido=0.25, hasta=1):
    """Invisible hasta `t`."""
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def destello(t, color="#eaf0ff", op=0.6, dur=0.3):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def entra(t, dx, dy, dur, largo=0.55):
    return transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, LLEGA)


def estampa(svg, x, y, t, dur, desde=2.2, largo=0.3):
    """Llega encogiendo y apareciendo sobre (x, y): un golpe de sello."""
    return (f'<g transform="translate({f(x)} {f(y)})"><g>'
            f'{transforma("scale", [0, t, t + largo], [f(desde), f(desde), "1"], dur, LLEGA)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{aparece(svg, t, 0.15)}</g></g></g>')


def texto(x, y, t, tam, color="#ffffff", borde=0, mas="", ancla="middle"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="Arial Black, Arial" '
            f'font-weight="900" font-size="{tam}" fill="{color}"{b}{mas}>{t}</text>')


def suelto(uid, actor, enc, dur):
    """El SVG animado de un actor, para meterlo en recortes o detrás del decorado."""
    return Plano(uid, dur)._actor(0, actor, enc)


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1, picado=0):
    e = rig.Esqueleto(p, pose, Vista(giro=giro, picado=picado))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, False)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def cabeza_suelta(p, x, y, s, uid, psi=0.0, expr="neutral", o=5):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
            f'{escribir([cara.cabeza(p, psi, expr, (0, 0), uid, o, -1)])}</g>')


def sombra(x, y, rx, op=0.5):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#04030c" opacity="{op}"/>'


def murcielago(x, y, s, color="#0b0c16"):
    d = ("M 0 -16 L 9 -18 L 13 -34 L 20 -14 Q 40 -10 48 -16 Q 62 -40 100 -40 Q 80 -18 86 10 "
         "Q 66 0 54 16 Q 36 6 26 22 Q 8 14 0 38 Q -8 14 -26 22 Q -36 6 -54 16 Q -66 0 -86 10 "
         "Q -80 -18 -100 -40 Q -62 -40 -48 -16 Q -40 -10 -20 -14 L -13 -34 L -9 -18 Z")
    return f'<path transform="translate({f(x)} {f(y)}) scale({f(s)})" d="{d}" fill="{color}"/>'


# ================================================================ Gotham

def batsenal(uid, x, y, s=1.0, desde=(180, 1100), t=0.1, dur=4.0):
    """El foco desde una azotea y el disco con el murciélago sobre las nubes."""
    bx, by = desde
    haz = f"M {bx - 18} {by} L {x - 150 * s} {y - 30 * s} L {x + 150 * s} {y + 40 * s} L {bx + 30} {by} Z"
    luz = (p_(haz, "#ffd978", op=0.2)
           + atm.brillo(uid + "bs", x, y, 290 * s, 220 * s, "#ffd978", 0.75)
           + f'<ellipse cx="{x}" cy="{y}" rx="{f(160 * s)}" ry="{f(108 * s)}" fill="#ffd66a"/>'
           + murcielago(x, y + 4 * s, 1.38 * s))
    return (f'<g opacity="0.35"><animate attributeName="opacity" begin="{f(t)}s" dur="0.45s" fill="freeze" '
            f'values="0.35;1;0.7;1"/>{luz}<g>{ciclo("translate", ["0 0", "7 -4", "0 0"], 3.1)}</g></g>')


def nubes(semilla, y, color="#27356a", op=0.75, n=5):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, yy = rnd.uniform(-100, W), y + rnd.uniform(-90, 90)
        s = rnd.uniform(0.8, 1.5)
        out += (f'<g opacity="{op}"><path d="M {f(x)} {f(yy)} c {f(40 * s)} {f(-60 * s)} {f(130 * s)} {f(-50 * s)} '
                f'{f(160 * s)} {f(-10 * s)} c {f(70 * s)} {f(-30 * s)} {f(150 * s)} 0 {f(140 * s)} {f(40 * s)} '
                f'c {f(-90 * s)} {f(20 * s)} {f(-230 * s)} {f(20 * s)} {f(-300 * s)} {f(-30 * s)} Z" fill="{color}"/>'
                f'{ciclo("translate", ["0 0", f"{40 if i % 2 else -40} 0", "0 0"], 8 + i)}</g>')
    return out


def gotico(uid, hz, semilla, color, alto=(130, 340), luz=AMBAR, densidad=0.16):
    """Silueta de Gotham: bloques con ventanas ámbar y agujas."""
    rnd = random.Random(semilla)
    out = esc.edificios(hz, semilla, alto[0], alto[1], color, luz, densidad, ancho=(64, 130), parpadean=3)
    for _ in range(9):
        x, h, w = rnd.uniform(0, W), rnd.uniform(alto[1], alto[1] + 170), rnd.uniform(44, 76)
        y = hz - h
        out += p_(f"M {f(x - w / 2)} {hz} V {f(y)} L {f(x - w / 2)} {f(y - 34)} L {f(x - w / 4)} {f(y - 8)} "
                  f"L {f(x)} {f(y - 130)} L {f(x + w / 4)} {f(y - 8)} L {f(x + w / 2)} {f(y - 34)} V {hz} Z", color)
        out += p_(f"M {f(x)} {f(y - 128)} v -44", borde=5, color=color)
        for k in range(3):
            out += r(x - 6, y + 24 + k * 46, 12, 26, luz, rx=6, op=0.55 if k % 2 else 0.9)
    return out + r(esc.X0, hz, esc.X1 - esc.X0, H, oscuro(color, 0.25))


def noche(uid, hz, semilla=9, luna=None):
    out = (esc._grad(f"{uid}cielo", [(0, "#070b22"), (0.55, "#141f4c"), (1, "#35457c")])
           + r(esc.X0, -200, esc.X1 - esc.X0, H + 500, f"url(#{uid}cielo)"))
    if luna:
        x, y, rad = luna
        out += (atm.brillo(uid + "luna", x, y, rad * 3, rad * 3, "#c8d4ff", 0.45)
                + f'<circle cx="{x}" cy="{y}" r="{rad}" fill="#e8ecd8"/>'
                + f'<circle cx="{x - rad * .3}" cy="{y - rad * .2}" r="{rad * .2}" fill="#d0d6c6"/>')
    return out + nubes(semilla, hz * 0.42)


def gargola(x, y, s=1.0, mira=1):
    """Gárgola agazapada; (x, y) es donde apoyan las garras."""
    piedra, luz = "#141830", "#3c4a82"
    g = (p_("M -30 -110 C -90 -190 -160 -190 -190 -150 L -150 -144 L -168 -100 L -126 -104 L -130 -62 "
            "L -84 -74 Z", piedra, 6)
         + p_("M -90 0 C -110 -70 -70 -130 -10 -132 C 30 -150 40 -190 90 -186 L 98 -218 L 114 -182 "
              "C 140 -176 160 -158 172 -138 L 130 -132 L 162 -112 C 130 -96 96 -100 78 -96 "
              "C 84 -60 74 -40 90 0 L 56 0 L 40 -46 L 10 0 Z", piedra, 6)
         + p_("M -70 -90 C -40 -128 20 -124 44 -150 M 92 -176 Q 120 -174 146 -150", borde=6, color=luz)
         + '<circle cx="118" cy="-154" r="6" fill="#ffb83d"/>')
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s * mira)} {f(s)})">{g}</g>'


def cornisa(y, x0=esc.X0, x1=esc.X1, color="#1b1f3a"):
    out = r(x0, y, x1 - x0, H, color, 8) + r(x0 - 12, y, x1 - x0 + 24, 44, "#2e3560", 8, 6)
    for i, x in enumerate(range(int(x0) + 30, int(x1) - 60, 118)):
        out += p_(f"M {x} {y + 90} h 74 M {x + 40} {y + 160} h 74", borde=6, color="#2b315a")
        if i % 3 == 1:
            out += r(x, y + 230, 44, 70, AMBAR, 6, 20, op=0.8)
    return out


def lluvia(semilla, n=110, op=0.38):
    return atm.lluvia(semilla, n, 50, 3, op)


# ================================================================ Arkham

def celda(uid, hz=800, ventana=None, senal=False):
    """Celda del asilo: piedra verde enferma, humedades y suelo de baldosa."""
    fondo = (esc._grad(f"{uid}muro", [(0, "#0c1a14"), (0.55, "#2f5232"), (1, "#57743a")])
             + r(esc.X0, -200, esc.X1 - esc.X0, hz + 400, f"url(#{uid}muro)"))
    juntas = ""
    for i, y in enumerate(range(-60, int(hz + 190), 92)):
        juntas += f"M {esc.X0} {y} H {esc.X1} "
        for x in range(esc.X0 + (i % 2) * 90, esc.X1, 184):
            juntas += f"M {x} {y} v 92 "
    fondo += p_(juntas, borde=5, color="#14261a", op=0.7)
    rnd = random.Random(sum(map(ord, uid)))
    for _ in range(7):
        x, y = rnd.uniform(0, W), rnd.uniform(0, hz)
        fondo += (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rnd.uniform(40, 120))}" ry="{f(rnd.uniform(30, 90))}" '
                  f'fill="#0f2416" opacity="0.35"/>')
    if ventana:
        x, y = ventana
        cid = f"{uid}ven"
        dentro = r(x - 130, y - 140, 260, 280, "#101c48")
        if senal:
            dentro += (atm.brillo(uid + "v", x + 20, y - 30, 120, 90, "#ffd978", 0.8)
                       + f'<ellipse cx="{x + 20}" cy="{y - 30}" rx="66" ry="44" fill="#ffd66a"/>'
                       + murcielago(x + 20, y - 28, 0.56))
        fondo += (f'<clipPath id="{cid}"><rect x="{x - 112}" y="{y - 120}" width="224" height="240" rx="100"/></clipPath>'
                  f'<g clip-path="url(#{cid})">{dentro}</g>'
                  + r(x - 112, y - 120, 224, 240, "none", 24, 100)
                  + "".join(p_(f"M {x + dx} {y - 118} v 236", borde=16, color="#0a120e") for dx in (-56, 0, 56)))
    medio = r(esc.X0, hz + 190, esc.X1 - esc.X0, H, "#2b3a26", 8)
    vx = W / 2
    lineas = "".join(f"M {f(vx + (x - vx) * .4)} {hz + 194} L {x} {H + 100} " for x in range(-600, 1700, 230))
    lineas += "".join(f"M {esc.X0} {y} H {esc.X1} " for y in (hz + 260, hz + 370, hz + 540))
    medio += p_(lineas, borde=5, color="#16231a")
    return esc.Capas(fondo, medio, "")


def lampara(uid, x, y, largo_luz=700):
    """Bombilla colgada que se balancea y parpadea."""
    cono = f"M {x - 34} {y} L {x - 330} {y + largo_luz} H {x + 330} L {x + 34} {y} Z"
    g = (p_(f"M {x} -200 V {y - 30}", borde=8)
         + p_(cono, "#e8ffa8", op=0.13)
         + p_(f"M {x - 64} {y} Q {x - 56} {y - 52} {x} {y - 54} Q {x + 56} {y - 52} {x + 64} {y} Z", "#2e3a2a", 8)
         + atm.brillo(uid + "lm", x, y + 14, 150, 110, "#f2ffb0", 0.9, parpadeo=2.2)
         + f'<circle cx="{x}" cy="{y + 14}" r="20" fill="#f8ffd0" stroke="{TINTA}" stroke-width="5"/>')
    return (f'<g transform="translate({x} -200)"><g>{ciclo("rotate", ["-2.2", "2.2", "-2.2"], 3.2)}'
            f'<g transform="translate({-x} 200)">{g}</g></g></g>')


def silla(x, y, s=1.0):
    """Silla de hierro; (x, y) es el suelo, bajo el asiento."""
    g = (p_("M -130 -430 V 0 M 130 -430 V 0 M -130 -430 H 130 M -130 -330 H 130", borde=30)
         + p_("M -130 -430 V 0 M 130 -430 V 0 M -130 -430 H 130 M -130 -330 H 130", borde=17, color="#7b8a72")
         + r(-156, -196, 312, 42, "#66735c", 8, 10)
         + p_("M -130 -154 L -150 40 M 130 -154 L 150 40", borde=28)
         + p_("M -130 -154 L -150 40 M 130 -154 L 150 40", borde=15, color="#66735c"))
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})">{g}</g>'


def sombra_joker(x, y, s, op=0.62):
    """La sombra del Joker en la pared: tupé, hombros en punta y la sonrisa vacía."""
    cuerpo = ("M -250 420 L -230 150 L -300 70 L -130 40 L -70 20 C -140 -20 -156 -110 -128 -170 "
              "C -170 -240 -96 -280 -70 -258 C -60 -340 40 -350 70 -296 C 130 -330 190 -250 128 -170 "
              "C 156 -100 130 -20 70 20 L 130 40 L 300 70 L 230 150 L 250 420 Z")
    sonrisa = ("M -104 -96 Q -56 -66 0 -62 Q 56 -66 104 -96 Q 84 -8 0 -4 Q -84 -8 -104 -96 Z")
    return (f'<g transform="translate({f(x)} {f(y)}) scale({s})">'
            f'<path d="{cuerpo}" fill="#06100a" opacity="{op}"/>'
            f'<path d="{sonrisa}" fill="#b6e86a" opacity="0.85"/>'
            f'<path d="M -92 -150 L -30 -126 L -82 -116 Z M 92 -150 L 30 -126 L 82 -116 Z" fill="#b6e86a" opacity="0.85"/></g>')


def risa(x, y, t, dur, tam=96, giro=-8):
    g = (f'<g transform="translate({x} {y}) rotate({giro})"><g>{ciclo("translate", ["0 0", "0 -10", "0 0"], 0.42)}'
         f'{texto(0, 0, "JA", tam, "#c8f56a", 16)}</g></g>')
    return estampa(g, x, y - tam * .35, t, dur, 2.0, 0.22)


# ================================================================ planos

def S001():
    """Gancho: Batman en primer plano; detrás, en el cielo, el casco del chico que entrenó."""
    uid, dur = "S001", DUR["S001"]
    hz = 1000
    casco = (atm.brillo(uid + "v", 600, 470, 470, 380, ROJO, 0.55)
             + cabeza_suelta(CABALLERO, 600, 470, 2.75, uid + "casco", -0.12, o=3))
    casco = (f'<g transform="translate(600 470)"><g>{transforma("scale", [0, 1.5], ["1.22", "1"], dur, LLEGA)}'
             f'<g transform="translate(-600 -470)">{aparece(casco, 0.25, 0.9, 0.96)}</g></g></g>')
    fondo = noche(uid, hz, 4) + casco + gotico(uid, hz + 60, 11, "#0d1233", (90, 250))
    base = POSES["de_pie"].con(cabeza_baja=10)
    bm = Actor(BATMAN, base, Vista(giro=20, picado=-7), "determinacion", borde="#ff5560", luz=1, parpadeos=(),
               claves=[(0.1, {}), (0.6, {"pose": base.con(cabeza_baja=4, cabeza_giro=-8)}),
                       (1.9, {}), (2.5, {"pose": base.con(cabeza_baja=12, cabeza_giro=14), "expresion": ODIO})])
    s = 2.25
    esq = bm.esqueleto()
    c = esq.marca("cabeza")
    enc = Encuadre(320 - c[0] * s, 910 - c[1] * s, s)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(bm, enc, entra(0.0, -70, 40, dur, 0.6))],
                 atmosfera=lluvia(1, 130, 0.45) + destello(0.2, "#cfe0ff", 0.7) + destello(2.0, "#ff6a6a", 0.25),
                 vineta=0.66, foco=(470, 720), t_foto=2.8)


def S002():
    """Azotea: Batman y su segundo Robin, que aterriza a su lado."""
    uid, dur = "S002", DUR["S002"]
    hz = 930
    fondo = noche(uid, hz, 7, (840, 250, 62)) + batsenal(uid, 250, 420, 0.95, (60, 1000), 0.2, dur) \
        + gotico(uid, hz + 30, 21, "#111840")
    medio = cornisa(1180) + gargola(905, 1184, 1.05, -1)
    bm = Actor(BATMAN.con(accesorios=("viento",)), POSES["decidido"].con(cabeza_baja=8), Vista(giro=20),
               "determinacion", borde="#6f8cff", luz=1,
               claves=[(1.4, {}), (2.0, {"pose": POSES["decidido"].con(cabeza_baja=16, cabeza_giro=24)})])
    cae = POSES["de_pie"].con(pierna_a=((22, 30), (8, -50)), pierna_b=((22, 30), (8, -50)),
                              brazo_a=((80, 10), (110, 10)), brazo_b=((80, 10), (110, 10)),
                              mano_a="abierta", mano_b="abierta", torso=14)
    firme = POSES["de_pie"].con(brazo_a=((48, 0), (-34, 40)), brazo_b=((48, 0), (-34, 40)), mano_a="puno",
                                mano_b="puno", pierna_a=((14, 0), (9, 0)), pierna_b=((14, 0), (9, 0)))
    rb = Actor(ROBIN.con(accesorios=("viento",)), cae, Vista(giro=-12), "feliz", (-0.3, -0.2), borde=AMBAR,
               luz=-1, fase=0.6, claves=[(0.55, {}), (1.0, {"pose": firme}),
                                         (2.4, {}), (2.9, {"pose": firme.con(cabeza_giro=-24, cabeza_ladeo=-6)})])
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 detras=sombra(285, 1186, 190) + sombra(668, 1186, 150),
                 actores=[(bm, Encuadre(285, 1180, 0.99)),
                          (rb, Encuadre(668, 1180, 0.96), entra(0.1, 120, -520, dur, 0.6))],
                 atmosfera=lluvia(2, 90, 0.3),
                 rotulos=[rotulo("JASON TODD", 305, 76, t=0.75, x=610),
                          rotulo("ROBIN II", 408, 60, color="#ffffff", caja="#c92a33", t=1.25, x=665)],
                 vineta=0.55, foco=(560, 800), t_foto=3.2)


def S003():
    """Callejón: el Joker surge detrás de Robin y le echa la mano encima."""
    uid, dur = "S003", DUR["S003"]
    escena = esc.callejon(uid, hz=800, semilla=17, paleta=dict(
        cielo1="#070b22", cielo2="#233267", pared="#2b2f55", junta="#151834", suelo1="#1e2546",
        neon="#d9902a", neon2="#4a9a5a"))
    for letra in "BAR":      # el rótulo del neón quedaba a medias detrás de los personajes
        escena.medio = escena.medio.replace(f">{letra}</text>", "></text>")
    base = POSES["de_pie"]
    rb = Actor(ROBIN, base.con(cabeza_giro=-10), Vista(giro=14), "neutral", (0, 0), borde=VERDE_ARKHAM, luz=1,
               claves=[(1.3, {}), (1.75, {"pose": base.con(cabeza_giro=26, cabeza_baja=-4), "expresion": "miedo",
                                          "mirada": (0.9, -0.3)}),
                       (2.9, {}), (3.3, {"pose": base.con(cabeza_giro=10, torso=-6, brazo_a=((40, 20), (100, 40)),
                                                           mano_a="abierta"), "mirada": (0, 0)})])
    agarra = POSES["de_pie"].con(brazo_a=((34, 40), (-4, 84)), brazo_b=((44, 30), (130, 30)), mano_a="abierta",
                                 mano_b="abierta", torso=12, ladeo=-6, cabeza_ladeo=-12)
    jk = Actor(JOKER, agarra.con(cabeza_ladeo=0), Vista(giro=-14, picado=-10), SONRISA, (-0.5, 0.2),
               borde="#9fe86a", luz=1, fase=0.5, parpadeos=(2.6,),
               claves=[(1.2, {}), (1.9, {"pose": agarra, "expresion": CARCAJADA})])
    enc_rb = Encuadre(385, 1520, 1.34)
    enc_jk = Encuadre(668, 1500, 1.55)
    risas = risa(190, 470, 2.1, dur, 90, -12) + risa(330, 350, 2.45, dur, 110, 6)
    return Plano(uid, dur, escena, actores=[(jk, enc_jk, entra(0.25, 300, 130, dur, 0.9)), (rb, enc_rb)],
                 delante=risas, atmosfera=lluvia(3, 100, 0.33)
                 + (f'<rect width="{W}" height="{H}" fill="#020408" opacity="0">'
                    f'{transforma("translate", [0, 1], ["0 0", "0 0"], dur)}<animate attributeName="opacity" '
                    f'begin="{f(dur - 0.45)}s" dur="0.4s" fill="freeze" values="0;0.85"/></rect>'),
                 vineta=0.7, foco=(560, 750), t_foto=3.0)


def S004():
    """La celda en picado: Jason atado a la silla y la sombra del Joker riéndose."""
    uid, dur = "S004", DUR["S004"]
    escena = celda(uid, 720, (150, 360))
    pared = (f'<g transform="translate(690 620)"><g>{transforma("scale", [0, 1.8], ["0.82", "1.1"], dur, LLEGA)}'
             f'<g>{ciclo("rotate", ["-2", "2", "-2"], 0.8)}{sombra_joker(0, 0, 1.3, 0.72)}</g></g></g>')
    rayas = ""
    for g in range(4):
        x0 = 90 + g * 84
        for i in range(5):
            d = (f"M {x0 + i * 14} 600 l 3 70" if i < 4 else f"M {x0 - 14} 660 L {x0 + 58} 610")
            rayas += aparece(p_(d, borde=8, color="#dfe8c8"), 0.15 + (g * 5 + i) * 0.085, 0.08)
    atado = POSES["sentado"].con(brazo_a=((8, -22), (-30, -20)), brazo_b=((8, -22), (-30, -20)),
                                 cabeza_baja=22, torso=12, cabeza_ladeo=8)
    rb = Actor(ROBIN, atado, Vista(giro=-8, picado=24), "dolor", (0, 0.5), borde=VERDE_ARKHAM, luz=1,
               claves=[(0.9, {}), (1.6, {"pose": atado.con(cabeza_baja=30, torso=18, cabeza_ladeo=-10),
                                         "expresion": ROTO})])
    enc = Encuadre(420, 1235, 1.12)
    esq = rb.esqueleto()
    pecho = enc.punto(esq.marca("pecho"))
    cuerdas = "".join(p_(f"M {pecho[0] - 108} {pecho[1] + dy} Q {pecho[0]} {pecho[1] + dy + 26} {pecho[0] + 108} {pecho[1] + dy - 6}",
                         borde=g, color=c) for dy in (8, 44) for c, g in ((TINTA, 20), ("#b9a070", 11)))
    risas = risa(820, 330, 0.5, dur, 100, 12) + risa(880, 470, 0.85, dur, 80, -6) + risa(700, 260, 1.2, dur, 70, -4)
    return Plano(uid, dur, escena, detras=pared + rayas + lampara(uid, 420, 260, 1000) + silla(420, 1215, 0.92),
                 actores=[(rb, enc)], delante=cuerdas + risas,
                 atmosfera=atm.niebla(uid, 4, 1240, VERDE_ARKHAM, 0.35, 5) + atm.polvo(4, 30, "#d8ffb0"),
                 vineta=0.72, foco=(480, 760), t_foto=2.4)


def foto(uid, x, y, w, h, contenido, pie="", giro=0, fondo="#2c3766"):
    """Fotografía en papel, centrada en (x, y)."""
    cid = f"{uid}marco"
    alto_pie = 76 if pie else 22
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro})">'
            + r(-w / 2 + 12, -h / 2 + 16, w, h, "#050806", op=0.45)
            + r(-w / 2, -h / 2, w, h, "#f1ecda", 9, 8)
            + f'<clipPath id="{cid}"><rect x="{f(-w / 2 + 22)}" y="{f(-h / 2 + 22)}" width="{f(w - 44)}" '
              f'height="{f(h - 22 - alto_pie)}"/></clipPath>'
            + r(-w / 2 + 22, -h / 2 + 22, w - 44, h - 22 - alto_pie, fondo)
            + f'<g clip-path="url(#{cid})">{contenido}</g>'
            + r(-w / 2 + 22, -h / 2 + 22, w - 44, h - 22 - alto_pie, "none", 6)
            + (texto(0, h / 2 - 22, pie, 46, "#1b1830") if pie else "") + "</g>")


def S005():
    """En Arkham, el Joker tacha en rojo la foto de Batman."""
    uid, dur = "S005", DUR["S005"]
    escena = celda(uid, 820)
    placa = (r(212, 222, 600, 112, "#1a2416", 10, 14) + r(226, 236, 572, 84, "#c9c8a0", 4, 8)
             + texto(512, 298, "ASILO ARKHAM", 54, "#1c2a14")
             + "".join(f'<circle cx="{x}" cy="278" r="7" fill="#5a6444"/>' for x in (244, 780)))
    retrato = (atm.brillo(uid + "f", 0, -40, 200, 200, "#8fa6ff", 0.6)
               + fijo(BATMAN, POSES["de_pie"], 0, 660, 1.14, uid + "bm", 0, "determinacion"))
    cuadro = foto(uid, 322, 675, 410, 530, retrato, "", -5)
    cruz = "".join(
        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{g}" stroke-linecap="round" stroke-dasharray="520" '
        f'stroke-dashoffset="520"><animate attributeName="stroke-dashoffset" begin="{f(t)}s" dur="0.3s" '
        f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="520;0"/></path>'
        for t, d in ((0.55, "M 180 480 Q 330 660 470 860"), (1.0, "M 475 505 Q 300 650 160 850"))
        for c, g in ((TINTA, 46), ("#d81f30", 30)))
    gotas = aparece(p_("M 232 565 v 70 M 440 835 v 92 M 402 587 v 50", borde=13, color="#d81f30"), 1.35, 0.5)
    base = POSES["de_pie"].con(brazo_a=((58, 40), (104, 42)), mano_a="senala", cabeza_ladeo=-6, ladeo=-3)
    fin = base.con(brazo_a=((34, 46), (58, 50)), cabeza_ladeo=12, cabeza_giro=14)
    jk = Actor(JOKER, base, Vista(giro=-28), SONRISA, (-0.8, 0), borde="#9fe86a", luz=1,
               claves=[(0.5, {}), (0.95, {"pose": base.con(brazo_a=((40, 56), (60, 70)))}),
                       (1.35, {"pose": fin, "expresion": CARCAJADA, "mirada": (0, 0)})])
    return Plano(uid, dur, escena, detras=placa,
                 actores=[(f"<g>{transforma('translate', [0, 0.45], ['-460 0', '0 0'], dur, LLEGA)}{cuadro}</g>", None),
                          (jk, Encuadre(752, 1500, 1.33), entra(0.05, 260, 0, dur))],
                 delante=cruz + gotas,
                 atmosfera=atm.niebla(uid, 5, 1250, VERDE_ARKHAM, 0.35, 5) + atm.polvo(5, 25, "#d8ffb0"),
                 vineta=0.62, foco=(512, 700), t_foto=2.3)


def S006():
    """Jason solo en el suelo; en su cabeza, Batman le da la espalda y se va."""
    uid, dur = "S006", DUR["S006"]
    escena = celda(uid, 700)
    cid = f"{uid}nube"
    nube = ("M 210 640 C 110 640 80 520 160 470 C 90 390 180 270 290 310 C 330 200 500 190 560 270 "
            "C 650 190 830 240 820 350 C 940 350 970 500 870 550 C 920 640 800 700 710 650 "
            "C 640 730 500 720 450 660 C 370 720 250 710 210 640 Z")
    calle = (r(80, 180, 920, 580, "#141c48") + gotico(uid + "n", 650, 33, "#0c1030", (60, 200))
             + r(80, 640, 920, 140, "#232c55")
             + atm.brillo(uid + "faro", 520, 420, 260, 300, "#9fb4ff", 0.6))
    paso_a = POSES["caminar"]
    paso_b = paso_a.con(pierna_a=paso_a.pierna_b, pierna_b=paso_a.pierna_a)
    bm = Actor(BATMAN, paso_a, Vista(giro=176), "neutral", borde="#9fb4ff", luz=1, respira=False,
               claves=[(0.55 * k, {"pose": paso_b if k % 2 else paso_a}) for k in range(1, int(dur / 0.55) + 1)])
    andar = (f'<g transform="translate(525 560)"><g>{transforma("scale", [0, dur], ["1.14", "0.74"], dur, "0.4 0 0.6 1")}'
             f'<g transform="translate(-525 -560)">{suelto(uid + "bm", bm, Encuadre(525, 705, 0.62), dur)}</g></g></g>')
    vision = (f'<g><path d="{nube}" fill="#141c48"/><clipPath id="{cid}"><path d="{nube}"/></clipPath>'
              f'<g clip-path="url(#{cid})">{calle}{andar}{lluvia(61, 60, 0.35)}</g>'
              f'<path d="{nube}" fill="none" stroke="#dfe8ff" stroke-width="12"/></g>')
    bolas = "".join(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="#141c48" stroke="#dfe8ff" stroke-width="9"/>'
                    for x, y, rad in ((318, 738, 34), (282, 806, 22), (262, 852, 13)))
    vision = estampa(vision + bolas, 512, 470, 0.15, dur, 0.55, 0.45)
    base = POSES["sentado"].con(brazo_a=((12, 40), (-30, 100)), brazo_b=((12, 40), (-30, 100)),
                                pierna_a=((14, 100), (4, -6)), pierna_b=((14, 100), (4, -6)), cabeza_baja=-8)
    rb = Actor(ROBIN, base, Vista(giro=22, picado=16), "miedo", (0.4, -0.9), borde="#9fb4ff", luz=1,
               claves=[(1.2, {}), (2.0, {"pose": base.con(cabeza_baja=20, torso=10, cabeza_ladeo=10),
                                         "expresion": ROTO, "mirada": (0, 0.6)})])
    return Plano(uid, dur, escena, detras=vision + sombra(300, 1200, 190),
                 actores=[(rb, Encuadre(300, 1236, 0.98))],
                 delante="".join(p_(f"M {x} -200 V {H + 100}", borde=38, color="#08100c") for x in (978, 872)),
                 atmosfera=atm.polvo(6, 30, "#d8ffb0"), vineta=0.66, foco=(480, 720), t_foto=2.0)


def mano_que_sujeta(x, y, piel, manga, codo, espejo=1):
    """Mano vista de cerca, pulgar por delante; (x, y) es donde pellizca."""
    muneca = (x - espejo * 90, y + 190)
    base = detalle.brazo(codo, muneca, piel, manga)
    palma = detalle.palma(muneca, 70, (x - espejo * 62, y + 74), 78, piel)
    pulgar = detalle.dedo([(x - espejo * 84, y + 96), (x - espejo * 30, y + 40), (x + espejo * 26, y + 8)],
                          [48, 38, 30], piel, una=True)
    return base + palma + pulgar


def S007():
    """Detalle: la foto de Batman con otro Robin, puesta delante de los ojos de Jason."""
    uid, dur = "S007", DUR["S007"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#14281a")
             + atm.brillo(uid + "g", 512, 640, 620, 720, VERDE_ARKHAM, 0.55)
             + sombra_joker(800, 420, 1.0, 0.5))
    dentro = (atm.brillo(uid + "a", 0, -120, 330, 300, "#ffd070", 0.75)
              + fijo(BATMAN, POSES["de_pie"].con(brazo_b=((60, 0), (10, 30)), mano_b="abierta", cabeza_giro=14),
                     -130, 500, 1.08, uid + "bm", 8, "feliz")
              + fijo(TIM, POSES["decidido"].con(cabeza_giro=-8), 150, 470, 1.02, uid + "tim", -8, "feliz"))
    cuadro = foto(uid, 512, 650, 720, 780, dentro, "NUEVO ROBIN", 0, "#7a5a2a")
    cuadro = (f'<g transform="translate(512 650)"><g>{transforma("rotate", [0, 0.45], ["-22", "-4"], dur, LLEGA)}'
              f'<g>{transforma("scale", [0, 0.45], ["1.5", "1"], dur, LLEGA)}'
              f'<g transform="translate(-512 -650)">{cuadro}</g></g></g></g>')
    mano = mano_que_sujeta(200, 950, "#8a3cb8", "#6c2e92", (-60, 1520))
    mano = f'<g>{entra(0.0, -200, 300, dur, 0.5)}{mano}</g>'
    circulo = ('<ellipse cx="660" cy="600" rx="150" ry="200" fill="none" stroke="#d81f30" stroke-width="18" '
               'stroke-linecap="round" stroke-dasharray="1110" stroke-dashoffset="1110" transform="rotate(-10 660 600)">'
               f'<animate attributeName="stroke-dashoffset" begin="0.75s" dur="0.5s" fill="freeze" '
               f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="1110;0"/></ellipse>')
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(cuadro, None)], delante=circulo + mano,
                 atmosfera=atm.polvo(7, 35, "#d8ffb0") + destello(0.4, "#ffffff", 0.45),
                 vineta=0.6, foco=(600, 640), t_foto=1.9)


def estatica(uid, x, y, w, h, semilla=3):
    rnd = random.Random(semilla)
    barras = "".join(r(x + rnd.uniform(0, w - 80), y + rnd.uniform(0, h - 14), rnd.uniform(30, 190),
                       rnd.uniform(4, 13), rnd.choice(("#ffffff", "#9aa2b8", "#1c2030")), op=0.8)
                     for _ in range(150))
    cid = f"{uid}est"
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            f'<g clip-path="url(#{cid})">{r(x, y, w, h, "#596074")}<g>{barras}'
            f'<animateTransform attributeName="transform" type="translate" dur="0.3s" repeatCount="indefinite" '
            f'calcMode="discrete" values="0 0;30 -40;-24 26;14 -14"/></g></g>')


def S008():
    """La cinta: el Joker ante la cámara, dispara fuera de cuadro, nieve y «enviado»."""
    uid, dur = "S008", DUR["S008"]
    x0, y0, w0, h0 = 92, 300, 840, 780
    cid = f"{uid}tv"
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#090b1c")
             + atm.brillo(uid + "tvl", 512, 690, 700, 700, "#7fd0c0", 0.4)
             + r(46, 252, 932, 900, "#2a2f44", 12, 40) + r(x0 - 12, y0 - 12, w0 + 24, h0 + 24, "#0d0f1a", 0, 26))
    cinta = celda(uid + "c", 700)
    base = POSES["de_pie"].con(cabeza_ladeo=10, brazo_a=((30, 30), (100, 40)), mano_a="abierta")
    apunta = POSES["de_pie"].con(brazo_b=((104, 30), (114, 10)), mano_b="pistola",
                                 brazo_a=((20, 20), (30, 40)), cabeza_giro=-14, cabeza_ladeo=-8)
    jk = Actor(JOKER, base, Vista(giro=10), CARCAJADA, (0, 0), borde="#9fe86a", luz=1,
               claves=[(0.6, {}), (1.2, {"pose": apunta, "expresion": SONRISA, "mirada": (0, 0)})])
    enc = Encuadre(304, 1560, 1.5)
    boca = enc.punto(rig.Esqueleto(JOKER, apunta, jk.vista).marca("mano_b"))
    victima = (silla(800, 1360, 0.9)
               + f'<g opacity="0.96">{fijo(ROBIN, POSES["sentado"].con(cabeza_baja=20, torso=12), 800, 1440, 0.92, uid + "v", 204, "dolor")}</g>')
    dentro = (cinta.fondo + cinta.medio + victima + suelto(uid + "jk", jk, enc, dur)
              + fogonazo(uid, boca[0] + 100, boca[1] - 24, 0.95, 2.0))
    nieve = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="2.2s" fill="freeze"/>'
             f'{estatica(uid, x0, y0, w0, h0)}</g>')
    enviado = (r(150, 620, 724, 250, "#10131f", 10, 24)
               + texto(512, 718, "VÍDEO ENVIADO", 62, "#ffffff")
               + texto(470, 815, "PARA: BATMAN", 56, AMBAR)
               + murcielago(778, 796, 0.62, AMBAR))
    hud = (f'<g><animate attributeName="opacity" dur="0.8s" repeatCount="indefinite" calcMode="discrete" values="1;0.2"/>'
           f'<circle cx="152" cy="362" r="18" fill="{ROJO}"/></g>' + texto(236, 382, "REC", 52, "#ffffff", 9)
           + p_("M 120 450 v -38 h 0 M 858 340 h 40 v 40 M 898 1000 v 40 h -40 M 166 1040 h -40 v -40",
                borde=8, color="#ffffff", op=0.8)
           + "".join(p_(f"M {x0} {y} h {w0}", borde=3, color="#000000", op=0.22) for y in range(y0 + 6, y0 + h0, 16)))
    pantalla = (f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{w0}" height="{h0}" rx="18"/></clipPath>'
                f'<g clip-path="url(#{cid})">{dentro}{nieve}{hud}{estampa(enviado, 512, 745, 3.0, dur, 1.7)}</g>')
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(pantalla, None)],
                 atmosfera=destello(2.0, "#ffffff", 0.95, 0.4), camara=1, vineta=0.55, foco=(512, 690),
                 t_foto=1.75)


def fogonazo(uid, x, y, s, t):
    pts = " L ".join(f"{f(rad * math.cos(i * math.pi / 8))} {f(rad * math.sin(i * math.pi / 8) * 0.7)}"
                     for i, rad in ((i, (110, 90)[(i // 2) % 2] if i % 2 == 0 else 36) for i in range(16)))
    return (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(t)}s" dur="0.22s"/>'
            f'{atm.brillo(uid + "fg", x, y, 260 * s, 220 * s, "#ffd070", 0.9)}'
            f'<g transform="translate({f(x)} {f(y)}) scale({s})"><path d="M {pts} Z" fill="#ffd35a" stroke="#ff8a2a" '
            f'stroke-width="9" stroke-linejoin="round"/><circle r="32" fill="#fffbe6"/></g></g>')


def S009():
    """Batman de rodillas ante la lápida de Jason, bajo la lluvia."""
    uid, dur = "S009", DUR["S009"]
    hz = 820
    fondo = noche(uid, hz, 9, (200, 260, 54)) + gotico(uid, hz, 41, "#10163a", (70, 200))
    medio = p_(f"M {esc.X0} {hz} Q 512 {hz - 60} {esc.X1} {hz} V {H + 100} H {esc.X0} Z", "#131a30", 8)
    for x, y, s in ((110, 880, 0.7), (900, 860, 0.62), (250, 830, 0.45)):
        medio += p_(f"M {x - 70 * s} {y + 80 * s} V {y - 60 * s} Q {x} {y - 140 * s} {x + 70 * s} {y - 60 * s} "
                    f"V {y + 80 * s} Z", "#252c4a", 6)
    lapida = (p_("M 512 1140 V 660 Q 512 520 680 514 Q 848 520 848 660 V 1140 Z", "#6a7290", 10)
              + p_("M 538 1120 V 668 Q 540 548 680 542 Q 820 548 822 668 V 1120", borde=8, color="#4a5272")
              + texto(680, 700, "JASON", 72, "#1a1e36") + texto(680, 778, "TODD", 72, "#1a1e36")
              + murcielago(680, 870, 0.75, "#1a1e36")
              + r(484, 1124, 392, 56, "#4a5272", 8, 8))
    antifaz = (p_("M 620 1148 Q 660 1118 700 1146 Q 740 1118 784 1146 Q 776 1196 730 1192 Q 710 1184 702 1170 "
                  "Q 690 1188 668 1192 Q 626 1192 620 1148 Z", "#141422", 7)
               + p_("M 642 1154 q 20 -12 42 4 q -20 16 -42 -4 Z M 722 1158 q 22 -16 42 -4 q -20 18 -42 4 Z", "#ffffff"))
    base = POSES["de_rodillas"].con(brazo_a=((12, 30), (-20, 70)), brazo_b=((22, 40), (10, 70)), torso=12,
                                    cabeza_baja=4)
    bm = Actor(BATMAN, base, Vista(giro=36), "tristeza", borde="#8fa6ff", luz=1, parpadeos=(),
               claves=[(0.6, {}), (1.8, {"pose": base.con(cabeza_baja=26, torso=22, cabeza_ladeo=6),
                                         "expresion": ROTO})])
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=lapida + antifaz + sombra(282, 1190, 210),
                 actores=[(bm, Encuadre(280, 1215, 1.23), entra(0.0, -30, 0, dur, 0.8))],
                 atmosfera=lluvia(9, 170, 0.45) + atm.salpicaduras(9, 1140, 1320, 26)
                 + destello(0.35, "#cfe0ff", 0.55),
                 vineta=0.68, foco=(512, 780), t_foto=2.4)


def S010():
    """Primerísimo: Jason vivo, con la J en la mejilla, abre los ojos con odio."""
    uid, dur = "S010", DUR["S010"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#10180f")
             + atm.brillo(uid + "v", 80, 500, 620, 800, VERDE_ARKHAM, 0.6)
             + aparece(atm.brillo(uid + "r", 940, 760, 660, 860, ROJO, 0.75), 0.6, 1.0))
    base = POSES["de_pie"].con(cabeza_baja=16)
    jn = Actor(JASON, base, Vista(giro=-10), "dolor", (0, 0.5), borde="#ff5058", luz=1, parpadeos=(),
               claves=[(0.1, {}), (0.45, {"pose": base.con(cabeza_baja=10), "expresion": "tristeza"}),
                       (1.25, {"pose": base.con(cabeza_baja=12, cabeza_ladeo=-4), "expresion": ODIO,
                               "mirada": (0, -0.1)})])
    enc = encuadrar("primerisimo", jn.esqueleto(), x=500, ajuste=0.83, dy=130)
    zoom = (f'<g transform="translate(512 700)"><g>{transforma("scale", [0, dur], ["1", "1.08"], dur, "0.4 0 0.6 1")}'
            f'<g transform="translate(-512 -700)">{suelto(uid + "j", jn, enc, dur)}</g></g></g>')
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(zoom, None)],
                 atmosfera=atm.polvo(10, 40, "#ff8a6a", 300, 1300, 0.8) + destello(1.2, "#ff2a3a", 0.35),
                 vineta=0.75, foco=(512, 660), t_foto=2.2)


def S011():
    """Contrapicado: el soldado de armadura se planta en una azotea de Gotham."""
    uid, dur = "S011", DUR["S011"]
    hz = 1050
    fondo = noche(uid, hz, 12) + batsenal(uid, 190, 400, 0.72, (330, 1100), 0.6, dur) \
        + gotico(uid, hz, 52, "#111840", (180, 420))
    medio = cornisa(1176, color="#171a32") + gargola(100, 1180, 1.15, 1)
    cae = POSES["de_pie"].con(pierna_a=((34, 34), (10, -76)), pierna_b=((34, 34), (10, -76)), torso=36,
                              brazo_a=((60, 20), (70, 40)), brazo_b=((20, 50), (0, 30)), mano_a="abierta",
                              mano_b="puno", cabeza_baja=18)
    firme = POSES["decidido"].con(pierna_a=((17, 0), (13, 0)), pierna_b=((17, 0), (13, 0)), cabeza_baja=8)
    ca = Actor(CABALLERO, cae, Vista(giro=-16, picado=-15), "neutral", borde="#ff4a55", luz=1,
               claves=[(0.55, {}), (1.45, {"pose": firme}),
                       (2.6, {}), (3.1, {"pose": firme.con(cabeza_giro=-18)})])
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(560, 1190, 230),
                 actores=[(ca, Encuadre(560, 1190, 1.1), entra(0.0, 0, -900, dur, 0.55))],
                 delante=aparece(atm.niebla(uid, 11, 1180, "#8a96c8", 0.6, 6, 130), 0.5, 0.3),
                 atmosfera=lluvia(11, 150, 0.42) + destello(0.55, "#dfe8ff", 0.65),
                 vineta=0.6, foco=(560, 760), t_foto=2.4)


def tanque(x, y, s=1.0, espejo=1):
    g = (sombra(0, 6, 260)
         + r(-230, -86, 460, 92, "#10131f", 9, 46)
         + "".join(f'<circle cx="{cx}" cy="-40" r="34" fill="#2b3147" stroke="{TINTA}" stroke-width="7"/>'
                   for cx in range(-180, 200, 90))
         + p_("M -224 -86 L -184 -168 H 170 L 236 -86 Z", "#36415e", 9)
         + p_("M -120 -168 L -92 -250 H 76 L 118 -168 Z", "#45527a", 9)
         + p_("M -90 -220 L -300 -238", borde=40) + p_("M -90 -220 L -300 -238", borde=26, color="#45527a")
         + r(-328, -258, 44, 42, "#2b3147", 7, 6)
         + p_("M -150 -130 H 140", borde=8, color="#6b7aa8")
         + r(-48, -222, 96, 20, ROJO, 5, 8))
    luz = atm.brillo(f"tq{int(x)}", 0, -212, 120, 70, ROJO, 0.8, parpadeo=1.6 + (x % 3) * 0.3)
    return f'<g transform="translate({x} {y}) scale({s * espejo} {s})">{g}{luz}</g>'


def S012():
    """El ejército y, al frente, el Caballero de Arkham que da la orden."""
    uid, dur = "S012", DUR["S012"]
    hz = 760
    fondo = noche(uid, hz, 14) + gotico(uid, hz, 61, "#101538", (160, 360), ROJO, 0.08) \
        + atm.brillo(uid + "h", 512, hz, 660, 260, "#c83040", 0.55)
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#171b30", 8)
    medio += p_(f"M 440 {hz} L 120 {H} M 584 {hz} L 904 {H}", borde=8, color="#39406a")
    tropa = tanque(150, 862, 0.62, -1) + tanque(880, 862, 0.62)
    marcha = POSES["decidido"].con(mano_a="puno", mano_b="puno")
    for k, (y, s, xs) in enumerate(((868, 0.27, (330, 425, 520, 615, 710)), (950, 0.38, (210, 345, 690, 825)),
                                    (1070, 0.54, (135, 890)))):
        fila = "".join(fijo(SOLDADO, marcha, x, y, s, f"{uid}s{k}{i}", 0, "neutral") for i, x in enumerate(xs))
        tropa += (f'<g>{entra(0.1 + 0.18 * k, 0, 46, dur, 0.5)}<g>'
                  f'{ciclo("translate", ["0 0", "0 -7", "0 0"], 0.7, k * 0.2)}{fila}</g></g>')
    orden = POSES["decidido"].con(brazo_b=((76, 30), (150, 20)), mano_b="puno")
    ca = Actor(CABALLERO, POSES["decidido"], Vista(giro=10, picado=-8), "neutral", borde="#ff4a55", luz=-1,
               claves=[(1.0, {}), (1.6, {"pose": orden})])
    enc = encuadrar("americano", rig.Esqueleto(CABALLERO, POSES["decidido"], ca.vista), x=512, ajuste=0.84, dy=230)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=tropa,
                 actores=[(ca, enc, entra(0.0, 0, 90, dur, 0.5))],
                 atmosfera=atm.niebla(uid, 12, 1300, "#8a3a5a", 0.4, 5) + lluvia(12, 70, 0.28)
                 + destello(1.6, "#ff3040", 0.3),
                 rotulos=[rotulo("CABALLERO\nDE ARKHAM", 340, 74, color="#ffffff", caja="#b51f2e", t=0.55)],
                 vineta=0.6, foco=(512, 760), t_foto=2.5)


def S013():
    """El Caballero estudia un holograma de Batman con sus armas y puntos débiles."""
    uid, dur = "S013", DUR["S013"]
    cian = "#6fe0ff"
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#0a1028")
             + atm.brillo(uid + "h", 680, 640, 520, 640, cian, 0.35))
    rej = "".join(f"M {x} -200 V {H} " for x in range(-90, 1200, 96))
    rej += "".join(f"M {esc.X0} {y} H {esc.X1} " for y in range(0, 1600, 96))
    fondo += p_(rej, borde=2, color="#2a4a7a", op=0.6)
    holo = fijo(BATMAN, POSES["de_pie"].con(brazo_a=((36, 0), (30, 0)), brazo_b=((36, 0), (30, 0))),
                645, 1080, 0.86, uid + "holo", 0, "neutral")
    filtro = (f'<defs><filter id="{uid}azul" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" '
              'values="0.15 0.2 0.1 0 0.1  0.3 0.5 0.2 0 0.35  0.35 0.55 0.25 0 0.5  0 0 0 0.92 0"/></filter></defs>')
    holo = (filtro + f'<g filter="url(#{uid}azul)">{holo}</g>'
            + "".join(p_(f"M 475 {y} h 340", borde=3, color="#c8f6ff", op=0.35) for y in range(450, 1080, 22)))
    holo = f'<g>{ciclo("translate", ["0 0", "0 -12", "0 0"], 1.9)}{holo}</g>'
    base_h = (f'<ellipse cx="645" cy="1105" rx="190" ry="40" fill="#1a3560" stroke="{cian}" stroke-width="9"/>'
              + p_("M 485 1090 L 555 620 H 735 L 805 1090 Z", cian, op=0.1))
    marcas = ""
    for t, x, y, tx, ty, etiqueta in ((0.4, 645, 535, 765, 372, "CAPUCHA"), (0.85, 645, 690, 805, 590, "PECHO"),
                                      (1.3, 645, 834, 780, 990, "CINTURÓN")):
        m = (f'<circle cx="{x}" cy="{y}" r="44" fill="none" stroke="{ROJO}" stroke-width="10"/>'
             + p_(f"M {x - 62} {y} h 34 M {x + 28} {y} h 34 M {x} {y - 62} v 34 M {x} {y + 28} v 34",
                  borde=9, color=ROJO)
             + p_(f"M {x + 30} {y - 30 if ty < y else y + 30} L {tx} {ty}", borde=5, color=ROJO)
             + texto(tx - 20, ty - 8 if ty < y else ty + 40, etiqueta, 40, "#ffffff", 10))
        marcas += estampa(m, x, y, t, dur, 2.2)
    bat = (r(560, 1130, 260, 4, cian, op=0.5) + f'<g transform="translate(160 480)"><g>'
           f'{ciclo("rotate", ["0", "180", "360"], 2.4, curvas="0.4 0.4 0.6 0.6")}{murcielago(0, 0, 0.9, cian)}</g></g>')
    base = POSES["de_pie"].con(brazo_a=((10, 14), (-30, 70)), brazo_b=((26, 56), (44, 96)), mano_b="senala")
    ca = Actor(CABALLERO, base, Vista(giro=58), "neutral", borde=cian, luz=1,
               claves=[(0.3, {}), (0.8, {"pose": base.con(brazo_b=((60, 62), (80, 84)), cabeza_baja=-4)}),
                       (1.8, {}), (2.3, {"pose": base.con(brazo_b=((40, 60), (60, 90)), cabeza_baja=10)})])
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=base_h + holo + bat,
                 actores=[(ca, Encuadre(238, 1520, 1.38), entra(0.05, -200, 0, dur))], delante=marcas,
                 atmosfera=atm.polvo(13, 30, cian), vineta=0.6, foco=(560, 700), t_foto=2.5)


def batarang(x, y, s=1.0, giro=0, color="#2a2f44"):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">'
            + p_("M 0 -10 L 8 -26 L 14 -10 Q 50 -30 96 -18 Q 66 -2 62 26 Q 40 6 24 18 L 0 40 L -24 18 "
                 "Q -40 6 -62 26 Q -66 -2 -96 -18 Q -50 -30 -14 -10 L -8 -26 Z", color, 8)
            + p_("M -70 -16 Q -40 -18 -16 -4 M 70 -16 Q 40 -18 16 -4", borde=5, color="#9aa6c8") + "</g>")


def S014():
    """Recuerdo en la batcueva: Batman enseña a Robin a lanzar el batarang."""
    uid, dur = "S014", DUR["S014"]
    fondo = (esc._grad(f"{uid}cueva", [(0, "#1c1220"), (1, "#6a4424")])
             + r(esc.X0, -200, esc.X1 - esc.X0, H + 300, f"url(#{uid}cueva)")
             + p_(f"M {esc.X0} -200 H {esc.X1} V 300 L 980 480 L 900 250 L 800 340 L 720 200 L 620 290 L 500 180 "
                  "L 380 330 L 300 210 L 200 370 L 100 250 L -140 470 Z", "#140d18", 8)
             + atm.brillo(uid + "l", 512, 560, 560, 460, "#ffc870", 0.55))
    for i, x in enumerate((150, 630)):
        fondo += r(x, 620, 260, 190, "#22180f", 10, 14) + r(x + 18, 638, 224, 154, "#c8913a", 4, 6)
        fondo += p_(f"M {x + 34} {760 - i * 30} l 50 -60 l 40 34 l 56 -74 l 40 40", borde=8, color="#3a2408")
    medio = r(esc.X0, 1150, esc.X1 - esc.X0, H, "#2c1c18", 8)
    diana = "".join(f'<circle cx="862" cy="420" r="{rad}" fill="{c}" stroke="{TINTA}" stroke-width="6"/>'
                    for rad, c in ((78, "#e8dcc0"), (52, "#b5342c"), (26, "#e8dcc0"), (9, "#b5342c")))
    listo = POSES["de_pie"].con(brazo_b=((54, -10), (150, -20)), mano_b="sujeta", brazo_a=((20, 30), (30, 60)),
                                pierna_a=((12, -14), (10, -10)), pierna_b=((12, 16), (10, 4)))
    lanza = listo.con(brazo_b=((80, 56), (104, 40)), mano_b="abierta", torso=10)
    rb = Actor(ROBIN, listo, Vista(giro=28), "determinacion", (0.8, -0.4), borde="#ffc870", luz=1,
               claves=[(0.9, {}), (1.3, {"pose": lanza, "expresion": "feliz"})])
    guia = POSES["de_pie"].con(brazo_b=((40, 50), (60, 90)), mano_b="abierta", brazo_a=((12, 6), (8, 10)),
                               torso=10, cabeza_baja=12, cabeza_ladeo=8)
    bm = Actor(BATMAN, guia, Vista(giro=28), "neutral", (0.6, 0.2), borde="#ffc870", luz=1, fase=0.7,
               claves=[(1.2, {}), (1.8, {"pose": guia.con(cabeza_baja=18, cabeza_giro=16), "expresion": "feliz"})])
    enc_rb = Encuadre(610, 1205, 0.9)
    mano = enc_rb.punto(rig.Esqueleto(ROBIN, listo, rb.vista).marca("mano_b"))
    vuela = (f'<g>{transforma("translate", [0, 1.1, 1.5], [f"{f(mano[0])} {f(mano[1] - 26)}", f"{f(mano[0])} {f(mano[1] - 26)}", "862 420"], dur, "0.5 0 0.9 0.6")}'
             f'<g>{transforma("rotate", [0, 1.1, 1.5], ["-30", "-30", "694"], dur, "0.3 0 0.7 1")}{batarang(0, 0, 0.62)}</g></g>')
    impacto = estampa(p_("M 800 350 L 772 322 M 924 350 L 952 322 M 800 490 L 772 518 M 924 490 L 952 518",
                         borde=10, color="#fff2c0"), 862, 420, 1.5, dur, 0.4)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=diana + sombra(330, 1200, 180) + sombra(610, 1205, 130),
                 actores=[(bm, Encuadre(315, 1195, 1.02)), (rb, enc_rb)], delante=vuela + impacto,
                 atmosfera=atm.polvo(14, 45, "#ffd9a0", 300, 1150, 0.8)
                 + f'<rect width="{W}" height="{H}" fill="#c8803a" opacity="0.14"/>',
                 vineta=0.72, foco=(512, 760), t_foto=2.2)


def S015():
    """El Espantapájaros suelta el gas junto al Caballero; Batman cae de rodillas."""
    uid, dur = "S015", DUR["S015"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#0b1420")
             + noche(uid, 900, 15) + gotico(uid, 900, 71, "#0d1a26", (90, 260), "#b8d84a", 0.1)
             + atm.brillo(uid + "g", 512, 760, 700, 620, "#7ad83a", 0.6))
    medio = r(esc.X0, 900, esc.X1 - esc.X0, H, "#122018", 8)
    base = POSES["de_pie"].con(brazo_a=((20, 30), (40, 80)), brazo_b=((14, 6), (10, 20)), mano_a="abierta",
                               cabeza_ladeo=10)
    alza = base.con(brazo_a=((62, 46), (110, 60)), mano_a="sujeta", cabeza_ladeo=-8, torso=8)
    es = Actor(ESPANTA, base, Vista(giro=16), "neutral", borde="#b8f060", luz=1,
               claves=[(0.3, {}), (0.9, {"pose": alza})])
    ca = Actor(CABALLERO, POSES["brazos_cruzados"], Vista(giro=-22), "neutral", borde="#ff4a55", luz=-1,
               fase=0.8, claves=[(1.8, {}), (2.4, {"pose": POSES["brazos_cruzados"].con(cabeza_baja=14)})])
    enc_es = Encuadre(315, 1170, 0.96)
    frasco_en = enc_es.punto(rig.Esqueleto(ESPANTA, alza, es.vista).marca("mano_a"))
    fx, fy = frasco_en
    frasco = (atm.brillo(uid + "fr", fx, fy - 20, 120, 120, "#c8ff5a", 0.9, parpadeo=1.3)
              + r(fx - 28, fy - 62, 56, 84, "#a8f04a", 8, 14) + r(fx - 18, fy - 84, 36, 24, "#6a6f7a", 7, 5))
    gas = atm.humo(uid + "f", fx, fy - 70, "#a8e860", 6, 260, 2.2, 1.1)
    de_rod = POSES["de_rodillas"].con(brazo_a=((42, 30), (150, 40)), brazo_b=((24, 50), (-10, 40)),
                                      mano_a="abierta", mano_b="abierta", torso=14)
    bm = Actor(BATMAN, POSES["decidido"], Vista(giro=-24, picado=12), "determinacion", borde="#b8f060", luz=1,
               claves=[(1.6, {}), (2.3, {"pose": de_rod.con(cabeza_baja=16, cabeza_ladeo=-14), "expresion": "dolor"}),
                       (3.2, {}), (3.9, {"pose": de_rod.con(torso=34, cabeza_baja=24, cabeza_ladeo=10)})])
    verde = (atm.niebla(uid + "a", 15, 1130, "#8ae040", 0.62, 7, 150)
             + atm.niebla(uid + "b", 25, 900, "#6fc030", 0.3, 4, 120))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(315, 1175, 150) + sombra(765, 1150, 150),
                 actores=[(es, enc_es, entra(0.0, -220, 0, dur)),
                          (ca, Encuadre(765, 1145, 0.92), entra(0.15, 220, 0, dur)),
                          (bm, Encuadre(575, 1360, 0.82), entra(0.6, 0, 200, dur, 0.8))],
                 delante=aparece(frasco + gas, 0.55, 0.3) + aparece(verde, 1.2, 1.0),
                 atmosfera=atm.polvo(15, 45, "#c8ff7a", 400, 1300, 0.8) + destello(1.7, "#b8ff5a", 0.4),
                 rotulos=[rotulo("ESPANTAPÁJAROS", 300, 66, caja="#4e8a26", t=0.35)],
                 vineta=0.62, foco=(512, 760), t_foto=3.1)


def S016():
    """Sobre el hombro del Caballero: Batman le reconoce y le tiende la mano."""
    uid, dur = "S016", DUR["S016"]
    hz = 820
    escena = esc.Capas(noche(uid, hz, 16, (860, 270, 70)) + gotico(uid, hz, 81, "#111840"),
                       cornisa(1100), "")
    base = POSES["de_pie"].con(cabeza_baja=6)
    mano = base.con(brazo_a=((20, 70), (42, 80)), mano_a="abierta", torso=6, cabeza_ladeo=-7)
    bm = Actor(BATMAN, base, Vista(giro=-20), "determinacion", (-0.4, 0), borde="#8fa6ff", luz=1, parpadeos=(),
               claves=[(0.1, {}), (0.7, {"expresion": "sorpresa", "pose": base.con(cabeza_baja=-4)}),
                       (1.5, {"pose": mano, "expresion": "tristeza"})])
    enc = Encuadre(690, 1545, 1.6)
    ca = Actor(CABALLERO, POSES["de_pie"], Vista(giro=152), "neutral", penumbra=0.35, borde="#ff4a55", luz=1,
               fase=0.5, claves=[(1.8, {}), (2.4, {"pose": POSES["de_pie"].con(cabeza_baja=16, cabeza_giro=-10)})])
    esq = ca.esqueleto()
    s = 2.0
    c = esq.marca("cabeza")
    enc_ca = Encuadre(210 - c[0] * s, 800 - c[1] * s, s)
    return Plano(uid, dur, escena, actores=[(bm, enc), (ca, enc_ca, entra(0.0, -90, 0, dur, 0.8))],
                 atmosfera=lluvia(16, 110, 0.36) + destello(0.55, "#eaf0ff", 0.5),
                 vineta=0.66, foco=(650, 650), t_foto=2.3)


def S017():
    """Detalle: el mapa de Gotham lleno de cruces y las manos de Batman buscando."""
    uid, dur = "S017", DUR["S017"]
    fondo = detalle.mesa(uid, "#2a2a44")
    mapa = r(90, 420, 844, 790, "#cdbb8a", 10, 10)
    rnd = random.Random(17)
    calles = "".join(f"M {90} {y} L {934} {y + rnd.randint(-70, 70)} " for y in range(500, 1200, 92))
    calles += "".join(f"M {x} 420 L {x + rnd.randint(-70, 70)} 1210 " for x in range(160, 930, 104))
    mapa += p_(calles, borde=5, color="#9c8458")
    mapa += p_("M 90 1000 C 260 900 360 1090 540 990 C 700 900 760 760 934 780", borde=46, color="#5f86a8")
    mapa += r(346, 432, 332, 70, "#cdbb8a", 6, 8) + texto(512, 484, "GOTHAM", 48, "#4a3418")
    cruces = ""
    for i, (x, y) in enumerate(((190, 580), (356, 640), (232, 820), (800, 590), (680, 700), (830, 880),
                                (640, 1090), (330, 1100), (180, 960), (440, 560))):
        d = f"M {x - 30} {y - 30} L {x + 30} {y + 30} M {x + 30} {y - 30} L {x - 30} {y + 30}"
        cruces += estampa(p_(d, borde=24) + p_(d, borde=13, color="#d81f30"), x, y, 0.1 + i * 0.16, dur, 2.6, 0.18)
    buscado = (fijo(ROBIN, POSES["de_pie"], 0, 420, 0.92, uid + "rb", 0, "feliz"))
    cuadro = foto(uid, 512, 772, 290, 370, buscado, "JASON", -5, "#8aa8d0")
    cuadro = f'<g>{entra(0.2, 0, -120, dur, 0.45)}{cuadro}</g>'
    meses = ""
    for i, m in enumerate(("MES 1", "MES 4", "MES 9")):
        g = (r(352, 244, 320, 130, "#f4f0e0", 9, 12) + r(352, 244, 320, 38, "#c92a33", 7, 10)
             + texto(512, 355, m, 62, "#1b1830"))
        meses += estampa(g, 512, 310, 0.15 + i * 0.6, dur, 1.5, 0.2)
    negro = BATMAN.zapatos

    def mano(x, y, lado):
        muneca = (x + lado * 120, y + 190)
        out = detalle.brazo((x + lado * 330, 1620), muneca, "#3a4266", BATMAN.color)
        out += detalle.palma(muneca, 66, (x + lado * 60, y + 80), 76, "#3a4266")
        for dx, dy, rad in ((-12, -10, 26), (40, 4, 28), (88, 36, 26)):
            out += detalle.dedo([(x + lado * (60 + dx * .5), y + 80 + dy * .5), (x + lado * (dx + 8), y + 34 + dy),
                                 (x + lado * (dx - 14), y - 4 + dy)], [rad + 6, rad, rad - 5], "#3a4266", una=False)
        out += detalle.dedo([(x + lado * 110, y + 150), (x + lado * 6, y + 140), (x - lado * 46, y + 112)],
                            [44, 32, 24], "#3a4266", una=False)
        return out

    manos = (f'<g>{entra(0.0, -90, 140, dur, 0.6)}{mano(200, 990, -1)}</g>'
             f'<g><animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" fill="freeze" '
             f'calcMode="spline" keyTimes="0;0.3;0.65;1" keySplines="0.65 0 0.35 1;0.65 0 0.35 1;0.65 0 0.35 1" '
             f'values="40 90;-70 -40;10 20;-20 -10"/>{mano(826, 975, 1)}</g>')
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(mapa + cruces + cuadro, None)],
                 delante=manos + meses, atmosfera=atm.polvo(17, 25, "#ffd9a0") + lluvia(17, 25, 0.12),
                 vineta=0.6, foco=(512, 760), t_foto=2.4)


def S018():
    """Jason se quita el casco: debajo, el chico con la J en la mejilla."""
    uid, dur = "S018", DUR["S018"]
    hz = 850
    escena = esc.Capas(noche(uid, hz, 18) + batsenal(uid, 800, 370, 0.6, (940, 900), 0.0, dur)
                       + gotico(uid, hz, 91, "#121945"), cornisa(1230), "")
    puesto = POSES["de_pie"].con(brazo_a=((62, 34), (176, 26)), brazo_b=((62, 34), (176, 26)),
                                 mano_a="sujeta", mano_b="sujeta")
    fuera = POSES["de_pie"].con(brazo_a=((14, 6), (8, 8)), brazo_b=((24, 28), (-34, 74)), mano_b="sujeta",
                                mano_a="puno")
    vista = Vista(giro=8)
    jn = Actor(JASON, puesto, vista, "determinacion", (0, 0), borde=AMBAR, luz=1, parpadeos=(2.6,),
               claves=[(0.45, {}), (1.6, {"pose": fuera, "expresion": "tristeza"}),
                       (2.7, {}), (3.4, {"pose": fuera.con(cabeza_baja=8, cabeza_giro=14), "expresion": "determinacion",
                                         "mirada": (0.5, 0)})])
    s = 1.62
    ref = rig.Esqueleto(JASON, fuera, vista)
    c = ref.marca("cabeza")
    enc = Encuadre(512 - c[0] * s, 640 - c[1] * s, s)
    cabeza = enc.punto(c)
    mano = enc.punto(ref.marca("mano_b"))
    casco = escribir([cara.cabeza(CABALLERO, 0.12, "neutral", (0, 0), uid + "casco", 4, -1)])
    t_ = [0, 0.45, 1.0, 1.75]
    pos = [f"{f(cabeza[0])} {f(cabeza[1])}", f"{f(cabeza[0])} {f(cabeza[1])}",
           f"{f(cabeza[0] + 20)} {f(cabeza[1] - 330)}", f"{f(mano[0] + 40)} {f(mano[1] - 20)}"]
    yelmo = (f'<g>{transforma("translate", t_, pos, dur)}<g>{transforma("rotate", t_, ["0", "0", "-8", "18"], dur)}'
             f'<g>{transforma("scale", t_, [f(s * 1.05), f(s * 1.05), f(s), "0.92"], dur)}{casco}</g></g></g>')
    return Plano(uid, dur, escena, actores=[(jn, enc)], delante=yelmo,
                 atmosfera=lluvia(18, 90, 0.3) + destello(0.75, "#ffd9a0", 0.35),
                 vineta=0.62, foco=(512, 650), t_foto=3.0)


def S019():
    """Jason sujeta a Batman al borde de la azotea; y la pregunta."""
    uid, dur = "S019", DUR["S019"]
    hz = 1180
    fondo = (noche(uid, hz, 19, (840, 240, 56)) + gotico(uid, hz + 120, 95, "#0f1540", (220, 460))
             + atm.brillo(uid + "c", 512, 1560, 800, 420, AMBAR, 0.55))
    borde_x, borde_y = 520, 955
    torre = (r(esc.X0, borde_y, borde_x - esc.X0, H, "#1d2140", 10)
             + r(esc.X0, borde_y - 6, borde_x - esc.X0 + 26, 50, "#394276", 9, 8))
    for y in range(borde_y + 100, H, 190):
        for x in (40, 200, 360):
            torre += r(x, y, 70, 118, AMBAR if (x + y) % 3 == 0 else "#0d1028", 8, 32)
    torre += gargola(470, borde_y + 420, 1.0, 1)
    agacha = POSES["de_rodillas"].con(torso=44, ladeo=14, brazo_b=((34, 40), (22, 34)), mano_b="sujeta",
                                      brazo_a=((30, -20), (20, 10)), mano_a="abierta", cabeza_baja=2)
    tira = agacha.con(torso=30, ladeo=10, brazo_b=((44, 44), (36, 38)))
    jn = Actor(JASON, agacha, Vista(giro=28, picado=6), "determinacion", (0.6, 0.7), borde=AMBAR, luz=1,
               claves=[(0.7, {}), (1.7, {"pose": tira, "expresion": ODIO}),
                       (2.6, {}), (3.2, {"pose": tira.con(cabeza_giro=-10), "expresion": "neutral",
                                         "mirada": (0.5, 0.5)})])
    enc_jn = Encuadre(385, borde_y + 34, 1.02)
    cuelga = POSES["de_pie"].con(brazo_a=((168, 6), (176, 4)), brazo_b=((28, 10), (20, 30)), mano_a="sujeta",
                                 mano_b="abierta", pierna_a=((10, 14), (4, -20)), pierna_b=((14, -6), (8, -34)),
                                 cabeza_baja=-14, cabeza_ladeo=6)
    bm = Actor(BATMAN, cuelga, Vista(giro=-16), "sorpresa", (-0.5, -0.8), borde="#8fa6ff", luz=-1,
               claves=[(0.8, {}), (1.8, {"pose": cuelga.con(cabeza_ladeo=-4), "expresion": "neutral"})])
    s = 0.86
    p1 = enc_jn.punto(rig.Esqueleto(JASON, tira, jn.vista).marca("mano_b"))
    p0 = enc_jn.punto(rig.Esqueleto(JASON, agacha, jn.vista).marca("mano_b"))
    q = rig.Esqueleto(BATMAN, cuelga, bm.vista).marca("mano_a")
    enc_bm = Encuadre(p1[0] - q[0] * s + 6, p1[1] - q[1] * s + 6, s)
    sube = transforma("translate", [0, 0.7, 1.7], [f"{f(p0[0] - p1[0])} {f(p0[1] - p1[1])}"] * 2 + ["0 0"], dur)
    pendulo = (f'<g transform="translate({f(p1[0])} {f(p1[1])})"><g>{ciclo("rotate", ["-2.4", "2.4", "-2.4"], 2.4)}'
               f'<g transform="translate({f(-p1[0])} {f(-p1[1])})">{suelto(uid + "bm", bm, enc_bm, dur)}</g></g></g>')
    return Plano(uid, dur, esc.Capas(fondo, torre, ""),
                 actores=[(f"<g>{sube}{pendulo}</g>", None), (jn, enc_jn)],
                 atmosfera=lluvia(19, 110, 0.36) + destello(1.7, "#ffd9a0", 0.3),
                 rotulos=[rotulo("¿Y TÚ?", 320, 108, t=2.5)],
                 vineta=0.55, foco=(560, 760), t_foto=3.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ================================================================ hojas de reparto

def _lienzo_hoja(cuerpo):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" '
            f'height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#e9ebf2"/>{cuerpo}</svg>')


def _de_pie(p, x, s, uid, expr, giro=10, pose="de_pie"):
    return sombra(x, 1282, 170 * s / 1.2, 0.18) + fijo(p, POSES[pose], x, 1270, s, uid, giro, expr)


HOJAS = {
    "batman": lambda: _de_pie(BATMAN, 512, 1.3, "hbm", "determinacion"),
    "joker": lambda: _de_pie(JOKER, 512, 1.3, "hjk", SONRISA),
    "espantapajaros": lambda: _de_pie(ESPANTA, 512, 1.3, "hes", "neutral"),
    "jason": lambda: (_de_pie(ROBIN, 270, 0.98, "hrb", "feliz", 8)
                      + _de_pie(JASON, 735, 1.12, "hja", "determinacion", -8)
                      + cabeza_suelta(CABALLERO, 885, 1150, 0.72, "hcasco", -0.25)),
}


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
            print(k, "ok", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(_lienzo_hoja(HOJAS[k]()), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 0)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
