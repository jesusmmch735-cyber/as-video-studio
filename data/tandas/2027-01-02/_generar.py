import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]
V = {}

V["silent_hill_2_la_historia_de_james"] = dict(
    titulo="Silent Hill 2: la carta de Mary",
    pub=("Recibió una carta de su esposa muerta",
         "James Sunderland viaja a un pueblo cubierto de niebla porque su esposa, muerta hace tres años, le escribió. Lo que encuentra allí es la verdad que él mismo enterró. Silent Hill 2 en un minuto.",
         "#SilentHill2 #SilentHill #Konami #Terror #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "James Sunderland recibió una carta de su esposa muerta.",
        "Mary murió de una enfermedad hace tres años. Pero la carta dice: te espero en nuestro lugar especial, en Silent Hill.",
        "James viaja al pueblo y lo encuentra vacío, cubierto de niebla.",
        "Y lleno de criaturas deformes que salen de la niebla.",
        "Lo persigue un monstruo enorme con un casco de pirámide, que no lo deja en paz.",
        "Conoce a María, una mujer idéntica a Mary, pero distinta: atrevida y coqueta.",
        "Y María muere una y otra vez delante de él, y vuelve a aparecer.",
        "En un hotel junto al lago, James encuentra una cinta de vídeo de su último viaje con Mary.",
        "Y ve la verdad: Mary no murió de la enfermedad. Fue James quien acabó con su vida.",
        "Ella sufría, él estaba agotado, y no pudo soportarlo más.",
        "El pueblo, la niebla y los monstruos son su culpa hecha carne. Silent Hill lo llamó para castigarlo.",
        "Al final, James lee la última carta de Mary: ella lo perdonaba.",
        "¿Tú te habrías perdonado?"),
    reparto={"james": "James Sunderland, hombre de 30 años, pelo rubio oscuro corto, chaqueta militar verde oliva, camisa blanca, cara cansada",
             "mary": "Mary, esposa de James, pelo castaño corto, vestido sencillo; enferma en la cama del hospital en el recuerdo (pálida, sin heridas)",
             "maria": "María, idéntica a Mary pero con pelo rubio con mechas, top rosa y falda corta, tatuaje de mariposa, actitud coqueta",
             "piramide": "monstruo enorme con un casco triangular de metal oxidado y una espada gigante (cartoon, sin gore)",
             "criatura": "criaturas deformes sin cara envueltas en piel tirante, en clave cartoon"},
    sets={"coche": "coche aparcado en un mirador sobre el lago con niebla", "pueblo_niebla": "calle de Silent Hill vacía cubierta de niebla espesa",
          "apartamentos": "pasillo de apartamentos oxidado y oscuro", "hotel": "habitación de hotel junto al lago con televisor antiguo",
          "hospital": "habitación de hospital con luz blanca", "lago": "muelle del lago Toluca al amanecer"},
    biblia="""Cadena causal: carta de la esposa muerta (gancho) -> ella murió hace tres años -> viaja al pueblo -> niebla y monstruos (amenaza) -> Cabeza de Pirámide (castigo) -> María (espejo de lo que él deseaba) -> muere una y otra vez (castigo) -> la cinta -> la verdad (giro) -> motivo -> el pueblo es su culpa -> la carta del perdón.
Sin mostrar el acto: la verdad se cuenta con la cinta en la TV, la almohada en primer plano sin nadie y la cara de James.""")

