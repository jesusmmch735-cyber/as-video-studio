"""
«GTA Vice City: la historia de Tommy Vercetti»: los 21 planos y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/tommy.py              # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/tommy.py S003 lance   # solo esos

Salida: data/ilustraciones/gta_vice_city_la_historia_de_tommy_vercetti/
"""
import json
import math
import os
import random
import sys
import tempfile
from pathlib import Path

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(AQUI)))

from v2 import atmosfera as atm, cara, detalle, escenarios, render, rig  # noqa: E402
from v2.atmosfera import brillo, humo, niebla, polvo  # noqa: E402
from v2.base import N, G, TINTA, W, H, f, ciclo, transforma, oscuro, claro, lerp, escribir  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo, FUENTE  # noqa: E402

RAIZ = Path(AQUI).parents[3]
NOMBRE = "gta_vice_city_la_historia_de_tommy_vercetti"
TANDA = RAIZ / "data" / "tandas" / "2026-12-28" / NOMBRE
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads((TANDA / "planos.json").read_text("utf-8"))["planos"]}

ROSA, AZUL, NARANJA = "#ff4fa3", "#35d6f0", "#ff9a4a"


# ============================================================ ropa y rasgos
# La librería no trae camisa hawaiana, bigote, cadenas ni raya diplomática:
# se pintan encima de lo suyo, solo en este proceso. Cada forma existe en todas
# las poses (lo oculto va con opacidad 0) para que SMIL pueda interpolar.

_torso_base, _brazo_base, _accesorios_base = rig._torso, rig._brazo, cara._accesorios


def _flor(x, y, r, color, vis, o):
    petalos = [N("circle", cx=x + r * math.cos(i * 1.2566), cy=y + r * math.sin(i * 1.2566), r=r * 0.72,
                 fill=color, opacity=vis) for i in range(5)]
    return G(*petalos, N("circle", cx=x, cy=y, r=r * 0.5, fill="#ffd23b", opacity=vis))


def _torso(esq, uid, o, luz):
    base = _torso_base(esq, uid, o, luz)
    p, ac = esq.p, esq.p.accesorios
    extra = []
    if "hawaiana" in ac:
        for i, (h, lat) in enumerate(((150, -0.95), (168, 0.95), (112, -0.45), (100, 0.6), (62, -1.05),
                                      (52, 0.2), (26, 1.0), (14, -0.5), (90, 1.45), (110, -1.5),
                                      (2, 0.55), (128, 0.25), (150, 2.6), (120, -2.75), (90, 2.9), (56, -2.4),
                                      (40, 2.5), (10, -3.0))):
            (x, y), v = rig._punto_torso(esq, h, lat)
            (hx, hy), _ = rig._punto_torso(esq, h - 16, lat + 0.22)
            extra.append(N("path", d=f"M {f(x)} {f(y)} Q {f((x + hx) / 2 + 12)} {f((y + hy) / 2)} {f(hx)} {f(hy + 8)} "
                                     f"Q {f((x + hx) / 2 - 8)} {f((y + hy) / 2 + 6)} {f(x)} {f(y)} Z",
                           fill="#1f9e86", opacity=v))
            extra.append(_flor(x, y, 8.5, ("#fdf8ee", "#ff7fb6", "#fdf8ee")[i % 3], v, o))
        extra += [rig._forma(esq, [(198, -0.55), (146, 0), (198, 0.55), (190, 0)], p.piel, o),
                  rig._forma(esq, [(200, -0.55), (146, -0.02), (134, -0.3), (172, -0.82)], claro(p.color, 0.22), o),
                  rig._forma(esq, [(200, 0.55), (146, 0.02), (134, 0.3), (172, 0.82)], claro(p.color, 0.22), o),
                  rig._trazo(esq, [(140, 0), (70, 0.01), (-6, 0)], TINTA, o * 0.6)]
    if "abierta" in ac:       # camisa desabrochada hasta medio pecho
        extra += [rig._forma(esq, [(196, -0.6), (84, 0), (196, 0.6), (188, 0)], p.piel, o),
                  rig._trazo(esq, [(140, -0.45), (126, -0.1), (132, 0)], oscuro(p.piel, 0.3), o * 0.7),
                  rig._trazo(esq, [(132, 0), (126, 0.1), (140, 0.45)], oscuro(p.piel, 0.3), o * 0.7)]
    if "oro" in ac:
        for h, ancho in ((150, 9), (118, 7), (90, 8)):
            extra.append(rig._trazo(esq, [(190, -0.45), (h, 0), (190, 0.45)], TINTA, ancho + 4))
            extra.append(rig._trazo(esq, [(190, -0.45), (h, 0), (190, 0.45)], "#f3c84e", ancho))
        (x, y), v = rig._punto_torso(esq, 88, 0.0, 1.03)
        extra.append(N("circle", cx=x, cy=y, r=14, fill="#f3c84e", stroke=TINTA, stroke_width=o * 0.6, opacity=v))
    if "rayas" in ac:
        for lat in (-1.25, -0.95, -0.66, 0.66, 0.95, 1.25):
            extra.append(rig._trazo(esq, [(150, lat), (70, lat), (-20, lat)], "#6d7090", 2.6))
    if "panuelo" in ac:
        extra.append(rig._forma(esq, [(128, 0.62), (146, 0.72), (132, 0.82), (146, 0.92), (126, 0.98)],
                                "#d8343f" if "rayas" in ac else "#35c6d8", o))
    return G(base, G(*extra, clip_path=f"url(#{uid}t)"))


def _brazo(esq, n, o, luz):
    base = _brazo_base(esq, n, o, luz)
    if "hawaiana" not in esq.p.accesorios:
        return base
    h, c = (esq.proy(q) for q in esq.brazos3[n][:2])
    flores = [_flor(*lerp((h[0], h[1]), (c[0], c[1]), t), 7.5, col, 1, o)
              for t, col in ((0.16, "#fdf8ee"), (0.4, "#ff7fb6"))]
    return G(base, *flores)


