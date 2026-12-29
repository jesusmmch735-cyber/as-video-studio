"""
Cabeza y cara. Todo se coloca por longitud sobre una esfera, así que el mismo
código da frente, tres cuartos, perfil y espalda. Las expresiones son números,
no dibujos distintos: por eso se puede pasar de una a otra interpolando.

Coordenadas de la cabeza: centro (0,0), radio ~100, +y abajo.
"""
import math
from dataclasses import dataclass, replace

from .base import N, G, T, TINTA, f, suave, oscuro, claro, mezcla, ciclo_attr, transforma


@dataclass(frozen=True)
class Expresion:
    ceja_int: float = 0      # altura del extremo interior (+ baja)
    ceja_ext: float = 0
    ceja_arco: float = 6
    parpado: float = 0.12    # cierre del párpado superior (0..1)
    parpado_ang: float = 0   # + baja el lado interior (rabia), - el exterior (pena)
    parpado_inf: float = 0   # sube el párpado inferior
    pupila: float = 1.0
    boca_ancho: float = 27
    comisura_a: float = 0    # + cae
    comisura_b: float = 0
    boca_arriba: float = 0   # curva del labio superior
    boca_abajo: float = 0    # curva del inferior; la diferencia abre la boca
    dientes: float = 0       # 0..1
    apretados: float = 0
    ceno: float = 0
    frente: float = 0
    surcos: float = 0
    sudor: float = 0
    lagrima: float = 0


EXPRESIONES = {
    "neutral": Expresion(),
    "feliz": Expresion(ceja_int=-8, ceja_ext=-6, ceja_arco=12, parpado=0.06, parpado_inf=0.34,
                       boca_ancho=40, comisura_a=-12, comisura_b=-12, boca_arriba=-4,
                       boca_abajo=26, dientes=1),
    "furia": Expresion(ceja_int=22, ceja_ext=-14, ceja_arco=2, parpado=0.2, parpado_ang=0.5,
                       parpado_inf=0.2, pupila=0.8, boca_ancho=42, comisura_a=10, comisura_b=8,
                       boca_arriba=-14, boca_abajo=20, dientes=1, apretados=1, ceno=1, surcos=1),
    "miedo": Expresion(ceja_int=-22, ceja_ext=6, ceja_arco=4, parpado=0, pupila=0.55,
                       boca_ancho=30, comisura_a=8, comisura_b=8, boca_arriba=-12, boca_abajo=24,
                       dientes=0.5, frente=1, sudor=1),
    "tristeza": Expresion(ceja_int=-16, ceja_ext=10, ceja_arco=2, parpado=0.3, parpado_ang=-0.35,
                          boca_ancho=23, comisura_a=9, comisura_b=9, boca_arriba=-3, boca_abajo=-3,
                          lagrima=1),
    "sorpresa": Expresion(ceja_int=-20, ceja_ext=-18, ceja_arco=14, parpado=0, pupila=0.75,
                          boca_ancho=20, boca_arriba=-18, boca_abajo=28, frente=1),
    "desprecio": Expresion(ceja_int=10, ceja_ext=-6, parpado=0.45, boca_ancho=28, comisura_a=3,
                           comisura_b=-13, surcos=0.6),
    "determinacion": Expresion(ceja_int=13, ceja_ext=-6, ceja_arco=2, parpado=0.24,
                               parpado_ang=0.28, parpado_inf=0.12, boca_ancho=29, comisura_a=4,
                               comisura_b=2, ceno=0.6),
    "dolor": Expresion(ceja_int=-6, ceja_ext=14, ceja_arco=-4, parpado=0.55, parpado_ang=-0.1,
                       parpado_inf=0.4, boca_ancho=38, comisura_a=14, comisura_b=12,
                       boca_arriba=-9, boca_abajo=19, dientes=1, apretados=1, ceno=1,
                       surcos=1, lagrima=1),
}


def expresion(e):
    return e if isinstance(e, Expresion) else EXPRESIONES[e]


def mezcla_expresion(a, b, t):
    a, b = expresion(a), expresion(b)
    return replace(a, **{k: getattr(a, k) + (getattr(b, k) - getattr(a, k)) * t
                         for k in a.__dataclass_fields__})


