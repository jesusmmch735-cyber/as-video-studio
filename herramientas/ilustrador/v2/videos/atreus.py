"""
«God of War (2018): el hijo de Kratos»: 21 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/atreus.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/atreus.py S013 kratos     # algo suelto

Salida: data/ilustraciones/god_of_war_2018_la_historia_de_atreus/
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

from v2 import atmosfera as atm, cara, detalle, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, suave, capsula, escribir,  # noqa: E402
                     transforma, ciclo, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "god_of_war_2018_la_historia_de_atreus"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-03" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
ORO = "#f0c23b"
ROJO = "#b8262c"
CUERO = "#5a3a26"
PIELES = "#c9bca6"
HIELO = "#8fe8ff"
CASTANO = "#6a4a36"
CANA = "#c9c4bc"


# ================================================================ reparto

KRATOS = Personaje("kratos", piel="#cfccc6", pelo=("calvo", CASTANO), ojos="#8a5a20",
                   superior="desnudo", color="#cfccc6", pantalon="#4a3426", zapatos="#3a2618",
                   mandibula="cuadrada", corpulencia=1.22, barba="completa",
                   accesorios=("marca_roja", "barba_espesa", "nordico"))
ATREUS = Personaje("atreus", piel="#f0c3a0", pelo=("corto", "#7a4a28"), ojos="#3f7fa8",
                   superior="tunica", color="#4f7a45", pantalon="#4a3a2c", zapatos="#4a2e1c",
                   mandibula="redonda", corpulencia=0.74,
                   accesorios=("coleta", "pintura_azul", "arquero"))
BALDUR = Personaje("baldur", piel="#e6b896", pelo=("engominado", "#e8c060"), ojos="#7fb8d8",
                   superior="desnudo", color="#e6b896", pantalon="#2c2a36", zapatos="#231c1a",
                   mandibula="cuadrada", corpulencia=1.02, barba="completa",
                   accesorios=("runas", "cicatriz", "trenza"))
FAYE = Personaje("faye", piel="#f4d0b8", pelo=("melena", "#c2501f"), ojos="#4a8a5a",
                 superior="tunica", color="#356a78", pantalon="#356a78", zapatos="#4a2e1c",
                 mandibula="fina", corpulencia=0.86, accesorios=("pestanas", "trenza_faye", "guerrera"))
MIMIR = Personaje("mimir", piel="#c99a7c", pelo=("calvo", "#8a5a34"), ojos="#ffd23f",
                  superior="desnudo", color="#c99a7c", pantalon="#c99a7c",
                  mandibula="redonda", barba="completa", accesorios=("mimir",))

cara.EXPRESIONES["sonrisa_loca"] = cara.Expresion(
    ceja_int=12, ceja_ext=-12, ceja_arco=10, parpado=0.06, parpado_inf=0.3, pupila=0.5,
    boca_ancho=50, comisura_a=-20, comisura_b=-22, boca_arriba=4, boca_abajo=26, dientes=1, surcos=1)
cara.EXPRESIONES["cerrados"] = replace(cara.EXPRESIONES["neutral"], parpado=1.0, parpado_inf=0.2, ceja_int=-6,
                                      ceja_arco=10, boca_ancho=24, comisura_a=-5, comisura_b=-5)


# ---------------------------------------------------------------- rasgos que la librería no trae

_accesorios_base = cara._accesorios
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo


def _pt(lado, psi, r_=92):
    return cara._proy(lado, psi, r_)


def _nodo(d, fill="none", o=0, color=TINTA, **mas):
    return N("path", d=d, fill=fill, stroke=color if o else "none", stroke_width=o,
             stroke_linejoin="round", stroke_linecap="round", **mas)


def _pelo_detras(p, psi):
    ac = p.accesorios
    s = math.sin(psi)
    if "coleta" in ac:
        x = -40 - 70 * s
        return G(_nodo(f"M {f(x + 30)} -96 C {f(x - 50)} -140 {f(x - 110)} -60 {f(x - 82)} 20 "
                       f"C {f(x - 74)} 60 {f(x - 96)} 80 {f(x - 112)} 92 C {f(x - 40)} 96 {f(x - 22)} 40 {f(x - 30)} -10 "
                       f"C {f(x - 36)} -50 {f(x - 4)} -70 {f(x + 40)} -66 Z", oscuro(p.pelo[1], 0.12), 7),
                 _nodo(f"M {f(x + 4)} -98 L {f(x + 24)} -68", o=14, color="#3a2a1c"))
    base = _pelo_detras_base(p, psi)
    if "trenza_faye" in ac:
        x = 92 - 30 * s
        nudos = [N("ellipse", cx=x + i * 4, cy=70 + i * 34, rx=24 - i * 2, ry=22,
                   fill=p.pelo[1], stroke=TINTA, stroke_width=6) for i in range(5)]
        return G(base, *nudos)
    if "trenza" in ac:
        x = -60 - 60 * s
        nudos = [N("ellipse", cx=x - i * 9, cy=30 + i * 30, rx=19 - i * 2, ry=18,
                   fill=p.pelo[1], stroke=TINTA, stroke_width=6) for i in range(4)]
        return G(base, *nudos)
    return base


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    frente = 1 if c > -0.1 else 0
    extra = []
    if "marca_roja" in ac:
        x, k, vis = _pt(0.43, psi, 90)
        w = 13 * k
        arriba = (f"M {f(x - w - 16 * k)} -103 C {f(x - w)} -86 {f(x - w)} -66 {f(x - w)} -44 "
                  f"L {f(x + w)} -46 C {f(x + w)} -68 {f(x + w - 6 * k)} -90 {f(x + 6 * k)} -108 Z")
        abajo = (f"M {f(x - w)} 17 L {f(x + w)} 17 C {f(x + w + 2)} 30 {f(x + w)} 40 {f(x + 3 * k)} 52 "
                 f"C {f(x - w * .4)} 40 {f(x - w)} 30 {f(x - w)} 17 Z")
        for d in (arriba, abajo):
            extra.append(N("path", d=d, fill=ROJO, opacity=0.94 * vis))
    if "barba_espesa" in ac or p.nombre == "baldur" or "mimir" in ac:
        cx = 74 * s
        largo = {"baldur": 142, "kratos": 196}.get(p.nombre, 230)
        col = p.pelo[1]
        d = (f"M {f(cx - 86 + 8 * s)} 46 C {f(cx - 60)} 84 {f(cx - 34)} 100 {f(cx)} 96 "
             f"C {f(cx + 34)} 100 {f(cx + 60)} 84 {f(cx + 86 + 8 * s)} 46 "
             f"C {f(cx + 92)} 100 {f(cx + 70)} {f(largo - 50)} {f(cx + 44)} {f(largo - 24)} "
             f"L {f(cx + 24)} {f(largo - 34)} L {f(cx)} {f(largo)} L {f(cx - 24)} {f(largo - 34)} "
             f"L {f(cx - 44)} {f(largo - 24)} C {f(cx - 70)} {f(largo - 50)} {f(cx - 92)} 100 {f(cx - 86 + 8 * s)} 46 Z")
        extra.append(N("path", d=d, fill=col, stroke=TINTA, stroke_width=o, stroke_linejoin="round", opacity=frente))
        mechas = (f"M {f(cx - 46)} 106 Q {f(cx - 44)} 130 {f(cx - 30)} {f(largo - 48)} "
                  f"M {f(cx + 46)} 106 Q {f(cx + 44)} 130 {f(cx + 30)} {f(largo - 48)} "
                  f"M {f(cx)} 110 L {f(cx)} {f(largo - 30)} M {f(cx - 70)} 80 Q {f(cx - 66)} 100 {f(cx - 56)} 118")
        tono = CANA if p.nombre in ("kratos", "mimir") else claro(col, 0.45)
        extra.append(N("path", d=mechas, fill="none", stroke=tono, stroke_width=o * 0.9,
                       stroke_linecap="round", opacity=0.85 * frente))
        extra.append(N("path", d=f"M {f(cx - 2)} 38 C {f(cx - 24)} 34 {f(cx - 44)} 42 {f(cx - 56)} 72 "
                                 f"C {f(cx - 36)} 52 {f(cx - 16)} 50 {f(cx)} 46 C {f(cx + 16)} 50 {f(cx + 36)} 52 "
                                 f"{f(cx + 56)} 72 C {f(cx + 44)} 42 {f(cx + 24)} 34 {f(cx + 2)} 38 Z",
                       fill=oscuro(col, 0.14), stroke=TINTA, stroke_width=o * 0.6, stroke_linejoin="round",
                       opacity=frente))
    if "barba_espesa" in ac:
        for lado in (-1, 1):                         # arrugas de la edad
            x, k, vis = _pt(lado * 0.43, psi, 86)
            extra.append(N("path", d=f"M {f(x - 18 * k)} 21 Q {f(x)} 28 {f(x + 18 * k)} 20 "
                                     f"M {f(x + lado * 28 * k)} -2 l {f(lado * 12 * k)} -5 m {f(-lado * 12 * k)} 12 l {f(lado * 12 * k)} 3",
                           fill="none", stroke=oscuro(p.piel, 0.38), stroke_width=o * .55,
                           stroke_linecap="round", opacity=vis))
    if "pintura_azul" in ac:
        x, k, vis = _pt(-0.43, psi, 90)
        extra.append(N("path", d=f"M {f(x - 26 * k)} 22 L {f(x + 18 * k)} 27 M {f(x - 24 * k)} 37 L {f(x + 12 * k)} 42",
                       fill="none", stroke="#2f7fd0", stroke_width=9, stroke_linecap="round", opacity=0.92 * vis))
        x2, k2, vis2 = _pt(0, psi, 92)
        extra.append(N("path", d=f"M {f(x2)} -66 L {f(x2)} -34", fill="none", stroke="#2f7fd0",
                       stroke_width=10 * k2, stroke_linecap="round", opacity=0.92 * vis2))
    if "coleta" in ac:
        extra.append(_nodo(f"M {f(-70 + 30 * s)} -78 Q {f(-20 + 40 * s)} -70 {f(14 + 50 * s)} -102",
                           o=o * .8, color=claro(p.pelo[1], 0.25)))
    if "runas" in ac:
        for lado, d_ in ((-1, "M {a} 20 L {b} 44 M {b} 20 L {a} 34"), (1, "M {a} 24 L {a} 50 L {b} 38")):
            x, k, vis = _pt(lado * 0.62, psi, 92)
            extra.append(N("path", d=d_.format(a=f(x - 8 * k), b=f(x + 9 * k)), fill="none", stroke="#2c5a78",
                           stroke_width=o * .8, stroke_linecap="round", opacity=vis))
        x, k, vis = _pt(0, psi, 92)
        extra.append(N("path", d=f"M {f(x - 14 * k)} -94 L {f(x)} -74 L {f(x + 14 * k)} -94 M {f(x)} -74 L {f(x)} -62",
                       fill="none", stroke="#2c5a78", stroke_width=o * .8, stroke_linecap="round", opacity=vis))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = _pt(lado * 0.43, psi, 85)
            xo = x + lado * 24 * k
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -20 l {f(lado * 15 * k)} -7 M {f(xo)} -12 l {f(lado * 15 * k)} -1",
                           fill="none", stroke=TINTA, stroke_width=o * .9, stroke_linecap="round", opacity=vis))
    if "mimir" in ac:
        for lado in (-1, 1):                          # los cuernos cortados
            extra.append(N("path", d=f"M {f(lado * 52)} -90 C {f(lado * 92)} -112 {f(lado * 106)} -146 {f(lado * 94)} -176 "
                                     f"L {f(lado * 118)} -162 L {f(lado * 122)} -178 C {f(lado * 140)} -128 {f(lado * 118)} -86 {f(lado * 84)} -62 Z",
                           fill="#d9cbb0", stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        extra.append(N("path", d="M -40 -86 L -26 -64 L -12 -88 M 26 -92 L 40 -70 M 62 12 L 78 30 L 60 40",
                       fill="none", stroke="#2c6a78", stroke_width=o, stroke_linecap="round"))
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


def _pelaje(esq, lado, a, o, color=PIELES, grande=1.0):
    """Una hombrera de piel: contorno de mechones."""
    cx, cy = _xy(esq, lado * 70 * a, 178, 10)
    rad = 50 * a * grande
    pts = []
    for i in range(16):
        ang = math.tau * i / 16
        k = 1.0 if i % 2 else 1.24
        pts.append((cx + rad * k * math.cos(ang), cy + rad * 0.74 * k * math.sin(ang)))
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
    return N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round")


def _falda(esq, color, o, largo, vuelo=1.0):
    a = esq.p.corpulencia
    return G(_poli(esq, [(-58 * a, 8, 28), (0, 12, 52), (58 * a, 8, 28), (80 * a * vuelo, -largo, 24),
                         (30 * a, -largo - 14, 48), (0, -largo + 6, 52), (-30 * a, -largo - 14, 48),
                         (-80 * a * vuelo, -largo, 24)], color, o * 1.2),
             _curva(esq, [(-20 * a, -4, 52), (-30 * a, -largo + 4, 48)], oscuro(color, 0.35), o * .8),
             _curva(esq, [(24 * a, -4, 52), (38 * a, -largo + 4, 46)], oscuro(color, 0.35), o * .8))


def _cinto(esq, a, o, hebilla=ORO):
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
    x, y = _xy(esq, 0, -2, 58)
    return G(_curva(esq, [(-64 * a, 8, 30), (0, -2, 54), (64 * a, 8, 30)], TINTA, 32),
             _curva(esq, [(-64 * a, 8, 30), (0, -2, 54), (64 * a, 8, 30)], "#7a5232", 22),
             N("circle", cx=x, cy=y, r=18, fill=hebilla, stroke=TINTA, stroke_width=o, opacity=frente))


def _torso(esq, uid, o, luz):
    p = esq.p
    ac = p.accesorios
    a = p.corpulencia
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
    base = _torso_base(esq, uid, o, luz)
    detras, delante = [], []
    if "nordico" in ac:
        delante += [
            _poli(esq, [(-60 * a, 172, 40), (-18 * a, 186, 46), (30 * a, 130, 56), (58 * a, 40, 46),
                        (56 * a, 4, 46), (-58 * a, 4, 46), (-66 * a, 90, 44)], CUERO, o * 1.2),
            _curva(esq, [(-46 * a, 150, 54), (0, 100, 60), (44 * a, 34, 52)], "#8a6038", 26),
            _curva(esq, [(-46 * a, 150, 56), (0, 100, 62), (44 * a, 34, 54)], "#d8b46a", 5),
            _curva(esq, [(-50 * a, 60, 52), (0, 52, 58), (50 * a, 60, 50)], oscuro(CUERO, 0.35), o),
            _curva(esq, [(34 * a, 184, 34), (44 * a, 150, 46), (36 * a, 116, 54)], ROJO, 22 * a, opacity=frente),
            _falda(esq, "#4a3222", o, 112),
            _cinto(esq, a, o, "#b7bcc8"),
            _pelaje(esq, -1, a, o, "#8a735c", 1.15),
            _pelaje(esq, -1, a, o * .5, "#a48d72", 0.6),
        ]
    if "arquero" in ac:
        detras += [
            _curva(esq, [(-92, 300, -40), (-20, 240, -52), (30, 120, -54), (60, -40, -46)], TINTA, 24),
            _curva(esq, [(-92, 300, -40), (-20, 240, -52), (30, 120, -54), (60, -40, -46)], "#8a5a30", 14),
            _curva(esq, [(-92, 300, -40), (60, -40, -46)], "#e8e4da", 3),
            _poli(esq, [(34, 160, -44), (90, 170, -44), (104, 270, -44), (64, 282, -44)], "#6a4226", o),
            _curva(esq, [(70, 270, -44), (80, 318, -44)], "#e8e4da", 9),
            _curva(esq, [(88, 266, -44), (110, 306, -44)], "#d9584a", 9),
        ]
        delante += [
            _falda(esq, p.color, o, 92, 0.95),
            _curva(esq, [(-46 * a, 176, 40), (10 * a, 90, 56), (56 * a, 24, 44)], "#5a3a22", 20),
            _cinto(esq, a, o, "#c99a3a"),
            _pelaje(esq, -1, a, o, "#b9a284", 1.0),
            _pelaje(esq, 1, a, o, "#b9a284", 1.0),
            _curva(esq, [(-58 * a, 186, 40), (0, 160, 58), (58 * a, 186, 40)], "#b9a284", 26 * a),
        ]
    if "runas" in ac:
        linea = oscuro(p.piel, 0.34)
        delante += [
            _curva(esq, [(-64 * a, 128, 42), (-34 * a, 108, 52), (-4, 122, 54)], linea, o * .9, opacity=frente),
            _curva(esq, [(4, 122, 54), (34 * a, 108, 52), (64 * a, 128, 42)], linea, o * .9, opacity=frente),
            _curva(esq, [(0, 112, 54), (0, 20, 46)], linea, o * .7, opacity=frente),
        ]
        for pts in ([(-50, 164, 46), (-30, 138, 54), (-52, 118, 50)], [(30, 166, 48), (30, 122, 54)],
                    [(30, 150, 50), (50, 136, 48)], [(-30, 86, 48), (-14, 62, 50), (-34, 40, 46)],
                    [(18, 86, 50), (36, 60, 46), (18, 40, 50)]):
            delante.append(_curva(esq, [(x * a, y, z) for x, y, z in pts], "#2c5a78", o * 1.3, opacity=frente))
        delante.append(_cinto(esq, a, o, "#8a8fa0"))
    if "guerrera" in ac:
        delante += [_falda(esq, p.color, o, 230, 0.9), _cinto(esq, a, o, "#c99a3a"),
                    _pelaje(esq, -1, a, o, PIELES, 0.85), _pelaje(esq, 1, a, o, PIELES, 0.85)]
    return G(*detras, base, *delante)


def _hacha(mx, my, ang, k, o):
    """Hacha de hielo: mango desde el puño hacia `ang` y hoja ancha con runas azules."""
    ca, sa = math.cos(ang), math.sin(ang)

    def tr(x, y):
        return (mx + (x * ca - y * sa) * k, my + (x * sa + y * ca) * k)

    def poli(pts, color, borde=o, op=1):
        q = [tr(*p) for p in pts]
        return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=color,
                 stroke=TINTA if borde else "none", stroke_width=borde, stroke_linejoin="round", opacity=op)

    return G(poli([(-50, -10), (170, -10), (170, 10), (-50, 10)], "#6a4226"),
             poli([(120, -18), (172, -22), (196, -60), (214, -18), (214, 14), (222, 70), (196, 108),
                   (150, 96), (164, 60), (150, 22), (120, 18)], "#aab8cc", o * 1.2),
             poli([(196, 108), (150, 96), (168, 82), (206, 66), (222, 70)], HIELO, 0),
             poli([(170, 0), (188, 14), (170, 28), (196, 52), (180, 54), (160, 28), (178, 14), (160, 0)], "#39c8ff", 0),
             poli([(-8, -14), (8, -14), (8, 14), (-8, 14)], "#b7bcc8", o * .6))


def _brazo(esq, n, o, luz):
    p, ac = esq.p, esq.p.accesorios
    base = _brazo_base(esq, n, o, luz)
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    dx, dy = m[0] - c[0], m[1] - c[1]
    antes, despues = [], []
    if esq.pose.objeto == "hacha" and n == "b":
        ang = math.atan2(dy, dx) - 1.35
        antes.append(_hacha(m[0] + dx * .2, m[1] + dy * .2, ang, 1.0 * m[2], o))
    if "nordico" in ac or "arquero" in ac:
        a = (c[0] + dx * .28, c[1] + dy * .28)
        b = (c[0] + dx * .9, c[1] + dy * .9)
        despues.append(N("path", d=capsula(a, 22 * anc * c[2], b, 19 * anc * m[2]), fill=CUERO, stroke=TINTA, stroke_width=o))
        rayas = ""
        largo = math.hypot(dx, dy) or 1
        ux, uy = (dx / largo, dy / largo) if largo > 12 else (0.0, 1.0)
        for t in (0.4, 0.57, 0.74):
            q = (c[0] + dx * t, c[1] + dy * t)
            w = 18 * anc
            rayas += f"M {f(q[0] - uy * w)} {f(q[1] + ux * w)} L {f(q[0] + uy * w + ux * 8)} {f(q[1] - ux * w + uy * 8)} "
        despues.append(N("path", d=rayas, fill="none", stroke="#d8b46a", stroke_width=o * .7, stroke_linecap="round"))
    if "runas" in ac:
        for t0, t1 in ((h, c), (c, m)):
            q = ((t0[0] + t1[0]) / 2, (t0[1] + t1[1]) / 2)
            despues.append(N("path", d=f"M {f(q[0] - 13)} {f(q[1] - 16)} l 13 15 l -13 13 M {f(q[0] + 8)} {f(q[1] - 14)} l 2 32",
                             fill="none", stroke="#2c5a78", stroke_width=o, stroke_linecap="round", stroke_linejoin="round"))
    return G(*antes, base, *despues)


cara._accesorios = _accesorios
cara.pelo_detras = _pelo_detras
rig._torso = _torso
rig._brazo = _brazo


# ================================================================ utilidades

class Ligero(Actor):
    """Actor con menos muestras por gesto: en planos de dos, el SVG pesa bastante menos."""

    def fotogramas_clave(self, pasos=2):
        return super().fotogramas_clave(pasos)


def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def aparece(svg, t, fundido=0.3, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4, desde=1):
    return (f'<g opacity="{desde}"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" values="{desde};0"/>{svg}</g>')


def destello(t, color="#e8fbff", op=0.6, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes, murales, hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def _matriz(svg, uid, m, op):
    return (f'<filter id="{uid}" filterUnits="userSpaceOnUse" x="-1500" y="-1800" width="4000" height="3900" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid})">{svg}</g></g>')


def silueta(svg, uid, color="#0c1024", op=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return _matriz(svg, uid + "sil", " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0", op)


def tenido(svg, uid, color, op=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    m = " ".join(f"{v * .28:.3f} {v * .8:.3f} {v * .1:.3f} 0 {v * .1:.3f}" for v in rgb) + " 0 0 0 1 0"
    return _matriz(svg, uid + "tin", m, op)


def nieve(semilla, n=90, velocidad=150, op=0.85, grosor=7, viento=0.25, color="#ffffff"):
    """Copos que caen sin costura: la cortina se repite un periodo arriba."""
    rnd = random.Random(semilla)
    periodo = H + 100
    capas = ""
    for capa, (g, v, o_) in enumerate(((grosor, 1.0, op), (grosor * 1.9, 1.7, op * .6))):
        d = ""
        for _ in range(n if capa == 0 else n // 5):
            x, y = rnd.uniform(-400, W + 100), rnd.uniform(0, periodo)
            for k in (0, 1):
                d += f"M {f(x - viento * periodo * k)} {f(y - periodo * k)} h 0.1 "
        dur = periodo / (velocidad * v)
        capas += (f'<g><path d="{d}" fill="none" stroke="{color}" stroke-width="{f(g)}" stroke-linecap="round" '
                  f'opacity="{f(o_)}"/><animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" '
                  f'repeatCount="indefinite" values="0 0;{f(viento * periodo)} {periodo}"/></g>')
    return capas


def cielo(uid, hz, paradas):
    return (esc._grad(f"{uid}cielo", paradas)
            + r(esc.X0, hz + 60, esc.X1 - esc.X0, H, paradas[-1][1])
            + r(esc.X0, -200, esc.X1 - esc.X0, hz + 280, f"url(#{uid}cielo)"))


def montes(y, semilla, alto, color, nevado="#e8f2ff", borde=5):
    rnd = random.Random(semilla)
    out, x = "", esc.X0 - 80
    while x < esc.X1:
        w = rnd.randint(260, 400)
        h = rnd.uniform(.55, 1) * alto
        cx = x + w / 2
        out += p_(f"M {f(x - 40)} {y + 40} L {f(cx)} {f(y - h)} L {f(x + w + 40)} {y + 40} Z", color, borde)
        k = 0.32
        izq, der = cx - (w / 2 + 40) * k, cx + (w / 2 + 40) * k
        yk = y - h + (h + 40) * k
        out += p_(f"M {f(cx)} {f(y - h)} L {f(der)} {f(yk)} L {f(cx + (der - cx) * .35)} {f(yk - 24)} L {f(cx)} {f(yk + 10)} "
                  f"L {f(cx - (cx - izq) * .4)} {f(yk - 22)} L {f(izq)} {f(yk)} Z", nevado, borde - 1)
        x += w * rnd.uniform(.55, .8)
    return out


def pino(x, base, s, color="#1c3a52", nieve_="#dcebff", mece=True, fase=0.0):
    out = r(-14, -40, 28, 60, "#3a2a26", 5)
    for i, (w, y, h) in enumerate(((150, -30, 130), (118, -108, 120), (84, -180, 110))):
        out += p_(f"M {-w} {y} L 0 {y - h} L {w} {y} Q {w * .4} {y - 26} 0 {y - 6} Q {-w * .4} {y - 26} {-w} {y} Z", color, 7)
        out += p_(f"M {-w * .55} {y - h * .46} L 0 {y - h} L {w * .55} {y - h * .46} Q {w * .2} {y - h * .36} 0 {y - h * .56} "
                  f"Q {-w * .25} {y - h * .38} {-w * .55} {y - h * .46} Z", nieve_)
    mov = ciclo("rotate", ["-0.8", "0.8", "-0.8"], 3.4 + fase % 1.3, fase) if mece else ""
    return f'<g transform="translate({f(x)} {f(base)}) scale({f(s)})"><g>{mov}{out}</g></g>'


def suelo_nieve(y, color="#dbe8f7", sombra="#a9c0e0", uid="s"):
    return (p_(f"M {esc.X0} {y} Q 260 {y - 36} 520 {y - 6} Q 800 {y + 26} {esc.X1} {y - 30} V {H + 160} H {esc.X0} Z", color, 7)
            + p_(f"M {esc.X0} {y + 170} Q 340 {y + 100} 700 {y + 180} Q 920 {y + 220} {esc.X1} {y + 150} V {H + 160} H {esc.X0} Z", sombra)
            + p_(f"M {esc.X0} {y + 380} Q 500 {y + 300} {esc.X1} {y + 400} V {H + 160} H {esc.X0} Z", oscuro(sombra, 0.22)))


def bosque(uid, hz=860, noche=False, claro_=True, semilla=3):
    cols = ([(0, "#070c22"), (0.6, "#1c2c52"), (1, "#4a6a98")] if noche
            else [(0, "#3a5a92"), (0.6, "#9ec0e8"), (1, "#f2e6c8")])
    fondo = (cielo(uid, hz, cols)
             + atm.brillo(uid + "sol", 760, hz - 440, 330, 330, "#dff0ff" if noche else "#ffe9b0", 0.7)
             + f'<circle cx="760" cy="{hz - 440}" r="62" fill="{"#e8f2ff" if noche else "#fff0c8"}"/>'
             + montes(hz - 30, semilla, 330, "#2c4068" if noche else "#6a86b8", "#9ab4dc" if noche else "#eef5ff"))
    rnd = random.Random(semilla + 5)
    for i in range(12):
        x = -60 + i * 104 + rnd.randint(-20, 20)
        fondo += pino(x, hz + rnd.randint(-10, 24), rnd.uniform(.6, .9), "#22405e" if noche else "#3f6488",
                      "#a8c4e8" if noche else "#e4f0ff", False)
    medio = suelo_nieve(hz + 40, "#b4c8ec" if noche else "#e4eefb", "#8aa4d0" if noche else "#b6cbea")
    for i, (x, s) in enumerate(((-10, 1.9), (1040, 2.1), (130, 1.25), (900, 1.3))):
        if claro_ or i < 2:
            medio += pino(x, hz + 130 + (i < 2) * 60, s, "#14283e" if noche else "#24465f", fase=i * .7)
    return esc.Capas(fondo, medio, "")


def cabana(uid, x, base, s):
    out = atm.brillo(uid + "luz", x, base - 90 * s, 340 * s, 260 * s, "#ffb04a", 0.6)
    g = r(-170, -190, 340, 200, "#7a5238", 8)
    for y in (-150, -108, -66, -24):
        g += p_(f"M -170 {y} H 170", borde=6, color="#4a2e1e")
    g += r(-46, -130, 92, 140, "#3a2418", 7, 40)
    g += r(66, -140, 74, 68, "#ffc24a", 7) + p_("M 103 -140 V -72 M 66 -106 H 140", borde=6, color="#3a2418")
    g += p_("M -220 -170 L 0 -340 L 220 -170 Z", "#4a3024", 8)
    g += p_("M -236 -172 L 0 -356 L 236 -172 L 206 -160 Q 190 -196 160 -188 L 0 -306 L -150 -196 Q -190 -200 -206 -160 Z", "#eef5ff", 7)
    g += r(-130, -320, 44, 80, "#5a4a48", 7)
    return (out + f'<g transform="translate({x} {base}) scale({s})">{g}</g>'
            + atm.humo(uid + "h", x - 108 * s, base - 330 * s, "#c8d4ea", 6, 300, 4.2, 1.0))


def fuego(uid, x, y, s=1.0, semilla=1):
    out = atm.brillo(uid + f"fu{semilla}", x, y - 50 * s, 220 * s, 200 * s, "#ff9a3a", 0.65)
    rnd = random.Random(semilla)
    for col, w, h, per in (("#d8501a", 130, 190, 0.8), ("#ff8a22", 92, 140, 0.62), ("#ffd23f", 48, 80, 0.47)):
        d = (f"M {-w / 2} 0 C {-w * .6} {-h * .4} {-w * .1} {-h * .45} {-w * .22} {-h * .78} "
             f"C {w * .02} {-h * .62} {w * .12} {-h * .8} {w * .06} {-h} C {w * .42} {-h * .68} {w * .2} {-h * .5} {w * .42} {-h * .62} "
             f"C {w * .66} {-h * .3} {w * .55} {-h * .1} {w / 2} 0 Q 0 {h * .16} {-w / 2} 0 Z")
        out += (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>'
                f'{ciclo("scale", ["1 1", "0.93 1.12", "1.05 0.92", "1 1"], per, rnd.random())}'
                f'<path d="{d}" fill="{col}"/></g></g>')
    return out


def lago(uid, hz=800):
    """El lago de los Nueve con la serpiente del mundo en el horizonte."""
    fondo = (cielo(uid, hz, [(0, "#20386a"), (0.6, "#6f98cc"), (1, "#f4dcae")])
             + atm.brillo(uid + "sol", 300, hz - 100, 420, 260, "#ffd98a", 0.75)
             + montes(hz, 11, 260, "#4a6498"))
    # serpiente: dos lomos que salen del agua y el cuello con la cabeza
    cuerpo = "#2f6a68"
    lomos = ""
    for x, rx, ry in ((150, 130, 150), (420, 100, 100)):
        d = f"M {x - rx} {hz + 30} C {x - rx} {hz - ry * 1.3} {x + rx} {hz - ry * 1.3} {x + rx} {hz + 30}"
        lomos += p_(d, borde=78, color=TINTA) + p_(d, borde=64, color=cuerpo)
        for k in (-.5, 0, .5):
            yy = hz + 30 - ry * (1.3 * .75) * (1 - k * k * .8)
            lomos += p_(f"M {x + rx * k - 20} {yy - 26} L {x + rx * k} {yy - 68} L {x + rx * k + 22} {yy - 24} Z", "#1f4a4e", 5)
    cuello = f"M 790 {hz + 60} C 840 {hz - 120} 660 {hz - 210} 760 {hz - 390}"
    cabeza = (p_(f"M 700 {hz - 400} C 690 {hz - 480} 800 {hz - 500} 850 {hz - 450} L 968 {hz - 392} "
                 f"Q 978 {hz - 362} 942 {hz - 356} L 830 {hz - 360} C 790 {hz - 320} 708 {hz - 330} 700 {hz - 400} Z", cuerpo, 8)
              + p_(f"M 722 {hz - 448} L 668 {hz - 512} L 748 {hz - 478} L 736 {hz - 540} L 790 {hz - 482} Z", "#1f4a4e", 6)
              + atm.brillo(uid + "ojo", 812, hz - 430, 46, 36, "#ffd23f", 0.9)
              + f'<ellipse cx="812" cy="{hz - 430}" rx="17" ry="11" fill="#ffd23f" stroke="{TINTA}" stroke-width="5"/>'
              + p_(f"M 850 {hz - 372} L 952 {hz - 378}", borde=6))
    serp = (lomos + f'<g transform="translate(-85 0)">{p_(cuello, borde=104, color=TINTA)}{p_(cuello, borde=90, color=cuerpo)}{cabeza}</g>')
    serp = f'<g>{ciclo("translate", ["0 0", "0 16", "0 0"], 3.2)}{serp}</g>'
    agua = (esc._grad(f"{uid}agua", [(0, "#7aa0c8"), (0.3, "#35588c"), (1, "#142446")])
            + r(esc.X0, hz + 20, esc.X1 - esc.X0, H, f"url(#{uid}agua)", 6))
    rnd = random.Random(8)
    brillos = ""
    for _ in range(34):
        x, y = rnd.uniform(0, W), rnd.uniform(hz + 50, hz + 420)
        brillos += f"M {f(x)} {f(y)} h {rnd.randint(30, 90)} "
    agua += f'<g>{ciclo("translate", ["0 0", "26 0", "0 0"], 4)}{p_(brillos, borde=6, color="#c8dcf4", op=0.45)}</g>'
    return esc.Capas(fondo, serp + agua, "")


def mimir(uid, x, y, s, expr="neutral", giro=0.1):
    """La cabeza que Kratos lleva colgada: cuerda arriba y barba larga."""
    cab = escribir([cara.cabeza(MIMIR, giro, expr, (0, 0), uid + "mi", 5.5 / max(s, .5), -1)])
    cuerda = p_("M -40 -96 Q 0 -190 0 -230 M 40 -96 Q 4 -180 0 -230", borde=13, color="#7a5a34")
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>{ciclo("rotate", ["-6 0 -230", "6 0 -230", "-6 0 -230"], 2.2)}'
            f'{cuerda}{cab}</g></g>')


def _actor_suelto(uid, actor, enc, dur):
    return Plano(uid + "x", dur)._actor(0, actor, enc)


def cenizas(semilla, x, y, t, dur, n=60, alcance=(420, -380), color="#f4ead2", radio=(3, 8), borde=0):
    """Motas que salen de (x, y) desde `t` y se van con el viento."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        t0 = t + rnd.random() * max(0.2, dur - t - 1.0)
        dx, dy = alcance[0] * rnd.uniform(.3, 1.2), alcance[1] * rnd.uniform(.2, 1.3)
        out += (f'<circle cx="{f(x + rnd.uniform(-20, 20))}" cy="{f(y + rnd.uniform(-10, 10))}" r="{f(rnd.uniform(*radio))}" stroke="{TINTA}" stroke-width="{borde}" '
                f'fill="{color}" opacity="0">'
                f'<animate attributeName="opacity" begin="{f(t0)}s" dur="1.6s" keyTimes="0;0.15;1" values="0;1;0"/>'
                f'<animateTransform attributeName="transform" type="translate" begin="{f(t0)}s" dur="1.6s" fill="freeze" '
                f'calcMode="spline" keyTimes="0;1" keySplines="0.2 0.6 0.5 1" values="0 0;{f(dx)} {f(dy)}"/></circle>')
    return out


