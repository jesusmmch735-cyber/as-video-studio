"""
Poses por ángulos, en grados y en el sistema del propio cuerpo.

Cada segmento es (abre, avanza): `abre` separa del cuerpo en el plano frontal
(0 cuelga, 90 horizontal hacia su lado, 180 arriba, negativo cruza por
delante) y `avanza` lo saca hacia el frente (90 apunta adelante). El lado "a"
es el que queda a la IZQUIERDA de la pantalla con el personaje de frente, el
"b" a la derecha.
"""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Pose:
    brazo_a: tuple = ((10, 0), (6, 6))     # ((hombro), (codo→muñeca))
    brazo_b: tuple = ((10, 0), (6, 6))
    mano_a: str = "relajada"               # relajada puno abierta senala pistola sujeta
    mano_b: str = "relajada"
    pierna_a: tuple = ((5, 0), (2, 0))     # ((muslo), (espinilla))
    pierna_b: tuple = ((5, 0), (2, 0))
    torso: float = 0.0                     # inclinación hacia delante
    ladeo: float = 0.0                     # inclinación lateral (+ a la derecha)
    cabeza_giro: float = 0.0               # + mira a la derecha
    cabeza_ladeo: float = 0.0
    cabeza_baja: float = 0.0               # + mentón abajo
    objeto: str = ""                       # "telefono" en la mano b

    def con(self, **c):
        return replace(self, **c)

    def espejo(self):
        """El mismo gesto con el otro lado del cuerpo."""
        return replace(self, brazo_a=self.brazo_b, brazo_b=self.brazo_a, mano_a=self.mano_b,
                       mano_b=self.mano_a, pierna_a=self.pierna_b, pierna_b=self.pierna_a,
                       ladeo=-self.ladeo, cabeza_giro=-self.cabeza_giro,
                       cabeza_ladeo=-self.cabeza_ladeo)


POSES = {
    "de_pie": Pose(),
    "decidido": Pose(brazo_a=((17, 0), (8, 4)), brazo_b=((17, 0), (8, 4)), mano_a="puno",
                     mano_b="puno", pierna_a=((11, 0), (8, 0)), pierna_b=((11, 0), (8, 0)),
                     cabeza_baja=6),
    "caminar": Pose(brazo_a=((8, 28), (6, 52)), brazo_b=((8, -24), (6, -4)),
                    pierna_a=((4, -22), (3, -42)), pierna_b=((4, 26), (3, 10)), torso=5),
    "correr": Pose(brazo_a=((14, 52), (6, 128)), brazo_b=((16, -48), (14, 34)), mano_a="puno",
                   mano_b="puno", pierna_a=((4, -28), (3, -98)), pierna_b=((4, 58), (3, -8)),
                   torso=20),
    "senalar": Pose(brazo_b=((52, 48), (78, 40)), mano_b="senala", torso=4),
    "apuntar": Pose(brazo_a=((2, 58), (-22, 66)), brazo_b=((22, 82), (16, 88)),
                    mano_a="relajada", mano_b="pistola", pierna_a=((10, -12), (8, -18)),
                    pierna_b=((10, 20), (8, 2)), torso=4, cabeza_baja=5),
    "arma_baja": Pose(brazo_a=((12, 4), (8, 14)), brazo_b=((14, 26), (10, 34)), mano_b="pistola",
                      pierna_a=((10, -12), (8, -18)), pierna_b=((10, 20), (8, 2)), torso=2),
    "brazos_cruzados": Pose(brazo_a=((10, 20), (-94, 24)), brazo_b=((8, 30), (-86, 42)),
                            mano_a="puno", mano_b="relajada"),
    "manos_cabeza": Pose(brazo_a=((112, 8), (206, 4)), brazo_b=((112, 8), (206, 4)),
                         mano_a="abierta", mano_b="abierta", cabeza_baja=12, torso=8),
    "manos_arriba": Pose(brazo_a=((82, 26), (164, 22)), brazo_b=((82, 26), (164, 22)),
                         mano_a="abierta", mano_b="abierta"),
    "suplicar": Pose(brazo_a=((34, 46), (112, 66)), brazo_b=((34, 46), (112, 66)),
                     mano_a="abierta", mano_b="abierta", torso=-6),
    "sentado": Pose(pierna_a=((10, 86), (4, 2)), pierna_b=((10, 86), (4, 2)),
                    brazo_a=((12, 14), (-8, 66)), brazo_b=((12, 14), (-8, 66))),
    "de_rodillas": Pose(pierna_a=((9, 8), (3, -88)), pierna_b=((9, 8), (3, -88))),
    "caido": Pose(brazo_a=((76, 10), (104, 20)), brazo_b=((42, -10), (20, 10)),
                  mano_a="abierta", pierna_a=((28, 68), (8, -12)), pierna_b=((20, 84), (4, 30)),
                  torso=-62, cabeza_ladeo=-12),
    "abrazo": Pose(brazo_a=((62, 52), (-20, 84)), brazo_b=((62, 52), (-20, 84)),
                   mano_a="abierta", mano_b="abierta", torso=10, cabeza_ladeo=10),
    "empujon": Pose(brazo_a=((20, 66), (10, 92)), brazo_b=((20, 66), (10, 92)), mano_a="abierta",
                    mano_b="abierta", torso=18, pierna_a=((6, -26), (4, -34)),
                    pierna_b=((6, 30), (4, 4))),
    "punetazo": Pose(brazo_a=((30, 12), (-20, 112)), brazo_b=((34, 74), (6, 86)), mano_a="puno",
                     mano_b="puno", torso=16, pierna_a=((8, -24), (6, -36)),
                     pierna_b=((8, 34), (6, 2))),
    "telefono": Pose(brazo_b=((48, 22), (206, 2)), mano_b="sujeta", cabeza_ladeo=9,
                     objeto="telefono"),
    "contar_dinero": Pose(brazo_a=((14, 24), (-34, 84)), brazo_b=((14, 24), (-34, 84)),
                          mano_a="sujeta", mano_b="sujeta", cabeza_baja=16),
    "hablar": Pose(brazo_a=((16, 24), (44, 66)), brazo_b=((14, 6), (10, 20)), mano_a="abierta"),
}
