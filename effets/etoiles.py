"""Les étoiles et la lune : un cœur jaune et des halos qui pulsent."""

import numpy as np

from grille import mix
from reglages import MOON, STARS
from rendu import code

NIVEAUX = np.array([code(c) for c in " .:-=+*o#@"], np.uint8)


class Etoiles:
    def __init__(self, monde):
        self.liste = list(STARS)

    def dessiner(self, g, monde):
        glow = np.zeros_like(g.X)
        for x, y, r in self.liste + [MOON]:
            d = g.dist(x, y)
            rings = 0.5 + 0.5 * np.sin(d * 120 - monde.t * 3)
            halo = np.clip(1 - d / (r * 2.6), 0, 1) ** 0.7
            glow = np.maximum(glow, halo * (0.55 + 0.45 * rings))
        g.color[:] = mix(g.color, (240, 215, 90), glow * 1.3)
        niveau = np.clip((glow * 10).astype(int), 0, 9)
        fort = glow > 0.45
        g.chars[fort] = NIVEAUX[niveau][fort]
        self.lune(g, monde)

    def lune(self, g, monde):
        """La lune en croissant."""
        x, y, r = MOON
        croissant = (g.dist(x, y) < r * 0.75) & (g.dist(x + 0.02, y - 0.02) > r * 0.6)
        g.poser(croissant, "@", (255, 230, 110))
