import json, os

def B(*textos):
    return [{"id": f"B{i:03d}", "texto": t, "abre_seccion": i == 1} for i, t in enumerate(textos, 1)]

V = {}

V["gta_san_andreas_la_historia_de_cj"] = dict(
    titulo="GTA San Andreas: la historia de CJ",
    guion=B(
        "Su mejor amigo sabía quién iba a matar a su madre.",
        "1992. CJ vuelve a Los Santos para enterrar a su madre.",
        "La mataron a tiros desde un coche, en un ataque de los Ballas.",
        "Y al llegar, dos policías corruptos, Tenpenny y Pulaski, lo chantajean con un asesinato que no cometió.",
        "Así que se queda en Grove Street, con su hermano Sweet y sus amigos Big Smoke y Ryder.",
        "Pero los Ballas siempre saben dónde va a estar la banda.",
        "Hasta que, en una emboscada, CJ sigue un coche verde que huye...",
        "...y encuentra a Smoke y a Ryder con los Ballas y con Tenpenny.",
        "Los soplones eran ellos: se vendieron por dinero. Y el ataque a su madre iba contra Sweet.",
        "Sweet acaba preso y CJ, desterrado.",
        "Meses después vuelve, y entra solo en la fortaleza de Smoke.",
        "Smoke no pide perdón: eligió el dinero. CJ dispara.",
        "Y esa noche cae también Tenpenny.",
        "¿Tú habrías perdonado a Big Smoke?"),
    reparto={"cj": "Carl Johnson, joven negro, rapado, camiseta blanca de tirantes y vaqueros, protagonista",
             "sweet": "Sweet, hermano mayor de CJ, bigote fino, camiseta verde de Grove Street",
             "smoke": "Big Smoke, corpulento, gafas, gorra y camiseta verde; el traidor",
             "ryder": "Ryder, bajito, gorra roja y gafas, camiseta verde; el otro traidor",
             "tenpenny": "Frank Tenpenny, policía corrupto, uniforme, bigote, corpulento",
             "pulaski": "Pulaski, policía corrupto, blanco, calvo, uniforme",
             "beverly": "Beverly Johnson, madre de CJ (solo en foto o lápida)"},
    sets={"cementerio": "cementerio de Los Santos al atardecer", "grove": "Grove Street, casas bajas y palmeras",
          "coche_policia": "coche patrulla por dentro, de noche", "callejon": "callejón con coche verde",
          "fortaleza": "edificio de Big Smoke lleno de humo y dinero", "calle_fuego": "calle de Grove Street de noche con un camión de bomberos estrellado"},
    biblia="""Personajes: CJ (protagonista), Sweet (hermano), Big Smoke y Ryder (amigos traidores), Tenpenny y Pulaski (policías corruptos), Beverly (madre, muerta al empezar).
Cadena causal: madre muerta en un ataque de los Ballas -> CJ vuelve -> la policía corrupta lo chantajea (por eso se queda) -> los Ballas siempre se adelantan (sospecha) -> CJ sigue el coche verde en la emboscada (cómo lo descubre) -> Smoke y Ryder se habían vendido; el ataque iba contra Sweet (responde al gancho) -> Sweet preso, CJ desterrado (consecuencia) -> vuelve y enfrenta a Smoke (cierre) -> cae Tenpenny (cierre del otro villano).
Gancho resuelto en B009. Todos los nombres se presentan antes de actuar (B004-B005). Pregunta final ligada al dilema (perdón al amigo).""")