def _proy(lon, psi, r=94):
    """(x en pantalla, aplastamiento horizontal, visible) de un punto de la cara."""
    a = lon + psi
    return r * math.sin(a), max(0.12, math.cos(a)), 1 if math.cos(a) > 0.17 else 0


# Silueta: 14 puntos de frente y de perfil (mirando a la derecha), en el mismo
# orden (desde la coronilla, sentido horario) para poder interpolar.
_PERFIL = [(2, -108), (58, -94), (90, -56), (96, -20), (88, 4), (93, 34), (90, 58), (86, 80),
           (68, 102), (20, 92), (-32, 66), (-82, 34), (-102, -20), (-70, -84)]


def _frente(mandibula):
    j, m, c = {"cuadrada": (90, 66, 40), "redonda": (92, 60, 46), "fina": (83, 55, 24)}[mandibula]
    return [(0, -108), (58, -93), (90, -56), (101, -12), (97, 22), (j, 56), (j - 15, m + 18),
            (c, 103), (0, 109), (-c, 103), (-j + 15, m + 18), (-j, 56), (-99, -8), (-80, -74)]


def silueta(psi, mandibula):
    fr = _frente(mandibula)
    # el perfil tiene sus propios índices 7..9 (mentón y mandíbula)
    w = abs(math.sin(psi)) ** 1.4
    sgn = 1 if math.sin(psi) >= 0 else -1
    pf = _PERFIL
    if sgn < 0:
        pf = [(-x, y) for x, y in [_PERFIL[0]] + _PERFIL[:0:-1]]
    return [(a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w) for a, b in zip(fr, pf)]


# ---------------------------------------------------------------- pelo

_PELOS = {  # (grosor arriba, altura de la línea de la frente, patilla)
    "corto": (9, -66, 2), "rapado": (3, -68, 4), "engominado": (20, -70, 2),
    "raya": (15, -60, 6), "puntas": (8, -60, 0), "rizos": (20, -58, 6),
    "melena": (18, -56, 40), "calvo": (0, -96, 8),
}


def _casquete(estilo, psi, mandibula):
    grosor, linea, patilla = _PELOS[estilo]
    sil = silueta(psi, mandibula)
    orden = [11, 12, 13, 0, 1, 2, 3]           # de la sien izquierda a la derecha
    fuera = []
    for n, i in enumerate(orden):
        x, y = sil[i]
        if n in (0, 6):
            y = min(y, patilla)
        largo = math.hypot(x, y + 10) or 1
        g = grosor * (1.0 if n not in (0, 6) else 0.25) + 1
        if estilo == "puntas" and n not in (0, 6):
            g = grosor
        fuera.append((x + x / largo * g, y + (y + 10) / largo * g))
    dentro = []
    der, izq = sil[3][0], sil[12][0]
    for k, u in enumerate((0.94, 0.78, 0.4, 0.0, -0.4, -0.78, -0.94)):
        x = der * u if u > 0 else -izq * u
        lon = math.asin(max(-1, min(1, u))) - psi
        lon = math.atan2(math.sin(lon), math.cos(lon))
        if abs(lon) > 2.55:
            y = 66.0                                  # nuca
        elif abs(lon) > 2.0:
            y = 36.0
        elif abs(lon) > 1.15:
            y = patilla + 4
        else:
            y = linea + 24 * (abs(lon) / 1.15) ** 3
            if estilo in ("corto", "rapado"):
                y += (-7 if k in (2, 4) else 0)       # entradas
            if estilo == "raya":
                y += (20 if k in (1, 2) else -4)
            if estilo == "engominado":
                y -= 6
        if estilo == "puntas" and abs(lon) <= 1.15:
            y += (-10, 14, -14, 16, -12, 12, -8)[k]
        dentro.append((x, y))
    if estilo == "puntas":
        # picos entre cada dos puntos: pelo en punta y no una capucha
        picos = []
        for i, (a, b) in enumerate(zip(fuera, fuera[1:])):
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            largo = math.hypot(mx, my + 10) or 1
            alto = (6, 34, 14, 40, 18, 30, 6)[i % 7]
            picos += [a, (mx + mx / largo * alto, my + (my + 10) / largo * alto)]
        fuera = picos + [fuera[-1]]
    pts = fuera + dentro
    return suave(pts, tension=0.5 if estilo == "puntas" else 0.85)


