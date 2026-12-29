"""
«Mortal Kombat: la historia de Scorpion»: 20 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/scorpion.py                 # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/scorpion.py S007 hoja       # algo suelto

Salida: data/ilustraciones/mortal_kombat_la_historia_de_scorpion/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: aquí no entra ningún material del juego.
Los ayudantes genéricos (llamas, siluetas, capa, columnas...) son los de `kratos`.
"""
import json
import math
import random
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, suave, lerp, union,  # noqa: E402
                     transforma, ciclo, escribir, LLEGA, ARRANCA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402
from v2.videos import kratos as k  # noqa: E402
from v2.videos.kratos import (anim, aparece, se_va, destello, figura, silueta, tenido,  # noqa: E402
                              llama, chispas, cielo, montes, columna, capa)

RAIZ = AQUI.parents[3]
NOMBRE = "mortal_kombat_la_historia_de_scorpion"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-30" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
AMARILLO = "#f2ae17"
AZUL = "#1f86e0"
NEGRO = "#211d26"
VERDE = "#4dff8a"
ROJO = "#b8262c"
HIELO = "#bfefff"


# ================================================================ reparto

SCORPION = Personaje("scorpion", piel="#c98f68", pelo=("calvo", NEGRO), ojos="#ffffff",
                     superior="ninja", color=NEGRO, interior=AMARILLO, pantalon="#2a2630",
                     zapatos="#17141a", mandibula="cuadrada", corpulencia=1.12,
                     accesorios=("capucha_ninja", "mascara", "ojos_blancos"))
# el mismo hombre en vida: rostro visible, pelo negro recogido y los colores del clan
HANZO = SCORPION.con(nombre="hanzo", pelo=("engominado", "#15111a"), ojos="#3a2418",
                     interior="#d8961c", barba="sombra", accesorios=("mono",))
# vuelto del infierno: la misma cara, sin color y con los ojos ya en blanco
ESPECTRO = HANZO.con(nombre="espectro", piel="#b9c4bd", ojos="#ffffff", barba="",
                     accesorios=("mono", "ojos_blancos"))
SUBZERO = SCORPION.con(nombre="subzero", piel="#e8c3a6", color="#152238", interior=AZUL,
                       ojos="#dff8ff", pantalon="#1b2740", zapatos="#101828", corpulencia=1.14,
                       accesorios=("capucha_ninja", "mascara", "ojos_blancos", "hielo"))
JOVEN = Personaje("subzero_joven", piel="#f0c9a8", pelo=("corto", "#1a1620"), ojos="#2f8fd0",
                  superior="ninja", color="#152238", interior=AZUL, pantalon="#1b2740",
                  zapatos="#101828", mandibula="fina", corpulencia=0.98,
                  accesorios=("cicatriz_ojo", "mascara_bajada"))
QUAN = Personaje("quan_chi", piel="#e9e6ee", pelo=("calvo", "#4a4456"), ojos="#3ddc6a",
                 superior="hechicero", color="#2b2233", interior="#1f6b45", pantalon="#221b2a",
                 zapatos="#141018", mandibula="fina", corpulencia=1.08, barba="perilla",
                 accesorios=("marcas_qc",))
ESPOSA = Personaje("esposa", piel="#f0c6a4", pelo=("melena", "#17121a"), ojos="#3a2418",
                   superior="tunica", color="#c8495a", pantalon="#c8495a", zapatos="#3a2430",
                   mandibula="fina", corpulencia=0.86, accesorios=("pestanas", "mono"))
HIJO = Personaje("hijo", piel="#f0c6a4", pelo=("puntas", "#17121a"), ojos="#3a2418",
                 superior="ninja", color="#4a3428", interior="#d8961c", pantalon="#38281e",
                 zapatos="#1c1410", mandibula="redonda", corpulencia=0.82)
LINKUEI = SUBZERO.con(nombre="linkuei", interior="#3a6a9a", accesorios=("capucha_ninja", "mascara"))


# ---------------------------------------------------------------- rasgos que la librería no trae

_ojo_base = cara._ojo
_accesorios_base = cara._accesorios
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna


def _ojo(lado, psi, e, p, mirada, uid, o, parpadeo):
    """Ojos en blanco, sin pupila, con la misma forma (y ceño) que los demás."""
    if "ojos_blancos" not in p.accesorios:
        return _ojo_base(lado, psi, e, p, mirada, uid, o, parpadeo)
    cx, kk, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(math.sin(psi)))
    cy, rx, ry = -6, 25 * kk, 21
    xi, xo = cx - lado * rx, cx + lado * rx
    cierre = max(0, min(0.8, e.parpado))
    yi = cy - ry * 1.3 + (cierre + e.parpado_ang * 0.6) * 2 * ry
    yo = cy - ry * 1.3 + (cierre - e.parpado_ang * 0.4) * 2 * ry
    yb = cy + ry * 1.2
    d = (f"M {f(xi)} {f(cy)} C {f(xi)} {f(yi)} {f(cx)} {f(yi)} {f(cx)} {f((yi + yo) / 2)} "
         f"C {f(cx)} {f(yo)} {f(xo)} {f(yo)} {f(xo)} {f(cy)} C {f(xo)} {f(yb)} {f(xi)} {f(yb)} {f(xi)} {f(cy)} Z")
    brillo = "#e6fbff" if "hielo" in p.accesorios else "#ffffff"
    halo = "#7fd8ff" if "hielo" in p.accesorios else "#ffe9a0"
    return G(N("path", d=d, fill="none", stroke=halo, stroke_width=o * 3.2, stroke_opacity=0.16 if "hielo" in p.accesorios else 0.35,
               stroke_linejoin="round"),
             N("path", d=d, fill=brillo, stroke=TINTA, stroke_width=o, stroke_linejoin="round"),
             opacity=vis)


def _mascara(p, psi, o, bajada=False):
    s = math.sin(psi)
    sil = cara.silueta(psi, p.mandibula)
    x = lambda i, m=1.04: sil[i][0] * m
    nx = 84 * s
    alto = 92 if bajada else 31
    lado = alto - 6 if bajada else 62
    pts = [(x(4, 1.03), alto), (x(5), lado), (x(6), sil[6][1] + 6), (x(7), sil[7][1] + 8),
           (sil[8][0], sil[8][1] + 10), (x(9), sil[9][1] + 8), (x(10), sil[10][1] + 6), (x(11), lado),
           (x(12, 1.0) * 0.98, alto)]
    d = f"M {f(pts[0][0])} {f(pts[0][1])} " + " ".join(f"L {f(a)} {f(b)}" for a, b in pts[1:])
    d += f" Q {f(nx - 40)} {f(alto + 2)} {f(nx)} {f(alto - (2 if bajada else 10))} Q {f(nx + 40)} {f(alto + 2)} {f(pts[0][0])} {f(pts[0][1])} Z"
    color = p.interior
    rejas = "".join(f"M {f(nx + dx)} {alto + 26} L {f(nx + dx * .8)} {alto + 58} " for dx in (-26, -9, 9, 26))
    return G(N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 1.1, stroke_linejoin="round"),
             N("path", d=f"M {f(x(5) * .96)} 56 Q {f(nx)} {f(alto + 16)} {f(x(11) * .96)} 56", fill="none",
               stroke=oscuro(color, 0.4), stroke_width=o * 0.9, stroke_linecap="round", opacity=0 if bajada else 1),
             N("path", d=rejas, fill="none", stroke=oscuro(color, 0.55), stroke_width=o * 1.2,
               stroke_linecap="round", opacity=0 if bajada else (1 if math.cos(psi) > 0.4 else 0)))


def _capucha(p, psi, o):
    s = math.sin(psi)
    sil = cara.silueta(psi, p.mandibula)
    # a los lados va más holgada para tapar las orejas
    fuera = [(sil[i][0] * (1.17 if i in (12, 3, 4) else 1.09), sil[i][1] * 1.09 - 2)
             for i in (11, 12, 13, 0, 1, 2, 3, 4, 5)]
    cx = 60 * s
    dentro = [(sil[5][0] * .9, 52), (sil[4][0] * .84, -6), (cx + 56, -52), (cx, -48), (cx - 56, -52),
              (sil[12][0] * .84, -6), (sil[11][0] * .9, 52)]
    return G(N("path", d=suave(fuera + dentro, tension=0.55), fill=p.color, stroke=TINTA,
               stroke_width=o * 1.1, stroke_linejoin="round"),
             N("path", d=f"M {f(30 * s - 17)} -116 L {f(30 * s + 17)} -116 L {f(cx + 12)} -54 L {f(cx)} -42 L {f(cx - 12)} -54 Z",
               fill=p.interior, stroke=TINTA, stroke_width=o * .8, stroke_linejoin="round"),
             N("path", d=f"M {f(cx - 56)} -52 Q {f(cx)} -44 {f(cx + 56)} -52", fill="none",
               stroke=p.interior, stroke_width=o * 1.3, stroke_linecap="round"))


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    extra = []
    if "mascara" in ac:
        extra.append(_mascara(p, psi, o))
    if "mascara_bajada" in ac:
        extra.append(_mascara(p, psi, o, True))
    if "capucha_ninja" in ac:
        extra.append(_capucha(p, psi, o))
    if "mono" in ac:
        x = -30 * s
        extra.append(N("path", d=f"M {f(x - 30)} -110 C {f(x - 62)} -176 {f(x + 40)} -196 {f(x + 36)} -140 "
                                 f"C {f(x + 70)} -150 {f(x + 74)} -112 {f(x + 30)} -108 Z",
                       fill=p.pelo[1], stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        extra.append(N("path", d=f"M {f(x - 30)} -116 Q {f(x)} -104 {f(x + 30)} -116", fill="none",
                       stroke=ROJO, stroke_width=o * 2.2, stroke_linecap="round"))
    if "cicatriz_ojo" in ac:
        x, kk, vis = cara._proy(0.43, psi, 85)
        extra.append(N("path", d=f"M {f(x - 8 * kk)} -70 L {f(x + 2 * kk)} -38 M {f(x + 4 * kk)} 24 L {f(x + 14 * kk)} 54",
                       fill="none", stroke="#b0584e", stroke_width=o * 1.4, stroke_linecap="round", opacity=vis))
    if "marcas_qc" in ac:
        negro = "#171320"
        for lado in (-1, 1):
            x, kk, vis = cara._proy(lado * 0.43, psi, 88)
            x0 = x
            extra.append(N("path", d=f"M {f(x0 - 9 * kk)} -106 C {f(x0 + lado * 4 * kk)} -86 {f(x0 - lado * 2)} -72 {f(x0 - lado * 14 * kk)} -54 "
                                     f"C {f(x0 + lado * 16 * kk)} -66 {f(x0 + lado * 20 * kk)} -88 {f(x0 + 13 * kk)} -104 Z",
                           fill=negro, opacity=vis))
            extra.append(N("path", d=f"M {f(x - 6 * kk)} 24 L {f(x + lado * 10 * kk)} 62 L {f(x + 10 * kk)} 26 Z",
                           fill=negro, opacity=vis))
        x, kk, vis = cara._proy(0, psi, 90)
        extra.append(N("path", d=f"M {f(x - 8)} -112 L {f(x + 8)} -112 L {f(x)} -64 Z", fill=negro, opacity=vis))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, kk, vis = cara._proy(lado * 0.43, psi, 85)
            xo = x + lado * 24 * kk
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -20 l {f(lado * 15 * kk)} -7", fill="none",
                           stroke=TINTA, stroke_width=o * .9, stroke_linecap="round", opacity=vis))
    return G(_accesorios_base(p, psi, o), *extra)


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    if p.superior not in ("ninja", "hechicero"):
        return base
    a = p.corpulencia
    g = math.radians(esq.vista.giro)
    frente = 1 if math.cos(g) > -0.2 else 0
    hijos = [base]
    poli = k._poli
    curva = k._curva
    if p.superior == "ninja":
        ac = p.interior
        z = 1 if math.cos(g) >= 0 else -1          # de espaldas, el peto es el de atrás
        for lado in (-1, 1):
            hijos.append(poli(esq, [(lado * 62 * a, 186, 24 * z), (lado * 26 * a, 190, 46 * z),
                                    (lado * 8, 40, 52 * z), (lado * 36 * a, 12, 46 * z)], ac, o))
        hijos.append(poli(esq, [(-30 * a, 4, 50 * z), (30 * a, 4, 50 * z), (38 * a, -112, 52 * z),
                                (0, -138, 54 * z), (-38 * a, -112, 52 * z)], ac, o * 1.1))
        hijos.append(curva(esq, [(0, -14, 56 * z), (0, -108, 58 * z)], oscuro(ac, 0.45), o * 1.4))
        hijos.append(curva(esq, [(-66 * a, 16, 30), (0, 10, 54 * z), (66 * a, 16, 30)], TINTA, 34))
        hijos.append(curva(esq, [(-66 * a, 16, 30), (0, 10, 54 * z), (66 * a, 16, 30)], "#4a4350", 22))
        x, y = k._xy(esq, 0, 10, 60 * z)
        hijos.append(N("circle", cx=x, cy=y, r=17, fill=ac, stroke=TINTA, stroke_width=o, opacity=frente))
    else:
        hijos.append(k._falda(esq, p.color, o, 272, 0.95, False))
        hijos.append(poli(esq, [(-24 * a, 0, 56), (24 * a, 0, 56), (40 * a, -262, 56), (-40 * a, -262, 56)], p.interior, o))
        hijos.append(poli(esq, [(-50 * a, 184, 32), (0, 120, 56), (50 * a, 184, 32), (30 * a, 30, 50),
                                (-30 * a, 30, 50)], p.interior, o))
        hijos.append(curva(esq, [(-40 * a, 182, 44), (0, 126, 58), (40 * a, 182, 44)], "#c9a24a", o * 1.8))
        hijos.append(curva(esq, [(-66 * a, 16, 30), (0, 8, 54), (66 * a, 16, 30)], TINTA, 36))
        hijos.append(curva(esq, [(-66 * a, 16, 30), (0, 8, 54), (66 * a, 16, 30)], "#c9a24a", 22))
        x, y = k._xy(esq, 0, 8, 62)
        hijos.append(N("circle", cx=x, cy=y, r=20, fill=VERDE, stroke=TINTA, stroke_width=o, opacity=frente))
    return G(*hijos)


