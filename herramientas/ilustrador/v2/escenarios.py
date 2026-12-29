"""
Escenarios reutilizables en tres capas. Cada uno recibe `uid` (ids únicos),
`hz` (altura del horizonte, la de los ojos de la cámara), `semilla` y una
paleta que se puede cambiar clave a clave.

Lo lejano se funde con el color del cielo y lo cercano va casi en silueta: es
lo que da profundidad sin salirse del color plano.
"""
import math
import random
from dataclasses import dataclass

from .base import W, H, TINTA, f, mezcla, oscuro, claro
from .atmosfera import brillo, niebla, humo, polvo

X0, X1 = -140, W + 140


@dataclass
class Capas:
    fondo: str = ""
    medio: str = ""
    frente: str = ""


def _paleta(base, cambios):
    p = dict(base)
    p.update(cambios or {})
    return p


def _grad(id_, paradas, x2=0, y2=1):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in paradas)
    return f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient></defs>'


def _rect(x, y, w, h, fill, borde=0, rx=0, extra="", op=1):
    b = f' stroke="{TINTA}" stroke-width="{borde}"' if borde else ""
    r = f' rx="{rx}"' if rx else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}"{b}{r}{o}>{extra}</rect>'


def _path(d, fill="none", borde=0, color=TINTA, op=1, extra=""):
    b = f' stroke="{color}" stroke-width="{borde}" stroke-linejoin="round" stroke-linecap="round"' if borde else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<path d="{d}" fill="{fill}"{b}{o}>{extra}</path>'


def edificios(y_base, semilla, hmin, hmax, color, luz="#ffd77a", densidad=0.3, x0=X0, x1=X1,
              ancho=(60, 130), borde=0, parpadean=6):
    """Silueta de ciudad con ventanas; unas pocas se apagan y encienden."""
    rnd = random.Random(semilla)
    out, x, vivas = [], x0, parpadean
    while x < x1:
        w, h = rnd.randint(*ancho), rnd.randint(hmin, hmax)
        c = mezcla(color, "#000000", rnd.uniform(0, 0.12))
        y = y_base - h
        out.append(_rect(x, y, w, h + 4, c, borde))
        if rnd.random() < 0.4:
            out.append(_rect(x + w * 0.25, y - 22, w * 0.45, 24, c, borde))
        if rnd.random() < 0.25:
            out.append(_path(f"M {x + w / 2} {y - 20} l 0 -44", borde=4, color=c))
        for wy in range(int(y) + 16, int(y_base) - 14, 24):
            for wx in range(x + 10, x + w - 14, 18):
                if rnd.random() < densidad:
                    anim = ""
                    if vivas and rnd.random() < 0.05:
                        vivas -= 1
                        anim = (f'<animate attributeName="opacity" dur="{rnd.uniform(2, 4):.1f}s" '
                                'calcMode="discrete" repeatCount="indefinite" values="1;0.15;1"/>')
                    out.append(_rect(wx, wy, 8, 11, luz, extra=anim, op=round(rnd.uniform(0.5, 1), 2)))
        x += w + rnd.randint(-8, 6)
    return "".join(out)


def ladrillos(uid, x, y, w, h, color, junta, escala=1.0):
    """Pared de ladrillo como patrón: miles de rectángulos sueltos pesan demasiado."""
    bw, bh = 92 * escala, 40 * escala
    pid = f"{uid}lad{int(x)}{int(y)}"
    c2, c3 = claro(color, 0.07), oscuro(color, 0.14)
    teja = "".join(
        _rect(cx + 2, cy + 2, bw / 2 * 1 - 4, bh / 2 - 4, c, rx=3)
        for cx, cy, c in ((0, 0, color), (bw / 2, 0, c2), (-bw / 4, bh / 2, c3),
                          (bw / 4, bh / 2, color), (bw * 3 / 4, bh / 2, c3)))
    return (f'<defs><pattern id="{pid}" width="{f(bw)}" height="{f(bh)}" patternUnits="userSpaceOnUse">'
            f'{_rect(0, 0, bw, bh, junta)}{teja}</pattern></defs>'
            + _rect(x, y, w, h, f"url(#{pid})"))


# ---------------------------------------------------------------- exteriores