def aura(uid, x, y, rx, ry, color, t=0.0, op=0.85):
    g = (atm.brillo(uid, x, y, rx, ry, color, op))
    pulso = f'<g>{ciclo("translate", ["0 0", "0 -10", "0 0"], 1.4)}{g}</g>'
    return aparece(pulso, t, 0.6)


# ================================================================ planos

def S001():
    """Gancho: Atreus abre los ojos en primer plano y tras él crece una sombra con cuernos."""
    uid, dur = "S001", DUR["S001"]
    fondo = (cielo(uid, 1000, [(0, "#060a1e"), (0.55, "#14305a"), (1, "#4a78a8")])
             + atm.brillo(uid + "v", 512, 620, 520, 640, "#2fbf7a", 0.55))
    cuernos = (p_("M 390 560 C 260 540 170 420 215 215 C 250 340 330 390 430 420 Z", "#0a1a1a", 9, "#ffd23f")
               + p_("M 634 560 C 764 540 854 420 809 215 C 774 340 694 390 594 420 Z", "#0a1a1a", 9, "#ffd23f")
               + p_("M 330 880 C 300 560 380 390 512 385 C 644 390 724 560 694 880 L 880 1020 L 900 1600 L 124 1600 L 144 1020 Z",
                    "#0a1a1a", 9, "#ffd23f"))
    ojos = p_("M -58 0 Q 0 -34 58 -22 Q 8 30 -58 0 Z", "#5cffa0")
    ojos_sombra = (f'<g transform="translate(410 545)">{ojos}</g><g transform="translate(614 545) scale(-1 1)">{ojos}</g>')
    sombra = anim("translate", [0, 0.2, 2.2], ["0 330", "0 260", "0 0"], dur,
                  cuernos + aparece(atm.brillo(uid + "oj", 512, 535, 250, 90, "#5cffa0", 0.7) + ojos_sombra, 1.6, 0.4), LLEGA)
    base = POSES["de_pie"]
    at = Actor(ATREUS, base.con(cabeza_baja=14), Vista(giro=8), "cerrados", borde="#8fe8ff", luz=-1, claves=[
        (0.15, {}), (0.45, {"pose": base, "expresion": "sorpresa"}), (1.7, {"expresion": "sorpresa"}),
        (2.4, {"pose": base.con(cabeza_baja=8, cabeza_ladeo=-7), "expresion": "desprecio", "mirada": (0.5, 0)})])
    enc = encuadrar("primer", at.esqueleto(), x=390, ajuste=0.75, dy=430)
    padre = Actor(KRATOS, POSES["de_pie"].con(cabeza_baja=10), Vista(giro=-24), "determinacion", (-0.3, 0.2),
                  borde="#5cffa0", luz=1, penumbra=0.3, claves=[(2.6, {}), (3.3, {"expresion": "tristeza"})])
    enc_k = Encuadre(805, 1640, 1.32)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=sombra,
                 actores=[(padre, enc_k, transforma("translate", [0, 0.8], ["170 0", "0 0"], dur, LLEGA)),
                          (at, enc, transforma("translate", [0, 0.45], ["0 60", "0 0"], dur, LLEGA))],
                 atmosfera=destello(0.3, "#bfffe0", 0.55) + nieve(1, 70, 170), vineta=0.65, foco=(460, 750), t_foto=3.0)