def _vendas(a, b, ancho, o):
    """Dos correas negras cruzando la protección."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    largo = math.hypot(dx, dy) or 1
    nx, ny = -dy / largo * ancho * .9, dx / largo * ancho * .9
    d = ""
    for t in (0.36, 0.66):
        x, y = lerp(a, b, t)
        d += f"M {f(x - nx)} {f(y - ny)} L {f(x + nx)} {f(y + ny)} "
    return N("path", d=d, fill="none", stroke=TINTA, stroke_width=o * .9, stroke_linecap="round")


def _brazo(esq, n, o, luz):
    p = esq.p
    if p.superior not in ("ninja", "hechicero"):
        return _brazo_base(esq, n, o, luz)
    original = esq.p
    esq.p = p.con(piel="#35303c")                      # guantes
    try:
        base = _brazo_base(esq, n, o, luz)
    finally:
        esq.p = original
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    C, M, Hm = (c[0], c[1]), (m[0], m[1]), (h[0], h[1])
    a, b = lerp(C, M, 0.18), lerp(C, M, 0.82)
    color = p.interior if p.superior == "ninja" else "#c9a24a"
    hijos = [base, union([(a, 20 * anc * c[2], b, 16.5 * anc * m[2])], color, o * .8), _vendas(a, b, 18 * anc * c[2], o)]
    if p.superior == "hechicero":
        x, y = Hm
        lado = -1 if x < esq.xy(esq.cuello3)[0] else 1
        pinchos = "".join(
            f"M {f(x + lado * dx - 14)} {f(y + dy)} L {f(x + lado * (dx + px))} {f(y + dy - py)} L {f(x + lado * dx + 14)} {f(y + dy + 4)} Z "
            for dx, dy, px, py in ((0, -20, 6, 68), (24, -12, 34, 52), (40, 6, 52, 20)))
        hijos.append(N("path", d=pinchos, fill="#d8d4e0", stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        hijos.append(N("ellipse", cx=x + lado * 10, cy=y, rx=54, ry=32, fill="#3a2a46", stroke=TINTA, stroke_width=o * 1.2))
    elif "capucha_ninja" in p.accesorios or "cicatriz_ojo" in p.accesorios:
        hijos.append(union([(Hm, 28 * anc * h[2], lerp(Hm, C, 0.42), 22 * anc * h[2])], color, o * .8))
    return G(*hijos)


def _pierna(esq, n, o, luz):
    p = esq.p
    base = _pierna_base(esq, n, o, luz)
    if p.superior != "ninja":
        return base
    c, rod, t = (esq.proy(q) for q in esq.piernas3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    R, T_ = (rod[0], rod[1]), (t[0], t[1])
    a, b = lerp(R, T_, 0.2), lerp(R, T_, 0.84)
    return G(base, union([(a, 25 * anc * rod[2], b, 20.5 * anc * t[2])], p.interior, o * .9),
             _vendas(a, b, 22 * anc * rod[2], o))


cara._ojo = _ojo
cara._accesorios = _accesorios
rig._torso = _torso
rig._brazo = _brazo
rig._pierna = _pierna


# ================================================================ efectos

def en(svg, x, y, s=1.0):
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{svg}</g>'


def suelto(uid, actor, enc, dur):
    return k._actor_suelto(uid, actor, enc, dur)


def punto(actor, enc, marca, pose=None):
    return enc.punto(rig.Esqueleto(actor.personaje, pose or actor.pose, actor.vista).marca(marca))


def nieve(semilla, n=44):
    return atm.polvo(semilla, n, "#eefaff", 200, 1350, 0.95)


def picos(semilla, x0, x1, base, alto, n=7, op=0.95):
    """Cristales de hielo que nacen del suelo."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        h, w = alto * rnd.uniform(.45, 1), rnd.uniform(34, 62)
        inc = rnd.uniform(-50, 50)
        out += (p_(f"M {x - w} {base} L {x + inc} {base - h} L {x + w} {base} Z", "#8fdcff", 6, op=op)
                + p_(f"M {x - w * .3} {base} L {x + inc} {base - h} L {x + w * .25} {base} Z", "#e4f8ff", 0, op=op))
    return out


def aura_hielo(uid, x, y, rx=300, ry=470):
    return atm.brillo(uid + "hi", x, y, rx, ry, "#6fd6ff", 0.7) + atm.niebla(uid, 7, y + ry * .7, "#bfefff", 0.4, 4, 80)


def llamarada(uid, x, y, s, semilla):
    """Llama grande: como `llama`, pero con la línea del mismo grosor a cualquier tamaño."""
    out = atm.brillo(uid + f"g{semilla}", x, y - 60 * s, 170 * s, 190 * s, "#ff8a2a", 0.6)
    for i, (col, w, h, per, borde) in enumerate((("#d8401a", 150, 210, 0.8, 9), ("#ff8a22", 104, 150, 0.62, 0),
                                                  ("#ffd23f", 56, 84, 0.47, 0))):
        linea = f' stroke="{TINTA}" stroke-width="{f(borde / s)}" stroke-linejoin="round"' if borde else ""
        out += (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>{k._baile(per, semilla * .13 + i * .2)}'
                f'<path d="{k._llama_d(0, 0, w, h, 4, semilla + i)}" fill="{col}"{linea}/></g></g>')
    return out


def estallido(uid, x, y, s, t, semilla=5):
    """Bola de fuego que nace en `t`: llamas, onda y chispas, sin nada más."""
    lenguas = ""
    for i, a in enumerate(range(0, 360, 45)):
        lenguas += (f'<g transform="rotate({a})">' + llama(uid + f"b{i}", 0, -40, 1.25 if i % 2 else 1.6, semilla + i, False) + "</g>")
    nucleo = atm.brillo(uid + "n", 0, 0, 330, 330, "#fff3b0", 1.0) + lenguas + '<circle r="90" fill="#fff6c8"/>'
    crece = anim("scale", [0, t, t + 0.3, t + 1.6], ["0.05", "0.05", "1", "1.18"], DUR[uid[:4]], nucleo)
    onda = (f'<circle r="60" fill="none" stroke="#ffd27a" stroke-width="30" opacity="0">'
            f'<animate attributeName="r" begin="{f(t)}s" dur="0.6s" fill="freeze" values="60;520"/>'
            f'<animate attributeName="opacity" begin="{f(t)}s" dur="0.6s" fill="freeze" values="1;0"/></circle>')
    return aparece(en(onda + crece, x, y, s), t, 0.1)


def arpon(p0, p1, t0, t1, dur, s=1.0):
    """El kunai con su cuerda: sale de p0 en `t0` y llega a p1 en `t1`."""
    ang = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))

    def cuerda(q, comba):
        m = lerp(p0, q, 0.5)
        return f"M {f(p0[0])} {f(p0[1])} Q {f(m[0])} {f(m[1] + comba)} {f(q[0])} {f(q[1])}"

    medio = lerp(p0, p1, 0.55)
    kt = [0, t0 / dur, (t0 + t1) / 2 / dur, t1 / dur, 1]
    d0 = cuerda(p0, 0)
    seq = [d0, d0, cuerda(medio, 90 * s), cuerda(p1, 20 * s), cuerda(p1, 20 * s)]
    out = ""
    for color, ancho in ((TINTA, 22 * s), ("#e0b668", 11 * s)):
        out += (f'<path d="{d0}" fill="none" stroke="{color}" stroke-width="{f(ancho)}" stroke-linecap="round">'
                f'<animate attributeName="d" dur="{f(dur)}s" fill="freeze" keyTimes="{";".join(f"{v:.4f}" for v in kt)}" '
                f'values="{";".join(seq)}"/></path>')
    hoja = (p_("M 0 -10 L 40 -34 L 122 0 L 40 34 L 0 10 Z", "#d5dae6", 7) + p_("M 40 -34 L 122 0 L 40 0 Z", "#ffffff", 0)
            + r(-34, -12, 40, 24, "#4a3424", 6, 6) + f'<circle cx="-42" r="17" fill="none" stroke="#e0b668" stroke-width="9"/>')
    mueve = transforma("translate", [0, t0, t1], [f"{f(p0[0])} {f(p0[1])}"] * 2 + [f"{f(p1[0])} {f(p1[1])}"], dur,
                       "0.3 0 0.7 1")
    return out + f'<g transform="translate({f(p0[0])} {f(p0[1])})">{mueve}<g transform="rotate({f(ang)}) scale({f(s)})">{hoja}</g></g>'


