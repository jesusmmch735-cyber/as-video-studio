"""Definición de un personaje en DATOS: el mismo dato, el mismo aspecto en todo plano."""
from dataclasses import dataclass, field, replace


@dataclass(frozen=True)
class Personaje:
    nombre: str
    piel: str = "#efc4a4"
    pelo: tuple = ("corto", "#33241c")   # corto rapado engominado raya puntas rizos melena calvo
    ojos: str = "#4a3326"
    superior: str = "camiseta"           # cuero traje chandal camiseta sudadera camisa militar abrigo
    color: str = "#c9c6bc"               # de la prenda superior
    interior: str = "#e8e4da"            # camisa o camiseta que asoma
    corbata: str = "#7a1f2a"
    pantalon: str = "#2f3447"
    zapatos: str = "#231a18"
    mandibula: str = "cuadrada"          # cuadrada redonda fina
    corpulencia: float = 1.0
    barba: str = ""                      # "", "sombra", "perilla", "completa"
    accesorios: tuple = field(default=())  # gafas gafas_sol gorra gorro cicatriz ojeras cadena

    def con(self, **cambios):
        """Variante (otra ropa, herido...) sin perder la identidad."""
        return replace(self, **cambios)


NIKO = Personaje(
    "niko", piel="#e9b996", pelo=("corto", "#2d211c"), ojos="#3d5a6c",
    superior="cuero", color="#5a3d30", interior="#8d919c", pantalon="#34405c",
    zapatos="#2a201c", mandibula="cuadrada", corpulencia=1.06, barba="sombra",
    accesorios=("cicatriz",))

DARKO = Personaje(
    "darko", piel="#d5bda4", pelo=("puntas", "#a9a7a0"), ojos="#5c6b4a",
    superior="camisa", color="#67734a", interior="#b9b4a4", pantalon="#46443c",
    zapatos="#2b2418", mandibula="fina", corpulencia=0.92, barba="sombra",
    accesorios=("ojeras",))

ROMAN = Personaje(
    "roman", piel="#efc9ac", pelo=("rizos", "#1d1512"), superior="camisa",
    color="#2f7fd0", interior="#efe8d6", pantalon="#d5c39c", zapatos="#5c341e",
    mandibula="redonda", corpulencia=1.18, accesorios=("cadena",))

KATE = Personaje(
    "kate", piel="#f4d2bd", pelo=("melena", "#7a4526"), superior="abrigo",
    color="#d9cbb0", pantalon="#4a5470", zapatos="#3a2418", mandibula="fina",
    corpulencia=0.86)

DIMITRI = Personaje(
    "dimitri", piel="#e9c6ac", pelo=("engominado", "#8c6a43"), superior="traje",
    color="#2b2d3a", pantalon="#23252f", zapatos="#111116", mandibula="fina",
    accesorios=("gafas",))

REPARTO = {p.nombre: p for p in (NIKO, DARKO, ROMAN, KATE, DIMITRI)}
