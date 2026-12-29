import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]
V = {}

V["red_dead_redemption_la_historia_de_john_marston"] = dict(
    titulo="Red Dead Redemption: la historia de John Marston",
    pub=("El gobierno lo obligó a cazar a su propia banda... y luego lo traicionó",
         "John Marston había dejado el crimen hasta que secuestraron a su familia. El trato parecía justo. El final de Red Dead Redemption en un minuto.",
         "#RedDeadRedemption #JohnMarston #Rockstar #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "El gobierno obligó a John Marston a cazar a su propia banda, y después lo traicionó.",
        "1911. John dejó el crimen y vive en un rancho con su mujer, Abigail, y su hijo, Jack.",
        "Hasta que unos agentes federales se llevan a su familia.",
        "El trato: si quiere volver a verlos, tiene que cazar a los hombres de su antigua banda.",
        "Va a por Bill Williamson, y lo reciben a tiros. Lo persigue hasta México, y después a Javier Escuella.",
        "Al final queda el líder: Dutch van der Linde, el hombre que lo crió.",
        "Dutch, acorralado, le dice que el gobierno siempre necesitará un monstruo nuevo. Y salta al vacío.",
        "John vuelve a casa, y por fin trabaja el rancho en paz.",
        "Pero los agentes no han terminado: él también era de la banda.",
        "Un día, un ejército rodea el rancho. John pone a salvo a Abigail y a Jack...",
        "...y sale solo a enfrentarse a todos.",
        "Años después, Jack, ya adulto, encuentra al agente que lo ordenó. Y se venga.",
        "¿Tú habrías hecho el trato?"),
    reparto={"john": "John Marston, pelo negro largo hasta la nuca, cicatrices en la mejilla, sombrero vaquero negro, camisa y chaqueta de cuero, revólver",
             "abigail": "Abigail, mujer de John, pelo castaño recogido, vestido sencillo de granja",
             "jack": "Jack, hijo de John, adolescente con libro; de adulto: parecido a John con sombrero",
             "ross": "Edgar Ross, agente federal, bigote canoso, traje y sombrero hongo, mirada fría",
             "dutch": "Dutch van der Linde, mayor, pelo negro con canas, abrigo, mirada perdida",
             "bill": "Bill Williamson, forajido corpulento, bigote y sombrero",
             "javier": "Javier Escuella, forajido mexicano, pelo largo, chaqueta de charro"},
    sets={"rancho": "rancho de madera con corral y pradera", "fuerte": "fuerte del desierto", "mexico": "pueblo mexicano bajo el sol",
          "nieve": "montaña nevada con acantilado", "atardecer": "rancho rodeado de soldados al atardecer", "tumba": "colina con dos tumbas"},
    biblia="""Cadena causal: retirado -> secuestran a su familia (por qué obedece) -> caza a Bill, Javier -> Dutch (el que lo crió) -> Dutch salta, su profecía (siembra) -> vuelve a casa -> los agentes lo traicionan (gancho) -> sacrificio -> Jack se venga.
El final de John se sugiere (sale por la puerta, fogonazos de lejos, fundido), sin mostrar heridas.""")

V["max_payne_la_historia_de_max"] = dict(
    titulo="Max Payne: la historia de Max",
    pub=("Lo perdió todo en una noche... y no fue casualidad",
         "Un policía de Nueva York vuelve a casa y encuentra a su familia muerta. Años después descubre que alguien muy poderoso lo ordenó. La historia de Max Payne en un minuto.",
         "#MaxPayne #Rockstar #Remedy #Videojuegos #HistoriaGamer #NeoNoir #Shorts"),
    guion=B(
        "Max Payne lo perdió todo en una noche, y descubrió que no fue casualidad.",
        "Max es policía en Nueva York. Una noche vuelve a casa y la encuentra llena de drogadictos armados.",
        "Llega tarde: su esposa y su hija recién nacida ya no están.",
        "Los atacantes iban drogados con una sustancia nueva: la Valquiria.",
        "Max entra en la brigada antidroga como agente encubierto, para encontrar el origen.",
        "Pero su compañero Alex, el único que conocía su tapadera, aparece muerto, y le culpan a él.",
        "Ahora Max es un fugitivo, perseguido por la policía y por la mafia.",
        "Siguiendo la droga, descubre que la Valquiria nació en un proyecto secreto del ejército.",
        "Y que su esposa murió porque encontró, sin querer, documentos de ese proyecto.",
        "Detrás de todo está Nicole Horne, la jefa de una gran farmacéutica.",
        "Max llega hasta su rascacielos en plena tormenta de nieve, y derriba su helicóptero.",
        "Lo arrestan. Pero sonríe: un aliado poderoso le ha prometido que saldrá libre.",
        "¿Tú habrías hecho justicia por tu cuenta?"),
    reparto={"max": "Max Payne, pelo negro corto engominado, mandíbula marcada, cara de pocos amigos, chaqueta de cuero negra y camisa",
             "michelle": "Michelle, esposa de Max, pelo castaño, sonrisa dulce (solo en recuerdos, con la cuna del bebé)",
             "alex": "Alex Balder, compañero de Max, bigote, gabardina",
             "horne": "Nicole Horne, empresaria, pelo rubio recogido, traje de chaqueta blanco, mirada gélida",
             "matones": "matones drogados con ojos rojos y chaquetas (sin gore)",
             "woden": "Alfred Woden, anciano elegante con bastón (solo de lejos)"},
    sets={"casa": "casa de Max de noche, puerta abierta y luz roja", "calle_nieve": "calle de Nueva York de noche con tormenta de nieve",
          "comisaria": "oficina de la brigada antidroga", "metro": "estación de metro abandonada", "rascacielos": "azotea del rascacielos con helipuerto en la ventisca",
          "laboratorio": "laboratorio militar con viales azules"},
    biblia="""Cadena causal: vuelve a casa, familia perdida (gancho) -> la droga Valquiria (pista) -> encubierto (por qué investiga) -> muere Alex y lo culpan (por qué es fugitivo) -> proyecto militar -> su esposa vio documentos (por qué fue objetivo) -> Nicole Horne -> rascacielos -> arresto con aliado.
Sin sangre ni cuerpos: la tragedia se cuenta con la cuna vacía y la cara de Max.""")