def pelo_detras(p, psi):
    estilo, color = p.pelo
    s = math.sin(psi)
    if estilo == "melena":
        pts = [(-104 - 8 * s, -40), (-60, -112), (20 - 10 * s, -126), (90, -92), (110 - 8 * s, -20),
               (122 - 30 * s, 90), (92 - 40 * s, 130), (40 - 40 * s, 112), (-40 - 30 * s, 116),
               (-96 - 30 * s, 134), (-122 - 24 * s, 88)]
        return N("path", d=suave(pts), fill=oscuro(color, 0.18), stroke=TINTA, stroke_width=7)
    return G()


def pelo_delante(p, psi, o):
    estilo, color = p.pelo
    d = _casquete(estilo, psi, p.mandibula)
    hijos = []
    if estilo == "calvo":
        hijos.append(N("path", d=d, fill=color, stroke="none", opacity=0.25))
        return G(*hijos)
    hijos.append(N("path", d=d, fill=color, stroke=TINTA, stroke_width=o, stroke_linejoin="round",
                   opacity=0.82 if estilo == "rapado" else 1))
    s = math.sin(psi)
    if estilo == "rizos":
        for i, (x, y) in enumerate([(-86, -66), (-66, -94), (-36, -112), (0, -118), (36, -112),
                                    (66, -94), (88, -66), (-46, -74), (-8, -86), (32, -80)]):
            hijos.append(N("circle", cx=x + 8 * s, cy=y, r=25 if i < 7 else 20, fill=color,
                           stroke=TINTA, stroke_width=o * 0.6))
    mechas = (f"M {f(-52 + 30 * s)} -92 Q {f(-10 + 30 * s)} -112 {f(34 + 30 * s)} -100 "
              f"M {f(-70 + 20 * s)} -76 Q {f(-48 + 20 * s)} -92 {f(-28 + 20 * s)} -94")
    if estilo in ("engominado", "raya", "melena", "corto", "puntas"):
        hijos.append(N("path", d=mechas, fill="none", stroke=claro(color, 0.3),
                       stroke_width=o * 0.8, stroke_linecap="round", opacity=0.7))
    return G(*hijos)


# ---------------------------------------------------------------- ojos, cejas, boca

