"""
«GTA III: la historia de Claude», plano a plano, con la librería v2.

    .venv/bin/python herramientas/ilustrador/v2/videos/claude.py             # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/claude.py S003 S007   # solo esos
    .venv/bin/python herramientas/ilustrador/v2/videos/claude.py claude      # una hoja

Salida: data/ilustraciones/gta_iii_la_historia_de_claude/

El montaje usa el PNG de cada plano como imagen fija: por eso el fotograma
representativo (`t_foto`) tiene que contar la acción por sí solo y no puede
adelantar nada que la voz aún no haya dicho (ver S019).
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
from v2.base import (N, G, T, TINTA, W, H, f, anima, transforma, ciclo, oscuro, escribir,  # noqa: E402
                     suave)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.cara import Expresion  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(ILUSTRADOR))
PROYECTO = "gta_iii_la_historia_de_claude"
SALIDA = os.path.join(RAIZ, "data", "ilustraciones", PROYECTO)
TANDA = os.path.join(RAIZ, "data", "tandas", "2026-12-28", PROYECTO, "planos.json")

# ================================================================ reparto

CLAUDE = Personaje("claude", piel="#e8b693", pelo=("corto", "#5b3a22"), ojos="#4a5a66",
                   superior="cuero", color="#24232b", interior="#8e9298", pantalon="#5c6a3a",
                   zapatos="#262019", mandibula="cuadrada", corpulencia=1.08, barba="sombra")
CATALINA = Personaje("catalina", piel="#c98d66", pelo=("melena", "#17121a"), ojos="#3a2418",
                     superior="cuero", color="#c22b33", interior="#1d1a22", pantalon="#262836",
                     zapatos="#16121a", mandibula="fina", corpulencia=0.86)
MIGUEL = Personaje("miguel", piel="#c48a62", pelo=("engominado", "#1c1412"), ojos="#3a2418",
                   superior="camisa", color="#2f8a8c", interior="#c48a62", pantalon="#cbbd98",
                   zapatos="#3b2a1c", mandibula="redonda", corpulencia=1.02,
                   accesorios=("cadena",))
MARIA = Personaje("maria", piel="#f3cdb4", pelo=("melena", "#f0c75a"), ojos="#3f7fb0",
                  superior="camiseta", color="#e2578f", pantalon="#f3cdb4", zapatos="#a62a5c",
                  mandibula="fina", corpulencia=0.84)

# secundarios sin nombre
PRESO = Personaje("preso", piel="#a9714d", pelo=("rapado", "#241a14"), superior="camiseta",
                  color="#ee7a22", pantalon="#ee7a22", zapatos="#2a2a30", mandibula="redonda",
                  corpulencia=1.12, barba="perilla")
COMANDO = Personaje("comando", piel="#3b3f4a", pelo=("rapado", "#17181f"), superior="sudadera",
                    color="#2b2f3a", interior="#555b68", pantalon="#22252e", zapatos="#111116",
                    corpulencia=1.1, accesorios=("gorro", "gafas_sol"))
POLICIA = Personaje("policia", piel="#e2b08c", pelo=("corto", "#3a2a1e"), superior="militar",
                    color="#2f4a7a", interior="#c9d4e8", pantalon="#24365c", zapatos="#12131a",
                    corpulencia=1.12, accesorios=("gorra_policia",))
CAPO = Personaje("capo", piel="#e4bb9a", pelo=("engominado", "#8e8a86"), superior="traje",
                 color="#3a3440", interior="#e8e4da", corbata="#7a1f2a", pantalon="#2b2732",
                 zapatos="#111116", mandibula="redonda", corpulencia=1.3, barba="perilla", accesorios=("fedora",))

REPARTO = {p.nombre: p for p in (CLAUDE, CATALINA, MIGUEL, MARIA)}
MUJERES = ("catalina", "maria")

# Claude nunca abre la boca: todas sus expresiones la llevan cerrada
SERIO = Expresion(ceja_int=11, ceja_ext=-3, ceja_arco=3, parpado=0.3, parpado_ang=0.14,
                  boca_ancho=25, comisura_a=3, comisura_b=3, ceno=0.3)
ALERTA = Expresion(ceja_int=17, ceja_ext=-9, ceja_arco=3, parpado=0.14, parpado_ang=0.25,
                   pupila=0.85, boca_ancho=27, comisura_a=6, comisura_b=6, ceno=1)
FRIA = Expresion(ceja_int=12, ceja_ext=-10, ceja_arco=5, parpado=0.42, parpado_ang=0.22,
                 boca_ancho=27, comisura_a=1, comisura_b=-9)
PARLA = Expresion(ceja_int=-12, ceja_ext=-10, ceja_arco=12, parpado=0.04, boca_ancho=28,
                  boca_arriba=-10, boca_abajo=28, dientes=0.7)
PAUSA = Expresion(ceja_int=-8, ceja_ext=-6, ceja_arco=12, parpado=0.08, boca_ancho=32,
                  comisura_a=-8, comisura_b=-8, boca_abajo=6)


# ================================================================ rasgos que la librería no trae
# (se envuelven en este proceso, sin tocar los ficheros compartidos)

_cabeza = cara.cabeza
_pelo_detras = cara.pelo_detras
_torso = rig._torso


def _cabeza_con_rasgos(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0,
                       psi_ref=None):
    g = _cabeza(p, psi, expr, mirada, uid, o, luz, parpadeo, baja, psi_ref)
    e = cara.expresion(expr)
    s, extra = math.sin(psi), []
    if p.nombre in MUJERES:
        cx, k, vis = cara._proy(0, psi, 86)
        w = e.boca_ancho * (0.55 + 0.45 * k)
        a, b = (cx - w, 58 + e.comisura_a), (cx + w, 58 + e.comisura_b)
        arr, aba = 58 + e.boca_arriba, 58 + e.boca_abajo
        labio = "#b3243c" if p.nombre == "catalina" else "#e0486c"
        extra.append(N("path", d=(
            f"M {f(a[0])} {f(a[1])} C {f(a[0] + w * .35)} {f(arr)} {f(b[0] - w * .35)} {f(arr)} {f(b[0])} {f(b[1])} "
            f"C {f(cx + w * .5)} {f(arr - 11)} {f(cx + w * .2)} {f(arr - 13)} {f(cx)} {f(arr - 7)} "
            f"C {f(cx - w * .2)} {f(arr - 13)} {f(cx - w * .5)} {f(arr - 11)} {f(a[0])} {f(a[1])} Z"),
            fill=labio, stroke=TINTA, stroke_width=o * 0.45, stroke_linejoin="round", opacity=vis))
        extra.append(N("path", d=(
            f"M {f(a[0])} {f(a[1])} C {f(a[0] + w * .25)} {f(aba + 3)} {f(b[0] - w * .25)} {f(aba + 3)} {f(b[0])} {f(b[1])} "
            f"C {f(b[0] - w * .2)} {f(aba + 18)} {f(a[0] + w * .2)} {f(aba + 18)} {f(a[0])} {f(a[1])} Z"),
            fill=labio, stroke=TINTA, stroke_width=o * 0.45, stroke_linejoin="round", opacity=vis))
        for lado in (-1, 1):
            ex, ek, ev = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            x = ex + lado * 23 * ek
            y = -18 + max(0, min(1, e.parpado)) * 20
            extra.append(N("path", d=(f"M {f(x - lado * 9 * ek)} {f(y - 7)} Q {f(x + lado * 8 * ek)} {f(y - 8)} "
                                      f"{f(x + lado * 20 * ek)} {f(y - 20)} Q {f(x + lado * 12 * ek)} {f(y)} "
                                      f"{f(x)} {f(y + 4)} Z"), fill=TINTA, opacity=ev))
    if "gorra_policia" in p.accesorios:
        extra_g = [N("path", d="M -112 -48 C -120 -156 120 -156 112 -48 Q 0 -70 -112 -48 Z", fill="#26406e",
                     stroke=TINTA, stroke_width=o * 1.2),
                   N("path", d=f"M {f(-76 + 70 * s)} -56 Q {f(130 * s)} -72 {f(76 + 70 * s)} -56 "
                               f"Q {f(110 * s)} -28 {f(-76 + 70 * s)} -56 Z", fill="#151a2c", stroke=TINTA,
                     stroke_width=o),
                   N("circle", cx=90 * s, cy=-102, r=17, fill="#f0c23b", stroke=TINTA, stroke_width=o * 0.6)]
        g.hijos.append(G(*extra_g))
    if "fedora" in p.accesorios:
        g.hijos.append(G(
            N("path", d="M -84 -74 C -92 -176 -30 -168 0 -148 C 30 -168 92 -176 84 -74 Z", fill="#2b2732",
              stroke=TINTA, stroke_width=o * 1.2),
            N("path", d="M -84 -96 Q 0 -78 84 -96 L 86 -74 Q 0 -58 -86 -74 Z", fill="#7a1f2a"),
            N("ellipse", cx=20 * s, cy=-70, rx=148, ry=22, fill="#2b2732", stroke=TINTA, stroke_width=o * 1.2)))
    if p.nombre == "miguel":
        cx, k, vis = cara._proy(0, psi, 90)
        x = cx + 8 * s
        extra.append(N("path", d=(
            f"M {f(x)} 37 C {f(x + 20 * k)} 32 {f(x + 34 * k)} 40 {f(x + 50 * k)} 62 "
            f"C {f(x + 32 * k)} 58 {f(x + 18 * k)} 56 {f(x)} 49 "
            f"C {f(x - 18 * k)} 56 {f(x - 32 * k)} 58 {f(x - 50 * k)} 62 "
            f"C {f(x - 34 * k)} 40 {f(x - 20 * k)} 32 {f(x)} 37 Z"),
            fill="#1c1412", stroke=TINTA, stroke_width=o * 0.5, stroke_linejoin="round", opacity=vis))
    g.hijos.append(T("translate", f"0 {f(baja * 0.9)}", *extra))
    pendientes = []
    if p.nombre in MUJERES:
        for lado in (-1, 1):
            a = lado * math.pi / 2 + psi
            pendientes.append(N("circle", cx=101 * math.sin(a) * 0.95, cy=44, r=15, fill="none",
                                stroke="#f0c23b", stroke_width=7,
                                opacity=1 if math.cos(a) > -0.1 else 0))
    g.hijos.append(G(*pendientes))
    return g


def _pelo_largo(p, psi):
    if p.nombre not in MUJERES:
        return _pelo_detras(p, psi)
    s = math.sin(psi)
    pts = [(-108 - 8 * s, -40), (-64, -114), (20 - 10 * s, -130), (92, -94), (116 - 8 * s, -20),
           (130 - 30 * s, 90), (142 - 60 * s, 205), (78 - 60 * s, 236), (40 - 40 * s, 150),
           (-40 - 30 * s, 150), (-80 - 50 * s, 236), (-146 - 40 * s, 205), (-128 - 24 * s, 88)]
    color = p.pelo[1]
    return N("path", d=suave(pts), fill=oscuro(color, 0.12), stroke=TINTA, stroke_width=7)


def _torso_con_falda(esq, uid, o, luz):
    g = _torso(esq, uid, o, luz)
    if esq.p.nombre != "maria":
        return g
    px, py = esq.xy(esq.pelvis)
    ra, rb = esq.xy(esq.piernas3["a"][1]), esq.xy(esq.piernas3["b"][1])
    izq, der = min(ra[0], rb[0]) - 52, max(ra[0], rb[0]) + 52
    bajo = (ra[1] + rb[1]) / 2 - 8
    falda = (f"M {f(px - 56)} {f(py - 14)} C {f(px - 70)} {f(py + 40)} {f(izq + 8)} {f(bajo - 50)} {f(izq)} {f(bajo)} "
             f"C {f(izq + 50)} {f(bajo + 24)} {f(der - 50)} {f(bajo + 24)} {f(der)} {f(bajo)} "
             f"C {f(der - 8)} {f(bajo - 50)} {f(px + 70)} {f(py + 40)} {f(px + 56)} {f(py - 14)} Z")
    pliegues = (f"M {f(px - 18)} {f(py + 30)} L {f(px - 34)} {f(bajo)} "
                f"M {f(px + 22)} {f(py + 30)} L {f(px + 40)} {f(bajo - 2)}")
    return G(g,
             N("path", d=falda, fill=esq.p.color, stroke=TINTA, stroke_width=o, stroke_linejoin="round"),
             N("path", d=pliegues, fill="none", stroke=oscuro(esq.p.color, 0.3), stroke_width=o,
               stroke_linecap="round"),
             N("path", d=f"M {f(px - 56)} {f(py - 10)} Q {f(px)} {f(py + 4)} {f(px + 56)} {f(py - 10)}",
               fill="none", stroke="#f0c23b", stroke_width=10, stroke_linecap="round"))


cara.cabeza = _cabeza_con_rasgos
cara.pelo_detras = _pelo_largo
rig._torso = _torso_con_falda


# ================================================================ utilidades

def p_(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    b = (f' stroke="{color}" stroke-width="{borde}" stroke-linejoin="round" stroke-linecap="round"'
         if borde else "")
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<path d="{d}" fill="{fill}"{b}{o}>{extra}</path>'


def r_(x, y, w, h, fill, borde=0, rx=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}"{b}{o}>{extra}</rect>'


def c_(x, y, r, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{b}{o}>{extra}</circle>'


def texto(x, y, t, tam, color, borde=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="\'Arial Black\', Arial" '
            f'font-weight="900" font-size="{tam}" fill="{color}"{b}>{t}</text>')


def grad(id_, paradas):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in paradas)
    return f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>'


def aparece(contenido, t, dur, fundido=0.06, hasta=None):
    """Visible desde `t` (y apagado otra vez en `hasta`)."""
    tiempos, vals = [0, t, t + fundido], [0, 0, 1]
    if hasta:
        tiempos += [hasta, hasta + 0.2]
        vals += [1, 0]
    return f'<g>{anima("opacity", tiempos, vals, dur)}{contenido}</g>'


def mueve(contenido, tiempos, valores, dur, curvas="0.65 0 0.35 1"):
    return f'<g>{transforma("translate", tiempos, valores, dur, curvas)}{contenido}</g>'


def estrella(x, y, r1, r2, n, color, borde=0, giro=0.0):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n + giro
        r = r1 if i % 2 == 0 else r2
        pts.append(f"{f(x + r * math.cos(a))} {f(y + r * math.sin(a))}")
    return p_("M " + " L ".join(pts) + " Z", color, borde)


def fogonazo(uid, x, y, t, dur, r=90, resto=False):
    """Destello de un disparo. Con `resto` queda un brillo (para la foto fija)."""
    nucleo = estrella(x, y, r, r * 0.42, 9, "#ffd23e", 7) + estrella(x, y, r * 0.55, r * 0.26, 7, "#fffbe8")
    fin = [1, 0.85] if resto else [0, 0]
    return (f'<g opacity="0">{anima("opacity", [0, t, t + 0.04, t + 0.3, t + 0.5], [0, 0, 1, *fin], dur)}'
            f'<g transform="translate({f(x)} {f(y)})"><g>'
            f'{transforma("scale", [0, t, t + 0.14], [0.3, 0.3, 1.15], dur, "0.16 1 0.3 1")}'
            f'<g transform="translate({f(-x)} {f(-y)})">{atm.brillo(uid, x, y, r * 2.6, r * 2.6, "#ffcf5a", 0.8)}'
            f'{nucleo}</g></g></g></g>')


def destello(t, dur, color="#fff3d0", pico=0.75):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0">'
            f'{anima("opacity", [0, t, t + 0.04, t + 0.26], [0, 0, pico, 0], dur)}</rect>')


def explosion(uid, x, y, t, dur, r=170):
    """Bola de fuego que se abre en `t` y deja humo negro."""
    bola = (estrella(x, y, r, r * 0.62, 11, "#e8542a", 9)
            + estrella(x, y + 8, r * 0.7, r * 0.45, 9, "#ffa52e", 0, 0.3)
            + estrella(x, y + 14, r * 0.4, r * 0.26, 7, "#ffe98a", 0, 0.1))
    nubes = "".join(c_(x + dx * r, y + dy * r, rr * r, "#2b2832", 6) for dx, dy, rr in
                    ((-0.55, -0.55, 0.36), (0.1, -0.85, 0.44), (0.66, -0.48, 0.32)))
    cascotes = "".join(
        f'<g>{transforma("translate", [0, t, t + 0.7], ["0 0", "0 0", f"{dx} {dy}"], dur, "0.16 1 0.3 1")}'
        f'{r_(x - 14, y - 10, 30, 18, "#1c1a22", 4, 3)}</g>'
        for dx, dy in ((-r * 1.3, -r), (r * 1.25, -r * 0.8), (-r * 0.9, r * 0.2), (r, -r * 1.35), (r * 0.2, -r * 1.6)))
    cuerpo = (atm.brillo(uid, x, y, r * 2.4, r * 2.2, "#ff8a2a", 0.75) + nubes + bola)
    return aparece(
        f'<g transform="translate({f(x)} {f(y)})"><g>'
        f'{transforma("scale", [0, t, t + 0.35], [0.15, 0.15, 1], dur, "0.16 1 0.3 1")}'
        f'<g transform="translate({f(-x)} {f(-y)})"><g>{ciclo("translate", ["0 0", "0 -9", "0 0"], 0.7)}'
        f'{cuerpo}</g></g></g></g>{cascotes}'
        + atm.humo(uid, x, y - r * 0.4, "#3a3642", 6, r * 3, 2.2, r / 110), t, dur)


def boca_arma(actor, enc, lado="b", largo_arma=112):
    """Punta de la pistola en píxeles del lienzo."""
    esq = actor.esqueleto()
    codo, mun = esq.xy(esq.brazos3[lado][1]), esq.xy(esq.brazos3[lado][2])
    ux, uy = mun[0] - codo[0], mun[1] - codo[1]
    largo = math.hypot(ux, uy) or 1
    return enc.punto((mun[0] + ux / largo * largo_arma, mun[1] + uy / largo * largo_arma - 24))


def sombra_suelo(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y + 8)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#05040f" opacity="{op}"/>'


def capas(fondo="", medio="", frente=""):
    return escenarios.Capas(fondo, medio, frente)


def lluvia(semilla=3, fuerte=1.0):
    return (atm.lluvia(semilla, int(100 * fuerte), 34, 2, 0.34, 1500)
            + atm.lluvia(semilla + 5, int(34 * fuerte), 90, 4.5, 0.36, 2500))


# ================================================================ Liberty City y decorados

def ciudad(uid, hz=820, semilla=3):
    """Calle de Liberty City: gris, mojada, con ladrillo y farolas."""
    rnd = random.Random(semilla)
    fondo = (grad(f"{uid}cielo", [(0, "#39414f"), (1, "#96a0ab")])
             + r_(-140, -200, W + 280, hz + 320, f"url(#{uid}cielo)")
             + escenarios.edificios(hz - 20, semilla, 260, 600, "#69727f", "#e9dcae", 0.14, parpadean=3)
             + atm.niebla(uid, semilla, hz - 80, "#aab3bd", 0.55, 4))
    medio = [escenarios.edificios(hz + 30, semilla + 4, 90, 300, "#454b59", "#ffdc8a", 0.22,
                                  ancho=(120, 220), borde=5),
             r_(-140, hz + 30, W + 280, 74, "#747b85", 5),
             r_(-140, hz + 104, W + 280, H, "#353a46", 5)]
    for _ in range(26):
        x, y = rnd.uniform(0, W), rnd.uniform(hz + 130, H - 60)
        medio.append(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rnd.uniform(24, 90))}" ry="{f(rnd.uniform(4, 9))}" '
                     f'fill="{rnd.choice(["#aab4c2", "#8d99a8", "#c9b77e"])}" opacity="{rnd.uniform(.2, .45):.2f}">'
                     f'<animate attributeName="opacity" dur="{rnd.uniform(.9, 2):.2f}s" repeatCount="indefinite" '
                     f'values="0.45;0.15;0.45"/></ellipse>')
    for x in (116, 912):
        lx = x + (46 if x < 512 else -46)
        medio.append(p_(f"M {x} {hz + 80} v -500 q 0 -30 {46 if x < 512 else -46} -30", borde=15)
                     + atm.brillo(uid, lx, hz - 445, 100, 84, "#ffe6a8", 0.7)
                     + c_(lx, hz - 448, 15, "#fff2c8", 5))
    return capas(fondo, "".join(medio))


def puerta_banco(x, y, w=520):
    """Fachada de banco: columnas, frontón y puerta."""
    h = 470
    s = [r_(x - w / 2, y - h, w, h, "#b9b4a6", 8),
         p_(f"M {x - w / 2 - 34} {y - h} L {x} {y - h - 130} L {x + w / 2 + 34} {y - h} Z", "#cbc6b8", 8),
         r_(x - w / 2 - 20, y - h, w + 40, 92, "#8f8a7e", 8),
         texto(x, y - h + 70, "BANCO", 64, "#f5e6b0", 9),
         r_(x - 76, y - 270, 152, 270, "#2a2d3a", 8),
         p_(f"M {x} {y - 270} V {y}", borde=6),
         c_(x, y - h - 52, 30, "#f0c23b", 6), texto(x, y - h - 40, "$", 36, TINTA)]
    for dx in (-w / 2 + 40, -w / 2 + 128, w / 2 - 128, w / 2 - 40):
        s.append(r_(x + dx - 26, y - h + 92, 52, h - 92, "#d8d3c6", 6)
                 + p_(f"M {x + dx - 8} {y - h + 110} V {y - 20} M {x + dx + 10} {y - h + 110} V {y - 20}",
                      borde=4, color="#a8a296"))
    for i in range(3):
        s.append(r_(x - w / 2 - 30 - i * 20, y + i * 26, w + 60 + i * 40, 28, "#9b968a", 5))
    return "".join(s)


def saco(x, y, s=1.0, giro=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">'
            + p_("M -22 -62 C -96 -30 -110 70 -62 92 C -20 108 40 106 72 90 C 114 62 88 -34 24 -62 "
                 "L 46 -100 C 20 -88 -14 -90 -44 -104 Z", "#b79a62", 9)
            + p_("M -30 -62 Q 0 -50 32 -63", borde=13, color="#5a3d22")
            + texto(0, 52, "$", 84, "#3f5a32", 4) + "</g>")


def puente(uid, hz=720):
    """El puente de Liberty City de noche, bajo la lluvia."""
    fondo = (grad(f"{uid}cielo", [(0, "#141a2c"), (1, "#545e74")])
             + r_(-140, -200, W + 280, H + 300, f"url(#{uid}cielo)")
             + escenarios.edificios(hz - 20, 17, 80, 300, "#2a3148", "#ffd77a", 0.2, ancho=(40, 80))
             + r_(-140, hz - 22, W + 280, 200, "#222a40"))
    medio = []
    for x in (150, 874):
        medio.append(r_(x - 40, hz - 530, 80, 640, "#59606f", 8)
                     + r_(x - 56, hz - 470, 112, 46, "#59606f", 8)
                     + r_(x - 56, hz - 250, 112, 46, "#59606f", 8)
                     + c_(x, hz - 548, 12, "#ff5a4a",
                          extra='<animate attributeName="opacity" dur="1.1s" repeatCount="indefinite" values="1;0.2;1"/>'))
    cable = f"M -140 {hz - 180} Q 20 {hz - 330} 150 {hz - 520} Q 512 {hz + 20} 874 {hz - 520} Q 1000 {hz - 330} 1164 {hz - 180}"
    medio.append(p_(cable, borde=15) + p_(cable, borde=7, color="#8a93a6"))
    for x in range(200, 850, 54):
        t = (x - 150) / 724
        y = (1 - t) ** 2 * (hz - 520) + 2 * t * (1 - t) * (hz + 20) + t * t * (hz - 520)
        medio.append(p_(f"M {x} {y:.0f} V {hz + 100}", borde=4, color="#6c7488"))
    medio.append(r_(-140, hz + 100, W + 280, 50, "#6a7080", 7)
                 + r_(-140, hz + 150, W + 280, H, "#2b2f3d", 7))
    for x in range(-100, 1150, 190):
        medio.append(r_(x, hz + 340, 100, 14, "#d9d2a8", op=0.7))
    return capas(fondo, "".join(medio))


def furgon(uid, x, y, s=1.0, rueda=True):
    """Furgón policial mirando a la derecha; (x, y) es el suelo bajo su centro."""
    def llanta(cx):
        radios = f'M {cx - 30} -52 H {cx + 30} M {cx} -82 V -22'
        giro = (f'<animateTransform attributeName="transform" type="rotate" dur="0.6s" repeatCount="indefinite" '
                f'values="0 {cx} -52;360 {cx} -52"/>') if rueda else ""
        return (c_(cx, -52, 58, "#15141c", 8) + c_(cx, -52, 28, "#8a919f", 5)
                + f'<g>{giro}{p_(radios, borde=7)}</g>')

    luces = "".join(
        r_(dx, -368, 54, 30, col, 6, 8)
        + f'<ellipse cx="{dx + 27}" cy="-356" rx="120" ry="80" fill="{col}" opacity="0.3">'
          f'<animate attributeName="opacity" dur="0.5s" repeatCount="indefinite" calcMode="discrete" '
          f'values="{vals}"/></ellipse>'
        for dx, col, vals in ((-70, "#e8404a", "0.45;0"), (6, "#3f7fe8", "0;0.45")))
    return (f'<g transform="translate({f(x)} {f(y)}) scale({s})">{sombra_suelo(0, 0, 330, 0.45)}'
            + p_("M -310 -60 V -320 Q -310 -340 -288 -340 H 130 Q 160 -340 180 -312 L 236 -222 "
                 "L 300 -200 Q 322 -190 322 -164 V -60 Z", "#e6e8ee", 9)
            + p_("M -310 -170 H 322 V -60 H -310 Z", "#24396e", 8)
            + p_("M 122 -310 L 160 -308 L 214 -222 H 122 Z", "#7f9ab8", 7)
            + r_(-250, -296, 110, 72, "#2a2f40", 7, 8)
            + p_("M -218 -296 V -224 M -186 -296 V -224", borde=7, color="#9aa0ac")
            + texto(-10, -98, "POLICÍA", 66, "#ffffff", 6)
            + p_("M -110 -320 V -180", borde=6)
            + r_(296, -150, 24, 34, "#ffe98a", 5, 6)
            + luces + llanta(-190) + llanta(200) + "</g>")


def coche_negro(x, y, s=1.0, color="#23222c"):
    return (f'<g transform="translate({f(x)} {f(y)}) scale({s})">{sombra_suelo(0, 0, 290, 0.45)}'
            + p_("M -290 -50 V -130 L -200 -146 L -120 -230 H 100 L 190 -146 L 292 -128 V -50 Z", color, 9)
            + p_("M -104 -214 H -14 V -148 H -168 Z M 10 -214 H 92 L 160 -148 H 10 Z", "#8aa0b8", 6)
            + r_(264, -114, 30, 22, "#ffe98a", 4, 4) + r_(-294, -114, 24, 24, "#e8404a", 4, 4)
            + "".join(c_(cx, -46, 52, "#111016", 8) + c_(cx, -46, 22, "#8a919f", 4) for cx in (-170, 180))
            + "</g>")


def helicoptero(uid, pasajera=""):
    """Centrado en (0,0), mirando a la derecha. `pasajera` va en la puerta abierta."""
    rotor = (f'<g transform="translate(0 -188)"><g>'
             '<animateTransform attributeName="transform" type="scale" dur="0.16s" repeatCount="indefinite" '
             'values="1 1;0.18 1;1 1"/>'
             + r_(-390, -11, 780, 22, "#2a2d38", 6, 11) + "</g></g>")
    cola = ('<g transform="translate(-430 -40)"><g>'
            '<animateTransform attributeName="transform" type="rotate" dur="0.24s" repeatCount="indefinite" values="0;360"/>'
            + r_(-70, -8, 140, 16, "#2a2d38", 5, 8) + r_(-8, -70, 16, 140, "#2a2d38", 5, 8) + "</g></g>")
    puerta = "M -110 -108 H 92 V 96 H -110 Z"
    return (p_("M -150 -40 L -430 -62 L -440 -22 L -160 60 Z", "#4a5060", 9)
            + p_("M -450 -130 L -396 -58 L -440 -46 Z", "#4a5060", 8)
            + p_("M 0 -130 V -186", borde=20)
            + p_("M -180 -70 C -150 -150 110 -160 200 -90 C 280 -30 270 80 170 108 H -110 C -170 90 -200 0 -180 -70 Z",
                 "#596172", 10)
            + p_("M 118 -118 C 200 -104 250 -40 250 6 H 118 Z", "#a9c6da", 8)
            + f'<clipPath id="{uid}puerta"><path d="{puerta}"/></clipPath>'
            + p_(puerta, "#1a1b24", 9) + f'<g clip-path="url(#{uid}puerta)">{pasajera}</g>'
            + p_(puerta, "none", 9)
            + p_("M -90 108 L -120 164 M 110 108 L 140 164 M -200 170 H 190 Q 224 168 236 144", borde=18)
            + rotor + cola)


def presa(uid, hz=700, noche=False):
    """La presa al anochecer: ciudad al fondo, muro curvo y coronación."""
    fondo = (grad(f"{uid}cielo", [(0, "#232844"), (0.55, "#6b5a78"), (0.9, "#d98a68"), (1, "#e8b27c")])
             + r_(-140, -200, W + 280, hz + 220, f"url(#{uid}cielo)")
             + escenarios.edificios(hz - 6, 29, 60, 210, "#3d3a55", "#ffd77a", 0.24, ancho=(34, 70))
             + r_(-140, hz - 8, W + 280, 90, "#55607c", 5))
    muro = [p_(f"M -140 {hz + 60} Q 512 {hz - 20} 1164 {hz + 60} V {hz + 420} H -140 Z", "#8e8c88", 8)]
    for x in range(-80, 1150, 122):
        y = hz + 60 - 80 * max(0, 1 - ((x - 512) / 652) ** 2) * 0.5
        muro.append(p_(f"M {x} {y:.0f} L {f(x + (x - 512) * 0.13)} {hz + 420}", borde=20, color="#6d6b6c"))
    for x in (250, 512, 774):
        muro.append(p_(f"M {x - 34} {hz + 90} h 68 L {x + 56} {hz + 420} h -112 Z", "#cfdcea", 0, op=0.75)
                    + "".join(p_(f"M {x + dx} {hz + 96} V {hz + 420}", borde=5, color="#ffffff", op=0.8,
                                 extra=f'<animate attributeName="stroke-dashoffset" dur="0.7s" '
                                       f'repeatCount="indefinite" values="90;0"/>').replace(
                        'opacity="0.8"', 'opacity="0.8" stroke-dasharray="56 34"')
                              for dx in (-18, 0, 18)))
    muro.append(r_(-140, hz + 420, W + 280, H, "#77756f", 8))
    baranda = [r_(-140, hz + 500, W + 280, 16, "#4a4e5a", 5)]
    baranda += [r_(x, hz + 420, 16, 84, "#4a4e5a", 4) for x in range(-100, 1120, 116)]
    baranda.append(r_(-140, hz + 418, W + 280, 20, "#5a5f6c", 5))
    return capas(fondo, "".join(muro), ""), "".join(baranda)


# ================================================================ planos

def S001(dur):
    """Gancho: Catalina baja el arma hacia nosotros y dispara."""
    u = "S001"
    esc = escenarios.desenfocar(ciudad(u, 900, 9), u, 4)
    apunta = POSES["apuntar"].con(brazo_a=((14, 0), (8, 14)), mano_a="puno", brazo_b=((24, 62), (16, 62)), cabeza_baja=12, cabeza_giro=-18, torso=8)
    a = Actor(CATALINA, apunta.con(brazo_b=((18, 20), (12, 26)), cabeza_baja=2, torso=1), Vista(giro=36, picado=-14),
              FRIA, (-0.2, 0.5), borde="#ff6a5a", luz=1, parpadeos=(2.0,),
              claves=[(0.12, {}), (0.62, {"pose": apunta}), (1.0, {}),
                      (1.2, {"pose": apunta.con(cabeza_ladeo=6)})])
    enc = encuadrar("contrapicado", a.esqueleto(), x=346, ajuste=0.84, dy=40)
    bx, by = boca_arma(a, enc, largo_arma=175)
    return Plano(u, dur, esc, actores=[(a, enc), (fogonazo(u, bx, by, 0.72, dur, 84, True), None)],
                 atmosfera=lluvia(2) + destello(0.72, dur, "#fff0d0", 0.85),
                 vineta=0.75, foco=(520, 620), t_foto=1.0)


def S002(dur):
    """Primerísimo plano: Claude tirado en el asfalto mojado, abre los ojos."""
    u = "S002"
    fondo = r_(-140, -200, W + 280, H + 400, "#3c4250")
    rnd = random.Random(12)
    for _ in range(130):
        fondo += (f'<ellipse cx="{rnd.randint(-40, 1060)}" cy="{rnd.randint(0, 1536)}" rx="{rnd.randint(6, 26)}" '
                  f'ry="{rnd.randint(4, 12)}" fill="{rnd.choice(["#2e3340", "#4b5262", "#565e6e"])}"/>')
    charco = (p_("M -60 820 C 200 640 420 1000 700 940 C 940 890 1120 1040 1060 1220 C 860 1400 260 1380 -40 1220 Z",
                 "#59667c", op=0.75)
              + atm.brillo(u, 820, 330, 420, 340, "#ff5a5a", 0.35, parpadeo=1.4))
    cerrado = Expresion(ceja_int=-4, ceja_ext=4, parpado=1.0, boca_ancho=25, comisura_a=4, comisura_b=4)
    a = Actor(CLAUDE, Pose(), Vista(giro=8), cerrado, (0, 0), parpadeos=(), respira=True, luz=1,
              borde="#c3d3ee", claves=[(0.7, {}), (1.25, {"expresion": SERIO, "mirada": (0.0, -0.1)}),
                                       (1.6, {}), (1.9, {"expresion": ALERTA})])
    enc = encuadrar("primer", a.esqueleto(), x=512, ajuste=1.02, dy=60)
    cx, cy = enc.punto(a.esqueleto().marca("cabeza"))
    giro = transforma("rotate", [0, dur], [f"-66 {f(cx)} {f(cy)}", f"-60 {f(cx)} {f(cy)}"], dur)
    ondas = atm.salpicaduras(7, 300, 1300, 30)
    return Plano(u, dur, capas(fondo, charco), actores=[(a, enc, giro)],
                 atmosfera=ondas + lluvia(4, 0.7), vineta=0.8, foco=(512, 660), t_foto=1.95)


def S003(dur):
    """Plano general: Liberty City 2001 y Claude camino del banco."""
    u = "S003"
    esc = ciudad(u, 800, 3)
    anda = POSES["caminar"].con(brazo_b=((14, 26), (10, 34)), mano_b="pistola", cabeza_baja=4)
    a = Actor(CLAUDE, anda, Vista(giro=26), SERIO, (0.2, 0), borde="#cfe0ff", luz=1,
              claves=[(2.2, {}), (2.7, {"pose": anda.con(cabeza_giro=-14), "mirada": (-0.1, 0)})])
    x, y, s = 312, 1330, 1.04
    enc = Encuadre(x, y, s)
    entra = transforma("translate", [0, 1.4, 2.8], ["-260 0", "-260 0", "0 0"], dur, "0.3 0.1 0.3 1")
    banco = puerta_banco(636, 990, 470)
    return Plano(u, dur, esc, detras=banco,
                 actores=[(sombra_suelo(x, y, 130, 0.45), None, entra), (a, enc, entra)],
                 atmosfera=lluvia(6),
                 rotulos=[rotulo("LIBERTY CITY\n2001", 345, 84, t=0.25)],
                 vineta=0.6, foco=(600, 760), t_foto=3.3)


def S004(dur):
    """Medio a dos: Catalina y Miguel, presentados con su nombre."""
    u = "S004"
    fondo = (r_(-140, -200, W + 280, H + 300, "#4a4550")
             + escenarios.ladrillos(u, -140, -100, W + 280, 1400, "#6d4a48", "#3a2a30", 1.3))
    medio = (r_(330, 200, 360, 940, "#3a4050", 9) + p_("M 510 200 V 1140", borde=7)
             + r_(470, 620, 26, 90, "#c9ccd6", 5, 8)
             + r_(355, 232, 310, 86, "#20232e", 6, 8) + texto(510, 292, "BANCO", 50, "#f5e6b0")
             + atm.brillo(u, 510, 170, 330, 180, "#ffe0a0", 0.55, parpadeo=2.3))
    cata = Actor(CATALINA, POSES["brazos_cruzados"].con(cabeza_baja=4), Vista(giro=20), FRIA, (0.1, 0),
                 borde="#ffd9a0", luz=1, parpadeos=(1.2,),
                 claves=[(0.3, {}), (0.7, {"pose": POSES["brazos_cruzados"].con(cabeza_baja=8, cabeza_ladeo=-6)}),
                         (1.6, {"mirada": (0.9, 0)})])
    ofrece = Pose(brazo_a=((14, 30), (6, 60)), brazo_b=((12, 22), (-4, 66)), mano_a="sujeta", mano_b="sujeta")
    mig = Actor(MIGUEL, ofrece, Vista(giro=-22), "desprecio", (-0.1, 0), borde="#ffd9a0", luz=-1,
                fase=0.8, claves=[(1.2, {}), (1.65, {"pose": ofrece.con(cabeza_ladeo=8),
                                                     "expresion": "feliz", "mirada": (-0.8, 0)})])
    e1, e2 = Encuadre(306, 1600, 1.3), Encuadre(718, 1590, 1.3)
    sube = transforma("translate", [0, 0.5], ["0 70", "0 0"], dur, "0.16 1 0.3 1")
    sube2 = transforma("translate", [0, 0.9, 1.45], ["300 0", "300 0", "0 0"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, capas(fondo, medio),
                 actores=[(cata, e1, sube), (mig, e2, sube2),
                          (mueve(saco(718, 1150, 1.0, 8), [0, 0.9, 1.45], ["300 0", "300 0", "0 0"], dur,
                                 "0.16 1 0.3 1"), None)],
                 atmosfera=lluvia(8, 0.6),
                 rotulos=[rotulo("CATALINA", 318, 60, caja="#d8343f", t=0.45, x=298),
                          rotulo("MIGUEL", 318, 60, t=1.5, x=728)],
                 vineta=0.66, foco=(512, 700), t_foto=2.1)


def S005(dur):
    """Sobre el hombro de Claude: Catalina dispara y huye con Miguel y el dinero."""
    u = "S005"
    esc = escenarios.callejon(u, 760, paleta=dict(cielo1="#2c3342", cielo2="#7d8794", pared="#5c4648",
                                                  suelo1="#454c5c", suelo2="#1b1e28"))
    apunta = POSES["apuntar"].espejo().con(brazo_a=((20, 74), (14, 80)), mano_b="puno",
                                           brazo_b=((14, 4), (8, 14)), cabeza_baja=6)
    corre = POSES["correr"].con(mano_b="pistola", cabeza_giro=-10)
    cata = Actor(CATALINA, apunta.con(brazo_a=((14, 16), (10, 30))), Vista(giro=-52), FRIA, (-0.5, 0),
                 borde="#ffd0a0", luz=-1, parpadeos=(),
                 claves=[(1.0, {}), (1.55, {"pose": apunta}), (2.2, {}), (2.55, {"pose": corre.con(
                     mano_a=apunta.mano_a)})])
    mig_base = Pose(brazo_a=((20, 10), (10, 30)), brazo_b=((22, 14), (8, 40)), mano_a="puno", mano_b="puno")
    mig = Actor(MIGUEL, mig_base, Vista(giro=-16), "desprecio", (-0.4, 0), borde="#ffd0a0", luz=-1,
                fase=1.1, claves=[(2.4, {}), (2.9, {"pose": POSES["correr"].con(mano_a="puno", mano_b="puno"),
                                                    "expresion": "feliz"})])
    e_c, e_m = Encuadre(596, 1200, 0.92), Encuadre(822, 1100, 0.78)
    huye = transforma("translate", [0, 2.45, 3.9], ["0 0", "0 0", "150 -16"], dur, "0.55 0 0.85 0.6")
    claude = Actor(CLAUDE, POSES["de_pie"].con(cabeza_giro=8), Vista(giro=166), SERIO, (0, 0),
                   penumbra=0.55, borde="#aebfe0", luz=1, respira=True)
    e_s = encuadrar("sobre_hombro", claude.esqueleto(), x=140, ajuste=1.0, dy=300)
    cae = transforma("translate", [0, 1.75, 2.05, 2.6, 3.9], ["0 0", "0 0", "-26 34", "-44 190", "-52 230"],
                     dur, "0.55 0 0.6 1")
    bx, by = boca_arma(cata, e_c, "a", 150)
    saco_c = mueve(saco(880, 1000, 0.95, 14), [0, 2.45, 3.9], ["0 0", "0 0", "150 -16"], dur,
                   "0.55 0 0.85 0.6")
    billetes = "".join(
        aparece(mueve(detalle.billete(x, y, g, 92, 46), [2.4, 3.8], ["0 -140", f"{dx} 110"], dur,
                      "0.45 0 0.55 1"), 2.4 + i * 0.1, dur)
        for i, (x, y, g, dx) in enumerate(((760, 1080, -20, -40), (880, 1130, 25, 20), (650, 1150, 8, -20),
                                           (820, 1200, -35, 30))))
    return Plano(u, dur, esc,
                 actores=[(mig, e_m, huye), (saco_c, None), (cata, e_c, huye), (billetes, None),
                          (fogonazo(u, bx, by, 1.72, dur, 66, True), None), (claude, e_s, cae)],
                 atmosfera=lluvia(11) + destello(1.72, dur),
                 vineta=0.66, foco=(560, 700), t_foto=1.98)


def S006(dur):
    """Medio: Claude, vivo, esposado; un policía le echa la mano encima."""
    u = "S006"
    esc = escenarios.desenfocar(ciudad(u, 860, 21), u, 3)
    luces = "".join(
        f'<ellipse cx="{x}" cy="640" rx="520" ry="620" fill="url(#{u}g{i})" opacity="0">'
        f'<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="{v}"/></ellipse>'
        f'<defs><radialGradient id="{u}g{i}"><stop offset="0" stop-color="{c}" stop-opacity="0.75"/>'
        f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'
        for i, (x, c, v) in enumerate(((60, "#ff3448", "0.9;0.1;0.9"), (964, "#2f7bff", "0.1;0.9;0.1"))))
    atado = Pose(brazo_a=((12, 26), (-36, 68)), brazo_b=((12, 26), (-36, 68)), mano_a="puno",
                 mano_b="puno", cabeza_baja=12, torso=3)
    a = Actor(CLAUDE, atado, Vista(giro=10), SERIO, (0, 0.2), borde="#8fb4ff", luz=1, parpadeos=(0.8,),
              claves=[(1.2, {}), (1.6, {"pose": atado.con(cabeza_baja=18, ladeo=-3)}),
                      (2.1, {"pose": atado.con(cabeza_baja=6), "mirada": (0.8, -0.1), "expresion": ALERTA})])
    enc = Encuadre(430, 1640, 1.42)
    esq = a.esqueleto()
    ma, mb = enc.punto(esq.marca("mano_a")), enc.punto(esq.marca("mano_b"))
    cadena = f"M {f(ma[0])} {f(ma[1] - 14)} Q {f((ma[0] + mb[0]) / 2)} {f(ma[1] + 34)} {f(mb[0])} {f(mb[1] - 14)}"
    esposas = p_(cadena, borde=22) + p_(cadena, borde=10, color="#cfd6e4")
    for x, y in (ma, mb):
        aro = f"M {f(x - 40)} {f(y - 34)} Q {f(x)} {f(y - 16)} {f(x + 40)} {f(y - 34)}"
        esposas += p_(aro, borde=44) + p_(aro, borde=30, color="#cfd6e4") + p_(aro, borde=7, color="#ffffff")
    agarra = Pose(brazo_a=((68, 36), (86, 26)), mano_a="abierta", cabeza_baja=6)
    poli = Actor(POLICIA, agarra.con(brazo_a=((12, 8), (8, 20))), Vista(giro=-24), "determinacion", (-0.6, 0),
                 borde="#ff7a86", luz=-1, fase=0.7, claves=[(1.1, {}), (1.55, {"pose": agarra})])
    e_p = Encuadre(806, 1575, 1.4)
    entra = transforma("translate", [0, 0.45, 1.5], ["200 0", "200 0", "0 0"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, esc, detras=luces,
                 actores=[(a, enc), (poli, e_p, entra), (esposas, None)],
                 atmosfera=lluvia(13, 0.8), vineta=0.66, foco=(480, 640), t_foto=2.3)


def S007(dur):
    """Gran plano general: el comando corta el puente y revienta el furgón."""
    u = "S007"
    esc = puente(u, 690)
    frena = furgon(u, 390, 1070, 0.88)
    llega = mueve(frena, [0, 1.6, 1.95, 2.2], ["-430 0", "0 0", "0 -40", "0 -14"], dur, "0.2 0.6 0.4 1")
    bloqueo = mueve(coche_negro(862, 1090, 0.78), [0, 0.3, 1.3], ["420 0", "420 0", "0 0"], dur, "0.16 1 0.3 1")
    tiradores = []
    for i, (x, y, s, giro) in enumerate(((700, 1250, 0.5, -42), (862, 1215, 0.47, -50), (150, 1330, 0.46, 46))):
        pose = POSES["apuntar"] if giro > 0 else POSES["apuntar"].espejo()
        ac = Actor(COMANDO, pose, Vista(giro=giro), "neutral", penumbra=0.35, borde="#ff9a4a",
                   luz=1 if giro < 0 else -1, fase=i * 0.5, parpadeos=())
        sube = transforma("translate", [0, 0.9 + i * 0.15, 1.5 + i * 0.15], ["0 260", "0 260", "0 0"], dur,
                          "0.16 1 0.3 1")
        tiradores.append((ac, Encuadre(x, y, s), sube))
    boom = explosion(u, 680, 1010, 1.92, dur, 130)
    return Plano(u, dur, esc,
                 actores=[(llega, None), (bloqueo, None), (boom, None), *tiradores],
                 atmosfera=lluvia(15) + destello(1.92, dur, "#ffd9a0", 0.7),
                 vineta=0.62, foco=(560, 850), t_foto=2.45)


def S008(dur):
    """Medio desde fuera: se llevan al OTRO preso; Claude se queda mirando dentro."""
    u = "S008"
    fuera = (grad(f"{u}cielo", [(0, "#20283c"), (1, "#8a6a62")])
             + r_(-140, -200, W + 280, H + 300, f"url(#{u}cielo)")
             + atm.humo(u, 900, 1150, "#c9c3c8", 6, 760, 2.4, 2.0)
             + atm.brillo(u, 930, 700, 320, 500, "#ff9a4a", 0.6, parpadeo=1.3))
    hueco = (p_("M 60 1190 V 380 Q 60 250 200 250 H 560 Q 700 250 700 380 V 1190 Z", "#d5d8e0", 10)
             + r_(104, 310, 552, 850, "#2a2f40", 9, 40)
             + "".join(p_(f"M {x} 330 V 1140", borde=6, color="#3a4156") for x in range(180, 640, 92))
             + r_(120, 956, 330, 46, "#8a6a48", 8, 10)
             + p_("M 150 1002 V 1140 M 420 1002 V 1140", borde=20)
             + atm.brillo(u, 380, 340, 260, 190, "#ffe6a8", 0.4, parpadeo=0.9)
             + r_(30, 1180, 720, 60, "#4a4f60", 9, 8) + r_(-140, 1240, W + 280, 400, "#272b38", 8)
             + p_("M 700 300 L 820 250 V 1250 L 700 1180 Z", "#b9bdc8", 9))
    sentado = POSES["sentado"].con(brazo_a=((8, 24), (-20, 62)), brazo_b=((8, 24), (-20, 62)),
                                   mano_a="puno", mano_b="puno", cabeza_baja=8)
    cl = Actor(CLAUDE, sentado, Vista(giro=20), SERIO, (0.2, 0), borde="#ffc08a", luz=1, parpadeos=(1.0,),
               claves=[(0.6, {}), (1.3, {"pose": sentado.con(cabeza_giro=26, cabeza_baja=3), "mirada": (0.9, 0),
                                         "expresion": ALERTA})])
    e_cl = Encuadre(292, 1205, 0.9)
    va = POSES["caminar"].con(brazo_a=((22, 30), (18, 60)), brazo_b=((30, 40), (30, 60)), mano_a="abierta",
                              cabeza_giro=-20)
    preso = Actor(PRESO, va, Vista(giro=30), "sorpresa", (-0.4, 0), borde="#ffd0a0", luz=1, fase=0.4)
    tira = Pose(brazo_a=((40, 40), (60, 50)), brazo_b=((14, 20), (10, 60)), mano_a="puno", mano_b="pistola",
                pierna_a=((8, -20), (6, -30)), pierna_b=((8, 30), (6, 4)), torso=8, cabeza_giro=10)
    com = Actor(COMANDO, tira, Vista(giro=-20), "neutral", borde="#ff9a4a", luz=1, fase=0.9, parpadeos=())
    sale = transforma("translate", [0, 0.1, 1.9], ["-150 0", "-150 0", "40 10"], dur, "0.3 0.2 0.4 1")
    return Plano(u, dur, capas(fuera, hueco),
                 actores=[(cl, e_cl), (preso, Encuadre(618, 1330, 1.0), sale),
                          (com, Encuadre(850, 1350, 1.04), sale)],
                 atmosfera=lluvia(16, 0.6) + atm.niebla(u, 8, 1270, "#b9b4bc", 0.55, 5),
                 vineta=0.6, foco=(520, 700), t_foto=1.75)


class Partido:
    """El plano de abajo entra sobre el primero y parte la pantalla en diagonal."""

    def __init__(self, uid, dur, arriba, abajo, t, t_foto):
        self.id, self.dur, self.arriba, self.abajo, self.t, self._foto = uid, dur, arriba, abajo, t, t_foto

    def svg(self):
        def dentro(plano):
            s = plano.svg()
            return s[s.index(">", s.index("<svg")) + 1:s.rindex("</svg>")]

        entra = transforma("translate", [0, self.t, self.t + 0.45], ["1100 0", "1100 0", "0 0"], self.dur,
                           "0.16 1 0.3 1")
        corte = "M -20 742 L 1044 672"
        return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" '
                f'height="{H}" viewBox="0 0 {W} {H}">'
                f'<clipPath id="{self.id}bot"><path d="{corte} V 1556 H -20 Z"/></clipPath>'
                f'<g>{dentro(self.arriba)}</g>'
                f'<g>{entra}<g clip-path="url(#{self.id}bot)">{dentro(self.abajo)}</g>'
                + p_(corte, borde=26) + p_(corte, borde=12, color="#f4f3ee") + "</g></svg>")

    def foto(self):
        return self._foto


def S009(dur):
    """Arriba escapa entre el humo; abajo, su primer encargo para la mafia."""
    u = "S009"
    corre = POSES["correr"]
    a = Actor(CLAUDE, corre, Vista(giro=50), ALERTA, (0.5, 0), borde="#ff9a4a", luz=1, parpadeos=(),
              claves=[(t, {"pose": p}) for t, p in zip(
                  (0.25, 0.5, 0.75, 1.0, 1.25, 1.5),
                  (corre.espejo().con(mano_a=corre.mano_a, mano_b=corre.mano_b), corre) * 3)])
    humo = (atm.humo(f"{u}a", 120, 760, "#d5d0d4", 7, 560, 2.0, 2.4)
            + atm.humo(f"{u}a", 920, 700, "#8a858e", 7, 600, 2.3, 2.6))
    pa = Plano(f"{u}a", dur, puente(f"{u}a", 450), detras=explosion(f"{u}a", 220, 500, 0.1, dur, 105) + humo,
               actores=[(a, Encuadre(560, 800, 0.74),
                         transforma("translate", [0, 2.2], ["-190 0", "60 0"], dur, "0.3 0.2 0.5 1"))],
               atmosfera=lluvia(18, 0.6) + atm.niebla(f"{u}a", 3, 660, "#c9c3c8", 0.35, 4),
               vineta=0.4, foco=(512, 450))
    oficina = escenarios.oficina(f"{u}b", 900, paleta=dict(pared="#565a68", suelo="#2c2d38"))
    recibe = Pose(brazo_b=((20, 46), (26, 70)), mano_b="abierta", cabeza_baja=4)
    da = Pose(brazo_a=((22, 48), (30, 72)), mano_a="sujeta", cabeza_baja=2)
    cl = Actor(CLAUDE, recibe.con(brazo_b=((10, 0), (6, 6))), Vista(giro=36), SERIO, (0.6, 0), borde="#ffd98a",
               luz=1, claves=[(2.6, {}), (3.1, {"pose": recibe})])
    capo = Actor(CAPO, da.con(brazo_a=((10, 0), (6, 6))), Vista(giro=-36), "desprecio", (-0.6, 0),
                 borde="#ffd98a", luz=1, fase=0.6, claves=[(2.3, {}), (2.85, {"pose": da})])
    sobre = (r_(-58, -38, 116, 76, "#e8d9a8", 8, 8) + p_("M -58 -38 L 0 6 L 58 -38", borde=6)
             + texto(0, 30, "$", 40, "#3f5a32"))
    e_cl, e_capo = Encuadre(310, 1668, 1.26), Encuadre(734, 1668, 1.26)
    esq = capo.esqueleto()
    mx, my = e_capo.punto(esq.marca("mano_a"))
    entrega = aparece(f'<g transform="translate({f(mx - 34)} {f(my)}) rotate(-8)">{sobre}</g>', 2.75, dur, 0.12)
    pb = Plano(f"{u}b", dur, oficina,
               actores=[(cl, e_cl), (capo, e_capo), (entrega, None)],
               vineta=0.6, foco=(512, 1000))
    return Partido(u, dur, pa, pb, 1.45, 3.45)


def S010(dur):
    """Vista por prismáticos: la encuentra."""
    u = "S010"
    fondo = (grad(f"{u}cielo", [(0, "#4b5362"), (1, "#a8b0b8")])
             + r_(-140, -200, W + 280, H + 300, f"url(#{u}cielo)")
             + escenarios.edificios(830, 41, 200, 460, "#6c7482", "#e9dcae", 0.16))
    medio = (r_(-140, 830, W + 280, H, "#4a5260", 7)
             + "".join(r_(x, y, 190, 130, c, 8, 6)
                       for x, y, c in ((40, 850, "#8a4a3a"), (60, 718, "#3f6a78"), (800, 850, "#9a7a3a"),
                                       (790, 718, "#8a4a3a"))))
    pose = POSES["brazos_cruzados"].con(cabeza_giro=26, cabeza_baja=3)
    a = Actor(CATALINA, pose, Vista(giro=-6), FRIA, (0.7, 0), borde="#e8f0ff", luz=-1, parpadeos=(1.1,),
              claves=[(1.35, {}), (1.9, {"pose": pose.con(cabeza_giro=0, cabeza_baja=8), "mirada": (0, 0)})])
    enc = Encuadre(512, 1500, 1.3)
    zoom = (f'<g transform="translate(512 700)"><g>'
            f'{transforma("scale", [0, 1.2, 1.75], [0.8, 0.86, 1.14], dur, "0.16 1 0.3 1")}'
            f'<g transform="translate(-512 -700)">')
    cuerpo = Plano(u, dur, None, actores=[(a, enc)])._actor(0, a, enc)
    escena = capas(zoom + fondo + medio + cuerpo + "</g></g></g>")
    mascara = (f'<path fill-rule="evenodd" fill="#07060d" d="M -200 -200 H 1224 V 1736 H -200 Z '
               f'M 512 330 C 610 250 960 330 944 700 C 930 1050 620 1150 512 1030 C 404 1150 94 1050 80 700 '
               f'C 64 330 414 250 512 330 Z"/>')
    reticula = (p_("M 512 420 V 500 M 512 920 V 1000 M 150 700 H 250 M 774 700 H 874", borde=6,
                   color="#e8f0ff", op=0.7)
                + "".join(p_(f"M {x} 1000 v 22", borde=5, color="#e8f0ff", op=0.7) for x in range(392, 660, 38)))
    marco = aparece(p_("M 340 440 h -40 v 40 M 684 440 h 40 v 40 M 340 900 h -40 v -40 M 684 900 h 40 v -40",
                       borde=11, color="#ff4a4a"), 1.5, dur)
    mira = (f'<g>{ciclo("translate", ["0 0", "7 -5", "-6 4", "0 0"], 1.9)}{mascara}{reticula}</g>{marco}')
    return Plano(u, dur, escena, atmosfera=lluvia(20, 0.6) + mira, camara=0, vineta=0.3, t_foto=2.3)


def S011(dur):
    """Picado: los paquetes del cártel inundan las calles."""
    u = "S011"
    fondo = (r_(-140, -200, W + 280, H + 300, "#5b6370")
             + escenarios.edificios(560, 51, 180, 420, "#454c5a", "#ffdc8a", 0.2)
             + p_("M 360 540 H 664 L 1180 1640 H -160 Z", "#343945", 8)
             + p_("M 360 540 H 300 L -300 1640 H -160 Z M 664 540 H 724 L 1320 1640 H 1180 Z", "#7a818c", 6))
    for i in range(5):
        y = 600 + i * i * 46
        fondo += p_(f"M {506 - i * 3} {y} h {12 + i * 6} l {4 + i * 2} {24 + i * 16} h {-20 - i * 10} Z", "#d9d2a8", op=0.6)
    for lado in (-1, 1):
        x = 512 + lado * 430
        fondo += (p_(f"M {x} 1640 L {x - lado * 250} 540 H {x + lado * 200} V 1640 Z", "#4a4450", 8)
                  + "".join(r_(x + lado * 10 - 40, y, 80, 100, "#ffdc8a", 6, 4, 0.7) for y in (660, 840, 1040)))
    sombra = aparece(
        mueve(p_("M 512 190 C 388 190 350 300 352 420 C 354 520 320 590 300 640 L 420 612 C 440 660 470 672 512 672 "
                 "C 556 672 590 660 606 612 L 724 640 C 700 590 670 520 672 420 C 674 300 636 190 512 190 Z",
                 "#1a1220", op=0.82)
              + "".join(p_(f"M {x} 430 q {26 * d} -20 {56 * d} -12 q {-18 * d} 22 {-56 * d} 12 Z", "#ff3a4a")
                        for x, d in ((488, -1), (536, 1)))
              + "".join(c_(x, 500, 30, "none", extra="") .replace('fill="none"', 'fill="none" stroke="#f0c23b" stroke-width="12"')
                        for x in (378, 646))
              + p_("M 476 540 Q 512 522 548 540 Q 512 576 476 540 Z", "#c22b33")
              + p_("M 322 652 L 436 618 L 512 700 L 588 618 L 708 652 L 690 600 L 604 570 L 512 640 L 420 570 L 340 600 Z",
                   "#8e2030", op=0.9),
              [0, 0.5], ["0 90", "0 0"], dur, "0.16 1 0.3 1"), 0.0, dur, 0.4)

    def paquete(x, y, s, g):
        return (f'<g transform="translate({x} {y}) rotate({g}) scale({s})">'
                + r_(-76, -40, 152, 80, "#e4dccb", 8, 16)
                + r_(-40, -40, 26, 80, "#9a6b3a", 5) + r_(30, -40, 26, 80, "#9a6b3a", 5)
                + c_(8, 0, 20, "#c22b33", 5) + texto(8, 10, "C", 27, "#ffffff")
                + p_("M -68 -24 Q -56 -34 -44 -30", borde=6, color="#ffffff") + "</g>")

    rnd = random.Random(8)
    cae = []
    for i in range(34):
        fila = i / 34
        y = 1420 - fila * 700 + rnd.uniform(-40, 40)
        ancho = 140 + (y - 540) * 0.45
        x = 512 + rnd.uniform(-ancho, ancho)
        s = 0.45 + (y - 540) / 1100
        t = 0.05 + i * 0.045
        cae.append((y, aparece(mueve(paquete(round(x), round(y), round(s, 2), rnd.randint(-35, 35)),
                                     [0, t, t + 0.4], ["0 -760", "0 -760", "0 0"], dur, "0.55 0 0.85 1"), t, dur)))
    lluvia_paq = "".join(c for _, c in sorted(cae, key=lambda q: q[0]))
    return Plano(u, dur, capas(fondo), actores=[(sombra + lluvia_paq, None)],
                 atmosfera=lluvia(22, 0.8) + atm.niebla(u, 9, 640, "#9aa88a", 0.45, 5),
                 vineta=0.66, foco=(512, 800), t_foto=2.2)


def S012(dur):
    """Claude, de espaldas a las explosiones: barco y laboratorio."""
    u = "S012"
    fondo = (grad(f"{u}cielo", [(0, "#1c2234"), (1, "#7a5a58")])
             + r_(-140, -200, W + 280, H + 300, f"url(#{u}cielo)")
             + escenarios.edificios(800, 61, 90, 280, "#313750", "#ffd77a", 0.2))
    barco = (p_("M 20 850 H 450 L 408 962 H 74 Z", "#8e2f36", 9) + p_("M 30 880 H 440", borde=12, color="#efe8d6")
             + r_(70, 752, 210, 98, "#d9d4c6", 8, 6) + "".join(r_(x, 776, 34, 34, "#2a2f40", 5, 6) for x in (96, 152, 208))
             + r_(112, 672, 54, 82, "#b3362f", 7) + p_("M 340 850 V 640 M 340 660 L 430 850", borde=10))
    lab = (r_(590, 640, 380, 300, "#8b9096", 9) + r_(830, 540, 60, 100, "#6a6f78", 8)
           + "".join(r_(x, 700, 70, 66, "#b8f07a", 7, 6) for x in (620, 720, 820))
           + r_(650, 816, 260, 78, "#20232e", 6, 8) + texto(780, 870, "LAB", 52, "#b8f07a"))
    medio = (r_(-140, 880, W + 280, 130, "#2c3650", 6) + barco + lab
             + r_(-140, 990, W + 280, H, "#4a4648", 8))
    boom = (explosion(u, 236, 610, 1.95, dur, 100) + explosion(f"{u}l", 800, 540, 2.5, dur, 120))
    base = POSES["decidido"].con(mano_b="sujeta", cabeza_baja=8)
    pulsa = base.con(brazo_b=((20, 44), (8, 84)))
    a = Actor(CLAUDE, base, Vista(giro=-10, picado=-10), SERIO, (0, 0), borde="#ff9a4a", luz=1,
              parpadeos=(0.9,), claves=[(0.5, {}), (1.1, {"pose": pulsa}), (2.0, {}),
                                        (2.4, {"pose": pulsa.con(cabeza_baja=3), "expresion": ALERTA})])
    enc = Encuadre(500, 1580, 1.22)
    mx, my = enc.punto(a.esqueleto().marca("mano_b"))
    mando = (f'<g transform="translate({f(mx)} {f(my - 34)})">' + p_("M 14 -30 L 26 -96", borde=9)
             + r_(-30, -36, 60, 96, "#2a2d38", 7, 10)
             + c_(0, -10, 15, "#e8404a", 5,
                  extra='<animate attributeName="r" dur="0.5s" repeatCount="indefinite" values="15;11;15"/>')
             + "</g>")
    return Plano(u, dur, capas(fondo, medio), detras=boom,
                 actores=[(a, enc), (mueve(mando, [0.5, 1.1], ["20 70", "0 0"], dur), None)],
                 atmosfera=(lluvia(24, 0.5) + destello(1.95, dur, "#ffd08a", 0.6) + destello(2.5, dur, "#ffd08a", 0.6)),
                 vineta=0.6, foco=(512, 700), t_foto=3.15)


def S013(dur):
    """Medio: Catalina se lleva a María a la fuerza."""
    u = "S013"
    esc = escenarios.desenfocar(ciudad(u, 850, 33), u, 3)
    furg = (r_(560, 420, 640, 760, "#2a2c38", 10, 50) + r_(610, 500, 400, 600, "#0e0e16", 9, 20)
            + c_(660, 1180, 96, "#111016", 9))
    grita = POSES["manos_arriba"].con(brazo_a=((70, 40), (140, 40)), brazo_b=((30, 40), (80, 60)),
                                      cabeza_ladeo=10)
    ma = Actor(MARIA, grita, Vista(giro=-12), "miedo", (0.6, 0), borde="#ffd0e0", luz=-1, parpadeos=(),
               claves=[(0.25 + i * 0.22, {"expresion": PARLA if i % 2 else "miedo",
                                          "pose": grita.con(cabeza_ladeo=(10 if i % 2 else -6))})
                       for i in range(10)])
    agarra = Pose(brazo_a=((40, 56), (50, 70)), brazo_b=((8, 6), (10, 24)), mano_a="puno", cabeza_baja=8,
                  cabeza_giro=12)
    ca = Actor(CATALINA, agarra.con(cabeza_giro=-10), Vista(giro=-14), FRIA, (0.3, 0), borde="#ff6a5a",
               luz=-1, fase=0.7, claves=[(0.7, {}), (1.15, {"pose": agarra, "mirada": (-0.2, 0)})])
    arrastra = transforma("translate", [0, 1.0, 2.47], ["-60 0", "-20 0", "90 0"], dur, "0.3 0.1 0.4 1")
    return Plano(u, dur, esc, detras=furg,
                 actores=[(ma, Encuadre(380, 1600, 1.34), arrastra), (ca, Encuadre(728, 1580, 1.36), arrastra)],
                 atmosfera=lluvia(26),
                 rotulos=[rotulo("MARÍA", 312, 78, caja="#e2578f", t=1.66, x=330)],
                 vineta=0.66, foco=(480, 700), t_foto=2.1)


def S014(dur):
    """Detalle: la llamada del rescate y la foto de María con Claude."""
    u = "S014"
    mesa = detalle.mesa(u, "#5c4a42")
    cid = f"{u}polaroid"

    def busto(p, expr, x, y, s, giro, uid):
        a = Actor(p, Pose(cabeza_ladeo=giro), Vista(giro=giro), expr, parpadeos=(), respira=False)
        esq = a.esqueleto()
        ref = rig._orden(esq)
        arbol = rig.figura(esq, a.expresion, (0, 0), uid, 7, -1, None, ref, False)
        hy = esq.marca("cabeza")[1]
        return (f'<g transform="translate({x} {f(y - hy * s)}) scale({s})">'
                + escribir([arbol]) + "</g>")

    foto = (r_(-230, -240, 460, 520, "#f4f1e8", 9, 8) + f'<clipPath id="{cid}">{r_(-200, -210, 400, 390, "#fff")}</clipPath>'
            + r_(-200, -210, 400, 390, "#8fb8d0", 6)
            + f'<g clip-path="url(#{cid})">'
            + busto(MARIA, "feliz", -80, 0, 0.9, 10, f"{u}m")
            + busto(CLAUDE, SERIO, 100, -30, 0.9, -10, f"{u}c")
            + "</g>" + r_(-200, -210, 400, 390, "none", 8)
            + texto(-24, 244, "María y Claude", 36, "#3a2a40"))
    polaroid = mueve(f'<g transform="translate(378 610) rotate(-9) scale(0.94)">{foto}</g>',
                     [0, 0.15, 0.75], ["-640 80", "-640 80", "0 0"], dur, "0.16 1 0.3 1")
    movil = mueve(detalle.telefono(u, 728, 958, 8, "CATALINA", CATALINA, dur, escala=0.82),
                  [0, 0.45], ["0 460", "0 0"], dur, "0.16 1 0.3 1")
    return Plano(u, dur, capas(mesa), actores=[(polaroid + movil, None)],
                 atmosfera=atm.polvo(6, 20, "#ffe2a8", 300, 1150, 0.6),
                 rotulos=[rotulo("$500.000", 318, 112, color="#ffffff", caja="#2f8a4a", t=1.63)],
                 vineta=0.7, foco=(512, 780), t_foto=2.3)


def S015(dur):
    """Gran plano general de la presa: los dos bandos, frente a frente."""
    u = "S015"
    esc, baranda = presa(u, 620)
    y = 1190
    cl = Actor(CLAUDE, POSES["decidido"].con(mano_a="sujeta"), Vista(giro=60), SERIO, (0.5, 0),
               borde="#ffc08a", luz=1)
    ca = Actor(CATALINA, POSES["brazos_cruzados"], Vista(giro=-55), FRIA, (-0.5, 0), borde="#ffc08a",
               luz=-1, fase=0.5)
    ata = Pose(brazo_a=((6, -20), (-20, -10)), brazo_b=((6, -20), (-20, -10)), cabeza_ladeo=8)
    ma = Actor(MARIA, ata, Vista(giro=-45), "miedo", (-0.5, 0), borde="#ffc08a", luz=-1, fase=1.1,
               claves=[(0.4 + i * 0.25, {"expresion": PARLA if i % 2 == 0 else "miedo"}) for i in range(8)])
    maletin = (r_(-52, -30, 104, 78, "#3a2a20", 8, 10) + p_("M -22 -30 v -20 h 44 v 20", borde=9)
               + texto(0, 28, "$", 42, "#f0c23b"))
    e_cl = Encuadre(228, y, 0.56)
    mx, my = e_cl.punto(cl.esqueleto().marca("mano_a"))
    acerca = transforma("translate", [0, 2.2], ["-110 0", "0 0"], dur, "0.3 0.3 0.4 1")
    return Plano(u, dur, esc, detras="",
                 actores=[(sombra_suelo(228, y, 80) + sombra_suelo(700, y, 74) + sombra_suelo(838, y, 74), None),
                          (cl, e_cl, acerca),
                          (mueve(f'<g transform="translate({f(mx)} {f(my + 28)}) scale(0.7)">{maletin}</g>',
                                 [0, 2.2], ["-110 0", "0 0"], dur, "0.3 0.3 0.4 1"), None),
                          (ma, Encuadre(846, y, 0.53)), (ca, Encuadre(702, y + 4, 0.57))],
                 delante=baranda,
                 atmosfera=lluvia(28, 0.45),
                 vineta=0.6, foco=(512, 800), t_foto=2.4)


def S016(dur):
    """Contrapicado: el helicóptero despega con Catalina en la puerta."""
    u = "S016"
    fondo = (grad(f"{u}cielo", [(0, "#1f2440"), (0.7, "#72607c"), (1, "#e09a70")])
             + r_(-140, -200, W + 280, H + 300, f"url(#{u}cielo)"))
    medio = (p_("M -140 1180 L 320 1070 L 1164 1150 V 1640 H -140 Z", "#8e8c88", 9)
             + "".join(p_(f"M {x} 1130 L {f(x + (x - 512) * 0.35)} 1640", borde=18, color="#6d6b6c")
                       for x in range(-60, 1100, 170))
             + p_("M -140 1180 L 320 1070 L 1164 1150", borde=34, color="#5a5f6c"))
    a = Actor(CATALINA, POSES["de_pie"].con(brazo_a=((12, 10), (10, 20)), brazo_b=((70, 30), (120, 20)),
                                            mano_b="abierta", cabeza_baja=10, cabeza_ladeo=-6),
              Vista(giro=14), FRIA, (-0.2, 0.6), borde="#ffc08a", luz=1, parpadeos=(1.5,), respira=False,
              claves=[(1.0, {}), (1.4, {"expresion": "desprecio"})])
    esq = a.esqueleto()
    s = 0.62
    hx, hy = esq.marca("cabeza")
    pasajera = Plano(u, dur, None)._actor(0, a, Encuadre(-8 - hx * s, -40 - hy * s, s))
    heli = helicoptero(u, pasajera)
    vuela = (transforma("translate", [0, 0.2, 1.1, 2.83], ["430 960", "430 960", "455 830", "505 600"], dur,
                        "0.55 0 0.45 1"))
    nave = (f'<g>{vuela}<g>{ciclo("translate", ["0 0", "0 -12", "0 0"], 0.6)}'
            f'<g transform="rotate(-7) scale(1.5)">{heli}</g></g></g>')
    viento = "".join(p_(f"M {x} {y} q 70 -26 150 0", borde=7, color="#e8f0ff", op=0.5,
                        extra=f'<animateTransform attributeName="transform" type="translate" dur="0.7s" '
                              f'repeatCount="indefinite" begin="{i * 0.11:.2f}s" values="0 0;{-90 if x < 512 else 90} 30"/>')
                     for i, (x, y) in enumerate(((60, 1000), (180, 1090), (720, 1030), (840, 1110), (400, 1140))))
    return Plano(u, dur, capas(fondo, medio), actores=[(nave + viento, None)],
                 atmosfera=lluvia(30, 0.5), vineta=0.55, foco=(560, 600), t_foto=2.3)


def S017(dur):
    """Sobre el hombro: Claude dispara y el helicóptero cae envuelto en fuego."""
    u = "S017"
    esc, _ = presa(u, 800)
    heli = helicoptero(u)
    cae = transforma("translate", [0, 0.75, 1.4, 2.0, 3.35],
                     ["640 420", "660 410", "690 500", "668 640", "645 780"], dur, "0.45 0 0.7 1")
    gira = transforma("rotate", [0, 0.75, 1.4, 2.0, 3.35], [-6, -6, 24, 38, 52], dur, "0.45 0 0.7 1")
    nave = f'<g>{cae}<g>{gira}<g transform="scale(0.66)">{heli}</g></g></g>'
    humo = aparece(mueve(atm.humo(u, 0, 0, "#2b2832", 8, 330, 1.3, 1.5), [0, 0.75, 1.4, 2.0, 3.35],
                         ["640 420", "660 410", "690 500", "668 640", "645 780"], dur, "0.45 0 0.7 1"), 0.75, dur)
    tira = POSES["apuntar"].con(brazo_b=((30, 80), (30, 112)), brazo_a=((14, 60), (20, 100)), cabeza_baja=-8)
    a = Actor(CLAUDE, tira.con(brazo_b=((24, 60), (20, 84))), Vista(giro=146), SERIO, (0, 0), borde="#ffb070",
              luz=1, penumbra=0.2, claves=[(0.55, {"pose": tira}), (0.8, {"pose": tira.con(torso=-6)}),
                                           (1.1, {"pose": tira})])
    enc = Encuadre(240, 1760, 1.5)
    bx, by = 496, 896
    tubo = "M 262 1176 L 470 930"
    lanza = (p_(tubo, borde=70) + p_(tubo, borde=50, color="#56613a") + p_("M 440 966 L 478 920", borde=86)
             + p_("M 440 966 L 478 920", borde=64, color="#3a4230") + p_("M 300 1132 L 330 1096", borde=56, color="#2a2f22"))
    retro = mueve(lanza, [0, 0.66, 0.78, 1.1], ["0 0", "0 0", "-30 34", "0 0"], dur)
    trazo = aparece(p_(f"M {f(bx)} {f(by)} L 650 430", borde=12, color="#fff1b0"), 0.68, dur, 0.03, 0.9)
    return Plano(u, dur, esc,
                 actores=[(humo, None), (nave, None), (explosion(f"{u}x", 668, 600, 1.93, dur, 165), None),
                          (trazo, None), (a, enc), (retro, None), (fogonazo(u, bx, by, 0.68, dur, 84), None)],
                 atmosfera=lluvia(32, 0.5) + destello(1.93, dur, "#ffd08a", 0.75),
                 vineta=0.55, foco=(600, 600), t_foto=2.3)


def _maria_habla(uid, desde, hasta, paso=0.17, base=None, giro_c=7):
    base = base or POSES["hablar"].con(brazo_a=((30, 30), (84, 66)), brazo_b=((30, 30), (80, 60)),
                                       mano_a="abierta", mano_b="abierta")
    claves, t, i = [], desde, 0
    while t < hasta:
        alto = (i // 3) % 2
        claves.append((round(t, 2), {
            "expresion": PARLA if i % 2 == 0 else PAUSA,
            "pose": base.con(cabeza_ladeo=giro_c if alto else -giro_c,
                             brazo_a=((30, 30), (110 if alto else 66, 60)),
                             brazo_b=((30, 30), (60 if alto else 104, 60)))}))
        t += paso
        i += 1
    return base, claves


def bocadillo(x, y, rx, ry, frase, punta, t, dur, tam=52):
    px, py = punta
    cuerpo = (p_(f"M {x - 30} {y + ry * 0.7} L {px} {py} L {x + 40} {y + ry * 0.75} Z", "#ffffff", 9)
              + f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#ffffff" stroke="{TINTA}" stroke-width="9"/>'
              + p_(f"M {x - 24} {y + ry * 0.72} L {f((px + x) / 2)} {f((py + y + ry) / 2)} L {x + 34} {y + ry * 0.76} Z",
                   "#ffffff")
              + texto(x, y + tam * 0.35, frase, tam, TINTA))
    return aparece(f'<g transform="translate({x} {y})"><g>'
                   f'{transforma("scale", [0, t, t + 0.18, t + 0.3], [0.3, 0.3, 1.12, 1], dur, "0.16 1 0.3 1")}'
                   f'<g transform="translate({-x} {-y})">{cuerpo}</g></g></g>', t, dur)


def S018(dur):
    """Medio a dos: María no calla; Claude aguanta."""
    u = "S018"
    esc = escenarios.piso(u, 820, paleta=dict(pared="#6c7280", suelo="#4a3a38", sofa="#7a4a52"))
    base, claves = _maria_habla(u, 0.15, 2.9)
    ma = Actor(MARIA, base, Vista(giro=-18), PAUSA, (-0.6, 0), borde="#ffe0b0", luz=1, claves=claves,
               parpadeos=(1.1,))
    cr = POSES["brazos_cruzados"].con(cabeza_baja=8)
    cl = Actor(CLAUDE, cr, Vista(giro=16), Expresion(ceja_int=2, ceja_ext=2, parpado=0.5, boca_ancho=24,
                                                     comisura_a=5, comisura_b=5),
               (0, 0.1), borde="#ffe0b0", luz=1, fase=0.9, parpadeos=(0.5, 2.0),
               claves=[(1.5, {}), (2.1, {"mirada": (0.9, 0), "pose": cr.con(cabeza_baja=14, cabeza_giro=8)})])
    globos = (bocadillo(596, 372, 150, 82, "bla, bla…", (676, 520), 0.25, dur)
              + bocadillo(318, 455, 112, 66, "bla…", (540, 590), 1.0, dur, 46)
              + bocadillo(794, 300, 114, 64, "bla bla", (760, 480), 1.7, dur, 40))
    return Plano(u, dur, esc,
                 actores=[(cl, Encuadre(278, 1545, 1.16)), (ma, Encuadre(712, 1560, 1.24)), (globos, None)],
                 atmosfera=lluvia(34, 0.25), vineta=0.6, foco=(520, 700), t_foto=2.35)


def S019(dur):
    """
    Primer plano de María hablando. El disparo llega fuera de plano cuando la voz
    ya ha terminado: fogonazo, negro y «¡BANG!». La foto fija es el instante de
    antes, para que la cartela no tape la narración.
    """
    u = "S019"
    esc = escenarios.desenfocar(escenarios.piso(u, 780, paleta=dict(pared="#6c7280", suelo="#4a3a38",
                                                                    sofa="#7a4a52")), u, 7)
    base, claves = _maria_habla(u, 0.1, 1.8, 0.16, giro_c=5)
    quieta = POSES["de_pie"]
    claves = [(t, {"expresion": c["expresion"], "pose": quieta.con(cabeza_ladeo=c["pose"].cabeza_ladeo)})
              for t, c in claves]
    base = quieta
    corte = 1.86
    claves += [(1.84, {"expresion": "sorpresa", "mirada": (0.9, -0.2)})]
    ma = Actor(MARIA, base, Vista(giro=14), PAUSA, (0, 0), borde="#ffe0b0", luz=-1, claves=claves,
               parpadeos=(0.9,))
    enc = encuadrar("primer", ma.esqueleto(), x=500, ajuste=0.96, dy=110)
    globos = bocadillo(330, 330, 170, 86, "bla, bla…", (420, 470), 0.2, dur, 58)
    acerca = transforma("translate", [0, 1.8], ["0 26", "0 0"], dur, "0.3 0.1 0.4 1")
    negro = (aparece(f'<rect width="{W}" height="{H}" fill="#06050a"/>', corte, dur, 0.04)
             + destello(corte - 0.02, dur, "#fff4cc", 1.0))
    bang = (f'<g transform="translate(512 680)"><g>'
            f'{transforma("scale", [0, corte + 0.08, corte + 0.24, corte + 0.36], [0.2, 0.2, 1.14, 1], dur, "0.16 1 0.3 1")}'
            f'<g transform="rotate(-7)">{estrella(0, 0, 420, 280, 13, "#ffcf33", 12)}'
            f'{texto(0, 58, "¡BANG!", 172, "#d8242f", 18)}</g></g></g>')
    return Plano(u, dur, esc, actores=[(ma, enc, acerca), (globos, None)],
                 rotulos=[negro, aparece(bang, corte + 0.08, dur, 0.04)],
                 vineta=0.66, foco=(512, 620), t_foto=1.2)


def S020(dur):
    """Primer plano: Claude, callado."""
    u = "S020"
    esc = escenarios.desenfocar(ciudad(u, 800, 44), u, 8)
    base = Pose(cabeza_baja=8)
    a = Actor(CLAUDE, base.con(cabeza_baja=18), Vista(giro=0), SERIO, (0, 0.6), borde="#c3d3ee", luz=1,
              parpadeos=(1.45,), claves=[(0.25, {}), (0.95, {"pose": base, "mirada": (0, 0)}),
                                         (2.0, {}), (2.35, {"pose": base.con(cabeza_baja=12), "expresion": ALERTA})])
    enc = encuadrar("primer", a.esqueleto(), x=512, dy=50)
    negro = (f'<rect width="{W}" height="{H}" fill="#06050a" opacity="0">'
             f'{anima("opacity", [0, 0.01, 0.45], [1, 1, 0], dur)}</rect>')
    return Plano(u, dur, esc, actores=[(a, enc)], atmosfera=lluvia(36) + negro, vineta=0.82,
                 foco=(512, 620), t_foto=2.4)


def S021(dur):
    """Plano general: se va solo, de espaldas, calle abajo. Pregunta abierta."""
    u = "S021"
    esc = ciudad(u, 760, 55)
    paso_a = POSES["caminar"].con(brazo_a=((10, 14), (8, 30)), brazo_b=((10, -12), (8, 0)))
    paso_b = paso_a.espejo()
    claves = [(t, {"pose": p}) for t, p in zip([0.4 * i for i in range(1, 8)], (paso_b, paso_a) * 4)]
    a = Actor(CLAUDE, paso_a, Vista(giro=180), SERIO, (0, 0), borde="#e8eeff", luz=1, claves=claves,
              parpadeos=())
    x, y, s = 512, 1350, 1.12
    aleja = (f'<g transform="translate(512 860)"><g>'
             f'{transforma("scale", [0, dur], [1.0, 0.74], dur, "0.3 0.2 0.6 1")}<g transform="translate(-512 -860)">')
    cuerpo = Plano(u, dur, None)._actor(0, a, Encuadre(x, y, s))
    figura = aleja + sombra_suelo(x, y, 120, 0.45) + cuerpo + "</g></g></g>"
    reflejo = f'<ellipse cx="512" cy="1345" rx="70" ry="240" fill="#05040f" opacity="0.16"/>'
    return Plano(u, dur, esc, actores=[(reflejo + figura, None)], atmosfera=lluvia(38),
                 rotulos=[rotulo("¿FUE CLAUDE?", 340, 92, t=1.23)],
                 vineta=0.68, foco=(512, 760), t_foto=2.4)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 22)}


# ================================================================ hojas de personaje

def hoja_personaje(nombre):
    p = REPARTO[nombre]
    pose, expr = {
        "claude": (POSES["de_pie"], SERIO),
        "catalina": (POSES["de_pie"].con(brazo_a=((24, 6), (-30, 24)), mano_a="puno"), FRIA),
        "miguel": (POSES["de_pie"], "desprecio"),
        "maria": (POSES["hablar"], "feliz"),
    }[nombre]
    a = Actor(p, pose, Vista(giro=14), expr, parpadeos=(), respira=False)
    fondo = r_(-140, -200, W + 280, H + 400, "#e9ebf0") + sombra_suelo(512, 1300, 210, 0.2)
    plano = Plano(nombre, 2.0, capas(fondo), actores=[(a, Encuadre(512, 1300, 1.38))], camara=0, vineta=0.0)
    return plano


# ================================================================ principal

def main(argv):
    with open(TANDA, encoding="utf-8") as fh:
        durs = {p["id"]: p["duracion_s"] for p in json.load(fh)["planos"]}
    desconocidos = [a for a in argv if a not in PLANOS and a not in REPARTO]
    if desconocidos:
        raise SystemExit(f"no existen: {', '.join(desconocidos)}")
    planos = [a for a in argv if a in PLANOS] if argv else list(PLANOS)
    hojas = [a for a in argv if a in REPARTO] if argv else list(REPARTO)
    lote = [hoja_personaje(n) for n in hojas]
    lote += [PLANOS[k](round(durs[k] + 0.6, 2)) for k in planos]
    render.producir(lote, SALIDA, video=False)
    for n in hojas:                      # de las hojas solo se entrega el PNG
        os.remove(os.path.join(SALIDA, f"{n}.svg"))
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
