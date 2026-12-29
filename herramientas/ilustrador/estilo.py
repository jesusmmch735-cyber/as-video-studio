"""
Ilustrador SVG en el estilo del preset «Shorts virales»: cabeza grande y redonda
sin cuello, torso en capsula, extremidades de palo, contorno navy grueso y color
plano con una sombra suave.

Los planos se dibujan como CODIGO y se rasterizan con el mismo Edge headless
que usa el render: coste cero, sin cuota, y el mismo personaje sale identico en
todos los planos porque es la misma funcion.

El lienzo es el de generacion del pipeline (1024x1536); el render recorta el
centro a 9:16, asi que lo importante va entre x=80 y x=944.
"""
import math
import os
import random
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pasos import medios  # noqa: E402

W, H = 1024, 1536
TINTA = "#0f0e26"
# El mismo navegador que usa el render (ESTUDIO_EDGE manda), para que un plano
# se dibuje igual aqui y alli. Si no hay ninguno se deja la ruta de Windows y el
# fallo sale al rasterizar, no al importar el modulo.
EDGE = next((r for r in medios.EDGES if os.path.exists(r)),
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

DEFS = f"""<defs>
<radialGradient id="sombraCabeza" cx="0.36" cy="0.3" r="0.8">
  <stop offset="0.55" stop-color="{TINTA}" stop-opacity="0"/>
  <stop offset="1" stop-color="{TINTA}" stop-opacity="0.24"/></radialGradient>
<linearGradient id="sombraCuerpo" x1="0" y1="0" x2="1" y2="0.35">
  <stop offset="0.5" stop-color="{TINTA}" stop-opacity="0"/>
  <stop offset="1" stop-color="{TINTA}" stop-opacity="0.28"/></linearGradient>
<radialGradient id="brillo" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#ffffff" stop-opacity="0.9"/>
  <stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>
</defs>"""


# ------------------------------------------------------------------ reparto

REPARTO = {
    "michael": dict(piel="#f0cbb1", pelo=("engominado", "#2b221e"),
                    ropa=("traje", "#4f5563"), corbata="#182b5c",
                    pantalon="#2f333c", zapatos="#1b1a22", extras=()),
    "michael_casual": dict(piel="#f0cbb1", pelo=("engominado", "#2b221e"),
                           ropa=("polo", "#8fbbe0"), pantalon="#e6d8b8",
                           zapatos="#5c341e", extras=()),
    "trevor": dict(piel="#ecb999", pelo=("calvo_lados", "#8b8379"),
                   ropa=("camiseta", "#ece5d2"), pantalon="#4a5a7a",
                   zapatos="#5c341e", extras=("barba_corta", "cicatriz", "manchas")),
    "franklin": dict(piel="#7d4a2e", pelo=("rapado", "#17110f"),
                     ropa=("sudadera", "#3f6e52"), pantalon="#2c2f3a",
                     zapatos="#f3f1ea", extras=()),
    "dave": dict(piel="#f2cdb3", pelo=("raya", "#6b4a2e"),
                 ropa=("traje", "#23252e"), corbata="#0f0e26",
                 pantalon="#1c1d24", zapatos="#111111", extras=("gafas",)),
    "brad": dict(piel="#f0c6a8", pelo=("gorro", "#7a3b2a"),
                 ropa=("chaqueta", "#556b4a"), pantalon="#2f333c",
                 zapatos="#1b1a22", extras=("barba",)),
}

# ------------------------------------------------------------------ poses
# Hombros en (+-74, -392). Cada brazo: (trazo, mano). Coordenadas locales con
# los pies en (0, 0); la figura mide ~645 de alto con s=1.

_IZQ_ABAJO = ("M -74 -392 Q -104 -320 -100 -232", (-100, -226))
_DER_ABAJO = ("M 74 -392 Q 104 -320 100 -232", (100, -226))
POSES = {
    "abajo": [_IZQ_ABAJO, _DER_ABAJO],
    "cruzados": [("M -74 -392 Q -112 -330 -62 -305 L 48 -318", (52, -318)),
                 ("M 74 -392 Q 112 -330 62 -300 L -46 -296", (-50, -296))],
    "senalar": [_IZQ_ABAJO, ("M 74 -392 Q 140 -400 205 -420", (212, -422))],
    "sostener": [_IZQ_ABAJO, ("M 74 -392 Q 122 -320 72 -312", (66, -312))],
    "brindar": [_IZQ_ABAJO, ("M 74 -392 Q 170 -380 160 -440", (160, -446))],
    "mesa": [("M -74 -392 Q -116 -330 -84 -268", (-82, -262)),
             ("M 74 -392 Q 116 -330 84 -268", (82, -262))],
    "jarras": [("M -74 -392 Q -138 -340 -86 -298", (-86, -298)),
               ("M 74 -392 Q 138 -340 86 -298", (86, -298))],
    "bolsa": [_IZQ_ABAJO, ("M 74 -392 Q 114 -310 120 -222", (120, -216))],
    "cabeza": [("M -74 -392 Q -175 -470 -104 -585", (-100, -590)),
               ("M 74 -392 Q 175 -470 104 -585", (100, -590))],
    "costado": [_IZQ_ABAJO, ("M 74 -392 Q 124 -330 46 -300", (42, -300))],
    "escribir": [("M -74 -392 Q -110 -320 -60 -282", (-56, -280)),
                 ("M 74 -392 Q 130 -330 118 -262", (118, -258))],
    "entregar": [_IZQ_ABAJO, ("M 74 -392 Q 150 -360 200 -330", (206, -328))],
    "correr": [("M -74 -392 Q -140 -360 -150 -300", (-152, -296)),
               ("M 74 -392 Q 140 -440 170 -480", (172, -484))],
}
PIERNAS = {
    "quieto": "M -34 -175 L -38 -10 M 34 -175 L 38 -10",
    "correr": "M -34 -175 L -96 -40 M 34 -175 L 80 -90 L 132 -60",
    "andar": "M -34 -175 L -64 -12 M 34 -175 L 58 -12",
}


def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ------------------------------------------------------------------ partes

def _ropa(tipo, color, p, sw):
    """Detalles de la ropa sobre la capsula."""
    if tipo == "traje":
        return (f'<path d="M -36 -432 L 0 -340 L 36 -432 Q 0 -446 -36 -432 Z" fill="#f6f3ea"/>'
                f'<path d="M 0 -420 L -11 -404 L 0 -332 L 11 -404 Z" fill="{p.get("corbata", "#182b5c")}" stroke-width="{_f(sw*0.7)}"/>'
                f'<path d="M -38 -432 L -4 -340 M 38 -432 L 4 -340" fill="none" stroke-width="{_f(sw*0.7)}"/>'
                f'<path d="M 34 -322 L 62 -322" fill="none" stroke-width="{_f(sw*0.6)}"/>'
                f'<circle cx="0" cy="-300" r="5" fill="{TINTA}" stroke="none"/>'
                f'<circle cx="0" cy="-275" r="5" fill="{TINTA}" stroke="none"/>')
    if tipo == "polo":
        return (f'<path d="M -36 -434 L -6 -404 L -2 -436 Z M 36 -434 L 6 -404 L 2 -436 Z" fill="#f6f3ea" stroke-width="{_f(sw*0.7)}"/>'
                f'<path d="M 0 -430 L 0 -376" fill="none" stroke-width="{_f(sw*0.6)}"/>'
                f'<circle cx="0" cy="-410" r="4" fill="{TINTA}" stroke="none"/>'
                f'<circle cx="0" cy="-388" r="4" fill="{TINTA}" stroke="none"/>')
    if tipo == "camiseta":
        s = f'<path d="M -34 -436 Q 0 -404 34 -436" fill="none" stroke-width="{_f(sw*0.8)}"/>'
        if "manchas" in p.get("extras", ()):
            s += ('<g fill="#b8824f" opacity="0.5" stroke="none">'
                  '<ellipse cx="-30" cy="-330" rx="24" ry="13"/>'
                  '<ellipse cx="38" cy="-292" rx="16" ry="10"/>'
                  '<ellipse cx="-8" cy="-270" rx="10" ry="7"/></g>')
        return s
    if tipo == "sudadera":
        return (f'<path d="M -50 -312 L 50 -312 L 58 -266 L -58 -266 Z" fill="none" stroke-width="{_f(sw*0.7)}"/>'
                f'<path d="M -18 -430 L -22 -372 M 18 -430 L 22 -372" fill="none" stroke-width="{_f(sw*0.6)}"/>'
                f'<circle cx="-22" cy="-368" r="5" fill="#f6f3ea" stroke-width="{_f(sw*0.4)}"/>'
                f'<circle cx="22" cy="-368" r="5" fill="#f6f3ea" stroke-width="{_f(sw*0.4)}"/>')
    if tipo == "chaqueta":
        return (f'<path d="M 0 -438 L 0 -258" fill="none" stroke-width="{_f(sw*0.6)}"/>'
                f'<path d="M -44 -430 L 0 -414 L 44 -430" fill="none" stroke-width="{_f(sw*0.8)}"/>'
                f'<path d="M -58 -330 L -24 -330 M 24 -330 L 58 -330" fill="none" stroke-width="{_f(sw*0.6)}"/>')
    return ""


def _pelo(tipo, color, sw):
    if tipo == "engominado":
        return (f'<path d="M -114 -540 Q -124 -640 -30 -656 Q 64 -666 110 -610 Q 124 -580 114 -540 '
                f'Q 104 -594 60 -608 Q 0 -620 -50 -608 Q -98 -594 -114 -540 Z" fill="{color}"/>'
                f'<path d="M -78 -626 Q 0 -652 84 -622 M -96 -598 Q -20 -630 66 -614" fill="none" '
                f'stroke="#5a4d47" stroke-width="{_f(sw*0.6)}"/>')
    if tipo == "calvo_lados":
        return (f'<path d="M -114 -505 Q -126 -572 -96 -608 Q -96 -560 -84 -505 Z" fill="{color}"/>'
                f'<path d="M 114 -505 Q 126 -572 96 -608 Q 96 -560 84 -505 Z" fill="{color}"/>'
                f'<path d="M -34 -640 Q 0 -652 34 -638" fill="none" stroke="{color}" stroke-width="{_f(sw*0.6)}"/>'
                '<ellipse cx="-42" cy="-616" rx="28" ry="12" fill="#ffffff" opacity="0.35" stroke="none"/>')
    if tipo == "rapado":
        return (f'<path d="M -112 -555 Q -104 -654 0 -656 Q 104 -654 112 -555 Q 84 -608 0 -612 '
                f'Q -84 -608 -112 -555 Z" fill="{color}"/>')
    if tipo == "raya":
        return (f'<path d="M -114 -540 Q -120 -652 0 -656 Q 120 -652 114 -540 Q 102 -602 24 -614 '
                f'L 12 -598 Q -64 -606 -114 -540 Z" fill="{color}"/>')
    if tipo == "gorro":
        return (f'<path d="M -120 -588 Q -118 -680 0 -682 Q 118 -680 120 -588 Z" fill="{color}"/>'
                f'<path d="M -118 -612 Q 0 -626 118 -612 L 121 -584 Q 0 -598 -121 -584 Z" fill="#5c2a1e"/>'
                f'<circle cx="0" cy="-686" r="20" fill="#5c2a1e"/>')
    return ""


_CEJAS = {
    "neutral": ("M -62 -566 Q -40 -574 -18 -568", "M 18 -568 Q 40 -574 62 -566"),
    "tenso": ("M -64 -576 L -18 -560", "M 18 -560 L 64 -576"),
    "enfadado": ("M -66 -586 L -16 -556", "M 16 -556 L 66 -586"),
    "feliz": ("M -62 -572 Q -40 -594 -18 -578", "M 18 -578 Q 40 -594 62 -572"),
    "solemne": ("M -62 -566 L -20 -566", "M 20 -566 L 62 -566"),
    "sorprendido": ("M -62 -586 Q -40 -608 -18 -590", "M 18 -590 Q 40 -608 62 -586"),
    "dolor": ("M -64 -560 L -18 -584", "M 18 -584 L 64 -560"),
    "triste": ("M -62 -560 L -18 -578", "M 18 -578 L 62 -560"),
    "confiado": ("M -62 -570 Q -40 -580 -18 -572", "M 18 -580 Q 40 -592 62 -582"),
}
_BOCAS = {
    "neutral": '<path d="M -26 -470 Q 0 -460 26 -470" fill="none"/>',
    "tenso": '<path d="M -28 -466 L 28 -466" fill="none"/>',
    "enfadado": ('<rect x="-34" y="-484" width="68" height="28" rx="10" fill="#faf7eb"/>'
                 '<path d="M -34 -470 L 34 -470" fill="none" stroke-width="3"/>'),
    "feliz": ('<path d="M -44 -484 Q 0 -424 44 -484 Z" fill="#6e2330"/>'
              '<path d="M -36 -482 L 36 -482 L 30 -470 L -30 -470 Z" fill="#faf7eb" stroke="none"/>'),
    "solemne": '<path d="M -22 -466 L 22 -466" fill="none"/>',
    "sorprendido": '<ellipse cx="0" cy="-462" rx="15" ry="20" fill="#3a1820"/>',
    "dolor": ('<rect x="-40" y="-484" width="80" height="26" rx="9" fill="#faf7eb"/>'
              '<path d="M -40 -471 L 40 -471 M -20 -484 L -20 -458 M 0 -484 L 0 -458 M 20 -484 L 20 -458" fill="none" stroke-width="3"/>'),
    "triste": '<path d="M -26 -458 Q 0 -478 26 -458" fill="none"/>',
    "confiado": '<path d="M -26 -470 Q 8 -462 32 -480" fill="none"/>',
}


def _cara(expr, mira, gafas, sw):
    dx = 8 * mira
    cl, cr = _CEJAS[expr]
    s = f'<path d="{cl} {cr}" fill="none" stroke-width="{_f(sw*1.7)}"/>'
    if gafas:
        s += ('<rect x="-74" y="-546" width="62" height="40" rx="15" fill="#151522"/>'
              '<rect x="12" y="-546" width="62" height="40" rx="15" fill="#151522"/>'
              '<path d="M -12 -530 L 12 -530" fill="none"/>'
              '<path d="M -62 -538 L -46 -538 M 24 -538 L 40 -538" stroke="#ffffff" '
              'stroke-opacity="0.5" fill="none" stroke-width="5"/>')
    elif expr == "feliz":
        s += (f'<path d="M {_f(-54+dx)} -516 Q {_f(-40+dx)} -534 {_f(-26+dx)} -516 '
              f'M {_f(26+dx)} -516 Q {_f(40+dx)} -534 {_f(54+dx)} -516" fill="none" stroke-width="{_f(sw*1.2)}"/>')
    elif expr == "dolor":
        s += (f'<path d="M -54 -534 L -30 -522 L -54 -510 M 54 -534 L 30 -522 L 54 -510" '
              f'fill="none" stroke-width="{_f(sw*1.1)}"/>')
    elif expr == "sorprendido":
        s += (f'<circle cx="-40" cy="-522" r="18" fill="#ffffff" stroke-width="{_f(sw*0.6)}"/>'
              f'<circle cx="40" cy="-522" r="18" fill="#ffffff" stroke-width="{_f(sw*0.6)}"/>'
              f'<circle cx="{_f(-40+dx)}" cy="-522" r="8" fill="{TINTA}" stroke="none"/>'
              f'<circle cx="{_f(40+dx)}" cy="-522" r="8" fill="{TINTA}" stroke="none"/>')
    else:
        ry = 7 if expr == "solemne" else 13
        s += (f'<ellipse cx="{_f(-40+dx)}" cy="-522" rx="10" ry="{ry}" fill="{TINTA}" stroke="none"/>'
              f'<ellipse cx="{_f(40+dx)}" cy="-522" rx="10" ry="{ry}" fill="{TINTA}" stroke="none"/>')
        if expr in ("solemne", "confiado"):
            s += f'<path d="M -56 -530 L -24 -530 M 24 -530 L 56 -530" fill="none" stroke-width="{_f(sw*0.8)}"/>'
    s += _BOCAS[expr]
    return s


def _objeto(nombre, hx, hy, sw):
    if nombre == "cerveza":
        return (f'<rect x="{hx-11}" y="{hy-56}" width="22" height="60" rx="7" fill="#7a4b1e"/>'
                f'<rect x="{hx-6}" y="{hy-80}" width="12" height="26" rx="3" fill="#7a4b1e"/>'
                f'<rect x="{hx-11}" y="{hy-40}" width="22" height="18" fill="#eed29d" stroke-width="{_f(sw*0.5)}"/>')
    if nombre == "copa":
        return (f'<path d="M {hx-30} {hy-78} L {hx+30} {hy-78} L {hx} {hy-38} Z" fill="#f29a4a"/>'
                f'<path d="M {hx} {hy-38} L {hx} {hy-4} M {hx-16} {hy-2} L {hx+16} {hy-2}" fill="none"/>'
                f'<circle cx="{hx+22}" cy="{hy-80}" r="12" fill="#a6d36b"/>'
                f'<path d="M {hx-10} {hy-78} L {hx-24} {hy-116}" fill="none" stroke-width="{_f(sw*0.6)}"/>'
                f'<path d="M {hx-46} {hy-112} Q {hx-24} {hy-136} {hx-2} {hy-112} Z" fill="#e85a7a"/>')
    if nombre == "bolsa":
        return (f'<path d="M {hx} {hy} L {hx-30} {hy+22} M {hx} {hy} L {hx+30} {hy+22}" fill="none"/>'
                f'<rect x="{hx-64}" y="{hy+18}" width="128" height="76" rx="34" fill="#2b2d36"/>'
                f'<rect x="{hx-38}" y="{hy+10}" width="34" height="18" fill="#5f9b5a" stroke-width="{_f(sw*0.5)}"/>'
                f'<text x="{hx}" y="{hy+72}" font-family="Arial Black, Arial" font-size="38" '
                f'fill="#eed29d" stroke="none" text-anchor="middle">$</text>')
    if nombre == "boli":
        return f'<path d="M {hx} {hy} L {hx+18} {hy+30}" fill="none" stroke-width="{_f(sw*1.2)}"/>'
    if nombre == "carpeta":
        return (f'<rect x="{hx-10}" y="{hy-60}" width="90" height="116" rx="4" fill="#d9b26a" '
                f'transform="rotate(-8 {hx} {hy})"/>'
                f'<text x="{hx+34}" y="{hy-10}" font-family="Arial Black, Arial" font-size="15" '
                f'fill="#8a1f1f" stroke="none" text-anchor="middle" transform="rotate(-8 {hx} {hy})">SECRETO</text>')
    return ""


def personaje(nombre, x, y, s=1.0, expr="neutral", pose="abajo", mira=0.0,
              voltear=False, objeto=None, piernas="quieto", extras=()):
    """Un personaje del REPARTO con los pies en (x, y) y escala s."""
    p = dict(REPARTO[nombre])
    p["extras"] = tuple(p.get("extras", ())) + tuple(extras)
    if voltear:
        mira = -mira
    sw = 7.0 / (s ** 0.55)
    tipo_ropa, color_ropa = p["ropa"]
    tipo_pelo, color_pelo = p["pelo"]
    piel = p["piel"]
    out = [f'<g transform="translate({_f(x)} {_f(y)}) scale({_f(-s if voltear else s)} {_f(s)})" '
           f'stroke="{TINTA}" stroke-width="{_f(sw)}" stroke-linejoin="round" stroke-linecap="round">']
    out.append(f'<path d="{PIERNAS[piernas]}" fill="none"/>')
    for px in (-46, 46) if piernas == "quieto" else ():
        out.append(f'<ellipse cx="{px}" cy="-6" rx="26" ry="11" fill="{p["zapatos"]}"/>')
    if tipo_ropa == "sudadera":
        out.append(f'<ellipse cx="0" cy="-430" rx="104" ry="46" fill="{color_ropa}"/>')
    cuerpo = "M -82 -358 A 82 82 0 0 1 82 -358 L 82 -232 A 82 82 0 0 1 -82 -232 Z"
    out.append(f'<path d="{cuerpo}" fill="{color_ropa}"/>')
    out.append(f'<path d="M -82 -256 L 82 -256 L 82 -232 A 82 82 0 0 1 -82 -232 Z" fill="{p["pantalon"]}"/>')
    out.append(_ropa(tipo_ropa, color_ropa, p, sw))
    out.append(f'<path d="{cuerpo}" fill="url(#sombraCuerpo)" stroke="none"/>')
    out.append(f'<path d="{cuerpo}" fill="none"/>')
    brazos = POSES[pose]
    for trazo, _ in brazos:
        out.append(f'<path d="{trazo}" fill="none"/>')
    if objeto:
        hx, hy = brazos[1][1]
        out.append(_objeto(objeto, hx, hy, sw))
    for _, (hx, hy) in brazos:
        out.append(f'<circle cx="{hx}" cy="{hy}" r="16" fill="{piel}" stroke-width="{_f(sw*0.8)}"/>')
    out.append(f'<ellipse cx="-112" cy="-525" rx="22" ry="32" fill="{piel}"/>'
               f'<ellipse cx="112" cy="-525" rx="22" ry="32" fill="{piel}"/>')
    out.append(f'<circle cx="0" cy="-530" r="115" fill="{piel}"/>')
    out.append('<circle cx="0" cy="-530" r="115" fill="url(#sombraCabeza)" stroke="none"/>')
    if "barba" in p["extras"]:
        out.append('<path d="M -104 -505 Q -92 -404 0 -398 Q 92 -404 104 -505 Q 70 -470 36 -482 '
                   'Q 0 -472 -36 -482 Q -70 -470 -104 -505 Z" fill="#7a4a2a"/>')
    if "barba_corta" in p["extras"]:
        rnd = random.Random(7)
        puntos = []
        for _ in range(70):
            a = rnd.uniform(math.radians(20), math.radians(160))
            r = rnd.uniform(70, 106)
            puntos.append(f'<circle cx="{_f(r*math.cos(a))}" cy="{_f(-530 + r*math.sin(a))}" r="3.6"/>')
        out.append(f'<g fill="#5c341e" stroke="none" opacity="0.55">{"".join(puntos)}</g>')
    if "cicatriz" in p["extras"]:
        out.append(f'<path d="M 50 -604 L 74 -572 M 54 -584 L 66 -592 M 62 -572 L 74 -582" fill="none" '
                   f'stroke="#b0705a" stroke-width="{_f(sw*0.6)}"/>')
    out.append(_pelo(tipo_pelo, color_pelo, sw))
    out.append(_cara(expr, mira, "gafas" in p["extras"], sw))
    out.append("</g>")
    return "".join(out)


# ------------------------------------------------------------------ fondo

def degradado(id_, paradas, vertical=True):
    x2, y2 = ("0", "1") if vertical else ("1", "0")
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in paradas)
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>'


