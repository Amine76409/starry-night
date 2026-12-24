"""Les étoiles et la lune : un cœur jaune et des halos qui pulsent."""

import random

import numpy as np

import lune
from grille import mix
from reglages import MOON, STARS
from rendu import code

NIVEAUX = np.array([code(c) for c in " .:-=+*o#@"], np.uint8)


class Etoiles:
    PROCHE = 0.012

    def __init__(self, monde):
        self.liste = list(STARS)
        self.phase = lune.phase()
        self.ajoutees = []        # (x, y, rayon final, moment de la naissance)

    def clic_droit(self, x, y, monde):
        """Clic droit : une nouvelle étoile s'allume."""
        self.ajoutees.append((x, y, random.uniform(0.018, 0.035), monde.t))
        self.ajoutees = self.ajoutees[-30:]

    def dessiner(self, g, monde):
        # Les nouvelles étoiles grandissent d'un coup, puis se calment
        neuves = [(x, y, r * (min(1, (monde.t - ne) * 3) + 1.5 * np.exp(-(monde.t - ne) * 3)))
                  for x, y, r, ne in self.ajoutees]
        glow = np.zeros_like(g.X)
        for x, y, r in self.liste + neuves + [MOON]:
            zone = g.zone(x, y, r * 2.6)
            d = np.hypot(g.PX[zone] - x * g.aspect, g.Y[zone] - y)
            rings = 0.5 + 0.5 * np.sin(d * 120 - monde.t * 3)
            halo = np.clip(1 - d / (r * 2.6), 0, 1) ** (0.7 - 0.35 * monde.musique)
            glow[zone] = np.maximum(glow[zone], halo * (0.55 + 0.45 * rings))
        glow *= 0.35 + 0.65 * monde.ambiance.etoiles      # le jour, elles pâlissent
        g.color[:] = mix(g.color, (240, 215, 90), glow * (1.3 + 0.5 * monde.musique))
        niveau = np.clip((glow * 10).astype(int), 0, 9)
        fort = glow > 0.45
        g.chars[fort] = NIVEAUX[niveau][fort]
        self.lune(g, monde)

    def lune(self, g, monde):
        """La lune, avec sa vraie forme de ce soir."""
        x, y, r = MOON
        dx = (g.PX - x * g.aspect) / (r * 0.8)
        dy = (g.Y - y) / (r * 0.8)
        disque = dx * dx + dy * dy < 1
        # La limite entre l'ombre et la lumière est une demi-ellipse
        limite = np.cos(2 * np.pi * self.phase) * np.sqrt(np.clip(1 - dy * dy, 0, 1))
        eclaire = dx > limite if self.phase < 0.5 else dx < -limite
        g.poser(disque, ":", (90, 95, 120))
        g.poser(disque & eclaire, "@", (255, 230, 110))
