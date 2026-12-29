"""
«God of War: la historia de Kratos»: 19 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/kratos.py                  # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/kratos.py S013 ares hoja   # algo suelto

Salida: data/ilustraciones/god_of_war_la_historia_de_kratos/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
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
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, suave, capsula, escribir,  # noqa: E402
                     transforma, ciclo, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "god_of_war_la_historia_de_kratos"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-29" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
ORO = "#f0c23b"
BRONCE = "#b07a35"
ROJO = "#b8262c"
FUEGO = "#ff7a1f"
CUERO = "#5a3320"


# ================================================================ reparto

KRATOS = Personaje("kratos", piel="#dcd8cf", pelo=("calvo", "#1d1716"), ojos="#8a5a20",
                   superior="desnudo", color="#dcd8cf", pantalon="#dcd8cf", zapatos=CUERO,
                   mandibula="cuadrada", corpulencia=1.2, barba="completa",
                   accesorios=("marca_roja", "guerrero", "cadenas"))
# antes de la maldición: piel morena; el resto, idéntico
MORENO = KRATOS.con(nombre="moreno", piel="#b9784e", color="#b9784e", pantalon="#b9784e")
GENERAL = MORENO.con(nombre="general", accesorios=("marca_roja", "guerrero", "coraza"))
MORTAL = GENERAL.con(nombre="mortal", accesorios=("marca_roja", "guerrero"))
ARES = Personaje("ares", piel="#a85a40", pelo=("fuego", "#7a200e"), ojos="#ffb21f",
                 superior="armadura", color="#24222c", pantalon="#1b1922", zapatos="#131118",
                 mandibula="cuadrada", corpulencia=1.34, barba="fuego", accesorios=("hombreras_ares",))
ATENEA = Personaje("atenea", piel="#f1cbab", pelo=("melena", "#8a5a2a"), ojos="#3f7f9a",
                   superior="tunica", color="#f4efe2", pantalon="#f4efe2", zapatos="#c99a3a",
                   mandibula="fina", corpulencia=0.88, accesorios=("casco", "pestanas", "oro"))
ORACULO = Personaje("oraculo", piel="#c7a58e", pelo=("melena", "#cfcbd6"), ojos="#8ff4ff",
                    superior="tunica", color="#3e2a56", pantalon="#3e2a56", zapatos="#2a1c30",
                    mandibula="fina", corpulencia=0.86, accesorios=("capucha", "vieja"))
LYSANDRA = Personaje("lysandra", piel="#e2ae88", pelo=("melena", "#4a2a1a"), ojos="#4a2e1c",
                     superior="tunica", color="#e8d3a8", pantalon="#e8d3a8", zapatos=CUERO,
                     mandibula="fina", corpulencia=0.84, accesorios=("pestanas", "diadema"))
CALLIOPE = LYSANDRA.con(nombre="calliope", pelo=("melena", "#2a1a14"), color="#f0b58a",
                        pantalon="#f0b58a", corpulencia=0.78, accesorios=("pestanas", "lazo"))
BARBARO = Personaje("barbaro", piel="#8d6a55", pelo=("melena", "#3a2a22"), ojos="#3a2a22",
                    superior="desnudo", color="#8d6a55", pantalon="#3c2c22", zapatos="#241a14",
                    mandibula="cuadrada", corpulencia=1.32, barba="completa", accesorios=("guerrero",))


# ---------------------------------------------------------------- rasgos que la librería no trae

cara._PELOS["fuego"] = (0, -96, 8)
_accesorios_base = cara._accesorios
_barba_base = cara._barba
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo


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
    return ciclo("scale", ["1 1", "0.95 1.1", "1.04 0.93", "1 1"], periodo, desfase)


def _nodo_llama(cx, base, ancho, alto, color, semilla, o=0.0, periodo=0.7):
    """La llama como `Nodo`, para colgarla de una cabeza que se anima."""
    n = N("path", d=_llama_d(cx, 0, ancho, alto, 5, semilla), fill=color,
          stroke=TINTA if o else "none", stroke_width=o, stroke_linejoin="round")
    return N("g", [N("g", [n], extra=_baile(periodo, semilla * 0.17))], transform=f"translate(0 {f(base)})")


def _pelo_detras(p, psi):
    if p.pelo[0] != "fuego":
        return _pelo_detras_base(p, psi)
    return G(_nodo_llama(0, -20, 290, 210, "#e0461a", 3, 7, 0.8),
             _nodo_llama(0, -36, 210, 160, "#ff9a22", 4, 0, 0.6))


def _pelo_delante(p, psi, o):
    if p.pelo[0] != "fuego":
        return _pelo_delante_base(p, psi, o)
    s = math.sin(psi)
    return G(_nodo_llama(14 * s, -76, 190, 96, "#ff7a1f", 5, o * .8, 0.55),
             _nodo_llama(14 * s, -80, 120, 58, "#ffd23f", 6, 0, 0.45))


def _barba(p, psi, e):
    if p.barba != "fuego":
        return _barba_base(p, psi, e)
    return G()                       # va en los accesorios: la barba desborda la cara


def _pt(lado, psi, r_=92):
    return cara._proy(lado, psi, r_)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    extra = []
    if "marca_roja" in ac:
        x, k, vis = _pt(0.43, psi, 90)
        w = 13 * k
        arriba = (f"M {f(x - w - 16 * k)} -103 C {f(x - w)} -86 {f(x - w)} -66 {f(x - w)} -44 "
                  f"L {f(x + w)} -46 C {f(x + w)} -68 {f(x + w - 6 * k)} -90 {f(x + 6 * k)} -108 Z")
        abajo = f"M {f(x - w)} 17 L {f(x + w)} 17 C {f(x + w + 2)} 30 {f(x + w)} 40 {f(x + 3 * k)} 56 C {f(x - w * .4)} 40 {f(x - w)} 30 {f(x - w)} 17 Z"
        for d in (arriba, abajo):
            extra.append(N("path", d=d, fill=ROJO, opacity=0.94 * vis))
        # por detrás la franja sigue sobre la calva
        x, k, _ = _pt(0.43 - math.pi, psi, 90)
        extra.append(N("path", d=f"M {f(x - 14 * k)} -100 L {f(x + 14 * k)} -102 L {f(x + 11 * k)} 56 L {f(x - 11 * k)} 56 Z",
                       fill=ROJO, opacity=0.94 if math.cos(0.43 - math.pi + psi) > 0.17 else 0))
    if p.barba == "fuego":
        cx = 70 * s
        extra.append(G(N("g", [_nodo_llama(0, 0, 176, 118, "#e0461a", 8, o * .8, 0.65),
                               _nodo_llama(0, -4, 124, 82, "#ff9a22", 9, 0, 0.5),
                               _nodo_llama(0, -6, 70, 48, "#ffd23f", 10, 0, 0.4)],
                         transform=f"translate({f(cx)} 72) scale(1 -1)")))
        extra.append(N("path", d=f"M {f(cx - 38)} 52 Q {f(cx)} 38 {f(cx + 38)} 52", fill="none",
                       stroke="#ff9a22", stroke_width=11, stroke_linecap="round", opacity=1 if c > 0 else 0))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = _pt(lado * 0.43, psi, 85)
            xo = x + lado * 24 * k
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -20 l {f(lado * 15 * k)} -7 M {f(xo)} -12 l {f(lado * 15 * k)} -1",
                           fill="none", stroke=TINTA, stroke_width=o * .9, stroke_linecap="round", opacity=vis))
    if "vieja" in ac:
        for lado in (-1, 1):
            x, k, vis = _pt(lado * 0.43, psi, 85)
            extra.append(N("circle", cx=x, cy=-6, r=30, fill="#8ff4ff", opacity=0.34 * vis,
                           extra='<animate attributeName="r" dur="1.1s" repeatCount="indefinite" values="24;38;24"/>'))
            extra.append(N("ellipse", cx=x, cy=-6, rx=15 * k, ry=13, fill="#eaffff", opacity=0.9 * vis))
            extra.append(N("path", d=f"M {f(x - 17 * k)} 25 q {f(17 * k)} 9 {f(34 * k)} 0 M {f(x + lado * 26 * k)} 4 l {f(lado * 14 * k)} 8",
                           fill="none", stroke=oscuro(p.piel, 0.42), stroke_width=o * .6, opacity=vis))
    if "capucha" in ac:
        d = (f"M {f(-118 + 6 * s)} 120 C {f(-150)} -10 {f(-116)} -158 {f(8 * s)} -158 C {f(118)} -158 {f(150)} -10 {f(118 + 6 * s)} 120 "
             f"L {f(86 + 20 * s)} 96 C {f(116 + 20 * s)} -20 {f(84 + 30 * s)} -100 {f(34 * s)} -96 "
             f"C {f(-84 + 30 * s)} -100 {f(-116 + 20 * s)} -20 {f(-86 + 20 * s)} 96 Z")
        extra.append(N("path", d=d, fill="#2e1e44", stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"))
    if "casco" in ac:
        extra.append(N("path", d=f"M {f(-92 - 20 * s)} -118 C {f(-60)} -200 {f(80)} -200 {f(96 - 30 * s)} -104 L {f(70 - 20 * s)} -112 C {f(40)} -154 {f(-40)} -154 {f(-70 - 10 * s)} -112 Z",
                       fill=ROJO, stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        extra.append(N("path", d="M -112 -38 C -122 -172 122 -172 112 -38 L 92 -52 C 60 -74 24 -76 0 -62 C -24 -76 -60 -74 -92 -52 Z",
                       fill="#e0ac3c", stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(80 * s)} -62 V -30 M -90 -92 Q 0 -126 90 -92", fill="none",
                       stroke="#8a6420", stroke_width=o * 1.4, stroke_linecap="round"))
    if "diadema" in ac:
        extra.append(N("path", d=f"M -86 -68 Q {f(30 * s)} -100 86 -68", fill="none", stroke="#d9a63a",
                       stroke_width=o * 1.6, stroke_linecap="round"))
    if "lazo" in ac:
        x = -64 - 10 * s
        extra.append(N("path", d=f"M {f(x)} -82 l -34 -22 l 2 40 Z M {f(x)} -82 l 30 -30 l 6 38 Z",
                       fill="#e0586a", stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
    return G(_accesorios_base(p, psi, o), *extra)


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


def _falda(esq, color, o, largo=96, vuelo=1.0, tiras=True):
    a = esq.p.corpulencia
    hijos = [_poli(esq, [(-58 * a, 8, 24), (0, 12, 50), (58 * a, 8, 24), (82 * a * vuelo, -largo, 20),
                         (34 * a, -largo - 14, 46), (0, -largo + 2, 50), (-34 * a, -largo - 14, 46),
                         (-82 * a * vuelo, -largo, 20)], color, o * 1.2)]
    if tiras:
        for x in (-48, -24, 0, 24, 48):
            hijos.append(_curva(esq, [(x * a * .8, -8, 50), (x * a * 1.2 * vuelo, -largo + 6, 46)],
                                oscuro(color, 0.4), o * .8))
    return G(*hijos)


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    a = p.corpulencia
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
    hijos = [base]
    if "guerrero" in p.accesorios:
        linea = oscuro(p.piel, 0.34)
        hijos += [
            _curva(esq, [(-64 * a, 128, 42), (-36 * a, 108, 52), (-4, 122, 54)], linea, o * .9, opacity=frente),
            _curva(esq, [(4, 122, 54), (36 * a, 108, 52), (64 * a, 128, 42)], linea, o * .9, opacity=frente),
            _curva(esq, [(0, 112, 54), (0, 24, 46)], linea, o * .7, opacity=frente),
        ]
        for y in (84, 58, 34):
            hijos.append(_curva(esq, [(-24 * a, y, 47), (0, y - 4, 48), (24 * a, y, 47)], linea, o * .65,
                                opacity=frente))
        if "marca_roja" in p.accesorios and "coraza" not in p.accesorios:
            hijos.append(_curva(esq, [(44 * a, 184, 30), (40 * a, 140, 50), (16 * a, 90, 52), (20 * a, 30, 46)],
                                ROJO, 24 * a, opacity=frente))
        hijos.append(_falda(esq, "#6a2a20" if p.nombre != "barbaro" else "#4a3424", o))
        hijos.append(_curva(esq, [(-64 * a, 6, 30), (0, -2, 52), (64 * a, 6, 30)], TINTA, 30))
        hijos.append(_curva(esq, [(-64 * a, 6, 30), (0, -2, 52), (64 * a, 6, 30)], BRONCE, 21))
        x, y = _xy(esq, 0, -2, 56)
        hijos.append(N("circle", cx=x, cy=y, r=19, fill=ORO, stroke=TINTA, stroke_width=o, opacity=frente))
    if "coraza" in p.accesorios:
        hijos.append(_poli(esq, [(-52 * a, 180, 34), (0, 164, 52), (52 * a, 180, 34), (78 * a, 130, 36),
                                 (52 * a, 14, 42), (0, 2, 54), (-52 * a, 14, 42), (-78 * a, 130, 36)], BRONCE, o * 1.3))
        hijos.append(_curva(esq, [(-58 * a, 120, 48), (-30 * a, 100, 56), (-3, 118, 58)], "#7a4f1c", o * 1.2))
        hijos.append(_curva(esq, [(3, 118, 58), (30 * a, 100, 56), (58 * a, 120, 48)], "#7a4f1c", o * 1.2))
        hijos.append(_curva(esq, [(0, 98, 58), (0, 30, 54)], "#7a4f1c", o))
        hijos.append(_curva(esq, [(-56 * a, 166, 42), (-62 * a, 130, 46)], "#e8b866", o * 1.6))
    if p.superior == "armadura":
        hijos += [
            _poli(esq, [(-60 * a, 176, 34), (0, 160, 56), (60 * a, 176, 34), (72 * a, 116, 42), (0, 82, 58),
                        (-72 * a, 116, 42)], "#3a3746", o * 1.3),
            _curva(esq, [(-62 * a, 142, 50), (0, 118, 62), (62 * a, 142, 50)], FUEGO, o * 1.4),
            _curva(esq, [(0, 116, 62), (0, 20, 52)], FUEGO, o * 1.1),
            _falda(esq, "#201e28", o, 120, 1.05),
            _curva(esq, [(-64 * a, 6, 30), (0, -2, 54), (64 * a, 6, 30)], TINTA, 34),
            _curva(esq, [(-64 * a, 6, 30), (0, -2, 54), (64 * a, 6, 30)], "#6a5a4a", 22),
        ]
        x, y = _xy(esq, 0, 128, 62)
        hijos.append(N("circle", cx=x, cy=y, r=20, fill="#ffb21f", stroke=TINTA, stroke_width=o, opacity=frente,
                       extra='<animate attributeName="fill" dur="1s" repeatCount="indefinite" values="#ffb21f;#ff5a1f;#ffb21f"/>'))
    if p.superior == "tunica":
        oro = "oro" in p.accesorios
        tobillo = 268 if p.nombre != "calliope" else 250
        hijos.append(_falda(esq, p.color, o, tobillo, 0.92, False))
        for x in (-30, 6, 38):
            hijos.append(_curva(esq, [(x * a * .6, -20, 52), (x * a * 1.25, -tobillo + 30, 44)],
                                oscuro(p.color, 0.22), o * 1.1))
        filo = "#d9a63a" if oro else claro(p.color, 0.35) if p.nombre == "oraculo" else BRONCE
        hijos.append(_curva(esq, [(-80 * a, -tobillo + 8, 22), (0, -tobillo + 8, 52), (80 * a, -tobillo + 8, 22)], filo, o * 2.2))
        hijos.append(_curva(esq, [(-62 * a, 30, 34), (0, 24, 52), (62 * a, 30, 34)], filo, o * 2.6))
        hijos.append(_curva(esq, [(-40 * a, 190, 30), (0, 138, 54), (40 * a, 190, 30)], filo, o * 2.0))
        if oro:
            x, y = _xy(esq, -56 * a, 176, 34)
            hijos.append(N("circle", cx=x, cy=y, r=15, fill=ORO, stroke=TINTA, stroke_width=o))
    return G(*hijos)


# la hoja de la espada: empuñadura en el origen y filo hacia +x
_HOJA = [(14, -16), (70, -26), (128, -44), (176, -40), (208, -8), (168, -16), (150, 6), (96, 22), (14, 16)]


def _espada(mx, my, ang, k, o):
    ca, sa = math.cos(ang), math.sin(ang)

    def tr(x, y):
        return (mx + (x * ca - y * sa) * k, my + (x * sa + y * ca) * k)

    def poli(pts, color, borde=o):
        q = [tr(*p) for p in pts]
        return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=color,
                 stroke=TINTA, stroke_width=borde, stroke_linejoin="round")

    return G(poli([(-34, -8), (12, -8), (12, 8), (-34, 8)], CUERO),
             poli(_HOJA, "#c9ccd6", o * 1.2),
             poli([(22, 6), (96, 10), (144, -6), (96, 22), (22, 14)], "#8a8fa0", 0),
             poli([(30, -6), (86, -14), (140, -28), (90, -4), (30, 2)], "#ff8a2a", 0),
             poli([(6, -30), (20, -30), (20, 30), (6, 30)], BRONCE))


def _brazo(esq, n, o, luz):
    p, ac = esq.p, esq.p.accesorios
    base = _brazo_base(esq, n, o, luz)
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    lado = -1 if n == "a" else 1
    dx, dy = m[0] - c[0], m[1] - c[1]
    largo = math.hypot(dx, dy) or 1
    ux, uy = (dx / largo, dy / largo) if largo > 12 else (0.0, 1.0)
    antes, despues = [], []
    if esq.pose.objeto == "espadas":
        ang = math.atan2(uy, ux) - lado * 1.15
        antes.append(_espada(m[0] + ux * 24, m[1] + uy * 24, ang, 1.15 * m[2], o))
    if "cadenas" in ac or "coraza" in ac or "guerrero" in ac:
        a = (c[0] + dx * .42, c[1] + dy * .42)
        b = (c[0] + dx * .92, c[1] + dy * .92)
        ra, rb = 22 * anc * c[2], 19 * anc * m[2]
        despues.append(N("path", d=capsula(a, ra, b, rb), fill="#6e4a2a", stroke=TINTA, stroke_width=o))
        if "cadenas" in ac:
            d = ""
            for t in (0.46, 0.62, 0.78):
                q = (c[0] + dx * t, c[1] + dy * t)
                w = (24 - 4 * t) * anc * c[2]
                d += (f"M {f(q[0] - uy * w - ux * 8)} {f(q[1] + ux * w - uy * 8)} "
                      f"L {f(q[0] + uy * w + ux * 10)} {f(q[1] - ux * w + uy * 10)} ")
            despues.append(N("path", d=d, fill="none", stroke=TINTA, stroke_width=15, stroke_linecap="round"))
            despues.append(N("path", d=d, fill="none", stroke="#aeb4c4", stroke_width=8,
                             stroke_linecap="round", stroke_dasharray="11 7"))
    if n == "a" and "guerrero" in ac:
        q = (h[0] + (c[0] - h[0]) * .1, h[1] + (c[1] - h[1]) * .1)
        despues.append(N("path", d=capsula((q[0], q[1] - 6), 36 * anc, (q[0] + (c[0] - h[0]) * .3, q[1] + (c[1] - h[1]) * .3), 29 * anc),
                         fill=BRONCE, stroke=TINTA, stroke_width=o * 1.2))
        despues.append(N("circle", cx=q[0], cy=q[1] - 4, r=10 * anc, fill=ORO, stroke=TINTA, stroke_width=o * .7))
    if "hombreras_ares" in ac:
        x, y = h[0] + lado * 12, h[1] + 4
        pinchos = (f"M {f(x - 50)} {f(y - 10)} L {f(x + lado * 34 - 14)} {f(y - 86)} L {f(x + lado * 8)} {f(y - 42)} "
                   f"L {f(x + lado * 76)} {f(y - 40)} L {f(x + 50)} {f(y + 6)} Z")
        despues.append(N("path", d=pinchos, fill="#2b2835", stroke=TINTA, stroke_width=o * 1.3, stroke_linejoin="round"))
        despues.append(N("path", d=capsula((x - 14, y), 40, (x + 14, y + 8), 40), fill="#3a3746",
                         stroke=TINTA, stroke_width=o * 1.3))
        despues.append(N("path", d=f"M {f(x - 34)} {f(y + 8)} Q {f(x)} {f(y - 18)} {f(x + 34)} {f(y + 14)}",
                         fill="none", stroke=FUEGO, stroke_width=o * 1.3, stroke_linecap="round"))
    return G(*antes, base, *despues)


cara._accesorios = _accesorios
cara._barba = _barba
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


def se_va(svg, t, fundido=0.4, desde=1):
    return (f'<g opacity="{desde}"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" values="{desde};0"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.6, dur=0.3):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes, sombras, hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def silueta(svg, uid, color="#12081a", op=1.0):
    """Todo lo de dentro, en un solo color: sombras y recuerdos."""
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    m = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1700" height="2200" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def tenido(svg, uid, color, op=1.0):
    """Todo teñido de un color conservando el dibujo: apariciones y estatuas."""
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    m = " ".join(f"{v * .3:.3f} {v * .9:.3f} {v * .12:.3f} 0 {v * .08:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<filter id="{uid}tin" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1700" height="2200" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}tin)">{svg}</g></g>')


def llama(uid, x, y, s=1.0, semilla=1, brillo=True):
    out = atm.brillo(uid + f"f{semilla}", x, y - 60 * s, 170 * s, 190 * s, "#ff8a2a", 0.6) if brillo else ""
    capas = (("#d8401a", 150, 210, 0.8, 6), ("#ff8a22", 104, 150, 0.62, 0), ("#ffd23f", 56, 84, 0.47, 0))
    for i, (col, w, h, per, borde) in enumerate(capas):
        b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
        out += (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>{_baile(per, semilla * .13 + i * .2)}'
                f'<path d="{_llama_d(0, 0, w, h, 4, semilla + i)}" fill="{col}"{b}/></g></g>')
    return out


def chispas(semilla, n=40, y0=200, y1=1300):
    return atm.polvo(semilla, n, "#ffb35a", y0, y1, 0.95)


def cadena(puntos, paso=34, s=1.0):
    """Eslabones a lo largo de una poligonal."""
    out, resto, k = "", 0.0, 0
    for (x0, y0), (x1, y1) in zip(puntos, puntos[1:]):
        largo = math.hypot(x1 - x0, y1 - y0)
        ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
        d = resto
        while d < largo:
            x, y = x0 + (x1 - x0) * d / largo, y0 + (y1 - y0) * d / largo
            ry = 15 if k % 2 == 0 else 6
            forma = f'rx="{f(24 * s)}" ry="{f(ry * s)}" transform="translate({f(x)} {f(y)}) rotate({f(ang)})"'
            out += (f'<ellipse {forma} fill="none" stroke="{TINTA}" stroke-width="{f(16 * s)}"/>'
                    f'<ellipse {forma} fill="none" stroke="#b9bfce" stroke-width="{f(8 * s)}"/>')
            d += paso * s
            k += 1
        resto = d - largo
    return out


def espada_suelta(x, y, giro, s=1.0):
    nodo = _espada(0, 0, 0.0, 1.0, 6)
    return f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({f(s)})">{escribir([nodo])}</g>'


def tajo(x, y, rad, a0, a1, t, dur=0.35, color="#ffd27a", ancho=56):
    """Arco de espada que se dibuja en `t` y se apaga."""
    p0 = (x + rad * math.cos(math.radians(a0)), y + rad * math.sin(math.radians(a0)))
    p1 = (x + rad * math.cos(math.radians(a1)), y + rad * math.sin(math.radians(a1)))
    d = f"M {f(p0[0])} {f(p0[1])} A {rad} {rad} 0 0 {1 if a1 > a0 else 0} {f(p1[0])} {f(p1[1])}"
    largo = rad * abs(math.radians(a1 - a0))
    out = ""
    for col, g in ((FUEGO, ancho), (color, ancho * .55), ("#fffbe6", ancho * .18)):
        out += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(g)}" stroke-linecap="round" '
                f'stroke-dasharray="{f(largo)} {f(largo * 2)}" stroke-dashoffset="{f(largo + g)}">'
                f'<animate attributeName="stroke-dashoffset" begin="{f(t)}s" dur="{f(dur)}s" fill="freeze" '
                f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="{f(largo + g)};0"/>'
                f'<animate attributeName="opacity" begin="{f(t + dur)}s" dur="0.5s" fill="freeze" values="1;0.35"/></path>')
    return out


def capa(x, y, ancho, alto, color=ROJO, per=1.6):
    """Capa al viento desde los hombros (x, y)."""
    def d(v):
        return (f"M {x - ancho * .3} {y} L {x + ancho * .3} {y} C {x + ancho * .5 + v} {y + alto * .4} "
                f"{x + ancho * .75 + v * 2} {y + alto * .7} {x + ancho * .62 + v * 2} {y + alto} "
                f"Q {x + v} {y + alto - 70 - v} {x - ancho * .62 + v} {y + alto - 10} "
                f"C {x - ancho * .66} {y + alto * .6} {x - ancho * .46} {y + alto * .3} {x - ancho * .3} {y} Z")
    return (f'<path d="{d(0)}" fill="{color}" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round">'
            f'<animate attributeName="d" dur="{per}s" repeatCount="indefinite" values="{d(0)};{d(34)};{d(0)}"/></path>')


# ================================================================ escenarios

def cielo(uid, hz, paradas):
    # por debajo del degradado sigue el último color: nunca asoma el lienzo en blanco
    return (esc._grad(f"{uid}cielo", paradas)
            + r(esc.X0, hz + 60, esc.X1 - esc.X0, H, paradas[-1][1])
            + r(esc.X0, -200, esc.X1 - esc.X0, hz + 280, f"url(#{uid}cielo)"))


def montes(y, semilla, alto, color, borde=5):
    rnd = random.Random(semilla)
    d = f"M {esc.X0} {y} "
    x = esc.X0
    while x < esc.X1:
        w = rnd.randint(150, 260)
        d += f"L {x + w * .5} {y - rnd.uniform(.45, 1) * alto} L {x + w} {y - rnd.uniform(0, .3) * alto} "
        x += w
    return p_(d + f"L {x} {y + 40} L {esc.X0} {y + 40} Z", color, borde)


def columna(x, base, alto, ancho=90, color="#c9b497", rota=False):
    top = base - alto
    out = r(x - ancho * .7, base - 26, ancho * 1.4, 34, color, 6)
    if rota:
        out += p_(f"M {x - ancho / 2} {base - 26} V {top + 20} L {x - ancho * .2} {top + 56} L {x} {top} "
                  f"L {x + ancho * .24} {top + 44} L {x + ancho / 2} {top + 10} V {base - 26} Z", color, 6)
    else:
        out += r(x - ancho / 2, top, ancho, alto - 26, color, 6)
        out += r(x - ancho * .74, top - 34, ancho * 1.48, 38, color, 6, 6)
    for dx in (-.22, .08, .32):
        out += p_(f"M {x + ancho * dx} {top + 60} V {base - 40}", borde=ancho * .09, color=oscuro(color, 0.28))
    return out


def lanzas(semilla, y, n, color, alto=240, x0=-40, x1=1060):
    """Hueste en silueta: cascos con cresta, escudos y lanzas que se mecen."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / (n - 1) + rnd.uniform(-20, 20)
        yy = y + rnd.uniform(-24, 24)
        g = (p_(f"M {x + 46} {yy + 60} V {yy - alto}", borde=12, color=color)
             + p_(f"M {x + 34} {yy - alto} L {x + 46} {yy - alto - 56} L {x + 58} {yy - alto} Z", color)
             + f'<circle cx="{f(x)}" cy="{f(yy - 80)}" r="34" fill="{color}"/>'
             + p_(f"M {x - 40} {yy - 84} Q {x} {yy - 178} {x + 40} {yy - 92} Q {x} {yy - 130} {x - 40} {yy - 84} Z", color)
             + p_(f"M {x - 44} {yy + 120} Q {x - 40} {yy - 60} {x} {yy - 56} Q {x + 44} {yy - 56} {x + 46} {yy + 120} Z", color))
        out += f'<g>{ciclo("translate", ["0 0", "0 -12", "0 0"], rnd.uniform(.9, 1.5), rnd.uniform(0, 1))}{g}</g>'
    return out


