import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]
V = {}

V["tekken_la_historia_de_kazuya"] = dict(
    titulo="Tekken: la historia de Kazuya Mishima",
    pub=("Su propio padre lo tiró por un acantilado cuando tenía cinco años",
         "Heihachi Mishima quería un heredero fuerte y lo lanzó por un barranco. Kazuya sobrevivió con un solo deseo: vengarse. La familia más rota de los videojuegos, en un minuto.",
         "#Tekken #Kazuya #Heihachi #Mishima #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Su propio padre lo tiró por un acantilado cuando tenía cinco años.",
        "Heihachi Mishima es el dueño de la empresa más poderosa de Japón, y el luchador más temido.",
        "Para hacer fuerte a su hijo, Kazuya, lo lanzó por un barranco: si sobrevivía, sería digno de su apellido.",
        "Kazuya sobrevivió, pero muy herido, y lleno de odio.",
        "Para vengarse, aceptó un trato con un poder oscuro: el Gen del Diablo.",
        "Años después, Heihachi organiza el torneo del Rey del Puño de Hierro, con un premio enorme.",
        "Kazuya se inscribe, gana a todos, y llega hasta su padre.",
        "Lo derrota, y le devuelve el favor: lo tira por el mismo acantilado.",
        "Pero Heihachi también sobrevive, y en el siguiente torneo se venga.",
        "Derrota a Kazuya y lo arroja dentro de un volcán.",
        "Y ni el volcán acaba con él: el Gen del Diablo lo trae de vuelta.",
        "Al final, Kazuya vence a su padre, y esta vez es él quien lo lanza al volcán.",
        "¿Tú habrías perdonado a tu padre?"),
    reparto={"kazuya": "Kazuya Mishima, hombre musculoso de pelo negro de punta hacia atrás, cicatriz en el pecho, pantalón de karate blanco y guantes rojos; con el Gen del Diablo, ojo rojo brillante, cuernos y alas moradas",
             "kazuya_nino": "Kazuya niño de 5 años, pelo negro, kimono",
             "heihachi": "Heihachi Mishima, anciano musculoso con el pelo gris en forma de cuernos a los lados y calvo arriba, bigote, kimono o pantalón de lucha",
             "luchadores": "luchadores del torneo en silueta"},
    sets={"acantilado": "acantilado con mar embravecido bajo tormenta", "dojo": "dojo japonés de la familia Mishima", "torneo": "arena del torneo con público y focos",
          "volcan": "boca de un volcán con lava", "rascacielos": "torre de la empresa Mishima de noche"},
    biblia="""Cadena causal: Heihachi poderoso -> lanza a Kazuya niño (gancho) -> sobrevive con odio (motivo) -> pacto con el Gen del Diablo (poder) -> torneo -> Kazuya gana y se venga (acantilado) -> Heihachi sobrevive y lo tira al volcán -> el Gen lo revive -> Kazuya cierra el ciclo.
Sin sangre: caídas en silueta y destellos.""")

