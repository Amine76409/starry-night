"""
La Nuit étoilée (Van Gogh) en ASCII art animé.

Lancer :  python night.py
Quitter : touche Échap (ou fermer la fenêtre)
"""

import tkinter as tk

import numpy as np

# ---------------- Réglages ----------------
COLS, ROWS = 150, 52      # taille de l'image en caractères
FPS = 15                  # images par seconde
CHAR_RATIO = 2.0          # un caractère est ~2 fois plus haut que large
REVEAL_TIME = 3.0         # durée de l'apparition au début (secondes)
FONT = ("Consolas", 9)

# Tourbillons du ciel : (centre x, centre y, rayon, force, vitesse)
SWIRLS = [
    (0.45, 0.30, 0.20, 5.0, 0.6),   # le grand tourbillon du milieu
    (0.65, 0.38, 0.12, -4.0, 0.8),  # le petit, qui tourne dans l'autre sens
    (0.25, 0.22, 0.10, 3.5, 1.0),
]
