"""
«Far Cry 3: la historia de Jason Brody»: los 19 planos y las hojas del reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/jasonbrody.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/jasonbrody.py S003 vaas     # solo esos

Salida: data/ilustraciones/far_cry_3_la_historia_de_jason/
El tatuaje que crece por el brazo, la cresta, los rasgos del reparto y los
escenarios de la isla se definen aquí, envolviendo la librería solo dentro de
este proceso.
"""
import json
import math
import random
import re
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios, manos, render, rig  # noqa: E402
from v2.atmosfera import brillo, humo, niebla, polvo  # noqa: E402
from v2.base import (N, G, TINTA, W, H, f, suave, ciclo, transforma, anima, oscuro, claro,  # noqa: E402
                     lerp, escribir, union)
from v2.camara import Encuadre  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "far_cry_3_la_historia_de_jason"
TANDA = RAIZ / "data" / "tandas" / "2027-01-06" / NOMBRE
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
DUR = {p["id"]: round(p["duracion_s"] + 0.6, 2)
       for p in json.loads((TANDA / "planos.json").read_text("utf-8"))["planos"]}
TINTA_PIEL = "#17182c"


# ================================================================== reparto

JASON = Personaje("jason", piel="#eeb48c", pelo=("corto", "#6b4226"), ojos="#3d6a86", superior="camiseta",
                  color="#2f7f9e", pantalon="#8a7650", zapatos="#4a3020", mandibula="cuadrada",
                  corpulencia=1.0, accesorios=("manga_corta",))
VAAS = Personaje("vaas", piel="#cd8a5c", pelo=("cresta", "#140e0d"), ojos="#6a4a1c", superior="camiseta",
                 color="#d32b2b", pantalon="#3d4030", zapatos="#1c130e", mandibula="cuadrada",
                 corpulencia=1.03, barba="perilla", accesorios=("tirantes", "tajo"))
GRANT = Personaje("grant", piel="#e5a67e", pelo=("rapado", "#8a6248"), ojos="#3d6a86", superior="camiseta",
                  color="#5c6b3c", pantalon="#4a4a30", zapatos="#241a10", mandibula="cuadrada",
                  corpulencia=1.16, barba="sombra", accesorios=("manga_corta", "chapa"))
CITRA = Personaje("citra", piel="#bd7c52", pelo=("melena", "#171016"), ojos="#4a7a50", superior="camiseta",
                  color="#8c2f24", pantalon="#4a2a20", zapatos="#3a2014", mandibula="fina", corpulencia=0.87,
                  accesorios=("tirantes", "pestanas", "pintura", "joyas", "plumas", "vientre", "tatu3"))
HOYT = Personaje("hoyt", piel="#ecc0a0", pelo=("engominado", "#8d8478"), ojos="#5a6a72", superior="traje",
                 color="#f2eee2", interior="#d9d4c6", corbata="#6a1f34", pantalon="#e6e1d2", zapatos="#8a5a34",
                 mandibula="fina", corpulencia=1.06, accesorios=("puro",))
LIZA = Personaje("liza", piel="#f4c6a4", pelo=("melena", "#e8b84a"), ojos="#3f7a8a", superior="camiseta",
                 color="#ea5f8c", pantalon="#e9e2cc", zapatos="#f4f0e4", mandibula="fina", corpulencia=0.85,
                 accesorios=("pestanas",))
OLIVER = Personaje("oliver", piel="#e2a077", pelo=("rizos", "#2e1d14"), superior="camiseta", color="#f2b632",
                   pantalon="#46608a", zapatos="#e8e0d0", mandibula="redonda", corpulencia=1.06,
                   accesorios=("manga_corta",))
KEITH = Personaje("keith", piel="#f1bd9a", pelo=("raya", "#a4602c"), ojos="#4a6a3a", superior="camiseta",
                  color="#7a58b0", pantalon="#b8a878", zapatos="#5a3a22", mandibula="fina", corpulencia=0.95,
                  accesorios=("manga_corta",))
PIRATA = Personaje("pirata", piel="#b9805a", pelo=("rapado", "#17110f"), superior="camiseta", color="#4a4438",
                   pantalon="#343024", zapatos="#17100a", mandibula="cuadrada", corpulencia=1.14,
                   barba="completa", accesorios=("panuelo", "tirantes"))
GUERRERO = Personaje("guerrero", piel="#a96c46", pelo=("puntas", "#17100e"), superior="camiseta",
                     color="#6a3c22", pantalon="#8a5a34", zapatos="#5a3420", mandibula="cuadrada",
                     corpulencia=1.1, accesorios=("tirantes", "pintura", "joyas", "tatu3"))
AMIGOS = (LIZA, OLIVER, KEITH)


def jason(nivel=0, **cambios):
    """Jason con el tatuaje en el punto del viaje que toca (0 limpio … 3 completo)."""
    extra = (f"tatu{nivel}",) if nivel else ()
    return JASON.con(accesorios=JASON.accesorios + extra, **cambios)


SONRIE = Expresion(ceja_int=-6, ceja_ext=-8, ceja_arco=12, parpado=0.08, parpado_inf=0.3,
                   boca_ancho=40, comisura_a=-12, comisura_b=-13, boca_abajo=22, dientes=1)
LOCO = Expresion(ceja_int=10, ceja_ext=-20, ceja_arco=12, parpado=0, pupila=0.5, boca_ancho=50,
                 comisura_a=-18, comisura_b=-20, boca_arriba=-4, boca_abajo=34, dientes=1, surcos=0.8, frente=0.6)
INTENSO = Expresion(ceja_int=16, ceja_ext=-16, ceja_arco=6, parpado=0.06, pupila=0.55, boca_ancho=34,
                    comisura_a=-2, comisura_b=-14, boca_abajo=8, dientes=0.8, ceno=0.8)
FEROZ = Expresion(ceja_int=20, ceja_ext=-14, ceja_arco=2, parpado=0.18, parpado_ang=0.4, pupila=0.8,
                  boca_ancho=42, comisura_a=-8, comisura_b=-16, boca_arriba=-6, boca_abajo=24, dientes=1,
                  apretados=1, ceno=1)
DUDA = Expresion(ceja_int=-16, ceja_ext=4, ceja_arco=8, parpado=0.16, boca_ancho=25, comisura_a=6,
                 comisura_b=2, boca_abajo=5, ceno=0.4, frente=0.6)
SERENA = Expresion(ceja_int=2, ceja_ext=-6, ceja_arco=8, parpado=0.34, parpado_inf=0.1, boca_ancho=28,
                   comisura_a=-6, comisura_b=-10, boca_abajo=8)


# ============================================================= ropa y rasgos
# Cada forma existe en todas las poses (lo oculto va con opacidad 0) para que
# SMIL pueda interpolar.

cara._PELOS["cresta"] = (3, -68, 4)

_torso_base, _brazo_base = rig._torso, rig._brazo
_acc_base, _delante_base = cara._accesorios, cara.pelo_delante


def pelo_delante(p, psi, o):
    estilo, color = p.pelo
    if estilo != "cresta":
        return _delante_base(p, psi, o)
    s = math.sin(psi)
    rapado = _delante_base(p.con(pelo=("rapado", cara.mezcla(color, p.piel, 0.45))), psi, o)
    pts = [(-30, -70), (-44, -104), (-34, -112), (-46, -146), (-22, -138), (-20, -180), (0, -154),
           (14, -188), (22, -150), (44, -170), (34, -128), (48, -112), (30, -72), (14, -88), (0, -74), (-14, -88)]
    q = [(x * (1 + 0.5 * abs(s)) + 46 * s, y) for x, y in pts]
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in q) + " Z"
    luz = f"M {f(-20 + 46 * s)} -112 L {f(-14 + 46 * s)} -150 M {f(12 + 46 * s)} -110 L {f(16 + 46 * s)} -158"
    return G(rapado, N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round"),
             N("path", d=luz, fill="none", stroke=claro(color, 0.28), stroke_width=o, stroke_linecap="round"))


def _accesorios(p, psi, o):
    hijos = [_acc_base(p, psi, o)]
    s, ac = math.sin(psi), p.accesorios
    cx = 80 * s
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            a = x + lado * 24 * k
            hijos.append(N("path", d=f"M {f(a)} -12 l {f(lado * 12 * k)} -9 M {f(a)} -3 l {f(lado * 13 * k)} -2",
                           fill="none", stroke=TINTA, stroke_width=o * 0.75, stroke_linecap="round", opacity=vis))
    if "tajo" in ac:
        # la cicatriz larga: baja por el cráneo rapado y parte la ceja
        x, k, vis = cara._proy(0.62, psi, 94)
        d = (f"M {f(x - 12 * k)} -94 Q {f(x + 8 * k)} -72 {f(x)} -52 L {f(x + 4 * k)} -22 "
             f"M {f(x - 12 * k)} -80 l {f(17 * k)} -6 M {f(x - 7 * k)} -64 l {f(17 * k)} -3")
        hijos.append(N("path", d=d, fill="none", stroke="#f0b7a0", stroke_width=o, stroke_linecap="round", opacity=vis))
    if "pintura" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.55, psi, 90)
            hijos.append(N("path", d=f"M {f(x - 24 * k)} 25 L {f(x + 20 * k)} 21 M {f(x - 18 * k)} 39 L {f(x + 14 * k)} 36",
                           fill="none", stroke="#f4ecd8", stroke_width=7, stroke_linecap="round", opacity=vis))
        hijos.append(N("path", d=f"M {f(cx)} -86 L {f(cx)} -52", fill="none", stroke="#e8452e", stroke_width=11,
                       stroke_linecap="round", opacity=1 if math.cos(psi) > 0.2 else 0))
    if "plumas" in ac:
        hijos.append(N("path", d=f"M -98 -52 Q {f(cx)} -92 98 -52", fill="none", stroke="#d9a53a",
                       stroke_width=11, stroke_linecap="round"))
        plumas = []
        for i, (x, ang, col) in enumerate(((-90, -38, "#1fb3a4"), (-72, -18, "#f2e6c8"), (-98, -62, "#e8452e"))):
            d = "M 0 0 C -20 -30 -14 -76 0 -98 C 14 -76 20 -30 0 0 Z"
            plumas.append(G(N("path", d=d, fill=col, stroke=TINTA, stroke_width=o * 0.7),
                            N("path", d="M 0 -6 L 0 -84", stroke=TINTA, stroke_width=2.5, fill="none"),
                            transform=f"translate({f(x + 14 * s)} -58) rotate({ang})"))
        hijos.append(G(*plumas))
    if "joyas" in ac:
        for lado in (-1, 1):
            x = 100 * math.sin(lado * math.pi / 2 + psi) - 26 * s
            vis = 1 if math.cos(lado * math.pi / 2 + psi) > -0.3 else 0
            hijos.append(N("circle", cx=x, cy=40, r=12, fill="none", stroke="#f4c83e", stroke_width=6, opacity=vis))
    if "panuelo" in ac:
        hijos.append(N("path", d="M -104 -40 C -112 -140 112 -140 104 -40 Q 0 -78 -104 -40 Z", fill="#b8282e",
                       stroke=TINTA, stroke_width=o * 1.1))
        x = -96 if s >= 0 else 96
        k = -1 if s >= 0 else 1
        hijos.append(N("path", d=f"M {x} -48 l {k * 40} 14 l {-k * 14} 12 l {k * 16} 22 l {-k * 36} -22 Z",
                       fill="#8c1f26", stroke=TINTA, stroke_width=o * 0.6))
    if "puro" in ac:
        x0, k = cx + 24, 1 if s >= -0.1 else -1
        humo_ = "".join(
            f'<circle cx="{f(x0 + k * 74)}" cy="62" r="7" fill="#eceaf2" opacity="0">'
            f'<animate attributeName="cy" dur="2.1s" begin="{f(-i * 0.7)}s" repeatCount="indefinite" values="62;-40"/>'
            f'<animate attributeName="r" dur="2.1s" begin="{f(-i * 0.7)}s" repeatCount="indefinite" values="7;24"/>'
            f'<animate attributeName="opacity" dur="2.1s" begin="{f(-i * 0.7)}s" repeatCount="indefinite" values="0.7;0"/>'
            '</circle>' for i in range(3))
        hijos.append(N("path", d=f"M {f(x0)} 61 L {f(x0 + k * 70)} 70", stroke=TINTA, stroke_width=24,
                       stroke_linecap="round", fill="none"))
        hijos.append(N("path", d=f"M {f(x0)} 61 L {f(x0 + k * 70)} 70", stroke="#8a5428", stroke_width=14,
                       stroke_linecap="round", fill="none"))
        hijos.append(N("circle", cx=x0 + k * 73, cy=70.5, r=8, fill="#ff8a2a", stroke=TINTA, stroke_width=3))
        hijos.append(N("g", extra=humo_))
    return G(*hijos)


