"""
«Ghost of Tsushima: la historia de Jin Sakai»: 22 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/jin.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/jin.py S007 hoja       # algo suelto
    (nombres de hoja: jin shimura khan mongoles aldeanos; `hoja` rehace la de contacto)

Salida: data/ilustraciones/ghost_of_tsushima_la_historia_de_jin/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
El viento es el motivo: hojas de arce, hierba plateada, estandartes y trazos en el aire.
"""
import json
import math
import random
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, suave, lerp, union, capsula,  # noqa: E402
                     transforma, ciclo, escribir, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "ghost_of_tsushima_la_historia_de_jin"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-01" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path

AZUL = "#2f5fa8"
CORDON = "#eef2f8"
ROJO = "#b3242b"
ORO = "#d9a93a"
ACERO = "#c6ccda"
CUERO = "#7a5234"
PIEL_CUERO = "#5e3d28"
MADERA = "#5a3423"
PIEL_ANIMAL = "#b89c74"
VERDE = "#7fe05a"


# ================================================================ reparto

JIN = Personaje("jin", piel="#e6b48c", pelo=("engominado", "#16121a"), ojos="#4a2a1a",
                superior="samurai", color=AZUL, interior=CORDON, pantalon="#2a3152",
                zapatos="#1d1a22", mandibula="cuadrada", corpulencia=1.04, barba="sombra",
                accesorios=("mono", "barba_corta", "vaina"))
FANTASMA = JIN.con(color="#2b2d3a", interior="#8a2a30", pantalon="#1c1d28", zapatos="#121118",
                   accesorios=("capucha", "oni", "vaina", "barba_corta"))
NINO = JIN.con(nombre="jin_nino", barba="", corpulencia=0.88, mandibula="redonda",
               superior="tunica_j", color="#3a5a9a", interior="#dfe4ee", accesorios=("mono",))
SHIMURA = Personaje("shimura", piel="#d9a582", pelo=("engominado", "#aaa6a0"), ojos="#4a3a30",
                    superior="samurai", color="#b8862c", interior="#b3242b", pantalon="#6e1c22",
                    zapatos="#2a1614", mandibula="cuadrada", corpulencia=1.12, barba="completa",
                    accesorios=("mono", "arrugas", "vaina"))
KHAN = Personaje("khan", piel="#c8946a", pelo=("corto", "#14100e"), ojos="#2a1a10",
                 superior="mongol", color="#6a4028", interior="#c9a24a", pantalon="#3a2a22",
                 zapatos="#1e1410", mandibula="cuadrada", corpulencia=1.26, barba="completa",
                 accesorios=("casco_khan", "bigote_largo"))
MONGOL = Personaje("mongol", piel="#c9966e", pelo=("corto", "#1a120e"), ojos="#2a1a10",
                   superior="mongol", color="#8a5a34", interior="#8a2a22", pantalon="#4a3a2a",
                   zapatos="#22170f", mandibula="cuadrada", corpulencia=1.08, barba="sombra",
                   accesorios=("casco_mongol", "bigote_largo", "escudo"))
MONGOL2 = MONGOL.con(nombre="mongol2", piel="#b98258", color="#6e4a30", interior="#3a4a6a", barba="completa")
SAMURAI = Personaje("samurai", piel="#dfae86", pelo=("corto", "#1a1418"), superior="samurai",
                    color="#8a2a2e", interior="#e8c46a", pantalon="#3a2a30", zapatos="#1d1718",
                    corpulencia=1.06, accesorios=("kabuto",))
SAMURAI2 = SAMURAI.con(nombre="samurai2", color="#3f6a58", interior="#e8e4d4", piel="#c9966e")
SAMURAI3 = SAMURAI.con(nombre="samurai3", color="#4a3a6a", interior="#e8a0a0")
ALDEANO = Personaje("aldeano", piel="#d9a074", pelo=("corto", "#2a1c14"), superior="tunica_j",
                    color="#8a7a52", interior="#cfc3a0", pantalon="#4a3a2c", zapatos="#2a1c12",
                    mandibula="redonda", accesorios=("sombrero",))
ALDEANA = Personaje("aldeana", piel="#eec3a0", pelo=("melena", "#1c1218"), superior="tunica_j",
                    color="#a85a62", interior="#efe0c8", pantalon="#8a4a52", zapatos="#3a2428",
                    mandibula="fina", corpulencia=0.88, accesorios=("mono",))
ABUELO = ALDEANO.con(nombre="abuelo", pelo=("corto", "#b8b2a8"), color="#4a6a72", barba="perilla",
                     accesorios=("arrugas",), piel="#cf9870")

CRUEL = cara.Expresion(ceja_int=18, ceja_ext=-10, ceja_arco=2, parpado=0.34, parpado_ang=0.35,
                       parpado_inf=0.25, pupila=0.8, boca_ancho=38, comisura_a=2, comisura_b=-16,
                       boca_arriba=-4, boca_abajo=17, dientes=1, apretados=1, ceno=0.6)


# ---------------------------------------------------------------- rasgos que la librería no trae

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna
_TAPADOS = ("capucha", "kabuto", "casco_mongol", "casco_khan", "sombrero")


def _camino(d, color, borde, op=1):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op)


def _linea(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _pelo_delante(p, psi, o):
    if any(a in p.accesorios for a in _TAPADOS):
        return G()
    return _pelo_delante_base(p, psi, o)


def _pelo_detras(p, psi):
    s = math.sin(psi)
    ac = p.accesorios
    if "kabuto" in ac:                                   # el cubrenuca de láminas
        d = (f"M {f(-118 - 6 * s)} -30 C {f(-150)} 30 {f(-166)} 80 {f(-172)} 104 Q 0 150 172 104 "
             f"C {f(166)} 80 {f(150)} 30 {f(118 - 6 * s)} -30 Z")
        return G(_camino(d, oscuro(p.color, 0.18), 7),
                 _linea("M -150 40 Q 0 76 150 40 M -163 74 Q 0 114 163 74", p.interior, 8))
    if "capucha" in ac:
        d = (f"M {f(-132 - 8 * s)} 130 C {f(-158)} -20 {f(-106)} -146 {f(8 * s)} -168 "
             f"C {f(106)} -146 {f(158)} -20 {f(132 - 8 * s)} 130 Q 0 176 {f(-132 - 8 * s)} 130 Z")
        return _camino(d, oscuro(p.color, 0.25), 7)
    if "casco_khan" in ac or "casco_mongol" in ac:
        d = f"M -122 -30 C -146 40 -140 110 -104 128 L -70 40 Z M 122 -30 C 146 40 140 110 104 128 L 70 40 Z"
        return _camino(d, PIEL_ANIMAL if "casco_khan" in ac else CUERO, 7)
    return _pelo_detras_base(p, psi)


def _casco_mongol(p, psi, o, khan):
    s = math.sin(psi)
    hierro = "#8a8f9e" if not khan else "#5a5668"
    out = [
        _camino(f"M -108 -60 C -100 -128 -40 -150 {f(8 * s)} -214 C {f(40)} -150 100 -128 108 -60 Q 0 -96 -108 -60 Z", hierro, o * 1.2),
        _linea(f"M {f(8 * s)} -208 Q {f(34 * s)} -140 {f(50 * s)} -82", claro(hierro, 0.35), o * 1.4),
        _linea(f"M {f(8 * s)} -214 L {f(8 * s)} -240", ORO, o * 2.4),
    ]
    if khan:
        out.append(_camino(f"M {f(8 * s)} -236 C {f(-40)} -296 {f(-92)} -262 {f(-112)} -212 C {f(-64)} -238 {f(-34)} -228 {f(8 * s)} -236 Z", ROJO, o))
    else:
        out.append(N("circle", cx=8 * s, cy=-244, r=13, fill=ROJO, stroke=TINTA, stroke_width=o))
    # ala de piel: un borde de mechones
    alto, grueso = (-60, 34) if khan else (-60, 22)
    pts = []
    for i in range(13):
        u = i / 12
        x = -124 + 248 * u
        y = alto - 30 * math.sin(math.pi * u)
        pts.append((x, y - grueso * (0.55 if i % 2 else 0.95)))
    for i in range(12, -1, -1):
        u = i / 12
        x = -124 + 248 * u
        y = alto - 30 * math.sin(math.pi * u)
        pts.append((x, y + grueso * (0.5 if i % 2 else 0.8)))
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
    out.append(_camino(d, "#9a7a55" if khan else PIEL_ANIMAL, o))
    return out


def _kabuto(p, psi, o):
    s = math.sin(psi)
    c = p.color
    out = [
        _camino(f"M -112 -54 C -118 -160 -50 -182 0 -182 C 50 -182 118 -160 112 -54 Q {f(20 * s)} -96 -112 -54 Z", oscuro(c, 0.3), o * 1.2),
        _linea(f"M {f(10 * s)} -178 L {f(30 * s)} -92 M -50 -170 Q -66 -130 -68 -84 M 50 -170 Q 66 -130 68 -84", claro(c, 0.2), o * 0.9),
        _camino(f"M -122 -52 Q {f(30 * s)} -108 122 -52 Q {f(30 * s)} -76 -122 -52 Z", c, o),
        _camino(f"M {f(28 * s - 8)} -96 C {f(28 * s - 40)} -126 {f(28 * s - 86)} -150 {f(28 * s - 72)} -226 "
                f"C {f(28 * s - 50)} -160 {f(28 * s - 24)} -140 {f(28 * s)} -124 C {f(28 * s + 24)} -140 {f(28 * s + 50)} -160 {f(28 * s + 72)} -226 "
                f"C {f(28 * s + 86)} -150 {f(28 * s + 40)} -126 {f(28 * s + 8)} -96 Z", ORO, o),
    ]
    return out


def _oni(p, psi, o):
    """La máscara de demonio: media cara negra con colmillos y pómulos marcados."""
    s = math.sin(psi)
    nx = 76 * s
    sil = cara.silueta(psi, p.mandibula)
    x = lambda i, m=1.05: sil[i][0] * m
    d = (f"M {f(x(4))} 22 L {f(x(5))} 62 L {f(x(6))} {f(sil[6][1] + 12)} L {f(x(7))} {f(sil[7][1] + 14)} "
         f"L {f(sil[8][0])} {f(sil[8][1] + 20)} L {f(x(9))} {f(sil[9][1] + 14)} L {f(x(10))} {f(sil[10][1] + 12)} "
         f"L {f(x(11))} 62 L {f(x(12, 1.0))} 22 Q {f(nx - 40)} 18 {f(nx)} 34 Q {f(nx + 40)} 18 {f(x(4))} 22 Z")
    frente = 1 if math.cos(psi) > 0.2 else 0
    colmillos = "".join(
        f"M {f(nx + dx - 7)} {y0} L {f(nx + dx)} {y1} L {f(nx + dx + 7)} {y0} Z "
        for dx, y0, y1 in ((-27, 62, 92), (27, 62, 92), (-11, 62, 74), (11, 62, 74), (-20, 100, 76), (20, 100, 76)))
    return G(
        _camino(d, "#17151d", o * 1.2),
        _camino(f"M {f(nx - 46)} 62 Q {f(nx)} 48 {f(nx + 46)} 62 Q {f(nx + 34)} 104 {f(nx)} 108 Q {f(nx - 34)} 104 {f(nx - 46)} 62 Z", "#5a1018", o, frente),
        _camino(colmillos, "#efe7d2", o * 0.6, frente),
        _linea(f"M {f(nx - 82)} 30 Q {f(nx - 52)} 34 {f(nx - 38)} 54 M {f(nx + 82)} 30 Q {f(nx + 52)} 34 {f(nx + 38)} 54", "#c23a3a", o * 1.6, frente),
        _linea(f"M {f(nx - 24)} 36 Q {f(nx - 12)} 48 {f(nx)} 40 Q {f(nx + 12)} 48 {f(nx + 24)} 36", "#6a6678", o * 1.1, frente),
        _linea(f"M {f(x(5) * .92)} 68 Q {f(nx)} 140 {f(x(11) * .92)} 68", "#4a4656", o, frente))


def _capucha(p, psi, o):
    s = math.sin(psi)
    sil = cara.silueta(psi, p.mandibula)
    fuera = [(sil[i][0] * (1.2 if i in (12, 3, 4) else 1.12), sil[i][1] * 1.15 - 6) for i in (11, 12, 13, 0, 1, 2, 3, 4, 5)]
    cx = 60 * s
    dentro = [(sil[5][0] * .94, 58), (sil[4][0] * .9, -8), (cx + 62, -54), (cx, -44), (cx - 62, -54),
              (sil[12][0] * .9, -8), (sil[11][0] * .94, 58)]
    return G(N("path", d=suave(fuera + dentro, tension=0.55), fill=p.color, stroke=TINTA, stroke_width=o * 1.1,
               stroke_linejoin="round"),
             N("path", d=f"M {f(cx - 62)} -54 Q {f(cx)} -34 {f(cx + 62)} -54 Q {f(cx)} -66 {f(cx - 62)} -54 Z", fill=TINTA, opacity=0.45),
             _linea(f"M {f(cx * .5)} -148 Q {f(cx * .8)} -110 {f(cx)} -66", claro(p.color, 0.18), o))


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    out = [_accesorios_base(p, psi, o)]
    if "barba_corta" in ac and "oni" not in ac:
        col = p.pelo[1]
        out.append(_camino(f"M {f(cx - 34)} 92 Q {f(cx)} 82 {f(cx + 34)} 92 Q {f(cx + 22)} 116 {f(cx)} 118 Q {f(cx - 22)} 116 {f(cx - 34)} 92 Z", col, o * .6, frente))
        out.append(_camino(f"M {f(cx)} 38 Q {f(cx - 24)} 34 {f(cx - 38)} 54 Q {f(cx - 18)} 46 {f(cx)} 46 Q {f(cx + 18)} 46 {f(cx + 38)} 54 Q {f(cx + 24)} 34 {f(cx)} 38 Z", col, o * .5, frente))
    if "bigote_largo" in ac:
        out.append(_camino(f"M {f(cx)} 36 C {f(cx - 26)} 28 {f(cx - 50)} 44 {f(cx - 58)} 100 C {f(cx - 40)} 64 {f(cx - 22)} 50 {f(cx)} 46 "
                           f"C {f(cx + 22)} 50 {f(cx + 40)} 64 {f(cx + 58)} 100 C {f(cx + 50)} 44 {f(cx + 26)} 28 {f(cx)} 36 Z", p.pelo[1], o * .7, frente))
    if "arrugas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.45, psi, 88)
            out.append(_linea(f"M {f(x - 17 * k)} 23 q {f(17 * k)} 9 {f(34 * k)} 0", oscuro(p.piel, 0.36), o * 0.65, vis))
        out.append(_linea(f"M {f(cx - 34)} -62 q 34 -10 68 0", oscuro(p.piel, 0.3), o * 0.6, frente))
    if "mono" in ac:
        x = -26 * s
        out.append(_camino(f"M {f(x - 24)} -108 C {f(x - 58)} -168 {f(x - 4)} -196 {f(x + 26)} -172 C {f(x + 52)} -150 {f(x + 38)} -118 {f(x + 22)} -108 Z", p.pelo[1], o))
        out.append(_linea(f"M {f(x - 26)} -118 Q {f(x)} -104 {f(x + 26)} -118", CORDON if p.pelo[1] != "#aaa6a0" else ROJO, o * 2))
    if "oni" in ac:
        out.append(_oni(p, psi, o))
    if "capucha" in ac:
        out.append(_capucha(p, psi, o))
    if "kabuto" in ac:
        out.extend(_kabuto(p, psi, o))
    if "casco_mongol" in ac or "casco_khan" in ac:
        out.extend(_casco_mongol(p, psi, o, "casco_khan" in ac))
    if "sombrero" in ac:
        out.append(_camino(f"M -176 -46 Q {f(20 * s)} -224 176 -46 Q {f(20 * s)} -92 -176 -46 Z", "#d3b36a", o * 1.2))
        out.append(_linea(f"M {f(8 * s)} -134 L -110 -62 M {f(8 * s)} -134 L {f(30 * s)} -78 M {f(8 * s)} -134 L 112 -62", "#9a7a3a", o))
    return G(*out)


def _xyz(esq, x, y, z):
    return esq.xy(esq._torso((x, y, z)))


def _poli(esq, puntos, color, o, **mas):
    q = [_xyz(esq, *p) for p in puntos]
    return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=color, stroke=TINTA,
             stroke_width=o, stroke_linejoin="round", **mas)


