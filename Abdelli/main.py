#J'importe la bibliothèque Pyxel#
import pyxel

niveau_actuel = 1

nombre_niveaux = 3

#Je crée une fonction pour charger un niveau#
def charger_niveau():
    with open(f"niveau{niveau_actuel}.txt", "r") as fichier:
        contenu = fichier.read()
    return contenu

#Je charge le niveau actuel#
contenu = charger_niveau()

#Je transforme chaque ligne de la liste en grille# 
grille = [list(ligne) for ligne in contenu.splitlines()]

#Je recherche la position du joueur#
for y, ligne in enumerate(grille):
        for x, caractere in enumerate(ligne):
            if caractere == "@" or caractere == "+":
                player_x = x
                player_y = y



TILE_SIZE = 16

#J'initialise le compteur de déplacements#
moves = 0

#J'initialise l'état de victoire#
victoire = False

#Je crée la fenêtre pyxel#
pyxel.init(256, 256, title="Pyxel Push")

#J'ai personnalisé les couleurs du jeu#
pyxel.colors[8] = 0xFF0000
pyxel.colors[11] = 0x00FF00

#Je gère le déplacement du joueur#
def update():
    global player_x, player_y, moves, grille, victoire, niveau_actuel, contenu

    #Je détecte la touche R#
    if pyxel.btnp(pyxel.KEY_R):

        #Je restaure la grille initiale#
        grille = [list(ligne) for ligne in contenu.splitlines()]

        #Je remets le compteur à zéro#
        moves = 0

        #Je mets en place l'état de victoire#
        victoire = False

        #Je recherche la position initiale du joueur#
        for y, ligne in enumerate(grille):
            for x, caractere in enumerate(ligne):
                if caractere == "@" or caractere == "+":
                    player_x = x
                    player_y = y
        return    

    #Je bloque les déplacements après la victoire#
    if victoire == True:
        if pyxel.btnp(pyxel.KEY_RETURN):

            if niveau_actuel < nombre_niveaux:
                niveau_actuel += 1

                #Je charge le nouveau niveau#
                contenu = charger_niveau()

                #Je crée la nouvelle grille#
                grille = [list(ligne) for ligne in contenu.splitlines()]

                #Je remets le compteur à zéro#
                moves = 0

                #Je réinitialise la victoire#
                victoire = False

                #Je recherche la nouvelle position du joueur#
                for y, ligne in enumerate(grille):
                    for x, caractere in enumerate(ligne):
                        if caractere == "@" or caractere == "+":
                            player_x = x
                            player_y = y
        return

    #Je conserve la position actuelle par défaut#
    new_x = player_x
    new_y = player_y

    if pyxel.btnp(pyxel.KEY_UP):
        new_x = player_x
        new_y = player_y - 1

    elif pyxel.btnp(pyxel.KEY_DOWN):
        new_x = player_x
        new_y = player_y + 1

    elif pyxel.btnp(pyxel.KEY_LEFT):
        new_x = player_x - 1
        new_y = player_y

    elif pyxel.btnp(pyxel.KEY_RIGHT):
        new_x = player_x + 1
        new_y = player_y

    else:
        return

    #Je récupère le contenu de la case de destination#
    case_destination = grille[new_y][new_x]

    #Je vérifie si la case de destination est libre#
    if case_destination == " " or case_destination == ".":

        #J'ajoute un déplacement au compteur#
        moves += 1

        #Je vérifie si le joueur quitte une cible
        if grille[player_y][player_x] == "+":
           grille[player_y][player_x] = "."
        else:
            grille[player_y][player_x] = " "

        #Je vérifie si le joueur arrive sur une cible#
        if case_destination == ".":
            grille[new_y][new_x] = "+"
        else:
            grille[new_y][new_x] = "@"

        #Je mets à jour les coordonnées du joueur#
        player_x = new_x
        player_y = new_y

    #Je vérifie si une caisse est devant le joueur# 
    elif case_destination == "$" or case_destination == "*":

        #Je calcule la direction du déplacement#
        dx = new_x - player_x
        dy = new_y - player_y

        caisse_x = new_x + dx
        caisse_y = new_y + dy

        #Je récupère le contenu de la case derrière la caisse#
        case_derriere = grille[caisse_y][caisse_x]

        #Je vérifie si la case derrière la caisse est libre#
        if case_derriere == " " or case_derriere == ".":

            #Je vérifie si la caisse arrive sur une cible#
            if case_derriere == ".":
                grille[caisse_y][caisse_x] = "*"
            else:
                grille[caisse_y][caisse_x] = "$"

            #Je libère l'ancienne position du joueur#
            if grille[player_y][player_x] == "+":
                grille[player_y][player_x] = "."
            else:
                grille[player_y][player_x] = " " 

            # Je vérifie si la caisse était sur une cible
            if case_destination == "*":
                grille[new_y][new_x] = "+"
            else:
                grille[new_y][new_x] = "@"

            #Je mets à jour les coordonnées du joueur#
            player_x = new_x
            player_y = new_y       

            #J'ajoute un déplacement au compteur#
            moves += 1

    #Je vérifie si le joueur a gagné#
    victoire = True

    for ligne in grille:
        for caractere in ligne:
            if caractere == "." or caractere == "+":
                victoire = False
 

#Je gère l'affichage du jeu
def draw():
    pyxel.cls(0)

    for y, ligne in enumerate(grille):
        for x, caractere in enumerate(ligne):
            if caractere == "#":
                pyxel.rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE, pyxel.COLOR_RED)
            elif caractere == " ":
                pyxel.rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE, pyxel.COLOR_NAVY)
            elif caractere == ".":
                pyxel.rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE, pyxel.COLOR_YELLOW)
            elif caractere == "$":
                pyxel.rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE, pyxel.COLOR_ORANGE)
            elif caractere == "@":
                pyxel.rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE, pyxel.COLOR_LIME)
            elif caractere == "*":
                pyxel.rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE, pyxel.COLOR_GREEN)
            elif caractere == "+":
                pyxel.rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE, pyxel.COLOR_CYAN)

    #J'affiche le niveau actuel#
    pyxel.text(5, 130, f"Niveau : {niveau_actuel}", pyxel.COLOR_WHITE)            

    #J'affiche le nombre de déplacements#
    pyxel.text(5, 140, f"Deplacements : {moves}", pyxel.COLOR_WHITE)

    #J'affiche les commandes du jeu#
    pyxel.text(5, 180, "Fleches : se deplacer", pyxel.COLOR_WHITE)
    pyxel.text(5, 190, "R : recommencer", pyxel.COLOR_WHITE)
    pyxel.text(5, 200, "Entree : niveau suivant", pyxel.COLOR_WHITE)
    pyxel.text(5, 210, "ESC : quitter", pyxel.COLOR_WHITE)

    #J'affiche le message de victoire#
    if victoire == True:
        if niveau_actuel == nombre_niveaux:
            pyxel.text(5, 155, "Bravo ! Jeu termine !", pyxel.COLOR_YELLOW)
        else:
            pyxel.text(5, 155, "Niveau termine !", pyxel.COLOR_YELLOW)
            pyxel.text(5, 165, "Appuyez sur Entree", pyxel.COLOR_WHITE)

#Je lance la boucle du jeu#
pyxel.run(update, draw)