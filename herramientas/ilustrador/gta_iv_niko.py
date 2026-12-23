"""
Los 9 planos de «GTA IV: la historia de Niko Bellic», dibujados en SVG.

    python herramientas/ilustrador/gta_iv_niko.py            # todo
    python herramientas/ilustrador/gta_iv_niko.py S003 S007  # algunos planos
    python herramientas/ilustrador/gta_iv_niko.py reparto    # solo el reparto

Salida: data/ilustraciones/gta_iv_la_historia_de_niko_bellic/S0xx.svg y .png,
un PNG por personaje del reparto y hoja.png con todos los planos.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estilo  # noqa: E402
from estilo import (TINTA, personaje, degradado, resplandor,  # noqa: E402
                    arbol_seco, skyline, ladrillos, encuadre, documento,
                    rasterizar, hoja_de_contacto)

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(RAIZ, "data", "ilustraciones", "gta_iv_la_historia_de_niko_bellic")

# ================================================================ reparto

estilo.REPARTO.update({
    # chandal gris con franjas: la franja va en el degradado «chandal»
    "niko": dict(piel="#efc7ab", pelo=("rapado", "#3a2a20"), ropa=("chaqueta", "url(#chandal)"),
                 pantalon="#2a2c34", zapatos="#1b1a22", extras=("barba_corta",)),
    "niko_soldado": dict(piel="#e6c49a", pelo=("rapado", "#3a2a20"), ropa=("chaqueta", "#6b6a45"),
                         pantalon="#55543a", zapatos="#2b2418", extras=("barba_corta",)),
    "soldado": dict(piel="#e6c49a", pelo=("rapado", "#4a3a2a"), ropa=("chaqueta", "#6b6a45"),
                    pantalon="#55543a", zapatos="#2b2418", extras=()),
    # camisa hawaiana: la tela es el patron «hawai»
    "roman": dict(piel="#f2cdb3", pelo=("rapado", "#17110f"), ropa=("camiseta", "url(#hawai)"),
                  pantalon="#d9cba6", zapatos="#5c341e", extras=()),
    "roman_boda": dict(piel="#f2cdb3", pelo=("rapado", "#17110f"), ropa=("traje", "#2b2d36"),
                       corbata="#e8e4da", pantalon="#23252e", zapatos="#111111", extras=()),
    "darko": dict(piel="#d9c2a8", pelo=("raya", "#9a9a96"), ropa=("chaqueta", "#5b6b3e"),
                  pantalon="#3a3a34", zapatos="#2b2418", extras=("barba_corta",)),
    "kate": dict(piel="#f4d2bd", pelo=("raya", "#6b4126"), ropa=("chaqueta", "#e9dfca"),
                 pantalon="#4a5470", zapatos="#3a2418", extras=()),
    "ruso": dict(piel="#efcfb8", pelo=("rapado", "#c9b48a"), ropa=("traje", "#1f2128"),
                 corbata="#7a1f1f", pantalon="#1a1b20", zapatos="#111111", extras=()),
    "irlandes": dict(piel="#f4cfb4", pelo=("raya", "#b5562a"), ropa=("chaqueta", "#2f5a3a"),
                     pantalon="#2a2c34", zapatos="#1b1a22", extras=("barba",)),
    "italiano": dict(piel="#e3b48f", pelo=("engominado", "#1a1412"), ropa=("traje", "#3d3f4a"),
                     corbata="#b38a2e", pantalon="#2a2b33", zapatos="#111111", extras=("gafas",)),
    "maton": dict(piel="#e8c0a0", pelo=("rapado", "#1a1412"), ropa=("chaqueta", "#24262e"),
                  pantalon="#1c1d24", zapatos="#111111", extras=("gafas",)),
})

DEFS_PROPIOS = """<defs>
<linearGradient id="chandal" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#6c7079"/><stop offset="0.1" stop-color="#6c7079"/>
  <stop offset="0.1" stop-color="#f4f4f0"/><stop offset="0.155" stop-color="#f4f4f0"/>
  <stop offset="0.155" stop-color="#868a93"/><stop offset="0.845" stop-color="#868a93"/>
  <stop offset="0.845" stop-color="#f4f4f0"/><stop offset="0.9" stop-color="#f4f4f0"/>
  <stop offset="0.9" stop-color="#6c7079"/><stop offset="1" stop-color="#6c7079"/></linearGradient>
<pattern id="hawai" patternUnits="userSpaceOnUse" width="74" height="74">
  <rect width="74" height="74" fill="#1f8fff" stroke="none"/>
  <path d="M 40 30 Q 60 20 70 34 Q 56 40 40 30 Z M 6 60 Q 14 44 30 48 Q 22 62 6 60 Z" fill="#2fbf6a" stroke="none"/>
  <g fill="#ffd23f" stroke="none"><circle cx="16" cy="12" r="7"/><circle cx="26" cy="16" r="7"/>
  <circle cx="22" cy="26" r="7"/><circle cx="10" cy="24" r="7"/></g>
  <circle cx="18" cy="19" r="4" fill="#ff6a3d" stroke="none"/>
  <g fill="#ff5d8f" stroke="none"><circle cx="54" cy="56" r="6"/><circle cx="62" cy="62" r="6"/>
  <circle cx="54" cy="66" r="6"/><circle cx="47" cy="61" r="6"/></g>
  <circle cx="54" cy="61" r="3" fill="#fff3c4" stroke="none"/></pattern>
<radialGradient id="vineta" cx="0.5" cy="0.45" r="0.75">
  <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
  <stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>
<radialGradient id="vinetaSepia" cx="0.5" cy="0.45" r="0.72">
  <stop offset="0.5" stop-color="#3a2410" stop-opacity="0"/>
  <stop offset="1" stop-color="#3a2410" stop-opacity="0.7"/></radialGradient>
