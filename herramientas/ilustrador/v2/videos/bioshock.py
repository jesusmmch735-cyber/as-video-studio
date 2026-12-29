"""
«BioShock: la frase que lo controlaba todo»: 21 planos verticales y las hojas
de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/bioshock.py              # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/bioshock.py S003 jack    # algo suelto

Salida: data/ilustraciones/bioshock_la_historia_de_jack/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Ciudad submarina art déco: verde azulado y dorado. El motivo que se repite es
el bocadillo de radio con la frase amable; en la revelación salen los hilos de
marioneta de las muñecas de Jack.
"""
import json
import math
import random
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, detalle, escenarios as esc, render, rig, rotulos as rot  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, capsula, escribir, transforma, ciclo,  # noqa: E402
                     lerp, LLEGA, SUAVE, ARRANCA)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "bioshock_la_historia_de_jack"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-30" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, X1 = esc.X0, esc.X1

ORO = "#e0b24a"
ORO_OSC = "#8a6428"
AGUA = "#7fe0d4"
ROJO = "#c8252f"
FRASE = "¿SERÍAS TAN\nAMABLE…?"


# ================================================================ reparto

JACK = Personaje("jack", piel="#eab795", pelo=("corto", "#2a1d17"), ojos="#4d6b78", superior="jersey",
                 color="#ddd2b6", interior="#c4b593", pantalon="#4b4a52", zapatos="#3a2418",
                 mandibula="cuadrada", corpulencia=1.04, accesorios=("cadenas",))
RYAN = Personaje("ryan", piel="#e6bda0", pelo=("engominado", "#211a18"), ojos="#6f8794", superior="traje",
                 color="#5a3a33", interior="#f0e8d8", corbata="#8c1f28", pantalon="#3d2a27",
                 zapatos="#140f0f", mandibula="cuadrada", corpulencia=1.04, accesorios=("bigote_fino",))
ATLAS = Personaje("atlas", piel="#e8b08c", pelo=("corto", "#7a4a2a"), ojos="#4f7a5a", superior="obrero",
                  color="#9aa7ad", interior="#d8d2c4", pantalon="#4a3f34", zapatos="#2a1c14",
                  mandibula="cuadrada", corpulencia=1.1, barba="sombra",
                  accesorios=("gorra_obrero", "bigote"))
FONTAINE = Personaje("fontaine", piel="#e8b08c", pelo=("calvo", "#4a2c1c"), ojos="#4f7a5a", superior="traje",
                     color="#26303f", interior="#d9d2c2", corbata="#d0a23a", pantalon="#202834",
                     zapatos="#0e0d12", mandibula="cuadrada", corpulencia=1.1, barba="sombra",
                     accesorios=("fedora",))
SPLICER = Personaje("splicer", piel="#b9b49a", pelo=("puntas", "#3f3428"), ojos="#c9b23a", superior="obrero",
                    color="#6d5a63", interior="#5a4a44", pantalon="#3a3440", zapatos="#1c1618",
                    mandibula="fina", corpulencia=0.94, accesorios=("mascara_conejo", "remiendos"))
SPLICER2 = SPLICER.con(color="#4f6258", pelo=("rizos", "#5a2e1e"), mandibula="redonda", corpulencia=1.12,
                       accesorios=("mascara_ave", "remiendos"))
NINO = JACK.con(corpulencia=0.86, mandibula="redonda")


# ---------------------------------------------------------------- rasgos que la librería no trae

_accesorios_base = cara._accesorios
_torso_base = rig._torso
_brazo_base = rig._brazo