V["metal_gear_solid_3_la_historia_de_big_boss"] = dict(
    titulo="Metal Gear Solid 3: la historia de Big Boss",
    pub=("Tuvo que matar a la mujer que lo crió como soldado",
         "Naked Snake recibió la orden más dura: acabar con The Boss, su mentora, que había traicionado a su país... o eso le dijeron. MGS3 en un minuto.",
         "#MetalGearSolid #MGS3 #BigBoss #TheBoss #Konami #Videojuegos #Shorts"),
    guion=B(
        "Big Boss tuvo que matar a la mujer que lo crió como soldado.",
        "1964, plena Guerra Fría. Naked Snake es un soldado de élite estadounidense.",
        "Su mentora es The Boss, la mejor soldado de la historia.",
        "Pero en una misión en la Unión Soviética, The Boss deserta y se pasa al bando ruso.",
        "Y le entrega al coronel Volgin dos bombas nucleares estadounidenses.",
        "Volgin lanza una contra un laboratorio soviético, y el mundo culpa a Estados Unidos.",
        "Para evitar una guerra nuclear, Snake recibe una orden: matar a The Boss.",
        "Atraviesa la selva, sobrevive a Volgin y destruye su arma gigante.",
        "Al final, la encuentra en un campo de flores blancas.",
        "Ella no huye: lucha, pierde, y le pide que acabe con ella.",
        "Después, Snake descubre la verdad: The Boss nunca traicionó a nadie. Su deserción era una misión secreta.",
        "Su país la sacrificó para tapar el escándalo. Y a él le dan una medalla: el título de Big Boss.",
        "¿Tú habrías cumplido la orden?"),
    reparto={"snake": "Naked Snake, pelo castaño, barba de días, bandana negra en la frente, traje de camuflaje verde, mirada seria",
             "boss": "The Boss, mujer de pelo rubio platino corto, traje blanco de combate ajustado, cicatriz en el pecho (en forma de serpiente, sin mostrar herida), mirada serena",
             "volgin": "coronel Volgin, gigante ruso con cicatrices en la cara, uniforme con charreteras y electricidad azul en las manos",
             "presidente": "presidente de EE. UU. en su despacho (de espaldas o en sombra)"},
    sets={"selva": "selva soviética densa con niebla", "laboratorio": "laboratorio soviético con explosión nuclear de lejos (hongo cartoon)",
          "fortaleza": "fortaleza de Volgin con el tanque gigante", "flores": "campo de flores blancas bajo cielo azul", "tumba": "tumba sencilla con una cruz en el bosque"},
    biblia="""Cadena causal: Snake y su mentora (gancho) -> ella deserta (traición aparente) -> nukes a Volgin -> Volgin lanza una, culpan a EE. UU. (por qué la orden) -> la orden -> la misión -> el campo de flores (confrontación) -> ella pide morir -> la verdad (giro) -> el sacrificio y la medalla amarga.
Sin sangre: el disparo final se sugiere (flores que se levantan con el viento, fundido a blanco).""")

