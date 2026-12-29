import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]

V = {}

V["god_of_war_la_historia_de_kratos"] = dict(
    titulo="God of War: la historia de Kratos",
    guion=B(
        "Kratos mató a su propia familia... sin saberlo.",
        "Era el general más temido de Esparta, y nunca había perdido una batalla.",
        "Hasta que, a punto de morir en una batalla, le ofrece su vida a Ares, el dios de la guerra.",
        "Ares lo salva y le encadena dos espadas a los brazos. Desde entonces, Kratos mata en su nombre.",
        "Una noche, Ares lo manda a arrasar una aldea, y Kratos entra en un templo golpeando a ciegas.",
        "Eran su mujer y su hija. Ares las había puesto allí, para que nada lo atara a su vida de antes.",
        "La oráculo de la aldea lo maldice: las cenizas de su familia se le pegan a la piel para siempre.",
        "Por eso es blanco. Por eso lo llaman el Fantasma de Esparta.",
        "Diez años sirve a los dioses para que le borren las pesadillas.",
        "Y la diosa Atenea le da la última misión: matar a Ares.",
        "Kratos abre la Caja de Pandora, se hace gigante y lo mata.",
        "Pero los dioses nunca le borran las pesadillas, y años después Kratos destruye el Olimpo.",
        "¿Tú habrías perdonado a los dioses?"),
    reparto={"kratos": "Kratos, espartano musculoso, piel blanca como ceniza, tatuaje rojo que le cruza la cara y el cuerpo, calvo, barba negra corta, falda de guerrero y dos espadas encadenadas a los brazos (antes de la maldición: piel morena)",
             "ares": "Ares, dios de la guerra, gigantesco, armadura negra, cabeza y barba de fuego",
             "atenea": "Atenea, diosa, túnica blanca y dorada, casco griego, serena",
             "oraculo": "la oráculo de la aldea, anciana con capucha y ojos brillantes",
             "familia": "Lysandra, mujer de Kratos, y Calliope, su hija pequeña (solo de lejos, en silueta o recuerdo, sin violencia visible)"},
    sets={"campo_batalla": "campo de batalla griego antiguo al atardecer", "aldea": "aldea griega en llamas de noche",
          "templo": "templo griego oscuro con columnas", "olimpo": "monte Olimpo entre nubes doradas",
          "atenas": "Atenas en ruinas con Ares gigante"},
    biblia="""Personajes: Kratos, Ares, Atenea, la oráculo, su familia (solo recuerdo).
Cadena causal: general invicto -> va a morir y pacta con Ares (por qué sirve a Ares) -> espadas encadenadas -> Ares lo engaña y mata a su familia (gancho) -> maldición de las cenizas (por qué es blanco) -> sirve diez años para que le borren las pesadillas (motivo) -> Atenea le pide matar a Ares -> Caja de Pandora -> los dioses no cumplen -> destruye el Olimpo.
Sin sangre: la muerte de la familia se sugiere con siluetas, fuego y el gesto de Kratos.""")

V["the_last_of_us_la_historia_de_joel"] = dict(
    titulo="The Last of Us: la historia de Joel",
    guion=B(
        "Joel salvó a una niña, y condenó al mundo entero.",
        "Todo empieza la primera noche del brote: un hongo convierte a la gente en monstruos.",
        "En la huida, un soldado dispara y mata a Sarah, la hija de Joel.",
        "Veinte años después, Joel es un contrabandista frío en una ciudad en ruinas.",
        "Y le encargan llevar a una chica de catorce años, Ellie, al otro lado del país.",
        "Ellie es especial: un infectado la mordió, y no se transformó. Es inmune.",
        "Un grupo rebelde, los Luciérnagas, cree que con ella puede fabricar una cura.",
        "El viaje dura un año. Joel pierde amigos, casi muere, y es Ellie quien lo salva a él.",
        "Sin darse cuenta, Joel vuelve a tener una hija.",
        "Llegan al hospital de los Luciérnagas, y le explican la verdad: para sacar la cura, Ellie tiene que morir.",
        "Joel no lo permite. Entra al quirófano y se la lleva en brazos.",
        "Cuando Ellie despierta, Joel le miente: le dice que la cura no funcionaba.",
        "¿Tú habrías hecho lo mismo que Joel?"),
    reparto={"joel": "Joel, 50 años, barba canosa, pelo corto castaño con canas, camisa de franela, mochila, mirada cansada",
             "ellie": "Ellie, 14 años, pelo castaño recogido en coleta, pecas, camiseta y chaqueta, mochila",
             "sarah": "Sarah, hija de Joel, 12 años, pelo castaño, camiseta (solo en el prólogo y en recuerdo)",
             "soldado": "soldado con máscara de gas y fusil",
             "infectado": "infectado con la cabeza abierta en hongos (estilo cartoon, no gore)",
             "medico": "médico de los Luciérnagas con bata y mascarilla"},
    sets={"ciudad_noche": "pueblo de Texas en caos la noche del brote", "ruinas": "ciudad en ruinas cubierta de plantas",
          "carretera": "carretera abandonada entre bosque", "invierno": "bosque nevado", "hospital": "pasillo y quirófano de hospital",
          "coche": "coche por dentro al final"},
    biblia="""Personajes: Joel, Ellie, Sarah (prólogo), soldado, médico.
Cadena causal: brote -> muere Sarah (la herida de Joel) -> 20 años, Joel frío -> encargo Ellie -> Ellie inmune (por qué importa) -> los Luciérnagas quieren la cura -> el viaje los une; Ellie lo salva (por qué la quiere) -> la cura exige su muerte -> Joel la salva (gancho) -> le miente.
Sin sangre: la muerte de Sarah se sugiere (fogonazo, Joel abrazándola); el rescate se ve como Joel llevándola en brazos.""")