def puerto(uid, hz=900, semilla=7, paleta=None):
    """Puerto de noche con la ciudad al otro lado del agua."""
    c = _paleta(dict(cielo1="#0b1030", cielo2="#2a2f6b", cielo3="#8a4f7d", lejos="#3a3566",
                     cerca="#1c1c44", agua1="#2b2e66", agua2="#0a0d28", luz="#ffd77a"), paleta)
    rnd = random.Random(semilla)
    f_ = [_grad(f"{uid}cielo", [(0, c["cielo1"]), (0.6, c["cielo2"]), (1, c["cielo3"])]),
          _rect(X0, -100, X1 - X0, hz + 110, f"url(#{uid}cielo)")]
    for _ in range(46):
        x, y = rnd.uniform(0, W), rnd.uniform(0, hz * 0.55)
        f_.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{rnd.uniform(1, 2.8):.1f}" fill="#fff6dc">'
                  f'<animate attributeName="opacity" dur="{rnd.uniform(1.5, 3):.1f}s" '
                  f'repeatCount="indefinite" values="0.9;0.25;0.9"/></circle>')
    f_.append(brillo(uid, 190, 480, 190, 190, "#cfd9ff", 0.45))
    f_.append(f'<circle cx="190" cy="480" r="62" fill="#f3f1dc"/>'
              f'<circle cx="172" cy="464" r="13" fill="#dcdac4"/><circle cx="210" cy="498" r="8" fill="#dcdac4"/>')
    for y, op in ((390, 0.5), (500, 0.35)):
        f_.append(f'<g opacity="{op}">' + _path(
            f"M {X0} {y} C 160 {y - 40} 330 {y + 26} 520 {y - 4} C 700 {y - 36} 880 {y + 20} {X1} {y - 14} "
            f"L {X1} {y + 24} C 840 {y + 46} 620 {y + 10} 420 {y + 40} C 250 {y + 62} 60 {y + 28} {X0} {y + 40} Z",
            "#4a4a86") + '<animateTransform attributeName="transform" type="translate" dur="4s" '
            'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.45 0 0.55 1" values="0 0;40 0"/></g>')

    m = [brillo(uid, W / 2, hz - 60, 620, 230, "#ff9a7a", 0.45),
         edificios(hz - 6, semilla + 1, 120, 330, c["lejos"], c["luz"], 0.2, ancho=(46, 90), parpadean=2),
         niebla(uid, semilla, hz - 60, c["cielo3"], 0.3, 4),
         edificios(hz + 4, semilla + 2, 70, 240, c["cerca"], c["luz"], 0.34)]
    # rascacielos con aguja
    m.append(_path(f"M 556 {hz} L 556 {hz - 380} L 578 {hz - 380} L 578 {hz - 430} L 596 {hz - 430} "
                   f"L 604 {hz - 540} L 612 {hz - 430} L 630 {hz - 430} L 630 {hz - 380} L 652 {hz - 380} "
                   f"L 652 {hz} Z", c["cerca"], 4))
    for y in range(int(hz - 360), int(hz - 30), 26):
        m.append(f'<path d="M 570 {y} h 68" stroke="{c["luz"]}" stroke-width="7" stroke-dasharray="9 8" opacity="0.75"/>')
    # la estatua de la antorcha, sobre su isla
    ex, verde = 838, "#4f8f86"
    m.append(_path(f"M {ex - 90} {hz + 14} Q {ex} {hz - 34} {ex + 90} {hz + 14} Z", c["cerca"], 4))
    m.append(_path(f"M {ex - 34} {hz - 14} L {ex - 26} {hz - 92} L {ex + 26} {hz - 92} L {ex + 34} {hz - 14} Z", "#8f8aa8", 5))
    m.append(_path(f"M {ex - 30} {hz - 92} L {ex - 16} {hz - 196} Q {ex} {hz - 216} {ex + 16} {hz - 196} "
                   f"L {ex + 30} {hz - 92} Z", verde, 5))
    m.append(_path(f"M {ex - 10} {hz - 190} L {ex - 40} {hz - 262}", borde=16, color=TINTA))
    m.append(_path(f"M {ex - 10} {hz - 190} L {ex - 40} {hz - 262}", borde=9, color=verde))
    m.append(f'<circle cx="{ex}" cy="{hz - 226}" r="19" fill="{verde}" stroke="{TINTA}" stroke-width="5"/>')
    for a in range(-160, -10, 30):
        r = math.radians(a)
        m.append(_path(f"M {ex + 18 * math.cos(r):.0f} {hz - 226 + 18 * math.sin(r):.0f} "
                       f"L {ex + 36 * math.cos(r):.0f} {hz - 226 + 36 * math.sin(r):.0f}", borde=4, color=verde))
    m.append(brillo(uid, ex - 42, hz - 276, 64, 64, "#ffcf6a", 0.95, parpadeo=2.3))
    m.append(f'<circle cx="{ex - 42}" cy="{hz - 274}" r="11" fill="#ffd36a" stroke="{TINTA}" stroke-width="4"/>')
    # agua y reflejos
    m.append(_grad(f"{uid}agua", [(0, c["agua1"]), (1, c["agua2"])]))
    m.append(_rect(X0, hz, X1 - X0, H - hz + 160, f"url(#{uid}agua)"))
    m.append(_path(f"M {X0} {hz} H {X1}", borde=5))
    for i in range(120):
        y = hz + 12 + rnd.random() ** 1.5 * (H - hz - 40)
        x = rnd.uniform(X0, X1)
        largo = 14 + (y - hz) * 0.14 * rnd.uniform(0.5, 1.6)
        col = c["luz"] if rnd.random() < 0.35 else ("#ff9a7a" if rnd.random() < 0.2 else "#7b86d8")
        p = rnd.uniform(1.6, 3.2)
        m.append(f'<path d="M {f(x)} {f(y)} h {f(largo)}" stroke="{col}" stroke-width="{f(3 + (y - hz) / 130)}" '
                 f'stroke-linecap="round" opacity="0.6">'
                 f'<animateTransform attributeName="transform" type="translate" dur="{p:.1f}s" '
                 f'begin="-{rnd.uniform(0, p):.1f}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
                 f'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0 0;{rnd.randint(14, 34)} 0;0 0"/></path>')

    fr = []
    # boyas y pilotes en primer término
    for x, h, w in ((-20, 300, 74), (68, 190, 56), (990, 250, 64)):
        y = H - h - 40
        fr.append(_path(f"M {x} {H + 60} L {x + 6} {y} Q {x + w / 2} {y - 16} {x + w - 6} {y} L {x + w} {H + 60} Z", "#090a1c", 7))
        fr.append(_path(f"M {x + 4} {y + 36} h {w - 8} M {x + 4} {y + 56} h {w - 8}", borde=10, color="#2b2b52"))
    return Capas("".join(f_), "".join(m), "".join(fr))


