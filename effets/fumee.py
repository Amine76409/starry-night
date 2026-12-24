"""La fumée des cheminées, emportée par le vent."""

import random


class Fumee:
    PROCHE = 0.03
    CHEMINEES = [(0.36, 0.80), (0.66, 0.79), (0.84, 0.80)]

    def __init__(self, monde):
        self.bouffees = []        # [x, y, âge]
        self.attente = 0.0

    def dessiner(self, g, monde):
        self.attente -= monde.dt
        if self.attente < 0:
            self.attente = 0.12
            x, y = random.choice(self.CHEMINEES)
            self.bouffees.append([x + random.uniform(-0.003, 0.003), y, 0.0])
        vent = monde.vent
        for b in self.bouffees:
            ligne = min(vent.h - 1, max(0, int(b[1] * vent.h)))
            colonne = min(vent.w - 1, max(0, int(b[0] * vent.w)))
            b[0] += (float(vent.u[ligne, colonne]) / vent.w + 0.012 + random.uniform(-0.02, 0.02)) * monde.dt
            b[1] += (float(vent.v[ligne, colonne]) / vent.h - 0.045) * monde.dt
            b[2] += monde.dt
        self.bouffees = [b for b in self.bouffees if b[2] < 4]
        for x, y, age in self.bouffees:
            clair = 1 - age / 4
            gris = 95 + 90 * clair
            g.point(x, y, "%o*:."[min(4, int(age * 1.25))], (gris, gris, gris + 20))
