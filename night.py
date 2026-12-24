"""
La Nuit étoilée (Van Gogh) en ASCII art animé.

Lancer :  python night.py
Quitter : touche Échap (ou fermer la fenêtre)
"""

import tkinter as tk

import numpy as np

from effets import COUCHES
from grille import Grille
from monde import Monde
from reglages import COLS, FONT, FPS, REVEAL_TIME, ROWS


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Starry Night — ASCII")
        self.root.configure(bg="#05070f")
        self.text = tk.Text(self.root, width=COLS, height=ROWS, bg="#05070f",
                            font=FONT, bd=0, highlightthickness=0, wrap="none")
        self.text.pack(padx=10, pady=10)
        self.root.bind("<Escape>", lambda e: self.root.destroy())
        self.tags = set()
        self.monde = Monde()
        self.grille = Grille(COLS, ROWS)
        self.couches = [Couche(self.monde) for Couche in COUCHES]
        self.apparition = self.grille.hasard.random((ROWS, COLS)) * 0.8 + self.grille.Y * 0.2
        self.tick()
        self.root.mainloop()

    def tag_for(self, r, g, b):
        """Une couleur = un tag tkinter (créé une seule fois)."""
        name = "#%02x%02x%02x" % (r, g, b)
        if name not in self.tags:
            self.text.tag_configure(name, foreground=name)
            self.tags.add(name)
        return name

    def peindre(self):
        """Dessine toutes les couches, de la plus loin à la plus proche."""
        for couche in self.couches:
            couche.dessiner(self.grille, self.monde)
        # Apparition progressive au début
        self.grille.chars[self.apparition > self.monde.t / REVEAL_TIME] = 0

    def afficher(self):
        lettres = np.array([chr(32 + i) for i in range(95)])[self.grille.chars]
        # On arrondit les couleurs pour ne pas créer des milliers de tags
        q = (np.clip(self.grille.color, 0, 255) // 24 * 24 + 12).astype(int)
        args = []
        for row in range(ROWS):
            run, run_tag = "", None
            for col in range(COLS):
                tag = self.tag_for(*q[row, col])
                if tag != run_tag and run:
                    args += [run, run_tag]
                    run = ""
                run_tag = tag
                run += lettres[row, col]
            args += [run + "\n", run_tag]
        self.text.config(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", *args)
        self.text.config(state="disabled")

    def tick(self):
        self.peindre()
        self.afficher()
        self.monde.t += 1 / FPS
        self.root.after(int(1000 / FPS), self.tick)


if __name__ == "__main__":
    App()
