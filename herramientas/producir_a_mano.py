#!/usr/bin/env python3
"""Produce un video de punta a punta sin ningun modelo de texto ni de imagen.

El guion se escribe a mano, la voz es edge-tts (gratis, sin clave), los planos
se dibujan fuera (data/ilustraciones/<proyecto>/) y el montaje es local. Un
plano con <S0xx>.svg animado junto a su <S0xx>.png sale animado. Cuesta
cero: con `.solo_dibujos` en la carpeta de dibujos, un plano sin dibujo FALLA
antes que llamar al motor de imagen.

    ./arrancar.sh                                        # en otra terminal
    .venv/bin/python herramientas/producir_a_mano.py planos   CARPETA_TANDA
    .venv/bin/python herramientas/producir_a_mano.py producir CARPETA_TANDA

`planos` llega hasta la voz y dice que planos salen del corte, con su texto y su
duracion, para saber que hay que dibujar. `producir` monta el MP4 y lo deja en
por_subir/<proyecto>/vertical_1080x1920.mp4. Las dos se pueden repetir: solo se
rehace lo que ha cambiado.

La carpeta de la tanda
----------------------
guion.json      {"titulo": "...", "guion": [{"id": "B001", "texto": "...",
                "abre_seccion": true}, ...]}   un bloque por latido
catalogo.json   {"reparto": {"niko": {"nombre": "Niko", "descripcion": "..."}},
                 "sets": {"muelle": {"nombre": "El muelle", "descripcion": "..."}},
                 "beats": [{"desde": "B001", "hasta": "B002", "set": "muelle",
                            "personajes": ["niko"]}]}
material.txt    opcional; sin el, el material es el propio guion
tanda.json      opcional; todo dentro es opcional:
                {"nombre": "nombre del video (si no, el de la carpeta)",
                 "voz": {"voz_id": "es-MX-JorgeNeural", "velocidad": "normal",
                         "hueco_minimo": 0.3},
                 "planos": {"min_s": 2, "max_s": 4},
                 "brief": {"duracion_objetivo_s": 45, "instrucciones": "..."}}

Lo que escribe en el proyecto
-----------------------------
Solo lo que la tanda declara. Lo que este programa pone por su cuenta (voz,
hueco, instrucciones) se escribe unicamente si el proyecto no lo tenia: la firma
de un paso se calcula sobre los params guardados, y reescribir un valor dejaria
obsoleto lo ya hecho sin que nadie lo hubiera pedido.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import time
import urllib.error
import urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

# antes de importar nada de `pasos`: la tipografia lee esto al cargarse
if sys.platform == "darwin":
    os.environ.setdefault("ESTUDIO_FUENTES", os.path.expanduser(
        "~/Library/Application Support/as-video-studio/fuentes"))

from nucleo.estado import Estado  # noqa: E402
from nucleo.proyecto import Proyecto, identificador  # noqa: E402
from pasos import comun, p6_assets  # noqa: E402

PRESET = "Shorts virales"
VOZ_POR_DEFECTO = {"voz_id": "es-MX-JorgeNeural", "idioma": "es",
                   "velocidad": "normal", "hueco_minimo": 0.3}
ESTILO_MINIMO = ("Flat 2D cartoon: big round heads, simple bodies, thick navy "
                 "outlines, flat colours with one soft shadow.")
NOMBRE_MP4 = "vertical_1080x1920.mp4"


class Fallo(Exception):
    """Algo que quien lanza esto puede arreglar: se dice sin traza."""


# ------------------------------------------------------------------- la tanda

def _leer_json(ruta, obligatorio=True):
    if not os.path.isfile(ruta):
        if obligatorio:
            raise Fallo(f"falta {ruta}")
        return {}
    with open(ruta, "r", encoding="utf-8-sig") as fh:
        try:
            return json.load(fh)
        except ValueError as fallo:
            raise Fallo(f"{ruta} no es un JSON valido: {fallo}")


def leer_tanda(carpeta):
    carpeta = os.path.abspath(carpeta)
    ajustes = _leer_json(os.path.join(carpeta, "tanda.json"), obligatorio=False)
    documento = _leer_json(os.path.join(carpeta, "guion.json"))
    if isinstance(documento, list):
        documento = {"guion": documento}
    bloques = []
    for numero, bloque in enumerate(documento.get("guion") or [], start=1):
        esperado = f"B{numero:03d}"
        if bloque.get("id") != esperado:
            raise Fallo(f"guion.json: el bloque {numero} tiene que llevar el id "
                        f"{esperado}, no {bloque.get('id')!r}")
        texto = str(bloque.get("texto") or "").strip()
        if not texto:
            raise Fallo(f"guion.json: {esperado} no tiene texto")
        bloques.append({"id": esperado, "texto": texto,
                        "abre_seccion": numero == 1
                        or bool(bloque.get("abre_seccion"))})
    if not bloques:
        raise Fallo("guion.json no tiene ningun bloque")

    catalogo = _leer_json(os.path.join(carpeta, "catalogo.json"))
    reparto = catalogo.get("reparto") or {}
    sets = catalogo.get("sets") or {}
    beats = catalogo.get("beats") or []
    if not reparto and not sets:
        raise Fallo("catalogo.json: hace falta al menos un personaje o un set")
    ids = {b["id"] for b in bloques}
    for beat in beats:
        for clave in ("desde", "hasta"):
            if beat.get(clave) and beat[clave] not in ids:
                raise Fallo(f"catalogo.json: un beat apunta a {beat[clave]}, "
                            f"que no esta en el guion")
        if beat.get("set") and beat["set"] not in sets:
            raise Fallo(f"catalogo.json: el set '{beat['set']}' no esta en sets")
        for personaje in beat.get("personajes") or []:
            if personaje not in reparto:
                raise Fallo(f"catalogo.json: '{personaje}' no esta en reparto")

    ruta_material = os.path.join(carpeta, "material.txt")
    material = ""
    if os.path.isfile(ruta_material):
        with open(ruta_material, "r", encoding="utf-8-sig") as fh:
            material = fh.read().strip()

    nombre = str(ajustes.get("nombre") or os.path.basename(carpeta)).strip()
    return {
        "carpeta": carpeta,
        "nombre": nombre,
        "pid": identificador(nombre),
        "titulo": str(documento.get("titulo") or nombre),
        "bloques": bloques,
        "material": material or "\n\n".join(b["texto"] for b in bloques),
        "catalogo": {"reparto": reparto, "sets": sets, "beats": beats},
        "ajustes": ajustes,
    }


# ------------------------------------------------------------------- servidor

class Servidor:
    def __init__(self, base):
        self.base = base.rstrip("/")

    def pedir(self, metodo, ruta, cuerpo=None, admite=()):
        datos = None if cuerpo is None else json.dumps(cuerpo).encode("utf-8")
        peticion = urllib.request.Request(
            self.base + ruta, data=datos, method=metodo,
            headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(peticion, timeout=300) as respuesta:
                return json.load(respuesta)
        except urllib.error.HTTPError as fallo:
            if fallo.code in admite:
                return None
            detalle = fallo.read().decode("utf-8", "replace")[:600]
            raise Fallo(f"{metodo} {ruta} -> HTTP {fallo.code}: {detalle}")
        except urllib.error.URLError as fallo:
            raise Fallo(f"no hay servidor en {self.base} ({fallo.reason}): "
                        f"arrancalo con ./arrancar.sh")

    def esperar(self, trabajo_id, que):
        ultimo = ""
        while True:
            ficha = self.pedir("GET", f"/api/trabajos/{trabajo_id}")
            mensaje = str(ficha.get("mensaje") or "")
            if mensaje and mensaje != ultimo:
                print(f"    {mensaje}", flush=True)
                ultimo = mensaje
            if ficha.get("estado") == "listo":
                return ficha
            if ficha.get("estado") in ("error", "cancelado"):
                raise Fallo(f"{que}: {ficha.get('error') or ficha.get('estado')}")
            time.sleep(1.0)


class Video:
    """El proyecto de la tanda, visto por la API y por `Estado`."""

    def __init__(self, servidor, tanda):
        self.servidor = servidor
        self.tanda = tanda
        self.pid = tanda["pid"]
        self.api = f"/api/proyectos/{self.pid}"
        self.raiz_proyectos = servidor.pedir("GET", "/api/salud")["raiz_proyectos"]
        self.proyecto = None
        self.estado = None

    def abrir(self):
        nuevo = self.servidor.pedir("GET", self.api, admite=(404,)) is None
        if nuevo:
            self._crear()
        self.proyecto = Proyecto(os.path.join(self.raiz_proyectos, self.pid))
        self.estado = Estado(self.proyecto)
        self._poner_estilo()

    def _crear(self):
        preset = self._preset()
        if preset:
            print(f"==> creando el video con el estilo «{PRESET}»")
            ficha = self.servidor.pedir(
                "POST", f"/api/presets-light/{preset}/video",
                {"nombre": self.tanda["nombre"], "formato": "vertical"})
        else:
            print(f"==> creando el video (no hay estilo «{PRESET}» aqui)")
            ficha = self.servidor.pedir("POST", "/api/proyectos",
                                        {"nombre": self.tanda["nombre"]})
        creado = ficha["proyecto"]["id"]
        if creado != self.pid:
            raise Fallo(f"el video se ha creado como '{creado}' y se esperaba "
                        f"'{self.pid}': cambia el nombre de la tanda")

    def _preset(self):
        listado = self.servidor.pedir("GET", "/api/presets-canal")
        for ficha in (listado.get("presets") or {}).get("canal") or []:
            if str(ficha.get("nombre") or "").strip().lower() == PRESET.lower():
                return ficha["id"]
        return None

    def _poner_estilo(self):
        """Estilo minimo cuando el video no trae ninguno.

        El paso de assets se niega a correr sin imagenes de estilo y sin una
        descripcion, aunque aqui nunca viajen a ningun sitio: los planos salen
        de los dibujos. Tres laminas planas cumplen sin dibujar nada con un
        modelo.
        """
        estilo = dict((self.estado.params("assets") or {}).get("estilo") or {})
        if len(estilo.get("referencias") or []) >= p6_assets.MIN_REFERENCIAS_ESTILO:
            return
        from PIL import Image
        carpeta = os.path.join(self.proyecto.raiz, "estilo", "referencias")
        os.makedirs(carpeta, exist_ok=True)
        rutas = []
        for numero, color in enumerate(("#8fbbe0", "#f0cbb1", "#e6d8b8"), start=1):
            ruta = os.path.join(carpeta, f"plana_{numero}.png")
            if not os.path.exists(ruta):
                Image.new("RGB", (512, 768), color).save(ruta)
            rutas.append(ruta)
        estilo["referencias"] = rutas
        estilo.setdefault("prompt", ESTILO_MINIMO)
        self.poner("assets", {"estilo": estilo})

    def poner(self, paso, cambios, solo_si_falta=None):
        """Guarda en un paso lo que de verdad difiere de lo que ya tiene."""
        actuales = self.estado.params(paso) or {}
        nuevos = {k: v for k, v in (solo_si_falta or {}).items()
                  if actuales.get(k) in (None, "")}
        nuevos.update({k: v for k, v in cambios.items() if actuales.get(k) != v})
        if nuevos:
            self.servidor.pedir("PUT", f"{self.api}/pasos/{paso}/params",
                                {"params": nuevos})

    def ejecutar(self, paso, cuerpo=None):
        print(f"==> {paso}", flush=True)
        ficha = self.servidor.pedir("POST", f"{self.api}/pasos/{paso}/ejecutar",
                                    cuerpo or {})
        self.servidor.esperar(ficha["trabajo_id"], paso)

    def al_dia(self, paso):
        return self.estado.al_dia(paso)

    def carpeta(self, paso):
        return comun.carpeta_activa(self.proyecto, paso)


# ------------------------------------------------------------ hasta el corte

def preparar(video):
    """Material, brief, guion, voz y catalogo: todo lo que decide el corte."""
    tanda = video.tanda
    ajustes = tanda["ajustes"]
    video.abrir()

    video.poner("ingesta", {"texto": tanda["material"]})
    if not video.al_dia("ingesta"):
        video.ejecutar("ingesta")

    voz = dict(ajustes.get("voz") or {})
    palabras = sum(len(b["texto"].split()) for b in tanda["bloques"])
    brief = dict(ajustes.get("brief") or {}, formato="vertical")
    # el brief lleva su copia de la voz: de ella sale cuantas palabras caben
    brief.update({k: v for k, v in voz.items()
                  if k in ("voz_id", "velocidad", "hueco_minimo")})
    video.poner("brief", brief, solo_si_falta={
        "instrucciones": "Guion escrito a mano.",
        "duracion_objetivo_s": max(1, round(palabras / 2.5)),
        "idioma_salida": "es",
        "voz_id": VOZ_POR_DEFECTO["voz_id"],
        "velocidad": VOZ_POR_DEFECTO["velocidad"],
        "hueco_minimo": VOZ_POR_DEFECTO["hueco_minimo"]})
    if not video.al_dia("brief"):
        video.ejecutar("brief")

    sellar_guion(video)

    video.poner("voz", voz, solo_si_falta=VOZ_POR_DEFECTO)
    for paso in ("voz", "revision_audio"):
        if not video.al_dia(paso):
            video.ejecutar(paso)

    crudo = "|".join(f'{b["id"]}:{b["texto"]}' for b in tanda["bloques"])
    # `reales` vacio y la firma del guion son las dos senales con las que el
    # estudio sabe que este catalogo no hay que deducirlo (con un modelo) otra vez
    catalogo = dict(tanda["catalogo"], reales=[],
                    _firma_guion=hashlib.sha256(crudo.encode("utf-8")).hexdigest()[:16])
    # por los params y no por PUT /catalogo, que descarta esas dos claves si el
    # catalogo guardado no las tenia ya
    video.poner("assets", dict({"catalogo": catalogo},
                               **(ajustes.get("planos") or {})))


def sellar_guion(video):
    """El guion escrito a mano como version del paso, sin llamar al redactor."""
    bloques = video.tanda["bloques"]
    actual = comun.leer_salida(video.proyecto, "guion", "guion.json",
                               obligatorio=False) or {}
    if actual.get("guion") == bloques and video.al_dia("guion"):
        return
    print("==> guion (escrito a mano)")
    comun.escribir_json(
        os.path.join(video.proyecto.ruta_trabajo("guion"), "guion.json"),
        {"titulo": video.tanda["titulo"], "guion": bloques})
    video.estado.completar("guion", {
        "guion": "guion.json", "n_bloques": len(bloques),
        "resumen": f"{len(bloques)} bloques escritos a mano"})


def carpeta_dibujos(video):
    return os.path.join(p6_assets.CARPETA_DIBUJOS, video.pid)


def cortar(video):
    """El plan de planos tal y como lo calculara el paso de assets."""
    return p6_assets.planificar(video.proyecto,
                                video.estado.params("assets") or {})


def fuente_de(escena):
    """El nombre del dibujo del que sale este plano."""
    return escena.get("sigue_a") or escena["id"]


def nombres_necesarios(plan):
    hojas = [f["nombre"] for f in plan["assets"].values() if f["tipo"] == "reparto"]
    planos = [fuente_de(e) for e in plan["escenas"]
              if not e.get("cartela") and not e.get("componente")]
    return sorted(set(hojas)) + list(dict.fromkeys(planos))


def listar_planos(video, plan):
    carpeta = carpeta_dibujos(video)
    os.makedirs(carpeta, exist_ok=True)
    filas = []
    print(f"\n{len(plan['escenas'])} planos. Dibujos en {carpeta}\n")
    for escena in plan["escenas"]:
        fila = {
            "id": escena["id"],
            "dibujo": f"{fuente_de(escena)}.png",
            "t_in": round(float(escena["t_in"]), 2),
            "duracion_s": round(float(escena["t_out"]) - float(escena["t_in"]), 2),
            "texto": escena.get("narracion") or "",
            "set": escena.get("set"),
            "personajes": escena.get("personajes") or [],
            "hecho": os.path.isfile(
                os.path.join(carpeta, f"{fuente_de(escena)}.png")),
        }
        filas.append(fila)
        quien = ", ".join(fila["personajes"]) or "-"
        print(f"  {fila['id']}  {fila['duracion_s']:5.2f}s  "
              f"{'ok ' if fila['hecho'] else '-- '} [{fila['set'] or '-'} | {quien}]  "
              f"{fila['texto']}")
    hojas = sorted({f["nombre"] for f in plan["assets"].values()
                    if f["tipo"] == "reparto"})
    if hojas:
        print("\nHojas de personaje: " + ", ".join(
            f"{n}.png{'' if os.path.isfile(os.path.join(carpeta, n + '.png')) else ' (falta)'}"
            for n in hojas))
    salida = os.path.join(video.tanda["carpeta"], "planos.json")
    comun.escribir_json(salida, {"proyecto": video.pid, "carpeta_dibujos": carpeta,
                                 "hojas": hojas, "planos": filas})
    print(f"\nLista guardada en {salida}")


# ------------------------------------------------------------------- producir

def _sha(ruta):
    if not os.path.isfile(ruta):
        return None
    with open(ruta, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def dibujos_cambiados(video, plan):
    """Unidades cuya imagen montada no es el dibujo que hay ahora. -> [ids]

    Hace falta mirarlo aqui porque las firmas no ven el contenido de un dibujo:
    redibujar S003 no cambia nada de lo que el estudio le pediria a un motor.
    El SVG animado si acaba en la firma de su plano, pero cuando assets lo
    recoge, que es justo lo que esta lista le pide.
    """
    carpeta, montado = carpeta_dibujos(video), video.carpeta("assets")
    if not montado:
        return []
    cambiadas = []
    for uid, ficha in sorted(plan["assets"].items()):
        if ficha["tipo"] != "reparto":
            continue
        nombre = f"{ficha['nombre']}.png"
        if _sha(os.path.join(carpeta, nombre)) != \
                _sha(os.path.join(montado, "assets", "reparto", nombre)):
            cambiadas.append(uid)
    for escena in plan["escenas"]:
        if escena.get("cartela") or escena.get("componente"):
            continue
        dibujo = os.path.join(carpeta, f"{fuente_de(escena)}.png")
        imagen = os.path.join(montado, "escenas", f"{escena['id']}.png")
        # y el movimiento: el SVG animado de la carpeta contra el montado
        animado = p6_assets.dibujo_animado(carpeta, fuente_de(escena))
        puesto = os.path.join(montado, "escenas", f"{escena['id']}.svg")
        if _sha(dibujo) != _sha(imagen) or _sha(animado or "") != _sha(puesto):
            cambiadas.append(f"escena:{escena['id']}")
    return cambiadas


def montar(video, plan):
    carpeta = carpeta_dibujos(video)
    os.makedirs(carpeta, exist_ok=True)
    # el seguro: lo que no este dibujado falla en vez de ir al motor de pago
    with open(os.path.join(carpeta, ".solo_dibujos"), "a", encoding="utf-8"):
        pass
    faltan = [f"{n}.png" for n in nombres_necesarios(plan)
              if not os.path.isfile(os.path.join(carpeta, f"{n}.png"))]
    if faltan:
        raise Fallo(f"faltan {len(faltan)} dibujos en {carpeta}: "
                    + ", ".join(faltan))

    rehecho = False
    if not video.al_dia("assets"):
        video.ejecutar("assets")
        rehecho = True
    cambiadas = dibujos_cambiados(video, plan)
    if cambiadas:
        print(f"    dibujos cambiados: {', '.join(cambiadas)}")
        # `rehacer` con unidades rehace solo esas; sin el, un plano con la
        # misma peticion conservaria la imagen vieja
        video.ejecutar("assets", {"unidades": cambiadas, "rehacer": True})
        rehecho = True
        siguen = dibujos_cambiados(video, plan)
        if siguen:
            raise Fallo("estos planos no han cogido su dibujo: " + ", ".join(siguen))

    # Enteros cuando los planos se han movido: son locales y gratis, y una
    # pasada parcial dejaria el clip viejo de un dibujo cuya firma no ha cambiado
    for paso in ("callouts", "render"):
        if rehecho or not video.al_dia(paso):
            video.ejecutar(paso, {"todo": True})
            rehecho = True

    mp4 = os.path.join(video.carpeta("render"),
                       video.estado.salidas("render").get("mp4") or "video.mp4")
    destino = os.path.join(RAIZ, "por_subir", video.pid, NOMBRE_MP4)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    shutil.copyfile(mp4, destino)
    print(f"\nMP4 listo: {destino}")


def main():
    analizador = argparse.ArgumentParser(
        description="Produce un video sin modelos a partir de una carpeta de tanda")
    analizador.add_argument("orden", choices=("planos", "producir"))
    analizador.add_argument("tanda", help="carpeta con guion.json y catalogo.json")
    analizador.add_argument("--servidor", default="http://127.0.0.1:8020")
    args = analizador.parse_args()
    try:
        tanda = leer_tanda(args.tanda)
        if not re.match(r"^[a-z0-9_]+$", tanda["pid"]):
            raise Fallo(f"nombre de video no valido: {tanda['nombre']!r}")
        video = Video(Servidor(args.servidor), tanda)
        preparar(video)
        plan = cortar(video)
        if args.orden == "planos":
            listar_planos(video, plan)
        else:
            montar(video, plan)
    except Fallo as fallo:
        print(f"ERROR: {fallo}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
