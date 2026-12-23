"""
Motor de voz: edge-tts (voces neurales de Microsoft), gratis y sin clave.

Sustituye a voz_cartesia en la migracion. La diferencia que importa: edge-tts
NO devuelve marcas de tiempo por palabra (Cartesia las daba por SSE). Quien lo
usa recupera las marcas de dos formas:
  - p4_voz reparte las palabras proporcionalmente a la duracion real, o
  - (mas adelante) una transcripcion local con faster-whisper.

Todo lo demas --espaciar silencios, repartir palabras entre bloques-- es lo
mismo que hacia Cartesia: son funciones puras sobre el wav y las marcas, copiadas
de voz_cartesia/voz.py para que el contrato no cambie.

edge-tts devuelve mp3; se convierte a wav mono s16le con ffmpeg.
"""
import asyncio
import os
import re
import shutil
import subprocess
import tempfile

#: Frecuencia de muestreo a la que se normaliza el audio de edge-tts.
SR = 24000

#: Voces por idioma. Son voces publicas de edge-tts (nombres estables).
VOCES = {
    "es": {"id": "es-ES-ElviraNeural", "nombre": "Elvira (es-ES)"},
    "en": {"id": "en-US-GuyNeural", "nombre": "Guy (en-US)"},
}


def _ffmpeg():
    puesto = (os.environ.get("ESTUDIO_FFMPEG") or "").strip().strip('"')
    if puesto and os.path.exists(puesto):
        return puesto
    ruta = shutil.which("ffmpeg")
    if ruta:
        return ruta
    raise RuntimeError("no se encuentra ffmpeg: instalalo o pon ESTUDIO_FFMPEG "
                       "con la ruta del ejecutable")


def _velocidad_edge(velocidad):
    """Cartesia usa slow/normal/fast; edge-tts usa un porcentaje de rate."""
    texto = str(velocidad or "").strip().lower()
    if texto in ("slow", "lenta", "lento"):
        return "-10%"
    if texto in ("fast", "rapida", "rapido"):
        return "+10%"
    return "+0%"


def _mp3_a_pcm(mp3):
    temporal = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as fh:
            fh.write(mp3)
            temporal = fh.name
        orden = [_ffmpeg(), "-y", "-i", temporal,
                 "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"]
        proc = subprocess.run(orden, capture_output=True)
        if proc.returncode != 0:
            raise RuntimeError("ffmpeg no pudo convertir el audio de edge-tts: "
                               + proc.stderr.decode("utf-8", "replace")[:300])
        return proc.stdout
    finally:
        if temporal and os.path.exists(temporal):
            os.remove(temporal)


def sintetizar_con_marcas(texto, voz, idioma="es", velocidad=None):
    """edge-tts: texto -> (wav_bytes, duracion, palabras [{w, s, e}]).

    Las marcas son las REALES del servicio (`WordBoundary`, en unidades de
    100 ns), no un reparto proporcional: con marcas estimadas `espaciar` metia
    el silencio entre bloques a mitad de una palabra y la voz se oia cortada.
    `voz` es el nombre de voz de edge-tts ('es-ES-ElviraNeural'). No pide clave
    y no cuesta dinero.
    """
    import edge_tts

    rate = _velocidad_edge(velocidad)

    async def _correr():
        com = edge_tts.Communicate(texto, voz, rate=rate, boundary="WordBoundary")
        datos = bytearray()
        marcas = []
        async for chunk in com.stream():
            tipo = chunk.get("type")
            if tipo == "audio":
                datos.extend(chunk["data"])
            elif tipo == "WordBoundary":
                s = chunk["offset"] / 1e7
                marcas.append({"w": chunk["text"], "s": round(s, 3),
                               "e": round(s + chunk["duration"] / 1e7, 3)})
        return bytes(datos), marcas

    try:
        mp3, marcas = asyncio.run(_correr())
    except Exception as fallo:
        raise RuntimeError(f"edge-tts no ha podido sintetizar: {fallo}") from fallo
    if not mp3:
        raise RuntimeError("edge-tts devolvio la toma sin audio")
    pcm = _mp3_a_pcm(mp3)
    if not pcm:
        raise RuntimeError("ffmpeg no pudo convertir el audio de edge-tts")
    return wav_desde_pcm(pcm), len(pcm) / (SR * 2), marcas


def sintetizar(texto, voz, idioma="es", velocidad=None):
    """edge-tts: texto -> (wav_bytes, duracion), sin las marcas."""
    wav, duracion, _ = sintetizar_con_marcas(texto, voz, idioma, velocidad)
    return wav, duracion


# ------------------------------------------------------ funciones puras
#
# Copiadas de voz_cartesia/voz.py: no dependen del proveedor y las usa p4_voz.

def wav_desde_pcm(pcm):
    """Cabecera WAV PCM s16le mono sobre PCM crudo."""
    import struct
    cabecera = b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVE"
    cabecera += b"fmt " + struct.pack("<IHHIIHH", 16, 1, 1, SR, SR * 2, 2, 16)
    cabecera += b"data" + struct.pack("<I", len(pcm))
    return cabecera + pcm


def _normalizar(palabra):
    return re.sub(r"[^\wáéíóúüñ]", "", palabra.lower())