def barco(uid, x, y, ancho=1100, color="#8e2f36"):
    """
    Proa de un carguero que mira a la derecha, con la borda a la altura `y`.
    Devuelve (detrás del actor, delante del actor): la barandilla lo abraza.
    """
    x1 = x + ancho
    detras = [
        _path(f"M {x + 40} {y - 250} h 190 v 250 h -190 Z", "#c9c3b4", 7),
        _path(f"M {x + 72} {y - 322} h 76 v 72 h -76 Z", "#23233f", 7),
        _path(f"M {x + 72} {y - 300} h 76", borde=18, color=color),
        humo(uid, x + 110, y - 330, "#b9bddb", 7, 300, 3.4),
    ]
    for i in range(3):
        for j in range(3):
            detras.append(_rect(x + 62 + j * 54, y - 222 + i * 60, 34, 30, "#ffd77a" if (i + j) % 2 else "#4a5080", 5, 5))
    casco = (f"M {x} {y} L {x1} {y - 36} C {x1 - 40} {y + 120} {x1 - 110} {y + 260} {x1 - 150} {y + 330} "
             f"L {x} {y + 340} Z")
    delante = [
        _path(casco, color, 9),
        _path(f"M {x} {y + 190} L {x1 - 86} {y + 160} L {x1 - 150} {y + 330} L {x} {y + 340} Z", oscuro(color, 0.45)),
        _path(f"M {x} {y + 34} L {x1 - 20} {y}", borde=16, color="#efe8d6"),
        _path(casco, "none", 9),
    ]
    for i in range(6):
        cx = x + 120 + i * 130
        delante.append(f'<circle cx="{cx}" cy="{y + 108 - i * 4}" r="24" fill="#ffd77a" stroke="{TINTA}" stroke-width="9"/>')
    base = lambda xx: y - 36 * (xx - x) / ancho
    for i in range(int(ancho // 92) + 1):
        xx = x + 14 + i * 92
        if xx > x1:
            break
        delante.append(_path(f"M {xx} {base(xx)} v -74", borde=15))
        delante.append(_path(f"M {xx} {base(xx)} v -74", borde=7, color="#8f95bd"))
    for dh in (74, 38):
        d = f"M {x} {y - dh} L {x1 - 8} {y - 36 - dh}"
        delante.append(_path(d, borde=15) + _path(d, borde=7, color="#aab0d8"))
    # estela y espuma: el casco se asienta en el agua en vez de flotar encima
    linea = y + 318
    delante.append(_path(f"M {x} {linea} Q {x + ancho * .5} {linea - 18} {x1 - 130} {linea - 6} "
                         f"Q {x1 - 40} {linea + 10} {x1 + 60} {linea + 30} L {x1 + 60} {H + 160} L {x} {H + 160} Z",
                         "#141743", 0))
    rnd = random.Random(4)
    for i in range(26):
        xx = x + 300 + i * 30 + rnd.uniform(-10, 10)
        yy = linea + rnd.uniform(-12, 22)
        delante.append(f'<path d="M {f(xx)} {f(yy)} q 16 -12 34 0" fill="none" stroke="#cdd6ff" stroke-width="6" '
                       f'stroke-linecap="round" opacity="0.7"><animateTransform attributeName="transform" '
                       f'type="translate" dur="{rnd.uniform(.8, 1.5):.2f}s" repeatCount="indefinite" calcMode="spline" '
                       f'keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0 0;-18 5;0 0"/></path>')
    for i in range(40):
        xx, yy = rnd.uniform(x + 300, x1), linea + 40 + rnd.random() * 170
        col = color if i % 2 else "#efe8d6"
        delante.append(f'<path d="M {f(xx)} {f(yy)} h {rnd.randint(30, 90)}" stroke="{col}" stroke-width="7" '
                       f'stroke-linecap="round" opacity="0.45"><animateTransform attributeName="transform" '
                       f'type="translate" dur="{rnd.uniform(1.4, 2.6):.2f}s" repeatCount="indefinite" calcMode="spline" '
                       f'keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0 0;{rnd.randint(14, 30)} 0;0 0"/></path>')
    return "".join(detras), "".join(delante)


def callejon(uid, hz=800, semilla=11, paleta=None):
    """Callejón en perspectiva de un punto, con un neón que falla."""
    c = _paleta(dict(cielo1="#141232", cielo2="#5b3a6e", pared="#6a3b40", junta="#341c28",
                     suelo1="#2e3152", suelo2="#0d0e1f", neon="#ff4f7d", neon2="#45e0d0"), paleta)
    rnd = random.Random(semilla)
    vx = W / 2 + 40
    f_ = [_grad(f"{uid}cielo", [(0, c["cielo1"]), (1, c["cielo2"])]),
          _rect(X0, -200, X1 - X0, hz + 360, f"url(#{uid}cielo)"),
          edificios(hz, semilla, 180, 560, "#2c2450", densidad=0.22, x0=230, x1=800, parpadean=3),
          brillo(uid, vx, hz - 40, 330, 280, "#ff8fa8", 0.5),
          niebla(uid, semilla, hz - 30, "#8d6aa8", 0.45, 5)]

    def pared(lado):
        # la pared se va hacia el punto de fuga
        borde = 0 if lado < 0 else W
        cerca = X0 if lado < 0 else X1
        lejos = vx + lado * 210
        suelo_lejos, suelo_cerca = hz + 30, H + 120
        d = f"M {cerca} -200 L {lejos} {hz - 420} L {lejos} {suelo_lejos} L {cerca} {suelo_cerca} Z"
        cid = f"{uid}par{lado + 1}"
        out = [f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">',
               ladrillos(uid, min(cerca, lejos), -200, abs(lejos - cerca), H + 400,
                         c["pared"], c["junta"]),
               _grad(f"{uid}som{lado + 1}", [(0, "#0b0920"), (1, "#3a2050")], 1 if lado < 0 else -1, 0),
               _rect(X0, -200, X1 - X0, H + 400, f"url(#{uid}som{lado + 1})", op=0.45), "</g>",
               _path(d, "none", 8)]
        # ventanas y puerta en perspectiva
        for k, (t, alto) in enumerate(((0.30, -330), (0.68, -300), (0.30, -640), (0.68, -560))):
            x = cerca + (lejos - cerca) * (t + 0.08)
            e = 1.25 - t
            y = hz + alto * e
            wv, hv = 110 * e, 170 * e
            encendida = (k + (lado > 0)) % 3 == 0
            out.append(_path(f"M {x - wv / 2} {y} l {wv} {18 * e * -lado} l 0 {hv} l {-wv} {-18 * e * -lado} Z",
                             "#ffcf7a" if encendida else "#1b1838", 7))
            out.append(_path(f"M {x} {y + 9 * e * -lado} l 0 {hv}", borde=6))
            if encendida:
                out.append(brillo(uid, x, y + hv / 2, wv * 1.4, hv, "#ffcf7a", 0.35))
        return "".join(out)

    m = [pared(-1), pared(1)]
    m.append(_grad(f"{uid}suelo", [(0, c["suelo1"]), (1, c["suelo2"])]))
    m.append(_path(f"M {X0} {H + 120} L {vx - 210} {hz + 30} L {vx + 210} {hz + 30} L {X1} {H + 120} Z",
                   f"url(#{uid}suelo)", 7))
    for x in (-60, 250, 560, 900, 1120):
        m.append(_path(f"M {vx + (x - vx) * 0.24} {hz + 32} L {x} {H + 100}", borde=4, color="#0b0b1c", op=0.55))
    # charcos con el reflejo de los neones
    for x, y, rx, col in ((270, hz + 420, 190, c["neon"]), (760, hz + 300, 150, c["neon2"]),
                          (560, hz + 590, 230, c["neon"])):
        m.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * 0.16}" fill="#10122c" opacity="0.75"/>')
        m.append(brillo(uid, x + 20, y, rx * 0.8, rx * 0.12, col, 0.75, parpadeo=2.7))
    # escalera de incendios
    for y in (hz - 470, hz - 200):
        m.append(_path(f"M {X1} {y} L {vx + 250} {y + 46} M {X1} {y - 70} L {vx + 250} {y - 6}", borde=10))
        for i in range(7):
            x = vx + 260 + i * 46
            m.append(_path(f"M {x} {y + 44 - i * 6} v -52", borde=6))
    m.append(_path(f"M {vx + 320} {hz - 430} L {vx + 420} {hz - 205}", borde=12))
    # neón vertical
    nx, ny = 208, hz - 400
    m.append(brillo(uid, nx, ny + 140, 170, 300, c["neon"], 0.55, parpadeo=1.9))
    m.append(_rect(nx - 46, ny, 92, 290, "#190f26", 8, 14))
    letras = "".join(f'<text x="{nx}" y="{ny + 70 + i * 64}" text-anchor="middle" font-family="Arial Black, Arial" '
                     f'font-size="56" fill="#ffe3ec" stroke="{c["neon"]}" stroke-width="7" paint-order="stroke">{l}</text>'
                     for i, l in enumerate("BAR"))
    m.append(f'<g>{letras}<animate attributeName="opacity" dur="1.9s" repeatCount="indefinite" calcMode="discrete" '
             'keyTimes="0;0.55;0.58;0.62;0.66;0.9;0.93" values="1;0.25;1;0.4;1;0.6;1"/></g>')
    # bolsas y cubo
    bx = vx + 330
    for dx, r in ((0, 62), (80, 50), (44, 40)):
        m.append(_path(f"M {bx + dx - r} {hz + 190} Q {bx + dx - r} {hz + 190 - r * 1.4} {bx + dx} {hz + 190 - r * 1.3} "
                       f"Q {bx + dx + r} {hz + 190 - r * 1.3} {bx + dx + r} {hz + 190} Z", "#17182e", 7))

    fr = [_path(f"M {X0} {H - 360} L 96 {H - 330} L 120 {H + 90} L {X0} {H + 90} Z", "#0b0a1a", 8),
          _path(f"M {X0} {H - 396} L 112 {H - 362} L 112 {H - 320} L {X0} {H - 354} Z", "#17152e", 8),
          _path(f"M {X0} 120 C 200 190 600 90 {X1} 210", borde=9, color="#08081a"),
          _path(f"M {X0} 60 C 300 170 700 40 {X1} 110", borde=6, color="#08081a")]
    for i in range(3):
        fr.append(humo(uid, 930 + i * 20, H - 190, "#b9aed6", 4, 380, 3.0 + i * 0.4, 1.1))
    return Capas("".join(f_), "".join(m), "".join(fr))


def calle_noche(uid, hz=820, semilla=3, paleta=None):
    c = _paleta(dict(cielo1="#0e1233", cielo2="#3b3a78", lejos="#34305e", cerca="#1d1c40",
                     acera="#3a3a5c", calzada="#181930", luz="#ffd77a"), paleta)
    f_ = [_grad(f"{uid}cielo", [(0, c["cielo1"]), (1, c["cielo2"])]),
          _rect(X0, -200, X1 - X0, hz + 360, f"url(#{uid}cielo)"),
          edificios(hz, semilla, 250, 620, c["lejos"], c["luz"], 0.2, parpadean=4)]
    m = [edificios(hz + 40, semilla + 5, 90, 330, c["cerca"], c["luz"], 0.3, ancho=(120, 220), borde=5),
         _rect(X0, hz + 40, X1 - X0, 70, c["acera"], 5),
         _rect(X0, hz + 110, X1 - X0, H, c["calzada"], 5)]
    for i in range(6):
        y = hz + 180 + i * i * 22
        m.append(_path(f"M {512 - 14 - i * 4} {y} h {28 + i * 8} l 8 {20 + i * 9} h {-44 - i * 8} Z", "#d9d2a8", op=0.7))
    for x in (170, 860):
        m.append(_path(f"M {x} {hz + 80} v -470 q 0 -30 {40 if x < 512 else -40} -30", borde=15))
        lx = x + (44 if x < 512 else -44)
        m.append(_path(f"M {lx - 40} {hz + 90} L {lx - 8} {hz - 416} L {lx + 8} {hz - 416} L {lx + 40} {hz + 90} Z",
                       "#ffe7a8", op=0.13))
        m.append(brillo(uid, lx, hz - 418, 110, 90, "#ffdf90", 0.85))
    fr = [_path(f"M {X0} {H - 260} h 210 v 330 h -210 Z", "#0a0a1c", 8),
          _path(f"M {W - 40} {H - 420} h 60 v 480 h -60 Z", "#0a0a1c", 8)]
    return Capas("".join(f_), "".join(m), "".join(fr))


def guerra(uid, hz=850, semilla=5, paleta=None):
    """Bosque quemado y ruinas, para los recuerdos de guerra."""
    c = _paleta(dict(cielo1="#3a1c1a", cielo2="#c9622f", cielo3="#f0b05a", lejos="#7a3a2a",
                     cerca="#3f1f1c", suelo="#2a1714"), paleta)
    rnd = random.Random(semilla)
    f_ = [_grad(f"{uid}cielo", [(0, c["cielo1"]), (0.65, c["cielo2"]), (1, c["cielo3"])]),
          _rect(X0, -200, X1 - X0, hz + 360, f"url(#{uid}cielo)"),
          brillo(uid, 320, hz - 120, 420, 330, "#ffd27a", 0.6)]
    for _ in range(5):
        f_.append(humo(uid, rnd.randint(80, 940), hz - 40, "#2a1614", 6, 640, rnd.uniform(4, 6), 2.2))

    def arbol(x, y, h, color, g):
        out = [_path(f"M {x} {y} L {x + rnd.randint(-10, 10)} {y - h}", borde=g, color=color)]
        for k in range(5):
            yy = y - h * (0.35 + k * 0.13)
            lado = -1 if k % 2 else 1
            out.append(_path(f"M {x} {yy} l {lado * rnd.randint(30, 80)} {-rnd.randint(30, 90)}",
                             borde=g * 0.4, color=color))
        return "".join(out)

    m = [arbol(x, hz + 30, rnd.randint(200, 380), c["lejos"], 12) for x in range(-60, 1100, 90)]
    m.append(_path(f"M {X0} {hz + 20} Q 300 {hz - 46} 560 {hz + 10} Q 820 {hz + 60} {X1} {hz - 10} "
                   f"L {X1} {H + 160} L {X0} {H + 160} Z", c["cerca"], 6))
    m.append(_path(f"M 690 {hz + 20} L 690 {hz - 260} L 740 {hz - 290} L 766 {hz - 200} L 820 {hz - 240} "
                   f"L 850 {hz - 130} L 900 {hz - 150} L 900 {hz + 30} Z", c["suelo"], 7))
    m.append(_path(f"M {X0} {hz + 230} Q 512 {hz + 180} {X1} {hz + 250} L {X1} {H + 160} L {X0} {H + 160} Z",
                   c["suelo"], 6))
    fr = [arbol(30, H + 40, 980, "#120a0a", 46), arbol(1010, H + 40, 760, "#120a0a", 36),
          polvo(semilla, 50, "#ffb35a", 200, 1300, 0.95)]
    return Capas("".join(f_), "".join(m), "".join(fr))


# ---------------------------------------------------------------- interiores

def _habitacion(uid, hz, pared, suelo, zocalo=None):
    suelo_y = hz + 190
    out = [_grad(f"{uid}pared", [(0, oscuro(pared, 0.35)), (1, pared)]),
           _rect(X0, -200, X1 - X0, suelo_y + 200, f"url(#{uid}pared)"),
           _rect(X0, suelo_y, X1 - X0, H - suelo_y + 160, suelo, 6)]
    for x in range(-500, 1600, 150):
        out.append(_path(f"M {512 + (x - 512) * 0.45} {suelo_y} L {x} {H + 100}", borde=4, color=oscuro(suelo, 0.3)))
    if zocalo:
        out.append(_rect(X0, suelo_y - 30, X1 - X0, 30, zocalo, 5))
    return "".join(out)


def _ventana_noche(uid, x, y, w, h, semilla):
    cid = f"{uid}ven{int(x)}"
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            + _rect(x, y, w, h, "#1b2154")
            + f'<g clip-path="url(#{cid})">'
            + edificios(y + h, semilla, int(h * 0.25), int(h * 0.7), "#2c2f66", densidad=0.3, x0=int(x), x1=int(x + w), ancho=(34, 60))
            + "</g>" + _rect(x, y, w, h, "none", 14)
            + _path(f"M {x + w / 2} {y} v {h} M {x} {y + h / 2} h {w}", borde=10))


