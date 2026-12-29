"""
Ilustrador v2: planos de cartoon como código, con personajes articulados.

    personajes.Personaje   quién es, en datos (piel, pelo, ropa, accesorios)
    poses.POSES / Pose     ángulos de brazos, piernas, torso y cabeza
    cara.EXPRESIONES       neutral feliz furia miedo tristeza sorpresa
                           desprecio determinacion dolor
    rig.Actor / Vista      personaje + pose + vista (giro, picado) + gesto
    camara.encuadrar       gran_general ... primerisimo, detalle, picado,
                           contrapicado, sobre_hombro
    escenarios.ESCENARIOS  puerto callejon calle_noche guerra piso almacen
                           oficina coche iglesia (+ desenfocar)
    atmosfera, rotulos     lluvia, niebla, humo, neón, polvo, grano; rótulos
    plano.Plano            lo junta todo -> .svg() con SMIL
    render                 PNG, MP4 9:16 y hoja de contacto

Un plano:

    niko = Actor(NIKO, POSES["de_pie"], Vista(giro=30), "neutral",
                 claves=[(0.8, {}), (1.4, {"pose": POSES["senalar"], "expresion": "furia"})])
    plano = Plano("S001", dur=4, escena=escenarios.piso("S001"),
                  actores=[(niko, camara.encuadrar("medio", niko.esqueleto()))],
                  rotulos=[rotulos.rotulo("HOLA", 300)])
    render.producir([plano], "salida")

En `claves`, cada (t, cambio) es el estado al que se LLEGA en el instante t; un
cambio vacío sostiene el anterior. Las formas de mano son las de la última pose.
Los ids de `Plano` y `escenarios` deben coincidir: prefijan los ids del SVG.

Demo:            python herramientas/ilustrador/v2/demo_niko.py [S007] [--sin-video]
Previsualizar:   cd herramientas/ilustrador && python -m v2.render ruta.svg --dur 4
Navegador:       ESTUDIO_EDGE, o el Chrome / Edge instalado.
"""
