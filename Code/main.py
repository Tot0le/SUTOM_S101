# IMPORTS
from affichage import Couleur, afficheBienvenue, afficherAccueil, afficherInformations, afficherMenuAleatoire, afficherMenuChangerDico, pressEnterToContinue, clearConsole, ALaLigne
from jeu import difficulteDifferentes, partie, traduireNombreDifficulte, verifSaisieLibre
from mots import donneListeMotNCaracteres, motDansDico, motRandomDansListe, verifDicoExiste
from score import afficherClassement, menuConnexionEtCreation 


def saisieMotParUser(monCheminDico : str, dicoExiste : bool) -> str | None:
    """
    Menu pour choisir si le mot que l'utilisateur va saisir pour choisir le mot à trouver est dans le dico ou non.
    Entrée : monCheminDico : chemin du dictionnaire
             dicoExiste : booléen indiquant si le dictionnaire existe ou non
    Sortie : chaine de caractere, soit libre soit un mot du dictionnaire selon le choix. Retourne None si l'utilisateur veut retourner au choix d'avant.
    """
    motATrouver : str | None
    conditionArret : bool
    monChoix : str
    estDansDico : bool

    motATrouver = None
    conditionArret = False

    while not conditionArret:

        conditionArret = True

        clearConsole()
        ALaLigne(3)

        print(f"{Couleur.ROUGE_VIF}--- Saisie Mot Utilisateur ---{Couleur.RESET}")

        # Voulez vous une saisie libre ou une saisie d'un mot qui est dans le dictionnaire ?
        print(f"Voulez vous une{Couleur.MAGENTA}{Couleur.GRAS} saisie libre{Couleur.RESET} ou une{Couleur.MAGENTA} saisie d'un mot{Couleur.GRAS} qui est dans le dictionnaire{Couleur.RESET} ?")
        ALaLigne(1)
        # Entrez 1 pour la saisie libre.
        print(f"Entrez {Couleur.ROUGE_VIF}1{Couleur.RESET} pour la{Couleur.MAGENTA}{Couleur.GRAS} saisie libre{Couleur.RESET}.")
        # Entrez 2 pour la saisie mot dans dictionnaire.
        print(f"Entrez {Couleur.ROUGE_VIF}2{Couleur.RESET} pour la{Couleur.MAGENTA} saisie mot dans dictionnaire{Couleur.RESET}.")
        # Entrez 3 pour retour.
        print(f"Entrez {Couleur.ROUGE_VIF}3{Couleur.RESET} pour {Couleur.MAGENTA}{Couleur.GRAS}retour{Couleur.RESET}.")

        # Votre choix : 
        monChoix = input("Votre choix : ")
        ALaLigne(1)

        match monChoix:
            case "1":
                # Vous avez choisi la saisie libre.
                print(f"Vous avez choisi la {Couleur.BLEU}saisie libre{Couleur.RESET}.")

                # Attention : ne pas montrer le mot au joueur qui devine.
                print(f"{Couleur.ROUGE_VIF}Attention{Couleur.RESET} : ne pas montrer le mot au joueur qui devine.")

                # Entrez le mot mystère :
                motATrouver = input(f"Entrez le {Couleur.MAGENTA}mot mystère{Couleur.RESET} : ")

                motATrouver = verifSaisieLibre(motATrouver)



            case "2":
                if not dicoExiste:
                    print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET} : le dictionnaire '{Couleur.CYAN_VIF}{monCheminDico}{Couleur.RESET}' n'a pas été trouvé. \
                          \nImpossible de saisir un mot dans le dictionnaire. Veuillez changer le chemin du dictionnaire dans le {Couleur.MAGENTA}menu principal{Couleur.RESET}.")
                    pressEnterToContinue()
                    conditionArret = False
                else:
                    # Vous avez choisi la saisie mot dans le dictionnaire.
                    print(f"Vous avez choisi la {Couleur.BLEU}saisie mot dans le dictionnaire{Couleur.RESET}.")

                    estDansDico = False

                    # Attention : ne pas montrer le mot au joueur qui devine.
                    print(f"{Couleur.ROUGE_VIF}Attention{Couleur.RESET} : ne pas montrer le mot au joueur qui devine.")
                    
                    # Entrez le mot mystère : 
                    motATrouver = input(f"Entrez le {Couleur.MAGENTA}mot mystère{Couleur.RESET} : ")

                    estDansDico = motDansDico(motATrouver, monCheminDico)

                    while not estDansDico:
                        # Saisie : Entrez le mot mystère
                        # Erreur, mot pas présent dans le dictionnaire.
                        print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET}, mot pas présent dans le dictionnaire.")
                        # Veuillez saisir le mot mystère : 
                        motATrouver = input(f"Veuillez saisir le {Couleur.MAGENTA}mot mystère{Couleur.RESET} : ")

                        estDansDico = motDansDico(motATrouver, monCheminDico)

            case "3":
                # Retour.
                print(f"{Couleur.JAUNE}Retour.{Couleur.RESET}")
                pressEnterToContinue()

                clearConsole()
                
            case _:
                # Erreur de saisie, veuillez saisir un nombre entre 1 et 3.
                print(f"{Couleur.ROUGE_VIF}Erreur de saisie{Couleur.RESET}, veuillez saisir un nombre entre {Couleur.ROUGE_VIF}1{Couleur.RESET} et {Couleur.ROUGE_VIF}3{Couleur.RESET}.")
                ALaLigne(3)
                pressEnterToContinue()
                conditionArret = False
    
    return motATrouver