def _torso(esq, uid, o, luz):
    base = _torso_base(esq, uid, o, luz)
    p = esq.p
    ac = p.accesorios
    extra = []
    if "tirantes" in ac:
        for s in (-1, 1):
            extra.append(rig._forma(esq, [(204, s * 0.9), (196, s * 1.9), (160, s * 1.9), (128, s * 1.3),
                                          (160, s * 0.86)], p.piel, o))
        extra.append(rig._forma(esq, [(204, -0.62), (158, 0), (204, 0.62)], p.piel, o))
    if "vientre" in ac:
        extra.append(rig._forma(esq, [(68, -1.6), (60, 0), (68, 1.6), (14, 1.6), (6, 0), (14, -1.6)], p.piel, o))
        q, v = rig._punto_torso(esq, 34, 0)
        extra.append(N("circle", cx=q[0], cy=q[1], r=4, fill=TINTA, opacity=v))
    if "joyas" in ac:
        collar = [(188, -0.7), (150, -0.3), (134, 0), (150, 0.3), (188, 0.7)]
        extra.append(rig._trazo(esq, collar, TINTA, 15))
        extra.append(rig._trazo(esq, collar, "#f4c83e", 8))
        for h, lat in ((122, 0), (133, -0.24), (133, 0.24)):
            q, v = rig._punto_torso(esq, h, lat, 1.05)
            extra.append(N("circle", cx=q[0], cy=q[1], r=9, fill="#1fb3a4", stroke=TINTA, stroke_width=4, opacity=v))
    if "chapa" in ac:
        extra.append(rig._trazo(esq, [(190, -0.5), (130, 0), (190, 0.5)], "#cfd6e4", 5))
        (x, y), v = rig._punto_torso(esq, 112, 0, 1.06)
        extra.append(N("rect", x=x - 12, y=y - 4, width=24, height=34, rx=8, fill="#dfe5f0", stroke=TINTA,
                       stroke_width=4, opacity=v))
    return G(base, G(*extra, clip_path=f"url(#{uid}t)"))


def _tatuaje(nivel, H_, C, M, r_h, r_c, r_m):
    """Bandas y colmillos tribales sobre el brazo; cada nivel suma a los anteriores."""
    def seg(a, b, ra, rb, t):
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
        p = lerp(a, b, t)
        return p, u, (-u[1], u[0]), ra + (rb - ra) * t, d

    def banda(a, b, ra, rb, t, grueso, activo):
        p, u, n, r, _ = seg(a, b, ra, rb, t)
        r *= 0.95
        g = r * grueso
        pts = [(p[0] + n[0] * r, p[1] + n[1] * r), (p[0] + u[0] * g * 0.8, p[1] + u[1] * g * 0.8),
               (p[0] - n[0] * r, p[1] - n[1] * r), (p[0] - n[0] * r - u[0] * g, p[1] - n[1] * r - u[1] * g),
               (p[0] - u[0] * g * 0.2, p[1] - u[1] * g * 0.2), (p[0] + n[0] * r - u[0] * g, p[1] + n[1] * r - u[1] * g)]
        d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
        return N("path", d=d, fill=TINTA_PIEL, opacity=1 if activo else 0)

    def colmillo(a, b, ra, rb, t, lado, activo):
        p, u, n, r, d = seg(a, b, ra, rb, t)
        r *= 0.95 * lado
        L = d * 0.2
        q = (p[0] + n[0] * r, p[1] + n[1] * r)
        pts = (f"M {f(q[0])} {f(q[1])} Q {f(p[0] + u[0] * L * 0.2)} {f(p[1] + u[1] * L * 0.2)} "
               f"{f(p[0] - n[0] * r * 0.1 + u[0] * L)} {f(p[1] - n[1] * r * 0.1 + u[1] * L)} "
               f"Q {f(p[0] + u[0] * L * 0.7 + n[0] * r * 0.5)} {f(p[1] + u[1] * L * 0.7 + n[1] * r * 0.5)} "
               f"{f(q[0] + u[0] * L * 0.85)} {f(q[1] + u[1] * L * 0.85)} Z")
        return N("path", d=pts, fill=TINTA_PIEL, opacity=1 if activo else 0)

    uno, dos, tres = nivel >= 1, nivel >= 2, nivel >= 3
    ante, brazo = (C, M, r_c, r_m), (H_, C, r_h, r_c)
    return [banda(*ante, 0.9, 0.55, uno), banda(*ante, 0.7, 0.4, uno),
            colmillo(*ante, 0.44, 1, uno), colmillo(*ante, 0.5, -1, uno),
            banda(*ante, 0.34, 0.5, dos), colmillo(*ante, 0.05, 1, dos), colmillo(*ante, 0.14, -1, dos),
            colmillo(*ante, 0.55, 1, dos),
            banda(*brazo, 0.9, 0.35, tres), banda(*brazo, 0.66, 0.6, tres),
            colmillo(*brazo, 0.66, 1, tres), colmillo(*brazo, 0.4, -1, tres), banda(*brazo, 0.47, 0.3, tres)]


def _brazo(esq, n, o, luz):
    g = _brazo_base(esq, n, o, luz)
    p = esq.p
    ac = p.accesorios
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    anc = 0.55 + 0.45 * p.corpulencia
    r_h, r_c, r_m = 27 * anc * h[2], 21 * anc * c[2], 16 * anc * m[2]
    nivel = max((int(a[4]) for a in ac if a.startswith("tatu")), default=0)
    capa = []
    if nivel and n == "b":
        capa.append(N("g", _tatuaje(nivel, H_, C, M, r_h, r_c, r_m)))
    if "manga_corta" in ac:
        fin = lerp(H_, C, 0.36)
        capa.append(union([(H_, r_h * 1.06, fin, r_h * 0.98)], p.color, o * 0.8,
                          sombra=(oscuro(p.color, 0.3), -luz * 0.5, 0.2)))
    g.hijos[-1:-1] = capa            # por debajo de la mano
    return g


_claves_base = Actor.fotogramas_clave


def _claves_ligeras(actor, pasos=5):
    """Con muchos gestos bastan menos intermedios: el SVG no engorda."""
    n = len(actor.claves)
    return _claves_base(actor, 4 if n <= 1 else 2 if n <= 4 else 1)


Actor.fotogramas_clave = _claves_ligeras
rig._torso, rig._brazo = _torso, _brazo
cara._accesorios, cara.pelo_delante = _accesorios, pelo_delante


# ============================================================ piezas comunes

def _p(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    return escenarios._path(d, fill, borde, color, op, extra)


def _r(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    return escenarios._rect(x, y, w, h, fill, borde, rx, extra, op)


def _c(x, y, r, fill, borde=0, extra="", op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b} opacity="{f(op)}">{extra}</circle>'


def _e(x, y, rx, ry, fill, borde=0, op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b} opacity="{f(op)}"/>'


def _lienzo(uid, *colores):
    paradas = [(i / (len(colores) - 1), c) for i, c in enumerate(colores)]
    return escenarios._grad(f"{uid}bg", paradas) + _r(-160, -200, W + 320, H + 400, f"url(#{uid}bg)")


def _mueve(dur, tiempos, valores, contenido, curva="0.16 1 0.3 1"):
    return f'<g>{transforma("translate", tiempos, valores, dur, curva)}{contenido}</g>'


def _gira(dur, tiempos, angulos, cx, cy, contenido, curva="0.65 0 0.35 1"):
    return f'<g>{transforma("rotate", tiempos, [f"{a} {cx} {cy}" for a in angulos], dur, curva)}{contenido}</g>'


def _aparece(dur, t, contenido, largo=0.25, hasta=1):
    return f'<g opacity="0">{anima("opacity", [0, t, min(dur, t + largo)], [0, 0, hasta], dur)}{contenido}</g>'


def _brota(dur, t, x, y, contenido):
    """Entra creciendo desde (x, y) y apareciendo."""
    return (f'<g transform="translate({x} {y})"><g>{transforma("scale", [0, t, t + 0.22, t + 0.36], [0.3, 0.3, 1.1, 1], dur)}'
            f'<g transform="translate({-x} {-y})">{_aparece(dur, t, contenido, 0.14)}</g></g></g>')


def _tramo(dur, t0, t1, contenido):
    """Visible solo entre t0 y t1 (corte seco)."""
    ts, vs = [0.0], ["1" if t0 <= 0 else "0"]
    if t0 > 0:
        ts.append(t0)
        vs.append("1")
    if t1 < dur:
        ts.append(t1)
        vs.append("0")
    kt = ";".join(f"{t / dur:.4f}" for t in ts)
    return (f'<g opacity="{vs[0]}"><animate attributeName="opacity" dur="{f(dur)}s" fill="freeze" calcMode="discrete" '
            f'keyTimes="{kt}" values="{";".join(vs)}"/>{contenido}</g>')


def _destello(t, dur, color="#fff0c0", pico=0.7):
    return (f'<rect x="-160" y="-200" width="{W + 320}" height="{H + 400}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.05, t + 0.32], [0, 0, pico, 0], dur)}</rect>')


def estrella(x, y, r1, r2, n, color, borde=0, giro=0.0):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n + giro
        r = r1 if i % 2 == 0 else r2
        pts.append(f"{f(x + r * math.cos(a))} {f(y + r * math.sin(a))}")
    return _p("M " + " L ".join(pts) + " Z", color, borde)


def fogonazo(uid, x, y, t, dur, r=90):
    nucleo = estrella(x, y, r, r * 0.42, 9, "#ffd23e", 7) + estrella(x, y, r * 0.55, r * 0.26, 7, "#fffbe8")
    return (f'<g opacity="0">{anima("opacity", [0, t, t + 0.04, t + 0.22, t + 0.36], [0, 0, 1, 0.9, 0], dur)}'
            + brillo(uid, x, y, r * 3, r * 3, "#ffcf5a", 0.85) + nucleo + "</g>")


def cuerpo(uid, dur, actor, enc):
    """Un actor suelto (con su propio prefijo de ids) para componerlo a mano."""
    return Plano(uid, dur)._actor(0, actor, enc)


def en(actor, x, y, s):
    """Encuadre que pone el centro de la cabeza (pose final) en (x, y)."""
    c = actor.esqueleto().marca("cabeza")
    return Encuadre(x - c[0] * s, y - c[1] * s, s)


def mano_en(actor, enc, lado="b"):
    return enc.punto(actor.esqueleto().marca(f"mano_{lado}"))


def sombra(x, y, rx, op=0.35):
    return _e(x, y + 6, rx, rx * .14, "#0a0610", 0, op)


def quieto(p, pose, giro=0, expr="neutral", **kw):
    return Actor(p, pose, Vista(giro=giro), expr, **kw)


def antebrazo(codo, muneca, piel, s, forma="abierta", espejo=1, manga=None, nivel=0):
    """Antebrazo y mano en coordenadas del lienzo, para pasar por delante."""
    o = 5.5 * s
    ang = math.atan2(muneca[1] - codo[1], muneca[0] - codo[0])
    hijos = [union([(codo, 34 * s, muneca, 21 * s)], manga or piel, o, sombra=(oscuro(manga or piel, .3), 0, .5))]
    if nivel:
        hijos.append(G(*_tatuaje(nivel, codo, codo, muneca, 34 * s, 34 * s, 21 * s)))
    hijos.append(manos.mano(forma, muneca, ang, espejo, s * 1.15, piel, o, oscuro(piel, .2)))
    return escribir([G(*hijos)])


def llama(x, y, s, fase=0.0):
    partes = ""
    for d, c, p in (("M -60 0 C -70 -60 -30 -80 -28 -140 C 0 -100 4 -120 14 -180 C 34 -110 76 -80 60 0 Z", "#e0491c", .55),
                    ("M -38 0 C -44 -40 -14 -54 -10 -96 C 8 -66 18 -76 24 -108 C 34 -70 48 -50 38 0 Z", "#f7a02a", .42),
                    ("M -20 0 C -22 -24 -4 -32 0 -58 C 10 -34 24 -26 20 0 Z", "#ffe16a", .34)):
        partes += f'<g>{ciclo("scale", ["1 1", "0.9 1.18", "1.08 0.9", "1 1"], p, fase)}{_p(d, c, 5 if c == "#e0491c" else 0)}</g>'
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{partes}</g>'


def antorcha(uid, x, y, alto=260, s=0.7, fase=0.0):
    return (brillo(f"{uid}an", x, y - 50, 240 * s, 260 * s, "#ff9a30", .65, None)
            + _r(x - 13 * s, y, 26 * s, alto, "#6a3c1e", 6) + _r(x - 28 * s, y - 8, 56 * s, 30 * s, "#3a2014", 6)
            + llama(x, y, s, fase))


def brasas(semilla, n=28, y0=300, y1=1300):
    return polvo(semilla, n, "#ffb040", y0, y1, 1.0)


def palmera(x, y, alto, giro=1, color="#1f9a58", tronco="#9a6a3a", fase=0.0, cocos=True):
    tx, ty = x + giro * alto * .16, y - alto
    out = _p(f"M {f(x - 20)} {f(y)} Q {f(x - 6)} {f(y - alto * .55)} {f(tx - 9)} {f(ty)} L {f(tx + 11)} {f(ty)} "
             f"Q {f(x + 26)} {f(y - alto * .55)} {f(x + 24)} {f(y)} Z", tronco, 7)
    hojas = ""
    for i, (dx, dy) in enumerate(((-.42, .06), (-.3, -.18), (0, -.27), (.3, -.18), (.44, .08), (-.22, .2), (.24, .22))):
        ex, ey = tx + dx * alto, ty + dy * alto
        cx, cy = tx + dx * alto * .4, ty + dy * alto * .4 - alto * .17
        hojas += _p(f"M {f(tx)} {f(ty)} Q {f(cx)} {f(cy)} {f(ex)} {f(ey)} Q {f(cx + 8)} {f(cy + alto * .13)} {f(tx)} {f(ty + 14)} Z",
                    claro(color, .16) if i % 2 else color, 6)
    if cocos:
        hojas += _c(tx - 14, ty + 14, 17, "#7a4a24", 6) + _c(tx + 18, ty + 16, 17, "#7a4a24", 6)
    giro_ = ciclo("rotate", [f"-2 {f(tx)} {f(ty)}", f"2 {f(tx)} {f(ty)}", f"-2 {f(tx)} {f(ty)}"], 3.0, fase)
    return out + f"<g>{giro_}{hojas}</g>"


def hojazo(x, y, largo, ang, color, fase=0.0, ancho=0.3):
    """Hoja grande de selva (primer término y matorrales)."""
    w = largo * ancho
    d = (f"M 0 0 C {f(largo * .2)} {f(-w)} {f(largo * .7)} {f(-w * .9)} {f(largo)} 0 "
         f"C {f(largo * .7)} {f(w * .9)} {f(largo * .2)} {f(w)} 0 0 Z")
    nervio = f"M 0 0 Q {f(largo * .5)} {f(-w * .12)} {f(largo * .9)} 0"
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)})"><g>{ciclo("rotate", ["-2", "2.4", "-2"], 2.6, fase)}'
            + _p(d, color, 7) + _p(nervio, borde=5, color=claro(color, .28)) + "</g></g>")


