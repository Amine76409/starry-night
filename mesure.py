"""
Mesure la vitesse : combien de temps pour chaque couche ?

Lancer :  python mesure.py
"""

import time

from effets import COUCHES
from grille import Grille
from monde import Monde
from reglages import COLS, ROWS

IMAGES = 40

if __name__ == "__main__":
    monde, grille = Monde(COLS, ROWS), Grille(COLS, ROWS)
    total = 0
    for Couche in COUCHES:
        couche = Couche(monde)
        debut = time.perf_counter()
        for i in range(IMAGES):
            monde.t, monde.dt = i / 30, 1 / 30
            couche.dessiner(grille, monde)
        ms = (time.perf_counter() - debut) / IMAGES * 1000
        total += ms
        print(f"{Couche.__name__:<16} {ms:6.2f} ms")
    print(f"{'TOTAL':<16} {total:6.2f} ms par image")