def _olimpo_ardiendo(uid):
    g = (atm.brillo(uid + "oa", 512, 380, 540, 330, "#ff6a2a", 0.95)
         + p_("M 170 470 Q 330 380 430 420 L 512 340 L 610 430 Q 740 380 880 480 Z", "#4a1a22", 7))
    for i, (x, h) in enumerate(((340, 130), (420, 170), (512, 90), (604, 180), (690, 120))):
        g += r(x - 22, 400 - h, 44, h, "#5a2228", 6) + r(x - 34, 400 - h - 22, 68, 24, "#5a2228", 6)
    g += fuego(uid, 300, 450, .9, 2) + fuego(uid, 520, 380, 1.1, 3) + fuego(uid, 740, 460, .95, 4)
    return g


def S002():
    """Primer plano de Kratos mayor; el recuerdo del Olimpo ardiendo se apaga y cae la nieve."""
    uid, dur = "S002", DUR["S002"]
    frio = (cielo(uid, 1000, [(0, "#101c3c"), (0.6, "#3a5a8a"), (1, "#a8c4e4")]) + montes(1100, 7, 420, "#24385e"))
    fuego_ = se_va(r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#2a0a12") + _olimpo_ardiendo(uid), 1.2, 0.8)
    base = POSES["de_pie"].con(cabeza_baja=6)
    kr = Actor(KRATOS, base.con(cabeza_baja=16), Vista(giro=14), "cerrados", borde="#ff9a4a", luz=1, claves=[
        (0.5, {}), (1.1, {"pose": base, "expresion": "tristeza"}), (1.9, {"expresion": "determinacion", "mirada": (-0.3, 0)})])
    enc = encuadrar("primer", kr.esqueleto(), x=500, ajuste=0.88, dy=320)
    return Plano(uid, dur, esc.Capas(frio + fuego_, "", ""), actores=[(kr, enc)],
                 atmosfera=aparece(nieve(2, 80, 160), 0.9, 0.8) + atm.polvo(4, 20, "#ffb35a", 300, 1100, 0.8),
                 rotulos=[rotulo("AÑOS DESPUÉS", 320, 84, t=0.3, caja=ORO)], vineta=0.6, foco=(500, 700), t_foto=1.7)


def S003():
    """Gran general: la cabaña escondida entre pinos; Kratos, diminuto, llega con leña."""
    uid, dur = "S003", DUR["S003"]
    escena = bosque(uid, 800, noche=True, semilla=13)
    casa = cabana(uid, 620, 930, 0.82)
    bosque_ = "".join(pino(x, y, s, "#18344e", fase=i * .5) for i, (x, y, s) in enumerate(
        ((330, 900, 1.05), (880, 920, 1.15), (440, 870, .75), (820, 860, .8))))
    lena = ("".join(p_(f"M {-110 + i * 6} {-500 - i * 34} L {110 + i * 6} {-540 - i * 34}", borde=38, color=TINTA)
                    + p_(f"M {-110 + i * 6} {-500 - i * 34} L {110 + i * 6} {-540 - i * 34}", borde=26, color="#8a5a34")
                    for i in range(3)))
    anda = POSES["caminar"].con(brazo_b=((60, 30), (170, 20)), mano_b="puno")
    kr = figura(KRATOS, anda, 0, 0, 1.0, uid + "k", 62, "determinacion")
    kr = (f'<g transform="translate(330 1190) scale(0.46)">{lena}{kr}</g>')
    kr = anim("translate", [0, dur], ["-60 14", "90 -34"], dur,
              f'<g>{ciclo("translate", ["0 0", "0 -9", "0 0"], 0.5)}{kr}</g>', "0.3 0.2 0.7 0.8")
    huellas = "".join(f'<ellipse cx="{f(150 + i * 36)}" cy="{f(1215 - i * 10 + (i % 2) * 18)}" rx="17" ry="8" fill="#6a84b4"/>' for i in range(9))
    frente = pino(-90, 1600, 2.6, "#0a1830", "#8aa8d8", fase=.3) + pino(1100, 1620, 2.6, "#0a1830", "#8aa8d8", fase=1.1)
    return Plano(uid, dur, escena, detras=casa + bosque_ + huellas + kr, delante=frente,
                 atmosfera=atm.niebla(uid, 3, 900, "#9ab8e8", 0.35, 5, 90) + nieve(3, 110, 140),
                 vineta=0.6, foco=(560, 850), t_foto=1.8)


def S004():
    """General cálido: la nueva familia junto al fuego; un viento frío lo apaga al final."""
    uid, dur = "S004", DUR["S004"]
    escena = bosque(uid, 820, noche=True, semilla=23)
    casa = cabana(uid, 512, 870, 1.25)
    sienta = POSES["sentado"]
    faye = Actor(FAYE, sienta.con(cabeza_ladeo=8), Vista(giro=28), "feliz", (0.4, 0), borde="#ffb04a", luz=1,
                 claves=[(1.6, {}), (2.2, {"pose": sienta.con(cabeza_ladeo=-6)})])
    at = Actor(ATREUS, sienta, Vista(giro=0), "feliz", borde="#ffb04a", luz=1, fase=.6, claves=[
        (0.5, {}), (1.1, {"pose": sienta.con(brazo_b=((70, 40), (150, 20)), mano_b="abierta", cabeza_ladeo=-8)}),
        (2.0, {"pose": sienta.con(cabeza_giro=-18), "mirada": (-0.5, -0.2)})])
    kr = Actor(KRATOS, sienta.con(cabeza_baja=8), Vista(giro=-28), "neutral", (-0.4, 0), borde="#ffb04a", luz=-1,
               fase=1.1, claves=[(2.0, {}), (2.6, {"expresion": "tristeza"})])
    tronco = lambda x, w: r(x - w / 2, 1140, w, 74, "#6a4226", 8, 36)
    asientos = tronco(225, 250) + tronco(805, 270) + tronco(512, 180)
    frio = aparece(r(0, 0, W, H, "#1a3a78", op=0.45), dur - 1.1, 0.8)
    return Plano(uid, dur, escena, detras=casa + asientos,
                 actores=[(faye, Encuadre(245, 1270, 0.72)), (at, Encuadre(512, 1275, 0.64)), (kr, Encuadre(790, 1290, 0.78))],
                 delante=se_va(fuego(uid, 515, 1300, 1.0, 7), dur - 0.7, 0.6, 1),
                 atmosfera=atm.polvo(9, 26, "#ffcf7a", 800, 1300, 0.9) + frio + nieve(4, 60, 130),
                 vineta=0.65, foco=(512, 860), t_foto=1.5)


def _pira_base(y):
    out = ""
    for i, (yy, x0, x1) in enumerate(((y + 200, 110, 914), (y + 130, 150, 880), (y + 62, 130, 900))):
        d = f"M {x0} {yy} L {x1} {yy + (10 if i % 2 else -10)}"
        out += p_(d, borde=84, color=TINTA) + p_(d, borde=68, color="#6a4024" if i % 2 else "#7a4c2a")
        for x in (x0, x1):
            yyy = yy if x == x0 else yy + (10 if i % 2 else -10)
            out += f'<circle cx="{x}" cy="{yyy}" r="30" fill="#c99a68" stroke="{TINTA}" stroke-width="7"/><circle cx="{x}" cy="{yyy}" r="13" fill="none" stroke="#8a5a34" stroke-width="5"/>'
    return out


def S005():
    """Picado cercano: Faye descansa sobre la pira, con la nieve cayéndole encima."""
    uid, dur = "S005", DUR["S005"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#8ea8d0") + suelo_nieve(330, "#c4d6f0", "#9ab2da")
             + atm.brillo(uid + "l", 500, 760, 560, 420, "#ffd9a0", 0.5))
    y = 760
    troncos = _pira_base(y)
    pelo = p_(f"M 330 {y - 130} C 150 {y - 190} 70 {y - 40} 110 {y + 70} C 60 {y + 100} 90 {y + 160} 50 {y + 190} "
              f"C 200 {y + 190} 250 {y + 90} 330 {y + 90} Z", "#c2501f", 8)
    cuerpo = (p_(f"M 410 {y - 70} C 560 {y - 130} 700 {y - 40} 790 {y - 48} C 870 {y - 80} 960 {y - 40} 950 {y + 30} "
                 f"C 930 {y + 90} 700 {y + 110} 440 {y + 90} Z", "#e4ddcc", 9)
              + "".join(p_(f"M {x} {y - 66 + k} Q {x + 36} {y + 10} {x - 6} {y + 96}", borde=9, color="#b4a88e")
                        for x, k in ((520, -16), (650, 2), (780, 12), (880, 6)))
              + p_(f"M 470 {y - 30} Q 560 {y + 20} 640 {y - 4}", borde=34, color="#356a78")
              + f'<circle cx="640" cy="{y - 6}" r="30" fill="#f4d0b8" stroke="{TINTA}" stroke-width="7"/>')
    cab = escribir([cara.pelo_detras(FAYE, 0)]) + escribir([cara.cabeza(FAYE, 0.0, "cerrados", (0, 0), uid + "f", 6, -1)])
    cabeza = f'<g transform="translate(300 {y - 40}) rotate(-62) scale(1.28)">{cab}</g>'
    flor = "".join(f'<g transform="translate({x} {yy})">' + "".join(f'<circle cx="{f(16 * math.cos(k * 1.256))}" cy="{f(16 * math.sin(k * 1.256))}" r="13" fill="#e8f4ff" stroke="{TINTA}" stroke-width="4"/>' for k in range(5)) + '<circle r="10" fill="#ffd23f"/></g>'
                   for x, yy in ((560, y + 66), (610, y + 82), (470, y + 76)))
    llamas = aparece(fuego(uid, 180, y + 290, 1.3, 11) + fuego(uid, 350, y + 310, .95, 14) + fuego(uid, 540, y + 300, 1.5, 12)
                     + fuego(uid, 710, y + 310, 1.0, 15) + fuego(uid, 870, y + 290, 1.3, 13), 1.3, 0.9)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=troncos + pelo + cuerpo + cabeza + flor, delante=llamas,
                 atmosfera=nieve(5, 80, 110, grosor=9) + atm.polvo(6, 24, "#ffb35a", 600, 1200, 0.8),
                 rotulos=[rotulo("FAYE", 340, 110, t=0.4, caja="#e8804a")], vineta=0.55, foco=(420, 720), t_foto=2.2)