def _curva(esq, puntos, color, ancho, **mas):
    q = [_xyz(esq, *p) for p in puntos]
    return N("path", d=suave(q, cerrado=False), fill="none", stroke=color, stroke_width=ancho,
             stroke_linecap="round", stroke_linejoin="round", **mas)


def _falda(esq, color, cordon, o, largo, vuelo=1.0, paneles=True):
    a = esq.p.corpulencia
    z = 1 if math.cos(math.radians(esq.vista.giro)) >= 0 else -1
    pts = [(-62 * a, 8, 26 * z), (0, 12, 50 * z), (62 * a, 8, 26 * z), (90 * a * vuelo, -largo, 24 * z),
           (30 * a, -largo - 12, 54 * z), (-30 * a, -largo - 12, 54 * z), (-90 * a * vuelo, -largo, 24 * z)]
    out = [_poli(esq, pts, color, o * 1.2)]
    if paneles:
        for x in (-30, 30):
            out.append(_curva(esq, [(x * a, 6, 50 * z), (x * a * 1.25, -largo - 6, 54 * z)], oscuro(color, 0.45), o))
        for h in (0.38, 0.68):
            out.append(_curva(esq, [(-78 * a, -largo * h, 32 * z), (-30 * a, -largo * h - 7, 54 * z),
                                    (30 * a, -largo * h - 7, 54 * z), (78 * a, -largo * h, 32 * z)], cordon, o * 1.3))
    return G(*out)


def _torso(esq, uid, o, luz):
    p = esq.p
    t = p.superior
    base = _torso_base(esq, uid, o, luz)
    a = p.corpulencia
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > -0.1 else 0
    antes, hijos = [], []
    if "vaina" in p.accesorios:                          # la vaina, cruzada por detrás
        q0, q1 = _xyz(esq, -40 * a, 6, -40), _xyz(esq, -190 * a, -110, -60)
        antes.append(_linea(f"M {f(q0[0])} {f(q0[1])} L {f(q1[0])} {f(q1[1])}", TINTA, 30))
        antes.append(_linea(f"M {f(q0[0])} {f(q0[1])} L {f(q1[0])} {f(q1[1])}", "#3a1c2a", 18))
    if t == "samurai":
        antes.append(_falda(esq, p.color, p.interior, o, 108))
        hijos.append(rig._forma(esq, [(176, -0.8), (162, 0), (176, 0.8), (130, 1.25), (20, 1.1), (6, 0), (20, -1.1), (130, -1.25)], p.color, o * 1.3))
        for h in (128, 96, 64, 34):
            hijos.append(rig._trazo(esq, [(h, -1.15), (h - 6, 0), (h, 1.15)], oscuro(p.color, 0.45), o * 1.6))
            for lat in (-0.6, 0, 0.6):
                hijos.append(rig._trazo(esq, [(h - 10, lat), (h - 24, lat)], p.interior, 7))
        hijos.append(rig._trazo(esq, [(192, -0.7), (152, 0), (192, 0.7)], p.interior, 15))
        hijos.append(rig._trazo(esq, [(8, -1.55), (2, 0), (8, 1.55)], TINTA, 30))
        hijos.append(rig._trazo(esq, [(8, -1.55), (2, 0), (8, 1.55)], p.interior, 19))
        q = _xyz(esq, 0, 2, 58)
        hijos.append(N("circle", cx=q[0], cy=q[1], r=14, fill=ORO, stroke=TINTA, stroke_width=o * .7, opacity=frente))
    elif t == "mongol":
        antes.append(_falda(esq, p.color, p.interior, o, 140, 0.92, False))
        hijos.append(rig._forma(esq, [(180, -0.9), (168, 0), (180, 0.9), (120, 1.3), (14, 1.1), (8, 0), (14, -1.1), (120, -1.3)], PIEL_CUERO, o * 1.2))
        for h in (140, 100, 60):
            for lat in (-0.75, -0.25, 0.25, 0.75):
                q, v = rig._punto_torso(esq, h, lat, 1.05)
                hijos.append(N("circle", cx=q[0], cy=q[1], r=7, fill=ORO, stroke=TINTA, stroke_width=3, opacity=v))
        hijos.append(rig._trazo(esq, [(196, -1.0), (150, 0.0), (26, 0.75)], p.interior, 14))
        hijos.append(rig._trazo(esq, [(10, -1.55), (4, 0), (10, 1.55)], TINTA, 34))
        hijos.append(rig._trazo(esq, [(10, -1.55), (4, 0), (10, 1.55)], p.interior, 22))
        for s in (-1, 1):                                # cuello de piel
            hijos.append(rig._trazo(esq, [(198, s * 1.6), (188, s * 0.8), (168, s * 0.05)], TINTA, 40))
            hijos.append(rig._trazo(esq, [(198, s * 1.6), (188, s * 0.8), (168, s * 0.05)], PIEL_ANIMAL, 28))
    elif t == "tunica_j":
        antes.append(_falda(esq, p.color, p.interior, o, 120, 0.8, False))
        hijos.append(rig._trazo(esq, [(196, -0.75), (130, 0.0), (60, 0.55)], TINTA, 24))
        hijos.append(rig._trazo(esq, [(196, -0.75), (130, 0.0), (60, 0.55)], p.interior, 15))
        hijos.append(rig._trazo(esq, [(196, 0.75), (150, 0.25), (130, 0.0)], p.interior, 13))
        hijos.append(rig._trazo(esq, [(14, -1.55), (8, 0), (14, 1.55)], TINTA, 30))
        hijos.append(rig._trazo(esq, [(14, -1.55), (8, 0), (14, 1.55)], oscuro(p.color, 0.4), 20))
    else:
        return base
    return G(*antes, base, *hijos)


def _espada(mx, my, ang, k, o, madera=False, curva=0):
    ca, sa = math.cos(ang), math.sin(ang)

    def tr(x, y):
        return (mx + (x * ca - y * sa) * k, my + (x * sa + y * ca) * k)

    def poli(pts, color, borde=o):
        q = [tr(*p) for p in pts]
        return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=color,
                 stroke=TINTA, stroke_width=borde, stroke_linejoin="round")

    hoja = "#b98a52" if madera else "#e8edf6"
    largo = 190 if madera else 300
    pts = [(20, -10)] + [(20 + largo * u, -10 - (26 + curva) * u * u) for u in (0.35, 0.65, 0.88)]
    pts += [(20 + largo + 16, -40 - curva)] + [(20 + largo * u, 9 - (26 + curva) * u * u) for u in (0.88, 0.65, 0.35)] + [(20, 9)]
    return G(poli(pts, hoja, o * 1.1),
             poli([(24, -2), (20 + largo * .55, -9), (20 + largo * .55, -5), (24, 2)], "#ffffff" if not madera else "#d8ac72", 0),
             poli([(-58, -10), (10, -10), (10, 10), (-58, 10)], "#24202e"),
             poli([(-46, -10), (-36, -10), (-26, 10), (-36, 10)], CORDON, 0),
             poli([(-22, -10), (-12, -10), (-2, 10), (-12, 10)], CORDON, 0),
             poli([(10, -23), (22, -23), (22, 23), (10, 23)], ORO))


def _escudo_nodo(x, y, k, o):
    return G(N("circle", cx=x, cy=y, r=76 * k, fill=CUERO, stroke=TINTA, stroke_width=o * 1.4),
             N("circle", cx=x, cy=y, r=57 * k, fill="#8a2a22", stroke=TINTA, stroke_width=o),
             N("circle", cx=x, cy=y, r=20 * k, fill=ACERO, stroke=TINTA, stroke_width=o),
             *[N("circle", cx=x + 66 * k * math.cos(i * math.pi / 3), cy=y + 66 * k * math.sin(i * math.pi / 3),
                 r=6 * k, fill=ORO) for i in range(6)])


def _brazo(esq, n, o, luz):
    p = esq.p
    ac = p.accesorios
    base = _brazo_base(esq, n, o, luz)
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    antes, despues = [], []
    obj = esq.pose.objeto
    tipo, _, grados = obj.partition(":")
    grados, _, mano_ = grados.partition(":")      # "katana:-120:a" la pasa a la otra mano
    if tipo in ("katana", "palo", "sable") and n == (mano_ or "b"):
        ang = math.radians(float(grados)) if grados else math.atan2(M[1] - C[1], M[0] - C[0]) - 1.2
        antes.append(_espada(M[0] + math.cos(ang) * 22, M[1] + math.sin(ang) * 22, ang, m[2], o,
                             tipo == "palo", 30 if tipo == "sable" else 0))
    if tipo == "lanza" and n == "b":
        d = f"M {f(M[0])} {f(M[1] + 210)} L {f(M[0])} {f(M[1] - 330)}"
        antes += [_linea(d, TINTA, 24), _linea(d, "#8a5a30", 13),
                  _camino(f"M {f(M[0] - 26)} {f(M[1] - 325)} Q {f(M[0])} {f(M[1] - 440)} {f(M[0] + 26)} {f(M[1] - 325)} Z", ACERO, o),
                  _camino(f"M {f(M[0])} {f(M[1] - 322)} q 46 22 34 78 q -8 -40 -34 -44 Z", ROJO, o * .7)]
    if p.superior == "samurai":
        a, b = lerp(C, M, 0.2), lerp(C, M, 0.84)
        despues.append(N("path", d=capsula(a, 21 * anc * c[2], b, 17.5 * anc * m[2]), fill=oscuro(p.color, 0.22), stroke=TINTA, stroke_width=o))
        despues.append(N("path", d=f"M {f(lerp(a, b, .12)[0])} {f(lerp(a, b, .12)[1])} L {f(lerp(a, b, .88)[0])} {f(lerp(a, b, .88)[1])}",
                         fill="none", stroke=p.interior, stroke_width=6, stroke_linecap="round"))
        # la hombrera: placa de láminas que cae sobre el brazo
        q0, q1 = lerp(H_, C, -0.04), lerp(H_, C, 0.62)
        despues.append(N("path", d=capsula(q0, 37 * anc, q1, 33 * anc), fill=p.color, stroke=TINTA, stroke_width=o * 1.3))
        dx, dy = q1[0] - q0[0], q1[1] - q0[1]
        largo = math.hypot(dx, dy) or 1
        nx, ny = -dy / largo * 31 * anc, dx / largo * 31 * anc
        for u in (0.3, 0.62, 0.94):
            x, y = lerp(q0, q1, u)
            despues.append(N("path", d=f"M {f(x - nx)} {f(y - ny)} L {f(x + nx)} {f(y + ny)}", fill="none",
                             stroke=p.interior, stroke_width=7, stroke_linecap="round"))
    elif p.superior == "mongol":
        despues.append(N("path", d=capsula(lerp(H_, C, 0.02), 36 * anc, lerp(H_, C, 0.42), 29 * anc), fill=PIEL_CUERO, stroke=TINTA, stroke_width=o * 1.2))
        despues.append(N("path", d=capsula(lerp(C, M, 0.34), 22 * anc * c[2], lerp(C, M, 0.84), 19 * anc * m[2]), fill=CUERO, stroke=TINTA, stroke_width=o))
    elif p.superior == "tunica_j":
        despues.append(N("path", d=capsula(lerp(C, M, 0.02), 23 * anc, lerp(C, M, 0.6), 27 * anc), fill=p.color, stroke=TINTA, stroke_width=o))
    if "escudo" in ac and n == "a":
        despues.append(_escudo_nodo(M[0], M[1], m[2], o))
    return G(*antes, base, *despues)


def _pierna(esq, n, o, luz):
    p = esq.p
    base = _pierna_base(esq, n, o, luz)
    if p.superior not in ("samurai", "mongol"):
        return base
    c, rod, t = (esq.proy(q) for q in esq.piernas3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    R, T_ = (rod[0], rod[1]), (t[0], t[1])
    a, b = lerp(R, T_, 0.18), lerp(R, T_, 0.86)
    col = oscuro(p.color, 0.25) if p.superior == "samurai" else PIEL_ANIMAL
    d = f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}"
    return G(base, N("path", d=capsula(a, 27 * anc * rod[2], b, 21 * anc * t[2]), fill=col, stroke=TINTA, stroke_width=o),
             N("path", d=d, fill="none", stroke=p.interior if p.superior == "samurai" else CUERO, stroke_width=8, stroke_linecap="round"))


cara._accesorios = _accesorios
cara.pelo_delante = _pelo_delante
cara.pelo_detras = _pelo_detras
rig._torso = _torso
rig._brazo = _brazo
rig._pierna = _pierna


# ---------------------------------------------------------------- poses

DE_PIE = POSES["de_pie"]
FIRME = POSES["decidido"]
EN_GUARDIA = FIRME.con(brazo_a=((8, 42), (-42, 80)), brazo_b=((14, 46), (-22, 84)), mano_a="puno", mano_b="puno",
                       pierna_a=((14, -14), (10, -18)), pierna_b=((14, 20), (10, 4)), torso=7, objeto="katana:-72")
CARGA = POSES["correr"].con(brazo_a=((64, 24), (148, 24)), brazo_b=((16, 46), (6, 120)), mano_a="puno", mano_b="puno",
                           objeto="katana:-122:a")
ARRODILLADO = DE_PIE.con(pierna_a=((8, 84), (3, -2)), pierna_b=((8, -4), (4, -90)), torso=12,
                         brazo_a=((10, 22), (-4, 52)), brazo_b=((16, 48), (-6, 62)), mano_b="puno", cabeza_baja=10)
ATADO = POSES["de_rodillas"].con(brazo_a=((6, -34), (-30, -30)), brazo_b=((6, -34), (-30, -30)), mano_a="puno",
                                 mano_b="puno", cabeza_baja=14, torso=8)


# ================================================================ utilidades

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, [str(v) for v in valores], dur,
                   f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas) + "</g>")


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.6, dur=0.3):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def entra(dur, dx, dy, t=0.6):
    return transforma("translate", [0, t], [f"{dx} {dy}", "0 0"], dur, LLEGA)


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True, picado=0, fase=0.0):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro, picado=picado))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira, fase)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def suelto(uid, actor, enc, dur):
    return Plano(uid, dur)._actor(0, actor, enc)


