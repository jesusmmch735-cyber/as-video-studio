import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]
V = {}

V["red_dead_redemption_2_la_historia_de_arthur"] = dict(
    titulo="Red Dead Redemption 2: la historia de Arthur Morgan",
    pub=("Arthur Morgan dio su vida por la banda que lo traicionó",
         "Dutch lo recogió de niño y lo hizo su mejor pistolero. Pero un soplón, una enfermedad y un líder que perdió el rumbo lo cambiaron todo. La historia de Arthur Morgan en un minuto.",
         "#RedDeadRedemption2 #ArthurMorgan #RDR2 #Rockstar #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Arthur Morgan dio su vida por la banda que lo traicionó.",
        "1899. La banda de Dutch van der Linde huye tras un robo que salió mal.",
        "Arthur es su pistolero de confianza: Dutch lo recogió cuando era un niño.",
        "Dutch les promete un último golpe, y después, una vida libre lejos de la ley.",
        "Pero cada golpe sale peor, y los detectives de Pinkerton les pisan los talones.",
        "En un cobro de deudas, un hombre enfermo le tose encima a Arthur.",
        "Meses después llega el diagnóstico: tuberculosis. Le queda poco.",
        "Y descubre la verdad: Micah, el nuevo favorito de Dutch, es un soplón de los Pinkerton.",
        "Dutch no le cree. Elige a Micah y va dejando atrás a sus amigos, uno a uno.",
        "Arthur, enfermo, decide gastar lo que le queda en salvar a John Marston y a su familia.",
        "Le da su dinero a John y se queda atrás, para cubrir su huida.",
        "Se enfrenta a Micah, y muere en la montaña, mirando el amanecer.",
        "¿Tú habrías hecho lo mismo por tus amigos?"),
    reparto={"arthur": "Arthur Morgan, 36 años, barba corta castaña, sombrero vaquero gris, camisa azul clara, chaleco, revólver",
             "dutch": "Dutch van der Linde, pelo negro engominado con raya, bigote fino, chaleco elegante, carismático",
             "micah": "Micah Bell, rubio sucio con pelo largo, bigote, sombrero blanco, sonrisa de rata",
             "john": "John Marston, pelo negro largo, cicatrices en la cara, sombrero negro",
             "abigail_jack": "Abigail y Jack, mujer y hijo pequeño de John",
             "pinkerton": "detective de Pinkerton con bombín y bigote"},
    sets={"campamento": "campamento de la banda en el bosque con fogata", "pueblo_oeste": "pueblo del Oeste polvoriento",
          "pradera": "pradera al atardecer con caballos", "medico": "consulta de médico antigua", "montana": "cima de montaña al amanecer"},
    biblia="""Cadena causal: Dutch lo crió (por qué es leal) -> promesa del último golpe -> todo sale peor, Pinkerton -> contagio -> tuberculosis (por qué se sacrifica) -> Micah soplón -> Dutch elige a Micah (la traición del gancho) -> Arthur salva a John -> muere al amanecer.""")

V["mortal_kombat_la_historia_de_scorpion"] = dict(
    titulo="Mortal Kombat: la historia de Scorpion",
    pub=("Scorpion pasó años vengándose del hombre equivocado",
         "Le dijeron que el clan rival mató a su familia, y volvió del infierno para vengarse. Pero el verdadero culpable estaba a su lado. La historia de Scorpion en un minuto.",
         "#MortalKombat #Scorpion #SubZero #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Scorpion pasó años vengándose del hombre equivocado.",
        "Hanzo Hasashi era un ninja del clan Shirai Ryu, con una esposa y un hijo.",
        "Un día, Sub-Zero, guerrero del clan rival Lin Kuei, lo mata en combate.",
        "Pero el hechicero Quan Chi lo trae de vuelta del infierno, convertido en espectro.",
        "Y le cuenta que, mientras moría, los Lin Kuei asesinaron a su mujer, a su hijo y a todo su clan.",
        "Hanzo se convierte en Scorpion: un ninja de fuego con un arpón, y una sola idea.",
        "En el torneo, mata a Sub-Zero. Pero su clan sigue sin descansar en paz.",
        "Durante años trabaja para Quan Chi, convencido de que el enemigo son los Lin Kuei.",
        "Hasta que descubre la verdad: quien mató a su familia fue Quan Chi.",
        "Lo hizo para tener a su lado al guerrero más rabioso del mundo.",
        "Scorpion se lanza contra Quan Chi, y por fin se cobra su venganza.",
        "Y hace las paces con el nuevo Sub-Zero, el hermano del hombre al que mató.",
        "¿Tú habrías perdonado a Sub-Zero?"),
    reparto={"scorpion": "Scorpion (Hanzo Hasashi), ninja con traje amarillo y negro, máscara, ojos blancos sin pupila, arpón con cuerda (kunai); como humano: pelo negro recogido",
             "subzero": "Sub-Zero, ninja con traje azul y negro, máscara, aura de hielo",
             "subzero_joven": "el nuevo Sub-Zero (Kuai Liang), más joven, traje azul con cicatriz",
             "quan_chi": "Quan Chi, hechicero calvo de piel blanca, marcas negras en la cabeza, capa con hombreras de pinchos, magia verde",
             "familia": "esposa y niño pequeño de Hanzo (solo en recuerdo, siluetas)"},
    sets={"aldea_ninja": "aldea japonesa del clan Shirai Ryu", "infierno": "Netherrealm, infierno de fuego y rocas",
          "torneo": "arena del torneo con antorchas", "templo": "templo en ruinas de noche"},
    biblia="""Cadena causal: Hanzo con familia -> muere a manos de Sub-Zero -> Quan Chi lo revive y le miente (por qué odia a los Lin Kuei) -> se vuelve Scorpion -> mata a Sub-Zero -> sirve a Quan Chi -> descubre la mentira (gancho) -> el motivo de Quan Chi -> venganza -> paz con el hermano.
Sin sangre ni fatalities: la venganza se ve con fuego y siluetas.""")

