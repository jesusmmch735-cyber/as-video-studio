"""
«GTA V: la historia de Franklin»: 18 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/franklin.py                    # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/franklin.py S003 trevor hoja   # algo suelto

Salida: data/ilustraciones/gta_v_la_historia_de_franklin/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Los coches, palmeras, billetes y fogonazos genéricos se toman de `cj.py`.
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
from v2.base import N, G, H, W, TINTA, f, oscuro, claro, capsula, escribir, transforma, ciclo, LLEGA, ARRANCA  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402
from v2.videos.cj import (anim, aparece, destello, fogonazo, palmera, rueda, fijo, busto,  # noqa: E402
                          billetes, lluvia_billetes, _actor_suelto)

RAIZ = AQUI.parents[3]
NOMBRE = "gta_v_la_historia_de_franklin"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-28" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
ORO = "#f0c23b"
VERDE = "#2f8f4e"
ROJO = "#d8343f"


# ================================================================ reparto

FRANKLIN = Personaje("franklin", piel="#7d4c31", pelo=("rapado", "#140e0b"), ojos="#2e1c12",
                     superior="sudadera", color=VERDE, interior="#e9f2e6", pantalon="#26314d",
                     zapatos="#f4f2ec", mandibula="cuadrada", corpulencia=1.03, barba="sombra")
LAMAR = Personaje("lamar", piel="#8a5a3c", pelo=("rapado", "#140e0b"), ojos="#2e1c12", superior="camiseta",
                  color="#e7e2d6", pantalon="#3b4a6b", zapatos="#d8343f", mandibula="fina",
                  corpulencia=0.82, barba="perilla", accesorios=("gorra",))
SIMEON = Personaje("simeon", piel="#d8a481", pelo=("calvo", "#4a342a"), ojos="#3a2418", superior="traje",
                   color="#5b4a78", interior="#f4ecd8", corbata="#d9a52f", pantalon="#463a5e",
                   zapatos="#5a3020", mandibula="redonda", corpulencia=1.12, barba="sombra",
                   accesorios=("laterales", "cejotas", "bigote"))
MICHAEL = Personaje("michael", piel="#e3ad8b", pelo=("engominado", "#3b2a20"), ojos="#4a6a86",
                    superior="traje", color="#80858f", interior="#cfe0f2", corbata="#3d5f8f",
                    pantalon="#6a6f7a", zapatos="#2a1d18", mandibula="cuadrada", corpulencia=1.16,
                    barba="sombra", accesorios=("canas", "arrugas"))
TREVOR = Personaje("trevor", piel="#dca182", pelo=("calvo", "#6a4a34"), ojos="#5a7a5a", superior="camiseta",
                   color="#cdc6ae", pantalon="#6a624c", zapatos="#4a3524", mandibula="fina",
                   corpulencia=1.04, barba="completa_rala",
                   accesorios=("greñas", "cicatriz", "manchas", "ojeras"))
AGENTE = Personaje("agente", piel="#e8bfa2", pelo=("corto", "#231a14"), superior="traje", color="#22242e",
                   interior="#f2f2f2", corbata="#101014", pantalon="#1c1d25", zapatos="#0e0e12",
                   corpulencia=1.1, accesorios=("gafas_sol",))
AGENTE2 = AGENTE.con(nombre="agente2", piel="#8a5a3c", pelo=("rapado", "#120d0a"), corpulencia=1.04)
MILLONARIO = Personaje("millonario", piel="#c98f66", pelo=("engominado", "#cfc9bd"), ojos="#3a5a5a",
                       superior="traje", color="#eadfbe", interior="#2b2440", corbata="#8a2f8f",
                       pantalon="#d8cba6", zapatos="#6a3a1e", mandibula="fina", corpulencia=0.98,
                       accesorios=("cadena_oro",))

ALTURA = {"lamar": 1.02, "simeon": 0.94, "michael": 1.0, "trevor": 0.98}

LOCO = replace(cara.EXPRESIONES["feliz"], ceja_int=12, ceja_ext=-20, ceja_arco=14, parpado=0,
               parpado_inf=0.05, pupila=0.5, boca_ancho=46, comisura_a=-18, comisura_b=-4,
               boca_arriba=-8, boca_abajo=30, ceno=0.8, frente=1)
FALSA = replace(cara.EXPRESIONES["feliz"], parpado=0.3, parpado_inf=0.5, ceja_int=-14, ceja_ext=2,
                boca_ancho=46, comisura_a=-17, comisura_b=-17, boca_abajo=24)
TIBURON = replace(cara.EXPRESIONES["feliz"], ceja_int=14, ceja_ext=-12, parpado=0.42, parpado_inf=0.2,
                  boca_ancho=48, comisura_a=-18, comisura_b=-14, boca_arriba=2, boca_abajo=28,
                  apretados=1)


# ---------------------------------------------------------------- rasgos que la librería no trae

_accesorios_base = cara._accesorios
_torso_base = rig._torso


def _mechon(psi, color, o, lon, alto, ancho, puntas):
    """Pelo lateral: un parche en la longitud `lon` de la cabeza."""
    x, k, _ = cara._proy(lon, psi, 98)
    if math.cos(lon + psi) < -0.2:
        return G()
    w = ancho * (0.35 + 0.65 * k)
    lado = 1 if lon > 0 else -1
    if puntas:
        d = (f"M {f(x - w)} {-alto} L {f(x + lado * 6)} {-alto - 22} L {f(x + w * .4)} {-alto + 2} "
             f"L {f(x + lado * 30)} {-alto + 4} L {f(x + lado * 10)} -30 L {f(x + lado * 32)} -6 "
             f"L {f(x + lado * 8)} 4 L {f(x + lado * 20)} 34 L {f(x - w * .2)} 12 L {f(x - w)} -30 Z")
    else:
        d = (f"M {f(x - w)} {-alto} Q {f(x + lado * 16)} {-alto - 6} {f(x + lado * 8)} -20 "
             f"Q {f(x + lado * 6)} 20 {f(x - w * .2)} 14 Q {f(x - w)} -20 {f(x - w)} {-alto} Z")
    return N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 0.8, stroke_linejoin="round")


def _accesorios(p, psi, o):
    ac = p.accesorios
    c = math.cos(psi)
    ver = 1 if c > -0.1 else 0
    extra = []
    for marca, puntas, alto, ancho, color in (("greñas", True, 62, 26, "#5c3f2a"),
                                              ("laterales", False, 52, 18, "#1d1512")):
        if marca in ac:
            extra += [_mechon(psi, color, o, s * 1.3, alto, ancho, puntas) for s in (-1, 1)]
    if "greñas" in ac:           # cuatro pelos sueltos en la calva
        extra.append(N("path", d="M -30 -104 q 6 -30 30 -34 M 0 -108 q 12 -24 36 -20 M -16 -106 q -18 -22 -40 -14",
                       fill="none", stroke="#5c3f2a", stroke_width=o * 0.7, stroke_linecap="round"))
    if "canas" in ac:
        for s in (-1, 1):
            x, k, vis = cara._proy(s * 1.05, psi, 96)
            extra.append(N("path", d=f"M {f(x)} -64 l {f(s * 3)} 34 M {f(x - s * 11 * k)} -66 l {f(s * 2)} 20",
                           fill="none", stroke="#cfc9c2", stroke_width=o * 1.1, stroke_linecap="round",
                           opacity=vis))
    if "arrugas" in ac:
        for s in (-1, 1):
            x, k, vis = cara._proy(s * 0.45, psi, 88)
            extra.append(N("path", d=f"M {f(x - 16 * k)} 24 q {f(16 * k)} 7 {f(32 * k)} 0", fill="none",
                           stroke=oscuro(p.piel, 0.34), stroke_width=o * 0.6, opacity=vis))
    if "cejotas" in ac:
        for s in (-1, 1):
            x, k, vis = cara._proy(s * 0.42, psi, 87)
            extra.append(N("path", d=f"M {f(x - 26 * k)} -46 Q {f(x)} -62 {f(x + 28 * k)} -46", fill="none",
                           stroke="#1d1512", stroke_width=o * 2.0, stroke_linecap="round", opacity=vis))
    return G(_accesorios_base(p, psi, o), *extra)


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    anc = p.corpulencia
    if "manchas" in p.accesorios:
        manchas = []
        for x, y, rx, col in ((-30, 118, 22, "#8a7448"), (26, 60, 30, "#7a5a3a"), (-6, 26, 16, "#8a7448"),
                              (38, 140, 12, "#7a5a3a")):
            pts = [esq.xy(esq._torso((x * anc + rx * (0.45 + 0.75 * (i % 3) / 2) * math.cos(i * 0.7),
                                      y + rx * (0.5 + 0.5 * ((i + 1) % 2)) * math.sin(i * 0.7), 46)))
                   for i in range(9)]
            manchas.append(N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + " Z",
                             fill=col, opacity=0.7))
        return G(base, G(*manchas, clip_path=f"url(#{uid}t)"))
    if "cadena_oro" in p.accesorios:
        pts = [esq.xy(esq._torso((x * anc, y, z))) for x, y, z in ((-26, 188, 34), (0, 132, 52), (26, 188, 34))]
        d = f"M {f(pts[0][0])} {f(pts[0][1])} Q {f(pts[1][0])} {f(pts[1][1])} {f(pts[2][0])} {f(pts[2][1])}"
        return G(base, N("path", d=d, fill="none", stroke=ORO, stroke_width=9, stroke_linecap="round",
                         opacity=1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0))
    return base


cara._accesorios = _accesorios
rig._torso = _torso


# ================================================================ utilidades

def entra(t, dx, dy=0, dur=4.0, largo=0.5):
    """Traslación de entrada: fuera hasta `t`, llega frenando."""
    return transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, LLEGA)


def sombra(x, y, rx):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{f(rx * 0.14)}" fill="#05040f" opacity="0.45"/>'


def texto(x, y, t, tam, color="#1d2a4a", ancla="middle", mas=""):
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="Arial Black, Arial" '
            f'font-weight="900" font-size="{tam}" fill="{color}"{mas}>{t}</text>')


def chispas(puntos, color="#fffbe6"):
    out = ""
    for x, y, s, b in puntos:
        out += (f'<g transform="translate({x} {y}) scale({s})"><g>{ciclo("scale", ["0.1", "1", "0.1"], 1.1, b)}'
                f'<path d="M 0 -34 L 7 -7 L 34 0 L 7 7 L 0 34 L -7 7 L -34 0 L -7 -7 Z" fill="{color}" '
                f'stroke="{TINTA}" stroke-width="4"/></g></g>')
    return out


def pistola_grande(uid, x, y, s=1.0, manga="#80858f", piel=None, giro=0, codo=(760, 420), hombro=None):
    """
    Pistola de perfil empuñada; la boca del cañón está en (x, y) y mira a la izquierda.
    `codo` y `hombro` van en coordenadas de la pistola; sin `hombro` el brazo sale del cuadro.
    """
    piel = piel or MICHAEL.piel

    def cap(a, ra, b, rb, color):
        d = capsula(a, ra, b, rb)
        return (f'<path d="{d}" fill="{color}" stroke="{TINTA}" stroke-width="14"/>'
                f'<path d="{d}" fill="{color}"/>')

    g = ((cap(hombro, 105, codo, 108, manga) if hombro else "")
         + cap(codo, 108 if hombro else 120, (392, 176), 80, manga)
         + cap((405, 186), 74, (330, 128), 56, piel)
         + p_("M 236 56 L 356 46 L 396 232 L 300 252 Z", "#2a2e3c", 11)
         + p_("M 0 -40 H 356 L 376 -14 V 58 H 250 L 232 72 H 40 L 6 46 Z", "#454b60", 11)
         + p_("M 14 -26 H 350", borde=10, color="#aab3cc")
         + p_("M 286 -30 v 56 M 308 -30 v 56 M 330 -30 v 56", borde=7)
         + '<circle cx="22" cy="10" r="17" fill="#0e0f16"/>'
         + p_("M 170 70 Q 164 148 254 138", borde=15, color="#2a2e3c")
         + cap((300, 100), 34, (206, 106), 22, piel)
         + "".join(cap((390 - i * 6, 150 + i * 46), 34, (262 - i * 2, 138 + i * 46), 27, piel) for i in range(3))
         + cap((372, 74), 36, (262, 34), 25, piel))
    return f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">{g}</g>'


# ---------------------------------------------------------------- fondos

_CIELOS = {
    "ocaso": ("#4a2f7a", "#e0607a", "#ffc46a"),
    "dorado": ("#3f7fc0", "#f2a878", "#ffe3a0"),
    "noche": ("#0c1030", "#332660", "#a8507a"),
}


def cielo(uid, hz, hora="ocaso", sol=(760, None), nubes=True):
    a, b, c = _CIELOS[hora]
    sx, sy = sol[0], sol[1] if sol[1] is not None else hz - 210
    out = (esc._grad(f"{uid}cielo", [(0, a), (0.6, b), (1, c)])
           + r(esc.X0, -200, esc.X1 - esc.X0, hz + 260, f"url(#{uid}cielo)")
           + atm.brillo(uid + "sol", sx, sy, 320, 320, "#fff0b8", 0.8)
           + f'<circle cx="{sx}" cy="{sy}" r="84" fill="{"#f2efd8" if hora == "noche" else "#ffefb0"}"/>')
    if nubes:
        for i, (x, y, s) in enumerate(((170, 330, 1.0), (640, 210, 0.7), (900, 470, 0.85))):
            out += (f'<g opacity="0.45"><path d="M {x} {y} c {30 * s} {-40 * s} {90 * s} {-34 * s} {110 * s} {-6 * s} '
                    f'c {40 * s} {-22 * s} {90 * s} 0 {86 * s} {24 * s} l {-216 * s} {8 * s} Z" fill="#ffd9c8"/>'
                    f'{ciclo("translate", ["0 0", f"{40 - i * 30} 0", "0 0"], 9 + i)}</g>')
    return out


def colinas(uid, hz, cartel=True, noche=False, cx=330):
    """Colinas de Vinewood: dos lomas con casas y el cartel blanco."""
    c1, c2 = ("#2b2752", "#1c1a38") if noche else ("#8a5a7a", "#59406a")
    loma1 = (f"M {esc.X0} {hz - 150} C 60 {hz - 330} 230 {hz - 380} 390 {hz - 300} C 560 {hz - 220} 640 {hz - 300} "
             f"800 {hz - 280} C 960 {hz - 250} 1060 {hz - 170} {esc.X1} {hz - 190} V {hz + 20} H {esc.X0} Z")
    loma2 = (f"M {esc.X0} {hz - 90} C 120 {hz - 150} 300 {hz - 40} 460 {hz - 110} C 620 {hz - 190} 800 {hz - 150} "
             f"{esc.X1} {hz - 60} V {hz + 20} H {esc.X0} Z")
    out = p_(loma1, c1, 6)
    if cartel:
        letras = "".join(
            f'<g transform="translate({cx - 217 + i * 62} {hz - 262 + (i % 3) * 5}) rotate({(i % 3 - 1) * 3})">'
            f'<path d="M -14 4 v 30 M 14 4 v 30" stroke="#5a3a5a" stroke-width="5"/>'
            f'{texto(0, 0, ch, 62, "#fbf7ea", mas=f" stroke={chr(34)}{TINTA}{chr(34)} stroke-width={chr(34)}8{chr(34)} paint-order={chr(34)}stroke{chr(34)}")}</g>'
            for i, ch in enumerate("VINEWOOD"))
        out += letras
    out += p_(loma2, c2, 6)
    rnd = random.Random(8)
    for i in range(38):
        x, y = rnd.uniform(0, W), rnd.uniform(hz - 100, hz - 12)
        anim_ = (f'<animate attributeName="opacity" dur="{rnd.uniform(1.6, 3):.1f}s" repeatCount="indefinite" '
                 'values="1;0.3;1"/>') if i % 4 == 0 else ""
        out += r(x, y, 12, 9, "#ffd98a", extra=anim_)
    return out


def calle(uid, hz, hora="ocaso", cartel=True, cx=330):
    """Los Santos: cielo, colinas, palmeras, acera y calzada."""
    fondo = cielo(uid, hz, hora, (780, hz - 440)) + colinas(uid, hz, cartel, hora == "noche", cx)
    medio = [palmera(110, hz + 20, 520, -44, 0.95, "#2f6b4a", fase=0.3),
             palmera(930, hz + 20, 620, 30, 1.0, "#2f6b4a", fase=1.5),
             r(esc.X0, hz, esc.X1 - esc.X0, 120, "#d8b592", 6),
             r(esc.X0, hz + 120, esc.X1 - esc.X0, H, "#4c4260", 8)]
    for x in range(-200, 1200, 260):
        medio.append(p_(f"M {x} {hz + 420} h 130 l -12 30 h -140 Z", ORO, op=0.8))
    return esc.Capas(fondo, "".join(medio), "")


# ---------------------------------------------------------------- coches

def deportivo(x, y, s, color, dentro="", gira=0.0, uid="d", voltear=False):
    """Cupé de lujo de perfil (morro a la derecha); las ruedas apoyan en `y`."""
    cuerpo = ("M -356 -62 L -354 -140 Q -340 -176 -262 -180 L -176 -188 Q -96 -262 20 -266 "
              "Q 124 -266 206 -188 L 312 -170 Q 366 -154 362 -106 L 354 -62 Z")
    cid = f"{uid}luna{int(abs(x))}"
    luna = "M -138 -186 Q -76 -244 18 -246 Q 106 -246 168 -186 Z"
    g = [f'<ellipse cx="0" cy="0" rx="390" ry="28" fill="#05040f" opacity="0.45"/>',
         p_(cuerpo, color, 10),
         p_(luna, "#232a44", 8),
         f'<clipPath id="{cid}"><path d="{luna}"/></clipPath><g clip-path="url(#{cid})">{dentro}'
         '<path d="M -120 -186 L -54 -250 L -18 -250 L -84 -186 Z" fill="#ffffff" opacity="0.25"/></g>',
         p_(luna, "none", 8), p_("M 6 -246 V -186", borde=9),
         p_("M -340 -132 Q 0 -150 350 -124", borde=9, color=claro(color, 0.45)),
         p_("M -346 -92 H 350", borde=16, color=oscuro(color, 0.4)),
         p_("M -130 -176 Q -150 -120 -120 -94 M 110 -176 Q 120 -130 100 -94", borde=6),
         r(30, -164, 46, 11, "#e8e8ee", 3, 4),
         p_("M 300 -160 Q 348 -152 356 -128 L 312 -130 Z", "#fff0b0", 6),
         r(-358, -152, 30, 28, "#e8404a", 6, 6),
         p_("M -360 -176 L -300 -200 L -262 -192", borde=14, color=color),
         rueda(-222, -62, 68, gira), rueda(228, -62, 68, gira)]
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(-s if voltear else s)} {f(s)})">{"".join(g)}</g>'


def luneta(uid, hz=760):
    """Habitáculo mirando hacia atrás: la luneta con el atardecer que se aleja."""
    d = f"M 120 {hz - 90} Q 150 {hz - 470} 512 {hz - 490} Q 874 {hz - 470} 904 {hz - 90} Z"
    vista = (cielo(uid, hz - 110, "ocaso", (700, hz - 260), False) + colinas(uid, hz - 80, False)
             + "".join(palmera(x, hz - 90, a, i, 0.55, "#33305a", "#2a2040", x / 200)
                       for x, a, i in ((230, 260, -20), (800, 300, 18)))
             + r(esc.X0, hz - 100, esc.X1 - esc.X0, 300, "#3a3050"))
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#2a2038")
             + f'<clipPath id="{uid}luneta"><path d="{d}"/></clipPath><g clip-path="url(#{uid}luneta)">{vista}</g>'
             + p_(d, "none", 22))
    for x in (90, 934):
        fondo += p_(f"M {x} -100 Q {x + (512 - x) * .12} {hz - 250} {x} {hz + 200}", borde=60, color="#171022")
    fondo += r(esc.X0, hz - 80, esc.X1 - esc.X0, H, "#3a2a44", 10)
    medio = ""
    for x in (60, 700):
        medio += r(x, hz + 10, 264, 700, "#54385a", 11, 90)
        medio += r(x + 40, hz + 70, 184, 520, "#6a4870", 8, 60)
    return esc.Capas(fondo, medio, "")


def volante(cx, cy, rad):
    return "".join(f'<path d="M {cx - rad} {cy} a {rad} {rad} 0 0 1 {2 * rad} 0" fill="none" stroke="{c}" '
                   f'stroke-width="{g}" stroke-linecap="round"/>' for c, g in ((TINTA, 62), ("#4a3a58", 40)))


def salpicadero(y):
    return (p_(f"M {esc.X0} {y + 30} Q 512 {y - 60} {esc.X1} {y + 30} V {H + 120} H {esc.X0} Z", "#1c1428", 12)
            + p_(f"M {esc.X0} {y + 70} Q 512 {y - 14} {esc.X1} {y + 70}", borde=10, color="#6a4870"))


# ---------------------------------------------------------------- concesionario y joyería

def cartel_simeon(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + r(-300, -76, 600, 152, "#1d2a4a", 10, 18)
            + r(-284, -62, 568, 124, "none", 0, 12).replace('fill="none"', f'fill="none" stroke="{ORO}" stroke-width="6"')
            + texto(0, -6, "AUTOS DE LUJO", 48, "#fbf7ea") + texto(0, 50, "SIMEON", 58, ORO) + "</g>")


def fachada(uid, hz):
    """El concesionario por fuera: cristalera, cartel y explanada."""
    fondo = cielo(uid, hz - 300, "dorado", (180, hz - 560)) + colinas(uid, hz - 260, False)
    medio = [palmera(80, hz, 640, -30, 1.0, "#2f6b4a", fase=0.2),
             r(150, hz - 520, 900, 520, "#e8dcc8", 10, 8), r(130, hz - 560, 940, 60, "#c9b89a", 9, 8),
             r(200, hz - 340, 800, 340, "#5a86a8", 10)]
    for x in (200, 360, 520, 680, 840):
        medio.append(p_(f"M {x} {hz - 340} V {hz}", borde=9))
        medio.append(p_(f"M {x + 30} {hz - 300} L {x + 100} {hz - 320} L {x + 40} {hz - 100} Z", "#ffffff", op=0.18))
    medio += [cartel_simeon(600, hz - 432, 0.96),
              r(esc.X0, hz, esc.X1 - esc.X0, H, "#8d7f8e", 8)]
    for i, col in enumerate(("#d8343f", ORO, "#3b7bff", "#f4f1e8") * 3):
        x = 40 + i * 92
        medio.append(p_(f"M {x} {hz - 600 + (i % 2) * 6} l 56 4 l -28 46 Z", col, 5))
    medio.append(p_(f"M {esc.X0} {hz - 604} Q 512 {hz - 580} {esc.X1} {hz - 604}", borde=5))
    return esc.Capas(fondo, "".join(medio), "")


def interior_venta(uid, hz=840, roto=False, cartel=True):
    """La sala de ventas por dentro, con los ventanales a la calle."""
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, hz + 220, "#c9a98a")
             + f'<clipPath id="{uid}vent"><rect x="90" y="{hz - 560}" width="844" height="470"/></clipPath>'
             + f'<g clip-path="url(#{uid}vent)">' + cielo(uid, hz - 130, "dorado", (240, hz - 330))
             + colinas(uid, hz - 90, False) + palmera(800, hz - 80, 360, 20, 0.7, "#2f6b4a") + "</g>"
             + r(90, hz - 560, 844, 470, "none", 16)
             + "".join(p_(f"M {x} {hz - 560} v 470", borde=12) for x in (370, 654))
             + r(esc.X0, hz + 10, esc.X1 - esc.X0, H, "#6a5a6e", 8))
    if roto:
        hueco = (f"M 420 {hz - 90} L 380 {hz - 250} L 468 {hz - 300} L 430 {hz - 420} L 560 {hz - 380} L 640 {hz - 500} "
                 f"L 690 {hz - 340} L 800 {hz - 390} L 760 {hz - 260} L 850 {hz - 190} L 790 {hz - 90} Z")
        fondo += p_(hueco, "#ffd9a0", 10)
        fondo += p_(f"M 420 {hz - 250} L 200 {hz - 330} M 560 {hz - 380} L 500 {hz - 540} M 800 {hz - 390} L 910 {hz - 500}",
                    borde=6, color="#e8f4ff")
    medio = cartel_simeon(512, hz - 650, 0.82) if cartel else ""
    return esc.Capas(fondo, medio, "")


def joya(x, y, s, color):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({s})">'
            + p_("M -30 -10 L -16 -28 H 16 L 30 -10 L 0 24 Z", color, 6)
            + p_("M -30 -10 H 30 M -16 -28 L -6 -10 L 0 24 L 6 -10 L 16 -28", borde=4)
            + "</g>")


def joyeria(uid, hz=800):
    fondo = (esc._grad(f"{uid}pared", [(0, "#2a1a4a"), (1, "#7a3a62")])
             + r(esc.X0, -200, esc.X1 - esc.X0, hz + 420, f"url(#{uid}pared)"))
    for x in (70, 390, 710):
        fondo += r(x, hz - 420, 244, 330, "#2a1c3c", 10, 16) + r(x + 16, hz - 404, 212, 298, "#8fb8e0", 6, 8)
        for i in range(3):
            fondo += r(x + 16, hz - 320 + i * 90, 212, 14, "#2a1c3c")
            fondo += joya(x + 70 + (i % 2) * 40, hz - 342 + i * 90, 0.9, ("#7ae0ff", "#ff7aa8", "#ffe27a")[i])
    fondo += r(esc.X0, hz + 40, esc.X1 - esc.X0, H, "#3a2a4a", 8)
    medio = (r(250, hz - 560, 524, 100, "#1c1230", 9, 14) + texto(512, hz - 490, "JOYERÍA", 66, ORO)
             + atm.brillo(uid, 512, hz - 510, 360, 120, ORO, 0.35, parpadeo=2.4))
    for x, col, b in ((110, "#ff3b47", 0), (914, "#3b7bff", 0.35)):
        medio += (f'<g><animate attributeName="opacity" dur="0.7s" begin="{-b}s" repeatCount="indefinite" '
                  f'calcMode="discrete" values="1;0.15"/>{atm.brillo(uid + str(x), x, hz - 560, 300, 260, col, 0.7)}</g>')
    return esc.Capas(fondo, medio, "")


def vitrina(uid, x, y, rota=True):
    out = r(x, y, 330, 70, "#8fb8e0", 9, 8) + r(x + 14, y + 70, 302, 330, "#2a1c3c", 9)
    for i in range(5):
        out += joya(x + 45 + i * 60, y + 34, 0.8, ("#7ae0ff", "#ff7aa8", "#ffe27a")[i % 3])
    if rota:
        out += p_(f"M {x + 60} {y} l 40 34 l -20 36 M {x + 100} {y + 34} l 80 -10 l 60 30 M {x + 180} {y + 24} l 30 -24",
                  borde=6, color="#ffffff")
    return out


def cristales(semilla, x, y, t, dur, n=26, alcance=520):
    """Trozos de luna que salen despedidos desde (x, y) en el instante `t`."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        a, d, s = rnd.uniform(0, math.tau), rnd.uniform(0.35, 1) * alcance, rnd.uniform(14, 44)
        dx, dy = d * math.cos(a), d * math.sin(a) * 0.75 - 80
        fin = f"{f(x + dx)} {f(y + dy + 220)}"
        medio = f"{f(x + dx * .75)} {f(y + dy)}"
        out += (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(t)}s" fill="freeze"/>'
                f'{transforma("translate", [0, t, t + 0.45, t + 1.2], [f"{x} {y}", f"{x} {y}", medio, fin], dur, "0.2 0.6 0.5 1")}'
                f'<g>{transforma("rotate", [t, t + 1.2], ["0", f(rnd.uniform(-320, 320))], dur, LLEGA)}'
                f'<path d="M 0 {f(-s)} L {f(s * .7)} {f(s * .5)} L {f(-s * .5)} {f(s * .3)} Z" fill="#d5f0ff" '
                f'stroke="{TINTA}" stroke-width="4"/></g></g>')
    return out


