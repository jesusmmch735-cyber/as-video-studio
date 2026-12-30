"""
«Spider-Man: Miles Morales»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/miles.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/miles.py S003 phin hoja  # algo suelto

Salida: data/ilustraciones/spider_man_miles_morales_la_historia_de_miles/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Harlem en Navidad: noche cálida con luces de colores y acentos violeta del reactor.
Peter es el mismo del vídeo de «Spider-Man».
"""
import copy
import json
import math
import random
import re
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, suave, escribir,  # noqa: E402
                     transforma, anima, ciclo, union, LLEGA, SUAVE, ARRANCA)
from v2.camara import Encuadre  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "spider_man_miles_morales_la_historia_de_miles"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-05" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, X1 = esc.X0, esc.X1

ROJO = "#d42a36"
AZUL = "#2547a8"
ROJO_M = "#ee2f3c"
NEGRO = "#1d1b2e"
VIOLETA = "#a45bff"
LILA = "#d9b3ff"
ORO = "#f0c23b"
AMARILLO = "#ffe44a"
NIEVE = "#e8eefc"


# ================================================================ reparto

PIEL_MILES = "#a96f4a"
PELO_MILES = ("rizo_corto", "#1f1512")
MILES = Personaje("miles", piel=PIEL_MILES, pelo=PELO_MILES, ojos="#3f2414", superior="sudadera",
                  color="#d3323c", interior="#f4ead8", pantalon="#2c3350", zapatos="#e9e9ee",
                  mandibula="fina", corpulencia=0.92, accesorios=("mochila",))
# Miles con el traje puesto: con y sin máscara
MILES_TRAJE = Personaje("miles_traje", piel=PIEL_MILES, pelo=PELO_MILES, ojos="#3f2414",
                        superior="miles_traje", color=NEGRO, pantalon=NEGRO, zapatos=ROJO_M,
                        mandibula="fina", corpulencia=0.92)
SPIDEY_MILES = MILES_TRAJE.con(nombre="spider_miles", piel=NEGRO, pelo=("calvo", NEGRO), accesorios=("mascara",))

PETER = Personaje("peter", piel="#f0c4a2", pelo=("revuelto", "#6b4128"), ojos="#5a3a24",
                  superior="sudadera", color="#4a6ea8", interior="#e8e4da", pantalon="#33415c",
                  zapatos="#8d2f36", mandibula="fina", corpulencia=0.94)
SPIDEY = Personaje("spidey", piel=ROJO, pelo=("calvo", ROJO), superior="spider", color=ROJO,
                   pantalon=AZUL, zapatos=ROJO, mandibula="fina", corpulencia=0.96, accesorios=("mascara",))
PETER_TRAJE = SPIDEY.con(nombre="peter_traje", piel=PETER.piel, pelo=PETER.pelo, ojos=PETER.ojos,
                         accesorios=())

PHIN = Personaje("phin", piel="#d39a72", pelo=("rizos_largos", "#241611"), ojos="#4a2c18", superior="cuero",
                 color="#3c7a70", interior="#f0d9a8", pantalon="#33304a", zapatos="#2a1d28",
                 mandibula="fina", corpulencia=0.86, accesorios=("pestanas", "goggles"))
PHIN_TRAJE = PHIN.con(nombre="phin_traje", superior="tinker", color="#6b2fa8", pantalon="#3a2060",
                      zapatos="#241240", accesorios=("pestanas",))
PHIN_LIDER = PHIN_TRAJE.con(nombre="phin_lider", accesorios=("visor",))
BANDA = PHIN_LIDER.con(nombre="banda", piel="#8a5a44", pelo=("rapado", "#160f0c"), corpulencia=1.06,
                       color="#4a2580", accesorios=("visor",))
ROXXON = Personaje("roxxon", piel="#efc09c", pelo=("engominado", "#8a7a68"), ojos="#3a5a70",
                   superior="traje", color="#232c48", interior="#f2f3f6", corbata="#d8a420",
                   pantalon="#1b2238", zapatos="#120d10", mandibula="cuadrada", corpulencia=1.14,
                   accesorios=("arrugas",))
GUARDIA = Personaje("guardia", piel="#c98d68", pelo=("rapado", "#2a1c14"), superior="militar",
                    color="#454c5c", interior="#2c3140", pantalon="#2c3140", zapatos="#14121a",
                    mandibula="cuadrada", corpulencia=1.12)
RIO = Personaje("madre", piel="#b47a52", pelo=("rizos_largos", "#3a2016"), ojos="#4a2a16", superior="abrigo",
                color="#c8862e", interior="#7a2a44", pantalon="#3a3450", zapatos="#3a2230",
                mandibula="redonda", corpulencia=0.94, accesorios=("pestanas", "bufanda"))
HERMANO = Personaje("rick", piel=PHIN.piel, pelo=("rizos", "#241611"), ojos="#4a2c18", superior="camisa",
                    color="#5a6ea8", interior="#f0e4d0", mandibula="redonda", corpulencia=0.98)
NINO = MILES.con(nombre="nino", color="#e0564a", accesorios=(), corpulencia=0.9)
NINA = PHIN.con(nombre="nina", superior="camiseta", color="#f0b83c", accesorios=("pestanas", "goggles"))

SONRISA = replace(cara.EXPRESIONES["feliz"], boca_abajo=18, boca_ancho=34)
TIERNA = replace(cara.EXPRESIONES["feliz"], parpado=0.3, boca_abajo=8, boca_arriba=0, boca_ancho=26,
                 dientes=0, comisura_a=-8, comisura_b=-8, ceja_int=-14, ceja_ext=2)
FALSA = replace(cara.EXPRESIONES["feliz"], parpado=0.42, ceja_int=6, ceja_ext=-10, boca_ancho=46,
                comisura_b=-20, comisura_a=-8, boca_abajo=22, dientes=1, apretados=1, parpado_inf=0.1)
LLORA = replace(cara.EXPRESIONES["tristeza"], parpado=0.4, apretados=1, dientes=0.6, boca_abajo=8,
                boca_ancho=30, ceno=0.5)
CERRADOS = replace(cara.EXPRESIONES["neutral"], parpado=1.0, comisura_a=-4, comisura_b=-4, boca_ancho=22,
                   ceja_int=-8)
PENA_CERRADA = replace(LLORA, parpado=1.0, lagrima=1)


# ---------------------------------------------------------------- rasgos que la librería no trae

cara._PELOS.update({"revuelto": (17, -62, 8), "rizo_corto": (10, -68, -6), "rizos_largos": (20, -58, 10)})

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_cabeza_base = cara.cabeza
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna


def _circulos(bolas):
    """Varios círculos como curvas C, que SMIL sí sabe interpolar."""
    d = ""
    for x, y, rad in bolas:
        k = rad * 0.55
        d += (f"M {f(x + rad)} {f(y)} C {f(x + rad)} {f(y + k)} {f(x + k)} {f(y + rad)} {f(x)} {f(y + rad)} "
              f"C {f(x - k)} {f(y + rad)} {f(x - rad)} {f(y + k)} {f(x - rad)} {f(y)} "
              f"C {f(x - rad)} {f(y - k)} {f(x - k)} {f(y - rad)} {f(x)} {f(y - rad)} "
              f"C {f(x + k)} {f(y - rad)} {f(x + rad)} {f(y - k)} {f(x + rad)} {f(y)} Z ")
    return d


def pelo_delante(p, psi, o):
    base = _pelo_delante_base(p, psi, o)
    estilo, color = p.pelo
    s = math.sin(psi)
    ver = 1 if math.cos(psi) > -0.2 else 0

    def rizos(bolas):
        """Todos los rizos en un solo trazado: un nodo animado en vez de veinte."""
        brillos = "".join(f"M {f(x + 30 * s - rad * .5)} {f(y - rad * .1)} q {f(rad * .45)} {f(-rad * .65)} "
                          f"{f(rad * .9)} {f(-rad * .15)} " for x, y, rad in bolas)
        return G(N("path", d=_circulos([(x + 30 * s, y, rad) for x, y, rad in bolas]), fill=color, stroke=TINTA,
                   stroke_width=o * 0.55),
                 N("path", d=brillos, fill="none", stroke=claro(color, 0.3), stroke_width=o * 0.6,
                   stroke_linecap="round"))

    if estilo == "revuelto":
        def forma_(pts, t):
            return N("path", d=suave([(x + 34 * s * k, y) for x, y, k in pts], tension=t), fill=color,
                     stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round", opacity=ver)
        copete = forma_([(-88, -80, .3), (-96, -122, .2), (-58, -112, .3), (-52, -148, .4), (-14, -122, .5),
                         (14, -156, .5), (32, -122, .6), (78, -140, .4), (70, -110, .5), (108, -100, .3),
                         (84, -70, .4), (50, -84, .7), (30, -48, 1), (16, -78, .9), (-12, -46, 1),
                         (-24, -78, .9), (-60, -56, .8), (-58, -86, .6)], 0.3)
        return G(base, copete)
    if estilo == "rizo_corto":
        arriba = [(-74, -88, 19), (-50, -110, 22), (-20, -122, 23), (14, -124, 23), (46, -114, 22),
                  (72, -92, 19), (-52, -84, 16), (-22, -92, 18), (12, -94, 18), (44, -86, 16)]
        return G(base, rizos(arriba))
    if estilo == "rizos_largos":
        lados = [(l * x - 30 * s, y, rad) for l in (-1, 1)
                 for x, y, rad in ((100, -30, 25), (108, 12, 24), (104, 52, 23))]
        arriba = [(-82, -74, 28), (-56, -108, 31), (-18, -124, 31), (24, -124, 31), (62, -108, 31),
                  (86, -74, 28), (-44, -84, 22), (-6, -92, 22), (34, -86, 22)]
        return G(base, rizos(lados + arriba))
    return base


def pelo_detras(p, psi):
    estilo, color = p.pelo
    s = math.sin(psi)
    if "mascara" in p.accesorios:
        return G()
    if estilo == "rizos_largos":
        c = oscuro(color, 0.12)
        bolas = [(-104, -50, 44), (-126, 4, 46), (-122, 62, 44), (-96, 108, 40), (104, -50, 44), (126, 4, 46),
                 (122, 62, 44), (96, 108, 40), (-60, -100, 44), (60, -100, 44), (0, -116, 46), (0, 20, 100)]
        d = _circulos([(x - 34 * s, y, rad) for x, y, rad in bolas])
        return G(N("path", d=d, fill=c, stroke=TINTA, stroke_width=11), N("path", d=d, fill=c))
    return _pelo_detras_base(p, psi)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s = math.sin(psi)
    ver = 1 if math.cos(psi) > -0.1 else 0
    extra = []
    if "arrugas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 30 * k
            extra.append(N("path", d=f"M {f(xo)} -10 l {f(lado * 13 * k)} -6 M {f(x - 18 * k)} 24 "
                                     f"q {f(18 * k)} 8 {f(36 * k)} 0", fill="none", stroke=oscuro(p.piel, 0.36),
                           stroke_width=o * 0.55, stroke_linecap="round", opacity=vis * 0.8))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 25 * k
            extra.append(N("path", d=f"M {f(xo - lado * 3)} -16 l {f(lado * 11)} -7", fill="none", stroke=TINTA,
                           stroke_width=o * 0.8, stroke_linecap="round", opacity=vis))
    if "goggles" in ac:                   # gafas de inventora, subidas a la frente
        extra.append(N("path", d=f"M {f(-96 + 20 * s)} -62 Q {f(50 * s)} -100 {f(96 + 20 * s)} -62", fill="none",
                       stroke="#3a2a1c", stroke_width=o * 2.6, stroke_linecap="round", opacity=ver))
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.4, psi, 92)
            extra.append(N("ellipse", cx=x, cy=-82, rx=30 * k, ry=24, fill="#d9932c", stroke=TINTA,
                           stroke_width=o, opacity=vis))
            extra.append(N("ellipse", cx=x, cy=-82, rx=19 * k, ry=15, fill="#9ff0ff", stroke=TINTA,
                           stroke_width=o * 0.6, opacity=vis))
            extra.append(N("path", d=f"M {f(x - 11 * k)} -86 q {f(6 * k)} -9 {f(15 * k)} -7", fill="none",
                           stroke="#ffffff", stroke_width=o, stroke_linecap="round", opacity=vis))
    if "visor" in ac:                     # máscara tecnológica de la banda: cubre ojos y frente
        x = 62 * s
        d = (f"M {f(x - 96)} -38 Q {f(x)} -76 {f(x + 96)} -38 L {f(x + 84)} 22 Q {f(x + 40)} 38 {f(x + 14)} 22 "
             f"Q {f(x)} 6 {f(x - 14)} 22 Q {f(x - 40)} 38 {f(x - 84)} 22 Z")
        extra.append(N("path", d=d, fill="#5b2a96", stroke=TINTA, stroke_width=o * 1.3, stroke_linejoin="round",
                       opacity=ver))
        for lado in (-1, 1):
            extra.append(N("path", d=f"M {f(x + lado * 16)} -6 L {f(x + lado * 72)} -28 L {f(x + lado * 62)} 8 "
                                     f"L {f(x + lado * 26)} 14 Z", fill="#e9c8ff", stroke="#2a0f50",
                           stroke_width=o * 0.8, stroke_linejoin="round", opacity=ver))
        extra.append(N("path", d=f"M {f(x - 70)} -48 Q {f(x)} -72 {f(x + 70)} -48", fill="none", stroke="#6ff0ff",
                       stroke_width=o * 0.9, stroke_linecap="round", opacity=ver))
    return G(_accesorios_base(p, psi, o), *extra)


