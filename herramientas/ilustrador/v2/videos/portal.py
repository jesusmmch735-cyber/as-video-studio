"""
«Portal: el pastel es mentira», plano a plano, con la librería v2.

    .venv/bin/python herramientas/ilustrador/v2/videos/portal.py             # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/portal.py S003 S007   # solo esos
    .venv/bin/python herramientas/ilustrador/v2/videos/portal.py chell       # una hoja

Salida: data/ilustraciones/portal_la_historia_de_glados/

El montaje puede usar el PNG como imagen fija: el fotograma representativo
(`t_foto`) cuenta la acción por sí solo y no adelanta lo que no se ha dicho.
"""
import json
import math
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ILUSTRADOR = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, ILUSTRADOR)

from v2 import atmosfera as atm, cara, detalle, escenarios, render, rig  # noqa: E402
from v2.base import (N, G, T, TINTA, W, H, LLEGA, f, anima, transforma, ciclo, ciclo_attr,  # noqa: E402
                     oscuro, claro, escribir, suave, union, capsula, lerp)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(ILUSTRADOR))
PROYECTO = "portal_la_historia_de_glados"
SALIDA = os.path.join(RAIZ, "data", "ilustraciones", PROYECTO)
TANDA = os.path.join(RAIZ, "data", "tandas", "2026-12-31", PROYECTO, "planos.json")

AZUL, NARANJA = "#2fa8ff", "#ff8a1e"
OJO = "#ffd21e"

# ================================================================ reparto

CHELL = Personaje("chell", piel="#e6b28e", pelo=("coleta", "#1b1418"), ojos="#4a6a78",
                  superior="camiseta", color="#f2f1ec", pantalon="#ee7a22", zapatos="#e9ecf2",
                  mandibula="fina", corpulencia=0.88)
BATA = Personaje("cientifico", piel="#e2b592", pelo=("corto", "#5a4436"), ojos="#3a4052",
                 superior="abrigo", color="#e8ecf2", interior="#8b93a8", pantalon="#4a5064",
                 zapatos="#2a2e3c")

DORMIDA = Expresion(parpado=1.0, parpado_inf=0.3, ceja_int=-4, boca_ancho=20)
AGOTADA = Expresion(ceja_int=-6, ceja_ext=6, parpado=0.45, boca_ancho=24, comisura_a=5,
                    comisura_b=5, ceno=0.3)
ILUSION = Expresion(ceja_int=-16, ceja_ext=-12, ceja_arco=13, parpado=0.02, parpado_inf=0.15,
                    boca_ancho=30, comisura_a=-9, comisura_b=-9, boca_arriba=-6, boca_abajo=18,
                    dientes=1)


# ================================================================ rasgos que la librería no trae
# (se envuelven en este proceso, sin tocar los ficheros compartidos)

cara._PELOS["coleta"] = (14, -60, 16)

_cabeza = cara.cabeza
_pelo_detras = cara.pelo_detras
_pelo_delante = cara.pelo_delante
_torso = rig._torso
_brazo = rig._brazo
_pierna = rig._pierna