V["gta_iv_la_historia_de_niko_bellic"] = dict(
    titulo="GTA IV: la historia de Niko Bellic",
    guion=B(
        "Niko Bellic no vino a América a triunfar: vino a cazar a un hombre.",
        "Su primo Roman le había prometido mansiones, coches y mujeres en Liberty City.",
        "La realidad: un piso con cucarachas y las deudas de Roman.",
        "Así que Niko paga trabajando para la mafia rusa, la irlandesa y la italiana.",
        "Pero en cada encargo pregunta por alguien.",
        "Años antes, en la guerra de los Balcanes, su unidad de quince hombres cayó en una emboscada.",
        "Solo sobrevivieron tres. Alguien los había vendido al enemigo.",
        "Niko sospecha de dos: Florian y Darko. Encuentra primero a Florian, y Florian es inocente.",
        "Hasta que unos contactos del gobierno, para los que hace trabajos, le entregan a Darko.",
        "No es un monstruo: es un adicto destrozado, que vendió a sus compañeros por mil dólares.",
        "Niko lo tiene delante, pistola en mano, tras diez años buscándolo.",
        "Y descubre que la venganza no le devuelve a nadie.",
        "¿Tú habrías apretado el gatillo?"),
    reparto={"niko": "Niko Bellic, serbio, pelo corto castaño, barba de días, chaqueta de cuero marrón y chándal gris debajo",
             "roman": "Roman, primo de Niko, rizado, gordito, camisa hawaiana, sonriente",
             "florian": "Florian Cravic, antiguo compañero de unidad, bien vestido, inocente",
             "darko": "Darko Brevic, el traidor, flaco, demacrado, pelo gris revuelto, ropa sucia",
             "soldados": "soldados de la unidad de Niko en los Balcanes"},
    sets={"puerto": "puerto de Liberty City de noche", "piso": "piso pobre con cucarachas", "almacen": "almacén de la mafia",
          "guerra": "bosque de los Balcanes en guerra, tono sepia", "callejon": "callejón bajo la lluvia, de noche"},
    biblia="""Personajes: Niko, Roman (primo), Florian (sospechoso inocente), Darko (traidor).
Cadena causal: promesa falsa de Roman -> realidad pobre y deudas -> Niko trabaja para mafias (por qué) -> pregunta por alguien (siembra) -> emboscada en la guerra, alguien los vendió (motivo real) -> descarta a Florian -> le entregan a Darko -> Darko lo hizo por mil dólares -> dilema.
Agujero corregido: la versión anterior terminaba con «¿trato o venganza?» y la boda, con Dimitri y Kate sin presentar. Ahora el cierre es el dilema que se ha contado: Darko.""")

V["gta_vice_city_la_historia_de_tommy_vercetti"] = dict(
    titulo="GTA Vice City: la historia de Tommy Vercetti",
    guion=B(
        "A Tommy Vercetti lo traicionaron su jefe y su mejor socio.",
        "1986. Tommy sale de la cárcel tras quince años, por matar a once hombres.",
        "Su jefe, el mafioso Sonny Forelli, lo manda a Vice City a cerrar una compra de cocaína.",
        "Pero en el trato los emboscan: se llevan el dinero y la droga, y Tommy escapa por poco.",
        "Sonny lo quiere todo de vuelta, así que Tommy busca al culpable con su abogado, Ken.",
        "Por el camino se le une Lance Vance, que perdió a su hermano en esa emboscada.",
        "El rastro lleva a Ricardo Díaz, el narco más poderoso de la ciudad.",
        "Tommy lo mata, se queda con su mansión y levanta un imperio.",
        "Entonces Sonny reclama su parte. Tommy se niega.",
        "Y Sonny llega a la mansión con sus hombres... y con Lance, que se ha pasado a su bando.",
        "Lance se sentía ninguneado. Y Sonny confiesa que fue él quien mandó a Tommy a prisión.",
        "Tommy los mata a los dos, y Vice City queda para él solo.",
        "¿Tú habrías perdonado a Lance?"),
    reparto={"tommy": "Tommy Vercetti, pelo castaño peinado hacia atrás, camisa hawaiana azul y vaqueros",
             "sonny": "Sonny Forelli, mafioso italiano mayor, traje caro, pelo gris engominado",
             "ken": "Ken Rosenberg, abogado nervioso, rizado, traje claro",
             "lance": "Lance Vance, traje blanco, camisa abierta, pelo moreno, gafas de sol",
             "diaz": "Ricardo Díaz, narco, pelo largo y bigote, camisa abierta"},
    sets={"prision": "puerta de la prisión al amanecer", "muelle": "muelle de Vice City, trato con maletines",
          "oficina": "despacho del abogado con persianas", "mansion": "mansión de Vice City con escalera grande",
          "noche_neon": "calle de Vice City de noche con neones rosas y azules"},
    biblia="""Personajes: Tommy, Sonny (jefe), Ken (abogado), Lance (socio), Díaz (narco).
Cadena causal: sale de prisión -> Sonny lo manda al trato -> emboscada (pierde todo) -> Sonny exige devolverlo (por qué investiga) -> Lance se une (motivo propio) -> culpable Díaz -> Tommy toma su imperio -> Sonny exige su parte, Tommy se niega -> Sonny llega con Lance (traición 2) y confiesa la traición 1 (resuelve el gancho: jefe y socio) -> final.
Corregido: la versión anterior duraba 40 s; esta apunta a ~55 s.""")