</defs>"""


def capa(x, y, s, contenido, voltear=False):
    """Un grupo con el mismo sistema local que personaje(): pies en (0, 0)."""
    sw = 7.0 / (s ** 0.55)
    sx = -s if voltear else s
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sx:.3f} {s:.3f})" stroke="{TINTA}" '
            f'stroke-width="{sw:.1f}" stroke-linejoin="round" stroke-linecap="round">{contenido}</g>')


def _rizos():
    s = []
    for i in range(11):
        a = math.radians(192 + i * 15.6)
        s.append(f'<circle cx="{108*math.cos(a):.0f}" cy="{-548+104*math.sin(a):.0f}" r="25" fill="#17110f"/>')
    for x in (-50, -10, 30, 66):
        s.append(f'<circle cx="{x}" cy="-636" r="22" fill="#17110f"/>')
    return "".join(s)


def _pelo_gris():
    return ('<path d="M -116 -546 L -132 -600 L -100 -592 L -104 -650 L -66 -622 L -50 -680 L -18 -640 '
            'L 10 -690 L 34 -642 L 70 -676 L 76 -624 L 118 -640 L 104 -588 L 132 -584 L 114 -540 '
            'Q 100 -600 20 -612 L 10 -598 Q -70 -604 -116 -546 Z" fill="#a8a8a2"/>')


def _ojeras():
    return ('<g stroke="none" fill="#7d5a78" opacity="0.45"><ellipse cx="-40" cy="-500" rx="24" ry="9"/>'
            '<ellipse cx="40" cy="-500" rx="24" ry="9"/></g>'
            '<path d="M -62 -504 Q -40 -490 -18 -504 M 18 -504 Q 40 -490 62 -504 M -82 -480 Q -76 -450 -66 -440 '
            'M 82 -480 Q 76 -450 66 -440" fill="none" stroke="#6b4a5a" stroke-width="4"/>')


def _kate_detras():
    return ('<path d="M -118 -560 Q -152 -470 -138 -360 Q -110 -330 -80 -360 L 80 -360 Q 110 -330 138 -360 '
            'Q 152 -470 118 -560 Z" fill="#6b4126"/>'
            '<circle cx="0" cy="-662" r="44" fill="#6b4126"/>')


def _kate_encima(expr):
    s = ('<g stroke="none" fill="#ff7f9a" opacity="0.5"><circle cx="-72" cy="-484" r="17"/>'
         '<circle cx="72" cy="-484" r="17"/></g>'
         '<path d="M -54 -536 L -66 -546 M 54 -536 L 66 -546" fill="none" stroke-width="4"/>'
         '<circle cx="-112" cy="-494" r="8" fill="#e8c35a" stroke-width="3"/>'
         '<circle cx="112" cy="-494" r="8" fill="#e8c35a" stroke-width="3"/>'
         '<path d="M -108 -560 Q -70 -640 10 -626 Q -60 -600 -96 -520 Z" fill="#7d4c2c" stroke-width="4"/>')
    if expr in ("neutral", "solemne", "tenso", "triste", "confiado"):
        boca = {"triste": "M -22 -460 Q 0 -476 22 -460", "confiado": "M -22 -470 Q 6 -462 28 -476"}.get(
            expr, "M -22 -468 Q 0 -460 22 -468")
        s += f'<path d="{boca}" fill="none" stroke="#c42a4a" stroke-width="9"/>'
    return s


def _casco(color="#4f5a36"):
    return (f'<path d="M -130 -556 Q -132 -700 0 -704 Q 132 -700 130 -556 Q 0 -590 -130 -556 Z" fill="{color}"/>'
            '<path d="M -100 -620 Q 0 -640 100 -620" fill="none" stroke-width="4" opacity="0.5"/>')


def _gorro_piel():
    return ('<rect x="-118" y="-704" width="236" height="96" rx="34" fill="#5a4030"/>'
            '<path d="M -100 -690 L -90 -630 M -50 -700 L -46 -620 M 0 -702 L 0 -618 M 50 -700 L 46 -620 '
            'M 100 -690 L 90 -630" fill="none" stroke="#3a281c" stroke-width="5"/>')


def figura(nombre, x, y, s=1.0, expr="neutral", pose="abajo", mira=0.0, voltear=False,
           objeto=None, piernas="quieto"):
    """personaje() con las capas que el estilo de la casa no tiene."""
    detras, encima = "", ""
    if nombre == "kate":
        detras = _kate_detras()
        encima = _kate_encima(expr)
    elif nombre in ("roman", "roman_boda"):
        encima = _rizos()
        if nombre == "roman_boda":
            encima += ('<circle cx="-46" cy="-400" r="12" fill="#faf7eb" stroke-width="3"/>'
                       '<circle cx="-46" cy="-400" r="5" fill="#f2c94c" stroke="none"/>')
    elif nombre == "darko":
        encima = _pelo_gris() + _ojeras()
    elif nombre in ("niko_soldado", "soldado"):
        encima = _casco()
    elif nombre == "ruso":
        encima = _gorro_piel()
    out = ""
    if detras:
        out += capa(x, y, s, detras, voltear)
    out += personaje(nombre, x, y, s, expr, pose, mira, voltear, objeto, piernas)
    if encima:
        out += capa(x, y, s, encima, voltear)
    return out


def maleta(x, y, s=1.0, color="#3a2a22"):
    """Maletin con el asa en (x, y)."""
    return capa(x, y, s, '<path d="M -20 0 Q -20 -22 0 -22 Q 20 -22 20 0" fill="none"/>'
                f'<rect x="-62" y="0" width="124" height="86" rx="10" fill="{color}"/>'
                '<path d="M -62 30 L 62 30" fill="none" stroke-width="4"/>'
                '<rect x="-10" y="22" width="20" height="16" fill="#c9a24a" stroke-width="3"/>')


def _texto(x, y, t, tam, color, fuente="Arial Black, Arial", ancla="middle", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fuente}" font-size="{tam}" '
            f'font-weight="900" fill="{color}" text-anchor="{ancla}" {extra}>{t}</text>')


def papel(x, y, ang, t, color="#c0282f"):
    return (f'<g transform="rotate({ang} {x} {y})"><rect x="{x-50}" y="{y-32}" width="100" height="64" '
            f'fill="#faf7eb" stroke="{TINTA}" stroke-width="4"/>'
            f'<path d="M {x-36} {y+12} L {x+36} {y+12} M {x-36} {y+22} L {x+20} {y+22}" stroke="#9aa0ad" stroke-width="3"/>'
            + _texto(x, y - 2, t, 18, color) + "</g>")


def billetes(x, y, n=3):
    s = []
    for i in range(n):
        s.append(f'<rect x="{x-50}" y="{y-14-i*12}" width="100" height="24" rx="3" fill="#7fae6a" '
                 f'stroke="{TINTA}" stroke-width="4"/><rect x="{x-14}" y="{y-12-i*12}" width="28" height="20" '
                 f'fill="#e8dcc0" stroke="none" opacity="0.8"/>')
    return "".join(s)


def lluvia(semilla, n=160, color="#c9d6ea", op=0.45):
    rnd = random.Random(semilla)
    t = "".join(f'<path d="M {rnd.randint(-100, 1124)} {rnd.randint(-50, 1550)} l -10 34"/>' for _ in range(n))
    return f'<g stroke="{color}" stroke-width="3" opacity="{op}" stroke-linecap="round">{t}</g>'


VINETA = '<rect width="1024" height="1536" fill="url(#vineta)"/>'

# ================================================================ puerto de Liberty City


def _puente(x0, x1, y, color="#8a96b0"):
    a, b = x0 + (x1 - x0) * 0.22, x0 + (x1 - x0) * 0.78
    s = [f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="16" fill="{color}" stroke="{TINTA}" stroke-width="3"/>']
    for i in range(1, 24):
        xx = a + (b - a) * i / 24
        t = (xx - a) / (b - a)
        yy = y - 205 + 4 * 205 * t * (1 - t)
        s.append(f'<path d="M {xx:.0f} {yy:.0f} L {xx:.0f} {y}" stroke="{color}" stroke-width="2"/>')
    s.append(f'<path d="M {x0} {y-40} Q {(x0+a)/2:.0f} {y-20} {a:.0f} {y-205} Q {(a+b)/2:.0f} {y+205} {b:.0f} {y-205} '
             f'Q {(b+x1)/2:.0f} {y-20} {x1} {y-40}" fill="none" stroke="{color}" stroke-width="6"/>')
    for tx in (a, b):
        s.append(f'<rect x="{tx-12:.0f}" y="{y-215}" width="24" height="235" fill="{color}" stroke="{TINTA}" stroke-width="3"/>'
                 f'<path d="M {tx-12:.0f} {y-150} L {tx+12:.0f} {y-150}" stroke="{TINTA}" stroke-width="3"/>')
    return "".join(s)


def _farola(x, y, h=420):
    return (f'<path d="M {x} {y} L {x} {y-h} Q {x} {y-h-30} {x-40} {y-h-30}" fill="none" stroke="{TINTA}" stroke-width="10"/>'
            f'<path d="M {x-20} {y-h-36} L {x-70} {y-h-36} L {x-60} {y-h-18} L {x-30} {y-h-18} Z" fill="#3a3f4a" stroke="{TINTA}" stroke-width="4"/>'
            + resplandor(x - 45, y - h - 10, 160, "#ffd98a", 0.55, f"farola{x}"))


def mundo_puerto():
    s = ["<defs>" + degradado("cieloLC", [(0, "#1c2233"), (0.6, "#3c4660"), (1, "#6a6f80")]) +
         degradado("asfalto", [(0, "#3a3e48"), (1, "#22252c")]) + "</defs>",
         '<rect x="-400" y="-200" width="1824" height="1300" fill="url(#cieloLC)"/>']
    rnd = random.Random(3)
    for _ in range(9):
        x, y = rnd.randint(-100, 1000), rnd.randint(40, 420)
        s.append(f'<ellipse cx="{x}" cy="{y}" rx="{rnd.randint(160, 280)}" ry="{rnd.randint(36, 60)}" '
                 f'fill="#5a6175" opacity="0.45"/>')
    s.append(skyline(900, 21, x0=-60, x1=1100, hmin=160, hmax=520,
                     colores=("#4a5163", "#555c6e", "#3f4657"), ventana="#ffd98a", luz=0.3))
    s.append(f'<path d="M 660 900 L 660 300 L 700 250 L 740 300 L 740 900 Z" fill="#5d6477" stroke="{TINTA}" stroke-width="4"/>')
    s.append(_puente(-40, 1100, 860))
    s.append('<rect x="-400" y="876" width="1824" height="94" fill="#26324a"/>')
    s.append('<g stroke="#8fa3c4" stroke-width="3" opacity="0.4"><path d="M 60 910 L 160 910 M 420 930 L 560 930 M 760 905 L 900 905"/></g>')
    # barco de carga atracado
    s.append(f'<g stroke="{TINTA}" stroke-width="5" stroke-linejoin="round">'
             '<path d="M -60 760 L 470 760 L 430 960 L -60 960 Z" fill="#7a2a2a"/>'
             '<rect x="-60" y="760" width="530" height="26" fill="#3a3f4a"/>')
    cols = ["#c9772f", "#2f6e9c", "#4f8a4b", "#a33a3a", "#c9a24a"]
    for i in range(5):
        for j in range(2):
            s.append(f'<rect x="{-50+i*76}" y="{698-j*62}" width="76" height="62" fill="{cols[(i+j*2)%5]}"/>')
    s.append('<rect x="340" y="580" width="90" height="180" fill="#d8d4c8"/><rect x="360" y="530" width="24" height="50" fill="#3a3f4a"/></g>')
    s.append('<rect x="350" y="600" width="70" height="18" fill="#ffd98a"/>')
    # muelle
    s.append(f'<path d="M -400 960 L 1424 960 L 1424 2400 L -400 2400 Z" fill="url(#asfalto)" stroke="{TINTA}" stroke-width="5"/>')
    s.append('<g fill="#ffd98a" opacity="0.16"><ellipse cx="240" cy="1180" rx="220" ry="30"/>'
             '<ellipse cx="800" cy="1260" rx="200" ry="26"/></g>')
    for x in (120, 360):
        s.append(f'<rect x="{x}" y="955" width="40" height="30" rx="8" fill="#2b2d36" stroke="{TINTA}" stroke-width="4"/>')
    return "".join(s)


def S001():
    c = DEFS_PROPIOS + mundo_puerto()
    # el coche de los prestamistas, esperando al fondo
    c += (f'<g stroke="{TINTA}" stroke-width="5" stroke-linejoin="round">'
          '<path d="M 620 1050 L 630 1000 L 680 970 L 800 970 L 840 1000 L 880 1004 L 884 1050 Z" fill="#1c1d24"/>'
          '<path d="M 688 980 L 740 980 L 740 1000 L 670 1000 Z" fill="#6a7896"/>'
          '<circle cx="670" cy="1052" r="18" fill="#111"/><circle cx="840" cy="1052" r="18" fill="#111"/></g>')
    c += figura("maton", 590, 1080, 0.3, "enfadado", "cruzados")
    c += figura("maton", 900, 1090, 0.3, "enfadado", "jarras")
    c += figura("niko", 290, 1300, 0.9, "tenso", "bolsa", mira=1)
    c += maleta(290 + 120 * 0.9, 1300 - 216 * 0.9, 0.9)
    c += figura("roman", 690, 1310, 0.9, "feliz", "cabeza", mira=-1)
    for x, y, a, t in ((560, 300, -14, "DEUDA"), (820, 240, 12, "PAGAR YA"), (700, 420, 6, "DEBES"),
                       (880, 400, -8, "DEUDA"), (450, 440, 18, "AVISO")):
        c += papel(x, y, a, t)
    c += VINETA
    return documento(c)


# ================================================================ almacen mafioso

def mundo_almacen():
    s = ['<rect x="-400" y="-200" width="1824" height="1300" fill="#2a2a30"/>',
         ladrillos(0, 0, 1024, 1060, 31, tonos=("#4a3a34", "#3f312c", "#55433b")),
         '<rect x="0" y="0" width="1024" height="1060" fill="#10121a" opacity="0.45"/>']
    for x in (0, 300, 600, 900):
        s.append(f'<rect x="{x}" y="0" width="34" height="1060" fill="#2b2e36" stroke="{TINTA}" stroke-width="4"/>')
    s.append(f'<rect x="0" y="110" width="1024" height="30" fill="#2b2e36" stroke="{TINTA}" stroke-width="4"/>')
    s.append(f'<g stroke="{TINTA}" stroke-width="5">'
             '<rect x="40" y="740" width="200" height="180" fill="#7a5a3a"/><rect x="70" y="580" width="160" height="160" fill="#86643f"/>'
             '<path d="M 40 740 L 240 920 M 240 740 L 40 920 M 70 580 L 230 740 M 230 580 L 70 740" stroke-width="3"/>'
             '<rect x="800" y="760" width="200" height="160" fill="#6e5236"/>'
             '<path d="M 800 760 L 1000 920 M 1000 760 L 800 920" stroke-width="3"/></g>')
    s.append(f'<path d="M 512 140 L 512 300" stroke="{TINTA}" stroke-width="4"/>'
             f'<path d="M 440 360 L 486 300 L 538 300 L 584 360 Z" fill="#3a3f4a" stroke="{TINTA}" stroke-width="5"/>'
             '<path d="M 440 360 L 584 360 L 860 1200 L 164 1200 Z" fill="#ffe7a3" opacity="0.16"/>'
             + resplandor(512, 380, 200, "#ffe7a3", 0.6, "lampAlm"))
    s.append(f'<path d="M -400 1060 L 1424 1060 L 1424 2400 L -400 2400 Z" fill="#3c3f46" stroke="{TINTA}" stroke-width="5"/>'
             '<ellipse cx="512" cy="1300" rx="380" ry="60" fill="#ffe7a3" opacity="0.12"/>')
    return "".join(s)


def _rotulo(x, y, t, color, tam=24):
    w = len(t) * tam * 0.8 + 30
    return (f'<rect x="{x-w/2:.0f}" y="{y-tam-10}" width="{w:.0f}" height="{tam+22}" rx="8" fill="#0f0e26" opacity="0.85"/>'
            + _texto(x, y, t, tam, color))


def S003():
    c = DEFS_PROPIOS + mundo_almacen()
    c += figura("ruso", 560, 1230, 0.74, "enfadado", "cruzados", mira=-1)
    c += figura("irlandes", 840, 1230, 0.74, "tenso", "jarras", mira=-1)
    c += figura("italiano", 700, 1310, 0.8, "confiado", "costado", mira=-1)
    c += figura("niko", 250, 1320, 0.9, "tenso", "entregar", mira=1)
    c += maleta(250 + 206 * 0.9, 1320 - 328 * 0.9, 0.9)
    c += _rotulo(560, 640, "RUSOS", "#ff6a6a") + _rotulo(840, 640, "IRLANDESES", "#6ad08a", 22)
    c += _rotulo(700, 1390, "ITALIANOS", "#e0b84a")
    c += VINETA
    return documento(c)


# ================================================================ piso con cucarachas

def _cucaracha(x, y, ang, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({s})" stroke="{TINTA}" stroke-width="2.5">'
            '<path d="M -10 -6 L -20 -14 M -10 6 L -20 14 M 0 -8 L 0 -18 M 0 8 L 0 18 M 10 -6 L 20 -12 M 10 6 L 20 12 '
            'M 18 -3 L 34 -12 M 18 3 L 34 12" fill="none"/>'
            '<ellipse cx="0" cy="0" rx="18" ry="9" fill="#5a2e16"/></g>')


def mundo_piso():
    s = ['<rect x="-400" y="-200" width="1824" height="1300" fill="#8a8a5a"/>']
    for x in range(-400, 1424, 64):
        s.append(f'<rect x="{x}" y="-200" width="22" height="1300" fill="#7a7a4c"/>')
    s.append('<ellipse cx="200" cy="300" rx="90" ry="60" fill="#6b6a3e" opacity="0.6"/>'
             '<ellipse cx="860" cy="640" rx="70" ry="110" fill="#6b6a3e" opacity="0.5"/>')
    # ventana con letrero de neon
    s.append(f'<rect x="560" y="200" width="320" height="330" fill="#1a1d2e" stroke="{TINTA}" stroke-width="10"/>'
             + skyline(530, 77, x0=565, x1=875, hmin=60, hmax=260, colores=("#2a2f44", "#323852"), luz=0.3) +
             f'<path d="M 720 200 L 720 530 M 560 365 L 880 365" stroke="{TINTA}" stroke-width="8"/>'
             + resplandor(720, 365, 300, "#ff3a4a", 0.35, "neonPiso") +
             '<rect x="600" y="230" width="100" height="40" rx="6" fill="none" stroke="#ff5a6a" stroke-width="5"/>'
             + _texto(650, 260, "HOTEL", 22, "#ff8a94"))
    s.append(f'<path d="M 300 -200 L 300 160" stroke="{TINTA}" stroke-width="4"/>'
             + resplandor(300, 180, 220, "#ffe7a3", 0.5, "bombPiso") +
             f'<circle cx="300" cy="180" r="20" fill="#fff3c4" stroke="{TINTA}" stroke-width="4"/>')
    s.append(f'<path d="M -400 1000 L 1424 1000 L 1424 2400 L -400 2400 Z" fill="#6b4e34" stroke="{TINTA}" stroke-width="5"/>')
    for y in (1060, 1140, 1240, 1360, 1500):
        s.append(f'<path d="M -400 {y} L 1424 {y}" stroke="#563c26" stroke-width="4"/>')
    for x, y, a, k in ((150, 500, 30, 1.3), (440, 640, -50, 1.1), (880, 840, 100, 1.2), (900, 1240, 20, 1.4),
                       (150, 1300, -30, 1.4), (640, 140, 70, 1.1), (520, 420, 160, 1.0)):
        s.append(_cucaracha(x, y, a, k))
    return "".join(s)


def S004():
    c = DEFS_PROPIOS + mundo_piso()
    # mesilla con el telefono sonando: otro encargo
    c += (f'<g stroke="{TINTA}" stroke-width="5"><rect x="740" y="1000" width="200" height="200" fill="#5c3a22"/>'
          '<rect x="800" y="930" width="80" height="80" rx="10" fill="#c0282f"/>'
          '<path d="M 790 940 Q 840 900 890 940" fill="none" stroke-width="10"/></g>'
          '<g stroke="#ffe7a3" stroke-width="5" fill="none"><path d="M 770 900 L 750 880 M 840 880 L 840 856 M 910 900 L 930 880"/></g>'
          f'<rect x="706" y="770" width="230" height="56" rx="12" fill="#faf7eb" stroke="{TINTA}" stroke-width="5"/>'
          + _texto(821, 808, "OTRO ENCARGO", 24, "#c0282f"))
    c += figura("niko", 420, 1300, 1.0, "triste", "cabeza")
    # la cama delante le tapa las piernas: queda sentado
    c += (f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
          '<rect x="60" y="1060" width="720" height="140" rx="20" fill="#c9c2a8"/>'
          '<path d="M 60 1100 Q 300 1080 780 1110 L 780 1200 L 60 1200 Z" fill="#7a8a9a"/>'
          '<rect x="40" y="1190" width="760" height="70" fill="#5c3a22"/>'
          '<rect x="60" y="1260" width="30" height="120" fill="#5c3a22"/><rect x="750" y="1260" width="30" height="120" fill="#5c3a22"/></g>')
    c += billetes(200, 1100, 4)
    c += (f'<g stroke="{TINTA}" stroke-width="5" stroke-linejoin="round" transform="rotate(-12 620 1090)">'
          '<path d="M 560 1070 L 660 1070 L 660 1092 L 600 1092 L 594 1120 L 572 1120 L 578 1092 L 560 1092 Z" fill="#2b2d36"/></g>')
    c += _cucaracha(500, 1160, 10, 1.3) + _cucaracha(330, 1230, -160, 1.2)
    c += VINETA
    return documento(encuadre(c, 512, 880, 1.18))


# ================================================================ guerra de los Balcanes (sepia)

def mundo_bosque_sepia():
    s = ["<defs>" + degradado("cieloSep", [(0, "#c9a878"), (1, "#ecd8b0")]) + "</defs>",
         '<rect x="-400" y="-200" width="1824" height="1300" fill="url(#cieloSep)"/>',
         '<path d="M -400 860 Q 200 760 560 830 Q 820 870 1424 800 L 1424 1100 L -400 1100 Z" fill="#b8955f"/>']
    for i, x in enumerate(range(-60, 1100, 110)):
        h = 560 + (i * 47) % 200
        s.append(arbol_seco(x, 940, h, 50 + i, color="#6b4e2e"))
    s.append('<path d="M -400 920 L 1424 920 L 1424 2400 L -400 2400 Z" fill="#a8844f" stroke="#4a3418" stroke-width="5"/>')
    return "".join(s)


def _sepia(contenido):
    return ('<defs><filter id="filtroSepia"><feColorMatrix type="matrix" values="0.393 0.769 0.189 0 0 '
            '0.349 0.686 0.168 0 0 0.272 0.534 0.131 0 0 0 0 0 1 0"/></filter></defs>'
            f'<g filter="url(#filtroSepia)">{contenido}</g>')


def S005():
    c = mundo_bosque_sepia()
    # la unidad en fila por el bosque
    for i in range(14):
        c += figura("soldado", 110 + i * 62, 1010 + (i % 2) * 14, 0.2, "solemne", "abajo", piernas="andar")
    c += figura("niko_soldado", 420, 1320, 0.95, "solemne", "costado", mira=0.6)
    c += (f'<rect x="250" y="150" width="524" height="80" rx="10" fill="#4a3418" opacity="0.85"/>'
          + _texto(512, 208, "UNIDAD DE 15", 46, "#ecd8b0"))
    return documento(DEFS_PROPIOS + _sepia(c) + '<rect width="1024" height="1536" fill="url(#vinetaSepia)"/>')


def mundo_ruinas():
    s = ["<defs>" + degradado("cieloRuina", [(0, "#4a2418"), (0.6, "#b8542a"), (1, "#e89a4a")]) + "</defs>",
         '<rect x="-400" y="-200" width="1824" height="1300" fill="url(#cieloRuina)"/>']
    rnd = random.Random(9)
    for _ in range(7):
        s.append(f'<ellipse cx="{rnd.randint(0, 1024)}" cy="{rnd.randint(200, 800)}" rx="{rnd.randint(120, 260)}" '
                 f'ry="{rnd.randint(60, 120)}" fill="#3a2a24" opacity="0.4"/>')
    s.append(f'<g stroke="{TINTA}" stroke-width="5" stroke-linejoin="round" fill="#7a6a5a">'
             '<path d="M 60 960 L 60 520 L 130 480 L 170 560 L 220 500 L 250 960 Z"/>'
             '<path d="M 760 960 L 760 600 L 820 560 L 850 640 L 920 590 L 960 960 Z"/></g>'
             '<g fill="#1a1414"><rect x="110" y="600" width="50" height="70"/><rect x="800" y="680" width="50" height="60"/></g>')
    for x in (330, 520, 690):
        s.append(resplandor(x, 940, 120, "#ffb347", 0.7, f"fuego{x}") +
                 f'<path d="M {x-40} 960 Q {x-30} 880 {x} 860 Q {x+10} 900 {x+40} 870 Q {x+40} 930 {x+40} 960 Z" '
                 f'fill="#ff8a2a" stroke="{TINTA}" stroke-width="4"/>')
    s.append(f'<path d="M -400 950 L 1424 950 L 1424 2400 L -400 2400 Z" fill="#5a4636" stroke="{TINTA}" stroke-width="5"/>')
    for x, y in ((200, 1120), (840, 1160), (620, 1050), (130, 1400), (880, 1420)):
        s.append(f'<path d="M {x-40} {y} Q {x-40} {y-46} {x} {y-48} Q {x+40} {y-46} {x+40} {y} Z" '
                 f'fill="#4f5a36" stroke="{TINTA}" stroke-width="5"/>')
    return "".join(s)


def S006():
    c = mundo_ruinas()
    for x in (290, 340, 390):
        c += figura("soldado", x, 1000, 0.17, "triste", "abajo")
    c += figura("niko_soldado", 620, 1540, 1.4, "enfadado", "abajo", mira=-0.4)
    c += (f'<rect x="130" y="130" width="764" height="96" rx="10" fill="#1a0e0a" opacity="0.8"/>'
          + _texto(512, 200, "SOLO TRES VIVOS", 58, "#ffd98a"))
    return documento(DEFS_PROPIOS + _sepia(c) + '<rect width="1024" height="1536" fill="#a0301a" opacity="0.22"/>'
                     '<rect width="1024" height="1536" fill="url(#vinetaSepia)"/>')


# ================================================================ callejon

def mundo_callejon():
    s = ['<rect x="-400" y="-200" width="1824" height="1300" fill="#1a1e2c"/>',
         skyline(760, 55, x0=300, x1=740, hmin=200, hmax=560, colores=("#2c3248", "#343a52"), luz=0.25),
         ladrillos(-300, -200, 330, 1060, 61, tonos=("#5a3a30", "#4e322a", "#633f33")),
         ladrillos(700, -200, 1324, 1060, 62, tonos=("#5a3a30", "#4e322a", "#633f33")),
         '<rect x="-300" y="-200" width="1624" height="1260" fill="#0f1220" opacity="0.35"/>']
    s.append(f'<g stroke="{TINTA}" stroke-width="6" fill="none"><path d="M 700 300 L 960 300 M 700 340 L 960 340 '
             'M 700 620 L 960 620 M 700 660 L 960 660 M 740 340 L 900 620"/>'
             '<path d="M 720 300 L 720 340 M 800 300 L 800 340 M 880 300 L 880 340 M 720 620 L 720 660 '
             'M 800 620 L 800 660 M 880 620 L 880 660" stroke-width="4"/></g>')
    s.append(resplandor(200, 380, 200, "#ffd98a", 0.5, "lampCall") +
             f'<rect x="170" y="350" width="60" height="30" fill="#ffe7a3" stroke="{TINTA}" stroke-width="4"/>')
    s.append(f'<path d="M -400 1060 L 1424 1060 L 1424 2400 L -400 2400 Z" fill="#2a2d36" stroke="{TINTA}" stroke-width="5"/>'
             '<g fill="#6a7896" opacity="0.3"><ellipse cx="300" cy="1250" rx="160" ry="22"/>'
             '<ellipse cx="760" cy="1440" rx="120" ry="18"/></g>')
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             '<rect x="60" y="860" width="260" height="220" fill="#2f5a3a"/>'
             '<path d="M 50 860 L 330 860 L 310 820 L 70 820 Z" fill="#244a2e"/></g>')
    return "".join(s)


def _bolsas_basura(x, y):
    return (f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round" fill="#1c1d24">'
            f'<path d="M {x-150} {y} Q {x-170} {y-110} {x-80} {y-130} Q {x-30} {y-110} {x-20} {y} Z"/>'
            f'<path d="M {x+10} {y} Q {x-10} {y-90} {x+80} {y-110} Q {x+150} {y-90} {x+150} {y} Z"/>'
            f'<path d="M {x-60} {y+20} Q {x-80} {y-60} {x} {y-70} Q {x+70} {y-60} {x+60} {y+20} Z" fill="#2b2d36"/></g>')


def S007():
    c = DEFS_PROPIOS + mundo_callejon()
    c += papel(830, 860, 8, "SE BUSCA", "#0f0e26")
    c += figura("darko", 720, 1220, 0.8, "sorprendido", "cabeza", mira=-1)
    c += _bolsas_basura(720, 1270)
    c += figura("niko", 290, 1300, 0.9, "enfadado", "correr", mira=1, piernas="correr")
    c += lluvia(4)
    c += VINETA
    return documento(c)


def S008():
    c = DEFS_PROPIOS + mundo_callejon()
    c += figura("darko", 330, 1170, 0.6, "triste", "abajo", mira=0.6)
    c += _bolsas_basura(330, 1210)
    c += (f'<g stroke="{TINTA}" stroke-width="3"><rect x="440" y="1250" width="10" height="40" fill="#e8e4da"/>'
          '<path d="M 480 1284 L 530 1274" stroke-width="5"/></g>')
    c += figura("niko", 740, 1600, 1.45, "triste", "abajo", mira=-0.8)
    c += lluvia(8, 200, op=0.55)
    c += '<rect width="1024" height="1536" fill="#1a2a4a" opacity="0.18"/>' + VINETA
    return documento(c)


# ================================================================ boda en la iglesia

def mundo_iglesia():
    s = ["<defs>" + degradado("paredIg", [(0, "#d9cdb0"), (1, "#bfae8a")]) + "</defs>",
         '<rect x="-400" y="-200" width="1824" height="1300" fill="url(#paredIg)"/>']
    cols = ["#c0282f", "#2f6e9c", "#e8b84a", "#4f8a4b", "#8a4ab0"]
    for k, x in enumerate((110, 834)):
        s.append(f'<path d="M {x} 760 L {x} 340 Q {x+40} 260 {x+80} 340 L {x+80} 760 Z" fill="#2a2f44"/>')
        for i in range(10):
            yy = 340 + i * 42
            s.append(f'<rect x="{x+6}" y="{yy}" width="32" height="38" fill="{cols[(i+k)%5]}" opacity="0.85"/>'
                     f'<rect x="{x+42}" y="{yy}" width="32" height="38" fill="{cols[(i+k+2)%5]}" opacity="0.85"/>')
        s.append(f'<path d="M {x} 760 L {x} 340 Q {x+40} 260 {x+80} 340 L {x+80} 760 Z" fill="none" stroke="{TINTA}" stroke-width="8"/>')
    s.append(f'<circle cx="512" cy="300" r="130" fill="#2a2f44" stroke="{TINTA}" stroke-width="8"/>')
    for i in range(8):
        a = math.radians(i * 45)
        s.append(f'<circle cx="{512+70*math.cos(a):.0f}" cy="{300+70*math.sin(a):.0f}" r="36" fill="{cols[i%5]}" '
                 f'opacity="0.85" stroke="{TINTA}" stroke-width="4"/>')
    s.append(f'<circle cx="512" cy="300" r="34" fill="#e8b84a" stroke="{TINTA}" stroke-width="4"/>')
    s.append(resplandor(512, 300, 300, "#fff3c4", 0.35, "rosIg"))
    s.append('<path d="M 230 1100 L 230 640 Q 512 380 794 640 L 794 1100" fill="none" stroke="#5c7a3a" stroke-width="22"/>')
    rnd = random.Random(17)
    for i in range(34):
        t = i / 33
        if t < 0.25:
            x, y = 230, 1100 - (460 * t / 0.25)
        elif t > 0.75:
            x, y = 794, 640 + 460 * (t - 0.75) / 0.25
        else:
            u = (t - 0.25) / 0.5
            x = (1 - u) ** 2 * 230 + 2 * (1 - u) * u * 512 + u * u * 794
            y = (1 - u) ** 2 * 640 + 2 * (1 - u) * u * 380 + u * u * 640
        s.append(f'<circle cx="{x+rnd.randint(-10, 10):.0f}" cy="{y:.0f}" r="{rnd.randint(16, 24)}" '
                 f'fill="{rnd.choice(["#faf7eb", "#f7c6d4", "#faf7eb", "#f2c94c"])}" stroke="{TINTA}" stroke-width="3"/>')
    s.append(f'<path d="M -400 1060 L 1424 1060 L 1424 2400 L -400 2400 Z" fill="#8a6a48" stroke="{TINTA}" stroke-width="5"/>'
             f'<path d="M 400 1060 L 624 1060 L 760 1536 L 264 1536 Z" fill="#a8202a" stroke="{TINTA}" stroke-width="5"/>')
    for x in (-30, 830):
        s.append(f'<g stroke="{TINTA}" stroke-width="5"><rect x="{x}" y="1120" width="220" height="60" fill="#6b4228"/>'
                 f'<rect x="{x}" y="1180" width="220" height="24" fill="#5a361f"/></g>')
    return "".join(s)


def _sombra_pistolero(x, y, s):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#0f0e26" opacity="0.62">'
            '<circle cx="0" cy="-520" r="110"/><path d="M -100 -420 L 100 -420 L 120 0 L -120 0 Z"/>'
            '<path d="M 90 -400 L 340 -470 L 350 -430 L 110 -350 Z"/>'
            '<path d="M 330 -490 L 450 -510 L 452 -470 L 340 -455 Z"/></g>')


def S009():
    c = DEFS_PROPIOS + mundo_iglesia()
    c += _sombra_pistolero(60, 1200, 1.15)
    c += figura("roman_boda", 410, 1290, 0.9, "feliz", "costado", mira=0.6)
    c += figura("kate", 650, 1290, 0.86, "feliz", "sostener", mira=-0.6, voltear=True)
    # el ramo de la novia
    c += capa(650, 1290, 0.86, '<g stroke-width="4"><circle cx="58" cy="-330" r="18" fill="#f7c6d4"/>'
              '<circle cx="80" cy="-318" r="18" fill="#faf7eb"/><circle cx="66" cy="-302" r="18" fill="#f2c94c"/></g>', True)
    c += VINETA
    return documento(c)


# ================================================================ la eleccion

def S010():
    izq = ("<defs>" + degradado("panelA", [(0, "#1d2a4a"), (1, "#3a5a8a")]) + "</defs>"
           '<rect x="0" y="0" width="1024" height="1536" fill="url(#panelA)"/>'
           + skyline(1060, 88, hmin=150, hmax=420, colores=("#24345a", "#2a3c66"), luz=0.25)
           + figura("roman_boda", 300, 1420, 1.15, "triste", "abajo", mira=0.4) + lluvia(2, 120))
    der = ("<defs>" + degradado("panelB", [(0, "#4a1d24"), (1, "#8a3a3a")]) + "</defs>"
           '<rect x="0" y="0" width="1024" height="1536" fill="url(#panelB)"/>'
           + resplandor(740, 700, 380, "#ffb39a", 0.35, "panelLuz")
           + figura("kate", 730, 1420, 1.1, "triste", "abajo", mira=-0.4) + lluvia(5, 120))
    c = (DEFS_PROPIOS + '<defs><clipPath id="cIzq"><path d="M 0 0 L 560 0 L 464 1536 L 0 1536 Z"/></clipPath>'
         '<clipPath id="cDer"><path d="M 560 0 L 1024 0 L 1024 1536 L 464 1536 Z"/></clipPath></defs>'
         f'<g clip-path="url(#cIzq)">{izq}</g><g clip-path="url(#cDer)">{der}</g>'
         '<path d="M 560 0 L 464 1536" stroke="#faf7eb" stroke-width="14"/>'
         f'<path d="M 560 0 L 464 1536" stroke="{TINTA}" stroke-width="5"/>')
    c += (f'<rect x="110" y="110" width="804" height="190" rx="18" fill="#0f0e26" opacity="0.85"/>'
          + _texto(512, 190, "¿TRATO O", 66, "#8fbbe0")
          + _texto(512, 272, "VENGANZA?", 66, "#ff7a6a"))
    c += VINETA
    return documento(c)


# ================================================================ reparto suelto

def _retrato(nombre, expr):
    c = (DEFS_PROPIOS + '<rect width="1024" height="1536" fill="#eef0f4"/>'
         '<ellipse cx="512" cy="1250" rx="220" ry="34" fill="#cfd3dc"/>')
    c += figura(nombre, 512, 1250, 1.15, expr, "abajo")
    return documento(c)


REPARTO_PNG = {"niko": ("niko", "tenso"), "roman": ("roman", "feliz"),
               "darko": ("darko", "triste"), "kate": ("kate", "neutral")}

PLANOS = {k: globals()[k] for k in ("S001", "S003", "S004", "S005", "S006", "S007", "S008", "S009", "S010")}


def _escribir(nombre, svg_txt):
    svg = os.path.join(SALIDA, f"{nombre}.svg")
    with open(svg, "w", encoding="utf-8") as fh:
        fh.write(svg_txt)
    rasterizar(svg, os.path.join(SALIDA, f"{nombre}.png"))
    print(nombre, "ok")


def main(pedidos):
    os.makedirs(SALIDA, exist_ok=True)
    todo = not pedidos
    if todo or "reparto" in pedidos:
        for n, (fig, expr) in REPARTO_PNG.items():
            _escribir(n, _retrato(fig, expr))
    for sid in (sorted(PLANOS) if todo else [p for p in pedidos if p in PLANOS]):
        _escribir(sid, PLANOS[sid]())
    pngs = [os.path.join(SALIDA, f"{k}.png") for k in sorted(PLANOS)
            if os.path.exists(os.path.join(SALIDA, f"{k}.png"))]
    hoja_de_contacto(pngs, os.path.join(SALIDA, "hoja.png"), columnas=5, ancho=260)


if __name__ == "__main__":
    main(sys.argv[1:])
