"""
«Assassin's Creed II: la historia de Ezio»: 19 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/ezio.py                  # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/ezio.py S003 mario hoja  # algo suelto

Salida: data/ilustraciones/assassins_creed_2_la_historia_de_ezio/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
"""
import json
import math
import random
import sys
from dataclasses import replace
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, escenarios as esc, render, rig  # noqa: E402
from v2.base import N, G, H, W, TINTA, f, oscuro, claro, mezcla, capsula, escribir, transforma, ciclo, lerp, suave, LLEGA, ARRANCA, SUAVE  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "assassins_creed_2_la_historia_de_ezio"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-30" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
ORO = "#e8b43c"
TERRA = "#c25a34"
ROJO = "#b8262c"
CREMA = "#f6ead2"
ACERO = "#aeb6c6"
CUERO = "#6e4327"
MADERA = "#5a3423"


# ================================================================ reparto

EZIO = Personaje("ezio", piel="#e2ab85", pelo=("coleta", "#4a2a18"), ojos="#6a4222", superior="jubon",
                 color="#8e2b34", interior="#f3e6c8", pantalon="#2e3350", zapatos="#4a2a1a",
                 mandibula="cuadrada", corpulencia=1.02, accesorios=("cicatriz_labio",))
ASESINO = EZIO.con(superior="tunica", color="#f2eee4", interior="#cfc6b4", pantalon="#4a3b36",
                   zapatos="#3a2316", accesorios=("cicatriz_labio", "capucha"), barba="sombra")
GIOVANNI = Personaje("giovanni", piel="#d9a37e", pelo=("corto", "#3a2b24"), ojos="#4a3222", superior="jubon",
                     color="#2f2a45", interior="#d8cdb4", pantalon="#221f33", zapatos="#1b1420",
                     mandibula="cuadrada", corpulencia=1.12, barba="completa", accesorios=("boina", "bigote", "canas"))
FEDERICO = Personaje("federico", piel="#e0a982", pelo=("raya", "#3b2214"), ojos="#5a3a20", superior="jubon",
                     color="#2f6a52", interior="#efe2c2", pantalon="#33291f", zapatos="#3a2316",
                     mandibula="cuadrada", corpulencia=1.05)
PETRUCCIO = Personaje("petruccio", piel="#f0c2a0", pelo=("rizos", "#6a3f1e"), ojos="#5a3a20", superior="jubon",
                      color="#c98a2e", interior="#f6ecd2", pantalon="#6a4a5a", zapatos="#4a2a1a",
                      mandibula="redonda", corpulencia=0.9)
MARIO = Personaje("mario", piel="#c98f68", pelo=("corto", "#2b1d17"), ojos="#3a2a1c", superior="armadura",
                  color="#8a8f9c", interior="#6a3a28", pantalon="#4a3b2c", zapatos="#2e1e14",
                  mandibula="cuadrada", corpulencia=1.34, barba="completa", accesorios=("bigote", "cicatriz_ojo"))
RODRIGO = Personaje("rodrigo", piel="#d6a184", pelo=("corto", "#a9a39a"), ojos="#4a4a3a", superior="sotana",
                    color="#b0222a", interior="#f4efe4", pantalon="#8a1a22", zapatos="#5a1018",
                    mandibula="redonda", corpulencia=1.22, accesorios=("nariz_grande", "solideo", "arrugas"))
PAPA = RODRIGO.con(color="#f4efe2", interior="#d8b45a", pantalon="#e4dccb", zapatos="#8a1a22",
                   accesorios=("nariz_grande", "tiara", "arrugas"))
MARIA = Personaje("maria", piel="#eec3a4", pelo=("melena", "#3e2416"), ojos="#4a3222", superior="vestido",
                  color="#5a3d70", interior="#e9dcc0", pantalon="#4a3060", zapatos="#2a1830",
                  mandibula="fina", corpulencia=0.86, accesorios=("velo",))
CLAUDIA = Personaje("claudia", piel="#f0c6a6", pelo=("melena", "#5a3018"), ojos="#5a3a20", superior="vestido",
                    color="#2f7a8a", interior="#f1e4c6", pantalon="#276070", zapatos="#1f3a44",
                    mandibula="fina", corpulencia=0.82, accesorios=("diadema",))
JUEZ = Personaje("juez", piel="#e6b898", pelo=("corto", "#6a5a4e"), ojos="#5a6a5a", superior="sotana",
                 color="#2a2430", interior="#c9a23c", pantalon="#1d1924", zapatos="#111016",
                 mandibula="fina", corpulencia=1.05, accesorios=("sombrero_juez", "perilla_gris"))
GUARDIA = Personaje("guardia", piel="#c9926c", pelo=("corto", "#241812"), superior="armadura",
                    color="#7c8292", interior="#8a2a2a", pantalon="#5a2222", zapatos="#1c1410",
                    corpulencia=1.12, barba="sombra", accesorios=("yelmo",))
TEMPLARIO = GUARDIA.con(nombre="templario", superior="tabardo", color="#efe9dc", interior="#8a8f9c",
                        pantalon="#4a4e5c", accesorios=("yelmo",))
RIVAL = Personaje("rival", piel="#e3b090", pelo=("melena", "#c08a3a"), ojos="#3a5a6a", superior="jubon",
                  color="#2b4f8a", interior="#e8dcc0", pantalon="#7a6a30", zapatos="#3a2316",
                  mandibula="fina", corpulencia=0.98)


# ================================================================ rasgos y ropa propios

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo


def _pelo_delante(p, psi, o):
    if "capucha" in p.accesorios:
        return G()
    if p.pelo[0] != "coleta":
        return _pelo_delante_base(p, psi, o)
    return _pelo_delante_base(p.con(pelo=("raya", p.pelo[1])), psi, o)


def _capucha_atras(p, psi):
    s = math.sin(psi)
    if math.cos(psi) < -0.3:                     # de espaldas: capucha en pico que cae sobre los hombros
        d = ("M -168 196 C -112 150 -100 108 -112 26 C -122 -86 -56 -142 4 -186 C 62 -142 124 -86 114 26 "
             "C 102 108 114 150 170 196 Q 70 210 4 282 Q -68 210 -168 196 Z")
        costura = "M 4 -182 Q -10 -40 4 120 Q 8 200 4 274 M -84 -62 Q -62 30 -80 112 M 88 -60 Q 68 30 86 112"
        ribete = "M -164 196 Q -68 210 4 280 Q 70 210 166 196"
        return G(N("path", d=d, fill=p.color, stroke=TINTA, stroke_width=7, stroke_linejoin="round"),
                 N("path", d=costura, fill="none", stroke=oscuro(p.color, 0.3), stroke_width=7, stroke_linecap="round"),
                 N("path", d=ribete, fill="none", stroke=ROJO, stroke_width=13, stroke_linecap="round", stroke_linejoin="round"))
    d = (f"M {f(-132 - 10 * s)} 112 C {f(-156)} -30 {f(-104)} -150 {f(10 * s)} -178 "
         f"C {f(104)} -150 {f(156)} -30 {f(132 - 10 * s)} 112 Q 0 150 {f(-132 - 10 * s)} 112 Z")
    return N("path", d=d, fill=oscuro(p.color, 0.24), stroke=TINTA, stroke_width=7, stroke_linejoin="round")


def _pelo_detras(p, psi):
    if "capucha" in p.accesorios:
        return _capucha_atras(p, psi)
    if p.pelo[0] != "coleta":
        return _pelo_detras_base(p, psi)
    s = math.sin(psi)
    x = -92 * s - 62 * math.cos(psi)
    cola = (f"M {f(x + 26)} -4 C {f(x - 52)} 6 {f(x - 66)} 70 {f(x - 34)} 124 C {f(x - 24)} 90 {f(x - 6)} 68 "
            f"{f(x + 34)} 44 Z")
    return G(N("path", d=cola, fill=p.pelo[1], stroke=TINTA, stroke_width=7, stroke_linejoin="round"),
             N("path", d=f"M {f(x + 2)} 6 L {f(x - 20)} 38", stroke=ROJO, stroke_width=15, stroke_linecap="round",
               fill="none"))


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    extra = [_accesorios_base(p, psi, o)]

    def camino(d, color, borde=1.0, op=1):
        return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=o * borde,
                 stroke_linejoin="round", stroke_linecap="round", opacity=op)

    def linea(d, color, ancho, op=1):
        return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
                 stroke_linejoin="round", opacity=op)

    if "cicatriz_labio" in ac:
        extra.append(linea(f"M {f(cx + 13)} 45 Q {f(cx + 20)} 56 {f(cx + 17)} 70", "#a8685a", o * 0.7, frente))
        extra.append(linea(f"M {f(cx + 12)} 52 l 13 -3", "#a8685a", o * 0.45, frente))
    if "cicatriz_ojo" in ac:
        x, k, vis = cara._proy(0.5, psi, 92)
        extra.append(linea(f"M {f(x - 8 * k)} -56 L {f(x + 12 * k)} 34", "#8e4a3c", o * 0.9, vis))
    if "nariz_grande" in ac:
        lado = 1 if s >= 0 else -1
        x = 82 * s
        d = (f"M {f(x - 7 * lado)} -16 C {f(x + 10 * s + 8 * lado)} 4 {f(x + 34 * s + 30 * lado)} 26 "
             f"{f(x + 36 * s + 22 * lado)} 44 C {f(x + 30 * s + 12 * lado)} 60 {f(x + 4 * s)} 54 {f(x - 20 * lado)} 45")
        extra.append(camino(d + " Z", p.piel, 0, frente))
        extra.append(linea(d, TINTA, o * 0.95, frente))
    if "bigote" in ac:
        d = (f"M {f(cx)} 36 C {f(cx - 20)} 30 {f(cx - 44)} 40 {f(cx - 52)} 66 C {f(cx - 32)} 52 {f(cx - 14)} 52 {f(cx)} 46 "
             f"C {f(cx + 14)} 52 {f(cx + 32)} 52 {f(cx + 52)} 66 C {f(cx + 44)} 40 {f(cx + 20)} 30 {f(cx)} 36 Z")
        extra.append(camino(d, p.pelo[1], 0.7, frente))
    if "perilla_gris" in ac:
        extra.append(camino(f"M {f(cx - 24)} 86 Q {f(cx)} 78 {f(cx + 24)} 86 Q {f(cx + 12)} 128 {f(cx)} 140 "
                            f"Q {f(cx - 12)} 128 {f(cx - 24)} 86 Z", "#8a8078", 0.8, frente))
    if "canas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 1.05, psi, 96)
            extra.append(linea(f"M {f(x)} -56 l {f(lado * 3)} 34", "#cfc9c2", o * 1.3, vis))
    if "arrugas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.45, psi, 88)
            extra.append(linea(f"M {f(x - 16 * k)} 24 q {f(16 * k)} 8 {f(32 * k)} 0", oscuro(p.piel, 0.34), o * 0.6, vis))
    if "boina" in ac:
        extra.append(camino(f"M {f(-118 + 6 * s)} -62 C {f(-132)} -146 {f(-30)} -158 {f(20 * s)} -148 C {f(90)} -152 {f(146)} -112 "
                            f"{f(116 + 6 * s)} -66 Q {f(20 * s)} -100 {f(-118 + 6 * s)} -62 Z", "#7a2230", 1.2))
        extra.append(N("circle", cx=44 + 50 * s, cy=-106, r=13, fill=ORO, stroke=TINTA, stroke_width=o))
    if "solideo" in ac:
        extra.append(camino(f"M {f(-80 + 10 * s)} -92 C {f(-66)} -150 {f(66)} -150 {f(80 + 10 * s)} -92 "
                            f"Q {f(10 * s)} -116 {f(-80 + 10 * s)} -92 Z", "#c8242e", 1.1))
    if "tiara" in ac:
        extra.append(camino(f"M {f(-92)} -74 C {f(-98)} -168 {f(-50)} -250 {f(0)} -268 C {f(50)} -250 {f(98)} -168 "
                            f"{f(92)} -74 Q {f(20 * s)} -110 {f(-92)} -74 Z", "#f7f1df", 1.2))
        for y, w in ((-98, 90), (-150, 78), (-202, 54)):
            d = f"M {f(-w)} {y + 8} Q {f(16 * s)} {y - 22} {f(w)} {y + 8}"
            extra.append(linea(d, TINTA, o * 2.6))
            extra.append(linea(d, ORO, o * 1.6))
            extra.append(N("circle", cx=30 * s, cy=y - 7, r=9, fill=ROJO, stroke=TINTA, stroke_width=o * 0.6))
        extra.append(N("circle", cx=0, cy=-276, r=15, fill=ORO, stroke=TINTA, stroke_width=o))
    if "sombrero_juez" in ac:
        extra.append(camino(f"M -96 -70 L -82 -176 Q {f(10 * s)} -204 82 -176 L 96 -70 Q {f(14 * s)} -108 -96 -70 Z", "#221c2a", 1.2))
        extra.append(linea(f"M -90 -88 Q {f(14 * s)} -122 90 -88", ORO, o * 1.5))
    if "yelmo" in ac:
        extra.append(camino(f"M -114 -40 C -122 -180 122 -180 114 -40 Q {f(30 * s)} -82 -114 -40 Z", "#9299a8", 1.2))
        extra.append(linea(f"M {f(12 * s)} -168 Q {f(34 * s)} -110 {f(60 * s)} -68", "#dfe4ee", o * 1.6, 0.8))
        extra.append(linea(f"M -112 -44 Q {f(30 * s)} -86 112 -44", "#5a6070", o * 2.2))
    if "velo" in ac:
        extra.append(camino(f"M -108 -30 C -120 -150 120 -150 108 -30 C 80 -92 {f(30 * s)} -100 {f(10 * s)} -92 "
                            f"C -40 -100 -84 -84 -108 -30 Z", "#d9cfe4", 1.0))
    if "diadema" in ac:
        d = f"M -90 -74 Q {f(20 * s)} -112 90 -74"
        extra.append(linea(d, TINTA, o * 2.4))
        extra.append(linea(d, ORO, o * 1.4))
    if "capucha" in ac:
        k = 40 * s
        borde = (f"M {f(-122 + 6 * s)} 108 C {f(-150)} -10 {f(-116)} -166 {f(12 * s)} -170 C {f(118)} -166 {f(150)} -10 {f(122 + 6 * s)} 108 "
                 f"L {f(92 + 14 * s)} 90 C {f(108 + 18 * s)} 10 {f(94 + 20 * s)} -52 {f(48 + k)} -66 "
                 f"Q {f(14 + k)} -72 {f(cx * 0.75)} -44 Q {f(-14 + k)} -72 {f(-48 + k)} -66 "
                 f"C {f(-94 + 20 * s)} -52 {f(-108 + 18 * s)} 10 {f(-92 + 14 * s)} 90 Z")
        sombra = (f"M {f(-94 + 20 * s)} -6 C {f(-84 + 24 * s)} -56 {f(-44 + k)} -66 {f(cx * 0.75)} -44 "
                  f"C {f(44 + k)} -66 {f(84 + 24 * s)} -56 {f(94 + 20 * s)} -6 C {f(60 + k)} -36 {f(-60 + k)} -36 {f(-94 + 20 * s)} -6 Z")
        extra.append(camino(sombra, "#3a2a4a", 0, 0.28 * frente))
        extra.append(camino(borde, p.color, 1.2))
        extra.append(linea(f"M {f(92 + 14 * s)} 90 C {f(108 + 18 * s)} 10 {f(94 + 20 * s)} -52 {f(48 + k)} -66 Q {f(14 + k)} -72 {f(cx * 0.75)} -44 "
                           f"Q {f(-14 + k)} -72 {f(-48 + k)} -66 C {f(-94 + 20 * s)} -52 {f(-108 + 18 * s)} 10 {f(-92 + 14 * s)} 90",
                           ROJO, o * 0.9))
        extra.append(linea(f"M {f(12 * s)} -166 Q {f(30 * s)} -116 {f(cx * 0.75)} -52", oscuro(p.color, 0.2), o * 0.8))
    return G(*extra)


