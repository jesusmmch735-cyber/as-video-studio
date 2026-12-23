"""
Los 9 planos de «GTA Vice City: la historia de Tommy Vercetti», dibujados en SVG.

    python herramientas/ilustrador/gta_vc_tommy.py            # todo
    python herramientas/ilustrador/gta_vc_tommy.py S003 S007  # algunos planos
    python herramientas/ilustrador/gta_vc_tommy.py reparto    # solo el reparto

Salida: data/ilustraciones/gta_vice_city_la_historia_de_tommy_vercetti/
S0xx.svg y .png, un PNG por personaje del reparto y hoja.png con los planos.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estilo  # noqa: E402
from estilo import (TINTA, personaje, degradado, resplandor, palmera,  # noqa: E402
                    skyline, encuadre, documento, rasterizar, hoja_de_contacto)

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(RAIZ, "data", "ilustraciones", "gta_vice_city_la_historia_de_tommy_vercetti")

estilo.REPARTO.update({
    "tommy": dict(piel="#eab48c", pelo=("engominado", "#5a3a22"),
                  ropa=("camiseta", "#2bb3b8"), pantalon="#3d5f8f",
                  zapatos="#e9e4d6", extras=()),
    "sonny": dict(piel="#f0cbb1", pelo=("engominado", "#b9b6b0"),
                  ropa=("traje", "#3c3f48"), corbata="#7a1f2b",
                  pantalon="#2b2d34", zapatos="#111111", extras=()),
    "ken": dict(piel="#f2cdb3", pelo=("rapado", "#6b4428"),
                ropa=("traje", "#b8956a"), corbata="#5c2a1e",
                pantalon="#9c7c54", zapatos="#5c341e", extras=()),
    "lance": dict(piel="#8a5536", pelo=("rapado", "#17110f"),
                  ropa=("traje", "#f4f1e8"), corbata="#e85a9a",
                  pantalon="#e6e2d6", zapatos="#f4f1e8", extras=()),
    "diaz": dict(piel="#c98e62", pelo=("raya", "#141010"),
                 ropa=("polo", "#c23b6a"), pantalon="#efe6d2",
                 zapatos="#3b2a22", extras=()),
    "armado": dict(piel="#d9a47e", pelo=("rapado", "#1b1a22"),
                   ropa=("chaqueta", "#2f3a2e"), pantalon="#2a2c33",
                   zapatos="#111111", extras=()),
    "armado2": dict(piel="#b07a52", pelo=("rapado", "#1b1a22"),
                    ropa=("chaqueta", "#23252e"), pantalon="#3a3d44",
                    zapatos="#111111", extras=()),
})

_ids = [0]


def _nuevo_id(base):
    _ids[0] += 1
    return f"{base}{_ids[0]}"


def _texto(x, y, t, tam, color, fuente="Arial Black, Arial", ancla="middle", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fuente}" font-size="{tam}" '
            f'font-weight="900" fill="{color}" text-anchor="{ancla}" {extra}>{t}</text>')


def _capa(x, y, s, voltear, contenido, sw=None):
    """Dibuja en las coordenadas locales de personaje() (pies en 0,0)."""
    sw = sw or 7.0 / (s ** 0.55)
    return (f'<g transform="translate({x} {y}) scale({-s if voltear else s} {s})" stroke="{TINTA}" '
            f'stroke-width="{sw:.1f}" stroke-linejoin="round" stroke-linecap="round">{contenido}</g>')


# ================================================================ personajes

def _flor(cx, cy, r, color):
    p = "".join(f'<circle cx="{cx + r*math.cos(a):.1f}" cy="{cy + r*math.sin(a):.1f}" r="{r*0.7:.1f}"/>'
                for a in [i * 2 * math.pi / 5 for i in range(5)])
    return (f'<g fill="{color}" stroke="none">{p}</g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.45:.1f}" fill="#ffd84a" stroke="none"/>')


def _hawaiana():
    cid = _nuevo_id("camisa")
    flores = [(-50, -400, "#faf7eb"), (30, -380, "#ff7aa8"), (-20, -330, "#ffd84a"),
              (55, -310, "#faf7eb"), (-60, -290, "#ff7aa8"), (10, -280, "#faf7eb"),
              (60, -420, "#ffd84a"), (-25, -430, "#ff7aa8")]
    hojas = "".join(f'<ellipse cx="{fx+14}" cy="{fy+12}" rx="14" ry="6" fill="#127a6e" stroke="none" '
                    f'transform="rotate(30 {fx+14} {fy+12})"/>' for fx, fy, _ in flores)
    cuerpo = "M -82 -358 A 82 82 0 0 1 82 -358 L 82 -256 L -82 -256 Z"
    return (f'<defs><clipPath id="{cid}"><path d="{cuerpo}"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{hojas}{"".join(_flor(fx, fy, 10, c) for fx, fy, c in flores)}</g>'
            # cuello abierto y botonadura
            '<path d="M -40 -436 L 0 -392 L 40 -436 Q 0 -446 -40 -436 Z" fill="#eab48c"/>'
            '<path d="M -44 -438 L -10 -392 L -30 -380 L -56 -424 Z M 44 -438 L 10 -392 L 30 -380 L 56 -424 Z" fill="#5fd3d0"/>'
            '<path d="M 0 -392 L 0 -258" fill="none" stroke-width="3"/>')


def _rizos(color="#6b4428"):
    rz = []
    for i in range(12):
        a = math.radians(195 + i * 150 / 11)
        rz.append(f'<circle cx="{108*math.cos(a):.1f}" cy="{-530 + 108*math.sin(a):.1f}" r="27"/>')
    for cx, cy in ((-40, -640), (10, -650), (55, -632)):
        rz.append(f'<circle cx="{cx}" cy="{cy}" r="27"/>')
    return f'<g fill="{color}">{"".join(rz)}</g>'


def _sudor():
    return "".join(f'<path d="M {x} {y} Q {x+10} {y+18} {x} {y+24} Q {x-10} {y+18} {x} {y} Z" fill="#9fd8ff" stroke-width="3"/>'
                   for x, y in ((-96, -590), (100, -560), (84, -610)))


def _bigote():
    return ('<path d="M -46 -482 Q -24 -508 0 -494 Q 24 -508 46 -482 Q 22 -488 0 -480 Q -22 -488 -46 -482 Z" fill="#141010"/>')


def _camisa_abierta(piel):
    return (f'<path d="M -36 -436 L 0 -350 L 36 -436 Q 0 -444 -36 -436 Z" fill="{piel}"/>'
            '<path d="M -30 -432 Q 0 -360 30 -432" fill="none" stroke="#e8b830" stroke-width="7"/>'
            '<circle cx="0" cy="-378" r="9" fill="#e8b830" stroke-width="3"/>')


def _pasamontanas(color="#1e1f26"):
    return (f'<circle cx="0" cy="-530" r="118" fill="{color}"/>'
            f'<ellipse cx="-112" cy="-525" rx="24" ry="34" fill="{color}"/>'
            f'<ellipse cx="112" cy="-525" rx="24" ry="34" fill="{color}"/>'
            f'<circle cx="0" cy="-530" r="118" fill="{color}"/>'
            '<rect x="-80" y="-556" width="160" height="58" rx="26" fill="#d9a47e"/>'
            '<path d="M -66 -566 L -18 -546 M 18 -546 L 66 -566" fill="none" stroke-width="9"/>'
            '<ellipse cx="-40" cy="-526" rx="10" ry="12" fill="#0f0e26" stroke="none"/>'
            '<ellipse cx="40" cy="-526" rx="10" ry="12" fill="#0f0e26" stroke="none"/>'
            '<ellipse cx="0" cy="-462" rx="24" ry="14" fill="#b07a52"/>'
            '<path d="M -70 -640 Q 0 -664 70 -640" fill="none" stroke="#3a3c46" stroke-width="5"/>')


def _chaleco():
    return ('<path d="M -78 -400 L -30 -432 L -30 -262 L -80 -262 Z M 78 -400 L 30 -432 L 30 -262 L 80 -262 Z" fill="#1b2a1e"/>'
            '<rect x="-70" y="-330" width="30" height="34" rx="4" fill="#2c3d2c"/>'
            '<rect x="40" y="-330" width="30" height="34" rx="4" fill="#2c3d2c"/>')


def tommy(x, y, s, expr="neutral", pose="abajo", mira=0, voltear=False, objeto=None, piernas="quieto"):
    return (personaje("tommy", x, y, s, expr, pose, mira, voltear, objeto, piernas)
            + _capa(x, y, s, voltear, _hawaiana()) + _repintar_brazos(x, y, s, voltear, pose, "#eab48c"))


def _repintar_brazos(x, y, s, voltear, pose, piel):
    """Los brazos y manos vuelven a ir por encima de la camisa estampada."""
    br = estilo.POSES[pose]
    c = "".join(f'<path d="{t}" fill="none"/>' for t, _ in br)
    c += "".join(f'<circle cx="{hx}" cy="{hy}" r="16" fill="{piel}"/>' for _, (hx, hy) in br)
    return _capa(x, y, s, voltear, c)


def ken(x, y, s, expr="tenso", pose="abajo", mira=0, voltear=False, objeto=None, piernas="quieto"):
    return (personaje("ken", x, y, s, expr, pose, mira, voltear, objeto, piernas)
            + _capa(x, y, s, voltear, _rizos() + _sudor()))


def diaz(x, y, s, expr="enfadado", pose="abajo", mira=0, voltear=False, objeto=None, piernas="quieto"):
    return (personaje("diaz", x, y, s, expr, pose, mira, voltear, objeto, piernas)
            + _capa(x, y, s, voltear, _camisa_abierta("#c98e62") + _bigote())
            + _repintar_brazos(x, y, s, voltear, pose, "#c98e62"))


def armado(x, y, s, pose="abajo", voltear=False, var=0, piernas="quieto"):
    nombre = "armado2" if var % 2 else "armado"
    return (personaje(nombre, x, y, s, "tenso", pose, 0, voltear, None, piernas)
            + _capa(x, y, s, voltear, _chaleco() + _pasamontanas(("#1e1f26", "#2a2230", "#1f2a24")[var % 3]))
            + _repintar_brazos(x, y, s, voltear, pose, estilo.REPARTO[nombre]["piel"]))


def pistola(x, y, s, voltear=False, pose="senalar", fogonazo=False):
    """Una pistola en la mano derecha de la pose (senalar o sostener)."""
    hx, hy = estilo.POSES[pose][1][1]
    c = ('<g>'
         '<rect x="4" y="-14" width="62" height="20" rx="4" fill="#2b2d36"/>'
         '<path d="M 6 2 L 26 2 L 20 40 L 0 40 Z" fill="#3a3c46"/>'
         '<rect x="56" y="-18" width="8" height="6" fill="#2b2d36" stroke-width="2"/></g>')
    if fogonazo:
        pts = []
        for i in range(14):
            a = i * math.pi / 7
            r = 46 if i % 2 == 0 else 18
            pts.append(f"{70 + 30 + r*math.cos(a):.0f} {-6 + r*math.sin(a)*0.8:.0f}")
        c += (f'<path d="M {" L ".join(pts)} Z" fill="#ffd84a"/>'
              '<circle cx="100" cy="-6" r="12" fill="#faf7eb" stroke="none"/>')
    return _capa(x, y, s, voltear, f'<g transform="translate({hx} {hy})">{c}</g>'
                 f'<circle cx="{hx}" cy="{hy}" r="16" fill="none"/>')


def maletin(cx, cy, w=120, abierto=False):
    h = w * 0.72
    s = (f'<g stroke="{TINTA}" stroke-width="5" stroke-linejoin="round">'
         f'<path d="M {cx-w*0.18} {cy-h/2} L {cx-w*0.18} {cy-h/2-18} L {cx+w*0.18} {cy-h/2-18} L {cx+w*0.18} {cy-h/2}" fill="none"/>'
         f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="10" fill="#7a4b2a"/>'
         f'<path d="M {cx-w/2} {cy-h/4} L {cx+w/2} {cy-h/4}" fill="none" stroke-width="3"/>'
         f'<rect x="{cx-w*0.32}" y="{cy-h/4-8}" width="14" height="16" fill="#e8b830" stroke-width="3"/>'
         f'<rect x="{cx+w*0.32-14}" y="{cy-h/4-8}" width="14" height="16" fill="#e8b830" stroke-width="3"/></g>')
    if abierto:
        s = (f'<g stroke="{TINTA}" stroke-width="5" stroke-linejoin="round">'
             f'<path d="M {cx-w/2} {cy-h*0.1} L {cx-w/2+10} {cy-h*1.05} L {cx+w/2-10} {cy-h*1.05} L {cx+w/2} {cy-h*0.1} Z" fill="#5e3a20"/>'
             f'<rect x="{cx-w/2}" y="{cy-h*0.1}" width="{w}" height="{h*0.6}" rx="8" fill="#7a4b2a"/></g>')
        for i in range(4):
            bx = cx - w/2 + 12 + i * (w - 24) / 4
            s += (f'<rect x="{bx}" y="{cy-h*0.22}" width="{(w-24)/4-4:.0f}" height="{h*0.3:.0f}" rx="3" fill="#7cb46b" '
                  f'stroke="{TINTA}" stroke-width="3"/>'
                  f'<rect x="{bx}" y="{cy-h*0.12}" width="{(w-24)/4-4:.0f}" height="8" fill="#faf7eb" stroke="none"/>')
    return s


def billetes(n, semilla, x0, y0, x1, y1, t=1.0):
    rnd = random.Random(semilla)
    s = []
    for _ in range(n):
        bx, by, a = rnd.randint(x0, x1), rnd.randint(y0, y1), rnd.randint(-60, 60)
        s.append(f'<g transform="rotate({a} {bx} {by})"><rect x="{bx}" y="{by}" width="{58*t:.0f}" height="{28*t:.0f}" rx="3" '
                 f'fill="#7cb46b" stroke="{TINTA}" stroke-width="3"/>'
                 f'<circle cx="{bx+29*t:.0f}" cy="{by+14*t:.0f}" r="{7*t:.0f}" fill="#5f9b5a"/></g>')
    return "".join(s)


# ================================================================ prision

def mundo_celda():
    s = [f'<rect width="1024" height="1536" fill="#7d8494"/>']
    for y in range(0, 1100, 70):
        off = 0 if (y // 70) % 2 else 70
        for x in range(-off, 1024, 140):
            s.append(f'<rect x="{x+3}" y="{y+3}" width="134" height="64" rx="4" fill="#8b92a2"/>')
    # ventanuco con el atardecer
    s.append("<defs>" + degradado("ventCel", [(0, "#ff7aa8"), (1, "#ffb15c")]) + "</defs>")
    s.append(f'<rect x="600" y="180" width="240" height="170" fill="url(#ventCel)" stroke="{TINTA}" stroke-width="8"/>')
    s.append(palmera(700, 360, 150, 20, 3))
    for x in range(630, 840, 40):
        s.append(f'<rect x="{x}" y="180" width="12" height="170" fill="#3a3f4a" stroke="{TINTA}" stroke-width="3"/>')
    s.append('<path d="M 600 350 L 840 350 L 1000 1100 L 380 1100 Z" fill="#ffb15c" opacity="0.18"/>')
    # marcas de los anos
    for g in range(5):
        gx = 190 + g * 62
        for i in range(4):
            s.append(f'<path d="M {gx+i*12} 300 L {gx+i*12} 360" stroke="#2a2c40" stroke-width="5"/>')
        s.append(f'<path d="M {gx-6} 350 L {gx+44} 310" stroke="#2a2c40" stroke-width="5"/>')
    s.append(_texto(330, 420, "15 AÑOS", 46, "#2a2c40", extra='transform="rotate(-4 330 420)"'))
    # litera
    s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="60" y="760" width="300" height="60" rx="10" fill="#c9ccd6"/>'
             '<rect x="60" y="740" width="90" height="30" rx="12" fill="#faf7eb"/>'
             '<rect x="60" y="820" width="20" height="260" fill="#4a4f5c"/><rect x="340" y="820" width="20" height="260" fill="#4a4f5c"/></g>')
    s.append(f'<path d="M -400 1080 L 1424 1080 L 1424 2400 L -400 2400 Z" fill="#5e6474" stroke="{TINTA}" stroke-width="5"/>')
    return "".join(s)


def barrotes(sombra=True):
    s = [f'<rect x="-400" y="90" width="1824" height="40" fill="#4a4f5c" stroke="{TINTA}" stroke-width="6"/>']
    for x in range(-35, 1100, 150):
        s.append(f'<rect x="{x}" y="-20" width="34" height="1700" fill="#5a606e" stroke="{TINTA}" stroke-width="6"/>'
                 f'<rect x="{x+6}" y="-20" width="8" height="1700" fill="#9aa0ae" stroke="none"/>')
    return "".join(s)


def S001():
    c = mundo_celda()
    c += tommy(490, 1520, 1.05, "solemne", "cruzados", mira=0.6)
    c += barrotes()
    return documento(encuadre(c, 500, 820, 1.15))


# ================================================================ muelle

def mundo_muelle(noche=False):
    if noche:
        cielo = [(0, "#1a1640"), (0.55, "#4a2a6b"), (0.85, "#b4547a"), (1, "#e88a6a")]
    else:
        cielo = [(0, "#5a3a8a"), (0.4, "#e8669a"), (0.75, "#ff9f5a"), (1, "#ffd27a")]
    s = ["<defs>" + degradado("cieloMue" + str(noche), cielo) +
         degradado("marMue" + str(noche), [(0, "#e8869a" if not noche else "#5a3a7a"), (1, "#2c3d6b")]) + "</defs>",
         f'<rect x="-400" width="1824" height="760" fill="url(#cieloMue{noche})"/>',
         resplandor(512, 700, 340, "#ffe2a0", 0.4 if noche else 0.85, "solMue" + str(noche)),
         f'<circle cx="512" cy="{720 if noche else 690}" r="90" fill="#ffd27a" opacity="{0.6 if noche else 1}"/>',
         skyline(720, 7, x0=-200, x1=1224, hmin=60, hmax=240,
                 colores=("#6b3f7a", "#5a3570", "#7a4a85") if not noche else ("#2a2050", "#322660"),
                 ventana="#ffe08a", luz=0.15 if not noche else 0.5),
         f'<rect x="-400" y="720" width="1824" height="400" fill="url(#marMue{noche})"/>']
    for i, y in enumerate((760, 800, 850, 910)):
        s.append(f'<path d="M {380+i*10} {y} L {644-i*10} {y}" stroke="#ffe2a0" stroke-width="5" opacity="0.6"/>')
    # barco
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             '<path d="M 640 880 L 960 880 L 920 950 L 660 950 Z" fill="#faf7eb"/>'
             '<rect x="700" y="830" width="150" height="50" fill="#eaeef5"/>'
             '<rect x="715" y="842" width="40" height="22" fill="#34528c"/><rect x="770" y="842" width="40" height="22" fill="#34528c"/>'
             '<path d="M 640 905 L 948 905" stroke="#2bb3b8" stroke-width="8"/></g>')
    # tablones del muelle
    s.append(f'<path d="M -400 960 L 1424 960 L 1424 2400 L -400 2400 Z" fill="#a8774a" stroke="{TINTA}" stroke-width="6"/>')
    for x in range(-1200, 2400, 120):
        s.append(f'<path d="M 512 760 L {x} 1600" stroke="#7d5532" stroke-width="5" clip-path="url(#tablas)"/>')
    s.insert(0, '<defs><clipPath id="tablas"><rect x="-400" y="960" width="1824" height="1200"/></clipPath></defs>')
    for y in (1010, 1080, 1180, 1320, 1500):
        s.append(f'<path d="M -400 {y} L 1424 {y}" stroke="#7d5532" stroke-width="4"/>')
    for bx in (60, 964):
        s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="{bx-30}" y="900" width="60" height="110" rx="12" fill="#3a3f4a"/>'
                 f'<ellipse cx="{bx}" cy="900" rx="30" ry="10" fill="#5a606e"/></g>')
    s.append(palmera(150, 970, 620, 60, 1))
    s.append(palmera(900, 980, 540, -70, 2))
    # cajas
    s.append(f'<g stroke="{TINTA}" stroke-width="5"><rect x="760" y="1000" width="160" height="130" fill="#b88a56"/>'
             '<rect x="820" y="900" width="110" height="100" fill="#a87a4a"/>'
             '<path d="M 760 1000 L 920 1130 M 920 1000 L 760 1130" stroke-width="3"/></g>')
    if noche:
        s.append('<rect x="-400" width="1824" height="2400" fill="#1a1640" opacity="0.25"/>')
    return "".join(s)


def S002():
    c = mundo_muelle()
    # la verja de la prision a la izquierda, Tommy acaba de salir
    c += (f'<g stroke="{TINTA}" stroke-width="6"><rect x="40" y="560" width="300" height="420" fill="#8b92a2"/>'
          '<rect x="90" y="700" width="200" height="280" fill="#3a3f4a"/></g>')
    for x in range(100, 290, 30):
        c += f'<path d="M {x} 700 L {x} 980" stroke="#9aa0ae" stroke-width="6"/>'
    c += f'<rect x="60" y="590" width="260" height="70" fill="#faf7eb" stroke="{TINTA}" stroke-width="5"/>' + _texto(190, 640, "PRISIÓN", 40, "#2a2c40")
    c += tommy(330, 1430, 0.9, "confiado", "abajo", mira=1, piernas="andar")
    c += personaje("sonny", 720, 1430, 0.95, "feliz", "jarras", mira=-1, voltear=True)
    return documento(encuadre(c, 512, 1080, 1.15))


def S003():
    c = mundo_muelle()
    c += personaje("sonny", 330, 1500, 1.15, "confiado", "entregar", mira=1)
    c += maletin(330 + 206 * 1.15 + 20, 1500 - 328 * 1.15 + 70, 150, abierto=True)
    c += tommy(740, 1500, 1.15, "sorprendido", "abajo", mira=-1, voltear=True)
    return documento(encuadre(c, 540, 1080, 1.2))


def S004():
    c = mundo_muelle(noche=True)
    c += armado(770, 1060, 0.4, "senalar", voltear=True, var=2)
    c += armado(150, 1220, 0.62, "senalar", var=0)
    c += armado(880, 1220, 0.62, "senalar", voltear=True, var=1)
    c += tommy(512, 1500, 0.95, "sorprendido", "cabeza", mira=0)
    c += pistola(770, 1060, 0.4, voltear=True, pose="senalar")
    c += pistola(150, 1220, 0.62, pose="senalar", fogonazo=True)
    c += pistola(880, 1220, 0.62, voltear=True, pose="senalar", fogonazo=True)
    c += maletin(380, 1470, 120, abierto=True)
    c += billetes(13, 9, 90, 700, 360, 1450) + billetes(13, 19, 640, 700, 900, 1450)
    return documento(encuadre(c, 512, 1060, 1.1))


# ================================================================ oficina

def mundo_oficina():
    s = [f'<rect width="1024" height="1536" fill="#d9c7a3"/>',
         '<rect x="0" y="0" width="1024" height="90" fill="#b8a27a"/>']
    # ventana con persianas y la luz que entra a rayas
    s.append(f'<rect x="80" y="180" width="430" height="520" fill="#ff9fb8" stroke="{TINTA}" stroke-width="8"/>')
    s.append(skyline(700, 17, x0=80, x1=510, hmin=120, hmax=380, colores=("#5a3570", "#6b3f7a"), luz=0.3))
    for y in range(190, 700, 26):
        s.append(f'<rect x="80" y="{y}" width="430" height="14" fill="#efe2c4" stroke="{TINTA}" stroke-width="2"/>')
    for y in range(760, 1300, 52):
        s.append(f'<path d="M 520 {y} L 1024 {y+120} L 1024 {y+142} L 520 {y+22} Z" fill="#fff1c4" opacity="0.28"/>')
    # diploma y archivador
    s.append(f'<rect x="640" y="230" width="220" height="160" fill="#faf7eb" stroke="#6b4228" stroke-width="12"/>'
             + _texto(750, 300, "ABOGADO", 30, "#5c341e", "Georgia, serif") +
             f'<circle cx="750" cy="345" r="20" fill="#c0282f" stroke="{TINTA}" stroke-width="3"/>')
    s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="800" y="560" width="170" height="460" fill="#7d8494"/>'
             '<path d="M 800 710 L 970 710 M 800 860 L 970 860" fill="none"/>'
             '<rect x="860" y="620" width="50" height="14" fill="#c9ccd6"/><rect x="860" y="770" width="50" height="14" fill="#c9ccd6"/></g>')
    # ventilador de techo
    s.append(f'<g stroke="{TINTA}" stroke-width="5"><path d="M 512 90 L 512 150" fill="none"/>'
             '<ellipse cx="400" cy="160" rx="110" ry="14" fill="#6b4228"/><ellipse cx="624" cy="160" rx="110" ry="14" fill="#6b4228"/>'
             '<circle cx="512" cy="160" r="22" fill="#e8b830"/></g>')
    s.append(f'<path d="M -400 1040 L 1424 1040 L 1424 2400 L -400 2400 Z" fill="#2bb3b8" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<path d="M -400 1040 L 1424 1040 L 1424 2400 L -400 2400 Z" fill="#0f0e26" opacity="0.25"/>')
    return "".join(s)


def _escritorio():
    return (f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            '<path d="M 120 1180 L 904 1180 L 960 1250 L 64 1250 Z" fill="#7a4b2a"/>'
            '<rect x="64" y="1250" width="896" height="230" fill="#5e3a20"/>'
            '<rect x="120" y="1290" width="240" height="70" fill="#6b4228"/><rect x="664" y="1290" width="240" height="70" fill="#6b4228"/>'
            '<rect x="230" y="1130" width="160" height="56" fill="#faf7eb" transform="rotate(-6 310 1160)"/>'
            '<rect x="660" y="1100" width="40" height="90" fill="#3a3f4a"/>'
            '<path d="M 640 1100 L 720 1100 L 700 1050 L 660 1050 Z" fill="#3f6e52"/></g>'
            + resplandor(680, 1110, 160, "#ffe7a3", 0.5, "flexo"))


def S005():
    c = mundo_oficina()
    c += ken(300, 1330, 0.85, "tenso", "escribir", mira=0.6, objeto="boli")
    c += tommy(560, 1330, 0.9, "enfadado", "senalar", mira=0.5)
    c += personaje("lance", 790, 1340, 0.88, "confiado", "cruzados", mira=-0.7, voltear=True)
    c += _escritorio()
    c += billetes(6, 3, 420, 1150, 600, 1220, 0.9)
    c += maletin(500, 1150, 110)
    return documento(encuadre(c, 540, 1000, 1.12))


# ================================================================ mansion

def mundo_mansion(noche=False):
    cielo = [(0, "#2a1a5a"), (0.5, "#8a3a8a"), (1, "#ff8a6a")] if not noche else [(0, "#0c0a26"), (1, "#3a2060")]
    s = ["<defs>" + degradado("cieloMan" + str(noche), cielo) + "</defs>",
         f'<rect x="-400" width="1824" height="1100" fill="url(#cieloMan{noche})"/>']
    # fachada blanca
    s.append(f'<g stroke="{TINTA}" stroke-width="6">'
             '<rect x="60" y="330" width="904" height="560" fill="#f4ede0"/>'
             '<path d="M 40 330 L 512 200 L 984 330 Z" fill="#e8dcc6"/>'
             '<rect x="40" y="320" width="944" height="30" fill="#d9c7a3"/></g>')
    for x in (120, 250, 690, 820):
        luz = "#ffe08a" if noche else "#ff9fb8"
        s.append(f'<rect x="{x}" y="420" width="90" height="150" fill="{luz}" stroke="{TINTA}" stroke-width="5"/>'
                 f'<path d="M {x+45} 420 L {x+45} 570 M {x} 495 L {x+90} 495" stroke="{TINTA}" stroke-width="4"/>'
                 f'<rect x="{x}" y="640" width="90" height="150" fill="{luz}" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<path d="M 432 890 L 432 560 A 80 80 0 0 1 592 560 L 592 890 Z" fill="#5c341e" stroke="{TINTA}" stroke-width="6"/>')
    for x in (380, 620):
        s.append(f'<rect x="{x}" y="380" width="26" height="510" fill="#faf7eb" stroke="{TINTA}" stroke-width="5"/>')
    # escalinata
    for i in range(7):
        y = 890 + i * 30
        s.append(f'<rect x="{360 - i*40}" y="{y}" width="{304 + i*80}" height="30" fill="#e8dcc6" stroke="{TINTA}" stroke-width="4"/>')
    s.append(f'<path d="M -400 1100 L 1424 1100 L 1424 2400 L -400 2400 Z" fill="#c9b38f" stroke="{TINTA}" stroke-width="5"/>')
    for x in range(-400, 1424, 90):
        s.append(f'<path d="M {x} 1100 L {x - (512 - x) * 0.6:.0f} 1540" stroke="#b39d78" stroke-width="3"/>')
    s.append(palmera(30, 1110, 700, 40, 5))
    s.append(palmera(1000, 1110, 660, -40, 6))
    return "".join(s)


def S006():
    c = mundo_mansion()
    c += diaz(790, 1000, 0.42, "sorprendido", "cabeza", mira=-1)
    c += personaje("lance", 690, 1250, 0.6, "enfadado", "senalar", mira=1, piernas="andar")
    c += pistola(690, 1250, 0.6, pose="senalar")
    c += tommy(270, 1490, 0.95, "enfadado", "senalar", mira=1, piernas="andar")
    c += pistola(270, 1490, 0.95, pose="senalar")
    return documento(encuadre(c, 512, 1020, 1.12))


def mundo_despacho_diaz():
    s = [f'<rect width="1024" height="1536" fill="#f0dfe6"/>',
         '<rect x="0" y="0" width="1024" height="80" fill="#c23b6a"/>']
    # ventanal con los clubes de neon
    s.append("<defs>" + degradado("nocheDia", [(0, "#0c0a26"), (1, "#3a2060")]) + "</defs>")
    s.append(f'<rect x="80" y="150" width="440" height="430" fill="url(#nocheDia)" stroke="{TINTA}" stroke-width="10"/>')
    s.append(skyline(580, 23, x0=80, x1=520, hmin=100, hmax=330, colores=("#1a1640", "#241c50"), ventana="#ff7ad0", luz=0.35))
    s.append(f'<rect x="120" y="300" width="160" height="50" rx="10" fill="none" stroke="#ff4ad0" stroke-width="6"/>'
             + _texto(200, 336, "CLUB", 30, "#ff8ae0") +
             f'<rect x="330" y="380" width="160" height="50" rx="10" fill="none" stroke="#4af0ff" stroke-width="6"/>'
             + _texto(410, 416, "NEÓN", 30, "#9af6ff"))
    s.append(f'<path d="M 300 150 L 300 580" stroke="{TINTA}" stroke-width="8"/>')
    # imprenta de billetes
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             '<rect x="580" y="560" width="390" height="460" rx="14" fill="#5a606e"/>'
             '<rect x="610" y="600" width="330" height="120" fill="#3a3f4a"/>'
             '<circle cx="680" cy="660" r="44" fill="#9aa0ae"/><circle cx="870" cy="660" r="44" fill="#9aa0ae"/>'
             '<rect x="560" y="780" width="430" height="40" fill="#2b2d36"/>'
             '<rect x="620" y="860" width="80" height="40" rx="6" fill="#c0282f"/>'
             '<rect x="730" y="860" width="80" height="40" rx="6" fill="#3f7340"/></g>')
    s.append(_texto(775, 970, "IMPRENTA", 34, "#eed29d"))
    for i in range(5):
        s.append(f'<rect x="{600 + i*70}" y="{740 - (i % 2)*14}" width="62" height="34" rx="3" fill="#7cb46b" stroke="{TINTA}" stroke-width="3"/>')
    s.append(f'<path d="M -400 1040 L 1424 1040 L 1424 2400 L -400 2400 Z" fill="#faf7eb" stroke="{TINTA}" stroke-width="5"/>')
    for x in range(-400, 1424, 140):
        s.append(f'<path d="M {x} 1040 L {x - (512 - x) * 0.7:.0f} 1540" stroke="#d9cfc0" stroke-width="4"/>')
    # retrato de Diaz caido
    s.append(f'<g transform="rotate(-24 300 1400)"><rect x="210" y="1320" width="180" height="140" fill="#e8b830" stroke="{TINTA}" stroke-width="6"/>'
             '<rect x="226" y="1336" width="148" height="108" fill="#c23b6a"/></g>')
    s.append(_capa(300, 1470, 0.22, False, _bigote()).replace("translate(300 1470)", "translate(300 1505) rotate(-24)"))
    return "".join(s)


def S007():
    c = mundo_despacho_diaz()
    c += personaje("lance", 760, 1400, 0.9, "feliz", "brindar", mira=-0.7, voltear=True, objeto="copa")
    c += tommy(380, 1400, 1.0, "confiado", "jarras", mira=0.5)
    c += billetes(14, 5, 120, 1080, 920, 1500, 1.1)
    return documento(encuadre(c, 540, 1000, 1.12))


# ================================================================ traicion final

def mundo_vestibulo():
    s = ["<defs>" + degradado("parVest", [(0, "#2a1a4a"), (1, "#5a2a5a")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#parVest)"/>']
    # neon en las paredes
    s.append('<path d="M 0 200 L 1024 200" stroke="#ff4ad0" stroke-width="10"/>'
             '<path d="M 0 230 L 1024 230" stroke="#4af0ff" stroke-width="6"/>'
             + resplandor(512, 210, 520, "#ff4ad0", 0.25, "neonVest"))
    # doble escalinata
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             '<rect x="260" y="520" width="504" height="40" fill="#f4ede0"/>'
             '<path d="M 260 560 L 40 1060 L 200 1060 L 360 560 Z" fill="#c0282f"/>'
             '<path d="M 764 560 L 984 1060 L 824 1060 L 664 560 Z" fill="#c0282f"/>'
             '<path d="M 260 520 L 30 1060 M 764 520 L 994 1060" fill="none" stroke="#e8b830" stroke-width="10"/></g>')
    # lampara de arana
    s.append(f'<path d="M 512 0 L 512 300" stroke="{TINTA}" stroke-width="4"/>'
             f'<path d="M 412 300 Q 512 380 612 300 Z" fill="#e8b830" stroke="{TINTA}" stroke-width="5"/>'
             + resplandor(512, 330, 220, "#fff1c4", 0.6, "arana"))
    for dx in (-90, -45, 0, 45, 90):
        s.append(f'<circle cx="{512+dx}" cy="{300 + 40 - abs(dx)*0.3:.0f}" r="9" fill="#fff1c4" stroke="{TINTA}" stroke-width="3"/>')
    s.append(f'<path d="M -400 1060 L 1424 1060 L 1424 2400 L -400 2400 Z" fill="#e6dccb" stroke="{TINTA}" stroke-width="5"/>')
    for i, y in enumerate((1100, 1170, 1270, 1410)):
        s.append(f'<path d="M -400 {y} L 1424 {y}" stroke="#c9bca6" stroke-width="4"/>')
    s.append('<path d="M 440 1060 L 584 1060 L 760 1600 L 264 1600 Z" fill="#c0282f" opacity="0.7"/>')
    return "".join(s)


def S008():
    c = mundo_vestibulo()
    # Sonny reclama y Lance se pone a su lado, los dos apuntando
    c += personaje("sonny", 380, 1040, 0.6, "enfadado", "senalar", mira=1, voltear=False)
    c += personaje("lance", 640, 1040, 0.6, "confiado", "senalar", mira=-1, voltear=True)
    c += pistola(640, 1040, 0.6, voltear=True, pose="senalar")
    # Tommy de espaldas en primer termino (solo el contorno de la nuca)
    c += _capa(512, 1700, 1.3, False,
               '<path d="M -82 -358 A 82 82 0 0 1 82 -358 L 82 -150 L -82 -150 Z" fill="#2bb3b8"/>'
               '<rect x="-40" y="-440" width="80" height="40" fill="#eab48c"/>'
               '<ellipse cx="-112" cy="-525" rx="22" ry="32" fill="#eab48c"/>'
               '<ellipse cx="112" cy="-525" rx="22" ry="32" fill="#eab48c"/>'
               '<circle cx="0" cy="-530" r="115" fill="#5a3a22"/>'
               '<path d="M -70 -610 Q 0 -640 70 -610 M -80 -560 Q 0 -590 80 -560 M -60 -500 Q 0 -520 60 -500" fill="none" stroke="#3a2412" stroke-width="5"/>')
    c += _texto(512, 470, "¡LA PARTE!", 44, "#ffd84a", extra=f'stroke="{TINTA}" stroke-width="3"')
    return documento(encuadre(c, 512, 1000, 1.18))


def S009():
    s = ["<defs>" + degradado("cieloFin", [(0, "#0c0a26"), (0.6, "#3a2060"), (1, "#b4547a")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloFin)"/>',
         f'<circle cx="800" cy="260" r="60" fill="#efece0" stroke="{TINTA}" stroke-width="4"/>',
         resplandor(800, 260, 200, "#efece0", 0.35, "lunaFin"),
         skyline(900, 13, hmin=120, hmax=420, colores=("#1a1640", "#241c50", "#2c2060"), ventana="#ff9ae0", luz=0.4)]
    s.append('<rect x="120" y="560" width="70" height="30" rx="6" fill="none" stroke="#ff4ad0" stroke-width="5"/>'
             '<rect x="640" y="600" width="90" height="30" rx="6" fill="none" stroke="#4af0ff" stroke-width="5"/>')
    s.append(skyline(980, 29, hmin=60, hmax=200, colores=("#120f30", "#18143a"), ventana="#4af0ff", luz=0.3))
    s.append('<rect x="0" y="980" width="1024" height="80" fill="#2c3d6b"/>')
    s.append(palmera(90, 1080, 380, 30, 8))
    # azotea de la mansion
    s.append(f'<path d="M -400 1060 L 1424 1060 L 1424 2400 L -400 2400 Z" fill="#4a3a5a" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<rect x="-400" y="1040" width="1824" height="30" fill="#f4ede0" stroke="{TINTA}" stroke-width="5"/>')
    s.append(tommy(600, 1450, 0.95, "solemne", "jarras", mira=-0.4))
    s.append(_texto(512, 220, "¿LO HABRÍAS", 64, "#faf7eb", extra=f'stroke="{TINTA}" stroke-width="4"'))
    s.append(_texto(512, 300, "PERDONADO?", 64, "#ffd84a", extra=f'stroke="{TINTA}" stroke-width="4"'))
    return documento("".join(s))


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 10)}


# ================================================================ reparto

def _ficha(contenido):
    return documento('<rect width="1024" height="1536" fill="#f3efe4"/>'
                     '<ellipse cx="512" cy="1250" rx="260" ry="34" fill="#0f0e26" opacity="0.12"/>' + contenido)


REPARTO_FICHAS = {
    "tommy": lambda: _ficha(tommy(512, 1250, 1.3, "confiado", "jarras")),
    "sonny": lambda: _ficha(personaje("sonny", 512, 1250, 1.3, "confiado", "cruzados")),
    "ken": lambda: _ficha(ken(512, 1250, 1.3, "tenso", "sostener", objeto="carpeta")),
    "lance": lambda: _ficha(personaje("lance", 512, 1250, 1.3, "confiado", "abajo")),
    "diaz": lambda: _ficha(diaz(512, 1250, 1.3, "enfadado", "jarras")),
    "armados": lambda: _ficha(armado(260, 1200, 0.85, "abajo", var=0)
                              + armado(764, 1200, 0.85, "abajo", var=1)
                              + armado(512, 1280, 0.95, "sostener", var=2)
                              + pistola(512, 1280, 0.95, pose="sostener")),
}


def _escribir(nombre, svg_txt):
    svg = os.path.join(SALIDA, f"{nombre}.svg")
    with open(svg, "w", encoding="utf-8") as fh:
        fh.write(svg_txt)
    rasterizar(svg, os.path.join(SALIDA, f"{nombre}.png"))
    print(nombre, "ok")


def main(pedidos):
    os.makedirs(SALIDA, exist_ok=True)
    if not pedidos or "reparto" in pedidos:
        for n, f in REPARTO_FICHAS.items():
            _escribir(n, f())
    planos = [p for p in pedidos if p in PLANOS] if pedidos else sorted(PLANOS)
    if not pedidos:
        planos = sorted(PLANOS)
    for sid in planos:
        _escribir(sid, PLANOS[sid]())
    pngs = [os.path.join(SALIDA, f"{k}.png") for k in sorted(PLANOS)
            if os.path.exists(os.path.join(SALIDA, f"{k}.png"))]
    hoja_de_contacto(pngs, os.path.join(SALIDA, "hoja.png"), columnas=5, ancho=260)


if __name__ == "__main__":
    main(sys.argv[1:])
