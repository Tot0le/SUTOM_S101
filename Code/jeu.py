# IMPORTS
from random import randint
from time import time
from affichage import ALaLigne, Couleur, afficherCadreJeu, afficherEcranDefaite, afficherEcranVictoire, clearConsole, colorerMotSutom, construireLigneIndice, creerGrilleSutom, pressEnterToContinue
from mots import aLaMemeTaille, commenceParBonneLettre, estLeMemeMot, motDansDico, trouverLettresBienPlace, trouverLettresCommunes
from score import calculerScore, rajoutPointsVictoire


def verifSaisieLibre(monMot : str) -> str:
    """
    Fonction vérifiant si le mot saisie contient des espaces ou est vide, demande de resaisir tant que condition non respectée.
    
    
    
    Parameters:
        monMot (str): mot saisie de l'utilisateur.
    
    Returns:
        monMot (str): mot ne contenant pas d'espace et n'étant pas vide.
    """
    while " " in monMot or monMot == "":
        # Saisie invalide.
        print(f"Saisie{Couleur.MAGENTA} invalide{Couleur.RESET}.")
        # Le mot ne doit pas contenir d'espaces ni être vide.
        print(f"Le mot ne doit {Couleur.ROUGE}pas contenir d'espaces{Couleur.RESET} ni être {Couleur.ROUGE}vide{Couleur.RESET}.")
        # Veuillez saisir le mot mystère : 
        monMot = input(f"Veuillez saisir le {Couleur.MAGENTA}mot mystère{Couleur.RESET} : ")
    
    return monMot


def traduireNombreDifficulte(monChoix : str) -> str :
    """
    Traduit le choix de chaine d'un entier en mot correspondant :
    * "1" : "facile"
    * "2" : "normale"
    * "3" : "difficile"

    Parameters:
        monChoix (str): choix de l'utilisateur

    Returns:
        str: retourne le mot "facile", "normale", "difficile" ou "erreur".
    """
    result : str
    match monChoix :
        case "1":
            result = "facile"
        case "2":
            result = "normale"
        case "3":
            result = "difficile"
        case _ :
            # print("Erreur de traduction.") # Géré dans le main
            result = "erreur"
    return result

def difficulteDifferentes(difficulte : str, listNbLettreDejaEssaye : list[int]) -> int :
    """
    Fonction qui retourne un nombre de lettres aléatoire en fonction de la difficulté en entrée. Si la liste des nombres de lettres déjà essayés n'est pas vide, on évite de proposer un mot avec le même nombre de lettres.
    
    :param difficulte: Le niveau choisi ("facile", "normale", "difficile")
    :type difficulte: str
    :return: Retourne le nombre de lettres du mot que l'utilisateur devra trouver.
    :rtype: int
    """
    res : int
    nbLettresPossibles : list[int]

    if listNbLettreDejaEssaye != []:
        # On évite de proposer un mot avec le même nombre de lettres qu'un mot déjà essayé
        # On crée une liste des nombres de lettres possibles

        match difficulte :
            case "facile" :
                nbLettresPossibles = [2,3,4,5,6]
            case "normale" :
                nbLettresPossibles = [7,8,9,10]
            case "difficile" :
                nbLettresPossibles = [11,12,13,14,15]
            case _:
                # Erreur, cette difficultée n'existe pas.
                print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET}, cette difficultée n'existe pas.")
                raise ValueError
            
        for nbLettre in listNbLettreDejaEssaye:
            if nbLettre in nbLettresPossibles:
                nbLettresPossibles.remove(nbLettre)
        
        if nbLettresPossibles == []:
            res = -1 # Aucun mot possible
        else:
            res = nbLettresPossibles[randint(0, len(nbLettresPossibles) - 1)]
    else:

        match difficulte :
            case "facile" :
                res = randint(2,6)
            case "normale" :
                res = randint(7,10)
            case "difficile" :
                res = randint(11,15)
            case _: 
                # Erreur, cette difficultée n'existe pas.
                print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET}, cette difficultée n'existe pas.")
                raise ValueError
    return res


