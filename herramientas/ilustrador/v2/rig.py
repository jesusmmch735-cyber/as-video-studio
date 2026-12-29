"""
Esqueleto en 3D y dibujo del cuerpo.

La pose da ángulos; con ellos salen puntos en 3D que se giran (la vista), se
inclinan (picado / contrapicado) y se proyectan con un poco de perspectiva.
De ahí salen gratis los escorzos, los perfiles y la espalda.

Sistema: x a la derecha de la pantalla (de frente), y arriba, z hacia la
cámara. Los pies están en el origen y la figura mide ~725.
"""
import math
from dataclasses import dataclass, field

from .base import N, G, T, TINTA, SUAVE, f, suave, capsula, union, oscuro, claro, lerp
from . import cara, manos
from .poses import Pose

D_CAMARA = 1500.0


def _rad(g):
    return math.radians(g)


def _dir(lado, ang):
    abre, avanza = _rad(ang[0]), _rad(ang[1])
    return (lado * math.sin(abre) * math.cos(avanza), -math.cos(abre) * math.cos(avanza), math.sin(avanza))


def _mas(a, b, k=1.0):
    return (a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k)


@dataclass
class Vista:
    giro: float = 0.0      # 0 frente, 45 tres cuartos, 90 perfil derecha, 180 espalda
    picado: float = 0.0    # + la cámara mira desde arriba, - desde abajo


class Esqueleto:
    """Puntos proyectados de una pose vista desde un sitio."""

    def __init__(self, p, pose, vista):
        self.p, self.pose, self.vista = p, pose, vista
        ancho = p.corpulencia
        piernas = {}
        bajo = 0.0
        for n, lado in (("a", -1), ("b", 1)):
            muslo, espinilla = getattr(pose, "pierna_" + n)
            cadera = (lado * 38 * ancho, 300, 0)
            rodilla = _mas(cadera, _dir(lado, muslo), 145)
            tobillo = _mas(rodilla, _dir(lado, espinilla), 135)
            piernas[n] = [cadera, rodilla, tobillo]
            bajo = min(bajo, tobillo[1] - 20, rodilla[1] - 30) if bajo else min(tobillo[1] - 20, rodilla[1] - 30)
        self.caida = bajo          # lo más bajo del cuerpo toca el suelo
        self.piernas3 = {n: [_mas(q, (0, -bajo, 0)) for q in v] for n, v in piernas.items()}
        self.pelvis = (0, 300 - bajo, 0)

        self.brazos3 = {}
        for n, lado in (("a", -1), ("b", 1)):
            h, c = getattr(pose, "brazo_" + n)
            hombro = (lado * 76 * ancho, 164, 0)     # relativo a la pelvis
            codo = _mas(hombro, _dir(lado, h), 108)
            muneca = _mas(codo, _dir(lado, c), 100)
            self.brazos3[n] = [self._torso(q) for q in (hombro, codo, muneca)]
        self.cuello3 = self._torso((0, 192, 0))
        self.cabeza3 = self._torso((0, 308, 8))

    def _torso(self, q):
        """De coordenadas relativas a la pelvis a mundo, con la inclinación."""
        x, y, z = q
        a = _rad(self.pose.torso)
        y, z = y * math.cos(a) - z * math.sin(a), y * math.sin(a) + z * math.cos(a)
        b = _rad(self.pose.ladeo)
        x, y = x * math.cos(b) + y * math.sin(b), -x * math.sin(b) + y * math.cos(b)
        return (self.pelvis[0] + x, self.pelvis[1] + y, self.pelvis[2] + z)

    def proy(self, q):
        """-> (x, y de pantalla local, escala por perspectiva, profundidad)."""
        g, p = _rad(self.vista.giro), _rad(self.vista.picado)
        x, y, z = q
        x, z = x * math.cos(g) + z * math.sin(g), -x * math.sin(g) + z * math.cos(g)
        pivote = 360
        y, z = (y - pivote) * math.cos(p) - z * math.sin(p), (y - pivote) * math.sin(p) + z * math.cos(p)
        e = D_CAMARA / max(500.0, D_CAMARA - z)
        return (x * e, -(y * e + pivote), e, z)

    def xy(self, q):
        r = self.proy(q)
        return (r[0], r[1])

    def marca(self, nombre):
        """Puntos de referencia para encuadrar."""
        c = self.proy(self.cabeza3)
        e = c[2]
        if nombre == "coronilla":
            return (c[0], c[1] - 118 * e)
        if nombre == "barbilla":
            return (c[0], c[1] + 108 * e)
        if nombre == "ojos" or nombre == "cabeza":
            return (c[0], c[1] - 6 * e)
        if nombre == "pecho":
            return self.xy(self._torso((0, 100, 0)))
        if nombre == "cintura":
            return self.xy(self.pelvis)
        if nombre == "rodillas":
            a, b = self.xy(self.piernas3["a"][1]), self.xy(self.piernas3["b"][1])
            return lerp(a, b, 0.5)
        if nombre == "pies":
            return (self.xy(self.pelvis)[0], 0.0)
        if nombre in ("mano_a", "mano_b"):
            return self.xy(self.brazos3[nombre[-1]][2])
        raise KeyError(nombre)