V["ghost_of_tsushima_la_historia_de_jin"] = dict(
    titulo="Ghost of Tsushima: la historia de Jin Sakai",
    pub=("Para salvar su isla tuvo que dejar de ser samurái",
         "Los mongoles arrasan Tsushima y solo sobrevive Jin Sakai. Para vencer tendrá que romper todo lo que le enseñó su tío. Ghost of Tsushima en un minuto.",
         "#GhostOfTsushima #JinSakai #Samurai #PlayStation #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Para salvar su isla, Jin Sakai tuvo que dejar de ser samurái.",
        "1274. Los mongoles invaden la isla de Tsushima con un ejército enorme.",
        "Los samuráis cargan de frente, con honor, y casi todos caen en la playa.",
        "Solo sobrevive Jin. Su tío, Lord Shimura, queda prisionero del general mongol Khotun Khan.",
        "Jin intenta rescatarlo atacando de frente, como le enseñaron, y casi muere.",
        "Así que cambia de método: ataca de noche, por la espalda, desde las sombras.",
        "Rescata a su tío y libera aldea tras aldea. El pueblo empieza a llamarlo el Fantasma.",
        "Pero para su tío, un samurái no se esconde: eso es deshonor.",
        "Jin envenena un castillo enemigo para salvar a sus hombres, y el shogun ordena arrestarlo.",
        "Jin escapa, derrota a Khotun Khan y salva la isla.",
        "Pero el shogun ordena a su tío acabar con él. Y se baten en duelo en un campo de hierba.",
        "Su tío lo crió como a un hijo. Y ahora tiene que elegir.",
        "¿Tú qué habrías elegido: el honor, o salvar a tu gente?"),
    reparto={"jin": "Jin Sakai, samurái joven, pelo negro recogido en moño, barba corta; armadura samurái azul y blanca; como Fantasma: máscara oni negra y capucha",
             "shimura": "Lord Shimura, tío de Jin, mayor, barba gris, armadura dorada y roja, serio",
             "khan": "Khotun Khan, general mongol, barba negra, casco de pieles, armadura de cuero, sonrisa cruel",
             "mongoles": "soldados mongoles con cascos puntiagudos y escudos",
             "aldeanos": "aldeanos japoneses agradecidos"},
    sets={"playa": "playa de Komoda con barcos mongoles y niebla", "castillo": "castillo japonés en llamas de noche", "bosque": "bosque de arces rojos",
          "aldea": "aldea japonesa liberada", "campo_hierba": "campo de hierba plateada mecida por el viento con un árbol"},
    biblia="""Cadena causal: invasión -> carga suicida (el honor falla) -> Jin sobrevive, tío preso (motivo) -> falla de frente (por qué cambia) -> se vuelve el Fantasma -> su tío lo desaprueba (conflicto) -> veneno (punto sin retorno) -> arresto -> vence a Khan -> duelo con su tío (dilema final).
Sin sangre: las caídas en la playa se ven con siluetas y estandartes que caen.""")

V["mafia_la_historia_de_tommy_angelo"] = dict(
    titulo="Mafia: la historia de Tommy Angelo",
    pub=("Entró en la mafia por culpa de una carrera de taxi",
         "Tommy Angelo era un taxista honrado en plena ley seca. Una noche, dos mafiosos se subieron a su taxi y su vida cambió para siempre. Mafia en un minuto.",
         "#Mafia #TommyAngelo #MafiaDefinitiveEdition #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Tommy Angelo entró en la mafia por culpa de una carrera de taxi.",
        "1930, Lost Heaven, en plena ley seca. Tommy es un taxista honrado.",
        "Una noche, dos mafiosos heridos se meten en su taxi y le obligan a huir de unos sicarios.",
        "Tommy los salva, y su jefe, Don Salieri, le paga bien y le ofrece trabajo.",
        "Él dice que no. Pero al día siguiente, los rivales destrozan su taxi y van a por él.",
        "Así que corre al bar de Salieri, y entra en la familia.",
        "Con los años, Tommy se convierte en uno de los mejores hombres de Salieri.",
        "Pero descubre que Salieri le mintió: traficaban con droga, cuando le habían jurado que no.",
        "Tommy y su amigo Paulie atracan un banco para irse por su cuenta, y Paulie aparece muerto.",
        "Perseguido por la familia, Tommy testifica ante la policía a cambio de protección.",
        "Salieri cae, y Tommy vive años tranquilo con su mujer y su hija, con otro nombre.",
        "Hasta que un día, regando el jardín, dos hombres se le acercan: el señor Salieri le manda saludos.",
        "¿Tú habrías aceptado el trabajo?"),
    reparto={"tommy": "Tommy Angelo, joven de pelo castaño engominado, gorra plana de taxista y chaqueta; después traje marrón de rayas y sombrero fedora; de mayor: canoso con chaleco de punto",
             "salieri": "Don Ennio Salieri, mafioso mayor, bigote, traje negro, anillo, mirada calculadora",
             "paulie": "Paulie, amigo de Tommy, bajito, pelo negro, traje gris, sonriente",
             "sam": "Sam, mafioso alto de la familia, traje oscuro",
             "sicarios": "sicarios de la familia rival Morello con gabardinas y metralletas Thompson",
             "detective": "detective Norman, gabardina y sombrero"},
    sets={"ciudad_30": "calle de Lost Heaven años 30 de noche con coches clásicos y neones", "taxi": "taxi amarillo antiguo por dentro",
          "bar": "bar de Salieri con barra de madera", "banco": "banco de mármol", "jardin": "casa con jardín y valla blanca, mañana soleada"},
    biblia="""Cadena causal: taxista honrado (gancho) -> salva a dos mafiosos -> rechaza el trabajo -> los rivales van a por él (por qué entra) -> asciende -> la mentira de la droga (ruptura) -> el banco y Paulie muerto (por qué huye) -> testifica -> años de paz -> la venganza de Salieri.
El final se sugiere: los dos hombres, la manguera que cae, fundido. Sin violencia gráfica.""")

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
