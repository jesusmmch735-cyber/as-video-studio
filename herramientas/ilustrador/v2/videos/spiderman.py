"""
«Marvel's Spider-Man: el villano era su jefe»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/spiderman.py                # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/spiderman.py S003 may hoja  # algo suelto

Salida: data/ilustraciones/spider_man_la_historia_de_otto/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Nueva York va en rojo y azul (Spider-Man); el Doctor Octopus, en verde y oro.
"""
import json
import math
import random
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, suave, escribir,  # noqa: E402
                     transforma, anima, ciclo, ciclo_attr, union, LLEGA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "spider_man_la_historia_de_otto"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-29" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, X1 = esc.X0, esc.X1

ROJO = "#d42a36"
AZUL = "#2547a8"
ORO = "#e0ac34"
VERDE = "#58d67a"


# ================================================================ reparto

PETER = Personaje("peter", piel="#f0c4a2", pelo=("revuelto", "#6b4128"), ojos="#5a3a24",
                  superior="sudadera", color="#4a6ea8", interior="#e8e4da", pantalon="#33415c",
                  zapatos="#8d2f36", mandibula="fina", corpulencia=0.94)
SPIDEY = Personaje("spidey", piel=ROJO, pelo=("calvo", ROJO), superior="spider", color=ROJO,
                   pantalon=AZUL, zapatos=ROJO, mandibula="fina", corpulencia=0.96, accesorios=("mascara",))
# Peter con el traje puesto y la máscara quitada
PETER_TRAJE = SPIDEY.con(nombre="peter_traje", piel=PETER.piel, pelo=PETER.pelo, ojos=PETER.ojos,
                         accesorios=())
OTTO = Personaje("otto", piel="#e8bd9a", pelo=("despeinado", "#5a3b26"), ojos="#4d5a3a",
                 superior="abrigo", color="#e9ebf0", interior="#6f8f77", pantalon="#4a4440",
                 zapatos="#2a1d16", mandibula="redonda", corpulencia=1.08,
                 accesorios=("gafas_redondas", "bata"))
OCK = OTTO.con(nombre="ock", color="#2f5a3a", interior="#1d3326", pantalon="#263328",
               zapatos="#15130d", accesorios=("gafas_verdes", "arnes"))
MAY = Personaje("may", piel="#f2c9ae", pelo=("mono", "#e9e7ea"), ojos="#4a6a86", superior="abrigo",
                color="#a86f9c", interior="#f3efe6", pantalon="#6a5a78", zapatos="#4a3038",
                mandibula="redonda", corpulencia=0.9, accesorios=("arrugas", "pestanas"))
MAY_ENFERMA = MAY.con(piel="#d9c3ae")
NORMAN = Personaje("norman", piel="#e6b595", pelo=("engominado", "#b9bcc4"), ojos="#3f6a5a",
                   superior="traje", color="#23283c", interior="#f0f1f4", corbata="#a8202c",
                   pantalon="#1d2132", zapatos="#0f0e14", mandibula="cuadrada", corpulencia=1.12,
                   accesorios=("arrugas",))
PACIENTE = Personaje("paciente", piel="#a86c48", pelo=("rizos", "#231712"), superior="camiseta",
                     color="#e0743a", pantalon="#34466a", zapatos="#e9e9ee", mandibula="redonda",
                     corpulencia=0.94, accesorios=("protesis",))
NINA = PACIENTE.con(piel="#eab896", pelo=("melena", "#8a4a24"), color="#3f9a8a", accesorios=())

SONRISA = replace(cara.EXPRESIONES["feliz"], boca_abajo=18, boca_ancho=34)
TIERNA = replace(cara.EXPRESIONES["feliz"], parpado=0.34, boca_abajo=8, boca_arriba=0, boca_ancho=26,
                 dientes=0, comisura_a=-8, comisura_b=-8, ceja_int=-14, ceja_ext=2, lagrima=1)
ENFERMA = replace(cara.EXPRESIONES["tristeza"], parpado=0.5, boca_abajo=10, boca_ancho=20, lagrima=0, sudor=1)
LLORA = replace(cara.EXPRESIONES["tristeza"], parpado=0.4, apretados=1, dientes=0.6, boca_abajo=8,
                boca_ancho=30, ceno=0.5)
ARROGANTE = replace(cara.EXPRESIONES["desprecio"], comisura_b=-18, parpado=0.48, boca_ancho=34,
                    boca_abajo=10, dientes=0.8, apretados=1)
OBSESION = replace(cara.EXPRESIONES["furia"], pupila=0.55, parpado=0.06, ceja_int=26)


# ---------------------------------------------------------------- rasgos que la librería no trae

cara._PELOS.update({"revuelto": (17, -62, 8), "despeinado": (13, -74, 14), "mono": (15, -64, 14)})

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_cabeza_base = cara.cabeza
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna


def pelo_delante(p, psi, o):
    base = _pelo_delante_base(p, psi, o)
    estilo, color = p.pelo
    s = math.sin(psi)
    ver = 1 if math.cos(psi) > -0.2 else 0

    def forma(pts, t=0.45):
        return N("path", d=suave([(x + 34 * s * k, y) for x, y, k in pts], tension=t), fill=color,
                 stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round", opacity=ver)

    if estilo == "revuelto":
        copete = forma([(-88, -80, .3), (-96, -122, .2), (-58, -112, .3), (-52, -148, .4), (-14, -122, .5),
                        (14, -156, .5), (32, -122, .6), (78, -140, .4), (70, -110, .5), (108, -100, .3),
                        (84, -70, .4), (50, -84, .7), (30, -48, 1), (16, -78, .9), (-12, -46, 1),
                        (-24, -78, .9), (-60, -56, .8), (-58, -86, .6)], 0.3)
        luz = N("path", d=f"M {f(-40 + 30 * s)} -112 Q {f(30 * s)} -128 {f(40 + 30 * s)} -108", fill="none",
                stroke=claro(color, 0.32), stroke_width=o, stroke_linecap="round", opacity=ver)
        return G(base, copete, luz)
    if estilo == "despeinado":
        mechas = [forma([(lado * 74, -96, 0), (lado * 128, -92, 0), (lado * 104, -70, 0), (lado * 134, -40, 0),
                         (lado * 102, -34, 0), (lado * 118, 0, 0), (lado * 88, -22, 0), (lado * 80, -60, 0)], 0.25)
                  for lado in (-1, 1)]
        alto = forma([(-70, -94, .3), (-60, -138, .3), (-28, -112, .4), (4, -140, .5), (20, -110, .6),
                      (60, -128, .4), (58, -94, .5), (20, -86, .7), (-30, -88, .6)], 0.3)
        return G(base, *mechas, alto)
    if estilo == "mono":
        onda = forma([(-84, -66, .3), (-40, -108, .4), (30, -110, .5), (86, -68, .3), (50, -72, .7),
                      (8, -82, .9), (-6, -56, 1), (-30, -74, .8)], 0.7)
        return G(base, onda)
    return base


def pelo_detras(p, psi):
    estilo, color = p.pelo
    s = math.sin(psi)
    if estilo == "mono":
        x = -52 * s
        return G(N("circle", cx=x, cy=-118, r=50, fill=oscuro(color, 0.08), stroke=TINTA, stroke_width=7),
                 N("path", d=f"M {f(x - 30)} -128 Q {f(x)} -156 {f(x + 32)} -128 M {f(x - 20)} -112 "
                             f"Q {f(x)} -134 {f(x + 22)} -112", fill="none", stroke=oscuro(color, 0.3),
                   stroke_width=5, stroke_linecap="round"))
    if "mascara" in p.accesorios:
        return G()
    return _pelo_detras_base(p, psi)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s = math.sin(psi)
    extra = []
    if "arrugas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 30 * k
            extra.append(N("path", d=f"M {f(xo)} -10 l {f(lado * 13 * k)} -6 M {f(xo)} 2 l {f(lado * 13 * k)} 3 "
                                     f"M {f(x - 18 * k)} 24 q {f(18 * k)} 8 {f(36 * k)} 0",
                           fill="none", stroke=oscuro(p.piel, 0.36), stroke_width=o * 0.55,
                           stroke_linecap="round", opacity=vis * 0.8))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 25 * k
            extra.append(N("path", d=f"M {f(xo - lado * 3)} -16 l {f(lado * 11)} -7", fill="none", stroke=TINTA,
                           stroke_width=o * 0.8, stroke_linecap="round", opacity=vis))
    if "gafas_redondas" in ac or "gafas_verdes" in ac:
        verde = "gafas_verdes" in ac
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi)
            extra.append(N("ellipse", cx=x, cy=-6, rx=36 * k, ry=35, fill="#6dff8a" if verde else "#d5ecff",
                           fill_opacity=0.62 if verde else 0.14, stroke="#8a6a1c" if verde else TINTA,
                           stroke_width=o * (2.2 if verde else 1.25), opacity=vis))
            extra.append(N("path", d=f"M {f(x - 22 * k)} -20 q {f(10 * k)} -14 {f(24 * k)} -13", fill="none",
                           stroke="#ffffff", stroke_width=o * 1.1, stroke_linecap="round", opacity=vis * 0.9))
        x = 80 * s
        extra.append(N("path", d=f"M {f(x - 9)} -12 Q {f(x)} -22 {f(x + 9)} -12", fill="none", stroke=TINTA,
                       stroke_width=o * 1.2))
    return G(_accesorios_base(p, psi, o), *extra)


def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    """Con «mascara», la capucha roja con telaraña y los ojos blancos que se entornan."""
    if "mascara" not in p.accesorios:
        return _cabeza_base(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)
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
        ojos.append(N("path", d=d, fill="#fbfdff", stroke="#0b0a16", stroke_width=o * 2.6,
                      stroke_linejoin="round", opacity=vis))
    return G(
        N("path", d=sil, fill=p.color),
        N("clipPath", [N("path", d=sil)], id=cid),
        G(N("path", d=red, fill="none", stroke="#5e0d18", stroke_width=o * 0.55),
          N("path", d=f"M {f(-luz * 58)} -130 C {f(-luz * 14)} -50 {f(-luz * 29)} 60 {f(luz * 23)} 130 "
                      f"L {f(-luz * 180)} 130 L {f(-luz * 180)} -130 Z", fill="#4a0a18", opacity=0.35),
          clip_path=f"url(#{cid})"),
        N("path", d=sil, fill="none", stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
        *ojos)


def _torso(esq, uid, o, luz):
    p, ac = esq.p, esq.p.accesorios
    visto = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
    if p.superior == "spider":
        d = rig._silueta_torso(esq)
        cid = f"{uid}t"
        centro = [(196, -0.7), (188, 0), (196, 0.7), (150, 0.85), (96, 0.5), (40, 0.45), (20, 0),
                  (40, -0.45), (96, -0.5), (150, -0.85)]
        pts = [rig._punto_torso(esq, h, lat, 1.02)[0] for h, lat in centro]
        red = [rig._trazo(esq, [(194, 0), (20, 0)], "#5e0d18", o * 0.55)]
        for lat in (-0.42, 0.42):
            red.append(rig._trazo(esq, [(192, lat), (30, lat * 0.6)], "#5e0d18", o * 0.55))
        for h in (170, 118, 74, 40):
            red.append(rig._trazo(esq, [(h, -0.6), (h - 14, -0.3), (h, 0), (h - 14, 0.3), (h, 0.6)],
                                  "#5e0d18", o * 0.55))
        arana = []
        for s in (-1, 1):
            for pata in ([(122, 0), (158, s * .42), (188, s * .55)], [(116, 0), (130, s * .7), (158, s * .98)],
                         [(102, 0), (92, s * .72), (60, s * .9)], [(96, 0), (70, s * .42), (30, s * .52)]):
                arana.append(rig._trazo(esq, pata, "#ffffff", o * 2.1))
        arana.append(rig._forma(esq, [(146, 0), (132, .15), (112, .09), (90, .2), (66, 0), (90, -.2),
                                      (112, -.09), (132, -.15)], "#ffffff", o * 0.6))
        return G(N("path", d=d, fill=p.pantalon, stroke=TINTA, stroke_width=2 * o, stroke_linejoin="round"),
                 N("path", d=d, fill=p.pantalon),
                 N("clipPath", [N("path", d=d)], id=cid),
                 G(N("path", d=suave(pts, tension=0.6), fill=p.color, stroke=TINTA, stroke_width=o * 0.8),
                   rig._trazo(esq, [(22, -1.6), (16, 0), (22, 1.6)], p.color, 22), *red, *arana,
                   clip_path=f"url(#{cid})"))
    base = _torso_base(esq, uid, o, luz)
    capas = [base]
    anc = p.corpulencia

    def forma(pts, fill, z=50, borde=0.7, op=visto):
        q = [esq.xy(esq._torso((x * anc, y, z))) for x, y in pts]
        capas.append(N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=fill,
                       stroke=TINTA, stroke_width=o * borde, stroke_linejoin="round", opacity=op))

    if "bata" in ac:
        for lado in (-1, 1):
            forma([(lado * 14, 16), (lado * 66, 16), (lado * 88, -130), (lado * 18, -136)], p.color, 46, 1.1, 1)
        forma([(26, 120), (52, 120), (52, 92), (26, 92)], "#d5dae4", 56, 0.5)
        for x, c in ((32, "#d42a36"), (44, "#2547a8")):
            forma([(x - 3, 136), (x + 3, 136), (x + 3, 110), (x - 3, 110)], c, 60, 0.3)
    if "arnes" in ac:
        for lado in (-1, 1):
            forma([(lado * 60, 178), (lado * 36, 182), (-lado * 44, 30), (-lado * 68, 36)], "#c8912a", 52, 0.8, 1)
        forma([(0, 134), (30, 106), (0, 78), (-30, 106)], ORO, 60, 1.0)
        forma([(0, 120), (14, 106), (0, 92), (-14, 106)], "#8dffa0", 64, 0.6)
        forma([(-66, 26), (66, 26), (64, 0), (-64, 0)], "#8a641c", 50, 0.8, 1)
    return G(*capas)


