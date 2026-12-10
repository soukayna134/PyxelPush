# Pyxel Push

## Présentation du projet

**Pyxel Push est un jeu vidéo développé en Python avec la bibliothèque Pyxel**. 

Le principe du jeu est inspiré de Sokoban : le joueur doit déplacer des caisses afin de les placer sur des cibles pour terminer chaque niveau.

Le jeu comporte **3 niveaux** de difficulté progressive. Le joueur doit réfléchir à ses déplacements pour positionner correctement toutes les caisses sans se bloquer.

## Technologies utilisées

 **Python** : langage de programmation utilisé pour développer le jeu.
 **Pyxel** : bibliothèque permettant de créer et d'afficher le jeu en 2D.
 **Fichiers texte (.txt)** : utilisés pour stocker la disposition des différents niveaux.

## Structure du projet 

```text
Pyxel-Push/
│
├── main.py
│
├── niveau1.txt
├── niveau2.txt
├── niveau3.txt
│
└── README.md
```

 `main.py` : contient le code principal du jeu.
 `niveau1.txt` : contient la disposition du premier niveau.
 `niveau2.txt` : contient la disposition du deuxième niveau.
 `niveau3.txt` : contient la disposition du troisième niveau.
 `README.md` : présente le projet et explique son fonctionnement.

## Les symboles du jeu

Chaque caractère présent dans les fichiers texte représente un élément du jeu.

| Symbole | Élément | Couleur |
|:---:|---|---|
| `#` | Mur | Rouge |
| ` ` | Sol | Bleu foncé |
| `.` | Cible | Jaune |
| `$` | Caisse | Orange |
| `@` | Joueur | Vert |
| `*` | Caisse sur une cible | Vert foncé |
| `+` | Joueur sur une cible | Cyan |

## Fonctionnement du jeu

Le programme est organisé autour de plusieurs fonctions principales.

### 1. Chargement des niveaux

La fonction `charger_niveau()` permet d'ouvrir le fichier texte correspondant au niveau actuel.

Le contenu du fichier est ensuite transformé en une grille sous forme de liste de listes grâce à `splitlines()` et `list()`.

### 2. Initialisation du joueur

Le programme parcourt la grille pour rechercher la position initiale du joueur.

Les coordonnées sont stockées dans deux variables :
 `player_x` : position horizontale.
 `player_y` : position verticale.

### 3. Gestion des déplacements

La fonction `update()` gère les déplacements du joueur avec les flèches du clavier.

Elle vérifie le contenu de la case de destination :

 Si la case est vide, le joueur avance.
 Si la case contient une cible, le joueur avance sur celle-ci.
 Si la case contient une caisse, le programme vérifie si la case derrière est libre.
 Si la case contient un mur, le déplacement est impossible.

Le compteur de déplacements est également mis à jour après chaque mouvement réussi.

### 4. Affichage graphique

La fonction `draw()` permet de dessiner le niveau dans la fenêtre Pyxel.

Chaque case de la grille est représentée par un rectangle de couleur grâce à la fonction `pyxel.rect()`.

Les informations suivantes sont également affichées :
 Le niveau actuel.
 Le nombre de déplacements.
 Les commandes du jeu.
 Le message de victoire.

### 5. Gestion de la victoire

Le programme vérifie si toutes les cibles sont occupées par des caisses.

Lorsque le niveau est terminé, un message de victoire apparaît.

Le joueur peut ensuite appuyer sur la touche Entrée pour passer au niveau suivant.

Une fois le troisième niveau terminé, un message indique que le jeu est terminé.

## Commandes du jeu

| Touche | Action |
|---|---|
| ↑ | Déplacer le joueur vers le haut |
| ↓ | Déplacer le joueur vers le bas |
| ← | Déplacer le joueur vers la gauche |
| → | Déplacer le joueur vers la droite |
| R | Recommencer le niveau actuel |
| Entrée | Passer au niveau suivant après une victoire |
| Échap | Quitter le jeu |

## Paramètres graphiques

- Taille de la fenêtre : **256 × 256 pixels**
- Taille d'une case : **16 × 16 pixels**
- Nombre de niveaux : **3**
- Bibliothèque graphique : **Pyxel**

## Installation et lancement

### 1. Installer Python

Télécharger Python depuis le site officiel :

https://www.python.org/downloads/

### 2. Installer Pyxel

Ouvrir un terminal dans le dossier du projet et exécuter :

```bash
pip install pyxel
```

### 3. Lancer le jeu

Exécuter la commande suivante :

```bash
python main.py
```

La fenêtre du jeu s'ouvre automatiquement.

**Important :** les trois fichiers `niveau1.txt`, `niveau2.txt` et `niveau3.txt` doivent être présents dans le même dossier que `main.py`.