def _ojo(lado, psi, e, p, mirada, uid, o, parpadeo):
    cx, k, vis = _proy(lado * 0.43, psi, 85 - 12 * abs(math.sin(psi)))
    cy = -6
    rx, ry = 25 * k, 23
    abre = 1 + max(0, 0.9 - e.pupila) * 0.35   # con miedo los ojos se agrandan
    ry *= abre
    xi, xo = cx - lado * rx, cx + lado * rx     # interior / exterior
    cierre = max(0, min(1, e.parpado))
    yi = cy - ry * 1.3 + (cierre + e.parpado_ang * 0.6) * 2 * ry
    yo = cy - ry * 1.3 + (cierre - e.parpado_ang * 0.4) * 2 * ry
    yb = cy + ry * 1.28 - e.parpado_inf * ry * 1.5
    medio = (xi + xo) / 2
    d = (f"M {f(xi)} {f(cy)} C {f(xi)} {f(yi)} {f(medio - lado * rx * 0.4)} {f(yi)} {f(medio)} {f((yi + yo) / 2)} "
         f"C {f(medio + lado * rx * 0.5)} {f(yo)} {f(xo)} {f(yo)} {f(xo)} {f(cy)} "
         f"C {f(xo)} {f(yb)} {f(xi)} {f(yb)} {f(xi)} {f(cy)} Z")
    borde = (f"M {f(xi)} {f(cy)} C {f(xi)} {f(yi)} {f(medio - lado * rx * 0.4)} {f(yi)} {f(medio)} {f((yi + yo) / 2)} "
             f"C {f(medio + lado * rx * 0.5)} {f(yo)} {f(xo)} {f(yo)} {f(xo)} {f(cy)}")
    ix = cx + mirada[0] * 10 * k
    iy = cy + mirada[1] * 8 + (cierre - 0.15) * 7
    ir = 13 * e.pupila ** 0.5
    cid = f"{uid}o{lado + 1}"
    ojo = G(
        N("clipPath", [N("path", d=d)], id=cid),
        N("path", d=d, fill="#fbf8f0", stroke=TINTA, stroke_width=o * 0.55),
        G(N("ellipse", cx=ix, cy=iy, rx=ir * (0.45 + 0.55 * k), ry=ir, fill=p.ojos,
            stroke=TINTA, stroke_width=o * 0.35),
          N("ellipse", cx=ix, cy=iy, rx=6.5 * e.pupila * (0.45 + 0.55 * k), ry=6.5 * e.pupila, fill=TINTA),
          N("circle", cx=ix - 4.5, cy=iy - 5, r=3.6, fill="#ffffff"),
          N("path", d=borde, fill="none", stroke=TINTA, stroke_width=14, opacity=0.18),
          clip_path=f"url(#{cid})"),
        N("path", d=borde, fill="none", stroke=TINTA, stroke_width=o * 1.15, stroke_linecap="round"),
        opacity=vis)
    if not parpadeo:
        return ojo
    tiempos, dur = parpadeo
    ts, vs = [0.0], ["1 1"]
    for t in tiempos:
        ts += [t, t + 0.07, t + 0.19]
        vs += ["1 1", "1 0.06", "1 1"]
    interior = G(ojo, transform=f"translate({f(-cx)} {cy * -1})")
    escala = G(interior, extra=transforma("scale", ts, vs, dur))
    return G(escala, transform=f"translate({f(cx)} {cy})")


def _ceja(lado, psi, e, color, o):
    cx, k, vis = _proy(lado * 0.43, psi, 87 - 12 * abs(math.sin(psi)))
    xi, xo = cx - lado * 27 * k, cx + lado * 29 * k
    yi, yo = -40 + e.ceja_int, -41 + e.ceja_ext
    ym = (yi + yo) / 2 - e.ceja_arco
    medio = (xi + xo) / 2
    d = (f"M {f(xi)} {f(yi - 8)} Q {f(medio)} {f(ym - 11)} {f(xo)} {f(yo - 2)} "
         f"Q {f(xo + lado * 3)} {f(yo + 3)} {f(xo - lado * 3)} {f(yo + 4)} "
         f"Q {f(medio)} {f(ym + 4)} {f(xi)} {f(yi + 9)} Q {f(xi - lado * 6)} {f(yi)} {f(xi)} {f(yi - 8)} Z")
    return N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 0.45,
             stroke_linejoin="round", opacity=vis)


