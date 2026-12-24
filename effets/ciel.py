"""Le ciel : des coups de pinceau qui suivent les tourbillons."""

import numpy as np

from grille import mix
from reglages import SWIRLS
from rendu import code

TRAITS = np.array([code(c) for c in "-\\|/"], np.uint8)


def tordre(u, v, aspect, t):
    """Tord l'espace autour de chaque tourbillon."""
    for cx, cy, r, force, speed in SWIRLS:
        dx = u - cx * aspect
        dy = v - cy
        th = np.exp(-(dx * dx + dy * dy) / (r * r)) * (force + 0.6 * np.sin(t * speed))
        c, s = np.cos(th), np.sin(th)
        u = cx * aspect + c * dx - s * dy
        v = cy + s * dx + c * dy
    return u, v


class Ciel:
    def __init__(self, monde):
        pass

    def dessiner(self, g, monde):
        t = monde.t
        u, v = g.PX, g.Y
        vent = monde.vent
        if not vent.calme:
            # Le vent a déplacé la peinture : on lit le ciel un peu plus loin
            u = u + vent.agrandir(vent.dx, g.cols) / vent.w * g.aspect
            v = v + vent.agrandir(vent.dy, g.cols) / vent.h
        u, v = tordre(u, v, g.aspect, t)
        phase = v * 45 + np.sin(u * 4 + t * 0.3) * 1.5 - t * 1.5
        wave = 0.5 + 0.5 * np.sin(phase)

        # Le sens du trait : - / | \\
        gy, gx = np.gradient(phase, 1 / g.rows, g.aspect / g.cols)
        angle = (np.arctan2(gy, gx) + np.pi / 2) % np.pi
        g.angle[:] = angle
        sombre, clair, reflet = monde.ambiance.ciel
        g.chars[:] = TRAITS[np.round(angle / (np.pi / 4)).astype(int) % 4]
        color = mix(sombre, clair, wave)
        g.color[:] = mix(color, reflet, (wave - 0.8) * 4)   # reflets clairs
