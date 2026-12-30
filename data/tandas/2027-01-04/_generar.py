import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]
V = {}

V["batman_arkham_city_la_muerte_del_joker"] = dict(
    titulo="Batman Arkham City: la muerte del Joker",
    pub=("El Joker murió... y Batman cargó su cuerpo",
         "Enfermo por una sangre que lo envenenaba, el Joker arrastró a Batman a una trampa para salvarse a sí mismo. El final de Arkham City en un minuto.",
         "#Batman #ArkhamCity #Joker #DC #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "La historia que terminó con Batman cargando el cuerpo del Joker.",
        "Gotham ha encerrado a todos sus criminales en un barrio amurallado: Arkham City.",
        "El Joker está ahí, pero se muere: el suero Titán lo envenena por dentro.",
        "Para obligar a Batman a buscarle una cura, le infecta su propia sangre.",
        "Y la infecta también en hospitales de toda Gotham.",
        "La única pista: Ra's al Ghul, que lleva siglos vivo gracias al Pozo de Lázaro.",
        "Batman fabrica una cura con su sangre, se bebe una dosis y guarda la última.",
        "Mientras, el director de la prisión, Hugo Strange, intenta arrasar a los presos con misiles. Batman lo detiene.",
        "Llega al teatro donde se esconde el Joker, y descubre el engaño: había dos Jokers.",
        "Uno era Clayface, un villano que cambia de forma, haciéndose pasar por él para que pareciera sano.",
        "Batman vence a Clayface, pero el Joker le apuñala y la cura se rompe.",
        "Sin la cura, el Joker muere en sus brazos, riéndose. Y Batman sale cargando su cuerpo, en silencio.",
        "¿Tú habrías salvado al Joker?"),
    reparto={"batman": "Batman, traje gris oscuro con murciélago negro en el pecho, capa y máscara con orejas, mandíbula marcada",
             "joker": "Joker, piel blanca enfermiza con manchas, pelo verde, sonrisa enorme, camisa hawaiana o traje morado, ojeras",
             "clayface": "Clayface, gigante de barro marrón que se transforma",
             "ras": "Ra's al Ghul, anciano de barba gris y entradas, túnica verde y capa",
             "strange": "Hugo Strange, calvo con barba y gafas redondas, traje oscuro"},
    sets={"arkham_city": "barrio amurallado de Gotham de noche con focos y nieve", "hospital": "hospital de Gotham con camas", "pozo": "cueva con el Pozo de Lázaro verde brillante",
          "torre": "torre de Wonder con misiles", "teatro": "teatro Monarch con escenario y focos", "salida": "puertas de Arkham City con policía y nieve"},
    biblia="""Cadena causal: Arkham City (contexto) -> Joker muriéndose por el Titán (motivo) -> infecta a Batman (por qué Batman lo ayuda) -> y a la ciudad (presión) -> Ra's y el Pozo (pista de cura) -> fabrica la cura -> Strange (amenaza paralela) -> teatro: dos Jokers (giro) -> Clayface (por qué parecía sano) -> la cura se rompe -> muere el Joker (gancho resuelto).
Sin sangre: la puñalada se sugiere con un destello y el vial cayendo; la muerte, con el Joker cerrando los ojos con una sonrisa.""")

