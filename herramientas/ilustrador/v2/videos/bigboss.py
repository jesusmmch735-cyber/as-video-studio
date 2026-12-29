"""
«Metal Gear Solid 3: la historia de Big Boss»: 19 planos verticales y las hojas
de reparto.

    .venv/bin/python herramientas/ilustrador/v2/videos/bigboss.py               # todo
    .venv/bin/python herramientas/ilustrador/v2/videos/bigboss.py S003 volgin   # algo suelto

Salida: data/ilustraciones/metal_gear_solid_3_la_historia_de_big_boss/
La duración de cada plano sale de `planos.json` de la tanda, con 0,6 s de margen.

Paleta de Guerra Fría: verde de selva húmeda y niebla, rojo para el bando ruso, y
un solo cielo azul limpio, reservado para el campo de flores blancas. El duelo no
tiene sangre: fogonazo, pétalos al viento y fundido a blanco.
"""
import json
import math
import random
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1]))

from v2 import atmosfera as atm, cara, detalle, escenarios as esc, render, rig  # noqa: E402
from v2.base import (N, G, H, W, TINTA, f, oscuro, claro, mezcla, escribir,  # noqa: E402
                     transforma, ciclo, ciclo_attr, LLEGA, SUAVE, ARRANCA)
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import Personaje  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES, Pose  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = AQUI.parents[3]
NOMBRE = "metal_gear_solid_3_la_historia_de_big_boss"
SALIDA = RAIZ / "data" / "ilustraciones" / NOMBRE
_TANDA = RAIZ / "data" / "tandas" / "2027-01-01" / NOMBRE / "planos.json"
DUR = {p["id"]: p["duracion_s"] + 0.6 for p in json.loads(_TANDA.read_text(encoding="utf-8"))["planos"]}

r = esc._rect
p_ = esc._path
grad = esc._grad
X0, X1 = esc.X0, esc.X1

ROJO = "#b92f2f"
ORO = "#e3b64a"
AZUL_RAYO = "#7fd8ff"


# ================================================================ reparto

SNAKE = Personaje("snake", piel="#e6b08c", pelo=("snake", "#6b4224"), ojos="#3f6f8f", superior="militar",
                  color="#5a7038", interior="#343f24", pantalon="#4b5a33", zapatos="#2a2014",
                  mandibula="cuadrada", corpulencia=1.06, barba="sombra",
                  accesorios=("bandana", "camuflaje", "cinturon"))
SNAKE_GALA = SNAKE.con(nombre="snake_gala", color="#4a5236", interior="#d9d4bc", pantalon="#424a31",
                       zapatos="#14100c", accesorios=("bandana", "cinturon"))
BOSS = Personaje("boss", piel="#f0c6ac", pelo=("boss", "#efe2ae"), ojos="#4f7fae", superior="blanco",
                 color="#eceff3", interior="#c9ced8", pantalon="#dfe3ea", zapatos="#aab0bd",
                 mandibula="fina", corpulencia=0.88, accesorios=("pestanas", "traje_boss"))
VOLGIN = Personaje("volgin", piel="#d99c84", pelo=("rapado", "#b89a62"), ojos="#8da0b0", superior="militar",
                   color="#4d4634", interior="#2c2820", pantalon="#3b372a", zapatos="#0f0d0c",
                   mandibula="cuadrada", corpulencia=1.44, accesorios=("cicatrices", "charreteras"))
PRESIDENTE = Personaje("presidente", piel="#d8ab90", pelo=("raya", "#8b8a88"), ojos="#3a3a3a",
                       superior="traje", color="#262b3d", interior="#e6e4de", corbata="#7a1f2a",
                       pantalon="#20242f", zapatos="#0d0c10", corpulencia=1.14)
SOLDADO = Personaje("soldado", piel="#c99a80", pelo=("corto", "#2a1f18"), ojos="#2a2420", superior="militar",
                    color="#4e4a30", interior="#35321f", pantalon="#423e28", zapatos="#14100c",
                    corpulencia=1.08, accesorios=("casco_ruso",))


# ---------------------------------------------------------------- rasgos que la librería no trae

cara._PELOS["snake"] = (19, -55, 22)
cara._PELOS["boss"] = (17, -55, 36)
_accesorios_base = cara._accesorios
_pelo_detras_base = cara.pelo_detras
_torso_base = rig._torso

BANDANA = "#24262b"


def _pelo_detras(p, psi):
    base = _pelo_detras_base(p, psi)
    if "bandana" not in p.accesorios:
        return base
    s = math.sin(psi)
    # las puntas salen por la nuca: el lado contrario a donde mira
    lado = -1 if s >= -0.05 else 1
    x = lado * (92 - 30 * abs(s))
    colas = []
    for i, (dx, dy, fase) in enumerate(((118, -16, 0.0), (96, 44, 0.35))):
        ex, ey = x + lado * dx, -56 + dy
        d = (f"M {f(x)} -66 C {f(x + lado * dx * 0.35)} {f(-92 + dy * 0.3)} {f(x + lado * dx * 0.6)} {f(-40 + dy * 0.8)} "
             f"{f(ex)} {f(ey - 10)} L {f(ex - lado * 12)} {f(ey + 8)} L {f(ex + lado * 4)} {f(ey + 20)} "
             f"C {f(x + lado * dx * 0.55)} {f(-16 + dy * 0.8)} {f(x + lado * dx * 0.3)} {f(-60 + dy * 0.3)} {f(x)} -46 Z")
        onda = ('<animateTransform attributeName="transform" type="rotate" dur="0.9s" '
                f'begin="{f(-fase)}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
                'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" '
                f'values="-7 {f(x)} -56;8 {f(x)} -56;-7 {f(x)} -56"/>')
        colas.append(G(N("path", d=d, fill=BANDANA, stroke=TINTA, stroke_width=7, stroke_linejoin="round"),
                       extra=onda))
    return G(base, *colas)


def _accesorios(p, psi, o):
    extra = []
    s, c = math.sin(psi), math.cos(psi)
    ac = p.accesorios
    frente = 1 if c > 0.2 else 0
    if "bandana" in ac:
        extra.append(N("path", d="M -104 -66 Q 0 -100 104 -66 L 102 -44 Q 0 -76 -102 -44 Z", fill=BANDANA,
                       stroke=TINTA, stroke_width=o, stroke_linejoin="round"))
        extra.append(N("path", d="M -86 -66 Q 0 -94 86 -66", fill="none", stroke="#4a4e58",
                       stroke_width=o * 0.8, stroke_linecap="round"))
    if "pestanas" in ac:
        for lado in (-1, 1):
            x, k, vis = cara._proy(lado * 0.43, psi, 85 - 12 * abs(s))
            xo = x + lado * 24 * k
            extra.append(N("path", d=f"M {f(xo - lado * 4)} -20 l {f(lado * 14 * k)} -8 M {f(xo)} -11 l "
                                     f"{f(lado * 14 * k)} -1", fill="none", stroke=TINTA, stroke_width=o * 0.85,
                           stroke_linecap="round", opacity=vis))
    if "traje_boss" in ac:
        col = p.pelo[1]
        x = 62 * s
        # flequillo ladeado: cae por un lado de la frente sin tapar los ojos
        d = (f"M {f(x - 66)} -88 C {f(x - 20)} -128 {f(x + 70)} -112 {f(x + 92)} -50 "
             f"C {f(x + 94)} -20 {f(x + 92)} 4 {f(x + 84)} 18 C {f(x + 76)} -20 {f(x + 66)} -42 {f(x + 44)} -52 "
             f"C {f(x + 14)} -66 {f(x - 30)} -62 {f(x - 66)} -88 Z")
        extra.append(N("path", d=d, fill=col, stroke=TINTA, stroke_width=o * 0.9, stroke_linejoin="round",
                       opacity=1 if c > -0.3 else 0))
        extra.append(N("path", d=f"M {f(x - 30)} -92 Q {f(x + 30)} -100 {f(x + 68)} -60", fill="none",
                       stroke="#fffbe4", stroke_width=o * 0.9, stroke_linecap="round", opacity=frente))
    if "cicatrices" in ac:
        col = "#9c4d45"
        for lon, pts in ((0.62, ((-4, -62), (8, -14), (22, 66))), (-0.58, ((-6, 22), (8, 44), (4, 76))),
                         (0.02, ((-26, -78), (-6, -64), (16, -76)))):
            x, k, vis = cara._proy(lon, psi, 92)
            (ax, ay), (bx, by), (cx, cy) = pts
            d = f"M {f(x + ax * k)} {ay} L {f(x + bx * k)} {by} L {f(x + cx * k)} {cy}"
            for i in range(3):
                t = 0.2 + i * 0.3
                mx, my = ax + (cx - ax) * t, ay + (cy - ay) * t
                d += f" M {f(x + (mx - 8) * k)} {f(my + 4)} L {f(x + (mx + 9) * k)} {f(my - 4)}"
            extra.append(N("path", d=d, fill="none", stroke=col, stroke_width=o * 0.75,
                           stroke_linecap="round", stroke_linejoin="round", opacity=vis))
    if "casco_ruso" in ac:
        extra.append(N("path", d="M -114 -46 C -124 -172 124 -172 114 -46 Q 0 -78 -114 -46 Z", fill="#47502e",
                       stroke=TINTA, stroke_width=o * 1.2, stroke_linejoin="round"))
        extra.append(N("path", d=estrella_d(40 * s, -108, 22), fill=ROJO, stroke=TINTA, stroke_width=o * 0.5,
                       opacity=frente))
    return G(_accesorios_base(p, psi, o), *extra)


def estrella_d(x, y, rad, puntas=5, hondo=0.45, giro=-math.pi / 2):
    pts = []
    for i in range(puntas * 2):
        a = giro + i * math.pi / puntas
        k = rad if i % 2 == 0 else rad * hondo
        pts.append(f"{f(x + k * math.cos(a))} {f(y + k * math.sin(a))}")
    return "M " + " L ".join(pts) + " Z"


def _poli(esq, pts, z=50):
    anc = esq.p.corpulencia
    q = [esq.xy(esq._torso((x * anc, y, z))) for x, y in pts]
    return "M " + " L ".join(f"{f(a)} {f(b)}" for a, b in q) + " Z"


def _torso(esq, uid, o, luz):
    p = esq.p
    ac = p.accesorios
    capas = [_torso_base(esq, uid, o, luz)]
    visto = 1 if math.cos(math.radians(esq.vista.giro)) > 0.2 else 0

    def forma(pts, fill, z=50, borde=0.7, op=visto):
        capas.append(N("path", d=_poli(esq, pts, z), fill=fill, stroke=TINTA if borde else "none",
                       stroke_width=o * borde, stroke_linejoin="round", opacity=op))

    if "camuflaje" in ac:
        for i, (x, y, col) in enumerate(((-48, 150, "#39492a"), (30, 170, "#7d8a4c"), (36, 112, "#39492a"),
                                         (-30, 86, "#7d8a4c"), (-52, 44, "#39492a"), (14, 52, "#4a3d27"),
                                         (44, 24, "#7d8a4c"), (-18, 134, "#4a3d27"))):
            forma([(x - 17, y + 3), (x - 4, y + 13), (x + 7, y + 5), (x + 18, y + 8), (x + 14, y - 8),
                   (x, y - 6), (x - 10, y - 13)], col, 47, 0)
    if "cinturon" in ac:
        for lado in (-1, 1):
            forma([(lado * 70, 176), (lado * 50, 184), (lado * 12, 20), (lado * 30, 16)], "#6b5532", 52, 0.5)
        forma([(-70, 24), (70, 24), (70, -4), (-70, -4)], "#4a3820", 56, 0.7, 1)
        forma([(-13, 26), (13, 26), (13, -6), (-13, -6)], "#b9a164", 60, 0.5)
        for x in (-48, 48):
            forma([(x - 17, 30), (x + 17, 30), (x + 17, -18), (x - 17, -18)], "#7a623a", 60, 0.6)
            forma([(x - 17, 30), (x + 17, 30), (x + 17, 16), (x - 17, 16)], "#93784a", 62, 0.5)
    if "traje_boss" in ac:
        forma([(-30, 200), (0, 186), (30, 200), (22, 206), (-22, 206)], "#c6ccd8", 40, 0.6, 1)
        forma([(-4, 186), (4, 186), (4, 20), (-4, 20)], "#9aa1b2", 54, 0.35)
        for lado in (-1, 1):
            forma([(lado * 40, 186), (lado * 82, 170), (lado * 84, 140), (lado * 50, 150)], "#d3d8e2", 36, 0.6, 1)
            forma([(lado * 62, 150), (lado * 46, 150), (lado * 10, 60), (lado * 20, 52)], "#8d93a4", 52, 0.4)
        forma([(-62, 30), (62, 30), (62, 8), (-62, 8)], "#8d93a4", 54, 0.6, 1)
        forma([(-13, 34), (13, 34), (13, 4), (-13, 4)], "#d9dde6", 60, 0.5)
    if "charreteras" in ac:
        for lado in (-1, 1):
            forma([(lado * 42, 196), (lado * 96, 180), (lado * 94, 156), (lado * 44, 172)], ORO, 26, 0.8, 1)
            for i in range(4):
                x = 56 + i * 11
                forma([(lado * x, 164 - i * 3), (lado * (x + 7), 162 - i * 3), (lado * (x + 7), 140 - i * 3),
                       (lado * x, 142 - i * 3)], "#c79a32", 36, 0.4, 1)
            forma([(lado * 12, 192), (lado * 38, 184), (lado * 18, 156)], ROJO, 54, 0.5)
            for y in (116, 82, 48):
                forma([(lado * 20 - 6, y), (lado * 20, y + 7), (lado * 20 + 6, y), (lado * 20, y - 7)], ORO, 56, 0.4)
        forma([(-70, 22), (70, 22), (70, -4), (-70, -4)], "#1d160f", 56, 0.6, 1)
        forma([(-15, 23), (15, 23), (15, -5), (-15, -5)], ORO, 62, 0.5)
        forma([(-60, 140), (-24, 140), (-24, 130), (-60, 130)], ROJO, 56, 0.4)
        forma([(-60, 128), (-24, 128), (-24, 118), (-60, 118)], "#3f6fae", 56, 0.4)
    return G(*capas)


