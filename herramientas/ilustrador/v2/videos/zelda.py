"""
«Zelda Ocarina of Time: la historia de Link»: 22 planos verticales y las hojas de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/zelda.py                # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/zelda.py S003 navi      # algo suelto

Salida: data/ilustraciones/zelda_ocarina_of_time_la_historia_de_link/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.
Es fan-art con el cartoon del canal: ni logos ni material del juego.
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
from v2.base import (N, G, T, H, W, TINTA, f, oscuro, claro, mezcla, capsula, escribir, transforma,  # noqa: E402
                     ciclo, lerp, union, LLEGA, SUAVE)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "zelda_ocarina_of_time_la_historia_de_link"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2026-12-31" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, ANCHO = esc.X0, esc.X1 - esc.X0
ORO = "#f2c440"
VERDE = "#2f9145"
ACERO = "#c4ccdc"
CUERO = "#7a4a28"
MORADO = "#4a4aa8"
ROJO = "#c8323a"
ROSA = "#ef8fb4"
AZUL_NAVI = "#8fe4ff"


# ================================================================ reparto

LINK_N = Personaje("link", piel="#f3c6a0", pelo=("link", "#f2cd58"), ojos="#2f7fc4", superior="tunica_link",
                   color=VERDE, interior="#f4ecd4", pantalon="#f0c39c", zapatos="#7a4a28",
                   mandibula="redonda", corpulencia=0.94, accesorios=("nino", "punta", "gorro_link", "equipo"))
LINK_A = LINK_N.con(piel="#e9b68e", mandibula="fina", corpulencia=1.08, color="#287a3b", pantalon="#e6dcc2",
                    accesorios=("adulto", "punta", "gorro_link", "equipo"))
ZELDA_N = Personaje("zelda", piel="#f7d2b4", pelo=("zelda_n", "#f4d46a"), ojos="#3f86c8", superior="vestido_n",
                    color=ROSA, interior="#fbf6ee", pantalon="#f4ece4", zapatos="#c45a86",
                    mandibula="redonda", corpulencia=0.86, accesorios=("nino", "punta", "tocado"))
ZELDA_A = ZELDA_N.con(pelo=("zelda_a", "#f2cc5c"), mandibula="fina", color="#e77fae",
                      accesorios=("adulto", "punta", "tiara"))
SHEIK = Personaje("sheik", piel="#e5b690", pelo=("sheik", "#f0ce66"), ojos="#e0222c", superior="shinobi",
                  color="#2e4f9e", interior="#eef0f4", pantalon="#26417f", zapatos="#1c2a55",
                  mandibula="fina", corpulencia=0.94, accesorios=("punta", "turbante", "bufanda"))
GANON = Personaje("ganondorf", piel="#8d9a5e", pelo=("gano", "#e2381c"), ojos="#e8b018", superior="armadura_g",
                  color="#2b2836", interior="#5a2430", pantalon="#211e2b", zapatos="#141219",
                  mandibula="cuadrada", corpulencia=1.55, accesorios=("punta", "nariz", "gema", "capa"))
KOKIRI = [Personaje(f"kokiri{i}", piel=piel, pelo=(pelo, color), ojos=ojos, superior="tunica_link", color=ropa,
                    interior="#f4ecd4", pantalon="#eec09a", zapatos="#6a4526", mandibula="redonda",
                    corpulencia=0.9, accesorios=("nino", "punta") + extra)
          for i, (piel, pelo, color, ojos, ropa, extra) in enumerate((
              ("#f2c8a4", "melena", "#4fae4a", "#2f6a3a", "#3f9a52", ("diadema",)),
              ("#e9b48c", "puntas", "#c8602a", "#4a3326", "#4c8a34", ())  ,
              ("#f6d0b0", "rizos", "#7a4a26", "#3a5a7a", "#2f7d5a", ())))]


# ================================================================ rasgos y ropa propios

_accesorios_base = cara._accesorios
_pelo_delante_base = cara.pelo_delante
_pelo_detras_base = cara.pelo_detras
_cabeza_base = cara.cabeza
_torso_base = rig._torso
_brazo_base = rig._brazo
_pierna_base = rig._pierna
_figura_base = rig.figura


def _cam(d, color, o, borde=1.0, op=1):
    return N("path", d=d, fill=color, stroke=TINTA if borde else "none", stroke_width=o * borde,
             stroke_linejoin="round", stroke_linecap="round", opacity=op)


def _lin(d, color, ancho, op=1):
    return N("path", d=d, fill="none", stroke=color, stroke_width=ancho, stroke_linecap="round",
             stroke_linejoin="round", opacity=op)


def _escala_cabeza(p):
    return 1.17 if "nino" in p.accesorios else 0.95 if "adulto" in p.accesorios else 1.0


def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    k = _escala_cabeza(p)
    return T("scale", f(k), _cabeza_base(p, psi, expr, mirada, uid, o / k, luz, parpadeo, baja, psi_ref))


def pelo_detras(p, psi):
    s = math.sin(psi)
    estilo, color = p.pelo
    k = _escala_cabeza(p)
    if estilo == "zelda_a":
        d = (f"M {f(-96)} -60 C {f(-130 - 20 * s)} 20 {f(-110 - 30 * s)} 130 {f(-158 - 30 * s)} 236 "
             f"Q {f(-60 - 40 * s)} 214 {f(-20 - 40 * s)} 250 Q {f(40 - 40 * s)} 212 {f(150 - 30 * s)} 232 "
             f"C {f(106 - 30 * s)} 130 {f(132 - 20 * s)} 20 96 -60 Z")
        hijos = [_cam(d, oscuro(color, 0.12), 7)]
    elif estilo == "sheik":
        hijos = [_cam(f"M {f(-70 - 40 * s)} 20 Q {f(-120 - 60 * s)} 90 {f(-84 - 70 * s)} 150 Q {f(-60 - 40 * s)} 100 {f(-30 - 30 * s)} 80 Z",
                      color, 7)]
    elif estilo == "zelda_n":
        hijos = [_cam(f"M -92 -40 C {f(-124 - 14 * s)} 40 {f(-118 - 14 * s)} 90 {f(-96 - 14 * s)} 104 L {f(96 - 14 * s)} 104 "
                      f"C {f(118 - 14 * s)} 90 {f(124 - 14 * s)} 40 92 -40 Z", oscuro(color, 0.14), 7)]
    else:
        hijos = [_pelo_detras_base(p, psi)]
    return T("scale", f(k), *hijos)


def pelo_delante(p, psi, o):
    estilo, color = p.pelo
    s = math.sin(psi)
    cx = 70 * s
    luz = claro(color, 0.35)
    if estilo == "link":
        casco = (f"M -103 4 C -122 -80 -70 -122 0 -122 C 70 -122 122 -80 103 4 L {f(86 + 8 * s)} -18 "
                 f"C 90 -40 80 -50 {f(62 + cx)} -50 L {f(34 + cx)} -22 L {f(22 + cx)} -54 L {f(-12 + cx)} -18 "
                 f"L {f(-18 + cx)} -52 L {f(-58 + cx)} -26 C {f(-70 + cx)} -54 -92 -40 {f(-86 + 8 * s)} -18 Z")
        patillas = []
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 1.02, psi, 98)
            patillas.append(_cam(f"M {f(x - 12 * lado)} -40 Q {f(x + 8 * lado)} 6 {f(x - 4 * lado)} 62 "
                                 f"Q {f(x - 18 * lado)} 26 {f(x - 26 * lado)} -34 Z", color, o, 0.8, vis))
        # de espaldas el casco no basta: la melena tapa la nuca entera
        detras = 1 if math.cos(psi) < -0.1 else 0
        nuca = ("M -104 14 C -126 -80 -70 -124 0 -124 C 70 -124 126 -80 104 14 C 102 52 82 76 58 90 L 40 72 "
                "L 20 100 L 0 76 L -22 100 L -40 72 L -60 90 C -84 76 -102 52 -104 14 Z")
        return G(*patillas, _cam(casco, color, o), _lin(f"M {f(-60 + cx)} -74 Q {f(-28 + cx)} -86 {f(2 + cx)} -74", luz, o * 0.8, 0.8),
                 _cam(nuca, color, o, 1, detras), _lin("M -46 -30 Q -52 20 -32 62 M 4 -36 Q 0 24 8 60 M 50 -28 Q 56 18 40 58",
                                                       oscuro(color, 0.25), o * 0.8, detras))
    if estilo == "zelda_n":
        d = (f"M -96 -36 C -96 -110 96 -110 96 -36 Q {f(60 + cx)} -50 {f(30 + cx)} -40 L {f(22 + cx)} -58 "
             f"Q {f(-20 + cx)} -36 {f(-64 + cx)} -44 Q -84 -40 -96 -36 Z")
        lados = []
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 1.05, psi, 98)
            lados.append(_cam(f"M {f(x - 10 * lado)} -40 Q {f(x + 12 * lado)} 30 {f(x)} 88 Q {f(x - 22 * lado)} 40 {f(x - 24 * lado)} -30 Z",
                              color, o, 0.8, vis))
        return G(*lados, _cam(d, color, o))
    if estilo == "zelda_a":
        d = (f"M -106 40 C -128 -80 -70 -126 0 -126 C 70 -126 128 -80 106 40 C 96 0 90 -30 {f(72 + cx)} -52 "
             f"Q {f(34 + cx)} -52 {f(8 + cx)} -86 Q {f(-18 + cx)} -48 {f(-72 + cx)} -50 C -90 -30 -96 0 -106 40 Z")
        return G(_cam(d, color, o), _lin(f"M {f(-70 + cx)} -86 Q {f(-36 + cx)} -106 {f(-4 + cx)} -100", luz, o * 0.9, 0.8))
    if estilo == "sheik":
        ojo, k, vis = cara._proy(-0.43, psi)
        mechon = (f"M {f(-20 + cx)} -78 C {f(-80 + cx)} -70 -108 -30 -102 46 C {f(ojo - 20)} 40 {f(ojo + 6)} 22 {f(ojo + 22 * k)} -8 "
                  f"Q {f(ojo + 30 * k)} -44 {f(20 + cx)} -72 Z")
        return G(_cam(mechon, color, o), _lin(f"M {f(-30 + cx)} -62 Q {f(ojo - 16)} -30 {f(ojo - 26)} 16", oscuro(color, 0.25), o * 0.7))
    if estilo == "gano":
        d = (f"M -100 -14 C -118 -60 -112 -84 -124 -112 Q -94 -104 -82 -116 Q -92 -150 -86 -178 Q -56 -152 -40 -148 "
             f"Q -34 -186 -4 -214 Q 4 -170 30 -154 Q 56 -184 92 -190 Q 76 -150 88 -122 Q 108 -122 128 -130 "
             f"Q 108 -94 116 -70 Q 114 -40 100 -14 C 96 -60 {f(64 + cx)} -74 {f(36 + cx)} -74 L {f(cx)} -52 "
             f"L {f(-36 + cx)} -74 C {f(-64 + cx)} -74 -96 -60 -100 -14 Z")
        brasa = f"M -60 -112 Q -44 -136 -48 -154 M -4 -120 Q 14 -148 6 -176 M 52 -116 Q 60 -146 76 -160"
        return G(_cam(d, color, o), _lin(brasa, "#ff9a2e", o * 1.6))
    return _pelo_delante_base(p, psi, o)


def _accesorios(p, psi, o):
    ac = p.accesorios
    s, c = math.sin(psi), math.cos(psi)
    cx = 80 * s
    frente = 1 if c > -0.1 else 0
    extra = [_accesorios_base(p, psi, o)]
    if "punta" in ac:
        for lado in (-1, 1):
            a = lado * math.pi / 2 + psi
            x = 101 * math.sin(a) * (0.99 if abs(s) < 0.5 else 0.35) - 28 * s
            hacia = (1 if x > 0 else -1) if abs(s) < 0.5 else (-1 if s > 0 else 1)
            vis = 1 if math.cos(a) > -0.45 else 0
            extra.append(_cam(f"M {f(x - 6 * hacia)} -10 Q {f(x + 26 * hacia)} -18 {f(x + 56 * hacia)} -44 "
                              f"Q {f(x + 40 * hacia)} 8 {f(x + 12 * hacia)} 26 Q {f(x)} 34 {f(x - 6 * hacia)} 24 Z", p.piel, o, 1, vis))
            extra.append(_lin(f"M {f(x + 4 * hacia)} 10 Q {f(x + 20 * hacia)} -6 {f(x + 36 * hacia)} -22",
                              oscuro(p.piel, 0.35), o * 0.7, vis))
    if "gorro_link" in ac:
        lado = -1 if s >= -0.05 else 1
        cola = (f"M {f(lado * 30)} -140 C {f(lado * 130)} -176 {f(lado * 178)} -104 {f(lado * 172)} -20 "
                f"C {f(lado * 168)} 36 {f(lado * 188)} 72 {f(lado * 196)} 108 C {f(lado * 140)} 76 {f(lado * 116)} 20 "
                f"{f(lado * 118)} -34 C {f(lado * 114)} -70 {f(lado * 100)} -74 {f(lado * 86)} -70 Z")
        nodo_cola = _cam(cola, p.color, o)
        nodo_cola.extra = ('<animateTransform attributeName="transform" type="rotate" dur="2.2s" repeatCount="indefinite" '
                           'calcMode="spline" keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" '
                           f'values="0 0 -110;{-6 * lado} 0 -110;0 0 -110"/>')
        domo = (f"M -108 -52 C -106 -142 -40 -168 {f(10 * s)} -164 C 60 -160 108 -124 108 -52 "
                f"Q {f(cx * 0.6)} -102 -108 -52 Z")
        extra += [nodo_cola, _cam(domo, p.color, o),
                  _lin(f"M -100 -60 Q {f(cx * 0.6)} -108 100 -60", oscuro(p.color, 0.3), o * 1.2),
                  _lin(f"M {f(-44 + 20 * s)} -142 Q {f(10 * s)} -154 {f(36 + 20 * s)} -142", claro(p.color, 0.3), o, 0.8)]
    if "tocado" in ac:
        domo = (f"M -112 8 C -132 -90 -72 -150 {f(8 * s)} -152 C 72 -150 132 -90 112 8 L 90 -6 "
                f"C 100 -60 {f(56 + cx * 0.6)} -84 {f(cx * 0.6)} -82 C {f(-56 + cx * 0.6)} -84 -100 -60 -90 -6 Z")
        banda = f"M -96 -58 Q {f(cx * 0.7)} -112 96 -58"
        extra += [_cam(domo, "#fbf6ee", o), _lin(f"M -82 -108 Q {f(10 * s)} -150 82 -108", ROSA, o * 2.6),
                  _lin(banda, TINTA, o * 3.0), _lin(banda, ORO, o * 1.9),
                  N("ellipse", cx=cx * 0.7, cy=-88, rx=11, ry=14, fill="#3f86c8", stroke=TINTA, stroke_width=o * 0.6, opacity=frente)]
    if "tiara" in ac:
        d = (f"M -74 -82 L -52 -104 L {f(-24 + cx * 0.4)} -96 L {f(cx * 0.6)} -132 L {f(24 + cx * 0.4)} -96 L 52 -104 L 74 -82 "
             f"Q {f(cx * 0.5)} -102 -74 -82 Z")
        extra += [_cam(d, ORO, o), N("circle", cx=cx * 0.6, cy=-106, r=9, fill="#3f86c8", stroke=TINTA, stroke_width=o * 0.6, opacity=frente)]
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 1.45, psi, 104)
            extra.append(N("circle", cx=x, cy=44, r=10, fill=ORO, stroke=TINTA, stroke_width=o * 0.6, opacity=vis))
    if "diadema" in ac:
        d = f"M -96 -62 Q {f(20 * s)} -108 96 -62"
        extra += [_lin(d, TINTA, o * 2.6), _lin(d, "#2c6a34", o * 1.6)]
    if "turbante" in ac:
        domo = (f"M -110 -34 C -126 -130 -60 -160 {f(10 * s)} -158 C 66 -160 126 -130 110 -34 "
                f"Q {f(cx * 0.6)} -94 -110 -34 Z")
        extra += [_cam(domo, "#eef0f4", o),
                  _lin(f"M -106 -74 Q {f(cx * 0.5)} -138 92 -104 M -86 -114 Q {f(cx * 0.3)} -134 60 -150 M -100 -48 Q {f(cx * 0.6)} -108 108 -56",
                       "#a9b0c4", o * 0.9)]
    if "bufanda" in ac:
        tela = (f"M -102 26 Q {f(cx * 0.7)} 38 102 26 C 108 90 76 136 {f(40 * s)} 140 C -76 136 -108 90 -102 26 Z")
        extra += [_cam(tela, "#eef0f4", o, 1, frente),
                  _lin(f"M -88 66 Q {f(cx * 0.6)} 90 90 58 M -64 104 Q {f(cx * 0.5)} 122 66 98", "#a9b0c4", o * 0.9, frente)]
    if "nariz" in ac:
        lado = 1 if s >= 0 else -1
        x = 82 * s
        d = (f"M {f(x - 6 * lado)} -20 C {f(x + 10 * s + 8 * lado)} 2 {f(x + 34 * s + 28 * lado)} 24 "
             f"{f(x + 34 * s + 20 * lado)} 38 C {f(x + 28 * s + 10 * lado)} 52 {f(x)} 48 {f(x - 20 * lado)} 40")
        extra += [_cam(d + " Z", p.piel, o, 0, frente), _lin(d, TINTA, o, frente)]
        extra.append(_lin(f"M {f(cx - 30)} 92 Q {f(cx)} 104 {f(cx + 30)} 92", oscuro(p.piel, 0.45), o, frente))
    if "gema" in ac:
        extra.append(_cam(f"M {f(cx)} -96 L {f(cx + 15)} -76 L {f(cx)} -56 L {f(cx - 15)} -76 Z", "#ffcf3a", o, 0.9, frente))
    return G(*extra)


def _falda(esq, color, hasta, ancho, o, ribete, y_extra=0):
    """Faldón desde la cintura hasta las rodillas (1) o los tobillos (2)."""
    a, b = esq.xy(esq.piernas3["a"][0]), esq.xy(esq.piernas3["b"][0])
    fa, fb = esq.xy(esq.piernas3["a"][hasta]), esq.xy(esq.piernas3["b"][hasta])
    izq, der = sorted([(a, fa), (b, fb)], key=lambda t: t[0][0])
    y0 = min(a[1], b[1]) - 14
    y1 = max(fa[1], fb[1]) + y_extra
    x0, x1 = izq[0][0] - 28, der[0][0] + 28
    bx0, bx1 = min(izq[1][0], x0 + 10) - ancho, max(der[1][0], x1 - 10) + ancho
    mx = (x0 + x1) / 2
    d = (f"M {f(x0)} {f(y0)} L {f(x1)} {f(y0)} Q {f((x1 + bx1) / 2 + 8)} {f((y0 + y1) / 2)} {f(bx1)} {f(y1)} "
         f"Q {f(mx)} {f(y1 + 26)} {f(bx0)} {f(y1)} Q {f((x0 + bx0) / 2 - 8)} {f((y0 + y1) / 2)} {f(x0)} {f(y0)} Z")
    orla = f"M {f(bx0 + 4)} {f(y1 - 8)} Q {f(mx)} {f(y1 + 16)} {f(bx1 - 4)} {f(y1 - 8)}"
    pliegues = f"M {f(x0 + 26)} {f(y0 + 24)} L {f((bx0 + mx) / 2)} {f(y1 - 2)} M {f(x1 - 26)} {f(y0 + 24)} L {f((bx1 + mx) / 2)} {f(y1 - 2)}"
    return G(_cam(d, color, o, 1.2), _lin(pliegues, oscuro(color, 0.22), o * 1.2), _lin(orla, ribete, o * 2.0))


def _torso(esq, uid, o, luz):
    p = esq.p
    t = p.superior
    base = _torso_base(esq, uid, o, luz)
    if t == "tunica_link":
        cuello = rig._forma(esq, [(198, -0.62), (192, 0), (198, 0.62), (156, 0.02)], p.interior, o)
        correa = [rig._trazo(esq, [(186, 1.0), (116, 0.2), (30, -0.9)], TINTA, 26),
                  rig._trazo(esq, [(186, 1.0), (116, 0.2), (30, -0.9)], CUERO, 17)]
        cinto = [rig._trazo(esq, [(8, -1.55), (3, 0), (8, 1.55)], TINTA, 34),
                 rig._trazo(esq, [(8, -1.55), (3, 0), (8, 1.55)], CUERO, 24)]
        q, v = rig._punto_torso(esq, 3, 0, 1.08)
        hebilla = N("rect", x=q[0] - 19, y=q[1] - 17, width=38, height=34, rx=6, fill=ORO, stroke=TINTA, stroke_width=o, opacity=v)
        return G(_falda(esq, p.color, 1, 8, o, oscuro(p.color, 0.28), -26), base, cuello, *correa, *cinto, hebilla)
    if t == "vestido_n":
        delantal = rig._forma(esq, [(150, -0.3), (150, 0.3), (20, 0.5), (-20, 0.62), (-20, -0.62), (20, -0.5)], p.interior, o)
        q, v = rig._punto_torso(esq, 158, 0, 1.08)
        broche = N("circle", cx=q[0], cy=q[1], r=13, fill=ORO, stroke=TINTA, stroke_width=o, opacity=v)
        a = esq.xy(esq.piernas3["a"][2])
        b = esq.xy(esq.piernas3["b"][2])
        c = esq.xy(esq.pelvis)
        y1 = max(a[1], b[1]) - 14
        mandil = _cam(f"M {f(c[0] - 34)} {f(c[1])} L {f(c[0] + 34)} {f(c[1])} L {f(c[0] + 54)} {f(y1)} "
                      f"Q {f(c[0])} {f(y1 + 30)} {f(c[0] - 54)} {f(y1)} Z", ROSA if p.color != ROSA else "#f7b6cf", o, 0.9)
        return G(_falda(esq, p.interior, 2, 44, o, ROSA, -8), mandil, base, delantal, broche,
                 rig._trazo(esq, [(4, -1.55), (0, 0), (4, 1.55)], ORO, 14))
    if t == "shinobi":
        vendas = [rig._forma(esq, [(176, -0.5), (170, 0), (176, 0.5), (96, 0.75), (40, 0.3), (30, 0), (40, -0.3), (96, -0.75)],
                             p.interior, o)]
        for h in (150, 118, 86, 58):
            vendas.append(rig._trazo(esq, [(h + 8, -0.5), (h - 8, 0), (h + 8, 0.5)], "#a9b0c4", o * 1.1))
        q, v = rig._punto_torso(esq, 118, 0, 1.1)
        ojo = G(N("ellipse", cx=q[0], cy=q[1], rx=25, ry=15, fill="#fbf8f0", stroke=ROJO, stroke_width=o * 1.4),
                N("circle", cx=q[0], cy=q[1], r=8, fill=ROJO), opacity=v)
        cinto = [rig._trazo(esq, [(14, -1.55), (8, 0), (14, 1.55)], TINTA, 40),
                 rig._trazo(esq, [(14, -1.55), (8, 0), (14, 1.55)], p.interior, 30)]
        return G(base, *vendas, ojo, *cinto)
    if t == "armadura_g":
        peto = rig._forma(esq, [(190, -0.6), (178, 0), (190, 0.6), (168, 1.15), (92, 1.0), (30, 0.6), (14, 0),
                                (30, -0.6), (92, -1.0), (168, -1.15)], p.color, o * 1.5)
        oro = [rig._trazo(esq, [(184, -0.7), (110, -0.15), (96, 0), (110, 0.15), (184, 0.7)], ORO, 13),
               rig._trazo(esq, [(96, 0), (20, 0)], ORO, 9),
               rig._trazo(esq, [(60, -0.85), (44, 0), (60, 0.85)], "#6a627c", 10)]
        q, v = rig._punto_torso(esq, 130, 0, 1.12)
        joya = _cam(f"M {f(q[0])} {f(q[1] - 24)} L {f(q[0] + 19)} {f(q[1])} L {f(q[0])} {f(q[1] + 24)} L {f(q[0] - 19)} {f(q[1])} Z",
                    "#ffcf3a", o, 1, v)
        cinto = [rig._trazo(esq, [(12, -1.55), (6, 0), (12, 1.55)], TINTA, 40),
                 rig._trazo(esq, [(12, -1.55), (6, 0), (12, 1.55)], p.interior, 30)]
        return G(_falda(esq, p.interior, 1, 10, o, ORO, -6), base, peto, *oro, joya, *cinto)
    return base


def espada_local(o, maestra=True):
    """La espada con la empuñadura en el origen y la hoja hacia -y (≈ 250 de largo)."""
    alas = MORADO if maestra else "#8a5a30"
    return (p_("M -13 -34 L -13 -232 L 0 -262 L 13 -232 L 13 -34 Z", "#dfe6f4", o)
            + p_("M 0 -40 L 0 -230", borde=o * 0.8, color="#97a3c0")
            + p_("M -52 -52 Q -34 -18 0 -22 Q 34 -18 52 -52 Q 56 -20 24 -8 L -24 -8 Q -56 -20 -52 -52 Z", alas, o)
            + r(-9, -12, 18, 58, "#3c3c80" if maestra else CUERO, o, 6)
            + f'<circle cx="0" cy="-22" r="8" fill="{ORO}" stroke="{TINTA}" stroke-width="3"/>'
            + f'<circle cx="0" cy="54" r="11" fill="{alas}" stroke="{TINTA}" stroke-width="{f(o)}"/>')


def escudo(o, adulto=True):
    """Escudo centrado en el origen (≈ 150 x 180)."""
    d = "M -74 -84 Q 0 -104 74 -84 Q 82 14 0 96 Q -82 14 -74 -84 Z"
    if not adulto:
        return (p_(d, "#a8743e", o * 1.3) + p_("M -42 -72 L -40 34 M 0 -88 L 0 82 M 42 -72 L 40 34", borde=o * 0.8, color="#6e4522")
                + f'<circle cx="0" cy="-10" r="24" fill="#8a2f26" stroke="{TINTA}" stroke-width="{f(o)}"/>')
    return (p_(d, ACERO, o * 1.3) + p_("M -58 -70 Q 0 -86 58 -70 Q 62 10 0 74 Q -62 10 -58 -70 Z", "#2e55b0", o * 0.8)
            + p_("M 0 -48 L 30 2 L -30 2 Z", ORO, o * 0.7) + p_("M -34 26 Q 0 52 34 26 L 0 62 Z", ROJO, o * 0.7))


def _svg_nodo(svg):
    return N("g", None, extra=svg)


def _brazo(esq, n, o, luz):
    p = esq.p
    base = _brazo_base(esq, n, o, luz)
    t = p.superior
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    anc = 0.55 + 0.45 * p.corpulencia
    detras, despues = [], []

    def cap(a, ra, b, rb, color, borde=1.0):
        return N("path", d=capsula(a, ra, b, rb), fill=color, stroke=TINTA, stroke_width=o * borde)

    if t == "tunica_link" and "adulto" in p.accesorios:
        despues.append(cap(lerp(C, M, 0.3), 22 * anc, lerp(C, M, 0.92), 19 * anc, CUERO))
    elif t == "shinobi":
        despues.append(cap(lerp(C, M, 0.15), 21 * anc, lerp(C, M, 0.92), 18 * anc, p.interior))
        for u in (0.36, 0.6):
            q = lerp(C, M, u)
            despues.append(_lin(f"M {f(q[0] - 17)} {f(q[1] - 5)} L {f(q[0] + 17)} {f(q[1] + 5)}", "#a9b0c4", o))
    elif t == "armadura_g":
        a = lerp(H_, C, 0.02)
        despues.append(cap(a, 48 * anc, lerp(H_, C, 0.34), 32 * anc, p.color, 1.4))
        despues.append(_cam(f"M {f(a[0] - 40)} {f(a[1] - 24)} Q {f(a[0])} {f(a[1] - 66)} {f(a[0] + 40)} {f(a[1] - 24)}", "none", o, 0))
        despues.append(_lin(f"M {f(a[0] - 40)} {f(a[1] - 20)} Q {f(a[0])} {f(a[1] - 56)} {f(a[0] + 40)} {f(a[1] - 20)}", ORO, o * 2.2))
        despues.append(cap(lerp(C, M, 0.3), 24 * anc, lerp(C, M, 0.94), 20 * anc, "#4a4460"))
        despues.append(cap(lerp(C, M, 0.86), 22 * anc, lerp(C, M, 0.9), 22 * anc, ORO, 0.7))
    elif t in ("vestido_n",):
        despues.append(cap(lerp(H_, C, 0.0), 36 * anc, lerp(H_, C, 0.34), 27 * anc, p.color))
        despues.append(cap(lerp(C, M, 0.66), 23 * anc, lerp(C, M, 0.78), 23 * anc, ORO, 0.8))
    obj = esq.pose.objeto
    if n == "b" and obj.startswith("espada"):
        ang = math.degrees(math.atan2(M[1] - C[1], M[0] - C[0]))
        giro = {"espada_arriba": 14, "espada_alta": -4, "espada": ang + 90}[obj]
        d = math.radians(ang)
        q = (M[0] + math.cos(d) * 26, M[1] + math.sin(d) * 26)
        detras.append(T("translate", f"{f(q[0])} {f(q[1])}", T("rotate", f(giro), _svg_nodo(espada_local(o)))))
    return G(*detras, base, *despues)


def _pierna(esq, n, o, luz):
    p = esq.p
    base = _pierna_base(esq, n, o, luz)
    if p.superior not in ("tunica_link", "shinobi", "armadura_g"):
        return base
    c, rod, tob = (esq.proy(q) for q in esq.piernas3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    R_, Tb = (rod[0], rod[1]), (tob[0], tob[1])
    color = {"tunica_link": p.zapatos, "shinobi": p.interior, "armadura_g": "#3a3648"}[p.superior]
    bota = N("path", d=capsula(lerp(R_, Tb, 0.3), 27 * anc, Tb, 22 * anc), fill=color, stroke=TINTA, stroke_width=o)
    q = lerp(R_, Tb, 0.3)
    vuelta = _lin(f"M {f(q[0] - 25 * anc)} {f(q[1])} L {f(q[0] + 25 * anc)} {f(q[1])}",
                  ORO if p.superior == "armadura_g" else oscuro(color, 0.35), o * 2)
    return G(base, bota, vuelta)


def figura_rig(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    p = esq.p
    cuerpo = _figura_base(esq, expr, mirada, uid, o, luz, parpadeo, orden, respira, fase)
    espalda = math.cos(math.radians(esq.vista.giro + esq.pose.cabeza_giro * 0.3)) < -0.3
    c = esq.xy(esq._torso((0, 110, -46)))
    detras, delante = [], []
    if "capa" in p.accesorios:
        a, b = esq.xy(esq._torso((-118, 184, -30))), esq.xy(esq._torso((118, 184, -30)))
        x0, x1 = min(a[0], b[0]), max(a[0], b[0])
        y0 = min(a[1], b[1])
        d = (f"M {f(x0)} {f(y0)} Q {f((x0 + x1) / 2)} {f(y0 - 30)} {f(x1)} {f(y0)} C {f(x1 + 60)} {f(y0 + 180)} {f(x1 + 70)} -90 {f(x1 + 100)} -16 "
             f"L {f(x1 + 40)} -40 L {f(x1 - 10)} -8 L {f((x0 + x1) / 2)} -34 L {f(x0 + 10)} -8 L {f(x0 - 40)} -40 L {f(x0 - 100)} -16 "
             f"C {f(x0 - 70)} -90 {f(x0 - 60)} {f(y0 + 180)} {f(x0)} {f(y0)} Z")
        capa = _cam(d, "#8e1f2c", o, 1.3)
        (delante if espalda else detras).append(capa)
    if "equipo" in p.accesorios:
        adulto = "adulto" in p.accesorios
        lado = 1 if not espalda else -1
        hombro = esq.xy(esq._torso((52 * lado, 176, -40)))
        cad = esq.xy(esq._torso((-46 * lado, 20, -40)))
        ang = math.degrees(math.atan2(hombro[1] - cad[1], hombro[0] - cad[0]))
        vaina = G(N("path", d=capsula(cad, 14, hombro, 20), fill="#3c3c80" if adulto else CUERO, stroke=TINTA, stroke_width=o))
        pomo = (hombro[0] + math.cos(math.radians(ang)) * 62, hombro[1] + math.sin(math.radians(ang)) * 62)
        enmano = esq.pose.objeto.startswith("espada")
        empunadura = G(N("path", d=capsula(hombro, 9, pomo, 9), fill=MORADO if adulto else CUERO, stroke=TINTA, stroke_width=o),
                       N("path", d=capsula((hombro[0] - 26 * lado, hombro[1] - 18), 8, (hombro[0] + 22 * lado, hombro[1] + 22), 8),
                         fill=MORADO if adulto else "#8a5a30", stroke=TINTA, stroke_width=o),
                       N("circle", cx=pomo[0], cy=pomo[1], r=12, fill=ORO, stroke=TINTA, stroke_width=o),
                       opacity=0 if enmano else 1)
        escala = 0.98 if adulto else 0.82
        pos = c if espalda else (c[0] - 82, c[1] + 6)
        esc_n = T("translate", f"{f(pos[0])} {f(pos[1])}", T("scale", f(escala), _svg_nodo(escudo(o, adulto))))
        if espalda:
            delante += [vaina, empunadura, esc_n]
        else:
            detras += [vaina, empunadura, esc_n]
    if not detras and not delante:
        return cuerpo
    return G(G(*detras), cuerpo, G(*delante))


cara.cabeza = cabeza
cara._accesorios = _accesorios
cara.pelo_delante = pelo_delante
cara.pelo_detras = pelo_detras
rig._torso = _torso
rig._brazo = _brazo
rig._pierna = _pierna
rig.figura = figura_rig


# ================================================================ utilidades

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


def brota(svg, x, y, t, dur):
    """Entra creciendo y apareciendo alrededor de (x, y)."""
    return aparece(zoom(svg, x, y, [0, t, t + 0.3, t + 0.45], [0.2, 0.2, 1.15, 1], dur), t, 0.2)


def destello(t, color="#fff6d0", op=0.8, dur=0.45):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.25;1" values="0;{op};0"/></rect>')


def figura(p, pose, x, y, s, uid, giro=0, expr="neutral", luz=-1, mirada=(0, 0), respira=True):
    """Un personaje sin gesto (figurantes y hojas de reparto)."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    arbol = rig.figura(e, expr, mirada, uid, o, luz, None, None, respira)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{escribir([arbol])}</g>'