def piso(uid, hz=800, semilla=21, paleta=None):
    c = _paleta(dict(pared="#7d6a4a", suelo="#4a2f26", sofa="#8a3f34", luz="#ffd98a"), paleta)
    f_ = [_habitacion(uid, hz, c["pared"], c["suelo"], oscuro(c["pared"], 0.45))]
    for x in range(-100, 1100, 120):
        f_.append(_path(f"M {x} -100 V {hz + 160}", borde=34, color=claro(c["pared"], 0.08), op=0.5))
    m = [_ventana_noche(uid, 600, hz - 520, 260, 360, semilla),
         _rect(90, hz - 430, 200, 150, "#2f5a68", 10),
         _rect(108, hz - 412, 164, 114, "#d9b26a", 0),
         _rect(100, hz - 20, 420, 190, c["sofa"], 9, 40),
         _rect(80, hz + 90, 460, 120, oscuro(c["sofa"], 0.15), 9, 34),
         _path(f"M 900 {hz + 220} v -460", borde=14),
         _path(f"M 846 {hz - 230} L 954 {hz - 230} L 930 {hz - 330} L 870 {hz - 330} Z", c["luz"], 8),
         brillo(uid, 900, hz - 230, 340, 320, c["luz"], 0.45)]
    fr = [_path(f"M {X0} {H - 250} Q 120 {H - 330} 230 {H - 200} L 260 {H + 90} L {X0} {H + 90} Z", "#1c1014", 9)]
    return Capas("".join(f_), "".join(m), "".join(fr))


