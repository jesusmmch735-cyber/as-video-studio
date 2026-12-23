"""
Llamadas de texto a la API nativa de Gemini (AI Studio). Gemela de llm_openrouter.

Por que existe
--------------
`llm_openrouter` habla con OpenRouter y paga por uso. El nivel gratuito de AI
Studio sirve el MISMO modelo sin cargo, con una clave propia que se saca gratis
en aistudio.google.com. Este modulo replica la interfaz publica de
`llm_openrouter` -- `ejecutar` y `escribiendo` devuelven exactamente lo mismo,
`(texto, sobre)` y `dict`, con el mismo bloque `usage` que `nucleo/coste.py` ya
sabe leer -- para que `cli_claude` delegue aqui con un cambio de una linea por
funcion (ver `cli_claude.proveedor_texto`).

Lo que cambia respecto a OpenRouter, y solo esto:

- el endpoint es `generateContent`, con el modelo EN la ruta;
- la clave viaja en la cabecera `x-goog-api-key` (nunca en la URL, que acabaria
  en los logs del proxy);
- las imagenes adjuntas van como `inline_data` (base64 + mime_type) dentro de
  `contents[].parts`, no como `image_url`;
- el recuento de uso llega en `usageMetadata` con nombres camelCase;
- el modelo es el mismo id que usa OpenRouter pero SIN el prefijo `google/`:
  `gemini-3.8-flash` a secas.

Y una diferencia de comportamiento a tener en cuenta: el nivel gratuito tiene
DOS limites, por minuto (RPM) y por DIA (RPD). El primero se espera y se
reintenta; el segundo NO se arregla esperando -- cuando el 429 dice «per day»
se para en seco y se dice claro, porque reintentar seria quedarse colgado unos
segundos para volver a oir lo mismo.
"""
import base64
import json
import os
import threading
import time

import requests

#: Modelo de texto por defecto. El mismo que `llm_openrouter.MODELO_TEXTO` pero
#: sin el prefijo `google/` que pide OpenRouter: en la API de Google el id es
#: `gemini-3.8-flash` a secas. Se cambia con `ESTUDIO_GEMINI_MODELO_TEXTO`.
_MODELO_OPENROUTER = "google/gemini-3.8-flash"
#: Cuanto se espera la respuesta antes de reintentar. Gemini free a veces deja
#: la peticion colgada sin contestar: con 900 s un guion se quedaba parado
#: un cuarto de hora. Se cambia con `ESTUDIO_GEMINI_ESPERA_S`.
ESPERA_MAX_S = float(os.environ.get("ESTUDIO_GEMINI_ESPERA_S") or 150)

MODELO_TEXTO = (os.environ.get("ESTUDIO_GEMINI_MODELO_TEXTO")
                or _MODELO_OPENROUTER.split("/")[-1])

#: Techo de una respuesta de texto (el mismo que en llm_openrouter).
MAX_TOKENS_TEXTO = 16384

#: El modelo va en la ruta: API_URL.format(modelo=...) da la direccion final.
API_URL = ("https://generativelanguage.googleapis.com/v1beta/"
           "models/{modelo}:generateContent")

# ---------------------------------------------------------------- presupuesto
#
# El free tier corta por DIA (RPD) y ese corte ya se maneja al volver el 429,
# pero llegar hasta el limite de Google es andar por el filo: aqui hay un tope
# PROPIO, mas bajo, en fichero para que un reinicio no lo ponga a cero. Al
# llegar, la llamada FALLA EN SECO antes de salir: no hay proveedor de pago de
# respaldo.
LIMITE_LLAMADAS_DIA = int(
    os.environ.get("ESTUDIO_GEMINI_MAX_LLAMADAS_DIA") or 200)
RUTA_LLAMADAS = os.path.join(
    os.environ.get("ESTUDIO_SECRETOS") or os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "secretos"),
    "gemini_llamadas_hoy.json")
_LLAMADAS_LOCK = threading.Lock()


def llamadas_gastadas_hoy():
    """Las llamadas hechas HOY segun el contador en disco."""
    try:
        with open(RUTA_LLAMADAS, "r", encoding="utf-8") as fh:
            datos = json.load(fh)
    except (OSError, ValueError):
        return 0
    if datos.get("fecha") != time.strftime("%Y-%m-%d"):
        return 0
    return int(datos.get("llamadas") or 0)


