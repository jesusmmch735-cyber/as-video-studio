"""PoC M6: consistencia del estilo «Shorts virales» en FLUX sin referencias.

    .venv/Scripts/python.exe poc_flux.py

Genera 4 planos con prompts armados como los arma p6_assets (guia escrita +
Scene + SHOT TYPE) pero con CERO imagenes de referencia, que es lo unico que
schnell admite. Salida en data/poc/.
"""
import json
import os
import sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(RAIZ, "pasos"))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))

import medios                               # noqa: E402

DESTINO = os.path.join(RAIZ, "data", "poc")
os.makedirs(DESTINO, exist_ok=True)

# schnell corta el prompt a 2048 caracteres, asi que la guia escrita del
# preset (unos 3.000) no cabe entera: se comprime a lo que marca el dibujo --
# anatomia, trazo, relleno y paleta. Lo que queda fuera va en la escena.
GUIA = ("Flat vector flash style. Minimalist stick-figure characters: "
        "oversized circular heads in pale peach (#f0cbb1), capsule torsos, "
        "thin stick limbs ending in dot hands and flat oval shoes, no ears, "
        "no noses, slit eyes, simple curved-line mouths. Thick uniform dark "
        "navy outlines (#0f0e26), flat cel fills, hard-edged shadows, clean "
        "vector finish, white or simple gradient background. Palette: "
        "#182b5c, #0f0e26, #34528c, #eed29d, #f0cbb1, #faf7eb. ")

# El reparto va EN TEXTO (sin hojas de personaje): la misma descripcion,
# literal, en cada plano -- es lo que hay que medir, si basta para que el
# narrador salga igual en los cuatro.
REPARTO = ("The narrator is a stick-figure wearing a flat yellow cap "
           "(#ffd700) and a dark navy shirt. ")

PLANOS = [
    ("poc_01", "The narrator stands beside a giant dark sphere (a black "
     "hole) that visibly warps a grid of light lines around it; he points "
     "at it with one stick arm. SHOT TYPE: medium shot, eye level."),
    ("poc_02", "The same narrator watches, horrified, as a second "
     "stick-figure is stretched into a spaghetti shape while being pulled "
     "toward the dark sphere. SHOT TYPE: wide shot."),
    ("poc_03", "Close-up of the narrator's oversized circular face with a "
     "shocked wide-curve mouth, the dark sphere's rim glowing behind him. "
     "SHOT TYPE: extreme close-up."),
    ("poc_04", "The narrator stands on a floating rock island giving a "
     "thumbs up, the dark sphere hanging in the background sky. "
     "SHOT TYPE: full shot."),
]


def main():
    motor = medios.motor("imagen_cloudflare/imagen.py")
    for nombre, escena in PLANOS:
        prompt = f"{GUIA}Scene: {REPARTO}{escena}"
        png, meta = motor.generar(prompt, [], quality="low",
                                  tamano="vertical")
        ruta = os.path.join(DESTINO, nombre + ".png")
        with open(ruta, "wb") as fh:
            fh.write(png)
        print(nombre, "->", ruta, "| neuronas:", meta["usage"]["neuronas"])
    print("gastado hoy:", motor.neuronas_gastadas_hoy())


if __name__ == "__main__":
    sys.exit(main())