def _accesorios(p, psi, o):
    hijos = [_accesorios_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    frente = 1 if math.cos(psi) > 0.2 else 0
    x = 80 * s
    if "bigote" in ac:
        hijos.append(N("path", d=f"M {f(x)} 38 C {f(x + 22)} 30 {f(x + 40)} 44 {f(x + 50)} 64 C {f(x + 30)} 52 "
                                 f"{f(x + 14)} 52 {f(x)} 48 C {f(x - 14)} 52 {f(x - 30)} 52 {f(x - 50)} 64 "
                                 f"C {f(x - 40)} 44 {f(x - 22)} 30 {f(x)} 38 Z", fill=p.pelo[1], stroke=TINTA,
                       stroke_width=o * 0.6, opacity=frente))
    if "mayor" in ac:
        arruga = oscuro(p.piel, 0.34)
        hijos.append(N("path", d=f"M {f(x - 40)} -62 Q {f(x)} -70 {f(x + 40)} -62 M {f(x - 26)} 34 Q {f(x - 42)} 46 "
                                 f"{f(x - 44)} 66 M {f(x + 26)} 34 Q {f(x + 42)} 46 {f(x + 44)} 66 "
                                 f"M {f(x - 66)} 12 l 14 8 M {f(x + 66)} 12 l -14 8",
                       fill="none", stroke=arruga, stroke_width=o * 0.6, stroke_linecap="round", opacity=frente))
    return G(*hijos)


rig._torso, rig._brazo, cara._accesorios = _torso, _brazo, _accesorios


# ================================================================== reparto

TOMMY = Personaje("tommy", piel="#e8b28a", pelo=("engominado", "#6e4224"), ojos="#3f6a5a", superior="camiseta",
                  color="#2469cf", pantalon="#5b82b8", zapatos="#f0ece0", mandibula="cuadrada",
                  corpulencia=1.08, barba="sombra", accesorios=("hawaiana",))
SONNY = Personaje("sonny", piel="#dfb094", pelo=("engominado", "#aeadb4"), ojos="#3b2c24", superior="traje",
                  color="#2a2c42", interior="#f1ead8", corbata="#8f1f2e", pantalon="#242538",
                  zapatos="#0f0f16", mandibula="redonda", corpulencia=1.2,
                  accesorios=("mayor", "rayas", "panuelo"))
KEN = Personaje("ken", piel="#f0c6a8", pelo=("rizos", "#7a4a24"), ojos="#4a3a2c", superior="traje",
                color="#dcc595", interior="#eaf2fb", corbata="#35a3b8", pantalon="#cdb484",
                zapatos="#6b3f22", mandibula="fina", corpulencia=0.9, accesorios=("gafas",))
LANCE = Personaje("lance", piel="#9c6440", pelo=("corto", "#17100e"), ojos="#2a1a12", superior="abrigo",
                  color="#f3f0e6", interior="#2fb7c4", pantalon="#e9e5d8", zapatos="#f6f3ea",
                  mandibula="cuadrada", corpulencia=1.02, accesorios=("gafas_sol", "abierta"))
DIAZ = Personaje("diaz", piel="#c68a5e", pelo=("melena", "#1c1310"), ojos="#2a1a12", superior="camisa",
                 color="#b3245c", interior="#c68a5e", pantalon="#efe6cf", zapatos="#3b2416",
                 mandibula="redonda", corpulencia=1.14, barba="sombra",
                 accesorios=("bigote", "abierta", "oro"))
REPARTO = {"tommy": TOMMY, "sonny": SONNY, "ken": KEN, "lance": LANCE, "diaz": DIAZ}

PRESO = TOMMY.con(superior="camiseta", color="#e8742a", pantalon="#d8661f", zapatos="#2a2018", accesorios=())
MATON = Personaje("maton", piel="#d49c74", pelo=("rapado", "#17110f"), superior="traje", color="#1b1c26",
                  corbata="#101018", interior="#e8e4da", pantalon="#191a22", zapatos="#0c0c12",
                  mandibula="cuadrada", corpulencia=1.18, accesorios=("gafas_sol",))


# ============================================================ piezas propias

def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return escenarios._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return escenarios._rect(x, y, w, h, fill, borde, rx, extra, op)


def _c(x, y, r, fill, borde=0, extra="", op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def _t(x, y, texto, tam, color="#ffffff", borde=0, ancla="middle"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="{FUENTE}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}>{texto}</text>')


def _lienzo(uid, *colores):
    paradas = [(i / (len(colores) - 1), c) for i, c in enumerate(colores)]
    return escenarios._grad(f"{uid}bg", paradas) + _r(-160, -160, W + 320, H + 320, f"url(#{uid}bg)")


def _op(t, largo, dur, de=0, a=1):
    k0 = max(0.0, t / dur)
    k1 = min(1.0, (t + largo) / dur)
    return (f'<animate attributeName="opacity" dur="{f(dur)}s" fill="freeze" calcMode="spline" '
            f'keyTimes="0;{k0:.4f};{k1:.4f};1" keySplines="0.45 0 0.55 1;0.16 1 0.3 1;0.45 0 0.55 1" '
            f'values="{de};{de};{a};{a}"/>')


def _entra(t, dx, dy, dur, largo=0.45):
    """Entrada que desplaza y aparece."""
    return (transforma("translate", [0, t, t + largo], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, "0.16 1 0.3 1")
            + _op(t, largo * 0.5, dur))


def _sale(t, dx, dy, dur, largo=0.5):
    """Salida que acelera y se desvanece."""
    return (transforma("translate", [0, t, t + largo], ["0 0", "0 0", f"{dx} {dy}"], dur, "0.55 0 0.85 0.4")
            + _op(t + largo * 0.3, largo * 0.7, dur, 1, 0))


def _destello(t, dur, color="#fff0c0", fuerza=0.7):
    k = [0, t / dur, (t + 0.09) / dur, (t + 0.3) / dur, 1]
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'dur="{f(dur)}s" fill="freeze" keyTimes="{";".join(f"{x:.4f}" for x in k)}" '
            f'values="0;0;{fuerza};0;0"/></rect>')


def fogonazo(uid, x, y, r, tiempos, dur, giro=0):
    """Destellos de disparo: se encienden un instante en cada `tiempos`."""
    pts = []
    for i in range(14):
        a = math.radians(giro + i * 360 / 14)
        k = r if i % 2 == 0 else r * 0.38
        pts.append(f"{f(x + k * math.cos(a))} {f(y + k * math.sin(a))}")
    kt, vs = [0.0], ["0"]
    for t in tiempos:
        if t + 0.12 >= dur:
            continue
        kt += [t / dur, (t + 0.12) / dur]
        vs += ["1", "0"]
    return (f'<g opacity="0"><animate attributeName="opacity" dur="{f(dur)}s" fill="freeze" calcMode="discrete" '
            f'keyTimes="{";".join(f"{k:.4f}" for k in kt)}" values="{";".join(vs)}"/>'
            + brillo(uid, x, y, r * 2.6, r * 2.2, "#ffd36a", 0.9)
            + _p("M " + " L ".join(pts) + " Z", "#fff2b0", 5, "#ff9a2e") + "</g>")


def palmera(x, y, alto, giro=1, color="#1d0f33", tronco="#2a1638", fase=0.0, escala=1.0):
    """Palmera a contraluz; (x, y) es el pie del tronco."""
    tx, ty = x + giro * alto * 0.16, y - alto
    hojas = ""
    for dx, dy in ((-190, 60), (-160, -50), (-50, -120), (90, -110), (180, -30), (170, 80), (-90, 100)):
        hojas += _p(f"M 0 0 Q {dx * 0.45} {dy - 70} {dx} {dy} Q {dx * 0.5} {dy - 20} 0 22 Z", color, 4, color)
    return (_p(f"M {x} {y} Q {x - giro * 6} {y - alto * 0.55} {tx} {ty}", borde=26 * escala, color=tronco)
            + f'<g transform="translate({f(tx)} {f(ty)}) scale({f(escala)})"><g>'
            + ciclo("rotate", [-4, 4, -4], 2.6, fase) + hojas + _c(-10, 14, 16, tronco) + _c(16, 16, 16, tronco)
            + "</g></g>")


def sol_retro(uid, x, y, r):
    """El sol a rayas de los ochenta."""
    cid = f"{uid}sol"
    cortes = "".join(f"M {x - r} {y - r} h {2 * r} v {r * 1.05} h {-2 * r} Z " if i == 0 else
                     f"M {x - r} {f(y + r * (0.11 + (i - 1) * 0.2))} h {2 * r} v {f(r * (0.15 - i * 0.015))} "
                     f"h {-2 * r} Z " for i in range(6))
    return (brillo(uid, x, y, r * 2.3, r * 2.0, "#ffb35a", 0.75)
            + f'<defs><clipPath id="{cid}"><path d="{cortes}"/></clipPath>'
              f'<linearGradient id="{cid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe47a"/>'
              f'<stop offset="1" stop-color="#ff4f86"/></linearGradient></defs>'
              f'<g clip-path="url(#{cid})"><circle cx="{x}" cy="{y}" r="{r}" fill="url(#{cid}g)"/></g>')


def neon(uid, x, y, texto, tam, color, ancho=None, parpadeo=2.3):
    """Letrero de neón: halo, tubo de color y corazón blanco."""
    largo = f' textLength="{ancho}" lengthAdjust="spacingAndGlyphs"' if ancho else ""
    w = ancho or tam * 0.72 * len(texto)
    base = (f'x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{FUENTE}" font-weight="900" '
            f'font-size="{tam}"{largo} fill="none"')
    return (brillo(uid, x, y - tam * 0.35, w * 0.7, tam * 1.3, color, 0.55)
            + f'<g><text {base} stroke="{TINTA}" stroke-width="{tam * 0.22:.0f}">{texto}</text>'
              f'<text {base} stroke="{color}" stroke-width="{tam * 0.13:.0f}">{texto}</text>'
              f'<text {base} stroke="#ffffff" stroke-width="{tam * 0.035:.0f}">{texto}</text>'
              f'<animate attributeName="opacity" dur="{f(parpadeo)}s" repeatCount="indefinite" calcMode="discrete" '
              'keyTimes="0;0.6;0.63;0.67;0.7" values="1;0.45;1;0.7;1"/></g>')


def ciudad(uid, hz, semilla, alto=(140, 360), neones=True):
    """Hoteles art déco a contraluz con filetes de neón."""
    out = [escenarios.edificios(hz - 10, semilla, alto[0], alto[1], "#5a2f7a", "#ffc8f0", 0.22, parpadean=3),
           escenarios.edificios(hz, semilla + 4, 60, int(alto[1] * 0.55), "#2b1650", "#9ff0ff", 0.3, ancho=(90, 160))]
    if neones:
        rnd = random.Random(semilla)
        for i, x in enumerate(range(-60, 1100, 190)):
            y = hz - rnd.randint(40, 120)
            col = ROSA if i % 2 else AZUL
            d = f"M {x} {y} h 120 M {x + 14} {y + 18} h 92"
            out.append(_p(d, borde=13, color=col, op=0.35) + _p(d, borde=5, color=col))
    return "".join(out)


def atardecer(uid, hz, semilla=9, sol=True, alto=(140, 360)):
    f_ = [_lienzo(uid, "#2c1660", "#8a2b86", "#ff5f7e", "#ffab5c")]
    if sol:
        f_.append(sol_retro(uid, 512, hz - 250, 190))
    return "".join(f_) + ciudad(uid, hz, semilla, alto)


def coche(x, y, color, escala=1.0, gira=True, faros=True):
    """Cupé ochentero de perfil, morro a la derecha; (x, y) es el suelo bajo su centro."""
    def rueda(cx):
        radios = (f'<g transform="translate({cx} -60)"><g>'
                  + (ciclo("rotate", [0, 180, 360], 0.6, curvas="0.3 0.3 0.7 0.7") if gira else "")
                  + _p("M -28 0 H 28 M 0 -28 V 28", borde=8) + "</g></g>")
        return _c(cx, -60, 64, "#14121e", 8) + _c(cx, -60, 32, "#d8dcea", 6) + radios

    cuerpo = ("M -370 -60 L -374 -150 Q -370 -168 -340 -170 L -160 -180 L -70 -262 Q -60 -270 -40 -270 L 90 -270 "
              "Q 110 -268 122 -254 L 190 -180 L 350 -154 Q 384 -146 382 -112 L 374 -58 Z")
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(escala)})">'
            + '<ellipse cx="0" cy="4" rx="400" ry="26" fill="#05040f" opacity="0.45"/>'
            + _p(cuerpo, color, 9)
            + _p("M -138 -182 L -62 -248 H 4 V -182 Z M 24 -182 V -248 H 98 L 160 -182 Z", "#2a2f5c", 7)
            + _p("M -360 -122 H 374", borde=9, color=claro(color, 0.45))
            + _p("M 14 -180 V -64", borde=5)
            + _r(336, -140, 40, 22, "#fff2b0", 5, 8) + _r(-372, -146, 28, 30, "#ff3a5c", 5, 6)
            + (_p("M 378 -130 L 640 -190 L 640 -50 Z", "#fff2b0", op=0.18) if faros else "")
            + rueda(-232) + rueda(228) + "</g>")


def arma(enc, esq, mano="mano_b", escala=1.0, giro=None):
    """Pistola grande apoyada en una mano del actor, apuntando donde el antebrazo."""
    lado = mano[-1]
    codo = enc.punto(esq.xy(esq.brazos3[lado][1]))
    m = enc.punto(esq.marca(mano))
    ang = math.degrees(math.atan2(m[1] - codo[1], m[0] - codo[0])) if giro is None else giro
    esp = -1 if abs(ang) > 90 else 1
    s = enc.s * escala
    return (f'<g transform="translate({f(m[0])} {f(m[1])}) rotate({f(ang)}) scale({f(s)} {f(s * esp)})">'
            + _p("M -10 -30 H 118 V 0 H 40 L 30 8 L 18 44 L -12 40 L 0 -2 L -10 -6 Z", "#4a5068", 6)
            + _r(4, -26, 108, 8, "#aab2cc") + "</g>")


def silueta_hombre(x, y, s, color="#140a1e", sombrero=False, espejo=1, brazo=False):
    out = (_p("M -34 0 L -24 -140 L 24 -140 L 34 0 L 12 0 L 0 -100 L -12 0 Z", color, 4)
           + _p("M -40 -130 Q -52 -250 0 -256 Q 52 -250 40 -130 Z", color, 4) + _c(0, -290, 36, color, 4))
    if sombrero:
        out += _p("M -44 -298 Q 0 -356 44 -298 Z", color, 4)
    if brazo:
        out += _p("M 24 -220 L 100 -226", borde=24, color=color) + _p("M 90 -226 h 46 M 96 -222 v 16", borde=10)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s * espejo)} {f(s)})">{out}</g>'


def maletin(x, y, contenido="", s=1.0, giro=0):
    """Maletín visto de frente. `contenido`: "" cerrado, "dinero" o "polvo" abierto."""
    g = f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">'
    if not contenido:
        return (g + _p("M -44 -70 v -26 q 0 -18 18 -18 h 52 q 18 0 18 18 v 26", borde=16)
                + _r(-130, -74, 260, 164, "#8a5230", 8, 18) + _p("M -130 -20 H 130", borde=6)
                + _r(-70, -34, 26, 30, "#f3c84e", 5, 4) + _r(44, -34, 26, 30, "#f3c84e", 5, 4) + "</g>")
    dentro = ""
    for i in range(3):
        for j in range(2):
            x0, y0 = -138 + i * 94, -58 + j * 62
            if contenido == "dinero":
                dentro += (_r(x0, y0, 88, 54, "#8fc47a", 5, 6) + _c(x0 + 44, y0 + 27, 15, "#cde8b8", 4)
                           + _r(x0 + 62, y0, 14, 54, "#f0e6c8", 3))
            else:
                dentro += (_r(x0, y0, 88, 54, "#f2f4fa", 5, 10) + _p(f"M {x0 + 30} {y0} v 54", borde=9, color="#c9a46a"))
    return (g + _r(-160, -200, 320, 126, "#7a4628", 8, 16) + _r(-144, -186, 288, 100, "#c98a52", 5, 10)
            + _r(-160, -78, 320, 156, "#8a5230", 8, 16) + _r(-146, -66, 292, 132, "#3a2418") + dentro + "</g>")


def foto_papel(uid, p, x, y, w, h, giro, pie="", expr="neutral", fondo="#c9b48a", gris=False, extra=""):
    """Fotografía en papel de un personaje, con su misma cabeza."""
    cab = escribir([cara.cabeza(p, 0.1, expr, (0, 0), f"{uid}av", 5, -1)])
    atras = escribir([cara.pelo_detras(p, 0.1)])
    k = w / 300
    alto = h - (64 * k if pie else 24 * k)
    cid = f"{uid}fc"
    filtro = (f'<filter id="{uid}sep" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="'
              '0.45 0.45 0.1 0 0.04  0.36 0.45 0.1 0 0.02  0.28 0.36 0.1 0 0  0 0 0 1 0"/></filter>') if gris else ""
    camisa = (_p("M -150 260 Q -140 120 -50 104 L 50 104 Q 140 120 150 260 Z", p.color, 8)
              + _p("M -34 106 L 0 176 L 34 106 Z", p.interior if p.interior != "#e8e4da" else p.piel, 6))
    dentro = (_r(-w / 2 + 14 * k, -h / 2 + 14 * k, w - 28 * k, alto - 14 * k, fondo)
              + f'<g transform="translate(0 {f(-h / 2 + alto * 0.5)}) scale({f(k * 0.82)})">{camisa}{atras}{cab}</g>')
    nom = _t(0, h / 2 - 18 * k, pie, 38 * k, TINTA) if pie else ""
    filtrado = f' filter="url(#{uid}sep)"' if gris else ""
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)})">'
            + _r(-w / 2 + 12, -h / 2 + 16, w, h, "#05040f", op=0.4) + _r(-w / 2, -h / 2, w, h, "#f4efe2", 7, 6)
            + f'<defs>{filtro}<clipPath id="{cid}"><rect x="{f(-w / 2 + 14 * k)}" y="{f(-h / 2 + 14 * k)}" '
              f'width="{f(w - 28 * k)}" height="{f(alto - 14 * k)}"/></clipPath></defs>'
            + f'<g{filtrado}><g clip-path="url(#{cid})">{dentro}</g></g>' + nom + extra + "</g>")


def chincheta(x, y):
    return _c(x, y, 17, "#d8343f", 6) + _c(x - 5, y - 5, 5, "#ff9a9a")