def mata(x, y, s, color="#14704a", fase=0.0):
    out = ""
    for i, a in enumerate((-160, -125, -90, -55, -20)):
        out += hojazo(x, y, 200 * s * (1.1 if a == -90 else 1), a, claro(color, .12) if i % 2 else color, fase + i * .3)
    return out


def cascada(uid, x, y0, y1, w):
    out = _r(x - w / 2, y0, w, y1 - y0, "#8fe6e4", 6, 18) + _r(x - w * .22, y0 + 8, w * .2, y1 - y0 - 16, "#e4fffb", 0, 8)
    rnd = random.Random(int(x))
    for i in range(9):
        xx = x + rnd.uniform(-.4, .4) * w
        out += (f'<path d="M {f(xx)} {y0 + 8} V {y1 - 8}" stroke="#ffffff" stroke-width="6" stroke-linecap="round" '
                f'stroke-dasharray="40 130" opacity="0.85"><animate attributeName="stroke-dashoffset" '
                f'dur="{f(rnd.uniform(.6, .95))}s" repeatCount="indefinite" values="170;0"/></path>')
    return out + niebla(f"{uid}ca{int(x)}", int(x) % 31 + 1, y1, "#f0fffd", .7, 2, 30) + _e(x, y1, w * .9, 24, "#d8fbf8", 6)


# ================================================================ escenarios

def capas(fondo, medio="", frente=""):
    return escenarios.Capas(fondo, medio, frente)


def playa_dia(uid, hz=760, yate=True):
    f_ = [_lienzo(uid, "#1f8fd8", "#59cdea", "#bdf3ee"), brillo(uid, 790, 260, 260, 260, "#fff6b0", .9),
          _c(790, 260, 74, "#fff3a8")]
    for i, (x, y) in enumerate(((150, 250), (560, 420), (900, 520))):
        f_.append(f'<g opacity=".85">{ciclo("translate", ["0 0", "30 0", "0 0"], 6, i)}'
                  + _e(x, y, 110, 26, "#ffffff") + _e(x + 46, y - 20, 62, 30, "#ffffff") + "</g>")
    m = [_p(f"M 20 {hz} C 120 {hz - 160} 230 {hz - 90} 300 {hz} Z", "#1f8a5a", 7),
         _r(-160, hz, W + 320, 240, "#17b3b8", 7), _r(-160, hz + 6, W + 320, 60, "#0f8fae")]
    rnd = random.Random(7)
    for i in range(34):
        x, y = rnd.uniform(-60, 1040), rnd.uniform(hz + 20, hz + 220)
        m.append(f'<path d="M {f(x)} {f(y)} h {f(rnd.uniform(30, 80))}" stroke="#aef5ee" stroke-width="6" '
                 f'stroke-linecap="round">{ciclo("translate", ["0 0", "26 0", "0 0"], rnd.uniform(1.4, 2.4), i * .1)}</path>')
    if yate:
        m.append(f'<g>{ciclo("translate", ["0 0", "-20 6", "0 0"], 3.2)}'
                 + _p(f"M 560 {hz + 30} H 850 L 800 {hz + 84} H 600 Z", "#ffffff", 7)
                 + _p(f"M 640 {hz + 30} L 664 {hz - 20} H 764 L 790 {hz + 30} Z", "#f0ece0", 7)
                 + _r(680, hz - 4, 76, 20, "#2a4a6a", 0, 6) + "</g>")
    m.append(_p(f"M -160 {hz + 240} Q 420 {hz + 180} 1190 {hz + 260} V 1800 H -160 Z", "#fbeec0", 9))
    m.append(_p(f"M -160 {hz + 244} Q 420 {hz + 184} 1190 {hz + 264}", borde=18, color="#ffffff"))
    m.append(palmera(70, hz + 330, 640, 1, fase=.4) + palmera(1010, hz + 290, 480, -1, "#177a50", fase=1.3))
    return capas("".join(f_), "".join(m))


def selva(uid, noche=False, hz=900, cascadas=((640, 360),)):
    cielo = ("#0b1638", "#173a52", "#1f5a58") if noche else ("#2fb6d8", "#8fe8d8", "#e8fbd0")
    tonos = ("#123e48", "#0f4e46", "#0c5a3c", "#0a4430") if noche else ("#2fae8a", "#1f9a68", "#15804a", "#0f6a3a")
    f_ = [_lienzo(uid, *cielo)]
    if noche:
        f_.append(brillo(uid, 800, 270, 200, 200, "#cfe8ff", .7) + _c(800, 270, 54, "#eaf6ff"))
    f_.append(_p(f"M -160 {hz - 250} L 60 {hz - 560} L 270 {hz - 300} L 470 {hz - 640} L 820 {hz - 600} L 900 {hz - 420} "
                 f"L 1200 {hz - 520} V {hz} H -160 Z", tonos[0], 7))
    rnd = random.Random(len(uid) + hz)
    m = []
    for fila, color in enumerate(tonos[1:3]):
        base = hz - 260 + fila * 190
        d = f"M -160 {hz + 200} V {base}"
        x = -160
        while x < 1180:
            paso = rnd.uniform(90, 150)
            d += f" Q {f(x + paso / 2)} {f(base - rnd.uniform(60, 130))} {f(x + paso)} {f(base + rnd.uniform(-30, 30))}"
            x += paso
        m.append(_p(d + f" V {hz + 200} Z", color, 7))
        if fila == 0:
            for cx, alto in cascadas:
                m.append(_p(f"M {cx - 130} {hz + 40} L {cx - 100} {hz - alto - 40} L {cx + 90} {hz - alto - 50} "
                            f"L {cx + 140} {hz + 40} Z", "#2c5a60" if noche else "#5a8a78", 8))
                m.append(cascada(uid, cx, hz - alto - 30, hz - 10, 96))
    m.append(_p(f"M -160 {hz} Q 400 {hz - 40} 1200 {hz + 10} V 1800 H -160 Z", tonos[3], 9))
    m.append(_p(f"M 340 1800 Q 470 {hz + 160} 520 {hz - 6} L 600 {hz - 4} Q 640 {hz + 200} 820 1800 Z",
                "#3a4a40" if noche else "#d9bc7a", 6))
    m.append(palmera(110, hz + 20, 470, 1, tonos[2], "#5a4028" if noche else "#9a6a3a", .2, False))
    m.append(palmera(950, hz + 40, 540, -1, tonos[1], "#5a4028" if noche else "#9a6a3a", 1.0, False))
    m.append(mata(40, hz + 90, 1.1, tonos[2], .3) + mata(990, hz + 130, 1.2, tonos[1], 1.1))
    osc = "#072a24" if noche else "#0a4a2c"
    fr = (hojazo(-60, 1560, 420, -52, osc, .2) + hojazo(-40, 1420, 340, -14, osc, .9)
          + hojazo(1080, 1600, 460, -128, osc, .5) + hojazo(1090, 1400, 320, -168, osc, 1.4))
    return capas("".join(f_), "".join(m), fr)


def bambu(x, y0, y1, w=30, color="#c89a4a"):
    out = _r(x - w / 2, y0, w, y1 - y0, color, 7, 10) + _r(x - w * .22, y0 + 10, w * .16, y1 - y0 - 20, claro(color, .35))
    for y in range(int(y0) + 70, int(y1) - 20, 130):
        out += _r(x - w / 2 - 5, y, w + 10, 16, oscuro(color, .2), 5, 6)
    return out


def jaula(x0, x1, y0, y1, n=6, color="#c89a4a"):
    paso = (x1 - x0) / (n - 1)
    out = "".join(bambu(x0 + i * paso, y0, y1, 30, color) for i in range(n))
    for y in (y0 + 20, y1 - 50):
        out += _r(x0 - 34, y, x1 - x0 + 68, 34, oscuro(color, .12), 7, 12)
        for i in range(n):
            x = x0 + i * paso
            out += _p(f"M {f(x - 17)} {y} l 34 34 M {f(x + 17)} {y} l -34 34", borde=6, color="#5a3418")
    return out


def campamento(uid, hz=880):
    f_ = [_lienzo(uid, "#1a0b30", "#4a1438", "#a8321e", "#e86a22"), brillo(uid, 512, hz - 60, 640, 380, "#ff8a20", .65)]
    rnd = random.Random(4)
    f_ += [_c(rnd.uniform(0, W), rnd.uniform(80, 420), rnd.uniform(1.5, 3.5), "#ffe8c0", op=.8) for _ in range(30)]
    m = [palmera(80, hz, 460, 1, "#22102a", "#22102a", .3, False), palmera(940, hz, 520, -1, "#22102a", "#22102a", 1.2, False)]
    for x, w, h in ((60, 300, 180), (690, 320, 210)):
        m.append(_p(f"M {x} {hz} V {hz - h} L {x + w / 2} {hz - h - 110} L {x + w} {hz - h} V {hz} Z", "#4a1e28", 8))
        m.append(_p(f"M {x - 20} {hz - h + 6} L {x + w / 2} {hz - h - 118} L {x + w + 20} {hz - h + 6}", borde=18, color="#2c1020"))
        m.append(_r(x + w / 2 - 34, hz - 120, 68, 120, "#f7a02a", 8))
    m.append(_p(f"M -160 {hz} Q 500 {hz - 30} 1200 {hz} V 1800 H -160 Z", "#6a2a22", 9))
    m.append(_p(f"M -160 {hz + 150} Q 500 {hz + 120} 1200 {hz + 160} V 1800 H -160 Z", "#52201e"))
    return capas("".join(f_), "".join(m))


