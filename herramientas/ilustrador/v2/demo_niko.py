"""
Cuatro planos de «GTA IV: la historia de Niko Bellic» con la librería v2.

    python herramientas/ilustrador/v2/demo_niko.py              # SVG, PNG, MP4 y hoja
    python herramientas/ilustrador/v2/demo_niko.py S003 S007    # solo esos
    python herramientas/ilustrador/v2/demo_niko.py --sin-video

Salida: data/ilustraciones/_v2_demo/
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))

from v2 import atmosfera as atm, detalle, escenarios, render  # noqa: E402
from v2.base import transforma, ciclo  # noqa: E402
from v2.camara import Encuadre, encuadrar  # noqa: E402
from v2.personajes import NIKO, DARKO, ROMAN  # noqa: E402
from v2.plano import Plano  # noqa: E402
from v2.poses import POSES  # noqa: E402
from v2.rig import Actor, Vista  # noqa: E402
from v2.rotulos import rotulo  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
SALIDA = os.path.join(RAIZ, "data", "ilustraciones", "_v2_demo")


def llegada():
    """Gran plano general: el carguero entra en el puerto con Niko en la proa."""
    uid, dur = "S001", 4.5
    escena = escenarios.puerto(uid, hz=880)
    detras, delante = escenarios.barco(uid, -270, 1085, ancho=1000)
    quieto = POSES["de_pie"].con(brazo_a=((12, 12), (-6, 42)), brazo_b=((14, 26), (6, 52)),
                                 mano_a="puno", mano_b="puno", cabeza_baja=-2, torso=5)
    niko = Actor(NIKO, quieto, Vista(giro=58), "determinacion", (0.5, -0.2), borde="#ffc08a", luz=1,
                 claves=[(1.6, {}), (2.6, {"pose": quieto.con(cabeza_baja=-9, cabeza_giro=10),
                                           "mirada": (0.7, -0.6)})])
    enc = Encuadre(478, 1168, 0.8)
    mover = (transforma("translate", [0, 3.6], ["-90 0", "0 0"], dur, "0.16 0.8 0.3 1")
             + ciclo("translate", ["0 0", "0 7", "0 0"], 3.0, suma=True))
    return Plano(uid, dur, escena,
                 actores=[(detras, None), (niko, enc), (delante, None)], mover=mover,
                 atmosfera=atm.niebla(uid, 4, 1290, "#5a5fa8", 0.45, 5),
                 rotulos=[rotulo("LIBERTY CITY", 320, 92, t=0.45)],
                 vineta=0.55, foco=(560, 800))


def traicion():
    """Primer plano: el recuerdo pasa del dolor a la rabia."""
    uid, dur = "S003", 4.0
    escena = escenarios.desenfocar(escenarios.guerra(uid, hz=900), uid, 6)
    base = POSES["decidido"]
    niko = Actor(
        NIKO, base.con(cabeza_baja=14, cabeza_ladeo=-7), Vista(giro=14), "dolor", (-0.5, 0.7),
        parpadeos=(0.55, 3.1), borde="#ff8a3d", luz=1,
        claves=[(0.9, {}),
                (1.35, {"pose": base.con(cabeza_baja=18, cabeza_ladeo=-9), "mirada": (-0.6, 0.85)}),
                (1.75, {"pose": base.con(cabeza_baja=6, cabeza_ladeo=3, cabeza_giro=-10),
                        "expresion": "furia", "mirada": (-0.08, -0.1)}),
                (2.1, {"pose": base.con(cabeza_baja=9, cabeza_ladeo=1, cabeza_giro=-8),
                       "mirada": (-0.1, 0.0)})])
    enc = encuadrar("primer", niko.esqueleto(), x=505)
    mover = ciclo("translate", ["0 0", "3 -1", "-3 1", "2 1", "0 0"], 0.42)
    return Plano(uid, dur, escena, actores=[(niko, enc)], mover=mover,
                 atmosfera=atm.polvo(9, 30, "#ffc27a", 250, 1200, 0.8),
                 rotulos=[rotulo("NOS VENDIERON", 1110, 80, caja="#d8343f", t=1.8)],
                 vineta=0.78, foco=(512, 640))


def callejon():
    """Contrapicado bajo la lluvia: Niko encañona a Darko, de rodillas."""
    uid, dur = "S007", 4.2
    escena = escenarios.callejon(uid, hz=850)
    vista = Vista(giro=54, picado=-18)
    apunta = POSES["apuntar"].espejo().con(brazo_a=((20, 58), (8, 62)), brazo_b=((16, -8), (8, 14)),
                                          mano_b="puno", cabeza_baja=9, cabeza_giro=-18)
    baja = apunta.con(brazo_a=((14, 8), (10, 30)), cabeza_baja=12, torso=1)
    niko = Actor(NIKO, baja, vista, "determinacion", (0.6, 0.35), borde="#45e0d0", luz=1,
                 parpadeos=(2.9,), claves=[
                     (0.35, {"pose": baja.con(brazo_a=((14, -6), (10, 16)))}),
                     (0.95, {"pose": apunta.con(brazo_a=((20, 66), (8, 72)), torso=9), "expresion": "furia"}),
                     (1.3, {"pose": apunta})])
    enc_n = encuadrar("contrapicado", niko.esqueleto(), x=278, ajuste=0.85, dy=135)
    ruega = POSES["suplicar"].con(pierna_a=POSES["de_rodillas"].pierna_a,
                                  pierna_b=POSES["de_rodillas"].pierna_b, cabeza_baja=-6)
    alza = POSES["manos_arriba"].con(pierna_a=ruega.pierna_a, pierna_b=ruega.pierna_b,
                                     torso=-10, cabeza_baja=-12, cabeza_ladeo=9,
                                     brazo_a=((56, 34), (158, 30)), brazo_b=((56, 34), (158, 30)))
    darko = Actor(DARKO, ruega, Vista(giro=-36, picado=4), "miedo", (-0.7, -0.6), borde="#ff5d8a", luz=-1,
                  parpadeos=(1.9, 3.4), fase=0.9,
                  claves=[(0.7, {}), (1.15, {"pose": alza, "mirada": (-0.9, -0.7)})])
    enc_d = Encuadre(752, 1425, 1.02)
    temblor = ciclo("translate", ["0 0", "4 0", "-4 1", "3 -1", "0 0"], 0.3)
    return Plano(uid, dur, escena,
                 actores=[(darko, enc_d, temblor), (niko, enc_n)],
                 atmosfera=(atm.lluvia(3, 110, 30, 2, 0.3, 1400)
                            + atm.salpicaduras(5, 1150, 1500)
                            + atm.lluvia(8, 40, 96, 4.5, 0.42, 2500)),
                 rotulos=[rotulo("¿FUISTE TÚ?", 300, 96, t=1.25)],
                 vineta=0.66, foco=(560, 700))


def dinero():
    """Detalle: las manos cuentan billetes y el teléfono no para de sonar."""
    uid, dur = "S008", 4.0
    piel, manga = NIKO.piel, NIKO.color
    mesa = detalle.mesa(uid)
    sueltos = (detalle.fajo(190, 420, -24, 5) + detalle.fajo(120, 660, 14, 3, False)
               + detalle.billete(330, 300, 32))
    movil = detalle.telefono(uid, 716, 632, 9, "ROMAN", ROMAN, dur, escala=0.9)
    # mano izquierda: sostiene el fajo (los dedos asoman por arriba, el pulgar lo pisa)
    izq = detalle.brazo((120, 1640), (300, 1215), piel, manga)
    for i, (bx, tx, ty) in enumerate(((268, 262, 816), (345, 350, 790), (420, 434, 797), (490, 508, 826))):
        izq += detalle.dedo([(bx, 990), ((bx + tx) / 2, 880), (tx, ty)], (40, 37, 31), piel, fundir=False)
    izq += detalle.palma((300, 1215), 72, (365, 1100), 104, piel)
    fajo = detalle.fajo(400, 960, -7, 8, False, 390, 190)
    pulgar_i = detalle.dedo([(292, 1160), (250, 1062), (292, 976)], (58, 47, 37), piel)
    # mano derecha: el pulgar arrastra el billete de arriba, una y otra vez
    der_base = detalle.brazo((920, 1650), (742, 1250), piel, manga)
    der_dedos = "".join(
        detalle.dedo([(720 - i * 6, 1135 + i * 52), (650 - i * 4, 1110 + i * 58), (592 + i * 14, 1094 + i * 62)],
                     (39, 35, 29), piel, una=False) for i in (2, 1))
    der = (der_base + der_dedos + detalle.palma((742, 1250), 74, (712, 1130), 92, piel)
           + detalle.dedo([(690, 1110), (648, 1036), (584, 1016)], (44, 37, 30), piel, una=False))
    suelto = detalle.billete(424, 944, -5, 390, 190)
    pulgar_d = detalle.dedo([(760, 1140), (700, 1018), (580, 942)], (60, 46, 35), piel)

    def pasa(valores):
        return ('<animateTransform attributeName="transform" type="translate" dur="0.8s" '
                'repeatCount="indefinite" calcMode="spline" keyTimes="0;0.45;0.6;1" '
                'keySplines="0.65 0 0.35 1;0.55 0 0.85 0.4;0.16 1 0.3 1" '
                f'values="{valores}"/>')

    # el billete ya contado sale volando al montón, uno por cada pasada
    comun = 'dur="0.8s" begin="0.45s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.55;1"'
    curvas = 'keySplines="0.16 1 0.3 1;0.45 0 0.55 1"'
    vuelo = (f'<g opacity="0"><animate attributeName="opacity" {comun} {curvas} values="1;1;0"/>'
             f'<g><animateTransform attributeName="transform" type="translate" {comun} {curvas} '
             f'values="560 890;230 520;205 470"/><g><animateTransform attributeName="transform" type="rotate" '
             f'{comun} {curvas} values="-4;-38;-26"/>{detalle.billete(0, 0, 0, 330, 164)}</g></g></g>')
    manos = (izq + fajo
             + f"<g>{pasa('0 0;70 -22;78 -24;0 0')}{der}</g>"
             + f"<g>{pasa('0 0;96 -40;150 -60;0 0')}{suelto}</g>"
             + pulgar_i
             + vuelo
             + f"<g>{pasa('0 0;70 -22;78 -24;0 0')}{pulgar_d}</g>")
    entra = transforma("translate", [0, 0.6], ["0 150", "0 0"], dur, "0.16 1 0.3 1")
    escena = escenarios.Capas(mesa, sueltos + movil, "")
    return Plano(uid, dur, escena, actores=[(manos, None)], mover=entra,
                 atmosfera=atm.polvo(4, 22, "#ffe2a8", 300, 1150, 0.7),
                 rotulos=[rotulo("DINERO SUCIO", 290, 88, t=0.35)],
                 vineta=0.6, foco=(520, 800))


PLANOS = {"S001": llegada, "S003": traicion, "S007": callejon, "S008": dinero}


def main(argv):
    video = "--sin-video" not in argv
    pedidos = [a for a in argv if a in PLANOS] or list(PLANOS)
    render.producir([PLANOS[k]() for k in pedidos], SALIDA, video=video)
    print(SALIDA)


if __name__ == "__main__":
    main(sys.argv[1:])
