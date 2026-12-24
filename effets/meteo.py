"""La météo : neige ou pluie, poussée par le vent."""

import random

import numpy as np


class Meteo:
    TEMPS = ["Ciel clair", "Neige", "Pluie", "Orage"]

    def __init__(self, monde):
        self.numero = 0
        self.eclair = None        # (points de l'éclair, moment)
        self.prochain = 0.0
        self.gouttes = np.random.rand(420, 3).astype(np.float32)     # x, y, taille

    def suivant(self, monde):
        self.numero = (self.numero + 1) % len(self.TEMPS)
        return self.TEMPS[self.numero]

    def orage(self, g, monde):
        """Un éclair part du haut et descend en zigzag, avec des branches."""
        if monde.t > self.prochain:
            self.eclair = self.dessiner_eclair(random.uniform(0.3, 0.95), 0.0, 0.72), monde.t
            self.prochain = monde.t + random.uniform(1.5, 5)
        if self.eclair is None:
            return
        force = np.exp(-(monde.t - self.eclair[1]) * 6)
        if force < 0.03:
            return
        g.color *= 1 + 1.6 * force                      # tout le tableau s'illumine
        g.color += np.array((30, 35, 60), np.float32) * force
        for x, y in self.eclair[0]:
            g.point(x, y, "#", (200 + 55 * force, 210 + 45 * force, 255))

    def dessiner_eclair(self, x, y, fin):
        points = []
        while y < fin:
            points.append((x, y))
            x += random.uniform(-0.012, 0.012)
            y += 0.009
            if random.random() < 0.05 and fin - y > 0.1:      # une branche
                points += self.dessiner_eclair(x + random.uniform(-0.03, 0.03), y, y + 0.12)
        return points

    def dessiner(self, g, monde):
        if self.numero == 0:
            return
        if self.numero == 3:
            self.orage(g, monde)
        x, y, taille = self.gouttes.T
        pluie = self.numero > 1
        vent = monde.vent
        ligne = np.clip(y * vent.h, 0, vent.h - 1).astype(int)
        colonne = np.clip(x * vent.w, 0, vent.w - 1).astype(int)
        glisse = vent.u[ligne, colonne] / vent.w
        if pluie:
            y += (1.1 + 0.6 * taille) * monde.dt
            x += (glisse - 0.08) * monde.dt
        else:
            y += (0.08 + 0.12 * taille + vent.v[ligne, colonne] / vent.h) * monde.dt
            x += (glisse + 0.03 * np.sin(monde.t + taille * 20)) * monde.dt
        x %= 1
        y %= 1
        l, c = (y * g.rows).astype(int) % g.rows, (x * g.cols).astype(int) % g.cols
        if pluie:
            g.chars[l, c] = ord("/") - 32
            g.color[l, c] = (150, 190, 235)
        else:
            g.chars[l, c] = np.where(taille > 0.6, ord("*") - 32, ord(".") - 32)
            g.color[l, c] = (245, 248, 255)