# ---------------------------------------------------------------- casas

def mansion(uid, hz):
    """Mansión con columnas y seto, para el coche del niño rico."""
    out = [r(180, hz - 400, 700, 400, "#f4e6cc", 10, 6), r(150, hz - 440, 760, 60, "#b8584a", 9, 8),
           p_(f"M 380 {hz - 440} L 530 {hz - 540} L 680 {hz - 440} Z", "#b8584a", 9)]
    for x in (210, 330, 680, 800):
        out += [r(x, hz - 340, 70, 110, "#ffd98a", 7, 30), p_(f"M {x + 35} {hz - 340} v 110", borde=5)]
    out += [r(478, hz - 200, 104, 200, "#6b3f28", 8, 40)]
    for x in (430, 620):
        out.append(r(x, hz - 300, 30, 300, "#fbf7ea", 7, 6))
    for x in range(-100, 1150, 90):
        if not 380 < x < 640:
            out.append(f'<circle cx="{x}" cy="{hz + 4}" r="58" fill="#2f7a4a" stroke="{TINTA}" stroke-width="7"/>')
    return "".join(out)


# ================================================================ planos

def S001():
    """Gancho: Franklin al volante, blanco; una pistola le llega por detrás."""
    uid, dur = "S001", DUR["S001"]
    escena = luneta(uid, 780)
    base = POSES["sentado"].con(brazo_a=((24, 34), (-6, 96)), brazo_b=((24, 34), (-6, 96)),
                                mano_a="puno", mano_b="puno")
    quieto = base.con(cabeza_giro=16, cabeza_ladeo=-9, torso=-3)
    fr = Actor(FRANKLIN, base, Vista(giro=-6), "determinacion", (-0.2, 0), borde="#ffc46a", luz=1,
               parpadeos=(3.5,), claves=[
                   (0.2, {}), (0.65, {"expresion": "sorpresa", "mirada": (0.8, 0)}),
                   (1.3, {"pose": quieto, "expresion": "miedo", "mirada": (0.95, 0.1)}),
                   (2.8, {"mirada": (0.95, 0.1)}), (3.4, {"mirada": (0, 0)})])
    enc = encuadrar("primer", fr.esqueleto(), x=420, ajuste=0.78, dy=130)
    arma = anim("translate", [0, 0.2, 0.75], ["520 90", "520 90", "0 0"], dur, LLEGA,
                f'<g>{ciclo("translate", ["0 0", "-9 3", "0 0"], 1.1)}'
                f'{pistola_grande(uid, 640, 665, 0.82, giro=-4)}</g>')
    cabina = salpicadero(1210) + volante(420, 1270, 250)
    tiembla = ciclo("translate", ["0 0", "0 -7", "0 0"], 0.34)
    return Plano(uid, dur, escena, actores=[(fr, enc)], delante=cabina + arma, mover=tiembla,
                 atmosfera=destello(0.62, "#ffffff", 0.4, 0.22),
                 rotulos=[rotulo("FRANKLIN", 330, 80, t=0.25, caja=VERDE)],
                 vineta=0.72, foco=(470, 650), t_foto=2.0)


