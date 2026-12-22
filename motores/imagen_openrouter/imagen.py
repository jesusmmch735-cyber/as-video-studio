"""
Motor de imagen sobre OpenRouter (google/gemini-2.5-flash-image, "Nano Banana").

Paradigma de referencias, en orden fijo porque el prompt las cita por posicion:

  1. ESTILO      laminas de estilo -> fija el lenguaje visual
  2. ESTRUCTURA  (no aplica aqui: OpenRouter no recibe blockout por separado)
  3. PERSONAJES  hojas de reparto  -> fija identidad entre planos
  4. CONTINUIDAD plano anterior ya generado -> fija paleta y elementos

La diferencia con gpt-image-2 (motores/imagen_openai) es la factura: a cada
plano se le adjuntan referencias de estilo, reparto y continuidad, y en
gpt-image-2 esas referencias se cobraban como tokens de entrada caros (el 87 %
del gasto). OpenRouter factura el importe REAL en `usage.cost`, y las
referencias de entrada de Nano Banana son mucho mas baratas.

API de OpenRouter (a diferencia del motor de OpenAI, que manda multipart):
se envia un JSON a POST /api/v1/images/generations con `input_references` como
`data:image/png;base64,...`, y se pide `response_format: b64_json`. La respuesta
trae `data[0].b64_json` y `usage` con el coste real.
"""
import base64
import hashlib
import json
import os
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor

import requests
from PIL import Image

API_URL = "https://openrouter.ai/api/v1/images/generations"
# Nano Banana 3: acepta hasta 14 imagenes de referencia, que es lo que el
# pipeline necesita (estilo + reparto + continuidad). El 2.5-flash-image clasico
# solo admite 3, insuficiente aqui. Precio: 0,00003 $/token de salida, ~0,034 $
# por imagen en 1K (verificado contra /api/v1/images/models).
MODELO = "google/gemini-nano-banana-3"

# Nano Banana no tiene niveles de calidad como gpt-image; la API devuelve el
# coste real en usage.cost y este numero es solo un respaldo por si no viniera.
PRECIO = {"low": 0.034, "medium": 0.034, "high": 0.034}

# La resolucion de salida. 1K es lo mas barato y basta para la prueba; se puede
# subir a 2K para mas nitidez (se paga por token de salida, asi que 2K ~= 2x).
RESOLUCION = "1K"

# OpenRouter y Gemini usan aspect_ratio, no size en pixeles.
TAMANOS = {"apaisado": "16:9", "cuadrado": "1:1", "vertical": "9:16"}

_gasto = {"usd": 0.0, "llamadas": 0}

# ------------------------------------------------------------------ claves
#
# La clave se lee por CONTRATO (una ruta y una forma) del almacen que escribe la
# pantalla de configuracion del Estudio (pasos/claves.py), y del .env, igual que
# hacen los demas motores. La carpeta de secretos se puede mover con
# ESTUDIO_SECRETOS.
CARPETA_SECRETOS = os.environ.get("ESTUDIO_SECRETOS") or os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "secretos")
RUTA_CLAVES = os.path.join(CARPETA_SECRETOS, "claves.json")
RUTA_ENV = os.path.join(CARPETA_SECRETOS, ".env")


def _del_almacen():
    if not os.path.exists(RUTA_CLAVES):
        return ""
    try:
        with open(RUTA_CLAVES, "r", encoding="utf-8-sig") as fh:
            datos = json.load(fh)
    except (OSError, ValueError):
        return ""
    ficha = datos.get("openrouter") if isinstance(datos, dict) else None
    if isinstance(ficha, dict):
        return str(ficha.get("clave") or "").strip()
    if isinstance(ficha, str):
        return ficha.strip()
    return ""


def _del_entorno():
    return (os.environ.get("OPENROUTER_API_KEY") or "").strip()


def _del_env():
    if not os.path.exists(RUTA_ENV):
        return ""
    with open(RUTA_ENV, "r", encoding="utf-8-sig") as fh:
        for linea in fh:
            m = re.match(r"^OPENROUTER_API_KEY=(.*)$", linea.strip())
            if m and m.group(1).strip():
                return m.group(1).strip()
    return ""


def cargar_api_key():
    """La clave nunca se pasa por linea de comandos: entorno, almacen o .env."""
    for valor in (_del_entorno(), _del_almacen(), _del_env()):
        if valor:
            return valor
    raise SystemExit(
        "No encuentro OPENROUTER_API_KEY. Ponla en la pantalla de Configuracion "
        f"(se guarda en {RUTA_CLAVES}), o en el entorno.")


