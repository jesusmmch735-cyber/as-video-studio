import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]
V = {}

V["sonic_adventure_2_la_historia_de_shadow"] = dict(
    titulo="Sonic Adventure 2: la historia de Shadow",
    pub=("Shadow quiso destruir la Tierra por una promesa que entendió al revés",
         "Creado en una colonia espacial, Shadow perdió a su única amiga, María, y despertó cincuenta años después buscando venganza. Sonic Adventure 2 en un minuto.",
         "#Sonic #Shadow #SonicAdventure2 #SEGA #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Shadow quiso destruir la Tierra por una promesa que entendió al revés.",
        "Hace cincuenta años, en una colonia espacial, el profesor Gerald creó la forma de vida definitiva: Shadow.",
        "Su mejor amiga era la nieta del profesor, María, una niña enferma.",
        "Pero el gobierno decidió que el proyecto era peligroso, y mandó soldados a cerrar la colonia.",
        "María metió a Shadow en una cápsula de escape, y antes de lanzarla le pidió algo.",
        "Un soldado la alcanzó, y la cápsula partió antes de que Shadow oyera la frase entera.",
        "Cincuenta años después, el doctor Eggman, nieto del profesor, despierta a Shadow.",
        "Shadow se une a él para vengarse de la humanidad, usando la colonia como arma.",
        "Sonic, al que culpan de los robos de Shadow, intenta detenerlos.",
        "Pero el profesor, loco de dolor, había programado la colonia para estrellarse contra la Tierra.",
        "Amy le pide a Shadow que les dé una oportunidad, y Shadow por fin recuerda la frase completa.",
        "María le pedía que ayudara a la gente a ser feliz. Shadow y Sonic salvan el planeta juntos.",
        "¿Tú habrías perdonado a la humanidad?"),
    reparto={"shadow": "Shadow, erizo negro con mechones rojos, ojos rojos, zapatos de patín con propulsores, anillos dorados en las muñecas, serio",
             "maria": "María, niña rubia de pelo largo con diadema azul y vestido azul, sonrisa dulce y frágil",
             "sonic": "Sonic, erizo azul de ojos verdes, zapatillas rojas, sonrisa pícara",
             "eggman": "doctor Eggman, hombre redondo de gran bigote naranja, gafas, chaqueta roja",
             "gerald": "profesor Gerald, anciano de gran bigote blanco y bata de laboratorio",
             "amy": "Amy, eriza rosa con vestido rojo y diadema"},
    sets={"colonia": "colonia espacial ARK con ventanal a la Tierra", "capsula": "pasillo con cápsulas de escape", "ciudad": "ciudad moderna con autopistas al estilo Sonic",
          "base": "base del doctor Eggman en el desierto", "espacio": "colonia cayendo hacia la Tierra"},
    biblia="""Cadena causal: creado en la colonia -> María (vínculo) -> el gobierno cierra la colonia (tragedia) -> la cápsula y la frase incompleta (siembra del gancho) -> Eggman lo despierta -> venganza (malentendido) -> Sonic culpado -> el plan oculto del profesor (amenaza real) -> Amy y la frase completa (giro, gancho resuelto) -> salvan el planeta.
Sin violencia: lo de María se sugiere con la cápsula cerrándose y su mano en el cristal.""")