V["super_metroid_la_historia_de_samus"] = dict(
    titulo="Super Metroid: Samus y el bebé Metroide",
    pub=("Salvó a un bebé alienígena... y al final, el bebé la salvó a ella",
         "Samus Aran acabó con toda una especie peligrosa, pero no pudo con la última cría, que la creía su madre. Super Metroid en un minuto.",
         "#Metroid #SuperMetroid #Samus #Nintendo #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Samus Aran salvó a un bebé alienígena, y ese bebé, al final, la salvó a ella.",
        "Samus es una cazarrecompensas con una armadura poderosa.",
        "En una misión, acaba con una especie peligrosa: los Metroides, criaturas que absorben energía.",
        "Pero de un huevo nace un último Metroide, y la confunde con su madre.",
        "Samus no es capaz de acabar con él, y lo lleva a una estación científica para estudiarlo.",
        "Al poco de irse, recibe una llamada de socorro: la estación ha sido atacada.",
        "Ridley, un dragón espacial de los Piratas, ha robado al bebé.",
        "Samus lo persigue hasta el planeta Zebes, y desciende a la guarida de los Piratas.",
        "Al fondo encuentra al bebé convertido en un Metroide gigante, que la ataca sin reconocerla.",
        "Hasta que se detiene, y la reconoce.",
        "En la batalla final, el Metroide se lanza a proteger a Samus del Cerebro Madre, le da su energía, y cae.",
        "Con ese poder, Samus vence, y escapa del planeta antes de que estalle.",
        "¿Tú habrías salvado al Metroide?"),
    reparto={"samus": "Samus Aran, armadura naranja y roja muy voluminosa con hombreras redondas, casco con visor verde, cañón en el brazo derecho; sin casco: mujer de pelo rubio en coleta",
             "metroide": "Metroide bebé: medusa flotante translúcida verde con núcleos rojos y colmillos pequeños, adorable; de adulto, enorme",
             "ridley": "Ridley, dragón espacial morado con alas, cola larga y ojos amarillos",
             "cerebro": "Cerebro Madre, cerebro gigante con un ojo, en un tanque, que se levanta sobre un cuerpo mecánico",
             "cientificos": "científicos de bata en la estación espacial"},
    sets={"sr388": "planeta de cuevas con huevos de Metroide", "estacion": "estación científica espacial con alarma", "zebes": "planeta Zebes con cuevas y lava",
          "guarida": "guarida de los Piratas con tubos verdes", "nave": "nave de Samus escapando de una explosión planetaria"},
    biblia="""Cadena causal: cazarrecompensas -> extermina a los Metroides (contexto) -> nace el último y la cree su madre (vínculo, gancho) -> no puede matarlo -> estación atacada -> Ridley lo roba (motivo) -> Zebes -> el bebé gigante la ataca y la reconoce -> la protege y cae (sacrificio, gancho resuelto) -> victoria y huida.
Sin sangre: los golpes son destellos de energía.""")

V["castlevania_sotn_la_historia_de_alucard"] = dict(
    titulo="Castlevania: la historia de Alucard",
    pub=("Tuvo que enfrentarse a su propio padre: Drácula",
         "Alucard, hijo de Drácula y de una humana, despierta tras siglos porque el castillo ha vuelto antes de tiempo. Symphony of the Night en un minuto.",
         "#Castlevania #Alucard #Dracula #SymphonyOfTheNight #Konami #Videojuegos #Shorts"),
    guion=B(
        "Alucard tuvo que enfrentarse a su propio padre: Drácula.",
        "Alucard es hijo de Drácula y de una mujer humana, Lisa.",
        "Cuando los humanos quemaron a Lisa acusándola de bruja, Drácula juró destruir a la humanidad.",
        "Pero Alucard eligió a los humanos, y ayudó a vencer a su padre. Después, se encerró a dormir durante siglos.",
        "Cuando despierta, el castillo de Drácula ha vuelto a aparecer, mucho antes de lo normal.",
        "Alucard entra para averiguar por qué.",
        "Dentro encuentra a Richter Belmont, el cazador de vampiros que venció a Drácula, actuando como nuevo señor del castillo.",
        "Con la ayuda de María, una cazadora, descubre que a Richter lo controla un hechicero.",
        "Alucard rompe el hechizo, libera a Richter, y entra en un segundo castillo, del revés.",
        "Allí le espera Drácula, resucitado.",
        "Alucard lo vence. Y antes de desaparecer, Drácula recuerda las últimas palabras de Lisa: que no odiara a los humanos.",
        "Drácula le pide perdón a su hijo, y se desvanece.",
        "¿Tú habrías perdonado a tu padre?"),
    reparto={"alucard": "Alucard, hombre pálido de pelo plateado larguísimo, rasgos finos, capa negra con forro rojo, abrigo largo negro, espada",
             "dracula": "Drácula, señor vampiro alto, pelo negro largo, barba, capa negra y roja, ojos rojos",
             "lisa": "Lisa, mujer rubia de vestido sencillo, sonrisa dulce (solo en recuerdo)",
             "richter": "Richter Belmont, cazador de pelo castaño, cinta azul en la frente, látigo",
             "maria": "María Renard, joven cazadora de pelo rubio corto, vestido verde y blanco",
             "shaft": "Shaft, hechicero encapuchado con túnica oscura y ojos brillantes"},
    sets={"castillo": "castillo gótico de Drácula bajo la luna llena", "hoguera": "plaza medieval con una hoguera (sin mostrar a Lisa ardiendo)", "salon": "salón del trono con vitrales",
          "castillo_invertido": "castillo invertido con el cielo abajo", "amanecer": "colina al amanecer con el castillo derrumbándose"},
    biblia="""Cadena causal: hijo de Drácula y Lisa -> muere Lisa (por qué Drácula odia) -> Alucard eligió a los humanos (siembra) -> duerme -> el castillo vuelve antes (misterio) -> Richter como señor (giro) -> lo controla un hechicero (explicación) -> lo libera -> castillo invertido -> Drácula -> las palabras de Lisa (cierre emocional) -> perdón.
Sin violencia gráfica: la hoguera de Lisa solo con llamas lejanas y Drácula de espaldas.""")

