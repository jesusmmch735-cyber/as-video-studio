"""Los videos de un canal de YouTube, ordenados por vistas.

    python herramientas/canal_top.py [--top 30] [--likes 40]

Para cada video guarda id, titulo, url, vistas, likes, duracion y fecha, y
deja la lista completa ordenada en `data/canales/fede_lobo.json`.

DOS PASADAS, Y POR QUE. La primera es un flat-playlist: una peticion por
pagina de resultados, que trae vistas y duracion pero NO likes ni fecha
fiable. Los likes se piden solo para el top por vistas, video a video --
pedirselos a todo el canal multiplicaria el tiempo y el riesgo de corte sin
mover el ranking de viralidad.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys

import requests
import yt_dlp

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

#: El handle real del canal. «@FedeLobo» a secas no existe (404): el suyo es
#: «El Fedelobo».
CANAL = "@elfedelobo"
FICHERO = os.path.join(RAIZ, "data", "canales", "fede_lobo.json")

#: Un video de esto o menos se cuenta como short.
TOPE_SHORT_S = 70


def _urls(canal):
    """Donde buscar el listado del canal, en orden. La pestana /videos del
    handle es la normal; `sort=p` («populares») sirve de plan B por si
    YouTube cambia como resuelve el handle."""
    return [
        "https://www.youtube.com/%s/videos" % canal,
        "https://www.youtube.com/%s/videos?view=0&sort=p" % canal,
        "https://www.youtube.com/%s/streams" % canal,
    ]


def _opts_flat():
    return {
        # "in_playlist": el canal se baja a paginas planas; cada entrada trae
        # id, titulo, url, view_count y duration, sin ir a la ficha del video.
        "extract_flat": "in_playlist",
        "skip_download": True,
        "ignoreerrors": True,
        "quiet": True,
        "no_warnings": True,
        "extractor_retries": 2,
    }


def listar_videos(canal):
    """El flat-playlist del canal, con las URL de reserva si una falla."""
    ultimo_error = None
    for url in _urls(canal):
        try:
            with yt_dlp.YoutubeDL(_opts_flat()) as ydl:
                info = ydl.extract_info(url, download=False)
            entradas = (info or {}).get("entries") or []
            videos = []
            for e in entradas:
                if not e or not e.get("id"):
                    continue
                vid = e["id"]
                videos.append({
                    "id": vid,
                    "titulo": (e.get("title") or "").strip(),
                    "url": e.get("url") or ("https://www.youtube.com/watch?v=" + vid),
                    "view_count": e.get("view_count"),
                    "like_count": e.get("like_count"),
                    "duration": e.get("duration"),
                    "upload_date": e.get("upload_date"),
                })
            if videos:
                print("lista sacada de %s (%d videos)" % (url, len(videos)))
                return videos
            print("  %s respondio vacia, pruebo otra" % url)
        except Exception as e:                                # noqa: BLE001
            ultimo_error = e
            print("  fallo en %s: %s" % (url, str(e).splitlines()[-1][:160]))
    raise RuntimeError("no pude listar el canal: %s" % ultimo_error)


#: Clave publica del cliente WEB de innertube (la que usa la propia pagina).
#: Va por /next en vez de por /player: el player pide «sign in to confirm
#: you're not a bot» a cualquier IP que le huela a tanda, y /next no.
INNERTUBE_KEY = "AIzaSyAO_FJ2SlqU8Q4STEHLGCilw_Y9_11qcW8"
INNERTUBE_CLIENT = {"clientName": "WEB", "clientVersion": "2.20241201.00.00",
                    "hl": "es"}

_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
       "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")

#: Meses en espanol e ingles, para la fecha que viene como «8 nov 2022».
_MESES = {"ene": 1, "jan": 1, "feb": 2, "mar": 3, "abr": 4, "apr": 4,
          "may": 5, "jun": 6, "jul": 7, "ago": 8, "aug": 8, "sep": 9,
          "oct": 10, "nov": 11, "dic": 12, "dec": 12}


def _buscar(nodo, clave):
    """La primera aparicion de `clave` en el JSON, bajando por dicts y listas."""
    if isinstance(nodo, dict):
        for k, v in nodo.items():
            if k == clave:
                return v
            r = _buscar(v, clave)
            if r is not None:
                return r
    elif isinstance(nodo, list):
        for v in nodo:
            r = _buscar(v, clave)
            if r is not None:
                return r


def _todos(nodo, clave, acc):
    if isinstance(nodo, dict):
        for k, v in nodo.items():
            if k == clave:
                acc.append(v)
            _todos(v, clave, acc)
    elif isinstance(nodo, list):
        for v in nodo:
            _todos(v, clave, acc)
    return acc


def _fecha_iso(texto):
    """«8 nov 2022» o «Nov 8, 2022» -> AAAAMMDD. Si no se entiende, el texto."""
    m = re.search(r"(\d{1,2})\s+([A-Za-z]{3,5})\.?\s+(\d{4})", texto or "")
    if m:
        dia, mes, anio = m.group(1), m.group(2)[:3].lower(), m.group(3)
    else:
        m = re.search(r"([A-Za-z]{3,9})\.?\s+(\d{1,2}),?\s+(\d{4})", texto or "")
        if not m:
            return texto
        mes, dia, anio = m.group(1)[:3].lower(), m.group(2), m.group(3)
    if mes not in _MESES:
        return texto
    return "%s%02d%02d" % (anio, _MESES[mes], int(dia))


def _likes_y_fecha(sesion, vid):
    """Likes y fecha via /next de innertube: la via del player es la que
    YouTube corta con el «not a bot», esta no. -> (likes, AAAAMMDD)"""
    r = sesion.post(
        "https://www.youtube.com/youtubei/v1/next?key=" + INNERTUBE_KEY,
        json={"context": {"client": INNERTUBE_CLIENT}, "videoId": vid},
        timeout=30)
    r.raise_for_status()
    datos = r.json()
    likes = None
    boton = _buscar(datos, "segmentedLikeDislikeButtonViewModel")
    if boton:
        for t in _todos(boton, "accessibilityText", []):
            m = re.search(r"([\d.,]+)\s+(personas|people)", str(t))
            if m:
                likes = int(re.sub(r"[^\d]", "", m.group(1)))
                break
    fecha = None
    dt = _buscar(datos, "dateText")
    if isinstance(dt, dict):
        texto = (dt.get("simpleText")
                 or "".join(p.get("text", "") for p in dt.get("runs", [])))
        fecha = _fecha_iso(texto)
    return likes, fecha


def likes_de(los_primeros):
    """Likes y fecha de verdad, video a video. Solo del top: es la parte cara."""
    sesion = requests.Session()
    sesion.headers.update({"User-Agent": _UA, "Accept-Language": "es-ES,es;q=0.9"})
    for i, v in enumerate(los_primeros):
        try:
            likes, fecha = _likes_y_fecha(sesion, v["id"])
            if likes is not None:
                v["like_count"] = likes
            if fecha:
                v["upload_date"] = fecha
        except Exception as e:                                # noqa: BLE001
            # un video que no se deja leer no rompe la tanda: queda sin
            # likes y se apunta para verlo en la tabla
            v["error_likes"] = str(e).splitlines()[-1][:160]
        print("  likes %2d/%d  %s  %s"
              % (i + 1, len(los_primeros), v["id"], (v["titulo"] or "")[:60]))


def _vistas(v):
    return v.get("view_count") if v.get("view_count") is not None else -1


def _fecha(v):
    f = v.get("upload_date") or ""
    if len(f) == 8 and f.isdigit():
        return "%s-%s-%s" % (f[0:4], f[4:6], f[6:8])
    return f


def _dur(v):
    d = v.get("duration")
    if not d:
        return "   -  "
    return "%3d:%02d" % (d // 60, d % 60)


def _num(n):
    return "-" if n is None else format(n, ",").replace(",", ".")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--top", type=int, default=30,
                    help="cuantos imprimir (defecto: 30)")
    ap.add_argument("--likes", type=int, default=40,
                    help="a cuantos del top pedirles los likes (defecto: 40)")
    ap.add_argument("--handle", default=CANAL,
                    help="handle del canal (defecto: %s)" % CANAL)
    args = ap.parse_args(argv)

    videos = listar_videos(args.handle)
    videos.sort(key=_vistas, reverse=True)
    for v in videos:
        v["es_short"] = bool(v.get("duration")) and v["duration"] <= TOPE_SHORT_S

    print("pidiendo likes del top %d por vistas..." % min(args.likes, len(videos)))
    likes_de(videos[:args.likes])

    os.makedirs(os.path.dirname(FICHERO), exist_ok=True)
    with io.open(FICHERO, "w", encoding="utf-8") as fh:
        json.dump(videos, fh, ensure_ascii=False, indent=2)
    print("guardado: %s (%d videos)" % (FICHERO, len(videos)))

    print("")
    print("%-4s %-11s %12s %10s %-7s %-10s %-5s %s"
          % ("#", "id", "vistas", "likes", "dur", "fecha", "short", "titulo"))
    print("-" * 110)
    for i, v in enumerate(videos[:args.top]):
        print("%-4d %-11s %12s %10s %-7s %-10s %-5s %s"
              % (i + 1, v["id"], _num(v.get("view_count")),
                 _num(v.get("like_count")), _dur(v), _fecha(v),
                 "SI" if v["es_short"] else "", (v["titulo"] or "")[:70]))
        if v.get("error_likes"):
            print("     ! likes: %s" % v["error_likes"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
