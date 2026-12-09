#J'importe la bibliothèque Pyxel#
import pyxel

#Je lis mon fichier niveau1#
with open("niveau1.txt", "r") as fichier:
    contenu = fichier.read()

#Je transforme chaque ligne de la liste en grille# 
grille = [list(ligne) for ligne in contenu.splitlines()]

#Je recherche la position du joueur#
for y, ligne in enumerate(grille):
        for x, caractere in enumerate(ligne):
            if caractere == "@" or caractere == "+":
                player_x = x
                player_y = y

print(player_x, player_x)

#J'affiche la grille dans le terminal#
print(grille)

TILE_SIZE = 16

#Je crée la fenêtre pyxel#
pyxel.init(256, 256, title="Pyxel Push")

#J'ai personnalisé les couleurs du jeu#
pyxel.colors[8] = 0xFF0000
pyxel.colors[11] = 0x00FF00

# Je gère le déplacement du joueur
def update():
    global player_x, player_y

    # Je conserve la position actuelle par défaut
    new_x = player_x
    new_y = player_y

    if pyxel.btnp(pyxel.KEY_UP):
        new_x = player_x
        new_y = player_y - 1
        print(new_x, new_y)

    elif pyxel.btnp(pyxel.KEY_DOWN):
        new_x = player_x
        new_y = player_y + 1
        print(new_x, new_y)

    elif pyxel.btnp(pyxel.KEY_LEFT):
        new_x = player_x - 1
        new_y = player_y
        print(new_x, new_y)

    elif pyxel.btnp(pyxel.KEY_RIGHT):
        new_x = player_x + 1
        new_y = player_y
        print(new_x, new_y)

    else:
        return

    # Je récupère le contenu de la case de destination
    case_destination = grille[new_y][new_x]
    print(repr(case_destination))

    # Je vérifie si la case de destination est libre
    if case_destination == " ":
        print("Déplacement autorisé")
        grille[player_y][player_x] = " "
        grille[new_y][new_x] = "@"

        # Je mets à jour les coordonnées du joueur
        player_x = new_x
        player_y = new_y
        print(grille)


#Je gère l'affichage du jeu# 
def draw():
  pyxel.cls(0)

  for y, ligne in enumerate(grille):
        for x, caractere in enumerate(ligne):
            if caractere == "#":
                pyxel.rect(x=x * TILE_SIZE, y=y * TILE_SIZE, w= TILE_SIZE, h= TILE_SIZE, col= 8)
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