def templo(uid, hz=950, arco=""):
    """Templo tribal: sillares, ídolos y braseros. `arco` pinta lo que se ve por la puerta."""
    f_ = [_lienzo(uid, "#2a0e1c", "#6a1e1e", "#a8401e")]
    rnd = random.Random(9)
    for fila, y in enumerate(range(-100, hz, 118)):
        x = -160 + (fila % 2) * 90
        while x < 1200:
            w = rnd.uniform(150, 230)
            f_.append(_r(x, y, w, 112, rnd.choice(("#6a2c24", "#76322a", "#5c2420")), 6, 16))
            x += w + 6
    f_.append(brillo(uid, 512, hz - 260, 560, 520, "#ffb040", .55))
    hueco = f"M 262 {hz} V {hz - 460} Q 512 {hz - 760} 762 {hz - 460} V {hz} Z"
    if arco:
        f_.append(f'<defs><clipPath id="{uid}arco"><path d="{hueco}"/></clipPath></defs>'
                  f'<g clip-path="url(#{uid}arco)">{arco}</g>' + _p(hueco, borde=34, color="#c8823a")
                  + _p(hueco, borde=10))
    m = []
    for x in (110, 914):
        m.append(_r(x - 70, hz - 640, 140, 660, "#8a4a2c", 9, 10))
        for i, y in enumerate((hz - 570, hz - 370, hz - 170)):
            m.append(_r(x - 56, y - 50, 112, 150, "#a86234", 7, 22)
                     + _e(x - 24, y, 17, 12, "#ffd23e", 6) + _e(x + 24, y, 17, 12, "#ffd23e", 6)
                     + _p(f"M {x - 34} {y + 46} h 68 l -12 26 h -44 Z", "#3a1410", 6)
                     + _p(f"M {x - 44} {y - 22} l 34 14 M {x + 44} {y - 22} l -34 14", borde=9))
    m.append(_p(f"M -160 {hz} H 1200 V 1800 H -160 Z", "#4a1c1a", 9))
    for i, y in enumerate((hz + 40, hz + 140, hz + 280)):
        m.append(_p(f"M -160 {y} H 1200", borde=8, color="#8a3a28"))
    m.append(antorcha(uid + "i", 232, hz - 300, 320, .8, .1) + antorcha(uid + "d", 792, hz - 300, 320, .8, .7))
    return capas("".join(f_), "".join(m))


def playa_ocaso(uid, hz=720):
    f_ = [_lienzo(uid, "#3a2a78", "#c8426a", "#ff8a3a", "#ffd070"), brillo(uid, 420, hz - 30, 480, 330, "#ffe29a", .9),
          _c(420, hz - 10, 112, "#fff0a8")]
    for i, (x, y) in enumerate(((200, 330), (760, 440), (420, 520))):
        f_.append(f'<g opacity=".6">{ciclo("translate", ["0 0", "34 0", "0 0"], 6, i)}' + _e(x, y, 180, 20, "#ffc0a0") + "</g>")
    m = [_r(-160, hz, W + 320, 280, "#2a6a94", 7)]
    rnd = random.Random(12)
    for i in range(38):
        x, y = rnd.uniform(-60, 1040), rnd.uniform(hz + 14, hz + 260)
        m.append(f'<path d="M {f(x)} {f(y)} h {f(rnd.uniform(30, 80))}" stroke="{"#ffd070" if 280 < x < 560 else "#7ac0d8"}" '
                 f'stroke-width="6" stroke-linecap="round">{ciclo("translate", ["0 0", "24 0", "0 0"], rnd.uniform(1.5, 2.6), i * .1)}</path>')
    m.append(_p(f"M -160 {hz + 270} Q 420 {hz + 220} 1190 {hz + 290} V 1800 H -160 Z", "#f0b868", 9))
    m.append(_p(f"M -160 {hz + 276} Q 420 {hz + 226} 1190 {hz + 296}", borde=14, color="#fff0d8"))
    return capas("".join(f_), "".join(m))


def cielo_isla(uid):
    f_ = [_lienzo(uid, "#1668c8", "#3fb8ea", "#c8f6f0"), brillo(uid, 180, 260, 280, 280, "#fff6b0", .9),
          _c(180, 260, 66, "#fff3a8")]
    m = [_r(-160, 920, W + 320, 1000, "#12a8b8", 7)]
    rnd = random.Random(31)
    for i in range(34):
        x, y = rnd.uniform(-60, 1040), rnd.uniform(940, 1500)
        m.append(f'<path d="M {f(x)} {f(y)} h {f(rnd.uniform(25, 60))}" stroke="#b8f6ee" stroke-width="5" '
                 f'stroke-linecap="round">{ciclo("translate", ["0 0", "18 0", "0 0"], rnd.uniform(1.6, 2.6), i * .1)}</path>')
    m.append(_p("M 40 1130 C 90 1040 240 990 380 1000 C 450 940 640 930 720 990 C 860 990 990 1060 990 1140 "
                "C 900 1250 640 1250 520 1230 C 340 1290 100 1240 40 1130 Z", "#fbeec0", 9))
    m.append(_p("M 110 1120 C 160 1040 280 1020 380 1040 C 450 960 620 960 700 1020 C 820 1020 920 1070 910 1130 "
                "C 800 1200 620 1200 520 1180 C 350 1240 180 1210 110 1120 Z", "#1a8a4c", 8))
    m.append(_p("M 370 1090 L 520 850 L 570 930 L 620 880 L 750 1100 Z", "#0f6a40", 8))
    m.append(_p("M 545 900 Q 575 960 540 1010 Q 500 1060 540 1110 Q 570 1150 560 1190", borde=26, color="#0f6a40")
             + _p("M 545 900 Q 575 960 540 1010 Q 500 1060 540 1110 Q 570 1150 560 1190", borde=14, color="#8fe6e4"))
    for x, y, a in ((200, 1110, 150), (300, 1180, 120), (800, 1120, 140), (880, 1150, 100), (440, 1150, 110)):
        m.append(palmera(x, y, a, 1 if x < 500 else -1, "#0f7a44", fase=x / 300))
    for i, (x, y) in enumerate(((90, 560), (830, 720), (520, 250))):
        m.append(f'<g>{transforma("translate", [0, 4.8], ["0 40", "0 -190"], 4.8)}'
                 + _e(x, y + 120, 130, 32, "#ffffff", 0, .9) + _e(x + 60, y + 96, 70, 36, "#ffffff", 0, .9) + "</g>")
    return capas("".join(f_), "".join(m))


# =================================================================== planos

def rifle(x, y, ang, s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)}) scale({f(s)})">'
            + _p("M -130 -6 L -70 -20 H 60 V -30 H 80 V -20 H 190 V -4 H 60 L 40 4 L 52 56 L 22 62 L 6 6 H -60 L -130 34 Z",
                 "#2f3242", 7) + _p("M -126 -4 L -72 -16 V 4 L -126 26 Z", "#8a5428", 5) + "</g>")


def machete(x, y, ang, s=1.0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)}) scale({f(s)})">'
            + _p("M 20 -14 L 190 -30 Q 236 -20 224 14 Q 130 26 20 14 Z", "#d5deea", 7)
            + _p("M 40 0 L 200 -10", borde=5, color="#ffffff") + _r(-44, -13, 66, 28, "#5a3418", 6, 10) + "</g>")


def mochila_paracaidas(x, y, s, color, fase, dur, entra):
    """Campana con cordajes sobre la cabeza de quien cae (x, y = su cabeza)."""
    r = 150 * s
    cy = y - 230 * s
    d = (f"M {f(x - r)} {f(cy)} C {f(x - r)} {f(cy - r * 1.05)} {f(x + r)} {f(cy - r * 1.05)} {f(x + r)} {f(cy)} "
         f"Q {f(x + r * .66)} {f(cy - 30 * s)} {f(x + r * .33)} {f(cy)} Q {f(x)} {f(cy - 30 * s)} {f(x - r * .33)} {f(cy)} "
         f"Q {f(x - r * .66)} {f(cy - 30 * s)} {f(x - r)} {f(cy)} Z")
    cuerdas = "".join(f"M {f(x + k * r)} {f(cy)} L {f(x + k * 45 * s)} {f(y + 130 * s)} " for k in (-1, -.33, .33, 1))
    gajo = (f"M {f(x - r * .33)} {f(cy)} C {f(x - r * .3)} {f(cy - r * .9)} {f(x + r * .3)} {f(cy - r * .9)} "
            f"{f(x + r * .33)} {f(cy)} Q {f(x)} {f(cy - 30 * s)} {f(x - r * .33)} {f(cy)} Z")
    return _p(cuerdas, borde=4) + _p(d, color, 8) + _p(gajo, "#fff4e0", 6)


def S001():
    """Gancho: Jason, feliz y sin un solo tatuaje, brinda en la playa de lujo."""
    u, dur = "S001", DUR["S001"]
    base = POSES["de_pie"].con(brazo_a=((14, 6), (10, 30)), brazo_b=((28, 26), (48, 80)), mano_b="sujeta")
    alto = base.con(brazo_b=((46, 34), (148, 30)), cabeza_ladeo=6, cabeza_giro=4)
    a = Actor(jason(0), base, Vista(giro=4), "feliz", claves=[(0.05, {}), (0.6, {"pose": alto, "expresion": SONRIE})],
              parpadeos=(1.5,), borde="#fff0a8", luz=1)
    enc = en(a, 440, 660, 1.55)
    # la copa sigue a la mano
    fin = mano_en(a, enc)
    ini = enc.punto(a.esqueleto(a.estados()[0][1]).marca("mano_b"))
    x, y = fin
    copa = (_p(f"M {x - 46} {y - 118} H {x + 56} L {x + 34} {y - 10} H {x - 24} Z", "#ff9a3a", 8)
            + _p(f"M {x - 40} {y - 92} H {x + 50}", borde=7, color="#ffe08a")
            + _p(f"M {x + 14} {y - 112} L {x + 54} {y - 196}", borde=9, color="#ffffff")
            + _p(f"M {x - 64} {y - 140} Q {x - 30} {y - 214} {x + 20} {y - 160} Z", "#ea4f8c", 7)
            + _p(f"M {x - 30} {y - 186} L {x - 14} {y - 112}", borde=6))
    copa = _mueve(dur, [0, 0.05, 0.6], [f"{f(ini[0] - x)} {f(ini[1] - y)}"] * 2 + ["0 0"], copa, "0.65 0 0.35 1")
    chispa = _brota(dur, 0.7, x - 80, y - 190, estrella(x - 80, y - 190, 46, 12, 4, "#fffbe0", 4))
    return Plano(u, dur, playa_dia(u), actores=[(a, enc), (copa + chispa, None)],
                 atmosfera=polvo(1, 22, "#fff6c0", 240, 1200, .7),
                 rotulos=[rotulo("JASON BRODY", 310, 82, t=0.3)], vineta=.34, foco=(460, 700), t_foto=1.6)


def _retrato_grande(uid, dur, antes):
    """Primerísimo plano de Jason: antes (playa) o después (selva de noche)."""
    nivel = 0 if antes else 3
    p = jason(nivel)
    pose = POSES["de_pie"].con(brazo_a=((20, 0), (8, 4)), brazo_b=((34, 0), (10, 4)))
    a = Actor(p, pose, Vista(), SONRIE if antes else INTENSO, (0, 0), parpadeos=(0.6,) if antes else (2.6,),
              borde="#fff0a8" if antes else "#ff7a3a", luz=1)
    enc = en(a, 512, 700, 3.5)
    g = cuerpo(uid + ("a" if antes else "d"), dur, a, enc)
    pintura = ""
    if not antes:
        pintura = (_p("M 270 776 L 388 760 M 290 818 L 380 808 M 754 776 L 636 760 M 734 818 L 644 808",
                      borde=20, color="#1d1a30", op=.9)
                   + _p("M 660 470 l 70 66 M 690 456 l 30 30", borde=9, color="#b0503c"))
    fondo = (_lienzo(uid + "a", "#2aa8e0", "#8fe4ee", "#fbeec0") + brillo(uid + "a", 160, 300, 360, 360, "#fff6b0", .95)
             + palmera(60, 1300, 800, 1, fase=.3) + palmera(980, 1280, 640, -1, "#177a50", fase=1.0)) if antes else (
        _lienzo(uid + "d", "#1a0b30", "#7a1e24", "#e8601e") + brillo(uid + "d", 512, 900, 620, 620, "#ff9a30", .7)
        + mata(60, 1250, 2.0, "#160a22", .2) + mata(970, 1250, 2.0, "#160a22", 1.0))
    if not antes:
        pintura += antebrazo((1090, 1420), (880, 1075), JASON.piel, 2.3, "puno", -1, nivel=2)
    return fondo + g + pintura


def S002():
    """Primerísimo: la misma cara partida en dos; la isla barre al turista y deja al guerrero."""
    u, dur = "S002", DUR["S002"]
    ts, xs = [0, 0.1, 0.9, 1.5, 2.3], [1110, 1110, 512, 512, -90]
    clip = (f'<defs><clipPath id="{u}barre"><rect x="{xs[0]}" y="-200" width="1400" height="1900">'
            f'{anima("x", ts, xs, dur)}</rect></clipPath></defs>')
    filo = (f'<g>{transforma("translate", ts, [f"{x} 0" for x in xs], dur)}'
            + _p("M 0 -200 V 1700", borde=30) + _p("M 0 -200 V 1700", borde=16, color="#ffd23e") + "</g>")
    todo = (_retrato_grande(u, dur, True) + clip
            + f'<g clip-path="url(#{u}barre)">{_retrato_grande(u, dur, False)}</g>' + filo)
    return Plano(u, dur, capas(""), actores=[(todo, None)], atmosfera=brasas(2, 18),
                 vineta=.5, foco=(512, 720), t_foto=1.2)


