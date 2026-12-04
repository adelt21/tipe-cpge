################## ULTIMATE  TICTACTOE #####################

import numpy as np
import time
from random import randint
import copy as cp


#################################
### Fonctions d'usages divers  ###
#################################


# Retourne l'indice du max  d'une liste
def recherche_max_indice(liste):
    indice_max = 0
    for i in range(len(liste)):
        if liste[i] > liste[indice_max]:
            indice_max = i
    return indice_max


#############################
### Implémentation du jeu ###
#############################

# Liste des combinaisons  victorieuses possibles
L_Victoire = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [
    0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]


# Création du plateau
def board():
    return np.array([["_"] * 9 for _ in range(9)])


# Convertion du tableau
def convert(Plateau):
    N_plateau = [aux(Plateau[i]) for i in range(len(Plateau))]
    return aux(N_plateau)


# Division d'une liste de  9 éléments en 3 sous-listes
def aux(L):
    return [L[:3], L[3:6], L[6:9]]


# Affichage du plateau
def afficher_plateau(Plateau):
    liste_grille = convert(Plateau)
    for l_g in liste_grille:   # Pour chaque ligne de grilles
        for ligne in range(3):  # Pour chaque ligne de cases
            for c_g in l_g:    # Pour chaque colonne de  grilles
                print("| ", end="")
                for case in c_g[ligne]:  # Pour chaque case
                    print(case + " | ", end="")
                print("  ", end="")
            print("\n")
        print("-" * 45)
    print("\n"*2)


# Coup joué par un joueur
def coup(J, Plateau, G, L_case_gagnée, L_grille_gagnée):

    # Si l'adversaire nous fait  joué dans une grille déjà gagnée
    if G in L_grille_gagnée[J] or G in L_grille_gagnée[(J+1) % 2]:

        G = input("Quelle Grille ?")
        C = input("Quelle Case  ?")
        # Test si le coup est conforme
        if G.isdigit() and C.isdigit() and int(G) in range(9) and int(C) in range(9): # Test si le coup est conforme
            G, C = int(G), int(C)
            if Plateau[G][C] == '_':           # Si le coup est valide
                Plateau[G][C] = J
                L_case_gagnée[J][G].append(C)
                return Plateau, G, C, L_case_gagnée
            else:                             # S'il est invalide
                print("Coup invalide. Rejouez")
                return coup(J, Plateau, G, L_case_gagnée, L_grille_gagnée)
        else:  # Coup non conforme
            print("Coup non conforme. Rejouez")
            return coup(J, Plateau, G, L_case_gagnée, L_grille_gagnée)

    # Dans le cas général
    C = input("Quelle case?")
    if C.isdigit() and int(C) in range(9):  # Test si le coup est conforme
        C = int(C)
        if Plateau[G][C] == '_':    # Si le coup est valide
            Plateau[G][C] = J
            L_case_gagnée[J][G].append(C)
            return Plateau, G, C, L_case_gagnée
        else:                       # S'il est invalide
            print("Coup invalide. Rejouez")
            return coup(J, Plateau, G, L_case_gagnée, L_grille_gagnée)

    # Coup non conforme
    print("Coup non conforme. Rejouez")
    return coup(J, Plateau, G, L_case_gagnée, L_grille_gagnée)


# Recherche la liste des  cases vides du plateau
def cases_vides(Plateau):
    n = len(Plateau)
    L = []
    for i in range(n):
        for j in range(n):
            if Plateau[i][j] == "_":
                L.append([i, j])
    return L


# Recherche la liste des  coups jouables dans une situation et pour un joueur  donnés
def coups_jouables(Plateau, dernier_coup):
    # Récupération de l'indice de la case du dernier coup
    k = dernier_coup[1]
    l = []
    for i in range(len(Plateau[k])):    # Parcours de la grille d'indice  k
        if Plateau[k][i] == "_":  # Si la case est vide
            l.append([k, i])
    if len(l) != 0:             # Si la grille k n'est pas  remplie
        return l
    # Sinon on peut jouer dans  une case vide du plateau
    return cases_vides(Plateau)

# Test si la grille a été gagnée


def grille_gagnée(J, Plateau, G, C, L_case_gagnée, L_grille_gagnée):
    for N1 in L_case_gagnée[J][G]:
        for N2 in L_case_gagnée[J][G]:
            # Toutes les combinaisons  possibles rangées par ordre croissant (m^eme format que L_victoire)
            Win = sorted([C, N1, N2])
            if Win in L_Victoire:
                L_grille_gagnée[J].append(G)
                # La grille gagnée est remplie entièrement par le symbole du joueur
                for case in range(len(Plateau[G])):
                    Plateau[G][case] = J
                    L_case_gagnée[J][G] = range(9)
                # Liste actualisée , variable victoire de la grille ( 1 : gagnée / 0 : sinon )
                return L_grille_gagnée, 1
    return L_grille_gagnée, 0


# Test si un joueur a aligné 3 grilles et donc gagné
def victoire(J, L_grille_gagnée, G):
    for N1 in L_grille_gagnée[J]:
        for N2 in L_grille_gagnée[J]:
            Win = sorted([G, N1, N2])
            if Win in L_Victoire:
                # Variable victoire de la  partie ( 1 : gagnée / 0 : sinon )
                return 1
    return 0


# Initialisation du jeu
def init():
    Plateau = board()
    G = input("Quelle Grille ?")
    C = input("Quelle Case ?")
    if G.isdigit() and C.isdigit() and int(G) in range(9) and int(C) in range(9):
        # Liste présentant les cases gagnées par chaque joueur/ Pareil pour les grilles
        L_case_gagnée, L_grille_gagnée = [[[] for _ in range(9)] for _ in range(2)], [
            [], []]
        G, C = int(G), int(C)
        Plateau[G][C] = 0
        afficher_plateau(Plateau)
        L_case_gagnée[0][G].append(C)
        return 1, Plateau, C, L_case_gagnée, L_grille_gagnée, 0
    print("Coup non conforme. Rejouez")
    return init()


# Déroulement du jeu
def ultimate_tictactoe():
    J, Plateau, G, L_case_gagnée, L_grille_gagnée, v_grille = init()# Initialisation
    nb_coup, v = 0, 0    # Nombre de coups et variable  de victoire
    while nb_coup < 81 and v == 0:
        Plateau, G, C, L_case_gagnée = coup(
            J, Plateau, G, L_case_gagnée, L_grille_gagnée)# Le coup est joué
        afficher_plateau(Plateau)
        # Test si le joueur a gagné une grille et actualise la liste
        L_grille_gagnée, v_grille = grille_gagnée(
            J, Plateau, G, C, L_case_gagnée, L_grille_gagnée)
        # Si une grille a été gagnée, test si le joueur a gagné la partie
        if v_grille == 1:
            v = victoire(J, L_grille_gagnée, G)
        J = (J+1) % 2
        G = C           # Le choix de la grille est  forcé pour le coup suivant
        nb_coup += 1

    # Résultat de la partie
    if nb_coup == 81:
        return "Egalité !!!"
    else:
        return "Le joueur", J, "a gagné la partie !!!"


##############################
##### Algorithme Minimax  #####
##############################


# Création d'un plateau attribuant un poids fixe aux cases vides
def Poids_fixe(Plateau, cote, coin, centre):
    L = cases_vides(Plateau)
    T = [[0] * 9 for _ in range(9)]
    for i in range(9):
        for j in range(9):
            if i in [0, 2, 6, 8] and [i, j] in L:   # Grille = Coin
                if j in [0, 2, 6, 8]:    # Case = Coin
                    T[i][j] = coin*coin
                elif j == 4:         # Case = Centre
                    T[i][j] = coin*centre
                else:                # Case = Centre
                    T[i][j] = coin*cote

            elif i == 4 and [i, j] in L:          # Grille = Centre
                if j in [0, 2, 6, 8]:  # Case = Coin
                    T[i][j] = centre*coin
                elif j == 4:       # Case = Centre
                    T[i][j] = centre*centre
                else:              # Case = Centre
                    T[i][j] = centre*cote

            elif i in [1, 3, 5, 7] and [i, j] in L:  # Grille = C^oté
                if j in [0, 2, 6, 8]:  # Case = Coin
                    T[i][j] = cote*coin
                elif j == 4:       # Case = Centre
                    T[i][j] = cote*centre
                else:              # Case = Centre
                    T[i][j] = cote*cote
    return np.array(T)


