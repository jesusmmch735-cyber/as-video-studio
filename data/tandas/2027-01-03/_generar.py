import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]
V = {}

V["fallout_4_la_historia_de_shaun"] = dict(
    titulo="Fallout 4: el bebé que buscaba",
    pub=("Buscó a su bebé durante meses... y lo encontró convertido en un anciano",
         "Un padre despierta en un refugio nuclear y sale a un mundo destruido para buscar a su hijo secuestrado. El giro de Fallout 4 en un minuto.",
         "#Fallout4 #Fallout #Bethesda #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Buscó a su bebé durante meses, y lo encontró convertido en un anciano.",
        "2077. Una familia corre a un refugio subterráneo justo cuando caen las bombas nucleares.",
        "Dentro, los meten en cápsulas de hibernación: el padre, la madre y su bebé, Shaun.",
        "Tiempo después, el padre despierta un momento: unos extraños abren la cápsula de su mujer y se llevan al bebé.",
        "Vuelve a dormirse. Cuando por fin sale, el mundo es un desierto radiactivo.",
        "Su única pista: el secuestrador, Kellogg, un mercenario que trabaja para el Instituto.",
        "El Instituto es una organización secreta bajo tierra, que fabrica robots idénticos a los humanos.",
        "Encuentra la forma de entrar, buscando a su bebé.",
        "Y descubre la verdad: no estuvo dormido unos meses. Pasaron sesenta años.",
        "Shaun es ahora un anciano. Y es el director del Instituto.",
        "Lo raptaron por su ADN, para crear a los robots. Y a su padre lo dejaron dormir a propósito.",
        "Shaun se está muriendo, y le pide que sea el nuevo líder.",
        "¿Tú habrías aceptado?"),
    reparto={"padre": "el protagonista, hombre de 30 años, pelo castaño corto, mandíbula cuadrada; al salir del refugio, mono azul con un número amarillo a la espalda y brazalete con pantalla verde",
             "nora": "Nora, su esposa, pelo castaño recogido (solo al principio, sin violencia visible)",
             "shaun_bebe": "Shaun bebé, en brazos o en la cápsula",
             "shaun_viejo": "Shaun anciano, pelo blanco, bata blanca de laboratorio, débil y sereno",
             "kellogg": "Kellogg, mercenario calvo con barba recortada, gabardina larga y revólver",
             "sintetico": "robot sintético de esqueleto metálico gris con ojos rojos"},
    sets={"barrio": "barrio residencial de 1950 retrofuturista con hongo nuclear al fondo", "refugio": "refugio subterráneo de puerta circular gigante y cápsulas con cristal escarchado",
          "yermo": "yermo radiactivo con ciudad en ruinas y cielo verde-amarillo", "instituto": "instalación blanca y limpia bajo tierra con luces suaves",
          "despacho": "despacho del director con ventana a laboratorios"},
    biblia="""Cadena causal: bombas, refugio (contexto) -> cápsulas (siembra del tiempo) -> roban al bebé (motivo) -> mundo destruido -> Kellogg y el Instituto (pista) -> entra -> sesenta años (giro de tiempo) -> Shaun anciano y director (gancho resuelto) -> por qué lo raptaron -> la oferta.
Sin violencia: lo de la madre se sugiere con el cristal de la cápsula escarchándose y el padre golpeando el cristal.""")

V["metro_2033_la_historia_de_artyom"] = dict(
    titulo="Metro 2033: la historia de Artyom",
    pub=("Salvó el metro de Moscú... destruyendo a los únicos que querían ayudarlo",
         "Tras la guerra nuclear, Moscú vive bajo tierra y todos temen a los Oscuros. Artyom cruzó el metro para destruirlos. Lo que no entendió a tiempo, en un minuto.",
         "#Metro2033 #Artyom #Metro #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Artyom salvó el metro de Moscú, destruyendo a los únicos que querían ayudarlo.",
        "2033. Tras una guerra nuclear, los supervivientes de Moscú viven en los túneles del metro.",
        "Cada estación es un pequeño país, y todos temen a la superficie.",
        "Artyom vive en la estación más lejana, amenazada por unas criaturas: los Oscuros.",
        "Los Oscuros atacan con la mente: quien se cruza con ellos, enloquece.",
        "Un explorador, Hunter, le encarga avisar a la gran estación central, Polis, antes de desaparecer.",
        "Artyom cruza el metro entero, entre mutantes, bandidos y túneles malditos.",
        "En Polis le dan un plan: guiar unos misiles desde una torre de radio contra el nido de los Oscuros.",
        "Durante todo el viaje ha tenido visiones: una voz que le habla, y que él cree un ataque.",
        "Lo consigue, y los misiles caen sobre el nido.",
        "Y en el último segundo entiende las visiones: los Oscuros no atacaban. Intentaban hablar con él, y pedir la paz.",
        "Las mentes humanas no aguantaban su voz; por eso enloquecían. Y él acaba de destruirlos.",
        "¿Tú habrías guiado los misiles?"),
    reparto={"artyom": "Artyom, joven de 20 años, pelo corto castaño, máscara de gas con filtros, abrigo militar, linterna en el pecho, fusil improvisado",
             "hunter": "Hunter, explorador alto con cicatriz, cabeza rapada, gabardina oscura",
             "oscuro": "los Oscuros, figuras altas y delgadas de piel negra brillante, ojos grandes luminosos, serenas (no monstruosas en el final)",
             "mutante": "mutantes cartoon de túnel, como perros sin pelo",
             "lider_polis": "líder de Polis, militar canoso con boina"},
    sets={"tunel": "túnel del metro oscuro con raíles y luz de linterna", "estacion": "estación del metro convertida en poblado con tiendas y fuegos",
          "superficie": "Moscú en ruinas nevada y radiactiva con cielo gris", "polis": "estación grande con columnas iluminada",
          "torre": "torre de televisión de Ostankino en la nieve", "nido": "jardín botánico en ruinas con el nido de los Oscuros"},
    biblia="""Cadena causal: guerra y metro (contexto) -> estaciones (mundo) -> Oscuros (amenaza) -> enloquecen a la gente (por qué se les teme) -> Hunter lo envía (misión) -> el viaje -> el plan de los misiles -> visiones (siembra) -> lanza -> entiende las visiones (giro) -> la causa de la locura -> culpa.
Sin gore: los Oscuros al final se ven tendiendo la mano en las visiones, y los misiles en destellos blancos.""")