def _cabeza_chell(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    g = _cabeza(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)
    if p.nombre != "chell":
        return g
    e = cara.expresion(expr)
    s = math.sin(psi)
    cx, k, vis = cara._proy(0, psi, 86)
    w = e.boca_ancho * (0.55 + 0.45 * k)
    a, b = (cx - w, 58 + e.comisura_a), (cx + w, 58 + e.comisura_b)
    arr, aba = 58 + e.boca_arriba, 58 + e.boca_abajo
    extra = [N("path", d=(
        f"M {f(a[0])} {f(a[1])} C {f(a[0] + w * .25)} {f(aba + 3)} {f(b[0] - w * .25)} {f(aba + 3)} {f(b[0])} {f(b[1])} "
        f"C {f(b[0] - w * .2)} {f(aba + 15)} {f(a[0] + w * .2)} {f(aba + 15)} {f(a[0])} {f(a[1])} Z"),
        fill="#c4626a", stroke=TINTA, stroke_width=o * 0.4, stroke_linejoin="round", opacity=vis)]
    for lado in (-1, 1):
        ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
        x = ex + lado * 23 * ek
        y = -18 + max(0, min(1, e.parpado)) * 20
        extra.append(N("path", d=(f"M {f(x - lado * 9 * ek)} {f(y - 7)} Q {f(x + lado * 8 * ek)} {f(y - 8)} "
                                  f"{f(x + lado * 18 * ek)} {f(y - 18)} Q {f(x + lado * 11 * ek)} {f(y)} "
                                  f"{f(x)} {f(y + 4)} Z"), fill=TINTA, opacity=ev))
    g.hijos.append(T("translate", f"0 {f(baja * 0.9)}", *extra))
    return g


def _coleta_detras(p, psi):
    if p.pelo[0] != "coleta":
        return _pelo_detras(p, psi)
    s, c = math.sin(psi), math.cos(psi)
    color = p.pelo[1]
    # la coleta cae por la nuca: de frente asoma a un lado, de perfil queda atrás
    bx = -95 * s + 62 * max(0.0, c) * (1 - abs(s))
    cola = [(bx - 20, -112), (bx + 34, -124), (bx + 92, -84), (bx + 104, -10), (bx + 90 - 20 * s, 66),
            (bx + 112 - 40 * s, 148), (bx + 58 - 40 * s, 112), (bx + 42, 30), (bx + 30, -48), (bx - 6, -76)]
    if s > 0.3:
        cola = [(2 * bx - x, y) for x, y in cola]
    return G(N("path", d=suave(cola), fill=oscuro(color, 0.08), stroke=TINTA, stroke_width=7),
             N("path", d=suave([(-100, -40), (-70, -108), (10, -124), (84, -96), (106, -34), (96, 40),
                                (0, 56), (-96, 40)]), fill=oscuro(color, 0.2), stroke=TINTA, stroke_width=7,
               opacity=1 if c > -0.3 else 0))


def _coleta_delante(p, psi, o):
    base = _pelo_delante(p, psi, o)
    if p.pelo[0] != "coleta":
        return base
    s, color = math.sin(psi), p.pelo[1]
    ver = 1 if math.cos(psi) > 0.2 else 0
    mechon = lambda lado: N("path", d=(
        f"M {f(lado * 62 + 44 * s)} -76 C {f(lado * 104 + 20 * s)} -40 {f(lado * 96 + 16 * s)} 6 "
        f"{f(lado * 82 + 22 * s)} 44 C {f(lado * 92 + 20 * s)} 4 {f(lado * 74 + 30 * s)} -32 "
        f"{f(lado * 34 + 52 * s)} -74 Z"), fill=color, stroke=TINTA, stroke_width=o * 0.6,
        stroke_linejoin="round", opacity=ver)
    brillo = N("path", d=f"M {f(-56 + 30 * s)} -88 Q {f(-8 + 30 * s)} -112 {f(46 + 30 * s)} -98", fill="none",
               stroke=claro(color, 0.28), stroke_width=o * 1.1, stroke_linecap="round")
    return G(base, mechon(-1), mechon(1), brillo)


def _torso_chell(esq, uid, o, luz):
    g = _torso(esq, uid, o, luz)
    if esq.p.nombre != "chell":
        return g
    naranja = esq.p.pantalon
    anc = esq.p.corpulencia
    visto = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0

    def pts(lista, z):
        return [esq.xy(esq._torso((x * anc, y, z))) for x, y in lista]

    banda = pts([(-70, 26), (-24, 16), (24, 16), (70, 26), (72, -22), (0, -34), (-72, -22)], 46)
    nudo = pts([(-18, 28), (18, 28), (24, 2), (0, -8), (-24, 2)], 58)
    puntas = [pts([(-6, -2), (-46, -66), (-20, -76), (6, -14)], 60),
              pts([(6, -2), (38, -84), (60, -70), (18, -6)], 60)]
    capas = [N("path", d=suave(banda, tension=0.6), fill=naranja, stroke=TINTA, stroke_width=o,
               stroke_linejoin="round")]
    for forma in puntas + [nudo]:
        capas.append(N("path", d=suave(forma, tension=0.6), fill=oscuro(naranja, 0.14), stroke=TINTA,
                       stroke_width=o * 0.8, stroke_linejoin="round", opacity=visto))
    return G(g, *capas)


def arma_portales(color="#2fa8ff"):
    """La pistola de portales apuntando a +x, con la empuñadura en el origen."""
    brd = f'stroke="{TINTA}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
    pinza = "".join(
        f'<path d="{d}" fill="none" stroke="{TINTA}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{d}" fill="none" stroke="#3a3f52" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        for d in ("M 66 -38 Q 122 -60 150 -30", "M 66 34 Q 122 56 150 24", "M 70 -2 L 134 -2"))
    return (f'<circle cx="112" cy="-2" r="40" fill="{color}" opacity="0.35">'
            f'<animate attributeName="r" dur="1.1s" repeatCount="indefinite" values="34;48;34"/></circle>'
            + pinza
            + f'<path d="M -74 -30 C -60 -62 20 -66 58 -46 C 82 -34 82 30 58 42 C 20 60 -50 52 -74 26 Z" fill="#f4f5f7" {brd}/>'
            f'<path d="M -50 -44 C -10 -58 30 -52 52 -38 L 40 -22 C 10 -34 -30 -34 -56 -24 Z" fill="#ffffff"/>'
            f'<path d="M -46 12 C -10 26 30 24 66 8 L 62 34 C 28 52 -30 48 -62 30 Z" fill="#2b2f40" {brd}/>'
            f'<rect x="-36" y="-8" width="78" height="16" rx="8" fill="{color}" {brd}/>'
            f'<rect x="-28" y="-5" width="42" height="5" rx="2.5" fill="#ffffff" opacity="0.85"/>'
            f'<circle cx="112" cy="-2" r="14" fill="{claro(color, 0.5)}" {brd}/>')


def _brazo_portal(esq, n, o, luz):
    g = _brazo(esq, n, o, luz)
    if esq.p.nombre == "chell":
        g.hijos[6].hijos[1].a["fill"] = esq.p.piel       # sin manga: va de tirantes
    obj = esq.pose.objeto
    if not obj.startswith("portal"):
        return g
    _, color, mano = obj.split("|")
    if n != mano:
        return g
    _, c, m = (esq.proy(q) for q in esq.brazos3[n])
    dx, dy = m[0] - c[0], m[1] - c[1]
    ang = math.degrees(math.atan2(dy, dx)) if math.hypot(dx, dy) > 14 else 90.0
    voltea = -1 if abs(ang) > 90 else 1
    largo = math.hypot(dx, dy) or 1
    x, y = m[0] + dx / largo * 6, m[1] + dy / largo * 6
    gun = N("g", texto=arma_portales(color))
    g.hijos.append(T("translate", f"{f(x)} {f(y)}",
                     T("rotate", f(ang), T("scale", f"{f(m[2] * 0.92)} {f(m[2] * 0.92 * voltea)}", gun))))
    return g


def _pierna_protesis(esq, n, o, luz):
    """Mono naranja hasta media pantorrilla y, de ahí abajo, la bota de salto."""
    p = esq.p
    if p.nombre != "chell":
        return _pierna(esq, n, o, luz)
    c, r, t = (esq.proy(q) for q in esq.piernas3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    C, R, Tb = (c[0], c[1]), (r[0], r[1]), (t[0], t[1])
    M = lerp(R, Tb, 0.34)
    lado = -1 if n == "a" else 1
    q = esq.piernas3[n][2]
    abre = math.radians(14)
    punta = esq.xy((q[0] + lado * math.sin(abre) * 52, q[1] - 8, q[2] + math.cos(abre) * 52))
    atras = (Tb[0] - (punta[0] - Tb[0]) * 0.9 + lado * 34, Tb[1] - 12)
    muslo = union([(C, 34 * anc * c[2], R, 25 * anc * r[2]), (R, 25 * anc * r[2], M, 23 * anc * r[2])],
                  p.pantalon, o, sombra=(oscuro(p.pantalon, 0.34), -luz * 0.5, 0))
    cana = union([((M[0], M[1] + 8), 17, (Tb[0], Tb[1] - 6), 12)], "#f4f6fa", o * 0.8,
                 sombra=("#8b93a8", -luz * 0.4, 0))
    encaje = union([((M[0] - 3, M[1]), 18, (M[0] + 3, M[1] + 7), 17)], "#2b2f40", o * 0.8)
    muelle = (f"M {f(M[0])} {f(M[1] + 14)} C {f(atras[0] - lado * 4)} {f(M[1] + 40)} {f(atras[0])} {f(atras[1] - 20)} "
              f"{f(atras[0])} {f(Tb[1] + 16)} L {f(punta[0])} {f(punta[1] + 14)}")
    pie = union([((Tb[0], Tb[1] + 2), 16, (punta[0], punta[1] + 4), 14)], p.zapatos, o)
    return G(muslo, cana,
             N("path", d=muelle, fill="none", stroke=TINTA, stroke_width=20, stroke_linecap="round",
               stroke_linejoin="round"),
             N("path", d=muelle, fill="none", stroke="#f4f6fa", stroke_width=9, stroke_linecap="round",
               stroke_linejoin="round"),
             encaje, pie)


cara.cabeza = _cabeza_chell
cara.pelo_detras = _coleta_detras
cara.pelo_delante = _coleta_delante
rig._torso = _torso_chell
rig._brazo = _brazo_portal
rig._pierna = _pierna_protesis


# poses propias
def con_arma(pose, color=AZUL, mano="b"):
    return pose.con(objeto=f"portal|{color}|{mano}", **{f"mano_{mano}": "puno"})


DE_PIE = POSES["de_pie"]
SOSTIENE = con_arma(DE_PIE.con(brazo_b=((18, 8), (42, 30))))
APUNTA_DER = con_arma(DE_PIE.con(brazo_b=((74, 14), (84, 14)), brazo_a=((10, 46), (-66, 52)), mano_a="abierta",
                                 pierna_a=((12, 0), (8, 0)), pierna_b=((12, 0), (8, 0))))
APUNTA_IZQ = con_arma(DE_PIE.con(brazo_a=((74, 14), (84, 14)), brazo_b=((10, 46), (-66, 52)), mano_b="abierta",
                                 pierna_a=((12, 0), (8, 0)), pierna_b=((12, 0), (8, 0))), NARANJA, "a")


# ================================================================ utilidades

def p_(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    b = (f' stroke="{color}" stroke-width="{borde}" stroke-linejoin="round" stroke-linecap="round"'
         if borde else "")
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<path d="{d}" fill="{fill}"{b}{o}>{extra}</path>'


def r_(x, y, w, h, fill, borde=0, rx=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{fill}"{b}{o}>'
            f'{extra}</rect>')


def c_(x, y, r, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b}{o}>{extra}</circle>'


def e_(x, y, rx, ry, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{b}{o}>{extra}</ellipse>'


def t_(x, y, t, tam, color, fuente="'Arial Black', Arial", borde=0, giro=0, mas=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    g = f' transform="rotate({giro} {f(x)} {f(y)})"' if giro else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="{fuente}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}{g}{mas}>{t}</text>')


def g_(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def capas(fondo="", medio="", frente=""):
    return escenarios.Capas(fondo, medio, frente)


def grad(id_, paradas):
    return escenarios._grad(id_, paradas)


def aparece(contenido, t, dur, fundido=0.08, hasta=None):
    tiempos, vals = [0, t, t + fundido], [0, 0, 1]
    if hasta:
        tiempos += [hasta, hasta + 0.2]
        vals += [1, 0]
    return f'<g opacity="0">{anima("opacity", tiempos, vals, dur)}{contenido}</g>'


def brota(contenido, x, y, t, dur, largo=0.45):
    """Entra creciendo desde (x, y) con rebote y apareciendo."""
    return aparece(
        f'<g transform="translate({f(x)} {f(y)})"><g>'
        f'{transforma("scale", [0, t, t + largo * 0.7, t + largo], [0.05, 0.05, 1.12, 1], dur, "0.3 0.7 0.3 1")}'
        f'<g transform="translate({f(-x)} {f(-y)})">{contenido}</g></g></g>', t, dur)


def mueve(contenido, tiempos, valores, dur, curvas="0.65 0 0.35 1"):
    return f'<g>{transforma("translate", tiempos, valores, dur, curvas)}{contenido}</g>'


def destello(t, dur, color="#ffffff", pico=0.8):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.05, t + 0.3], [0, 0, pico, 0], dur)}</rect>')


def sombra_suelo(x, y, rx, op=0.3):
    return e_(x, y + 8, rx, rx * 0.14, "#05040f", op=op)


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1):
    """Personaje sin rig animado: figurantes, retratos y siluetas."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, False)
    return en(x, y, escribir([arbol]), s)


def animado(uid, dur, actor, enc, i=0):
    """El SVG de un actor suelto, para recortarlo o girarlo por fuera."""
    return Plano(uid, dur)._actor(i, actor, enc)


def silueta(contenido, color, uid, op=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    matriz = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<defs><filter id="{uid}sil" x="-30%" y="-30%" width="160%" height="160%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{matriz}"/></filter></defs>'
            f'<g filter="url(#{uid}sil)" opacity="{op}">{contenido}</g>')


def chispas(x, y, t, dur, color="#ffe27a", n=9, radio=130, semilla=1):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        a = math.tau * i / n + rnd.uniform(-0.2, 0.2)
        d = radio * rnd.uniform(0.6, 1.2)
        x1, y1 = x + d * math.cos(a), y + d * math.sin(a)
        raya = p_(f"M {f(x)} {f(y)} l {f(22 * math.cos(a))} {f(22 * math.sin(a))}", borde=9, color=color)
        out += mueve(raya, [0, t, t + 0.45], ["0 0", "0 0", f"{f(x1 - x)} {f(y1 - y)}"], dur, LLEGA)
    return aparece(out, t, dur, 0.03, hasta=t + 0.4)


def notas(x, y, dur, t=0.0, color="#ffe27a", n=4, semilla=2):
    """Corcheas que suben flotando."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        dx, p = rnd.uniform(-90, 90), rnd.uniform(1.7, 2.3)
        nota = (p_("M 14 0 V -58 Q 38 -52 40 -30", borde=15) + p_("M 14 0 V -58 Q 38 -52 40 -30", borde=7, color=color)
                + e_(2, 2, 17, 12, color, 6))
        out += (f'<g transform="translate({f(x)} {f(y)})"><g opacity="0">'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(p)}s" begin="{f(t + i * 0.4)}s" '
                f'repeatCount="indefinite" values="0 0;{f(dx)} -90;{f(dx * 0.4)} -200"/>'
                f'<animate attributeName="opacity" dur="{f(p)}s" begin="{f(t + i * 0.4)}s" repeatCount="indefinite" '
                f'keyTimes="0;0.15;0.75;1" values="0;1;1;0"/>{nota}</g></g>')
    return out


# ================================================================ objetos

def pastel(x, y, s, uid, apagada=None, dur=4.0):
    """Tarta de chocolate con guindas y una vela; (x, y) es el centro de su base."""
    llama = (p_("M 0 -46 C 22 -20 18 4 0 6 C -18 4 -22 -20 0 -46 Z", "#ffb02e", 6)
             + p_("M 0 -26 C 9 -12 8 0 0 1 C -8 0 -9 -12 0 -26 Z", "#fff3b0"))
    llama = (f'<g transform="translate(0 -300)">{atm.brillo(uid + "v", 0, -16, 120, 120, "#ffcf6a", 0.8)}'
             f'<g>{ciclo("scale", ["1 1", "0.86 1.14", "1.08 0.92", "1 1"], 0.5)}{llama}</g></g>')
    if apagada is not None:
        llama = (f'<g>{anima("opacity", [0, apagada, apagada + 0.1], [1, 1, 0], dur)}{llama}</g>'
                 + aparece(atm.humo(uid, 0, -306, "#c9cbd6", 5, 190, 1.5, 0.55), apagada, dur))
    guindas = "".join(c_(gx, gy, 27, "#d8283c", 7) + c_(gx - 8, gy - 9, 7, "#ff9aa6")
                      for gx, gy in ((-128, -196), (-70, -168), (70, -168), (128, -196), (-60, -228), (60, -228)))
    copos = "".join(r_(px, py, 20, 7, "#2a1410", 0, 3) for px, py in
                    ((-150, -120), (-90, -70), (-30, -110), (40, -60), (100, -105), (150, -60), (-140, -40), (10, -35)))
    cuerpo = (e_(0, 6, 260, 46, "#e9edf6", 9) + e_(0, -4, 226, 36, "#cfd5e6")
              + p_("M -190 -188 L -190 -36 C -150 26 150 26 190 -36 L 190 -188 Z", "#6b3424", 10)
              + copos
              + p_("M -190 -100 C -110 -58 110 -58 190 -100", borde=16, color="#f0b6c0")
              + e_(0, -188, 190, 52, "#3f1d14", 10)
              + p_("M -186 -182 C -178 -110 -152 -110 -146 -158 C -130 -140 -118 -86 -96 -92 C -76 -96 -84 -140 -60 -140 "
                   "C -20 -136 -30 -106 0 -104 C 30 -106 18 -138 58 -140 C 90 -140 80 -76 106 -80 C 130 -84 124 -140 146 -152 "
                   "C 162 -110 182 -124 186 -182 C 100 -130 -100 -130 -186 -182 Z", "#3f1d14", 8)
              + guindas
              + r_(-13, -300, 26, 104, "#f4f0e8", 7, 6) + p_("M -13 -272 L 13 -254 M -13 -238 L 13 -220", borde=8, color="#e2578f")
              + llama)
    return en(x, y, sombra_suelo(0, 8, 250, 0.3) + cuerpo, s)


def glados(uid, x, y, s=1.0, modulos=(0, 1, 2, 3), ojo=OJO, parpado=0.0, mira=(0, 0), rota=0.0,
           vaiven=True, cables=True):
    """
    GLaDOS colgada del techo; (x, y) es el centro de la cabeza.
    `parpado` 0..1 entorna el ojo (amenaza); `modulos` los núcleos que le quedan.
    """
    out = ""
    if cables:
        for x0, x1, w, col in ((-150, -96, 20, "#2b2f40"), (140, 90, 24, "#3a3f52"), (-70, -40, 14, "#565d74"),
                               (60, 46, 12, "#e8542a")):
            d = f"M {x0} -900 C {x0 - 60} -640 {x1 + 90} -470 {x1} -260"
            out += p_(d, borde=w + 10) + p_(d, borde=w, color=col)
        # columna: anillos hasta el techo
        out += p_("M -54 -900 H 54 L 40 -330 H -40 Z", "#2b2f40", 9)
        for yy in range(-820, -340, 92):
            out += r_(-70, yy, 140, 46, "#e9ecf2", 8, 20) + r_(-42, yy + 14, 84, 14, "#565d74", 0, 7)
    # chasis: caparazón blanco con entrañas negras
    out += (p_("M -90 -350 C -200 -330 -218 -218 -156 -150 L -60 -96 L 60 -96 L 156 -150 C 218 -218 200 -330 90 -350 Z",
               "#f0f2f6", 10)
            + p_("M 40 -346 C 150 -320 180 -230 130 -160 L 60 -100 L 156 -150 C 218 -218 200 -330 90 -350 Z", "#c3c9d8")
            + p_("M -96 -296 H 96 L 70 -190 H -70 Z", "#23263a", 8)
            + "".join(c_(cx, -244, 14, col, 5, extra=ciclo_attr("opacity", [1, 0.3, 1], 1.3, i * 0.4))
                      for i, (cx, col) in enumerate(((-44, "#ff4b4b"), (0, "#ffd21e"), (44, "#5ad1ff"))))
            + p_("M -156 -150 C -90 -190 90 -190 156 -150", borde=9))
    # cuello
    cuello = "M 0 -110 C 40 -88 34 -62 0 -48"
    out += p_(cuello, borde=74) + p_(cuello, borde=56, color="#3a3f52") + p_("M -30 -92 L 34 -86 M -26 -66 L 32 -62", borde=9)
    nucleos = ((-214, -292, "#b35ce8"), (214, -300, "#3fb8ff"), (-226, -130, "#ff8a1e"), (222, -124, "#ff4b5c"))
    for i in modulos:
        mx, my, col = nucleos[i]
        brazo = f"M {f(mx * 0.62)} {f(my * 0.86 - 28)} L {mx} {my}"
        out += (p_(brazo, borde=30) + p_(brazo, borde=14, color="#8b93a8")
                + f'<g>{ciclo("translate", ["0 0", "0 -9", "0 0"], 2.2, i * 0.5)}{nucleo(mx, my, col)}</g>')
    # cabeza
    ry = 34 * (1 - parpado)
    cabeza = (p_("M -182 -6 C -172 -92 -84 -112 0 -106 C 96 -112 178 -84 184 -2 C 180 66 108 116 0 122 "
                 "C -106 116 -180 76 -182 -6 Z", "#f4f5f8", 11)
              + p_("M 60 -102 C 140 -90 182 -50 184 -2 C 180 66 108 116 0 122 C 90 92 140 40 136 -10 C 130 -58 100 -88 60 -102 Z", "#c3c9d8")
              + p_("M -128 -16 C -118 -66 -60 -72 0 -70 C 70 -72 122 -62 132 -12 C 130 46 74 80 0 82 C -70 80 -126 50 -128 -16 Z", "#181a28", 9)
              + p_("M -182 -20 L -214 -32 L -216 40 L -176 40 Z M 184 -20 L 216 -32 L 218 40 L 178 40 Z", "#2b2f40", 8)
              + p_("M -104 -90 Q 0 -112 104 -90", borde=8)
              + atm.brillo(uid + "ojo", mira[0], mira[1], 130, 120, ojo, 0.75)
              + c_(mira[0], mira[1], 56, "#2b2f40", 7) + c_(mira[0], mira[1], 40, ojo, 6)
              + c_(mira[0], mira[1], 17, claro(ojo, 0.6)) + c_(mira[0] - 15, mira[1] - 16, 9, "#ffffff"))
    if parpado:
        alto, bajo = mira[1] - ry - 4, mira[1] + ry + 10
        cabeza += (p_(f"M -100 -42 C -70 -74 70 -74 100 -42 L 74 {f(alto + 12)} Q 0 {f(alto - 10)} -74 {f(alto - 2)} Z",
                      "#c3c9d8", 8)
                   + p_(f"M -92 52 Q 0 {f(bajo - 8)} 92 52 C 60 80 -60 80 -92 52 Z", "#8b93a8", 8))
    out += f'<g transform="rotate({f(rota)})">{cabeza}</g>'
    if vaiven:
        out = f'<g>{ciclo("translate", ["0 0", "12 8", "0 0", "-12 6", "0 0"], 4.2)}{out}</g>'
    return en(x, y, out, s)


def nucleo(x, y, color, s=1.0):
    """Un módulo esférico con su ojo de color."""
    return en(x, y, c_(0, 0, 56, "#d9dde8", 9) + p_("M -52 -18 Q 0 -44 52 -18 M -52 20 Q 0 46 52 20", borde=7)
              + c_(0, 0, 30, "#23263a", 7) + c_(0, 0, 18, color) + c_(-6, -7, 6, "#ffffff")
              + atm.brillo(f"nuc{int(x)}{int(y)}{color[1:]}", 0, 0, 62, 62, color, 0.5), s)


def torreta(uid, x, y, s=1.0, laser=None, giro=0.0, fase=0.0):
    """Torreta blanca de un ojo rojo; (x, y) es el suelo."""
    patas = "M -30 -96 L -92 0 M 30 -96 L 92 0 M 0 -90 L 0 -14"
    out = sombra_suelo(0, 0, 100) + p_(patas, borde=22) + p_(patas, borde=9, color="#8b93a8")
    if laser is not None:
        lx, ly = (laser[0] - x) / s, (laser[1] - y) / s
        out += p_(f"M 0 -212 L {f(lx)} {f(ly)}", borde=6, color="#ff3344", op=0.85,
                  extra=ciclo_attr("opacity", [0.9, 0.35, 0.9], 0.7, fase))
    cuerpo = (p_("M 0 -330 C 60 -328 84 -250 82 -190 C 80 -122 46 -86 0 -84 C -46 -86 -80 -122 -82 -190 C -84 -250 -60 -328 0 -330 Z",
                 "#f4f5f8", 9)
              + p_("M 20 -326 C 64 -310 84 -250 82 -190 C 80 -122 46 -86 0 -84 C 40 -110 56 -150 54 -200 C 52 -260 44 -306 20 -326 Z", "#c3c9d8")
              + p_("M -18 -328 Q -26 -210 -16 -86 M 18 -328 Q 26 -210 16 -86", borde=6)
              + atm.brillo(uid + "t", 0, -212, 76, 76, "#ff3344", 0.8)
              + c_(0, -212, 30, "#23263a", 7) + c_(0, -212, 17, "#ff3344") + c_(-5, -218, 6, "#ffd0d0"))
    out += f'<g transform="rotate({f(giro)} 0 -96)"><g>{ciclo("rotate", ["-3 0 -96", "3 0 -96", "-3 0 -96"], 2.0, fase)}{cuerpo}</g></g>'
    return en(x, y, out, s)


def corazon(x, y, s, color="#ff6fae", borde=7):
    return en(x, y, p_("M 0 38 C -60 0 -52 -44 -26 -46 C -10 -46 -2 -34 0 -24 C 2 -34 10 -46 26 -46 C 52 -44 60 0 0 38 Z",
                       color, borde), s)


def cubo(x, y, s=1.0):
    """El cubo de compañía; (x, y) es el suelo bajo su cara frontal."""
    out = (sombra_suelo(30, 0, 150)
           + p_("M -100 -200 L -46 -250 L 154 -250 L 100 -200 Z", "#cfd4e2", 9)
           + p_("M 100 -200 L 154 -250 L 154 -54 L 100 0 Z", "#8b93a8", 9)
           + r_(-100, -200, 200, 200, "#b4bacb", 9, 8))
    for cx, cy in ((-100, -200), (100, -200), (-100, 0), (100, 0)):
        out += r_(cx - 30, cy - 30, 60, 60, "#e9ecf2", 7, 16)
    out += (p_("M -70 -100 H 70 M 0 -170 V -30", borde=10, color="#6d748c") + c_(0, -100, 52, "#e9ecf2", 8)
            + corazon(0, -96, 0.82) + corazon(127, -130, 0.45))
    return en(x, y, out, s)


def portal(uid, x, y, rx, ry, color, t=None, dur=4.0, dentro=None):
    """Óvalo de borde brillante. Con `t` se abre en ese instante."""
    cid = f"{uid}pt{int(x)}{int(y)}"
    interior = dentro if dentro is not None else (
        e_(x, y, rx, ry, oscuro(color, 0.72))
        + "".join(e_(x, y, rx * k, ry * k, "none", extra=ciclo_attr("opacity", [0.2, 0.8, 0.2], 1.6, i * 0.4)).replace(
            'fill="none"', f'fill="none" stroke="{color}" stroke-width="7"')
            for i, k in enumerate((0.72, 0.48, 0.24))))
    borde = (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{TINTA}" stroke-width="38"/>'
             f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{color}" stroke-width="24"/>'
             f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{claro(color, 0.65)}" stroke-width="8" '
             f'stroke-dasharray="90 60">{ciclo_attr("stroke-dashoffset", [0, -300], 1.4, 0, "0.3 0.3 0.7 0.7")}</ellipse>')
    out = (atm.brillo(cid, x, y, rx * 1.7, ry * 1.35, color, 0.75)
           + f'<defs><clipPath id="{cid}c"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/></clipPath></defs>'
           + f'<g clip-path="url(#{cid}c)">{interior}</g>' + borde)
    return out if t is None else brota(out, x, y, t, dur, 0.5)


def cartel(x, y, texto, tam=46, w=520):
    """Placa del laboratorio, parte del decorado."""
    return (r_(x - w / 2, y - tam, w, tam * 1.55, "#23263a", 7, 10) + r_(x - w / 2 + 14, y + tam * 0.34, w - 28, 6, AZUL)
            + t_(x, y + tam * 0.08, texto, tam, "#f4f5f8"))


# ================================================================ escenarios

def paneles(x0, y0, x1, y1, lado, color="#e6eaf2", junta="#aab2c6", semilla=1):
    """Pared de paneles cuadrados."""
    rnd = random.Random(semilla)
    out = r_(x0, y0, x1 - x0, y1 - y0, junta)
    y = y0
    while y < y1:
        x = x0
        while x < x1:
            c = oscuro(color, rnd.uniform(0, 0.09))
            out += r_(x + 3, y + 3, lado - 6, min(lado, y1 - y) - 6, c, 0, 6)
            out += p_(f"M {f(x + 12)} {f(y + 11)} h {f(lado * 0.5)}", borde=4, color="#ffffff", op=0.7)
            x += lado
        y += lado
    return out


def sala(uid, hz=1000, lado=180, semilla=1, luz=True):
    """Sala de pruebas blanca: paneles, suelo frío y tubos de luz."""
    suelo = hz + 130
    fondo = (paneles(-160, -200, W + 160, suelo, lado, semilla=semilla)
             + grad(f"{uid}techo", [(0, "#1a2440"), (1, "#1a2440")]))
    if luz:
        for x in (240, 784):
            fondo += atm.brillo(uid + f"l{x}", x, 180, 300, 260, "#ffffff", 0.9) + r_(x - 130, 150, 260, 30, "#ffffff", 6, 14)
    medio = r_(-160, suelo, W + 320, H - suelo + 200, "#9aa3bb", 8)
    for x in range(-700, 1800, 190):
        medio += p_(f"M {f(512 + (x - 512) * 0.42)} {suelo} L {x} {H + 100}", borde=4, color="#7d86a0")
    for y in (suelo + 70, suelo + 180, suelo + 340):
        medio += p_(f"M -160 {y} H 1200", borde=4, color="#7d86a0")
    medio += r_(-160, suelo, W + 320, 26, "#6d758f")
    return capas(fondo, medio)


def pintada(x, y, texto, tam, color, giro=0.0, t=None, dur=4.0, largo=0.7):
    """Letras pintadas a mano; con `t` se revelan de izquierda a derecha."""
    fuente = "'Marker Felt', 'Chalkduster', 'Comic Sans MS', cursive"
    letra = (t_(x, y, texto, tam, color, fuente, 0, giro)
             + t_(x + 3, y + 2, texto, tam, color, fuente, 0, giro, ' opacity="0.45"'))
    if t is None:
        return letra
    cid = f"pin{int(x)}{int(y)}{int(tam)}"
    return (f'<defs><clipPath id="{cid}"><rect x="{f(x - 480)}" y="{f(y - tam * 1.4)}" width="0" height="{f(tam * 2)}">'
            f'{anima("width", [0, t, t + largo], [0, 0, 960], dur, "0.45 0 0.55 1")}</rect></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{letra}</g>')


def trastienda(uid, semilla=9):
    """Detrás de los paneles: chapa oxidada, tuberías y una bombilla."""
    rnd = random.Random(semilla)
    out = [grad(f"{uid}ox", [(0, "#24160f"), (0.55, "#5a3320"), (1, "#1c110d")]),
           r_(-160, -200, W + 320, H + 400, f"url(#{uid}ox)")]
    for x in range(-160, 1200, 210):
        out.append(p_(f"M {x} -200 V {H}", borde=8, color="#160d0a"))
        for y in range(-100, H, 150):
            out.append(c_(x + 22, y, 8, "#8a5a38", 4))
    for _ in range(60):
        out.append(e_(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(14, 60), rnd.uniform(8, 36),
                      rnd.choice(("#8a4a24", "#70361c", "#3a2016")), op=0.45))
    for y, w, col in ((150, 56, "#6a5a4a"), (1210, 76, "#5a4a3e"), (1320, 36, "#7a4a2a")):
        out.append(p_(f"M -160 {y} C 260 {y + 22} 720 {y - 26} 1200 {y}", borde=w + 14))
        out.append(p_(f"M -160 {y} C 260 {y + 22} 720 {y - 26} 1200 {y}", borde=w, color=col))
        for x in (140, 560, 900):
            out.append(r_(x, y - w * 0.75, 38, w * 1.5, "#3a2c22", 7, 6))
    return "".join(out)


def rayas_presos(x, y, n=4, color="#e8d8c0"):
    out = ""
    for g in range(n):
        gx = x + g * 92
        out += p_(" ".join(f"M {gx + i * 17} {y} l {3 - i} 62" for i in range(4)) + f" M {gx - 10} {y + 48} l 74 -36",
                  borde=7, color=color, op=0.85)
    return out


def llamas(uid, x, y, w, h, semilla=3, n=9):
    rnd = random.Random(semilla)
    out = atm.brillo(uid + f"f{int(x)}", x, y - h * 0.3, w * 0.9, h * 1.1, "#ff7a1e", 0.85)
    for capa, (col, k, borde) in enumerate((("#e8421e", 1.0, 8), ("#ff9a1e", 0.68, 0), ("#ffe36a", 0.38, 0))):
        for i in range(n):
            cx = x - w / 2 + w * (i + 0.5) / n + rnd.uniform(-14, 14)
            alto = h * k * rnd.uniform(0.65, 1.1)
            an = w / n * 0.95
            d = (f"M {f(cx - an)} {f(y)} C {f(cx - an)} {f(y - alto * 0.5)} {f(cx + an * 0.3)} {f(y - alto * 0.55)} "
                 f"{f(cx - an * 0.1)} {f(y - alto)} C {f(cx + an * 1.2)} {f(y - alto * 0.5)} {f(cx + an)} {f(y - alto * 0.3)} "
                 f"{f(cx + an)} {f(y)} Z")
            llama = p_(d, col, borde)
            anim = ciclo("scale", ["1 1", "0.92 1.18", "1.05 0.85", "1 1"], rnd.uniform(0.4, 0.7), rnd.random())
            out += f'<g transform="translate({f(cx)} {f(y)})"><g>{anim}<g transform="translate({f(-cx)} {f(-y)})">{llama}</g></g></g>'
    return out


# ================================================================ planos

def S001(dur):
    """Gancho: el pastel prometido… y el sello de MENTIRA."""
    uid = "S001"
    fondo = [grad(f"{uid}bg", [(0, "#10142c"), (0.7, "#3a2450"), (1, "#140c1c")]),
             r_(-160, -200, W + 320, H + 400, f"url(#{uid}bg)"),
             atm.brillo(uid, 512, 760, 620, 560, "#ffb45a", 0.55)]
    for i in range(14):
        a = math.tau * i / 14
        rayo = p_(f"M 512 720 L {f(512 + 1300 * math.cos(a - .07))} {f(720 + 1300 * math.sin(a - .07))} "
                  f"L {f(512 + 1300 * math.cos(a + .07))} {f(720 + 1300 * math.sin(a + .07))} Z", "#ffd27a", op=0.09)
        fondo.append(rayo)
    mesa = (e_(512, 1060, 640, 150, "#2a1a30", 9) + e_(512, 1030, 600, 120, "#41284a"))
    tarta = brota(pastel(512, 940, 1.5, uid, apagada=2.75, dur=dur), 512, 830, 0.02, dur, 0.55)
    tarta = f'<g>{ciclo("translate", ["0 0", "0 -12", "0 0"], 2.0)}{tarta}</g>'
    # el ojo de ella asoma arriba, mirando el pastel
    ojo = aparece(atm.brillo(uid + "g", 512, 300, 190, 130, OJO, 0.7) + c_(512, 300, 62, "#181a28", 9)
                  + c_(512, 306, 40, OJO, 6) + c_(512, 310, 16, "#fff3b0")
                  + p_("M 424 272 Q 512 232 600 272", borde=20, color="#e9ecf2"), 0.7, dur, 0.5, hasta=2.5)
    sello = (r_(-370, -100, 740, 200, "#c8202e", 12, 22) + r_(-346, -78, 692, 156, "none", 0, 14)
             .replace('fill="none"', 'fill="none" stroke="#ffffff" stroke-width="10"')
             + t_(0, 46, "MENTIRA", 128, "#ffffff", borde=16))
    golpe = aparece(
        f'<g transform="translate(512 360) rotate(-8) scale(0.92)"><g>'
        f'{transforma("scale", [0, 2.55, 2.8], [2.6, 2.6, 1], dur, "0.55 0 0.85 0.4")}{sello}</g></g>', 2.55, dur, 0.1)
    tiembla = transforma("translate", [0, 2.8, 2.86, 2.94, 3.02], ["0 0", "0 0", "-20 12", "14 -8", "0 0"], dur)
    return Plano(uid, dur, capas("".join(fondo), mesa), delante=ojo + tarta + golpe, mover=tiembla,
                 atmosfera=atm.polvo(1, 34, "#ffe0a0", 250, 1200) + destello(2.8, dur, "#ff5a5a", 0.45),
                 vineta=0.75, foco=(512, 700), t_foto=3.6)


def _cristal(uid, x0, x1, y0, y1):
    """Reflejos y marco de la celda de cristal, por delante."""
    out = ""
    for x, a in ((x0 + 46, 0.3), (x0 + 110, 0.16), (x1 - 120, 0.22)):
        out += p_(f"M {x + 90} {y0 + 30} L {x} {y0 + 330}", borde=26, color="#ffffff", op=a)
    for x in (x0, x1):
        out += r_(x - 17, y0, 34, y1 - y0, "#8fb8d8", 8, 8, 0.95)
    out += r_(x0 - 30, y0 - 34, x1 - x0 + 60, 56, "#c9d3e6", 8, 14) + r_(x0 - 30, y1, x1 - x0 + 60, 50, "#8b93a8", 8, 12)
    return out


def S002(dur):
    """Medio: Chell abre los ojos y se incorpora en la celda de cristal."""
    uid = "S002"
    escena = sala(uid, hz=930, lado=190, semilla=2)
    cama = (r_(100, 1070, 824, 120, "#f4f5f8", 10, 50) + r_(130, 1030, 764, 70, "#9fd4ea", 9, 30)
            + r_(80, 660, 120, 440, "#e9ecf2", 10, 50) + e_(232, 1020, 90, 42, "#ffffff", 8)
            + r_(150, 1180, 70, 110, "#8b93a8", 9, 8) + r_(800, 1180, 70, 110, "#8b93a8", 9, 8))
    reloj = (r_(130, 450, 200, 108, "#181a28", 9, 14)
             + t_(230, 526, "60:00", 60, "#ff5a4a", "'Courier New', monospace"))
    tumbada = DE_PIE.con(torso=-32, cabeza_ladeo=-20, cabeza_baja=10, brazo_a=((22, 10), (8, 30)),
                         brazo_b=((22, 10), (8, 30)), pierna_a=((10, 82), (6, 0)), pierna_b=((16, 82), (10, 0)))
    sienta = tumbada.con(torso=6, cabeza_ladeo=0, cabeza_baja=-2)
    chell = Actor(CHELL, tumbada, Vista(giro=10), DORMIDA, borde="#bfe6ff", luz=-1, parpadeos=(2.45,),
                  claves=[(0.3, {}), (0.6, {"expresion": "neutral"}),
                          (1.5, {"pose": sienta, "expresion": "sorpresa", "mirada": (0.5, -0.4)}),
                          (2.1, {}), (2.6, {"mirada": (-0.6, -0.3)})])
    enc = encuadrar("medio", chell.esqueleto(), x=512, ajuste=0.82, dy=140)
    return Plano(uid, dur, escena, detras=cama + reloj, actores=[(chell, enc)],
                 delante=_cristal(uid, 82, 942, 200, 1420), atmosfera=atm.polvo(2, 26, "#ffffff", 250, 1200, 0.8),
                 rotulos=[rotulo("CHELL", 310, 100, t=1.3)], vineta=0.45, foco=(512, 700), t_foto=2.2)


def _camara_mini(x, y, w, h, uid, i, con_chell=False, luz=True):
    base = "#eef2fa" if luz else "#3a4262"
    out = r_(x, y, w, h, base, 7, 10)
    for k in range(1, 4):
        out += p_(f"M {x + w * k / 4} {y} V {y + h}", borde=3, color="#aab2c6" if luz else "#2a3050")
    out += p_(f"M {x} {y + h * 0.5} H {x + w}", borde=3, color="#aab2c6" if luz else "#2a3050")
    out += r_(x, y + h - 22, w, 22, "#8b93a8" if luz else "#262c46", 5)
    if luz:
        out += e_(x + 26, y + h * 0.55, 13, 30, "none").replace('fill="none"', f'fill="{oscuro(AZUL, .6)}" stroke="{AZUL}" stroke-width="7"')
        out += e_(x + w - 26, y + h * 0.4, 13, 30, "none").replace('fill="none"', f'fill="{oscuro(NARANJA, .6)}" stroke="{NARANJA}" stroke-width="7"')
    return out


def S003(dur):
    """Gran general: corte del subsuelo, cámaras apiladas hasta donde alcanza la vista."""
    uid = "S003"
    cielo = (grad(f"{uid}cielo", [(0, "#8fd0f0"), (1, "#ffe0a8")]) + r_(-160, -200, W + 320, 520, f"url(#{uid}cielo)")
             + c_(790, 230, 60, "#fff3c0") )
    trigo = "".join(p_(f"M {x} 330 q {6 if x % 2 else -6} -24 {10 if x % 3 else -4} -52", borde=7, color="#e8b83c")
                    for x in range(-100, 1140, 17))
    tierra = (grad(f"{uid}tierra", [(0, "#6a4430"), (0.3, "#3a2a3a"), (1, "#0c0a1c")])
              + r_(-160, 320, W + 320, H, f"url(#{uid}tierra)", 8))
    rnd = random.Random(33)
    rocas = "".join(e_(rnd.uniform(-60, 1080), rnd.uniform(380, 1500), rnd.uniform(10, 44), rnd.uniform(8, 26),
                       "#1c1426", op=0.6) for _ in range(46))
    pozo = r_(180, 330, 664, H, "#141c38", 9)
    cam = ""
    i = 0
    for fila, y in enumerate(range(470, 1500, 190)):
        for col, x in enumerate((206, 520)):
            dx = 18 if (fila + col) % 2 else -8
            cam += _camara_mini(x + dx, y + (34 if col else 0), 286, 150, uid, i, luz=(fila + col) % 3 != 2 or fila == 1)
            i += 1
        cam += p_(f"M 180 {y + 172} H 844", borde=18, color="#565d74")
    tubo = (p_("M 512 330 V 1600", borde=40) + p_("M 512 330 V 1600", borde=22, color="#8fb8d8")
            + mueve(c_(512, 380, 17, "#ffffff", 5), [0, dur], ["0 0", "0 900"], dur, "0.4 0.1 0.6 0.9"))
    chell = fijo(CHELL, SOSTIENE, 410, 770, 0.21, uid + "c", 12, "sorpresa", (0, -1))
    halo = atm.brillo(uid + "h", 382, 700, 110, 110, "#ffffff", 0.7)
    placa = cartel(512, 420, "APERTURE SCIENCE", 46, 610)
    flecha = mueve(p_("M 118 480 V 860 M 84 815 L 118 866 L 152 815", borde=22)
                   + p_("M 118 480 V 860 M 84 815 L 118 866 L 152 815", borde=10, color="#ffe27a"),
                   [0, 0.6, 1.4, 2.2], ["0 0", "0 34", "0 0", "0 34"], dur)
    contenido = cielo + trigo + tierra + rocas + pozo + cam + tubo + halo + chell + placa + flecha
    empuje = transforma("translate", [0, dur], ["0 0", "0 -120"], dur, "0.45 0.1 0.3 1")
    return Plano(uid, dur, capas(""), detras=f"<g>{empuje}{contenido}</g>",
                 atmosfera=atm.polvo(3, 30, "#bfd8ff", 400, 1300), vineta=0.55, camara=0, t_foto=1.9)


def S004(dur):
    """Sobre el hombro: la voz amable tiene cara de pantalla."""
    uid = "S004"
    escena = sala(uid, hz=1000, lado=170, semilla=4, luz=False)
    pant = (r_(230, 300, 700, 650, "#23263a", 12, 46) + r_(262, 332, 636, 586, "#0e1c38", 8, 28))
    cid = f"{uid}p"
    dentro = (atm.brillo(uid, 580, 640, 400, 340, "#2f6ab0", 0.8)
              + glados(uid, 590, 660, 0.78, parpado=0.0, mira=(-10, 6), rota=-7)
              + t_(580, 898, "GLaDOS", 64, "#f4f5f8", borde=10))
    pantalla = pant + f'<defs><clipPath id="{cid}"><rect x="262" y="332" width="636" height="586" rx="28"/></clipPath></defs><g clip-path="url(#{cid})">{dentro}</g>'
    ondas = ""
    for i in range(3):
        for lado, x in ((-1, 204), (1, 956)):
            r = 46 + i * 40
            ondas += p_(f"M {x} {620 - r} Q {x + lado * r * 0.75} 620 {x} {620 + r}", borde=14, color=AZUL,
                        extra=ciclo_attr("opacity", [0.1, 1, 0.1], 1.1, -i * 0.25))
    altavoz = r_(440, 964, 280, 80, "#3a3f52", 9, 20) + "".join(p_(f"M {x} 982 v 44", borde=10) for x in range(470, 700, 34))
    chell = Actor(CHELL, DE_PIE.con(cabeza_baja=-8), Vista(giro=150), "neutral", borde="#bfe6ff", luz=1, parpadeos=(),
                  claves=[(0.6, {}), (1.4, {"pose": DE_PIE.con(cabeza_baja=-12, cabeza_giro=14, cabeza_ladeo=10)})])
    enc = encuadrar("sobre_hombro", chell.esqueleto(), x=215, ajuste=1.0, dy=200)
    return Plano(uid, dur, escena, detras=brota(pantalla, 580, 620, 0.02, dur, 0.5) + ondas + altavoz,
                 actores=[(chell, enc)], atmosfera=notas(850, 330, dur, 0.5, "#bfe6ff", 2), vineta=0.5,
                 foco=(580, 620), t_foto=2.1)


def _mano_agarra(x, y, s, lado, piel):
    """Mano grande de Chell que sube a coger la pistola."""
    atras = detalle.brazo((lado * 250, 470), (lado * 60, 110), piel, piel)
    palma = detalle.palma((lado * 66, 120), 66, (lado * 4, 20), 62, piel)
    dedos = "".join(detalle.dedo([(lado * 40, 10 + i * 46), (-lado * 40, -6 + i * 46), (-lado * 80, -36 + i * 46)],
                                 (30, 27, 22), piel, una=False) for i in range(3))
    return en(x, y, atras + palma + dedos, s)


def S005(dur):
    """Detalle: la pistola de portales sube en su peana y dos manos la cogen."""
    uid = "S005"
    escena = escenarios.desenfocar(sala(uid, hz=900, lado=220, semilla=5), uid, 4)
    peana = (p_("M 430 1010 L 594 1010 L 640 1500 L 384 1500 Z", "#c3c9d8", 10)
             + r_(370, 966, 284, 60, "#f4f5f8", 10, 24) + r_(400, 1040, 224, 22, AZUL, 6, 10))
    luz = atm.brillo(uid, 512, 650, 420, 420, "#8fd4ff", 0.85)
    anillos = "".join(e_(512, 940 - i * 120, 190 - i * 26, 36, "none").replace(
        'fill="none"', f'fill="none" stroke="{AZUL}" stroke-width="10"').replace(
        "></ellipse>", f'>{ciclo_attr("opacity", [0.1, 0.9, 0.1], 1.2, -i * 0.3)}</ellipse>') for i in range(4))
    arma = en(500, 650, arma_portales(AZUL), 3.05, -14)
    arma = mueve(f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 1.8)}{arma}</g>',
                 [0, 0.7], ["0 320", "0 0"], dur, LLEGA)
    piel = CHELL.piel
    manos = (mueve(_mano_agarra(300, 760, 1.25, -1, piel), [0, 0.8, 1.6], ["-420 420", "-420 420", "0 0"], dur, LLEGA)
             + mueve(_mano_agarra(700, 800, 1.25, 1, piel), [0, 1.0, 1.8], ["420 420", "420 420", "0 0"], dur, LLEGA))
    return Plano(uid, dur, escena, detras=luz + peana + anillos + arma + manos,
                 atmosfera=chispas(720, 500, 1.85, dur, "#8fd4ff", 10, 220) + atm.polvo(5, 26, "#ffffff", 300, 1100),
                 vineta=0.6, foco=(512, 660), t_foto=2.4)