def escudo(x, y, s=1.0, giro=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">'
            f'<circle r="80" fill="{BRONCE}" stroke="{TINTA}" stroke-width="9"/><circle r="58" fill="#8a2a22" stroke="{TINTA}" stroke-width="5"/>'
            + p_("M -26 34 L 0 -36 L 26 34", borde=16, color=ORO) + "</g>")


def campo_batalla(uid, hz=860, hora="ocaso"):
    cols = {"ocaso": [(0, "#4a1420"), (0.55, "#c24a22"), (1, "#f7b24a")],
            "negro": [(0, "#120608"), (0.6, "#5a1410"), (1, "#c2461e")]}[hora]
    fondo = (cielo(uid, hz, cols) + atm.brillo(uid + "sol", 700, hz - 250, 400, 360, "#ffd27a", 0.75)
             + f'<circle cx="700" cy="{hz - 250}" r="100" fill="#ffd98a"/>'
             + montes(hz, 4, 230, "#6a2622") + atm.humo(uid, 160, hz - 80, "#2a1210", 6, 600, 5, 2.2)
             + atm.humo(uid, 900, hz - 60, "#2a1210", 6, 640, 4.3, 2.0))
    medio = (p_(f"M {esc.X0} {hz} Q 300 {hz - 40} 560 {hz + 6} Q 830 {hz + 40} {esc.X1} {hz - 20} V {H + 160} H {esc.X0} Z", "#4a2018", 7)
             + p_(f"M {esc.X0} {hz + 260} Q 512 {hz + 200} {esc.X1} {hz + 280} V {H + 160} H {esc.X0} Z", "#2c130f", 6))
    rnd = random.Random(12)
    for i in range(9):
        x, y = rnd.uniform(0, W), rnd.uniform(hz + 60, hz + 190)
        medio += p_(f"M {x} {y} l {rnd.randint(-60, 60)} {-rnd.randint(120, 190)}", borde=11, color="#1c0c0a")
    frente = chispas(uid.__len__() + 3, 36)
    return esc.Capas(fondo, medio, frente)