def S003():
    """Gran general: cuatro paracaídas caen sobre la isla."""
    u, dur = "S003", DUR["S003"]
    aire = POSES["de_pie"].con(brazo_a=((100, 0), (170, 0)), brazo_b=((100, 0), (170, 0)), mano_a="puno", mano_b="puno",
                               pierna_a=((18, 10), (6, -20)), pierna_b=((12, 26), (4, -8)))
    saluda = aire.con(brazo_b=((96, 10), (140, 10)), mano_b="abierta")
    gente = ((jason(0), 512, 640, .5, "#e8452e", saluda, SONRIE, 8),
             (LIZA, 215, 540, .37, "#ffd23e", aire, "feliz", 14),
             (OLIVER, 800, 470, .34, "#ea5f8c", aire, "sorpresa", -16),
             (KEITH, 745, 830, .29, "#8a5fd0", aire, "feliz", -10))
    capa = []
    for i, (p, x, y, s, color, pose, expr, giro) in enumerate(gente):
        a = Actor(p, pose, Vista(giro=giro), expr, parpadeos=(1.1 + i * .5,), fase=i * .6)
        enc = en(a, x, y, s)
        g = mochila_paracaidas(x, y, s * 1.9 * .72, color, i, dur, 0) + cuerpo(f"{u}p{i}", dur, a, enc)
        vaiven = ciclo("rotate", [f"-4 {x} {y - 160}", f"4 {x} {y - 160}", f"-4 {x} {y - 160}"], 2.4, i * .5)
        cae = transforma("translate", [0, dur], [f"{(i % 2) * 40 - 20} -70", "0 70"], dur, "0.3 0.5 0.6 1")
        capa.append(f"<g>{cae}<g>{vaiven}{g}</g></g>")
    avion = (f'<g>{transforma("translate", [0, dur], ["620 250", "1150 200"], dur, "0.3 0.2 0.7 0.8")}'
             + _p("M -80 0 Q -20 -26 70 -10 Q 96 0 70 10 Q -20 22 -80 0 Z", "#f4f0e4", 7)
             + _p("M -10 -4 L -44 -54 H -18 L 26 -8 Z M -70 -4 L -92 -36 H -74 L -50 -8 Z", "#e8452e", 6) + "</g>")
    return Plano(u, dur, cielo_isla(u), actores=[(avion, None)] + [(c, None) for c in capa[::-1]],
                 vineta=.34, foco=(512, 700), t_foto=1.8)


def S004():
    """Picado: los cuatro de rodillas, rodeados por los piratas que se ciernen sobre ellos."""
    u, dur = "S004", DUR["S004"]
    rod = POSES["de_rodillas"].con(brazo_a=((82, 20), (170, 20)), brazo_b=((82, 20), (170, 20)), mano_a="abierta",
                                   mano_b="abierta")
    presos = []
    for i, (p, x, y, s, giro) in enumerate(((LIZA, 300, 650, .75, 18), (KEITH, 730, 650, .75, -18),
                                            (OLIVER, 395, 800, .84, 10), (jason(0), 635, 810, .88, -12))):
        a = Actor(p, rod, Vista(giro=giro, picado=22), "miedo", (0.5 if x < 512 else -0.5, -0.8),
                  parpadeos=(1.0 + i * .4,), fase=i * .5,
                  claves=[(0.05, {"pose": rod.con(cabeza_baja=6)}), (0.5, {"pose": rod.con(cabeza_baja=-10)})])
        enc = en(a, x, y, s)
        presos.append(sombra(x, enc.y, 120 * s, .4) + cuerpo(f"{u}p{i}", dur, a, enc))
    piratas, armas = [], ""
    for i, (x, lado, giro) in enumerate(((215, 1, 24), (815, -1, -24))):
        a = quieto(PIRATA, POSES["de_pie"].con(brazo_a=((30, 30), (20, 80)), brazo_b=((30, 30), (20, 80)),
                                                mano_a="puno", mano_b="puno"), giro, "furia",
                   parpadeos=(), penumbra=.3, borde="#ff8a2a", luz=lado)
        g = cuerpo(f"{u}m{i}", dur, a, en(a, x, 400, .95))
        armas += (f'<g>{ciclo("translate", ["0 0", f"{lado * 10} 5", "0 0"], 1.3, i * .4)}'
                  + rifle(x + lado * 95, 515, 14 if lado > 0 else 166, 1.05) + "</g>")
        entra = transforma("translate", [0, 0.05, 0.6], [f"{-lado * 300} 40"] * 2 + ["0 0"], dur, "0.16 1 0.3 1")
        piratas.append(f"<g>{entra}{g}</g>")
    linterna = (f'<g opacity=".3">{ciclo("rotate", ["-8 512 100", "8 512 100", "-8 512 100"], 2.2)}'
                + _p("M 512 80 L 190 1150 H 840 Z", "#ffe9a0") + "</g>")
    return Plano(u, dur, campamento(u, 560), actores=[(linterna, None)] + [(g, None) for g in piratas + presos] + [(armas, None)],
                 atmosfera=brasas(4, 20) + _destello(0.05, dur, "#ffb060", .45), vineta=.66, foco=(512, 800), t_foto=1.6)


def S005():
    """Contrapicado: Vaas entra en el encuadre, se inclina y enseña los dientes."""
    u, dur = "S005", DUR["S005"]
    base = POSES["de_pie"].con(brazo_a=((34, 10), (14, 26)), brazo_b=((34, 10), (14, 26)), mano_a="puno", mano_b="puno",
                               cabeza_ladeo=-4)
    inclina = base.con(torso=15, cabeza_ladeo=14, cabeza_baja=6, brazo_b=((52, 34), (96, 66)), mano_b="abierta")
    a = Actor(VAAS, base, Vista(giro=-6, picado=-12), "desprecio", (0, 0.2), borde="#ff8a2a", luz=1, parpadeos=(),
              claves=[(0.35, {}), (0.95, {"pose": inclina, "expresion": LOCO, "mirada": (0.05, 0.25)}), (1.6, {}),
                      (2.1, {"pose": inclina.con(cabeza_ladeo=-9)})])
    enc = en(a, 512, 735, 1.95)
    entra = transforma("translate", [0, 0.45], ["130 60", "0 0"], dur, "0.16 1 0.3 1")
    esc = campamento(u, 1000)
    esc.medio += antorcha(u + "i", 110, 700, 600, 1.2, .2) + antorcha(u + "d", 920, 760, 600, 1.2, .8)
    return Plano(u, dur, esc, actores=[(a, enc)], mover=entra, atmosfera=brasas(5, 34),
                 rotulos=[rotulo("VAAS", 310, 110, caja="#d32b2b", t=0.4)], vineta=.66, foco=(512, 720), t_foto=2.2)


def S006():
    """General: la jaula con los presos; Vaas pide el rescate por radio y cuelga el precio."""
    u, dur = "S006", DUR["S006"]
    presos = []
    for i, (p, x, y) in enumerate(((LIZA, 488, 690), (jason(0), 665, 640), (OLIVER, 842, 700))):
        a = quieto(p, POSES["de_pie"].con(brazo_a=((40, 40), (130, 40)), brazo_b=((40, 40), (130, 40)), mano_a="puno",
                                          mano_b="puno"), (12, 0, -12)[i], "miedo", mirada=(-0.9, 0),
                   parpadeos=(0.9 + i * .6,), fase=i * .7)
        presos.append(cuerpo(f"{u}p{i}", dur, a, en(a, x, y, .66)))
    fondo_jaula = _r(400, 520, 530, 600, "#24101a", 9) + "".join(bambu(x, 520, 1100, 18, "#7a5a30") for x in (470, 580, 750, 870))
    reja = jaula(400, 930, 500, 1130, 4)
    habla = POSES["de_pie"].con(brazo_b=((48, 22), (206, 2)), mano_b="sujeta", cabeza_ladeo=9,
                                brazo_a=((30, 12), (20, 40)), mano_a="abierta")
    senala = habla.con(brazo_a=((84, 4), (100, 6)), mano_a="senala", cabeza_ladeo=-6)
    v = Actor(VAAS, habla, Vista(giro=16), SONRIE, (0.3, 0), borde="#ff8a2a", luz=1, parpadeos=(2.4,),
              claves=[(0.4, {}), (1.0, {"expresion": LOCO}), (1.5, {}),
                      (2.1, {"pose": senala, "mirada": (0.9, 0)})])
    enc = en(v, 265, 640, 1.02)
    mx, my = mano_en(v, enc)
    radio = (f'<g transform="translate({f(mx)} {f(my)}) rotate(-12)">' + _r(-16, -52, 34, 82, "#2b2d42", 7, 9)
             + _p("M 6 -52 L 20 -104", borde=9) + _c(1, -30, 7, "#7aff9a") + "</g>")
    ondas = "".join(
        f'<path d="M {f(mx + 30 + i * 26)} {f(my - 130 - i * 10)} q {30 + i * 8} {40 + i * 8} 0 {80 + i * 16}" fill="none" '
        f'stroke="#ffe29a" stroke-width="10" stroke-linecap="round" opacity="0"><animate attributeName="opacity" dur="0.9s" '
        f'begin="{f(i * .15)}s" repeatCount="indefinite" values="0;1;0"/></path>' for i in range(3))
    precio = (_p("M 666 510 V 780", borde=6, color="#e8d8b0") + _r(576, 776, 190, 130, "#f4e6c0", 9, 14)
              + _c(671, 794, 9, "#6a3c1e")
              + f'<text x="671" y="882" text-anchor="middle" font-family="Arial Black, Impact" font-size="92" '
                f'fill="#1f7a3a" stroke="{TINTA}" stroke-width="10" paint-order="stroke">$$$</text>')
    cae = _mueve(dur, [0, 1.9, 2.25], ["0 -1100", "0 -1100", "0 0"], precio, "0.55 0 0.85 0.4")
    cuelga = _gira(dur, [0, 2.25, 2.55, 2.85, 3.15], [0, 0, 7, -4, 0], 666, 510, cae)
    return Plano(u, dur, campamento(u),
                 actores=[(fondo_jaula, None)] + [(g, None) for g in presos] + [(reja + cuelga, None), (sombra(265, enc.y, 150), None),
                                                                              (v, enc), (radio + ondas, None),
                                                                              (antorcha(u + "t", 972, 700, 440, .75), None)],
                 atmosfera=brasas(6, 22), vineta=.56, foco=(512, 760), t_foto=2.9)


