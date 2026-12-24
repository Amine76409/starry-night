"""Une musique douce, fabriquée note par note avec des maths.

Pas de fichier à télécharger : on calcule les ondes, on écrit un .wav.
"""

import tempfile
import wave
from pathlib import Path

import numpy as np

try:
    import winsound           # le son marche seulement sur Windows
except ImportError:
    winsound = None

HZ = 22050
MESURE = 4.0                  # durée d'un accord, en secondes
# Les accords, en numéros de notes (69 = le La à 440 Hz)
ACCORDS = [(45, 52, 57, 60, 64), (41, 48, 57, 60, 65), (48, 55, 60, 64, 67), (43, 50, 59, 62, 67),
           (45, 52, 60, 64, 69), (38, 50, 57, 62, 65), (40, 52, 59, 64, 68), (45, 52, 57, 60, 64)]
MELODIE = [0, 2, 4, 3, 2, 4, 3, 1]     # quelle note de l'accord jouer


def frequence(note):
    return 440 * 2 ** ((note - 69) / 12)


def ajouter(piste, debut, son):
    """Ajoute un son. Ce qui dépasse la fin revient au début : la boucle est parfaite."""
    places = (int(debut * HZ) + np.arange(len(son))) % len(piste)
    piste[places] += son


def composer():
    piste = np.zeros(int(len(ACCORDS) * MESURE * HZ))
    for i, accord in enumerate(ACCORDS):
        # Une nappe : des notes longues qui montent et descendent doucement
        t = np.arange(int(MESURE * 1.6 * HZ)) / HZ
        forme = np.sin(np.pi * t / t[-1]) ** 2
        for note in accord:
            f = frequence(note)
            son = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.004 * t)
            ajouter(piste, i * MESURE, son * forme * 0.10)
        # Une boîte à musique par-dessus
        t = np.arange(int(2.5 * HZ)) / HZ
        for j, n in enumerate(MELODIE):
            f = frequence(accord[n] + 24)
            son = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 3 * t)) * np.exp(-t * 3)
            ajouter(piste, i * MESURE + j * MESURE / 8, son * 0.10)
    return piste / np.abs(piste).max() * 0.8


class Musique:
    def __init__(self):
        self.fichier = None
        self.joue = False
        self.depart = 0.0
        self.duree = len(ACCORDS) * MESURE
        self.volumes = np.zeros(1)

    def preparer(self):
        piste = composer()
        self.fichier = Path(tempfile.gettempdir()) / "starry_night.wav"
        son = (piste * 32767).astype("<i2")
        # Le volume, 20 fois par seconde
        tranches = np.abs(piste[: len(piste) // (HZ // 20) * (HZ // 20)]).reshape(-1, HZ // 20).mean(1)
        self.volumes = (tranches - tranches.min()) / (tranches.max() - tranches.min())
        with wave.open(str(self.fichier), "wb") as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(HZ)
            f.writeframes(son.tobytes())

    def force(self, t):
        """Le volume en ce moment (0 à 1) : sert à faire danser le ciel."""
        if not self.joue:
            return 0.0
        place = (t - self.depart) % self.duree
        return float(self.volumes[int(place * 20) % len(self.volumes)])

    def basculer(self, t=0.0):
        if winsound is None:
            return "la musique marche seulement sur Windows"
        if self.joue:
            self.arreter()
            return "musique coupée"
        if self.fichier is None:
            self.preparer()
        winsound.PlaySound(str(self.fichier), winsound.SND_ASYNC | winsound.SND_LOOP | winsound.SND_FILENAME)
        self.joue = True
        self.depart = t
        return "musique"

    def arreter(self):
        if self.joue:
            winsound.PlaySound(None, winsound.SND_PURGE)
        self.joue = False