def _mano_grande(uid, x, y, espejo, piel):
    """Mano en primer término que sostiene: antebrazo, palma y dedos."""
    g = detalle.brazo((x - 430, y + 430), (x - 110, y + 120), piel, CUERO, 9)
    g += detalle.palma((x - 110, y + 120), 76, (x - 20, y + 66), 92, piel, 9)
    for i, (a, b, c) in enumerate((((-40, 40), (80, 80), (150, 66)), ((-66, 74), (46, 130), (130, 128)),
                                   ((-92, 106), (4, 170), (88, 182)))):
        g += detalle.dedo([(x + a[0], y + a[1]), (x + b[0], y + b[1]), (x + c[0], y + c[1])], [36, 32, 27], piel, 9, False)
    g += detalle.dedo([(x - 110, y + 60), (x - 92, y - 44), (x - 30, y - 82)], [40, 34, 28], piel, 9)
    return f'<g transform="translate({f(2 * x)} 0) scale(-1 1)">{g}</g>' if espejo else g


def S006():
    """Detalle: las manos de Kratos sostienen la bolsa de cenizas y la runa se enciende."""
    uid, dur = "S006", DUR["S006"]
    fondo = (cielo(uid, 900, [(0, "#0c1430"), (0.6, "#2c4470"), (1, "#6a8ab8")])
             + atm.brillo(uid + "c", 512, 720, 500, 520, "#ffd98a", 0.55) + montes(1420, 31, 420, "#1c2c50", "#7a98c8"))
    bolsa = (p_("M 420 500 C 330 560 280 720 300 830 C 320 940 430 970 520 965 C 640 970 730 920 738 820 "
                "C 746 700 690 560 604 500 Z", "#8a5a34", 10)
             + p_("M 420 505 C 440 455 400 420 390 390 L 462 415 L 500 370 L 540 412 L 626 384 C 610 430 580 460 604 505 Z", "#a87244", 9)
             + p_("M 412 500 Q 512 540 612 500", borde=26, color="#d8b46a") + p_("M 430 516 q -40 90 -20 150", borde=12, color="#d8b46a")
             + p_("M 340 700 Q 360 600 420 545", borde=16, color="#b98252", op=0.8)
             + p_("M 650 640 Q 700 760 660 880", borde=30, color="#6a4226", op=0.7))
    runa = (atm.brillo(uid + "r", 516, 740, 170, 190, "#ffd23f", 0.9)
            + p_("M 516 640 V 850 M 516 690 L 580 640 M 516 690 L 452 640 M 516 790 L 574 835", borde=28, color=TINTA)
            + p_("M 516 640 V 850 M 516 690 L 580 640 M 516 690 L 452 640 M 516 790 L 574 835", borde=15, color="#ffe680"))
    manos_ = (_mano_grande(uid, 292, 880, False, KRATOS.piel) + _mano_grande(uid, 732, 880, True, KRATOS.piel))
    conjunto = anim("translate", [0, 0.6], ["0 120", "0 0"], dur,
                    bolsa + aparece(runa, 0.7, 0.6) + manos_)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=conjunto + cenizas(61, 515, 385, 0.2, dur, 70, (300, -260)),
                 atmosfera=nieve(6, 60, 120), vineta=0.65, foco=(512, 700), t_foto=2.4)