V["resident_evil_la_historia_de_leon"] = dict(
    titulo="Resident Evil: la historia de Leon",
    guion=B(
        "Su primer día como policía fue el peor de la historia.",
        "1998. Leon Kennedy llega a Raccoon City para empezar en la comisaría.",
        "Pero un virus de la empresa Umbrella ha convertido la ciudad en zombis.",
        "Leon sobrevive junto a Claire Redfield, una chica que buscaba a su hermano.",
        "Y descubre que Umbrella fabricaba armas biológicas a escondidas, bajo la ciudad.",
        "Escapan justo antes de que el gobierno borre Raccoon City del mapa con un misil.",
        "Pero el gobierno no lo deja ir: sabe demasiado. Así que lo convierte en agente secreto.",
        "Seis años después, su misión: rescatar a Ashley, la hija del presidente, secuestrada en un pueblo de España.",
        "Los aldeanos no son zombis: un parásito, las Plagas, los controla como marionetas.",
        "Detrás hay una secta que quiere infectarla para controlar al presidente.",
        "Leon y Ashley también acaban infectados, y se arrancan el parásito con una máquina.",
        "Leon destruye la secta y vuelve a casa con Ashley, sana y salva.",
        "¿Tú habrías aguantado lo que aguantó Leon?"),
    reparto={"leon": "Leon S. Kennedy, joven rubio con flequillo largo a un lado, uniforme de policía azul de Raccoon City (1998) y luego chaqueta de cuero marrón con cuello de piel (2004)",
             "claire": "Claire Redfield, pelo castaño en coleta, chaqueta roja, decidida",
             "ashley": "Ashley Graham, rubia con melena corta, jersey naranja y falda de cuadros",
             "zombi": "zombi cartoon verde y torpe (no gore)",
             "aldeano": "aldeano poseído de pueblo español, boina, horca, ojos rojos",
             "sectario": "líder de la secta, túnica morada con capucha y báculo"},
    sets={"raccoon": "Raccoon City de noche en llamas", "comisaria": "vestíbulo de la comisaría con estatua",
          "laboratorio": "laboratorio subterráneo de Umbrella", "misil": "ciudad vista desde lejos con un misil cayendo",
          "pueblo": "pueblo rural español con niebla", "castillo": "castillo de la secta"},
    biblia="""Personajes: Leon, Claire, Ashley, zombis, aldeanos, secta.
Cadena causal: primer día (gancho) -> ciudad infectada por Umbrella -> sobrevive con Claire -> descubre el laboratorio -> misil -> el gobierno lo recluta porque sabe demasiado (por qué acaba de agente) -> misión Ashley -> las Plagas (no son zombis) -> la secta quiere controlar al presidente (por qué la secuestran) -> los infectan y se curan -> rescate.""")