def silueta(svg, uid, color="#2a1422", op=1.0, mezcla_=1.0):
    rgb = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    k = 1 - mezcla_
    m = " ".join(f"{k if j == 0 else 0} {k if j == 1 else 0} {k if j == 2 else 0} 0 {v * mezcla_:.3f}"
                 for j, v in enumerate(rgb)) + " 0 0 0 1 0"
    return (f'<filter id="{uid}sil" filterUnits="userSpaceOnUse" x="-600" y="-900" width="2300" height="2700" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter>'
            f'<g opacity="{op}"><g filter="url(#{uid}sil)">{svg}</g></g>')


def actor_suelto(uid, i, actor, enc, dur):
    return Plano(uid, dur)._actor(i, actor, enc)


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


def trifuerza(x, y, s, uid, dur, t=0.0, brillo_=True):
    """Tres triángulos dorados que se juntan."""
    out = atm.brillo(uid + "tf", x, y, 330 * s, 320 * s, "#ffdf6a", 0.85) if brillo_ else ""
    for (dx, dy, ex, ey) in ((0, -86, 0, -90), (-100, 86, -90, 60), (100, 86, 90, 60)):
        tri = (p_("M 0 -86 L 100 86 L -100 86 Z", ORO, 9) + p_("M 0 -56 L 30 -2 L -30 48 L -68 70 Z", "#ffe58a", 0)
               + p_("M 0 -86 L 100 86 L -100 86 Z", "none", 9))
        pieza = anim("translate", [0, t, t + 0.6], [f"{ex} {ey}", f"{ex} {ey}", "0 0"], dur, en(dx, dy, tri), LLEGA)
        out += en(x, y, f"<g>{ciclo('translate', ['0 0', '0 -12', '0 0'], 2.0)}{pieza}</g>", s)
    return out


