"""
Los 11 planos de «GTA V: la historia de Franklin», dibujados en SVG.
Reutiliza el reparto y los fondos de gta_v_traicion (mansion, colinas, despacho).

    python herramientas/ilustrador/gta_v_franklin.py            # todos
    python herramientas/ilustrador/gta_v_franklin.py S003 S007  # algunos

Salida: data/ilustraciones/gta_v_la_historia_de_franklin/S0xx.svg y .png, el
reparto (<nombre>.png) y hoja.png.
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import estilo  # noqa: E402
from estilo import (TINTA, personaje, degradado, resplandor, palmera, skyline,  # noqa: E402
                    encuadre, documento, rasterizar, hoja_de_contacto)
from gta_v_traicion import _texto, mundo_mansion, mundo_colinas, mundo_despacho  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(RAIZ, "data", "ilustraciones", "gta_v_la_historia_de_franklin")

estilo.REPARTO.update({
    "simeon": dict(piel="#e3b48f", pelo=("raya", "#1d1612"),
                   ropa=("traje", "#c9c2b0"), corbata="#8a1f1f",
                   pantalon="#8f877a", zapatos="#3a2a1e", extras=("barba_corta",)),
    "agente": dict(piel="#f0cbb1", pelo=("rapado", "#2b221e"),
                   ropa=("traje", "#1c1d24"), corbata="#0f0e26",
                   pantalon="#16171d", zapatos="#111111", extras=("gafas",)),
    "agente2": dict(piel="#a8754f", pelo=("rapado", "#17110f"),
                    ropa=("traje", "#23252e"), corbata="#0f0e26",
                    pantalon="#1c1d24", zapatos="#111111", extras=("gafas",)),
})


# ================================================================ barrio

def _casita(x, y, w, h, color, techo, semilla):
    rnd = random.Random(semilla)
    s = (f'<g stroke="{TINTA}" stroke-width="5" stroke-linejoin="round">'
         f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{color}"/>'
         f'<path d="M {x-20} {y-h} L {x+w/2} {y-h-70} L {x+w+20} {y-h} Z" fill="{techo}"/>'
         f'<rect x="{x+w*0.12}" y="{y-h*0.7}" width="{w*0.28}" height="{h*0.3}" fill="#f6e7a8"/>'
         f'<path d="M {x+w*0.26} {y-h*0.7} L {x+w*0.26} {y-h*0.4}" fill="none" stroke-width="3"/>'
         f'<rect x="{x+w*0.58}" y="{y-h*0.62}" width="{w*0.24}" height="{h*0.62}" fill="#6b4228"/></g>')
    if rnd.random() < 0.6:
        s += (f'<g stroke="#e8e2d0" stroke-width="3" fill="none">'
              + "".join(f'<path d="M {xx} {y} L {xx} {y-46}"/>' for xx in range(int(x - 10), int(x + w + 10), 18))
              + f'<path d="M {x-10} {y-30} L {x+w+10} {y-30}"/></g>')
    return s


def mundo_forum(hora="dia"):
    if hora == "dia":
        cielo = [(0, "#79b8e0"), (1, "#f3dcae")]
    else:
        cielo = [(0, "#3b2c63"), (0.6, "#c4607a"), (1, "#f2a65a")]
    s = ["<defs>" + degradado("cieloFor", cielo) + "</defs>",
         '<rect x="-400" width="1824" height="1536" fill="url(#cieloFor)"/>',
         resplandor(820, 260, 200, "#fff3c4", 0.7, "solFor"),
         skyline(700, 52, hmin=60, hmax=330, colores=("#8a9bb8", "#7f90ad", "#96a6c0"), luz=0.0),
         '<path d="M -400 700 L 1424 700 L 1424 1000 L -400 1000 Z" fill="#c9b48e"/>']
    for i, (x, c, t) in enumerate(((-60, "#e9c98d", "#a24d36"), (250, "#b9d4a8", "#6b4228"),
                                   (560, "#f0b89a", "#7d3b2a"), (860, "#d9cdb4", "#4a5878"))):
        s.append(_casita(x, 960, 240, 210, c, t, i))
    s.append(palmera(220, 980, 560, 30, 3))
    s.append(palmera(820, 980, 620, -40, 4))
    s.append(f'<path d="M -400 990 L 1424 990 L 1424 1060 L -400 1060 Z" fill="#d8d2c4" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<path d="M -400 1060 L 1424 1060 L 1424 2400 L -400 2400 Z" fill="#5d606b" stroke="{TINTA}" stroke-width="5"/>')
    for x in range(-300, 1400, 220):
        s.append(f'<rect x="{x}" y="1250" width="120" height="16" fill="#eed29d"/>')
    s.append(f'<g transform="translate(120 930)"><rect x="-6" y="0" width="12" height="70" fill="#6b4228" stroke="{TINTA}" stroke-width="4"/>'
             f'<rect x="-110" y="-50" width="220" height="50" rx="6" fill="#3f6e52" stroke="{TINTA}" stroke-width="5"/>'
             + _texto(0, -14, "FORUM DR", 28, "#faf7eb") + "</g>")
    return "".join(s)


def _coche(x, y, color="#c0282f", s=1.0, voltear=False, cabezas=()):
    """Sedan de perfil con los pies de las ruedas en y. cabezas: (dx, piel, pelo)."""
    t = f'translate({x} {y}) scale({-s if voltear else s} {s})'
    out = [f'<g transform="{t}" stroke="{TINTA}" stroke-width="6" stroke-linejoin="round">',
           '<path d="M -250 -40 L -250 -120 L -150 -130 L -80 -210 L 120 -210 L 190 -130 L 260 -120 L 260 -40 Z" fill="' + color + '"/>',
           '<path d="M -62 -196 L 20 -196 L 20 -132 L -128 -132 Z M 36 -196 L 110 -196 L 166 -132 L 36 -132 Z" fill="#a9d3ea"/>']
    for dx, piel, pelo in cabezas:
        out.append(f'<circle cx="{dx}" cy="-150" r="34" fill="{piel}"/>'
                   f'<path d="M {dx-34} -156 Q {dx} -200 {dx+34} -156 Q {dx} -176 {dx-34} -156 Z" fill="{pelo}"/>')
    out += ['<path d="M -62 -196 L 20 -196 L 20 -132 L -128 -132 Z M 36 -196 L 110 -196 L 166 -132 L 36 -132 Z" fill="none"/>',
            '<path d="M -250 -80 L 260 -80" fill="none" stroke-width="4"/>',
            '<rect x="230" y="-110" width="30" height="16" fill="#fff3c4"/>',
            '<circle cx="-150" cy="-40" r="44" fill="#1b1a22"/><circle cx="-150" cy="-40" r="18" fill="#b8bcc6"/>',
            '<circle cx="160" cy="-40" r="44" fill="#1b1a22"/><circle cx="160" cy="-40" r="18" fill="#b8bcc6"/>',
            '</g>']
    return "".join(out)


def mundo_concesionario(roto=False):
    s = ["<defs>" + degradado("cieloCon", [(0, "#6fb0dc"), (1, "#e6f1f6")]) + "</defs>",
         '<rect x="-400" width="1824" height="1536" fill="url(#cieloCon)"/>',
         palmera(60, 760, 520, 40, 7), palmera(980, 760, 480, -50, 8)]
    s.append(f'<g stroke="{TINTA}" stroke-width="6"><rect x="40" y="330" width="944" height="680" fill="#f1ece0"/>'
             '<rect x="20" y="300" width="984" height="60" fill="#c0282f"/>'
             '<rect x="90" y="430" width="844" height="500" fill="#a9d3ea"/></g>')
    s.append(_texto(512, 345, "AUTOS DE LUJO SIMEON", 42, "#faf7eb"))
    for x in (300, 512, 724):
        s.append(f'<path d="M {x} 430 L {x} 930" stroke="{TINTA}" stroke-width="5"/>')
    for x0 in (120, 540):
        s.append(f'<path d="M {x0} 450 L {x0+70} 450 L {x0+10} 640 L {x0} 640 Z" fill="#ffffff" opacity="0.4"/>')
    s.append(_coche(512, 900, "#f2c14e", 0.8))
    if roto:
        rnd = random.Random(3)
        s.append('<path d="M 330 430 L 420 560 L 380 700 L 470 930 L 600 930 L 640 760 L 700 600 L 640 430 Z" fill="#f1ece0"/>')
        for _ in range(26):
            x, y = rnd.randint(200, 840), rnd.randint(1050, 1400)
            a = rnd.randint(0, 180)
            s.append(f'<path d="M {x} {y} l 24 -8 l -10 26 Z" fill="#d6eef8" stroke="{TINTA}" stroke-width="3" transform="rotate({a} {x} {y})"/>')
        s.append(_coche(500, 1120, "#3a6fb0", 1.05))
        for x, y in ((330, 520), (690, 560), (420, 470)):
            s.append(f'<path d="M {x} {y} l 40 -30 M {x} {y} l -40 -26 M {x} {y} l 10 -50" stroke="{TINTA}" stroke-width="5"/>')
    s.append(f'<path d="M -400 1010 L 1424 1010 L 1424 2400 L -400 2400 Z" fill="#bfc3c9" stroke="{TINTA}" stroke-width="5"/>')
    return "".join(s)


# ================================================================ planos

def S001():
    c = mundo_mansion()
    c += personaje("franklin", 512, 1500, 1.0, "feliz", "jarras")
    return documento(encuadre(c, 512, 1000, 1.15))


def S002():
    c = mundo_forum()
    c += personaje("franklin", 420, 1420, 0.85, "neutral", "abajo", mira=1, piernas="andar")
    return documento(c)


def S003():
    c = mundo_concesionario()
    c += personaje("simeon", 330, 1480, 1.0, "confiado", "senalar", mira=1, objeto="carpeta")
    c += personaje("franklin", 740, 1480, 1.0, "tenso", "cruzados", mira=-1, voltear=True)
    return documento(encuadre(c, 520, 1000, 1.1))


def S004():
    c = mundo_forum("tarde")
    c += _coche(512, 1300, "#2f3138", 1.45,
                cabezas=((60, "#7d4a2e", "#17110f"), (-70, "#f0cbb1", "#2b221e")))
    c += _texto(-30, 1040, "?", 120, "#ffd700", extra='stroke="#0f0e26" stroke-width="5"')
    return documento(encuadre(c, 512, 1000, 1.05))


def S005():
    s = ["<defs>" + degradado("interior", [(0, "#2b2d3a"), (1, "#4a4d5e")]) + "</defs>",
         '<rect width="1024" height="1536" fill="url(#interior)"/>',
         f'<rect x="60" y="160" width="904" height="420" rx="40" fill="#e9b07a" stroke="{TINTA}" stroke-width="8"/>',
         skyline(580, 61, x0=60, x1=964, hmin=60, hmax=200, colores=("#b4547a", "#a04a70"), luz=0.0),
         f'<path d="M -20 900 Q 512 820 1044 900 L 1044 1536 L -20 1536 Z" fill="#6b4228" stroke="{TINTA}" stroke-width="7"/>']
    c = "".join(s)
    c += personaje("michael", 330, 1560, 1.25, "enfadado", "senalar", mira=1)
    c += personaje("franklin", 780, 1560, 1.15, "sorprendido", "cabeza", mira=-1, voltear=True)
    return documento(c)


def S006():
    c = mundo_concesionario(roto=True)
    c += personaje("simeon", 820, 1480, 0.8, "sorprendido", "cabeza", mira=-1, voltear=True)
    return documento(c)


def S007():
    c = mundo_concesionario(roto=True)
    c += personaje("michael", 360, 1560, 1.15, "feliz", "entregar", mira=1)
    c += personaje("franklin", 680, 1560, 1.1, "feliz", "abajo", mira=-1, voltear=True)
    return documento(encuadre(c, 512, 1080, 1.3))


def S008():
    c = mundo_mansion()
    c += personaje("agente", 160, 1060, 0.45, "tenso", "cruzados")
    c += personaje("agente2", 880, 1060, 0.45, "tenso", "cruzados", voltear=True)
    c += personaje("trevor", 380, 1500, 1.0, "enfadado", "cabeza", mira=1)
    c += personaje("franklin", 720, 1500, 0.95, "tenso", "cruzados", mira=-1, voltear=True)
    return documento(encuadre(c, 512, 1000, 1.1))


def S009():
    c = mundo_colinas(senales=False)
    c += _texto(512, 600, "VINEWOOD HILLS", 46, "#faf7eb", extra='stroke="#0f0e26" stroke-width="3"')
    c += personaje("franklin", 512, 1460, 0.9, "confiado", "bolsa", mira=0, objeto="bolsa", piernas="andar")
    return documento(c)


def S010():
    c = mundo_despacho(0)
    c += personaje("agente", 270, 1420, 0.95, "enfadado", "senalar", mira=1)
    c += personaje("agente2", 520, 1420, 0.95, "tenso", "cruzados", mira=1)
    c += personaje("franklin", 800, 1420, 0.95, "dolor", "cabeza", mira=-1, voltear=True)
    return documento(encuadre(c, 520, 1000, 1.05))


def S011():
    c = mundo_colinas()
    c += personaje("michael", 330, 1600, 1.0, "solemne", "abajo", mira=0.6)
    c += personaje("franklin", 700, 1620, 1.05, "solemne", "abajo", mira=-0.6, voltear=True)
    return documento(encuadre(c, 512, 1050, 1.15))


PLANOS = {f"S{i:03d}": globals()[f"S{i:03d}"] for i in range(1, 12)}


def _ficha(*quien):
    c = '<rect width="1024" height="1536" fill="#f4efe3"/>'
    paso = 1024 / (len(quien) + 1)
    for i, q in enumerate(quien):
        c += personaje(q, paso * (i + 1), 1300, 1.0 if len(quien) == 1 else 0.8, "neutral", "abajo")
    return documento(c)


REPARTO_PNG = {
    "franklin": lambda: _ficha("franklin"),
    "michael": lambda: _ficha("michael"),
    "simeon": lambda: _ficha("simeon"),
    "trevor": lambda: _ficha("trevor"),
    "agentes": lambda: _ficha("agente", "agente2"),
}


def main(pedidos):
    os.makedirs(SALIDA, exist_ok=True)
    todos = dict(PLANOS, **REPARTO_PNG)
    for sid in pedidos or list(todos):
        svg = os.path.join(SALIDA, f"{sid}.svg")
        with open(svg, "w", encoding="utf-8") as fh:
            fh.write(todos[sid]())
        rasterizar(svg, os.path.join(SALIDA, f"{sid}.png"))
        print(sid, "ok")
    pngs = [os.path.join(SALIDA, f"{k}.png") for k in sorted(PLANOS)
            if os.path.exists(os.path.join(SALIDA, f"{k}.png"))]
    hoja_de_contacto(pngs, os.path.join(SALIDA, "hoja.png"), columnas=6, ancho=250)


if __name__ == "__main__":
    main(sys.argv[1:])