def disparo(x0, y0, x1, y1, color, t, dur, vuelo=0.28):
    bola = (atm.brillo(f"dis{int(x1)}{int(y1)}", x0, y0, 90, 90, color, 0.9) + c_(x0, y0, 30, color, 7)
            + c_(x0, y0, 14, "#ffffff"))
    viaje = mueve(bola, [0, t, t + vuelo], ["0 0", "0 0", f"{x1 - x0} {y1 - y0}"], dur, "0.4 0.2 0.8 0.8")
    estela = (f'<path d="M {x0} {y0} L {x1} {y1}" fill="none" stroke="{color}" stroke-width="18" stroke-linecap="round" '
              f'opacity="0">{anima("opacity", [0, t, t + 0.1, t + vuelo, t + vuelo + 0.3], [0, 0, 0.75, 0.75, 0], dur)}</path>')
    return estela + aparece(viaje, t, dur, 0.02, hasta=t + vuelo)


def S006(dur):
    """Medio: dos disparos y dos agujeros, uno azul y otro naranja."""
    uid = "S006"
    escena = sala(uid, hz=980, lado=200, semilla=6)
    pose_d = APUNTA_DER.con(cabeza_giro=26)
    pose_i = APUNTA_IZQ.con(cabeza_giro=-26)
    chell = Actor(CHELL, pose_d, Vista(giro=4), "determinacion", (0.8, -0.2), borde="#bfe6ff", luz=1,
                  parpadeos=(), claves=[(0.55, {}), (1.05, {"pose": pose_d.con(torso=-3, ladeo=-3)}),
                                        (1.35, {"pose": pose_d})])
    enc = encuadrar("medio", chell.esqueleto(), x=420, ajuste=0.58, dy=380)
    esq = chell.esqueleto()

    def boca(lado, signo):
        m = enc.punto(esq.xy(esq.brazos3[lado][2]))
        return (round(m[0] + signo * 100 * enc.s), round(m[1] - 4 * enc.s))

    b1 = boca("b", 1)
    hilo = p_("M 392 430 C 470 300 560 300 646 430", borde=11, color="#ffffff",
              extra=ciclo_attr("stroke-dashoffset", [0, -88], 1.0, 0, "0.3 0.3 0.7 0.7")).replace(
        'stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="22 22"')
    detras = (portal(uid, 790, 560, 128, 200, NARANJA, t=1.45, dur=dur)
              + portal(uid, 234, 560, 128, 200, AZUL, t=0.6, dur=dur) + aparece(hilo, 1.9, dur, 0.3))
    # el primer disparo sale hacia la izquierda, por encima; el segundo, a la derecha
    delante = (disparo(b1[0], b1[1], 234, 560, AZUL, 0.3, dur) + disparo(b1[0], b1[1], 790, 560, NARANJA, 1.15, dur))
    return Plano(uid, dur, escena, detras=detras, actores=[(chell, enc)], delante=delante, vineta=0.45,
                 foco=(512, 650), t_foto=2.3)