def interior_mansion(uid, noche=False):
    """Vestíbulo de mármol con la escalera imperial."""
    pared = ("#3a2458", "#8a4a86") if noche else ("#c9587e", "#ffb084")
    out = [_lienzo(uid, *pared)]
    for x in (-60, 830):
        d = f"M {x} 700 V 330 Q {x + 127} 170 {x + 254} 330 V 700 Z"
        cid = f"{uid}arco{x + 60}"
        out.append(f'<defs><clipPath id="{cid}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{cid})">'
                   + _r(x, 170, 254, 540, "#2c1a5e" if noche else "#ff8a7a")
                   + palmera(x + 90, 720, 300, 1, escala=0.55, fase=x % 3) + "</g>" + _p(d, "none", 12, "#f4e6d0"))
    out.append(_r(-160, 830, W + 320, 900, "#efe0d2", 8))
    for x in range(-900, 2000, 170):
        out.append(_p(f"M {f(512 + (x - 512) * 0.4)} 830 L {f(512 + (x - 512) * 1.5)} 1600", borde=4, color="#c3a9b4"))
    for i, y in enumerate((900, 1010, 1160, 1350)):
        out.append(_p(f"M -160 {y} H 1200", borde=4, color="#c3a9b4"))
    medio = []
    # escalera
    for i in range(11):
        y = 870 - i * 34
        a = 290 - i * 13
        medio.append(_r(512 - a, y, 2 * a, 36, "#f7ead8", 6, 4))
        medio.append(_r(512 - a * 0.52, y, a * 1.04, 36, "#c42a58" if i % 2 else "#a81f4a"))
    medio.append(_r(120, 500, 784, 34, "#f7ead8", 8, 8))
    for x in range(140, 900, 52):
        medio.append(_p(f"M {x} 500 v -64", borde=12, color="#f3c84e"))
    medio.append(_p("M 120 434 H 904", borde=18) + _p("M 120 434 H 904", borde=9, color="#f3c84e"))
    for s in (-1, 1):
        medio.append(_p(f"M {512 + s * 300} 870 L {512 + s * 160} 500", borde=26)
                     + _p(f"M {512 + s * 300} 870 L {512 + s * 160} 500", borde=14, color="#f3c84e")
                     + _c(512 + s * 304, 858, 26, "#f3c84e", 7))
        x = 512 + s * 420
        medio.append(_r(x - 34, 200, 68, 700, "#f7ead8", 8) + _r(x - 52, 190, 104, 40, "#f3c84e", 7, 6)
                     + _r(x - 52, 880, 104, 40, "#f3c84e", 7, 6))
    return escenarios.Capas("".join(out), "".join(medio), "")


def fachada_mansion(uid, hz=880):
    out = [_lienzo(uid, "#1d1250", "#62277e", "#ff5f7e", "#ffb060"), sol_retro(uid, 512, hz - 430, 175)]
    m = [_r(150, hz - 320, 724, 320, "#f6dcd0", 8), _r(330, hz - 420, 364, 100, "#f6dcd0", 8),
         _p(f"M 300 {hz - 420} L 512 {hz - 540} L 724 {hz - 420} Z", "#e0617a", 8),
         _p(f"M 120 {hz - 320} H 330 L 330 {hz - 372} H 160 Z M 694 {hz - 320} H 904 L 864 {hz - 372} H 694 Z",
            "#e0617a", 8)]
    for x in (190, 286, 682, 778):
        m.append(_r(x, hz - 268, 56, 90, "#ffd77a", 6, 26))
        m.append(_r(x, hz - 138, 56, 90, "#ffd77a", 6, 26))
    for x in (380, 484, 588):
        m.append(_r(x, hz - 390, 56, 56, "#9ff0ff", 6, 26))
    m.append(_r(452, hz - 180, 120, 180, "#5a2a4a", 8, 56))
    for x in (356, 430, 594, 668):
        m.append(_r(x - 12, hz - 320, 24, 320, "#ffffff", 6))
    m.append(_p(f"M 120 {hz - 18} H 904", borde=8, color=ROSA))
    m.append(_r(-160, hz, W + 320, H - hz + 200, "#3b2b5e", 8))
    m.append(_p(f"M 430 {hz} H 594 L 760 1600 H 264 Z", "#5a4478", 6))
    for x, g, a in ((80, -1, 520), (952, 1, 560)):
        m.append(palmera(x, hz + 80, a, g, fase=x % 2))
    return escenarios.Capas("".join(out), "".join(m), "")


def suelo_calle(y, color="#3a2458"):
    out = [_r(-160, y, W + 320, H - y + 200, color, 8)]
    for x in range(-500, 1600, 210):
        out.append(_p(f"M {f(512 + (x - 512) * 0.5)} {y} L {f(512 + (x - 512) * 1.6)} 1600", borde=4,
                      color=oscuro(color, 0.3)))
    return "".join(out)


# =================================================================== planos

def S001():
    """Gancho: Tommy aprieta los dientes; jefe y socio asoman a su espalda."""
    uid, dur = "S001", DUR["S001"]
    f_ = atardecer(uid, 900, 9, sol=False) + _r(-160, -160, W + 320, H + 320, "#12062a", op=0.35)
    f_ += palmera(30, 1000, 640, 1) + palmera(1000, 1000, 600, -1, fase=1)
    atras = []
    for p, x, giro, borde, t, dx, expr in ((SONNY, 262, 22, ROSA, 0.45, -300, "desprecio"),
                                           (LANCE, 762, -22, AZUL, 0.75, 300, "desprecio")):
        a = Actor(p, POSES["brazos_cruzados"].con(cabeza_baja=10), Vista(giro=giro, picado=-8), expr, borde=borde,
                  luz=1 if x < 512 else -1, penumbra=0.45, parpadeos=(), fase=t)
        atras.append((a, Encuadre(x, 1210, 0.99), _entra(t, dx, 0, dur, 0.5)))
    base = POSES["decidido"].con(cabeza_baja=2)
    t = Actor(TOMMY, base, Vista(giro=0), "neutral", borde="#ffd27a", luz=1, parpadeos=(0.15,),
              claves=[(0.25, {}), (0.75, {"pose": base.con(cabeza_baja=12), "expresion": "furia"}), (1.9, {}),
                      (2.5, {"pose": base.con(cabeza_baja=8, cabeza_ladeo=-5), "mirada": (-0.8, 0.0)}), (2.9, {}),
                      (3.3, {"pose": base.con(cabeza_baja=12), "mirada": (0.0, 0.0)})])
    enc = Encuadre(512, 1700, 1.42)
    mover = transforma("translate", [0, 0.45, dur], ["0 40", "0 0", "0 -18"], dur, "0.16 1 0.3 1")
    return Plano(uid, dur, escenarios.Capas(f_, "", ""), actores=atras + [(t, enc)], mover=mover,
                 atmosfera=polvo(1, 30, "#ffd0f0", 250, 1150, 0.7) + _destello(0.45, dur, ROSA, 0.45),
                 rotulos=[rotulo("TOMMY VERCETTI", 1115, 76, t=0.3)], vineta=0.66, foco=(512, 700), t_foto=1.6)


def S002():
    """General: se abre el portón de la prisión y sale Tommy."""
    uid, dur = "S002", DUR["S002"]
    f_ = [_lienzo(uid, "#3b4a8a", "#c46a8a", "#ffc27a"), brillo(uid, 512, 760, 560, 340, "#ffe39a", 0.9)]
    m = []
    for x0, x1 in ((-160, 270), (754, 1200)):
        m.append(_r(x0, 430, x1 - x0, 520, "#7d7a8c", 8))
        for y in range(490, 940, 74):
            m.append(_p(f"M {x0} {y} H {x1}", borde=4, color="#5d5a6e"))
        for x in range(x0, x1, 46):
            m.append(_p(f"M {x} 430 q 23 -52 46 0 M {x + 8} 402 l 30 16", borde=5, color="#24203a"))
    m += [_r(40, 250, 150, 190, "#55536a", 8), _r(20, 225, 190, 40, "#33304a", 8),
          _r(66, 290, 98, 70, "#ffd77a", 6), _p("M 165 340 L 420 1150 L 200 1150 Z", "#fff1c4", op=0.14)]
    m.append(_r(270, 470, 484, 480, "#ffdca0", 8))       # la luz de fuera
    for x0, dx in ((270, -238), (512, 238)):
        hoja = _r(x0, 470, 242, 480, "#4a4660", 8)
        hoja += "".join(_p(f"M {x} 470 V 950", borde=16, color="#24203a") for x in range(x0 + 40, x0 + 240, 54))
        m.append(f'<g>{transforma("translate", [0, 0.15, 1.5], ["0 0", "0 0", f"{dx} 0"], dur)}{hoja}</g>')
    m.append(_r(250, 420, 524, 60, "#33304a", 8) + _t(512, 463, "PENITENCIARÍA", 40, "#efe9da"))
    m.append(suelo_calle(940, "#6e5a70"))
    paso = POSES["caminar"].con(brazo_a=((10, 14), (8, 30)), brazo_b=((12, -8), (6, 6)), mano_b="puno", torso=3)
    quieto = POSES["de_pie"].con(cabeza_baja=-12, brazo_b=((12, 0), (6, 6)), mano_b="puno")
    t = Actor(TOMMY, paso, Vista(giro=14), "neutral", borde="#ffe2a0", luz=-1, parpadeos=(2.4,),
              claves=[(0.9, {}), (1.6, {"pose": quieto, "expresion": "determinacion", "mirada": (0.2, -0.5)})])
    enc = Encuadre(512, 1185, 0.82)
    bolsa = ""
    mano = enc.punto(t.esqueleto().marca("mano_b"))
    bolsa = (f'<g transform="translate({f(mano[0])} {f(mano[1])})">'
             + _p("M -8 0 q 8 -20 16 0", borde=9) + _r(-46, 0, 92, 70, "#6b5a3a", 7, 24) + "</g>")
    crece = (transforma("scale", [0, 0.1, 1.5], [0.8, 0.8, 1.0], dur, "0.45 0 0.3 1"))
    anda = (f'<animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;{1.6 / dur:.3f};1" keySplines="0.3 0.1 0.4 1;0 0 1 1" '
            'values="102 237;0 0;0 0"/>')
    actor = f'<g>{anda}<g>{crece}{Plano(uid + "t", dur)._actor(0, t, enc)}{bolsa}</g></g>'
    hojas = ""
    for i, ano in enumerate((1971, 1976, 1981, 1986)):
        ti = 0.35 + i * 0.3
        ultimo = ano == 1986
        hoja = (_r(-125, -92, 250, 184, "#efe9da", 8, 14) + _r(-125, -92, 250, 52, "#c8252e", 8, 14)
                + _p("M -66 -110 v 38 M 66 -110 v 38", borde=15) + _t(0, 58, str(ano), 78, TINTA))
        sale = "" if ultimo else _sale(ti, 420 + i * 60, -420, dur, 0.45)
        hojas = f'<g>{sale}<g transform="translate(752 312) rotate({(i % 3 - 1) * 5})">{hoja}</g></g>' + hojas
    return Plano(uid, dur, escenarios.Capas("".join(f_), "".join(m), ""), actores=[(actor, None)],
                 delante=hojas, atmosfera=polvo(2, 34, "#fff0c0", 300, 1200, 0.7), vineta=0.5,
                 foco=(512, 800), t_foto=2.7)


