"""
«Days Gone: la historia de Deacon St. John»: los 19 planos y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/deacon.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/deacon.py S003 boozer   # solo esos

Salida: data/ilustraciones/days_gone_la_historia_de_deacon/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
"""
import json
import math
import random
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios, render, rig  # noqa: E402
from v2.atmosfera import brillo, humo, lluvia, niebla, polvo, salpicaduras  # noqa: E402
from v2.base import N, G, TINTA, W, H, f, ciclo, transforma, anima, oscuro, claro, mezcla, suave  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo, FUENTE  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "days_gone_la_historia_de_deacon"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-31" / NOMBRE / "planos.json"
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2) for p in json.loads(_TANDA.read_text("utf-8"))["planos"]}


# ================================================================== reparto

DEACON = Personaje("deacon", piel="#dca57e", pelo=("corto", "#6a3f22"), ojos="#4a7a8c",
                   superior="militar", color="#5578a8", interior="#c9c2b4", pantalon="#343a4c",
                   zapatos="#4a3020", mandibula="cuadrada", corpulencia=1.1, barba="completa",
                   accesorios=("gorra_atras", "chaleco_moto", "parche"))
SARAH = Personaje("sarah", piel="#f1c6a6", pelo=("melena", "#7a4a2a"), ojos="#4f7a52",
                  superior="abrigo", color="#9a4f52", interior="#e8dcc8", pantalon="#4a5474",
                  zapatos="#4a3424", mandibula="fina", corpulencia=0.84, accesorios=("pestanas",))
SARAH_HERIDA = SARAH.con(accesorios=("pestanas", "venda"))
SARAH_BATA = SARAH.con(color="#eef1ee", interior="#4f9a94", pantalon="#4a4e60",
                       accesorios=("pestanas", "bata"))
BOOZER = Personaje("boozer", piel="#d59c78", pelo=("rapado", "#3a2418"), ojos="#5a4028",
                   superior="militar", color="#55504c", interior="#2e2a2c", pantalon="#3a3a42",
                   zapatos="#1e1814", mandibula="redonda", corpulencia=1.24,
                   accesorios=("gorro_lana", "barba_larga", "chaleco_moto"))
CORONEL = Personaje("coronel", piel="#cf9c7e", pelo=("rapado", "#9a948c"), ojos="#5a6a78",
                    superior="militar", color="#5b6340", interior="#a8a078", pantalon="#474d34",
                    zapatos="#14120e", mandibula="cuadrada", corpulencia=1.18,
                    accesorios=("gorra_mil", "galones", "cicatriz"))
FREAKER = Personaje("freaker", piel="#a3a9a6", pelo=("puntas", "#4a4a46"), ojos="#ffffff",
                    superior="camisa", color="#6c6a62", interior="#8c8a80", pantalon="#44444a",
                    zapatos="#2a2826", mandibula="fina", corpulencia=0.94, accesorios=("ojeras",))
FREAKER_B = FREAKER.con(nombre="freaker_b", pelo=("calvo", "#55554e"), color="#7a5a50",
                        pantalon="#3a4050", corpulencia=1.14, mandibula="cuadrada")
FREAKER_C = FREAKER.con(nombre="freaker_c", pelo=("melena", "#35332f"), superior="camiseta",
                        color="#54685c", corpulencia=0.86)
VECINO = Personaje("vecino", piel="#e3ae8a", pelo=("raya", "#3a2a1c"), ojos="#3a3a4a", superior="camisa",
                   color="#c2a04a", interior="#e8dcc0", pantalon="#4a4a5c", mandibula="redonda")
MILICIANO = Personaje("miliciano", piel="#b98460", pelo=("rapado", "#1c1610"), superior="militar",
                      color="#4f5838", interior="#38402a", pantalon="#3c4230", zapatos="#161410",
                      corpulencia=1.08, accesorios=("casco",))
REPARTO = {"deacon": DEACON, "sarah": SARAH_BATA, "boozer": BOOZER, "coronel": CORONEL,
           "freaker": FREAKER}

LLANTO = Expresion(ceja_int=-22, ceja_ext=10, ceja_arco=2, parpado=0.4, parpado_ang=-0.35, boca_ancho=25,
                   comisura_a=12, comisura_b=12, boca_abajo=4, ceno=0.5, lagrima=1)
ASOMBRO = Expresion(ceja_int=-24, ceja_ext=-18, ceja_arco=16, parpado=0.0, pupila=0.82, boca_ancho=24,
                    boca_arriba=-12, boca_abajo=26, dientes=0.4, frente=0.8)
ASOMBRO_ROTO = Expresion(ceja_int=-28, ceja_ext=2, ceja_arco=10, parpado=0.02, pupila=0.9, boca_ancho=23,
                         boca_arriba=-8, boca_abajo=22, dientes=0.4, frente=0.7, lagrima=1)
ESPERANZA = Expresion(ceja_int=-16, ceja_ext=-6, ceja_arco=12, parpado=0.08, boca_ancho=30,
                      comisura_a=-9, comisura_b=-9, boca_abajo=12, dientes=0.9)
DURO = Expresion(ceja_int=14, ceja_ext=-8, ceja_arco=1, parpado=0.38, parpado_ang=0.2, parpado_inf=0.2,
                 pupila=0.8, boca_ancho=30, comisura_a=10, comisura_b=10, boca_arriba=1, ceno=1, surcos=0.8)
SONRISA = Expresion(ceja_int=-7, ceja_ext=-6, ceja_arco=10, parpado=0.18, parpado_inf=0.3,
                    boca_ancho=33, comisura_a=-11, comisura_b=-11, boca_abajo=5)
RUGIDO = Expresion(ceja_int=10, ceja_ext=-10, parpado=0.05, pupila=0.6, boca_ancho=36, comisura_a=2,
                   comisura_b=6, boca_arriba=-14, boca_abajo=34, dientes=1, ceno=0.7, surcos=0.8)


# ============================================================= ropa y rasgos
# La librería no trae gorra hacia atrás, chaleco de motero, barba larga, venda,
# bata ni ojos blancos: se pintan encima de lo suyo, solo en este proceso. Cada
# forma existe en todas las poses (lo oculto va con opacidad 0).

_torso_base = rig._torso
_acc_base, _ojo_base = cara._accesorios, cara._ojo
CUERO = "#3b2a22"


def _bigote(x, y, color, o, vis):
    return N("path", d=f"M {f(x)} {f(y)} C {f(x + 20)} {f(y - 8)} {f(x + 36)} {f(y + 2)} {f(x + 44)} {f(y + 20)} "
                       f"C {f(x + 28)} {f(y + 10)} {f(x + 14)} {f(y + 9)} {f(x)} {f(y + 8)} "
                       f"C {f(x - 14)} {f(y + 9)} {f(x - 28)} {f(y + 10)} {f(x - 44)} {f(y + 20)} "
                       f"C {f(x - 36)} {f(y + 2)} {f(x - 20)} {f(y - 8)} {f(x)} {f(y)} Z",
             fill=color, stroke=TINTA, stroke_width=o * 0.5, opacity=vis)