def S007(dur):
    """General: entra por el azul de abajo y sale por el naranja de arriba."""
    uid = "S007"
    fondo = sala(uid, hz=1180, lado=180, semilla=7, luz=False).fondo
    pisos = (r_(-160, 1290, W + 320, 400, "#9aa3bb", 9) + r_(-160, 1290, W + 320, 26, "#6d758f")
             + r_(100, 720, 1100, 56, "#c3c9d8", 9, 12) + r_(100, 776, 1100, 24, "#6d758f", 6, 8))
    azul = portal(uid, 790, 1050, 84, 232, AZUL)
    naranja = portal(uid, 236, 486, 84, 232, NARANJA)
    corre = con_arma(POSES["correr"], AZUL, "b")
    t0, t1 = 0.0, 1.9
    a = Actor(CHELL, corre, Vista(giro=74), "determinacion", (0.6, 0), borde="#bfe6ff", luz=1, parpadeos=())
    b = Actor(CHELL, corre.con(objeto=f"portal|{NARANJA}|b"), Vista(giro=74), "determinacion", (0.6, 0),
              borde="#ffd0a0", luz=1, parpadeos=(), fase=0.8)
    bote = ciclo("translate", ["0 0", "0 -20", "0 0"], 0.36)
    ea = animado(uid + "e", dur, a, Encuadre(470, 1290, 0.66), 0)
    eb = animado(uid + "s", dur, b, Encuadre(400, 720, 0.66), 1)
    entra = mueve(g_(ea, bote), [t0, t1], ["-190 0", "420 0"], dur, "0.3 0.2 0.7 0.8")
    sale = mueve(g_(eb, bote), [t0, 0.9, 2.5], ["-360 0", "-360 0", "320 0"], dur, "0.3 0.2 0.7 0.8")
    recortes = (f'<defs><clipPath id="{uid}in"><rect x="-200" y="700" width="990" height="900"/></clipPath>'
                f'<clipPath id="{uid}out"><rect x="236" y="100" width="1000" height="680"/></clipPath></defs>')
    detras = (pisos + azul + naranja + recortes + f'<g clip-path="url(#{uid}in)">{entra}</g>'
              + f'<g clip-path="url(#{uid}out)">{sale}</g>'
              + chispas(790, 1050, 0.9, dur, "#8fd4ff", 9, 190) + chispas(236, 490, 0.9, dur, "#ffc070", 9, 190, 4))
    return Plano(uid, dur, capas(fondo), detras=detras, vineta=0.45, foco=(512, 800), t_foto=1.55)