def S007():
    """Huida de noche con Grant; un fogonazo y solo queda su chapa en el suelo."""
    u, dur = "S007", DUR["S007"]
    corte = 2.15
    corre = POSES["correr"]
    paso = corre.con(pierna_a=corre.pierna_b, pierna_b=corre.pierna_a, brazo_a=corre.brazo_b, brazo_b=corre.brazo_a)
    pasos_ = lambda a, b: [(0.3, {"pose": b}), (0.6, {"pose": a}), (0.9, {"pose": b}), (1.2, {"pose": a}),
                           (1.5, {"pose": b}), (1.8, {"pose": a})]
    j = Actor(jason(0), corre, Vista(giro=-52), "miedo", (-0.6, 0), claves=pasos_(corre, paso), borde="#8fd8ff",
              luz=-1, parpadeos=())
    g = Actor(GRANT, paso, Vista(giro=-42), "determinacion", claves=pasos_(paso, corre), borde="#8fd8ff", luz=-1,
              parpadeos=(), fase=.5)
    enc_j, enc_g = en(j, 330, 770, 1.08), en(g, 700, 640, .92)
    luces = "".join(f'<g opacity=".22">{ciclo("rotate", [f"-6 {x} 420", f"9 {x} 420", f"-6 {x} 420"], 1.8, x / 500)}'
                    + _p(f"M {x} 420 L {x - 420} 1000 L {x - 260} 1180 Z", "#ffe9a0") + "</g>" for x in (980, 1060))
    huida = (luces + sombra(700, enc_g.y, 110) + cuerpo(u + "g", dur, g, enc_g) + sombra(330, enc_j.y, 130)
             + cuerpo(u + "j", dur, j, enc_j))
    hz = 620
    suelo = (_lienzo(u + "s", "#0b1638", "#14303c", "#16261e") + _p(f"M -160 {hz} Q 500 {hz - 60} 1200 {hz} V 1800 H -160 Z",
                                                                     "#2e3226", 9)
             + mata(80, hz + 40, 1.5, "#0c3a30") + mata(960, hz + 20, 1.6, "#0f4a38", .8)
             + brillo(u + "s", 512, 880, 430, 250, "#bfe0ff", .45))
    cadena = ("".join(_e(350 + i * 25 + 24 * math.sin(i * .9), 700 + i * 20 - 26 * math.sin(i * .55), 12, 8, "#c8d0e0", 4)
                      for i in range(9)))
    chapa = (f'<g transform="translate(560 900) rotate(-9)">' + _r(-168, -96, 336, 192, "#1a1c24", 0, 52, op=.4)
             + _r(-176, -108, 336, 192, "#c9d2e2", 10, 52) + _r(-156, -90, 296, 156, "#e4eaf4", 5, 40)
             + _c(-134, -12, 14, "#2e3226", 6)
             + f'<text x="14" y="-24" text-anchor="middle" font-family="Arial Black, Impact" font-size="56" fill="#3a4258">GRANT</text>'
               f'<text x="14" y="42" text-anchor="middle" font-family="Arial Black, Impact" font-size="56" fill="#3a4258">BRODY</text></g>')
    brilla = f'<g transform="translate(690 810)"><g>{ciclo("scale", ["0 0", "1 1", "0 0"], 1.1)}' + estrella(0, 0, 56, 11, 4, "#ffffff") + "</g></g>"
    detalle_ = suelo + _mueve(dur, [0, corte, corte + .4], ["0 -90", "0 -90", "0 0"], cadena + chapa + brilla)
    todo = (_tramo(dur, 0, corte, huida) + _tramo(dur, corte, dur, detalle_) + fogonazo(u, 880, 640, corte - .28, dur, 120)
            + _destello(corte - .1, dur, "#fff6e0", 1.0))
    return Plano(u, dur, selva(u, noche=True), actores=[(todo, None)], atmosfera=atm.polvo(7, 18, "#bfffd8", 300, 1200, .7),
                 rotulos=[_tramo(dur, 0, corte, rotulo("GRANT", 320, 88, caja="#8fbf5a", t=0.35, x=690))],
                 vineta=.64, foco=(512, 800), t_foto=1.45)


def S008():
    """La tribu lo recoge: el brazo de Jason en primer término y la tinta apareciendo a golpes."""
    u, dur = "S008", DUR["S008"]
    g = Actor(GUERRERO, POSES["de_pie"].con(brazo_a=((20, 40), (-30, 90)), mano_a="sujeta", cabeza_baja=14, torso=8),
              Vista(giro=-20), "neutral", (-0.6, 0.6), parpadeos=(0.9,), borde="#ffb040", luz=-1,
              claves=[(0.8, {}), (1.5, {"expresion": "determinacion"})])
    otro = quieto(GUERRERO.con(pelo=("melena", "#17100e"), mandibula="fina"), POSES["brazos_cruzados"], 18,
                  "neutral", mirada=(0.5, 0.5), parpadeos=(1.8,), fase=1.0, penumbra=.2, borde="#ffb040", luz=1)
    atras = cuerpo(u + "o", dur, otro, en(otro, 280, 540, 1.0))
    maestro = cuerpo(u + "g", dur, g, en(g, 690, 540, 1.6))
    codo, muneca, k = (110, 1130), (760, 1010), 2.7
    piel = JASON.piel
    ang = math.atan2(muneca[1] - codo[1], muneca[0] - codo[0])
    o = 5.5 * k
    brazo = escribir([G(union([(codo, 34 * k, muneca, 21 * k)], piel, o, sombra=(oscuro(piel, .3), 0, .5)))])
    manga = escribir([G(union([((-140, 1200), 36 * k, (150, 1124), 35 * k)], JASON.color, o,
                              sombra=(oscuro(JASON.color, .3), 0, .5)))])
    mano = escribir([G(manos.mano("puno", muneca, ang, 1, k * 1.15, piel, o, oscuro(piel, .2)))])
    piezas = _tatuaje(2, codo, codo, muneca, 34 * k, 34 * k, 21 * k)[:8]
    orden = (5, 6, 4, 7, 2, 3, 1, 0)             # la tinta avanza del codo a la muñeca
    tinta = ""
    for n, idx in enumerate(orden):
        tinta += _aparece(dur, 0.15 + n * 0.3, escribir([piezas[idx]]), 0.18)
    puntas = [lerp(codo, muneca, t) for t in (.3, .34, .4, .46, .58, .66, .78, .86)]
    ts = [0.15 + n * 0.3 for n in range(8)]
    px, py = puntas[-1]
    recorre = transforma("translate", ts, [f"{f(x - px)} {f(y - py - 26)}" for x, y in puntas], dur)
    cana = (_p(f"M {f(px + 4)} {f(py - 6)} L {f(px + 140)} {f(py - 220)}", borde=30)
            + _p(f"M {f(px + 4)} {f(py - 6)} L {f(px + 140)} {f(py - 220)}", borde=17, color="#d9a55a")
            + _p(f"M {f(px - 4)} {f(py + 8)} l 36 -36 l -4 46 Z", TINTA)
            + antebrazo((px + 260, py - 330), (px + 130, py - 190), GUERRERO.piel, 1.7, "sujeta", -1, nivel=3)
            + brillo(u + "h", px, py, 90, 90, "#fff0b0", .7))
    herramienta = f'<g>{recorre}<g>{ciclo("translate", ["0 0", "14 -22", "0 0"], 0.3)}{cana}</g></g>'
    entra = _mueve(dur, [0, 0.45], ["-220 40", "0 0"], brazo + tinta + manga + mano)
    return Plano(u, dur, templo(u, 1120), actores=[(atras, None), (maestro, None), (entra + herramienta, None)],
                 atmosfera=brasas(8, 30), vineta=.6, foco=(520, 820), t_foto=2.2)


def S009():
    """Americano: entrena a machetazos con el guerrero junto a la cascada."""
    u, dur = "S009", DUR["S009"]
    guardia = POSES["punetazo"].con(brazo_a=((30, 12), (-10, 100)), brazo_b=((60, -10), (150, 0)), mano_a="puno",
                                    mano_b="puno", torso=6)
    tajo = guardia.con(brazo_b=((40, 66), (62, 80)), torso=18)
    j = Actor(jason(2), guardia, Vista(giro=38), "determinacion", (0.8, 0), borde="#fff0a8", luz=1, parpadeos=(),
              claves=[(0.5, {}), (0.85, {"pose": tajo, "expresion": FEROZ}), (1.4, {}), (1.75, {"pose": guardia}),
                      (2.1, {"pose": tajo})])
    para = POSES["de_pie"].con(brazo_a=((40, 60), (130, 50)), brazo_b=((20, 10), (10, 20)), mano_a="puno",
                               mano_b="puno", pierna_a=((14, -20), (8, -30)), pierna_b=((14, 24), (6, 0)))
    g = Actor(GUERRERO, para, Vista(giro=-42), "determinacion", (-0.8, 0), borde="#fff0a8", luz=1, parpadeos=(),
              claves=[(0.5, {}), (0.85, {"pose": para.con(torso=-12, brazo_a=((60, 50), (150, 40)))}), (1.4, {}),
                      (1.75, {"pose": para}), (2.1, {"pose": para.con(torso=-12)})], fase=.4)
    enc_j, enc_g = en(j, 310, 660, 1.12), en(g, 775, 630, 1.08)

    def arma(actor, enc, lado, offs):
        ts, vs = [], []
        for t, e in actor.estados():
            sk = actor.esqueleto(e)
            x, y = enc.punto(sk.marca(f"mano_{lado}"))
            ts.append(t)
            vs.append((x, y, offs(sk)))
        x0, y0, _ = vs[-1]
        mueve = transforma("translate", ts, [f"{f(x)} {f(y)}" for x, y, _ in vs], dur)
        rota = transforma("rotate", ts, [f(a) for _, _, a in vs], dur)
        return f'<g transform="translate({f(x0)} {f(y0)})">{mueve}<g>{rota}{machete(0, 0, 0, .9)}</g></g>'

    def angulo(lado, extra):
        def calc(sk):
            c, m = sk.xy(sk.brazos3[lado][1]), sk.xy(sk.brazos3[lado][2])
            return math.degrees(math.atan2(m[1] - c[1], m[0] - c[0])) + extra
        return calc

    esc = selva(u, cascadas=((512, 430),))
    chispa = fogonazo(u, 570, 640, 0.83, dur, 70) + fogonazo(u + "b", 560, 660, 2.08, dur, 70)
    return Plano(u, dur, esc, actores=[(sombra(310, enc_j.y, 140) + sombra(775, enc_g.y, 130), None), (g, enc_g), (j, enc_j),
                                       (arma(g, enc_g, "a", angulo("a", 72)) + arma(j, enc_j, "b", angulo("b", 30)) + chispa, None)],
                 atmosfera=polvo(9, 26, "#eaffc0", 260, 1300, .8), vineta=.45, foco=(520, 760), t_foto=1.05)


def S010():
    """General: revienta la puerta de la jaula y los amigos salen uno a uno."""
    u, dur = "S010", DUR["S010"]
    esc = campamento(u, 800)
    fondo_jaula = _r(420, 400, 560, 720, "#24101a", 9) + "".join(bambu(x, 400, 1100, 18, "#7a5a30") for x in (520, 650, 800, 930))
    salen = []
    for i, (p, x0, x1, y, s) in enumerate(((LIZA, 660, 480, 720, .72), (OLIVER, 790, 665, 670, .74),
                                           (KEITH, 900, 860, 730, .72))):
        t = 0.45 + i * 0.65
        a = Actor(p, POSES["de_pie"], Vista(giro=-8), "miedo", parpadeos=(), fase=i * .5,
                  claves=[(t, {}), (t + .5, {"expresion": SONRIE,
                                             "pose": POSES["de_pie"].con(brazo_a=((90, 10), (160, 10)), mano_a="abierta")})])
        g = cuerpo(f"{u}p{i}", dur, a, en(a, x1, y, s))
        salto = transforma("translate", [0, t, t + .25, t + .5], [f"{x0 - x1} 0", f"{x0 - x1} 0", f"{(x0 - x1) * .4} -46", "0 30"],
                           dur, "0.45 0 0.55 1")
        check = _brota(dur, t + .5, x1, y - 190, _c(x1, y - 190, 40, "#3fbf5a", 8)
                       + _p(f"M {x1 - 20} {y - 190} l 14 16 l 28 -32", borde=12, color="#ffffff"))
        salen.append(f"<g>{salto}{g}</g>{check}")
    reja = (bambu(420, 400, 1130) + bambu(975, 400, 1130) + _r(390, 400, 620, 40, "#a8803e", 7, 12))
    puerta = (bambu(470, 440, 1120) + bambu(560, 440, 1120) + _r(440, 470, 170, 32, "#a8803e", 7, 12)
              + _r(440, 1040, 170, 32, "#a8803e", 7, 12))
    abre = (f'<g transform="translate(420 0)"><g>{transforma("scale", [0, 0.1, 0.45], ["1 1", "1 1", "0.08 1"], dur, "0.55 0 0.85 0.4")}'
            f'<g transform="translate(-420 0)">{puerta}</g></g></g>')
    j = Actor(jason(2), POSES["decidido"].con(brazo_b=((50, 20), (100, 30))), Vista(giro=28), "determinacion", (0.7, 0),
              borde="#ff8a2a", luz=1, parpadeos=(1.8,),
              claves=[(1.0, {}), (1.6, {"expresion": SONRIE, "pose": POSES["decidido"].con(brazo_b=((24, 6), (16, 24)), mano_b="puno")})])
    enc = en(j, 250, 640, 1.0)
    ini = enc.punto(j.esqueleto(j.estados()[0][1]).marca("mano_b"))
    fin = mano_en(j, enc)
    hoja = _mueve(dur, [0, 1.0, 1.6], [f"{f(ini[0] - fin[0])} {f(ini[1] - fin[1])}"] * 2 + ["0 0"],
                  machete(fin[0], fin[1], 74, .95), "0.65 0 0.35 1")
    astillas = fogonazo(u, 510, 760, 0.1, dur, 80)
    return Plano(u, dur, esc, actores=[(fondo_jaula + reja, None), (abre, None)] + [(g, None) for g in salen]
                 + [(astillas, None), (sombra(250, enc.y, 130), None), (j, enc), (hoja, None)],
                 atmosfera=brasas(10, 22), vineta=.55, foco=(512, 760), t_foto=2.7)


