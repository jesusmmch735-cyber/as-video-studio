"""
Motor de imagen sobre Cloudflare Workers AI (FLUX).

MISMO CONTRATO que motores/imagen_openrouter/imagen.py, para que p6_assets lo
use sin tocar una linea:

    png, meta = generar(prompt, referencias, quality="low", tamano="apaisado")
    ruta       = normalizar(ruta, cache_dir)
    lista      = generar_lote(trabajos)
    cuenta     = gasto()

La gran diferencia con OpenRouter es de CAPACIDAD, no de forma: cada modelo de
Workers AI tiene su propio canal de entrada, asi que lo que se envia depende
del modelo elegido (ver PERFILES):

  - @cf/black-forest-labs/flux-1-schnell (EL POR DEFECTO): su schema publicado
    es CERRADO (additionalProperties: false) y solo admite `prompt` y `steps`
    (tope 8). NI `width`/`height` NI `seed` NI imagenes de entrada: mandarlos
    devuelve un 400. Consecuencias:

      * `tamano` SE IGNORA: schnell devuelve ~1024x1024 pidas lo que pidas. Si
        el formato del video es vertical, los planos salen cuadrados y hay que
        recortar aguas abajo (o cambiar de modelo).
      * `referencias` SE IGNORAN: no hay input_references. El estilo y la
        continuidad se fuerzan por PROMPT, no por imagen adjunta.
      * `quality` se traduce a `steps`: low=4, medium=6, high=8.

  - @cf/leonardo/lucid-origin: JSON tambien, pero SI admite width/height
    (<=2500) y seed. No acepta imagenes de entrada tampoco: las referencias se
    siguen ignorando. Cambiar con ESTUDIO_IMAGEN_CF_MODELO.

  - @cf/black-forest-labs/flux-2-dev: el UNICO con referencias de verdad
    (input_image_0..3, binario, 512x512 por entrada). Y la trampa: pide
    multipart/form-data SIEMPRE, incluso sin adjuntos -- un JSON a pelo
    devuelve error. Mas lento y mas caro que schnell.

CUALQUIER OTRO MODELO por ESTUDIO_IMAGEN_CF_MODELO cae en el perfil generico:
JSON con prompt+steps+width+height+seed. Si su schema es cerrado como el de
schnell, el 400 lo dira claro.

La respuesta: JSON {"result": {"image": "<base64>"}, "success": true} con la
imagen en JPEG -- se normaliza a PNG RGBA como hace el motor de OpenRouter. Si
un modelo devolviera el binario directamente (content-type image/*), tambien
se recoge.

EL COSTE SE MIDE EN NEURONAS, no en tokens ni en dolares por llamada: la
cabecera `cf-ai-neurons` de cada respuesta dice lo que se ha cobrado (~326
neuronas una schnell de 1024x1024 a 4 pasos; 10.000 neuronas/dia gratis, y de
pago ~0,011 $/1.000 neuronas). El importe va en meta["coste"] y en
meta["usage"]["cost"] para que el medidor lo pueda leer igual que el
`usage.cost` de OpenRouter, y las neuronas quedan en meta["usage"]["neuronas"]
para el dia que haya un reportador propio.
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

API_URL = ("https://api.cloudflare.com/client/v4/accounts/"
           "{cuenta}/ai/run/{modelo}")

# El modelo se elige con ESTUDIO_IMAGEN_CF_MODELO. Candidatos medidos arriba;
# schnell es el rapido y barato de la casa.
MODELO = (os.environ.get("ESTUDIO_IMAGEN_CF_MODELO")
          or "@cf/black-forest-labs/flux-1-schnell")

# Lo que cada modelo admite DE VERDAD (sus schemas publicados, nov-2026).
# "envio": json|multipart. "referencias": cuantas input_image_* acepta.
# "medida"/"semilla": si admite width/height/seed sin devolver 400.
# "pasos": traduccion de `quality` a `steps` dentro de su tope.
PERFILES = {
    "@cf/black-forest-labs/flux-1-schnell": {
        "envio": "json", "referencias": 0,
        "medida": False, "semilla": False,
        "pasos": {"low": 4, "medium": 6, "high": 8},
        # Su schema dice `prompt` <= 2048 y el servicio lo exige: 400 si no.
        # Va un poco por debajo: el tope cuenta bytes UTF-8 y las tildes del
        # texto narrado crecen, asi que 2048 caracteres pueden no caber.
        "prompt_max": 1950,
    },
    "@cf/leonardo/lucid-origin": {
        "envio": "json", "referencias": 0,
        "medida": True, "semilla": True,
        "pasos": {"low": 18, "medium": 24, "high": 32},
    },
    "@cf/black-forest-labs/flux-2-dev": {
        "envio": "multipart", "referencias": 4,
        "medida": True, "semilla": True,
        "pasos": {"low": 20, "medium": 25, "high": 32},
    },
}
#: Un modelo no listado se trata como uno con schema abierto por JSON. Si no
#: lo es, su 400 vendra con el mensaje del propio servicio.
PERFIL_GENERICO = {"envio": "json", "referencias": 0,
                   "medida": True, "semilla": True,
                   "pasos": {"low": 4, "medium": 12, "high": 25}}

#: Cuantas imagenes de referencia admite el modelo ACTIVO. `p6_assets` lo lee
#: para decidir si el prompt lleva citas a «reference image N»: con un motor
#: que no las admite (schnell: 0) esas frases son texto muerto y confuso --
#: describen imagenes que el modelo no ve.
REFERENCIAS_MAX = PERFILES.get(MODELO, PERFIL_GENERICO).get("referencias", 0)

# Respaldo por si la respuesta no trae la cabecera cf-ai-neurons: la cuenta se
# hace con neuronas, no con esta tabla.
NEURON_USD = 0.011 / 1000.0          # tarifa pay-as-you-go publicada
PRECIO = {"low": 0.004, "medium": 0.008, "high": 0.015}

# Pixeles para los modelos que SI admiten medida. Multiplos de 8 y dentro del
# rango comun (flux-2-dev: 256..1920; lucid-origin: <=2500).
TAMANOS = {"apaisado": (1344, 768), "cuadrado": (1024, 1024),
           "vertical": (768, 1344)}

#: Las entradas de flux-2-dev son 512x512: mandarlas mas grandes es bytes que
#: la API redimensiona o rechaza.
LADO_ENTRADA = 512

_gasto = {"usd": 0.0, "llamadas": 0, "neuronas": 0}

# ------------------------------------------------------------------ claves
#
# Por contrato con el almacen que escribe la pantalla de configuracion
# (pasos/claves.py) y con el .env, igual que los demas motores. La carpeta se
# mueve con ESTUDIO_SECRETOS. Cloudflare pide DOS valores --el id de la cuenta
# va en la propia URL-- y en claves.json se guardan juntos:
#   "cloudflare": {"cuenta": "<account_id>", "clave": "<api_token>"}
CARPETA_SECRETOS = os.environ.get("ESTUDIO_SECRETOS") or os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "secretos")
RUTA_CLAVES = os.path.join(CARPETA_SECRETOS, "claves.json")
RUTA_ENV = os.path.join(CARPETA_SECRETOS, ".env")

# ---------------------------------------------------------------- presupuesto
#
# El tier gratis de Workers AI son 10.000 neuronas al dia, que se renuevan. El
# freno va AQUI --el sitio por el que pasan TODAS las llamadas del motor-- y en
# fichero, para que reiniciar el servicio no lo ponga a cero. Cuando se agota,
# la llamada FALLA EN SECO: no hay plan B de pago al que saltar en silencio.
LIMITE_NEURONAS_DIA = float(
    os.environ.get("ESTUDIO_CF_MAX_NEURONAS_DIA") or 9000)
RUTA_NEURONAS = os.path.join(CARPETA_SECRETOS, "neuronas_hoy.json")
_NEURONAS_LOCK = threading.Lock()

#: Lo que se reserva ANTES de llamar (alto a proposito: medido, schnell cobra
#: ~173; mejor frenar de mas que de menos). Al volver se descuenta lo real.
NEURONAS_ESTIMADAS = {
    "@cf/black-forest-labs/flux-1-schnell": 200.0,
    "@cf/leonardo/lucid-origin": 700.0,
    "@cf/black-forest-labs/flux-2-dev": 700.0,
}


def neuronas_gastadas_hoy():
    """Las neuronas cobradas HOY segun el contador en disco."""
    try:
        with open(RUTA_NEURONAS, "r", encoding="utf-8") as fh:
            datos = json.load(fh)
    except (OSError, ValueError):
        return 0.0
    if datos.get("fecha") != time.strftime("%Y-%m-%d"):
        return 0.0
    return _numero(datos.get("neuronas")) or 0.0


def _contar_neuronas(cobradas):
    """Suma al contador del dia lo que la llamada ha costado DE VERDAD."""
    with _NEURONAS_LOCK:
        gastadas = neuronas_gastadas_hoy() + float(cobradas or 0.0)
        os.makedirs(CARPETA_SECRETOS, exist_ok=True)
        temporal = RUTA_NEURONAS + ".tmp"
        with open(temporal, "w", encoding="utf-8") as fh:
            json.dump({"fecha": time.strftime("%Y-%m-%d"),
                       "neuronas": gastadas}, fh)
        os.replace(temporal, RUTA_NEURONAS)


RUTA_LIMITE = os.path.join(CARPETA_SECRETOS, "limite_neuronas.txt")


def limite_neuronas_dia():
    """El tope del dia. `secretos/limite_neuronas.txt` manda sobre el entorno:
    se puede mover con el servicio en marcha, sin cortar un render."""
    try:
        with open(RUTA_LIMITE, "r", encoding="utf-8") as fh:
            return float(fh.read().strip())
    except (OSError, ValueError):
        return LIMITE_NEURONAS_DIA


def _exigir_presupuesto():
    """Falla ANTES de llamar si la imagen ya no cabe en el presupuesto del dia."""
    estimada = NEURONAS_ESTIMADAS.get(MODELO, 700.0)
    gastadas = neuronas_gastadas_hoy()
    tope = limite_neuronas_dia()
    if gastadas + estimada > tope:
        raise RuntimeError(
            f"presupuesto diario de neuronas agotado ({gastadas:.0f} de "
            f"{tope:.0f}; esta imagen estima {estimada:.0f}). "
            "El tier gratis se renueva manana y NO hay proveedor de respaldo "
            "de pago: la tanda se reanuda cuando toque.")


def _del_almacen():
    """(cuenta, token) de claves.json, o (None, None) si no hay ficha."""
    if not os.path.exists(RUTA_CLAVES):
        return None, None
    try:
        with open(RUTA_CLAVES, "r", encoding="utf-8-sig") as fh:
            datos = json.load(fh)
    except (OSError, ValueError):
        return None, None
    ficha = datos.get("cloudflare") if isinstance(datos, dict) else None
    if isinstance(ficha, dict):
        cuenta = str(ficha.get("cuenta") or ficha.get("account_id") or "").strip()
        token = str(ficha.get("clave") or ficha.get("token") or "").strip()
        return cuenta or None, token or None
    if isinstance(ficha, str):
        return None, ficha.strip() or None          # solo el token
    return None, None


def _del_entorno():
    cuenta = (os.environ.get("CLOUDFLARE_ACCOUNT_ID") or "").strip()
    token = (os.environ.get("CLOUDFLARE_API_TOKEN") or "").strip()
    return cuenta or None, token or None


def _del_env():
    cuenta = token = None
    if not os.path.exists(RUTA_ENV):
        return None, None
    with open(RUTA_ENV, "r", encoding="utf-8-sig") as fh:
        for linea in fh:
            trozo = linea.strip()
            m = re.match(r"^CLOUDFLARE_ACCOUNT_ID=(.*)$", trozo)
            if m and m.group(1).strip():
                cuenta = m.group(1).strip()
            m = re.match(r"^CLOUDFLARE_API_TOKEN=(.*)$", trozo)
            if m and m.group(1).strip():
                token = m.group(1).strip()
    return cuenta, token


def cargar_credenciales():
    """(cuenta, token). La clave nunca se pasa por linea de comandos."""
    cuenta, token = None, None
    for par in (_del_entorno(), _del_almacen(), _del_env()):
        cuenta = cuenta or par[0]
        token = token or par[1]
    if cuenta and token:
        return cuenta, token
    faltan = []
    if not cuenta:
        faltan.append("CLOUDFLARE_ACCOUNT_ID")
    if not token:
        faltan.append("CLOUDFLARE_API_TOKEN")
    raise SystemExit(
        f"No encuentro {' ni '.join(faltan)}. Ponlos en la pantalla de "
        f"Configuracion (se guardan en {RUTA_CLAVES}) o en {RUTA_ENV}, o en "
        "el entorno.")


def cargar_api_key():
    """El token, por paridad de nombre con los otros motores."""
    return cargar_credenciales()[1]


# ------------------------------------------------------------------ normalizar
#
# Copiado de motores/imagen_openrouter/imagen.py: es identico y no depende del
# proveedor. Convierte una referencia a PNG RGBA, la reduce a lado_max y
# escribe de forma atomica para que dos hilos que comparten una misma
# referencia no se lean a medias.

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


def _numero(valor):
    try:
        return float(valor)
    except (TypeError, ValueError):
        return None


def _texto_corto(respuesta):
    """El mensaje del error de Cloudflare: {"errors":[{"code","message"}]}."""
    try:
        datos = respuesta.json()
        if isinstance(datos, dict):
            errores = datos.get("errors")
            if isinstance(errores, list) and errores:
                partes = []
                for error in errores[:3]:
                    if isinstance(error, dict):
                        partes.append(str(error.get("message")
                                            or error.get("code") or ""))
                    else:
                        partes.append(str(error))
                texto = "; ".join(p for p in partes if p)
                if texto:
                    return texto[:200]
    except ValueError:
        pass
    return (respuesta.text or "").strip()[:200]


def _espera(intento, respuesta=None):
    """Backoff exponencial: 5, 10, 20, 40, 60, 60... segundos.

    Si la API trae Retry-After manda lo que diga, dentro de un tope sensato:
    la ventana de Cloudflare se mide en minutos, no en horas.
    """
    if respuesta is not None:
        pedida = _numero(respuesta.headers.get("retry-after"))
        if pedida is not None and 0 < pedida <= 300:
            return pedida
    return min(5.0 * (2 ** max(0, intento)), 60.0)


def _a_png(crudo):
    """Lo que devuelva Workers AI -> PNG RGBA. El pipeline espera PNG siempre.

    flux devuelve JPEG en base64; si algun dia otro modelo devuelve PNG o el
    binario a pelo, aqui se normaliza igual: aguas abajo (p6, el render) no
    toca un fichero .png con bytes de otra cosa.
    """
    import io

    if crudo[:4] == b"\x89PNG":
        return crudo
    img = Image.open(io.BytesIO(crudo)).convert("RGBA")
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


def _png_de_entrada(ruta, lado=LADO_ENTRADA):
    """Una referencia como PNG bytes del lado que pide el modelo (flux-2-dev).

    Las entradas de flux-2-dev son 512x512: mandar los ~1024 de `normalizar`
    es el doble de bytes por referencia para que Cloudflare las reescale.
    """
    import io

    img = Image.open(ruta).convert("RGBA")
    if max(img.size) > lado:
        escala = lado / max(img.size)
        img = img.resize((max(1, int(img.width * escala)),
                          max(1, int(img.height * escala))), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


def _peticion(perfil, prompt, referencias, pasos, tamano, seed):
    """(kwargs para requests.post, cuantas referencias viajaron).

    flux-2-dev pide multipart/form-data SIEMPRE --tambien sin adjuntos-- y las
    referencias van como ficheros binarios input_image_0..3. El resto va en
    JSON con solo los campos que su schema admite: el de schnell es cerrado y
    un campo de mas es un 400.
    """
    ancho, alto = TAMANOS.get(tamano, TAMANOS["apaisado"])
    if perfil["envio"] == "multipart":
        campos = {"prompt": prompt, "steps": str(pasos),
                  "width": str(ancho), "height": str(alto)}
        if seed is not None:
            campos["seed"] = str(seed)
        ficheros = {}
        enviadas = 0
        for indice, ruta in enumerate(referencias[:perfil["referencias"]]):
            ficheros[f"input_image_{indice}"] = (
                os.path.basename(ruta) or f"ref{indice}.png",
                _png_de_entrada(ruta), "image/png")
            enviadas += 1
        return {"data": campos, "files": ficheros or None}, enviadas
    cuerpo = {"prompt": prompt, "steps": pasos}
    if perfil["medida"]:
        cuerpo["width"], cuerpo["height"] = ancho, alto
    if perfil["semilla"] and seed is not None:
        cuerpo["seed"] = seed
    return {"json": cuerpo}, 0


def _imagen_de(payload, respuesta):
    """Los PNG bytes de una respuesta buena, venga como venga."""
    tipo = (respuesta.headers.get("content-type") or "").lower()
    if tipo.startswith("image/"):
        return _a_png(respuesta.content)
    resultado = payload.get("result") if isinstance(payload, dict) else None
    if isinstance(payload, dict) and payload.get("success") is False:
        raise RuntimeError(f"Cloudflare devolvio success=false: "
                           f"{_texto_corto(respuesta)}")
    b64 = (resultado or {}).get("image") if isinstance(resultado, dict) else None
    if not b64:
        raise RuntimeError(f"respuesta inesperada de Cloudflare: "
                           f"{_texto_corto(respuesta)}")
    try:
        return _a_png(base64.b64decode(b64))
    except (ValueError, TypeError) as fallo:
        raise RuntimeError("Cloudflare devolvio una imagen que no es base64 "
                           f"valido: {fallo}") from fallo


def _cortar_prompt(prompt, limite):
    """Recorta un prompt al tope del modelo conservando cabeza y cola.

    El prompt de un plano lleva en el medio las frases que citan las imagenes
    de referencia («reference image 3 shows...») -- texto muerto para un
    modelo que NO admite referencias, como schnell. La cabeza trae la guia de
    estilo y las reglas de la casa; la cola trae la escena, el encuadre y el
    feedback del revisor, que es lo que mas pesa en la atencion del modelo.
    Cortar el medio es lo que menos dibujo pierde.
    """
    if len(prompt.encode("utf-8")) <= limite:
        return prompt
    cabeza = prompt[: int(limite * 0.6)].rsplit(" ", 1)[0]
    cola_n = limite - len(cabeza) - 6
    if cola_n <= 0:
        recorte = prompt[:limite]
    else:
        cola = prompt[-cola_n:].split(" ", 1)[-1]
        recorte = cabeza + " ... " + cola
    # Segundo paso por bytes: las tildes hacen que 1950 caracteres pesen mas
    # que 1950 bytes, y el servicio cuenta bytes.
    while len(recorte.encode("utf-8")) > limite:
        recorte = recorte[: int(len(recorte) * 0.97)].rsplit(" ", 1)[0]
    return recorte


def generar(prompt, referencias, *, quality="low", tamano="apaisado",
            api_key=None, seed=None, reintentos=10):
    """Genera una imagen y devuelve (png_bytes, meta). Contrato de OpenRouter.

    `quality` se traduce a `steps` del modelo (schnell: 4/6/8). `tamano` es
    'apaisado' | 'cuadrado' | 'vertical' y se honra SOLO si el modelo admite
    width/height (schnell NO: devuelve ~1024x1024). `referencias` viajan SOLO
    si el modelo las admite (flux-2-dev: hasta 4 como input_image_N; schnell
    y lucid-origin las ignoran -- el estilo se fuerza por prompt).

    `api_key` acepta, por compatibilidad, una cadena con el token (la cuenta
    sale del almacen igualmente), un dict {"cuenta","clave"} o una tupla
    (cuenta, token). `seed` solo se envia a los modelos que lo admiten.
    """
    perfil = PERFILES.get(MODELO, PERFIL_GENERICO)
    pasos = perfil["pasos"].get(quality, perfil["pasos"]["low"])

    referencias = list(referencias or [])
    faltan = [r for r in referencias if not os.path.exists(r)]
    if faltan:
        raise ValueError("estas imagenes de referencia no existen: "
                         + ", ".join(str(f) for f in faltan[:5]))
    if referencias and not perfil["referencias"]:
        referencias_efectivas = []
    else:
        referencias_efectivas = referencias

    if api_key is None:
        cuenta, token = cargar_credenciales()
    elif isinstance(api_key, (tuple, list)) and len(api_key) == 2:
        cuenta, token = api_key
    elif isinstance(api_key, dict):
        cuenta = api_key.get("cuenta") or api_key.get("account_id")
        token = api_key.get("clave") or api_key.get("token")
    else:
        cuenta, _ = cargar_credenciales()
        token = str(api_key)
    cuenta, token = str(cuenta or "").strip(), str(token or "").strip()
    if not (cuenta and token):
        raise SystemExit("faltan credenciales de Cloudflare: cuenta y token")
    _exigir_presupuesto()

    limite_prompt = perfil.get("prompt_max")
    if limite_prompt:
        prompt = _cortar_prompt(prompt, limite_prompt)

    url = API_URL.format(cuenta=cuenta, modelo=MODELO)
    cabeceras = {"Authorization": f"Bearer {token}"}
    kwargs, enviadas = _peticion(perfil, prompt, referencias_efectivas,
                                 pasos, tamano, seed)
    if kwargs.get("json") is not None:
        cabeceras["Content-Type"] = "application/json"

    ultimo_error = None
    for intento in range(reintentos + 1):
        try:
            t0 = time.time()
            r = requests.post(url, headers=cabeceras, timeout=600, **kwargs)
            segundos = time.time() - t0
        except requests.RequestException as fallo:
            ultimo_error = f"{type(fallo).__name__}: {fallo}"
            if intento < reintentos:
                time.sleep(_espera(intento))
                continue
            raise RuntimeError(
                f"no se ha podido hablar con Cloudflare: {fallo}") from fallo

        if r.status_code == 200:
            try:
                payload = r.json()
            except ValueError:
                payload = {}
            png = _imagen_de(payload, r)
            neuronas = _numero(r.headers.get("cf-ai-neurons"))
            if neuronas is None and isinstance(payload, dict):
                neuronas = _numero((payload.get("result") or {}).get("neurons"))
            uso = {}
            if isinstance(payload, dict):
                crudo = payload.get("usage") \
                    or (payload.get("result") or {}).get("usage")
                if isinstance(crudo, dict):
                    uso = dict(crudo)
            if neuronas is not None:
                uso["neuronas"] = neuronas
                importe = round(neuronas * NEURON_USD, 6)
            else:
                importe = PRECIO.get(quality, PRECIO["low"])
            uso["cost"] = importe     # la misma llave que usa OpenRouter
            _gasto["usd"] += importe
            _gasto["llamadas"] += 1
            _gasto["neuronas"] += neuronas or 0
            # Si no vino la cabecera se cuenta la estimacion: frenar de mas.
            _contar_neuronas(neuronas if neuronas is not None
                             else NEURONAS_ESTIMADAS.get(MODELO, 700.0))
            return png, {"segundos": round(segundos, 1), "quality": quality,
                         "refs": len(referencias), "refs_enviadas": enviadas,
                         "coste": importe, "modelo": MODELO,
                         "tamano": ("%dx%d" % TAMANOS.get(
                             tamano, TAMANOS["apaisado"]))
                         if perfil["medida"] else tamano,
                         "usage": uso}

        ultimo_error = f"HTTP {r.status_code}: {_texto_corto(r)}"
        if r.status_code in (400, 404, 413, 422):
            # peticion mal formada o modelo desconocido: reintentar no cambia
            # nada, y un schema cerrado como el de schnell devuelve justo esto
            raise RuntimeError(ultimo_error)
        if r.status_code == 401:
            raise RuntimeError(
                "Cloudflare rechaza el token (401). Revisalo en Configuracion "
                f"> Claves. {ultimo_error}")
        if r.status_code == 403:
            raise RuntimeError(
                "el token de Cloudflare no tiene permiso de Workers AI sobre "
                "esa cuenta (403): crea uno con el permiso 'Workers AI' o "
                f"revisa el account id. {ultimo_error}")
        if r.status_code == 429 and intento < reintentos:
            time.sleep(_espera(intento, r))
            continue
        if r.status_code in (500, 502, 503, 504) and intento < reintentos:
            time.sleep(_espera(intento, r))
            continue
        break

    raise RuntimeError(ultimo_error)


def generar_lote(trabajos, *, concurrencia=4):
    """Ejecuta trabajos en paralelo. Cada trabajo es un dict con 'prompt',
    'referencias', 'destino' y opcionalmente 'quality', 'tamano' y 'seed'.

    Devuelve la lista de resultados en el mismo orden. Un fallo no tumba el
    lote: se registra y los demas siguen.
    """
    def uno(trabajo):
        try:
            png, meta = generar(trabajo["prompt"], trabajo["referencias"],
                                quality=trabajo.get("quality", "low"),
                                tamano=trabajo.get("tamano", "apaisado"),
                                seed=trabajo.get("seed"))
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


if __name__ == "__main__":
    # Sin llamar a la API: solo dice que falta para poder generar.
    print(f"modelo:      {MODELO}  (ESTUDIO_IMAGEN_CF_MODELO)")
    print(f"endpoint:    {API_URL.format(cuenta='<cuenta>', modelo=MODELO)}")
    try:
        cuenta, token = cargar_credenciales()
        print(f"credenciales: cuenta …{cuenta[-4:]}, token …{token[-4:]}")
    except SystemExit as fallo:
        print(f"credenciales: FALTAN -- {fallo}")
    perfil = PERFILES.get(MODELO, PERFIL_GENERICO)
    print(f"perfil:      {perfil}")
    if not perfil["referencias"]:
        print("ojo:         este modelo NO admite imagenes de referencia; "
              "el estilo se fuerza por prompt")
    if not perfil["medida"]:
        print("ojo:         este modelo NO admite width/height; 'tamano' "
              "se ignora y la salida es ~1024x1024")
