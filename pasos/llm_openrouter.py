"""
Llamadas de texto a OpenRouter (Gemini). Gemelo de cli_claude para el texto.

Por que existe
--------------
`cli_claude` arma y lanza una orden del CLI de Claude, que consume la SUSCRIPCION.
Para bajar coste y unificar en OpenRouter, las fases de texto (guion, rotulos,
catalogo, estilo, tono...) necesitan una alternativa que hable por HTTP con la
misma forma de devolver: `(texto, sobre)`, con el mismo bloque `usage` que
`nucleo/coste.py` ya sabe leer.

No se reescribe cada fase: `cli_claude.ejecutar` y `cli_claude.escribiendo`
delegan aqui cuando `ESTUDIO_TEXTO_PROVEEDOR=openrouter`. Asi la migracion es
un interruptor, y volver a Claude es quitar la variable.

El esfuerzo y el modelo de Claude se aceptan por compatibilidad de firma pero no
se usan: aqui manda `MODELO_TEXTO` (Gemini Flash, que para redactar JSON es
barato y suficiente). Si una fase concreta necesita mas, se cambia con
`ESTUDIO_OPENROUTER_MODELO_TEXTO`.
"""
import base64
import os
import time

import requests

#: Modelo de texto por defecto. Se puede cambiar sin tocar el codigo.
#: gemini-3.8-flash: $0,75 / $3,75 por millon de tokens, el mejor precio/calidad
#: para redactar (el 2.5-flash ya no se sirve en OpenRouter).
MODELO_TEXTO = (os.environ.get("ESTUDIO_OPENROUTER_MODELO_TEXTO")
                or "google/gemini-3.8-flash")

#: Techo de una respuesta de texto. El CLI no tenia este problema (escribia a
#: fichero en varias pasadas); aqui una respuesta larga se pide con max_tokens.
MAX_TOKENS_TEXTO = 16384

API_URL = "https://openrouter.ai/api/v1/chat/completions"


def _clave():
    """La clave de OpenRouter: del entorno o del almacen (pasos/claves)."""
    valor = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if valor:
        return valor
    try:
        from . import claves
        return claves.openrouter()
    except Exception:  # noqa: BLE001
        return ""


def _data_url(ruta):
    """Un fichero local como data:image/png;base64,... para mensajes multimodales."""
    with open(ruta, "rb") as fh:
        crudo = fh.read()
    return "data:image/png;base64," + base64.b64encode(crudo).decode("ascii")