def _accesorios(p, psi, o):
    ac = p.accesorios
    hijos = [_acc_base(p, psi, o)]
    s, c = math.sin(psi), math.cos(psi)
    frente = 1 if c > 0.2 else 0
    x = 80 * s
    if "pestanas" in ac:
        for lado in (-1, 1):
            ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = ex + lado * 24 * ek
            hijos.append(N("path", d=f"M {f(a)} -10 l {f(lado * 11 * ek)} -8 M {f(a)} -2 l {f(lado * 12 * ek)} -2",
                           fill="none", stroke=TINTA, stroke_width=o * 0.75, stroke_linecap="round",
                           opacity=ev * 0.9))
    if "gorra_atras" in ac:
        v = "#2f3a34"
        # la visera cae hacia la nuca: asoma por el lado contrario a la cara
        k = -1 if s >= 0 else 1
        hijos.append(N("path", d=f"M {f(k * 70)} -88 C {f(k * 128)} -96 {f(k * 168)} -76 {f(k * 172)} -48 "
                                 f"C {f(k * 138)} -58 {f(k * 104)} -54 {f(k * 82)} -52 Z",
                       fill=oscuro(v, 0.2), stroke=TINTA, stroke_width=o, stroke_linejoin="round",
                       opacity=1 if abs(s) > 0.25 else 0))
        hijos.append(N("path", d="M -109 -48 C -118 -168 118 -168 109 -48 Q 0 -94 -109 -48 Z", fill=v,
                       stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
        hx = 34 * s
        hijos.append(N("path", d=f"M {f(hx - 30)} -76 C {f(hx - 28)} -116 {f(hx + 28)} -116 {f(hx + 30)} -76 "
                                 f"Q {f(hx)} -82 {f(hx - 30)} -76 Z", fill=p.pelo[1], stroke=TINTA,
                       stroke_width=o * 0.8, opacity=frente))
        hijos.append(N("path", d=f"M {f(hx - 30)} -86 Q {f(hx)} -92 {f(hx + 30)} -86", fill="none",
                       stroke="#8a9288", stroke_width=11, stroke_linecap="round", opacity=frente))
        hijos.append(N("path", d="M -62 -126 Q -30 -148 8 -146", fill="none", stroke=claro(v, 0.22),
                       stroke_width=o, stroke_linecap="round"))
        hijos.append(N("path", d="M -96 -40 Q -101 -22 -96 -6 M 96 -40 Q 101 -22 96 -6", fill="none",
                       stroke=p.pelo[1], stroke_width=9, stroke_linecap="round", opacity=frente))
        # visera centrada en la nuca cuando se le ve de espaldas
        hijos.append(N("path", d="M -70 -58 Q 0 -74 70 -58 Q 58 -12 0 -8 Q -58 -12 -70 -58 Z",
                       fill=oscuro(v, 0.2), stroke=TINTA, stroke_width=o, opacity=1 if c < -0.3 else 0))
    if p.nombre == "deacon":
        hijos.append(_bigote(x, 40, oscuro(p.pelo[1], 0.12), o, frente))
    if "barba_larga" in ac:
        col = p.pelo[1]
        d = (f"M {f(x - 92)} 24 C {f(x - 70)} 44 {f(x - 40)} 40 {f(x)} 44 C {f(x + 40)} 40 {f(x + 70)} 44 {f(x + 92)} 24 "
             f"C {f(x + 108)} 84 {f(x + 78)} 132 {f(x + 58)} 150 C {f(x + 56)} 182 {f(x + 24)} 178 {f(x + 14)} 214 "
             f"C {f(x - 2)} 196 {f(x - 12)} 206 {f(x - 22)} 196 C {f(x - 40)} 188 {f(x - 56)} 176 {f(x - 58)} 150 "
             f"C {f(x - 78)} 132 {f(x - 108)} 84 {f(x - 92)} 24 Z "
             f"M {f(x - 34)} 66 C {f(x - 18)} 52 {f(x + 18)} 52 {f(x + 34)} 66 C {f(x + 24)} 94 {f(x - 24)} 94 {f(x - 34)} 66 Z")
        vis = 1 if c > -0.2 else 0
        hijos.append(N("path", d=d, fill=col, fill_rule="evenodd", stroke=TINTA, stroke_width=o,
                       stroke_linejoin="round", opacity=vis))
        hijos.append(N("path", d=f"M {f(x - 46)} 112 q 6 30 22 48 M {f(x + 44)} 110 q -4 30 -20 52 "
                                 f"M {f(x)} 118 q 4 34 8 62", fill="none", stroke=claro(col, 0.22),
                       stroke_width=6, stroke_linecap="round", opacity=vis))
        hijos.append(_bigote(x, 40, oscuro(col, 0.1), o, frente))
    if "gorro_lana" in ac:
        g = "#8a3a34"
        hijos.append(N("path", d="M -112 -50 C -122 -176 122 -182 112 -50 Q 0 -80 -112 -50 Z", fill=g,
                       stroke=TINTA, stroke_width=o * 1.2))
        hijos.append(N("path", d="M -113 -50 Q 0 -84 113 -50 L 110 -84 Q 0 -118 -110 -84 Z", fill=oscuro(g, 0.2),
                       stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        hijos.append(N("path", d="M -84 -62 v -24 M -52 -72 v -26 M -18 -78 v -27 M 18 -78 v -27 M 52 -72 v -26 M 84 -62 v -24",
                       stroke=TINTA, stroke_width=4, opacity=0.55, fill="none"))
    if "gorra_mil" in ac:
        v = "#474d30"
        hijos.append(N("path", d="M -104 -56 L -116 -132 Q 0 -178 116 -132 L 104 -56 Q 0 -86 -104 -56 Z", fill=v,
                       stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
        hijos.append(N("path", d="M -106 -70 Q 0 -102 106 -70", fill="none", stroke="#232818", stroke_width=20))
        hijos.append(N("path", d=f"M {f(x * .7 - 84)} -60 Q {f(x * .7)} -94 {f(x * .7 + 84)} -60 "
                                 f"Q {f(x * .7)} -36 {f(x * .7 - 84)} -60 Z", fill="#17140f", stroke=TINTA,
                       stroke_width=o, opacity=1 if c > -0.3 else 0))
        hijos.append(N("path", d=f"M {f(x * .7)} -130 l 8 16 18 2 -13 13 4 18 -17 -9 -17 9 4 -18 -13 -13 18 -2 Z",
                       fill="#e8c35a", stroke=TINTA, stroke_width=o * 0.6, opacity=frente))
        hijos.append(_bigote(x, 40, "#b4aea4", o, frente))
    if "venda" in ac:
        venda = f"M {f(-100 + 6 * s)} -74 Q {f(14 * s)} -98 {f(100 + 6 * s)} -62"
        hijos.append(N("path", d=venda, fill="none", stroke=TINTA, stroke_width=38, stroke_linecap="round"))
        hijos.append(N("path", d=venda, fill="none", stroke="#f4f0e4", stroke_width=27, stroke_linecap="round"))
        hijos.append(N("path", d=f"M {f(x + 34)} -86 l 14 16 m 0 -20 l -14 24", fill="none", stroke="#c9c2b0",
                       stroke_width=6, stroke_linecap="round", opacity=frente))
    if "casco" in ac:
        hijos.append(N("path", d="M -122 -36 C -132 -176 132 -176 122 -36 Q 0 -80 -122 -36 Z", fill="#59613f",
                       stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
        hijos.append(N("path", d="M -122 -40 Q 0 -84 122 -40", fill="none", stroke="#3a402a", stroke_width=14))
    return G(*hijos)


def _ojo(lado, psi, e, p, mirada, uid, o, parpadeo):
    if not p.nombre.startswith("freaker"):
        return _ojo_base(lado, psi, e, p, mirada, uid, o, parpadeo)
    cx, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(math.sin(psi)))
    return G(N("ellipse", cx=cx, cy=-5, rx=31 * k, ry=29, fill="#4a4c52", opacity=0.75 * vis),
             N("ellipse", cx=cx, cy=-6, rx=22 * k, ry=19, fill="#ffffff", stroke=TINTA, stroke_width=o * 0.8,
               opacity=vis,
               extra='<animate attributeName="fill" dur="1.1s" repeatCount="indefinite" values="#ffffff;#d8f4ff;#ffffff"/>'),
             N("circle", cx=cx, cy=-6, r=3.5, fill="#9aa4aa", opacity=vis))


def _torso(esq, uid, o, luz):
    base = _torso_base(esq, uid, o, luz)
    ac = esq.p.accesorios
    extra, encima = [], []
    if "chaleco_moto" in ac:
        lat = 0.52
        while lat <= 2 * math.pi - 0.5:
            extra.append(rig._trazo(esq, [(186, lat), (110, lat), (40, lat), (-4, lat)], CUERO, 26))
            lat += 0.19
        for sg in (-1, 1):
            borde = [(188, sg * 0.66), (120, sg * 0.44), (50, sg * 0.42), (-4, sg * 0.46)]
            extra.append(rig._trazo(esq, borde, TINTA, 11))
            extra.append(rig._trazo(esq, borde, claro(CUERO, 0.18), 4))
            extra.append(rig._trazo(esq, [(70, sg * 0.66), (68, sg * 0.95), (70, sg * 1.2)], claro(CUERO, 0.2), 6))
            (bx, by), v = rig._punto_torso(esq, 126, sg * 0.82, 1.04)
            encima.append(N("circle", cx=bx, cy=by, r=7, fill="#c9ccd4", stroke=TINTA, stroke_width=3,
                            opacity=v if sg < 0 else 0))
    if "parche" in ac:
        (cx, cy), _ = rig._punto_torso(esq, 98, math.pi, 1.05)
        vis = 1 if math.cos(math.pi + math.radians(esq.vista.giro)) > 0.6 else 0
        encima.append(N("circle", cx=cx, cy=cy, r=40, fill="#e2d6b8", stroke=TINTA, stroke_width=o, opacity=vis))
        encima.append(N("circle", cx=cx, cy=cy, r=20, fill="none", stroke="#8a2f2a", stroke_width=9, opacity=vis))
        encima.append(N("path", d=f"M {f(cx - 40)} {f(cy)} l -24 -18 l 6 20 l -16 0 l 30 14 Z "
                                  f"M {f(cx + 40)} {f(cy)} l 24 -18 l -6 20 l 16 0 l -30 14 Z",
                        fill="#e2d6b8", stroke=TINTA, stroke_width=o * 0.7, opacity=vis))
        encima.append(N("path", d=f"M {f(cx - 20)} {f(cy)} h 40 M {f(cx)} {f(cy - 20)} v 40", fill="none",
                        stroke="#8a2f2a", stroke_width=6, opacity=vis))
    if "venda" in ac:
        for h, col, ancho in ((42, TINTA, 56), (42, "#f4f0e4", 46)):
            lat = -1.5
            pts = []
            while lat <= 1.5:
                pts.append((h + lat * 9, lat))
                lat += 0.5
            extra.append(rig._trazo(esq, pts, col, ancho))
        extra.append(rig._trazo(esq, [(46, -0.7), (38, 0), (50, 0.7)], "#c9c2b0", 4))
    if "bata" in ac:
        for sg in (-1, 1):
            extra.append(rig._trazo(esq, [(48, sg * 0.45), (46, sg * 0.75), (48, sg * 1.05)], "#9aa6a8", 6))
        (bx, by), v = rig._punto_torso(esq, 116, 0.72, 1.04)
        encima.append(N("rect", x=bx - 17, y=by - 11, width=34, height=24, rx=4, fill="#e8b84a", stroke=TINTA,
                        stroke_width=o * 0.5, opacity=v))
    if "galones" in ac:
        for i, col in enumerate(("#d8423a", "#e8c35a", "#4a86c8")):
            (bx, by), v = rig._punto_torso(esq, 118, 0.62 + i * 0.17, 1.04)
            encima.append(N("rect", x=bx - 7, y=by - 6, width=14, height=12, fill=col, stroke=TINTA,
                            stroke_width=2.5, opacity=v))
        for sg in (-1, 1):
            tira = [(184, sg * 0.95), (176, sg * 1.3)]
            extra.append(rig._trazo(esq, tira, TINTA, 22))
            extra.append(rig._trazo(esq, tira, "#e8c35a", 13))
    return G(base, G(*extra, clip_path=f"url(#{uid}t)"), *encima)


rig._torso = _torso
cara._accesorios, cara._ojo = _accesorios, _ojo


# ============================================================ piezas comunes

def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return escenarios._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return escenarios._rect(x, y, w, h, fill, borde, rx, extra, op)


def _c(x, y, r, fill, borde=0, extra="", op=1, color=TINTA):
    b = f' stroke="{color}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def _e(x, y, rx, ry, fill, borde=0, op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{f(op)}"/>'


def _t(x, y, texto, tam, color="#ffffff", borde=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{FUENTE}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}>{texto}</text>')


def _g(x, y, contenido, s=1.0, giro=0.0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def _lienzo(uid, *colores):
    paradas = [(i / (len(colores) - 1), c) for i, c in enumerate(colores)]
    return escenarios._grad(f"{uid}bg", paradas) + _r(-160, -160, W + 320, H + 320, f"url(#{uid}bg)")


def capas(fondo, medio="", frente=""):
    return escenarios.Capas(fondo, medio, frente)


def cuerpo(uid, dur, actor, enc):
    """Un actor suelto (con su propio prefijo de ids) para componerlo a mano."""
    return Plano(uid, dur)._actor(0, actor, enc)


def por_pelvis(uid, dur, actor, x, y, s):
    """Coloca al actor por la cadera: para sentarlo en la moto o en el helicóptero."""
    pel = actor.esqueleto().marca("cintura")
    return cuerpo(uid, dur, actor, Encuadre(x - pel[0] * s, y - pel[1] * s, s))


def sombra(x, y, rx, op=0.4):
    return _e(x, y + 6, rx, rx * .15, "#08070e", 0, op)


def destello(t, dur, color="#fff0c0", pico=0.7):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.06, t + 0.4], [0, 0, pico, 0], dur)}</rect>')


def pino(x, base, alto, color="#24382e"):
    out = _r(x - alto * .025, base - alto * .15, alto * .05, alto * .16, "#2c2018", 4)
    for k, w in ((0.0, .26), (.24, .21), (.46, .16), (.66, .11)):
        y = base - alto * .1 - alto * k
        out += _p(f"M {f(x - alto * w)} {f(y)} L {f(x)} {f(y - alto * .34)} L {f(x + alto * w)} {f(y)} "
                  f"Q {f(x)} {f(y - alto * .05)} {f(x - alto * w)} {f(y)} Z", color, 5)
    return out


def arboleda(semilla, base, alto, color, paso=130, x0=-160, x1=1190):
    rnd = random.Random(semilla)
    return "".join(pino(x + rnd.randint(-30, 30), base + rnd.randint(-14, 14), alto * rnd.uniform(.7, 1.15), color)
                   for x in range(x0, x1, paso))


def llama(x, y, s, fase=0.0):
    partes = ""
    for d, c, p in (("M -60 0 C -70 -60 -30 -80 -28 -140 C 0 -100 4 -120 14 -180 C 34 -110 76 -80 60 0 Z", "#d8581e", .55),
                    ("M -38 0 C -44 -40 -14 -54 -10 -96 C 8 -66 18 -76 24 -108 C 34 -70 48 -50 38 0 Z", "#f29a2a", .42),
                    ("M -20 0 C -22 -24 -4 -32 0 -58 C 10 -34 24 -26 20 0 Z", "#ffdf6a", .34)):
        partes += f'<g>{ciclo("scale", ["1 1", "0.9 1.18", "1.06 0.9", "1 1"], p, fase)}{_p(d, c, 5 if c == "#d8581e" else 0)}</g>'
    return _g(x, y, partes, s)


def brasas(semilla, n=30, y0=300, y1=1300):
    return polvo(semilla, n, "#ffa040", y0, y1, 0.95)


def ciudad_en_llamas(uid, hz, semilla=3):
    """La noche del brote: cielo rojo, casas negras ardiendo y humo."""
    f_ = _lienzo(uid, "#0d1024", "#2c1c3a", "#8a3022", "#e0702a") + brillo(uid, 512, hz - 100, 760, 420, "#ff8a2a", 0.75)
    rnd = random.Random(semilla)
    m = escenarios.edificios(hz, semilla, 140, 420, "#2a1726", "#ffb050", 0.22)
    for x in range(-60, 1100, 210):
        x += rnd.randint(-40, 40)
        m += llama(x, hz - rnd.randint(10, 60), rnd.uniform(.8, 1.5), x % 3)
    for x in (130, 560, 930):
        m += humo(f"{uid}{x}", x, hz - 160, "#1c141c", 6, 620, 3.2, 1.7)
    m += _r(-160, hz, W + 320, H - hz + 200, "#241a26", 8)
    m += _p(f"M 470 {hz + 8} L 554 {hz + 8} L 760 {H + 100} H 264 Z", "#332634")
    m += _p(f"M 512 {hz + 40} L 512 {H}", borde=16, color="#c9963a", op=.8,
            extra='<animate attributeName="opacity" dur="1.3s" repeatCount="indefinite" values="0.8;0.4;0.8"/>')
    return f_, m


# ------------------------------------------------------------- helicóptero

def helicoptero(x, y, s=1.0, dentro="", luz=True):
    """De perfil, mirando a la derecha. `dentro` se recorta en el hueco de la puerta (-90..90, -80..95)."""
    v, o = "#46523c", 9
    hueco = "M -92 -78 H 86 Q 98 -76 98 -62 V 96 H -92 Z"
    cola = (_p("M -150 -36 L -440 -62 L -446 -22 L -150 52 Z", v, o) + _p("M -416 -58 L -478 -150 L -436 -152 L -382 -56 Z", v, o)
            + _g(-452, -100, f'<g>{ciclo("rotate", ["0", "360"], 0.22, curvas="0 0 1 1")}'
                 + _p("M -70 0 H 70 M 0 -70 V 70", borde=16) + "</g>" + _c(0, 0, 13, "#8a907c", 6)))
    casco = _p("M -180 -50 C -150 -122 -20 -132 90 -122 C 200 -110 262 -40 268 30 C 270 90 214 118 130 122 "
               "L -100 122 C -160 112 -192 56 -180 -50 Z", v, o + 2)
    cabina = (_p("M 118 -102 C 186 -88 238 -38 250 18 L 122 20 Z", "#9fd4e8", o)
              + _p("M 142 -74 L 196 -20", borde=10, color="#ffffff", op=.7))
    puerta = (f'<clipPath id="puerta{int(x)}{int(y)}"><path d="{hueco}"/></clipPath>' + _p(hueco, "#171a1c")
              + f'<g clip-path="url(#puerta{int(x)}{int(y)})">{dentro}</g>' + _p(hueco, "none", o))
    hoja = _p("M -190 -30 H -106 V 90 H -190 Z", oscuro(v, .18), o - 2) + _r(-176, -14, 56, 46, "#9fd4e8", 6, 10)
    patines = (_p("M -96 122 L -116 170 M 110 122 L 130 170", borde=16)
               + _p("M -200 172 H 200 Q 236 170 244 142", borde=24) + _p("M -200 172 H 200 Q 236 170 244 142", borde=10, color="#6a7058"))
    rotor = (_p("M -6 -124 V -168", borde=22) + _g(-6, -172, f'<g>{ciclo("scale", ["1 1", "0.18 1", "1 1"], 0.2, curvas="0.4 0 0.6 1")}'
             + _e(0, 0, 430, 13, "#23261e", 5) + "</g>" + _e(0, 0, 440, 24, "#cfd8d0", 0, .18) + _c(0, 0, 20, "#8a907c", 7)))
    foco = _c(236, 92, 16, "#fff6c8", 6) if luz else ""
    baliza = _c(-446, -156, 9, "#ff4040", 0, anima_bucle("opacity", "1;0.1;1", 0.7))
    return _g(x, y, patines + cola + casco + cabina + puerta + hoja + rotor + foco + baliza, s)


def anima_bucle(attr, valores, periodo):
    return f'<animate attributeName="{attr}" dur="{periodo}s" repeatCount="indefinite" values="{valores}"/>'


# ------------------------------------------------------------------ la moto

def _rueda(x, y, r, giro=0.5):
    radios = "".join(_p(f"M 0 0 L {f(r * .7 * math.cos(a))} {f(r * .7 * math.sin(a))}", borde=7, color="#c9ccd4")
                     for a in (i * math.pi / 4 for i in range(8)))
    return _g(x, y, _c(0, 0, r, "#1b1a22", 9) + _c(0, 0, r * .68, "#3a3c48", 6, color="#c9ccd4")
              + f'<g>{ciclo("rotate", ["0", "360"], giro, curvas="0 0 1 1")}{radios}</g>' + _c(0, 0, r * .18, "#8a8e9c", 7))


def moto_lado(giro=0.45):
    """De perfil hacia la derecha; el origen es la cadera de quien conduce y el suelo cae en y=278."""
    negro, acero = "#22222c", "#aeb2be"
    out = _rueda(-150, 170, 108, giro) + _rueda(318, 180, 98, giro)
    out += _p("M 318 180 L 214 -52", borde=38) + _p("M 318 180 L 214 -52", borde=20, color=acero)
    out += _p("M -150 170 L -10 120 L 40 40 L 200 0 L 170 130 L 40 190 Z", negro, 9)
    out += _r(20, 70, 132, 106, "#6a6e7c", 8, 26) + _p("M 36 96 H 136 M 36 122 H 136 M 36 148 H 136", borde=8)
    out += _p("M -250 66 C -220 20 -110 4 -40 34 L -10 74 C -90 44 -180 56 -226 100 Z", "#7a2c26", 9)
    out += _p("M -180 22 C -110 30 -40 18 10 6 L 20 54 C -60 66 -130 60 -180 22 Z", negro, 9)
    out += _p("M 6 8 C 40 -30 150 -48 200 -20 C 216 10 190 42 140 52 L 24 48 Z", "#8a322a", 10)
    out += _p("M 52 -8 Q 110 -32 170 -20", borde=9, color="#d8685a")
    out += _p("M 60 170 L -40 196 L -292 190", borde=36) + _p("M 60 170 L -40 196 L -292 190", borde=20, color=acero)
    out += _p("M 214 -52 C 196 -84 190 -90 164 -92", borde=20) + _r(146, -108, 46, 26, negro, 6, 12)
    out += _c(246, -24, 32, "#3a3c48", 9) + _c(262, -24, 17, "#fff2b0", 5)
    out += _p("M 108 138 H 168", borde=20)
    return out


def moto_frente(uid):
    """Vista de frente; el origen es el centro del manillar."""
    negro, acero = "#22222c", "#aeb2be"
    out = _r(-52, 70, 104, 250, negro, 9, 46) + _p("M -20 90 v 210 M 20 90 v 210", borde=6, color="#4a4c58")
    out += _p("M -66 40 L -48 220 M 66 40 L 48 220", borde=34) + _p("M -66 40 L -48 220 M 66 40 L 48 220", borde=18, color=acero)
    out += _p("M -92 190 Q 0 108 92 190 L 70 204 Q 0 156 -70 204 Z", "#8a322a", 9)
    out += _p("M -130 40 Q 0 -30 130 40 L 112 96 Q 0 70 -112 96 Z", "#8a322a", 10)
    out += _p("M -250 -18 C -180 -4 -120 24 -60 20 H 60 C 120 24 180 -4 250 -18", borde=26)
    out += _p("M -250 -18 C -180 -4 -120 24 -60 20 H 60 C 120 24 180 -4 250 -18", borde=10, color=acero)
    for sg in (-1, 1):
        out += _p(f"M {sg * 160} 6 L {sg * 206} -86", borde=10) + _e(sg * 214, -100, 36, 24, "#9fd4e8", 9)
    out += _c(0, 56, 62, "#3a3c48", 10) + _c(0, 56, 42, "#fff6c8", 6)
    out += brillo(uid, 0, 56, 270, 200, "#fff0b0", 0.75)
    return out


# =================================================================== planos

def S001():
    """Gancho: Deacon llora; en el cielo, el recuerdo de Sarah cobra color: vive."""
    u, dur = "S001", DUR["S001"]
    f_ = _lienzo(u, "#141a30", "#2e3654", "#55607a")
    f_ += niebla(u, 4, 820, "#8a96b0", 0.5, 6) + arboleda(3, 980, 430, "#25313c", 150)
    m = arboleda(9, 1180, 620, "#141e24", 330, -100, 1200) + _r(-160, 1150, W + 320, 600, "#10181c", 7)
    gris = (f'<filter id="{u}gris"><feColorMatrix type="saturate" values="0">'
            f'{anima("values", [0, 2.35, 2.9], [0, 0, 1], dur)}</feColorMatrix></filter>')
    s_ = Actor(SARAH, POSES["de_pie"].con(cabeza_ladeo=6), Vista(giro=-18), SONRISA, (-0.5, 0.2), parpadeos=(3.2,),
               borde="#ffd890", luz=-1)
    halo = brillo(u + "h", 745, 700, 300, 360, "#ffd27a", 0.9)
    ovalo = f'<clipPath id="{u}ov"><ellipse cx="745" cy="700" rx="185" ry="240"/></clipPath>'
    cab = s_.esqueleto().marca("cabeza")
    ss = 1.2
    sx, sy = 752 - cab[0] * ss, 650 - cab[1] * ss
    recuerdo = (f'<defs>{gris}</defs><g opacity="0.3">{anima("opacity", [0, 2.35, 2.9], [0.3, 0.3, 1], dur)}'
                f'<g opacity="0">{anima("opacity", [0, 2.35, 2.9], [0, 0, 1], dur)}{halo}</g>'
                f'<g filter="url(#{u}gris)">{ciclo("translate", ["0 0", "0 -14", "0 0"], 3.4)}{ovalo}'
                f'{_e(745, 700, 185, 240, "#6a5a6a")}<g clip-path="url(#{u}ov)">'
                f'{cuerpo(u + "s", dur, s_, Encuadre(sx, sy, ss))}</g>'
                f'<ellipse cx="745" cy="700" rx="185" ry="240" fill="none" stroke="#fff0c8" stroke-width="14"/></g></g>')
    base = POSES["de_pie"].con(cabeza_baja=18, cabeza_ladeo=8)
    d = Actor(DEACON, base, Vista(giro=18), LLANTO, (0.1, 0.7), parpadeos=(0.3, 1.7), borde="#9ab8ff", luz=1,
              claves=[(0.1, {}), (0.6, {"pose": base.con(cabeza_baja=22, cabeza_ladeo=10)}), (2.4, {}),
                      (2.95, {"pose": base.con(cabeza_baja=-6, cabeza_ladeo=-4, cabeza_giro=22),
                              "expresion": ASOMBRO_ROTO, "mirada": (0.8, -0.35)})])
    enc = encuadrar("primer", d.esqueleto(), x=390, ajuste=0.73, dy=390)
    empuja = transforma("translate", [0, 0.45, dur], ["-20 26", "-6 8", "14 -16"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, capas(f_, m), actores=[(recuerdo, None), (d, enc)], mover=empuja,
                 delante=destello(2.45, dur, "#ffe6b0", 0.55),
                 atmosfera=lluvia(1, 110, 52, 3, 0.42),
                 rotulos=[rotulo("DEACON\nST. JOHN", 340, 78, t=0.3)], vineta=0.66, foco=(400, 800), t_foto=3.4)


def _infectado(uid, dur, p, x, y, s, fase, giro=0.0, expr=RUGIDO, penumbra=0.0, avance=(0, 0)):
    """Un infectado encorvado que avanza a tirones."""
    b = POSES["de_pie"].con(torso=16, cabeza_ladeo=16 if fase % 2 else -16, cabeza_baja=4,
                            brazo_a=((22, 52), (10, 74)), brazo_b=((26, 66), (8, 100)),
                            mano_a="abierta", mano_b="abierta", pierna_a=((10, -14), (6, -22)),
                            pierna_b=((10, 18), (4, 4)))
    k = 0.25 + (fase % 3) * 0.12
    a = Actor(p, b, Vista(giro=giro), expr, parpadeos=(), fase=fase * 0.4, penumbra=penumbra,
              claves=[(k, {}), (k + 0.45, {"pose": b.con(cabeza_ladeo=-b.cabeza_ladeo, torso=24,
                                                         brazo_a=b.brazo_b, brazo_b=b.brazo_a)}),
                      (k + 1.15, {}), (k + 1.7, {"pose": b.con(torso=12)})])
    mv = transforma("translate", [0, dur], ["0 0", f"{avance[0]} {avance[1]}"], dur, "0.3 0.2 0.7 0.8")
    return f"<g>{mv}{sombra(x, y, 110 * s)}{cuerpo(uid, dur, a, Encuadre(x, y, s))}</g>"


def S002():
    """La plaga: un vecino se vuelve infectado delante de Deacon."""
    u, dur = "S002", DUR["S002"]
    f_, m = ciudad_en_llamas(u, 800, 5)
    horda = "".join(_infectado(f"{u}h{i}", dur, p, x, y, s, i, g, penumbra=0.35, avance=(dx, 30))
                    for i, (p, x, y, s, g, dx) in enumerate(((FREAKER_B, 120, 985, .62, 14, 30),
                                                             (FREAKER_C, 290, 930, .5, 8, 20),
                                                             (FREAKER, 880, 940, .52, -12, -30))))
    t0 = 1.05
    base = POSES["de_pie"].con(torso=8, cabeza_baja=14, brazo_a=((40, 20), (-30, 60)), brazo_b=((20, 6), (20, 30)),
                               mano_a="abierta", mano_b="abierta")
    retuerce = base.con(torso=18, ladeo=-10, cabeza_ladeo=-20, brazo_b=((70, 30), (110, 50)))
    claves = [(0.15, {}), (0.6, {"pose": retuerce, "expresion": "dolor"}), (t0, {"pose": base.con(cabeza_ladeo=16)}),
              (1.7, {"pose": base.con(cabeza_ladeo=-8, cabeza_baja=-4, torso=20, brazo_a=((30, 60), (10, 90)),
                                      brazo_b=((30, 70), (10, 100))), "expresion": RUGIDO})]
    piel_sana = Actor(VECINO, base, Vista(giro=14), "miedo", parpadeos=(), claves=claves)
    piel_gris = Actor(FREAKER.con(nombre="freaker_v", color=VECINO.color, pelo=VECINO.pelo, pantalon=VECINO.pantalon,
                                  interior=VECINO.interior, corpulencia=VECINO.corpulencia, mandibula=VECINO.mandibula),
                      base, Vista(giro=14), "miedo", parpadeos=(), claves=claves)
    enc = Encuadre(292, 1350, 1.06)
    muta = (sombra(292, 1350, 150) + cuerpo(u + "v", dur, piel_sana, enc)
            + f'<g opacity="0">{anima("opacity", [0, t0 - .15, t0, t0 + .12, t0 + .3], [0, 0, .9, .3, 1], dur)}'
            + cuerpo(u + "g", dur, piel_gris, enc) + "</g>")
    dp = POSES["de_pie"].con(torso=-8, brazo_a=((20, 10), (20, 30)), brazo_b=((30, 30), (50, 60)), mano_a="puno",
                             mano_b="abierta")
    d = Actor(DEACON, dp.con(torso=0), Vista(giro=-46), "neutral", (-0.8, 0), borde="#ffa040", luz=-1,
              claves=[(0.5, {}), (t0 + .1, {"pose": dp, "expresion": ASOMBRO}), (2.2, {}),
                      (2.7, {"pose": dp.con(torso=-4, cabeza_baja=8), "expresion": "determinacion"})])
    return Plano(u, dur, capas(f_, m), actores=[(horda, None), (muta, None), (d, Encuadre(790, 1420, 1.18))],
                 delante=destello(t0, dur, "#c8e0b0", 0.4),
                 atmosfera=brasas(2, 36), rotulos=[rotulo("LA PLAGA", 320, 90, caja="#c0392b", t=0.3)],
                 vineta=0.66, foco=(420, 700), t_foto=2.2)


def S003():
    """Huyen juntos: Sarah, vendada, se apoya en Deacon."""
    u, dur = "S003", DUR["S003"]
    f_, m = ciudad_en_llamas(u, 860, 11)
    bote = ciclo("translate", ["0 0", "0 -20", "0 0"], 0.62)
    horda = "".join(_infectado(f"{u}h{i}", dur, p, x, 990, .42, i, g, penumbra=0.55, avance=(0, 26))
                    for i, (p, x, g) in enumerate(((FREAKER, 110, 12), (FREAKER_B, 900, -12))))
    dp = POSES["correr"].con(torso=10, brazo_a=((36, 12), (-48, 56)), brazo_b=((14, -30), (10, 40)),
                             mano_a="abierta", mano_b="puno", pierna_a=((6, -16), (4, -60)),
                             pierna_b=((6, 40), (4, -6)))
    d = Actor(DEACON, dp, Vista(giro=-20), "determinacion", (-0.4, 0), borde="#ffa040", luz=1, parpadeos=(1.4,),
              claves=[(0.1, {}), (0.55, {"pose": dp.con(pierna_a=dp.pierna_b, pierna_b=dp.pierna_a, torso=16)}),
                      (1.05, {"pose": dp}), (1.55, {"pose": dp.con(cabeza_giro=50, cabeza_baja=4), "mirada": (0.8, 0)}),
                      (2.3, {"pose": dp.con(pierna_a=dp.pierna_b, pierna_b=dp.pierna_a, cabeza_giro=40)})])
    sp = POSES["de_pie"].con(torso=16, ladeo=12, cabeza_ladeo=14, cabeza_baja=12,
                             brazo_a=((22, 18), (-44, 46)), brazo_b=((52, -20), (116, -20)), mano_a="abierta",
                             pierna_a=((4, 28), (3, -10)), pierna_b=((4, -14), (3, -44)))
    s_ = Actor(SARAH_HERIDA, sp, Vista(giro=-14), "dolor", (-0.2, 0.3), borde="#ffa040", luz=-1, parpadeos=(),
               claves=[(0.15, {}), (0.6, {"pose": sp.con(torso=22, cabeza_baja=18)}),
                       (1.15, {"pose": sp.con(pierna_a=sp.pierna_b, pierna_b=sp.pierna_a)}),
                       (1.8, {"pose": sp.con(cabeza_baja=2, cabeza_ladeo=4), "expresion": "miedo"})])
    pareja = (f"<g>{bote}"
              + cuerpo(u + "d", dur, d, Encuadre(686, 1780, 1.72))
              + cuerpo(u + "s", dur, s_, Encuadre(374, 1790, 1.66)) + "</g>")
    entra = transforma("translate", [0, 0.6, dur], ["90 -10", "14 0", "-40 8"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, capas(f_, m), actores=[(horda, None), (pareja, None)], mover=entra,
                 atmosfera=brasas(3, 40), rotulos=[rotulo("SARAH", 320, 96, caja="#c25a62", t=0.2)],
                 vineta=0.66, foco=(512, 700), t_foto=1.9)


def _sarah_en_puerta(uid, dur, expr, claves, pose=None, x=0, y=108, s=0.56, mirada=(0.0, 0.5)):
    sp = pose or POSES["de_pie"].con(brazo_b=((24, 40), (40, 60)), mano_b="abierta", cabeza_baja=8)
    a = Actor(SARAH_HERIDA, sp, Vista(giro=10), expr, mirada, claves=claves(sp), parpadeos=(1.2,), borde="#ffb060")
    return por_pelvis(uid, dur, a, x, y, s)


def S004():
    """Contrapicado: el helicóptero despega con Sarah sola en la puerta."""
    u, dur = "S004", DUR["S004"]
    f_ = _lienzo(u, "#0b1024", "#242048", "#7a2c2a", "#e0702a") + brillo(u, 512, 1300, 800, 500, "#ff8a2a", 0.8)
    rnd = random.Random(4)
    f_ += "".join(_c(rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(1.5, 3), "#fff0d0", op=.7) for _ in range(40))
    m = arboleda(12, 1500, 520, "#120d18", 170) + llama(90, 1330, 2.0, 1) + llama(940, 1350, 2.3, 2)
    m += humo(u, 900, 1200, "#1c141c", 6, 700, 3, 1.8)
    s_ = _sarah_en_puerta(u + "s", dur, "miedo", lambda sp: [
        (0.4, {}), (1.0, {"pose": sp.con(brazo_b=((40, 56), (30, 80)), cabeza_baja=16), "expresion": "tristeza"})],
        x=4, y=128, s=0.58)
    sube = transforma("translate", [0, 0.5, dur], ["0 130", "0 70", "0 -60"], dur, "0.45 0 0.55 1")
    haz = _p("M 790 850 L 640 1600 L 1080 1600 Z", "#fff6c8", op=.14)
    heli = f"<g>{sube}{haz}{helicoptero(590, 760, 1.2, s_)}</g>"
    return Plano(u, dur, capas(f_, m), actores=[(heli, None)],
                 atmosfera=brasas(4, 30) + polvo(14, 40, "#c9b8a0", 900, 1500, 0.7),
                 rotulos=[rotulo("UN SOLO SITIO", 340, 82, t=0.3)], vineta=0.66, foco=(560, 700), t_foto=1.8)


def S005():
    """Picado: Deacon y Boozer en tierra mirando cómo se va."""
    u, dur = "S005", DUR["S005"]
    f_ = _lienzo(u, "#2c2030", "#4a3034", "#3a2a30")
    rnd = random.Random(8)
    for y in range(160, 1700, 110):
        for x in range(-200, 1200, 190):
            f_ += _p(f"M {x + rnd.randint(-40, 40)} {y} l {rnd.randint(20, 80)} {rnd.randint(-12, 12)}",
                     borde=7, color="#2a1c26", op=.8)
    m = (_c(512, 1130, 470, "none", 26, color="#c9b46a", op=.55) + _c(512, 1130, 380, "none", 10, color="#c9b46a", op=.35)
         + brillo(u, 930, 300, 420, 420, "#ff7a2a", 0.8) + llama(970, 440, 1.3, 1) + llama(40, 520, 1.0, 2))
    luz = (f'<g>{transforma("translate", [0, dur], ["0 0", "-240 -330"], dur, "0.45 0 0.55 1")}'
           f'{brillo(u + "l", 560, 1000, 430, 430, "#fff6d0", 0.6)}</g>')
    dp = POSES["de_pie"].con(cabeza_baja=-16, brazo_b=((20, 6), (10, 16)), mano_a="puno", mano_b="puno",
                             pierna_a=((9, 0), (6, 0)), pierna_b=((9, 0), (6, 0)))
    d = Actor(DEACON, dp, Vista(giro=18, picado=14), "tristeza", (0.3, -0.7), borde="#ffa040", luz=1,
              claves=[(0.5, {}), (1.2, {"pose": dp.con(cabeza_baja=-4, torso=6), "expresion": LLANTO}), (2.2, {}),
                      (2.8, {"pose": dp.con(cabeza_baja=8), "expresion": "determinacion"})])
    bp = POSES["de_pie"].con(cabeza_baja=-14, brazo_a=((64, 34), (78, 40)), mano_a="abierta", cabeza_giro=-6)
    b = Actor(BOOZER, bp.con(brazo_a=((12, 0), (8, 8))), Vista(giro=-20, picado=14), "tristeza", (-0.4, -0.6),
              borde="#ffa040", luz=1, parpadeos=(2.0,), fase=1.1,
              claves=[(0.35, {}), (1.1, {"pose": bp}), (1.6, {}),
                      (2.2, {"pose": bp.con(cabeza_giro=-30, cabeza_baja=4), "mirada": (-0.8, 0.1)})])
    pareja = (sombra(322, 1330, 150) + sombra(700, 1320, 180)
              + cuerpo(u + "d", dur, d, Encuadre(318, 1335, 1.14))
              + cuerpo(u + "b", dur, b, Encuadre(705, 1322, 1.12)))
    cae = transforma("translate", [0, 0.5, dur], ["0 -46", "0 -8", "0 18"], dur, "0.16 1 0.3 1")
    papeles = "".join(f'<g transform="translate({x} {y})"><g>{ciclo("rotate", ["-30", "40", "-30"], 1.1, i * .3)}'
                      f'<rect x="-22" y="-15" width="44" height="30" fill="#e8e0cc" stroke="{TINTA}" stroke-width="4"/>'
                      f'</g>{transforma("translate", [0, dur], ["0 0", f"{-160 - i * 20} {60 + i * 14}"], dur)}</g>'
                      for i, (x, y) in enumerate(((200, 700), (900, 820), (760, 560), (360, 1290))))
    return Plano(u, dur, capas(f_, m + luz), actores=[(pareja, None)], mover=cae,
                 atmosfera=papeles + brasas(5, 22),
                 rotulos=[rotulo("BOOZER", 330, 92, caja="#c9743a", t=0.6, x=640)], vineta=0.66,
                 foco=(512, 800), t_foto=1.9)


def S006():
    """Sobre el hombro: Deacon, de espaldas, le promete que irá a buscarla."""
    u, dur = "S006", DUR["S006"]
    f_ = _lienzo(u, "#10162e", "#3a2c50", "#b0482a", "#e8903a") + brillo(u, 700, 900, 640, 380, "#ff9a3a", 0.8)
    m = arboleda(15, 1010, 300, "#22192a", 120) + _r(-160, 1000, W + 320, 800, "#2a2028", 8)
    cartel = (_p("M 760 1150 V 920", borde=30) + _p("M 760 1150 V 920", borde=14, color="#6a4a30")
              + _p("M 610 890 H 880 L 940 950 L 880 1010 H 610 Z", "#e8dcae", 10)
              + _t(755, 942, "CAMPAMENTO", 36, "#2a2030") + _t(755, 990, "FEDERAL", 36, "#2a2030"))
    s_ = _sarah_en_puerta(u + "s", dur, "tristeza", lambda sp: [
        (0.6, {}), (1.4, {"pose": sp.con(brazo_b=((36, 66), (20, 88)), cabeza_baja=2), "expresion": "miedo"}),
        (2.3, {}), (2.9, {"expresion": "tristeza", "pose": sp.con(cabeza_baja=18, brazo_b=((30, 60), (20, 80)))})],
        x=6, y=134, s=0.6, mirada=(-0.6, 0.4))
    sube = transforma("translate", [0, 1.8, dur], ["0 26", "0 0", "36 -90"], dur, "0.45 0 0.55 1")
    heli = f"<g>{sube}{helicoptero(700, 680, 1.05, s_)}</g>"
    dp = POSES["de_pie"].con(cabeza_baja=-8, cabeza_giro=24, brazo_b=((40, 40), (60, 70)), mano_b="abierta",
                             brazo_a=((12, 0), (8, 8)))
    d = Actor(DEACON, dp.con(brazo_b=((12, 0), (8, 8))), Vista(giro=166), "determinacion", (0.5, -0.3),
              borde="#ffa040", luz=1, parpadeos=(), 
              claves=[(0.25, {}), (1.0, {"pose": dp.con(brazo_b=((60, 40), (100, 60)))}), (2.4, {}),
                      (3.1, {"pose": dp.con(brazo_b=((74, 30), (130, 40)), mano_b="abierta", cabeza_baja=-2)})])
    return Plano(u, dur, capas(f_, m + cartel), actores=[(heli, None), (d, Encuadre(318, 1900, 1.74))],
                 atmosfera=brasas(6, 22) + polvo(16, 30, "#c9b8a0", 800, 1400, 0.6),
                 rotulos=[rotulo("TE ENCONTRARÉ", 340, 80, t=1.0)], vineta=0.66, foco=(600, 750), t_foto=2.0)


def S007():
    """Detalle: la radio que trae la mala noticia."""
    u, dur = "S007", DUR["S007"]
    f_ = _lienzo(u, "#24160f", "#4a2e1c", "#2a1a12")
    for x in range(-100, 1100, 190):
        f_ += _p(f"M {x} -100 V 1640", borde=8, color="#1c100a", op=.7)
    f_ += brillo(u, 200, 320, 520, 480, "#ffb060", 0.55)
    mapa = (_p("M 40 1000 L 960 930 L 1070 1480 L -30 1520 Z", "#d8cba0", 9)
            + _p("M 90 1300 C 260 1180 420 1360 620 1210 C 760 1110 860 1160 960 1080", borde=12, color="#8a7a52")
            + _c(760, 1150, 76, "none", 14, color="#b0342c") + _t(760, 1270, "CAMPAMENTO", 40, "#5a2a1c"))
    pant = (_r(300, 640, 250, 130, "#9fd86a", 8, 14)
            + _p("M 316 706 l 26 0 14 -40 20 76 20 -56 16 30 18 -44 18 58 22 -24 40 0", borde=8, color="#1f3a14",
                 extra=anima_bucle("opacity", "1;0.35;1;0.6;1", 0.45)))
    reja = "".join(_p(f"M 310 {y} H 700", borde=16, color="#14120e") for y in range(830, 1000, 36))
    radio = (_p("M 300 520 L 268 260", borde=30) + _p("M 300 520 L 268 260", borde=14, color="#5a6048")
             + _r(250, 500, 510, 560, "#454c36", 12, 46) + _r(290, 608, 430, 196, "#2a2e20", 8, 18) + pant
             + _c(640, 706, 56, "#1c1e16", 9) + f'<g>{ciclo("rotate", ["-50 640 706", "60 640 706", "-50 640 706"], 1.6)}'
             + _p("M 640 706 V 662", borde=12, color="#e8e0c8") + "</g>" + reja
             + _c(660, 560, 22, "#ff4a3a", 7, anima_bucle("opacity", "1;0.2;1", 0.6))
             + brillo(u + "r", 660, 560, 90, 90, "#ff4a3a", 0.6, parpadeo=1.2))
    ondas = ""
    for i in range(3):
        for sg, x in ((-1, 220), (1, 790)):
            ondas += (f'<path d="M {x} 720 q {sg * 70} 110 0 220" fill="none" stroke="#ffe0a0" stroke-width="14" '
                      f'stroke-linecap="round" opacity="0"><animate attributeName="opacity" dur="1.2s" begin="{i * .4 - 1.2:.1f}s" '
                      f'repeatCount="indefinite" values="0;1;0"/><animateTransform attributeName="transform" type="translate" '
                      f'dur="1.2s" begin="{i * .4 - 1.2:.1f}s" repeatCount="indefinite" values="0 0;{sg * 90} 0"/></path>')
    sube = transforma("translate", [0, 0.5, dur], ["0 70", "0 6", "0 -10"], dur, "0.16 1 0.3 1")
    tiembla = ciclo("translate", ["0 0", "6 -3", "-5 2", "0 0"], 0.3)
    obj = f"<g>{sube}<g>{tiembla}{_g(0, -20, radio)}</g>{ondas}</g>"
    return Plano(u, dur, capas(f_, mapa), actores=[(obj, None)], atmosfera=polvo(7, 30, "#ffd090", 250, 1300, 0.6),
                 vineta=0.72, foco=(512, 740), t_foto=1.3)


def _tienda(x, y, s, color):
    return _g(x, y, _p("M -170 0 L -30 -150 L 40 -80 L 80 -130 L 180 0 Z", color, 8)
              + _p("M -30 -150 L -64 0 H 30 Z", "#14100e", 6)
              + _p("M 80 -130 L 120 -60 L 96 -54 L 134 -6", borde=6, color=oscuro(color, .4)), s)


def _valla(x0, x1, y, alto, giro=0):
    out = ""
    for x in range(x0, x1 + 1, 110):
        out += _p(f"M {x} {y} V {y - alto}", borde=18, color="#3a2c22")
    for k in (0.3, 0.62, 0.94):
        h = y - alto * k
        d = f"M {x0} {f(h)} " + "".join(f"Q {x + 55} {f(h + 26)} {x + 110} {f(h)} " for x in range(x0, x1, 110))
        out += _p(d, borde=7, color="#aab0b4")
        out += "".join(_p(f"M {x - 10} {f(h + 4)} l 20 18 m 0 -18 l -20 18", borde=5, color="#aab0b4")
                       for x in range(x0 + 55, x1, 110))
    return f'<g transform="rotate({giro} {(x0 + x1) / 2} {y})">{out}</g>'


def S008():
    """Gran general: el campamento arrasado y Deacon, de rodillas, de espaldas."""
    u, dur = "S008", DUR["S008"]
    f_ = _lienzo(u, "#23283a", "#555468", "#a07058", "#d89a60") + brillo(u, 760, 720, 460, 280, "#ffb060", 0.6)
    f_ += niebla(u, 21, 760, "#b0a8a8", 0.45, 5) + arboleda(17, 800, 300, "#3a3a46", 110)
    m = _r(-160, 790, W + 320, 1000, "#4a3c36", 8)
    m += (_tienda(180, 900, 1.15, "#8a8468") + _tienda(860, 880, .95, "#6f7a64") + _tienda(560, 830, .62, "#7a7060")
          + _valla(-80, 250, 1010, 250, -9) + _valla(780, 1110, 990, 230, 11)
          + llama(150, 890, .9, 1) + llama(880, 860, .7, 2)
          + humo(u, 150, 800, "#23202a", 7, 560, 3.4, 1.4) + humo(u + "b", 880, 790, "#23202a", 7, 520, 3, 1.2))
    cartel = _g(760, 1190, _r(-170, -56, 340, 108, "#e8dcae", 10, 8) + _t(0, 14, "CAMPAMENTO", 36, "#2a2030")
                + _p("M -130 -40 L 120 36 M 120 -40 L -130 36", borde=10, color="#b0342c"), 1.0, 12)
    base = POSES["de_rodillas"].con(cabeza_baja=-6, brazo_a=((12, 4), (8, 10)), brazo_b=((12, 4), (8, 10)))
    d = Actor(DEACON, base, Vista(giro=174), "tristeza", parpadeos=(), borde="#ffc080", luz=1,
              claves=[(0.35, {}), (1.4, {"pose": base.con(torso=16, cabeza_baja=20, cabeza_ladeo=10)}), (2.0, {}),
                      (2.7, {"pose": base.con(torso=22, cabeza_baja=26, cabeza_ladeo=12,
                                              brazo_a=((40, 10), (150, 10)), brazo_b=((40, 10), (150, 10)))})])
    aleja = transforma("translate", [0, 0.5, dur], ["0 24", "0 8", "0 -8"], dur, "0.3 0.1 0.4 1")
    return Plano(u, dur, capas(f_, m + cartel), actores=[(sombra(430, 1270, 150), None), (d, Encuadre(430, 1270, .92))],
                 mover=aleja, atmosfera=polvo(8, 50, "#d8d0c8", 200, 1300, 0.7), vineta=0.66,
                 foco=(480, 750), t_foto=2.6)


def _bosque_corre(uid, hz, seg_lejos, seg_cerca, cols):
    out = ""
    for k, (col, alto, seg) in enumerate(((cols[0], 270, seg_lejos), (cols[1], 430, seg_cerca))):
        tira = "".join(pino(x, hz + 20 + k * 50, alto + ((x // 150) % 8 * 37) % 130, col) for x in range(-150, 2400, 150))
        out += f'<g>{ciclo("translate", ["0 0", "-1200 0"], seg, curvas="0 0 1 1")}{tira}</g>'
    return out


def S009():
    """Dos años después: la moto viene de frente por la carretera mojada."""
    u, dur = "S009", DUR["S009"]
    f_ = _lienzo(u, "#2c3a4a", "#66767c", "#aab4ac") + niebla(u, 31, 700, "#d8e0d8", 0.55, 6)
    f_ += arboleda(22, 780, 300, "#5a7068", 100)
    m = arboleda(23, 850, 560, "#243a30", 150, -160, 330) + arboleda(24, 850, 560, "#243a30", 150, 760, 1200)
    m += _r(-160, 790, W + 320, 1000, "#1c2a22")
    m += _p("M 452 790 H 572 L 1190 1700 H -166 Z", "#3a3e4a", 9)
    m += _p("M 463 790 L -60 1700 M 561 790 L 1084 1700", borde=10, color="#d8d8d0", op=.8)
    m += ('<path d="M 512 800 L 512 1700" fill="none" stroke="#e8b83a" stroke-width="18" stroke-dasharray="70 90">'
          '<animate attributeName="stroke-dashoffset" dur="0.28s" repeatCount="indefinite" values="160;0"/></path>')
    m += niebla(u, 33, 830, "#d0d8d0", 0.6, 5)
    dp = POSES["sentado"].con(torso=16, brazo_a=((48, 42), (6, 74)), brazo_b=((48, 42), (6, 74)), mano_a="puno",
                              mano_b="puno", pierna_a=((26, 70), (8, 0)), pierna_b=((26, 70), (8, 0)), cabeza_baja=2)
    d = Actor(DEACON, dp, Vista(giro=0), "determinacion", (0, 0), borde="#e8f0ff", parpadeos=(1.3,), respira=False,
              claves=[(0.5, {}), (1.1, {"pose": dp.con(ladeo=7, cabeza_ladeo=-5)}), (1.6, {}),
                      (2.3, {"pose": dp.con(ladeo=-6, cabeza_ladeo=5)})])
    mx, my, s = 512, 920, 1.12
    hombres = d.esqueleto().marca("mano_a")
    enc = Encuadre(mx, my - hombres[1] * s, s)
    piloto = cuerpo(u + "d", dur, d, enc)
    moto = sombra(mx, my + 340, 250, .55) + piloto + _g(mx, my, moto_frente(u + "m"), 1.15)
    agua = "".join(f'<path d="M {mx + sg * 70} {my + 340} q {sg * 90} -90 {sg * 220} -20" fill="none" stroke="#e0ecf4" '
                   f'stroke-width="10" stroke-linecap="round" stroke-dasharray="18 26" opacity="0.8">'
                   f'{anima_bucle("stroke-dashoffset", "88;0", 0.3)}</path>' for sg in (-1, 1))
    llega = (f'<g transform="translate({mx} {my})"><g>{transforma("scale", [0, 0.7, dur], [0.72, 0.94, 1.04], dur, "0.16 1 0.3 1")}'
             f'<g>{ciclo("translate", ["0 0", "0 7", "0 0"], 0.24)}<g transform="translate({-mx} {-my})">{moto}{agua}'
             '</g></g></g></g>')
    return Plano(u, dur, capas(f_, m), actores=[(llega, None)],
                 atmosfera=lluvia(9, 120, 56, 3, 0.45) + salpicaduras(9, 1150, 1500, 26),
                 rotulos=[rotulo("2 AÑOS DESPUÉS", 320, 78, t=0.25)], vineta=0.6, foco=(512, 800), t_foto=1.8,
                 camara=0)


def S010():
    """Picado: Deacon, solo, rodeado por la horda."""
    u, dur = "S010", DUR["S010"]
    f_ = _lienzo(u, "#4a4046", "#6a5648", "#3a3430")
    rnd = random.Random(10)
    for _ in range(90):
        x, y = rnd.uniform(-100, 1100), rnd.uniform(150, 1600)
        f_ += _p(f"M {f(x)} {f(y)} q 12 -20 20 0 q 8 -24 18 -2", borde=6, color="#4a3c34")
    m = (_p("M 330 -100 H 690 L 900 1700 H 120 Z", "#46434c", 9)
         + _p("M 510 100 V 1600", borde=14, color="#c9963a", op=.6, extra="")
         + "".join(pino(x, y, 420, "#1e3028") for x, y in ((-20, 560), (80, 420), (960, 470), (1040, 700), (-60, 960))))
    def fk(i, p, x, y, s, g, dx, dy):
        return _infectado(f"{u}h{i}", dur, p, x, y, s, i, g, avance=(dx, dy))
    atras = (fk(0, FREAKER, 270, 720, .5, 40, 26, 34) + fk(1, FREAKER_B, 500, 640, .46, 0, 0, 40)
             + fk(2, FREAKER_C, 760, 730, .52, -40, -26, 34) + fk(3, FREAKER_B, 150, 940, .66, 66, 60, 20)
             + fk(4, FREAKER, 890, 950, .68, -66, -60, 20))
    delante = fk(5, FREAKER_C, 110, 1420, .92, 120, 70, -30) + fk(6, FREAKER_B, 935, 1450, .98, -126, -70, -30)
    dp = POSES["decidido"].con(brazo_a=((24, 10), (16, 40)), brazo_b=((40, 50), (30, 84)), mano_a="puno",
                               mano_b="pistola", torso=6)
    d = Actor(DEACON, dp.con(cabeza_giro=-30), Vista(giro=-8, picado=22), "determinacion", (-0.6, 0),
              borde="#ffd090", luz=1, parpadeos=(2.2,),
              claves=[(0.2, {}), (0.9, {"pose": dp.con(cabeza_giro=30, ladeo=-6), "mirada": (0.7, 0)}), (1.7, {}),
                      (2.4, {"pose": dp.con(cabeza_giro=-22, ladeo=5, torso=10), "mirada": (-0.5, 0),
                             "expresion": "furia"})])
    aro = _e(512, 1150, 190, 60, "#ffd890", 0, .22)
    return Plano(u, dur, capas(f_, m), actores=[(atras, None), (aro + sombra(512, 1150, 130), None),
                                              (d, Encuadre(512, 1150, .93)), (delante, None)],
                 atmosfera=niebla(u, 41, 500, "#c9c0b8", 0.4, 5) + polvo(10, 26, "#e8d8c0", 300, 1300, 0.6),
                 vineta=0.72, foco=(512, 900), t_foto=1.9)


def S011():
    """Contrapicado: ve el helicóptero y la cara se le ilumina."""
    u, dur = "S011", DUR["S011"]
    f_ = _lienzo(u, "#2a2c58", "#7a4a68", "#e0784a", "#ffb060") + brillo(u, 820, 760, 520, 420, "#ffd070", 0.85)
    for y, x, op in ((300, 200, .35), (520, 760, .5), (720, 320, .4)):
        f_ += (f'<g opacity="{op}">{ciclo("translate", ["0 0", "40 0", "0 0"], 6, x % 3)}' + _e(x, y, 260, 30, "#ffd0a0")
               + _e(x + 80, y + 30, 200, 22, "#ffd0a0") + "</g>")
    m = "".join(pino(x, 1330, alto, "#1c1a2c") for x, alto in ((-20, 900), (110, 640), (900, 720), (1030, 980)))
    cruza = transforma("translate", [0, 0.6, dur], ["-520 40", "-190 0", "300 -50"], dur, "0.3 0.3 0.7 0.7")
    heli = f"<g>{cruza}{helicoptero(560, 470, .5)}</g>"
    base = POSES["de_pie"].con(cabeza_baja=8, cabeza_giro=10, brazo_a=((8, 0), (4, 8)), brazo_b=((8, 0), (4, 8)))
    mira = base.con(cabeza_baja=-18, cabeza_giro=-24)
    d = Actor(DEACON, base, Vista(giro=14, picado=-12), "tristeza", (0.0, 0.3), borde="#ffd070", luz=1,
              parpadeos=(0.3,),
              claves=[(0.4, {}), (1.0, {"pose": mira, "expresion": ASOMBRO, "mirada": (-0.5, -0.8)}), (1.8, {}),
                      (2.5, {"pose": mira.con(cabeza_giro=6), "mirada": (0.3, -0.8), "expresion": ASOMBRO_ROTO}),
                      (3.4, {"pose": mira.con(cabeza_giro=24, cabeza_baja=-12), "mirada": (0.7, -0.7),
                             "expresion": ESPERANZA})])
    enc = encuadrar("primer", d.esqueleto(), x=500, ajuste=0.8, dy=390)
    luz = (f'<rect width="{W}" height="{H}" fill="#ffd890" opacity="0">'
           f'{anima("opacity", [0, 2.6, 3.6], [0, 0, 0.16], dur)}</rect>')
    return Plano(u, dur, capas(f_, m), actores=[(heli, None), (d, enc)], delante=luz,
                 atmosfera=polvo(11, 34, "#ffe0a0", 250, 1300, 0.85), vineta=0.6, foco=(470, 800), t_foto=3.5)


def _soldado(uid, dur, x, y, s, giro, fase, penumbra=0.0):
    sp = POSES["de_pie"].con(brazo_a=((8, 48), (-40, 84)), brazo_b=((24, 24), (-54, 76)), mano_a="puno", mano_b="puno")
    a = Actor(MILICIANO, sp, Vista(giro=giro), DURO, parpadeos=(1.6,), fase=fase, penumbra=penumbra,
              claves=[(0.6 + fase * .2, {}), (1.5 + fase * .2, {"pose": sp.con(cabeza_giro=26 if giro < 0 else -26)})])
    enc = Encuadre(x, y, s)
    h1, h2 = enc.punto(a.esqueleto().marca("mano_a")), enc.punto(a.esqueleto().marca("mano_b"))
    cx, cy = (h1[0] + h2[0]) / 2, (h1[1] + h2[1]) / 2
    arma = _g(cx, cy, _r(-90, -16, 150, 30, "#2c3028", 7, 6) + _r(55, -10, 80, 12, "#1c1e18", 5, 3)
              + _p("M -86 -8 L -140 14 L -128 40 L -70 14 Z", "#3a2c20", 6) + _p("M -6 12 L 6 56 L 34 50 L 22 12 Z", "#1c1e18", 6),
              s * 1.05, -18)
    return sombra(x, y, 100 * s) + cuerpo(uid, dur, a, enc) + arma


def S012():
    """Gran general: la presa de la milicia; la moto se acerca."""
    u, dur = "S012", DUR["S012"]
    f_ = _lienzo(u, "#3c4464", "#8a6a70", "#e09a60") + brillo(u, 170, 620, 400, 300, "#ffd080", 0.7)
    f_ += _p("M -160 700 L 80 460 L 300 640 L 520 420 L 780 640 L 960 480 L 1190 660 V 900 H -160 Z", "#5a5268", 7)
    m = arboleda(25, 760, 240, "#2c3a3a", 90)
    m += _p("M -160 640 H 1190 L 1120 990 H -90 Z", "#9a968c", 10) + _r(-160, 612, W + 320, 40, "#b4b0a4", 9)
    for x in range(-40, 1100, 190):
        m += _p(f"M {x} 654 L {x + 24} 990", borde=26, color="#7c786e")
    for x in (290, 660):
        m += _r(x, 750, 100, 80, "#2c2a30", 8, 8)
        m += (f'<path d="M {x + 16} 826 q -6 90 -20 170 h 110 q -18 -80 -22 -170 Z" fill="#cfe8f0" opacity="0.85">'
              f'{anima_bucle("opacity", "0.85;0.55;0.85", 0.5)}</path>')
    for x in (90, 860):
        m += (_p(f"M {x} 612 L {x + 14} 450 M {x + 90} 612 L {x + 76} 450", borde=16, color="#3a3228")
              + _r(x - 14, 390, 118, 80, "#4a5236", 9, 6) + _p(f"M {x - 30} 392 L {x + 45} 340 L {x + 120} 392 Z", "#353c28", 9))
        m += _p(f"M {x + 45} 430 L {x + 45 + (300 if x < 500 else -300)} 1000 L {x + 45 + (460 if x < 500 else -460)} 960 Z",
                "#fff6c8", op=.16, extra=anima_bucle("opacity", "0.2;0.08;0.2", 1.8))
    m += (_p("M 512 612 V 470", borde=14) + _g(516, 480, f'<g>{ciclo("scale", ["1 1", "0.82 1.06", "1 1"], 0.9)}'
                        + _p("M 0 0 Q 50 -14 110 4 L 106 70 Q 50 52 0 66 Z", "#7a2c26", 8) + _p("M 52 14 l 6 13 14 2 -10 10 3 14 -13 -7 -13 7 3 -14 -10 -10 14 -2 Z", "#e8dcae", 4)
                        + "</g>"))
    m += _r(-160, 988, W + 320, 800, "#4a3e38", 8)
    m += _p("M 450 990 H 574 L 930 1700 H 90 Z", "#3a3842", 9)
    m += _p("M 512 1000 V 1600", borde=14, color="#c9963a", op=.7)
    guardias = _soldado(u + "g1", dur, 250, 1110, .5, 24, 0.0) + _soldado(u + "g2", dur, 790, 1110, .5, -24, 1.0)
    barrera = (_r(176, 1100, 40, 80, "#3a3228", 8) + f'<g>{transforma("rotate", [0, dur], ["-2 196 1110", "-2 196 1110"], dur)}'
               + _r(196, 1094, 200, 30, "#e8e0cc", 7, 8)
               + "".join(_p(f"M {x} 1096 l 26 26", borde=14, color="#b0342c") for x in (230, 300)) + "</g>")
    dp = POSES["sentado"].con(torso=18, brazo_a=((6, 46), (2, 84)), brazo_b=((6, 46), (2, 84)), mano_a="puno",
                              mano_b="puno")
    d = Actor(DEACON, dp, Vista(giro=178), "determinacion", borde="#ffc070", luz=-1, parpadeos=(), respira=False)
    atras = (sombra(512, 1470, 120, .5) + _r(478, 1320, 68, 150, "#1b1a22", 9, 30)
             + por_pelvis(u + "d", dur, d, 512, 1326, .78)
             + _r(468, 1330, 88, 46, "#8a322a", 8, 14) + _c(512, 1353, 13, "#ff4a3a", 5)
             + _p("M 468 1400 L 430 1430 M 556 1400 L 594 1430", borde=20))
    avanza = (f'<g transform="translate(512 1100)"><g>{transforma("scale", [0, dur], [1.12, 0.82], dur, "0.3 0.2 0.5 1")}'
              f'<g transform="translate(-512 -1100)"><g>{ciclo("translate", ["0 0", "0 5", "0 0"], 0.26)}{atras}</g></g></g></g>')
    return Plano(u, dur, capas(f_, m), actores=[(guardias + barrera, None), (avanza, None)],
                 atmosfera=polvo(12, 24, "#ffe0a0", 300, 1300, 0.6),
                 rotulos=[rotulo("LA MILICIA", 300, 84, caja="#8a9a52", t=0.9)], vineta=0.62,
                 foco=(512, 760), t_foto=2.4)


def laboratorio(uid, calido=False):
    base = ("#2a4a50", "#426a68") if not calido else ("#3a3a5a", "#9a6a60")
    out = _lienzo(uid, base[0], base[1], base[0])
    for x in range(-100, 1100, 150):
        out += _p(f"M {x} -100 V 1700", borde=5, color="#1c2e34", op=.5)
    for y in range(120, 1600, 150):
        out += _p(f"M -100 {y} H 1200", borde=5, color="#1c2e34", op=.5)
    return out


def S013():
    """El reencuentro: cara a cara, los dos sin creérselo."""
    u, dur = "S013", DUR["S013"]
    f_ = laboratorio(u, calido=True) + brillo(u, 512, 640, 560, 640, "#ffd890", 0.85)
    rayos = "".join(_p(f"M 512 700 L {f(512 + 1400 * math.cos(a - .06))} {f(700 + 1400 * math.sin(a - .06))} "
                       f"L {f(512 + 1400 * math.cos(a + .06))} {f(700 + 1400 * math.sin(a + .06))} Z", "#fff0c8", op=.14)
                    for a in (i * math.pi / 7 for i in range(14)))
    f_ += f'<g>{transforma("rotate", [0, dur], ["0 512 700", "16 512 700"], dur, "0.3 0.2 0.7 0.8")}{rayos}</g>'
    dp = POSES["de_pie"].con(cabeza_giro=10, cabeza_baja=2)
    d = Actor(DEACON, dp, Vista(giro=44), "neutral", (0.7, 0.1), borde="#ffd890", luz=1, parpadeos=(), 
              claves=[(0.1, {}), (0.6, {"pose": dp.con(cabeza_baja=-6, torso=-4), "expresion": ASOMBRO})])
    sp = POSES["de_pie"].con(cabeza_giro=-10, cabeza_baja=-2)
    s_ = Actor(SARAH_BATA, sp, Vista(giro=-44), "neutral", (-0.7, -0.1), borde="#ffd890", luz=-1, parpadeos=(),
               claves=[(0.25, {}), (0.8, {"pose": sp.con(cabeza_baja=-7, torso=-3), "expresion": ASOMBRO_ROTO})])
    s = 1.84
    cd = d.esqueleto().marca("cabeza")
    cs = s_.esqueleto().marca("cabeza")
    enc_d = Encuadre(318 - cd[0] * s, 730 - cd[1] * s, s)
    enc_s = Encuadre(752 - cs[0] * s, 790 - cs[1] * s, s)
    izq = (f'<g>{transforma("translate", [0, 0.55, dur], ["-90 14", "-6 0", "8 -6"], dur, "0.16 1 0.3 1")}'
           f'{cuerpo(u + "d", dur, d, enc_d)}</g>')
    der = (f'<g>{transforma("translate", [0, 0.55, dur], ["90 14", "6 0", "-8 -6"], dur, "0.16 1 0.3 1")}'
           f'{cuerpo(u + "s", dur, s_, enc_s)}</g>')
    return Plano(u, dur, capas(f_), actores=[(izq + der, None)], delante=destello(0.45, dur, "#fff4d0", 0.5),
                 atmosfera=polvo(13, 34, "#fff0b8", 250, 1300, 0.9),
                 rotulos=[rotulo("¡VIVA!", 320, 110, t=1.0)], vineta=0.6, foco=(512, 720), t_foto=1.8)


def _frasco(x, y, s, uid, giro=0, color="#7fe36a"):
    return _g(x, y, brillo(uid, 0, 10, 120, 130, color, 0.8)
              + _p("M -26 -60 V 56 Q -26 84 0 84 Q 26 84 26 56 V -60 Z", "#e6f6f4", 8)
              + _p("M -20 -4 Q -6 -14 4 -4 T 20 -6 V 56 Q 20 76 0 76 Q -20 76 -20 56 Z", color)
              + _r(-32, -84, 64, 28, "#8a8e9c", 7, 7)
              + _c(-6, 50, 6, "#ffffff", 0, anima_bucle("cy", "60;4;60", 1.4)) + _p("M -13 -44 V 36", borde=7, color="#ffffff"),
              s, giro)


def S014():
    """Medio: Sarah en el laboratorio de la milicia, vigilada."""
    u, dur = "S014", DUR["S014"]
    f_ = laboratorio(u)
    pantalla = (_r(560, 380, 390, 280, "#10222c", 10, 16)
                + '<path d="M 590 520 h 60 l 20 -60 26 120 24 -90 18 30 h 170" fill="none" stroke="#6ae0c0" stroke-width="9" '
                  'stroke-linejoin="round" stroke-dasharray="700">'
                + anima_bucle("stroke-dashoffset", "700;0", 1.7) + "</path>")
    estante = _r(40, 480, 300, 22, "#54606a", 8) + "".join(
        _r(x, 480 - h, 46, h, c, 6, 10) for x, h, c in ((60, 90, "#8ac0d8"), (130, 70, "#c9a0d8"), (200, 100, "#9ad8a0"),
                                                       (270, 60, "#e0b870")))
    guardia = _soldado(u + "g", dur, 870, 1190, .76, -18, 0.3, penumbra=0.45)
    sp = POSES["de_pie"].con(brazo_a=((20, 34), (-20, 92)), brazo_b=((40, 40), (50, 118)), mano_a="abierta",
                             mano_b="sujeta", cabeza_baja=12, cabeza_giro=14)
    s_ = Actor(SARAH_BATA, sp, Vista(giro=10), "determinacion", (0.6, 0.1), borde="#bff0d0", luz=1,
               claves=[(0.3, {}), (1.1, {"pose": sp.con(brazo_b=((56, 30), (112, 90)), cabeza_baja=0, cabeza_giro=24),
                                         "mirada": (0.8, -0.4)}), (1.9, {}),
                       (2.5, {"expresion": "tristeza", "mirada": (-0.3, 0.4),
                              "pose": sp.con(brazo_b=((50, 36), (90, 104)), cabeza_baja=16, cabeza_giro=2)})])
    enc = Encuadre(400, 1545, 1.46)
    mano = []
    for t, e in s_.estados():
        esq = s_.esqueleto(e)
        mano.append((t, enc.punto(esq.marca("mano_b"))))
    xf, yf = mano[-1][1]
    frasco = (f'<g>{transforma("translate", [t for t, _ in mano], [f"{f(x - xf)} {f(y - yf)}" for _, (x, y) in mano], dur)}'
              f'{_frasco(xf + 8, yf - 46, 1.0, u + "f", 8)}</g>')
    mesa = (_r(-160, 1170, W + 320, 60, "#8a949c", 9) + _r(-160, 1228, W + 320, 600, "#3a4a54", 9)
            + _g(150, 1168, _p("M -70 0 H 80 M 0 0 V -40 Q -60 -90 -20 -170", borde=34) + _p("M -44 -186 L 24 -150 L 4 -116 L -62 -152 Z", "#c9ccd4", 9)
                 + _r(-60, -74, 90, 18, "#c9ccd4", 7, 6)))
    entra = transforma("translate", [0, 0.5, dur], ["-30 26", "-8 6", "14 -6"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, capas(f_, pantalla + estante), actores=[(guardia, None), (s_, enc), (frasco + mesa, None)],
                 mover=entra, atmosfera=polvo(14, 24, "#bff0d0", 300, 1150, 0.7), vineta=0.66,
                 foco=(430, 750), t_foto=1.6)


def S015():
    """Primerísimo: Sarah entre lágrimas; la foto de Deacon con su lazo negro."""
    u, dur = "S015", DUR["S015"]
    f_ = _lienzo(u, "#171a34", "#2c3058", "#171a34") + brillo(u, 760, 420, 420, 420, "#8aa8ff", 0.5)
    f_ += "".join(_c(x, y, r, "#8aa8ff", op=.12) for x, y, r in ((90, 500, 70), (930, 760, 90), (160, 1000, 50), (880, 300, 40)))
    base = POSES["de_pie"].con(cabeza_baja=12, cabeza_ladeo=-6)
    s_ = Actor(SARAH_BATA, base, Vista(giro=-14), "tristeza", (-0.6, -0.1), borde="#9ab8ff", luz=1, parpadeos=(0.9,),
               claves=[(0.2, {}), (0.9, {"expresion": LLANTO, "pose": base.con(cabeza_baja=16, cabeza_ladeo=-10),
                                         "mirada": (-0.5, 0.4)}), (1.7, {}),
                       (2.4, {"pose": base.con(cabeza_baja=2, cabeza_ladeo=2, cabeza_giro=8), "mirada": (0.1, -0.1),
                              "expresion": ASOMBRO_ROTO})])
    enc = encuadrar("primer", s_.esqueleto(), x=570, ajuste=0.98, dy=200)
    d = Actor(DEACON, POSES["de_pie"], Vista(giro=10), "neutral", parpadeos=(), respira=False)
    cab = d.esqueleto().marca("cabeza")
    foto = (f'<clipPath id="{u}fc"><rect x="-112" y="-140" width="224" height="250"/></clipPath>'
            + _r(-130, -158, 260, 330, "#f1ead8", 9, 8) + _r(-112, -140, 224, 250, "#a08a68", 5)
            + f'<g clip-path="url(#{u}fc)">{cuerpo(u + "d", dur, d, Encuadre(-cab[0] * .72, -10 - cab[1] * .72, .72))}</g>'
            + _p("M 46 -168 L 142 -76 L 142 -30 L 8 -168 Z", "#14121c", 7))
    marco = (f'<g transform="translate(262 420) rotate(-8)"><g>{transforma("translate", [0, 0.5, dur], ["-90 -20", "0 0", "0 10"], dur, "0.16 1 0.3 1")}'
             f'{_g(0, 0, foto, .92)}</g></g>')
    return Plano(u, dur, capas(f_), actores=[(s_, enc), (marco, None)],
                 atmosfera=polvo(15, 26, "#cfe0ff", 250, 1300, 0.7), vineta=0.7, foco=(560, 850), t_foto=2.0)


def S016():
    """Contrapicado: Sarah con la muestra; detrás asoma el coronel."""
    u, dur = "S016", DUR["S016"]
    f_ = _lienzo(u, "#1c1018", "#5a1e24", "#2a1418") + brillo(u, 700, 560, 480, 520, "#ff5a3a", 0.6)
    for x in range(-60, 1100, 200):
        f_ += _p(f"M {x} -100 L {f(512 + (x - 512) * .7)} 1700", borde=18, color="#14080c", op=.55)
    cp = POSES["brazos_cruzados"].con(cabeza_baja=10, cabeza_giro=-12)
    c = Actor(CORONEL, cp.con(cabeza_baja=-4, cabeza_giro=10), Vista(giro=-10, picado=-12), DURO, (-0.6, 0.4),
              borde="#ff6a4a", luz=-1, parpadeos=(1.7,),
              claves=[(0.25, {}), (1.0, {"pose": cp, "mirada": (-0.7, 0.6)}), (1.6, {}),
                      (2.2, {"pose": cp.con(cabeza_baja=16, torso=8), "expresion": "desprecio"})])
    sube = transforma("translate", [0, 0.8, dur], ["40 120", "0 0", "-10 -14"], dur, "0.16 1 0.3 1")
    jefe = f'<g>{sube}{cuerpo(u + "c", dur, c, Encuadre(690, 1665, 1.72))}</g>'
    sp = POSES["de_pie"].con(brazo_a=((34, 46), (30, 128)), mano_a="sujeta", cabeza_baja=4, cabeza_giro=-10)
    s_ = Actor(SARAH_BATA, sp, Vista(giro=26), ESPERANZA, (-0.7, -0.1), borde="#9affb0", luz=-1, parpadeos=(0.8,),
               claves=[(0.4, {}), (1.1, {"pose": sp.con(cabeza_giro=-18, cabeza_baja=-2)}), (1.9, {}),
                       (2.5, {"pose": sp.con(cabeza_giro=30, cabeza_baja=6), "mirada": (0.8, -0.3),
                              "expresion": "miedo"})])
    enc = Encuadre(300, 1590, 1.32)
    hx, hy = enc.punto(s_.esqueleto().marca("mano_a"))
    return Plano(u, dur, capas(f_), actores=[(jefe, None), (s_, enc), (_frasco(hx + 4, hy - 56, 1.1, u + "f", -6), None)],
                 atmosfera=polvo(16, 24, "#ffb0a0", 250, 1200, 0.6),
                 rotulos=[rotulo("EL CORONEL", 300, 80, caja="#7a8a48", t=0.9, x=600)], vineta=0.68,
                 foco=(560, 700), t_foto=1.7)


def S017():
    """Detalle cenital: el coronel mete la muestra en el plano de un arma."""
    u, dur = "S017", DUR["S017"]
    f_ = _lienzo(u, "#24303c", "#3a2a2a", "#1a1418")
    plano = _r(70, 330, 884, 1060, "#2a5a8a", 10, 10)
    for x in range(130, 950, 80):
        plano += _p(f"M {x} 330 V 1390", borde=3, color="#8ac0e8", op=.35)
    for y in range(390, 1390, 80):
        plano += _p(f"M 70 {y} H 954", borde=3, color="#8ac0e8", op=.35)
    misil = ('<path d="M 512 420 C 610 500 630 600 630 700 V 1060 L 720 1180 V 1240 L 630 1200 H 394 L 304 1240 V 1180 L 394 1060 '
             'V 700 C 394 600 414 500 512 420 Z" fill="#1f466e" stroke="#e8f4ff" stroke-width="12" stroke-linejoin="round" '
             'stroke-dasharray="3000">' + anima("stroke-dashoffset", [0, 1.4], [3000, 0], dur) + "</path>")
    hueco = _r(452, 700, 120, 250, "#12243a", 0, 50) + _p("M 394 1060 H 630 M 394 640 H 630", borde=8, color="#e8f4ff")
    calavera = _g(512, 560, _c(0, 0, 40, "#e8f4ff") + _r(-22, 24, 44, 28, "#e8f4ff", 0, 6) + _c(-15, 2, 11, "#1f466e")
                  + _c(15, 2, 11, "#1f466e") + _p("M -8 36 v 16 M 8 36 v 16", borde=5, color="#1f466e"))
    entra = transforma("translate", [0, 0.25, 1.5, 2.2, dur], ["190 -250", "150 -200", "0 0", "0 0", "210 -120"], dur)
    mano = (_p("M 760 -100 L 1150 -40 L 740 640 L 600 540 Z", "#5b6340", 11) + _p("M 628 526 L 756 618", borde=44, color="#e8c35a")
            + _p("M 604 540 C 540 570 506 640 520 700 C 530 730 566 722 572 694 L 590 650 L 596 730 C 604 768 644 760 646 726 "
                 "L 648 668 L 668 728 C 684 758 718 740 708 708 L 696 640 C 730 630 748 600 734 570 C 700 540 650 520 604 540 Z",
                 "#3a2c22", 11))
    frasco = _frasco(512, 830, 1.45, u + "f")
    suelta = transforma("translate", [0, 0.25, 1.5, dur], ["190 -250", "150 -200", "0 0", "0 0"], dur)
    alarma = brillo(u + "a", 512, 830, 520, 560, "#ff3a2a", 0.55)
    alarma = f'<g opacity="0">{anima("opacity", [0, 1.55, 1.9, 2.3, 2.7], [0, 0, 1, 0.35, 1], dur)}{alarma}</g>'
    obj = (misil + hueco + calavera + alarma + f"<g>{suelta}{frasco}</g>" + f"<g>{entra}{mano}</g>")
    acerca = (f'<g transform="translate(512 800)"><g>{transforma("scale", [0, 0.5, dur], [1.16, 1.04, 0.97], dur, "0.16 1 0.3 1")}'
              f'<g transform="translate(-512 -800)">{plano}{obj}</g></g></g>')
    return Plano(u, dur, capas(f_), actores=[(acerca, None)], atmosfera=polvo(17, 20, "#cfe0ff", 250, 1300, 0.5),
                 vineta=0.7, foco=(512, 800), t_foto=2.2)


def S018():
    """Huida: Deacon tira de Sarah mientras la base arde."""
    u, dur = "S018", DUR["S018"]
    f_ = _lienzo(u, "#141024", "#4a1c2a", "#c0482a", "#f0902a") + brillo(u, 512, 800, 640, 460, "#ffb040", 0.85)
    m = (_p("M -160 600 H 1190 L 1120 960 H -90 Z", "#3a3038", 10)
         + "".join(_p(f"M {x} 610 L {x + 20} 960", borde=24, color="#28202a") for x in range(-40, 1100, 190))
         + llama(240, 620, 1.9, 1) + llama(760, 620, 2.3, 2) + llama(520, 640, 1.3, 0)
         + humo(u, 240, 420, "#1c141c", 6, 520, 2.6, 1.8) + humo(u + "b", 780, 380, "#1c141c", 6, 520, 3, 2)
         + _r(-160, 958, W + 320, 800, "#2c2228", 8))
    for x in (60, 960):
        m += (_r(x - 24, 500, 48, 40, "#ff3a2a", 8, 14) + brillo(f"{u}{x}", x, 520, 220, 220, "#ff3a2a", 0.85, parpadeo=0.9))
    dp = POSES["correr"].con(torso=18, brazo_a=((34, -20), (44, -10)), brazo_b=((14, 44), (6, 112)), mano_a="puno",
                             mano_b="puno", pierna_a=((6, -10), (5, -76)), pierna_b=((6, 46), (4, -10)))
    d = Actor(DEACON, dp, Vista(giro=26), "furia", (0.4, 0), borde="#ffb040", luz=-1, parpadeos=(),
              claves=[(0.05, {}), (0.45, {"pose": dp.con(pierna_a=dp.pierna_b, pierna_b=dp.pierna_a, torso=22)}),
                      (0.9, {"pose": dp}), (1.35, {"pose": dp.con(pierna_a=dp.pierna_b, pierna_b=dp.pierna_a)}),
                      (1.9, {"pose": dp.con(cabeza_giro=-48), "mirada": (-0.7, 0), "expresion": "determinacion"}),
                      (2.4, {"pose": dp.con(pierna_a=dp.pierna_b, pierna_b=dp.pierna_a, cabeza_giro=-44)})])
    sp = POSES["correr"].con(torso=18, brazo_b=((74, 40), (84, 30)), mano_b="abierta", brazo_a=((14, -40), (14, 30)),
                             pierna_a=((4, 46), (3, -10)), pierna_b=((4, -20), (3, -86)))
    s_ = Actor(SARAH_BATA, sp, Vista(giro=24), "miedo", (0.6, 0), borde="#ffb040", luz=-1, parpadeos=(),
               claves=[(0.05, {}), (0.45, {"pose": sp.con(pierna_a=sp.pierna_b, pierna_b=sp.pierna_a)}),
                       (0.9, {"pose": sp}), (1.35, {"pose": sp.con(pierna_a=sp.pierna_b, pierna_b=sp.pierna_a)}),
                       (1.9, {"expresion": "determinacion"}), (2.4, {"pose": sp})])
    ed, es = Encuadre(690, 1330, 1.04), Encuadre(300, 1315, .98)
    hd = ed.punto(d.esqueleto().marca("mano_a"))
    hs = es.punto(s_.esqueleto().marca("mano_b"))
    medio = ((hd[0] + hs[0]) / 2, (hd[1] + hs[1]) / 2)
    lazo = (_p(f"M {f(hs[0])} {f(hs[1])} L {f(medio[0])} {f(medio[1])}", borde=34)
            + _p(f"M {f(hs[0])} {f(hs[1])} L {f(medio[0])} {f(medio[1])}", borde=20, color="#eef1ee")
            + _p(f"M {f(hd[0])} {f(hd[1])} L {f(medio[0])} {f(medio[1])}", borde=38)
            + _p(f"M {f(hd[0])} {f(hd[1])} L {f(medio[0])} {f(medio[1])}", borde=24, color="#5578a8")
            + _c(medio[0], medio[1], 25, "#dca57e", 7))
    bote = ciclo("translate", ["0 0", "0 -18", "0 0"], 0.45)
    pareja = (sombra(320, 1320, 140) + sombra(690, 1335, 160) + f"<g>{bote}{cuerpo(u + 's', dur, s_, es)}{lazo}"
              f"{cuerpo(u + 'd', dur, d, ed)}</g>")
    entra = transforma("translate", [0, 0.7, dur], ["-150 -26", "-20 0", "60 20"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, capas(f_, m), actores=[(pareja, None)], mover=entra, delante=destello(0.3, dur, "#ffd070", 0.75),
                 atmosfera=brasas(18, 44), vineta=0.64, foco=(512, 800), t_foto=1.6)


def S019():
    """Final: los dos en la moto hacia el atardecer."""
    u, dur = "S019", DUR["S019"]
    f_ = _lienzo(u, "#2c2a5a", "#8a3a68", "#f0703a", "#ffc050") + brillo(u, 520, 920, 700, 560, "#ffd060", 0.9)
    f_ += _c(520, 880, 270, "#ffe08a") + _c(520, 880, 205, "#fff0b0", op=.7)
    for y, x, op in ((330, 180, .4), (520, 830, .5), (640, 240, .45)):
        f_ += (f'<g opacity="{op}">{ciclo("translate", ["0 0", "-44 0", "0 0"], 7, x % 3)}' + _e(x, y, 240, 24, "#ffb080")
               + _e(x + 90, y + 26, 170, 18, "#ffb080") + "</g>")
    m = _bosque_corre(u, 990, 9.0, 4.0, ("#8a3a56", "#3a2040"))
    m += _r(-160, 1090, W + 320, 700, "#241a30", 9) + _p("M -160 1190 H 1200", borde=8, color="#e0803a", op=.7)
    m += ('<path d="M -200 1330 H 1300" fill="none" stroke="#ffc050" stroke-width="16" stroke-dasharray="120 100">'
          + anima_bucle("stroke-dashoffset", "0;220", 0.24) + "</path>")
    s = 1.12
    ox, oy = 480, 935
    dp = POSES["sentado"].con(torso=14, brazo_a=((2, 50), (0, 82)), brazo_b=((2, 50), (0, 82)), mano_a="puno",
                              mano_b="puno")
    d = Actor(DEACON, dp, Vista(giro=78), "neutral", (0.5, 0), borde="#ffd060", luz=1, parpadeos=(1.4,), respira=False,
              claves=[(1.2, {}), (1.9, {"pose": dp.con(cabeza_giro=-52, cabeza_baja=4), "expresion": SONRISA,
                                        "mirada": (-0.6, 0)}), (2.8, {}), (3.5, {"pose": dp.con(cabeza_giro=-10)})])
    sp = POSES["sentado"].con(torso=16, brazo_a=((10, 50), (-20, 92)), brazo_b=((10, 50), (-20, 92)), mano_a="abierta",
                              mano_b="abierta")
    s_ = Actor(SARAH_BATA, sp.con(cabeza_giro=-10), Vista(giro=78), SONRISA, (0.4, 0), borde="#ffd060", luz=1,
               parpadeos=(0.7,), respira=False,
               claves=[(0.4, {}), (1.2, {"pose": sp.con(cabeza_giro=-56, cabeza_ladeo=-8), "mirada": (-0.3, 0)}),
                       (2.6, {}), (3.4, {"pose": sp.con(cabeza_giro=-4, cabeza_ladeo=6, cabeza_baja=8)})])
    atras = por_pelvis(u + "s", dur, s_, ox - 150 * s, oy - 34 * s, s * .94)
    piloto = por_pelvis(u + "d", dur, d, ox, oy, s)
    conjunto = sombra(ox + 90, oy + 278 * s, 330, .55) + _g(ox, oy, moto_lado(0.4), s) + atras + piloto
    rueda = (f'<g>{transforma("translate", [0, 0.6, dur], ["-260 0", "-30 0", "34 0"], dur, "0.16 1 0.3 1")}'
             f'<g>{ciclo("translate", ["0 0", "0 6", "0 0"], 0.3)}{conjunto}</g></g>')
    estela = polvo(19, 30, "#ffd090", 1050, 1300, 0.8)
    return Plano(u, dur, capas(f_, m), actores=[(rueda, None)], atmosfera=estela + polvo(29, 18, "#fff0c0", 250, 900, 0.7),
                 rotulos=[rotulo("¿Y TÚ?", 296, 94, t=2.0)], vineta=0.58, foco=(512, 880), t_foto=3.0)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ============================================================= hojas reparto

def hoja_personaje(nombre):
    p = REPARTO[nombre]
    pose, expr, giro = {
        "deacon": (POSES["decidido"], "determinacion", 16),
        "sarah": (POSES["de_pie"].con(brazo_b=((20, 20), (-20, 70))), SONRISA, -14),
        "boozer": (POSES["de_pie"].con(brazo_a=((20, 0), (10, 6)), brazo_b=((20, 0), (10, 6))), "neutral", -12),
        "coronel": (POSES["brazos_cruzados"], DURO, 12),
        "freaker": (POSES["de_pie"].con(cabeza_ladeo=16, torso=10, brazo_a=((22, 40), (20, 70)),
                                        brazo_b=((20, 30), (30, 60)), mano_a="abierta", mano_b="abierta"), RUGIDO, 10),
    }[nombre]
    a = Actor(p, pose, Vista(giro=giro), expr, parpadeos=(), respira=False)
    s = {"sarah": 1.3, "boozer": 1.34}.get(nombre, 1.4)
    fondo = _r(-160, -200, W + 320, H + 400, "#e9ebe4") + sombra(512, 1300, 210, .18)
    return Plano(nombre, 2.0, capas(fondo), actores=[(a, Encuadre(512, 1300, s))], camara=0, vineta=0.0)


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in REPARTO]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] if argv else list(PLANOS)
    hojas = [a for a in argv if a in REPARTO] if argv else list(REPARTO)
    SALIDA.mkdir(parents=True, exist_ok=True)
    with render.Navegador() as nav, tempfile.TemporaryDirectory() as tmp:
        for n in hojas:
            svg = Path(tmp) / f"{n}.svg"
            svg.write_text(hoja_personaje(n).svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{n}.png", 0.01)
            print(n, "ok", flush=True)
        for sid in planos:
            plano = PLANOS[sid]()
            svg = SALIDA / f"{sid}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{sid}.png", plano.foto())
            print(sid, "ok", flush=True)
    hechos = [SALIDA / f"{s}.png" for s in PLANOS if (SALIDA / f"{s}.png").exists()]
    if hechos:
        render.hoja_de_contacto(hechos, SALIDA / "hoja.png", columnas=5, ancho=420)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