def _contar_llamada():
    with _LLAMADAS_LOCK:
        gastadas = llamadas_gastadas_hoy() + 1
        os.makedirs(os.path.dirname(RUTA_LLAMADAS), exist_ok=True)
        temporal = RUTA_LLAMADAS + ".tmp"
        with open(temporal, "w", encoding="utf-8") as fh:
            json.dump({"fecha": time.strftime("%Y-%m-%d"),
                       "llamadas": gastadas}, fh)
        os.replace(temporal, RUTA_LLAMADAS)


def _exigir_presupuesto():
    """Falla ANTES de llamar si la peticion ya no cabe en el dia."""
    gastadas = llamadas_gastadas_hoy()
    if gastadas + 1 > LIMITE_LLAMADAS_DIA:
        raise RuntimeError(
            f"presupuesto diario de llamadas a Gemini agotado ({gastadas} de "
            f"{LIMITE_LLAMADAS_DIA}; se cambia con "
            "ESTUDIO_GEMINI_MAX_LLAMADAS_DIA). El free tier se renueva manana "
            "y NO hay proveedor de respaldo de pago.")


def _valores_env():
    """Las parejas CLAVE=valor del .env del almacen (secretos/.env). -> dict

    Es la misma lectura que hace `claves._valores_env`: se intenta delegar ahi
    (un solo sitio que sabe donde vive el fichero, `ESTUDIO_SECRETOS`
    incluido) y solo si el modulo no esta -- pasos/ suelto en sys.path -- se
    repite la lectura a mano.
    """
    try:
        from . import claves
        return claves._valores_env()                      # noqa: SLF001
    except Exception:                                     # noqa: BLE001
        pass
    ruta = os.path.join(
        os.environ.get("ESTUDIO_SECRETOS") or os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "secretos"),
        ".env")
    valores = {}
    try:
        with open(ruta, "r", encoding="utf-8-sig") as fh:  # utf-8-sig: tiene BOM
            for linea in fh:
                trozo = linea.strip()
                if not trozo or trozo.startswith("#") or "=" not in trozo:
                    continue
                nombre, valor = trozo.split("=", 1)
                valores[nombre.strip()] = valor.strip()
    except OSError:
        return {}
    return valores


def _clave():
    """La clave de Gemini: del entorno o del .env del almacen.

    Acepta GEMINI_API_KEY y GOOGLE_API_KEY, en ese orden. A diferencia de
    OpenRouter, la clave de Gemini NO tiene hueco en claves.json (todavia):
    vive en `secretos/.env` junto a las demas.
    """
    for nombre in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        valor = os.environ.get(nombre, "").strip()
        if valor:
            return valor
    valores = _valores_env()
    for nombre in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        valor = (valores.get(nombre) or "").strip()
        if valor:
            return valor
    return ""