V["resident_evil_village_la_historia_de_ethan"] = dict(
    titulo="Resident Evil Village: la historia de Ethan Winters",
    pub=("Ethan Winters llevaba muerto desde el primer juego... y no lo sabía",
         "Ethan perdió una mano, se recompuso la pierna y siguió en pie para salvar a su hija. Había una razón. Resident Evil Village en un minuto.",
         "#ResidentEvilVillage #ResidentEvil8 #EthanWinters #Capcom #Videojuegos #Shorts"),
    guion=B(
        "Ethan Winters llevaba muerto desde el primer juego, y no lo sabía.",
        "Tres años atrás, Ethan rescató a su esposa Mia de una familia infectada en una granja de Luisiana.",
        "Ahora viven en Europa con su bebé, Rose. Hasta que un comando irrumpe y se lleva a la niña.",
        "Ethan despierta en una aldea nevada dominada por cuatro señores monstruosos y una sacerdotisa: Madre Miranda.",
        "Cada señor guarda un trozo de Rose, encerrada en frascos.",
        "Ethan atraviesa un castillo de vampiras, una casa de muñecas y una fábrica.",
        "Le cortan una mano, y se la vuelve a coser. Nadie aguanta tanto.",
        "Entonces se lo explican: en la granja de hace tres años, Ethan murió. El moho de aquella familia lo revivió.",
        "Ethan es, desde entonces, un cuerpo de moho que se cree humano.",
        "Y Miranda quiere a Rose porque nació con ese poder.",
        "Ethan vence a Miranda, recupera a su hija, y se queda atrás para destruir el lugar.",
        "Muere salvándola, y Rose crece sabiendo quién fue su padre.",
        "¿Tú te habías dado cuenta?"),
    reparto={"ethan": "Ethan Winters, hombre de 35 años, pelo corto castaño, chaqueta marrón, cara casi siempre en sombra o de espaldas, mano vendada",
             "mia": "Mia, esposa de Ethan, pelo castaño a media melena",
             "rose": "Rose, bebé; de adolescente al final, pelo castaño y mirada decidida",
             "miranda": "Madre Miranda, mujer alta con máscara de pájaro negra, túnica negra con plumas, alas de moho",
             "dimitrescu": "Lady Dimitrescu, vampira altísima con sombrero de ala ancha y vestido blanco",
             "chris": "Chris Redfield, hombre fornido con chaleco táctico, líder del comando"},
    sets={"casa": "casa acogedora con cuna, de noche", "aldea": "aldea nevada de Europa del Este con cuervos", "castillo": "castillo gótico con lámparas de araña",
          "granja": "granja de Luisiana en el recuerdo, oscura y húmeda", "moho": "cueva cubierta de moho negro", "final": "aldea al amanecer con un gran estallido de luz"},
    biblia="""Cadena causal: la granja (siembra) -> secuestro de Rose (motivo) -> la aldea y Miranda (amenaza) -> los frascos (misión) -> los señores -> heridas imposibles (pista) -> la verdad: murió en la granja (giro, gancho) -> es moho -> por qué quieren a Rose -> victoria -> sacrificio -> Rose crece.
Sin sangre: la mano se ve vendada, los golpes con destellos.""")