def menuChangerCheminDico(cheminActuel : str) -> str:
    """
    Affiche le menu de configuration du chemin du dictionnaire.
    Permet de modifier le chemin ou de le remettre par défaut.
    Entrée : cheminActuel : chemin du dictionnaire actuel
    Sortie : nouveauChemin : chemin du dictionnaire modifié
    """
    monChoix : str
    nouveauChemin : str
    quitterMenu : bool

    nouveauChemin = cheminActuel
    quitterMenu = False

    while not quitterMenu:

        afficherMenuChangerDico(nouveauChemin)
        monChoix = input("Votre choix : ")
        ALaLigne(1)

        match monChoix:
            case "1":
                # Saisir nouveau chemin
                print(f"Veuillez saisir le {Couleur.MAGENTA}nom du fichier{Couleur.RESET} (ex: 'monDico.txt') :")
                nouveauChemin = input("Chemin : ")
                
                # Petit feedback
                if nouveauChemin == "":
                    print(f"{Couleur.ROUGE}Erreur :{Couleur.RESET} Le chemin ne peut pas être vide.")
                    nouveauChemin = cheminActuel
                else:
                    print(f"Le chemin a été défini sur : {Couleur.CYAN_VIF}{nouveauChemin}{Couleur.RESET}")
                
                pressEnterToContinue()

            case "2":
                # Reset
                nouveauChemin = "dictionnaire.txt"
                print(f"Le chemin a été réinitialisé sur : {Couleur.CYAN_VIF}{nouveauChemin}{Couleur.RESET}")
                pressEnterToContinue()

            case "3":
                # Retour
                print(f"{Couleur.JAUNE}Retour au menu principal.{Couleur.RESET}")
                # pressEnterToContinue() # Pas forcément nécessaire ici car on revient au menu principal
                quitterMenu = True

            case _:
                print(f"{Couleur.ROUGE_VIF}Erreur de saisie{Couleur.RESET}, veuillez choisir entre 1 et 3.")
                pressEnterToContinue()
    clearConsole()
    return nouveauChemin


