"""Cuanto se ha gastado HOY de cada cuota gratuita.

    python herramientas/cuota.py

Los contadores los escriben los propios motores al gastar: imagen_cloudflare
cuenta las neuronas reales de cada imagen (cabecera cf-ai-neurons) y
llm_gemini cuenta cada llamada contestada. Los ficheros viven en secretos/ y
llevan la fecha dentro: leer uno de otro dia da 0, porque la cuota se renueva.
Lo que ya se gasto lo dice tambien el panel del proveedor (dash.cloudflare.com
-> Workers AI, y aistudio.google.com -> uso de la clave).
"""
import json
import os
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRETOS = os.environ.get("ESTUDIO_SECRETOS") or os.path.join(RAIZ, "secretos")

# Los mismos topes que ponen los motores por defecto.
TOPE_NEURONAS = float(os.environ.get("ESTUDIO_CF_MAX_NEURONAS_DIA") or 9000)
TOPE_LLAMADAS = int(os.environ.get("ESTUDIO_GEMINI_MAX_LLAMADAS_DIA") or 200)


def _hoy(fichero, clave):
    ruta = os.path.join(SECRETOS, fichero)
    try:
        with open(ruta, "r", encoding="utf-8") as fh:
            datos = json.load(fh)
    except (OSError, ValueError):
        return None
    if datos.get("fecha") != time.strftime("%Y-%m-%d"):
        return None
    return datos.get(clave)


def _linea(nombre, gastado, tope, unidad):
    if gastado is None:
        return "%-28s sin gasto registrado hoy (tope propio: %s %s)" % (
            nombre, "%g" % tope, unidad)
    porc = (gastado / tope * 100) if tope else 0
    return "%-28s %7.1f / %g %s (%4.1f%%)" % (
        nombre, gastado, tope, unidad, porc)


def main():
    print("Cuota gratuita gastada HOY  (%s)" % time.strftime("%Y-%m-%d %H:%M"))
    print("-" * 62)
    print(_linea("Cloudflare Workers AI",
                 _hoy("neuronas_hoy.json", "neuronas"),
                 TOPE_NEURONAS, "neuronas"))
    print(_linea("Gemini (AI Studio)",
                 _hoy("gemini_llamadas_hoy.json", "llamadas"),
                 TOPE_LLAMADAS, "llamadas"))
    print("-" * 62)
    print("Los topes son propios (debajo del limite real gratis de cada")
    print("servicio) y se cambian en arrancar.ps1. Agotado el dia, los")
    print("motores fallan en seco hasta manana: no hay respaldo de pago.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