def silueta(svg, uid, color="#1a1020", op=1.0, mezcla_=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    k = 1 - mezcla_
    m = " ".join(f"{k if j == 0 else 0} {k if j == 1 else 0} {k if j == 2 else 0} 0 {v * mezcla_:.3f}"
                 for j, v in enumerate(rgb)) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-400" y="-400" width="1900" height="2400" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def sombra(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#0c0812" opacity="{op}"/>'


def cielo(uid, hz, paradas):
    return (esc._grad(f"{uid}cielo", paradas) + r(esc.X0, hz - 4, esc.X1 - esc.X0, H, paradas[-1][1])
            + r(esc.X0, -200, esc.X1 - esc.X0, hz + 204, f"url(#{uid}cielo)"))


def disco(uid, x, y, rad, color="#ffd27a", halo="#ffb04a", op=0.85):
    return atm.brillo(uid + "as", x, y, rad * 3.6, rad * 3.6, halo, op) + f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{color}"/>'


def montes(y, semilla, alto, color, borde=5):
    rnd = random.Random(semilla)
    d, x = f"M {esc.X0} {y} ", esc.X0
    while x < esc.X1:
        w = rnd.randint(190, 320)
        d += (f"Q {x + w * .3} {f(y - rnd.uniform(.3, .6) * alto)} {x + w * .5} {f(y - rnd.uniform(.6, 1) * alto)} "
              f"Q {x + w * .75} {f(y - rnd.uniform(.2, .5) * alto)} {x + w} {f(y - rnd.uniform(0, .25) * alto)} ")
        x += w
    return p_(d + f"L {x} {y + 40} L {esc.X0} {y + 40} Z", color, borde)


_HOJA_ARCE = ("M 0 -26 Q 3 -15 8 -8 Q 15 -13 22 -16 Q 18 -7 16 -2 Q 21 1 27 5 Q 18 6 12 9 Q 12 14 14 19 Q 7 16 2 13 "
              "L 3 28 L -3 28 L -2 13 Q -7 16 -14 19 Q -12 14 -12 9 Q -18 6 -27 5 Q -21 1 -16 -2 Q -18 -7 -22 -16 Q -15 -13 -8 -8 Q -3 -15 0 -26 Z")


def hojas(semilla, n=22, x0=-200, x1=1100, y0=-100, y1=1300, s=(0.8, 1.6), colores=("#e2412c", "#c2262a", "#f0682a"),
          viento=520, per=(2.6, 4.4)):
    """Hojas de arce que caen de lado con el viento; ya van a media caída al empezar."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        d = rnd.uniform(*per)
        fase = rnd.uniform(0, d)
        dx, dy = viento * rnd.uniform(.7, 1.3), rnd.uniform(220, 480)
        tam = rnd.uniform(*s)
        giro = rnd.choice((-1, 1)) * 360
        out += (f'<g transform="translate({f(x - dx / 2)} {f(y - dy / 2)})"><g>'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(d)}s" begin="{f(-fase)}s" '
                f'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines="0.4 0.1 0.6 0.9;0.4 0.1 0.6 0.9" '
                f'values="0 0;{f(dx * .55)} {f(dy * .38)};{f(dx)} {f(dy)}"/>'
                f'<animate attributeName="opacity" dur="{f(d)}s" begin="{f(-fase)}s" repeatCount="indefinite" '
                f'keyTimes="0;0.1;0.9;1" values="0;1;1;0"/>'
                f'<g transform="scale({f(tam)})"><path d="{_HOJA_ARCE}" fill="{rnd.choice(colores)}" stroke="{TINTA}" stroke-width="3">'
                f'<animateTransform attributeName="transform" type="rotate" dur="{f(d * .6)}s" begin="{f(-fase)}s" '
                f'repeatCount="indefinite" values="0;{giro}"/></path></g></g></g>')
    return out


def viento(semilla, n=5, y0=300, y1=900, color="#ffffff", op=0.5, t0=0.0):
    """Trazos de viento que cruzan: un tramo de línea que viaja por su curva."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        y = rnd.uniform(y0, y1)
        d = (f"M -200 {f(y)} C 120 {f(y - 90)} 380 {f(y + 70)} 560 {f(y)} C 700 {f(y - 60)} 640 {f(y - 130)} 590 {f(y - 92)} "
             f"C 560 {f(y - 60)} 620 {f(y - 14)} 760 {f(y - 26)} S 1100 {f(y - 80)} 1250 {f(y - 40)}")
        per = rnd.uniform(2.2, 3.4)
        out += (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{f(rnd.uniform(5, 9))}" stroke-linecap="round" '
                f'opacity="{op}" stroke-dasharray="330 2400" stroke-dashoffset="330">'
                f'<animate attributeName="stroke-dashoffset" dur="{f(per)}s" begin="{f(t0 - per * i / n)}s" repeatCount="indefinite" '
                f'values="330;-2200"/></path>')
    return out


def pampas(semilla, y, n, alto=260, x0=-60, x1=1090, color="#d8dde8", sombra_="#9aa3b8", amp=9, jitter=30):
    """Matas de hierba plateada que se mecen todas hacia el mismo lado, cada una a su compás."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1) + rnd.uniform(-30, 30)
        yy = y + rnd.uniform(-jitter, jitter)
        tallos, plumas = "", ""
        for k in range(6):
            dx = rnd.uniform(-46, 46)
            h = alto * rnd.uniform(.6, 1.1)
            tx, ty = dx * 1.9 + alto * .12, -h
            tallos += f"M {f(dx * .35)} 0 Q {f(dx * .5)} {f(ty * .65)} {f(tx)} {f(ty)} "
            if k % 2 == 0:
                plumas += (f"M {f(tx - 8)} {f(ty + 26)} Q {f(tx - 20)} {f(ty - 24)} {f(tx + 46)} {f(ty - 22)} "
                           f"Q {f(tx + 18)} {f(ty - 4)} {f(tx - 8)} {f(ty + 26)} Z ")
        ancho = max(3.0, alto * .028)
        g = (f'<path d="{tallos}" fill="none" stroke="{sombra_ if i % 3 else color}" stroke-width="{f(ancho)}" stroke-linecap="round"/>'
             f'<path d="{plumas}" fill="{color}" stroke="{sombra_}" stroke-width="{f(ancho * .5)}" stroke-linejoin="round"/>')
        out += (f'<g transform="translate({f(x)} {f(yy)})"><g>'
                + ciclo("skewX", ["0", f(-amp), "0"], rnd.uniform(1.7, 2.6), (x / 700) % 2) + g + "</g></g>")
    return out


def arce(x, base, s, semilla, per=3.0):
    """Arce rojo: tronco torcido y copa de manchas que respira con el viento."""
    rnd = random.Random(semilla)
    tronco = p_("M -34 0 C -10 -130 -40 -220 -90 -300 L -64 -318 C -20 -260 0 -230 4 -210 C 20 -290 60 -330 110 -360 L 126 -338 "
                "C 60 -290 30 -230 36 0 Z", "#3a1c22", 7)
    copa = ""
    for i, col in enumerate(("#8a1622", "#b8262a", "#de3f2a", "#f0682a")):
        for _ in range(11 - i * 2):
            cx, cy = rnd.uniform(-200 + i * 14, 210), rnd.uniform(-520, -300 - i * 26)
            rad = rnd.uniform(44, 82 - i * 8)
            pts = []
            for k in range(14):
                a = k / 14 * math.tau
                rr = rad * (1.0 if k % 2 == 0 else 0.66)
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * .72))
            copa += p_("M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + " Z", col, 4 if i == 0 else 0)
    return (f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{tronco}<g>'
            + ciclo("translate", ["0 0", "10 3", "0 0"], per, semilla % 3) + copa + "</g></g>")


def roca(x, base, ancho, alto, color="#2a1c2a", semilla=1):
    rnd = random.Random(semilla)
    pts = [(x - ancho / 2, base)]
    for i in range(1, 6):
        u = i / 6
        pts.append((x - ancho / 2 + ancho * u, base - alto * (1 - abs(u - .5) * 1.4) * rnd.uniform(.7, 1.15)))
    pts.append((x + ancho / 2, base))
    return p_("M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + " Z", color, 7)


def estandarte(x, y, h, color="#eef0f4", emblema=ROJO, fase=0.0, palo="#3a2418", mongol=False):
    """Bandera vertical (nobori) o cola mongola sobre su asta, con la base en (x, y)."""
    w, lh = h * .24, h * .58
    top = -h

    def d(v):
        if mongol:
            return (f"M 4 {f(top)} L {f(w * 1.7 + v)} {f(top + lh * .12)} L {f(w * 1.0)} {f(top + lh * .3)} "
                    f"L {f(w * 1.6 + v)} {f(top + lh * .55)} L 4 {f(top + lh * .5)} Z")
        return (f"M 4 {f(top)} Q {f(w * .5)} {f(top - v * .6)} {f(w + v * .4)} {f(top + 6)} "
                f"Q {f(w + v)} {f(top + lh * .5)} {f(w + v * .5)} {f(top + lh)} Q {f(w * .5)} {f(top + lh + v)} 4 {f(top + lh)} Z")

    paño = (f'<path d="{d(0)}" fill="{color}" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            f'<animate attributeName="d" dur="1.5s" begin="{f(-fase)}s" repeatCount="indefinite" values="{d(0)};{d(w * .22)};{d(0)}"/></path>')
    marca = (f'<circle cx="{f(w * .55)}" cy="{f(top + lh * (.28 if mongol else .34))}" r="{f(w * .26)}" fill="{emblema}"/>')
    return (f'<g transform="translate({f(x)} {f(y)})">' + p_(f"M 0 0 V {f(top - 14)}", borde=14, color=TINTA)
            + p_(f"M 0 0 V {f(top - 14)}", borde=7, color=palo) + paño + marca + "</g>")


def barco(x, y, s, fase=0.0, color="#3a1e24", vela="#a8442e"):
    """Junco mongol: casco curvo y velas de listones, balanceándose."""
    g = (p_("M -130 -26 Q -150 -54 -168 -70 L -110 -52 H 110 L 176 -84 Q 160 -30 124 6 Q 0 26 -104 6 Z", color, 6)
         + p_("M -100 -30 H 112", borde=6, color="#d9a93a"))
    for dx, h in ((-58, 190), (50, 240)):
        g += p_(f"M {dx} -46 V {-h - 66}", borde=9, color=TINTA)
        g += p_(f"M {dx - 52} {-h - 40} Q {dx} {-h - 62} {dx + 52} {-h - 40} L {dx + 60} -82 Q {dx} -96 {dx - 60} -82 Z", vela, 6)
        for k in range(1, 4):
            yy = -h - 40 + (h - 44) * k / 4
            g += p_(f"M {dx - 56} {f(yy)} Q {dx} {f(yy - 16)} {dx + 56} {f(yy)}", borde=4)
        g += p_(f"M {dx} {-h - 66} l 44 10 l -44 14 Z", ROJO, 4)
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>'
            + ciclo("rotate", ["-2", "2.4", "-2"], 2.8, fase) + g + "</g></g>")


def hueste(semilla, y, n, s, color="#2a1420", x0=-40, x1=1064, marcha=True, lanzas=True):
    """Fila de soldados en silueta con casco puntiagudo, escudo y lanza, que marchan."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1) + rnd.uniform(-14, 14)
        g = ""
        if lanzas:
            g += p_("M 40 40 V -250", borde=9, color=color) + p_("M 28 -246 L 40 -306 L 52 -246 Z", color)
        g += (p_("M -46 120 Q -42 -40 0 -44 Q 44 -40 46 120 Z", color)
              + f'<circle cx="0" cy="-72" r="34" fill="{color}"/>'
              + p_("M -42 -82 Q -30 -116 0 -164 Q 30 -116 42 -82 Z", color)
              + f'<circle cx="-34" cy="2" r="40" fill="{claro(color, .12)}"/><circle cx="-34" cy="2" r="12" fill="{color}"/>')
        mov = ciclo("translate", ["0 0", "0 -14", "0 0"], rnd.uniform(.7, 1.0), rnd.uniform(0, 1)) if marcha else ""
        out += f'<g transform="translate({f(x)} {f(y + rnd.uniform(-8, 8))}) scale({f(s)})"><g>{mov}{g}</g></g>'
    return out


def playa(uid, hz=720, hora="ocaso", barcos=True, niebla_=True, semilla=3):
    cols = {"ocaso": [(0, "#3a2a62"), (0.55, "#d8602e"), (1, "#ffc46a")],
            "humo": [(0, "#241828"), (0.55, "#7a3a38"), (1, "#d8864a")],
            "gris": [(0, "#2c3452"), (0.6, "#7a7892"), (1, "#d8b4a0")]}[hora]
    fondo = cielo(uid, hz, cols) + disco(uid, 760, hz - 190, 82) + montes(hz, semilla, 150, "#4a2a46")
    mar = {"ocaso": "#2e3a6a", "humo": "#2a2440", "gris": "#33486a"}[hora]
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, mar, 7)
    rnd = random.Random(semilla)
    for i in range(16):
        x, y = rnd.uniform(-60, 980), rnd.uniform(hz + 14, hz + 150)
        medio += (f'<g>{ciclo("translate", ["0 0", "26 0", "0 0"], rnd.uniform(2, 3.4), rnd.uniform(0, 2))}'
                  + p_(f"M {f(x)} {f(y)} h {f(rnd.uniform(30, 110))}", borde=5, color="#ffb05a" if i % 3 == 0 else "#7a8ac0") + "</g>")
    if barcos:
        for i, (x, dy, s) in enumerate(((60, 30, .5), (300, 18, .34), (470, 52, .62), (690, 20, .36), (930, 44, .55), (190, 8, .24), (580, 4, .2))):
            medio += barco(x, hz + dy, s, i * .4)
    arena = (f"M {esc.X0} {hz + 170} Q 260 {hz + 120} 520 {hz + 182} T 1180 {hz + 150} V {H + 160} H {esc.X0} Z")
    espuma = (f"M {esc.X0} {hz + 170} Q 260 {hz + 120} 520 {hz + 182} T 1180 {hz + 150}")
    medio += p_(arena, "#8a5e4a" if hora != "gris" else "#8a7a70", 7)
    medio += f'<g>{ciclo("translate", ["0 0", "0 16", "0 0"], 2.3)}{p_(espuma, borde=16, color="#f4e8d8", op=0.9)}</g>'
    if niebla_:
        medio += atm.niebla(uid, semilla + 40, hz + 40, "#e8d8e0", 0.38, 5, 90)
    return esc.Capas(fondo, medio, "")


def castillo(x, base, s, muro="#e8dcc8", teja="#232038", luz="#ffb03a"):
    """Torre japonesa de tres pisos con tejados curvos, sobre base de piedra."""
    out = p_("M -270 0 L -200 -130 H 200 L 270 0 Z", "#54485a", 8)
    out += p_("M -228 -76 H 228 M -250 -36 H 250 M -100 -130 L -130 0 M 90 -130 L 120 0", borde=4, color="#2e2838")
    y = -130
    for w, h in ((180, 116), (136, 104), (94, 92)):
        out += r(-w, y - h, 2 * w, h, muro, 7)
        for k in range(-2, 3):
            out += r(k * w * .36 - 13, y - h + 30, 26, 46, luz, 5)
        t = y - h
        out += p_(f"M {-w - 82} {t - 6} Q {-w - 20} {t + 6} {-w + 14} {t - 62} H {w - 14} Q {w + 20} {t + 6} {w + 82} {t - 6} "
                  f"Q {w} {t + 30} 0 {t + 18} Q {-w} {t + 30} {-w - 82} {t - 6} Z", teja, 8)
        y = t - 44
    out += p_(f"M -96 {y - 14} L 0 {y - 92} L 96 {y - 14} Z", teja, 8)
    out += p_(f"M -28 {y - 86} q -30 -6 -34 -34 M 28 {y - 86} q 30 -6 34 -34", borde=10, color=ORO)
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{out}</g>'


def casa(x, base, s, muro="#c8a878", techo="#6a4a32", luz="#ffd27a"):
    out = r(-150, -150, 300, 150, muro, 7)
    for dx in (-112, 46):
        out += r(dx, -118, 66, 86, luz, 6) + p_(f"M {dx + 33} -118 V -32 M {dx} -75 H {dx + 66}", borde=4)
    out += r(-28, -112, 56, 112, "#3a2418", 6)
    out += p_("M -216 -128 Q -130 -168 -90 -290 H 90 Q 130 -168 216 -128 Q 100 -156 0 -156 Q -100 -156 -216 -128 Z", techo, 8)
    for dx in (-60, -20, 20, 60):
        out += p_(f"M {dx} -282 Q {dx * 1.5} -210 {dx * 2.3} -156", borde=5, color=oscuro(techo, .3))
    out += r(-104, -308, 208, 24, "#4a3020", 6, 10)
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})">{out}</g>'


