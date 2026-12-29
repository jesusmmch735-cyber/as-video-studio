"""Lluvia, niebla, humo, polvo, neón, viñeta y grano. Todo en coordenadas del lienzo."""
import base64
import io
import random

from .base import W, H, f


def _grad_radial(id_, color, centro=0.9):
    return (f'<radialGradient id="{id_}"><stop offset="0" stop-color="{color}" stop-opacity="{centro}"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')


def brillo(uid, x, y, rx, ry, color, op=0.8, parpadeo=None):
    """Resplandor blando. `parpadeo` = periodo en segundos de un neón que falla."""
    gid = f"{uid}br{int(x)}_{int(y)}_{int(rx)}"
    anim = ""
    if parpadeo:
        anim = (f'<animate attributeName="opacity" dur="{f(parpadeo)}s" repeatCount="indefinite" '
                f'calcMode="discrete" keyTimes="0;0.55;0.58;0.62;0.66;0.9;0.93" '
                f'values="1;0.25;1;0.4;1;0.6;1"/>')
    return (f'<defs>{_grad_radial(gid, color, op)}</defs>'
            f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="url(#{gid})">{anim}</ellipse>')


def lluvia(semilla, n=130, largo=46, grosor=3, op=0.4, velocidad=1700, viento=-0.22, color="#cfe0ff"):
    """Cortina que se repite sin costura: cada gota se dibuja también un periodo arriba."""
    rnd = random.Random(semilla)
    periodo = H + 200
    d = ""
    for _ in range(n):
        x, y = rnd.uniform(-100, W + 500), rnd.uniform(0, periodo)
        l = largo * rnd.uniform(0.7, 1.35)
        for yy, xx in ((y - 100, x), (y - 100 - periodo, x - viento * periodo)):
            d += f"M {f(xx)} {f(yy)} l {f(viento * l)} {f(l)} "
    dur = periodo / velocidad
    return (f'<g><path d="{d}" fill="none" stroke="{color}" stroke-width="{grosor}" stroke-linecap="round" '
            f'opacity="{op}"/><animateTransform attributeName="transform" type="translate" dur="{f(dur)}s" '
            f'repeatCount="indefinite" values="0 0;{f(viento * periodo)} {periodo}"/></g>')


def salpicaduras(semilla, y0, y1, n=24, color="#cfe0ff"):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y = rnd.uniform(90, W - 90), rnd.uniform(y0, y1)
        p, b = rnd.uniform(0.45, 0.8), rnd.uniform(0, 1)
        out += (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="2" ry="1" fill="none" stroke="{color}" stroke-width="2.5">'
                f'<animate attributeName="rx" dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite" '
                f'calcMode="spline" keyTimes="0;1" keySplines="0.16 1 0.3 1" values="2;24"/>'
                f'<animate attributeName="ry" dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite" '
                f'calcMode="spline" keyTimes="0;1" keySplines="0.16 1 0.3 1" values="1;6"/>'
                f'<animate attributeName="opacity" dur="{f(p)}s" begin="{f(-b)}s" repeatCount="indefinite" '
                f'values="0.8;0"/></ellipse>')
    return out


def niebla(uid, semilla, y, color, op=0.45, n=6, deriva=70):
    rnd = random.Random(semilla)
    gid = f"{uid}niebla{semilla}"
    out = f"<defs>{_grad_radial(gid, color, op)}</defs>"
    for i in range(n):
        x = rnd.uniform(-100, W + 100)
        d = deriva * (1 if i % 2 else -1)
        out += (f'<g><ellipse cx="{f(x)}" cy="{f(y + rnd.uniform(-40, 40))}" rx="{f(rnd.uniform(240, 420))}" '
                f'ry="{f(rnd.uniform(50, 100))}" fill="url(#{gid})"/>'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(rnd.uniform(7, 11))}s" '
                f'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" '
                f'keySplines="0.45 0 0.55 1;0.45 0 0.55 1" values="0 0;{d} 0;0 0"/></g>')
    return out