V["god_of_war_2018_la_historia_de_atreus"] = dict(
    titulo="God of War (2018): el hijo de Kratos",
    pub=("El hijo de Kratos era un dios que todos conocemos",
         "Kratos y su hijo viajan para esparcir las cenizas de su madre en la cima más alta de los reinos nórdicos. Al llegar descubren quién es el niño. God of War 2018 en un minuto.",
         "#GodOfWar #Kratos #Atreus #Loki #PlayStation #Videojuegos #Shorts"),
    guion=B(
        "El hijo de Kratos era, en realidad, un dios que todos conocemos.",
        "Años después de destruir el Olimpo, Kratos vive escondido en los bosques nórdicos.",
        "Ha formado una nueva familia, pero su mujer, Faye, acaba de morir.",
        "Su último deseo: que esparzan sus cenizas desde el pico más alto de todos los reinos.",
        "Kratos emprende el viaje con su hijo, Atreus, un niño al que apenas conoce.",
        "Kratos le esconde un secreto: que él es un dios, y que el niño también lo es.",
        "Por el camino los persigue un desconocido que no siente dolor: Baldur, hijo de Odín.",
        "Atreus se entera de que es medio dios, y se vuelve arrogante y cruel.",
        "Kratos lo frena, y le enseña a ser mejor de lo que él fue.",
        "Llegan al pico de la tierra de los gigantes. Y descubren la verdad.",
        "Faye era una gigante, y el nombre que ella quería para Atreus era otro: Loki.",
        "El dios del engaño de la mitología nórdica es el hijo de Kratos.",
        "¿Tú lo habías adivinado?"),
    reparto={"kratos": "Kratos mayor, piel color ceniza, franja roja pintada en la cara, barba espesa castaña-gris, calvo, hacha de hielo, armadura nórdica de cuero y pieles",
             "atreus": "Atreus, niño de 11 años, pelo castaño en coleta, pintura azul en la cara, arco, túnica verde con capa de piel",
             "baldur": "Baldur, hombre rubio con barba, tatuajes rúnicos en el torso, sonrisa inquietante",
             "faye": "Faye, mujer pelirroja (solo en recuerdo, en la pira o en murales)",
             "mimir": "Mimir, cabeza parlante con barba y tatuajes, colgada del cinturón de Kratos"},
    sets={"bosque": "bosque nórdico nevado con cabaña", "pira": "pira funeraria junto a la cabaña", "lago": "lago de los Nueve con serpiente gigante",
          "montana": "montaña nevada hacia el pico", "jotunheim": "cima de Jotunheim con mural de gigantes"},
    biblia="""Cadena causal: Kratos escondido -> muere Faye (motivo) -> su deseo (misión) -> viaje con un hijo casi desconocido (vínculo) -> el secreto divino (siembra) -> Baldur (amenaza) -> Atreus se entera y se corrompe -> Kratos lo guía -> la cima -> Faye era gigante y Atreus es Loki (giro y gancho).
Sin sangre: los combates con hielo y destellos.""")

