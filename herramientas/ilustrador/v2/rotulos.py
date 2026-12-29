"""Rótulos que se leen en un móvil: gruesos, con caja y dentro de la zona segura."""
from .base import f, TINTA, W, SEG_X0, SEG_X1, SEG_Y0, SEG_Y1, LLEGA

FUENTE = "'Arial Black', 'Arial Bold', Impact, sans-serif"
MINIMO = 56        # 56 px del lienzo ≈ 70 px en un vídeo de 1080 de ancho
ANCHO_MAX = SEG_X1 - SEG_X0 - 40


def _ancho(texto, tam):
    try:
        from PIL import ImageFont
        fuente = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Black.ttf", int(tam))
        return fuente.getlength(texto)
    except OSError:
        return 0.74 * tam * len(texto)


def rotulo(texto, y, tam=74, color="#ffffff", caja="#f0c23b", t=0.25, x=W / 2, estilo="caja"):
    """
    `texto` puede llevar `\\n`. Entra escalando, subiendo y apareciendo.
    `estilo`: "caja" (texto sobre banda de color) o "trazo" (solo contorno).
    """
    lineas = texto.split("\n")
    tam = max(MINIMO, tam)
    ancho = max(_ancho(l, tam) for l in lineas)
    if ancho > ANCHO_MAX:
        tam = max(MINIMO, tam * ANCHO_MAX / ancho)
        ancho = max(_ancho(l, tam) for l in lineas)
    if ancho > ANCHO_MAX + 1:
        raise ValueError(f"rótulo demasiado largo, pártelo con \\n: {texto!r}")
    alto_linea = tam * 1.22
    alto = alto_linea * len(lineas)
    if not (SEG_Y0 <= y - alto / 2 - 20 and y + alto / 2 + 20 <= SEG_Y1):
        raise ValueError(f"rótulo fuera de la zona segura: {texto!r} en y={y}")
    cuerpo = ""
    for i, linea in enumerate(lineas):
        yy = -alto / 2 + alto_linea * i + tam * 0.98
        w = _ancho(linea, tam)
        if estilo == "caja":
            cuerpo += (f'<rect x="{f(-w / 2 - 24 + 8)}" y="{f(-alto / 2 + alto_linea * i + 10)}" width="{f(w + 48)}" '
                       f'height="{f(alto_linea - 2)}" rx="12" fill="{TINTA}"/>'
                       f'<rect x="{f(-w / 2 - 24)}" y="{f(-alto / 2 + alto_linea * i)}" width="{f(w + 48)}" '
                       f'height="{f(alto_linea - 2)}" rx="12" fill="{caja}" stroke="{TINTA}" stroke-width="6"/>')
        cuerpo += (f'<text x="0" y="{f(yy)}" text-anchor="middle" font-family="{FUENTE}" font-weight="900" '
                   f'font-size="{f(tam)}" textLength="{f(w)}" lengthAdjust="spacingAndGlyphs" fill="{color}" '
                   f'stroke="{TINTA}" stroke-width="{f(tam * 0.17)}" stroke-linejoin="round" '
                   f'paint-order="stroke">{linea}</text>')

    def anim(tipo, valores, suma=False):
        return (f'<animateTransform attributeName="transform" type="{tipo}" begin="{f(t)}s" dur="0.55s" '
                f'fill="freeze" calcMode="spline" keyTimes="0;0.55;1" keySplines="{LLEGA};0.45 0 0.55 1" '
                f'values="{valores}"/>')

    aparece = (f'<set attributeName="opacity" to="0" begin="0s" end="{f(t)}s"/>'
               f'<animate attributeName="opacity" begin="{f(t)}s" dur="0.18s" fill="freeze" '
               f'calcMode="spline" keyTimes="0;1" keySplines="{LLEGA}" values="0;1"/>')
    return (f'<g transform="translate({f(x)} {f(y)})"><g>{anim("translate", "0 60;0 -8;0 0")}'
            f'<g>{anim("scale", "0.55;1.07;1")}<g opacity="1">{aparece}{cuerpo}</g></g></g></g>')