def confeti(semilla, t, dur, n=60):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, y = rnd.uniform(80, 944), rnd.uniform(-500, 500)
        col = rnd.choice(("#ff5d8a", "#ffd21e", "#5ad1ff", "#8fe07a", "#b35ce8", "#ff8a1e"))
        cae = rnd.uniform(500, 900)
        pieza = f'<g transform="translate({f(x)} {f(y)})"><g>{ciclo("rotate", [0, 180, 360], rnd.uniform(0.6, 1.4), rnd.random())}{r_(-12, -7, 24, 14, col, 3, 3)}</g></g>'
        out += mueve(pieza, [0, dur], ["0 0", f"{f(rnd.uniform(-60, 60))} {f(cae)}"], dur, "0.3 0.3 0.7 0.7")
    return aparece(out, t, dur, 0.2)


def S008(dur):
    """Primerísimo de GLaDOS, que baja hacia la cámara prometiendo un premio."""
    uid = "S008"
    fondo = (grad(f"{uid}bg", [(0, "#0c1030"), (1, "#26305a")]) + r_(-160, -200, W + 320, H + 400, f"url(#{uid}bg)")
             + "".join(e_(512, 640, r, r, "none").replace('fill="none"', 'fill="none" stroke="#3a4a80" stroke-width="16"')
                       for r in (340, 500, 680)))
    cab = glados(uid, 512, 690, 1.95, parpado=0.12, mira=(0, 8), rota=6, vaiven=True)
    baja = mueve(cab, [0, 0.9], ["0 -260", "0 0"], dur, LLEGA)
    regalo = brota(en(800, 340, r_(-80, -60, 160, 140, "#ff5d8a", 9, 12) + r_(-96, -92, 192, 46, "#ff7aa0", 9, 10)
                      + r_(-18, -92, 36, 172, "#ffd21e", 6, 4)
                      + p_("M 0 -94 C -90 -170 -110 -90 0 -94 C 110 -90 90 -170 0 -94 Z", "#ffd21e", 8), 1.0, 8),
                   800, 340, 0.6, dur)
    regalo = f'<g>{ciclo("translate", ["0 0", "0 -18", "0 0"], 1.4)}{regalo}</g>'
    return Plano(uid, dur, capas(fondo), detras=baja + regalo, atmosfera=atm.polvo(8, 30, "#ffe27a", 250, 1200)
                 + confeti(8, 1.1, dur, 24), vineta=0.6, foco=(512, 690), t_foto=2.0)


def globo(x, y, color, fase):
    return (f'<g>{ciclo("translate", ["0 0", "8 -22", "0 0"], 2.3, fase)}'
            + p_(f"M {x} {y + 96} q -26 60 6 130 q 22 56 -4 120", borde=6)
            + e_(x, y, 68, 86, color, 9) + p_(f"M {x - 14} {y + 84} L {x + 14} {y + 84} L {x} {y + 108} Z", color, 7)
            + e_(x - 24, y - 30, 15, 25, "#ffffff", op=0.6) + "</g>")


def S009(dur):
    """General: la fiesta y el pastel, y Chell que casi se lo cree."""
    uid = "S009"
    escena = sala(uid, hz=990, lado=190, semilla=9)
    banderas = p_("M 60 250 Q 512 420 964 250", borde=8)
    for i in range(11):
        u = (i + 0.5) / 11
        x = 60 + 904 * u
        y = 250 + 340 * u * (1 - u)
        banderas += p_(f"M {f(x - 34)} {f(y)} L {f(x + 34)} {f(y)} L {f(x)} {f(y + 74)} Z",
                       ("#ff5d8a", "#ffd21e", "#5ad1ff", "#8fe07a")[i % 4], 7)
    letrero = cartel(512, 450, "¡FIESTA!", 84, 440)
    globos = globo(150, 540, "#ff5d8a", 0) + globo(890, 500, "#5ad1ff", 0.9) + globo(820, 690, "#ffd21e", 1.6)
    peana = p_("M 590 1130 L 770 1130 L 800 1300 L 560 1300 Z", "#c3c9d8", 10) + r_(540, 1100, 280, 44, "#f4f5f8", 9, 16)
    tarta = brota(pastel(680, 1100, 0.86, uid, dur=dur), 680, 1000, 0.55, dur, 0.6)
    halo = atm.brillo(uid + "h", 680, 900, 320, 330, "#ffe27a", 0.8)
    chell = Actor(CHELL, con_arma(DE_PIE.con(brazo_b=((14, 6), (20, 20)))), Vista(giro=44), "neutral", (0.5, -0.1),
                  borde="#ffd06a", luz=1, parpadeos=(2.3,),
                  claves=[(0.5, {}), (1.1, {"expresion": ILUSION, "mirada": (0.8, 0.1),
                                            "pose": con_arma(DE_PIE.con(brazo_b=((14, 6), (20, 20)), torso=8, cabeza_baja=-5,
                                                                        brazo_a=((20, 40), (-30, 80)), mano_a="abierta"))})])
    enc = Encuadre(285, 1310, 0.86)
    return Plano(uid, dur, escena, detras=banderas + letrero + globos + halo + peana + tarta,
                 actores=[(chell, enc)], atmosfera=confeti(9, 0.1, dur), vineta=0.42, foco=(560, 800), t_foto=2.0)