def S007():
    """Gran general en contrapicado: el pico más alto, con luz dorada en la cima."""
    uid, dur = "S007", DUR["S007"]
    fondo = (cielo(uid, 1200, [(0, "#122050"), (0.5, "#4a78b8"), (1, "#c8ddf4")])
             + atm.brillo(uid + "c", 540, 450, 420, 330, "#ffd98a", 0.95) + montes(1110, 41, 360, "#6a88bc"))
    rayos = "".join(f'<path d="M 540 450 L {f(540 + 640 * math.cos(a - .06))} {f(450 + 640 * math.sin(a - .06))} '
                    f'L {f(540 + 640 * math.cos(a + .06))} {f(450 + 640 * math.sin(a + .06))} Z" fill="#ffe9b0" opacity="0.2"/>'
                    for a in (math.tau * i / 12 for i in range(12)))
    rayos = f'<g transform="translate(540 450)"><g>{ciclo("rotate", ["0", "30"], 6, 0, "0 0 1 1")}<g transform="translate(-540 -450)">{rayos}</g></g></g>'
    pico = (p_("M 40 1600 L 300 900 L 380 930 L 470 640 L 540 450 L 610 620 L 660 590 L 750 900 L 800 880 L 1010 1600 Z", "#34507e", 10)
            + p_("M 540 450 L 610 620 L 660 590 L 700 740 L 640 700 L 600 800 L 545 690 L 490 780 L 450 700 L 470 640 Z", "#f4f9ff", 8)
            + p_("M 540 450 L 560 700 L 640 940 L 600 1200 L 760 1600 L 1010 1600 L 800 880 L 750 900 L 660 590 L 610 620 Z", "#243a62", op=0.75)
            + p_("M 300 900 L 380 930 L 360 1010 L 330 980 L 280 1040 Z", "#e4efff", 6))
    camino = "M 330 1280 C 520 1230 620 1150 480 1080 C 360 1010 440 950 560 920 C 660 880 500 820 520 750 C 540 680 530 580 540 480"
    ruta = (f'<path d="{camino}" fill="none" stroke="{ORO}" stroke-width="13" stroke-linecap="round" stroke-dasharray="4 34" '
            f'opacity="0"><set attributeName="opacity" to="1" begin="0.4s" fill="freeze"/>'
            f'<animate attributeName="stroke-dashoffset" dur="1s" repeatCount="indefinite" values="38;0"/></path>')
    estrella = aparece(anim("translate", [0.9, 1.4], ["0 -40", "0 0"], dur,
                            atm.brillo(uid + "e", 540, 440, 90, 90, "#ffffff", 1.0)
                            + p_("M 540 370 L 556 424 L 610 440 L 556 456 L 540 510 L 524 456 L 470 440 L 524 424 Z", "#fff6c8", 6)), 0.9, 0.3)
    ladera = p_("M -140 1340 Q 200 1180 470 1330 Q 620 1420 1160 1300 V 1700 H -140 Z", "#e4eefb", 9)
    viaj = (silueta(figura(KRATOS, POSES["de_pie"], 420, 1335, 0.25, uid + "k", 140), uid + "k")
            + silueta(figura(ATREUS, POSES["de_pie"], 525, 1338, 0.21, uid + "a", 140), uid + "a"))
    sube = anim("translate", [0, dur], ["0 -30", "0 26"], dur,
                pico + ruta + estrella, "0.4 0 0.4 1")
    return Plano(uid, dur, esc.Capas(fondo + rayos, sube, ""), detras=ladera + viaj,
                 delante=pino(70, 1600, 2.3, "#101f38", "#a8c4e8") + pino(980, 1620, 2.1, "#101f38", "#a8c4e8", fase=1),
                 atmosfera=nieve(7, 70, 170, viento=0.55), vineta=0.55, foco=(540, 560), t_foto=2.3)


def S008():
    """Americano: padre e hijo se ponen en marcha junto al lago de la serpiente."""
    uid, dur = "S008", DUR["S008"]
    escena = lago(uid, 800)
    orilla = p_("M -140 1190 Q 300 1110 620 1170 Q 900 1210 1160 1130 V 1700 H -140 Z", "#e4eefb", 8) \
        + p_("M -140 1360 Q 500 1290 1160 1380 V 1700 H -140 Z", "#b6cbea")
    base = POSES["de_pie"]
    at = Actor(ATREUS, base, Vista(giro=10), "determinacion", borde="#ffd98a", luz=-1, claves=[
        (0.4, {}), (1.0, {"pose": base.con(brazo_a=((40, 30), (130, 30)), mano_a="puno", cabeza_ladeo=-6), "expresion": "feliz"}),
        (2.0, {"pose": base.con(brazo_a=((40, 30), (130, 30)), mano_a="puno", cabeza_giro=20), "expresion": "feliz", "mirada": (0.6, -0.4)})])
    kb = POSES["de_pie"].con(objeto="hacha", brazo_b=((24, 10), (30, 30)), mano_b="puno", mano_a="puno", cabeza_baja=8)
    kr = Actor(KRATOS, kb, Vista(giro=-20), "determinacion", (-0.2, 0.1), borde="#ffd98a", luz=-1, fase=.9)
    return Plano(uid, dur, escena, detras=orilla,
                 actores=[(kr, Encuadre(750, 1500, 1.04), transforma("translate", [0, 0.8], ["140 0", "0 0"], dur, LLEGA)),
                          (at, Encuadre(315, 1440, 1.06), transforma("translate", [0, 0.6], ["-160 0", "0 0"], dur, LLEGA))],
                 atmosfera=nieve(8, 70, 130),
                 rotulos=[rotulo("ATREUS", 318, 96, t=0.35, x=350, caja="#8fd06a")],
                 vineta=0.5, foco=(450, 800), t_foto=1.6)


def S009():
    """Sobre el hombro: la espalda enorme del padre y, lejos, el niño que no sabe qué decir."""
    uid, dur = "S009", DUR["S009"]
    escena = bosque(uid, 700, semilla=33)
    base = POSES["de_pie"].con(brazo_a=((12, 18), (-30, 40)), brazo_b=((12, 18), (-30, 40)), mano_a="puno", mano_b="puno", cabeza_baja=10)
    at = Actor(ATREUS, base, Vista(giro=14), "tristeza", (0.5, -0.6), borde="#dff0ff", luz=-1, claves=[
        (0.5, {}), (1.0, {"pose": base.con(cabeza_baja=-4, cabeza_ladeo=8), "expresion": "neutral"}),
        (1.8, {"pose": base.con(cabeza_baja=18, cabeza_giro=-16), "expresion": "tristeza", "mirada": (-0.4, 0.7)})])
    espalda = Actor(KRATOS, POSES["de_pie"].con(cabeza_baja=6), Vista(giro=152), "neutral", borde="#8fc8ff", luz=1,
                    penumbra=0.28, parpadeos=(), claves=[(1.5, {}), (2.4, {"pose": POSES["de_pie"].con(cabeza_baja=6, cabeza_giro=-34)})])
    huellas = "".join(f'<ellipse cx="{f(520 + (i % 2) * 40 + i * 6)}" cy="{f(1140 + i * 62)}" rx="{20 + i * 4}" ry="{9 + i * 2}" fill="#9ab4de"/>' for i in range(6))
    return Plano(uid, dur, escena, detras=huellas,
                 actores=[(at, Encuadre(660, 1190, 0.72), transforma("translate", [0, 0.5], ["70 0", "0 0"], dur, LLEGA)),
                          (espalda, Encuadre(215, 1760, 1.5), transforma("translate", [0, 0.7], ["-90 20", "0 0"], dur, LLEGA))],
                 atmosfera=nieve(9, 90, 130), vineta=0.6, foco=(640, 750), t_foto=1.4)


