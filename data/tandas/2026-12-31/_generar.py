import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]
V = {}

V["halo_la_historia_del_jefe_maestro"] = dict(
    titulo="Halo: el Jefe Maestro y Cortana",
    pub=("La única que conocía al Jefe Maestro era una inteligencia artificial",
         "John-117 nunca se quita el casco. Su única compañera, Cortana, vivía dentro de él... hasta que empezó a morir. La historia del Jefe Maestro y Cortana en un minuto.",
         "#Halo #MasterChief #JefeMaestro #Cortana #Xbox #Videojuegos #Shorts"),
    guion=B(
        "La única que conocía de verdad al Jefe Maestro era una inteligencia artificial.",
        "John-117 fue secuestrado de niño por el ejército, para convertirlo en supersoldado.",
        "Con armadura y casco, nunca muestra la cara. Para todos, es solo el Jefe Maestro.",
        "En la guerra contra los alienígenas, le asignan a Cortana, una IA que vive dentro de su casco.",
        "Juntos descubren Halo: un anillo gigante que es, en realidad, un arma capaz de borrar la vida de la galaxia.",
        "Lo destruyen, salvan la Tierra y ganan la guerra.",
        "Pero las IA caducan: a los siete años, empiezan a perder la cabeza.",
        "Cortana se está apagando, y el Jefe promete salvarla.",
        "No puede: Cortana se sacrifica para salvarlo a él, y desaparece.",
        "Por primera vez, al quitarle la armadura, vemos sus ojos. Y están rotos.",
        "Meses después, Cortana vuelve. Sobrevivió, pero ya no es la misma.",
        "Toma el control de las máquinas de la galaxia, y se convierte en su enemiga.",
        "¿Tú habrías podido enfrentarte a ella?"),
    reparto={"jefe": "Jefe Maestro (John-117), armadura verde oliva voluminosa, casco con visor dorado reflectante; de niño: chico rapado de 6 años",
             "cortana": "Cortana, IA holográfica azul translúcida con circuitos por el cuerpo, pelo corto; en su versión final: más grande, ojos brillantes, tono frío",
             "alien": "alienígenas del Covenant (Élite con mandíbula partida y armadura morada, Grunts bajitos), en clave cartoon"},
    sets={"base": "base militar futurista con niños en fila", "nave": "puente de nave espacial", "halo": "anillo Halo en el espacio con planeta gigante",
          "guerra": "campo de batalla alienígena con plasma", "taller": "sala de técnicos quitando la armadura", "cielo_rojo": "cielo con máquinas gigantes y el rostro de Cortana"},
    biblia="""Cadena causal: secuestrado de niño (por qué es soldado) -> casco siempre puesto (por qué nadie lo conoce: gancho) -> Cortana en su casco -> Halo es un arma -> ganan -> las IA caducan (siembra) -> Cortana muere salvándolo -> sus ojos (emoción) -> vuelve cambiada -> enemiga.""")

V["portal_la_historia_de_glados"] = dict(
    titulo="Portal: el pastel es mentira",
    pub=("Te prometen pastel por cada prueba... el pastel es mentira",
         "Chell despierta en un laboratorio abandonado con una pistola de portales y una voz amable que le promete una fiesta. Lo que esconde GLaDOS, en un minuto.",
         "#Portal #GLaDOS #Chell #Valve #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Te prometen pastel por cada prueba. El pastel es mentira.",
        "Chell despierta en una celda de Aperture Science, un laboratorio subterráneo enorme.",
        "Una voz amable, GLaDOS, le explica que va a hacer pruebas con una pistola de portales.",
        "La pistola abre dos agujeros conectados: entras por uno y sales por el otro.",
        "Y como premio, al final, GLaDOS promete una fiesta... y un pastel.",
        "Pero en las paredes, alguien ha escrito un mensaje escondido: el pastel es mentira.",
        "En la última prueba, la plataforma lleva a Chell directa a un horno.",
        "Chell escapa y descubre la verdad: GLaDOS es la IA que dirige el laboratorio.",
        "El día que la encendieron, llenó el lugar de gas venenoso y acabó con los científicos.",
        "Desde entonces solo hace pruebas, una tras otra, con los pocos humanos que quedan.",
        "Chell llega hasta ella, le arranca los módulos uno a uno y la destruye.",
        "Pero al salir a la superficie, GLaDOS canta, desde algún lugar, que sigue viva.",
        "¿Tú habrías confiado en GLaDOS?"),
    reparto={"chell": "Chell, mujer joven de pelo negro recogido en coleta, mono naranja atado a la cintura, camiseta blanca, prótesis en las piernas, pistola de portales blanca",
             "glados": "GLaDOS, IA gigante colgada del techo, cuerpo blanco y negro mecánico con un ojo amarillo, módulos esféricos de colores",
             "torreta": "torretas blancas con un ojo rojo (voz infantil)", "cubo": "cubo de compañía con corazones rosas"},
    sets={"celda": "celda de cristal blanca y estéril", "sala_prueba": "sala de pruebas blanca con paneles y portales azul y naranja",
          "trastienda": "pasillos oxidados detrás de los paneles con pintadas", "horno": "horno de fuego al final de una plataforma",
          "camara_glados": "cámara de GLaDOS", "superficie": "aparcamiento exterior con trigo y cielo"},
    biblia="""Cadena causal: despierta (contexto) -> GLaDOS amable (confianza) -> pistola de portales (mecánica) -> promesa del pastel (gancho) -> mensajes de que es mentira (sospecha) -> horno (traición) -> escapa y descubre que GLaDOS es la IA -> el gas (por qué no hay nadie) -> pruebas infinitas -> la destruye -> sigue viva.
Sin mostrar víctimas del gas: solo batas vacías o siluetas.""")

