"""
Los 13 planos de «La traicion que abre GTA V», dibujados en SVG.

    python herramientas/ilustrador/gta_v_traicion.py            # todos
    python herramientas/ilustrador/gta_v_traicion.py S003 S007  # algunos

Salida: data/ilustraciones/la_traicion_que_abre_gta_v/S0xx.svg y .png, mas
hoja.png con todos los planos para revisarlos de un vistazo.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import (TINTA, W, H, personaje, degradado, resplandor, copos,  # noqa: E402
                    arbol_seco, palmera, skyline, ladrillos, encuadre, documento,
                    rasterizar, hoja_de_contacto)

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(RAIZ, "data", "ilustraciones", "la_traicion_que_abre_gta_v")


def _texto(x, y, t, tam, color, fuente="Arial Black, Arial", ancla="middle", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fuente}" font-size="{tam}" '
            f'font-weight="900" fill="{color}" text-anchor="{ancla}" {extra}>{t}</text>')


# ================================================================ cementerio

def _lapida(x, y, w, h, semilla, cruz=False):
    rnd = random.Random(semilla)
    gris = rnd.choice(["#8e96a8", "#7f889c", "#99a0b2"])
    if cruz:
        g = (f'<path d="M {x-w*0.14} {y-h} L {x+w*0.14} {y-h} L {x+w*0.14} {y-h*0.72} L {x+w*0.45} {y-h*0.72} '
             f'L {x+w*0.45} {y-h*0.48} L {x+w*0.14} {y-h*0.48} L {x+w*0.14} {y} L {x-w*0.14} {y} '
             f'L {x-w*0.14} {y-h*0.48} L {x-w*0.45} {y-h*0.48} L {x-w*0.45} {y-h*0.72} L {x-w*0.14} {y-h*0.72} Z" '
             f'fill="{gris}" stroke="{TINTA}" stroke-width="4"/>')
    else:
        g = (f'<path d="M {x-w/2} {y} L {x-w/2} {y-h+w/2} A {w/2} {w/2} 0 0 1 {x+w/2} {y-h+w/2} L {x+w/2} {y} Z" '
             f'fill="{gris}" stroke="{TINTA}" stroke-width="4"/>'
             f'<path d="M {x+w*0.18} {y-2} L {x+w*0.18} {y-h+w*0.62}" stroke="{TINTA}" stroke-opacity="0.18" stroke-width="{w*0.3}"/>'
             f'<path d="M {x-w*0.42} {y-h+w*0.35} Q {x} {y-h-w*0.08} {x+w*0.42} {y-h+w*0.35} Q {x} {y-h+w*0.2} {x-w*0.42} {y-h+w*0.35} Z" fill="#faf7eb"/>')
    return g + f'<ellipse cx="{x}" cy="{y}" rx="{w*0.75}" ry="{w*0.16}" fill="#eef2f8"/>'


def mundo_cementerio():
    s = ["<defs>" + degradado("cieloCem", [(0, "#26345a"), (0.6, "#7d8db0")]) +
         degradado("nieveCem", [(0, "#c3cee3"), (1, "#faf7eb")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloCem)"/>',
         resplandor(790, 300, 220, "#f3efe0", 0.35, "lunaCem"),
         f'<circle cx="790" cy="300" r="64" fill="#efece0" stroke="{TINTA}" stroke-width="4"/>',
         '<path d="M 0 770 Q 200 690 420 740 T 820 720 T 1024 735 L 1024 1000 L 0 1000 Z" fill="#5d6c8f"/>',
         # iglesia en la colina
         f'<g stroke="{TINTA}" stroke-width="4" fill="#3a4565">'
         '<rect x="820" y="640" width="120" height="100"/><path d="M 810 640 L 880 590 L 950 640 Z"/>'
         '<rect x="850" y="540" width="40" height="100"/><path d="M 842 540 L 870 495 L 898 540 Z"/></g>'
         '<rect x="862" y="670" width="16" height="24" fill="#eed29d"/><rect x="902" y="670" width="16" height="24" fill="#eed29d"/>'
         f'<path d="M 870 470 L 870 500 M 860 482 L 880 482" stroke="{TINTA}" stroke-width="4"/>',
         '<path d="M 0 850 Q 260 790 520 840 T 1024 820 L 1024 1000 L 0 1000 Z" fill="#4a5878"/>',
         f'<path d="M -10 890 Q 512 860 1034 890 L 1424 2400 L -400 2400 Z" fill="url(#nieveCem)" stroke="{TINTA}" stroke-width="5"/>',
         arbol_seco(120, 1010, 640, 3),
         arbol_seco(960, 960, 480, 11),
         ]
    # verja
    verja = [f'<path d="M 0 905 L 1024 905 M 0 935 L 1024 935" stroke="#2a2c40" stroke-width="5"/>']
    for x in range(10, 1024, 34):
        verja.append(f'<path d="M {x} 950 L {x} 890 M {x-6} 896 L {x} 884 L {x+6} 896" stroke="#2a2c40" stroke-width="4" fill="none"/>')
    s.append("".join(verja))
    # filas de lapidas en perspectiva
    rnd = random.Random(5)
    for x in range(60, 1000, 95):
        s.append(_lapida(x + rnd.randint(-15, 15), 985, 30, 40, x, cruz=rnd.random() < 0.3))
    for x in (90, 250, 560, 700, 880):
        s.append(_lapida(x + rnd.randint(-20, 20), 1080, 56, 74, x + 1, cruz=rnd.random() < 0.3))
    s.append(_lapida(90, 1260, 96, 130, 77, cruz=True))
    s.append(_lapida(940, 1290, 100, 136, 78))
    # cuervos
    for cx, cy in ((180, 640), (230, 700), (900, 610)):
        s.append(f'<path d="M {cx-16} {cy} Q {cx-8} {cy-10} {cx} {cy} Q {cx+8} {cy-10} {cx+16} {cy}" '
                 f'stroke="{TINTA}" stroke-width="4" fill="none"/>')
    # la tumba de Michael Townley
    s.append(f'<ellipse cx="400" cy="1330" rx="200" ry="56" fill="#e6ecf5" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<path d="M 290 1220 L 290 1010 A 110 110 0 0 1 510 1010 L 510 1220 Z" fill="#9aa2b4" stroke="{TINTA}" stroke-width="6"/>')
    s.append(f'<path d="M 470 1215 L 470 1000" stroke="{TINTA}" stroke-opacity="0.15" stroke-width="40"/>')
    s.append('<path d="M 300 960 Q 400 880 500 960 Q 400 930 300 960 Z" fill="#faf7eb"/>')
    s.append(_texto(400, 1050, "MICHAEL", 36, "#3f4659", "Georgia, serif"))
    s.append(_texto(400, 1095, "TOWNLEY", 36, "#3f4659", "Georgia, serif"))
    s.append(_texto(400, 1140, "1965 – 2004", 26, "#3f4659", "Georgia, serif"))
    s.append(f'<path d="M 330 1170 L 470 1170" stroke="#3f4659" stroke-width="3"/>')
    for fx in (340, 370, 445):
        s.append(f'<path d="M {fx} 1300 L {fx+6} 1262" stroke="#4a6b3a" stroke-width="4"/>'
                 f'<circle cx="{fx+6}" cy="1258" r="9" fill="#a3343f" stroke="{TINTA}" stroke-width="3"/>')
    # pala clavada
    s.append(f'<g stroke="{TINTA}" stroke-width="5"><path d="M 560 1320 L 600 1110" stroke="#6b4228" stroke-width="12"/>'
             f'<path d="M 545 1300 L 580 1310 L 570 1370 L 535 1360 Z" fill="#8a919f"/></g>')
    # huellas hasta Michael
    for i in range(7):
        s.append(f'<ellipse cx="{1000-i*50}" cy="{1440-i*14}" rx="12" ry="6" fill="{TINTA}" opacity="0.18"/>')
    s.append(personaje("michael", 720, 1370, 0.62, "solemne", "abajo", mira=-1))
    s.append(copos(140, 1, rmin=2, rmax=5))
    return "".join(s)


def S001():
    return documento(mundo_cementerio())


# ================================================================ banco

def _coche_policia(x, y, voltear=False):
    t = f'translate({x} {y}) scale({-1 if voltear else 1} 1)'
    return (f'<g transform="{t}" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            '<path d="M -200 0 L -200 -80 L -120 -86 L -70 -150 L 110 -150 L 160 -86 L 220 -80 L 220 0 Z" fill="#faf7eb"/>'
            '<path d="M -200 -40 L 220 -40 L 220 0 L -200 0 Z" fill="#182b5c"/>'
            '<path d="M -55 -140 L 30 -140 L 30 -90 L -100 -90 Z M 45 -140 L 100 -140 L 140 -90 L 45 -90 Z" fill="#34528c"/>'
            '<rect x="-30" y="-172" width="40" height="22" rx="6" fill="#ff4a5a"/>'
            '<rect x="12" y="-172" width="40" height="22" rx="6" fill="#4aa3ff"/>'
            '<circle cx="-120" cy="0" r="36" fill="#1b1a22"/><circle cx="-120" cy="0" r="14" fill="#8a919f"/>'
            '<circle cx="140" cy="0" r="36" fill="#1b1a22"/><circle cx="140" cy="0" r="14" fill="#8a919f"/>'
            '</g>')


def mundo_banco(billetes=False):
    s = ["<defs>" + degradado("cieloBan", [(0, "#10172f"), (1, "#2c3d6b")]) +
         degradado("piedraBan", [(0, "#9ba1b2"), (1, "#6f7689")]) +
         degradado("nieveBan", [(0, "#cfd7e8"), (1, "#f4f2ea")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloBan)"/>',
         skyline(420, 21, hmin=60, hmax=220, colores=("#1a2448", "#202b52"), luz=0.2),
         ]
    # fachada
    s.append(f'<g stroke="{TINTA}" stroke-width="6">'
             '<rect x="30" y="300" width="964" height="720" fill="#5e6478"/>'
             '<path d="M 10 300 L 512 150 L 1014 300 Z" fill="url(#piedraBan)"/>'
             '<path d="M 140 285 L 512 180 L 884 285 Z" fill="#7d8497"/>'
             '<rect x="0" y="300" width="1024" height="44" fill="#a3a9b9"/>'
             '<rect x="40" y="344" width="944" height="58" fill="#2f3550"/></g>')
    s.append(_texto(512, 386, "BANCO DE LUDENDORFF", 34, "#eed29d", extra='letter-spacing="5"'))
    # ventanas y puerta entre columnas
    for x in (180, 330, 630, 780):
        s.append(f'<g stroke="{TINTA}" stroke-width="5"><path d="M {x} 820 L {x} 560 A 45 45 0 0 1 {x+90} 560 L {x+90} 820 Z" fill="#22335e"/>'
                 f'<path d="M {x+45} 520 L {x+45} 820 M {x} 660 L {x+90} 660" fill="none"/></g>'
                 f'<path d="M {x+8} 600 L {x+30} 560 L {x+30} 650 L {x+8} 650 Z" fill="#ffffff" opacity="0.1"/>')
    s.append(f'<g stroke="{TINTA}" stroke-width="6"><path d="M 452 900 L 452 640 A 60 60 0 0 1 572 640 L 572 900 Z" fill="#3b2a22"/>'
             '<path d="M 512 580 L 512 900" fill="none"/></g>'
             '<circle cx="498" cy="770" r="7" fill="#eed29d"/><circle cx="526" cy="770" r="7" fill="#eed29d"/>')
    # columnas
    for x in (90, 260, 410, 550, 700, 870):
        s.append(f'<g stroke="{TINTA}" stroke-width="5"><rect x="{x}" y="420" width="64" height="480" fill="#a3a9b9"/>'
                 f'<rect x="{x-10}" y="402" width="84" height="24" fill="#b3b9c8"/><rect x="{x-10}" y="890" width="84" height="20" fill="#b3b9c8"/>'
                 f'<path d="M {x+16} 430 L {x+16} 888 M {x+32} 430 L {x+32} 888 M {x+48} 430 L {x+48} 888" stroke-width="2" stroke-opacity="0.5"/></g>'
                 f'<path d="M {x-12} 404 Q {x+32} 384 {x+76} 404 Z" fill="#faf7eb"/>')
    s.append('<path d="M 0 300 Q 512 282 1024 300 L 1024 306 L 0 306 Z" fill="#faf7eb"/>')
    # escalones
    for i, y in enumerate((910, 945, 980)):
        s.append(f'<rect x="{60-i*30}" y="{y}" width="{904+i*60}" height="35" fill="#8e94a6" stroke="{TINTA}" stroke-width="5"/>'
                 f'<path d="M {60-i*30} {y+2} L {964+i*30} {y+2}" stroke="#faf7eb" stroke-width="7"/>')
    # calle nevada
    s.append(f'<path d="M -400 1015 L 1424 1015 L 1424 2400 L -400 2400 Z" fill="url(#nieveBan)" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<path d="M 380 1015 L 140 1546 M 470 1015 L 330 1546 M 560 1015 L 700 1546 M 650 1015 L 900 1546" '
             f'stroke="#9aa6bd" stroke-width="6" opacity="0.6"/>')
    # farola
    s.append(f'<g stroke="{TINTA}" stroke-width="5"><rect x="30" y="560" width="14" height="460" fill="#2a2c40"/>'
             f'<path d="M 14 560 L 60 560 L 52 520 L 22 520 Z" fill="#2a2c40"/></g>')
    s.append(resplandor(37, 560, 160, "#ffd98a", 0.75, "farola"))
    # coches patrulla y luces
    s.append(_coche_policia(150, 1150))
    s.append(_coche_policia(900, 1120, voltear=True))
    s.append(resplandor(140, 975, 300, "#ff4a5a", 0.75, "rojoBan"))
    s.append(resplandor(910, 945, 300, "#4aa3ff", 0.75, "azulBan"))
    s.append('<rect width="1024" height="1536" fill="#ff4a5a" opacity="0.05"/>')
    if billetes:
        rnd = random.Random(4)
        for _ in range(16):
            bx, by, a = rnd.randint(60, 960), rnd.randint(1300, 1520), rnd.randint(-40, 40)
            s.append(f'<rect x="{bx}" y="{by}" width="58" height="28" rx="3" fill="#7cb46b" stroke="{TINTA}" '
                     f'stroke-width="3" transform="rotate({a} {bx} {by})"/>')
    return "".join(s)


def S002():
    c = mundo_banco()
    c += personaje("brad", 318, 1530, 0.95, "tenso", "bolsa", mira=0.4, objeto="bolsa")
    c += personaje("trevor", 706, 1530, 0.95, "enfadado", "bolsa", mira=-0.4, objeto="bolsa")
    c += personaje("michael", 512, 1555, 1.0, "tenso", "bolsa", mira=0, objeto="bolsa")
    c += copos(110, 2, rmin=2, rmax=6)
    return documento(encuadre(c, 512, 1130, 1.3))


def S003():
    c = mundo_banco(billetes=True)
    c += personaje("trevor", 760, 1100, 0.3, "sorprendido", "correr", mira=1, voltear=True, piernas="correr")
    c += personaje("michael", 470, 1560, 1.0, "dolor", "costado", mira=0)
    c += copos(60, 3, rmin=4, rmax=9)
    return documento(encuadre(c, 540, 1160, 1.75))


# ================================================================ despacho FIB

def mundo_despacho(variante):
    s = ["<defs>" + degradado("nocheDes", [(0, "#14204a"), (1, "#34528c")]) +
         degradado("moquetaDes", [(0, "#2f374f"), (1, "#454f6e")]) + "</defs>",
         '<rect width="1024" height="1536" fill="#4a2c1a"/>']
    for x in range(0, 1024, 86):
        s.append(f'<rect x="{x}" y="0" width="86" height="1060" fill="{"#55331f" if (x//86) % 2 else "#4a2c1a"}" '
                 f'stroke="#2e1a0e" stroke-width="3"/>')
    s.append(f'<rect x="0" y="0" width="1024" height="110" fill="#2e1a0e"/>'
             f'<rect x="300" y="40" width="420" height="30" rx="6" fill="#fff3c4" stroke="{TINTA}" stroke-width="4"/>'
             f'<rect x="0" y="760" width="1024" height="26" fill="#6b4228" stroke="{TINTA}" stroke-width="4"/>')
    for x in range(30, 1024, 172):
        s.append(f'<rect x="{x}" y="815" width="130" height="200" rx="6" fill="none" stroke="#2e1a0e" stroke-width="5"/>')
    # ventanal con la ciudad de noche
    s.append(f'<rect x="590" y="170" width="390" height="560" fill="url(#nocheDes)"/>')
    s.append(skyline(730, 31, x0=590, x1=980, hmin=120, hmax=420, luz=0.45))
    s.append(f'<circle cx="900" cy="250" r="30" fill="#efece0"/>')
    s.append(f'<g stroke="#2a1a10" stroke-width="16" fill="none"><rect x="590" y="170" width="390" height="560"/>'
             f'<path d="M 785 170 L 785 730 M 590 450 L 980 450"/></g>'
             f'<rect x="582" y="162" width="406" height="576" fill="none" stroke="{TINTA}" stroke-width="5"/>')
    s.append('<path d="M 610 190 L 680 190 L 610 330 Z" fill="#ffffff" opacity="0.12"/>')
    # sello del FIB
    s.append(f'<g stroke="{TINTA}" stroke-width="5"><circle cx="300" cy="400" r="130" fill="#c9a24a"/>'
             f'<circle cx="300" cy="400" r="104" fill="#182b5c"/></g>'
             '<path d="M 300 318 L 318 362 L 364 362 L 327 390 L 341 436 L 300 408 L 259 436 L 273 390 L 236 362 L 282 362 Z" '
             'fill="#c9a24a" opacity="0.35"/>')
    s.append(_texto(300, 428, "FIB", 78, "#faf7eb"))
    for i in range(24):
        import math
        a = i / 24 * 2 * math.pi
        s.append(f'<circle cx="{300+117*math.cos(a):.0f}" cy="{400+117*math.sin(a):.0f}" r="4" fill="#182b5c"/>')
    # archivador y planta
    s.append(f'<g stroke="{TINTA}" stroke-width="5"><rect x="40" y="800" width="150" height="270" fill="#7f889c"/>'
             '<path d="M 40 890 L 190 890 M 40 980 L 190 980" fill="none"/>'
             '<rect x="95" y="840" width="40" height="12" rx="4" fill="#c9ccd6"/><rect x="95" y="930" width="40" height="12" rx="4" fill="#c9ccd6"/>'
             '<rect x="95" y="1020" width="40" height="12" rx="4" fill="#c9ccd6"/></g>')
    s.append(f'<g stroke="{TINTA}" stroke-width="4"><path d="M 60 800 Q 40 700 90 650 Q 100 730 110 800 Z" fill="#3f7340"/>'
             '<path d="M 120 800 Q 150 690 190 680 Q 170 760 150 800 Z" fill="#4f8a4b"/>'
             '<path d="M 90 800 Q 110 640 130 620 Q 135 720 125 800 Z" fill="#5d9a52"/></g>')
    # suelo
    s.append(f'<path d="M -400 1060 L 1424 1060 L 1424 2400 L -400 2400 Z" fill="url(#moquetaDes)" stroke="{TINTA}" stroke-width="5"/>')
    for x in range(-600, 1700, 150):
        s.append(f'<path d="M 512 1060 L {x} 1546" stroke="#262d44" stroke-width="3" opacity="0.5"/>')
    return "".join(s)


def _escritorio(y_top=1080):
    return (f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
            f'<path d="M 150 {y_top} L 874 {y_top} L 930 {y_top+70} L 94 {y_top+70} Z" fill="#7a4b2e"/>'
            f'<rect x="94" y="{y_top+70}" width="836" height="330" fill="#5a361f"/>'
            f'<rect x="140" y="{y_top+110}" width="330" height="250" rx="6" fill="none" stroke="#3a2012"/>'
            f'<rect x="554" y="{y_top+110}" width="330" height="250" rx="6" fill="none" stroke="#3a2012"/>'
            f'</g>')


def _cosas_escritorio(y_top=1080):
    return (f'<g stroke="{TINTA}" stroke-width="4">'
            f'<path d="M 360 {y_top+12} L 560 {y_top+8} L 572 {y_top+60} L 350 {y_top+64} Z" fill="#faf7eb"/>'
            f'<path d="M 380 {y_top+26} L 540 {y_top+24} M 382 {y_top+38} L 520 {y_top+36}" stroke-width="3"/>'
            f'<path d="M 450 {y_top+52} Q 480 {y_top+40} 510 {y_top+52}" stroke="#182b5c" stroke-width="3" fill="none"/>'
            f'<path d="M 640 {y_top+20} L 750 {y_top+16} L 756 {y_top+56} L 634 {y_top+60} Z" fill="#d9b26a"/>'
            f'<path d="M 220 {y_top-70} L 260 {y_top-70} L 250 {y_top+20} L 230 {y_top+20} Z" fill="#c9a24a"/>'
            f'<path d="M 180 {y_top-70} Q 240 {y_top-130} 300 {y_top-70} Z" fill="#2f6b4a"/>'
            f'<rect x="800" y="{y_top+4}" width="38" height="46" rx="6" fill="#faf7eb"/></g>'
            + resplandor(240, y_top - 40, 170, "#ffe7a3", 0.5, f"lampara{y_top}")
            + f'<g transform="rotate(-10 470 {y_top+30})">{_texto(470, y_top+92, "CONFIDENCIAL", 22, "#b3202a")}</g>')


def S004():
    c = mundo_despacho("firma")
    c += f'<rect x="355" y="700" width="210" height="420" rx="60" fill="#2b1b14" stroke="{TINTA}" stroke-width="6"/>'
    c += personaje("michael", 455, 1370, 0.95, "tenso", "escribir", mira=0.3, objeto="boli")
    c += personaje("dave", 720, 1330, 0.95, "confiado", "cruzados", mira=-1)
    c += _escritorio() + _cosas_escritorio()
    return documento(encuadre(c, 570, 960, 1.45))


def S005():
    c = mundo_despacho("entrega")
    c += _escritorio(1010)
    c += _cosas_escritorio(1010)
    c += personaje("michael", 360, 1470, 0.78, "tenso", "entregar", mira=1, objeto="carpeta")
    c += personaje("dave", 690, 1470, 0.78, "confiado", "entregar", mira=-1, voltear=True)
    return documento(c)


# ================================================================ mansion

def mundo_mansion():
    s = ["<defs>" + degradado("cieloMan", [(0, "#5aa8e0"), (1, "#d4ecf6")]) +
         degradado("piscina", [(0, "#5cc4e6"), (1, "#2f8fc0")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#cieloMan)"/>',
         resplandor(860, 200, 230, "#fff6cf", 0.9, "solMan"),
         f'<circle cx="860" cy="200" r="66" fill="#fff3c4" stroke="{TINTA}" stroke-width="4"/>']
    for cx, cy, k in ((180, 170, 1.0), (560, 120, 0.8)):
        s.append(f'<g transform="translate({cx} {cy}) scale({k})" fill="#ffffff" stroke="{TINTA}" stroke-width="4">'
                 '<path d="M -90 20 Q -100 -20 -60 -24 Q -50 -60 -10 -54 Q 20 -80 50 -50 Q 96 -50 92 -10 Q 110 20 80 24 Z"/></g>')
    s.append('<path d="M 0 640 Q 180 520 380 590 Q 560 500 760 580 Q 900 530 1024 570 L 1024 900 L 0 900 Z" fill="#9cb98a"/>')
    s.append(_texto(300, 590, "VINEWOOD", 40, "#faf7eb", extra='letter-spacing="8" stroke="#0f0e26" stroke-width="2"'))
    s.append('<path d="M 0 720 Q 300 650 600 700 Q 820 660 1024 690 L 1024 900 L 0 900 Z" fill="#86a874"/>')
    # villa moderna
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             '<rect x="90" y="470" width="934" height="460" fill="#f4efe3"/>'
             '<rect x="60" y="440" width="964" height="40" fill="#8a5a35"/>'
             '<rect x="420" y="300" width="604" height="160" fill="#f4efe3"/>'
             '<rect x="390" y="280" width="634" height="30" fill="#8a5a35"/>'
             '<rect x="470" y="330" width="500" height="110" fill="#7fb3d5"/>'
             '<rect x="140" y="540" width="380" height="350" fill="#7fb3d5"/>'
             '<rect x="580" y="540" width="400" height="350" fill="#7fb3d5"/>'
             '<path d="M 330 540 L 330 890 M 780 540 L 780 890 M 720 330 L 720 440" fill="none" stroke-width="5"/>'
             '<rect x="90" y="470" width="40" height="460" fill="#d8c7a6"/></g>')
    for x0 in (160, 600, 490):
        s.append(f'<path d="M {x0} 560 L {x0+60} 560 L {x0+10} 700 L {x0} 700 Z" fill="#ffffff" opacity="0.3"/>')
    s.append(palmera(60, 980, 640, 60, 1))
    s.append(palmera(990, 960, 560, -70, 2))
    # terraza
    s.append(f'<path d="M -400 930 L 1424 930 L 1424 2400 L -400 2400 Z" fill="#eadfca" stroke="{TINTA}" stroke-width="5"/>')
    for x in range(-600, 1700, 120):
        s.append(f'<path d="M 512 930 L {x} 1546" stroke="#cdbf9f" stroke-width="3"/>')
    for y in (980, 1050, 1150, 1290, 1470):
        s.append(f'<path d="M 0 {y} L 1024 {y}" stroke="#cdbf9f" stroke-width="3"/>')
    # piscina
    s.append(f'<path d="M 90 1060 L 934 1060 L 1010 1330 L 14 1330 Z" fill="url(#piscina)" stroke="#faf7eb" stroke-width="16"/>'
             f'<path d="M 78 1050 L 946 1050 L 1026 1342 L -2 1342 Z" fill="none" stroke="{TINTA}" stroke-width="5"/>')
    rnd = random.Random(9)
    for _ in range(18):
        x, y = rnd.randint(120, 900), rnd.randint(1090, 1310)
        s.append(f'<path d="M {x} {y} q 14 -8 28 0 t 28 0" stroke="#e8f8ff" stroke-width="4" fill="none" opacity="0.8"/>')
    # tumbona y sombrilla
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             '<path d="M 120 990 L 130 760" stroke="#faf7eb" stroke-width="10"/>'
             '<path d="M -20 790 Q 130 680 280 790 Z" fill="#e8505b"/>'
             '<path d="M 60 790 Q 130 700 200 790 Z" fill="#faf7eb"/>'
             '<path d="M 800 1000 L 1000 1000 L 1010 1030 L 790 1030 Z" fill="#faf7eb"/>'
             '<path d="M 800 1000 L 760 950 L 790 940 L 830 1000 Z" fill="#faf7eb"/>'
             '<path d="M 806 1002 L 996 1002 L 1000 1018 L 800 1018 Z" fill="#4f8fd0"/></g>')
    return "".join(s)


def S006():
    c = mundo_mansion()
    c += personaje("michael_casual", 560, 1520, 1.05, "feliz", "brindar", mira=0, objeto="copa", extras=("gafas",))
    return documento(encuadre(c, 560, 1060, 1.25))


def S007():
    c = mundo_mansion()
    c += personaje("michael_casual", 560, 1520, 1.05, "feliz", "brindar", mira=0, objeto="copa", extras=("gafas",))
    return documento(encuadre(c, 580, 960, 1.95))


# ================================================================ trailer

def mundo_trailer(puerta_abierta=False):
    s = ["<defs>" + degradado("desierto", [(0, "#f6c47a"), (1, "#f2e1b0")]) + "</defs>",
         '<rect x="-400" width="1824" height="2400" fill="#8a5a35"/>']
    for y in range(140, 1080, 52):
        s.append(f'<path d="M 0 {y} L 1024 {y}" stroke="#6b4228" stroke-width="4"/>')
    s.append(f'<rect x="0" y="0" width="1024" height="140" fill="#5c3a22" stroke="{TINTA}" stroke-width="5"/>')
    # ventana con desierto
    s.append(f'<rect x="70" y="290" width="270" height="230" fill="url(#desierto)" stroke="{TINTA}" stroke-width="10"/>'
             '<path d="M 76 450 Q 160 420 240 445 T 334 440 L 334 514 L 76 514 Z" fill="#d9a066"/>'
             f'<circle cx="270" cy="350" r="28" fill="#fff3c4" stroke="{TINTA}" stroke-width="3"/>'
             f'<path d="M 130 470 L 130 400 M 130 430 L 110 430 L 110 410 M 130 420 L 150 420 L 150 400" stroke="#3f7340" stroke-width="12" stroke-linecap="round" fill="none"/>'
             f'<path d="M 60 280 L 120 280 L 110 540 L 64 540 Z M 290 280 L 350 280 L 346 540 L 300 520 Z" fill="#c9b36a" stroke="{TINTA}" stroke-width="4"/>')
    # poster torcido
    s.append(f'<g transform="rotate(7 470 360)"><rect x="400" y="260" width="150" height="200" fill="#e8dcc0" stroke="{TINTA}" stroke-width="5"/>'
             f'<circle cx="475" cy="340" r="40" fill="#c9502f" stroke="{TINTA}" stroke-width="4"/>'
             f'{_texto(475, 430, "SANDY", 26, "#5c341e")}{_texto(475, 452, "SHORES", 20, "#5c341e")}</g>')
    # bombilla
    s.append(f'<path d="M 520 140 L 520 220" stroke="{TINTA}" stroke-width="4"/>'
             + resplandor(520, 240, 240, "#ffe7a3", 0.6, "bombilla") +
             f'<circle cx="520" cy="240" r="22" fill="#fff3c4" stroke="{TINTA}" stroke-width="4"/>')
    if puerta_abierta:
        s.append(f'<rect x="830" y="520" width="194" height="560" fill="url(#desierto)" stroke="{TINTA}" stroke-width="8"/>'
                 '<path d="M 834 900 Q 920 870 1020 890 L 1020 1076 L 834 1076 Z" fill="#d9a066"/>'
                 f'<g stroke="{TINTA}" stroke-width="5" stroke-linejoin="round">'
                 '<path d="M 870 1000 L 870 950 L 920 950 L 940 915 L 1000 915 L 1010 950 L 1024 950 L 1024 1000 Z" fill="#b3202a"/>'
                 '<circle cx="900" cy="1000" r="20" fill="#1b1a22"/><circle cx="1000" cy="1000" r="20" fill="#1b1a22"/></g>'
                 f'<path d="M 830 520 L 740 560 L 740 1110 L 830 1080 Z" fill="#a06b42" stroke="{TINTA}" stroke-width="6"/>')
    else:
        s.append(f'<rect x="850" y="520" width="174" height="560" fill="#a06b42" stroke="{TINTA}" stroke-width="6"/>'
                 f'<circle cx="875" cy="800" r="10" fill="#c9a24a" stroke="{TINTA}" stroke-width="3"/>')
    # suelo de linoleo
    s.append(f'<path d="M -400 1080 L 1424 1080 L 1424 2400 L -400 2400 Z" fill="#c9b98f" stroke="{TINTA}" stroke-width="5"/>')
    for x in range(-900, 2000, 110):
        s.append(f'<path d="M 512 760 L {x} 1546" stroke="#a8966b" stroke-width="4" clip-path="url(#sueloTr)"/>')
    for y in (1120, 1180, 1260, 1370, 1510):
        s.append(f'<path d="M 0 {y} L 1024 {y}" stroke="#a8966b" stroke-width="4"/>')
    s.insert(0, '<defs><clipPath id="sueloTr"><rect x="0" y="1080" width="1024" height="456"/></clipPath></defs>')
    # sofa
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             '<rect x="40" y="830" width="380" height="170" rx="40" fill="#7a7a3e"/>'
             '<rect x="20" y="960" width="420" height="140" rx="30" fill="#8a8a48"/>'
             '<rect x="0" y="900" width="70" height="200" rx="30" fill="#6b6b35"/>'
             '<rect x="390" y="900" width="70" height="200" rx="30" fill="#6b6b35"/></g>'
             '<ellipse cx="180" cy="1010" rx="40" ry="14" fill="#5c341e" opacity="0.4"/>')
    # tele CRT
    tx = 560 if puerta_abierta else 600
    s.append(f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
             f'<rect x="{tx-10}" y="980" width="240" height="120" fill="#a06b42"/>'
             f'<rect x="{tx}" y="760" width="220" height="220" rx="20" fill="#4a4a4a"/>'
             f'<rect x="{tx+18}" y="778" width="184" height="150" rx="14" fill="#2f5fa3"/>'
             f'<path d="M {tx+80} 760 L {tx+40} 700 M {tx+140} 760 L {tx+180} 700" fill="none"/></g>'
             f'<circle cx="{tx+110}" cy="840" r="26" fill="#f0cbb1" stroke="{TINTA}" stroke-width="3"/>'
             f'<rect x="{tx+80}" y="866" width="60" height="40" rx="18" fill="#23252e" stroke="{TINTA}" stroke-width="3"/>'
             f'<rect x="{tx+18}" y="890" width="184" height="38" fill="#b3202a"/>'
             + _texto(tx + 110, 908, "ÚLTIMA HORA", 15, "#faf7eb") + _texto(tx + 110, 923, "ATRACO EN JOYERÍA", 11, "#faf7eb")
             + resplandor(tx + 110, 850, 260, "#7fb3ff", 0.35, "teleTr"))
    # latas y caja de pizza
    s.append(f'<g stroke="{TINTA}" stroke-width="4">'
             '<rect x="480" y="1320" width="30" height="46" rx="6" fill="#c9c9c9"/>'
             '<rect x="210" y="1430" width="46" height="30" rx="6" fill="#c9c9c9" transform="rotate(20 230 1445)"/>'
             '<rect x="880" y="1380" width="30" height="46" rx="6" fill="#c9c9c9"/>'
             '<path d="M 60 1260 L 260 1240 L 290 1320 L 80 1345 Z" fill="#e0c38f"/></g>')
    return "".join(s)


def S008():
    c = mundo_trailer()
    c += personaje("trevor", 400, 1420, 0.95, "sorprendido", "senalar", mira=1)
    return documento(encuadre(c, 470, 1130, 1.4))


def S009():
    c = mundo_trailer(puerta_abierta=True)
    c += personaje("trevor", 640, 1400, 0.9, "enfadado", "sostener", mira=1, objeto="cerveza", piernas="andar")
    return documento(encuadre(c, 610, 1080, 1.35))


# ================================================================ guarida

def mundo_guarida(bolsas=False):
    s = [ladrillos(0, 0, 1024, 1060, 8),
         f'<rect x="0" y="130" width="1024" height="34" fill="#3a3f4a" stroke="{TINTA}" stroke-width="5"/>',
         f'<rect x="40" y="0" width="40" height="1060" fill="#3a3f4a" stroke="{TINTA}" stroke-width="5"/>',
         f'<rect x="944" y="0" width="40" height="1060" fill="#3a3f4a" stroke="{TINTA}" stroke-width="5"/>']
    # ventanal industrial
    s.append(f'<rect x="200" y="190" width="624" height="190" fill="#9fb8d0" stroke="{TINTA}" stroke-width="8"/>')
    for x in range(200, 824, 78):
        s.append(f'<path d="M {x} 190 L {x} 380" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<path d="M 200 285 L 824 285" stroke="{TINTA}" stroke-width="5"/>')
    s.append('<path d="M 240 380 L 420 380 L 600 1060 L 300 1060 Z" fill="#ffffff" opacity="0.07"/>')
    # tablero de corcho con el plan
    s.append(f'<rect x="300" y="430" width="424" height="270" fill="#b8824f" stroke="{TINTA}" stroke-width="6"/>')
    rnd = random.Random(12)
    pins = []
    for i, (px, py) in enumerate(((340, 460), (470, 470), (600, 455), (360, 590), (520, 600), (640, 580))):
        a = rnd.randint(-8, 8)
        s.append(f'<g transform="rotate({a} {px+40} {py+45})"><rect x="{px}" y="{py}" width="80" height="90" fill="#faf7eb" stroke="{TINTA}" stroke-width="3"/>'
                 f'<circle cx="{px+40}" cy="{py+38}" r="18" fill="#c9ccd6" stroke="{TINTA}" stroke-width="2"/></g>')
        pins.append((px + 40, py + 8))
    s.append('<path d="M ' + " L ".join(f"{x} {y}" for x, y in pins) + '" stroke="#c0282f" stroke-width="3" fill="none"/>')
    for x, y in pins:
        s.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#c0282f" stroke="{TINTA}" stroke-width="2"/>')
    s.append(f'<rect x="420" y="660" width="184" height="34" fill="#faf7eb" stroke="{TINTA}" stroke-width="3"/>'
             + _texto(512, 686, "EL GOLPE", 24, "#0f0e26"))
    # lamparas colgantes
    for lx in (300, 724):
        s.append(f'<path d="M {lx} 164 L {lx} 380" stroke="{TINTA}" stroke-width="4"/>'
                 f'<path d="M {lx-60} 440 L {lx-24} 380 L {lx+24} 380 L {lx+60} 440 Z" fill="#3f6e52" stroke="{TINTA}" stroke-width="5"/>'
                 f'<path d="M {lx-60} 440 L {lx+60} 440 L {lx+190} 1080 L {lx-190} 1080 Z" fill="#ffe7a3" opacity="0.14"/>')
    # cajas y bidones
    s.append(f'<g stroke="{TINTA}" stroke-width="5">'
             '<rect x="60" y="820" width="180" height="160" fill="#a87a4a"/><rect x="90" y="680" width="140" height="140" fill="#b88a56"/>'
             '<path d="M 60 820 L 240 980 M 240 820 L 60 980" stroke-width="3"/>'
             '<rect x="820" y="830" width="90" height="150" rx="10" fill="#b8424a"/><rect x="900" y="850" width="90" height="130" rx="10" fill="#b8424a"/>'
             '<path d="M 820 870 L 910 870 M 820 940 L 910 940" stroke-width="3"/></g>')
    # suelo de hormigon
    s.append(f'<path d="M -400 1060 L 1424 1060 L 1424 2400 L -400 2400 Z" fill="#8f949c" stroke="{TINTA}" stroke-width="5"/>'
             '<ellipse cx="250" cy="1400" rx="110" ry="26" fill="#6f747c" opacity="0.5"/>'
             '<ellipse cx="800" cy="1300" rx="80" ry="20" fill="#6f747c" opacity="0.5"/>')
    return "".join(s)


def _mesa_plano(bolsas=False):
    s = (f'<g stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
         '<path d="M 160 1100 L 864 1100 L 930 1190 L 94 1190 Z" fill="#6b4228"/>'
         '<path d="M 200 1108 L 824 1108 L 870 1176 L 154 1176 Z" fill="#2f5fa3" stroke-width="4"/>'
         '<rect x="94" y="1190" width="836" height="40" fill="#5a361f"/>'
         '<rect x="120" y="1230" width="30" height="240" fill="#5a361f"/><rect x="874" y="1230" width="30" height="240" fill="#5a361f"/></g>'
         '<g stroke="#e8f1ff" stroke-width="3" fill="none" opacity="0.9">'
         '<rect x="290" y="1118" width="200" height="46"/><rect x="520" y="1118" width="170" height="46"/>'
         '<path d="M 390 1118 L 390 1164 M 600 1118 L 600 1164 M 240 1140 L 780 1140"/></g>'
         f'<path d="M 560 1124 L 584 1152 M 584 1124 L 560 1152" stroke="#e8505b" stroke-width="6"/>')
    if bolsas:
        for bx in (300, 700):
            s += (f'<rect x="{bx-70}" y="1040" width="140" height="80" rx="36" fill="#2b2d36" stroke="{TINTA}" stroke-width="6"/>'
                  f'<rect x="{bx-40}" y="1030" width="36" height="20" fill="#5f9b5a" stroke="{TINTA}" stroke-width="3"/>'
                  + _texto(bx, 1100, "$", 40, "#eed29d"))
    return s


def S010():
    c = mundo_guarida()
    c += personaje("michael", 300, 1360, 1.0, "tenso", "mesa", mira=1)
    c += personaje("trevor", 724, 1360, 1.0, "enfadado", "senalar", mira=1, voltear=True)
    c += _mesa_plano()
    return documento(encuadre(c, 512, 1000, 1.22))


def S011():
    c = mundo_guarida()
    c += personaje("michael", 250, 1360, 0.92, "confiado", "cruzados", mira=0.5)
    c += personaje("trevor", 774, 1360, 0.92, "confiado", "jarras", mira=-0.5)
    c += personaje("franklin", 512, 1380, 0.95, "confiado", "mesa", mira=0)
    c += _mesa_plano(bolsas=True)
    return documento(encuadre(c, 512, 1000, 1.12))


# ================================================================ colinas

def mundo_colinas(senales=True):
    s = ["<defs>" + degradado("ocaso", [(0, "#3b2c63"), (0.45, "#b4547a"), (0.78, "#f2a65a"), (1, "#fbd38d")]) +
         degradado("hierba", [(0, "#c98d4f"), (1, "#9c6334")]) + "</defs>",
         '<rect x="-400" width="1824" height="1100" fill="url(#ocaso)"/>',
         resplandor(512, 790, 380, "#ffe2a0", 0.8, "solOcaso"),
         f'<circle cx="512" cy="800" r="92" fill="#ffe2a0"/>',
         '<path d="M 0 760 Q 150 620 330 700 Q 420 650 520 720 L 520 900 L 0 900 Z" fill="#6b3f5c"/>',
         skyline(860, 41, x0=380, x1=1024, hmin=60, hmax=260,
                 colores=("#4a3560", "#5b3f6b", "#523a66"), ventana="#ffd98a", luz=0.4),
         f'<path d="M 620 860 L 620 470 L 690 430 L 690 860 Z" fill="#3e2b55" stroke="{TINTA}" stroke-width="4"/>',
         '<rect x="0" y="850" width="1024" height="60" fill="#5b3f6b"/>']
    s.append(f'<path d="M -10 1000 Q 300 920 520 950 Q 800 985 1034 930 L 1424 2400 L -400 2400 Z" '
             f'fill="url(#hierba)" stroke="{TINTA}" stroke-width="6"/>')
    rnd = random.Random(14)
    for _ in range(70):
        x, y = rnd.randint(0, 1024), rnd.randint(1000, 1530)
        s.append(f'<path d="M {x} {y} l -6 -18 M {x} {y} l 0 -22 M {x} {y} l 7 -17" stroke="#8a5a2e" stroke-width="3"/>')
    if senales:
        s.append(f'<g fill="#e7c08a" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">'
                 '<path d="M 440 1546 Q 380 1250 270 1080 L 330 1075 Q 420 1240 520 1546 Z"/>'
                 '<path d="M 470 1546 L 490 1010 L 540 1010 L 560 1546 Z"/>'
                 '<path d="M 590 1546 Q 680 1240 694 1075 L 754 1080 Q 760 1260 680 1546 Z"/></g>')
        for x, y, t, a in ((300, 950, "MATAR A TREVOR", -5), (512, 905, "SALVAR A LOS DOS", 0),
                           (724, 950, "MATAR A MICHAEL", 5)):
            s.append(f'<g transform="rotate({a} {x} {y})"><rect x="{x-8}" y="{y}" width="16" height="130" fill="#6b4228" stroke="{TINTA}" stroke-width="5"/>'
                     f'<rect x="{x-102}" y="{y-50}" width="204" height="54" rx="8" fill="#eed29d" stroke="{TINTA}" stroke-width="6"/>'
                     + _texto(x, y - 15, t, 18, "#0f0e26") + "</g>")
    return "".join(s)


def S012():
    c = mundo_colinas()
    c += personaje("trevor", 345, 1200, 0.3, "solemne", "abajo", mira=0.5)
    c += personaje("michael", 679, 1200, 0.3, "solemne", "abajo", mira=-0.5)
    c += personaje("franklin", 512, 1500, 0.75, "solemne", "abajo", mira=0)
    return documento(c)


def S013():
    c = mundo_colinas(senales=False)
    c += personaje("michael", 362, 1720, 1.3, "solemne", "abajo", mira=0.4)
    c += personaje("trevor", 662, 1740, 1.3, "tenso", "abajo", mira=-0.4)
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