def magia(uid, x, y, s=1.0):
    """Orbe verde en la mano del hechicero."""
    rayos = "".join(f'<path d="M {f(70 * math.cos(a))} {f(70 * math.sin(a))} q {f(30 * math.cos(a + 1))} {f(30 * math.sin(a + 1))} '
                    f'{f(64 * math.cos(a + .3))} {f(64 * math.sin(a + .3))}" fill="none" stroke="#a8ffc4" stroke-width="9" stroke-linecap="round"/>'
                    for a in (0, 1.25, 2.5, 3.75, 5.0))
    giro = ('<animateTransform attributeName="transform" type="rotate" dur="2.4s" repeatCount="indefinite" values="0;360"/>')
    return en(atm.brillo(uid + "mg", 0, 0, 190, 190, VERDE, 0.95) + f"<g>{giro}{rayos}</g>"
              + '<circle r="38" fill="#d8ffe4"><animate attributeName="r" dur="0.7s" repeatCount="indefinite" values="34;46;34"/></circle>',
              x, y, s)


def almas(semilla, puntos, color="#bfe8ff", op=0.6):
    """Los que no descansan: ellos mismos, pálidos y flotando."""
    out = ""
    pose = POSES["de_pie"].con(brazo_a=((16, 10), (-10, 40)), brazo_b=((16, 10), (-10, 40)), cabeza_baja=8)
    for i, (x, y, s, p) in enumerate(puntos):
        uid = f"alma{semilla}_{i}"
        cuerpo = figura(p, pose, x, y, s, uid, 14 if x < 512 else -14, "tristeza")
        rgb = [int(color[j:j + 2], 16) / 255 for j in (1, 3, 5)]
        m = " ".join(f"{v * .24:.3f} {v * .48:.3f} {v * .08:.3f} 0 {v * .28:.3f}" for v in rgb) + " 0 0 0 1 0"
        cuerpo = (f'<filter id="{uid}f" filterUnits="userSpaceOnUse" x="-100" y="0" width="1300" height="1700" '
                  f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
                  + atm.brillo(uid, x, y - 330 * s, 260 * s, 420 * s, color, 0.5)
                  + f'<g opacity="{op}"><g filter="url(#{uid}f)">{cuerpo}</g></g>')
        out += f'<g>{ciclo("translate", ["0 0", "0 -30", "0 0"], 2.2, i * .5)}{cuerpo}</g>'
    return out


# ================================================================ escenarios

def casa(x, base, s, muro="#5a3a3a", tejado="#231828", luz="#ffcf6a"):
    out = r(-150, -170, 300, 170, muro, 8)
    for dx in (-105, 45):
        out += r(dx, -130, 62, 100, luz, 6) + p_(f"M {dx + 31} -130 V -30 M {dx} -80 H {dx + 62}", borde=5)
    out += r(-22, -110, 44, 110, "#2a1a1c", 6)
    out += p_("M -230 -150 Q -160 -180 -130 -250 H 130 Q 160 -180 230 -150 Q 110 -172 0 -172 Q -110 -172 -230 -150 Z", tejado, 9)
    out += p_("M -120 -250 Q -70 -290 -60 -330 H 60 Q 70 -290 120 -250 Z", tejado, 9) + r(-72, -350, 144, 22, tejado, 7, 8)
    return en(out, x, base, s)


def cerezo(x, base, s, semilla):
    rnd = random.Random(semilla)
    out = p_("M -26 0 Q -8 -150 -60 -280 L -36 -290 Q 10 -210 14 -170 Q 30 -250 90 -300 L 106 -282 Q 40 -200 30 0 Z", "#3a2028", 7)
    copa = ""
    for _ in range(26):
        cx, cy = rnd.uniform(-150, 160), rnd.uniform(-420, -260)
        copa += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(rnd.uniform(34, 62))}" fill="{rnd.choice(("#f29ab8", "#e8789e", "#ffc0d4"))}"/>'
    return en(out + f"<g>{ciclo('translate', ['0 0', '7 4', '0 0'], 3.1)}{copa}</g>", x, base, s)


def petalos(semilla, n=30):
    return atm.polvo(semilla, n, "#ffc0d4", 200, 1300, 0.95)


def aldea(uid, hz=860, hora="tarde"):
    cols = {"tarde": [(0, "#3a3a8a"), (0.55, "#e8786a"), (1, "#ffd08a")],
            "noche": [(0, "#0a0c24"), (0.6, "#24305a"), (1, "#5a5a8a")],
            "fuego": [(0, "#14060c"), (0.55, "#7a1a14"), (1, "#ff8a2a")]}[hora]
    astro = "#fff2c0" if hora == "tarde" else "#e8ecff"
    fondo = (cielo(uid, hz, cols) + atm.brillo(uid + "as", 740, hz - 420, 280, 280, astro, 0.7)
             + f'<circle cx="740" cy="{hz - 420}" r="88" fill="{astro}"/>'
             + p_(f"M 40 {hz} L 330 {hz - 370} H 430 L 760 {hz} Z", "#4a3a6a" if hora != "fuego" else "#3a1420", 7)
             + p_(f"M 262 {hz - 283} L 330 {hz - 370} H 430 L 506 {hz - 285} L 455 {hz - 300} L 420 {hz - 270} L 380 {hz - 305} L 330 {hz - 270} Z", "#e8e4f4", 6)
             + montes(hz, 17, 120, "#2e2040" if hora != "fuego" else "#24101a"))
    suelo = {"tarde": "#5a4a38", "noche": "#232640", "fuego": "#2c1414"}[hora]
    luz = "#ff7a1f" if hora == "fuego" else "#ffcf6a"
    medio = (r(esc.X0, hz, esc.X1 - esc.X0, H, suelo, 7)
             + casa(130, hz + 40, 0.95, luz=luz) + casa(890, hz + 26, 0.85, luz=luz)
             + casa(500, hz - 4, 0.45, luz=luz)
             + p_(f"M 430 {hz} Q 470 {hz + 200} 250 {H + 100} H 800 Q 560 {hz + 190} 560 {hz} Z", claro(suelo, 0.14), 6))
    if hora == "fuego":
        fondo += atm.humo(uid, 200, hz - 200, "#140810", 7, 600, 4.6, 2.4) + atm.humo(uid, 820, hz - 220, "#140810", 7, 600, 5.3, 2.4)
        for i, (x, y, s) in enumerate(((60, hz - 160, 1.3), (230, hz - 120, 0.9), (850, hz - 140, 1.2), (990, hz - 100, 0.9), (500, hz - 150, 0.6))):
            medio += llama(uid, x, y, s, 40 + i)
        return esc.Capas(fondo, medio, chispas(9, 40))
    medio += cerezo(20, hz + 190, 1.1, 3)
    return esc.Capas(fondo, medio, petalos(5, 26))


def roca(x, base, ancho, alto, color="#2a0d12", semilla=1):
    rnd = random.Random(semilla)
    pts = [(x - ancho / 2, base)]
    for i in range(1, 6):
        u = i / 6
        h = alto * (1 - abs(u - .5) * 1.5) * rnd.uniform(.7, 1.2)
        pts.append((x - ancho / 2 + ancho * u, base - h))
    pts.append((x + ancho / 2, base))
    return p_("M " + " L ".join(f"{f(a)} {f(b)}" for a, b in pts) + " Z", color, 7)


def infierno(uid, hz=880):
    fondo = (cielo(uid, hz, [(0, "#0e0308"), (0.5, "#5a0c10"), (1, "#f05a1a")])
             + atm.brillo(uid + "in", 512, hz - 100, 620, 420, "#ff7a1f", 0.7)
             + atm.humo(uid, 130, hz - 200, "#1a0508", 6, 640, 5.1, 2.6) + atm.humo(uid, 900, hz - 240, "#1a0508", 6, 640, 4.4, 2.6))
    for i, (x, w, h) in enumerate(((80, 260, 620), (300, 200, 300), (760, 220, 380), (970, 300, 680))):
        fondo += roca(x, hz + 10, w, h, "#3a0c12", i + 2)
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#240a0e", 7)
    rio = (f"M -140 {hz + 70} Q 200 {hz + 30} 420 {hz + 120} Q 640 {hz + 210} 1180 {hz + 90} "
           f"V {hz + 200} Q 660 {hz + 330} 380 {hz + 220} Q 160 {hz + 140} -140 {hz + 180} Z")
    medio += (p_(rio, "#ff5a14", 8) + p_(f"M -120 {hz + 118} Q 200 {hz + 80} 420 {hz + 170} Q 660 {hz + 265} 1160 {hz + 142}",
                                          borde=34, color="#ffd23f"))
    for i, x in enumerate((60, 290, 610, 850, 1040)):
        y = hz + (135, 150, 225, 205, 160)[i]
        medio += p_(f"M {x - 56} {y} L {x - 20} {y - 24} L {x + 34} {y - 18} L {x + 62} {y + 8} L {x + 4} {y + 22} Z", "#3a0e10", 6)
    for i, x in enumerate((150, 760, 930)):
        medio += llama(uid, x, hz + 130 + 20 * (i % 2), 0.45, 60 + i)
    medio += roca(40, hz + 470, 360, 330, "#17060a", 9) + roca(1000, hz + 430, 340, 300, "#17060a", 11)
    return esc.Capas(fondo, medio, chispas(13, 50))


def antorcha(uid, x, y, s=1.0, semilla=1):
    return (p_(f"M {x - 14 * s} {y} L {x - 8 * s} {y + 230 * s} H {x + 8 * s} L {x + 14 * s} {y} Z", "#4a3020", 6)
            + p_(f"M {x - 46 * s} {y - 26 * s} H {x + 46 * s} L {x + 26 * s} {y + 14 * s} H {x - 26 * s} Z", "#8a6a3a", 7)
            + llama(uid, x, y - 30 * s, 0.66 * s, semilla))


def torneo(uid, hz=860):
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#160c1c") + atm.brillo(uid + "to", 512, hz - 300, 600, 500, "#c2561e", 0.55)
    fondo += f'<circle cx="512" cy="{hz - 330}" r="220" fill="#4a1a1c" stroke="{TINTA}" stroke-width="12"/>'
    fondo += f'<circle cx="512" cy="{hz - 330}" r="180" fill="#8a3a22" stroke="#d8a23a" stroke-width="14"/>'
    fondo += p_(f"M 420 {hz - 270} C 380 {hz - 420} 560 {hz - 480} 610 {hz - 390} C 650 {hz - 310} 560 {hz - 250} 500 {hz - 300} "
                f"C 460 {hz - 340} 500 {hz - 390} 545 {hz - 365}", borde=30, color="#d8a23a")
    rnd = random.Random(8)
    for fila, (y, col) in enumerate(((hz - 110, "#2a1626"), (hz - 40, "#1c0e1c"))):
        for i in range(15):
            x = -100 + i * 88 + fila * 40 + rnd.uniform(-12, 12)
            fondo += (f'<g>{ciclo("translate", ["0 0", "0 -14", "0 0"], rnd.uniform(.8, 1.4), rnd.uniform(0, 1))}'
                      f'<circle cx="{f(x)}" cy="{f(y)}" r="30" fill="{col}"/>'
                      f'<path d="M {f(x - 46)} {f(y + 100)} Q {f(x - 40)} {f(y + 26)} {f(x)} {f(y + 26)} Q {f(x + 40)} {f(y + 26)} {f(x + 46)} {f(y + 100)} Z" fill="{col}"/></g>')
    for x in (60, 964):
        fondo += columna(x, hz + 40, 800, 100, "#6a4a4a")
    medio = r(esc.X0, hz + 40, esc.X1 - esc.X0, H, "#6a4a3e", 9)
    for y in (hz + 130, hz + 250, hz + 420):
        medio += p_(f"M -140 {y} H 1180", borde=5, color="#3a2420")
    for x in range(-500, 1600, 230):
        medio += p_(f"M {512 + (x - 512) * .5} {hz + 44} L {x} {H + 100}", borde=4, color="#3a2420")
    medio += antorcha(uid, 170, hz - 150, 1.0, 71) + antorcha(uid, 854, hz - 150, 1.0, 75)
    return esc.Capas(fondo, medio, chispas(15, 22))