def almacen(uid, hz=820, semilla=31, paleta=None):
    c = _paleta(dict(pared="#3c4a55", suelo="#2a2b33", caja="#9a7446", luz="#ffe6a8"), paleta)
    f_ = [_habitacion(uid, hz, c["pared"], c["suelo"])]
    for x in range(-100, 1150, 46):
        f_.append(_path(f"M {x} -100 V {hz + 188}", borde=8, color=oscuro(c["pared"], 0.3), op=0.6))
    rnd = random.Random(semilla)
    m = []
    for x0, n in ((-30, 4), (120, 2), (770, 3), (920, 5)):
        for i in range(n):
            y = hz + 200 - (i + 1) * 130
            x = x0 + rnd.randint(-14, 14)
            m.append(_rect(x, y, 140, 130, c["caja"], 7, 4))
            m.append(_path(f"M {x + 14} {y + 14} L {x + 126} {y + 116} M {x + 126} {y + 14} L {x + 14} {y + 116}",
                           borde=9, color=oscuro(c["caja"], 0.3)))
    m.append(_path(f"M 512 -100 v {hz - 420}", borde=7))
    m.append(_path(f"M 512 {hz - 330} L 90 {hz + 330} Q 512 {hz + 420} 934 {hz + 330} Z", c["luz"], op=0.14))
    m.append(_path(f"M 440 {hz - 286} Q 512 {hz - 380} 584 {hz - 286} Z", "#23303a", 8))
    m.append(brillo(uid, 512, hz - 280, 130, 90, c["luz"], 0.9, parpadeo=3.1))
    fr = [_rect(-70, H - 270, 250, 300, "#120f16", 9, 6), _rect(900, H - 190, 250, 300, "#120f16", 9, 6),
          polvo(semilla, 46, c["luz"], 300, 1200, 0.6)]
    return Capas("".join(f_), "".join(m), "".join(fr))


