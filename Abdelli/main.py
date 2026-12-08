#J'importe la bibliothèque Pyxel#
import pyxel

#Je lis mon fichier niveau1#
with open("niveau1.txt", "r") as fichier:
    contenu = fichier.read()

#Je sépare le contenu en plusieurs lignes
grille = contenu.splitlines()

#Je recherche la position du joueur
for y, ligne in enumerate(grille):
        for x, caractere in enumerate(ligne):
            if caractere == "@" or caractere == "+":
                player_x = x
                player_y = y

print(player_x, player_x)

#J'affiche la grille dans le terminal
print(grille)

TILE_SIZE = 16

#Je crée la fenêtre pyxel#
pyxel.init(256, 256, title="Pyxel Push")

def update():
    pass 

def draw():
  pyxel.cls(0)

  for y, ligne in enumerate(grille):
        for x, caractere in enumerate(ligne):
            if caractere == "#":
                pyxel.rect(x=x * TILE_SIZE, y=y * TILE_SIZE, w= TILE_SIZE, h= TILE_SIZE, col= 13)
            elif caractere == " ":
                pyxel.rect(x=x * TILE_SIZE, y=y * TILE_SIZE, w= TILE_SIZE, h= TILE_SIZE, col= 1)
            elif caractere == ".":
                pyxel.rect(x=x * TILE_SIZE, y=y * TILE_SIZE, w= TILE_SIZE, h= TILE_SIZE, col= 10)
            elif caractere == "$":
                pyxel.rect(x=x * TILE_SIZE, y=y * TILE_SIZE, w= TILE_SIZE, h= TILE_SIZE, col= 9)
            elif caractere == "@":
                pyxel.rect(x=x * TILE_SIZE, y=y * TILE_SIZE, w= TILE_SIZE, h= TILE_SIZE, col= 11)
            elif caractere == "*":
                pyxel.rect(x=x * TILE_SIZE, y=y * TILE_SIZE, w= TILE_SIZE, h= TILE_SIZE, col= 3)
            elif caractere == "+":
                pyxel.rect(x=x * TILE_SIZE, y=y * TILE_SIZE, w= TILE_SIZE, h= TILE_SIZE, col= 12)            





#Je lance la boucle du jeu#
pyxel.run(update, draw)