def _falda(esq, color, hasta, ancho, o, abierta=False, ribete=ORO):
    """Faldón desde la cintura hasta las rodillas (1) o los tobillos (2)."""
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    fa, fb = esq.xy(esq.piernas3["a"][hasta]), esq.xy(esq.piernas3["b"][hasta])
    izq, der = (a, fa), (b, fb)
    if izq[0][0] > der[0][0]:
        izq, der = der, izq
    y0 = min(a[1], b[1]) - 16
    y1 = max(fa[1], fb[1]) + (6 if hasta == 2 else -6)
    x0, x1 = izq[0][0] - 28, der[0][0] + 28
    bx0, bx1 = min(izq[1][0], x0 + 10) - ancho, max(der[1][0], x1 - 10) + ancho
    mx = (x0 + x1) / 2
    pico = y0 + 30 if abierta else y1 + 12
    d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} Q {f((x1 + bx1) / 2 + 10)} {f((y0 + y1) / 2)} {f(bx1)} {f(y1)} "
         f"Q {f((bx1 + mx) / 2)} {f(y1 + 14)} {f(mx + (16 if abierta else 0))} {f(y1 + 6)} L {f(mx)} {f(pico)} "
         f"L {f(mx - (16 if abierta else 0))} {f(y1 + 6)} Q {f((bx0 + mx) / 2)} {f(y1 + 14)} {f(bx0)} {f(y1)} "
         f"Q {f((x0 + bx0) / 2 - 10)} {f((y0 + y1) / 2)} {f(x0)} {f(y0)} Z")
    pliegues = (f"M {f(x0 + 24)} {f(y0 + 24)} L {f((bx0 + mx) / 2 - 6)} {f(y1 - 4)} "
                f"M {f(x1 - 24)} {f(y0 + 24)} L {f((bx1 + mx) / 2 + 6)} {f(y1 - 4)}")
    orla = (f"M {f(bx0 + 4)} {f(y1 - 12)} Q {f((bx0 + mx) / 2)} {f(y1 + 2)} {f(mx - (20 if abierta else 0))} {f(y1 - 6)} "
            f"M {f(mx + (20 if abierta else 0))} {f(y1 - 6)} Q {f((bx1 + mx) / 2)} {f(y1 + 2)} {f(bx1 - 4)} {f(y1 - 12)}")
    return G(N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
             N("path", d=pliegues, fill="none", stroke=oscuro(color, 0.25), stroke_width=o * 1.2, stroke_linecap="round"),
             N("path", d=orla, fill="none", stroke=ribete, stroke_width=o * 1.6, stroke_linecap="round"))


def _faja(esq, o, color=ROJO, colgante=True):
    frente = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0
    hijos = [rig._trazo(esq, [(14, -1.55), (8, -0.6), (4, 0), (8, 0.6), (14, 1.55)], TINTA, 44),
             rig._trazo(esq, [(14, -1.55), (8, -0.6), (4, 0), (8, 0.6), (14, 1.55)], color, 34)]
    if colgante:
        q = esq.xy(esq._torso((24, -4, 58)))
        hijos.append(N("path", d=f"M {f(q[0] - 24)} {f(q[1])} L {f(q[0] + 24)} {f(q[1])} L {f(q[0] + 36)} {f(q[1] + 130)} "
                                 f"L {f(q[0] + 4)} {f(q[1] + 112)} L {f(q[0] - 24)} {f(q[1] + 134)} Z",
                       fill=color, stroke=TINTA, stroke_width=o, stroke_linejoin="round", opacity=frente))
        hijos.append(N("circle", cx=q[0] - 14, cy=q[1] - 4, r=19, fill=ACERO, stroke=TINTA, stroke_width=o, opacity=frente))
    return G(*hijos)


def _torso(esq, uid, o, luz):
    p = esq.p
    base = _torso_base(esq, uid, o, luz)
    t = p.superior
    if t == "jubon":
        falda = _falda(esq, p.color, 1, -2, o) if p.nombre == "giovanni" else _corto(esq, p.color, o)
        det = [rig._forma(esq, [(196, -0.6), (188, 0), (196, 0.6), (150, 0.02)], p.interior, o),
               rig._trazo(esq, [(196, -0.66), (148, 0), (196, 0.66)], ORO, 9),
               rig._trazo(esq, [(146, 0), (80, 0), (10, 0)], ORO, 7),
               rig._trazo(esq, [(166, -1.1), (90, -0.55), (18, -0.4)], oscuro(p.color, 0.35), o),
               rig._trazo(esq, [(166, 1.1), (90, 0.55), (18, 0.4)], oscuro(p.color, 0.35), o)]
        for h in (126, 96, 66, 36):
            q, v = rig._punto_torso(esq, h, 0.14)
            det.append(N("circle", cx=q[0], cy=q[1], r=6, fill=ORO, stroke=TINTA, stroke_width=2.5, opacity=v))
        cinto = [rig._trazo(esq, [(6, -1.55), (2, 0), (6, 1.55)], TINTA, 26),
                 rig._trazo(esq, [(6, -1.55), (2, 0), (6, 1.55)], CUERO, 17)]
        return G(falda, base, *det, *cinto)
    if t == "tunica":
        det = [rig._trazo(esq, [(190, -0.7), (120, 0.1), (30, 0.35)], oscuro(p.color, 0.3), o * 1.2),
               rig._trazo(esq, [(190, 0.7), (150, 0.25), (130, 0.05)], ROJO, 8),
               rig._trazo(esq, [(178, 1.2), (120, 0.2), (40, -0.9)], TINTA, 25),
               rig._trazo(esq, [(178, 1.2), (120, 0.2), (40, -0.9)], CUERO, 17)]
        q, v = rig._punto_torso(esq, 120, 0.2, 1.05)
        det.append(N("circle", cx=q[0], cy=q[1], r=14, fill=ACERO, stroke=TINTA, stroke_width=o * 0.8, opacity=v))
        return G(_falda(esq, p.color, 1, 14, o, True, ROJO), base, *det, _faja(esq, o))
    if t == "armadura":
        peto = rig._forma(esq, [(188, -0.55), (176, 0), (188, 0.55), (168, 1.1), (90, 1.0), (30, 0.6), (18, 0),
                                (30, -0.6), (90, -1.0), (168, -1.1)], p.color, o * 1.4)
        det = [peto, rig._trazo(esq, [(172, 0), (100, 0), (28, 0)], claro(p.color, 0.45), 9),
               rig._trazo(esq, [(120, -0.95), (102, 0), (120, 0.95)], oscuro(p.color, 0.35), o * 1.3),
               rig._trazo(esq, [(56, -0.75), (46, 0), (56, 0.75)], oscuro(p.color, 0.35), o * 1.3)]
        for lat in (-0.75, 0.75):
            q, v = rig._punto_torso(esq, 150, lat, 1.04)
            det.append(N("circle", cx=q[0], cy=q[1], r=8, fill=ORO, stroke=TINTA, stroke_width=3, opacity=v))
        return G(_falda(esq, p.interior, 1, -4, o), base, *det, _faja(esq, o, "#7a3a22", False))
    if t == "tabardo":
        cruz = [rig._trazo(esq, [(166, 0), (110, 0), (40, 0)], ROJO, 26),
                rig._trazo(esq, [(122, -0.75), (122, 0), (122, 0.75)], ROJO, 26)]
        return G(_falda(esq, p.color, 1, 6, o, False, ROJO), base, *cruz, _faja(esq, o, CUERO, False))
    if t == "sotana":
        muceta = rig._forma(esq, [(200, -0.9), (192, 0), (200, 0.9), (172, 1.45), (112, 1.2), (96, 0.5), (90, 0),
                                  (96, -0.5), (112, -1.2), (172, -1.45)],
                            claro(p.color, 0.08), o * 1.2)
        det = [muceta, rig._trazo(esq, [(190, 0), (140, 0), (94, 0)], p.interior, 7)]
        if "nariz_grande" in p.accesorios:
            det += [rig._trazo(esq, [(186, -0.5), (130, -0.2), (112, 0), (130, 0.2), (186, 0.5)], ORO, 7),
                    rig._trazo(esq, [(114, 0), (70, 0)], ORO, 10),
                    rig._trazo(esq, [(98, -0.22), (98, 0.22)], ORO, 10)]
        return G(_falda(esq, p.color, 2, 34, o, False, p.interior), base, *det,
                 rig._trazo(esq, [(20, -1.55), (16, 0), (20, 1.55)], p.interior, 14))
    if t == "vestido":
        det = [rig._trazo(esq, [(192, -0.8), (156, 0), (192, 0.8)], p.interior, 14),
               rig._trazo(esq, [(78, -1.5), (70, 0), (78, 1.5)], ORO, 12)]
        return G(_falda(esq, p.color, 2, 40, o), base, *det)
    return base


def _corto(esq, color, o):
    """El faldoncillo del jubón, hasta medio muslo."""
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    x0, x1 = min(a[0], b[0]) - 30, max(a[0], b[0]) + 30
    y0 = min(a[1], b[1]) - 16
    d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} L {f(x1 + 12)} {f(y0 + 74)} Q {f((x0 + x1) / 2)} {f(y0 + 98)} "
         f"{f(x0 - 12)} {f(y0 + 74)} Z")
    orla = f"M {f(x0 - 8)} {f(y0 + 64)} Q {f((x0 + x1) / 2)} {f(y0 + 88)} {f(x1 + 8)} {f(y0 + 64)}"
    return G(N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"),
             N("path", d=orla, fill="none", stroke=ORO, stroke_width=o * 1.5))


def _brazo(esq, n, o, luz):
    p = esq.p
    base = _brazo_base(esq, n, o, luz)
    t = p.superior
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    anc = 0.55 + 0.45 * p.corpulencia
    despues = []

    def cap(a, ra, b, rb, color, borde=1.0):
        return N("path", d=capsula(a, ra, b, rb), fill=color, stroke=TINTA, stroke_width=o * borde)

    if t == "jubon":
        a, b = lerp(H_, C, 0.08), lerp(H_, C, 0.52)
        despues.append(cap(a, 36 * anc, b, 27 * anc, p.color))
        despues.append(N("path", d=f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", stroke=p.interior, stroke_width=10,
                         stroke_linecap="round", fill="none"))
    elif t == "armadura":
        despues.append(cap(lerp(H_, C, 0.02), 38 * anc, lerp(H_, C, 0.4), 30 * anc, p.color, 1.3))
        despues.append(cap(lerp(C, M, 0.3), 21 * anc, lerp(C, M, 0.86), 18 * anc, claro(p.color, 0.1)))
    elif t in ("tunica", "sotana", "vestido"):
        despues.append(cap(lerp(C, M, 0.05), 23 * anc, lerp(C, M, 0.74), 27 * anc, p.color))
        if t == "tunica":
            despues.append(cap(lerp(C, M, 0.42), 23 * anc, lerp(C, M, 0.94), 19 * anc, CUERO, 1.1))
            a, b = lerp(C, M, 0.55), lerp(C, M, 0.82)
            despues.append(N("path", d=f"M {f(a[0] - 18)} {f(a[1])} L {f(a[0] + 18)} {f(a[1])} M {f(b[0] - 16)} {f(b[1])} L {f(b[0] + 16)} {f(b[1])}",
                             stroke=ACERO, stroke_width=6, stroke_linecap="round", fill="none"))
        else:
            despues.append(cap(lerp(C, M, 0.68), 28 * anc, lerp(C, M, 0.76), 28 * anc,
                               oscuro(p.color, 0.18) if t == "sotana" else ORO, 0.8))
    return G(base, *despues)


cara._accesorios = _accesorios
cara.pelo_delante = _pelo_delante
cara.pelo_detras = _pelo_detras
rig._torso = _torso
rig._brazo = _brazo


# ================================================================ utilidades