def cabana(uid, x, base, s, semilla):
    out = (f'<g transform="translate({x} {base}) scale({s})">' + r(-130, -190, 260, 190, "#6a4636", 8)
           + p_("M -170 -180 L 0 -300 L 170 -180 Z", "#3a1c16", 8) + r(-38, -110, 76, 110, "#ff9a2a", 7, 30)
           + r(62, -140, 46, 46, "#ffd23f", 6) + "</g>")
    return out + llama(uid, x - 40 * s, base - 215 * s, s * 1.15, semilla) + llama(uid, x + 70 * s, base - 190 * s, s * .8, semilla + 3, False)


def aldea(uid, hz=840):
    fondo = (cielo(uid, hz, [(0, "#0d0a26"), (0.6, "#4a1a2a"), (1, "#c2461e")])
             + f'<circle cx="190" cy="330" r="56" fill="#f2e6c8"/>'
             + montes(hz - 40, 9, 190, "#2a1220")
             + atm.humo(uid, 330, hz - 260, "#1a0c14", 7, 560, 4.6, 2.4)
             + atm.humo(uid, 760, hz - 300, "#1a0c14", 7, 560, 5.2, 2.4))
    medio = (p_(f"M {esc.X0} {hz} Q 512 {hz - 30} {esc.X1} {hz} V {H + 160} H {esc.X0} Z", "#2c1620", 7)
             + cabana(uid, 170, hz + 30, 0.9, 11) + cabana(uid, 862, hz + 20, 0.82, 21))
    return esc.Capas(fondo, medio, chispas(31, 44))


def templo(uid, hz=840, puerta=True, frio=False):
    pared = "#1b1530" if frio else "#241424"
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, pared)
    if puerta:
        d = f"M 340 {hz + 130} V {hz - 330} Q 512 {hz - 540} 684 {hz - 330} V {hz + 130} Z"
        cid = f"{uid}puerta"
        fondo += (f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">'
                  + cielo(uid, hz, [(0, "#3a1020"), (0.55, "#c2461e"), (1, "#ffb04a")])
                  + llama(uid, 420, hz + 140, 1.5, 41) + llama(uid, 610, hz + 140, 1.2, 47) + "</g>"
                  + p_(d, "none", 20))
    for x in (250, 774):
        fondo += columna(x, hz + 130, 700, 74, "#5a4658")
    medio = (r(esc.X0, hz + 130, esc.X1 - esc.X0, H, "#3a2a3a", 8)
             + columna(80, hz + 190, 900, 120, "#76606a") + columna(944, hz + 190, 900, 120, "#76606a"))
    for x in (-420, -100, 230, 512, 794, 1124, 1444):
        medio += p_(f"M {512 + (x - 512) * .35} {hz + 134} L {x} {H + 100}", borde=4, color="#22161f")
    for x, k in ((178, 1), (846, 2)):
        medio += (p_(f"M {x - 26} {hz + 190} L {x - 12} {hz - 10} H {x + 12} L {x + 26} {hz + 190} Z", "#3a2a1c", 6)
                  + p_(f"M {x - 60} {hz - 30} H {x + 60} L {x + 34} {hz + 10} H {x - 34} Z", BRONCE, 7)
                  + llama(uid, x, hz - 34, 0.65, 50 + k))
    return esc.Capas(fondo, medio, "")


def frontis(x, y, s, color="#f6e3b4"):
    out = f'<g transform="translate({x} {y}) scale({s})">' + p_("M -210 -250 L 0 -350 L 210 -250 Z", color, 8)
    out += r(-200, -252, 400, 34, color, 7)
    for cx in (-170, -102, -34, 34, 102, 170):
        out += r(cx - 16, -218, 32, 190, color, 6)
    out += r(-220, -30, 440, 30, color, 7)
    return out + "</g>"


def nube(x, y, s, color, per=8, dx=40):
    d = "M -190 30 C -200 -30 -120 -50 -90 -24 C -80 -90 40 -100 60 -30 C 100 -70 190 -40 180 30 Z"
    return (f'<g transform="translate({x} {y}) scale({s})"><g>{ciclo("translate", ["0 0", f"{dx} 0", "0 0"], per)}'
            f'<path d="{d}" fill="{color}"/></g></g>')