def _accesorios(p, psi, o):
    extra = []
    s, c = math.sin(psi), math.cos(psi)
    ac = p.accesorios
    cx = 82 * s
    frente = 1 if c > 0.1 else 0
    if "bigote_fino" in ac:
        for lado in (-1, 1):
            extra.append(N("path", d=f"M {f(cx + lado * 3)} 40 Q {f(cx + lado * 18 * max(0.4, c))} 36 "
                                     f"{f(cx + lado * 36 * max(0.4, c))} 47",
                           fill="none", stroke="#1d1513", stroke_width=6, stroke_linecap="round", opacity=frente))
    if "bigote" in ac:
        k = max(0.45, c)
        extra.append(N("path", d=f"M {f(cx)} 34 C {f(cx + 20 * k)} 30 {f(cx + 40 * k)} 40 {f(cx + 46 * k)} 56 "
                                 f"C {f(cx + 26 * k)} 50 {f(cx + 12 * k)} 49 {f(cx)} 46 "
                                 f"C {f(cx - 12 * k)} 49 {f(cx - 26 * k)} 50 {f(cx - 46 * k)} 56 "
                                 f"C {f(cx - 40 * k)} 40 {f(cx - 20 * k)} 30 {f(cx)} 34 Z",
                       fill=oscuro(p.pelo[1], 0.1), stroke=TINTA, stroke_width=o * 0.6, stroke_linejoin="round",
                       opacity=frente))
    if "gorra_obrero" in ac:
        extra.append(N("path", d="M -118 -54 C -142 -120 -80 -160 0 -158 C 90 -160 140 -122 118 -54 "
                                 "Q 0 -90 -118 -54 Z", fill="#6b5a44", stroke=TINTA, stroke_width=o * 1.2,
                       stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(-82 + 62 * s)} -68 Q {f(108 * s)} -96 {f(82 + 62 * s)} -68 "
                                 f"Q {f(100 * s)} -40 {f(-82 + 62 * s)} -68 Z", fill="#52442f",
                       stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        extra.append(N("path", d="M -96 -98 Q 0 -128 96 -98", fill="none", stroke="#877455", stroke_width=o))
    if "fedora" in ac:
        extra.append(N("path", d="M -96 -68 C -100 -168 -56 -186 -28 -166 Q 0 -150 28 -166 "
                                 "C 56 -186 100 -168 96 -68 Z", fill="#2b3242", stroke=TINTA,
                       stroke_width=o * 1.2, stroke_linejoin="round"))
        extra.append(N("path", d="M -97 -96 Q 0 -112 97 -96 L 96 -70 Q 0 -86 -96 -70 Z", fill="#c99c3a",
                       stroke=TINTA, stroke_width=o * 0.6))
        extra.append(N("path", d=f"M {f(-150 + 14 * s)} -66 Q {f(14 * s)} -108 {f(150 + 14 * s)} -66 "
                                 f"Q {f(14 * s)} -34 {f(-150 + 14 * s)} -66 Z", fill="#222836",
                       stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"))
    for tipo in ("mascara_conejo", "mascara_ave"):
        if tipo not in ac:
            continue
        base = "#efe6d4" if tipo == "mascara_conejo" else "#d9a441"
        ojos = ""
        for lado in (-1, 1):
            x, k, _ = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            ojos += (f" M {f(x - 24 * k)} -6 C {f(x - 24 * k)} -30 {f(x + 24 * k)} -30 {f(x + 24 * k)} -6 "
                     f"C {f(x + 24 * k)} 18 {f(x - 24 * k)} 18 {f(x - 24 * k)} -6 Z")
        if tipo == "mascara_conejo":
            for lado in (-1, 1):
                x = lado * 44 + 20 * s
                extra.append(N("path", d=f"M {f(x - 20)} -76 C {f(x - 44 + lado * 24)} -230 {f(x + 34 + lado * 34)} -240 "
                                         f"{f(x + 22)} -78 Z", fill=base, stroke=TINTA, stroke_width=o,
                               stroke_linejoin="round"))
                extra.append(N("path", d=f"M {f(x - 5)} -100 C {f(x - 18 + lado * 18)} -190 {f(x + 18 + lado * 22)} -196 "
                                         f"{f(x + 9)} -100 Z", fill="#d98a96"))
        extra.append(N("path", d=f"M {f(cx * 0.4 - 90)} -44 Q {f(cx * 0.7)} -92 {f(cx * 0.4 + 90)} -44 "
                                 f"Q {f(cx * 0.4 + 98)} 20 {f(cx + 34)} 30 Q {f(cx)} 8 {f(cx - 34)} 30 "
                                 f"Q {f(cx * 0.4 - 98)} 20 {f(cx * 0.4 - 90)} -44 Z" + ojos,
                       fill=base, fill_rule="evenodd", stroke=TINTA, stroke_width=o, stroke_linejoin="round",
                       opacity=frente))
        for lado in (-1, 1):
            extra.append(N("path", d=f"M {f(cx + lado * 40)} -48 q {lado * 14} -14 {lado * 32} -4", fill="none",
                           stroke=ROJO, stroke_width=o, stroke_linecap="round", opacity=frente))
        if tipo == "mascara_ave":
            extra.append(N("path", d=f"M {f(cx - 22)} -2 Q {f(cx + 40 * s)} -16 {f(cx + 22)} -2 "
                                     f"Q {f(cx + 20 + 60 * s)} 46 {f(cx + 70 * s)} 72 Q {f(cx - 20 + 40 * s)} 40 "
                                     f"{f(cx - 22)} -2 Z", fill="#b5472e", stroke=TINTA, stroke_width=o,
                           stroke_linejoin="round", opacity=frente))
    return G(_accesorios_base(p, psi, o), *extra)


def _torso(esq, uid, o, luz):
    p = esq.p
    capas = [_torso_base(esq, uid, o, luz)]
    visto = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0

    def trazo(pts, color, ancho):
        capas.append(rig._trazo(esq, pts, color, ancho))

    if p.superior == "jersey":
        punto = oscuro(p.color, 0.17)
        for lat in (-0.72, -0.36, 0.0, 0.36, 0.72):
            trazo([(150, lat), (90, lat * 1.04), (34, lat)], punto, o * 0.55)
        trazo([(192, -0.85), (158, 0), (192, 0.85)], TINTA, 24)
        trazo([(192, -0.85), (158, 0), (192, 0.85)], p.interior, 16)
        trazo([(14, -1.5), (10, 0), (14, 1.5)], punto, 14)
    if p.superior == "obrero":
        for lado in (-1, 1):
            trazo([(196, lado * 0.55), (100, lado * 0.5), (0, lado * 0.55)], TINTA, 20)
            trazo([(196, lado * 0.55), (100, lado * 0.5), (0, lado * 0.55)], "#6e3f2a", 13)
    if "remiendos" in p.accesorios:
        for h, lat, col in ((120, 0.35, "#8a7a52"), (52, -0.4, "#7a4a44")):
            q, v = rig._punto_torso(esq, h, lat, 1.03)
            capas.append(N("rect", x=q[0] - 19, y=q[1] - 17, width=38, height=34, rx=4, fill=col,
                           stroke=TINTA, stroke_width=o * 0.6, stroke_dasharray="9 5", opacity=v * visto))
    return G(*capas)


def _brazo(esq, n, o, luz):
    """Brazo de la librería y, en Jack, la manga remangada con la cadena tatuada."""
    base = _brazo_base(esq, n, o, luz)
    p = esq.p
    if "cadenas" not in p.accesorios:
        return base
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    C, M = (c[0], c[1]), (m[0], m[1])
    r_c, r_m = 21 * anc * c[2], 16 * anc * m[2]
    a = lerp(C, M, 0.34)
    r_a = r_c + (r_m - r_c) * 0.34
    ang = math.degrees(math.atan2(M[1] - C[1], M[0] - C[0]))
    extra = [N("path", d=capsula(a, r_a * 1.02, M, r_m * 1.04), fill=p.piel, stroke=TINTA, stroke_width=o * 0.9),
             N("path", d=capsula(a, r_a * 1.02, M, r_m * 1.04), fill=p.piel),
             N("path", d=capsula(lerp(C, M, 0.26), r_a * 1.2, lerp(C, M, 0.38), r_a * 1.18),
               fill=oscuro(p.color, 0.14), stroke=TINTA, stroke_width=o * 0.6)]
    for i, t in enumerate((0.56, 0.66, 0.76, 0.86)):
        q = lerp(C, M, t)
        ancho = (r_c + (r_m - r_c) * t)
        rx, ry = ancho * (0.56 if i % 2 else 0.36), ancho * (0.36 if i % 2 else 0.78)
        extra.append(T("translate", f"{f(q[0])} {f(q[1])}",
                       T("rotate", f(ang), N("ellipse", cx=0, cy=0, rx=rx, ry=ry, fill="none",
                                             stroke="#23405e", stroke_width=max(2.6, o * 0.75)))))
    return G(*base.hijos[:-1], *extra, base.hijos[-1])


cara._accesorios = _accesorios
rig._torso = _torso
rig._brazo = _brazo


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def entra(t, dx, dy, dur, largo=0.55):
    return transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, LLEGA)


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4, desde=1):
    return (f'<g opacity="{desde}"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" '
            f'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="{desde};0"/>{svg}</g>')


def destello(t, color="#e8fffb", op=0.6, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, mas="", fuente="Arial Black, Arial"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{fuente}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}{mas}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1):
    """Figurante sin gesto: no necesita claves."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    return en(x, y, escribir([rig.figura(e, expr, mirada, uid, o, luz, None, None, False)]), s)


def vivo(uid, actor, enc, dur):
    return Plano(uid, dur)._actor(0, actor, enc)


def _matriz(svg, uid, m):
    return (f'<defs><filter id="{uid}" x="-30%" y="-30%" width="160%" height="160%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter></defs>'
            f'<g filter="url(#{uid})">{svg}</g>')


def silueta(svg, uid, color="#0c0c18"):
    v = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return _matriz(svg, uid + "sil", " ".join(f"0 0 0 0 {c:.3f}" for c in v) + " 0 0 0 1 0")


def recorte(uid, forma, contenido):
    return f'<clipPath id="{uid}">{forma}</clipPath><g clip-path="url(#{uid})">{contenido}</g>'


def tiembla(amp=4, periodo=0.3):
    return ciclo("translate", ["0 0", f"{amp} 1", f"{-amp} -1", f"{amp * 0.6} 1", "0 0"], periodo)


def cuerda(d, ancho, color):
    return p_(d, borde=ancho + 8) + p_(d, borde=ancho, color=color)


def bocadillo(x, y, t, cola=None, tam=66, lineas=FRASE, color="#fff6dc", tinta="#7a3a12"):
    """El bocadillo de radio: borde dorado, entra rebotando. `y` es el centro."""
    ls = lineas.split("\n")
    ancho = max(rot._ancho(l, tam) for l in ls) + 76
    alto = tam * 1.22 * len(ls) + 46
    w, h = ancho / 2, alto / 2
    cx, cy = (cola or (x - 90, y + h + 90))
    base = max(-w + 60, min(w - 100, cx - x - 30))
    lado = 1 if cy > y else -1
    pico = (f"M {f(base)} {f(lado * (h - 10))} L {f(cx - x)} {f(cy - y)} L {f(base + 66)} {f(lado * (h - 10))} Z")
    cuerpo = (p_(pico, color, 10)
              + f'<rect x="{f(-w)}" y="{f(-h)}" width="{f(ancho)}" height="{f(alto)}" rx="54" fill="{color}" '
                f'stroke="{TINTA}" stroke-width="12"/>'
              + f'<rect x="{f(-w + 14)}" y="{f(-h + 14)}" width="{f(ancho - 28)}" height="{f(alto - 28)}" rx="42" '
                f'fill="none" stroke="{ORO}" stroke-width="6" stroke-dasharray="26 12"/>'
              + p_(f"M {f(base + 8)} {f(lado * (h - 3))} L {f(base + 58)} {f(lado * (h - 3))}", borde=9, color=color))
    for i, l in enumerate(ls):
        cuerpo += texto(0, -h + 23 + tam * 1.22 * i + tam * 0.95, l, tam, tinta,
                        mas=f' textLength="{f(rot._ancho(l, tam))}" lengthAdjust="spacingAndGlyphs"')

    def anim(tipo, valores):
        return (f'<animateTransform attributeName="transform" type="{tipo}" begin="{f(t)}s" dur="0.5s" '
                f'fill="freeze" calcMode="spline" keyTimes="0;0.6;1" keySplines="{LLEGA};0.45 0 0.55 1" '
                f'values="{valores}"/>')

    flota = ciclo("translate", ["0 0", "0 -9", "0 0"], 2.2)
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{flota}'
            f'<g>{anim("translate", "0 90;0 -8;0 0")}<g>{anim("scale", "0.3;1.08;1")}'
            f'{aparece(cuerpo, t, 0.15)}</g></g></g></g>')


def ondas(x, y, t, color=AGUA, r0=40, n=3, ancho=10, periodo=1.2):
    out = ""
    for i in range(n):
        out += (f'<circle cx="{f(x)}" cy="{f(y)}" r="{r0}" fill="none" stroke="{color}" stroke-width="{ancho}" '
                f'opacity="0"><animate attributeName="r" begin="{f(t + i * periodo / n)}s" dur="{f(periodo)}s" '
                f'repeatCount="indefinite" values="{r0};{r0 * 4}"/><animate attributeName="opacity" '
                f'begin="{f(t + i * periodo / n)}s" dur="{f(periodo)}s" repeatCount="indefinite" values="0.9;0"/></circle>')
    return out


# ---------------------------------------------------------------- mar y ciudad

def mar(uid, alto="#1d7f86", medio="#0f4a5e", bajo="#061a2e", y0=-200, h=H + 400):
    return grad(f"{uid}mar", [(0, alto), (0.5, medio), (1, bajo)]) + r(X0, y0, X1 - X0, h, f"url(#{uid}mar)")


def rayos(uid, n=6, semilla=3, color="#bdfff0", op=0.13, y0=-100, y1=1300):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = rnd.uniform(0, W)
        w = rnd.uniform(40, 100)
        out += (f'<g opacity="{op}"><path d="M {f(x)} {y0} L {f(x + w)} {y0} L {f(x + w * 2.6 - 220)} {y1} '
                f'L {f(x - 260)} {y1} Z" fill="{color}"/>'
                + ciclo("translate", ["0 0", "50 0", "0 0"], rnd.uniform(4, 7), rnd.uniform(0, 3)) + "</g>")
    return out


def burbujas(semilla, n=30, x0=40, x1=W - 40, y0=200, y1=1400, rad=(4, 14), op=0.7):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, rr = rnd.uniform(x0, x1), rnd.uniform(*rad)
        dur = rnd.uniform(2.4, 5)
        b = rnd.uniform(0, dur)
        out += (f'<circle cx="{f(x)}" cy="{f(y1)}" r="{f(rr)}" fill="#dffff8" fill-opacity="0.18" stroke="#dffff8" '
                f'stroke-width="2.5" opacity="{op}"><animate attributeName="cy" dur="{f(dur)}s" begin="{f(-b)}s" '
                f'repeatCount="indefinite" values="{f(y1)};{f(y0)}"/><animate attributeName="cx" dur="{f(dur / 3)}s" '
                f'repeatCount="indefinite" values="{f(x)};{f(x + 16)};{f(x)}"/></circle>')
    return out


def pez(x, y, s, color="#f0a04a", direccion=1, avance=120, dur=4.0, fase=0.0):
    cuerpo = (p_("M -46 0 C -20 -30 30 -28 52 0 C 30 28 -20 30 -46 0 Z", color, 5)
              + f'<g transform="translate(-44 0)"><g>{ciclo("rotate", ["-16", "16", "-16"], 0.5, fase)}'
              + p_("M 0 0 L -34 -24 L -26 0 L -34 24 Z", oscuro(color, 0.2), 5) + "</g></g>"
              + circ(28, -6, 8, "#fff", 3) + circ(30, -6, 3.5, TINTA))
    nada = (f'<animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" begin="0s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="0.3 0.2 0.7 0.8" values="0 0;{avance * direccion} -14"/>')
    return f'<g>{nada}<g transform="translate({f(x)} {f(y)}) scale({f(s * direccion)} {f(s)})">{cuerpo}</g></g>'


def banco_peces(semilla, x, y, n, color, direccion=1, s=0.5, avance=160, dur=4.0):
    rnd = random.Random(semilla)
    return "".join(pez(x + rnd.uniform(-130, 130), y + rnd.uniform(-70, 70), s * rnd.uniform(0.7, 1.2), color,
                       direccion, avance, dur, rnd.uniform(0, 0.5)) for _ in range(n))


def ballena(x, y, s, avance=-110, dur=4.0, color="#2c5f7a", direccion=-1):
    vientre = claro(color, 0.3)
    cuerpo = (p_("M -300 0 C -240 -112 80 -130 230 -48 Q 300 -10 360 -46 Q 372 -98 440 -112 Q 424 -50 392 -22 "
                 "Q 436 -10 458 34 Q 390 30 356 -2 Q 270 50 170 62 C 0 100 -240 92 -300 0 Z", color, 9)
              + p_("M -292 14 C -200 40 -20 46 170 58 C 0 98 -230 90 -292 14 Z", vientre)
              + "".join(p_(f"M {-250 + i * 6} {30 + i * 13} q 140 24 300 6", borde=4, color=oscuro(color, 0.25))
                        for i in range(3))
              + p_("M -60 40 Q -40 130 50 146 Q 30 90 40 52 Z", oscuro(color, 0.15), 8)
              + circ(-224, -10, 12, "#fff", 4) + circ(-227, -10, 6, TINTA))
    nada = (f'<animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="0.3 0.2 0.7 0.8" values="0 0;{avance} 18"/>')
    return f'<g>{nada}<g transform="translate({f(x)} {f(y)}) scale({f(-s * direccion)} {f(s)})">{cuerpo}</g></g>'


def alga(x, y, alto, color="#1f7a5a", fase=0.0):
    d = f"M 0 0 C -40 {-alto * 0.3} 40 {-alto * 0.6} 0 {-alto}"
    return en(x, y, g(p_(d, borde=26) + p_(d, borde=16, color=color),
                      ciclo("rotate", ["-4", "4", "-4"], 3.2, fase)))


def torre(uid, x, base, ancho, alto, color="#123a4e", luz="#ffd77a", semilla=1, adorno=True, cartel="",
          neon="#ff5f9e"):
    """Rascacielos art déco escalonado, con molduras doradas y ventanas."""
    rnd = random.Random(semilla)
    out, y, w = "", base, ancho
    for k, frac in enumerate((0.55, 0.27, 0.18)):
        h = alto * frac
        out += r(x - w / 2, y - h, w, h + 4, color, 6)
        out += r(x - w / 2, y - h, w, 10, ORO_OSC, 3)
        for wx in range(int(x - w / 2) + 14, int(x + w / 2) - 16, 26):
            out += f'<path d="M {wx + 5} {y - h + 24} V {y - 10}" stroke="{ORO}" stroke-width="3" opacity="0.35"/>'
            for wy in range(int(y - h) + 24, int(y) - 22, 36):
                if rnd.random() < 0.42:
                    out += r(wx, wy, 11, 20, luz, op=round(rnd.uniform(0.55, 1), 2))
        y -= h
        w *= 0.7
    if adorno:
        for k in (-1, 0, 1):
            out += p_(f"M {x + k * w * 0.3} {y} L {x + k * w * 0.16} {y - 46 - (0 if k else 30)} "
                      f"L {x + k * w * 0.02} {y} Z", ORO, 4)
        out += p_(f"M {x} {y - 70} v -46", borde=6, color=ORO)
    if cartel:
        hh = len(cartel) * 40 + 24
        yy = base - alto * 0.55 + 26
        cont = r(x - 30, yy, 60, hh, "#0b1f2e", 5, 14)
        letras = "".join(texto(x, yy + 46 + i * 40, ch, 36, "#fff", mas=f' stroke="{neon}" stroke-width="4" paint-order="stroke"')
                         for i, ch in enumerate(cartel))
        out += (atm.brillo(f"{uid}t{semilla}", x, yy + hh / 2, 110, hh * 0.75, neon, 0.55, parpadeo=2.0 + semilla % 3 * 0.4)
                + cont + letras)
    return out


def tunel(x0, y0, x1, y1, ancho=64):
    """Pasarela de cristal entre torres."""
    d = f"M {x0} {y0} Q {(x0 + x1) / 2} {min(y0, y1) - 70} {x1} {y1}"
    return (p_(d, borde=ancho + 14) + p_(d, borde=ancho, color="#2f8a8e") + p_(d, borde=ancho * 0.4, color="#ffd98a", op=0.5)
            + f'<path d="{d}" fill="none" stroke="{ORO}" stroke-width="{ancho}" stroke-dasharray="7 56" opacity="0.9"/>')


def ciudad(uid, base=1150, semilla=5, carteles=("HOTEL", "BAR"), escala=1.0):
    """Dos planos de torres: el lejano fundido en el agua y el cercano con neones."""
    rnd = random.Random(semilla)
    out = ""
    for i, x in enumerate(range(-60, 1140, 125)):
        out += torre(uid, x + rnd.randint(-20, 20), base - 60, rnd.randint(90, 140),
                     rnd.randint(330, 600) * escala, "#1b5266", "#9fe8d8", semilla + i, False)
    out += r(X0, base - 700, X1 - X0, 760, "#0f4a5e", op=0.34)
    for i, (x, w, h) in enumerate(((60, 190, 560), (300, 150, 390), (760, 170, 480), (970, 200, 640))):
        out += torre(uid, x, base, w, h * escala, "#103447", "#ffd77a", semilla + 30 + i, True,
                     carteles[i // 3] if i in (0, 3) else "", "#ff5f9e" if i == 0 else "#4ff0d0")
    out += tunel(140, base - 250 * escala, 300, base - 190 * escala, 44)
    out += tunel(760, base - 220 * escala, 930, base - 300 * escala, 44)
    return out


def lecho(y):
    return (p_(f"M {X0} {y} Q 200 {y - 70} 420 {y - 10} T 800 {y - 20} T {X1} {y - 40} V {H + 100} H {X0} Z",
               "#08202c", 7)
            + alga(70, y + 40, 190, fase=0.3) + alga(120, y + 60, 130, "#2a8a62", 1.2)
            + alga(900, y + 30, 230, fase=0.9) + alga(960, y + 60, 150, "#2a8a62", 2.0))


def ventanal(uid, x, y, w, h, fuera, arco=True):
    """Ventana déco al mar: `fuera` se ve a través, con nervios dorados."""
    d = (f"M {x} {y + h} V {y + w * 0.35} Q {x} {y} {x + w / 2} {y} Q {x + w} {y} {x + w} {y + w * 0.35} V {y + h} Z"
         if arco else f"M {x} {y} H {x + w} V {y + h} H {x} Z")
    nervios = f"M {x + w / 2} {y} V {y + h}"
    for k in (1, 3):
        nervios += f" M {x + w * k / 4} {y + 16} V {y + h}"
    nervios += f" M {x} {y + h * 0.62} H {x + w}"
    return (recorte(f"{uid}vent{int(x)}", f'<path d="{d}"/>', fuera
                    + f'<path d="M {x + 30} {y + h} L {x + w * 0.45} {y}" stroke="#eafffb" stroke-width="40" opacity="0.07"/>')
            + p_(nervios, borde=20) + p_(nervios, borde=9, color=ORO_OSC)
            + p_(d, borde=44) + p_(d, borde=28, color=ORO) + p_(d, borde=6, color=ORO_OSC))


def vista_mar(uid, semilla=9, base=1100, escala=0.8, ballenas=True, dur=4.0):
    return (mar(uid, "#2aa39c", "#14627a", "#0a2a46") + rayos(uid, 5, semilla)
            + ciudad(uid, base, semilla, ("HOTEL", "CINE"), escala)
            + (ballena(760, 330, 0.5, -120, dur) if ballenas else "")
            + banco_peces(semilla, 200, 560, 6, "#f0a04a", 1, 0.45, 150, dur) + burbujas(semilla, 18, y1=base))


def pared_deco(uid, hz=850, color="#173f47", suelo="#14222b"):
    """Interior de Rapture: paneles con abanicos déco y suelo ajedrezado."""
    suelo_y = hz + 190
    out = (grad(f"{uid}pd", [(0, oscuro(color, 0.45)), (1, color)]) + r(X0, -200, X1 - X0, suelo_y + 200, f"url(#{uid}pd)"))
    for x in (-60, 240, 540, 840, 1140):
        out += r(x - 16, -200, 32, suelo_y + 200, oscuro(color, 0.3), 5) + r(x - 4, -200, 8, suelo_y + 190, ORO_OSC)
    for x in (90, 390, 690, 990):
        for k in range(-3, 4):
            a = math.radians(k * 24 - 90)
            out += p_(f"M {x} {hz - 420} L {f(x + 120 * math.cos(a))} {f(hz - 420 + 120 * math.sin(a))}",
                      borde=7, color=ORO_OSC)
        out += p_(f"M {x - 60} {hz - 420} A 60 60 0 0 1 {x + 60} {hz - 420} Z", ORO_OSC, 4)
    out += r(X0, suelo_y, X1 - X0, H - suelo_y + 200, suelo, 7)
    filas = [suelo_y, suelo_y + 40, suelo_y + 100, suelo_y + 190, suelo_y + 320, H + 100]
    for i, (a, b) in enumerate(zip(filas, filas[1:])):
        ka, kb = 0.5 + (a - suelo_y) / 500, 0.5 + (b - suelo_y) / 500
        for j in range(-8, 8):
            if (i + j) % 2:
                out += p_(f"M {512 + j * 190 * ka} {a} H {512 + (j + 1) * 190 * ka} L {512 + (j + 1) * 190 * kb} {b} "
                          f"H {512 + j * 190 * kb} Z", claro(suelo, 0.12))
    return out


def goteras(semilla, puntos, suelo):
    """Chorros de agua que se cuelan, con gotas que caen y charco."""
    rnd = random.Random(semilla)
    out = ""
    for x, y in puntos:
        tramo = (suelo - y) / 6
        d = f"M {x} {y} q 16 {tramo / 2} 0 {tramo}" + f" t 0 {tramo}" * 5
        out += (p_(d, borde=10, color="#a8f0e8", op=0.3)
                + f'<path d="{d}" fill="none" stroke="#eafffb" stroke-width="5" stroke-linecap="round" '
                  f'stroke-dasharray="40 34"><animate attributeName="stroke-dashoffset" dur="0.35s" '
                  f'repeatCount="indefinite" values="74;0"/></path>'
                + f'<ellipse cx="{x + 6}" cy="{suelo}" rx="90" ry="16" fill="#5fc8c0" opacity="0.5"/>'
                + p_(f"M {x - 30} {y - 8} l 26 14 l 10 -20 l 22 26", borde=6))
        for k in range(4):
            out += (f'<circle cx="{x + 6}" cy="{suelo}" r="5" fill="#eafffb"><animate attributeName="cx" dur="0.6s" '
                    f'begin="{f(-rnd.random())}s" repeatCount="indefinite" values="{x + 6};{x + 6 + rnd.randint(-60, 60)}"/>'
                    f'<animate attributeName="cy" dur="0.6s" begin="{f(-k * 0.15)}s" repeatCount="indefinite" '
                    f'values="{suelo};{suelo - rnd.randint(30, 70)};{suelo}"/></circle>')
    return out


def radio(x, y, s=1.0, habla=True):
    """Radio de mano de latón, con rejilla y piloto. (x, y) es su centro."""
    rej = "".join(p_(f"M -52 {-36 + i * 18} H 52", borde=7) for i in range(5))
    piloto = circ(46, 76, 11, "#7dffb0", 5, 1, '<animate attributeName="opacity" dur="0.5s" repeatCount="indefinite" values="1;0.25;1"/>' if habla else "")
    return en(x, y, p_("M 46 -100 L 64 -178", borde=13) + circ(64, -182, 10, ORO, 5)
              + r(-78, -108, 156, 216, ORO, 9, 26) + r(-64, -52, 128, 106, "#5a3c22", 6, 14) + rej
              + r(-54, -90, 108, 24, "#2a1d14", 4, 8) + circ(-42, 80, 17, "#5a3c22", 6) + piloto, s)


def palo_golf(largo=300):
    """Palo de golf con la empuñadura en (0,0) y la cabeza hacia abajo."""
    return (p_(f"M 0 -26 V {largo}", borde=18) + p_(f"M 0 -26 V {largo}", borde=9, color="#d9dee8")
            + p_("M 0 -30 V 44", borde=26) + p_("M 0 -26 V 40", borde=16, color="#3a1f1a")
            + p_(f"M -6 {largo - 16} L 8 {largo - 6} L 66 {largo + 2} Q 84 {largo + 24} 60 {largo + 36} "
                 f"L 4 {largo + 30} Q -14 {largo + 14} -6 {largo - 16} Z", "#b9c2d4", 7)
            + p_(f"M 14 {largo + 8} h 44 M 14 {largo + 20} h 40", borde=4, color="#6a7488"))


# ================================================================ planos

def _cartela(uid, x, y, s, persona, expr, giro=0, fondo="#b9a67c"):
    """Retrato de busto recortado (para fotos)."""
    fig = fijo(persona, POSES["de_pie"], 0, 560 * 1.0, 1.0, uid, giro, expr)
    return en(x, y, r(-150, -190, 300, 340, fondo)
              + recorte(f"{uid}marco", '<rect x="-150" y="-190" width="300" height="340"/>', fig)
              + r(-150, -190, 300, 340, "none", 10), s)


def S001():
    """Gancho: Jack alza la muñeca tatuada, la radio habla y se le vacía la mirada."""
    uid, dur = "S001", DUR["S001"]
    escena = esc.desenfocar(esc.Capas(vista_mar(uid, 11, 1200, 1.0, True, dur), "", ""), uid, 5)
    baja = POSES["de_pie"].con(brazo_b=((14, 20), (60, 60)), mano_b="puno", cabeza_baja=6)
    alta = POSES["de_pie"].con(brazo_b=((30, 46), (198, 32)), mano_b="puno", cabeza_baja=2, cabeza_ladeo=-4)
    jack = Actor(JACK, baja, Vista(giro=-8), "sorpresa", (0.6, 0.1), borde="#6ff0d8", luz=-1,
                 parpadeos=(0.25, 2.6),
                 claves=[(0.12, {}), (0.75, {"pose": alta, "mirada": (0.7, 0.3)}),
                         (1.5, {"expresion": "neutral", "mirada": (0, 0)}),
                         (2.1, {"pose": alta.con(cabeza_baja=12, cabeza_ladeo=0)})])
    enc = encuadrar("primer", jack.esqueleto(), x=430, ajuste=0.80, dy=300)
    mano = enc.punto(jack.esqueleto().marca("mano_b"))
    return Plano(uid, dur, escena, detras=ondas(mano[0], mano[1], 0.9, AGUA, 60, 3, 9),
                 actores=[(jack, enc)],
                 delante=bocadillo(512, 355, 1.0, (min(mano[0], 800), 560), 70),
                 atmosfera=burbujas(12, 16, rad=(4, 12), op=0.5), vineta=0.75, foco=(512, 700), t_foto=2.6)


def S002():
    """1960: Jack en su asiento, la cabina se sacude y salta la alarma."""
    uid, dur = "S002", DUR["S002"]
    f_ = grad(f"{uid}cab", [(0, "#2a3040"), (1, "#8a7f70")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}cab)")
    for x in (170, 512, 854):
        vent = (mar(f"{uid}{x}", "#101a3c", "#1d2a5c", "#3b3f7a")
                + "".join(circ(x - 90 + (i * 53) % 180, 450 + (i * 97) % 300, 3, "#fff") for i in range(8)))
        if x == 854:
            vent += atm.brillo(uid + "ala", x - 20, 720, 190, 150, "#ff8a30", 0.95, parpadeo=0.5)
        f_ += (recorte(f"{uid}v{x}", f'<rect x="{x - 100}" y="420" width="200" height="300" rx="96"/>', vent)
               + r(x - 100, 420, 200, 300, "none", 22, 96) + r(x - 100, 420, 200, 300, "none", 0, 96))
    f_ += p_(f"M {X0} 330 Q 512 200 {X1} 330", borde=16) + p_(f"M {X0} 800 H {X1}", borde=12)
    base = POSES["sentado"].con(brazo_a=((12, 40), (-30, 80)), brazo_b=((12, 40), (-30, 80)),
                                mano_a="sujeta", mano_b="sujeta")
    jack = Actor(JACK, base.con(cabeza_baja=16), Vista(giro=14), "neutral", (0, 0.5), borde="#ffb060", luz=1,
                 claves=[(0.45, {}), (0.95, {"pose": base.con(cabeza_baja=-6, cabeza_giro=18, torso=-8),
                                             "expresion": "miedo", "mirada": (0.8, -0.3)}),
                         (2.0, {}), (2.5, {"pose": base.con(cabeza_baja=2, cabeza_giro=6, torso=12),
                                           "mirada": (0, 0)})])
    enc = encuadrar("medio", jack.esqueleto(), x=500, ajuste=0.92, dy=150)
    asiento = (r(enc.x - 200, 560, 400, 700, "#7a3038", 11, 90) + r(enc.x - 150, 600, 300, 150, "#e8dfc8", 8, 30)
               + r(enc.x - 164, 780, 328, 470, "#8c3a42", 0, 40))
    esq = jack.esqueleto()
    ma, mb = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    gx, gy = (ma[0] + mb[0]) / 2, (ma[1] + mb[1]) / 2
    regalo = en(gx, gy - 6, r(-78, -52, 156, 104, "#c9a46a", 8, 10) + r(-14, -52, 28, 104, ROJO, 4)
                + p_("M 0 -52 c -50 -50 -70 6 0 0 c 70 6 50 -50 0 0", ROJO, 6))
    alarma = f'<g>{atm.brillo(uid + "al", 512, 180, 800, 520, "#ff2a2a", 0.5)}<animate attributeName="opacity" dur="0.7s" repeatCount="indefinite" values="1;0.1;1"/></g>'
    cosas = ""
    for i, (x, y) in enumerate(((150, 900), (860, 640), (790, 1010))):
        cosas += en(x, y, g(r(-44, -30, 88, 60, ("#8a5a34", "#c9c2b0", "#4a6a8a")[i], 7, 10),
                           ciclo("rotate", ["-30", "40", "-30"], 1.4, i * 0.4)
                           ), 1.0)
    return Plano(uid, dur, esc.Capas(f_, asiento, ""), actores=[(jack, enc)], delante=regalo + cosas,
                 mover=tiembla(9, 0.22), atmosfera=alarma,
                 rotulos=[rotulo("1960", 310, 120, t=0.2)], vineta=0.66, foco=(512, 700), t_foto=1.6)


def _avion(uid):
    """Cola y ala de un avión de hélices clavado en el mar."""
    metal = "#b9c4d6"
    return (p_("M -150 90 L -30 -260 Q -10 -310 50 -300 L 96 -286 L 120 110 Z", metal, 9)
            + p_("M -20 -230 L 62 -250 L 80 -90 L -68 -82 Z", "#b5343a", 6)
            + p_("M -96 -100 L -230 -86 Q -250 -60 -214 -48 L -80 -52 Z", "#8b96ac", 8)
            + p_("M 96 -110 L 250 -150 Q 276 -136 250 -108 L 108 -44 Z", "#8b96ac", 8)
            + "".join(circ(10 - i * 16, -40 + i * 46, 15, "#20304a", 6) for i in range(3)))


def _oceano(uid, hz=760):
    f_ = mar(uid + "c", "#070b24", "#152052", "#3a3570", -200, hz + 220)
    rnd = random.Random(8)
    for _ in range(60):
        f_ += circ(rnd.uniform(0, W), rnd.uniform(0, hz - 60), rnd.uniform(1, 2.6), "#fff6dc", 0, 0.8)
    f_ += atm.brillo(uid, 190, 360, 170, 170, "#cfd9ff", 0.5) + circ(190, 360, 54, "#f3f1dc")
    f_ += r(X0, hz, X1 - X0, H, "#0c2244")
    return f_


def _olas(y, color, amp=26, periodo=2.4, fase=0.0, borde=7):
    d = f"M {X0 - 260} {y}"
    x = X0 - 260
    while x < X1 + 260:
        d += f" q 65 {-amp} 130 0 q 65 {amp} 130 0"
        x += 260
    d += f" V {H + 120} H {X0 - 260} Z"
    return g(p_(d, color, borde), ciclo("translate", ["0 0", "130 10", "0 0"], periodo, fase))


def S003():
    """Gran plano general: la cola del avión arde en el océano y Jack saca la cabeza."""
    uid, dur = "S003", DUR["S003"]
    hz = 760
    fuego = ""
    rnd = random.Random(3)
    for i, (x, s) in enumerate(((430, 1.4), (530, 1.0), (680, 1.25), (330, 0.8), (780, 0.7))):
        llama = (p_("M -60 0 C -86 -70 -20 -90 -26 -170 C 30 -130 10 -90 40 -80 C 44 -120 66 -120 74 -140 C 100 -60 70 -10 50 0 Z", "#f26a1b", 7)
                 + p_("M -30 0 C -44 -40 0 -54 -2 -96 C 34 -60 44 -30 28 0 Z", "#ffd23a"))
        fuego += en(x, hz + 30, g(llama, ciclo("scale", ["1 1", "0.86 1.22", "1.1 0.88", "1 1"], 0.4 + i * 0.05, i * 0.1)), s)
    avion = en(600, hz - 10, g(_avion(uid), ciclo("rotate", ["0", "3", "0"], 2.6)), 1.08, 14)
    avion = g(avion, transforma("translate", [0, 0.9, dur], ["0 -70", "0 0", "0 50"], dur, [ARRANCA, SUAVE]))
    jack = fijo(JACK, POSES["manos_arriba"], 0, 0, 0.66, uid + "j", 12, "miedo")
    nada = en(320, 1430, jack)
    nada = recorte(f"{uid}agua", f'<rect x="0" y="0" width="{W}" height="1150"/>', g(g(nada, ciclo("translate", ["0 0", "0 16", "0 0"], 1.1)), entra(0.5, 0, 150, dur)))
    restos = "".join(en(x, y, g(r(-40, -16, 80, 32, c, 6, 6), ciclo("rotate", ["-8", "10", "-8"], 2.0, k * 0.5)))
                     for k, (x, y, c) in enumerate(((140, 1020, "#8a5a34"), (820, 1100, "#b9c4d6"), (640, 1010, "#7a3038"))))
    reflejo = atm.brillo(uid + "rf", 540, 900, 420, 210, "#ff7a2a", 0.6)
    return Plano(uid, dur, esc.Capas(_oceano(uid, hz),
                                     atm.humo(uid, 470, hz - 130, "#3a3448", 7, 480, 3.0, 1.7)
                                     + atm.humo(uid + "b", 700, hz - 100, "#2a2638", 6, 420, 2.6, 1.4)
                                     + avion + fuego, ""),
                 detras=_olas(830, "#13305c", 30, 2.6) + reflejo,
                 actores=[(nada, None)],
                 delante=_olas(1150, "#1a3e70", 46, 2.0, 0.6) + restos + _olas(1270, "#102a52", 40, 2.3, 1.1),
                 atmosfera=destello(0.9, "#ffb060", 0.55, 0.4), vineta=0.6, foco=(520, 800), t_foto=2.3)


def S004():
    """Corte del mar: arriba el faro; debajo, la batiesfera baja con Jack."""
    uid, dur = "S004", DUR["S004"]
    linea = 700
    cielo = mar(uid + "c", "#0a1030", "#1d2a62", "#5a4a80", -200, linea + 200)
    rnd = random.Random(4)
    cielo += "".join(circ(rnd.uniform(0, W), rnd.uniform(0, 500), rnd.uniform(1, 2.5), "#fff6dc") for _ in range(50))
    haz = (f'<g transform="translate(330 252)"><g>{ciclo("rotate", ["-12", "14", "-12"], 3.0)}'
           f'<path d="M 0 0 L 900 -120 L 900 120 Z" fill="#fff0b0" opacity="0.3"/>'
           f'<path d="M 0 0 L -600 -90 L -600 90 Z" fill="#fff0b0" opacity="0.18"/></g></g>')
    faro = (p_(f"M 120 {linea + 6} Q 230 {linea - 90} 330 {linea - 76} Q 460 {linea - 70} 540 {linea + 6} Z", "#2a2740", 8)
            + p_(f"M 260 {linea - 74} L 290 292 L 370 292 L 400 {linea - 74} Z", "#e8e0d0", 9)
            + p_("M 279 380 L 381 380 L 385 440 L 273 440 Z M 266 530 L 394 530 L 398 590 L 262 590 Z", "#b5343a", 5)
            + r(266, 270, 128, 26, "#2b2d42", 7, 6) + r(294, 228, 72, 44, "#ffe690", 7)
            + p_("M 278 230 Q 330 170 382 230 Z", "#b5343a", 8)
            + p_(f"M 300 {linea - 74} v -54 q 30 -30 60 0 v 54 Z", "#3a2418", 7)
            + atm.brillo(uid, 330, 250, 130, 130, "#ffe690", 0.9, parpadeo=2.2))
    nadador = fijo(JACK, POSES["manos_arriba"], 0, 0, 0.36, uid + "n", -40, "determinacion")
    nadador = g(en(660, linea + 170, nadador), transforma("translate", [0, 1.8], ["150 0", "-60 0"], dur, "0.3 0.2 0.6 1"))
    nadador = recorte(f"{uid}sup", f'<rect x="0" y="0" width="{W}" height="{linea + 30}"/>', nadador)
    agua = (grad(f"{uid}hondo", [(0, "#1d7f86"), (1, "#05182c")]) + r(X0, linea, X1 - X0, H, f"url(#{uid}hondo)")
            + rayos(uid, 5, 12, y0=linea, y1=1500)
            + p_(f"M {X0} {linea + 140} Q 90 {linea + 200} 130 {linea + 420} L 90 {H + 100} H {X0} Z", "#0d3242", 7)
            + torre(uid, 130, 1520, 150, 420, "#0f3a4c", semilla=4) + torre(uid, 930, 1500, 170, 480, "#0f3a4c", semilla=6)
            + banco_peces(4, 220, 880, 6, "#f0a04a", 1, 0.4, 160, dur) + burbujas(41, 26, y0=linea + 20))
    ex, ey = 650, 940
    jack = fijo(JACK, POSES["de_pie"], 0, 560 * 0.62, 0.62, uid + "e", -10, "sorpresa", (-0.6, 0.6))
    esfera = (p_("M -44 -190 h 88 v 40 h -88 Z", ORO, 7) + circ(0, 0, 176, ORO, 11)
              + p_("M -168 -50 Q 0 -98 168 -50 M -168 70 Q 0 118 168 70", borde=10, color=ORO_OSC)
              + circ(0, 6, 112, "#f4d79a", 10)
              + recorte(f"{uid}ojo", '<circle cx="0" cy="6" r="108"/>', jack)
              + circ(0, 6, 112, "none", 22) + f'<circle cx="0" cy="6" r="112" fill="none" stroke="{ORO}" stroke-width="10"/>'
              + p_("M -80 -36 Q -50 -84 0 -92", borde=12, color="#ffffff", op=0.55)
              + "".join(circ(146 * math.cos(a * math.pi / 4), 6 + 146 * math.sin(a * math.pi / 4), 10, ORO_OSC, 5) for a in range(8))
              + p_("M -110 140 l -34 52 M 110 140 l 34 52", borde=18))
    cable = g(p_(f"M {ex} {linea - 20} V {ey - 470}", borde=0), "")
    baja = transforma("translate", [0, 0.1, dur], ["0 -210", "0 -210", "0 60"], dur, ["0 0 1 1", "0.3 0.3 0.5 1"])
    bati = g(en(ex, ey, p_("M 0 -188 V -1100", borde=20) + f'<path d="M 0 -188 V -1100" stroke="#8b93a4" stroke-width="9" stroke-dasharray="20 12"/>' + esfera, 0.95), baja)
    bati = recorte(f"{uid}bajo", f'<rect x="0" y="{linea + 10}" width="{W}" height="{H}"/>', bati)
    orilla = p_(f"M {X0} {linea} q 70 -18 140 0 t 140 0 t 140 0 t 140 0 t 140 0 t 140 0 t 140 0 t 140 0 t 140 0", borde=12, color="#bfeff0")
    return Plano(uid, dur, esc.Capas(cielo + haz, faro + agua + nadador, ""), actores=[(bati + orilla, None)],
                 vineta=0.55, foco=(520, 760), t_foto=2.3)


def S005():
    """Sobre el hombro: Jack mira Rapture por el ojo de buey."""
    uid, dur = "S005", DUR["S005"]
    fuera = vista_mar(uid, 21, 1190, 1.05, False, dur) + ballena(700, 820, 0.6, -240, dur)
    arco = "M 205 560 Q 512 420 819 560 V 660 Q 512 530 205 660 Z"
    letras = (f'<path id="{uid}curva" d="M 215 632 Q 512 494 809 632" fill="none"/>'
              f'<text font-family="Arial Black, Arial" font-weight="900" font-size="90" fill="#fff6dc" stroke="#ff5f9e" '
              f'stroke-width="9" paint-order="stroke" letter-spacing="8" text-anchor="middle">'
              f'<textPath href="#{uid}curva" startOffset="50%">RAPTURE</textPath></text>')
    neon = (atm.brillo(uid + "neon", 512, 560, 420, 200, "#ff5f9e", 0.7) + p_(arco, "#0b1f2e", 26)
            + p_(arco, borde=12, color=ORO) + letras)
    fuera += aparece(g(neon, entra(0.25, 0, 60, dur, 0.6)), 0.25, 0.35)
    interior = (r(X0, -200, X1 - X0, H + 400, "#3a2a1c")
                + recorte(f"{uid}buey", '<circle cx="512" cy="720" r="500"/>', fuera)
                + circ(512, 720, 500, "none", 56) + f'<circle cx="512" cy="720" r="500" fill="none" stroke="{ORO}" stroke-width="34"/>'
                + "".join(circ(512 + 500 * math.cos(a * math.pi / 8), 720 + 500 * math.sin(a * math.pi / 8), 12, ORO_OSC, 5) for a in range(16)))
    jack = Actor(JACK, POSES["de_pie"].con(cabeza_giro=6), Vista(giro=168), "sorpresa", borde="#6ff0d8", luz=1,
                 penumbra=0.22, claves=[(0.3, {}), (1.4, {"pose": POSES["de_pie"].con(cabeza_giro=24, cabeza_ladeo=6, cabeza_baja=-6)})])
    enc = Encuadre(230, 1640, 1.14)
    return Plano(uid, dur, esc.Capas(interior, "", ""), actores=[(jack, enc)],
                 atmosfera=burbujas(22, 10, 150, 880, 350, 1100, (4, 10), 0.5),
                 vineta=0.55, foco=(560, 700), t_foto=2.2)


def S006():
    """Contrapicado: Andrew Ryan ante su ciudad."""
    uid, dur = "S006", DUR["S006"]
    escena = esc.Capas(pared_deco(uid, 1080, "#3a2c22", "#1c1418")
                       + ventanal(uid, 150, 250, 724, 900, vista_mar(uid, 31, 1150, 0.85, True, dur)), "", "")
    base = POSES["de_pie"].con(brazo_a=((10, 20), (-80, 30)), mano_a="puno", brazo_b=((14, 0), (8, 6)),
                               cabeza_baja=-2)
    ryan = Actor(RYAN, base.con(cabeza_baja=12), Vista(giro=-16, picado=-14), "neutral", (0, 0), borde="#ffd27a", luz=1,
                 claves=[(0.25, {}), (1.1, {"pose": base.con(cabeza_baja=-6, cabeza_ladeo=-3), "expresion": "desprecio",
                                            "mirada": (-0.3, 0.3)})])
    enc = encuadrar("contrapicado", ryan.esqueleto(), x=500, ajuste=0.84, dy=350)
    return Plano(uid, dur, escena, actores=[(ryan, enc, entra(0.0, 0, 90, dur, 0.6))],
                 rotulos=[rotulo("ANDREW RYAN", 320, 86, caja=ORO, t=0.4)], vineta=0.66, foco=(500, 800), t_foto=1.9)


def S007():
    """Cartel déco: corona, templo y mazo, tachados uno a uno."""
    uid, dur = "S007", DUR["S007"]
    fondo = (mar(uid, "#14525a", "#0d3240", "#07161f")
             + "".join(p_(f"M 512 760 L {f(512 + 1500 * math.cos(a))} {f(760 + 1500 * math.sin(a))} "
                          f"L {f(512 + 1500 * math.cos(a + 0.13))} {f(760 + 1500 * math.sin(a + 0.13))} Z", ORO, op=0.14)
                       for a in [i * math.pi / 9 for i in range(18)]))
    fondo = fondo + burbujas(7, 18)
    corona = (p_("M -90 50 L -112 -62 L -54 -10 L 0 -86 L 54 -10 L 112 -62 L 90 50 Z", "#ffd24a", 10)
              + r(-92, 50, 184, 38, "#e0a82a", 9, 8) + circ(0, -92, 13, ROJO, 6) + circ(-112, -68, 11, "#4ff0d0", 6)
              + circ(112, -68, 11, "#4ff0d0", 6) + circ(0, 68, 12, ROJO, 5))
    templo = (p_("M -116 -34 L 0 -104 L 116 -34 Z", "#e8e0d0", 10)
              + "".join(r(x, -30, 32, 104, "#e8e0d0", 8) for x in (-96, -38, 20, 64 + 8))
              + r(-118, 74, 236, 30, "#c9c0ae", 9) + atm.brillo(uid + "h", 0, -130, 90, 60, "#fff0a0", 0.9)
              + f'<ellipse cx="0" cy="-130" rx="52" ry="15" fill="none" stroke="#ffd24a" stroke-width="11"/>')
    mazo = (en(0, -18, p_("M 0 0 L 96 108", borde=34) + p_("M 0 0 L 96 108", borde=20, color="#9a5a30")
               + r(-92, -40, 184, 80, "#b9713a", 9, 18) + r(-64, -46, 24, 92, ORO, 6, 6) + r(40, -46, 24, 92, ORO, 6, 6), 1, -42)
            + r(-112, 92, 170, 28, "#7a4224", 8, 8))
    out = ""
    for i, (icono, nombre, x, y, t) in enumerate(((corona, "REYES", 320, 440, 0.15), (templo, "DIOSES", 694, 700, 0.9),
                                                   (mazo, "LEYES", 330, 965, 1.65))):
        tacha = t + 0.75
        cruz = "M -128 -128 L 128 128 M 128 -128 L -128 128"
        x_roja = (f'<path d="{cruz}" fill="none" stroke="{TINTA}" stroke-width="52" stroke-linecap="round" '
                  f'stroke-dasharray="362 362" stroke-dashoffset="362"><animate attributeName="stroke-dashoffset" begin="{f(tacha)}s" '
                  f'dur="0.4s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="362;0"/></path>'
                  f'<path d="{cruz}" fill="none" stroke="{ROJO}" stroke-width="34" stroke-linecap="round" '
                  f'stroke-dasharray="362 362" stroke-dashoffset="362"><animate attributeName="stroke-dashoffset" begin="{f(tacha)}s" '
                  f'dur="0.4s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="362;0"/></path>')
        medallon = (circ(0, 0, 166, "#f2e6c8", 12) + f'<circle cx="0" cy="0" r="146" fill="none" stroke="{ORO_OSC}" stroke-width="7"/>'
                    + icono + x_roja)
        pop = transforma("scale", [0, t, t + 0.3, t + 0.5], ["0.2", "0.2", "1.1", "1"], dur, LLEGA)
        out += en(x, y, aparece(g(medallon, pop), t, 0.15), 1.12)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(out, None)],
                 atmosfera=atm.polvo(71, 24, "#ffe0a0", 250, 1300, 0.6), vineta=0.66, foco=(512, 680), t_foto=3.3)


def _vestibulo(uid, dur, hz=900):
    fondo = (pared_deco(uid, hz, "#1f4a4e", "#152028")
             + ventanal(uid, 250, 300, 524, 700, vista_mar(uid, 41, 1030, 0.6, False, dur)
                        + p_("M 420 300 L 500 450 L 440 520 L 560 640 M 500 450 L 620 420", borde=6, color="#eafffb")))
    letrero = (r(150, 300, 160, 70, "#0b1f2e", 6, 14) + texto(230, 352, "BAR", 50, "#fff", mas=' stroke="#ff5f9e" stroke-width="4" paint-order="stroke"'))
    letrero = g(en(0, 0, letrero, 1.0) + atm.brillo(uid + "bar", 230, 335, 160, 100, "#ff5f9e", 0.6, parpadeo=1.3), "")
    escombros = (en(850, 1100, p_("M -130 40 L -80 -40 L -20 0 L 40 -60 L 120 40 Z", "#34454c", 8))
                 + en(110, 1150, r(-90, -20, 190, 34, "#6a4a30", 7, 4), 1, -18)
                 + en(800, 470, r(-90, -12, 200, 24, ORO_OSC, 6, 4), 1, 24))
    return fondo + letrero + escombros


def S008():
    """Vestíbulo en ruinas, inclinado: dos habitantes enmascarados avanzan."""
    uid, dur = "S008", DUR["S008"]
    base = POSES["de_pie"].con(torso=12, cabeza_ladeo=16, brazo_a=((30, 20), (40, 60)), mano_a="abierta",
                               brazo_b=((24, 40), (140, 30)), mano_b="puno", pierna_a=((10, -14), (6, -24)),
                               pierna_b=((10, 22), (6, 4)))
    a = Actor(SPLICER, base, Vista(giro=14), "furia", (0, 0), borde="#4ff0d0", luz=-1, parpadeos=(1.4,),
              claves=[(0.35, {"pose": base.con(cabeza_ladeo=-18, torso=16)}),
                      (0.8, {"pose": base.con(cabeza_ladeo=20, brazo_b=((40, 50), (170, 20)))}),
                      (1.6, {"pose": base.con(cabeza_ladeo=-8, torso=18)}),
                      (2.4, {"pose": base.con(cabeza_ladeo=14, brazo_b=((24, 60), (100, 60)))})])
    otra = base.espejo().con(torso=16, cabeza_ladeo=-20)
    b = Actor(SPLICER2, otra, Vista(giro=-20), "feliz", (0, 0), borde="#ff5f9e", luz=1, parpadeos=(0.9,), fase=1.1,
              claves=[(0.5, {"pose": otra.con(cabeza_ladeo=20)}), (1.3, {"pose": otra.con(cabeza_ladeo=-24, torso=8)}),
                      (2.2, {"pose": otra.con(cabeza_ladeo=8)})])
    enc_a = Encuadre(315, 1270, 0.98)
    enc_b = Encuadre(740, 1175, 0.82)
    avanza = lambda dx: transforma("translate", [0, dur], [f"{dx} -16", "0 14"], dur, "0.3 0.2 0.7 0.9")
    llave = ""
    mano = enc_a.punto(a.esqueleto().marca("mano_b"))
    llave = en(mano[0], mano[1], p_("M 0 30 V -130", borde=30) + p_("M 0 30 V -130", borde=17, color="#8b93a4")
               + p_("M -34 -128 Q -46 -186 -8 -190 L -8 -160 L 10 -160 L 10 -190 Q 48 -186 36 -128 Z", "#8b93a4", 8), 0.9, 16)
    escena = esc.Capas(_vestibulo(uid, dur), "", "")
    plano = Plano(uid, dur, escena, actores=[(b, enc_b, avanza(60)), (a, enc_a, avanza(-50)), (llave, None, avanza(-50))],
                  atmosfera=goteras(8, [(120, 200), (860, 260)], 1180), vineta=0.66, foco=(512, 760), t_foto=1.9)
    # la cámara torcida: se gira todo menos la viñeta
    plano.escena = esc.Capas(f'<g transform="rotate(-6 512 768)">{plano.escena.fondo}</g>', "", "")
    return plano


def _rayo(x0, y0, x1, y1, semilla, color="#7ff6ff", n=6, amp=46):
    rnd = random.Random(semilla)

    def camino():
        d = f"M {x0} {y0}"
        for i in range(1, n):
            t = i / n
            d += f" L {f(x0 + (x1 - x0) * t + rnd.uniform(-amp, amp))} {f(y0 + (y1 - y0) * t + rnd.uniform(-amp, amp))}"
        return d + f" L {x1} {y1}"

    caminos = [camino() for _ in range(4)]
    anim = f'<animate attributeName="d" dur="0.28s" calcMode="discrete" repeatCount="indefinite" values="{";".join(caminos)}"/>'
    return (f'<path d="{caminos[0]}" fill="none" stroke="{color}" stroke-width="22" stroke-linejoin="round" opacity="0.5">{anim}</path>'
            f'<path d="{caminos[0]}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linejoin="round">{anim}</path>')


def S009():
    """Detalle: un frasco que brilla en una mano y, en la otra, chispas."""
    uid, dur = "S009", DUR["S009"]
    fondo = (mar(uid, "#0c2c38", "#081a2a", "#04080f") + atm.brillo(uid, 300, 700, 420, 420, "#ff4fa0", 0.45)
             + atm.brillo(uid, 740, 700, 420, 420, "#3fd8ff", 0.55))
    piel, manga = "#b9b49a", SPLICER.color
    frasco = (r(-70, -210, 140, 56, ORO, 9, 10) + r(-40, -170, 80, 60, "#cfeee8", 8)
              + p_("M -40 -120 C -130 -90 -130 -40 -126 140 Q -122 200 0 200 Q 122 200 126 140 C 130 -40 130 -90 40 -120 Z", "#d9fff6", 10)
              + recorte(f"{uid}liq", '<path d="M -40 -120 C -130 -90 -130 -40 -126 140 Q -122 200 0 200 Q 122 200 126 140 C 130 -40 130 -90 40 -120 Z"/>',
                        g(p_("M -160 -30 q 60 -34 120 0 t 120 0 t 120 0 V 240 H -160 Z", "#ff3f8f"),
                          ciclo("translate", ["0 0", "-70 8", "0 0"], 1.2))
                        + burbujas(91, 12, -90, 90, -20, 190, (5, 13), 0.9))
              + p_("M -96 -40 Q -108 40 -96 120", borde=14, color="#ffffff", op=0.7))
    bx, by = 300, 800
    izq = (detalle.brazo((90, 1640), (240, 1130), piel, manga)
           + en(bx, by, atm.brillo(uid + "fr", 0, 40, 260, 300, "#ff6fb0", 0.75, parpadeo=1.4) + frasco, 1.0, -10)
           + detalle.palma((240, 1130), 80, (250, 1000), 80, piel)
           + "".join(detalle.dedo([(235, 1040 - i * 70), (340, 1010 - i * 74), (408, 955 - i * 68)], (44, 38, 30), piel)
                     for i in range(3)))
    der = (detalle.brazo((980, 1650), (780, 1140), piel, manga)
           + "".join(detalle.dedo([(bx_, 990), ((bx_ + tx) / 2 + 14, (990 + ty) / 2), (tx, ty)], (44, 37, 28), piel)
                     for bx_, tx, ty in ((690, 610, 790), (750, 708, 720), (810, 820, 718), (860, 915, 790)))
           + detalle.palma((780, 1140), 74, (775, 990), 108, piel)
           + detalle.dedo([(715, 1110), (640, 1050), (590, 960)], (52, 42, 33), piel))
    chispas = ""
    for i, (x, y) in enumerate(((610, 790), (708, 720), (820, 718), (915, 790))):
        chispas += aparece(_rayo(x, y, x + (-90, -40, 30, 20)[i], y - (200, 300, 300, 230)[i], 90 + i, amp=34), 0.3 + i * 0.1, 0.1)
    chispas += aparece(_rayo(610, 790, 915, 790, 99, amp=60) + atm.brillo(uid + "ch", 760, 700, 260, 230, "#9ff8ff", 0.6), 0.6, 0.1)
    manos = izq + g(der + chispas, tiembla(5, 0.2))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(manos, None)],
                 mover=entra(0.0, 0, 170, dur, 0.5), atmosfera=burbujas(92, 14, op=0.4), vineta=0.7,
                 foco=(512, 760), t_foto=1.7)


def S010():
    """La radio habla: foto de Atlas, con gorra de obrero y sonrisa amable."""
    uid, dur = "S010", DUR["S010"]
    fondo = pared_deco(uid, 1000, "#1d4248", "#14222b")
    foto = (r(-200, -240, 400, 460, "#efe9da", 10, 8) + _cartela(uid + "f", 0, -10, 1.18, ATLAS, "feliz")
            + r(-60, -268, 120, 50, "#e8d9a0", 4))
    foto_svg = en(512, 640, g(g(foto, ciclo("rotate", ["-3", "-1", "-3"], 2.4)), entra(0.0, 0, -80, dur, 0.5)), 1.0)
    mesa = r(X0, 1080, X1 - X0, 520, "#4a2a1c", 10) + r(X0, 1080, X1 - X0, 34, "#6b3f2c", 8)
    aparato = en(785, 1000, radio(0, 0, 1.15), 1.0, 6)
    return Plano(uid, dur, esc.Capas(fondo, mesa, ""),
                 detras=atm.brillo(uid, 512, 620, 420, 440, "#ffd98a", 0.45),
                 actores=[(foto_svg, None), (ondas(785, 990, 0.1, AGUA, 80, 3, 11) + aparato, None)],
                 atmosfera=atm.polvo(101, 24, "#ffe0a0", 300, 1150, 0.6),
                 rotulos=[rotulo("ATLAS", 325, 112, t=0.5)], vineta=0.66, foco=(512, 650), t_foto=1.7)


def S011():
    """Sobre el hombro de Jack: la radio le marca el camino y enseña a la familia."""
    uid, dur = "S011", DUR["S011"]
    fuera = vista_mar(uid, 51, 1100, 0.7, True, dur)
    fondo = pared_deco(uid, 900, "#1a444a", "#15222a") + ventanal(uid, 330, 340, 600, 760, fuera)
    flechas = ""
    for i in range(3):
        flechas += (f'<path d="M {590 + i * 90} 1150 l 46 36 l -46 36" fill="none" stroke="{ORO}" stroke-width="22" '
                    f'stroke-linecap="round" stroke-linejoin="round" opacity="0.2"><animate attributeName="opacity" dur="0.9s" '
                    f'begin="{f(i * 0.2)}s" repeatCount="indefinite" values="0.2;1;0.2"/></path>')
    mujer = Personaje("mujer", piel="#eab795", pelo=("melena", "#6a3a20"), superior="abrigo", color="#8a4a5a",
                      mandibula="fina", corpulencia=0.88)
    nino = Personaje("nino", piel="#eab795", pelo=("puntas", "#6a3a20"), superior="jersey", color="#5a7a9a",
                     mandibula="redonda", corpulencia=0.86)
    fam = (r(-170, -150, 340, 300, "#d9c59a")
           + recorte(f"{uid}fam", '<rect x="-170" y="-150" width="340" height="300"/>',
                     fijo(mujer, POSES["de_pie"], -60, 510, 0.82, uid + "m", 8, "tristeza")
                     + fijo(nino, POSES["de_pie"], 82, 430, 0.58, uid + "n", -8, "tristeza")))
    fam = _matriz(fam, uid + "sepia", "0.6 0.3 0.1 0 0.08  0.35 0.5 0.1 0 0.05  0.25 0.3 0.3 0 0.02  0 0 0 1 0")
    holo = (p_("M 110 620 L 200 790", borde=8, color="#9fe8ff", op=0.8)
            + r(-184, -164, 368, 328, "#efe9da", 9, 8) + fam + r(-170, -150, 340, 300, "none", 8))
    holo = (p_("M 420 610 L 300 790 L 520 610 Z", "#9fe8ff", op=0.35)
            + en(610, 450, g(g(holo.replace(p_("M 110 620 L 200 790", borde=8, color="#9fe8ff", op=0.8), ""),
                               transforma("scale", [0, 1.4, 1.75, 1.95], ["0.1", "0.1", "1.08", "1"], dur, LLEGA)),
                             ciclo("translate", ["0 0", "0 -10", "0 0"], 2.2))))
    holo = aparece(holo, 1.4, 0.2)
    base = POSES["de_pie"].con(brazo_a=((58, 24), (128, 36)), mano_a="sujeta", cabeza_giro=6)
    jack = Actor(JACK, base.con(cabeza_giro=-14), Vista(giro=160), "determinacion", borde="#6ff0d8", luz=1,
                 penumbra=0.1, claves=[(0.4, {}), (1.1, {"pose": base.con(cabeza_giro=22, cabeza_ladeo=6)})])
    enc = Encuadre(270, 1600, 1.14)
    mano = enc.punto(jack.esqueleto().marca("mano_a"))
    aparato = radio(mano[0] + 6, mano[1] - 62, 0.78)
    return Plano(uid, dur, esc.Capas(fondo, flechas, ""), actores=[(holo, None), (jack, enc), (aparato, None)],
                 delante=ondas(mano[0], mano[1] - 60, 0.15, AGUA, 80, 3, 9), vineta=0.66, foco=(560, 700), t_foto=2.8)


def S012():
    """Picado: la frase se repite sobre Jack, que asiente cada vez."""
    uid, dur = "S012", DUR["S012"]
    suelo = mar(uid, "#10303a", "#173f47", "#0b1b24")
    for k in range(9):
        rr = 110 + k * 105
        suelo += f'<ellipse cx="512" cy="1220" rx="{rr * 1.25}" ry="{rr * 0.62}" fill="none" stroke="{ORO if k % 2 else ORO_OSC}" stroke-width="{12 if k % 2 else 6}" opacity="0.55"/>'
    for k in range(16):
        a = k * math.pi / 8
        suelo += p_(f"M 512 1220 L {f(512 + 1300 * math.cos(a))} {f(1220 + 700 * math.sin(a))}", borde=5, color=ORO_OSC, op=0.55)
    base = POSES["de_pie"].con(brazo_b=((26, 30), (150, 50)), mano_b="sujeta", cabeza_baja=-8)
    si = base.con(cabeza_baja=18)
    claves, t = [], 0.35
    for _ in range(3):
        claves += [(t, {"pose": base}), (t + 0.35, {"pose": si, "expresion": "neutral"}), (t + 0.75, {"pose": base})]
        t += 1.05
    jack = Actor(JACK, base, Vista(giro=-10, picado=28), "neutral", (0, -0.5), borde="#ffd27a", luz=1,
                 parpadeos=(), claves=claves)
    enc = Encuadre(512, 1365, 0.9)
    mano = enc.punto(jack.esqueleto().marca("mano_b"))
    aparato = radio(mano[0], mano[1] - 30, 0.55)
    frase = FRASE.replace("\n", " ")
    globos = (bocadillo(470, 290, 0.3, (mano[0] - 20, 410), 41, frase)
              + bocadillo(553, 420, 1.35, (mano[0] + 40, 545), 41, frase)
              + bocadillo(470, 550, 2.4, (mano[0] - 10, 690), 41, frase))
    return Plano(uid, dur, esc.Capas(suelo, "", ""), actores=[(jack, enc), (aparato, None)],
                 delante=ondas(mano[0], mano[1] - 30, 0.1, AGUA, 40, 3, 8) + globos,
                 vineta=0.75, foco=(512, 800), t_foto=3.3)


def S013():
    """General, de espaldas: la puerta del despacho de Ryan y la radio guiando."""
    uid, dur = "S013", DUR["S013"]
    hz = 830
    fondo = pared_deco(uid, hz, "#2e2a30", "#1c1418")
    abre = lambda d: transforma("translate", [0, 1.1, 2.6], ["0 0", "0 0", f"{d} 0"], dur, SUAVE)
    hueco = (r(312, 420, 400, 600, "#ffcf78") + atm.brillo(uid, 512, 760, 260, 420, "#fff0c0", 0.95))
    hojas = ""
    for lado, x in ((-1, 312), (1, 512)):
        hoja = r(x, 420, 200, 600, "#7a5a2a", 8)
        for k in range(1, 6):
            cx = x + (200 if lado < 0 else 0)
            hoja += p_(f"M {cx} 1020 L {cx + lado * 185} {1020 - k * 112}", borde=8, color=ORO)
        hoja += r(x + 12, 432, 176, 576, "none", 0) + circ(x + (170 if lado < 0 else 30), 760, 17, ORO, 7)
        hojas += g(hoja, abre(lado * 62))
    marco = (p_("M 270 1020 V 420 L 330 360 H 390 L 430 312 H 594 L 634 360 H 694 L 754 420 V 1020", borde=58)
             + p_("M 270 1020 V 420 L 330 360 H 390 L 430 312 H 594 L 634 360 H 694 L 754 420 V 1020", borde=36, color=ORO)
             + r(352, 332, 320, 76, "#0b1f2e", 8, 8) + texto(512, 388, "A. RYAN", 52, ORO))
    alfombra = p_("M 420 1020 H 604 L 790 1600 H 234 Z", "#7a1f2a", 8) + p_("M 448 1020 L 320 1600 M 576 1020 L 704 1600", borde=10, color=ORO)
    paso = POSES["caminar"].con(brazo_b=((26, 30), (150, 50)), mano_b="sujeta")
    otro = paso.con(pierna_a=paso.pierna_b, pierna_b=paso.pierna_a, brazo_a=((8, -24), (6, -4)))
    claves = [(k * 0.45, {"pose": otro if k % 2 else paso}) for k in range(1, int(dur / 0.45) + 1)]
    jack = Actor(JACK, paso, Vista(giro=166), "determinacion", claves=claves, respira=False, borde="#ffcf78", luz=1)
    aleja = transforma("scale", [0, dur], ["1.1", "0.94"], dur, "0.3 0.2 0.7 0.9")
    cuerpo = vivo(uid + "j", jack, Encuadre(0, 0, 0.8), dur)
    mano = jack.esqueleto(jack.estados()[0][1]).marca("mano_b")
    cuerpo += radio(mano[0] * 0.8, mano[1] * 0.8 - 26, 0.42)
    figura = en(455, 1225, g(cuerpo, aleja))
    return Plano(uid, dur, esc.Capas(fondo, hueco + hojas + marco + alfombra, ""),
                 actores=[(figura, None)],
                 delante=ondas(455 + mano[0] * 0.8, 1225 + mano[1] * 0.8 - 26, 0.1, AGUA, 30, 3, 7),
                 vineta=0.7, foco=(512, 700), t_foto=2.3)


def S014():
    """Primerísimo plano de Ryan: mirada fría y media cara en sombra."""
    uid, dur = "S014", DUR["S014"]
    fondo = (r(X0, -200, X1 - X0, H + 400, "#160f14") + atm.brillo(uid, 820, 640, 560, 700, "#1f7f86", 0.6)
             + atm.brillo(uid, 160, 700, 380, 560, "#c9822a", 0.55) + burbujas(141, 16, 650, 1000, 200, 1400, op=0.35))
    base = POSES["de_pie"]
    ryan = Actor(RYAN, base.con(cabeza_baja=18, cabeza_giro=16), Vista(giro=4), "neutral", (-0.6, 0.6),
                 borde="#4ff0d0", luz=1, parpadeos=(1.9,),
                 claves=[(0.15, {}), (0.8, {"pose": base.con(cabeza_baja=9), "expresion": "desprecio", "mirada": (0, -0.15)}),
                         (1.5, {}), (2.1, {"pose": base.con(cabeza_baja=12), "expresion": "determinacion"})])
    enc = encuadrar("primerisimo", ryan.esqueleto(), x=512, ajuste=0.9, dy=120)
    acerca = transforma("translate", [0, dur], ["0 26", "0 -8"], dur, "0.3 0.2 0.6 1")
    sombra = (f'<defs><linearGradient id="{uid}mitad" x1="0" y1="0" x2="1" y2="0"><stop offset="0.3" stop-color="#05030a" '
              f'stop-opacity="0.6"/><stop offset="0.62" stop-color="#05030a" stop-opacity="0"/></linearGradient></defs>'
              f'<rect width="{W}" height="{H}" fill="url(#{uid}mitad)"/>')
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(ryan, enc, acerca)], atmosfera=sombra,
                 vineta=0.75, foco=(512, 700), t_foto=2.2)


def S015():
    """El recuerdo: un niño Jack en una sala de pruebas ante el altavoz."""
    uid, dur = "S015", DUR["S015"]
    hz = 800
    fondo = (pared_deco(uid, hz, "#3f5a52", "#232c2e")
             + ventanal(uid, 90, 330, 300, 430, vista_mar(uid, 61, 780, 0.45, False, dur)))
    espiral = "M 0 0"
    for i in range(1, 150):
        a = i * 0.26
        espiral += f" L {f(a * 3.9 * math.cos(a))} {f(a * 3.9 * math.sin(a))}"
    disco = (circ(0, 0, 160, "#efe6d0", 14) + g(p_(espiral, borde=17, color="#2c2440"), ciclo("rotate", ["0", "-180", "-360"], 2.4, curvas="0 0 1 1")))
    tablero = en(770, 540, disco) + p_("M 770 700 V 990 M 710 1000 H 830", borde=18)
    cientifico = fijo(Personaje("cient", superior="abrigo", color="#e8e8e0", pelo=("calvo", "#888888"), accesorios=("gafas",)),
                      POSES["brazos_cruzados"], 0, 0, 0.86, uid + "c", -24, "neutral")
    sombra = en(900, 1150, silueta(cientifico, uid + "c", "#101a20"))
    sentado = POSES["sentado"].con(brazo_a=((14, 10), (-20, 60)), brazo_b=((14, 10), (-20, 60)))
    nino = Actor(NINO, sentado.con(cabeza_baja=12), Vista(giro=14), "miedo", (0.7, -0.2), borde="#ffd98a", luz=1,
                 parpadeos=(0.5,), claves=[(0.5, {}), (1.4, {"pose": sentado.con(cabeza_baja=-4, cabeza_ladeo=9),
                                                           "expresion": "neutral", "mirada": (0.9, -0.5)})])
    s = 0.74
    enc = Encuadre(400, 1190, s)
    silla = (r(enc.x - 135, 700, 270, 330, "#6a4a34", 10, 30) + r(enc.x - 160, 990, 320, 44, "#7a5a3e", 9, 12)
             + p_(f"M {enc.x - 140} 1030 v 170 M {enc.x + 140} 1030 v 170", borde=24))
    cab = nino.esqueleto().marca("cabeza")
    cx, cy = enc.punto(cab)
    cabezon = vivo(uid + "n", nino, enc, dur)
    altavoz = (p_("M 600 930 L 690 870 L 690 1030 L 600 970 Z", ORO, 9) + r(572, 920, 34, 60, ORO_OSC, 8, 6)
               + p_("M 660 1020 V 1180 M 610 1190 H 710", borde=16))
    return Plano(uid, dur, esc.Capas(fondo, tablero + sombra + silla, ""),
                 actores=[(cabezon, None), (ondas(640, 945, 0.2, AGUA, 40, 3, 8) + altavoz, None)],
                 vineta=0.72, foco=(470, 750), t_foto=2.0)


def _hilos(uid, puntos, arriba, t=0.0):
    """Hilos de marioneta desde cada punto hasta la cruceta."""
    out = ""
    for (x, y), (ax, ay) in zip(puntos, arriba):
        d = f"M {f(ax)} {f(ay)} L {f(x)} {f(y)}"
        out += p_(d, borde=11, color=TINTA) + p_(d, borde=5, color="#f4ead0") + circ(x, y, 15, "none", 7)
    return out


def S016():
    """Contrapicado: los hilos tiran de sus muñecas al oír la frase."""
    uid, dur = "S016", DUR["S016"]
    fondo = (mar(uid, "#0f5058", "#0a2434", "#04070e") + atm.brillo(uid, 512, 420, 620, 620, "#3fd8c8", 0.4)
             + "".join(p_(f"M {x} -100 L {512 + (x - 512) * 0.5} 1290", borde=22, color="#092532") for x in (-80, 130, 894, 1100))
             + p_("M 0 1290 H 1024", borde=12, color=ORO_OSC) + r(X0, 1290, X1 - X0, 400, "#0a141c", 8)
             + burbujas(161, 22, op=0.4))
    a = POSES["de_pie"].con(cabeza_baja=8)
    b = a.con(brazo_b=((62, 20), (150, 20)), brazo_a=((20, 0), (20, 10)), cabeza_ladeo=12, mano_b="relajada")
    c = a.con(brazo_a=((66, 20), (156, 20)), brazo_b=((60, 20), (146, 20)), cabeza_ladeo=-10, cabeza_baja=10)
    jack = Actor(JACK, a, Vista(giro=0, picado=-8), "miedo", (0, -0.3), borde="#4ff0d0", luz=1, parpadeos=(),
                 claves=[(0.4, {}), (0.95, {"pose": b}), (1.4, {}), (2.0, {"pose": c, "expresion": "neutral", "mirada": (0, 0)})])
    enc = Encuadre(512, 1300, 0.9)
    tiempos, estados, curvas = jack.fotogramas_clave()
    hilos = ""
    for n, ax in (("a", 250), ("b", 774)):
        pts = [enc.punto(jack.esqueleto(e).marca("mano_" + n)) for e in estados]
        xs = [lerp(jack.esqueleto(e).xy(jack.esqueleto(e).brazos3[n][1]), jack.esqueleto(e).marca("mano_" + n), 0.82) for e in estados]
        pts = [enc.punto(q) for q in xs]
        ts, cs = list(tiempos), list(curvas)
        if ts[-1] < dur:
            ts.append(dur)
            pts.append(pts[-1])
            cs.append(SUAVE)
        ds = [f"M {ax} 670 L {f(x)} {f(y)}" for x, y in pts]
        kt = ";".join(f"{v / dur:.4f}" for v in ts)

        def anim(attr, vals):
            return (f'<animate attributeName="{attr}" dur="{f(dur)}s" fill="freeze" calcMode="spline" keyTimes="{kt}" '
                    f'keySplines="{";".join(cs)}" values="{";".join(vals)}"/>')

        for ancho, col in ((13, TINTA), (6, "#fff2cc")):
            hilos += f'<path d="{ds[0]}" fill="none" stroke="{col}" stroke-width="{ancho}">{anim("d", ds)}</path>'
        hilos += (f'<circle cx="{f(pts[0][0])}" cy="{f(pts[0][1])}" r="19" fill="none" stroke="#fff2cc" stroke-width="8">'
                  f'{anim("cx", [f(q[0]) for q in pts])}{anim("cy", [f(q[1]) for q in pts])}</circle>')
    cruceta = (r(190, 640, 644, 34, "#8a5a34", 9, 10) + r(495, 580, 34, 120, "#8a5a34", 9, 10))
    mano = (p_("M 392 -200 L 404 372 H 620 L 668 -200 Z", "#26303f", 10) + r(398, 350, 230, 46, "#e8e0d0", 9, 12)
            + p_("M 420 394 C 396 470 404 540 440 562 Q 462 572 470 548 L 488 500 Q 494 584 526 574 Q 552 566 548 520 "
                 "Q 566 588 596 566 Q 618 548 600 500 Q 640 540 646 506 C 650 460 622 420 608 394 Z", FONTAINE.piel, 10)
            + p_("M 486 494 l 2 -40 M 547 514 l -4 -44 M 599 494 l -12 -40", borde=6, color="#9a6448")
            + p_("M 530 532 h 34", borde=20, color=ORO))
    titiritero = g(en(0, 85, mano) + cruceta, ciclo("rotate", ["-2 512 -100", "2 512 -100", "-2 512 -100"], 1.9))
    return Plano(uid, dur, esc.Capas(fondo, "", ""),
                 actores=[(jack, enc), (hilos, None)], delante=bocadillo(512, 350, 0.3, (840, 540), 62),
                 detras=titiritero, camara=0, vineta=0.7, foco=(512, 700), t_foto=2.6)


def S017():
    """Picado: sobre el mapa, una mano con anillo lleva el avión hasta el faro."""
    uid, dur = "S017", DUR["S017"]
    mesa = detalle.mesa(uid, "#5a3624")
    mapa = (r(70, 290, 884, 900, "#d9c79a", 11, 14)
            + "".join(p_(f"M {x} 290 V 1190", borde=3, color="#a8926a") for x in range(190, 950, 120))
            + "".join(p_(f"M 70 {y} H 954", borde=3, color="#a8926a") for y in range(410, 1190, 120))
            + texto(512, 372, "ATLÁNTICO · 1960", 50, "#5a4428"))
    faro = en(730, 530, p_("M -44 70 L -24 -70 H 24 L 44 70 Z", "#e8e0d0", 8) + p_("M -34 0 H 34 L 38 30 H -38 Z", "#b5343a", 4)
              + p_("M -30 -70 Q 0 -112 30 -70 Z", "#b5343a", 7) + p_("M -90 80 Q 0 50 90 80", borde=9)
              + p_("M -40 -84 L -110 -104 M 40 -84 L 110 -104", borde=9, color="#e8a020"))
    ruta = "M 190 1060 C 260 860 520 940 540 760 C 560 620 620 560 720 570"
    camino = (f'<path d="{ruta}" fill="none" stroke="{ROJO}" stroke-width="14" stroke-linecap="round" stroke-dasharray="1200" '
              f'stroke-dashoffset="1200"><animate attributeName="stroke-dashoffset" begin="0.3s" dur="2.6s" fill="freeze" '
              f'calcMode="spline" keyTimes="0;1" keySplines="0.45 0 0.55 1" values="1200;180"/></path>')
    cerco = "M 730 390 C 850 392 880 500 872 560 C 862 660 780 690 720 684 C 620 676 586 590 592 520 C 600 430 660 388 750 396"
    cruz = (f'<path d="{cerco}" fill="none" stroke="{ROJO}" stroke-width="16" stroke-linecap="round" stroke-dasharray="1000" '
            f'stroke-dashoffset="1000"><animate attributeName="stroke-dashoffset" begin="1.6s" dur="1s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1000;0"/></path>')
    avion = (p_("M 0 -90 Q 20 -76 18 -40 L 100 4 V 30 L 18 8 L 14 52 L 42 72 V 88 L 0 76 L -42 88 V 72 L -14 52 L -18 8 L -100 30 V 4 L -18 -40 Q -20 -76 0 -90 Z", "#b9c4d6", 8)
             + "".join(circ(x, -2, 12, "#5a6478", 5) for x in (-56, 56)))
    mano = (detalle.brazo((260, 900), (170, 250), "#e8b08c", "#26303f") +
            detalle.palma((170, 250), 66, (130, 130), 82, "#e8b08c")
            + detalle.dedo([(170, 100), (100, 36), (28, 26)], (38, 33, 27), "#e8b08c")
            + detalle.dedo([(196, 150), (110, 106), (34, 72)], (40, 35, 28), "#e8b08c")
            + detalle.dedo([(110, 180), (44, 150), (8, 88)], (44, 38, 30), "#e8b08c")
            + circ(120, 112, 28, "none", 0) + f'<path d="M 92 84 L 126 120" stroke="{ORO}" stroke-width="22" stroke-linecap="round"/>')
    # la mano y el avión recorren la ruta juntos
    movil = (f'<g><animateMotion begin="0.3s" dur="2.6s" fill="freeze" calcMode="spline" keyPoints="0;0.76" keyTimes="0;1" '
             f'keySplines="0.45 0 0.55 1" path="{ruta}"/>{en(0, 0, avion, 1.0, 44)}{en(20, 26, mano, 1.0, -4)}</g>')
    sombrero = en(850, 1110, f'<ellipse cx="0" cy="20" rx="150" ry="62" fill="#222836" stroke="{TINTA}" stroke-width="9"/>'
                  + p_("M -76 18 C -80 -80 -30 -96 0 -76 C 30 -96 80 -80 76 18 Q 0 46 -76 18 Z", "#2b3242", 9)
                  + p_("M -78 -8 Q 0 18 78 -8 L 77 16 Q 0 44 -77 16 Z", "#c99c3a", 5), 0.85, 14)
    return Plano(uid, dur, esc.Capas(mesa, mapa + faro + camino + cruz + sombrero, ""), actores=[(movil, None)],
                 atmosfera=atm.polvo(171, 22, "#ffe2a8", 300, 1150, 0.6), vineta=0.66, foco=(540, 750), t_foto=3.4)


def S018():
    """La foto de Atlas se deshace y debajo aparece Fontaine."""
    uid, dur = "S018", DUR["S018"]
    fondo = pared_deco(uid, 1040, "#3a1f28", "#180f14")
    marco = r(-200, -240, 400, 460, "#efe9da", 10, 8)
    atlas = _cartela(uid + "a", 0, -10, 1.18, ATLAS, "feliz")
    fontaine = _cartela(uid + "f", 0, -10, 1.18, FONTAINE, "desprecio", 0, "#7a2a30")
    cambio = 0.9
    foto = (marco + se_va(atlas + texto(0, 208, "ATLAS", 44, TINTA), cambio, 0.5)
            + aparece(fontaine, cambio, 0.5))
    rnd = random.Random(18)
    rayas = ""
    for i in range(9):
        y = rnd.uniform(-230, 170)
        rayas += (f'<rect x="-200" y="{f(y)}" width="400" height="{rnd.randint(8, 26)}" fill="{("#4ff0d0", "#ff3f6f", "#ffffff")[i % 3]}" opacity="0">'
                  f'<animate attributeName="opacity" begin="{f(cambio - 0.25 + rnd.random() * 0.3)}s" dur="0.2s" repeatCount="3" values="0;0.9;0"/>'
                  f'<animate attributeName="x" begin="{f(cambio - 0.25)}s" dur="0.16s" repeatCount="5" values="-240;-150;-200"/></rect>')
    golpe = transforma("scale", [0, cambio, cambio + 0.3, cambio + 0.6], ["1", "1", "1.2", "1.13"], dur, LLEGA)
    foto_svg = en(512, 790, g(g(foto + rayas, golpe), ciclo("rotate", ["-2", "1", "-2"], 2.2)), 1.14)
    return Plano(uid, dur, esc.Capas(fondo, "", ""),
                 detras=aparece(atm.brillo(uid, 512, 780, 520, 620, "#ff3030", 0.55), cambio, 0.3),
                 actores=[(foto_svg, None)], atmosfera=destello(cambio, "#ff9a9a", 0.7, 0.45),
                 rotulos=[rotulo("FRANK FONTAINE", 310, 78, color="#ffffff", caja=ROJO, t=1.2)],
                 vineta=0.72, foco=(512, 700), t_foto=2.4)


def S019():
    """Gran plano: un Fontaine gigante abraza con las manos la cúpula de la ciudad."""
    uid, dur = "S019", DUR["S019"]
    fondo = mar(uid, "#3a1f3a", "#122c40", "#05101c") + atm.brillo(uid, 512, 560, 600, 560, "#ff4a3a", 0.4) + rayos(uid, 4, 19, "#ffb0a0", 0.08)
    base = POSES["de_pie"].con(brazo_a=((46, 30), (30, 64)), brazo_b=((46, 30), (30, 64)), mano_a="abierta",
                               mano_b="abierta", cabeza_baja=14, torso=8)
    gigante = Actor(FONTAINE, base.con(cabeza_baja=2), Vista(giro=0), "desprecio", (0, 0.5), borde="#ff5a4a", luz=1,
                    parpadeos=(1.8,), claves=[(0.3, {}), (1.2, {"pose": base.con(cabeza_baja=18, cabeza_ladeo=-7),
                                                                 "expresion": "feliz"})])
    enc = Encuadre(512, 1440, 1.5)
    sube = entra(0.0, 0, 130, dur, 0.9)
    ciudad_ = ciudad(uid, 1190, 71, ("HOTEL", "BAR"), 0.62)
    cupula = "M 130 1190 C 130 760 310 700 512 700 C 714 700 894 760 894 1190 Z"
    domo = (recorte(f"{uid}domo", f'<path d="{cupula}"/>', mar(uid + "d", "#2aa39c", "#14627a", "#0a2a46") + ciudad_
                    + banco_peces(19, 400, 850, 5, "#f0a04a", 1, 0.4, 130, dur))
            + p_(cupula, borde=26) + p_(cupula, borde=14, color=ORO)
            + p_("M 190 930 C 230 800 330 740 430 728", borde=16, color="#ffffff", op=0.45)
            + r(90, 1186, 844, 60, ORO, 10, 12) + r(120, 1246, 784, 400, "#0a141c", 9))
    manos = ""
    for lado, x in ((-1, 140), (1, 884)):
        dedos = "".join(detalle.dedo([(x + lado * 80, 880 + i * 82), (x + lado * 6, 858 + i * 82), (x - lado * 78, 888 + i * 82)],
                                     (44, 38, 31), FONTAINE.piel) for i in range(3))
        mano = detalle.brazo((x + lado * 260, 1500), (x + lado * 110, 1100), FONTAINE.piel, FONTAINE.color)
        mano += detalle.palma((x + lado * 110, 1100), 66, (x + lado * 88, 930), 96, FONTAINE.piel) + dedos
        if lado > 0:
            mano += f'<path d="M {x + 14} 940 l -6 70" stroke="{ORO}" stroke-width="24" stroke-linecap="round"/>'
        manos += g(mano, entra(0.35, lado * 170, 0, dur, 0.8))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(gigante, enc, sube), (domo + manos, None)],
                 atmosfera=burbujas(191, 18, op=0.45), vineta=0.66, foco=(512, 700), t_foto=2.3)


def _despacho(uid, dur, hz=800):
    fondo = (pared_deco(uid, hz, "#3f2a26", "#1c1216")
             + ventanal(uid, 230, 250, 564, 700, vista_mar(uid, 81, 930, 0.65, True, dur)))
    mesa = (r(X0, hz + 140, 330, 300, "#4a2a1c", 10, 8) + r(X0, hz + 120, 350, 40, "#6b3f2c", 8, 8)
            + p_(f"M 80 {hz + 120} v -100", borde=12) + p_(f"M 28 {hz + 34} q 52 -60 104 0 Z", "#2f6e55", 8)
            + atm.brillo(uid + "l", 80, hz + 60, 200, 150, "#ffd98a", 0.6))
    return fondo + mesa


def S020():
    """Ryan le tiende el palo de golf y le da la orden con la frase amable."""
    uid, dur = "S020", DUR["S020"]
    escena = esc.Capas(_despacho(uid, dur), "", "")
    quieto = POSES["de_pie"].con(brazo_b=((16, 16), (14, 36)), mano_b="puno", cabeza_giro=-10)
    tiende = quieto.con(brazo_b=((30, 40), (-40, 76)), cabeza_baja=8, cabeza_giro=-18)
    ryan = Actor(RYAN, quieto, Vista(giro=-18), "determinacion", (-0.7, 0), borde="#4ff0d0", luz=-1, parpadeos=(2.4,),
                 claves=[(0.5, {}), (1.3, {"pose": tiende, "expresion": "determinacion"}), (2.6, {}),
                         (3.0, {"expresion": "furia"})])
    enc = Encuadre(650, 1335, 1.0)
    tiempos, estados, curvas = ryan.fotogramas_clave()
    pts = [enc.punto(ryan.esqueleto(e).marca("mano_b")) for e in estados]
    ts, cs = list(tiempos) + [dur], list(curvas) + [SUAVE]
    pts = pts + [pts[-1]]
    # el palo sigue a la mano: apoyado abajo al principio, tendido hacia Jack después
    giros = [f(min(1, max(0, (t - 0.5) / 0.8)) * 76 + 8) for t in ts]
    kt = ";".join(f"{v / dur:.4f}" for v in ts)
    comun = f'dur="{f(dur)}s" fill="freeze" calcMode="spline" keyTimes="{kt}" keySplines="{";".join(cs)}"'
    palo = (f'<g><animateTransform attributeName="transform" type="translate" {comun} values="{";".join(f"{f(x)} {f(y)}" for x, y in pts)}"/>'
            f'<g><animateTransform attributeName="transform" type="rotate" {comun} values="{";".join(giros)}"/>'
            f'{palo_golf(290)}</g></g>')
    mano = enc.punto(ryan.esqueleto().marca("mano_b"))
    jack = Actor(JACK, POSES["de_pie"].con(cabeza_giro=4), Vista(giro=152), "miedo", borde="#ffd27a", luz=1,
                 penumbra=0.12, claves=[(1.6, {}), (2.4, {"pose": POSES["de_pie"].con(cabeza_giro=12, cabeza_baja=10)})])
    enc_j = Encuadre(215, 1650, 1.08)
    return Plano(uid, dur, escena, actores=[(ryan, enc), (palo, None), (jack, enc_j)],
                 delante=bocadillo(512, 335, 1.2, (660, 520), 60), vineta=0.68, foco=(560, 700), t_foto=2.15)


def S021():
    """El palo cae al suelo, fundido; Jack mira a cámara con los hilos rotos."""
    uid, dur = "S021", DUR["S021"]
    corte = 2.0
    suelo = (mar(uid + "s", "#05070d", "#0c1a22", "#1a1410") + r(X0, 880, X1 - X0, H, "#24161a", 8)
             + "".join(p_(f"M {512 + (x - 512) * 0.35} 880 L {x} 1650", borde=6, color="#120a0e") for x in range(-500, 1600, 170))
             + p_("M 380 -50 L 130 1120 H 894 L 644 -50 Z", "#ffe6a8", op=0.14)
             + f'<ellipse cx="512" cy="1050" rx="390" ry="100" fill="#ffe6a8" opacity="0.2"/>')
    sombra = f'<ellipse cx="520" cy="1062" rx="250" ry="30" fill="#000" opacity="0.45"/>'
    cae = (f'<g transform="translate(330 990)"><g><animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" fill="freeze" '
           f'calcMode="spline" keyTimes="0;{0.55 / dur:.4f};{0.8 / dur:.4f};{1.05 / dur:.4f};1" '
           f'keySplines="0.55 0 0.85 0.4;0.16 1 0.3 1;0.55 0 0.85 0.4;0 0 1 1" values="0 -640;0 0;0 -70;0 0;0 0"/>'
           f'<g><animateTransform attributeName="transform" type="rotate" dur="{f(dur)}s" fill="freeze" calcMode="spline" '
           f'keyTimes="0;{0.55 / dur:.4f};{1.05 / dur:.4f};1" keySplines="0.45 0 0.55 1;0.16 1 0.3 1;0 0 1 1" '
           f'values="-20;-96;-90;-90"/>{g(palo_golf(360), "")}</g></g></g>')
    polvillo = "".join(aparece(se_va(f'<ellipse cx="{x}" cy="1065" rx="46" ry="14" fill="#d9c8a8"/>', 0.7 + i * 0.03, 0.5, 0.7), 0.55, 0.05)
                       for i, x in enumerate((300, 420, 660, 730)))
    golpe = se_va(suelo + sombra + cae + polvillo, corte - 0.25, 0.45)

    fondo = (mar(uid + "j", "#0f4a54", "#0a2030", "#03060c") + atm.brillo(uid, 512, 700, 560, 640, "#3fd8c8", 0.35)
             + burbujas(211, 22, op=0.45))
    base = POSES["de_pie"].con(brazo_b=((30, 46), (198, 32)), mano_b="abierta", cabeza_baja=16)
    jack = Actor(JACK, base, Vista(giro=-6), "tristeza", (0, 0.6), borde="#6ff0d8", luz=-1, parpadeos=(3.3,),
                 claves=[(corte, {}), (corte + 0.8, {"pose": base.con(cabeza_baja=2), "expresion": "determinacion",
                                                       "mirada": (0, 0)})])
    enc = encuadrar("primer", jack.esqueleto(), x=460, ajuste=0.74, dy=390)
    esq = jack.esqueleto()
    codo = esq.xy(esq.brazos3["b"][1])
    mx, my = enc.punto(lerp(codo, esq.marca("mano_b"), 0.82))
    hilo_roto = (p_(f"M {mx} {my} q 70 40 46 130 q -16 60 30 100", borde=10) + p_(f"M {mx} {my} q 70 40 46 130 q -16 60 30 100", borde=4, color="#fff2cc")
                 + p_("M 830 -80 q -20 240 10 420 q 14 70 -24 120", borde=10) + p_("M 830 -80 q -20 240 10 420 q 14 70 -24 120", borde=4, color="#fff2cc")
                 + circ(mx, my, 24, "none", 0) + f'<circle cx="{f(mx)}" cy="{f(my)}" r="30" fill="none" stroke="#fff2cc" stroke-width="7"/>')
    retrato = aparece(fondo + vivo(uid + "j", jack, enc, dur) + hilo_roto, corte, 0.5)
    negro = f'<rect width="{W}" height="{H}" fill="#02040a" opacity="0">' \
            f'<animate attributeName="opacity" begin="{f(corte - 0.5)}s" dur="1s" keyTimes="0;0.5;1" values="0;1;0" fill="freeze"/></rect>'
    final = negro + aparece(rotulo("¿Y TÚ?", 340, 130, t=corte + 0.7), corte + 0.7, 0.1)
    return Plano(uid, dur, esc.Capas(golpe, "", ""), actores=[(retrato, None)], rotulos=[final],
                 camara=0, vineta=0.75, foco=(512, 700), t_foto=3.9)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ================================================================ hojas de reparto

def _lamina(cuerpo, color, sombras):
    suelos = "".join(f'<ellipse cx="{x}" cy="1310" rx="{rx}" ry="30" fill="#05040f" opacity="0.18"/>' for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{color}"/>{suelos}{cuerpo}</svg>')


def hoja_personaje(nombre):
    pie = POSES["de_pie"]
    uid = "hoja" + nombre
    fondo, uno = "#e6e8ec", ((512, 250),)
    if nombre == "splicer":
        cuerpo = (fijo(SPLICER, pie, 290, 1300, 1.1, uid + "a", 10, "furia")
                  + fijo(SPLICER2, pie, 735, 1300, 1.1, uid + "b", -10, "feliz"))
        return _lamina(cuerpo, fondo, ((290, 190), (735, 190)))
    if nombre == "jack":
        pose = pie.con(brazo_a=((30, 20), (150, 30)), brazo_b=((30, 20), (150, 30)), mano_a="puno", mano_b="puno")
        return _lamina(fijo(JACK, pose, 512, 1300, 1.4, uid, 0, "determinacion"), fondo, uno)
    if nombre == "ryan":
        e = rig.Esqueleto(RYAN, pie.con(brazo_b=((22, 10), (16, 26)), mano_b="puno"), Vista(giro=-8))
        mx, my = e.marca("mano_b")
        cuerpo = (fijo(RYAN, e.pose, 450, 1300, 1.4, uid, -8, "desprecio")
                  + en(450 + mx * 1.4, 1300 + my * 1.4, palo_golf(int(-my * 1.4) - 40)))
        return _lamina(cuerpo, fondo, uno)
    p, giro, expr = {"atlas": (ATLAS, 8, "feliz"), "fontaine": (FONTAINE, -8, "desprecio")}[nombre]
    return _lamina(fijo(p, pie, 512, 1300, 1.4, uid, giro, expr), fondo, uno)


HOJAS = ("jack", "ryan", "atlas", "fontaine", "splicer")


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