def navi(uid, x, y, dur, s=1.0, ruta=None, t_ruta=None):
    """El hada: bola de luz azul con cuatro alas que aletean y revolotea."""
    ala = lambda d: p_(d, "#e8fbff", 3, "#3a86c8", 0.82)
    alas = ""
    for lado in (-1, 1):
        d1 = f"M {14 * lado} -6 C {44 * lado} -84 {104 * lado} -76 {90 * lado} -30 C {80 * lado} -4 {40 * lado} 2 {14 * lado} -6 Z"
        d2 = f"M {14 * lado} 6 C {50 * lado} 8 {84 * lado} 30 {66 * lado} 56 C {46 * lado} 68 {22 * lado} 34 {14 * lado} 6 Z"
        alas += f'<g>{ciclo("scale", ["1 1", "0.45 1.08", "1 1"], 0.22)}{ala(d1)}{ala(d2)}</g>'
    cuerpo = (atm.brillo(uid + "nv", 0, 0, 100, 100, "#5fd0ff", 0.95) + alas
              + f'<circle r="27" fill="{AZUL_NAVI}" stroke="#2a6aa8" stroke-width="5"/>'
              + '<circle cx="-7" cy="-8" r="11" fill="#ffffff"/>')
    vuelo = f'<g>{ciclo("translate", ["0 0", "22 -26", "-6 -40", "-24 -10", "0 0"], 1.7)}{cuerpo}{chispas(len(uid), 0, 46, 40, 34, 4, "#cff4ff", 0.6)}</g>'
    if ruta:
        vals = [f"{a} {b}" for a, b in ruta]
        return anim("translate", t_ruta, vals, dur, en(0, 0, vuelo, s), SUAVE)
    return en(x, y, vuelo, s)


# ================================================================ escenarios

def nube(x, y, s, color, op, dur, dx=50):
    d = "M -130 20 C -130 -20 -80 -26 -58 -12 C -50 -58 30 -62 46 -18 C 74 -40 130 -20 130 20 Z"
    return en(x, y, anim("translate", [0, dur], ["0 0", f"{dx} 0"], dur, f'<path d="{d}" fill="{color}" opacity="{op}"/>', SUAVE), s)


def cielo(uid, c1, c2, c3, hz):
    return grad(f"{uid}cielo", [(0, c1), (0.55, c2), (1, c3)]) + r(X0, -200, ANCHO, hz + 230, f"url(#{uid}cielo)")


def copa(x, y, rad, color, semilla):
    rnd = random.Random(semilla)
    bolas = [(x + rnd.uniform(-rad, rad), y + rnd.uniform(-rad * 0.5, rad * 0.5), rad * rnd.uniform(0.45, 0.75)) for _ in range(7)]
    return ("".join(f'<circle cx="{f(a)}" cy="{f(b)}" r="{f(c + 6)}" fill="{TINTA}"/>' for a, b, c in bolas)
            + "".join(f'<circle cx="{f(a)}" cy="{f(b)}" r="{f(c)}" fill="{color}"/>' for a, b, c in bolas))


def casa_tronco(x, y, s, puerta="#3a2416"):
    d = "M -120 0 C -100 -40 -96 -200 -108 -250 L 108 -250 C 96 -200 100 -40 120 0 Z"
    hongo = p_("M -168 -236 C -150 -386 150 -386 168 -236 Q 0 -274 -168 -236 Z", "#b4553a", 7)
    puntos = "".join(f'<ellipse cx="{a}" cy="{b}" rx="{c}" ry="{c * 0.7}" fill="#f4e2bc"/>' for a, b, c in ((-80, -290, 20), (10, -336, 24), (88, -286, 16)))
    return en(x, y, p_(d, "#8a5c36", 8) + p_("M -60 -40 L -66 -220 M 70 -30 L 74 -230", borde=6, color="#5e3b22")
              + p_("M -46 0 L -46 -80 C -46 -140 46 -140 46 -80 L 46 0 Z", puerta, 7)
              + f'<circle cx="0" cy="-184" r="30" fill="#ffd97a" stroke="{TINTA}" stroke-width="7"/>'
              + p_("M -30 -184 H 30 M 0 -214 V -154", borde=4) + hongo + puntos, s)