def olimpo(uid, hz=860, ruina=False, templo_=True):
    cols = [(0, "#1c0c22"), (0.55, "#8a2a26"), (1, "#f0903a")] if ruina else [(0, "#5a6ab8"), (0.55, "#e8a86a"), (1, "#ffe6a8")]
    fondo = cielo(uid, hz, cols) + atm.brillo(uid + "o", 512, hz - 420, 560, 460, "#ffd27a", 0.75)
    nc = ("#5a2430", "#7a3032") if ruina else ("#ffe9c2", "#f7cf8e")
    for x, y, s in ((140, 300, 1.0), (850, 420, 1.2), (500, 190, .8)):
        fondo += nube(x, y, s, nc[1])
    medio = (p_(f"M 90 {hz + 300} L 300 {hz - 80} L 400 {hz - 60} L 512 {hz - 180} L 640 {hz - 70} L 740 {hz - 100} L 950 {hz + 300} Z",
                "#3a1c28" if ruina else "#9a7a78", 8)
             + ("" if ruina or not templo_ else frontis(512, hz - 170, 0.85)))
    for x, y, s in ((60, hz + 90, 1.3), (420, hz + 210, 1.5), (900, hz + 100, 1.4)):
        medio += nube(x, y, s, nc[0], 6)
    medio += r(esc.X0, hz + 250, esc.X1 - esc.X0, H, nc[0])
    return esc.Capas(fondo, medio, "")


def atenas(uid, hz=880):
    fondo = (cielo(uid, hz, [(0, "#22102a"), (0.55, "#8a2a22"), (1, "#f08a2a")])
             + atm.humo(uid, 200, hz - 100, "#1c0a10", 7, 620, 5, 2.4)
             + atm.humo(uid, 850, hz - 100, "#1c0a10", 7, 660, 4.4, 2.4) + montes(hz, 6, 170, "#4a1a22"))
    rnd = random.Random(61)
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#2c1418", 7)
    for i, x in enumerate(range(20, 1080, 118)):
        medio += columna(x, hz + 20 + rnd.randint(0, 24), rnd.randint(90, 230), 40, "#a8785a", i % 3 != 1)
    for i, x in enumerate((140, 420, 700, 930)):
        medio += llama(uid, x, hz + 30, 0.5 + 0.15 * (i % 2), 70 + i)
    return esc.Capas(fondo, medio, chispas(63, 30))


def ojos_fuego(x, y, s=1.0):
    out = ""
    for k in (-1, 1):
        out += (f'<g transform="translate({f(x + k * 62 * s)} {f(y)}) scale({f(s * -k)} {f(s)})">'
                f'<path d="M -44 -6 Q 0 -30 46 -20 Q 16 16 -44 -6 Z" fill="#ffb21f" stroke="#ff5a1f" stroke-width="7">'
                f'<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;0.65;1"/></path></g>')
    return out


def familia(uid, x, y, s, expr="miedo", color=None, op=1.0, sep=None):
    """Madre abrazando a la niña. Con `color`, en silueta."""
    madre = POSES["de_pie"].con(brazo_b=((20, 30), (-30, 70)), mano_b="abierta", cabeza_ladeo=9, torso=4)
    nina = POSES["de_pie"].con(brazo_a=((10, 20), (-60, 50)), cabeza_ladeo=-8, cabeza_giro=-10)
    sep = sep or (1.8 if color else 1.0)              # en silueta, separadas para que se lean dos
    g = (figura(LYSANDRA, madre, x - 60 * s * sep, y, s, uid + "ly", 14, expr, -1)
         + figura(CALLIOPE, nina, x + 62 * s * sep, y + 4, s * 0.64, uid + "ca", -10, expr, -1))
    return silueta(g, uid, color, op) if color else g


# ================================================================ planos

def S001():
    """Gancho: el rostro de Kratos se abre en horror; detrás, el recuerdo de ellas entre fuego."""
    uid, dur = "S001", DUR["S001"]
    fondo = (cielo(uid, 1000, [(0, "#12060a"), (0.6, "#6a1a12"), (1, "#e8661f")])
             + atm.brillo(uid + "a", 245, 700, 400, 520, "#fff0c0", 1.0))
    recuerdo = anim("translate", [0, 1.2], ["-60 30", "0 0"], dur,
                    familia(uid, 275, 940, 0.74, color="#1c060c", sep=1.5), "0.2 0.6 0.4 1")
    medio = recuerdo + llama(uid, 60, 1300, 1.7, 2) + llama(uid, 970, 1320, 2.0, 5)
    base = POSES["de_pie"].con(cabeza_baja=10)
    kr = Actor(KRATOS, base, Vista(giro=-12), "furia", (-0.2, 0), borde="#ff8a2a", luz=1, parpadeos=(), claves=[
        (0.15, {}), (0.6, {"expresion": "sorpresa", "mirada": (-0.7, 0.2), "pose": base.con(cabeza_baja=0, cabeza_giro=-6)}),
        (1.5, {"expresion": "miedo"}),
        (2.6, {"expresion": "dolor", "mirada": (0, 0.4), "pose": base.con(cabeza_baja=14, cabeza_ladeo=5)})])
    enc = encuadrar("primer", kr.esqueleto(), x=665, ajuste=0.74, dy=380)
    zoom = (f'{transforma("translate", [0, 0.5], ["-37 -55", "0 0"], dur, LLEGA)}')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(kr, enc)], mover=zoom,
                 atmosfera=chispas(1, 46) + destello(0.05, "#ffd070", 0.55, 0.4),
                 rotulos=[rotulo("KRATOS", 320, 104, t=0.2, caja=ROJO)],
                 vineta=0.66, foco=(580, 760), t_foto=1.9)


def S002():
    """Contrapicado: el general, capa al viento, con su hueste espartana detrás."""
    uid, dur = "S002", DUR["S002"]
    escena = campo_batalla(uid, 980)
    hueste = lanzas(2, 1020, 9, "#2a0f10", 300) + lanzas(5, 1150, 6, "#1a0a0c", 250)
    base = POSES["decidido"]
    alza = base.con(brazo_b=((66, 20), (168, 20)), mano_b="puno", objeto="espadas", mano_a="puno", cabeza_baja=2)
    kr = Actor(GENERAL, base.con(objeto="espadas"), Vista(giro=14, picado=-14), "determinacion", borde="#ffc46a", luz=1,
               claves=[(0.25, {}), (0.8, {"pose": alza, "expresion": "furia"})])
    enc = encuadrar("contrapicado", kr.esqueleto(), x=500, ajuste=0.8, dy=200)
    q = enc.punto(rig.Esqueleto(GENERAL, base, kr.vista).marca("pecho"))
    manto = capa(q[0], q[1] - 130, 440, 900)
    sube = transforma("translate", [0, 0.6], ["0 60", "0 0"], dur, LLEGA)
    return Plano(uid, dur, escena, detras=hueste, actores=[(anim("translate", [0, 0.6], ["0 60", "0 0"], dur, manto), None),
                                                           (kr, enc, sube)],
                 atmosfera=destello(0.8, "#ffd070", 0.3), vineta=0.55, foco=(500, 700), t_foto=1.7)


def S003():
    """General: invicto, en pie sobre los escudos vencidos mientras la hueste lo aclama."""
    uid, dur = "S003", DUR["S003"]
    hz = 800
    escena = campo_batalla(uid, hz)
    hueste = (lanzas(8, 900, 5, "#2a0f10", 260, 0, 240) + lanzas(9, 900, 5, "#2a0f10", 260, 780, 1020))
    loma = p_("M 130 1330 Q 280 1060 512 1050 Q 760 1060 900 1330 Z", "#3a1812", 8)
    for x, y, g, s in ((300, 1150, -24, .9), (700, 1160, 20, .95), (420, 1240, 8, 1.0), (640, 1262, -12, .85), (200, 1280, 30, .9), (830, 1270, -34, .9)):
        loma += escudo(x, y, s, g)
    base = POSES["decidido"].con(objeto="espadas", pierna_b=((24, 0), (6, 0)))
    triunfo = base.con(brazo_a=((100, 14), (156, 10)), brazo_b=((100, 14), (156, 10)), mano_a="puno", mano_b="puno",
                       cabeza_baja=-6)
    kr = Actor(GENERAL, base, Vista(giro=0), "determinacion", borde="#ffc46a", luz=1,
               claves=[(0.2, {}), (0.75, {"pose": triunfo, "expresion": "furia"}), (1.9, {"pose": triunfo.con(cabeza_ladeo=6)})])
    q = rig.Esqueleto(GENERAL, base, kr.vista).marca("pecho")
    enc = Encuadre(512, 1090, 0.82)
    manto = capa(enc.punto(q)[0], enc.punto(q)[1] - 70, 260, 440)
    return Plano(uid, dur, escena, detras=hueste + loma + manto, actores=[(kr, enc)],
                 atmosfera=destello(0.75, "#fff1c0", 0.35), vineta=0.5, foco=(512, 700), t_foto=1.6)


def S004():
    """Picado: derribado boca arriba en el barro; un bárbaro gigante alza el hacha sobre él."""
    uid, dur = "S004", DUR["S004"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#4a2418") + atm.brillo(uid + "a", 512, 960, 620, 560, "#e0662a", 0.6))
    rnd = random.Random(4)
    for _ in range(80):
        x, y = rnd.uniform(-60, 1080), rnd.uniform(200, 1500)
        fondo += f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{rnd.randint(10, 60)}" ry="{rnd.randint(4, 16)}" fill="#2c130f" opacity="0.7"/>'
    medio = escudo(880, 1180, 1.0, 28) + espada_suelta(520, 1235, -12, 1.2) + escudo(150, 640, .8, -30)
    medio += p_("M 90 800 l 200 -100", borde=16, color="#1c0c0a") + p_("M 290 700 l 46 -18 l -30 42 Z", "#8a8fa0", 6)
    # el enemigo: de pie al fondo, con el hacha en alto y las dos manos en el mango
    alza = POSES["decidido"].con(brazo_a=((60, 30), (170, 30)), brazo_b=((100, 20), (176, 16)), mano_a="puno",
                                 mano_b="puno", cabeza_baja=14, pierna_a=((18, 0), (8, 0)), pierna_b=((18, 0), (8, 0)))
    baja = alza.con(brazo_a=((40, 50), (130, 60)), brazo_b=((80, 40), (140, 40)), torso=12)
    bar = Actor(BARBARO, alza, Vista(giro=-24, picado=-8), "furia", (-0.5, 0.6), borde="#ffb060", luz=1,
                claves=[(1.2, {}), (1.9, {"pose": baja})])
    e_b = Encuadre(690, 1085, 0.84)
    m0 = e_b.punto(rig.Esqueleto(BARBARO, alza, bar.vista).marca("mano_b"))
    m1 = e_b.punto(rig.Esqueleto(BARBARO, baja, bar.vista).marca("mano_b"))
    hoja = (p_("M 0 70 L 0 -150", borde=36) + p_("M 0 70 L 0 -150", borde=22, color="#6a4020")
            + p_("M -6 -130 C -60 -150 -130 -200 -160 -170 C -130 -110 -130 -60 -160 0 C -120 20 -60 -40 -6 -52 Z", "#c9ced9", 9)
            + p_("M -146 -156 C -122 -110 -122 -58 -146 -14", borde=10, color="#ffffff"))
    hacha = anim("translate", [0, 1.2, 1.9], [f"{f(m0[0])} {f(m0[1])}"] * 2 + [f"{f(m1[0] - 110)} {f(m1[1] + 30)}"], dur,
                 anim("rotate", [0, 1.2, 1.9], ["10", "14", "-72"], dur, hoja, SUAVE), SUAVE)
    # Kratos tumbado: la figura entera girada, la cabeza abajo a la izquierda
    base = POSES["de_pie"].con(brazo_a=((100, 10), (130, 20)), brazo_b=((40, 70), (130, 50)), mano_a="abierta",
                               mano_b="abierta", pierna_a=((14, 26), (6, -30)), pierna_b=((12, 0), (6, 0)))
    kr = Actor(MORTAL, base, Vista(giro=10), "dolor", (0.4, -0.6), borde="#ffb060", luz=1, claves=[
        (0.2, {}), (0.8, {"expresion": "miedo"}), (1.8, {"pose": base.con(brazo_b=((60, 80), (170, 40)), cabeza_baja=-8)})])
    caido = (f'<g transform="translate(720 1110) rotate(-72)">{_actor_suelto(uid + "k", kr, Encuadre(0, 0, 0.82), dur)}</g>')
    caido = anim("translate", [0, 0.45], ["30 -60", "0 0"], dur, caido, ARRANCA)
    sombra = '<ellipse cx="430" cy="1070" rx="420" ry="130" fill="#0a0406" opacity="0.45"/>'
    enemigo = f'<g>{_actor_suelto(uid + "b", bar, e_b, dur)}</g>{hacha}'
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(enemigo, None), (sombra, None), (caido, None)],
                 atmosfera=destello(1.85, "#ff3020", 0.4, 0.5) + atm.polvo(44, 26, "#c9a07a", 500, 1300, 0.6),
                 vineta=0.66, foco=(470, 850), t_foto=1.0)