V["kotor_la_historia_de_revan"] = dict(
    titulo="Knights of the Old Republic: la historia de Revan",
    pub=("El héroe descubrió que era el villano",
         "Un soldado sin pasado aprende a usar la Fuerza a una velocidad imposible. Las visiones lo llevan a la verdad más sorprendente de su galaxia. KOTOR en un minuto.",
         "#KOTOR #StarWars #Revan #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "El héroe de Knights of the Old Republic descubrió que era el villano.",
        "Hace miles de años, un Sith llamado Darth Revan casi conquista la galaxia.",
        "Pero los Jedi lo capturan, gravemente herido, y le borran la memoria.",
        "Le dan una identidad nueva: un simple soldado de la República.",
        "Ese soldado es el protagonista: despierta en una nave atacada por los Sith, sin saber nada de su pasado.",
        "Junto a Bastila, una Jedi, empieza a entrenar en la Fuerza. Y aprende demasiado rápido.",
        "Busca unos mapas estelares que llevan a la Forja Estelar, la fábrica que da su poder a los Sith.",
        "Pero tiene visiones de lugares donde nunca ha estado.",
        "Hasta que Darth Malak, el nuevo líder Sith, le revela la verdad: tú eres Revan. Fuiste mi maestro.",
        "Los Jedi lo habían reprogramado para usar sus recuerdos contra los Sith.",
        "Ahora debe elegir: volver a ser Darth Revan, o seguir siendo un héroe.",
        "Si elige la luz, destruye la Forja Estelar y salva la galaxia.",
        "¿Tú habrías vuelto al lado oscuro?"),
    reparto={"revan": "el protagonista, soldado de pelo castaño corto, uniforme de la República; como Darth Revan (en visiones): capa con capucha negra y roja y máscara de metal",
             "bastila": "Bastila Shan, Jedi joven, pelo castaño en dos moños, túnica marrón y espada de luz amarilla doble",
             "malak": "Darth Malak, Sith calvo de piel pálida con tatuajes, mandíbula metálica, capa negra, espada de luz roja",
             "jedi": "consejo Jedi, maestros con túnicas"},
    sets={"nave": "nave espacial en llamas atacada", "espacio": "flota Sith en el espacio con planeta", "templo": "ruinas antiguas con mapa estelar holográfico",
          "forja": "Forja Estelar, estación gigante junto a un sol", "consejo": "sala del consejo Jedi con luz cálida"},
    biblia="""Cadena causal: Revan casi conquista la galaxia -> capturado y sin memoria (siembra) -> identidad falsa -> despierta como soldado -> aprende demasiado rápido (pista) -> mapas a la Forja -> visiones (pista) -> Malak revela (giro, gancho) -> por qué los Jedi lo hicieron -> la elección -> final luminoso.
Sin sangre: duelos con espadas de luz y destellos.""")

V["the_witcher_3_la_historia_de_geralt_y_ciri"] = dict(
    titulo="The Witcher 3: Geralt y Ciri",
    pub=("Recorrió un continente en guerra para encontrar a su hija adoptiva",
         "Geralt de Rivia, cazador de monstruos, sigue el rastro de Ciri mientras un ejército de espectros la persigue. El final de The Witcher 3 en un minuto.",
         "#TheWitcher3 #Geralt #Ciri #TheWitcher #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Geralt recorrió un continente en guerra para encontrar a su hija adoptiva.",
        "Geralt de Rivia es un brujo: un cazador de monstruos con mutaciones, ojos de gato y dos espadas.",
        "Hace años crió a Ciri, una niña con un poder antiguo en la sangre.",
        "Ahora Ciri ha vuelto, pero huye: la persigue la Cacería Salvaje, un ejército de espectros de otro mundo.",
        "La quieren por su poder: puede viajar entre mundos.",
        "Geralt sigue su rastro por pantanos, ciudades e islas, siempre un paso por detrás.",
        "La encuentra dormida bajo una maldición en una isla, y la despierta.",
        "Juntos se enfrentan a la Cacería en la fortaleza donde se criaron.",
        "Pero no basta: se acerca la Escarcha Blanca, una catástrofe que destruirá todos los mundos.",
        "Y solo Ciri puede detenerla, entrando en ella.",
        "Geralt tiene que dejarla ir, como cualquier padre.",
        "Ciri entra en la Escarcha, y la detiene. Y si Geralt confió en ella, vuelve, y se convierte en bruja.",
        "¿Tú la habrías dejado ir?"),
    reparto={"geralt": "Geralt de Rivia, pelo blanco largo recogido en coleta, barba corta blanca, ojos amarillos de gato, cicatriz en el ojo, armadura de cuero, dos espadas a la espalda, medallón de lobo",
             "ciri": "Ciri, joven de pelo ceniza corto, cicatriz en la mejilla, camisa blanca, espada; de niña: pelo largo ceniza",
             "cazador": "la Cacería Salvaje, espectros con armadura negra y yelmos con pinchos de hielo, caballos esqueléticos",
             "yennefer": "Yennefer, hechicera de pelo negro rizado y ojos violeta, vestido negro y blanco"},
    sets={"bosque": "bosque oscuro con niebla y una posada", "pantano": "pantano de Velen con árboles muertos", "ciudad": "ciudad medieval de Novigrado",
          "isla": "isla nevada de Skellige con montañas", "kaer_morhen": "fortaleza en ruinas de Kaer Morhen en la nieve", "escarcha": "torre de luz blanca y helada que devora el cielo"},
    biblia="""Cadena causal: Geralt brujo (quién es) -> crió a Ciri (vínculo) -> Ciri huye de la Cacería -> por qué la quieren -> la búsqueda -> la despierta -> batalla en Kaer Morhen -> la Escarcha (amenaza mayor) -> solo ella puede -> dejarla ir (dilema) -> lo logra, final bueno.
Sin sangre: espadas con destellos, espectros de hielo que estallan en escarcha.""")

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
