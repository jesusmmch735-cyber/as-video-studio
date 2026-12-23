# Arranca el Estudio en local, con el texto por OpenRouter y la voz por edge-tts.
#
# Uso (PowerShell, desde la carpeta del proyecto):
#   powershell -NoProfile -ExecutionPolicy Bypass -File arrancar.ps1
$ErrorActionPreference = "Stop"

# El texto (guion, rotulos, catalogo...) va por Gemini free tier: coste 0 con
# tope propio de llamadas al dia. Opciones: claude | openrouter | gemini.
$env:ESTUDIO_TEXTO_PROVEEDOR = "gemini"

# Las imagenes salen de Cloudflare Workers AI (FLUX, 10.000 neuronas gratis al
# dia). Opciones: imagen_openrouter | imagen_cloudflare.
$env:ESTUDIO_IMAGEN_MOTOR = "imagen_cloudflare"

# Frenos duros de presupuesto: se paran ANTES de gastar de mas. El tier gratis
# de Cloudflare son 10.000 neuronas/dia; el de Gemini, su cupo diario de
# llamadas (RPD). No hay proveedor de pago de respaldo: agotado el dia, la
# tanda espera a manana.
$env:ESTUDIO_CF_MAX_NEURONAS_DIA = "9000"
$env:ESTUDIO_GEMINI_MAX_LLAMADAS_DIA = "200"
# gemini-3.8-flash da 503 por demanda y 3.5-flash solo da 20 llamadas/dia en
# el free tier (23-dic): se usa 3.5-flash-lite.
if (-not $env:ESTUDIO_GEMINI_MODELO_TEXTO) { $env:ESTUDIO_GEMINI_MODELO_TEXTO = "gemini-3.5-flash-lite" }

# ffmpeg: si el shell no lo tiene en el PATH (se instalo con winget y hay que
# reiniciar el terminal), se busca en la instalacion de winget.
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    $ff = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages" -Recurse `
        -Filter "ffmpeg.exe" -ErrorAction SilentlyContinue |
        Select-Object -First 1 -ExpandProperty FullName
    if ($ff) {
        $env:ESTUDIO_FFMPEG = $ff
        $env:ESTUDIO_FFPROBE = $ff -replace "ffmpeg\.exe$", "ffprobe.exe"
        Write-Host "ffmpeg: $ff"
    } else {
        Write-Warning "No se encontro ffmpeg. Instalalo (winget install Gyan.FFmpeg) o pon ESTUDIO_FFMPEG."
    }
}

# El entorno virtual ya tiene las dependencias instaladas.
$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    $python = "python"
}

& $python app.py --puerto 8020