# Détermination des cases permettant de créer un alignement de deux cases
def Case_2_aligne_potentiel(J, Plateau, Liste_case_gagnée):
    L = []
    for g in range(9):  # Parcours des grilles
        V = Liste_case_gagnée[J][g]      # Cases gagnées dans la grille g
        P = Liste_case_gagnée[(J+1) % 2][g] # Cases perdues dans la grille  g
        L_coup = []
        for case in V:
            # On regarde les cases qui  entourent la case considérée
            haut, bas, gauche, droite = case-3, case+3, case-1, case+1
            # test case du haut
            # Les cases de la première ligne n'ont pas de voisins supérieurs // test si un 2-alignement est possible  avec case du haut
            if case > 2 and haut not in P and haut not in V:
                # test si le 2-alignement  est pertinent
                if haut - 3 >= 0 and haut - 3 not in P:
                    # si la case considérée est en dernière ligne
                    L_coup.append(haut)
                elif bas not in P:
                    # si la case considérée est sur la ligne du milieu
                    L_coup.append(haut)
            # test case du bas
            # Les cases de la dernière ligne n'ont pas de voisins inférieurs // test si un 2-alignement est possible  avec case du bas
            if case < 6 and bas not in P and bas not in V:
                # test si le 2-alignement  est pertinent
                if bas + 3 <= 8 and bas + 3 not in P:
                    # si la case considérée est en première ligne
                    L_coup.append(bas)
                elif haut not in P:
                    # si la case considérée est sur la ligne du milieu
                    L_coup.append(bas)
            # test case de gauche
            # Les cases de la première colonne n'ont pas de voisins à gauche // test si un 2-alignement est possible  avec case de gauche
            if case % 3 != 0 and gauche not in P and gauche not in V:
                # test si le 2-alignement  est pertinent
                if droite <= 8 and droite not in P:
                    # si la case considére est sur la colonne du milieu
                    L_coup.append(gauche)
                elif gauche - 1 not in P:
                    # si la case considérée est en dernière colonne
                    L_coup.append(gauche)
            # test case de droite
            # Les cases de la dernière colonne n'ont pas de voisins à droite // test si un 2-alignement est possible  avec case de droite
            if droite % 3 != 0 and droite not in P and droite not in V:
                # test si le 2-alignement  est pertinent
                if gauche >= 0 and gauche not in P:
                    # si la case considérée est sur la colonne du milieu
                    L_coup.append(droite)
                elif droite + 1 not in P:
                    # si la case considérée est en première colonne
                    L_coup.append(droite)

            if case % 2 == 0:   # Case pouvant former des  2-alignements en diagonale
                if case != 4 and 4 not in P and 4 not in V:  # Si c'est un coin
                    # test 2-alignement (pertinent)  avec case du milieu
                    if case == 0 and 8 not in P:
                        L_coup.append(4)      # Coin supérieur gauche
                    elif case == 8 and 0 not in P:
                        L_coup.append(4)    # Coin inférieur droit
                    elif case == 2 and 6 not in P:
                        L_coup.append(4)    # Coin supérieur droit
                    elif case == 6 and 2 not in P:
                        L_coup.append(4)    # Coin inférieur gauche
                elif case == 4:                         # Si c'est le centre
                    # test 2-alignement avec  les coins
                    if 0 not in P and 0 not in V:  # Coin supérieur gauche
                        if 8 not in P:         # test si le 2-aligenment  est pertinent
                            L_coup.append(0)
                    if 2 not in P and 2 not in V:  # Coin supérieur droit
                        if 6 not in P:         # test si le 2-aligenment  est pertinent
                            L_coup.append(2)
                    if 6 not in P and 6 not in V:  # Coin inférieur gauche
                        if 2 not in P:         # test si le 2-aligenment  est pertinent
                            L_coup.append(6)
                    if 8 not in P and 8 not in V:  # Coin inférieur droit
                        if 0 not in P:         # test si le 2-aligenment  est
                            L_coup.append(8)
        L.append(L_coup)
    return L


# Détermination des grilles permettant de créer un alignement de deux grilles
def Grille_2_aligne_potentiel(J, Plateau, Liste_grille_gagnée):
    V = Liste_grille_gagnée[J]       # Grilles gagnées
    P = Liste_grille_gagnée[(J+1) % 2] # Grilles perdues
    L_grille = []
    for grille in V:
        haut, bas, gauche, droite = grille - 3, grille+3, grille-1, grille+1
        # test grille du haut
        # Les cases de la première ligne n'ont pas de voisins supérieurs // test si un 2-alignement est possible  avec grille du haut
        if grille > 2 and haut not in P and haut not in V:
            # test si le 2-alignement  est pertinent
            if haut - 3 >= 0 and haut - 3 not in P:
                # si la grille considérée est en dernière ligne
                L_grille.append(haut)
            elif bas not in P:
                # si la grille considérée est sur la ligne du milieu
                L_grille.append(haut)
        # test grille du bas
        # Les cases de la dernière ligne n'ont pas de voisins inférieurs // test si un 2-alignement est possible  avec grille du bas
        if grille < 6 and bas not in P and bas not in V:
            # test si le 2-alignement  est pertinent
            if bas + 3 <= 8 and bas + 3 not in P:
                # si la grille considérée est en première ligne
                L_grille.append(bas)
            elif haut not in P:
                # si la grille considérée est sur la ligne du milieu
                L_grille.append(bas)
        # test grille de gauche
        # Les cases de la première colonne n'ont pas de voisins à gauche // test si un 2-alignement est possible  avec grille de gauche
        if grille % 3 != 0 and gauche not in P and gauche not in V:
            # test si le 2-alignement  est pertinent
            if droite <= 8 and droite not in P:
                # si la grille considérée est sur la colonne du milieu
                L_grille.append(gauche)
            elif gauche - 1 not in P:
                # si la grille considérée est en dernière colonne
                L_grille.append(gauche)
        # test grille de droite
        # Les cases de la dernière colonne n'ont pas de voisins à droite // test si un 2-alignement est possible  avec grille due droite
        if droite % 3 != 0 and droite not in P and droite not in V:
            # test si le 2-alignement  est pertinent
            if gauche >= 0 and gauche not in P:
                # si la grille considérée est sur la colonne du milieu
                L_grille.append(droite)
            elif droite + 1 not in P:
                # si la grille considérée est en première colonne
                L_grille.append(droite)

        if grille % 2 == 0:            # Grille pouvant former des  2-alignements en diagonale
            if grille != 4 and 4 not in P and 4 not in V:  # Si c'est un coin
                # test 2-alignment (pertinent)  avec grille du milieu
                if grille == 0 and 8 not in P:
                    L_grille.append(4)    # Coin supérieur gauche
                elif grille == 8 and 0 not in P:
                    L_grille.append(4)     # Coin inférieur droit
                elif grille == 2 and 6 not in P:
                    L_grille.append(4)  # Coin supérieur droit
                elif grille == 6 and 2 not in P:
                    L_grille.append(4)  # Coin inférieur gauche
            elif grille == 4:              # Si c'est le centre
                # test 2-alignement avec  les coins
                if 0 not in P and 0 not in V:  # Coin supérieur gauche
                    if 8 not in P:         # test si le 2-aligenment  est pertinent
                        L_grille.append(0)
                if 2 not in P and 2 not in V:  # Coin supérieur droit
                    if 6 not in P:         # test si le 2-aligenment  est pertinent
                        L_grille.append(2)
                if 6 not in P and 6 not in V:  # Coin inférieur gauche
                    if 2 not in P:         # test si le 2-aligenment  est pertinent
                        L_grille.append(6)
                if 8 not in P and 8 not in V:  # Coin inférieur droit
                    if 0 not in P:         # test si le 2-aligenment  est pertinent
                        L_grille.append(8)
    return L_grille


# Détermination des cases permettant de créer un alignement de trois cases (de gagner une grille)
def Case_3_aligne_potentiel(J, Plateau, Liste_case_gagnée, Liste_grille_gagnée):
    L = []
    for g in range(9):  # Parcours des grilles
        V = Liste_case_gagnée[J][g]     # Cases gagnées dans la grille g
        P = Liste_case_gagnée[(J+1) % 2][g] # Cases perdues dans la grille  g
        L_coup = []
        for c in range(9):
            if c not in V and c not in P:    # Si la case est vide
                # Copie nécessaire car grille_gagnée() modifie Liste_grille_gagnée et Liste_case_gagnée
                L_C_copie = cp.deepcopy(Liste_case_gagnée)
                L_G_copie = cp.deepcopy(Liste_grille_gagnée)
                L_copie, v_grille = grille_gagnée(
                    J, Plateau, g, c, L_C_copie, L_G_copie)
                if v_grille == 1:        # La case permet de gagner  la grille
                    L_coup.append(c)
        L.append(L_coup)
    return L


# Détermination des grilles permettant de créer un alignement de trois grilles (de gagner la partie)
def Grille_3_aligne_potentiel(J, Plateau, Liste_grille_gagnée):
    V = Liste_grille_gagnée[J]       # Grilles gagnées
    P = Liste_grille_gagnée[(J+1) % 2] # Grilles perdues
    L_grille = []
    for g in range(9):
        if g not in V and g not in P:   # Si la grille n'est pas  encore gagnée
            v = victoire(J, Liste_grille_gagnée, g)
            if v == 1:          # La grille permet de gagner  la partie
                L_grille.append(g)
    return L_grille


# Création d'un plateau attribuant un poids à chaque case en fonction de la situation
def Poids_variable(J, Plateau, Liste_case_gagnée, Liste_grille_gagnée, cote, coin, centre):
    # Plateau à poids fixes
    P_f = Poids_fixe(Plateau, cote, coin, centre)
    # Liste des coups permettant  d'aligner 2 cases
    C_2 = Case_2_aligne_potentiel(J, Plateau, Liste_case_gagnée)
    C_3 = []
    if len(C_2) != 0:
        # Liste des coups permettant  d'aligner 3 cases
        C_3 = Case_3_aligne_potentiel(
            J, Plateau, Liste_case_gagnée, Liste_grille_gagnée)
    # Liste des coups permettant  de bloquer un alignement 2 cases
    B_C_2 = Case_3_aligne_potentiel(
        (J+1) % 2, Plateau, Liste_case_gagnée, Liste_grille_gagnée)
    # Liste des grilles permettant  d'aligner 2 cases
    G_2 = Grille_2_aligne_potentiel(J, Plateau, Liste_grille_gagnée)
    G_3 = []
    if len(G_2) != 0:
        # Liste des grilles permettant  d'aligner 3 cases
        G_3 = Grille_3_aligne_potentiel(J, Plateau, Liste_grille_gagnée)
    # Liste des grilles permettant  de bloquer un alignement 3 grilles
    B_G_2 = Grille_3_aligne_potentiel((J+1) % 2, Plateau, Liste_grille_gagnée)

    for G in range(9):   # Parcours des grilles
        for C in C_2[G]:  # Si la case permet de créer un 2-alignement de case
            # and C not in C_3[G]
            P_f[G][C] += 3
        for C in B_C_2[G]:  # Si la case permet de bloquer  un 3-alignement de case
            P_f[G][C] += 6
        for C in C_3[G]:  # Si la case permet de créer un 3-alignement de case
            P_f[G][C] += 15

    for G in range(9):  # Parcours des grilles
        if G in B_G_2:  # Si la grille permettrait  à l'adversaire de créer un 3-alignement de grille
            for a in range(9):
                P_f[a][G] = -10  # Coup menant à cette grille
        # Si la grille permettrait  à l'adversaire de jouer où il veut
        if G in Liste_grille_gagnée[0] or G in Liste_grille_gagnée[1]:
            for a in range(9):
                if len(B_G_2) != 0:  # Si existence de grille  menant à un 3-alignement de grille
                    P_f[a][G] = -20
                else:  # Sinon
                    P_f[a][G] = -5
        if G in G_2:       # Si la grille permettrait  de créer un 2-alignement de grille
            for c in range(9):
                P_f[G][c] += 5
        if G in G_3:       # Si la grille permettrait  de créer un 3-alignement de grille
            for c in range(9):
                P_f[G][c] += 50
    return P_f


