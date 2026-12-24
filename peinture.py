"""Le mode peinture à l'huile : de vrais coups de pinceau.

On part de bruit (des points au hasard) et on l'étale dans le sens du
tourbillon. Le bruit étalé ressemble aux poils d'un pinceau.
Tout est calculé avec de petits nombres entiers : c'est bien plus rapide.
"""

import numpy as np
from PIL import Image, ImageFilter

ANGLES = 64          # nombre de directions possibles
LONGUEUR = 6         # longueur d'un coup de pinceau
REDUCTION = 2.4      # on peint plus petit, puis on agrandit


class Peinture:
    def __init__(self, larg, haut):
        self.taille_finale = (larg, haut)
        self.w, self.h = int(larg / REDUCTION), int(haut / REDUCTION)
        # Une marge tout autour : les coups de pinceau peuvent dépasser
        self.marge = m = LONGUEUR * 2 + 2
        large = self.w + 2 * m
        grains = np.random.default_rng(3).integers(0, 256, (self.h + 2 * m, large), np.uint8)
        doux = np.asarray(Image.fromarray(grains).filter(ImageFilter.GaussianBlur(1.0)), np.float32)
        doux = (doux - doux.mean()) / doux.std()
        self.bruit = np.clip(doux * 40 + 128, 0, 255).astype(np.uint16).ravel()
        lignes, colonnes = np.arange(self.h) + m, np.arange(self.w) + m
        self.places = (lignes[:, None] * large + colonnes).astype(np.intp)
        # Pour chaque direction, les cases à regarder le long du trait
        a = np.arange(ANGLES) / ANGLES * np.pi
        self.pas = [(np.round(np.sin(a) * k * 1.9) * large + np.round(np.cos(a) * k * 1.9)).astype(np.intp)
                    for k in range(-LONGUEUR, LONGUEUR + 1)]

    def directions(self, angle):
        """Le numéro de direction de chaque pixel."""
        # Double angle : 0 et 180 degrés, c'est le même coup de pinceau
        petits = [Image.fromarray(f(2 * angle).astype(np.float32)) for f in (np.sin, np.cos)]
        # Une étape à demi-taille suffit pour l'angle, le calcul est 4 fois plus court
        moitie = (self.w // 2, self.h // 2)
        s, c = (np.asarray(p.resize(moitie, Image.BILINEAR)) for p in petits)
        numero = np.arctan2(s, c) / 2 / np.pi * ANGLES
        numero = Image.fromarray((numero.astype(np.int32) % ANGLES).astype(np.uint8))
        return np.asarray(numero.resize((self.w, self.h), Image.NEAREST)).astype(np.intp)

    def image(self, angle, color):
        numero = self.directions(angle)
        poils = np.zeros((self.h, self.w), np.uint16)
        for pas in self.pas:
            poils += np.take(self.bruit, self.places + np.take(pas, numero))
        poils = poils.astype(np.int16) - 128 * len(self.pas)
        # La peinture a de l'épaisseur : un côté clair, un côté sombre
        relief = poils.copy()
        relief[1:, 1:] -= poils[:-1, :-1]
        lumiere = np.clip(128 + (poils >> 3) + (relief >> 2), 45, 240).astype(np.uint16)

        petites = Image.fromarray(np.clip(color, 0, 255).astype(np.uint8))
        grandes = np.asarray(petites.resize((self.w, self.h), Image.BICUBIC))
        final = np.minimum((grandes * lumiere[..., None]) >> 7, 255).astype(np.uint8)
        return Image.fromarray(final).resize(self.taille_finale, Image.BILINEAR)