# ------------------------------------------------------------------ normalizar
#
# Copiado de motores/imagen_openai/imagen.py: es identico y no depende del
# proveedor. Convierte una referencia a PNG RGBA (la API rechaza otros modos),
# la reduce a lado_max y escribe de forma atomica para que dos hilos que
# comparten una misma referencia no se lean a medias.

def normalizar(ruta, cache_dir, lado_max=1024):
    os.makedirs(cache_dir, exist_ok=True)
    nombre, extension = os.path.splitext(os.path.basename(ruta))
    firma = hashlib.sha1(os.path.normcase(os.path.abspath(ruta)).encode("utf-8"))
    destino = os.path.join(cache_dir, f"{nombre}__{firma.hexdigest()[:8]}{extension}")
    if _al_dia(destino, ruta):
        return destino
    img = Image.open(ruta).convert("RGBA")
    if max(img.size) > lado_max:
        escala = lado_max / max(img.size)
        img = img.resize((int(img.width * escala), int(img.height * escala)),
                         Image.LANCZOS)
    temporal = "%s.%d.%d.tmp" % (destino, os.getpid(),
                                 threading.get_ident() & 0xffff)
    img.save(temporal, "PNG")
    return _sustituir(temporal, destino, ruta)


ESPERAS_BLOQUEO = (0.1, 0.25, 0.5, 1.0)


def _sustituir(temporal, destino, origen):
    fallo = None
    for espera in ESPERAS_BLOQUEO + (0,):
        try:
            os.replace(temporal, destino)
            return destino
        except PermissionError as choque:
            fallo = choque
            if espera:
                time.sleep(espera)
    if _al_dia(destino, origen):
        try:
            os.remove(temporal)
        except OSError:
            pass
        return destino
    raise fallo


def _al_dia(destino, origen):
    try:
        return (os.path.exists(destino)
                and os.path.getmtime(destino) >= os.path.getmtime(origen))
    except OSError:
        return False


def _data_url(ruta):
    """Un fichero local como data:image/png;base64,... para input_references."""
    with open(ruta, "rb") as fh:
        crudo = fh.read()
    return "data:image/png;base64," + base64.b64encode(crudo).decode("ascii")


def _numero(valor):
    try:
        return float(valor)
    except (TypeError, ValueError):
        return None


def _texto_corto(respuesta):
    try:
        datos = respuesta.json()
        if isinstance(datos, dict) and datos.get("error"):
            error = datos["error"]
            if isinstance(error, dict) and error.get("message"):
                return str(error["message"])[:200]
            if isinstance(error, str):
                return error[:200]
    except ValueError:
        pass
    return (respuesta.text or "").strip()[:200]


def _espera(intento):
    """Backoff exponencial: 5, 10, 20, 40, 60, 60... segundos."""
    return min(5.0 * (2 ** max(0, intento)), 60.0)


def _a_png(crudo):
    """Lo que devuelva OpenRouter -> PNG RGBA. El pipeline espera PNG siempre.

    La URL firmada devuelve a veces JPEG (OpenRouter recodifica al almacenarla);
    aqui se normaliza a PNG para que aguas abajo (p6, el render) no toque un
    fichero .png con bytes de otra cosa.
    """
    import io

    if crudo[:4] == b"\x89PNG":
        return crudo
    img = Image.open(io.BytesIO(crudo)).convert("RGBA")
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


def _descargar(item):
    """La imagen generada: b64 inline o URL firmada (lo normal)."""
    if item.get("b64_json"):
        return _a_png(base64.b64decode(item["b64_json"]))
    url = item.get("url")
    if not url:
        raise RuntimeError("OpenRouter no devolvio ni imagen ni URL")
    try:
        r = requests.get(url, timeout=120)
    except requests.RequestException as fallo:
        raise RuntimeError(
            f"no se pudo descargar la imagen generada: {fallo}") from fallo
    if r.status_code != 200:
        raise RuntimeError(
            f"no se pudo descargar la imagen generada (HTTP {r.status_code})")
    return _a_png(r.content)


