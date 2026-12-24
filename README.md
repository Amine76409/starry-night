# Starry Night 🌌

*La Nuit étoilée* de Van Gogh, vivante, en ASCII art. **Passe la souris dans le ciel : la peinture se remue vraiment.**

## Lancer

Double-clique sur **`lancer.bat`**, ou :

```bash
python -m pip install -r requirements.txt
python night.py
```

## Ce qu'on peut faire

| Action | Effet |
|---|---|
| Bouger la souris | le vent remue le ciel, plie le cyprès, pousse la fumée et la neige |
| Clic | étoiles filantes |
| Clic droit | allume une nouvelle étoile |
| **P** | passe de l'ASCII à la **peinture à l'huile** |
| **T** | écris un mot : il apparaît dans les étoiles |
| **N** | nuit, aube, jour, crépuscule |
| **M** | neige, pluie, orage |
| **A** | aurore boréale |
| **C** | 6 styles de couleurs |
| **S** | musique (Windows) : les étoiles dansent avec elle |
| **X** / **G** | photo PNG / GIF animé, dans le dossier `souvenirs` |
| **F11** / **H** / **Échap** | plein écran / aide / quitter |

La lune a la **vraie forme de ce soir**, calculée avec la date.

## Comment ça marche

- **Le vent** (`vent.py`) est un petit simulateur de fluide : l'air se déplace, ne peut pas se tasser, et crée des tourbillons tout seul.
- **Les coups de pinceau** (`peinture.py`) : on étale des points au hasard dans le sens du tourbillon. Ça fait comme les poils d'un pinceau.
- **La musique** (`musique.py`) n'est pas un fichier : chaque note est une onde calculée avec numpy.
- **Les couches** (`effets/`) : ciel, étoiles, collines, rivière, village... sont dessinées une par une. Pour ajouter un effet, on crée une classe et on l'ajoute dans `effets/__init__.py`.
- **La vitesse** (`rendu.py`) : la forme des lettres est dessinée une seule fois, puis recopiée.

## Tests et vitesse

```bash
python -m unittest
python mesure.py
```
