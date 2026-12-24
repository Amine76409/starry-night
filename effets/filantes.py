"""Les étoiles filantes : clique dans le ciel pour en lancer."""

import random


class Filantes:
    def __init__(self, monde):
        self.liste = []           # (x, y, vitesse x, vitesse y, départ)
        self.prochaine = 6.0

    def clic(self, x, y, monde):
        for _ in range(3):
            self.lancer(x, y, monde.t + random.uniform(0, 0.3))

    def lancer(self, x, y, depart):
        sens = random.choice((-1, 1))
        self.liste.append((x, y, sens * random.uniform(0.35, 0.8),
                           random.uniform(0.1, 0.35), depart))

    def dessiner(self, g, monde):
        # De temps en temps, il en passe une toute seule
        if monde.t > self.prochaine:
            self.lancer(random.random(), random.uniform(0, 0.25), monde.t)
            self.prochaine = monde.t + random.uniform(4, 10)
        self.liste = [f for f in self.liste if monde.t - f[4] < 1.4]
        for x, y, vx, vy, depart in self.liste:
            age = monde.t - depart
            if age < 0:
                continue
            force = 1 - age / 1.4
            for i in range(26):               # la traînée, du plus vieux au plus neuf
                a = age - (25 - i) * 0.008
                if a > 0:
                    clair = force * (i / 25) ** 2
                    couleur = (120 + 135 * clair, 150 + 105 * clair, 200 + 40 * clair)
                    g.point(x + vx * a, y + vy * a, ".-=+*@"[min(5, int(clair * 6))], couleur)
