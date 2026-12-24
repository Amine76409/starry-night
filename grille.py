"""La grille : le tableau est une feuille quadrillée, une lettre par case."""

import numpy as np

from reglages import CHAR_RATIO
from rendu import code


def mix(c1, c2, a):
    """Mélange deux couleurs selon a (0 = c1, 1 = c2)."""
    a = np.clip(a, 0, 1)[..., None]
    return np.asarray(c1, np.float32) * (1 - a) + np.asarray(c2, np.float32) * a


class Grille:
    def __init__(self, cols, rows):
        self.cols, self.rows = cols, rows
        # X et Y vont de 0 à 1 (Y vers le bas)
        x = (np.arange(cols, dtype=np.float32) + 0.5) / cols
        y = (np.arange(rows, dtype=np.float32) + 0.5) / rows
        self.X, self.Y = np.meshgrid(x, y)
        self.aspect = cols / (rows * CHAR_RATIO)   # largeur / hauteur réelle
        self.X0 = self.X
        self.PX = self.X * self.aspect             # X corrigé : les cercles sont ronds
        self.decalage = 0.0
        self.hasard = np.random.default_rng(7)
        self.chars = np.zeros((rows, cols), np.uint8)
        self.angle = np.zeros((rows, cols), np.float32)     # sens du pinceau
        self.color = np.zeros((rows, cols, 3), np.float32)

    def decaler(self, dx):
        """Glisse une couche sur le côté : les plus proches bougent plus."""
        self.decalage = dx
        self.X = self.X0 + dx
        self.PX = self.X * self.aspect

    def dist(self, cx, cy):
        """Distance de chaque case au point (cx, cy)."""
        return np.hypot(self.PX - cx * self.aspect, self.Y - cy)

    def zone(self, x, y, rayon):
        """Le petit rectangle de cases autour d'un point : plus rapide."""
        c, l = (x - self.decalage) * self.cols, y * self.rows
        rc, rl = rayon / self.aspect * self.cols + 1, rayon * self.rows + 1
        return (slice(max(0, int(l - rl)), max(0, int(l + rl) + 1)),
                slice(max(0, int(c - rc)), max(0, int(c + rc) + 1)))

    def case(self, x, y):
        """La case (ligne, colonne) d'un point, ou None s'il est dehors."""
        ligne, colonne = int(y * self.rows), int(x * self.cols)
        if 0 <= ligne < self.rows and 0 <= colonne < self.cols:
            return ligne, colonne
        return None

    def point(self, x, y, lettre, couleur):
        """Pose une seule lettre."""
        case = self.case(x - self.decalage, y)
        if case:
            self.chars[case] = code(lettre)
            self.color[case] = couleur

    def poser(self, masque, lettre, couleur):
        """Pose une lettre (ou un tableau de lettres) là où le masque est vrai."""
        if isinstance(lettre, str):
            self.chars[masque] = code(lettre)
        else:
            self.chars[masque] = lettre[masque]
        couleur = np.asarray(couleur, np.float32)
        self.color[masque] = couleur if couleur.ndim == 1 else couleur[masque]