# Détermination des cases faisant un alignement de deux cases
def Case_2_aligne_réel(J, Plateau, Liste_case_gagnée):
    L = []
    for g in range(9):  # Parcours des grilles
        V = Liste_case_gagnée[J][g]      # Cases gagnées dans la grille g
        P = Liste_case_gagnée[(J+1) % 2][g] # Cases perdues dans la grille  g
        L_coup = []
        for case in V:
            # On regarde les cases qui  entourent la case considérée
            haut, bas, gauche, droite = case-3, case+3, case-1, case+1
            # test case du haut
            if case > 2 and haut in V:  # Les cases de la première ligne n'ont pas de voisins supérieurs // test si un 2-alignement est réalisé avec case du haut
                # test si le 2-alignement  est pertinent (ie si l'adversaire ne bloque pas, et si l'alignement n'est  pas complet (ce cas est traité à part))
                if haut - 3 >= 0 and haut - 3 not in P and haut - 3 not in V:
                    # si la case considérée est en dernière ligne
                    L_coup.append(haut)
                elif bas not in P and bas not in V:
                    # si la case considérée est sur la ligne du milieu
                    L_coup.append(haut)
            # test case du bas
            if case < 6 and bas in V:  # Les cases de la dernière ligne n'ont pas de voisins inférieurs // test si un 2-alignement est réalisé avec case du bas
                # test si le 2-alignement  est pertinent
                if bas + 3 <= 8 and bas + 3 not in P and bas + 3 not in V:
                    # si la case considérée est en première ligne
                    L_coup.append(bas)
                elif haut not in P and haut not in V:
                    # si la case considérée est sur la ligne du milieu
                    L_coup.append(bas)
            # test case de gauche
            if case % 3 != 0 and gauche in V:  # Les cases de la première colonne n'ont pas de voisins à gauche // test si un 2-alignement est réalisé avec case de gauche
                # test si le 2-alignement  est pertinent
                if droite <= 8 and droite not in P and droite not in V:
                    # si la case considére est sur la colonne du milieu
                    L_coup.append(gauche)
                elif gauche - 1 not in P and gauche - 1 not in V:
                    # si la case considérée est en dernière colonne
                    L_coup.append(gauche)
            # test case de droite
            if droite % 3 != 0 and droite in V:  # Les cases de la dernière colonne n'ont pas de voisins à droite // test si un 2-alignement est réalisé avec case de droite
                # test si le 2-alignement  est pertinent
                if gauche >= 0 and gauche not in P and gauche not in V:
                    # si la case considérée est sur la colonne du milieu
                    L_coup.append(droite)
                elif droite + 1 not in P and droite + 1 not in V:
                    # si la case considérée est en première colonne
                    L_coup.append(droite)

            if case % 2 == 0:   # Case formant des 2-alignements  en diagonale
                if case != 4 in V:  # Si c'est un coin
                    # test 2-alignement réalisé (pertinent) avec case du milieu
                    if case == 0 and 8 not in P and 8 not in V:
                        L_coup.append(4)      # Coin supérieur gauche
                    elif case == 8 and 0 not in P and 0 not in V:
                        L_coup.append(4)    # Coin inférieur droit
                    elif case == 2 and 6 not in P and 6 not in V:
                        L_coup.append(4)    # Coin supérieur droit
                    elif case == 6 and 2 not in P and 2 not in V:
                        L_coup.append(4)    # Coin inférieur gauche
                elif case == 4:                         # Si c'est le centre
                    # test 2-alignement réalisé avec les coins
                    if 0 in V:  # Coin supérieur gauche
                        if 8 not in P and 8 not in V:         # test si le 2-aligenment est pertinent
                            L_coup.append(0)
                    if 2 in V:  # Coin supérieur droit
                        if 6 not in P and 6 not in V:         # test si le 2-aligenment est pertinent
                            L_coup.append(2)
                    if 6 in V:  # Coin inférieur gauche
                        if 2 not in P and 2 not in V:         # test si le 2-aligenment est pertinent
                            L_coup.append(6)
                    if 8 in V:  # Coin inférieur droit
                        if 0 not in P and 0 not in V:         # test si le 2-aligenment est pertinent
                            L_coup.append(8)
        L.append(L_coup)
    return L


# Détermination des grilles faisant un alignement de deux grilles
def Grille_2_aligne_réel(J, Plateau, Liste_grille_gagnée):
    V = Liste_grille_gagnée[J]       # Grilles gagnées
    P = Liste_grille_gagnée[(J+1) % 2] # Grilles perdues
    L_grille = []
    for grille in V:
        haut, bas, gauche, droite = grille - 3, grille+3, grille-1, grille+1
        # test grille du haut
        if grille > 2 and haut in V:  # Les cases de la première ligne n'ont pas de voisins supérieurs // test si un 2-alignement est réalisé avec grille du haut
            # test si le 2-alignement  est pertinent (ie si l'adversaire ne bloque pas, et si l'alignement n'est  pas complet (ce cas est traité à part))
            if haut - 3 >= 0 and haut - 3 not in P and haut - 3 not in V:
                # si la grille considérée est en dernière ligne
                L_grille.append(haut)
            elif bas not in P and bas not in V:
                # si la grille considérée est sur la ligne du milieu
                L_grille.append(haut)
        # test grille du bas
        if grille < 6 and bas in V:  # Les cases de la dernière ligne n'ont pas de voisins inférieurs // test si un 2-alignement est réalisé avec grille du bas
            # test si le 2-alignement  est pertinent
            if bas + 3 <= 8 and bas + 3 not in P and bas + 3 not in V:
                # si la grille considérée est en première ligne
                L_grille.append(bas)
            elif haut not in P and haut not in V:
                # si la grille considérée est sur la ligne du milieu
                L_grille.append(bas)
        # test grille de gauche
        if grille % 3 != 0 and gauche in V:  # Les cases de la première colonne n'ont pas de voisins à gauche // test si un 2-alignement est réalisé avec grille de gauche
            # test si le 2-alignement  est pertinent
            if droite <= 8 and droite not in P and droite not in V:
                # si la grille considérée est sur la colonne du milieu
                L_grille.append(gauche)
            elif gauche - 1 not in P and gauche - 1 not in V:
                # si la grille considérée est en dernière colonne
                L_grille.append(gauche)
        # test grille de droite
        if droite % 3 != 0 and droite in V:  # Les cases de la dernière colonne n'ont pas de voisins à droite // test si un 2-alignement est réalisé avec grille due droite
            # test si le 2-alignement  est pertinent
            if gauche >= 0 and gauche not in P and gauche not in V:
                # si la grille considérée est sur la colonne du milieu
                L_grille.append(droite)
            elif droite + 1 not in P and droite + 1 not in V:
                # si la grille considérée est en première colonne
                L_grille.append(droite)

        if grille % 2 == 0:            # Grille formant des 2-alignements  en diagonale
            if grille != 4 and 4 in V:  # Si c'est un coin
                # test 2-alignment réalisé (pertinent) avec grille du milieu
                if grille == 0 and 8 not in P and 8 not in V:
                    L_grille.append(4)    # Coin supérieur gauche
                elif grille == 8 and 0 not in P and 0 not in V:
                    L_grille.append(4)     # Coin inférieur droit
                elif grille == 2 and 6 not in P and 6 not in V:
                    L_grille.append(4)  # Coin supérieur droit
                elif grille == 6 and 2 not in P and 2 not in V:
                    L_grille.append(4)  # Coin inférieur gauche
            elif grille == 4:              # Si c'est le centre
                # test 2-alignement réalisé avec les coins
                if 0 in V:  # Coin supérieur gauche
                    if 8 not in P and 8 not in V:         # test si le 2-aligenment est pertinent
                        L_grille.append(0)
                if 2 in V:  # Coin supérieur droit
                    if 6 not in P and 6 not in V:         # test si le 2-aligenment est pertinent
                        L_grille.append(2)
                if 6 in V:  # Coin inférieur gauche
                    if 2 not in P and 2 not in V:         # test si le 2-aligenment est pertinent
                        L_grille.append(6)
                if 8 in V:  # Coin inférieur droit
                    if 0 not in P and 0 not in V:         # test si le 2-aligenment est pertinent
                        L_grille.append(8)
    return L_grille


# Détermination d'une évaluation de la position
def evaluation(J, Plateau, Liste_case_gagnée, Liste_grille_gagnée, cote, coin, centre):
    P_J = Poids_variable(J, Plateau, Liste_case_gagnée,
                         Liste_grille_gagnée, cote, coin, centre)
    ev = 0
    for g in range(9):  # Parcours des grilles
        for c in range(9):  # Parcours des cases
            ev += P_J[g][c]
    return ev