def S002():
    """General: Franklin llega con un coche recuperado y le lanza las llaves a Simeon."""
    uid, dur = "S002", DUR["S002"]
    hz = 860
    escena = fachada(uid, hz)
    coche = (f'<g>{transforma("translate", [0, 1.1], ["-820 0", "0 0"], dur, "0.2 0.7 0.3 1")}'
             f'{deportivo(330, 1030, 0.82, ROJO, uid=uid)}'
             f'{atm.humo(uid, 50, 1010, "#e8dccc", 5, 200, 1.4, 1.2)}</g>')
    base = POSES["de_pie"]
    lanza = base.con(brazo_b=((60, 40), (104, 50)), mano_b="abierta", cabeza_giro=14)
    atrapa = base.con(brazo_a=((60, 40), (110, 50)), mano_a="abierta", cabeza_giro=-10)
    fr = Actor(FRANKLIN, base, Vista(giro=28), "neutral", (0.6, 0), borde="#ffe3a0", luz=1, claves=[
        (1.0, {}), (1.6, {"pose": lanza.con(brazo_b=((30, -30), (50, 0))), "expresion": "determinacion"}),
        (1.95, {"pose": lanza, "expresion": "feliz"})])
    si = Actor(SIMEON, base, Vista(giro=-28), "neutral", (-0.6, 0), borde="#ffe3a0", luz=1, fase=0.8, claves=[
        (1.7, {}), (2.4, {"pose": atrapa, "expresion": FALSA}), (3.4, {"pose": atrapa.con(cabeza_ladeo=-8)})])
    e_f, e_s = Encuadre(360, 1195, 0.8), Encuadre(742, 1190, 0.78)
    a = e_f.punto(rig.Esqueleto(FRANKLIN, lanza, fr.vista).marca("mano_b"))
    b = e_s.punto(rig.Esqueleto(SIMEON, atrapa, si.vista).marca("mano_a"))
    cima = ((a[0] + b[0]) / 2, min(a[1], b[1]) - 150)
    llaves = (f'<circle r="20" fill="none" stroke="{TINTA}" stroke-width="16"/>'
              f'<circle r="20" fill="none" stroke="{ORO}" stroke-width="8"/>'
              + p_("M 0 20 v 46 h 18 M 0 46 h 14", borde=16) + p_("M 0 20 v 46 h 18 M 0 46 h 14", borde=8, color=ORO))
    vuelo = aparece(f'<g>{transforma("translate", [0, 1.95, 2.25, 2.55], [f"{f(a[0])} {f(a[1])}"] * 2 + [f"{f(cima[0])} {f(cima[1])}", f"{f(b[0])} {f(b[1] - 20)}"], dur, "0.3 0.2 0.7 0.8")}'
                    f'<g>{transforma("rotate", [1.95, 2.55], ["0", "540"], dur)}{llaves}</g></g>', 1.95, 0.08)
    return Plano(uid, dur, escena, detras=coche,
                 actores=[(sombra(360, 1195, 130), None), (sombra(742, 1190, 130), None),
                          (fr, e_f, entra(0.3, -420, 0, dur, 0.7)), (si, e_s)],
                 delante=vuelo, atmosfera=atm.polvo(3, 20, "#ffe0a0", 500, 1200, 0.6),
                 vineta=0.45, foco=(512, 800), t_foto=2.3)