def S003():
    """Detalle cenital: la ficha policial y las once víctimas, tachadas una a una."""
    uid, dur = "S003", DUR["S003"]
    mesa = detalle.mesa(uid, "#4a2a3a")
    carpeta = (_r(130, 250, 764, 940, "#d9b26a", 9, 18) + _r(160, 214, 260, 60, "#d9b26a", 9, 12)
               + _r(165, 285, 694, 870, "#f3ecd8", 6, 8))
    ficha = foto_papel(f"{uid}tm", PRESO, 0, 0, 360, 420, -4, "VERCETTI", "determinacion", "#aab4bc", gris=True)
    barras = "".join(_p(f"M -150 {y} H 150", borde=4, color="#4a4a55") for y in (-130, -60, 10, 80))
    ficha = f'<g>{_entra(0.0, -90, -300, dur, 0.45)}<g transform="translate(372 530)">{ficha}</g></g>'
    anios = (f'<g transform="translate(712 500) rotate(6)">' + _t(0, 0, "15", 170, "#c8252e", 12)
             + _t(0, 82, "AÑOS", 62, "#c8252e", 8) + _r(-150, -160, 300, 270, "none", 0, 20)
             + f'<rect x="-150" y="-160" width="300" height="270" rx="30" fill="none" stroke="#c8252e" stroke-width="14"/></g>')
    anios = f'<g>{_op(0.35, 0.08, dur)}<g transform="translate(712 500)"><g>' \
            + transforma("scale", [0, 0.35, 0.6], [2.2, 2.2, 1], dur, "0.16 1 0.3 1") \
            + f'<g transform="translate(-712 -500)">{anios}</g></g></g></g>'
    caidos = ""
    for i in range(11):
        col, fila = (i % 6, 0) if i < 6 else (i - 6, 1)
        x = 224 + col * 115 + (57 if fila else 0)
        y = 860 + fila * 200
        tt = 0.55 + i * 0.13
        busto = (_r(-48, -82, 96, 164, "#cfc8b4", 6, 8) + _c(0, -30, 27, "#4a4458")
                 + _p("M -40 74 Q -38 6 0 4 Q 38 6 40 74 Z", "#4a4458"))
        cruz = _p("M -38 -62 L 38 62 M 38 -62 L -38 62", borde=19) + _p("M -38 -62 L 38 62 M 38 -62 L -38 62",
                                                                       borde=10, color="#e8313c")
        caidos += (f'<g transform="translate({x} {y}) rotate({(i * 7) % 9 - 4})">{busto}'
                   f'<g opacity="0">{_op(tt, 0.1, dur)}<g>{transforma("scale", [0, tt, tt + 0.2], [1.8, 1.8, 1], dur, "0.16 1 0.3 1")}'
                   f'{cruz}</g></g></g>')
    return Plano(uid, dur, escenarios.Capas(mesa, carpeta + caidos, ""), actores=[(ficha + anios, None)],
                 mover="", atmosfera=polvo(3, 16, "#ffe2a8", 300, 1150, 0.6), vineta=0.6, foco=(512, 700), t_foto=2.45)


def S004():
    """Contrapicado: Sonny, desde su despacho, lo manda al sur con un billete de avión."""
    uid, dur = "S004", DUR["S004"]
    escena = escenarios.oficina(uid, hz=950, paleta=dict(pared="#4a2a3a", mesa="#5a2a20", suelo="#241420"))
    quieto = POSES["de_pie"].con(brazo_a=((16, 14), (-20, 60)), mano_a="puno", cabeza_baja=12)
    manda = quieto.con(brazo_b=((46, 50), (64, 66)), mano_b="abierta", cabeza_baja=14, torso=7)
    s = Actor(SONNY, quieto, Vista(giro=-12, picado=-14), "desprecio", (0.0, 0.3), borde="#ff9a5a", luz=1,
              parpadeos=(0.35, 3.0), claves=[(0.45, {}), (1.1, {"pose": manda, "expresion": "determinacion"}),
                                             (2.2, {}), (2.7, {"pose": manda.con(cabeza_ladeo=-7, cabeza_baja=16),
                                                               "expresion": "desprecio"})])
    enc = encuadrar("contrapicado", s.esqueleto(), x=500, ajuste=0.78, dy=110)
    mesa = _r(-160, 1150, W + 320, 90, "#6b2f24", 9, 10) + _r(-160, 1235, W + 320, 500, "#3a1812", 9)
    billete = (_r(-160, -74, 320, 148, "#fdf6e2", 8, 12) + _r(-160, -74, 320, 42, "#2f7fd0", 8, 12)
               + _t(0, -42, "PASAJE AÉREO", 24, "#ffffff") + _t(-20, 36, "VCY", 62, TINTA)
               + _p("M 80 20 l 60 -6 l -6 14 l -24 4 l -16 24 l -8 -2 l 6 -20 l -18 2 Z", TINTA))
    billete = (f'<g transform="translate(640 1178)"><g>{_entra(1.05, -120, -330, dur, 0.4)}'
               f'<g transform="rotate(-9)">{billete}</g></g></g>')
    puro = (_r(150, 1120, 170, 34, "#5a2f1a", 6, 17) + _r(286, 1120, 34, 34, "#c9c3b4", 6, 12))
    puro += humo(uid, 318, 1120, "#d8c8d8", 7, 480, 2.6, 1.1)
    return Plano(uid, dur, escena, actores=[(s, enc), (mesa + puro + billete, None)],
                 mover=_entra(0, 0, 60, dur, 0.5), atmosfera=polvo(4, 20, "#ffd9a0", 250, 1100, 0.5),
                 rotulos=[rotulo("SONNY FORELLI", 300, 82, caja="#d8343f", t=0.35)], vineta=0.68,
                 foco=(512, 600), t_foto=2.4)


def S005():
    """Gran general: llega a Vice City, maletín a punto para la compra."""
    uid, dur = "S005", DUR["S005"]
    f_ = [atardecer(uid, 820, 9, alto=(160, 330))]
    mar = [_r(-160, 820, W + 320, 140, "#7a2f86", 6)]
    for i in range(26):
        y = 836 + (i * 37) % 108
        x = (i * 211) % 1100 - 40
        mar.append(_p(f"M {x} {y} h {40 + i % 5 * 14}", borde=5, color="#ffb07a" if i % 3 else "#9ff0ff", op=0.8,
                      extra=ciclo("translate", ["0 0", "26 0", "0 0"], 2.0, i * 0.13)))
    calle = suelo_calle(960, "#3a2458") + _p("M -160 1130 H 1200", borde=10, color="#f0c23b")
    acera = _r(-160, 950, W + 320, 46, "#e89ac0", 7)
    palmas = "".join(palmera(x, 965, a, g, fase=i * 0.5, escala=0.8)
                     for i, (x, a, g) in enumerate(((120, 520, 1), (300, 370, -1), (860, 470, -1), (1000, 590, -1))))
    letrero = (f'<g>{_entra(0.2, 0, -80, dur, 0.5)}' + _r(232, 268, 560, 190, "#170a30", 8, 30)
               + neon(uid, 512, 350, "BIENVENIDO A", 46, AZUL)
               + neon(f"{uid}b", 512, 432, "VICE CITY", 78, ROSA, parpadeo=1.7) + "</g>")
    avion = (_p("M -90 0 Q -40 -18 70 -10 Q 100 0 70 10 L -90 8 Z M -10 4 L -56 54 L -30 54 L 36 6 Z "
                "M -74 -4 L -96 -44 L -76 -44 L -46 -6 Z", "#f4f0ff", 6))
    avion = (f'<g>{transforma("translate", [0, dur], ["-60 230", "1040 140"], dur, "0.3 0.2 0.7 0.8")}'
             f'<g transform="scale(0.8)">{avion}</g></g>')
    paquetes = "".join(_r(x, y, 74, 46, "#f2f4fa", 5, 9) + _p(f"M {x + 26} {y} v 46", borde=8, color="#c9a46a")
                       for x, y in ((55, -38), (132, -38), (93, 8)))
    compra = (f'<g transform="translate(512 660)"><g>{_entra(0.9, 0, 80, dur, 0.4)}<g>'
              + ciclo("translate", ["0 0", "0 -10", "0 0"], 1.8)
              + _r(-250, -96, 500, 192, "#170a30", 9, 34) + maletin(-140, 4, "", 0.6)
              + _p("M -34 -14 H 26 M 6 -34 L 28 -14 L 6 6 M 30 22 H -30 M -8 4 L -30 22 L -8 42", borde=12, color="#ffd23b")
              + paquetes + "</g></g></g>")
    auto = f'<g>{transforma("translate", [0, 1.5, dur], ["-640 0", "-20 0", "40 0"], dur, "0.16 1 0.3 1")}{coche(512, 1190, "#2fc4d8", 0.82)}</g>'
    return Plano(uid, dur, escenarios.Capas("".join(f_), "".join(mar) + acera + palmas + calle, ""),
                 actores=[(auto, None)], delante=letrero + avion + compra,
                 atmosfera=polvo(5, 24, "#fff0c0", 250, 1100, 0.6), vineta=0.45, foco=(512, 700), t_foto=1.9)


def S006():
    """Picado: el trato en el muelle, y los fogonazos desde la sombra."""
    uid, dur = "S006", DUR["S006"]
    f_ = [_lienzo(uid, "#0b1030", "#1b1c4a")]
    f_.append(_r(-160, 180, W + 320, 250, "#161a46", 6))
    for i in range(34):
        y = 200 + (i * 41) % 220
        f_.append(_p(f"M {(i * 197) % 1100 - 40} {y} h {40 + i % 4 * 18}", borde=5,
                     color=ROSA if i % 3 == 0 else AZUL, op=0.6, extra=ciclo("translate", ["0 0", "22 0", "0 0"], 2, i * 0.11)))
    tablas = [_r(-160, 430, W + 320, 1300, "#4a3048", 9)]
    for i, x in enumerate(range(-460, 1520, 116)):
        tablas.append(_p(f"M {f(512 + (x - 512) * 0.6)} 430 L {f(512 + (x - 512) * 1.5)} 1600", borde=6,
                         color="#2a1830"))
        y = 560 + (i * 263) % 700
        k = 0.6 + 0.9 * (y - 430) / 1170
        tablas.append(_p(f"M {f(512 + (x - 512) * k)} {y} h {f(116 * k)}", borde=5, color="#2a1830"))
    tablas.append(brillo(uid, 512, 860, 480, 380, "#ffe7a8", 0.55))
    tablas.append(_r(262, 810, 500, 170, "#8a6236", 9, 8) + _r(280, 980, 40, 70, "#5a3c20", 7)
                  + _r(704, 980, 40, 70, "#5a3c20", 7))
    tablas += [_p(f"M {x} 430 v -90", borde=34, color="#2a1830") for x in (60, 260, 780, 970)]
    # el que se lleva todo: dos manos enguantadas tiran de los maletines
    m1 = f'<g>{_sale(1.9, -700, -260, dur, 0.55)}{maletin(392, 850, "dinero", 0.72, -5)}</g>'
    m2 = f'<g>{_sale(2.05, 700, -260, dur, 0.55)}{maletin(636, 850, "polvo", 0.72, 5)}</g>'

    def garra(x, y, s, t):
        g = (_p(f"M {x + s * 520} {y - 210} L {x + s * 70} {y - 20}", borde=88)
             + _p(f"M {x + s * 520} {y - 210} L {x + s * 70} {y - 20}", borde=70, color="#232336")
             + _c(x + s * 58, y - 14, 46, "#111018", 8))
        return (f'<g>{transforma("translate", [0, t, t + 0.3, t + 0.45, t + 1.0], [f"{s * 620} -200", f"{s * 620} -200", "0 0", "0 0", f"{s * 700} -260"], dur, "0.45 0 0.3 1")}'
                f'{g}</g>')

    manos = garra(380, 860, -1, 1.45) + garra(648, 860, 1, 1.6)
    trato = []
    for p, x, giro, t in ((TOMMY, 218, 55, 0.2),
                          (MATON.con(color="#c9a86a", pantalon="#8a7048", piel="#8a5536"), 834, -55, 1.0)):
        base = POSES["de_pie"].con(brazo_a=((12, 24), (-6, 70)), brazo_b=((12, 24), (-6, 70)))
        susto = POSES["manos_arriba"].con(torso=-8)
        a = Actor(p, base, Vista(giro=giro, picado=24), "neutral", borde="#8fd0ff", luz=1 if x < 512 else -1,
                  parpadeos=(), fase=t,
                  claves=[(1.0, {}), (1.45, {"pose": susto, "expresion": "miedo"})])
        trato.append((a, Encuadre(x, 1130, 0.72)))
    sombras = ""
    for i, (x, y, s, esp) in enumerate(((110, 640, 0.95, 1), (914, 660, 0.95, -1), (512, 560, 0.72, 1))):
        sombras += (f'<g>{_entra(0.75 + i * 0.1, -90 * esp, 0, dur, 0.35)}'
                    f'{silueta_hombre(x, y, s, "#07040f", True, esp, True)}</g>')
    tiros = ""
    for i, (x, y, g) in enumerate(((244, 424, 0), (780, 440, 20), (610, 396, 8))):
        tiros += fogonazo(f"{uid}f{i}", x, y, 52, [1.05 + i * 0.14 + k * 0.5 for k in range(5)], dur, g)
    return Plano(uid, dur, escenarios.Capas("".join(f_), "".join(tablas), ""), detras=sombras,
                 actores=trato + [(m1 + m2 + manos, None)], delante=tiros,
                 atmosfera=niebla(uid, 6, 1250, "#8a8ad0", 0.35, 5) + _destello(1.05, dur, "#ffd27a", 0.6),
                 mover=transforma("translate", [0, 1.05, 1.12, 1.2, 1.3], ["0 0", "0 0", "14 -10", "-10 8", "0 0"], dur),
                 vineta=0.66, foco=(512, 820), t_foto=1.34)


