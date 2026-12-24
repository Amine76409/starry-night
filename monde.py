"""Ce que toutes les couches partagent : l'heure, la souris..."""


class Monde:
    def __init__(self):
        self.t = 0.0          # temps écoulé, en secondes
        self.dt = 0.0         # temps depuis l'image d'avant
