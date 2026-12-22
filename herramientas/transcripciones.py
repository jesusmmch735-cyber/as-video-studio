"""Transcripciones de los videos mejor rankeados del canal.

    python herramientas/transcripciones.py [N]      (defecto: 20)

Lee `data/canales/fede_lobo.json` --lo escribe canal_top.py-- y baja la
transcripcion de los N primeros a `data/canales/fede_lobo/transcripts/`,
una linea por frase con su marca de tiempo.

DOS VIAS, Y POR QUE. La buena es youtube_transcript_api, pero pide sus datos
al endpoint /player de innertube, que es el que YouTube corta con «sign in to
confirm you're not a bot» -- el bloqueo es por sesion, no por IP: con las
cookies de una sesion logueada (secretos/youtube_cookies.txt) la ficha sale
logueada y aun asi el /player da 403. Por eso la reserva es yt-dlp, que hoy
si baja la pista: resuelve el cliente y los firmados que el baseUrl del
timedtext ya no deja pasar a pelo (vuelve 200 con cuerpo vacio desde que
YouTube pide po_token). Cuando las dos dicen que no, el video queda apuntado
en `_errores.json` con el motivo -- un video sin subtitulos no tiene por que
frenar a los demas.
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

#: Cookies de una sesion logueada de YouTube, en formato Netscape (la
#: extension «Get cookies.txt LOCALLY» las exporta tal cual). YouTube pide
#: login para soltar transcripciones por API; anonimo da «sign in to confirm
#: you're not a bot» en toda la tanda. Vive en secretos/, no en el repo.
RUTA_COOKIES = os.path.join(
    os.environ.get("ESTUDIO_SECRETOS") or os.path.join(RAIZ, "secretos"),
    "youtube_cookies.txt")


def _marca(segundos):
    s = int(segundos)
    return "%02d:%02d:%02d" % (s // 3600, (s % 3600) // 60, s % 60)


def _sesion():
    """Sesion con pinta de navegador y cookies de una sesion logueada: sin
    ellas la API de transcripciones sale bloqueada siempre."""
    import http.cookiejar
    s = requests.Session()
    s.headers.update({"User-Agent": _UA, "Accept-Language": "es-ES,es;q=0.9"})
    if os.path.exists(RUTA_COOKIES):
        tarro = http.cookiejar.MozillaCookieJar(RUTA_COOKIES)
        try:
            # ignore_discard: las de sesion (expira=0) se cargan igual;
            # ignore_expires: una vencida caduca en el viaje, no al cargar.
            tarro.load(ignore_discard=True, ignore_expires=True)
            s.cookies = tarro
        except Exception:                                     # noqa: BLE001
            pass
    else:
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


def _de_vtt(texto):
    """Cues de un .vtt -> [(segundos, texto)].

    Las pistas automaticas de YouTube son una ventana rodante: cada cue repite
    las lineas anteriores y suma UNA al final. Se toma la ultima linea de cada
    cue (sin las marcas <c>/karaoke) y se quitan las repes seguidas.
    """
    def segundos(marca):
        h, m, s = marca.strip().split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    salida, previa = [], ""
    for cue in re.split(r"\n\s*\n", texto):
        filas = [l.strip() for l in cue.splitlines() if l.strip()]
        if not filas or "-->" not in filas[0]:
            continue
        linea = re.sub(r"<[^>]+>", "", filas[-1]).strip()
        if linea and linea != previa:
            salida.append((segundos(filas[0].split("-->")[0]), linea))
            previa = linea
    return salida


def _con_ytdlp(vid):
    """La reserva de verdad: yt-dlp con las cookies logueadas.

    El baseUrl del timedtext vuelve 200 con cuerpo vacio desde que YouTube
    pide po_token, y el /player de la API corta el antibot; yt-dlp resuelve
    las dos cosas (cliente tv-downgraded, firmas). --ignore-no-formats-error
    hace falta porque solo hay formatos «images» y sin el la escritura de la
    pista nunca llega. -> (lineas, nota)
    """
    import glob
    import subprocess
    import tempfile
    orden = [sys.executable, "-m", "yt_dlp",
             "--skip-download", "--write-auto-subs", "--write-subs",
             "--sub-langs", "es,es-419,es-ES",
             "--sub-format", "json3/vtt",
             "--ignore-no-formats-error", "--quiet", "--no-warnings",
             "-o", "%(id)s.%(ext)s",
             "https://www.youtube.com/watch?v=" + vid]
    if os.path.exists(RUTA_COOKIES):
        orden += ["--cookies", RUTA_COOKIES]
    with tempfile.TemporaryDirectory() as tmp:
        proc = subprocess.run(orden, capture_output=True, text=True,
                              timeout=180, cwd=tmp)
        ficheros = sorted(glob.glob(os.path.join(tmp, vid + ".*")))
        ficheros = [f for f in ficheros if f.endswith((".json3", ".vtt"))]
        if not ficheros:
            cola = ((proc.stderr or "") + (proc.stdout or ""))[-200:]
            raise NoTranscriptFound(
                vid, ["es"], "yt-dlp no bajo pista" + (": " + cola if cola else ""))
        elegido = sorted(ficheros, key=lambda f: not f.endswith(".json3"))[0]
        with io.open(elegido, encoding="utf-8") as fh:
            crudo = fh.read()
        lang = elegido.rsplit(".", 2)[-2]
    pares = (_de_json3(json.loads(crudo)) if elegido.endswith(".json3")
             else _de_vtt(crudo))
    if not pares:
        raise NoTranscriptFound(vid, ["es"], "la pista vino vacia")
    return (["[%s] %s" % (_marca(ini), txt) for ini, txt in pares],
            lang + " (yt-dlp)")


def bajar(api, sesion, video):
    """La transcripcion de un video: la API, y si esta bloqueada, yt-dlp."""
    vid = video["id"]
    ultimo = None
    for _ in range(REINTENTOS):
        try:
            lista = api.list(vid)
            fetch, nota = _elegir(lista, vid)
            return (["[%s] %s" % (_marca(p.start), p.text.replace("\n", " "))
                     for p in fetch], nota)
        except (TranscriptsDisabled, NoTranscriptFound) as e:
            # sin subtitulos: yt-dlp confirma (o dice lo mismo)
            ultimo = e
            break
        except (IpBlocked, RequestBlocked) as e:
            ultimo = e
            time.sleep(PAUSA_S)
        except Exception as e:                                # noqa: BLE001
            ultimo = e
            break
    # reserva: yt-dlp con las cookies logueadas
    try:
        return _con_ytdlp(vid)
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