def _boca(psi, e, piel, uid, o):
    cx, k, vis = _proy(0, psi, 86)
    w = e.boca_ancho * (0.55 + 0.45 * k)
    y = 58
    a = (cx - w, y + e.comisura_a)
    b = (cx + w, y + e.comisura_b)
    arr, aba = y + e.boca_arriba, y + e.boca_abajo
    d = (f"M {f(a[0])} {f(a[1])} C {f(a[0] + w * .35)} {f(arr)} {f(b[0] - w * .35)} {f(arr)} {f(b[0])} {f(b[1])} "
         f"C {f(b[0] - w * .25)} {f(aba + 3)} {f(a[0] + w * .25)} {f(aba + 3)} {f(a[0])} {f(a[1])} Z")
    ym = (y + (e.comisura_a + e.comisura_b) / 2) * 0.25 + arr * 0.75
    yn = (y + (e.comisura_a + e.comisura_b) / 2) * 0.25 + (aba + 3) * 0.75
    alto = max(0.0, yn - ym)
    cid = f"{uid}b"
    dent = e.dientes
    juntos = e.apretados
    h_sup = alto * (0.36 + 0.16 * juntos) * dent
    rejilla = "".join(f"M {f(cx + dx * w)} {f(ym - 6)} L {f(cx + dx * w)} {f(yn + 6)} "
                      for dx in (-0.55, -0.19, 0.19, 0.55))
    rejilla += f"M {f(a[0])} {f((ym + yn) / 2)} Q {f(cx)} {f((ym + yn) / 2 - 3)} {f(b[0])} {f((ym + yn) / 2)}"
    return G(
        N("clipPath", [N("path", d=d)], id=cid),
        N("path", d=d, fill="#4a1622"),
        G(N("rect", x=cx - w - 4, y=ym - 8, width=2 * w + 8, height=8 + h_sup, fill="#fbf7ea"),
          N("rect", x=cx - w - 4, y=yn - h_sup * 0.8, width=2 * w + 8, height=h_sup * 0.8 + 8, fill="#efe9d8"),
          N("ellipse", cx=cx, cy=yn + 4, rx=w * 0.55, ry=alto * 0.34, fill="#c95466",
            opacity=1 - juntos),
          N("path", d=rejilla, fill="none", stroke="#6d5560", stroke_width=o * 0.35,
            opacity=juntos),
          clip_path=f"url(#{cid})"),
        N("path", d=d, fill="none", stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round"),
        N("path", d=f"M {f(cx - w * .5)} {f(aba + 16)} Q {f(cx)} {f(aba + 21)} {f(cx + w * .5)} {f(aba + 16)}",
          fill="none", stroke=oscuro(piel, 0.34), stroke_width=o * 0.55, stroke_linecap="round"),
        opacity=vis)


def _nariz(psi, piel, o):
    s, c = math.sin(psi), math.cos(psi)
    x = 82 * s
    lado = 1 if s >= 0 else -1
    punta = x + 30 * s + 3 * lado
    d = (f"M {f(x - 2 * lado)} -8 C {f(x + 6 * s)} 6 {f(punta)} 16 {f(punta)} 27 "
         f"C {f(punta)} 37 {f(x + 4 * s)} 36 {f(x - 11 * lado)} 34")
    return G(N("path", d=d + " Z", fill=piel, stroke="none", opacity=1 if c > -0.2 else 0),
             N("path", d=d, fill="none", stroke=TINTA, stroke_width=o * 0.8,
               stroke_linecap="round", opacity=1 if c > -0.2 else 0))


def _oreja(lado, psi, piel, o):
    a = lado * math.pi / 2 + psi
    x = 101 * math.sin(a) * (0.99 if abs(math.sin(psi)) < 0.5 else 0.35)
    k = 0.55 + 0.25 * abs(math.sin(psi))
    x -= 28 * math.sin(psi)
    y = 6
    return G(N("ellipse", cx=x, cy=y, rx=17 * k, ry=25, fill=piel, stroke=TINTA, stroke_width=o),
             N("path", d=f"M {f(x + lado * 5 * k)} {y - 13} Q {f(x - lado * 11 * k)} {y - 4} {f(x + lado * 2 * k)} {y + 13}",
               fill="none", stroke=oscuro(piel, 0.4), stroke_width=o * 0.6, stroke_linecap="round"))


def _barba(p, psi, e):
    if not p.barba:
        return G()
    s = math.sin(psi)
    color = p.pelo[1] if p.barba != "sombra" else mezcla(p.pelo[1], p.piel, 0.15)
    cx = 80 * s
    y_boca = 58 + e.boca_abajo * 0.7
    if p.barba == "perilla":
        d = suave([(cx - 34, y_boca + 8), (cx, y_boca + 14), (cx + 34, y_boca + 8), (cx + 20, 112), (cx - 20, 112)])
        return N("path", d=d, fill=color)
    d = suave([(-118, 0), (-86, 16), (cx - 46, 42), (cx - 20, 36), (cx, 42), (cx + 20, 36),
               (cx + 46, 42), (86, 16), (118, 0), (120, 140), (-120, 140)])
    hueco = suave([(cx - 40, 56), (cx, 46), (cx + 40, 56), (cx + 30, y_boca + 16), (cx - 30, y_boca + 16)])
    return N("path", d=d + " " + hueco, fill=color, fill_rule="evenodd",
             opacity=0.27 if p.barba == "sombra" else 1)


def _accesorios(p, psi, o):
    hijos = []
    s = math.sin(psi)
    ac = p.accesorios
    if "cicatriz" in ac:
        x, k, vis = _proy(0.55, psi, 96)
        hijos.append(N("path", d=f"M {f(x + 4 * k)} -56 Q {f(x + 14 * k)} -46 {f(x + 17 * k)} -34",
                       fill="none", stroke="#a9654f", stroke_width=o * 0.75,
                       stroke_linecap="round", opacity=vis))
    if "gafas" in ac or "gafas_sol" in ac:
        sol = "gafas_sol" in ac
        for lado in (-1, 1):
            x, k, vis = _proy(lado * 0.43, psi)
            hijos.append(N("rect", x=x - 33 * k, y=-30, width=66 * k, height=48, rx=18,
                           fill="#161624" if sol else "#cfe4ff", fill_opacity=1 if sol else 0.18,
                           stroke=TINTA, stroke_width=o, opacity=vis))
        hijos.append(N("path", d=f"M {f(80 * s - 9)} -10 Q {f(80 * s)} -18 {f(80 * s + 9)} -10",
                       fill="none", stroke=TINTA, stroke_width=o))
    if "gorra" in ac:
        hijos.append(N("path", d="M -108 -46 C -110 -150 110 -150 108 -46 Z", fill="#8c2f33",
                       stroke=TINTA, stroke_width=o * 1.2))
        hijos.append(N("path", d=f"M {f(-70 + 70 * s)} -52 Q {f(130 * s)} -66 {f(70 + 70 * s)} -52 "
                                 f"Q {f(110 * s)} -24 {f(-70 + 70 * s)} -52 Z", fill="#6e2428",
                       stroke=TINTA, stroke_width=o))
    if "gorro" in ac:
        hijos.append(N("path", d="M -110 -44 C -116 -168 116 -168 110 -44 Q 0 -72 -110 -44 Z",
                       fill="#3b4a63", stroke=TINTA, stroke_width=o * 1.2))
    return G(*hijos)


def cabeza(p, psi, expr, mirada, uid, o, luz=-1, parpadeo=None, baja=0.0, psi_ref=None):
    """La cabeza completa. `psi` en radianes (0 de frente, +π/2 mira a la derecha)."""
    # qué va delante y qué detrás no puede cambiar entre poses clave
    psi_ref = psi if psi_ref is None else psi_ref
    e = expresion(expr)
    sil = suave(silueta(psi, p.mandibula))
    cid = f"{uid}c"
    ceja = oscuro(p.pelo[1], 0.25) if p.pelo[0] != "puntas" else oscuro(p.pelo[1], 0.35)
    frontal = 1 if math.cos(psi) > 0.2 else 0
    cx = 80 * math.sin(psi)
    dy = baja * 0.9      # mentón abajo: los rasgos bajan y asoma más frente

    orejas_detras, orejas_delante = [], []
    for lado in (-1, 1):
        delante = math.cos(lado * math.pi / 2 + psi_ref) > 0.3
        (orejas_delante if delante else orejas_detras).append(_oreja(lado, psi, p.piel, o))

    arrugas = [
        N("path", d=f"M {f(cx - 9)} -52 Q {f(cx - 3)} -40 {f(cx - 8)} -30 M {f(cx + 9)} -52 Q {f(cx + 3)} -40 {f(cx + 8)} -30",
          fill="none", stroke=oscuro(p.piel, 0.42), stroke_width=o * 0.7, stroke_linecap="round", opacity=e.ceno * frontal),
        N("path", d=f"M {f(cx - 34)} -66 Q {f(cx)} -74 {f(cx + 34)} -66",
          fill="none", stroke=oscuro(p.piel, 0.34), stroke_width=o * 0.55, stroke_linecap="round", opacity=e.frente * frontal),
        N("path", d=f"M {f(cx - 24)} 30 Q {f(cx - 40)} 40 {f(cx - 45)} 60 M {f(cx + 24)} 30 Q {f(cx + 40)} 40 {f(cx + 45)} 60",
          fill="none", stroke=oscuro(p.piel, 0.34), stroke_width=o * 0.6, stroke_linecap="round", opacity=e.surcos * frontal),
    ]
    if "ojeras" in p.accesorios:
        for lado in (-1, 1):
            x, k, vis = _proy(lado * 0.43, psi)
            arrugas.append(N("path", d=f"M {f(x - 20 * k)} 18 Q {f(x)} 30 {f(x + 20 * k)} 18", fill="none",
                             stroke="#7d5a78", stroke_width=o * 1.2, stroke_linecap="round", opacity=0.6 * vis))

    gotas = []
    xs, _, vs = _proy(-0.95, psi, 90)
    gota = "M 0 -16 C 4 -6 11 0 11 7 C 11 14 6 18 0 18 C -6 18 -11 14 -11 7 C -11 0 -4 -6 0 -16 Z"
    gotas.append(G(G(N("path", d=gota, fill="#bfe3ff", stroke=TINTA, stroke_width=o * 0.5),
                     extra=ciclo_attr("opacity", [0, 1, 1, 0], 1.5)
                     + '<animateTransform attributeName="transform" type="translate" dur="1.5s" '
                       'repeatCount="indefinite" calcMode="spline" keyTimes="0;1" '
                       'keySplines="0.55 0 0.85 0.4" values="0 -6;0 34"/>'),
                   transform=f"translate({f(xs)} -34)", opacity=e.sudor * vs))
    xl, kl, vl = _proy(0.5, psi, 92)
    gotas.append(G(N("path", d=f"M {f(xl)} 18 Q {f(xl + 8)} 44 {f(xl + 3)} 70", fill="none", stroke="#d5efff",
                     stroke_width=7, stroke_linecap="round", stroke_dasharray="80", opacity=0.85,
                     extra='<animate attributeName="stroke-dashoffset" dur="1.6s" begin="0.5s" fill="freeze" '
                           'calcMode="spline" keyTimes="0;1" keySplines="0.65 0 0.35 1" values="80;0"/>'),
                   N("ellipse", cx=xl + 3, cy=71, rx=6, ry=8, fill="#d5efff", stroke=TINTA, stroke_width=1.5,
                     extra='<animate attributeName="opacity" dur="1.9s" fill="freeze" keyTimes="0;0.8;1" values="0;0;1"/>'),
                   opacity=e.lagrima * vl))

    sombra_x = -luz * 58
    return G(
        *orejas_detras,
        N("path", d=sil, fill=p.piel),
        N("clipPath", [N("path", d=sil)], id=cid),
        G(N("path", d=f"M {f(sombra_x)} -130 C {f(sombra_x * 0.25)} -50 {f(sombra_x * 0.5)} 60 {f(sombra_x * -0.4)} 130 "
                      f"L {f(-luz * 180)} 130 L {f(-luz * 180)} -130 Z", fill=oscuro(p.piel, 0.2), opacity=0.75),
          N("ellipse", cx=cx - 52, cy=34, rx=19, ry=11, fill="#e0706a", opacity=0.16 * frontal),
          N("ellipse", cx=cx + 52, cy=34, rx=19, ry=11, fill="#e0706a", opacity=0.16 * frontal),
          *([_barba(p, psi, e)] if math.cos(psi_ref) > -0.3 else []),
          clip_path=f"url(#{cid})"),
        N("path", d=sil, fill="none", stroke=TINTA, stroke_width=o * 1.15, stroke_linejoin="round"),
        T("translate", f"0 {f(dy)}",
          *arrugas,
          _ojo(-1, psi, e, p, mirada, uid, o, parpadeo),
          _ojo(1, psi, e, p, mirada, uid, o, parpadeo),
          _ceja(-1, psi, e, ceja, o), _ceja(1, psi, e, ceja, o),
          _boca(psi, e, p.piel, uid, o),
          _nariz(psi, p.piel, o),
          *gotas),
        *(orejas_delante if p.pelo[0] == "melena" else []),
        pelo_delante(p, psi, o),
        *([] if p.pelo[0] == "melena" else orejas_delante),
        _accesorios(p, psi, o))


