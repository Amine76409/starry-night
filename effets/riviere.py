"""Une rivière qui reflète le ciel, comme dans l'autre tableau de Van Gogh."""

import numpy as np

from rendu import code


class Riviere:
    HAUT = 0.90

    def __init__(self, monde):
        pass

    def dessiner(self, g, monde):
        t = monde.t
        debut = int(self.HAUT * g.rows)
        g.angle[debut:] = 0
        for ligne in range(debut, g.rows):
            loin = (ligne - debut) / max(1, g.rows - debut)
            # Plus on descend, plus on voit haut dans le ciel, et plus ça ondule
            source = int((0.62 - loin * 0.6) * g.rows)
            vague = np.sin(np.arange(g.cols) * 0.18 + t * 2 + ligne) * (1 + 3 * loin)
            colonnes = np.clip(np.arange(g.cols) + vague, 0, g.cols - 1).astype(int)
            brillant = np.sin(np.arange(g.cols) * 0.35 - t * 1.7 + ligne * 2.1) > 0.55
            g.color[ligne] = g.color[source, colonnes] * np.where(brillant, 0.95, 0.6)[:, None]
            g.chars[ligne] = np.where(brillant, code("="), code("~"))