V["bioshock_infinite_la_historia_de_booker"] = dict(
    titulo="BioShock Infinite: la historia de Booker",
    pub=("Persiguió al villano todo el juego... sin saber que el villano era él",
         "Booker DeWitt viaja a una ciudad en las nubes para rescatar a una chica y saldar una deuda. La verdad sobre la deuda, la chica y el profeta, en un minuto.",
         "#BioShockInfinite #BioShock #Booker #Elizabeth #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Booker DeWitt pasó todo el juego persiguiendo al villano, sin saber que el villano era él.",
        "1912. Booker, un detective arruinado, recibe un encargo para saldar su deuda: traer a una chica.",
        "La chica, Elizabeth, está encerrada en Columbia, una ciudad que flota en las nubes.",
        "Columbia la gobierna un profeta, Comstock, que dice que Elizabeth es su hija.",
        "Booker la libera, y descubre que Elizabeth puede abrir grietas a otros mundos.",
        "Huyen juntos, perseguidos por un pájaro mecánico gigante, el guardián de Elizabeth.",
        "Por el camino, Booker se fija en que a Elizabeth le falta la punta de un dedo, desde que era bebé.",
        "Y entonces lo recuerda: hace veinte años, por una deuda, Booker entregó a su propia hija, Anna, a un desconocido.",
        "Ese desconocido era Comstock. Y Comstock es Booker: otra versión suya, de otro mundo.",
        "Elizabeth es Anna, su hija.",
        "Para borrar a Comstock, Elizabeth lleva a Booker al momento exacto en que pudo convertirse en él.",
        "Y allí, Booker acepta desaparecer, para borrar al villano de todos los mundos.",
        "¿Tú lo habías adivinado?"),
    reparto={"booker": "Booker DeWitt, hombre de 35 años, pelo castaño corto despeinado, barba de días, chaleco y camisa con corbata floja, cicatrices; en las manos las iniciales AD",
             "elizabeth": "Elizabeth, joven de pelo castaño oscuro recogido, ojos azules grandes, vestido azul con corsé blanco, gargantilla con un camafeo, un dedo con dedal",
             "comstock": "Comstock, profeta anciano de barba blanca larga, túnica blanca, mirada fanática",
             "songbird": "Songbird, pájaro mecánico gigante con ojos que brillan verde o rojo",
             "anna": "Anna, bebé en una cuna"},
    sets={"faro": "faro sobre el mar con lluvia", "columbia": "ciudad flotante en las nubes con edificios de principios de siglo, globos y banderas", "torre": "torre del Monumento donde está encerrada Elizabeth",
          "grieta": "grieta luminosa a otro mundo", "apartamento": "apartamento de Booker en 1893, de noche, con una cuna", "rio": "río del bautismo con muchas puertas de faros"},
    biblia="""Cadena causal: deuda y encargo (gancho siembra) -> Columbia -> Comstock dice que es su hija (pista) -> la libera y sus poderes -> Songbird -> el dedo (pista) -> recuerda que entregó a Anna (giro) -> Comstock es Booker (giro mayor, gancho resuelto) -> Elizabeth es Anna -> la solución -> Booker acepta desaparecer.
Sin violencia: el final se sugiere con el agua del río cubriéndolo y fundido a blanco.""")

