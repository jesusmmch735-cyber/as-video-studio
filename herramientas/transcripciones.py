"""Transcripciones de los videos mejor rankeados del canal.

    python herramientas/transcripciones.py [N]      (defecto: 20)

Lee `data/canales/fede_lobo.json` --lo escribe canal_top.py-- y baja la
transcripcion de los N primeros a `data/canales/fede_lobo/transcripts/`,
una linea por frase con su marca de tiempo.

DOS VIAS, Y POR QUE. La buena es youtube_transcript_api, pero pide sus datos
al endpoint /player de innertube, que es el que YouTube corta con «sign in to
confirm you're not a bot» cuando la IP le huele a tanda. Por eso la sesion va
con cabeceras de navegador y cookies sembradas (sin esas, bloquea SIEMPRE), y
por eso hay una segunda via: si captionTracks aparece en el HTML de la ficha,
la pista firmada se baja directa del timedtext. Cuando las dos dicen que no,
el video queda apuntado en `_errores.json` con el motivo -- un video sin
subtitulos no tiene por que frenar a los demas.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET

import requests
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    IpBlocked,
    NoTranscriptFound,
    RequestBlocked,
    TranscriptsDisabled,
    VideoUnavailable,
)

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CARPETA = os.path.join(RAIZ, "data", "canales", "fede_lobo")
FICHERO = os.path.join(RAIZ, "data", "canales", "fede_lobo.json")

#: Pausa entre peticiones. Con cero, YouTube contesta IpBlocked a la cuarta o
#: quinta y se pierde el resto de la tanda.
PAUSA_S = 2.0

#: Reintentos ante RequestBlocked: el bot-guard decide por peticion, y de vez
#: en cuando una pasa.
REINTENTOS = 2

_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
       "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")


def _marca(segundos):
    s = int(segundos)
    return "%02d:%02d:%02d" % (s // 3600, (s % 3600) // 60, s % 60)


def _sesion():
    """Sesion con pinta de navegador y cookies sembradas: sin ella la API de
    transcripciones sale bloqueada siempre."""
    s = requests.Session()
    s.headers.update({"User-Agent": _UA, "Accept-Language": "es-ES,es;q=0.9"})
    try:
        s.get("https://www.youtube.com/", timeout=30)
    except requests.RequestException:
        pass
    return s


def _elegir(lista, vid):
    """La mejor transcripcion de la lista: es > traducible a es > la primera.

    Devuelve (fetch, nota). `nota` dice como se consiguio, para saber de un
    vistazo si el texto es original en espanol o traducido por YouTube.
    """
    for buscada in ("es", "es-419", "es-ES"):
        try:
            t = lista.find_transcript([buscada])
            return t.fetch(), buscada
        except NoTranscriptFound:
            pass
    for t in lista:
        try:
            return t.translate("es").fetch(), "es<-" + t.language_code
        except Exception:                                   # noqa: BLE001
            # la primera que haya, en su idioma, mejor que nada
            try:
                return t.fetch(), t.language_code + " (sin traducir)"
            except Exception:                               # noqa: BLE001
                continue
    raise NoTranscriptFound(vid, ["es"], "ninguna transcripcion en la lista")


def _de_json3(datos):
    """Eventos del timedtext en fmt=json3 -> [(segundos, texto)]."""
    salida = []
    for e in datos.get("events") or []:
        segs = [p.get("utf8", "") for p in e.get("segs") or []]
        texto = "".join(segs).replace("\n", " ").strip()
        if texto:
            salida.append(((e.get("tStartMs") or 0) / 1000.0, texto))
    return salida


def _de_xml(texto):
    """El timedtext en XML de toda la vida -> [(segundos, texto)]."""
    salida = []
    for p in ET.fromstring(texto).iter("text"):
        linea = (p.text or "").replace("\n", " ").strip()
        if linea:
            salida.append((float(p.get("start") or 0), linea))
    return salida


def _a_mano(sesion, vid):
    """La via de emergencia: captionTracks en el HTML de la ficha.

    YouTube a veces deja las pistas en ytInitialPlayerResponse de la pagina
    del video (firmadas, bajan del timedtext sin login). No siempre estan --
    por eso es la reserva y no la principal. -> (lineas, nota)
    """
    r = sesion.get("https://www.youtube.com/watch?v=" + vid, timeout=30)
    if "Sign in to confirm" in r.text or 'class="g-recaptcha"' in r.text:
        raise RequestBlocked(vid)
    m = re.search(r'"captionTracks":(\[.*?\])', r.text)
    if not m:
        raise NoTranscriptFound(vid, ["es"], "sin captionTracks en la ficha")
    try:
        pistas = json.loads(m.group(1))
    except ValueError:
        raise NoTranscriptFound(vid, ["es"], "captionTracks no se dejo leer")
    if not pistas:
        raise NoTranscriptFound(vid, ["es"], "ficha sin pistas")

    elegida = next((t for t in pistas
                    if (t.get("languageCode") or "").startswith("es")), None)
    nota = ""
    if elegida is None:
        # ninguna en espanol: la primera traducida con tlang=es
        elegida = pistas[0]
        nota = "es<-" + str(elegida.get("languageCode"))
    else:
        nota = str(elegida.get("languageCode"))

    url = elegida["baseUrl"] + "&fmt=json3"
    if "<-" in nota:
        url += "&tlang=es"
    datos = sesion.get(url, timeout=30)
    try:
        pares = _de_json3(datos.json())
    except ValueError:
        pares = _de_xml(datos.text)
    if not pares:
        raise NoTranscriptFound(vid, ["es"], "la pista vino vacia")
    lineas = ["[%s] %s" % (_marca(ini), texto) for ini, texto in pares]
    if elegida.get("kind") == "asr":
        nota += " (automatica)"
    return lineas, nota


def bajar(api, sesion, video):
    """La transcripcion de un video: la API, y si esta bloqueada, a mano."""
    vid = video["id"]
    ultimo = None
    for _ in range(REINTENTOS):
        try:
            lista = api.list(vid)
            fetch, nota = _elegir(lista, vid)
            return (["[%s] %s" % (_marca(p.start), p.text.replace("\n", " "))
                     for p in fetch], nota)
        except (TranscriptsDisabled, NoTranscriptFound) as e:
            # sin subtitulos: la via manual confirma (o dice lo mismo)
            ultimo = e
            break
        except (IpBlocked, RequestBlocked) as e:
            ultimo = e
            time.sleep(PAUSA_S)
        except Exception as e:                                # noqa: BLE001
            ultimo = e
            break
    # reserva: la ficha a pelo
    try:
        return _a_mano(sesion, vid)
    except Exception:                                         # noqa: BLE001
        raise ultimo if ultimo is not None else NoTranscriptFound(
            vid, ["es"], "sin transcripcion")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("n", type=int, nargs="?", default=20,
                    help="cuantos del top (defecto: 20)")
    args = ap.parse_args(argv)

    if not os.path.exists(FICHERO):
        print("no esta %s -- corre antes herramientas/canal_top.py" % FICHERO)
        return 2
    with io.open(FICHERO, encoding="utf-8") as fh:
        videos = json.load(fh)
    top = videos[:args.n]

    destino = os.path.join(CARPETA, "transcripts")
    os.makedirs(destino, exist_ok=True)

    sesion = _sesion()
    api = YouTubeTranscriptApi(http_client=sesion)
    errores = {}
    for i, v in enumerate(top):
        ruta = os.path.join(destino, v["id"] + ".txt")
        if os.path.exists(ruta):
            print("%2d/%d  %s  ya estaba" % (i + 1, len(top), v["id"]))
            continue
        try:
            lineas, nota = bajar(api, sesion, v)
            with io.open(ruta, "w", encoding="utf-8") as fh:
                fh.write("%s\n%s\n%s\n\n" % (v.get("titulo") or "", v["url"], nota))
                fh.write("\n".join(lineas) + "\n")
            print("%2d/%d  %s  %s  (%d lineas, %s)"
                  % (i + 1, len(top), v["id"], (v["titulo"] or "")[:55],
                     len(lineas), nota))
        except (TranscriptsDisabled, NoTranscriptFound, VideoUnavailable) as e:
            errores[v["id"]] = {"titulo": v.get("titulo"),
                                "error": "%s: %s" % (type(e).__name__, str(e)[:140])}
            print("%2d/%d  %s  sin transcripcion (%s)"
                  % (i + 1, len(top), v["id"], type(e).__name__))
        except (IpBlocked, RequestBlocked) as e:
            errores[v["id"]] = {"titulo": v.get("titulo"),
                                "error": "antibot de YouTube (sign in to "
                                         "confirm you're not a bot)"}
            print("%2d/%d  %s  bloqueada por el antibot de YouTube"
                  % (i + 1, len(top), v["id"]))
        except Exception as e:                                # noqa: BLE001
            errores[v["id"]] = {"titulo": v.get("titulo"), "error": str(e)[:200]}
            print("%2d/%d  %s  error: %s"
                  % (i + 1, len(top), v["id"], str(e)[:160]))
        if i + 1 < len(top):
            time.sleep(PAUSA_S)

    ruta_err = os.path.join(destino, "_errores.json")
    previos = {}
    if os.path.exists(ruta_err):
        with io.open(ruta_err, encoding="utf-8") as fh:
            try:
                previos = json.load(fh)
            except ValueError:
                previos = {}
    previos.update(errores)
    # si ya salio la transcripcion, el error viejo sobra
    for vid in list(previos):
        if os.path.exists(os.path.join(destino, vid + ".txt")):
            del previos[vid]
    with io.open(ruta_err, "w", encoding="utf-8") as fh:
        json.dump(previos, fh, ensure_ascii=False, indent=2)

    hechos = sum(1 for v in top
                 if os.path.exists(os.path.join(destino, v["id"] + ".txt")))
    print("")
    print("%d/%d con transcripcion en %s" % (hechos, len(top), destino))
    if previos:
        print("%d con error, apuntados en _errores.json" % len(previos))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