def S005():
    """Contrapicado enorme: Ares surge en el cielo y Kratos, de rodillas, le tiende los brazos."""
    uid, dur = "S005", DUR["S005"]
    hz = 1010
    escena = campo_batalla(uid, hz, "negro")
    giro_nubes = "".join(nube(x, y, s, c, 5, 60) for x, y, s, c in
                         ((120, 300, 1.7, "#3a0e12"), (900, 330, 1.9, "#3a0e12"), (170, 720, 1.5, "#6a1c14"),
                          (860, 760, 1.6, "#6a1c14"), (512, 190, 1.8, "#22080c")))
    base = POSES["de_pie"].con(brazo_b=((34, 40), (30, 66)), mano_b="abierta", cabeza_baja=14, mano_a="puno", cabeza_ladeo=-6)
    ares = Actor(ARES, base, Vista(giro=-6, picado=-12), "desprecio", (0, 0.7), borde="#ff8a2a", luz=1,
                 claves=[(1.2, {}), (1.8, {"expresion": "furia", "pose": base.con(cabeza_baja=18)}),
                         (2.6, {"expresion": "desprecio"})])
    e_a = Encuadre(590, 1560, 1.42)
    dios = anim("translate", [0, 1.0], ["0 190", "0 0"], dur,
                aparece(_actor_suelto(uid, ares, e_a, dur), 0.0, 0.7), "0.2 0.7 0.3 1")
    roca = p_("M 40 1700 L 110 1290 Q 290 1200 500 1260 L 620 1380 L 700 1700 Z", "#1c0a0c", 9)
    ruega = POSES["de_rodillas"].con(brazo_a=((86, 30), (158, 26)), brazo_b=((86, 30), (158, 26)), mano_a="abierta",
                                     mano_b="abierta", cabeza_baja=-22, torso=-8)
    kr = Actor(MORTAL, POSES["de_rodillas"].con(torso=18, cabeza_baja=14), Vista(giro=145), "dolor",
               borde="#ff8a2a", luz=1, penumbra=0.12, claves=[(0.3, {}), (1.0, {"pose": ruega})])
    return Plano(uid, dur, escena, detras=giro_nubes + dios + roca, actores=[(kr, Encuadre(270, 1340, 0.95))],
                 atmosfera=destello(0.1, "#ff5a1f", 0.55, 0.5) + chispas(5, 40),
                 rotulos=[rotulo("ARES", 300, 104, t=1.3, caja=FUEGO)],
                 vineta=0.55, foco=(512, 700), t_foto=2.3)


def _antebrazo(x0, y0, x1, y1, piel):
    """Antebrazo y puño en primerísimo plano, de (x0, y0) a la muñeca (x1, y1)."""
    ang = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(ang), math.sin(ang)
    d = capsula((x0, y0), 150, (x1, y1), 78)
    out = (f'<path d="{d}" fill="{piel}" stroke="{TINTA}" stroke-width="18"/><path d="{d}" fill="{piel}"/>'
           + p_(f"M {x0 + 60} {y0} Q {(x0 + x1) / 2 + 56} {(y0 + y1) / 2 + 30} {x1 + 34} {y1 + 6}", borde=20, color=oscuro(piel, 0.26)))
    puno = capsula((x1 + ux * 56, y1 + uy * 56), 98, (x1 + ux * 116, y1 + uy * 116), 92)
    return out + f'<path d="{puno}" fill="{piel}" stroke="{TINTA}" stroke-width="16"/>'


def _dedos(x, y, lado, piel):
    """Los cuatro dedos cerrados sobre la empuñadura y el pulgar."""
    out = ""
    for i in range(4):
        d = capsula((x - lado * 76, y - 54 + i * 40), 24, (x + lado * 40, y - 46 + i * 40), 22)
        out += f'<path d="{d}" fill="{piel}" stroke="{TINTA}" stroke-width="10"/>'
    d = capsula((x + lado * 80, y - 10), 30, (x + lado * 14, y - 66), 25)
    return out + f'<path d="{d}" fill="{piel}" stroke="{TINTA}" stroke-width="10"/>'


def S006():
    """Detalle: las cadenas al rojo se enroscan en sus antebrazos; arriba, la mirada de Ares."""
    uid, dur = "S006", DUR["S006"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#1c080a")
             + atm.brillo(uid + "a", 512, 850, 640, 700, "#c2461e", 0.8)
             + atm.brillo(uid + "b", 512, 300, 360, 220, "#ff8a2a", 0.7, parpadeo=1.6))
    fondo += aparece(ojos_fuego(512, 320, 1.5), 0.15, 0.5)
    out = ""
    for k, (x0, y0, x1, y1, t) in enumerate(((40, 1560, 300, 960, 0.5), (984, 1560, 724, 960, 1.0))):
        lado = -1 if k == 0 else 1
        brazo = _antebrazo(x0, y0, x1, y1, MORENO.piel)
        L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        nx, ny = -uy, ux
        mx, my = x1 + ux * 90, y1 + uy * 90                      # centro del puño
        vueltas = ""
        for i, s in enumerate((0.36, 0.55, 0.74, 0.93)):
            c = (x0 + (x1 - x0) * s, y0 + (y1 - y0) * s)
            w = 150 - 72 * s + 8
            pts = [(c[0] - nx * w - ux * 62, c[1] - ny * w - uy * 62), (c[0] - ux * 6, c[1] - uy * 6),
                   (c[0] + nx * w + ux * 62, c[1] + ny * w + uy * 62)]
            vueltas += aparece(cadena(pts, 33, 1.3), t + i * 0.25, 0.12)
        espada = (espada_suelta(mx - lado * 4, my - 70, -90 + lado * 20, 1.9))
        espada = anim("translate", [0, t, t + 0.45], [f"{lado * 520} -620", f"{lado * 520} -620", "0 0"], dur, espada)
        ascua = aparece(atm.brillo(uid + f"m{k}", mx, my, 210, 210, "#ffb21f", 0.55, parpadeo=1.2), t, 0.3)
        out += ascua + brazo + espada + _dedos(mx, my, lado, MORENO.piel) + vueltas
    tiembla = ciclo("translate", ["0 0", "5 -4", "-4 3", "0 0"], 0.3)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=anim("translate", [0, 0.6], ["0 260", "0 0"], dur, out),
                 mover=tiembla, atmosfera=chispas(6, 60, 500, 1300) + destello(0.5, "#ffb060", 0.45) + destello(1.0, "#ffb060", 0.45),
                 vineta=0.62, foco=(512, 850), t_foto=3.0)


def S007():
    """Medio: con las espadas encadenadas, arrasa; la sombra de Ares lo aprueba desde el cielo."""
    uid, dur = "S007", DUR["S007"]
    escena = campo_batalla(uid, 900, "negro")
    dios = aparece(tenido(figura(ARES, POSES["brazos_cruzados"], 770, 1400, 1.45, uid + "ar", -10, "desprecio"),
                          uid + "ar", "#ff5a2a", 0.55), 0.3, 0.8)
    huyen = "".join(anim("translate", [0, dur], ["0 0", f"{k * 90} 0"], dur,
                         silueta(figura(BARBARO, POSES["correr"], x, 1120, 0.36, uid + f"h{i}", k * 80, "miedo"),
                                 uid + f"h{i}", "#150608"), "0.3 0.2 0.7 0.8")
                    for i, (x, k) in enumerate(((120, -1), (880, 1), (980, 1))))
    base = POSES["decidido"].con(objeto="espadas")
    carga = base.con(brazo_a=((96, -20), (150, 0)), brazo_b=((30, 30), (60, 70)), torso=6)
    golpe = base.con(brazo_a=((40, 40), (-20, 80)), brazo_b=((92, 10), (100, 20)), torso=14, cabeza_baja=10)
    kr = Actor(MORENO, base, Vista(giro=8), "determinacion", borde="#ff8a2a", luz=1, claves=[
        (0.15, {}), (0.6, {"pose": carga, "expresion": "furia"}), (0.95, {"pose": golpe}), (1.9, {"pose": golpe}),
        (2.4, {"pose": golpe.con(cabeza_baja=4, torso=8), "expresion": "determinacion"})])
    enc = encuadrar("medio", rig.Esqueleto(MORENO, base, kr.vista), x=420, ajuste=0.76, dy=300)
    mano = enc.punto(rig.Esqueleto(MORENO, golpe, kr.vista).marca("mano_b"))
    cadenas = aparece(cadena([(mano[0], mano[1]), (mano[0] + 90, mano[1] + 110), (mano[0] + 40, mano[1] + 240)], 34, .8), 1.0)
    cortes = tajo(430, 940, 400, 200, 320, 0.7) + tajo(440, 930, 330, -20, 120, 1.05)
    return Plano(uid, dur, escena, detras=dios + huyen, actores=[(kr, enc)], delante=cortes + cadenas,
                 atmosfera=destello(0.95, "#ffb060", 0.4) + chispas(7, 40), vineta=0.6, foco=(500, 760), t_foto=2.1)


def S008():
    """Primer plano de Ares: señala abajo, hacia las luces de una aldea dormida."""
    uid, dur = "S008", DUR["S008"]
    rnd = random.Random(8)
    fondo = cielo(uid, 1100, [(0, "#05041a"), (0.6, "#241446"), (1, "#4a1a3a")])
    for _ in range(60):
        fondo += f'<circle cx="{rnd.randint(0, 1024)}" cy="{rnd.randint(0, 800)}" r="{rnd.uniform(1, 3):.1f}" fill="#fff6dc"/>'
    fondo += f'<circle cx="190" cy="370" r="70" fill="#f2e6c8"/>' + montes(1010, 3, 210, "#180c26")
    medio = p_("M -140 1010 Q 300 960 560 1040 Q 800 1090 1180 1000 V 1700 H -140 Z", "#0f0820", 7)
    for x, y in ((150, 1085), (230, 1130), (330, 1090), (120, 1170), (270, 1190), (390, 1150)):
        medio += (p_(f"M {x - 36} {y} V {y - 34} L {x} {y - 66} L {x + 36} {y - 34} V {y} Z", "#2a1630", 5)
                  + f'<rect x="{x - 9}" y="{y - 27}" width="18" height="24" fill="#ffd77a"><animate attributeName="opacity" '
                    f'dur="{rnd.uniform(1.4, 2.6):.1f}s" repeatCount="indefinite" values="1;0.55;1"/></rect>')
    base = POSES["de_pie"].con(cabeza_baja=8, mano_b="senala")
    senala = base.con(brazo_b=((66, 20), (-36, 64)), mano_b="senala", cabeza_ladeo=-9, cabeza_baja=14)
    ares = Actor(ARES, base, Vista(giro=-14), "desprecio", (-0.4, 0.5), borde="#ff8a2a", luz=1, claves=[
        (0.2, {}), (0.8, {"pose": senala, "expresion": "furia"}), (1.9, {"pose": senala.con(cabeza_baja=18)})])
    enc = encuadrar("medio", rig.Esqueleto(ARES, senala, ares.vista), x=630, ajuste=0.86, dy=110)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(ares, enc, transforma("translate", [0, 0.6], ["140 30", "0 0"], dur, LLEGA))],
                 atmosfera=chispas(8, 34, 200, 900), vineta=0.62, foco=(600, 650), t_foto=1.9)