def templo(uid, hz=860):
    fondo = (cielo(uid, hz, [(0, "#05081c"), (0.6, "#122a3a"), (1, "#1f5a4a")])
             + f'<circle cx="250" cy="{hz - 500}" r="70" fill="#dfffe8"/>' + atm.brillo(uid + "lu", 250, hz - 500, 260, 260, "#8affc0", 0.6)
             + montes(hz, 23, 220, "#0c1a26"))
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#1a2428", 7)
    medio += (columna(90, hz + 60, 680, 100, "#4a5a5a", True) + columna(300, hz + 10, 330, 60, "#3a4a4e", True)
              + columna(760, hz + 20, 420, 66, "#3a4a4e", True) + columna(950, hz + 90, 760, 110, "#4a5a5a"))
    rnd = random.Random(33)
    for _ in range(12):
        x, y, s = rnd.uniform(0, 1020), rnd.uniform(hz + 70, hz + 420), rnd.uniform(20, 50)
        medio += p_(f"M {x - s} {y} L {x - s * .4} {y - s * .8} L {x + s * .7} {y - s * .6} L {x + s} {y} Z", "#35454a", 5)
    return esc.Capas(fondo, medio, atm.polvo(34, 30, "#a8ffc4", 300, 1300, 0.7))


def fondo_liso(color, uid, luz="#ff7a1f", x=512, y=700):
    return r(esc.X0, -200, esc.X1 - esc.X0, H + 300, color) + atm.brillo(uid + "li", x, y, 640, 700, luz, 0.75)


def entra(dur, dx, dy, t=0.55):
    return transforma("translate", [0, t], [f"{dx} {dy}", "0 0"], dur, LLEGA)


# ================================================================ planos

def S001():
    """Gancho: los ojos en blanco de Scorpion; detrás, el que mató y el que de verdad fue."""
    uid, dur = "S001", DUR["S001"]
    fondo = fondo_liso("#1c0608", uid, "#e8561a", 512, 900)
    hielo = tenido(figura(SUBZERO, POSES["brazos_cruzados"], 232, 1190, 1.05, uid + "sz", 16, "neutral"), uid + "sz", "#8fd0ff", 0.85)
    quan = tenido(figura(QUAN, POSES["brazos_cruzados"], 800, 1200, 1.08, uid + "qc", -16, "desprecio"), uid + "qc", "#8aff70", 1.0)
    medio = (anim("translate", [0, 1.0], ["-90 0", "0 0"], dur, hielo) +
             aparece(anim("translate", [0.9, 1.8], ["120 0", "0 0"], dur, quan), 0.9, 0.5) +
             llamarada(uid, 40, 1330, 2.0, 2) + llamarada(uid, 990, 1340, 2.2, 5) + llamarada(uid, 520, 1500, 2.4, 9))
    base = POSES["de_pie"].con(cabeza_baja=8)
    sc = Actor(SCORPION, base, Vista(giro=-6), "neutral", borde="#ff8a2a", luz=1, parpadeos=(), claves=[
        (0.1, {}), (0.45, {"expresion": "furia", "pose": base.con(cabeza_baja=2)}),
        (2.2, {"pose": base.con(cabeza_baja=6, cabeza_giro=10)}), (2.8, {})])
    enc = encuadrar("primer", sc.esqueleto(), x=512, ajuste=0.66, dy=360)
    zoom = transforma("translate", [0, 0.45], ["0 90", "0 0"], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(sc, enc)], mover=zoom,
                 atmosfera=chispas(1, 50) + destello(0.3, "#ffd070", 0.6, 0.45),
                 rotulos=[rotulo("SCORPION", 320, 108, t=0.15, caja=AMARILLO)],
                 vineta=0.62, foco=(512, 800), t_foto=2.1)


def S002():
    """Medio: Hanzo en la aldea de su clan, cara a la vista, desenvaina la mirada."""
    uid, dur = "S002", DUR["S002"]
    escena = aldea(uid, 900, "tarde")
    base = POSES["decidido"].con(mano_a="puno", mano_b="puno", brazo_b=((26, 20), (34, 50)))
    alza = base.con(brazo_b=((52, 30), (112, 50)), cabeza_baja=2)
    hz = Actor(HANZO, base, Vista(giro=14), "neutral", borde="#ffd08a", luz=1, claves=[
        (0.4, {}), (1.1, {"pose": alza, "expresion": "determinacion"})])
    enc = encuadrar("medio", rig.Esqueleto(HANZO, base, hz.vista), x=450, ajuste=0.86, dy=170)
    m0 = enc.punto(rig.Esqueleto(HANZO, base.con(mano_b="puno"), hz.vista).marca("mano_b"))
    m1 = enc.punto(rig.Esqueleto(HANZO, alza, hz.vista).marca("mano_b"))
    acero = (p_("M -10 40 L -10 130", borde=34) + p_("M -10 40 L -10 130", borde=18, color="#6a2a22")
             + p_("M -10 -50 Q -4 -300 30 -470", borde=34) + p_("M -10 -50 Q -4 -300 30 -470", borde=18, color="#e4e9f4")
             + p_("M -52 -46 H 32", borde=30) + p_("M -52 -46 H 32", borde=14, color="#e8c35a"))
    sube = transforma("translate", [0.4, 1.1], [f"{f(m0[0])} {f(m0[1])}", f"{f(m1[0])} {f(m1[1])}"], dur)
    katana = f'<g transform="translate({f(m0[0])} {f(m0[1])})">{sube}<g transform="rotate(6)">{acero}</g></g>'
    return Plano(uid, dur, escena, actores=[(f'<g>{entra(dur, -200, 0)}{katana}{suelto(uid + "h", hz, enc, dur)}</g>', None)],
                 atmosfera=petalos(21, 14) + destello(1.1, "#fff6d0", 0.3, 0.35),
                 vineta=0.5, foco=(500, 700), t_foto=2.4)


def S003():
    """General cálido: Hanzo con su esposa y su hijo bajo el cerezo; el niño corre a él."""
    uid, dur = "S003", DUR["S003"]
    escena = aldea(uid, 800, "tarde")
    pie = POSES["de_pie"]
    hz = Actor(HANZO, pie.con(brazo_b=((34, 20), (30, 30)), mano_b="abierta"), Vista(giro=20), "feliz", borde="#ffd08a", luz=1, claves=[
        (0.5, {}), (1.2, {"pose": pie.con(brazo_b=((50, 40), (16, 60)), mano_b="abierta", torso=12, cabeza_baja=12, cabeza_giro=12)})])
    es_ = Actor(ESPOSA, pie.con(brazo_a=((14, 30), (-50, 60)), brazo_b=((14, 30), (-50, 60)), cabeza_ladeo=8), Vista(giro=-22), "feliz",
                borde="#ffd08a", fase=0.8, claves=[(1.4, {}), (2.1, {"pose": pie.con(cabeza_ladeo=-6, brazo_a=((40, 40), (10, 80)), mano_a="abierta")})])
    salta = pie.con(brazo_a=((100, 20), (150, 20)), brazo_b=((100, 20), (150, 20)), mano_a="abierta", mano_b="abierta", cabeza_baja=-6)
    hi = Actor(HIJO, pie, Vista(giro=-6), "feliz", claves=[(0.4, {}), (0.9, {"pose": salta}), (1.5, {"pose": pie}),
                                                        (2.0, {"pose": salta})])
    saltos = transforma("translate", [0, 0.4, 0.75, 1.1, 1.7, 2.0, 2.35], ["0 0", "0 0", "0 -60", "0 0", "0 0", "0 -50", "0 0"], dur)
    sombras = "".join(f'<ellipse cx="{x}" cy="1185" rx="{rx}" ry="22" fill="#2a1a14" opacity="0.45"/>' for x, rx in ((250, 130), (500, 80), (750, 110)))
    return Plano(uid, dur, escena, detras=sombras,
                 actores=[(hz, Encuadre(270, 1185, 0.82), entra(dur, -90, 0)), (es_, Encuadre(750, 1185, 0.78), entra(dur, 90, 0)),
                          (hi, Encuadre(505, 1195, 0.52), saltos)],
                 atmosfera=petalos(31, 24), vineta=0.45, foco=(500, 850), t_foto=2.3)


def S004():
    """Contrapicado: Sub-Zero aparece en la aldea helándolo todo a su paso."""
    uid, dur = "S004", DUR["S004"]
    escena = aldea(uid, 1060, "noche")
    base = POSES["decidido"]
    carga = base.con(brazo_b=((40, 30), (84, 60)), mano_b="abierta", brazo_a=((26, 0), (14, 8)))
    sz = Actor(SUBZERO, base, Vista(giro=10, picado=-15), "determinacion", borde="#bfefff", luz=1, claves=[
        (0.5, {}), (1.2, {"pose": carga, "expresion": "furia"})])
    enc = encuadrar("contrapicado", sz.esqueleto(), x=500, ajuste=0.76, dy=240)
    mano = punto(sz, enc, "mano_b", carga)
    orbe = aparece(en(atm.brillo(uid + "or", 0, 0, 180, 180, "#8fe0ff", 1) + f"<g>{ciclo('scale', ['1', '1.18', '1'], .6)}"
                      + p_("M 0 -70 L 22 -22 L 70 0 L 22 22 L 0 70 L -22 22 L -70 0 L -22 -22 Z", "#eaffff", 6) + "</g>",
                      mano[0], mano[1]), 1.0, 0.3)
    hielo = anim("translate", [0, 0.8], ["0 420", "0 0"], dur, picos(4, -40, 270, 1420, 560, 4) + picos(6, 750, 1060, 1420, 620, 4))
    return Plano(uid, dur, escena, detras=aura_hielo(uid, 500, 760, 420, 600),
                 actores=[(sz, enc, entra(dur, 0, 130))], delante=hielo + orbe,
                 atmosfera=nieve(41) + destello(0.1, "#cfefff", 0.5, 0.35),
                 rotulos=[rotulo("SUB-ZERO", 320, 100, t=0.4, caja=AZUL)],
                 vineta=0.6, foco=(500, 720), t_foto=2.1)