V["batman_arkham_la_historia_de_jason_todd"] = dict(
    titulo="Batman Arkham: la historia del Caballero de Arkham",
    guion=B(
        "El peor enemigo de Batman era el chico al que él mismo entrenó.",
        "Jason Todd era el segundo Robin: el compañero de Batman, un chico de la calle.",
        "Hasta que el Joker lo secuestró.",
        "Durante meses, el Joker lo torturó en el Asilo Arkham para que odiara a Batman.",
        "Y le hizo creer que Batman no iba a buscarlo, que ya lo había reemplazado.",
        "Luego grabó un vídeo en el que fingía matarlo, y se lo envió a Batman.",
        "Batman lo dio por muerto. Pero Jason sobrevivió, lleno de odio.",
        "Años después aparece en Gotham un soldado con armadura y un ejército: el Caballero de Arkham.",
        "Conoce todos los trucos de Batman, porque fue Batman quien se los enseñó.",
        "Se une al Espantapájaros para destruirlo, y casi lo consigue.",
        "Hasta que Batman lo reconoce, y le dice la verdad: lo buscó durante meses.",
        "Jason se quita la máscara. Y al final, es él quien le salva la vida a Batman.",
        "¿Tú habrías perdonado a Batman?"),
    reparto={"batman": "Batman, traje gris oscuro con murciélago negro en el pecho, capa y máscara con orejas, mandíbula marcada",
             "jason": "Jason Todd, adolescente pelinegro; de Robin: traje rojo y verde con antifaz; de adulto: armadura azul oscuro y casco con visor rojo (el Caballero de Arkham), cicatriz en forma de J en la mejilla",
             "joker": "Joker, piel blanca, pelo verde, sonrisa enorme, traje morado",
             "espantapajaros": "Espantapájaros, máscara de saco con costuras, sombrero, gas verde"},
    sets={"gotham": "azoteas de Gotham de noche con la batseñal", "arkham": "celda del Asilo Arkham", "batcueva": "batcueva con pantallas",
          "ejercito": "calle de Gotham con tanques y soldados de la milicia"},
    biblia="""Personajes: Batman, Jason Todd (Robin / Caballero de Arkham), Joker, Espantapájaros.
Cadena causal: Jason era Robin -> secuestrado -> torturado para odiar -> le hacen creer que lo reemplazaron (motivo del odio) -> vídeo falso (por qué Batman lo da por muerto) -> vuelve como el Caballero (gancho) -> conoce sus trucos -> se alía con el Espantapájaros -> Batman le dice que lo buscó (giro) -> lo salva.
Sin sangre ni tortura explícita: la tortura se sugiere con la celda, la risa del Joker y el gesto de Jason.""")

V["spider_man_la_historia_de_otto"] = dict(
    titulo="Marvel's Spider-Man: el villano era su jefe",
    guion=B(
        "El peor villano de Spider-Man era su propio jefe.",
        "Peter Parker lleva ocho años siendo Spider-Man, y de día trabaja con un científico: Otto Octavius.",
        "Otto es un genio bueno, que fabrica brazos robóticos para personas con discapacidad.",
        "Pero su laboratorio está en la ruina: Norman Osborn, el alcalde y su antiguo socio, le quitó el dinero.",
        "Otto se obsesiona con vengarse, y el chip que controla sus brazos mecánicos empieza a cambiarle la mente.",
        "En secreto, saca de la cárcel a los peores enemigos de Spider-Man: los Seis Siniestros.",
        "Juntos sueltan en Nueva York un virus mortal.",
        "Peter descubre la verdad: Otto, su mentor, es el Doctor Octopus.",
        "Pelean en lo alto de Oscorp, y Peter lo derrota.",
        "Pero la tía May, que lo crió, se ha contagiado.",
        "Y solo queda una muestra de la cura: puede salvarla a ella... o a toda la ciudad.",
        "Peter elige la ciudad. Y la tía May se despide de él.",
        "¿Tú a quién habrías salvado?"),
    reparto={"peter": "Peter Parker, joven castaño con pelo revuelto, sudadera; como Spider-Man: traje rojo y azul con araña blanca grande en el pecho",
             "otto": "Otto Octavius, 50 años, pelo castaño despeinado, gafas redondas, bata de laboratorio; como Doctor Octopus: gafas verdes y cuatro brazos mecánicos dorados a la espalda",
             "may": "tía May, mujer mayor, pelo blanco recogido, cárdigan, sonrisa dulce",
             "norman": "Norman Osborn, alcalde, traje caro, pelo canoso, gesto arrogante",
             "siniestros": "los Seis Siniestros en silueta (Electro, Rhino, Escorpión, Buitre, Señor Negativo)"},
    sets={"nueva_york": "rascacielos de Nueva York al atardecer", "laboratorio": "laboratorio de Otto con brazos robóticos",
          "oficina_alcalde": "despacho del alcalde", "carcel": "la Balsa, prisión de supervillanos", "oscorp": "azotea de la torre Oscorp de noche",
          "hospital": "habitación del refugio con la tía May en la cama"},
    biblia="""Personajes: Peter/Spider-Man, Otto/Doctor Octopus, tía May, Norman Osborn, los Seis Siniestros.
Cadena causal: Peter trabaja con Otto (gancho) -> Otto es bueno -> Norman le quita el dinero (motivo) -> el chip le cambia la mente (por qué se vuelve malo) -> libera a los Seis Siniestros -> virus -> Peter descubre a Otto -> lo derrota -> May contagiada -> una sola muestra (dilema) -> elige la ciudad.""")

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
    print(nombre, sum(len(b["texto"].split()) for b in v["guion"]), "palabras")