def S009():
    """General: en la aldea que arde, Kratos irrumpe en el templo dando tajos con los ojos cerrados."""
    uid, dur = "S009", DUR["S009"]
    escena = templo(uid, 860)
    base = POSES["correr"].con(objeto="espadas", mano_a="puno", mano_b="puno")
    a = base.con(brazo_a=((110, 0), (160, 10)), brazo_b=((40, 30), (0, 80)), torso=10)
    b = base.con(brazo_a=((40, 40), (-10, 90)), brazo_b=((104, 0), (120, 10)), torso=22, ladeo=6)
    ciego = replace(cara.EXPRESIONES["furia"], parpado=1, parpado_inf=0.6)
    kr = Actor(MORENO, a, Vista(giro=12), ciego, borde="#ff8a2a", luz=1, respira=False, parpadeos=(), claves=[
        (0.4, {"pose": b}), (0.85, {"pose": a}), (1.3, {"pose": b}), (1.75, {"pose": a}), (2.2, {"pose": b}),
        (2.7, {"pose": a}), (3.2, {"pose": b}), (3.7, {"pose": a})])
    enc = Encuadre(512, 1180, 0.93)
    avanza = transforma("translate", [0, 0.6], ["0 -90", "0 0"], dur, LLEGA)
    cortes = (tajo(512, 780, 370, 180, 320, 0.15) + tajo(512, 800, 390, 20, -130, 0.85)
              + tajo(512, 850, 330, 150, 290, 1.5) + tajo(512, 800, 400, 0, -150, 2.2) + tajo(512, 790, 360, 190, 330, 2.9))
    cascotes = atm.polvo(9, 40, "#d9b99a", 700, 1300, 0.8)
    return Plano(uid, dur, escena, actores=[(kr, enc, avanza)], delante=cortes,
                 atmosfera=cascotes + destello(0.3, "#ffb060", 0.3) + destello(1.65, "#ffb060", 0.3) + destello(3.0, "#ffb060", 0.3),
                 vineta=0.7, foco=(512, 760), t_foto=2.45)


def filo_recto(x0, y0, x1, y1, t, dur=0.16):
    """Destello de una hoja que cruza el cuadro."""
    largo = math.hypot(x1 - x0, y1 - y0)
    out = ""
    for col, g in ((FUEGO, 38), ("#ffffff", 14)):
        out += (f'<path d="M {x0} {y0} L {x1} {y1}" stroke="{col}" stroke-width="{g}" stroke-linecap="round" '
                f'stroke-dasharray="{f(largo)} {f(largo * 2)}" stroke-dashoffset="{f(largo + 40)}">'
                f'<animate attributeName="stroke-dashoffset" begin="{f(t)}s" dur="{f(dur)}s" fill="freeze" '
                f'values="{f(largo + 40)};0"/></path>')
    return out


def S010():
    """Medio: ellas, abrazadas en la luz; detrás, Ares las ha puesto ahí. Y el destello de las espadas."""
    uid, dur = "S010", DUR["S010"]
    escena = templo(uid, 860, puerta=False, frio=True)
    ares = tenido(figura(ARES, POSES["de_pie"].con(cabeza_baja=16), 512, 1760, 2.0, uid + "ar", 0, "feliz"), uid + "ar", "#e8361f", 0.8)
    dios = aparece(ares, 1.3, 0.7)
    luz = p_("M 420 -100 L 604 -100 L 800 1250 L 224 1250 Z", "#ffe9b8", op=0.2) + atm.brillo(uid + "l", 512, 1150, 330, 110, "#ffe9b8", 0.7)
    ellas = anim("translate", [0, 0.6], ["0 40", "0 0"], dur, familia(uid, 520, 1215, 0.72, "miedo"))
    manos = ""
    for k in (-1, 1):
        g = (p_(f"M {k * 340} -40 C {k * 250} 40 {k * 120} 30 {k * 40} 10", borde=110, color="#2a060a")
             + "".join(p_(f"M {k * 60} {y} q {-k * 70} 6 {-k * 96} {54 + y * .2}", borde=34, color="#2a060a") for y in (-20, 16, 50)))
        manos += f'<g transform="translate({512 + k * 250} 900)">{g}</g>'
    manos = aparece(anim("translate", [0, 1.5, 2.3], ["0 -130", "0 -130", "0 0"], dur, manos), 1.5, 0.4)
    filo = filo_recto(130, 560, 900, 1130, dur - 0.95) + filo_recto(900, 560, 130, 1130, dur - 0.75)
    return Plano(uid, dur, escena, detras=dios + luz + manos, actores=[(ellas, None)], delante=filo,
                 atmosfera=atm.polvo(10, 30, "#fff1c4", 400, 1200, 0.6) + destello(dur - 0.6, "#ffffff", 0.9, 0.55),
                 vineta=0.66, foco=(512, 820), t_foto=2.6)


def flauta(x, y, giro, s=1.0):
    out = f'<g transform="translate({x} {y}) rotate({giro}) scale({s})">' + r(-110, -17, 220, 34, "#d9a56a", 7, 16)
    for i in range(5):
        out += f'<circle cx="{-50 + i * 30}" cy="0" r="7" fill="{TINTA}"/>'
    return out + r(-86, -17, 16, 34, ROJO, 5) + "</g>"


def S011():
    """Picado: de rodillas al reconocerlas, las espadas en el suelo y la flauta de su hija."""
    uid, dur = "S011", DUR["S011"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#1b1430")
    for x in range(-300, 1400, 170):
        fondo += p_(f"M {512 + (x - 512) * .45} -100 L {x} 1600", borde=5, color="#2e2444")
    for y in (330, 500, 720, 990, 1320):
        fondo += p_(f"M -140 {y} H 1180", borde=5, color="#2e2444")
    fondo += atm.brillo(uid + "a", 700, 1050, 360, 250, "#ffe9b8", 0.75) + atm.brillo(uid + "b", 420, 800, 520, 560, "#6a5ab8", 0.45)
    medio = (espada_suelta(150, 1150, -24, 1.4) + cadena([(150, 1150), (230, 1010), (330, 960)], 34, .9)
             + espada_suelta(790, 990, 28, 1.15) + columna(40, 640, 480, 110, "#5a4a68", True) + columna(1000, 700, 520, 110, "#5a4a68", True))
    recuerdo = aparece(se_va(anim("translate", [0, dur], ["0 0", "0 -90"], dur,
                                  familia(uid, 735, 660, 0.55, "tristeza", "#ffe9b8", 0.75), "0.3 0.2 0.7 0.8"), 2.4, 1.3), 0.0, 0.5)
    base = POSES["de_rodillas"].con(brazo_a=((20, 40), (-10, 96)), brazo_b=((20, 40), (-10, 96)), mano_a="abierta",
                                    mano_b="abierta", torso=10)
    quiebra = base.con(brazo_a=((70, 40), (200, 30)), brazo_b=((70, 40), (200, 30)), torso=18, cabeza_baja=18)
    kr = Actor(MORENO, base.con(cabeza_baja=14), Vista(giro=-8, picado=26), "sorpresa", (0, 0.8), borde="#ffe9b8", luz=1,
               parpadeos=(), claves=[(0.5, {}), (1.1, {"expresion": "tristeza"}), (1.5, {}),
                                     (2.2, {"pose": quiebra, "expresion": "dolor"})])
    enc = Encuadre(430, 1250, 1.3)
    cae = transforma("translate", [0, 0.45], ["0 -70", "0 0"], dur, "0.5 0 0.8 1")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=recuerdo, actores=[(kr, enc, cae)],
                 delante=flauta(760, 1150, -16, 1.25),
                 atmosfera=atm.polvo(11, 36, "#cfc4e8", 300, 1300, 0.7), vineta=0.72, foco=(470, 850), t_foto=2.8)


def S012():
    """Sobre el hombro: la oráculo lo señala y lo maldice; él, de espaldas, retrocede."""
    uid, dur = "S012", DUR["S012"]
    escena = esc.desenfocar(aldea(uid, 900), uid, 4)
    aura = atm.brillo(uid + "a", 640, 720, 380, 520, "#4ae0d0", 0.55, parpadeo=1.3)
    base = POSES["de_pie"].con(cabeza_baja=12, torso=8, mano_b="senala", mano_a="abierta")
    senala = base.con(brazo_b=((14, 76), (-20, 80)), brazo_a=((76, 10), (130, 20)), torso=12)
    orc = Actor(ORACULO, base, Vista(giro=-22), "desprecio", (-0.6, 0), borde="#8ff4ff", luz=1, parpadeos=(), claves=[
        (0.1, {}), (0.6, {"pose": senala, "expresion": "furia"}), (1.7, {"pose": senala.con(cabeza_ladeo=-10, cabeza_baja=18)})])
    enc = encuadrar("medio", rig.Esqueleto(ORACULO, senala, orc.vista), x=640, ajuste=0.84, dy=230)
    kr = Actor(MORENO, POSES["de_pie"], Vista(giro=166), "neutral", borde="#ff8a2a", luz=1, penumbra=0.3,
               claves=[(0.6, {}), (1.2, {"pose": POSES["de_pie"].con(torso=-9, cabeza_giro=-10, cabeza_ladeo=-7)})])
    return Plano(uid, dur, escena, detras=aura, actores=[(orc, enc, transforma("translate", [0, 0.5], ["110 0", "0 0"], dur, LLEGA)),
                                                         (kr, Encuadre(255, 1900, 1.4))],
                 atmosfera=atm.niebla(uid, 12, 1200, "#4ae0d0", 0.3, 5) + destello(0.6, "#8ff4ff", 0.35),
                 vineta=0.66, foco=(600, 700), t_foto=2.0)