def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    """Escala alrededor de (cx, cy)."""
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, [str(v) for v in valores], dur,
                   f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas) + "</g>")


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def destello(t, color="#fff1c0", op=0.6, dur=0.3):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def t_(x, y, texto, tam, color=TINTA, borde=0, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="middle" font-family="\'Arial Black\', Arial" font-weight="900" '
            f'font-size="{tam}" fill="{color}"{b}{extra}>{texto}</text>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def silueta(svg, uid, color="#2a1422", op=1.0, mezcla_=1.0):
    """Todo lo de dentro tirando a un solo color: sombras y recuerdos."""
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    k = 1 - mezcla_
    m = " ".join(f"{k if j == 0 else 0} {k if j == 1 else 0} {k if j == 2 else 0} 0 {v * mezcla_:.3f}"
                 for j, v in enumerate(rgb)) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-300" y="-300" width="1700" height="2200" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def actor_suelto(uid, i, actor, enc, dur):
    return Plano(uid, dur)._actor(i, actor, enc)


def sombra(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#1a0a14" opacity="{op}"/>'


# ---------------------------------------------------------------- escenarios del Renacimiento

def cielo(uid, hz, paradas, sol=None, nubes="#ffd3a0", semilla=3):
    out = esc._grad(f"{uid}cielo", paradas) + r(esc.X0, -200, esc.X1 - esc.X0, hz + 220, f"url(#{uid}cielo)")
    if sol:
        x, y = sol
        out += atm.brillo(uid + "sol", x, y, 420, 420, "#ffe3a0", 0.85)
        out += f'<circle cx="{x}" cy="{y}" r="78" fill="#fff0bc"/>'
    rnd = random.Random(semilla)
    for i in range(5):
        x, y, s = rnd.uniform(-60, 900), rnd.uniform(120, hz - 380), rnd.uniform(0.6, 1.2)
        d = ("M -130 20 C -130 -20 -80 -26 -58 -12 C -50 -58 30 -62 46 -18 C 74 -40 130 -20 130 20 Z")
        out += (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})" opacity="0.75"><g>'
                + transforma("translate", [0, 8], ["0 0", f"{40 + 8 * i} 0"], 8)
                + f'<path d="{d}" fill="{nubes}"/></g></g>')
    return out


def colinas(y, color, semilla, alto=90, borde=5):
    rnd = random.Random(semilla)
    d, x = f"M {esc.X0} {y + 400} L {esc.X0} {y} ", esc.X0
    while x < esc.X1:
        w = rnd.uniform(220, 380)
        d += f"Q {f(x + w / 2)} {f(y - rnd.uniform(0.3, 1) * alto * 2)} {f(x + w)} {f(y + rnd.uniform(-20, 20))} "
        x += w
    return p_(d + f"L {f(x)} {y + 400} Z", color, borde)


def cipres(x, base, alto, color="#2f4a32", fase=0.0):
    w = alto * 0.14
    d = (f"M 0 {-alto} C {f(w * 1.2)} {f(-alto * 0.7)} {f(w)} {f(-alto * 0.2)} 0 0 "
         f"C {f(-w)} {f(-alto * 0.2)} {f(-w * 1.2)} {f(-alto * 0.7)} 0 {-alto} Z")
    return (f'<g transform="translate({f(x)} {f(base)})"><g>{ciclo("skewX", ["0", "2.4", "0"], 3.4, fase)}'
            f'{p_(d, color, 5)}</g></g>')


def cupula(x, base, s=1.0, sombra_=False):
    """La catedral: tambor, cúpula de teja con nervios blancos, linterna y campanil."""
    teja, mar, nervio = ("#8a3a2a", "#c9a98a", "#e8d4b0") if sombra_ else (TERRA, "#f1dcba", "#fff1d4")
    out = f'<g transform="translate({f(x)} {f(base)}) scale({s})">'
    out += r(150, -560, 96, 560, mar, 7) + r(140, -590, 116, 34, "#c98a5a", 7)
    out += p_("M 150 -590 L 198 -660 L 246 -590 Z", teja, 7)
    for y in (-520, -410, -300):
        out += r(176, y, 20, 60, "#5a3040", 4, 10) + r(208, y, 20, 60, "#5a3040", 4, 10)
    out += r(-200, -190, 340, 200, mar, 7) + r(-214, -204, 368, 30, "#c98a5a", 6)
    for i in range(5):
        out += f'<circle cx="{-154 + i * 62}" cy="-140" r="17" fill="#5a3040" stroke="{TINTA}" stroke-width="5"/>'
    out += p_("M -178 -200 C -176 -370 -100 -452 -34 -470 C 44 -452 120 -370 122 -200 Z", teja, 8)
    out += p_("M -34 -468 C -110 -420 -120 -320 -124 -202 M -34 -468 C -56 -400 -66 -300 -66 -202 "
              "M -34 -468 C -8 -400 6 -300 8 -202 M -34 -468 C 44 -420 66 -320 70 -202", borde=9, color=nervio)
    out += r(-62, -524, 56, 58, mar, 6) + p_("M -66 -524 L -34 -580 L -2 -524 Z", teja, 6)
    out += f'<circle cx="-34" cy="-590" r="13" fill="{ORO}" stroke="{TINTA}" stroke-width="5"/>'
    return out + "</g>"


def casas(semilla, base, hmin, hmax, tono=0.0, velo="#e8956a", x0=esc.X0, x1=esc.X1, ancho=(90, 170)):
    """Casas florentinas: paredes ocres, tejados de teja y ventanas en arco."""
    rnd = random.Random(semilla)
    out, x = "", x0
    while x < x1:
        w, h = rnd.randint(*ancho), rnd.randint(hmin, hmax)
        muro = mezcla(rnd.choice(("#e8b878", "#d89a5e", "#f0d09a", "#c97a52", "#e6c48c")), velo, tono)
        teja = mezcla(rnd.choice((TERRA, "#a8452c", "#cf6c3a")), velo, tono)
        y = base - h
        out += r(x, y, w, h + 300, muro, 5)
        out += p_(f"M {x - 14} {y + 6} L {x + w * 0.5} {y - w * 0.28} L {x + w + 14} {y + 6} Z", teja, 6)
        out += p_(f"M {x + 6} {y - 4} h {w - 12}", borde=3, color=oscuro(teja, 0.35))
        hueco = mezcla("#4a2a38", velo, tono)
        for wy in range(int(y) + 30, int(y + h) - 30, 74):
            for wx in range(int(x) + 18, int(x + w) - 34, 46):
                if rnd.random() < 0.75:
                    out += p_(f"M {wx} {wy + 36} v -24 q 11 -18 22 0 v 24 Z",
                              "#ffd98a" if rnd.random() < 0.18 else hueco, 3)
        x += w + rnd.randint(-6, 8)
    return out


def florencia(uid, hz=900, cx=470, s=0.9, sol=(820, 600), semilla=5):
    fondo = (cielo(uid, hz, [(0, "#3f6fae"), (0.45, "#8fc0dc"), (0.75, "#f6cf8e"), (1, "#ee9a5a")], sol)
             + colinas(hz - 150, "#9a86a0", semilla, 90, 0) + colinas(hz - 60, "#8a7a6a", semilla + 1, 70, 0))
    medio = (casas(semilla + 2, hz - 30, 60, 150, 0.35, ancho=(60, 110)) + cupula(cx, hz + 20, s)
             + casas(semilla + 3, hz + 130, 60, 160, 0.12))
    return fondo, medio


def calle(uid, hz=900, noche=False, semilla=8):
    paradas = [(0, "#1c1a44"), (0.7, "#6a3a5e"), (1, "#c9683e")] if noche else \
        [(0, "#5a8ac0"), (0.7, "#f3cf94"), (1, "#eaa060")]
    fondo = cielo(uid, hz, paradas, None, "#c97a7a" if noche else "#ffe0b8", semilla)
    fondo += cupula(520, hz - 90, 0.62, noche)
    velo = "#3a2244" if noche else "#e8a878"
    medio = (casas(semilla, hz - 260, 260, 420, 0.2 if noche else 0.1, velo, esc.X0, 270)
             + casas(semilla + 1, hz - 260, 260, 420, 0.2 if noche else 0.1, velo, 760, esc.X1)
             + casas(semilla + 4, hz - 60, 90, 170, 0.45 if noche else 0.3, velo, 240, 790))
    suelo = "#5a3a48" if noche else "#b07a5a"
    medio += r(esc.X0, hz, esc.X1 - esc.X0, H - hz + 200, suelo, 6)
    rnd = random.Random(semilla)
    for i in range(70):
        y = hz + 14 + rnd.random() ** 1.3 * (H - hz)
        x = rnd.uniform(esc.X0, esc.X1)
        k = 0.4 + (y - hz) / 500
        medio += f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(46 * k)}" ry="{f(13 * k)}" fill="{oscuro(suelo, 0.18)}"/>'
    return fondo, medio


def antorcha(uid, x, y, s=1.0):
    out = atm.brillo(uid, x, y - 20 * s, 190 * s, 210 * s, "#ff9a3a", 0.7, parpadeo=1.3)
    out += p_(f"M {x - 9 * s} {y} L {x + 9 * s} {y} L {x + 5 * s} {y + 80 * s} L {x - 5 * s} {y + 80 * s} Z", MADERA, 5)
    for i, (col, k) in enumerate((("#e0561a", 1.0), ("#ffb02e", 0.66), ("#ffe77a", 0.34))):
        d = (f"M 0 {f(-86 * k)} C {f(16 * k)} {f(-52 * k)} {f(36 * k)} {f(-30 * k)} {f(24 * k)} 0 "
             f"Q 0 18 {f(-24 * k)} 0 C {f(-36 * k)} {f(-30 * k)} {f(-10 * k)} {f(-44 * k)} 0 {f(-86 * k)} Z")
        out += (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><g>'
                f'{ciclo("scale", ["1 1", "0.9 1.16", "1.06 0.92", "1 1"], 0.55 + i * 0.12, i * 0.1)}{p_(d, col, 4 if not i else 0)}</g></g>')
    return out


def multitud(semilla, y, n, s, color, x0=-40, x1=1064, salta=True):
    """Gente de espaldas: hombros, cabeza y algún sombrero, con un vaivén leve."""
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + rnd.uniform(0.2, 0.8)) / n
        k = s * rnd.uniform(0.86, 1.14)
        yy = y + rnd.uniform(-24, 24) * s
        col = mezcla(color, rnd.choice(("#6a2a2a", "#2a3a5a", "#5a4a2a", "#3a2a4a")), 0.3)
        g = (p_("M -105 420 C -108 130 -80 92 0 86 C 80 92 108 130 105 420 Z", col, 6)
             + f'<circle cx="0" cy="20" r="62" fill="{oscuro(col, 0.18)}" stroke="{TINTA}" stroke-width="6"/>')
        sombrero = rnd.randrange(4)
        if sombrero == 0:
            g += p_("M -74 -6 C -70 -74 70 -74 74 -6 Q 0 -28 -74 -6 Z", oscuro(col, 0.05), 6)
        elif sombrero == 1:
            g += p_("M -70 58 C -96 -30 -50 -72 0 -82 C 50 -72 96 -30 70 58 Q 0 90 -70 58 Z", claro(col, 0.08), 6)
        elif sombrero == 2:
            g += p_("M -50 -20 Q 0 -110 50 -20 Z", col, 6)
        vaiven = ciclo("translate", ["0 0", f"0 {-rnd.uniform(5, 11):.0f}", "0 0"], rnd.uniform(1.8, 2.8),
                       rnd.random() * 2) if salta else ""
        out += f'<g transform="translate({f(x)} {f(yy)}) scale({f(k)})"><g>{vaiven}{g}</g></g>'
    return out


def patibulo(x, y, s=1.0, color="#2a1428", figuras=True, uid="pat"):
    """El tablado a lo lejos, en sombra: tres figuras de pie, sin sogas."""
    madera = color
    out = f'<g transform="translate({f(x)} {f(y)}) scale({s})">'
    out += r(-330, -420, 30, 420, madera, 6) + r(300, -420, 30, 420, madera, 6) + r(-360, -446, 720, 34, madera, 6)
    out += p_("M -300 -340 L -230 -412 M 300 -340 L 230 -412", borde=18, color=madera)
    if figuras:
        quieto = Pose(brazo_a=((6, -8), (-8, -10)), brazo_b=((6, -8), (-8, -10)), cabeza_baja=14)
        gente = (figura(GIOVANNI, quieto, -130, -2, 0.44, uid + "g", 6, "tristeza", respira=False)
                 + figura(FEDERICO, quieto, 40, -2, 0.41, uid + "f", -4, "tristeza", respira=False)
                 + figura(PETRUCCIO, quieto, 182, -2, 0.29, uid + "p", -10, "miedo", respira=False))
        out += silueta(gente, uid, color, 1, 0.86)
    out += r(-350, 0, 700, 34, oscuro(madera, 0.1), 7) + r(-320, 34, 640, 150, madera, 7)
    for i in range(-300, 320, 90):
        out += p_(f"M {i} 34 v 150", borde=5, color=oscuro(madera, 0.4))
    return out + "</g>"


def estandarte(x, y, h, color="#8a1c28", fase=0.0):
    d = f"M 0 0 h 90 v {h} l -45 -34 l -45 34 Z"
    return (p_(f"M {x - 16} {y} h 122", borde=14, color=MADERA)
            + f'<g transform="translate({x} {y})"><g>{ciclo("skewX", ["0", "4", "-2", "0"], 2.8, fase)}{p_(d, color, 5)}'
            f'{p_(f"M 45 34 v {h * 0.45} M 24 60 h 42", borde=11, color="#e8d9b0")}</g></g>')


def palomas(semilla, x, y, dur, n=7, color="#fff4dc"):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        px, py, s = x + rnd.uniform(-170, 170), y + rnd.uniform(-90, 90), rnd.uniform(0.6, 1.1)
        ala = (f'<path fill="none" stroke="{color}" stroke-width="9" stroke-linecap="round" d="M -28 0 Q -14 -18 0 0 Q 14 -18 28 0">'
               f'<animate attributeName="d" dur="{rnd.uniform(0.4, 0.6):.2f}s" repeatCount="indefinite" '
               'values="M -28 0 Q -14 -18 0 0 Q 14 -18 28 0;M -28 -10 Q -14 8 0 0 Q 14 8 28 -10;M -28 0 Q -14 -18 0 0 Q 14 -18 28 0"/></path>')
        out += (f'<g transform="translate({f(px)} {f(py)}) scale({f(s)})"><g>'
                + transforma("translate", [0, dur], ["0 0", f"{rnd.uniform(160, 330):.0f} {rnd.uniform(-190, -60):.0f}"], dur, "0.3 0.1 0.6 1")
                + ala + "</g></g>")
    return out


