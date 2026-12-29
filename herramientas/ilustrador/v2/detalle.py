"""Piezas para planos detalle: manos grandes, billetes, teléfono y mesa."""
from .base import N, G, TINTA, W, H, f, capsula, escribir, oscuro, claro
from . import cara


def _svg(nodo):
    return escribir([nodo])


def dedo(puntos, radios, piel, o=8, una=True, fundir=True):
    """Un dedo articulado. `puntos` de la base a la yema; `fundir` la base en la palma."""
    seg = list(zip(puntos, radios, puntos[1:], radios[1:]))
    hijos = []
    for i, (a, ra, b, rb) in enumerate(seg):
        if i == 0 and fundir:
            a = (a[0] + (b[0] - a[0]) * 0.45, a[1] + (b[1] - a[1]) * 0.45)
        hijos.append(N("path", d=capsula(a, ra, b, rb), fill=TINTA, stroke=TINTA, stroke_width=2 * o))
    sombra = oscuro(piel, 0.18)
    for a, ra, b, rb in seg:
        hijos.append(N("path", d=capsula(a, ra, b, rb), fill=piel))
    for a, ra, b, rb in seg:
        hijos.append(N("path", d=capsula((a[0] + ra * .5, a[1] + ra * .2), ra * .38,
                                         (b[0] + rb * .5, b[1] + rb * .2), rb * .38), fill=sombra, opacity=.75))
    # pliegue del nudillo
    for p, r, q in zip(puntos[1:-1], radios[1:-1], puntos[2:]):
        dx, dy = q[0] - p[0], q[1] - p[1]
        l = (dx * dx + dy * dy) ** .5 or 1
        nx, ny = -dy / l * r * .55, dx / l * r * .55
        hijos.append(N("path", d=f"M {f(p[0] - nx)} {f(p[1] - ny)} Q {f(p[0] + dx / l * 8)} {f(p[1] + dy / l * 8)} "
                                 f"{f(p[0] + nx)} {f(p[1] + ny)}", fill="none", stroke=oscuro(piel, .38),
                       stroke_width=o * .6, stroke_linecap="round"))
    if una:
        a, b, r = puntos[-2], puntos[-1], radios[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        l = (dx * dx + dy * dy) ** .5 or 1
        u = (dx / l, dy / l)
        hijos.append(N("path", d=capsula((b[0] - u[0] * r * .7, b[1] - u[1] * r * .7), r * .5,
                                         (b[0] + u[0] * r * .2, b[1] + u[1] * r * .2), r * .5),
                       fill=claro(piel, .35), stroke=oscuro(piel, .42), stroke_width=o * .55))
    return _svg(G(*hijos))


def brazo(codo, muneca, piel, manga, o=8):
    puno = (muneca[0] + (codo[0] - muneca[0]) * .16, muneca[1] + (codo[1] - muneca[1]) * .16)
    hijos = [
        N("path", d=capsula(puno, 74, muneca, 66), fill=piel, stroke=TINTA, stroke_width=2 * o),
        N("path", d=capsula(puno, 74, muneca, 66), fill=piel),
        N("path", d=capsula(codo, 130, puno, 88), fill=manga, stroke=TINTA, stroke_width=2 * o),
        N("path", d=capsula(codo, 130, puno, 88), fill=manga),
        N("path", d=capsula((codo[0] + 60, codo[1]), 50, (puno[0] + 40, puno[1] + 10), 30),
          fill=oscuro(manga, .28)),
        N("path", d=capsula(puno, 90, (puno[0] + (codo[0] - puno[0]) * .1, puno[1] + (codo[1] - puno[1]) * .1), 93),
          fill=claro(manga, .08), stroke=TINTA, stroke_width=o),
    ]
    return _svg(G(*hijos))


def palma(a, ra, b, rb, piel, o=8):
    hijos = [N("path", d=capsula(a, ra, b, rb), fill=TINTA, stroke=TINTA, stroke_width=2 * o),
             N("path", d=capsula(a, ra, b, rb), fill=piel),
             N("path", d=capsula((a[0] + ra * .45, a[1]), ra * .4, (b[0] + rb * .45, b[1]), rb * .4),
               fill=oscuro(piel, .18), opacity=.75)]
    return _svg(G(*hijos))


def billete(x, y, giro=0, ancho=330, alto=160, color="#8fbf7a"):
    osc, cl = oscuro(color, .35), claro(color, .4)
    w, h = ancho / 2, alto / 2
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)})">'
            f'<rect x="{-w}" y="{-h}" width="{ancho}" height="{alto}" rx="10" fill="{color}" stroke="{TINTA}" stroke-width="7"/>'
            f'<rect x="{-w + 16}" y="{-h + 14}" width="{ancho - 32}" height="{alto - 28}" rx="6" fill="none" stroke="{osc}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="0" rx="{h * .62}" ry="{h * .66}" fill="{cl}" stroke="{osc}" stroke-width="5"/>'
            f'<text x="0" y="{h * .27}" text-anchor="middle" font-family="Arial Black, Arial" font-size="{f(h * .72)}" fill="{osc}">$</text>'
            + "".join(f'<text x="{sx * (w - 58)}" y="{sy}" text-anchor="middle" font-family="Arial Black, Arial" '
                      f'font-size="34" fill="{osc}">100</text>' for sx in (-1, 1) for sy in (-h + 48, h - 24))
            + "</g>")