def _pierna(esq, n, o, luz):
    base = _pierna_base(esq, n, o, luz)
    if esq.p.superior != "spider":
        return base
    c, rod, t = (esq.proy(q) for q in esq.piernas3[n])
    anc = 0.55 + 0.45 * esq.p.corpulencia
    medio = ((rod[0] + t[0]) / 2, (rod[1] + t[1]) / 2)
    bota = union([(medio, 25 * anc * rod[2], (t[0], t[1]), 20 * anc * t[2])], esq.p.zapatos, o * 0.8)
    return G(base.hijos[0], bota, base.hijos[1])


def _brazo(esq, n, o, luz):
    if not ("protesis" in esq.p.accesorios and n == "b"):
        return _brazo_base(esq, n, o, luz)
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    ang = math.atan2(M[1] - C[1], M[0] - C[0])
    piezas = [union([(H_, 24, C, 19)], esq.p.color, o),
              union([(C, 20, M, 16)], ORO, o),
              N("path", d=f"M {f(C[0])} {f(C[1])} L {f(M[0])} {f(M[1])}", fill="none", stroke="#8a641c",
                stroke_width=6, stroke_dasharray="4 18")]
    for q, rad in ((C, 19), (M, 15)):
        piezas.append(N("circle", cx=q[0], cy=q[1], r=rad, fill="#b9c2d0", stroke=TINTA, stroke_width=o))
        piezas.append(N("circle", cx=q[0], cy=q[1], r=rad * 0.38, fill="#8dffa0"))
    for da in (-0.75, 0, 0.75):
        a = ang + da
        k = (M[0] + 34 * math.cos(a), M[1] + 34 * math.sin(a))
        t = (M[0] + 58 * math.cos(ang + da * 0.35), M[1] + 58 * math.sin(ang + da * 0.35))
        d = f"M {f(M[0])} {f(M[1])} L {f(k[0])} {f(k[1])} L {f(t[0])} {f(t[1])}"
        for color, ancho in ((TINTA, 20), (ORO, 11)):
            piezas.append(N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
                            stroke_linejoin="round"))
    return G(*piezas)


