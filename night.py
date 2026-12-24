"""
La Nuit étoilée (Van Gogh) en ASCII art animé.

Lancer :  python night.py
Aide    : touche H
Quitter : touche Échap (ou fermer la fenêtre)
"""

import time
import tkinter as tk

from PIL import ImageTk

from effets import COUCHES
from grille import Grille
from monde import Monde
from musique import Musique
from peinture import Peinture
from reglages import COLS, FOND, FPS, REVEAL_TIME, ROWS, TAILLE_LETTRE
from rendu import Lettres
from souvenirs import Souvenirs
from styles import Style


AIDE = """\
SOURIS        remue le ciel
CLIC          étoiles filantes
CLIC DROIT    nouvelle étoile

P  peinture à l'huile       N  nuit, aube, jour...
T  écrire dans le ciel      M  neige, pluie, orage
A  aurore boréale           C  couleurs
S  musique                  X  photo
G  GIF animé                F11  plein écran
H  cacher cette aide        Échap  quitter"""


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Starry Night — H pour l'aide")
        self.root.configure(bg=FOND)
        self.toile = tk.Label(self.root, bd=0, bg=FOND)
        self.toile.pack(expand=True)
        self.huile = False        # False = lettres, True = peinture à l'huile
        self.plein_ecran = False
        # Les touches : chaque lettre lance une action
        self.touches = {"h": self.changer_aide, "n": self.changer_heure, "f11": self.changer_ecran, "m": lambda: self.changer("Meteo"),
                        "x": lambda: self.dire(self.souvenirs.photo(self.image)),
                        "g": lambda: self.dire(self.souvenirs.filmer()),
                        "p": self.changer_mode, "s": lambda: self.dire(self.musique.basculer(self.monde.t)),
                        "t": self.ecrire, "c": lambda: self.dire(self.style.suivant()), "escape": self.root.destroy,
                        "a": lambda: self.changer("Aurore")}
        self.root.bind("<Key>", self.on_touche)
        self.style = Style()
        self.musique = Musique()
        self.souvenirs = Souvenirs()
        self.image = None         # la dernière image affichée
        self.aide = tk.Label(self.root, text=AIDE, justify="left", bg="#0b1230", fg="#ffe9a8",
                             font=("Consolas", 11), padx=16, pady=12)
        self.monde = None
        self.construire(COLS, ROWS, TAILLE_LETTRE)
        self.toile.bind("<Motion>", self.on_souris)
        self.toile.bind("<Leave>", self.on_sortie)
        self.toile.bind("<Button-1>", lambda e: self.prevenir("clic", e))
        self.toile.bind("<Button-3>", lambda e: self.prevenir("clic_droit", e))
        self.tick()
        self.root.mainloop()
        self.musique.arreter()

    def construire(self, cols, rows, taille_lettre):
        """Prépare le tableau pour une taille de fenêtre."""
        avant = self.monde
        self.monde = Monde(cols, rows)
        if avant:                         # on garde l'heure et l'ambiance
            self.monde.debut, self.monde.t = avant.debut, avant.t
            self.monde.ambiance = avant.ambiance
        else:
            self.couches = [Couche(self.monde) for Couche in COUCHES]
        self.lettres = Lettres(taille_lettre)
        self.grille = Grille(cols, rows)
        self.apparition = self.grille.hasard.random((rows, cols)) * 0.8 + self.grille.Y * 0.2
        taille = (cols * self.lettres.larg, rows * self.lettres.haut)
        self.peinture = Peinture(*taille)
        self.photo = ImageTk.PhotoImage("RGB", taille)
        self.toile.configure(image=self.photo)

    def changer_ecran(self):
        self.plein_ecran = not self.plein_ecran
        self.root.attributes("-fullscreen", self.plein_ecran)
        if self.plein_ecran:
            # Des lettres plus grandes, juste assez pour remplir l'écran
            larg, haut = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
            taille = max(8, round(TAILLE_LETTRE * larg / (COLS * Lettres(TAILLE_LETTRE).larg)))
            essai = Lettres(taille)
            self.construire(-(-larg // essai.larg), -(-haut // essai.haut), taille)
        else:
            self.construire(COLS, ROWS, TAILLE_LETTRE)

    def on_touche(self, event):
        ciel = self.couche("Constellation")
        if ciel.ecriture:
            ciel.lettre(event.keysym, event.char, self.monde)
            return
        action = self.touches.get(event.keysym.lower())
        if action:
            action()

    def changer_heure(self):
        self.dire(self.monde.ambiance.suivante())

    def changer_mode(self):
        self.huile = not self.huile
        self.dire("peinture à l'huile" if self.huile else "ASCII")

    def changer_aide(self):
        if self.aide.winfo_ismapped():
            self.aide.place_forget()
        else:
            self.aide.place(x=16, y=16)

    def ecrire(self):
        self.couche("Constellation").ecriture = True
        self.dire("écris un mot, puis Entrée")

    def couche(self, nom):
        """Retrouve une couche par son nom."""
        return next(c for c in self.couches if type(c).__name__ == nom)

    def changer(self, nom):
        self.dire(self.couche(nom).suivant(self.monde))

    def dire(self, texte):
        """Écrit un petit message dans le titre de la fenêtre."""
        self.root.title(f"Starry Night — {texte}")

    def on_souris(self, event):
        self.monde.bouger_souris(event.x / self.toile.winfo_width(),
                                 event.y / self.toile.winfo_height())

    def on_sortie(self, event):
        self.monde.souris = None

    def prevenir(self, action, event):
        """Prévient toutes les couches qui s'intéressent à ce clic."""
        x = event.x / self.toile.winfo_width()
        y = event.y / self.toile.winfo_height()
        for couche in self.couches:
            if hasattr(couche, action):
                decalage = getattr(couche, "PROCHE", 0) * self.monde.camera
                getattr(couche, action)(x + decalage, y, self.monde)

    def peindre(self):
        """Dessine toutes les couches, de la plus loin à la plus proche."""
        for couche in self.couches:
            self.grille.decaler(getattr(couche, "PROCHE", 0) * self.monde.camera)
            couche.dessiner(self.grille, self.monde)
        # Apparition progressive au début
        self.grille.chars[self.apparition > self.monde.t / REVEAL_TIME] = 0

    def afficher(self):
        color = self.style.appliquer(self.grille.color)
        if self.huile:
            image = self.peinture.image(self.grille.angle, color)
        else:
            image = self.lettres.image(self.grille.chars, color)
        self.photo.paste(image)
        self.image = image
        self.souvenirs.image(image)

    def tick(self):
        debut = time.perf_counter()
        self.monde.avancer()
        self.monde.musique = self.musique.force(self.monde.t)
        self.peindre()
        self.afficher()
        passe = time.perf_counter() - debut
        self.root.after(max(1, round((1 / FPS - passe) * 1000)), self.tick)


if __name__ == "__main__":
    App()