# Evaluation du plateau selon  différents critères
def evaluation_plateau(J, Plateau, Liste_case_gagnée, Liste_grille_gagnée, cote, coin, centre):
    eval_plateau = 0  # Valeur du plateau

    # Positionnement stratégique pour les cases
    # Attribution de poids à chaque case en fonction de son emplacement
    P_f = Poids_fixe(Plateau, cote, coin, centre)
    for g in range(9):
        for c in range(9):
            # Si la case a été gagnée et si elle est dans une grille non gagnée
            if c in Liste_case_gagnée[J][g] and g not in Liste_grille_gagnée:
                eval_plateau += P_f[g][c]
            # Si la case a été perdue et si elle est dans une grille non gagnée
            if c in Liste_case_gagnée[(J+1) % 2][g] and g not in Liste_grille_gagnée:
                eval_plateau -= P_f[g][c]

    # Positionnement stratégique pour les grilles
    for g in Liste_grille_gagnée[J]: # Parcours des grilles gagnées
        if g in [0, 2, 6, 8]:
            eval_plateau += 10  # Grille = coin
        if g == 4:
            eval_plateau += 20   # Grille = centre
        else:
            eval_plateau += 7    # Grille = c^oté

    for g in Liste_grille_gagnée[(J+1) % 2]: # Parcours des grilles perdues
        if g in [0, 2, 6, 8]:
            eval_plateau -= 10    # Grille = coin
        if g == 4:
            eval_plateau -= 20    # Grille = centre
        else:
            eval_plateau -= 7     # Grille = c^oté

    # Critère dynamique sur les grilles
    # Listes des grilles gagnées qui crééent des alignements
    Grille_aligne = Grille_2_aligne_réel(J, Plateau, Liste_grille_gagnée)
    # Listes des grilles perdues  qui crééent des alignements
    Grille_aligne_adv = Grille_2_aligne_réel(
        (J+1) % 2, Plateau, Liste_grille_gagnée)
    # /2 pour ne pas considérer comme différent les 2-alignements (grille i/grille j) et (grille j/grille i)
    eval_plateau += len(Grille_aligne)*10/2
    eval_plateau -= len(Grille_aligne_adv)*10/2

    # Critère dynamique sur les cases
    # Listes des cases gagnées qui crééent des alignements
    Case_aligne = Case_2_aligne_réel(J, Plateau, Liste_case_gagnée)
    # Listes des cases perdues  qui crééent des alignements
    Case_aligne_adv = Case_2_aligne_réel((J+1) % 2, Plateau, Liste_case_gagnée)
    for g in range(9):
        # /2 pour ne pas considérer comme différent les 2-alignements (case i/case j) et (case j/case i)
        nb_aligne = len(Case_aligne)/2
        nb_aligne_adv = len(Case_aligne_adv)/2
        if g in [0, 2, 6, 8]:  # Grille = coin
            eval_plateau += nb_aligne*coin
            eval_plateau -= nb_aligne_adv*coin
        if g == 4:              # Grille = centre
            eval_plateau += nb_aligne*centre
            eval_plateau -= nb_aligne_adv*centre
        else:                  # Grille = c^oté
            eval_plateau += nb_aligne*cote
            eval_plateau -= nb_aligne_adv*cote

    return eval_plateau


# Détermination de la valeur d'un coup selon différents critères
def evaluation_coup(J, Plateau, G, C, Liste_case_gagnée, Liste_grille_gagnée, cote, coin, centre):
    eval_coup = 0   # Valeur du coup

    # Positionnement stratégique
    P_f = Poids_fixe(Plateau, cote, coin, centre)
    eval_coup += P_f[G][C]

    # Critère dynamique sur la grille
    # Liste des grilles permettant  d'aligner 2 grilles
    G_2 = Grille_2_aligne_potentiel(J, Plateau, Liste_grille_gagnée)
    G_3 = []
    if len(G_2) != 0:
        # Liste des grilles permettant  d'aligner 3 grilles
        G_3 = Grille_3_aligne_potentiel(J, Plateau, Liste_grille_gagnée)
    # Liste des grilles permettant  de bloquer un alignement 3 grilles
    B_G_2 = Grille_3_aligne_potentiel((J+1) % 2, Plateau, Liste_grille_gagnée)
    if G in G_2:
        eval_coup += 7   # Valeur si la grille permet  de créer un 2-alignement
    if G in G_3:
        eval_coup += 20  # Valeur si la grille permet  de créer un 3-alignement
    if G in B_G_2:
        eval_coup += 10  # Valeur si la grille permet  de bloquer un 3-alignement

    # Critère dynamique sur la case
    # Liste des cases permettant  d'aligner 2 cases
    C_2 = Case_2_aligne_potentiel(J, Plateau, Liste_case_gagnée)
    C_3 = []
    if len(C_2) != 0:
        # Liste des cases permettant  d'aligner 3 cases
        C_3 = Case_3_aligne_potentiel(
            J, Plateau, Liste_case_gagnée, Liste_grille_gagnée)
    # Liste des cases permettant  de bloquer un alignement 2 cases
    B_C_2 = Case_3_aligne_potentiel(
        (J+1) % 2, Plateau, Liste_case_gagnée, Liste_grille_gagnée)
    if C in C_2[G]:
        eval_coup += 3  # Valeur si la case permet  de créer un 2-alignement
    if C in C_3[G]:
        eval_coup += 7  # Valeur si la case permet  de créer un 3-alignement
    if C in B_C_2[G]:
        eval_coup += 5  # Valeur si la case permet  de bloquer un 3-alignement
    if C in Liste_grille_gagnée: # Si le coup permet à l'adversaire de jouer où il veut
        if len(G_3) != 0:       # S'il y a une grille permettant  à l'adversaire de gagner
            eval_coup += -15
        else:                  # Sinon
            eval_coup += -6

    return eval_coup


# Evaluation globale d'une  situation en fonction du plateau actuel et du coup  à jouer
def evaluation_globale(J, Plateau, G, C, Liste_case_gagnée, Liste_grille_gagnée, cote, coin, centre):
    eval_plateau = evaluation_plateau(
        J, Plateau, Liste_case_gagnée, Liste_grille_gagnée, cote, coin, centre)
    eval_coup = evaluation_coup(
        J, Plateau, G, C, Liste_case_gagnée, Liste_grille_gagnée, cote, coin, centre)
    return eval_plateau + eval_coup


# Exécute l'algorithme Minimax pour obtenir l'évaluation du meilleur coup
def Minimax_eval(J, Plateau_0, nb_coup_0, dernier_coup_0, Liste_case_gagnée_0, Liste_grille_gagnée_0, cote, coin, centre, profondeur):
    # Test d'arr^et
    v = 0    # Variable de victoire
    G, C = dernier_coup_0
    v_grille = grille_gagnée((nb_coup_0+1) % 2, cp.deepcopy(Plateau_0), G, C, cp.deepcopy(
        Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0))# Test si une grille a été gagnée
    if v_grille[1] == 1:   # Si la grille a été gagnée
        # Test si la partie a été gagnée
        v = victoire((nb_coup_0+1) % 2, Liste_grille_gagnée_0, G)
    # Liste des coups jouables  dans la situation donnée
    L_coups_jouables = coups_jouables(Plateau_0, dernier_coup_0)

    # Si la profondeur a été atteinte ou si la partie est terminée
    if profondeur == 0 or nb_coup_0 == 81 or len(L_coups_jouables) == 0 or v == 1:

        if (nb_coup_0+1) % 2 == J:  # Pour le joueur max
            if v == 1:        # Le coup mène à la victoire
                return np.inf
            else:
                # Evaluation de la position  pour le joueur max
                return evaluation(J, Plateau_0, Liste_case_gagnée_0, Liste_grille_gagnée_0, cote, coin, centre)
        else:       # Pour le joueur min
            if v == 1:        # Le coup mène à la défaite
                return -np.inf
            else:
                # Evaluation de la position  pour le joueur min
                return -evaluation((J+1) % 2, Plateau_0, Liste_case_gagnée_0, Liste_grille_gagnée_0, cote, coin, centre)

    if nb_coup_0 % 2 == J:  # Pour le joueur max

        # Initialisation de la recherche
        max_ev = -np.inf
        for coup in L_coups_jouables:  # Parcours sur les positions-enfants  de la position initiale
            # Copies profondes des variables
            Plateau_enf, Liste_case_gagnée_enf, Liste_grille_gagnée_enf = cp.deepcopy(
                Plateau_0), cp.deepcopy(Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0)
            # Simulation du coup joué
            g, c = coup
            Plateau_enf[g][c] = nb_coup_0 % 2
            Liste_case_gagnée_enf[nb_coup_0 % 2][g].append(c)
            Liste_grille_gagnée_enf = grille_gagnée(
                nb_coup_0 % 2, Plateau_enf, g, c, Liste_case_gagnée_enf, Liste_grille_gagnée_enf)[0]
            # Appel récursif avec les variables actualisées
            ev = Minimax_eval(J, Plateau_enf, nb_coup_0 + 1, coup, Liste_case_gagnée_enf,
                              Liste_grille_gagnée_enf, cote, coin, centre, profondeur - 1)

            if ev >= max_ev:    # Actualisation du coup à jouer
                max_ev = ev

        return max_ev

    else:    # Pour le joueur min

        # Initialisation de la recherche
        min_ev = np.inf
        for coup in L_coups_jouables:   # Parcours sur les positions-enfants  de la position initiale
            # Copies profondes des variables
            Plateau_enf, Liste_case_gagnée_enf, Liste_grille_gagnée_enf = cp.deepcopy(
                Plateau_0), cp.deepcopy(Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0)
            # Simulation du coup joué
            g, c = coup
            Plateau_enf[g][c] = nb_coup_0 % 2
            Liste_case_gagnée_enf[nb_coup_0 % 2][g].append(c)
            Liste_grille_gagnée_enf = grille_gagnée(
                nb_coup_0 % 2, Plateau_enf, g, c, Liste_case_gagnée_enf, Liste_grille_gagnée_enf)[0]
            # Appel récursif avec les variables actualisées
            ev = Minimax_eval(J, Plateau_enf, nb_coup_0 + 1, coup, Liste_case_gagnée_enf,
                              Liste_grille_gagnée_enf, cote, coin, centre, profondeur - 1)

            if ev <= min_ev:    # Actualisation du coup à jouer
                min_ev = ev

        return min_ev


