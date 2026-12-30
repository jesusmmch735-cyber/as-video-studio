import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]
V = {}
V["prince_of_persia_las_arenas_del_tiempo"] = dict(
    titulo="Prince of Persia: Las Arenas del Tiempo",
    pub=("Liberó una arena que convirtió a todo un reino en monstruos... y luego borró el tiempo",
         "Un príncipe persa usa una daga mágica en un saqueo y libera las Arenas del Tiempo. Para arreglarlo tendrá que volver atrás. Prince of Persia en un minuto.",
         "#PrinceOfPersia #ArenasDelTiempo #Ubisoft #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Un príncipe destruyó un reino entero, y después borró que hubiera pasado.",
        "El Príncipe de Persia saquea con el ejército de su padre el palacio de un maharajá.",
        "Allí se queda con un tesoro: la Daga del Tiempo.",
        "Un visir traidor lo engaña para que la clave en un reloj de arena gigante, y lo libera todo.",
        "Las Arenas del Tiempo convierten a todo el reino en monstruos de arena. También a su padre.",
        "Solo se salvan el Príncipe, el visir, y Farah, la hija del maharajá.",
        "La daga le deja retroceder el tiempo unos segundos, y así sobrevive a trampas imposibles.",
        "Junto a Farah sube por el palacio para devolver la arena al reloj, y se enamoran.",
        "Pero el visir quiere la daga, para ser inmortal.",
        "En el reloj, el Príncipe clava la daga, y el tiempo retrocede hasta antes del saqueo.",
        "Nada ha pasado. Farah no lo conoce.",
        "Él le cuenta toda la historia, mata al visir, y ella, al final, cree que solo era un cuento.",
        "¿Tú habrías borrado lo que viviste?"),
    reparto={"principe": "el Príncipe, joven moreno de pelo largo oscuro, cinta en la frente, torso con chaleco abierto y pantalón bombacho, daga dorada con arena brillante en el pomo",
             "farah": "Farah, joven india de pelo negro largo recogido, top y falda de seda, arco",
             "visir": "el Visir, hombre delgado de barba puntiaguda, turbante con joya, túnica morada, bastón",
             "rey": "Shahraman, rey de Persia, barba gris, corona y armadura",
             "monstruo": "monstruos de arena: figuras de arena con ojos brillantes"},
    sets={"palacio": "palacio del maharajá en llamas durante el saqueo", "reloj": "reloj de arena gigante en una sala circular", "trampas": "pasillo con trampas de cuchillas y columnas",
          "torre": "torre del palacio sobre el desierto al atardecer", "tienda": "tienda de campaña del ejército persa de noche"},
    biblia="""Cadena causal: saqueo -> se queda la daga -> el visir lo engaña -> libera las Arenas (gancho) -> monstruos -> quedan tres -> la daga rebobina (mecánica) -> con Farah hacia el reloj -> el visir la quiere -> vuelve atrás (giro) -> Farah no lo recuerda -> le cuenta todo y vence al visir.""")

V["assassins_creed_la_historia_de_altair"] = dict(
    titulo="Assassin's Creed: la historia de Altaïr",
    pub=("Su maestro le mandó matar a nueve hombres... para quedarse con un tesoro",
         "Altaïr, el asesino más arrogante de la Hermandad, es degradado y debe ganarse su rango eliminando a nueve objetivos. La verdad está más cerca de lo que cree. Assassin's Creed en un minuto.",
         "#AssassinsCreed #Altair #Ubisoft #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "El maestro de Altaïr le mandó cazar a nueve hombres, para quedarse con un tesoro.",
        "1191, Tierra Santa. Altaïr es el mejor asesino de la Hermandad, y el más arrogante.",
        "En una misión por un artefacto, el Fragmento del Edén, rompe las reglas y fracasa.",
        "Su maestro, Al Mualim, le quita el rango y le da una última oportunidad.",
        "Debe eliminar a nueve hombres poderosos en Damasco, Acre y Jerusalén.",
        "Uno a uno, los encuentra. Y todos le dicen algo parecido.",
        "No eran tiranos sin más: querían usar el Fragmento para traer la paz, controlando las mentes.",
        "El último es el jefe de los templarios, Robert de Sablé.",
        "Y con su último aliento le revela quién era el décimo traidor: Al Mualim.",
        "Su maestro quería el Fragmento para él solo, y lo usó para borrar a sus rivales.",
        "Altaïr vuelve y se enfrenta a su maestro, que usa el Fragmento para crear ilusiones.",
        "Altaïr lo vence, y descubre en el Fragmento un mapa con lugares secretos por todo el mundo.",
        "¿Tú habrías confiado en tu maestro?"),
    reparto={"altair": "Altaïr, asesino con túnica blanca de capucha puntiaguda, faja roja, espada y cuchilla oculta en la muñeca, cicatriz en el labio",
             "almualim": "Al Mualim, anciano de barba gris con túnica oscura y turbante, un ojo ciego",
             "robert": "Robert de Sablé, caballero templario corpulento con armadura y cruz roja",
             "objetivos": "objetivos (mercaderes, médicos, nobles) con ropas del siglo XII"},
    sets={"masyaf": "fortaleza de Masyaf en la montaña", "jerusalen": "tejados de Jerusalén al atardecer", "damasco": "zoco de Damasco", "acre": "puerto de Acre",
          "torre": "torre alta con salto de fe a un carro de heno", "jardin": "jardín de Masyaf con el Fragmento brillando"},
    biblia="""Cadena causal: arrogante (contexto) -> falla la misión -> degradado y la última oportunidad -> nueve objetivos -> todos le hablan del Fragmento (pista) -> Robert (último) -> el décimo traidor (giro, gancho) -> motivo de Al Mualim -> duelo con ilusiones -> el mapa.
Sin sangre: los objetivos caen con destellos de la cuchilla y una pluma.""")