def S005():
    """General de perfil: duelo; la ráfaga de hielo alcanza a Hanzo, que cae congelado."""
    uid, dur = "S005", DUR["S005"]
    escena = aldea(uid, 780, "noche")
    lanza = POSES["empujon"].con(brazo_a=((10, 70), (6, 90)), brazo_b=((10, 70), (6, 90)))
    sz = Actor(SUBZERO, POSES["decidido"], Vista(giro=-52), "furia", borde="#bfefff", luz=-1, claves=[
        (0.2, {}), (0.8, {"pose": lanza})])
    guardia = POSES["punetazo"].con(mano_a="puno", mano_b="puno")
    cae = POSES["de_pie"].con(brazo_a=((80, 20), (120, 30)), brazo_b=((70, 10), (100, 30)), mano_a="abierta", mano_b="abierta", torso=-20, cabeza_baja=-10)
    hz = Actor(HANZO, guardia, Vista(giro=50), "furia", borde="#ffd08a", luz=1, respira=False, claves=[
        (1.0, {}), (1.35, {"pose": cae, "expresion": "dolor"})])
    e_h, e_s = Encuadre(285, 1170, 0.82), Encuadre(770, 1170, 0.86)
    m = e_s.punto(rig.Esqueleto(SUBZERO, lanza, sz.vista).marca("mano_a"))
    x1, y1 = 330, m[1] + 6
    def cono(abre, color, op=1.0, borde=0):
        n = 7
        arriba = [(m[0] + (x1 - m[0]) * i / n, m[1] + (y1 - m[1]) * i / n - abre * (i / n) - (34 if i % 2 else 0)) for i in range(n + 1)]
        abajo = [(m[0] + (x1 - m[0]) * i / n, m[1] + (y1 - m[1]) * i / n + abre * (i / n) + (34 if i % 2 else 0)) for i in range(n, -1, -1)]
        return p_("M " + " L ".join(f"{f(a)} {f(b)}" for a, b in arriba + abajo) + " Z", color, borde, op=op)
    chorro = cono(110, "#6fd6ff", 0.92, 7) + cono(58, "#c8f2ff") + cono(20, "#ffffff")
    rayo = (f'<g transform="translate({f(m[0])} {f(m[1])})"><g>'
            + transforma("scale", [0, 0.7, 1.1], ["0.02 0.3", "0.02 0.3", "1 1"], dur, ARRANCA)
            + f'<g transform="translate({f(-m[0])} {f(-m[1])})">{chorro}</g></g></g>')
    rayo = se_va(aparece(rayo, 0.7, 0.05), 1.7, 0.5)
    bloque = aparece(p_("M 130 1195 L 90 760 L 170 560 L 300 520 L 420 620 L 450 900 L 400 1195 Z", "#8fdcff", 8, op=0.5)
                     + picos(9, 110, 440, 1215, 260, 5), 1.2, 0.25)
    cae_ = transforma("rotate", [0, 2.0, 2.7], ["0 285 1170", "0 285 1170", "-34 285 1170"], dur, ARRANCA)
    acero = (p_("M 0 0 L 230 -20", borde=26) + p_("M 56 -5 L 230 -20", borde=12, color="#dfe4ee") + p_("M 0 0 L 56 -5", borde=14, color="#6a2a22"))
    mh = e_h.punto(rig.Esqueleto(HANZO, guardia, hz.vista).marca("mano_b"))
    katana = (f'<g transform="translate({f(mh[0])} {f(mh[1])})"><g>'
              + transforma("translate", [0, 1.15, 1.8], ["0 0", "0 0", f"-60 {f(1180 - mh[1])}"], dur, ARRANCA)
              + "<g>" + transforma("rotate", [0, 1.15, 1.8], ["-42", "-42", "-176"], dur) + acero + "</g></g></g>")
    return Plano(uid, dur, escena, detras=aura_hielo(uid, 790, 800, 280, 420),
                 actores=[(f"<g>{cae_}{suelto(uid + 'h', hz, e_h, dur)}{bloque}</g>", None), (sz, e_s, entra(dur, 130, 0))],
                 delante=katana + rayo,
                 atmosfera=nieve(51) + destello(1.05, "#eaffff", 0.85, 0.45) + destello(2.7, "#000010", 0.6, 1.0),
                 vineta=0.6, foco=(470, 850), t_foto=1.5)


def S006():
    """Primer plano: Quan Chi sonríe y en su mano prende la magia verde."""
    uid, dur = "S006", DUR["S006"]
    fondo = fondo_liso("#08120e", uid, "#1f8a4a", 512, 760)
    medio = atm.humo(uid, 130, 1300, "#2aa860", 7, 800, 3.6, 2.4) + atm.humo(uid, 900, 1300, "#2aa860", 7, 800, 4.2, 2.4)
    alza = POSES["de_pie"].con(brazo_b=((40, 30), (164, 30)), mano_b="abierta", cabeza_baja=4, cabeza_ladeo=-6)
    qc = Actor(QUAN, alza.con(brazo_b=((14, 10), (30, 40)), cabeza_baja=14), Vista(giro=8), "desprecio", (-0.1, 0), borde=VERDE, luz=1,
               claves=[(0.15, {}), (0.8, {"pose": alza}), (1.8, {"pose": alza.con(cabeza_ladeo=6), "expresion": "determinacion"})])
    enc = Encuadre(430, 1710, 1.72)
    m = enc.punto(rig.Esqueleto(QUAN, alza, qc.vista).marca("mano_b"))
    orbe = aparece(magia(uid, min(m[0] + 10, 830), m[1] - 100, 1.05), 0.6, 0.35)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(qc, enc, entra(dur, 0, 120))], delante=orbe,
                 atmosfera=atm.polvo(61, 34, "#a8ffc4", 250, 1300, 0.85) + destello(0.6, "#b8ffd0", 0.45),
                 rotulos=[rotulo("QUAN CHI", 320, 100, t=0.25, caja="#2f9a5a")],
                 vineta=0.66, foco=(500, 720), t_foto=1.8)


def S007():
    """Picado: el infierno; Hanzo sube de la lava envuelto en verde, ya sin color y con los ojos en blanco."""
    uid, dur = "S007", DUR["S007"]
    escena = infierno(uid, 640)
    sigilo = ""
    for rx, g in ((340, 16), (260, 8)):
        sigilo += (f'<ellipse cx="512" cy="1120" rx="{rx}" ry="{rx * .34}" fill="none" stroke="{VERDE}" stroke-width="{g}" '
                   f'stroke-dasharray="90 34"><animate attributeName="stroke-dashoffset" dur="1.6s" repeatCount="indefinite" values="0;248"/></ellipse>')
    columna_ = (esc._grad(f"{uid}haz", [(0, "#06130c"), (1, VERDE)])
                + f'<path d="M 390 -100 H 634 L 800 1130 Q 512 1200 224 1130 Z" fill="url(#{uid}haz)" opacity="0.35">'
                f'<animate attributeName="opacity" dur="0.8s" repeatCount="indefinite" values="0.26;0.46;0.26"/></path>')
    flota = POSES["de_pie"].con(brazo_a=((46, 10), (60, 30)), brazo_b=((46, 10), (60, 30)), mano_a="abierta", mano_b="abierta",
                                pierna_a=((6, 10), (2, -30)), cabeza_baja=16)
    despierta = flota.con(cabeza_baja=-8, brazo_a=((66, 10), (96, 30)), brazo_b=((66, 10), (96, 30)))
    cerrado = cara.Expresion(parpado=0.8)
    es_ = Actor(ESPECTRO, flota, Vista(giro=-10, picado=22), cerrado, borde=VERDE, luz=1, parpadeos=(), claves=[
        (1.0, {}), (1.7, {"pose": despierta, "expresion": "furia"})])
    enc = Encuadre(512, 1085, 0.96)
    sube = transforma("translate", [0, 1.3], ["0 380", "0 0"], dur, "0.3 0.2 0.3 1")
    return Plano(uid, dur, escena, detras=columna_ + sigilo, actores=[(es_, enc, sube)],
                 atmosfera=atm.niebla(uid, 7, 1150, "#3ddc7a", 0.45, 5, 90) + atm.polvo(71, 30, "#a8ffc4", 300, 1200, 0.8)
                 + destello(1.6, "#d8ffe4", 0.55, 0.45),
                 vineta=0.55, foco=(512, 700), t_foto=2.2)


def S008():
    """Sobre el hombro: Quan Chi le cuenta al oído su versión; el espectro escucha de espaldas."""
    uid, dur = "S008", DUR["S008"]
    escena = esc.desenfocar(infierno(uid, 900), uid, 4)
    base = POSES["hablar"]
    a_ = base.con(brazo_a=((30, 40), (60, 90)), cabeza_ladeo=-8, torso=8)
    b_ = a_.con(brazo_a=((46, 40), (96, 80)), cabeza_ladeo=6)
    habla = cara.Expresion(ceja_int=6, ceja_ext=-10, parpado=0.3, boca_ancho=34, comisura_a=-6, comisura_b=-10, boca_abajo=26, dientes=1)
    calla = cara.expresion("desprecio")
    qc = Actor(QUAN, a_, Vista(giro=-24), calla, (-0.6, 0), borde=VERDE, luz=-1, claves=[
        (0.25, {"expresion": habla}), (0.55, {"expresion": calla}), (0.85, {"expresion": habla, "pose": b_}), (1.15, {"expresion": calla}),
        (1.45, {"expresion": habla}), (1.75, {"expresion": calla}), (2.05, {"expresion": habla, "pose": a_}), (2.5, {"expresion": calla})])
    enc = encuadrar("medio", rig.Esqueleto(QUAN, a_, qc.vista), x=636, ajuste=0.84, dy=250)
    es_ = Actor(ESPECTRO, POSES["de_pie"], Vista(giro=162), "tristeza", borde="#ff8a2a", luz=1, penumbra=0.28,
                claves=[(1.2, {}), (1.9, {"pose": POSES["de_pie"].con(cabeza_giro=-16, cabeza_ladeo=-6, torso=-5)})])
    return Plano(uid, dur, escena, detras=atm.brillo(uid + "a", 700, 760, 380, 520, VERDE, 0.5),
                 actores=[(qc, enc, entra(dur, 140, 0)), (es_, Encuadre(228, 1890, 1.4))],
                 atmosfera=atm.niebla(uid, 8, 1250, "#3ddc7a", 0.3, 5) + chispas(81, 24),
                 vineta=0.66, foco=(600, 700), t_foto=1.55)


def S009():
    """La visión en humo verde: la aldea en llamas, sombras Lin Kuei y el recuerdo de los suyos."""
    uid, dur = "S009", DUR["S009"]
    fondo = fondo_liso("#1a070a", uid, "#8a1a12", 512, 1100)
    nube_ = "M 110 420 C 80 250 330 190 430 260 C 520 160 800 180 850 330 C 1010 370 990 620 910 680 C 1000 860 850 1000 720 960 C 640 1070 420 1060 350 970 C 190 1030 40 900 110 760 C 20 650 30 480 110 420 Z"
    cid = f"{uid}vis"
    ciudad = aldea(uid + "v", 700, "fuego")
    sombras = ""
    for i, (x, s, g, t) in enumerate(((205, 0.74, 20, 0.9), (822, 0.76, -20, 1.3), (520, 0.5, 0, 1.7))):
        fig = silueta(figura(LINKUEI, POSES["decidido"].con(brazo_b=((40, 30), (110, 40))), x, 1000 if i < 2 else 780, s, uid + f"l{i}", g, "furia"),
                      uid + f"l{i}", "#1c4a8a")
        ojos = "".join(f'<ellipse cx="{f(x + dx * s)}" cy="{f((1000 if i < 2 else 780) - 604 * s)}" rx="{f(13 * s)}" ry="{f(8 * s)}" fill="#e8fbff"/>' for dx in (-36, 36))
        sombras += aparece(anim("translate", [t, t + 0.7], [f"0 {40}", "0 0"], dur, fig + ojos), t, 0.4)
    madre = figura(ESPOSA, POSES["de_pie"].con(brazo_b=((30, 30), (-30, 70)), cabeza_ladeo=10), 450, 960, 0.6, uid + "es", 12, "miedo")
    nino = figura(HIJO, POSES["de_pie"].con(brazo_a=((20, 20), (-30, 60))), 600, 965, 0.42, uid + "hi", -10, "miedo")
    suyos = atm.brillo(uid + "su", 520, 800, 230, 260, "#fff1b8", 0.95) + silueta(madre + nino, uid + "su", "#fff0b8", 1.0)
    suyos = se_va(suyos, 2.5, 1.2)
    dentro = (f'<clipPath id="{cid}"><path d="{nube_}"/></clipPath><g clip-path="url(#{cid})">'
              + ciudad.fondo + ciudad.medio + sombras + suyos + "</g>"
              + p_(nube_, "none", 46, color="#1f8a4a") + p_(nube_, "none", 16, color="#a8ffc4"))
    respira_ = f"<g>{ciclo('translate', ['0 0', '0 -16', '0 0'], 2.8)}{dentro}</g>"
    vision = anim("scale", [0, 0.6], ["0.7", "1"], dur, f'<g transform="translate(-512 -640)">{respira_}</g>')
    hz = Actor(ESPECTRO, POSES["de_pie"].con(cabeza_baja=-10), Vista(giro=168), "dolor", borde=VERDE, luz=1, claves=[
        (2.0, {}), (2.8, {"pose": POSES["decidido"].con(cabeza_baja=12, torso=8)})])
    return Plano(uid, dur, esc.Capas(fondo, f'<g transform="translate(512 640)">{vision}</g>', ""),
                 actores=[(hz, Encuadre(512, 1660, 1.05))],
                 atmosfera=atm.polvo(91, 30, "#a8ffc4", 250, 1300, 0.8) + chispas(92, 20),
                 vineta=0.55, foco=(512, 680), t_foto=2.4)