# Exécute l'algorithme Minimax pour trouver le coup à jouer
def Minimax(J, Plateau_0, nb_coup_0, dernier_coup_0, Liste_case_gagnée_0, Liste_grille_gagnée_0, cote, coin, centre, profondeur):

    # Liste des coups jouables  dans la situation donnée
    L_coups_jouables = coups_jouables(Plateau_0, dernier_coup_0)

    if nb_coup_0 % 2 == J:  # Pour le joueur max

        # Initialisation de la recherche
        max_ev = -np.inf
        coup_a_jouer = L_coups_jouables[0]

        for coup in L_coups_jouables:  # Parcours sur les positions-enfants  de la position initiale
            # Copies profondes des variables
            Plateau_enf, Liste_case_gagnée_enf, Liste_grille_gagnée_enf = cp.deepcopy(
                Plateau_0), cp.deepcopy(Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0)
            # Simulation du coup joué
            g, c = coup
            Plateau_enf[g][c] = nb_coup_0 % 2
            Liste_case_gagnée_enf[nb_coup_0 % 2][g].append(c)
            Liste_grille_gagnée_enf = grille_gagnée(
                nb_coup_0 % 2, Plateau_enf, g, c, Liste_case_gagnée_enf, Liste_grille_gagnée_enf)[0]
            # Appel récursif avec les variables actualisées
            ev = Minimax_eval(J, Plateau_enf, nb_coup_0 + 1, coup, Liste_case_gagnée_enf,
                              Liste_grille_gagnée_enf, cote, coin, centre, profondeur - 1)

            if ev >= max_ev:    # Actualisation du coup à jouer
                coup_a_jouer = coup
                max_ev = ev

        return coup_a_jouer, max_ev

    else:    # Pour le joueur min

        # Initialisation de la recherche
        min_ev = np.inf
        coup_a_jouer = L_coups_jouables[0]
        for coup in L_coups_jouables:   # Parcours sur les positions-enfants  de la position initiale
            # Copies profondes des variables
            Plateau_enf, Liste_case_gagnée_enf, Liste_grille_gagnée_enf = cp.deepcopy(
                Plateau_0), cp.deepcopy(Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0)
            # Simulation du coup joué
            g, c = coup
            Plateau_enf[g][c] = nb_coup_0 % 2
            Liste_case_gagnée_enf[nb_coup_0 % 2][g].append(c)
            Liste_grille_gagnée_enf = grille_gagnée(
                nb_coup_0 % 2, Plateau_enf, g, c, Liste_case_gagnée_enf, Liste_grille_gagnée_enf)[0]
            # Appel récursif avec les variables actualisées
            ev = Minimax_eval(J, Plateau_enf, nb_coup_0 + 1, coup, Liste_case_gagnée_enf,
                              Liste_grille_gagnée_enf, cote, coin, centre, profondeur - 1)

            if ev <= min_ev:    # Actualisation du coup à jouer
                coup_a_jouer = coup
                min_ev = ev

        return coup_a_jouer, min_ev


# Exécute l'algorithme Alpha-Beta dans une position donnée pour déterminer l'évaluation du meilleur coup
def alpha_beta_eval(J, Plateau_0, nb_coup_0, dernier_coup_0, Liste_case_gagnée_0, Liste_grille_gagnée_0, cote, coin, centre, profondeur, alpha, beta):
    # Test d'arr^et
    v = 0    # Variable de victoire
    G, C = dernier_coup_0
    v_grille = grille_gagnée((nb_coup_0+1) % 2, cp.deepcopy(Plateau_0), G, C, cp.deepcopy(
        Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0))# Test si une grille a été gagnée
    if v_grille[1] == 1:  # Si la grille a été gagnée
        v = victoire((nb_coup_0+1) % 2, Liste_grille_gagnée_0,
                     G)   # Test si la partie a été gagnée
    # Liste des coups jouables  dans la situation donnée
    L_coups_jouables = coups_jouables(Plateau_0, dernier_coup_0)

    # Si la profondeur a été atteinte ou si la partie est terminée
    if profondeur == 0 or nb_coup_0 == 81 or len(L_coups_jouables) == 0 or v == 1:
        if (nb_coup_0+1) % 2 == J:  # Pour le joueur max
            if v == 1:        # Le coup mène à la victoire
                return np.inf
            else:
                # Evaluation de la position  pour le joueur max
                return evaluation_globale(J, Plateau_0, G, C, Liste_case_gagnée_0, Liste_grille_gagnée_0, cote, coin, centre)
        else:       # Pour le joueur min
            if v == 1:        # Le coup mène à la défaite
                return -np.inf
            else:
                # Evaluation de la position  pour le joueur max
                return -evaluation_globale((J+1) % 2, Plateau_0, G, C, Liste_case_gagnée_0, Liste_grille_gagnée_0, cote, coin, centre)

    if nb_coup_0 % 2 == J:  # Pour le joueur max

        # Initialisation de la recherche
        max_ev = -np.inf
        for coup in L_coups_jouables:  # Parcours sur les positions-enfants  de la position initiale
            # Copies profondes des variables
            Plateau_enf, Liste_case_gagnée_enf, Liste_grille_gagnée_enf = cp.deepcopy(
                Plateau_0), cp.deepcopy(Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0)
            # Simulation du coup joué
            g, c = coup
            Plateau_enf[g][c] = nb_coup_0 % 2
            Liste_case_gagnée_enf[nb_coup_0 % 2][g].append(c)
            Liste_grille_gagnée_enf = grille_gagnée(
                nb_coup_0 % 2, Plateau_enf, g, c, Liste_case_gagnée_enf, Liste_grille_gagnée_enf)[0]
            # Appel récursif avec les variables actualisées
            ev = alpha_beta_eval(J, Plateau_enf, nb_coup_0 + 1, coup, Liste_case_gagnée_enf,
                                 Liste_grille_gagnée_enf, cote, coin, centre, profondeur - 1, alpha, beta)

            if ev >= max_ev:    # Actualisation du coup à jouer
                max_ev = ev

            alpha = max(ev, alpha)  # Actualisation du critère alpha
            if alpha >= beta:  # Condition d'élagage
                break

        return max_ev

    else:    # Pour le joueur min

        # Initialisation de la recherche
        min_ev = np.inf
        for coup in L_coups_jouables:   # Parcours sur les positions-enfants  de la position initiale
            # Copies profondes des variables
            Plateau_enf, Liste_case_gagnée_enf, Liste_grille_gagnée_enf = cp.deepcopy(
                Plateau_0), cp.deepcopy(Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0)
            # Simulation du coup joué
            g, c = coup
            Plateau_enf[g][c] = nb_coup_0 % 2
            Liste_case_gagnée_enf[nb_coup_0 % 2][g].append(c)
            Liste_grille_gagnée_enf = grille_gagnée(
                nb_coup_0 % 2, Plateau_enf, g, c, Liste_case_gagnée_enf, Liste_grille_gagnée_enf)[0]
            # Appel récursif avec les variables actualisées
            ev = alpha_beta_eval(J, Plateau_enf, nb_coup_0 + 1, coup, Liste_case_gagnée_enf,
                                 Liste_grille_gagnée_enf, cote, coin, centre, profondeur - 1, alpha, beta)

            if ev <= min_ev:    # Actualisation du coup à jouer
                min_ev = ev

            beta = min(beta, ev)   # Actualisation du critère beta
            if alpha >= beta:     # Condition d'élagage
                break
        return min_ev


# Exécute l'algorithme Alpha-Beta dans une position donnée pour déterminer le meilleur coup et son évaluation
def alpha_beta(J, Plateau_0, nb_coup_0, dernier_coup_0, Liste_case_gagnée_0, Liste_grille_gagnée_0, cote, coin, centre, profondeur, alpha, beta):

    L_coups_jouables = coups_jouables(
        Plateau_0, dernier_coup_0)  # Listes des coups jouables

    if nb_coup_0 % 2 == J:  # Pour le joueur max

        # Initialisation de la recherche
        max_ev = -np.inf
        coup_a_jouer = L_coups_jouables[0]
        for coup in L_coups_jouables:  # Parcours sur les positions-enfants  de la position initiale
            # Copies profondes des variables
            Plateau_enf, Liste_case_gagnée_enf, Liste_grille_gagnée_enf = cp.deepcopy(
                Plateau_0), cp.deepcopy(Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0)
            # Simulation du coup joué
            g, c = coup
            Plateau_enf[g][c] = nb_coup_0 % 2
            Liste_case_gagnée_enf[nb_coup_0 % 2][g].append(c)
            Liste_grille_gagnée_enf = grille_gagnée(
                nb_coup_0 % 2, Plateau_enf, g, c, Liste_case_gagnée_enf, Liste_grille_gagnée_enf)[0]
            # Appel récursif avec les variables actualisées
            ev = alpha_beta_eval(J, Plateau_enf, nb_coup_0 + 1, coup, Liste_case_gagnée_enf,
                                 Liste_grille_gagnée_enf, cote, coin, centre, profondeur - 1, alpha, beta)

            if ev >= max_ev:    # Actualisation du coup à jouer
                coup_a_jouer = coup
                max_ev = ev

            alpha = max(ev, alpha)  # Actualisation du critère alpha
            if alpha >= beta:  # Condition d'élagage
                break

        return coup_a_jouer, max_ev

    else:    # Pour le joueur min

        # Initialisation de la recherche
        min_ev = np.inf
        coup_a_jouer = L_coups_jouables[0]
        for coup in L_coups_jouables:   # Parcours sur les positions-enfants  de la position initiale
            # Copies profondes des variables
            Plateau_enf, Liste_case_gagnée_enf, Liste_grille_gagnée_enf = cp.deepcopy(
                Plateau_0), cp.deepcopy(Liste_case_gagnée_0), cp.deepcopy(Liste_grille_gagnée_0)
            # Simulation du coup joué
            g, c = coup
            Plateau_enf[g][c] = nb_coup_0 % 2
            Liste_case_gagnée_enf[nb_coup_0 % 2][g].append(c)
            Liste_grille_gagnée_enf = grille_gagnée(
                nb_coup_0 % 2, Plateau_enf, g, c, Liste_case_gagnée_enf, Liste_grille_gagnée_enf)[0]
            # Appel récursif avec les variables actualisées
            ev = alpha_beta_eval(J, Plateau_enf, nb_coup_0 + 1, coup, Liste_case_gagnée_enf,
                                 Liste_grille_gagnée_enf, cote, coin, centre, profondeur - 1, alpha, beta)

            if ev <= min_ev:    # Actualisation du coup à jouer
                coup_a_jouer = coup
                min_ev = ev

            beta = min(beta, ev)   # Actualisation du critère beta
            if alpha >= beta:     # Condition d'élagage
                break
        return coup, min_ev


##############################
### Algorithme Monte-Carlo  ###
##############################


