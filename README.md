# Starry Night — ASCII

*La Nuit étoilée* de Van Gogh en ASCII art animé, en Python.

Le ciel tourbillonne, les étoiles et la lune pulsent, le cyprès ondule comme une flamme, et l'image apparaît petit à petit au lancement.

## Lancer

```bash
pip install -r requirements.txt
python night.py
```

Touche **Échap** pour quitter.

## Comment ça marche

- `paint(u, v, t, z)` calcule chaque image avec numpy :
  1. le ciel : on tord l'espace autour de chaque tourbillon (`SWIRLS`), puis on dessine des « coups de pinceau » (`- / | \`) qui suivent le sens du tourbillon ;
  2. les étoiles et la lune : un cœur jaune et des halos qui pulsent ;
  3. les collines, le village (fenêtres allumées) et le clocher ;
  4. le cyprès ;
  5. l'apparition progressive au début.
- L'affichage se fait dans une fenêtre `tkinter` (un tag de couleur par teinte).

Tu peux modifier `SWIRLS`, `STARS`, `COLS`, `ROWS` ou `FPS` en haut du fichier.
