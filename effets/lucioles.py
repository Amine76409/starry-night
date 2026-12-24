"""Des lucioles dans les collines. Elles sont attirées par la souris."""

import math
import random


class Lucioles:
    def __init__(self, monde):
        self.liste = [[random.uniform(0.3, 1), random.uniform(0.72, 0.97), random.uniform(0, 6)]
                      for _ in range(28)]

    def dessiner(self, g, monde):
        t = monde.t
        for l in self.liste:
            x, y, phase = l
            vx = math.cos(t * 0.7 + phase * 5) * 0.02
            vy = math.sin(t * 0.9 + phase * 3) * 0.02
            if monde.souris and monde.souris[1] > 0.65:
                vx += (monde.souris[0] - x) * 0.4
                vy += (monde.souris[1] - y) * 0.4
            l[0] = min(1, max(0.24, x + vx * monde.dt))
            l[1] = min(0.98, max(0.71, y + vy * monde.dt))
            eclat = max(0, math.sin(t * 1.6 + phase)) ** 2
            if eclat > 0.1:
                g.point(l[0], l[1], "*" if eclat > 0.6 else ".", (120 + 120 * eclat, 160 + 95 * eclat, 60))