def S007():
    """Americano: Tommy corre hacia nosotros con los tiros detrás."""
    uid, dur = "S007", DUR["S007"]
    fondo = (_lienzo(uid, "#0d0a34", "#3a1a70", "#d8508a") + sol_retro(uid, 830, 420, 80)
             + ciudad(uid, 800, 19, (120, 300)) + _r(-160, 800, W + 320, 120, "#241a5e", 6)
             + "".join(_p(f"M {(i * 223) % 1100 - 40} {814 + (i * 31) % 80} h {40 + i % 4 * 18}", borde=5,
                          color=ROSA if i % 3 == 0 else AZUL, op=0.7,
                          extra=ciclo("translate", ["0 0", "22 0", "0 0"], 1.9, i * 0.11)) for i in range(24))
             + palmera(20, 940, 640, 1, fase=0.4) + palmera(1010, 930, 560, -1, fase=1.2))
    escena = escenarios.Capas(fondo, "", "")
    muelle = suelo_calle(900, "#3a2448")
    corre = POSES["correr"].con(torso=16, cabeza_baja=-6)
    otra = corre.con(brazo_a=corre.brazo_b, brazo_b=corre.brazo_a, pierna_a=corre.pierna_b, pierna_b=corre.pierna_a,
                     ladeo=4)
    mira = otra.con(cabeza_giro=52, ladeo=-3)
    t = Actor(TOMMY, corre, Vista(giro=-10), "miedo", (0.0, 0.0), borde="#ffd27a", luz=1, parpadeos=(),
              claves=[(0.3, {"pose": otra}), (0.6, {"pose": corre}), (0.9, {"pose": otra}), (1.2, {"pose": corre}),
                      (1.55, {"pose": mira, "mirada": (0.9, 0.0)}), (2.1, {}),
                      (2.45, {"pose": corre.con(torso=22), "expresion": "determinacion", "mirada": (0.0, 0.0)})])
    enc = Encuadre(490, 1270, 1.06)
    crece = (f'<animateTransform attributeName="transform" type="scale" dur="{f(dur)}s" fill="freeze" '
             'values="0.86;1.06" calcMode="spline" keyTimes="0;1" keySplines="0.3 0.2 0.6 1"/>')
    actor = (f'<g transform="translate(490 1000)"><g>{crece}<g transform="translate(-490 -1000)">'
             f'<g>{ciclo("translate", ["0 0", "0 -26", "0 0"], 0.3)}{Plano(uid + "t", dur)._actor(0, t, enc)}</g></g></g></g>')
    detras = muelle + silueta_hombre(150, 950, 0.55, "#0a0614", True, 1, True) + \
        silueta_hombre(880, 935, 0.5, "#0a0614", True, -1, True)
    for i, (x, y, g) in enumerate(((226, 824, 0), (810, 820, 15))):
        detras += fogonazo(f"{uid}f{i}", x, y, 40, [0.1 + i * 0.22 + k * 0.55 for k in range(6)], dur, g)
    estelas = ""
    for i, (y, x0, x1) in enumerate(((420, 220, 40), (560, 800, 1010), (900, 190, -20), (1060, 850, 1040),
                                     (330, 720, 900))):
        estelas += (f'<path d="M {x0} {y} L {x1} {y - 30}" stroke="#ffe7a0" stroke-width="9" stroke-linecap="round" '
                    f'stroke-dasharray="90 400" fill="none"><animate attributeName="stroke-dashoffset" dur="0.55s" '
                    f'begin="{f(i * 0.11)}s" repeatCount="indefinite" values="90;-400"/></path>')
    fajos = "".join(f'<g>{ciclo("translate", ["0 0", "14 30", "0 0"], 1.1, i * 0.2)}{detalle.billete(x, y, g, 100, 50)}</g>'
                    for i, (x, y, g) in enumerate(((190, 640, -24), (850, 700, 30), (790, 420, 12))))
    return Plano(uid, dur, escena, detras=detras, actores=[(actor, None)], delante=estelas + fajos,
                 mover=ciclo("translate", ["0 0", "7 -5", "-6 4", "4 3", "0 0"], 0.4),
                 atmosfera=niebla(uid, 7, 1300, "#8a70b0", 0.4, 5), vineta=0.6, foco=(512, 700), t_foto=1.85)


def S008():
    """Primer plano: Sonny al teléfono, exigiendo lo suyo."""
    uid, dur = "S008", DUR["S008"]
    f_ = [_lienzo(uid, "#12081c", "#5a1a2e"), brillo(uid, 180, 520, 460, 620, "#ff4a4a", 0.45, parpadeo=2.9)]
    for y in range(230, 1200, 90):
        f_.append(_p(f"M -160 {y} H 1200 l -30 34 H -160 Z", "#0a0510", op=0.55))
    base = POSES["telefono"].con(cabeza_baja=6, brazo_a=((14, 20), (-30, 90)), mano_a="puno")
    grita = base.con(cabeza_baja=16, torso=8, brazo_a=((30, 50), (10, 140)))
    s = Actor(SONNY, base, Vista(giro=12), "desprecio", (-0.3, 0.1), borde="#ff6a5a", luz=1, parpadeos=(0.2,),
              claves=[(0.3, {}), (0.8, {"pose": grita, "expresion": "furia", "mirada": (0.0, 0.0)}), (1.5, {}),
                      (1.85, {"pose": base.con(cabeza_baja=4, brazo_a=((30, 40), (6, 130)))}),
                      (2.15, {"pose": grita.con(cabeza_ladeo=-5)})])
    enc = encuadrar("primer", s.esqueleto(), x=520, ajuste=0.94, dy=30)
    mover = (transforma("translate", [0, 0.3, 0.8, 0.9, 1.0], ["0 50", "0 0", "14 -8", "-10 6", "0 0"], dur,
                        "0.16 1 0.3 1"))
    return Plano(uid, dur, escenarios.Capas("".join(f_), "", ""), actores=[(s, enc)], mover=mover,
                 atmosfera=polvo(8, 20, "#ffb0a0", 250, 1150, 0.5) + humo(uid, 900, 1300, "#8a5a6a", 6, 800, 3.0, 1.4),
                 vineta=0.74, foco=(520, 640), t_foto=1.3)


def S009():
    """Sobre el hombro de Tommy: Ken suda detrás de su mesa."""
    uid, dur = "S009", DUR["S009"]
    escena = escenarios.desenfocar(escenarios.oficina(uid, hz=800, paleta=dict(
        pared="#2f6a80", suelo="#241c38", mesa="#6b3f2c")), uid, 2)
    persiana = "".join(_p(f"M -100 {y} L 1100 {y + 190}", borde=22, color="#ff9ac8", op=0.13)
                       for y in range(60, 900, 120))
    calmo = POSES["de_pie"].con(brazo_a=((12, 30), (-30, 80)), brazo_b=((12, 30), (-30, 80)), cabeza_baja=8)
    nervios = POSES["suplicar"].con(brazo_a=((24, 36), (70, 80)), brazo_b=((24, 36), (70, 80)), cabeza_ladeo=10)
    k = Actor(KEN, calmo, Vista(giro=-14), "miedo", (-0.6, 0.0), borde="#ffd98a", luz=1, parpadeos=(0.3, 0.6, 2.5),
              claves=[(0.3, {}), (0.8, {"pose": nervios, "mirada": (0.5, 0.0)}), (1.3, {"mirada": (-0.8, 0.2)}),
                      (1.8, {"pose": nervios.con(cabeza_ladeo=-9, cabeza_giro=16), "mirada": (0.8, 0.0)}),
                      (2.5, {"pose": nervios.con(cabeza_ladeo=4), "mirada": (-0.7, 0.0)})])
    enc = Encuadre(625, 1390, 1.32)
    mesa = (_r(-160, 990, W + 320, 74, "#8a5236", 9, 10) + _r(-160, 1062, W + 320, 700, "#5a3020", 9)
            + _r(390, 1085, 500, 92, "#f3c84e", 8, 10) + _t(640, 1128, "KEN ROSENBERG", 42, TINTA)
            + _t(640, 1165, "ABOGADO", 28, TINTA)
            + _r(820, 940, 140, 60, "#efe9da", 6, 6) + _r(830, 915, 130, 36, "#f7f3e8", 6, 6))
    t = Actor(TOMMY, POSES["de_pie"].con(cabeza_baja=6), Vista(giro=152), penumbra=0.35, borde=ROSA, luz=-1,
              parpadeos=(), claves=[(0.9, {}), (1.4, {"pose": POSES["de_pie"].con(torso=9, cabeza_baja=12)})])
    enc_t = encuadrar("sobre_hombro", t.esqueleto(), x=170, ajuste=1.0, dy=90)
    return Plano(uid, dur, escena, detras=persiana, actores=[(k, enc), (mesa, None), (t, enc_t)],
                 mover=_entra(0, 60, 0, dur, 0.5),
                 atmosfera=polvo(9, 16, "#ffd9f0", 250, 1100, 0.5), vineta=0.66, foco=(580, 640), t_foto=2.0)


def S010():
    """Americano: Lance aparece junto a su coche blanco y ofrece la mano."""
    uid, dur = "S010", DUR["S010"]
    f_ = [_lienzo(uid, "#35b8e0", "#8ad8e8", "#ffd0b0"), brillo(uid, 820, 300, 300, 300, "#fff6c0", 0.9),
          _c(820, 300, 70, "#fff2a8")]
    m = []
    for i, (x, w, h, col) in enumerate(((-60, 300, 430, "#ff9ac0"), (250, 250, 330, "#8fe0cc"),
                                        (510, 280, 470, "#ffd9a0"), (800, 320, 380, "#c8a8f0"))):
        y = 940 - h
        m.append(_r(x, y, w, h, col, 8, 14) + _r(x + w / 2 - 34, y - 60, 68, 64, col, 8, 10))
        for yy in range(y + 40, 880, 90):
            m.append(_r(x + 26, yy, w - 52, 40, "#3a5a8a", 6, 20))
        m.append(_p(f"M {x} {y + 20} h {w}", borde=10, color=ROSA if i % 2 else AZUL))
    m.append(palmera(70, 960, 640, 1, "#1f7a5a", "#7a4a3a") + palmera(985, 960, 560, -1, "#1f7a5a", "#7a4a3a", 1.2))
    m.append(suelo_calle(940, "#a8809a"))
    auto = f'<g>{_entra(0.0, 420, 0, dur, 0.5)}{coche(730, 1085, "#f6f4ee", 0.78, gira=False, faros=False)}</g>'
    base = POSES["de_pie"].con(cabeza_ladeo=-6, brazo_a=((16, 0), (-40, 10)), mano_a="puno")
    mano = base.con(brazo_b=((26, 46), (6, 90)), mano_b="abierta", cabeza_ladeo=8, torso=5)
    l = Actor(LANCE, base, Vista(giro=8), "feliz", borde="#fff0a0", luz=1, parpadeos=(),
              claves=[(0.4, {}), (1.05, {"pose": mano}), (1.6, {}), (1.9, {"pose": mano.con(cabeza_baja=8, cabeza_ladeo=2)})])
    enc = encuadrar("americano", l.esqueleto(), x=420, ajuste=0.9, dy=55)
    t = Actor(TOMMY, POSES["de_pie"].con(cabeza_baja=4), Vista(giro=145), penumbra=0.25, borde="#fff0a0", luz=1,
              parpadeos=(), fase=1.1)
    enc_t = encuadrar("sobre_hombro", t.esqueleto(), x=900, ajuste=0.8, dy=260)
    return Plano(uid, dur, escenarios.Capas("".join(f_), "".join(m), ""), detras=auto,
                 actores=[(l, enc, _entra(0, -140, 0, dur, 0.5))],
                 atmosfera=polvo(10, 20, "#ffffff", 250, 1100, 0.6),
                 rotulos=[rotulo("LANCE VANCE", 300, 88, caja="#35c6d8", t=0.4)], vineta=0.4,
                 foco=(470, 650), t_foto=1.7)


