# Entorno de macOS/Linux, comun a arrancar.sh y pruebas.sh. Se carga con
# `source`, desde la raiz del repositorio.

_primero() {
    local ruta
    for ruta in "$@"; do
        if [[ -x "$ruta" ]]; then printf '%s' "$ruta"; return; fi
    done
}

if [[ -z "${ESTUDIO_EDGE:-}" ]]; then
    ESTUDIO_EDGE="$(_primero \
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
        /usr/bin/microsoft-edge /usr/bin/google-chrome /usr/bin/chromium)"
fi
: "${ESTUDIO_FFMPEG:=$(command -v ffmpeg || _primero /opt/homebrew/bin/ffmpeg /usr/local/bin/ffmpeg)}"
: "${ESTUDIO_FFPROBE:=$(command -v ffprobe || _primero /opt/homebrew/bin/ffprobe /usr/local/bin/ffprobe)}"
[[ -n "$ESTUDIO_EDGE" ]] && export ESTUDIO_EDGE || echo "AVISO: no hay Chrome ni Edge" >&2
[[ -n "$ESTUDIO_FFMPEG" ]] && export ESTUDIO_FFMPEG || echo "AVISO: no hay ffmpeg" >&2
[[ -n "$ESTUDIO_FFPROBE" ]] && export ESTUDIO_FFPROBE || echo "AVISO: no hay ffprobe" >&2

# Fuentes: en macOS se montan solas fuera del repositorio. En Linux hay que
# apuntar ESTUDIO_FUENTES a mano (ver despliegue/).
if [[ "$(uname -s)" == "Darwin" ]]; then
    : "${ESTUDIO_FUENTES:=$HOME/Library/Application Support/as-video-studio/fuentes}"
    export ESTUDIO_FUENTES
    [[ -f "$ESTUDIO_FUENTES/verdana.ttf" ]] || herramientas/fuentes_mac.sh "$ESTUDIO_FUENTES"
fi

# Procesos de captura del render: un hilo por proceso mientras quepan en
# memoria (2,4 GB por lote y 2 de reserva, las cuentas de p8_render).
if [[ -z "${ESTUDIO_LOTES:-}" ]]; then
    if [[ "$(uname -s)" == "Darwin" ]]; then
        _hilos="$(sysctl -n hw.ncpu)"
        _gb=$(( $(sysctl -n hw.memsize) / 1073741824 ))
    else
        _hilos="$(nproc)"
        _gb=$(( $(awk '/MemTotal/ {print $2}' /proc/meminfo) / 1048576 ))
    fi
    _caben=$(( (_gb - 2) * 10 / 24 ))
    (( _caben < 1 )) && _caben=1
    ESTUDIO_LOTES=$(( _hilos < _caben ? _hilos : _caben ))
fi
export ESTUDIO_LOTES

# Negro tras el ultimo plano: aqui se producen shorts y los 3 s por defecto
# del render sobran.
: "${ESTUDIO_COLA_S:=0.6}"
export ESTUDIO_COLA_S
unset -f _primero