def bosque(uid, hz=900, dur=4.0, casas=True, oscuridad=0):
    rnd = random.Random(uid)
    fondo = cielo(uid, "#4aa8d8", "#9fd8c8", "#e6f0b0", hz)
    fondo += atm.brillo(uid + "sol", 720, 260, 420, 420, "#fff3b0", 0.8)
    for i in range(7):
        x = -100 + i * 200 + rnd.uniform(-30, 30)
        fondo += r(x - 26, hz - 560, 52, 570, "#4f8a78") + copa(x, hz - 560, 140, "#5c9e74", i + 3)
    medio = p_(f"M {X0} {hz - 40} C 200 {hz - 110} 420 {hz + 10} 640 {hz - 46} C 800 {hz - 90} 1000 {hz - 40} {X0 + ANCHO} {hz - 60} V {H + 200} H {X0} Z", "#6fae4a", 7)
    medio += p_(f"M 440 {hz - 20} C 560 {hz + 140} 260 {hz + 300} 330 {H + 100} H 720 C 700 {hz + 300} 540 {hz + 140} 500 {hz - 20} Z", "#d8b878", 6)
    if casas:
        medio += casa_tronco(150, hz + 20, 0.9) + casa_tronco(880, hz - 10, 0.82)
    for _ in range(34):
        x, y = rnd.uniform(0, W), rnd.uniform(hz + 40, H - 80)
        c = rnd.choice(("#fff2a0", "#ffffff", "#ffb0c8"))
        medio += f'<circle cx="{f(x)}" cy="{f(y)}" r="7" fill="{c}" stroke="{TINTA}" stroke-width="3"/>'
    frente = (r(X0, -100, 150, H + 200, "#3f2a22", 8) + r(W + 20, -100, 140, H + 200, "#3f2a22", 8)
              + copa(30, 40, 180, "#1f5a3a", 11) + copa(1000, 20, 190, "#1f5a3a", 12) + copa(520, -90, 170, "#27664a", 13))
    return esc.Capas(fondo, medio, frente)


def castillo(uid, x, y, s, piedra="#e8ddc8", techo="#3f7fc0"):
    out = ""
    for dx, an, al in ((-250, 90, 330), (250, 90, 330), (-135, 110, 420), (135, 110, 420), (0, 160, 520)):
        out += r(dx - an / 2, -al, an, al + 10, piedra, 6)
        out += p_(f"M {dx - an * 0.66} {-al} L {dx} {-al - an * 1.3} L {dx + an * 0.66} {-al} Z", techo, 6)
        out += p_(f"M {dx} {-al - an * 1.3} v -46", borde=5) + p_(f"M {dx} {-al - an * 1.3 - 46} l 46 14 l -46 14 Z", ROJO, 4)
        for k in range(2):
            out += p_(f"M {dx - 14} {-al + 80 + k * 100} v -34 q 14 -24 28 0 v 34 Z", "#4a5a8a", 4)
    out += r(-300, -190, 600, 200, mezcla(piedra, "#c8b090", 0.4), 6) + p_("M -62 10 V -80 C -62 -170 62 -170 62 -80 V 10 Z", "#6a4a3a", 6)
    for k in range(-280, 290, 62):
        out += r(k, -214, 34, 28, piedra, 5)
    return en(x, y, out, s)


def jardin(uid, hz=850, dur=4.0, cast=True):
    rnd = random.Random(uid)
    fondo = cielo(uid, "#3f95e0", "#8fcaf0", "#dff0f8", hz)
    fondo += nube(160, 290, 1.1, "#ffffff", 0.9, dur) + nube(820, 220, 0.9, "#ffffff", 0.8, dur, -40)
    medio = castillo(uid, 512, hz - 20, 0.9) if cast else ""
    medio += r(X0, hz - 60, ANCHO, H, "#79b450", 6)
    for x in range(-80, 1120, 120):
        medio += copa(x, hz - 40, 66, "#3f8a42", x)
    medio += p_(f"M 440 {hz + 20} L 584 {hz + 20} L 840 {H + 80} L 180 {H + 80} Z", "#e8d4a8", 6)
    for lado in (90, 930):
        for k in range(26):
            x, y = lado + rnd.uniform(-110, 110), rnd.uniform(hz + 110, H - 60)
            c = rnd.choice((ROSA, "#ffffff", "#ffd44a", "#e85a6a"))
            medio += f'<circle cx="{f(x)}" cy="{f(y)}" r="15" fill="{c}" stroke="{TINTA}" stroke-width="4"/><circle cx="{f(x)}" cy="{f(y)}" r="5" fill="{ORO}"/>'
    return esc.Capas(fondo, medio, "")


def templo(uid, hz=950, dur=4.0, luz=True, tono=0.0):
    def c(x):
        return mezcla(x, "#7a1a24", tono)
    fondo = r(X0, -200, ANCHO, H + 300, c("#232a48"))
    fondo += p_("M 322 700 V 330 C 322 140 702 140 702 330 V 700 Z", c("#9fd0ff"), 10)
    fondo += p_("M 512 168 V 700 M 322 420 H 702 M 322 560 H 702 M 418 200 V 700 M 606 200 V 700", borde=9, color=c("#3a4470"))
    fondo += f'<circle cx="512" cy="300" r="66" fill="{c("#d8ecff")}" stroke="{TINTA}" stroke-width="9"/>'
    for x in (60, 196, 828, 964):
        fondo += r(x - 46, 60, 92, hz - 40, c("#59628c"), 7) + r(x - 62, 40, 124, 46, c("#6c76a4"), 7) + r(x - 62, hz - 60, 124, 50, c("#6c76a4"), 7)
        fondo += p_(f"M {x - 16} 110 V {hz - 80} M {x + 16} 110 V {hz - 80}", borde=5, color=c("#434b72"))
    medio = r(X0, hz - 10, ANCHO, H, c("#4a5078"), 7)
    for k in range(-6, 8):
        medio += p_(f"M {512 + k * 90} {hz - 10} L {512 + k * 340} {H + 100}", borde=4, color=c("#373d62"))
    for y in (hz + 70, hz + 200, hz + 380):
        medio += p_(f"M {X0} {y} H {X0 + ANCHO}", borde=4, color=c("#373d62"))
    if luz:
        medio += (grad(f"{uid}haz", [(0, "#fffbe0"), (1, "#8fd0ff")])
                  + f'<path d="M 420 -100 L 604 -100 L 800 {hz + 180} L 224 {hz + 180} Z" fill="url(#{uid}haz)" opacity="{0.28 * (1 - tono)}">'
                  + f'<animate attributeName="opacity" dur="2.4s" repeatCount="indefinite" values="{0.3 * (1 - tono):.2f};{0.2 * (1 - tono):.2f};{0.3 * (1 - tono):.2f}"/></path>')
    return esc.Capas(fondo, medio, "")


def pedestal(x, y, s):
    return en(x, y, p_("M -190 60 L -150 0 H 150 L 190 60 Z", "#8a92b4", 8) + r(-190, 58, 380, 52, "#6c749a", 8)
              + r(-90, -34, 180, 38, "#a4acd0", 8) + p_("M -40 -16 H 40", borde=10, color="#4a5078"), s)


def ruinas(uid, hz=900, dur=4.0, torre=True, semilla=5):
    rnd = random.Random(semilla)
    fondo = cielo(uid, "#2a0f1e", "#8e2430", "#e0703a", hz)
    for i in range(6):
        fondo += nube(rnd.uniform(0, W), rnd.uniform(150, 460), rnd.uniform(1.2, 2.2), "#4a1626", 0.8, dur, 60 if i % 2 else -60)
    if torre:
        fondo += atm.brillo(uid + "to", 512, hz - 520, 320, 320, "#ff5a3a", 0.7)
        fondo += p_(f"M 440 {hz} L 462 {hz - 360} L 430 {hz - 390} L 466 {hz - 420} L 486 {hz - 560} L 512 {hz - 630} "
                    f"L 538 {hz - 560} L 558 {hz - 420} L 594 {hz - 390} L 562 {hz - 360} L 584 {hz} Z", "#24101c", 7)
        fondo += r(498, hz - 530, 28, 46, "#ffb03a", 0, 12)
        fondo += p_(f"M 300 {hz - 610} L 350 {hz - 520} L 330 {hz - 520} L 392 {hz - 420}", borde=7, color="#ffd0a0",
                    extra='<animate attributeName="opacity" dur="1.7s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;0.4;0.46;0.52;1" values="0;1;0;0;0"/>')
    medio = ""
    x = X0
    while x < W + 100:
        an, al = rnd.randint(90, 170), rnd.randint(120, 330)
        if torre and 350 < x < 620:
            al = rnd.randint(60, 130)
        col = rnd.choice(("#4a2632", "#5a2e36", "#3e2030"))
        medio += p_(f"M {x} {hz} V {hz - al} l {an * 0.2} 30 l {an * 0.2} -60 l {an * 0.25} 70 l {an * 0.35} -20 V {hz} Z", col, 7)
        medio += p_(f"M {x + an * 0.3} {hz - al * 0.5} v -30 q 16 -22 32 0 v 30 Z", "#1c0c18", 4)
        x += an + rnd.randint(-10, 30)
    medio += r(X0, hz - 4, ANCHO, H, "#3a2430", 7)
    for _ in range(34):
        a, b, k = rnd.uniform(0, W), rnd.uniform(hz + 30, H - 40), rnd.uniform(16, 52)
        medio += p_(f"M {f(a - k)} {f(b)} l {f(k * 0.5)} {f(-k * 0.6)} l {f(k)} {f(k * 0.1)} l {f(k * 0.4)} {f(k * 0.55)} Z",
                    rnd.choice(("#5c3a46", "#4c2e3c", "#6a4650")), 5)
    return esc.Capas(fondo, medio, "")


def ceniza(semilla):
    return atm.polvo(semilla, 46, "#ffb070", 150, 1400, 0.85)


def deku(x, y, s, uid, dur, habla=True):
    """El Árbol Deku: tronco gigante con cara amable, cejas y bigote de musgo."""
    out = copa(-230, -760, 230, "#2f7a3c", 21) + copa(240, -780, 230, "#2f7a3c", 22) + copa(0, -860, 260, "#3d9248", 23)
    out += p_("M -330 40 C -230 -40 -250 -200 -240 -380 C -232 -560 -300 -660 -390 -720 L -250 -700 C -180 -650 -150 -690 -110 -760 "
              "L 110 -760 C 150 -690 180 -650 250 -700 L 390 -720 C 300 -660 232 -560 240 -380 C 250 -200 230 -40 330 40 "
              "C 200 0 160 60 90 30 C 40 70 -40 70 -90 30 C -160 60 -200 0 -330 40 Z", "#8c6038", 10)
    out += p_("M -170 -640 C -150 -500 -200 -380 -170 -240 M 180 -620 C 160 -500 200 -360 176 -220 M -60 -720 L -50 -620 M 60 -724 L 44 -640 M -190 -90 L -150 -20 M 190 -90 L 150 -10",
              borde=9, color="#5c3c22")
    for lado in (-1, 1):
        ojo = (f'<ellipse cx="0" cy="0" rx="46" ry="40" fill="#f6ecd0" stroke="{TINTA}" stroke-width="8"/>'
               f'<circle cx="{-8 * lado}" cy="8" r="20" fill="#5a3a1c"/><circle cx="{-14 * lado}" cy="0" r="7" fill="#fff"/>')
        parpado = (f'<g>{transforma("scale", [0, 1.6, 1.72, 1.86], ["1 1", "1 1", "1 0.08", "1 1"], dur)}{ojo}</g>')
        out += en(lado * 100, -460, parpado)
        ceja = p_(f"M {-72 * lado} 22 C {-40 * lado} -48 {50 * lado} -40 {100 * lado} 16 C {44 * lado} -4 {-20 * lado} 0 {-72 * lado} 22 Z", "#c9d89a", 7)
        out += en(lado * 100, -532, anim("translate", [0, 0.3, 0.8], ["0 24", "0 24", "0 -6"], dur, ceja))
    out += p_("M -44 -440 C -30 -380 -90 -330 -50 -296 C -20 -270 20 -270 50 -296 C 90 -330 30 -380 44 -440 Z", "#a87646", 8)
    boca = p_("M -96 -240 Q 0 -200 96 -240 Q 60 -150 0 -146 Q -60 -150 -96 -240 Z", "#3a2012", 8)
    if habla:
        ts = [0] + [0.3 + i * 0.24 for i in range(int((dur - 0.5) / 0.24))]
        vals = ["1 0.5" if i % 2 == 0 else "1 1.1" for i in range(len(ts))]
        boca = en(0, -228, f'<g>{transforma("scale", ts, vals, dur)}{en(0, 228, boca)}</g>')
    out += boca
    bigote = ("M 0 -292 C -50 -320 -150 -290 -210 -170 C -150 -210 -130 -200 -130 -170 C -100 -220 -60 -210 -50 -190 C -40 -240 -10 -250 0 -250 "
              "C 10 -250 40 -240 50 -190 C 60 -210 100 -220 130 -170 C 130 -200 150 -210 210 -170 C 150 -290 50 -320 0 -292 Z")
    out += p_(bigote, "#b5cc7a", 8)
    return en(x, y, out, s)


def ganon_cara(uid, expr="desprecio", s=1.0, x=512, y=600, mirada=(0, 0)):
    k = 6 / s
    g = cara.cabeza(GANON, 0.0, expr, mirada, uid, k, 1, None, 0.0, 0.0)
    return en(x, y, escribir([g]), s)


def gema(color, s=1.0):
    return en(0, 0, p_("M -50 -18 L -24 -52 L 24 -52 L 50 -18 L 0 54 Z", color, 8) + p_("M -50 -18 H 50 M -18 -18 L 0 54 L 18 -18 L 0 -52 Z", borde=4)
              + p_("M -26 -40 L -36 -24", borde=8, color="#ffffff"), s)