# Exécute l'algorithme Monte-Carlo dans une position donnée et retourne le coup a joué
def MC(Plateau0, nb_coups0, dernier_coup, temps, L_case_gagnée0, L_grille_gagnée0):
    # Coups jouables dans la  position actuelle
    coups_jouables0 = coups_jouables(Plateau0, dernier_coup)
    # Pour tout i compte le nb  de victoires/défaites/nulles avec le 1er coup coups_jouables0[i]
    Bilan = [[0, 0, 0] for _ in range(len(coups_jouables0))]
    temps_debut = time.time()
    nb_simul = 0
    # Exécution de l'algorithme Monte-Carlo sur une durée lmitée
    while time.time() - temps_debut < temps:
        nb_simul += 1
        # A chaque passage de boucle,  on test une partie
        # Sauvegarde (Copie en profondeur)  de ce qui va ^etre modifié pendant le déroulé de l'algorithme Monte-Carlo
        nb_coups_int = nb_coups0
        coups_jouables_int = cp.deepcopy(coups_jouables0)
        Plateau_int = cp.deepcopy(Plateau0)
        L_case_gagnée_int, L_grille_gagnée_int = cp.deepcopy(
            L_case_gagnée0), cp.deepcopy(L_grille_gagnée0)

        v_int = 0           # Variable de victoire
        premier_coup = np.inf
        # Tant que la partie n'est  pas finie (Coups jouables restants / Pas de victoire )
        while nb_coups_int < 81 and v_int != 1 and len(coups_jouables_int) != 0:
            # Indice aléatoire dans coups jouables
            p = randint(0, len(coups_jouables_int)-1)
            a, b = coups_jouables_int[p]             # On joue le coup (a,b)
            Plateau_int[a][b] = (nb_coups_int) % 2
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée_int[(nb_coups_int) % 2][a].append(b)
            if premier_coup == np.inf:                   # Sauvegarde du premier coup
                premier_coup = p
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée_int, v_grille = grille_gagnée(
                nb_coups_int % 2, Plateau_int, a, b, L_case_gagnée_int, L_grille_gagnée_int)
            if v_grille == 1:          # Si une grille a été gagnée, on test si la partie est gagnée
                v_int = victoire(nb_coups_int % 2, L_grille_gagnée_int, a)

            # Actualisation de la liste  des coups jouables
            coups_jouables_int = cp.deepcopy(
                coups_jouables(Plateau_int, [a, b]))
            nb_coups_int += 1

        # Sauvegarde du résultat de la partie pour un premier coup donné
        # Si le coup a mené à une victoire
        if v_int == 1 and (nb_coups_int+1) % 2 == nb_coups0 % 2:
            Bilan[premier_coup][0] += 1
        # Si le coup a mené à une défaite
        elif v_int == 1 and (nb_coups_int+1) % 2 != nb_coups0 % 2:
            Bilan[premier_coup][1] += 1
        else:                                                   # Si le coup a mené à une égalité
            Bilan[premier_coup][2] += 1

    # Calcul des pourcentages  de victoires pour chaque premier coup
    ratio = []
    for elt in Bilan:
        # Nombre de parties testées pour un premier coup donné
        s = sum(elt)
        if s == 0:
            # Si aucune partie n'a été testée avec ce coup
            ratio.append(-np.inf)
        else:
            ratio.append((elt[0] - elt[1])/s)  # Pourcentage de réussite

    # Recherche du premier coup  testé ayant le plus de réussite
    coup_a_jouer = coups_jouables0[recherche_max_indice(ratio)]
    return coup_a_jouer  # , nb_simul


######################
### Algorithme UCT ###
######################


# Conversion d'une liste  en chaine de caractères
def list_str(L):
    chr = ''
    for elt in L:
        chr += str(elt)
    return chr


# Conversion d'une liste  de liste en chaine de caractères
def list2list_str(L):
    chr = ''
    for elt in L:
        chr += list_str(elt)
    return chr


# Conversion d'une chaine  de caractères en liste de coups
def decryp(chr):
    n = len(chr)
    L = []
    for i in range(2, n, 2):
        # Chaque coup correspond  à 2 caractères (Grille + Case)
        L.append([int(chr[i]), int(chr[i+1])])
    return L


# Calcul des poids selon  la méthode UCT
def calcul_poids(ni, wi, Ni, c):
    if ni == 0:
        return np.inf
    return wi / ni + c * np.sqrt(np.log(Ni) / ni)


# Joue une partie aléatoire à partir d'un état donné
def partie_aleatoire(Plateau, nb_coups, L_case_gagnée, L_grille_gagnée, dernier_coup):
    v = 0
    l_coups_jouables = coups_jouables(Plateau, dernier_coup)

    # Tant que la partie n'est  pas finie
    while nb_coups < 81 and len(l_coups_jouables) != 0:
        p = randint(0, len(l_coups_jouables)-1)
        a, b = l_coups_jouables[p]
        Plateau[a][b] = nb_coups % 2
        L_case_gagnée[nb_coups % 2][a].append(b)
        L_grille_gagnée, v_grille = grille_gagnée(
            nb_coups % 2, Plateau, a, b, L_case_gagnée, L_grille_gagnée)
        dernier_coup = [a, b]
        l_coups_jouables = coups_jouables(Plateau, dernier_coup)
        nb_coups += 1
        if v_grille == 1:  # Test si une grille a été gagnée
            v = victoire((nb_coups + 1) % 2, L_grille_gagnée, a)
            if v == 1:          # Test si la partie a été gagnée
                return (nb_coups + 1) % 2

    return "Nulle"


# Exécute l'algorithme Monte-Carlo dans une position donnée et retourne le coup à jouer
def UCT(Plateau0, nb_coups0, dernier_coup, temps, L_case_gagnée0, L_grille_gagnée0, k):
    # Coups jouables dans la  position actuelle
    coups_jouables0 = coups_jouables(Plateau0, dernier_coup)
    temps_debut = time.time()  # Initialisation du timer
    dico = {'ii': [0, 0, False]}

    # Initialisation du dictionnaire  pour les coups jouables initiaux
    for elt in coups_jouables0:
        chr = list_str(elt)
        # Nb de passages, nb de victoires  passant par ce noeud, booléen noeud ou feuille
        dico['ii' + chr] = [0, 0, True]

    # Exécution de l'algorithme Monte-Carlo sur une durée limitée
    while time.time() - temps_debut < temps:
        # Sauvegarde (Copie en profondeur)  de ce qui va ^etre modifié pendant le déroulé de l'algorithme Monte-Carlo
        nb_coups_int = nb_coups0
        Plateau_int = cp.deepcopy(Plateau0)
        L_case_gagnée_int, L_grille_gagnée_int = cp.deepcopy(
            L_case_gagnée0), cp.deepcopy(L_grille_gagnée0)

        # Détermination du chemin à exploirer selon la méthode UCT
        chemin = 'ii'
        c = False
        while not(c):  # Tant qu'une feuille n'est  pas atteinte
            M = -np.inf
            deb = chemin
            for cle, valeur in dico.items():
                if cle[:-2] == deb:        # Conserve le début de la série de coups
                    ni, wi, _ = valeur
                    cle_parent = cle[:-2]
                    Ni_parent = dico[cle_parent][0]
                    # Calcul du poids selon la  méthode UCT
                    poids = calcul_poids(ni, wi, Ni_parent, k)
                    if poids > M:    # Actualisation du max
                        M = poids
                        chemin = cle
                        c = _

        # Conversion de la chaine  de caractère en une suite de coups
        L_feuille_max = decryp(chemin)

        # Simulation de la partie  jusqu'à la feuille sélectionnée
        v = 0
        for coup in L_feuille_max:     # La suite de coups est jouée
            a, b = coup
            Plateau_int[a][b] = nb_coups_int % 2
            L_case_gagnée_int[nb_coups_int % 2][a].append(b)
            L_grille_gagnée_int, v_grille = grille_gagnée(nb_coups_int % 2, cp.deepcopy(
                Plateau_int), a, b, cp.deepcopy(L_case_gagnée_int), L_grille_gagnée_int)

            # Si le coup fait gagner  une grille
            if v_grille == 1:
                # Test si la partie a été remportée
                v = victoire(nb_coups_int % 2, L_grille_gagnée_int, a)
                if v == 1 and nb_coups_int % 2 == nb_coups0 % 2:         # Si le coup amène à une victoire
                    # Actualisation du dictionnaire  (cas victoire)
                    for i in range(len(L_feuille_max) + 1):
                        dico['ii' + list2list_str(L_feuille_max[:i])][0] += 1
                        dico['ii' + list2list_str(L_feuille_max[:i])][1] += 1

                # Si le coup amène à une défaite
                elif v == 1 and nb_coups_int % 2 == (nb_coups0 + 1) % 2:
                    # Actualisation du dictionnaire  (cas défaite)
                    for i in range(len(L_feuille_max)+1):
                        dico['ii' + list2list_str(L_feuille_max[:i])][0] += 1
                        dico['ii' + list2list_str(L_feuille_max[:i])][1] -= 1

            nb_coups_int += 1

        a, b = L_feuille_max[-1]  # Dernier coup de la série
        coups_jouables_int = cp.deepcopy(coups_jouables(Plateau_int, [a, b]))

        # Test s'il reste des coups  jouables
        if len(coups_jouables_int) == 0:
            # Actualisation du dictionnaire  (cas nulle)
            for i in range(len(L_feuille_max)+1):
                dico['ii' + list2list_str(L_feuille_max[:i])][0] += 1

        # Si la partie n'est pas  terminée après la série de coups
        elif v == 0:

            # Simulation d'un coup aléatoire à partir de la feuille
            resultat = partie_aleatoire(cp.deepcopy(Plateau_int), nb_coups_int, cp.deepcopy(
                L_case_gagnée_int), cp.deepcopy(L_grille_gagnée_int), [a, b])

            # Actualisation du dictionnaire  (cas victoire)
            if resultat == nb_coups0 % 2:
                for i in range(len(L_feuille_max)):
                    dico['ii' + list2list_str(L_feuille_max[:i])][0] += 1
                    dico['ii' + list2list_str(L_feuille_max[:i])][1] += 1
                dico[chemin][0] += 1
                dico[chemin][1] += 1
                dico[chemin][2] = False

            # Actualisation du dictionnaire  (cas défaite)
            elif resultat == (nb_coups0 + 1) % 2:
                for i in range(len(L_feuille_max)):
                    dico['ii' + list2list_str(L_feuille_max[:i])][0] += 1
                    dico['ii' + list2list_str(L_feuille_max[:i])][1] -= 1
                dico[chemin][0] += 1
                dico[chemin][1] -= 1
                dico[chemin][2] = False

            else:     # Actualisation du dictionnaire  (cas nulle)
                for i in range(len(L_feuille_max)):
                    dico['ii' + list2list_str(L_feuille_max[:i])][0] += 1
                dico[chemin][0] += 1
                dico[chemin][2] = False

            # Expansion de l'arbre à partir du chemin choisi précédemment
            for G, C in coups_jouables_int:
                dico[chemin + str(G) + str(C)] = [0, 0, True]

    # Détermination du coup à jouer
    cles, valeurs = [], []
    for key, value in dico.items():
        if len(key) == 4 and value[0] != 0:
            r = value[1]/value[0]
            valeurs.append(r)
            cles.append(key)

    ind = recherche_max_indice(valeurs)
    coup = decryp(cles[ind])
    return coup[0]


