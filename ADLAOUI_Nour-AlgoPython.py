"""
symboles <- ["X","O"]

tour <- 0
"""
tour=0
symboles=["X","O"] #création d'un tableau de dimension 2 qui prend en valeur les symboles des joueurs


"""
fonction grille_init() -> tableau de tableau d'entiers
Variables
    parametre
        /
    interne
        i <- entier
    externe
        grille <- tableau de tableau d'entiers
Début
    grille <- tableau de tableau d'entiers
    pour i allant jusqu'à 6 faire
        grille.append(["*"]*7)
    fin_pour
    retourner grille
fin

grille <- grille_init()
"""
def grille_init():
    """
    Cette fonction vient créer un tableau de dimension 6 ou chacun des 6 tableaux
    qui le compose sont de dimension 7 (donc 6 lignes et 7 colonnes
    """
    grille=[] #création du tableau de tableau nommé grille qui pour l'instant est encore vide
    for i in range(6): #boucle 6 fois soit le nombre de lignes de notre grille de jeu
        grille.append(["*"]*7) #ajoute un tableau de dimension 7 avec en valeur une chaine de caractere ce qui permettra d'obtenir un tableau grille avec 6 tableau de 7 valeurs
    return grille #retourne le tableau de tableau nommé grille

grille=grille_init() #création d'un variable grille qui prend en valeur le résultat de la fonction grille_init()


"""
fonction affiche_grille(tab:tableau de tableau d'entiers) -> tableau d'entiers
Variables
    parametre
        tab <- tableau de tableau d'entiers
    interne
        i, j <- entiers
    externe
        grille <- grille graphique
        tableau <- tableau de tableau d'entiers
Début
    écrire("+---+---+---+---+---+---+---+")
    pour j allant jusqu'à 6 faire
        écrire("|", end="")
        pour i allant jusqu'à 7 faire
            print(f" {tab[j][i]}", end=" |")
        écrire("\n", end="")
        écrire("+---+---+---+---+---+---+---+")
    fin_pour
    écrire("| 1 | 2 | 3 | 4 | 5 | 6 | 7 |")
    écrire("+---+---+---+---+---+---+---+")
fin

écrire(affiche_grille(grille))
"""
def affiche_grille(tab):
    """
    Cette fonction vient afficher le tableau précedement créer par la fonctiont
    grille_init() en ajoutant de l'esthétisme a l'aide d'une grille de jeu
    """
    print("+---+---+---+---+---+---+---+") #ligne de délimitation de tableau du haut
    for j in range(6):
        print("|", end="") #séparation pour le coté gauche au début de chaque ligne
        for i in range(7):
            print(f" {tab[j][i]}", end=" |") #valeur du tableau de tableau ainsi que la délimitation entre les valeurs de chaque colonne et délimitation en fin de ligne a gauche
        print("\n", end="") #reviens a la ligne pour chaque ligne après avoir afficher les 7 colonnes de la ligne
        print("+---+---+---+---+---+---+---+") #ligne de délimitation de tableau entre les lignes
    print("| 1 | 2 | 3 | 4 | 5 | 6 | 7 |") #chiffre des colonnes
    print("+---+---+---+---+---+---+---+") #ligne de délimitation de tableau du bas

affiche_grille(grille) #lance la fonction afin d'afficher le tableau au lancement du fichier

"""
fonction colonne_libre(tab: tableau de tableau d'entier,
                       colonne: entier) -> tableau de tableau d'entier
Variables
    parametre
        tab <- tableau de tableau d'entiers
        colonne <- entier
    interne
        /
    externe
        res <- booleen
Début
    si tab[0][colonne-1]="*" faire
        retourne True
    sinon
        retourne False
    fin_si
fin
"""
def colonne_libre(tab, colonne):
    if tab[0][colonne-1]=="*":
        return True #renvoie vraie si si la derniere case de la colonne est '*'
    return False #renvoie faux si si la derniere case de la colonne n'est pas '*'

#colonne_libre(grille, 1)



"""
fonction place_jeton(tab: tableau de tableau d'entiers,
                     colonne: entier,
                     tour: entier) -> chaine de caractere
Variables
    parametres
        tab <- tableau de tableau d'entiers
        colonne, tour <- entier
    interne
        i <- entier
    externe
        res <- chaine de caractere dans un tableau
Début
    i <- 5
    si colonne_libre(tab, colonne) est vraie faire
        tant que i>=0 faire
            si tab[i][colonne-1]="*" faire
                si tour%2 = 0 faire
                    tab[i][colonne-1] <- "X"
                sinon faire
                    tab[i][colonne-1] <- "O"
                fin_si
                tour <- tour + 1
                retourne affiche_grille(tab)
            sinon faire
                i <- i-1
            fin_si
        fin_tant_que
    fin_si
fin
"""

