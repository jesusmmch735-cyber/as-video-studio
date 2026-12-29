#!/usr/bin/env bash
# Las suites en seco, con una linea por suite (el equivalente de pruebas.ps1).
#
#   ./pruebas.sh
#   PYTHON=/ruta/a/python ./pruebas.sh
#
# Las mismas suites y los mismos criterios que pruebas.ps1: codigo 0 es verde,
# 3 es «sin cupo del CLI» (no cuenta) y cualquier otro es rojo. Ninguna paga
# una imagen.
cd "$(dirname "$0")" || exit 2
. ./entorno.sh

PYTHON="${PYTHON:-.venv/bin/python}"
[[ -x "$PYTHON" ]] || PYTHON="python3"
echo "interprete: $PYTHON"

TMP="${TMPDIR:-/tmp}"
TMP="${TMP%/}"
# Las suites buscan %TEMP%, y sin el caen en C:\Windows\Temp: fuera de Windows
# eso es una carpeta relativa con ese nombre dentro del repositorio
export TEMP="$TMP"
# prueba_pasos_visuales reutiliza esta carpeta: con estado sucio falla sola
rm -rf "$TMP/estudio_prueba_visual"
[[ -e "$TMP/estudio_prueba_visual" ]] && \
    echo "AVISO  no se ha podido borrar $TMP/estudio_prueba_visual"
# el historico de tiempos, a una copia, para no expulsar las medidas reales
export ESTUDIO_ESTADISTICAS="$TMP/estudio_pruebas_estadisticas.json"
rm -f "$ESTUDIO_ESTADISTICAS"
# y el numero de lotes lo decide cada suite, como en Windows
unset ESTUDIO_LOTES

suites=(
    prueba_api.py prueba_coste_capturas.py
    nucleo/prueba_nucleo.py nucleo/prueba_adversarial.py
    nucleo/prueba_manifiestos.py
    pasos/prueba_ajustes.py pasos/prueba_login.py
    pasos/prueba_asistente.py pasos/prueba_salud_cli.py
    pasos/prueba_enrutar_estilo.py
    pasos/prueba_p1.py pasos/prueba_p2.py pasos/prueba_p3.py
    pasos/prueba_cta.py
    pasos/prueba_pasos_guion.py pasos/prueba_marcas_tts.py
    pasos/prueba_pasos_voz.py pasos/prueba_pasos_visuales.py
    pasos/prueba_repaso.py
    pasos/prueba_piezas.py pasos/prueba_conservar.py
    pasos/prueba_encuadres.py pasos/prueba_presets.py
    pasos/prueba_presets_light.py pasos/prueba_regresiones.py
)

fallos=0
for s in "${suites[@]}"; do
    salida="$("$PYTHON" "$s" 2>&1)"
    codigo=$?
    if (( codigo == 0 )); then
        linea="$(grep -E 'comprobaciones|pasan' <<<"$salida" | tail -n 1)"
        printf 'OK    %-32s %s\n' "$s" "$linea"
    elif (( codigo == 3 )); then
        linea="$(grep 'CUPO' <<<"$salida" | head -n 1)"
        printf 'CUPO  %-32s %s\n' "$s" "${linea:-sin cupo de suscripcion}"
    else
        fallos=$((fallos + 1))
        printf 'FALLA %-32s (codigo %s)\n' "$s" "$codigo"
        tail -n 14 <<<"$salida" | sed 's/^/        /'
    fi
done

echo
for h in indefinidos_py indefinidos_js huerfanas_js sin_llamar_js \
         alcanzables_js atributos_py css_sin_usar; do
    [[ -f "herramientas/$h.py" ]] || continue
    linea="$("$PYTHON" "herramientas/$h.py" 2>&1 | grep -E ':|NO |NADIE|SOSPECHOSAS' | head -n 1)"
    printf 'ANAL  %-32s %s\n' "herramientas/$h.py" "${linea:-sin nada que decir}"
done

echo
if (( fallos > 0 )); then
    echo "$fallos suite(s) EN ROJO"
    exit 1
fi
echo "todas las suites en verde"
