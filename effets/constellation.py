"""Écris un mot : il apparaît dans le ciel, fait avec des étoiles."""

import numpy as np
from PIL import Image, ImageDraw

from rendu import charger_police

LONGUEUR = 14


class Constellation:
    PROCHE = 0.016

    def __init__(self, monde):
        self.texte = ""
        self.points = np.zeros((0, 4), np.float32)       # x, y, hasard, naissance
        self.ecriture = False

    def lettre(self, touche, caractere, monde):
        """Une touche tapée pendant l'écriture."""
        if touche in ("Return", "Escape"):
            self.ecriture = False
        elif touche == "BackSpace":
            self.changer(self.texte[:-1], monde)
        elif caractere and caractere.isprintable() and len(self.texte) < LONGUEUR:
            self.changer(self.texte + caractere, monde)

    def changer(self, texte, monde):
        self.texte = texte
        if not texte:
            self.points = self.points[:0]
            return
        police = charger_police(22)
        larg = int(police.getlength(texte)) + 2
        img = Image.new("L", (larg, 30))
        ImageDraw.Draw(img).text((1, 0), texte, fill=255, font=police)
        y, x = np.nonzero(np.asarray(img) > 110)
        # On garde les étoiles déjà nées pour ne pas tout rallumer
        anciennes = {(a, b): n for a, b, _, n in self.points.tolist()} if len(self.points) else {}
        lettre = 0.0052
        gauche = 0.60 - larg * lettre / 2
        px = np.float32(gauche + x * lettre)
        py = np.float32(0.20 + y * 0.0125)
        ne = [anciennes.get((a, b), monde.t + 0.4 * h)
              for a, b, h in zip(px.tolist(), py.tolist(), np.random.rand(len(x)))]
        self.points = np.stack([px, py, np.random.rand(len(x)), ne], 1).astype(np.float32)

    def dessiner(self, g, monde):
        for x, y, h, ne in self.points.tolist():
            age = monde.t - ne
            if age < 0:
                continue
            eclat = 0.75 + 0.25 * np.sin(monde.t * (2 + 3 * h) + h * 20) + np.exp(-age * 4)
            g.point(x, y, "@" if eclat > 0.9 else "*", (min(255, 255 * eclat), min(255, 235 * eclat), 150 * eclat))
        if self.ecriture and monde.t % 0.8 < 0.4:
            fin = self.points[:, 0].max() + 0.015 if len(self.points) else 0.60
            for i in range(12):
                g.point(fin, 0.26 + i * 0.018, "|", (255, 255, 255))
