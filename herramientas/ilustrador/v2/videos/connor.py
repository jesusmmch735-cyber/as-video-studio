"""
«Detroit: Become Human: la historia de Connor»: 22 planos verticales y el reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/connor.py                # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/connor.py S018 hank hoja # algo suelto

Salida: data/ilustraciones/detroit_become_human_la_historia_de_connor/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
Motivos: el anillo LED de la sien (azul, ámbar, rojo), la nieve y la pared roja de código.
"""
import json
import math
import random
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, manos, render, rig  # noqa: E402
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, lerp, capsula,  # noqa: E402
                     transforma, ciclo, escribir, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "detroit_become_human_la_historia_de_connor"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-05" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path

LED = {"azul": "#3fd2ff", "ambar": "#ffc928", "rojo": "#ff3340", "apagado": "#5a6070"}
CIAN = "#4fd8ff"
ROJO = "#ff3340"
MONO = "Menlo, 'Courier New', monospace"
FUERTE = "'Arial Black', Arial, sans-serif"


# ================================================================ reparto

CONNOR = Personaje("connor", piel="#f0c6a8", pelo=("engominado", "#4a2d1c"), ojos="#6a4024",
                   superior="traje", color="#6f7787", interior="#f1f3f6", corbata="#1c1e29",
                   pantalon="#2b2f3d", zapatos="#17161d", mandibula="cuadrada", corpulencia=0.98,
                   accesorios=("led|0:azul", "mechon", "rk800"))
HANK = Personaje("hank", piel="#e2ae90", pelo=("melena", "#b4b8c0"), ojos="#3f6f9a",
                 superior="camisa", color="#5d4a38", interior="#b4572f", pantalon="#33384a",
                 zapatos="#2a1f18", mandibula="cuadrada", corpulencia=1.24, barba="completa",
                 accesorios=("estampado", "arrugas", "ojeras", "bigote"))
MARKUS = Personaje("markus", piel="#a86c48", pelo=("rapado", "#20130d"), ojos="#3fae5a",
                   superior="abrigo", color="#4d4034", interior="#8a9bb0", pantalon="#26242c",
                   zapatos="#1a1412", mandibula="cuadrada", corpulencia=1.06, barba="sombra",
                   accesorios=("heterocromia", "abrigo_largo"))
# divergentes: el uniforme de androide, con el anillo en rojo
ELLA = Personaje("divergente", piel="#f5cdb4", pelo=("melena", "#a4562c"), ojos="#3d8a8a",
                 superior="camisa", color="#d5dbe6", interior="#f4f6fa", pantalon="#4a5064",
                 zapatos="#24222c", mandibula="fina", corpulencia=0.88,
                 accesorios=("led|0:rojo", "uniforme", "pestanas"))
EL = ELLA.con(nombre="divergente2", piel="#c98d66", pelo=("corto", "#1d1512"), ojos="#4a2e1c",
              mandibula="cuadrada", corpulencia=1.04, accesorios=("led|0:rojo", "uniforme"))
CHICO = ELLA.con(nombre="divergente3", piel="#e9b898", pelo=("raya", "#c9a15a"), ojos="#3a5a8a",
                 mandibula="redonda", corpulencia=0.7, accesorios=("led|0:rojo", "uniforme"))
AMANDA = Personaje("cyberlife", piel="#8a5436", pelo=("corto", "#1a100c"), ojos="#2a1a12",
                   superior="traje", color="#f3f4f8", interior="#dfe6f2", corbata="#8fc8e8",
                   pantalon="#e4e7ee", zapatos="#c9cdd8", mandibula="fina", corpulencia=0.9,
                   accesorios=("turbante", "pestanas", "aretes"))
HUMANO = Personaje("humano", piel="#e0a988", pelo=("corto", "#5a4632"), superior="sudadera",
                   color="#7a4a5a", interior="#d8c8b8", pantalon="#2e3442", corpulencia=1.05,
                   accesorios=("gorro",))


def con_led(p, guion):
    """El mismo personaje con otra historia de anillo: "0:azul,1.2:ambar,2:rojo"."""
    resto = tuple(a for a in p.accesorios if not a.startswith("led|"))
    return p.con(accesorios=("led|" + guion,) + resto)


# ---------------------------------------------------------------- rasgos que la librería no trae

_accesorios_base = cara._accesorios
_ojo_base = cara._ojo
_torso_base = rig._torso
_brazo_base = rig._brazo


def anim_color(guion, atributo="fill"):
    pasos = [(float(t), LED[c]) for t, c in (x.split(":") for x in guion.split(","))]
    if len(pasos) == 1:
        return ""
    total = pasos[-1][0] + 0.2
    return (f'<animate attributeName="{atributo}" dur="{f(total)}s" fill="freeze" calcMode="discrete" '
            f'keyTimes="{";".join(f"{t / total:.3f}" for t, _ in pasos)}" values="{";".join(c for _, c in pasos)}"/>')


def anillo(x, y, rad, guion, o, k=1.0, vis=1):
    """El anillo LED: halo, aro de color que gira y centro de piel oscura."""
    color = LED[guion.split(",")[0].split(":")[1]]
    halo = [N("ellipse", cx=x, cy=y, rx=rad * m * k, ry=rad * m, fill=color, opacity=a * vis,
              extra=anim_color(guion)) for m, a in ((2.3, 0.13), (1.6, 0.24))]
    giro = (f'<animate attributeName="stroke-dashoffset" dur="1.4s" repeatCount="indefinite" '
            f'values="0;{f(2 * math.pi * rad)}"/>')
    return G(*halo,
             N("ellipse", cx=x, cy=y, rx=rad * k, ry=rad, fill="#1b2030", stroke=TINTA, stroke_width=o * 0.5,
               opacity=vis),
             N("ellipse", cx=x, cy=y, rx=rad * 0.68 * k, ry=rad * 0.68, fill="none", stroke=color,
               stroke_width=rad * 0.42, opacity=vis, extra=anim_color(guion, "stroke")),
             N("ellipse", cx=x, cy=y, rx=rad * 0.68 * k, ry=rad * 0.68, fill="none", stroke="#ffffff",
               stroke_width=rad * 0.2, stroke_dasharray=f"{f(rad)} {f(2 * math.pi * rad * 0.68 - rad)}",
               opacity=0.75 * vis, extra=giro))


LED_LON, LED_Y = -0.98, -27


def _camino(d, color, borde, op=1, **mas):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op, **mas)


