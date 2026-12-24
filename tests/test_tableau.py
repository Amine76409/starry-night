"""Tests du tableau (pas besoin d'écran).  Lancer :  python -m unittest"""

import unittest
from datetime import datetime, timezone

import numpy as np

import lune
from effets import COUCHES
from effets.constellation import Constellation
from grille import Grille
from monde import Monde
from musique import composer
from peinture import Peinture
from rendu import Lettres
from styles import STYLES, Style
from vent import Vent


class TestTableau(unittest.TestCase):
    def test_toutes_les_couches_a_toutes_les_tailles(self):
        for cols, rows in [(40, 20), (170, 56), (275, 77)]:
            monde, g = Monde(cols, rows), Grille(cols, rows)
            couches = [C(monde) for C in COUCHES]
            for i in range(8):
                monde.t, monde.dt = i * 0.5, 0.05
                monde.bouger_souris(0.1 + i * 0.1, 0.5)
                monde.vent.avancer(0.05)
                for couche in couches:
                    for action in ("clic", "clic_droit"):
                        if hasattr(couche, action):
                            getattr(couche, action)(0.99, 0.01, monde)
                    if hasattr(couche, "suivant"):
                        couche.suivant(monde)
                    g.decaler(0.05)
                    couche.dessiner(g, monde)
            self.assertLess(g.chars.max(), 95)
            self.assertTrue(np.isfinite(g.color).all())

    def test_le_vent_pousse_puis_se_calme(self):
        vent = Vent(80, 30)
        vent.pousser(0.5, 0.5, 60, 0)
        for _ in range(5):
            vent.avancer(1 / 30)
        self.assertGreater(np.abs(vent.dx).max(), 1)
        for _ in range(1500):
            vent.avancer(1 / 30)
        self.assertTrue(vent.calme)

    def test_vent_tres_fort(self):
        vent = Vent(80, 30)
        for _ in range(50):
            vent.pousser(0.5, 0.5, 5000, -5000)
            vent.avancer(0.1)
        self.assertTrue(np.isfinite(vent.dx).all())

    def test_phases_de_la_lune(self):
        pleine = datetime(2024, 12, 15, 9, 2, tzinfo=timezone.utc)
        nouvelle = datetime(2024, 12, 30, 22, 27, tzinfo=timezone.utc)
        self.assertAlmostEqual(lune.phase(pleine), 0.5, delta=0.03)
        self.assertEqual(lune.nom(lune.phase(nouvelle)), "Nouvelle lune")

    def test_constellation(self):
        monde, ciel = Monde(80, 30), Constellation(None)
        for lettre in "Amine":
            ciel.lettre("", lettre, monde)
        self.assertGreater(len(ciel.points), 50)
        for _ in range(9):
            ciel.lettre("BackSpace", "", monde)
        self.assertEqual(len(ciel.points), 0)

    def test_images(self):
        g = Grille(40, 20)
        lettres = Lettres(12)
        image = lettres.image(g.chars, g.color)
        self.assertEqual(image.size, (40 * lettres.larg, 20 * lettres.haut))
        self.assertEqual(Peinture(*image.size).image(g.angle, g.color).size, image.size)

    def test_styles(self):
        style = Style()
        for _ in STYLES:
            self.assertEqual(style.appliquer(np.ones((4, 5, 3), np.float32)).shape, (4, 5, 3))
            style.suivant()
        self.assertEqual(style.numero, 0)

    def test_musique(self):
        piste = composer()
        self.assertLessEqual(np.abs(piste).max(), 1)
        self.assertLess(abs(piste[0] - piste[-1]), 0.1)     # la boucle ne claque pas


if __name__ == "__main__":
    unittest.main()