def oficina(uid, hz=800, semilla=41, paleta=None):
    c = _paleta(dict(pared="#54506e", suelo="#2c2740", mesa="#6b3f2c", luz="#ffd98a"), paleta)
    f_ = [_habitacion(uid, hz, c["pared"], c["suelo"], oscuro(c["pared"], 0.4))]
    m = [_ventana_noche(uid, 190, hz - 560, 640, 470, semilla)]
    for i in range(12):
        m.append(_path(f"M 190 {hz - 550 + i * 22} h 640", borde=5, color="#8d88a8", op=0.45))
    m += [_rect(40, hz - 260, 110, 440, "#3a3654", 8),
          _rect(880, hz - 200, 130, 380, "#3a3654", 8),
          _rect(130, hz + 130, 760, 60, c["mesa"], 9, 8),
          _rect(160, hz + 190, 700, 330, oscuro(c["mesa"], 0.3), 9),
          brillo(uid, 760, hz + 40, 260, 200, c["luz"], 0.5),
          _path(f"M 760 {hz + 130} v -110 q -10 -34 -50 -30", borde=12),
          _path(f"M 664 {hz + 26} q 20 -52 70 -34 Z", "#2f6e55", 8)]
    fr = [_path(f"M {X0} {H - 220} h 300 v 320 h -300 Z", "#120d1a", 9)]
    return Capas("".join(f_), "".join(m), "".join(fr))


