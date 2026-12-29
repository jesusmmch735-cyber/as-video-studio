"""
Composición de un plano: fondo por capas, actores, atmósfera, rótulos y cámara.

    Plano("S001", dur=4, escena=escenarios.puerto(...), actores=[(actor, encuadre)])
"""
from dataclasses import dataclass, field

from .base import W, H, f, escribir, SUAVE
from . import atmosfera, rig

# cuánto se mueve cada capa: (desplazamiento x, ampliación)
PARALLAX = {"fondo": (8, 0.025), "medio": (16, 0.05), "actores": (20, 0.065), "frente": (46, 0.13)}


@dataclass
class Plano:
    id: str
    dur: float = 4.0
    escena: object = None                  # escenarios.Capas
    actores: list = field(default_factory=list)   # [(Actor | str SVG, Encuadre[, SMIL])]
    detras: str = ""                        # SVG entre el término medio y los actores
    delante: str = ""                       # SVG sobre los actores, antes de la atmósfera
    atmosfera: str = ""
    rotulos: list = field(default_factory=list)
    mover: str = ""                         # SMIL que arrastra a actores y `delante`
    vineta: float = 0.6
    camara: int = 1                         # sentido de la deriva; 0 la deja quieta
    foco: tuple = (W / 2, H * 0.45)         # hacia dónde empuja la cámara
    t_foto: float = 0.0                     # instante del PNG (0 = 70 % del plano)

    def _capa(self, nombre, contenido):
        if not contenido:
            return ""
        dx, z = PARALLAX[nombre]
        fx, fy = self.foco
        if not self.camara:
            return f"<g>{contenido}</g>"
        comun = (f'dur="{f(self.dur)}s" fill="freeze" calcMode="spline" keyTimes="0;1" '
                 f'keySplines="0.3 0.1 0.4 1"')
        return (f'<g transform="translate({f(fx)} {f(fy)})"><g>'
                f'<animateTransform attributeName="transform" type="translate" {comun} '
                f'values="{dx * self.camara} 0;{-dx * self.camara * 0.4} 0"/><g>'
                f'<animateTransform attributeName="transform" type="scale" {comun} values="{f(1.015)};{1.015 + z:.3f}"/>'
                f'<g transform="translate({f(-fx)} {f(-fy)})">{contenido}</g></g></g></g>')

    def _actor(self, i, actor, enc):
        if isinstance(actor, str):
            return actor
        uid = f"{self.id}a{i}"
        tiempos, estados, curvas = actor.fotogramas_clave()
        ref = actor.esqueleto()
        orden = rig._orden(ref)
        o = max(3.6, min(9.5, 3.0 + enc.s * 2.3)) / enc.s
        arboles = []
        for est in estados:
            esq = actor.esqueleto(est)
            arboles.append(rig.figura(
                esq, est["expresion"], est["mirada"], uid, o, actor.luz,
                (actor.parpadeos, self.dur) if actor.parpadeos else None,
                orden, actor.respira, actor.fase))
        if tiempos[-1] < self.dur:
            curvas = curvas + [SUAVE]
            tiempos, arboles = tiempos + [self.dur], arboles + [arboles[-1]]
        cuerpo = escribir(arboles, tiempos, self.dur, curvas or SUAVE)
        if actor.penumbra:
            k = 1 - actor.penumbra
            cuerpo = (f'<defs><filter id="{uid}pen" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" '
                      f'values="{f(k)} 0 0 0 0  0 {f(k)} 0 0 0  0 0 {f(k)} 0 {f(actor.penumbra * 0.12)}  0 0 0 1 0"/>'
                      f'</filter></defs><g filter="url(#{uid}pen)">{cuerpo}</g>')
        if actor.borde:
            # luz de contorno: la franja de la silueta que queda del lado de la luz
            dx = -actor.luz * max(7, min(18, enc.s * 6))
            borde = (f'<filter id="{uid}rim" x="-20%" y="-20%" width="140%" height="140%" '
                     f'color-interpolation-filters="sRGB">'
                     f'<feOffset in="SourceAlpha" dx="{f(dx)}" dy="{f(abs(dx) * 0.35)}" result="m"/>'
                     f'<feComposite in="SourceAlpha" in2="m" operator="out" result="r"/>'
                     f'<feFlood flood-color="{actor.borde}" flood-opacity="0.65"/>'
                     f'<feComposite in2="r" operator="in" result="c"/>'
                     f'<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="c"/></feMerge></filter>')
            return (f'<defs>{borde}</defs><g filter="url(#{uid}rim)">'
                    f'<g transform="{enc.transform()}">{cuerpo}</g></g>')
        return f'<g transform="{enc.transform()}">{cuerpo}</g>'

    def svg(self):
        esc = self.escena
        actores = ""
        for i, (a, e, *smil) in enumerate(self.actores):
            svg = self._actor(i, a, e)
            actores += f"<g>{smil[0]}{svg}</g>" if smil else svg
        partes = [
            self._capa("fondo", esc.fondo if esc else ""),
            self._capa("medio", (esc.medio if esc else "") + self.detras),
            self._capa("actores", f"<g>{self.mover}{actores}{self.delante}</g>"),
            self._capa("frente", esc.frente if esc else ""),
            self.atmosfera,
            atmosfera.acabado(self.id, self.vineta),
            "".join(self.rotulos),
        ]
        return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
                + "".join(partes) + "</svg>")

    def foto(self):
        return self.t_foto or self.dur * 0.7
