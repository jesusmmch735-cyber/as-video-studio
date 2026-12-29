"""
«GTA San Andreas: la historia de CJ»: 18 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/cj.py                # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/cj.py S003 cj hoja   # algo suelto

Salida: data/ilustraciones/gta_san_andreas_la_historia_de_cj/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
"""
import json
import math
import os
import random
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, detalle, escenarios as esc, render, rig  # noqa: E402
from v2.base import N, G, H, W, TINTA, f, oscuro, claro, suave, escribir, transforma, ciclo, LLEGA, ARRANCA  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "gta_san_andreas_la_historia_de_cj"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-28" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

VERDE = "#2f8f3e"
MORADO = "#7b3fa8"
COCHE_VERDE = "#2fa04a"


# ================================================================ reparto

CJ = Personaje("cj", piel="#8d5a3a", pelo=("rapado", "#17100c"), ojos="#3a2418", superior="tirantes",
               color="#f6f4ee", pantalon="#3f66a0", zapatos="#e9e6de", mandibula="cuadrada", corpulencia=1.04)
SWEET = Personaje("sweet", piel="#76472d", pelo=("rapado", "#130d0a"), ojos="#2e1c12", superior="camiseta",
                  color=VERDE, pantalon="#2b2f3d", zapatos="#e9e6de", corpulencia=1.08,
                  accesorios=("bigote",))
SMOKE = Personaje("smoke", piel="#875336", pelo=("rapado", "#130d0a"), ojos="#2e1c12", superior="camiseta",
                  color="#1f6e34", pantalon="#3b465e", zapatos="#1b1a22", mandibula="redonda",
                  corpulencia=1.55, barba="perilla", accesorios=("gorra_verde", "gafas"))
RYDER = Personaje("ryder", piel="#8a5940", pelo=("rapado", "#130d0a"), ojos="#2e1c12", superior="camiseta",
                  color="#43a851", pantalon="#8a7a5a", zapatos="#1b1a22", mandibula="fina",
                  corpulencia=0.84, barba="sombra", accesorios=("gorra", "gafas"))
TENPENNY = Personaje("tenpenny", piel="#6d412b", pelo=("corto", "#120d0b"), ojos="#2a1a10", superior="camisa",
                     color="#2a3d70", interior="#1b2745", pantalon="#1f2c52", zapatos="#101014",
                     corpulencia=1.25, accesorios=("bigote_grueso", "placa"))
PULASKI = Personaje("pulaski", piel="#e8bc9e", pelo=("calvo", "#8c6650"), ojos="#4f6a7a", superior="camisa",
                    color="#2a3d70", interior="#1b2745", pantalon="#1f2c52", zapatos="#101014",
                    mandibula="redonda", corpulencia=1.1, barba="sombra", accesorios=("placa",))
BEVERLY = Personaje("beverly", piel="#85543a", pelo=("melena", "#20140e"), ojos="#2e1c12", superior="abrigo",
                    color="#b0567a", interior="#f0d9c0", pantalon="#4a3a5a", zapatos="#3a2418",
                    mandibula="fina", corpulencia=0.9)
BALLA = Personaje("balla", piel="#7a4a30", pelo=("rapado", "#130d0a"), superior="sudadera", color=MORADO,
                  interior="#d9c2ee", pantalon="#2b2f3d", zapatos="#1b1a22", accesorios=("panuelo",))
BALLA2 = BALLA.con(nombre="balla2", superior="camiseta", piel="#93603f", corpulencia=1.12,
                   accesorios=("panuelo", "gafas_sol"))

ALTURA = {"ryder": 0.86, "smoke": 1.02, "tenpenny": 1.05, "beverly": 0.93}


# ---------------------------------------------------------------- rasgos que la librería no trae

_accesorios_base = cara._accesorios


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    ver = 1 if c > -0.1 else 0
    cx, k = 80 * s, max(0.25, c)
    extra = []
    for tipo, alto, ancho in (("bigote", 7, 33), ("bigote_grueso", 16, 42)):
        if tipo in ac:
            w = ancho * (0.4 + 0.6 * k)
            d = (f"M {f(cx - w)} 50 C {f(cx - w * .6)} {f(43 - alto)} {f(cx - w * .2)} {f(39 - alto * .4)} {f(cx)} 42 "
                 f"C {f(cx + w * .2)} {f(39 - alto * .4)} {f(cx + w * .6)} {f(43 - alto)} {f(cx + w)} 50 "
                 f"C {f(cx + w * .4)} {f(44 - alto * .1)} {f(cx - w * .4)} {f(44 - alto * .1)} {f(cx - w)} 50 Z")
            extra.append(N("path", d=d, fill="#140e0b", stroke=TINTA, stroke_width=o * 0.3, opacity=ver))
    if "panuelo" in ac:
        extra.append(N("path", d="M -106 -40 C -112 -138 112 -138 106 -40 Q 0 -74 -106 -40 Z", fill=MORADO,
                       stroke=TINTA, stroke_width=o * 1.1))
        extra.append(N("path", d=f"M {f(-96 * c)} -52 l {f(-34 * c - 6)} 30 l {f(26 * c)} 2 Z", fill=MORADO,
                       stroke=TINTA, stroke_width=o))
    if "gorra_verde" in ac:
        extra.append(N("path", d="M -108 -46 C -110 -150 110 -150 108 -46 Z", fill="#256b34",
                       stroke=TINTA, stroke_width=o * 1.2))
        extra.append(N("path", d=f"M {f(-70 + 70 * s)} -52 Q {f(130 * s)} -68 {f(70 + 70 * s)} -52 "
                                 f"Q {f(110 * s)} -24 {f(-70 + 70 * s)} -52 Z", fill="#1b5228",
                       stroke=TINTA, stroke_width=o))
    return G(_accesorios_base(p, psi, o), *extra)


_torso_base = rig._torso
_brazo_base = rig._brazo


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    anc = p.corpulencia
    if p.superior == "tirantes":
        # la camiseta es el torso entero; la piel se recorta en escote y sisas
        huecos = []
        for x, y, rx, ry in ((0, 190, 34, 36), (-78 * anc, 168, 25, 46), (78 * anc, 168, 25, 46)):
            pts = []
            for i in range(10):
                a = i / 10 * math.tau
                pts.append(esq.xy(esq._torso((x + rx * math.cos(a), y + ry * math.sin(a), 18))))
            huecos.append(N("path", d=suave(pts), fill=p.piel, stroke=TINTA, stroke_width=o * 0.7))
        return G(base, G(*huecos, clip_path=f"url(#{uid}t)"))
    if "placa" in p.accesorios:
        q = esq.xy(esq._torso((34 * anc, 112, 52)))
        visto = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
        estrella = " L ".join(f"{f(q[0] + r * math.sin(i * math.pi / 6))} {f(q[1] - r * math.cos(i * math.pi / 6))}"
                              for i, r in ((i, 21 if i % 2 == 0 else 11) for i in range(12)))
        def sobre(puntos, z=54):
            pts = [esq.xy(esq._torso((x * anc, y, z))) for x, y in puntos]
            return "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + " Z"

        uniforme = [
            N("path", d=sobre(((-9, 184), (9, 184), (13, 80), (0, 62), (-13, 80))), fill="#0e111c",
              stroke=TINTA, stroke_width=o * 0.5, opacity=visto),
            N("path", d=sobre(((-66, 16), (66, 16), (66, -8), (-66, -8))), fill="#14141a", stroke=TINTA,
              stroke_width=o * 0.6, opacity=visto),
            N("path", d=sobre(((-13, 17), (13, 17), (13, -9), (-13, -9))), fill="#cfd4de", stroke=TINTA,
              stroke_width=o * 0.5, opacity=visto)]
        uniforme += [N("path", d=sobre(((k * 50, 188), (k * 86, 176), (k * 82, 160), (k * 46, 172)), 20),
                       fill="#f0c23b", stroke=TINTA, stroke_width=o * 0.6) for k in (-1, 1)]
        return G(base, *uniforme, N("path", d=f"M {estrella} Z", fill="#f0c23b", stroke=TINTA,
                                    stroke_width=o * 0.7, opacity=visto))
    return base


def _brazo(esq, n, o, luz):
    p = esq.p
    if p.superior != "tirantes":
        return _brazo_base(esq, n, o, luz)
    esq.p = p.con(superior="camiseta", color=p.piel)
    try:
        return _brazo_base(esq, n, o, luz)
    finally:
        esq.p = p