V["horizon_zero_dawn_la_historia_de_aloy"] = dict(
    titulo="Horizon Zero Dawn: la historia de Aloy",
    pub=("Aloy no tenía madre... porque era el clon de la mujer que salvó el mundo",
         "Una niña expulsada de su tribu crece en un mundo de máquinas con forma de animales. Al buscar a su madre descubre el pasado de la Tierra. Horizon Zero Dawn en un minuto.",
         "#HorizonZeroDawn #Aloy #PlayStation #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Aloy no tenía madre, porque era el clon de la mujer que salvó el mundo.",
        "En el futuro, la Tierra está llena de máquinas con forma de animales, y los humanos viven en tribus.",
        "Aloy es una niña sin madre, expulsada de su tribu. La cría un marginado, Rost.",
        "De niña encuentra en unas ruinas un dispositivo que le deja ver la tecnología del pasado.",
        "Crece, gana una prueba de su tribu, y quiere una respuesta: quién era su madre.",
        "Pero unos encapuchados atacan la ceremonia para matarla, y Rost muere protegiéndola.",
        "Aloy sigue la pista, y descubre en las ruinas cómo se acabó el mundo antiguo.",
        "Unas máquinas militares se descontrolaron y lo devoraron todo. La humanidad no tenía salvación.",
        "Una científica, Elisabet Sobeck, creó un sistema para reiniciar la vida mil años después.",
        "Y se sacrificó para protegerlo.",
        "Aloy encuentra el expediente de Sobeck, y ve su cara: es idéntica a la suya.",
        "El sistema la creó con su ADN, para volver a salvar el mundo. Y Aloy lo salva.",
        "¿Tú habrías querido saber la verdad?"),
    reparto={"aloy": "Aloy, chica pelirroja con trenzas largas y cuentas, pecas, ropa tribal de cuero y pieles, arco, un pequeño dispositivo triangular en la sien",
             "rost": "Rost, hombre corpulento de barba trenzada, pintura de guerra, ropa de pieles",
             "sobeck": "Elisabet Sobeck, científica pelirroja idéntica a Aloy pero adulta, bata de laboratorio de 2060, sonrisa serena",
             "maquina": "máquinas con forma de animales: un Atronador tipo dinosaurio, un Cuellilargo como jirafa, herbívoros tipo ciervo de metal con luces azules",
             "encapuchado": "encapuchados con armadura roja y ojos rojos"},
    sets={"valle": "valle verde con montañas nevadas y máquinas pastando", "ruinas": "ruinas de búnker antiguo con hologramas", "ceremonia": "explanada tribal con banderas",
          "pasado": "ciudad de 2060 devorada por máquinas militares, cielo rojo", "laboratorio": "laboratorio con hologramas y el expediente"},
    biblia="""Cadena causal: mundo de máquinas -> Aloy sin madre (gancho y motivo) -> Rost la cría -> el dispositivo (herramienta) -> la prueba (quiere saber) -> ataque y muerte de Rost (precio) -> ruinas: el fin del mundo antiguo -> Sobeck y su sistema -> sacrificio -> la cara idéntica (giro) -> clon (respuesta) -> salva el mundo.
Sin sangre: la muerte de Rost se sugiere con una explosión de luz y su arco cayendo.""")

V["hades_la_historia_de_zagreus"] = dict(
    titulo="Hades: la historia de Zagreus",
    pub=("El hijo del dios de la muerte intentó escapar del infierno... una y otra vez",
         "Zagreus muere en cada intento y vuelve a aparecer en casa de su padre. ¿Por qué quería salir? Hades en un minuto.",
         "#Hades #Zagreus #Supergiant #Videojuegos #HistoriaGamer #Mitologia #Shorts"),
    guion=B(
        "El hijo del dios de la muerte intentó escapar del infierno cientos de veces.",
        "Zagreus es el hijo de Hades, el rey del inframundo griego.",
        "Un día descubre un secreto: la mujer que lo crió, Nix, no es su madre.",
        "Su verdadera madre es Perséfone, y nadie le dice dónde está. Su padre lo ha prohibido.",
        "Así que Zagreus decide escapar del inframundo para encontrarla.",
        "Le ayudan sus parientes del Olimpo con regalos de poder.",
        "Pero cada vez que cae, vuelve a aparecer en casa de su padre, empapado en el río Estigia.",
        "Lo intenta una y otra vez. Y cada vez llega un poco más lejos.",
        "Hasta que vence a su padre en la salida, y llega a la superficie. Y encuentra a Perséfone.",
        "Pero no puede quedarse: nacido en el inframundo, en el mundo de arriba se apaga.",
        "Perséfone se fue porque Zagreus nació sin vida. Nix lo revivió en secreto.",
        "Al final, Perséfone vuelve a casa, y la familia se reconcilia.",
        "¿Tú habrías intentado escapar?"),
    reparto={"zagreus": "Zagreus, joven de piel morena, pelo negro, corona de laurel, un ojo rojo y otro verde, pies en llamas, toga roja con capa, espada",
             "hades": "Hades, dios enorme de piel pálida grisácea, barba negra, corona en llamas, túnica roja oscura",
             "persefone": "Perséfone, diosa de piel clara, pelo castaño con flores, vestido verde",
             "nix": "Nix, diosa de la noche, figura alta de piel morada oscura y cuernos de luna, serena",
             "olimpicos": "Zeus (barba blanca con rayos), Atenea (casco dorado), Poseidón (tridente y barba azul), en nubes"},
    sets={"casa_hades": "salón de la casa de Hades con columnas y el río Estigia rojo", "tartaro": "Tártaro, laberinto de piedra con fuego", "asfodelo": "Asfódelo, ríos de lava",
          "eliseo": "Elíseo, campos verdes con columnas", "superficie": "superficie con nieve, flores y un amanecer", "jardin": "jardín de Perséfone en la superficie"},
    biblia="""Cadena causal: hijo de Hades -> Nix no es su madre (siembra) -> Perséfone desaparecida y prohibida (motivo) -> escapa -> ayuda del Olimpo -> muere y vuelve (mecánica, gancho) -> persevera -> vence a Hades y la encuentra -> no puede quedarse (obstáculo) -> por qué se fue ella (giro) -> reconciliación.
Sin sangre: las caídas son destellos rojos y Zagreus emergiendo del río.""")