def humo(uid, x, y, color="#c9cbd6", n=6, alto=360, periodo=3.2, escala=1.0):
    gid = f"{uid}humo{int(x)}"
    out = f"<defs>{_grad_radial(gid, color, 0.6)}</defs>"
    for i in range(n):
        b = periodo * i / n
        dx = (18 if i % 2 else -14) * escala
        comun = f'dur="{f(periodo)}s" begin="{f(-b)}s" repeatCount="indefinite"'
        spl = 'calcMode="spline" keyTimes="0;1" keySplines="0.3 0.6 0.6 1"'
        out += (f'<circle cx="{f(x)}" cy="{f(y)}" r="10" fill="url(#{gid})">'
                f'<animate attributeName="cy" {comun} {spl} values="{f(y)};{f(y - alto)}"/>'
                f'<animate attributeName="cx" {comun} {spl} values="{f(x)};{f(x + dx * 4)}"/>'
                f'<animate attributeName="r" {comun} {spl} values="{f(12 * escala)};{f(80 * escala)}"/>'
                f'<animate attributeName="opacity" {comun} keyTimes="0;0.2;1" values="0;1;0"/></circle>')
    return out


def polvo(semilla, n=40, color="#ffe9b8", y0=200, y1=1200, op=0.7):
    rnd = random.Random(semilla)
    out = ""
    for _ in range(n):
        x, y, r = rnd.uniform(60, W - 60), rnd.uniform(y0, y1), rnd.uniform(1.5, 4.5)
        p = rnd.uniform(4, 8)
        dx, dy = rnd.uniform(-30, 30), rnd.uniform(-60, -10)
        out += (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{color}" opacity="{f(op * rnd.uniform(0.4, 1))}">'
                f'<animateTransform attributeName="transform" type="translate" dur="{f(p)}s" '
                f'begin="{f(-rnd.uniform(0, p))}s" repeatCount="indefinite" calcMode="spline" '
                f'keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1;0.45 0 0.55 1" '
                f'values="0 0;{f(dx)} {f(dy)};0 0"/></circle>')
    return out


def _tesela_grano():
    """Grano fijo generado una vez: un filtro de ruido por fotograma sale carísimo."""
    import numpy as np
    from PIL import Image
    rnd = np.random.default_rng(3)
    lado = 256
    v = rnd.integers(0, 2, (lado // 2, lado // 2), dtype=np.uint8) * 255
    alfa = rnd.integers(0, 17, (lado // 2, lado // 2), dtype=np.uint8)
    im = Image.fromarray(np.dstack([v, alfa]), "LA").resize((lado, lado), Image.NEAREST)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


_GRANO = None


def acabado(uid, vineta=0.6, grano=True, color="#05040f"):
    """Viñeta y grano, lo último que se pinta."""
    global _GRANO
    out = (f'<defs><radialGradient id="{uid}vin" cx="0.5" cy="0.45" r="0.72">'
           f'<stop offset="0.52" stop-color="{color}" stop-opacity="0"/>'
           f'<stop offset="1" stop-color="{color}" stop-opacity="{vineta}"/></radialGradient></defs>'
           f'<rect width="{W}" height="{H}" fill="url(#{uid}vin)"/>')
    if grano:
        _GRANO = _GRANO or _tesela_grano()
        out += (f'<defs><pattern id="{uid}grano" width="256" height="256" patternUnits="userSpaceOnUse">'
                f'<image href="data:image/png;base64,{_GRANO}" width="256" height="256"/></pattern></defs>'
                f'<g><rect x="-256" y="-256" width="{W + 512}" height="{H + 512}" fill="url(#{uid}grano)" opacity="0.55"/>'
                '<animateTransform attributeName="transform" type="translate" dur="0.4s" calcMode="discrete" '
                'repeatCount="indefinite" values="0 0;-74 -38;-22 -96;-110 -12"/></g>')
    return out