def espiral(uid, x, y, color, fondo):
    anillos = "".join(
        f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="{color}" stroke-width="46" stroke-dasharray="{f(r * 4.4)} {f(r * 1.9)}" '
        f'transform="rotate({i * 47})"/>' for i, r in enumerate(range(170, 1100, 130)))
    return (f'<g transform="translate({x} {y})"><g><animateTransform attributeName="transform" type="rotate" dur="5s" '
            f'repeatCount="indefinite" values="0;360"/>{anillos}</g></g>')


def S011():
    """Primerísimo: «la locura», con el dedo dando vueltas en la sien."""
    u, dur = "S011", DUR["S011"]
    fondo = _lienzo(u, "#2a0a18", "#7a1420", "#c83a1e") + espiral(u, 512, 700, "#e86a22", "") \
        + brillo(u, 512, 700, 560, 620, "#ffb040", .5)
    base = POSES["de_pie"].con(brazo_a=((20, 0), (8, 4)), brazo_b=((20, 0), (8, 4)))
    a = Actor(VAAS, base.con(cabeza_ladeo=-3), Vista(), INTENSO, (0, 0), borde="#ffcf4a", luz=1, parpadeos=(),
              claves=[(0.3, {}), (0.9, {"pose": base.con(cabeza_ladeo=11, cabeza_baja=5), "expresion": LOCO, "mirada": (-0.4, -0.2)}),
                      (1.7, {"pose": base.con(cabeza_ladeo=-9, cabeza_baja=5), "mirada": (0.4, -0.2)}),
                      (2.5, {"pose": base.con(cabeza_ladeo=6, cabeza_baja=8), "mirada": (0, 0.1)}),
                      (3.3, {"expresion": INTENSO})])
    enc = en(a, 470, 700, 3.25)
    mano = antebrazo((1010, 1500), (835, 900), VAAS.piel, 2.2, "senala", 1)
    # el índice apunta a la sien y gira en redondo
    vueltas = f'<g>{ciclo("translate", ["0 0", "-20 -22", "-42 0", "-20 22", "0 0"], 0.75)}{mano}</g>'
    sube = _mueve(dur, [0, 0.15, 0.7], ["240 480", "240 480", "0 0"], vueltas)
    rizo = _aparece(dur, 0.8, f'<g transform="translate(850 420)"><g>{ciclo("rotate", ["0", "180", "360"], 1.1)}'
                    + _p("M 0 0 q 26 -8 20 20 q -10 34 -48 14 q -34 -30 -4 -64 q 44 -36 82 4", borde=22)
                    + _p("M 0 0 q 26 -8 20 20 q -10 34 -48 14 q -34 -30 -4 -64 q 44 -36 82 4", borde=11, color="#ffe29a") + "</g></g>")
    return Plano(u, dur, capas(fondo), actores=[(a, enc), (sube + rizo, None)], atmosfera=brasas(11, 24),
                 vineta=.62, foco=(512, 700), t_foto=2.0)


def S012():
    """Sobre el hombro: Jason mira a un Vaas repetido en eco, que abre los brazos y ríe."""
    u, dur = "S012", DUR["S012"]
    esc = campamento(u, 860)
    abre = POSES["de_pie"].con(brazo_a=((88, 16), (100, 24)), brazo_b=((88, 16), (100, 24)), mano_a="abierta",
                               mano_b="abierta", cabeza_ladeo=10, torso=-5)
    ecos = []
    for i, (x, y, s, pen, t) in enumerate(((808, 500, .5, .5, 1.1), (690, 540, .66, .3, .75), (540, 600, .98, 0, .3))):
        a = Actor(VAAS, POSES["de_pie"].con(brazo_a=((20, 20), (10, 40)), brazo_b=((20, 20), (10, 40))), Vista(giro=-12), INTENSO,
                  (-0.5, 0), parpadeos=(), fase=i * .5, penumbra=pen, borde="#ff8a2a", luz=1,
                  claves=[(t - .25, {}), (t + .3, {"pose": abre, "expresion": LOCO})])
        g = cuerpo(f"{u}v{i}", dur, a, en(a, x, y, s))
        ecos.append(g if i == 2 else _aparece(dur, t - .3, g, .3, .85))
    j = quieto(jason(2), POSES["de_pie"].con(brazo_b=((24, 6), (12, 20)), mano_b="puno"), 152, "determinacion",
               parpadeos=(), penumbra=.25, borde="#ffb040", luz=1)
    hombro = cuerpo(u + "j", dur, j, en(j, 205, 770, 1.95))
    acerca = _mueve(dur, [0, 0.6], ["-160 60", "0 0"], hombro)
    return Plano(u, dur, esc, actores=[(e, None) for e in ecos] + [(acerca, None)], atmosfera=brasas(12, 24),
                 vineta=.66, foco=(540, 640), t_foto=1.9)


def S013():
    """Gran general: Jason, pequeño, se adentra en la isla inmensa."""
    u, dur = "S013", DUR["S013"]
    esc = selva(u, cascadas=((300, 470), (770, 330)), hz=950)
    ojos = ""
    camina = POSES["caminar"]
    paso = camina.con(pierna_a=camina.pierna_b, pierna_b=camina.pierna_a, brazo_a=camina.brazo_b, brazo_b=camina.brazo_a)
    j = Actor(jason(2), camina, Vista(giro=165), "neutral", parpadeos=(),
              claves=[(t * .42, {"pose": paso if t % 2 else camina}) for t in range(1, 7)])
    enc = en(j, 540, 905, .36)
    anda = f'<g>{transforma("translate", [0, dur], ["-24 46", "12 -24"], dur, "0.3 0.3 0.7 0.7")}{sombra(540, enc.y, 60, .4)}{cuerpo(u + "j", dur, j, enc)}</g>'
    pajaros = ""
    for i, (x, y) in enumerate(((380, 380), (450, 330), (330, 300))):
        pajaros += (f'<g>{transforma("translate", [0, dur], [f"{x} {y}", f"{x + 260} {y - 110}"], dur, "0.3 0.3 0.7 0.7")}<g>'
                    f'{ciclo("scale", ["1 1", "1 -0.5", "1 1"], 0.4, i * .13)}'
                    + _p("M -30 -10 Q -14 -26 0 0 Q 14 -26 30 -10", borde=9, color="#e8452e") + "</g></g>")
    return Plano(u, dur, esc, actores=[(anda, None), (pajaros, None)],
                 atmosfera=niebla(u, 13, 860, "#eafff4", .35, 4, 80) + polvo(13, 20, "#f4ffd0", 260, 1200, .7),
                 vineta=.45, foco=(540, 860), t_foto=1.4)


def S014():
    """Contrapicado: del miedo a la sonrisa; el tatuaje ya le llega al hombro."""
    u, dur = "S014", DUR["S014"]
    miedo = POSES["de_pie"].con(brazo_a=((30, 30), (-10, 90)), brazo_b=((24, 20), (20, 60)), mano_a="puno", mano_b="puno",
                                torso=-6, cabeza_baja=8)
    fiero = POSES["de_pie"].con(brazo_a=((24, 0), (6, 30)), brazo_b=((86, 4), (170, 8)), mano_a="puno", mano_b="puno",
                                torso=4, cabeza_baja=2)
    j = Actor(jason(3), miedo, Vista(giro=-8, picado=-12), "miedo", (-0.8, 0), borde="#ff9a30", luz=1, parpadeos=(0.3,),
              claves=[(0.5, {"mirada": (0.8, 0)}), (1.0, {"mirada": (0, 0)}), (1.3, {}),
                      (1.95, {"pose": fiero, "expresion": FEROZ, "mirada": (0, 0.1)})])
    enc = en(j, 425, 620, 1.75)
    x, y = mano_en(j, enc)
    ini = enc.punto(j.esqueleto(j.estados()[0][1]).marca("mano_b"))
    hoja = _mueve(dur, [0, 1.3, 1.95], [f"{f(ini[0] - x)} {f(ini[1] - y)}"] * 2 + ["0 0"], machete(x, y, -68, 1.25), "0.65 0 0.35 1")
    frio = f'<rect x="-160" y="-200" width="1344" height="1936" fill="#1a3a7a" opacity="0.55">{anima("opacity", [0, 1.3, 1.9], [0.55, 0.55, 0], dur)}</rect>'
    fuego = _aparece(dur, 1.4, "".join(llama(x_, 1500, s, i * .3) for i, (x_, s) in
                                       enumerate(((40, 3.4), (240, 2.4), (800, 2.6), (1000, 3.6)))), .5)
    esc = selva(u, noche=True, hz=1000)
    esc.frente = fuego
    return Plano(u, dur, esc, actores=[(frio, None), (j, enc), (hoja, None)],
                 atmosfera=brasas(14, 34) + _destello(1.85, dur, "#ffb050", .5), vineta=.62, foco=(470, 720), t_foto=2.8)


def S015():
    """Cae Vaas; luego, Hoyt: traje blanco, puro y el puño tatuado encima."""
    u, dur = "S015", DUR["S015"]
    corte = 1.8
    golpe = POSES["punetazo"].con(brazo_b=((46, 76), (60, 84)), torso=22)
    carga = POSES["punetazo"].con(brazo_b=((40, -30), (150, 10)), torso=-6)
    j = Actor(jason(3), carga, Vista(giro=48), FEROZ, (0.8, 0), borde="#ffb040", luz=1, parpadeos=(),
              claves=[(0.25, {}), (0.6, {"pose": golpe})])
    cae = POSES["caido"].con(brazo_a=((100, 10), (140, 20)), brazo_b=((100, 0), (130, 0)), torso=-34)
    v = Actor(VAAS, POSES["de_pie"].con(cabeza_baja=4), Vista(giro=-36), LOCO, (-0.7, 0), borde="#ffb040", luz=-1,
              parpadeos=(), claves=[(0.55, {}), (1.0, {"pose": cae, "expresion": "dolor"})])
    enc_j, enc_v = en(j, 345, 690, 0.98), en(v, 665, 650, 0.98)
    vuela = _mueve(dur, [0, 0.55, 1.2, corte], ["0 0", "0 0", "25 90", "30 140"],
                   _gira(dur, [0, 0.55, 1.3], [0, 0, 24], 700, 1000, cuerpo(u + "v", dur, v, enc_v)), "0.3 0.2 0.5 1")
    uno = (templo(u + "u", 1110).fondo + templo(u + "u", 1110).medio + sombra(315, enc_j.y, 130) + vuela
           + cuerpo(u + "j", dur, j, enc_j) + fogonazo(u, 640, 660, 0.56, dur, 110))
    fondo2 = (_lienzo(u + "h", "#10222e", "#1f4a52", "#c8902a")
              + "".join(_r(x, 260, 150, 560, "#0d1a24", 9, 8) + _r(x + 16, 280, 118, 520, "#f0b04a", 0, 4, op=.55) for x in (90, 437, 784))
              + _r(-160, 1100, 1344, 700, "#3a1c22", 9) + palmera(60, 1150, 420, 1, "#14503c", "#5a3a22", .2, False)
              + palmera(990, 1150, 460, -1, "#14503c", "#5a3a22", 1.0, False))
    firme = POSES["de_pie"].con(brazo_a=((18, 10), (8, 30)), brazo_b=((20, 6), (10, 16)), cabeza_baja=-4)
    atras = firme.con(torso=-16, brazo_a=((70, 20), (130, 20)), brazo_b=((66, 20), (126, 20)), cabeza_ladeo=-12)
    h = Actor(HOYT, firme, Vista(giro=-12), "desprecio", (-0.4, 0), borde="#ffcf6a", luz=1, parpadeos=(),
              claves=[(2.9, {}), (3.25, {"pose": atras, "expresion": "sorpresa", "mirada": (-0.8, 0)})])
    h.pose = h.pose.con(mano_a="abierta", mano_b="abierta")
    enc_h = en(h, 610, 640, 1.2)
    puno = antebrazo((-260, 1110), (60, 880), JASON.piel, 2.1, "puno", 1, nivel=3)
    lanza = _mueve(dur, [0, 2.75, 3.1], ["-200 90", "-200 90", "250 -110"], puno, "0.55 0 0.85 0.4")
    dos = (fondo2 + sombra(610, enc_h.y, 150) + cuerpo(u + "h", dur, h, enc_h) + lanza
           + fogonazo(u + "b", 440, 700, 3.12, dur, 100) + _destello(corte, dur, "#ffffff", .8))
    todo = _tramo(dur, 0, corte, uno) + _tramo(dur, corte, dur, dos)
    return Plano(u, dur, capas(""), actores=[(todo, None)],
                 rotulos=[_tramo(dur, corte, dur, rotulo("HOYT", 320, 100, caja="#f4f0e4", color="#ffd23e", t=corte + .1))],
                 atmosfera=brasas(15, 18), vineta=.56, foco=(512, 760), t_foto=2.7)


