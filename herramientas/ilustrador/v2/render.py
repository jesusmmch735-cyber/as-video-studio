"""
Del SVG animado a PNG y MP4, con un navegador headless manejado por CDP.

    python -m v2.render plano.svg [plano2.svg ...] --dur 4      (desde ilustrador/)

El navegador sale de ESTUDIO_EDGE o, si no está puesta, del Chrome o Edge que
haya instalado. El tiempo se fija con `setCurrentTime`, igual que hace el
render del estudio: lo que se ve aquí es lo que se vería allí.
"""
import argparse
import base64
import json
import math
import os
import shutil
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

from .base import W, H

_CANDIDATOS = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
)


def navegador():
    elegido = os.environ.get("ESTUDIO_EDGE")
    for ruta in ([elegido] if elegido else list(_CANDIDATOS)):
        if ruta and os.path.exists(ruta):
            return ruta
    for nombre in ("google-chrome", "chromium", "msedge"):
        if shutil.which(nombre):
            return shutil.which(nombre)
    raise RuntimeError("No encuentro Chrome ni Edge; define ESTUDIO_EDGE")


class Navegador:
    """Una pestaña de un navegador headless. Se usa con `with`."""

    def __enter__(self):
        import websocket
        self.perfil = tempfile.mkdtemp(prefix="ilustrador-")
        self.proc = subprocess.Popen(
            [navegador(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
             "--remote-debugging-port=0", "--remote-allow-origins=*", f"--user-data-dir={self.perfil}",
             "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        puerto_txt = Path(self.perfil) / "DevToolsActivePort"
        for _ in range(200):
            if puerto_txt.exists() and puerto_txt.read_text().strip():
                break
            time.sleep(0.1)
        else:
            self.__exit__()
            raise RuntimeError("el navegador no abrió el puerto de depuración")
        puerto = puerto_txt.read_text().split()[0]
        for _ in range(100):
            with urllib.request.urlopen(f"http://127.0.0.1:{puerto}/json/list", timeout=10) as r:
                paginas = [p for p in json.load(r) if p["type"] == "page"]
            if paginas:
                break
            time.sleep(0.1)
        self.ws = websocket.create_connection(paginas[0]["webSocketDebuggerUrl"], timeout=120)
        self.n = 0
        self.pedir("Emulation.setDeviceMetricsOverride", width=W, height=H,
                   deviceScaleFactor=1, mobile=False)
        return self

    def __exit__(self, *a):
        if getattr(self, "ws", None):
            self.ws.close()
        self.proc.terminate()
        try:
            self.proc.wait(10)
        except subprocess.TimeoutExpired:
            self.proc.kill()
        shutil.rmtree(self.perfil, ignore_errors=True)

    def pedir(self, metodo, **params):
        self.n += 1
        self.ws.send(json.dumps({"id": self.n, "method": metodo, "params": params}))
        while True:
            r = json.loads(self.ws.recv())
            if r.get("id") == self.n:
                if "error" in r:
                    raise RuntimeError(f"{metodo}: {r['error']}")
                return r.get("result", {})

    def js(self, expr):
        r = self.pedir("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        if "exceptionDetails" in r:
            raise RuntimeError(r["exceptionDetails"].get("text"))
        return r.get("result", {}).get("value")

    def abrir(self, ruta_svg):
        uri = Path(ruta_svg).resolve().as_uri()
        self.pedir("Page.navigate", url=uri)
        for _ in range(300):
            if self.js(f"location.href === {json.dumps(uri)} && document.readyState === 'complete' "
                       "&& !!document.documentElement.pauseAnimations"):
                break
            time.sleep(0.05)
        else:
            raise RuntimeError(f"no cargó {ruta_svg} (¿SVG mal formado?)")
        self.js("document.documentElement.pauseAnimations()")

    def fotograma(self, t, formato="png"):
        self.js(f"document.documentElement.setCurrentTime({t:.4f});"
                "new Promise(r => requestAnimationFrame(() => r(1)))")
        extra = {"quality": 95} if formato == "jpeg" else {}
        r = self.pedir("Page.captureScreenshot", format=formato, optimizeForSpeed=True, **extra)
        return base64.b64decode(r["data"])


def png(nav, ruta_svg, destino, t):
    nav.abrir(ruta_svg)
    Path(destino).write_bytes(nav.fotograma(t))
    return destino


def mp4(nav, ruta_svg, destino, dur, fps=30):
    """Vídeo 9:16 (recorte central, como el render) para revisar el movimiento."""
    nav.abrir(ruta_svg)
    ancho = int(round(H * 9 / 16))
    orden = [shutil.which("ffmpeg") or "ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg",
             "-framerate", str(fps), "-i", "-", "-vf",
             f"crop={ancho}:{H}:{(W - ancho) // 2}:0,scale=1080:1920:flags=lanczos",
             "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(destino)]
    proc = subprocess.Popen(orden, stdin=subprocess.PIPE)
    for i in range(int(round(dur * fps))):
        proc.stdin.write(nav.fotograma(i / fps, "jpeg"))
    proc.stdin.close()
    if proc.wait(600) != 0:
        raise RuntimeError(f"ffmpeg falló con {destino}")
    return destino


def hoja_de_contacto(pngs, destino, columnas=4, ancho=480, recorte=True):
    """Hoja con los planos; con `recorte` se ve lo mismo que en el móvil (9:16)."""
    from PIL import Image
    imgs = []
    for p in pngs:
        im = Image.open(p).convert("RGB")
        if recorte:
            w = int(round(im.height * 9 / 16))
            im = im.crop(((im.width - w) // 2, 0, (im.width - w) // 2 + w, im.height))
        imgs.append(im)
    alto = int(ancho * imgs[0].height / imgs[0].width)
    columnas = min(columnas, len(imgs))
    filas = math.ceil(len(imgs) / columnas)
    sep = 12
    hoja = Image.new("RGB", (columnas * (ancho + sep) + sep, filas * (alto + sep) + sep), "#f4f3ee")
    for i, im in enumerate(imgs):
        hoja.paste(im.resize((ancho, alto), Image.LANCZOS),
                   (sep + (i % columnas) * (ancho + sep), sep + (i // columnas) * (alto + sep)))
    hoja.save(destino)
    return destino


def producir(planos, carpeta, video=True, fps=30):
    """Escribe <id>.svg, <id>.png, <id>.mp4 y hoja.png."""
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    fotos = []
    with Navegador() as nav:
        for plano in planos:
            svg = carpeta / f"{plano.id}.svg"
            svg.write_text(plano.svg(), encoding="utf-8")
            fotos.append(png(nav, svg, carpeta / f"{plano.id}.png", plano.foto()))
            if video:
                mp4(nav, svg, carpeta / f"{plano.id}.mp4", plano.dur, fps)
            print(plano.id, "ok", flush=True)
    todos = sorted(p for p in carpeta.glob("S*.png"))
    hoja_de_contacto(todos or fotos, carpeta / "hoja.png")
    return carpeta


def main():
    ap = argparse.ArgumentParser(description="Previsualiza SVG animados como MP4 9:16")
    ap.add_argument("svg", nargs="+")
    ap.add_argument("--dur", type=float, default=4.0)
    ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()
    with Navegador() as nav:
        for ruta in a.svg:
            destino = Path(ruta).with_suffix(".mp4")
            mp4(nav, ruta, destino, a.dur, a.fps)
            print(destino)


if __name__ == "__main__":
    main()