def S010():
    """Primer plano de noche: Kratos calla; a su espalda asoma la sombra roja de quien fue."""
    uid, dur = "S010", DUR["S010"]
    fondo = (cielo(uid, 1100, [(0, "#04081a"), (0.6, "#101c3c"), (1, "#24365e")])
             + atm.brillo(uid + "f", 260, 1250, 620, 640, "#ff8a2a", 0.6))
    viejo = figura(KRATOS, POSES["decidido"], 0, 0, 1.0, uid + "v", -10, "furia", 1, respira=False)
    viejo = silueta(viejo, uid + "v", "#8a1622")
    ojos = (f'<g>{ciclo("translate", ["0 0", "0 -6", "0 0"], 1.6)}<ellipse cx="742" cy="318" rx="24" ry="9" fill="#ffd23f"/>'
            f'<ellipse cx="818" cy="318" rx="24" ry="9" fill="#ffd23f"/></g>')
    hojas_ = ""
    for k in (-1, 1):
        # la pareja de hojas cruzada a la espalda: asoman por encima de los hombros
        hoja = (p_("M -16 120 V -40 H 16 V 120 Z", "#6a2a1e", 7)
                + p_("M -44 -36 H 44 V -12 H -44 Z", "#e0a23c", 7)
                + p_("M -30 -36 C -52 -170 -30 -300 70 -392 C 44 -300 96 -250 74 -170 C 62 -116 44 -76 30 -36 Z", "#d8d2cc", 8)
                + p_("M 70 -392 C 44 -300 96 -250 74 -170 C 62 -116 44 -76 30 -36 L 12 -36 C 46 -130 50 -260 70 -392 Z", "#ff7a2a")
                + p_("M 0 120 q 20 50 -6 96", borde=13, color="#aeb4c4"))
        hojas_ += f'<g transform="translate({770 + k * 46} 640) rotate({k * 22}) scale({k * 1.15} 1.15)">{hoja}</g>'
    sombra = aparece(anim("translate", [0.4, 1.4], ["80 40", "0 0"], dur,
                          atm.brillo(uid + "s", 770, 430, 340, 420, "#c2202a", 0.75)
                          + hojas_ + f'<g transform="translate(770 1270) scale(1.55)">{viejo}</g>' + ojos), 0.4, 0.8)
    base = POSES["de_pie"].con(cabeza_baja=12)
    kr = Actor(KRATOS, base, Vista(giro=-22), "tristeza", (0, 0.4), borde="#ff9a3a", luz=-1, claves=[
        (0.3, {}), (0.8, {"pose": base.con(cabeza_baja=6), "expresion": "determinacion", "mirada": (-0.8, 0)}),
        (1.6, {"pose": base.con(cabeza_baja=6), "mirada": (0.8, 0)}),
        (2.4, {"pose": base.con(cabeza_baja=14, cabeza_ladeo=6), "expresion": "tristeza", "mirada": (0, 0.5)})])
    enc = encuadrar("primer", kr.esqueleto(), x=370, ajuste=0.74, dy=480)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=sombra, actores=[(kr, enc)],
                 atmosfera=atm.polvo(10, 34, "#ffb35a", 500, 1400, 0.9) + nieve(10, 40, 100),
                 vineta=0.72, foco=(440, 760), t_foto=2.0)


def S011():
    """Contrapicado: los dos, padre e hijo, envueltos en luz divina; al niño se le encienden los ojos."""
    uid, dur = "S011", DUR["S011"]
    fondo = (cielo(uid, 1100, [(0, "#0a0f2c"), (0.55, "#24306a"), (1, "#7a68a8")]) + montes(1180, 51, 380, "#1c2650", "#8a98d0"))
    haces = "".join(f'<path d="M {x - 30} -120 L {x + 30} -120 L {x + w} 1500 L {x - w} 1500 Z" fill="#ffe9a8" opacity="0.14"/>'
                    for x, w in ((200, 190), (520, 90), (830, 170)))
    rayos = aparece(haces, 1.2, 0.4) + destello(1.3, "#fff6c8", 0.5)
    halo_k = aura(uid + "hk", 330, 720, 360, 620, "#ffc83a", 0.15)
    halo_a = aura(uid + "ha", 740, 940, 300, 440, "#ffd23f", 1.3)
    kr = Actor(KRATOS, POSES["decidido"], Vista(giro=16, picado=-14), "determinacion", borde="#ffd23f", luz=1,
               claves=[(0.6, {}), (1.2, {"pose": POSES["decidido"].con(cabeza_giro=14), "mirada": (0.6, 0.3)})])
    b = POSES["de_pie"].con(brazo_a=((20, 30), (-10, 100)), brazo_b=((20, 30), (-10, 100)), mano_a="abierta",
                            mano_b="abierta", cabeza_baja=16)
    at = Actor(ATREUS, b, Vista(giro=-12, picado=-10), "neutral", (0, 0.5), borde="#ffd23f", luz=-1, claves=[
        (1.2, {}), (1.7, {"pose": b.con(cabeza_baja=0), "expresion": "sorpresa", "mirada": (0, 0)})])
    e_a = Encuadre(720, 1420, 0.94)
    cab = e_a.punto(rig.Esqueleto(ATREUS, b.con(cabeza_baja=0), at.vista).marca("ojos"))
    brillo_ojos = aparece("".join(atm.brillo(uid + f"o{k}", cab[0] + k * 32, cab[1], 44, 30, "#fff6a0", 0.95) for k in (-1, 1)), 1.7, 0.3, 0.85)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=rayos + halo_k + halo_a,
                 actores=[(kr, Encuadre(325, 1540, 1.14)), (at, e_a)], delante=brillo_ojos,
                 atmosfera=atm.polvo(11, 44, "#ffe680", 300, 1300, 0.9) + nieve(11, 40, 110),
                 vineta=0.6, foco=(512, 700), t_foto=2.3)


def S012():
    """General: caminan confiados; atrás, entre los pinos, un desconocido los sigue."""
    uid, dur = "S012", DUR["S012"]
    escena = bosque(uid, 780, semilla=43, claro_=False)
    d = POSES["caminar"]
    sombra = figura(BALDUR, POSES["de_pie"].con(cabeza_baja=14), 0, 0, 1.0, uid + "b", 4, "sonrisa_loca")
    sombra = silueta(sombra, uid + "b", "#14182e")
    ojos = (atm.brillo(uid + "bo", 0, -598, 100, 46, "#a8e8ff", 0.9)
            + "".join(f'<ellipse cx="{x}" cy="-598" rx="18" ry="8" fill="#e8fbff"/>' for x in (-34, 38)))
    acecha = (f'<g transform="translate(650 1080) scale(0.84)">'
              f'{anim("translate", [0, 0.3, 1.7], ["420 0", "380 0", "0 0"], dur, sombra + aparece(ojos, 1.4, 0.3), SUAVE)}</g>')
    arboles = pino(960, 1090, 1.9, "#1c3a52", fase=.4) + pino(90, 960, 1.3, "#1c3a52", fase=1.2)
    kr = figura(KRATOS, d, 0, 0, 1.0, uid + "k", -48, "neutral", 1)
    at = figura(ATREUS, d.espejo(), 0, 0, 1.0, uid + "a", -48, "feliz", 1)
    def anda(svg, x, y, s, fase):
        return (f'<g transform="translate({x} {y})">' + anim("translate", [0, dur], ["50 -20", "-50 30"], dur,
                f'<g>{ciclo("translate", ["0 0", "0 -12", "0 0"], 0.56, fase)}<g transform="scale({s})">{svg}</g></g>', "0.3 0.2 0.7 0.8") + "</g>")
    return Plano(uid, dur, escena, detras=acecha + arboles + anda(kr, 540, 1340, 0.7, 0) + anda(at, 320, 1370, 0.7, .28),
                 atmosfera=atm.niebla(uid, 12, 1000, "#c8dcf8", 0.3, 4, 80) + nieve(12, 80, 140)
                 + aparece(r(0, 0, W, H, "#0a1440", op=0.2), 1.5, 0.6),
                 vineta=0.6, foco=(620, 700), t_foto=2.3)


def _esquirlas(semilla, x, y, t, n=16):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        d = rnd.uniform(200, 420)
        tam = rnd.uniform(16, 40)
        forma = f"M {f(x)} {f(y - tam)} L {f(x + tam * .45)} {f(y)} L {f(x)} {f(y + tam * .7)} L {f(x - tam * .4)} {f(y)} Z"
        out += (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(t)}s" fill="freeze"/>'
                f'<animateTransform attributeName="transform" type="translate" begin="{f(t)}s" dur="1s" fill="freeze" '
                f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0 0;{f(d * math.cos(a))} {f(d * math.sin(a) + 120)}"/>'
                f'<animate attributeName="opacity" begin="{f(t + .5)}s" dur="0.6s" fill="freeze" values="1;0"/>'
                f'{p_(forma, "#c8f4ff", 5)}</g>')
    return out


def S013():
    """Primer plano de Baldur: el hielo le estalla en la mejilla y él sonríe aún más."""
    uid, dur = "S013", DUR["S013"]
    fondo = (cielo(uid, 1100, [(0, "#0c1a3c"), (0.6, "#2a5a8a"), (1, "#9ad0e8")])
             + atm.brillo(uid + "a", 512, 700, 520, 620, "#8fe8ff", 0.6) + montes(1250, 61, 420, "#1a3058", "#8ab0dc"))
    base = POSES["decidido"].con(cabeza_baja=8)
    bal = Actor(BALDUR, base, Vista(giro=-10), "neutral", borde="#a8e8ff", luz=-1, parpadeos=(), claves=[
        (0.25, {}), (0.55, {"expresion": "desprecio"}), (0.66, {"pose": base.con(cabeza_ladeo=20, cabeza_giro=16)}),
        (1.15, {"pose": base.con(cabeza_ladeo=20, cabeza_giro=16)}),
        (1.75, {"pose": base.con(cabeza_ladeo=-9, cabeza_baja=14), "expresion": "sonrisa_loca"})])
    enc = encuadrar("primer", bal.esqueleto(), x=500, ajuste=0.9, dy=340)
    proyectil = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="0.2s"/><set attributeName="opacity" to="0" begin="0.58s" fill="freeze"/>'
                 + anim("translate", [0.2, 0.58], ["520 -150", "0 0"], dur,
                        p_("M 650 800 L 760 740 L 930 700 L 820 790 L 960 820 L 780 840 Z", "#c8f4ff", 7)
                        + p_("M 690 798 L 880 730", borde=8, color="#ffffff"), ARRANCA) + "</g>")
    golpe = destello(0.58, "#e8fbff", 0.85, 0.4) + _esquirlas(13, 660, 800, 0.58)
    return Plano(uid, dur, esc.Capas(fondo, "", ""),
                 actores=[(bal, enc, transforma("translate", [0, 0.4], ["0 50", "0 0"], dur, LLEGA))],
                 delante=proyectil, atmosfera=golpe + nieve(13, 70, 180, viento=-0.4),
                 rotulos=[rotulo("BALDUR", 320, 104, t=1.6, caja="#8fe8ff")], vineta=0.62, foco=(500, 720), t_foto=2.4)