############
## Matchs ##
############


# Réalise une partie opposant l'aléatoire à l'aléatoire
def aleatoire_vs_aleatoire(g, c):
    Plateau = board()
    nb_coup = 0
    v = 0       # Variable de victoire
    L_case_gagnée, L_grille_gagnée = [[[] for _ in range(9)] for _ in range(2)], [
        [], []]
    a, b = g, c  # randint(0,8),randint(0,8)
    Plateau[a][b] = 0
    L_case_gagnée[0][a].append(b)
    l_coups_jouables = coups_jouables(Plateau, [a, b])
# afficher_plateau(Plateau)
    nb_coup += 1
    # Tant que la partie n'est  pas gagnée, et qu'il reste des coups à jouer
    while nb_coup < 81 and v == 0 and len(l_coups_jouables) != 0:
        # Récupère un coup aléatoire
        a, b = l_coups_jouables[randint(0, len(l_coups_jouables)-1)]
        Plateau[a][b] = nb_coup % 2                # Le coup est joué
        # Actualisation de la liste  des cases gagnées
        L_case_gagnée[nb_coup % 2][a].append(b)
        # Actualisation de la liste  des grilles gagnées
        L_grille_gagnée, v_grille = grille_gagnée(
            nb_coup % 2, Plateau, a, b, L_case_gagnée, L_grille_gagnée)

        if v_grille == 1:        # Si une grille est gagnée, on test si la partie est gagnée
            v = victoire(nb_coup % 2, L_grille_gagnée, a)
        nb_coup += 1
        # Actualisation de la liste  des coups jouables
        l_coups_jouables = coups_jouables(Plateau, [a, b])
# afficher_plateau(Plateau)
    # Résultat de la partie
    if v == 1:    # Si la partie est gagnée
        return (nb_coup + 1) % 2, nb_coup
    return "Nulle", nb_coup


# Exécute un match Minimax vs Aléatoire
def Minimax_vs_aleatoire(numero_joueur, profondeur, cote, coin, centre):
    Plateau = board()
    nb_coup = 1
    v = 0           # Variable de victoire
    L_case_gagnée, L_grille_gagnée = [[[] for _ in range(9)] for _ in range(2)], [
        [], []]
    # Premier coup joué
    if numero_joueur == 0:  # Si Minimax commence à jouer
        a, b = 4, 4           # On le fait jouer au milieu  (meilleur coup)
        Plateau[a][b] = 0
        L_case_gagnée[0][a].append(b)
        l_coups_jouables = coups_jouables(Plateau, [a, b])
    else:                  # Si l'aléatoire commence à jouer
        g, c = randint(0, 8), randint(0, 8)
        Plateau[g][c] = 0
        L_case_gagnée[0][g].append(c)
        l_coups_jouables = coups_jouables(Plateau, [g, c])
# afficher_plateau(Plateau)
    L_temps = []
    # Tant que la partie n'est  pas gagnée, et qu'il reste des coups à jouer
    while nb_coup < 81 and v == 0 and len(l_coups_jouables) != 0:
        # Si le prochain a joué est Minimax
        if nb_coup % 2 == numero_joueur:
            tps_deb = time.time()
            # Récupère le meilleur coup selon Minimax
            h = Minimax(numero_joueur, Plateau, nb_coup, [
                        g, c], L_case_gagnée, L_grille_gagnée, cote, coin, centre, profondeur)
# print(h)
            L_temps.append(time.time() - tps_deb)
            (a, b) = h[0]
            Plateau[a][b] = numero_joueur               # Le coup est joué
# time.sleep(2)
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[numero_joueur][a].append(b)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                numero_joueur, Plateau, a, b, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire(numero_joueur, L_grille_gagnée, a)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [a, b])

        # Si le prochain a joué est l'aléatoire
        else:
            # Récupère un coup aléatoire
            g, c = l_coups_jouables[randint(0, len(l_coups_jouables)-1)]
# time.sleep(2)
            # Le coup est joué
            Plateau[g][c] = (numero_joueur + 1) % 2
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[(numero_joueur+1) % 2][g].append(c)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                (numero_joueur+1) % 2, Plateau, g, c, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire((numero_joueur+1) % 2, L_grille_gagnée, g)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [g, c])

# afficher_plateau(Plateau)
        nb_coup += 1
    # Résultat de la partie
    if v == 1:     # Si la partie est gagnée
        return (nb_coup+1) % 2, nb_coup, sum(L_temps)/len(L_temps)
    return "Nulle", nb_coup, sum(L_temps)/len(L_temps)


# Exécute un match Alpha-Beta vs Aléatoire
def AlphaBeta_vs_aleatoire(numero_joueur, profondeur, cote, coin, centre):
    Plateau = board()
    nb_coup = 1
    v = 0           # Variable de victoire
    L_case_gagnée, L_grille_gagnée = [[[] for _ in range(9)] for _ in range(2)], [
        [], []]
    # Premier coup joué
    if numero_joueur == 0:  # Si Alpha-Beta commence  à jouer
        a, b = 4, 4           # On le fait jouer au milieu  (meilleur coup)
        Plateau[a][b] = 0
        L_case_gagnée[0][a].append(b)
        l_coups_jouables = coups_jouables(Plateau, [a, b])
    else:                  # Si l'aléatoire commence à jouer
        g, c = randint(0, 8), randint(0, 8)
        Plateau[g][c] = 0
        L_case_gagnée[0][g].append(c)
        l_coups_jouables = coups_jouables(Plateau, [g, c])
    afficher_plateau(Plateau)
    L_temps = []
    # Tant que la partie n'est  pas gagnée, et qu'il reste des coups à jouer
    while nb_coup < 81 and v == 0 and len(l_coups_jouables) != 0:
        # Si le prochain a joué est Alpha-Beta
        if nb_coup % 2 == numero_joueur:
            tps_deb = time.time()
            alpha, beta = -np.inf, np.inf
            # Récupère le meilleur coup selon Alpha-Beta
            h = alpha_beta(numero_joueur, Plateau, nb_coup, [
                           g, c], L_case_gagnée, L_grille_gagnée, cote, coin, centre, profondeur, alpha, beta)
            print(h)
            L_temps.append(time.time() - tps_deb)
            (a, b) = h[0]
            Plateau[a][b] = numero_joueur               # Le coup est joué
            time.sleep(1)
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[numero_joueur][a].append(b)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                numero_joueur, Plateau, a, b, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire(numero_joueur, L_grille_gagnée, a)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [a, b])

        # Si le prochain a joué est l'aléatoire
        else:
            # Récupère un coup aléatoire
            g, c = l_coups_jouables[randint(0, len(l_coups_jouables)-1)]
            time.sleep(1)
            # Le coup est joué
            Plateau[g][c] = (numero_joueur + 1) % 2
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[(numero_joueur+1) % 2][g].append(c)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                (numero_joueur+1) % 2, Plateau, g, c, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire((numero_joueur+1) % 2, L_grille_gagnée, g)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [g, c])

        afficher_plateau(Plateau)
        nb_coup += 1
    # Résultat de la partie
    if v == 1:     # Si la partie est gagnée
        return (nb_coup+1) % 2, nb_coup, sum(L_temps)/len(L_temps)
    return "Nulle", nb_coup, sum(L_temps)/len(L_temps)


# Exécute un match MC vs Aléatoire
def MC_vs_aleatoire(temps, numero_joueur):
    Plateau = board()
    nb_coup = 1
    v = 0           # Variable de victoire
    L_case_gagnée, L_grille_gagnée = [[[] for _ in range(9)] for _ in range(2)], [
        [], []]
    nb_simul = 0
    # Premier coup joué
    if numero_joueur == 0:  # Si Monte-Carlo commence  à jouer
        a, b = 4, 4           # On le fait jouer au milieu  (meilleur coup)
        Plateau[a][b] = 0
        L_case_gagnée[0][a].append(b)
        l_coups_jouables = coups_jouables(Plateau, [a, b])
    else:                  # Si l'aléatoire commence à jouer
        g, c = randint(0, 8), randint(0, 8)
        Plateau[g][c] = 0
        L_case_gagnée[0][g].append(c)
        l_coups_jouables = coups_jouables(Plateau, [g, c])
# afficher_plateau(Plateau)
    # Tant que la partie n'est  pas gagnée, et qu'il reste des coups à jouer
    while nb_coup < 81 and v == 0 and len(l_coups_jouables) != 0:
        # Si le prochain a joué est MC
        if nb_coup % 2 == numero_joueur:
            # Récupère le meilleur coup selon Monte-Carlo
            (a, b) = MC(Plateau, nb_coup, [g, c],
                        temps, L_case_gagnée, L_grille_gagnée)
            Plateau[a][b] = numero_joueur               # Le coup est joué
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[numero_joueur][a].append(b)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                numero_joueur, Plateau, a, b, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire(numero_joueur, L_grille_gagnée, a)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [a, b])

        # Si le prochain a joué est l'aléatoire
        else:
            # Récupère un coup aléatoire
            g, c = l_coups_jouables[randint(0, len(l_coups_jouables)-1)]