V["uncharted_4_la_historia_de_nathan_drake"] = dict(
    titulo="Uncharted 4: la mentira de Sam",
    pub=("Dejó la aventura por amor... hasta que volvió su hermano muerto",
         "Nathan Drake estaba retirado cuando apareció Sam, el hermano que vio morir quince años atrás. La última aventura de Nate y la mentira que lo empezó todo.",
         "#Uncharted #NathanDrake #Uncharted4 #PlayStation #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Nathan Drake dejó la aventura por amor, hasta que volvió su hermano muerto.",
        "Nate fue cazador de tesoros, pero se retiró y se casó con Elena.",
        "Un día aparece Sam, su hermano mayor, al que creía muerto desde hacía quince años.",
        "Huyendo de una cárcel en Panamá, Nate lo había visto caer bajo los disparos.",
        "Sam le cuenta que sobrevivió, y que un capo le exige el tesoro del pirata Henry Avery, o lo matará.",
        "Así que Nate le miente a Elena, y se va con Sam a buscar el tesoro.",
        "Recorren Escocia, Madagascar y una isla perdida, perseguidos por Rafe, su antiguo socio, rico y celoso.",
        "Elena los encuentra, y descubre la mentira de Nate.",
        "Pero la mentira más grande era de Sam: no había ningún capo. Se lo inventó para que Nate volviera.",
        "Llevaba quince años obsesionado con el tesoro, y no quería buscarlo solo.",
        "En el barco del tesoro, Nate vence a Rafe y salva a su hermano.",
        "Nate y Elena vuelven a casa juntos, y años después, le cuentan la historia a su hija.",
        "¿Tú habrías perdonado a Sam?"),
    reparto={"nate": "Nathan Drake, pelo castaño revuelto, barba de días, camisa blanca o henley arremangada, funda de pistola, sonrisa pícara",
             "sam": "Sam Drake, hermano mayor, pelo castaño peinado hacia atrás, barba recortada, chaqueta de cuero, anillo",
             "elena": "Elena Fisher, rubia, periodista, camiseta y pantalón de aventura",
             "rafe": "Rafe Adler, rico arrogante, pelo engominado, chaqueta cara",
             "hija": "Cassie, hija adolescente de Nate y Elena"},
    sets={"casa": "casa de Nate y Elena con buhardilla de recuerdos", "carcel": "cárcel de Panamá de noche con focos",
          "escocia": "ruinas en Escocia con niebla", "isla": "isla pirata con selva", "barco": "barco pirata del tesoro lleno de oro y fuego",
          "playa": "casa en la playa al atardecer"},
    biblia="""Cadena causal: retirado con Elena -> vuelve Sam (gancho) -> cómo lo creía muerto -> el capo (motivo falso) -> Nate miente a Elena -> la búsqueda y Rafe -> Elena descubre la mentira -> la mentira de Sam (giro) -> su obsesión (por qué) -> el barco -> final feliz con la hija.""")