cara._accesorios = _accesorios
cara.pelo_detras = _pelo_detras
rig._torso = _torso


# ================================================================ utilidades

def g(contenido, smil=""):
    return f"<g>{smil}{contenido}</g>"


def en(x, y, contenido, s=1.0, giro=0):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)}) scale({f(s)})">{contenido}</g>'


def aparece(svg, t, fundido=0.25, hasta=1):
    return (f'<g opacity="0"><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;{hasta}"/>{svg}</g>')


def se_va(svg, t, fundido=0.4):
    return (f'<g><animate attributeName="opacity" begin="{f(t)}s" dur="{f(fundido)}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines="{SUAVE}" values="1;0"/>{svg}</g>')


def zoom(svg, cx, cy, tiempos, valores, dur, curvas=SUAVE):
    """Escala `svg` alrededor de (cx, cy)."""
    return (f'<g transform="translate({f(cx)} {f(cy)})"><g>{transforma("scale", tiempos, valores, dur, curvas)}'
            f'<g transform="translate({f(-cx)} {f(-cy)})">{svg}</g></g></g>')


def destello(t, color="#fff6d8", op=0.8, dur=0.4):
    return (f'<rect width="{W}" height="{H}" fill="{color}" opacity="0"><animate attributeName="opacity" '
            f'begin="{f(t)}s" dur="{f(dur)}s" keyTimes="0;0.2;1" values="0;{op};0"/></rect>')


def texto(x, y, t, tam, color="#ffffff", borde=0, mas="", fuente="Arial Black, Arial", ancla="middle"):
    b = f' stroke="{TINTA}" stroke-width="{borde}" paint-order="stroke" stroke-linejoin="round"' if borde else ""
    return (f'<text x="{f(x)}" y="{f(y)}" text-anchor="{ancla}" font-family="{fuente}" font-weight="900" '
            f'font-size="{f(tam)}" fill="{color}"{b}{mas}>{t}</text>')


def circ(x, y, rad, fill, borde=0, op=1, extra=""):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rad)}" fill="{fill}"{b} opacity="{op}">{extra}</circle>'


def elipse(x, y, rx, ry, fill, op=1, borde=0):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" opacity="{op}"{b}/>'


def fijo(p, pose, x, y, s, uid, giro=0, expr="neutral", mirada=(0, 0), luz=-1):
    """Figurante sin gesto."""
    e = rig.Esqueleto(p, pose, Vista(giro=giro))
    o = max(3.6, min(9.5, 3.0 + s * 2.3)) / s
    return en(x, y, escribir([rig.figura(e, expr, mirada, uid, o, luz, None, None, False)]), s)


def vivo(uid, actor, enc, dur):
    """El SVG animado de un actor, para envolverlo (fundidos, giros, tintes)."""
    return Plano(uid, dur)._actor(0, actor, enc)


def _matriz(svg, uid, m):
    return (f'<defs><filter id="{uid}" x="-30%" y="-30%" width="160%" height="160%" '
            f'color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{m}"/></filter></defs>'
            f'<g filter="url(#{uid})">{svg}</g>')


def silueta(svg, uid, color="#0c0c18"):
    v = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return _matriz(svg, uid + "sil", " ".join(f"0 0 0 0 {c:.3f}" for c in v) + " 0 0 0 1 0")


def recuerdo(svg, uid):
    """Lavado cálido de lo que se recuerda."""
    return _matriz(svg, uid + "rec", "0.45 0.3 0.1 0 0.28  0.25 0.5 0.1 0 0.3  0.2 0.3 0.4 0 0.34  0 0 0 1 0")


def vaiven(dx=6, dy=4, periodo=1.6, fase=0.0):
    return ciclo("translate", ["0 0", f"{dx} {-dy}", "0 0", f"{-dx} {-dy}", "0 0"], periodo, fase)


def temblor(t, dur, fuerza=14):
    ts = [0.0, t] + [t + 0.06 * i for i in range(1, 9)]
    vals = ["0 0", "0 0"] + [f"{(fuerza if i % 2 else -fuerza) * (1 - i / 9):.1f} {(-1) ** (i // 2) * fuerza * 0.5 * (1 - i / 9):.1f}"
                             for i in range(1, 8)] + ["0 0"]
    return transforma("translate", ts, vals, dur)


# ================================================================ objetos

def petalos(semilla, n=40, viento=520, y0=120, y1=1500, color="#ffffff", tam=(9, 20), periodo=(2.6, 5.0)):
    """Pétalos que cruzan el cuadro girando."""
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = rnd.uniform(-200, W), rnd.uniform(y0, y1)
        a = rnd.uniform(*tam)
        p, b = rnd.uniform(*periodo), rnd.uniform(0, 5)
        dx, dy = viento * rnd.uniform(0.6, 1.3), rnd.uniform(-220, 80)
        comun = f'dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite"'
        out += (f'<g transform="translate({f(x)} {f(y)})"><g><animateTransform attributeName="transform" type="translate" '
                f'{comun} calcMode="spline" keyTimes="0;0.5;1" keySplines="0.4 0.1 0.6 0.9;0.4 0.1 0.6 0.9" '
                f'values="0 0;{f(dx / 2)} {f(dy / 2 - 40)};{f(dx)} {f(dy)}"/>'
                f'<animate attributeName="opacity" {comun} keyTimes="0;0.12;0.85;1" values="0;1;1;0"/>'
                f'<g><animateTransform attributeName="transform" type="rotate" dur="{f(p / 2)}s" repeatCount="indefinite" '
                f'values="0;360"/><path d="M 0 {f(-a)} C {f(a * .8)} {f(-a * .5)} {f(a * .6)} {f(a * .7)} 0 {f(a)} '
                f'C {f(-a * .6)} {f(a * .7)} {f(-a * .8)} {f(-a * .5)} 0 {f(-a)} Z" fill="{color}" stroke="{TINTA}" '
                f'stroke-width="2.5"/></g></g></g>')
    return out


def flor(x, y, s, giro=0, borde=5):
    pet = "".join(f'<ellipse cx="0" cy="-22" rx="14" ry="22" fill="#ffffff" stroke="{TINTA}" '
                  f'stroke-width="{f(borde)}" transform="rotate({a})"/>' for a in range(0, 360, 60))
    return en(x, y, f'<g transform="scale(1 0.78)">{pet}<circle r="11" fill="#ffd34a" stroke="{TINTA}" '
                    f'stroke-width="{f(borde * 0.8)}"/></g>', s, giro)


def matas(uid, semilla, y0, y1, filas, s0, s1, x0=-60, x1=W + 60):
    """Flores en filas con perspectiva; cada fila se mece a su ritmo."""
    rnd = random.Random(semilla)
    fid = f"{uid}fl{semilla}"
    pet = "".join(f'<ellipse cx="0" cy="-22" rx="14" ry="22" transform="rotate({a})"/>' for a in range(0, 360, 60))
    out = (f'<defs><g id="{fid}"><path d="M 0 0 Q 6 30 0 62" fill="none" stroke="#3f7a3a" stroke-width="7"/>'
           f'<g transform="scale(1 0.74)" fill="#ffffff" stroke="#5a6488" stroke-width="4">{pet}</g>'
           f'<circle r="10" fill="#ffd34a" stroke="#8a6a1a" stroke-width="3"/></g></defs>')
    for i in range(filas):
        k = i / max(1, filas - 1)
        y = y0 + (y1 - y0) * k ** 1.5
        s = s0 + (s1 - s0) * k ** 1.4
        paso = max(16.0, 74 * s)
        x, fila = x0 + rnd.uniform(0, paso), ""
        while x < x1:
            fila += (f'<use href="#{fid}" transform="translate({f(x)} {f(y + rnd.uniform(-22, 22) * s)}) '
                     f'scale({f(s * rnd.uniform(0.7, 1.2))}) rotate({rnd.randint(-30, 30)})"/>')
            x += paso * rnd.uniform(0.75, 1.3)
        amp = 1 + 9 * s
        out += g(fila, ciclo("translate", ["0 0", f"{f(amp)} 0", "0 0"], rnd.uniform(1.8, 2.8), rnd.uniform(0, 2)))
    return out


def nube(x, y, s, deriva=60, periodo=9, op=1):
    partes = "".join(circ(cx, cy, rad, "#ffffff") for cx, cy, rad in
                     ((-90, 10, 48), (-30, -20, 72), (50, -6, 58), (105, 16, 40)))
    base = '<rect x="-140" y="10" width="286" height="48" rx="24" fill="#ffffff"/>'
    return (f'<g opacity="{op}">' + en(x, y, g(base + partes,
            ciclo("translate", ["0 0", f"{deriva} 0", "0 0"], periodo)), s) + "</g>")


def campo(uid, hz=760, semilla=4, tumbas=False):
    """El campo de flores blancas bajo un cielo azul limpio."""
    fondo = (grad(f"{uid}cielo", [(0, "#1f6fd0"), (0.55, "#5fb2ee"), (1, "#d8f2ff")])
             + r(X0, -200, X1 - X0, hz + 220, f"url(#{uid}cielo)")
             + atm.brillo(uid + "sol", 820, 250, 420, 420, "#fff6c8", 0.8)
             + nube(150, 420, 1.1, 50, 11) + nube(840, 540, 0.8, -40, 13) + nube(520, 250, 0.55, 30, 9, 0.85)
             + p_(f"M {X0} {hz} Q 120 {hz - 150} 360 {hz - 40} Q 520 {hz - 110} 700 {hz - 70} Q 900 {hz - 170} {X1} {hz - 40} "
                  f"L {X1} {hz + 20} L {X0} {hz + 20} Z", "#8fc4c8")
             + p_(f"M {X0} {hz - 20} Q 260 {hz - 80} 480 {hz - 12} Q 760 {hz - 66} {X1} {hz - 16} L {X1} {hz + 30} L {X0} {hz + 30} Z",
                  "#69a86a"))
    medio = (grad(f"{uid}prado", [(0, "#b9dc9a"), (0.35, "#72ab52"), (1, "#2f6432")])
             + r(X0, hz, X1 - X0, H - hz + 200, f"url(#{uid}prado)")
             + matas(uid, semilla, hz + 10, 1360, 17, 0.12, 1.15))
    frente = matas(uid + "f", semilla + 1, 1440, 1570, 3, 1.3, 1.9)
    return esc.Capas(fondo, medio, frente)


def hoja_selva(x, y, s, giro, color, fase=0.0, borde=6):
    d = "M 0 0 C 40 -70 130 -110 260 -70 C 190 -40 120 30 0 0 Z"
    nervio = p_("M 10 -4 Q 110 -66 236 -70", borde=borde * 0.7, color=oscuro(color, 0.35))
    return en(x, y, g(p_(d, color, borde) + nervio, ciclo("rotate", ["-3", "3", "-3"], 2.6, fase)), s, giro)


def palma_selva(x, y, alto, s, color, fase=0.0, borde=0):
    tronco = p_(f"M -16 0 Q 4 {-alto * 0.5} -6 {-alto} L 14 {-alto} Q 26 {-alto * 0.5} 20 0 Z", oscuro(color, 0.2), borde)
    hojas = "".join(hoja_selva(4, -alto, 0.9, a, color, fase + i * 0.3, borde or 0.1)
                    for i, a in enumerate((-12, 26, 150, 196, -62, -122)))
    return en(x, y, tronco + hojas, s)