def ocarina(s=1.0):
    return en(0, 0, p_("M -80 6 C -70 -44 40 -56 76 -18 C 92 2 70 32 30 36 C -20 44 -66 34 -80 6 Z", "#2f6fd8", 7)
              + p_("M -28 -30 L -48 -62 L -20 -70 L -2 -36 Z", "#2f6fd8", 7)
              + "".join(f'<circle cx="{a}" cy="{b}" r="8" fill="#0e1a44"/>' for a, b in ((-40, -2), (-8, -16), (18, 4), (46, -12)))
              + p_("M -60 -12 Q -30 -34 8 -34", borde=7, color="#9cc4ff"), s)


def notas(dur, x, y, t0=0.0, color="#bfe8ff"):
    out = ""
    for i, (dx, dy) in enumerate(((-150, -170), (40, -250), (170, -130), (-60, -300))):
        t = t0 + i * 0.3
        n = (f'<ellipse cx="0" cy="0" rx="22" ry="17" fill="{color}" stroke="{TINTA}" stroke-width="6"/>'
             + p_("M 20 -2 V -78 q 30 8 30 36", borde=14) + p_("M 20 -2 V -78 q 30 8 30 36", borde=6, color=color))
        out += en(x, y, aparece(anim("translate", [0, t, t + 1.4], ["0 0", "0 0", f"{dx} {dy}"], dur, n, SUAVE), t))
    return out


# ================================================================ planos

QUIETO = POSES["de_pie"]
EMPUNA = QUIETO.con(brazo_b=((24, 20), (30, 80)), mano_b="puno", objeto="espada_arriba", brazo_a=((18, 0), (10, 8)), mano_a="puno",
                    pierna_a=((10, 0), (8, 0)), pierna_b=((10, 0), (8, 0)))


def S001():
    """Gancho: Link adulto, primerísimo plano; abre los ojos y el bosque se vuelve cielo rojo."""
    uid, dur = "S001", DUR["S001"]
    ru = ruinas(uid, 1050, dur, True)
    verde = (r(X0, -200, ANCHO, H + 400, "#2f7a58") + rayos(512, 650, "#8fe0a0", 0.3, 14, dur)
             + atm.brillo(uid + "v", 512, 600, 560, 640, "#d8ffb0", 0.7))
    fondo = ru.fondo + ru.medio + se_va(verde, 0.95, 0.5)
    cerrado = replace(cara.EXPRESIONES["neutral"], parpado=1.0, parpado_inf=0.25)
    a = Actor(LINK_A, QUIETO.con(cabeza_baja=10), Vista(giro=6), cerrado, (0, 0.2), luz=1, borde="#ff8a4a", parpadeos=(),
              claves=[(0.45, {}), (0.75, {"expresion": "sorpresa", "mirada": (0, 0), "pose": QUIETO}),
                      (1.6, {}), (2.1, {"mirada": (-0.8, 0)}), (2.9, {"mirada": (0.8, 0), "expresion": "miedo"}),
                      (3.6, {"mirada": (0, 0)})])
    enc = encuadrar("primerisimo", a.esqueleto(), x=512, ajuste=0.66, dy=380)
    cuerpo = zoom(actor_suelto(uid, 0, a, enc, dur), 512, 800, [0, 0.45, 0.8, dur], [1.0, 1.03, 1.12, 1.18], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo), actores=[(cuerpo, None)], delante=destello(0.55, "#ffffff", 0.7),
                 atmosfera=ceniza(1), rotulos=[rotulo("7 AÑOS", 330, 108, caja=ROJO, t=1.3)], vineta=0.7, t_foto=2.6)


def S002():
    """General en el bosque: Link niño saluda con Navi revoloteando."""
    uid, dur = "S002", DUR["S002"]
    sal = QUIETO.con(brazo_b=((100, 10), (168, 16)), mano_b="abierta", cabeza_ladeo=6)
    sal2 = sal.con(brazo_b=((100, 10), (140, 16)))
    a = Actor(LINK_N, QUIETO, Vista(giro=14), "feliz", claves=[(0.1, {}), (0.55, {"pose": sal}), (0.95, {"pose": sal2}),
                                                              (1.35, {"pose": sal}), (1.75, {"pose": sal2}), (2.2, {"pose": sal})])
    enc = Encuadre(460, 1190, 1.05)
    cuerpo = anim("translate", [0, 0.25, 0.45], ["0 0", "0 -46", "0 0"], dur, actor_suelto(uid, 0, a, enc, dur), SUAVE)
    hada = navi(uid, 0, 0, dur, 0.9, [(1000, 420), (760, 560), (750, 600)], [0, 0.7, dur])
    return Plano(uid, dur, bosque(uid, 930, dur), detras=sombra(460, 1192, 170), actores=[(cuerpo, None)], delante=hada,
                 atmosfera=atm.polvo(2, 34, "#fff6a0", 200, 1300, 0.9), rotulos=[rotulo("LINK", 330, 110, caja=VERDE, t=0.3)],
                 vineta=0.45, t_foto=1.9)


def S003():
    """Picado: los niños Kokiri juegan en corro; Link, en medio."""
    uid, dur = "S003", DUR["S003"]
    rnd = random.Random(3)
    suelo = r(X0, -200, ANCHO, H + 400, "#6fae4a")
    suelo += p_("M 512 620 C 800 620 900 800 900 960 C 900 1180 720 1260 512 1260 C 300 1260 124 1180 124 960 C 124 800 224 620 512 620 Z", "#d8b878", 7)
    for _ in range(60):
        x, y = rnd.uniform(20, 1000), rnd.uniform(120, 1480)
        suelo += p_(f"M {f(x - 16)} {f(y - 20)} L {f(x - 4)} {f(y)} L {f(x + 4)} {f(y - 26)} L {f(x + 10)} {f(y)} L {f(x + 22)} {f(y - 16)}", borde=5, color="#3f7a34")
    casas = casa_tronco(180, 560, 0.85) + casa_tronco(512, 450, 0.62) + casa_tronco(850, 570, 0.85)
    arriba = QUIETO.con(brazo_a=((100, 10), (162, 10)), brazo_b=((100, 10), (162, 10)), mano_a="abierta", mano_b="abierta")
    actores = []
    delante_sombras = ""
    datos = ((KOKIRI[0], 250, 900, 0.64, 22, 0.0), (KOKIRI[1], 780, 890, 0.64, -22, 0.15),
             (KOKIRI[2], 750, 1195, 0.72, -14, 0.3), (LINK_N, 370, 1205, 0.76, 10, 0.45))
    for i, (p, x, y, s, giro, t) in enumerate(datos):
        base = QUIETO if p is not LINK_N else QUIETO.con(cabeza_baja=-4)
        claves = [(t, {}), (t + 0.35, {"pose": arriba}), (t + 0.9, {"pose": base}), (t + 1.45, {"pose": arriba}), (t + 2.0, {"pose": base})]
        a = Actor(p, base, Vista(giro=giro, picado=20), "feliz", claves=claves, fase=i * 0.6)
        salto = anim("translate", [0, t, t + 0.3, t + 0.6, t + 1.1, t + 1.4, t + 1.7],
                     ["0 0", "0 0", "0 -55", "0 0", "0 0", "0 -55", "0 0"], dur, actor_suelto(uid, i, a, Encuadre(x, y, s), dur), SUAVE)
        delante_sombras += sombra(x, y + 6, 120 * s + 20)
        actores.append((salto, None))
    balon = en(512, 900, anim("translate", [0, 0.6, 1.2, 1.8, 2.4], ["-190 60", "0 -190", "190 60", "0 -190", "-190 60"], dur,
                              f'<circle r="46" fill="#e8603a" stroke="{TINTA}" stroke-width="8"/>' + p_("M -40 -20 Q 0 6 40 -20", borde=6), SUAVE))
    return Plano(uid, dur, esc.Capas(suelo, casas, ""), detras=delante_sombras, actores=actores, delante=balon,
                 atmosfera=atm.polvo(3, 24, "#fff6a0", 200, 1300, 0.9), rotulos=[rotulo("LOS KOKIRI", 330, 92, caja=VERDE, t=0.3)],
                 vineta=0.45, t_foto=1.9)


def S004():
    """Contrapicado: el Árbol Deku habla; Link, pequeño y de espaldas."""
    uid, dur = "S004", DUR["S004"]
    fondo = (cielo(uid, "#10343a", "#2c6a58", "#8fc878", 1200) + rayos(512, 100, "#d8ffa0", 0.18, 12, dur, 8))
    for i, x in enumerate((-40, 120, 900, 1060)):
        fondo += r(x - 40, 100, 80, 1100, "#1d4a40", 6) + copa(x, 200, 160, "#24584a", 40 + i)
    medio = r(X0, 1130, ANCHO, 600, "#4a8a3e", 7)
    arbol = zoom(deku(512, 1150, 1.0, uid, dur), 512, 700, [0, dur], [1.0, 1.06], dur, SUAVE)
    a = Actor(LINK_N, QUIETO.con(cabeza_baja=-16), Vista(giro=166, picado=-10), "neutral", parpadeos=(), penumbra=0.18,
              claves=[(1.6, {}), (2.1, {"pose": QUIETO.con(cabeza_baja=12)}), (2.6, {"pose": QUIETO.con(cabeza_baja=-16)})])
    hada = navi(uid, 0, 0, dur, 0.75, [(700, 1100), (540, 960), (520, 940)], [0, 0.8, dur])
    return Plano(uid, dur, esc.Capas(fondo, medio + arbol, ""), actores=[(a, Encuadre(318, 1340, 0.74))], delante=hada,
                 atmosfera=atm.polvo(4, 40, "#d8ffa0", 200, 1300, 0.9), rotulos=[rotulo("EL ÁRBOL DEKU", 330, 74, caja=VERDE, t=0.35)],
                 vineta=0.65, camara=1, t_foto=1.9)


def S005():
    """Plano medio: la princesa Zelda, niña, se vuelve en el jardín del castillo."""
    uid, dur = "S005", DUR["S005"]
    junta = QUIETO.con(brazo_a=((14, 24), (-30, 88)), brazo_b=((14, 24), (-30, 88)), mano_a="relajada", mano_b="relajada", cabeza_ladeo=-6)
    a = Actor(ZELDA_N, junta, Vista(giro=40), "neutral", (0.3, 0),
              claves=[(0.2, {}), (0.9, {"expresion": "sorpresa", "mirada": (-0.4, 0)}), (1.5, {"expresion": "feliz", "mirada": (0, 0), "pose": junta.con(cabeza_ladeo=8)})])
    b = Actor(ZELDA_N, junta, Vista(giro=10), a.expresion, a.mirada, claves=a.claves)
    enc = encuadrar("medio", b.esqueleto(), x=512, ajuste=0.76, dy=330)
    cuerpo = anim("translate", [0, 0.6], ["70 0", "0 0"], dur, actor_suelto(uid, 0, b, enc, dur))
    return Plano(uid, dur, jardin(uid, 820, dur), actores=[(cuerpo, None)],
                 atmosfera=atm.polvo(5, 22, "#ffd0e0", 300, 1300, 0.9), rotulos=[rotulo("PRINCESA ZELDA", 330, 74, caja="#d9578c", t=0.3)],
                 vineta=0.4, t_foto=1.7)


def S006():
    """Primer plano de Zelda con los ojos cerrados; arriba, la visión: Ganondorf en el desierto."""
    uid, dur = "S006", DUR["S006"]
    fondo = r(X0, -200, ANCHO, H + 400, "#2c2458") + rayos(512, 1100, "#8a6ad0", 0.25, 16, dur)
    desierto = (cielo(uid + "d", "#5a1a2a", "#c0502a", "#f2b04a", 800)
                + p_("M 0 690 C 200 600 330 720 520 690 C 720 640 860 690 1024 640 V 1000 H 0 Z", "#d88a3a", 7)
                + p_("M 0 800 C 260 720 500 830 1024 760 V 1000 H 0 Z", "#b8642c", 7))
    nube_d = "M 140 420 C 120 250 270 170 370 210 C 430 110 640 110 700 200 C 850 180 930 320 890 430 C 950 560 870 720 730 720 C 670 800 540 800 500 740 C 420 810 260 780 250 700 C 120 690 90 520 140 420 Z"
    def ganon_en(sufijo):
        g_ = figura(GANON, QUIETO.con(cabeza_baja=8), 0, 0, 1.2, uid + sufijo, 0, "desprecio", 1)
        return en(512, 1225, anim("translate", [0, 1.4, 2.1], ["0 90", "0 90", "0 0"], dur, g_), 1.0)

    ganon = ganon_en("g")
    oscura = silueta(ganon_en("n"), uid + "s", "#2a0c18")
    vision = (f'<clipPath id="{uid}v"><path d="{nube_d}"/></clipPath><g clip-path="url(#{uid}v)">{desierto}'
              + se_va(oscura, 1.9, 0.5) + aparece(ganon, 1.9, 0.5) + "</g>" + p_(nube_d, "none", 12) + p_(nube_d, "none", 5, "#d8c8ff"))
    vision = brota(vision, 512, 460, 0.15, dur)
    burbujas = aparece("".join(f'<circle cx="{x}" cy="{y}" r="{k}" fill="#d8c8ff" stroke="{TINTA}" stroke-width="6"/>' for x, y, k in ((262, 772, 30), (232, 836, 19))), 0.1)
    cerrado = replace(cara.EXPRESIONES["tristeza"], parpado=1.0, lagrima=0)
    z = Actor(ZELDA_N, QUIETO.con(cabeza_baja=10), Vista(giro=14), cerrado, parpadeos=(), luz=1, borde="#c8a8ff",
              claves=[(1.6, {}), (2.1, {"expresion": "miedo", "mirada": (0, -0.6), "pose": QUIETO.con(cabeza_baja=-6)})])
    enc = Encuadre(350, 1770, 1.2)
    return Plano(uid, dur, esc.Capas(fondo), actores=[(z, enc)], detras=vision + burbujas,
                 atmosfera=atm.polvo(6, 40, "#d8c8ff", 200, 1400, 0.9),
                 rotulos=[rotulo("GANONDORF", 290, 84, caja=ROJO, t=2.15)], vineta=0.65, t_foto=3.0)