def salon(uid, hz=930):
    """Sala del Vaticano: frescos en arcos, pilastras, damero de mármol."""
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, hz + 220, "#8a4a36")
    fondo += r(esc.X0, -200, esc.X1 - esc.X0, 420, "#2f4f7e")
    rnd = random.Random(4)
    for _ in range(60):
        x, y = rnd.uniform(-100, 1120), rnd.uniform(-60, 190)
        fondo += p_(f"M {f(x)} {f(y - 9)} l 3 6 l 7 3 l -7 3 l -3 7 l -3 -7 l -7 -3 l 7 -3 Z", ORO)
    fondo += r(esc.X0, 214, esc.X1 - esc.X0, 46, ORO, 7)
    for i, x in enumerate((20, 362, 704)):
        arco = f"M {x} {hz - 190} V 440 Q {x} 290 {x + 150} 290 Q {x + 300} 290 {x + 300} 440 V {hz - 190} Z"
        fondo += f'<clipPath id="{uid}a{i}"><path d="{arco}"/></clipPath>' + p_(arco, "#9ecbe0")
        g = colinas(hz - 300, "#b8a070", i + 2, 60, 4)
        for j, (dx, col, piel) in enumerate(((70, "#b8323a", "#efc4a4"), (160, "#e8b43c", "#e2ab85"), (240, "#3a6a9a", "#f0c8a8"))):
            yy = 500 + rnd.uniform(-20, 50)
            g += (p_(f"M {x + dx - 50} {hz - 180} Q {x + dx - 40} {yy + 40} {x + dx} {yy + 36} Q {x + dx + 40} {yy + 40} {x + dx + 50} {hz - 180} Z", col, 4)
                  + f'<circle cx="{x + dx}" cy="{f(yy)}" r="30" fill="{piel}" stroke="{TINTA}" stroke-width="4"/>'
                  + f'<circle cx="{x + dx}" cy="{f(yy - 6)}" r="44" fill="none" stroke="{ORO}" stroke-width="5"/>')
            if j == 1:
                g += p_(f"M {x + dx - 26} {yy + 60} L {x + dx - 96} {yy + 10} M {x + dx + 26} {yy + 60} L {x + dx + 90} {yy - 20}", borde=14, color=col)
        fondo += f'<g clip-path="url(#{uid}a{i})">{g}</g>' + p_(arco, borde=26, color=ORO) + p_(arco, borde=6)
    medio = ""
    for x in (-20, 322, 664, 1006):
        medio += r(x, 260, 38, hz - 260, "#eadbc0", 7) + r(x - 14, 260, 66, 40, ORO, 6) + r(x - 14, hz - 40, 66, 40, ORO, 6)
    medio += r(esc.X0, hz - 150, esc.X1 - esc.X0, 150, "#7a2a30", 7) + p_(f"M {esc.X0} {hz - 128} H {esc.X1}", borde=9, color=ORO)
    medio += r(esc.X0, hz, esc.X1 - esc.X0, H - hz + 200, "#e6d3b4", 7)
    ys = [hz, hz + 50, hz + 118, hz + 208, hz + 328, hz + 490, hz + 720]
    for k, (y0, y1) in enumerate(zip(ys, ys[1:])):
        for i in range(-8, 9):
            if (i + k) % 2:
                a0, a1 = 1 + (y0 - hz) / 190, 1 + (y1 - hz) / 190
                medio += p_(f"M {f(512 + i * 74 * a0)} {y0} L {f(512 + (i + 1) * 74 * a0)} {y0} L {f(512 + (i + 1) * 74 * a1)} {y1} "
                            f"L {f(512 + i * 74 * a1)} {y1} Z", "#a8705a")
    medio += atm.brillo(uid + "luz", 512, 420, 560, 640, "#ffe0a0", 0.35)
    return fondo, medio


def rayos(x, y, color="#ffe9a8", op=0.22, n=12, giro=20, dur=6):
    d = "".join(f"M 0 0 L {f(1200 * math.cos(a - 0.09))} {f(1200 * math.sin(a - 0.09))} "
                f"L {f(1200 * math.cos(a + 0.09))} {f(1200 * math.sin(a + 0.09))} Z "
                for a in (i * 2 * math.pi / n for i in range(n)))
    return (f'<g transform="translate({x} {y})"><g>{transforma("rotate", [0, dur], ["0", f"{giro}"], dur, "0.3 0 0.7 1")}'
            f'<path d="{d}" fill="{color}" opacity="{op}"/></g></g>')


def hoja_cuchilla(largo=190):
    """La hoja oculta, apuntando a -y desde (0, 0)."""
    return (p_(f"M -17 10 L -17 {-largo + 56} L 0 {-largo} L 17 {-largo + 56} L 17 10 Z", "#dfe6f2", 7)
            + p_(f"M 0 6 L 0 {-largo + 40}", borde=6, color="#9aa4ba")
            + r(-24, 0, 48, 22, ORO, 6, 6))


def guantelete(uid, x, y, giro, s, dur, t=0.45, retrae=None, forma="puno", codo=420):
    """
    Antebrazo con brazal y hoja oculta: la muñeca en (x, y), la mano hacia -y y el
    codo hacia +y. La hoja sale en `t` y, con `retrae`, vuelve a entrar.
    """
    from v2 import manos
    manga = capsula((0, codo), 86, (0, 70), 58)
    brazal = capsula((0, 250), 74, (0, 40), 52)
    tiempos, valores = [0, t, t + 0.16], ["0 230", "0 230", "0 0"]
    if retrae is not None:
        tiempos += [retrae, retrae + 0.55]
        valores += ["0 0", "0 230"]
    hoja = (f'<clipPath id="{uid}hoja"><rect x="-90" y="-560" width="180" height="620"/></clipPath>'
            f'<g transform="translate(58 30)"><g clip-path="url(#{uid}hoja)">'
            + anim("translate", tiempos, valores, dur, hoja_cuchilla(300)) + "</g></g>")
    mano = escribir([manos.mano(forma, (0, 30), -math.pi / 2, 1, 2.7, EZIO.piel, 7, oscuro(EZIO.piel, 0.2))])
    g = (p_(manga, "#f2eee4", 9) + p_(brazal, CUERO, 9)
         + p_("M -66 90 L 66 90 M -72 160 L 72 160 M -76 228 L 76 228", borde=17, color="#3a2216")
         + p_("M -30 70 L 0 108 L 30 70 M -30 140 L 0 178 L 30 140", borde=7, color=ORO)
         + r(34, 30, 46, 150, ACERO, 7, 12) + mano + hoja
         + p_(capsula((0, 56), 56, (0, 36), 52), "#4a2a18", 8))
    return f'<g transform="translate({f(x)} {f(y)}) rotate({giro}) scale({s})">{g}</g>'


def rostro(p, x, y, s, uid, psi=0.0, expr="neutral"):
    """Cabeza con hombros, para retratos pintados."""
    cab = escribir([cara.cabeza(p, psi, expr, (0, 0), uid, 5, -1)])
    atras = escribir([cara.pelo_detras(p, psi)])
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
            f'<path d="M -150 230 C -140 90 -60 80 0 80 C 60 80 140 90 150 230 Z" fill="{p.color}" '
            f'stroke="{TINTA}" stroke-width="7"/>{atras}<rect x="-30" y="60" width="60" height="60" fill="{p.piel}"/>{cab}</g>')


def espada(x, y, ang, largo=330):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)})">'
            + p_(f"M -12 -26 L -12 {-largo + 36} L 0 {-largo} L 12 {-largo + 36} L 12 -26 Z", "#dfe6f2", 6)
            + p_(f"M 0 -34 L 0 {-largo + 50}", borde=4, color="#9aa4ba")
            + r(-42, -30, 84, 20, ORO, 6, 8) + r(-11, -10, 22, 56, CUERO, 6, 6)
            + f'<circle cx="0" cy="54" r="14" fill="{ORO}" stroke="{TINTA}" stroke-width="6"/></g>')


# ================================================================ planos

def S001():
    """Gancho: los ojos de Ezio se abren de golpe; la luz de las antorchas le da en la cara."""
    uid, dur = "S001", DUR["S001"]
    fondo = (cielo(uid, 1100, [(0, "#1c1038"), (0.55, "#6a2438"), (1, "#e07a34")], None, "#8a3a4a")
             + casas(3, 1120, 200, 420, 0.55, "#3a1430"))
    fondo += antorcha(uid + "a1", 110, 760, 1.1) + antorcha(uid + "a2", 930, 700, 1.2)
    base = POSES["de_pie"]
    ez = Actor(EZIO, base, Vista(giro=-8), "neutral", (0, 0.1), borde="#ff9a3a", luz=1, parpadeos=(), claves=[
        (0.1, {}), (0.45, {"expresion": "sorpresa", "mirada": (-0.3, -0.1)}),
        (1.1, {"expresion": "miedo"}),
        (2.2, {"expresion": "dolor", "mirada": (0, 0), "pose": base.con(cabeza_baja=6)})])
    enc = encuadrar("primer", ez.esqueleto(), x=505, ajuste=0.86, dy=190)
    cuerpo = zoom(actor_suelto(uid, 0, ez, enc, dur), 512, 820, [0, 0.4, dur], [0.9, 1.0, 1.09], dur)
    return Plano(uid, dur, esc.Capas(fondo), actores=[(cuerpo, None)],
                 delante=destello(0.12, "#ffb060", 0.45),
                 atmosfera=atm.polvo(2, 34, "#ffb35a", 200, 1300, 0.9),
                 rotulos=[rotulo("EZIO AUDITORE", 330, 80, caja=ROJO, t=0.35)], vineta=0.8, t_foto=1.7)


def S002():
    """Desde la plaza, a ras de la multitud: el tablado a lo lejos con los tres, en sombra."""
    uid, dur = "S002", DUR["S002"]
    fondo = (cielo(uid, 1000, [(0, "#2a1a48"), (0.6, "#8a3240"), (1, "#f0934a")], (512, 720), "#6a2a48")
             + casas(12, 900, 180, 330, 0.55, "#4a1c3a", esc.X0, 230) + casas(14, 900, 180, 330, 0.55, "#4a1c3a", 800)
             )
    medio = (r(esc.X0, 930, esc.X1 - esc.X0, 800, "#3a1c30", 6)
             + estandarte(96, 450, 320, fase=0.3) + estandarte(840, 470, 300, fase=1.1)
             + zoom(patibulo(512, 900, 1.0, uid=uid + "p"), 512, 800, [0, dur], [1.0, 1.1], dur, "0.3 0.1 0.6 1"))
    frente = multitud(21, 1080, 8, 0.82, "#1e0e20") + multitud(22, 1270, 6, 1.25, "#140a18")
    return Plano(uid, dur, esc.Capas(fondo, medio, frente),
                 atmosfera=atm.niebla(uid, 4, 960, "#f08a4a", 0.25, 4) + atm.polvo(7, 24, "#ffc08a", 300, 1100, 0.6)
                 + palomas(3, 320, 360, dur, 6, "#2a1024"),
                 vineta=0.85, t_foto=1.8)


def S003():
    """Gran general: los tejados de Florencia y la cúpula al atardecer."""
    uid, dur = "S003", DUR["S003"]
    fondo, medio = florencia(uid, 930, 470, 0.9, (840, 620))
    cerca = casas(31, 1290, 80, 210, 0.0, ancho=(150, 250)) + casas(33, 1500, 70, 150, 0.0, "#e8956a", ancho=(190, 300))
    medio = zoom(medio, 450, 640, [0, dur], [1.0, 1.1], dur, "0.3 0.1 0.6 1")
    frente = zoom(cerca, 512, 1100, [0, dur], [1.06, 1.2], dur, "0.3 0.1 0.6 1")
    return Plano(uid, dur, esc.Capas(fondo, medio, frente),
                 atmosfera=palomas(5, 300, 720, dur, 9) + atm.humo(uid + "h", 170, 1050, "#f4e0c8", 6, 300, 3.2)
                 + atm.humo(uid + "i", 860, 1090, "#f4e0c8", 5, 260, 2.8),
                 rotulos=[rotulo("FLORENCIA\n1476", 360, 84, t=0.25)], vineta=0.45, t_foto=2.4)