def remolino(semilla, cx, cy, n, dur, t0=0.0, t1=2.4):
    """Motas de ceniza que llegan en espiral y se pegan."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        a = rnd.uniform(0, math.tau)
        d, d2 = rnd.uniform(460, 820), rnd.uniform(40, 250)
        ini = (cx + d * math.cos(a), cy + d * math.sin(a))
        med = (cx + d * .55 * math.cos(a + 1.3), cy + d * .55 * math.sin(a + 1.3))
        fin = (cx + d2 * math.cos(a + 2.4), cy + d2 * 1.25 * math.sin(a + 2.4))
        t = rnd.uniform(t0, t1 - 0.9)
        rad = rnd.uniform(5, 17)
        col = rnd.choice(("#f4f1ea", "#cfcac2", "#9a948e"))
        vals = ";".join(f"{f(x)} {f(y)}" for x, y in (ini, med, fin))
        copo = "M " + " L ".join(f"{f(rad * rnd.uniform(.4, 1.3) * math.cos(i * 1.256))} {f(rad * rnd.uniform(.3, .9) * math.sin(i * 1.256))}"
                                 for i in range(5)) + " Z"
        out += (f'<g transform="translate({f(ini[0])} {f(ini[1])})"><animateTransform attributeName="transform" type="translate" '
                f'begin="{f(t)}s" dur="1.1s" fill="freeze" values="{vals}"/>'
                f'<path d="{copo}" fill="{col}">'
                f'<animate attributeName="opacity" begin="{f(t + 1.1)}s" dur="0.7s" fill="freeze" values="1;0.35"/></path></g>')
    return out


def S013():
    """Primerísimo: la ceniza sube en remolino y le cubre la piel, de abajo arriba."""
    uid, dur = "S013", DUR["S013"]
    fondo = (cielo(uid, 1100, [(0, "#0c0a12"), (0.6, "#3a2a30"), (1, "#8a3a22")])
             + atm.brillo(uid + "a", 512, 760, 520, 640, "#cfcac2", 0.35))
    base = POSES["de_pie"].con(cabeza_baja=6)
    claves = [(0.8, {"expresion": "dolor", "pose": base.con(cabeza_baja=-4)}), (2.0, {"expresion": "dolor", "pose": base.con(cabeza_baja=-8, cabeza_ladeo=4)}),
              (2.7, {"expresion": "furia", "pose": base.con(cabeza_baja=10)})]
    antes = Actor(MORENO, base, Vista(giro=10), "tristeza", parpadeos=(), respira=False, borde="#ff8a2a", luz=1, claves=claves)
    despues = Actor(KRATOS, base, Vista(giro=10), "tristeza", parpadeos=(), respira=False, borde="#ff8a2a", luz=1, claves=claves)
    enc = encuadrar("primer", antes.esqueleto(), x=512, ajuste=0.9, dy=190)
    ola = (f"M -200 0 Q -60 -70 80 0 T 360 0 T 640 0 T 920 0 T 1200 0 V 1900 H -200 Z")
    cid = f"{uid}ceniza"
    sube = (f'<clipPath id="{cid}"><path d="{ola}" transform="translate(0 1600)">'
            f'<animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" fill="freeze" calcMode="spline" '
            f'keyTimes="0;{0.3 / dur:.4f};{2.7 / dur:.4f};1" keySplines="{SUAVE};0.45 0 0.55 1;{SUAVE}" '
            f'values="0 1600;0 1480;0 200;0 200"/></path></clipPath>')
    ceniza = f'{sube}<g clip-path="url(#{cid})">{_actor_suelto(uid + "k", despues, enc, dur)}</g>'
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(antes, enc), (ceniza, None)],
                 delante=remolino(13, 512, 820, 130, dur, 0.0, 3.0),
                 atmosfera=atm.niebla(uid, 13, 1320, "#cfcac2", 0.55, 6, 100) + atm.polvo(14, 40, "#f4f1ea", 250, 1300, 0.8)
                 + destello(2.7, "#ffffff", 0.45, 0.45),
                 vineta=0.62, foco=(512, 720), t_foto=1.55)


def S014():
    """Americano: ya blanco, avanza entre la niebla nocturna; los soldados retroceden."""
    uid, dur = "S014", DUR["S014"]
    hz = 880
    fondo = (cielo(uid, hz, [(0, "#050a1c"), (0.6, "#1a2a50"), (1, "#5a7a9a")])
             + atm.brillo(uid + "l", 512, 640, 430, 430, "#dfeaff", 0.75)
             + '<circle cx="512" cy="640" r="250" fill="#e8f0ff" opacity="0.9"/>' + montes(hz, 14, 200, "#1a2440"))
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#161c34", 7) + columna(90, hz + 90, 420, 70, "#3a4668", True) + columna(940, hz + 60, 330, 60, "#3a4668", True)
    espanto = POSES["de_pie"].con(brazo_a=((40, 50), (120, 60)), brazo_b=((30, 40), (80, 70)), mano_a="abierta", mano_b="abierta", torso=-14)
    huyen = ""
    for i, (x, s, g, t) in enumerate(((150, 0.6, 50, 0.9), (875, 0.62, -50, 1.3))):
        soldado = silueta(figura(MORTAL, espanto, x, 1170, s, uid + f"s{i}", g, "miedo"), uid + f"s{i}", "#0a0e1e")
        huyen += anim("translate", [0, t, t + 0.6], ["0 0", "0 0", f"{-70 if x < 512 else 70} 0"], dur, soldado)
    base = POSES["caminar"].con(brazo_a=((18, 20), (10, 34)), brazo_b=((18, -12), (10, 8)), mano_a="puno", mano_b="puno",
                                objeto="espadas", cabeza_baja=10, torso=4)
    otra = base.con(pierna_a=base.pierna_b, pierna_b=base.pierna_a)
    kr = Actor(KRATOS, base, Vista(giro=0, picado=-8), "determinacion", borde="#bcd8ff", luz=1, respira=False, claves=[
        (0.6, {"pose": otra}), (1.2, {"pose": base}), (1.8, {"pose": otra}), (2.4, {"pose": base}),
        (3.2, {"pose": base.con(cabeza_baja=16), "expresion": "furia"})])
    crece = anim("scale", [0, 3.2], ["0.93", "1.05"], dur, _actor_suelto(uid, kr, Encuadre(0, 290, 1.02), dur), "0.3 0.1 0.6 1")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=huyen,
                 actores=[(f'<g transform="translate(512 960)">{crece}</g>', None)],
                 atmosfera=atm.niebla(uid, 14, 1190, "#bcd0e8", 0.6, 7, 110) + atm.polvo(15, 46, "#e8f0ff", 300, 1300, 0.8),
                 rotulos=[rotulo("EL FANTASMA\nDE ESPARTA", 350, 78, t=2.0, caja="#e8e4da")],
                 vineta=0.62, foco=(512, 760), t_foto=3.4)


def dios_lejano(x, y, s, uid, p, giro):
    cuerpo = figura(p, POSES["brazos_cruzados"], x, y, s, uid, giro, "neutral")
    return atm.brillo(uid + "g", x, y - 500 * s, 300 * s, 460 * s, "#fff6cf", 0.9) + tenido(cuerpo, uid, "#f0b84a", 0.92)


def S015():
    """General: diez años hincado ante los dioses; sobre él, la pesadilla que no se va."""
    uid, dur = "S015", DUR["S015"]
    escena = olimpo(uid, 920, templo_=False)
    zeus = ARES.con(nombre="zeus", pelo=("melena", "#ffffff"), barba="completa", accesorios=(), superior="tunica", color="#f0e6d0")
    dioses = aparece(dios_lejano(215, 1120, 0.9, uid + "d1", ATENEA, 16) + dios_lejano(815, 1120, 0.86, uid + "d2", zeus, -16), 0.1, 0.8)
    suelo = p_("M -140 1130 Q 512 1070 1180 1130 V 1700 H -140 Z", "#e8d3a8", 8)
    for y in (1200, 1300):
        suelo += p_(f"M -140 {y} Q 512 {y - 50} 1180 {y}", borde=5, color="#b89a6a")
    humo = ('<g transform="translate(512 500)"><g>' + ciclo("scale", ["1 1", "1.07 0.95", "1 1"], 1.8)
            + nube(-60, 10, 1.05, "#241440", 4, 24) + nube(70, -30, 1.0, "#2e1a50", 5, -24) + nube(10, 60, 1.05, "#1c1036", 6, 20)
            + familia(uid, -6, 160, 0.42, "tristeza", "#d8ccff", 1.0, 1.7) + "</g></g>")
    humo += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#2e1a50"/>' for x, y, rr in ((470, 700, 30), (445, 755, 18)))
    pesadilla = aparece(anim("translate", [0.6, 1.4], ["0 60", "0 0"], dur, humo), 0.6, 0.6)
    base = POSES["de_rodillas"].con(cabeza_baja=20, torso=12, brazo_a=((14, 30), (-20, 60)), brazo_b=((14, 30), (-20, 60)), mano_a="puno", mano_b="puno")
    tapa = base.con(brazo_a=((80, 30), (206, 16)), brazo_b=((80, 30), (206, 16)), mano_a="abierta", mano_b="abierta", torso=16)
    kr = Actor(KRATOS, base, Vista(giro=16), "tristeza", (0, 0.5), borde="#ffe27a", luz=1, parpadeos=(), claves=[
        (1.4, {}), (2.1, {"pose": tapa, "expresion": "dolor"}), (3.3, {"pose": tapa.con(cabeza_ladeo=10)})])
    return Plano(uid, dur, escena, detras=dioses + suelo + pesadilla,
                 actores=[(kr, Encuadre(512, 1240, 0.8), transforma("translate", [0, 0.5], ["0 -40", "0 0"], dur, "0.5 0 0.8 1"))],
                 atmosfera=atm.polvo(16, 34, "#fff6c8", 300, 1200, 0.7), vineta=0.55, foco=(512, 800), t_foto=2.9)


def S016():
    """Medio: Atenea, serena, le señala a Ares, que arrasa Atenas al fondo."""
    uid, dur = "S016", DUR["S016"]
    escena = atenas(uid, 900)
    gigante = figura(ARES, POSES["decidido"].con(brazo_b=((96, 20), (150, 20))), 800, 1030, 0.82, uid + "ar", -14, "furia", 1)
    gigante = anim("translate", [0, dur], ["40 0", "-10 0"], dur, gigante, "0.3 0.1 0.6 1")
    ruinas = "".join(llama(uid, x, 1040, 0.8, 80 + i) for i, x in enumerate((690, 940)))
    base = POSES["de_pie"].con(brazo_a=((12, 10), (6, 30)), mano_b="abierta")
    senala = base.con(brazo_b=((70, 24), (112, 24)), mano_b="senala", cabeza_giro=-8, cabeza_ladeo=-5)
    at = Actor(ATENEA, base, Vista(giro=16), "neutral", (-0.1, 0), borde="#ffe27a", luz=-1, claves=[
        (0.7, {}), (1.4, {"pose": senala, "expresion": "determinacion", "mirada": (0.3, 0)}),
        (2.9, {"pose": senala.con(cabeza_giro=6, cabeza_baja=8), "mirada": (0.6, 0)})])
    enc = encuadrar("medio", rig.Esqueleto(ATENEA, base, at.vista), x=330, ajuste=0.9, dy=240)
    aura = atm.brillo(uid + "at", 320, 800, 330, 520, "#fff1b8", 0.7)
    lanza = (p_("M 110 1500 L 140 420", borde=22) + p_("M 110 1500 L 140 420", borde=11, color="#8a6432")
             + p_("M 140 330 L 112 428 L 168 430 Z", ORO, 7))
    return Plano(uid, dur, escena, detras=gigante + ruinas + aura + lanza,
                 actores=[(at, enc, transforma("translate", [0, 0.6], ["-150 0", "0 0"], dur, LLEGA))],
                 atmosfera=chispas(17, 30),
                 rotulos=[rotulo("ATENEA", 320, 92, t=0.35, caja=ORO)],
                 vineta=0.55, foco=(430, 760), t_foto=2.4)


def caja(uid, x, y, s, t_abre, dur):
    """La Caja de Pandora: cofre de bronce cuya tapa salta y suelta luz."""
    luz = aparece(atm.brillo(uid + "c", 0, -120, 330, 330, "#8ff4ff", 0.95)
                  + p_("M -100 -90 L -300 -560 L -130 -560 L -20 -100 Z M 20 -100 L 90 -600 L 250 -560 L 100 -90 Z", "#d8fbff", op=0.55)
                  + f'<ellipse cy="-92" rx="120" ry="30" fill="#f0ffff"/>', t_abre, 0.2)
    cuerpo = (r(-130, -90, 260, 150, BRONCE, 9, 10) + r(-112, -72, 224, 112, "none", 0).replace('fill="none"', f'fill="none" stroke="{ORO}" stroke-width="8"')
              + p_("M -40 -40 L 0 -62 L 40 -40 L 40 8 L 0 30 L -40 8 Z", ORO, 6) + '<circle cy="-16" r="14" fill="#8ff4ff"/>')
    tapa = (p_("M -142 -90 Q -130 -170 0 -172 Q 130 -170 142 -90 Z", "#c98f42", 9) + p_("M -90 -140 Q 0 -168 90 -140", borde=8, color=ORO))
    tapa = anim("translate", [t_abre - 0.1, t_abre + 0.3], ["0 0", "-90 -90"], dur,
                anim("rotate", [t_abre - 0.1, t_abre + 0.3], ["0 -140 -90", "-48 -140 -90"], dur, tapa))
    tiembla = ciclo("translate", ["0 0", "6 0", "-6 0", "0 0"], 0.18)
    return f'<g transform="translate({x} {y}) scale({s})"><g>{tiembla}{luz}{cuerpo}{tapa}</g></g>'


def S017():
    """Contrapicado: se abre la caja, Kratos crece hasta ser un coloso y abate a Ares."""
    uid, dur = "S017", DUR["S017"]
    escena = atenas(uid, 1060)
    cae = POSES["de_pie"].con(brazo_a=((90, 10), (130, 20)), brazo_b=((60, 30), (100, 50)), mano_a="abierta",
                              mano_b="abierta", torso=-14)
    ares = Actor(ARES, POSES["decidido"], Vista(giro=-30), "furia", borde="#ff8a2a", luz=1, claves=[
        (2.3, {}), (2.85, {"pose": cae, "expresion": "miedo"}), (3.5, {"pose": cae.con(torso=-28), "expresion": "dolor"})])
    enemigo = anim("translate", [0, 2.6, 3.5], ["0 0", "0 0", "90 150"], dur,
                   se_va(_actor_suelto(uid + "r", ares, Encuadre(800, 1190, 0.64), dur), 3.5, 0.8), ARRANCA)
    base = POSES["decidido"].con(objeto="espadas")
    alza = base.con(brazo_a=((40, 20), (20, 50)), brazo_b=((110, -10), (170, 0)), torso=-4)
    golpe = base.con(brazo_a=((50, -10), (60, 0)), brazo_b=((50, 60), (20, 84)), torso=18, cabeza_baja=8)
    kr = Actor(KRATOS, base, Vista(giro=20, picado=-14), "determinacion", borde="#8ff4ff", luz=1, respira=False, claves=[
        (1.0, {}), (2.0, {"pose": alza, "expresion": "furia"}), (2.35, {"pose": alza}), (2.75, {"pose": golpe})])
    crece = (f'<g transform="translate(340 1390)">'
             + anim("scale", [0, 1.0, 2.0], ["0.42", "0.44", "1.3"], dur,
                    _actor_suelto(uid + "k", kr, Encuadre(0, 0, 0.98), dur), SUAVE) + "</g>")
    cofre = se_va(caja(uid, 560, 1240, 0.9, 0.55, dur), 1.9, 0.6)
    corte = tajo(660, 860, 300, -110, 60, 2.6, 0.3, "#ffffff", 70)
    return Plano(uid, dur, escena, detras=enemigo, actores=[(crece, None)], delante=cofre + corte,
                 atmosfera=destello(0.55, "#c8fbff", 0.7, 0.5) + destello(2.75, "#ffffff", 0.95, 0.7),
                 vineta=0.55, foco=(480, 760), t_foto=2.55)


def S018():
    """Primerísimo: la pesadilla sigue ahí; abre los ojos y el azul se vuelve rojo."""
    uid, dur = "S018", DUR["S018"]
    frio = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#0c1230") + atm.brillo(uid + "a", 512, 600, 640, 640, "#3a5ab8", 0.7))
    ira = aparece(r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#2a0608") + atm.brillo(uid + "b", 512, 720, 660, 700, "#e8461f", 0.85), 2.55, 0.5)
    ecos = "".join(se_va(anim("translate", [0, dur], [f"{x} 0", f"{x + k * 30} -40"], dur,
                              familia(uid + f"e{i}", 0, y, s, "tristeza", "#a8c0ff", 0.8), "0.3 0.2 0.7 0.8"), 2.5, 0.5)
                   for i, (x, y, s, k) in enumerate(((210, 640, 0.52, -1), (805, 700, 0.44, 1))))
    base = POSES["de_pie"].con(cabeza_baja=8)
    cerrado = replace(cara.EXPRESIONES["dolor"], parpado=1, parpado_inf=0.5, lagrima=0)
    kr = Actor(KRATOS, base.con(cabeza_ladeo=-8), Vista(giro=-8), cerrado, borde="#8aa8ff", luz=1, parpadeos=(), claves=[
        (0.6, {"pose": base.con(cabeza_ladeo=8, cabeza_giro=8)}), (1.2, {"pose": base.con(cabeza_ladeo=-9, cabeza_giro=-10)}),
        (1.75, {"pose": base, "expresion": "sorpresa"}), (2.3, {"expresion": "tristeza"}),
        (2.9, {"pose": base.con(cabeza_baja=14), "expresion": "furia"})])
    enc = encuadrar("primerisimo", kr.esqueleto(), x=512, ajuste=0.6, dy=420)
    rojo = aparece(atm.brillo(uid + "o", 512, 640, 560, 240, "#ff3a20", 0.3, parpadeo=1.4), 2.8, 0.4)
    return Plano(uid, dur, esc.Capas(frio + ira, ecos, ""), actores=[(kr, enc)], delante=rojo,
                 atmosfera=atm.niebla(uid, 18, 1300, "#8aa8ff", 0.35, 5, 100) + destello(1.75, "#cfe0ff", 0.5, 0.35) + chispas(18, 26),
                 vineta=0.72, foco=(512, 700), t_foto=1.5)


def S019():
    """General desde atrás: Kratos ante el Olimpo que se derrumba; se vuelve a cámara."""
    uid, dur = "S019", DUR["S019"]
    hz = 830
    escena = olimpo(uid, hz, ruina=True)
    rnd = random.Random(19)

    def derrumbe(svg, t, dx, dy, giro, cx, cy, largo=1.6):
        return anim("translate", [0, t, t + largo], ["0 0", "0 0", f"{dx} {dy}"], dur,
                    anim("rotate", [0, t, t + largo], [f"0 {cx} {cy}", f"0 {cx} {cy}", f"{giro} {cx} {cy}"], dur, svg, ARRANCA), ARRANCA)

    templo_ = frontis(0, 0, 1.0, "#e8c88a")
    mitades = ""
    for i, (clip, dx, giro) in enumerate((((-260, 0), -90, -26), ((0, 260), 100, 30))):
        cid = f"{uid}m{i}"
        parte = (f'<clipPath id="{cid}"><path d="M {clip[0]} -400 H {clip[1]} L {clip[1] - 26} -200 L {clip[1] + 18} -90 L {clip[1]} 40 H {clip[0]} Z"/></clipPath>'
                 f'<g clip-path="url(#{cid})">{templo_}</g>')
        mitades += f'<g transform="translate(512 {hz - 160})">{derrumbe(parte, 0.35, dx, 190, giro, 0, -150, 2.6)}</g>'
    cascotes = ""
    for i in range(22):
        x, y = rnd.uniform(120, 900), rnd.uniform(hz - 480, hz - 220)
        s = rnd.uniform(18, 46)
        piedra = p_(f"M {x} {y - s} L {x + s} {y - s * .2} L {x + s * .5} {y + s} L {x - s * .8} {y + s * .6} Z", "#d9b98a", 6)
        cascotes += aparece(derrumbe(piedra, 0.3 + rnd.random() * 2.2, (x - 512) * .9, 760, rnd.randint(-200, 200), x, y), 0.3 + rnd.random(), .1)
    caen = (derrumbe(columna(170, hz + 190, 540, 90, "#c9a878"), 1.0, -40, 120, -38, 170, hz + 190)
            + derrumbe(columna(868, hz + 160, 480, 84, "#c9a878"), 1.6, 40, 130, 42, 868, hz + 160))
    rayos = "".join(
        f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(t)}s" dur="0.16s"/><set attributeName="opacity" to="1" begin="{f(t + .28)}s" dur="0.1s"/>'
        + p_(d, borde=20, color="#fff6c8") + p_(d, borde=8, color="#ffffff") + "</g>"
        for t, d in ((0.15, "M 200 -20 L 270 230 L 215 245 L 320 520"), (1.3, "M 860 -20 L 780 200 L 850 220 L 740 500"), (2.6, "M 560 -20 L 500 190 L 560 200 L 470 420")))
    llamas = llama(uid, 320, hz + 30, 1.0, 91) + llama(uid, 710, hz + 20, 1.15, 93) + llama(uid, 512, hz - 110, 0.8, 95)
    roca = p_("M 60 1700 L 210 1200 Q 400 1120 650 1150 Q 820 1180 940 1700 Z", "#1c0c12", 10)
    base = POSES["decidido"].con(objeto="espadas")
    alza = base.con(brazo_a=((76, 0), (100, 10)), brazo_b=((76, 0), (100, 10)))
    kr = Actor(KRATOS, base, Vista(giro=180), "determinacion", borde="#ff8a2a", luz=1, claves=[(0.2, {}), (0.9, {"pose": alza})])
    frente = Actor(KRATOS, base.con(cabeza_baja=8), Vista(giro=10), "furia", borde="#ff8a2a", luz=1,
                   claves=[(2.45, {}), (3.0, {"pose": base.con(cabeza_baja=12, cabeza_ladeo=-6), "expresion": "determinacion"})])
    e_k = Encuadre(512, 1250, 0.92)
    q = e_k.punto(rig.Esqueleto(KRATOS, alza, kr.vista).marca("mano_a"))
    q2 = e_k.punto(rig.Esqueleto(KRATOS, alza, kr.vista).marca("mano_b"))
    cadenas = aparece(cadena([q, (q[0] - 60, q[1] + 180), (q[0] + 20, q[1] + 330)], 34, .7)
                      + cadena([q2, (q2[0] + 60, q2[1] + 180), (q2[0] - 20, q2[1] + 330)], 34, .7), 0.9, 0.2)
    de_espaldas = (f'<g>{_actor_suelto(uid + "e", kr, e_k, dur)}{cadenas}'
                   f'<set attributeName="opacity" to="0" begin="2.4s" fill="freeze"/></g>')
    de_frente = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="2.4s" fill="freeze"/>'
                 f'{_actor_suelto(uid + "f", frente, Encuadre(512, 1265, 0.96), dur)}</g>')
    tiembla = ciclo("translate", ["0 0", "7 -5", "-6 4", "0 0"], 0.28)
    return Plano(uid, dur, escena, detras=mitades + llamas + caen + cascotes + rayos + roca,
                 actores=[(de_espaldas, None), (de_frente, None)], mover=tiembla,
                 atmosfera=destello(0.15, "#fff6c8", 0.45) + destello(2.4, "#fff6c8", 0.75, 0.35) + chispas(19, 50),
                 rotulos=[rotulo("¿Y TÚ?", 320, 104, t=2.7)],
                 vineta=0.55, foco=(512, 700), t_foto=3.8)


def _actor_suelto(uid, actor, enc, dur):
    """El SVG de un actor para envolverlo en más de un grupo animado."""
    return Plano(uid + "x", dur)._actor(0, actor, enc)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ================================================================ hojas de reparto

_QUIETO = POSES["de_pie"]
HOJAS = ("kratos", "ares", "atenea", "oraculo", "familia")


def hoja_personaje(nombre):
    suelo = 1270
    if nombre == "familia":
        cuerpo = (figura(LYSANDRA, _QUIETO, 390, suelo, 1.2, "hly", 10, "feliz")
                  + figura(CALLIOPE, _QUIETO, 680, suelo, 0.82, "hca", -10, "feliz"))
        sombra = 330
    elif nombre == "kratos":
        cuerpo = figura(KRATOS, POSES["decidido"].con(objeto="espadas", brazo_a=((20, 0), (16, 10)),
                                                      brazo_b=((20, 0), (16, 10))), 512, suelo, 1.12, "hkr", 8, "determinacion")
        sombra = 290
    else:
        p, expr, s = {"ares": (ARES, "furia", 1.14), "atenea": (ATENEA, "neutral", 1.22),
                      "oraculo": (ORACULO, "desprecio", 1.24)}[nombre]
        cuerpo = figura(p, _QUIETO, 512, suelo, s, "h" + nombre, 10, expr)
        sombra = 230
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef0f4"/>'
            f'<ellipse cx="512" cy="1280" rx="{sombra}" ry="34" fill="#cfd3dc"/>{cuerpo}</svg>')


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