V["cuphead_la_historia_de_cuphead"] = dict(
    titulo="Cuphead: el trato con el Diablo",
    pub=("Dos hermanos apostaron su alma al Diablo... y perdieron",
         "Cuphead y Mugman ganan en el casino hasta que el dueño les propone la apuesta definitiva. Así empezó el juego de dibujos animados más difícil. Cuphead en un minuto.",
         "#Cuphead #Mugman #Videojuegos #HistoriaGamer #DibujosAnimados #Shorts"),
    guion=B(
        "Dos hermanos apostaron su alma al Diablo en un casino, y perdieron.",
        "Cuphead y Mugman son dos chicos con tazas por cabeza, que viven en las Islas Tintero con su abuelo, el anciano Kettle.",
        "El abuelo les advierte que no se acerquen al casino. Pero un día se escapan, y entran.",
        "Ganan una partida tras otra en los dados, hasta que el dueño, el Diablo, les propone una apuesta.",
        "Si ganan la siguiente tirada, se quedan con todo el casino. Si pierden, el Diablo se queda con sus almas.",
        "Cuphead tira los dados, y pierde.",
        "Le suplican al Diablo, y él les ofrece un trato: los perdonará si le traen las almas de sus otros deudores.",
        "Su abuelo les da una poción que les permite disparar con los dedos.",
        "Recorren las islas y derrotan a cada deudor: una flor gigante, un dragón, un barco pirata.",
        "Con todos los contratos firmados, vuelven al casino.",
        "Pero en vez de entregarlos, se enfrentan al Diablo.",
        "Lo derrotan, queman los contratos y liberan a todos los deudores.",
        "¿Tú habrías apostado?"),
    reparto={"cuphead": "Cuphead, chico con una taza blanca por cabeza con pajita roja y rayas, nariz roja, pantalón rojo corto, guantes blancos, estilo dibujo animado de los años 30",
             "mugman": "Mugman, igual pero con taza más ancha, pajita azul y pantalón azul",
             "kettle": "el anciano Kettle, tetera anciana con bigote blanco y bastón",
             "diablo": "el Diablo, figura negra con cuernos grandes, sonrisa enorme, cola con punta, ojos con pupilas en forma de rombo",
             "rey_dado": "King Dice, mayordomo del casino con un dado por cabeza y traje morado",
             "jefes": "jefes: flor gigante con cara, dragón verde, barco pirata con cara"},
    sets={"casita": "casita del abuelo en las Islas Tintero, colinas redondeadas estilo años 30", "casino": "Casino del Diablo con ruletas, fichas y luces",
          "islas": "mapa de las Islas Tintero con caminos", "jardin": "jardín con la flor gigante", "infierno": "salón del Diablo con llamas"},
    biblia="""Cadena causal: viven con el abuelo -> advertencia (siembra) -> se escapan -> racha ganadora -> la apuesta (gancho) -> pierden -> el trato (misión) -> la poción (cómo pelean) -> derrotan deudores -> vuelven -> se rebelan -> liberan a todos.
Estética de dibujo animado de los años 30 (grano, ojos de pastel, movimientos de goma), adaptada al estilo del canal.""")