def farol(uid, x, y, s=1.0, fase=0.0):
    g = (p_("M 0 -70 V -40", borde=6) + p_("M -30 -40 Q -48 0 -30 44 H 30 Q 48 0 30 -40 Z", "#ff8a3a", 6)
         + p_("M -38 -14 H 38 M -40 16 H 40", borde=4) + r(-22, -48, 44, 12, "#2a1820", 4) + r(-22, 40, 44, 12, "#2a1820", 4))
    return (atm.brillo(uid + "fa", x, y, 130 * s, 130 * s, "#ffb04a", 0.6)
            + f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>{ciclo("rotate", ["-6", "6", "-6"], 2.4, fase)}{g}</g></g>')


def aldea(uid, hz=800, hora="tarde"):
    cols = {"tarde": [(0, "#44478a"), (0.55, "#e0765a"), (1, "#ffd28a")],
            "noche": [(0, "#070b24"), (0.6, "#1c2a5a"), (1, "#46588a")]}[hora]
    fondo = cielo(uid, hz, cols)
    fondo += disco(uid, 760, hz - 420, 78, "#fff0c0" if hora == "tarde" else "#eaf0ff", "#ffd07a" if hora == "tarde" else "#8aa8ff")
    fondo += montes(hz, 17, 260, "#4a3460" if hora == "tarde" else "#141c40") + montes(hz + 10, 29, 120, "#35244a" if hora == "tarde" else "#10152e")
    suelo = "#6a5240" if hora == "tarde" else "#232844"
    medio = (r(esc.X0, hz, esc.X1 - esc.X0, H, suelo, 7)
             + casa(120, hz + 56, .96) + casa(900, hz + 40, .9) + casa(520, hz + 6, .46)
             + p_(f"M 440 {hz + 8} Q 490 {hz + 220} 260 {H + 100} H 800 Q 570 {hz + 200} 560 {hz + 8} Z", claro(suelo, .14), 6))
    medio += farol(uid + "a", 250, hz - 120, .9) + farol(uid + "b", 780, hz - 150, .8, 1.1)
    return esc.Capas(fondo, medio, "")


def campo(uid, hz=800, sol=(512, 620)):
    """El campo de hierba plateada con un árbol solitario, al atardecer."""
    fondo = (cielo(uid, hz, [(0, "#2a2a68"), (0.45, "#c0486a"), (0.75, "#f08040"), (1, "#ffd27a")])
             + disco(uid, sol[0], sol[1], 150, "#ffe6a8", "#ffb04a", 0.8) + montes(hz, 61, 180, "#6a3458") + montes(hz + 8, 62, 80, "#4a2a50"))
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#6a6488", 7)
    medio += pampas(5, hz + 40, 20, 90, color="#c8cce0", sombra_="#8a88a8", jitter=20)
    medio += pampas(6, hz + 140, 15, 140, color="#dfe2ee", sombra_="#9a9ab8")
    medio += pampas(7, hz + 270, 11, 200, color="#eef0f8", sombra_="#a8a8c4")
    return esc.Capas(fondo, medio, "")


def nubes(semilla, hz, color, n=4):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, y, s = rnd.uniform(-60, 1000), rnd.uniform(150, hz - 260), rnd.uniform(.7, 1.4)
        out += (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})" opacity="0.6"><g>'
                + transforma("translate", [0, 8], ["0 0", f"{60 + 10 * i} 0"], 8)
                + '<path d="M -150 16 C -130 -14 -90 -18 -60 -8 C -46 -46 34 -50 52 -14 C 90 -30 140 -10 150 16 Z" '
                  f'fill="{color}"/></g></g>')
    return out


def nube_veneno(uid, x, y, s, t0=0.0, semilla=5):
    """Nube verde que brota y crece."""
    rnd = random.Random(semilla)
    g = atm.brillo(uid + f"nv{semilla}", 0, 0, 230, 170, VERDE, 0.7)
    for i in range(11):
        cx, cy, rad = rnd.uniform(-130, 130), rnd.uniform(-60, 60), rnd.uniform(38, 76)
        g += (f'<g>{ciclo("translate", ["0 0", f"{f(rnd.uniform(-20, 20))} {f(rnd.uniform(-30, -10))}", "0 0"], rnd.uniform(1.8, 3), rnd.uniform(0, 2))}'
              f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(rad)}" fill="{rnd.choice(("#5aa832", "#7fd048", "#a8e86a"))}" opacity="0.72"/></g>')
    crece = transforma("scale", [t0, t0 + 1.4], ["0.15", "1"], 9, LLEGA)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{aparece(f"<g>{crece}{g}</g>", t0, 0.5)}</g>'


def durmiente(x, y, s, t, uid, lado=1, p=MONGOL, color="#141420"):
    """Silueta que cabecea y se desploma dormida."""
    pose = DE_PIE.con(cabeza_baja=16, brazo_a=((10, 6), (4, 10)), brazo_b=((10, 6), (4, 10)))
    fig = silueta(figura(p, pose, 0, 0, s, uid, 20 * lado, "neutral", respira=False), uid, color)
    cae = (transforma("rotate", [0, t, t + 1.0], ["0", "0", str(82 * lado)], 9, ARRANCA))
    return f'<g transform="translate({f(x)} {f(y)})"><g>{cae}{fig}</g></g>'


def zetas(x, y, t):
    out = ""
    for i, (dx, dy, tam) in enumerate(((0, 0, 40), (34, -46, 52), (76, -100, 66))):
        out += aparece(f'<text x="{x + dx}" y="{y + dy}" font-family="\'Arial Black\', Arial" font-size="{tam}" '
                       f'fill="#eaffd8" stroke="{TINTA}" stroke-width="7" paint-order="stroke">Z</text>', t + i * .25, .2)
    return out


def tajo(x, y, rad, a0, a1, t, dur=0.3, color="#dff0ff", ancho=56):
    """Arco de acero que se dibuja en `t` y se apaga."""
    p0 = (x + rad * math.cos(math.radians(a0)), y + rad * math.sin(math.radians(a0)))
    p1 = (x + rad * math.cos(math.radians(a1)), y + rad * math.sin(math.radians(a1)))
    d = f"M {f(p0[0])} {f(p0[1])} A {rad} {rad} 0 0 {1 if a1 > a0 else 0} {f(p1[0])} {f(p1[1])}"
    largo = rad * abs(math.radians(a1 - a0))
    out = ""
    for col, g in (("#6aa0e8", ancho), (color, ancho * .55), ("#ffffff", ancho * .2)):
        out += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(g)}" stroke-linecap="round" '
                f'stroke-dasharray="{f(largo)} {f(largo * 2)}" stroke-dashoffset="{f(largo + g)}">'
                f'<animate attributeName="stroke-dashoffset" begin="{f(t)}s" dur="{f(dur)}s" fill="freeze" '
                f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="{f(largo + g)};0"/>'
                f'<animate attributeName="opacity" begin="{f(t + dur + .2)}s" dur="0.6s" fill="freeze" values="1;0.25"/></path>')
    return out


def humo_(uid, x, y, s=1.0, color="#1c121c", per=3.6):
    return atm.humo(uid, x, y, color, 7, 640, per, s * 2.0)


# ================================================================ planos

def S001():
    """Gancho: la cara de Jin, y el filo de una diagonal que la convierte en el Fantasma."""
    uid, dur = "S001", DUR["S001"]
    escena = esc.desenfocar(playa(uid, 940, "humo"), uid, 6)
    base = DE_PIE.con(cabeza_baja=5)
    jin = Actor(JIN, base, Vista(giro=10), "determinacion", borde="#ffb060", luz=-1, parpadeos=(0.6,),
                claves=[(0.1, {}), (1.0, {"pose": base.con(cabeza_baja=9), "expresion": "furia"})])
    gh = Actor(FANTASMA, base.con(cabeza_baja=9), Vista(giro=10), "furia", borde="#ff6a3a", luz=1, respira=True, parpadeos=(2.9,))
    jin.pose, gh.pose = jin.pose, gh.pose
    enc = encuadrar("primer", rig.Esqueleto(JIN, base, jin.vista), x=512, ajuste=0.94, dy=170)
    a = suelto(uid + "j", jin, enc, dur)
    b = suelto(uid + "g", gh, enc, dur)
    # la diagonal barre de derecha a izquierda y deja media cara con la máscara
    corte = transforma("translate", [0, 1.1, 1.75], ["700 0", "700 0", "0 0"], dur, LLEGA)
    mitad = (f'<clipPath id="{uid}corte"><path d="M 590 -200 H 2000 V 1800 H 440 Z">{corte}</path></clipPath>'
             f'<g clip-path="url(#{uid}corte)">{r(esc.X0, -200, 1320, H + 300, "#170a14", op=0.55)}{b}</g>')
    filo = f'<g>{corte}{p_("M 590 -200 L 440 1800", borde=26)}{p_("M 590 -200 L 440 1800", borde=11, color="#ffffff")}</g>'
    cuerpo = anim("translate", [0, 0.5], ["0 90", "0 0"], dur, zoom(a + mitad, 512, 700, [0, 0.55], [0.9, 1.0], dur) + filo)
    return Plano(uid, dur, escena, actores=[(cuerpo, None)],
                 atmosfera=hojas(1, 14, s=(1.1, 2.4), viento=640, per=(1.8, 3.2)) + destello(1.15, "#ffffff", 0.55, 0.35),
                 rotulos=[rotulo("JIN SAKAI", 300, 96, t=0.3, caja=AZUL)],
                 vineta=0.62, foco=(512, 660), t_foto=2.7)


def S002():
    """Contrapicado: tres mongoles en primer término avanzan con la flota detrás."""
    uid, dur = "S002", DUR["S002"]
    escena = playa(uid, 980, "ocaso")
    paso = POSES["caminar"].con(brazo_a=((24, 30), (-10, 70)), mano_a="puno", brazo_b=((20, 14), (10, 60)), mano_b="puno")
    centro = Actor(MONGOL, paso.con(objeto="lanza"), Vista(giro=-6, picado=-14), CRUEL, borde="#ffb04a", luz=1)
    izq = Actor(MONGOL2, paso.con(objeto="sable:-64"), Vista(giro=24, picado=-12), "furia", borde="#ffb04a", fase=.8)
    der = Actor(MONGOL2.con(nombre="mongol3", color="#5a4a36", barba="sombra"), paso.con(objeto="sable:-116"), Vista(giro=-28, picado=-12), "furia", borde="#ffb04a", fase=1.5)
    actores = [(izq, Encuadre(222, 1350, 1.02), entra(dur, -220, 40)), (der, Encuadre(812, 1350, 1.02), entra(dur, 220, 40)),
               (centro, Encuadre(512, 1450, 1.34), entra(dur, 0, 130, 0.5))]
    banderas = estandarte(70, 1060, 560, "#7a1c22", ORO, 0.2, mongol=True) + estandarte(930, 1040, 600, "#7a1c22", ORO, 0.7, mongol=True)
    return Plano(uid, dur, escena, detras=banderas, actores=actores,
                 atmosfera=atm.polvo(22, 34, "#ffd9a0", 700, 1400, 0.8) + viento(2, 3, 340, 520),
                 vineta=0.55, foco=(512, 700), t_foto=1.8)


def S003():
    """Gran general desde arriba: la flota cubre el mar y la hueste llena la arena."""
    uid, dur = "S003", DUR["S003"]
    hz = 600
    fondo = cielo(uid, hz, [(0, "#1c2250"), (0.6, "#b04a52"), (1, "#ffa85a")]) + disco(uid, 200, hz - 120, 66) + montes(hz, 8, 110, "#3a2248") + nubes(3, hz, "#ffb884")
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#28366a", 7)
    rnd = random.Random(31)
    for fila, (y, s, n) in enumerate(((hz + 30, .22, 9), (hz + 82, .32, 7), (hz + 165, .46, 5), (hz + 280, .62, 4))):
        for i in range(n):
            x = 40 + 960 * i / (n - 1) + rnd.uniform(-44, 44) + (fila % 2) * 40
            medio += anim("translate", [0, dur], ["0 -12", f"0 {f(14 * s + 6)}"], dur, barco(x, y + rnd.uniform(-10, 10), s, rnd.uniform(0, 2)), SUAVE)
    arena = f"M {esc.X0} {hz + 350} Q 300 {hz + 290} 620 {hz + 350} T 1180 {hz + 320} V {H + 160} H {esc.X0} Z"
    medio += p_(arena, "#a8704c", 7) + p_(f"M {esc.X0} {hz + 350} Q 300 {hz + 290} 620 {hz + 350} T 1180 {hz + 320}", borde=14, color="#f4e2c8")
    tropas = ""
    for fila, (y, s, n) in enumerate(((hz + 392, .30, 19), (hz + 446, .40, 15), (hz + 520, .52, 12), (hz + 618, .68, 9), (hz + 750, .9, 7), (hz + 900, 1.15, 6))):
        col = ("#7a3a3a", "#642e36", "#502434", "#3e1c30", "#2c142a", "#1c0c20")[fila]
        tropas += anim("translate", [0, dur], [f"0 {-10 - fila * 6}", f"0 {14 + fila * 10}"], dur, hueste(100 + fila, y, n, s, col), SUAVE)
    tropas += "".join(estandarte(x, y, h, "#b3242b", ORO, x / 500, mongol=True) for x, y, h in ((170, hz + 500, 230), (540, hz + 440, 170), (880, hz + 560, 260)))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=tropas,
                 atmosfera=atm.niebla(uid, 33, hz + 30, "#ffd0c0", 0.34, 5, 100) + atm.humo(uid, 930, hz + 300, "#2a1420", 5, 420, 4, 1.4),
                 rotulos=[rotulo("TSUSHIMA · 1274", 300, 80, t=0.35, caja=ROJO)],
                 vineta=0.55, foco=(512, 900), t_foto=2.0)


def S004():
    """Americano de perfil: los samuráis cargan hacia la derecha con las katanas en alto."""
    uid, dur = "S004", DUR["S004"]
    escena = playa(uid, 820, "ocaso", barcos=False, niebla_=False)
    grito = "furia"
    a = Actor(SAMURAI, CARGA, Vista(giro=64), grito, borde="#ffd27a", luz=1, respira=False,
              claves=[(0.25, {}), (0.65, {"pose": CARGA.con(pierna_a=CARGA.pierna_b, pierna_b=CARGA.pierna_a)}),
                      (1.05, {"pose": CARGA}), (1.45, {"pose": CARGA.con(pierna_a=CARGA.pierna_b, pierna_b=CARGA.pierna_a)}),
                      (1.85, {"pose": CARGA}), (2.25, {"pose": CARGA.con(pierna_a=CARGA.pierna_b, pierna_b=CARGA.pierna_a)})])
    otro = CARGA.con(pierna_a=CARGA.pierna_b, pierna_b=CARGA.pierna_a)
    b = Actor(SAMURAI2, otro, Vista(giro=50), grito, borde="#ffd27a", luz=1, respira=False,
              claves=[(0.2, {}), (0.6, {"pose": CARGA}), (1.0, {"pose": otro}), (1.4, {"pose": CARGA}), (1.8, {"pose": otro}), (2.2, {"pose": CARGA})])
    c = Actor(SAMURAI3, CARGA.con(objeto="katana:-62:a"), Vista(giro=56), grito, borde="#ffd27a", luz=1, fase=1.0)
    corre = lambda x0, x1: transforma("translate", [0, dur], [f"{x0} 0", f"{x1} 0"], dur, "0.2 0.3 0.6 1")
    atras = silueta(hueste(41, 940, 8, .95, "#000000", -100, 800, lanzas=True), uid + "h", "#4a2038")
    atras = anim("translate", [0, dur], ["-90 0", "90 0"], dur, atras, SUAVE)
    banderas = "".join(anim("translate", [0, dur], ["-60 0", "60 0"], dur, estandarte(x, 1040, h, "#eef0f4", ROJO, x / 300), SUAVE)
                       for x, h in ((90, 640), (420, 700)))
    return Plano(uid, dur, escena, detras=atras + banderas,
                 actores=[(c, Encuadre(196, 1240, .9), corre(-90, 20)), (b, Encuadre(440, 1330, 1.12), corre(-110, 30)),
                          (a, Encuadre(690, 1420, 1.34), corre(-130, 30))],
                 atmosfera=atm.humo(uid, 120, 1400, "#c89070", 6, 320, 1.6, 2.0) + atm.humo(uid, 600, 1420, "#c89070", 6, 300, 1.4, 2.0)
                 + viento(4, 4, 320, 700, "#fff0d8", 0.6),
                 vineta=0.55, foco=(600, 700), t_foto=1.45)


