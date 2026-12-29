#!/usr/bin/env bash
# Monta la carpeta de fuentes que lee pasos/tipografia.py (ESTUDIO_FUENTES) en
# macOS, con los nombres de fichero de Windows que el codigo espera.
#
# Son ENLACES a las fuentes del sistema, no copias: no viaja ningun TTF en el
# repositorio y no hay dos versiones de la misma letra. Las cuatro primeras
# familias son las mismas que en Windows. Consolas y Segoe UI no vienen con
# macOS: se sustituyen por Courier New (monoespaciada, algo mas ancha que
# Consolas) y Arial. Si el texto se mide con una letra mas ancha que la que
# acaba dibujando el navegador sobra aire, que es el lado seguro del error.
#
# Uso: herramientas/fuentes_mac.sh [carpeta]
set -euo pipefail

DESTINO="${1:-${ESTUDIO_FUENTES:-$HOME/Library/Application Support/as-video-studio/fuentes}}"
ORIGEN="/System/Library/Fonts/Supplemental"

mkdir -p "$DESTINO"

enlazar() {
    local nombre="$1" fuente="$ORIGEN/$2"
    if [[ ! -f "$fuente" ]]; then
        echo "falta la fuente del sistema: $fuente" >&2
        exit 1
    fi
    ln -sfn "$fuente" "$DESTINO/$nombre"
}

enlazar verdana.ttf  "Verdana.ttf"
enlazar verdanab.ttf "Verdana Bold.ttf"
enlazar arial.ttf    "Arial.ttf"
enlazar arialbd.ttf  "Arial Bold.ttf"
enlazar tahoma.ttf   "Tahoma.ttf"
enlazar tahomabd.ttf "Tahoma Bold.ttf"
enlazar georgia.ttf  "Georgia.ttf"
enlazar georgiab.ttf "Georgia Bold.ttf"
enlazar consola.ttf  "Courier New.ttf"
enlazar consolab.ttf "Courier New Bold.ttf"
enlazar segoeui.ttf  "Arial.ttf"
enlazar segoeuib.ttf "Arial Bold.ttf"

echo "fuentes listas en $DESTINO"
