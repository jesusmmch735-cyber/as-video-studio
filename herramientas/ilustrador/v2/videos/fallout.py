"""
«Fallout 4: el bebé que buscaba»: 22 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/fallout.py                  # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/fallout.py S009 padre hoja  # algo suelto

Salida: data/ilustraciones/fallout_4_la_historia_de_shaun/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
Las fechas: las bombas en 2077, el despertar a medias en 2227 y la salida en 2287.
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
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, suave, capsula,  # noqa: E402
                     escribir, anima, transforma, ciclo, ciclo_attr, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "fallout_4_la_historia_de_shaun"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-03" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r_ = esc._rect
p_ = esc._path
grad = esc._grad
Capas = esc.Capas

AZUL_MONO = "#2b62b8"
AMARILLO = "#ffd23f"
VERDE = "#63ff8d"
HIELO = "#d9f4ff"
ROJO = "#ff2d3f"
METAL = "#8b929c"


# ================================================================ reparto

PADRE = Personaje("padre", piel="#eab793", pelo=("corto", "#6a4125"), ojos="#3f6480", superior="mono",
                  color=AZUL_MONO, pantalon=AZUL_MONO, zapatos="#4a3220", mandibula="cuadrada",
                  corpulencia=1.08, accesorios=("pipboy",))
PADRE_CIVIL = PADRE.con(nombre="padre_civil", superior="camisa", color="#c9573f", interior="#f1e4cc",
                        pantalon="#8a7454", accesorios=())
NORA = Personaje("nora", piel="#f3c8ab", pelo=("mono", "#8a4a27"), ojos="#4d7a52", superior="camisa",
                 color="#e8a0ad", interior="#fbf1e4", pantalon="#7a5a8c", zapatos="#6b3040",
                 mandibula="fina", corpulencia=0.86, accesorios=("pestanas",))
NORA_REF = NORA.con(nombre="nora_ref", superior="mono", color=AZUL_MONO, pantalon=AZUL_MONO)
SHAUN = Personaje("shaun_viejo", piel="#e6b9a0", pelo=("raya", "#eef0f3"), ojos="#3f6480",
                  superior="abrigo", color="#f4f5f2", interior="#8fa4b8", pantalon="#59616e",
                  zapatos="#24262c", mandibula="cuadrada", corpulencia=0.88, barba="completa",
                  accesorios=("arrugas", "ojeras"))
KELLOGG = Personaje("kellogg", piel="#d79f7e", pelo=("calvo", "#4a3020"), ojos="#6d7d86", superior="abrigo",
                    color="#5b4a37", interior="#43474f", pantalon="#33343a", zapatos="#1d1815",
                    mandibula="cuadrada", corpulencia=1.18, barba="completa",
                    accesorios=("cicatriz", "gabardina"))
CIENTIFICO = Personaje("cientifico", piel="#c9906c", pelo=("rapado", "#1f1a18"), superior="abrigo",
                       color="#eef2f4", interior="#7fb8c4", pantalon="#69717d", zapatos="#2a2d33",
                       corpulencia=0.95, accesorios=("gafas", "bata"))
ENCAPUCHADO = Personaje("encapuchado", piel="#cfa488", pelo=("rapado", "#222222"), superior="abrigo",
                        color="#d5d8cf", interior="#9a9e92", pantalon="#b9bdb2", zapatos="#3a3d38",
                        corpulencia=1.05, accesorios=("traje_nbq", "bata"))

LLORA = replace(cara.EXPRESIONES["tristeza"], parpado=0.2, boca_ancho=30, boca_arriba=-7, boca_abajo=12,
                dientes=0.4, lagrima=1, ceja_int=-22)
GRITA = replace(cara.EXPRESIONES["miedo"], boca_ancho=38, boca_arriba=-16, boca_abajo=40, dientes=1,
                sudor=1, pupila=0.6)
CERRADOS = replace(cara.EXPRESIONES["neutral"], parpado=1.0, parpado_inf=0.2, boca_ancho=22)
ENTREABRE = replace(cara.EXPRESIONES["neutral"], parpado=0.5, boca_ancho=20, boca_arriba=-4, boca_abajo=8)
SERENO = replace(cara.EXPRESIONES["neutral"], parpado=0.34, ceja_int=-9, ceja_ext=4, comisura_a=-6,
                 comisura_b=-6, boca_ancho=28)
SUPLICA = replace(cara.EXPRESIONES["tristeza"], parpado=0.3, boca_abajo=14, boca_arriba=-6, dientes=0.5,
                  lagrima=0)


# ================================================================ rasgos que la librería no trae

cara._PELOS["mono"] = (15, -58, 10)
_accesorios_base = cara._accesorios
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo


def _pelo_detras(p, psi):
    if p.pelo[0] != "mono":
        return _pelo_detras_base(p, psi)
    color = p.pelo[1]
    s, c = math.sin(psi), math.cos(psi)
    x = -92 * s
    y = -108 if c > -0.3 else -40
    return G(N("circle", cx=x, cy=y, r=46, fill=color, stroke=TINTA, stroke_width=7),
             N("path", d=f"M {f(x - 26)} {y - 12} Q {f(x)} {y - 36} {f(x + 24)} {y - 14}", fill="none",
               stroke=claro(color, 0.3), stroke_width=7, stroke_linecap="round"),
             N("path", d=suave([(-104 - 6 * s, -30), (-70, -100), (0 - 10 * s, -118), (70, -100),
                                (104 - 6 * s, -30), (84, 40), (-84, 40)]),
               fill=oscuro(color, 0.15), stroke=TINTA, stroke_width=6))


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    extra = []
    ver = 1 if c > 0.2 else 0
    cx = 80 * s
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 24 * k
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -20 l {f(lado * 14 * k)} -8 M {f(xo)} -11 l "
                                     f"{f(lado * 14 * k)} -1", fill="none", stroke=TINTA, stroke_width=o * 0.9,
                           stroke_linecap="round", opacity=vis))
    if "arrugas" in ac:
        piel = oscuro(p.piel, 0.34)
        d = f"M {f(cx - 40)} -70 Q {f(cx)} -80 {f(cx + 40)} -70 M {f(cx - 30)} -84 Q {f(cx)} -92 {f(cx + 30)} -84"
        for lado in (-1, 1):
            x = cx + lado * 66 * max(0.3, c)
            d += (f" M {f(x)} -4 l {f(lado * 15)} -7 M {f(x + lado * 2)} 7 l {f(lado * 15)} 2"
                  f" M {f(cx + lado * 26)} 28 Q {f(cx + lado * 44)} 46 {f(cx + lado * 42)} 66")
        extra.append(N("path", d=d, fill="none", stroke=piel, stroke_width=o * 0.55,
                       stroke_linecap="round", opacity=ver))
        # cejas blancas
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 87 - 12 * abs(s))
            extra.append(N("path", d=f"M {f(x - 24 * k)} -44 Q {f(x)} -54 {f(x + 24 * k)} -43", fill="none",
                           stroke="#f4f5f7", stroke_width=o * 1.5, stroke_linecap="round", opacity=vis))
    if "traje_nbq" in ac:
        # capucha de protección con visor oscuro
        extra.append(N("path", d="M -118 40 C -140 -100 -70 -146 0 -146 C 70 -146 140 -100 118 40 "
                                 "C 100 122 50 136 0 136 C -50 136 -100 122 -118 40 Z", fill="#d8dbd2",
                       stroke=TINTA, stroke_width=o * 1.3))
        extra.append(N("path", d=f"M {f(cx - 84)} -46 Q {f(cx)} -76 {f(cx + 84)} -46 Q {f(cx + 92)} 30 "
                                 f"{f(cx)} 40 Q {f(cx - 92)} 30 {f(cx - 84)} -46 Z", fill="#1d2a33",
                       stroke=TINTA, stroke_width=o, opacity=ver))
        extra.append(N("path", d=f"M {f(cx - 60)} -32 L {f(cx - 20)} -46", fill="none", stroke="#9fe3ff",
                       stroke_width=o * 1.3, stroke_linecap="round", opacity=0.8 * ver))
        extra.append(N("circle", cx=cx, cy=78, r=30, fill="#70756b", stroke=TINTA, stroke_width=o,
                       opacity=ver))
    return G(_accesorios_base(p, psi, o), *extra)


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    g = math.radians(esq.vista.giro)
    frente = math.cos(g) > -0.2
    capas = [base]
    if p.superior == "mono":
        centro = 0 if frente else math.pi
        capas.append(rig._trazo(esq, [(194, centro), (110, centro), (4, centro)], AMARILLO, o * 1.6))
        capas.append(rig._trazo(esq, [(196, centro - 1.1), (172, centro), (196, centro + 1.1)], AMARILLO, o * 2.4))
        capas.append(rig._trazo(esq, [(2, centro - 1.4), (-2, centro), (2, centro + 1.4)], AMARILLO, o * 2.2))
        if not frente:
            q, _ = rig._punto_torso(esq, 98, math.pi, 1.06)
            capas.append(N("rect", x=q[0] - 56, y=q[1] - 36, width=112, height=66, rx=14, fill="#1d4486"))
            capas.append(N("text", texto="111", x=q[0], y=q[1] + 17, text_anchor="middle",
                           font_family="Arial Black, Arial", font_size=54, fill=AMARILLO, stroke=TINTA,
                           stroke_width=6, paint_order="stroke"))
    if "gabardina" in p.accesorios or "bata" in p.accesorios or p.nombre == "shaun_viejo":
        # faldón largo hasta media pierna, con la abertura por delante
        anc = p.corpulencia
        cad = [esq.proy(esq.piernas3[n][0]) for n in "ab"]
        rod = [esq.proy(esq.piernas3[n][1]) for n in "ab"]
        izq, der = sorted(zip(cad, rod), key=lambda par: par[0][0] + par[1][0])
        a = (izq[0][0] - 44 * anc, izq[0][1] - 26)
        b = (der[0][0] + 44 * anc, der[0][1] - 26)
        c = (der[1][0] + 52 * anc, der[1][1] + 46)
        d = (izq[1][0] - 52 * anc, izq[1][1] + 46)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        n_ = ((c[0] + d[0]) / 2, (c[1] + d[1]) / 2)
        capas.append(N("path", d=f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])} L {f(c[0])} {f(c[1])} "
                                 f"Q {f(n_[0])} {f(n_[1] + 30)} {f(d[0])} {f(d[1])} Z",
                       fill=p.color, stroke=TINTA, stroke_width=o * 1.4, stroke_linejoin="round"))
        capas.append(N("path", d=f"M {f(a[0] + 14)} {f(a[1] + 40)} L {f(d[0] + 26)} {f(d[1] - 14)} "
                                 f"M {f(b[0] - 14)} {f(b[1] + 40)} L {f(c[0] - 26)} {f(c[1] - 14)}",
                       fill="none", stroke=oscuro(p.color, 0.28), stroke_width=o, stroke_linecap="round"))
        capas.append(N("path", d=f"M {f(m[0])} {f(m[1] + 34)} L {f(n_[0])} {f(n_[1] + 12)}", fill="none",
                       stroke=TINTA, stroke_width=o * 1.1, stroke_linecap="round"))
        capas.append(rig._trazo(esq, [(4, -1.4), (0, 0), (4, 1.4)], oscuro(p.color, 0.35), o * 3))
        if "gabardina" in p.accesorios:
            capas.append(rig._forma(esq, [(10, -0.2), (10, 0.2), (-14, 0.2), (-14, -0.2)], "#c9a557", o))
    return G(*capas)


def _brazo(esq, n, o, luz):
    p = esq.p
    base = _brazo_base(esq, n, o, luz)
    if "pipboy" not in p.accesorios or n != "a":
        return base
    _, c, m = (esq.proy(q) for q in esq.brazos3[n])

    def entre(k):
        return (c[0] + (m[0] - c[0]) * k, c[1] + (m[1] - c[1]) * k)

    ang = math.degrees(math.atan2(m[1] - c[1], m[0] - c[0]))
    q = entre(0.56)
    k = m[2]
    aparato = G(
        N("rect", x=-36, y=-30, width=72, height=60, rx=12, fill="#8a8466", stroke=TINTA, stroke_width=o),
        N("rect", x=-24, y=-20, width=44, height=36, rx=6, fill="#12351f", stroke=TINTA, stroke_width=o * 0.6),
        N("path", d="M -18 -9 L 12 -9 M -18 0 L 4 0 M -18 9 L 10 9", fill="none", stroke=VERDE,
          stroke_width=4, stroke_linecap="round", extra=ciclo_attr("opacity", [1, 0.45, 1], 1.1)),
        N("circle", cx=28, cy=-12, r=5, fill=AMARILLO),
        N("circle", cx=28, cy=8, r=5, fill="#c0563a"))
    return G(base, rig.T("translate", f"{f(q[0])} {f(q[1])}",
                         rig.T("rotate", f(ang), rig.T("scale", f(k), aparato))))


cara.pelo_detras = _pelo_detras
cara._accesorios = _accesorios
rig._torso = _torso
rig._brazo = _brazo

ACUNAR = Pose(brazo_a=((12, 22), (-62, 64)), brazo_b=((12, 22), (-62, 64)), mano_a="abierta",
              mano_b="abierta", cabeza_baja=14)
CORRER = POSES["correr"]
CORRER_BEBE = CORRER.con(brazo_a=ACUNAR.brazo_a, brazo_b=ACUNAR.brazo_b, mano_a="abierta",
                         mano_b="abierta", torso=14)


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def mueve(contenido, tiempos, valores, dur, curvas=LLEGA):
    return g(contenido, transforma("translate", tiempos, valores, dur, curvas))


def escala_en(x, y, contenido, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{transforma("scale", tiempos, valores, dur, curvas)}'
            f'<g transform="translate({f(-x)} {f(-y)})">{contenido}</g></g></g>')


def vaiven(contenido, dx=0, dy=14, periodo=2.4, fase=0.0):
    return g(contenido, ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0"], periodo, fase))


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4, desde=1):
    return (f'<g opacity="{desde}"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" values="{desde};0"/>{svg}</g>')


def destello(t, color="#fff4cc", op=0.8, dur=0.45):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def elip(x, y, rx, ry, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} '
            f'opacity="{f(op)}">{extra}</ellipse>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes, hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def act(uid, actor, enc, dur):
    """El SVG de un actor, para envolverlo en los grupos que haga falta."""
    return Plano(uid, dur)._actor(0, actor, enc)


def txt(x, y, t, tam, color="#1d2a4a", borde=0, ancla="middle"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="Arial Black, Arial" '
            f'font-weight="900" font-size="{f(tam)}" fill="{color}"{b}>{t}</text>')


def cielo(uid, paradas, y1=H + 200):
    return grad(f"{uid}cielo", paradas) + r_(-160, -200, W + 320, y1 + 200, f"url(#{uid}cielo)")


def poli(pts, fill, borde=7, op=1, extra=""):
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
    return p_(d, fill, borde, op=op, extra=extra)


# ---------------------------------------------------------------- bebé

def bebe(uid, x, y, s=1.0, dormido=True, manta="#f6e3b4", fase=0.0):
    """Shaun envuelto en su manta amarilla; (x, y) es el centro del fardo."""
    ojos = (p_("M -36 -60 q 12 11 24 0 M 12 -60 q 12 11 24 0", borde=7)
            if dormido else
            circ(-24, -58, 11, "#3f6480", 5) + circ(24, -58, 11, "#3f6480", 5)
            + circ(-27, -61, 4, "#ffffff") + circ(21, -61, 4, "#ffffff"))
    cuerpo = (
        p_("M -84 -30 C -112 40 -70 128 0 136 C 70 128 112 40 84 -30 C 50 4 -50 4 -84 -30 Z", manta, 8)
        + p_("M -84 -30 C -40 20 30 56 70 92 M 84 -30 C 50 10 14 30 -10 40", borde=7, color=oscuro(manta, 0.3))
        + elip(0, -58, 74, 68, "#f6cdb2", 8)
        + p_("M -10 -124 q 6 -28 28 -20 q -16 4 -12 20", "#8a5a34", 5)
        + ojos
        + circ(-44, -36, 13, "#ee8d86", 0, 0.45) + circ(44, -36, 13, "#ee8d86", 0, 0.45)
        + elip(0, -26, 9, 7, "#b4525a", 5)
        + circ(62, 28, 19, "#f6cdb2", 6))
    return en(x, y, vaiven(cuerpo, 0, 6, 2.2, fase), s)


# ---------------------------------------------------------------- escarcha

def cristal(x, y, rad, ang, color="#f2fcff"):
    d = ""
    for i in range(6):
        a = ang + i * math.pi / 3
        x2, y2 = x + rad * math.cos(a), y + rad * math.sin(a)
        d += f"M {f(x)} {f(y)} L {f(x2)} {f(y2)} "
        mx, my = x + rad * 0.6 * math.cos(a), y + rad * 0.6 * math.sin(a)
        for s in (-0.6, 0.6):
            d += (f"M {f(mx)} {f(my)} l {f(rad * 0.3 * math.cos(a + s))} {f(rad * 0.3 * math.sin(a + s))} ")
    return d


def escarcha(uid, x, y, w, h, t0, t1, semilla=1, n=34, fuerza=1.0):
    """Hielo que avanza desde los bordes hacia el centro del cristal, entre t0 y t1."""
    rnd = random.Random(semilla)
    gid = f"{uid}hie"
    out = (f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="#eefaff" stop-opacity="0.95"/>'
           f'<stop offset="1" stop-color="#bfe8ff" stop-opacity="0"/></radialGradient></defs>')
    paso = max(0.05, t1 - t0)
    for i in range(n):
        lado = i % 4
        u = rnd.random()
        px = x + (u * w if lado < 2 else (0 if lado == 2 else w))
        py = y + (u * h if lado >= 2 else (0 if lado == 0 else h))
        hondo = (i // 4) / max(1, n // 4)
        px += (x + w / 2 - px) * hondo * 0.34
        py += (y + h / 2 - py) * hondo * 0.26
        t = t0 + paso * hondo * 0.9
        rad = rnd.uniform(34, 80) * fuerza
        hoja = (elip(px, py, rad * 1.5, rad * 1.3, f"url(#{gid})", 0, 0.75 * fuerza)
                + p_(cristal(px, py, rad * 0.8, rnd.random()), borde=4, color="#f4fdff", op=0.9))
        out += aparece(escala_en(px, py, hoja, [t, t + 0.6], ["0.25", "1"], t1 + 4), t, 0.45)
    return out


def capsula_criogenica(uid, x, y, w, h, dentro, t0=None, t1=None, semilla=1, fuerza=1.0, velo=0.12,
                       luz="#8fe8ff"):
    """
    Cápsula de pie: marco de metal, interior azul, lo que haya dentro, cristal
    con reflejos y, si se pide, escarcha creciendo. (x, y) es la esquina superior izquierda.
    """
    rx = w * 0.46
    forma = (f"M {f(x)} {f(y + rx)} C {f(x)} {f(y - rx * 0.25)} {f(x + w)} {f(y - rx * 0.25)} {f(x + w)} {f(y + rx)} "
             f"L {f(x + w)} {f(y + h - 70)} Q {f(x + w)} {f(y + h)} {f(x + w - 70)} {f(y + h)} "
             f"L {f(x + 70)} {f(y + h)} Q {f(x)} {f(y + h)} {f(x)} {f(y + h - 70)} Z")
    marco = (p_(forma, "none", 74, TINTA) + p_(forma, "none", 56, "#7d8894") + p_(forma, "none", 14, "#aab6c2")
             + p_(forma, "none", 6, TINTA))
    pernos = "".join(circ(px, py, 11, "#c4cdd6", 5) for px, py in
                     ((x, y + rx), (x + w, y + rx), (x, y + h - 110), (x + w, y + h - 110),
                      (x, y + h * 0.55), (x + w, y + h * 0.55)))
    pilotos = "".join(circ(x + w / 2 + dx, y + h + 4, 12, c, 5, 1,
                           ciclo_attr("opacity", [1, 0.3, 1], per, 0.2))
                      for dx, c, per in ((-46, VERDE, 1.2), (0, AMARILLO, 0.9), (46, "#ff6b5c", 1.5)))
    hielo = ""
    if t0 is not None:
        hielo = escarcha(uid, x, y, w, h, t0, t1, semilla, 36, fuerza)
    return (grad(f"{uid}int", [(0, "#1d5575"), (0.6, "#123a56"), (1, "#0a1f33")])
            + f'<clipPath id="{uid}cap"><path d="{forma}"/></clipPath>'
            + p_(forma, f"url(#{uid}int)")
            + f'<g clip-path="url(#{uid}cap)">'
            + atm.brillo(uid + "l", x + w / 2, y + h * 0.18, w * 0.75, h * 0.36, luz, 0.55)
            + dentro
            + r_(x, y - rx, w, h + rx * 2, "#9fdcff", op=velo)
            + poli([(x + w * 0.08, y - 40), (x + w * 0.2, y - 40), (x - 10, y + h * 0.44), (x - 10, y + h * 0.3)],
                   "#ffffff", 0, 0.16)
            + poli([(x + w + 10, y + h * 0.36), (x + w + 10, y + h * 0.46), (x + w * 0.56, y + h + 10),
                    (x + w * 0.44, y + h + 10)], "#ffffff", 0, 0.12)
            + hielo + "</g>" + marco + pernos + pilotos)


# ---------------------------------------------------------------- escenarios

def pared_refugio(uid, hz=1150):
    """Acero verde azulado, tuberías y la franja amarilla del refugio."""
    f_ = cielo(uid, [(0, "#16262f"), (0.6, "#2c4450"), (1, "#1c2b34")])
    for x in range(-100, 1200, 220):
        f_ += r_(x, -100, 204, hz + 100, "#35505c", 6, 10, op=0.75)
        f_ += "".join(circ(x + dx, y, 7, "#6c8691", 3) for dx in (18, 186) for y in (90, 520, 930))
    f_ += r_(-160, 130, W + 320, 40, "#5b6b73", 7) + r_(-160, 186, W + 320, 22, "#8a5a3c", 6)
    f_ += r_(-160, 860, W + 320, 34, AMARILLO, 7) + r_(-160, 904, W + 320, 12, "#2b62b8")
    m = r_(-160, hz, W + 320, H - hz + 200, "#22323a", 8)
    m += "".join(p_(f"M {x} {hz} L {512 + (x - 512) * 2.2} {H + 100}", borde=5, color="#3c525c")
                 for x in range(-60, 1100, 150))
    for y in (hz + 60, hz + 190):
        m += p_(f"M -100 {y} H 1120", borde=5, color="#3c525c")
    return f_, m


def hongo(uid, x, y, s=1.0, t=0.0, dur=4.0):
    """El hongo nuclear: (x, y) es la base. Crece mientras dura el plano."""
    cid = f"{uid}hg"
    capa = (grad(cid, [(0, "#fff3b0"), (0.45, "#ff9a3c"), (1, "#8c3b4a")]))
    nube = ""
    for cx, cy, rad in ((-120, -430, 78), (120, -430, 78), (-66, -476, 96), (68, -478, 92), (0, -510, 104),
                        (0, -440, 110)):
        nube += circ(cx, cy, rad, TINTA, 0) 
    for cx, cy, rad in ((-120, -430, 70), (120, -430, 70), (-66, -476, 88), (68, -478, 84), (0, -510, 96),
                        (0, -440, 102)):
        nube += circ(cx, cy, rad, f"url(#{cid})")
    nube += p_("M -130 -450 q 40 -40 90 -20 M 20 -550 q 50 -10 70 34 M -60 -420 q 60 36 130 4", borde=9,
               color="#ffd98a", op=0.8)
    tallo = p_("M -70 0 C -34 -90 -30 -230 -52 -370 L 52 -370 C 30 -230 34 -90 70 0 Z", f"url(#{cid})", 8)
    anillo = elip(0, -300, 118, 28, "none", 0, 1) + p_("M -118 -300 C -60 -262 60 -262 118 -300", borde=22,
                                                       color="#ffc46b", op=0.9)
    base = elip(0, 0, 190, 42, "#ffb25a", 7)
    todo = atm.brillo(uid + "h", 0, -420, 420, 380, "#ffd36b", 0.85) + base + tallo + anillo + nube
    return capa + en(x, y, escala_en(0, 0, todo, [t, dur], ["0.62 0.55", "1.08 1.08"], dur, "0.2 0.7 0.4 1"), s)


def casa(x, y, w, color, tejado, s=1.0):
    """Casita de los años 50 con tejado de ala volada."""
    h = w * 0.52
    c = (r_(-w / 2, -h, w, h, color, 7)
         + poli([(-w / 2 - 40, -h - 6), (-w * 0.12, -h - 92), (w / 2 + 30, -h - 40), (w / 2 + 30, -h - 10),
                 (-w * 0.12, -h - 56)], tejado)
         + r_(-w * 0.36, -h * 0.74, w * 0.3, h * 0.4, "#fff2b8", 6, 8)
         + p_(f"M {-w * 0.21} {-h * 0.74} v {h * 0.4} M {-w * 0.36} {-h * 0.54} h {w * 0.3}", borde=4)
         + r_(w * 0.12, -h * 0.7, w * 0.2, h * 0.7, claro(tejado, 0.2), 6, 30)
         + circ(w * 0.16, -h * 0.34, 5, TINTA))
    return en(x, y, c, s)


def coche_retro(x, y, s=1.0, color="#4fc4c0", roto=False):
    """Sedán retrofuturista de aletas y burbuja; (x, y) es el suelo bajo el centro."""
    cuerpo = (
        p_("M -190 -50 C -196 -108 -150 -112 -96 -116 C -70 -182 62 -186 96 -118 C 150 -112 196 -108 214 -164 "
           "C 222 -110 214 -60 196 -44 Z", color, 9)
        + p_("M -74 -118 C -54 -166 40 -170 72 -118 Z", "#cfefff" if not roto else "#27343a", 7)
        + p_("M -2 -160 V -118", borde=7)
        + p_("M -188 -66 C -60 -80 70 -80 210 -96", borde=10, color="#f4f1e8" if not roto else "#7b6a52")
        + circ(-182, -84, 16, "#ffe89a", 6)
        + "".join(circ(dx, -40, 42, "#22232c", 8) + circ(dx, -40, 17, "#cdd2d8", 5) for dx in (-118, 124)))
    if roto:
        cuerpo += p_("M -150 -92 l 34 22 l -10 -30 M 60 -96 l 40 30 M 120 -76 l -20 26", borde=7, color="#5a3320")
        cuerpo += circ(-60, -84, 20, "#7a4326", 0, 0.8) + circ(150, -90, 26, "#7a4326", 0, 0.8)
    return en(x, y, cuerpo, s)


def barrio(uid, hz, dur, hongo_x=640, hongo_s=1.0, t=0.0):
    f_ = cielo(uid, [(0, "#7fb8e8"), (0.42, "#f7c9b8"), (0.62, "#ffb066"), (1, "#ffd9a0")])
    f_ += hongo(uid, hongo_x, hz - 20, hongo_s, t, dur)
    f_ += p_(f"M -160 {hz} Q 180 {hz - 90} 420 {hz - 20} Q 720 {hz - 80} 1200 {hz - 10} L 1200 {hz + 80} "
             f"L -160 {hz + 80} Z", "#8fc3a0", 6)
    m = casa(120, hz + 34, 270, "#a8e0cf", "#e8707f") + casa(930, hz + 40, 250, "#f7b9c4", "#4f8fc4")
    m += r_(-160, hz + 30, W + 320, H - hz + 200, "#8ccf74", 7)
    m += poli([(350, hz + 34), (670, hz + 34), (1040, H + 60), (-20, H + 60)], "#d9cfc0", 7)
    m += p_(f"M 512 {hz + 40} V {H}", borde=12, color="#fff3da", op=0.8)
    for x0, x1 in ((-60, 330), (700, 1100)):
        m += r_(x0, hz + 74, x1 - x0, 16, "#fdf8ee", 5)
        m += "".join(poli([(x, hz + 126), (x, hz + 58), (x + 15, hz + 42), (x + 30, hz + 58), (x + 30, hz + 126)],
                          "#fdf8ee", 5) for x in range(x0, x1, 62))
    return f_, m


def yermo(uid, hz, semilla=4, cielo_alto="#3f5a32"):
    """Ciudad en ruinas bajo un cielo verde amarillento."""
    rnd = random.Random(semilla)
    f_ = cielo(uid, [(0, cielo_alto), (0.34, "#8a9a3a"), (0.55, "#e2d857"), (1, "#c9a14a")])
    f_ += atm.brillo(uid + "sol", 760, hz - 420, 330, 300, "#f4ff9a", 0.8) + circ(760, hz - 420, 74, "#f7ffc4")
    for capa, (color, hmin, hmax) in enumerate((("#8b8b4c", 120, 330), ("#565a3b", 70, 260))):
        x = -150
        while x < 1180:
            w, h = rnd.randint(80, 150), rnd.randint(hmin, hmax)
            y = hz - h + capa * 30
            pts = [(x, hz + 40), (x, y + rnd.randint(0, 50)), (x + w * 0.22, y - rnd.randint(0, 36)),
                   (x + w * 0.4, y + 40), (x + w * 0.66, y + rnd.randint(-10, 20)), (x + w * 0.8, y + 70),
                   (x + w, y + rnd.randint(20, 80)), (x + w, hz + 40)]
            f_ += poli(pts, color, 5)
            for wy in range(int(y) + 90, int(hz) - 10, 46):
                for wx in range(x + 16, x + w - 30, 34):
                    if rnd.random() < 0.45:
                        f_ += r_(wx, wy, 15, 24, "#2b2f20", op=0.85)
            x += w + rnd.randint(-10, 30)
    m = p_(f"M -160 {hz + 10} Q 260 {hz - 34} 560 {hz + 14} Q 860 {hz - 20} 1200 {hz + 4} L 1200 {H + 100} "
           f"L -160 {H + 100} Z", "#a3823f", 8)
    m += p_(f"M -100 {hz + 170} q 260 -40 520 10 t 700 -10", borde=9, color="#7c5f2c")
    for _ in range(46):
        x, y = rnd.uniform(-60, 1080), rnd.uniform(hz + 30, H - 60)
        a = rnd.uniform(8, 26)
        m += poli([(x, y), (x + a, y - a * 0.7), (x + a * 1.9, y)], rnd.choice(("#6f5a33", "#8a6a3a", "#57523c")), 4)
    for x, s in ((70, 1.0), (975, 0.8)):
        m += en(x, hz + 60, p_("M 0 0 L 6 -170 L -40 -250 M 4 -130 L 56 -196 L 50 -240 M 5 -80 L -48 -130", borde=20,
                               color="#3c2f1c"), s)
    return f_, m


def instituto(uid, hz=1000, tono="#eef6fa"):
    """Blanco, limpio y con luz suave: todo lo contrario del yermo."""
    f_ = cielo(uid, [(0, "#c3d9e6"), (0.55, tono), (1, "#d6e6ee")])
    for x in range(-120, 1200, 250):
        f_ += r_(x, 130, 230, hz - 170, "#ffffff", 0, 60, op=0.62)
        f_ += p_(f"M {x + 240} 100 V {hz}", borde=8, color="#b4cbd9")
    for x in (130, 512, 894):
        f_ += r_(x - 120, 96, 240, 30, "#ffffff", 0, 15) + atm.brillo(uid + "lz", x, 140, 230, 150, "#ffffff", 0.95)
    f_ += r_(-160, hz - 46, W + 320, 18, "#7fd4ea", op=0.8)
    m = r_(-160, hz, W + 320, H - hz + 200, "#cfdde6")
    m += p_(f"M -160 {hz} H 1200", borde=7, color="#8fa9bb")
    m += "".join(p_(f"M {x} {hz} L {512 + (x - 512) * 2.6} {H + 100}", borde=4, color="#aec3d1")
                 for x in range(-60, 1100, 170))
    m += elip(512, hz + 190, 420, 120, "#ffffff", 0, 0.5)
    return f_, m


def puerta_engranaje(uid, x, y, rad, dentro="", gira=None, dur=4.0):
    """La puerta redonda del refugio: el hueco, con `dentro`, y la rueda dentada apartándose."""
    marco = "".join(en(x + (rad + 62) * math.cos(a), y + (rad + 62) * math.sin(a), r_(-34, -26, 68, 52, "#5d6a73", 7, 8),
                       1, math.degrees(a)) for a in (i * math.pi / 8 for i in range(16)))
    hueco = (circ(x, y, rad + 56, "#76838c", 9) + marco + circ(x, y, rad + 8, TINTA)
             + f'<clipPath id="{uid}ojo"><circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}"/></clipPath>'
             + f'<g clip-path="url(#{uid}ojo)">{dentro}</g>')
    return hueco


def rueda_dentada(x, y, rad, numero="111", dientes=14):
    pts = []
    for i in range(dientes):
        for k, r in ((0, rad), (0.18, rad * 1.14), (0.5, rad * 1.14), (0.68, rad)):
            a = (i + k) * 2 * math.pi / dientes
            pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    return (poli(pts, "#8b97a0", 10) + circ(x, y, rad * 0.82, "#6f7c85", 8) + circ(x, y, rad * 0.6, "#96a2ab", 6)
            + "".join(circ(x + rad * 0.71 * math.cos(a), y + rad * 0.71 * math.sin(a), rad * 0.055, "#c9d2d8", 5)
                      for a in (i * math.pi / 4 for i in range(8)))
            + txt(x, y + rad * 0.17, numero, rad * 0.46, AMARILLO, rad * 0.07))


# ---------------------------------------------------------------- sintético

def sintetico(uid, x, y, s=1.0, fase=0.0, brazo=0.0, brillo=True):
    """Esqueleto metálico gris de ojos rojos; (x, y) son los pies y mide ~720."""
    def tubo(a, ra, b, rb, color=METAL):
        d = capsula(a, ra, b, rb)
        return p_(d, color, 8) + p_(capsula((a[0] - ra * 0.3, a[1]), ra * 0.3, (b[0] - rb * 0.3, b[1]), rb * 0.3),
                                    "#c6ccd4")

    def junta(px, py, rad):
        return circ(px, py, rad, "#5a616c", 8) + circ(px, py, rad * 0.4, "#aeb5be", 4)

    piernas = ""
    for lado in (-1, 1):
        piernas += (tubo((lado * 40, -300), 18, (lado * 54, -165), 14) + tubo((lado * 54, -165), 15, (lado * 58, -34), 11)
                    + p_(f"M {lado * 34} -34 h {lado * 70} l {lado * 6} 34 h {-lado * 86} Z", "#6a717c", 8)
                    + junta(lado * 54, -165, 24))
    columna = "".join(r_(-20, yy, 40, 24, "#6a717c", 6, 9) for yy in range(-400, -300, 30))
    costillas = ""
    for i, ancho in enumerate((94, 86, 70)):
        yy = -488 + i * 34
        costillas += p_(f"M {-ancho} {yy + 14} Q 0 {yy - 30} {ancho} {yy + 14}", borde=27) \
            + p_(f"M {-ancho} {yy + 14} Q 0 {yy - 30} {ancho} {yy + 14}", borde=14, color=METAL)
    pelvis = p_("M -70 -318 Q 0 -340 70 -318 L 44 -272 Q 0 -256 -44 -272 Z", "#6a717c", 8)
    pecho = (tubo((0, -512), 20, (0, -398), 15) + costillas + r_(-24, -470, 48, 52, "#474e59", 7, 10)
             + circ(0, -446, 11, ROJO, 0, 1, ciclo_attr("opacity", [1, 0.3, 1], 1.3, fase)))
    brazos = ""
    for lado in (-1, 1):
        sube = brazo if lado == 1 else 0
        codo = (lado * (138 + 20 * sube), -396 - 80 * sube)
        mano = (lado * (146 - 24 * sube), -270 - 270 * sube)
        brazos += (tubo((lado * 100, -498), 17, codo, 12) + tubo(codo, 13, mano, 10) + junta(*codo, 19)
                   + junta(lado * 100, -498, 28)
                   + p_(f"M {mano[0] - 14} {mano[1]} l -6 40 M {mano[0]} {mano[1] + 4} v 44 "
                        f"M {mano[0] + 14} {mano[1]} l 8 38", borde=15)
                   + p_(f"M {mano[0] - 14} {mano[1]} l -6 40 M {mano[0]} {mano[1] + 4} v 44 "
                        f"M {mano[0] + 14} {mano[1]} l 8 38", borde=7, color=METAL)
                   + junta(*mano, 17))
    ojos = ""
    for lado in (-1, 1):
        ojos += elip(lado * 34, -624, 25, 21, TINTA)
        if brillo:
            ojos += atm.brillo(f"{uid}oj{lado + 1}", lado * 34, -624, 52, 44, ROJO, 0.8)
        ojos += circ(lado * 34, -624, 11, "#ff4a55", 0, 1, ciclo_attr("r", [11, 14, 11], 1.4, fase))
    craneo = (p_("M -80 -640 C -86 -738 86 -738 80 -640 C 80 -604 62 -588 50 -576 L 40 -540 Q 0 -526 -40 -540 "
                 "L -50 -576 C -62 -588 -80 -604 -80 -640 Z", "#a7aeb8", 9)
              + p_("M -52 -692 Q -20 -718 28 -712", borde=10, color="#e4e8ee")
              + p_("M -66 -654 L -12 -640 M 66 -654 L 12 -640", borde=11, color="#5a616c")
              + ojos
              + p_("M 0 -606 l -10 20 h 20 Z", "#474e59", 4)
              + p_("M -40 -562 H 40 M -24 -574 v 26 M -8 -574 v 26 M 8 -574 v 26 M 24 -574 v 26", borde=6))
    cabeza_ = g(craneo, ciclo("rotate", ["-3 0 -560", "3 0 -560", "-3 0 -560"], 3.2, fase))
    return en(x, y, piernas + pelvis + columna + pecho + brazos + cabeza_, s)


def sombra_suelo(x, y, rx, op=0.28):
    return elip(x, y, rx, rx * 0.16, "#000000", 0, op)


def mano_suelta(x, y, s, piel, manga, espejo=1, ang=-math.pi / 2, largo=420):
    """Antebrazo y palma abierta que entran desde abajo."""
    codo = (x - math.cos(ang) * largo, y - math.sin(ang) * largo)
    brazo = (p_(capsula(codo, 66 * s / 3, (x, y), 46 * s / 3), manga, 10)
             + p_(capsula((x - math.cos(ang) * 40, y - math.sin(ang) * 40), 56 * s / 3,
                          (x - math.cos(ang) * 8, y - math.sin(ang) * 8), 54 * s / 3), AMARILLO, 8))
    mano = escribir([manos.mano("abierta", (x, y), ang, espejo, s, piel, 7, oscuro(piel, 0.2))])
    return brazo + mano


# ================================================================ planos

ARMADO = POSES["arma_baja"].con(mano_b="puno")     # el revólver es el nuestro, no el de la librería


def S001():
    """Gancho: el recuerdo del bebé se convierte en un anciano delante de su padre."""
    d = DUR["S001"]
    u = "s001"
    cambio = 2.15
    f_ = cielo(u, [(0, "#0b1430"), (0.55, "#1d3566"), (1, "#14213f")])
    f_ += atm.brillo(u + "b", 512, 520, 560, 500, "#6fa8ff", 0.4)
    # el recuerdo: una foto redondeada arriba, con el bebé primero y el anciano después
    marco = r_(232, 224, 560, 500, "#f7efdc", 10, 30)
    hueco = f'<clipPath id="{u}foto"><rect x="262" y="254" width="500" height="440" rx="18"/></clipPath>'
    antes = (r_(262, 254, 500, 440, "#f2b9a0") + atm.brillo(u + "ba", 512, 420, 320, 280, "#ffe9c4", 0.9)
             + bebe(u + "be", 512, 500, 1.55, False))
    despues = (r_(262, 254, 500, 440, "#b9d2e0") + atm.brillo(u + "vi", 512, 400, 320, 280, "#ffffff", 0.8)
               + figura(SHAUN, POSES["de_pie"].con(cabeza_baja=4), 512, 1392, 1.5, u + "sv", 0, SERENO))
    foto = (marco + hueco + f'<g clip-path="url(#{u}foto)">{antes}'
            + aparece(despues, cambio, 0.25) + "</g>"
            + r_(262, 254, 500, 440, "none", 8, 18))
    foto = en(0, 0, g(foto, transforma("rotate", [0, 0.45, cambio, cambio + 0.4, d],
                                       ["-9 512 470", "-3 512 470", "-3 512 470", "2 512 470", "1 512 470"], d)))
    foto = escala_en(512, 470, foto, [0, 0.45, cambio, cambio + 0.18, cambio + 0.55],
                     ["0.7", "1", "1", "1.1", "1"], d)
    foto = en(512, 440, en(-512, -474, foto), 0.84)
    padre = Actor(PADRE, POSES["de_pie"], Vista(giro=0), LLORA, mirada=(0, -0.8),
                  claves=[(0.35, {"pose": POSES["de_pie"].con(cabeza_baja=-8)}), (cambio, {}),
                          (cambio + 0.35, {"expresion": "sorpresa", "pose": POSES["de_pie"].con(cabeza_baja=-2),
                                           "mirada": (0, -0.6)})])
    enc = encuadrar("primer", padre.esqueleto(), 512, 0.57, 415)
    cuerpo = escala_en(512, 1100, act(u + "p", padre, enc, d), [0, 0.5, d], ["1.14", "1", "1.05"], d)
    return Plano("S001", d, Capas(f_ + atm.polvo(1, 30, "#bcd6ff"), "", ""),
                 delante=mueve(foto, [0, 0.45], ["0 -50", "0 0"], d) + cuerpo
                 + destello(cambio - 0.06, "#ffffff", 0.85, 0.5), vineta=0.65, camara=0, t_foto=d * 0.82)


def S002():
    """2077: la familia corre por el barrio con el hongo detrás."""
    d = DUR["S002"]
    u = "s002"
    f_, m = barrio(u, 800, d, 690, 0.95, 0.0)
    m += coche_retro(880, 990, 0.82)
    s = 0.6
    nora = figura(NORA, CORRER_BEBE, 0, 0, s, u + "n", 52, "miedo")
    enc_n = rig.Esqueleto(NORA, CORRER_BEBE, Vista(giro=52))
    mx = (enc_n.marca("mano_a")[0] + enc_n.marca("mano_b")[0]) / 2 * s
    my = (enc_n.marca("mano_a")[1] + enc_n.marca("mano_b")[1]) / 2 * s
    nora += bebe(u + "b", mx + 6, my - 16, 0.52, True)
    padre = figura(PADRE_CIVIL, CORRER, 0, 0, 0.66, u + "p", 52, "miedo")

    def trota(svg, x0, x1, y, fase):
        return (f'<g>{transforma("translate", [0, d], [f"{x0} {y}", f"{x1} {y}"], d, "0.25 0.3 0.6 1")}'
                + vaiven(svg, 0, 26, 0.38, fase) + "</g>")

    delante = (sombra_suelo(330, 1150, 120) + sombra_suelo(640, 1185, 130)
               + trota(nora, 190, 420, 1145, 0.0) + trota(padre, 520, 740, 1182, 0.19))
    atmos = atm.polvo(3, 26, "#fff0c0", 500, 1200) + destello(0.12, "#fff6d0", 0.75, 0.55)
    return Plano("S002", d, Capas(f_, m, ""), delante=delante, atmosfera=atmos,
                 rotulos=[rotulo("2077", 320, 118, t=0.2, x=300)], vineta=0.45, t_foto=d * 0.55)


def S003():
    """Desde dentro del refugio: la puerta redonda, las bombas fuera y la familia entrando."""
    d = DUR["S003"]
    u = "s003"
    f_, m = pared_refugio(u, 1150)
    fuera_f, fuera_m = barrio(u + "x", 820, d, 512, 0.95, 0.0)
    fuera = fuera_f + fuera_m + destello(0.45, "#ffffff", 0.95, 0.6) + destello(1.9, "#ffe9a0", 0.7, 0.6)
    cx, cy, rad = 512, 700, 372
    puerta = puerta_engranaje(u, cx, cy, rad, fuera)
    # la familia a contraluz cruza el umbral
    s = 0.56
    familia = (figura(PADRE_CIVIL, CORRER, 420, 1100, s, u + "p", 18, "miedo")
               + figura(NORA, CORRER_BEBE, 640, 1096, s * 0.95, u + "n", -16, "miedo")
               + bebe(u + "b", 632, 904, 0.36))
    familia = escala_en(512, 1100, familia, [0, 1.6, d], ["0.66", "0.96", "1.06"], d, "0.3 0.4 0.4 1")
    familia = vaiven(familia, 0, 18, 0.42)
    rueda = rueda_dentada(0, 0, 215)
    rueda = (f'<g>{transforma("translate", [0, 1.0, d], ["1330 760", "1100 760", "900 760"], d, "0.4 0 0.6 1")}<g>'
             f'{transforma("rotate", [0, 1.0, d], ["60", "20", "-60"], d, "0.4 0 0.6 1")}{rueda}</g></g>')
    sacude = transforma("translate", [0.45, 0.55, 0.66, 0.78, 0.9, 1.05],
                        ["0 0", "-16 8", "14 -9", "-10 6", "6 -3", "0 0"], d)
    return Plano("S003", d, Capas(f_, m, ""), detras=puerta, delante=familia + rueda, mover=sacude,
                 atmosfera=atm.polvo(5, 34, "#ffe9b8", 300, 1250),
                 rotulos=[rotulo("REFUGIO 111", 305, 70, t=0.9)], vineta=0.6, camara=1, t_foto=d * 0.52)


def S004():
    """Primer plano del padre dentro de su cápsula mientras se escarcha."""
    d = DUR["S004"]
    u = "s004"
    f_, m = pared_refugio(u, 1240)
    padre = Actor(PADRE, POSES["de_pie"], Vista(giro=-6), "miedo",
                  claves=[(0.4, {}), (1.3, {"mirada": (0.8, 0.1), "pose": POSES["de_pie"].con(cabeza_giro=14)}),
                          (2.3, {"mirada": (0, 0), "expresion": "tristeza", "pose": POSES["de_pie"]})])
    enc = encuadrar("primer", padre.esqueleto(), 512, 0.86, 110)
    cap = capsula_criogenica(u, 196, 250, 632, 1100, act(u + "p", padre, enc, d), 0.5, d - 0.5, 4, 0.82, 0.14)
    cap = mueve(cap, [0, 0.45], ["0 60", "0 0"], d)
    return Plano("S004", d, Capas(f_, m, ""), delante=cap + atm.humo(u + "h", 250, 1300, HIELO, 5, 320, 2.6, 1.4)
                 + atm.humo(u + "i", 780, 1300, HIELO, 5, 320, 2.9, 1.4), vineta=0.65,
                 foco=(512, 640), t_foto=d * 0.62)


def S005():
    """Nora y el bebé en la cápsula de enfrente: se presenta a los dos."""
    d = DUR["S005"]
    u = "s005"
    f_, m = pared_refugio(u, 1200)
    nora = Actor(NORA_REF, ACUNAR, Vista(giro=10), SERENO, mirada=(0, 0.7),
                 claves=[(0.35, {}), (1.4, {"pose": ACUNAR.con(cabeza_baja=2, cabeza_ladeo=-6), "mirada": (-0.3, 0)})])
    esq = nora.esqueleto()
    enc = encuadrar("medio", esq, 512, 0.94, 40)
    ma, mb = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    hijo = bebe(u + "b", (ma[0] + mb[0]) / 2, (ma[1] + mb[1]) / 2 - 46, 1.04, False)
    dentro = act(u + "n", nora, enc, d) + hijo
    cap = capsula_criogenica(u, 150, 240, 724, 1110, dentro, 1.0, d + 0.2, 11, 0.55, 0.08, "#ffd9e4")
    cap = escala_en(512, 700, cap, [0, 0.5, d], ["0.92", "1", "1.04"], d)
    vecina = capsula_criogenica(u + "v", -330, 330, 380, 960, "", 0.0, 0.2, 2, 0.7)
    vecina2 = capsula_criogenica(u + "w", 974, 330, 380, 960, "", 0.0, 0.2, 3, 0.7)
    return Plano("S005", d, Capas(f_, m + vecina + vecina2, ""), delante=cap,
                 atmosfera=atm.niebla(u, 6, 1330, HIELO, 0.55),
                 rotulos=[rotulo("NORA Y SHAUN", 305, 62, t=0.3, color="#ffffff", caja="#e0607a")],
                 vineta=0.55, t_foto=d * 0.62)


def S006():
    """Primerísimo: los ojos se abren detrás del cristal helado."""
    d = DUR["S006"]
    u = "s006"
    f_ = cielo(u, [(0, "#0a2238"), (0.6, "#15486a"), (1, "#0a2033")])
    padre = Actor(PADRE, POSES["de_pie"], Vista(giro=4), CERRADOS, parpadeos=(), respira=False,
                  claves=[(0.45, {}), (0.95, {"expresion": ENTREABRE, "mirada": (-0.2, 0)}), (1.35, {}),
                          (1.75, {"expresion": "sorpresa", "mirada": (0.7, 0.1)})])
    enc = encuadrar("primerisimo", padre.esqueleto(), 512, 1.0, 190)
    cara_ = act(u + "p", padre, enc, d)
    hielo = escarcha(u, -20, 160, 1064, 1240, 0.0, 0.3, 8, 34, 0.9)
    limpia = (f'<mask id="{u}mk" maskUnits="userSpaceOnUse" x="-100" y="0" width="1224" height="1536">'
              f'<rect x="-100" y="0" width="1224" height="1536" fill="#ffffff"/>'
              f'<defs><radialGradient id="{u}h"><stop offset="0.6" stop-color="#000000"/>'
              f'<stop offset="1" stop-color="#000000" stop-opacity="0"/></radialGradient></defs>'
              f'<ellipse cx="512" cy="660" rx="420" ry="360" fill="url(#{u}h)"/></mask>')
    vidrio = limpia + f'<g mask="url(#{u}mk)">{hielo}</g>' + r_(-20, 0, 1064, H, "#8fd4ff", op=0.14)
    vaho = atm.brillo(u + "va", 512, 1030, 260, 130, "#eefaff", 0.55)
    vaho = g(vaho, ciclo_attr("opacity", [0.2, 1, 0.2], 1.6))
    return Plano("S006", d, Capas(f_, "", ""), delante=escala_en(512, 640, cara_, [0, d], ["1.04", "1.12"], d)
                 + vidrio + vaho, atmosfera=atm.polvo(9, 30, HIELO, 200, 1300),
                 rotulos=[rotulo("2227", 305, 96, t=0.5, caja="#3fa9d6")], vineta=0.75, camara=0,
                 t_foto=d * 0.82)


def S007():
    """Por el cristal: un extraño se lleva al bebé y el padre golpea desde dentro."""
    d = DUR["S007"]
    u = "s007"
    f_, m = pared_refugio(u, 1150)
    vacia = capsula_criogenica(u + "n", 40, 300, 430, 900,
                               figura(NORA_REF, POSES["de_pie"].con(cabeza_baja=22, cabeza_ladeo=-10), 255, 1330, 1.0,
                                      u + "nora", 6, CERRADOS, respira=False), 0.0, 0.3, 5, 0.75, 0.3)
    ladron = figura(ENCAPUCHADO, ACUNAR.con(cabeza_giro=10), 0, 0, 0.92, u + "l", 34, "neutral")
    esq = rig.Esqueleto(ENCAPUCHADO, ACUNAR, Vista(giro=34))
    hijo = bebe(u + "b", (esq.marca("mano_a")[0] + esq.marca("mano_b")[0]) / 2 * 0.92 + 10,
                (esq.marca("mano_a")[1] + esq.marca("mano_b")[1]) / 2 * 0.92 - 34, 0.66, False)
    malo = figura(KELLOGG, POSES["brazos_cruzados"], 0, 0, 0.8, u + "k", -28, "desprecio")
    huye = (f'<g>{transforma("translate", [0, 0.7, d], ["500 1235", "590 1232", "880 1235"], d, SUAVE)}'
            + vaiven(ladron + hijo, 0, 14, 0.5) + "</g>")
    fondo_gente = mueve(malo, [0, 1.0, d], ["860 1170", "760 1170", "800 1170"], d, SUAVE) + huye
    # el cristal de su propia cápsula, con las dos manos golpeando
    def golpe(x, y, espejo, t0):
        ts, vs = [0.0], ["0 90"]
        for k in range(4):
            t = t0 + k * 0.62
            ts += [t, t + 0.14, t + 0.38]
            vs += ["0 60", "0 -10", "0 40"]
        mano = mueve(mano_suelta(x, y, 3.4, PADRE.piel, AZUL_MONO, espejo, -math.pi / 2 + 0.16 * espejo, 620),
                     ts, vs, d, SUAVE)
        ondas = ""
        for k in range(4):
            t = t0 + k * 0.62 + 0.14
            if t + 0.3 < d:
                ondas += (f'<circle cx="{x}" cy="{y - 110}" r="40" fill="none" stroke="#ffffff" stroke-width="12" '
                          f'opacity="0"><animate attributeName="r" begin="{f(t)}s" dur="0.4s" values="60;210"/>'
                          f'<animate attributeName="opacity" begin="{f(t)}s" dur="0.4s" values="0.95;0"/></circle>')
        return mano + ondas

    marco = (f'<path d="M -200 -200 H 1224 V 1736 H -200 Z M 90 500 C 90 140 934 140 934 500 V 1330 '
             f'Q 934 1420 840 1420 H 184 Q 90 1420 90 1330 Z" fill="#33424e" fill-rule="evenodd" '
             f'stroke="{TINTA}" stroke-width="16"/>'
             + "".join(circ(x, y, 15, "#aab6c2", 6) for x in (52, 972) for y in (420, 800, 1180)))
    vidrio = (r_(90, 200, 844, 1230, "#8fd4ff", op=0.1) + escarcha(u + "v", 100, 250, 824, 1150, 0.0, 0.3, 17, 24, 0.7)
              + poli([(170, 260), (280, 240), (110, 620), (110, 470)], "#ffffff", 0, 0.14))
    tiembla = transforma("translate", [0.45, 0.55, 0.65, 0.75, 1.05, 1.17, 1.27, 1.37],
                         ["0 0", "-10 4", "8 -4", "0 0", "0 0", "10 3", "-8 -3", "0 0"], d)
    return Plano("S007", d, Capas(f_, m + vacia, ""), delante=fondo_gente + vidrio + golpe(215, 1180, 1, 0.3)
                 + golpe(815, 1215, -1, 0.6) + marco, mover=tiembla, vineta=0.75, camara=0, t_foto=1.06)


def S008():
    """Picado: el hielo vuelve a cubrirlo y se duerme."""
    d = DUR["S008"]
    u = "s008"
    f_, m = pared_refugio(u, 560)
    m += "".join(en(x, 640, capsula_criogenica(f"{u}f{i}", -70, -250, 140, 330, "", 0.0, 0.2, i, 0.4), 1)
                 for i, x in enumerate((60, 280, 744, 964)))
    padre = Actor(PADRE, POSES["de_pie"], Vista(giro=0, picado=20), "sorpresa", parpadeos=(), respira=False,
                  claves=[(0.25, {}), (1.15, {"expresion": ENTREABRE, "pose": POSES["de_pie"].con(cabeza_baja=8)}),
                          (1.9, {"expresion": CERRADOS,
                                 "pose": POSES["de_pie"].con(cabeza_baja=24, cabeza_ladeo=13)})])
    s = 1.12
    enc = Encuadre(512, 1350, s)
    cap = capsula_criogenica(u, 262, 340, 500, 990, act(u + "p", padre, enc, d), 0.3, d - 0.7, 21, 0.72, 0.1)
    cap = escala_en(512, 800, cap, [0, d], ["1.12", "0.9"], d, "0.3 0.2 0.5 1")
    oscurece = aparece(r_(-20, -20, W + 40, H + 40, "#020812"), 1.9, 1.0, 0.34)
    zetas = "".join(aparece(vaiven(txt(x, y, "z", tam, HIELO, 10), 10, 26, 1.8, i * 0.4), 1.6 + i * 0.3, 0.3)
                    for i, (x, y, tam) in enumerate(((760, 470, 70), (820, 390, 95), (872, 300, 120))))
    return Plano("S008", d, Capas(f_, m, ""), delante=cap + oscurece + zetas,
                 atmosfera=atm.niebla(u, 9, 1300, HIELO, 0.55), vineta=0.75, camara=0, t_foto=d * 0.82)


def S009():
    """Gran general de espaldas: la puerta se abre a un mundo arrasado."""
    d = DUR["S009"]
    u = "s009"
    f_, m = yermo(u, 830, 4)
    m += coche_retro(245, 955, 0.62, "#8a6b52", roto=True)
    m += en(810, 930, p_("M -10 0 L 12 -240", borde=18, color="#4a3a24")
            + poli([(-70, -250), (100, -262), (92, -180), (-62, -172)], "#b59a5c")
            + txt(14, -198, "BOSTON", 34, "#4a3a24"), 0.95)
    suelo = 1190
    padre = figura(PADRE, POSES["de_pie"].con(cabeza_giro=0), 0, 0, 0.64, u + "p", 180)
    padre = (f'<g>{transforma("translate", [0, 1.4, d], [f"512 {suelo + 90}", f"512 {suelo}", f"512 {suelo}"], d, LLEGA)}'
             f'{vaiven(padre, 0, 5, 1.6)}</g>')
    # el canto de la puerta redonda, que se abre hacia los lados como un iris
    def borde_puerta():
        return (f'<path d="M -700 -500 H 1724 V 2100 H -700 Z M 512 150 C 830 150 1010 420 1010 760 '
                f'C 1010 1100 830 1380 512 1380 C 194 1380 14 1100 14 760 C 14 420 194 150 512 150 Z" '
                f'fill="#1b2a32" fill-rule="evenodd" stroke="#8b97a0" stroke-width="30"/>')

    iris = escala_en(512, 760, borde_puerta(), [0, 1.3, d], ["0.55", "1.12", "1.5"], d, "0.4 0 0.3 1")
    atmos = (atm.polvo(12, 46, "#f4ff9a", 300, 1350) + atm.niebla(u, 4, 900, "#d9e36a", 0.35)
             + destello(0.05, "#f7ffc4", 0.9, 0.9))
    return Plano("S009", d, Capas(f_, m, ""), delante=sombra_suelo(512, suelo + 4, 90) + padre + iris,
                 atmosfera=atmos, rotulos=[rotulo("EL YERMO", 305, 92, t=1.1, caja="#7d9b2e")], vineta=0.55,
                 foco=(512, 800), t_foto=d * 0.75)


def revolver(x, y, s, ang):
    c = (p_("M -16 -6 L 6 -20 L 40 -22 L 40 -30 L 132 -30 L 132 -8 L 72 -6 L 62 10 L 34 14 L 20 52 L -10 46 L 4 8 Z",
            "#8f969f", 7)
         + r_(36, -22, 40, 26, "#5e656f", 6, 8) + p_("M 80 -24 H 126", borde=5, color="#dfe4ea")
         + p_("M -6 44 L 10 8 L 30 14 L 20 52 Z", "#6b4226", 6) + p_("M 36 14 q 2 20 22 14", borde=6))
    return en(x, y, c, s, ang)


def S010():
    """Contrapicado: Kellogg, con la gabardina y el revólver."""
    d = DUR["S010"]
    u = "s010"
    f_, m = yermo(u, 1120, 9, "#232c22")
    baja = Pose(brazo_a=((14, 0), (10, 8)), brazo_b=((26, 16), (16, 30)), mano_a="puno", mano_b="puno",
                pierna_a=((12, 0), (10, 0)), pierna_b=((12, 0), (10, 0)), cabeza_baja=10)
    alza = baja.con(brazo_b=((48, 14), (30, 150)), cabeza_baja=14)
    vista = Vista(giro=-10, picado=-15)
    k = Actor(KELLOGG, baja, vista, "desprecio", mirada=(0, 0.3),
              claves=[(0.5, {}), (1.3, {"pose": alza, "expresion": "determinacion"})])
    enc = encuadrar("contrapicado", k.esqueleto(), 470, 0.88, 110)
    cuerpo = act(u + "k", k, enc, d)
    mano = enc.punto(k.esqueleto().marca("mano_b"))
    arma = aparece(revolver(mano[0] - 36, mano[1] - 6, 1.35, -82), 1.22, 0.12)
    entra = escala_en(512, 1200, cuerpo + arma, [0, 0.45, d], ["1.16", "1", "1.06"], d)
    entra = mueve(entra, [0, 0.45], ["-90 0", "0 0"], d)
    sombra = poli([(-200, -100), (330, -100), (110, H), (-200, H)], "#0c1210", 0, 0.34)
    return Plano("S010", d, Capas(f_, m + sombra, ""), delante=entra,
                 atmosfera=atm.humo(u + "h", 850, 1260, "#d9d9b0", 6, 700, 3.4, 1.6)
                 + atm.polvo(14, 30, "#e9f27a"),
                 rotulos=[rotulo("KELLOGG", 305, 100, t=0.55, caja="#d8424c")], vineta=0.7, t_foto=d * 0.75)


def S011():
    """El encargo: el Instituto paga a Kellogg."""
    d = DUR["S011"]
    u = "s011"
    f_, m = instituto(u, 1060)
    emblema = (circ(512, 330, 96, "#e2f1f8", 8) + circ(512, 330, 62, "none", 8)
               + p_("M 512 250 V 410 M 450 300 L 574 360 M 574 300 L 450 360", borde=9, color="#2f8fb0"))
    da = Pose(brazo_a=((8, 6), (6, 10)), brazo_b=((16, 30), (10, 82)), mano_b="sujeta")
    toma = Pose(brazo_b=((14, 34), (6, 80)), mano_b="abierta")
    s = 1.22
    sci = Actor(CIENTIFICO, da, Vista(giro=-52), "neutral", claves=[(0.4, {}), (1.0, {})])
    kel = Actor(KELLOGG, POSES["de_pie"], Vista(giro=50), "desprecio", mirada=(0.3, 0),
                claves=[(0.3, {}), (1.0, {"pose": toma}),
                        (2.0, {"expresion": "feliz"})])
    e_sci, e_kel = Encuadre(748, 1450, s), Encuadre(286, 1485, s * 1.03)
    cuerpos = act(u + "k", kel, e_kel, d) + act(u + "c", sci, e_sci, d)
    mano_s = e_sci.punto(sci.esqueleto().marca("mano_b"))
    bolsa = (p_("M -44 -30 C -96 20 -74 82 0 82 C 74 82 96 20 44 -30 Z", "#9a6b36", 8)
             + p_("M -40 -30 L -54 -66 L -14 -50 L 0 -72 L 18 -50 L 54 -66 L 40 -30 Z", "#b8854a", 7)
             + p_("M -42 -28 Q 0 -14 42 -28", borde=13, color="#5c3d1c")
             + circ(0, 26, 27, "#ffd23f", 6) + txt(0, 41, "$", 42, "#8a6410"))
    xk = e_kel.punto(kel.esqueleto().marca("mano_b"))
    viaja = (f'<g>{transforma("translate", [0, 0.6, 1.5, d], [f"{mano_s[0]} {mano_s[1]}", f"{mano_s[0]} {mano_s[1]}", f"{f(xk[0] + 20)} {f(xk[1] - 40)}", f"{f(xk[0] + 20)} {f(xk[1] - 40)}"], d, SUAVE)}'
             f'{bolsa}</g>')
    delante = mueve(cuerpos + viaja, [0, 0.45], ["0 50", "0 0"], d)
    return Plano("S011", d, Capas(f_, m + emblema, ""), delante=delante, vineta=0.3, t_foto=d * 0.62)


def S012():
    """Corte del terreno: el yermo arriba y, debajo, la instalación secreta."""
    d = DUR["S012"]
    u = "s012"
    f_, m = yermo(u, 520, 15)
    tierra = (p_("M -160 545 Q 300 515 600 548 Q 900 525 1200 540 V 1700 H -160 Z", "#5b3f2a", 9)
              + p_("M -160 640 q 300 -30 600 14 t 800 -12", borde=30, color="#6d4d33")
              + p_("M -160 1330 q 300 30 600 -14 t 800 12", borde=40, color="#46301f"))
    rnd = random.Random(12)
    tierra += "".join(elip(rnd.uniform(0, 1020), rnd.uniform(590, 1400), rnd.uniform(9, 26), rnd.uniform(6, 16),
                           "#7c5c40", 4) for _ in range(34))
    forma = "M 122 1180 V 900 C 122 610 902 610 902 900 V 1180 Q 902 1220 860 1220 H 164 Q 122 1220 122 1180 Z"
    sala = (p_(forma, "#eaf5fa") + f'<clipPath id="{u}dom"><path d="{forma}"/></clipPath>'
            + f'<g clip-path="url(#{u}dom)">'
            + atm.brillo(u + "l", 512, 740, 420, 260, "#ffffff", 1.0)
            + "".join(r_(x, 700, 14, 540, "#c2dbe8") for x in range(190, 900, 116))
            + r_(100, 990, 830, 26, "#7fd4ea") + r_(100, 1140, 830, 100, "#c9dbe5")
            + en(300, 1150, sintetico(u + "s1", 0, 0, 0.32, 0.0, brillo=True))
            + en(512, 1150, sintetico(u + "s2", 0, 0, 0.32, 0.5, brillo=True))
            + figura(CIENTIFICO, POSES["caminar"], 0, 0, 0.3, u + "c1", 80).join(("<g>" + transforma(
                "translate", [0, d], ["640 1152", "760 1152"], d, SUAVE), "</g>"))
            + r_(196, 880, 100, 72, "#173a4c", 6, 8) + p_("M 208 918 h 20 l 12 -24 l 16 44 l 12 -20 h 16", borde=5,
                                                          color=VERDE)
            + "</g>" + p_(forma, "none", 30) + p_(forma, "none", 14, "#9fb6c6"))
    ascensor = (r_(482, 500, 60, 190, "#8fa3b1", 8) + r_(466, 478, 92, 40, "#5b6b73", 8, 8)
                + f'<g>{transforma("translate", [0, 0.2, 1.8], ["0 0", "0 0", "0 126"], d, SUAVE)}'
                + r_(488, 514, 48, 46, "#7fd4ea", 6, 8) + "</g>")
    enterrado = tierra + ascensor + sala
    revela = escala_en(512, 900, enterrado, [0, 0.5, d], ["0.96", "1", "1.05"], d)
    return Plano("S012", d, Capas(f_, m, ""), delante=revela, atmosfera=atm.polvo(7, 18, "#f4ff9a", 150, 520),
                 rotulos=[rotulo("EL INSTITUTO", 305, 80, t=0.5, caja="#3fa9d6")], vineta=0.45, camara=0,
                 t_foto=d * 0.65)


def S013():
    """La cadena de montaje: el esqueleto de metal recibe piel y cara de persona."""
    d = DUR["S013"]
    u = "s013"
    f_, m = instituto(u, 1100)
    s = 1.02
    robot = sintetico(u + "r", 512, 1190, s, 0.0)
    humano = figura(CIENTIFICO.con(nombre="replica", accesorios=(), superior="camiseta", color="#cfd8de",
                                   pantalon="#aab6c2", zapatos="#8d99a6", pelo=("corto", "#4b2f1c"),
                                   piel="#e6b48f", corpulencia=1.0),
                    POSES["de_pie"], 512, 1190, 1.0, u + "h", 0, "neutral", respira=False)
    sube = [0.7, 2.6]
    # de arriba abajo, el escáner deja la persona donde había metal
    clip_h = (f'<clipPath id="{u}hum"><rect x="0" y="0" width="1024" height="0">'
              f'{anima("height", [0] + sube, [200, 200, 1200], d)}</rect></clipPath>')
    clip_r = (f'<clipPath id="{u}rob"><rect x="0" y="200" width="1024" height="1200">'
              f'{anima("y", [0] + sube, [200, 200, 1200], d)}</rect></clipPath>')
    cuerpo = (clip_h + clip_r + f'<g clip-path="url(#{u}rob)">{robot}</g>'
              + f'<g clip-path="url(#{u}hum)">{humano}</g>')
    escaner = (f'<g>{transforma("translate", [0] + sube + [d], ["0 200", "0 200", "0 1200", "0 1200"], d, SUAVE)}'
               + atm.brillo(u + "sc", 512, 0, 340, 60, "#59e6ff", 0.9) + r_(212, -9, 600, 18, "#a8f4ff", 6, 9) + "</g>")
    arco = (r_(186, 232, 34, 980, "#c4d4de", 8, 16) + r_(804, 232, 34, 980, "#c4d4de", 8, 16)
            + r_(170, 1170, 684, 60, "#9fb6c6", 8, 20))
    brazos = ""
    for lado, x in ((-1, 80), (1, 944)):
        brazo_r = (p_(f"M {x} 300 L {512 + lado * 300} 430 L {512 + lado * 170} 520", borde=50)
                   + p_(f"M {x} 300 L {512 + lado * 300} 430 L {512 + lado * 170} 520", borde=30, color="#e3edf3")
                   + circ(512 + lado * 300, 430, 30, "#7fd4ea", 8)
                   + p_(f"M {512 + lado * 170} 520 l {-lado * 34} -6 M {512 + lado * 170} 520 l {-lado * 26} 28", borde=13)
                   + circ(512 + lado * 118, 532, 14, "#bff4ff", 0, 1, ciclo_attr("opacity", [1, 0.1, 1], 0.3)))
        brazos += vaiven(brazo_r, lado * 8, 26, 1.3, 0.3 if lado > 0 else 0)
    otros = "".join(en(x, 1100, sintetico(f"{u}o{i}", 0, 0, 0.42, i * 0.4, brillo=False), 1)
                    for i, x in enumerate((100, 924)))
    return Plano("S013", d, Capas(f_, m + otros, ""), delante=arco + cuerpo + escaner + brazos, vineta=0.3,
                 foco=(512, 650), t_foto=1.75)


def S014():
    """El padre se materializa dentro del Instituto."""
    d = DUR["S014"]
    u = "s014"
    f_, m = instituto(u, 1080)
    aros = ""
    for i in range(5):
        aros += (f'<ellipse cx="512" cy="1170" rx="230" ry="46" fill="none" stroke="#2fc6ff" stroke-width="14" opacity="0">'
                 f'<animate attributeName="cy" begin="{f(i * 0.22)}s" dur="1.1s" repeatCount="3" values="1170;330"/>'
                 f'<animate attributeName="opacity" begin="{f(i * 0.22)}s" dur="1.1s" repeatCount="3" values="0;1;0"/></ellipse>')
    haz = (grad(f"{u}haz", [(0, "#2fc6ff"), (1, "#bff4ff")])
           + r_(292, -100, 440, 1270, f"url(#{u}haz)", op=0.55))
    haz = g(haz, ciclo_attr("opacity", [1, 0.55, 1], 0.4))
    plataforma = elip(512, 1180, 290, 66, "#6d8799", 9) + elip(512, 1164, 244, 50, "#bff4ff", 7)
    quieto = POSES["de_pie"]
    decidido = POSES["decidido"].con(cabeza_baja=0, pierna_b=((6, 24), (4, 4)), pierna_a=((5, -16), (3, -30)))
    padre = Actor(PADRE, quieto, Vista(giro=20), CERRADOS,
                  claves=[(1.0, {}), (1.7, {"expresion": "determinacion", "pose": decidido, "mirada": (0.5, 0)})])
    enc = Encuadre(512, 1170, 0.95)
    cuerpo = act(u + "p", padre, enc, d)
    cuerpo = aparece(escala_en(512, 1170, cuerpo, [0, 0.5, 1.0], ["0.15 1.3", "0.6 1.1", "1 1"], d), 0.2, 0.7)
    return Plano("S014", d, Capas(f_, m + plataforma, ""),
                 delante=se_va(haz, 1.25, 0.6) + cuerpo + aros + destello(1.0, "#dff8ff", 0.9, 0.5), vineta=0.35,
                 t_foto=d * 0.68)


def pantalla_registro(uid, d):
    """El archivo del Instituto: la foto del bebé y la fecha del rapto."""
    c = (r_(330, 250, 610, 640, "#0d2c3c", 14, 36) + r_(352, 272, 566, 596, "#123f53", 0, 22)
         + txt(636, 344, "ARCHIVO: SHAUN", 40, "#9fe8ff")
         + p_("M 382 370 H 890", borde=5, color="#4fc4e0")
         + r_(466, 398, 340, 240, "#d9b9a0", 7, 14))
    c += f'<clipPath id="{uid}fb"><rect x="466" y="398" width="340" height="240" rx="14"/></clipPath>'
    c += f'<g clip-path="url(#{uid}fb)">{bebe(uid + "b", 636, 540, 0.96, True)}</g>'
    c += txt(636, 704, "EXTRAÍDO EN", 40, "#cdeefa")
    fecha = txt(636, 818, "2227", 118, AMARILLO, 10)
    c += aparece(escala_en(636, 776, fecha, [0.8, 1.15], ["1.9", "1"], d), 0.8, 0.15)
    return c


def S015():
    """Por encima de su hombro: lee en la pantalla cuándo se llevaron a Shaun."""
    d = DUR["S015"]
    u = "s015"
    f_, m = instituto(u, 1060)
    pantalla = pantalla_registro(u, d)
    pantalla = escala_en(636, 560, pantalla, [0, 0.45, d], ["0.9", "1", "1.07"], d)
    padre = Actor(PADRE, POSES["de_pie"].con(cabeza_giro=4), Vista(giro=152), "neutral", parpadeos=(),
                  claves=[(0.7, {}), (1.6, {"pose": POSES["de_pie"].con(cabeza_giro=18, cabeza_baja=-4)})])
    enc = encuadrar("sobre_hombro", padre.esqueleto(), 222, 1.08, 60)
    hombro = mueve(act(u + "p", padre, enc, d), [0, 0.45, d], ["-70 50", "0 0", "26 -12"], d)
    return Plano("S015", d, Capas(f_, m, ""), delante=pantalla + hombro,
                 atmosfera=atm.brillo(u + "az", 636, 560, 480, 420, "#59c8ff", 0.16), vineta=0.55, camara=0,
                 t_foto=d * 0.68)


def S016():
    """El calendario vuela: de 2227 a 2287."""
    d = DUR["S016"]
    u = "s016"
    corte = 1.55
    f_ = cielo(u, [(0, "#142247"), (0.55, "#2f4f82"), (1, "#16213f")])
    rayos = "".join(en(512, 700, poli([(0, 0), (-60, -950), (60, -950)], "#ffffff", 0, 0.06), 1, a)
                    for a in range(0, 360, 36))
    f_ += f'<g>{ciclo("rotate", ["0 512 700", "36 512 700"], 2.0, 0, "0 0 1 1")}{rayos}</g>'

    def hoja_cal(anio, color="#d8424c"):
        return (r_(-270, -290, 540, 580, "#fbf6e8", 11, 30)
                + p_("M -270 -156 V -260 Q -270 -290 -240 -290 H 240 Q 270 -290 270 -260 V -156 Z", color, 9)
                + "".join(r_(x - 16, -332, 32, 84, "#c4cdd6", 8, 16) for x in (-150, 150))
                + txt(0, -194, "AÑO", 58, "#ffffff")
                + txt(0, 88, str(anio), 204, TINTA)
                + "".join(r_(-204 + i * 72, 150 + j * 52, 44, 32, "#d9d0bb", 0, 6) for i in range(6) for j in range(2)))

    anios = [2227, 2236, 2245, 2254, 2263, 2272, 2280, 2287]
    pila = en(512, 850, hoja_cal(2287))
    hojas = ""
    for i in range(len(anios) - 2, -1, -1):
        t = 0.25 + i * (corte - 0.25) / 6.0
        lado = 1 if i % 2 else -1
        hojas += (f'<g>{transforma("translate", [0, t, t + 0.55], ["512 850", "512 850", f"{512 + lado * 1150} {300 + 60 * i}"], d, ARRANCA)}<g>'
                  f'{transforma("rotate", [0, t, t + 0.55], ["0", "0", str(lado * 62)], d, ARRANCA)}'
                  f'{hoja_cal(anios[i])}</g></g>')
    taco = pila + hojas
    taco = escala_en(512, 850, taco, [0, 0.35, corte + 0.35, corte + 0.6, corte + 0.85],
                     ["0.86", "1", "1", "1.08", "1"], d)
    sello = aparece(escala_en(512, 380, rotulo("60 AÑOS", 380, 132, t=0.0, caja="#d8424c"), [corte + 0.4, corte + 0.75],
                              ["2.2", "1"], d), corte + 0.4, 0.15)
    return Plano("S016", d, Capas(f_, "", ""), delante=taco,
                 atmosfera=destello(corte + 0.45, "#ffffff", 0.6, 0.4), rotulos=[sello], vineta=0.6, camara=0,
                 t_foto=d * 0.85)


def S017():
    """Primer plano: Shaun, anciano."""
    d = DUR["S017"]
    u = "s017"
    f_, m = instituto(u, 1240, "#f6fbfd")
    viejo = Actor(SHAUN, POSES["de_pie"].con(cabeza_baja=16), Vista(giro=-14), CERRADOS,
                  claves=[(0.25, {}), (1.1, {"pose": POSES["de_pie"].con(cabeza_baja=2, cabeza_ladeo=5),
                                              "expresion": SERENO, "mirada": (0.1, 0)})])
    enc = encuadrar("primer", viejo.esqueleto(), 512, 0.88, 200)
    cuerpo = escala_en(512, 760, act(u + "s", viejo, enc, d), [0, d], ["0.97", "1.08"], d)
    return Plano("S017", d, Capas(f_ + atm.brillo(u + "h", 512, 640, 560, 520, "#ffffff", 0.9), m, ""),
                 delante=cuerpo, atmosfera=atm.polvo(17, 22, "#bfe0f0"),
                 rotulos=[rotulo("SHAUN, 60 AÑOS", 305, 66, t=0.35, caja="#3fa9d6")], vineta=0.3,
                 t_foto=d * 0.75)


def laboratorios(uid, x, y, w, h):
    """Lo que se ve por la ventana del despacho: pisos de laboratorios."""
    c = (grad(f"{uid}vt", [(0, "#9fd8ea"), (1, "#e6f6fb")]) + r_(x, y, w, h, f"url(#{uid}vt)")
         + f'<clipPath id="{uid}vc"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
         + f'<g clip-path="url(#{uid}vc)">')
    for j, yy in enumerate((y + h * 0.36, y + h * 0.66, y + h * 0.96)):
        c += r_(x, yy, w, 22, "#8db4c8", 5)
        for i, xx in enumerate(range(int(x) + 40, int(x + w), 150)):
            c += r_(xx, yy - 74, 60, 74, "#ffffff", 5, 10)
            c += circ(xx + 30, yy - 50, 9, "#59e6ff", 0, 1, ciclo_attr("opacity", [1, 0.2, 1], 1 + (i + j) * 0.3))
            if (i + j) % 2:
                c += en(xx + 106, yy, r_(-14, -68, 28, 44, "#4b6472", 4, 10) + circ(0, -84, 14, "#4b6472", 4)
                        + p_("M -7 -24 v 22 M 7 -24 v 22", borde=9, color="#4b6472"))
    c += atm.brillo(uid + "vb", x + w / 2, y + h / 2, w * 0.6, h * 0.5, "#ffffff", 0.5) + "</g>"
    c += r_(x, y, w, h, "none", 16, 20)
    c += p_(f"M {x + w / 3} {y} v {h} M {x + w * 2 / 3} {y} v {h}", borde=14, color="#7d98a8")
    return c


def escritorio(y):
    return (poli([(110, y), (914, y), (960, y + 70), (64, y + 70)], "#f7fbfd", 9)
            + r_(90, y + 70, 844, 26, "#7fd4ea", 7, 8) + poli([(130, y + 96), (894, y + 96), (850, y + 420), (174, y + 420)],
                                                              "#dbe8ef", 9)
            + r_(380, y + 150, 264, 64, "#2b4b5e", 7, 14) + txt(512, y + 196, "DIRECTOR", 40, "#cdeefa"))


def S018():
    """El director, sentado en su despacho, con los laboratorios a sus pies."""
    d = DUR["S018"]
    u = "s018"
    f_, m = instituto(u, 1150)
    ventana = laboratorios(u, 90, 250, 844, 610)
    silla = (r_(350, 520, 324, 560, "#3c5566", 10, 90) + r_(392, 560, 240, 420, "#4d6c80", 0, 60)
             + r_(494, 1060, 36, 200, "#5b6b73", 8))
    manos_mesa = POSES["sentado"].con(brazo_a=((22, 30), (-30, 74)), brazo_b=((22, 30), (-30, 74)),
                                      mano_a="relajada", mano_b="relajada", cabeza_baja=8)
    viejo = Actor(SHAUN, manos_mesa, Vista(giro=8, picado=-6), SERENO,
                  claves=[(0.3, {}), (1.3, {"pose": manos_mesa.con(cabeza_baja=-4, cabeza_giro=-8)})])
    enc = Encuadre(512, 1182, 1.04)
    cuerpo = act(u + "s", viejo, enc, d)
    guardias = (en(150, 1210, sintetico(u + "g1", 0, 0, 0.68, 0.0))
                + en(874, 1210, sintetico(u + "g2", 0, 0, 0.68, 0.6)))
    mesa = escritorio(938)
    todo = escala_en(512, 800, silla + cuerpo + mesa, [0, d], ["1", "1.08"], d)
    guardias = mueve(aparece(guardias, 0.2, 0.4), [0, 0.7], ["0 60", "0 0"], d)
    return Plano("S018", d, Capas(f_, m + ventana, ""), delante=guardias + todo, vineta=0.35, t_foto=d * 0.72)


def helice(cx, y0, y1, ancho, d, periodo=1.6):
    """Doble hélice que gira: cada peldaño oscila entre sus dos extremos."""
    out = ""
    n = 15
    for i in range(n):
        y = y0 + (y1 - y0) * i / (n - 1)
        fase = i * 0.42
        a = [f(cx + ancho * math.sin(fase + k * math.pi / 4)) for k in range(9)]
        b = [f(cx - ancho * math.sin(fase + k * math.pi / 4)) for k in range(9)]

        def an(attr, vals):
            return ciclo_attr(attr, vals, periodo, 0, "0.3 0.2 0.7 0.8")

        out += (f'<line x1="{a[0]}" y1="{f(y)}" x2="{b[0]}" y2="{f(y)}" stroke="{TINTA}" stroke-width="20">'
                f'{an("x1", a)}{an("x2", b)}</line>'
                f'<line x1="{a[0]}" y1="{f(y)}" x2="{b[0]}" y2="{f(y)}" stroke="#ffffff" stroke-width="9">'
                f'{an("x1", a)}{an("x2", b)}</line>'
                f'<circle cx="{a[0]}" cy="{f(y)}" r="25" fill="#2fc6ff" stroke="{TINTA}" stroke-width="7">{an("cx", a)}</circle>'
                f'<circle cx="{b[0]}" cy="{f(y)}" r="25" fill="#ff7aa8" stroke="{TINTA}" stroke-width="7">{an("cx", b)}</circle>')
    return out


def S019():
    """Detalle: del bebé sale la cadena de ADN."""
    d = DUR["S019"]
    u = "s019"
    f_ = cielo(u, [(0, "#0b2433"), (0.55, "#14566e"), (1, "#0a2231")])
    f_ += atm.brillo(u + "b", 512, 620, 520, 640, "#7fe8ff", 0.45)
    f_ += "".join(p_(f"M {x} -20 V 1560", borde=3, color="#2a7690", op=0.5) for x in range(32, 1024, 96))
    f_ += "".join(p_(f"M -20 {y} H 1044", borde=3, color="#2a7690", op=0.5) for y in range(60, 1536, 96))
    cuna = (elip(512, 1112, 292, 62, "#6d8799", 9) + elip(512, 1092, 250, 46, "#cdeefa", 7))
    hijo = bebe(u + "be", 512, 965, 1.3, True)
    campana = (p_("M 250 1090 V 870 C 250 700 774 700 774 870 V 1090", "none", 12, "#cdeefa", 0.85)
               + p_("M 296 880 C 300 800 380 762 440 756", borde=16, color="#ffffff", op=0.7))
    adn = helice(512, 250, 690, 150, d)
    clip = (f'<clipPath id="{u}ad"><rect x="0" y="720" width="1024" height="0">'
            f'{anima("y", [0, 0.3, 1.5], [720, 720, 200], d)}{anima("height", [0, 0.3, 1.5], [0, 0, 520], d)}</rect></clipPath>')
    adn = clip + f'<g clip-path="url(#{u}ad)">{adn}</g>'
    return Plano("S019", d, Capas(f_, "", ""),
                 delante=mueve(cuna + hijo + campana, [0, 0.45], ["0 80", "0 0"], d) + adn,
                 atmosfera=atm.polvo(19, 30, "#bff4ff"),
                 rotulos=[],
                 vineta=0.6, t_foto=d * 0.75)


def S020():
    """Primero los robots que salieron de ese ADN; después, la orden sobre la cápsula del padre."""
    d = DUR["S020"]
    u = "s020"
    corte = 1.6
    # los robots en fila
    f1, m1 = instituto(u + "r", 1040)
    fila = ""
    for i, (x, y, s, t) in enumerate(((180, 1090, 0.7, 0.45), (844, 1090, 0.7, 0.6), (330, 1150, 0.86, 0.25),
                                      (694, 1150, 0.86, 0.35), (512, 1225, 1.04, 0.05))):
        fila += aparece(mueve(sintetico(f"{u}s{i}", x, y, s, i * 0.3), [t, t + 0.45], ["0 120", "0 0"], d), t, 0.2)
    robots = f1 + m1 + fila
    robots = escala_en(512, 700, robots, [0, corte], ["1", "1.08"], d)
    # la cápsula cerrada: alguien decidió que siguiera dormido
    f2, m2 = pared_refugio(u + "p", 1220)
    padre = figura(PADRE, POSES["de_pie"].con(cabeza_baja=18, cabeza_ladeo=9), 340, 1400, 1.12, u + "pa", 8, CERRADOS,
                   respira=False)
    cap = capsula_criogenica(u + "c", 110, 330, 470, 890, padre, 0.0, corte + 0.5, 31, 0.65, 0.14)
    panel = (r_(650, 560, 270, 520, "#2a3a45", 10, 28) + r_(678, 594, 214, 150, "#0d2c22", 7, 14)
             + txt(785, 656, "CÁPSULA", 34, VERDE) + txt(785, 712, "CERRADA", 34, VERDE)
             + elip(785, 900, 82, 82, "#6b1520", 9) + elip(785, 884, 70, 68, "#d8424c", 7)
             + txt(785, 1030, "ABRIR", 40, "#cdd6dc"))
    # la mano de bata blanca gira la llave y se retira: nadie va a pulsar
    mano = mano_suelta(800, 930, 2.3, SHAUN.piel, "#f4f5f2", -1, math.pi + 0.5, 520)
    mano = mueve(mano, [corte, corte + 0.5, corte + 1.1, corte + 1.9],
                 ["360 -60", "0 0", "0 0", "420 -90"], d, SUAVE)
    candado = (p_("M -36 0 V -34 C -36 -88 36 -88 36 -34 V 0", "none", 22) + p_("M -36 0 V -34 C -36 -88 36 -88 36 -34 V 0",
               "none", 10, "#cdd6dc") + r_(-60, -6, 120, 100, AMARILLO, 9, 18) + circ(0, 36, 13, TINTA)
               + p_("M 0 40 V 66", borde=12))
    cierra = en(785, 884, aparece(escala_en(0, 0, candado, [corte + 1.2, corte + 1.5], ["2", "1"], d), corte + 1.2, 0.12))
    escena2 = f2 + m2 + cap + panel + mano + cierra
    escena2 = (f'<g opacity="0"><set attributeName="opacity" to="1" begin="{f(corte)}s"/>'
               + escala_en(512, 760, escena2, [corte, d], ["1.06", "1"], d) + "</g>")
    return Plano("S020", d, Capas(robots, "", ""), delante=escena2 + destello(corte - 0.08, "#dff8ff", 0.9, 0.35),
                 rotulos=[se_va(rotulo("LOS SINTÉTICOS", 305, 66, t=0.3, caja="#d8424c"), corte, 0.05)],
                 vineta=0.4, camara=0, t_foto=d * 0.86)


def monitor(uid, x, y, d):
    """Monitor de constantes: el pulso se va apagando."""
    pulso = "M 0 70 H 30 L 44 20 L 60 112 L 74 70 H 120 L 132 44 L 146 92 L 156 70 H 200 L 208 58 L 218 80 L 228 70 H 270"
    c = (r_(0, 0, 270, 180, "#10232e", 10, 22) + f'<g transform="translate(0 26)">'
         + f'<path d="{pulso}" fill="none" stroke="{VERDE}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" '
           f'stroke-dasharray="700" stroke-dashoffset="700"><animate attributeName="stroke-dashoffset" dur="2s" '
           f'repeatCount="indefinite" values="700;0"/></path></g>' + txt(135, 40, "SHAUN", 30, "#9fe8ff"))
    return en(x, y, p_("M 135 180 V 560", borde=16, color="#5b6b73") + c)


def S021():
    """Picado sobre Shaun, débil en su butaca, con la mano tendida."""
    d = DUR["S021"]
    u = "s021"
    f_, m = instituto(u, 640, "#dfeaf1")
    f_ += r_(-160, -200, W + 320, H + 400, "#3a4a6b", op=0.22)
    butaca = (elip(470, 1262, 330, 76, "#000000", 0, 0.2)
              + r_(246, 520, 448, 640, "#3c5566", 11, 130) + r_(296, 570, 348, 500, "#4d6c80", 0, 90))
    debil = POSES["sentado"].con(cabeza_baja=18, cabeza_ladeo=10, torso=8, brazo_a=((12, 14), (-8, 66)),
                                 brazo_b=((12, 14), (-8, 66)))
    pide = debil.con(brazo_b=((48, 40), (78, 62)), mano_b="abierta", cabeza_baja=-4, cabeza_ladeo=6, torso=12)
    viejo = Actor(SHAUN, debil, Vista(giro=14, picado=17), CERRADOS,
                  claves=[(0.35, {}), (1.1, {"expresion": SUPLICA, "mirada": (0.2, -0.3)}),
                          (1.9, {"pose": pide})])
    enc = Encuadre(440, 1300, 1.16)
    cuerpo = act(u + "s", viejo, enc, d)
    brazos_butaca = r_(206, 952, 108, 250, "#2f4352", 10, 46) + r_(626, 952, 108, 250, "#2f4352", 10, 46)
    manta = (p_("M 300 1052 Q 470 1004 640 1052 L 690 1330 Q 470 1370 250 1330 Z", "#7a93ad", 10)
             + p_("M 330 1110 Q 470 1076 614 1110 M 300 1210 Q 470 1176 650 1210", borde=12, color="#dbe7f2")
             + p_("M 390 1060 L 372 1340 M 556 1060 L 574 1340", borde=8, color="#5f7690"))
    todo = escala_en(470, 800, butaca + brazos_butaca + cuerpo + manta, [0, d], ["0.97", "1.06"], d)
    mon = mueve(monitor(u, 628, 372, d), [0, 0.45], ["80 0", "0 0"], d)
    return Plano("S021", d, Capas(f_, m, ""), delante=mon + todo, vineta=0.7, t_foto=d * 0.85)


def S022():
    """Padre e hijo anciano frente a frente; el hijo le tiende la llave del mando."""
    d = DUR["S022"]
    u = "s022"
    f_, m = instituto(u, 1090)
    ventana = laboratorios(u, 90, 330, 844, 620)
    s = 1.07
    ofrece = Pose(brazo_a=((16, 40), (6, 84)), mano_a="sujeta", brazo_b=((8, 0), (6, 8)), cabeza_baja=2)
    quieto = POSES["de_pie"].con(torso=6, cabeza_baja=6)
    viejo = Actor(SHAUN, quieto, Vista(giro=-56), SERENO, mirada=(-0.2, -0.2),
                  claves=[(0.3, {}), (1.1, {"pose": ofrece, "expresion": SUPLICA})])
    padre = Actor(PADRE, POSES["de_pie"], Vista(giro=56), "tristeza", mirada=(0.2, 0),
                  claves=[(1.5, {}), (2.1, {"pose": POSES["de_pie"].con(cabeza_baja=16), "mirada": (0.4, 0.8)}),
                          (3.0, {"pose": POSES["de_pie"].con(cabeza_baja=-2), "expresion": "determinacion",
                                 "mirada": (0.2, 0)})])
    e_v, e_p = Encuadre(718, 1245, s * 0.97), Encuadre(292, 1245, s * 1.04)
    cuerpos = act(u + "v", viejo, e_v, d) + act(u + "p", padre, e_p, d)
    mano = e_v.punto(Actor(SHAUN, ofrece, Vista(giro=-56)).esqueleto().marca("mano_a"))
    llave = (atm.brillo(u + "ll", 0, 0, 120, 110, "#ffe27a", 0.9) + circ(0, 0, 40, AMARILLO, 8) + circ(0, 0, 14, "#fff6c8", 5)
             + p_("M -40 0 H -96 M -76 0 v 20 M -94 0 v 24", borde=20)
             + p_("M -40 0 H -96 M -76 0 v 20 M -94 0 v 24", borde=9, color=AMARILLO))
    llave = en(mano[0] - 26, mano[1] - 8, aparece(vaiven(llave, 0, 10, 1.6), 0.95, 0.2))
    delante = (sombra_suelo(292, 1250, 150, 0.18) + sombra_suelo(718, 1250, 145, 0.18) + cuerpos + llave)
    delante = escala_en(512, 800, delante, [0, d], ["0.98", "1.05"], d)
    return Plano("S022", d, Capas(f_, m + ventana, ""), delante=delante,
                 rotulos=[rotulo("¿HABRÍAS\nACEPTADO?", 350, 82, t=1.9, caja="#d8424c")], vineta=0.45,
                 t_foto=d * 0.86)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 23)}


# ================================================================ hojas de reparto

HOJAS = ("padre", "nora", "shaun_bebe", "shaun_viejo", "kellogg", "sintetico")


def hoja_personaje(nombre):
    suelo = 1290
    fondo = "#eef0f4"
    sombras = ((512, 170),)
    if nombre == "padre":
        cuerpo = (figura(PADRE, POSES["de_pie"], 340, suelo, 1.12, "hpa", 14)
                  + figura(PADRE, POSES["de_pie"], 760, suelo, 1.0, "hpb", 180)
                  + figura(PADRE_CIVIL, POSES["de_pie"], 790, 520, 0.46, "hpc", -16, "feliz"))
        sombras = ((340, 170), (760, 150))
    elif nombre == "nora":
        cuerpo = figura(NORA, ACUNAR.con(cabeza_baja=4), 512, suelo, 1.34, "hno", 8, SERENO) + bebe("hnb", 512, 868, 0.8)
    elif nombre == "shaun_bebe":
        fondo = "#f7dcc8"
        cuerpo = bebe("hbb", 512, 790, 2.7, False)
        sombras = ((512, 260),)
    elif nombre == "shaun_viejo":
        cuerpo = figura(SHAUN, POSES["de_pie"].con(cabeza_baja=6, torso=5), 512, suelo, 1.34, "hsv", 8, SERENO)
    elif nombre == "kellogg":
        cuerpo = (figura(KELLOGG, ARMADO, 512, suelo, 1.3, "hke", -10, "desprecio"))
        esq = rig.Esqueleto(KELLOGG, ARMADO, Vista(giro=-10))
        m = esq.marca("mano_b")
        cuerpo += revolver(540 + m[0] * 1.3, suelo + m[1] * 1.3 - 6, 1.2, 76)
    else:
        fondo = "#dfe6ee"
        cuerpo = sintetico("hsi", 512, suelo, 1.36)
    suelos = "".join(f'<ellipse cx="{x}" cy="{suelo + 8}" rx="{rx}" ry="30" fill="#000000" opacity="0.16"/>'
                     for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{fondo}"/>{suelos}{cuerpo}</svg>')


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
            print(k, f"{svg.stat().st_size // 1024} KB", flush=True)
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
