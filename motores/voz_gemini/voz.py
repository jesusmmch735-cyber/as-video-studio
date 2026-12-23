"""
Motor de voz: Gemini TTS (AI Studio), gratis con la clave de Gemini.

Se elige poniendo en el paso de voz un `voz_id` con el prefijo `gemini:`
(por ejemplo `gemini:Fenrir`); p4_voz lo enruta aqui y todo lo demas --
espaciar, repartir palabras, el wav de salida-- sigue siendo lo de edge-tts.

Dos cosas que no se deducen:
  - El ESTILO va como una frase en INGLES delante del texto. En espanol, o
    con formato de «notas del director», el modelo la LOCUTA entera (medido);
    y la instruccion de sistema no la admite («Developer instruction is not
    enabled for this model»).
  - Gemini NO devuelve marcas de palabra. Se sacan de la propia toma con
    faster-whisper (palabra a palabra, local y gratis). Sin el, p4_voz las
    reparte y `espaciar` corta igualmente en el punto mas callado del hueco.

Cada toma gasta UNA llamada del freno diario de Gemini (pasos/llm_gemini).
"""
import base64
import io
import os
import re
import subprocess
import wave

SR = 24000

MODELO = os.environ.get("ESTUDIO_GEMINI_MODELO_TTS") or "gemini-3.8-flash-tts"
API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"

ESTILO = os.environ.get("ESTUDIO_GEMINI_ESTILO_VOZ") or (
    "Read aloud in an energetic, playful storyteller voice, "
    "Latin American Spanish accent, brisk pace: ")

#: Un trozo por peticion: por encima, el modelo empieza a resumir o a cortar.
TROZO_MAX = 1400

WHISPER_MODELO = os.environ.get("ESTUDIO_WHISPER_MODELO") or "base"
_whisper = None


def _ffmpeg():
    return os.environ.get("ESTUDIO_FFMPEG") or "ffmpeg"


def _llm():
    from pasos import llm_gemini
    return llm_gemini