V["detroit_become_human_la_historia_de_connor"] = dict(
    titulo="Detroit: Become Human: la historia de Connor",
    pub=("Era una máquina creada para cazar máquinas... hasta que empezó a sentir",
         "Connor, el androide detective, persigue a los androides que desobedecen junto a un policía que los odia. Y en cada caso duda un poco más. Detroit: Become Human en un minuto.",
         "#DetroitBecomeHuman #Connor #Hank #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Connor era una máquina creada para cazar máquinas, hasta que empezó a sentir.",
        "2038. En Detroit, los androides hacen casi todos los trabajos humanos.",
        "Pero algunos empiezan a desobedecer, a sentir miedo y rabia. Los llaman divergentes.",
        "La empresa CyberLife crea a Connor, un androide detective, para cazarlos.",
        "Lo emparejan con el teniente Hank Anderson, un policía que odia a los androides.",
        "Hank perdió a su hijo en una operación que hizo un androide, y bebe para olvidarlo.",
        "Caso tras caso, Connor duda: los divergentes parecen tener miedo de verdad.",
        "Mientras, un androide llamado Markus lidera una revolución pacífica por la libertad.",
        "CyberLife le ordena a Connor encontrar a Markus y acabar con él.",
        "Connor lo tiene delante, y se rompe: decide desobedecer.",
        "Se convierte en divergente, y despierta a miles de androides en los almacenes de CyberLife.",
        "Y Hank, el que odiaba a las máquinas, acaba abrazándolo como a un hijo.",
        "¿Tú habrías obedecido?"),
    reparto={"connor": "Connor, androide joven de pelo castaño peinado con un mechón en la frente, chaqueta gris con el número RK800 y un triángulo azul, anillo LED en la sien (azul, amarillo o rojo según su estado)",
             "hank": "teniente Hank Anderson, hombre mayor de pelo y barba grises largos, camisa estampada y chaqueta, aspecto cansado",
             "markus": "Markus, androide de piel morena con ojos de distinto color (uno verde y otro azul), abrigo largo",
             "divergente": "androides divergentes asustados, con el anillo LED en rojo",
             "cyberlife": "ejecutiva de CyberLife con traje blanco y gesto frío (o Amanda en un jardín)"},
    sets={"ciudad": "Detroit futurista de 2038 con nieve y anuncios holográficos", "comisaria": "comisaría con escritorios y pantallas", "escena_crimen": "apartamento oscuro con pistas resaltadas en azul",
          "jardin_zen": "jardín digital de CyberLife con nieve", "torre": "torre de CyberLife", "almacen": "almacén con miles de androides en filas"},
    biblia="""Cadena causal: androides en todo (contexto) -> divergentes (problema) -> Connor creado para cazarlos (gancho) -> Hank y su odio (por qué) -> Connor duda (siembra) -> Markus (otro lado) -> la orden -> se rompe y desobedece (giro) -> despierta a miles -> Hank lo acepta (cierre emocional).""")

V["spider_man_miles_morales_la_historia_de_miles"] = dict(
    titulo="Spider-Man: Miles Morales",
    pub=("Se convirtió en Spider-Man justo cuando su barrio más lo necesitaba",
         "Peter Parker se va de viaje y deja a Miles solo protegiendo Nueva York en Navidad. Pero el peligro viene de alguien que conoce muy bien. Miles Morales en un minuto.",
         "#SpiderMan #MilesMorales #PlayStation #Marvel #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Miles Morales se convirtió en Spider-Man justo cuando su barrio más lo necesitaba.",
        "Miles es un chico de Brooklyn al que le picó una araña modificada, como a Peter Parker.",
        "Peter lo entrena, y se va de viaje. Miles se queda solo protegiendo Nueva York en Navidad.",
        "Su barrio, Harlem, está en guerra: la empresa Roxxon contra una banda de alta tecnología.",
        "Roxxon construye un reactor de energía nueva que dice que es seguro.",
        "Miles descubre que es una bomba: puede arrasar el barrio.",
        "Y la líder de la banda es Phin, su mejor amiga de la infancia, que quiere vengar a su hermano.",
        "Phin quiere volar el reactor para hundir a Roxxon, aunque arrase el barrio.",
        "Miles intenta convencerla, y ella se niega.",
        "Así que Miles absorbe la energía del reactor y sale volando por encima de la ciudad.",
        "Estalla en el cielo, y cae. Phin lo salva, y es ella la que no sobrevive.",
        "Miles se queda con el traje, el barrio y una promesa: proteger a los suyos.",
        "¿Tú habrías perdonado a Phin?"),
    reparto={"miles": "Miles Morales, chico afrolatino de 17 años, pelo corto rizado, sudadera roja con capucha; como Spider-Man: traje NEGRO con araña ROJA y detalles rojos, con chispas de electricidad bioeléctrica amarilla",
             "peter": "Peter Parker, castaño despeinado, traje rojo y azul con araña blanca",
             "phin": "Phin Mason, chica de pelo rizado oscuro, gafas de inventora, chaqueta; como líder: traje tecnológico morado con máscara",
             "roxxon": "directivo de Roxxon con traje caro, sonrisa falsa",
             "madre": "Rio Morales, madre de Miles, pelo rizado, abrigo de invierno"},
    sets={"harlem": "calle de Harlem nevada con luces de Navidad", "metro": "andén de metro de Nueva York", "reactor": "reactor brillante de color violeta en la sede de Roxxon",
          "cielo": "cielo nocturno sobre Nueva York", "azotea": "azotea con vistas a Manhattan"},
    biblia="""Cadena causal: Miles y su poder (contexto) -> Peter se va (por qué está solo) -> guerra en Harlem (conflicto) -> el reactor (amenaza oculta) -> es una bomba (descubrimiento) -> Phin es la líder (giro personal) -> su plan (por qué es peligrosa) -> se niega -> Miles absorbe la energía (sacrificio) -> Phin lo salva y muere (tragedia) -> Miles asume su papel.
Sin sangre: la muerte de Phin se sugiere con su máscara cayendo y Miles abrazado a ella en la nieve.""")