def S007():
    """Detalle: la Trifuerza y la mano de Ganondorf que se acerca."""
    uid, dur = "S007", DUR["S007"]
    fondo = (r(X0, -200, ANCHO, H + 400, "#1c2a50") + rayos(512, 660, "#ffd45a", 0.2, 18, dur)
             + atm.brillo(uid + "a", 512, 660, 520, 560, "#ffd45a", 0.6))
    tf = trifuerza(470, 660, 1.35, uid, dur, 0.25)
    brazo = (escribir([union([((560, 560), 150, (200, 260), 80)], "#2b2836", 8)])
             + escribir([union([((280, 320), 100, (170, 230), 92)], ORO, 7)]))
    from v2 import manos
    mano = escribir([manos.mano("abierta", (170, 230), math.radians(212), -1, 4.4, GANON.piel, 2.4, oscuro(GANON.piel, 0.2))])
    garra = en(700, 880, brazo + mano, 0.95)
    garra = anim("translate", [0, 0.8, 2.1, dur], ["440 280", "340 210", "0 0", "-26 -18"], dur, garra, SUAVE)
    sombra_ = aparece(r(X0, -200, ANCHO, H + 400, "#4a0a18", op=0.45), 1.7, 1.0)
    return Plano(uid, dur, esc.Capas(fondo + sombra_, tf, ""), delante=chispas(7, 470, 620, 300, 280, 18) + garra,
                 atmosfera=atm.polvo(7, 40, "#ffe9a0", 200, 1300, 0.9),
                 rotulos=[rotulo("LA TRIFUERZA", 300, 84, t=0.6)], vineta=0.7, t_foto=2.5)


def S008():
    """Plano americano: Link niño alza las manos y le llegan las tres piedras."""
    uid, dur = "S008", DUR["S008"]
    fondo = (r(X0, -200, ANCHO, H + 400, "#17604a") + rayos(512, 640, "#b8f0a0", 0.25, 14, dur, 30)
             + atm.brillo(uid + "a", 512, 640, 560, 600, "#e8ffb8", 0.6))
    arriba = QUIETO.con(brazo_a=((58, 30), (128, 34)), brazo_b=((58, 30), (128, 34)), mano_a="abierta", mano_b="abierta", cabeza_baja=-12)
    a = Actor(LINK_N, QUIETO, Vista(giro=-10), "determinacion", (0, -0.6),
              claves=[(0.1, {}), (0.6, {"pose": arriba}), (1.5, {}), (1.9, {"expresion": "feliz", "mirada": (0, 0)})])
    enc = Encuadre(512, 1340, 1.04)
    piedras = ""
    for i, (color, x, y, ox, oy) in enumerate((("#3fc85a", 220, 640, -360, 200), ("#e83a4a", 512, 330, 0, -500), ("#3a8cf0", 804, 640, 360, 200))):
        t = 0.25 + i * 0.42
        pie = atm.brillo(uid + f"g{i}", 0, 0, 140, 140, color, 0.85) + f'<g>{ciclo("translate", ["0 0", "0 -16", "0 0"], 1.4, i * 0.4)}{gema(color, 1.25)}</g>'
        piedras += en(x, y, aparece(anim("translate", [0, t, t + 0.45], [f"{ox} {oy}", f"{ox} {oy}", "0 0"], dur, pie), t, 0.15)) + destello(t + 0.42, color, 0.25, 0.3)
    return Plano(uid, dur, esc.Capas(fondo), actores=[(a, enc)], delante=piedras + chispas(8, 512, 620, 360, 300, 12),
                 atmosfera=atm.polvo(8, 30, "#e8ffb8", 200, 1300, 0.9), vineta=0.6, t_foto=1.9)


def S009():
    """Gran general: las puertas del Templo del Tiempo se abren ante Link, diminuto."""
    uid, dur = "S009", DUR["S009"]
    fondo = cielo(uid, "#2a5aa8", "#7ab0e0", "#f8e0a0", 1050) + nube(150, 300, 1, "#ffffff", 0.8, dur) + nube(900, 420, 0.8, "#ffffff", 0.7, dur, -40)
    fachada = p_("M 90 1060 V 560 L 512 190 L 934 560 V 1060 Z", "#cfd4e4", 9) + p_("M 60 576 L 512 180 L 964 576", borde=30) + p_("M 60 576 L 512 180 L 964 576", borde=16, color="#5a6a9a")
    fachada += f'<circle cx="512" cy="432" r="66" fill="#3a4a7a" stroke="{TINTA}" stroke-width="9"/>' + p_("M 512 380 L 556 456 H 468 Z", ORO, 6)
    for x in (140, 236, 788, 884):
        fachada += r(x - 30, 590, 60, 470, "#e8ecf6", 7) + r(x - 40, 570, 80, 28, "#b8c0d8", 6)
    vano = "M 322 1060 V 740 C 322 512 702 512 702 740 V 1060 Z"
    fachada += p_(vano, "#fff6c8", 10)
    hojas = ""
    for lado, x0 in ((-1, 322), (1, 702)):
        hoja = r(min(x0, 512), 540, 190, 520, "#6a4a30", 8) + "".join(r(min(x0, 512) + 24, y, 142, 96, "#80603c", 6) for y in (640, 770, 900))
        hojas += f'<g>{transforma("translate", [0, 0.35, 1.7], ["0 0", "0 0", f"{lado * 168} 0"], dur, SUAVE)}{hoja}</g>'
    fachada += f'<clipPath id="{uid}v"><path d="{vano}"/></clipPath><g clip-path="url(#{uid}v)">{hojas}</g>' + p_(vano, "none", 10)
    suelo = r(X0, 1056, ANCHO, 600, "#8a92a8", 8) + "".join(r(312 - i * 40, 1060 + i * 46, 400 + i * 80, 46, "#aab2c8", 6) for i in range(3))
    luz = aparece(atm.brillo(uid + "l", 512, 900, 380, 460, "#fff6c0", 0.9), 0.5, 1.2)
    a = Actor(LINK_N, QUIETO, Vista(giro=180), "neutral", parpadeos=(), penumbra=0.3)
    hada = navi(uid, 0, 0, dur, 0.6, [(620, 1080), (660, 960)], [0, dur])
    return Plano(uid, dur, esc.Capas(fondo, fachada + suelo, ""), detras=luz + sombra(512, 1272, 110),
                 actores=[(a, Encuadre(512, 1270, 0.46))], delante=hada,
                 atmosfera=atm.polvo(9, 30, "#fff6c0", 300, 1200, 0.9),
                 rotulos=[rotulo("TEMPLO DEL TIEMPO", 330, 68, caja="#3a5a9a", color="#ffffff", t=0.3)],
                 vineta=0.55, camara=1, foco=(512, 860), t_foto=1.8)


def S010():
    """General medio: saca la Espada Maestra del pedestal y la alza; después todo se tiñe de rojo."""
    uid, dur = "S010", DUR["S010"]
    t_error = 2.9
    calma, roja = templo(uid, 1060, dur), templo(uid + "r", 1060, dur, False, 0.55)
    fondo = calma.fondo + calma.medio + aparece(roja.fondo + roja.medio, t_error, 0.35)
    agarra = QUIETO.con(brazo_b=((46, 34), (58, 44)), mano_b="puno", brazo_a=((20, 0), (14, 20)), mano_a="puno",
                        torso=8, ladeo=8, pierna_a=((14, 0), (10, 0)), pierna_b=((14, 0), (10, 0)))
    alza = agarra.con(brazo_b=((112, 16), (168, 12)), torso=-3, ladeo=-4, cabeza_baja=-8, cabeza_ladeo=6)
    a = Actor(LINK_N, agarra, Vista(giro=10), "determinacion", (0.6, 0.3),
              claves=[(0.4, {}), (0.9, {"pose": agarra.con(torso=16, ladeo=12), "expresion": "dolor"}),
                      (1.7, {"pose": alza, "expresion": "feliz", "mirada": (0.3, -0.5)}),
                      (t_error, {}), (t_error + 0.35, {"expresion": "miedo", "mirada": (-0.8, 0)})])
    enc = Encuadre(400, 1225, 0.9)
    pos = []
    for t, est in a.estados():
        p = enc.punto(a.esqueleto(est).marca("mano_b"))
        pos.append((t, p[0], p[1]))
    hx, hy = pos[0][1], pos[0][2]
    largo = 1150 - hy
    k = max(1.0, largo / 232)
    ts = [t for t, _, _ in pos]
    espada = anim("rotate", ts, ["180", "180", "180", "24", "24", "24"], dur, f'<g transform="scale({f(k)})">{espada_local(6 / k)}</g>', SUAVE)
    espada = anim("translate", ts, [f"{f(x)} {f(y)}" for _, x, y in pos], dur, espada, SUAVE)
    humo_ = aparece(atm.humo(uid + "h", 170, 1220, "#3a0a18", 9, 800, 2.4, 2.4) + atm.humo(uid + "i", 860, 1220, "#3a0a18", 9, 800, 2.8, 2.4), t_error, 0.5)
    return Plano(uid, dur, esc.Capas(fondo), detras=pedestal(hx, 1140, 0.9) + sombra(400, 1232, 170) + espada,
                 actores=[(a, enc)], delante=destello(1.55, "#d8f0ff", 0.85) + humo_,
                 atmosfera=atm.polvo(10, 30, "#d8f0ff", 200, 1300, 0.8),
                 rotulos=[se_va(rotulo("ESPADA MAESTRA", 330, 72, caja="#3a5a9a", t=0.4), t_error - 0.2, 0.2),
                          rotulo("EL ERROR", 330, 96, caja=ROJO, t=t_error)], vineta=0.65, t_foto=2.3)


def S011():
    """General desde dentro: la puerta abierta y, en el vano, la sombra enorme de Ganondorf."""
    uid, dur = "S011", DUR["S011"]
    fondo = r(X0, -200, ANCHO, H + 400, "#1a1c36")
    for x in (50, 190, 834, 974):
        fondo += r(x - 48, -100, 96, 1200, "#2e3256", 7)
    vano = "M 270 1010 V 470 C 270 160 754 160 754 470 V 1010 Z"
    fondo += p_(vano, "#f2c060", 12) + f'<clipPath id="{uid}v"><path d="{vano}"/></clipPath>'
    g = figura(GANON, QUIETO.con(brazo_a=((22, 0), (14, 0)), brazo_b=((22, 0), (14, 0)), mano_a="puno", mano_b="puno"), 0, 0, 1.0, uid + "g", 0, "desprecio", respira=False)
    sombra_g = en(512, 1030, zoom(silueta(g, uid + "s", "#2a0a18"), 0, 0, [0, 0.2, 2.2], [0.55, 0.55, 0.92], dur, SUAVE))
    ojos = en(512, 1030, zoom("".join(f'<path d="M {x - 16} -560 L {x + 16} -552 L {x - 4} -544 Z" fill="#ffd23a"/>' for x in (-30, 30)), 0, 0, [0, 0.2, 2.2], [0.55, 0.55, 0.92], dur, SUAVE))
    fondo += f'<g clip-path="url(#{uid}v)">{atm.brillo(uid + "a", 512, 620, 300, 460, "#fff0b0", 0.9)}{sombra_g}{aparece(ojos, 1.2)}</g>'
    medio = r(X0, 1006, ANCHO, 600, "#2a2c4a", 7)
    medio += p_("M 300 1012 H 724 L 960 1560 H 64 Z", "#c88a48", 0, op=0.55)
    medio += p_("M 440 1012 H 584 L 700 1440 L 600 1400 L 560 1500 H 440 L 400 1390 L 320 1430 Z", "#2a0a18", 0, op=0.8)
    b = Actor(LINK_N, POSES["de_pie"], Vista(giro=132), "miedo", (-0.6, 0), luz=1, borde="#ffc060", penumbra=0.12,
              claves=[(0.9, {}), (1.4, {"pose": QUIETO.con(cabeza_giro=62, torso=-6, brazo_a=((36, 10), (58, 30)), mano_a="abierta")})])
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(b, Encuadre(300, 1330, 0.82))],
                 atmosfera=atm.polvo(11, 30, "#ffd080", 200, 1200, 0.9), vineta=0.75, t_foto=2.3)


def S012():
    """Contrapicado: Ganondorf atrapa la Trifuerza y se ríe."""
    uid, dur = "S012", DUR["S012"]
    fondo = (r(X0, -200, ANCHO, H + 400, "#3a0c1c") + rayos(700, 420, "#ffb030", 0.25, 16, dur, 40)
             + atm.brillo(uid + "a", 512, 800, 640, 700, "#e83a2a", 0.55))
    abierto = QUIETO.con(brazo_b=((96, 24), (156, 30)), mano_b="abierta", brazo_a=((24, 10), (20, 30)), mano_a="puno", cabeza_baja=4)
    cierra = abierto.con(mano_b="puno", brazo_b=((88, 30), (164, 34)), cabeza_baja=10)
    a = Actor(GANON, cierra, Vista(giro=8, picado=-14), "desprecio", (0.4, -0.4), luz=1, borde="#ffb030",
              claves=[(0.1, {"pose": abierto}), (0.9, {"pose": cierra}), (1.3, {"pose": cierra, "expresion": "feliz", "mirada": (0, 0)})])
    enc = Encuadre(420, 1560, 1.28)
    m = enc.punto(a.esqueleto().marca("mano_b"))
    mx, my = min(m[0], 800), m[1] - 100
    tf = anim("translate", [0, 0.8, 1.0], [f"60 -200", "0 0", "0 0"], dur, trifuerza(mx, my, 0.62, uid, dur, 0.0))
    return Plano(uid, dur, esc.Capas(fondo), actores=[(a, enc)], delante=tf + destello(0.9, "#ffe080", 0.7) + chispas(12, mx, my, 150, 150, 10),
                 atmosfera=atm.humo(uid + "h", 120, 1500, "#14040c", 8, 700, 2.8, 2.2) + ceniza(12), vineta=0.7, t_foto=1.8)


