"""Des filtres de couleur pour tout le tableau."""

import numpy as np


def melange(rouge, vert, bleu):
    """Une ligne = comment fabriquer une couleur avec (rouge, vert, bleu)."""
    return np.array([rouge, vert, bleu], np.float32).T


STYLES = [
    ("Van Gogh", None),
    ("Matrix", melange((0.05, 0.05, 0.05), (0.4, 0.7, 0.35), (0.1, 0.15, 0.1))),
    ("Feu", melange((0.6, 0.6, 0.5), (0.25, 0.45, 0.02), (0.1, 0.05, 0.02))),
    ("Glace", melange((0.2, 0.35, 0.2), (0.3, 0.6, 0.3), (0.4, 0.5, 0.6))),
    ("Rêve rose", melange((0.8, 0.3, 0.3), (0.1, 0.6, 0.15), (0.3, 0.3, 0.75))),
    ("Vieille photo", melange((0.4, 0.55, 0.25), (0.32, 0.48, 0.2), (0.24, 0.36, 0.16))),
]


class Style:
    def __init__(self):
        self.numero = 0

    def suivant(self):
        self.numero = (self.numero + 1) % len(STYLES)
        return STYLES[self.numero][0]

    def appliquer(self, color):
        matrice = STYLES[self.numero][1]
        return color if matrice is None else color @ matrice