def coche(uid, hz=720, semilla=51, paleta=None):
    """Interior visto desde el asiento de atrás hacia el parabrisas."""
    c = _paleta(dict(cielo1="#10163c", cielo2="#4a3f7a", tablero="#201a2c", techo="#120f1e", luz="#ffd77a"), paleta)
    f_ = [_grad(f"{uid}cielo", [(0, c["cielo1"]), (1, c["cielo2"])]),
          _rect(X0, -200, X1 - X0, H + 300, f"url(#{uid}cielo)"),
          edificios(hz + 120, semilla, 150, 460, "#27244e", c["luz"], 0.3),
          _rect(X0, hz + 120, X1 - X0, H, "#14142a")]
    rnd = random.Random(semilla)
    for i in range(10):                     # farolas que pasan
        y = hz - rnd.randint(60, 330)
        lado = -1 if i % 2 else 1
        x = 512 + lado * 60
        col = rnd.choice([c["luz"], "#ff7a7a", "#8fd0ff"])
        anim = (f'<animate attributeName="cx" dur="1.6s" begin="-{i * 0.16:.2f}s" repeatCount="indefinite" '
                f'calcMode="spline" keyTimes="0;1" keySplines="0.55 0 0.85 0.4" values="{x};{512 + lado * 720}"/>'
                f'<animate attributeName="r" dur="1.6s" begin="-{i * 0.16:.2f}s" repeatCount="indefinite" values="3;26"/>')
        f_.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}" opacity="0.8">{anim}</circle>')
    m = [_path(f"M {X0} -200 H {X1} V {hz - 420} Q 512 {hz - 500} {X0} {hz - 420} Z", c["techo"], 10),
         _path(f"M {X0} -200 L 60 {hz - 430} L 10 {hz + 200} L {X0} {hz + 260} Z", c["techo"], 10),
         _path(f"M {X1} -200 L 964 {hz - 430} L 1014 {hz + 200} L {X1} {hz + 260} Z", c["techo"], 10),
         _rect(442, hz - 440, 140, 56, "#1a1626", 9, 20),
         _path(f"M {X0} {hz + 200} Q 512 {hz + 90} {X1} {hz + 200} L {X1} {H + 100} L {X0} {H + 100} Z", c["tablero"], 10),
         f'<circle cx="300" cy="{hz + 360}" r="170" fill="none" stroke="{TINTA}" stroke-width="56"/>',
         f'<circle cx="300" cy="{hz + 360}" r="170" fill="none" stroke="#3a2f48" stroke-width="38"/>',
         brillo(uid, 620, hz + 230, 200, 80, "#6ae0c0", 0.5)]
    fr = [_path(f"M {X0} {H - 420} Q 40 {H - 520} 150 {H - 420} L 210 {H + 90} L {X0} {H + 90} Z", "#0c0914", 10),
          _path(f"M {X1} {H - 420} Q 984 {H - 520} 874 {H - 420} L 814 {H + 90} L {X1} {H + 90} Z", "#0c0914", 10)]
    return Capas("".join(f_), "".join(m), "".join(fr))