def S014():
    """Contrapicado: Atreus se sabe medio dios; alza la barbilla y la luz se vuelve roja."""
    uid, dur = "S014", DUR["S014"]
    frio = cielo(uid, 1150, [(0, "#0e1a40"), (0.6, "#3a5a98"), (1, "#a8c8ec")]) + montes(1200, 71, 400, "#24386a", "#a8c4ea")
    rojo = aparece(cielo(uid + "r", 1150, [(0, "#14060e"), (0.6, "#6a141e"), (1, "#d8582a")]) + montes(1200, 71, 400, "#3a101c", "#d8805a"), 2.0, 0.8)
    halo = aura(uid + "h", 512, 760, 480, 700, "#ffd23f", 0.3)
    halo2 = aura(uid + "h2", 512, 760, 480, 700, "#ff4a2a", 2.0)
    base = POSES["de_pie"].con(brazo_a=((14, 20), (0, 90)), brazo_b=((14, 20), (0, 90)), mano_a="abierta", mano_b="abierta", cabeza_baja=18)
    alto = POSES["decidido"].con(cabeza_baja=-12, torso=-6, cabeza_ladeo=-6)
    cruza = POSES["brazos_cruzados"].con(cabeza_baja=-8, torso=-5, cabeza_ladeo=10, pierna_a=((12, 0), (8, 0)), pierna_b=((12, 0), (8, 0)))
    at = Ligero(ATREUS, base, Vista(giro=10, picado=-15), "sorpresa", (0, 0.6), borde="#ffd23f", luz=-1, claves=[
        (0.7, {}), (1.5, {"pose": alto, "expresion": "feliz", "mirada": (0, 0)}),
        (2.6, {"pose": cruza, "expresion": "desprecio", "mirada": (-0.4, 0.5)})])
    enc = Encuadre(512, 1650, 1.52)
    return Plano(uid, dur, esc.Capas(frio + rojo, "", ""), detras=halo + halo2,
                 actores=[(at, enc, transforma("translate", [0, 0.6], ["0 90", "0 0"], dur, LLEGA))],
                 atmosfera=atm.polvo(14, 40, "#ffd27a", 300, 1300, 0.9) + nieve(14, 50, 150) + destello(2.0, "#ff6a4a", 0.35),
                 vineta=0.6, foco=(512, 700), t_foto=3.5)


def S015():
    """Medio: Kratos, de rodillas, le baja el arco y le habla; el chico agacha la cabeza."""
    uid, dur = "S015", DUR["S015"]
    escena = bosque(uid, 760, semilla=53)
    rod = POSES["de_rodillas"]
    detiene = rod.con(brazo_b=((76, 40), (104, 50)), mano_b="abierta", torso=6, brazo_a=((14, 10), (8, 20)))
    hombro = rod.con(brazo_b=((86, 34), (118, 46)), mano_b="abierta", torso=8, cabeza_ladeo=8)
    kr = Ligero(KRATOS, detiene, Vista(giro=30), "furia", (0.4, 0.2), borde="#ffe2a8", luz=-1, claves=[
        (1.0, {}), (2.0, {"pose": hombro, "expresion": "determinacion"})])
    altivo = POSES["decidido"].con(cabeza_baja=-10)
    baja = POSES["de_pie"].con(cabeza_baja=20, cabeza_ladeo=8)
    at = Ligero(ATREUS, altivo, Vista(giro=-26), "furia", (-0.4, -0.2), borde="#ffe2a8", luz=1, claves=[
        (0.9, {}), (1.9, {"pose": baja, "expresion": "tristeza", "mirada": (-0.3, 0.4)})])
    e_k = Encuadre(330, 1395, 1.0)
    e_a = Encuadre(720, 1400, 0.98)
    q = e_k.punto(rig.Esqueleto(KRATOS, hombro, kr.vista).marca("cintura"))
    cabeza_mimir = mimir(uid, q[0] - 92, q[1] + 82, 0.5, "neutral", 0.3)
    return Plano(uid, dur, escena,
                 actores=[(at, e_a, transforma("translate", [0, 0.5], ["60 0", "0 0"], dur, LLEGA)),
                          (kr, e_k, transforma("translate", [0, 0.45], ["-90 0", "0 0"], dur, LLEGA))],
                 delante=cabeza_mimir, atmosfera=nieve(15, 70, 120), vineta=0.55, foco=(520, 760), t_foto=2.6)


def _mano_piedra(x, y, s, espejo=1):
    """Mano de gigante dormido que sobresale de la nieve."""
    out = ""
    for dx, alto, ancho in ((-110, 250, 58), (-40, 330, 62), (34, 310, 60), (104, 230, 52)):
        out += p_(capsula((dx, 0), ancho / 2 + 6, (dx * 1.25, -alto), ancho / 2 - 6), "#5a6a8a", 8)
        out += p_(f"M {dx * 1.1 - 22} {-alto * .55} h 44", borde=7, color="#38486a")
        out += p_(capsula((dx * 1.22, -alto + 4), ancho / 2 - 12, (dx * 1.25, -alto - 6), ancho / 2 - 10), "#e4efff", 0)
    out += p_(capsula((130, 60), 40, (210, -110), 24), "#5a6a8a", 8)
    out += p_("M -160 40 C -170 -90 150 -90 170 40 L 190 200 L -180 200 Z", "#6a7a9a", 8)
    return f'<g transform="translate({x} {y}) scale({s * espejo} {s})">{out}</g>'


def S016():
    """Gran general de espaldas: coronan la cima de los gigantes."""
    uid, dur = "S016", DUR["S016"]
    hz = 800
    fondo = (cielo(uid, hz, [(0, "#2a2a6a"), (0.55, "#c87a8a"), (1, "#ffdc9a")])
             + atm.brillo(uid + "s", 512, 620, 520, 420, "#ffe9a8", 0.95) + f'<circle cx="512" cy="650" r="110" fill="#fff2c4"/>'
             + montes(hz + 40, 81, 300, "#8a78a8", "#ffe4d8"))
    mar = "".join(f'<g>{ciclo("translate", ["0 0", f"{40 if i % 2 else -40} 0", "0 0"], 5 + i)}'
                  f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="54" fill="#ffe8e0"/></g>'
                  for i, (x, y, rx) in enumerate(((120, 880, 300), (760, 900, 340), (460, 950, 280), (980, 860, 220))))
    gigantes = _mano_piedra(185, 950, 1.3) + _mano_piedra(845, 925, 1.2, -1)
    cumbre = p_("M -140 1180 Q 200 1030 420 1060 Q 640 990 860 1080 Q 1000 1120 1160 1100 V 1700 H -140 Z", "#eaf2ff", 9) \
        + p_("M -140 1340 Q 400 1230 1160 1360 V 1700 H -140 Z", "#a8b8e0")
    kr = figura(KRATOS, POSES["de_pie"].con(objeto="hacha", brazo_b=((24, 0), (20, 10)), mano_b="puno"), 405, 1250, 0.7, uid + "k", 178)
    at = figura(ATREUS, POSES["decidido"], 630, 1262, 0.7, uid + "a", 182)
    sube = anim("translate", [0, 1.4], ["0 120", "0 0"], dur, kr + at, "0.3 0.3 0.4 1")
    return Plano(uid, dur, esc.Capas(fondo, mar + gigantes, ""), detras=cumbre + sube,
                 atmosfera=nieve(16, 60, 130, viento=0.5) + atm.polvo(16, 30, "#ffe9a8", 300, 1000, 0.9),
                 rotulos=[rotulo("JÖTUNHEIM", 320, 92, t=0.4, caja=ORO)], vineta=0.5, foco=(512, 660), t_foto=1.9)


def S017():
    """Primer plano de los dos: la luz del mural les da en la cara y se quedan helados."""
    uid, dur = "S017", DUR["S017"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#171a38")
             + "".join(p_(f"M {x} -100 L {x + 40} 1600", borde=10, color="#252a52") for x in range(-100, 1200, 210))
             + atm.brillo(uid + "l", 560, 180, 700, 620, "#ffd27a", 0.55))
    luz = aparece(atm.brillo(uid + "l2", 560, 360, 800, 800, "#ffe09a", 0.6), 0.55, 0.5)
    kr = Actor(KRATOS, POSES["de_pie"].con(cabeza_baja=6), Vista(giro=10), "determinacion", (0.3, 0), borde="#ffd27a",
               luz=1, claves=[(0.35, {}), (0.8, {"pose": POSES["de_pie"].con(cabeza_baja=-12), "expresion": "sorpresa", "mirada": (0.2, -0.7)})])
    at = Actor(ATREUS, POSES["de_pie"].con(cabeza_baja=12), Vista(giro=-12), "neutral", borde="#ffd27a", luz=-1, claves=[
        (0.15, {}), (0.55, {"pose": POSES["de_pie"].con(cabeza_baja=-10, cabeza_ladeo=-8), "expresion": "sorpresa", "mirada": (0, -0.8)})])
    return Plano(uid, dur, esc.Capas(fondo + luz, "", ""),
                 actores=[(kr, Encuadre(350, 1600, 1.34), transforma("translate", [0, 0.5], ["-40 30", "0 0"], dur, LLEGA)),
                          (at, Encuadre(690, 1660, 1.34), transforma("translate", [0, 0.4], ["60 30", "0 0"], dur, LLEGA))],
                 atmosfera=destello(0.55, "#fff0c0", 0.6, 0.45) + atm.polvo(17, 40, "#ffe9a8", 200, 1300, 1.0),
                 vineta=0.66, foco=(512, 700), t_foto=1.6)


def _pared(uid):
    rnd = random.Random(18)
    out = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#4a5270")
    for i, y in enumerate(range(-60, 1600, 150)):
        x = -140 - (i % 2) * 110
        while x < 1160:
            w = rnd.randint(190, 260)
            out += r(x + 5, y + 5, w - 10, 140, ["#565e7e", "#4f5876", "#5c6484"][rnd.randint(0, 2)], 4, 14)
            x += w
    return out


def _mural_faye(uid):
    """La pintura de los gigantes: Faye, más alta que las montañas, con el niño en la palma."""
    montanas = "".join(p_(f"M {x - 90} 1240 L {x} {1240 - h} L {x + 90} 1240 Z", "#6a84a8", 6)
                       + p_(f"M {x - 30} {1240 - h * .67} L {x} {1240 - h} L {x + 30} {1240 - h * .67} L {x} {1240 - h * .74} Z", "#eef5ff", 3)
                       for x, h in ((220, 170), (330, 120), (640, 150), (790, 210)))
    faye = figura(FAYE, POSES["de_pie"].con(brazo_b=((48, 30), (74, 40)), mano_b="abierta", cabeza_ladeo=10, cabeza_giro=8),
                  390, 1232, 1.12, uid + "mf", 10, "feliz", respira=False)
    nino = figura(ATREUS, POSES["de_pie"].con(cabeza_baja=-8, brazo_a=((60, 20), (110, 30)), mano_a="abierta"),
                  710, 1225, 0.58, uid + "mn", -16, "feliz", respira=False)
    # pigmento sobre piedra: se conserva el color (el pelo rojo la identifica) y se apaga un poco
    m = "0.62 0.1 0.03 0 0.2  0.08 0.62 0.05 0 0.16  0.05 0.08 0.52 0 0.11  0 0 0 1 0"
    return _matriz(montanas + faye + nino, uid + "mu", m, 1)