def selva(uid, hz=860, semilla=14, noche=False):
    """Selva soviética: verde húmedo, niebla entre capas y hojas en primer término."""
    rnd = random.Random(semilla)
    cielo = ([(0, "#0c2224"), (0.6, "#1f4a40"), (1, "#5f8a6a")] if noche
             else [(0, "#2c5a50"), (0.6, "#7fa88a"), (1, "#d2dfb4")])
    fondo = (grad(f"{uid}cielo", cielo) + r(X0, -200, X1 - X0, hz + 230, f"url(#{uid}cielo)")
             + atm.brillo(uid + "luz", 560, hz - 420, 420, 420, "#eaf6c8", 0.3 if noche else 0.6))
    for x in range(-40, 1100, 118):
        fondo += palma_selva(x + rnd.randint(-30, 30), hz + 10, rnd.randint(250, 520), 0.62,
                             "#2c5246" if noche else "#5c8a6c", rnd.random())
    fondo += atm.niebla(uid, semilla, hz - 80, "#cfe6d4", 0.55, 6)
    medio = ""
    for x, al in ((-10, 700), (1035, 640), (150, 420), (880, 470)):
        medio += palma_selva(x, hz + 60, al, 0.95, "#1f4030" if noche else "#2f5c38", rnd.random(), 6)
    medio += (p_(f"M {X0} {hz} Q 260 {hz - 46} 520 {hz + 6} Q 800 {hz + 52} {X1} {hz - 16} L {X1} {H + 200} "
                 f"L {X0} {H + 200} Z", "#24382a" if noche else "#3d5a32", 7)
              + atm.niebla(uid + "b", semilla + 1, hz + 40, "#b9d6c0", 0.45, 5))
    for i in range(14):
        x, y = rnd.uniform(0, W), rnd.uniform(hz + 60, 1480)
        medio += "".join(hoja_selva(x, y, 0.3 + (y - hz) / 2000, a, "#2e4a28", i * 0.2, 7) for a in (-35, -90, -145))
    frente = ""
    for x, y, s, a in ((-60, 1480, 1.7, -40), (-40, 1330, 1.3, -5), (1080, 1500, 1.8, -140),
                       (1070, 1320, 1.3, -185), (260, 1600, 1.3, -80), (760, 1610, 1.4, -105),
                       (-70, 150, 1.5, 30), (1090, 110, 1.6, 150)):
        frente += hoja_selva(x, y, s, a, "#11301f", rnd.random() * 2, 7)
    return esc.Capas(fondo, medio, frente)


def radiacion(x, y, rad, giro_anim=False):
    aspas = "".join(
        f'<path d="M {f(math.cos(a - .52) * rad * .28)} {f(math.sin(a - .52) * rad * .28)} '
        f'L {f(math.cos(a - .52) * rad * .9)} {f(math.sin(a - .52) * rad * .9)} A {f(rad * .9)} {f(rad * .9)} 0 0 1 '
        f'{f(math.cos(a + .52) * rad * .9)} {f(math.sin(a + .52) * rad * .9)} L {f(math.cos(a + .52) * rad * .28)} '
        f'{f(math.sin(a + .52) * rad * .28)} Z" fill="{TINTA}"/>'
        for a in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6))
    return en(x, y, circ(0, 0, rad, "#ffcf2e", rad * 0.12) + aspas + circ(0, 0, rad * 0.17, TINTA))


def bomba(uid, x, y, s, giro=0, brillo_t=None):
    """Cabeza nuclear de cartoon: ojiva, aletas, estrella blanca y radiación. Mira hacia arriba."""
    d = "M 0 -250 C 70 -220 98 -120 98 -30 C 98 70 74 130 52 160 L -52 160 C -74 130 -98 70 -98 -30 C -98 -120 -70 -220 0 -250 Z"
    aletas = (p_("M -60 110 L -130 230 L -44 200 Z", "#3d4a38", 9) + p_("M 60 110 L 130 230 L 44 200 Z", "#3d4a38", 9))
    cuerpo = (aletas + p_(d, "#6f7f64", 10) + p_("M -52 -200 C -84 -140 -80 40 -52 130", borde=20, color="#a9bb98")
              + r(-60, 160, 120, 40, "#3d4a38", 9, 8)
              + p_("M -96 -70 Q 0 -44 96 -70 L 98 -30 Q 0 -4 -98 -30 Z", "#ffcf2e", 8)
              + radiacion(0, 62, 52) + p_(estrella_d(0, -130, 40), "#ffffff", 7))
    return en(x, y, cuerpo, s, giro)


def rayos(uid, x, y, s=1.0, semilla=1, n=5, color=AZUL_RAYO, t=0.0):
    """Chispas eléctricas que cambian de forma sin parar."""
    rnd = random.Random(semilla)
    out = atm.brillo(uid + f"r{semilla}", x, y, 170 * s, 170 * s, color, 0.7, 0.9)
    cuadros = []
    for _ in range(3):
        d = ""
        for i in range(n):
            a = i * 2 * math.pi / n + rnd.uniform(-0.5, 0.5)
            px, py = x, y
            d += f"M {f(px)} {f(py)} "
            for paso in range(1, 4):
                rad = paso * rnd.uniform(34, 52) * s
                aa = a + rnd.uniform(-0.55, 0.55)
                d += f"L {f(x + rad * math.cos(aa))} {f(y + rad * math.sin(aa))} "
        cuadros.append(d)
    anim = (f'<animate attributeName="d" dur="0.27s" repeatCount="indefinite" calcMode="discrete" '
            f'values="{";".join(cuadros)}"/>')
    for col, w in ((TINTA, 15 * s), (color, 10 * s), ("#ffffff", 4 * s)):
        out += (f'<path d="{cuadros[0]}" fill="none" stroke="{col}" stroke-width="{f(w)}" '
                f'stroke-linejoin="round" stroke-linecap="round">{anim}</path>')
    return aparece(out, t, 0.15) if t else out


def bola(uid, x, y, rad, t, dur):
    """Explosión de cartoon que se abre en `t`."""
    cuerpo = (atm.brillo(uid, x, y, rad * 2.2, rad * 2.0, "#ff9a2a", 0.8)
              + p_(estrella_d(x, y, rad * 1.15, 11, 0.62), "#e8542a", 9)
              + p_(estrella_d(x, y + 8, rad * 0.8, 9, 0.62), "#ffa52e")
              + p_(estrella_d(x, y + 14, rad * 0.45, 7, 0.62), "#ffe98a"))
    crece = zoom(g(cuerpo, ciclo("translate", ["0 0", "0 -9", "0 0"], 0.5)), x, y, [0, t, t + 0.4],
                 ["0.1", "0.1", "1"], dur, "0.16 1 0.3 1")
    return aparece(crece, t, 0.1) + aparece(atm.humo(uid, x, y - rad * 0.4, "#2b2832", 6, rad * 3, 2.0, rad / 110), t + 0.2)


def hongo(uid, x, base, s, t, dur):
    """Hongo nuclear de cartoon: sube el tallo y se abre la copa."""
    def bolas(lista, color, borde=8):
        return ("".join(circ(a, b, c, TINTA, 0, 1) .replace(f'r="{f(c)}"', f'r="{f(c + borde)}"') for a, b, c in lista)
                + "".join(circ(a, b, c, color) for a, b, c in lista))

    tallo = (p_("M -90 0 C -40 -60 -46 -190 -66 -300 L 66 -300 C 46 -190 40 -60 90 0 Z", "#d9632f", 9)
             + p_("M -20 -10 C -8 -90 -14 -200 -24 -290 L 22 -290 C 14 -200 12 -90 26 -10 Z", "#ffb545")
             + elipse(0, -200, 120, 30, "#ffd27a", 0.95, 7))
    copa = (bolas(((-180, -350, 90), (-70, -420, 120), (80, -430, 112), (185, -355, 88), (0, -330, 120)), "#c94a2c")
            + "".join(circ(a, b, c, "#f0862f") for a, b, c in ((-160, -372, 56), (-55, -450, 80), (80, -452, 70), (10, -350, 76)))
            + "".join(circ(a, b, c, "#ffd25a") for a, b, c in ((-50, -440, 42), (30, -372, 48), (110, -430, 26))))
    pie = bolas(((-150, -10, 56), (-60, -20, 74), (60, -16, 70), (150, -6, 52)), "#8a4a3a", 7)
    cuerpo = (atm.brillo(uid + "h", 0, -350, 520, 440, "#ffb04a", 0.75)
              + zoom(tallo, 0, 0, [0, t, t + 0.6], ["1 0.05", "1 0.05", "1 1"], dur, LLEGA)
              + zoom(g(copa, ciclo("translate", ["0 0", "0 -14", "0 0"], 2.0)), 0, -340, [0, t + 0.15, t + 1.0],
                     ["0.2", "0.2", "1"], dur, LLEGA)
              + pie)
    return aparece(en(x, base, cuerpo, s), max(0.01, t), 0.1)


def cohete(x, y, s, giro, color, estrella_col, t_sube=1.6, dur=4.0, dist=110):
    cuerpo = (p_("M 0 -200 C 46 -160 52 -110 52 -60 L 52 130 L -52 130 L -52 -60 C -52 -110 -46 -160 0 -200 Z", "#e6e8ee", 10)
              + p_("M 0 -200 C 30 -176 44 -140 50 -108 L -50 -108 C -44 -140 -30 -176 0 -200 Z", color, 9)
              + p_("M -52 50 L -104 160 L -52 130 Z M 52 50 L 104 160 L 52 130 Z", color, 9)
              + p_(estrella_d(0, -20, 38), estrella_col, 6) + r(-52, 60, 104, 26, color, 7))
    fuego = g(p_("M -38 134 Q -46 210 0 290 Q 46 210 38 134 Z", "#ff8a2a", 8)
              + p_("M -20 136 Q -24 190 0 232 Q 24 190 20 136 Z", "#ffe37a"),
              ciclo("scale", ["1 1", "1 1.14", "1 1"], 0.22))
    sube = transforma("translate", [0, t_sube], [f"0 {dist}", "0 0"], dur, LLEGA)
    return en(x, y, g(fuego + cuerpo, sube), s, giro)


def foto_boss(uid, x, y, s, giro=0, pie="THE BOSS"):
    """Fotografía de expediente con la cara de The Boss."""
    cuerpo = fijo(BOSS, POSES["de_pie"], 0, 640, 0.95, uid + "p", 0, "neutral")
    foto = (r(-156, -196, 312, 392, "#fbf7ec", 8, 8) + r(-134, -174, 268, 300, "#7d8a92", 5)
            + f'<defs><clipPath id="{uid}cf"><rect x="-134" y="-174" width="268" height="300"/></clipPath></defs>'
            + f'<g clip-path="url(#{uid}cf)">{cuerpo}</g>' + texto(0, 172, pie, 34, TINTA))
    return en(x, y, foto, s, giro)


def sello(x, y, t, palabra, giro=-10, tam=86, color=ROJO, dur=4.0):
    """Sello de goma que cae de golpe."""
    ancho = tam * 0.76 * len(palabra) + 60
    cuerpo = (f'<g fill="none" stroke="{color}" stroke-width="12"><rect x="{f(-ancho / 2)}" y="{f(-tam * 0.78)}" '
              f'width="{f(ancho)}" height="{f(tam * 1.34)}" rx="14"/></g>'
              + texto(0, tam * 0.24, palabra, tam, color, mas=f' textLength="{f(ancho - 56)}" lengthAdjust="spacingAndGlyphs"'))
    golpe = transforma("scale", [0, t, t + 0.18, t + 0.34], ["2.4", "2.4", "0.93", "1"], dur, LLEGA)
    return aparece(en(x, y, g(cuerpo, golpe), 1, giro), t, 0.1)