def fajo(x, y, giro, n=6, cinta=True, ancho=330, alto=160):
    out = "".join(billete(x + (i % 3) * 3 - 3, y + (n - 1 - i) * 9, giro + ((i * 7) % 5 - 2) * .7, ancho, alto)
                  for i in range(n))
    if cinta:
        out += (f'<g transform="translate({f(x)} {f(y)}) rotate({f(giro)})"><rect x="{ancho * .14}" y="{-alto / 2 - 4}" '
                f'width="62" height="{alto + 8}" fill="#f0e6c8" stroke="{TINTA}" stroke-width="6"/></g>')
    return out


def telefono(uid, x, y, giro, nombre, avatar, dur, escala=1.0):
    """Móvil que vibra y suena: el nombre en grande y la cara de quien llama."""
    vib = ";".join(f"{dx} 0" for dx in (0, 9, -9, 7, -7, 4, 0, 0, 0, 0))
    ondas = ""
    for i, r in enumerate((250, 305, 360)):
        for lado in (-1, 1):
            d = f"M {lado * r * .72:.0f} {-r * .5:.0f} Q {lado * r:.0f} 0 {lado * r * .72:.0f} {r * .5:.0f}"
            ondas += (f'<path d="{d}" fill="none" stroke="#9fe8ff" stroke-width="{14 - i * 3}" stroke-linecap="round" opacity="0">'
                      f'<animate attributeName="opacity" dur="1.2s" begin="{i * .14:.2f}s" repeatCount="indefinite" '
                      f'calcMode="spline" keyTimes="0;0.2;0.6;1" keySplines="0.16 1 0.3 1;0.45 0 0.55 1;0.45 0 0.55 1" '
                      f'values="0;0.95;0;0"/></path>')
    cab = escribir([cara.cabeza(avatar, 0.12, "feliz", (0, 0), f"{uid}av", 5, -1)])
    cid = f"{uid}foto"
    return (f'<g transform="translate({x} {y}) rotate({giro}) scale({escala})">{ondas}<g>'
            f'<animateTransform attributeName="transform" type="translate" dur="1.2s" repeatCount="indefinite" '
            f'calcMode="discrete" values="{vib}"/>'
            f'<rect x="-168" y="-278" width="348" height="580" rx="52" fill="#05040f" opacity="0.45"/>'
            f'<rect x="-178" y="-296" width="348" height="580" rx="52" fill="#23253a" stroke="{TINTA}" stroke-width="10"/>'
            f'<rect x="-156" y="-270" width="304" height="528" rx="28" fill="#1f4f8a" stroke="{TINTA}" stroke-width="6"/>'
            f'<rect x="-56" y="-262" width="104" height="20" rx="10" fill="{TINTA}"/>'
            f'<clipPath id="{cid}"><circle cx="-4" cy="-116" r="104"/></clipPath>'
            f'<circle cx="-4" cy="-116" r="104" fill="#ffd98a"/>'
            f'<g clip-path="url(#{cid})"><ellipse cx="-4" cy="16" rx="104" ry="64" fill="{avatar.color}" stroke="{TINTA}" stroke-width="6"/>'
            f'<g transform="translate(-4 -100) scale(0.66)">{cab}</g></g>'
            f'<circle cx="-4" cy="-116" r="104" fill="none" stroke="{TINTA}" stroke-width="7"/>'
            f'<text x="-4" y="64" text-anchor="middle" font-family="Arial Black, Arial" font-size="68" fill="#ffffff" '
            f'stroke="{TINTA}" stroke-width="8" paint-order="stroke">{nombre}</text>'
            f'<text x="-4" y="112" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="31" '
            f'fill="#cfe6ff">llamada entrante</text>'
            f'<circle cx="-82" cy="184" r="46" fill="#e8484f" stroke="{TINTA}" stroke-width="7"/>'
            f'<circle cx="74" cy="184" r="46" fill="#46c46a" stroke="{TINTA}" stroke-width="7"/>'
            + "".join(f'<path d="M {cx - 20} {196} Q {cx - 26} {172} {cx - 10} {168} L {cx - 3} {180} L {cx - 9} {185} '
                      f'Q {cx - 1} {198} {cx + 10} {200} L {cx + 14} {193} L {cx + 26} {199} Q {cx + 22} {214} {cx + 2} {209} '
                      f'Q {cx - 14} {204} {cx - 20} {196} Z" fill="#ffffff" transform="{t}"/>'
                      for cx, t in ((-82, "rotate(135 -82 184)"), (74, "")))
            + '</g></g>')