V["shadow_of_the_colossus_la_historia_de_wander"] = dict(
    titulo="Shadow of the Colossus: la historia de Wander",
    pub=("Mató a dieciséis gigantes para salvar a una chica... y se convirtió en el monstruo",
         "Wander llevó el cuerpo de Mono a una tierra prohibida porque una voz le prometió devolverle la vida. El precio eran dieciséis colosos. Shadow of the Colossus en un minuto.",
         "#ShadowOfTheColossus #Wander #PlayStation #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Wander mató a dieciséis gigantes para salvar a una chica, y se volvió el monstruo.",
        "Wander llega a una tierra prohibida a caballo, con el cuerpo de una joven, Mono.",
        "En un templo, una voz misteriosa, Dormin, le hace una promesa: puede devolverle la vida.",
        "El precio: matar a los dieciséis colosos, gigantes de piedra que viven en esas tierras.",
        "Wander solo tiene una espada, un arco y su caballo, Agro.",
        "Escala a cada coloso como una montaña, y le clava la espada en su punto débil.",
        "Pero cada coloso que cae suelta unas sombras negras que se le meten en el cuerpo.",
        "Con cada victoria, Wander está más pálido y con la mirada más vacía.",
        "Camino del último, pierde a Agro, que cae a un abismo para salvarlo.",
        "Cuando cae el último coloso, llegan unos guerreros: su pueblo, que lo venía siguiendo.",
        "Y descubren la verdad: los colosos encerraban a Dormin, un demonio. Wander lo ha liberado.",
        "Dormin se apodera del cuerpo de Wander. Lo encierran para siempre. Y Mono despierta.",
        "¿Tú habrías pagado ese precio?"),
    reparto={"wander": "Wander, joven delgado de pelo castaño revuelto, túnica marrón clara con pantalón, espada que refleja la luz; se va oscureciendo (piel gris, ojeras, pelo más negro, pequeños cuernos al final)",
             "mono": "Mono, joven de pelo negro corto, vestido blanco largo, dormida sobre el altar",
             "agro": "Agro, yegua negra de crin larga, leal",
             "dormin": "Dormin, voz de luz desde el techo del templo; al final, una sombra gigante con cuernos",
             "emon": "Lord Emon, chamán con máscara y túnica, con guerreros detrás",
             "coloso": "colosos gigantes de piedra cubiertos de pelo, con runas que brillan en sus puntos débiles"},
    sets={"puente": "puente de piedra interminable hacia la tierra prohibida", "templo": "templo enorme con altar y rayo de luz cenital",
          "llanura": "llanura verde inmensa con niebla", "desierto": "desierto con un coloso gigante", "abismo": "puente roto sobre un abismo",
          "templo_final": "templo con estanque y sombras"},
    biblia="""Cadena causal: Mono muerta, trato con Dormin (motivo) -> el precio de los colosos -> pocos medios -> los derrota -> sombras que entran en él (siembra) -> se oscurece -> pierde a Agro (precio emocional) -> su pueblo llega -> los colosos encerraban a Dormin (giro) -> posesión y encierro -> Mono despierta.
Sin sangre: los colosos caen como piedra y polvo, de las heridas salen sombras negras.""")

V["life_is_strange_la_historia_de_max"] = dict(
    titulo="Life is Strange: la elección de Max",
    pub=("Podía rebobinar el tiempo... y aun así tuvo que elegir",
         "Max Caulfield descubre que puede volver atrás en el tiempo y salva a su mejor amiga. Pero cada cambio tiene un precio. La elección más difícil de Life is Strange en un minuto.",
         "#LifeIsStrange #MaxCaulfield #ChloePrice #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Max podía rebobinar el tiempo, y aun así tuvo que elegir entre su mejor amiga y su pueblo.",
        "Max Caulfield vuelve a su pueblo, Arcadia Bay, para estudiar fotografía.",
        "En el baño del instituto, ve cómo un chico le dispara a una chica.",
        "Max levanta la mano, y el tiempo retrocede. Puede salvarla.",
        "La chica es Chloe, su mejor amiga de la infancia, a la que no veía desde hacía cinco años.",
        "Juntas investigan la desaparición de Rachel, la amiga de Chloe.",
        "Y descubren que el profesor de fotografía de Max secuestraba a sus alumnas.",
        "Pero cada vez que Max cambia el tiempo, algo se rompe: nieve en verano, eclipses, y una visión de un tornado.",
        "El tornado llega de verdad, y va a arrasar Arcadia Bay.",
        "Max entiende por qué: Chloe tenía que morir aquel día en el baño. Salvarla desató la tormenta.",
        "Solo hay una forma de pararlo: volver a aquel momento, y dejar que Chloe muera.",
        "O quedarse con Chloe, y dejar que el tornado destruya el pueblo.",
        "¿Tú qué habrías elegido?"),
    reparto={"max": "Max Caulfield, chica de 18 años, pelo castaño a la altura del hombro, pecas, camiseta con dibujo, chaqueta gris con capucha, cámara instantánea",
             "chloe": "Chloe Price, pelo corto azul, gorro negro, chaqueta, tatuajes en el brazo, actitud rebelde, sonrisa pícara",
             "rachel": "Rachel Amber, rubia, sonrisa, pendiente de pluma (solo en carteles de desaparecida)",
             "jefferson": "profesor Jefferson, gafas de pasta, barba de días, chaqueta elegante, sonrisa falsa",
             "nathan": "Nathan, chico rico con chaqueta roja, pistola temblorosa"},
    sets={"aula": "aula de fotografía con fotos en la pared", "bano": "baño del instituto con azulejos y una mariposa azul",
          "faro": "faro en el acantilado frente al mar", "pueblo": "pueblo costero de Arcadia Bay", "tormenta": "tornado gigante sobre el pueblo visto desde el faro",
          "camion": "camioneta de Chloe por dentro"},
    biblia="""Cadena causal: vuelve al pueblo -> ve el disparo -> rebobina y la salva (poder) -> es Chloe (vínculo) -> investigan a Rachel -> el profesor (amenaza resuelta) -> los cambios rompen el mundo (siembra) -> el tornado -> salvar a Chloe lo desató (giro) -> el dilema (gancho resuelto) -> pregunta.
El disparo del baño solo sugerido (fogonazo y fundido justo antes; Max alza la mano y todo retrocede).""")