def S004():
    """Americano: Ezio le suelta un puñetazo a un rival en plena fiesta callejera."""
    uid, dur = "S004", DUR["S004"]
    fondo, medio = calle(uid, 900, True, 8)
    fiesta = p_("M -40 330 Q 300 470 560 350 Q 800 250 1070 400", borde=6)
    rnd = random.Random(3)
    for i in range(13):
        x = 20 + i * 80
        y = 340 + 70 * math.sin(i / 12 * math.pi * 1.7) + (10 if i % 2 else 0)
        col = ("#e8b43c", "#c8323a", "#3a8a8a", "#f4ecd8")[i % 4]
        fiesta += (f'<g transform="translate({x} {f(y)})"><g>{ciclo("rotate", ["-7", "9", "-7"], 1.6, i * 0.17)}'
                   f'{p_("M -26 0 H 26 L 0 62 Z", col, 5)}</g></g>')
    medio += fiesta + antorcha(uid + "a", 90, 660, 1.0) + antorcha(uid + "b", 940, 660, 1.0)
    base = POSES["decidido"].con(mano_a="puno", mano_b="puno", pierna_a=((12, -20), (8, -30)), pierna_b=((12, 30), (8, 2)))
    carga = base.con(brazo_a=((24, 20), (-10, 100)), brazo_b=((60, -40), (20, 110)), torso=-4)
    golpe = base.con(brazo_a=((24, 20), (-20, 112)), brazo_b=((88, 10), (90, 8)), torso=14, ladeo=6)
    ez = Actor(EZIO, carga, Vista(giro=42), "determinacion", (0.6, 0), luz=-1,
               claves=[(0.35, {}), (0.62, {"pose": golpe, "expresion": "furia"}), (1.5, {}), (2.2, {"pose": golpe.con(torso=6, ladeo=2, cabeza_baja=-4), "expresion": "feliz", "mirada": (-0.2, 0)})])
    enc = encuadrar("americano", ez.esqueleto(), x=350, ajuste=0.8, dy=210)
    firme = POSES["decidido"]
    cae = firme.con(brazo_a=((80, 20), (130, 20)), brazo_b=((60, -10), (100, 20)), mano_a="abierta", mano_b="abierta",
                    torso=-24, cabeza_ladeo=20)
    rv = Actor(RIVAL, firme, Vista(giro=-38), "desprecio", (-0.5, 0), luz=1, fase=0.8,
               claves=[(0.55, {}), (0.9, {"pose": cae, "expresion": "dolor"})])
    env = encuadrar("americano", rv.esqueleto(), x=780, ajuste=0.74, dy=270)
    atras = anim("translate", [0, 0.56, 1.0], ["-60 0", "-60 0", "36 0"], dur, actor_suelto(uid, 5, rv, env, dur))
    ex, ey = 620, 800
    estalla = (f'<g transform="translate({ex} {ey})"><g>' + transforma("scale", [0, 0.58, 0.72, 0.95], ["0", "0", "1.15", "0.9"], dur, LLEGA)
               + p_("M 0 -110 L 26 -38 L 104 -62 L 52 4 L 112 58 L 30 48 L 8 120 L -28 46 L -104 70 L -56 2 L -108 -58 L -30 -36 Z", "#ffe27a", 9)
               + "</g></g>")
    estalla = se_va(estalla, 1.15, 0.35)
    confeti = ""
    for i in range(46):
        x, y = rnd.uniform(-40, 1060), rnd.uniform(-200, 900)
        col = ("#e8b43c", "#c8323a", "#3ab0a0", "#f4ecd8")[i % 4]
        confeti += (f'<g transform="translate({f(x)} {f(y)})"><g>'
                    + transforma("translate", [0, dur], ["0 0", f"{rnd.uniform(-60, 60):.0f} {rnd.uniform(240, 460):.0f}"], dur, "0.4 0.2 0.6 0.8")
                    + f'<g>{ciclo("rotate", ["0", "180", "360"], rnd.uniform(0.8, 1.6))}<rect x="-8" y="-4" width="16" height="9" fill="{col}"/></g></g></g>')
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(atras, None), (ez, enc)],
                 delante=estalla + destello(0.6, "#fff0c0", 0.35), atmosfera=confeti, vineta=0.55, t_foto=0.95)


def S005():
    """Contrapicado medio: Giovanni ante su palacio; dos alabardas se cruzan detrás de él."""
    uid, dur = "S005", DUR["S005"]
    fondo = cielo(uid, 1100, [(0, "#356aa8"), (0.65, "#9ecbe0"), (1, "#f6d29a")], None, "#fff0d8")
    muro = r(150, 520, 724, 900, "#d9a466", 8)
    for y in range(560, 1420, 76):
        muro += p_(f"M 150 {y} H 874", borde=5, color="#a8743e")
        for x in range(150 + (76 if (y // 76) % 2 else 0), 874, 152):
            muro += p_(f"M {x} {y} v 76", borde=5, color="#a8743e")
    muro += r(120, 480, 784, 56, "#f0d8a8", 8)
    for x in (200, 680):
        muro += p_(f"M {x} 880 v -190 q 72 -100 144 0 v 190 Z", "#4a2a38", 9) + p_(f"M {x + 72} 620 v 260", borde=8)
    medio = muro
    base = POSES["de_pie"].con(cabeza_baja=-4)
    gio = Actor(GIOVANNI, base, Vista(giro=14, picado=-10), "neutral", (0.2, 0), luz=-1, claves=[
        (0.3, {}), (1.0, {"expresion": "sorpresa", "mirada": (0.9, 0), "pose": base.con(cabeza_giro=22)}),
        (1.9, {"expresion": "determinacion", "mirada": (-0.2, 0), "pose": base.con(cabeza_giro=-6, cabeza_baja=6)})])
    enc = encuadrar("contrapicado", gio.esqueleto(), x=500, ajuste=0.86, dy=250)

    def alabarda(lado, t):
        x = 512 + lado * 430
        g = (p_(f"M {x} 1500 L {x - lado * 170} 540", borde=34) + p_(f"M {x} 1500 L {x - lado * 170} 540", borde=20, color=MADERA)
             + f'<g transform="translate({x - lado * 170} 540) rotate({-lado * 10})">'
             + p_(f"M -12 0 L 0 -150 L 12 0 Z M 8 -20 C {lado * -90} -60 {lado * -96} 40 8 50 Z", "#cfd6e4", 8) + "</g>")
        return anim("translate", [0, t, t + 0.3], [f"{lado * 420} 120", f"{lado * 420} 120", "0 0"], dur, g)

    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(gio, enc)],
                 detras=alabarda(-1, 0.55) + alabarda(1, 0.75), atmosfera=atm.polvo(9, 20, "#fff0c0", 300, 1200, 0.5),
                 rotulos=[rotulo("GIOVANNI", 320, 84, t=0.3)], vineta=0.55, t_foto=2.3)


def S006():
    """General: Giovanni, Federico y Petruccio encadenados entre guardias; cae el sello de TRAICIÓN."""
    uid, dur = "S006", DUR["S006"]
    fondo, medio = calle(uid, 1000, True, 18)
    medio += antorcha(uid + "a", 70, 700, 1.0) + antorcha(uid + "b", 960, 690, 1.0)
    preso = Pose(brazo_a=((8, 24), (-30, 40)), brazo_b=((8, 24), (-30, 40)), mano_a="puno", mano_b="puno", cabeza_baja=8)
    guard = POSES["decidido"]
    actores, grilletes = [], ""
    for i, (p, x, s, giro, expr, fase) in enumerate((
            (GIOVANNI, 410, 0.76, 8, "determinacion", 0.0), (FEDERICO, 610, 0.71, -8, "furia", 0.7),
            (PETRUCCIO, 512, 0.5, 0, "miedo", 1.3))):
        esq = rig.Esqueleto(p, preso, Vista(giro=giro))
        y = 1150 + (40 if p is PETRUCCIO else 0)
        a = Actor(p, preso, Vista(giro=giro), expr, fase=fase, claves=[] if p is not PETRUCCIO else
                  [(0.9, {}), (1.6, {"mirada": (-0.9, -0.6), "pose": preso.con(cabeza_giro=-14, cabeza_baja=-6)})])
        actores.append((a, Encuadre(x, y, s)))
        qa, qb = esq.marca("mano_a"), esq.marca("mano_b")
        ax, ay, bx, by = x + qa[0] * s, y + qa[1] * s, x + qb[0] * s, y + qb[1] * s
        for px, py in ((ax, ay), (bx, by)):
            grilletes += f'<circle cx="{f(px)}" cy="{f(py - 6)}" r="{f(24 * s)}" fill="none" stroke="{TINTA}" stroke-width="{f(20 * s)}"/>'
            grilletes += f'<circle cx="{f(px)}" cy="{f(py - 6)}" r="{f(24 * s)}" fill="none" stroke="{ACERO}" stroke-width="{f(10 * s)}"/>'
        d = f"M {f(ax)} {f(ay)} Q {f((ax + bx) / 2)} {f(ay + 60 * s)} {f(bx)} {f(by)}"
        grilletes += p_(d, borde=16) + p_(d, borde=8, color=ACERO)
    g1 = Actor(GUARDIA, guard, Vista(giro=30), "desprecio", (0.6, 0), fase=0.4)
    g2 = Actor(GUARDIA.con(nombre="guardia2", piel="#e0ac8a"), guard, Vista(giro=-30), "desprecio", (-0.6, 0), fase=1.1, luz=1)
    lanza = lambda x: (p_(f"M {x} 1180 V 520", borde=26) + p_(f"M {x} 1180 V 520", borde=14, color=MADERA)
                       + p_(f"M {x - 16} 530 L {x} 420 L {x + 16} 530 Z", "#cfd6e4", 8))
    actores = [(g1, Encuadre(196, 1150, 0.8)), (g2, Encuadre(834, 1150, 0.8))] + actores
    actores = [(anim("translate", [0, 0.6], [f"{(-1) ** i * 60} 30", "0 0"], dur, actor_suelto(uid, i, a, e, dur)), None)
               for i, (a, e) in enumerate(actores)]
    sello = (r(-270, -62, 540, 124, "#f0e0bc", 9, 10) + r(-252, -46, 504, 92, "none", 0, 6)
             + p_("M -250 -46 H 250 V 46 H -250 Z", borde=9, color=ROJO) + t_(0, 32, "TRAICIÓN", 82, ROJO))
    sello = (f'<g transform="translate(512 390) rotate(-6)"><g>' + transforma("scale", [0, 0.8, 1.05, 1.25], ["2.6", "2.6", "0.92", "1"], dur, LLEGA)
             + aparece(sello, 0.8, 0.14) + "</g></g>")
    sombra_ = "".join(sombra(x, y, rx) for x, y, rx in ((196, 1158, 110), (834, 1158, 110), (410, 1160, 100), (610, 1160, 90), (512, 1198, 60)))
    return Plano(uid, dur, esc.Capas(fondo, medio + sombra_, ""), actores=actores,
                 delante=lanza(92) + lanza(934) + grilletes + sello + destello(0.86, "#ff4a3a", 0.3),
                 atmosfera=atm.polvo(11, 24, "#ffb35a", 300, 1200, 0.6), vineta=0.65, t_foto=1.8)


def S007():
    """General lateral: Ezio corre de noche por las calles con los documentos en la mano."""
    uid, dur = "S007", DUR["S007"]
    fondo = (cielo(uid, 900, [(0, "#14163c"), (0.6, "#46305e"), (1, "#b4604a")], None, "#6a3a62", 14)
             + f'<circle cx="190" cy="470" r="70" fill="#fdf0c8" stroke="{TINTA}" stroke-width="5"/>')
    fondo += anim("translate", [0, dur], ["0 0", "-220 0"], dur,
                  casas(42, 900, 140, 330, 0.55, "#2a1a48", -200, 1500) + cupula(820, 880, 0.55, True), "0.3 0.1 0.7 0.9")
    fachadas = casas(41, 1040, 130, 300, 0.2, "#3a2048", ancho=(180, 280), x0=-200, x1=2300)
    for x in (260, 900, 1540):
        fachadas += antorcha(f"{uid}{x}", x, 860, 0.8)
    medio = anim("translate", [0, dur], ["0 0", "-900 0"], dur, fachadas, "0.3 0.1 0.7 0.9")
    medio += r(esc.X0, 1040, esc.X1 - esc.X0, 700, "#6a4050", 8)
    rnd = random.Random(14)
    losas = ""
    for i in range(150):
        y = 1062 + rnd.random() ** 1.2 * 460
        k = 0.5 + (y - 1040) / 340
        losas += r(rnd.uniform(-200, 2500), y, 86 * k, 24 * k, mezcla("#8a5660", "#54304a", rnd.random()), 0, 11)
    medio += anim("translate", [0, dur], ["0 0", "-1300 0"], dur, losas, "0.3 0.1 0.7 0.9")
    corre = POSES["correr"].con(mano_b="sujeta")
    otra = corre.con(brazo_a=corre.brazo_b, brazo_b=corre.brazo_a, pierna_a=corre.pierna_b, pierna_b=corre.pierna_a)
    pasos = [(0.3 * k, {"pose": otra if k % 2 else corre}) for k in range(1, int(dur / 0.3) + 1)]
    ez = Actor(EZIO, corre, Vista(giro=62, picado=8), "miedo", (0.7, 0), parpadeos=(1.6,), respira=False, claves=pasos)
    s = 1.14
    enc = Encuadre(540, 1185, s)
    bote = transforma("translate", [0.15 * k for k in range(int(dur / 0.15) + 1)],
                      ["0 -22" if k % 2 else "0 0" for k in range(int(dur / 0.15) + 1)], dur, SUAVE)
    estela = "".join(p_(f"M {x} {y} h {w}", borde=12, color="#fff0d0", op=0.7) for x, y, w in ((60, 700, 150), (20, 820, 200), (80, 960, 130), (40, 1060, 170)))
    estela = f'<g>{ciclo("translate", ["40 0", "-60 0"], 0.35)}{estela}</g>'
    hojas = ""
    for i, (x, y) in enumerate(((390, 700), (290, 780), (200, 660))):
        papel = r(-34, -44, 68, 88, CREMA, 6, 4) + p_("M -20 -20 H 20 M -20 -2 H 20 M -20 16 H 6", borde=5, color="#8a6a4a")
        hojas += (f'<g transform="translate({x} {y})">' + aparece(anim("translate", [0, 0.5 + i * 0.3, dur], ["90 90", "90 90", f"{-120 - i * 30} {-40 + i * 30}"], dur,
                  f'<g>{ciclo("rotate", ["-30", "40", "-30"], 1.2, i * 0.4)}{papel}</g>'), 0.5 + i * 0.3, 0.1) + "</g>")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(550, 1185, 190, 0.45) + estela,
                 actores=[(ez, enc, bote)], delante=hojas, vineta=0.6, camara=0, t_foto=1.22)