def S011():
    """Detalle: las manos de Lance sostienen la foto de su hermano, con crespón."""
    uid, dur = "S011", DUR["S011"]
    f_ = [_lienzo(uid, "#0c1030", "#243a6a"), brillo(uid, 800, 420, 440, 440, "#35d6f0", 0.3)]
    f_.append(_r(-160, 760, W + 320, 900, "#141a44"))
    for i in range(30):
        f_.append(_p(f"M {(i * 233) % 1100 - 40} {790 + (i * 61) % 420} h {50 + i % 4 * 20}", borde=6,
                     color=ROSA if i % 3 == 0 else "#5a86d0", op=0.5,
                     extra=ciclo("translate", ["0 0", "24 0", "0 0"], 2.2, i * 0.13)))
    fondo = escenarios.Capas("".join(f_), "", "")
    fondo = escenarios.desenfocar(fondo, uid, 7)
    hermano = Personaje("victor", piel="#9c6440", pelo=("rapado", "#17100e"), superior="militar",
                        color="#4f6a5a", interior="#c9c6bc", mandibula="cuadrada")
    cinta = (_p("M 130 -330 L 250 -330 L 330 -230 L 330 -130 Z", "#0b0a14", 6))
    foto = foto_papel(f"{uid}v", hermano, 512, 610, 560, 690, -4, "SU HERMANO", "feliz", "#c9b48a",
                      gris=True, extra=cinta.replace("330", "280").replace("130 -", "150 -"))
    piel, manga = LANCE.piel, LANCE.color
    manos = ""
    for s in (-1, 1):
        x = 512 + s * 330
        manos += detalle.brazo((x + s * 190, 1720), (x + s * 30, 1190), piel, manga)
        manos += detalle.palma((x + s * 30, 1190), 72, (x - s * 14, 1050), 78, piel)
    pulgares = "".join(detalle.dedo([(512 + s * 370, 1180), (512 + s * 336, 1070), (512 + s * 272, 990)],
                                    (58, 46, 36), piel) for s in (-1, 1))
    mover = (_entra(0, 0, 260, dur, 0.5) + ciclo("translate", ["0 0", "4 -7", "0 0"], 2.2, suma=True))
    return Plano(uid, dur, fondo, actores=[(manos + foto + pulgares, None)], mover=mover,
                 atmosfera=atm.lluvia(11, 80, 40, 3, 0.28, 1500), vineta=0.7, foco=(512, 620), t_foto=2.0)


def S012():
    """Plano medio: Tommy sigue el hilo en la pared hasta la foto de Díaz."""
    uid, dur = "S012", DUR["S012"]
    f_ = [_lienzo(uid, "#2a1440", "#4a2448"), _r(50, 200, 924, 900, "#a8764a", 22, 16)]
    rnd = random.Random(12)
    for _ in range(220):
        f_.append(_c(rnd.randint(80, 940), rnd.randint(230, 1070), rnd.randint(3, 7), "#8a5a36"))
    f_.append(brillo(uid, 640, 420, 560, 520, "#ffe2a0", 0.45, parpadeo=3.3))
    mapa = (_r(100, 260, 400, 500, "#e8dcb8", 7, 8) + _p("M 300 262 C 340 360 270 430 330 520 C 380 600 320 700 350 758 "
            "L 498 758 V 262 Z", "#8fc8e0", 6) + _p("M 130 340 H 290 M 140 470 H 300 M 130 620 H 320 M 200 280 V 740",
            borde=7, color="#c3ae84") + _t(300, 310, "VICE CITY", 34, "#6a4a2a")
            + _p("M 290 668 l 44 44 M 334 668 l -44 44", borde=12, color="#d8343f"))
    d = "M 312 690 C 220 560 420 420 660 320"
    hilo = (f'<path d="{d}" fill="none" stroke="#e8313c" stroke-width="10" stroke-linecap="round" stroke-dasharray="700">'
            f'<animate attributeName="stroke-dashoffset" dur="{f(dur)}s" fill="freeze" calcMode="spline" '
            f'keyTimes="0;{0.2 / dur:.3f};{1.1 / dur:.3f};1" keySplines="0 0 1 1;0.65 0 0.35 1;0 0 1 1" '
            'values="700;700;0;0"/></path>')
    foto = (f'<g>{_entra(0.85, 120, -60, dur, 0.4)}'
            + foto_papel(f"{uid}d", DIAZ, 710, 540, 360, 470, 5, "R. DÍAZ", "desprecio", "#f0b060")
            + chincheta(680, 318) + "</g>")
    pose = POSES["de_pie"].con(cabeza_baja=-4)
    toca = pose.con(brazo_b=((104, 16), (132, 22)), mano_b="senala", cabeza_giro=30)
    t = Actor(TOMMY, pose, Vista(giro=18), "determinacion", (0.6, -0.4), borde="#ffc870", luz=1, parpadeos=(0.3,),
              claves=[(0.55, {}), (1.2, {"pose": toca}), (1.7, {}),
                      (2.1, {"pose": toca.con(cabeza_giro=-6, cabeza_baja=12), "mirada": (0.0, 0.0),
                             "expresion": "furia"})])
    enc = Encuadre(290, 1480, 1.02)
    return Plano(uid, dur, escenarios.Capas("".join(f_), mapa + foto + hilo + chincheta(312, 690), ""),
                 actores=[(t, enc)], atmosfera=polvo(12, 22, "#ffe2a8", 250, 1100, 0.55), vineta=0.66,
                 foco=(620, 520), t_foto=2.45)


