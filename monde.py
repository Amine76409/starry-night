"""Ce que toutes les couches partagent : l'heure, la souris..."""

import time

from ambiance import Ambiance
from vent import Vent


class Monde:
    def __init__(self, cols, rows):
        self.vent = Vent(cols, rows)
        self.ambiance = Ambiance()
        self.musique = 0.0    # volume de la musique (0 à 1)
        self.camera = 0.0     # -1 = on regarde à gauche, 1 = à droite
        self.souris = None    # position de la souris (0 à 1), ou None
        self.debut = time.perf_counter()
        self.t = 0.0          # temps écoulé, en secondes
        self.dt = 0.0         # temps depuis l'image d'avant

    def avancer(self):
        """Suit la vraie horloge : même vitesse sur tous les PC."""
        t = time.perf_counter() - self.debut
        self.dt = min(t - self.t, 0.1)
        self.t = t
        self.vent.avancer(self.dt)
        self.ambiance.avancer(self.dt)
        but = (self.souris[0] - 0.5) * 2 if self.souris else 0.0
        self.camera += (but - self.camera) * min(1, self.dt * 3)

    def bouger_souris(self, x, y):
        """La souris traverse le tableau : elle fait du vent."""
        if self.souris and self.dt > 0:
            vx = (x - self.souris[0]) * self.vent.w / max(self.dt, 0.02)
            vy = (y - self.souris[1]) * self.vent.h / max(self.dt, 0.02)
            self.vent.pousser(x, y, vx * 0.35, vy * 0.35)
        self.souris = (x, y)