def S010():
    """Americano: una columna de fuego envuelve a Hanzo y de ella sale Scorpion."""
    uid, dur = "S010", DUR["S010"]
    escena = infierno(uid, 920)
    base = POSES["decidido"]
    brama = base.con(brazo_a=((48, 10), (34, 40)), brazo_b=((48, 10), (34, 40)), cabeza_baja=-10, torso=-6)
    hz = Actor(ESPECTRO, base, Vista(giro=0, picado=-6), "dolor", borde="#ff8a2a", luz=1, parpadeos=(), claves=[(0.2, {}), (0.8, {"pose": brama})])
    sc = Actor(SCORPION, brama, Vista(giro=0, picado=-6), "furia", borde="#ffb03a", luz=1, parpadeos=(), claves=[
        (1.5, {}), (2.2, {"pose": base.con(cabeza_baja=8)})])
    enc = encuadrar("americano", rig.Esqueleto(SCORPION, base, sc.vista), x=512, ajuste=0.84, dy=110)
    antes = f'<g>{suelto(uid + "h", hz, enc, dur)}<set attributeName="opacity" to="0" begin="1.3s" fill="freeze"/></g>'
    despues = f'<g opacity="0"><set attributeName="opacity" to="1" begin="1.3s" fill="freeze"/>{suelto(uid + "s", sc, enc, dur)}</g>'
    detras = "".join(llamarada(uid, x, 1330, s, 20 + i) for i, (x, s) in enumerate(((180, 2.2), (840, 2.4), (512, 3.4))))
    detras = anim("translate", [0, 0.9], ["0 500", "0 0"], dur, detras)
    columna_ = "".join(llamarada(uid + "c", x, 1420, s, 80 + i) for i, (x, s) in enumerate(((330, 4.2), (700, 4.4), (512, 5.6))))
    columna_ = se_va(anim("translate", [0, 0.6, 1.3], ["0 900", "0 700", "0 0"], dur, columna_, ARRANCA), 1.35, 0.55)
    bajas = llama(uid + "f", 70, 1450, 1.9, 90) + llama(uid + "g", 960, 1450, 2.0, 93)
    return Plano(uid, dur, escena, detras=detras, actores=[(antes + despues, None)], delante=columna_ + bajas,
                 atmosfera=chispas(101, 60) + destello(1.3, "#fff1a0", 0.95, 0.6),
                 vineta=0.55, foco=(512, 700), t_foto=2.6)


def S011():
    """Detalle: el puño con el arpón; en la hoja se refleja Sub-Zero, su única idea."""
    uid, dur = "S011", DUR["S011"]
    fondo = fondo_liso("#190709", uid, "#d8501a", 512, 1100)
    medio = llama(uid, 110, 1420, 1.8, 3) + llama(uid, 930, 1420, 2.0, 6)
    hoja_d = "M 420 700 L 300 620 L 512 190 L 724 620 L 604 700 Z"
    cid = f"{uid}hoja"
    cara_ = figura(SUBZERO, POSES["de_pie"], 512, 1640, 1.75, uid + "rf", 0, "furia")
    hoja = (p_(hoja_d, "#cdd4e2", 14) + p_("M 512 190 L 724 620 L 604 700 L 512 700 Z", "#aab3c6", 0)
            + f'<clipPath id="{cid}"><path d="M 420 690 L 318 614 L 512 225 L 706 614 L 604 690 Z"/></clipPath>'
            + f'<g clip-path="url(#{cid})">'
            + aparece(tenido(cara_, uid + "rf", "#9fdcff", 0.95), 0.9, 0.5) + "</g>"
            + p_(hoja_d, "none", 14) + p_("M 500 240 L 356 560", borde=18, color="#ffffff", op=0.85))
    mango = (r(452, 690, 120, 70, "#8a6a3a", 10, 16) + r(470, 750, 84, 300, "#4a2a1c", 10, 20)
             + "".join(p_(f"M 470 {y} L 554 {y + 34} M 554 {y} L 470 {y + 34}", borde=9, color="#e0b668") for y in (780, 850, 920, 990))
             + '<circle cx="512" cy="1100" r="62" fill="none" stroke="#0f0e26" stroke-width="40"/><circle cx="512" cy="1100" r="62" fill="none" stroke="#e0b668" stroke-width="20"/>')
    cuerda = (p_("M 512 1162 C 520 1320 250 1260 200 1420 S 260 1560 140 1600", borde=40)
              + p_("M 512 1162 C 520 1320 250 1260 200 1420 S 260 1560 140 1600", borde=22, color="#e0b668"))
    dedos = union([((430, 850), 54, (590, 862), 48), ((428, 945), 54, (594, 955), 48), ((436, 1038), 50, (582, 1046), 44)], "#35303c", 10)
    pulgar = union([((630, 960), 66, (590, 800), 46), ((590, 800), 46, (520, 778), 40)], "#3f3947", 10)
    antebrazo = G(union([((720, 1100), 130, (1150, 1500), 170)], NEGRO, 12),
                  union([((690, 1070), 138, (900, 1270), 150)], AMARILLO, 12),
                  union([((650, 930), 110, (720, 1100), 118)], "#35303c", 10))
    pieza = cuerda + hoja + mango + escribir([G(antebrazo, dedos, pulgar)])
    mueve = anim("translate", [0, 0.45, 2.0, 2.45], ["-120 260", "0 0", "0 0", "26 -70"], dur, pieza)
    brillo = aparece(en(p_("M 0 -90 L 14 -14 L 90 0 L 14 14 L 0 90 L -14 14 L -90 0 L -14 -14 Z", "#ffffff", 4), 512, 215), 0.45, 0.15)
    brillo = se_va(brillo, 1.1, 0.4)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(mueve + brillo, None)],
                 atmosfera=chispas(111, 44) + destello(2.3, "#ffd070", 0.5, 0.4), vineta=0.66, foco=(512, 600), t_foto=1.8)


def S012():
    """General: el torneo; el arpón cruza la arena y Sub-Zero cae entre fuego."""
    uid, dur = "S012", DUR["S012"]
    escena = torneo(uid, 840)
    lanzar = POSES["punetazo"].con(brazo_b=((26, 78), (10, 90)), mano_b="puno")
    sc = Actor(SCORPION, POSES["punetazo"].con(brazo_b=((90, -20), (160, -10))), Vista(giro=46), "furia", borde="#ffb03a", luz=1, respira=False,
               claves=[(0.25, {}), (0.6, {"pose": lanzar})])
    encaja = POSES["de_pie"].con(brazo_a=((70, 20), (110, 30)), brazo_b=((60, 20), (90, 30)), mano_a="abierta", mano_b="abierta", torso=-22)
    sz = Actor(SUBZERO, POSES["decidido"], Vista(giro=-40), "determinacion", borde="#bfefff", claves=[
        (1.1, {}), (1.45, {"pose": encaja, "expresion": "dolor"})])
    e_a, e_b = Encuadre(236, 1190, 0.72), Encuadre(690, 1190, 0.72)
    p0 = e_a.punto(rig.Esqueleto(SCORPION, lanzar, sc.vista).marca("mano_b"))
    p1 = e_b.punto(rig.Esqueleto(SUBZERO, POSES["decidido"], sz.vista).marca("pecho"))
    cuerda = arpon(p0, (p1[0] - 70, p1[1]), 0.55, 1.1, dur, 0.85)
    cuerda = se_va(aparece(cuerda, 0.5, 0.05), 1.5, 0.3)
    vivo = f'<g>{suelto(uid + "z", sz, e_b, dur)}<set attributeName="opacity" to="0" begin="1.55s" fill="freeze"/></g>'
    sombra = silueta(figura(SUBZERO, encaja, 0, 300, 0.72, uid + "cz", -40, "dolor", respira=False), uid + "cz", "#12060e")
    sombra = en(sombra, 0, -300)
    cae = (f'<g transform="translate(690 1190)"><g>' + transforma("translate", [0, 1.8, 2.8], ["0 0", "0 0", "-190 -20"], dur, ARRANCA)
           + "<g>" + transforma("rotate", [0, 1.8, 2.8], ["0", "0", "84"], dur, ARRANCA)
           + sombra + "</g></g></g>")
    cae = atm.brillo(uid + "sb", 700, 1080, 260, 260, "#ff8a2a", 0.7) + cae
    cae = f'<g opacity="0"><set attributeName="opacity" to="1" begin="1.55s" fill="freeze"/>{se_va(cae, 3.4, 0.35)}</g>'
    fuego = (estallido(uid, p1[0], p1[1] + 20, 0.5, 1.2)
             + aparece(llama(uid, 640, 1225, 0.9, 33) + llama(uid, 860, 1215, 0.9, 36), 1.9, 0.4))
    fuego = f'<g>{se_va(fuego, 1.7, 0.5)}</g>' + aparece(llama(uid + "r", 650, 1225, 0.8, 38) + llama(uid + "r", 850, 1215, 0.8, 39), 2.9, 0.6)
    return Plano(uid, dur, escena, actores=[(sc, e_a, entra(dur, -140, 0)), (vivo + cae, None)], delante=cuerda + fuego,
                 atmosfera=destello(1.2, "#ffd070", 0.8, 0.45),
                 rotulos=[rotulo("EL TORNEO", 320, 96, t=0.15, caja=ROJO)],
                 vineta=0.55, foco=(512, 800), t_foto=1.02)