def S005():
    """General a ras de arena: humo, estandartes que se desploman y siluetas que caen. Sin sangre."""
    uid, dur = "S005", DUR["S005"]
    escena = playa(uid, 660, "humo")
    medio = humo_(uid + "a", 180, 940, 1.2) + humo_(uid + "b", 830, 920, 1.3, "#241420", 4.2) + humo_(uid + "c", 520, 860, .8, "#2c1a26", 3.1)

    def cae(x, y, ang, t, dentro):
        return (f'<g transform="translate({x} {y})"><g>' + transforma("rotate", [0, t, t + 0.9], ["0", "0", str(ang)], dur, ARRANCA)
                + dentro + "</g></g>")

    banderas = (cae(230, 1110, -74, 0.2, estandarte(0, 0, 560, "#eef0f4", ROJO)) + cae(760, 1060, 66, 0.7, estandarte(0, 0, 520, "#eef0f4", ROJO, .5))
                + cae(560, 980, -40, 1.1, estandarte(0, 0, 360, "#d8d0d8", ROJO, .9)) + estandarte(920, 940, 360, "#7a1c22", ORO, .3, mongol=True))
    sil = ""
    for i, (x, y, s, ang, t, giro) in enumerate(((150, 1000, .5, -86, .3, 30), (400, 960, .42, 80, 1.3, -20), (650, 1020, .55, 84, .7, -30),
                                                 (880, 1110, .66, -80, 1.6, 40), (380, 1180, .8, -84, 1.0, 20))):
        fig = silueta(figura(SAMURAI, POSES["manos_arriba"].con(torso=-10, objeto="katana:-50" if i % 2 else ""), 0, 0, s, f"{uid}s{i}", giro, "dolor", respira=False), f"{uid}s{i}", "#1a0c18")
        sil += cae(x, y, ang, t, fig)
    suelo = ""
    casco = (p_("M -70 0 C -74 -90 74 -90 70 0 Z", "#7a2428", 7) + p_("M -96 8 Q 0 -30 96 8 Q 0 30 -96 8 Z", "#5a1820", 7)
             + p_("M 0 -62 C -16 -90 -54 -100 -50 -140 M 0 -62 C 16 -90 54 -100 50 -140", borde=13, color=ORO))
    suelo += f'<g transform="translate(720 1220) rotate(16)">{casco}</g>'
    for x, y, a in ((180, 1230, 12), (540, 1150, -20), (880, 1000, 8)):
        suelo += f'<g transform="translate({x} {y}) rotate({a})">' + p_("M 0 0 L 30 -150", borde=9, color="#3a2418") + p_("M 30 -150 l -12 -20 M 30 -150 l 20 -12", borde=7, color="#e8d8c8") + "</g>"
    flechas = "".join(f'<g transform="translate({x} {y})"><g>{transforma("translate", [t, t + .28], ["-520 -640", "0 0"], dur, ARRANCA)}'
                      + aparece(p_("M -84 -104 L 0 0", borde=9, color="#2a1418") + p_("M -84 -104 l -4 -26 M -84 -104 l -26 -2", borde=7, color="#e8d8c8"), t, .05)
                      + "</g></g>" for x, y, t in ((300, 1120, .1), (610, 1200, .5), (460, 1060, 1.0), (800, 960, 1.5), (110, 1110, 1.3)))
    return Plano(uid, dur, escena, detras=medio + banderas + sil + suelo + flechas,
                 atmosfera=atm.niebla(uid, 51, 1100, "#c8a8a8", 0.4, 6, 110) + atm.polvo(52, 40, "#ffb070", 500, 1300, 0.8)
                 + viento(6, 3, 360, 640, "#e8d0c8", 0.4),
                 vineta=0.66, foco=(512, 960), t_foto=1.15)


def S006():
    """Medio: Jin, el único en pie, apoyado en la katana; levanta la vista hacia su tío."""
    uid, dur = "S006", DUR["S006"]
    escena = playa(uid, 760, "gris", barcos=True)
    base = POSES["de_pie"].con(brazo_a=((16, 6), (10, 10)), brazo_b=((14, 24), (8, 40)), mano_b="puno", mano_a="puno",
                               torso=12, cabeza_baja=16, objeto="katana:96")
    alza = base.con(torso=2, cabeza_baja=2, cabeza_giro=22)
    jin = Actor(JIN, base, Vista(giro=14), "tristeza", borde="#ffd0a0", luz=1, parpadeos=(0.7,),
                claves=[(0.6, {}), (1.5, {"pose": base.con(torso=4, cabeza_baja=2), "expresion": "determinacion"}),
                        (1.9, {}), (2.5, {"pose": alza, "expresion": "miedo", "mirada": (0.8, 0)})])
    enc = encuadrar("medio", rig.Esqueleto(JIN, base.con(torso=4, cabeza_baja=2), jin.vista), x=470, ajuste=0.93, dy=60)
    detras = (estandarte(130, 1090, 500, "#eef0f4", ROJO) + estandarte(880, 1000, 420, "#d8d0d8", ROJO, .6)
              + humo_(uid + "a", 140, 1000, 1.0, "#2a2030") + humo_(uid + "b", 900, 900, 1.1, "#2a2030", 4.4))
    return Plano(uid, dur, escena, detras=detras, actores=[(jin, enc, entra(dur, 0, 90))],
                 atmosfera=atm.niebla(uid, 61, 1200, "#d8c8d0", 0.45, 6, 100) + hojas(62, 9, s=(.8, 1.6), viento=600)
                 + viento(63, 3, 360, 700),
                 vineta=0.6, foco=(512, 680), t_foto=3.0)


def S007():
    """Contrapicado: Shimura de rodillas y atado; detrás y arriba, Khotun Khan sonríe."""
    uid, dur = "S007", DUR["S007"]
    escena = playa(uid, 960, "humo")
    khan = Actor(KHAN, POSES["brazos_cruzados"].con(cabeza_baja=12), Vista(giro=-12, picado=-14), CRUEL, (-.2, .5), borde="#ff8a3a", luz=1,
                 claves=[(1.1, {}), (1.9, {"pose": POSES["brazos_cruzados"].con(cabeza_baja=14, cabeza_ladeo=9), "mirada": (-.6, .6)})])
    sh = Actor(SHIMURA, ATADO, Vista(giro=24), "furia", (.3, -.4), borde="#ffd27a", luz=-1, parpadeos=(1.8,),
               claves=[(1.6, {}), (2.4, {"pose": ATADO.con(cabeza_baja=4, cabeza_giro=16), "mirada": (.7, -.6)})])
    enc_s = Encuadre(312, 1330, 1.04)
    cuerda = ""
    esq = rig.Esqueleto(SHIMURA, ATADO, sh.vista)
    px, py = enc_s.punto(esq.marca("pecho"))
    for dy, hundo in ((-24, 26), (34, 30)):
        d = f"M {f(px - 96)} {f(py + dy)} Q {f(px)} {f(py + dy + hundo)} {f(px + 100)} {f(py + dy - 6)}"
        cuerda += p_(d, borde=24) + p_(d, borde=13, color="#d8b878")
    lanzas = "".join(f'<g transform="translate({x} 1180) rotate({a})">{p_("M 0 0 V -720", borde=16)}{p_("M 0 0 V -720", borde=8, color="#6a4428")}'
                     f'{p_("M -26 -716 Q 0 -850 26 -716 Z", ACERO, 6)}</g>' for x, a in ((110, -12), (930, 9)))
    return Plano(uid, dur, escena, detras=lanzas + estandarte(540, 1040, 800, "#7a1c22", ORO, .4, mongol=True),
                 actores=[(khan, Encuadre(668, 1290, 1.16), entra(dur, 90, -40)),
                          (sh, enc_s, entra(dur, -60, 40))],
                 delante=anim("translate", [0, .6], ["-60 40", "0 0"], dur, cuerda),
                 atmosfera=atm.niebla(uid, 71, 1340, "#d8a890", 0.4, 5) + hojas(72, 8, viento=420),
                 rotulos=[rotulo("KHOTUN KHAN", 290, 80, t=1.0, caja=ROJO)],
                 vineta=0.6, foco=(600, 620), t_foto=2.7)


def S008():
    """General: Jin corre de frente por el puente hacia el Khan, que espera sin moverse."""
    uid, dur = "S008", DUR["S008"]
    hz = 800
    fondo = (cielo(uid, hz, [(0, "#28306a"), (0.55, "#d86a3a"), (1, "#ffc46a")]) + disco(uid, 760, hz - 260, 100)
             + montes(hz, 81, 300, "#4a2a50") + montes(hz + 10, 82, 120, "#3a1e3c") + nubes(8, hz, "#ffb884"))
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#2a3460", 7)
    medio += arce(30, hz + 40, .85, 4) + arce(1000, hz + 30, .8, 9)
    # el puente
    medio += p_(f"M {esc.X0} 1010 H 1180 V 1090 H {esc.X0} Z", "#7a4a30", 8)
    for x in range(-100, 1200, 120):
        medio += p_(f"M {x} 1014 V 1088", borde=5, color="#4a2a1a")
    for x in (60, 330, 700, 960):
        medio += r(x - 26, 1088, 52, 500, "#4a2a1c", 7)
    baranda = p_(f"M {esc.X0} 940 H 1180", borde=28) + p_(f"M {esc.X0} 940 H 1180", borde=14, color="#b3342b")
    for x in range(-60, 1200, 210):
        baranda += r(x - 14, 930, 28, 90, "#b3342b", 6) + f'<circle cx="{x}" cy="926" r="18" fill="{ORO}" stroke="{TINTA}" stroke-width="5"/>'
    jin = Actor(JIN, CARGA, Vista(giro=64), "furia", borde="#ffd27a", luz=1, respira=False,
                claves=[(0.2, {}), (0.5, {"pose": CARGA.con(pierna_a=CARGA.pierna_b, pierna_b=CARGA.pierna_a)}), (0.8, {"pose": CARGA}),
                        (1.1, {"pose": CARGA.con(pierna_a=CARGA.pierna_b, pierna_b=CARGA.pierna_a)}), (1.4, {"pose": CARGA}),
                        (1.7, {"pose": CARGA.con(pierna_a=CARGA.pierna_b, pierna_b=CARGA.pierna_a)}), (2.0, {"pose": CARGA})])
    khan = Actor(KHAN, FIRME.con(objeto="sable:100"), Vista(giro=-46), CRUEL, borde="#ffb04a", luz=1)
    estela = "".join(p_(f"M {60 + i * 20} {y} h {150 - i * 10}", borde=9, color="#fff2dc", op=0.7) for i, y in enumerate((760, 850, 930)))
    estela = anim("translate", [0, dur], ["-100 0", "190 0"], dur, estela, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=estela + sombra(790, 1052, 130),
                 actores=[(khan, Encuadre(786, 1050, .84)),
                          (jin, Encuadre(232, 1056, .8), transforma("translate", [0, dur], ["-150 0", "170 0"], dur, "0.3 0.2 0.6 0.9"))],
                 delante=anim("translate", [0, dur], ["0 0", "0 0"], dur, ""),
                 atmosfera=baranda_frente(baranda) + hojas(83, 16, viento=-560) + viento(84, 3, 400, 700),
                 vineta=0.55, foco=(560, 850), t_foto=1.7)


def baranda_frente(b):
    return f'<g transform="translate(0 130)">{b}</g>'


def S009():
    """Picado: Jin, herido sin sangre, cae del puente al agua oscura; la katana se le escapa."""
    uid, dur = "S009", DUR["S009"]
    fondo = esc._grad(f"{uid}agua", [(0, "#24345e"), (0.6, "#101c3c"), (1, "#070c20")]) + r(esc.X0, -200, 1320, H + 300, f"url(#{uid}agua)")
    rnd = random.Random(91)
    for i in range(26):
        x, y = rnd.uniform(-60, 1000), rnd.uniform(430, 1450)
        fondo += (f'<g>{ciclo("translate", ["0 0", "34 0", "0 0"], rnd.uniform(1.8, 3), rnd.uniform(0, 2))}'
                  + p_(f"M {f(x)} {f(y)} q 40 -14 90 0", borde=6, color="#5a76b8", op=0.55) + "</g>")
    puente = (p_("M -140 -200 H 1180 V 300 L -140 420 Z", "#6a3e28", 9)
              + "".join(p_(f"M {x} -200 L {x - 30} {f(412 - (x + 140) * .091)}", borde=6, color="#3e2216") for x in range(-60, 1200, 130))
              + p_("M -140 420 L 1180 300", borde=40) + p_("M -140 420 L 1180 300", borde=22, color="#b3342b")
              + p_("M 340 376 L 380 240 M 470 364 L 430 250", borde=20, color="#b3342b"))
    khan = figura(KHAN, FIRME.con(objeto="sable:30", cabeza_baja=20), 735, 530, .6, uid + "k", -30, CRUEL, respira=False, picado=24)
    khan = silueta(khan, uid + "k", "#0e0a18")
    puente = (r(esc.X0, -200, 1320, 420, "#4a2a1c") + f'<g transform="translate(0 130)">{puente}</g>'
              + "".join(r(x, 420 - (x + 140) * .091, 22, 130, "#b3342b", 6) for x in (60, 190, 320, 450, 580))
              + p_("M -140 440 L 660 368", borde=30) + p_("M -140 440 L 660 368", borde=16, color="#b3342b"))
    pose = POSES["manos_arriba"].con(brazo_a=((100, 30), (130, 40)), brazo_b=((74, 40), (90, 60)), torso=-18, cabeza_baja=-4,
                                     pierna_a=((24, 40), (10, -20)), pierna_b=((16, 62), (6, 10)))
    jin = Actor(JIN, pose, Vista(giro=-10, picado=30), "dolor", borde="#8ab0ff", luz=-1, parpadeos=(), respira=False,
                claves=[(0.4, {}), (1.6, {"pose": pose.con(brazo_a=((76, 40), (150, 40)), brazo_b=((110, 30), (128, 40)), torso=-28)})])
    cae = (f'<g transform="translate(500 850)"><g>' + transforma("translate", [0, dur], ["0 -170", "0 110"], dur, "0.4 0.2 0.7 0.9")
           + "<g>" + transforma("rotate", [0, dur], ["-8", "-42"], dur, SUAVE)
           + "<g>" + transforma("scale", [0, dur], ["1.08", "0.9"], dur, SUAVE)
           + f'<g transform="translate(-500 -850)">{suelto(uid + "j", jin, Encuadre(500, 1190, .98), dur)}</g></g></g></g></g>')
    katana = (f'<g transform="translate(230 720)"><g>' + transforma("translate", [0, dur], ["-20 40", "-70 300"], dur, SUAVE)
              + "<g>" + transforma("rotate", [0, dur], ["-20", "-250"], dur, SUAVE)
              + escribir([_espada(-100, 0, 0, 1.0, 6)]) + "</g></g></g>")
    salpica = ""
    for i in range(22):
        a = math.radians(rnd.uniform(200, 340))
        d = rnd.uniform(150, 330)
        t = 2.0 + rnd.uniform(0, .25)
        salpica += (f'<circle cx="512" cy="1150" r="{f(rnd.uniform(8, 20))}" fill="#cfe4ff" stroke="{TINTA}" stroke-width="3" opacity="0">'
                    f'<set attributeName="opacity" to="1" begin="{f(t)}s" fill="freeze"/>'
                    f'<animate attributeName="cx" begin="{f(t)}s" dur="0.6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="512;{f(512 + d * math.cos(a))}"/>'
                    f'<animate attributeName="cy" begin="{f(t)}s" dur="0.6s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="1150;{f(1150 + d * math.sin(a))}"/></circle>')
    anillos = "".join(f'<ellipse cx="512" cy="1190" rx="40" ry="12" fill="none" stroke="#a8c8ff" stroke-width="10" opacity="0">'
                      f'<set attributeName="opacity" to="0.8" begin="{f(2 + i * .2)}s" fill="freeze"/>'
                      f'<animate attributeName="rx" begin="{f(2 + i * .2)}s" dur="1.1s" fill="freeze" values="40;{360 + i * 40}"/>'
                      f'<animate attributeName="ry" begin="{f(2 + i * .2)}s" dur="1.1s" fill="freeze" values="12;{100 + i * 14}"/>'
                      f'<animate attributeName="opacity" begin="{f(2.1 + i * .2)}s" dur="1s" fill="freeze" values="0.8;0"/></ellipse>' for i in range(3))
    rayas = "".join(p_(f"M {x} {y} v {l}", borde=9, color="#dfeaff", op=0.5) for x, y, l in ((200, 420, 190), (820, 520, 240), (320, 470, 120), (720, 430, 150), (880, 850, 150), (140, 900, 170)))
    rayas = anim("translate", [0, dur], ["0 90", "0 -140"], dur, rayas, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=anillos + puente + khan + rayas, actores=[(cae + katana, None)],
                 delante=salpica, atmosfera=hojas(92, 9, viento=260, y0=400) + destello(0.05, "#ffffff", 0.7, 0.4),
                 vineta=0.66, foco=(512, 800), t_foto=1.7)