def resplandor(x, y, r, color, opacidad=0.8, id_=None):
    id_ = id_ or f"res{abs(hash((x, y, r, color))) % 100000}"
    return (f'<defs><radialGradient id="{id_}" cx="0.5" cy="0.5" r="0.5">'
            f'<stop offset="0" stop-color="{color}" stop-opacity="{opacidad}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{id_})"/>')


def copos(n, semilla, x0=0, y0=0, x1=W, y1=H, rmin=2, rmax=6, color="#faf7eb", opacidad=0.9):
    rnd = random.Random(semilla)
    c = "".join(f'<circle cx="{rnd.uniform(x0, x1):.0f}" cy="{rnd.uniform(y0, y1):.0f}" '
                f'r="{rnd.uniform(rmin, rmax):.1f}"/>' for _ in range(n))
    return f'<g fill="{color}" opacity="{opacidad}">{c}</g>'


def arbol_seco(x, y, h, semilla, color="#2b2a3a"):
    rnd = random.Random(semilla)
    trazos = []

    def rama(x0, y0, ang, largo, grosor, nivel):
        x1 = x0 + largo * math.cos(ang)
        y1 = y0 - largo * math.sin(ang)
        trazos.append(f'<path d="M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f}" '
                      f'stroke-width="{grosor:.1f}"/>')
        if nivel:
            for lado in (-1, 1):
                rama(x1, y1, ang + lado * rnd.uniform(0.28, 0.62),
                     largo * rnd.uniform(0.6, 0.76), grosor * 0.62, nivel - 1)

    rama(x, y, math.pi / 2 + rnd.uniform(-0.08, 0.08), h * 0.36, h * 0.055, 5)
    return (f'<g stroke="{color}" stroke-linecap="round" fill="none">'
            + "".join(trazos) + "</g>")