def place_jeton(tab, colonne, tour):
    i=5 #la variable i est initialiser a 5
    if colonne_libre(tab, colonne): #vérifie si la colonne est libre
        while i >= 0: #tant que la variable i est superieur ou égale à 0
            if tab[i][colonne-1]=="*": #si la case est remplie du symbole "*"
                if tour%2 == 0:
                    tab[i][colonne-1]="X" #change la valeur de la case par le symbole si le reste de l'entier tour est 0
                else:
                    tab[i][colonne-1]="O" #si la condition ci dessus n'est pas vraie alors la valeur de la case est changé par l'autre symbole
                return affiche_grille(tab) #retourne la fonction affiche_grille(tab) pour montrer le nouveau tableau avec le changement de valeur
            else:
                i-=1 #enleve 1 à i si la case n'est pas remplie du symbole "*"



"""
fonction horizontale(tab: tableau de tableau d'entier,
                     tour: entier) -> booleen
Variables
    parametre
        tab <- tableau de tableau d'entiers
        tour <- entier
    interne
        j, i, cpt <- entier
    externe
        res <- booleen
Début
    pour j allant jusqu'à 6 faire
        cpt <- 0
        pour i allant jusqu'à 7 faire
            si tab[j][i] = symboles[tour%2] faire
                cpt <- cpt + 1
                si cpt = 4 faire
                    retourne True
                fin_si
            sinon faire
                cpt <- 0
            fin_si
        fin_pour
    retourne False
fin
"""

def horizontale(tab, tour):

    for j in range(6):#repete 6 fois
        cpt=0 #la variable cpt est initialiser a 0
        for i in range(7): #repete 7 fois
                if tab[j][i] == symboles[tour%2]: #si la case est deja remplie d'un symbole de joueur
                    cpt +=1 #ajoute 1 au compteur si le symbole est identique a celui précedément trouver a sa gauche
                    if cpt==4:
                        return True #retourne vraie si le compteur atteint 4
                else:
                    cpt = 0 #si la case n'est pas remplie d'un symbole alors la valeur cpt est réinitialisé

    return False #sinon renvoie faux

#b=horizontale(grille, 2)

#print(b)

"""
fonction verticale(tab: tableau de tableau d'entier,
                     tour: entier) -> booleen
Variables
    parametre
        tab <- tableau de tableau d'entiers
        tour <- entier
    interne
        j, i, cpt <- entier
    externe
        res <- booleen
Début
    pour i allant jusqu'à 6 faire
        cpt <- 0
        pour j allant jusqu'à 7 faire
            si tab[j][i] = symboles[tour%2] faire
                cpt <- cpt + 1
                si cpt = 4 faire
                    retourne True
                fin_si
            sinon faire
                cpt <- 0
            fin_si
        fin_pour
    retourne False
fin
"""

def verticale(tab, tour):

    for j in range(7): #repete 6 fois
        cpt=0 #la variable cpt est initialiser a 0
        for i in range(6): #repete 7 fois
            if tab[i][j] == symboles[tour%2]: #si la case est deja remplie d'un symbole de joueur
                cpt +=1 #ajoute 1 au compteur si le symbole est identique a celui précedément trouver au dessus
                if cpt==4:
                    return True #retourne vraie si le compteur atteint 4
            else:
                cpt = 0 #si la case n'est pas remplie d'un symbole alors la valeur cpt est réinitialisé

    return False #sinon renvoie faux


#a=verticale(grille, 2)

#print(a)

def diagonale(tab, tour):
    for i in range(3):
        for j in range(3):
            cpt = 0
            for c in range(4):
                if tab[i+c][j+c] == symboles[tour%2]:
                    cpt +=1 #ajoute 1 au compteur si le symbole est identique a celui précedément trouver au dessus
                    if cpt==4:
                        return True #retourne vraie si le compteur atteint 4
                else:
                    cpt = 0 #si la case n'est pas remplie d'un symbole alors la valeur cpt est réinitialisé

    for i in range(3):
        for j in range(3,7):
            cpt = 0
            for c in range(4):
                if tab[i+c][j-c] == symboles[tour%2]:
                    cpt +=1 #ajoute 1 au compteur si le symbole est identique a celui précedément trouver au dessus
                    if cpt==4:
                        return True #retourne vraie si le compteur atteint 4
                else:
                    cpt = 0 #si la case n'est pas remplie d'un symbole alors la valeur cpt est réinitialisé

    return False #sinon renvoie faux