def S008():
    """Contrapicado: el juez, en su estrado, quema la prueba en la vela y dicta la condena."""
    uid, dur = "S008", DUR["S008"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#3a1c28")
    for x in (40, 370, 700):
        fondo += p_(f"M {x} 1100 V 420 Q {x + 140} 180 {x + 280} 420 V 1100 Z", "#5a2a30", 8)
    fondo += atm.brillo(uid + "v", 512, 430, 480, 520, "#e0803a", 0.5)
    for x in (10, 910):
        fondo += r(x, -100, 110, 1300, "#7a4a3a", 8) + r(x + 30, -100, 18, 1300, "#9a6a4a")
    base = POSES["de_pie"].con(brazo_b=((28, 36), (116, 44)), mano_a="senala", mano_b="sujeta", cabeza_baja=6)
    senala = base.con(brazo_a=((30, 60), (40, 82)), cabeza_baja=12, torso=6)
    juez = Actor(JUEZ, base, Vista(giro=-6, picado=-14), "neutral", (0, 0.5), luz=1, borde="#ffb060", claves=[
        (0.35, {}), (0.9, {"expresion": "desprecio", "mirada": (0.2, 0.6)}),
        (1.45, {"pose": senala, "expresion": "furia"})])
    enc = encuadrar("contrapicado", juez.esqueleto(), x=480, ajuste=0.84, dy=220)
    q = enc.punto(juez.esqueleto().marca("mano_b"))
    atril = (p_("M 40 1130 H 990 L 940 1560 H 90 Z", "#6a3a26", 10) + r(10, 1090, 1010, 60, "#8a5232", 9, 10)
             + r(250, 1220, 520, 250, "#5a2e1e", 8, 12))
    vx, vy = q[0] + 4, q[1] + 20
    vela = (r(vx - 26, vy + 60, 52, 1100 - vy - 60, CREMA, 7, 8) + r(vx - 60, 1066, 120, 30, ORO, 7, 10))
    llama = antorcha(uid + "l", vx, vy + 34, 0.7).replace(MADERA, CREMA)
    papel = (f'<g transform="translate({f(q[0] + 8)} {f(q[1] - 62)}) rotate(10)">' + r(-62, -84, 124, 150, CREMA, 7, 6)
             + p_("M -38 -52 H 38 M -38 -26 H 38 M -38 0 H 38 M -38 26 H 10", borde=7, color="#8a6a4a")
             + f'<circle cx="28" cy="40" r="19" fill="{ROJO}" stroke="{TINTA}" stroke-width="5"/>'
             + f'<path fill="#2a1208" d="M -62 66 L -30 60 L -8 66 L 22 58 L 62 66 L 62 68 L -62 68 Z">'
             f'<animate attributeName="d" begin="0.6s" dur="1.8s" fill="freeze" '
             f'values="M -62 66 L -30 60 L -8 66 L 22 58 L 62 66 L 62 68 L -62 68 Z;M -62 20 L -30 -14 L -8 16 L 22 -28 L 62 6 L 62 68 L -62 68 Z"/></path></g>')
    return Plano(uid, dur, esc.Capas(fondo), actores=[(juez, enc)], delante=atril + vela + papel + llama,
                 atmosfera=atm.polvo(13, 34, "#ffb35a", 400, 1000, 0.8) + atm.humo(uid + "h", vx, vy - 60, "#6a5a68", 6, 300, 2.6),
                 vineta=0.85, t_foto=2.3)


def S009():
    """Medio entre la multitud: Ezio aprieta los puños y llora; al fondo, el tablado en sombra."""
    uid, dur = "S009", DUR["S009"]
    fondo = (cielo(uid, 1000, [(0, "#20143a"), (0.6, "#7a2c40"), (1, "#e8874a")], None, "#5a2444")
             + casas(52, 850, 160, 300, 0.6, "#3a1434") + patibulo(800, 660, 0.46, uid=uid + "p")
             + estandarte(70, 330, 300, fase=0.5))
    medio = r(esc.X0, 860, esc.X1 - esc.X0, 800, "#3a1c30", 6) + multitud(61, 800, 10, 0.55, "#33182c")
    medio = f'<g opacity="0.95">{medio}</g>' + multitud(62, 930, 8, 0.78, "#261024")
    base = POSES["decidido"].con(cabeza_baja=2)
    puno = base.con(brazo_b=((26, 40), (-24, 128)), brazo_a=((20, 4), (10, 10)), cabeza_baja=10, cabeza_ladeo=-4)
    ez = Actor(EZIO, base, Vista(giro=20), "miedo", (0.7, -0.4), luz=1, borde="#ff9a3a", parpadeos=(1.3,), claves=[
        (0.4, {}), (1.3, {"expresion": "tristeza"}), (2.3, {"expresion": "dolor", "mirada": (0.1, 0.6), "pose": puno}),
        (3.2, {}), (4.0, {"expresion": "furia", "mirada": (0.7, -0.3)})])
    enc = encuadrar("medio", ez.esqueleto(), x=430, ajuste=0.78, dy=300)
    cuerpo = zoom(actor_suelto(uid, 0, ez, enc, dur), 440, 830, [0, dur], [1.0, 1.12], dur, "0.3 0.1 0.6 1")
    frente = (anim("translate", [0, dur], ["0 0", "-40 0"], dur, multitud(63, 1150, 2, 1.45, "#140a18", -130, 230))
              + anim("translate", [0, dur], ["0 0", "40 0"], dur, multitud(64, 1120, 2, 1.45, "#140a18", 760, 1140))
              + multitud(65, 1350, 5, 1.3, "#10081a"))
    return Plano(uid, dur, esc.Capas(fondo, medio, frente), actores=[(cuerpo, None)],
                 atmosfera=atm.niebla(uid, 6, 700, "#f08a4a", 0.18, 4) + atm.polvo(15, 24, "#ffc08a", 300, 1100, 0.6),
                 vineta=0.85, t_foto=3.0)


def S010():
    """Detalle en picado: se abre el baúl y aparecen la túnica blanca, la faja y el brazal."""
    uid, dur = "S010", DUR["S010"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#6a3e28")
    for i in range(-2, 12):
        fondo += r(i * 128, -200, 122, H + 300, mezcla("#7a4a2e", "#5a3220", (i % 3) / 3), 6)
    caja = (r(120, 560, 784, 640, "#8a4c28", 11, 26) + r(164, 604, 696, 552, "#3a1a18", 9, 14)
            + r(190, 630, 644, 500, "#7a1f2a", 0, 10))
    for x in (132, 862):
        caja += r(x, 570, 30, 620, ORO, 7, 8)
    tunica = (p_("M 300 700 C 380 660 640 660 722 700 L 790 900 L 700 932 L 688 1100 Q 512 1132 336 1100 L 326 932 L 234 900 Z", "#f4f0e6", 9)
              + p_("M 388 748 C 380 662 446 600 512 556 C 578 600 644 662 636 748 Q 512 806 388 748 Z", "#e4ded0", 9)
              + p_("M 434 746 C 436 682 476 650 512 690 C 548 650 588 682 590 746 Q 512 782 434 746 Z", "#6a5e62", 8)
              + p_("M 512 566 L 512 678", borde=7, color="#a89e8c")
              + p_("M 434 746 C 436 682 476 650 512 690 C 548 650 588 682 590 746", borde=9, color=ROJO)
              + p_("M 340 940 Q 512 976 684 940 L 686 1010 Q 512 1046 338 1010 Z", ROJO, 9)
              + p_("M 470 970 L 452 1110 L 500 1090 L 540 1116 L 548 972 Z", "#9a1e24", 8)
              + f'<circle cx="512" cy="984" r="44" fill="{ACERO}" stroke="{TINTA}" stroke-width="8"/>'
              + p_("M 340 1084 Q 512 1116 684 1084", borde=10, color=ROJO))
    brazal = (f'<g transform="translate(748 870) rotate(18)">' + p_(capsula((0, 170), 66, (0, -90), 48), CUERO, 9)
              + p_("M -56 -30 H 56 M -62 60 H 62 M -66 140 H 66", borde=16, color="#3a2216")
              + r(20, -120, 40, 150, ACERO, 7, 10) + '<g transform="translate(40 -110)">' + hoja_cuchilla(150) + "</g></g>")
    tapa = (r(120, -260, 784, 260, "#9a5630", 11, 26) + r(164, -220, 696, 190, "#6a3420", 8, 14)
            + r(478, -34, 68, 80, ORO, 8, 10) + f'<circle cx="512" cy="6" r="14" fill="{TINTA}"/>')
    tapa = (f'<g transform="translate(0 560)">' + anim("translate", [0, 0.15, 0.9], ["0 520", "0 520", "0 0"], dur,
            f'<g>{transforma("scale", [0, 0.15, 0.9], ["1 -2.2", "1 -2.2", "1 1"], dur, LLEGA)}{tapa}</g>') + "</g>")
    luz = aparece(atm.brillo(uid + "g", 512, 860, 520, 420, "#ffe9a8", 0.75) + rayos(512, 860, op=0.12, giro=14, dur=dur), 0.35, 0.8)
    chispa = ""
    for x, y, b in ((840, 700, 0.0), (330, 720, 0.5), (660, 1090, 0.9)):
        chispa += (f'<g transform="translate({x} {y})"><g>{ciclo("scale", ["0.2", "1.2", "0.2"], 1.3, b)}'
                   f'{p_("M 0 -40 L 8 -8 L 40 0 L 8 8 L 0 40 L -8 8 L -40 0 L -8 -8 Z", "#fffbe6", 4)}</g></g>')
    from v2 import manos

    def mano(x, lado, t):
        codo = (x + lado * 190, 1500)
        muneca = (x + lado * 40, 1180)
        ang = math.atan2(muneca[1] - codo[1], muneca[0] - codo[0])
        g = (p_(capsula(codo, 82, muneca, 44), EZIO.color, 9)
             + p_(capsula(lerp(codo, muneca, 0.84), 52, muneca, 48), EZIO.interior, 8)
             + escribir([manos.mano("abierta", muneca, ang, -lado, 2.2, EZIO.piel, 7, oscuro(EZIO.piel, 0.2))]))
        return anim("translate", [0, t, t + 0.6], [f"{lado * 160} 640", f"{lado * 160} 640", "0 0"], dur, g)

    contenido = zoom(caja + luz + tunica + brazal + chispa + tapa, 512, 860, [0, dur], [1.0, 1.08], dur, "0.3 0.1 0.6 1")
    return Plano(uid, dur, esc.Capas(fondo, contenido, ""), delante=mano(270, -1, 1.1) + mano(754, 1, 1.35),
                 atmosfera=atm.polvo(17, 30, "#ffe9b8", 300, 1200, 0.8), vineta=0.8, camara=0, t_foto=2.8)


def S011():
    """Medio: Ezio alza el brazo y la hoja sale de la muñeca; detrás, su padre encapuchado."""
    uid, dur = "S011", DUR["S011"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#2a1832")
             + atm.brillo(uid + "a", 700, 640, 560, 620, "#d8803a", 0.45))
    padre = GIOVANNI.con(superior="tunica", color="#f2eee4", pantalon="#4a3b36", accesorios=("capucha", "bigote"))
    fantasma = figura(padre, POSES["brazos_cruzados"], 690, 1400, 1.5, uid + "g", -14, "determinacion")
    fantasma = aparece(anim("translate", [0, 0.7, 1.9], ["80 0", "80 0", "0 0"], dur,
                            silueta(fantasma, uid + "s", "#e8b878", 0.62, 0.55)), 0.7, 1.0)
    base = POSES["de_pie"].con(cabeza_baja=4, mano_a="puno")
    alza = base.con(brazo_a=((58, 34), (162, 26)), cabeza_giro=-14, cabeza_baja=8)
    ez = Actor(EZIO, base, Vista(giro=18), "sorpresa", (-0.5, 0.3), luz=-1, borde="#ffc46a", claves=[
        (0.1, {}), (0.65, {"pose": alza, "expresion": "miedo", "mirada": (-0.8, 0)}), (1.3, {}),
        (2.0, {"expresion": "determinacion"})])
    enc = encuadrar("medio", ez.esqueleto(), x=590, ajuste=0.86, dy=300)
    codos, angulos, largos, ts = [], [], [], []
    for t, est in ez.estados():
        e_ = ez.esqueleto(est)
        c, m = enc.punto(e_.xy(e_.brazos3["a"][1])), enc.punto(e_.xy(e_.brazos3["a"][2]))
        ts.append(t)
        codos.append(f"{f(m[0])} {f(m[1])}")
        angulos.append(f(math.degrees(math.atan2(m[1] - c[1], m[0] - c[0])) + 90))
        largos.append(math.hypot(m[0] - c[0], m[1] - c[1]))
    largo = largos[-1]
    k = enc.s
    brazal = (p_(capsula((0, largo * 0.82), 30 * k, (0, 20 * k), 23 * k), CUERO, 8)
              + p_(f"M {-24 * k} {largo * 0.3} h {48 * k} M {-27 * k} {largo * 0.6} h {54 * k}", borde=14, color="#3a2216")
              + r(14 * k, 6 * k, 18 * k, largo * 0.55, ACERO, 6, 8))
    hoja = (f'<clipPath id="{uid}h"><rect x="-60" y="-420" width="120" height="420"/></clipPath>'
            f'<g transform="translate({f(30 * k)} {f(-4 * k)})"><g clip-path="url(#{uid}h)">'
            + anim("translate", [0, 0.85, 1.0], ["0 280", "0 280", "0 0"], dur, hoja_cuchilla(230)) + "</g></g>")
    arma = anim("translate", ts, codos, dur, anim("rotate", ts, angulos, dur, brazal + hoja, SUAVE), SUAVE)
    brillo_ = aparece(se_va(atm.brillo(uid + "h", float(codos[-1].split()[0]), float(codos[-1].split()[1]) - 130, 220, 260, "#eaf6ff", 0.9), 1.5, 0.5), 0.98, 0.1)
    return Plano(uid, dur, esc.Capas(fondo, fantasma, ""), actores=[(ez, enc)],
                 delante=arma + brillo_ + destello(1.0, "#eaf2ff", 0.35, 0.25),
                 atmosfera=atm.polvo(19, 30, "#ffe9b8", 200, 1200, 0.7), vineta=0.8, camara=0, t_foto=2.3)


def S012():
    """Pantalla partida: a un lado el asesino de blanco, al otro el caballero templario."""
    uid, dur = "S012", DUR["S012"]
    corte_i = "M -200 -200 H 610 L 414 1736 H -200 Z"
    corte_d = "M 610 -200 H 1224 V 1736 H 414 Z"
    izq = (r(-200, -200, 900, 1940, "#2f5a86") + atm.brillo(uid + "i", 250, 700, 460, 640, "#bfe4ff", 0.6)
           + casas(71, 1300, 100, 260, 0.45, "#1c2f52", -200, 640))
    der = (r(380, -200, 850, 1940, "#7a1c24") + atm.brillo(uid + "d", 780, 700, 460, 640, "#ffb060", 0.55)
           + estandarte(850, 420, 440, "#efe9dc", 0.3) + casas(73, 1340, 60, 200, 0.5, "#4a0e18", 380, 1224))
    base = POSES["decidido"]
    ase = Actor(ASESINO, base, Vista(giro=28), "determinacion", (0.7, 0), luz=1, borde="#cfe8ff", parpadeos=(2.4,),
                claves=[(1.6, {}), (2.2, {"pose": base.con(cabeza_baja=12), "expresion": "furia"})])
    tem = Actor(TEMPLARIO, base, Vista(giro=-28), "desprecio", (-0.7, 0), luz=-1, borde="#ffc46a", fase=0.9,
                claves=[(2.3, {}), (2.9, {"expresion": "furia"})])
    a = actor_suelto(uid, 0, ase, encuadrar("americano", ase.esqueleto(), x=300, ajuste=0.7, dy=300), dur)
    b = actor_suelto(uid, 1, tem, encuadrar("americano", tem.esqueleto(), x=735, ajuste=0.7, dy=330), dur)
    escena = (f'<clipPath id="{uid}ci"><path d="{corte_i}"/></clipPath><clipPath id="{uid}cd"><path d="{corte_d}"/></clipPath>'
              f'<g clip-path="url(#{uid}ci)">{izq}{anim("translate", [0, 0.6], ["-420 0", "0 0"], dur, a)}</g>'
              f'<g clip-path="url(#{uid}cd)">{der}{anim("translate", [0, 0.6], ["420 0", "0 0"], dur, b)}</g>')
    raya = (p_("M 610 -40 L 414 1576", borde=34) + p_("M 610 -40 L 414 1576", borde=16, color=ORO))
    raya = aparece(raya, 0.3, 0.2) + destello(0.6, "#fff0c0", 0.5)
    return Plano(uid, dur, esc.Capas(), actores=[(escena + raya, None)],
                 atmosfera=atm.polvo(21, 26, "#ffe9b8", 200, 1300, 0.6),
                 rotulos=[rotulo("ASESINOS", 300, 58, caja="#2f5a86", t=1.8, x=292),
                          rotulo("TEMPLARIOS", 300, 56, caja=ROJO, t=2.5, x=718)],
                 vineta=0.6, camara=0, t_foto=3.4)


def S013():
    """Dos tiempos: la llegada a la villa de la Toscana y el entrenamiento a espada con Mario."""
    uid, dur = "S013", DUR["S013"]
    corte = 2.15
    # 1. llegada
    f1 = (cielo(uid, 900, [(0, "#4a86c8"), (0.7, "#bfe0ee"), (1, "#f8dc9a")], (170, 430), "#fff4e0")
          + colinas(800, "#a8b46a", 81, 100) + colinas(880, "#c9a850", 82, 70))
    villa = r(330, 620, 560, 250, "#e0b070", 8)
    for i in range(14):
        villa += r(330 + i * 40, 592, 26, 30, "#e0b070", 6)
    for x, h in ((300, 300), (840, 280), (560, 380)):
        villa += r(x, 870 - h, 100, h, "#d49a5e", 8) + p_(f"M {x - 16} {870 - h} L {x + 50} {790 - h} L {x + 116} {870 - h} Z", TERRA, 8)
        villa += p_(f"M {x + 32} {920 - h} v -20 q 18 -26 36 0 v 20 Z", "#4a2a38", 5)
    villa += p_("M 448 870 v -90 q 46 -66 92 0 v 90 Z", "#4a2a38", 8)
    for x in (690, 750, 810):
        villa += p_(f"M {x} 760 v -30 q 16 -24 32 0 v 30 Z", "#4a2a38", 5)
    camino = p_("M 470 870 C 560 960 260 1020 300 1180 C 320 1290 220 1420 160 1600 L 800 1600 C 720 1380 480 1290 450 1180 "
                "C 420 1060 700 960 530 870 Z", "#e8c890", 6)
    arboles = "".join(cipres(x, y, h, fase=x / 300) for x, y, h in ((110, 960, 330), (200, 900, 240), (930, 930, 300), (860, 1060, 260), (60, 1180, 400)))
    m1 = f1 + villa + colinas(960, "#b8a04a", 83, 30) + camino + arboles
    camina = POSES["caminar"]
    paso2 = camina.con(brazo_a=camina.brazo_b, brazo_b=camina.brazo_a, pierna_a=camina.pierna_b, pierna_b=camina.pierna_a)
    huyen = ""
    for i, (p, x, y, s, expr) in enumerate(((MARIA, 330, 1150, 0.52, "tristeza"), (EZIO, 500, 1185, 0.56, "determinacion"),
                                            (CLAUDIA, 660, 1140, 0.49, "miedo"))):
        a = Actor(p, camina, Vista(giro=25), expr, fase=i * 0.5, respira=False,
                  claves=[(0.36 * k, {"pose": paso2 if k % 2 else camina}) for k in range(1, 7)])
        huyen += actor_suelto(uid, i, a, Encuadre(x, y, s), dur)
    uno = zoom(m1 + anim("translate", [0, corte + 0.3], ["-90 40", "70 -40"], dur, huyen, "0.3 0.2 0.7 0.8"),
               512, 900, [0, corte], [1.0, 1.1], dur, "0.3 0.1 0.6 1")
    # 2. entrenamiento
    f2 = cielo(uid + "b", 980, [(0, "#4a86c8"), (0.7, "#c9e4ee"), (1, "#f8d48a")], None, "#fff4e0", 9)
    muro = r(esc.X0, 760, esc.X1 - esc.X0, 270, "#d49a5e", 8) + r(esc.X0, 730, esc.X1 - esc.X0, 46, "#efc98e", 8)
    for y in (830, 900, 970):
        muro += p_(f"M {esc.X0} {y} H {esc.X1}", borde=5, color="#a8703e")
    m2 = (f2 + colinas(700, "#a8b46a", 85, 90) + cipres(150, 740, 280) + cipres(880, 740, 330, fase=1.0) + muro
          + r(esc.X0, 1030, esc.X1 - esc.X0, 800, "#c9a066", 8))
    guardia = POSES["decidido"].con(mano_a="puno", mano_b="puno", pierna_a=((14, -18), (10, -22)), pierna_b=((14, 24), (10, 4)))
    g1 = guardia.con(brazo_b=((30, 50), (50, 80)), torso=4)
    g2 = guardia.con(brazo_b=((66, 40), (96, 40)), torso=14)
    g1a = guardia.con(brazo_a=((30, 50), (50, 80)), torso=4)
    g2a = guardia.con(brazo_a=((66, 40), (96, 40)), torso=14)
    golpes = [(corte + 0.45, g2, g2a), (corte + 0.85, g1, g1a), (corte + 1.3, g2, g2a), (corte + 1.75, g1, g1a), (corte + 2.2, g2, g2a)]
    ez = Actor(EZIO, g1, Vista(giro=50), "determinacion", (0.6, 0), respira=False, claves=[(t, {"pose": a}) for t, a, _ in golpes])
    mario = Actor(MARIO, g1a, Vista(giro=-42), "furia", (-0.6, 0), respira=False, luz=1,
                  claves=[(t, {"pose": b}) for t, _, b in golpes])
    e1, e2 = Encuadre(262, 1180, 0.82), Encuadre(770, 1180, 0.86)

    def con_espada(i, actor, enc, mano):
        ts, pos, ang = [], [], []
        for t, est in actor.estados():
            esq = actor.esqueleto(est)
            q = enc.punto(esq.marca(mano))
            ts.append(t)
            pos.append(f"{f(q[0])} {f(q[1])}")
            ang.append(("62" if mano == "mano_b" else "-62") if est["pose"].torso < 8 else ("38" if mano == "mano_b" else "-38"))
        hoja = anim("translate", ts, pos, dur, anim("rotate", ts, ang, dur, espada(0, 0, 0, 290), SUAVE), SUAVE)
        return actor_suelto(uid, i, actor, enc, dur) + hoja

    choque = ""
    for t, *_ in golpes[1:]:
        choque += aparece(se_va(f'<g transform="translate(512 640)">{p_("M 0 -80 L 16 -18 L 80 -30 L 30 10 L 66 66 L 6 34 L -30 86 L -24 24 L -84 6 L -24 -16 L -46 -72 L -2 -26 Z", "#fff3a8", 8)}</g>', t + 0.14, 0.2), t - 0.04, 0.08)
    dos = m2 + sombra(262, 1188, 130) + sombra(770, 1188, 160) + con_espada(3, ez, e1, "mano_b") + con_espada(4, mario, e2, "mano_a") + choque
    dos = aparece(zoom(dos, 512, 860, [0, corte, dur], [1.12, 1.12, 1.0], dur), corte, 0.2)
    return Plano(uid, dur, esc.Capas(uno + dos), atmosfera=atm.polvo(23, 24, "#fff0c0", 500, 1200, 0.6),
                 vineta=0.45, camara=0, t_foto=3.5)


def S014():
    """Detalle: los retratos de los conspiradores se tachan uno a uno."""
    uid, dur = "S014", DUR["S014"]
    fondo = r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#5a3020")
    for i in range(-2, 16):
        fondo += r(esc.X0, i * 130, esc.X1 - esc.X0, 122, mezcla("#6a3a24", "#4a2618", (i % 3) / 3), 6)
    perg = (p_("M 100 330 Q 300 300 512 330 Q 740 356 924 322 L 940 1190 Q 720 1166 512 1194 Q 300 1220 84 1184 Z", "#ecd9ac", 10)
            + p_("M 150 388 Q 512 370 876 388", borde=7, color="#a8855a"))
    gente = (
        Personaje("c1", piel="#e3b090", pelo=("melena", "#c08a3a"), color="#2b4f8a", mandibula="fina"),
        Personaje("c2", piel="#e6b898", pelo=("calvo", "#6a5a4e"), color="#3a2a40", accesorios=("sombrero_juez", "perilla_gris")),
        Personaje("c3", piel="#c9926c", pelo=("corto", "#241812"), color="#6a2a2a", barba="completa", accesorios=("boina",)),
        Personaje("c4", piel="#eec3a4", pelo=("engominado", "#7a7068"), color="#2f5a42", accesorios=("arrugas", "bigote")))
    sitios = ((306, 580), (718, 580), (306, 960), (718, 960))
    cuadros, cruces, pluma_pos, pluma_t = "", "", [], []
    for i, (p, (x, y)) in enumerate(zip(gente, sitios)):
        marco = (r(x - 158, y - 176, 316, 352, "#8a5a30", 9, 14) + r(x - 134, y - 152, 268, 304, "#d8b87a", 6, 6)
                 + f'<clipPath id="{uid}m{i}"><rect x="{x - 134}" y="{y - 152}" width="268" height="304"/></clipPath>'
                 + f'<g clip-path="url(#{uid}m{i})">{rostro(p, x, y - 2, 0.84, uid + p.nombre, 0.12 if i % 2 == 0 else -0.12, "desprecio")}</g>')
        cuadros += anim("translate", [0, 0.08 * i, 0.08 * i + 0.45], ["0 80", "0 80", "0 0"], dur, aparece(marco, 0.08 * i, 0.15))
        t = 0.9 + i * 0.85
        for k, d in enumerate((f"M {x - 124} {y - 138} L {x + 124} {y + 138}", f"M {x + 124} {y - 138} L {x - 124} {y + 138}")):
            for col, w in ((TINTA, 52), (ROJO, 34)):
                cruces += (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="380 400" '
                           f'stroke-dashoffset="380" opacity="0"><set attributeName="opacity" to="1" begin="{f(t + k * 0.18)}s" fill="freeze"/>'
                           f'<animate attributeName="stroke-dashoffset" begin="{f(t + k * 0.18)}s" dur="0.18s" fill="freeze" values="380;0"/></path>')
        pluma_t += [t - 0.05, t + 0.14, t + 0.18, t + 0.36]
        pluma_pos += [f"{x - 124} {y - 138}", f"{x + 124} {y + 138}", f"{x + 124} {y - 138}", f"{x - 124} {y + 138}"]
    from v2 import manos
    mano = (p_(capsula((420, 620), 92, (130, 190), 50), "#f2eee4", 9) + p_(capsula((270, 410), 66, (110, 165), 50), CUERO, 9)
            + p_("M 0 0 L 120 170", borde=14) + p_("M 0 0 L 120 170", borde=6, color=CREMA)
            + p_("M 30 44 C 140 40 250 90 270 200 C 180 190 90 150 60 86 Z", "#f4f0e6", 8)
            + escribir([manos.mano("sujeta", (112, 162), math.radians(236), 1, 2.3, EZIO.piel, 7, oscuro(EZIO.piel, 0.2))]))
    mano = anim("translate", [0] + pluma_t, ["700 1500"] + pluma_pos, dur, mano, "0.4 0 0.6 1")
    vela = antorcha(uid + "v", 920, 300, 0.9).replace(MADERA, CREMA)
    mesa = zoom(perg + cuadros + cruces, 512, 760, [0, dur], [0.97, 1.05], dur, "0.3 0.1 0.6 1")
    return Plano(uid, dur, esc.Capas(fondo, mesa + vela, ""), delante=mano,
                 atmosfera=atm.polvo(25, 24, "#ffd9a0", 300, 1200, 0.6), vineta=0.7, camara=0, t_foto=3.0)


def S015():
    """Contrapicado: Rodrigo Borgia sale de la sombra y mueve los hilos de sus hombres."""
    uid, dur = "S015", DUR["S015"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#1c0c1c") + rayos(512, 640, "#c8323a", 0.2, 10, 18, dur)
             + atm.brillo(uid + "a", 512, 700, 620, 700, "#c8323a", 0.55))
    for x in (30, 880):
        fondo += r(x, -100, 110, 1500, "#3a1a28", 8) + r(x + 34, -100, 16, 1500, "#5a2a38")
    base = POSES["de_pie"].con(brazo_a=((40, 40), (70, 70)), brazo_b=((40, 40), (70, 70)), mano_a="abierta",
                               mano_b="abierta", cabeza_baja=10)
    tira = base.con(brazo_a=((52, 40), (104, 60)), cabeza_baja=14, cabeza_ladeo=6)
    tira2 = base.con(brazo_b=((52, 40), (104, 60)), cabeza_baja=14, cabeza_ladeo=-4)
    rod = Actor(RODRIGO, base, Vista(giro=-8, picado=-12), "desprecio", (0, 0.5), luz=1, borde="#ff6a4a", claves=[
        (0.3, {}), (0.9, {"pose": tira}), (1.7, {"pose": tira2, "expresion": "desprecio"}), (2.6, {"pose": base.con(cabeza_baja=16)})])
    enc = encuadrar("contrapicado", rod.esqueleto(), x=512, ajuste=0.72, dy=330)
    cuerpo = anim("translate", [0, 0.7], ["0 90", "0 0"], dur, actor_suelto(uid, 0, rod, enc, dur))
    cuerpo = zoom(cuerpo, 512, 700, [0, dur], [0.96, 1.06], dur, "0.3 0.1 0.6 1")
    q = [enc.punto(rod.esqueleto().marca(m)) for m in ("mano_a", "mano_b")]
    hilos, titeres = "", ""
    for i, (x, y, mano) in enumerate(((170, 1100, 0), (330, 1230, 0), (694, 1230, 1), (854, 1100, 1))):
        sube = ["0 0", f"0 {-50 if i % 2 == 0 else 24}", f"0 {24 if i % 2 == 0 else -50}", "0 0"]
        hombre = (RIVAL, JUEZ, GUARDIA, FEDERICO.con(nombre="c4", color="#2f5a42", barba="completa"))[i]
        mu = silueta(figura(hombre, POSES["de_pie"].con(cabeza_baja=12, brazo_a=((40, 10), (60, 20)), brazo_b=((40, 10), (60, 20))),
                            0, 130, 0.36, f"{uid}t{i}", 10 if x < 512 else -10, "neutral", respira=False),
                     f"{uid}s{i}", "#e8a070", 1, 0.45)
        titeres += f'<g transform="translate({x} {y})">' + anim("translate", [0, 0.9, 1.7, 2.6], sube, dur, mu, SUAVE) + "</g>"
        hx, hy = q[mano]
        base_d = f"M {f(hx)} {f(hy)} L {x} {y - 125}"
        vals = ";".join(f"M {f(hx)} {f(hy)} L {x} {y - 125 + int(v.split()[1])}" for v in sube)
        hilos += (f'<path d="{base_d}" stroke="#ffe8b8" stroke-width="6" fill="none">'
                  f'<animate attributeName="d" dur="{f(dur)}s" fill="freeze" keyTimes="0;{0.9 / dur:.3f};{1.7 / dur:.3f};{2.6 / dur:.3f};1" '
                  f'values="{vals};M {f(hx)} {f(hy)} L {x} {y - 125}"/></path>')
    return Plano(uid, dur, esc.Capas(fondo), actores=[(cuerpo, None)], delante=hilos + titeres,
                 atmosfera=atm.humo(uid + "h", 160, 1400, "#6a2a44", 8, 700, 3.4, 2.0) + atm.humo(uid + "i", 880, 1400, "#6a2a44", 8, 700, 3.0, 2.0),
                 rotulos=[rotulo("RODRIGO\nBORGIA", 360, 80, caja=ROJO, t=0.45)], vineta=0.85, t_foto=2.0)


def S016():
    """Primer plano: la tiara desciende sobre Rodrigo, ya de blanco."""
    uid, dur = "S016", DUR["S016"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#d99a3a") + rayos(512, 620, "#fff0b8", 0.4, 16, 24, dur)
             + atm.brillo(uid + "a", 512, 620, 560, 620, "#fff6d0", 0.85))
    sin = PAPA.con(accesorios=("nariz_grande", "arrugas"))
    base = POSES["de_pie"]
    claves = [(0.3, {}), (1.0, {"mirada": (0, -0.7)}), (1.5, {"mirada": (0, 0), "expresion": "feliz", "pose": base.con(cabeza_baja=4)}),
              (2.3, {"expresion": "desprecio", "pose": base.con(cabeza_baja=12, cabeza_ladeo=-5)})]
    rod = Actor(sin, base, Vista(giro=10), "neutral", (0, -0.3), luz=-1, parpadeos=(), claves=claves)
    enc = encuadrar("primer", rod.esqueleto(), x=512, ajuste=0.68, dy=360)
    cab = rod.esqueleto(rod.estados()[2][1])
    cx, cy, ce, _ = cab.proy(cab.cabeza3)
    px, py = enc.punto((cx, cy))
    s = enc.s * ce
    psi = math.radians(10)
    tiara = escribir([_accesorios(PAPA.con(accesorios=("tiara",)), psi, 6 / s * 1.4)])
    tiara = (f'<g transform="translate({f(px)} {f(py)})">'
             + anim("translate", [0, 1.2], ["0 -260", "0 0"], dur, f'<g transform="scale({f(s)})">{tiara}</g>') + "</g>")
    cetro = (p_("M 850 1420 L 850 560", borde=34) + p_("M 850 1420 L 850 560", borde=20, color=ORO)
             + p_("M 850 560 V 420 M 796 470 H 904 M 812 524 H 888", borde=30) + p_("M 850 560 V 420 M 796 470 H 904 M 812 524 H 888", borde=16, color=ORO))
    return Plano(uid, dur, esc.Capas(fondo), actores=[(rod, enc)], delante=tiara + destello(1.2, "#fffbe0", 0.55),
                 detras=anim("translate", [0, 1.4, 2.0], ["260 0", "260 0", "0 0"], dur, cetro),
                 atmosfera=atm.polvo(27, 44, "#fffbe0", 200, 1300, 0.95), vineta=0.55, t_foto=2.3)


def S017():
    """General en el Vaticano: Ezio, en pie, ante Rodrigo de rodillas; la hoja vuelve a entrar."""
    uid, dur = "S017", DUR["S017"]
    fondo, medio = salon(uid, 930)
    arm = POSES["decidido"].con(brazo_b=((40, 50), (60, 80)), mano_b="puno", mano_a="puno", cabeza_baja=12,
                                pierna_b=((16, 20), (8, 0)))
    baja = POSES["decidido"].con(brazo_b=((14, 6), (8, 8)), mano_b="relajada", mano_a="relajada", cabeza_baja=6)
    ez = Actor(ASESINO, arm, Vista(giro=42), "furia", (0.6, 0.4), luz=1, borde="#fff0c0", claves=[
        (0.3, {}), (0.8, {"pose": arm.con(torso=8)}), (2.0, {}), (2.9, {"pose": baja, "expresion": "tristeza"})])
    ee = Encuadre(330, 1175, 0.92)
    suplica = POSES["de_rodillas"].con(brazo_a=((34, 46), (112, 66)), brazo_b=((34, 46), (112, 66)), mano_a="abierta",
                                       mano_b="abierta", torso=-8)
    rendido = POSES["de_rodillas"].con(torso=14, cabeza_baja=18)
    rod = Actor(PAPA, suplica, Vista(giro=-40), "miedo", (-0.6, -0.5), fase=0.8, claves=[
        (2.4, {}), (3.2, {"expresion": "sorpresa"}), (4.0, {"pose": rendido, "expresion": "tristeza", "mirada": (0, 0.4)})])
    er = Encuadre(742, 1180, 0.9)
    ts, pos, ang = [], [], []
    for t, est in ez.estados():
        e_ = ez.esqueleto(est)
        q = ee.punto(e_.marca("mano_b"))
        c = ee.punto(e_.xy(e_.brazos3["b"][1]))
        ts.append(t)
        pos.append(f"{f(q[0])} {f(q[1])}")
        ang.append(f(math.degrees(math.atan2(q[1] - c[1], q[0] - c[0])) + 90))
    hoja = anim("translate", [0, 2.3, 2.75], ["0 0", "0 0", "0 190"], dur, hoja_cuchilla(170))
    hoja = f'<clipPath id="{uid}h"><rect x="-60" y="-260" width="120" height="270"/></clipPath><g clip-path="url(#{uid}h)">{hoja}</g>'
    hoja = anim("translate", ts, pos, dur, anim("rotate", ts, ang, dur, hoja, SUAVE), SUAVE)
    caido = (f'<g transform="translate(560 1215) rotate(100)">' + r(-12, -190, 24, 330, ORO, 6, 8)
             + p_("M 0 -190 V -250 M -34 -214 H 34", borde=26) + p_("M 0 -190 V -250 M -34 -214 H 34", borde=13, color=ORO) + "</g>")
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(330, 1180, 140) + sombra(742, 1186, 160),
                 actores=[(rod, er), (ez, ee)], delante=hoja + caido,
                 atmosfera=atm.polvo(29, 30, "#ffe9b8", 200, 1100, 0.7), vineta=0.6, t_foto=1.6)


def S018():
    """Primer plano: Ezio cierra los ojos; detrás, el recuerdo de su padre y sus hermanos se desvanece."""
    uid, dur = "S018", DUR["S018"]
    fondo = (r(esc.X0, -200, esc.X1 - esc.X0, H + 300, "#24344e")
             + atm.brillo(uid + "a", 512, 620, 600, 600, "#ffc070", 0.6))
    quieto = POSES["de_pie"]
    familia = (figura(GIOVANNI, quieto, 196, 900, 0.82, uid + "g", 14, "feliz")
               + figura(FEDERICO, quieto, 830, 880, 0.78, uid + "f", -14, "feliz")
               + figura(PETRUCCIO, quieto, 866, 1150, 0.55, uid + "p", -10, "feliz"))
    familia = silueta(familia, uid + "s", "#ffd9a0", 0.85, 0.55)
    recuerdo = se_va(anim("translate", [0, dur], ["0 0", "0 -90"], dur, familia, "0.4 0 0.8 0.6"), 2.0, 1.8)
    base = POSES["de_pie"]
    cerrados = replace(cara.EXPRESIONES["tristeza"], parpado=1.0, parpado_inf=0.3)
    ez = Actor(ASESINO, base, Vista(giro=-10), "dolor", (-0.5, 0), luz=1, borde="#ffc070", parpadeos=(), claves=[
        (0.3, {}), (1.1, {"expresion": "tristeza", "mirada": (0, 0.4), "pose": base.con(cabeza_baja=8)}),
        (2.0, {"expresion": cerrados, "pose": base.con(cabeza_baja=14, cabeza_ladeo=4)}),
        (3.1, {}), (3.8, {"expresion": "neutral", "mirada": (0, 0), "pose": base.con(cabeza_baja=0)})])
    enc = encuadrar("primer", ez.esqueleto(), x=512, ajuste=0.64, dy=500)
    cuerpo = zoom(actor_suelto(uid, 0, ez, enc, dur), 512, 850, [0, dur], [1.0, 1.1], dur, "0.3 0.1 0.6 1")
    return Plano(uid, dur, esc.Capas(fondo, recuerdo, ""), actores=[(cuerpo, None)],
                 atmosfera=atm.polvo(31, 40, "#ffd9a0", 200, 1300, 0.85), vineta=0.7, t_foto=1.5)


def S019():
    """Sobre el hombro de Ezio: Rodrigo de rodillas espera; la hoja, fuera, duda y se guarda."""
    uid, dur = "S019", DUR["S019"]
    fondo, medio = salon(uid, 900)
    suplica = POSES["de_rodillas"].con(brazo_a=((20, 30), (-30, 100)), brazo_b=((20, 30), (-30, 100)), mano_a="puno",
                                       mano_b="puno", cabeza_baja=-10)
    rod = Actor(PAPA, suplica, Vista(giro=-14, picado=14), "miedo", (-0.5, -0.6), claves=[
        (1.0, {}), (1.7, {"mirada": (-0.3, -0.7), "expresion": "tristeza"}), (2.6, {"expresion": "sorpresa"})])
    er = Encuadre(610, 1190, 1.02)
    ez = Actor(ASESINO, POSES["de_pie"], Vista(giro=152), "neutral", luz=-1, parpadeos=(), penumbra=0.12)
    ee = Encuadre(225, 1690, 1.42)
    brazo = guantelete(uid, 290, 1150, 26, 0.72, dur, t=0.25, retrae=2.3)
    brazo = anim("translate", [0, 0.3, 1.8, 2.6], ["-40 80", "0 0", "0 0", "-20 50"], dur, brazo, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), detras=sombra(610, 1196, 180) + atm.brillo(uid + "f", 610, 860, 330, 420, "#fff0c0", 0.4),
                 actores=[(rod, er), (ez, ee)], delante=brazo,
                 atmosfera=atm.polvo(33, 26, "#ffe9b8", 200, 1100, 0.6),
                 rotulos=[rotulo("¿LO PERDONAS?", 320, 80, t=0.35)], vineta=0.75, t_foto=1.6)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ================================================================ hojas de reparto