def S013():
    """Link niño con una espada más grande que él: se le va de lado y los ojos se le cierran."""
    uid, dur = "S013", DUR["S013"]
    cap = templo(uid, 1060, dur)
    base = QUIETO.con(brazo_a=((-26, 50), (-62, 66)), brazo_b=((34, 36), (44, 66)), mano_a="puno", mano_b="puno",
                      pierna_a=((18, 0), (6, 0)), pierna_b=((18, 0), (6, 0)))
    a = Actor(LINK_N, base, Vista(giro=14), "miedo", (0.7, -0.4), parpadeos=(),
              claves=[(0.2, {}), (0.8, {"pose": base.con(ladeo=-6)}), (1.5, {"pose": base.con(ladeo=10, torso=6), "expresion": "dolor"}),
                      (2.2, {"pose": base.con(ladeo=15, torso=10, cabeza_ladeo=12, cabeza_baja=16),
                             "expresion": replace(cara.EXPRESIONES["tristeza"], parpado=0.85, lagrima=0), "mirada": (0.2, 0.4)})])
    enc = Encuadre(350, 1230, 0.95)
    ts, pos = [], []
    for t, est in a.estados():
        p = enc.punto(a.esqueleto(est).marca("mano_b"))
        ts.append(t)
        pos.append(f"{f(p[0] + 8)} {f(p[1])}")
    espada = anim("translate", ts, pos, dur,
                  anim("rotate", ts, ["26", "26", "16", "34", "42"], dur, f'<g transform="scale(1.95)">{espada_local(3.2)}</g>', SUAVE), SUAVE)
    return Plano(uid, dur, cap, detras=sombra(400, 1236, 200) + espada, actores=[(a, enc)],
                 atmosfera=atm.polvo(13, 30, "#d8f0ff", 200, 1300, 0.8), rotulos=[rotulo("SOLO 10 AÑOS", 330, 78, caja=VERDE, t=0.35)],
                 vineta=0.6, t_foto=1.3)


def S014():
    """Picado: dormido sobre el sello de luz mientras el contador llega a siete."""
    uid, dur = "S014", DUR["S014"]
    fondo = r(X0, -200, ANCHO, H + 400, "#101c44") + atm.brillo(uid + "a", 512, 860, 620, 620, "#3a8ae0", 0.8)
    sello = ""
    for i, (rad, color) in enumerate(((430, "#5ab0ff"), (340, "#8fd8ff"), (210, "#c8f0ff"))):
        sello += (f'<g>{ciclo("rotate", [0, 120 if i % 2 else -120], 6, 0, "0 0 1 1")}'
                  f'<circle r="{rad}" fill="none" stroke="{color}" stroke-width="10" stroke-dasharray="{60 + i * 30} 26"/></g>')
    for k in range(6):
        ang = k * math.pi / 3
        sello += f'<circle cx="{f(385 * math.cos(ang))}" cy="{f(385 * math.sin(ang))}" r="30" fill="{("#3fc85a", "#e83a4a", "#3a8cf0", "#f08a2a", "#9a5ae8", "#f2d040")[k]}" stroke="{TINTA}" stroke-width="7"/>'
    medio = en(512, 870, f'<g transform="scale(1 0.92)">{sello}</g>')
    dormido = replace(cara.EXPRESIONES["neutral"], parpado=1.0, parpado_inf=0.2)
    brazos = QUIETO.con(brazo_a=((12, 20), (-52, 40)), brazo_b=((12, 20), (-52, 40)), cabeza_ladeo=12)
    cuerpo = figura(LINK_N, brazos, 0, 340, 0.92, uid + "l", 0, dormido)
    cuerpo = en(512, 870, f'<g>{ciclo("rotate", [-20, -13, -20], 3.0)}{cuerpo}</g>')
    zetas = ""
    for i, (dx, dy, k) in enumerate(((0, 0, 46), (60, -70, 64), (140, -150, 84))):
        z = f'<text font-family="Arial Black" font-weight="900" font-size="{k}" fill="#ffffff" stroke="{TINTA}" stroke-width="9" paint-order="stroke">Z</text>'
        zetas += en(660 + dx, 650 + dy, aparece(f'<g>{ciclo("translate", ["0 0", "10 -20", "0 0"], 1.6, i * 0.3)}{z}</g>', 0.15 + i * 0.35))
    cuenta = ""
    for n in range(1, 8):
        t0 = 0.2 + (n - 1) * 0.27
        num = rotulo(f"AÑO {n}", 300, 96, caja="#3a6ac0", t=0.0 if n == 1 else t0)
        cuenta += num if n == 7 else se_va(num, t0 + 0.27, 0.01)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), delante=cuerpo + zetas + chispas(14, 512, 880, 420, 420, 18, "#d8f4ff"),
                 atmosfera=atm.polvo(14, 40, "#bfe8ff", 200, 1400, 0.9), rotulos=[cuenta], vineta=0.65, camara=1, t_foto=2.4)


def S015():
    """Plano medio: Link ya es adulto y se mira las manos, incrédulo."""
    uid, dur = "S015", DUR["S015"]
    cap = templo(uid, 1100, dur, True, 0.45)
    mira = QUIETO.con(brazo_a=((20, 40), (6, 130)), brazo_b=((20, 40), (6, 130)), mano_a="abierta", mano_b="abierta", cabeza_baja=16)
    a = Actor(LINK_A, QUIETO.con(cabeza_baja=14), Vista(giro=10), "neutral", (0, 0.6),
              claves=[(0.1, {}), (0.7, {"pose": mira, "expresion": "sorpresa"}), (1.6, {}),
                      (2.1, {"pose": mira.con(cabeza_baja=-2), "mirada": (0, 0), "expresion": "miedo"})])
    enc = encuadrar("medio", a.esqueleto(), x=512, ajuste=0.9, dy=200)
    cuerpo = anim("translate", [0, 0.6], ["0 120", "0 0"], dur, actor_suelto(uid, 0, a, enc, dur))
    return Plano(uid, dur, cap, actores=[(cuerpo, None)], delante=destello(0.0, "#d8f0ff", 0.9, 0.6) + chispas(15, 512, 700, 360, 420, 10, "#d8f4ff"),
                 atmosfera=atm.polvo(15, 30, "#ffb0a0", 200, 1300, 0.8), rotulos=[rotulo("ADULTO", 330, 96, caja=VERDE, t=0.45)],
                 vineta=0.65, t_foto=1.4)


def S016():
    """Gran general: el reino en ruinas, la sombra de Ganondorf en el cielo y Link de espaldas."""
    uid, dur = "S016", DUR["S016"]
    cap = ruinas(uid, 960, dur, True)
    g = ganon_cara(uid + "g", "desprecio", 2.1, 512, 560)
    g = aparece(zoom(g, 512, 560, [0, 0.2, dur], [0.85, 0.9, 1.08], dur, SUAVE), 0.2, 0.8, 0.62)
    ojos = aparece(atm.brillo(uid + "o1", 436, 548, 56, 44, "#ffd23a", 0.9) + atm.brillo(uid + "o2", 588, 548, 56, 44, "#ffd23a", 0.9), 0.9, 0.5)
    fondo = cap.fondo + g + ojos
    a = Actor(LINK_A, EMPUNA.con(objeto="", mano_b="puno", brazo_b=((18, 0), (10, 8))), Vista(giro=176), "determinacion", parpadeos=(), luz=1, borde="#ff7a4a", penumbra=0.25)
    return Plano(uid, dur, esc.Capas(fondo, cap.medio, ""), detras=sombra(400, 1300, 150), actores=[(a, Encuadre(400, 1300, 0.62))],
                 atmosfera=ceniza(16), vineta=0.65, camara=1, t_foto=1.8)


def S017():
    """Contrapicado: Sheik aterriza sobre una columna rota."""
    uid, dur = "S017", DUR["S017"]
    cap = ruinas(uid, 1060, dur, False, 9)
    luna = atm.brillo(uid + "l", 512, 540, 440, 440, "#ffd0a0", 0.8) + f'<circle cx="512" cy="540" r="235" fill="#ffb070" opacity="0.9"/>'
    columna = (p_("M 330 1560 L 352 1090 L 400 1120 L 470 1080 L 540 1112 L 610 1078 L 672 1096 L 694 1560 Z", "#8a6a78", 9)
               + p_("M 420 1140 V 1560 M 512 1140 V 1560 M 604 1130 V 1560", borde=7, color="#5c4050"))
    agach = QUIETO.con(pierna_a=((34, 46), (4, -52)), pierna_b=((34, 46), (4, -52)), torso=26, brazo_a=((48, 20), (30, 40)),
                       brazo_b=((48, 20), (30, 40)), mano_a="abierta", mano_b="abierta")
    erguido = QUIETO.con(brazo_a=((10, 24), (-94, 30)), brazo_b=((8, 34), (-86, 46)), mano_a="puno", pierna_a=((9, 0), (7, 0)), pierna_b=((9, 0), (7, 0)))
    a = Actor(SHEIK, erguido, Vista(giro=-18, picado=-13), "determinacion", luz=1, borde="#ffd0a0",
              claves=[(0.0, {"pose": agach}), (0.55, {"pose": agach}), (1.1, {"pose": erguido})])
    enc = Encuadre(512, 1192, 0.98)
    cuerpo = anim("translate", [0, 0.45], ["0 -900", "0 0"], dur, actor_suelto(uid, 0, a, enc, dur), "0.5 0 0.8 0.6")
    polvo_ = aparece(atm.humo(uid + "h", 420, 1160, "#e8c8b0", 5, 130, 1.4, 1.0) + atm.humo(uid + "i", 610, 1160, "#e8c8b0", 5, 130, 1.5, 1.0), 0.45, 0.15)
    return Plano(uid, dur, esc.Capas(cap.fondo + luna, cap.medio, ""), detras=en(0, 62, columna), actores=[(cuerpo, None)], delante=polvo_,
                 atmosfera=ceniza(17), rotulos=[rotulo("SHEIK", 330, 104, caja="#3a5ab0", t=0.8)], vineta=0.6, t_foto=1.8)


def S018():
    """General: Sheik señala el camino; Link adulto mira cómo se encienden los sabios."""
    uid, dur = "S018", DUR["S018"]
    cap = ruinas(uid, 930, dur, False, 14)
    colores = ("#3fc85a", "#e83a4a", "#3a8cf0", "#f08a2a", "#9a5ae8", "#f2d040")
    medallas = ""
    for i, color in enumerate(colores):
        ang = math.radians(198 + i * 28.8)
        x, y = 512 + 350 * math.cos(ang), 640 + 170 * math.sin(ang)
        t = 0.5 + i * 0.3
        apagado = f'<circle cx="{f(x)}" cy="{f(y)}" r="52" fill="#3a2430" stroke="{TINTA}" stroke-width="8"/>'
        luz = (atm.brillo(uid + f"m{i}", x, y, 130, 130, color, 0.9)
               + f'<circle cx="{f(x)}" cy="{f(y)}" r="52" fill="{color}" stroke="{TINTA}" stroke-width="8"/>'
               + f'<circle cx="{f(x)}" cy="{f(y)}" r="34" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.8"/>'
               + p_(f"M {f(x)} {f(y - 24)} L {f(x + 20)} {f(y + 12)} L {f(x - 20)} {f(y + 12)} Z", "#ffffff", 4))
        medallas += apagado + brota(luz, x, y, t, dur)
    senala = QUIETO.con(brazo_a=((70, 20), (128, 24)), mano_a="senala")
    s = Actor(SHEIK, QUIETO, Vista(giro=28), "determinacion", (0.3, -0.3), luz=1, borde="#ffd0a0",
              claves=[(0.1, {}), (0.6, {"pose": QUIETO.con(brazo_b=((82, 30), (140, 34)), mano_b="senala")})])
    l = Actor(LINK_A, QUIETO.con(cabeza_baja=-10), Vista(giro=-28), "determinacion", (-0.2, -0.6), fase=0.7,
              claves=[(1.2, {}), (1.8, {"pose": QUIETO.con(cabeza_baja=-14, brazo_a=((18, 0), (14, 10)), mano_a="puno", mano_b="puno")})])
    return Plano(uid, dur, esc.Capas(cap.fondo + medallas, cap.medio, ""), detras=sombra(280, 1252, 150) + sombra(750, 1262, 160),
                 actores=[(s, Encuadre(280, 1250, 0.73)), (l, Encuadre(750, 1260, 0.82))],
                 atmosfera=ceniza(18), rotulos=[rotulo("LOS SABIOS", 330, 66, caja="#3a5ab0", t=1.6)], vineta=0.6, t_foto=2.6)