def generar(prompt, referencias, *, quality="low", tamano="apaisado",
            api_key=None, reintentos=10):
    """Genera una imagen y devuelve (png_bytes, meta). Mismo contrato que el
    motor de OpenAI: `quality` se acepta por compatibilidad (Nano Banana no
    tiene niveles) y `tamano` es 'apaisado' | 'cuadrado' | 'vertical'.

    Se pide `response_format: url` a proposito: la respuesta con la imagen en
    base64 pesa 1-2 MB y OpenRouter la corta a veces («Response ended
    prematurely»); con la URL firmada la respuesta es pequena y la imagen se
    baja aparte, que es mucho mas fiable.
    """
    referencias = list(referencias or [])
    faltan = [r for r in referencias if not os.path.exists(r)]
    if faltan:
        raise ValueError("estas imagenes de referencia no existen: "
                         + ", ".join(str(f) for f in faltan[:5]))

    clave = api_key or cargar_api_key()
    cabeceras = {"Authorization": f"Bearer {clave}",
                 "Content-Type": "application/json"}
    cuerpo = {
        "model": MODELO,
        "prompt": prompt,
        "aspect_ratio": TAMANOS.get(tamano, "16:9"),
        "resolution": RESOLUCION,
        "response_format": "url",
    }
    if referencias:
        cuerpo["input_references"] = [
            {"type": "image_url", "image_url": {"url": _data_url(r)}}
            for r in referencias]

    ultimo_error = None
    for intento in range(reintentos + 1):
        try:
            t0 = time.time()
            r = requests.post(API_URL, headers=cabeceras, json=cuerpo, timeout=600)
            segundos = time.time() - t0
        except requests.RequestException as fallo:
            ultimo_error = f"{type(fallo).__name__}: {fallo}"
            if intento < reintentos:
                time.sleep(_espera(intento))
                continue
            raise RuntimeError(f"no se ha podido hablar con OpenRouter: {fallo}") from fallo

        if r.status_code == 200:
            try:
                payload = r.json()
                item = payload["data"][0]
            except (ValueError, KeyError, IndexError) as fallo:
                raise RuntimeError(
                    f"respuesta inesperada de OpenRouter: {_texto_corto(r)}") from fallo
            png = _descargar(item)
            uso = payload.get("usage") or {}
            importe = _numero(uso.get("cost")) if "cost" in uso else None
            if importe is None:
                importe = PRECIO.get(quality, PRECIO["low"])
            _gasto["usd"] += importe
            _gasto["llamadas"] += 1
            return png, {"segundos": round(segundos, 1), "quality": quality,
                         "refs": len(referencias), "coste": importe,
                         "modelo": MODELO, "tamano": TAMANOS.get(tamano, "16:9"),
                         "usage": uso}

        ultimo_error = f"HTTP {r.status_code}: {_texto_corto(r)}"
        if r.status_code == 401:
            raise RuntimeError(
                "OpenRouter rechaza la clave (401). Revisala en Configuracion > "
                f"Claves. {ultimo_error}")
        if r.status_code == 402:
            raise RuntimeError(
                "la cuenta de OpenRouter se ha quedado sin credito (402). "
                "Recarga en openrouter.ai > Settings > Credits y retoma la "
                "generacion: lo ya generado NO se pierde ni se vuelve a pagar.")
        if r.status_code == 403:
            raise RuntimeError(
                "la clave de OpenRouter ha agotado su limite de gasto (403). "
                f"Sube el limite de la key o recarga. {ultimo_error}")
        if r.status_code == 429 and intento < reintentos:
            time.sleep(_espera(intento))
            continue
        if r.status_code in (500, 502, 503, 504) and intento < reintentos:
            time.sleep(_espera(intento))
            continue
        break

    raise RuntimeError(ultimo_error)


def generar_lote(trabajos, *, concurrencia=4):
    """Ejecuta trabajos en paralelo. Cada trabajo es un dict con 'prompt',
    'referencias', 'destino' y opcionalmente 'quality' y 'tamano'.

    Devuelve la lista de resultados en el mismo orden. Un fallo no tumba el
    lote: se registra y los demas siguen.
    """
    def uno(trabajo):
        try:
            png, meta = generar(trabajo["prompt"], trabajo["referencias"],
                                quality=trabajo.get("quality", "low"),
                                tamano=trabajo.get("tamano", "apaisado"))
        except Exception as exc:
            return {"id": trabajo.get("id"), "error": str(exc)}
        os.makedirs(os.path.dirname(trabajo["destino"]), exist_ok=True)
        with open(trabajo["destino"], "wb") as fh:
            fh.write(png)
        return {"id": trabajo.get("id"), "destino": trabajo["destino"], **meta}

    with ThreadPoolExecutor(max_workers=concurrencia) as pool:
        return list(pool.map(uno, trabajos))


def gasto():
    return dict(_gasto, usd=round(_gasto["usd"], 4))