V["final_fantasy_vii_la_historia_de_cloud"] = dict(
    titulo="Final Fantasy VII: la historia de Cloud",
    pub=("Cloud vivía recuerdos que no eran suyos",
         "El mercenario más famoso de los videojuegos decía ser un héroe de élite. Pero su historia escondía otra persona. Cloud, Aerith y Sefirot en un minuto.",
         "#FinalFantasyVII #FF7 #Cloud #Aerith #Sephiroth #Videojuegos #Shorts"),
    guion=B(
        "Cloud Strife vivía recuerdos que no eran suyos.",
        "Cloud es un mercenario que dice haber sido de Soldado, la élite del ejército de la empresa Shinra.",
        "Se une a Avalancha, que lucha contra Shinra porque le está robando la energía al planeta.",
        "Conoce a Aerith, una florista que es la última de un pueblo antiguo, los Cetra.",
        "Y reaparece Sefirot, el mayor héroe de Soldado, que años atrás quemó el pueblo natal de Cloud.",
        "Sefirot descubrió que lo crearon en un laboratorio con células de un ser alienígena, y enloqueció.",
        "Ahora quiere herir al planeta con un meteorito, para convertirse en un dios.",
        "En un templo antiguo, Aerith reza para invocar la magia que puede salvar el planeta.",
        "Y Sefirot baja del cielo y la atraviesa con su espada, delante de Cloud.",
        "Después, Cloud descubre la verdad: nunca fue de Soldado. Esos recuerdos eran de su amigo Zack.",
        "Con la ayuda de su amiga Tifa, recupera quién es de verdad.",
        "Y derrota a Sefirot, mientras la oración de Aerith detiene el meteorito.",
        "¿Tú sabías que Cloud nunca fue de Soldado?"),
    reparto={"cloud": "Cloud Strife, joven rubio con pelo en puntas exageradas, ojos azules brillantes, uniforme morado oscuro sin mangas con hombrera, espada gigante a la espalda",
             "aerith": "Aerith, pelo castaño trenzado con lazo rosa, vestido rosa largo con chaqueta roja corta, cesta de flores, sonrisa dulce",
             "sefirot": "Sefirot, hombre alto de pelo plateado larguísimo, abrigo negro largo, espada katana larguísima, ojos verdes de serpiente, un ala negra",
             "tifa": "Tifa, pelo negro largo, camiseta blanca de tirantes, falda negra, guantes de pelea",
             "zack": "Zack, pelo negro en puntas, sonrisa, uniforme de Soldado y la misma espada gigante (en recuerdos)",
             "barret": "Barret, hombretón con brazo-ametralladora, chaleco, líder de Avalancha"},
    sets={"midgar": "ciudad industrial de Midgar con reactores verdes de noche", "iglesia": "iglesia en ruinas con flores amarillas",
          "nibelheim": "pueblo de montaña en llamas", "laboratorio": "laboratorio con tubos verdes", "templo": "Ciudad Olvidada, templo de cristal azul con un altar en el agua",
          "meteorito": "cielo rojo con un meteorito gigante sobre la ciudad"},
    biblia="""Cadena causal: Cloud dice ser de Soldado (gancho, siembra) -> Avalancha y su causa -> Aerith (la última Cetra: por qué importa) -> Sefirot y Nibelheim (pasado) -> su origen (por qué enloqueció) -> meteorito (amenaza) -> la oración de Aerith (esperanza) -> su muerte (pérdida) -> la verdad de Cloud (giro) -> Tifa -> victoria y la oración funciona.
Sin sangre: la muerte de Aerith se cuenta con la espada descendiendo en silueta, la cinta del pelo cayendo al agua y su sonrisa cerrando los ojos.""")