def S010(dur):
    """Sobre el hombro: un panel se abre y detrás hay algo escrito."""
    uid = "S010"
    detras_pared = (trastienda(uid) + atm.brillo(uid, 600, 660, 340, 380, "#ffb45a", 0.55)
                    + rayas_presos(400, 420, 4) + pintada(610, 620, "¡NO LE CREAS!", 62, "#e8d8c0", -5)
                    + en(600, 800, p_("M -90 40 V -40 H 90 V 40 Z M -90 0 Q 0 30 90 0 M 0 -40 V -90", borde=10, color="#ff8a7a")
                         + p_("M -120 -100 L 120 70 M 120 -100 L -120 70", borde=18, color="#d8283c"))
                    + rayas_presos(440, 940, 3))
    cid = f"{uid}hueco"
    hueco = (370, 330, 500, 760)
    pared = paneles(-160, -200, W + 160, 1150, 190, semilla=10)
    mask = (f'<defs><clipPath id="{cid}"><rect x="{hueco[0]}" y="{hueco[1]}" width="{hueco[2]}" height="{hueco[3]}"/></clipPath></defs>')
    abierto = (mask + f'<g clip-path="url(#{cid})">{detras_pared}</g>' + r_(*hueco, "none").replace(
        'fill="none"', f'fill="none" stroke="{TINTA}" stroke-width="16"'))
    panel = (r_(hueco[0], hueco[1], hueco[2], hueco[3], "#dfe3ee", 10, 8)
             + p_(f"M {hueco[0] + 30} {hueco[1] + 30} h 200", borde=8, color="#ffffff")
             + p_(f"M {hueco[0]} {hueco[1] + 380} h {hueco[2]} M {hueco[0] + 250} {hueco[1]} v {hueco[3]}", borde=7, color="#aab2c6"))
    desliza = mueve(panel, [0, 0.15, 1.35], ["0 0", "0 0", "430 0"], dur, "0.45 0 0.2 1")
    suelo = r_(-160, 1150, W + 320, 500, "#9aa3bb", 9) + r_(-160, 1150, W + 320, 24, "#6d758f")
    chell = Actor(CHELL, DE_PIE, Vista(giro=138), "neutral", borde="#ffb45a", luz=1, parpadeos=(),
                  claves=[(0.7, {}), (1.6, {"pose": DE_PIE.con(torso=8, cabeza_giro=10, cabeza_baja=-3)})])
    enc = encuadrar("sobre_hombro", chell.esqueleto(), x=210, ajuste=0.92, dy=120)
    return Plano(uid, dur, capas(pared + abierto, suelo), detras=desliza, actores=[(chell, enc)],
                 atmosfera=atm.polvo(10, 30, "#ffd0a0", 330, 1100), vineta=0.62, foco=(620, 700), t_foto=2.2)


def S011(dur):
    """Detalle: la pintada se lee bajo la linterna."""
    uid = "S011"
    fondo = trastienda(uid, 21) + rayas_presos(120, 250, 3) + rayas_presos(640, 1010, 3)
    goteo = "".join(p_(f"M {x} {y} v {l}", borde=9, color="#f0e6d4",
                       extra=anima("stroke-dashoffset", [0, t, t + 0.8], [l, l, 0], dur)).replace(
        "stroke-linecap", f'stroke-dasharray="{l}" stroke-linecap')
        for x, y, l, t in ((330, 520, 70, 1.0), (690, 690, 90, 1.3), (262, 850, 60, 1.5), (610, 866, 100, 1.7)))
    frase = (pintada(500, 480, "EL PASTEL", 138, "#f0e6d4", -5, t=0.15, dur=dur, largo=0.5)
             + pintada(520, 660, "ES", 138, "#f0e6d4", 3, t=0.6, dur=dur, largo=0.3)
             + pintada(505, 850, "MENTIRA", 172, "#ff5a4a", -3, t=0.85, dur=dur, largo=0.55))
    tachado = en(806, 640, p_("M -70 30 V -30 H 70 V 30 Z M -70 0 Q 0 22 70 0 M 0 -30 V -66", borde=9, color="#f0e6d4")
                 + p_("M -90 -74 L 90 60 M 90 -74 L -90 60", borde=15, color="#ff5a4a"), 0.85, 6)
    luz = (f'<defs><radialGradient id="{uid}lin" cx="0.5" cy="0.43" r="0.62"><stop offset="0.45" stop-color="#05040f" stop-opacity="0"/>'
           f'<stop offset="1" stop-color="#05040f" stop-opacity="0.85"/></radialGradient></defs>')
    linterna = mueve(f'<rect x="-300" y="-300" width="{W + 600}" height="{H + 600}" fill="url(#{uid}lin)"/>',
                     [0, 0.8, 1.6, 2.4], ["-190 -110", "90 30", "-20 60", "10 0"], dur)
    return Plano(uid, dur, capas(fondo), detras=atm.brillo(uid, 512, 660, 520, 420, "#ffc070", 0.45) + frase + goteo + tachado,
                 atmosfera=luz + linterna + atm.polvo(11, 34, "#ffe0b0", 300, 1100),
                 mover=transforma("translate", [0, dur], ["0 0", "0 -14"], dur), vineta=0.4, foco=(512, 660), t_foto=2.4)


def S012(dur):
    """General: la plataforma lleva a Chell hacia la boca del horno."""
    uid = "S012"
    fondo = (grad(f"{uid}bg", [(0, "#1c1424"), (0.6, "#4a2018"), (1, "#2a0e0a")])
             + r_(-160, -200, W + 320, H + 400, f"url(#{uid}bg)")
             + paneles(-160, -200, 1200, 700, 210, "#8a8494", "#4a4456", semilla=12)
             + atm.brillo(uid, 860, 850, 700, 640, "#ff7a1e", 0.7))
    horno = (r_(540, 450, 560, 920, "#3a2a2e", 12, 36)
             + p_("M 590 1150 V 780 C 590 560 950 540 1010 700 V 1150 Z", "#140808", 12)
             + "".join(c_(x, 500, 16, "#8a6a5a", 6) for x in range(580, 1060, 90)))
    cartel_h = cartel(760, 520, "INCINERADOR", 34, 300)
    fuego = llamas(uid, 790, 1150, 390, 400, 4, 8)
    riel = (r_(-160, 1180, 800, 44, "#565d74", 9, 8)
            + "".join(c_(x, 1202, 20, "#8b93a8", 6) for x in range(-60, 640, 100))
            + p_("M 40 1224 V 1600 M 420 1224 V 1600", borde=40) + p_("M 40 1224 V 1600 M 420 1224 V 1600", borde=22, color="#565d74"))
    chell = Actor(CHELL, con_arma(DE_PIE.con(brazo_b=((14, 6), (10, 20)))), Vista(giro=38), "neutral", (0.6, 0),
                  borde="#ff9a3a", luz=1, parpadeos=(),
                  claves=[(1.0, {}),
                          (1.7, {"expresion": "miedo", "mirada": (0.9, -0.1),
                                 "pose": con_arma(DE_PIE.con(torso=-12, brazo_b=((40, -10), (60, -20)),
                                                             brazo_a=((70, 30), (130, 30)), mano_a="abierta",
                                                             pierna_a=((10, -16), (8, -20)), pierna_b=((10, 20), (8, 0))))})])
    cuerpo = animado(uid, dur, chell, Encuadre(250, 1100, 0.8))
    plataforma = r_(100, 1100, 300, 46, "#c3c9d8", 10, 10) + r_(130, 1146, 240, 36, "#ffb03a", 8, 6) + "".join(
        p_(f"M {x} 1148 l -22 32", borde=12) for x in range(180, 380, 46))
    carro = mueve(plataforma + cuerpo, [0, dur], ["-60 0", "240 0"], dur, "0.3 0.15 0.7 0.85")
    ascuas = atm.polvo(12, 46, "#ffb03a", 500, 1200, 0.95)
    return Plano(uid, dur, capas(fondo), detras=horno + cartel_h + fuego + riel + carro, atmosfera=ascuas,
                 rotulos=[rotulo("ÚLTIMA PRUEBA", 320, 80, color="#ffffff", caja="#d8343f", t=0.3)],
                 vineta=0.55, foco=(620, 850), t_foto=2.9)


def S013(dur):
    """Americano: Chell huye por la trastienda y en la oscuridad se enciende un ojo."""
    uid = "S013"
    fondo = (trastienda(uid, 13) + r_(-160, -200, W + 320, H + 400, "#05040f", op=0.35)
             + atm.brillo(uid, -40, 1000, 520, 600, "#ff6a1e", 0.85)
             + portal(uid, 196, 870, 128, 300, AZUL,
                      dentro=r_(-100, 400, 600, 900, "#3a1208") + llamas(uid + "i", 196, 1180, 300, 380, 7, 6)))
    corre = con_arma(POSES["correr"].con(torso=14, cabeza_baja=-6), AZUL, "b")
    frena = con_arma(DE_PIE.con(brazo_b=((24, 10), (48, 30)), brazo_a=((24, -6), (20, 10)), torso=-5,
                                cabeza_baja=-18, cabeza_giro=22, pierna_a=((10, -14), (8, -18)), pierna_b=((12, 16), (8, 0))))
    chell = Actor(CHELL, corre, Vista(giro=34), "determinacion", (0.5, 0), borde="#ff9a3a", luz=-1, parpadeos=(),
                  claves=[(0.7, {}), (1.35, {"pose": frena, "expresion": "sorpresa", "mirada": (0.6, -0.8)})])
    cuerpo = animado(uid, dur, chell, Encuadre(450, 1345, 1.04))
    llega = mueve(cuerpo, [0, 1.2], ["-230 0", "0 0"], dur, "0.2 0.6 0.3 1")
    ojo = (atm.brillo(uid + "o", 720, 420, 300, 240, OJO, 0.85)
           + glados(uid, 720, 440, 0.72, parpado=0.25, mira=(-16, 14), rota=-10, modulos=(0, 1, 2, 3)))
    velo = (r_(-160, 1340, W + 320, 400, "#2a1a14", 9) + r_(-160, 1340, W + 320, 22, "#6a4a34")
            + "".join(p_(f"M {x} 1366 l -60 190", borde=6, color="#160d0a") for x in range(0, 1200, 150))
            + sombra_suelo(450, 1352, 170, 0.45))
    return Plano(uid, dur, capas(fondo), detras=aparece(ojo, 1.25, dur, 0.35) + velo + llega,
                 atmosfera=atm.polvo(13, 40, "#ffb03a", 500, 1250, 0.9), vineta=0.66, foco=(560, 650), t_foto=2.3)


def camara_glados(uid):
    fondo = (grad(f"{uid}cg", [(0, "#0a0c22"), (0.7, "#242c52"), (1, "#0c0e20")])
             + r_(-160, -200, W + 320, H + 400, f"url(#{uid}cg)"))
    for i, x in enumerate(range(-100, 1150, 170)):
        fondo += p_(f"M {x} -100 Q {512 + (x - 512) * 1.35} 700 {x} 1300", borde=14, color="#3a4472")
    for y in (260, 700, 1060):
        fondo += p_(f"M -160 {y} Q 512 {y + 130} 1180 {y}", borde=12, color="#3a4472")
    suelo = e_(512, 1370, 760, 190, "#1a2040", 10) + e_(512, 1370, 500, 120, "#232b52", 6)
    return capas(fondo, suelo)


def monitor(uid, x, y, w, h, texto, giro=0.0, color="#8fe0ff"):
    return en(x, y, r_(-w / 2, -h / 2, w, h, "#3a3f52", 8, 12) + r_(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24, "#0e2038", 0, 6)
              + p_(f"M {-w / 2 + 24} {h * 0.2} h {w * 0.5} M {-w / 2 + 24} {h * 0.32} h {w * 0.3}", borde=7, color=color,
                   extra=ciclo_attr("opacity", [1, 0.35, 1], 1.2, w / 100))
              + t_(0, -h * 0.04, texto, h * 0.24, color), 1.0, giro)


def S014(dur):
    """Contrapicado: GLaDOS entera, enorme, mandando sobre todo el laboratorio."""
    uid = "S014"
    mon = (monitor(uid, 196, 640, 186, 150, "PRUEBAS", -8) + monitor(uid, 828, 660, 186, 150, "PUERTAS", 9)
           + monitor(uid, 214, 860, 170, 130, "GAS", 5, "#8fe07a") + monitor(uid, 810, 880, 170, 130, "LUCES", -6))
    hilos = ""
    for x0, y0 in ((196, 640), (828, 660), (214, 860), (810, 880)):
        d = f"M 512 520 Q {(x0 + 512) / 2} {y0 + 190} {x0} {y0}"
        hilos += p_(d, borde=12, color="#05040f") + p_(d, borde=5, color=OJO,
                                                        extra=ciclo_attr("stroke-dashoffset", [60, 0], 0.7, 0, "0.3 0.3 0.7 0.7")).replace(
            "stroke-linecap", 'stroke-dasharray="20 40" stroke-linecap')
    ella = glados(uid, 512, 640, 1.04, parpado=0.3, mira=(0, 22))
    ella = mueve(ella, [0, 1.4], ["0 -90", "0 0"], dur, LLEGA)
    chell = fijo(CHELL, con_arma(DE_PIE.con(cabeza_baja=-14, brazo_b=((20, 8), (30, 20)))), 420, 1350, 0.42,
                 uid + "c", 160, "determinacion", luz=1)
    halo = atm.brillo(uid + "h", 512, 640, 460, 420, "#ffb45a", 0.35)
    return Plano(uid, dur, camara_glados(uid), detras=halo + hilos + mon + ella + chell,
                 atmosfera=atm.niebla(uid, 3, 1380, "#5a6ab8", 0.45, 5),
                 mover=transforma("translate", [0, dur], ["0 40", "0 -16"], dur, "0.3 0.3 0.4 1"),
                 vineta=0.6, foco=(512, 620), t_foto=1.7)