V["far_cry_3_la_historia_de_jason"] = dict(
    titulo="Far Cry 3: la historia de Jason Brody",
    pub=("Fue a unas vacaciones de lujo... y la isla lo convirtió en otra persona",
         "Jason Brody y sus amigos caen en manos de Vaas, el pirata más impredecible de los videojuegos. Para salvarlos, Jason tendrá que cambiar. Far Cry 3 en un minuto.",
         "#FarCry3 #Vaas #JasonBrody #Ubisoft #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Jason Brody fue a unas vacaciones de lujo, y la isla lo convirtió en otra persona.",
        "Jason y sus amigos saltan en paracaídas sobre una isla tropical.",
        "Pero los secuestran unos piratas, liderados por Vaas, un loco impredecible.",
        "Vaas pide rescate por ellos, o los venderá.",
        "Jason escapa, pero su hermano Grant no lo consigue.",
        "Lo rescata una tribu local, que le tatúa la piel y lo entrena como guerrero.",
        "Uno a uno, Jason libera a sus amigos.",
        "Vaas le habla de la locura: hacer lo mismo una y otra vez, esperando un resultado distinto.",
        "Y cada vez que Jason se acerca, la isla lo cambia: ya no siente miedo, disfruta luchando.",
        "Jason derrota a Vaas, y después a su jefe, Hoyt.",
        "Al final, la líder de la tribu, Citra, le pide que se quede con ella, y que deje atrás a sus amigos.",
        "Jason tiene que elegir: volver a su vida normal, o quedarse en la isla para siempre.",
        "¿Tú qué habrías elegido?"),
    reparto={"jason": "Jason Brody, joven de 25 años, pelo castaño corto, camiseta; después con tatuaje tribal negro que le crece por el brazo izquierdo",
             "vaas": "Vaas, pirata de pelo negro en cresta, cicatriz en la cabeza, camiseta roja de tirantes, mirada loca y sonrisa",
             "grant": "Grant, hermano mayor de Jason, militar, pelo rapado",
             "citra": "Citra, líder de la tribu, mujer con tatuajes, joyas y pintura en la cara",
             "hoyt": "Hoyt Volker, jefe de los piratas, traje blanco, puro, gesto frío",
             "amigos": "amigos de Jason (tres jóvenes de vacaciones)"},
    sets={"cielo": "cielo con paracaídas sobre la isla tropical", "jaula": "campamento pirata con jaulas de bambú de noche", "selva": "selva verde con cascadas",
          "templo": "templo tribal con antorchas", "playa": "playa al atardecer con una barca"},
    biblia="""Cadena causal: vacaciones (gancho) -> secuestro por Vaas -> rescate o venta (amenaza) -> escapa, pierde a Grant (precio) -> la tribu lo entrena (cómo cambia) -> libera amigos -> la locura de Vaas (tema) -> la isla lo transforma (gancho) -> derrota a Vaas y Hoyt -> la oferta de Citra -> elección.
Sin sangre: lo de Grant se sugiere con un fogonazo y su chapa militar en el suelo.""")

for nombre, v in V.items():
    os.makedirs(nombre, exist_ok=True)
    with open(os.path.join(nombre, "guion.json"), "w", encoding="utf-8") as fh:
        json.dump({"titulo": v["titulo"], "guion": v["guion"]}, fh, ensure_ascii=False, indent=2)
    cat = {"reparto": {k: {"nombre": d.split(",")[0], "descripcion": d} for k, d in v["reparto"].items()},
           "sets": {k: {"nombre": k, "descripcion": d} for k, d in v["sets"].items()}}
    with open(os.path.join(nombre, "catalogo.json"), "w", encoding="utf-8") as fh:
        json.dump(cat, fh, ensure_ascii=False, indent=2)
    with open(os.path.join(nombre, "tanda.json"), "w", encoding="utf-8") as fh:
        json.dump({"nombre": nombre, "voz": {"voz_id": "es-MX-JorgeNeural", "velocidad": "fast", "hueco_minimo": 0.4},
                   "planos": {"min_s": 2.5, "max_s": 4.5},
                   "brief": {"duracion_objetivo_s": 55, "instrucciones": "Short vertical viral, un plano por latido."}},
                  fh, ensure_ascii=False, indent=2)
    with open(os.path.join(nombre, "biblia.md"), "w", encoding="utf-8") as fh:
        fh.write(f"# {v['titulo']}\n\n{v['biblia']}\n")
    t, d, h = v["pub"]
    with open(os.path.join(nombre, "publicacion.md"), "w", encoding="utf-8") as fh:
        fh.write(f"# Título\n{t}\n\n# Descripción\n{d}\n\n{h}\n")
    print(nombre, sum(len(b["texto"].split()) for b in v["guion"]), "palabras")