V["gta_iii_la_historia_de_claude"] = dict(
    titulo="GTA III: la historia de Claude",
    guion=B(
        "Su novia le disparó y lo dejó por muerto. Él no dijo ni una palabra.",
        "2001, Liberty City. Claude atraca un banco con su novia Catalina y su socio Miguel.",
        "En la huida, Catalina le dispara y se va con Miguel y con el dinero.",
        "Claude sobrevive, pero lo detienen.",
        "Y en el traslado, un comando ataca el furgón policial para llevarse a otro preso.",
        "Claude escapa en el caos y empieza de cero trabajando para la mafia.",
        "Hasta que da con ella: Catalina ahora dirige un cártel que inunda las calles de droga.",
        "Claude le revienta el negocio: el barco y el laboratorio.",
        "Así que Catalina secuestra a María, que ahora está con Claude, y pide medio millón.",
        "El intercambio es en la presa de la ciudad. Catalina intenta escapar en helicóptero.",
        "Claude lo derriba. Catalina muere.",
        "María, libre, no para de hablar. Y de pronto, un disparo.",
        "Claude no dice nada. Nunca lo hace. ¿Tú qué crees que pasó?"),
    reparto={"claude": "Claude, pelo corto castaño, chaqueta de cuero negra, pantalón verde, serio, nunca habla",
             "catalina": "Catalina, latina, pelo largo negro, chaqueta roja, mirada fría",
             "miguel": "Miguel, socio de Catalina, bigote, camisa abierta",
             "maria": "María, rubia, vestido, habladora"},
    sets={"banco": "callejón trasero de un banco con sacos de dinero", "puente": "puente de noche con furgón policial y humo",
          "ciudad": "calles grises y lluviosas de Liberty City", "laboratorio": "laboratorio y barco del cártel",
          "presa": "presa al anochecer con helicóptero", "negro": "pantalla oscura"},
    biblia="""Personajes: Claude, Catalina (novia traidora), Miguel (socio), María.
Cadena causal: atraco -> Catalina lo traiciona (gancho) -> detenido -> el comando ataca el furgón para llevarse a OTRO preso (por qué queda libre) -> trabaja para la mafia (cómo sobrevive) -> descubre el cártel de Catalina -> le destruye el negocio -> ella secuestra a María para cobrar (por qué) -> presa, helicóptero, muere -> disparo final ambiguo.
Corregido: el «¡BANG!» entraba mientras aún se narraba; ahora el disparo es el final de B012 y la cartela va DESPUÉS de la voz. El rótulo con tildes («JAMÁS»).""")

V["gta_v_la_historia_de_franklin"] = dict(
    titulo="GTA V: la historia de Franklin",
    guion=B(
        "Franklin pasó del barrio a una mansión por robar el coche equivocado.",
        "Los Santos. Franklin recupera coches para Simeon, un vendedor que estafa a sus clientes.",
        "Un día, Simeon lo manda a llevarse el coche del hijo de un hombre rico.",
        "Pero en el asiento de atrás hay alguien escondido: el padre, Michael, furioso, con una pistola.",
        "Michael le obliga a estrellar el coche contra el concesionario de Simeon.",
        "Franklin se queda sin trabajo, pero Michael ve algo en él.",
        "Michael es un atracador retirado, y le enseña el oficio.",
        "Juntos asaltan una joyería; luego se suma Trevor, el antiguo socio de Michael, y los golpes crecen.",
        "Con su parte, Franklin se compra una casa en Vinewood Hills.",
        "Pero al final llega la factura: unos agentes federales le ordenan matar a Trevor, y un millonario, matar a Michael.",
        "Franklin no elige a ninguno: junta a los tres y acaban con todos sus enemigos.",
        "¿Tú a quién habrías elegido: a Michael, a Trevor... o a ninguno?"),
    reparto={"franklin": "Franklin Clinton, joven negro, rapado, sudadera verde, vaqueros oscuros, zapatillas blancas",
             "lamar": "Lamar, amigo de Franklin, delgado, gorra y camiseta",
             "simeon": "Simeon Yetarian, vendedor armenio, calvo, traje, sonrisa falsa",
             "michael": "Michael De Santa, 45 años, pelo engominado, traje gris o polo azul",
             "trevor": "Trevor Philips, calvo por arriba, cicatriz, camiseta sucia, mirada loca"},
    sets={"barrio": "Forum Drive, barrio de casas bajas", "concesionario": "concesionario Autos de Lujo Simeon",
          "coche": "coche de lujo por dentro", "joyeria": "joyería con vitrinas rotas",
          "vinewood": "casa en Vinewood Hills con vistas", "colinas": "colinas de noche, los tres juntos"},
    biblia="""Personajes: Franklin, Simeon (jefe estafador), Michael (mentor), Trevor (socio), agentes federales y millonario (presión final).
Cadena causal: trabaja para Simeon -> encargo del coche (gancho) -> Michael escondido, furioso porque es el coche de su hijo -> choque contra el concesionario (por qué pierde el trabajo) -> Michael lo adopta como aprendiz -> golpes con Trevor -> dinero y mansión (resuelve el gancho) -> ultimátum doble -> no elige a nadie -> pregunta ligada a ese dilema.""")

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
    palabras = sum(len(b["texto"].split()) for b in v["guion"])
    print(f"{nombre}: {len(v['guion'])} bloques, {palabras} palabras")