def S010():
    """Gran general de noche: la silueta del Fantasma, agazapada en un tejado contra la luna; se le encienden los ojos."""
    uid, dur = "S010", DUR["S010"]
    hz = 1020
    fondo = (cielo(uid, hz, [(0, "#04071c"), (0.6, "#14255a"), (1, "#3a5a8a")]) + disco(uid, 512, 600, 250, "#eaf2ff", "#8ab0ff", 0.75)
             + '<circle cx="430" cy="520" r="46" fill="#cfdcf4"/><circle cx="600" cy="660" r="66" fill="#cfdcf4"/><circle cx="560" cy="480" r="24" fill="#cfdcf4"/>'
             + "".join(f'<circle cx="{(i * 197) % 960 + 30}" cy="{(i * 113) % 520 + 90}" r="{2 + i % 3}" fill="#dfe8ff">'
                       f'<animate attributeName="opacity" dur="{1.4 + i % 4 * .4}s" repeatCount="indefinite" values="1;0.2;1"/></circle>' for i in range(30))
             + montes(hz, 101, 220, "#0c1434"))
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#070b1c", 0) + castillo(130, hz + 30, .46, "#1a2244", "#070a1c", "#ffb04a") + arce(950, hz + 90, .8, 2)
    tejado = (p_("M -140 1090 Q 200 1060 330 900 H 700 Q 830 1060 1180 1090 V 1600 H -140 Z", "#0b0d22", 9)
              + "".join(p_(f"M {x} 915 Q {x + (x - 512) * .5} 1080 {x + (x - 512) * 1.1} 1300", borde=7, color="#1c2448") for x in range(370, 690, 62))
              + p_("M 300 898 H 730", borde=40) + p_("M 300 898 H 730", borde=22, color="#232c55"))
    agazapado = DE_PIE.con(pierna_a=((26, 74), (10, -52)), pierna_b=((22, 70), (8, -58)), torso=30, cabeza_baja=-8,
                           brazo_a=((20, 50), (6, 40)), brazo_b=((36, -10), (60, 20)), mano_a="abierta", mano_b="puno", objeto="katana:-18")
    fig = figura(FANTASMA, agazapado, 500, 900, .86, uid + "f", 24, "furia")
    fig = silueta(fig, uid + "f", "#05060f", 1, 0.9)
    esq = rig.Esqueleto(FANTASMA, agazapado, Vista(giro=24))
    cx, cy, ce, _ = esq.proy(esq.cabeza3)
    ex, ey = 500 + (cx + 38 * ce) * .86, 900 + (cy + 4 * ce) * .86
    ojos = "".join(atm.brillo(uid + f"o{i}", ex + dx, ey, 34, 22, "#ffffff", 0.95)
                   + f'<ellipse cx="{f(ex + dx)}" cy="{f(ey)}" rx="11" ry="4.5" fill="#ffffff"/>' for i, dx in enumerate((-24, 22)))
    capa_ = (f'<path fill="#05060f">' + f'<animate attributeName="d" dur="1.4s" repeatCount="indefinite" values="'
             "M 450 640 C 370 620 300 690 190 660 C 260 720 300 790 450 780 Z;M 450 640 C 370 660 290 640 200 720 C 280 740 320 800 450 780 Z;M 450 640 C 370 620 300 690 190 660 C 260 720 300 790 450 780 Z"
             '"/></path>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=tejado, actores=[(anim("translate", [0, .7], ["0 -60", "0 0"], dur, aparece(capa_ + fig, 0.0, .5)), None)],
                 delante=aparece(ojos, 1.2, .2),
                 atmosfera=viento(102, 5, 360, 820, "#cfe0ff", 0.5) + hojas(103, 10, viento=-520, colores=("#5a1a30", "#7a2438"))
                 + atm.niebla(uid, 104, 1280, "#5a78b0", 0.4, 6, 90),
                 vineta=0.5, foco=(512, 700), t_foto=2.2)


def S011():
    """El guardia mongol mira al frente sin enterarse; a su espalda, el Fantasma sale de la sombra."""
    uid, dur = "S011", DUR["S011"]
    fondo = cielo(uid, 940, [(0, "#05081e"), (0.7, "#182a58"), (1, "#2e4470")]) + disco(uid, 170, 330, 56, "#dfe8ff", "#7a98e8", 0.7) + montes(940, 111, 220, "#0a1030")
    medio = r(esc.X0, 940, 1320, H, "#0c1026", 7)
    for x in range(-100, 1200, 96):
        medio += p_(f"M {x} 1010 V 560 L {x + 40} 510 L {x + 80} 560 V 1010 Z", "#111736", 6)
    medio += r(830, 690, 22, 320, "#2a1a20", 5) + atm.brillo(uid + "an", 840, 650, 230, 230, "#ff9a3a", 0.7)
    medio += f'<g transform="translate(840 690)"><g>{ciclo("scale", ["1 1", "0.85 1.2", "1.05 0.9", "1 1"], .6)}{p_("M -34 0 Q -44 -52 -8 -92 Q -6 -52 14 -66 Q 22 -40 34 -34 Q 40 -8 24 0 Z", "#ff8a22", 6)}{p_("M -16 0 Q -20 -30 0 -52 Q 6 -28 18 -20 Q 18 -6 12 0 Z", "#ffd23f")}</g></g>'
    sigilo = DE_PIE.con(brazo_b=((70, 10), (150, -10)), mano_b="puno", brazo_a=((14, 40), (-30, 80)), mano_a="abierta",
                        cabeza_baja=12, torso=14, objeto="katana:-112")
    fan = Actor(FANTASMA, sigilo, Vista(giro=-14), "furia", (-.3, .3), borde="#8ab0ff", luz=1, parpadeos=(), penumbra=0.12,
                claves=[(0.9, {}), (1.8, {"pose": sigilo.con(torso=20, cabeza_baja=16)})])
    mong = Actor(MONGOL, DE_PIE.con(objeto="lanza", brazo_b=((24, 30), (6, 80)), mano_b="puno"), Vista(giro=-30), "neutral", (-.6, 0), borde="#ffa04a", luz=-1,
                 claves=[(1.5, {}), (2.2, {"mirada": (.8, 0), "expresion": "sorpresa"})])
    e_f = Encuadre(610, 1300, 1.12)
    sombra_fan = f'<g>{transforma("translate", [0, 0.3, 1.9], ["160 20", "140 20", "-40 0"], dur, SUAVE)}{aparece(suelto(uid + "f", fan, e_f, dur), 0.15, 1.0)}</g>'
    esq = rig.Esqueleto(FANTASMA, sigilo, fan.vista)
    cx, cy = e_f.punto(esq.marca("ojos"))
    ojos = (f'<g>{transforma("translate", [0, 0.3, 1.9], ["160 20", "140 20", "-40 0"], dur, SUAVE)}'
            + aparece(atm.brillo(uid + "oj", cx - 6, cy, 120, 44, "#cfe0ff", 0.4), 1.0, .4) + "</g>")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(sombra_fan, None), (mong, Encuadre(352, 1470, 1.34))],
                 delante=ojos,
                 atmosfera=atm.niebla(uid, 112, 1300, "#4a68a8", 0.5, 6, 80) + viento(113, 3, 380, 620, "#a8c0f0", 0.4)
                 + hojas(114, 8, viento=-400, colores=("#4a1830", "#6a2236"))
                 + aparece(r(0, 0, W, H, "#02030c"), dur - .5, .45, .75),
                 vineta=0.62, foco=(620, 700), t_foto=2.0)


def S012():
    """El Fantasma junto a su tío ya libre; detrás, la aldea celebra."""
    uid, dur = "S012", DUR["S012"]
    escena = aldea(uid, 820, "tarde")
    vivas = POSES["manos_arriba"]
    gente = ""
    for i, (p, x, y, s, g) in enumerate(((ALDEANO, 150, 1010, .52, 14), (ALDEANA, 300, 960, .46, 8), (ABUELO, 730, 960, .46, -8), (ALDEANA.con(color="#4a7a62"), 884, 1020, .53, -14))):
        sube = f'<g>{ciclo("translate", ["0 0", "0 -30", "0 0"], .8 + i * .1, i * .3)}{figura(p, vivas, x, y, s, f"{uid}g{i}", g, "feliz")}</g>'
        gente += aparece(sube, 1.0 + i * .2, .3)
    jin = Actor(FANTASMA, FIRME.con(objeto="katana:100"), Vista(giro=24), "determinacion", borde="#ffd27a", luz=1,
                claves=[(0.5, {}), (1.2, {"pose": FIRME.con(cabeza_giro=16, objeto="katana:100")})])
    atado = DE_PIE.con(brazo_a=((10, 20), (-30, 78)), brazo_b=((10, 20), (-30, 78)), mano_a="puno", mano_b="puno", cabeza_baja=12)
    libre = DE_PIE.con(brazo_a=((40, 16), (50, 40)), brazo_b=((40, 16), (50, 40)), mano_a="abierta", mano_b="abierta", cabeza_giro=-10)
    sh = Actor(SHIMURA, atado, Vista(giro=-22), "tristeza", borde="#ffd27a", luz=-1, parpadeos=(2.4,),
               claves=[(0.7, {}), (1.25, {"pose": libre, "expresion": "sorpresa"}), (2.4, {"pose": DE_PIE.con(cabeza_giro=-14), "expresion": "neutral"})])
    e_s = Encuadre(690, 1340, 1.02)
    esq = rig.Esqueleto(SHIMURA, atado, sh.vista)
    mx, my = e_s.punto(esq.marca("mano_b"))
    soga = ""
    for i, (dx, ang) in enumerate(((-70, -120), (50, 100))):
        soga += (f'<g transform="translate({f(mx - 30 + dx * .4)} {f(my)})"><g>' + transforma("translate", [0, 0.75, 1.5], ["0 0", "0 0", f"{dx * 2} {f(1330 - my)}"], dur, ARRANCA)
                 + "<g>" + transforma("rotate", [0, 0.75, 1.5], ["0", "0", str(ang)], dur, SUAVE)
                 + p_("M -50 -8 Q 0 24 50 -4", borde=24) + p_("M -50 -8 Q 0 24 50 -4", borde=13, color="#d8b878") + "</g></g></g>")
    return Plano(uid, dur, escena, detras=gente + sombra(330, 1340, 160) + sombra(690, 1340, 170),
                 actores=[(jin, Encuadre(330, 1340, 1.02), entra(dur, -90, 0)), (sh, e_s, entra(dur, 90, 0))],
                 delante=soga + tajo(mx - 40, my - 40, 150, 200, 40, 0.55, 0.22, ancho=34),
                 atmosfera=hojas(121, 14, viento=520) + atm.polvo(122, 24, "#ffe0a0", 500, 1300, 0.8) + destello(0.7, "#ffffff", 0.45, 0.3),
                 vineta=0.52, foco=(512, 760), t_foto=2.8)


def S013():
    """Contrapicado desde la espalda del pueblo: el Fantasma en lo alto, contra la luna."""
    uid, dur = "S013", DUR["S013"]
    escena = aldea(uid, 1010, "noche")
    luna = disco(uid + "l", 512, 540, 210, "#e8efff", "#8aa8ff", 0.8)
    tejado = (p_("M 180 1120 Q 330 1040 360 880 H 664 Q 694 1040 844 1120 Z", "#1a1428", 9)
              + p_("M 340 882 H 684", borde=36) + p_("M 340 882 H 684", borde=20, color="#4a3048"))
    base = FIRME.con(objeto="katana:104", cabeza_baja=8)
    fan = Actor(FANTASMA, base, Vista(giro=8, picado=-18), "determinacion", (0, .5), borde="#bfd4ff", luz=1,
                claves=[(0.5, {}), (1.3, {"pose": base.con(cabeza_baja=16, cabeza_ladeo=5), "mirada": (0, .8)})])
    capa_ = ('<path fill="#2a1020" stroke="#0f0e26" stroke-width="9" stroke-linejoin="round">'
             '<animate attributeName="d" dur="1.5s" repeatCount="indefinite" values="'
             "M 450 540 L 560 540 C 660 620 760 640 880 620 C 800 720 700 800 560 850 L 430 850 Z;"
             "M 450 540 L 560 540 C 650 660 780 600 896 690 C 780 730 700 840 560 850 L 430 850 Z;"
             "M 450 540 L 560 540 C 660 620 760 640 880 620 C 800 720 700 800 560 850 L 430 850 Z"
             '"/></path>')
    gente = ""
    arriba = POSES["suplicar"].con(cabeza_baja=-18)
    for i, (p, x, s, g, pose) in enumerate(((ALDEANO, 148, 1.06, 152, DE_PIE.con(cabeza_baja=-18)), (ALDEANA, 388, .84, 170, arriba), (ALDEANA.con(color="#4a7a62", nombre="al2"), 660, .84, 190, DE_PIE.con(cabeza_baja=-16)),
                                           (ABUELO, 892, 1.04, 208, DE_PIE.con(brazo_a=((40, 40), (110, 20)), mano_a="senala", cabeza_baja=-18)))):
        fig = figura(p, pose, x, 1650 if i in (0, 3) else 1570, s, f"{uid}g{i}", g, "neutral", fase=i * .6)
        fig = f'<g>{transforma("translate", [0, .5 + i * .12], ["0 140", "0 0"], dur, LLEGA)}{silueta(fig, uid + str(i), "#0d0a1e", 1, 0.72)}</g>'
        gente += fig
    return Plano(uid, dur, escena, detras=luna + tejado + capa_,
                 actores=[(fan, Encuadre(512, 886, .66), entra(dur, 0, -50))], delante=gente,
                 atmosfera=viento(131, 4, 640, 900, "#cfe0ff", 0.45) + hojas(132, 12, viento=-480, colores=("#8a2238", "#b83044"))
                 + atm.polvo(133, 26, "#ffd890", 800, 1300, 0.9),
                 rotulos=[rotulo("EL FANTASMA", 290, 90, t=0.9, caja="#e8ecf6", color="#ffffff")],
                 vineta=0.58, foco=(512, 660), t_foto=1.9)