def S019():
    """Primer plano: Sheik se baja la bufanda, un destello, y es la princesa Zelda."""
    uid, dur = "S019", DUR["S019"]
    t = 1.55
    antes = r(X0, -200, ANCHO, H + 400, "#1c2a5a") + rayos(512, 660, "#5a7ad0", 0.3, 14, dur) + atm.brillo(uid + "a", 512, 660, 560, 600, "#8aa8ff", 0.5)
    despues = r(X0, -200, ANCHO, H + 400, "#e08ab0") + rayos(512, 660, "#fff0c0", 0.45, 18, dur, 35) + atm.brillo(uid + "b", 512, 660, 600, 640, "#fff8d8", 0.9)
    fondo = antes + aparece(despues, t, 0.1)
    mano = QUIETO.con(brazo_b=((24, 50), (-158, 24)), mano_b="sujeta")
    baja = QUIETO.con(brazo_b=((30, 40), (-60, 80)), mano_b="sujeta", cabeza_baja=4)
    alerta = replace(cara.EXPRESIONES["determinacion"], parpado=0.04, parpado_inf=0.0, pupila=1.15)
    s = Actor(SHEIK, mano, Vista(giro=4), alerta, luz=1, borde="#8aa8ff", parpadeos=(0.5,),
              claves=[(0.25, {}), (0.9, {"expresion": "neutral"}), (t, {"pose": baja})])
    z = Actor(ZELDA_A, QUIETO, Vista(giro=4), "neutral", luz=1, borde="#ffe8a0", parpadeos=(2.6,),
              claves=[(t + 0.3, {}), (t + 0.9, {"expresion": "feliz", "pose": QUIETO.con(cabeza_ladeo=6)})])
    es = encuadrar("primer", s.esqueleto(), x=512, ajuste=0.68, dy=360)
    ez = encuadrar("primer", z.esqueleto(), x=512, ajuste=0.68, dy=360)
    cs = se_va(actor_suelto(uid, 0, s, es, dur), t, 0.12)
    cz = aparece(actor_suelto(uid, 1, z, ez, dur), t, 0.12)
    tela = p_("M -150 -40 Q 0 -10 150 -40 C 130 50 80 100 0 120 C -80 100 -130 50 -150 -40 Z", "#eef0f4", 8)
    cae = aparece(anim("translate", [0, t - 0.3, t + 0.7], ["0 0", "0 0", "210 700"], dur, en(512, 1000, anim("rotate", [t - 0.3, t + 0.7], ["0", "46"], dur, tela)), "0.5 0 0.8 0.6"), t - 0.05, 0.05)
    cuerpo = zoom(cs + cz, 512, 760, [0, t, t + 0.3, dur], [0.98, 1.06, 1.0, 1.06], dur, SUAVE)
    return Plano(uid, dur, esc.Capas(fondo), actores=[(cuerpo, None)],
                 delante=cae + destello(t - 0.2, "#ffffff", 1.0, 0.7) + aparece(chispas(19, 512, 700, 420, 460, 22), t),
                 atmosfera=atm.polvo(19, 34, "#fff6d0", 200, 1300, 0.9), rotulos=[rotulo("¡ES ZELDA!", 330, 100, caja="#d9578c", t=t + 0.35)],
                 vineta=0.55, t_foto=2.9)


def S020():
    """Sobre el hombro de Link: Zelda, y detrás de ella la sombra del disfraz que se desvanece."""
    uid, dur = "S020", DUR["S020"]
    cap = templo(uid, 1000, dur, True, 0.2)
    fantasma = figura(SHEIK, QUIETO.con(brazo_a=((10, 20), (-94, 24)), brazo_b=((8, 30), (-86, 42))), 800, 1110, 0.88, uid + "f", -12, "determinacion", respira=False)
    fantasma = silueta(fantasma, uid + "s", "#8aa8ff", 0.75, 0.5)
    fantasma = se_va(anim("translate", [0, dur], ["-30 0", "60 -30"], dur, fantasma, SUAVE), 1.3, 1.4)
    junta = QUIETO.con(brazo_a=((14, 24), (-30, 88)), brazo_b=((14, 24), (-30, 88)), cabeza_ladeo=-5)
    z = Actor(ZELDA_A, junta, Vista(giro=-12), "tristeza", (-0.5, 0.2),
              claves=[(0.7, {}), (1.4, {"expresion": "feliz", "mirada": (-0.6, -0.2), "pose": junta.con(cabeza_ladeo=7)})])
    l = Actor(LINK_A, QUIETO, Vista(giro=150), "neutral", luz=1, borde="#ffe0a0", parpadeos=(), penumbra=0.18,
              claves=[(1.1, {}), (1.7, {"pose": QUIETO.con(cabeza_baja=10, cabeza_ladeo=5)})])
    return Plano(uid, dur, cap, detras=fantasma + sombra(560, 1215, 180), actores=[(z, Encuadre(565, 1215, 0.93)), (l, Encuadre(272, 1640, 1.3))],
                 atmosfera=atm.polvo(20, 30, "#fff0c0", 200, 1300, 0.9), vineta=0.65, t_foto=1.6)


def S021():
    """Acción: Link y Zelda derrotan a Ganon; después, la ocarina azul lo envuelve y lo devuelve al pasado."""
    uid, dur = "S021", DUR["S021"]
    t = 2.0
    # primera mitad: el golpe
    cap = ruinas(uid, 1020, dur, False, 21)
    g = figura(GANON, POSES["manos_arriba"].con(torso=-10), 0, 0, 1.0, uid + "g", 0, "dolor", respira=False)
    bestia = silueta(g, uid + "s", "#2a0818", 1, 0.72)
    cae = en(512, 1010, anim("translate", [0, 0.8, 1.7], ["0 0", "0 0", "0 140"], dur,
                             zoom(bestia, 0, -200, [0, 0.8, 1.7], [1.02, 1.08, 0.5], dur, SUAVE)))
    sube = EMPUNA.con(brazo_b=((70, 20), (150, 10)), objeto="espada_alta", torso=-4)
    golpe = sube.con(brazo_b=((20, 66), (30, 96)), objeto="espada", torso=18, pierna_b=((8, 40), (6, 4)))
    l = Actor(LINK_A, golpe.con(objeto="espada_alta"), Vista(giro=34), "furia", luz=1, borde="#fff6b0",
              claves=[(0.05, {"pose": sube}), (0.45, {}), (0.8, {"pose": golpe.con(objeto="espada_alta")})])
    z = Actor(ZELDA_A, QUIETO, Vista(giro=-34), "determinacion", luz=-1, borde="#fff6b0",
              claves=[(0.1, {}), (0.45, {"pose": QUIETO.con(brazo_a=((60, 56), (96, 66)), brazo_b=((60, 56), (96, 66)), mano_a="abierta", mano_b="abierta", torso=8)})])
    lc = anim("translate", [0, 0.45, 0.8], ["-60 0", "-60 0", "30 -20"], dur, actor_suelto(uid, 0, l, Encuadre(240, 1270, 0.7), dur), SUAVE)
    zenc = Encuadre(800, 1270, 0.66)
    zc = actor_suelto(uid, 1, z, zenc, dur)
    q0 = [zenc.punto(z.esqueleto().marca(m)) for m in ("mano_a", "mano_b")]
    zx, zy = (q0[0][0] + q0[1][0]) / 2, (q0[0][1] + q0[1][1]) / 2
    haz = f"M {f(zx)} {f(zy)} L 524 720"
    rayo_luz = aparece(p_(haz, borde=38, color="#ffd45a") + p_(haz, borde=16, color="#fffbe0")
                       + atm.brillo(uid + "r", 524, 720, 210, 210, "#fff6b0", 1) + atm.brillo(uid + "m", zx, zy, 90, 90, "#fff6b0", 1), 0.45, 0.2)
    uno = (cap.fondo + cap.medio + cae + rayo_luz + sombra(270, 1272, 120) + sombra(800, 1272, 120) + lc + zc
           + aparece(chispas(21, 512, 560, 260, 240, 20), 0.8) + destello(0.85, "#ffffff", 0.95, 0.5))
    # segunda mitad: Zelda toca la ocarina y Link vuelve a ser niño
    cielo2 = r(X0, -200, ANCHO, H + 400, "#163a7a") + rayos(512, 760, "#8fd8ff", 0.35, 16, dur, 60) + atm.brillo(uid + "b", 512, 800, 620, 700, "#bfeaff", 0.75)
    toca = QUIETO.con(brazo_a=((34, 62), (-92, 132)), brazo_b=((34, 62), (-92, 132)), mano_a="sujeta", mano_b="sujeta", cabeza_baja=6)
    z2 = Actor(ZELDA_A, toca, Vista(giro=20), replace(cara.EXPRESIONES["neutral"], parpado=0.9), parpadeos=())
    ze = Encuadre(285, 1330, 0.96)
    q = [ze.punto(z2.esqueleto().marca(m)) for m in ("mano_a", "mano_b")]
    cab = z2.esqueleto().proy(z2.esqueleto().cabeza3)
    bx, by = ze.punto((cab[0] + 30, cab[1] + 80))
    oca = en(bx, by, ocarina(0.8))
    la = Actor(LINK_A, QUIETO.con(cabeza_baja=-8), Vista(giro=-22), "tristeza", (-0.6, 0), parpadeos=())
    ln = Actor(LINK_N, QUIETO.con(cabeza_baja=-8), Vista(giro=-22), "sorpresa", (-0.6, 0), parpadeos=())
    cambio = 2.95
    le = Encuadre(718, 1250, 0.88)
    adulto = se_va(actor_suelto(uid, 2, la, le, dur), cambio, 0.2)
    nino = aparece(actor_suelto(uid, 3, ln, Encuadre(718, 1250, 0.7), dur), cambio, 0.2)
    aros = ""
    for i in range(4):
        aro = f'<ellipse rx="190" ry="46" fill="none" stroke="#dff6ff" stroke-width="12"/>'
        aros += en(718, 0, f'<g>{ciclo("translate", ["0 1250", "0 620"], 1.6, i * 0.4, "0 0 1 1")}{aro}</g>')
    dos = (cielo2 + aros + adulto + nino + actor_suelto(uid, 4, z2, ze, dur) + oca
           + notas(dur, (q[0][0] + q[1][0]) / 2 + 40, q[0][1] - 80, t + 0.2) + chispas(22, 718, 900, 220, 380, 18, "#e8fbff")
           + destello(cambio - 0.1, "#dff6ff", 0.9, 0.5))
    todo = se_va(uno, t, 0.2) + aparece(dos, t, 0.2)
    return Plano(uid, dur, esc.Capas(""), delante=todo, atmosfera=atm.polvo(21, 34, "#fff0c0", 200, 1300, 0.9),
                 rotulos=[se_va(rotulo("GANON CAE", 330, 84, caja=ROJO, t=0.9), t, 0.1), rotulo("AL PASADO", 330, 84, caja="#3a6ac0", t=t + 0.2)],
                 vineta=0.55, t_foto=3.5)


def S022():
    """Primer plano: Link, niño otra vez en el bosque, mira a cámara con Navi."""
    uid, dur = "S022", DUR["S022"]
    cap = bosque(uid, 960, dur)
    a = Actor(LINK_N, QUIETO.con(cabeza_baja=8), Vista(giro=-10), replace(cara.EXPRESIONES["neutral"], parpado=0.95), (0, 0),
              luz=1, borde="#fff0a0", parpadeos=(3.3,),
              claves=[(0.3, {}), (0.8, {"expresion": "neutral", "pose": QUIETO}), (1.5, {"mirada": (0.8, -0.3), "expresion": "feliz", "pose": QUIETO.con(cabeza_ladeo=7)}),
                      (2.3, {}), (2.8, {"mirada": (0, 0), "pose": QUIETO.con(cabeza_ladeo=-6)})])
    enc = encuadrar("primer", a.esqueleto(), x=500, ajuste=0.62, dy=420)
    cuerpo = zoom(actor_suelto(uid, 0, a, enc, dur), 500, 850, [0, dur], [1.0, 1.1], dur, SUAVE)
    hada = navi(uid, 0, 0, dur, 0.95, [(1010, 420), (790, 590), (810, 560)], [0, 1.2, dur])
    return Plano(uid, dur, cap, actores=[(cuerpo, None)], delante=hada,
                 atmosfera=atm.polvo(23, 40, "#fff6a0", 200, 1300, 0.9),
                 rotulos=[rotulo("¿TÚ VOLVERÍAS?", 330, 78, caja=VERDE, t=2.2)], vineta=0.55, t_foto=3.0)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 23)}


# ================================================================ hojas de reparto

HOJAS = ("link", "zelda", "sheik", "ganondorf", "arbol_deku", "navi")


def hoja_personaje(nombre):
    suelo = 1270
    fondo = "#f1e8d8"

    def una(p, x, s, uid, giro=8, expr="determinacion", pose=QUIETO):
        return sombra(x, suelo + 10, 170 * s, 0.2) + figura(p, pose, x, suelo, s, uid, giro, expr)

    if nombre == "link":
        cuerpo = una(LINK_N, 290, 0.92, "hln", 12, "feliz") + una(LINK_A, 720, 1.14, "hla", -12)
        cuerpo += en(512, 330, ocarina(1.3))
    elif nombre == "zelda":
        cuerpo = una(ZELDA_N, 300, 0.9, "hzn", 12, "feliz") + una(ZELDA_A, 718, 1.08, "hza", -12, "neutral")
    elif nombre == "sheik":
        cuerpo = una(SHEIK, 512, 1.25, "hsh", 10)
    elif nombre == "ganondorf":
        cuerpo = una(GANON, 512, 1.22, "hga", 8, "desprecio", POSES["decidido"])
    elif nombre == "arbol_deku":
        cuerpo = deku(505, 1220, 0.78, "had", 4.0, False)
    else:
        fondo = "#1d3a5a"
        cuerpo = navi("hnv", 512, 700, 4.0, 3.0)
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
            print(k, "ok", flush=True)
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
