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

# Étoiles : (x, y, rayon)
STARS = [
    (0.08, 0.10, 0.030), (0.26, 0.07, 0.025), (0.52, 0.08, 0.028),
    (0.70, 0.12, 0.032), (0.22, 0.42, 0.026), (0.78, 0.30, 0.040),
    (0.42, 0.50, 0.022), (0.96, 0.42, 0.028), (0.60, 0.55, 0.020),
]

MOON = (0.88, 0.13, 0.07)  # (x, y, rayon)

# ---------------- La grille ----------------
# X et Y vont de 0 à 1 (Y vers le bas)
X, Y = np.meshgrid((np.arange(COLS) + 0.5) / COLS, (np.arange(ROWS) + 0.5) / ROWS)
ASPECT = COLS / (ROWS * CHAR_RATIO)   # largeur / hauteur réelle de l'image
PX = X * ASPECT                       # X corrigé pour avoir des cercles ronds

rng = np.random.default_rng(7)
REVEAL = rng.random((ROWS, COLS)) * 0.8 + Y * 0.2   # ordre d'apparition des cases

# Maisons du village : (x, largeur, hauteur du toit)
HOUSES = [(x, rng.uniform(0.025, 0.05), rng.uniform(0.78, 0.86))
          for x in np.arange(0.30, 0.97, 0.06)]


def dist(cx, cy):
    """Distance de chaque case au point (cx, cy)."""
    return np.sqrt((PX - cx * ASPECT) ** 2 + (Y - cy) ** 2)


def mix(c1, c2, a):
    """Mélange deux couleurs RGB selon a (0 = c1, 1 = c2)."""
    a = np.clip(a, 0, 1)[..., None]
    return np.array(c1) * (1 - a) + np.array(c2) * a


def stroke_chars(phase):
    """Choisit - / | \\ selon le sens des coups de pinceau."""
    gy, gx = np.gradient(phase, 1 / ROWS, ASPECT / COLS)
    angle = (np.arctan2(gy, gx) + np.pi / 2) % np.pi      # sens du trait
    idx = np.round(angle / (np.pi / 4)).astype(int) % 4
    return np.array(["-", "\\", "|", "/"])[idx]


def paint(u, v, t, z):
    """Calcule une image : renvoie (caractères, couleurs RGB)."""
    # 1) Le ciel : on tord l'espace autour de chaque tourbillon
    uu, vv = u.copy(), v.copy()
    for cx, cy, r, force, speed in SWIRLS:
        dx = uu - cx * ASPECT
        dy = vv - cy
        g = np.exp(-(dx * dx + dy * dy) / (r * r))
        th = g * (force + 0.6 * np.sin(t * speed))
        c, s = np.cos(th), np.sin(th)
        uu = cx * ASPECT + c * dx - s * dy
        vv = cy + s * dx + c * dy

    phase = vv * 45 + np.sin(uu * 4 + t * 0.3) * 1.5 - t * 1.5
    wave = 0.5 + 0.5 * np.sin(phase)
    chars = stroke_chars(phase)
    color = mix((25, 55, 135), (100, 155, 230), wave)
    color = mix(color, (170, 205, 235), (wave - 0.8) * 4)   # reflets clairs

    # 2) Étoiles et lune : un cœur jaune + des halos qui pulsent
    glow = np.zeros_like(u)
    for sx, sy, r in STARS + [MOON]:
        d = dist(sx, sy)
        rings = 0.5 + 0.5 * np.sin(d * 120 - t * 3)
        halo = np.clip(1 - d / (r * 2.6), 0, 1) ** 0.7
        glow = np.maximum(glow, halo * (0.55 + 0.45 * rings))
    color = mix(color, (240, 215, 90), glow * 1.3)
    bright = glow > 0.45
    level = np.clip((glow * 10).astype(int), 0, 9)
    chars = np.where(bright, np.array(list(" .:-=+*o#@"))[level], chars)

    # La lune en croissant
    moon = (dist(MOON[0], MOON[1]) < MOON[2] * 0.75) & \
           (dist(MOON[0] + 0.02, MOON[1] - 0.02) > MOON[2] * 0.6)
    chars = np.where(moon, "@", chars)
    color = np.where(moon[..., None], np.array((255, 230, 110)), color)

    # 3) Les collines
    horizon = 0.70 + 0.04 * np.sin(X * 7) + 0.02 * np.sin(X * 17 + 1)
    hills = Y > horizon
    hill_wave = 0.5 + 0.5 * np.sin(X * 40 + Y * 25 - t)
    chars = np.where(hills, np.where(hill_wave > 0.5, "~", "_"), chars)
    color = np.where(hills[..., None], mix((20, 40, 70), (50, 80, 110), hill_wave), color)

    # 4) Le village : maisons, fenêtres allumées, clocher
    for hx, hw, top in HOUSES:
        house = (np.abs(X - hx) < hw / 2) & (Y > top) & (Y < 0.97)
        window = house & ((np.arange(COLS) + np.arange(ROWS)[:, None]) % 3 == 0)
        chars = np.where(house, "#", chars)
        color = np.where(house[..., None], np.array((45, 55, 90)), color)
        chars = np.where(window, "o", chars)
        color = np.where(window[..., None], np.array((240, 200, 80)), color)
    steeple = (np.abs(X - 0.56) < 0.006 + (Y - 0.60) * 0.05) & (Y > 0.60) & (Y < 0.85)
    chars = np.where(steeple, "A", chars)
    color = np.where(steeple[..., None], np.array((60, 70, 110)), color)

    # 5) Le cyprès (la grande "flamme" sombre à gauche)
    width = 0.075 * np.clip((Y - 0.04) / 0.96, 0, 1) ** 0.8
    width = width * (1 + 0.25 * np.sin(Y * 40 + t * 0.8))
    cypress = np.abs(X - 0.16 - 0.02 * np.sin(Y * 12 + t * 0.5)) < width
    tree_wave = 0.5 + 0.5 * np.sin(Y * 60 + X * 30 - t * 2)
    chars = np.where(cypress, np.where(tree_wave > 0.5, ")", "("), chars)
    color = np.where(cypress[..., None], mix((30, 60, 35), (95, 125, 60), tree_wave), color)

    # 6) Apparition progressive au début
    hidden = REVEAL > z
    chars = np.where(hidden, " ", chars)
    return chars, color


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
        self.t = 0.0
        self.tick()
        self.root.mainloop()

    def tag_for(self, r, g, b):
        """Une couleur = un tag tkinter (créé une seule fois)."""
        name = "#%02x%02x%02x" % (r, g, b)
        if name not in self.tags:
            self.text.tag_configure(name, foreground=name)
            self.tags.add(name)
        return name

    def tick(self):
        z = self.t / REVEAL_TIME
        chars, color = paint(PX, Y, self.t, z)
        # On arrondit les couleurs pour ne pas créer des milliers de tags
        q = (np.clip(color, 0, 255) // 24 * 24 + 12).astype(int)

        # On regroupe les caractères qui ont la même couleur (plus rapide)
        args = []
        for row in range(ROWS):
            run, run_tag = "", None
            for col in range(COLS):
                tag = self.tag_for(*q[row, col])
                if tag != run_tag and run:
                    args += [run, run_tag]
                    run = ""
                run_tag = tag
                run += chars[row, col]
            args += [run + "\n", run_tag]

        self.text.config(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", *args)
        self.text.config(state="disabled")

        self.t += 1 / FPS
        self.root.after(int(1000 / FPS), self.tick)


if __name__ == "__main__":
    App()
