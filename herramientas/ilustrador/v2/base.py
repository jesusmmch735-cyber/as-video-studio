"""
Piezas comunes: medidas del lienzo, color, geometría y un árbol SVG animable.

El porqué del árbol (`Nodo`): la forma más barata y fiable de animar un rig en
SMIL es dibujar el personaje entero en varias poses clave y dejar que cada
atributo que cambie se interpole solo. Para eso todas las formas tienen la
misma estructura en todas las poses (solo curvas C, nunca arcos, y lo que no
se ve va con opacidad 0 en vez de desaparecer).
"""
import math

W, H = 1024, 1536
TINTA = "#0f0e26"

# Zona segura: el render recorta el centro a 9:16 (x 80..944) y las
# aplicaciones tapan ~14 % arriba y ~22 % abajo.
SEG_X0, SEG_X1 = 80, 944
SEG_Y0, SEG_Y1 = int(H * 0.14), int(H * 0.78)

# Curvas de aceleración (keySplines). Nunca lineal en un gesto.
SUAVE = "0.65 0 0.35 1"       # entra y sale
LLEGA = "0.16 1 0.3 1"        # llega rápido y frena
ARRANCA = "0.55 0 0.85 0.4"   # salidas: aceleran


def f(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ---------------------------------------------------------------- color

def _rgb(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mezcla(a, b, t):
    ra, rb = _rgb(a), _rgb(b)
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(ra, rb))


def oscuro(c, t=0.3):
    """Sombra hacia el navy de la tinta, que mantiene la paleta unida."""
    return mezcla(c, TINTA, t)


def claro(c, t=0.3):
    return mezcla(c, "#ffffff", t)


# ---------------------------------------------------------------- árbol SVG

class Nodo:
    __slots__ = ("tag", "a", "hijos", "extra", "texto")

    def __init__(self, tag, a=None, hijos=None, extra="", texto=""):
        self.tag = tag
        self.a = a or {}
        self.hijos = hijos or []
        self.extra = extra          # SMIL u otro SVG ya escrito
        self.texto = texto


def N(tag, hijos=None, extra="", texto="", **a):
    """`N("path", d=..., stroke_width=3)`: los guiones bajos son guiones."""
    return Nodo(tag, {k.rstrip("_").replace("_", "-"): v for k, v in a.items()},
                hijos, extra, texto)


def G(*hijos, **a):
    return N("g", list(hijos), **a)


def T(tipo, valor, *hijos):
    """Grupo con UNA transformación; así se puede animar sin ambigüedad."""
    n = N("g", list(hijos))
    n.a["_t"] = (tipo, valor)
    return n


def _val(v):
    return f(v) if isinstance(v, (int, float)) else str(v)


def _tiempos(tiempos, dur):
    kt = [min(1.0, max(0.0, t / dur)) for t in tiempos]
    return ";".join(f"{k:.4f}".rstrip("0").rstrip(".") or "0" for k in kt)


def _completar(tiempos, valores, dur, curvas):
    """SMIL exige keyTimes que empiecen en 0 y acaben en 1."""
    t, v = list(tiempos), list(valores)
    c = list(curvas) if isinstance(curvas, (list, tuple)) else [curvas] * (len(t) - 1)
    if t[0] > 0:
        t.insert(0, 0.0)
        v.insert(0, v[0])
        c.insert(0, SUAVE)
    if t[-1] < dur:
        t.append(dur)
        v.append(v[-1])
        c.append(SUAVE)
    return t, v, c


def anima(atributo, tiempos, valores, dur, curvas=SUAVE):
    t, v, c = _completar(tiempos, valores, dur, curvas)
    return (f'<animate attributeName="{atributo}" dur="{f(dur)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="{_tiempos(t, dur)}" keySplines="{";".join(c)}" '
            f'values="{";".join(_val(x) for x in v)}"/>')


def transforma(tipo, tiempos, valores, dur, curvas=SUAVE, suma=False):
    t, v, c = _completar(tiempos, valores, dur, curvas)
    return (f'<animateTransform attributeName="transform" type="{tipo}" dur="{f(dur)}s" '
            f'fill="freeze" calcMode="spline" keyTimes="{_tiempos(t, dur)}" '
            f'keySplines="{";".join(c)}" values="{";".join(_val(x) for x in v)}"'
            f'{" additive=" + chr(34) + "sum" + chr(34) if suma else ""}/>')


def ciclo(tipo, valores, periodo, desfase=0.0, curvas=SUAVE, suma=False):
    """animateTransform que se repite (respiración, temblor, deriva)."""
    n = len(valores) - 1
    kt = ";".join(f(i / n) for i in range(n + 1))
    return (f'<animateTransform attributeName="transform" type="{tipo}" dur="{f(periodo)}s" '
            f'begin="{f(-desfase)}s" repeatCount="indefinite" calcMode="spline" keyTimes="{kt}" '
            f'keySplines="{";".join([curvas] * n)}" values="{";".join(_val(v) for v in valores)}"'
            f'{" additive=" + chr(34) + "sum" + chr(34) if suma else ""}/>')


def ciclo_attr(atributo, valores, periodo, desfase=0.0, curvas=SUAVE):
    n = len(valores) - 1
    kt = ";".join(f(i / n) for i in range(n + 1))
    return (f'<animate attributeName="{atributo}" dur="{f(periodo)}s" begin="{f(-desfase)}s" '
            f'repeatCount="indefinite" calcMode="spline" keyTimes="{kt}" '
            f'keySplines="{";".join([curvas] * n)}" values="{";".join(_val(v) for v in valores)}"/>')


def escribir(nodos, tiempos=None, dur=4.0, curvas=SUAVE):
    """Funde N árboles iguales (una pose por instante) en SVG animado."""
    n0 = nodos[0]
    if any(n.tag != n0.tag or len(n.hijos) != len(n0.hijos) for n in nodos):
        raise ValueError(f"las poses clave no tienen la misma estructura (<{n0.tag}>)")
    atr, anim = [], []
    for k, v0 in n0.a.items():
        vals = [n.a[k] for n in nodos]
        if k == "_t":
            tipo = v0[0]
            txt = [_val(x[1]) for x in vals]
            atr.append(f'transform="{tipo}({txt[0]})"')
            if len(set(txt)) > 1:
                anim.append(transforma(tipo, tiempos, txt, dur, curvas))
            continue
        txt = [_val(x) for x in vals]
        atr.append(f'{k}="{txt[0]}"')
        if len(set(txt)) > 1:
            anim.append(anima(k, tiempos, txt, dur, curvas))
    dentro = "".join(escribir([n.hijos[i] for n in nodos], tiempos, dur, curvas)
                     for i in range(len(n0.hijos)))
    dentro = n0.texto + dentro + "".join(anim) + n0.extra
    cab = f"<{n0.tag}" + ("" if not atr else " " + " ".join(atr))
    return f"{cab}>{dentro}</{n0.tag}>" if dentro else f"{cab}/>"


# ---------------------------------------------------------------- geometría

def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def suave(pts, cerrado=True, tension=1.0):
    """Catmull-Rom a Bézier: misma cantidad de órdenes para los mismos puntos."""
    n = len(pts)
    d = f"M {f(pts[0][0])} {f(pts[0][1])}"
    for i in range(n if cerrado else n - 1):
        if cerrado:
            p0, p1, p2, p3 = (pts[(i + k - 1) % n] for k in range(4))
        else:
            p0, p1 = pts[max(i - 1, 0)], pts[i]
            p2, p3 = pts[i + 1], pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 6, p1[1] + (p2[1] - p0[1]) * tension / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 6, p2[1] - (p3[1] - p1[1]) * tension / 6)
        d += f" C {f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
    return d + (" Z" if cerrado else "")