def S003():
    """Primer plano: la sonrisa falsa de Simeon y el contrato con letra pequeña."""
    uid, dur = "S003", DUR["S003"]
    escena = esc.desenfocar(interior_venta(uid, 900, cartel=False), uid, 7)
    base = POSES["de_pie"]
    ladea = base.con(cabeza_ladeo=10, cabeza_baja=6)
    si = Actor(SIMEON, base, Vista(giro=-8), "feliz", (0, 0), borde="#ffe3a0", luz=1, parpadeos=(1.7,), claves=[
        (0.1, {}), (0.5, {"pose": ladea, "expresion": FALSA}), (1.4, {"mirada": (-0.8, 0.4), "expresion": TIBURON}),
        (2.2, {"mirada": (0, 0), "expresion": FALSA, "pose": base.con(cabeza_ladeo=-8)})])
    enc = encuadrar("primer", si.esqueleto(), x=520, ajuste=0.82, dy=20)
    contrato = (r(-190, -170, 380, 360, "#f8f5ea", 10, 14) + texto(0, -102, "CONTRATO", 46)
                + "".join(r(-150, y, w, 14, "#9a9486", 0, 6) for y, w in ((-70, 300), (-40, 250), (-10, 290)))
                + f'<g>{ciclo("scale", ["1", "1.1", "1"], 0.8)}' + r(-160, 24, 320, 90, ROJO, 8, 12)
                + texto(0, 90, "+89 %", 62, "#ffffff") + "</g>"
                + "".join(r(-150, y, w, 7, "#9a9486", 0, 3) for y, w in ((134, 300), (150, 280), (166, 290))))
    sube = anim("translate", [0, 0.6, 1.0], ["300 1750", "300 1750", "300 1060"], dur, LLEGA,
                anim("rotate", [0.6, 1.2], ["-24", "-8"], dur, LLEGA, contrato))
    brillo_diente = chispas([(578, 752, 0.8, 0.0)])
    return Plano(uid, dur, escena, actores=[(si, enc)], delante=aparece(brillo_diente, 0.6) + sube,
                 rotulos=[rotulo("SIMEON", 320, 78, t=0.15, caja=ROJO)],
                 vineta=0.66, foco=(520, 650), t_foto=2.0)


def S004():
    """Sobre el hombro de Franklin: Simeon le pasa el encargo."""
    uid, dur = "S004", DUR["S004"]
    escena = esc.desenfocar(interior_venta(uid, 780), uid, 4)
    base = POSES["de_pie"]
    senala = base.con(brazo_b=((30, 50), (34, 92)), mano_b="senala", torso=6, cabeza_baja=6)
    si = Actor(SIMEON, base.con(cabeza_baja=2), Vista(giro=-20), "neutral", (-0.5, 0.1), borde="#ffe3a0", luz=1,
               claves=[(0.1, {}), (0.6, {"pose": senala, "expresion": FALSA}),
                       (1.5, {"pose": senala.con(cabeza_ladeo=9), "mirada": (-0.7, 0)}),
                       (2.1, {"expresion": "determinacion"})])
    fr = Actor(FRANKLIN, base, Vista(giro=152), "neutral", penumbra=0.3, borde="#ffc46a", luz=1, fase=0.7,
               claves=[(1.6, {}), (2.2, {"pose": base.con(cabeza_baja=10, cabeza_giro=8)})])
    mesa = (r(330, 1010, 800, 60, "#6b3f2c", 10, 12) + r(370, 1070, 760, 600, "#4a2a1e", 10)
            + detalle.fajo(890, 990, -6, 4, True, 170, 70))
    foto = (r(-160, -120, 320, 240, "#f8f5ea", 9, 10) + r(-140, -102, 280, 170, "#f2b566", 6)
            + deportivo(0, 54, 0.34, ORO, uid=uid + "f") + texto(0, 104, "BUSCADO", 34, ROJO))
    desliza = anim("translate", [0, 0.9, 1.5], ["820 1150", "820 1150", "560 1080"], dur, LLEGA,
                   anim("rotate", [0.9, 1.6], ["18", "-7"], dur, LLEGA, foto))
    return Plano(uid, dur, escena,
                 actores=[(si, Encuadre(690, 1270, 1.02)), (mesa, None), (desliza, None),
                          (fr, Encuadre(215, 1790, 1.65))],
                 atmosfera=atm.polvo(4, 16, "#ffe0a0", 300, 900, 0.6), vineta=0.6, foco=(590, 700), t_foto=2.2)


def S005():
    """General: el deportivo amarillo ante la mansión; Franklin se acerca a hurtadillas."""
    uid, dur = "S005", DUR["S005"]
    hz = 850
    fondo = cielo(uid, hz - 100, "ocaso", (180, hz - 520)) + colinas(uid, hz - 120, False)
    medio = (palmera(70, hz, 640, -20, 1.0, "#2f6b4a") + palmera(970, hz, 560, 16, 0.9, "#2f6b4a", fase=1.2)
             + mansion(uid, hz) + r(esc.X0, hz + 40, esc.X1 - esc.X0, H, "#8d6f7e", 8)
             + p_(f"M 440 {hz + 40} L 120 {H} H 940 L 620 {hz + 40} Z", "#a8899a", 7))
    coche = deportivo(540, 1150, 0.86, ORO, uid=uid)
    brillos = aparece(chispas([(430, 935, 1.0, 0.1), (720, 1000, 0.75, 0.5), (340, 1060, 0.6, 0.8)]), 0.4)
    base = POSES["caminar"].con(torso=28, cabeza_baja=-16, brazo_a=((30, 36), (8, 112)), brazo_b=((30, 10), (10, 70)),
                                mano_a="abierta", mano_b="abierta", cabeza_giro=-20)
    otro = base.con(pierna_a=base.pierna_b, pierna_b=base.pierna_a)
    pasos = [(0.4 * i, {"pose": otro if i % 2 else base}) for i in range(1, 6)]
    pasos += [(2.6, {"pose": base.con(cabeza_giro=-55), "mirada": (-0.8, 0)}),
              (3.1, {"pose": base.con(cabeza_giro=10), "mirada": (0.7, 0)})]
    fr = Actor(FRANKLIN, base, Vista(giro=54), "determinacion", claves=pasos, borde="#ffc46a", luz=1, respira=False)
    avanza = transforma("translate", [0, 2.2], ["-250 0", "0 0"], dur, "0.3 0.4 0.5 1")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=coche + brillos,
                 actores=[(fr, Encuadre(225, 1215, 0.6), avanza)],
                 atmosfera=atm.polvo(5, 20, "#ffd9a0", 500, 1200, 0.6), vineta=0.55, foco=(540, 900), t_foto=2.4)


def parabrisas(uid, cabina):
    """El coche de frente, muy cerca: techo, parabrisas con lo que hay dentro y capó."""
    luna = "M 176 470 Q 200 430 256 426 H 768 Q 824 430 848 470 L 946 930 Q 512 876 78 930 Z"
    return (p_("M 128 470 Q 160 362 260 356 H 764 Q 864 362 896 470 L 1016 950 H 8 Z", ORO, 13)
            + f'<clipPath id="{uid}luna"><path d="{luna}"/></clipPath><g clip-path="url(#{uid}luna)">{cabina}'
              '<path d="M 250 420 L 400 420 L 170 940 L 80 940 Z" fill="#ffffff" opacity="0.13"/>'
              '<path d="M 780 420 L 830 420 L 640 940 L 600 940 Z" fill="#ffffff" opacity="0.1"/></g>'
            + p_(luna, "none", 15)
            + r(440, 424, 144, 52, "#1a1626", 9, 18)
            + p_("M -10 940 Q 512 846 1034 940 L 1080 1330 Q 512 1400 -56 1330 Z", ORO, 13)
            + p_("M 250 912 Q 300 1080 230 1340 M 774 912 Q 724 1080 794 1340", borde=8, color=oscuro(ORO, 0.3))
            + p_("M 60 1070 Q 150 1040 240 1080 L 222 1130 Q 130 1140 66 1122 Z", "#fff4c0", 9)
            + p_("M 964 1070 Q 874 1040 784 1080 L 802 1130 Q 894 1140 958 1122 Z", "#fff4c0", 9)
            + r(300, 1140, 424, 110, "#1c1428", 9, 40)
            + p_("M 330 1178 H 694 M 340 1214 H 684", borde=10, color="#4a3a58")
            + p_("M 70 800 q -90 -20 -96 46 q 30 40 100 22 Z M 954 800 q 90 -20 96 46 q -30 40 -100 22 Z", ORO, 11))


