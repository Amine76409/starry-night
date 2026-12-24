"""Le vent : un vrai petit simulateur de fluide.

La souris pousse l'air. L'air pousse la peinture. La peinture se remet
doucement en place toute seule.
"""

import numpy as np


def lire(champ, x, y):
    """Lit un champ entre les cases (moyenne des 4 voisines)."""
    h, w = champ.shape
    x = np.clip(x, 0, w - 1.001)
    y = np.clip(y, 0, h - 1.001)
    x0, y0 = x.astype(np.int32), y.astype(np.int32)
    fx, fy = x - x0, y - y0
    i = y0 * w + x0
    plat = champ.ravel()
    haut = plat[i] * (1 - fx) + plat[i + 1] * fx
    bas = plat[i + w] * (1 - fx) + plat[i + w + 1] * fx
    return haut * (1 - fy) + bas * fy


class Vent:
    def __init__(self, cols, rows):
        # Une case de vent = 2 lettres de large, pour avoir des cases carrées
        self.w, self.h = cols // 2, rows
        self.x, self.y = np.meshgrid(np.arange(self.w, dtype=np.float32),
                                     np.arange(self.h, dtype=np.float32))
        vide = np.zeros((self.h, self.w), np.float32)
        self.u, self.v = vide.copy(), vide.copy()        # vitesse de l'air
        self.dx, self.dy = vide.copy(), vide.copy()      # peinture déplacée
        self.pression = vide.copy()
        self.calme = True

    def pousser(self, x, y, vx, vy, rayon=4.0):
        """Souffle à l'endroit (x, y), entre 0 et 1."""
        d2 = (self.x - x * self.w) ** 2 + (self.y - y * self.h) ** 2
        force = np.exp(-d2 / (rayon * rayon))
        self.u += force * vx
        self.v += force * vy
        self.calme = False

    def avancer(self, dt):
        if self.calme:
            return
        # 1) L'air et la peinture se déplacent avec le vent
        x, y = self.x - self.u * dt, self.y - self.v * dt
        self.u, self.v = lire(self.u, x, y) * 0.985, lire(self.v, x, y) * 0.985
        ax, ay = lire(self.dx, x, y) + x - self.x, lire(self.dy, x, y) + y - self.y
        retour = np.exp(-dt * 0.35)
        self.dx, self.dy = ax * retour, ay * retour

        # 2) L'air ne peut pas se tasser : c'est ça qui crée les tourbillons
        u, v = self.u, self.v
        div = np.zeros_like(u)
        div[1:-1, 1:-1] = (u[1:-1, 2:] - u[1:-1, :-2] + v[2:, 1:-1] - v[:-2, 1:-1]) / 2
        p = self.pression
        for _ in range(12):
            p[1:-1, 1:-1] = (p[1:-1, 2:] + p[1:-1, :-2] + p[2:, 1:-1] + p[:-2, 1:-1]
                             - div[1:-1, 1:-1]) / 4
        u[1:-1, 1:-1] -= (p[1:-1, 2:] - p[1:-1, :-2]) / 2
        v[1:-1, 1:-1] -= (p[2:, 1:-1] - p[:-2, 1:-1]) / 2
        for bord in (u, v):
            bord[0] = bord[-1] = 0
            bord[:, 0] = bord[:, -1] = 0
        if max(np.abs(self.dx).max(), np.abs(u).max()) < 0.02:
            self.calme = True

    def agrandir(self, champ, cols):
        """Passe de la grille du vent à celle des lettres."""
        x = np.arange(cols, dtype=np.float32) / 2 - 0.25
        return lire(champ, np.broadcast_to(x, (self.h, cols)),
                    np.broadcast_to(np.arange(self.h, dtype=np.float32)[:, None], (self.h, cols)))