def S013():
    """Contrapicado: Díaz abre los brazos sobre su ciudad, con sus escoltas."""
    uid, dur = "S013", DUR["S013"]
    f_ = [_lienzo(uid, "#0f0830", "#3a1466", "#b0306a"), brillo(uid, 512, 760, 620, 420, ROSA, 0.6),
          ciudad(uid, 960, 14, (200, 470))]
    base = POSES["de_pie"].con(brazo_a=((14, 20), (-30, 84)), brazo_b=((14, 20), (-30, 84)), mano_a="puno",
                               cabeza_baja=2)
    abre = POSES["de_pie"].con(brazo_a=((64, 18), (104, 30)), brazo_b=((64, 18), (104, 30)), mano_a="abierta",
                               mano_b="abierta", torso=-8, cabeza_baja=6,
                               pierna_a=((12, 0), (8, 0)), pierna_b=((12, 0), (8, 0)))
    d = Actor(DIAZ, base, Vista(giro=-8, picado=-18), "desprecio", borde=ROSA, luz=1, parpadeos=(0.5,),
              claves=[(0.25, {}), (0.95, {"pose": abre}), (1.5, {}),
                      (2.0, {"pose": abre.con(cabeza_ladeo=-7, cabeza_baja=12), "expresion": "feliz"})])
    enc = Encuadre(512, 1350, 1.08)
    escoltas = []
    for x, giro in ((140, 24), (884, -24)):
        a = Actor(MATON, POSES["brazos_cruzados"], Vista(giro=giro, picado=-18), "neutral", penumbra=0.5,
                  borde=AZUL, luz=1 if x < 512 else -1, parpadeos=(), fase=x / 300)
        escoltas.append((a, Encuadre(x, 1240, 0.78), _entra(0.1, (x - 512) // 3, 0, dur, 0.55)))
    lluvia_b = "".join(
        f'<g>{transforma("translate", [0, 0.3 + i * 0.09, dur], ["0 -500", "0 -500", f"{(i % 3 - 1) * 50} 1400"], dur, "0.45 0.1 0.8 0.8")}'
        f'{detalle.billete(110 + (i * 37) % 170 + (i % 2) * 640, 80, (i * 47) % 70 - 35, 110, 54)}</g>' for i in range(14))
    baranda = _r(-160, 1150, W + 320, 40, "#f3c84e", 8) + "".join(
        _p(f"M {x} 1190 V 1600", borde=18, color="#c99a3a") for x in range(-100, 1150, 90))
    return Plano(uid, dur, escenarios.Capas("".join(f_), "", ""), actores=escoltas + [(d, enc)],
                 delante=baranda + lluvia_b, mover=transforma("translate", [0, dur], ["0 50", "0 -16"], dur),
                 atmosfera=polvo(13, 24, "#ffd9a0", 250, 1150, 0.7), vineta=0.66, foco=(512, 560), t_foto=2.2)


def S014():
    """General: cae el retrato de Díaz, sube el de Tommy y llega el imperio."""
    uid, dur = "S014", DUR["S014"]
    escena = interior_mansion(uid)

    def cuadro(p, x, y, expr, fondo, clave):
        return (_r(x - 140, y - 160, 280, 320, "#f3c84e", 9, 12)
                + foto_papel(f"{uid}{clave}", p, x, y, 236, 276, 0, "", expr, fondo))

    viejo = (f'<g>{transforma("translate", [0, 0.55, 1.15], ["0 0", "0 0", "170 1100"], dur, "0.55 0 0.85 0.4")}'
             f'<g transform="translate(512 290)"><g>{transforma("rotate", [0, 0.55, 1.15], [0, 0, 55], dur, "0.55 0 0.85 0.4")}'
             f'<g transform="translate(-512 -290)">{cuadro(DIAZ, 512, 290, "miedo", "#7a5a7a", "dz")}'
             f'<g opacity="0">{_op(0.45, 0.08, dur)}'
             f'{_p("M 440 190 L 584 390 M 584 190 L 440 390", borde=26, color="#e8313c")}</g></g></g></g></g>')
    nuevo = f'<g>{_entra(1.1, 0, -520, dur, 0.45)}{cuadro(TOMMY, 512, 290, "determinacion", "#35c6d8", "tv")}</g>'
    base = POSES["de_pie"].con(cabeza_baja=2)
    jefe = POSES["brazos_cruzados"].con(cabeza_baja=-4, pierna_a=((12, 0), (8, 0)), pierna_b=((12, 0), (8, 0)))
    t = Actor(TOMMY, base, Vista(giro=10, picado=-8), "determinacion", borde="#ffe2a0", luz=1, parpadeos=(0.6, 3.6),
              claves=[(1.0, {}), (1.8, {"pose": jefe}), (2.7, {}),
                      (3.2, {"pose": jefe.con(cabeza_ladeo=8), "expresion": "feliz"})])
    enc = Encuadre(512, 1195, 0.86)

    def negocio(x, y, titulo, dibujo, t0, col):
        return (f'<g transform="translate({x} {y})"><g>{_entra(t0, 0, 90, dur, 0.4)}<g>'
                + ciclo("translate", ["0 0", "0 -12", "0 0"], 2.0, t0)
                + _r(-92, -104, 184, 208, "#170a30", 8, 24)
                + f'<rect x="-80" y="-92" width="160" height="184" rx="16" fill="none" stroke="{col}" stroke-width="7"/>'
                + dibujo + _t(0, 72, titulo, 30, col) + "</g></g></g>")

    copa = _p("M -46 -62 H 46 L 0 -12 Z M 0 -12 V 30 M -30 32 H 30", borde=9, color=ROSA)
    lancha = _p("M -58 -6 H 62 L 34 28 H -44 Z M -20 -6 L -6 -42 H 22 L 34 -6 Z", borde=9, color=AZUL)
    cine = _p("M -48 -34 H 48 V 24 H -48 Z M -48 -34 L -36 -62 L 58 -58 L 48 -34", borde=9, color="#ffd23b")
    taxi = _p("M -54 20 V -10 L -30 -18 L -16 -44 H 22 L 40 -18 L 56 -10 V 20 Z M -34 22 v 10 M 34 22 v 10",
              borde=9, color="#8dff9a")
    imperio = (negocio(176, 560, "CLUB", copa, 1.55, ROSA) + negocio(848, 560, "PUERTO", lancha, 1.85, AZUL)
               + negocio(170, 830, "CINE", cine, 2.15, "#ffd23b") + negocio(854, 830, "TAXIS", taxi, 2.45, "#8dff9a"))
    billetes = "".join(
        f'<g>{transforma("translate", [0, 1.6 + i * 0.12, dur], ["0 -500", "0 -500", f"{(i % 3 - 1) * 60} 1500"], dur, "0.45 0.1 0.8 0.8")}'
        f'{detalle.billete(80 + (i * 293) % 880, 40, (i * 47) % 70 - 35, 100, 50)}</g>' for i in range(14))
    lamp = (_p("M 512 -100 V 60", borde=7) + "".join(_c(512 + dx, 90 + abs(dx) * 0.2, 14, "#fff2b0", 5)
                                                     for dx in (-90, -45, 0, 45, 90)))
    return Plano(uid, dur, escena, detras=viejo + nuevo + lamp, actores=[(t, enc, _entra(0.0, 0, 120, dur, 0.5))],
                 delante=imperio + billetes,
                 atmosfera=_destello(0.45, dur, "#ffffff", 0.9) + polvo(14, 26, "#fff0c0", 250, 1150, 0.7),
                 vineta=0.5, foco=(512, 600), t_foto=3.3)


def S015():
    """Pantalla partida: Sonny exige arriba; Tommy se niega y cuelga abajo."""
    uid, dur = "S015", DUR["S015"]
    arriba = f"M -40 -40 H 1064 V 640 L -40 790 Z"
    abajo = f"M -40 790 L 1064 640 V 1580 H -40 Z"
    piezas = [f'<defs><clipPath id="{uid}a"><path d="{arriba}"/></clipPath><clipPath id="{uid}b">'
              f'<path d="{abajo}"/></clipPath></defs>']
    pide = POSES["telefono"].con(cabeza_baja=6, brazo_a=((16, 30), (-20, 92)), mano_a="abierta")
    s = Actor(SONNY, pide, Vista(giro=16), "desprecio", borde="#ff6a5a", luz=1, parpadeos=(1.0,),
              claves=[(0.3, {}), (0.8, {"pose": pide.con(brazo_a=((36, 60), (30, 112)), cabeza_baja=14, torso=7),
                                        "expresion": "furia"}), (1.7, {}),
                      (2.2, {"pose": pide, "expresion": "desprecio"}), (3.0, {}),
                      (3.4, {"pose": pide.con(cabeza_baja=18, torso=9), "expresion": "furia"})])
    c = s.esqueleto().marca("cabeza")
    esc = 1.34
    sonny = Plano(f"{uid}s", dur)._actor(0, s, Encuadre(450 - c[0] * esc, 385 - c[1] * esc, esc))
    lineas = "".join(_p(f"M -40 {y} H 1064", borde=30, color="#0a0510", op=0.45) for y in range(90, 790, 96))
    mano_pide = _t(840, 300, "$", 190, "#ffd23b", 22)
    mano_pide = (f'<g transform="translate(820 270)"><g>{_entra(0.7, 0, 60, dur, 0.4)}<g>{ciclo("scale", [1, 1.14, 1], 0.8)}'
                 f'<g transform="translate(-820 -270)">{mano_pide}</g></g></g></g>')
    piezas.append(f'<g clip-path="url(#{uid}a)"><g>{_entra(0, -200, 0, dur, 0.4)}'
                  f'{_r(-40, -40, 1104, 850, "#4a1424")}{lineas}{sonny}{mano_pide}</g></g>')
    oye = POSES["telefono"].con(cabeza_baja=8)
    niega1 = oye.con(cabeza_giro=-26, cabeza_baja=10)
    niega2 = oye.con(cabeza_giro=26, cabeza_baja=10)
    baja = oye.con(brazo_b=((20, 30), (30, 80)), cabeza_baja=14, cabeza_giro=0)
    t = Actor(TOMMY, oye, Vista(giro=-12), "neutral", borde=AZUL, luz=-1, parpadeos=(0.4,),
              claves=[(1.5, {}), (1.9, {"pose": niega1, "expresion": "desprecio"}), (2.25, {"pose": niega2}),
                      (2.6, {"pose": niega1}), (2.9, {"pose": oye}),
                      (3.4, {"pose": baja, "expresion": "furia"})])
    c = t.esqueleto().marca("cabeza")
    tommy = Plano(f"{uid}t", dur)._actor(0, t, Encuadre(620 - c[0] * 1.3, 960 - c[1] * 1.3, 1.3))
    fondo = _r(-40, 600, 1104, 1000, "#10486a") + palmera(100, 1400, 560, 1, "#0a2a44", "#0a2a44")
    no = (f'<g transform="translate(250 1110) rotate(-8)"><g>{_op(2.0, 0.1, dur)}<g>'
          + transforma("scale", [0, 2.0, 2.3], [2.4, 2.4, 1], dur, "0.16 1 0.3 1")
          + _r(-140, -86, 280, 172, "#d8343f", 10, 24) + _t(0, 46, "¡NO!", 122, "#ffffff", 16) + "</g></g></g>")
    piezas.append(f'<g clip-path="url(#{uid}b)"><g>{_entra(0.15, 200, 0, dur, 0.4)}{fondo}{tommy}{no}</g></g>')
    piezas.append(_p("M -40 790 L 1064 640", borde=34) + _p("M -40 790 L 1064 640", borde=16, color="#f3c84e"))
    return Plano(uid, dur, escenarios.Capas("".join(piezas), "", ""), camara=0, vineta=0.45, t_foto=2.6)


def S016():
    """Gran general: Sonny llega a la mansión con sus hombres y sus coches."""
    uid, dur = "S016", DUR["S016"]
    escena = fachada_mansion(uid, 820)
    coches = ""
    for x, dx, esp, t in ((200, -560, 1, 0.0), (824, 560, -1, 0.15)):
        cuerpo = coche(0, 0, "#8a1f3a", 0.66, faros=True)
        coches += (f'<g>{transforma("translate", [0, t, t + 0.8], [f"{dx} 0", f"{dx} 0", "0 0"], dur, "0.16 1 0.3 1")}'
                   f'<g transform="translate({x} 975) scale({esp} 1)">{cuerpo}</g></g>')
    paso = POSES["caminar"].con(brazo_a=((10, 12), (8, 30)), brazo_b=((10, -10), (6, 6)), torso=3)
    planta = POSES["de_pie"].con(pierna_a=((10, 0), (8, 0)), pierna_b=((10, 0), (8, 0)), cabeza_baja=10)
    actores = []
    for p, x, y, s, giro, t in ((MATON, 300, 1150, 0.6, 16, 1.35), (MATON.con(piel="#a87052", accesorios=()),
                                724, 1150, 0.6, -16, 1.45), (SONNY, 512, 1195, 0.8, -6, 1.6)):
        fin = planta
        if p is SONNY:
            fin = planta.con(brazo_b=((20, 30), (-20, 100)), mano_b="puno", cabeza_baja=14)
        a = Actor(p, paso, Vista(giro=giro), "determinacion" if p is not SONNY else "desprecio", borde="#ff8a6a",
                  luz=1 if x < 512 else -1, parpadeos=(), fase=x / 500,
                  claves=[(t - 0.5, {}), (t, {"pose": fin})])
        crece = (transforma("translate", [0, t], [f"{(512 - x) * 0.2:.0f} -190", "0 0"], dur, "0.3 0.1 0.4 1")
                 + _op(0.25, 0.3, dur))
        actores.append((a, Encuadre(x, y, s), crece))
    return Plano(uid, dur, escena, detras=coches, actores=actores,
                 atmosfera=niebla(uid, 16, 1230, "#d890c0", 0.4, 5) + polvo(16, 20, "#ffd9a0", 250, 1100, 0.6),
                 vineta=0.55, foco=(512, 800), t_foto=2.4)


def S017():
    """Sobre el hombro de Tommy: Lance se planta al lado de Sonny."""
    uid, dur = "S017", DUR["S017"]
    escena = escenarios.desenfocar(interior_mansion(uid, noche=True), uid, 4)
    s_pose = POSES["de_pie"].con(cabeza_baja=8)
    mano = s_pose.con(brazo_b=((52, 10), (84, 20)), mano_b="abierta", cabeza_ladeo=6)
    sonny = Actor(SONNY, s_pose, Vista(giro=-8), "desprecio", borde="#ff6a5a", luz=-1, parpadeos=(0.7,),
                  claves=[(1.1, {}), (1.7, {"pose": mano, "expresion": "feliz"})])
    l_base = POSES["de_pie"].con(cabeza_baja=2)
    lance = Actor(LANCE, l_base, Vista(giro=-20), "neutral", borde=AZUL, luz=1, parpadeos=(), fase=1.2,
                  claves=[(1.0, {}), (1.7, {"pose": POSES["brazos_cruzados"].con(cabeza_ladeo=9, cabeza_baja=-4),
                                            "expresion": "desprecio"})])
    enc_s = Encuadre(420, 1285, 1.0)
    enc_l = Encuadre(710, 1300, 1.02)
    pasa = transforma("translate", [0, 0.15, 1.0], ["430 0", "430 0", "0 0"], dur, "0.3 0.1 0.3 1")
    t = Actor(TOMMY, POSES["de_pie"].con(cabeza_baja=4), Vista(giro=155), penumbra=0.4, borde=ROSA, luz=-1,
              parpadeos=(), claves=[(1.0, {}), (1.5, {"pose": POSES["decidido"].con(cabeza_baja=-4, cabeza_giro=14)})])
    enc_t = encuadrar("sobre_hombro", t.esqueleto(), x=150, ajuste=0.9, dy=250)
    return Plano(uid, dur, escena, actores=[(sonny, enc_s), (lance, enc_l, pasa), (t, enc_t)],
                 atmosfera=polvo(17, 18, "#d0c0ff", 250, 1100, 0.5), vineta=0.66, foco=(560, 640), t_foto=2.2)


def S018():
    """Primer plano de Lance, resentido; Sonny irrumpe sonriendo para confesar."""
    uid, dur = "S018", DUR["S018"]
    f_ = [_lienzo(uid, "#0a1440", "#2a1a5a"), brillo(uid, 260, 560, 520, 640, "#35d6f0", 0.4),
          brillo(uid, 900, 700, 440, 600, ROSA, 0.35, parpadeo=2.3), ciudad(uid, 1100, 18, (180, 420))]
    escena = escenarios.desenfocar(escenarios.Capas("".join(f_), "", ""), uid, 6)
    base = POSES["de_pie"].con(cabeza_baja=14, cabeza_ladeo=-8)
    lance = Actor(LANCE, base, Vista(giro=-24), "tristeza", borde=AZUL, luz=1, parpadeos=(),
                  claves=[(0.3, {}), (1.0, {"pose": base.con(cabeza_baja=6, cabeza_ladeo=2, cabeza_giro=-10),
                                            "expresion": "furia"}), (1.9, {}),
                          (2.5, {"pose": base.con(cabeza_baja=2, cabeza_giro=26, cabeza_ladeo=6),
                                 "expresion": "desprecio"})])
    enc = encuadrar("primer", lance.esqueleto(), x=360, ajuste=0.74, dy=130)
    s_base = POSES["de_pie"].con(cabeza_baja=12, cabeza_ladeo=-6)
    sonny = Actor(SONNY, s_base, Vista(giro=-28), "desprecio", (-0.6, 0.0), borde="#ff6a5a", luz=-1,
                  parpadeos=(), claves=[(2.3, {}), (2.9, {"pose": s_base.con(cabeza_baja=2, cabeza_ladeo=7),
                                                          "expresion": "feliz"})])
    c = sonny.esqueleto().marca("cabeza")
    enc_s = Encuadre(770 - c[0] * 1.4, 590 - c[1] * 1.4, 1.4)
    entra = transforma("translate", [0, 1.8, 2.35], ["620 0", "620 0", "0 0"], dur, "0.16 1 0.3 1")
    return Plano(uid, dur, escena, actores=[(sonny, enc_s, entra), (lance, enc)],
                 mover=_entra(0, -70, 0, dur, 0.5),
                 atmosfera=polvo(18, 18, "#cfe0ff", 250, 1150, 0.5), vineta=0.74, foco=(440, 640), t_foto=3.1)


def S019():
    """Flashback: Tommy entre rejas y la sombra de Sonny que lo metió ahí."""
    uid, dur = "S019", DUR["S019"]
    f_ = [_lienzo(uid, "#20283a", "#4a5468"), brillo(uid, 512, 560, 560, 620, "#bcd0ff", 0.4)]
    for y in range(230, 1300, 100):
        f_.append(_p(f"M -160 {y} H 1200", borde=6, color="#2a3248"))
        for x in range((y % 200) - 100, 1100, 200):
            f_.append(_p(f"M {x} {y} v 100", borde=6, color="#2a3248"))
    cab = escribir([cara.cabeza(SONNY, -0.35, "desprecio", (-0.6, 0.5), f"{uid}sn", 3, 1)])
    tinte = (f'<filter id="{uid}rojo" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="'
             '0.55 0.2 0.05 0 0.06  0.1 0.14 0.02 0 0  0.12 0.16 0.14 0 0.05  0 0 0 1 0"/></filter>')
    sombra = (f'<defs>{tinte}</defs><g filter="url(#{uid}rojo)">'
              + _p("M 530 1250 Q 530 760 680 700 L 900 700 Q 1070 760 1090 1250 Z", SONNY.color, 10)
              + _p("M 740 705 L 792 900 L 844 705 Z", SONNY.interior, 7) + _p("M 778 730 h 28 l 12 140 -26 34 -26 -34 Z", SONNY.corbata, 6)
              + f'<g transform="translate(790 500) scale(2.05)">{cab}</g></g>')
    sombra = (f'<g>{transforma("translate", [0, 0.2, 1.2], ["300 80", "300 80", "0 0"], dur, "0.16 1 0.3 1")}'
              f'<g>{ciclo("translate", ["0 0", "0 -14", "0 0"], 1.8)}{sombra}</g></g>')
    base = POSES["de_pie"].con(cabeza_baja=14)
    agarra = POSES["de_pie"].con(brazo_a=((24, 50), (-6, 122)), brazo_b=((24, 50), (-6, 122)), mano_a="puno",
                                 mano_b="puno", cabeza_baja=2, torso=5)
    t = Actor(PRESO, base, Vista(giro=8), "tristeza", (0.0, 0.5), borde="#bcd0ff", luz=1, parpadeos=(0.3,),
              claves=[(0.35, {}), (0.95, {"pose": agarra, "expresion": "miedo", "mirada": (0.6, -0.3)}), (1.5, {}),
                      (2.0, {"pose": agarra.con(cabeza_baja=12, torso=8), "expresion": "furia",
                             "mirada": (0.0, 0.0)})])
    enc = encuadrar("medio", t.esqueleto(), x=410, ajuste=0.82, dy=150)
    rejas = "".join(_p(f"M {x} -100 V 1600", borde=40) + _p(f"M {x} -100 V 1600", borde=24, color="#6a7088")
                    + _p(f"M {x - 6} -100 V 1600", borde=6, color="#c8d0e8")
                    for x in (96, 245, 575, 735, 912))
    rejas += "".join(_p(f"M -160 {y} H 1200", borde=50) + _p(f"M -160 {y} H 1200", borde=32, color="#585e76")
                     for y in (300, 1180))
    rejas = f'<g>{transforma("translate", [0, 0.05, 0.45], ["1100 0", "1100 0", "0 0"], dur, "0.55 0 0.3 1")}{rejas}</g>'
    return Plano(uid, dur, escenarios.Capas("".join(f_), sombra, ""), actores=[(t, enc)], delante=rejas,
                 mover=transforma("translate", [0, 0.45, 0.52, 0.6, 0.7], ["0 0", "0 0", "-14 6", "8 -4", "0 0"], dur),
                 atmosfera=polvo(19, 20, "#dfe8ff", 250, 1150, 0.5), vineta=0.7, foco=(470, 640), t_foto=2.3)


def S020():
    """Contrapicado: Tommy dispara; las dos siluetas caen en el fogonazo."""
    uid, dur = "S020", DUR["S020"]
    escena = escenarios.desenfocar(interior_mansion(uid, noche=True), uid, 3)
    caen = ""
    for p, x, y, lado, t, col in ((SONNY, 335, 965, -1, 0.95, "#ff6a5a"), (LANCE, 776, 980, 1, 1.35, AZUL)):
        a = Actor(p, POSES["manos_arriba"].con(torso=-10), Vista(giro=-24 * lado), "sorpresa", borde=col,
                  luz=-lado, parpadeos=(), penumbra=0.3)
        cuerpo = Plano(f"{uid}{p.nombre}", dur)._actor(0, a, Encuadre(x, y, 0.66))
        cae = (f'<animateTransform attributeName="transform" type="rotate" dur="{f(dur)}s" fill="freeze" '
               f'calcMode="spline" keyTimes="0;{t / dur:.3f};{(t + 0.75) / dur:.3f};1" '
               f'keySplines="0 0 1 1;0.55 0 0.85 0.4;0 0 1 1" '
               f'values="0 {x} {y};0 {x} {y};{lado * 24} {x} {y};{lado * 24} {x} {y}"/>')
        caen += f'<g>{_op(t + 0.35, 0.8, dur, 1, 0.6)}<g>{cae}{cuerpo}</g></g>'
    apunta = POSES["apuntar"].con(cabeza_baja=8, brazo_a=((13, 2), (8, 8)), mano_a="puno",
                                  brazo_b=((66, 36), (74, 44)))
    retro = apunta.con(brazo_b=((70, 36), (100, 40)), torso=-6)
    gira = apunta.con(brazo_b=((-6, 46), (-64, 40)), cabeza_giro=-24)
    t = Actor(TOMMY, apunta, Vista(giro=-6, picado=-14), "determinacion", borde="#ffd27a", luz=1, parpadeos=(),
              claves=[(0.55, {}), (0.7, {"pose": retro, "expresion": "furia"}), (0.95, {"pose": gira}),
                      (1.1, {"pose": gira.con(brazo_b=((-6, 50), (-60, 66)), torso=-6)}), (1.35, {"pose": gira}),
                      (2.0, {}), (2.5, {"pose": POSES["de_pie"].con(cabeza_baja=10, mano_b="pistola"),
                                        "expresion": "neutral"})])
    enc = Encuadre(512, 1400, 1.05)
    estados = t.estados()
    esq_a = t.esqueleto(estados[0][1])
    m1, m2 = enc.punto(esq_a.marca("mano_b")), enc.punto(t.esqueleto(estados[3][1]).marca("mano_b"))
    tiros = (fogonazo(f"{uid}f1", m1[0] + 60, m1[1] - 24, 80, [0.62], dur)
             + fogonazo(f"{uid}f2", m2[0] - 70, m2[1] - 20, 80, [1.05], dur, 18))
    return Plano(uid, dur, escena, detras=caen, actores=[(t, enc)], delante=tiros,
                 atmosfera=_destello(0.62, dur, "#ffd27a", 0.65) + _destello(1.05, dur, "#ffd27a", 0.65)
                 + humo(uid, 760, 900, "#cfc0d8", 6, 420, 2.4, 1.0) + polvo(20, 22, "#ffd9a0", 250, 1150, 0.6),
                 mover=transforma("translate", [0, 0.62, 0.7, 0.8, 1.05, 1.13, 1.25],
                                  ["0 0", "0 0", "12 -9", "0 0", "0 0", "-12 -9", "0 0"], dur),
                 vineta=0.68, foco=(512, 700), t_foto=1.62)


def S021():
    """Final: Tommy solo en lo alto, la ciudad de neón y la duda sobre Lance."""
    uid, dur = "S021", DUR["S021"]
    f_ = [_lienzo(uid, "#070622", "#2a1260", "#c0307e")]
    rnd = random.Random(21)
    f_ += [_c(rnd.uniform(0, W), rnd.uniform(0, 560), rnd.uniform(1.2, 3), "#fff6dc",
              extra=f'<animate attributeName="opacity" dur="{rnd.uniform(1.4, 3):.1f}s" repeatCount="indefinite" values="0.9;0.2;0.9"/>')
           for _ in range(50)]
    cab = escribir([cara.cabeza(LANCE, -0.2, "tristeza", (0, 0), f"{uid}lv", 4, -1)])
    fantasma = (f'<g opacity="0">{_op(1.3, 1.1, dur, 0, 0.5)}<g transform="translate(512 610)"><g>'
                + transforma("scale", [0, 1.3, dur], [1.5, 1.5, 1.75], dur, "0.16 1 0.3 1") + cab + "</g></g></g>")
    f_ += [fantasma, ciudad(uid, 940, 21, (130, 330))]
    f_ += [neon(f"{uid}n1", 200, 870, "HOTEL", 46, AZUL), neon(f"{uid}n2", 828, 850, "CLUB", 52, ROSA, parpadeo=1.6)]
    azotea = (_r(-160, 940, W + 320, 800, "#24123e", 8) + _p("M -160 1010 H 1200", borde=7, color=ROSA, op=0.7)
              + palmera(70, 1080, 600, 1, fase=0.3) + palmera(970, 1060, 520, -1, fase=1.4))
    base = POSES["de_pie"].con(pierna_a=((10, 0), (8, 0)), pierna_b=((10, 0), (8, 0)), cabeza_baja=-4)
    mira = base.con(cabeza_giro=62, cabeza_baja=8)
    t = Actor(TOMMY, base, Vista(giro=180), "tristeza", (0.5, 0.2), borde=ROSA, luz=1, parpadeos=(),
              claves=[(0.5, {}), (1.6, {"pose": base.con(cabeza_baja=-12)}), (2.6, {}),
                      (3.4, {"pose": mira.con(cabeza_giro=100)})])
    enc = Encuadre(512, 1190, 0.8)
    barandal = (_r(-160, 1030, W + 320, 34, "#f6dcd0", 8) + "".join(
        _r(x, 1064, 34, 220, "#f6dcd0", 7, 14) for x in range(-100, 1140, 90))
                + _r(-160, 1270, W + 320, 60, "#f6dcd0", 8))
    return Plano(uid, dur, escenarios.Capas("".join(f_), azotea, ""), actores=[(t, enc), (barandal, None)],
                 mover=transforma("translate", [0, 0.5, dur], ["0 36", "0 14", "0 -12"], dur),
                 atmosfera=polvo(21, 30, "#ffc0f0", 250, 1150, 0.6),
                 rotulos=[rotulo("TÚ DECIDES", 305, 96, caja="#ff4fa3", t=2.3)], vineta=0.62,
                 foco=(512, 600), t_foto=3.4)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ============================================================= hojas reparto

def _hoja_personaje(uid):
    fondo = (f'<rect x="-160" y="-160" width="{W + 320}" height="{H + 320}" fill="#eef0f4"/>'
             '<ellipse cx="512" cy="1262" rx="230" ry="34" fill="#cfd3dc"/>')
    expr, giro = {"tommy": ("determinacion", 12), "sonny": ("desprecio", -12), "ken": ("miedo", 12),
                  "lance": ("feliz", -12), "diaz": ("desprecio", 12)}[uid]
    actor = Actor(REPARTO[uid], POSES["de_pie"], Vista(giro=giro), expr, parpadeos=())
    return Plano(uid, 2.0, escenarios.Capas(fondo, "", ""), actores=[(actor, Encuadre(512, 1250, 1.3))],
                 camara=0, vineta=0.0, t_foto=0.01)


def main(argv):
    desconocidos = [a for a in argv if a not in PLANOS and a not in REPARTO]
    if desconocidos:
        sys.exit(f"no conozco: {' '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in REPARTO] or ([] if argv else list(REPARTO))
    SALIDA.mkdir(parents=True, exist_ok=True)
    with render.Navegador() as nav, tempfile.TemporaryDirectory() as tmp:
        for uid in hojas:
            svg = Path(tmp) / f"{uid}.svg"
            svg.write_text(_hoja_personaje(uid).svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{uid}.png", 0.01)
            print(uid, "ok", flush=True)
        for sid in planos:
            plano = PLANOS[sid]()
            svg = SALIDA / f"{sid}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{sid}.png", plano.foto())
            print(sid, "ok", flush=True)
    hechos = [SALIDA / f"{s}.png" for s in PLANOS if (SALIDA / f"{s}.png").exists()]
    if hechos:
        render.hoja_de_contacto(hechos, SALIDA / "hoja.png", columnas=7, ancho=320)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
