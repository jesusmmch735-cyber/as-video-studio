#!/usr/bin/env bash
# Arranca el Estudio en local en macOS o Linux (el equivalente de arrancar.ps1).
#
# Uso:  ./arrancar.sh                 servidor en http://127.0.0.1:8020
#
# Todo lo que se exporta aqui respeta lo que ya venga puesto en el entorno.
# A diferencia de arrancar.ps1 no fija proveedor de texto ni motor de imagen:
# este arranque es para producir sin modelos (ver herramientas/producir_a_mano.py)
# y quien tenga claves las pone en el entorno o en Configuracion.
set -euo pipefail
cd "$(dirname "$0")"
. ./entorno.sh

python=".venv/bin/python"
[[ -x "$python" ]] || python="python3"
exec "$python" app.py --puerto "${ESTUDIO_PUERTO:-8020}" "$@"