def S016():
    """Medio contrapicado: Citra, ante el fuego, tiende la mano."""
    u, dur = "S016", DUR["S016"]
    quieta = POSES["de_pie"].con(brazo_a=((24, 0), (-30, 40)), brazo_b=((14, 0), (8, 8)), mano_a="puno", cabeza_ladeo=-3)
    tiende = quieta.con(brazo_b=((30, 50), (26, 100)), mano_b="abierta", cabeza_ladeo=9, torso=4)
    c = Actor(CITRA, quieta, Vista(giro=10, picado=-10), SERENA, (-0.3, 0), borde="#ffb040", luz=1, parpadeos=(0.5, 2.6),
              claves=[(1.0, {}), (1.8, {"pose": tiende, "mirada": (0, 0.1)})])
    enc = en(c, 500, 640, 1.75)
    fuego = (llama(150, 1180, 2.4, .2) + llama(880, 1180, 2.4, .9))
    esc = templo(u, 1060)
    entra = transforma("translate", [0, 0.6], ["0 90", "0 0"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, esc, actores=[(fuego, None), (c, enc)], mover=entra, atmosfera=brasas(16, 36),
                 rotulos=[rotulo("CITRA", 300, 100, caja="#1fb3a4", t=0.35)], vineta=.62, foco=(500, 720), t_foto=2.8)


def S017():
    """Primer plano de los dos: Citra le toma la cara; al fondo, los amigos en la barca se alejan."""
    u, dur = "S017", DUR["S017"]
    lejos = [playa_ocaso(u + "m", 600).fondo, playa_ocaso(u + "m", 600).medio]
    botes = barca(u, dur, 512, 760, .5)
    aleja = f'<g>{transforma("translate", [0, dur], ["0 30", "26 -44"], dur)}{botes}</g>'
    arco = "".join(lejos) + aleja
    esc = templo(u, 1130, arco=arco)
    esc.medio = esc.medio[:esc.medio.index("<path")] if False else antorcha(u + "i", 96, 700, 700, .9, .2) + antorcha(u + "d", 940, 700, 700, .9, .8)
    cp = POSES["de_pie"].con(brazo_b=((20, 40), (60, 100)), mano_b="abierta", cabeza_ladeo=10, torso=5)
    c = Actor(CITRA, cp.con(brazo_b=((14, 0), (8, 8))), Vista(giro=42), SERENA, (0.7, 0), borde="#ffb040", luz=-1,
              parpadeos=(2.2,), claves=[(0.5, {}), (1.3, {"pose": cp})])
    jp = POSES["de_pie"].con(cabeza_baja=6, cabeza_ladeo=-6)
    j = Actor(jason(3), jp, Vista(giro=-38), DUDA, (-0.7, 0), borde="#ffb040", luz=1, parpadeos=(1.2,),
              claves=[(1.7, {}), (2.3, {"pose": jp.con(cabeza_giro=40), "mirada": (0.9, -0.2)}), (3.0, {}),
                      (3.5, {"pose": jp, "mirada": (-0.7, 0)})])
    enc_c, enc_j = en(c, 325, 775, 1.5), en(j, 750, 730, 1.62)
    return Plano(u, dur, esc, actores=[(j, enc_j), (c, enc_c)], atmosfera=brasas(17, 26), vineta=.56,
                 foco=(512, 700), t_foto=1.6)


def barca(uid, dur, x, y, s):
    """La barca con los tres amigos (x, y = línea de flotación)."""
    gente = ""
    for i, (p, dx) in enumerate(zip(AMIGOS, (-130, 0, 130))):
        a = Actor(p, POSES["de_pie"].con(brazo_b=((88, 10), (170, 10)) if i != 1 else ((10, 0), (6, 6)),
                                         mano_b="abierta"), Vista(giro=(10, 0, -10)[i]), "tristeza" if i != 1 else "neutral",
                  parpadeos=(), fase=i * .6)
        gente += cuerpo(f"{uid}k{i}", dur, a, en(a, dx, -250, .42))
    casco = (_p("M -240 -110 H 240 Q 220 -20 150 6 H -150 Q -220 -20 -240 -110 Z", "#d9542e", 10)
             + _p("M -236 -86 H 236", borde=16, color="#f4ecd8") + _p("M -214 -46 H 214", borde=6, color="#8a2a1c"))
    ola = _p("M -300 8 q 40 -22 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0", borde=12, color="#d8f4ff")
    return (f'<g transform="translate({x} {y}) scale({s})"><g>{ciclo("rotate", ["-2", "2", "-2"], 2.2)}'
            f'{gente}{casco}</g>{ola}</g>')


def S018():
    """General: en la orilla, entre la barca de sus amigos y Citra con su templo."""
    u, dur = "S018", DUR["S018"]
    esc = playa_ocaso(u, 640)
    piramide = "".join(_r(690 + i * 46, 800 - i * 84, 380 - i * 92, 90, "#7a3a2e" if i % 2 else "#8a4632", 8, 8) for i in range(4))
    piramide += _r(842, 470, 76, 90, "#24101a", 7) + antorcha(u + "a", 800, 500, 80, .5) + antorcha(u + "b", 965, 500, 80, .5, .6)
    botes = barca(u, dur, 285, 830, .7)
    c = quieto(CITRA, POSES["de_pie"].con(brazo_a=((30, 50), (26, 96)), mano_a="abierta", cabeza_ladeo=-7), -22, SERENA,
               mirada=(-0.6, 0), borde="#ffb040", luz=-1, parpadeos=(1.9,), fase=.8)
    enc_c = en(c, 790, 640, .82)
    jp = POSES["de_pie"].con(brazo_a=((18, 0), (10, 8)), brazo_b=((18, 0), (10, 8)))
    j = Actor(jason(3), jp, Vista(), DUDA, (0, 0), borde="#ffcf6a", luz=-1, parpadeos=(0.3, 2.9),
              claves=[(0.25, {}), (0.85, {"pose": jp.con(cabeza_giro=-40), "mirada": (-0.9, 0)}), (1.8, {}),
                      (2.45, {"pose": jp.con(cabeza_giro=40), "mirada": (0.9, 0)}), (3.3, {}),
                      (3.9, {"pose": jp.con(cabeza_baja=12), "mirada": (0, 0.6)})])
    enc_j = en(j, 515, 690, .9)
    huellas = "".join(_e(515 + (i % 2) * 46 - 23, enc_j.y + 36 + i * 34, 17, 9, "#c88a48") for i in range(4))
    flechas = ""
    for x, d, t in ((300, -1, 0.85), (735, 1, 2.45)):
        flechas += _brota(dur, t, x, 500, _p(f"M {x - d * 50} 480 H {x + d * 10} V 452 L {x + d * 70} 500 L {x + d * 10} 548 V 520 "
                                            f"H {x - d * 50} Z", "#f4f0e4", 9))
    return Plano(u, dur, esc, actores=[(piramide, None), (botes, None), (sombra(790, enc_c.y, 100), None), (c, enc_c),
                                       (huellas + sombra(515, enc_j.y, 110), None), (j, enc_j), (flechas, None)],
                 atmosfera=polvo(18, 30, "#ffd890", 300, 1300, .9), vineta=.46, foco=(512, 760), t_foto=2.9)


def S019():
    """Primer plano final: Jason mira a cámara con las dos opciones a los lados."""
    u, dur = "S019", DUR["S019"]
    fondo = (_lienzo(u + "a", "#2f2a78", "#d8506a", "#ffb050") + brillo(u, 512, 700, 520, 480, "#ffe29a", .7))
    mar = _r(-160, 960, 1344, 700, "#2a6a94", 8)
    botes = barca(u, dur, 270, 1000, .55)
    isla = (_p("M 670 970 C 760 860 800 880 860 800 C 920 860 1000 860 1120 960 Z", "#1c4a42", 8)
            + _r(820, 790, 100, 40, "#7a3a2e", 7) + antorcha(u + "a", 870, 752, 40, .5)
            + palmera(1010, 960, 250, -1, "#14503c", "#5a3a22", .6, False))
    jp = POSES["de_pie"].con(brazo_a=((18, 0), (10, 8)), brazo_b=((30, 0), (10, 8)))
    j = Actor(jason(3), jp, Vista(), DUDA, (-0.9, 0), borde="#ffcf6a", luz=1, parpadeos=(1.7, 3.6),
              claves=[(0.2, {}), (0.8, {"mirada": (0.9, 0), "pose": jp.con(cabeza_ladeo=6)}), (1.5, {}),
                      (2.1, {"mirada": (0, 0), "pose": jp.con(cabeza_baja=4), "expresion": "determinacion"}),
                      (2.6, {"expresion": DUDA})])
    enc = en(j, 512, 690, 2.15)

    def carta(x, giro, texto, color, t):
        ancho = 290
        c = (f'<g transform="rotate({giro} {x} 1090)">' + _r(x - ancho / 2, 1035, ancho, 112, color, 10, 26)
             + f'<text x="{x}" y="1116" text-anchor="middle" font-family="Arial Black, Impact" font-size="44" fill="#ffffff" '
               f'stroke="{TINTA}" stroke-width="11" paint-order="stroke">{texto}</text></g>')
        return _brota(dur, t, x, 1090, c)
    return Plano(u, dur, capas(fondo, mar + botes + isla), actores=[(j, enc),
                 (carta(285, -4, "VOLVER", "#2a8ad0", 0.3) + carta(735, 4, "QUEDARSE", "#d8442a", 0.9), None)],
                 atmosfera=polvo(19, 28, "#ffe0a0", 260, 1300, .9),
                 rotulos=[rotulo("¿Y TÚ?", 320, 120, caja="#f0c23b", t=2.3)], vineta=.5, foco=(512, 700), t_foto=3.4)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ============================================================= hojas reparto

REPARTO = ("jason", "vaas", "grant", "citra", "hoyt", "amigos")


def hoja_personaje(nombre):
    u = nombre
    fondo = _r(-160, -200, W + 320, H + 400, "#e9ebe4")
    if nombre == "amigos":
        figuras = []
        for i, (p, x, giro) in enumerate(((LIZA, 215, 14), (OLIVER, 512, 0), (KEITH, 809, -14))):
            a = quieto(p, POSES["de_pie"].con(brazo_a=((16, 0), (6, 8)), brazo_b=((16, 0), (6, 8))), giro, "feliz",
                       parpadeos=(), respira=False)
            figuras.append(sombra(x, 1220, 120, .18) + cuerpo(f"{u}{i}", 2.0, a, Encuadre(x, 1220, .9)))
        return Plano(u, 2.0, capas(fondo), actores=[(g, None) for g in figuras], camara=0, vineta=0.0)
    p, pose, expr, giro = {
        "jason": (jason(3), POSES["de_pie"].con(brazo_a=((20, 0), (8, 6)), brazo_b=((38, 0), (18, 10)), mano_b="puno"),
                  "determinacion", 12),
        "vaas": (VAAS, POSES["de_pie"].con(brazo_a=((30, 10), (14, 30)), brazo_b=((52, 30), (110, 40)), mano_b="abierta",
                                           cabeza_ladeo=9), LOCO, -10),
        "grant": (GRANT, POSES["de_pie"].con(brazo_a=((18, 0), (8, 6)), brazo_b=((18, 0), (8, 6))), SONRIE, 12),
        "citra": (CITRA, POSES["de_pie"].con(brazo_a=((34, 0), (-40, 24)), brazo_b=((24, 0), (16, 8)), mano_a="puno"),
                  SERENA, -10),
        "hoyt": (HOYT, POSES["de_pie"].con(brazo_b=((18, 14), (6, 40))), "desprecio", 10),
    }[nombre]
    a = quieto(p, pose, giro, expr, parpadeos=(), respira=False)
    s = {"citra": 1.22, "vaas": 1.24}.get(nombre, 1.3)
    return Plano(u, 2.0, capas(fondo + sombra(512, 1300, 210, .18)), actores=[(a, Encuadre(512, 1300, s))],
                 camara=0, vineta=0.0)


def aligerar(svg):
    """Un decimal basta en coordenadas: el SVG pesa bastante menos y se ve igual."""
    svg = re.sub(r'(?:\bd="|values="(?=M ))[^"]*"', lambda m: re.sub(r"(\.\d)\d+", r"\1", m.group(0)), svg)
    return re.sub(r"(\d\d\.\d)\d+", r"\1", svg)     # el resto de medidas grandes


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
            svg.write_text(aligerar(plano.svg()), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{sid}.png", plano.foto())
            print(sid, "ok", svg.stat().st_size // 1024, "KB", flush=True)
    hechos = [SALIDA / f"{s}.png" for s in PLANOS if (SALIDA / f"{s}.png").exists()]
    if hechos:
        render.hoja_de_contacto(hechos, SALIDA / "hoja.png", columnas=5, ancho=340)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