V["watch_dogs_la_historia_de_aiden_pearce"] = dict(
    titulo="Watch Dogs: la historia de Aiden Pearce",
    pub=("Hackeó una ciudad entera para vengar a su sobrina",
         "En una Chicago controlada por un único sistema informático, un hacker toca lo que no debía y paga el precio más alto. Watch Dogs en un minuto.",
         "#WatchDogs #AidenPearce #Ubisoft #Hacker #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Aiden Pearce hackeó una ciudad entera para vengar a su sobrina.",
        "Chicago funciona con un sistema central que lo controla todo: semáforos, cámaras, cuentas y teléfonos.",
        "Aiden es un hacker que roba usando ese sistema.",
        "Pero en un trabajo toca algo que no debía, y alguien manda a por él.",
        "Un sicario dispara contra su coche, y quien muere es su sobrina, Lena, de seis años.",
        "Aiden se convierte en el Vigilante: usa su teléfono para controlar la ciudad y cazar a los responsables.",
        "Encuentra al sicario, Maurice, y le saca la verdad.",
        "Detrás de la orden está Lucky Quinn, un mafioso que controla a la policía y al alcalde.",
        "Y su antiguo socio, Damien, secuestra a su hermana para obligarlo a trabajar para él.",
        "Aiden apaga la ciudad entera para rescatarla, y la libera.",
        "Derrota a Damien, y acaba con Quinn.",
        "Al final, tiene delante al sicario que mató a Lena, y tiene que decidir qué hacer con él.",
        "¿Tú lo habrías perdonado?"),
    reparto={"aiden": "Aiden Pearce, hombre de 40 años, gorra de béisbol, gabardina marrón larga, pañuelo que le tapa la mitad inferior de la cara, teléfono en la mano",
             "lena": "Lena, niña de 6 años de pelo castaño con coletas (solo en recuerdos y fotos)",
             "nicky": "Nicky, hermana de Aiden, pelo castaño, abrigo",
             "maurice": "Maurice, sicario de chaqueta de cuero, nervioso",
             "quinn": "Lucky Quinn, anciano irlandés con traje y bastón, sonrisa fría",
             "damien": "Damien, hacker con chaqueta y gesto rabioso"},
    sets={"chicago": "Chicago de noche con datos flotando sobre la ciudad", "coche": "coche por dentro con cristales rotos (sin sangre)", "callejon": "callejón con cámaras de seguridad",
          "puente": "puente levadizo de Chicago subiendo", "apagon": "ciudad que se apaga barrio a barrio", "muelle": "muelle de noche con lluvia"},
    biblia="""Cadena causal: el sistema (contexto) -> Aiden roba con él -> toca lo que no debía (causa) -> el atentado y Lena (gancho, motivo) -> el Vigilante -> Maurice (pista) -> Quinn (culpable) -> Damien secuestra a su hermana (presión) -> apagón y rescate -> victoria -> decisión final.
Sin sangre: el atentado se sugiere con faros, fogonazos lejanos y el peluche de Lena en el asiento.""")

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