cara._accesorios = _accesorios
cara.pelo_delante = pelo_delante
cara.pelo_detras = pelo_detras
cara.cabeza = cabeza
rig._torso = _torso
rig._pierna = _pierna
rig._brazo = _brazo


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def escala_en(x, y, contenido, tiempos, valores, dur, curvas=LLEGA):
    """Escala animada alrededor de (x, y)."""
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{transforma("scale", tiempos, valores, dur, curvas)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{contenido}</g></g></g>')


def mueve(contenido, tiempos, valores, dur, curvas=LLEGA):
    return g(contenido, transforma("translate", tiempos, valores, dur, curvas))


def vaiven(contenido, dx=5, dy=7, periodo=2.0, fase=0.0):
    return g(contenido, ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0"], periodo, fase))


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.75, dur=0.4):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, ancho=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    a = f' textLength="{ancho}" lengthAdjust="spacingAndGlyphs"' if ancho else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="Arial Black, Arial" font-weight="900" '
            f'font-size="{tam}" fill="{color}"{b}{a}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1, respira=False):
    """Personaje sin gesto: figurantes, retratos y siluetas."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    return en(x, y, escribir([rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)]), s)


def teñir(contenido, color, uid, borde="", grosor=7):
    """Silueta plana de un color, con un filo de luz opcional alrededor."""
    v = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    matriz = " ".join(f"0 0 0 0 {c:.3f}" for c in v) + " 0 0 0 1 0"
    filo = ""
    if borde:
        filo = (f'<feMorphology in="SourceAlpha" operator="dilate" radius="{grosor}" result="d"/>'
                f'<feFlood flood-color="{borde}"/><feComposite in2="d" operator="in" result="b"/>'
                f'<feMerge><feMergeNode in="b"/><feMergeNode in="s"/></feMerge>')
    return (f'<defs><filter id="{uid}sil" x="-40%" y="-40%" width="180%" height="180%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{matriz}" result="s"/>{filo}'
            f'</filter></defs><g filter="url(#{uid}sil)">{contenido}</g>')


def union_svg(formas, color):
    return escribir([union(formas, color, 8)])


def forma(d, fill, borde=8, op=1, extra=""):
    return p_(d, fill, borde, TINTA, op, extra)


# ---------------------------------------------------------------- brazos mecánicos

def pinza(s, fase=0.0, color=ORO):
    """Pinza de tres dedos que mira hacia +x, con el origen en la muñeca."""
    out = ""
    for lado in (-1, 1, 0):
        d = (f"M 0 {lado * 14} Q 34 {lado * 52} 66 {lado * 16}" if lado else "M 6 0 L 50 0")
        dedo = p_(d, borde=26, color=TINTA) + p_(d, borde=14, color=color if lado else oscuro(color, 0.3))
        if lado:
            dedo = g(dedo, ciclo("rotate", ["0 0 0", f"{lado * 14} 0 0", "0 0 0"], 1.1, fase))
        out += dedo
    out += circ(0, 0, 25, "#b98a22", 7) + circ(2, 0, 10, "#8dffa0", 4)
    return en(0, 0, out, s)


def brazo_mec(puntos, s=1.0, dur=4.0, amp=(22, 26), periodo=2.2, fase=0.0, color=ORO, nace=None,
              cae=None):
    """
    Un tentáculo articulado: `puntos` = base, control 1, control 2 y punta.
    Ondea solo; `nace`=(t0, t1) lo despliega desde la base y `cae`=(t0, t1,
    puntos) lo desploma hasta la forma nueva.
    """
    p0, c1, c2, fin = puntos

    def camino(a, b, c, d):
        return f"M {f(a[0])} {f(a[1])} C {f(b[0])} {f(b[1])} {f(c[0])} {f(c[1])} {f(d[0])} {f(d[1])}"

    def mas(q, k=1.0):
        return (q[0] + amp[0] * k, q[1] + amp[1] * k)

    if cae:
        t0, t1, fin_pts = cae
        ds = [camino(*puntos), camino(*puntos), camino(*fin_pts)]
        anim = anima("d", [0, t0, t1], ds, dur, "0.55 0 0.85 0.4")
        d0 = ds[0]
        q, c = fin_pts[3], fin_pts[2]
        a0 = math.degrees(math.atan2(fin[1] - c2[1], fin[0] - c2[0]))
        a1 = math.degrees(math.atan2(q[1] - c[1], q[0] - c[0]))
        pos = transforma("translate", [0, t0, t1], [f"{f(fin[0])} {f(fin[1])}"] * 2 + [f"{f(q[0])} {f(q[1])}"],
                         dur, "0.55 0 0.85 0.4")
        rot = transforma("rotate", [0, t0, t1], [f(a0), f(a0), f(a1)], dur, "0.55 0 0.85 0.4")
    else:
        d0 = camino(*puntos)
        anim = ciclo_attr("d", [d0, camino(p0, c1, mas(c2, 1.3), mas(fin)), d0], periodo, fase)
        pos = ciclo("translate", [f"{f(fin[0])} {f(fin[1])}", f"{f(mas(fin)[0])} {f(mas(fin)[1])}",
                                  f"{f(fin[0])} {f(fin[1])}"], periodo, fase)
        a = [math.degrees(math.atan2(y[1] - x[1], y[0] - x[0])) for x, y in ((c2, fin), (mas(c2, 1.3), mas(fin)))]
        if a[1] - a[0] > 180:
            a[1] -= 360
        elif a[0] - a[1] > 180:
            a[1] += 360
        rot = ciclo("rotate", [f(a[0]), f(a[1]), f(a[0])], periodo, fase)
    out = ""
    for tono, ancho, mas_attr in ((TINTA, 52, ""), (color, 36, ""), (oscuro(color, 0.45), 36, ' stroke-dasharray="6 26"'),
                                  (claro(color, 0.45), 8, "")):
        cap = "butt" if mas_attr else "round"
        out += (f'<path d="{d0}" fill="none" stroke="{tono}" stroke-width="{f(ancho * s)}" '
                f'stroke-linecap="{cap}"{mas_attr}>{anim}</path>')
    out += f'<g>{pos}<g>{rot}{pinza(s, fase, color)}</g></g>'
    if nace:
        t0, t1 = nace
        out = escala_en(p0[0], p0[1], out, [0, t0, t1], ["0.05 0.05", "0.05 0.05", "1 1"], dur)
    return out


def cuatro_brazos(x, y, puntas, dur, s=1.0, nace=None, fase=0.0, color=ORO, cae=None):
    """Los cuatro brazos del Doctor Octopus desde la espalda en (x, y). `puntas`: [(c1, c2, fin)] relativos."""
    out = ""
    for i, pts in enumerate(puntas):
        abs_ = [(x, y)] + [(x + a * s, y + b * s) for a, b in pts]
        lado = -1 if pts[2][0] < 0 else 1
        caida = None
        if cae:
            t0, t1, destino = cae
            caida = (t0, t1, [(x, y)] + [(x + a * s, y + b * s) for a, b in destino[i]])
        out += brazo_mec(abs_, s, dur, (lado * 20, 28 if i % 2 else -24), 2.0 + i * 0.23, fase + i * 0.5,
                         color, (nace[0] + i * 0.08, nace[1] + i * 0.08) if nace else None, caida)
    return out


ABANICO = [((-190, -120), (-330, -340), (-300, -110)), ((190, -120), (330, -340), (300, -110)),
           ((-260, 40), (-280, 220), (-380, 130)), ((260, 40), (280, 220), (380, 130))]


def espalda(actor, enc, h=130):
    """Punto del arnés en píxeles del lienzo."""
    esq = actor.esqueleto()
    return enc.punto(esq.xy(esq._torso((0, h, -40))))


# ---------------------------------------------------------------- objetos

def mascara_suelta(x, y, s, giro=0):
    """La máscara en la mano: el mismo dibujo de la cabeza."""
    arbol = cabeza(SPIDEY, 0, "neutral", (0, 0), f"masc{int(x)}", 6)
    return en(x, y, escribir([arbol]), s, giro)


def vial(uid, x, y, s=1.0, color="#4ad8ff", giro=0):
    cuerpo = (forma("M -46 -120 L 46 -120 L 46 96 Q 46 140 0 140 Q -46 140 -46 96 Z", "#dff4ff", 10, 0.55)
              + forma("M -34 -30 Q -12 -46 0 -34 Q 18 -20 34 -32 L 34 96 Q 34 126 0 126 Q -34 126 -34 96 Z", color, 0)
              + forma("M -58 -170 L 58 -170 L 58 -120 L -58 -120 Z", "#8b94a8", 10)
              + p_("M -26 -100 V 86", borde=10, color="#ffffff", op=0.8))
    for i, (bx, p) in enumerate(((-12, 1.4), (14, 1.1), (0, 1.8))):
        cuerpo += (f'<circle cx="{bx}" cy="100" r="{7 + i * 2}" fill="#ffffff" opacity="0.8">'
                   f'<animate attributeName="cy" dur="{p}s" repeatCount="indefinite" values="110;-20"/>'
                   f'<animate attributeName="opacity" dur="{p}s" repeatCount="indefinite" values="0;0.9;0"/></circle>')
    return atm.brillo(uid + "vb", x, y, 230 * s, 260 * s, color, 0.8) + en(x, y, cuerpo, s, giro)


def virus(x, y, rad, t=1.6, fase=0.0):
    out = ""
    for i in range(10):
        a = i * math.pi / 5
        px, py = rad * 1.55 * math.cos(a), rad * 1.55 * math.sin(a)
        out += p_(f"M 0 0 L {f(px)} {f(py)}", borde=rad * 0.2, color="#2f8a3c") + circ(px, py, rad * 0.2, "#b8ff6a")
    out += circ(0, 0, rad, "#6fe04a", rad * 0.14) + circ(-rad * 0.3, -rad * 0.3, rad * 0.24, "#d8ffb0")
    out += circ(rad * 0.3, rad * 0.25, rad * 0.16, "#2f8a3c")
    return f'<g transform="translate({f(x)} {f(y)})">{g(out, ciclo("rotate", ["0", "180", "360"], t * 4, fase))}</g>'


def billete(x, y, s, giro):
    return en(x, y, r(-64, -32, 128, 64, "#8fca7a", 7, 8) + circ(0, 0, 20, "#d8f0c4", 4)
              + texto(0, 11, "$", 32, "#2c6b3a"), s, giro)


def billetes(semilla, x, y, n, dur, abre=420, sube=330):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        dx, dy = rnd.uniform(-abre, abre), rnd.uniform(-sube, 420)
        b = billete(0, 0, rnd.uniform(0.6, 1.05), rnd.uniform(-60, 60))
        out += (f'<g transform="translate({f(x)} {f(y)})"><g>'
                f'{transforma("translate", [0, 0.05 + i * 0.05, 1.3 + i * 0.05], ["0 0", "0 0", f"{f(dx)} {f(dy)}"], dur, LLEGA)}'
                f'{vaiven(b, 14, 18, rnd.uniform(1.4, 2.2), rnd.random())}</g></g>')
    return out


def rayo(x0, y0, x1, y1, semilla, color="#fff27a", ancho=9):
    rnd = random.Random(semilla)
    ds = []
    for _ in range(3):
        d = f"M {f(x0)} {f(y0)} "
        for i in range(1, 5):
            t = i / 5
            d += f"L {f(x0 + (x1 - x0) * t + rnd.uniform(-34, 34))} {f(y0 + (y1 - y0) * t + rnd.uniform(-34, 34))} "
        ds.append(d + f"L {f(x1)} {f(y1)}")
    anim = (f'<animate attributeName="d" dur="0.36s" repeatCount="indefinite" calcMode="discrete" '
            f'values="{";".join(ds)}"/>')
    return (p_(ds[0], borde=ancho * 2.4, color="#e0a820", extra=anim)
            + p_(ds[0], borde=ancho, color=color, extra=anim))


def cartel(x, y, w, h, t, tam, fondo="#2b2f45", color="#f4f2ea", borde=9):
    return r(x - w / 2, y - h / 2, w, h, fondo, borde, 10) + texto(x, y + tam * 0.36, t, tam, color)


def cama(y, color="#6f9ad0"):
    """Cabecero y almohada; la manta va aparte, por delante de quien está acostado."""
    return (r(150, y - 340, 724, 560, "#7a4a34", 10, 60) + r(186, y - 304, 652, 500, "#94603f", 6, 44)
            + forma(f"M 250 {y - 190} Q 512 {y - 262} 774 {y - 190} Q 830 {y - 40} 764 {y + 40} "
                    f"Q 512 {y + 4} 260 {y + 40} Q 194 {y - 40} 250 {y - 190} Z", "#eef0f6", 9))


def manta(y, color="#6f9ad0"):
    return (forma(f"M -60 {y + 70} Q 250 {y - 20} 512 {y + 40} Q 780 {y - 20} 1090 {y + 60} L 1090 {H + 90} "
                  f"L -60 {H + 90} Z", color, 10)
            + forma(f"M -60 {y + 70} Q 250 {y - 20} 512 {y + 40} Q 780 {y - 20} 1090 {y + 60} L 1090 {y + 140} "
                    f"Q 780 {y + 70} 512 {y + 122} Q 250 {y + 70} -60 {y + 150} Z", "#eef0f6", 8)
            + p_(f"M 160 {y + 190} Q 250 {y + 300} 200 {y + 430} M 860 {y + 170} Q 790 {y + 310} 850 {y + 440}",
                 borde=9, color=oscuro(color, 0.3)))


def mano_grande(x, y, ang, s, piel, manga, forma_="sujeta", espejo=1, largo=520):
    """Antebrazo y mano a tamaño de detalle, con la muñeca en (x, y)."""
    a = math.radians(ang)
    atras = (x - largo * math.cos(a), y - largo * math.sin(a))
    brazo = union([(atras, 52 * s, (x, y), 32 * s)], manga, 9)
    puno = union([((x - 30 * math.cos(a), y - 30 * math.sin(a)), 36 * s, (x, y), 35 * s)], oscuro(manga, 0.18), 7)
    mano = manos.mano(forma_, (x, y), a, espejo, s * 2.1, piel, 8, oscuro(piel, 0.25))
    return escribir([G(brazo, mano, puno)])


# ================================================================ escenarios

def cielo(uid, c1, c2, c3, hz):
    return (grad(uid, [(0, c1), (0.55, c2), (1, c3)]) + r(X0, -200, X1 - X0, hz + 220, f"url(#{uid})")
            + r(X0, hz + 18, X1 - X0, H + 200 - hz, c3))


def nueva_york(uid, hz=900, hora="ocaso", semilla=3, sol=(760, 620)):
    cols = {"dia": ("#2f6fd0", "#6fb4f0", "#ffd9b0", "#7a8ac8", "#4a5494"),
            "ocaso": ("#2a2a6e", "#c8476a", "#ffb45a", "#7a3f72", "#3c2456"),
            "noche": ("#070b24", "#16245c", "#4a3a86", "#232a5e", "#141838"),
            "oro": ("#3a62b0", "#f09a6a", "#ffe7a0", "#a8607a", "#5a3a6a")}[hora]
    fondo = cielo(uid + "c", cols[0], cols[1], cols[2], hz)
    if sol:
        luna = hora == "noche"
        fondo += (atm.brillo(uid + "s", sol[0], sol[1], 320, 300, "#cfd8ff" if luna else "#ffe08a", 0.7)
                  + circ(sol[0], sol[1], 72 if luna else 104, "#eef0e0" if luna else "#fff0b8"))
    fondo += esc.edificios(hz - 20, semilla, 200, 520, cols[3], "#ffe08a", 0.18, ancho=(60, 110))
    # la torre con aguja, que dice Nueva York
    for x, k in ((230, 1.0),):
        fondo += forma(f"M {x - 56} {hz} V {hz - 420 * k} H {x - 34} V {hz - 500 * k} H {x - 14} V {hz - 560 * k} "
                       f"L {x} {hz - 690 * k} L {x + 14} {hz - 560 * k} V {hz - 500 * k} H {x + 34} "
                       f"V {hz - 420 * k} H {x + 56} V {hz} Z", cols[3], 5)
        for yy in range(int(hz - 390), int(hz - 60), 34):
            fondo += p_(f"M {x - 36} {yy} h 72", borde=8, color="#ffe08a", op=0.55)
    medio = (esc.edificios(hz + 60, semilla + 9, 110, 320, cols[4], "#ffd070", 0.32, ancho=(110, 190), borde=5)
             + r(X0, hz + 60, X1 - X0, H - hz, oscuro(cols[4], 0.3), 6))
    return fondo, medio


def laboratorio(uid, hz=820, ruina=False):
    pared = "#2e3550" if ruina else "#3f8a86"
    suelo = "#23232f" if ruina else "#5a4a52"
    fondo = esc._habitacion(uid, hz, pared, suelo, oscuro(pared, 0.4))
    for x in range(-60, 1100, 180):
        fondo += p_(f"M {x} -100 V {hz + 160}", borde=6, color=oscuro(pared, 0.3), op=0.6)
    medio = ""
    # ventanal a la ciudad
    medio += esc._ventana_noche(uid, 640, hz - 540, 270, 300, 14)
    # pizarra con el plano de un brazo
    medio += (r(90, hz - 540, 360, 270, "#1d3a4a", 10, 12)
              + p_(f"M 130 {hz - 320} L 210 {hz - 430} L 300 {hz - 410} L 370 {hz - 480}", borde=10, color="#9fe8ff")
              + "".join(circ(x, y, 14, "#1d3a4a", 0, 1) + f'<circle cx="{x}" cy="{y}" r="14" fill="none" stroke="#9fe8ff" stroke-width="6"/>'
                        for x, y in ((210, hz - 430), (300, hz - 410), (370, hz - 480)))
              + texto(250, hz - 488, "v.4", 30, "#9fe8ff"))
    # estantería
    for i, y in enumerate((hz - 190, hz - 60)):
        medio += r(690, y, 280, 22, "#6a4a3a", 6)
        for k in range(4):
            x = 710 + k * 62
            if ruina and (k + i) % 3:
                continue
            medio += r(x, y - 60, 34, 60, ["#58d6a0", ORO, "#d8575f", "#7ac0ff"][(k + i) % 4], 6, 10)
    if ruina:
        medio += (p_(f"M 480 -100 L 500 {hz - 560} L 470 {hz - 520}", borde=8)
                  + p_(f"M {X0} {hz - 620} L 90 {hz - 560} L 60 {hz - 480} L 160 {hz - 420}", borde=5, color="#10101c"))
        for x, y, w in ((-10, hz + 60, 170), (60, hz - 70, 130), (850, hz + 90, 180)):
            medio += (r(x, y, w, 140, "#8a6a44", 8, 4) + p_(f"M {x} {y + 40} h {w}", borde=12, color="#c9a060"))
    else:
        medio += atm.brillo(uid + "l", 512, hz - 620, 460, 420, "#ffe6a0", 0.5)
        medio += forma(f"M 440 {hz - 600} Q 512 {hz - 700} 584 {hz - 600} Z", "#23303a", 8)
    return fondo, medio


def mesa(y, color="#8a5a3c"):
    return (r(-40, y, 1100, 56, color, 10, 8) + r(30, y + 56, 970, 500, oscuro(color, 0.3), 9)
            + p_(f"M 40 {y + 22} h 940", borde=6, color=claro(color, 0.2)))


def azotea(uid, hz=880):
    fondo, medio = nueva_york(uid, hz, "noche", 17, (190, 480))
    # la torre de la empresa, detrás
    medio += forma(f"M 640 {hz + 120} V {hz - 520} L 690 {hz - 580} H 890 L 940 {hz - 520} V {hz + 120} Z", "#24325a", 9)
    for yy in range(int(hz - 370), int(hz + 40), 44):
        medio += p_(f"M 668 {yy} H 912", borde=12, color="#58d6a0", op=0.5)
    medio += (atm.brillo(uid + "o", 790, hz - 450, 220, 90, VERDE, 0.7)
              + cartel(790, hz - 450, 260, 80, "OSCORP", 46, "#101c30", "#a8ffc4"))
    suelo = hz + 190
    medio += (r(X0, suelo, X1 - X0, H - suelo + 100, "#2c2e4a", 8) + p_(f"M {X0} {suelo} H {X1}", borde=12)
              + r(X0, suelo - 34, X1 - X0, 34, "#565a7c", 7))
    for x in range(0, 1100, 190):
        medio += p_(f"M {x} {suelo + 4} L {512 + (x - 512) * 2.2} {H + 90}", borde=5, color="#1d1e34")
    return fondo, medio


def habitacion_hospital(uid, hz=800, tono="#6f7fa8"):
    fondo = esc._habitacion(uid, hz, tono, "#4a4456", oscuro(tono, 0.35))
    medio = esc._ventana_noche(uid, 70, hz - 540, 240, 320, 8)
    medio += (p_(f"M 910 {hz + 220} V {hz - 470} h -60", borde=14) + r(826, hz - 462, 66, 110, "#cfeaff", 8, 16)
              + p_(f"M 858 {hz - 352} Q 870 {hz - 100} 790 {hz + 60}", borde=6, color="#cfeaff"))
    # monitor con el pulso
    pulso = f"M 760 {hz - 540} h 40 l 14 -36 l 18 66 l 14 -30 h 74"
    medio += (r(744, hz - 610, 200, 130, "#141c2c", 9, 16)
              + p_(pulso, borde=7, color="#6aff9a", extra='<animate attributeName="stroke-dashoffset" dur="1.4s" '
                   'repeatCount="indefinite" values="360;0"/>').replace('<path ', '<path stroke-dasharray="280 80" '))
    return fondo, medio


def capas(fm, frente=""):
    return esc.Capas(fm[0], fm[1], frente)


# ================================================================ planos

def S001():
    """Gancho: primer plano de Spider-Man y la sombra de Octopus cerrándose sobre él."""
    uid, dur = "S001", DUR["S001"]
    fondo = (cielo(uid + "c", "#0a2a22", "#1f7a46", "#d8b24a", 1200)
             + atm.brillo(uid + "h", 512, 520, 560, 620, "#c8ff9a", 0.55))
    sombra = teñir(fijo(OCK, POSES["brazos_cruzados"], 512, 1360, 1.7, uid + "o", 0, "desprecio"), "#0a1a18",
                   uid + "o", "#6dff8a", 6)
    gafas = "".join(atm.brillo(uid + f"g{x}", x, 318, 70, 50, "#9dff9a", 0.95) + circ(x, 318, 22, "#c8ffb8")
                    for x in (452, 574))
    medio = escala_en(512, 700, sombra + gafas, [0, 1.3], ["0.9 0.9", "1.06 1.06"], dur)
    brazos = cuatro_brazos(512, 800, [((-330, -330), (-520, -40), (-300, 120)), ((330, -330), (520, -40), (300, 120)),
                                      ((-400, 40), (-470, 520), (-250, 520)), ((400, 40), (470, 520), (250, 520))],
                           dur, 1.05, (0.0, 0.55))
    pose = POSES["decidido"].con(cabeza_baja=4)
    susto = pose.con(cabeza_ladeo=-9, torso=-5)
    sp = Actor(SPIDEY, pose, Vista(giro=-10), "determinacion", borde="#8dffa0", luz=1,
               claves=[(0.1, {}), (0.6, {"pose": susto, "expresion": "sorpresa"}),
                       (1.9, {}), (2.4, {"pose": pose, "expresion": "determinacion"})])
    enc = Encuadre(530, 2100, 2.14)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(brazos, None), (sp, enc)],
                 atmosfera=destello(0.05, "#d8ffc0", 0.5) + atm.polvo(1, 34, "#d8ff9a", 250, 1300, 0.8),
                 vineta=0.68, foco=(530, 800), t_foto=1.4)


def S002():
    """Medio: Peter con la máscara en la mano; detrás, él mismo columpiándose."""
    uid, dur = "S002", DUR["S002"]
    fondo, medio = nueva_york(uid, 940, "dia", 5, (800, 560))
    volador = fijo(SPIDEY, POSES["correr"].con(brazo_a=((150, 10), (172, 6)), mano_a="puno", torso=34),
                   0, 0, 0.36, uid + "v", 55, "determinacion")
    hilo = p_("M -40 -250 L -190 -760", borde=7, color="#f4f8ff")
    columpio = (transforma("translate", [0, 1.4, 3.2], ["1100 520", "900 660", "800 690"], dur, SUAVE))
    medio += g(hilo + volador, columpio)
    base = POSES["de_pie"].con(brazo_a=((14, 8), (10, 18)), mano_a="puno", brazo_b=((18, 20), (16, 40)),
                               mano_b="puno")
    alza = base.con(brazo_b=((30, 40), (128, 46)), cabeza_ladeo=-7)
    pe = Actor(PETER, base, Vista(giro=-14), "neutral", (-0.2, 0), borde="#ffd9a0",
               claves=[(0.15, {}), (0.8, {"pose": alza, "expresion": SONRISA, "mirada": (0, 0)})], parpadeos=(1.7, 3.4))
    enc = encuadrar("medio", pe.esqueleto(), x=420, ajuste=0.9, dy=150)
    esq = pe.esqueleto()
    mx, my = enc.punto(esq.marca("mano_b"))
    masc = mueve(mascara_suelta(mx + 6, my - 40, 0.68 * enc.s / 1.3, 10), [0, 0.15, 0.8],
                 ["-30 330", "-30 330", "0 0"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(pe, enc), (masc, None)],
                 atmosfera=atm.polvo(2, 26, "#fff0c0", 300, 1200, 0.7), vineta=0.42,
                 rotulos=[rotulo("PETER PARKER", 320, 72, caja=ROJO, t=0.35)],
                 foco=(420, 720), t_foto=1.7)


def S003():
    """Primer plano de Otto, afable, en su laboratorio; la placa lo nombra."""
    uid, dur = "S003", DUR["S003"]
    fm = laboratorio(uid, 880)
    placa = mueve(cartel(512, 330, 640, 112, "DR. OTTO OCTAVIUS", 50, "#c9972c", "#1d1606"), [0, 0.45],
                  ["0 -260", "0 0"], dur)
    pose = POSES["de_pie"].con(cabeza_ladeo=-8)
    otto = Actor(OTTO, pose, Vista(giro=12), "neutral", borde="#ffe6a0", luz=1, parpadeos=(1.2,),
                 claves=[(0.1, {}), (0.6, {"pose": pose.con(cabeza_ladeo=6, cabeza_baja=4), "expresion": SONRISA})])
    enc = encuadrar("primer", otto.esqueleto(), x=500, ajuste=0.84, dy=190)
    return Plano(uid, dur, capas((fm[0], fm[1] + placa)), actores=[(otto, enc)],
                 atmosfera=atm.polvo(3, 30, "#ffe9b0", 250, 1200, 0.7), vineta=0.55, foco=(500, 720), t_foto=1.5)


def brazo_protesico(uid):
    """El brazo sobre el banco: hombro, codo, antebrazo y una mano que prueba a cerrarse."""
    piezas = union_svg([((125, 915), 40, (195, 800), 33)], ORO) + union_svg([((195, 800), 34, (345, 880), 25)], ORO)
    piezas += p_("M 132 902 L 188 812 M 212 808 L 326 868", borde=10, color="#8a641c", extra="").replace(
        "<path ", '<path stroke-dasharray="6 22" ')
    for x, y, rad in ((125, 915, 34), (195, 800, 36), (345, 880, 27)):
        piezas += circ(x, y, rad, "#b9c2d0", 8) + circ(x, y, rad * 0.4, "#8dffa0", 4)
    dedos = ""
    for i, (dx, dy) in enumerate(((64, -26), (80, 0), (74, 28), (48, 50))):
        d = f"M 362 890 q {dx * 0.7} {dy * 0.5 - 14} {dx} {dy + 12}"
        dedos += g(p_(d, borde=28) + p_(d, borde=15, color=ORO),
                   ciclo("rotate", ["0 362 890", f"{-12 + i * 3} 362 890", "0 362 890"], 0.9, i * 0.12))
    dedos += g(p_("M 358 880 q 10 -54 52 -52", borde=28) + p_("M 358 880 q 10 -54 52 -52", borde=15, color=ORO),
               ciclo("rotate", ["0 358 880", "14 358 880", "0 358 880"], 0.9))
    return piezas + dedos + circ(358, 892, 30, ORO, 8)


def S004():
    """Americano: Otto suelda un brazo mecánico sobre el banco; saltan chispas."""
    uid, dur = "S004", DUR["S004"]
    fm = laboratorio(uid, 780)
    pose = POSES["de_pie"].con(brazo_a=((20, 40), (-6, 82)), mano_a="puno", brazo_b=((24, 42), (-22, 80)),
                               mano_b="puno", cabeza_baja=12, torso=8)
    baja = pose.con(brazo_b=((24, 46), (-30, 66)), cabeza_baja=18, torso=11)
    otto = Actor(OTTO, pose, Vista(giro=-18), "neutral", (-0.3, 0.5), borde="#9fe8ff", parpadeos=(1.6,),
                 claves=[(0.45, {"pose": baja}), (0.9, {"pose": pose}), (1.35, {"pose": baja}),
                         (1.8, {"pose": pose}), (2.4, {"pose": pose, "expresion": SONRISA, "mirada": (0, 0)})])
    enc = Encuadre(600, 1400, 1.3)
    brazo = brazo_protesico(uid)
    base_b = forma("M 50 990 L 70 930 H 180 L 204 990 Z", "#5a6078", 9)
    herr = mesa(985) + base_b + brazo
    chispa = ""
    rnd = random.Random(4)
    for i in range(22):
        a = rnd.uniform(-math.pi, 0)
        d = rnd.uniform(90, 250)
        chispa += (f'<path d="M 0 0 l {f(26 * math.cos(a))} {f(26 * math.sin(a))}" stroke="#ffe27a" stroke-width="8" '
                   f'stroke-linecap="round"><animateTransform attributeName="transform" type="translate" '
                   f'dur="0.5s" begin="{f(-i * 0.047)}s" repeatCount="indefinite" values="0 0;{f(d * math.cos(a))} {f(d * math.sin(a) + 60)}"/>'
                   f'<animate attributeName="opacity" dur="0.5s" begin="{f(-i * 0.047)}s" repeatCount="indefinite" values="1;0"/></path>')
    chispa = atm.brillo(uid + "w", 262, 830, 150, 130, "#9fe8ff", 0.9) + en(262, 838, chispa)
    return Plano(uid, dur, capas(fm), actores=[(otto, enc)], delante=herr + chispa,
                 atmosfera=atm.polvo(4, 24, "#9fe8ff", 300, 1100, 0.6), vineta=0.55, foco=(470, 800), t_foto=1.2)


def S005():
    """General: un joven en silla de ruedas estrena brazo mecánico y saluda."""
    uid, dur = "S005", DUR["S005"]
    fondo = (cielo(uid + "c", "#ffe0a8", "#ffc890", "#f4a878", 1100)
             + r(X0, 1060, X1 - X0, 600, "#a8705a", 7)
             + r(80, 320, 320, 420, "#a8dcff", 14, 8) + p_("M 240 320 V 740 M 80 530 H 400", borde=10)
             + atm.brillo(uid + "s", 240, 420, 420, 420, "#fff6c8", 0.8))
    for x, h in ((900, 1.0), (80, 0.6)):
        fondo += forma(f"M {x - 50} 1080 L {x - 66} 970 H {x + 66} L {x + 50} 1080 Z", "#c8643c", 8)
        for a in (-60, -20, 20, 60):
            fondo += g(p_(f"M {x} 975 q {a} {-90 * h} {a * 1.5} {-170 * h}", borde=26, color="#3f8a52"),
                       ciclo("rotate", [f"0 {x} 975", f"3 {x} 975", f"0 {x} 975"], 2.2))
    sent = POSES["sentado"]
    quieto = sent.con(brazo_a=((12, 14), (-4, 66)), brazo_b=((34, 34), (40, 70)), mano_b="abierta")
    saluda = quieto.con(brazo_b=((82, 20), (162, 20)), cabeza_ladeo=6)
    chico = Actor(PACIENTE, quieto, Vista(giro=10), "sorpresa", (0.6, 0),
                  claves=[(0.15, {}), (0.8, {"pose": saluda, "expresion": "feliz", "mirada": (0.2, -0.2)}),
                          (1.3, {"pose": saluda.con(brazo_b=((82, 20), (192, 20)))}),
                          (1.8, {"pose": saluda}), (2.3, {"pose": saluda.con(brazo_b=((82, 20), (192, 20)))})])
    enc = Encuadre(410, 1110, 1.02)
    silla = (r(268, 700, 40, 270, "#3a4668", 9, 18) + r(512, 700, 40, 270, "#3a4668", 9, 18)
             + r(268, 930, 284, 56, "#3a4668", 9, 20))
    rueda = ""
    for x in (282, 538):
        rueda += (circ(x, 1010, 112, "none") + f'<circle cx="{x}" cy="1010" r="108" fill="none" stroke="{TINTA}" stroke-width="30"/>'
                  + f'<circle cx="{x}" cy="1010" r="84" fill="none" stroke="#c9d0e0" stroke-width="9"/>'
                  + "".join(p_(f"M {x} 1010 l {f(84 * math.cos(a))} {f(84 * math.sin(a))}", borde=6, color="#c9d0e0")
                            for a in (i * math.pi / 4 for i in range(8))) + circ(x, 1010, 18, "#8b94a8", 7))
    nina = Actor(NINA, POSES["de_pie"].con(brazo_a=((22, 30), (-6, 108)), brazo_b=((22, 30), (-6, 108)),
                                           mano_a="abierta", mano_b="abierta"),
                 Vista(giro=-34), "feliz", (-0.7, -0.1), fase=0.7)
    brilli = "".join(aparece(en(x, y, forma("M 0 -30 L 8 -8 L 30 0 L 8 8 L 0 30 L -8 8 L -30 0 L -8 -8 Z", "#fff6a8", 5),
                                 s), 0.8 + i * 0.25) for i, (x, y, s) in enumerate(((600, 500, 1.2), (720, 590, 0.8), (540, 420, 0.9))))
    return Plano(uid, dur, esc.Capas(fondo, "", ""),
                 actores=[(silla, None), (chico, enc), (rueda, None), (nina, Encuadre(795, 1150, 0.72))],
                 delante=brilli, atmosfera=atm.polvo(5, 26, "#fff6d0", 300, 1100, 0.7), vineta=0.36,
                 foco=(480, 720), t_foto=1.9)


def S006():
    """Picado: el laboratorio en ruina, Otto hundido; Norman asoma en la puerta."""
    uid, dur = "S006", DUR["S006"]
    fm = laboratorio(uid, 700, ruina=True)
    puerta = (r(650, 330, 270, 570, "#ffd98a", 14) + atm.brillo(uid + "p", 785, 620, 330, 480, "#ffd98a", 0.55)
              + forma("M 650 900 L 920 900 L 1060 1300 L 560 1300 Z", "#ffd98a", 0, 0.2))
    nor = teñir(fijo(NORMAN, POSES["brazos_cruzados"], 785, 902, 0.66, uid + "n", -8, "desprecio"),
                "#171226", uid + "n", "#e8e4f0", 4)
    nx, ny = 785, 902 - 0.66 * 452
    nor += forma(f"M {nx - 9} {ny} L {nx + 9} {ny} L {nx + 14} {ny + 66} L {nx} {ny + 82} L {nx - 14} {ny + 66} Z",
                 "#d42a36", 4)
    medio = fm[1] + puerta + mueve(nor, [0, 0.5, 1.5], ["190 0", "190 0", "0 0"], dur, SUAVE)
    marco = r(920, 320, 40, 590, "#2e3550", 8)
    hund = POSES["sentado"].con(brazo_a=((18, 6), (2, 20)), brazo_b=((18, 6), (2, 20)), torso=14,
                                cabeza_baja=26, cabeza_ladeo=10)
    otto = Actor(OTTO, hund.con(torso=10, cabeza_baja=10), Vista(giro=20, picado=18), "tristeza", (0, 0.6),
                 claves=[(0.1, {}), (0.9, {"pose": hund})], parpadeos=(1.8,))
    enc = Encuadre(340, 1170, 0.92)
    silla = r(225, 950, 240, 46, "#4a3a34", 9, 12) + p_("M 245 996 V 1170 M 445 996 V 1170", borde=22)
    papeles = ""
    rnd = random.Random(6)
    for i in range(12):
        x, y = rnd.uniform(60, 960), rnd.uniform(1120, 1420)
        papeles += en(x, y, r(-50, -34, 100, 68, "#e8e4d8", 6) + p_("M -34 -12 H 34 M -34 6 H 20", borde=5, color="#8a8a94"),
                      1, rnd.uniform(-40, 40))
    sello = aparece(en(330, 420, r(-190, -55, 380, 110, "#f4ece0", 9, 12) + texto(0, 22, "EMBARGO", 62, "#c02632"), 1, -10), 0.5)
    cae = ""
    for i in range(3):
        cae += (f'<g>{en(120 + i * 190, 0, r(-34, -44, 68, 88, "#e8e4d8", 6))}<animateTransform attributeName="transform" '
                f'type="translate" dur="{2.4 + i * .4}s" begin="{-i * .9}s" repeatCount="indefinite" values="0 200;{40 - i * 30} 1150"/></g>')
    return Plano(uid, dur, esc.Capas(fm[0], medio + marco, ""), actores=[(silla, None), (otto, enc)],
                 delante=papeles + cae + sello, atmosfera=atm.polvo(6, 40, "#cfd4ff", 250, 1300, 0.6),
                 vineta=0.68, foco=(512, 720), t_foto=1.9)


def S007():
    """Contrapicado: Norman, sonrisa arrogante, se lleva el maletín; el dinero vuela."""
    uid, dur = "S007", DUR["S007"]
    fondo = (cielo(uid + "c", "#2a1020", "#8a2038", "#e8804a", 1200)
             + "".join(forma(f"M {x - 60} 1400 L {x - 34} 180 H {x + 34} L {x + 60} 1400 Z", "#4a1a30", 9)
                       for x in (110, 920))
             + forma("M -20 180 L 512 -60 L 1044 180 Z", "#4a1a30", 9)
             + atm.brillo(uid + "h", 560, 640, 520, 560, "#ffb46a", 0.55))
    base = POSES["de_pie"].con(brazo_a=((16, 6), (8, 20)), mano_a="puno", brazo_b=((22, 24), (10, 46)),
                               mano_b="puno", pierna_a=((11, 0), (8, 0)), pierna_b=((11, 0), (8, 0)))
    alza = base.con(brazo_b=((48, 30), (96, 40)), torso=-7, cabeza_ladeo=-7, cabeza_baja=8)
    nor = Actor(NORMAN, base, Vista(giro=-12, picado=-12), "desprecio", (0, 0.4), borde="#ff8a5a", luz=1,
                claves=[(0.2, {}), (1.0, {"pose": alza, "expresion": ARROGANTE})], parpadeos=(2.0, 3.8))
    enc = Encuadre(500, 1540, 1.42)
    esq = nor.esqueleto()
    mx, my = enc.punto(esq.marca("mano_b"))
    maleta = (p_("M -34 -10 q 0 -40 34 -40 q 34 0 34 40", borde=22) + r(-120, -6, 240, 170, "#6a3a22", 10, 18)
              + r(-120, 58, 240, 22, ORO, 7) + billete(-40, -12, 0.7, -16) + billete(46, -16, 0.7, 20)
              + circ(0, 116, 34, ORO, 7) + texto(0, 130, "$", 40, "#3a2a08"))
    maleta = mueve(en(mx + 6, my + 30, maleta), [0, 0.2, 1.0], ["-10 260", "-10 260", "0 0"], dur, SUAVE)
    # Otto, pequeño y abajo, pide lo suyo
    sup = POSES["suplicar"].con(cabeza_baja=-4)
    otto = fijo(OTTO, sup, 150, 1190, 0.55, uid + "o", 40, "tristeza", (0.6, -0.4), respira=True)
    vuela = billetes(7, mx, my + 40, 13, dur, 260, 20)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(nor, enc), (maleta, None), (vaiven(otto, 4, 4, 1.6), None)],
                 delante=vuela, atmosfera=atm.polvo(7, 24, "#ffd0a0", 300, 1200, 0.6),
                 rotulos=[rotulo("NORMAN OSBORN\nEL ALCALDE", 320, 62, caja="#c9ced8", t=0.3)],
                 vineta=0.6, foco=(460, 700), t_foto=2.3)


def S008():
    """Primerísimo: la mirada de Otto se enciende y el chip parpadea en la sien."""
    uid, dur = "S008", DUR["S008"]
    fondo = (cielo(uid + "c", "#0b1410", "#1c3a26", "#5a1a1a", 1400)
             + atm.brillo(uid + "r", 512, 700, 660, 700, "#ff3a2a", 0.3))
    pose = POSES["de_pie"].con(cabeza_baja=4)
    otto = Actor(OTTO, pose, Vista(giro=-6), "tristeza", borde="#ff5a3a", luz=1, parpadeos=(),
                 claves=[(0.15, {}), (0.9, {"pose": pose.con(cabeza_baja=14), "expresion": OBSESION}),
                         (1.6, {"pose": pose.con(cabeza_baja=14, cabeza_ladeo=-5)})])
    enc = encuadrar("primerisimo", otto.esqueleto(), x=500, ajuste=0.82, dy=210)
    chip = (r(-44, -44, 88, 88, "#30405a", 9, 14) + r(-22, -22, 44, 44, "#ff3a2a", 6, 8)
            + "".join(p_(f"M {s * 44} {y} h {s * 24}", borde=9, color=ORO) for s in (-1, 1) for y in (-24, 0, 24)))
    ondas = "".join(f'<circle cx="0" cy="0" r="40" fill="none" stroke="#ff4a3a" stroke-width="8">'
                    f'<animate attributeName="r" dur="1.1s" begin="{f(-i * 0.37)}s" repeatCount="indefinite" values="50;170"/>'
                    f'<animate attributeName="opacity" dur="1.1s" begin="{f(-i * 0.37)}s" repeatCount="indefinite" values="0.9;0"/></circle>'
                    for i in range(3))
    chip = en(812, 560, ondas + escala_en(0, 0, chip, [0, 0.1, 0.55], ["0.1 0.1", "0.1 0.1", "1 1"], dur), 1.0, 8)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(otto, enc)], delante=chip,
                 atmosfera=atm.polvo(8, 30, "#ff9a6a", 250, 1300, 0.8), vineta=0.74, foco=(512, 720), t_foto=1.8)


def S009():
    """De espaldas: el chip de la nuca manda, los brazos se despliegan y su sombra crece."""
    uid, dur = "S009", DUR["S009"]
    fm = laboratorio(uid, 820, ruina=True)
    sombra = teñir(fijo(OCK, POSES["manos_arriba"], 512, 1180, 1.25, uid + "s", 0), "#08140e", uid + "s")
    brazos_s = "".join(p_(d, borde=44, color="#08140e") for d in (
        "M 512 620 C 300 560 250 250 80 330", "M 512 620 C 730 560 780 250 944 330"))
    medio = (fm[1] + atm.brillo(uid + "v", 512, 500, 560, 520, VERDE, 0.4)
             + aparece(escala_en(512, 1180, brazos_s + sombra, [0, 0.3, 2.8], ["0.7 0.7", "0.7 0.7", "1.12 1.12"],
                                 dur, SUAVE), 0.2, 1.2, 0.6))
    pose = POSES["decidido"].con(cabeza_baja=4)
    ock = Actor(OCK, pose.con(cabeza_baja=14), Vista(giro=180), "neutral", borde="#8dffa0",
                claves=[(0.6, {}), (1.8, {"pose": pose.con(cabeza_giro=62, cabeza_baja=2), "expresion": OBSESION})])
    enc = Encuadre(512, 1550, 1.38)
    by = espalda(ock, enc, 130)[1]
    bx = 512
    brazos = cuatro_brazos(bx, by, ABANICO, dur, 1.05, (0.3, 1.4))
    nuca = 1550 - 1.38 * 500
    chip = (atm.brillo(uid + "chip", 512, nuca, 130, 110, "#ff3a2a", 0.9) + r(480, nuca - 26, 64, 52, "#30405a", 8, 10)
            + f'<circle cx="512" cy="{f(nuca)}" r="14" fill="#ff5a3a"><animate attributeName="r" dur="0.6s" '
              'repeatCount="indefinite" values="8;18;8"/></circle>')
    senal = "".join(p_(f"M 512 {f(nuca + 20)} Q {512 + s * 60} {f(by - 40)} {bx + s * 250} {f(by - 120)}", borde=8,
                       color="#ff5a3a", extra='<animate attributeName="stroke-dashoffset" dur="0.7s" '
                       'repeatCount="indefinite" values="120;0"/>').replace("<path ", '<path stroke-dasharray="22 98" ')
                    for s in (-1, 1))
    placa = en(bx, by + 10, forma("M -90 -70 L 90 -70 L 66 80 L -66 80 Z", ORO, 10) + circ(0, -4, 34, "#8dffa0", 9))
    return Plano(uid, dur, esc.Capas(fm[0], medio, ""), actores=[(ock, enc), (brazos, None)],
                 delante=placa + aparece(senal, 1.0) + chip,
                 atmosfera=atm.polvo(9, 30, "#a8ffc0", 250, 1300, 0.7), vineta=0.7, foco=(512, 640), t_foto=2.6)


def S010():
    """General: la Balsa en alarma; los brazos de Octopus arrancan los barrotes."""
    uid, dur = "S010", DUR["S010"]
    fondo = esc._habitacion(uid, 820, "#39465e", "#26283a", "#1e2436")
    for y in range(240, 1000, 96):
        fondo += p_(f"M {X0} {y} H {X1}", borde=4, color="#222c42")
    celda = r(430, 420, 540, 600, "#0c0a16", 16)
    ojos = ""
    for x, y, c, k in ((600, 610, "#fff27a", 1.0), (740, 540, "#8dffa0", 1.15), (870, 660, "#ff6a5a", 0.9)):
        cab = (circ(x, y + 10, 62 * k, "#1d1a2e") + forma(f"M {x - 90 * k} 1018 Q {x - 80 * k} {y + 70} {x} {y + 60} "
               f"Q {x + 80 * k} {y + 70} {x + 90 * k} 1018 Z", "#1d1a2e", 0))
        luces = "".join(forma(f"M {x + s * 8 * k} {y + 6} L {x + s * 40 * k} {y - 6} L {x + s * 34 * k} {y + 14} Z", c, 0)
                        for s in (-1, 1))
        ojos += cab + aparece(atm.brillo(uid + f"e{x}", x, y + 4, 80, 40, c, 0.8) + luces, 0.6 + (x - 600) / 600)
    barrotes = ""
    for i, x in enumerate(range(460, 960, 84)):
        if x in (628, 712):
            dx = -74 if x == 628 else 74
            recto = f"M {x} 420 C {x} 560 {x} 780 {x} 1020"
            doblado = f"M {x} 420 C {x + dx * 1.5} 580 {x + dx * 1.5} 760 {x} 1020"
            an = anima("d", [0, 0.5, 1.5], [recto, recto, doblado], dur, LLEGA)
            barrotes += p_(recto, borde=30, extra=an) + p_(recto, borde=16, color="#9aa6bd", extra=an)
        else:
            barrotes += p_(f"M {x} 420 V 1020", borde=30) + p_(f"M {x} 420 V 1020", borde=16, color="#9aa6bd")
    marco = r(430, 420, 540, 600, "none", 26) + cartel(700, 370, 340, 82, "LA BALSA", 48, "#e8b02c", "#1d1606")
    alarma = (atm.brillo(uid + "al", 140, 330, 520, 520, "#ff2a3a", 0.6, 0.9) + circ(140, 330, 40, "#ff3a44", 9))
    tira = lambda a, b: mueve(brazo_mec(a, 0.95, dur, (6, 14), 1.4), [0, 0.5, 1.5], ["0 0", "0 0", f"{b} 0"], dur)
    pose = POSES["empujon"].con(brazo_a=((40, 40), (70, 60)), brazo_b=((40, 40), (70, 60)), mano_a="puno", mano_b="puno")
    ock = Actor(OCK, pose, Vista(giro=38), "determinacion", (0.6, 0), borde="#ff5a4a", luz=1,
                claves=[(0.5, {}), (1.5, {"pose": pose.con(torso=2, brazo_a=((60, 10), (90, 40))), "expresion": OBSESION})])
    enc = Encuadre(285, 1220, 0.94)
    bx, by = espalda(ock, enc)
    atras = (brazo_mec([(bx, by), (bx - 190, by - 250), (bx - 100, by - 450), (bx + 60, by - 430)], 0.9, dur, (-14, 20))
             + brazo_mec([(bx, by), (bx - 250, by + 30), (bx - 230, by + 250), (bx - 130, by + 330)], 0.9, dur, (-16, -18), 2.4))
    atras += tira([(bx, by), (bx + 40, by - 360), (460, 280), (610, 620)], -74)
    delante = (tira([(bx, by), (bx + 200, by + 200), (520, 1060), (722, 800)], 74))
    return Plano(uid, dur, esc.Capas(fondo, celda + ojos + barrotes + marco, ""),
                 actores=[(atras, None), (ock, enc)], delante=delante,
                 atmosfera=alarma + destello(1.4, "#ff6a5a", 0.35) + atm.polvo(10, 24, "#ffb0a0", 300, 1200, 0.6),
                 vineta=0.66, foco=(560, 700), t_foto=2.3)


def _villano(uid, p, pose, x, y, s, filo, giro=0, color="#1c1230"):
    cuerpo = fijo(p, pose, x, y, s, uid, giro)
    return teñir(cuerpo, color, uid, filo, 7)


def _ojos(uid, x, y, s, color, sep=40):
    return "".join(atm.brillo(uid + str(i), x + i * sep * s, y, 46 * s, 32 * s, color, 0.9)
                   + forma(f"M {x + i * 14 * s} {y + 5 * s} L {x + i * 58 * s} {y - 10 * s} L {x + i * 50 * s} {y + 12 * s} Z",
                           color, 0) for i in (-1, 1))


def _altura_ojos(p, pose, y, s, giro=0):
    return y + s * rig.Esqueleto(p, pose, Vista(giro=giro)).marca("ojos")[1]


def villanos(uid, dur):
    """Buitre, Rhino, Escorpión, Electro, Señor Negativo y Octopus, cada uno con su silueta."""
    base = SPIDEY.con(accesorios=(), superior="camiseta", pelo=("calvo", "#111111"))
    decid = POSES["decidido"]
    out = {}
    # Buitre: alas de cuchillas en el aire
    alas = ""
    for lado in (-1, 1):
        d = f"M 0 0 C {lado * 90} -130 {lado * 230} -150 {lado * 360} -90 "
        for i, (px, py) in enumerate(((330, -10), (290, -30), (262, 52), (218, 10), (180, 96), (138, 40), (90, 108), (50, 48))):
            d += f"L {lado * px} {py} "
        ala = forma(d + "Z", "#1c1230", 0) + p_(d + "Z", borde=9, color="#7ae06a")
        alas += g(ala, ciclo("rotate", ["0", f"{lado * -11}", "0"], 1.1))
    buitre = fijo(base.con(corpulencia=0.8), POSES["de_pie"], 0, 280, 0.46, uid + "bu")
    out["buitre"] = en(512, 455, vaiven(alas + teñir(en(0, 0, buitre), "#2f5a34", uid + "bu", "#7ae06a", 5)
                                        + _ojos(uid + "buo", 0, _altura_ojos(base, POSES["de_pie"], 280, 0.46), 0.5, "#c8ff8a"), 0, 18, 1.9))
    # Rhino: enorme, con cuerno
    rh = base.con(corpulencia=1.75, mandibula="cuadrada")
    y_r = _altura_ojos(rh, decid, 1180, 0.84)
    cuerno = (forma(f"M 770 {y_r - 44} Q 800 {y_r - 90} 796 {y_r - 140} Q 838 {y_r - 92} 822 {y_r - 40} Z", "#f4f2ea", 8)
              + forma(f"M 738 {y_r - 76} L 722 {y_r - 134} L 764 {y_r - 96} Z", "#6d7180", 6)
              + forma(f"M 852 {y_r - 76} L 874 {y_r - 134} L 826 {y_r - 96} Z", "#6d7180", 6))
    out["rhino"] = (_villano(uid + "rh", rh, decid, 800, 1180, 0.84, "#e8ecf4", -12, "#6d7180") + cuerno
                    + _ojos(uid + "rho", 772, y_r, 0.8, "#ff7a5a"))
    # Escorpión: la cola por encima
    cola = [(232, 1020), (40, 930), (50, 500), (270, 590)]
    d = "M {} {} C {} {} {} {} {} {}".format(*[c for q in cola for c in q])
    anim = ciclo_attr("d", [d, "M 232 1020 C 40 930 80 500 300 620", d], 1.6)
    aguijon = forma("M -34 -30 Q 40 -40 96 34 Q 20 6 -30 34 Z", "#8dff5a", 9)
    tail = (p_(d, borde=62, color="#7ae06a", extra=anim) + p_(d, borde=44, color="#1c1230", extra=anim)
            + p_(d, borde=44, color="#2f5a2a", extra=anim).replace("<path ", '<path stroke-dasharray="7 34" ')
            + f'<g transform="translate(270 590)">{g(aguijon, ciclo("translate", ["0 0", "40 20", "0 0"], 1.6))}</g>')
    out["escorpion"] = (tail + _villano(uid + "es", base.con(corpulencia=1.12), decid, 232, 1190, 0.74, "#a8ff8a", 14, "#23682c")
                        + _ojos(uid + "eso", 244, _altura_ojos(base, decid, 1190, 0.74), 0.66, "#e8ff5a"))
    # Electro: rayos
    pose_e = POSES["de_pie"].con(brazo_a=((62, 20), (112, 30)), brazo_b=((62, 20), (112, 30)), mano_a="abierta",
                                 mano_b="abierta")
    y_e = _altura_ojos(base, pose_e, 800, 0.56)
    esq = rig.Esqueleto(base, pose_e, Vista())
    manos_ = [(190 + 0.56 * esq.marca(m)[0], 800 + 0.56 * esq.marca(m)[1]) for m in ("mano_a", "mano_b")]
    crestas = forma(f"M 118 {y_e - 20} L 108 {y_e - 130} L 152 {y_e - 80} L 168 {y_e - 180} L 196 {y_e - 92} "
                    f"L 240 {y_e - 170} L 236 {y_e - 70} L 278 {y_e - 118} L 262 {y_e - 20} Z", "#ffe23a", 8)
    out["electro"] = (atm.brillo(uid + "el", 190, y_e + 130, 230, 290, "#ffe23a", 0.65, 0.8) + crestas
                      + _villano(uid + "elc", base, pose_e, 190, 800, 0.56, "#fff27a", 0, "#8a6a0a")
                      + _ojos(uid + "elo", 190, y_e, 0.6, "#ffffc0")
                      + "".join(rayo(mx, my, mx + s * 100, my - 120, 3 + s) + rayo(mx, my, mx + s * 60, my + 150, 9 + s)
                                for (mx, my), s in zip(manos_, (-1, 1))))
    # Señor Negativo: en negativo, con aura
    neg = base.con(corpulencia=1.0)
    y_n = _altura_ojos(neg, POSES["brazos_cruzados"], 810, 0.58)
    nf = fijo(neg, POSES["brazos_cruzados"], 838, 810, 0.58, uid + "ne", -10)
    out["negativo"] = (atm.brillo(uid + "na", 838, y_n + 100, 210, 290, "#ffffff", 0.8, 1.3)
                       + teñir(nf, "#f4f6ff", uid + "ne", "#0a0814", 9)
                       + _ojos(uid + "neo", 832, y_n, 0.62, "#0a0814")
                       + p_(f"M 800 {y_n + 120} L 838 {y_n + 190} L 878 {y_n + 120}", borde=12, color="#0a0814"))
    return out


def S011():
    """Los Seis Siniestros en fila de guerra, con Octopus al centro."""
    uid, dur = "S011", DUR["S011"]
    fondo = (cielo(uid + "c", "#3a0a2a", "#d83a3a", "#ffb04a", 1180)
             + atm.brillo(uid + "h", 512, 760, 560, 520, "#ffe08a", 0.7)
             + esc.edificios(1100, 21, 120, 360, "#5a1a3a", "#ffd070", 0.14))
    suelo = r(X0, 1150, X1 - X0, 500, "#1a0c20", 8)
    v = villanos(uid, dur)
    ock_pose = POSES["brazos_cruzados"]
    y_o = _altura_ojos(OCK, ock_pose, 1240, 0.82)
    brazos = cuatro_brazos(512, y_o + 170, [((-150, -220), (-260, -250), (-210, -120)), ((150, -220), (260, -250), (210, -120)),
                                            ((-220, 40), (-230, 200), (-270, 130)), ((220, 40), (230, 200), (270, 130))],
                           dur, 0.8, (0.2, 0.9))
    ock = (_villano(uid + "ock", OCK, ock_pose, 512, 1240, 0.82, "#ffd060", 0, "#2a2410") + _ojos(uid + "ocko", 512, y_o, 0.82, "#9dff7a", 38))
    def entra(c, t, dx, dy=0):
        return mueve(c, [0, t, t + 0.5], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur)
    cuerpo = (entra(v["buitre"], 0.15, 0, -520) + entra(v["electro"], 0.05, -520) + entra(v["negativo"], 0.1, 520)
              + entra(v["escorpion"], 0.25, -560) + entra(v["rhino"], 0.3, 560) + entra(brazos + ock, 0.0, 0, 90))
    return Plano(uid, dur, esc.Capas(fondo, suelo, ""), actores=[(cuerpo, None)],
                 atmosfera=destello(0.02, "#ffd0a0", 0.5) + atm.polvo(11, 40, "#ffc07a", 300, 1300, 0.8),
                 rotulos=[rotulo("LOS SEIS SINIESTROS", 290, 58, caja="#5b2a86", t=0.45)],
                 vineta=0.55, foco=(512, 720), t_foto=1.8)


def S012():
    """Gran general: la pinza rompe el frasco y la nube verde se traga Nueva York."""
    uid, dur = "S012", DUR["S012"]
    fondo, medio = nueva_york(uid, 860, "ocaso", 9, (790, 420))
    nube = ""
    rnd = random.Random(12)
    for i in range(34):
        x, y = rnd.uniform(-60, 1080), rnd.uniform(640, 1060)
        rad = rnd.uniform(70, 160)
        dist = abs(x - 512) / 600
        nube += (f'<g transform="translate(512 1040)"><g>{transforma("translate", [0, 0.8, 1.4 + dist * 1.6], ["0 0", "0 0", f"{f(x - 512)} {f(y - 1040)}"], dur, LLEGA)}'
                 f'<circle r="0" fill="{rnd.choice(["#6fd84a", "#9aee5a", "#48b044"])}" opacity="0.5">'
                 f'{anima("r", [0, 0.8, 1.8 + dist * 1.4], [0, 0, rad], dur, LLEGA)}</circle></g></g>')
    bichos = "".join(aparece(vaiven(virus(x, y, rad, 1.6, i * 0.4), 16 * (-1) ** i, 24, 1.8 + i * 0.2), 1.0 + i * 0.12)
                     for i, (x, y, rad) in enumerate(((170, 520, 40), (400, 350, 30), (650, 600, 48), (880, 660, 32),
                                                       (300, 760, 26), (800, 330, 24))))
    suelo = r(X0, 1150, X1 - X0, 500, "#24162e", 8)
    gente = ""
    pose = POSES["de_pie"].con(brazo_b=((20, 56), (-30, 142)), mano_b="puno", torso=24, cabeza_baja=18)
    for i, (x, col, gi) in enumerate(((150, "#c8523a", 30), (330, "#3a7ac8", 14), (720, "#d8a23a", -18), (890, "#7a4aa8", -34))):
        p = PACIENTE.con(accesorios=(), color=col, superior="sudadera", piel=("#a86c48", "#eab896")[i % 2])
        gente += vaiven(fijo(p, pose, x, 1300, 0.46, uid + f"g{i}", gi, "dolor"), 0, 9, 0.7 + i * 0.13)
    frasco = (forma("M -44 -70 L 44 -70 L 44 50 Q 44 84 0 84 Q -44 84 -44 50 Z", "#8dff5a", 10)
              + r(-52, -108, 104, 40, "#5a6078", 9, 8) + virus(0, 6, 17))
    cae = (f'<g opacity="1">{anima("opacity", [0, 0.72, 0.8], [1, 1, 0], dur)}'
           + mueve(en(512, 640, frasco), [0, 0.2, 0.75], ["0 0", "0 0", "0 400"], dur, "0.55 0 0.85 0.4") + "</g>")
    pinzas = brazo_mec([(1100, 60), (820, 120), (540, 250), (512, 510)], 1.1, dur, (8, 10), 1.8)
    pinzas = mueve(pinzas, [0, 1.2, 2.0], ["0 0", "0 0", "260 -240"], dur, SUAVE)
    rotura = aparece("".join(p_(f"M {f(512 + 40 * math.cos(a))} {f(1040 + 30 * math.sin(a))} L "
                                f"{f(512 + 150 * math.cos(a))} {f(1040 + 100 * math.sin(a))}", borde=14, color="#d8ffb0")
                             for a in (i * math.pi / 5 for i in range(10))), 0.75, 0.08)
    rotura = g(rotura, anima("opacity", [0, 1.1, 1.5], [1, 1, 0], dur))
    return Plano(uid, dur, esc.Capas(fondo, medio + suelo, ""), actores=[(nube, None), (cae, None), (pinzas, None)],
                 delante=rotura + bichos + gente, atmosfera=destello(0.78, "#c8ff8a", 0.6),
                 vineta=0.55, foco=(512, 800), t_foto=2.6)


def S013():
    """Primer plano: Peter, sin máscara, ve la verdad; detrás asoman los brazos."""
    uid, dur = "S013", DUR["S013"]
    fondo, medio = nueva_york(uid, 1000, "noche", 31, (820, 430))
    medio += atm.brillo(uid + "v", 250, 520, 460, 460, VERDE, 0.55)
    brazos = cuatro_brazos(512, 760, [((-330, -250), (-470, -520), (-230, -400)), ((330, -250), (470, -520), (230, -400)),
                                      ((-420, 20), (-470, -150), (-330, -40)), ((420, 20), (470, -150), (330, -40))],
                           dur, 0.95, (0.1, 0.9))
    medio += brazos
    pose = POSES["de_pie"].con(cabeza_baja=2)
    atras = pose.con(cabeza_baja=-6, cabeza_ladeo=-7, torso=-5)
    pe = Actor(PETER_TRAJE, pose, Vista(giro=8), "neutral", (0, 0), borde="#8dffa0", luz=1, parpadeos=(),
               claves=[(0.1, {}), (0.55, {"pose": atras, "expresion": "miedo", "mirada": (-0.3, -0.2)}),
                       (1.5, {"mirada": (0.3, -0.2)})])
    enc = encuadrar("primer", pe.esqueleto(), x=520, ajuste=0.9, dy=200)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(pe, enc)],
                 atmosfera=destello(0.1, "#c8ffd0", 0.45) + atm.polvo(13, 30, "#a8ffc0", 250, 1300, 0.7),
                 vineta=0.66, foco=(520, 720), t_foto=1.4)


def S014():
    """Contrapicado: Otto es el Doctor Octopus, alzado sobre sus cuatro brazos."""
    uid, dur = "S014", DUR["S014"]
    fondo = (cielo(uid + "c", "#061a14", "#1a6a3c", "#e0b040", 1250)
             + atm.brillo(uid + "h", 512, 560, 540, 560, "#e8ff9a", 0.55)
             + esc.edificios(1260, 41, 140, 520, "#123826", "#ffd070", 0.2, ancho=(90, 170), borde=5))
    pose = POSES["decidido"].con(brazo_a=((34, 8), (30, 20)), brazo_b=((34, 8), (30, 20)), cabeza_baja=8)
    ock = Actor(OCK, pose, Vista(giro=10, picado=-15), "determinacion", (0, 0.5), borde="#ffd060", luz=1,
                claves=[(0.1, {}), (0.7, {"pose": pose.con(cabeza_ladeo=-9, cabeza_baja=12), "expresion": ARROGANTE})],
                parpadeos=(1.5,))
    enc = Encuadre(512, 1090, 0.94)
    bx, by = espalda(ock, enc)
    brazos = cuatro_brazos(bx, by, [((-200, -220), (-400, -300), (-290, -110)), ((200, -220), (400, -300), (290, -110)),
                                    ((-330, -40), (-260, 330), (-330, 760)), ((330, -40), (260, 330), (330, 760))],
                           dur, 1.05, (0.0, 0.6))
    sube = transforma("translate", [0, 0.9], ["0 240", "0 0"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(brazos, None, sube), (ock, enc, sube)],
                 atmosfera=atm.polvo(14, 40, "#d8ff8a", 250, 1300, 0.8),
                 rotulos=[rotulo("DOCTOR OCTOPUS", 290, 66, caja="#9a6e14", t=0.5)],
                 vineta=0.64, foco=(512, 660), t_foto=1.6)


def S015():
    """General en la azotea: el puñetazo de Spider-Man y Octopus que se desploma."""
    uid, dur = "S015", DUR["S015"]
    fm = azotea(uid, 900)
    golpe = 1.0
    firme = POSES["decidido"].con(mano_a="abierta", mano_b="abierta", brazo_a=((40, 30), (60, 50)),
                                  brazo_b=((40, 30), (60, 50)))
    caido = POSES["caido"].espejo().con(torso=-48, mano_a="abierta")
    ock = Actor(OCK, firme, Vista(giro=-30), "furia", (-0.5, 0), borde="#8dffa0", luz=-1, parpadeos=(),
                claves=[(golpe, {}), (golpe + 0.25, {"pose": firme.con(torso=-24, cabeza_ladeo=22), "expresion": "dolor"}),
                        (golpe + 1.2, {"pose": caido})])
    enc_o = Encuadre(690, 1180, 0.82)
    bx, by = espalda(ock, enc_o)
    arriba = [((-90, -260), (-250, -350), (-300, -180)), ((130, -230), (260, -330), (230, -140)),
              ((-200, 40), (-230, 180), (-280, 110)), ((200, 60), (260, 220), (200, 280))]
    abajo = [((-90, -100), (-240, 80), (-260, 300)), ((160, -80), (230, 100), (200, 300)),
             ((-160, 130), (-240, 300), (-340, 290)), ((180, 140), (220, 290), (90, 330))]
    brazos = cuatro_brazos(bx, by, arriba, dur, 0.86, cae=(golpe + 0.2, golpe + 1.3, abajo))
    cae_o = transforma("translate", [0, golpe, golpe + 0.9], ["0 0", "0 0", "70 20"], dur, LLEGA)
    salto = POSES["punetazo"].con(brazo_b=((60, 70), (70, 80)), pierna_a=((10, -40), (8, -96)),
                                  pierna_b=((10, 60), (6, -20)), torso=24)
    sp = Actor(SPIDEY, salto.con(brazo_b=((40, -30), (70, 10))), Vista(giro=50), "determinacion", borde="#ff8a6a",
               luz=1, claves=[(0.45, {}), (golpe, {"pose": salto}), (golpe + 1.0, {}),
                              (golpe + 1.7, {"pose": POSES["decidido"]})])
    enc_s = Encuadre(350, 1180, 0.8)
    cx, cy = enc_o.punto(rig.Esqueleto(OCK, firme, ock.vista).marca("barbilla"))
    px, py = enc_s.punto(rig.Esqueleto(SPIDEY, salto, sp.vista).marca("mano_b"))
    dx, dy = cx - 54 - px, cy - 8 - py
    vuela = transforma("translate", [0, 0.3, golpe, golpe + 0.7, golpe + 1.5],
                       ["-420 -200", "-320 -260", f"{f(dx)} {f(dy)}", f"{f(dx - 90)} {f(dy * 0.5)}", "-20 0"], dur,
                       [SUAVE, "0.55 0 0.85 0.4", LLEGA, SUAVE])
    pegx, pegy = cx - 40, cy
    estrella = "M " + " L ".join(f"{f((150 if i % 2 == 0 else 62) * math.cos(i * math.pi / 8))} "
                                 f"{f((150 if i % 2 == 0 else 62) * math.sin(i * math.pi / 8))}" for i in range(16)) + " Z"
    impacto = escala_en(pegx, pegy, en(pegx, pegy, forma(estrella, "#ffe86a", 10) + forma(estrella, "#ffffff", 0).replace("<path ", '<path transform="scale(0.5)" ')),
                        [0, golpe - 0.05, golpe + 0.12, golpe + 0.55, golpe + 0.8], ["0 0", "0 0", "1 1", "0.8 0.8", "0 0"], dur)
    return Plano(uid, dur, capas(fm), actores=[(brazos, None, cae_o), (ock, enc_o, cae_o), (sp, enc_s, vuela)],
                 delante=impacto, atmosfera=destello(golpe, "#ffffff", 0.45, 0.25) + atm.lluvia(15, 60, op=0.2),
                 vineta=0.56, foco=(512, 720), t_foto=golpe + 0.3)


def _foto(x, y, s, uid, giro=-6):
    """La foto de cuando May criaba a Peter de niño."""
    cid = f"{uid}fc"
    nino = PETER.con(corpulencia=0.82, color="#d8434a")
    dentro = (r(-110, -130, 220, 220, "#8fd0ff")
              + fijo(MAY, POSES["de_pie"], 30, 238, 0.44, uid + "fm", -12, "feliz")
              + fijo(nino, POSES["de_pie"], -48, 214, 0.34, uid + "fp", 14, "feliz"))
    return en(x, y, r(-128, -148, 256, 300, "#f4f2ea", 9, 8) + f'<clipPath id="{cid}"><rect x="-110" y="-130" width="220" height="220"/></clipPath>'
              f'<g clip-path="url(#{cid})">{dentro}</g>' + r(-110, -130, 220, 220, "none", 6)
              + texto(0, 134, "MI PETER", 34, "#3a3044"), s, giro)


def S016():
    """Medio: la tía May en la cama, con fiebre y tosiendo; en la mesilla, su foto con Peter."""
    uid, dur = "S016", DUR["S016"]
    fm = habitacion_hospital(uid, 800, "#5a7a72")
    medio = fm[1] + cama(900) + atm.brillo(uid + "v", 512, 600, 420, 420, "#8dff6a", 0.25)
    pose = POSES["de_pie"].con(brazo_a=((14, 30), (-10, 70)), brazo_b=((20, 40), (-20, 130)), mano_b="puno",
                               cabeza_ladeo=-10, cabeza_baja=10)
    tose = pose.con(torso=12, cabeza_baja=22, cabeza_ladeo=-4)
    may = Actor(MAY_ENFERMA, pose, Vista(giro=10), ENFERMA, (0.2, 0.3), parpadeos=(0.5, 2.6),
                claves=[(0.5, {}), (0.75, {"pose": tose, "expresion": "dolor"}), (1.1, {"pose": pose, "expresion": ENFERMA}),
                        (1.45, {"pose": tose, "expresion": "dolor"}), (1.9, {"pose": pose, "expresion": ENFERMA})])
    enc = Encuadre(520, 1370, 1.08)
    aire = "".join(aparece(circ(590 + i * 34, 800 - i * 8, 12 + i * 6, "#cfeaff", 4, 0.8), t + i * 0.06, 0.1)
                   for t in (0.75, 1.45) for i in range(3))
    aire = g(aire, anima("opacity", [0, 1.8, 2.3], [1, 1, 0], dur))
    foto = mueve(_foto(805, 700, 0.95, uid), [0, 0.3, 0.9], ["260 0", "260 0", "0 0"], dur)
    bichos = "".join(vaiven(virus(x, y, rad, 2, i * .5), 14, 22, 2 + i * .3)
                     for i, (x, y, rad) in enumerate(((170, 520, 22), (140, 800, 16), (330, 330, 18))))
    return Plano(uid, dur, esc.Capas(fm[0], medio, ""), actores=[(may, enc)],
                 delante=manta(975) + aire + foto + bichos,
                 atmosfera=atm.polvo(16, 26, "#c8ffb0", 300, 1200, 0.6), vineta=0.62, foco=(512, 700), t_foto=2.5)


def S017():
    """Detalle: un único frasco de cura en la mano enguantada."""
    uid, dur = "S017", DUR["S017"]
    fondo = (cielo(uid + "c", "#06102c", "#123a6a", "#0a1430", 1500)
             + atm.brillo(uid + "h", 512, 640, 560, 620, "#4ad8ff", 0.4))
    for x, y, rad in ((150, 420, 70), (880, 520, 46), (820, 1080, 90), (170, 1020, 40), (300, 250, 30), (700, 200, 52)):
        fondo += g(circ(x, y, rad, "#7ab8ff", 0, 0.14), ciclo("translate", ["0 0", "14 -24", "0 0"], 2.6, x / 500))
    # estuche con los huecos vacíos
    estuche = r(120, 1120, 784, 250, "#2a3350", 10, 30)
    for x in (230, 372, 652, 794):
        estuche += r(x - 46, 1150, 92, 190, "#121830", 8, 40)
    frasco = vial(uid, 530, 640, 1.55, giro=8)
    mano = mano_grande(430, 800, -18, 1.3, ROJO, ROJO, "puno", -1, 640)
    red = "".join(p_(f"M {x} {y} q 30 34 10 96", borde=5, color="#5e0d18") for x, y in ((150, 846), (230, 820), (310, 794)))
    red += p_("M 40 930 L 420 806", borde=5, color="#5e0d18")
    conjunto = vaiven(frasco + mano + red, 4, 14, 2.0)
    entra = mueve(conjunto, [0, 0.55], ["-40 280", "0 0"], dur)
    brillos = "".join(aparece(en(x, y, forma("M 0 -40 L 9 -9 L 40 0 L 9 9 L 0 40 L -9 9 L -40 0 L -9 -9 Z", "#ffffff", 0), s), t)
                      for x, y, s, t in ((660, 470, 1.0, 0.5), (390, 560, 0.6, 0.9), (690, 800, 0.7, 1.3)))
    return Plano(uid, dur, esc.Capas(fondo, estuche, ""), actores=[(entra, None)], delante=brillos,
                 atmosfera=atm.polvo(17, 30, "#bff0ff", 250, 1200, 0.8),
                 rotulos=[rotulo("ÚLTIMA DOSIS", 290, 70, caja="#1678a8", t=0.35)],
                 vineta=0.62, foco=(530, 680), t_foto=1.6)


def S018():
    """La balanza: en un plato la tía May, en el otro la ciudad entera."""
    uid, dur = "S018", DUR["S018"]
    fondo = (f'<defs><clipPath id="{uid}i"><rect x="-200" y="-200" width="712" height="1900"/></clipPath>'
             f'<clipPath id="{uid}d"><rect x="512" y="-200" width="712" height="1900"/></clipPath></defs>'
             f'<g clip-path="url(#{uid}i)">{cielo(uid + "a", "#3a1a44", "#8a4a86", "#d8889a", 1500)}</g>'
             f'<g clip-path="url(#{uid}d)">{cielo(uid + "b", "#10245a", "#2f6ab0", "#8ac0e0", 1500)}</g>'
             + atm.brillo(uid + "h", 512, 420, 420, 380, "#ffe6a0", 0.6))
    pie = (forma("M 484 430 L 540 430 L 556 1180 L 468 1180 Z", ORO, 10) + forma("M 330 1270 Q 512 1110 694 1270 Z", ORO, 10))
    # May (retrato) y la ciudad
    cid = f"{uid}may"
    may = (circ(0, 0, 148, "#f0c8d4") + f'<clipPath id="{cid}"><circle r="146"/></clipPath><g clip-path="url(#{cid})">'
           + fijo(MAY_ENFERMA, POSES["de_pie"].con(cabeza_ladeo=-9), 0, 580, 0.96, uid + "m", 8, ENFERMA, respira=True)
           + "</g>" + f'<circle r="148" fill="none" stroke="{TINTA}" stroke-width="12"/>')
    cid2 = f"{uid}ciu"
    city = (circ(0, 0, 148, "#ffc87a") + f'<clipPath id="{cid2}"><circle r="146"/></clipPath><g clip-path="url(#{cid2})">'
            + esc.edificios(150, 51, 90, 230, "#3c2a6a", "#ffe08a", 0.4, x0=-160, x1=160, ancho=(40, 70), borde=4))
    for i, x in enumerate((-90, -30, 34, 96)):
        col = ("#d8434a", "#3a9a7a", "#e0a23a", "#4a6ad0")[i]
        city += (forma(f"M {x - 28} 160 Q {x - 28} 76 {x} 76 Q {x + 28} 76 {x + 28} 160 Z", col, 7)
                 + circ(x, 52, 27, ("#eab896", "#a86c48")[i % 2], 7))
    city += "</g>" + f'<circle r="148" fill="none" stroke="{TINTA}" stroke-width="12"/>'
    platos = ""
    for x, dentro, sig, nombre, col in ((268, may, 1, "ELLA", "#8a2a5a"), (756, city, -1, "LA CIUDAD", "#1a3a7a")):
        colgante = (p_(f"M 0 0 L -130 320 M 0 0 L 130 320", borde=9, color="#f0cc6a")
                    + forma("M -176 540 Q 0 610 176 540 L 150 576 Q 0 640 -150 576 Z", ORO, 10)
                    + en(0, 392, dentro) + cartel(0, 640, 300 if len(nombre) > 5 else 190, 74, nombre, 40, col))
        # el brazo de la balanza gira ±9º: cada plato sube y baja sin inclinarse
        ys = [f"{x} {f(470 + sig * d)}" for d in (0, -48, 48, 0)]
        platos += g(colgante, transforma("translate", [0, 0.6, 1.8, 3.0], ys, dur, SUAVE))
    barra = g(forma("M 252 452 H 772 V 488 H 252 Z", ORO, 10),
              transforma("rotate", [0, 0.6, 1.8, 3.0], ["0 512 470", "11.1 512 470", "-11.1 512 470", "0 512 470"], dur, SUAVE))
    remate = circ(512, 440, 46, ORO, 10) + vaiven(vial(uid + "r", 512, 300, 0.56), 0, 12, 1.5)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(pie + barra + platos + remate, None)],
                 atmosfera=atm.polvo(18, 30, "#ffe9b0", 250, 1300, 0.7), vineta=0.55, foco=(512, 700), t_foto=1.3)


def S019():
    """Americano: Peter entrega la cura; la ciudad amanece detrás y a él se le cae una lágrima."""
    uid, dur = "S019", DUR["S019"]
    fondo, medio = nueva_york(uid, 960, "oro", 23, (200, 640))
    medio += r(X0, 1100, X1 - X0, 600, "#3a2440", 8)
    base = POSES["de_pie"].con(brazo_a=((14, 6), (8, 18)), mano_a="puno", brazo_b=((12, 40), (-30, 96)),
                               mano_b="sujeta", cabeza_baja=20, cabeza_ladeo=-6)
    entrega = base.con(brazo_b=((40, 56), (62, 74)), cabeza_baja=6, cabeza_ladeo=5)
    pe = Actor(PETER_TRAJE, base, Vista(giro=24), LLORA, (0, 0.6), borde="#ffd070", luz=1,
               claves=[(0.45, {}), (1.4, {"pose": entrega, "mirada": (0.7, 0)})], parpadeos=(1.9,))
    enc = Encuadre(350, 1450, 1.34)
    maquina = (r(720, 640, 300, 640, "#dfe6f2", 11, 30) + r(752, 690, 190, 150, "#163052", 9, 14)
               + r(826, 712, 42, 106, VERDE, 0, 6) + r(794, 744, 106, 42, VERDE, 0, 6)
               + r(746, 880, 160, 150, "#10202c", 10, 26) + atm.brillo(uid + "m", 826, 955, 150, 150, "#4ad8ff", 0.8)
               + "".join(circ(x, 1090, 18, c, 6) for x, c in ((770, "#d8434a"), (826, "#e0a23a"), (882, VERDE))))
    esq0 = Actor(PETER_TRAJE, base, Vista(giro=24)).esqueleto()
    ax, ay = enc.punto(esq0.marca("mano_b"))
    bx, by = enc.punto(pe.esqueleto().marca("mano_b"))
    frasco = mueve(en(bx + 26, by - 14, vial(uid, 0, 0, 0.5, giro=20)), [0, 0.45, 1.4],
                   [f"{f(ax - bx)} {f(ay - by)}"] * 2 + ["0 0"], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(maquina, None), (pe, enc), (frasco, None)],
                 atmosfera=atm.polvo(19, 36, "#ffe9a0", 250, 1300, 0.8), vineta=0.52, foco=(512, 700), t_foto=2.2)


def S020():
    """El adiós: May en la cama, Peter a su lado, las manos juntas; y la pregunta."""
    uid, dur = "S020", DUR["S020"]
    fm = habitacion_hospital(uid, 780, "#7a6a8a")
    medio = fm[1] + atm.brillo(uid + "a", 660, 520, 520, 520, "#ffd9a0", 0.55) + cama(900)
    may_p = POSES["de_pie"].con(brazo_a=((34, 58), (-14, 84)), mano_a="relajada", brazo_b=((12, 20), (-10, 40)),
                                cabeza_ladeo=-9, cabeza_baja=6)
    descansa = may_p.con(cabeza_ladeo=-15, cabeza_baja=12)
    may = Actor(MAY_ENFERMA, may_p, Vista(giro=-24), TIERNA, (-0.6, 0), borde="#ffd9a0", luz=1, parpadeos=(1.3,),
                claves=[(0.4, {}), (1.4, {"pose": may_p.con(cabeza_ladeo=-11)}), (3.2, {}),
                        (4.4, {"pose": descansa})], fase=0.6)
    pe_p = POSES["de_pie"].con(brazo_b=((34, 58), (-14, 84)), mano_b="sujeta", brazo_a=((12, 20), (-4, 50)),
                               torso=10, cabeza_baja=14, cabeza_ladeo=8)
    pe = Actor(PETER_TRAJE, pe_p.con(cabeza_baja=4, cabeza_ladeo=2), Vista(giro=28), LLORA, (0.6, 0),
               claves=[(0.2, {}), (1.1, {"pose": pe_p})], parpadeos=(2.2,))
    enc_m = Encuadre(690, 1400, 1.08)
    mx, my = enc_m.punto(may.esqueleto().marca("mano_a"))
    s = 1.12
    lx, ly = pe.esqueleto().marca("mano_b")
    px, py = 292, 1420
    enc_p = Encuadre(px, py, s)
    # las manos se encuentran en un punto fijo, por encima de la manta
    jx, jy = 500, 985
    brazo_m = union_svg([((mx, my), 30, (jx + 46, jy), 26)], MAY.color)
    brazo_p = union_svg([((px + lx * s, py + ly * s), 32, (jx - 56, jy + 6), 28)], ROJO)
    palma = union_svg([((jx - 60, jy + 16), 40, (jx + 24, jy + 26), 36)], ROJO)
    suya = union_svg([((jx + 80, jy - 6), 30, (jx - 22, jy - 8), 33)], MAY_ENFERMA.piel)
    dedos = "".join(union_svg([((jx - 34 + i * 27, jy + 48), 14, (jx - 30 + i * 27, jy + 12), 12)], ROJO)
                    for i in range(3))
    pulgar = union_svg([((jx + 70, jy - 32), 16, (jx + 12, jy - 34), 13)], MAY_ENFERMA.piel)
    juntas = palma + suya + dedos + pulgar
    manos_ = vaiven(brazo_m + brazo_p + juntas, 0, 5, 2.6)
    luz = atm.brillo(uid + "j", jx, jy, 170, 120, "#ffe9b0", 0.55)
    return Plano(uid, dur, esc.Capas(fm[0], medio, ""), actores=[(may, enc_m), (pe, enc_p)],
                 delante=manta(1010, "#8a78b0") + luz + manos_,
                 atmosfera=atm.polvo(20, 40, "#ffe9c0", 250, 1300, 0.8),
                 rotulos=[rotulo("¿ELLA O LA CIUDAD?", 290, 60, caja="#f0c23b", t=2.4)],
                 vineta=0.62, foco=(520, 720), t_foto=3.6)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

def _lamina(cuerpo, color, sombras, y=1300):
    suelos = "".join(f'<ellipse cx="{x}" cy="{y + 8}" rx="{rx}" ry="28" fill="#05040f" opacity="0.18"/>'
                     for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" '
            f'height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{color}"/>{suelos}{cuerpo}</svg>')


def hoja_personaje(nombre):
    pie = POSES["de_pie"]
    uid = "hoja" + nombre
    if nombre == "peter":
        cuerpo = (fijo(PETER, pie, 285, 1280, 1.1, uid + "a", 10, SONRISA)
                  + fijo(SPIDEY, POSES["decidido"], 745, 1280, 1.1, uid + "b", -10, "determinacion")
                  + texto(285, 1400, "PETER", 54, "#1c2746") + texto(745, 1400, "SPIDER-MAN", 50, ROJO))
        return _lamina(cuerpo, "#eef0f4", ((285, 180), (745, 180)), 1280)
    if nombre == "otto":
        brazos = cuatro_brazos(742, 850, ABANICO, 4.0, 0.52)
        cuerpo = (fijo(OTTO, pie, 260, 1280, 1.05, uid + "a", 10, SONRISA) + brazos
                  + fijo(OCK, POSES["decidido"], 742, 1280, 1.05, uid + "b", -8, "determinacion")
                  + texto(260, 1400, "OTTO", 54, "#1c2746") + texto(742, 1400, "OCTOPUS", 54, "#2f5a3a"))
        return _lamina(cuerpo, "#eef0f4", ((260, 180), (742, 180)), 1280)
    if nombre == "siniestros":
        v = villanos(uid, 4.0)
        pose = POSES["brazos_cruzados"]
        y_o = _altura_ojos(OCK, pose, 1300, 0.9)
        brazos = cuatro_brazos(512, y_o + 190, [((-150, -220), (-260, -250), (-210, -120)), ((150, -220), (260, -250), (210, -120)),
                                                ((-220, 40), (-230, 200), (-270, 130)), ((220, 40), (230, 200), (270, 130))],
                               4.0, 0.8)
        cuerpo = en(0, 90, v["buitre"] + v["electro"] + v["negativo"] + v["escorpion"] + v["rhino"])
        cuerpo += (brazos + _villano(uid + "ock", OCK, pose, 512, 1300, 0.9, ORO)
                   + _ojos(uid + "ocko", 512, y_o, 0.9, "#9dff7a", 38))
        return _lamina(cuerpo, "#c8546a", ((512, 420),))
    p, expr = {"may": (MAY, SONRISA), "norman": (NORMAN, ARROGANTE)}[nombre]
    pose = pie.con(brazo_a=((12, 20), (-24, 80)), brazo_b=((12, 20), (-24, 80))) if nombre == "may" else POSES["brazos_cruzados"]
    cuerpo = fijo(p, pose, 512, 1300, 1.38, uid, 8, expr)
    return _lamina(cuerpo, "#eef0f4", ((512, 250),))


HOJAS = ("may", "norman", "otto", "peter", "siniestros")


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
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=400)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