def S006():
    """Desde fuera del parabrisas: Franklin conduce tan feliz y detrás se alza una sombra."""
    uid, dur = "S006", DUR["S006"]
    hz = 650
    fondo = cielo(uid, hz, "noche", (850, 260), False) + colinas(uid, hz + 100, False, True)
    medio = r(esc.X0, hz + 80, esc.X1 - esc.X0, H, "#1c1a30")
    base = POSES["sentado"].con(brazo_a=((22, 34), (-10, 92)), brazo_b=((22, 34), (-10, 92)),
                                mano_a="puno", mano_b="puno")
    fr = Actor(FRANKLIN, base.con(cabeza_ladeo=8), Vista(giro=-4), "feliz", parpadeos=(1.2,), claves=[
        (0.4, {}), (1.0, {"pose": base.con(cabeza_ladeo=-6)}),
        (1.9, {"pose": base.con(cabeza_ladeo=-4), "expresion": "neutral", "mirada": (0.9, -0.3)}),
        (2.4, {"expresion": "sorpresa", "mirada": (0.9, -0.3)})])
    mi = Actor(MICHAEL, POSES["de_pie"].con(cabeza_baja=14), Vista(giro=-14), "furia", (-0.6, 0.2),
               penumbra=0.84, parpadeos=(), claves=[(0.8, {})])
    sube = transforma("translate", [0, 0.8, 1.9], ["0 330", "0 330", "0 0"], dur, "0.3 0.6 0.4 1")
    ojos = "".join(f'<ellipse cx="{x}" cy="{y}" rx="23" ry="11" fill="#fff6dc"/><circle cx="{x - 7}" cy="{y}" r="7" fill="{TINTA}"/>'
                   for x, y in ((655, 601), (726, 601)))
    e_m = Encuadre(700, 1130, 0.8)
    q = e_m.punto(mi.esqueleto().marca("ojos"))
    ojos = f'<g transform="translate({f(q[0] - 691)} {f(q[1] - 601)})">{ojos}</g>'
    cabina = (r(0, 300, W, 700, "#33284a")
              + p_("M 610 420 H 900 V 660 Q 750 600 610 660 Z", "#56407a", 8)
              + f'<g>{sube}{_actor_suelto(uid + "m", mi, e_m, dur)}{aparece(ojos, 1.85, 0.2)}</g>'
              + r(560, 760, 290, 300, "#54385a", 10, 70)
              + _actor_suelto(uid + "f", fr, Encuadre(352, 1250, 1.05), dur)
              + volante(352, 990, 170))
    bote = ciclo("translate", ["0 0", "0 -8", "0 0"], 0.42)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(f'<g>{bote}{parabrisas(uid, cabina)}</g>', None)],
                 atmosfera=destello(1.9, "#ff3040", 0.22, 0.3), vineta=0.72, foco=(560, 640), t_foto=2.8)


def S007():
    """Contrapicado: Michael estalla, pistola en mano."""
    uid, dur = "S007", DUR["S007"]
    escena = luneta(uid, 800)
    base = POSES["de_pie"].con(cabeza_baja=6, brazo_b=((12, -50), (8, -70)))
    grita = replace(cara.EXPRESIONES["furia"], boca_abajo=34, boca_arriba=-18, boca_ancho=48, apretados=0)
    mi = Actor(MICHAEL, base, Vista(giro=-18, picado=-12), "determinacion", (-0.5, 0.2), borde="#ff5a6a", luz=1,
               parpadeos=(3.2,), claves=[
                   (0.1, {}), (0.55, {"pose": base.con(torso=10, cabeza_baja=10, cabeza_ladeo=-6), "expresion": grita}),
                   (1.3, {"expresion": "furia", "pose": base.con(torso=8, cabeza_baja=14, cabeza_ladeo=4)}),
                   (2.2, {"expresion": grita, "pose": base.con(torso=12, cabeza_baja=8, cabeza_ladeo=-7)}),
                   (3.2, {"expresion": "furia"})])
    enc = encuadrar("primer", mi.esqueleto(), x=540, ajuste=0.76, dy=80)
    arma = anim("translate", [0, 0.6], ["-60 420", "0 0"], dur, LLEGA,
                f'<g>{ciclo("translate", ["0 0", "-16 -6", "0 0"], 0.55)}'
                f'{pistola_grande(uid, 110, 1010, 0.82, giro=4, codo=(810, 420), hombro=(940, 90))}</g>')
    tiembla = ciclo("translate", ["0 0", "7 -4", "-6 3", "0 0"], 0.3)
    return Plano(uid, dur, escena, actores=[(mi, enc)], delante=arma, mover=tiembla,
                 atmosfera=destello(0.5, "#ff3040", 0.35, 0.3),
                 rotulos=[rotulo("MICHAEL", 320, 80, t=0.7, caja=ROJO)],
                 vineta=0.74, foco=(540, 650), t_foto=2.5)


def S008():
    """General desde la calle: el deportivo revienta la cristalera y Simeon salta."""
    uid, dur = "S008", DUR["S008"]
    hz = 900
    escena = fachada(uid, hz)
    t0 = 1.0
    pts = [(520, 40), (440, -120), (580, -170), (500, -360), (660, -290), (720, -450), (800, -310),
           (960, -420), (920, -240), (1060, -150), (940, -60), (1010, 40)]
    hueco = "M " + " L ".join(f"{x} {f(hz + min(y, y * 0.75))}" for x, y in pts) + " Z"
    grietas = (f"M 500 {hz - 270} L 420 {hz - 330} M 720 {hz - 335} L 705 {hz - 362} M 960 {hz - 310} L 1020 {hz - 360} "
               f"M 410 {hz - 130} L 260 {hz - 190}")
    roto = aparece(p_(hueco, "#3a2438", 12) + p_(grietas, borde=9, color="#ffffff"), t0, 0.06)
    dentro = (busto(FRANKLIN, 76, -214, 0.4, uid + "f", 0.5, "miedo")
              + busto(MICHAEL, -54, -218, 0.42, uid + "m", 0.45, "furia"))
    coche = deportivo(0, 0, 1.1, ORO, dentro, 0.0, uid)
    # el morro desaparece por el hueco: el coche solo se ve hasta el borde roto
    borde = [(770, -600), (730, -250), (800, -200), (720, -130), (790, -80), (735, -20), (810, 40), (780, 200)]
    corte = (f'<clipPath id="{uid}corte"><path d="M -900 {hz - 600} ' + " ".join(f"L {x} {hz + y}" for x, y in borde)
             + f' L -900 {hz + 200} Z"/></clipPath>')
    astillas = aparece("".join(p_(f"M {x} {hz + y} l {dx} {dy} l {-dx * .2} {34} Z", "#d5f0ff", 6)
                               for x, y, dx, dy in ((730, -250, -90, -30), (720, -130, -70, 10), (735, -20, -100, 24),
                                                    (800, -200, -60, -70))), t0, 0.06)
    pasa = (f'<g>{transforma("translate", [0, 0.02, t0, 1.5], ["-430 1000", "-430 1000", "330 975", "415 970"], dur, "0.4 0.2 0.5 1")}'
            f'<g>{transforma("rotate", [t0, t0 + 0.2, t0 + 0.7], ["0", "-9", "-4"], dur, LLEGA)}{coche}</g></g>')
    base = POSES["de_pie"]
    salta = POSES["manos_arriba"].con(pierna_a=((22, 20), (6, -50)), pierna_b=((24, -6), (10, -70)), torso=-10)
    si = Actor(SIMEON, base, Vista(giro=-34), "neutral", (-0.6, 0), borde="#ffe3a0", luz=1, claves=[
        (t0 - 0.3, {}), (t0 + 0.2, {"pose": salta, "expresion": "miedo"})])
    salto = transforma("translate", [0, t0 - 0.15, t0 + 0.25, t0 + 0.7], ["-40 0", "-40 0", "0 -130", "24 0"], dur, "0.3 0.6 0.5 1")
    sacude = (f'<animateTransform attributeName="transform" type="translate" begin="{t0}s" dur="0.45s" '
              'values="0 0;-22 10;18 -8;-12 5;6 -2;0 0"/>')
    pedazos = cristales(8, 750, hz - 160, t0, dur, 30, 480) + cristales(9, 560, hz - 40, t0 + 0.05, dur, 12, 330)
    ruina = aparece(atm.humo(uid, 690, hz + 30, "#d8ccc0", 6, 330, 2.0, 1.4), t0)
    return Plano(uid, dur, escena, detras=roto,
                 actores=[(f'{corte}<g clip-path="url(#{uid}corte)">{pasa}</g>{astillas}', None),
                          (sombra(830, 1195, 110), None), (si, Encuadre(830, 1195, 0.68), salto)],
                 delante=ruina + pedazos, mover=sacude, atmosfera=destello(t0, "#ffffff", 0.55, 0.22),
                 vineta=0.5, foco=(600, 850), t_foto=1.45)