def S013():
    """Primer plano: ganó, pero las almas de los suyos siguen flotando a su alrededor."""
    uid, dur = "S013", DUR["S013"]
    escena = esc.desenfocar(torneo(uid, 1000), uid, 7)
    animas = almas(13, ((225, 940, 0.82, ESPOSA), (800, 950, 0.66, HIJO), (512, 560, 0.4, HANZO.con(nombre="anciano", pelo=("engominado", "#e8e8f0")))), op=0.82)
    base = POSES["de_pie"].con(cabeza_baja=2)
    sc = Actor(SCORPION, base, Vista(giro=10), "determinacion", borde="#bfe8ff", luz=-1, claves=[
        (0.5, {}), (1.2, {"expresion": "tristeza", "pose": base.con(cabeza_giro=-24, cabeza_ladeo=-6)}),
        (2.2, {"pose": base.con(cabeza_giro=4, cabeza_baja=8, cabeza_ladeo=5)})])
    enc = encuadrar("primer", sc.esqueleto(), x=520, ajuste=0.55, dy=560)
    return Plano(uid, dur, escena, detras=aparece(animas, 0.15, 0.8), actores=[(sc, enc, entra(dur, 0, 70))],
                 atmosfera=atm.niebla(uid, 13, 1280, "#bfe8ff", 0.45, 6, 90) + atm.polvo(131, 34, "#dff4ff", 250, 1300, 0.8),
                 vineta=0.66, foco=(512, 800), t_foto=2.0)


def S014():
    """Contrapicado desde atrás: Scorpion hinca la rodilla ante Quan Chi, que le manda desde arriba."""
    uid, dur = "S014", DUR["S014"]
    escena = torneo(uid, 980)
    grada = (p_("M 250 1180 L 320 940 H 800 L 870 1180 Z", "#3a2430", 9) + p_("M 320 940 H 800", borde=14, color="#d8a23a")
             + antorcha(uid, 940, 760, 0.8, 81))
    base = POSES["de_pie"].con(brazo_a=((20, 0), (10, 10)))
    orden = base.con(brazo_a=((20, 66), (30, 86)), mano_a="senala", cabeza_baja=14)
    qc = Actor(QUAN, base, Vista(giro=-8, picado=-16), "desprecio", (0, 0.6), borde=VERDE, claves=[
        (0.4, {}), (1.1, {"pose": orden}), (2.4, {"pose": orden.con(cabeza_ladeo=7), "expresion": "determinacion"})])
    e_q = Encuadre(575, 960, 0.82)
    q = punto(qc, e_q, "pecho")
    manto = capa(q[0], q[1] - 70, 330, 470, "#3a1a3a")
    rod = POSES["de_pie"].con(pierna_a=((6, 84), (2, 0)), pierna_b=((6, -6), (2, -90)), torso=8,
                              brazo_a=((10, 10), (-10, 40)), brazo_b=((14, 40), (-20, 60)), mano_a="puno", mano_b="puno")
    sc = Actor(SCORPION, rod, Vista(giro=104), "neutral", borde="#ff8a2a", luz=1, claves=[
        (1.4, {}), (2.1, {"pose": rod.con(cabeza_baja=14, torso=24)})])
    return Plano(uid, dur, escena, detras=grada + atm.brillo(uid + "q", 575, 560, 330, 440, VERDE, 0.45) + manto,
                 actores=[(qc, e_q), (sc, Encuadre(285, 1340, 0.96), entra(dur, -100, 0))],
                 atmosfera=atm.niebla(uid, 14, 1340, "#3ddc7a", 0.3, 5) + atm.polvo(141, 26, "#a8ffc4", 300, 1200, 0.7),
                 vineta=0.62, foco=(560, 640), t_foto=1.8)


def S015():
    """Sobre el hombro: Scorpion mira a los Lin Kuei en la nieve y aprieta el puño."""
    uid, dur = "S015", DUR["S015"]
    hz = 700
    fondo = (cielo(uid, hz, [(0, "#08102c"), (0.6, "#2a4a7a"), (1, "#9ac0e0")]) + montes(hz, 41, 300, "#1c3054")
             + casa(520, hz + 20, 0.9, "#24406a", "#12203c", "#bfefff"))
    medio = r(esc.X0, hz, esc.X1 - esc.X0, H, "#c8dcf0", 7)
    for y in (780, 900, 1080):
        medio += p_(f"M -140 {y} Q 300 {y - 40} 620 {y} T 1180 {y - 10}", borde=6, color="#9ab8d8")
    filas = ""
    for i, (x, y, s, t) in enumerate(((470, 830, 0.46, 0.1), (850, 850, 0.48, 0.3), (640, 960, 0.66, 0.5))):
        fig = figura(LINKUEI, POSES["brazos_cruzados"] if i == 2 else POSES["decidido"], x, y, s, uid + f"l{i}", -8, "furia")
        filas += f'<ellipse cx="{x}" cy="{y + 6}" rx="{f(120 * s)}" ry="{f(20 * s)}" fill="#6a8ab0"/>'
        filas += aparece(anim("translate", [t, t + 0.7], ["60 -20", "0 0"], dur, fig), t, 0.3)
    puno = POSES["decidido"].con(brazo_b=((64, 20), (170, 20)), mano_b="puno")
    sc = Actor(SCORPION, POSES["decidido"], Vista(giro=166), "furia", borde="#bfe8ff", luz=1, claves=[
        (0.8, {}), (1.5, {"pose": puno.con(cabeza_giro=-10)})])
    e = Encuadre(350, 1640, 1.28)
    m = e.punto(rig.Esqueleto(SCORPION, puno, sc.vista).marca("mano_b"))
    m = (max(150, min(m[0], 800)), m[1])
    fuego = aparece(llama(uid, m[0], m[1] + 40, 0.62, 44), 1.4, 0.25)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=filas, actores=[(sc, e, entra(dur, -120, 40))], delante=fuego,
                 atmosfera=nieve(151, 50), vineta=0.6, foco=(560, 760), t_foto=2.1)


def S016():
    """La verdad: en el humo verde es Quan Chi quien está tras los suyos; Scorpion abre los ojos."""
    uid, dur = "S016", DUR["S016"]
    fondo = fondo_liso("#07100f", uid, "#1f7a52", 512, 560)
    qc = figura(QUAN, POSES["de_pie"].con(brazo_a=((60, 40), (100, 80)), brazo_b=((60, 40), (100, 80)), mano_a="abierta", mano_b="abierta",
                                          cabeza_baja=10), 512, 1250, 1.12, uid + "qc", 0, "desprecio")
    culpable = tenido(qc, uid + "qc", "#9aff8a", 0.95) + magia(uid + "a", 210, 640, 0.6) + magia(uid + "b", 815, 640, 0.6)
    madre = figura(ESPOSA, POSES["de_pie"].con(brazo_b=((30, 30), (-30, 70)), cabeza_ladeo=10), 290, 940, 0.56, uid + "es", 14, "miedo")
    nino = figura(HIJO, POSES["de_pie"], 745, 945, 0.42, uid + "hi", -14, "miedo")
    suyos = silueta(madre, uid + "es", "#06140e", 0.96) + silueta(nino, uid + "hi", "#06140e", 0.96)
    medio = (atm.humo(uid, 120, 1100, "#2aa860", 7, 800, 3.8, 2.6) + atm.humo(uid, 900, 1100, "#2aa860", 7, 800, 4.4, 2.6)
             + aparece(anim("translate", [0.9, 1.9], ["0 70", "0 0"], dur, culpable), 0.9, 0.9)
             + aparece(suyos, 0.2, 0.6))
    base = POSES["de_pie"].con(cabeza_baja=6)
    sc = Actor(SCORPION, base.con(cabeza_giro=14), Vista(giro=4), "tristeza", borde=VERDE, luz=-1, parpadeos=(0.7,), claves=[
        (1.6, {}), (2.1, {"expresion": "sorpresa", "pose": base.con(cabeza_baja=-4)}),
        (2.9, {}), (3.4, {"expresion": "furia", "pose": base.con(cabeza_baja=8)})])
    enc = encuadrar("primerisimo", sc.esqueleto(), x=512, ajuste=0.42, dy=730)
    ira = aparece(llamarada(uid, 60, 1500, 2.4, 7) + llamarada(uid, 970, 1500, 2.6, 8), 3.2, 0.5)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(sc, enc)], delante=ira,
                 atmosfera=destello(2.1, "#d8ffe4", 0.6, 0.4) + destello(3.3, "#ff7a1f", 0.5, 0.5) + atm.polvo(161, 30, "#a8ffc4", 250, 1300, 0.7),
                 rotulos=[rotulo("LA MENTIRA", 300, 92, t=2.7, caja="#2f9a5a")],
                 vineta=0.66, foco=(512, 800), t_foto=3.8)


def S017():
    """General: Quan Chi, gigante, mueve como a una marioneta a un Scorpion que arde de rabia."""
    uid, dur = "S017", DUR["S017"]
    escena = templo(uid, 920)
    mueve = POSES["de_pie"].con(brazo_a=((80, 30), (112, 60)), brazo_b=((80, 30), (112, 60)), mano_a="abierta", mano_b="abierta", cabeza_baja=14)
    sube = mueve.con(brazo_a=((94, 30), (150, 50)), cabeza_ladeo=-7)
    baja = mueve.con(brazo_b=((94, 30), (150, 50)), cabeza_ladeo=7)
    qc = Actor(QUAN, mueve, Vista(giro=0), "desprecio", (0, 0.7), borde=VERDE, respira=False, claves=[
        (0.5, {"pose": sube}), (1.3, {"pose": baja}), (2.1, {"pose": sube, "expresion": "feliz"}), (2.9, {"pose": baja}), (3.7, {"pose": mueve})])
    e_q = Encuadre(512, 1080, 1.04)
    manos = [e_q.punto(rig.Esqueleto(QUAN, mueve, qc.vista).marca(m)) for m in ("mano_a", "mano_b")]
    rabia = POSES["decidido"].con(brazo_a=((70, 20), (130, 30)), brazo_b=((70, 20), (130, 30)), cabeza_baja=-6, torso=-4)
    agacha = POSES["decidido"].con(torso=14, cabeza_baja=12)
    sc = Actor(SCORPION, agacha, Vista(giro=0), "furia", borde="#ffb03a", luz=1, respira=False, claves=[
        (0.5, {"pose": rabia}), (1.3, {"pose": agacha}), (2.1, {"pose": rabia}), (2.9, {"pose": agacha}), (3.6, {"pose": rabia})])
    e_s = Encuadre(512, 1215, 0.58)
    hilos = ""
    fines = [e_s.punto(rig.Esqueleto(SCORPION, rabia, sc.vista).marca(m)) for m in ("mano_a", "mano_b")]
    for (x0, y0), (x1, y1) in zip(manos, fines):
        for dx in (-22, 22):
            d = f"M {f(x0 + dx)} {f(y0 + 16)} Q {f((x0 + x1) / 2 + dx * 2)} {f((y0 + y1) / 2 + 60)} {f(x1)} {f(y1)}"
            hilos += p_(d, borde=12, color="#1f8a4a", op=0.6) + p_(d, borde=5, color="#d8ffe4")
    orbes = magia(uid + "a", manos[0][0] - 10, manos[0][1] - 20, 0.6) + magia(uid + "b", manos[1][0] + 10, manos[1][1] - 20, 0.6)
    fuego = llama(uid, 390, 1240, 0.9, 71) + llama(uid, 640, 1240, 1.0, 74) + llama(uid, 512, 1250, 1.5, 77)
    gigante = suelto(uid + "q", qc, e_q, dur)
    peque = suelto(uid + "s", sc, e_s, dur)
    tiembla = ciclo("translate", ["0 0", "5 -3", "-4 3", "0 0"], 0.22)
    return Plano(uid, dur, escena, detras=atm.brillo(uid + "q", 512, 560, 520, 560, "#2aa860", 0.6) + gigante,
                 actores=[(anim("translate", [0, 0.6], ["0 120", "0 0"], dur, fuego + f"<g>{tiembla}{peque}</g>"), None)],
                 delante=aparece(hilos + orbes, 0.5, 0.4),
                 atmosfera=chispas(171, 34) + atm.niebla(uid, 17, 1300, "#3ddc7a", 0.35, 5),
                 vineta=0.6, foco=(512, 760), t_foto=2.3)


