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