def partie(motATrouver : str, monCheminDico : str, difficulte : str | None = None, monNom : str | None = None) -> None:
    """
    Simule la partie de SUTOM
    Parameters:
        motATrouver (str): Le mot à deviner.
        monCheminDico (str): Le chemin du dictionnaire.
        difficulte (str | None): La difficulté choisie ("facile", "normale", "difficile") ou None pour sans difficulté.
        monNom (str | None): Le nom du joueur (pour le score) ou None si pas de score.
    Returns:
        None
    """
    tailleMot : int
    compteur : int
    motUser : str
    ligneAvecIndice : str
    grille : str
    trouve : bool
    perdu : bool
    lettresCommunes : list[str]
    lettresBienPlacees : list[bool]
    propositions : list[str]
    nbTentativesMax : int
    estVictoire : bool
    indicesReveles : set[int] # les indices des lettres qu'on a trouvé ou qui sont révélés par l'indice
    candidats : list[int]
    nouvelIndice : int
    aDejaEuIndice : bool

    # Variables pour scores :
    tempsUser : float
    score : int | None


    # INITIALISATION
    propositions = []
    nbTentativesMax = 6
    trouve = False
    perdu = False
    aDejaEuIndice = False

    motATrouver = motATrouver.upper()
    compteur = 1
    tailleMot = len(motATrouver)

    indicesReveles = {0}
    tempsUser = time()

    # Boucle de jeu
    while not perdu and not trouve:
        
        # Gérer les indices qui sont révélés
        if not aDejaEuIndice and compteur == 4 and (tailleMot - len(indicesReveles)) > 1:
            candidats = []
            for i in range(tailleMot):
                if i not in indicesReveles:
                    candidats.append(i)

            if len(candidats) > 0:
                aDejaEuIndice = True
                nouvelIndice = candidats[randint(0, len(candidats) - 1)]
                indicesReveles.add(nouvelIndice)

        # On construit la ligne avec les indices
        ligneAvecIndice = construireLigneIndice(tailleMot, motATrouver, indicesReveles)
        
        # On crée la grille
        grille = creerGrilleSutom(ligneAvecIndice, propositions, nbTentativesMax, tailleMot)


        # Affichage du cadre de jeu
        clearConsole()
        ALaLigne(4)

        afficherCadreJeu(difficulte, tailleMot, len(propositions), nbTentativesMax, grille)

        ALaLigne(1)
        
        # Entrez votre proposition :
        motUser = input(f"Entrez votre {Couleur.MAGENTA}proposition{Couleur.RESET} : ").upper()

        # On incrémente le compteur (tentative consommée pour l'instant)
        compteur += 1

        
        # Vérification dictionnaire
        if difficulte is not None and difficulte != "facile":
            while not motDansDico(motUser, monCheminDico):
                # Erreur, veuillez saisir un mot présent dans le dictionnaire :
                print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET}, veuillez saisir un {Couleur.MAGENTA}mot présent{Couleur.RESET} dans le dictionnaire.")
                motUser = input(f"Veuillez resaisir votre {Couleur.MAGENTA}proposition{Couleur.RESET} : ").upper()

        # Vérification de la taille
        if aLaMemeTaille(motUser, motATrouver) :
            if commenceParBonneLettre(motUser, motATrouver):
                lettresCommunes = trouverLettresCommunes(motUser, motATrouver)
                lettresBienPlacees = trouverLettresBienPlace(motUser, motATrouver)

                for i in range(len(lettresBienPlacees)):
                    if lettresBienPlacees[i]:
                        indicesReveles.add(i) # On ajoute les lettres bien placés pour donner un indice utile à partir du 4eme essaie


                # Affichage du mot que l'utilisateur a saisie en couleur
                propositions.append(colorerMotSutom(motUser, motATrouver, lettresCommunes, lettresBienPlacees))


                estVictoire = estLeMemeMot(lettresBienPlacees)


                # On reconstruit la grille si il y a une victoire ou une défaite
                if estVictoire or compteur > nbTentativesMax:
                    
                    grille = creerGrilleSutom(ligneAvecIndice, propositions, nbTentativesMax, tailleMot)
                    clearConsole()


                if not estVictoire and compteur > nbTentativesMax:
                    # C'est PERDU : On affiche direct l'écran de défaite
                    afficherEcranDefaite(motATrouver, difficulte, nbTentativesMax, grille)
                    pressEnterToContinue()
                    perdu = True
                    clearConsole()

                elif estVictoire:
                    # C'est GAGNÉ
                    tempsUser = time() - tempsUser
                    trouve = True
                    score = calculerScore(tempsUser, compteur - 1, difficulte) # compteur - 1 car on a incrémenté au début

                    afficherEcranVictoire(score, motATrouver, difficulte, len(propositions), nbTentativesMax, grille)

                    # Gère le rajout des points ou non 
                    rajoutPointsVictoire(difficulte, score, monNom)

                    pressEnterToContinue()
                    clearConsole()
            else :
                print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET}, la première lettre de votre proposition ne correspond pas à celle du mot à deviner.")
                compteur -= 1 # On redonne sa chance au compteur
                pressEnterToContinue()

        # Pas la bonne taille
        else :
            print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET}, la valeur entrée n'est pas conforme au {Couleur.MAGENTA}nombre de lettres{Couleur.RESET} demandées.")
            compteur -= 1 # On redonne sa chance au compteur
            pressEnterToContinue()