def palmera(x, y, h, inclinacion, semilla):
    rnd = random.Random(semilla)
    tx, ty = x + inclinacion, y - h
    mx = x + inclinacion * 0.25
    s = [f'<path d="M {x-16} {y} Q {mx-12} {y-h/2} {tx-8} {ty} L {tx+8} {ty} '
         f'Q {mx+12} {y-h/2} {x+16} {y} Z" fill="#9c6b3f" stroke="{TINTA}" stroke-width="5"/>']
    for i in range(1, 9):
        t = i / 9
        cx = (1 - t) ** 2 * x + 2 * (1 - t) * t * mx + t * t * tx
        cy = y - h * t
        s.append(f'<path d="M {cx-12+t*4:.1f} {cy:.1f} L {cx+12-t*4:.1f} {cy+6:.1f}" '
                 f'stroke="#6b4228" stroke-width="3"/>')
    for ang in (-170, -140, -110, -70, -40, -10, 200, 160):
        a = math.radians(ang)
        largo = rnd.uniform(0.32, 0.42) * h
        ex, ey = tx + largo * math.cos(a), ty + largo * math.sin(a) * 0.55 + largo * 0.35
        mx2, my2 = (tx + ex) / 2, (ty + ey) / 2 - largo * 0.28
        verde = rnd.choice(["#4f8a4b", "#3f7340", "#5d9a52"])
        s.append(f'<path d="M {tx:.0f} {ty:.0f} Q {mx2:.0f} {my2-26:.0f} {ex:.0f} {ey:.0f} '
                 f'Q {mx2:.0f} {my2+14:.0f} {tx:.0f} {ty+6:.0f} Z" fill="{verde}" '
                 f'stroke="{TINTA}" stroke-width="4" stroke-linejoin="round"/>')
    for dx in (-12, 6, 0):
        s.append(f'<circle cx="{tx+dx}" cy="{ty+10+abs(dx)}" r="10" fill="#6b4228" '
                 f'stroke="{TINTA}" stroke-width="3"/>')
    return "".join(s)


