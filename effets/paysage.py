"""Le bas du tableau : collines, village et cyprès."""

import numpy as np

from grille import mix
from rendu import code


def ligne_horizon(x):
    return 0.70 + 0.04 * np.sin(x * 7) + 0.02 * np.sin(x * 17 + 1)


class Collines:
    PROCHE = 0.02

    def __init__(self, monde):
        pass

    def dessiner(self, g, monde):
        sol = g.Y > ligne_horizon(g.X)
        g.angle[sol] = 0.3 * np.cos(g.X * 7)[sol]
        wave = 0.5 + 0.5 * np.sin(g.X * 40 + g.Y * 25 - monde.t)
        lettres = np.where(wave > 0.5, code("~"), code("_"))
        g.poser(sol, lettres, mix((20, 40, 70), (50, 80, 110), wave) * monde.ambiance.sol)


class Village:
    """Les maisons, les fenêtres allumées et le clocher."""

    PROCHE = 0.03

    def __init__(self, monde):
        hasard = np.random.default_rng(7)
        # Une maison = (x, largeur, hauteur du toit)
        self.maisons = [(x, hasard.uniform(0.025, 0.05), hasard.uniform(0.78, 0.86))
                        for x in np.arange(0.30, 0.97, 0.06)]

    def dessiner(self, g, monde):
        damier = (np.arange(g.cols) + np.arange(g.rows)[:, None]) % 3 == 0
        for x, larg, toit in self.maisons:
            maison = (np.abs(g.X - x) < larg / 2) & (g.Y > toit) & (g.Y < 0.90)
            g.poser(maison, "#", (45, 55, 90))
            # Chaque fenêtre s'allume et s'éteint à son heure
            allumee = np.sin(monde.t * 0.25 + g.X * 90 + np.floor(g.Y * 40) * 2.4) > -0.35
            g.poser(maison & damier, "o", (70, 80, 110))
            vacille = 0.92 + 0.08 * np.sin(monde.t * 9 + x * 50)
            g.poser(maison & damier & allumee, "o", np.array((255, 205, 85)) * vacille)
        clocher = (np.abs(g.X - 0.56) < 0.006 + (g.Y - 0.60) * 0.05) & (g.Y > 0.60) & (g.Y < 0.85)
        g.poser(clocher, "A", (60, 70, 110))


class Cypres:
    """La grande flamme sombre à gauche."""

    PROCHE = 0.06

    def __init__(self, monde):
        self.pli = self.vitesse = 0.0

    def dessiner(self, g, monde):
        t = monde.t
        self.balancer(monde)
        largeur = 0.075 * np.clip((g.Y - 0.04) / 0.96, 0, 1) ** 0.8
        largeur = largeur * (1 + 0.25 * np.sin(g.Y * 40 + t * 0.8))
        arbre = np.abs(g.X - 0.16 - 0.02 * np.sin(g.Y * 12 + t * 0.5) - self.pli * (1 - g.Y) ** 2) < largeur
        g.angle[arbre] = (np.pi / 2 + 0.4 * np.sin(g.Y * 40 + t))[arbre]
        wave = 0.5 + 0.5 * np.sin(g.Y * 60 + g.X * 30 - t * 2)
        lettres = np.where(wave > 0.5, code(")"), code("("))
        g.poser(arbre, lettres, mix((30, 60, 35), (95, 125, 60), wave) * monde.ambiance.sol)

    def balancer(self, monde):
        """L'arbre plie dans le vent, puis revient comme un ressort."""
        vent = monde.vent
        zone = vent.u[: vent.h // 2, int(vent.w * 0.08): int(vent.w * 0.26)]
        force = float(zone.mean()) * 0.05 - self.pli * 30 - self.vitesse * 2.5
        self.vitesse += force * monde.dt
        self.pli = float(np.clip(self.pli + self.vitesse * monde.dt, -0.12, 0.12))