def menuClassement() -> None:
    """
    Menu pour afficher le classement avec choix du mode de tri et du nombre de personnes à afficher
    """
    arretClassement : bool
    choix : str
    nombreClassement : int
    modeTrie : str

    arretClassement = False
    nombreClassement = 20
    modeTrie = "t"

    while not arretClassement :
        clearConsole()
        ALaLigne(3)
        afficherClassement("scores.bin", nombreClassement, modeTrie)
        ALaLigne(1)
        print(f"Saisissez ({Couleur.MAGENTA}t, f, n, d{Couleur.RESET}) pour changer le {Couleur.CYAN}mode de tri{Couleur.RESET}.")
        print(f"Saisissez un {Couleur.MAGENTA}nombre{Couleur.RESET} pour le {Couleur.CYAN}nombre de personnes{Couleur.RESET} que vous voulez voir.")
        print(f'Saisissez "{Couleur.ROUGE_VIF}q{Couleur.RESET}" pour {Couleur.ROUGE_VIF}quitter{Couleur.RESET}.')
        ALaLigne(1)
        choix = input("Saisir : ")
        if choix.isdigit():
            nombreClassement = int(choix)
        elif choix == "t" or choix == "f" or choix == "n" or choix == "d":
            modeTrie = choix
        elif choix == "q":
            arretClassement = True
        else:
            ALaLigne(1)
            print(f"{Couleur.ROUGE_VIF}Saisie incorrecte.{Couleur.RESET}")
            ALaLigne(1)
    
    clearConsole()

def menuMotAleatoire(nomUser : str | None, monCheminDico : str) -> None:
    """
    Menu pour choisir la difficulté et lancer une partie avec un mot aléatoire.
    Entrée : nomUser : nom de l'utilisateur connecté (None si pas connecté)
             monCheminDico : chemin du dictionnaire
    Sortie : None
    """
    difficulteEntier : str
    difficulte : str
    listDejaEssaye : list[int]
    indiceMotATrouver : int
    essaiDetermineMotRandom : bool

    afficherMenuAleatoire()

    # Saisie : Choisissez votre difficulté
    # Choisissez votre difficulté : 
    difficulteEntier = input(f"Choisissez votre {Couleur.MAGENTA}difficulté{Couleur.RESET} : ")


    # Traduit la difficulte qui est en nombre (en str pour éviter les crashs) sous forme de chaine de caractere correspondante
    difficulte = traduireNombreDifficulte(difficulteEntier)
    essaiDetermineMotRandom = True

    while difficulteEntier != "4" and difficulte == "erreur":

        # Saisie : Choisissez votre difficulté
        ALaLigne(1)
        # Erreur, entrez un chiffre entre 1 et 4 :
        difficulteEntier = input(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET}, entrez un chiffre entre {Couleur.ROUGE_VIF}1{Couleur.RESET} et {Couleur.ROUGE_VIF}4{Couleur.RESET} : ")

        # Traduit la difficulte qui est en nombre (en str pour éviter les crashs) sous forme de chaine de caractere correspondante
        difficulte = traduireNombreDifficulte(difficulteEntier)

    if difficulte != "erreur":
        ALaLigne(1)
        # Très bien ! Un mot a été choisi ! A vous de le deviner maintenant !
        print(f"{Couleur.BLEU}Très bien !{Couleur.RESET} Un mot à été choisi ! A vous de le deviner maintenant !")
        
        indiceMotATrouver = difficulteDifferentes(difficulte, [])
        motATrouver = motRandomDansListe(donneListeMotNCaracteres(indiceMotATrouver, monCheminDico))
        listDejaEssaye = [indiceMotATrouver]

        # Tant que motATrouver est vide on en cherche un autre
        while motATrouver == "" and essaiDetermineMotRandom:

            indiceMotATrouver = difficulteDifferentes(difficulte, listDejaEssaye)
            motATrouver = motRandomDansListe(donneListeMotNCaracteres(indiceMotATrouver, monCheminDico))
            listDejaEssaye.append(indiceMotATrouver)

            if indiceMotATrouver == -1:
                print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET}, aucun mot disponible dans le dictionnaire pour cette difficulté.")
                essaiDetermineMotRandom = False
                pressEnterToContinue()
                clearConsole()
                
        if motATrouver != "" :
            if nomUser is not None:
                partie(motATrouver, monCheminDico, difficulte, nomUser)
            else:
                partie(motATrouver, monCheminDico, difficulte)

    else:
        clearConsole()

