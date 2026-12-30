"""
«Sonic Adventure 2: la historia de Shadow»: 22 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/shadow.py                # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/shadow.py S003 sonic     # algo suelto

Salida: data/ilustraciones/sonic_adventure_2_la_historia_de_shadow/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: ni logos ni material del juego.

Los erizos usan el mismo esqueleto, poses, expresiones y gestos de la librería;
aquí solo cambian las proporciones y cómo se pintan cabeza, púas, torso,
brazos, piernas y calzado (se sustituyen las funciones de `rig` y `cara` solo
para los personajes marcados como erizo).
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
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, mezcla, capsula, suave, union,  # noqa: E402
                     escribir, transforma, ciclo, lerp, LLEGA, SUAVE, ARRANCA)
from v2.camara import Encuadre  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "sonic_adventure_2_la_historia_de_shadow"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-05" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, ANCHO = esc.X0, esc.X1 - esc.X0
ORO = "#f6c63c"
ROJO = "#d8303c"
BLANCO = "#f7f6f0"
CARNE = "#f2c292"
QUIETO = POSES["de_pie"]


# ================================================================ reparto

SHADOW = Personaje("shadow", piel="#2a2838", pelo=("pua_shadow", "#2a2838"), ojos="#e8202c",
                   superior="erizo", color="#2a2838", interior=BLANCO, pantalon="#2a2838",
                   zapatos="#f0eef2", corpulencia=0.74, accesorios=("erizo", "shadow"))
SONIC = Personaje("sonic", piel="#1f5fd0", pelo=("pua_sonic", "#1f5fd0"), ojos="#27a84a",
                  superior="erizo", color="#1f5fd0", interior=CARNE, pantalon="#1f5fd0",
                  zapatos="#d8262f", corpulencia=0.74, accesorios=("erizo", "sonic"))
AMY = Personaje("amy", piel="#ee6fa4", pelo=("pua_amy", "#ee6fa4"), ojos="#2f9a58",
                superior="erizo", color="#ee6fa4", interior=CARNE, pantalon="#ee6fa4",
                zapatos="#d8303c", corpulencia=0.72, accesorios=("erizo", "amy"))
ORO_CLARO = "#ffd23a"
SUPER_SHADOW = SHADOW.con(piel=ORO_CLARO, color=ORO_CLARO, pantalon=ORO_CLARO,
                          pelo=("pua_shadow", ORO_CLARO), zapatos="#fff0b0",
                          accesorios=("erizo", "shadow", "super"))
SUPER_SONIC = SONIC.con(piel="#ffdc46", color="#ffdc46", pantalon="#ffdc46",
                        pelo=("pua_super", "#ffdc46"), ojos="#e8402c",
                        accesorios=("erizo", "sonic", "super"))

MARIA = Personaje("maria", piel="#f8d9c4", pelo=("maria", "#f5d470"), ojos="#2f7fd0",
                  superior="vestido_maria", color="#3f7fd8", interior=BLANCO, pantalon="#f8d9c4",
                  zapatos="#2b3f7a", mandibula="redonda", corpulencia=0.82, accesorios=("nina",))
GERALD = Personaje("gerald", piel="#e8bc9c", pelo=("gerald", "#eceef4"), ojos="#4a5a70",
                   superior="abrigo", color="#eef0f4", interior="#5a6a86", pantalon="#4a4e62",
                   zapatos="#2a1c18", mandibula="redonda", corpulencia=1.08,
                   accesorios=("bigote_blanco",))
EGGMAN = Personaje("eggman", piel="#f0c0a0", pelo=("calvo", "#f0c0a0"), ojos="#2a2a3a",
                   superior="eggman", color="#d32f2f", interior="#f6c63c", pantalon="#26222e",
                   zapatos="#1c1a22", mandibula="redonda", corpulencia=1.75,
                   accesorios=("bigote_naranja", "gafas_eggman"))
SOLDADO = Personaje("soldado", piel="#d9a882", pelo=("rapado", "#2a211c"), ojos="#33291f",
                    superior="militar", color="#4a5a48", interior="#2c3428", pantalon="#3a4636",
                    zapatos="#1a1814", corpulencia=1.12, accesorios=("casco",))


def _erizo(p):
    return "erizo" in p.accesorios


# ================================================================ rig de erizo

_cabeza_base = cara.cabeza
_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna
_init_base = rig.Esqueleto.__init__
K_TORSO = 0.7          # torso corto
K_CABEZA = 1.38        # cabeza grande


def _cam(d, color, o, borde=1.0, op=1):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=o * borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op)


def _lin(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _init(self, p, pose, vista):
    if not _erizo(p):
        return _init_base(self, p, pose, vista)
    self.p, self.pose, self.vista = p, pose, vista
    piernas, bajo = {}, None
    for n, lado in (("a", -1), ("b", 1)):
        muslo, espinilla = getattr(pose, "pierna_" + n)
        cadera = (lado * 30, 250, 0)
        rodilla = rig._mas(cadera, rig._dir(lado, muslo), 118)
        tobillo = rig._mas(rodilla, rig._dir(lado, espinilla), 112)
        piernas[n] = [cadera, rodilla, tobillo]
        b = min(tobillo[1] - 26, rodilla[1] - 24)
        bajo = b if bajo is None else min(bajo, b)
    self.caida = bajo
    self.piernas3 = {n: [rig._mas(q, (0, -bajo, 0)) for q in v] for n, v in piernas.items()}
    self.pelvis = (0, 250 - bajo, 0)
    base_torso = rig.Esqueleto._torso
    self._torso = lambda q: base_torso(self, (q[0], q[1] * K_TORSO, q[2]))
    self.brazos3 = {}
    for n, lado in (("a", -1), ("b", 1)):
        h, c = getattr(pose, "brazo_" + n)
        hombro = base_torso(self, (lado * 52, 112, 0))
        a = math.radians(pose.torso)
        codo = rig._mas(hombro, rig._dir(lado, h), 100)
        muneca = rig._mas(codo, rig._dir(lado, c), 94)
        self.brazos3[n] = [hombro, codo, muneca]
    self.cuello3 = base_torso(self, (0, 134, 0))
    self.cabeza3 = base_torso(self, (0, 248, 10))


rig.Esqueleto.__init__ = _init


def _P(q, psi):
    """Punto 3D de la cabeza (x derecha, y abajo, z hacia la cámara) a pantalla."""
    x, y, z = q
    return (x * math.cos(psi) + z * math.sin(psi), y)


def _q(a, ca, t, cb, b):
    return (f"M {f(a[0])} {f(a[1])} Q {f(ca[0])} {f(ca[1])} {f(t[0])} {f(t[1])} "
            f"Q {f(cb[0])} {f(cb[1])} {f(b[0])} {f(b[1])} Z")


# púas: (base alta, control, punta, control, base baja); las laterales se espejan
_PUAS = {
    "pua_sonic": {
        "centro": [((0, -100, -10), (0, -128, -150), (0, -40, -228), (0, -48, -140), (0, -20, -80)),
                   ((0, -40, -80), (0, -20, -170), (0, 62, -212), (0, 36, -130), (0, 44, -70))],
        "lados": [((40, -94, -10), (128, -112, -80), (188, -30, -128), (118, -40, -70), (80, -14, -30)),
                  ((76, -40, -20), (148, -32, -70), (182, 62, -100), (122, 34, -60), (68, 40, -30))],
    },
    "pua_super": {
        "centro": [((0, -100, -10), (0, -172, -120), (0, -178, -215), (0, -105, -140), (0, -30, -90)),
                   ((0, -60, -80), (0, -90, -175), (0, -62, -240), (0, -32, -150), (0, 30, -70))],
        "lados": [((30, -96, -10), (82, -172, -60), (168, -178, -100), (112, -88, -60), (82, -40, -30)),
                  ((76, -50, -20), (152, -96, -70), (208, -66, -100), (130, -14, -60), (70, 36, -30))],
    },
    "pua_shadow": {
        "centro": [((0, -102, -10), (0, -150, -140), (0, -158, -230), (0, -90, -150), (0, -40, -90)),
                   ((0, -50, -80), (0, -40, -180), (0, -46, -238), (0, 6, -150), (0, 40, -70))],
        "lados": [((34, -96, -10), (100, -124, -70), (164, -152, -104), (118, -74, -60), (84, -46, -30)),
                  ((78, -54, -20), (146, -44, -70), (206, -56, -108), (136, 4, -60), (76, 20, -30)),
                  ((76, 2, -20), (126, 30, -60), (170, 62, -90), (108, 62, -50), (52, 66, -30))],
    },
    "pua_amy": {
        "centro": [((0, -100, -10), (0, -110, -130), (0, -10, -168), (0, -20, -110), (0, -10, -80)),
                   ((0, -20, -80), (0, 20, -150), (0, 100, -140), (0, 66, -100), (0, 50, -70))],
        "lados": [((56, -84, -10), (146, -66, -40), (138, 56, -52), (116, 14, -40), (74, 6, -20)),
                  ((70, -10, -20), (130, 40, -40), (112, 118, -40), (88, 74, -30), (50, 58, -20))],
    },
}


def _puas(p, psi, o=7.5):
    """Todas las púas, con su mechón rojo en Shadow. Misma estructura en toda pose."""
    estilo, color = p.pelo
    datos = _PUAS[estilo]
    lista = list(datos["centro"])
    for q in datos["lados"]:
        for s in (-1, 1):
            lista.append(tuple((c[0] * s, c[1], c[2]) for c in q))
    out = []
    for a, ca, t, cb, b in lista:
        A, CA, Tt, CB, B = (_P(v, psi) for v in (a, ca, t, cb, b))
        out.append(_cam(_q(A, CA, Tt, CB, B), oscuro(color, 0.06), o))
        if "shadow" in p.accesorios:
            m = lerp(A, B, 0.5)
            rojo = "#e8343c" if "super" not in p.accesorios else "#ff8a1e"
            out.append(_cam(_q(lerp(m, CA, 0.25), lerp(CA, CB, 0.22), lerp(Tt, m, 0.05),
                               lerp(CA, CB, 0.66), lerp(m, CB, 0.25)), rojo, o, 0))
        else:
            m = lerp(A, B, 0.5)
            u, v, w = lerp(m, Tt, 0.3), lerp(lerp(m, CA, 0.55), Tt, 0.35), lerp(m, Tt, 0.75)
            out.append(_lin(f"M {f(u[0])} {f(u[1])} Q {f(v[0])} {f(v[1])} {f(w[0])} {f(w[1])}", claro(color, 0.25), o * 0.8, 0.7))
    return G(*out)


def _ojo_e(lado, psi, e, p, mirada, uid, o, parpadeo):
    cx, k, vis = cara._proy(lado * 0.3, psi, 88)
    cy = -16
    rx, ry = 27 * k, 38 * (1 + max(0, 0.9 - e.pupila) * 0.2)
    xi, xo = cx - lado * rx, cx + lado * rx
    cierre = max(0, min(1, e.parpado))
    yi = cy - ry * 1.3 + (cierre + e.parpado_ang * 0.75) * 2 * ry
    yo = cy - ry * 1.3 + (cierre - e.parpado_ang * 0.5) * 2 * ry
    yb = cy + ry * 1.3 - e.parpado_inf * ry * 1.2
    m = (xi + xo) / 2
    arriba = (f"M {f(xi)} {f(cy)} C {f(xi)} {f(yi)} {f(m - lado * rx * 0.4)} {f(yi)} {f(m)} {f((yi + yo) / 2)} "
              f"C {f(m + lado * rx * 0.5)} {f(yo)} {f(xo)} {f(yo)} {f(xo)} {f(cy)}")
    d = arriba + f" C {f(xo)} {f(yb)} {f(xi)} {f(yb)} {f(xi)} {f(cy)} Z"
    cid = f"{uid}e{lado + 1}"
    ix = cx - lado * 4 * k + mirada[0] * 11 * k
    iy = cy + 4 + mirada[1] * 11 + (cierre - 0.15) * 14
    ancho = 0.5 + 0.5 * k
    ojo = G(
        N("clipPath", [N("path", d=d)], id=cid),
        N("path", d=d, fill="#fdfcf7", stroke=TINTA, stroke_width=o * 0.8),
        G(N("ellipse", cx=ix, cy=iy, rx=13.5 * ancho * e.pupila ** 0.4, ry=22 * e.pupila ** 0.4, fill=p.ojos,
            stroke=TINTA, stroke_width=o * 0.5),
          N("ellipse", cx=ix, cy=iy + 2, rx=6.5 * ancho * e.pupila, ry=12 * e.pupila, fill=TINTA),
          N("circle", cx=ix - 4, cy=iy - 9, r=4.6, fill="#ffffff"),
          N("path", d=arriba, fill="none", stroke=TINTA, stroke_width=16, opacity=0.16),
          clip_path=f"url(#{cid})"),
        N("path", d=arriba, fill="none", stroke=TINTA, stroke_width=o * 1.5, stroke_linecap="round"),
        opacity=vis)
    pestanas = G()
    if "amy" in p.accesorios:
        px, py = cx + lado * rx * 0.9, yo * 0.55 + cy * 0.45
        pestanas = _lin(f"M {f(px)} {f(py)} l {f(lado * 15 * k)} -10 M {f(px - lado * 6)} {f(py - 9)} l {f(lado * 9 * k)} -15",
                        TINTA, o, vis)
    if not parpadeo:
        return G(ojo, pestanas)
    tiempos, dur = parpadeo
    ts, vs = [0.0], ["1 1"]
    for t in tiempos:
        ts += [t, t + 0.07, t + 0.19]
        vs += ["1 1", "1 0.06", "1 1"]
    interior = G(ojo, transform=f"translate({f(-cx)} {-cy})")
    escala = G(interior, extra=transforma("scale", ts, vs, dur))
    return G(G(escala, transform=f"translate({f(cx)} {cy})"), pestanas)


def _ceja_e(lado, psi, e, p, o):
    cx, k, vis = cara._proy(lado * 0.3, psi, 90)
    xi, xo = cx - lado * 28 * k, cx + lado * 31 * k
    yi, yo = -58 + e.ceja_int * 1.15, -63 + e.ceja_ext * 0.8
    ym = (yi + yo) / 2 - e.ceja_arco
    d = (f"M {f(xi)} {f(yi - 7)} Q {f((xi + xo) / 2)} {f(ym - 13)} {f(xo)} {f(yo)} "
         f"Q {f((xi + xo) / 2)} {f(ym + 2)} {f(xi)} {f(yi + 9)} Z")
    return N("path", d=d, fill=oscuro(p.color, 0.35), stroke=TINTA, stroke_width=o * 0.7,
             stroke_linejoin="round", opacity=vis)


def cabeza_erizo(p, psi, e, mirada, uid, o, luz, parpadeo, baja):
    e = cara.expresion(e)
    color = p.color
    s, c = math.sin(psi), math.cos(psi)
    dy = baja * 0.9
    frente = 1 if c > -0.15 else 0
    craneo = suave([(0, -106), (66, -88), (99, -36), (101, 24), (78, 74), (30, 96), (-30, 96),
                    (-78, 74), (-101, 24), (-99, -36), (-66, -88)])
    cid = f"{uid}ce"
    orejas = []
    for lado in (-1, 1):
        a, b, t = (_P(v, psi) for v in ((lado * 30, -96, 0), (lado * 92, -52, 0), (lado * 92, -150, -16)))
        ia, ib, it = lerp(a, t, 0.25), lerp(b, t, 0.3), lerp(lerp(a, b, 0.5), t, 0.74)
        orejas.append(G(_cam(f"M {f(a[0])} {f(a[1])} Q {f((a[0] + t[0]) / 2)} {f(t[1] - 4)} {f(t[0])} {f(t[1])} "
                             f"Q {f((b[0] + t[0]) / 2 + lado * 10)} {f((b[1] + t[1]) / 2)} {f(b[0])} {f(b[1])} Z", color, o),
                        _cam(f"M {f(ia[0])} {f(ia[1])} L {f(it[0])} {f(it[1])} L {f(ib[0])} {f(ib[1])} Z", CARNE, o, 0)))
    mx = 58 * s
    ancho = 74 - 14 * abs(s)
    hocico = suave([(mx - ancho, 34), (mx - ancho * 0.5, 14), (mx, 22), (mx + ancho * 0.5, 14),
                    (mx + ancho, 34), (mx + ancho * 0.72, 76), (mx, 96), (mx - ancho * 0.72, 76)])
    hx = 104 * s
    morro = (f"M {f(60 * s)} 14 Q {f(116 * s)} 20 {f(108 * s)} 40 Q {f(98 * s)} 58 {f(70 * s)} 62 Z")
    detras = 1 if c < -0.3 else 0
    flequillo = []
    if "amy" in p.accesorios:
        cx = 62 * s
        d = (f"M -92 -56 Q {f(-60 + cx)} -130 {f(cx)} -116 Q {f(62 + cx)} -128 92 -56 Q {f(52 + cx)} -86 {f(34 + cx)} -66 "
             f"Q {f(26 + cx)} -92 {f(cx)} -74 Q {f(-28 + cx)} -100 {f(-38 + cx)} -62 Q {f(-58 + cx)} -86 -92 -56 Z")
        banda = f"M -94 -70 Q {f(cx)} -132 94 -70"
        flequillo = [_cam(d, color, o), _lin(banda, TINTA, o * 3.4), _lin(banda, ROJO, o * 2.0)]
    return T("scale", f(K_CABEZA),
             G(*orejas,
               N("path", d=craneo, fill=color, stroke=TINTA, stroke_width=o * 1.2 / K_CABEZA),
               N("clipPath", [N("path", d=craneo)], id=cid),
               G(N("path", d=f"M {f(-luz * 60)} -130 C {f(-luz * 20)} -40 {f(-luz * 40)} 60 {f(-luz * -20)} 130 "
                             f"L {f(-luz * 180)} 130 L {f(-luz * 180)} -130 Z", fill=oscuro(color, 0.28), opacity=0.75),
                 _lin("M -60 -76 Q -28 -100 14 -98", claro(color, 0.3), o * 1.1, 0.8),
                 clip_path=f"url(#{cid})"),
               T("translate", f"0 {f(dy)}",
                 N("path", d=morro, fill=CARNE, stroke=TINTA, stroke_width=o * 0.8, opacity=frente),
                 N("path", d=hocico, fill=CARNE, stroke=TINTA, stroke_width=o * 0.8, opacity=frente),
                 T("translate", "0 18", T("scale", "0.78", cara._boca(psi, e, CARNE, uid + "e", o))),
                 _ojo_e(-1, psi, e, p, mirada, uid, o, parpadeo),
                 _ojo_e(1, psi, e, p, mirada, uid, o, parpadeo),
                 _ceja_e(-1, psi, e, p, o), _ceja_e(1, psi, e, p, o),
                 N("ellipse", cx=hx, cy=26, rx=16, ry=11, fill=TINTA, opacity=frente),
                 N("ellipse", cx=hx - 5, cy=22, rx=4.5, ry=2.8, fill="#ffffff", opacity=frente)),
               *flequillo,
               # de espaldas las púas tapan la cara
               G(N("path", d=craneo, fill=color, opacity=detras))))


def _superficie(esq, pts, color, o, borde=0.7):
    q, vis = rig._linea(esq, pts)
    return N("path", d=suave(q), fill=color, stroke=TINTA, stroke_width=o * borde, opacity=vis)


def _falda(esq, color, hasta, ancho, o, ribete, y_extra=0):
    """Faldón desde la cintura hasta las rodillas."""
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    fa, fb = esq.xy(esq.piernas3["a"][hasta]), esq.xy(esq.piernas3["b"][hasta])
    izq, der = sorted([(a, fa), (b, fb)], key=lambda t: t[0][0])
    y0 = min(a[1], b[1]) - 14
    y1 = max(fa[1], fb[1]) + y_extra
    x0, x1 = izq[0][0] - 24, der[0][0] + 24
    bx0, bx1 = min(izq[1][0], x0 + 10) - ancho, max(der[1][0], x1 - 10) + ancho
    mx = (x0 + x1) / 2
    d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} Q {f((x1 + bx1) / 2 + 8)} {f((y0 + y1) / 2)} {f(bx1)} {f(y1)} "
         f"Q {f(mx)} {f(y1 + 26)} {f(bx0)} {f(y1)} Q {f((x0 + bx0) / 2 - 8)} {f((y0 + y1) / 2)} {f(x0)} {f(y0)} Z")
    orla = f"M {f(bx0 + 4)} {f(y1 - 8)} Q {f(mx)} {f(y1 + 16)} {f(bx1 - 4)} {f(y1 - 8)}"
    pl = f"M {f(x0 + 22)} {f(y0 + 20)} L {f((bx0 + mx) / 2)} {f(y1 - 2)} M {f(x1 - 22)} {f(y0 + 20)} L {f((bx1 + mx) / 2)} {f(y1 - 2)}"
    return G(_cam(d, color, o, 1.2), _lin(pl, oscuro(color, 0.22), o * 1.2), _lin(orla, ribete, o * 2.0))


def _torso(esq, uid, o, luz):
    p = esq.p
    if p.superior == "erizo":
        d = rig._silueta_torso(esq)
        cid = f"{uid}te"
        tela = ROJO if "amy" in p.accesorios else p.color
        hijos = [N("path", d=d, fill=tela, stroke=TINTA, stroke_width=2 * o, stroke_linejoin="round"),
                 N("path", d=d, fill=tela)]
        c = esq.xy(esq._torso((0, 100, 0)))
        hijos += [N("clipPath", [N("path", d=d)], id=cid),
                  G(N("ellipse", cx=c[0] - luz * 66, cy=c[1] + 20, rx=46, ry=130, fill=oscuro(tela, 0.35), opacity=0.7),
                    clip_path=f"url(#{cid})")]
        if "amy" in p.accesorios:
            hijos += [_falda(esq, ROJO, 1, 26, o, BLANCO, -18),
                      _superficie(esq, [(200, -0.85), (176, -0.2), (160, 0), (176, 0.2), (200, 0.85), (206, 0)], BLANCO, o),
                      rig._trazo(esq, [(18, -1.55), (10, 0), (18, 1.55)], BLANCO, 16)]
        elif "shadow" in p.accesorios:
            pecho = [(206, -1.1), (196, 0), (206, 1.1), (130, 0.95), (138, 0.55), (62, 0.55), (88, 0.22),
                     (8, 0), (88, -0.22), (62, -0.55), (138, -0.55), (130, -0.95)]
            q, vis = rig._linea(esq, pecho)
            hijos.append(N("path", d="M " + " L ".join(f"{f(x)} {f(y)}" for x, y in q) + " Z", fill=BLANCO,
                           stroke=TINTA, stroke_width=o * 0.8, stroke_linejoin="round", opacity=vis))
        else:
            hijos.append(_superficie(esq, [(160, 0), (135, 0.62), (80, 0.8), (26, 0.5), (8, 0), (26, -0.5),
                                           (80, -0.8), (135, -0.62)], CARNE, o))
        return G(*hijos)
    if p.superior == "vestido_maria":
        base = _torso_base(esq, uid, o, luz)
        cuello = rig._forma(esq, [(200, -0.7), (178, -0.25), (170, 0), (178, 0.25), (200, 0.7), (196, 0)], BLANCO, o)
        q, v = rig._punto_torso(esq, 150, 0, 1.1)
        return G(_falda(esq, p.color, 1, 30, o, BLANCO, 6), base, cuello,
                 rig._trazo(esq, [(14, -1.55), (8, 0), (14, 1.55)], "#24478c", 20),
                 N("circle", cx=q[0], cy=q[1], r=9, fill=ORO, stroke=TINTA, stroke_width=o * 0.7, opacity=v))
    if p.superior == "eggman":
        c = esq.xy(esq._torso((0, 70, 0)))
        g = math.sin(math.radians(esq.vista.giro))
        cx = c[0] + 50 * g
        cid = f"{uid}eg"
        panza = (f"M {f(c[0])} {f(c[1] - 158)} C {f(c[0] + 100)} {f(c[1] - 160)} {f(c[0] + 170 + 14 * g)} {f(c[1] - 60)} "
                 f"{f(c[0] + 164 + 20 * g)} {f(c[1] + 24)} C {f(c[0] + 158)} {f(c[1] + 108)} {f(c[0] + 90)} {f(c[1] + 128)} {f(c[0])} {f(c[1] + 128)} "
                 f"C {f(c[0] - 90)} {f(c[1] + 128)} {f(c[0] - 158)} {f(c[1] + 108)} {f(c[0] - 164 + 20 * g)} {f(c[1] + 24)} "
                 f"C {f(c[0] - 170 + 14 * g)} {f(c[1] - 60)} {f(c[0] - 100)} {f(c[1] - 160)} {f(c[0])} {f(c[1] - 158)} Z")
        solapa = (f"M {f(cx - 70)} {f(c[1] - 150)} L {f(cx)} {f(c[1] - 36)} L {f(cx + 70)} {f(c[1] - 150)} "
                  f"Q {f(cx)} {f(c[1] - 120)} {f(cx - 70)} {f(c[1] - 150)} Z")
        botones = "".join(f"M {f(cx - 46 * s)} {f(c[1] + y)} l 0.1 0 " for y in (-14, 38) for s in (-1, 1))
        return G(N("path", d=panza, fill=p.color, stroke=TINTA, stroke_width=o * 2, stroke_linejoin="round"),
                 N("clipPath", [N("path", d=panza)], id=cid),
                 G(N("ellipse", cx=c[0] - luz * 150, cy=c[1], rx=90, ry=200, fill=oscuro(p.color, 0.3), opacity=0.8),
                   N("rect", x=c[0] - 200, y=c[1] + 90, width=400, height=60, fill=p.pantalon),
                   _lin(f"M {f(c[0] - 200)} {f(c[1] + 92)} L {f(c[0] + 200)} {f(c[1] + 92)}", ORO, 18),
                   clip_path=f"url(#{cid})"),
                 _cam(solapa, ORO, o),
                 _lin(botones, TINTA, 40), _lin(botones, ORO, 28),
                 _lin(f"M {f(cx)} {f(c[1] - 34)} L {f(cx)} {f(c[1] + 86)}", TINTA, o))
    return _torso_base(esq, uid, o, luz)


def _brazo(esq, n, o, luz):
    p = esq.p
    if not _erizo(p):
        base = _brazo_base(esq, n, o, luz)
        if p.superior == "vestido_maria":
            h, c, _ = (esq.proy(q) for q in esq.brazos3[n])
            H_, C = (h[0], h[1]), (c[0], c[1])
            return G(base, N("path", d=capsula(lerp(H_, C, 0.05), 27, lerp(H_, C, 0.4), 22), fill=p.color,
                             stroke=TINTA, stroke_width=o * 0.8))
        return base
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    r_h, r_c, r_m = 17 * h[2], 13.5 * c[2], 12 * m[2]
    piel = p.color if "shadow" in p.accesorios else CARNE
    formas = [(H_, r_h, C, r_c), (C, r_c, M, r_m)]
    hijos = [union(formas, piel, o * 0.9, sombra=(oscuro(piel, 0.3), -luz * 0.5, 0.2))]
    ux, uy = M[0] - C[0], M[1] - C[1]
    largo = math.hypot(ux, uy)
    ang = math.atan2(uy, ux) if largo > 10 else math.pi / 2
    ux, uy = math.cos(ang), math.sin(ang)
    nx, ny = -uy, ux
    if "shadow" in p.accesorios:
        rojo = "#e8343c" if "super" not in p.accesorios else "#ff8a1e"
        hijos.append(_lin(f"M {f(lerp(H_, C, 0.3)[0])} {f(lerp(H_, C, 0.3)[1])} L {f(C[0])} {f(C[1])} L {f(lerp(C, M, 0.7)[0])} {f(lerp(C, M, 0.7)[1])}",
                          rojo, 10))

    def anillo(d, r_, color):
        a = (M[0] - ux * d + nx * r_, M[1] - uy * d + ny * r_)
        b = (M[0] - ux * d - nx * r_, M[1] - uy * d - ny * r_)
        return G(_lin(f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", TINTA, 17 + o),
                 _lin(f"M {f(a[0])} {f(a[1])} L {f(b[0])} {f(b[1])}", color, 15))

    hijos.append(union([((M[0] - ux * 22, M[1] - uy * 22), 23, (M[0] - ux * 4, M[1] - uy * 4), 16)], BLANCO, o * 0.9))
    if "shadow" in p.accesorios:
        hijos += [anillo(36, 17, ORO), anillo(17, 19, "#e8343c")]
    forma = getattr(esq.pose, "mano_" + n)
    lado = -1 if n == "a" else 1
    espejo = (1 if math.cos(ang) >= 0 else -1) if abs(math.cos(ang)) > 0.35 else -lado
    hijos.append(manos.mano(forma, M, ang, espejo, 1.25 * m[2], BLANCO, o, "#b8bacb"))
    return G(*hijos)


def _pierna(esq, n, o, luz):
    p = esq.p
    if not _erizo(p):
        return _pierna_base(esq, n, o, luz)
    c, rd, t = (esq.proy(q) for q in esq.piernas3[n])
    C, R, Tb = (c[0], c[1]), (rd[0], rd[1]), (t[0], t[1])
    formas = [(C, 19 * c[2], R, 15 * rd[2]), (R, 15 * rd[2], Tb, 14 * t[2])]
    hijos = [union(formas, p.pantalon, o, sombra=(oscuro(p.pantalon, 0.34), -luz * 0.5, 0))]
    super_ = "super" in p.accesorios
    if "shadow" in p.accesorios:
        rojo = "#e8343c" if not super_ else "#ff8a1e"
        hijos.append(_lin(f"M {f(lerp(C, R, 0.45)[0])} {f(lerp(C, R, 0.45)[1])} L {f(R[0])} {f(R[1])} L {f(Tb[0])} {f(Tb[1])}",
                          rojo, 11))
    lado = -1 if n == "a" else 1
    q = esq.piernas3[n][2]
    abre = math.radians(24)
    punta = esq.xy((q[0] + lado * math.sin(abre) * 82, q[1] - 6, q[2] + math.cos(abre) * 82))
    base = (Tb[0], Tb[1] + 10)
    talon = (base[0] - (punta[0] - base[0]) * 0.22, base[1])
    shadow = "shadow" in p.accesorios
    cuerpo = p.zapatos
    zap = [union([(talon, 27, punta, 27), (Tb, 22, base, 26)], cuerpo, o, sombra=(oscuro(cuerpo, 0.3), 0, 0.55))]
    suela = f"M {f(talon[0] - 20)} {f(talon[1] + 22)} L {f(punta[0] + 6 * lado)} {f(punta[1] + 24)}"
    if shadow:
        patina = 1 if esq.pose.objeto == "patina" else 0
        fx, fy = talon
        llama = (f"M {f(fx - 24)} {f(fy + 22)} Q {f(fx - 20)} {f(fy + 80)} {f(fx)} {f(fy + 112)} "
                 f"Q {f(fx + 20)} {f(fy + 80)} {f(fx + 24)} {f(fy + 22)} Z")
        zap = [G(N("path", d=llama, fill="#ff9a2a", opacity=patina),
                 N("path", d=llama, fill="#fff0a0", transform=f"translate({f(fx * 0.45)} {f((fy + 22) * 0.45)}) scale(0.55)", opacity=patina))] + zap
        zap += [_lin(f"M {f(lerp(talon, punta, 0.1)[0])} {f(lerp(talon, punta, 0.1)[1] - 6)} L {f(lerp(talon, punta, 0.8)[0])} {f(lerp(talon, punta, 0.8)[1] - 4)}", ROJO if not super_ else "#ff9a2a", 14),
                _lin(suela, TINTA, 20), _lin(suela, ORO, 11),
                union([(lerp(Tb, base, 0.1), 23, lerp(Tb, base, 0.3), 25)], BLANCO, o * 0.9),
                _lin(f"M {f(Tb[0] - 24)} {f(Tb[1] - 2)} L {f(Tb[0] + 24)} {f(Tb[1] - 2)}", ROJO, 10)]
    else:
        m = lerp(talon, punta, 0.45)
        zap += [_lin(f"M {f(m[0] - 4)} {f(m[1] - 24)} L {f(m[0] + 4)} {f(m[1] + 14)}", BLANCO, 15),
                N("circle", cx=m[0] + 16 * lado, cy=m[1] - 4, r=6, fill=ORO, stroke=TINTA, stroke_width=o * 0.6),
                _lin(suela, TINTA, 19), _lin(suela, BLANCO, 10),
                union([(Tb, 24, (Tb[0], Tb[1] + 3), 24)], BLANCO, o * 0.9)]
    return G(*hijos, *zap)


# ================================================================ rasgos humanos

def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    if _erizo(p):
        return cabeza_erizo(p, psi, expr, mirada, uid, o, luz, parpadeo, baja)
    k = 1.14 if "nina" in p.accesorios else 1.0
    return T("scale", f(k), _cabeza_base(p, psi, expr, mirada, uid, o / k, luz, parpadeo, baja, psi_ref))


def pelo_detras(p, psi):
    if _erizo(p):
        return T("scale", f(K_CABEZA), _puas(p, psi))
    estilo, color = p.pelo
    s = math.sin(psi)
    if estilo == "maria":
        d = (f"M -96 -60 C {f(-132 - 20 * s)} 10 {f(-112 - 34 * s)} 120 {f(-132 - 38 * s)} 212 "
             f"Q {f(-80 - 38 * s)} 232 {f(-30 - 38 * s)} 214 Q {f(-38 * s)} 232 {f(40 - 38 * s)} 214 "
             f"Q {f(90 - 38 * s)} 232 {f(132 - 34 * s)} 208 C {f(112 - 34 * s)} 120 {f(132 - 20 * s)} 10 96 -60 Z")
        return T("scale", "1.14", _cam(d, oscuro(color, 0.1), 7))
    if estilo == "gerald":
        mech = [(-104, -46), (-150 - 10 * s, -38), (-122, -10), (-148 - 10 * s, 18), (-110, 26), (-60, 40),
                (60, 40), (110, 26), (148 - 10 * s, 18), (122, -10), (150 - 10 * s, -38), (104, -46), (0, -70)]
        return _cam("M " + " L ".join(f"{f(x)} {f(y)}" for x, y in mech) + " Z", color, 7)
    return _pelo_detras_base(p, psi)


def pelo_delante(p, psi, o):
    estilo, color = p.pelo
    s = math.sin(psi)
    cx = 70 * s
    if estilo == "maria":
        d = (f"M -106 36 C -130 -80 -70 -128 0 -128 C 70 -128 130 -80 106 36 C 96 -4 92 -32 {f(76 + cx)} -48 "
             f"Q {f(52 + cx)} -34 {f(34 + cx)} -56 Q {f(10 + cx)} -36 {f(-12 + cx)} -60 Q {f(-34 + cx)} -38 {f(-62 + cx)} -52 "
             f"C -90 -30 -96 -4 -106 36 Z")
        banda = f"M -100 -52 Q {f(cx * 0.5)} -140 100 -52"
        return G(_cam(d, color, o), _lin(f"M {f(-60 + cx)} -104 Q {f(-30 + cx)} -118 {f(cx)} -114", claro(color, 0.45), o, 0.9),
                 _lin(banda, TINTA, o * 3.6), _lin(banda, "#2f6fe0", o * 2.2))
    if estilo == "gerald":
        return G(_lin("M -30 -106 Q -10 -126 14 -108 M -4 -108 Q 12 -122 34 -106", color, o * 1.6),
                 _lin(f"M {f(-40 + cx)} -68 Q {f(cx)} -76 {f(40 + cx)} -68", oscuro(p.piel, 0.3), o * 0.7))
    return _pelo_delante_base(p, psi, o)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    extra = [_accesorios_base(p, psi, o)]
    if "bigote_blanco" in ac:
        d = (f"M {f(cx)} 34 C {f(cx + 34)} 20 {f(cx + 74)} 36 {f(cx + 112)} 30 C {f(cx + 108)} 72 {f(cx + 62)} 90 {f(cx + 34)} 76 "
             f"Q {f(cx + 16)} 90 {f(cx)} 62 Q {f(cx - 16)} 90 {f(cx - 34)} 76 C {f(cx - 62)} 90 {f(cx - 108)} 72 {f(cx - 112)} 30 "
             f"C {f(cx - 74)} 36 {f(cx - 34)} 20 {f(cx)} 34 Z")
        extra += [_cam(d, "#f2f3f8", o, 1, frente),
                  _lin(f"M {f(cx - 70)} 52 Q {f(cx - 40)} 58 {f(cx - 16)} 46 M {f(cx + 16)} 46 Q {f(cx + 40)} 58 {f(cx + 70)} 52", "#b9bccc", o * 0.8, frente),
                  _lin(f"M {f(cx - 48)} -56 Q {f(cx - 30)} -66 {f(cx - 12)} -52 M {f(cx + 12)} -52 Q {f(cx + 30)} -66 {f(cx + 48)} -56", "#f2f3f8", o * 1.8, frente)]
    if "bigote_naranja" in ac:
        d = (f"M {f(cx)} 36 C {f(cx + 50)} 20 {f(cx + 120)} 40 {f(cx + 196)} -6 C {f(cx + 168)} 52 {f(cx + 122)} 82 {f(cx + 60)} 74 "
             f"Q {f(cx + 20)} 70 {f(cx)} 54 Q {f(cx - 20)} 70 {f(cx - 60)} 74 C {f(cx - 122)} 82 {f(cx - 168)} 52 {f(cx - 196)} -6 "
             f"C {f(cx - 120)} 40 {f(cx - 50)} 20 {f(cx)} 36 Z")
        extra += [_cam(d, "#f08a24", o, 1.1, frente),
                  _lin(f"M {f(cx - 140)} 34 Q {f(cx - 80)} 58 {f(cx - 30)} 48 M {f(cx + 30)} 48 Q {f(cx + 80)} 58 {f(cx + 140)} 34", "#ffb45a", o, frente),
                  N("ellipse", cx=cx, cy=24, rx=30, ry=24, fill="#ee9a86", stroke=TINTA, stroke_width=o, opacity=frente),
                  N("ellipse", cx=cx - 9, cy=16, rx=8, ry=6, fill="#ffd0c0", opacity=frente)]
    if "gafas_eggman" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85)
            extra += [N("ellipse", cx=x, cy=-10, rx=31 * k, ry=21, fill="#2f6ab0", fill_opacity=0.34, stroke=TINTA, stroke_width=o * 1.3, opacity=vis),
                      _lin(f"M {f(x - 17 * k)} -18 L {f(x - 2 * k)} -26", "#dff0ff", o, vis)]
        extra.append(_lin(f"M {f(cx - 9)} -16 Q {f(cx)} -24 {f(cx + 9)} -16", TINTA, o * 1.2, frente))
        extra.append(_lin("M -50 -88 Q -20 -108 14 -106", "#ffe6d4", o * 1.6, 0.9))
    if "casco" in ac:
        d = f"M -118 -34 C -122 -162 122 -162 118 -34 Q {f(cx * 0.5)} -66 -118 -34 Z"
        extra += [_cam(d, "#3d4a3a", o * 1.3), _lin(f"M -100 -68 Q {f(cx * 0.5)} -100 100 -68", "#5c6b52", o * 1.6)]
    return G(*extra)


cara.cabeza = cabeza
cara._accesorios = _accesorios
cara.pelo_delante = pelo_delante
cara.pelo_detras = pelo_detras
rig._torso = _torso
rig._brazo = _brazo
rig._pierna = _pierna

_figura_base = rig.figura


def _figura(esq, *a, **k):
    arbol = _figura_base(esq, *a, **k)
    if _erizo(esq.p):
        # la cadera de la librería es ancha para un erizo: se afina
        o = a[3]
        pelvis = [(esq.xy(esq.piernas3["a"][0]), 21, esq.xy(esq.piernas3["b"][0]), 21)]
        arbol.hijos[3] = union(pelvis, esq.p.pantalon, o)
    return arbol


rig.figura = _figura


# ================================================================ utilidades

class Actor(rig.Actor):
    """Menos intermedios por gesto: los erizos tienen muchas piezas y el SVG pesa."""

    def fotogramas_clave(self, pasos=2):
        return super().fotogramas_clave(pasos)


def anim(tipo, tiempos, valores, dur, hijos, curvas=LLEGA):
    return f"<g>{transforma(tipo, tiempos, valores, dur, curvas)}{hijos}</g>"


def en(x, y, hijos, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{hijos}</g>'


def zoom(hijos, cx, cy, tiempos, valores, dur, curvas=LLEGA):
    return (f'<g transform="translate({f(cx)} {f(cy)})">'
            + anim("scale", tiempos, [str(v) for v in valores], dur,
                   f'<g transform="translate({f(-cx)} {f(-cy)})">{hijos}</g>', curvas) + "</g>")


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4):
    return (f'<g opacity="1"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def destello(t, color="#fff6d0", op=0.8, dur=0.45):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def silueta_negra(svg, uid, color="#120a1c"):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    m = " ".join(f"0 0 0 0 {v:.3f}" for v in rgb) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-900" y="-1800" width="3000" height="3800" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g filter="url(#{uid}sil)">{svg}</g>')


def suelto(uid, i, actor, enc, dur):
    return Plano(uid, dur)._actor(i, actor, enc)


def cabeza_en(actor, X, Y, s):
    """Encuadre que deja el centro de la cabeza del actor en (X, Y)."""
    e = actor.esqueleto()
    c = e.xy(e.cabeza3)
    return Encuadre(X - c[0] * s, Y - c[1] * s, s)


def sombra(x, y, rx, op=0.35):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(rx * 0.14)}" fill="#0e0a1a" opacity="{op}"/>'


def rayos(cx, cy, color, op, n, dur, giro=20):
    d = ""
    for i in range(n):
        a = 2 * math.pi * i / n
        b = a + math.pi / n * 0.8
        d += (f"M {f(cx)} {f(cy)} L {f(cx + 1500 * math.cos(a))} {f(cy + 1500 * math.sin(a))} "
              f"L {f(cx + 1500 * math.cos(b))} {f(cy + 1500 * math.sin(b))} Z ")
    return (f'<g opacity="{op}"><path d="{d}" fill="{color}"/>'
            f'<animateTransform attributeName="transform" type="rotate" dur="{f(dur)}s" fill="freeze" '
            f'values="0 {f(cx)} {f(cy)};{giro} {f(cx)} {f(cy)}"/></g>')


def chispas(semilla, cx, cy, rx, ry, n=16, color="#fff6c0", s=1.0):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = cx + rnd.uniform(-rx, rx), cy + rnd.uniform(-ry, ry)
        k = rnd.uniform(10, 24) * s
        d = f"M 0 {f(-k)} Q 2 -2 {f(k)} 0 Q 2 2 0 {f(k)} Q -2 2 {f(-k)} 0 Q -2 -2 0 {f(-k)} Z"
        per = rnd.uniform(0.8, 1.6)
        out += en(x, y, f'<g>{ciclo("scale", [0.2, 1, 0.2], per, rnd.uniform(0, per))}<path d="{d}" fill="{color}"/></g>')
    return out


def lineas_velocidad(semilla, n=26, color="#ffffff", y0=200, y1=1400, sentido=-1, op=0.6):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        y, l, per = rnd.uniform(y0, y1), rnd.uniform(120, 340), rnd.uniform(0.35, 0.7)
        a, b = (W + 100, -l - 100) if sentido < 0 else (-l - 100, W + 100)
        out += (f'<g><rect x="0" y="{f(y)}" width="{f(l)}" height="{f(rnd.uniform(3, 8))}" rx="3" fill="{color}" opacity="{f(op * rnd.uniform(0.5, 1))}"/>'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(per)}s" begin="{f(-rnd.uniform(0, per))}s" '
                f'repeatCount="indefinite" values="{f(a)} 0;{f(b)} 0"/></g>')
    return out


# ================================================================ escenarios y objetos

def estrellas(semilla, n=90, y1=H):
    rnd = random.Random(semilla)
    out = ""
    for i in range(n):
        x, y, rad = rnd.uniform(-60, W + 60), rnd.uniform(-60, y1), rnd.uniform(1.4, 4)
        anima = ""
        if i % 9 == 0:
            anima = (f'<animate attributeName="opacity" dur="{f(rnd.uniform(1.4, 2.8))}s" repeatCount="indefinite" '
                     'values="1;0.2;1"/>')
        out += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="#dfe6ff">{anima}</circle>'
    return out


def espacio(uid, semilla=5, c1="#070a22", c2="#1c1650", niebla_c="#6a3ab0"):
    return (grad(f"{uid}sp", [(0, c1), (1, c2)]) + r(X0, -200, ANCHO, H + 400, f"url(#{uid}sp)")
            + atm.brillo(uid + "nb", 180, 420, 520, 360, niebla_c, 0.35)
            + atm.brillo(uid + "nc", 900, 1150, 480, 420, "#2a7ab8", 0.3) + estrellas(semilla))


def tierra(uid, x, y, rad, halo="#62c8ff"):
    cid = f"{uid}tc"
    rnd = random.Random(7)
    tierras = ""
    for dx, dy, k in ((-0.5, -0.62, 0.36), (0.12, -0.78, 0.22), (0.45, -0.34, 0.34), (-0.18, -0.22, 0.2),
                      (-0.66, 0.1, 0.28), (0.2, 0.3, 0.3), (0.68, 0.4, 0.2), (-0.2, 0.62, 0.24)):
        pts = []
        for i in range(10):
            a = i * math.pi / 5
            q = k * rad * rnd.uniform(0.55, 1.25)
            pts.append((x + dx * rad + q * math.cos(a), y + dy * rad + q * 0.72 * math.sin(a)))
        tierras += p_(suave(pts), "#4fae5a", 4, "#2c6a48")
    nubes = "".join(f'<ellipse cx="{f(x + a * rad)}" cy="{f(y + b * rad)}" rx="{f(c * rad)}" ry="{f(c * rad * 0.2)}" fill="#ffffff" opacity="0.6"/>'
                    for a, b, c in ((-0.3, -0.45, 0.34), (0.35, 0.02, 0.4), (-0.4, 0.38, 0.3), (0.2, -0.9, 0.3)))
    return (atm.brillo(uid + "th", x, y, rad * 1.22, rad * 1.22, halo, 1.0)
            + f'<clipPath id="{cid}"><circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}"/></clipPath>'
            + f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="#2a72c8"/>'
            + f'<g clip-path="url(#{cid})">{tierras}<g>{ciclo("translate", ["0 0", "30 0", "0 0"], 8)}{nubes}</g>'
            + f'<circle cx="{f(x + rad * 0.32)}" cy="{f(y + rad * 0.3)}" r="{f(rad * 1.08)}" fill="none" stroke="#0b1040" stroke-width="{f(rad * 0.3)}" opacity="0.42"/></g>'
            + f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="none" stroke="{TINTA}" stroke-width="8"/>')


def ark(x, y, s, alarma=False):
    """La colonia espacial: una gran esfera con anillo, antenas y luces."""
    luz = "#ff4a4a" if alarma else "#ffe07a"
    out = ""
    for lado in (-1, 1):
        out += r(lado * 260 - 110, -20, 220, 40, "#5a6080", 7)
        out += r(lado * 370 - 45, -130, 90, 260, "#3a58a0", 7)
        for k in range(1, 6):
            out += p_(f"M {lado * 370 - 45} {-130 + k * 43} h 90", borde=4)
    out += p_("M -34 -190 L -16 -300 H 16 L 34 -190 Z M 0 -300 V -360", "#8a90ac", 8)
    out += p_("M -70 190 L -40 290 H 40 L 70 190 Z", "#5a6080", 8)
    out += f'<circle r="205" fill="#9aa0bc" stroke="{TINTA}" stroke-width="10"/>'
    out += p_("M -205 0 C -205 110 -110 205 0 205 C 110 205 205 110 205 0 Q 0 80 -205 0 Z", "#6a7092", 0)
    out += p_("M 0 -205 C -60 -120 -60 120 0 205 M -150 -140 Q 0 -90 150 -140", borde=5, color="#5a6080")
    out += f'<ellipse rx="262" ry="54" fill="none" stroke="{TINTA}" stroke-width="44"/>'
    out += f'<ellipse rx="262" ry="54" fill="none" stroke="#c8ccdc" stroke-width="30"/>'
    out += p_("M -198 -48 A 205 205 0 0 1 198 -48 Q 0 -4 -198 -48 Z", "#9aa0bc", 7)
    rnd = random.Random(9)
    for i in range(20):
        a = 2 * math.pi * i / 20
        per = rnd.uniform(0.7, 1.6) if alarma else rnd.uniform(1.6, 3)
        out += (f'<circle cx="{f(262 * math.cos(a))}" cy="{f(54 * math.sin(a))}" r="9" fill="{luz}">'
                f'<animate attributeName="opacity" dur="{f(per)}s" repeatCount="indefinite" values="1;0.25;1"/></circle>')
    for wx, wy in ((-110, -110), (-40, -130), (40, -130), (110, -110), (-80, 110), (0, 126), (80, 110)):
        out += r(wx - 18, wy - 12, 36, 24, luz, 5, 8)
    return en(x, y, out, s)


def ventanal(uid, cx, cy, rx, ry, semilla=3):
    """Mirador redondeado al espacio con la Tierra."""
    d = (f"M {cx - rx} {cy + ry} V {cy - ry * 0.3} C {cx - rx} {cy - ry * 1.3} {cx + rx} {cy - ry * 1.3} "
         f"{cx + rx} {cy - ry * 0.3} V {cy + ry} Z")
    cid = f"{uid}vn"
    return (f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">'
            + r(cx - rx, cy - ry * 1.3, rx * 2, ry * 2.4, "#0b0e2c") + estrellas(semilla, 70, cy + ry)
            + tierra(uid + "vt", cx + rx * 0.25, cy + ry * 0.72, rx * 0.86) + "</g>"
            + p_(d, borde=38) + p_(d, borde=22, color="#8890b8")
            + p_(f"M {cx - rx * 0.34} {cy - ry} V {cy + ry} M {cx + rx * 0.34} {cy - ry} V {cy + ry}", borde=16)
            + p_(f"M {cx - rx} {cy - ry * 0.1} H {cx + rx}", borde=14))


def colonia(uid, hz=900, alarma=False, vent=True):
    pared = "#3a2440" if alarma else "#3c4470"
    fondo = grad(f"{uid}pa", [(0, oscuro(pared, 0.35)), (1, pared)]) + r(X0, -200, ANCHO, H + 300, f"url(#{uid}pa)")
    for x in range(-100, 1150, 156):
        fondo += p_(f"M {x} -100 V {hz}", borde=7, color=oscuro(pared, 0.45))
    fondo += p_(f"M {X0} 250 H {X0 + ANCHO}", borde=30, color=oscuro(pared, 0.5))
    if vent:
        fondo += ventanal(uid, 512, hz - 350, 330, 310)
    suelo = r(X0, hz + 40, ANCHO, H, "#2a2c48", 8)
    for k in range(-5, 7):
        suelo += p_(f"M {512 + k * 110} {hz + 40} L {512 + k * 330} {H + 100}", borde=5, color="#1c1e36")
    for x in (40, 984):
        suelo += r(x - 52, 120, 104, hz - 60, "#565e8c", 8, 14) + r(x - 12, 180, 24, hz - 200, "#ff5a5a" if alarma else "#7ae8ff", 5, 10)
        suelo += atm.brillo(uid + f"l{x}", x, hz - 380, 170, 420, "#ff4a4a" if alarma else "#5ad8ff", 0.45, parpadeo=1.1 if alarma else None)
    return esc.Capas(fondo, suelo, "")


def capsulas(uid, hz=950):
    """Pasillo con cápsulas de escape a los lados."""
    fondo = grad(f"{uid}cp", [(0, "#140f2a"), (1, "#3a2a50")]) + r(X0, -200, ANCHO, H + 300, f"url(#{uid}cp)")
    fondo += p_(f"M 330 {hz - 80} V 420 Q 512 260 694 420 V {hz - 80} Z", "#1c1634", 10)
    for k, (dx, s) in enumerate(((150, 0.55), (262, 0.4))):
        for lado in (-1, 1):
            fondo += en(512 + lado * dx, hz - 60, p_("M -90 0 V -330 C -90 -440 90 -440 90 -330 V 0 Z", "#6a6c98", 10)
                        + p_("M -54 -100 V -300 C -54 -370 54 -370 54 -300 V -100 Z", "#8fe0ff", 8), s)
    suelo = p_(f"M 330 {hz - 80} H 694 L {X0 + ANCHO} {hz + 190} V {H + 100} H {X0} V {hz + 190} Z", "#272448", 8)
    for y in (hz, hz + 110, hz + 270, hz + 480):
        suelo += p_(f"M {X0} {y} H {X0 + ANCHO}", borde=4, color="#17152e")
    for x in (90, 934):
        suelo += atm.brillo(uid + f"a{x}", x, 420, 240, 300, "#ff4a4a", 0.6, parpadeo=1.3)
        suelo += r(x - 30, 380, 60, 76, "#ff6a5a", 8, 20)
    return esc.Capas(fondo, suelo, "")


def capsula_abierta(x, y, s=1.0, uid="c"):
    """Cápsula de escape grande, de frente; (x, y) es su base. Devuelve (detrás, delante)."""
    cuerpo = "M -250 0 V -520 C -250 -880 250 -880 250 -520 V 0 Z"
    hueco = "M -180 -70 V -500 C -180 -760 180 -760 180 -500 V -70 Z"
    detras = (p_(cuerpo, "#c8cce0", 12) + p_(hueco, "#232a54", 10)
              + atm.brillo(uid + "in", 0, -420, 200, 340, "#7ae0ff", 0.7))
    delante = (p_("M -250 -70 H 250 V 0 H -250 Z", "#8a90b4", 10) + r(-200, -48, 400, 20, ORO, 5, 8)
               + p_("M -215 -90 V -500 M 215 -90 V -500", borde=14, color="#8a90b4"))
    return en(x, y, detras, s), en(x, y, delante, s)


def ciudad(uid, hz=900, atardecer=True):
    fondo = grad(f"{uid}ci", [(0, "#2a2a78" if atardecer else "#3a8ae0"), (0.6, "#c85a8a" if atardecer else "#8ac8f0"),
                              (1, "#ffb86a" if atardecer else "#e0f4ff")]) + r(X0, -200, ANCHO, hz + 400, f"url(#{uid}ci)")
    fondo += atm.brillo(uid + "sol", 760, 560, 340, 340, "#fff0b0", 0.9)
    fondo += esc.edificios(hz + 40, 13, 220, 520, "#5a4a92", "#ffe39a", 0.22, parpadean=4)
    medio = esc.edificios(hz + 130, 31, 80, 260, "#2c2860", "#ffd77a", 0.28, ancho=(100, 180), borde=5)
    medio += r(X0, hz + 130, ANCHO, H, "#22204a", 7)
    return esc.Capas(fondo, medio, "")


def bucle(x, y, rad, color="#e8a048"):
    """Autopista en bucle, con sus bandas."""
    return (f'<g fill="none"><circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" stroke="{TINTA}" stroke-width="86"/>'
            f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" stroke="{color}" stroke-width="68"/>'
            f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" stroke="#fff0c8" stroke-width="7" stroke-dasharray="34 30">'
            f'<animate attributeName="stroke-dashoffset" dur="0.5s" repeatCount="indefinite" values="0;-64"/></circle></g>')


def autopista(y, color="#e8a048"):
    out = r(X0, y, ANCHO, 120, color, 9)
    for i in range(-2, 12):
        out += r(i * 140, y + 150, 34, 420, "#4a3a72", 6)
    out += r(X0, y + 112, ANCHO, 46, mezcla(color, "#5a2a40", 0.5), 7)
    out += (f'<path d="M {X0} {y + 62} H {X0 + ANCHO}" stroke="#fff0c8" stroke-width="12" stroke-dasharray="90 70">'
            f'<animate attributeName="stroke-dashoffset" dur="0.3s" repeatCount="indefinite" values="0;160"/></path>')
    return out


def desierto(uid, hz=880):
    fondo = grad(f"{uid}ds", [(0, "#3a1c50"), (0.6, "#e0603a"), (1, "#ffc060")]) + r(X0, -200, ANCHO, hz + 260, f"url(#{uid}ds)")
    fondo += atm.brillo(uid + "sol", 190, hz - 180, 330, 330, "#ffe08a", 0.95) + f'<circle cx="190" cy="{hz - 180}" r="86" fill="#ffe8a0"/>'
    fondo += p_(f"M {X0} {hz} Q 100 {hz - 130} 300 {hz - 60} Q 520 {hz - 170} 760 {hz - 80} Q 940 {hz - 160} {X0 + ANCHO} {hz - 40} V {hz + 100} H {X0} Z", "#8a3a50", 7)
    base = (p_("M -250 0 C -250 -420 250 -420 250 0 Z", "#6a6c92", 10) + p_("M -250 -130 Q 0 -90 250 -130", borde=12, color=ROJO)
            + p_("M -30 -320 V -420", borde=10) + f'<circle cx="-30" cy="-428" r="20" fill="#ff5a4a"><animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;0.2;1"/></circle>')
    for wx in (-160, -70, 70, 160):
        base += r(wx - 24, -200, 48, 34, "#ffe07a", 6, 10)
    base += p_("M -60 0 V -80 Q 0 -130 60 -80 V 0 Z", "#2a2438", 8)
    medio = en(600, hz + 20, base, 1.15)
    medio += p_(f"M {X0} {hz + 20} Q 300 {hz - 30} 600 {hz + 30} Q 850 {hz + 60} {X0 + ANCHO} {hz} V {H + 100} H {X0} Z", "#c86a44", 7)
    medio += p_(f"M {X0} {hz + 260} Q 420 {hz + 180} {X0 + ANCHO} {hz + 300} V {H + 100} H {X0} Z", "#8a3e38", 7)
    return esc.Capas(fondo, medio, "")


def aura(uid, x, y, rx, ry, color="#ffd23a"):
    """Halo dorado que late, sin filtros: degradados y opacidad."""
    llama = []
    n = 16
    for i in range(n * 2):
        a = math.pi * i / n
        k = 1.0 if i % 2 else 1.28 + 0.12 * ((i * 7) % 3)
        llama.append((x + rx * k * math.cos(a) * 0.72, y + ry * k * math.sin(a) * 0.72))
    d = "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in llama) + " Z"
    late = lambda s, per, h: (f'<g transform="translate({f(x)} {f(y)})"><g>{ciclo("scale", [1, s, 1], per)}'
                              f'<g transform="translate({f(-x)} {f(-y)})">{h}</g></g></g>')
    return (atm.brillo(uid + "au", x, y, rx * 1.6, ry * 1.6, color, 0.9)
            + late(1.08, 0.55, f'<path d="{d}" fill="{color}" opacity="0.55"/>')
            + atm.brillo(uid + "av", x, y, rx, ry, "#fffbe0", 0.95))


def foto_maria(uid):
    """Retrato enmarcado de María, centrado en el origen."""
    cid = f"{uid}fc"
    a = Actor(MARIA, QUIETO, Vista(giro=6), "feliz")
    e = a.esqueleto()
    c = e.xy(e.cabeza3)
    cara_ = figura(MARIA, QUIETO, -c[0] * 0.62, -c[1] * 0.62 - 6, 0.62, uid + "fm", 6, "feliz", respira=False)
    return (f'<clipPath id="{cid}"><rect x="-105" y="-125" width="210" height="250"/></clipPath>'
            + r(-128, -148, 256, 296, ORO, 9, 14) + r(-105, -125, 210, 250, "#bfe0f8", 6)
            + f'<g clip-path="url(#{cid})">{cara_}</g>')


def mano_grande(x, y, s, o=8, giro=-90):
    """La mano de María apoyada en el cristal (detalle)."""
    arbol = manos.mano("abierta", (0, 0), 0, -1, 1.0, MARIA.piel, o / s, oscuro(MARIA.piel, 0.2))
    brazo = union([((-190, 26), 30, (-4, 0), 20)], MARIA.piel, o / s)
    manga = union([((-240, 34), 48, (-160, 22), 42)], MARIA.color, o / s)
    return en(x, y, escribir([G(brazo, manga, arbol)]), s, giro)


# ================================================================ planos

def S001():
    """Gancho: primer plano de Shadow con la Tierra detrás; abre los ojos con furia."""
    uid, dur = "S001", DUR["S001"]
    fondo = espacio(uid, 3, "#14061e", "#4a0f30", "#c8303c") + zoom(tierra(uid + "t", 620, 560, 400, "#ff5a4a"), 620, 560, [0, dur], [1.0, 1.14], dur, SUAVE)
    fondo += atm.brillo(uid + "roj", 620, 560, 560, 560, "#ff3020", 0.35, parpadeo=2.2)
    cerrado = replace(cara.EXPRESIONES["determinacion"], parpado=0.98)
    a = Actor(SHADOW, QUIETO.con(cabeza_baja=14), Vista(giro=14), cerrado, (0, 0), borde="#ff7a5a", luz=1, parpadeos=(3.2,),
              claves=[(0.15, {}), (0.55, {"expresion": "furia", "pose": QUIETO.con(cabeza_baja=6)}), (2.4, {}),
                      (3.0, {"mirada": (0.5, 0.1), "pose": QUIETO.con(cabeza_baja=4, cabeza_ladeo=-4)})])
    enc = cabeza_en(a, 470, 790, 1.9)
    cuerpo = zoom(suelto(uid, 0, a, enc, dur), 470, 790, [0, 0.5, dur], [1.16, 1.0, 1.07], dur, LLEGA)
    return Plano(uid, dur, esc.Capas(fondo), actores=[(cuerpo, None)], atmosfera=atm.polvo(1, 34, "#ff9a7a", 200, 1400, 0.8),
                 delante=destello(0.45, "#ff5a4a", 0.45, 0.4), rotulos=[rotulo("SHADOW", 330, 96, caja=ROJO, t=0.8)],
                 vineta=0.7, t_foto=2.0)


def S002():
    """Gran general: la colonia ARK girando sobre la Tierra."""
    uid, dur = "S002", DUR["S002"]
    fondo = espacio(uid, 11) + tierra(uid + "t", 180, 1560, 620)
    nave = anim("translate", [0, dur], ["90 40", "-30 -20"], dur, zoom(ark(560, 690, 0.92), 560, 690, [0, dur], [0.86, 1.06], dur, SUAVE), SUAVE)
    return Plano(uid, dur, esc.Capas(fondo), detras=nave, atmosfera=atm.polvo(2, 24, "#cfe0ff", 100, 1400, 0.7),
                 vineta=0.55, t_foto=2.6)


def S003():
    """Medio: Gerald presenta a Shadow dentro del tanque, que despierta."""
    uid, dur = "S003", DUR["S003"]
    cap = colonia(uid, 1020, False, False)
    tubo_det = (atm.brillo(uid + "v", 665, 800, 380, 520, "#4affa8", 0.7)
                + p_("M 470 1140 V 560 C 470 400 870 400 870 560 V 1140 Z", "#123a3c", 10))
    cerrado = replace(cara.EXPRESIONES["neutral"], parpado=0.99)
    s = Actor(SHADOW, QUIETO.con(cabeza_baja=12, brazo_a=((16, 0), (12, 0)), brazo_b=((16, 0), (12, 0))), Vista(giro=-8), cerrado, parpadeos=(),
              claves=[(1.4, {}), (1.9, {"expresion": "determinacion", "pose": QUIETO.con(cabeza_baja=2, mano_a="puno", mano_b="puno")})])
    flota = f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 2.4)}{suelto(uid, 0, s, Encuadre(670, 1085, 0.85), dur)}</g>'
    burbujas = ""
    rnd = random.Random(4)
    for i in range(18):
        x, per, rad = rnd.uniform(500, 840), rnd.uniform(1.6, 3.2), rnd.uniform(5, 14)
        burbujas += (f'<circle cx="{f(x)}" cy="1100" r="{f(rad)}" fill="none" stroke="#c8ffe8" stroke-width="4" opacity="0.8">'
                     f'<animate attributeName="cy" dur="{f(per)}s" begin="{f(-rnd.uniform(0, per))}s" repeatCount="indefinite" values="1100;520"/></circle>')
    cristal = (p_("M 470 1140 V 560 C 470 400 870 400 870 560 V 1140 Z", "#4affb0", 12, op=0.16) + p_("M 512 1060 V 580 Q 520 520 560 500", borde=16, color="#e8fff6", op=0.75)
               + r(440, 1130, 460, 90, "#8a90b4", 10, 16) + r(470, 420, 400, 70, "#8a90b4", 10, 24)
               + r(500, 1160, 340, 20, "#4affa8", 4, 8))
    g = Actor(GERALD, POSES["hablar"], Vista(giro=34), "feliz", (0.4, -0.1), borde="#8affc8", luz=1,
              claves=[(0.3, {}), (0.9, {"pose": QUIETO.con(brazo_b=((70, 20), (100, 30)), mano_b="abierta", cabeza_ladeo=-6)}),
                      (2.0, {}), (2.5, {"expresion": "feliz", "pose": QUIETO.con(brazo_b=((80, 22), (112, 30)), brazo_a=((40, 20), (100, 30)), mano_a="puno", mano_b="abierta")})])
    return Plano(uid, dur, cap, detras=tubo_det + flota + burbujas + cristal + sombra(230, 1235, 170),
                 actores=[(g, Encuadre(230, 1240, 0.97))], delante=destello(1.6, "#c8ffe0", 0.4, 0.5),
                 atmosfera=atm.polvo(3, 26, "#b8ffd8", 300, 1300, 0.8), rotulos=[rotulo("PROF. GERALD", 320, 70, caja="#f0c23b", t=0.4)],
                 vineta=0.6, t_foto=2.6)


def S004():
    """Americano: María y Shadow juntos ante la Tierra; ella le sonríe y él se ablanda."""
    uid, dur = "S004", DUR["S004"]
    cap = colonia(uid, 1020)
    m = Actor(MARIA, QUIETO.con(cabeza_giro=14), Vista(giro=16), "feliz", (0.5, 0), luz=1, borde="#bfe8ff",
              claves=[(0.2, {}), (0.8, {"pose": QUIETO.con(brazo_b=((52, 14), (100, 18)), mano_b="abierta", cabeza_ladeo=9, cabeza_giro=18)}),
                      (1.5, {}), (2.0, {"pose": QUIETO.con(brazo_b=((48, 16), (84, 22)), mano_b="abierta", cabeza_ladeo=4, cabeza_giro=18)})])
    blando = replace(cara.EXPRESIONES["neutral"], parpado=0.3, comisura_a=-8, comisura_b=-8, boca_abajo=8)
    s = Actor(SHADOW, QUIETO.con(brazo_a=((12, 0), (8, 0))), Vista(giro=-20), "neutral", (-0.6, -0.1), fase=0.8, luz=1, borde="#bfe8ff",
              claves=[(0.7, {}), (1.4, {"expresion": blando, "mirada": (-0.8, -0.2), "pose": QUIETO.con(cabeza_ladeo=-8, cabeza_giro=-12)})])
    return Plano(uid, dur, cap, detras=sombra(330, 1232, 130) + sombra(690, 1232, 140),
                 actores=[(m, Encuadre(320, 1235, 0.91)), (s, Encuadre(700, 1235, 0.9))],
                 atmosfera=atm.polvo(4, 30, "#fff0c0", 200, 1300, 0.9), vineta=0.55, t_foto=1.7)


def S005():
    """Primer plano: María, frágil, en su cuarto; tose suave y sonríe."""
    uid, dur = "S005", DUR["S005"]
    fondo = grad(f"{uid}cu", [(0, "#232a5a"), (1, "#5a4a7a")]) + r(X0, -200, ANCHO, H + 400, f"url(#{uid}cu)")
    fondo += f'<clipPath id="{uid}vc"><circle cx="820" cy="560" r="190"/></clipPath>'
    fondo += f'<g clip-path="url(#{uid}vc)">{r(600, 340, 440, 440, "#0b0e2c")}{estrellas(8, 120, 900)}{tierra(uid + "t", 860, 660, 150)}</g>'
    fondo += f'<circle cx="820" cy="560" r="190" fill="none" stroke="{TINTA}" stroke-width="40"/><circle cx="820" cy="560" r="190" fill="none" stroke="#8890b8" stroke-width="24"/>'
    fondo += r(-60, 700, 420, 800, "#6a78b0", 10, 90) + r(10, 760, 300, 180, "#e8ecf8", 8, 80)
    palida = MARIA.con(piel="#f9e2d6")
    debil = replace(cara.EXPRESIONES["neutral"], ceja_int=-12, ceja_ext=8, parpado=0.36, boca_ancho=24)
    dulce = replace(cara.EXPRESIONES["neutral"], ceja_int=-12, ceja_ext=6, parpado=0.26, parpado_inf=0.2, boca_ancho=34, comisura_a=-11, comisura_b=-11, boca_abajo=8)
    tos = replace(debil, parpado=0.96, boca_ancho=17, boca_arriba=-8, boca_abajo=14)
    a = Actor(palida, QUIETO.con(cabeza_baja=10, cabeza_ladeo=-6), Vista(giro=14), debil, (0.2, 0.2), luz=1, borde="#cfe0ff", parpadeos=(2.3,),
              claves=[(0.2, {}), (0.5, {"expresion": tos, "pose": QUIETO.con(cabeza_baja=20, cabeza_ladeo=-4, brazo_b=((24, 60), (-150, 30)), mano_b="puno")}),
                      (0.8, {"pose": QUIETO.con(cabeza_baja=12, cabeza_ladeo=-6, brazo_b=((24, 60), (-150, 30)), mano_b="puno")}),
                      (1.6, {"expresion": dulce, "mirada": (0, 0), "pose": QUIETO.con(cabeza_baja=4, cabeza_ladeo=8, brazo_b=((12, 8), (8, 10)), mano_b="puno")})])
    enc = cabeza_en(a, 455, 760, 1.68)
    cuerpo = zoom(suelto(uid, 0, a, enc, dur), 455, 760, [0, dur], [1.0, 1.08], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo + atm.brillo(uid + "lz", 820, 560, 420, 460, "#9ad0ff", 0.45)), actores=[(cuerpo, None)],
                 atmosfera=atm.polvo(5, 36, "#e0f0ff", 200, 1300, 0.85), rotulos=[rotulo("MARÍA", 320, 96, caja="#8ac8ff", t=0.5)],
                 vineta=0.65, t_foto=2.1)


def S006():
    """Detalle en picado: el expediente del proyecto y el sello PELIGROSO que cae."""
    uid, dur = "S006", DUR["S006"]
    t = 1.15
    mesa = grad(f"{uid}me", [(0, "#4a2a20"), (1, "#2a1614")]) + r(X0, -200, ANCHO, H + 400, f"url(#{uid}me)")
    for y in range(-100, 1600, 130):
        mesa += p_(f"M {X0} {y} C 300 {y + 30} 700 {y - 30} {X0 + ANCHO} {y + 10}", borde=4, color="#1c0e10", op=0.6)
    mesa += atm.brillo(uid + "lm", 512, 700, 640, 760, "#ffdf9a", 0.45)
    foto = (r(-130, -150, 260, 300, "#e8e4d8", 7) + r(-108, -128, 216, 220, "#3a2440", 5)
            + f'<clipPath id="{uid}fs"><rect x="-108" y="-128" width="216" height="220"/></clipPath><g clip-path="url(#{uid}fs)">'
            + figura(SHADOW, QUIETO, 0, 232, 0.55, uid + "fo", 0, "determinacion", respira=False) + "</g>"
            + p_("M -40 -170 v 60", borde=16, color="#9aa0b8"))
    hoja_ = (p_("M 150 500 L 860 470 L 900 1220 L 190 1250 Z", "#c8a060", 9) + p_("M 190 540 L 830 512 L 862 1180 L 226 1210 Z", "#f4efe0", 7))
    for i in range(9):
        y = 940 + i * 30
        hoja_ += p_(f"M 270 {y} L {760 - (i % 3) * 90} {y - 14}", borde=9, color="#8a8478", op=0.8)
    hoja_ += ('<text x="515" y="640" transform="rotate(-2 515 640)" text-anchor="middle" font-family="Arial Black, Arial" font-size="50" fill="#2a2030">PROYECTO SHADOW</text>')
    hoja_ += en(390, 800, foto, 0.82, -7)
    marca = en(590, 860, r(-260, -74, 520, 148, "none", 0) + p_("M -262 -76 H 262 V 76 H -262 Z", borde=18, color=ROJO)
               + f'<text x="0" y="28" text-anchor="middle" font-family="Arial Black, Arial" font-size="72" fill="{ROJO}">PELIGROSO</text>', 1, -14)
    sello = (p_("M -240 -10 H 240 L 250 70 H -250 Z", "#8a2430", 10) + r(-190, -90, 380, 86, "#3a2a30", 10, 16)
             + p_("M -54 -90 L -40 -260 H 40 L 54 -90 Z", "#a8643a", 10) + f'<circle cx="0" cy="-310" r="88" fill="#c07a48" stroke="{TINTA}" stroke-width="10"/>'
             + union_mano())
    baja = en(590, 790, anim("translate", [0, t - 0.35, t, t + 0.35, t + 0.9], ["120 -520", "0 -260", "0 30", "0 30", "90 -640"], dur, sello, "0.5 0 0.8 0.6"), 1, -10)
    golpe = anim("translate", [0, t, t + 0.06, t + 0.12, t + 0.2], ["0 0", "0 0", "-14 12", "10 -6", "0 0"], dur,
                 hoja_ + aparece(marca, t, 0.05), SUAVE)
    cuerpo = zoom(golpe + baja, 512, 820, [0, dur], [1.0, 1.08], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(mesa), actores=[(cuerpo, None)], delante=destello(t, "#ffffff", 0.4, 0.3),
                 atmosfera=atm.polvo(6, 24, "#ffe0b0", 200, 1300, 0.6), vineta=0.75, t_foto=2.4)


def union_mano():
    """Mano con guante negro que sujeta el sello."""
    formas = [((0, -330), 74, (70, -420), 70), ((-70, -300), 30, (50, -290), 30), ((-60, -350), 28, (40, -350), 30)]
    return escribir([union(formas, "#2a2a36", 9)]) + escribir([union([((70, -420), 74, (330, -820), 110)], "#2c3452", 9)])


def S007():
    """General bajo: soldados avanzan por la colonia en alarma y la compuerta baja."""
    uid, dur = "S007", DUR["S007"]
    cap = colonia(uid, 930, True, False)
    hueco = p_("M 232 970 V 470 L 312 380 H 712 L 792 470 V 970 Z", "#ffb0a0", 14) + atm.brillo(uid + "h", 512, 700, 300, 340, "#ffffff", 0.7)
    fondo_s = "".join(silueta_negra(figura(SOLDADO, POSES["caminar"], x, 965, 0.55, uid + f"b{i}", g, "neutral", respira=False), uid + f"s{i}", "#4a1830")
                      for i, (x, g) in enumerate(((400, 10), (620, -10))))
    puerta = r(232, -140, 560, 520, "#6a5070", 12) + p_("M 232 330 H 792", borde=34, color=ORO)
    puerta += "".join(p_(f"M {x} 312 l 44 36", borde=20) for x in range(240, 750, 80))
    cierra = f'<g clip-path="url(#{uid}pc)">{anim("translate", [0, 0.3, dur], ["0 0", "0 20", "0 310"], dur, puerta, SUAVE)}</g>'
    clip = f'<clipPath id="{uid}pc"><path d="M 232 970 V 470 L 312 380 H 712 L 792 470 V 970 Z"/></clipPath>'
    marco = p_("M 232 970 V 470 L 312 380 H 712 L 792 470 V 970", borde=40) + p_("M 232 970 V 470 L 312 380 H 712 L 792 470 V 970", borde=24, color="#8a6a90")
    actores = []
    for i, (x, y, s, g, pose) in enumerate(((235, 1235, 0.86, 22, POSES["caminar"]), (790, 1235, 0.86, -22, POSES["caminar"].espejo()),
                                             (512, 1150, 0.7, 4, POSES["decidido"]))):
        a = Actor(SOLDADO, pose, Vista(giro=g, picado=-8), "determinacion", fase=i * 0.5, luz=1 if x < 512 else -1, borde="#ff6a5a")
        mov = anim("translate", [0, dur], ["0 -40", "0 26"], dur,
                   f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 0.55, i * 0.18)}{suelto(uid, i, a, Encuadre(x, y, s), dur)}</g>', SUAVE)
        actores.append((sombra(x, y + 20, 130 * s, 0.4) + mov, None))
    actores = [actores[2], actores[0], actores[1]]
    alarma = (f'<rect width="{W}" height="{H}" fill="#ff2030" opacity="0"><animate attributeName="opacity" dur="0.9s" '
              'repeatCount="indefinite" values="0;0.16;0"/></rect>')
    return Plano(uid, dur, cap, detras=clip + hueco + fondo_s + cierra + marco, actores=actores, delante=alarma,
                 atmosfera=atm.niebla(uid, 7, 1160, "#c87a8a", 0.4), vineta=0.7, t_foto=1.4)


def S008():
    """Medio: María empuja a Shadow dentro de la cápsula de escape."""
    uid, dur = "S008", DUR["S008"]
    cap = capsulas(uid, 990)
    det, delan = capsula_abierta(650, 1190, 0.95, uid)
    s = Actor(SHADOW, QUIETO, Vista(giro=-42), "sorpresa", (-0.6, 0),
              claves=[(0.3, {}), (1.2, {"expresion": "miedo", "pose": QUIETO.con(torso=-12, brazo_a=((62, 40), (80, 60)), brazo_b=((50, -20), (70, -10)), mano_a="abierta", mano_b="abierta", pierna_a=((10, 14), (8, -20)))})])
    empuja = POSES["empujon"].con(torso=14, cabeza_baja=2)
    m = Actor(MARIA, empuja.con(brazo_a=((20, 40), (14, 60)), brazo_b=((20, 40), (14, 60)), torso=4), Vista(giro=52), "miedo", (0.5, -0.2), luz=1, borde="#ff8a7a",
              claves=[(0.25, {}), (0.9, {"pose": empuja, "expresion": "tristeza"})])
    mm = anim("translate", [0, 0.3, 1.1], ["-90 0", "-90 0", "10 0"], dur, suelto(uid, 1, m, Encuadre(280, 1225, 0.9), dur), SUAVE)
    ss = anim("translate", [0, 0.6, 1.3], ["-90 -10", "-90 -10", "20 -40"], dur, suelto(uid, 0, s, Encuadre(680, 1150, 0.82), dur), SUAVE)
    return Plano(uid, dur, cap, detras=det + sombra(290, 1232, 170), actores=[(ss, None), (delan, None), (mm, None)],
                 atmosfera=atm.niebla(uid, 8, 1320, "#a8a0d0", 0.25) + atm.polvo(8, 24, "#ff9a8a", 300, 1300, 0.7),
                 vineta=0.65, t_foto=1.7)


def _ojo_de_buey(uid, cx, cy, rad, interior, color="#8a90b4"):
    cid = f"{uid}ob"
    return (f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{rad}"/></clipPath><g clip-path="url(#{cid})">{interior}</g>')


def _marco_buey(cx, cy, rad, pared="#4a4e78"):
    d = (f"M {X0} -200 H {X0 + ANCHO} V {H + 200} H {X0} Z "
         f"M {cx - rad} {cy} a {rad} {rad} 0 1 0 {2 * rad} 0 a {rad} {rad} 0 1 0 {-2 * rad} 0 Z")
    out = f'<path d="{d}" fill="{pared}" fill-rule="evenodd"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{rad + 34}" fill="none" stroke="#c8cce0" stroke-width="68"/>'
    for r_ in (rad, rad + 68):
        out += f'<circle cx="{cx}" cy="{cy}" r="{r_}" fill="none" stroke="{TINTA}" stroke-width="12"/>'
    for i in range(12):
        a = i * math.pi / 6 + 0.26
        out += f'<circle cx="{f(cx + (rad + 34) * math.cos(a))}" cy="{f(cy + (rad + 34) * math.sin(a))}" r="13" fill="#6a6e92" stroke="{TINTA}" stroke-width="5"/>'
    return out


def reflejo(cx, cy, rad):
    return (p_(f"M {cx - rad * 0.72} {cy - rad * 0.1} Q {cx - rad * 0.62} {cy - rad * 0.62} {cx - rad * 0.14} {cy - rad * 0.76}", borde=18, color="#ffffff", op=0.55)
            + f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="#9ae0ff" opacity="0.1"/>')


def S009():
    """Primerísimo desde dentro de la cápsula: María, tras el cristal, le pide algo."""
    uid, dur = "S009", DUR["S009"]
    fuera = r(X0, -200, ANCHO, H + 400, "#3a1c3c") + atm.brillo(uid + "r", 220, 500, 460, 520, "#ff4a4a", 0.75, parpadeo=1.3) + atm.brillo(uid + "c", 800, 900, 400, 500, "#ffb0a0", 0.35)
    pide = replace(cara.EXPRESIONES["tristeza"], lagrima=1, parpado=0.2, comisura_a=-2, comisura_b=-2, boca_ancho=28)
    habla = replace(pide, boca_arriba=-10, boca_abajo=22, dientes=0.6)
    claves = [(0.25, {"expresion": habla}), (0.5, {"expresion": pide}), (0.8, {"expresion": habla}), (1.05, {"expresion": pide}),
              (1.35, {"expresion": habla}), (1.7, {"expresion": pide, "pose": QUIETO.con(cabeza_ladeo=9)})]
    a = Actor(MARIA, QUIETO.con(cabeza_ladeo=3), Vista(giro=-6), pide, (0, 0.1), luz=1, borde="#ff8a7a", parpadeos=(), claves=claves)
    enc = cabeza_en(a, 490, 730, 1.75)
    interior = fuera + zoom(suelto(uid, 0, a, enc, dur), 490, 730, [0, dur], [1.0, 1.1], dur, SUAVE)
    mano = anim("translate", [0, 0.5], ["40 130", "0 0"], dur, mano_grande(712, 1035, 1.55, 9, -102))
    vaho = atm.brillo(uid + "vh", 708, 915, 150, 170, "#e8fbff", 0.55)
    vidrio = _ojo_de_buey(uid, 512, 760, 410, interior + aparece(vaho, 0.5, 0.6) + mano + reflejo(512, 760, 410))
    return Plano(uid, dur, esc.Capas(vidrio + _marco_buey(512, 760, 410, "#2a2c50")),
                 atmosfera=atm.polvo(9, 20, "#ffd0c8", 300, 1300, 0.6), vineta=0.6, t_foto=1.4)


def S010():
    """Detalle: la mano de María en el cristal; tras ella la sombra de un soldado y la tapa que se cierra."""
    uid, dur = "S010", DUR["S010"]
    cap = r(X0, -200, ANCHO, H + 400, "#4a1830") + atm.brillo(uid + "r", 512, 600, 640, 700, "#ff5a4a", 0.8, parpadeo=1.1)
    cap += p_(f"M 230 -200 V {H} M 800 -200 V {H}", borde=36, color="#2a0c20", op=0.7)
    sold = silueta_negra(figura(SOLDADO, POSES["caminar"], 0, 0, 1.55, uid + "so", -20, "neutral", respira=False), uid + "s", "#14040e")
    viene = anim("translate", [0, dur], ["790 1520", "650 1470"], dur, zoom(sold, 0, -600, [0, dur], [0.82, 1.04], dur, SUAVE), SUAVE)
    vaho = atm.brillo(uid + "vh", 470, 800, 250, 290, "#e8fbff", 0.6)
    mano = anim("translate", [0, 0.55, 1.1, dur], ["0 -40", "0 0", "0 0", "0 180"], dur, mano_grande(450, 950, 2.7, 10, -92), SUAVE)
    rastro = aparece(p_("M 420 700 V 850 M 468 650 V 830 M 520 690 V 850", borde=16, color="#e8fbff", op=0.45), 1.3, 0.5)
    tapa = anim("translate", [0, 0.4, dur], ["0 -520", "0 -430", "0 -40"], dur,
                r(X0, -200, ANCHO, 460, "#8a90b4", 12) + r(X0, 200, ANCHO, 60, "#c8cce0", 10)
                + "".join(p_(f"M {x} 204 l 60 52", borde=24, color=ORO) for x in range(-100, 1100, 150)), SUAVE)
    marco = (p_(f"M {X0} -200 H 90 V {H + 200} H {X0} Z M 934 -200 H {X0 + ANCHO} V {H + 200} H 934 Z", "#5a5e88", 12)
             + p_("M 130 -200 V 1800 M 894 -200 V 1800", borde=22, color="#c8cce0"))
    return Plano(uid, dur, esc.Capas(cap), detras=viene + vaho + rastro + mano + tapa + marco,
                 atmosfera=atm.niebla(uid, 10, 1300, "#c8a0c0", 0.35), vineta=0.7, t_foto=1.5)


def pod(uid, interior):
    """Cápsula vista desde fuera, centrada en su ojo de buey."""
    cuerpo = (p_("M -230 -120 C -230 -430 230 -430 230 -120 V 190 Q 230 300 120 320 H -120 Q -230 300 -230 190 Z", "#c8cce0", 11)
              + p_("M 80 -340 C 180 -300 230 -220 230 -120 V 190 Q 230 300 120 320 H 80 Z", "#9aa0c0", 0)
              + p_("M -230 150 H 230", borde=30, color=ROJO) + p_("M -230 200 L -310 330 L -190 300 M 230 200 L 310 330 L 190 300", "#8a90b4", 10))
    vidrio = (f'<clipPath id="{uid}pd"><circle cx="0" cy="-90" r="165"/></clipPath><g clip-path="url(#{uid}pd)">{interior}</g>'
              + f'<circle cx="0" cy="-90" r="165" fill="none" stroke="{TINTA}" stroke-width="44"/><circle cx="0" cy="-90" r="165" fill="none" stroke="#8a90b4" stroke-width="26"/>'
              + reflejo(0, -90, 150))
    return cuerpo + vidrio


def S011():
    """General: la cápsula sale disparada de la colonia; Shadow grita y la frase queda cortada."""
    uid, dur = "S011", DUR["S011"]
    fondo = espacio(uid, 23) + anim("translate", [0, dur], ["0 0", "60 -150"], dur, ark(800, 560, 0.5, True), SUAVE) + tierra(uid + "t", 80, 1700, 620)
    a = Actor(SHADOW, QUIETO.con(brazo_a=((70, 40), (150, 40)), mano_a="abierta"), Vista(giro=10), "miedo", (0.6, -0.6), parpadeos=(),
              claves=[(0.5, {}), (1.0, {"expresion": "tristeza", "pose": QUIETO.con(brazo_a=((80, 44), (160, 46)), mano_a="abierta", cabeza_ladeo=-8, cabeza_baja=-8)})])
    enc = cabeza_en(a, 4, -72, 0.86)
    dentro = r(-200, -300, 400, 420, "#1c2a5a") + atm.brillo(uid + "in", 0, -90, 190, 190, "#7ae0ff", 0.8) + suelto(uid, 0, a, enc, dur)
    llama = "".join(en(x, 320, f'<g>{ciclo("scale", ["1 1", "0.8 1.3", "1 1"], 0.18, x / 700)}'
                       + p_("M -46 0 Q -36 150 0 260 Q 36 150 46 0 Z", "#ff9a2a", 7) + p_("M -22 0 Q -16 80 0 140 Q 16 80 22 0 Z", "#fff0a0") + "</g>")
                    for x in (-80, 80))
    nave = en(0, 0, llama + pod(uid, dentro), 1.04, -20)
    vuelo = anim("translate", [0, 0.6, dur], ["700 820", "500 900", "450 950"], dur, nave, LLEGA)
    estela = lineas_velocidad(11, 16, "#bfe0ff", 300, 1400, 1, 0.45)
    burbuja = (p_("M 110 330 Q 110 290 150 290 H 690 Q 730 290 730 330 V 430 Q 730 470 690 470 H 430 L 330 560 L 340 470 H 150 Q 110 470 110 430 Z", BLANCO, 9)
               + f'<text x="420" y="404" text-anchor="middle" font-family="Arial Black, Arial" font-size="56" fill="{TINTA}">«PROMÉTEME…»</text>')
    frase = se_va(aparece(burbuja, 0.6, 0.2), 2.3, 1.0)
    return Plano(uid, dur, esc.Capas(fondo), detras=estela + vuelo + frase, atmosfera=atm.polvo(11, 26, "#cfe0ff", 100, 1400, 0.7),
                 vineta=0.55, t_foto=1.7)


def S012():
    """Contrapicado: Eggman ante su base del desierto, cincuenta años después."""
    uid, dur = "S012", DUR["S012"]
    cap = desierto(uid, 980)
    a = Actor(EGGMAN, POSES["decidido"], Vista(giro=-14, picado=-12), "determinacion", (-0.2, 0), luz=1, borde="#ffc060",
              claves=[(0.3, {}), (1.0, {"expresion": "feliz", "pose": QUIETO.con(brazo_a=((30, 0), (-30, 40)), brazo_b=((66, 30), (156, 10)), mano_a="puno", mano_b="senala", cabeza_ladeo=-7)}),
                      (1.8, {}), (2.3, {"pose": QUIETO.con(brazo_a=((30, 0), (-30, 40)), brazo_b=((74, 30), (170, 8)), mano_a="puno", mano_b="senala", cabeza_ladeo=6)})])
    cuerpo = anim("translate", [0, 0.5], ["0 90", "0 0"], dur, suelto(uid, 0, a, Encuadre(470, 1310, 1.14), dur))
    return Plano(uid, dur, cap, detras=sombra(470, 1300, 260), actores=[(cuerpo, None)],
                 atmosfera=atm.polvo(12, 44, "#ffd9a0", 700, 1450, 0.9), rotulos=[rotulo("DR. EGGMAN", 320, 80, caja=ROJO, t=0.7)],
                 vineta=0.55, t_foto=2.6)


def S013():
    """Primerísimo: en la oscuridad, el cristal se abre con vapor y Shadow abre los ojos."""
    uid, dur = "S013", DUR["S013"]
    fondo = r(X0, -200, ANCHO, H + 400, "#0c1226") + atm.brillo(uid + "v", 512, 800, 560, 760, "#3ae8b0", 0.55)
    for x in (80, 944):
        fondo += r(x - 40, -100, 80, 1800, "#2a2c48", 9) + "".join(r(x - 16, y, 32, 70, "#4affc8", 5, 10, op=0.8) for y in range(200, 1400, 180))
    cerrado = replace(cara.EXPRESIONES["determinacion"], parpado=0.99)
    a = Actor(SHADOW, QUIETO.con(cabeza_baja=12), Vista(giro=-12), cerrado, (0, 0), luz=1, borde="#8affd8", parpadeos=(),
              claves=[(0.9, {}), (1.25, {"expresion": "determinacion", "pose": QUIETO.con(cabeza_baja=5)}), (1.9, {}), (2.3, {"expresion": "furia", "pose": QUIETO.con(cabeza_baja=12)})])
    enc = cabeza_en(a, 540, 820, 2.45)
    cuerpo = zoom(suelto(uid, 0, a, enc, dur), 540, 800, [0, dur], [1.0, 1.09], dur, SUAVE)
    tapas = ""
    for lado, x in ((-1, X0), (1, 512)):
        hoja_ = (r(x, -200, 652, H + 400, "#9ae8ff", 14, op=0.34) + p_(f"M {x + 120} 200 L {x + 320} 600 M {x + 180} 160 L {x + 300} 400", borde=20, color="#ffffff", op=0.4))
        tapas += anim("translate", [0, 0.15, 1.1], ["0 0", "0 0", f"{lado * 760} 0"], dur, hoja_, SUAVE)
    vapor = atm.niebla(uid, 13, 1270, "#e0fff4", 0.75, 8, 150) + "".join(atm.humo(uid + str(i), x, 1420, "#e8fff8", 5, 560, 2.2 + i * 0.2, 2.0) for i, x in enumerate((150, 870)))
    return Plano(uid, dur, esc.Capas(fondo), actores=[(cuerpo, None)], delante=tapas + destello(1.2, "#ff3040", 0.3, 0.4),
                 atmosfera=vapor, vineta=0.75, t_foto=2.6)


def S014():
    """Americano: Eggman ofrece el trato; detrás, la Tierra en el punto de mira."""
    uid, dur = "S014", DUR["S014"]
    fondo = grad(f"{uid}sa", [(0, "#14101e"), (1, "#3c2438")]) + r(X0, -200, ANCHO, H + 400, f"url(#{uid}sa)")
    for x in range(-100, 1100, 150):
        fondo += p_(f"M {x} -100 V 1100", borde=6, color="#241826")
    pantalla = r(172, 270, 680, 580, "#0c1c30", 16, 30) + tierra(uid + "t", 512, 560, 200, "#ff5a4a")
    mira = (f'<circle r="240" fill="none" stroke="#ff3a3a" stroke-width="10"/><circle r="150" fill="none" stroke="#ff3a3a" stroke-width="6"/>'
            + p_("M -280 0 H -110 M 110 0 H 280 M 0 -280 V -110 M 0 110 V 280", borde=10, color="#ff3a3a"))
    fondo += pantalla + en(512, 560, anim("scale", [0, 0.2, 0.9, 1.1], ["1.8", "1.8", "0.92", "1"], dur, mira))
    fondo += f'<circle cx="512" cy="560" r="10" fill="#ff3a3a"><animate attributeName="r" dur="0.7s" repeatCount="indefinite" values="8;22;8"/></circle>'
    suelo = r(X0, 1100, ANCHO, H, "#241a2c", 8)
    s = Actor(SHADOW, QUIETO, Vista(giro=14, picado=-8), "determinacion", (0, 0), luz=1, borde="#ff6a5a",
              claves=[(0.4, {}), (1.0, {"pose": POSES["brazos_cruzados"].con(cabeza_baja=8), "mirada": (-0.4, 0)}), (1.9, {}),
                      (2.3, {"expresion": "furia", "mirada": (0, 0), "pose": POSES["brazos_cruzados"].con(cabeza_baja=12)})])
    e = Actor(EGGMAN, POSES["hablar"], Vista(giro=-34, picado=-8), "feliz", (-0.5, 0.2), luz=-1, borde="#ff6a5a", fase=1.0,
              claves=[(0.2, {}), (0.8, {"pose": QUIETO.con(brazo_a=((52, 40), (86, 66)), mano_a="abierta", torso=8, cabeza_ladeo=-6)}),
                      (1.8, {}), (2.3, {"pose": QUIETO.con(brazo_a=((40, 46), (100, 70)), mano_a="puno", torso=10, cabeza_ladeo=4)})])
    return Plano(uid, dur, esc.Capas(fondo, suelo), detras=sombra(315, 1245, 160) + sombra(760, 1260, 230),
                 actores=[(e, Encuadre(765, 1265, 0.9)), (s, Encuadre(300, 1245, 1.0))],
                 atmosfera=atm.polvo(14, 26, "#ff9a8a", 200, 1300, 0.7), vineta=0.65, t_foto=2.6)


def S015():
    """Picado: Sonic, atrapado por los focos de la policía, no entiende nada."""
    uid, dur = "S015", DUR["S015"]
    fondo = r(X0, -200, ANCHO, H + 400, "#20243e")
    rnd = random.Random(15)
    for x in range(-60, 1100, 190):
        for y in range(-60, 620, 170):
            fondo += r(x + 8, y + 8, 160, 140, mezcla("#3a3866", "#000000", rnd.uniform(0, 0.25)), 6, 10)
            for k in range(3):
                fondo += r(x + 30 + k * 44, y + 40, 24, 30, "#ffd77a", 0, 4, op=round(rnd.uniform(0.2, 0.9), 2))
    fondo += p_(f"M {X0} 700 L {X0 + ANCHO} 640 V {H + 200} H {X0} Z", "#3c3e58", 10)
    fondo += "".join(p_(f"M {x} 1000 l 90 -6 l 20 90 l -96 6 Z", "#c8c4b0", op=0.6) for x in range(-60, 1100, 220))
    foco = (p_("M 40 -200 L 130 -200 L 800 1180 Q 540 1300 270 1190 Z", "#fff6c8", op=0.2)
            + f'<ellipse cx="535" cy="1180" rx="290" ry="90" fill="#fff6c8" opacity="0.35"/>')
    foco2 = p_("M 900 -200 L 990 -200 L 740 1160 Q 520 1240 340 1150 Z", "#c8e0ff", op=0.12)
    barre = lambda h, a, per: f'<g>{ciclo("rotate", [f"{-a} 512 -200", f"{a} 512 -200", f"{-a} 512 -200"], per)}{h}</g>'
    a = Actor(SONIC, QUIETO, Vista(giro=10, picado=22), "sorpresa", (-0.5, -0.7), luz=-1, borde="#fff6b0",
              claves=[(0.15, {}), (0.7, {"expresion": "miedo", "pose": POSES["manos_arriba"].con(brazo_a=((70, 24), (150, 20)), brazo_b=((70, 24), (150, 20)))}),
                      (1.4, {}), (1.7, {"mirada": (0.7, -0.6), "pose": POSES["manos_arriba"].con(cabeza_ladeo=10)})])
    sirenas = "".join(f'<g>{atm.brillo(uid + n, x, 1240, 360, 300, c, 0.8)}<animate attributeName="opacity" dur="0.5s" begin="{b}s" repeatCount="indefinite" values="1;0.1;1"/></g>'
                      for n, x, c, b in (("pr", -20, "#ff3040", 0), ("pa", 1040, "#3a7aff", -0.25)))
    return Plano(uid, dur, esc.Capas(fondo), detras=barre(foco, 3, 2.2) + barre(foco2, 7, 1.7) + sombra(535, 1185, 160, 0.5),
                 actores=[(a, Encuadre(530, 1190, 0.94))], delante=sirenas, atmosfera=atm.polvo(15, 30, "#fff6d0", 200, 1300, 0.7),
                 rotulos=[rotulo("SONIC", 320, 96, caja="#3a78e8", t=0.5)], vineta=0.6, t_foto=1.6)


def S016():
    """General de acción: Sonic y Shadow chocan a toda velocidad en la autopista."""
    uid, dur = "S016", DUR["S016"]
    cap = ciudad(uid, 800)
    det = bucle(760, 700, 250) + bucle(150, 820, 150, "#d86a48") + autopista(1080)
    son = Actor(SONIC, POSES["correr"].con(torso=28, cabeza_baja=-6), Vista(giro=66), "determinacion", (0.6, 0), luz=1, borde="#ffd08a",
                claves=[(0.5, {"pose": POSES["correr"].espejo().con(torso=28, cabeza_baja=-6)}),
                        (1.15, {"expresion": "furia", "pose": POSES["punetazo"].con(cabeza_baja=-6)})])
    patina = Pose(pierna_a=((6, -36), (4, -64)), pierna_b=((6, 40), (4, 6)), brazo_a=((40, 50), (30, 90)), brazo_b=((50, -44), (46, -20)),
                  mano_a="puno", mano_b="puno", torso=28, cabeza_baja=-6, objeto="patina")
    sha = Actor(SHADOW, patina, Vista(giro=-66), "determinacion", (-0.6, 0), luz=-1, borde="#ff8a7a", fase=0.6,
                claves=[(0.8, {}), (1.2, {"expresion": "furia", "pose": patina.con(brazo_a=((34, 74), (6, 86)), torso=20)})])
    s1 = anim("translate", [0, 0.9, 1.2, dur], ["-380 0", "-6 0", "12 0", "-8 0"], dur, suelto(uid, 0, son, Encuadre(250, 1085, 0.84), dur), LLEGA)
    s2 = anim("translate", [0, 0.9, 1.2, dur], ["380 0", "6 0", "-12 0", "8 0"], dur, suelto(uid, 1, sha, Encuadre(775, 1085, 0.84), dur), LLEGA)
    estelas = (p_("M -100 850 L 250 890 L -100 935 Z", "#5aa8ff", op=0.6) + p_("M 1130 850 L 780 890 L 1130 935 Z", "#ff4a4a", op=0.6))
    choque = (atm.brillo(uid + "ch", 512, 800, 90, 170, "#ffffff", 0.9) + chispas(16, 512, 800, 40, 200, 10, "#fff6a0", 1.3))
    return Plano(uid, dur, cap, detras=det + aparece(estelas, 0.6), actores=[(s1, None), (s2, None)],
                 delante=aparece(choque, 1.0, 0.1) + destello(1.0, "#ffffff", 0.6, 0.35) + lineas_velocidad(16, 18, "#ffffff", 250, 1350, -1, 0.35),
                 vineta=0.55, t_foto=1.6)


def S017():
    """Primer plano: Gerald, roto de dolor, abraza la foto de María."""
    uid, dur = "S017", DUR["S017"]
    fondo = r(X0, -200, ANCHO, H + 400, "#1a0a20") + atm.brillo(uid + "r", 800, 500, 520, 640, "#e03040", 0.75, parpadeo=2.4)
    for i in range(5):
        x, y = 40 + (i % 2) * 90, 330 + i * 130
        fondo += r(x, y, 220, 90, "#0c2a30", 7, 8) + p_(f"M {x + 18} {y + 60} l 40 -28 l 30 18 l 50 -36 l 60 40", borde=6, color="#4affa8")
    fondo += p_("M 660 -100 L 700 340 L 640 420 L 720 640 M 900 -100 L 860 260 L 940 380", borde=8, color="#ff6a5a", op=0.6)
    loco = replace(cara.EXPRESIONES["dolor"], parpado=0.1, parpado_inf=0.2, pupila=0.6, ceja_int=-14, ceja_ext=10, lagrima=1)
    roto = replace(loco, parpado=0.45, parpado_ang=-0.35, boca_abajo=26, boca_arriba=-10, ceja_int=-22, ceja_ext=14)
    a = Actor(GERALD, QUIETO.con(cabeza_baja=20, brazo_a=((6, 36), (-46, 62)), brazo_b=((6, 36), (-46, 62)), mano_a="puno", mano_b="puno"),
              Vista(giro=12), "tristeza", (0.1, 0.8), luz=1, borde="#ff5a5a", parpadeos=(0.5,),
              claves=[(0.5, {}), (1.1, {"expresion": loco, "mirada": (0, 0), "pose": QUIETO.con(cabeza_baja=2, cabeza_ladeo=-8, brazo_a=((6, 36), (-46, 62)), brazo_b=((6, 36), (-46, 62)), mano_a="puno", mano_b="puno")}),
                      (1.9, {}), (2.3, {"expresion": roto, "pose": QUIETO.con(cabeza_baja=10, cabeza_ladeo=6, brazo_a=((6, 36), (-46, 62)), brazo_b=((6, 36), (-46, 62)), mano_a="puno", mano_b="puno")})])
    enc = cabeza_en(a, 512, 640, 1.65)
    tiembla = f'<g>{ciclo("translate", ["0 0", "5 -2", "-4 1", "0 0"], 0.24)}{suelto(uid, 0, a, enc, dur)}</g>'
    cuerpo = zoom(tiembla, 512, 640, [0, dur], [1.0, 1.1], dur, SUAVE)
    dedos = "".join(escribir([manos.mano("puno", (0, 0), 0, e, 2.3, GERALD.piel, 3.6, oscuro(GERALD.piel, 0.2))]) for e in (1,))
    foto = (en(512, 1100, foto_maria(uid), 1.05, -5) + en(330, 1150, dedos, 1, -8)
            + en(694, 1150, f'<g transform="scale(-1 1)">{dedos}</g>', 1, 8))
    sube = anim("translate", [0, 0.6], ["0 120", "0 0"], dur, foto)
    return Plano(uid, dur, esc.Capas(fondo), actores=[(cuerpo, None)], delante=sube,
                 atmosfera=atm.polvo(17, 30, "#ff8a7a", 200, 1400, 0.8), vineta=0.75, t_foto=2.6)


def S018():
    """Gran general: la colonia en llamas se precipita hacia la Tierra, con cuenta atrás."""
    uid, dur = "S018", DUR["S018"]
    fondo = espacio(uid, 41, "#0a0620", "#2a0c30", "#c83a3a") + tierra(uid + "t", 190, 1420, 640, "#62c8ff")
    cola = (p_("M -150 -130 C 100 -420 420 -520 720 -640 C 520 -380 420 -170 150 130 Z", "#ff7a2a", op=0.75)
            + p_("M -90 -90 C 80 -270 280 -360 480 -450 C 350 -260 270 -110 90 90 Z", "#ffd45a", op=0.85))
    nave = (f'<g>{ciclo("scale", ["1 1", "1.06 0.97", "1 1"], 0.3)}{cola}</g>' + atm.brillo(uid + "h", 0, 0, 380, 380, "#ff5a2a", 0.85)
            + ark(0, 0, 0.66, True))
    cae = anim("translate", [0, dur], ["660 540", "480 820"], dur, f'<g>{ciclo("translate", ["0 0", "7 -5", "-5 4", "0 0"], 0.22)}{nave}</g>', ARRANCA)
    cuenta = r(122, 290, 420, 130, "#1c0810", 10, 20)
    for i, txt in enumerate(("00:27", "00:26", "00:25", "00:24")):
        vis = ";".join("1" if j == i else "0" for j in range(4))
        cuenta += (f'<text x="332" y="386" text-anchor="middle" font-family="Arial Black, Arial" font-size="92" fill="#ff5a4a" opacity="{1 if i == 0 else 0}">{txt}'
                   f'<animate attributeName="opacity" dur="{f(dur)}s" calcMode="discrete" fill="freeze" keyTimes="0;0.25;0.5;0.75" values="{vis}"/></text>')
    return Plano(uid, dur, esc.Capas(fondo), detras=cae + aparece(cuenta, 0.2), atmosfera=atm.polvo(18, 40, "#ffb060", 100, 1400, 0.9),
                 vineta=0.6, t_foto=2.3)


def S019():
    """Sobre el hombro de Shadow: Amy le suplica una oportunidad."""
    uid, dur = "S019", DUR["S019"]
    cap = colonia(uid, 930, True)
    junta = dict(brazo_a=((22, 48), (-26, 106)), brazo_b=((22, 48), (-26, 106)), mano_a="puno", mano_b="puno")
    pide = replace(cara.EXPRESIONES["tristeza"], parpado=0.08, pupila=0.95, boca_ancho=26)
    habla = replace(pide, boca_arriba=-8, boca_abajo=20, dientes=0.7)
    a = Actor(AMY, QUIETO.con(cabeza_ladeo=-6, **junta), Vista(giro=26), pide, (0.7, -0.1), luz=1, borde="#ffb0d0",
              claves=[(0.3, {"expresion": habla}), (0.7, {"expresion": pide, "pose": QUIETO.con(cabeza_ladeo=10, torso=8, **junta)}),
                      (1.1, {"expresion": habla}), (1.5, {"expresion": pide, "pose": QUIETO.con(cabeza_ladeo=6, torso=10, **junta)})])
    s = Actor(SHADOW, POSES["decidido"], Vista(giro=-128), "neutral", parpadeos=(), luz=1, borde="#ff7a6a", penumbra=0.14,
              claves=[(1.3, {}), (2.0, {"pose": POSES["decidido"].con(cabeza_giro=-10, cabeza_baja=10)})])
    amy = anim("translate", [0, 0.5], ["-60 0", "0 0"], dur, suelto(uid, 0, a, cabeza_en(a, 405, 690, 1.22), dur))
    return Plano(uid, dur, cap, detras=sombra(400, 1250, 170), actores=[(amy, None), (s, cabeza_en(s, 770, 830, 1.5))],
                 atmosfera=atm.polvo(19, 30, "#ffc0d8", 200, 1300, 0.8), rotulos=[rotulo("AMY", 320, 96, caja="#e8589a", t=0.4)],
                 vineta=0.65, t_foto=1.9)


def S020():
    """Primerísimo: los ojos de Shadow se abren al recordar; el recuerdo de María aparece."""
    uid, dur = "S020", DUR["S020"]
    antes = r(X0, -200, ANCHO, H + 400, "#2a1430") + atm.brillo(uid + "a", 512, 1000, 620, 640, "#e04050", 0.55)
    luego = r(X0, -200, ANCHO, H + 400, "#e8a860") + rayos(512, 480, "#fff4c8", 0.4, 16, dur, 30) + atm.brillo(uid + "b", 512, 520, 640, 640, "#fffbe8", 0.95)
    fondo = antes + aparece(luego, 0.9, 1.0)
    cerr = replace(cara.EXPRESIONES["determinacion"], parpado=0.96)
    asom = replace(cara.EXPRESIONES["sorpresa"], lagrima=1, boca_ancho=20, boca_abajo=16, boca_arriba=-8)
    a = Actor(SHADOW, QUIETO.con(cabeza_baja=16), Vista(giro=8), "determinacion", (0, 0), luz=1, borde="#ffd890", parpadeos=(),
              claves=[(0.3, {"expresion": cerr}), (0.9, {}), (1.4, {"expresion": asom, "mirada": (0, -0.7), "pose": QUIETO.con(cabeza_baja=-4)}),
                      (2.4, {}), (2.9, {"expresion": "tristeza", "mirada": (0, -0.5), "pose": QUIETO.con(cabeza_baja=2, cabeza_ladeo=-7)})])
    enc = cabeza_en(a, 505, 1010, 2.1)
    cuerpo = zoom(suelto(uid, 0, a, enc, dur), 505, 1010, [0, dur], [1.0, 1.06], dur, SUAVE)
    m = Actor(MARIA, QUIETO, Vista(giro=-8), "feliz", parpadeos=(), claves=[(1.6, {}), (2.2, {"pose": QUIETO.con(cabeza_ladeo=10)})])
    burbuja_in = r(280, 200, 470, 470, "#bfe0f8") + atm.brillo(uid + "c", 512, 420, 260, 260, "#ffffff", 0.9) + suelto(uid, 1, m, cabeza_en(m, 512, 460, 0.82), dur)
    burbuja = (f'<clipPath id="{uid}bu"><ellipse cx="512" cy="420" rx="210" ry="200"/></clipPath><g clip-path="url(#{uid}bu)">{burbuja_in}</g>'
               f'<ellipse cx="512" cy="420" rx="210" ry="200" fill="none" stroke="{TINTA}" stroke-width="26"/>'
               f'<ellipse cx="512" cy="420" rx="210" ry="200" fill="none" stroke="#fff6d8" stroke-width="12"/>')
    memoria = aparece(zoom(burbuja, 512, 420, [0, 1.0, 1.6], [0.5, 0.5, 1.0], dur), 1.0, 0.5)
    return Plano(uid, dur, esc.Capas(fondo), actores=[(cuerpo, None)], delante=memoria + aparece(chispas(20, 512, 420, 330, 260, 14), 1.2),
                 atmosfera=atm.polvo(20, 34, "#fff0c0", 200, 1400, 0.9), vineta=0.55, t_foto=2.3)


def S021():
    """El deseo de María (recuerdo cálido); después Shadow y Sonic, codo con codo."""
    uid, dur = "S021", DUR["S021"]
    t = 3.0
    calido = (grad(f"{uid}ca", [(0, "#ffb870"), (1, "#ffe8c0")]) + r(X0, -200, ANCHO, H + 400, f"url(#{uid}ca)")
              + rayos(512, 700, "#ffffff", 0.3, 18, dur, 30) + atm.brillo(uid + "b", 512, 700, 620, 700, "#fffbe8", 0.95))
    pide = replace(cara.EXPRESIONES["feliz"], lagrima=1, parpado=0.16, parpado_inf=0.25, boca_ancho=34, boca_abajo=14)
    habla = replace(pide, boca_abajo=30)
    m = Actor(MARIA, QUIETO.con(cabeza_ladeo=4, brazo_a=((20, 44), (-76, 96)), brazo_b=((20, 44), (-76, 96)), mano_a="abierta", mano_b="abierta"),
              Vista(giro=8), pide, (0, 0), luz=1, borde="#ffffff", parpadeos=(2.2,),
              claves=[(0.3, {"expresion": habla}), (0.6, {"expresion": pide}), (0.9, {"expresion": habla}),
                      (1.2, {"expresion": pide, "pose": QUIETO.con(cabeza_ladeo=10, brazo_a=((20, 44), (-76, 96)), brazo_b=((20, 44), (-76, 96)), mano_a="abierta", mano_b="abierta")}),
                      (1.6, {"expresion": habla}), (2.0, {"expresion": pide})])
    uno = calido + zoom(suelto(uid, 0, m, cabeza_en(m, 512, 660, 1.6), dur), 512, 660, [0, t], [1.0, 1.1], dur, SUAVE) + chispas(21, 512, 700, 420, 520, 14, "#ffffff")
    azul = espacio(uid, 51) + ventanal(uid + "w", 512, 640, 400, 380, 9)
    azul += r(X0, 1060, ANCHO, H, "#2a2c48", 8)
    s = Actor(SHADOW, QUIETO, Vista(giro=24, picado=-6), "determinacion", (0.6, 0), luz=1, borde="#8ad8ff",
              claves=[(t + 0.2, {}), (t + 0.8, {"pose": QUIETO.con(brazo_b=((52, 30), (40, 80)), mano_b="puno", cabeza_baja=6)})])
    so = Actor(SONIC, QUIETO, Vista(giro=-24, picado=-6), replace(cara.EXPRESIONES["feliz"], comisura_a=-4, comisura_b=-16, boca_abajo=14, ceja_int=8), (-0.6, 0), luz=-1, borde="#ffe08a", fase=0.8,
               claves=[(t + 0.2, {}), (t + 0.8, {"pose": QUIETO.con(brazo_a=((52, 30), (40, 80)), mano_a="puno", cabeza_ladeo=-7)})])
    dos = (azul + sombra(300, 1245, 160) + sombra(725, 1245, 160)
           + anim("translate", [0, t, t + 0.45], ["-220 0", "-220 0", "0 0"], dur, suelto(uid, 1, s, Encuadre(300, 1245, 1.03), dur))
           + anim("translate", [0, t, t + 0.45], ["220 0", "220 0", "0 0"], dur, suelto(uid, 2, so, Encuadre(725, 1245, 1.03), dur))
           + aparece(atm.brillo(uid + "p", 512, 850, 130, 130, "#ffffff", 0.9) + chispas(22, 512, 850, 80, 90, 8), t + 0.8))
    todo = se_va(uno, t, 0.35) + aparece(dos, t, 0.35)
    return Plano(uid, dur, esc.Capas(""), delante=todo + destello(t - 0.1, "#ffffff", 0.7, 0.45), atmosfera=atm.polvo(21, 30, "#fff0c0", 200, 1300, 0.9),
                 vineta=0.5, t_foto=2.4)


def S022():
    """Gran general: los dos dorados empujan la colonia lejos de la Tierra; la pregunta."""
    uid, dur = "S022", DUR["S022"]
    fondo = espacio(uid, 61, "#06081e", "#1a1858", "#4a6ae0") + tierra(uid + "t", 512, 1760, 820, "#7ae0ff")
    lejos = anim("translate", [0, 0.3, 3.2], ["512 690", "512 690", "512 500"], dur,
                 zoom(ark(0, 0, 0.74, True), 0, 0, [0, 0.3, 3.2], [1.0, 1.0, 0.72], dur, SUAVE), SUAVE)
    vuela = Pose(brazo_a=((136, 28), (164, 24)), brazo_b=((136, 28), (164, 24)), mano_a="abierta", mano_b="abierta",
                 pierna_a=((10, -10), (6, -34)), pierna_b=((8, 6), (6, -4)), cabeza_baja=-8)
    s = Actor(SUPER_SHADOW, vuela.espejo(), Vista(giro=24), "furia", (0.4, -0.5), luz=1, borde="#fff6b0",
              claves=[(1.8, {}), (2.4, {"expresion": "determinacion", "pose": vuela.espejo().con(cabeza_baja=2)})])
    so = Actor(SUPER_SONIC, vuela, Vista(giro=-24), "furia", (-0.4, -0.5), luz=-1, borde="#fff6b0", fase=0.7,
               claves=[(1.8, {}), (2.4, {"expresion": "feliz", "pose": vuela.con(cabeza_baja=2)})])

    def heroe(i, actor, x0, x1, giro):
        cuerpo = suelto(uid, i, actor, Encuadre(0, 260, 0.84), dur)
        estela = (p_("M -70 90 Q -20 420 0 620 Q 20 420 70 90 Z", "#ffd23a", op=0.55) + p_("M -34 90 Q -10 330 0 450 Q 10 330 34 90 Z", "#fff8d0", op=0.8))
        todo = f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 1.3, i * 0.6)}{estela}{aura(uid + str(i), 0, -20, 180, 290)}{cuerpo}</g>'
        return anim("translate", [0, 0.9, dur], [f"{x0} 1500", f"{x1} 960", f"{x1 + giro} 925"], dur, todo, LLEGA)

    heroes = heroe(0, s, 220, 300, 6) + heroe(1, so, 800, 724, -6)
    onda = (f'<circle cx="512" cy="780" r="60" fill="none" stroke="#fff6b0" stroke-width="18" opacity="0">'
            f'<animate attributeName="r" begin="1.2s" dur="0.9s" values="60;720" fill="freeze"/>'
            f'<animate attributeName="opacity" begin="1.2s" dur="0.9s" values="1;0" fill="freeze"/></circle>')
    return Plano(uid, dur, esc.Capas(fondo), detras=lejos + onda + heroes,
                 delante=destello(1.15, "#fff6c0", 0.6, 0.5) + chispas(22, 512, 850, 440, 420, 20, "#fff6b0"),
                 atmosfera=atm.polvo(22, 40, "#ffe890", 100, 1400, 0.9), rotulos=[rotulo("¿Y TÚ?", 300, 104, caja="#f0c23b", t=2.9)],
                 vineta=0.5, t_foto=3.8)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 23)}


# ================================================================ hojas de reparto

HOJAS = ("shadow", "sonic", "amy", "maria", "gerald", "eggman")


def hoja_personaje(nombre):
    p, giro, expr, pose, s = {
        "shadow": (SHADOW, 10, "determinacion", POSES["decidido"], 1.3),
        "sonic": (SONIC, -10, replace(cara.EXPRESIONES["feliz"], comisura_a=-4, comisura_b=-16, ceja_int=8),
                  QUIETO.con(brazo_b=((52, 30), (150, 20)), mano_b="senala"), 1.3),
        "amy": (AMY, 10, "feliz", QUIETO.con(brazo_a=((40, 0), (-40, 30)), mano_a="puno"), 1.3),
        "maria": (MARIA, 8, "feliz", QUIETO.con(cabeza_ladeo=5), 1.28),
        "gerald": (GERALD, 8, "neutral", QUIETO, 1.28),
        "eggman": (EGGMAN, 8, "feliz", POSES["decidido"], 1.2),
    }[nombre]
    fondo = "#f1e8d8"
    cuerpo = sombra(512, 1290, 230, 0.2) + figura(p, pose, 512, 1280, s, "h" + nombre, giro, expr)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{fondo}"/>{cuerpo}</svg>')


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
            print(k, "ok", svg.stat().st_size // 1024, "KB", flush=True)
        for k in hojas:
            tmp = SALIDA / f"_{k}.svg"
            tmp.write_text(hoja_personaje(k), encoding="utf-8")
            render.png(nav, tmp, SALIDA / f"{k}.png", 1.0)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=6, ancho=360)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