def S009():
    """Medio de los dos: Franklin despedido; Michael le pone la mano en el hombro."""
    uid, dur = "S009", DUR["S009"]
    escena = interior_venta(uid, 830, roto=True)
    hundido = POSES["de_pie"].con(cabeza_baja=18, cabeza_ladeo=-6, torso=7)
    erguido = POSES["de_pie"].con(cabeza_baja=2, cabeza_giro=16)
    fr = Actor(FRANKLIN, hundido, Vista(giro=10), "tristeza", (0, 0.6), borde="#ffc46a", luz=1, claves=[
        (1.9, {}), (2.6, {"pose": erguido, "expresion": "sorpresa", "mirada": (0.7, -0.1)}),
        (3.6, {"expresion": "determinacion", "mirada": (0.7, -0.1)})])
    base = POSES["de_pie"].con(cabeza_giro=-10)
    mano = base.con(brazo_a=((72, 26), (86, 24)), mano_a="abierta", cabeza_giro=-18, cabeza_ladeo=-7)
    mi = Actor(MICHAEL, base, Vista(giro=-22), "neutral", (-0.6, 0), borde="#ffc46a", luz=1, fase=0.6,
               parpadeos=(2.4,), claves=[(1.0, {}), (1.7, {"pose": mano, "expresion": "feliz"})])
    hoja = (r(-150, -105, 300, 210, "#f8f5ea", 9, 12) + texto(0, -52, "SIMEON", 32)
            + r(-134, -32, 268, 68, ROJO, 7, 10) + texto(0, 17, "DESPEDIDO", 38, "#ffffff")
            + r(-110, 56, 220, 12, "#9a9486", 0, 6) + r(-110, 76, 170, 12, "#9a9486", 0, 6))
    carta = anim("translate", [0, 0.9], ["240 200", "318 1070"], dur, "0.3 0.5 0.4 1",
                 anim("rotate", [0, 0.4, 0.9], ["-50", "14", "-8"], dur, "0.4 0 0.6 1", hoja))
    lejos = deportivo(150, 960, 0.5, ORO, uid=uid) + atm.humo(uid, 250, 880, "#8a8494", 8, 420, 2.8, 1.7)
    return Plano(uid, dur, escena, detras=lejos,
                 actores=[(fr, encuadrar("medio", fr.esqueleto(), x=345, ajuste=0.74, dy=175)),
                          (mi, encuadrar("medio", mi.esqueleto(), x=700, ajuste=0.76, dy=125), entra(0.4, 420, 0, dur, 0.7))],
                 delante=carta,
                 atmosfera=atm.polvo(9, 30, "#ffe0a0", 300, 1200, 0.7),
                 vineta=0.6, foco=(512, 700), t_foto=3.1)


def plano_golpe(uid):
    """Pizarra del atracador: plano de la joyería, fotos y ruta."""
    out = (r(70, 270, 884, 640, "#8a6440", 12, 14) + r(100, 300, 824, 580, "#23527a", 8, 6))
    for x in range(140, 920, 60):
        out += p_(f"M {x} 300 V 880", borde=2, color="#5a8ab0", op=0.6)
    for y in range(340, 880, 60):
        out += p_(f"M 100 {y} H 924", borde=2, color="#5a8ab0", op=0.6)
    out += p_("M 170 420 H 500 V 560 H 620 V 780 H 170 Z M 170 600 H 330 M 420 780 V 690 H 620",
              borde=8, color="#e8f4ff")
    out += texto(335, 390, "JOYERÍA", 44, "#ffffff")
    out += joya(400, 500, 1.4, "#ffe27a") + joya(260, 690, 1.0, "#7ae0ff")
    out += (f'<path d="M 560 860 V 740 H 470 V 650 H 400 V 540" fill="none" stroke="#ff5a5a" stroke-width="13" '
            f'stroke-linecap="round" stroke-dasharray="520" stroke-dashoffset="520">'
            f'<animate attributeName="stroke-dashoffset" begin="0.9s" dur="1.6s" fill="freeze" values="520;0"/></path>')
    out += aparece(p_("M 370 470 L 430 530 M 430 470 L 370 530", borde=16, color="#ff5a5a"), 2.5)
    for x, y, g in ((150, 300, -8), (870, 320, 7)):
        out += (f'<g transform="translate({x} {y}) rotate({g})">' + r(-66, -20, 132, 100, "#f8f5ea", 6, 6)
                + deportivo(0, 60, 0.15, "#3a3f52", uid=uid + str(x)) + '<circle cx="0" cy="-20" r="14" fill="#e8484f"/></g>')
    return out


def S010():
    """Americano: Michael explica el golpe ante la pizarra; Franklin, de espaldas, aprende."""
    uid, dur = "S010", DUR["S010"]
    pared = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#4a3550")
             + atm.brillo(uid, 512, 300, 600, 480, "#ffd98a", 0.55, parpadeo=3.6)
             + r(esc.X0, 1080, esc.X1 - esc.X0, H, "#2c1f34", 8))
    base = POSES["de_pie"]
    senala = base.con(brazo_a=((74, 18), (118, 12)), mano_a="senala", cabeza_giro=10, ladeo=-3)
    mira = base.con(brazo_a=((64, 22), (100, 20)), mano_a="senala", cabeza_giro=-18, cabeza_baja=4)
    mi = Actor(MICHAEL, base, Vista(giro=-6), "determinacion", (0, 0), borde="#ffd98a", luz=1, claves=[
        (0.2, {}), (0.8, {"pose": senala, "mirada": (-0.8, -0.2)}), (1.9, {"pose": senala.con(cabeza_giro=-4)}),
        (2.5, {"pose": mira, "expresion": "feliz", "mirada": (-0.7, 0.3)})])
    fr = Actor(FRANKLIN, base, Vista(giro=160), "neutral", penumbra=0.25, borde="#ffd98a", luz=1, fase=1.0,
               claves=[(1.4, {}), (2.0, {"pose": base.con(cabeza_giro=14, cabeza_baja=-6)}),
                       (3.0, {"pose": base.con(cabeza_giro=4, cabeza_baja=14)}),
                       (3.5, {"pose": base.con(cabeza_giro=4, cabeza_baja=-2)})])
    return Plano(uid, dur, esc.Capas(pared, plano_golpe(uid), ""),
                 actores=[(mi, Encuadre(700, 1560, 1.12)), (fr, Encuadre(225, 1700, 1.25))],
                 atmosfera=atm.polvo(10, 26, "#ffe9b8", 300, 1100, 0.6), vineta=0.66, foco=(450, 620), t_foto=3.0)


def saco(x, y, s):
    """Saco de botín con el símbolo del dólar; la base en (x, y)."""
    return (f'<g transform="translate({f(x)} {f(y)}) scale({s})">'
            + p_("M -40 -150 Q -130 -90 -112 -26 Q -90 6 0 4 Q 92 6 112 -26 Q 130 -90 40 -150 Z", "#b89a68", 10)
            + p_("M -40 -150 L -62 -196 Q 0 -176 62 -196 L 40 -150 Z", "#b89a68", 10)
            + p_("M -44 -150 H 44", borde=16, color="#5a3a24") + texto(0, -40, "$", 92, "#2f6b3a") + "</g>")


def S011():
    """General: Franklin y Michael desvalijan la joyería; Trevor irrumpe."""
    uid, dur = "S011", DUR["S011"]
    hz = 790
    escena = joyeria(uid, hz)
    escena.medio = escena.medio.replace("JOYERÍA", "VANGELICO")
    base = POSES["de_pie"]
    lleno = base.con(brazo_a=((22, 30), (16, 80)), brazo_b=((22, 30), (16, 80)), mano_a="puno", mano_b="puno")
    fr = Actor(FRANKLIN, lleno.con(torso=8), Vista(giro=30), "determinacion", (0.5, 0.3), borde="#ff7aa8", luz=1,
               claves=[(0.5, {"pose": lleno.con(torso=16, cabeza_baja=12)}), (1.0, {"pose": lleno}),
                       (1.9, {"pose": lleno.con(cabeza_giro=24), "expresion": "sorpresa", "mirada": (0.8, 0)})])
    mi = Actor(MICHAEL, lleno, Vista(giro=16), "determinacion", (0.3, 0), borde="#7ab0ff", luz=-1, fase=0.8,
               parpadeos=(2.6,), claves=[(0.8, {}), (1.9, {"pose": lleno.con(cabeza_giro=30), "expresion": "feliz",
                                                           "mirada": (0.8, 0)})])
    irrumpe = base.con(brazo_a=((40, 24), (150, 20)), brazo_b=((104, 10), (150, 10)), mano_a="abierta",
                       mano_b="abierta", pierna_a=((18, 0), (14, 0)), pierna_b=((18, 0), (14, 0)), cabeza_ladeo=-9)
    tr = Actor(TREVOR, irrumpe, Vista(giro=-14), LOCO, borde="#ff5a5a", luz=1, parpadeos=(), claves=[
        (2.0, {}), (2.4, {"pose": irrumpe.con(cabeza_ladeo=10, torso=8)}), (2.9, {"pose": irrumpe.con(cabeza_ladeo=-6)})])
    delante = (vitrina(uid + "a", -60, 1190) + vitrina(uid + "b", 750, 1220)
               + saco(330, 1230, 0.85) + aparece(cristales(11, 240, 1130, 0.3, dur, 14, 260), 0.3))
    llega = (f'{transforma("translate", [0, 1.35, 1.75, 1.95], ["460 0", "460 0", "-16 0", "0 0"], dur, LLEGA)}')
    return Plano(uid, dur, escena,
                 actores=[(mi, Encuadre(440, 1190, 0.84)), (fr, Encuadre(205, 1240, 0.86)),
                          (tr, Encuadre(785, 1250, 0.9), llega)],
                 delante=delante, atmosfera=destello(1.75, "#ff5a5a", 0.3, 0.25),
                 rotulos=[rotulo("TREVOR", 515, 76, x=750, t=1.9, caja="#d8702f")],
                 vineta=0.6, foco=(512, 750), t_foto=2.95)


def S012():
    """Contrapicado: los dos viejos socios espalda con espalda; el botín se amontona."""
    uid, dur = "S012", DUR["S012"]
    hz = 1000
    fondo = cielo(uid, hz, "noche", (512, 420), False) + colinas(uid, hz, False, True)
    rayos = "".join(f'<path d="M 512 640 L {f(512 + 1300 * math.cos(a - .07))} {f(640 + 1300 * math.sin(a - .07))} '
                    f'L {f(512 + 1300 * math.cos(a + .07))} {f(640 + 1300 * math.sin(a + .07))} Z" fill="{ORO}" opacity="0.16"/>'
                    for a in (i * math.tau / 12 for i in range(12)))
    fondo += f'<g>{rayos}<animateTransform attributeName="transform" type="rotate" dur="18s" repeatCount="indefinite" values="0 512 640;360 512 640"/></g>'
    medio = r(esc.X0, hz + 60, esc.X1 - esc.X0, H, "#241c38", 8)
    cruz = POSES["brazos_cruzados"]
    mi = Actor(MICHAEL, cruz, Vista(giro=-20, picado=-14), "neutral", (0.3, 0), borde="#ffd070", luz=-1, claves=[
        (0.6, {}), (1.3, {"pose": cruz.con(cabeza_giro=34, cabeza_baja=6), "expresion": "desprecio", "mirada": (0.9, 0)}),
        (2.6, {"pose": cruz.con(cabeza_giro=6), "expresion": "determinacion", "mirada": (0, 0)})])
    tr = Actor(TREVOR, cruz.con(cabeza_ladeo=8), Vista(giro=22, picado=-14), LOCO, (-0.4, 0), borde="#ff5a8a", luz=1,
               fase=0.9, parpadeos=(3.1,), claves=[
                   (0.4, {}), (1.1, {"pose": cruz.con(cabeza_ladeo=-12, cabeza_giro=-30)}),
                   (2.0, {"pose": cruz.con(cabeza_ladeo=10, cabeza_giro=-8)})])
    monton = ""
    sacos = ((110, 1300, 0.95), (915, 1305, 1.0), (512, 1320, 0.95), (250, 1370, 1.05), (775, 1375, 1.05),
             (40, 1420, 1.2), (985, 1420, 1.2), (400, 1440, 1.15), (625, 1445, 1.15), (512, 1520, 1.3))
    for i, (x, y, s) in enumerate(sacos):
        t = 0.25 + i * 0.27
        monton += (f'<g>{transforma("translate", [0, t, t + 0.3, t + 0.45], ["0 640", "0 640", "0 -26", "0 0"], dur, LLEGA)}'
                   f'{saco(x, y, s)}</g>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""),
                 actores=[(mi, Encuadre(318, 1460, 1.22)), (tr, Encuadre(722, 1460, 1.2))],
                 delante=monton, atmosfera=lluvia_billetes(12, 12), vineta=0.6, foco=(512, 650), t_foto=3.0)


