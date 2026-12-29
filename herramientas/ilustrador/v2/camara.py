"""
Gramática de cámara: el tipo de plano decide la escala y dónde cae cada cosa.

Cada tipo ata dos referencias del cuerpo a dos alturas de la pantalla, todas
dentro de la zona segura vertical (y 215..1198).
"""
from .base import f

# tipo: (marca_1, y_1, marca_2, y_2, horizonte, picado por defecto)
PLANOS = {
    "gran_general": ("coronilla", 850, "pies", 1070, 900, 0),
    "general": ("coronilla", 480, "pies", 1180, 700, 0),
    "americano": ("coronilla", 350, "rodillas", 1210, 800, 0),
    "medio": ("coronilla", 330, "cintura", 1130, 760, 0),
    "primer": ("coronilla", 270, "barbilla", 1040, 720, 0),
    "primerisimo": ("coronilla", 130, "barbilla", 1190, 700, 0),
    "detalle": ("mano_a", 760, "mano_b", 760, 700, 0),
    "picado": ("coronilla", 420, "pies", 1150, 300, 26),
    "contrapicado": ("coronilla", 290, "cintura", 1100, 1050, -15),
    # el actor de primer término, de espaldas y a un lado (x≈220)
    "sobre_hombro": ("coronilla", 560, "pecho", 1240, 700, 0),
}


class Encuadre:
    def __init__(self, x, y, s, espejo=False):
        self.x, self.y, self.s, self.espejo = x, y, s, espejo

    def punto(self, q):
        """De coordenadas locales del actor a píxeles del lienzo."""
        return (self.x + q[0] * self.s, self.y + q[1] * self.s)

    def transform(self):
        return f"translate({f(self.x)} {f(self.y)}) scale({f(self.s)})"


def encuadrar(tipo, esq, x=512, ajuste=1.0, dy=0.0):
    """
    Coloca al actor para el plano pedido, con la cabeza (o la mano) en `x`.
    `ajuste` escala alrededor de la primera referencia y `dy` la desplaza.
    """
    m1, y1, m2, y2, _, _ = PLANOS[tipo]
    a, b = esq.marca(m1), esq.marca(m2)
    if tipo == "detalle":
        # lo más cerca posible sin que las dos manos se salgan del encuadre
        s = min(4.0, 520 / max(1.0, abs(b[0] - a[0]))) * ajuste
        cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        return Encuadre(x - cx * s, y1 + dy - cy * s, s)
    s = (y2 - y1) / (b[1] - a[1]) * ajuste
    ancla = esq.marca("cabeza")
    return Encuadre(x - ancla[0] * s, y1 + dy - a[1] * s, s)


def horizonte(tipo):
    return PLANOS[tipo][4]


def picado(tipo):
    return PLANOS[tipo][5]