def _repartir_palabras(escenas, palabras):
    """Asigna a cada escena el tramo de palabras que le corresponde.

    Igual que en Cartesia: se recorre la lista de palabras y se consumen las de
    cada escena, comparando normalizado con una ventana de tolerancia.
    """
    reparto = {}
    i = 0
    for escena in escenas:
        esperadas = [_normalizar(p) for p in (escena.get("narracion") or "").split()]
        esperadas = [p for p in esperadas if p]
        tramo = []
        for esperada in esperadas:
            j = i
            while j < min(i + 3, len(palabras)):
                if _normalizar(palabras[j]["w"]) == esperada:
                    break
                j += 1
            if j < min(i + 3, len(palabras)):
                tramo.extend(palabras[i:j + 1])
                i = j + 1
            elif i < len(palabras):
                tramo.append(palabras[i])
                i += 1
        reparto[escena["id"]] = tramo
    if i < len(palabras) and reparto:
        ultimo = [e["id"] for e in escenas if (e.get("narracion") or "").strip()]
        if ultimo:
            reparto[ultimo[-1]].extend(palabras[i:])
    return reparto


def _pcm_de_wav(wav):
    return wav[44:]


FUNDIDO_MS = 12


def _relleno_de_sala(pcm, desde_seg, hasta_seg, duracion):
    """Ruido de sala para rellenar un hueco, sacado de la propia pausa."""
    bytes_por_seg = SR * 2
    necesarios = int(duracion * bytes_por_seg) & ~1
    if necesarios <= 0:
        return b""
    ancho = max(0.0, hasta_seg - desde_seg)
    if ancho < 0.04:
        return b"\x00" * necesarios
    toma = min(0.2, ancho * 0.8)
    centro = (desde_seg + hasta_seg) / 2.0
    ini = int((centro - toma / 2) * bytes_por_seg) & ~1
    fin = (ini + (int(toma * bytes_por_seg) & ~1))
    semilla = pcm[max(0, ini):min(len(pcm), fin)]
    if len(semilla) < 4:
        return b"\x00" * necesarios
    reverso = semilla[::-1]
    reverso = b"".join(reverso[i:i + 2][::-1] for i in range(0, len(reverso) - 1, 2))
    trozos, largo, vuelta = [], 0, 0
    while largo < necesarios:
        pieza = semilla if vuelta % 2 == 0 else reverso
        trozos.append(pieza)
        largo += len(pieza)
        vuelta += 1
    relleno = bytearray(b"".join(trozos)[:necesarios])
    muestras = FUNDIDO_MS * SR // 1000
    for i in range(min(muestras, len(relleno) // 2)):
        factor = i / muestras
        for pos in (i * 2, len(relleno) - 2 - i * 2):
            valor = int.from_bytes(relleno[pos:pos + 2], "little", signed=True)
            relleno[pos:pos + 2] = int(valor * factor).to_bytes(2, "little", signed=True)
    return bytes(relleno)


def _punto_mas_callado(pcm, desde_seg, hasta_seg, holgura=0.12, ventana=0.01):
    """El instante mas silencioso entre dos palabras, donde cortar sin oirse.

    Las marcas pueden venir algo desviadas (el mp3 trae retardo de codificador,
    y sin marcas reales son una estimacion): cortar en el punto medio a ciegas
    puede partir una silaba. Se busca la ventana de 10 ms de menos energia en
    el hueco, ampliado `holgura` por cada lado.
    """
    bytes_por_seg = SR * 2
    paso = max(2, int(ventana * bytes_por_seg) & ~1)
    ini = max(0, int((desde_seg - holgura) * bytes_por_seg) & ~1)
    fin = min(len(pcm) - paso, int((hasta_seg + holgura) * bytes_por_seg) & ~1)
    mejor, mejor_pos = None, None
    for pos in range(ini, max(ini, fin), paso):
        trozo = pcm[pos:pos + paso]
        muestras = [int.from_bytes(trozo[i:i + 2], "little", signed=True)
                    for i in range(0, len(trozo) - 1, 2)]
        energia = sum(m * m for m in muestras)
        if mejor is None or energia < mejor:
            mejor, mejor_pos = energia, pos + paso // 2
    if mejor_pos is None:
        return desde_seg + (hasta_seg - desde_seg) / 2
    return mejor_pos / bytes_por_seg


def espaciar(wav, palabras, reparto, escenas, hueco_minimo=1.0):
    """Ensancha los silencios ENTRE escenas sin re-sintetizar nada."""
    pcm = _pcm_de_wav(wav)
    bytes_por_seg = SR * 2
    cortes = []
    con_voz = [e for e in escenas if reparto.get(e["id"])]
    for anterior, siguiente in zip(con_voz, con_voz[1:]):
        fin = reparto[anterior["id"]][-1]["e"]
        inicio = reparto[siguiente["id"]][0]["s"]
        falta = hueco_minimo - (inicio - fin)
        if falta > 0.01:
            cortes.append((_punto_mas_callado(pcm, fin, inicio), falta, fin, inicio))
    if not cortes:
        return wav, []
    trozos = []
    anterior_byte = 0
    acumulado = 0.0
    desplazamientos = []
    for instante, silencio, desde, hasta in cortes:
        corte_byte = int(instante * bytes_por_seg) & ~1
        trozos.append(pcm[anterior_byte:corte_byte])
        trozos.append(_relleno_de_sala(pcm, desde, hasta, silencio))
        anterior_byte = corte_byte
        acumulado += silencio
        desplazamientos.append({"desde": instante, "retardo": round(acumulado, 3)})
    trozos.append(pcm[anterior_byte:])
    return wav_desde_pcm(b"".join(trozos)), desplazamientos


def aplicar_desplazamiento(instante, desplazamientos):
    retardo = 0.0
    for d in desplazamientos:
        if instante >= d["desde"]:
            retardo = d["retardo"]
    return round(instante + retardo, 3)