# time.sleep(2)
            # Le coup est joué
            Plateau[g][c] = (numero_joueur + 1) % 2
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[(numero_joueur+1) % 2][g].append(c)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                (numero_joueur+1) % 2, Plateau, g, c, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire((numero_joueur+1) % 2, L_grille_gagnée, g)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [g, c])

# afficher_plateau(Plateau)
        nb_coup += 1
    # Résultat de la partie
    if v == 1:     # Si la partie est gagnée
        return (nb_coup+1) % 2, nb_coup, nb_simul/nb_coup
    return "Nulle", nb_coup, nb_simul/nb_coup


# Exécute un match Alpha-Beta vs Monte-Carlo
def AB_vs_MC(numero_AB, temps, profondeur, cote, coin, centre):
    Plateau = board()
    nb_coup = 1
    v = 0           # Variable de victoire
    L_case_gagnée, L_grille_gagnée = [[[] for _ in range(9)] for _ in range(2)], [
        [], []]
    # Premier coup joué
    a, b = 4, 4
    Plateau[a][b] = 0
    L_case_gagnée[0][a].append(b)
    l_coups_jouables = coups_jouables(Plateau, [a, b])

    # afficher_plateau(Plateau)
    # Tant que la partie n'est  pas gagnée, et qu'il reste des coups à jouer
    while nb_coup < 81 and v == 0 and len(l_coups_jouables) != 0:
        # Si le prochain a joué est Alpha-Beta
        if nb_coup % 2 == numero_AB:
            g, c = a, b
            alpha, beta = -np.inf, np.inf
            # Récupère le meilleur coup selon Alpha-Beta
            h = alpha_beta(numero_AB, Plateau, nb_coup, [
                           g, c], L_case_gagnée, L_grille_gagnée, cote, coin, centre, profondeur, alpha, beta)
# print(h)
            (a, b) = h[0]
            Plateau[a][b] = numero_AB              # Le coup est joué
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[numero_AB][a].append(b)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                numero_AB, Plateau, a, b, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire(numero_AB, L_grille_gagnée, a)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [a, b])

        # Si le prochain a joué est Monte-Carlo
        else:
            (g, c) = MC(Plateau, nb_coup, [a, b], temps, L_case_gagnée, L_grille_gagnée)[
                0]  # Récupère le meilleur coup selon Monte-Carlo
# print((g,c))
            Plateau[g][c] = (numero_AB+1) % 2               # Le coup est joué
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[(numero_AB+1) % 2][g].append(c)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                (numero_AB+1) % 2, Plateau, g, c, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire((numero_AB+1) % 2, L_grille_gagnée, g)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [g, c])

# afficher_plateau(Plateau)
# time.sleep(2)
        nb_coup += 1
    # Résultat de la partie
    if v == 1:     # Si la partie est gagnée
        return (nb_coup+1) % 2, nb_coup
    return "Nulle", nb_coup


# Exécute un match UCT vs Aléatoire
def UCT_vs_aleatoire(temps, numero_joueur, k):
    Plateau = board()
    nb_coup = 1
    v = 0           # Variable de victoire
    L_case_gagnée, L_grille_gagnée = [[[] for _ in range(9)] for _ in range(2)], [
        [], []]
    # Premier coup joué
    if numero_joueur == 0:  # Si Monte-Carlo commence  à jouer
        a, b = 4, 4           # On le fait jouer au milieu  (meilleur coup)
        Plateau[a][b] = 0
        L_case_gagnée[0][a].append(b)
        l_coups_jouables = coups_jouables(Plateau, [a, b])
    else:                  # Si l'aléatoire commence à jouer
        g, c = randint(0, 8), randint(0, 8)
        Plateau[g][c] = 0
        L_case_gagnée[0][g].append(c)
        l_coups_jouables = coups_jouables(Plateau, [g, c])
    afficher_plateau(Plateau)
    # Tant que la partie n'est  pas gagnée, et qu'il reste des coups à jouer
    while nb_coup < 81 and v == 0 and len(l_coups_jouables) != 0:
        # Si le prochain a joué est UCT
        if nb_coup % 2 == numero_joueur:
            # Récupère le meilleur coup selon Monte-Carlo
            (a, b) = UCT(Plateau, nb_coup, [
                g, c], temps, L_case_gagnée, L_grille_gagnée, k)
            Plateau[a][b] = numero_joueur               # Le coup est joué
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[numero_joueur][a].append(b)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                numero_joueur, Plateau, a, b, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire(numero_joueur, L_grille_gagnée, a)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [a, b])
# time.sleep(2)
        # Si le prochain a joué est l'aléatoire
        else:
            # Récupère un coup aléatoire
            g, c = l_coups_jouables[randint(0, len(l_coups_jouables)-1)]
            time.sleep(2)
            # Le coup est joué
            Plateau[g][c] = (numero_joueur + 1) % 2
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[(numero_joueur+1) % 2][g].append(c)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                (numero_joueur+1) % 2, Plateau, g, c, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire((numero_joueur+1) % 2, L_grille_gagnée, g)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [g, c])

        afficher_plateau(Plateau)
        nb_coup += 1
    # Résultat de la partie
    if v == 1:     # Si la partie est gagnée
        return (nb_coup+1) % 2, nb_coup
    return "Nulle", nb_coup


# Exécute un match UCT vs Monte-Carlo
def UCT_vs_MC(temps, numero_joueur, k):
    Plateau = board()
    nb_coup = 1
    v = 0  # Variable de victoire
    L_case_gagnée, L_grille_gagnée = [[[] for _ in range(9)] for _ in range(2)], [
        [], []]

    # Premier coup joué
    a, b = 4, 4  # On le fait jouer au milieu  (meilleur coup)
    Plateau[a][b] = 0
    L_case_gagnée[0][a].append(b)
    l_coups_jouables = coups_jouables(Plateau, [a, b])
    afficher_plateau(Plateau)

    # Tant que la partie n'est  pas gagnée, et qu'il reste des coups à jouer
    while nb_coup < 81 and v == 0 and len(l_coups_jouables) != 0:
        if nb_coup % 2 == numero_joueur:  # Algorithme UCT joue
            dernier_coup = [a, b]
            a, b = UCT(Plateau, nb_coup, dernier_coup, temps,
                       L_case_gagnée, L_grille_gagnée, k)
        else:  # Algortihme Monte-Carlo  joue
            dernier_coup = [a, b]
            a, b = MC(Plateau, nb_coup, dernier_coup,
                      temps, L_case_gagnée, L_grille_gagnée)

        Plateau[a][b] = nb_coup % 2
        L_case_gagnée[nb_coup % 2][a].append(b)
        L_grille_gagnée, v_grille = grille_gagnée(
            nb_coup % 2, Plateau, a, b, L_case_gagnée, L_grille_gagnée)
        if v_grille == 1:
            v = victoire(nb_coup % 2, L_grille_gagnée, a)

        nb_coup += 1
        l_coups_jouables = coups_jouables(Plateau, [a, b])
        afficher_plateau(Plateau)

    # Résultat de la partie
    if v == 1:     # Si la partie est gagnée
        return (nb_coup+1) % 2  # , nb_coup
    return "Nulle"  # , nb_coup


# Exécute un match Alpha-Beta vs Monte-Carlo
def AB_vs_UCT(numero_AB, temps, profondeur, cote, coin, centre, k):
    Plateau = board()
    nb_coup = 1
    v = 0           # Variable de victoire
    L_case_gagnée, L_grille_gagnée = [[[] for _ in range(9)] for _ in range(2)], [
        [], []]
    # Premier coup joué
    a, b = 4, 4
    Plateau[a][b] = 0
    L_case_gagnée[0][a].append(b)
    l_coups_jouables = coups_jouables(Plateau, [a, b])

    # afficher_plateau(Plateau)
    # Tant que la partie n'est  pas gagnée, et qu'il reste des coups à jouer
    while nb_coup < 81 and v == 0 and len(l_coups_jouables) != 0:
        # Si le prochain a joué est Alpha-Beta
        if nb_coup % 2 == numero_AB:
            g, c = a, b
            alpha, beta = -np.inf, np.inf
            # Récupère le meilleur coup selon Alpha-Beta
            h = alpha_beta(numero_AB, Plateau, nb_coup, [
                           g, c], L_case_gagnée, L_grille_gagnée, cote, coin, centre, profondeur, alpha, beta)
# print(h)
            (a, b) = h[0]
            Plateau[a][b] = numero_AB              # Le coup est joué
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[numero_AB][a].append(b)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                numero_AB, Plateau, a, b, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire(numero_AB, L_grille_gagnée, a)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [a, b])

        # Si le prochain a joué est Monte-Carlo
        else:
            # Récupère le meilleur coup selon Monte-Carlo
            (g, c) = UCT(Plateau, nb_coup, [
                a, b], temps, L_case_gagnée, L_grille_gagnée, k)
# print((g,c))
            Plateau[g][c] = (numero_AB+1) % 2               # Le coup est joué
            # Actualisation de la liste  des cases gagnées
            L_case_gagnée[(numero_AB+1) % 2][g].append(c)
            # Actualisation de la liste  des grilles gagnées
            L_grille_gagnée, v_grille = grille_gagnée(
                (numero_AB+1) % 2, Plateau, g, c, L_case_gagnée, L_grille_gagnée)
            if v_grille == 1:     # Si une grille est gagnée, on test si la partie est gagnée
                v = victoire((numero_AB+1) % 2, L_grille_gagnée, g)
            # Actualisation de la liste  des coups jouables
            l_coups_jouables = coups_jouables(Plateau, [g, c])

# afficher_plateau(Plateau)
# time.sleep(2)
        nb_coup += 1
    # Résultat de la partie
    if v == 1:     # Si la partie est gagnée
        return (nb_coup+1) % 2, nb_coup
    return "Nulle", nb_coup
