"""Material de ingesta a partir de una referencia viral del canal.

    python herramientas/tema_a_material.py <id_video|indice> [-o salida.txt]

El argumento es un indice 1-N sobre el ranking de `data/canales/fede_lobo.json`
(lo escribe canal_top.py) o un id de video. Lee el transcript de
`data/canales/fede_lobo/transcripts/<id>.txt` (lo baja transcripciones.py) y
produce `data/canales/fede_lobo/materiales/<id>.txt`: el texto que entra por
`ingesta.texto` -- tema propio derivado de la referencia, los datos concretos
en el orden del video, gancho, cadena pero/entonces/asi-que y cierre.

EXTRACCION, NO GENERACION. Ninguna parte llama a un modelo: el transcript ya
trae las frases y la herramienta destila. Tres decisiones que no se ven:

- Los transcripts vienen del ASR de YouTube: fragmentos sin puntuacion y con
  errores de oido («maikol», «trebol»). No se pueden cortar oraciones, asi que
  se reagrupan en LATIDOS de ~22 palabras o por pausa >= 4 s y se elige UNO por
  decil del video: la lista queda en el orden que la cuenta el video y cubre
  todo el arco, no solo el tramo denso.
- El TEMA no copia la formula del titulo («La Historia en 1 Video»): con
  franquicia detectada propone un dato viral del mismo universo apoyado en la
  entidad mas nombrada; sin ella, el detras-de de la situacion.
- Las REGLAS (gancho < 12 palabras, cadena pero/entonces/asi-que, cierre que
  obliga a postura) son las de `banco/patrones_virales.md`; el fichero se lee
  para comprobar que el banco sigue ahi, pero las constantes viven aqui porque
  parsear markdown para esto seria fragil.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import unicodedata
from collections import Counter

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CARPETA = os.path.join(RAIZ, "data", "canales", "fede_lobo")
FICHERO = os.path.join(RAIZ, "data", "canales", "fede_lobo.json")
PATRONES = os.path.join(RAIZ, "banco", "patrones_virales.md")

#: Tamano de un latido en palabras. Los fragmentos del ASR cortan donde corta
#: el aire, no donde cierra la idea; ~22 palabras juntan 2-3 fragmentos y suelen
#: completar el dato sin mezclar dos escenas.
PALABRAS_LATIDO = 22

#: Pausa entre fragmentos que tambien cierra un latido aunque vaya corto.
PAUSA_LATIDO_S = 4

#: Un dato por decil del video: 10 datos que recorren la historia entera.
DATOS_POR_VIDEO = 10

#: El gancho propone una contradiccion o pregunta corta (patrones_virales.md).
PALABRAS_GANCHO = 12

#: Palabras que no aportan entidad propia: stopwords de siempre mas el ruido del
#: ASR y los nombres genericos del dominio (sin esta limpia, «así», «juego» o
#: «historia» ganarian a los personajes por frecuencia).
_MUDAS = set("""
de la el que y en a los del se las por un para con no una su al lo como mas pero
sus le ya o este esta estos estas si porque entre cuando muy sin sobre tambien
me hasta hay donde quien desde todo nos durante uno les ni contra otros eso
ante ellos e esto mi antes algunos unos yo otro otras otra tanto esa mucho
quienes nada muchos cual poco ella estar algunas algo nosotros mis tu te ti tus
es son fue ser estan estoy tiene tienen dice dijo cosa cosas pues asi ahi
entonces bueno gente video historia canal vamos ven ver hace hacer van voy era
dias dia vez cada dos bien aqui ahora mismo misma solo sola tan tras alla aquel
aquella esos esas estes gran grandes puede puedo podemos quieren quiere quiero
falta faltan luego digo dije mira miren vaya fin buena buenos tal juego juegos
vida parte mundo nombre ano anos minuto segundo pesos dolar dolares caro punto
forma manera lado todos toda todas oye ese esa eso tengo tenemos tiene
cosa quien quienes cuanto cuanta donde ademas encima debajo dentro fuera casi
siempre nunca jamas nadie ningun ninguno algun alguno alguna menos nomas sino
haciendo hacen hicieron hizo quedo quedaron quede paso pasan pasaron quien sera
claro entera entero""".split())

#: Marcas de contraste para el gancho. Las fuertes son las que el patron usa en
#: los primeros 90 s (la objecion, el giro); las debiles sirven de repuesto.
_FUERTES = ("en realidad", "lo que no sab", "no era", "traici")
_DEBILES = ("pero", "aunque", "sin embargo", "nadie", "nunca", "jamas")

#: Palabras-puente del arranque ritual (patrones: saludo, promesa, «metele la
#: intro») durante el primer minuto; fuera de ese minuto ya son contenido.
_INTRO = ("bienvenid", "nuevo video", "metele la intro", "puchale", "canal")

#: Palabras que NO pueden cerrar una oracion (articulos, preposiciones,
#: conectores, cuantificadores). Si un latido acaba en una, el ASR lo corto a
#: mitad y el dato pide la palabra que sigue en el transcript.
_COLA = set("""
el la los las un una unos unas al del de en con para por sin sobre entre hacia
desde durante ante tras segun su sus mi mis tu tus se lo le les me te nos y e
o u ni que quien quienes cuyo cuya cuando porque como a dos tres cuatro cinco
seis siete ocho nueve diez once doce mil millon millones medio media primer
primera primero segundo segunda tercer tercera tercero cada varios varias otro
otra otros otras todo toda todos todas algo nada alguien nadie algun alguna
ningun ninguna mismo misma tan tanto tanta muy mas menos casi solo sola
ya todavia aun incluso siquiera apenas quizas acaso asi entonces luego
despues""".split())

#: Colas de DOS palabras que tampoco cierran («…si no» promete la condicion).
_COLA2 = {"si no", "si es", "como si", "es que"}

#: Marcas que en la cadena piden PERO (choque) o ASI QUE / ENTONCES (efecto).
_CHOQUE = ("pero", "aunque", "sin embargo", "embargo", "no era", "acorral",
           "problema", "traici", "descubre", "se entera")
_EFECTO = ("asi que", "por eso", "porque", "decide", "decidio", "rescata",
         "salva", "mata", "muer", "logra", "escapa")

#: Corte del gancho: la frase se cierra en la primera palabra-puente despues de
#: al menos dos palabras de carga (en ASR no hay puntuacion; el puente es la
#: unica senal de que empezo otra intervencion).
_PUENTE = {"oye", "mira", "bueno", "pues", "ahora", "sigue"}


def _norm(texto):
    """Minusculas sin acentos, para comparar sin que el ASR despiste."""
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower())
                   if unicodedata.category(c) != "Mn")


def cargar_ranking():
    if not os.path.exists(FICHERO):
        print("no esta %s -- corre antes herramientas/canal_top.py" % FICHERO)
        return None
    with io.open(FICHERO, encoding="utf-8") as fh:
        videos = json.load(fh)
    if not videos:
        print("%s esta vacio -- corre antes herramientas/canal_top.py" % FICHERO)
        return None
    return videos


def elegir_video(videos, arg):
    """Indice 1-N si es numerico; si no, id. Un indice fuera de rango y un id
    desconocido se avisan igual de claro."""
    if arg.isdigit():
        i = int(arg)
        if 1 <= i <= len(videos):
            return videos[i - 1]
        print("indice %d fuera de rango (1..%d)" % (i, len(videos)))
        return None
    for v in videos:
        if v.get("id") == arg:
            return v
    print("id %s no esta en el ranking de %s" % (arg, FICHERO))
    return None


def cargar_transcript(vid):
    """-> (titulo, [(segundos, frase)]) o None si el fichero no esta."""
    ruta = os.path.join(CARPETA, "transcripts", vid + ".txt")
    if not os.path.exists(ruta):
        print("no esta %s -- corre antes herramientas/transcripciones.py" % ruta)
        return None
    with io.open(ruta, encoding="utf-8") as fh:
        lineas = fh.read().splitlines()
    cues = []
    for l in lineas:
        m = re.match(r"\[(\d+):(\d+):(\d+)\]\s*(.*)", l)
        if not m:
            continue
        texto = m.group(4).strip()
        # las marcas [Musica]/[Aplausos] sueltas no son material
        if texto and not texto.startswith("["):
            cues.append((int(m.group(1)) * 3600 + int(m.group(2)) * 60
                         + int(m.group(3)), texto))
    if not cues:
        print("%s no trae frases transcritas" % ruta)
        return None
    return (lineas[0].strip() if lineas else "", cues)


def latidos(cues):
    """Fragmentos ASR -> [(segundos, texto, i_sig)] de ~PALABRAS_LATIDO.

    `i_sig` es el indice del primer fragmento que quedo fuera: lo usa
    `_completa` para coser la cola que el ASR dejo a media oracion.

    Se corta tambien por pausa: dos escenas pegadas por exceso de palabras dan
    datos mas limpios que un latido que las mezcla.
    """
    salida, cur, palabras, previo = [], [], 0, None
    for i, (t, txt) in enumerate(cues):
        n = len(txt.split())
        if cur and (palabras + n > PALABRAS_LATIDO
                    or (previo is not None and t - previo >= PAUSA_LATIDO_S)):
            salida.append((cur[0][0], " ".join(x for _, x in cur), i))
            cur, palabras = [], 0
        cur.append((t, txt))
        palabras += n
        previo = t
    if cur:
        salida.append((cur[0][0], " ".join(x for _, x in cur), len(cues)))
    return salida


def _limpio(texto):
    """Quita marcas [..] internas, la puntuacion de cola que no cierra (una
    coma final promete lo que el corte se llevo) y los puentes «y/que» que el
    corte deja al inicio; el resto se queda verbatim: no se inventa."""
    texto = re.sub(r"\[[^\]]*\]", " ", texto)
    texto = re.sub(r"\s+", " ", texto).strip()
    texto = re.sub(r"[,;:]+$", "", texto)
    return re.sub(r"^(y|e|que)\s+", "", texto)


def _frase(texto):
    texto = _limpio(texto)
    if not texto:
        return ""
    return texto[0].upper() + texto[1:] + ("." if not texto.endswith(".") else "")


def _puntos(latido):
    """Concreto = trae una cifra o una marca de choque/efecto."""
    _, txt, _ = latido
    n = _norm(txt)
    p = len(re.findall(r"\d+", txt))
    p += sum(1 for m in _CHOQUE + _EFECTO if m in n)
    return p


def _es_intro(latido):
    """El primer minuto trae el ritual de arranque, no datos: fuera."""
    return latido[0] < 60 and any(m in _norm(latido[1]) for m in _INTRO)


def elegir_datos(bs):
    """Un latido por decil del video, el de mayor puntaje. Sin deciles la lista
    se concentraria en el tramo hablado mas denso y perderia el final."""
    ini, fin = bs[0][0], bs[-1][0]
    ancho = max(fin - ini, 1) / DATOS_POR_VIDEO
    datos = []
    for i in range(DATOS_POR_VIDEO):
        tramo = [x for x in bs if ini + i * ancho <= x[0] < ini + (i + 1) * ancho]
        tramo = [x for x in tramo if not _es_intro(x)
                 and len(_limpio(x[1]).split()) >= 3]
        if tramo:
            datos.append(max(tramo, key=_puntos))
    return datos


def _completa(txt, cues, i_next):
    """Une la palabra que sigue mientras el latido acabe en palabra-puente.

    El ASR corta donde corta el aire: «…lo que se» pide «destruyó», «…salvar
    a sus dos» pide «compas». La extension va palabra a palabra (no por
    fragmento entero, que volveria a caer en otra palabra-puente), y al final
    se recorta la cola que siga sin cerrar.
    """
    pendientes = [w for _, frase in cues[i_next:] for w in frase.split()][:12]
    palabras = txt.split()
    for w in pendientes:
        if not palabras:
            break
        ult = palabras[-1]
        if re.search(r"[.!?…]$", ult):
            break
        cola = re.search(r"[,;:]$", ult) is not None \
            or _norm(ult) in _COLA \
            or " ".join(_norm(x) for x in palabras[-2:]) in _COLA2
        if not cola:
            break
        palabras.append(w)
    if any(re.search(r"[.!?…]$", w) for w in palabras):
        # transcript con puntuacion: lo que sigue al ultimo cierre es una
        # oracion empezada que no llego; mejor cortarla que dejarla coja
        while len(palabras) > 6 \
                and not re.search(r"[.!?…]$", palabras[-1]):
            palabras.pop()
    else:
        while len(palabras) > 6 and _norm(palabras[-1]) in _COLA:
            palabras.pop()
    return " ".join(palabras)


def entidades(cues, titulo):
    """Los dos nombres mas repetidos que no son muletilla ni marca del titulo.

    Solo se excluyen los tokens de la franquicia (izquierda de «:») cuando el
    titulo sigue la formula «X: La Historia/Saga en 1 Video»: en un sketch sin
    formula, «mamá» o «hijo» son titulo Y personaje, y quitarlos dejaria el
    cierre sin lados.
    """
    excluir = set()
    if ":" in titulo and re.search(
            r"(saga|historia|story)\s+(en|in)\s+1\s+video|historia\s+de",
            _norm(titulo)):
        excluir = {_norm(t) for t in re.findall(r"[a-záéíóúñü]+",
                                               titulo.split(":")[0])}
    c = Counter()
    for _, txt in cues:
        for tok in re.findall(r"[a-záéíóúñü]+", txt.lower()):
            if len(tok) >= 3 and _norm(tok) not in _MUDAS \
                    and _norm(tok) not in excluir:
                c[tok] += 1
    return c.most_common(6)


def tema_propio(titulo, ents):
    """Derivado, no copia: con formula de saga/historia, un dato viral del
    mismo universo apoyado en la entidad dominante; sin ella, el detras-de."""
    base = re.sub(r"[|I]\s*Fedelobo\s*$", "", titulo).strip()
    base = re.sub(r"\s*\([^)]*\)\s*$", "", base).strip()
    m = re.match(
        r"(.+?)\s*:\s*(?:la\s+|the\s+)?(?:saga|historia|story)\s+(?:en|in)\s+1\s+video",
        base, flags=re.IGNORECASE)
    franquicia = m.group(1).strip() if m else None
    nombre = ents[0][0].capitalize() if ents else None
    if franquicia and nombre:
        return "Lo que %s esconde en %s" % (nombre, franquicia)
    if franquicia:
        return "%s en 60 segundos: lo esencial de la historia" % franquicia
    return "La historia detras de «%s»" % base


def gancho(bs):
    """La contradiccion mas fuerte del transcript, en <= PALABRAS_GANCHO.

    Se busca el latido con marca de contraste (fuerte antes que debil) y se
    prefiere el tramo final: ahi el canal guarda el remate («mamá, este no
    era»). La clausula arranca en la marca, se poda del preambulo «lo que no
    sabe X es que» --la sorpresa es la carga, no el aviso-- y se corta en el
    primer puente tras dos palabras utiles."""
    ini, fin = bs[0][0], bs[-1][0]
    span = max(fin - ini, 1)
    mejor, punt = None, -1
    for t, txt, _ in bs:
        n = _norm(txt)
        p = 3 if any(m in n for m in _FUERTES) else 0
        p += 1 if any(m in n for m in _DEBILES) else 0
        if not p:
            continue
        if (t - ini) / span > 0.5:
            p += 2
        if len(txt.split()) <= 14:
            p += 1
        if p > punt:
            mejor, punt = (t, txt), p
    if mejor is None:
        return None
    n = _norm(mejor[1])
    pos = min([n.find(m) for m in _FUERTES + _DEBILES if n.find(m) >= 0])
    clausula = mejor[1][pos:]
    m = re.match(r"lo\s+que\s+no\s+sab\w*\s+(?:\w+\s+)?(?:es|era)\s+que\s+",
                 clausula, flags=re.IGNORECASE)
    if m:
        clausula = clausula[m.end():]
    palabras = clausula.split()
    corte = len(palabras)
    for i, w in enumerate(palabras):
        if i >= 2 and _norm(w) in _PUENTE:
            corte = i
            break
    palabras = palabras[:min(corte, PALABRAS_GANCHO)]
    if len(palabras) < 4:
        # una contradiccion de dos palabras («no era») necesita su sujeto:
        # las que la preceden en el mismo latido
        antes = mejor[1][:pos].split()
        palabras = antes[-(4 - len(palabras)):] + palabras
    return _frase(" ".join(palabras))


def _conector(txt):
    n = _norm(txt)
    if any(m in n for m in _CHOQUE):
        return "PERO"
    if any(m in n for m in ("asi que", "por eso", "porque")):
        return "ASI QUE"
    return "ENTONCES"


def cadena(textos):
    """La regla del canal: cada dato cuelga del anterior por choque o efecto,
    nunca por «y luego». El conector sale de la marca que el propio latido trae;
    sin marca, el avance cronologico es ENTONCES."""
    partes = []
    for txt in textos:
        frase = _frase(txt)
        if frase:
            partes.append((_conector(txt), frase))
    if not partes:
        return ""
    salida = partes[0][1]
    for conector, frase in partes[1:]:
        salida += " %s %s" % (conector, frase[0].lower() + frase[1:])
    return salida


def cierre(ents):
    """Pregunta que obliga a postura: dos lados concretos del propio video."""
    if len(ents) >= 2:
        return "¿De que lado estas: %s o %s?" % (ents[0][0].capitalize(),
                                               ents[1][0].capitalize())
    if ents:
        return "¿Que habrias hecho tu en lugar de %s?" % ents[0][0].capitalize()
    return "¿Cual fue el punto donde todo cambio?"


def material(titulo, cues):
    bs = latidos(cues)
    datos = [_completa(_limpio(txt), cues, nx)
             for _, txt, nx in elegir_datos(bs)]
    ents = entidades(cues, titulo)
    lineas = [
        "TEMA",
        tema_propio(titulo, ents),
        "",
        "DATOS",
    ]
    lineas += ["%d. %s" % (i + 1, _frase(txt)) for i, txt in enumerate(datos)]
    lineas += [
        "",
        "GANCHO SUGERIDO",
        gancho(bs) or _frase("casi nadie conoce esta parte de "
                             + (tema_propio(titulo, ents))),
        "",
        "ESTRUCTURA (pero / entonces / asi que)",
        cadena(datos),
        "",
        "PREGUNTA DE CIERRE",
        cierre(ents),
        "",
    ]
    return "\n".join(lineas)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("video", help="indice 1-N del ranking o id del video")
    ap.add_argument("-o", "--salida", default=None,
                    help="fichero de salida (defecto: materiales/<id>.txt)")
    args = ap.parse_args(argv)

    if not os.path.exists(PATRONES):
        print("aviso: no esta %s; uso las reglas internas" % PATRONES)

    videos = cargar_ranking()
    if videos is None:
        return 2
    video = elegir_video(videos, args.video)
    if video is None:
        return 2
    cargado = cargar_transcript(video["id"])
    if cargado is None:
        return 2
    titulo, cues = cargado

    salida = args.salida or os.path.join(CARPETA, "materiales",
                                         video["id"] + ".txt")
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    with io.open(salida, "w", encoding="utf-8") as fh:
        fh.write(material(titulo, cues))
    print("%s  %s" % (video["id"], (video.get("titulo") or "")[:60]))
    print("material en %s" % salida)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