def mesa(uid, color="#7a4a2e"):
    """Tablero visto desde arriba en ligera perspectiva, con la luz de una lámpara."""
    out = f'<rect x="-140" y="-100" width="{W + 280}" height="{H + 200}" fill="{color}"/>'
    xs = [-520, -250, 20, 290, 560, 830, 1100, 1370, 1640]
    for i, (a, b) in enumerate(zip(xs, xs[1:])):
        arriba = lambda v: 512 + (v - 512) * .72
        tono = claro(color, .05) if i % 2 else oscuro(color, .07)
        out += (f'<path d="M {f(arriba(a))} -100 L {f(arriba(b))} -100 L {b} {H + 100} L {a} {H + 100} Z" fill="{tono}" '
                f'stroke="{oscuro(color, .5)}" stroke-width="6"/>')
        cx = (a + b) / 2
        for k in range(3):
            y = 120 + (i * 307 + k * 521) % 1300
            out += (f'<path d="M {f(cx - 60)} {y} q 40 -26 110 -6 q 40 12 60 -8" fill="none" stroke="{oscuro(color, .3)}" '
                    f'stroke-width="5" stroke-linecap="round" opacity="0.7"/>')
    out += (f'<defs><radialGradient id="{uid}luz" cx="0.5" cy="0.5" r="0.5">'
            '<stop offset="0" stop-color="#ffe0a0" stop-opacity="0.55"/>'
            '<stop offset="0.6" stop-color="#ffb060" stop-opacity="0.12"/>'
            '<stop offset="1" stop-color="#160a18" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{uid}oscuro" cx="0.45" cy="0.52" r="0.68">'
            '<stop offset="0.3" stop-color="#120818" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#120818" stop-opacity="0.82"/></radialGradient></defs>'
            f'<rect x="-140" y="-100" width="{W + 280}" height="{H + 200}" fill="url(#{uid}oscuro)"/>'
            f'<ellipse cx="470" cy="760" rx="660" ry="720" fill="url(#{uid}luz)">'
            '<animate attributeName="opacity" dur="2.8s" repeatCount="indefinite" calcMode="discrete" '
            'keyTimes="0;0.7;0.73;0.76" values="1;0.8;1;1"/></ellipse>')
    return out