def S015(dur):
    """Flashback: bajan la palanca y el ojo se enciende entre batas que aplauden."""
    uid = "S015"
    fondo = (grad(f"{uid}fb", [(0, "#3a2c24"), (1, "#8a6a48")]) + r_(-160, -200, W + 320, H + 400, f"url(#{uid}fb)")
             + paneles(-160, 140, 1200, 900, 230, "#c9ae88", "#8a7050", semilla=15))
    apagada = glados(uid, 660, 560, 0.72, ojo="#4a4438", vaiven=False, parpado=0.5)
    encendida = aparece(glados(uid + "on", 660, 560, 0.72, ojo=OJO, vaiven=False), 1.05, dur, 0.1)
    publico = "".join(fijo(BATA, pose, x, y, s, f"{uid}s{i}", g, "feliz") for i, (pose, x, y, s, g) in enumerate((
        (POSES["brazos_cruzados"], 690, 1140, 0.5, -14), (DE_PIE, 880, 1180, 0.54, -24))))
    caja = (r_(100, 830, 360, 520, "#7a6a58", 12, 30) + r_(150, 870, 260, 300, "#4a3e34", 9, 18)
            + r_(256, 900, 48, 250, "#181410", 7, 18) + t_(358, 990, "ON", 46, "#8fe07a", borde=8)
            + t_(362, 1140, "OFF", 40, "#ff7a6a", borde=8) + c_(370, 900, 24, "#5a4a3a", 7)
            + aparece(c_(370, 900, 22, "#8fe07a", 6) + atm.brillo(uid + "led", 370, 900, 70, 70, "#8fe07a", 0.9), 1.0, dur))
    palanca = (p_("M 280 1030 L 280 780", borde=56) + p_("M 280 1030 L 280 780", borde=36, color="#c3c9d8")
               + r_(200, 716, 160, 80, "#d8343f", 10, 36))
    mano = (detalle.brazo((-120, 1180), (170, 830), "#e2b08c", "#eef0f6") + detalle.palma((180, 822), 62, (262, 764), 58, "#e2b08c")
            + "".join(detalle.dedo([(226 + i * 40, 746), (240 + i * 40, 700), (272 + i * 36, 752)], (27, 24, 20), "#e2b08c", una=False)
                      for i in range(3)))
    gira = (f'<g>{transforma("rotate", [0, 0.35, 1.0], ["-34 280 1030", "-34 280 1030", "24 280 1030"], dur, "0.55 0 0.3 1")}'
            f'{palanca}{mano}</g>')
    sepia = f'<rect width="{W}" height="{H}" fill="#c89a5a" opacity="0.14"/>'
    return Plano(uid, dur, capas(fondo), detras=publico + apagada + encendida + en(60, 0, caja + gira),
                 atmosfera=sepia + destello(1.05, dur, "#fff0b0", 0.6) + atm.polvo(15, 30, "#ffe8c0", 250, 1100),
                 vineta=0.72, foco=(500, 700), t_foto=1.7)


def bata_vacia(x, y, s, giro=0):
    """Una bata blanca que se ha quedado sin nadie, sobre su silla."""
    silla = (r_(-84, -300, 168, 200, "#565d74", 9, 30) + r_(-104, -120, 208, 36, "#3a3f52", 9, 12)
             + p_("M 0 -84 V -20 M -76 0 L 0 -28 L 76 0", borde=18))
    bata = (p_("M -46 -292 C -100 -280 -112 -230 -130 -110 L -92 -92 L -68 -190 L -86 -40 Q 0 -14 86 -40 "
               "L 68 -190 L 92 -92 L 130 -110 C 112 -230 100 -280 46 -292 L 0 -246 Z", "#eef0f6", 9)
            + p_("M -46 -292 L 0 -246 L 46 -292 M 0 -246 V -30", borde=7) + r_(28, -190, 40, 44, "#dfe3ee", 6, 6)
            + r_(-60, -214, 44, 30, "#8fb8d8", 6, 4))
    return en(x, y, sombra_suelo(0, 0, 130) + silla + bata, s, giro)


def S016(dur):
    """General: el gas verde sale de las rejillas; solo quedan batas vacías."""
    uid = "S016"
    escena = sala(uid, hz=950, lado=200, semilla=16, luz=False)
    mesas = (r_(90, 860, 300, 34, "#c3c9d8", 9, 8) + p_("M 120 894 V 1080 M 360 894 V 1080", borde=18)
             + r_(150, 780, 90, 80, "#181a28", 8, 8) + p_("M 290 860 L 300 800 H 332 L 342 860 Z", "#8fd0f0", 7)
             + r_(660, 880, 300, 34, "#c3c9d8", 9, 8) + p_("M 690 914 V 1100 M 930 914 V 1100", borde=18)
             + r_(760, 800, 110, 80, "#181a28", 8, 8))
    rejillas, nubes = "", ""
    for i, (x, y) in enumerate(((190, 380), (512, 300), (834, 380))):
        rejillas += r_(x - 84, y - 50, 168, 100, "#565d74", 10, 14) + "".join(
            p_(f"M {x - 60} {y + dy} h 120", borde=10) for dy in (-24, 0, 24))
        nubes += atm.humo(f"{uid}{i}", x, y + 20, "#8fe04a", 9, -620, 2.4, 2.1)
    rnd = random.Random(16)
    for i, (x, y) in enumerate(((190, 380), (512, 300), (834, 380))):
        for k in range(9):
            bx, by = x + rnd.uniform(-70, 70) * (1 + k * 0.2), y + 60 + k * 78
            puff = atm.brillo(f"{uid}g{i}{k}", bx, by, 74 + k * 10, 66 + k * 8, "#6fd028", 0.85)
            nubes += aparece(mueve(puff, [0, dur], ["0 0", f"{f(rnd.uniform(-30, 30))} 46"], dur), k * 0.14, dur, 0.4)
    batas = (bata_vacia(250, 1270, 0.95) + bata_vacia(560, 1130, 0.78, 3) + bata_vacia(800, 1300, 1.0, -4))
    capa = (f'<defs><linearGradient id="{uid}gas" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fe04a" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#5ab02a" stop-opacity="0.75"/></linearGradient></defs>')
    sube = mueve(f'<rect x="-160" y="500" width="{W + 320}" height="1200" fill="url(#{uid}gas)"/>',
                 [0, dur], ["0 520", "0 40"], dur, "0.3 0.2 0.5 1")
    return Plano(uid, dur, escena, detras=mesas + rejillas + batas,
                 atmosfera=nubes + capa + sube + f'<rect width="{W}" height="{H}" fill="#4a9a2a" opacity="0">{anima("opacity", [0, dur], [0, 0.22], dur)}</rect>',
                 vineta=0.6, foco=(512, 800), t_foto=2.0)


def S017(dur):
    """Picado: otra prueba, con cubo y torretas, y el contador que no para."""
    uid = "S017"
    fondo = paneles(-160, -200, W + 160, 620, 170, semilla=17)
    suelo = (p_("M -160 560 H 1200 V 1700 H -160 Z", "#aab2c6", 9)
             + "".join(p_(f"M {f(512 + (x - 512) * 0.5)} 560 L {x} 1600", borde=5, color="#8b93a8") for x in range(-500, 1600, 210))
             + "".join(p_(f"M -160 {y} H 1200", borde=5, color="#8b93a8") for y in (660, 800, 990, 1240))
             + r_(-160, 560, W + 320, 24, "#6d758f"))
    marcador = r_(300, 270, 424, 180, "#181a28", 10, 20) + t_(512, 330, "PRUEBA", 46, "#8fe0ff")
    for i, n in enumerate(("17", "18", "19")):
        ini = i * 0.85
        num = t_(512, 428, n, 96, "#ffd21e", "'Courier New', monospace")
        if i == 0:
            marcador += f'<g>{anima("opacity", [0, 0.82, 0.85], [1, 1, 0], dur)}{num}</g>'
        else:
            marcador += aparece(num, ini, dur, 0.03, hasta=ini + 0.83 if i < 2 else None)
    pantalla = (r_(434, 480, 156, 110, "#23263a", 9, 18) + c_(512, 535, 36, "#181a28", 6) + c_(512, 535, 23, OJO, 5)
                + c_(512, 535, 9, "#fff3b0") + atm.brillo(uid, 512, 535, 90, 90, OJO, 0.6))
    puertas = portal(uid, 176, 400, 62, 118, AZUL) + portal(uid, 866, 400, 62, 118, NARANJA)
    torretas = torreta(uid + "a", 220, 900, 0.82, laser=(470, 1010), giro=14) + torreta(uid + "b", 820, 960, 0.9, laser=(600, 1040), giro=-14, fase=0.3)
    corre = con_arma(POSES["correr"], AZUL, "b")
    chell = Actor(CHELL, corre, Vista(giro=62, picado=20), "determinacion", (0.5, 0), borde="#bfe6ff", luz=1, parpadeos=())
    cuerpo = animado(uid, dur, chell, Encuadre(470, 1230, 0.66))
    cuerpo = mueve(g_(cuerpo, ciclo("translate", ["0 0", "0 -18", "0 0"], 0.36)), [0, dur], ["-130 0", "150 0"], dur,
                   "0.3 0.2 0.7 0.8")
    return Plano(uid, dur, capas(fondo, suelo), detras=puertas + marcador + pantalla + torretas + cubo(770, 1250, 0.8) + cuerpo,
                 vineta=0.5, foco=(512, 800), t_foto=2.2)


def S018(dur):
    """Gran general: celdas y más celdas vacías; solo una con alguien."""
    uid = "S018"
    fondo = grad(f"{uid}n", [(0, "#0a0c20"), (1, "#1a2044")]) + r_(-160, -200, W + 320, H + 400, f"url(#{uid}n)")
    celdas = ""
    for fila in range(6):
        for col in range(5):
            x, y = -18 + col * 216, 150 + fila * 236
            viva = fila == 2 and col == 2
            if viva:
                continue
            celdas += (r_(x, y, 196, 214, "#232a4c", 8, 14) + r_(x + 14, y + 16, 168, 182, "#161b36", 0, 8)
                       + r_(x + 36, y + 150, 124, 30, "#39426a", 5, 12) + p_(f"M {x + 150} {y + 30} L {x + 40} {y + 110}", borde=10, color="#ffffff", op=0.07))
    x, y = 414, 622
    viva = (atm.brillo(uid, x + 98, y + 107, 260, 270, "#bfe6ff", 0.85) + r_(x, y, 196, 214, "#eef2fa", 9, 14)
            + paneles(x + 12, y + 12, x + 184, y + 202, 58, semilla=18) + r_(x + 24, y + 172, 148, 26, "#9fd4ea", 6, 10))
    chell = Actor(CHELL, POSES["sentado"].con(cabeza_baja=16, torso=10), Vista(giro=14), AGOTADA, (0, 0.6),
                  parpadeos=(0.4, 1.8), claves=[(0.8, {}), (1.6, {"pose": POSES["sentado"].con(cabeza_baja=-8, torso=2),
                                                                  "mirada": (0, -0.3)})])
    cuerpo = animado(uid, dur, chell, Encuadre(x + 98, y + 232, 0.34))
    marco = r_(x, y, 196, 214, "none", rx=14).replace('fill="none"', 'fill="none" stroke="#8fd4ff" stroke-width="12"')
    return Plano(uid, dur, capas(fondo), detras=celdas + viva + cuerpo + marco,
                 atmosfera=atm.polvo(18, 22, "#8fb0ff", 300, 1300, 0.6),
                 mover=transforma("translate", [0, dur], ["0 0", "0 -10"], dur),
                 vineta=0.72, foco=(512, 728), t_foto=2.0)


def estallido(uid, x, y, r):
    """Explosión de cómic: tres estrellas y su resplandor."""
    def estrella(r1, n, color, borde=0, giro=0.0):
        pts = " L ".join(f"{f(x + (r1 if i % 2 == 0 else r1 * 0.55) * math.cos(math.pi * i / n + giro))} "
                         f"{f(y + (r1 if i % 2 == 0 else r1 * 0.55) * math.sin(math.pi * i / n + giro))}"
                         for i in range(n * 2))
        return p_(f"M {pts} Z", color, borde)

    return (atm.brillo(uid, x, y, r * 2.2, r * 2.2, "#ff8a2a", 0.8) + estrella(r, 11, "#e8542a", 9)
            + estrella(r * 0.68, 9, "#ffa52e", 0, 0.3) + estrella(r * 0.38, 7, "#fff3b0", 0, 0.1))