# ---------------------------------------------------------------- torso

# (altura sobre la pelvis, semiancho, semifondo)
_SECCIONES = [(196, 30, 26), (180, 68, 40), (154, 86, 48), (110, 76, 50), (60, 62, 42),
              (16, 64, 44), (-20, 66, 45)]


def _punto_torso(esq, h, lat, afuera=1.0):
    """Punto sobre la superficie del torso: altura y longitud (0 = esternón)."""
    anc = esq.p.corpulencia
    for (h1, a1, b1), (h0, a0, b0) in zip(_SECCIONES, _SECCIONES[1:]):
        if h0 <= h <= h1:
            t = (h - h0) / (h1 - h0)
            a, b = a0 + (a1 - a0) * t, b0 + (b1 - b0) * t
            break
    else:
        a, b = _SECCIONES[-1][1:] if h < 0 else _SECCIONES[0][1:]
    q = esq._torso((a * anc * math.sin(lat) * afuera, h, b * anc * math.cos(lat) * afuera))
    visible = 1 if math.cos(lat + _rad(esq.vista.giro)) > 0.02 else 0
    return esq.xy(q), visible


def _silueta_torso(esq):
    g = _rad(esq.vista.giro)
    anc = esq.p.corpulencia
    centros, anchos = [], []
    for h, a, b in _SECCIONES:
        x, y, e, _ = esq.proy(esq._torso((0, h, 0)))
        centros.append((x, y))
        anchos.append(math.hypot(a * anc * math.cos(g), b * anc * math.sin(g)) * e)
    izq, der = [], []
    for i, (c, w) in enumerate(zip(centros, anchos)):
        p0 = centros[max(i - 1, 0)]
        p1 = centros[min(i + 1, len(centros) - 1)]
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]       # hacia abajo por la columna
        largo = math.hypot(dx, dy) or 1
        nx, ny = dy / largo, -dx / largo            # hacia la derecha
        izq.append((c[0] - nx * w, c[1] - ny * w))
        der.append((c[0] + nx * w, c[1] + ny * w))
    bajo = (centros[-1][0], centros[-1][1] + 12)
    return suave(der + [bajo] + izq[::-1], tension=0.8)


def _linea(esq, puntos, afuera=1.02):
    pts, vis = [], 1
    for h, lat in puntos:
        q, v = _punto_torso(esq, h, lat, afuera)
        pts.append(q)
        vis = vis and v
    return pts, (1 if vis else 0)


def _trazo(esq, puntos, color, ancho, **mas):
    pts, vis = _linea(esq, puntos)
    return N("path", d=suave(pts, cerrado=False), fill="none", stroke=color, stroke_width=ancho,
             stroke_linecap="round", stroke_linejoin="round", opacity=vis, **mas)