def tanque(uid, x, y, s=1.0):
    """El arma gigante de Volgin: un tanque enorme que camina sobre dos patas."""
    metal, osc = "#969b86", "#5e6252"
    patas = ""
    for lado in (-1, 1):
        patas += (p_(f"M {lado * 130} -360 L {lado * 260} -260 L {lado * 210} -215 L {lado * 100} -300 Z", osc, 10)
                  + p_(f"M {lado * 205} -270 L {lado * 270} -250 L {lado * 236} -60 L {lado * 182} -70 Z", metal, 10)
                  + circ(lado * 232, -250, 42, osc, 10) + circ(lado * 232, -250, 16, "#b9bcae", 6)
                  + r(lado * 225 - 110, -76, 220, 76, "#2c2e28", 10, 36)
                  + "".join(circ(lado * 225 - 66 + i * 66, -38, 22, "#8a8d80", 7) for i in range(3)))
    casco = (p_("M -250 -470 L -170 -600 L 170 -600 L 250 -470 L 190 -340 L -190 -340 Z", metal, 11)
             + p_("M -170 -600 L -100 -700 L 110 -700 L 170 -600 Z", claro(metal, 0.14), 11)
             + p_("M -250 -470 L 250 -470", borde=8) + r(-70, -668, 140, 30, "#ff5a3a", 7, 12)
             + p_(estrella_d(0, -430, 62), ROJO, 9)
             + "".join(circ(i * 56, -365, 9, "#c9ccbe", 4) for i in range(-3, 4)))
    canon = (r(150, -660, 90, 90, osc, 10, 14) + r(220, -642, 250, 54, metal, 10, 10) + r(450, -656, 56, 82, osc, 10, 10)
             + r(-330, -590, 150, 110, osc, 10, 18)
             + "".join(circ(-300 + i * 45, -560 + j * 45, 15, "#1b1c18", 5) for i in range(3) for j in range(2)))
    cuerpo = g(canon + casco, ciclo("translate", ["0 0", "0 -14", "0 0"], 1.1))
    return en(x, y, atm.brillo(uid + "ojo", 0, -652, 150, 90, "#ff5a3a", 0.8, 1.1) + patas + cuerpo, s)


def sombra_suelo(x, y, rx, op=0.35):
    return elipse(x, y + 8, rx, rx * 0.14, "#05040f", op)


# ================================================================ planos

def S001():
    """Gancho: el arma de Snake entra en cuadro apuntando a su maestra, que lo mira serena."""
    uid, dur = "S001", DUR["S001"]
    base = POSES["de_pie"].con(cabeza_baja=2)
    boss = Actor(BOSS, base, Vista(giro=-6), "neutral", (0, 0), borde="#ffe6c8", luz=1, parpadeos=(1.5,),
                 claves=[(1.2, {}), (2.1, {"pose": base.con(cabeza_baja=9, cabeza_ladeo=-6), "expresion": "tristeza"})])
    enc = encuadrar("primer", boss.esqueleto(), x=540, ajuste=0.86, dy=40)
    fondo = (grad(f"{uid}c", [(0, "#2a0f24"), (0.55, "#a93d3a"), (1, "#f2a85a")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + atm.brillo(uid + "s", 560, 620, 560, 560, "#ffe0a0", 0.75))
    medio = matas(uid, 2, 1080, 1520, 7, 0.4, 1.4)
    # la mano de Snake y la pistola, de espaldas y en primer término
    piel = SNAKE.piel
    mano = (detalle.brazo((-200, 1660), (120, 1350), piel, SNAKE.color)
            + detalle.palma((120, 1350), 84, (232, 1262), 96, piel)
            + p_("M 168 1190 L 470 1010 L 506 1068 L 330 1178 L 368 1300 L 280 1340 L 236 1232 Z", "#343847", 11)
            + p_("M 186 1186 L 468 1018", borde=14, color="#8a93ad")
            + circ(490, 1040, 22, "#14151d", 7)
            + detalle.dedo([(200, 1300), (300, 1250), (338, 1196)], (50, 40, 33), piel)
            + detalle.dedo([(140, 1270), (170, 1190), (240, 1160)], (50, 40, 32), piel))
    entra = transforma("translate", [0, 0.5], ["-260 190", "0 0"], dur, LLEGA)
    tiembla = ciclo("translate", ["0 0", "6 -3", "-4 4", "3 2", "0 0"], 0.5)
    delante = g(g(mano, tiembla), entra)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(boss, enc)], delante=delante,
                 atmosfera=petalos(11, 30, 560), vineta=0.66, foco=(540, 620), t_foto=1.7)


