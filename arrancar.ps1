# Arranca el Estudio en local, con el texto por OpenRouter y la voz por edge-tts.
#
# Uso (PowerShell, desde la carpeta del proyecto):
#   powershell -NoProfile -ExecutionPolicy Bypass -File arrancar.ps1
$ErrorActionPreference = "Stop"

# El texto (guion, rotulos, catalogo...) se genera por OpenRouter en vez del
# CLI de Claude. Quita esta linea para volver al CLI.
$env:ESTUDIO_TEXTO_PROVEEDOR = "openrouter"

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