def skyline(y_base, semilla, x0=0, x1=W, hmin=80, hmax=320,
            colores=("#22335e", "#1d2b55", "#283a6b"), ventana="#eed29d", luz=0.35):
    rnd = random.Random(semilla)
    s = []
    x = x0
    while x < x1:
        w = rnd.randint(40, 92)
        h = rnd.randint(hmin, hmax)
        c = rnd.choice(colores)
        s.append(f'<rect x="{x}" y="{y_base-h}" width="{w}" height="{h}" fill="{c}" '
                 f'stroke="{TINTA}" stroke-width="3"/>')
        for wy in range(y_base - h + 14, y_base - 10, 22):
            for wx in range(x + 8, x + w - 10, 16):
                if rnd.random() < luz:
                    s.append(f'<rect x="{wx}" y="{wy}" width="8" height="10" fill="{ventana}"/>')
        x += w + rnd.randint(-6, 4)
    return "".join(s)


def ladrillos(x0, y0, x1, y1, semilla, base="#8a4a32", tonos=("#9c5538", "#7d4029", "#a35d3f")):
    rnd = random.Random(semilla)
    s = [f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#5c341e"/>']
    bh, bw = 34, 86
    fila = 0
    for y in range(y0, y1, bh):
        desplaz = (bw // 2) if fila % 2 else 0
        for x in range(x0 - desplaz, x1, bw):
            s.append(f'<rect x="{x+3}" y="{y+3}" width="{bw-6}" height="{bh-6}" rx="3" '
                     f'fill="{rnd.choice(tonos)}"/>')
        fila += 1
    return "".join(s)


def encuadre(contenido, cx=W / 2, cy=H / 2, zoom=1.0):
    """La camara del plano: centra (cx, cy) y acerca `zoom` veces."""
    return (f'<g transform="translate({W/2} {H/2}) scale({zoom}) translate({-cx} {-cy})">'
            f'{contenido}</g>')


def documento(contenido):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">{DEFS}{contenido}</svg>')


# ------------------------------------------------------------------ raster

def rasterizar(ruta_svg, ruta_png):
    ruta_svg, ruta_png = Path(ruta_svg).resolve(), Path(ruta_png).resolve()
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={W},{H}", f"--screenshot={ruta_png}",
                    ruta_svg.as_uri()], capture_output=True, timeout=120, check=False)
    if not ruta_png.exists():
        raise RuntimeError(f"Edge no produjo {ruta_png}")
    return ruta_png


def hoja_de_contacto(pngs, destino, columnas=5, ancho=300):
    from PIL import Image
    imgs = [Image.open(p).convert("RGB") for p in pngs]
    alto = int(ancho * H / W)
    filas = math.ceil(len(imgs) / columnas)
    hoja = Image.new("RGB", (columnas * ancho, filas * alto), "white")
    for i, im in enumerate(imgs):
        hoja.paste(im.resize((ancho, alto)), ((i % columnas) * ancho, (i // columnas) * alto))
    hoja.save(destino)
    return destino
