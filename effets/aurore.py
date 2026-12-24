"""Une aurore boréale : de grands rideaux de lumière."""

import numpy as np


class Aurore:
    PROCHE = 0.008

    def __init__(self, monde):
        self.but = self.force = 0.0

    def suivant(self, monde):
        self.but = 1.0 - self.but
        return "Aurore boréale" if self.but else "Fin de l'aurore"

    def dessiner(self, g, monde):
        self.force += (self.but - self.force) * min(1, monde.dt * 1.2)
        if self.force < 0.02:
            return
        t = monde.t
        for i, couleur in enumerate([(40, 255, 150), (90, 120, 255), (230, 70, 220)]):
            x = g.X * (5 + i)
            bas = 0.42 + 0.06 * i + 0.09 * np.sin(x + t * 0.4 + i * 2) + 0.04 * np.sin(x * 2.7 - t * 0.6)
            haut = bas - g.Y                       # hauteur au-dessus du bas du rideau
            rideau = np.where(haut > 0, np.exp(-haut * 6), np.exp(haut * 45))
            plis = 0.6 + 0.4 * np.sin(g.X * 70 + np.sin(x + t) * 5 + t * 1.3)
            lumiere = rideau * plis * self.force * 0.55
            g.color += lumiere[..., None] * np.array(couleur, np.float32)