def _forma(esq, puntos, color, o):
    pts, vis = _linea(esq, puntos)
    d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
    return N("path", d=d, fill=color, stroke=TINTA, stroke_width=o * 0.7,
             stroke_linejoin="round", opacity=vis)


def _torso(esq, uid, o, luz):
    p = esq.p
    d = _silueta_torso(esq)
    cid = f"{uid}t"
    c = esq.xy(esq._torso((0, 100, 0)))
    lado = -luz
    sombra = (f"M {f(c[0] + lado * 30)} {f(c[1] - 160)} C {f(c[0] + lado * 46)} {f(c[1] - 40)} "
              f"{f(c[0] + lado * 14)} {f(c[1] + 60)} {f(c[0] + lado * 36)} {f(c[1] + 180)} "
              f"L {f(c[0] + lado * 260)} {f(c[1] + 180)} L {f(c[0] + lado * 260)} {f(c[1] - 160)} Z")
    det = []
    tipo = p.superior
    if tipo in ("cuero", "traje", "abrigo", "camisa", "militar"):
        hondo = 40 if tipo == "traje" else 66
        det.append(_forma(esq, [(196, -0.75), (188, 0), (196, 0.75), (120, 0.3), (hondo, 0.04), (120, -0.3)],
                          p.interior, o))
        if tipo == "traje":
            det.append(_forma(esq, [(184, -0.07), (184, 0.07), (90, 0.14), (54, 0.01), (90, -0.12)],
                              p.corbata, o))
        solapa = oscuro(p.color, 0.18) if tipo != "cuero" else claro(p.color, 0.08)
        for s in (-1, 1):
            det.append(_forma(esq, [(198, s * 0.75), (160, s * 0.78), (148, s * 0.52), (138, s * 0.62),
                                    (hondo, s * 0.04), (120, s * 0.3)], solapa, o))
        det.append(_trazo(esq, [(hondo, 0.02), (20, 0.03), (-24, 0.04)], TINTA, o * 0.7))
        if tipo in ("cuero", "militar", "abrigo"):
            for s in (-1, 1):
                det.append(_trazo(esq, [(52, s * 0.95), (30, s * 0.72), (14, s * 0.56)], TINTA, o * 0.6))
                det.append(_trazo(esq, [(150, s * 1.2), (96, s * 0.95), (60, s * 1.1)],
                                  claro(p.color, 0.22), o * 0.9, opacity_="0.7") if False else
                           _trazo(esq, [(158, s * 1.1), (118, s * 0.9), (86, s * 0.98)],
                                  claro(p.color, 0.2), o * 0.9))
            det.append(_trazo(esq, [(2, -1.45), (0, -0.5), (0, 0.5), (2, 1.45)], TINTA, o * 0.6))
        if tipo == "camisa":
            for h in (44, 16, -10):
                q, v = _punto_torso(esq, h, 0.12)
                det.append(N("circle", cx=q[0], cy=q[1], r=4.5, fill=TINTA, opacity=v))
    elif tipo == "chandal":
        det.append(_trazo(esq, [(190, 0), (110, 0), (-20, 0)], TINTA, o * 0.7))
        for s in (-1, 1):
            det.append(_trazo(esq, [(186, s * 1.1), (100, s * 1.05), (-18, s * 1.05)], "#f4f4f0", 11))
        det.append(_trazo(esq, [(196, -0.6), (176, 0), (196, 0.6)], TINTA, o * 0.8))
    elif tipo == "sudadera":
        det.append(_trazo(esq, [(194, -0.8), (164, 0), (194, 0.8)], TINTA, o * 0.9))
        for s in (-1, 1):
            det.append(_trazo(esq, [(170, s * 0.18), (108, s * 0.2)], p.interior, o))
        det.append(_trazo(esq, [(12, -0.9), (58, -0.5), (58, 0.5), (12, 0.9)], TINTA, o * 0.7))
    else:
        det.append(_trazo(esq, [(196, -0.7), (172, 0), (196, 0.7)], TINTA, o * 0.9))
    cinto = [_trazo(esq, [(-6, -1.5), (-10, 0), (-6, 1.5)], TINTA, 13),
             _trazo(esq, [(-6, -1.5), (-10, 0), (-6, 1.5)], "#2b2019", 8)]
    if tipo in ("cuero", "militar", "traje", "abrigo"):
        cinto = []
    if "cadena" in p.accesorios:
        det.append(_trazo(esq, [(188, -0.55), (132, 0), (188, 0.55)], "#e8c35a", 7))
    return G(
        N("path", d=d, fill=p.color, stroke=TINTA, stroke_width=2 * o, stroke_linejoin="round"),
        N("path", d=d, fill=p.color),
        N("clipPath", [N("path", d=d)], id=cid),
        G(N("path", d=sombra, fill=oscuro(p.color, 0.32), opacity=0.8), *cinto, *det,
          clip_path=f"url(#{cid})"))