V["call_of_duty_black_ops_la_historia_de_mason"] = dict(
    titulo="Call of Duty Black Ops: la historia de Alex Mason",
    pub=("Obedeció durante años a un hombre que solo existía en su cabeza",
         "Alex Mason escapó de un gulag con su amigo Reznov... o eso creía. Los números, el lavado de cerebro y el giro de Black Ops en un minuto.",
         "#CallOfDuty #BlackOps #AlexMason #Reznov #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Alex Mason obedeció durante años a un hombre que solo existía en su cabeza.",
        "1961. Mason, agente de la CIA, cae preso en Cuba y acaba en un gulag soviético.",
        "Allí conoce a Viktor Reznov, un soldado ruso que odia al general Dragovich.",
        "Pero antes, Dragovich le ha lavado el cerebro: cuando escuche unos números, matará a quien le ordenen.",
        "Mason se fuga del gulag con la ayuda de Reznov.",
        "Años después, despierta atado a una silla. Le gritan: ¿qué significan los números?",
        "Dragovich prepara un ataque con gas sobre Estados Unidos, y los números son la señal.",
        "Mason recuerda: en cada misión, Reznov estaba a su lado, guiándolo.",
        "Pero Reznov nunca salió del gulag. Murió allí.",
        "Era una voz en su cabeza: Reznov le había reprogramado la mente para que matara a Dragovich.",
        "Con esa pista, Mason encuentra la estación de los números, frena el ataque y mata a Dragovich.",
        "Pero queda la duda: ¿a quién más le ordenaron matar los números?",
        "¿Tú crees que Mason disparó al presidente?"),
    reparto={"mason": "Alex Mason, pelo corto castaño, mandíbula cuadrada, chaleco militar, cara de cansancio",
             "reznov": "Viktor Reznov, soldado ruso, barba gris, gorro de piel ushanka, abrigo militar",
             "dragovich": "general Dragovich, ruso, ojo de cristal, uniforme con medallas, pelo canoso",
             "interrogador": "interrogadores con traje en sombra"},
    sets={"cuba": "playa de Cuba de noche con humo", "gulag": "gulag nevado de Vorkuta con alambradas",
          "interrogatorio": "sala de interrogatorio con silla eléctrica y pantallas de números", "barco": "barco de la estación de los números en el mar",
          "despacho_oval": "despacho presidencial en penumbra"},
    biblia="""Cadena causal: preso en Cuba -> gulag -> conoce a Reznov -> lavado de cerebro (siembra) -> fuga -> interrogatorio (los números) -> el ataque de gas (por qué importan) -> recuerdos con Reznov -> Reznov murió (giro) -> la reprogramación -> frena el ataque -> la duda del presidente (cierre abierto).
Sin violencia gráfica.""")