cara._accesorios = _accesorios
rig._torso = _torso
rig._brazo = _brazo


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1):
    """Un personaje sin animación (fotos, figurantes lejanos)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, False)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def busto(p, x, y, s, uid, psi=0.1, expr="neutral"):
    """Cabeza con hombros, para fotos."""
    cab = escribir([cara.cabeza(p, psi, expr, (0, 0), uid, 5, -1)])
    atras = escribir([cara.pelo_detras(p, psi)])
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
            f'<path d="M -150 230 C -140 90 -60 80 0 80 C 60 80 140 90 150 230 Z" fill="{p.color}" '
            f'stroke="{TINTA}" stroke-width="7"/>{atras}<rect x="-30" y="60" width="60" height="60" fill="{p.piel}"/>'
            f'{cab}</g>')


def foto_madre(uid, x, y, s=1.0, giro=-5):
    """Retrato enmarcado de Beverly: marco de 300 x 360 centrado en (x, y)."""
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">'
            f'<rect x="-150" y="-180" width="300" height="360" rx="14" fill="#c99a45" stroke="{TINTA}" stroke-width="10"/>'
            f'<clipPath id="{uid}marco"><rect x="-122" y="-152" width="244" height="304"/></clipPath>'
            f'<rect x="-122" y="-152" width="244" height="304" fill="#f3dfb8" stroke="{TINTA}" stroke-width="6"/>'
            f'<g clip-path="url(#{uid}marco)">{busto(BEVERLY, 0, -20, 0.82, uid + "bv", 0.08, "feliz")}</g></g>')


# ================================================================ utilidades de escena

def anim(tipo, tiempos, valores, dur, curvas=LLEGA, hijos=""):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def aparece(svg, t, fundido=0.25, hasta=1):
    """Invisible hasta `t`."""
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.6, dur=0.22):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def fogonazo(uid, x, y, s, tiempos, giro=0):
    """Estrella de disparo que solo se ve en los instantes pedidos."""
    pts = " L ".join(f"{f(r * math.cos(i * math.pi / 8))} {f(r * math.sin(i * math.pi / 8) * 0.7)}"
                     for i, r in ((i, (110, 66, 90, 52)[i % 4] if i % 2 == 0 else 34) for i in range(16)))
    anims = "".join(f'<set attributeName="opacity" to="1" begin="{f(t)}s" dur="0.11s"/>' for t in tiempos)
    return (f'<g opacity="0">{anims}{atm.brillo(uid, x, y, 190 * s, 150 * s, "#ffd070", 0.85)}'
            f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})"><path d="M {pts} Z" fill="#ffd35a" '
            f'stroke="#ff8a2a" stroke-width="9" stroke-linejoin="round"/><circle r="30" fill="#fffbe6"/></g></g>')


def palmera(x, base, alto, inclina=0, s=1.0, color="#2f6b3a", tronco="#7a5236", fase=0.0):
    cx, cy = x + inclina, base - alto
    hojas = ""
    for i, ang in enumerate((-172, -140, -105, -70, -38, -8, 24, 160)):
        a = math.radians(ang)
        largo = (170 + (i % 3) * 22) * s
        ex, ey = largo * math.cos(a), largo * math.sin(a) + 90 * s
        mx, my = largo * 0.55 * math.cos(a), largo * 0.55 * math.sin(a) - 40 * s
        hojas += (f'<path d="M 0 0 Q {f(mx)} {f(my - 26 * s)} {f(ex)} {f(ey)} Q {f(mx * 0.8)} {f(my + 30 * s)} 0 0 Z" '
                  f'fill="{color if i % 2 else oscuro(color, 0.2)}" stroke="{TINTA}" stroke-width="{f(5 * s)}" '
                  f'stroke-linejoin="round"/>')
    d = f"M {x} {base} Q {x + inclina * 0.15} {base - alto * 0.55} {cx} {cy}"
    return (f'<path d="{d}" fill="none" stroke="{TINTA}" stroke-width="{f(34 * s)}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{tronco}" stroke-width="{f(23 * s)}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{TINTA}" stroke-width="{f(23 * s)}" stroke-dasharray="3 24" opacity="0.45"/>'
            f'<g transform="translate({f(cx)} {f(cy)})"><g>{ciclo("rotate", [-2.5, 2.5, -2.5], 3.4, fase)}{hojas}</g></g>')


def casa(uid, x, base, w, h, color, noche=False):
    """Casa baja de Grove Street: tejado a dos aguas, porche y ventanas."""
    luz = "#ffd98a" if noche else "#7fb4d6"
    r = esc._rect
    out = [r(x, base - h, w, h, color, 6),
           esc._path(f"M {x - 26} {base - h} L {x + w * .5} {base - h - h * .42} L {x + w + 26} {base - h} Z",
                     oscuro(color, 0.45), 6)]
    for k in (0.1, 0.66):
        out += [r(x + w * k, base - h * 0.7, w * 0.24, h * 0.36, luz, 6),
                esc._path(f"M {x + w * (k + .12)} {base - h * .7} v {h * .36}", borde=4)]
        if noche:
            out.append(atm.brillo(uid, x + w * (k + .12), base - h * 0.52, w * 0.25, h * 0.35, "#ffcf7a", 0.45))
    out += [r(x + w * 0.41, base - h * 0.66, w * 0.18, h * 0.66, "#6b3f28", 6),
            r(x - 14, base - h * 0.86, w + 28, h * 0.1, oscuro(color, 0.3), 5),
            esc._path(f"M {x + 4} {base - h * .76} V {base} M {x + w - 4} {base - h * .76} V {base}", borde=12,
                      color="#efe6d0"),
            r(x - 10, base - 6, w + 20, 18, "#b9ae96", 5)]
    return "".join(out)


_HORAS = {
    "dia": dict(cielo=("#4fa9e0", "#a9d9ee", "#ffe6b0"), lejos="#8fa8c4", suelo="#d8c59a", calle="#6f6d78",
                casas=("#e2a368", "#c3cf8c", "#ecd59c", "#9fcab0"), verde="#3f8a42"),
    "ocaso": dict(cielo=("#3a2b68", "#c2557a", "#ffb560"), lejos="#6a477a", suelo="#9a7466", calle="#473c55",
                  casas=("#b06a5a", "#8f8a66", "#b98c62", "#6f8a80"), verde="#35623a"),
    "noche": dict(cielo=("#0a0d2a", "#241f55", "#5b3a72"), lejos="#2c2756", suelo="#3b355a", calle="#1c1a30",
                  casas=("#5a3f58", "#3f5258", "#5c4d55", "#365054"), verde="#234a34"),
}


def grove(uid, hz=800, hora="dia", cartel=True):
    """Grove Street: cielo, casas bajas, palmeras, acera y calzada. El pie de las casas está en `hz`."""
    c = _HORAS[hora]
    noche = hora == "noche"
    fondo = [esc._grad(f"{uid}cielo", [(0, c["cielo"][0]), (0.6, c["cielo"][1]), (1, c["cielo"][2])]),
             esc._rect(esc.X0, -200, esc.X1 - esc.X0, hz + 220, f"url(#{uid}cielo)")]
    if noche:
        rnd = random.Random(4)
        fondo += [f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(0, int(hz * .5))}" r="2.4" fill="#fff6dc">'
                  f'<animate attributeName="opacity" dur="{rnd.uniform(1.4, 2.8):.1f}s" repeatCount="indefinite" '
                  f'values="0.9;0.2;0.9"/></circle>' for _ in range(36)]
        fondo.append(f'<circle cx="810" cy="270" r="48" fill="#f2efd8"/>')
    else:
        sx, sy = (770, 300) if hora == "dia" else (512, hz - 260)
        fondo.append(atm.brillo(uid, sx, sy, 300, 300, "#fff0b8", 0.8))
        fondo.append(f'<circle cx="{sx}" cy="{sy}" r="72" fill="#fff0b8"/>')
    fondo.append(esc.edificios(hz - 60, 12, 80, 250, c["lejos"], "#ffd77a", 0.3 if noche else 0.1,
                               ancho=(50, 100), parpadean=2 if noche else 0))
    medio = [palmera(150, hz, 470, -40, 0.85, c["verde"], fase=0.4),
             palmera(690, hz, 560, 46, 0.95, c["verde"], fase=1.6),
             palmera(960, hz, 380, -20, 0.75, c["verde"], fase=2.5)]
    for i, x in enumerate((-90, 215, 520, 825)):
        medio.append(casa(f"{uid}k{i}", x, hz + 20, 250, 190 + (i % 2) * 24, c["casas"][i], noche))
    medio += [esc._rect(esc.X0, hz + 20, esc.X1 - esc.X0, 110, c["suelo"], 6),
              esc._rect(esc.X0, hz + 130, esc.X1 - esc.X0, H, c["calle"], 8)]
    for x in range(-200, 1200, 260):
        medio.append(esc._path(f"M {x} {hz + 420} h 130 l -12 30 h -140 Z", "#f0c23b", op=0.8))
    if cartel:
        medio.append(esc._path(f"M 806 {hz + 100} V {hz - 260}", borde=16, color="#8a919f")
                     + esc._rect(662, hz - 326, 222, 74, VERDE, 7, 10)
                     + f'<text x="773" y="{hz - 275}" text-anchor="middle" font-family="Arial Black, Arial" '
                       f'font-size="34" fill="#ffffff">GROVE ST</text>')
    return esc.Capas("".join(fondo), "".join(medio), "")


def rueda(x, y, r, gira=0.0):
    radios = "".join(f'<path d="M 0 0 L {f(r * .5 * math.cos(a))} {f(r * .5 * math.sin(a))}" stroke="{TINTA}" '
                     f'stroke-width="6"/>' for a in (i * math.pi / 3 for i in range(6)))
    giro = (f'<animateTransform attributeName="transform" type="rotate" dur="{gira}s" repeatCount="indefinite" '
            f'values="0;360"/>') if gira else ""
    return (f'<g transform="translate({x} {y})"><circle r="{r}" fill="#15141c" stroke="{TINTA}" stroke-width="7"/>'
            f'<circle r="{f(r * .55)}" fill="#cfd4de" stroke="{TINTA}" stroke-width="6"/><g>{giro}{radios}</g>'
            f'<circle r="{f(r * .14)}" fill="{TINTA}"/></g>')


def coche_lado(x, y, s, color, dentro="", gira=0.0, policia=False, sirena=False, uid="c", voltear=False):
    """Sedán de los noventa de perfil (morro a la derecha); las ruedas apoyan en `y`."""
    r = esc._rect
    cuerpo = ("M -330 -60 L -330 -150 Q -326 -170 -300 -174 L -190 -182 L -118 -262 Q -104 -276 -80 -276 "
              "L 92 -276 Q 114 -276 130 -260 L 208 -184 L 318 -170 Q 344 -162 344 -130 L 344 -60 Z")
    g = [f'<ellipse cx="0" cy="0" rx="370" ry="26" fill="#05040f" opacity="0.45"/>',
         esc._path(cuerpo, color, 9),
         esc._path("M -164 -180 L -104 -254 L -8 -254 L -8 -180 Z M 14 -180 L 14 -254 L 98 -254 L 176 -180 Z",
                   "#20263c", 7),
         dentro,
         esc._path("M -150 -188 L -106 -244 L -78 -244 L -130 -188 Z", "#ffffff", op=0.25),
         esc._path("M -322 -126 H 338", borde=8, color=claro(color, 0.35)),
         r(-330, -98, 674, 38, oscuro(color, 0.4), 7, 8),
         esc._path("M 2 -172 V -102 M -176 -172 L -176 -102", borde=6),
         r(-60, -156, 40, 11, "#e8e8ee", 3, 4),
         r(318, -154, 28, 30, "#fff0b0", 6, 6), r(-334, -154, 22, 36, "#e8404a", 6, 4)]
    if policia:
        g += [r(-176, -172, 352, 76, "#f2efe6", 6, 6),
              f'<text x="0" y="-116" text-anchor="middle" font-family="Arial Black, Arial" font-size="46" '
              f'fill="#1d2a4a">POLICE</text>']
    if sirena:
        for dx, col, b in ((-44, "#ff3b47", 0), (4, "#3b7bff", 0.25)):
            luz = (f'<animate attributeName="opacity" dur="0.5s" begin="{-b}s" repeatCount="indefinite" '
                   f'calcMode="discrete" values="1;0.12"/>')
            g.append(f'<g>{luz}{atm.brillo(uid, dx + 20, -292, 200, 160, col, 0.8)}</g>'
                     f'<rect x="{dx}" y="-304" width="42" height="28" rx="8" fill="{col}" stroke="{TINTA}" stroke-width="6"/>')
    g += [rueda(-200, -58, 62, gira), rueda(212, -58, 62, gira)]
    espejo = -s if voltear else s
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(espejo)} {f(s)})">{"".join(g)}</g>'


def coche_atras(uid, color):
    """Trasera de un sedán que se aleja. Origen en el suelo, centrado; ~520 de ancho."""
    r = esc._rect
    piloto = (f'<animate attributeName="opacity" dur="0.3s" repeatCount="indefinite" calcMode="discrete" '
              f'values="1;0.65"/>')
    g = [f'<ellipse cx="0" cy="6" rx="300" ry="30" fill="#05040f" opacity="0.5"/>',
         r(-236, -96, 92, 100, "#101018", 8, 22), r(144, -96, 92, 100, "#101018", 8, 22),
         esc._path("M -176 -196 L -138 -306 Q -128 -326 -104 -326 L 104 -326 Q 128 -326 138 -306 L 176 -196 Z",
                   color, 10),
         esc._path("M -144 -208 L -114 -296 L 114 -296 L 144 -208 Z", "#1b2036", 8),
         # las dos cabezas que huyen
         '<circle cx="-58" cy="-236" r="30" fill="#0b0b14"/><circle cx="58" cy="-232" r="28" fill="#0b0b14"/>',
         esc._path("M -114 -290 L -80 -290 L -128 -214 L -138 -214 Z", "#ffffff", op=0.22),
         esc._path("M -256 -70 L -252 -176 Q -246 -204 -214 -206 L 214 -206 Q 246 -204 252 -176 L 256 -70 Z",
                   color, 10),
         esc._path("M -232 -184 H 232", borde=9, color=claro(color, 0.35)),
         r(-262, -84, 524, 46, "#c9ced8", 8, 16),
         r(-72, -154, 144, 58, "#f4f1e8", 6, 6),
         f'<text x="0" y="-111" text-anchor="middle" font-family="Arial Black, Arial" font-size="40" '
         f'fill="#1d2a4a">LS 92</text>']
    for x in (-236, 150):
        g.append(atm.brillo(f"{uid}{x + 300}", x + 43, -135, 100, 70, "#ff3b47", 0.8))
        g.append(f'<g>{piloto}{r(x, -162, 86, 54, "#ff4450", 7, 8)}</g>')
    return "".join(g)


def billetes(semilla, n, y0, y1, x0=40, x1=980, escala=0.34):
    rnd = random.Random(semilla)
    return "".join(detalle.billete(rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(-35, 35),
                                   330 * escala, 160 * escala) for _ in range(n))


def lluvia_billetes(semilla, n=14):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, p = rnd.uniform(90, 930), rnd.uniform(2.6, 4.2)
        out += (f'<g><animateTransform attributeName="transform" type="translate" dur="{f(p)}s" '
                f'begin="{f(-rnd.uniform(0, p))}s" repeatCount="indefinite" values="{f(x)} -80;{f(x + rnd.uniform(-90, 90))} 1600"/>'
                f'<g>{ciclo("rotate", [-30, 35, -30], rnd.uniform(1.2, 2), i * 0.2)}'
                f'{detalle.billete(0, 0, 0, 100, 50)}</g></g>')
    return out


# ================================================================ planos

def S001():
    """Gancho: el amigo en sombra, sus gafas, y la foto de la madre delante."""
    uid, dur = "S001", DUR["S001"]
    fondo = esc.desenfocar(grove(uid, 900, "noche", cartel=False), uid, 9)
    base = POSES["de_pie"].con(cabeza_baja=10)
    amigo = Actor(SMOKE, base, Vista(giro=8), "neutral", (0.0, 0.2), penumbra=0.5, borde="#b45ae8",
                  luz=1, parpadeos=(1.9,),
                  claves=[(0.2, {}), (0.75, {"mirada": (-0.95, 0.15), "expresion": "desprecio"}),
                          (1.6, {"mirada": (-0.95, 0.15)}),
                          (2.3, {"pose": base.con(cabeza_baja=20, cabeza_giro=-8), "mirada": (-0.4, 0.8),
                                 "expresion": "tristeza"})])
    enc = encuadrar("primer", amigo.esqueleto(), x=535, ajuste=0.9, dy=-10)
    foto = anim("translate", [0, 0.55], ["0 260", "0 0"], dur, LLEGA,
                anim("rotate", [0, 0.8], ["-12 300 1040", "0 300 1040"], dur, LLEGA,
                     foto_madre(uid, 300, 1035, 0.92, -8)))
    reflejo = "".join(
        f'<circle cx="{x}" cy="{y}" r="11" fill="#ff5a5a" opacity="0"><animate attributeName="opacity" '
        f'dur="0.7s" begin="{b}s" repeatCount="indefinite" values="0;0.95;0"/></circle>'
        for x, y, b in ((420, 618, 0.1), (650, 618, 0.45)))
    return Plano(uid, dur, fondo, actores=[(amigo, enc)], delante=reflejo + foto,
                 atmosfera=atm.humo(uid, 800, 1060, "#cfc6e0", 7, 620, 3.0, 1.6)
                 + destello(0.12, "#ffdca0", 0.34) + destello(0.42, "#ffdca0", 0.2),
                 vineta=0.82, foco=(512, 650), t_foto=1.3)


def S002():
    """1992: CJ llega a Los Santos con su bolsa; pasa un avión."""
    uid, dur = "S002", DUR["S002"]
    c = _HORAS["dia"]
    hz = 1040
    fondo = [esc._grad(f"{uid}cielo", [(0, "#3f8fd6"), (0.65, "#a9d9ee"), (1, "#ffe0a0")]),
             esc._rect(esc.X0, -200, esc.X1 - esc.X0, hz + 260, f"url(#{uid}cielo)"),
             atm.brillo(uid, 190, 420, 280, 280, "#fff3c0", 0.9), '<circle cx="190" cy="420" r="66" fill="#fff3c0"/>',
             esc.edificios(hz, 31, 100, 340, c["lejos"], "#ffffff", 0.15, ancho=(60, 120), parpadean=0)]
    avion = ('<g><animateTransform attributeName="transform" type="translate" dur="3.2s" fill="freeze" '
             'values="1040 520;330 400"/>'
             + esc._path("M -110 0 Q -96 -24 -40 -24 L 70 -24 L 112 -78 L 136 -78 L 118 -16 Q 122 2 100 6 L -60 14 Q -104 14 -110 0 Z",
                         "#f4f1e8", 7)
             + esc._path("M -14 -4 L 60 70 L 92 70 L 50 -6 Z", "#c9cfdc", 7)
             + esc._path("M 130 -46 h 190", borde=14, color="#ffffff", op=0.7) + "</g>")
    medio = [palmera(150, hz + 60, 560, -30, 1.0, fase=0.3), palmera(880, hz + 60, 660, 26, 1.05, fase=1.4),
             esc._path(f"M 720 {hz + 80} V {hz - 270}", borde=18, color="#8a919f"),
             esc._rect(550, hz - 360, 340, 150, VERDE, 8, 14),
             f'<text x="720" y="{hz - 300}" text-anchor="middle" font-family="Arial Black, Arial" font-size="38" fill="#ffffff">BIENVENIDO A</text>'
             f'<text x="720" y="{hz - 240}" text-anchor="middle" font-family="Arial Black, Arial" font-size="46" fill="#ffffff">LOS SANTOS</text>',
             esc._rect(esc.X0, hz + 40, esc.X1 - esc.X0, H, c["suelo"], 7)]
    base = POSES["caminar"].con(brazo_b=((12, -6), (10, 2)), mano_b="puno", cabeza_baja=-4)
    pasos = []
    for i in range(1, 7):
        p = base if i % 2 == 0 else base.con(pierna_a=base.pierna_b, pierna_b=base.pierna_a,
                                             brazo_a=((8, -22), (6, -4)))
        pasos.append((i * 0.42, {"pose": p}))
    pasos.append((pasos[-1][0] + 0.2, {"expresion": "determinacion", "mirada": (0.2, -0.3)}))
    cj = Actor(CJ, base, Vista(giro=24, picado=-10), "neutral", (-0.5, -0.4), claves=pasos, borde="#ffd070",
               luz=1)
    enc = encuadrar("americano", cj.esqueleto(), x=420, ajuste=0.92, dy=200)
    mano = enc.punto(cj.esqueleto().marca("mano_b"))
    bolsa = (f'<g transform="translate({f(mano[0] + 16)} {f(mano[1] + 6)})"><g>{ciclo("rotate", [-6, 6, -6], 0.84)}'
             + esc._path("M -40 46 Q 0 -30 40 46", borde=16)
             + esc._rect(-120, 30, 240, 140, "#7a4a2e", 9, 60)
             + esc._path("M -60 34 V 166 M 60 34 V 166", borde=14, color="#4a2c1c") + "</g></g>")
    entra = transforma("translate", [0, 1.4], ["-150 0", "0 0"], dur, "0.2 0.7 0.3 1")
    escena = esc.Capas("".join(fondo) + avion, "".join(medio), "")
    return Plano(uid, dur, escena, actores=[(cj, enc), (bolsa, None)], mover=entra,
                 atmosfera=atm.polvo(6, 26, "#fff0c0", 600, 1300, 0.8),
                 rotulos=[rotulo("1992 · CJ", 320, 96, t=0.35)], vineta=0.45, foco=(440, 800), t_foto=2.1)


def S003():
    """Cementerio al atardecer: CJ de espaldas ante la lápida de su madre."""
    uid, dur = "S003", DUR["S003"]
    hz = 720
    fondo = [esc._grad(f"{uid}cielo", [(0, "#342457"), (0.55, "#b84e6e"), (1, "#ffb25a")]),
             esc._rect(esc.X0, -200, esc.X1 - esc.X0, hz + 260, f"url(#{uid}cielo)"),
             atm.brillo(uid, 250, hz - 60, 360, 300, "#ffe0a0", 0.9), f'<circle cx="250" cy="{hz - 50}" r="92" fill="#ffe0a0"/>',
             esc.edificios(hz + 10, 8, 40, 190, "#5a3766", densidad=0.1, parpadean=0)]
    medio = [palmera(880, hz + 80, 470, -40, 0.8, "#24382c", "#3a2a24"),
             palmera(70, hz + 70, 330, 24, 0.6, "#24382c", "#3a2a24", 1.0),
             esc._path(f"M {esc.X0} {hz + 30} Q 512 {hz - 40} {esc.X1} {hz + 40} V {H + 100} H {esc.X0} Z", "#3c5a3a", 8)]
    for x, y, k in ((150, hz + 70, 0.55), (330, hz + 30, 0.42), (900, hz + 90, 0.6)):
        medio.append(f'<g transform="translate({x} {y}) scale({k})">'
                     + esc._path("M -90 80 V -100 Q 0 -190 90 -100 V 80 Z", "#8b8597", 10)
                     + esc._path("M 0 -100 v 110 M -40 -60 h 80", borde=16, color="#5a5468") + "</g>")
    lapida = [f'<ellipse cx="650" cy="{hz + 380}" rx="270" ry="50" fill="#1b2a1c" opacity="0.6"/>',
              esc._path(f"M 450 {hz + 370} V {hz - 60} Q 650 {hz - 250} 850 {hz - 60} V {hz + 370} Z", "#b4aec0", 11),
              esc._path(f"M 810 {hz - 80} V {hz + 366} H 846 V {hz - 58} Z", "#8a8498"),
              f'<circle cx="650" cy="{hz - 30}" r="84" fill="#f3dfb8" stroke="{TINTA}" stroke-width="9"/>'
              f'<clipPath id="{uid}foto"><circle cx="650" cy="{hz - 30}" r="80"/></clipPath>'
              f'<g clip-path="url(#{uid}foto)">{busto(BEVERLY, 650, hz - 40, 0.55, uid + "bv", 0.05, "feliz")}</g>']
    for i, (t, tam, y) in enumerate((("BEVERLY", 58, 130), ("JOHNSON", 50, 188), ("† 1992", 44, 252))):
        lapida.append(f'<text x="650" y="{hz + y}" text-anchor="middle" font-family="Arial Black, Arial" '
                      f'font-size="{tam}" fill="#35304a">{t}</text>')
    rnd = random.Random(5)
    for _ in range(14):
        x, y = rnd.uniform(470, 830), hz + 360 + rnd.uniform(-10, 40)
        lapida.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="17" fill="{rnd.choice(["#e85a6a", "#f4f1e8", "#f0c23b"])}" '
                      f'stroke="{TINTA}" stroke-width="5"/>')
    base = POSES["de_pie"].con(cabeza_baja=4)
    cj = Actor(CJ, base, Vista(giro=152), "tristeza", claves=[
        (0.15, {}), (1.5, {"pose": base.con(cabeza_baja=30, cabeza_ladeo=-12, torso=9)})],
        borde="#ffb25a", luz=-1)
    enc = Encuadre(285, 1560, 1.35)
    hojas = "".join(
        f'<g><animateTransform attributeName="transform" type="translate" dur="{f(p)}s" begin="{f(-b)}s" '
        f'repeatCount="indefinite" values="-80 {y};1100 {y + 260}"/><ellipse rx="16" ry="8" fill="#e08a3a" '
        f'stroke="{TINTA}" stroke-width="3">{ciclo("rotate", [0, 180, 360], 1.3)}</ellipse></g>'
        for p, b, y in ((3.2, 0.2, 260), (4.1, 1.9, 900), (3.6, 2.8, 210), (4.4, 0.9, 1060)))
    return Plano(uid, dur, esc.Capas("".join(fondo), "".join(medio), ""), detras="".join(lapida),
                 actores=[(cj, enc)], atmosfera=hojas + atm.polvo(3, 24, "#ffd9a0", 400, 1100, 0.8),
                 vineta=0.66, foco=(650, 750), t_foto=1.9)


def S004():
    """Noche: el coche morado de los Ballas pasa disparando frente a la casa."""
    uid, dur = "S004", DUR["S004"]
    hz = 720
    escena = grove(uid, hz, "noche", cartel=False)
    tiros = (1.0, 1.22, 1.48, 1.95, 2.2, 2.5)
    ventana = "".join(
        f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(t + 0.08)}s" fill="freeze"/>'
        f'<g transform="translate({x} {y})"><path d="M -30 -8 L 0 0 L -16 -30 M 0 0 L 26 -22 M 0 0 L 30 14 M 0 0 L -8 32 M 0 0 L -34 18" '
        f'stroke="#e8f4ff" stroke-width="5" fill="none"/><circle r="8" fill="{TINTA}"/></g></g>'
        for t, x, y in ((tiros[0], 290, hz - 80), (tiros[2], 400, hz - 96), (tiros[4], 342, hz - 40)))
    # dos Ballas asomados a las ventanillas, con pañuelo morado
    dentro = (busto(BALLA, -76, -214, 0.36, uid + "b1", -0.25, "furia")
              + busto(BALLA2, 92, -212, 0.34, uid + "b2", -0.35, "furia"))
    arma = (esc._path("M -40 -176 l -86 -22", borde=30) + esc._path("M -40 -176 l -86 -22", borde=16, color=BALLA.piel)
            + esc._path("M -122 -198 l -62 -16", borde=22, color="#343847"))
    tiro_local = "".join(fogonazo(f"{uid}f{i}", -205, -220, 0.62, (t,), 190 + i * 17) for i, t in enumerate(tiros))
    coche = coche_lado(0, 0, 1.0, MORADO, dentro, 0.35, uid=uid)
    k = 1.3
    pasa = (f'<g>{transforma("translate", [0, 0.9, 2.7, dur], [f"-420 {hz + 520}", f"440 {hz + 520}", f"610 {hz + 520}", f"1330 {hz + 520}"], dur, "0.3 0.6 0.6 1")}'
            f'<g transform="scale({k})">{coche}{arma}{tiro_local}</g></g>')
    # la luz de la casa se apaga después de los tiros
    ventana += aparece(esc._rect(236, hz - 112, 192, 100, "#14112a", 0, 4), 2.9, 0.5, 0.75)
    return Plano(uid, dur, escena, detras=ventana, actores=[(pasa, None)], camara=1,
                 atmosfera=atm.niebla(uid, 9, hz + 520, "#8d6aa8", 0.4, 4)
                 + "".join(destello(t, "#ffdca0", 0.28, 0.16) for t in tiros),
                 rotulos=[], vineta=0.7, foco=(512, hz + 100), t_foto=1.5)


def S005():
    """Contrapicado: Tenpenny y Pulaski con la patrulla detrás."""
    uid, dur = "S005", DUR["S005"]
    escena = grove(uid, 860, "ocaso", cartel=False)
    patrulla = coche_lado(520, 1175, 1.25, "#20233a", policia=True, sirena=True, uid=uid)
    base_t = POSES["brazos_cruzados"]
    ten = Actor(TENPENNY, POSES["decidido"].con(cabeza_baja=6), Vista(giro=14, picado=-16), "neutral", (0.3, 0.4),
                borde="#ff5a5a", luz=1, claves=[
                    (0.2, {}), (0.9, {"pose": base_t.con(cabeza_baja=14, cabeza_ladeo=-6), "expresion": "desprecio",
                                      "mirada": (0.2, 0.5)})])
    pul = Actor(PULASKI, POSES["decidido"], Vista(giro=-20, picado=-16), "neutral", (-0.3, 0.4),
                borde="#5a8aff", luz=-1, fase=0.8, parpadeos=(2.4,), claves=[
                    (1.3, {}), (2.0, {"pose": POSES["decidido"].con(brazo_a=((42, 0), (-42, 22)), brazo_b=((42, 0), (-42, 22)), cabeza_baja=12, cabeza_ladeo=8),
                                      "expresion": "desprecio", "mirada": (-0.3, 0.6)})])
    e_t = Encuadre(290, 1440, 1.12)
    e_p = Encuadre(748, 1445, 1.02)
    entra_t = transforma("translate", [0, 0.6], ["-160 40", "0 0"], dur, LLEGA)
    entra_p = transforma("translate", [0, 1.0, 1.6], ["320 40", "320 40", "0 0"], dur, LLEGA)
    return Plano(uid, dur, escena, detras=patrulla, actores=[(ten, e_t, entra_t), (pul, e_p, entra_p)],
                 atmosfera=atm.polvo(11, 20, "#ffd9a0", 300, 1100, 0.6),
                 rotulos=[rotulo("TENPENNY", 320, 64, x=312, t=0.5, caja="#2f55b0"),
                          rotulo("PULASKI", 420, 64, x=726, t=1.6, caja="#2f55b0")],
                 vineta=0.6, foco=(512, 650), t_foto=2.8)


def S006():
    """Detalle: sobre el capó, la pistola en una bolsa de pruebas y la ficha de CJ."""
    uid, dur = "S006", DUR["S006"]
    r = esc._rect
    capo = [r(-140, -100, W + 280, H + 200, "#1b2038"),
            esc._path(f"M -140 120 Q 512 20 1164 120 V {H + 100} H -140 Z", "#2a3154", 10),
            esc._path("M 90 160 L 30 1540 M 934 160 L 994 1540", borde=8, color="#404a7a")]
    for x, col, b in ((100, "#ff3b47", 0), (930, "#3b7bff", 0.3)):
        capo.append(f'<g><animate attributeName="opacity" dur="0.6s" begin="{-b}s" repeatCount="indefinite" '
                    f'calcMode="discrete" values="1;0.15"/>{atm.brillo(uid, x, 330, 620, 620, col, 0.65)}</g>')
    ficha = ('<g transform="translate(350 520) rotate(-7)">'
             + r(-240, -250, 480, 540, "#e2c48c", 9, 14) + r(-214, -224, 428, 488, "#f4efe0", 5)
             + r(-190, -196, 190, 232, "#c4c9d6", 6)
             + f'<clipPath id="{uid}mug"><rect x="-190" y="-196" width="190" height="232"/></clipPath>'
             + f'<g clip-path="url(#{uid}mug)">{busto(CJ, -95, -76, 0.66, uid + "cj", 0.05, "neutral")}</g>'
             + '<text x="24" y="-150" font-family="Arial Black, Arial" font-size="34" fill="#1d2a4a">CARL</text>'
             + '<text x="24" y="-108" font-family="Arial Black, Arial" font-size="34" fill="#1d2a4a">JOHNSON</text>'
             + "".join(r(24, y, w, 14, "#9a9486", 0, 6) for y, w in ((-70, 168), (-34, 130), (2, 158)))
             + '<text x="0" y="130" text-anchor="middle" font-family="Arial Black, Arial" font-size="54" fill="#1d2a4a">ASESINATO</text>'
             + "".join(r(-180, y, w, 14, "#9a9486", 0, 6) for y, w in ((172, 360), (210, 290)))
             + "</g>")
    sello = (f'<g transform="translate(350 770) rotate(-14)"><g opacity="0"><set attributeName="opacity" to="1" begin="1.35s" fill="freeze"/>'
             f'<g>{transforma("scale", [1.35, 1.55], ["2.4", "1"], dur, ARRANCA)}'
             + r(-200, -52, 400, 104, "none", 0, 12).replace('fill="none"', 'fill="#f4efe0" fill-opacity="0.75" stroke="#d0242f" stroke-width="12"')
             + '<text x="0" y="26" text-anchor="middle" font-family="Arial Black, Arial" font-size="70" fill="#d0242f">CULPABLE</text></g></g></g>')
    arma = ('<g transform="translate(580 1045) rotate(7)">'
            + r(-260, -170, 520, 330, "#cfe4ff", 0, 26).replace("/>", "/>").replace('fill="#cfe4ff"', 'fill="#cfe4ff" fill-opacity="0.28" stroke="#e8f4ff" stroke-width="8"')
            + r(-260, -170, 520, 62, "#e8484f", 7, 14)
            + '<text x="0" y="-125" text-anchor="middle" font-family="Arial Black, Arial" font-size="40" fill="#ffffff">PRUEBA 1</text>'
            + esc._path("M -180 -62 L 170 -62 L 176 -12 L 20 -8 L 0 16 L -34 16 L -62 122 L -146 110 L -106 -6 L -176 -10 Z",
                        "#3a3f52", 11)
            + esc._path("M -170 -52 H 160", borde=12, color="#8a93ad")
            + esc._path("M -34 16 Q 0 70 36 -6", borde=11)
            + esc._path("M -230 -90 L -120 140 M -190 -90 L -130 40", borde=13, color="#ffffff", op=0.35)
            + "</g>")
    mano = detalle.brazo((1110, 1520), (820, 1200), TENPENNY.piel, TENPENNY.color)
    for i in range(3):
        mano += detalle.dedo([(780 + i * 20, 1150 + i * 46), (712 + i * 16, 1116 + i * 54), (658 + i * 18, 1126 + i * 58)],
                             (38, 34, 28), TENPENNY.piel, una=False, fundir=False)
    mano += detalle.palma((820, 1200), 74, (785, 1165), 90, TENPENNY.piel)
    empuja = transforma("translate", [0, 0.7], ["380 240", "0 0"], dur, LLEGA)
    toca = ciclo("translate", ["0 0", "-14 -10", "0 0"], 0.9, suma=True)
    entra = anim("translate", [0, 0.55], ["0 -200", "0 0"], dur, LLEGA, ficha)
    return Plano(uid, dur, esc.Capas("".join(capo), "", ""),
                 actores=[(entra, None), (sello, None), (f"<g>{empuja}<g>{toca}{arma}{mano}</g></g>", None)],
                 atmosfera=destello(1.5, "#ffffff", 0.3, 0.18), vineta=0.66, foco=(470, 760), t_foto=2.4)


def S007():
    """Grove Street de día: CJ y su hermano se saludan."""
    uid, dur = "S007", DUR["S007"]
    escena = grove(uid, 760, "dia")
    base = POSES["de_pie"]
    da = base.con(brazo_b=((24, 40), (62, 60)), mano_b="abierta", cabeza_giro=6)
    choca = base.con(brazo_b=((34, 36), (74, 46)), mano_b="puno", cabeza_giro=8, torso=4, ladeo=3)
    cj = Actor(CJ, base, Vista(giro=34), "neutral", (0.6, 0), claves=[
        (0.15, {}), (0.7, {"pose": da, "expresion": "feliz"}), (1.15, {"pose": choca}), (1.6, {"pose": da})])
    sw = Actor(SWEET, base, Vista(giro=-34), "neutral", (-0.6, 0), fase=0.7, parpadeos=(2.2,), claves=[
        (0.2, {}), (0.75, {"pose": da.espejo(), "expresion": "feliz"}), (1.15, {"pose": choca.espejo()}),
        (1.6, {"pose": da.espejo()})])
    e_c = Encuadre(352, 1190, 0.89)
    e_s = Encuadre(668, 1190, 0.92)
    return Plano(uid, dur, escena, actores=[(cj, e_c, transforma("translate", [0, 0.8], ["-190 0", "0 0"], dur, LLEGA)),
                                            (sw, e_s)],
                 atmosfera=atm.polvo(2, 22, "#fff0c0", 600, 1300, 0.7), vineta=0.45, foco=(512, 800), t_foto=1.9)


def S008():
    """Medio de grupo: Sweet, Big Smoke y Ryder, presentados uno a uno."""
    uid, dur = "S008", DUR["S008"]
    escena = esc.desenfocar(grove(uid, 720, "ocaso", cartel=False), uid, 4)
    base = POSES["de_pie"]
    cruz = POSES["brazos_cruzados"]
    saluda = base.con(brazo_b=((62, 30), (168, 24)), mano_b="abierta", cabeza_ladeo=5)
    sw = Actor(SWEET, base, Vista(giro=4), "neutral", claves=[(0.1, {}), (0.6, {"pose": cruz})],
               borde="#ffb560")
    sm = Actor(SMOKE, base, Vista(giro=-16), "neutral", (-0.3, 0), fase=0.6, parpadeos=(2.6,), borde="#ffb560",
               claves=[(1.1, {}), (1.7, {"pose": saluda, "expresion": "feliz"}),
                       (2.9, {"mirada": (-0.9, 0.1)})])
    ry = Actor(RYDER, base, Vista(giro=20), "neutral", (0.3, 0), fase=1.3, parpadeos=(1.2,), borde="#ffb560",
               claves=[(1.9, {}), (2.5, {"pose": cruz.con(cabeza_ladeo=-9, cabeza_baja=-6), "expresion": "desprecio"})])
    e_sm = Encuadre(700, 1390, 1.08)
    e_ry = Encuadre(238, 1350, 0.93)
    e_sw = Encuadre(470, 1480, 1.18)

    def entra(t, dx):
        return transforma("translate", [0, t, t + 0.5], [f"{dx} 30", f"{dx} 30", "0 0"], dur, LLEGA)

    return Plano(uid, dur, escena,
                 actores=[(ry, e_ry, entra(0.5, -420)), (sm, e_sm, entra(0.4, 420)), (sw, e_sw)],
                 atmosfera=atm.polvo(8, 24, "#ffd9a0", 400, 1200, 0.7),
                 rotulos=[rotulo("SWEET", 330, 66, x=470, t=0.25, caja=VERDE),
                          rotulo("BIG SMOKE", 440, 60, x=712, t=1.25, caja=VERDE),
                          rotulo("RYDER", 545, 60, x=232, t=2.05, caja=VERDE)],
                 vineta=0.55, foco=(512, 800), t_foto=2.9)


def S009():
    """Sobre el hombro de un Balla: avisado por radio, vigila a la banda."""
    uid, dur = "S009", DUR["S009"]
    hz = 700
    escena = grove(uid, hz, "ocaso")
    verdes = (fijo(SWEET, POSES["hablar"], 420, hz + 330, 0.46, uid + "v1", 20, "neutral")
              + fijo(CJ, POSES["brazos_cruzados"], 560, hz + 330, 0.45, uid + "v2", -20)
              + fijo(RYDER, POSES["de_pie"], 680, hz + 318, 0.39, uid + "v3", -30))
    # los tres, señalados: una mira que se cierra sobre ellos
    mira = (f'<g transform="translate(545 {hz + 160})"><g opacity="0">'
            '<set attributeName="opacity" to="1" begin="1.1s" fill="freeze"/><g>'
            f'{transforma("scale", [1.1, 1.7], ["2.2", "1"], dur, LLEGA)}'
            '<g>' + ciclo("scale", ["1", "1.05", "1"], 0.8)
            + '<circle r="220" fill="none" stroke="#e8333f" stroke-width="12" stroke-dasharray="70 40"/>'
              '<path d="M -260 0 h 80 M 180 0 h 80 M 0 -260 v 80 M 0 180 v 80" stroke="#e8333f" stroke-width="14"/>'
              "</g></g></g></g>")
    base = POSES["telefono"].con(cabeza_ladeo=6, cabeza_baja=2)
    balla = Actor(BALLA, base, Vista(giro=128), "desprecio", claves=[
        (0.2, {}), (0.8, {"pose": base.con(cabeza_giro=26, cabeza_ladeo=12)}),
        (1.9, {"pose": base.con(cabeza_giro=10)})], penumbra=0.3, borde="#d08aff", luz=1)
    e_b = Encuadre(225, 1760, 1.6)
    coche = coche_lado(1110, hz + 250, 0.6, MORADO, voltear=True, uid=uid)
    asoma = (f'<g>{transforma("translate", [0, 0.3, 2.4], ["230 0", "230 0", "0 0"], dur, "0.2 0.6 0.3 1")}{coche}</g>')
    ondas = "".join(
        f'<path d="M {f(400 + i * 34)} {f(690 - i * 26)} q {40 + i * 10} {50 + i * 14} 0 {100 + i * 28}" fill="none" stroke="#ffffff" '
        f'stroke-width="11" stroke-linecap="round" opacity="0"><animate attributeName="opacity" dur="1.1s" '
        f'begin="{f(0.2 + i * 0.16)}s" repeatCount="indefinite" values="0;0.95;0"/></path>' for i in range(3))
    mx, my = e_b.punto(balla.esqueleto().marca("mano_b"))
    walkie = (f'<g transform="translate({f(mx + 26)} {f(my - 34)}) rotate(14)">'
              + esc._path("M 18 -82 v -70", borde=15) + esc._rect(-36, -86, 72, 150, "#3a4054", 9, 16)
              + esc._rect(-22, -68, 44, 30, "#8ff0a0", 5, 5)
              + esc._path("M -20 -16 h 40 M -20 4 h 40 M -20 24 h 40", borde=6) + "</g>")
    ondas = walkie + ondas
    return Plano(uid, dur, escena, detras=verdes + asoma + mira, actores=[(balla, e_b)], delante=ondas,
                 atmosfera=atm.niebla(uid, 7, hz + 380, "#c2557a", 0.25, 4), vineta=0.66, foco=(545, hz + 150),
                 t_foto=2.6)


def S010():
    """Persecución: el coche verde huye y CJ corre tras él."""
    uid, dur = "S010", DUR["S010"]
    hz = 650
    fondo = [esc._grad(f"{uid}cielo", [(0, "#2a2160"), (0.6, "#a8436c"), (1, "#ff9a50")]),
             esc._rect(esc.X0, -200, esc.X1 - esc.X0, hz + 240, f"url(#{uid}cielo)"),
             atm.brillo(uid, 620, hz - 20, 420, 280, "#ffd080", 0.8),
             esc.edificios(hz, 44, 70, 280, "#4a2d60", densidad=0.2, parpadean=2)]
    vx = 620
    medio = [esc._path(f"M {esc.X0} {hz} H {esc.X1} V {H + 100} H {esc.X0} Z", "#6b4a58", 6),
             esc._path(f"M {vx - 60} {hz} L {vx + 60} {hz} L {vx + 620} {H + 100} L {vx - 900} {H + 100} Z", "#38304a", 8)]
    for i, (y, h) in enumerate(((hz - 10, 90), (hz + 40, 190), (hz + 150, 330))):
        dx = 110 + i * 190
        medio.append(casa(f"{uid}i{i}", vx - dx - 110 - i * 90, y + 20, 100 + i * 80, h * 0.6, "#8f5a52"))
        medio.append(casa(f"{uid}d{i}", vx + dx + 20 + i * 30, y + 20, 100 + i * 70, h * 0.6, "#6f7a62"))
    medio += [palmera(vx - 180, hz + 20, 230, -16, 0.4, "#24382c"), palmera(vx + 190, hz + 20, 250, 16, 0.4, "#24382c"),
              palmera(90, hz + 260, 650, 30, 1.0, "#24382c", "#3a2a24", 0.8)]
    for i in range(6):
        p = 0.9
        medio.append(f'<path fill="#f0c23b"><animate attributeName="d" dur="{p}s" begin="{f(-i * p / 6)}s" repeatCount="indefinite" '
                     f'calcMode="spline" keyTimes="0;1" keySplines="0.55 0 0.85 0.4" '
                     f'values="M {vx - 3} {hz + 6} h 6 l 2 12 h -10 Z;M {vx - 240} {H + 20} h 90 l 20 240 h -130 Z"/></path>')
    # el coche se aleja: empequeñece hacia el punto de fuga y derrapa
    humo = "".join(atm.humo(f"{uid}{i}", x, -20, "#e8dccc", 6, 170, 0.9 + i * 0.13, 1.5) for i, x in enumerate((-190, 190)))
    coche = (f'<g>{transforma("translate", [0, 1.4, 2.8, dur], [f"585 {hz + 470}", f"690 {hz + 320}", f"600 {hz + 220}", f"630 {hz + 170}"], dur, "0.4 0.1 0.6 0.9")}'
             f'<g>{transforma("scale", [0, dur], ["1.08", "0.6"], dur, "0.3 0.2 0.6 1")}'
             f'<g>{ciclo("rotate", [-1.6, 1.6, -1.6], 0.5)}{coche_atras(uid, COCHE_VERDE)}</g>{humo}</g></g>')
    base = POSES["correr"]
    otra = base.espejo()
    zancadas = [(round(0.3 * i, 2), {"pose": otra if i % 2 else base}) for i in range(1, int(dur / 0.3) + 1)]
    cj = Actor(CJ, base, Vista(giro=128), "determinacion", (0.5, -0.1), claves=zancadas, borde="#ffb560", luz=1,
               respira=False)
    # la cabeza girada para que se le vea la cara mientras corre
    for _, cambio in cj.claves:
        cambio["pose"] = cambio["pose"].con(cabeza_giro=-48, mano_a="puno", mano_b="puno")
    cj.pose = cj.pose.con(cabeza_giro=-48)
    e_c = Encuadre(255, 1350, 1.02)
    bote = ciclo("translate", ["0 0", "0 -22", "0 0"], 0.3)
    salto = transforma("translate", [0, 0.6], ["-240 80", "0 0"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas("".join(fondo), "".join(medio), ""), detras=coche,
                 actores=[(f"<g>{salto}<g>{bote}" + _actor_suelto(uid, cj, e_c, dur) + "</g></g>", None)],
                 atmosfera=atm.polvo(14, 34, "#e8c9a0", 800, 1300, 0.8),
                 vineta=0.6, foco=(vx, hz + 150), t_foto=1.05)


def _actor_suelto(uid, actor, enc, dur):
    """El SVG de un actor para envolverlo en más de un grupo animado."""
    return Plano(uid + "x", dur)._actor(0, actor, enc)


def S011():
    """Escondido tras la esquina, CJ ve a Smoke y Ryder dando la mano a un Balla."""
    uid, dur = "S011", DUR["S011"]
    escena = esc.callejon(uid, hz=760, paleta=dict(neon="#b04ae8", neon2="#3fdc7a", cielo2="#6a3a7e"))
    coche = coche_lado(600, 1050, 0.95, COCHE_VERDE, uid=uid)
    base = POSES["de_pie"]
    mano_der = base.con(brazo_b=((16, 50), (30, 72)), mano_b="abierta", torso=3)
    mano_izq = mano_der.espejo()
    sm = Actor(SMOKE, base, Vista(giro=42), "feliz", (0.7, 0), claves=[(0.15, {}), (0.75, {"pose": mano_der})],
               borde="#b04ae8", luz=1)
    ry = Actor(RYDER, POSES["brazos_cruzados"], Vista(giro=30), "desprecio", (0.6, 0), fase=0.9, parpadeos=(1.1,),
               claves=[(0.9, {}), (1.5, {"pose": POSES["brazos_cruzados"].con(cabeza_baja=12), "mirada": (0.9, 0.2)})])
    bl = Actor(BALLA2, base, Vista(giro=-42), "desprecio", (-0.7, 0), fase=0.4,
               claves=[(0.15, {}), (0.75, {"pose": mano_izq}), (1.1, {"pose": mano_izq.con(cabeza_baja=10)})],
               borde="#b04ae8")
    e_ry = Encuadre(420, 1185, 0.8)
    e_sm = Encuadre(590, 1270, 0.96)
    e_bl = Encuadre(815, 1270, 0.93)
    esquina = (esc.ladrillos(uid + "esq", -140, -100, 330, H + 260, "#4a2a34", "#1d0f18", 1.2)
               + esc._rect(-140, -100, 330, H + 260, "#0b0920", op=0.45)
               + esc._path(f"M 190 -100 V {H + 100}", borde=20))
    base_cj = POSES["de_pie"].con(brazo_b=((40, 30), (100, 30)), mano_b="abierta", torso=8, ladeo=6)
    cj = Actor(CJ, base_cj, Vista(giro=130), "sorpresa", claves=[
        (0.2, {}), (0.9, {"pose": base_cj.con(cabeza_giro=-30, cabeza_baja=6, torso=13, ladeo=10)})],
        borde="#3fdc7a", luz=1, penumbra=0.25)
    e_cj = Encuadre(150, 1780, 1.55)
    return Plano(uid, dur, escena, detras=coche + esquina,
                 actores=[(ry, e_ry), (sm, e_sm), (bl, e_bl), (cj, e_cj)],
                 atmosfera=atm.niebla(uid, 5, 1180, "#8d6aa8", 0.3, 4), vineta=0.7, foco=(600, 850), t_foto=1.7)


def S012():
    """Contrapicado: Tenpenny abraza a sus dos soplones."""
    uid, dur = "S012", DUR["S012"]
    escena = esc.desenfocar(esc.callejon(uid, hz=900, paleta=dict(neon="#b04ae8", cielo2="#6a3a7e")), uid, 6)
    cruz = POSES["brazos_cruzados"]
    ten = Actor(TENPENNY, POSES["decidido"], Vista(giro=4, picado=-14), "neutral", claves=[
        (0.15, {}), (0.85, {"pose": cruz.con(cabeza_baja=8, cabeza_ladeo=-7), "expresion": "feliz"}),
        (1.9, {"pose": cruz.con(cabeza_baja=14, cabeza_ladeo=4), "expresion": "desprecio", "mirada": (0, 0.3)})],
        borde="#ff5a8a", luz=1)
    cuenta = POSES["contar_dinero"]
    sm = Actor(SMOKE, cuenta.con(cabeza_baja=18), Vista(giro=24), "feliz", (0.2, 0.7), fase=0.5, borde="#b04ae8",
               claves=[(0.9, {}), (1.6, {"pose": cuenta.con(cabeza_baja=2, cabeza_giro=10), "expresion": "desprecio",
                                         "mirada": (0.6, 0)})])
    ry = Actor(RYDER, cuenta.con(cabeza_baja=16), Vista(giro=-26), "feliz", (-0.2, 0.7), fase=1.2, borde="#b04ae8",
               luz=1, parpadeos=(2.3,), claves=[(1.1, {}), (1.8, {"pose": cuenta.con(cabeza_baja=0, cabeza_ladeo=-8),
                                                                 "mirada": (-0.4, 0)})])
    e_t = Encuadre(512, 1210, 1.14)
    e_sm = Encuadre(262, 1500, 1.0)
    e_ry = Encuadre(765, 1470, 0.92)
    fajos = ""
    for a, enc in ((sm, e_sm), (ry, e_ry)):
        e = a.esqueleto()
        m = [enc.punto(e.marca(n)) for n in ("mano_a", "mano_b")]
        fajos += detalle.fajo((m[0][0] + m[1][0]) / 2, (m[0][1] + m[1][1]) / 2 - 18, -6, 6, True, 170, 82)
    return Plano(uid, dur, escena, actores=[(ten, e_t), (sm, e_sm), (ry, e_ry)], delante=fajos,
                 atmosfera=atm.humo(uid, 880, 900, "#c9b6e0", 6, 520, 2.8, 1.3),
                 rotulos=[rotulo("SOPLONES", 320, 96, t=1.3, caja="#d8343f")],
                 vineta=0.74, foco=(512, 620), t_foto=2.5)


def S013():
    """Detalle: el fajo cambia de manos."""
    uid, dur = "S013", DUR["S013"]
    r = esc._rect
    fondo = (esc._grad(f"{uid}g", [(0, "#2a1140"), (1, "#0d0a20")])
             + r(-140, -100, W + 280, H + 200, f"url(#{uid}g)")
             + atm.brillo(uid, 512, 760, 620, 620, "#b04ae8", 0.5)
             + atm.brillo(uid + "b", 512, 820, 360, 300, "#ffe0a0", 0.55))
    # quien paga: manga morada por la izquierda, el fajo por delante
    paga = detalle.brazo((-260, 1000), (150, 800), BALLA.piel, MORADO)
    paga += detalle.palma((150, 800), 68, (240, 780), 84, BALLA.piel)
    paga += detalle.fajo(432, 790, -6, 9, True, 380, 186)
    paga += detalle.dedo([(180, 752), (270, 706), (356, 732)], (54, 44, 34), BALLA.piel)
    cobra = detalle.brazo((1300, 930), (900, 830), SMOKE.piel, "#1f6e34")
    cobra += detalle.palma((900, 830), 84, (762, 830), 92, SMOKE.piel)
    for i in range(3):
        cobra += detalle.dedo([(770, 868 + i * 30), (680 - i * 10, 900 + i * 40), (610 - i * 8, 874 + i * 44)],
                              (42, 36, 30), SMOKE.piel, una=False, fundir=False)
    cobra += detalle.dedo([(790, 780), (698, 702), (606, 726)], (58, 46, 37), SMOKE.piel)
    a = f'<g>{transforma("translate", [0, 0.6], ["-330 60", "0 0"], dur, LLEGA)}<g>{ciclo("translate", ["0 0", "8 -5", "0 0"], 1.6)}{paga}</g></g>'
    b = f'<g>{transforma("translate", [0, 0.25, 1.0, 1.5, 2.3], ["420 0", "420 0", "0 0", "0 0", "90 14"], dur, "0.45 0 0.3 1")}{cobra}</g>'
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(a, None), (b, None)],
                 delante=billetes(3, 6, 1060, 1250, 100, 900, 0.45),
                 atmosfera=lluvia_billetes(8, 12) + destello(1.0, "#ffe9a0", 0.35, 0.3),
                 vineta=0.72, foco=(512, 800), t_foto=1.35)


def S014():
    """La mira era para Sweet; después caen los barrotes."""
    uid, dur = "S014", DUR["S014"]
    r = esc._rect
    fondo = [r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#59657c")]
    for y in range(60, H + 80, 96):
        fondo.append(esc._path(f"M {esc.X0} {y} H {esc.X1}", borde=6, color="#444e64"))
        for x in range(-140 + (y // 96 % 2) * 110, 1200, 220):
            fondo.append(esc._path(f"M {x} {y} v 96", borde=6, color="#444e64"))
    fondo.append(atm.brillo(uid, 170, 320, 420, 420, "#fff0c0", 0.5))
    base = POSES["de_pie"].con(cabeza_baja=2)
    sw = Actor(SWEET, base, Vista(giro=-8), "neutral", parpadeos=(0.5, 3.2), claves=[
        (0.45, {}), (0.9, {"expresion": "sorpresa", "mirada": (0.3, -0.2)}),
        (1.9, {"expresion": "sorpresa"}),
        (2.6, {"pose": base.con(cabeza_baja=18, cabeza_ladeo=-7), "expresion": "tristeza", "mirada": (-0.3, 0.6)})],
        borde="#fff0c0", luz=-1)
    enc = encuadrar("primer", sw.esqueleto(), x=512, ajuste=0.9, dy=20)
    cx, cy = 512, 600
    mira = (f'<g opacity="1"><animate attributeName="opacity" begin="1.9s" dur="0.3s" fill="freeze" values="1;0"/>'
            f'<g transform="translate({cx} {cy})"><g>{transforma("scale", [0, 0.55], ["2.3", "1"], dur, LLEGA)}<g>'
            f'{ciclo("rotate", [-8, 8, -8], 2.4)}<circle r="300" fill="none" stroke="#e8333f" stroke-width="16"/>'
            '<circle r="230" fill="none" stroke="#e8333f" stroke-width="7" stroke-dasharray="40 26"/>'
            '<path d="M -360 0 h 130 M 230 0 h 130 M 0 -360 v 130 M 0 230 v 130" stroke="#e8333f" stroke-width="18"/>'
            "</g></g></g></g>")
    barras = "".join(r(x - 19, -1800, 38, 3500, "#2f3442", 7, 14) + r(x - 9, -1800, 8, 3500, "#8a93ad")
                     for x in (130, 300, 724, 894))
    barras += r(-60, 965, W + 120, 44, "#2f3442", 7, 10) + r(-60, 318, W + 120, 44, "#2f3442", 7, 10)
    reja = (f'<g>{transforma("translate", [0, 2.0, 2.35, 2.55, 2.75], ["0 -1900", "0 -1900", "0 0", "0 -34", "0 0"], dur, ARRANCA)}'
            f'{barras}</g>')
    return Plano(uid, dur, esc.Capas("".join(fondo), "", ""), actores=[(sw, enc)], delante=mira + reja,
                 atmosfera=destello(2.35, "#ffffff", 0.4, 0.2), vineta=0.7, foco=(512, 640), t_foto=3.3)


def fortaleza_fuera(uid, hz):
    """El edificio de Big Smoke, de noche, visto desde la calle."""
    r = esc._rect
    fondo = (esc._grad(f"{uid}cielo", [(0, "#0b0c26"), (0.6, "#2d2458"), (1, "#7a3f6a")])
             + r(esc.X0, -200, esc.X1 - esc.X0, hz + 260, f"url(#{uid}cielo)")
             + atm.brillo(uid, 512, 360, 500, 420, "#3fdc7a", 0.3)
             + esc.edificios(hz, 61, 120, 420, "#1f1c42", densidad=0.18, parpadean=3))
    medio = [esc._path(f"M 220 {hz} L 268 260 L 756 260 L 804 {hz} Z", "#383652", 10),
             r(300, 196, 424, 70, "#2a2842", 9, 6), r(470, 130, 84, 70, "#2a2842", 9, 4),
             esc._path("M 512 130 V 40", borde=12)]
    for f_ in range(5):
        y = 318 + f_ * 92
        for i in range(5):
            x = 306 + i * 86 - f_ * 4
            viva = (f_ + i * 2) % 3 == 0
            medio.append(r(x, y, 62, 56, "#8ff0a0" if viva else "#1a1830", 6, 4))
            if viva:
                medio.append(atm.brillo(f"{uid}{f_}{i}", x + 31, y + 28, 80, 66, "#8ff0a0", 0.4))
    medio += [r(424, hz - 190, 176, 190, "#15131f", 10, 6), atm.brillo(uid + "p", 512, hz - 90, 190, 180, "#ffcf7a", 0.6),
              r(452, hz - 172, 120, 172, "#ffcf7a", 6),
              esc._path(f"M {esc.X0} {hz} H {esc.X1} V {H + 100} H {esc.X0} Z", "#26243c", 9),
              esc._path(f"M 424 {hz} L 250 {H + 100} H 774 L 600 {hz} Z", "#3a3654", 7)]
    for x in (110, 915):
        medio.append(esc._path(f"M {x} {hz + 20} V {hz - 250}", borde=16)
                     + atm.brillo(f"{uid}f{x}", x, hz - 260, 120, 110, "#ffdf90", 0.9, parpadeo=2.2 if x < 500 else None))
    medio.append(atm.brillo(uid + "d", 512, 231, 130, 80, "#3fdc7a", 0.8, parpadeo=2.6)
                 + f'<text x="512" y="255" text-anchor="middle" font-family="Arial Black, Arial" font-size="70" '
                   f'fill="#baffc8" stroke="{TINTA}" stroke-width="8" paint-order="stroke">$ $ $</text>')
    return esc.Capas(fondo, "".join(medio), "")


def S015():
    """Meses después: CJ vuelve y camina solo hacia la fortaleza."""
    uid, dur = "S015", DUR["S015"]
    escena = fortaleza_fuera(uid, 850)
    base = POSES["caminar"].con(brazo_b=((14, 6), (10, 14)), mano_b="pistola")
    pasos = []
    for i in range(1, 10):
        p = base if i % 2 == 0 else base.con(pierna_a=base.pierna_b, pierna_b=base.pierna_a,
                                             brazo_a=((8, -22), (6, -4)))
        pasos.append((i * 0.46, {"pose": p}))
    cj = Actor(CJ, base, Vista(giro=172), "determinacion", claves=pasos, borde="#8ff0a0", luz=1, respira=False,
               penumbra=0.12)
    avanza = (f'<g>{transforma("translate", [0, dur], ["370 1420", "450 1225"], dur, "0.3 0.2 0.6 0.9")}'
              f'<g>{transforma("scale", [0, dur], ["0.99", "0.72"], dur, "0.3 0.2 0.6 0.9")}'
              f'<g>{ciclo("translate", ["0 0", "0 -12", "0 0"], 0.46)}'
              + _actor_suelto(uid, cj, Encuadre(0, 0, 1.0), dur) + "</g></g></g>")
    sombra = f'<ellipse cx="430" cy="1290" rx="170" ry="28" fill="#05040f" opacity="0.5"/>'
    return Plano(uid, dur, escena, actores=[(sombra, None), (avanza, None)],
                 atmosfera=atm.niebla(uid, 3, 1230, "#7a6aa8", 0.45, 6, 90),
                 rotulos=[rotulo("MESES DESPUÉS", 1110, 72, t=0.3)], vineta=0.66, foco=(512, 700), t_foto=1.9)


def interior_fortaleza(uid, hz=800):
    r = esc._rect
    fondo = [esc._grad(f"{uid}pared", [(0, "#10201c"), (1, "#2c4a3a")]),
             r(esc.X0, -200, esc.X1 - esc.X0, hz + 420, f"url(#{uid}pared)")]
    for x in (60, 760):
        cid = f"{uid}v{x}"
        fondo.append(f'<clipPath id="{cid}"><rect x="{x}" y="{hz - 560}" width="210" height="330"/></clipPath>'
                     + r(x, hz - 560, 210, 330, "#1b2154") + f'<g clip-path="url(#{cid})">'
                     + esc.edificios(hz - 230, x, 60, 220, "#2c2f66", x0=x, x1=x + 210, ancho=(34, 60)) + "</g>"
                     + r(x, hz - 560, 210, 330, "none", 14)
                     + "".join(esc._path(f"M {x + 4} {hz - 540 + i * 42} h 202", borde=9, color="#0f1a16") for i in range(8)))
    fondo.append(r(esc.X0, hz + 200, esc.X1 - esc.X0, H, "#1a2620", 7))
    medio = [esc._path(f"M 512 -100 V {hz - 560}", borde=8),
             esc._path(f"M 420 {hz - 520} Q 512 {hz - 620} 604 {hz - 520} Z", "#c9a24a", 8),
             atm.brillo(uid, 512, hz - 500, 420, 300, "#ffe6a0", 0.55, parpadeo=3.3)]
    # montañas de fajos a los lados
    for x0, y0, n in ((-20, hz + 250, 4), (150, hz + 280, 2), (850, hz + 260, 5), (700, hz + 290, 2)):
        for i in range(n):
            medio.append(detalle.fajo(x0 + 80 + (i % 2) * 14, y0 - i * 66, (i % 3 - 1) * 5, 5, True, 190, 70))
    return esc.Capas("".join(fondo), "".join(medio), "")


def sillon(uid, x, y, s=1.0):
    """Sillón morado de respaldo alto; `y` es el suelo."""
    r = esc._rect
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + esc._path("M -270 -40 V -520 Q -260 -640 0 -650 Q 260 -640 270 -520 V -40 Z", "#7a2f4a", 11)
            + esc._path("M -196 -480 Q 0 -590 196 -480", borde=10, color="#a84a68")
            + r(-330, -300, 130, 280, "#8f3a58", 10, 50) + r(200, -300, 130, 280, "#8f3a58", 10, 50)
            + r(-230, -180, 460, 100, "#a84a68", 10, 34) + r(-250, -90, 500, 70, "#6a2840", 10, 20)
            + r(-270, -30, 50, 40, "#c9a24a", 8, 8) + r(220, -30, 50, 40, "#c9a24a", 8, 8) + "</g>")


def S016():
    """Big Smoke en su trono de dinero: no se arrepiente."""
    uid, dur = "S016", DUR["S016"]
    escena = interior_fortaleza(uid, 800)
    base = POSES["sentado"]
    reposo = base.con(brazo_a=((40, 10), (60, 40)), brazo_b=((40, 10), (60, 40)), mano_a="relajada", mano_b="relajada")
    niega = reposo.con(cabeza_giro=-18, cabeza_baja=-4)
    abre = base.con(brazo_a=((62, 28), (112, 44)), brazo_b=((62, 28), (112, 44)), mano_a="abierta", mano_b="abierta",
                    cabeza_baja=-8, cabeza_ladeo=8)
    sm = Actor(SMOKE, reposo, Vista(giro=6, picado=-6), "desprecio", claves=[
        (0.3, {}), (0.8, {"pose": niega}), (1.25, {"pose": reposo.con(cabeza_giro=18, cabeza_baja=-4)}),
        (1.7, {"pose": niega}), (2.2, {"pose": reposo}), (3.0, {"pose": abre, "expresion": "feliz"})],
        borde="#8ff0a0", luz=1, parpadeos=(0.4, 2.6))
    enc = Encuadre(512, 1185, 1.22)
    humo = atm.humo(uid, 230, 880, "#c6e6cf", 8, 640, 3.2, 1.8) + atm.humo(uid, 830, 1000, "#c6e6cf", 8, 680, 3.7, 1.8)
    mesa = (esc._rect(110, 1150, 804, 56, "#5a3424", 10, 12) + esc._rect(150, 1204, 724, 400, "#3a2018", 10)
            + detalle.fajo(230, 1110, -8, 4, True, 180, 74) + detalle.fajo(800, 1104, 7, 5, True, 180, 74)
            + billetes(21, 7, 1138, 1186, 330, 700, 0.36))
    return Plano(uid, dur, escena, detras=sillon(uid, 512, 1200, 1.05),
                 actores=[(sm, enc), (mesa, None)],
                 atmosfera=humo + lluvia_billetes(31, 9), vineta=0.66, foco=(512, 650), t_foto=3.8)


def S017():
    """CJ apunta y dispara; fogonazo, caen las gafas y todo se apaga."""
    uid, dur = "S017", DUR["S017"]
    escena = esc.desenfocar(interior_fortaleza(uid, 860), uid, 5)
    vista = Vista(giro=56, picado=-10)
    apunta = POSES["apuntar"].con(cabeza_baja=7, cabeza_giro=2)
    baja = apunta.con(brazo_b=((14, 20), (10, 34)), brazo_a=((12, 6), (8, 20)), cabeza_baja=14)
    cj = Actor(CJ, baja, vista, "tristeza", (0.5, 0.2), borde="#8ff0a0", luz=1, parpadeos=(0.45,), claves=[
        (0.35, {}), (1.05, {"pose": apunta, "expresion": "determinacion", "mirada": (0.7, 0)}),
        (1.6, {"pose": apunta}),
        (1.72, {"pose": apunta.con(brazo_b=((28, 78), (30, 104)), torso=-3), "expresion": "dolor"}),
        (2.3, {"pose": apunta, "expresion": "dolor"}),
        (3.4, {"pose": baja.con(cabeza_baja=18), "expresion": "tristeza", "mirada": (0.3, 0.8)})])
    enc = Encuadre(318, 1545, 1.45)
    ref = rig.Esqueleto(CJ, apunta, vista)
    mx, my = enc.punto(ref.marca("mano_b"))
    tiro = fogonazo(uid, min(mx + 215, 915), my - 44, 0.72, (1.62,), 8)
    gafas = (f'<g>{transforma("translate", [0, 2.3, 2.9, 3.05, 3.2], ["760 -200", "760 -200", "740 1440", "740 1390", "740 1425"], dur, ARRANCA)}'
             f'<g>{transforma("rotate", [2.3, 3.2], ["-50", "14"], dur)}'
             + esc._rect(-112, -40, 100, 72, "#cfe4ff", 11, 24) + esc._rect(12, -40, 100, 72, "#cfe4ff", 11, 24)
             + esc._path("M -12 -10 Q 0 -24 12 -10 M -112 -16 l -40 -18 M 112 -16 l 40 -18", borde=11)
             + esc._path("M -90 -24 L -40 20 M 40 -30 L 70 4 L 52 22", borde=6, color="#ffffff")
             + "</g></g>")
    apagon = (f'<rect width="{W}" height="{H}" fill="#0a0618" opacity="0"><animate attributeName="opacity" begin="2.6s" '
              f'dur="1.6s" fill="freeze" values="0;0.45"/></rect>')
    return Plano(uid, dur, escena, actores=[(cj, enc)], delante="",
                 atmosfera=atm.humo(uid, 860, 1150, "#c6e6cf", 7, 700, 3.0, 1.6) + tiro
                 + destello(1.62, "#ffffff", 0.6, 0.4) + apagon + gafas,
                 vineta=0.74, foco=(512, 620), t_foto=1.63)


def camion(uid):
    """Camión de bomberos volcado de morro; origen en el suelo, centrado."""
    r = esc._rect
    escalera = "M -370 -330 L 130 -420 M -360 -286 L 140 -376" + "".join(
        f" M {x} {-330 - (x + 370) * 0.18} l 8 44" for x in range(-340, 120, 56))
    return ('<g transform="rotate(9)">'
            + r(-390, -270, 540, 220, "#d8323c", 11, 16) + r(150, -310, 230, 260, "#d8323c", 11, 34)
            + esc._path("M 186 -282 L 320 -282 Q 352 -278 356 -240 L 356 -180 L 186 -180 Z", "#1b2036", 9)
            + esc._path("M 196 -270 L 250 -190 M 240 -276 L 310 -200 M 270 -230 L 340 -250", borde=6, color="#e8f4ff")
            + r(-390, -150, 770, 40, "#f4f1e8", 7)
            + "".join(r(x, -250, 110, 82, "#b0222c", 8, 8) for x in (-360, -232, -104))
            + esc._path(escalera, borde=18) + esc._path(escalera, borde=8, color="#cfd4de")
            + f'<text x="-118" y="-64" text-anchor="middle" font-family="Arial Black, Arial" font-size="44" fill="#ffffff">FIRE DEPT</text>'
            + r(230, -340, 80, 32, "#ff5a5a", 7, 10)
            + f'<g><animate attributeName="opacity" dur="0.45s" repeatCount="indefinite" calcMode="discrete" values="1;0.1"/>'
              f'{atm.brillo(uid, 270, -325, 180, 150, "#ff3b47", 0.9)}</g>'
            + rueda(-270, -40, 66) + rueda(-110, -40, 66) + rueda(268, -40, 66, 1.4) + "</g>")


def llama(x, y, s, fase):
    d1 = "M -60 0 Q -80 -70 -34 -110 Q -36 -60 -10 -56 Q -26 -130 16 -186 Q 16 -104 52 -84 Q 62 -122 52 -148 Q 100 -86 66 0 Z"
    d2 = "M -30 0 Q -34 -46 -8 -68 Q 0 -36 18 -40 Q 16 -76 36 -96 Q 58 -46 42 0 Z"
    return (f'<g transform="translate({x} {y}) scale({s})"><g>{ciclo("scale", ["1 1", "0.9 1.18", "1.08 0.9", "1 1"], 0.55, fase)}'
            f'<path d="{d1}" fill="#f0782a" stroke="{TINTA}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="{d2}" fill="#ffd25a"/></g></g>')


def S018():
    """Cae Tenpenny junto al camión en llamas; después, la foto del amigo y la pregunta."""
    uid, dur = "S018", DUR["S018"]
    hz = 640
    escena = grove(uid, hz, "noche", cartel=False)
    restos = (atm.brillo(uid + "fu", 560, hz + 200, 560, 420, "#ff8a2a", 0.65)
              + f'<g>{transforma("translate", [0, 0.55, 0.75, 0.95], ["560 -150", "0 0", "0 -34", "0 0"], dur, ARRANCA)}'
              f'<g transform="translate(540 {hz + 300}) scale(0.92)">{camion(uid)}</g></g>'
              + aparece(llama(240, hz + 300, 0.9, 0.1) + llama(830, hz + 320, 1.2, 0.3) + llama(690, hz + 20, 0.8, 0.2), 0.55)
              + atm.humo(uid, 700, hz - 20, "#6a6078", 9, 520, 3.0, 2.0))
    caido = POSES["caido"]
    aturdido = replace(cara.EXPRESIONES["dolor"], lagrima=0, parpado=0.9)
    ten = Actor(TENPENNY, POSES["manos_arriba"].con(torso=-14), Vista(giro=-48, picado=14), "miedo", claves=[
        (0.6, {}), (1.35, {"pose": caido.con(cabeza_baja=-6), "expresion": aturdido})], borde="#ff8a2a", luz=-1,
        parpadeos=())
    enc = Encuadre(285, hz + 650, 1.0)
    golpe = transforma("translate", [0, 0.6, 1.3], ["150 -120", "150 -120", "0 0"], dur, ARRANCA)
    polaroid = (f'<rect x="-190" y="-210" width="380" height="450" rx="12" fill="#f8f5ea" stroke="{TINTA}" stroke-width="10"/>'
                f'<clipPath id="{uid}pol"><rect x="-162" y="-182" width="324" height="320"/></clipPath>'
                f'<g clip-path="url(#{uid}pol)">' + esc._rect(-162, -182, 324, 320, "#f2b566")
                + busto(CJ, -74, 10, 0.72, uid + "pc", 0.35, "feliz") + busto(SMOKE, 80, 4, 0.76, uid + "ps", -0.3, "feliz")
                + "</g>" + esc._rect(-162, -182, 324, 320, "none", 7)
                + '<text x="0" y="205" text-anchor="middle" font-family="Arial Black, Arial" font-size="42" fill="#1d2a4a">AMIGOS</text>')
    # la rotura: la foto se parte al final
    grieta = (f'<path d="M 20 -210 L -16 -110 L 24 -40 L -20 40 L 18 120 L -6 240" fill="none" stroke="{TINTA}" '
              f'stroke-width="13" stroke-linejoin="round" stroke-dasharray="520" stroke-dashoffset="520">'
              f'<animate attributeName="stroke-dashoffset" begin="3.3s" dur="0.4s" fill="freeze" values="520;0"/></path>')
    foto = (f'<g>{transforma("translate", [0, 2.1, 2.65], ["720 1900", "720 1900", "712 700"], dur, LLEGA)}'
            f'<g>{transforma("rotate", [2.1, 2.75], ["24", "6"], dur, LLEGA)}<g>{ciclo("translate", ["0 0", "0 -12", "0 0"], 2.0)}'
            f'{polaroid}{grieta}</g></g></g>')
    velo = (f'<rect width="{W}" height="{H}" fill="#0a0618" opacity="0"><animate attributeName="opacity" begin="2.1s" '
            f'dur="0.5s" fill="freeze" values="0;0.38"/></rect>')
    return Plano(uid, dur, escena, detras=restos, actores=[(ten, enc, golpe)],
                 atmosfera=atm.polvo(17, 40, "#ffb35a", 400, 1250, 0.95) + destello(0.56, "#ffb060", 0.7, 0.35)
                 + velo + foto,
                 rotulos=[rotulo("¿PERDÓN?", 350, 110, t=2.5, caja="#d8343f")],
                 vineta=0.68, foco=(512, 800), t_foto=3.9)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 19)}


# ================================================================ hojas de reparto

HOJAS = {
    "cj": (CJ, "determinacion", "de_pie"),
    "sweet": (SWEET, "neutral", "de_pie"),
    "smoke": (SMOKE, "feliz", "de_pie"),
    "ryder": (RYDER, "desprecio", "de_pie"),
    "tenpenny": (TENPENNY, "desprecio", "de_pie"),
    "pulaski": (PULASKI, "neutral", "de_pie"),
    "beverly": (BEVERLY, "feliz", "de_pie"),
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