def S014():
    """Sobre el hombro de Jin: Shimura, severo y dolido, niega con la cabeza."""
    uid, dur = "S014", DUR["S014"]
    escena = esc.desenfocar(aldea(uid, 900, "tarde"), uid, 8)
    base = DE_PIE.con(cabeza_baja=8)
    sh = Actor(SHIMURA, base, Vista(giro=-14), "furia", (-.3, 0), borde="#ffb060", luz=-1, parpadeos=(1.6, 3.4),
               claves=[(0.5, {}), (1.2, {"pose": base.con(cabeza_giro=-15)}), (1.7, {"pose": base.con(cabeza_giro=13)}),
                       (2.2, {"pose": base.con(cabeza_giro=-6)}), (2.7, {"pose": base.con(cabeza_baja=16), "expresion": "tristeza", "mirada": (-.4, .5)})])
    enc = encuadrar("primer", sh.esqueleto(dict(pose=base, expresion="furia", mirada=(0, 0))), x=604, ajuste=0.82, dy=120)
    hombro = figura(FANTASMA, DE_PIE.con(cabeza_baja=14), 150, 2000, 2.06, uid + "j", 152, "neutral", luz=1)
    hombro = silueta(hombro, uid + "j", "#160e22", 1, 0.45)
    hombro = f'<g>{transforma("translate", [0, .7], ["-140 60", "0 0"], dur, LLEGA)}{hombro}</g>'
    return Plano(uid, dur, escena, actores=[(sh, enc, entra(dur, 80, 30))], delante=hombro,
                 atmosfera=hojas(141, 11, s=(1.0, 2.2), viento=560) + viento(142, 3, 320, 600),
                 vineta=0.66, foco=(580, 640), t_foto=3.5)


def S015():
    """Detalle: la mano del Fantasma vuelca un frasco de veneno en la tinaja; el humo verde sube hacia su máscara."""
    uid, dur = "S015", DUR["S015"]
    fondo = r(esc.X0, -200, 1320, H + 300, "#0c0c20") + atm.brillo(uid + "v", 512, 1000, 560, 560, "#3a8a3a", 0.55)
    for x in range(-60, 1100, 190):
        fondo += r(x, -200, 30, H + 300, "#171430", 6)
    fondo += p_("M -140 760 H 1180", borde=34) + p_("M -140 760 H 1180", borde=20, color="#2a2244")
    base = DE_PIE.con(cabeza_baja=14, torso=6)
    fan = Actor(FANTASMA, base, Vista(giro=-8, picado=8), "determinacion", (-.2, .8), borde=VERDE, luz=1, parpadeos=(1.7,),
                claves=[(1.2, {}), (2.0, {"pose": base.con(cabeza_baja=19, cabeza_ladeo=-6)})])
    enc = encuadrar("primer", rig.Esqueleto(FANTASMA, base, fan.vista), x=390, ajuste=0.58, dy=10)
    boca = (512, 1010)
    tinaja = (p_("M 340 1020 C 190 1090 200 1340 330 1440 H 694 C 824 1340 834 1090 684 1020 Z", "#6a4636", 11)
              + p_("M 262 1150 Q 512 1220 762 1150 M 268 1300 Q 512 1370 756 1300", borde=26, color="#3a241c")
              + f'<ellipse cx="512" cy="1018" rx="184" ry="52" fill="#8a5e46" stroke="{TINTA}" stroke-width="11"/>'
              + f'<ellipse cx="512" cy="1022" rx="148" ry="36" fill="#1c3a20" stroke="{TINTA}" stroke-width="7"/>'
              + aparece(f'<ellipse cx="512" cy="1022" rx="142" ry="32" fill="{VERDE}"/>', 0.9, 1.6, .85))
    # el frasco y la mano que lo vuelca
    frasco = (p_("M -46 -20 C -86 10 -86 110 -40 140 H 40 C 86 110 86 10 46 -20 L 26 -40 V -86 H -26 V -40 Z", "#dfeee8", 9)
              + p_("M -62 40 C -66 96 -46 122 -32 128 H 32 C 46 122 66 96 62 40 Z", VERDE)
              + p_("M -34 -10 Q -60 30 -54 80", borde=9, color="#ffffff") + r(-34, -104, 68, 22, CUERO, 7, 6))
    brazo = union([((0, 320), 80, (0, 116), 54)], "#2b2d3a", 7)
    puno = manos.mano("puno", (4, 116), math.radians(-92), 1, 2.1, "#35303c", 6, "#201c28")
    mano_ = escribir([G(brazo, puno)])
    vuelca = transforma("rotate", [0, 0.2, 0.9], ["-10", "-10", "-112"], dur, SUAVE)
    grupo = (f'<g transform="translate(650 850)"><g>{entra(dur, 200, -60, .5)}<g>{vuelca}{frasco}{mano_}</g></g></g>')
    chorro = (f'<path d="M 556 872 C 520 890 506 940 510 1016" fill="none" stroke="{TINTA}" stroke-width="30" stroke-linecap="round" stroke-dasharray="200" stroke-dashoffset="200">'
              f'<animate attributeName="stroke-dashoffset" begin="0.85s" dur="0.35s" fill="freeze" values="200;0"/></path>'
              f'<path d="M 556 872 C 520 890 506 940 510 1016" fill="none" stroke="{VERDE}" stroke-width="18" stroke-linecap="round" stroke-dasharray="200" stroke-dashoffset="200">'
              f'<animate attributeName="stroke-dashoffset" begin="0.85s" dur="0.35s" fill="freeze" values="200;0"/></path>')
    burbujas = "".join(f'<circle cx="{x}" cy="1018" r="{rr}" fill="#c8ffa0" stroke="{TINTA}" stroke-width="3" opacity="0">'
                       f'<animate attributeName="cy" begin="{f(1.0 + i * .17)}s" dur="0.9s" repeatCount="indefinite" values="1022;930"/>'
                       f'<animate attributeName="opacity" begin="{f(1.0 + i * .17)}s" dur="0.9s" repeatCount="indefinite" values="0;1;0"/></circle>'
                       for i, (x, rr) in enumerate(((440, 13), (480, 9), (545, 15), (590, 10), (512, 8))))
    nube = nube_veneno(uid, 360, 940, .62, 1.3, 7)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=suelto(uid + "f", fan, enc, dur),
                 actores=[(tinaja + burbujas, None)], delante=chorro + grupo + nube,
                 atmosfera=atm.polvo(151, 30, "#c8ffa0", 500, 1300, 0.8) + atm.niebla(uid, 152, 1380, "#4aa848", 0.4, 5),
                 vineta=0.66, foco=(512, 920), t_foto=2.0)


def S016():
    """Jin, entre dos samuráis que cruzan las lanzas; detrás, el castillo envuelto en veneno con los enemigos dormidos."""
    uid, dur = "S016", DUR["S016"]
    hz = 800
    fondo = cielo(uid, hz, [(0, "#0a0c28"), (0.6, "#24305c"), (1, "#54507a")]) + disco(uid, 180, 420, 60, "#eaf0ff", "#8aa8ff", 0.7) + montes(hz, 161, 200, "#141a3a")
    medio = r(esc.X0, hz, 1320, H, "#262640", 7) + castillo(600, hz + 20, .8)
    medio += nube_veneno(uid, 420, hz - 30, .9, 0.0, 9) + nube_veneno(uid, 800, hz - 20, .9, 0.3, 10)
    medio += durmiente(180, hz + 110, .36, 0.4, uid + "d1", -1) + durmiente(860, hz + 120, .38, 0.8, uid + "d2", 1) + zetas(132, hz - 30, 1.2)
    hombre = DE_PIE.con(brazo_a=((8, 4), (4, 8)), brazo_b=((8, 4), (4, 8)), cabeza_baja=2)
    jin = Actor(JIN, hombre, Vista(giro=8), "determinacion", borde="#bfd4ff", luz=-1, parpadeos=(0.9, 2.6),
                claves=[(1.7, {}), (2.4, {"pose": hombre.con(cabeza_baja=14), "expresion": "tristeza", "mirada": (0, .6)})])
    preso = POSES["de_pie"].con(brazo_b=((20, 30), (-10, 84)), mano_b="puno")
    ga = Actor(SAMURAI, preso, Vista(giro=34), "determinacion", borde="#ffb04a", luz=1, fase=.5)
    gb = Actor(SAMURAI2, preso.espejo(), Vista(giro=-34), "determinacion", borde="#ffb04a", luz=-1, fase=1.2)

    def lanza(x0, y0, x1, y1, desde):
        dx, dy = x1 - x0, y1 - y0
        lg = math.hypot(dx, dy)
        ux, uy = dx / lg, dy / lg
        punta = (f"M {f(x1 - uy * 30)} {f(y1 + ux * 30)} Q {f(x1 + ux * 80)} {f(y1 + uy * 80)} {f(x1 + ux * 130)} {f(y1 + uy * 130)} "
                 f"Q {f(x1 + ux * 50 + uy * 30)} {f(y1 + uy * 50 - ux * 30)} {f(x1 + uy * 30)} {f(y1 - ux * 30)} Z")
        asta = f"M {x0} {y0} L {x1} {y1}"
        g = p_(asta, borde=34) + p_(asta, borde=20, color="#7a4a2a") + p_(punta, ACERO, 8)
        return f'<g>{transforma("translate", [0.3, 0.75], [f"{desde} -60", "0 0"], dur, ARRANCA)}{g}</g>'

    cruz = lanza(120, 1330, 800, 800, -300) + lanza(904, 1330, 224, 800, 300)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[
        (jin, Encuadre(512, 1350, 1.08), entra(dur, 0, 60)),
        (ga, Encuadre(140, 1420, 1.02), entra(dur, -200, 0)), (gb, Encuadre(884, 1420, 1.02), entra(dur, 200, 0))],
        delante=cruz, atmosfera=destello(0.75, "#ffffff", 0.45, 0.3) + atm.niebla(uid, 162, 1360, "#7a80b0", 0.4, 5) + hojas(163, 9),
        vineta=0.58, foco=(512, 760), t_foto=1.8)


def S017():
    """Acción: el Fantasma salta sobre Khotun Khan entre el fuego del castillo; el Khan cae hacia atrás."""
    uid, dur = "S017", DUR["S017"]
    hz = 960
    fondo = (cielo(uid, hz, [(0, "#12081e"), (0.55, "#6a1a24"), (1, "#f07a2a")]) + montes(hz, 171, 200, "#2a0e1c")
             + atm.humo(uid, 140, 700, "#140810", 7, 620, 4.4, 2.6) + atm.humo(uid, 900, 640, "#140810", 7, 620, 5.1, 2.6))
    medio = r(esc.X0, hz, 1320, H, "#2c1620", 7) + castillo(500, hz + 14, .72, "#8a5a50", "#1a0c18", "#ffd23f")
    medio += "".join(llama_(x, y, s, i) for i, (x, y, s) in enumerate(((330, 790, 1.0), (660, 760, 1.1), (500, 560, .8), (150, 980, 1.3), (880, 1000, 1.4))))
    salta = CARGA.con(brazo_a=((84, 36), (150, 20)), brazo_b=((50, 40), (90, 60)), pierna_a=((10, -20), (6, -96)), pierna_b=((10, 62), (6, -30)), objeto="katana:-140:a")
    corta = salta.con(brazo_a=((30, 80), (-20, 70)), torso=28, objeto="katana:24:a")
    fan = Actor(FANTASMA, salta, Vista(giro=58), "furia", borde="#ffb04a", luz=1, respira=False,
                claves=[(0.8, {}), (1.15, {"pose": corta}), (2.6, {"pose": corta}), (3.3, {"pose": FIRME.con(objeto="katana:60:a", cabeza_baja=10), "expresion": "determinacion"})])
    vuelo = transforma("translate", [0, 0.6, 1.15, 2.6, 3.3], ["-260 90", "-90 -160", "0 -40", "10 -30", "20 60"], dur, SUAVE)
    teme = POSES["manos_arriba"].con(brazo_a=((76, 30), (110, 40)), brazo_b=((96, 10), (130, 30)), torso=-24, pierna_a=((12, -10), (8, -30)),
                                     pierna_b=((14, 46), (6, 0)), objeto="sable:-50")
    khan = Actor(KHAN, FIRME.con(objeto="sable:-110"), Vista(giro=-42), CRUEL, borde="#ff8a2a", luz=-1,
                 claves=[(1.05, {}), (1.45, {"pose": teme, "expresion": "dolor"})])
    e_k = Encuadre(668, 1250, .96)
    cae = (f'<g transform="translate(668 1250)"><g>' + transforma("rotate", [0, 1.2, 2.0, 3.6], ["0", "0", "14", "26"], dur, SUAVE)
           + f'<g transform="translate(-668 -1250)">{suelto(uid + "k", khan, e_k, dur)}</g></g></g>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(cae, None), (fan, Encuadre(272, 1250, .94), vuelo)],
                 delante=tajo(470, 760, 260, -130, 40, 1.0, 0.25, ancho=74),
                 atmosfera=atm.polvo(172, 60, "#ffb35a", 250, 1350, 0.95) + destello(1.15, "#fff2d0", 0.8, 0.45) + hojas(173, 10, viento=-500),
                 vineta=0.55, foco=(560, 800), t_foto=1.75)


def llama_(x, y, s, i):
    d = "M -60 0 C -90 -60 -34 -90 -44 -168 C -6 -128 -4 -96 6 -84 C 4 -140 36 -170 46 -210 C 50 -140 96 -104 66 -40 Q 60 -4 40 0 Z"
    d2 = "M -30 0 C -46 -40 -14 -56 -18 -100 C 8 -70 8 -54 16 -46 C 20 -80 34 -90 40 -112 C 40 -70 62 -36 34 0 Z"
    return (atm.brillo(f"ll{i}{int(x)}{int(y)}", x, y - 60 * s, 160 * s, 180 * s, "#ff8a2a", 0.55)
            + f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>{ciclo("scale", ["1 1", "0.88 1.14", "1.08 0.92", "1 1"], .7 + (i % 3) * .1, i * .2)}'
            + p_(d, "#ff6a1a", 6) + p_(d2, "#ffd23f") + "</g></g>")