V["dead_space_la_historia_de_isaac"] = dict(
    titulo="Dead Space: la historia de Isaac Clarke",
    pub=("Cruzó el espacio para salvar a su novia... que ya no estaba",
         "Isaac Clarke subió a una nave minera muda para encontrar a Nicole. Lo que encontró fueron monstruos y una voz que lo guiaba. Dead Space en un minuto.",
         "#DeadSpace #IsaacClarke #Terror #Videojuegos #HistoriaGamer #Shorts"),
    guion=B(
        "Isaac Clarke cruzó el espacio para salvar a su novia, y ella ya no estaba.",
        "Isaac es ingeniero. Lo mandan a reparar la Ishimura, una nave minera gigante que dejó de responder.",
        "A bordo trabaja su novia, Nicole, que le había mandado un mensaje de vídeo llorando.",
        "Al llegar, la nave está vacía, y llena de necromorfos: tripulantes transformados en monstruos.",
        "Isaac pelea cortándoles las extremidades con sus herramientas de minero.",
        "Descubre el origen: un artefacto alienígena, la Efigie, que la tripulación sacó de un planeta.",
        "Durante todo el viaje, Nicole se le aparece y lo guía para devolver la Efigie al planeta.",
        "Isaac lo consigue, y frena la plaga.",
        "Entonces ve el mensaje completo: no pedía ayuda, se despedía. Nicole murió antes de que él llegara.",
        "La Nicole que lo guiaba era una alucinación de la Efigie, que lo usó para volver al planeta.",
        "Isaac escapa solo, en una nave pequeña.",
        "Se quita el casco, respira, y un monstruo con la cara de Nicole se le lanza encima.",
        "¿Tú habrías ido a buscarla?"),
    reparto={"isaac": "Isaac Clarke, ingeniero espacial con traje de minero voluminoso y casco con visor de rejilla iluminado en azul, columna de luz verde en la espalda (vida); sin casco: pelo corto castaño, barba corta",
             "nicole": "Nicole, médica de pelo castaño recogido, uniforme médico, en pantalla de vídeo holográfica; como alucinación, translúcida",
             "necromorfo": "necromorfos en clave cartoon: piel pálida, brazos con cuchillas, sin sangre",
             "efigie": "la Efigie, obelisco alienígena retorcido rojo y negro con runas brillantes"},
    sets={"espacio": "nave minera gigante Ishimura sobre un planeta partido", "pasillo": "pasillo oscuro de nave con luces parpadeantes",
          "puente": "puente de mando vacío con pantallas", "planeta": "superficie roja del planeta con la Efigie en su pedestal",
          "lanzadera": "cabina de una nave pequeña en el espacio"},
    biblia="""Cadena causal: la misión (por qué va) -> Nicole a bordo (motivo personal) -> necromorfos (amenaza) -> cómo pelea -> la Efigie (origen) -> Nicole lo guía (siembra) -> lo consigue -> el mensaje completo (giro, gancho resuelto) -> la alucinación (por qué la veía) -> huida -> el susto final.
Sin sangre ni miembros cortados explícitos: los cortes son destellos y siluetas que caen.""")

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