def S019(dur):
    """Contrapicado: los módulos saltan uno a uno y GLaDOS revienta."""
    uid = "S019"
    ts = (1.15, 1.9, 2.6, 3.25)
    cx, cy, s = 560, 620, 0.98
    base = glados(uid, cx, cy, s, modulos=(), parpado=0.4, mira=(-14, 24), rota=-6, ojo="#ff5a2a", vaiven=False)
    pos = ((-214, -292, "#b35ce8"), (214, -300, "#3fb8ff"), (-226, -130, "#ff8a1e"), (222, -124, "#ff4b5c"))
    destinos = ((-180, 330), (60, 650), (60, 420), (-60, 380))
    mods = ""
    for i, ((mx, my, col), t, (dx, dy)) in enumerate(zip(pos, ts, destinos)):
        x, y = cx + mx * s, cy + my * s
        brazo = f"M {f(cx + mx * 0.62 * s)} {f(cy + (my * 0.86 - 28) * s)} L {f(x)} {f(y)}"
        mods += f'<g>{anima("opacity", [0, t, t + 0.05], [1, 1, 0], dur)}{p_(brazo, borde=30)}{p_(brazo, borde=14, color="#8b93a8")}</g>'
        giro = f'<g transform="translate({f(x)} {f(y)})"><g>{transforma("rotate", [0, t, t + 0.8], [0, 0, 340 if i % 2 else -340], dur, "0.3 0.3 0.6 1")}{nucleo(0, 0, col, s)}</g></g>'
        mods += mueve(giro, [0, t, t + 0.3, t + 0.9],
                      ["0 0", "0 0", f"{f(dx * 0.4)} -70", f"{dx} {dy}"], dur, "0.3 0.3 0.6 1")
        mods += chispas(x, y, t, dur, "#ffe27a", 9, 140, i + 3)
    revienta = 4.0
    boom = "".join(brota(estallido(f"{uid}b{i}", x, y, rad), x, y, revienta + i * 0.12, dur, 0.35)
                   for i, (x, y, rad) in enumerate(((470, 540, 150), (670, 390, 115), (610, 730, 105))))
    humo = aparece(atm.humo(uid, 600, 420, "#2b2832", 8, 380, 1.8, 1.7), ts[2], dur)
    caida = (f'<g>{transforma("translate", [0, ts[0], ts[0] + .12, ts[1], ts[1] + .12, ts[2], ts[2] + .12, ts[3], ts[3] + .12, revienta, revienta + 0.7], ["0 0", "0 0", "14 6", "0 6", "-14 12", "0 12", "14 20", "0 20", "-14 28", "0 28", "0 150"], dur, "0.3 0.3 0.6 1")}{base}</g>')
    tira = con_arma(DE_PIE.con(brazo_a=((134, 30), (166, 24)), mano_a="puno", brazo_b=((20, 10), (30, 26)),
                               pierna_a=((14, -12), (10, -14)), pierna_b=((16, 14), (10, 0)), cabeza_baja=-12), AZUL, "b")
    jala = tira.con(brazo_a=((42, -20), (24, 50)), torso=-10, cabeza_baja=-6)
    claves = [(ts[0] - 0.35, {})]
    for t in ts:
        claves += [(t, {"pose": jala}), (t + 0.32, {"pose": tira})]
    chell = Actor(CHELL, tira, Vista(giro=30, picado=-10), "furia", (0.5, -0.6), borde="#ff8a3a", luz=1, parpadeos=(),
                  claves=claves[:-1])
    enc = Encuadre(290, 1390, 0.82)
    tiembla = transforma("translate", [0, revienta, revienta + .07, revienta + .14, revienta + .21, revienta + .3],
                         ["0 0", "0 0", "-18 10", "16 -8", "-8 4", "0 0"], dur)
    return Plano(uid, dur, camara_glados(uid), detras=caida + humo + mods + boom, actores=[(chell, enc)], mover=tiembla,
                 atmosfera=destello(revienta, dur, "#fff0c0", 0.85) + atm.polvo(19, 40, "#ffb03a", 300, 1300),
                 vineta=0.6, foco=(520, 650), t_foto=3.05)


def S020(dur):
    """Picado: Chell tumbada al sol en el aparcamiento, y alguien canta."""
    uid = "S020"
    fondo = (grad(f"{uid}c", [(0, "#4aa8e8"), (1, "#d8f0ff")]) + r_(-160, -200, W + 320, 760, f"url(#{uid}c)")
             + atm.brillo(uid, 210, 320, 260, 260, "#fff0a0", 0.9) + c_(210, 320, 74, "#ffe25a", 8))
    for x, y, k in ((640, 280, 1.0), (880, 420, 0.7), (440, 440, 0.55)):
        nube = "".join(c_(x + dx * k, y + dy * k, r * k, "#ffffff") for dx, dy, r in ((-60, 10, 42), (0, -14, 58), (66, 12, 40)))
        fondo += mueve(nube, [0, dur], ["0 0", "50 0"], dur, "0.3 0.3 0.7 0.7")
    rnd = random.Random(20)
    trigo = r_(-160, 540, W + 320, 200, "#e8b83c", 8)
    for i in range(150):
        x = -120 + i * 8.6 + rnd.uniform(-5, 5)
        y = rnd.uniform(560, 650)
        espiga = p_(f"M {f(x)} {f(y + 70)} Q {f(x + 4)} {f(y + 30)} {f(x)} {f(y)}", borde=6, color="#b07a1e") + e_(x, y - 8, 8, 20, "#ffd45a", 4)
        trigo += f'<g>{ciclo("translate", ["0 0", "8 2", "0 0"], 2.4, x / 300)}{espiga}</g>'
    asfalto = (r_(-160, 700, W + 320, 1000, "#6a6e80", 9)
               + p_("M 180 710 L -40 1536 M 520 710 L 520 800 M 860 710 L 1070 1536", borde=18, color="#f4f4e8", op=0.85)
               + p_("M 120 1180 l 60 22 l 30 46 M 760 760 l 40 26", borde=6, color="#43465a"))
    caseta = (r_(770, 470, 170, 260, "#8b93a8", 10, 10) + r_(800, 540, 110, 190, "#2b2f40", 9, 6) + r_(752, 440, 206, 46, "#c3c9d8", 9, 8))
    restos = (nucleo(800, 1270, "#ff8a1e", 0.75) + atm.humo(uid, 804, 1230, "#8b8b98", 5, 260, 2.6, 0.9)
              + p_("M 110 1330 l 90 -40 l 40 60 l -100 30 Z", "#e9ecf2", 9))
    radio = (r_(560, 620, 200, 130, "#2b2f40", 10, 20) + c_(610, 686, 38, "#565d74", 8) + c_(610, 686, 14, "#181a28")
             + c_(712, 660, 16, OJO, 5, extra=ciclo_attr("opacity", [1, 0.2, 1], 0.6))
             + p_("M 600 620 L 560 540", borde=12))
    chell = Actor(CHELL, DE_PIE.con(brazo_a=((64, 8), (88, 6)), brazo_b=((46, 6), (20, 8)), mano_a="abierta",
                                    pierna_b=((18, 0), (6, 0))),
                  Vista(giro=0), DORMIDA, borde="#fff0b0", luz=1, parpadeos=(),
                  claves=[(1.5, {}), (2.2, {"expresion": AGOTADA, "mirada": (0, -0.5)}), (2.9, {"expresion": "sorpresa"})])
    cuerpo = animado(uid, dur, chell, Encuadre(0, 0, 0.8))
    tumbada = (e_(470, 1050, 360, 90, "#05040f", op=0.28) + f'<g transform="translate(150 960) rotate(80)">{cuerpo}</g>')
    bocadillo = (p_("M 250 300 C 250 250 290 236 330 236 H 700 C 760 236 790 262 790 320 V 420 C 790 476 760 500 700 500 "
                    "H 660 L 650 600 L 560 500 H 330 C 280 500 250 476 250 420 Z", "#ffffff", 10)
                 + t_(520, 362, "♪ SIGO VIVA ♪", 58, "#23263a") + t_(520, 450, "♫ la la la ♫", 46, "#d8343f"))
    canta = brota(bocadillo, 620, 580, 1.55, dur, 0.55)
    return Plano(uid, dur, capas(fondo + trigo, asfalto), detras=caseta + restos + tumbada + radio + canta,
                 atmosfera=notas(700, 640, dur, 1.7, "#ffe27a", 4) + atm.polvo(20, 30, "#fff6c0", 500, 1300, 0.9),
                 vineta=0.3, foco=(512, 800), t_foto=2.8)


def S021(dur):
    """Primerísimo: el ojo se abre otra vez, con el pastel delante."""
    uid = "S021"
    fondo = (grad(f"{uid}n", [(0, "#04040c"), (1, "#141030")]) + r_(-160, -200, W + 320, H + 400, f"url(#{uid}n)")
             + atm.brillo(uid, 512, 640, 620, 520, "#ffb01e", 0.3))
    cerrada = glados(uid, 512, 700, 1.9, parpado=1.0, vaiven=True, cables=False, modulos=(), ojo="#7a6418")
    abierta = glados(uid + "a", 512, 700, 1.9, parpado=0.3, mira=(0, 10), vaiven=True, cables=False, modulos=())
    ella = (f'<g>{anima("opacity", [0, 0.6, 0.75], [1, 1, 0], dur)}{cerrada}</g>' + aparece(abierta, 0.6, dur, 0.15))
    ella = f'<g transform="translate(0 -40)">{ella}</g>'
    tarta = mueve(pastel(620, 1250, 1.0, uid, dur=dur), [0, 0.7, 1.4], ["420 0", "420 0", "0 0"], dur, LLEGA)
    empuje = transforma("translate", [0, dur], ["0 0", "0 -22"], dur, "0.3 0.3 0.4 1")
    return Plano(uid, dur, capas(fondo), detras=ella + tarta, mover=empuje,
                 atmosfera=notas(150, 1000, dur, 0.3, "#ffe27a", 3) + notas(880, 560, dur, 0.9, "#8fd4ff", 3, 5),
                 rotulos=[rotulo("¿Y TÚ?", 320, 108, t=1.6)], vineta=0.72, foco=(512, 650), t_foto=2.9)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ================================================================ hojas de reparto

def _lamina(uid, cuerpo, color="#eef0f4"):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{color}"/>{cuerpo}</svg>')


def hoja_personaje(nombre):
    uid = "hoja" + nombre
    if nombre == "chell":
        cuerpo = (sombra_suelo(500, 1340, 220, 0.18)
                  + fijo(CHELL, SOSTIENE, 500, 1340, 1.45, uid, 14, "determinacion"))
    elif nombre == "glados":
        cuerpo = glados(uid, 512, 990, 1.55, vaiven=False, mira=(0, 8))
    elif nombre == "torreta":
        cuerpo = torreta(uid, 512, 1200, 2.5)
    else:
        cuerpo = cubo(470, 1100, 2.6)
    return _lamina(uid, cuerpo)


HOJAS = ("chell", "glados", "torreta", "cubo")


def main(argv):
    raros = [a for a in argv if a not in PLANOS and a not in HOJAS and a != "hoja"]
    if raros:
        sys.exit(f"No conozco: {' '.join(raros)}")
    with open(TANDA, encoding="utf-8") as fh:
        dur = {p["id"]: p["duracion_s"] + 0.6 for p in json.load(fh)["planos"]}
    os.makedirs(SALIDA, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for k in planos:
            plano = PLANOS[k](dur[k])
            svg = os.path.join(SALIDA, f"{k}.svg")
            with open(svg, "w", encoding="utf-8") as fh:
                fh.write(plano.svg())
            render.png(nav, svg, os.path.join(SALIDA, f"{k}.png"), plano.foto())
            print(k, "ok", flush=True)
        for k in hojas:
            tmp = os.path.join(SALIDA, f"_{k}.svg")
            with open(tmp, "w", encoding="utf-8") as fh:
                fh.write(hoja_personaje(k))
            render.png(nav, tmp, os.path.join(SALIDA, f"{k}.png"), 0)
            os.unlink(tmp)
            print(k, "ok", flush=True)
    pngs = [os.path.join(SALIDA, f"{k}.png") for k in PLANOS if os.path.exists(os.path.join(SALIDA, f"{k}.png"))]
    if pngs:
        render.hoja_de_contacto(pngs, os.path.join(SALIDA, "hoja.png"), columnas=5, ancho=400)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