V["assassins_creed_2_la_historia_de_ezio"] = dict(
    titulo="Assassin's Creed II: la historia de Ezio",
    pub=("Vio ahorcar a su padre y a sus hermanos a los 17 años",
         "Ezio Auditore era un joven rico de Florencia hasta que traicionaron a su familia. Así nació uno de los asesinos más queridos de los videojuegos.",
         "#AssassinsCreed #Ezio #EzioAuditore #Ubisoft #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "A los diecisiete años, Ezio Auditore vio ejecutar a su padre y a sus hermanos.",
        "Florencia, 1476. Ezio es un joven rico que vive de fiestas y peleas.",
        "Hasta que su padre, Giovanni, es acusado de traición y arrestado con sus dos hermanos.",
        "Ezio corre a buscar ayuda, pero el juez que debía salvarlos los condena a la horca.",
        "Desde la multitud, Ezio lo ve todo, sin poder hacer nada.",
        "En el baúl de su padre encuentra una túnica blanca y una cuchilla oculta: su padre era un asesino.",
        "Así descubre una guerra secreta entre los Asesinos y los Templarios.",
        "Huye con su madre y su hermana a la villa de su tío Mario, que lo entrena.",
        "Y uno a uno, caza a los conspiradores que traicionaron a su familia.",
        "Detrás de todos está el más poderoso: Rodrigo Borgia, que llegará a ser papa.",
        "Ezio lo vence en el Vaticano. Pero no lo mata.",
        "Porque entiende que la venganza no le devolverá a su familia.",
        "¿Tú habrías dejado vivo a Rodrigo Borgia?"),
    reparto={"ezio": "Ezio Auditore, joven de pelo castaño recogido en coleta, cicatriz en el labio; de joven: ropa noble renacentista; de asesino: túnica blanca con capucha puntiaguda, faja roja",
             "giovanni": "Giovanni Auditore, padre de Ezio, barba, ropa noble oscura",
             "hermanos": "Federico (mayor) y Petruccio (niño), hermanos de Ezio",
             "mario": "tío Mario, mercenario corpulento con barba y armadura",
             "rodrigo": "Rodrigo Borgia, hombre mayor, túnica roja de cardenal y luego blanca de papa, nariz grande",
             "madre_hermana": "María y Claudia, madre y hermana de Ezio"},
    sets={"florencia": "tejados de Florencia al atardecer con la cúpula de la catedral", "plaza": "plaza de Florencia con multitud y patíbulo (sin mostrar la ejecución)",
          "villa": "villa de Monteriggioni en la Toscana", "vaticano": "salón del Vaticano con frescos"},
    biblia="""Cadena causal: joven rico -> arrestan a su familia -> el juez traidor (por qué mueren) -> la ejecución (gancho, solo sugerida: multitud, sogas, plano a Ezio) -> descubre la túnica (por qué se hace asesino) -> la guerra secreta -> entrenamiento -> caza conspiradores -> Rodrigo detrás de todo -> lo perdona.
Sin mostrar la ejecución: se ve la cara de Ezio y el patíbulo de lejos.""")

V["bioshock_la_historia_de_jack"] = dict(
    titulo="BioShock: la frase que lo controlaba todo",
    pub=("Durante todo el juego obedeció una frase sin saberlo",
         "Jack cae en el océano y llega a Rapture, una ciudad bajo el mar. Una voz amable lo guía por la radio... El giro más famoso de los videojuegos, en un minuto.",
         "#BioShock #Rapture #AndrewRyan #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Durante todo el juego, Jack obedeció una frase sin saberlo.",
        "1960. Jack sobrevive a un accidente de avión en mitad del océano.",
        "Nada hasta un faro, y baja en una batiesfera a Rapture: una ciudad secreta bajo el mar.",
        "La fundó Andrew Ryan, un millonario que quería una sociedad sin reyes, sin dioses y sin leyes.",
        "Pero está en ruinas: sus habitantes se volvieron locos por una sustancia que da poderes.",
        "Por la radio, un hombre amable, Atlas, le guía, y le pide ayuda para salvar a su familia.",
        "Y siempre le pide las cosas con la misma frase amable.",
        "Atlas lo lleva hasta Andrew Ryan. Y Ryan le revela la verdad.",
        "Jack nació en Rapture, y lo condicionaron: obedece cualquier orden que lleve esa frase.",
        "El avión no cayó por accidente. Todo estaba planeado.",
        "Y Atlas no existe: es Frank Fontaine, un mafioso que quiere quedarse con Rapture.",
        "Ryan se lo demuestra con una última orden: un hombre elige, un esclavo obedece.",
        "¿Tú te habrías dado cuenta?"),
    reparto={"jack": "Jack, joven con pelo corto oscuro, jersey de punto claro y pantalón, tatuajes de cadenas en las muñecas",
             "ryan": "Andrew Ryan, hombre de mediana edad, bigote fino, traje elegante años 40, mirada fría, palo de golf",
             "atlas": "Atlas (voz de radio), hombre de gorra de obrero y bigote (solo en la foto o en el altavoz)",
             "fontaine": "Frank Fontaine, mafioso de traje y sombrero, sonrisa cruel",
             "splicer": "habitante loco de Rapture con máscara de carnaval (no gore)"},
    sets={"oceano": "océano de noche con avión hundiéndose en llamas", "faro": "faro en mitad del mar",
          "rapture": "ciudad art déco bajo el mar con luces de neón y peces", "despacho_ryan": "despacho de Andrew Ryan con escritorio y palo de golf"},
    biblia="""Cadena causal: accidente -> faro -> Rapture y su utopía (contexto) -> ruina (peligro) -> Atlas le guía (confianza) -> la frase (siembra del gancho) -> Ryan revela: condicionado (gancho resuelto) -> el avión planeado -> Atlas es Fontaine -> la lección final.
La muerte de Ryan no se muestra: se queda en la frase y un fundido.""")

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