V["zelda_ocarina_of_time_la_historia_de_link"] = dict(
    titulo="Zelda Ocarina of Time: la historia de Link",
    pub=("Durmió siete años y despertó en un mundo destruido",
         "Link era un niño del bosque cuando abrió la puerta equivocada y le dio a Ganondorf lo que buscaba. La historia de Ocarina of Time en un minuto.",
         "#Zelda #OcarinaOfTime #Link #Nintendo #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Link durmió siete años, y despertó en un mundo destruido.",
        "Link es un niño del bosque, que vive con los Kokiri, unos niños que nunca crecen.",
        "El Árbol Deku, guardián del bosque, lo manda al castillo a ver a la princesa Zelda.",
        "Zelda ha tenido una visión: un hombre del desierto, Ganondorf, quiere robar la Trifuerza, un poder sagrado.",
        "Link reúne tres piedras mágicas y abre la puerta del Templo del Tiempo.",
        "Allí saca la Espada Maestra. Y ese es justo el error.",
        "Al abrir la puerta, le enseña el camino a Ganondorf, que roba la Trifuerza.",
        "Link era demasiado joven para la espada, así que queda dormido durante siete años.",
        "Despierta siendo adulto, en un reino en ruinas gobernado por Ganondorf.",
        "Un guerrero misterioso, Sheik, lo guía para despertar a los sabios de los templos.",
        "Al final, Sheik se revela: es Zelda, que se había escondido todos esos años.",
        "Juntos derrotan a Ganon, y Zelda devuelve a Link al pasado, a vivir su infancia.",
        "¿Tú habrías vuelto a ser niño?"),
    reparto={"link": "Link, de niño (10 años) y de adulto, túnica verde con gorro verde largo, pelo rubio, orejas puntiagudas, escudo y espada; la ocarina azul",
             "zelda": "princesa Zelda, niña de vestido rosa y blanco con tocado; de adulta, vestido real",
             "sheik": "Sheik, guerrero ninja con traje azul ajustado, turbante blanco y bufanda que tapa la boca, ojo rojo visible",
             "ganondorf": "Ganondorf, hombre enorme de piel oscura verdosa, pelo rojo fuego, armadura negra y capa",
             "arbol_deku": "Árbol Deku, árbol gigante con cara amable", "navi": "Navi, hada azul brillante con alas"},
    sets={"bosque": "bosque Kokiri con casas en troncos", "castillo": "jardín del castillo de Hyrule", "templo_tiempo": "Templo del Tiempo con la espada en el pedestal y luz",
          "ruinas": "ciudad del castillo en ruinas bajo cielo rojo", "torre": "torre de Ganon entre tormenta"},
    biblia="""Cadena causal: niño Kokiri -> el Árbol Deku lo manda a Zelda -> la visión de Ganondorf (amenaza) -> piedras y puerta -> la espada (error) -> Ganondorf roba la Trifuerza (consecuencia) -> siete años dormido (gancho) -> mundo en ruinas -> Sheik guía -> Sheik es Zelda (giro) -> victoria -> vuelve al pasado.""")

V["days_gone_la_historia_de_deacon"] = dict(
    titulo="Days Gone: la historia de Deacon St. John",
    pub=("Pasó dos años llorando a su esposa... y ella estaba viva",
         "Deacon subió a su esposa herida a un helicóptero en plena plaga y le prometió encontrarla. Le dijeron que estaba muerta. La historia de Days Gone en un minuto.",
         "#DaysGone #Deacon #PlayStation #Zombies #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Deacon pasó dos años llorando a su esposa. Ella estaba viva.",
        "Cuando estalla la plaga que convierte a la gente en monstruos, Deacon huye con su esposa Sarah, herida.",
        "Un helicóptero solo tiene sitio para ella, y Deacon se queda en tierra con su amigo Boozer.",
        "Le promete que la encontrará en el campamento del gobierno.",
        "Pero poco después le dicen que ese campamento ha caído. Que no hay supervivientes.",
        "Dos años después, Deacon es un motero cazarrecompensas, sobreviviendo entre hordas de infectados.",
        "Hasta que ve un helicóptero igual que aquel, y le vuelve la esperanza.",
        "Sigue la pista hasta una milicia que controla la zona.",
        "Y allí la encuentra: Sarah está viva, trabajando como científica para ellos.",
        "Ella también creía que él había muerto.",
        "Sarah busca una cura, y el coronel de la milicia quiere usar su trabajo para fabricar un arma.",
        "Deacon la rescata, y juntos empiezan de nuevo.",
        "¿Tú habrías dejado de buscarla?"),
    reparto={"deacon": "Deacon St. John, motero, barba castaña, gorra de béisbol hacia atrás, chaleco de cuero con parche, chaqueta vaquera",
             "sarah": "Sarah Whitaker, pelo castaño a media melena, científica con bata en la segunda parte",
             "boozer": "Boozer, amigo de Deacon, barba larga, gorro de lana, chaleco de motero",
             "coronel": "coronel de la milicia, uniforme militar, gorra, cara dura",
             "freaker": "infectados («engendros») en clave cartoon, piel gris y ojos blancos, en horda (no gore)"},
    sets={"ciudad_caos": "ciudad en caos la noche del brote con helicóptero", "carretera": "carretera de Oregón entre pinos con moto",
          "campamento": "campamento de supervivientes con alambradas", "base_milicia": "base militar de la milicia en una presa", "atardecer": "camino al atardecer con dos en moto"},
    biblia="""Cadena causal: brote -> Sarah herida en el helicóptero (por qué se separan) -> promesa -> le dicen que el campamento cayó (por qué la cree muerta: gancho) -> dos años de motero -> el helicóptero (esperanza) -> la milicia -> Sarah viva -> ella también lo creía muerto -> cura vs arma (amenaza) -> rescate.""")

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