def casa_colinas(uid, hz):
    """Villa moderna de dos plantas, muy iluminada."""
    out = [r(250, hz - 420, 610, 200, "#f6efe2", 10, 6), r(220, hz - 456, 680, 44, "#d8cbb4", 9, 6),
           r(130, hz - 220, 660, 220, "#fbf7ea", 10, 6), r(100, hz - 250, 730, 40, "#d8cbb4", 9, 6)]
    for x in range(290, 800, 130):
        out += [r(x, hz - 396, 112, 160, "#ffd98a", 7, 4)]
    for x in range(160, 740, 140):
        out += [r(x, hz - 190, 122, 190, "#ffc86a", 7, 4), p_(f"M {x + 61} {hz - 190} v 190", borde=5)]
    return atm.brillo(uid + "casa", 480, hz - 200, 520, 300, "#ffcf7a", 0.45) + "".join(out)


def S013():
    """Gran general: la villa de Franklin en Vinewood Hills, con piscina."""
    uid, dur = "S013", DUR["S013"]
    hz = 880
    fondo = cielo(uid, hz - 100, "ocaso", (860, hz - 420)) + colinas(uid, hz - 260, True, False, 420)
    medio = (palmera(70, hz, 660, -26, 1.05, "#2f6b4a") + palmera(930, hz, 590, 22, 1.0, "#2f6b4a", fase=1.1)
             + casa_colinas(uid, hz)
             + r(esc.X0, hz, esc.X1 - esc.X0, H, "#c99a86", 9)
             + p_(f"M 120 {hz + 120} H 920 L 1010 {hz + 420} H 20 Z", "#38b8d8", 11))
    for i in range(6):
        x, y = 130 + i * 132, hz + 160 + (i % 3) * 80
        medio += (f'<path d="M {x} {y} q 30 -14 60 0 q 30 14 60 0" fill="none" stroke="#d5f6ff" stroke-width="8" '
                  f'stroke-linecap="round">{ciclo("translate", ["0 0", "30 0", "0 0"], 2.2, i * 0.3)}</path>')
    base = POSES["de_pie"]
    brazos = base.con(brazo_a=((118, 0), (150, 0)), brazo_b=((118, 0), (150, 0)), mano_a="abierta", mano_b="puno",
                      pierna_a=((12, 0), (9, 0)), pierna_b=((12, 0), (9, 0)), cabeza_baja=-8)
    fr = Actor(FRANKLIN, base, Vista(giro=10), "neutral", borde="#ffc46a", luz=1, claves=[
        (0.6, {}), (1.4, {"pose": brazos, "expresion": "feliz"}), (2.8, {"pose": brazos.con(cabeza_ladeo=8)}),
        (3.8, {"pose": brazos.con(cabeza_ladeo=-6)})])
    enc = Encuadre(500, hz + 100, 0.7)
    q = enc.punto(rig.Esqueleto(FRANKLIN, brazos, Vista(giro=10)).marca("mano_b"))
    llave = (f'<g transform="translate({f(q[0] + 8)} {f(q[1] + 6)})"><g>{ciclo("rotate", ["-18", "18", "-18"], 1.0)}'
             f'<circle r="14" fill="none" stroke="{ORO}" stroke-width="8"/>' + p_("M 0 14 v 44 h 14 M 0 42 h 11", borde=9, color=ORO)
             + "</g></g>")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(500, hz + 100, 90),
                 actores=[(fr, enc)], delante=aparece(llave + chispas([(int(q[0]) + 60, int(q[1]) - 30, 0.7, 0.2)]), 1.35),
                 atmosfera=atm.polvo(13, 22, "#ffd9a0", 300, 1100, 0.6),
                 vineta=0.45, foco=(512, 700), t_foto=2.6)


def placa(x, y, s=1.0):
    d = "M 0 -70 L 58 -48 Q 62 30 0 72 Q -62 30 -58 -48 Z"
    return (f'<g transform="translate({f(x)} {f(y)}) scale({s})">' + r(-84, -92, 168, 190, "#2a1c14", 9, 18)
            + p_(d, ORO, 8) + texto(0, 8, "FIB", 40) + "</g>")


def S014():
    """Contrapicado: dos agentes llenan la puerta y enseñan la placa; Franklin de espaldas."""
    uid, dur = "S014", DUR["S014"]
    pared = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#33263e")
    exterior = cielo(uid, 900, "ocaso", (512, 640), False) + colinas(uid, 960, False) + r(204, 960, 616, 800, "#6a4a62", 8)
    cid = f"{uid}vano"
    fondo = (pared + r(170, 250, 684, 1400, "#8a6248", 14)
             + f'<clipPath id="{cid}"><rect x="204" y="284" width="616" height="1400"/></clipPath>'
             + f'<g clip-path="url(#{cid})">{exterior}</g>' + r(204, 284, 616, 1400, "none", 14))
    base = POSES["de_pie"].con(cabeza_baja=10)
    saca = base.con(brazo_b=((34, 40), (44, 108)), mano_b="sujeta")
    a1 = Actor(AGENTE, base, Vista(giro=14, picado=-14), "neutral", borde="#ff9a6a", luz=1, penumbra=0.22,
               claves=[(0.8, {}), (1.4, {"pose": saca, "expresion": "desprecio"})])
    a2 = Actor(AGENTE2, POSES["brazos_cruzados"].con(cabeza_baja=12), Vista(giro=-16, picado=-14), "neutral",
               borde="#ff9a6a", luz=-1, penumbra=0.25, fase=0.9,
               claves=[(2.0, {}), (2.7, {"pose": POSES["brazos_cruzados"].con(cabeza_baja=18, cabeza_ladeo=9),
                                         "expresion": "determinacion"})])
    e1 = Encuadre(372, 1420, 1.1)
    q = e1.punto(rig.Esqueleto(AGENTE, saca, a1.vista).marca("mano_b"))
    enseña = aparece(placa(q[0] + 4, q[1] - 30, 0.9) + chispas([(int(q[0]) + 70, int(q[1]) - 90, 0.8, 0.1)]), 1.35, 0.15)
    fr = Actor(FRANKLIN, base, Vista(giro=166), "neutral", penumbra=0.45, borde="#ffc46a", luz=1, fase=0.4,
               claves=[(1.5, {}), (2.1, {"pose": base.con(cabeza_baja=-10, cabeza_giro=-14, ladeo=-4)})])
    return Plano(uid, dur, esc.Capas(fondo, "", ""),
                 actores=[(a2, Encuadre(668, 1420, 1.08), entra(0.3, 120, 60, dur)),
                          (a1, e1, entra(0.0, -90, 60, dur)), (enseña, None), (fr, Encuadre(190, 1900, 1.6))],
                 atmosfera=destello(1.35, "#ffffff", 0.3, 0.2), vineta=0.72, foco=(512, 650), t_foto=2.9)


def retrato(uid, x, y, p, nombre, expr, giro, t, t_x, dur):
    """Foto de objetivo con su nombre; en `t_x` se tacha en rojo."""
    cid = f"{uid}ret"
    foto = (r(-130, -150, 260, 320, "#f8f5ea", 9, 10)
            + f'<clipPath id="{cid}"><rect x="-110" y="-130" width="220" height="220"/></clipPath>'
            + r(-110, -130, 220, 220, "#8fb0c8") + f'<g clip-path="url(#{cid})">{busto(p, 0, -28, 0.72, uid + "b", 0.05, expr)}</g>'
            + r(-110, -130, 220, 220, "none", 6) + texto(0, 148, nombre, 44))
    cruz = "".join(
        f'<path d="{d}" fill="none" stroke="#e0242f" stroke-width="20" stroke-linecap="round" stroke-dasharray="330" '
        f'stroke-dashoffset="330"><animate attributeName="stroke-dashoffset" begin="{f(t_x + i * .16)}s" dur="0.18s" '
        f'fill="freeze" values="330;0"/></path>' for i, d in enumerate(("M -100 -120 L 100 80", "M 100 -120 L -100 80")))
    return (f'<g transform="translate({x} {y})"><g>{transforma("scale", [t, t + 0.3], ["0.01", "1"], dur, LLEGA)}'
            f'<g>{transforma("rotate", [t, t + 0.45], [f(giro * 4), f(giro)], dur, LLEGA)}{foto}{cruz}</g></g></g>')