V["infamous_la_historia_de_cole"] = dict(
    titulo="inFamous: la historia de Cole MacGrath",
    pub=("El villano que lo perseguía era él mismo, viniendo del futuro",
         "Un mensajero sobrevive a una explosión que arrasa su ciudad y despierta con poderes eléctricos. El hombre que lo pone a prueba esconde el secreto más grande. inFamous en un minuto.",
         "#inFamous #ColeMacGrath #PlayStation #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "El villano que lo perseguía era él mismo, venido del futuro.",
        "Cole MacGrath es un mensajero en Empire City. Un día entrega un paquete, y estalla.",
        "La explosión arrasa seis manzanas. Cole es el único que sobrevive, con poderes eléctricos.",
        "La ciudad queda en cuarentena, invadida por bandas, y culpan a Cole de la explosión.",
        "Cole decide usar sus poderes para proteger a la gente.",
        "Pero un villano, Kessler, lo pone a prueba una y otra vez.",
        "Kessler secuestra a su novia, Trish, y le obliga a elegir: salvarla a ella o a seis médicos.",
        "Cole no llega a tiempo, y Trish muere.",
        "Al final, Cole vence a Kessler, y en sus últimos segundos ve sus recuerdos.",
        "Kessler era Cole, venido de un futuro donde un monstruo destruyó el mundo.",
        "Volvió para entrenar a su yo joven a base de dolor, y que esta vez estuviera preparado.",
        "Cole entiende que todo lo que sufrió fue preparado por él mismo. Y la bestia sigue en camino.",
        "¿Tú habrías hecho lo mismo que Kessler?"),
    reparto={"cole": "Cole MacGrath, joven rapado, camiseta amarilla y chaqueta, mochila de mensajero, chispas eléctricas azules en las manos",
             "kessler": "Kessler, hombre mayor rapado con barba gris y gabardina negra, ojos con electricidad roja",
             "trish": "Trish, novia de Cole, rubia, uniforme de enfermera",
             "zeke": "Zeke, mejor amigo de Cole, gordito con gafas de sol y camisa hawaiana",
             "bestia": "la Bestia, gigante de fuego y energía en silueta"},
    sets={"ciudad": "Empire City en ruinas con humo", "explosion": "explosión gigante en el centro de la ciudad", "tejados": "tejados con cables eléctricos",
          "puente": "puente colgante de noche", "futuro": "ciudad destruida con la Bestia en el horizonte"},
    biblia="""Cadena causal: el paquete (gancho siembra) -> explosión y poderes -> cuarentena y lo culpan -> elige proteger -> Kessler lo prueba (antagonista) -> la elección y Trish (precio) -> lo vence y ve sus recuerdos -> Kessler es Cole (giro, gancho) -> la Bestia (motivo) -> el dolor era entrenamiento -> la amenaza sigue.
Sin sangre: lo de Trish se sugiere con su mano soltándose y chispas apagándose.""")

