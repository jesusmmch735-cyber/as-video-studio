"""
Los 9 planos de «GTA III: la historia de Claude, el protagonista mudo», en SVG.

    python herramientas/ilustrador/gta_iii_claude.py            # todo
    python herramientas/ilustrador/gta_iii_claude.py S003 S007  # algunos planos
    python herramientas/ilustrador/gta_iii_claude.py reparto    # solo el reparto

Salida: data/ilustraciones/gta_iii_la_historia_de_claude/ con S0xx.svg/.png,
claude/catalina/maria.png y hoja.png. Liberty City 2001, sin marcas.
Claude NUNCA abre la boca: solo neutral, tenso, enfadado, solemne o dolor
(dientes apretados).
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estilo  # noqa: E402
from estilo import (TINTA, W, H, personaje, degradado, resplandor, skyline,  # noqa: E402
                    ladrillos, encuadre, documento, rasterizar, hoja_de_contacto)

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(RAIZ, "data", "ilustraciones", "gta_iii_la_historia_de_claude")

estilo.REPARTO.update({
    "claude": dict(piel="#f0cbb1", pelo=("rapado", "#5a3d26"),
                   ropa=("chaqueta", "#1f1e24"), pantalon="#5b6b3a",
                   zapatos="#2a2118", extras=()),
    "catalina": dict(piel="#d9a27a", pelo=("raya", "#141014"),
                     ropa=("camiseta", "#c8202c"), pantalon="#1c1b22",
                     zapatos="#141014", extras=()),
    "maria": dict(piel="#f3cfb6", pelo=("raya", "#e8c25a"),
                  ropa=("camiseta", "#7b3fa0"), pantalon="#7b3fa0",
                  zapatos="#3a1f4a", extras=()),
    "mafioso": dict(piel="#e8bb98", pelo=("engominado", "#1b1614"),
                    ropa=("traje", "#3a3a44"), corbata="#8a1f1f",
                    pantalon="#2a2a32", zapatos="#111111", extras=()),
    "yakuza": dict(piel="#eac7a0", pelo=("engominado", "#0e0d12"),
                   ropa=("traje", "#15151c"), corbata="#15151c",
                   pantalon="#15151c", zapatos="#111111", extras=("gafas",)),
})

MUJER = {"catalina": dict(pelo="#141014", labios="#c8102e", ondulado=False),
         "maria": dict(pelo="#e8c25a", labios="#d9466a", ondulado=True)}


def _texto(x, y, t, tam, color, fuente="Arial Black, Arial", ancla="middle", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fuente}" font-size="{tam}" '
            f'font-weight="900" fill="{color}" text-anchor="{ancla}" {extra}>{t}</text>')


def _g(x, y, s, voltear=False):
    return f'translate({x} {y}) scale({-s if voltear else s} {s})'


def mano(x, y, s, pose, voltear=False, cual=1):
    """Posición en el lienzo de la mano `cual` de un personaje con esa pose."""
    hx, hy = estilo.POSES[pose][cual][1]
    return x + (-1 if voltear else 1) * s * hx, y + s * hy


# ================================================================ figuras

def _pelo_largo_detras(x, y, s, nombre, voltear=False):
    m = MUJER[nombre]
    if m["ondulado"]:
        d = ("M -120 -560 Q -160 -500 -136 -450 Q -166 -400 -140 -350 Q -150 -300 -110 -300 "
             "Q -80 -330 -70 -380 L 70 -380 Q 80 -330 110 -300 Q 150 -300 140 -350 "
             "Q 166 -400 136 -450 Q 160 -500 120 -560 Q 112 -676 0 -678 Q -112 -676 -120 -560 Z")
    else:
        d = ("M -120 -560 Q -150 -440 -146 -290 L -70 -300 L -70 -380 L 70 -380 L 70 -300 "
             "L 146 -290 Q 150 -440 120 -560 Q 112 -676 0 -678 Q -112 -676 -120 -560 Z")
    return (f'<g transform="{_g(x, y, s, voltear)}" stroke="{TINTA}" stroke-width="{7/(s**0.55):.1f}" '
            f'stroke-linejoin="round"><path d="{d}" fill="{m["pelo"]}"/></g>')


def _detalles_mujer(x, y, s, nombre, voltear=False, boca_abierta=False):
    m = MUJER[nombre]
    sw = 7 / (s ** 0.55)
    if boca_abierta:
        labios = f'<ellipse cx="0" cy="-462" rx="19" ry="24" fill="none" stroke="{m["labios"]}" stroke-width="7"/>'
    else:
        labios = (f'<path d="M -26 -470 Q -13 -482 0 -473 Q 13 -482 26 -470 Q 0 -450 -26 -470 Z" '
                  f'fill="{m["labios"]}" stroke-width="{sw*0.5:.1f}"/>')
    mech = ("M -116 -545 Q -138 -470 -126 -400 L -98 -410 Q -108 -480 -96 -560 Z "
            "M 116 -545 Q 138 -470 126 -400 L 98 -410 Q 108 -480 96 -560 Z")
    if m["ondulado"]:
        mech = ("M -116 -545 Q -140 -500 -124 -460 Q -140 -430 -122 -396 L -98 -410 Q -112 -440 -100 -470 "
                "Q -112 -510 -96 -560 Z M 116 -545 Q 140 -500 124 -460 Q 140 -430 122 -396 L 98 -410 "
                "Q 112 -440 100 -470 Q 112 -510 96 -560 Z")
    return (f'<g transform="{_g(x, y, s, voltear)}" stroke="{TINTA}" stroke-width="{sw:.1f}" '
            f'stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="{mech}" fill="{m["pelo"]}"/>'
            f'<ellipse cx="-66" cy="-482" rx="20" ry="11" fill="#ff7a8a" opacity="0.4" stroke="none"/>'
            f'<ellipse cx="66" cy="-482" rx="20" ry="11" fill="#ff7a8a" opacity="0.4" stroke="none"/>'
            f'<path d="M -50 -530 L -64 -542 M -30 -534 L -34 -548 M 50 -530 L 64 -542 M 30 -534 L 34 -548" '
            f'fill="none" stroke-width="{sw*0.6:.1f}"/>'
            f'{labios}</g>')


def _vestido(x, y, s, voltear=False):
    sw = 7 / (s ** 0.55)
    return (f'<g transform="{_g(x, y, s, voltear)}" stroke="{TINTA}" stroke-width="{sw:.1f}" '
            f'stroke-linejoin="round"><path d="M -82 -262 L 82 -262 L 126 -100 Q 0 -80 -126 -100 Z" '
            f'fill="#7b3fa0"/><path d="M -60 -250 L -84 -110 M 30 -250 L 50 -100" fill="none" '
            f'stroke-width="{sw*0.5:.1f}" stroke-opacity="0.5"/></g>')


def mujer(nombre, x, y, s=1.0, expr="neutral", pose="abajo", mira=0.0, voltear=False,
          piernas="quieto", objeto=None, arma=False):
    abierta = expr in ("sorprendido", "feliz")
    c = _pelo_largo_detras(x, y, s, nombre, voltear)
    c += personaje(nombre, x, y, s, expr, pose, mira=mira, voltear=voltear, piernas=piernas,
                   objeto=objeto)
    if arma:
        c += pistola(*mano(x, y, s, pose, voltear), s, -1 if voltear else 1)
    if nombre == "maria":
        c += _vestido(x, y, s, voltear)
    c += _detalles_mujer(x, y, s, nombre, voltear, abierta)
    return c


def claude(x, y, s=1.0, expr="neutral", pose="abajo", mira=0.0, voltear=False,
           piernas="quieto", arma=False, objeto=None):
    assert expr in ("neutral", "tenso", "enfadado", "solemne", "dolor"), "Claude no abre la boca"
    c = ""
    c += personaje("claude", x, y, s, expr, pose, mira=mira, voltear=voltear, piernas=piernas,
                   objeto=objeto)
    # cuello alto de la chaqueta de cuero y un brillo
    sw = 7 / (s ** 0.55)
    c += (f'<g transform="{_g(x, y, s, voltear)}" stroke="{TINTA}" stroke-width="{sw:.1f}" stroke-linejoin="round">'
          '<path d="M -50 -436 L -8 -410 L -30 -380 L -64 -420 Z M 50 -436 L 8 -410 L 30 -380 L 64 -420 Z" fill="#2c2b33"/>'
          '<path d="M -62 -340 Q -66 -300 -56 -270" fill="none" stroke="#6a6a78" stroke-width="5" stroke-opacity="0.7"/></g>')
    if arma:
        c += pistola(*mano(x, y, s, pose, voltear), s, -1 if voltear else 1)
    return c


def pistola(hx, hy, s, dir_=1):
    return (f'<g transform="translate({hx:.1f} {hy:.1f}) scale({dir_*s:.3f} {s:.3f})" stroke="{TINTA}" '
            f'stroke-width="5" stroke-linejoin="round">'
            '<path d="M -12 -34 L 78 -34 L 78 -12 L 14 -12 L 10 12 L -12 12 Z" fill="#3a3c46"/>'
            '<path d="M -4 -28 L 70 -28" stroke="#8a8e9c" stroke-width="3"/></g>')


def boca_canon(hx, hy, s, dir_=1):
    return hx + dir_ * s * 82, hy - s * 23


def fogonazo(x, y, r, id_):
    pts, pts2 = [], []
    for i in range(16):
        a = i / 16 * 2 * math.pi
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{x + rr*math.cos(a):.0f},{y + rr*math.sin(a):.0f}")
        a2 = a + 0.2
        rr2 = r * 0.55 if i % 2 == 0 else r * 0.25
        pts2.append(f"{x + rr2*math.cos(a2):.0f},{y + rr2*math.sin(a2):.0f}")
    return (resplandor(x, y, r * 2.4, "#ffd34a", 0.7, id_) +
            f'<polygon points="{" ".join(pts)}" fill="#ff8a2a" stroke="{TINTA}" stroke-width="5" stroke-linejoin="round"/>'
            f'<polygon points="{" ".join(pts2)}" fill="#fff1a8"/>')


def bocadillo(x, y, w, h, texto, cola_x, cola_y, tam=60):
    return (f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            f'<path d="M {x-w*0.18} {y+h*0.3} L {cola_x} {cola_y} L {x+w*0.08} {y+h*0.36} Z" fill="#faf7eb"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="{h/2}" fill="#faf7eb"/>'
            f'<path d="M {x-w*0.16} {y+h*0.3} L {x+w*0.06} {y+h*0.34}" stroke="#faf7eb" stroke-width="12"/></g>'
            + _texto(x, y + tam * 0.18, texto, tam, TINTA))


def lluvia(n, semilla, opacidad=0.5, color="#dfe6f2"):
    rnd = random.Random(semilla)
    s = []
    for _ in range(n):
        x, y = rnd.uniform(-100, W + 100), rnd.uniform(0, H)
        lg = rnd.uniform(30, 70)
        s.append(f'<path d="M {x:.0f} {y:.0f} l {-lg*0.25:.0f} {lg:.0f}"/>')
    return f'<g stroke="{color}" stroke-width="3" opacity="{opacidad}" stroke-linecap="round">{"".join(s)}</g>'


def bolsa_dinero(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            '<path d="M -60 0 Q -80 -70 -30 -100 L -40 -125 L 40 -125 L 30 -100 Q 80 -70 60 0 Z" fill="#c9b07a"/>'
            '<path d="M -36 -110 L 36 -110" stroke-width="8" stroke="#6b4228"/></g>'
            + _texto(x, y - 30 * s, "$", int(58 * s), "#3f6e2a"))


def coche_policia(x, y, voltear=False, s=1.0):
    t = f'translate({x} {y}) scale({-s if voltear else s} {s})'
    return (f'<g transform="{t}" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            '<path d="M -200 0 L -200 -80 L -120 -86 L -70 -150 L 110 -150 L 160 -86 L 220 -80 L 220 0 Z" fill="#faf7eb"/>'
            '<path d="M -200 -40 L 220 -40 L 220 0 L -200 0 Z" fill="#182b5c"/>'
            '<path d="M -55 -140 L 30 -140 L 30 -90 L -100 -90 Z M 45 -140 L 100 -140 L 140 -90 L 45 -90 Z" fill="#34528c"/>'
            '<rect x="-30" y="-172" width="40" height="22" rx="6" fill="#ff4a5a"/>'
            '<rect x="12" y="-172" width="40" height="22" rx="6" fill="#4aa3ff"/>'
            '<circle cx="-120" cy="0" r="36" fill="#1b1a22"/><circle cx="-120" cy="0" r="14" fill="#8a919f"/>'
            '<circle cx="140" cy="0" r="36" fill="#1b1a22"/><circle cx="140" cy="0" r="14" fill="#8a919f"/></g>')


# ================================================================ banco (vestíbulo)

def mundo_vestibulo():
    s = ["<defs>" + degradado("paredVes", [(0, "#d9cfb4"), (1, "#b9ad8e")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#paredVes)"/>']
    s.append(f'<rect x="0" y="0" width="1024" height="120" fill="#8f8466" stroke="{TINTA}" stroke-width="5"/>')
    for lx in (200, 512, 824):
        s.append(f'<path d="M {lx} 120 L {lx} 200" stroke="{TINTA}" stroke-width="4"/>'
                 f'<path d="M {lx-50} 240 L {lx-20} 200 L {lx+20} 200 L {lx+50} 240 Z" fill="#c9a24a" stroke="{TINTA}" stroke-width="5"/>'
                 + resplandor(lx, 250, 200, "#fff0b8", 0.55, f"lampVes{lx}"))
    # mostrador con ventanillas
    s.append(f'<rect x="0" y="420" width="1024" height="44" fill="#6b4228" stroke="{TINTA}" stroke-width="5"/>')
    for x in (90, 330, 570, 810):
        s.append(f'<g stroke="{TINTA}" stroke-width="5"><rect x="{x}" y="464" width="140" height="300" fill="#a8c4d6"/>'
                 f'<path d="M {x} 520 L {x+140} 520" fill="none"/>'
                 f'<path d="M {x+14} 540 L {x+50} 540 L {x+14} 640 Z" fill="#ffffff" opacity="0.35" stroke="none"/></g>')
    s.append(_texto(512, 455, "BANCO", 34, "#eed29d", extra='letter-spacing="8"'))
    s.append(f'<rect x="0" y="760" width="1024" height="250" fill="#7a4b2e" stroke="{TINTA}" stroke-width="6"/>'
             f'<rect x="0" y="760" width="1024" height="30" fill="#5a361f" stroke="{TINTA}" stroke-width="5"/>')
    for x in range(40, 1024, 200):
        s.append(f'<rect x="{x}" y="820" width="150" height="150" rx="8" fill="none" stroke="#4a2c1a" stroke-width="6"/>')
    # columnas de mármol a los lados
    for x in (90, 844):
        s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="{x}" y="120" width="90" height="900" fill="#ece5d2"/>'
                 f'<rect x="{x-14}" y="120" width="118" height="40" fill="#d9cfb4"/><rect x="{x-14}" y="990" width="118" height="40" fill="#d9cfb4"/>'
                 f'<path d="M {x+30} 160 L {x+30} 990 M {x+60} 160 L {x+60} 990" stroke-width="2" stroke-opacity="0.4"/></g>')
    # suelo ajedrezado
    s.append(f'<path d="M -400 1020 L 1424 1020 L 1424 2400 L -400 2400 Z" fill="#e8e0cc" stroke="{TINTA}" stroke-width="5"/>')
    s.append('<defs><clipPath id="sueloVes"><rect x="0" y="1020" width="1024" height="516"/></clipPath></defs>')
    celdas = []
    for fila, y in enumerate(range(1020, 1560, 90)):
        for col, x in enumerate(range(-200, 1300, 120)):
            if (fila + col) % 2:
                celdas.append(f'<rect x="{x}" y="{y}" width="120" height="90" fill="#3f4659"/>')
    s.append(f'<g clip-path="url(#sueloVes)" opacity="0.8">{"".join(celdas)}</g>')
    # bolsas de dinero sobre el mostrador
    s.append(bolsa_dinero(250, 1000, 0.7) + bolsa_dinero(780, 1000, 0.7))
    return "".join(s)


def S001():
    c = mundo_vestibulo()
    c += claude(512, 1480, 1.25, "neutral", "abajo", mira=0)
    c += bocadillo(740, 420, 230, 140, "...", 610, 560, 80)
    return documento(c)


# ================================================================ callejón del banco

def mundo_callejon():
    s = ["<defs>" + degradado("cieloCal", [(0, "#0f1530"), (1, "#3a3f6a")]) +
         degradado("sueloCal", [(0, "#3a3d4a"), (1, "#5a5d6a")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloCal)"/>',
         skyline(700, 33, x0=300, x1=724, hmin=120, hmax=400, colores=("#1a2040", "#222a50"), luz=0.3)]
    s.append(ladrillos(0, 0, 330, 1100, 3, tonos=("#6e3a2a", "#5c3020", "#7a4432")))
    s.append(f'<path d="M 330 0 L 330 1100" stroke="{TINTA}" stroke-width="6"/>')
    s.append(f'<path d="M 694 0 L 1024 0 L 1024 1100 L 694 1100 Z" fill="#6f7689" stroke="{TINTA}" stroke-width="6"/>')
    for y in range(60, 1000, 120):
        s.append(f'<path d="M 694 {y} L 1024 {y}" stroke="#5e6478" stroke-width="4"/>')
    # puerta trasera del banco
    s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="740" y="640" width="190" height="420" fill="#4a4f60"/>'
             f'<rect x="720" y="560" width="230" height="60" fill="#c9a24a"/></g>'
             + _texto(835, 602, "BANCO", 34, "#3b2a22")
             + f'<circle cx="770" cy="850" r="10" fill="#c9a24a" stroke="{TINTA}" stroke-width="3"/>'
             + resplandor(835, 600, 230, "#ffe7a3", 0.5, "luzPuerta"))
    # contenedor y escalera de incendios
    s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="40" y="880" width="260" height="170" fill="#3f6e52"/>'
             f'<path d="M 30 880 L 310 880 L 290 840 L 50 840 Z" fill="#2f5a40"/></g>')
    s.append('<g stroke="#1a1a24" stroke-width="6" fill="none"><path d="M 60 300 L 300 300 M 60 520 L 300 520"/>'
             '<path d="M 80 300 L 280 520 M 60 260 L 60 300 M 300 260 L 300 300"/></g>')
    # suelo mojado
    s.append(f'<path d="M -400 1060 L 1424 1060 L 1424 2400 L -400 2400 Z" fill="url(#sueloCal)" stroke="{TINTA}" stroke-width="5"/>')
    s.append('<ellipse cx="560" cy="1300" rx="220" ry="34" fill="#7a86a8" opacity="0.35"/>'
             '<ellipse cx="300" cy="1460" rx="160" ry="24" fill="#7a86a8" opacity="0.3"/>')
    return "".join(s)


def S002():
    c = mundo_callejon()
    c += bolsa_dinero(560, 1460, 0.9)
    c += claude(780, 1440, 1.0, "dolor", "costado", mira=-1, voltear=True)
    s = 1.05
    mx, my = mano(300, 1460, s, "senalar")
    c += mujer("catalina", 300, 1460, s, "confiado", "senalar", mira=1, arma=True)
    bx, by = boca_canon(mx, my, s)
    c += fogonazo(bx + 30, by, 50, "fogS002")
    return documento(encuadre(c, 512, 1080, 1.2))


def S003():
    c = mundo_callejon()
    # la policía llega por el fondo
    c += coche_policia(512, 1100, s=0.45)
    c += resplandor(470, 1010, 260, "#ff4a5a", 0.6, "rojoCal") + resplandor(560, 1010, 260, "#4aa3ff", 0.6, "azulCal")
    # Catalina se va con el botín
    c += mujer("catalina", 820, 1190, 0.55, "confiado", "bolsa", mira=1, piernas="andar", objeto="bolsa")
    # Claude tirado en el suelo
    c += f'<ellipse cx="420" cy="1400" rx="340" ry="36" fill="{TINTA}" opacity="0.25"/>'
    c += f'<g transform="rotate(90 140 1340)">{claude(140, 1340, 0.85, "dolor", "abajo")}</g>'
    c += bocadillo(470, 1080, 180, 110, "...", 560, 1200, 64)
    return documento(c)


# ================================================================ puente de noche

def mundo_puente():
    s = ["<defs>" + degradado("cieloPue", [(0, "#070b1e"), (1, "#26305a")]) +
         degradado("aguaPue", [(0, "#101830"), (1, "#1c2648")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloPue)"/>',
         f'<circle cx="820" cy="180" r="50" fill="#efece0" stroke="{TINTA}" stroke-width="4"/>',
         skyline(720, 51, hmin=80, hmax=360, colores=("#141c3c", "#1a2448", "#202b52"), luz=0.35),
         '<rect x="0" y="720" width="1024" height="300" fill="url(#aguaPue)"/>']
    for i in range(20):
        x = (i * 137) % 1024
        s.append(f'<path d="M {x} {760 + (i*53) % 180} l 60 0" stroke="#eed29d" stroke-width="3" opacity="0.4"/>')
    # torre y cables del puente
    s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="120" y="200" width="60" height="760" fill="#5e6478"/>'
             f'<rect x="240" y="200" width="60" height="760" fill="#5e6478"/>'
             f'<rect x="110" y="260" width="200" height="40" fill="#4a4f60"/><rect x="110" y="560" width="200" height="40" fill="#4a4f60"/></g>')
    s.append('<g stroke="#9aa2b4" stroke-width="5" fill="none">'
             '<path d="M 300 230 Q 640 760 1100 700"/><path d="M 120 230 Q -60 600 -200 640"/></g>')
    for x in range(360, 1024, 60):
        t = (x - 300) / 800
        yc = (1 - t) ** 2 * 230 + 2 * (1 - t) * t * 760 + t * t * 700
        s.append(f'<path d="M {x} {yc:.0f} L {x} 950" stroke="#9aa2b4" stroke-width="3"/>')
    # calzada
    s.append(f'<rect x="0" y="940" width="1024" height="40" fill="#8e94a6" stroke="{TINTA}" stroke-width="5"/>'
             f'<path d="M -400 980 L 1424 980 L 1424 2400 L -400 2400 Z" fill="#40444f" stroke="{TINTA}" stroke-width="6"/>')
    for x in range(-100, 1124, 180):
        s.append(f'<path d="M {x} 1260 L {x+100} 1260" stroke="#eed29d" stroke-width="10"/>')
    return "".join(s)


def furgon(x, y, ang=0):
    return (f'<g transform="translate({x} {y}) rotate({ang})" stroke="{TINTA}" stroke-width="7" stroke-linejoin="round">'
            '<path d="M -260 0 L -260 -250 L 120 -250 L 120 0 Z" fill="#2f3f6e"/>'
            '<path d="M 120 0 L 120 -190 L 200 -190 L 250 -110 L 250 0 Z" fill="#2f3f6e"/>'
            '<path d="M 135 -175 L 190 -175 L 230 -115 L 135 -115 Z" fill="#9fb8d0"/>'
            '<rect x="-260" y="-130" width="510" height="34" fill="#faf7eb"/>'
            '<rect x="-230" y="-220" width="70" height="40" fill="#1b2244"/><rect x="-140" y="-220" width="70" height="40" fill="#1b2244"/>'
            '<path d="M -215 -220 L -215 -180 M -195 -220 L -195 -180 M -175 -220 L -175 -180 '
            'M -125 -220 L -125 -180 M -105 -220 L -105 -180 M -85 -220 L -85 -180" stroke-width="4"/>'
            '<rect x="-20" y="-276" width="60" height="26" rx="6" fill="#ff4a5a"/>'
            '<circle cx="-170" cy="0" r="46" fill="#1b1a22"/><circle cx="-170" cy="0" r="18" fill="#8a919f"/>'
            '<circle cx="160" cy="0" r="46" fill="#1b1a22"/><circle cx="160" cy="0" r="18" fill="#8a919f"/></g>'
            f'<g transform="translate({x} {y}) rotate({ang})">{_texto(-70, -103, "POLICÍA", 30, "#182b5c")}</g>')


def S004():
    c = mundo_puente()
    c += furgon(520, 1200, -9)
    # coche del cartel que embiste
    c += f'<g transform="translate(870 1250) scale(0.55)">{coche(0, 0, "#3a3a3a")}</g>'
    # la explosión del ataque
    c += '<g fill="#4a4f60" opacity="0.85" stroke="none"><circle cx="760" cy="840" r="70"/><circle cx="660" cy="780" r="90"/><circle cx="560" cy="700" r="60"/></g>'
    c += fogonazo(720, 1010, 160, "boomS004")
    # Claude huye hacia la cámara, por la izquierda
    c += claude(250, 1410, 0.95, "tenso", "correr", mira=-1, voltear=True, piernas="correr")
    return documento(c)


# ================================================================ ciudad gris y lluviosa

def mundo_ciudad_gris():
    s = ["<defs>" + degradado("cieloGri", [(0, "#5f6676"), (1, "#9aa0ac")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloGri)"/>',
         skyline(760, 61, hmin=200, hmax=560, colores=("#6a7080", "#737a8a", "#5f6574"), ventana="#d6d0b8", luz=0.2)]
    # restaurante italiano y club japonés, sin marcas
    s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="0" y="420" width="440" height="620" fill="#7a4a3a"/>'
             f'<rect x="584" y="380" width="440" height="660" fill="#3a3f4f"/></g>')
    s.append(f'<g stroke="{TINTA}" stroke-width="5"><path d="M 80 720 L 420 720 L 440 790 L 60 790 Z" fill="#2f7a3f"/>'
             '<path d="M 130 720 L 115 790 M 210 720 L 200 790 M 290 720 L 290 790 M 370 720 L 380 790" stroke="#faf7eb" stroke-width="14"/>'
             '<rect x="110" y="820" width="130" height="220" fill="#ffd98a" opacity="0.7"/><rect x="280" y="820" width="130" height="220" fill="#ffd98a" opacity="0.7"/></g>')
    s.append(_texto(260, 690, "TRATTORIA", 42, "#eed29d"))
    s.append(f'<g stroke="{TINTA}" stroke-width="5"><rect x="610" y="640" width="300" height="80" fill="#b3202a"/>'
             '<rect x="650" y="770" width="220" height="270" fill="#1b1a22"/></g>')
    for lx in (630, 890):
        s.append(f'<ellipse cx="{lx}" cy="820" rx="26" ry="38" fill="#e8505b" stroke="{TINTA}" stroke-width="4"/>'
                 + resplandor(lx, 820, 90, "#ff6a6a", 0.5, f"farolGri{lx}"))
    s.append(_texto(760, 694, "CLUB DRAGÓN", 34, "#faf7eb"))
    # acera mojada con reflejos
    s.append(f'<path d="M -400 1040 L 1424 1040 L 1424 2400 L -400 2400 Z" fill="#59606e" stroke="{TINTA}" stroke-width="5"/>'
             '<rect x="140" y="1080" width="120" height="300" fill="#2f7a3f" opacity="0.2"/>'
             '<rect x="700" y="1080" width="120" height="300" fill="#b3202a" opacity="0.2"/>')
    return "".join(s)


def S005():
    c = mundo_ciudad_gris()
    c += personaje("mafioso", 240, 1440, 0.85, "confiado", "entregar", mira=1, objeto="carpeta")
    c += personaje("yakuza", 790, 1440, 0.85, "solemne", "senalar", mira=-1, voltear=True)
    c += claude(512, 1500, 1.0, "solemne", "abajo", mira=0)
    c += bocadillo(512, 760, 170, 110, "...", 520, 860, 64)
    c = encuadre(c, 512, 768 + 90, 1.0)
    c += lluvia(260, 5, 0.55)
    return documento(c)


# ================================================================ garaje de la bomba

def coche(x, y, color="#c9a24a"):
    return (f'<g transform="translate({x} {y})" stroke="{TINTA}" stroke-width="7" stroke-linejoin="round">'
            f'<path d="M -330 0 L -330 -110 L -200 -130 L -120 -230 L 140 -230 L 220 -130 L 340 -110 L 340 0 Z" fill="{color}"/>'
            '<path d="M -100 -215 L 0 -215 L 0 -140 L -170 -140 Z M 20 -215 L 130 -215 L 190 -140 L 20 -140 Z" fill="#9fb8d0"/>'
            '<path d="M -330 -60 L 340 -60" stroke-width="4"/>'
            '<circle cx="-200" cy="0" r="56" fill="#1b1a22"/><circle cx="-200" cy="0" r="22" fill="#8a919f"/>'
            '<circle cx="210" cy="0" r="56" fill="#1b1a22"/><circle cx="210" cy="0" r="22" fill="#8a919f"/></g>')


def bomba(x, y, s=1.0, cifra="00:05"):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            '<rect x="-90" y="-60" width="40" height="120" rx="14" fill="#c0282f"/>'
            '<rect x="-46" y="-60" width="40" height="120" rx="14" fill="#c0282f"/>'
            '<rect x="-2" y="-60" width="40" height="120" rx="14" fill="#c0282f"/>'
            '<rect x="-100" y="-10" width="150" height="20" fill="#3a3c46"/>'
            '<rect x="50" y="-46" width="130" height="70" rx="8" fill="#1b1a22"/>'
            '<path d="M 50 -30 Q 20 -80 -30 -60 M 60 20 Q 20 60 -60 50" stroke="#2f5fa3" stroke-width="5" fill="none"/></g>'
            + resplandor(x + 115 * s, y - 10 * s, 110 * s, "#ff3a3a", 0.45, f"bomba{x}{y}")
            + _texto(x + 115 * s, y + 4 * s, cifra, int(36 * s), "#ff3a3a", fuente="Courier New, monospace"))


def mundo_garaje():
    s = ['<rect width="1024" height="1536" fill="#6a6f78"/>']
    for y in range(0, 1040, 80):
        s.append(f'<path d="M 0 {y} L 1024 {y}" stroke="#5a5f68" stroke-width="5"/>')
    s.append(f'<rect x="0" y="0" width="1024" height="90" fill="#3a3d46" stroke="{TINTA}" stroke-width="5"/>'
             '<rect x="380" y="100" width="260" height="22" rx="6" fill="#e9f2ff"/>'
             + resplandor(510, 120, 260, "#e9f2ff", 0.4, "tuboGar"))
    # tablero con la foto de Catalina y el hilo rojo
    s.append(f'<rect x="110" y="240" width="400" height="320" fill="#b8824f" stroke="{TINTA}" stroke-width="6"/>')
    s.append(f'<g transform="rotate(-5 215 370)"><rect x="140" y="270" width="150" height="190" fill="#faf7eb" stroke="{TINTA}" stroke-width="4"/>'
             '<rect x="152" y="282" width="126" height="150" fill="#c9ccd6"/>'
             + _pelo_largo_detras(215, 470, 0.22, "catalina")
             + personaje("catalina", 215, 470, 0.22, "confiado", "abajo")
             + _detalles_mujer(215, 470, 0.22, "catalina") + "</g>")
    s.append(f'<rect x="330" y="280" width="150" height="60" fill="#faf7eb" stroke="{TINTA}" stroke-width="4"/>'
             + _texto(405, 322, "CARTEL", 30, "#b3202a"))
    s.append(f'<rect x="320" y="400" width="160" height="120" fill="#e8e0cc" stroke="{TINTA}" stroke-width="4"/>'
             '<path d="M 335 425 L 465 425 M 335 450 L 450 450 M 335 475 L 460 475" stroke="#7f889c" stroke-width="4"/>'
             '<path d="M 215 285 L 405 290 L 400 410" stroke="#c0282f" stroke-width="4" fill="none"/>'
             f'<circle cx="215" cy="285" r="8" fill="#c0282f" stroke="{TINTA}" stroke-width="2"/>'
             f'<circle cx="405" cy="290" r="8" fill="#c0282f" stroke="{TINTA}" stroke-width="2"/>')
    # persiana del garaje
    s.append(f'<rect x="560" y="220" width="420" height="820" fill="#8e94a6" stroke="{TINTA}" stroke-width="6"/>')
    for y in range(250, 1040, 40):
        s.append(f'<path d="M 560 {y} L 980 {y}" stroke="#6f7689" stroke-width="4"/>')
    s.append(f'<path d="M -400 1040 L 1424 1040 L 1424 2400 L -400 2400 Z" fill="#7f848c" stroke="{TINTA}" stroke-width="5"/>'
             '<ellipse cx="300" cy="1420" rx="140" ry="30" fill="#4a4f58" opacity="0.5"/>')
    return "".join(s)


def S006():
    c = mundo_garaje()
    c += coche(620, 1330, "#5a7a9a")
    c += bomba(560, 1380, 1.0)
    c += claude(230, 1500, 1.0, "tenso", "senalar", mira=1)
    return documento(encuadre(c, 500, 1040, 1.1))


# ================================================================ laboratorio del cartel

def mundo_laboratorio():
    s = ["<defs>" + degradado("nieblaLab", [(0, "#2a3a2a"), (1, "#4a5a3a")]) + "</defs>",
         '<rect width="1024" height="1536" fill="#3a4038"/>']
    for x in range(0, 1024, 128):
        s.append(f'<rect x="{x}" y="0" width="128" height="1040" fill="none" stroke="#2a302a" stroke-width="5"/>')
    # ventana con la ciudad cubierta de humo verde
    s.append(f'<rect x="250" y="120" width="524" height="360" fill="url(#nieblaLab)" stroke="{TINTA}" stroke-width="8"/>')
    s.append(skyline(480, 71, x0=254, x1=770, hmin=80, hmax=280, colores=("#1f2a22", "#26332a"), ventana="#a6f06b", luz=0.3))
    s.append('<rect x="250" y="120" width="524" height="360" fill="#7aff6a" opacity="0.15"/>'
             f'<rect x="250" y="120" width="524" height="360" fill="none" stroke="{TINTA}" stroke-width="8"/>'
             f'<path d="M 512 120 L 512 480 M 250 300 L 774 300" stroke="{TINTA}" stroke-width="6"/>')
    for lx in (200, 824):
        s.append(f'<path d="M {lx} 0 L {lx} 520" stroke="{TINTA}" stroke-width="4"/>'
                 f'<path d="M {lx-60} 580 L {lx-24} 520 L {lx+24} 520 L {lx+60} 580 Z" fill="#3f6e52" stroke="{TINTA}" stroke-width="5"/>'
                 f'<path d="M {lx-60} 580 L {lx+60} 580 L {lx+200} 1100 L {lx-200} 1100 Z" fill="#c9ff9a" opacity="0.12"/>')
    # estanterías con paquetes y bidones
    s.append(f'<g stroke="{TINTA}" stroke-width="5">'
             '<rect x="80" y="620" width="200" height="16" fill="#6b4228"/><rect x="80" y="800" width="200" height="16" fill="#6b4228"/>'
             '<rect x="744" y="620" width="200" height="16" fill="#6b4228"/><rect x="744" y="800" width="200" height="16" fill="#6b4228"/></g>')
    for bx, by in ((90, 560), (170, 560), (100, 740), (190, 740), (760, 560), (840, 560), (770, 740), (860, 740)):
        s.append(f'<rect x="{bx}" y="{by}" width="64" height="60" rx="6" fill="#f2efe4" stroke="{TINTA}" stroke-width="4"/>'
                 f'<path d="M {bx} {by+30} L {bx+64} {by+30}" stroke="#c9c2ad" stroke-width="4"/>')
    s.append(f'<g stroke="{TINTA}" stroke-width="5"><rect x="90" y="880" width="100" height="160" rx="12" fill="#2f6b9a"/>'
             '<rect x="200" y="900" width="100" height="140" rx="12" fill="#2f6b9a"/>'
             '<rect x="830" y="880" width="100" height="160" rx="12" fill="#c9a24a"/></g>')
    s.append(f'<path d="M -400 1040 L 1424 1040 L 1424 2400 L -400 2400 Z" fill="#5a5f58" stroke="{TINTA}" stroke-width="5"/>')
    return "".join(s)


def mesa_paquetes():
    s = (f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
         '<path d="M 140 1180 L 884 1180 L 940 1260 L 84 1260 Z" fill="#c9ccd6"/>'
         '<rect x="84" y="1260" width="856" height="36" fill="#9aa0ac"/>'
         '<rect x="110" y="1296" width="26" height="220" fill="#7f848c"/><rect x="890" y="1296" width="26" height="220" fill="#7f848c"/></g>')
    rnd = random.Random(9)
    for i in range(9):
        x = 170 + i * 76
        y = 1220 - (i % 3) * 18
        s += (f'<rect x="{x}" y="{y-40}" width="70" height="46" rx="6" fill="#f2efe4" stroke="{TINTA}" stroke-width="4" '
              f'transform="rotate({rnd.randint(-6, 6)} {x+35} {y-17})"/>')
    s += (resplandor(250, 1110, 120, "#a6f06b", 0.5, "frascoLab") +
          f'<g stroke="{TINTA}" stroke-width="5"><path d="M 220 1150 L 240 1090 L 260 1090 L 280 1150 Z" fill="#a6f06b"/>'
          '<rect x="238" y="1060" width="24" height="32" fill="#e8f1ff"/></g>')
    return s


def S007():
    c = mundo_laboratorio()
    c += claude(560, 1420, 1.0, "enfadado", "sostener", mira=-0.6, arma=True)
    c += mesa_paquetes()
    return documento(encuadre(c, 512, 960, 1.18))


# ================================================================ la presa al anochecer

def mundo_presa():
    s = ["<defs>" + degradado("ocasoPre", [(0, "#241a44"), (0.5, "#8a3f6a"), (0.85, "#f08a4a"), (1, "#f6c06a")]) +
         degradado("hormigonPre", [(0, "#a8a294"), (1, "#7a7568")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#ocasoPre)"/>',
         resplandor(800, 560, 300, "#ffd28a", 0.6, "solPre"),
         '<circle cx="800" cy="570" r="70" fill="#ffd28a"/>',
         '<path d="M 0 640 Q 200 500 400 600 L 400 760 L 0 760 Z" fill="#3a2a4a"/>',
         '<path d="M 600 640 Q 800 540 1024 600 L 1024 760 L 600 760 Z" fill="#3a2a4a"/>']
    # muro curvo de la presa
    s.append(f'<path d="M -50 640 Q 512 560 1074 640 L 1074 1100 L -50 1100 Z" fill="url(#hormigonPre)" stroke="{TINTA}" stroke-width="6"/>')
    for x in range(0, 1100, 110):
        ytop = 640 - 80 * (1 - ((x - 512) / 562) ** 2)
        s.append(f'<path d="M {x} {ytop:.0f} L {x + (x-512)*0.15:.0f} 1100" stroke="#6f6a5e" stroke-width="5"/>')
    for y in (760, 880, 1000):
        s.append(f'<path d="M -50 {y} Q 512 {y-60} 1074 {y}" stroke="#6f6a5e" stroke-width="4" fill="none"/>')
    # coronación con barandilla, donde están ellos
    s.append(f'<path d="M -400 1100 L 1424 1100 L 1424 2400 L -400 2400 Z" fill="#b8b2a2" stroke="{TINTA}" stroke-width="6"/>'
             f'<rect x="-20" y="1040" width="1064" height="18" fill="#5a5f68" stroke="{TINTA}" stroke-width="4"/>')
    for x in range(20, 1024, 70):
        s.append(f'<rect x="{x}" y="1040" width="12" height="70" fill="#5a5f68" stroke="{TINTA}" stroke-width="3"/>')
    s.append(f'<rect x="-20" y="1090" width="1064" height="18" fill="#5a5f68" stroke="{TINTA}" stroke-width="4"/>')
    return "".join(s)


def S008():
    c = mundo_presa()
    c += mujer("catalina", 230, 1470, 0.85, "confiado", "senalar", mira=1, arma=True)
    c += mujer("maria", 815, 1480, 0.8, "sorprendido", "cabeza", mira=-1, voltear=True)
    c += claude(620, 1500, 0.9, "enfadado", "entregar", mira=-1)
    return documento(encuadre(c, 512, 1090, 1.08))


def S009():
    s = ['<rect width="1024" height="1536" fill="#07060f"/>']
    pts = []
    for i in range(24):
        a = i / 24 * 2 * math.pi
        r = 330 if i % 2 == 0 else 220
        pts.append(f"{512 + r*math.cos(a):.0f},{640 + r*math.sin(a)*0.8:.0f}")
    s.append(resplandor(512, 640, 520, "#ffcc33", 0.25, "brilloBang"))
    s.append(f'<polygon points="{" ".join(pts)}" fill="#ffcc33" stroke="#faf7eb" stroke-width="10" stroke-linejoin="round"/>')
    s.append(_texto(512, 700, "¡BANG!", 150, "#c8202c",
                    extra=f'stroke="{TINTA}" stroke-width="8" paint-order="stroke" transform="rotate(-6 512 660)"'))
    # el bocadillo de María, cortado de golpe
    s.append('<g stroke="#5a5870" stroke-width="5" fill="none" stroke-dasharray="18 12">'
             '<path d="M 140 300 Q 140 200 300 200 L 420 200"/></g>'
             + _texto(270, 265, "bla, bla...", 40, "#5a5870"))
    return documento("".join(s))


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 10)}


# ================================================================ reparto

def ficha(nombre):
    c = '<rect width="1024" height="1536" fill="#eef0f4"/>'
    c += f'<ellipse cx="512" cy="1180" rx="260" ry="36" fill="{TINTA}" opacity="0.15"/>'
    if nombre == "claude":
        c += claude(512, 1180, 1.3, "neutral", "abajo")
    elif nombre == "catalina":
        c += mujer("catalina", 512, 1180, 1.3, "confiado", "jarras", mira=0.5)
    else:
        c += mujer("maria", 512, 1180, 1.3, "sorprendido", "entregar", mira=0.5)
    return documento(c)


def _escribir(nombre, svg_txt):
    svg = os.path.join(SALIDA, f"{nombre}.svg")
    with open(svg, "w", encoding="utf-8") as fh:
        fh.write(svg_txt)
    rasterizar(svg, os.path.join(SALIDA, f"{nombre}.png"))
    print(nombre, "ok")


def main(pedidos):
    os.makedirs(SALIDA, exist_ok=True)
    if not pedidos or "reparto" in pedidos:
        for n in ("claude", "catalina", "maria"):
            _escribir(n, ficha(n))
    planos = [p for p in pedidos if p in PLANOS] if pedidos else sorted(PLANOS)
    for sid in planos:
        _escribir(sid, PLANOS[sid]())
    pngs = [os.path.join(SALIDA, f"{k}.png") for k in sorted(PLANOS)
            if os.path.exists(os.path.join(SALIDA, f"{k}.png"))]
    hoja_de_contacto(pngs, os.path.join(SALIDA, "hoja.png"), columnas=5, ancho=260)


if __name__ == "__main__":
    main(sys.argv[1:])
