#J'importe la bibliothèque Pyxel#
import pyxel

#Je lis mon fichier niveau1#
with open("niveau1.txt", "r") as fichier:
    contenu = fichier.read()

#Je sépare le contenu en plusieurs lignes
grille = contenu.splitlines()

#J'affiche la grille dans le terminal
print(grille)

TILE_SIZE = 16

#Je crée la fenêtre pyxel#
pyxel.init(256, 256, title="Pyxel Push")

def update():
    pass 

def draw():
  pyxel.cls(0)




#Je lance la boucle du jeu#
pyxel.run(update, draw)