def _linea(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    col = p.pelo[1]
    out = [_accesorios_base(p, psi, o)]
    if "mechon" in ac:                  # el mechón suelto sobre la frente, su seña
        x = cx * 0.75
        out.append(_camino(f"M {f(x - 4)} -108 C {f(x + 40)} -112 {f(x + 52)} -86 {f(x + 30)} -60 "
                           f"C {f(x + 22)} -48 {f(x + 24)} -34 {f(x + 34)} -28 C {f(x + 4)} -30 {f(x - 2)} -54 {f(x + 8)} -70 "
                           f"C {f(x + 16)} -84 {f(x + 8)} -96 {f(x - 16)} -100 Z", col, o * 0.75, frente))
        out.append(_linea(f"M {f(x + 14)} -102 C {f(x + 34)} -98 {f(x + 36)} -80 {f(x + 22)} -62",
                          claro(col, 0.3), o * 0.6, 0.8 * frente))
    if "arrugas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.45, psi, 88)
            out.append(_linea(f"M {f(x - 16 * k)} 24 q {f(16 * k)} 9 {f(32 * k)} 0", oscuro(p.piel, 0.34), o * 0.6, vis))
    if "bigote" in ac:
        x = 84 * s
        out.append(_camino(f"M {f(x)} 38 C {f(x + 22)} 34 {f(x + 44)} 46 {f(x + 50)} 68 C {f(x + 30)} 56 {f(x + 14)} 56 {f(x)} 50 "
                           f"C {f(x - 14)} 56 {f(x - 30)} 56 {f(x - 50)} 68 C {f(x - 44)} 46 {f(x - 22)} 34 {f(x)} 38 Z",
                           claro(col, 0.18), o * 0.7, frente))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            out.append(_linea(f"M {f(x + lado * 22 * k)} -14 l {f(lado * 12 * k)} -9 M {f(x + lado * 16 * k)} -22 l {f(lado * 8 * k)} -10",
                              TINTA, o * 0.75, vis))
    if "turbante" in ac:
        x = -10 * s
        out.append(_camino(f"M {f(x - 102)} -44 C {f(x - 126)} -150 {f(x - 30)} -196 {f(x + 34)} -182 "
                           f"C {f(x + 116)} -166 {f(x + 118)} -90 {f(x + 100)} -46 C {f(x + 40)} -92 {f(x - 44)} -92 {f(x - 102)} -44 Z",
                           "#f4f5fa", o))
        out.append(_linea(f"M {f(x - 86)} -96 C {f(x - 20)} -150 {f(x + 40)} -120 {f(x + 98)} -112 M {f(x - 58)} -136 "
                          f"C {f(x)} -170 {f(x + 50)} -166 {f(x + 76)} -148", "#b9c4da", o * 0.9))
    if "aretes" in ac:
        for lado in (-1, 1):
            a = lado * math.pi / 2 + psi
            out.append(N("circle", cx=101 * math.sin(a) * 0.95 - 20 * s, cy=40, r=9, fill="#d8ecff", stroke=TINTA,
                         stroke_width=o * 0.6, opacity=1 if math.cos(a) > -0.1 else 0))
    for a in ac:
        if a.startswith("led|"):
            x, k, vis = cara._proy(LED_LON, psi, 94)
            out.append(anillo(x, LED_Y, 14, a[4:], o, 0.55 + 0.45 * k, vis))
    return G(*out)


def _ojo(lado, psi, e, p, mirada, uid, o, parpadeo):
    if "heterocromia" in p.accesorios and lado > 0:
        p = p.con(ojos="#2f8fe8")
    return _ojo_base(lado, psi, e, p, mirada, uid, o, parpadeo)


def _xyz(esq, x, y, z):
    return esq.xy(esq._torso((x, y, z)))


def _poli(esq, puntos, color, o, **mas):
    q = [_xyz(esq, *p) for p in puntos]
    return N("path", d="M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z", fill=color, stroke=TINTA,
             stroke_width=o, stroke_linejoin="round", **mas)


def _triangulo(esq, h, lat, lado_, color, o):
    pts = [(h + lado_, lat), (h - lado_ * 0.7, lat - lado_ / 75), (h - lado_ * 0.7, lat + lado_ / 75)]
    return rig._forma(esq, pts, color, o)


def _torso(esq, uid, o, luz):
    p = esq.p
    ac = p.accesorios
    base = _torso_base(esq, uid, o, luz)
    a = p.corpulencia
    frente = math.cos(math.radians(esq.vista.giro)) > -0.1
    antes, hijos = [], []
    if "abrigo_largo" in ac:
        z = 1 if frente else -1
        antes.append(_poli(esq, [(-64 * a, 12, 24 * z), (64 * a, 12, 24 * z), (104 * a, -205, 16 * z),
                                 (28 * a, -188, 46 * z), (0, -90, 50 * z), (-28 * a, -188, 46 * z),
                                 (-104 * a, -205, 16 * z)], oscuro(p.color, 0.1), o * 1.3))
        for s in (-1, 1):
            hijos.append(rig._forma(esq, [(214, s * 1.05), (188, s * 0.5), (146, s * 0.9), (176, s * 1.5)],
                                    claro(p.color, 0.1), o * 1.2))
        hijos.append(rig._trazo(esq, [(12, -1.5), (6, 0), (12, 1.5)], "#2a201a", 16))
    if "estampado" in ac:
        for i, (h, lat) in enumerate(((168, -.22), (160, .2), (132, -.05), (112, .12), (96, -.12), (150, 0.02), (80, .05))):
            q, v = rig._punto_torso(esq, h, lat, 1.04)
            col = ("#ffd07a", "#2f7a78", "#f4e8d0")[i % 3]
            hijos.append(G(*(N("circle", cx=q[0] + 6 * math.cos(k * 1.57), cy=q[1] + 6 * math.sin(k * 1.57), r=4.6, fill=col,
                               opacity=v) for k in range(4))))
    if "rk800" in ac:
        # solapas y puños con la franja luminosa, el triángulo y el modelo
        for s in (-1, 1):
            hijos.append(rig._trazo(esq, [(194, s * 0.78), (156, s * 0.8), (132, s * 0.62)], CIAN, o * 1.1))
        hijos.append(_triangulo(esq, 138, 0.62, 15, CIAN, o))
        q, v = rig._punto_torso(esq, 100, -0.4, 1.06)
        hijos.append(N("text", texto="RK800", x=q[0], y=q[1], text_anchor="middle", font_family=FUERTE,
                       font_size=22, fill="#f4fbff", stroke=TINTA, stroke_width=4, paint_order="stroke", opacity=v))
        if not frente:
            q = _xyz(esq, 0, 132, -58)
            hijos.append(G(N("path", d=f"M {f(q[0])} {f(q[1] - 46)} l 20 34 h -40 Z", fill=CIAN, stroke=TINTA, stroke_width=o * .6),
                           N("text", texto="RK800", x=q[0], y=q[1] + 28, text_anchor="middle", font_family=FUERTE,
                             font_size=34, fill=CIAN, stroke=TINTA, stroke_width=4, paint_order="stroke")))
    if "uniforme" in ac:
        hijos.append(_triangulo(esq, 136, 0.55, 16, CIAN, o))
        hijos.append(rig._trazo(esq, [(70, -1.3), (64, 0), (70, 1.3)], CIAN, o * 1.2))
    return G(*antes, base, *hijos)


def _brazo(esq, n, o, luz):
    base = _brazo_base(esq, n, o, luz)
    ac = esq.p.accesorios
    if not (("rk800" in ac or "uniforme" in ac) and n == "a"):
        return base
    h, c, _ = (esq.proy(q) for q in esq.brazos3[n])
    a, b = lerp(h, c, 0.5), lerp(h, c, 0.68)
    ancho = 24.5 * (0.55 + 0.45 * esq.p.corpulencia)
    return G(base, N("path", d=f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", fill="none", stroke=CIAN,
                     stroke_width=ancho * 1.9, stroke_linecap="butt"))


cara._accesorios = _accesorios
cara._ojo = _ojo
rig._torso = _torso
rig._brazo = _brazo


# ---------------------------------------------------------------- poses y gestos

DE_PIE = POSES["de_pie"]
FIRME = POSES["decidido"]
CAMINA = POSES["caminar"]
SENTADO = POSES["sentado"]

CERRADOS = cara.Expresion(ceja_int=-4, ceja_ext=2, parpado=1.0, parpado_inf=0.45, boca_ancho=24,
                          comisura_a=2, comisura_b=2)
PAZ = cara.Expresion(ceja_int=-10, ceja_ext=4, ceja_arco=10, parpado=1.0, parpado_inf=0.45,
                     boca_ancho=30, comisura_a=-9, comisura_b=-9, boca_arriba=0, boca_abajo=5)
DUDA = cara.Expresion(ceja_int=-14, ceja_ext=8, ceja_arco=8, parpado=0.14, boca_ancho=20,
                      comisura_a=7, comisura_b=1, ceno=0.5, frente=0.8)
CANSADO = cara.Expresion(ceja_int=-6, ceja_ext=8, parpado=0.45, parpado_ang=-0.2, boca_ancho=26,
                         comisura_a=8, comisura_b=8)
TIERNO = cara.Expresion(ceja_int=-14, ceja_ext=8, ceja_arco=6, parpado=0.2, parpado_inf=0.3,
                        boca_ancho=28, comisura_a=-6, comisura_b=-6, boca_abajo=4, lagrima=1)
ALIVIO = cara.Expresion(ceja_int=-12, ceja_ext=2, ceja_arco=9, parpado=0.1, parpado_inf=0.2,
                        boca_ancho=28, comisura_a=-6, comisura_b=-6)


def ligero(actor, pasos=2):
    """Gestos en pocos tramos: con varios actores, si no, el SVG pesa de más."""
    base = rig.Actor.fotogramas_clave
    actor.fotogramas_clave = lambda _=pasos: base(actor, pasos)
    return actor


def A(p, pose=DE_PIE, giro=0, expr="neutral", claves=(), mirada=(0, 0), pasos=2, picado=0, **k):
    return ligero(Actor(p, pose, Vista(giro=giro, picado=picado), expr, mirada, claves=list(claves), **k), pasos)


def cabeza_en(actor, x, y, s):
    """Encuadre que deja el centro de la cabeza del actor en (x, y)."""
    m = actor.esqueleto().marca("cabeza")
    return Encuadre(x - m[0] * s, y - m[1] * s, s)


def suelto(uid, i, actor, enc, dur):
    return Plano(uid, dur)._actor(i, actor, enc)


def entra(dur, dx, dy, t=0.55):
    return transforma("translate", [0, t], [f"{dx} {dy}", "0 0"], dur, LLEGA)


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True, fase=0.0):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira, fase)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def brazo_suelto(p, pose, giro, n, x, y, s, luz=-1):
    """Un brazo repintado encima de otro personaje: para los abrazos."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([rig._brazo(e, n, o, luz)])}</g>'


# ---------------------------------------------------------------- utilidades de escena

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, [str(v) for v in valores], dur,
                   f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas) + "</g>")


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def brota(x, y, svg, t, dur):
    """Entra creciendo desde (x, y) y apareciendo."""
    return aparece(zoom(svg, x, y, [0, t, t + 0.35], [0.4, 0.4, 1], dur), t, 0.2)


def se_va(svg, t, fundido=0.2):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def destello(t, color="#dff6ff", op=0.6, dur=0.35):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def sombra(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#0a0c18" opacity="{op}"/>'


def texto(x, y, t, tam, color="#ffffff", fuente=FUERTE, ancla="middle", op=1, borde=0, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{f(borde)}" stroke-linejoin="round" paint-order="stroke"' if borde else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="{fuente}" font-size="{f(tam)}" '
            f'fill="{color}"{b}{o}>{t}{extra}</text>')


def nieve(semilla, n=120, tam=7, vel=150, viento=60, op=0.85, color="#eef6ff"):
    """Copos como puntos de un solo trazo, repetidos cada periodo para no tener costura."""
    rnd = random.Random(semilla)
    periodo = H + 100
    d = ""
    for _ in range(n):
        x, y = rnd.uniform(-viento - 60, W + 60), rnd.uniform(0, periodo)
        d += f"M {f(x)} {f(y)} h 0 M {f(x - viento)} {f(y - periodo)} h 0 "
    return (f'<g><path d="{d}" fill="none" stroke="{color}" stroke-width="{tam}" stroke-linecap="round" opacity="{op}"/>'
            f'<animateTransform attributeName="transform" type="translate" dur="{f(periodo / vel)}s" '
            f'repeatCount="indefinite" values="0 0;{viento} {periodo}"/></g>')


def nevada(semilla, fuerte=1.0, cerca=True):
    out = nieve(semilla, int(110 * fuerte), 6, 170, 70, 0.7) + nieve(semilla + 1, int(50 * fuerte), 11, 290, 110, 0.85)
    return out + (nieve(semilla + 2, 9, 24, 460, 180, 0.45) if cerca else "")


def holo(x, y, w, h, contenido, color=CIAN, t=None, per=2.4, op=0.2):
    """Panel holográfico: cristal de color, barrido y marco con esquinas."""
    lineas = "".join(f"M {f(x)} {f(yy)} h {f(w)} " for yy in range(int(y) + 12, int(y + h), 16))
    esq_ = ""
    for cx, sx in ((x, 1), (x + w, -1)):
        for cy, sy in ((y, 1), (y + h, -1)):
            esq_ += f"M {f(cx)} {f(cy + sy * 34)} V {f(cy)} H {f(cx + sx * 34)} "
    out = (r(x, y, w, h, color, rx=8, op=op) + p_(lineas, borde=2, color=color, op=0.28) + p_(esq_, borde=7, color=color)
           + f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="16" fill="#ffffff" opacity="0.25">'
             f'<animate attributeName="y" dur="{f(per)}s" repeatCount="indefinite" values="{f(y)};{f(y + h - 16)}"/></rect>'
           + contenido)
    return out if t is None else brota(x + w / 2, y + h / 2, out, t, 12)


def coche(x, y, s, color, dx, dur, faro="#dff6ff"):
    """Coche autónomo: cápsula sin conductor, banda de luz y ruedas tapadas."""
    cuerpo = (f'<ellipse cx="0" cy="34" rx="190" ry="22" fill="#05070f" opacity="0.45"/>'
              + p_("M -180 20 C -186 -30 -140 -46 -104 -54 C -74 -108 66 -108 108 -54 C 160 -46 186 -20 180 20 "
                   "Q 0 38 -180 20 Z", color, 7)
              + p_("M -86 -52 C -62 -90 52 -90 84 -52 Z", "#1d3456", 5)
              + p_("M -176 -6 H 178", borde=8, color=CIAN)
              + "".join(f'<circle cx="{cx}" cy="20" r="30" fill="#151826" stroke="{TINTA}" stroke-width="6"/>'
                        f'<circle cx="{cx}" cy="20" r="12" fill="{CIAN}"/>' for cx in (-112, 112))
              + f'<ellipse cx="174" cy="4" rx="12" ry="9" fill="{faro}"/>')
    sentido = -1 if dx < 0 else 1
    return (f'<g transform="translate({f(x)} {f(y)})"><g>'
            f'<animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" fill="freeze" '
            f'values="0 0;{f(dx)} 0"/><g transform="scale({f(s * sentido)} {f(s)})">{cuerpo}</g></g></g>')


def ciudad(uid, hz=900, semilla=8, torre=True, cielo=("#0c1530", "#2b4670", "#6d8fb4")):
    fondo = (esc._grad(f"{uid}cielo", [(0, cielo[0]), (0.6, cielo[1]), (1, cielo[2])])
             + r(esc.X0, -200, esc.X1 - esc.X0, H + 300, cielo[2]) + r(esc.X0, -200, esc.X1 - esc.X0, hz + 210, f"url(#{uid}cielo)")
             + esc.edificios(hz, semilla, 260, 640, "#31476c", "#a8e4ff", 0.12, parpadean=3))
    if torre:          # la torre de CyberLife, blanca y afilada
        fondo += (atm.brillo(uid + "to", 760, hz - 560, 190, 420, "#bfe9ff", 0.55)
                  + p_(f"M 700 {hz} L 724 {hz - 470} L 752 {hz - 760} L 764 {hz - 850} L 776 {hz - 760} L 806 {hz - 470} "
                       f"L 830 {hz} Z", "#dfeaf6", 6)
                  + p_(f"M 764 {hz - 760} V {hz - 20}", borde=8, color=CIAN)
                  + p_(f"M 716 {hz - 330} H 814 M 726 {hz - 510} H 804", borde=12, color="#8fb4d8"))
    medio = (esc.edificios(hz + 40, semilla + 5, 80, 300, "#1c2742", "#ffd9a0", 0.22, ancho=(120, 220), borde=5)
             + r(esc.X0, hz + 40, esc.X1 - esc.X0, 80, "#aebbd2", 6)
             + r(esc.X0, hz + 120, esc.X1 - esc.X0, H, "#2a3148", 6)
             + p_("".join(f"M {x} {hz + 250} h 90 " for x in range(-100, 1150, 190)), borde=12, color="#c9d4e8", op=0.6)
             + p_("".join(f"M {x} {hz + 46} q 50 -20 110 0 t 120 0 " for x in range(-100, 1100, 300)), borde=14, color="#eef4ff"))
    return esc.Capas(fondo, medio, "")


def aligerar(svg):
    """
    Los trazados con un decimal: no se nota en pantalla y el fichero pesa mucho menos.
    Si aun así pasa de 400 KB, los de las figuras van a números enteros.
    """
    ligero_ = _redondear(svg, 1)
    return ligero_ if len(ligero_) < 400_000 else _redondear(svg, 0)


def _redondear(svg, decimales):
    def redondo(texto):
        def numero(n):
            t = f"{float(n.group()):.{decimales}f}"
            return t.removesuffix(".0") if decimales else t
        return re.sub(r"-?\d+\.\d+", numero, texto)

    svg = re.sub(r' d="[^"]*"', lambda m: redondo(m.group()), svg)
    # de las animaciones solo se tocan los `values`: redondear los tiempos los rompería
    return re.sub(r'(attributeName="d"[^>]*? values=")([^"]*)', lambda m: m.group(1) + redondo(m.group(2)), svg)


# ================================================================ planos

def S001():
    """Gancho: la cara de Connor bajo la nieve y la mira de cazador que se cierra sobre el ojo."""
    uid, dur = "S001", DUR["S001"]
    hz = 1000
    fondo = ciudad(uid, hz, 3, False, ("#070b1e", "#182a50", "#3c5a86"))
    fondo.fondo += atm.brillo(uid + "a", 120, 760, 420, 620, "#2aa8ff", 0.55) + atm.brillo(uid + "b", 940, 520, 360, 520, "#ff3a6a", 0.35)
    con = A(CONNOR, DE_PIE.con(cabeza_baja=8), 14, "neutral", [(0.2, {}), (0.8, {"expresion": "determinacion", "mirada": (.25, 0)})],
            mirada=(-.5, 0), parpadeos=(0.45,), borde="#7fd8ff", luz=1)
    enc = cabeza_en(con, 500, 752, 2.75)
    ex, ey = 587, 732
    mira = (f'<g transform="translate({ex} {ey})">'
            + anim("scale", [0, 0.7, 1.05], ["3", "3", "1"], dur,
                   anim("rotate", [0, 0.5, 1.4], ["0", "0", "90"], dur,
                        f'<circle r="92" fill="none" stroke="{CIAN}" stroke-width="7" stroke-dasharray="90 54.5"/>'
                        f'<circle r="116" fill="none" stroke="{CIAN}" stroke-width="3" opacity="0.6" stroke-dasharray="12 16"/>'
                        + p_("M -140 0 H -100 M 140 0 H 100 M 0 -140 V -100 M 0 140 V 100", borde=7, color=CIAN), SUAVE))
            + "</g>")
    mira = aparece(mira, 0.05, 0.2)
    barrido = (f'<rect x="0" y="300" width="{W}" height="7" fill="{CIAN}" opacity="0.7">'
               f'<animate attributeName="y" dur="1.1s" fill="freeze" values="240;1150"/>'
               f'<animate attributeName="opacity" begin="0.9s" dur="0.2s" fill="freeze" values="0.7;0"/></rect>')
    return Plano(uid, dur, fondo, actores=[(con, enc, entra(dur, 0, 60, .5))], delante=mira + barrido,
                 atmosfera=nevada(101, .8), rotulos=[rotulo("CONNOR", 320, 108, caja="#1f8fd0", t=0.5)],
                 vineta=0.6, foco=(540, 700), t_foto=1.8)


def S002():
    """Detalle: el anillo de la sien pasa de azul a ámbar y a rojo, y el ojo se humedece."""
    uid, dur = "S002", DUR["S002"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#0d1530")
             + atm.brillo(uid + "a", 260, 560, 620, 620, "#2aa8ff", 0.5))
    rojo = aparece(atm.brillo(uid + "r", 260, 560, 720, 720, "#ff2a3a", 0.75), 1.6, 0.3)
    ambar = se_va(aparece(atm.brillo(uid + "y", 260, 560, 700, 700, "#ffb020", 0.65), 0.85, 0.25), 1.6, 0.3)
    s = 5.0
    con = A(con_led(CONNOR, "0:azul,0.85:ambar,1.6:rojo"), DE_PIE, 34, "neutral",
            [(0.85, {}), (1.3, {"expresion": DUDA}), (2.0, {"expresion": TIERNO, "mirada": (.3, .2)})],
            mirada=(.5, 0), parpadeos=(0.3, 1.45), respira=False)
    e = con.esqueleto()
    c = e.proy(e.cabeza3)
    enc = Encuadre(600 - c[0] * s, 730 - c[1] * s, s)
    psi = math.radians(34)
    lx, _, _ = cara._proy(LED_LON, psi, 94)
    px, py = 600 + lx * c[2] * s, 730 + LED_Y * c[2] * s
    ondas = "".join(
        f'<circle cx="{f(px)}" cy="{f(py)}" r="70" fill="none" stroke="#ff5058" stroke-width="7" opacity="0">'
        f'<animate attributeName="r" begin="{f(1.6 + i * .3)}s" dur="0.9s" repeatCount="indefinite" values="70;250"/>'
        f'<animate attributeName="opacity" begin="{f(1.6 + i * .3)}s" dur="0.9s" repeatCount="indefinite" values="0.9;0"/></circle>'
        for i in range(3))
    cuerpo = zoom(suelto(uid, 0, con, enc, dur) + ondas, px, py, [0, 0.5, dur], [1.14, 1.0, 1.08], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo + ambar + rojo, "", ""), detras=cuerpo,
                 atmosfera=nevada(201, .5), vineta=0.65, camara=0, t_foto=2.4)


def S003():
    """Gran general: Detroit nevada, anuncios holográficos y coches sin conductor."""
    uid, dur = "S003", DUR["S003"]
    hz = 960
    escena = ciudad(uid, hz, 8)
    cartel = holo(100, 290, 500, 230,
                  texto(350, 388, "DETROIT", 78, "#eafaff", borde=9) + texto(350, 486, "2038", 90, CIAN, borde=10), t=0.1)
    anuncio = holo(130, 590, 250, 180,
                   texto(255, 640, "CYBERLIFE", 30, "#eafaff")
                   + f'<g transform="translate(255 710)">{ciclo("scale", ["1", "1.18", "1"], 1.6)}'
                   + p_("M 0 -40 L 40 30 H -40 Z", "none", 9, CIAN) + "</g>", t=0.45)
    peatones = "".join(figura(p, CAMINA, x, hz + 108, .3, f"{uid}p{i}", g, respira=False)
                       for i, (p, x, g) in enumerate(((con_led(EL, "0:azul"), 200, 80), (HUMANO, 320, -70), (con_led(ELLA, "0:azul"), 880, -80))))
    coches = coche(-160, hz + 190, .8, "#dfe6f2", 640, dur) + coche(1180, hz + 340, 1.1, "#5a78b0", -760, dur)
    escena.medio += peatones
    return Plano(uid, dur, escena, detras=cartel + anuncio + coches, atmosfera=nevada(301, 1.2), vineta=0.5,
                 foco=(512, 600), t_foto=1.8)


def S004():
    """General: androides barriendo, cargando y sirviendo mientras un humano mira el móvil."""
    uid, dur = "S004", DUR["S004"]
    hz = 830
    fondo = (ciudad(uid, hz, 14, False, ("#203050", "#5874a0", "#a9c2da")).fondo)
    tienda = (r(560, 380, 560, 500, "#e9eef6", 8) + r(590, 500, 500, 340, "#24466e", 7)
              + atm.brillo(uid + "t", 830, 660, 300, 230, "#bff0ff", 0.6) + r(560, 380, 560, 90, "#1f8fd0", 7)
              + texto(755, 450, "CAFÉ", 62, "#ffffff", borde=8))
    medio = (tienda + r(esc.X0, hz + 40, 1320, H, "#8f9cb6", 6)
             + p_("".join(f"M {x} {hz + 44} L {(x - 512) * 2.4 + 512} {H} " for x in range(-200, 1300, 170)), borde=4, color="#6c7894", op=.7)
             + p_("M -140 940 q 120 -44 240 0 t 250 6", borde=34, color="#f2f7ff"))
    barre = DE_PIE.con(brazo_a=((10, 46), (-26, 70)), brazo_b=((14, 30), (-36, 80)), mano_a="puno", mano_b="puno", torso=14, cabeza_baja=12)
    a1 = A(con_led(EL, "0:azul"), barre, 40, "neutral",
           [(0.5, {"pose": barre.con(brazo_a=((2, 34), (-42, 58)), brazo_b=((26, 40), (-8, 84)))}),
            (1.1, {"pose": barre}), (1.7, {"pose": barre.con(brazo_a=((2, 34), (-42, 58)), brazo_b=((26, 40), (-8, 84)))}),
            (2.3, {"pose": barre})], mirada=(.3, .5))
    carga = CAMINA.con(brazo_a=((16, 46), (-20, 92)), brazo_b=((16, 46), (-20, 92)), mano_a="abierta", mano_b="abierta", torso=2)
    a2 = A(con_led(ELLA, "0:azul"), carga, -16, "neutral", respira=True, fase=.7)
    sirve = DE_PIE.con(brazo_a=((30, 40), (20, 90)), mano_a="sujeta", cabeza_ladeo=5)
    a3 = A(con_led(CHICO.con(corpulencia=.9), "0:azul"), sirve, -24, "feliz", [(1.0, {}), (1.6, {"pose": sirve.con(brazo_a=((44, 50), (38, 92)))})])
    escoba = (f'<g transform="translate(262 1010)"><g>{ciclo("rotate", ["-9", "11", "-9"], 1.2)}'
              + p_("M -8 -120 L 62 160", borde=22) + p_("M -8 -120 L 62 160", borde=12, color="#c08a50")
              + p_("M 30 150 L 110 148 L 130 200 H 20 Z", "#e8b848", 7) + "</g></g>")
    cajas = (f'<g transform="translate(524 850)"><g>{ciclo("translate", ["0 0", "0 -12", "0 0"], 0.9)}'
             + "".join(r(x, y, w, h, "#b98a54", 7, 6) + p_(f"M {x + w / 2} {y} v {h}", borde=10, color="#e8d2a0")
                       for x, y, w, h in ((-86, -20, 172, 96), (-62, -96, 124, 76))) + "</g></g>")
    cafe = (r(752, 772, 46, 62, "#f4f4f0", 6, 8) + r(752, 790, 46, 22, "#1f8fd0", 0)
            + atm.humo(uid + "h", 775, 766, "#ffffff", 4, 120, 1.8, .5))
    humano = figura(HUMANO, SENTADO.con(objeto="telefono", brazo_b=((20, 40), (30, 96)), mano_b="sujeta", cabeza_baja=20),
                    868, 1190, .66, uid + "hu", -34, "desprecio")
    banco = r(780, 1012, 250, 30, "#4a3a34", 7, 8) + r(800, 1040, 24, 110, "#2a2226", 6) + r(980, 1040, 24, 110, "#2a2226", 6)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(206, 1150, 120) + sombra(520, 1100, 130) + banco,
                 actores=[(a2, Encuadre(524, 1104, .7), entra(dur, 60, 0, 1.4)),
                          (a1, Encuadre(196, 1166, .74), entra(dur, -40, 20, .5)),
                          (a3, Encuadre(760, 1070, .66), entra(dur, 30, 20, .5))],
                 delante=cajas + escoba + cafe + humano + coche(-200, 1330, 1.0, "#dfe6f2", 1300, dur),
                 atmosfera=nevada(401, .8), vineta=0.45, foco=(512, 800), t_foto=2.4)


def S005():
    """Primer plano: una androide pasa de la calma al miedo y el anillo se le pone rojo."""
    uid, dur = "S005", DUR["S005"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#1b2138")
             + esc._ventana_noche(uid, 640, 300, 380, 520, 9)
             + p_("M 640 300 L 250 1400 H 700 L 1020 820 Z", "#9fc4ff", op=0.1)
             + r(-40, 560, 320, 36, "#3a3350", 7) + r(20, 440, 70, 120, "#5a4a6a", 6) + r(120, 480, 60, 80, "#7a4a4a", 6))
    ella = A(con_led(ELLA, "0:azul,1.1:ambar,1.7:rojo"), DE_PIE.con(cabeza_ladeo=4), 24, "neutral",
             [(0.9, {}), (1.5, {"expresion": "sorpresa", "mirada": (-.5, 0)}),
              (2.3, {"expresion": "miedo", "pose": DE_PIE.con(cabeza_ladeo=-7, cabeza_baja=8, brazo_a=((20, 40), (-50, 150)),
                                                              brazo_b=((20, 40), (-50, 150)), mano_a="abierta", mano_b="abierta")})],
             mirada=(.2, 0), parpadeos=(0.5,), borde="#8fc8ff", luz=1, pasos=3)
    rojo = aparece(atm.brillo(uid + "r", 320, 660, 520, 620, "#ff2a3a", 0.55), 1.7, 0.3)
    return Plano(uid, dur, esc.Capas(fondo, rojo, ""), actores=[(ella, cabeza_en(ella, 500, 650, 2.2), entra(dur, -30, 50, .5))],
                 atmosfera=atm.polvo(501, 30, "#cfe0ff", 300, 1300, 0.7), vineta=0.65, foco=(500, 660), t_foto=2.9)


def _glitch(uid, color, t, n=16, semilla=4):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = rnd.uniform(-60, 900), rnd.uniform(200, 1150)
        d = rnd.uniform(.3, .8)
        out += (f'<rect x="{f(x)}" y="{f(y)}" width="{f(rnd.uniform(60, 260))}" height="{f(rnd.uniform(6, 26))}" fill="{color}" '
                f'opacity="0.55"><animate attributeName="x" dur="{f(d)}s" calcMode="discrete" repeatCount="indefinite" '
                f'values="{f(x)};{f(x + 60)};{f(x - 40)}"/></rect>')
    return aparece(out, t, 0.15)


def S006():
    """Contrapicado: un androide estalla de rabia; detrás, otros dos con el anillo en rojo."""
    uid, dur = "S006", DUR["S006"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#1a0c1e") + atm.brillo(uid + "a", 512, 800, 700, 800, "#ff2a3a", 0.6)
             + esc.edificios(1250, 21, 300, 800, "#2a1426", "#ff7a7a", 0.1))
    mal = DE_PIE.con(brazo_a=((48, 24), (156, 30)), brazo_b=((48, 24), (156, 30)), mano_a="puno", mano_b="puno",
                     pierna_a=((14, 0), (8, 0)), pierna_b=((14, 0), (8, 0)), cabeza_baja=-4)
    el = A(EL, DE_PIE.con(cabeza_baja=16, mano_a="puno", mano_b="puno"), 12, "determinacion",
           [(0.25, {}), (0.85, {"pose": mal, "expresion": "furia"})], parpadeos=(), borde="#ff5a5a", luz=1, pasos=3, picado=-12)
    atras = "".join(figura(p, POSES["decidido"], x, 1330, .9, f"{uid}f{i}", g, "furia", respira=False)
                    for i, (p, x, g) in enumerate(((ELLA, 130, 30), (CHICO.con(corpulencia=.95), 900, -30))))
    atras = f'<g opacity="0.75">{atras}</g>'
    return Plano(uid, dur, esc.Capas(fondo, _glitch(uid, ROJO, 0.1), ""), detras=atras,
                 actores=[(el, Encuadre(512, 1690, 1.55), entra(dur, 0, 80, .5))],
                 atmosfera=nevada(601, .7) + destello(0.8, "#ff4a4a", .5),
                 rotulos=[rotulo("DIVERGENTES", 320, 92, caja="#d8303c", t=1.6)], vineta=0.6, foco=(512, 700), t_foto=2.6)


def _sala_blanca(uid, hz=1100):
    fondo = (esc._grad(f"{uid}p", [(0, "#aebfd8"), (0.55, "#f2f7ff"), (1, "#c9d8ee")])
             + r(esc.X0, -200, 1320, H + 300, f"url(#{uid}p)")
             + p_("".join(f"M {x} -200 V {hz} " for x in range(-60, 1200, 190)), borde=5, color="#93a8c8")
             + p_("M -140 330 H 1180", borde=14, color="#ffffff")
             + r(esc.X0, hz, 1320, H, "#8c9cbc", 6)
             + p_("".join(f"M {512 + (x - 512) * .35} {hz} L {x} {H + 100} " for x in range(-600, 1700, 210)), borde=4, color="#6e7ea2"))
    return fondo


def _brazo_robot(x, y, lado, uid, fase):
    d = f"M {x} {y} L {x + lado * 150} {y + 150} L {x + lado * 215} {y + 330}"
    g = (p_(d, borde=54) + p_(d, borde=40, color="#e4e9f2") + f'<circle cx="{x + lado * 150}" cy="{y + 150}" r="34" fill="#5a6684" stroke="{TINTA}" stroke-width="8"/>'
         + p_(f"M {x + lado * 215} {y + 330} l {lado * 44} 22 m {-lado * 44} -22 l {lado * 6} 52", borde=18, color="#3a4260")
         + atm.brillo(uid + f"s{lado}{int(y)}", x + lado * 250, y + 372, 40, 40, "#aef0ff", 0.95, parpadeo=.5 + fase))
    return f'<g>{ciclo("translate", ["0 -26", "0 18", "0 -26"], 1.7, fase)}{g}</g>'


def S007():
    """General: en el laboratorio blanco, los brazos terminan a Connor y el anillo se enciende."""
    uid, dur = "S007", DUR["S007"]
    fondo = _sala_blanca(uid)
    logo = (p_("M 512 330 L 572 434 H 452 Z", "none", 15, "#1f8fd0")
            + texto(512, 505, "CYBERLIFE", 62, "#1c3050"))
    peana = (f'<ellipse cx="512" cy="1190" rx="270" ry="52" fill="#d8e0ee" stroke="{TINTA}" stroke-width="8"/>'
             f'<ellipse cx="512" cy="1176" rx="210" ry="36" fill="#9fe8ff"/>'
             + atm.brillo(uid + "a", 512, 900, 300, 420, "#7fdcff", 0.45))
    aro = "".join(f'<ellipse cx="512" cy="1150" rx="220" ry="34" fill="none" stroke="#2fc0f0" stroke-width="8" opacity="0.8">'
                  f'<animate attributeName="cy" dur="1.8s" begin="{f(-i * .6)}s" repeatCount="indefinite" values="1160;520"/>'
                  f'<animate attributeName="opacity" dur="1.8s" begin="{f(-i * .6)}s" repeatCount="indefinite" values="0;0.9;0"/></ellipse>'
                  for i in range(3))
    con = A(con_led(CONNOR, "0:apagado,1.2:azul"), DE_PIE.con(cabeza_baja=14), 8, CERRADOS,
            [(1.1, {}), (1.7, {"pose": DE_PIE, "expresion": "neutral"})], parpadeos=(), respira=True)
    brazos = (_brazo_robot(50, 520, 1, uid, 0) + _brazo_robot(974, 460, -1, uid, .6))
    return Plano(uid, dur, esc.Capas(fondo, logo + peana, ""), actores=[(con, Encuadre(512, 1184, .9), entra(dur, 0, -40, .5))],
                 delante=aro + brazos, atmosfera=atm.polvo(701, 26, "#ffffff", 300, 1200, .9) + destello(1.2, "#aef0ff", .35),
                 vineta=0.35, foco=(512, 760), t_foto=2.4)


def _marca(cx, cy, rad, t, dur, etiqueta, ex, ey, color=CIAN):
    """Una pista de la visión de detective: aro, línea y ficha de análisis."""
    aro = (f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-width="7" '
           f'stroke-dasharray="26 12"><animate attributeName="stroke-dashoffset" dur="1.2s" repeatCount="indefinite" values="0;76"/></circle>')
    lineas = etiqueta.split("\n")
    w = max(len(x) for x in lineas) * 24 + 40
    h = 44 * len(lineas) + 20
    linea = (f'<path d="M {cx} {cy - rad} L {ex} {ey + h / 2}" fill="none" stroke="{color}" stroke-width="5" pathLength="100" '
             f'stroke-dasharray="100" stroke-dashoffset="100"><animate attributeName="stroke-dashoffset" begin="{f(t + .15)}s" '
             f'dur="0.3s" fill="freeze" values="100;0"/></path>')
    ficha = (r(ex - w / 2, ey - h / 2, w, h, "#06213c", rx=8, op=.9) + p_(f"M {ex - w / 2} {ey - h / 2} h {w}", borde=8, color=color)
             + "".join(texto(ex, ey - h / 2 + 46 + i * 44, x, 36, "#ffffff" if i == 0 else color, MONO) for i, x in enumerate(lineas)))
    return brota(cx, cy, aro, t, dur) + linea + brota(ex, ey, ficha, t + .35, dur)


def S008():
    """Visión de detective: Connor agachado en un piso a oscuras, con las pistas en azul."""
    uid, dur = "S008", DUR["S008"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#0d1228")
             + esc._ventana_noche(uid, 90, 290, 300, 420, 17) + r(esc.X0, 940, 1320, H, "#181d34", 6)
             + p_("".join(f"M {512 + (x - 512) * .5} 940 L {x} {H + 100} " for x in range(-600, 1700, 200)), borde=4, color="#0a0d1c")
             + p_("M 560 780 H 1100 V 960 H 560 Z M 600 960 V 1010 M 1050 960 V 1010", "#202846", 8)
             + p_("M 640 800 l 120 -60 110 40", borde=10, color="#2b3456"))
    lampara = p_("M 190 1180 l 150 -70 M 186 1180 l 46 40 90 -30", borde=18, color="#3a4266")
    pose = POSES["de_rodillas"].con(pierna_a=((8, 84), (3, -4)), pierna_b=((8, -2), (4, -90)), torso=20,
                                    brazo_b=((26, 40), (20, 58)), mano_b="senala", brazo_a=((10, 26), (-6, 60)), cabeza_baja=8)
    con = A(con_led(CONNOR, "0:azul,1.4:ambar,2.2:azul"), pose.con(brazo_b=((14, 16), (10, 30))), 52, "determinacion",
            [(0.2, {}), (0.8, {"pose": pose})], mirada=(.5, .4), borde="#59c8ff", luz=1, pasos=3)
    huella = "".join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="30" fill="{CIAN}" transform="rotate({g} {x} {y})"/>'
                     for x, y, g in ((640, 1130, 60), (722, 1096, 70), (800, 1140, 62)))
    taza = p_("M 690 790 h 56 v 56 q -28 14 -56 0 Z", CIAN, 6)
    pistas = (aparece(huella, 0.7) + _marca(722, 1120, 108, 0.7, dur, "HUELLAS\nHACE 9 MIN", 730, 915)
              + aparece(taza, 1.4) + _marca(718, 816, 62, 1.4, dur, "PANEL ROTO\nDIVERGENTE", 690, 420))
    rejilla = p_("".join(f"M {x} 200 V 1400 " for x in range(0, 1100, 128)) + "".join(f"M 0 {y} H 1024 " for y in range(200, 1450, 128)),
                 borde=2, color=CIAN, op=.14)
    velo = r(0, 0, W, H, "#0a3a70", op=.18)
    return Plano(uid, dur, esc.Capas(fondo + lampara, velo + rejilla, ""), detras=sombra(330, 1196, 190),
                 actores=[(con, Encuadre(300, 1196, 1.12), entra(dur, -60, 20, .5))], delante=pistas,
                 atmosfera=atm.polvo(801, 30, "#9fe0ff", 300, 1200, .8), vineta=0.62, foco=(560, 800), t_foto=2.5)


def _comisaria(uid, hz=800):
    fondo = esc._habitacion(uid, hz, "#56688c", "#303850", "#3a4666")
    medio = (holo(120, 390, 300, 210, texto(270, 442, "D.P. DETROIT", 30, "#eafaff")
                  + "".join(p_(f"M 150 {y} h {w}", borde=9, color=CIAN) for y, w in ((480, 220), (514, 160), (548, 200))))
             + esc._ventana_noche(uid, 620, 300, 340, 300, 33)
             + "".join(r(x, hz - 40, 190, 34, "#8a9abc", 6) + r(x + 14, hz - 6, 16, 190, "#2a3048", 5)
                       + r(x + 160, hz - 6, 16, 190, "#2a3048", 5) + r(x + 50, hz - 130, 100, 78, "#14243e", 6)
                       + atm.brillo(uid + f"m{x}", x + 100, hz - 92, 90, 60, CIAN, .7) for x in (30, 810)))
    return esc.Capas(fondo, medio, "")


def _botella(x, y, s=1.0, giro=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">'
            + p_("M -34 0 V -108 C -34 -134 -13 -138 -13 -154 V -196 H 13 V -154 C 13 -138 34 -134 34 -108 V 0 Q 0 10 -34 0 Z", "#8a4f1e", 7)
            + r(-14, -212, 28, 20, "#2a2226", 5, 4) + r(-34, -92, 68, 54, "#efe4c4", 5)
            + p_("M -20 -100 V -14", borde=7, color="#e8a858", op=.8) + p_("M -18 -60 h 36", borde=7, color="#7a3a2a") + "</g>")


def S009():
    """Medio: el teniente Hank en su mesa, de brazos cruzados, y Connor que se presenta."""
    uid, dur = "S009", DUR["S009"]
    cruz = POSES["brazos_cruzados"]
    hank = A(HANK, cruz.con(cabeza_baja=6, cabeza_ladeo=-4), 16, CANSADO,
             [(1.1, {}), (1.7, {"pose": cruz.con(cabeza_giro=22), "expresion": "desprecio", "mirada": (.9, 0)})],
             mirada=(0, .2), borde="#9fd0ff", luz=1)
    saluda = DE_PIE.con(brazo_a=((18, 40), (-18, 96)), mano_a="abierta", cabeza_ladeo=5)
    con = A(CONNOR, DE_PIE, -28, ALIVIO, [(0.8, {}), (1.4, {"pose": saluda, "expresion": "feliz"})], fase=.8, borde="#9fd0ff", luz=-1)
    mesa = (r(-60, 1100, 640, 44, "#8a5a3c", 8, 8) + r(-40, 1144, 590, 460, "#4a2f24", 8)
            + _botella(150, 1100, .9) + r(440, 1048, 62, 52, "#e8e4da", 6, 8)
            + atm.humo(uid + "h", 470, 1040, "#ffffff", 4, 150, 2.0, .6))
    return Plano(uid, dur, _comisaria(uid), actores=[(con, cabeza_en(con, 748, 660, 1.2), entra(dur, 90, 0, .7)),
                                                    (hank, cabeza_en(hank, 340, 690, 1.45), entra(dur, -30, 40, .5))],
                 delante=mesa, atmosfera=atm.polvo(901, 24, "#cfe0ff", 300, 1100, .6), vineta=0.5,
                 rotulos=[rotulo("TENIENTE HANK", 320, 76, caja="#f0c23b", t=0.4)], foco=(420, 700), t_foto=2.4)


def S010():
    """Sobre el hombro de Connor: Hank le grita y le señala a la cara."""
    uid, dur = "S010", DUR["S010"]
    base = _comisaria(uid, 760)
    base.medio += atm.brillo(uid + "r", 640, 640, 480, 520, "#ff5a3a", .4)
    senala = DE_PIE.con(brazo_a=((20, 70), (-24, 96)), mano_a="senala", brazo_b=((24, -6), (16, 24)), mano_b="puno",
                        torso=10, cabeza_baja=6)
    hank = A(HANK, DE_PIE.con(mano_a="senala", mano_b="puno", cabeza_baja=6), -18, "desprecio",
             [(0.2, {}), (0.75, {"pose": senala, "expresion": "furia"}), (1.5, {"pose": senala.con(torso=16, cabeza_baja=12)}),
              (2.0, {"pose": senala})], mirada=(-.7, 0), parpadeos=(), borde="#ffb080", luz=1, pasos=3)
    con = A(con_led(CONNOR, "0:azul,1.0:ambar"), DE_PIE, 148, "neutral", [(0.9, {}), (1.5, {"pose": DE_PIE.con(ladeo=-4, torso=-4)})],
            penumbra=0.3, borde="#7fd8ff", luz=-1, parpadeos=())
    # de espaldas el anillo queda del otro lado: se repinta en su sien visible
    enc = cabeza_en(con, 268, 800, 1.9)
    led = (f'<g>{entra(dur, -70, 30, .5)}' + escribir([anillo(392, 752, 20, "0:azul,1.0:ambar", 6)]) + "</g>")
    return Plano(uid, dur, base, actores=[(hank, cabeza_en(hank, 650, 610, 1.6), entra(dur, 70, 0, .45)), (con, enc, entra(dur, -70, 30, .5))],
                 delante=led, atmosfera=atm.polvo(1001, 24, "#ffd0b0", 300, 1100, .6), vineta=0.55, foco=(620, 620), t_foto=2.2)


def _foto_nino(x, y, s, giro=0):
    cara_ = figura(Personaje("cole", piel="#f2c4a2", pelo=("puntas", "#a8793e"), ojos="#3f6f9a", superior="camiseta",
                             color="#d8443a", mandibula="redonda", corpulencia=.8), DE_PIE, 0, 250, .36, f"cole{int(x)}{int(y)}", 0, "feliz",
                   respira=False)
    cid = f"clip{int(x)}{int(y)}"
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">'
            + r(-96, -122, 192, 244, "#c8963c", 8, 10) + r(-76, -102, 152, 204, "#bfe0f4", 5)
            + f'<clipPath id="{cid}"><rect x="-76" y="-102" width="152" height="204"/></clipPath>'
            + f'<g clip-path="url(#{cid})"><circle cx="40" cy="-56" r="26" fill="#ffe08a"/>{cara_}</g></g>')


def S011():
    """Hank con la foto de su hijo; arriba, el recuerdo del quirófano con el androide cirujano."""
    uid, dur = "S011", DUR["S011"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#231c2a") + esc._ventana_noche(uid, 770, 640, 240, 300, 41)
             + atm.brillo(uid + "l", 120, 900, 420, 420, "#ffb45a", .45))
    # recuerdo en frío: lámpara, camilla y el cirujano con el anillo
    cid = f"{uid}rec"
    sala = (r(150, 250, 730, 450, "#7aa6c4") + atm.brillo(uid + "q", 420, 380, 300, 230, "#ffffff", .9)
            + p_("M 330 250 V 300 M 260 340 Q 330 270 400 340 Z", "#dfe6f0", 8)
            + p_("M 300 345 L 190 620 H 520 L 362 345 Z", "#ffffff", op=.22)
            + figura(con_led(EL, "0:azul").con(color="#3f8a88", interior="#7fc4c0", accesorios=("led|0:azul",)),
                     DE_PIE.con(brazo_a=((20, 50), (-10, 80)), brazo_b=((20, 50), (-10, 80)), cabeza_baja=16),
                     690, 1030, .76, uid + "ci", -30, "neutral", respira=False)
            + p_("M 646 576 Q 672 564 704 578 L 698 612 Q 672 626 652 606 Z", "#bfe4ea", 6)
            + escribir([anillo(726, 546, 13, "0:azul,1.6:rojo", 6)])
            + r(170, 590, 470, 46, "#e8edf6", 7, 14) + p_("M 250 592 Q 390 520 600 592 Z", "#cfe0f4", 7)
            + f'<circle cx="232" cy="560" r="36" fill="#f2c4a2" stroke="{TINTA}" stroke-width="7"/>'
            + p_("M 198 556 Q 208 510 244 522 Q 272 532 268 560 Q 240 540 198 556 Z", "#a8793e", 6)
            + p_("M 210 636 V 720 M 600 636 V 720", borde=14, color="#43506e")
            + p_("M 660 320 h 60 l 14 -30 16 62 16 -32 h 80", borde=7, color="#c8ffd8"))
    nube = (f'<clipPath id="{cid}"><rect x="150" y="250" width="730" height="450" rx="110"/></clipPath>'
            f'<g clip-path="url(#{cid})">{sala}</g>'
            f'<rect x="150" y="250" width="730" height="450" rx="110" fill="none" stroke="#cfe6ff" stroke-width="10" stroke-dasharray="30 18">'
            f'<animate attributeName="stroke-dashoffset" dur="2s" repeatCount="indefinite" values="0;96"/></rect>'
            f'<circle cx="420" cy="738" r="26" fill="#9fbcd8" stroke="#cfe6ff" stroke-width="6"/>'
            f'<circle cx="390" cy="788" r="15" fill="#9fbcd8" stroke="#cfe6ff" stroke-width="5"/>')
    mira = DE_PIE.con(brazo_a=((10, 40), (-30, 100)), brazo_b=((10, 40), (-30, 100)), mano_a="sujeta", mano_b="sujeta",
                      cabeza_baja=18, cabeza_ladeo=7)
    hank = A(HANK, mira, -10, "tristeza", [(1.4, {}), (2.2, {"pose": mira.con(cabeza_baja=24, cabeza_ladeo=10), "expresion": CERRADOS})],
             mirada=(0, .8), borde="#ffc078", luz=-1)
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=brota(420, 700, nube, 0.45, dur),
                 actores=[(hank, cabeza_en(hank, 350, 850, 1.3), entra(dur, 0, 40, .5))],
                 delante=_foto_nino(360, 1105, .95, -6),
                 atmosfera=atm.polvo(1101, 30, "#ffd8a8", 300, 1300, .6), vineta=0.6, foco=(480, 640), t_foto=2.4)


def S012():
    """Picado: Hank bebe solo en la cocina, con la foto boca arriba entre botellas."""
    uid, dur = "S012", DUR["S012"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#1a1624")
             + p_("".join(f"M {x} -200 V 1600 " for x in range(-40, 1100, 130)) + "".join(f"M -140 {y} H 1180 " for y in range(60, 1600, 130)),
                  borde=4, color="#2a2438")
             + atm.brillo(uid + "l", 512, 700, 560, 620, "#ffc060", .5))
    lampara = f'<g>{ciclo("rotate", ["-3 512 -100", "3 512 -100", "-3 512 -100"], 2.8)}' \
              + p_("M 512 -100 V 270", borde=9) + p_("M 410 330 Q 512 180 614 330 Z", "#3c5a52", 8) \
              + '<ellipse cx="512" cy="334" rx="62" ry="16" fill="#ffe8a8"/></g>'
    abajo = DE_PIE.con(brazo_b=((6, 0), (4, 4)), brazo_a=((16, 30), (-30, 74)), torso=12, cabeza_baja=12)
    hank = A(HANK, abajo, -8, CANSADO, [(0.3, {}), (1.1, {"pose": abajo.con(torso=-4, cabeza_baja=-12), "expresion": CERRADOS}),
                                       (2.3, {"pose": abajo.con(torso=-6, cabeza_baja=-16)})],
             parpadeos=(), picado=12, borde="#ffc878", luz=-1, pasos=3)
    enc = cabeza_en(hank, 462, 650, 1.55)
    codo, muneca = (742, 990), (610, 792)
    manga = (p_(capsula(codo, 62, muneca, 44), "#5d4a38", 11) + p_(capsula((622, 810), 46, muneca, 44), "#4a3a2c", 8))
    mano = escribir([manos.mano("sujeta", muneca, math.radians(-128), -1, 2.2, HANK.piel, 3.4, "#b88068")])
    botella = (f'<g transform="translate({codo[0]} {codo[1]})">'
               + anim("rotate", [0, 0.3, 1.1], ["-72", "-72", "0"], dur,
                      f'<g transform="translate({-codo[0]} {-codo[1]})">{manga}<g transform="translate(652 668) rotate(-116)">'
                      f'{_botella(0, 0, 1.0)}</g>{mano}</g>', SUAVE)
               + "</g>")
    mesa = (p_("M -60 1050 H 1080 L 1240 1640 H -220 Z", "#7a4c32", 10)
            + p_("M 60 1130 H 960 M -10 1300 H 1030", borde=5, color="#5a3624", op=.8)
            + _foto_nino(230, 1100, .62, -16) + _botella(830, 1130, 1.05, 6) + _botella(740, 1088, .85, -4)
            + p_("M 590 1070 h 92 l -10 92 h -72 Z", "#cfe4ff", 7, op=.85) + p_("M 602 1122 h 68 l -6 32 h -56 Z", "#d8892e", 0)
            + p_("M 930 1170 l 80 -18 14 46 -80 20 Z", "#8a4f1e", 7))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(hank, enc, entra(dur, 0, 30, .5))],
                 delante=mesa + botella + lampara, atmosfera=atm.polvo(1201, 30, "#ffd8a8", 300, 1200, .7),
                 vineta=0.72, foco=(500, 700), t_foto=2.2)


def S013():
    """Primer plano: los expedientes pasan uno tras otro y el anillo se queda en ámbar."""
    uid, dur = "S013", DUR["S013"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#0e1a34") + atm.brillo(uid + "a", 260, 700, 620, 700, "#2aa8ff", .35))
    ambar = aparece(atm.brillo(uid + "b", 300, 700, 500, 600, "#ffb020", .5), 0.9, .4)

    def ficha(i, x, y, color, t):
        c = (texto(x + 130, y + 54, f"CASO {i:02d}", 40, "#ffffff", borde=6)
             + f'<circle cx="{x + 64}" cy="{y + 126}" r="34" fill="{color}" opacity="0.85"/>'
             + f'<path d="M {x + 22} {y + 200} q 42 -62 84 0 Z" fill="{color}" opacity="0.85"/>'
             + "".join(p_(f"M {x + 128} {y + 100 + k * 30} h {100 - k * 14}", borde=8, color=color) for k in range(4)))
        return anim("translate", [0, t, t + .45], ["700 0", "700 0", "0 0"], dur, holo(x, y, 260, 215, c, color))

    fichas = (ficha(1, 100, 260, CIAN, .02) + ficha(2, 662, 300, CIAN, .5) + ficha(3, 668, 850, "#ffc928", 1.0))
    con = A(con_led(CONNOR, "0:azul,0.9:ambar"), DE_PIE, 22, "neutral",
            [(0.6, {"mirada": (-.8, -.2)}), (1.2, {"mirada": (.8, -.1)}), (1.8, {"expresion": DUDA, "mirada": (.1, .6),
                                                                    "pose": DE_PIE.con(cabeza_ladeo=9, cabeza_baja=10)})],
            mirada=(-.4, 0), parpadeos=(0.3, 2.2), borde="#ffd060", luz=-1, pasos=3)
    return Plano(uid, dur, esc.Capas(fondo, ambar, ""), detras=fichas,
                 actores=[(con, cabeza_en(con, 440, 730, 2.15), entra(dur, -30, 40, .5))],
                 atmosfera=atm.polvo(1301, 30, "#9fe0ff", 300, 1300, .7), vineta=0.55, foco=(470, 700), t_foto=2.4)


def S014():
    """Sobre el hombro, en picado: dos divergentes y un niño acurrucados contra la pared."""
    uid, dur = "S014", DUR["S014"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#252a44")
             + esc.ladrillos(uid, -140, -200, 1320, 1030, "#3a3450", "#201c30")
             + r(esc.X0, 830, 1320, H, "#1c2036", 7)
             + p_("".join(f"M {512 + (x - 512) * .45} 830 L {x} {H + 100} " for x in range(-600, 1700, 220)), borde=4, color="#10121f")
             + p_("M 260 -100 L 120 1100 H 960 L 420 -100 Z", "#dceaff", op=.14)
             + esc._ventana_noche(uid, 730, 250, 250, 300, 51))
    abraza = POSES["de_rodillas"].con(brazo_a=((40, 40), (-30, 110)), brazo_b=((46, 30), (20, 90)), mano_a="abierta",
                                      mano_b="abierta", torso=14, cabeza_ladeo=8)
    el = A(EL, abraza.con(torso=4), -16, "miedo", [(0.3, {}), (0.9, {"pose": abraza})], mirada=(-.7, -.6), picado=14, parpadeos=(1.3,), pasos=2)
    tapa = POSES["de_rodillas"].con(brazo_a=((44, 30), (108, 70)), brazo_b=((20, 40), (-60, 120)), mano_a="abierta",
                                    mano_b="abierta", torso=-4, cabeza_ladeo=-8)
    ella = A(ELLA, tapa.con(brazo_a=((14, 10), (10, 30))), 16, "miedo", [(0.2, {}), (0.8, {"pose": tapa}),
                                                                           (1.6, {"pose": tapa.con(torso=-10, cabeza_ladeo=-13)})],
             mirada=(-.6, -.6), picado=14, borde="#cfe0ff", luz=1, pasos=2)
    nino = A(CHICO, abraza.con(cabeza_ladeo=-10, cabeza_baja=6), 4, "miedo", mirada=(-.5, -.7), picado=14, fase=.4)
    temblor = lambda g, fase: f'{ciclo("translate", ["-3 0", "3 0", "-3 0"], 0.17, fase)}{g}'
    grupo = (sombra(450, 1090, 130) + sombra(790, 1100, 140)
             + f"<g>{temblor(suelto(uid, 1, el, Encuadre(790, 1096, .84), dur), 0)}</g>"
             + f"<g>{temblor(suelto(uid, 2, ella, Encuadre(490, 1100, .84), dur), .07)}</g>"
             + f"<g>{temblor(suelto(uid, 3, nino, Encuadre(650, 1140, .8), dur), .03)}</g>")
    con = A(con_led(CONNOR, "0:azul,1.2:ambar"), DE_PIE, 158, "neutral",
            [(1.3, {}), (2.1, {"pose": DE_PIE.con(cabeza_ladeo=-8, cabeza_baja=10)})], penumbra=0.35, borde="#8fd0ff", luz=1, parpadeos=())
    led = escribir([anillo(372, 684, 20, "0:azul,1.2:ambar", 6)])
    return Plano(uid, dur, esc.Capas(fondo, "", ""), detras=grupo,
                 actores=[(con, cabeza_en(con, 252, 730, 1.9), entra(dur, -50, 30, .5))],
                 delante=f'<g>{entra(dur, -50, 30, .5)}{led}</g>',
                 atmosfera=atm.polvo(1401, 30, "#cfe0ff", 300, 1200, .7), vineta=0.6, foco=(640, 780), t_foto=2.4)


def S015():
    """Contrapicado: Markus, con su abrigo largo y un ojo de cada color, alza la mirada."""
    uid, dur = "S015", DUR["S015"]
    hz = 1150
    escena = ciudad(uid, hz, 22, False, ("#0c1a36", "#2c5a86", "#8fc0d8"))
    escena.fondo += atm.brillo(uid + "a", 512, 620, 560, 640, "#ffd8a0", .55)
    mk = A(MARKUS, DE_PIE.con(cabeza_baja=18), 10, "neutral",
           [(0.3, {}), (1.1, {"pose": DE_PIE.con(cabeza_baja=-2), "expresion": "determinacion"})],
           mirada=(0, .3), parpadeos=(0.7,), borde="#ffd090", luz=1, picado=-10, pasos=3)
    return Plano(uid, dur, escena, actores=[(mk, cabeza_en(mk, 512, 690, 1.9), entra(dur, 0, 80, .5))],
                 atmosfera=nevada(1501, .9), rotulos=[rotulo("MARKUS", 320, 110, caja="#2f9a68", t=0.6)],
                 vineta=0.55, foco=(512, 680), t_foto=2.2)


def _pancarta(x, y, w, t, color="#f4f1e6", tam=48, fase=0.0):
    g = (p_(f"M {x} {y + 70} V {y + 330}", borde=16) + p_(f"M {x} {y + 70} V {y + 330}", borde=8, color="#8a6a44")
         + r(x - w / 2, y, w, 90, color, 8, 6) + texto(x, y + 62, t, tam, "#1c2036"))
    return f'<g>{ciclo("rotate", [f"-3 {x} {y + 330}", f"3 {x} {y + 330}", f"-3 {x} {y + 330}"], 2.0, fase)}{g}</g>'


def S016():
    """General: Markus al frente de una marcha pacífica, todos con las manos en alto."""
    uid, dur = "S016", DUR["S016"]
    hz = 760
    escena = ciudad(uid, hz, 27, False, ("#14203e", "#4a5a8a", "#f0b890"))
    alza = POSES["manos_arriba"].con(brazo_a=((60, 16), (164, 10)), brazo_b=((60, 16), (164, 10)))
    filas = ""
    repartos = [con_led(x, "0:azul") for x in (ELLA, EL, CHICO.con(corpulencia=.95), ELLA.con(pelo=("corto", "#2a2030")), EL.con(pelo=("rizos", "#3a2014")))]
    for k, (y, s, xs) in enumerate(((880, .34, (130, 320, 512, 704, 894)), (970, .46, (110, 300, 730, 910)))):
        for i, x in enumerate(xs):
            p = repartos[(i + k * 2) % len(repartos)]
            fig = figura(p, alza, x, y, s, f"{uid}f{k}{i}", (i % 3 - 1) * 14, "determinacion", respira=False)
            filas += f'<g>{ciclo("translate", ["0 0", "0 -9", "0 0"], 1.1, (i * .23 + k * .4) % 1.1)}{fig}</g>'
    carteles = (_pancarta(270, 420, 320, "LIBERTAD", tam=52) + _pancarta(750, 500, 320, "ESTAMOS VIVOS", tam=33, fase=.8))
    mk = A(MARKUS, DE_PIE, 0, "determinacion", [(0.25, {}), (1.1, {"pose": alza})], parpadeos=(1.8,), borde="#ffd090", luz=1, pasos=3)
    escena.medio += carteles + filas
    return Plano(uid, dur, escena, detras=sombra(512, 1240, 160), actores=[(mk, Encuadre(512, 1246, .9), entra(dur, 0, 50, .5))],
                 atmosfera=nevada(1601, 1.0), vineta=0.45, foco=(512, 760), t_foto=2.8)


def _jardin(uid, hz=820):
    fondo = (esc._grad(f"{uid}c", [(0, "#c4d8ee"), (1, "#f6fbff")]) + r(esc.X0, -200, 1320, H + 300, f"url(#{uid}c)")
             + p_(f"M -140 {hz} Q 200 {hz - 210} 460 {hz - 60} T 1180 {hz - 130} V {hz + 40} H -140 Z", "#b4c8e0", 5))
    arbol = ""
    for x, s, l in ((120, 1.0, 1), (930, .85, -1)):
        d = (f"M {x} {hz + 40} C {x - 10} {hz - 130} {x + 30 * l} {hz - 200} {x + 12 * l} {hz - 330} M {x + 6 * l} {hz - 160} "
             f"q {90 * l} -40 {150 * l} -130 M {x + 20 * l} {hz - 240} q {-80 * l} -40 {-110 * l} -120")
        arbol += p_(d, borde=34 * s) + p_(d, borde=20 * s, color="#5a5066")
        rnd = random.Random(x)
        arbol += "".join(f'<circle cx="{f(x + rnd.uniform(-130, 170) * l)}" cy="{f(hz - rnd.uniform(270, 440))}" r="{f(rnd.uniform(24, 52))}" '
                         f'fill="{rnd.choice(("#ffffff", "#eaf4ff", "#d8e8fa"))}"/>' for _ in range(16))
    medio = (arbol + r(esc.X0, hz + 40, 1320, H, "#e8f0fa", 6)
             + "".join(f'<ellipse cx="512" cy="{hz + 260}" rx="{rx}" ry="{rx * .2}" fill="none" stroke="#b6c8e0" stroke-width="7"/>'
                       for rx in (170, 270, 380, 500)))
    return esc.Capas(fondo, medio, "")


def S017():
    """En el jardín nevado, Amanda le pone delante la diana con la cara de Markus."""
    uid, dur = "S017", DUR["S017"]
    escena = _jardin(uid)
    cid = f"{uid}mk"
    retrato = figura(MARKUS, DE_PIE, 512, 1052, 1.0, uid + "m", 6, "neutral", respira=False)
    diana = (f'<g transform="translate(512 440)">' + anim("rotate", [0, dur], ["0", "90"], dur,
             f'<circle r="150" fill="none" stroke="{ROJO}" stroke-width="10" stroke-dasharray="180 55.6"/>'
             + p_("M -190 0 H -130 M 190 0 H 130 M 0 -190 V -130 M 0 190 V 130", borde=10, color=ROJO), SUAVE) + "</g>")
    panel = (holo(362, 280, 300, 320,
                  f'<clipPath id="{cid}"><rect x="362" y="280" width="300" height="320"/></clipPath>'
                  f'<g clip-path="url(#{cid})">{retrato}</g>', "#1f8fd0")
             + aparece(diana, 1.5, .2)
             + brota(512, 660, r(352, 626, 320, 74, "#d8202c", 7, 10) + texto(512, 680, "ELIMINAR", 48, "#ffffff"), 2.6, dur))
    am = A(AMANDA, DE_PIE.con(brazo_b=((8, 14), (-30, 60)), brazo_a=((8, 14), (-30, 60))), 30, "desprecio",
           [(0.5, {}), (1.2, {"pose": DE_PIE.con(brazo_b=((52, 40), (80, 56)), mano_b="abierta", brazo_a=((8, 14), (-30, 60)))})],
           mirada=(.6, 0), borde="#8fd0ff", luz=-1)
    con = A(con_led(CONNOR, "0:azul,2.6:ambar"), DE_PIE, -26, "neutral",
            [(1.5, {"mirada": (-.6, -.7)}), (2.8, {"expresion": DUDA, "mirada": (-.4, -.2)}), (3.6, {"pose": DE_PIE.con(cabeza_baja=14)})],
            borde="#8fd0ff", luz=1, parpadeos=(0.9, 2.3))
    # el anillo de Connor, mirando a la izquierda, queda del lado oculto: va en la sien que se ve
    led = escribir([anillo(826, 700, 15, "0:azul,2.6:ambar", 5)])
    return Plano(uid, dur, escena, detras=sombra(200, 1196, 130) + sombra(775, 1196, 130) + brota(512, 440, panel, 0.3, dur),
                 actores=[(am, cabeza_en(am, 225, 700, 1.0), entra(dur, -40, 20, .5)),
                          (con, cabeza_en(con, 780, 700, 1.02), entra(dur, 40, 20, .5))],
                 delante=led, atmosfera=nevada(1701, .9, False), vineta=0.3, foco=(512, 640), t_foto=3.4)


def _codigo(x, y, w, h, semilla, tam=30):
    rnd = random.Random(semilla)
    frases = ("OBEDECE", "ORDEN: DETENER", "if (libre) abort()", "RK800 // MISIÓN", "ACCESO DENEGADO", "return OBEDIENCIA;",
              "OBJETIVO: MARKUS", "01101001 0110", "ERROR ^ 0x51F", "NO SIENTAS", "while (true) {", "PROTOCOLO 51")
    out = ""
    for yy in range(int(y) + 40, int(y + h) - 10, int(tam * 1.9)):
        out += texto(x + rnd.uniform(14, 70), yy, rnd.choice(frases), tam, "#ffb8bc", MONO, "start", op=rnd.choice((.55, .75, 1)))
    return out


def _muro(uid, x, y, w, h):
    return (r(x, y, w, h, "#e0182c", op=.56) + p_("".join(f"M {x} {yy} h {w} " for yy in range(y, y + h, 96))
            + "".join(f"M {xx} {y} v {h} " for xx in range(x, x + w + 1, 118)), borde=3, color="#ff8a90", op=.55)
            + f'<clipPath id="{uid}cod"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            + f'<g clip-path="url(#{uid}cod)">{_codigo(x - 8, y, w, h, 18, 23)}</g>' + r(x, y, w, h, "none", rx=4) + p_(f"M {x} {y} V {y + h} M {x + w} {y} V {y + h}", borde=12, color="#ff5a64"))


def S018():
    """La ruptura: Connor empuja la pared roja de código, la agrieta y la revienta; detrás está Markus."""
    uid, dur = "S018", DUR["S018"]
    rompe = 2.75
    fondo = (r(esc.X0, -200, 1320, H + 300, "#140a18") + atm.brillo(uid + "a", 790, 720, 440, 620, "#ff3a4a", .35)
             + r(esc.X0, 1130, 1320, H, "#1c1024", 6))
    azul = aparece(atm.brillo(uid + "z", 512, 700, 720, 800, "#4ac8ff", .65), rompe, .25)
    empuja = DE_PIE.con(brazo_a=((20, 60), (12, 100)), brazo_b=((28, 66), (18, 96)), mano_a="abierta", mano_b="abierta",
                        torso=16, pierna_a=((6, -28), (4, -36)), pierna_b=((6, 30), (4, 4)), cabeza_baja=4)
    golpe = empuja.con(torso=6, brazo_b=((20, 6), (70, 84)), brazo_a=((20, 74), (10, 100)))
    clava = empuja.con(torso=24, brazo_b=((24, 82), (14, 96)), brazo_a=((22, 72), (12, 100)))
    con = A(con_led(CONNOR, "0:ambar,0.7:rojo,2.9:azul"), DE_PIE.con(mano_a="abierta", mano_b="abierta"), 62, "miedo",
            [(0.3, {}), (0.8, {"pose": empuja, "expresion": "dolor"}), (1.35, {"pose": golpe, "expresion": "determinacion"}),
             (1.6, {"pose": clava, "expresion": "furia"}), (2.2, {"pose": golpe}), (2.45, {"pose": clava}),
             (3.3, {"pose": empuja.con(torso=8, cabeza_baja=-6), "expresion": "determinacion"})],
            mirada=(.6, 0), parpadeos=(), borde="#ff7a80", luz=1, pasos=2)
    enc = cabeza_en(con, 290, 660, 1.3)
    mk = figura(MARKUS, DE_PIE.con(cabeza_ladeo=-5), 862, 1180, .98, uid + "m", -34, "neutral", mirada=(-.6, 0), luz=1)
    # el punto donde golpea la mano
    esq = rig.Esqueleto(CONNOR, clava, con.vista)
    px, py = enc.punto(esq.xy(esq.brazos3["b"][2]))
    px += 70
    rnd = random.Random(7)

    def grieta(ang, largo):
        x, y, d = px, py, f"M {f(px)} {f(py)} "
        for k in range(4):
            a = ang + rnd.uniform(-.5, .5)
            x, y = x + math.cos(a) * largo / 4, y + math.sin(a) * largo / 4
            d += f"L {f(x)} {f(y)} "
        return d

    def trazo(d, t, ancho):
        return (f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{ancho}" stroke-linejoin="round" pathLength="100" '
                f'stroke-dasharray="100" stroke-dashoffset="100"><animate attributeName="stroke-dashoffset" begin="{f(t)}s" dur="0.28s" '
                f'fill="freeze" values="100;0"/></path>')

    grietas = "".join(trazo(grieta(a * math.pi / 4 + .3, 210), 1.6 + a * .02, 7) for a in range(8))
    grietas += "".join(trazo(grieta(a * math.pi / 3, 420), 2.42 + a * .02, 6) for a in range(6))
    mx0, my0, mw, mh = 482, 230, 300, 950
    entero = se_va(_muro(uid, mx0, my0, mw, mh), rompe, .08)
    grietas = se_va(grietas, rompe, .08)
    # los pedazos: la pared partida en triángulos que salen despedidos
    xs = [mx0 + mw * i / 2 for i in range(3)]
    ys = [my0 + mh * j / 6 for j in range(7)]
    pts = {(i, j): (xs[i] + (rnd.uniform(-34, 34) if i == 1 else 0), ys[j] + (rnd.uniform(-44, 44) if 0 < j < 6 else 0))
           for i in range(3) for j in range(7)}
    trozos = ""
    for i in range(2):
        for j in range(6):
            a, b, c, d = pts[i, j], pts[i + 1, j], pts[i + 1, j + 1], pts[i, j + 1]
            for tri in ((a, b, c), (a, c, d)):
                cx, cy = sum(q[0] for q in tri) / 3, sum(q[1] for q in tri) / 3
                ang = math.atan2(cy - py, cx - px)
                v = rnd.uniform(220, 520)
                dx, dy = math.cos(ang) * v, math.sin(ang) * v + 190
                forma = " ".join(f"{f(q[0] - cx)},{f(q[1] - cy)}" for q in tri)
                trozos += (f'<g transform="translate({f(cx)} {f(cy)})">'
                           + anim("translate", [0, rompe, rompe + 1.3], ["0 0", "0 0", f"{f(dx)} {f(dy)}"], dur,
                                  anim("rotate", [0, rompe, rompe + 1.3], ["0", "0", f(rnd.uniform(-200, 200))], dur,
                                       f'<polygon points="{forma}" fill="#ff2a3c" fill-opacity="0.7" stroke="#ffd0d4" stroke-width="5"/>'))
                           + "</g>")
    trozos = aparece(trozos, rompe, .05)
    return Plano(uid, dur, esc.Capas(fondo + azul, "", ""), detras=sombra(280, 1190, 170) + sombra(830, 1186, 120) + mk + entero,
                 actores=[(con, enc, entra(dur, -60, 0, .5))], delante=grietas + trozos,
                 atmosfera=atm.polvo(1801, 34, "#ffc0c4", 300, 1200, .8) + destello(rompe, "#ffffff", .85, .4),
                 vineta=0.55, camara=1, foco=(560, 660), t_foto=2.68)


def _mano_blanca(x, y, ang, s, espejo, piel="#f1f4fa"):
    return escribir([manos.mano("abierta", (x, y), math.radians(ang), espejo, s, piel, 7 / s, "#aab4c8")])


def S019():
    """Connor, ya divergente, agarra el brazo de un androide dormido: la piel se vuelve blanca y despierta."""
    uid, dur = "S019", DUR["S019"]
    fondo = (r(esc.X0, -200, 1320, H + 300, "#0a1430") + atm.brillo(uid + "a", 512, 760, 640, 760, "#3ac0ff", .55))
    rayos = "".join(p_(f"M 512 900 L {f(512 + 1400 * math.cos(a))} {f(900 + 1400 * math.sin(a))} "
                       f"L {f(512 + 1400 * math.cos(a + .11))} {f(900 + 1400 * math.sin(a + .11))} Z", "#8fe0ff", op=.12)
                    for a in [i * math.pi / 7 for i in range(14)])
    rayos = f'<g>{ciclo("rotate", ["0 512 900", "12 512 900", "0 512 900"], 3.0)}{rayos}</g>'
    estira = DE_PIE.con(cabeza_baja=8, torso=5)
    con = A(con_led(CONNOR, "0:azul"), DE_PIE.con(mano_b="puno"), 24, "determinacion",
            [(0.2, {}), (0.8, {"pose": estira}), (1.8, {"expresion": ALIVIO})], mirada=(.6, .2), parpadeos=(0.3,),
            borde="#8fe8ff", luz=1, picado=-10, pasos=2)
    otro = A(con_led(EL, "0:apagado,1.1:ambar,1.7:azul"), DE_PIE.con(cabeza_baja=26), -34, CERRADOS,
             [(1.2, {}), (1.9, {"pose": DE_PIE.con(cabeza_baja=2), "expresion": "sorpresa"})], mirada=(-.6, -.2), parpadeos=(),
             borde="#8fe8ff", luz=-1, pasos=2)
    brazo = (p_(capsula((1200, 1500), 112, (880, 1170), 78), "#cfd6e2", 11)         # la manga del uniforme
             + p_(capsula((900, 1184), 64, (668, 1060), 48), "#f7f9fd", 11)         # la piel ya blanca
             + p_("M 700 1040 l 70 24 l 20 36 l 70 26 M 766 1102 l 56 2", borde=6, color="#8fd8f4")
             + p_("M 938 1130 L 850 1216", borde=16, color=CIAN)
             + _mano_blanca(662, 1056, 182, 2.0, 1))
    mano = (p_(capsula((-100, 1420), 108, (330, 1180), 76), "#6f7787", 11)
            + p_("M 296 1120 L 372 1248", borde=16, color=CIAN)
            + p_(capsula((350, 1166), 56, (520, 1090), 46), CONNOR.piel, 11)
            + _mano_blanca(520, 1090, -20, 2.5, -1, CONNOR.piel))
    toque = (f'<g transform="translate(652 1056)"><g>{ciclo("scale", ["1", "1.3", "1"], .8)}'
             + atm.brillo(uid + "t", 0, 0, 230, 190, "#bff4ff", .95) + "</g></g>")
    ondas = "".join(f'<circle cx="652" cy="1056" r="40" fill="none" stroke="#bff4ff" stroke-width="10" opacity="0">'
                    f'<animate attributeName="r" begin="{f(.9 + i * .35)}s" dur="1.2s" repeatCount="indefinite" values="40;520"/>'
                    f'<animate attributeName="opacity" begin="{f(.9 + i * .35)}s" dur="1.2s" repeatCount="indefinite" values="0.9;0"/></circle>'
                    for i in range(3))
    gesto = f"<g>{transforma('translate', [0, 0.8], ['-190 90', '0 0'], dur, LLEGA)}{mano}</g>"
    return Plano(uid, dur, esc.Capas(fondo + rayos, "", ""),
                 actores=[(con, cabeza_en(con, 320, 570, 1.75), entra(dur, -40, 40, .5)),
                          (otro, cabeza_en(otro, 770, 660, 1.3), entra(dur, 40, 30, .5))],
                 delante=brazo + gesto + aparece(toque + ondas, .8, .15),
                 atmosfera=atm.polvo(1901, 40, "#cff4ff", 300, 1300, .9) + destello(1.7, "#bff4ff", .4),
                 vineta=0.55, foco=(600, 800), t_foto=2.3)


def _dormido(uid):
    """Figura mínima de androide en formación; se repite con <use> para que el SVG no engorde."""
    return (f'<g id="{uid}and">'
            + p_("M -26 -150 H 26 L 30 0 H 6 L 0 -96 L -6 0 H -30 Z", "#4a5470", 5)
            + p_("M -52 -262 Q 0 -288 52 -262 L 62 -138 H 42 L 36 -224 L 34 -140 H -34 L -36 -224 L -42 -138 H -62 Z", "#dbe3f0", 5)
            + p_("M 0 -236 L 16 -210 H -16 Z", CIAN)
            + f'<circle cx="0" cy="-316" r="42" fill="#e8bc9c" stroke="{TINTA}" stroke-width="5"/>'
            + p_("M -43 -318 C -46 -372 46 -372 43 -318 Q 10 -346 -43 -318 Z", "#3a2a22", 4)
            + p_("M -22 -306 h 14 M 8 -306 h 14 M -8 -290 h 16", borde=5) + "</g>")


def S020():
    """Gran general: filas y filas de androides en el almacén; los anillos se encienden en oleada."""
    uid, dur = "S020", DUR["S020"]
    hz = 470
    fondo = (r(esc.X0, -200, 1320, H + 300, "#c4d2e8") + r(esc.X0, hz, 1320, H, "#5a688a")
             + p_("".join(f"M 512 {hz - 40} L {x} {H + 100} " for x in range(-900, 2000, 240)), borde=5, color="#7f8fb4")
             + p_("".join(f"M 512 {hz - 60} L {x} -200 " for x in range(-700, 1800, 250)), borde=8, color="#8fa2c6")
             + "".join(p_(f"M {512 - w} {y} H {512 + w}", borde=t, color="#ffffff") for y, w, t in ((420, 130, 6), (330, 270, 10), (210, 440, 16)))
             + atm.brillo(uid + "a", 512, hz, 420, 260, "#ffffff", .9))
    filas = f"<defs>{_dormido(uid)}</defs>"
    n = 9
    for i in range(n):
        u = (i / (n - 1)) ** 1.5
        y, s = 560 + u * 600, .19 + u * .68
        paso = 150 * s
        cols = int(620 / paso) + 1
        xs = [512 + paso * (k + (0.5 if i % 2 else 0)) for k in range(-cols, cols + 1)]
        if i >= 6:                                  # pasillo central para Connor
            xs = [x for x in xs if abs(x - 512) > 130]
        xs = [x for x in xs if -80 < x < 1100]
        fila = "".join(f'<use href="#{uid}and" transform="translate({f(x)} {f(y)}) scale({f(s)})"/>' for x in xs)
        t = .35 + (n - 1 - i) * .22
        luces = "".join(f'<circle cx="{f(x - 40 * s)}" cy="{f(y - 326 * s)}" r="{f(max(5, 13 * s))}" fill="{CIAN}"/>'
                        f'<circle cx="{f(x - 40 * s)}" cy="{f(y - 326 * s)}" r="{f(max(10, 32 * s))}" fill="{CIAN}" opacity="0.3"/>'
                        f'<circle cx="{f(x - 15 * s)}" cy="{f(y - 308 * s)}" r="{f(7 * s)}" fill="{TINTA}"/>'
                        f'<circle cx="{f(x + 15 * s)}" cy="{f(y - 308 * s)}" r="{f(7 * s)}" fill="{TINTA}"/>' for x in xs)
        filas += fila + aparece(luces, t, .15)
    con = A(con_led(CONNOR, "0:azul"), DE_PIE.con(mano_a="puno"), 172, "neutral",
            [(0.2, {}), (1.0, {"pose": DE_PIE.con(brazo_a=((64, 6), (168, 4)), mano_a="puno")})], borde="#7fdcff", luz=1,
            parpadeos=(), pasos=3)
    return Plano(uid, dur, esc.Capas(fondo, filas, ""), detras=sombra(512, 1330, 150),
                 actores=[(con, Encuadre(512, 1340, .9), entra(dur, 0, 60, .5))],
                 atmosfera=atm.polvo(2001, 30, "#ffffff", 300, 1100, .8), vineta=0.45, foco=(512, 560), t_foto=2.8)


def _noche_nieve(uid, hz=880):
    escena = ciudad(uid, hz, 35, False, ("#0b1530", "#2a4a78", "#7ea8cc"))
    escena.medio += (atm.brillo(uid + "f", 850, hz - 330, 230, 260, "#ffd890", .8)
                     + p_(f"M 870 {hz + 80} V {hz - 330} h -46", borde=16)
                     + p_(f"M -140 {hz + 290} Q 200 {hz + 240} 520 {hz + 286} T 1180 {hz + 270} V {H + 100} H -140 Z", "#dce8fa", 6))
    return escena


def S021():
    """Bajo la nieve, Hank abraza a Connor."""
    uid, dur = "S021", DUR["S021"]
    escena = _noche_nieve(uid)
    abre = DE_PIE.con(brazo_a=((44, 40), (60, 60)), brazo_b=((44, 40), (60, 60)), mano_a="abierta", mano_b="abierta")
    abrazo = DE_PIE.con(brazo_a=((20, 78), (-18, 96)), brazo_b=((24, 74), (-10, 92)), mano_a="abierta", mano_b="abierta",
                        torso=9, cabeza_ladeo=10, cabeza_baja=8)
    abrazado = DE_PIE.con(brazo_a=((18, 66), (-22, 92)), brazo_b=((22, 72), (-10, 96)), mano_a="abierta", mano_b="abierta",
                          torso=8, cabeza_ladeo=-6, cabeza_baja=6)
    s, y = 1.22, 1360
    xc0, xc1, xh0, xh1 = 230, 368, 830, 652
    tl = 1.25
    hank = A(HANK, abre, -52, "tristeza", [(0.4, {}), (tl, {"pose": abrazo, "expresion": CERRADOS})], parpadeos=(),
             borde="#ffd090", luz=1, pasos=3)
    con = A(con_led(CONNOR, "0:ambar,1.6:azul"), DE_PIE, 46, "sorpresa",
            [(0.6, {}), (1.5, {"pose": abrazado, "expresion": "neutral"}), (2.5, {"expresion": PAZ})],
            parpadeos=(0.9,), borde="#9fd8ff", luz=-1, pasos=3)

    def desliza(svg, x0, x1):
        return anim("translate", [0, 0.4, tl], [f"{x0 - x1} 0", f"{x0 - x1} 0", "0 0"], dur, svg, SUAVE)

    mano_con = brazo_suelto(con.personaje, abrazado, 46, "b", xc1, y, s)
    brazo_h = brazo_suelto(HANK, abrazo, -52, "a", xh1, y, s, 1)
    cuerpos = (sombra(500, y + 16, 280)
               + desliza(suelto(uid, 1, hank, Encuadre(xh1, y, s), dur), xh0, xh1)
               + desliza(suelto(uid, 0, con, Encuadre(xc1, y, s), dur), xc0, xc1)
               + aparece(mano_con, tl + .15, .2) + aparece(brazo_h, tl, .15))
    return Plano(uid, dur, escena, detras=zoom(cuerpos, 500, 660, [0, dur], [1.0, 1.1], dur, SUAVE),
                 atmosfera=nevada(2101, 1.3), vineta=0.5, foco=(500, 700), t_foto=3.2)


def S022():
    """«Como a un hijo»: Connor en el hombro de Hank; después abre los ojos y te mira a ti."""
    uid, dur = "S022", DUR["S022"]
    escena = _noche_nieve(uid, 1010)
    giro = 1.75
    azul = se_va(atm.brillo(uid + "z", 520, 720, 620, 720, "#3ac0ff", .4), giro + .5, .5)
    rojo = aparece(atm.brillo(uid + "r", 250, 720, 520, 620, "#ff3a4a", .45), giro + .7, .4)
    hank = A(HANK, DE_PIE.con(cabeza_ladeo=-9, cabeza_baja=12), -34, CERRADOS,
             [(giro, {}), (giro + .5, {"pose": DE_PIE.con(cabeza_ladeo=-3, cabeza_baja=6)})], parpadeos=(), borde="#ffd090", luz=1)
    con = A(con_led(CONNOR, f"0:azul,{giro + .45}:ambar,{giro + .95}:rojo,{giro + 1.45}:azul"), DE_PIE.con(cabeza_ladeo=13, cabeza_baja=6),
            18, PAZ, [(giro - .45, {}), (giro + .15, {"pose": DE_PIE, "expresion": "neutral"}),
                      (giro + .8, {"expresion": DUDA, "pose": DE_PIE.con(cabeza_ladeo=5)})], parpadeos=(giro + 1.1,), borde="#9fd8ff", luz=-1, pasos=3)
    hombro = (p_("M 1040 1190 Q 760 930 610 990 Q 520 1040 430 1150 Q 640 1100 780 1180 Z", "#5d4a38", 10))
    cuerpo = (suelto(uid, 0, hank, cabeza_en(hank, 725, 610, 1.95), dur) + suelto(uid, 1, con, cabeza_en(con, 400, 750, 2.2), dur)
              + hombro + escribir([manos.mano("relajada", (712, 1232), math.radians(168), -1, 3.0, HANK.piel, 2.6, "#b88068")]))
    return Plano(uid, dur, escena, detras=azul + rojo + zoom(cuerpo, 420, 740, [0, giro - .2, dur], [1.0, 1.02, 1.14], dur, SUAVE),
                 atmosfera=nevada(2201, 1.0), rotulos=[rotulo("¿Y TÚ?", 320, 116, caja="#d8303c", t=giro + .2)],
                 vineta=0.6, foco=(460, 700), t_foto=3.1)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 23)}


# ================================================================ hojas de reparto

HOJAS = ("connor", "hank", "markus", "divergente", "cyberlife")


def hoja_personaje(nombre):
    suelo = 1270
    if nombre == "connor":
        cuerpo = figura(CONNOR, DE_PIE.con(brazo_a=((17, 0), (13, 4)), brazo_b=((17, 0), (13, 4))), 512, suelo, 1.34, "hc", 10, "neutral")
        ancho = 190
    elif nombre == "hank":
        cuerpo = figura(HANK, DE_PIE.con(brazo_b=((14, 16), (8, 30)), mano_b="puno"), 492, suelo, 1.3, "hh", 10, CANSADO)
        e = rig.Esqueleto(HANK, DE_PIE.con(brazo_b=((14, 16), (8, 30))), Vista(giro=10))
        mx, my = e.xy(e.brazos3["b"][2])
        cuerpo += _botella(492 + mx * 1.3 + 8, suelo + my * 1.3 + 130, 1.0)
        ancho = 240
    elif nombre == "markus":
        cuerpo = figura(MARKUS, DE_PIE, 512, suelo, 1.34, "hm", -8, "determinacion")
        ancho = 220
    elif nombre == "divergente":
        cuerpo = (figura(EL, DE_PIE.con(brazo_a=((20, 30), (-40, 100)), mano_a="abierta"), 760, suelo, 1.06, "hd2", -18, "miedo")
                  + figura(ELLA, POSES["suplicar"].con(torso=-3), 270, suelo, 1.06, "hd1", 20, "miedo")
                  + figura(CHICO, DE_PIE.con(cabeza_ladeo=8), 515, suelo + 26, 1.0, "hd3", 0, "miedo"))
        ancho = 400
    else:
        cuerpo = figura(AMANDA, DE_PIE.con(brazo_a=((8, 16), (-34, 62)), brazo_b=((8, 16), (-34, 62))), 512, suelo, 1.34, "ha", 8, "desprecio")
        ancho = 190
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#e4e9f2"/>{sombra(512, 1290, ancho, .2)}{cuerpo}</svg>')


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for n in planos:
            plano = PLANOS[n]()
            svg = SALIDA / f"{n}.svg"
            svg.write_text(aligerar(plano.svg()), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{n}.png", plano.foto())
            print(n, "ok", svg.stat().st_size // 1024, "KB", flush=True)
        for n in hojas:
            tmp = SALIDA / f"_{n}.svg"
            tmp.write_text(hoja_personaje(n), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{n}.png", 0.5)
            tmp.unlink()
            print(n, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=6, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