def menuDebut() -> None :
    """
    Menu principal du jeu MOTUS.
    Permet de naviguer entre les différentes options du jeu.
    """
    monChoix : str
    motATrouver : str | None
    conditionArret : bool
    nomUser : str | None
    cheminDico : str
    dicoExiste : bool

    # INITIALISATION
    nomUser = None
    conditionArret = False
    cheminDico = 'dictionnaire.txt'

    clearConsole()
    ALaLigne(3)

    # === SAE 1.01 LASPOUJAS & ORLIANGE ===
    print(f"{Couleur.ROUGE_VIF}=== SAE 1.01 LASPOUJAS & ORLIANGE ==={Couleur.RESET}")

    ALaLigne(1)

    # Bienvenue dans MOTUS
    afficheBienvenue()
    pressEnterToContinue()
    clearConsole()
    
    while not conditionArret:
        conditionArret = False

        # Verification si le dico existe
        dicoExiste = verifDicoExiste(cheminDico)
        if not dicoExiste:
            print(f"{Couleur.ROUGE_VIF}Attention{Couleur.RESET} : le dictionnaire par défaut '{Couleur.CYAN_VIF}{cheminDico}{Couleur.RESET}' n'a pas été trouvé. \
                  \nVeuillez changer le chemin du dictionnaire dans le {Couleur.MAGENTA}menu principal{Couleur.RESET}. Ou vérifier qu'il se trouve bien dans le {Couleur.BLEU}dossier du programme{Couleur.RESET}.")

        if nomUser is not None:
            # Vous êtes connecté end tant que {nomUser}.
            print(f"Vous êtes connecté en tant que {Couleur.CYAN_VIF}{nomUser}{Couleur.RESET}.")

        afficherAccueil()
        
        # Votre choix :  
        monChoix = input("Votre choix : ")

        motATrouver = ""
        ALaLigne(3)
        match monChoix:
            case "1" : # cas utilisateur qui saisie

                motATrouver = saisieMotParUser(cheminDico, dicoExiste)
                if motATrouver is not None:
                    # Vous avez choisi le mot {motATrouver}.
                    print(f"Vous avez choisi le mot {Couleur.CYAN_VIF}{motATrouver}{Couleur.RESET}.")
                    
                    # Press Enter to continue.
                    pressEnterToContinue()
                    clearConsole()
                    
                    partie(motATrouver, cheminDico)

            case "2" : # cas Mot aléatoire
                if not dicoExiste:
                    print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET} : le dictionnaire '{Couleur.CYAN_VIF}{cheminDico}{Couleur.RESET}' n'a pas été trouvé. \
                          \nImpossible de jouer en mode mot aléatoire. Veuillez changer le chemin du dictionnaire dans le {Couleur.MAGENTA}menu principal{Couleur.RESET}.")
                    pressEnterToContinue()
                    clearConsole()
                else:
                    menuMotAleatoire(nomUser, cheminDico)
                

            case "3" : # se connecter ou créer un compte
                nomUser = menuConnexionEtCreation()
                    
            
            case "4":
                # Information
                afficherInformations()

            case "5" :
                # Classement
                menuClassement()

            case "6" :
                # Changer chemin dictionnaire
                cheminDico = menuChangerCheminDico(cheminDico)

            case "7" :
                # Vous avez quitté.
                print(f"Vous avez {Couleur.MAGENTA}{Couleur.GRAS}quitté{Couleur.RESET}.")
                conditionArret = True

            case _ :
                # Erreur de saisie, veuillez saisir un choix entre 1 et 5.
                print(f"{Couleur.ROUGE_VIF}Erreur de saisie{Couleur.RESET}, veuillez saisir un choix entre {Couleur.ROUGE_VIF}1{Couleur.RESET} et {Couleur.ROUGE_VIF}5{Couleur.RESET}.")
                ALaLigne(1)



if __name__ == "__main__" :
    menuDebut()