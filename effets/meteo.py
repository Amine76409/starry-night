"""La météo : neige ou pluie, poussée par le vent."""

import numpy as np


class Meteo:
    TEMPS = ["Ciel clair", "Neige", "Pluie"]

    def __init__(self, monde):
        self.numero = 0
        self.gouttes = np.random.rand(420, 3).astype(np.float32)     # x, y, taille

    def suivant(self, monde):
        self.numero = (self.numero + 1) % len(self.TEMPS)
        return self.TEMPS[self.numero]

    def dessiner(self, g, monde):
        if self.numero == 0:
            return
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