def _mime_de(ruta):
    """El tipo MIME de la imagen adjunta por su extension (png por defecto)."""
    ext = os.path.splitext(str(ruta))[1].lower()
    return {".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".webp": "image/webp", ".gif": "image/gif"}.get(ext, "image/png")


def _inline_data(ruta):
    """Un fichero local como parte `inline_data` (base64 + mime_type)."""
    with open(ruta, "rb") as fh:
        datos = base64.b64encode(fh.read()).decode("ascii")
    return {"inline_data": {"mime_type": _mime_de(ruta), "data": datos}}


def _error_de(respuesta):
    """El objeto `error` de Gemini y su mensaje. -> (dict, str)"""
    try:
        error = (respuesta.json() or {}).get("error") or {}
        if not isinstance(error, dict):
            error = {}
    except ValueError:
        error = {}
    motivo = str(error.get("message") or "")[:300]
    if not motivo:
        motivo = (respuesta.text or "")[:300]
    return error, motivo


def _es_cuota_diaria(error, motivo):
    """True si el 429 es de peticiones POR DIA (RPD): no hay nada que esperar.

    El nivel gratuito limita por minuto y por dia. El de minuto llega con
    `RetryInfo.retryDelay` y se espera; el de dia se reconoce por el mensaje
    («per day», «daily») o por el `quotaId` de los detalles («...PerDay...»).
    """
    texto = (motivo or "").lower()
    if "per day" in texto or "daily" in texto or "per_day" in texto:
        return True
    for detalle in error.get("details") or []:
        if isinstance(detalle, dict) and "perday" in str(
                detalle.get("quotaId") or "").lower():
            return True
    return False


def _espera_sugerida(error):
    """El `retryDelay` que Google manda en un 429, en segundos (0 si no viene)."""
    for detalle in error.get("details") or []:
        if not isinstance(detalle, dict):
            continue
        crudo = str(detalle.get("retryDelay") or "")
        if crudo.endswith("s"):
            try:
                return min(float(crudo[:-1]), 120.0)
            except ValueError:
                continue
    return 0.0


def _pedir(instruccion, max_tokens=None, para="la llamada", imagenes=None):
    clave = _clave()
    if not clave:
        raise RuntimeError(
            "no hay clave de Gemini para el texto. Pon GEMINI_API_KEY (o "
            "GOOGLE_API_KEY) en el entorno o en secretos/.env; se saca gratis "
            "en aistudio.google.com.")
    _exigir_presupuesto()
    # Con imagenes el contenido va multimodal: una parte de texto y una
    # `inline_data` por adjunto. Sin ellas, una parte de texto y ya. Se
    # adjuntan solo las rutas que EXISTEN, igual que en llm_openrouter.
    partes = [{"text": instruccion}]
    adjuntas = [r for r in (imagenes or [])
                if isinstance(r, str) and os.path.exists(r)]
    for ruta in adjuntas:
        partes.append(_inline_data(ruta))
    cuerpo = {"contents": [{"role": "user", "parts": partes}]}
    if max_tokens:
        cuerpo["generationConfig"] = {"maxOutputTokens": int(max_tokens)}
    url = API_URL.format(modelo=MODELO_TEXTO)
    cabeceras = {"x-goog-api-key": clave,
                 "Content-Type": "application/json"}
    # Los cortes de red y los 5xx son transitorios: se reintentan con backoff.
    # Un 429 por minuto se espera lo que Google pida; un 429 por DIA se para en
    # seco (ver _es_cuota_diaria). 400/401/403/404 NO se reintentan.
    reintentos = 3
    segundos = 0.0
    r = None
    for intento in range(reintentos + 1):
        try:
            t0 = time.time()
            r = requests.post(url, headers=cabeceras, json=cuerpo,
                              timeout=(15, ESPERA_MAX_S))
            segundos = time.time() - t0
        except requests.RequestException as fallo:
            if intento < reintentos:
                time.sleep(min(5 * (2 ** intento), 30))
                continue
            raise RuntimeError(
                f"no se ha podido hablar con Gemini: {fallo}") from fallo
        if r.status_code == 429:
            error, motivo = _error_de(r)
            if _es_cuota_diaria(error, motivo):
                raise RuntimeError(
                    "el nivel gratuito de Gemini agoto su cupo DIARIO de "
                    "peticiones (RPD). No se reintenta porque no se renueva "
                    "esperando: toca volver manana o usar otra clave. "
                    f"Detalle: {motivo[:200]}")
            if intento < reintentos:
                espera = max(min(5 * (2 ** intento), 30),
                             _espera_sugerida(error))
                time.sleep(espera)
                continue
        elif r.status_code in (500, 502, 503, 504) and intento < reintentos:
            time.sleep(min(5 * (2 ** intento), 30))
            continue
        break
    if r.status_code != 200:
        error, motivo = _error_de(r)
        if r.status_code in (401, 403):
            raise RuntimeError(
                f"Gemini rechaza la clave ({r.status_code}): "
                f"{motivo or 'clave invalida o sin permisos'}")
        if r.status_code == 400:
            raise RuntimeError(
                f"Gemini no acepta la peticion (400): {motivo}")
        if r.status_code == 404:
            raise RuntimeError(
                f"Gemini no conoce el modelo '{MODELO_TEXTO}' (404): {motivo}. "
                "Cambialo con ESTUDIO_GEMINI_MODELO_TEXTO.")
        if r.status_code == 429:
            raise RuntimeError(
                "Gemini dice que vamos demasiado rapido (429, peticiones por "
                f"minuto agotadas tras los reintentos): {motivo}")
        raise RuntimeError(f"Gemini contesta {r.status_code}: {motivo}")
    _contar_llamada()
    try:
        payload = r.json()
        candidatos = payload.get("candidates") or []
        partes_respuesta = ((candidatos[0].get("content") or {})
                            .get("parts")) or []
        texto = "".join(str(p.get("text") or "")
                        for p in partes_respuesta if isinstance(p, dict))
    except (ValueError, KeyError, IndexError, AttributeError, TypeError) as fallo:
        raise RuntimeError(
            f"respuesta inesperada de Gemini: {(r.text or '')[:300]}") from fallo
    if not texto.strip():
        # Una respuesta vacia suele llevar su motivo: bloqueo del prompt o un
        # finishReason distinto de STOP (SAFETY, MAX_TOKENS...). Se dice, que
        # un JSON partido por MAX_TOKENS no se parece a nada si no.
        fin = ""
        if candidatos and isinstance(candidatos[0], dict):
            fin = str(candidatos[0].get("finishReason") or "")
        bloqueo = str((payload.get("promptFeedback") or {})
                      .get("blockReason") or "")
        detalle = bloqueo or fin
        raise RuntimeError("Gemini devolvio una respuesta vacia"
                           + (f" ({detalle})" if detalle else ""))
    uso = payload.get("usageMetadata") or {}
    # `candidatesTokenCount` no incluye los tokens de "pensamiento" de los
    # modelos con thinking: se suman aparte, como hace OpenRouter con el
    # razonamiento dentro de completion_tokens.
    salida = (int(uso.get("candidatesTokenCount") or 0)
              + int(uso.get("thoughtsTokenCount") or 0))
    sobre = {
        "result": texto,
        "model": MODELO_TEXTO,
        "usage": {
            "input_tokens": int(uso.get("promptTokenCount") or 0),
            "output_tokens": salida,
            "cache_creation_input_tokens": 0,
            "cache_read_input_tokens":
                int(uso.get("cachedContentTokenCount") or 0),
        },
        # Nivel gratuito: la API no devuelve coste porque la factura es 0. Se
        # anota 0 a proposito (no None) para que el medidor deje constancia de
        # «esta llamada costo cero» en vez de dejar el hueco.
        "total_cost_usd": 0.0,
        "duration_ms": int(segundos * 1000),
        "_ajuste": {"modelo": MODELO_TEXTO, "segundos": round(segundos, 2)},
    }
    return texto, sobre


def ejecutar(instruccion, modelo=None, esfuerzo=None, cwd=None, tiempo_max_s=0,
             base_tiempo_s=420, sistema=None, herramientas_vetadas=None,
             permisos=None, extra=None, avance=None, consejos_extra=None,
             para="la llamada", herramientas_permitidas=(), imagenes=None):
    """Como `cli_claude.ejecutar` y `llm_openrouter.ejecutar`: (texto, sobre).

    `modelo` y `esfuerzo` se aceptan por compatibilidad y se ignoran: el modelo
    es `MODELO_TEXTO` (`ESTUDIO_GEMINI_MODELO_TEXTO` lo cambia). `sistema` se
    ignora igual que en llm_openrouter: la instruccion va entera como mensaje
    del usuario, para que el switch no cambie lo que cada fase manda.

    `imagenes` son rutas locales que se adjuntan como partes `inline_data`
    (para fases que miran imagenes, como la guia de estilo).
    """
    return _pedir(instruccion, max_tokens=None, para=para, imagenes=imagenes)


def escribiendo(instruccion, modelo=None, esfuerzo=None, tiempo_max_s=0,
                base_tiempo_s=600, herramientas_vetadas=(), avance=None,
                para="la llamada", que="la respuesta", carpetas=(),
                herramientas_permitidas=(), imagenes=None):
    """Como `cli_claude.escribiendo`/`llm_openrouter.escribiendo`: -> dict.

    Gemini no trunca la respuesta como el CLI, asi que no hace falta escribir
    a fichero: se pide con max_tokens amplio y se parsea el JSON de la
    respuesta con la misma funcion que usa el resto del sistema.
    """
    from . import comun

    texto, _sobre = _pedir(instruccion, max_tokens=MAX_TOKENS_TEXTO, para=para,
                           imagenes=imagenes)
    return comun.extraer_json(texto, que)


if __name__ == "__main__":
    # Comprobacion sin gastar: nunca llama a la API.
    clave = _clave()
    print(f"modelo de texto : {MODELO_TEXTO}")
    print(f"endpoint        : {API_URL.format(modelo=MODELO_TEXTO)}")
    if clave:
        print(f"clave           : encontrada (termina en ...{clave[-4:]})")
    else:
        print("clave           : FALTA. Pon GEMINI_API_KEY (o GOOGLE_API_KEY) "
              "en el entorno o en secretos/.env. Se saca gratis en "
              "aistudio.google.com")