def capsula(p1, r1, p2, r2):
    """Tubo que se estrecha, con extremos redondos, dibujado solo con curvas C."""
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    largo = math.hypot(dx, dy)
    a = math.atan2(dy, dx) if largo > 1e-6 else 0.0
    # ángulo de la tangente común a los dos círculos
    b = math.acos(max(-0.95, min(0.95, (r1 - r2) / largo))) if largo > abs(r1 - r2) else math.pi / 2

    def arco(c, r, a0, a1):
        paso = (a1 - a0) / 3
        k = 4 / 3 * math.tan(paso / 4) * r
        s = ""
        for i in range(3):
            u, v = a0 + i * paso, a0 + (i + 1) * paso
            s += (f" C {f(c[0] + r * math.cos(u) - k * math.sin(u))} {f(c[1] + r * math.sin(u) + k * math.cos(u))}"
                  f" {f(c[0] + r * math.cos(v) + k * math.sin(v))} {f(c[1] + r * math.sin(v) - k * math.cos(v))}"
                  f" {f(c[0] + r * math.cos(v))} {f(c[1] + r * math.sin(v))}")
        return s

    ini = (p1[0] + r1 * math.cos(a + b), p1[1] + r1 * math.sin(a + b))
    q = (p2[0] + r2 * math.cos(a - b), p2[1] + r2 * math.sin(a - b))
    d = f"M {f(ini[0])} {f(ini[1])}" + arco(p1, r1, a + b, a + 2 * math.pi - b)
    d += f" L {f(q[0])} {f(q[1])}" + arco(p2, r2, a - b, a + b)
    return d + " Z"


def union(formas, color, o, sombra=None):
    """
    Varias cápsulas como UNA silueta: primero todas en tinta y engordadas,
    encima todas en color. Así las articulaciones no enseñan costuras.
    `formas` = [(p1, r1, p2, r2), ...]; `sombra` = (color, dx, dy).
    """
    ds = [capsula(*s) for s in formas]
    hijos = [N("path", d=d, fill=TINTA, stroke=TINTA, stroke_width=2 * o) for d in ds]
    hijos += [N("path", d=d, fill=color, stroke="none") for d in ds]
    if sombra:
        col, dx, dy = sombra
        for p1, r1, p2, r2 in formas:
            hijos.append(N("path", d=capsula((p1[0] + dx * r1, p1[1] + dy * r1), r1 * 0.45,
                                             (p2[0] + dx * r2, p2[1] + dy * r2), r2 * 0.45),
                           fill=col, stroke="none"))
    return G(*hijos)