def S015():
    """Pantalla partida: el agente pide la cabeza de Trevor y el millonario la de Michael."""
    uid, dur = "S015", DUR["S015"]
    arriba = (r(esc.X0, -200, esc.X1 - esc.X0, 970, "#24356a")
              + atm.brillo(uid + "a", 300, 450, 480, 420, "#6a9aff", 0.55))
    abajo = (r(esc.X0, 770, esc.X1 - esc.X0, H, "#6a2a5a")
             + atm.brillo(uid + "m", 720, 1000, 480, 420, "#ffd070", 0.55))
    base = POSES["de_pie"]
    ensena_b = base.con(brazo_b=((60, 40), (100, 60)), mano_b="sujeta", cabeza_giro=8)
    ensena_a = ensena_b.espejo()
    ag = Actor(AGENTE, base.con(cabeza_baja=8), Vista(giro=18), "neutral", (0.3, 0), borde="#8ab8ff", luz=1, claves=[
        (0.1, {}), (0.5, {"pose": ensena_b.con(cabeza_baja=8), "expresion": "determinacion"})])
    mil = Actor(MILLONARIO, base, Vista(giro=-18), "desprecio", (-0.3, 0), borde="#ffd070", luz=-1, fase=0.7,
                parpadeos=(3.0,), claves=[(1.3, {}), (1.8, {"pose": ensena_a.con(cabeza_ladeo=-9), "expresion": TIBURON})])
    c1, c2 = f"{uid}sup", f"{uid}inf"
    mitad_a = (f'<clipPath id="{c1}"><path d="M {esc.X0} -200 H {esc.X1} V 690 L {esc.X0} 790 Z"/></clipPath>'
               f'<g clip-path="url(#{c1})">{arriba}{_actor_suelto(uid + "a", ag, Encuadre(285, 1190, 1.08), dur)}'
               f'{retrato(uid + "t", 620, 500, TREVOR, "TREVOR", "feliz", 5, 0.45, 1.0, dur)}</g>')
    mitad_b = (f'<clipPath id="{c2}"><path d="M {esc.X0} 790 L {esc.X1} 690 V {H + 100} H {esc.X0} Z"/></clipPath>'
               f'<g clip-path="url(#{c2})">{abajo}{_actor_suelto(uid + "m", mil, Encuadre(744, 1525, 0.98), dur)}'
               f'{retrato(uid + "x", 350, 960, MICHAEL, "MICHAEL", "neutral", -5, 1.7, 2.3, dur)}</g>')
    raya = p_(f"M {esc.X0} 790 L {esc.X1} 690", borde=26) + p_(f"M {esc.X0} 790 L {esc.X1} 690", borde=10, color="#fbf7ea")
    return Plano(uid, dur, esc.Capas(), actores=[(anim("translate", [0, 0.45], ["-500 0", "0 0"], dur, LLEGA, mitad_a), None),
                                                 (anim("translate", [0, 0.45], ["500 0", "0 0"], dur, LLEGA, mitad_b), None)],
                 delante=raya, atmosfera=destello(1.0, "#ff3040", 0.2, 0.2) + destello(2.3, "#ff3040", 0.2, 0.2),
                 camara=0, vineta=0.4, foco=(512, 700), t_foto=3.3)


def S016():
    """Primerísimo: Franklin niega con la cabeza, entre las dos sombras que le reclaman."""
    uid, dur = "S016", DUR["S016"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#1b2038")
             + atm.brillo(uid + "a", 0, 650, 560, 760, "#3b6bff", 0.75)
             + atm.brillo(uid + "b", 1024, 650, 560, 760, "#ff4a5a", 0.75)
             + atm.brillo(uid + "c", 512, 400, 420, 420, "#ffd98a", 0.4))
    base = POSES["de_pie"].con(cabeza_baja=6)
    fr = Actor(FRANKLIN, base, Vista(giro=0), "tristeza", (0, 0.4), borde="#8ff0a0", luz=1, parpadeos=(0.9,),
               claves=[(0.1, {}), (0.45, {"pose": base.con(cabeza_giro=-26), "expresion": "determinacion"}),
                       (0.85, {"pose": base.con(cabeza_giro=26)}), (1.25, {"pose": base.con(cabeza_giro=-20)}),
                       (1.75, {"pose": base.con(cabeza_baja=12), "expresion": "determinacion", "mirada": (0, -0.3)})])
    enc = encuadrar("primer", fr.esqueleto(), x=512, ajuste=0.9, dy=70)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(fr, enc)],
                 atmosfera=atm.polvo(16, 30, "#ffffff", 300, 1200, 0.5),
                 vineta=0.74, foco=(512, 660), t_foto=2.4)


def S017():
    """Contrapicado: los tres avanzan juntos; detrás, las explosiones."""
    uid, dur = "S017", DUR["S017"]
    hz = 900
    fondo = cielo(uid, hz, "noche", (880, 250), False) + colinas(uid, hz, False, True)
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#2a1c30", 8)
    boom = ""
    for i, (x, y, s, t) in enumerate(((200, 720, 1.2, 0.35), (850, 680, 1.35, 0.8), (512, 560, 1.7, 1.3))):
        pts = " L ".join(f"{f((150 if k % 2 == 0 else 86) * math.cos(k * math.pi / 9))} "
                         f"{f((150 if k % 2 == 0 else 86) * math.sin(k * math.pi / 9))}" for k in range(18))
        boom += (f'<g transform="translate({x} {y}) scale({s})"><g>{transforma("scale", [0, t, t + 0.35], ["0.01", "0.01", "1"], dur, LLEGA)}'
                 f'{atm.brillo(uid + str(i), 0, 0, 280, 280, "#ff8a2a", 0.85)}<g>{ciclo("scale", ["1", "1.1", "1"], 0.5, i * .15)}'
                 f'<path d="M {pts} Z" fill="#f0782a" stroke="{TINTA}" stroke-width="9" stroke-linejoin="round"/>'
                 f'<circle r="74" fill="#ffd25a"/><circle r="36" fill="#fffbe6"/></g></g></g>')
    base = POSES["caminar"]
    otra = base.con(pierna_a=base.pierna_b, pierna_b=base.pierna_a)
    actores = []
    for p, x, y, s, giro, borde, expr, desfase, arma in (
            (MICHAEL, 265, 1250, 0.9, 12, "#ff9a4a", "determinacion", 0, "b"),
            (TREVOR, 762, 1250, 0.9, -12, "#ff9a4a", LOCO, 1, "a"),
            (FRANKLIN, 512, 1320, 0.98, 0, "#ff9a4a", "determinacion", 1, "")):
        a = base.con(brazo_a=((14, 8), (10, 14)), brazo_b=((14, 8), (10, 14)), mano_a="puno", mano_b="puno")
        if arma:
            a = a.con(**{"mano_" + arma: "pistola"})
        b = a.con(pierna_a=otra.pierna_a, pierna_b=otra.pierna_b)
        a = a.con(pierna_a=base.pierna_a, pierna_b=base.pierna_b)
        claves = [(0.42 * k, {"pose": b if (k + desfase) % 2 else a}) for k in range(1, int(dur / 0.42) + 1)]
        act = Actor(p, b if desfase % 2 else a, Vista(giro=giro, picado=-13), expr, claves=claves, borde=borde,
                    luz=1, respira=False, penumbra=0.1)
        actores.append((act, Encuadre(x, y, s), ciclo("translate", ["0 0", "0 -16", "0 0"], 0.42)))
    avanza = f'{transforma("scale", [0, dur], ["1", "1.04"], dur, "0.4 0 0.6 1")}'
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=boom, actores=actores,
                 atmosfera=atm.niebla(uid, 17, 1200, "#8a4a5a", 0.45, 6, 90) + atm.polvo(17, 40, "#ffb35a", 400, 1250, 0.95)
                 + destello(0.35, "#ffb060", 0.4, 0.25) + destello(1.3, "#ffd070", 0.55, 0.35),
                 vineta=0.62, foco=(512, 800), t_foto=2.3)


def S018():
    """Franklin en el centro, Michael y Trevor a los lados: la pregunta."""
    uid, dur = "S018", DUR["S018"]
    fondo = (r(esc.X0, -200, 652, H + 300, "#24356a") + r(512, -200, 652, H + 300, "#7a3a2a")
             + atm.brillo(uid + "a", 190, 650, 380, 520, "#6a9aff", 0.55)
             + atm.brillo(uid + "b", 834, 650, 380, 520, "#ffb060", 0.55)
             + atm.brillo(uid + "c", 512, 500, 300, 420, "#8ff0a0", 0.4)
             + r(esc.X0, 1180, esc.X1 - esc.X0, H, "#1b1630", 8))
    base = POSES["de_pie"]
    alza = base.con(brazo_a=((30, 30), (58, 84)), brazo_b=((30, 30), (58, 84)), mano_a="abierta", mano_b="abierta",
                    cabeza_ladeo=8)
    mi = Actor(MICHAEL, base, Vista(giro=20), "neutral", (0.3, 0), borde="#8ab8ff", luz=1, claves=[
        (1.0, {}), (1.4, {"pose": base.con(cabeza_ladeo=-9, cabeza_giro=-8), "expresion": "feliz", "mirada": (0, 0)})])
    tr = Actor(TREVOR, base, Vista(giro=-20), "neutral", (-0.3, 0), borde="#ffb060", luz=-1, fase=0.8, claves=[
        (2.0, {}), (2.4, {"pose": base.con(cabeza_ladeo=11, cabeza_giro=8), "expresion": LOCO, "mirada": (0, 0)})])
    fr = Actor(FRANKLIN, base, Vista(giro=0), "neutral", (0, 0), borde="#8ff0a0", luz=1, fase=0.3, claves=[
        (0.6, {"mirada": (-0.9, 0)}), (1.4, {"mirada": (-0.9, 0)}), (2.3, {"mirada": (0.9, 0)}),
        (3.0, {"mirada": (0.9, 0)}), (3.6, {"pose": alza, "expresion": "sorpresa", "mirada": (0, 0)})])

    def marca(x, t):
        return aparece(f'<g transform="translate({x} 560)"><g>{ciclo("translate", ["0 0", "0 -18", "0 0"], 0.9)}'
                       f'{texto(0, 0, "?", 150, ORO, mas=f" stroke={chr(34)}{TINTA}{chr(34)} stroke-width={chr(34)}20{chr(34)} paint-order={chr(34)}stroke{chr(34)}")}</g></g>', t, 0.15)

    return Plano(uid, dur, esc.Capas(fondo, "", ""),
                 actores=[(mi, Encuadre(222, 1215, 0.82), entra(0.1, -320, 0, dur)),
                          (tr, Encuadre(806, 1215, 0.82), entra(0.3, 320, 0, dur)),
                          (fr, Encuadre(512, 1290, 0.96))],
                 delante=marca(222, 1.3) + marca(806, 2.3),
                 rotulos=[rotulo("¿Y TÚ?", 320, 100, t=0.15)],
                 vineta=0.55, foco=(512, 750), t_foto=4.2)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 19)}


# ================================================================ hojas de reparto

HOJAS = {
    "franklin": (FRANKLIN, "determinacion", "de_pie"),
    "lamar": (LAMAR, "feliz", "de_pie"),
    "simeon": (SIMEON, FALSA, "de_pie"),
    "michael": (MICHAEL, "neutral", "de_pie"),
    "trevor": (TREVOR, LOCO, "de_pie"),
}


def hoja_personaje(nombre):
    p, expr, pose = HOJAS[nombre]
    s = 1.3 * ALTURA.get(nombre, 1.0)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef0f4"/>'
            f'<ellipse cx="512" cy="1280" rx="{f(220 * p.corpulencia)}" ry="34" fill="#cfd3dc"/>'
            + fijo(p, POSES[pose], 512, 1270, s, "hoja" + nombre, 12, expr) + "</svg>")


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
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=6, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