V["dishonored_la_historia_de_corvo"] = dict(
    titulo="Dishonored: la historia de Corvo",
    pub=("Lo acusaron de matar a la emperatriz que juró proteger",
         "Corvo Attano vio caer a su emperatriz y fue culpado del crimen. Escapa de prisión con ayuda de unos rebeldes que no son lo que parecen. Dishonored en un minuto.",
         "#Dishonored #Corvo #Bethesda #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Lo acusaron de matar a la emperatriz que había jurado proteger.",
        "Corvo Attano es el guardaespaldas de la emperatriz de Dunwall, una ciudad arrasada por una plaga de ratas.",
        "Unos asesinos que se teletransportan atacan a la emperatriz delante de él, y secuestran a su hija, Emily.",
        "El jefe de espías, Burrows, culpa a Corvo, y se proclama Lord Regente.",
        "Corvo escapa de prisión con ayuda de unos rebeldes leales a la emperatriz.",
        "Y una noche, una figura misteriosa, el Forastero, le marca la mano y le da poderes sobrenaturales.",
        "Con una máscara de metal, Corvo elimina uno a uno a los conspiradores.",
        "Rescata a Emily, y la lleva a la base de los rebeldes.",
        "Pero allí lo envenenan: los rebeldes solo lo usaban. Querían a Emily para gobernar a través de ella.",
        "Corvo despierta en una barca, salvado por un barquero arrepentido.",
        "Vuelve a por los traidores, y libera a Emily en un faro.",
        "Emily se convierte en emperatriz. Y Corvo sigue a su lado, como su padre en secreto.",
        "¿Tú habrías confiado en los rebeldes?"),
    reparto={"corvo": "Corvo Attano, hombre de pelo oscuro con barba corta, abrigo largo de cuero; con máscara de metal en forma de calavera con lentes, marca brillante en la mano izquierda",
             "emperatriz": "la emperatriz Jessamine, mujer elegante de pelo castaño recogido, vestido azul imperial",
             "emily": "Emily, niña de 10 años, pelo castaño, vestido blanco",
             "burrows": "Burrows, jefe de espías calvo con traje negro de cuello alto",
             "forastero": "el Forastero, joven de ojos completamente negros, chaqueta, en un vacío flotante",
             "rebeldes": "rebeldes: almirante de barba blanca, noble con chaleco"},
    sets={"dunwall": "ciudad victoriana industrial con ballenas, humo y ratas", "glorieta": "glorieta junto al agua", "carcel": "celda de prisión",
          "vacio": "el Vacío: rocas flotando en un cielo oscuro", "pub": "pub de los rebeldes junto al río", "faro": "faro en una isla de noche"},
    biblia="""Cadena causal: guardaespaldas (contexto) -> ataque y secuestro de Emily -> lo culpan (gancho) -> escapa con rebeldes -> el Forastero (poderes) -> elimina conspiradores -> rescata a Emily -> traición de los rebeldes (giro) -> lo salvan -> vuelve -> Emily emperatriz y el secreto del padre.
Sin sangre: el ataque se sugiere con humo negro de teletransporte y la corona cayendo.""")

V["halo_reach_la_historia_de_noble_seis"] = dict(
    titulo="Halo Reach: la historia del equipo Noble",
    pub=("Todos sabían que iban a perder... y aun así lucharon",
         "Seis supersoldados defienden el planeta Reach de una invasión imposible. Su misión real era otra. Halo Reach en un minuto.",
         "#HaloReach #Halo #Noble6 #Xbox #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Todos sabían que iban a perder, y aun así lucharon hasta el final.",
        "Reach es el planeta militar más importante de la humanidad.",
        "Lo defiende el equipo Noble, cinco supersoldados Spartan, y un nuevo miembro: Noble Seis.",
        "Un día detectan alienígenas en la superficie. Es solo el principio de una invasión total.",
        "El Covenant cubre el cielo con naves, y empieza a quemar el planeta.",
        "Uno a uno, los miembros de Noble caen protegiendo a los demás.",
        "Hasta que les encargan una última misión: llevar un paquete a una nave, la Pillar of Autumn.",
        "Dentro va una inteligencia artificial con información vital: Cortana.",
        "Noble Seis entrega el paquete, y la nave despega.",
        "Pero alguien tiene que quedarse para cubrir el despegue. Seis se queda solo en tierra.",
        "Lucha contra oleadas de alienígenas, hasta que su casco agrietado cae al suelo.",
        "Esa nave llegará a un anillo llamado Halo, con el Jefe Maestro a bordo. Todo empezó gracias a ellos.",
        "¿Tú te habrías quedado?"),
    reparto={"seis": "Noble Seis, Spartan con armadura gris oscuro y visor dorado, casco que nunca se quita, rodilla con desgaste",
             "carter": "Carter, líder de Noble, armadura azul",
             "kat": "Kat, Spartan con brazo robótico y armadura azul clara",
             "jorge": "Jorge, Spartan enorme con ametralladora",
             "emile": "Emile, Spartan con calavera dibujada en el visor y cuchillo curvo",
             "elite": "Élite del Covenant, alienígena alto de mandíbula partida, armadura morada"},
    sets={"reach": "campos verdes del planeta Reach con montañas", "cielo_naves": "cielo cubierto de naves alienígenas con rayos de plasma", "ciudad": "ciudad futurista en ruinas",
          "hangar": "astillero con la nave Pillar of Autumn", "cristal": "planeta vitrificado en llamas azules"},
    biblia="""Cadena causal: Reach importante -> Noble y el nuevo (contexto) -> invasión -> el planeta arde (amenaza) -> caen uno a uno (precio) -> la misión del paquete -> es Cortana (conexión) -> despega -> Seis se queda (sacrificio, gancho) -> último combate -> su legado (Halo).
Sin sangre: las caídas se cuentan con cascos en el suelo.""")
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