# ---------------------------------------------------------------- extremidades

def _brazo(esq, n, o, luz):
    p = esq.p
    h, c, m = (esq.proy(q) for q in esq.brazos3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    H_, C, M = (h[0], h[1]), (c[0], c[1]), (m[0], m[1])
    r_h, r_c, r_m = 27 * anc * h[2], 21 * anc * c[2], 16 * anc * m[2]
    corta = p.superior == "camiseta"
    manga = p.piel if corta else p.color
    sombra = oscuro(manga, 0.3)
    dx = -luz * 0.5
    # el borde de tinta arranca algo más abajo del hombro para fundirse con el torso
    ini = lerp(H_, C, 0.22)
    hijos = [
        N("path", d=capsula(ini, r_h * 0.96, C, r_c), fill=TINTA, stroke=TINTA, stroke_width=2 * o),
        N("path", d=capsula(C, r_c, M, r_m), fill=TINTA, stroke=TINTA, stroke_width=2 * o),
        N("path", d=capsula(H_, r_h, C, r_c), fill=manga),
        N("path", d=capsula(C, r_c, M, r_m), fill=manga),
        N("path", d=capsula((H_[0] + dx * r_h, H_[1] + 0.25 * r_h), r_h * 0.45,
                            (C[0] + dx * r_c, C[1] + 0.25 * r_c), r_c * 0.45), fill=sombra, opacity=0.8),
        N("path", d=capsula((C[0] + dx * r_c, C[1] + 0.25 * r_c), r_c * 0.45,
                            (M[0] + dx * r_m, M[1] + 0.25 * r_m), r_m * 0.45), fill=sombra, opacity=0.8),
    ]
    if p.superior == "chandal":
        hijos.append(N("path", d=f"M {f(H_[0])} {f(H_[1])} L {f(C[0])} {f(C[1])} L {f(M[0])} {f(M[1])}",
                       fill="none", stroke="#f4f4f0", stroke_width=9, stroke_linecap="round",
                       stroke_linejoin="round"))
    ang = math.atan2(M[1] - C[1], M[0] - C[0])
    largo = math.hypot(M[0] - C[0], M[1] - C[1])
    if largo < 12:                       # antebrazo de frente: la mano cuelga
        ang = math.pi / 2
    if not corta:
        ux, uy = math.cos(ang), math.sin(ang)
        puno = (M[0] - ux * r_m * 0.9, M[1] - uy * r_m * 0.9)
        hijos.append(union([(puno, r_m * 1.18, M, r_m * 1.18)], oscuro(p.color, 0.16), o * 0.6))
    else:
        hijos.append(union([(H_, r_h * 1.08, lerp(H_, C, 0.55), r_c * 1.18)], p.color, o * 0.7))
    forma = getattr(esq.pose, "mano_" + n)
    lado = -1 if n == "a" else 1
    # el pulgar queda hacia arriba / hacia el cuerpo según a dónde apunte la mano
    espejo = (1 if math.cos(ang) >= 0 else -1) if abs(math.cos(ang)) > 0.35 else -lado
    k = m[2] * (0.92 + 0.08 * p.corpulencia)
    if esq.pose.objeto == "telefono" and n == "b":
        hijos.append(T("translate", f"{f(M[0] + math.cos(ang) * 30 * k)} {f(M[1] + math.sin(ang) * 30 * k)}",
                       T("rotate", f(math.degrees(ang) + 90),
                         N("rect", x=-17 * k, y=-44 * k, width=34 * k, height=72 * k, rx=8 * k,
                           fill="#2b2d42", stroke=TINTA, stroke_width=o))))
    hijos.append(manos.mano(forma, M, ang, espejo, k, p.piel, o, oscuro(p.piel, 0.2)))
    return G(*hijos)


def _pierna(esq, n, o, luz):
    p = esq.p
    c, r, t = (esq.proy(q) for q in esq.piernas3[n])
    anc = 0.55 + 0.45 * p.corpulencia
    C, R, Tb = (c[0], c[1]), (r[0], r[1]), (t[0], t[1])
    formas = [(C, 35 * anc * c[2], R, 26 * anc * r[2]), (R, 26 * anc * r[2], Tb, 20 * anc * t[2])]
    lado = -1 if n == "a" else 1
    q = esq.piernas3[n][2]
    abre = _rad(14)
    punta = esq.xy((q[0] + lado * math.sin(abre) * 52, q[1] - 8, q[2] + math.cos(abre) * 52))
    return G(union(formas, p.pantalon, o, sombra=(oscuro(p.pantalon, 0.34), -luz * 0.5, 0)),
             manos.zapato(Tb, punta, p.zapatos, o))


# ---------------------------------------------------------------- figura

def _orden(esq):
    """Qué va detrás y qué delante. Se decide con UNA pose para que no cambie."""
    z = {n: sum(esq.proy(q)[3] for q in esq.brazos3[n]) / 3 for n in "ab"}
    detras = sorted([n for n in "ab" if z[n] < -22], key=lambda n: z[n])
    delante = sorted([n for n in "ab" if n not in detras], key=lambda n: z[n])
    zp = {n: sum(esq.proy(q)[3] for q in esq.piernas3[n]) for n in "ab"}
    psi = _rad(esq.vista.giro + esq.pose.cabeza_giro)
    return detras, sorted("ab", key=lambda n: zp[n]), delante, psi


def figura(esq, expr, mirada, uid, o, luz=-1, parpadeo=None, orden=None, respira=True, fase=0.0):
    """El árbol SVG de un personaje en una pose, en sus coordenadas locales."""
    p, pose = esq.p, esq.pose
    detras, piernas, delante, psi_ref = orden or _orden(esq)
    psi = _rad(esq.vista.giro + pose.cabeza_giro)
    cx, cy, ce, _ = esq.proy(esq.cabeza3)
    base = esq.proy(esq.cuello3)
    nx, ny = lerp((base[0], base[1]), (cx, cy), 0.7)
    cuello = [(( base[0], base[1] + 6), 27 * p.corpulencia * base[2], (nx, ny), 25 * ce)]
    roll = pose.cabeza_ladeo + pose.ladeo * math.cos(_rad(esq.vista.giro)) \
        + pose.torso * math.sin(_rad(esq.vista.giro)) * 0.45

    def aire(*hijos, amp=4.0):
        if not respira:
            return G(*hijos)
        anim = ('<animateTransform attributeName="transform" type="translate" dur="2.6s" '
                f'begin="{f(-fase)}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
                f'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0 0;0 {f(-amp)};0 0"/>')
        return G(*hijos, extra=anim)

    cab = T("translate", f"{f(cx)} {f(cy)}",
            T("rotate", f(roll),
              T("scale", f(ce),
                cara.cabeza(p, psi, expr, mirada, uid, o / ce, luz, parpadeo, pose.cabeza_baja,
                            psi_ref))))
    pelo_atras = T("translate", f"{f(cx)} {f(cy)}",
                   T("rotate", f(roll), T("scale", f(ce), cara.pelo_detras(p, psi))))
    capucha = G()
    if p.superior == "sudadera":
        q = esq.xy(esq._torso((0, 186, -20)))
        capucha = N("ellipse", cx=q[0], cy=q[1], rx=86, ry=44, fill=oscuro(p.color, 0.15),
                    stroke=TINTA, stroke_width=o)
    pelvis = [(esq.xy(esq.piernas3["a"][0]), 36, esq.xy(esq.piernas3["b"][0]), 36)]
    de_espaldas = math.cos(psi_ref) < -0.3
    return G(
        aire(pelo_atras if not de_espaldas else G(), *[_brazo(esq, n, o, luz) for n in detras]),
        _pierna(esq, piernas[0], o, luz), _pierna(esq, piernas[1], o, luz),
        union(pelvis, p.pantalon, o),
        aire(capucha,
             union(cuello, oscuro(p.piel, 0.16), o),
             _torso(esq, uid, o, luz)),
        aire(cab, pelo_atras if de_espaldas else G(), amp=5.5),
        aire(*[_brazo(esq, n, o, luz) for n in delante]))


def _entre(a, b, t):
    if isinstance(a, tuple):
        return tuple(_entre(x, y, t) for x, y in zip(a, b))
    if isinstance(a, str):
        return b
    return a + (b - a) * t


def _entre_poses(a, b, t):
    return b.con(**{k: _entre(getattr(a, k), getattr(b, k), t) for k in a.__dataclass_fields__})


@dataclass
class Actor:
    """Un personaje en escena: quién, cómo está, desde dónde se ve y qué hace."""
    personaje: object
    pose: Pose
    vista: Vista = field(default_factory=Vista)
    expresion: object = "neutral"
    mirada: tuple = (0.0, 0.0)
    claves: list = field(default_factory=list)   # [(t, {pose|expresion|mirada})]
    parpadeos: tuple = (1.4, 3.3)
    respira: bool = True
    fase: float = 0.0
    luz: int = -1
    borde: str = ""          # color de la luz de contorno
    penumbra: float = 0.0    # 0..1: oscurece a quien está en primer término

    def estados(self):
        """Lista de (t, {pose, expresion, mirada}) acumulando los cambios."""
        estado = dict(pose=self.pose, expresion=self.expresion, mirada=self.mirada)
        out = [(0.0, dict(estado))]
        for t, cambio in self.claves:
            estado.update(cambio)
            out.append((t, dict(estado)))
        return out

    def fotogramas_clave(self, pasos=5):
        """
        Los estados con intermedios: -> (tiempos, estados, curvas).

        SMIL interpola PUNTOS, y entre dos poses lejanas un brazo se encoge a
        mitad de camino. Por eso el gesto se muestrea interpolando ÁNGULOS con la
        aceleración ya puesta, y entre muestras se va recto: el conjunto entra y
        sale suave sin deformarse. Las formas de mano no se interpolan: valen
        las de la última pose.
        """
        claves = self.estados()
        fin = claves[-1][1]["pose"]
        fijo = dict(mano_a=fin.mano_a, mano_b=fin.mano_b, objeto=fin.objeto)
        for _, e in claves:
            e["pose"] = e["pose"].con(**fijo)
        tiempos, estados, curvas = [0.0], [claves[0][1]], []
        for (t0, a), (t1, b) in zip(claves, claves[1:]):
            n = 1 if a == b else pasos
            for k in range(1, n + 1):
                u = k / n
                s = u * u * (3 - 2 * u)
                tiempos.append(t0 + (t1 - t0) * u)
                estados.append(dict(
                    pose=_entre_poses(a["pose"], b["pose"], s),
                    expresion=cara.mezcla_expresion(a["expresion"], b["expresion"], s),
                    mirada=_entre(a["mirada"], b["mirada"], s)))
                curvas.append("0.333 0.333 0.667 0.667" if n > 1 else SUAVE)
        return tiempos, estados, curvas

    def esqueleto(self, estado=None):
        """El esqueleto de la pose de referencia (la última) o de un estado."""
        estado = estado or self.estados()[-1][1]
        return Esqueleto(self.personaje, estado["pose"], self.vista)
