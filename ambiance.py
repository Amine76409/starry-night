"""Les moments de la journée : la lumière change en douceur."""

import numpy as np

# (nom, bleu foncé du ciel, bleu clair, reflets, force des étoiles, lumière du sol)
HEURES = [
    ("Nuit", (25, 55, 135), (100, 155, 230), (170, 205, 235), 1.0, (1.0, 1.0, 1.0)),
    ("Aube", (95, 70, 140), (240, 150, 140), (255, 215, 170), 0.45, (1.3, 1.15, 1.2)),
    ("Jour", (70, 140, 215), (150, 205, 245), (250, 250, 240), 0.15, (2.0, 2.2, 1.7)),
    ("Crépuscule", (70, 30, 95), (225, 95, 60), (255, 190, 80), 0.6, (1.35, 1.0, 1.0)),
]


class Ambiance:
    def __init__(self):
        self.numero = 0
        self.valeurs = self.lire(0)

    def lire(self, numero):
        return [np.array(v, np.float32) for v in HEURES[numero][1:]]

    def suivante(self):
        self.numero = (self.numero + 1) % len(HEURES)
        return HEURES[self.numero][0]

    def avancer(self, dt):
        part = 1 - np.exp(-dt * 1.5)
        for valeur, but in zip(self.valeurs, self.lire(self.numero)):
            valeur += (but - valeur) * part

    @property
    def ciel(self):
        return self.valeurs[:3]

    @property
    def etoiles(self):
        return float(self.valeurs[3])

    @property
    def sol(self):
        return self.valeurs[4]
