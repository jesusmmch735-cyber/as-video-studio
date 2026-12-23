"""
Los 13 planos de «GTA San Andreas: la historia de CJ», dibujados en SVG.

    python herramientas/ilustrador/gta_sa_cj.py            # todos
    python herramientas/ilustrador/gta_sa_cj.py S003 S007  # algunos

Salida: data/ilustraciones/gta_san_andreas_la_historia_de_cj/S0xx.svg y .png,
mas hoja.png con todos los planos para revisarlos de un vistazo.

El render recorta el centro a 9:16 (x entre 80 y 944) y los subtitulos caen
hacia y=1000: las caras van por encima de y=950.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estilo  # noqa: E402
from estilo import (TINTA, W, H, personaje, degradado, resplandor,  # noqa: E402
                    palmera, skyline, ladrillos, documento, rasterizar,
                    hoja_de_contacto)

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(RAIZ, "data", "ilustraciones", "gta_san_andreas_la_historia_de_cj")

VERDE_GROVE = "#2f7d3a"
MORADO = "#6b3d8f"
PIEL_CJ = "#6e4128"

estilo.REPARTO.update({
    "carl": dict(piel=PIEL_CJ, pelo=("rapado", "#120d0b"),
                 ropa=("camiseta", "#f4f1e8"), pantalon="#3a5a8c",
                 zapatos="#f3f1ea", extras=()),
    "sweet": dict(piel="#5e3722", pelo=("rapado", "#120d0b"),
                  ropa=("camiseta", VERDE_GROVE), pantalon="#2c2f3a",
                  zapatos="#f3f1ea", extras=()),
    "big_smoke": dict(piel="#7a4a2e", pelo=("gorro", VERDE_GROVE),
                      ropa=("camiseta", VERDE_GROVE), pantalon="#2c2f3a",
                      zapatos="#1b1a22", extras=("gafas",)),
    "ryder": dict(piel="#7d4a2e", pelo=("rapado", "#120d0b"),
                  ropa=("camiseta", "#3d6fb0"), pantalon="#8a7a5a",
                  zapatos="#1b1a22", extras=("gafas",)),
    "tenpenny": dict(piel="#5a3420", pelo=("rapado", "#120d0b"),
                     ropa=("chaqueta", "#1d2a4a"), pantalon="#1d2a4a",
                     zapatos="#111111", extras=()),
    "rival": dict(piel="#6a3d26", pelo=("rapado", "#120d0b"),
                  ropa=("sudadera", MORADO), pantalon="#2c2f3a",
                  zapatos="#1b1a22", extras=()),
    "pandillero": dict(piel="#6a3d26", pelo=("rapado", "#120d0b"),
                       ropa=("camiseta", VERDE_GROVE), pantalon="#2c2f3a",
                       zapatos="#f3f1ea", extras=()),
})


def _texto(x, y, t, tam, color, fuente="Arial Black, Arial", ancla="middle", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fuente}" font-size="{tam}" '
            f'font-weight="900" fill="{color}" text-anchor="{ancla}" {extra}>{t}</text>')


# ================================================================ encima del personaje
# Mismo sistema de coordenadas que estilo.personaje: pies en (0, 0), cabeza en
# (0, -530) con radio 115, hombros en (+-74, -392).

def _capa(x, y, s, voltear, contenido):
    sw = 7.0 / (s ** 0.55)
    return (f'<g transform="translate({x} {y}) scale({-s if voltear else s} {s})" '
            f'stroke="{TINTA}" stroke-width="{sw:.1f}" stroke-linejoin="round" '
            f'stroke-linecap="round">{contenido}</g>')


def _tirantes(piel):
    """Camiseta de tirantes: hombros y escote al aire."""
    return (f'<ellipse cx="-64" cy="-402" rx="22" ry="28" fill="{piel}"/>'
            f'<ellipse cx="64" cy="-402" rx="22" ry="28" fill="{piel}"/>'
            f'<path d="M -38 -430 Q 0 -384 38 -430 Z" fill="{piel}" stroke="none"/>'
            f'<path d="M -38 -430 Q 0 -384 38 -430" fill="none"/>'
            '<path d="M -60 -432 A 115 115 0 0 0 60 -432" fill="none"/>')


def _panza(color):
    """Se dibuja ANTES del personaje: lo ensancha sin tapar los brazos."""
    return (f'<ellipse cx="0" cy="-300" rx="132" ry="150" fill="{color}"/>'
            '<ellipse cx="0" cy="-300" rx="132" ry="150" fill="url(#sombraCuerpo)" stroke="none"/>')


_GORRA_POLICIA = ('<path d="M -116 -628 Q -136 -726 0 -740 Q 136 -726 116 -628 Z" fill="#1d2a4a"/>'
                  '<rect x="-118" y="-640" width="236" height="30" rx="8" fill="#121b33"/>'
                  '<path d="M -104 -612 Q 0 -572 104 -612 Q 0 -598 -104 -612 Z" fill="#0f0e26"/>'
                  '<path d="M 0 -706 L 16 -688 L 0 -670 L -16 -688 Z" fill="#e0b84a"/>')
_PLACA = ('<path d="M -40 -392 L -32 -374 L -14 -372 L -28 -360 L -24 -342 L -40 -352 '
          'L -56 -342 L -52 -360 L -66 -372 L -48 -374 Z" fill="#e0b84a"/>'
          '<path d="M -82 -262 L 82 -262" fill="none" stroke="#111111" stroke-width="14"/>'
          '<rect x="-12" y="-272" width="24" height="20" fill="#c9a24a"/>')
_GORRA_VISERA = ('<path d="M -116 -580 Q -122 -690 0 -694 Q 122 -690 116 -580 Z" fill="#c9c2a8"/>'
                 '<path d="M 30 -600 Q 150 -604 190 -578 Q 120 -566 40 -578 Z" fill="#c9c2a8"/>'
                 '<path d="M 0 -694 L 0 -582" fill="none" stroke-width="3"/>')
_BIGOTE = '<path d="M -42 -486 Q 0 -508 42 -486 Q 0 -494 -42 -486 Z" fill="#120d0b"/>'
_PANUELO = ('<path d="M -120 -590 Q -118 -672 0 -676 Q 118 -672 120 -590 Q 0 -616 -120 -590 Z" fill="' + MORADO + '"/>'
            '<path d="M 110 -600 L 150 -570 L 140 -610 Z" fill="' + MORADO + '"/>')
_VENDA = ('<path d="M -116 -578 Q 0 -616 116 -578 L 114 -548 Q 0 -588 -114 -548 Z" fill="#f4f1e8"/>'
          '<ellipse cx="60" cy="-574" rx="16" ry="10" fill="#b3202a" stroke="none"/>')
_LAGRIMAS = ('<path d="M -44 -502 Q -52 -478 -44 -466 Q -36 -478 -44 -502 Z" fill="#7fc4f0"/>'
             '<path d="M 44 -502 Q 36 -470 44 -454 Q 52 -470 44 -502 Z" fill="#7fc4f0"/>')


def carl(x, y, s, expr="neutral", pose="abajo", mira=0.0, voltear=False, piernas="quieto", objeto=None):
    return (personaje("carl", x, y, s, expr, pose, mira, voltear, objeto, piernas)
            + _capa(x, y, s, voltear, _tirantes(PIEL_CJ)))


def sweet(x, y, s, expr="neutral", pose="abajo", mira=0.0, voltear=False, piernas="quieto", herido=False):
    capa = _BIGOTE + (_VENDA if herido else "")
    return personaje("sweet", x, y, s, expr, pose, mira, voltear, None, piernas) + _capa(x, y, s, voltear, capa)


def smoke(x, y, s, expr="neutral", pose="abajo", mira=0.0, voltear=False, piernas="quieto",
          objeto=None, llora=False):
    return (_capa(x, y, s, voltear, _panza(VERDE_GROVE))
            + personaje("big_smoke", x, y, s, expr, pose, mira, voltear, objeto, piernas)
            + (_capa(x, y, s, voltear, _LAGRIMAS) if llora else ""))


def ryder(x, y, s, expr="neutral", pose="abajo", mira=0.0, voltear=False, piernas="quieto"):
    return personaje("ryder", x, y, s, expr, pose, mira, voltear, None, piernas) + _capa(x, y, s, voltear, _GORRA_VISERA)


def tenpenny(x, y, s, expr="tenso", pose="abajo", mira=0.0, voltear=False, piernas="quieto"):
    return (personaje("tenpenny", x, y, s, expr, pose, mira, voltear, None, piernas)
            + _capa(x, y, s, voltear, _PLACA + _GORRA_POLICIA))


def rival(x, y, s, expr="confiado", pose="abajo", mira=0.0, voltear=False, objeto=None):
    return personaje("rival", x, y, s, expr, pose, mira, voltear, objeto) + _capa(x, y, s, voltear, _PANUELO)


# ================================================================ objetos

def coche_patrulla(x, y, s=1.0, luces=True, voltear=False):
    """Coche patrulla blanco y negro de perfil, ruedas en y."""
    g = (f'<g transform="translate({x} {y}) scale({-s if voltear else s} {s})" stroke="{TINTA}" '
         f'stroke-width="6" stroke-linejoin="round">'
         '<path d="M -230 -40 L -230 -110 Q -226 -126 -200 -130 L -120 -136 L -70 -200 L 90 -200 '
         'L 140 -136 L 220 -128 Q 236 -122 236 -100 L 236 -40 Z" fill="#f4f1e8"/>'
         '<path d="M -230 -100 L 236 -100 L 236 -40 L -230 -40 Z" fill="#1b1a22"/>'
         '<path d="M -100 -136 L -60 -186 L 0 -186 L 0 -136 Z M 14 -136 L 14 -186 L 82 -186 L 120 -136 Z" fill="#9fc2dc"/>'
         '<path d="M -40 -100 L -40 -46 M 60 -100 L 60 -46" fill="none" stroke="#f4f1e8" stroke-width="4"/>'
         '<circle cx="-140" cy="-40" r="40" fill="#1b1a22"/><circle cx="-140" cy="-40" r="16" fill="#8a919f"/>'
         '<circle cx="150" cy="-40" r="40" fill="#1b1a22"/><circle cx="150" cy="-40" r="16" fill="#8a919f"/>'
         '<rect x="-40" y="-222" width="40" height="22" rx="6" fill="#d8323c"/>'
         '<rect x="0" y="-222" width="40" height="22" rx="6" fill="#2f6fe0"/></g>')
    if luces:
        g = (resplandor(x - 20 * s, y - 212 * s, 160 * s, "#ff3b47", 0.55, f"luzR{x}{y}")
             + resplandor(x + 20 * s, y - 212 * s, 160 * s, "#3b7bff", 0.55, f"luzA{x}{y}") + g)
    return g


def maleta(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            '<path d="M -26 0 L -26 -26 L 26 -26 L 26 0" fill="none"/>'
            '<rect x="-80" y="0" width="160" height="120" rx="14" fill="#8a5a34"/>'
            '<path d="M -80 40 L 80 40" fill="none" stroke-width="4"/>'
            '<rect x="-14" y="30" width="28" height="20" fill="#c9a24a"/></g>')


def fajo(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{TINTA}" stroke-width="4">'
            '<rect x="-46" y="-22" width="92" height="44" rx="4" fill="#6fae5f"/>'
            '<rect x="-12" y="-22" width="24" height="44" fill="#eed29d"/>'
            '<circle cx="-30" cy="0" r="8" fill="none" stroke-width="3"/></g>')


def humo(x, y, escala, semilla, color="#3a3540", opacidad=0.85):
    rnd = random.Random(semilla)
    s = []
    for i in range(9):
        cx = x + rnd.uniform(-60, 60) * escala + i * 18 * escala
        cy = y - i * 70 * escala
        r = (50 + i * 12) * escala
        s.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}"/>')
    return f'<g fill="{color}" opacity="{opacidad}">{"".join(s)}</g>'


def llamas(x, y, escala, brillo=True):
    return ((resplandor(x, y - 60 * escala, 220 * escala, "#ffb347", 0.7, f"fuego{x}{y}") if brillo else "")
            + f'<g transform="translate({x} {y}) scale({escala})" stroke="{TINTA}" stroke-width="5" stroke-linejoin="round">'
            '<path d="M -70 0 Q -90 -80 -40 -120 Q -40 -70 -10 -60 Q -30 -140 20 -190 Q 20 -110 60 -90 '
            'Q 70 -130 60 -150 Q 110 -90 80 0 Z" fill="#f08a2a"/>'
            '<path d="M -36 0 Q -40 -50 -10 -70 Q 0 -40 20 -40 Q 20 -80 40 -100 Q 66 -50 46 0 Z" fill="#ffd25a" stroke-width="3"/></g>')


def cartel(x, y, t, ancho=220, color="#2f7d3a"):
    """Placa de calle sobre poste."""
    return (f'<rect x="{x-6}" y="{y}" width="12" height="320" fill="#8a919f" stroke="{TINTA}" stroke-width="4"/>'
            f'<rect x="{x-ancho/2}" y="{y-46}" width="{ancho}" height="56" rx="6" fill="{color}" stroke="{TINTA}" stroke-width="5"/>'
            f'<rect x="{x-ancho/2+6}" y="{y-40}" width="{ancho-12}" height="44" rx="4" fill="none" stroke="#f4f1e8" stroke-width="3"/>'
            + _texto(x, y - 6, t, 30, "#f4f1e8"))


# ================================================================ Grove Street

_CIELOS = {
    "dia": [(0, "#6fb6e0"), (0.7, "#bfe0ee"), (1, "#f5e3b0")],
    "ocaso": [(0, "#3b2c63"), (0.4, "#b4547a"), (0.75, "#f2a65a"), (1, "#fbd38d")],
    "noche": [(0, "#0b0f2a"), (0.7, "#2a2358"), (1, "#5a3a6a")],
}


def _casa(x, base, w, h, color, semilla, noche=False):
    rnd = random.Random(semilla)
    luz = "#ffd98a" if noche else "#9fc2dc"
    s = (f'<g stroke="{TINTA}" stroke-width="5" stroke-linejoin="round">'
         f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{color}"/>'
         f'<path d="M {x-20} {base-h} L {x+w/2} {base-h-70} L {x+w+20} {base-h} Z" fill="#7a4a3a"/>'
         f'<rect x="{x+w*0.42}" y="{base-h*0.62}" width="{w*0.16}" height="{h*0.62}" fill="#6b4228"/>'
         f'<rect x="{x+w*0.1}" y="{base-h*0.7}" width="{w*0.22}" height="{h*0.3}" fill="{luz}"/>'
         f'<rect x="{x+w*0.68}" y="{base-h*0.7}" width="{w*0.22}" height="{h*0.3}" fill="{luz}"/>'
         f'<path d="M {x+w*0.3} {base-h*0.25} L {x+w*0.7} {base-h*0.25}" stroke-width="4"/>'
         f'<rect x="{x+w*0.3}" y="{base-h*0.25}" width="{w*0.4}" height="10" fill="#c9b98f" stroke-width="3"/></g>')
    if rnd.random() < 0.5:
        s += (f'<path d="M {x+w*0.08} {base-h*0.72} L {x+w*0.36} {base-h*0.72}" stroke="#2a2c40" stroke-width="3"/>'
              f'<path d="M {x+w*0.66} {base-h*0.72} L {x+w*0.94} {base-h*0.72}" stroke="#2a2c40" stroke-width="3"/>')
    return s


def mundo_grove(hora="dia", graffiti=None):
    """La plaza de Grove Street: casas bajas, palmeras y la calle en primer plano."""
    noche = hora == "noche"
    s = ["<defs>" + degradado(f"cielo_{hora}", _CIELOS[hora]) + "</defs>",
         f'<rect width="1024" height="1536" fill="url(#cielo_{hora})"/>']
    if hora == "dia":
        s.append(resplandor(820, 230, 220, "#fff6c9", 0.8, "solDia"))
        s.append(f'<circle cx="820" cy="230" r="56" fill="#fff3c4"/>')
    elif hora == "ocaso":
        s.append(resplandor(512, 640, 400, "#ffe2a0", 0.8, "solOcaso"))
        s.append(f'<circle cx="512" cy="650" r="90" fill="#ffe2a0"/>')
    else:
        s.append(f'<circle cx="800" cy="220" r="46" fill="#efece0" stroke="{TINTA}" stroke-width="4"/>')
        rnd = random.Random(3)
        s.append('<g fill="#faf7eb">' + "".join(
            f'<circle cx="{rnd.randint(0, 1024)}" cy="{rnd.randint(0, 500)}" r="{rnd.uniform(1.5, 3):.1f}"/>'
            for _ in range(60)) + "</g>")
    sky_col = ("#4a3560", "#5b3f6b", "#523a66") if hora != "dia" else ("#7d98b8", "#6f8aab", "#8aa4c2")
    s.append(skyline(700, 21, hmin=60, hmax=240, colores=sky_col, ventana="#ffd98a",
                     luz=0.5 if noche else 0.25))
    s.append('<rect x="0" y="690" width="1024" height="20" fill="#5b3f6b" opacity="0.5"/>')
    colores = ["#d9a46a", "#b8c48a", "#e0c28f", "#a8c8a0", "#d99a7a"]
    if hora != "dia":
        colores = ["#a8705a", "#8a8a62", "#b08a62", "#7a9478", "#a8705e"]
    for i, cx in enumerate((-60, 200, 460, 720, 980)):
        s.append(_casa(cx, 830, 230, 160 + (i % 2) * 20, colores[i], i, noche))
    s.append(f'<path d="M 0 830 L 1024 830 L 1024 880 L 0 880 Z" fill="{"#5d9a52" if hora == "dia" else "#3f6a40"}" '
             f'stroke="{TINTA}" stroke-width="4"/>')
    for x, h, inc, sem in ((150, 430, -30, 1), (430, 360, 20, 2), (690, 400, -15, 3), (900, 460, 30, 4)):
        s.append(palmera(x, 860, h, inc, sem))
    if graffiti:
        s.append(graffiti)
    s.append(f'<path d="M 0 880 L 1024 880 L 1024 920 L 0 920 Z" fill="#c9c1b0" stroke="{TINTA}" stroke-width="4"/>')
    calle = "#55535e" if hora == "dia" else "#35333e"
    s.append(f'<path d="M -400 920 L 1424 920 L 1424 2400 L -400 2400 Z" fill="{calle}" stroke="{TINTA}" stroke-width="5"/>')
    for i, y in enumerate((960, 1030, 1130, 1270, 1450)):
        ancho = 30 + i * 22
        s.append(f'<path d="M {512-ancho/2} {y} L {512+ancho/2} {y} L {512+ancho/2+4} {y+12+i*6} '
                 f'L {512-ancho/2-4} {y+12+i*6} Z" fill="#e8c04a"/>')
    s.append(cartel(860, 560, "GROVE ST"))
    return "".join(s)


# ================================================================ planos

def S001():
    """El funeral: Carl y Big Smoke junto a la tumba de la madre, en una colina de Los Santos."""
    s = ["<defs>" + degradado("cieloFun", [(0, "#7fa8c8"), (1, "#e8dcc0")]) +
         degradado("cespedFun", [(0, "#6f9a52"), (1, "#4f7a3c")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloFun)"/>',
         resplandor(200, 260, 220, "#fff6c9", 0.6, "solFun"),
         skyline(720, 9, hmin=60, hmax=300, colores=("#7d8db0", "#6f7ea2", "#8a98b8"), luz=0.15),
         '<path d="M 0 720 Q 300 680 560 720 T 1024 700 L 1024 800 L 0 800 Z" fill="#5d7a4a"/>']
    for x, h, inc, sem in ((80, 520, 20, 11), (950, 480, -25, 12), (840, 330, 10, 13)):
        s.append(palmera(x, 820, h, inc, sem))
    s.append(f'<path d="M -10 790 Q 512 760 1034 790 L 1034 1546 L -10 1546 Z" fill="url(#cespedFun)" stroke="{TINTA}" stroke-width="5"/>')
    rnd = random.Random(4)
    for x in range(70, 1000, 110):
        y = 830 + rnd.randint(-6, 6)
        s.append(f'<rect x="{x-14}" y="{y-34}" width="28" height="36" rx="10" fill="#9aa2b4" stroke="{TINTA}" stroke-width="3"/>')
    # la tumba
    s.append(f'<path d="M 400 1090 L 400 960 A 112 112 0 0 1 624 960 L 624 1090 Z" fill="#a8b0c0" stroke="{TINTA}" stroke-width="6"/>')
    s.append(_texto(512, 975, "BEVERLY", 30, "#3f4659", "Georgia, serif"))
    s.append(_texto(512, 1012, "JOHNSON", 30, "#3f4659", "Georgia, serif"))
    s.append(_texto(512, 1052, "MAMÁ", 24, "#3f4659", "Georgia, serif"))
    s.append(f'<ellipse cx="512" cy="1095" rx="180" ry="30" fill="#5c3a22" stroke="{TINTA}" stroke-width="5"/>')
    for fx, col in ((450, "#e85a7a"), (500, "#f4f1e8"), (560, "#e8c04a")):
        s.append(f'<path d="M {fx} 1100 L {fx+4} 1070" stroke="#3f7340" stroke-width="4"/>'
                 f'<circle cx="{fx+4}" cy="1066" r="11" fill="{col}" stroke="{TINTA}" stroke-width="3"/>')
    s.append(carl(300, 1100, 0.36, "triste", mira=0.6))
    s.append(smoke(730, 1100, 0.36, "triste", mira=-0.6, llora=True))
    s.append(sweet(860, 1080, 0.3, "solemne", mira=-0.5))
    # la sombra que no cuadra: un circulo rojo sobre Big Smoke
    s.append(f'<circle cx="730" cy="950" r="125" fill="none" stroke="#d8323c" stroke-width="10" stroke-dasharray="26 14"/>')
    return documento("".join(s))


def S002():
    """Plano medio: Carl vuelve a Los Santos con la maleta, triste."""
    s = ["<defs>" + degradado("cieloVuelta", _CIELOS["dia"]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloVuelta)"/>',
         resplandor(800, 240, 240, "#fff6c9", 0.8, "solVuelta"),
         skyline(900, 33, hmin=120, hmax=480, colores=("#7d98b8", "#6f8aab", "#8aa4c2"), luz=0.2),
         palmera(130, 960, 640, 30, 21), palmera(930, 960, 560, -30, 22)]
    # el cartel de bienvenida
    s.append(f'<rect x="250" y="210" width="16" height="260" fill="#8a919f" stroke="{TINTA}" stroke-width="4"/>'
             f'<rect x="760" y="210" width="16" height="260" fill="#8a919f" stroke="{TINTA}" stroke-width="4"/>'
             f'<rect x="190" y="90" width="644" height="150" rx="14" fill="#2f7d3a" stroke="{TINTA}" stroke-width="7"/>'
             f'<rect x="202" y="102" width="620" height="126" rx="10" fill="none" stroke="#f4f1e8" stroke-width="4"/>'
             + _texto(512, 150, "BIENVENIDO A", 36, "#f4f1e8") + _texto(512, 210, "LOS SANTOS", 58, "#f4f1e8"))
    s.append('<rect x="0" y="940" width="1024" height="600" fill="#c9c1b0"/>')
    s.append(carl(500, 1700, 1.75, "triste", "bolsa", mira=0.3))
    s.append(maleta(500 + 120 * 1.75, 1700 - 216 * 1.75, 1.5))
    return documento("".join(s))


def S003():
    """Primer plano de Tenpenny, con las luces de la patrulla detras y Carl al fondo."""
    s = ["<defs>" + degradado("cieloPat", [(0, "#6fb6e0"), (1, "#e8dcc0")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloPat)"/>',
         skyline(760, 44, hmin=80, hmax=340, colores=("#93a8c4", "#8aa0bc", "#a0b2ca"), luz=0.1),
         palmera(880, 820, 520, -20, 31),
         '<rect x="0" y="760" width="1024" height="800" fill="#8a8890"/>']
    s.append(coche_patrulla(330, 900, 1.2))
    s.append(carl(150, 930, 0.42, "tenso", "cabeza", mira=1))
    s.append(tenpenny(600, 1950, 2.4, "enfadado", "abajo", mira=-1))
    return documento("".join(s))


def S004():
    """Picado en la comisaria: Tenpenny le pone delante el caso del policia muerto."""
    s = ['<rect width="1024" height="1536" fill="#5a6a7a"/>',
         '<rect x="0" y="0" width="1024" height="420" fill="#6b7d8e"/>',
         f'<path d="M 0 420 L 1024 420" stroke="{TINTA}" stroke-width="6"/>',
         f'<rect x="620" y="120" width="300" height="220" fill="#1b2a3a" stroke="{TINTA}" stroke-width="8"/>',
         '<path d="M 640 140 L 760 140 L 680 320 L 640 320 Z" fill="#ffffff" opacity="0.1"/>']
    # suelo de baldosas visto desde arriba
    s.append('<defs><clipPath id="sueloCom"><rect x="0" y="420" width="1024" height="1116"/></clipPath></defs>'
             '<rect x="0" y="420" width="1024" height="1116" fill="#b8b29c"/>')
    for x in range(-1200, 2300, 140):
        s.append(f'<path d="M 512 -300 L {x} 1536" stroke="#9a9480" stroke-width="4" clip-path="url(#sueloCom)"/>')
    for y in (470, 540, 630, 750, 900, 1090, 1320):
        s.append(f'<path d="M 0 {y} L 1024 {y}" stroke="#9a9480" stroke-width="4"/>')
    s.append(resplandor(470, 860, 520, "#fff3c4", 0.45, "flexo"))
    # Carl sentado detras de la mesa
    s.append(carl(420, 1120, 0.85, "tenso", "mesa", mira=0.6))
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             '<path d="M 140 960 L 760 960 L 820 1100 L 80 1100 Z" fill="#8a6a4a"/>'
             '<rect x="80" y="1100" width="740" height="36" fill="#6b4f36"/>'
             '<rect x="110" y="1136" width="26" height="200" fill="#6b4f36"/><rect x="764" y="1136" width="26" height="200" fill="#6b4f36"/></g>')
    # el expediente
    s.append(f'<g transform="rotate(-6 400 1030)" stroke="{TINTA}" stroke-width="4">'
             '<rect x="290" y="975" width="230" height="110" fill="#e0c38f"/>'
             '<rect x="304" y="988" width="62" height="74" fill="#c9ccd6"/>'
             '<circle cx="335" cy="1014" r="14" fill="#8a919f"/>'
             '<path d="M 318 1060 Q 335 1030 352 1060" fill="#1d2a4a"/></g>')
    s.append(_texto(450, 1022, "AGENTE", 20, "#0f0e26", extra='transform="rotate(-6 400 1030)"'))
    s.append(_texto(450, 1046, "MUERTO", 20, "#0f0e26", extra='transform="rotate(-6 400 1030)"'))
    s.append(f'<g transform="rotate(-14 225 1010)"><rect x="150" y="990" width="150" height="40" fill="none" '
             f'stroke="#c0282f" stroke-width="5"/>' + _texto(225, 1021, "CULPABLE", 26, "#c0282f") + "</g>")
    s.append(tenpenny(760, 1420, 0.95, "enfadado", "senalar", mira=1, voltear=True))
    return documento("".join(s))


def S005():
    """General de Grove Street: Carl reencuentra a Sweet; Smoke y Ryder se miran de reojo."""
    c = mundo_grove("dia")
    c += carl(300, 1130, 0.42, "feliz", "jarras", mira=0.8)
    c += sweet(450, 1130, 0.42, "confiado", "cruzados", mira=-0.6)
    c += smoke(640, 1120, 0.42, "confiado", mira=0.8)
    c += ryder(790, 1120, 0.4, "confiado", "cruzados", mira=-0.8)
    # el cruce de miradas
    c += (f'<path d="M 680 860 Q 715 820 750 860" fill="none" stroke="#d8323c" stroke-width="6" '
          f'stroke-dasharray="12 8"/>')
    return documento(c)


def S006():
    """Plano medio en el callejon: Smoke y Ryder cobran de un rival vestido de morado."""
    s = ["<defs>" + degradado("callejon", [(0, "#1a1535"), (1, "#3a2a55")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#callejon)"/>',
         ladrillos(0, 120, 1024, 1300, 61, tonos=("#5a3a4a", "#4a3040", "#6a4255")),
         '<rect x="0" y="120" width="1024" height="1180" fill="#1a1535" opacity="0.45"/>']
    # pintadas moradas sobre el muro
    s.append(f'<g fill="none" stroke="{MORADO}" stroke-width="22" stroke-linecap="round" opacity="0.9">'
             '<path d="M 160 340 Q 220 260 280 340 T 400 340"/><path d="M 600 300 L 660 420 L 720 300 L 780 420"/></g>')
    s.append(resplandor(512, 200, 420, "#d9b3ff", 0.35, "farola"))
    s.append(f'<path d="M 512 120 L 512 170" stroke="{TINTA}" stroke-width="6"/>'
             f'<path d="M 470 170 L 554 170 L 540 200 L 484 200 Z" fill="#3a3f4a" stroke="{TINTA}" stroke-width="5"/>')
    s.append('<rect x="0" y="1300" width="1024" height="236" fill="#2a2535"/>')
    s.append(ryder(520, 1380, 1.0, "confiado", "cruzados", mira=0.4))
    s.append(smoke(250, 1700, 1.45, "confiado", "entregar", mira=1))
    s.append(rival(790, 1700, 1.45, "confiado", "entregar", mira=1, voltear=True))
    s.append(fajo(512, 1700 - 330 * 1.45, 1.3))
    return documento("".join(s))


def S007():
    """Primer plano de Sweet entre rejas, con la cabeza vendada."""
    s = ['<rect width="1024" height="1536" fill="#7a8290"/>',
         '<rect x="0" y="0" width="1024" height="1536" fill="#5a6270" opacity="0.4"/>']
    for y in range(80, 1100, 90):
        s.append(f'<path d="M 0 {y} L 1024 {y}" stroke="#6a7280" stroke-width="4"/>')
    s.append(f'<rect x="680" y="140" width="200" height="140" fill="#1b2a3a" stroke="{TINTA}" stroke-width="8"/>')
    for x in (720, 760, 800, 840):
        s.append(f'<path d="M {x} 140 L {x} 280" stroke="{TINTA}" stroke-width="7"/>')
    s.append(resplandor(780, 210, 200, "#fff3c4", 0.4, "ventanuco"))
    s.append(sweet(512, 1960, 2.4, "dolor", mira=0.4, herido=True))
    # brazo en cabestrillo
    s.append(f'<path d="M 300 1250 Q 512 1400 724 1250 L 724 1320 Q 512 1470 300 1320 Z" fill="#f4f1e8" stroke="{TINTA}" stroke-width="7"/>')
    # rejas por delante, sin tapar la cara
    for x in (110, 230, 794, 914):
        s.append(f'<rect x="{x-14}" y="0" width="28" height="1536" fill="#3a3f4a" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<rect x="80" y="60" width="864" height="30" fill="#3a3f4a" stroke="{TINTA}" stroke-width="5"/>')
    return documento("".join(s))


def mundo_campo():
    s = ["<defs>" + degradado("cieloCampo", [(0, "#7cc0e8"), (1, "#f8e6b8")]) +
         degradado("trigo", [(0, "#d9b36a"), (1, "#b8894a")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloCampo)"/>',
         resplandor(200, 220, 240, "#fff6c9", 0.8, "solCampo"),
         '<circle cx="200" cy="220" r="60" fill="#fff3c4"/>',
         '<path d="M 0 760 Q 200 600 420 720 Q 620 590 820 700 Q 940 640 1024 680 L 1024 860 L 0 860 Z" fill="#7a9a6a"/>',
         '<path d="M 0 820 Q 300 740 600 810 T 1024 790 L 1024 900 L 0 900 Z" fill="#8aaa5a"/>']
    # granero
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             '<rect x="640" y="660" width="220" height="180" fill="#b3302a"/>'
             '<path d="M 620 670 L 750 560 L 880 670 Z" fill="#8a2420"/>'
             '<rect x="710" y="730" width="80" height="110" fill="#f4f1e8"/>'
             '<path d="M 710 730 L 790 840 M 790 730 L 710 840" stroke-width="5"/>'
             '<rect x="870" y="620" width="60" height="220" rx="26" fill="#c9ccd6"/></g>')
    s.append(f'<path d="M -10 880 Q 512 850 1034 880 L 1034 1546 L -10 1546 Z" fill="url(#trigo)" stroke="{TINTA}" stroke-width="5"/>')
    # camino de tierra hacia el horizonte
    s.append(f'<path d="M 470 870 L 540 870 L 760 1546 L 260 1546 Z" fill="#c9a272" stroke="{TINTA}" stroke-width="4"/>')
    # valla
    for x in range(0, 1024, 70):
        if 240 < x < 780:
            continue
        s.append(f'<rect x="{x}" y="930" width="14" height="100" fill="#8a5a34" stroke="{TINTA}" stroke-width="3"/>')
    s.append(f'<path d="M 0 960 L 250 960 M 0 1000 L 250 1000 M 780 960 L 1024 960 M 780 1000 L 1024 1000" '
             f'stroke="#8a5a34" stroke-width="10"/>')
    rnd = random.Random(8)
    for _ in range(50):
        x, y = rnd.randint(0, 1024), rnd.randint(1050, 1530)
        if 300 < x < 720:
            continue
        s.append(f'<path d="M {x} {y} l -6 -20 M {x} {y} l 0 -24 M {x} {y} l 7 -19" stroke="#8a6a2e" stroke-width="3"/>')
    return "".join(s)


def S008():
    """Cuerpo entero en el campo: Carl desterrado, la patrulla de Tenpenny se aleja."""
    c = mundo_campo()
    c += humo(470, 880, 0.35, 5, "#e8d8b0", 0.7)
    c += coche_patrulla(510, 885, 0.28, luces=False)
    c += carl(512, 1300, 0.95, "confiado", "jarras", mira=0.3)
    c += maleta(700, 1180, 0.9)
    return documento(c)


def S009():
    """Picado: Carl feliz entre San Fierro (niebla, puente rojo) y Las Venturas (neon)."""
    s = ["<defs>" + degradado("cieloSF", [(0, "#9fb8d0"), (1, "#e8eef4")]) +
         degradado("cieloLV", [(0, "#120a2a"), (1, "#4a1a5a")]) +
         '<clipPath id="mitadSF"><path d="M 0 0 L 640 0 L 384 1000 L 0 1000 Z"/></clipPath>'
         '<clipPath id="mitadLV"><path d="M 640 0 L 1024 0 L 1024 1000 L 384 1000 Z"/></clipPath></defs>']
    sf = ['<rect width="1024" height="1000" fill="url(#cieloSF)"/>',
          '<path d="M 0 520 Q 160 360 320 480 Q 460 380 640 500 L 640 1000 L 0 1000 Z" fill="#7a9a8a"/>',
          skyline(700, 51, x0=0, x1=600, hmin=100, hmax=330, colores=("#b0a8a0", "#a09890", "#c0b8ae"), luz=0.1),
          '<rect x="0" y="700" width="640" height="300" fill="#5a8ab0"/>',
          # puente rojo colgante
          f'<g stroke="{TINTA}" stroke-width="5">'
          '<rect x="140" y="420" width="30" height="380" fill="#c0402a"/><rect x="430" y="420" width="30" height="380" fill="#c0402a"/>'
          '<path d="M 0 700 Q 155 520 155 430 Q 300 640 445 430 Q 445 520 640 680" fill="none" stroke="#c0402a" stroke-width="10"/>'
          '<rect x="0" y="690" width="640" height="24" fill="#c0402a"/></g>',
          '<rect width="640" height="1000" fill="#ffffff" opacity="0.18"/>']
    lv = ['<rect x="0" width="1024" height="1000" fill="url(#cieloLV)"/>',
          skyline(760, 52, x0=380, x1=1024, hmin=200, hmax=560, colores=("#2a1a4a", "#3a1a5a", "#22163e"),
                  ventana="#ff7ad9", luz=0.45)]
    for x, y, col, t in ((780, 300, "#ff4fd8", "CASINO"), (860, 470, "#4ff0ff", "777"), (700, 560, "#ffe14f", "BAR")):
        lv.append(resplandor(x, y, 150, col, 0.55, f"neon{x}"))
        lv.append(f'<rect x="{x-90}" y="{y-40}" width="180" height="64" rx="12" fill="#1a0e2e" stroke="{col}" stroke-width="6"/>')
        lv.append(_texto(x, y + 6, t, 34, col))
    s.append('<g clip-path="url(#mitadSF)">' + "".join(sf) + "</g>")
    s.append('<g clip-path="url(#mitadLV)">' + "".join(lv) + "</g>")
    s.append(f'<path d="M 640 0 L 384 1000" stroke="{TINTA}" stroke-width="8"/>')
    # azotea vista desde arriba, con el dinero por el suelo
    s.append(f'<path d="M -10 1000 L 1034 1000 L 1034 1546 L -10 1546 Z" fill="#a89a88" stroke="{TINTA}" stroke-width="6"/>')
    for y in (1060, 1150, 1270, 1430):
        s.append(f'<path d="M 0 {y} L 1024 {y}" stroke="#8a7e6e" stroke-width="4"/>')
    for x, y, sc in ((250, 1380, 1.2), (330, 1430, 1.1), (760, 1400, 1.2), (690, 1460, 1.0), (820, 1470, 1.1)):
        s.append(fajo(x, y, sc))
    s.append(carl(512, 1340, 0.95, "feliz", "brindar", mira=0.4, objeto="bolsa"))
    return documento("".join(s))


def S010():
    """General de noche: Carl vuelve a Grove Street al frente de los suyos."""
    graf = (f'<g fill="none" stroke-linecap="round" stroke-width="16">'
            f'<path d="M 230 780 Q 270 730 310 780 T 390 780" stroke="{MORADO}" opacity="0.8"/>'
            f'<path d="M 220 800 L 400 740" stroke="{VERDE_GROVE}" stroke-width="22"/></g>')
    c = mundo_grove("noche", graffiti=graf)
    c += f'<rect x="120" y="1000" width="70" height="90" fill="#5a5a62" stroke="{TINTA}" stroke-width="5"/>'
    c += llamas(155, 1000, 0.55)
    c += f'<rect x="840" y="1000" width="70" height="90" fill="#5a5a62" stroke="{TINTA}" stroke-width="5"/>'
    c += llamas(875, 1000, 0.55)
    c += resplandor(512, 1200, 520, "#ffb347", 0.25, "suelofuego")
    for x, m in ((300, 0.3), (400, 0.2), (624, -0.2), (724, -0.3)):
        c += personaje("pandillero", x, 1080, 0.36, "tenso", "cruzados", mira=m)
    c += sweet(220, 1110, 0.4, "tenso", "jarras", mira=0.5)
    c += carl(512, 1200, 0.5, "enfadado", "abajo", mira=0, piernas="andar")
    return documento(c)


def mundo_fortaleza():
    s = ['<rect width="1024" height="1536" fill="#24242c"/>',
         '<rect x="0" y="0" width="1024" height="1150" fill="#3a3a44"/>']
    for x in (90, 934):
        s.append(f'<rect x="{x-40}" y="0" width="80" height="1150" fill="#5a5a64" stroke="{TINTA}" stroke-width="6"/>')
        s.append(f'<path d="M {x-40} 40 L {x+40} 40 M {x-40} 1100 L {x+40} 1100" stroke="{TINTA}" stroke-width="5"/>')
    for y in (200, 440, 680, 920):
        s.append(f'<path d="M 130 {y} L 894 {y}" stroke="#2e2e36" stroke-width="4"/>')
    # cajas de dinero y mesa de laboratorio al fondo
    s.append(f'<g stroke="{TINTA}" stroke-width="5">'
             '<rect x="160" y="900" width="200" height="120" fill="#6b5a3a"/>'
             '<rect x="660" y="880" width="220" height="140" fill="#5a4a2e"/>'
             '<path d="M 660 950 L 880 950" fill="none"/></g>')
    for x, y in ((210, 885), (290, 885), (720, 865), (810, 865)):
        s.append(fajo(x, y, 0.8))
    s.append(f'<path d="M -10 1150 L 1034 1150 L 1034 1546 L -10 1546 Z" fill="#4a4a52" stroke="{TINTA}" stroke-width="5"/>')
    # focos colgando: conos duros de luz
    for lx in (330, 700):
        s.append(f'<path d="M {lx} 0 L {lx} 120" stroke="{TINTA}" stroke-width="5"/>'
                 f'<path d="M {lx-40} 160 L {lx-20} 120 L {lx+20} 120 L {lx+40} 160 Z" fill="#8a8a94" stroke="{TINTA}" stroke-width="5"/>'
                 f'<path d="M {lx-40} 160 L {lx+40} 160 L {lx+260} 1546 L {lx-260} 1546 Z" fill="#fff3c4" opacity="0.16"/>')
    return "".join(s)


def S011():
    """Plano medio en la fortaleza: Carl planta cara a Big Smoke."""
    c = mundo_fortaleza()
    c += carl(270, 1600, 1.45, "enfadado", "senalar", mira=1)
    c += smoke(780, 1620, 1.5, "confiado", "jarras", mira=1, voltear=True)
    return documento(c)


def camion_bomberos(x, y, s=1.0, angulo=0):
    return (f'<g transform="translate({x} {y}) rotate({angulo}) scale({s})" stroke="{TINTA}" stroke-width="7" stroke-linejoin="round">'
            '<rect x="-320" y="-200" width="440" height="160" fill="#c8242c"/>'
            '<path d="M 120 -200 L 230 -200 L 290 -120 L 300 -40 L 120 -40 Z" fill="#c8242c"/>'
            '<path d="M 140 -186 L 222 -186 L 268 -124 L 140 -124 Z" fill="#9fc2dc"/>'
            '<path d="M 268 -124 L 200 -186 M 240 -160 L 210 -130" stroke-width="4" fill="none"/>'
            '<rect x="-320" y="-80" width="620" height="28" fill="#e8e0d0"/>'
            '<path d="M -300 -230 L 100 -230 M -300 -230 L -300 -200 M 100 -230 L 100 -200 '
            'M -260 -230 L -260 -200 M -200 -230 L -200 -200 M -140 -230 L -140 -200 M -80 -230 L -80 -200 '
            'M -20 -230 L -20 -200 M 40 -230 L 40 -200" fill="none" stroke="#c9ccd6" stroke-width="8"/>'
            '<rect x="150" y="-224" width="70" height="24" rx="6" fill="#d8323c"/>'
            '<circle cx="-200" cy="-40" r="48" fill="#1b1a22"/><circle cx="-200" cy="-40" r="18" fill="#8a919f"/>'
            '<circle cx="190" cy="-40" r="48" fill="#1b1a22"/><circle cx="190" cy="-40" r="18" fill="#8a919f"/></g>')


def S012():
    """Cuerpo entero: el camion de bomberos estrellado y Tenpenny saliendo a rastras, herido."""
    s = ["<defs>" + degradado("cieloCrash", [(0, "#2a1a3a"), (0.5, "#8a3a4a"), (1, "#f2a65a")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloCrash)"/>',
         skyline(760, 71, hmin=80, hmax=300, colores=("#3a2540", "#4a2a4a", "#32203a"), ventana="#ffb347", luz=0.3)]
    # el puente de hormigon por el que cayo
    s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="0" y="380" width="1024" height="80" fill="#8a8690"/>'
             '<rect x="0" y="460" width="1024" height="30" fill="#6a6670"/>'
             '<rect x="80" y="490" width="70" height="400" fill="#7a7680"/><rect x="874" y="490" width="70" height="400" fill="#7a7680"/></g>')
    s.append('<path d="M 560 460 L 600 520 L 640 470 L 690 530" fill="none" stroke="#2a2030" stroke-width="6"/>')
    s.append(f'<path d="M -10 880 L 1034 880 L 1034 1546 L -10 1546 Z" fill="#4a4652" stroke="{TINTA}" stroke-width="5"/>')
    s.append(humo(560, 760, 1.0, 9, "#2a2530", 0.85))
    s.append(resplandor(600, 900, 460, "#ffb347", 0.45, "brilloCrash"))
    s.append(camion_bomberos(610, 1080, 1.1, 10))
    s.append(llamas(520, 900, 0.8, brillo=False))
    s.append(llamas(800, 930, 0.6, brillo=False))
    # cristales y piezas por el suelo
    rnd = random.Random(2)
    for _ in range(26):
        x, y = rnd.randint(200, 900), rnd.randint(1000, 1450)
        s.append(f'<path d="M {x} {y} l 14 -6 l -4 14 Z" fill="#c8e0f0" stroke="{TINTA}" stroke-width="2"/>')
    s.append(tenpenny(300, 1340, 0.78, "dolor", "cabeza", mira=0.5, piernas="andar"))
    return documento("".join(s))


def S013():
    """Primer plano de Carl al atardecer en su calle, con el humo del accidente al fondo."""
    c = mundo_grove("ocaso")
    c += humo(760, 700, 0.9, 13, "#3a3045", 0.75)
    c += '<rect width="1024" height="1536" fill="#3b2c63" opacity="0.15"/>'
    c += carl(512, 1960, 2.4, "solemne", mira=-0.3)
    return documento(c)


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 14)}


def main(pedidos):
    os.makedirs(SALIDA, exist_ok=True)
    for sid in pedidos or sorted(PLANOS):
        svg = os.path.join(SALIDA, f"{sid}.svg")
        with open(svg, "w", encoding="utf-8") as fh:
            fh.write(PLANOS[sid]())
        rasterizar(svg, os.path.join(SALIDA, f"{sid}.png"))
        print(sid, "ok")
    pngs = [os.path.join(SALIDA, f"{k}.png") for k in sorted(PLANOS)
            if os.path.exists(os.path.join(SALIDA, f"{k}.png"))]
    hoja_de_contacto(pngs, os.path.join(SALIDA, "hoja.png"), columnas=5, ancho=260)


if __name__ == "__main__":
    main(sys.argv[1:])