def S018():
    """Scorpion salta sobre Quan Chi con el arpón; estalla el fuego y la silueta del hechicero cae."""
    uid, dur = "S018", DUR["S018"]
    escena = templo(uid, 900)
    teme = POSES["de_pie"].con(brazo_a=((50, 50), (130, 60)), brazo_b=((40, 40), (100, 70)), mano_a="abierta", mano_b="abierta", torso=-14)
    qc = Actor(QUAN, POSES["de_pie"], Vista(giro=-30), "desprecio", borde="#ff8a2a", claves=[
        (0.5, {}), (1.1, {"pose": teme, "expresion": "miedo"})])
    e_q = Encuadre(742, 1205, 0.82)
    salta = POSES["correr"].con(brazo_a=((100, -20), (160, -10)), brazo_b=((20, 80), (6, 90)), mano_b="puno")
    golpea = salta.con(brazo_a=((40, 70), (20, 100)), mano_a="puno")
    sc = Actor(SCORPION, salta, Vista(giro=56), "furia", borde="#ffb03a", luz=1, respira=False, claves=[
        (0.9, {}), (1.5, {"pose": golpea}), (3.0, {"pose": golpea}), (3.8, {"pose": POSES["decidido"].con(cabeza_baja=12), "expresion": "determinacion"})])
    vuelo = transforma("translate", [0, 0.9, 1.7, 3.0, 3.8], ["-330 120", "-60 -190", "0 -90", "0 -90", "0 40"], dur, SUAVE)
    e_s = Encuadre(285, 1150, 0.82)
    p0 = e_s.punto(rig.Esqueleto(SCORPION, salta, sc.vista).marca("mano_b"))
    p0 = (p0[0] - 30, p0[1] - 150)
    cuerda = arpon(p0, (690, 740), 1.2, 1.7, dur, 0.9)
    cuerda = se_va(aparece(cuerda, 1.2, 0.05), 2.1, 0.3)
    vivo = f'<g>{suelto(uid + "q", qc, e_q, dur)}<set attributeName="opacity" to="0" begin="2.0s" fill="freeze"/></g>'
    sombra = silueta(figura(QUAN, teme.con(torso=-26), 0, 330, 0.82, uid + "cq", -30, "miedo", respira=False), uid + "cq", "#14080c")
    cae = (f'<g transform="translate(742 875)"><g>' + transforma("translate", [0, 2.4, 4.2], ["0 0", "0 0", "110 420"], dur, ARRANCA)
           + "<g>" + transforma("rotate", [0, 2.4, 4.2], ["0", "0", "74"], dur, ARRANCA) + sombra + "</g></g></g>")
    cae = f'<g opacity="0"><set attributeName="opacity" to="1" begin="2.0s" fill="freeze"/>{cae}</g>'
    fuego = f'<g>{se_va(estallido(uid, 715, 780, 0.86, 1.75), 2.7, 0.9)}</g>'
    llamas = aparece(llama(uid + "z", 640, 1240, 1.2, 51) + llama(uid + "z", 860, 1250, 1.5, 54), 2.2, 0.5)
    return Plano(uid, dur, escena, detras=fuego, actores=[(vivo + cae, None), (sc, e_s, vuelo)], delante=cuerda + llamas,
                 atmosfera=chispas(181, 50) + destello(1.75, "#fff1a0", 0.95, 0.55),
                 vineta=0.55, foco=(560, 760), t_foto=2.9)


def S019():
    """Medio a dos: Scorpion y el nuevo Sub-Zero, más joven, se inclinan en señal de paz."""
    uid, dur = "S019", DUR["S019"]
    hz = 900
    fondo = (cielo(uid, hz, [(0, "#2a3a7a"), (0.55, "#e89a7a"), (1, "#ffe0a8")]) + atm.brillo(uid + "sol", 512, 620, 420, 420, "#fff1c0", 0.9)
             + '<circle cx="512" cy="640" r="130" fill="#fff0c4"/>' + montes(hz, 51, 220, "#5a4a7a"))
    medio = (r(esc.X0, hz, esc.X1 - esc.X0, H, "#4a4058", 7) + columna(70, hz + 60, 520, 80, "#7a6a80", True) + columna(960, hz + 40, 440, 70, "#7a6a80", True))
    pie = POSES["de_pie"]
    respeto = pie.con(brazo_a=((22, 40), (-64, 62)), brazo_b=((22, 40), (-64, 62)), mano_a="puno", mano_b="abierta", cabeza_baja=12, torso=14)
    sc = Actor(SCORPION, pie, Vista(giro=34), "determinacion", borde="#ffb03a", luz=1, claves=[
        (0.7, {}), (1.5, {"pose": respeto, "expresion": "neutral"}), (2.7, {"pose": respeto}), (3.4, {"pose": pie})])
    kl = Actor(JOVEN, pie, Vista(giro=-34), "determinacion", borde="#bfefff", luz=-1, claves=[
        (1.0, {}), (1.9, {"pose": respeto, "expresion": "neutral"}), (2.9, {"pose": respeto}), (3.6, {"pose": pie, "expresion": "feliz"})])
    e_s = encuadrar("medio", rig.Esqueleto(SCORPION, pie, sc.vista), x=292, ajuste=0.74, dy=250)
    e_k = encuadrar("medio", rig.Esqueleto(JOVEN, pie, kl.vista), x=732, ajuste=0.74, dy=270)
    detras = (atm.brillo(uid + "f", 250, 900, 260, 420, "#ff7a1f", 0.55) + atm.brillo(uid + "h", 780, 900, 260, 420, "#6fd6ff", 0.65))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=detras,
                 actores=[(sc, e_s, entra(dur, -130, 0)), (kl, e_k, entra(dur, 130, 0))],
                 atmosfera=chispas(191, 18) + nieve(192, 22),
                 rotulos=[rotulo("KUAI LIANG", 320, 92, t=0.5, caja=AZUL)],
                 vineta=0.5, foco=(512, 760), t_foto=2.5)


def S020():
    """Cierre: pantalla partida, fuego contra hielo, los dos miran a quien ve."""
    uid, dur = "S020", DUR["S020"]
    linea = "M 590 -100 L 434 1636"
    base = POSES["de_pie"].con(cabeza_baja=4)
    sc = Actor(SCORPION, base, Vista(giro=14), "determinacion", (0.4, 0), borde="#ffb03a", luz=1, claves=[
        (1.0, {}), (1.7, {"pose": base.con(cabeza_giro=-12), "mirada": (0, 0), "expresion": "neutral"})])
    kl = Actor(JOVEN, base, Vista(giro=-14), "neutral", (-0.4, 0), borde="#bfefff", luz=-1, parpadeos=(0.8, 2.6), claves=[
        (1.4, {}), (2.1, {"pose": base.con(cabeza_giro=12), "mirada": (0, 0), "expresion": "tristeza"}), (3.3, {"expresion": "neutral"})])
    mitades = ""
    for lado, actor, x, fondo, fx in (
            ("i", sc, 300, fondo_liso("#2a0808", uid + "i", "#ff6a1a", 260, 760), llama(uid, 150, 1400, 2.2, 4) + llama(uid, 430, 1450, 1.8, 7)),
            ("d", kl, 724, fondo_liso("#07162c", uid + "d", "#3ab0ff", 770, 760), picos(12, 480, 1080, 1420, 430, 7))):
        cid = f"{uid}{lado}"
        clip = "M -200 -200 H 592 L 432 1700 H -200 Z" if lado == "i" else "M 592 -200 H 1200 V 1700 H 432 Z"
        enc = encuadrar("primer", rig.Esqueleto(actor.personaje, base, actor.vista), x=x, ajuste=0.53, dy=300)
        desde = "-260 0" if lado == "i" else "260 0"
        mitades += (f'<clipPath id="{cid}"><path d="{clip}"/></clipPath><g clip-path="url(#{cid})">{fondo}{fx}'
                    + anim("translate", [0, 0.5], [desde, "0 0"], dur, suelto(uid + lado, actor, enc, dur)) + "</g>")
    raya = p_(linea, borde=30) + p_(linea, borde=12, color="#ffffff")
    return Plano(uid, dur, None, actores=[(mitades + raya, None)],
                 atmosfera=chispas(201, 24) + nieve(202, 24) + destello(0.45, "#ffffff", 0.7, 0.35),
                 rotulos=[rotulo("¿PERDÓN O\nVENGANZA?", 340, 80, t=1.6)],
                 vineta=0.55, foco=(512, 760), t_foto=2.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 21)}


# ================================================================ hojas de reparto

HOJAS = ("scorpion", "subzero", "subzero_joven", "quan_chi", "familia")


def hoja_personaje(nombre):
    suelo, quieto = 1270, POSES["de_pie"]
    fondo_ = ""
    if nombre == "familia":
        cuerpo = (figura(ESPOSA, quieto, 370, suelo, 1.14, "hes", 10, "feliz")
                  + figura(HIJO, quieto, 690, suelo, 0.76, "hhi", -10, "feliz"))
        sombra = 330
    elif nombre == "scorpion":
        # de ninja y, en pequeño, el hombre que fue
        cuerpo = (figura(SCORPION, POSES["decidido"], 420, suelo, 1.14, "hsc", 10, "determinacion")
                  + figura(HANZO, quieto, 832, suelo, 0.72, "hhz", -14, "neutral"))
        mano = rig.Esqueleto(SCORPION, POSES["decidido"], Vista(giro=10)).marca("mano_b")
        x, y = 420 + mano[0] * 1.14, suelo + mano[1] * 1.14
        cuerpo += (p_(f"M {x} {y} C {x + 110} {y + 60} {x} {y + 250} {x + 80} {y + 290}", borde=18)
                   + p_(f"M {x} {y} C {x + 110} {y + 60} {x} {y + 250} {x + 80} {y + 290}", borde=9, color="#e0b668")
                   + en(p_("M 0 -10 L 40 -34 L 122 0 L 40 34 L 0 10 Z", "#d5dae6", 7), x + 80, y + 290))
        sombra = 320
    else:
        p, expr, s = {"subzero": (SUBZERO, "determinacion", 1.18), "subzero_joven": (JOVEN, "neutral", 1.22),
                      "quan_chi": (QUAN, "desprecio", 1.16)}[nombre]
        cuerpo = figura(p, quieto, 512, suelo, s, "h" + nombre, 10, expr)
        if nombre == "quan_chi":
            fondo_ = capa(512, suelo - int(470 * s), 320, int(450 * s), "#3a1a3a")
        sombra = 250
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#eef0f4"/>'
            f'<ellipse cx="512" cy="1282" rx="{sombra}" ry="34" fill="#cfd3dc"/>{fondo_}{cuerpo}</svg>')


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
    planos = [a for a in argv if a in PLANOS] or ([] if argv else list(PLANOS))
    hojas = [a for a in argv if a in HOJAS] or ([] if argv else list(HOJAS))
    with render.Navegador() as nav:
        for n in planos:
            plano = PLANOS[n]()
            svg = SALIDA / f"{n}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            render.png(nav, svg, SALIDA / f"{n}.png", plano.foto())
            print(n, "ok", flush=True)
        for n in hojas:
            tmp = SALIDA / f"_{n}.svg"
            tmp.write_text(hoja_personaje(n), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{n}.png", 0)
            tmp.unlink()
            print(n, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