def _pedir(instruccion, max_tokens=None, para="la llamada", imagenes=None):
    clave = _clave()
    if not clave:
        raise RuntimeError(
            "no hay clave de OpenRouter para el texto. Ponla en Configuracion > "
            "Claves (o en OPENROUTER_API_KEY).")
    # Con imagenes el contenido va multimodal (texto + adjuntos). Sin ellas, texto
    # pelado. OpenRouter y Gemini aceptan image_url como data: base64.
    mensaje = {"role": "user", "content": instruccion}
    adjuntas = [r for r in (imagenes or []) if isinstance(r, str) and os.path.exists(r)]
    if adjuntas:
        contenido = [{"type": "text", "text": instruccion}]
        for ruta in adjuntas:
            contenido.append({"type": "image_url",
                              "image_url": {"url": _data_url(ruta)}})
        mensaje = {"role": "user", "content": contenido}
    cuerpo = {"model": MODELO_TEXTO, "messages": [mensaje]}
    if max_tokens:
        cuerpo["max_tokens"] = int(max_tokens)
    cabeceras = {"Authorization": f"Bearer {clave}",
                 "Content-Type": "application/json"}
    # Los cortes de conexion de OpenRouter («Response ended prematurely») son
    # transitorios: se reintentan con backoff. 401/402/403 NO se reintentan.
    reintentos = 3
    for intento in range(reintentos + 1):
        try:
            t0 = time.time()
            r = requests.post(API_URL, headers=cabeceras, json=cuerpo, timeout=900)
            segundos = time.time() - t0
        except requests.RequestException as fallo:
            if intento < reintentos:
                time.sleep(min(5 * (2 ** intento), 30))
                continue
            raise RuntimeError(f"no se ha podido hablar con OpenRouter: {fallo}") from fallo
        if r.status_code in (429, 500, 502, 503, 504) and intento < reintentos:
            time.sleep(min(5 * (2 ** intento), 30))
            continue
        break
    if r.status_code != 200:
        motivo = ""
        try:
            error = (r.json() or {}).get("error") or {}
            motivo = str(error.get("message") or "")[:300]
        except ValueError:
            motivo = (r.text or "")[:300]
        if r.status_code == 401:
            raise RuntimeError(
                f"OpenRouter rechaza la clave (401): {motivo or 'clave invalida'}")
        if r.status_code == 402:
            raise RuntimeError(
                "la cuenta de OpenRouter se ha quedado sin credito (402). "
                "Recarga en openrouter.ai > Settings > Credits.")
        if r.status_code == 403:
            raise RuntimeError(
                f"la clave de OpenRouter agoto su limite de gasto (403): {motivo}")
        if r.status_code == 429:
            raise RuntimeError(f"OpenRouter dice que vamos demasiado rapido (429): {motivo}")
        raise RuntimeError(f"OpenRouter contesta {r.status_code}: {motivo}")
    try:
        payload = r.json()
        texto = payload["choices"][0]["message"]["content"]
    except (ValueError, KeyError, IndexError) as fallo:
        raise RuntimeError(
            f"respuesta inesperada de OpenRouter: {(r.text or '')[:300]}") from fallo
    if not isinstance(texto, str) or not texto.strip():
        raise RuntimeError("OpenRouter devolvio una respuesta vacia")
    uso = payload.get("usage") or {}
    sobre = {
        "result": texto,
        "model": MODELO_TEXTO,
        "usage": {
            "input_tokens": int(uso.get("prompt_tokens") or 0),
            "output_tokens": int(uso.get("completion_tokens") or 0),
            "cache_creation_input_tokens": 0,
            "cache_read_input_tokens": 0,
        },
        # el coste REAL de OpenRouter, para que el medidor lo deje apuntado
        "total_cost_usd": uso.get("cost"),
        "duration_ms": int(segundos * 1000),
        "_ajuste": {"modelo": MODELO_TEXTO, "segundos": round(segundos, 2)},
    }
    return texto, sobre


def ejecutar(instruccion, modelo=None, esfuerzo=None, cwd=None, tiempo_max_s=0,
             base_tiempo_s=420, sistema=None, herramientas_vetadas=None,
             permisos=None, extra=None, avance=None, consejos_extra=None,
             para="la llamada", herramientas_permitidas=(), imagenes=None):
    """Como `cli_claude.ejecutar`: devuelve (texto, sobre).

    `modelo` y `esfuerzo` se aceptan por compatibilidad y se ignoran: el modelo
    es `MODELO_TEXTO`. La instruccion va entera como mensaje del usuario.

    `imagenes` son rutas locales que se adjuntan como contenido multimodal
    (para fases que miran imagenes, como la guia de estilo).
    """
    return _pedir(instruccion, max_tokens=None, para=para, imagenes=imagenes)


def escribiendo(instruccion, modelo=None, esfuerzo=None, tiempo_max_s=0,
                base_tiempo_s=600, herramientas_vetadas=(), avance=None,
                para="la llamada", que="la respuesta", carpetas=(),
                herramientas_permitidas=(), imagenes=None):
    """Como `cli_claude.escribiendo`: el agente entrega un JSON. -> dict

    OpenRouter no trunca la respuesta como el CLI, asi que no hace falta
    escribir a fichero: se pide con max_tokens amplio y se parsea el JSON de la
    respuesta con la misma funcion que usa el resto del sistema.
    """
    from . import comun

    texto, _sobre = _pedir(instruccion, max_tokens=MAX_TOKENS_TEXTO, para=para,
                           imagenes=imagenes)
    return comun.extraer_json(texto, que)