def S018():
    """General: el mural de piedra se enciende y aparece Faye, una giganta, junto al niño."""
    uid, dur = "S018", DUR["S018"]
    marco = (p_("M 110 1270 V 560 Q 130 300 512 250 Q 894 300 914 560 V 1270 Z", "#8a7a68", 16)
             + p_("M 150 1240 V 575 Q 180 345 512 296 Q 844 345 874 575 V 1240 Z", "#b9a284", 8)
             + "".join(p_(f"M {x} {y} v 34 m -14 -30 l 28 18", borde=7, color="#6a5a48")
                       for x, y in ((132, 700), (132, 860), (132, 1020), (892, 700), (892, 860), (892, 1020))))
    grietas = p_("M 200 420 L 260 520 L 236 600 M 820 1150 L 760 1060 L 790 980 M 600 310 L 640 390", borde=6, color="#6a5a48")
    pintura = _mural_faye(uid)
    cid = f"{uid}rev"
    revela = (f'<clipPath id="{cid}"><rect x="150" y="1240" width="724" height="0">'
              f'<animate attributeName="y" begin="0.1s" dur="1.2s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.3 0.2 0.3 1" values="1240;290"/>'
              f'<animate attributeName="height" begin="0.1s" dur="1.2s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.3 0.2 0.3 1" values="0;950"/>'
              f'</rect></clipPath><g clip-path="url(#{cid})">{pintura}</g>')
    linea = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="0.1s"/><set attributeName="opacity" to="0" begin="1.3s" fill="freeze"/>'
             + anim("translate", [0.1, 1.3], ["0 0", "0 -950"], dur, atm.brillo(uid + "ln", 512, 1240, 420, 60, "#ffe680", 1.0),
                    "0.3 0.2 0.3 1") + "</g>")
    lados = "".join(fuego(uid, x, 1130, 0.55, 30 + i) + r(x - 26, 1130, 52, 160, "#38405c", 7) for i, x in enumerate((60, 964)))
    suelo = p_("M -140 1270 H 1160 V 1700 H -140 Z", "#2c3352", 9)
    vistos = (silueta(figura(KRATOS, POSES["de_pie"], 235, 1440, 0.5, uid + "vk", 165), uid + "vk")
              + silueta(figura(ATREUS, POSES["de_pie"], 385, 1440, 0.47, uid + "va", 170), uid + "va"))
    return Plano(uid, dur, esc.Capas(_pared(uid), "", ""),
                 detras=marco + revela + grietas + linea + lados + suelo + vistos,
                 atmosfera=atm.polvo(18, 40, "#ffe9a8", 300, 1300, 1.0), vineta=0.6, foco=(470, 620), t_foto=2.3)


def S019():
    """Sobre el hombro: Atreus lee en la piedra el nombre que su madre quería para él."""
    uid, dur = "S019", DUR["S019"]
    lapida = (p_("M 150 830 V 300 Q 190 215 512 205 Q 834 215 874 300 V 830 Z", "#9a8a74", 14)
              + p_("M 185 800 V 320 Q 225 248 512 240 Q 799 248 839 320 V 800 Z", "#b9a488", 6))
    runas = "".join(f"M {x} {y} v 50 m 0 -36 l 24 -14 m -24 34 l 24 14 " for x, y in
                    [(230 + i * 92, 710) for i in range(7)])
    lapida += p_(runas, borde=8, color="#6a5a48") + aparece(p_(runas, borde=6, color="#ffe680"), 1.1, 0.6)
    lapida += aparece(atm.brillo(uid + "n", 512, 480, 440, 270, "#ffd23f", 0.95), 0.7, 0.5)
    base = POSES["de_pie"]
    at = Actor(ATREUS, base.con(cabeza_baja=-6), Vista(giro=150), "sorpresa", borde="#ffd27a", luz=-1, parpadeos=(), claves=[
        (1.2, {}), (1.9, {"pose": base.con(cabeza_baja=2, cabeza_giro=-108, cabeza_ladeo=-6), "mirada": (-0.3, 0)})])
    return Plano(uid, dur, esc.Capas(_pared(uid), "", ""), detras=lapida,
                 actores=[(at, Encuadre(375, 1660, 1.3), transforma("translate", [0, 0.5], ["-70 40", "0 0"], dur, LLEGA))],
                 atmosfera=atm.polvo(19, 46, "#ffe9a8", 200, 1200, 1.0) + destello(0.75, "#fff0c0", 0.55, 0.5),
                 rotulos=[rotulo("LOKI", 455, 220, color="#fff6c8", caja="#8a2a22", t=0.7)],
                 vineta=0.62, foco=(512, 520), t_foto=2.6)


def _casco_cuernos(x, y, s):
    d = ""
    for k in (-1, 1):
        d += p_(f"M {x + k * 60 * s} {y} C {x + k * 210 * s} {y - 30 * s} {x + k * 250 * s} {y - 170 * s} {x + k * 160 * s} {y - 280 * s} "
                f"C {x + k * 176 * s} {y - 150 * s} {x + k * 130 * s} {y - 90 * s} {x + k * 30 * s} {y - 76 * s} Z", "#e0ac3c", 10)
    return d


def S020():
    """Primerísimo: media cara en sombra, ojos verdes y copias de sí mismo: el dios del engaño."""
    uid, dur = "S020", DUR["S020"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#04160f") + atm.brillo(uid + "v", 512, 700, 640, 760, "#1fbf6a", 0.7))
    copias = ""
    for i, (x, k) in enumerate(((165, -1), (860, 1))):
        c = figura(ATREUS, POSES["de_pie"].con(cabeza_ladeo=k * 8), 0, 0, 1.0, uid + f"c{i}", k * -20, "desprecio")
        c = tenido(c, uid + f"c{i}", "#5cffb0", 0.6)
        copias += aparece(anim("translate", [0.5, 1.4], [f"{-k * 260} 0", "0 0"], dur,
                               f'<g transform="translate({x} 1150) scale(0.95)">{c}</g>'), 0.5 + i * .2, 0.5)
    base = POSES["de_pie"].con(cabeza_baja=12)
    at = Actor(ATREUS, base, Vista(giro=0), "neutral", borde="#5cffa0", luz=1, parpadeos=(), claves=[
        (0.5, {}), (1.2, {"expresion": "desprecio", "mirada": (0.6, 0)}),
        (1.9, {"pose": base.con(cabeza_ladeo=-8, cabeza_baja=18), "expresion": "sonrisa_loca", "mirada": (0, -0.2)})])
    enc = encuadrar("primerisimo", at.esqueleto(), x=512, ajuste=0.55, dy=440)
    cuernos = aparece(anim("translate", [0.9, 1.5], ["0 -90", "0 0"], dur, _casco_cuernos(512, 560, 1.0)), 0.9, 0.3)
    ojos = enc.punto(at.esqueleto().marca("ojos"))
    verde = aparece("".join(atm.brillo(uid + f"o{k}", ojos[0] + k * 40 * enc.s, ojos[1], 66, 44, "#5cff8a", 0.85) for k in (-1, 1)), 1.6, 0.4)
    return Plano(uid, dur, esc.Capas(fondo, copias, ""), detras=cuernos, actores=[(at, enc)], delante=verde,
                 atmosfera=atm.niebla(uid, 20, 1300, "#3affa0", 0.35, 5, 110) + atm.polvo(20, 30, "#8affc0", 300, 1200, 0.9),
                 vineta=0.72, foco=(512, 760), t_foto=2.3)


def S021():
    """General: en la cima, padre e hijo esparcen las cenizas y Atreus mira a cámara."""
    uid, dur = "S021", DUR["S021"]
    fondo = (cielo(uid, 850, [(0, "#1a2458"), (0.55, "#6a78c0"), (1, "#ffd0a0")])
             + atm.brillo(uid + "s", 760, 640, 460, 380, "#ffe0a0", 0.95) + montes(960, 91, 340, "#5a68a8", "#ffe8dc")
             + montes(1090, 93, 260, "#38467e", "#c8d4f4"))
    cumbre = p_("M -140 1230 Q 240 1110 540 1160 Q 840 1200 1160 1080 V 1700 H -140 Z", "#eaf2ff", 9) \
        + p_("M -140 1400 Q 500 1300 1160 1420 V 1700 H -140 Z", "#a8b8e0")
    base = POSES["de_pie"].con(brazo_b=((66, 30), (84, 36)), mano_b="abierta", cabeza_giro=14)
    mira = POSES["de_pie"].con(brazo_b=((20, 30), (-40, 70)), mano_b="sujeta")
    kr = Actor(KRATOS, base, Vista(giro=14), "tristeza", (0.3, 0.3), borde="#ffd098", luz=1, claves=[
        (1.6, {}), (2.4, {"pose": base.con(cabeza_giro=26, cabeza_ladeo=8), "expresion": "neutral", "mirada": (0.6, 0.4)})])
    alza = POSES["de_pie"].con(brazo_b=((74, 20), (118, 24)), mano_b="sujeta", cabeza_giro=24)
    at = Actor(ATREUS, alza, Vista(giro=10), "tristeza", (0.5, -0.4), borde="#ffd098", luz=1, claves=[
        (1.7, {}), (2.5, {"pose": alza.con(cabeza_giro=-10, cabeza_ladeo=-9), "expresion": "desprecio", "mirada": (0, 0)})])
    e_k = Encuadre(265, 1330, 0.84)
    e_a = Encuadre(565, 1350, 0.84)
    mano = e_a.punto(rig.Esqueleto(ATREUS, alza, at.vista).marca("mano_b"))
    bolsa = (f'<g transform="translate({f(mano[0] + 12)} {f(mano[1] - 14)}) rotate(48)">'
             + p_("M -22 -34 C -54 0 -48 50 0 52 C 48 50 54 0 22 -34 Z", "#8a5a34", 7)
             + p_("M -28 -30 Q 0 -18 28 -30", borde=10, color="#d8b46a") + "</g>")
    q = e_k.punto(rig.Esqueleto(KRATOS, base, kr.vista).marca("cintura"))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=cumbre,
                 actores=[(kr, e_k), (at, e_a)],
                 delante=mimir(uid, q[0] - 80, q[1] + 72, 0.42, "sorpresa", 0.25) + bolsa
                 + aparece(p_(f"M {mano[0] + 30} {mano[1] - 50} C {mano[0] + 120} {mano[1] - 140} {mano[0] - 160} {mano[1] - 250} {mano[0] - 80} {mano[1] - 450}",
                              borde=54, color="#fffdf4", op=0.22), 0.3, 1.2)
                 + cenizas(211, mano[0] + 30, mano[1] - 40, 0.0, dur, 150, (-90, -480), "#fffdf4", (4, 10)),
                 atmosfera=nieve(21, 50, 110, viento=0.6),
                 vineta=0.55, foco=(500, 760), t_foto=3.3)


PLANOS = {k: globals()[k] for k in DUR}


# ================================================================ hojas de reparto

HOJAS = ("kratos", "atreus", "baldur", "faye", "mimir")


def hoja_personaje(nombre):
    suelo = 1270
    quieto = POSES["de_pie"]
    if nombre == "mimir":
        cuerpo = mimir("hmi", 512, 700, 2.3, "feliz", 0.15)
        sombra = 0
    elif nombre == "kratos":
        pose = POSES["decidido"].con(objeto="hacha", brazo_b=((22, 0), (26, 12)), brazo_a=((20, 0), (14, 10)))
        cuerpo = figura(KRATOS, pose, 500, suelo, 1.14, "hkr", 8, "determinacion") + mimir("hkm", 345, 990, 0.58)
        sombra = 290
    else:
        p, expr, s, pose = {"atreus": (ATREUS, "determinacion", 1.3, quieto),
                            "baldur": (BALDUR, "sonrisa_loca", 1.22, POSES["decidido"]),
                            "faye": (FAYE, "feliz", 1.24, quieto)}[nombre]
        cuerpo = figura(p, pose, 512, suelo, s, "h" + nombre, 10, expr)
        sombra = 230
    pie = f'<ellipse cx="512" cy="1280" rx="{sombra}" ry="34" fill="#cfd8e6"/>' if sombra else ""
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef1f6"/>{pie}{cuerpo}</svg>')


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
            print(k, "ok", svg.stat().st_size // 1024, "KB", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(hoja_personaje(k), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 0)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=6, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