V["sekiro_la_historia_del_lobo"] = dict(
    titulo="Sekiro: la historia del Lobo",
    pub=("Un ninja juró proteger a un niño inmortal... y el niño quería morir",
         "El Lobo pierde un brazo y su señor en la misma noche. Para recuperarlo tendrá que romper una maldición que el propio niño quiere romper. Sekiro en un minuto.",
         "#Sekiro #ShadowsDieTwice #FromSoftware #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Un ninja juró proteger a un niño inmortal, y el niño quería morir.",
        "Japón, era Sengoku. El Lobo es un shinobi criado para obedecer a su padre adoptivo, el Búho.",
        "Su misión: proteger a Kuro, el Heredero Divino, un niño con una sangre que no deja morir.",
        "El clan Ashina secuestra a Kuro para usar ese poder en su guerra.",
        "El Lobo intenta rescatarlo. Un samurái, Genichiro, le corta el brazo y lo deja por muerto.",
        "Pero la sangre de Kuro lo resucita, y un escultor le da un brazo prostético lleno de armas.",
        "El Lobo libera a Kuro. Y el niño le pide algo inesperado: quiere romper la herencia del Dragón.",
        "Ese poder solo trae guerras.",
        "Para romperlo, el Lobo reúne los objetos de un ritual mientras el clan Ashina cae.",
        "El Búho, su padre adoptivo, lo traiciona para quedarse el poder. El Lobo lo vence.",
        "Al final, el ritual exige un precio: que Kuro muera.",
        "El Lobo cumple su deseo, y se convierte en escultor, como el hombre que le dio el brazo.",
        "¿Tú habrías cumplido el deseo de Kuro?"),
    reparto={"lobo": "el Lobo (Sekiro), shinobi con pelo largo recogido gris-castaño, bufanda roja hecha jirones, kimono gris y marrón, katana, brazo izquierdo prostético de madera y hierro",
             "kuro": "Kuro, niño de 10 años, pelo negro recogido, kimono blanco y dorado, mirada triste y madura",
             "genichiro": "Genichiro Ashina, samurái con armadura negra, pelo recogido, arco y katana, rayos",
             "buho": "el Búho, shinobi enorme y anciano, pelo blanco, capa de plumas, máscara",
             "escultor": "el Escultor, anciano con capucha, un solo brazo, tallando estatuas de Buda"},
    sets={"castillo": "castillo de Ashina en la montaña con nubes", "templo": "templo derruido con estatuas de Buda", "bosque_bambu": "bosque de bambú de noche con luna",
          "campo_juncos": "campo de juncos dorados bajo la luna (duelo)", "montana": "templo de montaña al amanecer"},
    biblia="""Cadena causal: el Lobo obedece al Búho -> protege a Kuro y su sangre inmortal (siembra) -> lo secuestran (por qué) -> pierde el brazo (precio) -> la sangre lo revive y el brazo prostético (herramienta) -> libera a Kuro -> el deseo de romper la herencia (gancho, giro) -> por qué -> ritual -> traición del Búho -> el precio final -> cumple y se vuelve escultor.
Sin sangre: el corte del brazo se sugiere con un destello y la manga vacía; la muerte de Kuro, con pétalos y una sonrisa en paz.""")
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