def S002():
    """1964: el mundo partido en dos, con un misil de cada bando apuntándose."""
    uid, dur = "S002", DUR["S002"]
    fondo = (grad(f"{uid}c", [(0, "#070b1e"), (0.7, "#182646"), (1, "#28344e")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + "".join(circ(x, y, 3, "#fff6dc", 0, 0.8, ciclo_attr("opacity", [0.9, 0.2, 0.9], 1.4 + (x % 5) / 4))
                       for x, y in ((random.Random(2 + i).uniform(0, W), random.Random(90 + i).uniform(60, 1400)) for i in range(60)))
             + atm.brillo(uid + "a", 80, 800, 520, 620, "#3f7fe0", 0.45) + atm.brillo(uid + "b", 940, 800, 520, 620, "#e0403f", 0.45))
    tierra = ("M -250 -130 C -170 -230 -40 -230 -40 -160 C -40 -110 -110 -110 -96 -50 C -80 0 -20 10 -40 70 "
              "C -60 130 -90 200 -130 210 C -150 140 -200 100 -190 40 C -250 20 -290 -60 -250 -130 Z "
              "M 60 -220 C 150 -260 260 -180 290 -90 C 250 -60 230 -110 190 -90 C 150 -70 200 -20 150 -10 "
              "C 90 -20 40 -40 60 -90 C 80 -130 20 -180 60 -220 Z "
              "M 60 40 C 130 20 180 60 170 110 C 160 170 110 230 90 200 C 80 150 30 90 60 40 Z")
    globo = (atm.brillo(uid + "g", 0, 0, 440, 440, "#9ac8ff", 0.45) + circ(0, 0, 310, "#2c63a8", 12)
             + f'<defs><clipPath id="{uid}gl"><circle r="304"/></clipPath></defs><g clip-path="url(#{uid}gl)">'
             + g(p_(tierra, "#63a35a", 8), ciclo("translate", ["-34 0", "34 0", "-34 0"], 7))
             + p_("M 0 -320 C 70 -170 -60 -40 20 90 C 70 180 10 240 20 320 L 330 320 L 330 -320 Z", "#d8343f", 0, op=0.55)
             + p_("M 0 -320 C 70 -170 -60 -40 20 90 C 70 180 10 240 20 320", borde=12, color="#fff2c0", extra="")
             + "</g>" + p_("M -250 -150 C -150 -270 30 -300 120 -270", borde=16, color="#ffffff", op=0.3))
    medio = en(512, 800, zoom(globo, 0, 0, [0, 0.7], ["0.6", "1"], dur, LLEGA))
    misiles = (cohete(215, 1020, 0.8, 34, "#2f6fd0", "#ffffff", 1.2, dur, 260)
               + cohete(809, 1020, 0.8, -34, ROJO, "#ffd23f", 1.2, dur, 260))
    ondas = "".join(
        f'<circle cx="512" cy="800" r="320" fill="none" stroke="#ff6a5a" stroke-width="7" opacity="0">'
        f'<animate attributeName="r" begin="{f(b)}s" dur="1.8s" repeatCount="indefinite" values="320;520"/>'
        f'<animate attributeName="opacity" begin="{f(b)}s" dur="1.8s" repeatCount="indefinite" values="0.8;0"/></circle>'
        for b in (0.2, 0.8, 1.4))
    return Plano(uid, dur, esc.Capas(fondo, ondas + medio, ""), actores=[(misiles, None)],
                 rotulos=[rotulo("1964", 330, 150, t=0.25)],
                 vineta=0.55, foco=(512, 800), t_foto=2.4)


def S003():
    """Presentación de Naked Snake: agachado en la selva, alza la mirada a cámara."""
    uid, dur = "S003", DUR["S003"]
    guardia = Pose(brazo_a=((16, 24), (-30, 76)), brazo_b=((20, 30), (-10, 80)), mano_a="puno", mano_b="pistola",
                   pierna_a=((12, -10), (8, -16)), pierna_b=((12, 18), (8, 0)), cabeza_baja=12, torso=6,
                   cabeza_giro=26)
    firme = guardia.con(cabeza_giro=-4, cabeza_baja=4, torso=2)
    snake = Actor(SNAKE, guardia, Vista(giro=14), "neutral", (0.8, 0), borde="#eaf6b8", luz=1, parpadeos=(2.3,),
                  claves=[(0.25, {}), (1.1, {"pose": firme, "expresion": "determinacion", "mirada": (0, 0)})])
    enc = encuadrar("medio", snake.esqueleto(), x=500, dy=70)
    return Plano(uid, dur, selva(uid, 900), actores=[(snake, enc)],
                 atmosfera=atm.polvo(31, 34, "#e8ffc0", 250, 1300, 0.8),
                 rotulos=[rotulo("NAKED SNAKE", 320, 86, t=0.6)],
                 vineta=0.6, foco=(512, 700), t_foto=2.2)


def S004():
    """Contrapicado de The Boss, brazos cruzados; Snake, abajo y de espaldas, la mira."""
    uid, dur = "S004", DUR["S004"]
    cruz = POSES["brazos_cruzados"].con(pierna_a=((10, 0), (6, 0)), pierna_b=((10, 0), (6, 0)))
    boss = Actor(BOSS, cruz.con(cabeza_baja=10, cabeza_giro=8), Vista(giro=-16, picado=-16), "neutral", (-0.2, 0.3),
                 borde="#fff0b0", luz=1, parpadeos=(2.0,),
                 claves=[(0.3, {}), (1.3, {"pose": cruz.con(cabeza_baja=2, cabeza_giro=-14), "expresion": "determinacion",
                                           "mirada": (-0.8, 0.7)})])
    enc = encuadrar("contrapicado", boss.esqueleto(), x=610, ajuste=0.9, dy=150)
    rayos_sol = "".join(p_(f"M 610 640 L {f(610 + 1300 * math.cos(a - .09))} {f(640 + 1300 * math.sin(a - .09))} "
                           f"L {f(610 + 1300 * math.cos(a + .09))} {f(640 + 1300 * math.sin(a + .09))} Z", "#fff4b8", op=0.22)
                        for a in (i * math.pi / 6 for i in range(12)))
    fondo = (grad(f"{uid}c", [(0, "#1d4a46"), (0.6, "#7fae7a"), (1, "#e8e4a0")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + g(rayos_sol, ciclo("rotate", ["-5 610 640", "5 610 640", "-5 610 640"], 6))
             + atm.brillo(uid + "s", 610, 640, 420, 420, "#fffbe0", 0.85))
    medio = "".join(palma_selva(x, 1560, h, 1.1, c, i * 0.4, 7) for i, (x, h, c) in
                    enumerate(((20, 900, "#2f5c38"), (1010, 760, "#2f5c38"))))
    # Snake, de espaldas, pequeño en la esquina: el alumno
    alumno = fijo(SNAKE, POSES["de_pie"].con(cabeza_baja=-14, cabeza_giro=16), 235, 1790, 1.18, uid + "s", 158)
    delante = g(alumno, vaiven(3, 5, 2.8))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(boss, enc)], delante=delante,
                 atmosfera=atm.polvo(41, 30, "#fff6c0", 250, 1300, 0.8),
                 rotulos=[rotulo("THE BOSS", 320, 96, t=0.45)],
                 vineta=0.55, foco=(610, 620), t_foto=2.2)


def avion(x, y, s, color="#1a2e2c"):
    cuerpo = (p_("M -220 0 C -200 -46 120 -50 220 -18 C 244 0 210 30 160 32 L -150 30 Z", color, 8)
              + p_("M -200 -6 L -262 -100 L -214 -100 L -140 -20 Z", color, 8)
              + p_("M -20 -30 L 70 -34 L -30 -92 L -74 -90 Z", oscuro(color, 0.3), 8)
              + p_("M -10 14 L 90 10 L -50 120 L -110 116 Z", color, 8)
              + "".join(circ(120 + i * 30, -14, 8, "#ffd77a") for i in range(3))
              + elipse(36, 46, 10, 52, "#c9d6d2", 0.6) + elipse(-6, 80, 10, 52, "#c9d6d2", 0.6))
    return en(x, y, cuerpo, s)


def S005():
    """Gran general: un avión suelta a los dos sobre la selva soviética."""
    uid, dur = "S005", DUR["S005"]
    rnd = random.Random(5)
    fondo = (grad(f"{uid}c", [(0, "#0b1f2c"), (0.6, "#2d5a52"), (1, "#9ab88a")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + atm.brillo(uid + "l", 780, 300, 260, 260, "#eaf6d8", 0.7) + circ(780, 300, 62, "#eef6dc")
             + p_(f"M {X0} 900 L 90 700 L 220 820 L 400 620 L 600 840 L 760 690 L 920 800 L {X1} 660 L {X1} 1000 L {X0} 1000 Z",
                  "#3a6258", 6))
    bosque = ""
    for i, (y, col, al) in enumerate(((880, "#2c5446", 80), (990, "#234638", 100), (1130, "#1a3829", 130),
                                      (1300, "#122a1e", 160))):
        d = f"M {X0} {y}"
        x = X0
        while x < X1:
            w = rnd.uniform(60, 120)
            d += f" L {f(x + w * .5)} {f(y - rnd.uniform(al * .5, al))} L {f(x + w)} {f(y + rnd.uniform(-14, 14))}"
            x += w
        bosque += p_(d + f" L {X1} {H + 200} L {X0} {H + 200} Z", col, 6) + atm.niebla(uid + str(i), 20 + i, y + 20, "#b9d6c0", 0.42, 5)
    vuela = transforma("translate", [0, dur], ["-260 20", "230 -20"], dur, "0.3 0.3 0.7 0.7")

    def paracaidas(x, y, s, quien, uid_, t):
        cuerdas = p_("M -130 -10 L -10 190 M -44 -30 L -4 190 M 44 -30 L 4 190 M 130 -10 L 10 190", borde=5)
        tela = p_("M -135 0 C -130 -150 130 -150 135 0 Q 90 -34 45 -6 Q 0 -44 -45 -6 Q -90 -34 -135 0 Z", "#6f7d46", 9)
        hombre = fijo(quien, POSES["manos_arriba"].con(pierna_a=((14, 10), (6, -30)), pierna_b=((14, 22), (6, -10))),
                      0, 380, 0.34, uid_, 0, "determinacion")
        baja = transforma("translate", [0, t, dur], ["0 -90", "0 -90", "0 90"], dur, "0.3 0.3 0.7 0.7")
        mece = ciclo("rotate", ["-6", "6", "-6"], 2.4, t)
        return aparece(en(x, y, g(g(cuerdas + tela + hombre, mece), baja), s), t, 0.2)

    caen = paracaidas(350, 690, 1.3, SNAKE, uid + "s", 0.15) + paracaidas(715, 830, 0.9, BOSS, uid + "b", 0.45)
    return Plano(uid, dur, esc.Capas(fondo, g(avion(512, 500, 0.85), vuela) + bosque, ""), actores=[(caen, None)],
                 rotulos=[rotulo("UNIÓN SOVIÉTICA", 320, 68, caja="#d8343f", t=0.2)],
                 vineta=0.55, foco=(512, 800), t_foto=1.9)


def helicoptero(x, y, s):
    color = "#2a1216"
    cuerpo = (p_("M -200 -60 C -120 -150 120 -140 170 -40 C 200 30 130 80 30 80 L -130 70 C -200 60 -230 0 -200 -60 Z", color, 9)
              + p_("M 150 -40 L 390 -70 L 400 -30 L 160 30 Z", color, 9) + p_("M 370 -60 L 420 -150 L 440 -60 Z", color, 9)
              + p_("M -180 -54 C -130 -110 -60 -112 -50 -100 L -60 -20 L -190 -14 Z", "#ffb36a", 7)
              + p_(estrella_d(60, -4, 54), "#e8333a", 8)
              + p_("M -110 80 L -130 130 M 60 80 L 80 130 M -180 132 L 140 132", borde=12, color=color)
              + r(-14, -170, 26, 50, color, 7))
    palas = g(r(-330, -182, 660, 18, "#3a1a1e", 6, 9), ciclo("scale", ["1 1", "0.14 1", "1 1"], 0.2))
    return en(x, y, cuerpo + en(0, 0, g(palas)), s)


def S006():
    """The Boss se va hacia el helicóptero rojo y mira atrás; la mano de Snake no llega."""
    uid, dur = "S006", DUR["S006"]
    fondo = (grad(f"{uid}c", [(0, "#21060c"), (0.55, "#86201f"), (1, "#f08a3a")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + atm.brillo(uid + "s", 700, 760, 520, 420, "#ffd07a", 0.7))
    for x in range(-40, 1100, 130):
        fondo += palma_selva(x, 1000, 260 + (x * 7) % 170, 0.62, "#3a1a1c", (x % 9) / 9)
    medio = (p_(f"M {X0} 960 Q 500 920 {X1} 970 L {X1} {H + 200} L {X0} {H + 200} Z", "#33191a", 7)
             + g(atm.brillo(uid + "h", 400, 690, 420, 250, "#ffd9a0", 0.65) + helicoptero(400, 740, 1.05), ciclo("translate", ["0 0", "0 -12", "0 0"], 0.8))
             + atm.niebla(uid, 6, 990, "#ff9a6a", 0.4, 5))
    ruso = silueta(fijo(SOLDADO, POSES["arma_baja"], 900, 1090, 0.52, uid + "r1", -20)
                   + fijo(SOLDADO, POSES["de_pie"], 560, 1030, 0.4, uid + "r2", 10), uid, "#170a0e")
    anda = POSES["caminar"].con(cabeza_giro=0, torso=3)
    mira = POSES["de_pie"].con(pierna_a=anda.pierna_a, pierna_b=anda.pierna_b, torso=2, cabeza_giro=-96, cabeza_baja=6)
    boss = Actor(BOSS, anda.con(cabeza_giro=0), Vista(giro=146), "neutral", (-0.3, 0), borde="#ffb060", luz=1,
                 parpadeos=(1.9,), claves=[(0.25, {}), (1.05, {"pose": mira, "expresion": "tristeza", "mirada": (-0.7, 0.1)})])
    enc = Encuadre(690, 1200, 0.98)
    aleja = transforma("translate", [0, dur], ["-30 30", "26 -22"], dur, "0.3 0.3 0.7 0.7")
    piel = SNAKE.piel
    mano = (detalle.brazo((-120, 1500), (150, 1190), piel, SNAKE.color)
            + detalle.palma((150, 1190), 56, (222, 1110), 68, piel)
            + "".join(detalle.dedo([(a, b), (c, d), (e, h)], (27, 24, 19), piel, fundir=False) for a, b, c, d, e, h in
                      ((200, 1090, 270, 1020, 336, 992), (228, 1108, 306, 1062, 376, 1046),
                       (246, 1136, 322, 1112, 386, 1110)))
            + detalle.dedo([(160, 1140), (170, 1056), (232, 1006)], (32, 27, 21), piel))
    delante = g(g(mano, ciclo("translate", ["0 0", "8 -6", "0 0"], 0.7)),
                transforma("translate", [0, 0.6], ["-220 140", "0 0"], dur, LLEGA))
    return Plano(uid, dur, esc.Capas(fondo, medio + ruso, ""), actores=[(boss, enc, aleja)], delante=delante,
                 atmosfera=atm.polvo(61, 40, "#ffc08a", 300, 1300, 0.85),
                 vineta=0.66, foco=(600, 800), t_foto=1.8)


def volgin(uid, pose, x, y, s, giro=0, expr="desprecio", claves=(), mirada=(0, 0), **mas):
    a = Actor(VOLGIN, pose, Vista(giro=giro), expr, mirada, claves=list(claves), borde="#8fdcff", luz=-1, **mas)
    return a, Encuadre(x, y, s)


def chispas_en(uid, actor, enc, lados="ab", s=1.0, semilla=1, t=0.0):
    esq = actor.esqueleto()
    out = ""
    for i, n in enumerate(lados):
        x, y = enc.punto(esq.marca("mano_" + n))
        out += rayos(uid + n, x, y + 20 * enc.s, s, semilla + i, t=t)
    return out


def S007():
    """The Boss entrega las dos cabezas nucleares; Volgin las reclama entre chispas."""
    uid, dur = "S007", DUR["S007"]
    fondo = (grad(f"{uid}c", [(0, "#101c1c"), (0.7, "#2f4a40"), (1, "#4a6450")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + "".join(palma_selva(x, 950, 420, 0.8, "#1b332a", x / 500) for x in (40, 260, 760, 990))
             + atm.niebla(uid, 7, 820, "#b9d6c0", 0.45, 6)
             + atm.brillo(uid + "l", 512, 620, 480, 420, "#dff0d0", 0.35))
    medio = p_(f"M {X0} 1000 Q 512 950 {X1} 1000 L {X1} {H + 200} L {X0} {H + 200} Z", "#2a2c22", 8)
    rie = POSES["de_pie"].con(brazo_a=((30, 40), (20, 84)), brazo_b=((30, 40), (20, 84)), mano_a="abierta",
                              mano_b="abierta", torso=4, cabeza_baja=6)
    alza = rie.con(brazo_a=((60, 34), (110, 50)), brazo_b=((60, 34), (110, 50)), cabeza_baja=2)
    v, ev = volgin(uid, rie, 670, 1365, 1.34, -18, "desprecio",
                   [(1.5, {}), (2.2, {"pose": alza, "expresion": "feliz"})], (-0.6, 0.3), parpadeos=(2.6,))
    ofrece = POSES["de_pie"].con(brazo_b=((40, 46), (80, 60)), mano_b="abierta", brazo_a=((10, 0), (6, 6)))
    boss = Actor(BOSS, POSES["de_pie"], Vista(giro=46), "neutral", (0.5, 0.2), borde="#dff0ff", luz=1,
                 parpadeos=(1.2, 3.4), claves=[(0.2, {}), (1.0, {"pose": ofrece})])
    enc_b = Encuadre(232, 1220, 1.0)
    cajon = (r(250, 1035, 524, 170, "#5a4a2c", 11, 14) + p_("M 250 1090 H 774", borde=7)
             + texto(512, 1166, "U.S. ARMY", 52, "#e8dcb0"))
    bombas = (g(bomba(uid, 390, 950, 0.62, -9), transforma("translate", [0, 0.2, 0.9], ["-420 0", "-420 0", "0 0"], dur, LLEGA))
              + g(bomba(uid, 626, 950, 0.62, 9), transforma("translate", [0, 0.55, 1.3], ["-640 0", "-640 0", "0 0"], dur, LLEGA)))
    brillos = atm.brillo(uid + "n", 512, 960, 340, 250, "#ffe27a", 0.45, 1.7)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(boss, enc_b), (v, ev)],
                 delante=brillos + bombas + cajon + chispas_en(uid, v, ev, "ab", 0.75, 7, 1.6),
                 atmosfera=atm.polvo(71, 24, "#dfffc8", 250, 1000, 0.6),
                 rotulos=[rotulo("CORONEL VOLGIN", 320, 70, caja="#d8343f", t=1.4)],
                 vineta=0.66, foco=(560, 800), t_foto=3.2)


def S008():
    """Contrapicado: Volgin dispara el lanzador y la ojiva cruza hacia el laboratorio."""
    uid, dur = "S008", DUR["S008"]
    fondo = (grad(f"{uid}c", [(0, "#0a1420"), (0.6, "#23454a"), (1, "#7a9a78")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)"))
    # el laboratorio, lejos y abajo a la derecha
    lab = (r(650, 935, 270, 95, "#8d9a9c", 7) + r(680, 870, 70, 70, "#a9b4b4", 7) + r(840, 800, 34, 140, "#a9b4b4", 7)
           + "".join(r(666 + i * 42, 962, 24, 30, "#ffe08a", 4) for i in range(6))
           + p_(estrella_d(715, 905, 22), ROJO, 4))
    medio = (p_(f"M {X0} 1030 Q 420 970 {X1} 1035 L {X1} {H + 200} L {X0} {H + 200} Z", "#1c3428", 7) + lab
             + atm.niebla(uid, 8, 1040, "#b9d6c0", 0.45, 5)
             + "".join(palma_selva(x, 1090, 260, 0.7, "#122a20", x / 300, 5) for x in (560, 1020)))
    hombro = Pose(brazo_a=((40, 60), (96, 70)), brazo_b=((52, 30), (172, 46)), mano_a="puno", mano_b="puno",
                  pierna_a=((16, -10), (10, -14)), pierna_b=((16, 16), (10, 0)), torso=-4, cabeza_giro=16, cabeza_ladeo=6)
    retro = hombro.con(torso=-13, cabeza_baja=-4)
    v = Actor(VOLGIN, hombro, Vista(giro=22, picado=-14), "determinacion", (0.8, -0.2), borde="#ffc070", luz=1,
              parpadeos=(2.6,), claves=[(0.85, {}), (1.0, {"pose": retro, "expresion": "feliz"}),
                                        (1.8, {"pose": hombro.con(torso=-6)})])
    enc = Encuadre(330, 1500, 1.55)
    # tubo sobre el hombro, apuntando arriba a la derecha
    tubo = (r(-270, -52, 560, 104, "#4c5a3c", 11, 20) + r(250, -66, 76, 132, "#343f2a", 11, 14)
            + r(-300, -64, 60, 128, "#343f2a", 11, 12) + r(-90, -60, 36, 120, "#2b3322", 7, 6)
            + r(110, -60, 36, 120, "#2b3322", 7, 6) + p_(estrella_d(30, 0, 36), ROJO, 6))
    arma = en(465, 930, tubo, 1.0, -26)
    boca = (465 + 320 * math.cos(math.radians(-26)), 930 + 320 * math.sin(math.radians(-26)))
    ux, uy = math.cos(math.radians(-26)), math.sin(math.radians(-26))
    t = 0.85
    ojiva = bomba(uid, 0, 0, 0.34, 0)
    vuelo = (transforma("translate", [0, t, t + 0.45, t + 0.9, dur - 0.55, dur],
                        [f"{f(boca[0])} {f(boca[1])}", f"{f(boca[0])} {f(boca[1])}", "770 420", "900 470", "830 930", "830 930"],
                        dur, ["0 0 1 1", "0.2 0.8 0.4 1", "0.5 0 0.8 0.6", "0.55 0 0.85 0.4", "0 0 1 1"]))
    gira = transforma("rotate", [0, t, t + 0.45, t + 0.9, dur - 0.55], ["64", "64", "88", "140", "198"], dur)
    misil = aparece(f'<g>{vuelo}<g>{gira}{ojiva}</g></g>', t, 0.05)
    fogon = bola(uid + "f", boca[0] + ux * 20, boca[1] + uy * 20, 86, t, dur)
    humo_tras = aparece(atm.humo(uid + "t", 130, 1080, "#c9d0c8", 7, 260, 1.8, 1.4), t)
    golpe = destello(dur - 0.55, "#fff4cc", 1.0, 0.55)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(humo_tras, None), (v, enc)],
                 delante=arma + se_va(fogon, t + 0.45) + misil + chispas_en(uid, v, enc, "a", 0.7, 3),
                 mover=temblor(t, dur, 20), atmosfera=golpe, vineta=0.62, foco=(512, 750), t_foto=1.45)


def periodico(x, y, s, giro, titular, tam=62, sub="", extra_svg=""):
    cuerpo = (r(-250, -150, 500, 310, "#efe9d8", 9, 6) + texto(0, -102, "NOTICIAS DEL MUNDO", 28, "#4a4636")
              + p_("M -226 -88 H 226", borde=6) + texto(0, -16, titular, tam, TINTA,
                                                        mas=' textLength="452" lengthAdjust="spacingAndGlyphs"'))
    if sub:
        cuerpo += texto(0, 42, sub, 40, ROJO)
    for i in range(4):
        cuerpo += p_(f"M -226 {66 + i * 24} H -20 M 20 {66 + i * 24} H {226 - (i % 2) * 40}", borde=7, color="#8a8576")
    return en(x, y, cuerpo + extra_svg, s, giro)


def S009():
    """El hongo sobre el laboratorio y los periódicos que señalan a Estados Unidos."""
    uid, dur = "S009", DUR["S009"]
    fondo = (grad(f"{uid}c", [(0, "#1c0a14"), (0.55, "#8a2a22"), (1, "#f2a04a")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)"))
    ruinas = p_("M 170 810 L 190 730 L 250 750 L 260 690 L 330 720 L 340 810 Z M 680 810 L 690 710 L 730 760 L 780 700 "
                "L 800 750 L 860 730 L 880 810 Z", "#2a1418", 7)
    medio = (hongo(uid, 512, 800, 0.9, 0.05, dur)
             + p_(f"M {X0} 800 Q 512 750 {X1} 805 L {X1} {H + 200} L {X0} {H + 200} Z", "#2a161a", 8) + ruinas)

    def vuela(svg, t, dx, dy, x, y, giro):
        ent = transforma("translate", [0, t, t + 0.4], [f"{dx} {dy}", f"{dx} {dy}", "0 0"], dur, LLEGA)
        rot = transforma("rotate", [0, t, t + 0.4], [f"{giro} {x} {y}", f"{giro} {x} {y}", f"0 {x} {y}"], dur, LLEGA)
        return aparece(g(g(svg, rot), ent), t, 0.1)

    prensa = (vuela(periodico(265, 1260, 0.74, -16, "¡CULPABLE!", 70), 0.35, -500, 200, 265, 1260, -200)
              + vuela(periodico(770, 1310, 0.74, 14, "¿GUERRA?", 70), 0.55, 500, 250, 770, 1310, 200)
              + vuela(periodico(512, 965, 1.28, -4, "¡FUE EE. UU.!", 70, "EL MUNDO ACUSA"), 0.75, 0, 650, 512, 965, 120))
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(prensa, None)],
                 mover=temblor(0.05, dur, 16), atmosfera=atm.polvo(91, 44, "#ffcf8a", 200, 1400, 0.85) + destello(0.01, "#fff4cc", 0.85, 0.35),
                 vineta=0.62, foco=(512, 650), t_foto=2.0)


def S010():
    """Primerísimo plano de Snake bajo la alarma: lo que está en juego."""
    uid, dur = "S010", DUR["S010"]
    base = POSES["de_pie"].con(cabeza_baja=6)
    snake = Actor(SNAKE, base.con(cabeza_baja=14), Vista(giro=-8), "tristeza", (0, 0.7), borde="#ff6a5a", luz=1,
                  parpadeos=(0.35,), claves=[(0.55, {}), (1.2, {"pose": base.con(cabeza_baja=2),
                                                                "expresion": "determinacion", "mirada": (0, 0)})])
    enc = encuadrar("primerisimo", snake.esqueleto(), x=512, ajuste=0.74, dy=340)
    fondo = (grad(f"{uid}c", [(0, "#14060c"), (0.6, "#4a1016"), (1, "#14060c")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + atm.brillo(uid + "al", 512, 420, 700, 620, "#ff3a2a", 0.75, 1.2)
             + g(cohete(150, 430, 0.85, -14, ROJO, "#ffd23f", 2.6, dur, 320)
                 + cohete(874, 430, 0.85, 14, "#2f6fd0", "#ffffff", 2.6, dur, 320)))
    reloj = (circ(0, 0, 66, "#e8e2d0", 10) + "".join(p_(f"M 0 -54 L 0 -44", borde=6, extra="").replace(
        "<path", f'<path transform="rotate({a})"') for a in range(0, 360, 30))
             + g(p_("M 0 0 L 0 -48", borde=9, color=ROJO), transforma("rotate", [0, dur], ["0", "330"], dur, "0.3 0.3 0.7 0.7"))
             + circ(0, 0, 9, TINTA))
    medio = en(512, 330, reloj, 1.25)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(snake, enc)],
                 atmosfera=atm.polvo(101, 26, "#ff9a7a", 200, 1300, 0.7), vineta=0.74, foco=(512, 700), t_foto=1.8)


def S011():
    """Detalle: la carpeta con la foto de The Boss y el sello de la orden."""
    uid, dur = "S011", DUR["S011"]
    mesa = detalle.mesa(uid, "#4a3524")
    piel, manga = SNAKE.piel, SNAKE.color
    carpeta = (p_("M 150 380 L 420 380 L 468 320 L 700 320 L 730 380 L 880 392 L 862 1300 L 134 1290 Z", "#c9a25e", 11)
               + r(188, 430, 648, 820, "#f2ecd8", 9, 6)
               + texto(512, 505, "ORDEN DIRECTA", 52, TINTA)
               + p_("M 230 535 H 794", borde=7)
               + foto_boss(uid, 430, 740, 0.98, -4)
               + "".join(p_(f"M 620 {600 + i * 46} H {800 - (i % 3) * 36}", borde=10, color="#9a9482") for i in range(7))
               + "".join(p_(f"M 240 {1000 + i * 46} H {780 - (i % 2) * 120}", borde=10, color="#9a9482") for i in range(5)))
    mira = (circ(430, 700, 120, "none", 0) +
            f'<g fill="none" stroke="{ROJO}" stroke-width="11"><circle cx="430" cy="706" r="112"/>'
            f'<path d="M 430 560 V 640 M 430 772 V 852 M 284 706 H 364 M 496 706 H 576"/></g>')
    blanco = aparece(zoom(mira, 430, 706, [0, 1.55, 1.95], ["1.9", "1.9", "1"], dur, LLEGA), 1.55, 0.15)
    manos = ""
    for lado, mx in ((-1, 120), (1, 910)):
        muneca = (mx, 1330)
        manos += (detalle.brazo((mx + lado * 240, 1700), muneca, piel, manga)
                  + detalle.palma(muneca, 66, (mx - lado * 36, 1190), 82, piel)
                  + detalle.dedo([(mx - lado * 40, 1210), (mx - lado * 96, 1130), (mx - lado * 160, 1116)], (48, 40, 32), piel))
    entra = transforma("translate", [0, 0.55], ["0 300", "0 0"], dur, LLEGA)
    t = 1.15
    pieza = carpeta + blanco + sello(560, 930, t, "ELIMINAR", -11, 98, dur=dur)
    pieza = en(0, -120, pieza + manos)
    return Plano(uid, dur, esc.Capas(mesa, "", ""), actores=[(g(g(pieza, temblor(t + 0.18, dur, 14)), entra), None)],
                 atmosfera=atm.brillo(uid + "l", 512, 600, 560, 620, "#ffe2a8", 0.18) + atm.polvo(111, 22, "#ffe2a8", 300, 1150, 0.6),
                 vineta=0.72, foco=(512, 750), t_foto=2.5)


def S012():
    """La misión en un cuadro: Snake corre por la selva, Volgin lo ataca y su tanque revienta."""
    uid, dur = "S012", DUR["S012"]
    escena = selva(uid, 980, 22, noche=True)
    enorme = atm.brillo(uid + "tq", 500, 620, 560, 470, "#d8efc0", 0.55) + tanque(uid, 500, 985, 1.04)
    medio_escena = esc.Capas(escena.fondo, escena.medio + enorme, escena.frente)
    corre = POSES["correr"]
    salta = corre.con(torso=28, cabeza_giro=-24, cabeza_baja=-4)
    snake = Actor(SNAKE, corre, Vista(giro=52), "determinacion", (0.6, 0), borde="#eaf6b8", luz=-1, parpadeos=(3.9,),
                  claves=[(0.3, {"pose": corre.espejo().con(cabeza_giro=0)}), (0.6, {"pose": corre}),
                          (0.9, {"pose": corre.espejo().con(cabeza_giro=0)}), (1.2, {"pose": corre}),
                          (2.0, {}), (2.35, {"pose": salta, "expresion": "miedo"}), (3.0, {}),
                          (3.5, {"pose": corre, "expresion": "determinacion"})])
    enc = Encuadre(245, 1420, 0.8)
    entra = transforma("translate", [0, 1.3], ["-340 40", "0 0"], dur, "0.2 0.7 0.4 1")
    lanza = POSES["de_pie"].con(brazo_a=((40, 40), (60, 76)), brazo_b=((14, 6), (10, 20)), mano_a="abierta",
                                mano_b="puno", cabeza_baja=8, torso=4)
    zarpa = lanza.con(brazo_a=((76, 46), (88, 60)), torso=12)
    v, ev = volgin(uid, lanza, 810, 1375, 0.9, -34, "furia",
                   [(1.6, {}), (2.1, {"pose": zarpa}), (3.0, {}), (3.4, {"pose": lanza, "expresion": "miedo"})],
                   (-0.7, 0.2), parpadeos=(1.2,))
    zx, zy = ev.punto(v.esqueleto().marca("mano_a"))
    zx, zy = ev.punto(rig.Esqueleto(VOLGIN, zarpa, v.vista).marca("mano_a"))
    rayo = ""
    for col, w in ((TINTA, 30), (AZUL_RAYO, 20), ("#ffffff", 8)):
        rayo += p_(f"M {f(zx)} {f(zy)} L {f(zx - 110)} {f(zy + 70)} L {f(zx - 150)} {f(zy + 10)} L {f(zx - 250)} {f(zy + 110)} "
                   f"L {f(zx - 290)} {f(zy + 60)} L 340 1220", borde=w, color=col)
    descarga = (f'<g opacity="0"><animate attributeName="opacity" begin="2.1s" dur="0.75s" calcMode="discrete" '
                f'keyTimes="0;0.14;0.28;0.42;0.6;1" values="1;0.2;1;0.3;1;0"/>{rayo}</g>')
    t = 2.85
    boom = (bola(uid + "a", 290, 500, 70, t, dur) + bola(uid + "b", 690, 700, 62, t + 0.25, dur)
            + bola(uid + "c", 590, 370, 80, t + 0.5, dur))
    return Plano(uid, dur, medio_escena, actores=[(snake, enc, entra), (v, ev)],
                 detras=boom, delante=chispas_en(uid, v, ev, "a", 0.62, 12) + descarga,
                 mover=temblor(t + 0.2, dur, 24),
                 atmosfera=atm.polvo(121, 40, "#e8ffc0", 250, 1300, 0.7) + destello(t, "#ffd89a", 0.7, 0.45),
                 vineta=0.55, foco=(520, 700), t_foto=3.75)


def S013():
    """El plano más bello: cielo limpio, el campo blanco y The Boss esperando."""
    uid, dur = "S013", DUR["S013"]
    boss = Actor(BOSS, POSES["de_pie"], Vista(giro=-8), "neutral", (-0.2, 0), borde="#ffffff", luz=1,
                 parpadeos=(1.9,), claves=[(0.5, {}), (2.0, {"pose": POSES["de_pie"].con(cabeza_ladeo=-6, cabeza_giro=-8)})])
    enc = Encuadre(600, 1030, 0.57)
    llega = POSES["caminar"].con(cabeza_baja=0, torso=2)
    para = POSES["de_pie"].con(brazo_a=((14, 0), (8, 6)), brazo_b=((14, 0), (8, 6)), mano_a="puno", mano_b="puno")
    snake = Actor(SNAKE, llega, Vista(giro=166), "determinacion", (0, 0), borde="#ffffff", luz=1,
                  claves=[(0.45, {"pose": llega.espejo()}), (0.9, {"pose": llega}), (1.6, {"pose": para})])
    enc_s = Encuadre(285, 1420, 0.82)
    avanza = transforma("translate", [0, 1.7], ["-24 70", "0 0"], dur, "0.3 0.5 0.5 1")
    delante = (matas(uid + "d", 9, 1370, 1480, 3, 0.95, 1.4, -60, 560) + matas(uid + "e", 10, 1034, 1070, 2, 0.27, 0.32, 500, 720))
    return Plano(uid, dur, campo(uid, 760), actores=[(boss, enc), (snake, enc_s, avanza)], delante=delante,
                 atmosfera=petalos(131, 46, 420, 300, 1500, tam=(7, 18)) + atm.polvo(132, 24, "#ffffff", 500, 1300, 0.9),
                 vineta=0.22, foco=(560, 760), t_foto=2.6)


def S014():
    """El duelo: chocan, ella cae entre las flores y le tiende su arma."""
    uid, dur = "S014", DUR["S014"]
    t_cae, t_pide, t_blanco = 1.55, 2.4, dur - 0.65
    # ---- primera mitad: el combate
    pelea = POSES["punetazo"]
    para = Pose(brazo_a=((44, 50), (150, 50)), brazo_b=((20, 40), (60, 90)), mano_a="puno", mano_b="puno",
                pierna_a=((12, -18), (8, -26)), pierna_b=((12, 24), (8, 0)), torso=-8)
    boss = Actor(BOSS, pelea.con(torso=4, brazo_b=((24, 30), (-30, 116))), Vista(giro=62), "determinacion", (0.6, 0),
                 borde="#ffffff", luz=1,
                 claves=[(0.3, {"pose": pelea}), (0.65, {"pose": para}), (1.0, {"pose": pelea.espejo()}),
                         (1.4, {"pose": para.con(torso=-24, cabeza_baja=-10), "expresion": "dolor"})])
    snake = Actor(SNAKE, para, Vista(giro=-62), "determinacion", (-0.6, 0), borde="#ffffff", luz=-1,
                  claves=[(0.3, {"pose": para.con(torso=-14)}), (0.65, {"pose": pelea}), (1.0, {"pose": para}),
                          (1.4, {"pose": pelea.con(torso=22)})])
    choques = "".join(
        aparece(se_va(p_(estrella_d(x, y, 86, 9, 0.5), "#fff2a0", 9), t + 0.18, 0.15), t, 0.05)
        for x, y, t in ((540, 780, 0.3), (480, 700, 0.65), (550, 860, 1.0), (500, 760, 1.4)))
    mitad_a = (vivo(uid + "bo", boss, Encuadre(285, 1270, 1.02), dur) + vivo(uid + "sn", snake, Encuadre(742, 1280, 1.04), dur)
               + choques)
    # ---- segunda mitad: tumbada en las flores, vista desde arriba
    suelo = (grad(f"{uid}g", [(0, "#4f8a42"), (1, "#2f6432")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}g)")
             + matas(uid + "s", 41, 60, 1560, 15, 0.62, 1.05))
    echada = Pose(brazo_a=((62, 0), (86, 4)), brazo_b=((24, 20), (10, 40)), mano_a="abierta", mano_b="pistola",
                  pierna_a=((12, 0), (4, 0)), pierna_b=((22, 0), (6, 0)), cabeza_ladeo=-8)
    ofrece = echada.con(brazo_b=((52, 30), (44, 46)), mano_b="pistola", cabeza_ladeo=4, cabeza_baja=4)
    ella = Actor(BOSS, echada, Vista(giro=-6), "tristeza", (0.1, -0.2), luz=1, parpadeos=(3.1,),
                 claves=[(t_cae + 0.35, {}), (t_pide + 0.4, {"pose": ofrece, "expresion": "neutral", "mirada": (0.35, -0.1)})])
    cuerpo = vivo(uid + "el", ella, Encuadre(0, 360 * 1.3, 1.3), dur)
    hueco = elipse(14, 22, 230, 510, "#0b2410", 0.55)
    echado = en(545, 790, hueco + cuerpo, 1.0, -58)
    # las flores que la rodean y la tapan en parte: está tumbada entre ellas
    cerca = (matas(uid + "c", 43, 1230, 1540, 4, 1.0, 1.6)
             + "".join(flor(x, y, s, a) for x, y, s, a in (
                 (150, 800, 1.3, 12), (890, 560, 1.1, -20), (480, 930, 1.0, 40), (880, 1150, 1.5, 8),
                 (230, 1010, 1.2, -15), (620, 1010, 1.15, 25), (805, 1045, 1.0, -30), (700, 1070, 0.9, 10),
                 (120, 640, 0.9, -8), (350, 870, 0.8, 18), (930, 900, 1.2, 0))))
    # la mano de Snake baja hacia el arma que ella le ofrece, y duda
    esq = rig.Esqueleto(BOSS, ofrece, ella.vista)
    q = esq.xy(esq.brazos3["b"][2])
    lx, ly = q[0] * 1.3, (q[1] + 360) * 1.3
    ang = math.radians(-58)
    px = 545 + lx * math.cos(ang) - ly * math.sin(ang)
    py = 790 + lx * math.sin(ang) + ly * math.cos(ang)
    mx, my = px + 175, py - 120
    piel = SNAKE.piel
    mano = (detalle.brazo((mx + 420, my - 300), (mx + 50, my - 36), piel, SNAKE.color)
            + detalle.palma((mx + 50, my - 36), 46, (mx - 10, my + 4), 50, piel)
            + "".join(detalle.dedo([(mx - 10, my + dy), (mx - 58, my + 24 + dy), (mx - 82, my + 60 + dy)],
                                   (21, 18, 15), piel, fundir=False) for dy in (-30, 4))
            + detalle.dedo([(mx + 26, my + 6), (mx + 8, my + 58), (mx - 30, my + 84)], (26, 21, 17), piel))
    baja = transforma("translate", [0, t_pide + 0.3, t_pide + 1.2], ["320 -240", "320 -240", "0 0"], dur, LLEGA)
    mano = g(g(mano, ciclo("translate", ["0 0", "5 -4", "-3 3", "0 0"], 0.45)), baja)
    mitad_b = suelo + echado + cerca + mano
    mitad_b = aparece(zoom(mitad_b, 512, 700, [0, t_cae, dur], ["1.12", "1.12", "1"], dur, "0.2 0.6 0.4 1"), t_cae, 0.25)
    blanco = aparece(r(-10, -10, W + 20, H + 20, "#ffffff"), t_blanco, 0.6)
    return Plano(uid, dur, campo(uid, 700, 8), actores=[(mitad_a, None)],
                 atmosfera=mitad_b + petalos(141, 40, 520, 200, 1500) + destello(t_cae, "#ffffff", 0.9, 0.35) + blanco,
                 vineta=0.3, foco=(512, 800), t_foto=3.4)


def S015():
    """Primer plano: Snake comprende; detrás, el recuerdo sereno de su maestra."""
    uid, dur = "S015", DUR["S015"]
    base = POSES["de_pie"]
    snake = Actor(SNAKE, base.con(cabeza_baja=16), Vista(giro=-26), "tristeza", (-0.2, 0.8), borde="#fff0c0", luz=1,
                  parpadeos=(0.4,), claves=[(0.8, {}), (1.3, {"pose": base.con(cabeza_baja=-3, cabeza_ladeo=-4),
                                                              "expresion": "sorpresa", "mirada": (0, -0.1)}),
                                            (2.6, {}), (3.3, {"expresion": "tristeza", "mirada": (-0.2, 0.2)})])
    enc = encuadrar("primer", snake.esqueleto(), x=620, ajuste=0.82, dy=330)
    memoria = fijo(BOSS, base.con(cabeza_ladeo=10, cabeza_baja=6), 330, 1780, 2.05, uid + "m", 16, "neutral", (0.4, 0.3))
    fondo = (grad(f"{uid}c", [(0, "#2c2a6a"), (0.55, "#d8788a"), (1, "#ffd89a")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + atm.brillo(uid + "s", 300, 560, 520, 520, "#fff4c8", 0.8))
    fantasma = aparece(f'<g>{transforma("translate", [0, dur], ["-30 10", "10 -10"], dur)}{recuerdo(memoria, uid)}</g>',
                       0.5, 1.2, 0.72)
    medio = fantasma + matas(uid, 15, 1120, 1520, 6, 0.55, 1.5)
    return Plano(uid, dur, esc.Capas(fondo, medio, ""), actores=[(snake, enc)],
                 atmosfera=petalos(151, 26, 380), vineta=0.5, foco=(600, 800), t_foto=2.0)


def despacho(uid, hz=900, noche=True):
    pared = "#2c2430"
    fondo = (r(X0, -200, X1 - X0, H + 400, pared)
             + "".join(r(x, -200, 60, hz + 200, "#342b39") for x in range(-100, 1100, 140)))
    ventana = (r(300, 220, 424, 520, "#1b2c56", 12, 8) + circ(640, 320, 36, "#f3f1dc")
               + p_("M 512 220 V 740 M 300 480 H 724", borde=12)
               + r(430, 580, 160, 160, "#0e1630") + p_("M 430 580 Q 510 470 590 580 Z", "#0e1630")
               + r(503, 440, 14, 80, "#0e1630"))
    cortinas = (p_("M 230 180 Q 340 420 270 780 L 200 780 L 200 180 Z", "#7a2430", 9)
                + p_("M 794 180 Q 684 420 754 780 L 824 780 L 824 180 Z", "#7a2430", 9))
    suelo = r(X0, hz, X1 - X0, H, "#3a2720", 8)
    return esc.Capas(fondo + ventana + cortinas, suelo, "")


def bandera(x, y, s):
    franjas = "".join(r(0, i * 34, 250, 34, "#c23a40" if i % 2 == 0 else "#f0ece0") for i in range(9))
    estrellas = "".join(p_(estrella_d(20 + i * 30, 24 + j * 36, 9), "#ffffff") for i in range(4) for j in range(4))
    return en(x, y, p_("M 0 -40 V 760", borde=16, color="#c9a24a") + g(franjas + r(0, 0, 128, 150, "#27407a") + estrellas
              + p_("M 0 0 H 250 V 306 H 0 Z", borde=8), ciclo("skewY", ["-2", "2", "-2"], 3)), s)


def S016():
    """Sobre el hombro del presidente: en secreto, le encarga la deserción a The Boss."""
    uid, dur = "S016", DUR["S016"]
    escena = despacho(uid, 1000)
    escena.medio += bandera(60, 420, 0.9)
    firme = POSES["de_pie"].con(cabeza_baja=2)
    boss = Actor(BOSS, firme, Vista(giro=-20), "neutral", (-0.3, 0), borde="#ffd9a0", luz=-1, parpadeos=(1.3, 3.2),
                 claves=[(1.4, {}), (2.0, {"pose": firme.con(cabeza_baja=15), "mirada": (-0.3, 0.3)}),
                         (2.8, {"pose": firme.con(cabeza_baja=2), "expresion": "determinacion", "mirada": (-0.4, 0)})])
    enc = encuadrar("medio", boss.esqueleto(), x=610, ajuste=0.9, dy=150)
    gesto = POSES["de_pie"].con(cabeza_giro=16, cabeza_baja=4)
    el = fijo(PRESIDENTE, gesto, 180, 1900, 1.75, uid + "p", 164)
    hombro = g(f'<g transform="translate(9 -6)">{silueta(fijo(PRESIDENTE, gesto, 180, 1900, 1.75, uid + "q", 164), uid + "r", "#ffcf8a")}</g>'
               + silueta(el, uid + "h", "#0d0a16"), vaiven(4, 4, 3.0))
    foco = (p_("M 520 -40 L 700 -40 L 960 1300 L 260 1300 Z", "#ffe2a8", op=0.14)
            + atm.brillo(uid + "l", 610, 560, 380, 420, "#ffe2a8", 0.28))
    entrega = transforma("translate", [0, 0.6, 1.4], ["-420 160", "-420 160", "0 0"], dur, LLEGA)
    brazo = (f'<path d="M -330 330 L -150 30 L -96 80 L -200 420 Z" fill="#262b3d" stroke="{TINTA}" stroke-width="10"/>'
             + detalle.palma((-130, 66), 44, (-84, 26), 48, PRESIDENTE.piel))
    sobre = g(en(360, 1220, brazo + r(-150, -100, 300, 200, "#c9a25e", 9, 8) + p_("M -150 -100 L 0 20 L 150 -100", borde=8)
                 + circ(0, 26, 30, ROJO, 7)
                 + detalle.dedo([(-150, 40), (-108, 22), (-66, 30)], (26, 22, 18), PRESIDENTE.piel), 1.0, -10), entrega)
    return Plano(uid, dur, escena, detras=foco, actores=[(boss, enc)], delante=hombro + sobre,
                 atmosfera=atm.polvo(161, 26, "#ffe9b8", 250, 1200, 0.6),
                 rotulos=[rotulo("ALTO SECRETO", 320, 80, caja="#d8343f", t=0.3)],
                 vineta=0.68, foco=(600, 700), t_foto=2.4)


def S017():
    """Para tapar el escándalo, su expediente arde en la chimenea del poder."""
    uid, dur = "S017", DUR["S017"]
    pared = (r(X0, -200, X1 - X0, H + 400, "#241c28")
             + "".join(r(x, -200, 60, 1400, "#2b2231") for x in range(-100, 1100, 140)))
    chimenea = (r(440, 520, 620, 620, "#8a5a48", 11) + r(410, 470, 660, 80, "#b98a68", 11, 10)
                + p_("M 520 1140 V 800 Q 750 590 980 800 V 1140 Z", "#160a0c", 11)
                + atm.brillo(uid + "f", 750, 1000, 460, 420, "#ff8a2a", 0.85, 0.7))
    suelo = r(X0, 1140, X1 - X0, H, "#2c1c18", 8)

    def llama(x, y, s, per, col, fase):
        d = "M -60 0 C -80 -90 -10 -110 -6 -220 C 50 -150 20 -110 46 -92 C 60 -110 62 -130 60 -144 C 100 -90 90 -30 60 0 Z"
        return en(x, y, g(p_(d, col, 6), ciclo("scale", ["1 1", "0.9 1.18", "1.05 0.9", "1 1"], per, fase)), s)

    detras = "".join(llama(x, 1130, s, p, "#e8542a", p) for x, s, p in ((610, 1.5, 0.6), (750, 2.0, 0.75), (890, 1.4, 0.55)))
    delante = "".join(llama(x, 1140, s, p, c, p / 2) for x, s, p, c in
                      ((640, 0.8, 0.5, "#ffa52e"), (750, 1.0, 0.65, "#ffe37a"), (860, 0.75, 0.45, "#ffa52e")))
    cae = transforma("translate", [0, 0.25, 1.3], ["-180 -260", "-180 -260", "0 0"], dur, "0.5 0 0.6 1")
    gira = transforma("rotate", [0, 0.25, 1.3, dur], ["-34 720 900", "-34 720 900", "8 720 900", "18 720 900"], dur)
    ficha = g(g(foto_boss(uid, 720, 900, 0.88, 0), gira), cae)
    quemado = aparece(p_("M 600 1090 C 640 990 690 1070 720 1000 C 760 1070 830 980 850 1090 Z", "#160a0c"), 1.6, 1.0)
    # el presidente, en sombra, de perfil junto al fuego
    brazo = POSES["de_pie"].con(brazo_b=((60, 40), (100, 50)), mano_b="abierta", cabeza_baja=12, torso=5)
    suelta = POSES["de_pie"].con(cabeza_baja=16, torso=3)
    pres = Actor(PRESIDENTE, brazo, Vista(giro=56), "desprecio", (0.6, 0.3), respira=True, parpadeos=(),
                 claves=[(0.45, {}), (1.4, {"pose": suelta})])
    sombra = silueta(vivo(uid + "pr", pres, Encuadre(225, 1330, 1.22), dur), uid + "p", "#0c0812")
    contorno = f'<g transform="translate(14 -6)">{silueta(vivo(uid + "pc", pres, Encuadre(225, 1330, 1.22), dur), uid + "c", "#ff8a3a")}</g>'
    return Plano(uid, dur, esc.Capas(pared, suelo + chimenea + detras, ""),
                 actores=[(ficha + quemado + delante, None), (contorno + sombra, None)],
                 atmosfera=atm.polvo(171, 44, "#ffb05a", 300, 1300, 0.95),
                 vineta=0.72, foco=(640, 800), t_foto=1.6)


def S018():
    """Le prenden la medalla; él ni sonríe."""
    uid, dur = "S018", DUR["S018"]
    firme = POSES["de_pie"].con(cabeza_baja=-2)
    snake = Actor(SNAKE_GALA, firme, Vista(giro=0), "neutral", (0, 0), borde="#ffe6b0", luz=1, parpadeos=(0.9,),
                  claves=[(1.1, {}), (1.7, {"pose": firme.con(cabeza_baja=14, cabeza_ladeo=-6), "expresion": "tristeza",
                                            "mirada": (0.5, 0.8)})])
    enc = encuadrar("medio", snake.esqueleto(), x=500, ajuste=1.0, dy=-20)
    mx, my = enc.punto(snake.esqueleto().xy(snake.esqueleto()._torso((34, 118, 52))))
    medalla = (p_("M -44 -70 L 44 -70 L 20 22 L -20 22 Z", "#2f4f9a", 8) + p_("M -14 -70 L 14 -70 L 7 22 L -7 22 Z", "#ffffff")
               + atm.brillo(uid + "med", 0, 70, 150, 150, "#ffe98a", 0.8, 1.3)
               + p_(estrella_d(0, 76, 66), ORO, 9) + circ(0, 78, 24, "#f7d97a", 7))
    piel = PRESIDENTE.piel
    mano = (detalle.brazo((760, 500), (285, 150), piel, PRESIDENTE.color)
            + detalle.palma((285, 150), 54, (170, 70), 56, piel)
            + detalle.dedo([(180, 60), (100, -10), (34, -52)], (32, 27, 21), piel)
            + detalle.dedo([(220, 120), (120, 90), (40, -30)], (32, 27, 20), piel))
    llega = transforma("translate", [0, 0.8], ["430 250", "0 0"], dur, LLEGA)
    retira = transforma("translate", [0, 1.15, 1.75], ["0 0", "0 0", "600 380"], dur, SUAVE)
    pieza = en(mx, my, g(medalla + g(mano, retira), llega))
    fondo = (grad(f"{uid}c", [(0, "#1a1f38"), (1, "#3a3f5c")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + bandera(40, 250, 1.3) + bandera(760, 250, 1.3)
             + r(X0, -200, X1 - X0, H + 400, "#10132a", op=0.35)
             + atm.brillo(uid + "l", 500, 520, 440, 480, "#fff0c0", 0.4))
    flashes = "".join(aparece(se_va(atm.brillo(uid + f"fl{i}", x, y, 190, 190, "#ffffff", 1.0), t + 0.08, 0.2), t, 0.04)
                      for i, (x, y, t) in enumerate(((110, 800, 0.15), (920, 700, 0.85), (130, 520, 1.9), (900, 900, 2.5))))
    return Plano(uid, dur, esc.Capas(fondo, "", ""), actores=[(snake, enc)], delante=pieza,
                 atmosfera=flashes, vineta=0.68, foco=(500, 650), t_foto=2.3)


def S019():
    """Big Boss ante la tumba de su maestra: saludo, una lágrima y la pregunta."""
    uid, dur = "S019", DUR["S019"]
    fondo = (grad(f"{uid}c", [(0, "#1d2f58"), (0.6, "#7a86a8"), (1, "#e8c8a0")]) + r(X0, -200, X1 - X0, H + 400, f"url(#{uid}c)")
             + atm.brillo(uid + "s", 800, 760, 420, 320, "#ffe2a8", 0.7)
             + nube(160, 660, 0.8, 30, 10, 0.6) + nube(860, 420, 0.6, -30, 12, 0.5))
    for x in range(-40, 1100, 104):
        fondo += palma_selva(x, 900, 190 + (x * 13) % 140, 0.6, "#2f4c4a", (x % 7) / 7)
    medio = (p_(f"M {X0} 880 Q 420 830 {X1} 900 L {X1} {H + 200} L {X0} {H + 200} Z", "#3f6a3c", 8)
             + atm.niebla(uid, 19, 880, "#d8e6dc", 0.5, 5) + matas(uid, 19, 920, 1480, 9, 0.2, 0.9))
    cruz = (p_("M -30 0 V -380 H 30 V 0 Z", "#a9784a", 10) + p_("M -140 -300 H 140 V -236 H -140 Z", "#a9784a", 10)
            + texto(0, -254, "THE BOSS", 40, "#3a2414")
            + p_("M -120 8 Q 0 -74 120 8 Z", "#5a4430", 9))
    ramo = (p_("M -10 40 L 70 -20 M 6 46 L 92 0 M -20 30 L 40 -34", borde=10, color="#3f7a3a")
            + "".join(flor(x, y, s, a) for x, y, s, a in ((66, -36, 1.05, 0), (108, -6, 0.9, 30), (30, -52, 0.85, -20),
                                                           (82, -66, 0.8, 15), (118, -50, 0.7, -10))))
    pon = transforma("translate", [0, 0.5], ["0 -60", "0 0"], dur, LLEGA)
    tumba = sombra_suelo(745, 1170, 190) + en(745, 1170, cruz, 1.12) + en(690, 1190, g(ramo, pon), 1.25)
    firme = POSES["de_pie"].con(pierna_a=((3, 0), (1, 0)), pierna_b=((3, 0), (1, 0)), cabeza_baja=12)
    saludo = firme.con(brazo_a=((126, 10), (202, 10)), mano_a="abierta", cabeza_baja=2)
    snake = Actor(SNAKE, firme, Vista(giro=20), "tristeza", (0.4, 0.3), borde="#ffd9a0", luz=1, parpadeos=(3.0,),
                  claves=[(0.35, {}), (1.1, {"pose": saludo, "mirada": (0.6, 0.1)})])
    enc = Encuadre(315, 1330, 1.12)
    return Plano(uid, dur, esc.Capas(fondo, medio + tumba, ""), actores=[(snake, enc)],
                 delante=matas(uid + "d", 20, 1380, 1520, 3, 1.0, 1.5),
                 atmosfera=petalos(191, 24, 360),
                 rotulos=[rotulo("BIG BOSS", 330, 110, t=0.3)],
                 vineta=0.55, foco=(480, 750), t_foto=3.2)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 20)}


# ================================================================ hojas de reparto

def _lamina(cuerpo, color, sombras):
    suelos = "".join(f'<ellipse cx="{x}" cy="1310" rx="{rx}" ry="30" fill="#05040f" opacity="0.18"/>' for x, rx in sombras)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{color}"/>{suelos}{cuerpo}</svg>')


def hoja_personaje(nombre):
    uid = "hoja" + nombre
    pie = POSES["de_pie"]
    if nombre == "presidente":
        cuerpo = silueta(fijo(PRESIDENTE, pie, 512, 1300, 1.4, uid, 158), uid, "#1c1a2c")
        return _lamina(cuerpo, "#e6e8ec", ((512, 250),))
    p, pose, giro, expr, s = {
        "snake": (SNAKE, pie, 10, "determinacion", 1.4),
        "boss": (BOSS, pie, -10, "neutral", 1.4),
        "volgin": (VOLGIN, POSES["decidido"], 8, "desprecio", 1.55)}[nombre]
    cuerpo = fijo(p, pose, 512, 1300, s, uid, giro, expr)
    if nombre == "volgin":
        esq = rig.Esqueleto(p, pose, Vista(giro=giro))
        for i, n in enumerate("ab"):
            x, y = Encuadre(512, 1300, s).punto(esq.marca("mano_" + n))
            cuerpo += rayos(uid + n, x, y + 24, 0.7, 4 + i)
    return _lamina(cuerpo, "#e6e8ec", ((512, 270),))


HOJAS = ("snake", "boss", "volgin", "presidente")


def main(argv):
    raros = [a for a in argv if a not in PLANOS and a not in HOJAS and a != "hoja"]
    if raros:
        sys.exit(f"No conozco: {' '.join(raros)}")
    SALIDA.mkdir(parents=True, exist_ok=True)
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
            render.png(nav, tmp, SALIDA / f"{k}.png", 0.5)
            tmp.unlink()
            print(k, "ok", flush=True)
    pngs = sorted(SALIDA.glob("S[0-9][0-9][0-9].png"))
    if pngs:
        render.hoja_de_contacto(pngs, SALIDA / "hoja.png", columnas=5, ancho=400)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