#c=diagonale(grille, 2)
#print(c)


"""
fonction gagne(tab: tableau de tableau d'entier,
               tour: entier) -> booleen
Variables
    parametre
        tab <- tableau de tableau d'entiers
        tour <- entier
    interne
        /
    externe
        res <- booleen
Début
    si verticale(tab, tour) faire
        retourne True
    sinon si horizontale(tab, tour) faire
        retourne True
    sinon si diagonale(tab, tour) faire
        retourne True
    sinon faire
        retourne False
    fin_si
fin
"""

def gagne(tab, tour):
    if verticale(tab, tour):
        return True #renvoie vraie si 4 memes jetons sont cote a cote de maniere verticale quelque soit la colonne
    elif horizontale(tab, tour):
        return True #renvoie vraie si 4 memes jetons sont cote a cote de maniere horizontale quelque soit la ligne
    elif diagonale(tab, tour):
        return True #renvoie vraie si 4 memes jetons sont cote a cote de maniere diagonale quelque soit la colonne et la ligne
    return False #renvoie faux si 4 memes jetons ne sont pas cote a cote

"""
fonction tour_joueur(tab: tableau de tableau d'entier,
                     tour: entier) -> chaine de caractere
Variables
    parametre
        tab <- tableau de tableau d'entiers
        tour <- entier
    interne
        colonne <- entier
    externe
        res <- chaine de caractere
Début
    écrire("Quelle colonne souhaitez vous jouer : ")
    colonne <- lire()
    si colonne_libre(tab, colonne) est vraie faire
        place_jeton(tab, colonne, tour)
        tour <- tour + 1
    sinon faire
        écrire("Veuillez choisir une autre colonne, celle ci est plaine")
        tour_joueur(tab, tour)
    fin_si
fin
"""

def tour_joueur(tab, tour):
    colonne = int(input("Quelle colonne souhaitez vous jouer : ")) #demande aux joueurs la colonne qu'ils souhaitent jouer
    if colonne_libre(tab, colonne): #vérifie si la colonne est libre
        place_jeton(tab, colonne, tour) #appelle la fonction pour placé un jeton
        return tour + 1 #ajoute 1 au compteur de tour
    else: #si la colonne n'est pas libre
        print("Veuillez choisir une autre colonne, celle ci est plaine") #écris le message
        return tour

"""
fonction egalite(tab: tableau de tableau d'entier) -> chaine de caractere
Variables
    parametre
        tab <- tableau de tableau d'entiers
    interne
        cpt, i <- entier
    externe
        res <- chaine de caractere
Début
    cpt <- 1
    pour i allant jusqu'à(7) faire
        si colonne_libre(grille, cpt) est vraie faire
            cpt <- cpt +1
        fin_si
    fin_pour
    si cpt = 8 faire
        écrire("Egalité")
    fin_si
fin
"""

def egalite(tab):
    cpt=1
    for i in range(7):
        if colonne_libre(grille, cpt)==False: #vérifie toutes les dernieres cases des colonnes pour vérifier si le tableau est plein
            cpt += 1 #compteur incrémenté de 1 a chaque foir la condition ci dessus est vraie
    if cpt ==8:
        print("Egalité") #écrit "égalité" si le tableau est plein

"""
fonction jouer(tab: tableau de tableau d'entier) -> chaine de caractere
Variables
    parametre
        tab <- tableau de tableau d'entiers
    interne
        /
    externe
        res <- chaine de caractere
Début
    tour_joueur(tab, tour)
    si gagne(tab, tour) est vraie faire
        écrire(f"Bravo aux {symboles[tour%2]}, vous avez gagné !")
    sinon si egalite(tab) est vraie faire
        écrire("Bravo à vous deux, il y a égalité")
    sinon faire
        jouer(tab)
    fin_si
fin

écrire(jouer(grille))
"""

def jouer(tab):
    tour = 0
    while True:
        if gagne(tab, tour):
            print(f"Bravo aux {symboles[tour%2]}, vous avez gagné !") #si la fonction gagne(tab, tour) renvoie vraie alors la fonction jouer(tab) écrit le message
            break
        elif egalite(tab):
            print("Bravo à vous deux, il y a égalité") #si la fonction egalite(tab) renvoie vraie alors la fonction jouer(tab) écrit le message
            break
        tour = tour_joueur(tab, tour)


jouer(grille) #la fonction est lancée avec en parametre le tableau et le jeu commence a l'exécution du fichier