def S018():
    """Medio: Shimura sostiene la orden del shogun; detrás, la sombra del shogun en el biombo."""
    uid, dur = "S018", DUR["S018"]
    fondo = r(esc.X0, -200, 1320, H + 300, "#1a0c14") + atm.brillo(uid + "b", 512, 560, 640, 640, "#e8a84a", 0.7)
    fondo += r(150, 180, 724, 760, "#d8b466", 11)
    for x in (331, 512, 693):
        fondo += p_(f"M {x} 180 V 940", borde=8, color="#8a6a34")
    shogun = (p_("M 330 900 C 350 700 420 660 470 650 C 440 620 440 570 450 540 L 420 520 L 452 512 C 456 450 568 450 572 512 L 604 520 L 574 540 C 584 570 584 620 554 650 C 604 660 674 700 694 900 Z", "#3a1c20", 0)
              + p_("M 470 470 Q 512 380 554 470 L 512 450 Z", "#3a1c20") + p_("M 250 940 L 380 700 L 420 940 M 774 940 L 644 700 L 604 940", "#3a1c20"))
    fondo += f'<g opacity="0.82"><g>{ciclo("scale", ["1 1", "1.012 1.02", "1 1"], 2.6)}{shogun}</g></g>'
    fondo += r(esc.X0, 940, 1320, H, "#3a1c1c", 9) + farol(uid + "f", 92, 500, 1.1) + farol(uid + "g", 932, 500, 1.1, 1.0)
    base = DE_PIE.con(brazo_a=((26, 34), (-16, 82)), brazo_b=((26, 34), (-16, 82)), mano_a="sujeta", mano_b="sujeta", cabeza_baja=18)
    sh = Actor(SHIMURA, base, Vista(giro=-8), "tristeza", (0, .9), borde="#ffb04a", luz=-1, parpadeos=(0.8, 2.9),
               claves=[(1.0, {}), (1.7, {"pose": base.con(cabeza_baja=4, cabeza_giro=14), "mirada": (.7, .1), "expresion": "determinacion"}),
                       (2.9, {"pose": base.con(cabeza_baja=16), "mirada": (0, .9), "expresion": "tristeza"})])
    enc = encuadrar("medio", sh.esqueleto(dict(pose=base.con(cabeza_baja=6), expresion="neutral", mirada=(0, 0))), x=512, ajuste=0.95, dy=150)
    esq = rig.Esqueleto(SHIMURA, base, sh.vista)
    a, b = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    y = (a[1] + b[1]) / 2 - 30
    x0, x1 = 512 - 215, 512 + 215
    pergamino = (p_(f"M {x0} {f(y)} H {x1} V {f(y + 230)} H {x0} Z", "#f4e8c8", 9)
                 + r(x0 - 24, y - 26, x1 - x0 + 48, 40, "#8a2a2a", 8, 18) + r(x0 - 24, y + 212, x1 - x0 + 48, 40, "#8a2a2a", 8, 18)
                 + "".join(p_(f"M {x} {f(y + 40)} v {h}", borde=13, color="#2a1c24") for x, h in ((x1 - 60, 140), (x1 - 108, 110), (x1 - 156, 150), (x1 - 204, 90)))
                 + aparece(zoom(r(x0 + 44, y + 70, 110, 110, "#c8242e", 7, 12) + p_(f"M {x0 + 68} {f(y + 100)} h 62 M {x0 + 99} {f(y + 88)} v 76 M {x0 + 72} {f(y + 148)} h 54", borde=11, color="#f4e8c8"),
                                x0 + 99, y + 125, [0.6, 0.85], [2.2, 1.0], dur), 0.6, .1))
    pergamino = f'<g>{entra(dur, 0, 70)}{pergamino}</g>'
    dedos = "".join(escribir([manos.mano("puno", (cx, y + 110), math.radians(ang), e, 1.15 * enc.s / 1.4, SHIMURA.piel, 5, "#a87454")])
                    for cx, ang, e in ((x0 - 34, 0, -1), (x1 + 34, 180, 1)))
    dedos = f'<g>{entra(dur, 0, 70)}{dedos}</g>'
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(sh, enc, entra(dur, 0, 70))], delante=pergamino + dedos,
                 atmosfera=atm.polvo(181, 26, "#ffd890", 300, 1200, 0.7) + hojas(182, 5, viento=300),
                 rotulos=[rotulo("ORDEN DEL SHOGUN", 290, 70, t=0.35, caja=ROJO)],
                 vineta=0.66, foco=(512, 700), t_foto=2.4)


def arbol_solo(x, base, s):
    return arce(x, base, s, 5, 2.4)


def S019():
    """Gran general: tío y sobrino en guardia, frente a frente, en la hierba plateada junto al árbol solitario."""
    uid, dur = "S019", DUR["S019"]
    escena = campo(uid, 800, (512, 690))
    j = Actor(JIN, EN_GUARDIA.con(objeto="katana:-48"), Vista(giro=66), "determinacion", borde="#ffd27a", luz=1, claves=[
        (0.4, {}), (1.4, {"pose": EN_GUARDIA.con(objeto="katana:-36", torso=12)})])
    s = Actor(SHIMURA, EN_GUARDIA.con(objeto="katana:-132"), Vista(giro=-66), "determinacion", borde="#ffd27a", luz=-1, fase=1.0, claves=[
        (0.6, {}), (1.6, {"pose": EN_GUARDIA.con(objeto="katana:-146", torso=12)})])
    return Plano(uid, dur, escena, detras=arbol_solo(150, 900, .9) + sombra(286, 1150, 140) + sombra(742, 1150, 150),
                 actores=[(j, Encuadre(260, 1160, .76), entra(dur, -60, 0)), (s, Encuadre(768, 1160, .76), entra(dur, 60, 0))],
                 delante=pampas(191, 1270, 12, 180, color="#f0f2fa", sombra_="#aaaac8", amp=14),
                 atmosfera=hojas(192, 24, viento=640, y0=300) + viento(193, 6, 420, 900, "#ffffff", 0.6),
                 vineta=0.5, foco=(512, 860), t_foto=1.8)


def S020():
    """Recuerdo en sepia cálido: Shimura enseña al niño Jin con una espada de madera."""
    uid, dur = "S020", DUR["S020"]
    hz = 850
    fondo = cielo(uid, hz, [(0, "#d89a5a"), (0.6, "#f4c884"), (1, "#fff0c4")]) + disco(uid, 800, 420, 110, "#fff8dc", "#fff0b0", 0.9) + montes(hz, 201, 220, "#c8905c")
    medio = r(esc.X0, hz, 1320, H, "#b8895a", 7) + arce(100, hz + 50, 1.0, 12) + casa(900, hz + 30, .8, "#e8cc98", "#8a6040")
    golpe = DE_PIE.con(brazo_a=((10, 40), (-40, 82)), brazo_b=((14, 50), (-20, 90)), mano_a="puno", mano_b="puno",
                       pierna_a=((12, -12), (8, -16)), pierna_b=((12, 18), (8, 4)), torso=6, objeto="palo:-62:a")
    nino = Actor(NINO, golpe, Vista(giro=56), "determinacion", borde="#fff0c0", luz=1, parpadeos=(1.2,),
                 claves=[(0.3, {}), (0.7, {"pose": golpe.con(objeto="palo:-18:a", torso=16)}), (1.3, {"pose": golpe}), (2.0, {"pose": golpe, "expresion": "feliz"})])
    agacha = POSES["de_pie"].con(pierna_a=((10, 72), (4, -30)), pierna_b=((8, 16), (3, -86)), torso=12, brazo_a=((20, 58), (6, 80)),
                                 brazo_b=((12, 16), (4, 40)), mano_a="abierta", cabeza_baja=8)
    sh = Actor(SHIMURA, agacha, Vista(giro=-44), "neutral", (-.4, .3), borde="#fff0c0", luz=-1, claves=[
        (0.9, {}), (1.6, {"expresion": "feliz", "pose": agacha.con(cabeza_ladeo=-8)})])
    sepia = r(0, 0, W, H, "#e8a050", op=0.14)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(300, 1270, 120) + sombra(712, 1270, 190),
                 actores=[(nino, Encuadre(300, 1270, .86), entra(dur, -90, 0)), (sh, Encuadre(722, 1270, 1.12), entra(dur, 90, 0))],
                 delante=pampas(201, 1330, 10, 150, color="#f8e8c0", sombra_="#c8a870", amp=8),
                 atmosfera=sepia + hojas(202, 14, viento=360, colores=("#e2602c", "#c8402a", "#f09a3a")) + atm.polvo(203, 34, "#fff4c8", 300, 1300, 0.9),
                 vineta=0.55, foco=(480, 880), t_foto=1.9)


def S021():
    """Primerísimo: los ojos de Jin; en el filo de la katana se refleja su tío."""
    uid, dur = "S021", DUR["S021"]
    fondo = r(esc.X0, -200, 1320, H + 300, "#2a1424") + atm.brillo(uid + "a", 160, 620, 520, 700, "#f07a3a", 0.75) + atm.brillo(uid + "b", 900, 620, 520, 700, "#3a6ad8", 0.7)
    base = DE_PIE.con(cabeza_baja=6)
    jin = Actor(JIN, base, Vista(giro=4), "tristeza", (-.8, 0), borde="#ff9a50", luz=1, parpadeos=(0.35,),
                claves=[(0.5, {}), (0.9, {"mirada": (.8, 0)}), (1.3, {"mirada": (.8, 0)}), (1.7, {"mirada": (0, 0), "expresion": "determinacion", "pose": base.con(cabeza_baja=9)})])
    enc = encuadrar("primerisimo", rig.Esqueleto(JIN, base, jin.vista), x=512, ajuste=0.9, dy=110)
    hoja_ = "M -100 1090 L 930 940 Q 1010 926 1070 880 Q 1050 990 940 1036 L -100 1236 Z"
    reflejo = figura(SHIMURA, DE_PIE, 430, 1900, 1.55, uid + "s", 0, "tristeza", respira=False)
    filo = (p_(hoja_, "#dfe6f4", 12) + f'<clipPath id="{uid}filo"><path d="{hoja_}"/></clipPath>'
            f'<g clip-path="url(#{uid}filo)" opacity="0.75">{silueta(reflejo, uid + "r", "#5a78b0", 1, 0.25)}</g>'
            + p_("M -100 1196 L 940 998", borde=10, color="#ffffff")
            + f'<path d="M -300 900 h 90 l -60 450 h -90 Z" fill="#ffffff" opacity="0.7" clip-path="url(#{uid}filo)">'
              f'<animateTransform attributeName="transform" type="translate" begin="0.6s" dur="1.1s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="0 0;1500 0"/></path>')
    filo = f'<g>{entra(dur, -460, 70, .55)}<g transform="translate(0 120)">{filo}</g></g>'
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(jin, enc, entra(dur, 0, 40, .4))], delante=filo,
                 atmosfera=hojas(211, 5, y0=-200, y1=200, s=(1.0, 2.0), viento=560) + viento(212, 3, 300, 1100, "#ffe0d0", 0.45),
                 vineta=0.66, foco=(512, 640), t_foto=2.0)


def S022():
    """Pantalla partida: el honor (Shimura) frente a la gente (el Fantasma y su pueblo)."""
    uid, dur = "S022", DUR["S022"]
    linea = "M 604 -100 L 420 1636"
    base = DE_PIE.con(cabeza_baja=4)
    sh = Actor(SHIMURA, base, Vista(giro=20), "tristeza", (.4, 0), borde="#ffd27a", luz=1, claves=[
        (1.0, {}), (1.7, {"pose": base.con(cabeza_giro=-8), "mirada": (0, 0), "expresion": "determinacion"})])
    fan = Actor(FANTASMA, base, Vista(giro=-20), "determinacion", (-.4, 0), borde="#bfd4ff", luz=-1, parpadeos=(0.8, 2.6), claves=[
        (1.4, {}), (2.1, {"pose": base.con(cabeza_giro=8), "mirada": (0, 0)})])
    fondo_i = (cielo(uid + "i", 1000, [(0, "#4a1018"), (0.6, "#b8402a"), (1, "#f0a04a")]) + disco(uid + "i", 220, 560, 130, "#ffd98a")
               + montes(1000, 221, 240, "#5a1c28") + pampas(221, 1290, 8, 200, -100, 520, "#f0d8b0", "#b8805a"))
    gente = "".join(figura(p, DE_PIE, x, y, s, f"{uid}g{i}", g, "tristeza") for i, (p, x, y, s, g) in enumerate((
        (ALDEANA, 640, 1010, .5, 10), (ABUELO, 912, 1020, .52, -12), (ALDEANO, 800, 960, .42, -4))))
    fondo_d = (cielo(uid + "d", 900, [(0, "#06102c"), (0.6, "#1c3a6a"), (1, "#5a7ab0")]) + disco(uid + "d", 850, 440, 70, "#eaf0ff", "#8aa8ff", 0.7)
               + casa(640, 920, .55, "#3a4a72", "#18203c") + casa(930, 930, .6, "#3a4a72", "#18203c") + r(esc.X0, 900, 1320, H, "#1c2444", 7) + gente)
    mitades = ""
    for lado, actor, x, fondo, giro in (("i", sh, 296, fondo_i, 20), ("d", fan, 728, fondo_d, -20)):
        cid = f"{uid}{lado}"
        clip = "M -200 -200 H 606 L 422 1700 H -200 Z" if lado == "i" else "M 606 -200 H 1200 V 1700 H 422 Z"
        enc = encuadrar("primer", rig.Esqueleto(actor.personaje, base, actor.vista), x=x, ajuste=0.55, dy=340)
        desde = "-280 0" if lado == "i" else "280 0"
        mitades += (f'<clipPath id="{cid}"><path d="{clip}"/></clipPath><g clip-path="url(#{cid})">{fondo}'
                    + anim("translate", [0, 0.5], [desde, "0 0"], dur, suelto(uid + lado, actor, enc, dur)) + "</g>")
    raya = p_(linea, borde=30) + p_(linea, borde=12, color="#ffffff")

    def etiqueta(texto, x, color, t):
        g = (r(-190, -48, 380, 96, color, 8, 16)
             + f'<text x="0" y="23" text-anchor="middle" font-family="\'Arial Black\', Arial" font-weight="900" font-size="62" fill="#ffffff" stroke="{TINTA}" stroke-width="10" paint-order="stroke">{texto}</text>')
        return f'<g transform="translate({x} 450)">{aparece(zoom(g, 0, 0, [t, t + .3], [1.8, 1.0], dur), t, .15)}</g>'

    return Plano(uid, dur, None, actores=[(mitades + raya, None)],                  atmosfera=hojas(222, 8, y0=900, y1=1300, viento=520) + destello(0.45, "#ffffff", 0.6, 0.35),
                 rotulos=[rotulo("¿TÚ QUÉ ELIGES?", 300, 70, t=0.4), etiqueta("HONOR", 290, ROJO, 1.5), etiqueta("SU GENTE", 736, AZUL, 2.3)],
                 vineta=0.55, foco=(512, 760), t_foto=3.3)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 23)}


# ================================================================ hojas de reparto

HOJAS = ("jin", "shimura", "khan", "mongoles", "aldeanos")


def hoja_personaje(nombre):
    suelo, quieto = 1270, DE_PIE
    if nombre == "jin":
        cuerpo = (figura(JIN, FIRME.con(objeto="katana:104"), 380, suelo, 1.16, "hjin", 12, "determinacion")
                  + figura(FANTASMA, FIRME, 792, suelo, .86, "hfan", -16, "determinacion"))
        sombras = sombra(380, 1282, 220, .2) + sombra(792, 1282, 150, .2)
    elif nombre == "shimura":
        cuerpo = figura(SHIMURA, FIRME.con(objeto="katana:76"), 500, suelo, 1.26, "hsh", 10, "determinacion")
        sombras = sombra(512, 1282, 260, .2)
    elif nombre == "khan":
        cuerpo = figura(KHAN, FIRME.con(objeto="sable:96"), 512, suelo, 1.24, "hkh", -10, CRUEL)
        sombras = sombra(512, 1282, 270, .2)
    elif nombre == "mongoles":
        cuerpo = (figura(MONGOL2, FIRME.con(objeto="sable:-70"), 250, 1180, .86, "hm2", 18, "furia")
                  + figura(MONGOL2.con(nombre="m3", color="#5a4a36", barba="sombra"), FIRME.con(objeto="sable:96"), 780, 1180, .86, "hm3", -18, "neutral")
                  + figura(MONGOL, FIRME.con(objeto="lanza", brazo_b=((24, 24), (6, 70))), 512, suelo, 1.08, "hm1", 4, "determinacion"))
        sombras = sombra(512, 1282, 440, .2)
    else:
        cuerpo = (figura(ALDEANO, quieto, 260, suelo, 1.0, "ha1", 12, "feliz") + figura(ABUELO, quieto, 768, suelo, .98, "ha2", -12, "feliz")
                  + figura(ALDEANA, quieto, 512, suelo, .92, "ha3", 0, "feliz"))
        sombras = sombra(512, 1282, 420, .2)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef0f4"/>{sombras}{cuerpo}</svg>')


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas_ = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for n in planos:
            plano = PLANOS[n]()
            svg = SALIDA / f"{n}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{n}.png", plano.foto())
            print(n, "ok", flush=True)
        for n in hojas_:
            tmp = SALIDA / f"_{n}.svg"
            tmp.write_text(hoja_personaje(n), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{n}.png", 0)
            tmp.unlink()
            print(n, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