HOJAS = ("ezio", "giovanni", "hermanos", "mario", "rodrigo", "madre_hermana")


def hoja_personaje(nombre):
    suelo = 1270
    q = POSES["de_pie"]

    def una(p, x, s, uid, giro=8, expr="determinacion", pose=q):
        return sombra(x, suelo + 10, 170 * s, 0.2) + figura(p, pose, x, suelo, s, uid, giro, expr)

    if nombre == "ezio":
        cuerpo = una(EZIO, 300, 0.95, "hez", 12, "feliz") + una(ASESINO, 724, 0.95, "has", -12)
    elif nombre == "hermanos":
        cuerpo = una(FEDERICO, 370, 1.12, "hfe", 10, "feliz") + una(PETRUCCIO, 700, 0.76, "hpe", -10, "feliz")
    elif nombre == "madre_hermana":
        cuerpo = una(MARIA, 350, 1.06, "hma", 10, "neutral") + una(CLAUDIA, 690, 0.98, "hcl", -10, "feliz")
    elif nombre == "rodrigo":
        cuerpo = una(RODRIGO, 300, 0.94, "hro", 12, "desprecio") + una(PAPA, 724, 0.94, "hpa", -12, "desprecio")
    else:
        p, s = {"giovanni": (GIOVANNI, 1.18), "mario": (MARIO, 1.18)}[nombre]
        cuerpo = una(p, 512, s, "h" + nombre, 10, "neutral", POSES["decidido"] if nombre == "mario" else q)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#f1e8d8"/>{cuerpo}</svg>')


def main(argv):
    SALIDA.mkdir(parents=True, exist_ok=True)
    desconocidos = [a for a in argv if a not in PLANOS and a not in HOJAS and a != "hoja"]
    if desconocidos:
        raise SystemExit(f"no conozco: {' '.join(desconocidos)}")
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
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=384)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