def iglesia(uid, hz=820, semilla=61, paleta=None):
    c = _paleta(dict(pared="#b9a583", suelo="#6e4c36", alfombra="#8f2230"), paleta)
    f_ = [_habitacion(uid, hz, c["pared"], c["suelo"])]
    cols = ["#c0282f", "#2f6e9c", "#e8b84a", "#4f8a4b", "#8a4ab0"]
    m = []
    for x in (90, 810):
        d = f"M {x} {hz - 60} V {hz - 500} Q {x + 62} {hz - 620} {x + 124} {hz - 500} V {hz - 60} Z"
        cid = f"{uid}vit{x}"
        m.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">')
        for i in range(12):
            for j in range(3):
                m.append(_rect(x + j * 42, hz - 620 + i * 50, 42, 50, cols[(i + j) % 5], 4))
        m.append("</g>" + _path(d, "none", 12))
    m.append(_path(f"M 280 {hz + 190} V {hz - 380} Q 512 {hz - 700} 744 {hz - 380} V {hz + 190}",
                   borde=30, color=oscuro(c["pared"], 0.35)))
    m.append(_path(f"M 512 {hz - 460} v 230 M 440 {hz - 390} h 144", borde=30))
    m.append(_path(f"M 512 {hz - 460} v 230 M 440 {hz - 390} h 144", borde=16, color="#d9b25a"))
    m.append(_path(f"M 430 {hz + 190} H 594 L 780 {H + 100} H 244 Z", c["alfombra"], 8))
    m.append(_path(f"M 100 {hz - 500} L 560 {H} H 320 L 90 {hz - 300} Z", "#fff1c4", op=0.16))
    fr = []
    for x in (-90, 830):
        fr += [_rect(x, H - 330, 280, 70, "#4a2c1c", 9, 10), _rect(x, H - 262, 280, 340, "#32190f", 9)]
    fr.append(polvo(semilla, 30, "#fff3c4", 300, 1200, 0.6))
    return Capas("".join(f_), "".join(m), "".join(fr))


ESCENARIOS = {f_.__name__: f_ for f_ in (puerto, callejon, calle_noche, guerra, piso, almacen,
                                         oficina, coche, iglesia)}


def desenfocar(capas, uid, radio=7):
    """Poca profundidad de campo para primeros planos: fondo y medio fuera de foco."""
    def borroso(svg, n):
        fid = f"{uid}foco{n}"
        return (f'<defs><filter id="{fid}" filterUnits="userSpaceOnUse" x="{X0}" y="-200" width="{X1 - X0}" '
                f'height="{H + 400}"><feGaussianBlur stdDeviation="{radio}"/></filter></defs>'
                f'<g filter="url(#{fid})">{svg}</g>')
    return Capas(borroso(capas.fondo, 1), borroso(capas.medio, 2), capas.frente)