def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    """Con «mascara», capucha de telaraña y ojos blancos que se entornan (Peter rojo, Miles negro)."""
    if "mascara" not in p.accesorios:
        return _cabeza_base(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)
    miles = p.superior == "miles_traje"
    e = cara.expresion(expr)
    sil = suave(cara.silueta(psi, "redonda"))
    cx, cy = 80 * math.sin(psi), 4 + baja * 0.9
    cid = f"{uid}m"
    red = ""
    rayos = [(math.cos(a), math.sin(a)) for a in (i * math.pi / 8 for i in range(16))]
    for dx, dy in rayos:
        red += f"M {f(cx)} {f(cy)} L {f(cx + 230 * dx)} {f(cy + 230 * dy)} "
    for rad in (30, 64, 102, 146):
        for (ax, ay), (bx, by) in zip(rayos, rayos[1:] + rayos[:1]):
            mx, my = (ax + bx) / 2, (ay + by) / 2
            red += (f"M {f(cx + rad * ax)} {f(cy + rad * ay)} Q {f(cx + rad * .82 * mx)} {f(cy + rad * .82 * my)} "
                    f"{f(cx + rad * bx)} {f(cy + rad * by)} ")
    ojos = []
    cierre = max(0, min(1, e.parpado))
    for lado in (-1, 1):
        x, k, vis = cara._proy(lado * 0.5, psi, 84)
        xi, xo = x - lado * 30 * k, x + lado * 40 * k
        yi = 18 + baja * 0.9
        yo = -44 + cierre * 46 + baja * 0.9
        ym = -30 + cierre * 62 + max(0, e.parpado_ang) * 14 + baja * 0.9
        d = (f"M {f(xi)} {f(yi)} C {f(x - lado * 18 * k)} {f(ym)} {f(x + lado * 14 * k)} {f(yo)} {f(xo)} {f(yo)} "
             f"C {f(xo + lado * 6 * k)} {f(yi + 14)} {f(x + lado * 8 * k)} {f(yi + 30)} {f(xi)} {f(yi)} Z")
        ojos.append(N("path", d=d, fill="#fbfdff", stroke=ROJO_M if miles else "#0b0a16",
                      stroke_width=o * 2.6, stroke_linejoin="round", opacity=vis))
    return G(
        N("path", d=sil, fill=p.color),
        N("clipPath", [N("path", d=sil)], id=cid),
        G(N("path", d=red, fill="none", stroke="#b3202f" if miles else "#5e0d18", stroke_width=o * 0.55),
          N("path", d=f"M {f(-luz * 58)} -130 C {f(-luz * 14)} -50 {f(-luz * 29)} 60 {f(luz * 23)} 130 "
                      f"L {f(-luz * 180)} 130 L {f(-luz * 180)} -130 Z",
            fill="#07061a" if miles else "#4a0a18", opacity=0.35),
          clip_path=f"url(#{cid})"),
        N("path", d=sil, fill="none", stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
        *ojos)


def _torso_spider(esq, uid, o, fondo, chaleco, hilo, arana_color, grosor, costados):
    """Torso de traje arácnido: fondo, pechera opcional, telaraña y la araña."""
    p = esq.p
    d = rig._silueta_torso(esq)
    cid = f"{uid}t"
    centro = [(196, -0.7), (188, 0), (196, 0.7), (150, 0.85), (96, 0.5), (40, 0.45), (20, 0),
              (40, -0.45), (96, -0.5), (150, -0.85)]
    pts = [rig._punto_torso(esq, h, lat, 1.02)[0] for h, lat in centro]
    capas = [N("path", d=suave(pts, tension=0.6), fill=chaleco, stroke=TINTA if chaleco != fondo else chaleco,
               stroke_width=o * 0.8)]
    capas.append(rig._trazo(esq, [(194, 0), (20, 0)], hilo, o * 0.55))
    for h in (170, 118, 74, 40):
        capas.append(rig._trazo(esq, [(h, -0.6), (h - 14, -0.3), (h, 0), (h - 14, 0.3), (h, 0.6)], hilo, o * 0.55))
    for s in costados:
        capas.append(rig._trazo(esq, [(176, s * 1.25), (100, s * 1.05), (10, s * 1.2)], ROJO_M, 10))
    for s in (-1, 1):
        for pata in ([(122, 0), (158, s * .42), (188, s * .55)], [(116, 0), (130, s * .7), (158, s * .98)],
                     [(102, 0), (92, s * .72), (60, s * .9)], [(96, 0), (70, s * .42), (30, s * .52)]):
            capas.append(rig._trazo(esq, pata, arana_color, o * grosor))
    capas.append(rig._forma(esq, [(150, 0), (132, .18), (112, .1), (90, .24), (62, 0), (90, -.24),
                                  (112, -.1), (132, -.18)], arana_color, o * 0.6))
    return G(N("path", d=d, fill=p.pantalon, stroke=TINTA, stroke_width=2 * o, stroke_linejoin="round"),
             N("path", d=d, fill=fondo),
             N("clipPath", [N("path", d=d)], id=cid),
             G(*capas, clip_path=f"url(#{cid})"))


def _torso(esq, uid, o, luz):
    p, ac = esq.p, esq.p.accesorios
    if p.superior == "miles_traje":
        return _torso_spider(esq, uid, o, NEGRO, NEGRO, "#8c1a2a", ROJO_M, 2.6, (-1, 1))
    if p.superior == "spider":
        t = _torso_spider(esq, uid, o, AZUL, ROJO, "#5e0d18", "#ffffff", 2.1, ())
        return G(t, rig._trazo(esq, [(22, -1.4), (16, 0), (22, 1.4)], ROJO, 18))
    if p.superior == "tinker":
        d = rig._silueta_torso(esq)
        cid = f"{uid}t"
        luces = [rig._trazo(esq, [(186, s * 0.7), (140, s * 0.55), (104, s * 0.1)], "#6ff0ff", o * 1.3)
                 for s in (-1, 1)]
        luces += [rig._trazo(esq, [(76, s * 0.12), (46, s * 0.75), (-6, s * 0.9)], "#6ff0ff", o * 1.1)
                  for s in (-1, 1)]
        placas = [rig._forma(esq, [(184, s * 0.9), (164, s * 1.4), (130, s * 1.0), (158, s * 0.6)], "#9a5cd8", o)
                  for s in (-1, 1)]
        nucleo = rig._forma(esq, [(128, 0), (104, 0.24), (80, 0), (104, -0.24)], "#e9c8ff", o)
        cinto = rig._trazo(esq, [(10, -1.5), (4, 0), (10, 1.5)], "#241240", 16)
        return G(N("path", d=d, fill=p.color, stroke=TINTA, stroke_width=2 * o, stroke_linejoin="round"),
                 N("path", d=d, fill=p.color),
                 N("clipPath", [N("path", d=d)], id=cid),
                 G(cinto, *placas, *luces, nucleo, clip_path=f"url(#{cid})"))
    base = _torso_base(esq, uid, o, luz)
    capas = [base]
    anc = p.corpulencia
    visto = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0

    def forma_(pts, fill, z=50, borde=0.8, op=visto):
        q = [esq.xy(esq._torso((x * anc, y, z))) for x, y in pts]
        return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=fill,
                 stroke=TINTA, stroke_width=o * borde, stroke_linejoin="round", opacity=op)

    if "mochila" in ac:
        atras = 1 - visto
        capas = [forma_([(-98, 160), (-70, 188), (40, 176), (-40, 20), (-94, 28)], "#3d5a9a", -30, 1.2, visto),
                 base,
                 forma_([(-62, 170), (62, 170), (74, 20), (-74, 20)], "#3d5a9a", -60, 1.2, atras),
                 forma_([(-42, 90), (42, 90), (46, 34), (-46, 34)], "#2f4478", -66, 0.8, atras)]
        for s in (-1, 1):
            capas.append(rig._trazo(esq, [(194, s * 0.62), (140, s * 0.88), (70, s * 1.0)], TINTA, 24))
            capas.append(rig._trazo(esq, [(194, s * 0.62), (140, s * 0.88), (70, s * 1.0)], "#3d5a9a", 16))
    if "bufanda" in ac:
        capas.append(rig._trazo(esq, [(196, -1.2), (172, 0), (196, 1.2)], TINTA, 36))
        capas.append(rig._trazo(esq, [(196, -1.2), (172, 0), (196, 1.2)], "#a8324a", 27))
        capas.append(forma_([(10, 176), (42, 176), (38, 70), (8, 76)], "#a8324a", 56))
    return G(*capas)


def _pierna(esq, n, o, luz):
    base = _pierna_base(esq, n, o, luz)
    sup = esq.p.superior
    if sup not in ("spider", "miles_traje", "tinker"):
        return base
    c, rod, t = (esq.proy(q) for q in esq.piernas3[n])
    anc = 0.55 + 0.45 * esq.p.corpulencia
    if sup == "spider":
        medio = ((rod[0] + t[0]) / 2, (rod[1] + t[1]) / 2)
        bota = union([(medio, 25 * anc * rod[2], (t[0], t[1]), 20 * anc * t[2])], esq.p.zapatos, o * 0.8)
        return G(base.hijos[0], bota, base.hijos[1])
    color = ROJO_M if sup == "miles_traje" else "#6ff0ff"
    raya = N("path", d=f"M {f(c[0])} {f(c[1] + 30)} L {f(rod[0])} {f(rod[1])} L {f(t[0])} {f(t[1] - 12)}",
             fill="none", stroke=color, stroke_width=8, stroke_linecap="round", stroke_linejoin="round")
    return G(base.hijos[0], raya, base.hijos[1])


def _brazo(esq, n, o, luz):
    sup = esq.p.superior
    if sup not in ("miles_traje", "tinker"):
        return _brazo_base(esq, n, o, luz)
    guante = esq.p
    e2 = copy.copy(esq)
    # guantes: la mano toma el color del traje aunque la cara vaya descubierta
    e2.p = guante.con(piel="#2b2844" if sup == "miles_traje" else "#3b1f68")
    base = _brazo_base(e2, n, o, luz)
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    color = ROJO_M if sup == "miles_traje" else "#6ff0ff"
    raya = N("path", d=f"M {f(h[0])} {f(h[1])} L {f(c[0])} {f(c[1])} L {f(m[0])} {f(m[1])}", fill="none",
             stroke=color, stroke_width=7, stroke_linecap="round", stroke_linejoin="round")
    return G(*base.hijos[:-1], raya, base.hijos[-1])


cara._accesorios = _accesorios
cara.pelo_delante = pelo_delante
cara.pelo_detras = pelo_detras
cara.cabeza = cabeza
rig._torso = _torso
rig._pierna = _pierna
rig._brazo = _brazo

# menos muestras por gesto: con este reparto (rizos, trajes) el SVG no pasa de ~400 KB
_fotogramas_base = Actor.fotogramas_clave
Actor.fotogramas_clave = lambda self, pasos=3: _fotogramas_base(self, pasos)