def _a_pcm(datos, mime):
    """Lo que devuelva el modelo (wav o pcm crudo) -> pcm mono s16le a SR."""
    if datos[:4] != b"RIFF":
        tasa = re.search(r"rate=(\d+)", mime or "")
        buf = io.BytesIO()
        with wave.open(buf, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(int(tasa.group(1)) if tasa else SR)
            w.writeframes(datos)
        datos = buf.getvalue()
    proceso = subprocess.run([_ffmpeg(), "-y", "-loglevel", "error", "-i", "pipe:0",
                              "-ac", "1", "-ar", str(SR), "-f", "s16le", "pipe:1"],
                             input=datos, capture_output=True, timeout=300)
    if proceso.returncode != 0 or not proceso.stdout:
        raise RuntimeError("ffmpeg no pudo convertir el audio de Gemini: "
                           + proceso.stderr.decode("utf-8", "replace")[-200:])
    return proceso.stdout


def _trozos(texto):
    """El texto en trozos de frases enteras de hasta TROZO_MAX caracteres."""
    frases = re.split(r"(?<=[.!?…])\s+", texto.strip())
    trozos, actual = [], ""
    for frase in frases:
        if actual and len(actual) + 1 + len(frase) > TROZO_MAX:
            trozos.append(actual)
            actual = frase
        else:
            actual = f"{actual} {frase}".strip()
    if actual:
        trozos.append(actual)
    return trozos


def _pedir(texto, voz):
    import requests

    llm = _llm()
    llm._exigir_presupuesto()
    cuerpo = {"contents": [{"parts": [{"text": ESTILO + texto}]}],
              "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
                  "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
    r = requests.post(API_URL.format(MODELO), params={"key": llm._clave()},
                      json=cuerpo, timeout=300)
    llm._contar_llamada()
    if r.status_code != 200:
        raise RuntimeError(f"Gemini TTS devolvio {r.status_code}: {r.text[:300]}")
    parte = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
    return _a_pcm(base64.b64decode(parte["data"]), parte.get("mimeType"))


def marcas_de(pcm):
    """[{w, s, e}] de una toma con faster-whisper, o [] si no esta instalado."""
    global _whisper
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return []
    if _whisper is None:
        _whisper = WhisperModel(WHISPER_MODELO, device="cpu", compute_type="int8")
    import numpy as np

    # Se le da el audio YA decodificado (float32 a 16 kHz): con un fichero lo
    # abre con PyAV, y la version que se instala con el no casa con su llamada.
    proceso = subprocess.run([_ffmpeg(), "-y", "-loglevel", "error", "-f", "s16le",
                              "-ar", str(SR), "-ac", "1", "-i", "pipe:0", "-ar", "16000",
                              "-f", "f32le", "pipe:1"], input=pcm, capture_output=True,
                             timeout=300)
    audio = np.frombuffer(proceso.stdout, dtype=np.float32)
    segmentos, _ = _whisper.transcribe(audio, language="es", word_timestamps=True,
                                       vad_filter=False)
    marcas = []
    for seg in segmentos:
        for p in seg.words or []:
            palabra = p.word.strip()
            if palabra:
                marcas.append({"w": palabra, "s": round(float(p.start), 3), "e": round(float(p.end), 3)})
    return marcas


def _norm(palabra):
    import unicodedata
    s = unicodedata.normalize("NFD", palabra.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def _donde_empieza(marcas, palabras, mirar=40):
    """Indice de la marca donde arranca el texto, o 0. Dos de tres bastan."""
    objetivo = [_norm(w) for w in palabras[:3]]
    for i in range(min(mirar, max(0, len(marcas) - 2))):
        tramo = [_norm(m["w"]) for m in marcas[i:i + 3]]
        if sum(a == b for a, b in zip(tramo, objetivo)) >= 2:
            return i
    return 0


def recortar_a_texto(pcm, marcas, texto):
    """Quita lo que el modelo diga ANTES o DESPUES del texto. -> (pcm, marcas)

    Con el estilo delante, Gemini a veces locuta parte de la instruccion al
    principio (medido con una toma de un minuto: «relatar como un energetico
    storyteller...»). Esas palabras no estan en el guion, empujan todas las
    marcas y desplazan los cortes. Whisper dice donde empieza de verdad.
    """
    palabras = texto.split()
    if not marcas or len(palabras) < 3:
        return pcm, marcas
    bps = SR * 2
    ini = _donde_empieza(marcas, palabras)
    fin = len(marcas)
    final = _donde_empieza(list(reversed(marcas)), list(reversed(palabras)))
    if final:
        fin = len(marcas) - final
    if ini == 0 and fin == len(marcas):
        return pcm, marcas
    corte = max(0.0, marcas[ini]["s"] - 0.08) if ini else 0.0
    hasta = min(len(pcm) / bps, marcas[fin - 1]["e"] + 0.25)
    pcm = pcm[int(corte * bps) & ~1:int(hasta * bps) & ~1]
    marcas = [{"w": m["w"], "s": round(m["s"] - corte, 3), "e": round(m["e"] - corte, 3)}
              for m in marcas[ini:fin]]
    return pcm, marcas


def sintetizar_con_marcas(texto, voz, idioma="es", velocidad=None):
    """Gemini TTS: texto -> (wav_bytes, duracion, palabras [{w, s, e}]).

    `voz` es el nombre de la voz de Gemini (Fenrir, Charon...), con o sin el
    prefijo `gemini:`. Los trozos se unen con un cuarto de segundo de silencio.
    """
    voz = voz.split(":", 1)[-1] or "Fenrir"
    pausa = b"\x00\x00" * int(SR * 0.25)
    pcm = b""
    for i, trozo in enumerate(_trozos(texto)):
        pcm += (pausa if i else b"") + _pedir(trozo, voz)
    if not pcm:
        raise RuntimeError("Gemini TTS devolvio la toma sin audio")
    pcm, marcas = recortar_a_texto(pcm, marcas_de(pcm), texto)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm)
    return buf.getvalue(), len(pcm) / (SR * 2), marcas