def aligerar(svg):
    """Un decimal basta en las coordenadas; los tiempos y las escalas (< 10) no se tocan."""
    return re.sub(r"(\d{2,}\.\d)\d+", r"\1", svg)


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def escala_en(x, y, contenido, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{transforma("scale", tiempos, valores, dur, curvas)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{contenido}</g></g></g>')


def mueve(contenido, tiempos, valores, dur, curvas=LLEGA):
    return g(contenido, transforma("translate", tiempos, valores, dur, curvas))


def vaiven(contenido, dx=5, dy=7, periodo=2.0, fase=0.0):
    return g(contenido, ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0"], periodo, fase))


def opaco(contenido, tiempos, valores, dur, curvas=SUAVE):
    return f'<g opacity="{valores[0]}">{anima("opacity", tiempos, valores, dur, curvas)}{contenido}</g>'


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.75, dur=0.4):
    return (f'<rect x="-100" y="-100" width="{W + 200}" height="{H + 200}" fill="{color}" opacity="0">'
            f'<animate attributeName="opacity" begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" '
            f'values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, ancho=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    a = f' textLength="{ancho}" lengthAdjust="spacingAndGlyphs"' if ancho else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" '
            f'font-size="{tam}" fill="{color}"{b}{a}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def forma(d, fill, borde=8, op=1, extra=""):
    return p_(d, fill, borde, TINTA, op, extra)


def cartel(x, y, w, h, t, tam, fondo="#2b2f45", color="#f4f2ea", borde=9):
    return r(x - w / 2, y - h / 2, w, h, fondo, borde, 10) + texto(x, y + tam * 0.36, t, tam, color)


def capas(fondo, medio="", frente=""):
    return esc.Capas(fondo, medio, frente)


def esqueleto(actor, i=-1):
    return actor.esqueleto(actor.estados()[i][1])


def poner(actor, x, y, s, ref="cabeza"):
    """Encuadre que deja la marca `ref` del actor (pose final) en (x, y)."""
    mx, my = actor.esqueleto().marca(ref)
    return Encuadre(x - mx * s, y - my * s, s)


def punto(actor, enc, marca, i=-1):
    return enc.punto(esqueleto(actor, i).marca(marca))


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1, respira=False):
    """Personaje sin gesto (figurantes, fotos y retratos), con los pies en (x, y)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    return en(x, y, escribir([rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)]), s)


def actor_svg(uid, i, actor, enc, dur):
    """El actor ya escrito, para poder fundirlo o desplazarlo entero."""
    return Plano(uid, dur)._actor(i, actor, enc)


# ================================================================ efectos

def nieve(semilla, n=90, grande=9, op=0.95, vel=190, deriva=-0.18):
    """Copos en dos capas que caen sin costura: cada copo se repite un periodo arriba."""
    rnd = random.Random(semilla)
    periodo = H + 200
    out = ""
    for tam, parte, v in ((grande, 0.3, vel * 1.4), (grande * 0.5, 0.7, vel)):
        d = ""
        for _ in range(int(n * parte)):
            x, y = rnd.uniform(-60, W + 320), rnd.uniform(0, periodo)
            for yy, xx in ((y - 100, x), (y - 100 - periodo, x - deriva * periodo)):
                d += f"M {f(xx)} {f(yy)} h 0.1 "
        out += (f'<g><path d="{d}" fill="none" stroke="#ffffff" stroke-width="{f(tam)}" stroke-linecap="round" '
                f'opacity="{op}"/><animateTransform attributeName="transform" type="translate" '
                f'dur="{f(periodo / v)}s" repeatCount="indefinite" values="0 0;{f(deriva * periodo)} {periodo}"/></g>')
    return out


def chispas(uid, x, y, rad, semilla, color=AMARILLO, n=5, op_halo=0.7):
    """Bioelectricidad: rayos en zigzag que saltan alrededor de (x, y) y un halo que late."""
    rnd = random.Random(semilla)
    out = atm.brillo(uid + f"ch{semilla}", x, y, rad * 1.5, rad * 1.5, color, op_halo)
    for k in range(n):
        ds = []
        for _ in range(4):
            a = 2 * math.pi * (k + rnd.random()) / n
            d = f"M {f(x + rad * .2 * math.cos(a))} {f(y + rad * .2 * math.sin(a))} "
            for t in (0.5, 0.75, 1.0):
                aa = a + rnd.uniform(-0.5, 0.5)
                l = rad * t * rnd.uniform(0.8, 1.35)
                d += f"L {f(x + l * math.cos(aa))} {f(y + l * math.sin(aa))} "
            ds.append(d)
        anim = (f'<animate attributeName="d" dur="{f(0.32 + 0.04 * k)}s" repeatCount="indefinite" '
                f'calcMode="discrete" values="{";".join(ds)}"/>')
        out += (p_(ds[0], borde=13, color="#f0a516", extra=anim) + p_(ds[0], borde=6, color=color, extra=anim)
                + p_(ds[0], borde=2, color="#ffffff", extra=anim))
    return out


def chispas_mano(uid, actor, enc, marca, semilla, dur, tiempos=None, rad=80):
    """Chispas pegadas al puño; si hay gesto, viajan de la posición inicial a la final."""
    x, y = punto(actor, enc, marca)
    c = chispas(uid, x, y, rad, semilla)
    if tiempos:
        x0, y0 = punto(actor, enc, marca, 0)
        c = mueve(c, [0] + list(tiempos), [f"{f(x0 - x)} {f(y0 - y)}"] * 2 + ["0 0"], dur, SUAVE)
    return c


def reactor(uid, x, y, rad, pulso=1.2, rayos=True):
    """Núcleo violeta que late dentro de sus anillos giratorios."""
    out = atm.brillo(uid + "r0", x, y, rad * 3.4, rad * 3.4, VIOLETA, 0.75)
    if rayos:
        for k in range(7):
            a = k * 2 * math.pi / 7 + 0.3
            ds = []
            rnd = random.Random(k + int(x))
            for _ in range(3):
                d = f"M {f(x + rad * .8 * math.cos(a))} {f(y + rad * .8 * math.sin(a))} "
                for t in (1.2, 1.45, 1.7):
                    aa = a + rnd.uniform(-0.22, 0.22)
                    d += f"L {f(x + rad * t * math.cos(aa))} {f(y + rad * t * math.sin(aa))} "
                ds.append(d)
            out += p_(ds[0], borde=6, color=LILA, extra=f'<animate attributeName="d" dur="0.45s" '
                      f'repeatCount="indefinite" calcMode="discrete" values="{";".join(ds)}"/>')
    for k, (rr, ancho, col, dash, sentido) in enumerate(((1.95, 30, "#4a4870", "150 60", 1),
                                                          (1.55, 18, "#7b78a8", "60 34", -1))):
        out += (f'<g transform="translate({f(x)} {f(y)})"><g>'
                f'{ciclo("rotate", [str(0), str(180 * sentido), str(360 * sentido)], 7 + 2 * k, curvas="0 0 1 1")}'
                f'<circle r="{f(rad * rr)}" fill="none" stroke="{TINTA}" stroke-width="{ancho + 12}"/>'
                f'<circle r="{f(rad * rr)}" fill="none" stroke="{col}" stroke-width="{ancho}" '
                f'stroke-dasharray="{dash}"/></g></g>')
    nucleo = (circ(0, 0, rad, "#7a32d8", 10) + circ(0, 0, rad * 0.74, VIOLETA) + circ(0, 0, rad * 0.48, LILA)
              + circ(0, 0, rad * 0.22, "#ffffff"))
    out += (f'<g transform="translate({f(x)} {f(y)})"><g>'
            f'{ciclo("scale", ["1", "1.14", "1"], pulso)}{nucleo}</g></g>')
    return out


def luces(x0, y0, x1, y1, semilla, comba=60, n=11):
    """Guirnalda de Navidad con bombillas de colores que parpadean."""
    rnd = random.Random(semilla)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + comba * 2
    out = p_(f"M {f(x0)} {f(y0)} Q {f(cx)} {f(cy)} {f(x1)} {f(y1)}", borde=4, color="#14122a")
    for i in range(1, n):
        t = i / n
        x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1
        col = ("#ff4d5a", "#ffd23c", "#4ee07a", "#4ab8ff", "#c07aff")[(i + semilla) % 5]
        p = rnd.uniform(0.7, 1.5)
        out += (f'<circle cx="{f(x)}" cy="{f(y + 12)}" r="21" fill="{col}" opacity="0.28">'
                f'<animate attributeName="opacity" dur="{f(p)}s" repeatCount="indefinite" values="0.36;0.06;0.36"/>'
                f'</circle>' + circ(x, y + 12, 9, col, 3))
    return out


# ================================================================ escenarios

def cielo(uid, c1, c2, c3, hz):
    return (grad(uid, [(0, c1), (0.55, c2), (1, c3)]) + r(X0, -200, X1 - X0, hz + 220, f"url(#{uid})")
            + r(X0, hz + 18, X1 - X0, H + 200 - hz, c3))


def estrellas(semilla, n=40, hasta=700):
    rnd = random.Random(semilla)
    return "".join(circ(rnd.uniform(0, W), rnd.uniform(0, hasta), rnd.uniform(1, 2.6), "#fff6dc",
                        0, round(rnd.uniform(.4, .9), 2)) for _ in range(n))


def casa(x, base, w, alto, color, semilla, luz="#ffcb6a"):
    """Edificio de ladrillo de Harlem: ventanas cálidas, escalera de incendios y nieve arriba."""
    rnd = random.Random(semilla)
    y = base - alto
    out = r(x, y, w, alto, color, 8)
    out += r(x - 10, y - 26, w + 20, 34, oscuro(color, 0.25), 7)
    out += forma(f"M {x - 12} {y - 24} Q {x + w * .2} {y - 52} {x + w * .45} {y - 34} Q {x + w * .75} {y - 56} "
                 f"{x + w + 12} {y - 24} Z", NIEVE, 5)
    cols = max(2, int(w // 90))
    paso = w / cols
    fila = y + 40
    while fila < base - 150:
        for c in range(cols):
            vx = x + c * paso + paso / 2 - 24
            enc_ = rnd.random() < 0.55
            out += r(vx, fila, 48, 74, luz if enc_ else "#1c2050", 6, 4)
            out += p_(f"M {vx + 24} {fila} v 74 M {vx} {fila + 34} h 48", borde=4)
            out += r(vx - 6, fila + 74, 60, 10, NIEVE, 3)
        fila += 120
    out += p_(f"M {x + 24} {y + 130} h {w - 48} M {x + 24} {y + 250} h {w - 48} "
              f"M {x + 40} {y + 130} l {w - 90} 120", borde=6, color="#171533")
    return out


def metro(y, dur, t0=0.0, sentido=1):
    """Vía elevada de acero con un tren iluminado que cruza."""
    via = r(X0, y, X1 - X0, 46, "#2d3252", 8) + r(X0, y - 16, X1 - X0, 16, "#454b72", 5)
    via += p_("".join(f"M {x} {y + 6} l 40 34 l 40 -34 " for x in range(-160, 1180, 80)), borde=5, color="#14162e")
    via += r(X0, y + 46, X1 - X0, 12, NIEVE, 3, op=0.35)
    for x in (30, 980):
        via += r(x - 24, y + 46, 48, 700, "#232746", 8) + p_(f"M {x - 24} {y + 60} L {x + 24} {y + 150} "
                                                          f"L {x - 24} {y + 240}", borde=6, color="#14162e")
    tren = ""
    for k in range(4):
        x = k * 330
        tren += r(x, y - 134, 318, 118, "#8e98b8", 8, 24) + r(x, y - 62, 318, 16, "#d8434a", 4)
        for j in range(4):
            tren += r(x + 22 + j * 74, y - 116, 52, 46, "#ffe6a0", 6, 8)
    ini, fin = (-1500, 500) if sentido > 0 else (1100, -900)
    return via + mueve(tren, [t0, dur], [f"{ini} 0", f"{fin} 0"], dur, "0.2 0.2 0.8 0.8")


def mural(x, y, w, h, semilla):
    """Grafiti de colores sobre una pared de ladrillo."""
    rnd = random.Random(semilla)
    cid = f"mur{semilla}{int(x)}"
    out = r(x, y, w, h, "#6a3550", 8) + f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
    dentro = ""
    for col in ("#f0b23b", "#2fb8b0", "#e8486a", "#7a52d0", "#4ab8ff", "#8ee05a"):
        cx, cy = x + rnd.uniform(.1, .9) * w, y + rnd.uniform(.15, .85) * h
        rr = rnd.uniform(.18, .32) * min(w, h)
        pts = [(cx + rr * rnd.uniform(.6, 1.7) * math.cos(a), cy + rr * rnd.uniform(.5, 1.2) * math.sin(a))
               for a in (i * math.pi / 5 for i in range(10))]
        dentro += forma(suave(pts, tension=0.7), col, 6)
    dentro += p_(f"M {x + 20} {y + h - 40} C {x + w * .3} {y + 10} {x + w * .6} {y + h} {x + w - 20} {y + 30}",
                 borde=14, color="#ffffff")
    return out + f'<g clip-path="url(#{cid})">{dentro}</g>' + r(x, y, w, h, "none", 8)


def suelo_nevado(y, semilla=4):
    rnd = random.Random(semilla)
    out = r(X0, y, X1 - X0, H - y + 200, "#8d9ac8", 8)
    out += forma(f"M {X0} {y + 6} Q 200 {y - 26} 420 {y + 14} T 880 {y + 4} T {X1} {y + 14} L {X1} {y + 70} "
                 f"Q 600 {y + 40} 300 {y + 80} T {X0} {y + 60} Z", NIEVE, 0)
    for _ in range(16):
        x, yy = rnd.uniform(0, W), rnd.uniform(y + 100, H - 40)
        col = ("#ffcb6a", "#ff6a7a", "#b07aff", "#6ad0ff")[rnd.randrange(4)]
        out += p_(f"M {f(x)} {f(yy)} h {f(rnd.uniform(40, 130))}", borde=10, color=col, op=0.35)
    return out


def harlem(uid, dur, hz=900, metro_y=None, semilla=3, violeta=True, tren=True):
    """Calle de Harlem en Navidad de noche: -> Capas(fondo, medio)."""
    fondo = cielo(uid + "c", "#100d34", "#3a2266", "#a0508a", hz) + estrellas(semilla, 36, 620)
    fondo += atm.brillo(uid + "l", 790, 330, 190, 190, "#dfe4ff", 0.55) + circ(790, 330, 56, "#f4f1de")
    fondo += esc.edificios(hz - 140, semilla, 180, 420, "#3b2a68", "#ffd77a", 0.2, ancho=(60, 110))
    if violeta:
        fondo += atm.brillo(uid + "v", 512, hz - 300, 420, 300, VIOLETA, 0.5, 3.0)
    medio = ""
    if metro_y:
        medio += metro(metro_y, dur) if tren else ""
    medio += casa(-90, hz + 90, 330, 620, "#7a3040", semilla + 1) + casa(790, hz + 90, 340, 660, "#8a4a34", semilla + 2)
    medio += mural(236, hz - 190, 250, 280, semilla + 5)
    # la bodega, con su toldo
    medio += r(500, hz - 210, 300, 300, "#35457a", 8) + r(526, hz - 110, 150, 170, "#ffd98a", 7, 6)
    medio += r(696, hz - 100, 84, 190, "#5a2c3c", 7, 4) + p_(f"M 576 {hz - 110} v 170 M 526 {hz - 30} h 150", borde=5)
    medio += "".join(circ(x, hz + 30, 15, c, 4) for x, c in ((548, "#e8486a"), (584, "#8ee05a"), (620, "#f0a53b"),
                                                             (656, "#e8486a")))
    medio += cartel(650, hz - 178, 270, 66, "BODEGA", 42, "#f0c23b", "#2a1030")
    rayas = "".join(f"M {490 + i * 45} {hz - 138} l -8 40 " for i in range(8))
    medio += forma(f"M 494 {hz - 140} H 806 L 826 {hz - 96} H 474 Z", "#d8434a", 7) + p_(rayas, borde=20, color="#f4efe6")
    medio += forma(f"M 494 {hz - 144} Q 560 {hz - 168} 640 {hz - 146} Q 730 {hz - 170} 806 {hz - 144} Z", NIEVE, 4)
    medio += suelo_nevado(hz + 90, semilla)
    medio += luces(150, hz - 560, 880, hz - 520, semilla, 56, 13) + luces(120, hz - 250, 500, hz - 260, semilla + 1, 30, 8)
    medio += luces(480, hz - 250, 900, hz - 280, semilla + 2, 26, 9)
    return capas(fondo, medio)


def skyline(uid, hz, semilla=9, arbol=False):
    fondo = cielo(uid + "c", "#0c0c30", "#2c1f62", "#8a4886", hz) + estrellas(semilla, 40, 560)
    fondo += atm.brillo(uid + "l", 200, 330, 200, 200, "#dfe4ff", 0.5) + circ(200, 330, 62, "#f4f1de")
    fondo += esc.edificios(hz - 30, semilla, 180, 460, "#3b2c6c", "#ffe08a", 0.22, ancho=(60, 110))
    fondo += forma(f"M 700 {hz} V {hz - 470} H 724 V {hz - 540} H 742 L 758 {hz - 660} L 774 {hz - 540} H 792 "
                   f"V {hz - 470} H 816 V {hz} Z", "#3b2c6c", 5)
    for k, col in enumerate(("#4ee07a", "#ff4d5a", "#4ee07a")):
        fondo += r(718, hz - 460 + k * 34, 80, 12, col, 0, 4, op=0.85)
    medio = esc.edificios(hz + 90, semilla + 4, 90, 260, "#241d4c", "#ffcb6a", 0.32, ancho=(90, 160), borde=5)
    if arbol:
        a = atm.brillo(uid + "a", 250, hz - 60, 220, 260, "#8ee05a", 0.4)
        for k, ancho in enumerate((80, 120, 160)):
            y = hz - 240 + k * 100
            a += forma(f"M 250 {y - 90} L {250 + ancho} {y + 60} H {250 - ancho} Z", "#1f6a4a", 8)
        a += luces(180, hz - 180, 330, hz - 120, 2, 14, 6) + luces(130, hz - 60, 380, hz + 10, 3, 18, 9)
        a += forma("M 250 %d l 14 30 32 4 -23 22 6 32 -29 -16 -29 16 6 -32 -23 -22 32 -4 Z" % (hz - 376), ORO, 5)
        medio += a
    return fondo, medio


def cornisa(y, color="#4a4a72"):
    """Borde de azotea con nieve encima."""
    return (r(X0, y, X1 - X0, H - y + 200, "#2c2a4e", 8) + r(X0, y, X1 - X0, 62, color, 8)
            + forma(f"M {X0} {y + 8} Q 60 {y - 36} 260 {y - 8} Q 430 {y - 40} 620 {y - 10} Q 800 {y - 42} {X1} {y - 6} "
                    f"L {X1} {y + 18} Q 900 {y + 44} 840 {y + 16} Q 640 {y + 34} 420 {y + 16} Q 300 {y + 50} 250 {y + 18} "
                    f"Q 90 {y + 30} {X0} {y + 18} Z", NIEVE, 6)
            + p_("".join(f"M {x} {y + 120} h 110 M {x + 80} {y + 200} h 110 " for x in range(-60, 1100, 220)),
                 borde=6, color="#1d1b38"))


def deposito(x, y, s=1.0):
    """El depósito de agua de las azoteas de Nueva York."""
    d = p_("M -70 0 L -90 170 M 70 0 L 90 170 M -80 70 L 82 140 M 80 70 L -82 140", borde=12, color="#1a1830")
    d += r(-92, -160, 184, 168, "#5a3a3c", 8, 10) + p_("M -46 -160 V 8 M 0 -160 V 8 M 46 -160 V 8", borde=5)
    d += forma("M -104 -158 L 0 -236 L 104 -158 Z", "#3a2a40", 8) + forma("M -78 -178 L 0 -236 L 78 -178 Q 0 -196 -78 -178 Z", NIEVE, 5)
    return en(x, y, d, s)


def sede(uid, hz=980):
    """Sala del reactor de Roxxon: paneles, tuberías y pasarela."""
    fondo = cielo(uid + "c", "#0e0a2a", "#241650", "#3a1f70", hz)
    fondo += p_("".join(f"M {x} -100 V {hz} " for x in range(-40, 1100, 176)), borde=8, color="#2e2260")
    fondo += p_("".join(f"M -140 {y} H 1170 " for y in (200, 520, 840)), borde=8, color="#2e2260")
    medio = ""
    for x in (20, 1000):
        medio += r(x - 44, -100, 88, hz + 100, "#38346a", 9) + "".join(
            r(x - 56, y, 112, 34, "#4d4888", 7, 6) for y in (210, 480, 760))
    medio += r(X0, hz, X1 - X0, H - hz + 200, "#1c1640", 9)
    medio += p_("".join(f"M {x} {hz} L {512 + (x - 512) * 2.4} {H + 90} " for x in range(-40, 1100, 150)), borde=5,
                color="#3a2a78")
    medio += p_(f"M {X0} {hz - 86} H {X1} " + "".join(f"M {x} {hz - 86} V {hz} " for x in range(-40, 1100, 96)),
                borde=13, color="#565090")
    return fondo, medio


def planeador(uid, x, y, s=1.0, giro=0):
    ala = atm.brillo(uid + "pl", 0, 30, 150, 60, "#c07aff", 0.95)
    ala += forma("M -170 -8 Q -60 -44 0 -30 Q 60 -44 170 -8 Q 90 2 50 26 H -50 Q -90 2 -170 -8 Z", "#6b2fa8", 8)
    ala += p_("M -130 -10 Q 0 -34 130 -10", borde=7, color="#6ff0ff")
    ala += forma("M -40 26 H 40 L 24 46 H -24 Z", "#2a1450", 6) + circ(0, 46, 14, LILA)
    return en(x, y, ala, s, giro)


def drone_banda(uid, x, y, s, giro=0, inclina=0):
    """Un miembro de la banda subido a su planeador."""
    pose = POSES["decidido"].con(pierna_a=((18, -8), (10, -22)), pierna_b=((18, 26), (10, 2)), torso=12)
    return en(x, y, fijo(BANDA, pose, 0, 0, 1.0, uid, giro, "furia") + planeador(uid, 0, 8, 1.0), s, inclina)


def mascara_tinker(x, y, s, giro=0):
    d = ("M -110 -34 Q 0 -78 110 -34 L 92 40 Q 46 62 16 40 Q 0 20 -16 40 Q -46 62 -92 40 Z")
    m = forma(d, "#6b2fa8", 9)
    for l in (-1, 1):
        m += forma(f"M {l * 18} -4 L {l * 82} -28 L {l * 70} 16 L {l * 30} 22 Z", "#e9c8ff", 6)
    m += p_("M -78 -44 Q 0 -70 78 -44", borde=7, color="#6ff0ff")
    return en(x, y, m, s, giro)


def mascara_miles(x, y, s, giro=0):
    """La máscara de Miles en la mano: negra, telaraña roja y ojos blancos."""
    d = "M 0 -108 C 70 -108 100 -50 92 10 C 84 70 40 104 0 112 C -40 104 -84 70 -92 10 C -100 -50 -70 -108 0 -108 Z"
    red = p_("M 0 -100 V 110 M -88 -30 L 88 40 M 88 -30 L -88 40 M -44 -90 Q 0 -60 44 -90 M -60 60 Q 0 36 60 60",
             borde=4, color="#c0202f")
    ojos = "".join(p_(f"M {l * 12} 14 C {l * 24} -30 {l * 54} -46 {l * 76} -40 C {l * 80} -2 {l * 56} 34 {l * 12} 14 Z",
                      "#fbfdff", 9, ROJO_M) for l in (-1, 1))
    return en(x, y, forma(d, NEGRO, 8) + red + ojos, s, giro)


def arana(x, y, s, color="#2a1c3a", brillo_uid=""):
    out = atm.brillo(brillo_uid, x, y, 130 * s, 130 * s, "#ff5a6a", 0.8) if brillo_uid else ""
    patas = ""
    for l in (-1, 1):
        for i, (a, b) in enumerate((((48, -54), (78, -18)), ((66, -26), (96, 14)), ((64, 12), (88, 56)),
                                    ((44, 40), (54, 88)))):
            d = f"M {l * 10} {-6 + i * 8} L {l * a[0]} {a[1]} L {l * b[0]} {b[1]}"
            patas += p_(d, borde=15, color=TINTA) + p_(d, borde=6, color="#c8324a")
    cuerpo = (f'<ellipse cx="0" cy="28" rx="32" ry="40" fill="{color}" stroke="{TINTA}" stroke-width="8"/>'
              + circ(0, -18, 23, color, 8) + forma("M 0 8 L 14 28 L 0 48 L -14 28 Z", "#ff3a4a", 3)
              + circ(-9, -26, 5, "#ffffff") + circ(9, -26, 5, "#ffffff"))
    return out + en(x, y, patas + cuerpo, s)


# ================================================================ planos

def S001():
    """Gancho: Miles sin máscara, la electricidad le estalla en el puño junto a la cara."""
    uid, dur = "S001", DUR["S001"]
    fondo, medio = skyline(uid, 1060, 9)
    medio += atm.brillo(uid + "h", 512, 640, 620, 640, VIOLETA, 0.55)
    base = POSES["de_pie"].con(brazo_a=((12, 4), (8, 10)), brazo_b=((10, 20), (20, 40)), mano_b="puno",
                               cabeza_baja=8, cabeza_ladeo=-4)
    alza = base.con(brazo_b=((46, 46), (162, 30)), cabeza_ladeo=3, cabeza_baja=5)
    mi = Actor(MILES_TRAJE, base, Vista(giro=-8), "neutral", (0, 0), borde="#ffe060", luz=1, parpadeos=(1.9,),
               claves=[(0.05, {}), (0.55, {"pose": alza, "expresion": "determinacion"})])
    enc = poner(mi, 440, 690, 2.05)
    return Plano(uid, dur, capas(fondo, medio), actores=[(mi, enc)],
                 delante=chispas_mano(uid, mi, enc, "mano_b", 11, dur, (0.05, 0.55), 135),
                 atmosfera=destello(0.45, "#fff6a0", 0.55) + nieve(1, 80, 12),
                 rotulos=[rotulo("MILES MORALES", 300, 76, caja=ORO, t=0.3)],
                 vineta=0.6, foco=(480, 690), t_foto=1.5)


def S002():
    """Gran general: Harlem nevado, el metro pasa y un Spider-Man negro llega colgado de la telaraña."""
    uid, dur = "S002", DUR["S002"]
    esc_ = harlem(uid, dur, 1000, metro_y=610, semilla=3)
    vuela = Actor(SPIDEY_MILES, POSES["correr"].con(brazo_b=((150, 16), (172, 8)), mano_b="puno", torso=30),
                  Vista(giro=-50), "determinacion", parpadeos=(), borde="#ffd070", luz=1)
    enc = poner(vuela, 500, 600, 0.6)
    mx, my = punto(vuela, enc, "mano_b")
    hilo = p_(f"M {f(mx)} {f(my)} L {f(mx - 330)} -80", borde=7, color="#f4f8ff")
    heroe = actor_svg(uid, 1, vuela, enc, dur)
    columpio = mueve(hilo + heroe, [0, dur * 0.8], ["430 -240", "-30 20"], dur, "0.25 0.4 0.4 1")
    vecinos = (fijo(RIO.con(color="#5a7ac8", accesorios=("bufanda",)), POSES["de_pie"], 270, 1250, 0.33,
                    uid + "v1", 160)
               + fijo(NINO, POSES["manos_arriba"], 350, 1255, 0.25, uid + "v2", 165))
    alarma = atm.brillo(uid + "al", 150, 1000, 300, 200, "#ff3a4a", 0.55, 0.9)
    return Plano(uid, dur, esc_, actores=[(vecinos, None), (columpio, None)], delante=alarma,
                 atmosfera=nieve(2, 130, 9), vineta=0.5, foco=(500, 700), t_foto=1.6)


def S003():
    """Medio: Miles de calle, en el andén; la araña baja por su hilo y le pica la mano."""
    uid, dur = "S003", DUR["S003"]
    fondo = r(X0, -200, X1 - X0, H + 400, "#d8b58a")
    fondo += p_("".join(f"M -140 {y} H 1170 " for y in range(40, 1100, 74)), borde=4, color="#b8906a")
    fondo += p_("".join(f"M {x} 0 V 1100 " for x in range(-60, 1100, 118)), borde=4, color="#b8906a")
    medio = mural(-60, 470, 400, 520, 21) + mural(740, 430, 360, 560, 34)
    medio += cartel(512, 290, 470, 100, "BROOKLYN", 58, "#1f7a4a", "#ffffff")
    medio += r(X0, 1150, X1 - X0, 500, "#5a5470", 9) + r(X0, 1150, X1 - X0, 40, ORO, 6)
    base = POSES["de_pie"].con(brazo_b=((14, 30), (40, 78)), mano_b="abierta", cabeza_baja=2)
    mira = base.con(cabeza_baja=18, cabeza_ladeo=9, cabeza_giro=16)
    salta = mira.con(brazo_b=((30, 34), (92, 58)), cabeza_baja=6, cabeza_ladeo=-8, torso=-6)
    mi = Actor(MILES, base, Vista(giro=8), "neutral", (0.3, 0), borde="#ffe0a0", luz=1, parpadeos=(0.6,),
               claves=[(0.3, {}), (0.9, {"pose": mira, "mirada": (0.8, 0.8)}), (1.75, {}),
                       (2.1, {"pose": salta, "expresion": "sorpresa"})])
    enc = poner(mi, 420, 640, 1.55, "cabeza")
    hx, hy = punto(mi, enc, "mano_b", 2)
    bicho = arana(hx + 8, hy - 34, 0.78, brillo_uid=uid + "a")
    hilo = p_(f"M {f(hx + 8)} -900 V {f(hy - 56)}", borde=5, color="#ffffff")
    baja = mueve(hilo + bicho, [0, 0.2, 1.6], ["0 -620", "0 -470", "0 0"], dur, SUAVE)
    pinchazo = aparece(chispas(uid, hx + 8, hy - 8, 76, 5, "#ff5a6a", 7, 0.5), 1.75, 0.1)
    return Plano(uid, dur, capas(fondo, medio), actores=[(mi, enc)], delante=baja + pinchazo,
                 atmosfera=destello(1.75, "#ff8a90", 0.4) + atm.polvo(3, 26, "#fff0d0", 250, 1200, 0.6),
                 vineta=0.45, foco=(520, 700), t_foto=2.3)


def S004():
    """Peter Parker a la izquierda y la araña modificada en su frasco, latiendo."""
    uid, dur = "S004", DUR["S004"]
    fondo = cielo(uid + "c", "#0f3a48", "#1f6a6a", "#123a48", 1200)
    fondo += p_("".join(f"M -140 {y} H 1170 " for y in range(100, 1200, 150)), borde=6, color="#2a7a78")
    medio = r(600, 1010, 420, 36, "#8a5a3c", 8, 6) + r(630, 1046, 360, 500, "#5a3a34", 8)
    medio += atm.brillo(uid + "g", 750, 760, 340, 380, "#ff6a7a", 0.55, 2.2)
    frasco = r(620, 540, 260, 470, "#bfeeff", 9, 60, op=0.28) + r(620, 540, 260, 470, "none", 9, 60)
    frasco += r(650, 490, 200, 66, "#8a94b0", 8, 14) + p_("M 648 610 V 930", borde=14, color="#ffffff", op=0.6)
    bicho = vaiven(arana(750, 790, 1.15, brillo_uid=uid + "a"), 0, 22, 1.3)
    pose = POSES["de_pie"].con(brazo_b=((14, 10), (10, 24)), cabeza_ladeo=-3)
    mira = pose.con(cabeza_giro=22, cabeza_ladeo=8, cabeza_baja=8, brazo_b=((40, 50), (96, 40)))
    pe = Actor(PETER_TRAJE, pose, Vista(giro=12), "neutral", (0, 0), borde="#ff9aa0", luz=1, parpadeos=(1.4,),
               claves=[(0.1, {}), (0.8, {"pose": mira, "expresion": SONRISA, "mirada": (0.8, 0.3)})])
    enc = poner(pe, 340, 640, 1.6)
    entra = mueve(frasco + bicho, [0, 0.55], ["460 -40", "0 0"], dur)
    return Plano(uid, dur, capas(fondo, medio), actores=[(pe, enc), (entra, None)],
                 atmosfera=atm.polvo(4, 34, "#b0fff0", 250, 1300, 0.7),
                 rotulos=[rotulo("PETER PARKER", 300, 74, caja=ROJO, t=0.35)],
                 vineta=0.55, foco=(520, 700), t_foto=1.7)


def S005():
    """General en la azotea: Peter choca el hombro de Miles, coge la maleta y se marcha."""
    uid, dur = "S005", DUR["S005"]
    fondo, medio = skyline(uid, 850, 14)
    medio += deposito(160, 800, 1.1) + cornisa(1180)
    avion = (p_("M 0 0 H 150 M 70 0 L 30 -46 M 70 0 L 30 46 M 6 0 L -16 -26", borde=16, color="#e8eefc")
             + circ(150, 0, 7, "#ff5a5a"))
    medio += mueve(en(0, 0, avion, 0.8), [0, dur], ["120 330", "760 260"], dur, "0.3 0.2 0.7 0.8")
    mbase = POSES["de_pie"].con(cabeza_giro=14, cabeza_baja=-4)
    mfin = POSES["de_pie"].con(cabeza_giro=26, brazo_a=((8, 4), (-6, 30)), cabeza_baja=8)
    mi = Actor(MILES_TRAJE, mbase, Vista(giro=16), SONRISA, (0.8, 0), parpadeos=(0.9, 2.8),
               claves=[(1.5, {}), (2.2, {"pose": mfin, "expresion": "tristeza", "mirada": (0.9, 0)})])
    toca = POSES["de_pie"].con(brazo_a=((56, 10), (66, 8)), mano_a="abierta", cabeza_ladeo=-6)
    adios = POSES["de_pie"].con(brazo_a=((92, 8), (172, 4)), mano_a="abierta", cabeza_ladeo=6)
    pe = Actor(PETER_TRAJE, toca, Vista(giro=-22), SONRISA, (-0.8, 0), parpadeos=(2.3,), fase=0.6,
               claves=[(0.9, {}), (1.5, {"pose": adios})])
    enc_m = Encuadre(340, 1220, 0.95)
    enc_p = Encuadre(625, 1220, 0.98)
    maleta = (p_("M -28 -78 V -116 H 28 V -78", borde=14, color="#2a2440") + r(-72, -82, 144, 120, "#c8862e", 9, 18)
              + p_("M -36 -82 V 38 M 36 -82 V 38", borde=10, color="#7a4a20") + circ(-40, 46, 13, "#222034", 5)
              + circ(40, 46, 13, "#222034", 5))
    viajero = actor_svg(uid, 1, pe, enc_p, dur) + en(752, 1156, maleta)
    viajero = mueve(viajero, [0, 1.9, dur], ["0 0", "0 0", "330 -6"], dur, SUAVE)
    return Plano(uid, dur, capas(fondo, medio), actores=[(mi, enc_m), (viajero, None)],
                 atmosfera=nieve(5, 90, 9), vineta=0.5, foco=(470, 800), t_foto=0.8)


def S006():
    """Desde detrás: Miles solo en la cornisa, mirando la ciudad iluminada en Navidad."""
    uid, dur = "S006", DUR["S006"]
    fondo, medio = skyline(uid, 930, 27, arbol=True)
    medio += luces(X0, 520, 470, 430, 4, 70, 12) + luces(470, 430, X1, 560, 5, 60, 12) + cornisa(1190)
    base = POSES["sentado"].con(brazo_a=((20, -4), (16, 12)), brazo_b=((20, -4), (16, 12)), torso=6, cabeza_giro=-26)
    mira = base.con(cabeza_giro=30, cabeza_ladeo=6)
    mi = Actor(SPIDEY_MILES, base, Vista(giro=168), "neutral", parpadeos=(), borde="#ffd070", luz=1,
               claves=[(0.25, {}), (1.6, {"pose": mira})])
    enc = poner(mi, 600, 750, 1.3)
    sombra = f'<ellipse cx="600" cy="1190" rx="190" ry="30" fill="#14122a" opacity="0.35"/>'
    return Plano(uid, dur, capas(fondo, medio), actores=[(sombra, None), (mi, enc)],
                 atmosfera=nieve(6, 120, 11), vineta=0.55, foco=(560, 750), t_foto=2.0)


def S007():
    """La guerra en Harlem: guardias de Roxxon a la izquierda, la banda en planeadores a la derecha."""
    uid, dur = "S007", DUR["S007"]
    esc_ = harlem(uid, dur, 940, semilla=13, violeta=False)
    humo_ = atm.humo(uid + "h1", 180, 900, "#6a6488", 6, 420, 2.6, 1.4) + atm.humo(uid + "h2", 830, 820, "#8a5ab0", 5, 380, 3.0, 1.2)
    furgon = en(130, 0, r(-40, 960, 320, 190, "#e8ebf2", 10, 26) + r(170, 988, 90, 66, "#2a3a6a", 7, 10)
              + r(-40, 1076, 320, 26, "#d8434a", 5) + texto(70, 1058, "ROXXON", 40, "#1c2746")
              + circ(30, 1152, 42, "#1a1828", 9) + circ(222, 1152, 42, "#1a1828", 9)
              + atm.brillo(uid + "sir", 120, 950, 160, 90, "#ff3a4a", 0.95, 0.5))
    ap = POSES["apuntar"]
    guardias = (fijo(GUARDIA, ap, 455, 1215, 0.56, uid + "g1", 58, "furia", respira=True)
                + fijo(GUARDIA.con(piel="#8a5a44"), ap, 345, 1285, 0.62, uid + "g2", 55, "furia", respira=True))
    banda = vaiven(drone_banda(uid + "b1", 730, 820, 0.5, -40, -8), -14, 22, 1.2)
    banda += vaiven(drone_banda(uid + "b2", 880, 640, 0.36, -36, -12), 10, 18, 1.5, 0.5)
    banda += vaiven(drone_banda(uid + "b3", 800, 1090, 0.54, -46, -4), -10, 14, 1.0, 0.3)
    entra = mueve(banda, [0, 0.8], ["420 -200", "0 0"], dur)
    rayos = ""
    for k, (x0, y0, x1, y1, col, t) in enumerate(((485, 930, 690, 730, "#ffe44a", 0.25), (640, 700, 260, 1010, "#c07aff", 0.7),
                                                   (475, 990, 720, 960, "#ffe44a", 1.15), (700, 960, 330, 870, "#c07aff", 1.7),
                                                   (485, 930, 800, 600, "#ffe44a", 2.3))):
        d = f"M {x0} {y0} L {x1} {y1}"
        rayos += (f'<g opacity="0"><animate attributeName="opacity" begin="{t}s" dur="0.42s" values="0;1;1;0"/>'
                  + p_(d, borde=16, color=col) + p_(d, borde=5, color="#ffffff")
                  + atm.brillo(uid + f"f{k}", x1, y1, 100, 100, col, 0.9) + "</g>")
    medio = furgon + humo_
    return Plano(uid, dur, esc_, actores=[(medio, None), (guardias, None), (entra, None)], delante=rayos,
                 atmosfera=destello(1.15, "#ff9a6a", 0.3) + nieve(7, 90, 8),
                 rotulos=[rotulo("HARLEM EN GUERRA", 300, 68, caja="#d8434a", color="#ffffff", t=0.3)],
                 vineta=0.6, foco=(512, 850), t_foto=1.35)


def S008():
    """Pantalla partida en diagonal: el directivo de Roxxon arriba, la banda tecnológica abajo."""
    uid, dur = "S008", DUR["S008"]
    arriba = f"M {X0} -200 H {X1} V 700 L {X0} 900 Z"
    abajo = f"M {X0} 900 L {X1} 700 V {H + 200} H {X0} Z"
    fondo = f'<defs><clipPath id="{uid}a"><path d="{arriba}"/></clipPath><clipPath id="{uid}b"><path d="{abajo}"/></clipPath></defs>'
    torre = cielo(uid + "c1", "#14285a", "#2f5aa0", "#8ab0e0", 900)
    torre += r(600, 220, 330, 800, "#2a3a68", 9) + "".join(
        r(630 + i * 72, y, 48, 46, "#bfe0ff", 4, op=0.8) for i in range(4) for y in range(400, 800, 72))
    torre += cartel(765, 320, 300, 100, "ROXXON", 56, "#f4f2ea", "#b8232f")
    violeta = cielo(uid + "c2", "#2a0f50", "#4a1f86", "#7a32b8", 1400)
    violeta += p_("".join(f"M {x} 700 L {x - 340} 1600 " for x in range(0, 1500, 120)), borde=8, color="#8a46d0", op=0.5)
    ex = Actor(ROXXON, POSES["brazos_cruzados"], Vista(giro=14), "neutral", borde="#cfe4ff", luz=1, parpadeos=(1.6,),
               claves=[(0.4, {}), (1.0, {"expresion": FALSA, "pose": POSES["brazos_cruzados"].con(cabeza_ladeo=-7)})])
    enc = poner(ex, 340, 500, 1.3)
    banda = drone_banda(uid + "b2", 250, 1180, 0.5, 34, 8) + drone_banda(uid + "b3", 830, 1140, 0.52, -34, -8)
    jefa = drone_banda(uid + "b1", 540, 1330, 0.78, -8, 0)
    top = mueve(torre + actor_svg(uid, 0, ex, enc, dur), [0, 0.5], ["-500 0", "0 0"], dur)
    bot = mueve(vaiven(banda, 0, 24, 1.3) + vaiven(jefa, 0, 16, 1.1, 0.4), [0, 0.3, 1.2], ["700 120", "700 120", "0 0"], dur)
    cuerpo = (f'<g clip-path="url(#{uid}a)">{top}</g>'
              f'<g clip-path="url(#{uid}b)">{violeta}{bot}</g>')
    linea = p_(f"M {X0} 900 L {X1} 700", borde=30) + p_(f"M {X0} 900 L {X1} 700", borde=13, color=ORO)
    vs = escala_en(512, 800, circ(512, 800, 68, ORO, 10) + texto(512, 822, "VS", 62, TINTA), [0, 0.7, 1.05],
                   ["0 0", "0 0", "1 1"], dur)
    return Plano(uid, dur, capas(fondo + cielo(uid + "c0", "#14285a", "#2f5aa0", "#8ab0e0", 900)),
                 actores=[(cuerpo, None)], delante=linea + vs,
                 atmosfera=atm.polvo(8, 30, "#e0c0ff", 250, 1300, 0.7), vineta=0.45, foco=(512, 800), t_foto=1.8)


def S009():
    """Contrapicado: el directivo presume del reactor desde su atril, con sonrisa falsa."""
    uid, dur = "S009", DUR["S009"]
    fondo, medio = sede(uid, 1060)
    medio += reactor(uid, 640, 560, 130, 1.4, rayos=False)
    lona = (r(120, 210, 784, 116, "#f4f2ea", 9, 14) + texto(512, 296, "ENERGÍA 100 % SEGURA", 54, "#1c2746", 0, 720))
    medio += mueve(lona, [0, 0.6], ["0 -360", "0 0"], dur)
    base = POSES["de_pie"].con(brazo_a=((14, 8), (8, 20)), brazo_b=((14, 8), (8, 20)), cabeza_baja=-6)
    presenta = base.con(brazo_b=((62, 26), (112, 26)), mano_b="abierta", cabeza_ladeo=-8)
    pulgar = base.con(brazo_b=((22, 62), (30, 112)), mano_b="puno", cabeza_ladeo=7)
    ex = Actor(ROXXON, base, Vista(giro=12, picado=-10), SONRISA, borde="#d0a0ff", luz=1, parpadeos=(3.0,),
               claves=[(0.5, {}), (1.2, {"pose": presenta, "expresion": FALSA}), (2.5, {}), (3.2, {"pose": pulgar})])
    enc = poner(ex, 330, 690, 1.3)
    atril = (forma("M 150 1040 H 540 L 505 1540 H 185 Z", "#2c3a6a", 10) + r(130, 1010, 430, 46, "#46569a", 9, 8)
             + cartel(345, 1190, 270, 80, "ROXXON", 46, "#f4f2ea", "#b8232f"))
    micro = "".join(p_(f"M {x} 1010 L {x + d} 950", borde=9, color="#1a1830") + circ(x + d, 942, 18, "#3a3a52", 7)
                    for x, d in ((260, 20), (430, -20)))
    flashes = "".join(f'<g opacity="0"><animate attributeName="opacity" begin="{t}s" dur="0.3s" values="0;1;0"/>'
                      f'{atm.brillo(uid + f"fl{i}", x, y, 150, 150, "#ffffff", 1)}</g>'
                      for i, (x, y, t) in enumerate(((820, 1130, 0.3), (120, 800, 1.4), (900, 900, 2.4), (760, 1180, 3.6))))
    return Plano(uid, dur, capas(fondo, medio), actores=[(ex, enc)], delante=atril + micro + flashes,
                 atmosfera=atm.polvo(9, 40, LILA, 250, 1300, 0.8), vineta=0.55, foco=(500, 700), t_foto=3.5)


def S010():
    """Primer plano: Miles deja el camuflaje ante el holograma que muestra la onda arrasando Harlem."""
    uid, dur = "S010", DUR["S010"]
    fondo, medio = sede(uid, 1080)
    medio += atm.brillo(uid + "h", 512, 500, 600, 420, "#3ac8ff", 0.4)
    # holograma: el mapa del barrio, la bomba y el radio de la explosión
    mapa = (r(190, 236, 644, 340, "#0a3a5a", 0, 20, op=0.85)
            + p_("M 190 236 H 834 V 576 H 190 Z", borde=8, color="#6ff0ff")
            + p_("".join(f"M {x} 240 V 572 " for x in range(262, 800, 82))
                 + "".join(f"M 194 {y} H 830 " for y in range(300, 560, 68)), borde=4, color="#2a8ac0"))
    onda = ""
    for i in range(3):
        onda += (f'<ellipse cx="512" cy="406" rx="20" ry="11" fill="#ff3a5a" fill-opacity="0.18" stroke="#ff5a6a" '
                 f'stroke-width="10"><animate attributeName="rx" dur="1.5s" begin="{f(1.0 + i * 0.5)}s" '
                 f'repeatCount="indefinite" values="20;310"/><animate attributeName="ry" dur="1.5s" '
                 f'begin="{f(1.0 + i * 0.5)}s" repeatCount="indefinite" values="11;165"/><animate '
                 f'attributeName="opacity" dur="1.5s" begin="{f(1.0 + i * 0.5)}s" repeatCount="indefinite" '
                 f'values="1;0"/></ellipse>')
    alerta = aparece(forma("M 290 268 L 344 362 H 236 Z", ORO, 9) + texto(290, 351, "!", 62, TINTA), 1.0, 0.15)
    medio += opaco(mapa + onda + alerta, [0, 0.4, 0.55, 0.65, 0.8], [0, 1, 0.45, 1, 1], dur)
    bomba = (circ(512, 406, 34, VIOLETA, 7) + circ(512, 406, 15, "#ffffff")
             + p_("M 512 372 q 6 -30 34 -34", borde=8, color="#ffffff") + circ(550, 336, 11, AMARILLO, 4))
    medio += aparece(escala_en(512, 406, bomba, [0, 0.7, 1.3], ["1 1", "1 1", "1.25 1.25"], dur), 0.6)
    medio += texto(512, 550, "HARLEM", 46, "#bff6ff", 8)
    base = POSES["de_pie"].con(cabeza_baja=-8, cabeza_ladeo=-5)
    miedo = base.con(cabeza_baja=6, cabeza_ladeo=7, torso=-5)
    mi = Actor(SPIDEY_MILES, base, Vista(giro=-6), "determinacion", parpadeos=(), borde="#6ff0ff", luz=1,
               claves=[(1.3, {}), (1.75, {"pose": miedo, "expresion": "sorpresa"})])
    enc = poner(mi, 512, 850, 2.2)
    heroe = actor_svg(uid, 0, mi, enc, dur)
    heroe = opaco(heroe, [0, 0.35, 0.6, 0.75, 1.15], [0.14, 0.42, 0.22, 0.5, 1], dur)
    contorno = "".join(p_(f"M {x} {y} h {w}", borde=7, color="#6ff0ff", op=0.8)
                       for x, y, w in ((250, 700, 90), (690, 760, 100), (230, 1000, 120), (660, 1090, 110)))
    ruido = opaco(mueve(contorno, [0, 1.15], ["-40 0", "50 0"], dur), [0, 0.9, 1.15], [1, 1, 0], dur)
    return Plano(uid, dur, capas(fondo, medio), actores=[(heroe, None)], delante=ruido,
                 atmosfera=atm.polvo(10, 30, "#9ff0ff", 250, 1300, 0.7), vineta=0.6, foco=(512, 650), t_foto=2.6)


def S011():
    """Contrapicado medio: la líder de la banda se quita la máscara: es Phin."""
    uid, dur = "S011", DUR["S011"]
    fondo, medio = sede(uid, 1100)
    medio += reactor(uid, 860, 520, 90, 1.2)
    medio += vaiven(planeador(uid + "p", 180, 660, 0.8, -12), 0, 24, 1.6)
    base = POSES["de_pie"].con(brazo_b=((44, 44), (164, 34)), mano_b="sujeta", cabeza_baja=12)
    baja = POSES["de_pie"].con(brazo_b=((30, 24), (50, 56)), mano_b="sujeta", cabeza_baja=-2, cabeza_ladeo=-6)
    claves = [(0.25, {}), (0.85, {"pose": baja, "expresion": "determinacion"})]
    vista = Vista(giro=10, picado=-7)
    base = base.con(brazo_b=((30, 40), (150, 30)))
    con = Actor(PHIN_LIDER, base, vista, "neutral", borde="#c890ff", luz=1, claves=claves, parpadeos=())
    sin = Actor(PHIN_TRAJE, base, vista, "neutral", borde="#c890ff", luz=1, claves=claves, parpadeos=(1.7,))
    enc = poner(sin, 450, 690, 2.25)
    # la máscara sale de la cara y acaba en su mano
    hx, hy = 770, 1040
    cx, cy = punto(sin, enc, "cabeza", 0)
    heroina = (opaco(actor_svg(uid, 0, con, enc, dur), [0, 0.3, 0.34], [1, 1, 0], dur)
               + opaco(actor_svg(uid, 1, sin, enc, dur), [0, 0.28, 0.3], [0, 0, 1], dur))
    masc = mueve(en(hx + 20, hy - 10, mascara_tinker(0, 0, 1.3, 16)), [0, 0.3, 0.85],
                 [f"{f(cx - hx - 20)} {f(cy - hy)}"] * 2 + ["0 0"], dur, SUAVE)
    masc = opaco(masc, [0, 0.28, 0.32], [0, 0, 1], dur)
    return Plano(uid, dur, capas(fondo, medio), actores=[(heroina, None), (masc, None)],
                 atmosfera=destello(0.3, "#e0c0ff", 0.5) + atm.polvo(11, 34, LILA, 250, 1300, 0.8),
                 rotulos=[rotulo("PHIN", 310, 108, caja=VIOLETA, t=0.9)],
                 vineta=0.55, foco=(480, 690), t_foto=1.7)


def _foto(x, y, w, h, giro, dentro, pie, uid, papel="#f7f2e6", fondo="#f0b86a", cinta=False):
    cid = f"{uid}f"
    c = (r(-w / 2 + 14, -h / 2 + 18, w, h, "#14102a", 0, 8, op=0.4) + r(-w / 2, -h / 2, w, h, papel, 9, 8)
         + r(-w / 2 + 24, -h / 2 + 24, w - 48, h - 108, fondo, 6)
         + f'<clipPath id="{cid}"><rect x="{f(-w / 2 + 24)}" y="{f(-h / 2 + 24)}" width="{f(w - 48)}" '
           f'height="{f(h - 108)}"/></clipPath><g clip-path="url(#{cid})">{dentro}</g>'
         + texto(0, h / 2 - 28, pie, 44, "#3a2440"))
    if cinta:
        c += forma(f"M {w / 2 - 130} {-h / 2 - 8} H {w / 2 - 50} L {w / 2 + 8} {-h / 2 + 50} V {-h / 2 + 130} Z",
                   "#15121f", 5)
    return en(x, y, c, 1.0, giro)


def S012():
    """Detalle: la foto de Miles y Phin de niños y, al lado, el retrato de su hermano con lazo negro."""
    uid, dur = "S012", DUR["S012"]
    fondo = cielo(uid + "c", "#3a1c28", "#6a3438", "#3a1c28", 1500)
    fondo += p_("".join(f"M -140 {y} H 1170 " for y in range(60, 1600, 130)), borde=7, color="#2a121c", op=0.6)
    fondo += atm.brillo(uid + "h", 300, 500, 620, 560, "#ffc870", 0.55)
    sol = circ(130, -180, 70, "#ffe9a0") + r(-300, 90, 600, 300, "#7ab86a", 6)
    ninos = (fijo(NINO, POSES["hablar"], -115, 385, 0.6, uid + "n1", 14, SONRISA)
             + fijo(NINA, POSES["manos_arriba"], 120, 385, 0.6, uid + "n2", -14, SONRISA))
    amigos = _foto(420, 470, 640, 580, -5, sol + ninos, "Miles y Phin", uid + "a", fondo="#8ad0f0")
    rick = fijo(HERMANO, POSES["de_pie"], 0, 480, 0.78, uid + "r", 6, SONRISA)
    hermano = _foto(670, 1045, 340, 430, 7, rick, "Rick", uid + "b", fondo="#c8b8a0", cinta=True)
    vela = (r(150, 1020, 70, 170, "#f4ead8", 8, 8) + p_("M 185 1020 v -24", borde=7)
            + atm.brillo(uid + "v", 185, 960, 130, 150, "#ffb040", 0.85, 1.6))
    llama = forma("M 185 900 Q 222 960 185 992 Q 148 960 185 900 Z", "#ffc83c", 5)
    llama += forma("M 185 936 Q 202 966 185 984 Q 168 966 185 936 Z", "#fff6c0", 0)
    llama = escala_en(185, 992, llama, [0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8], ["1 1", "0.9 1.12", "1.05 0.94",
                      "0.95 1.08", "1 0.96", "0.92 1.1", "1.04 0.97", "1 1"], dur, SUAVE)
    a = mueve(amigos, [0, 0.6], ["-120 -420", "0 0"], dur)
    b = mueve(hermano, [0, 1.3, 1.85], ["720 80", "720 80", "0 0"], dur)
    return Plano(uid, dur, capas(fondo), actores=[(a, None), (vela + llama, None), (b, None)],
                 atmosfera=atm.polvo(12, 30, "#ffe0a0", 250, 1300, 0.7), vineta=0.6, foco=(500, 700), t_foto=2.6)


def S013():
    """Picado: Phin con el detonador; detrás, el directivo asustado junto al reactor y el barrio en peligro."""
    uid, dur = "S013", DUR["S013"]
    fondo, medio = sede(uid, 700)
    medio += reactor(uid, 700, 520, 118, 0.7)
    ex = Actor(ROXXON, POSES["manos_arriba"], Vista(giro=-20, picado=12), "miedo", parpadeos=(1.0, 2.6),
               claves=[(0.8, {}), (1.6, {"pose": POSES["manos_cabeza"]})])
    enc_x = Encuadre(855, 910, 0.55)
    # la maqueta del barrio, a sus pies
    maqueta = r(470, 990, 460, 220, "#2a2458", 9, 20)
    maqueta += "".join(r(486 + i * 72, 1070 - (i * 37) % 90, 60, 80 + (i * 37) % 90,
                         ("#8a3a4a", "#9a5a3c", "#46508a")[i % 3], 7) for i in range(6))
    maqueta += "".join(r(502 + i * 72, 1100 - (i * 37) % 90, 12, 16, "#ffd77a") for i in range(6))
    maqueta += luces(480, 1000, 920, 1010, 3, 20, 10) + texto(700, 1195, "HARLEM", 42, "#ffffff", 8)
    pose = POSES["de_pie"].con(brazo_b=((24, 40), (20, 108)), mano_b="sujeta", brazo_a=((14, 6), (8, 12)),
                               mano_a="puno", cabeza_baja=14)
    alza = pose.con(brazo_b=((50, 48), (112, 64)), cabeza_baja=6, cabeza_ladeo=-8)
    ph = Actor(PHIN_TRAJE, pose, Vista(giro=14, picado=12), "tristeza", borde="#c890ff", luz=1, parpadeos=(2.4,),
               claves=[(0.3, {}), (1.1, {"pose": alza, "expresion": "furia"})])
    enc = poner(ph, 280, 650, 1.4)
    bx, by = punto(ph, enc, "mano_b")
    boton = (r(-34, -30, 68, 110, "#2a2440", 9, 14) + circ(0, -36, 30, "#ff3a4a", 9)
             + atm.brillo(uid + "b", 0, -36, 90, 90, "#ff3a4a", 0.9, 0.6))
    bx0, by0 = punto(ph, enc, "mano_b", 0)
    mando = mueve(en(bx, by, boton), [0, 0.3, 1.1], [f"{f(bx0 - bx)} {f(by0 - by)}"] * 2 + ["0 0"], dur, SUAVE)
    return Plano(uid, dur, capas(fondo, medio), actores=[(ex, enc_x), (maqueta, None), (ph, enc), (mando, None)],
                 atmosfera=atm.brillo(uid + "al", 512, 300, 700, 300, "#ff3a4a", 0.3, 1.1)
                 + atm.polvo(13, 40, LILA, 250, 1300, 0.8), vineta=0.55, foco=(430, 700), t_foto=2.4)


def S014():
    """General a dos: Miles, sin máscara, le tiende la mano; Phin niega y le da la espalda."""
    uid, dur = "S014", DUR["S014"]
    fondo, medio = sede(uid, 1010)
    medio += reactor(uid, 512, 440, 112, 1.0)
    base = POSES["de_pie"].con(cabeza_baja=2)
    ruega = POSES["de_pie"].con(brazo_b=((46, 62), (72, 70)), mano_b="abierta", torso=9, cabeza_ladeo=10)
    mi = Actor(MILES_TRAJE, base, Vista(giro=40), "tristeza", (0.8, 0), borde="#d0a0ff", luz=1, parpadeos=(1.4,),
               claves=[(0.15, {}), (0.9, {"pose": ruega}), (2.4, {}), (3.1, {"pose": ruega.con(cabeza_baja=16)})])
    mira = POSES["brazos_cruzados"]
    ph = Actor(PHIN_TRAJE, mira, Vista(giro=-34), "desprecio", (-0.8, 0), borde="#d0a0ff", luz=-1, fase=0.7,
               parpadeos=(0.9,),
               claves=[(1.3, {}), (1.8, {"pose": mira.con(cabeza_giro=-14)}),
                       (2.3, {"pose": mira.con(cabeza_giro=60, cabeza_baja=8, cabeza_ladeo=8), "expresion": "furia"})])
    enc_m = Encuadre(285, 1215, 1.0)
    enc_p = Encuadre(742, 1215, 0.98)
    no = escala_en(742, 430, cartel(742, 430, 190, 100, "¡NO!", 62, "#f4f2ea", "#b8232f"), [0, 2.2, 2.5],
                   ["0 0", "0 0", "1 1"], dur)
    return Plano(uid, dur, capas(fondo, medio), actores=[(mi, enc_m), (ph, enc_p)], delante=no,
                 atmosfera=atm.polvo(14, 36, LILA, 250, 1300, 0.8), vineta=0.55, foco=(512, 750), t_foto=2.9)


def S015():
    """Contrapicado: Miles abre los brazos y la energía violeta del reactor entra en él."""
    uid, dur = "S015", DUR["S015"]
    fondo, medio = sede(uid, 1180)
    medio += reactor(uid, 512, 360, 130, 0.45)
    base = POSES["de_pie"].con(brazo_a=((40, 20), (60, 20)), brazo_b=((40, 20), (60, 20)), mano_a="abierta",
                               mano_b="abierta", pierna_a=((14, 0), (8, 0)), pierna_b=((14, 0), (8, 0)))
    abre = base.con(brazo_a=((104, 26), (144, 24)), brazo_b=((104, 26), (144, 24)), torso=-9, cabeza_baja=-10)
    mi = Actor(SPIDEY_MILES, base, Vista(picado=-12), "determinacion", parpadeos=(), borde="#e0b0ff", luz=1,
               claves=[(0.1, {}), (0.8, {"pose": abre}), (1.4, {}),
                       (1.9, {"expresion": "dolor", "pose": abre.con(cabeza_baja=-16, torso=-12)})])
    enc = poner(mi, 512, 760, 1.22)
    flujo = ""
    destinos = [punto(mi, enc, "mano_a"), punto(mi, enc, "mano_b"), punto(mi, enc, "pecho")]
    for k, (x, y) in enumerate(destinos):
        for j, desv in enumerate((-90, 80)):
            sx = 512 + (x - 512) * 0.18
            d = f"M {f(sx)} 400 Q {f((sx + x) / 2 + desv)} {f((400 + y) / 2 - 60)} {f(x)} {f(y)}"
            flujo += p_(d, borde=26 - j * 8, color=VIOLETA, op=0.55)
            flujo += (f'<path d="{d}" fill="none" stroke="{LILA if j else "#ffffff"}" stroke-width="{11 - j * 3}" '
                      f'stroke-linecap="round" stroke-dasharray="70 56"><animate attributeName="stroke-dashoffset" '
                      f'dur="0.5s" repeatCount="indefinite" values="126;0"/></path>')
    aura = atm.brillo(uid + "au", 512, 960, 380, 520, VIOLETA, 0.75)
    manos_ = (chispas_mano(uid, mi, enc, "mano_a", 21, dur, (0.1, 0.8), 84)
              + chispas_mano(uid, mi, enc, "mano_b", 22, dur, (0.1, 0.8), 84))
    return Plano(uid, dur, capas(fondo, medio), actores=[(opaco(aura, [0, 0.8, 1.6], [0.2, 0.6, 1], dur), None),
                          (aparece(flujo, 0.45, 0.4), None), (mi, enc)],
                 delante=manos_,
                 atmosfera=destello(1.9, "#e0c0ff", 0.6) + atm.polvo(15, 60, LILA, 200, 1300, 0.9),
                 vineta=0.55, foco=(512, 700), t_foto=1.7)


def _ciudad_aerea(uid, hz=1120, semilla=31):
    """La ciudad nevada vista desde muy arriba, bajo un cielo enorme."""
    fondo = cielo(uid + "c", "#080726", "#1f1658", "#62397e", hz) + estrellas(semilla, 70, 1000)
    fondo += atm.brillo(uid + "l", 160, 330, 160, 160, "#dfe4ff", 0.5) + circ(160, 330, 46, "#f4f1de")
    medio = esc.edificios(hz + 90, semilla, 60, 230, "#33276a", "#ffe08a", 0.34, ancho=(40, 80))
    medio += esc.edificios(hz + 250, semilla + 1, 60, 220, "#221b4a", "#ffcb6a", 0.4, ancho=(70, 120), borde=4)
    medio += esc.edificios(hz + 430, semilla + 2, 60, 190, "#161236", "#ffd070", 0.36, ancho=(100, 170), borde=5)
    medio += r(X0, hz + 420, X1 - X0, H - hz, "#161236")
    medio += luces(X0, hz + 130, 520, hz + 160, 6, 30, 14) + luces(470, hz + 160, X1, hz + 100, 7, 30, 14)
    return fondo, medio


def S016():
    """Gran general: Miles, encendido de violeta, sale disparado por encima de la ciudad."""
    uid, dur = "S016", DUR["S016"]
    fondo, medio = _ciudad_aerea(uid)
    pose = POSES["de_pie"].con(brazo_b=((160, 10), (176, 4)), mano_b="puno", brazo_a=((12, -6), (8, 0)),
                               mano_a="puno", pierna_a=((6, 4), (4, -10)), pierna_b=((8, 24), (6, -46)),
                               cabeza_baja=-10)
    mi = Actor(SPIDEY_MILES, pose, Vista(giro=20), "determinacion", parpadeos=(), borde="#e0b0ff", luz=1)
    enc = poner(mi, 556, 540, 0.62)
    px, py = punto(mi, enc, "pies")
    estela = ""
    for dx, ancho, col, op in ((0, 120, VIOLETA, 0.5), (0, 60, LILA, 0.75), (0, 22, "#ffffff", 0.95)):
        estela += forma(f"M {f(px - ancho / 2)} {f(py - 40)} Q {f(px - 40)} {f(py + 300)} {f(px - 170)} 1210 "
                        f"Q {f(px + 20)} {f(py + 320)} {f(px + ancho / 2)} {f(py - 40)} Z", col, 0, op)
    halo = atm.brillo(uid + "h", 560, 660, 260, 330, VIOLETA, 0.95)
    estela += p_(f"M {f(px - 90)} {f(py + 80)} l -40 190 M {f(px + 100)} {f(py + 40)} l 10 170 "
                 f"M {f(px + 60)} {f(py + 210)} l -20 150", borde=9, color=LILA, op=0.8)
    vuelo = estela + halo + actor_svg(uid, 0, mi, enc, dur) + chispas_mano(uid, mi, enc, "mano_b", 31, dur, None, 60)
    sube = mueve(vuelo, [0, 0.9, dur], ["-130 640", "0 40", "24 -50"], dur, ["0.2 0.6 0.4 1", "0.3 0 0.7 1"])
    onda = escala_en(390, 1200, atm.brillo(uid + "o", 390, 1200, 420, 150, LILA, 0.9), [0, 0.8], ["0.3 0.3", "1.3 1.3"], dur)
    return Plano(uid, dur, capas(fondo, medio), actores=[(onda, None), (sube, None)],
                 atmosfera=nieve(16, 90, 9, vel=340), vineta=0.52, foco=(540, 700), t_foto=1.5)


def S017():
    """La energía estalla en el cielo y Miles, sin fuerzas, cae hacia la ciudad."""
    uid, dur = "S017", DUR["S017"]
    fondo, medio = _ciudad_aerea(uid, 1180, 41)
    estalla = atm.brillo(uid + "b", 512, 480, 640, 620, VIOLETA, 0.95) + atm.brillo(uid + "b2", 512, 480, 330, 320, "#f0d8ff", 1)
    rnd = random.Random(17)
    rayos = ""
    for i in range(18):
        a = i * math.pi / 9 + rnd.uniform(-.1, .1)
        l = rnd.uniform(300, 520)
        rayos += forma(f"M {f(512 + 70 * math.cos(a - .16))} {f(480 + 70 * math.sin(a - .16))} "
                       f"L {f(512 + l * math.cos(a))} {f(480 + l * math.sin(a))} "
                       f"L {f(512 + 70 * math.cos(a + .16))} {f(480 + 70 * math.sin(a + .16))} Z",
                       (LILA, VIOLETA)[i % 2], 0, 0.9)
    rayos += circ(512, 480, 120, "#f4e4ff") + circ(512, 480, 74, "#ffffff")
    boom = escala_en(512, 480, estalla + rayos, [0, 0.45, 0.8, dur], ["0.06 0.06", "1.05 1.05", "0.96 0.96", "1.12 1.12"], dur)
    anillo = (f'<circle cx="512" cy="480" r="40" fill="none" stroke="#ffffff" stroke-width="16" opacity="0">'
              f'<animate attributeName="r" begin="0.3s" dur="0.9s" fill="freeze" values="40;660"/>'
              f'<animate attributeName="opacity" begin="0.3s" dur="0.9s" fill="freeze" values="1;0"/></circle>')
    pose = POSES["caido"].con(torso=-30, brazo_a=((100, -10), (130, -6)), brazo_b=((70, -14), (96, -10)),
                              mano_b="abierta", cabeza_baja=-8)
    mi = Actor(SPIDEY_MILES, pose, Vista(giro=-10), "dolor", parpadeos=(), borde="#f0d0ff", luz=1)
    enc = poner(mi, 512, 760, 0.82, "pecho")
    cuerpo = actor_svg(uid, 0, mi, enc, dur)
    gira = (f'<g transform="translate(512 760)"><g>'
            f'{transforma("rotate", [0, 0.9, dur], ["0", "-45", "-125"], dur, SUAVE)}'
            f'<g transform="translate(-512 -760)">{cuerpo}</g></g></g>')
    cae = mueve(gira, [0, 0.8, dur], ["0 -250", "0 20", "-40 230"], dur, ["0.2 0.6 0.4 1", "0.5 0 0.8 0.6"])
    viento = "".join(p_(f"M {x} {y} l 14 -150", borde=6, color="#e0ccff", op=0.55)
                     for x, y in ((300, 760), (380, 640), (660, 700), (740, 820), (560, 600)))
    cae += aparece(mueve(viento, [0.8, dur], ["0 40", "-30 200"], dur), 0.9)
    cae = opaco(cae, [0, 0.4, 0.7], [0, 0, 1], dur)
    return Plano(uid, dur, capas(fondo, medio), actores=[(boom, None), (anillo, None), (cae, None)],
                 atmosfera=destello(0.35, "#ffffff", 0.85, 0.5) + atm.polvo(17, 60, LILA, 200, 1300, 0.9),
                 vineta=0.45, foco=(512, 600), t_foto=2.0)


def S018():
    """Sin violencia: Miles abraza a Phin en la nieve; la máscara de ella cae y se queda quieta."""
    uid, dur = "S018", DUR["S018"]
    fondo, medio = skyline(uid, 720, 52)
    medio += atm.brillo(uid + "v", 512, 250, 560, 320, VIOLETA, 0.55, 4.0) + suelo_nevado(880, 9)
    suelo = 1190
    abraza = POSES["de_rodillas"].con(brazo_b=((60, 56), (50, 86)), mano_b="abierta", brazo_a=((18, 30), (-14, 76)),
                                      torso=10, cabeza_baja=14, cabeza_ladeo=12)
    hunde = abraza.con(torso=17, cabeza_baja=22, cabeza_ladeo=18)
    mi = Actor(MILES_TRAJE, abraza, Vista(giro=30), LLORA, (0.6, 0.8), borde="#d0a0ff", luz=1, parpadeos=(),
               claves=[(0.6, {}), (1.9, {"pose": hunde, "expresion": PENA_CERRADA})])
    descansa = POSES["de_rodillas"].con(brazo_a=((8, 16), (-6, 40)), brazo_b=((10, 8), (-8, 30)), torso=-14,
                                        cabeza_ladeo=-24, cabeza_baja=-4)
    ph = Actor(PHIN_TRAJE, descansa, Vista(giro=-16), CERRADOS, borde="#d0a0ff", luz=1, parpadeos=(), fase=0.8)
    enc_m = Encuadre(350, suelo, 1.28)
    enc_p = Encuadre(610, suelo + 10, 1.16)
    # el brazo de Miles la rodea por delante
    hx, hy = punto(mi, enc_m, "pecho")
    px, py = punto(ph, enc_p, "pecho")
    hombro = (hx + 70, hy - 40)
    codo = ((hombro[0] + px) / 2 + 20, py + 110)
    mano = (px + 95, py + 20)
    brazo = escribir([union([(hombro, 38, codo, 30), (codo, 30, mano, 22)], NEGRO, 8)])
    brazo += p_(f"M {f(hombro[0])} {f(hombro[1])} L {f(codo[0])} {f(codo[1])} L {f(mano[0])} {f(mano[1])}",
                borde=8, color=ROJO_M) + circ(mano[0] + 6, mano[1] - 4, 30, "#2b2844", 8)
    brazo = vaiven(brazo, 0, 5, 2.6)
    masc = mascara_tinker(0, 0, 0.95, 0)
    cae = (mueve(en(790, 1180, f'<g>{transforma("rotate", [0, 1.0, 1.25, 1.45], ["-70", "22", "-6", "10"], dur, SUAVE)}{masc}</g>'),
                 [0, 0.1, 1.0, 1.2, 1.38], ["30 -640", "30 -620", "0 0", "0 -34", "0 0"], dur,
                 ["0.4 0 0.6 1", "0.5 0 0.9 0.6", LLEGA, ARRANCA]))
    huella = aparece(f'<ellipse cx="790" cy="1222" rx="140" ry="22" fill="#5a66a0" opacity="0.55"/>', 1.0, 0.2)
    montones = forma("M -100 1230 Q 120 1150 330 1210 Q 520 1150 700 1228 Q 880 1200 1120 1240 V 1600 H -100 Z", NIEVE, 7)
    return Plano(uid, dur, capas(fondo, medio), actores=[(ph, enc_p), (mi, enc_m)],
                 delante=brazo + montones + huella + cae,
                 atmosfera=nieve(18, 110, 12, vel=110), vineta=0.66, foco=(500, 800), t_foto=2.6)


def S019():
    """Americano en contrapicado: Miles, de pie en la azotea con el traje, se lleva el puño al pecho."""
    uid, dur = "S019", DUR["S019"]
    fondo, medio = skyline(uid, 1080, 63)
    medio += deposito(850, 1010, 1.2) + luces(X0, 430, 520, 380, 8, 60, 12) + cornisa(1300)
    base = POSES["de_pie"].con(brazo_a=((18, 0), (12, 6)), mano_a="sujeta", brazo_b=((14, 4), (8, 8)), mano_b="puno",
                               pierna_a=((11, 0), (8, 0)), pierna_b=((11, 0), (8, 0)), cabeza_baja=14)
    jura = base.con(brazo_b=((24, 34), (-66, 96)), cabeza_baja=-6, cabeza_ladeo=-6)
    mi = Actor(MILES_TRAJE, base, Vista(giro=-14, picado=-9), "tristeza", (0, 0.6), borde="#ffd070", luz=1,
               parpadeos=(0.8, 3.3), claves=[(0.5, {}), (1.6, {"pose": jura, "expresion": "determinacion", "mirada": (0, 0)})])
    enc = poner(mi, 480, 610, 1.35)
    ax, ay = punto(mi, enc, "mano_a")
    masc = vaiven(mascara_miles(ax - 8, ay + 76, 0.72, 10), 0, 6, 2.6)
    return Plano(uid, dur, capas(fondo, medio), actores=[(mi, enc), (masc, None)],
                 delante=aparece(chispas_mano(uid, mi, enc, "mano_b", 41, dur, None, 80), 1.6, 0.2),
                 atmosfera=nieve(19, 100, 10), vineta=0.5, foco=(480, 650), t_foto=2.6)


def S020():
    """Cierre en la azotea: Miles con los suyos, la máscara de Phin en la mano y su recuerdo en el cielo."""
    uid, dur = "S020", DUR["S020"]
    fondo, medio = skyline(uid, 930, 74)
    cab = escribir([G(cara.pelo_detras(PHIN, -0.25), cara.cabeza(PHIN, -0.25, TIERNA, (-0.6, 0.4), uid + "pn", 6, 1, None, 0, -0.25))])
    recuerdo = atm.brillo(uid + "rec", 700, 540, 280, 290, VIOLETA, 0.95) + en(700, 550, cab, 1.0)
    medio += opaco(mueve(recuerdo, [0, dur], ["0 36", "0 -16"], dur, SUAVE), [0, 0.3, 1.8], [0, 0, 0.7], dur)
    medio += cornisa(1190)
    pm = POSES["de_pie"].con(brazo_b=((26, 40), (-10, 96)), mano_b="sujeta", cabeza_baja=18, cabeza_ladeo=6)
    alza = pm.con(cabeza_baja=-8, cabeza_ladeo=-6, cabeza_giro=24)
    mi = Actor(MILES_TRAJE, pm, Vista(giro=12), "tristeza", (0.2, 0.8), borde="#ffd070", luz=1, parpadeos=(1.1, 3.2),
               claves=[(0.8, {}), (1.9, {"pose": alza, "expresion": TIERNA, "mirada": (0.7, -0.5)})])
    pr = POSES["de_pie"].con(brazo_b=((62, 30), (76, 36)), mano_b="abierta", cabeza_ladeo=8)
    rio = Actor(RIO, pr, Vista(giro=24), TIERNA, (0.8, 0.2), borde="#ffd070", luz=1, parpadeos=(2.0,), fase=0.9,
                claves=[(1.5, {}), (2.6, {"pose": pr.con(cabeza_ladeo=15)})])
    enc_r = Encuadre(295, 1225, 1.0)
    enc_m = Encuadre(505, 1225, 1.0)
    bx, by = punto(mi, enc_m, "mano_b")
    masc = vaiven(mascara_tinker(bx + 4, by - 16, 0.62, -10), 0, 5, 2.6)
    return Plano(uid, dur, capas(fondo, medio), actores=[(rio, enc_r), (mi, enc_m), (masc, None)],
                 atmosfera=nieve(20, 110, 11, vel=150),
                 rotulos=[rotulo("¿Y TÚ?", 310, 100, caja=ORO, t=1.7)],
                 vineta=0.55, foco=(500, 750), t_foto=3.2)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

def _lamina(cuerpo, color, sombras, y=1280):
    suelos = "".join(f'<ellipse cx="{x}" cy="{y + 8}" rx="{rx}" ry="28" fill="#05040f" opacity="0.18"/>'
                     for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" '
            f'height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{color}"/>{suelos}{cuerpo}</svg>')


def hoja_personaje(nombre):
    pie = POSES["de_pie"]
    uid = "hoja" + nombre
    dos = {
        "miles": ((MILES, pie, SONRISA, "MILES", "#b8232f"),
                  (SPIDEY_MILES, POSES["decidido"], "determinacion", "SPIDER-MAN", "#1c1b2e")),
        "peter": ((PETER, pie, SONRISA, "PETER", "#1c2746"), (SPIDEY, POSES["decidido"], "determinacion", "SPIDER-MAN", ROJO)),
        "phin": ((PHIN, pie, SONRISA, "PHIN", "#2a5a52"), (PHIN_LIDER, POSES["decidido"], "determinacion", "LA LÍDER", "#6b2fa8")),
    }
    if nombre in dos:
        cuerpo = ""
        for i, ((p, pose, expr, rotulo_, color), x) in enumerate(zip(dos[nombre], (285, 740))):
            cuerpo += fijo(p, pose, x, 1280, 1.1, uid + str(i), 10 - 20 * i, expr)
            cuerpo += texto(x, 1400, rotulo_, 50, color)
        return _lamina(cuerpo, "#eef0f4", ((285, 180), (740, 180)))
    p, pose, expr, t = {"roxxon": (ROXXON, POSES["brazos_cruzados"], FALSA, "ROXXON"),
                        "madre": (RIO, pie.con(brazo_b=((14, 20), (-30, 90))), TIERNA, "RIO MORALES")}[nombre]
    cuerpo = fijo(p, pose, 512, 1290, 1.4, uid, 8, expr) + texto(512, 1400, t, 56, "#1c2746")
    return _lamina(cuerpo, "#eef0f4", ((512, 250),), 1290)


HOJAS = ("miles", "peter", "phin", "roxxon", "madre")


def main(argv):
    raros = [a for a in argv if a not in PLANOS and a not in HOJAS and a != "hoja"]
    if raros:
        sys.exit(f"No conozco: {' '.join(raros)}")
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
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=400)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
