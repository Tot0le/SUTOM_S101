# IMPORTS
from outils import chargerFichierBin, donneLigneFichierBin, donneToutFichierBin, saisieYesOrNO, sauvegarderFichierBin, trieDonnee
from affichage import Couleur, ALaLigne, clearConsole, pressEnterToContinue, afficherErreur

NOM_FICHIER : str
NOM_FICHIER = "scores.bin"

class ScoreJoueur:
    """Classe représentant un joueur avec ses scores."""
    nom : str
    motDePasse : str
    scoreTotal : int
    scoreMaxFacile : int
    scoreMaxNormale : int
    scoreMaxDifficile : int

def verifCreationMotDePasse(motDePasse1 : str) -> bool:
    """
    Demande la confirmation du mot de passe, si le mot de passe pas bon, renvoie False, True si bon


    Parameters:
        motDePasse1 (str): le mot de passe que l'utilisateur a saisie

    Returns:
        booléen: le mot de passe est confirmer : True, le mot de passe n'est pas confirmer : False
    """
    confirme : bool
    motDePasse2 : str

    confirme = False

    print(f"    ! {Couleur.MAGENTA}{Couleur.GRAS}Confirmation{Couleur.RESET} de {Couleur.MAGENTA}mot de passe{Couleur.RESET} !")
    motDePasse2 = input(f"Veuillez {Couleur.MAGENTA}{Couleur.GRAS}resaisir{Couleur.RESET} votre {Couleur.MAGENTA}mot de passe {Couleur.RESET}: ")

    if motDePasse1 == motDePasse2:
        confirme = True

    return confirme

def trouverNomJoueur(liste_joueurs: list, nom_recherche: str) -> ScoreJoueur | None:
    """
    Parcourt la liste séquentiellement pour trouver l'objet ScoreJoueur correspondant au nom.
    
    Entrée : liste_joueurs : la liste des joueurs existants.
             nom_recherche : le nom (str) que l'on cherche.
    Sortie : L'objet ScoreJoueur si trouvé, sinon None.
    """
    joueur : ScoreJoueur

    for joueur in liste_joueurs:
        if joueur.nom == nom_recherche:
            return joueur
    return None

def creerInstanceJoueur(nom: str, mdp: str) -> ScoreJoueur:
    """
    Crée une structure ScoreJoueur et initialise ses données.
    
    Entrée : nom : le nom du nouveau joueur (str).
             mdp : le mot de passe du nouveau joueur (str).
    Sortie : Un nouvel objet de type ScoreJoueur initialisé à 0.
    """
    nouveau : ScoreJoueur
    
    nouveau = ScoreJoueur()
    
    nouveau.nom = nom
    nouveau.motDePasse = mdp
    nouveau.scoreTotal = 0
    nouveau.scoreMaxFacile = 0
    nouveau.scoreMaxNormale = 0
    nouveau.scoreMaxDifficile = 0
    
    return nouveau

def joueurExiste(joueur: ScoreJoueur, nom: str | None) -> tuple[str | None, bool]:
    """
    Gère la vérification du mot de passe pour un joueur existant.
    """
    mdpSaisi : str
    accesAutorise : bool
    tentatives : int


    # Profil '{nom}' trouvé.
    print(f"    Profil '{Couleur.CYAN_VIF}{nom}{Couleur.RESET}' trouvé.")
    
    accesAutorise = False
    tentatives = 0
    
    # On laisse 3 chances
    while not accesAutorise and tentatives < 3:
        ALaLigne(1)
        # Veuillez entrer votre mot de passe : 
        mdpSaisi = input(f"Veuillez entrer votre {Couleur.MAGENTA}mot de passe{Couleur.RESET} : ")
        
        # Si mot de passe bon
        if mdpSaisi == joueur.motDePasse:
            ALaLigne(1)
            # Mot de passe correct. Bienvenue {nom} !
            print(f"    {Couleur.VERT}Mot de passe correct{Couleur.RESET}. Bienvenue{Couleur.CYAN_VIF} {nom}{Couleur.RESET} !")
            accesAutorise = True
        else:
            tentatives = tentatives + 1
            ALaLigne(1)
            # Mot de passe incorrect ({tentatives}/3)
            print(f"    {Couleur.ROUGE}Mot de passe incorrect{Couleur.RESET} ({Couleur.ROUGE}{tentatives}/3{Couleur.RESET})")
    
    if accesAutorise:
        success = True

    else:
        ALaLigne(1)
        # Accès refusé.
        print(f"{Couleur.ROUGE_VIF}Accès refusé.{Couleur.RESET}")
        success = False
        nom = None
    
    # Press Enter to continue.
    pressEnterToContinue()
    clearConsole()

    return nom, success


def connexionJoueur() -> tuple[str | None, bool]:
    """
    Gère la logique de connexion ou d'inscription avec mot de passe.
    Si le joueur n'existe pas, demande de créer un mot de passe.
    Si le joueur existe, demande de saisir le mot de passe pour vérifier.
    
    Entrée : nom : le nom de l'utilisateur qui tente de se connecter.
    Sortie : booléen (True si connecté/créé avec succès, False si échec mot de passe).
    """
    nom : str | None
    success : bool
    liste : list
    joueur : ScoreJoueur | None
    
    # Connexion.
    print(f"    {Couleur.MAGENTA}{Couleur.GRAS}Connexion.    {Couleur.RESET}")
    ALaLigne(1)
    # Entrez votre nom : 
    nom = input(f"Entrez votre {Couleur.MAGENTA}nom{Couleur.RESET} : ")
    ALaLigne(1)

    liste = chargerFichierBin(NOM_FICHIER)
    
    joueur = trouverNomJoueur(liste, nom)
    
    # Si le joueur n'existe pas déjà
    if joueur is None:
        # Le profil '{nom}' n'existe pas.
        print(f"    Le profil '{Couleur.CYAN_VIF}{nom}{Couleur.RESET}' {Couleur.ROUGE}n'existe pas{Couleur.RESET}.")

        ALaLigne(1)
        nom, success = creerJoueur(liste)

    # Si le joueur existe (il faut vérifier le mdp)
    else:
        nom, success = joueurExiste(joueur, nom)

    return nom, success

def pseudoDejaPris(laListe : list, leNom : str) -> str :
    """
    Verifie si le pseudo est déjà pris ou non dans la liste.
    
    Parameters:
        laListe (list): la liste du fichier binaire de score chargée
        leNom (str): Le nom que le joueur a choisi
    
    Returns:
        leNom (str): un nom que l'utilisateur a saisie qui n'est pas déjà pris.
    """
    # Tant que le nom du joueur est déjà pris : 
    while trouverNomJoueur(laListe, leNom) is not None:
        ALaLigne(1)
        # Désolé, le pseudo est déjà pris.
        print(f"{Couleur.ROUGE}Désolé{Couleur.RESET}, le pseudo est déjà pris.")
        # Veuillez en saisir un autre : 
        leNom = input(f"Veuillez en saisir {Couleur.MAGENTA}un autre{Couleur.RESET} : ")
    return leNom

def saisieNomPourCreation(maListe : list) -> str:
    """
    Gère la saisie du nom pour la création de compte, vérifie que le nom n'est pas déjà pris.
    """
    msgOuiNon : str
    nomSaisie : str


    # Saisissez votre pseudonyme : 
    nomSaisie = input(f"Saisissez votre {Couleur.MAGENTA}pseudonyme{Couleur.RESET} : ")

    nomSaisie = pseudoDejaPris(maListe, nomSaisie)
    
    ALaLigne(1)
    
    # Confirmation.
    # Voulez vous vraiment le nom "{nomSaisie}" ?
    # (Vous ne pourrez plus le changer après)
    #    oui/non :
    msgOuiNon = f'{Couleur.MAGENTA}Confirmation{Couleur.RESET}. \nVoulez vous vraiment le nom "{Couleur.MAGENTA}{nomSaisie}{Couleur.RESET}" ? \n({Couleur.MAGENTA}Vous ne pourrez {Couleur.GRAS}plus{Couleur.RESET}{Couleur.MAGENTA} le changer après{Couleur.RESET})\n    {Couleur.VERT}oui{Couleur.RESET}/{Couleur.ROUGE}non{Couleur.RESET} : '

    while not saisieYesOrNO(msgOuiNon) :
        ALaLigne(1)
        # Le nom "{nomSaisie}" ne vous convenait pas.
        print(f'    Le nom "{Couleur.MAGENTA}{nomSaisie}{Couleur.RESET}" ne vous convenait pas.')
        # Saisissez votre pseudonyme : 
        nomSaisie = input(f"Saisissez votre {Couleur.MAGENTA}pseudonyme{Couleur.RESET} : ")

        nomSaisie = pseudoDejaPris(maListe, nomSaisie)
        msgOuiNon = f'{Couleur.MAGENTA}Confirmation{Couleur.RESET}. \nVoulez vous vraiment le nom "{Couleur.MAGENTA}{nomSaisie}{Couleur.RESET}" ? \n({Couleur.MAGENTA}Vous ne pourrez {Couleur.GRAS}plus{Couleur.RESET}{Couleur.MAGENTA} le changer après{Couleur.RESET})\n    {Couleur.VERT}oui{Couleur.RESET}/{Couleur.ROUGE}non{Couleur.RESET} : '
    
    ALaLigne(2)

    return nomSaisie

def saisieMdpPourCreation() -> str:
    """
    Gère la saisie du mot de passe pour la création de compte.
    """
    mdpChoisi : str

    # Choisissez votre mot de passe : 
    mdpChoisi = input(f"{Couleur.MAGENTA}Choisissez {Couleur.RESET}votre {Couleur.MAGENTA}{Couleur.GRAS}mot de passe {Couleur.RESET}: ")
    ALaLigne(1)

    while not verifCreationMotDePasse(mdpChoisi):
        ALaLigne(1)
        # Erreur de confirmation de mot de passe.
        print(f"    {Couleur.ROUGE}Erreur{Couleur.RESET} de confirmation de{Couleur.MAGENTA} mot de passe{Couleur.RESET}.")
        # --> Les deux mots de passe saisie ne sont pas les mêmes.
        print(f"--> Les {Couleur.MAGENTA}deux mots de passe{Couleur.RESET} saisie {Couleur.MAGENTA}{Couleur.GRAS}ne sont pas les mêmes{Couleur.RESET}.")

        ALaLigne(1)

        # Retour au choix du mot de passe.
        print(f"{Couleur.MAGENTA}{Couleur.GRAS}Retour au choix{Couleur.RESET} du {Couleur.MAGENTA}mot de passe{Couleur.RESET}.")
        ALaLigne(2)
        # Veuillez choisir votre mot de passe : 
        mdpChoisi = input(f"Veuillez {Couleur.MAGENTA}{Couleur.GRAS}choisir{Couleur.RESET} votre {Couleur.MAGENTA}mot de passe{Couleur.RESET} : ")
    
    return mdpChoisi


def creerJoueur(maListe : list | None = None) -> tuple[str, bool]:
    """
    Gère la logique de création de compte avec mot de passe.
    
    Parameters:
        maListe (list | None, optional): la liste de données du fichier binaire. Si None alors on charge la liste nous meme. Defaults to  None.
    
    Returns:
        monNom, bool: le nom du joueur et le statut de connexion (True car quand on crée un compte on est connecté automatiquement à celui ci).
    """
    monNom : str
    monMdpChoisi : str
    nouveau : ScoreJoueur
    
    if maListe is None:
        maListe = chargerFichierBin(NOM_FICHIER)

    # Création d'un nouveau compte.
    print(f"    {Couleur.MAGENTA}{Couleur.GRAS}Création d'un nouveau compte.{Couleur.RESET}")

    # Demande la saisie du nom pour créer le compte
    monNom = saisieNomPourCreation(maListe)

    # Demande la saisie du mot de passe pour créer le compte
    monMdpChoisi = saisieMdpPourCreation()
    

    # Créer l'instance du nouveau joueur
    nouveau = creerInstanceJoueur(monNom, monMdpChoisi)
    
    # Ajoute le nouveau joueur à la liste et sauvegarde dans le fichier
    maListe.append(nouveau)
    sauvegarderFichierBin(NOM_FICHIER, maListe)

    ALaLigne(2)

    # Compte créé avec succès !
    print(f"{Couleur.BLEU_VIF}    Compte créé avec succès !{Couleur.RESET}")

    ALaLigne(2)

    # Press Enter to continue.
    pressEnterToContinue()

    clearConsole()
    
    return monNom, True


def enregistrerFinDePartie(nomJoueur: str, scorePartie: int, difficulte: str) -> None:
    """
    Met à jour le score total et les records selon la difficulté à la fin d'une partie.
    Sauvegarde automatiquement les modifications dans le fichier.
    
    Entrée : nomJoueur : le nom du joueur (str).
             scorePartie : le score obtenu lors de la partie (int).
             difficulte : la difficulté de la partie ("facile", "normale", "difficile").
    Sortie : Aucune (None).
    """
    listeGlobale : list
    joueur : ScoreJoueur | None
    
    listeGlobale = chargerFichierBin(NOM_FICHIER)
    joueur = trouverNomJoueur(listeGlobale, nomJoueur)
    
    if joueur is None:
        # Erreur : Joueur introuvable.
        afficherErreur("Erreur : Joueur introuvable.")

    else:
        # mise à jour du total global
        joueur.scoreTotal = joueur.scoreTotal + scorePartie
        ALaLigne(1)
        # Bravo ! {scorePartie} points sont ajoutés à votre total global.
        print(f"   Bravo ! {Couleur.JAUNE_VIF}{scorePartie}{Couleur.RESET} points sont ajoutés à votre total global.")

        # mise à jour des records
        
        if difficulte == "facile":
            if scorePartie > joueur.scoreMaxFacile:
                ALaLigne(1)
                # ! Nouveau Record Facile !
                print(f"   ! {Couleur.MAGENTA}{Couleur.GRAS}Nouveau Record Facile{Couleur.RESET} !")
                # Ancien score : {joueur.scoreMaxFacile}
                print(f"   Ancien score : {Couleur.JAUNE}{joueur.scoreMaxFacile}{Couleur.RESET}")
                joueur.scoreMaxFacile = scorePartie
                

        elif difficulte == "normale":
            if scorePartie > joueur.scoreMaxNormale:
                ALaLigne(1)
                # ! Nouveau Record Normale !
                print(f"   ! {Couleur.MAGENTA}{Couleur.GRAS}Nouveau Record Normale{Couleur.RESET} !")
                # Ancien score : {joueur.scoreMaxNormale}
                print(f"   Ancien score : {Couleur.JAUNE}{joueur.scoreMaxNormale}{Couleur.RESET}")
                joueur.scoreMaxNormale = scorePartie
                

        elif difficulte == "difficile":
            if scorePartie > joueur.scoreMaxDifficile:
                ALaLigne(1)
                # ! Nouveau Record Difficile !
                print(f"   ! {Couleur.MAGENTA}{Couleur.GRAS}Nouveau Record Difficile{Couleur.RESET} !")
                # Ancien score : {joueur.scoreMaxDifficile}
                print(f"   Ancien score : {Couleur.JAUNE}{joueur.scoreMaxDifficile}{Couleur.RESET}")
                joueur.scoreMaxDifficile = scorePartie
                
        
        else:
            # Erreur, cette difficulté n'existe pas
            afficherErreur("Erreur, cette difficulté n'existe pas")

        sauvegarderFichierBin(NOM_FICHIER, listeGlobale)

def calculerScore(temps : float, nbEssaies : int, maDifficulte : str | None) -> int | None:
    """
    Fonction calculant le score de la partie.

    Entrée : temps : float, le temps que l'utilisateur prend pour trouver le mot.
             nbEssaies : le nombre d'essaies que le joueur a pris pour trouver le mot, doit être entre 1 et 6.
             maDifficulte : la difficulte
    Sortie : entier : le score, None si temps négatif.
    """
    result : int | None
    multiplicateur : float

    result = None

    match maDifficulte :
        case "facile":
            multiplicateur = 0.5
        case "normale":
            multiplicateur = 1.75
        case "difficile":
            multiplicateur = 3
        case None:
            multiplicateur = 0
        case _:
            # Erreur cette difficulté n'existe pas. (dans calculerScore)
            afficherErreur("Erreur cette difficulté n'existe pas. (dans calculerScore)")
            multiplicateur = 0
    
    if multiplicateur != 0:
        match int(temps):
            case 0:
                result = int(-(2) * -(1000 + (1 / nbEssaies)*1000) * multiplicateur)

            case int(temps) if int(temps) > 0:
                result = int(-(2 / (temps / 100)) * -(1000 + (1 / nbEssaies)*1000) * multiplicateur)

            case _:
                # Erreur, un temps négatif n'est pas possible !
                afficherErreur("Erreur, un temps négatif n'est pas possible !")
                
        
    return result


def afficherScoreJoueur(nomJoueur : str, cheminFichierScore : str) -> None:
    """
    Affiche les différents score du joueur mais pas le mot de passe et stylisé.
    
    
    
    Parameters:
        nomJoueur (str): nom du joueur dont on va afficher le score
        cheminFichierScore (str): le chemin du fichier score
    
    Returns:
        rien
    """
    infos : list
    total : int
    fac : int
    norm : int
    diff : int
    txt_total : str
    txt_detail : str
    largeur : int
    barre : str

    # 1. Récupération des données
    infos = donneLigneFichierBin(nomJoueur, cheminFichierScore)
    
    # On éclate la liste dans des variables claires
    total = infos[2]
    fac = infos[3]
    norm = infos[4]
    diff = infos[5]

    # 2. Préparation des lignes "texte seul" pour mesurer la taille nécessaire
    txt_total = f" Total : {total} pts "
    txt_detail = f" Facile : {fac}  Normal : {norm}  Difficile : {diff} "

    # 3. Calcul de la largeur (Le max entre le nom, le total et les détails)
    largeur = max(len(nomJoueur) + 3, len(txt_total), len(txt_detail))
    barre = "─" * largeur

    # 4. Affichage
    # Haut avec le nom
    print(f"{Couleur.BLEU}╭─{Couleur.JAUNE_VIF}{nomJoueur}{Couleur.BLEU}{'─' * (largeur - len(nomJoueur) - 1)}╮{Couleur.RESET}")

    # Ligne Total
    # On ajoute juste les espaces qu'il manque par rapport à la largeur totale
    print(f"{Couleur.BLEU}│{Couleur.RESET} Total : {Couleur.CYAN_VIF}{total}{Couleur.RESET} pts {' ' * (largeur - len(txt_total))}{Couleur.BLEU}│{Couleur.RESET}")

    # Séparateur
    print(f"{Couleur.BLEU}├{barre}┤{Couleur.RESET}")

    # Ligne Détails
    print(f"{Couleur.BLEU}│{Couleur.RESET} {Couleur.VERT}Facile : {fac}  {Couleur.BLEU}Normal : {norm}  {Couleur.ROUGE}Difficile : {diff}{Couleur.RESET} {' ' * (largeur - len(txt_detail))}{Couleur.BLEU}│{Couleur.RESET}")

    # Bas
    print(f"{Couleur.BLEU}╰{barre}╯{Couleur.RESET}")

def afficherLigneClassement(rang: int, nom: str, total: int, bestFacile: int, bestNormale: int, bestDifficile: int) -> None:
    """
    Affiche une ligne du classement en fonction de son rang et avec ces points et records.
    """
    # Couleurs du rang : Or pour 1er, Argent pour 2eme, Bronze pour 3eme
    couleurRang : str
    prefixeScore : str
    
    if rang == 1: 
        couleurRang = Couleur.JAUNE_VIF # Or
        prefixeScore = "🏆 " # 3 caractères visuels

    elif rang == 2: 
        couleurRang = Couleur.CYAN      # Argent
        prefixeScore = "🏆 "

    elif rang == 3: 
        couleurRang = Couleur.ROUGE     # Bronze
        prefixeScore = "🏆 "

    else:
        couleurRang = ""                # Pas de couleur
        prefixeScore = "   "            # 3 espaces

    # Affichage sur une ligne compacte
    # >3 pour le rang, <15 pour le nom
    # Pour les scores : On calcule l'espace pour que "Label:" + "Score" + " pts" remplisse la colonne.
    # Ex Facile (22) : "Facile:"(7) + Score(11) + " pts"(4) = 22
    # Ex Normale (23) : "Normale:"(8) + Score(11) + " pts"(4) = 23
    # Ex Difficile (25) : "Difficile:"(10) + Score(11) + " pts"(4) = 25
    print(f"{couleurRang}{rang:>3}{Couleur.RESET}. {Couleur.GRAS}{nom:<15}{Couleur.RESET} │ {prefixeScore}{Couleur.CYAN_VIF}{total:>15} pts{Couleur.RESET} │ {Couleur.VERT}Facile:{bestFacile:>11} pts{Couleur.RESET} │ {Couleur.BLEU}Normale:{bestNormale:>11} pts{Couleur.RESET} │ {Couleur.ROUGE}Difficile:{bestDifficile:>11} pts{Couleur.RESET}")

def afficherBandeau() -> None:
    """
    Affiche le bandeau du classement des joueurs avec les en-têtes des colonnes.
    """
    largeurColonne1 : int
    largeurColonne2 : int
    largeurColonne3 : int
    largeurColonne4 : int
    largeurColonne5 : int
    largeurTotale : int

    # DEFINITION DES LARGEURS EXACTES
    largeurColonne1 = 20
    largeurColonne2 = 22 # Prefixe(3) + Score(15) + " pts"(4) = 22
    largeurColonne3 = 22 # "Facile:"(7) + Score(11) + " pts"(4) = 22
    largeurColonne4 = 23 # "Normale:"(8) + Score(11) + " pts"(4) = 23
    largeurColonne5 = 25 # "Difficile:"(10) + Score(11) + " pts"(4) = 25

    largeurTotale = largeurColonne1 + largeurColonne2 + largeurColonne3 + largeurColonne4 + largeurColonne5 + (4 * 3)

    # 1. Grand Titre
    print(Couleur.CYAN + "═" * largeurTotale + Couleur.RESET)
    print(f"{Couleur.GRAS}{'CLASSEMENT DES JOUEURS':^{largeurTotale}}{Couleur.RESET}")
    print(Couleur.CYAN + "═" * largeurTotale + Couleur.RESET)
    
    # 2. En-têtes des colonnes
    print(f"{Couleur.GRAS}{'RANG JOUEUR':^{largeurColonne1}}{Couleur.RESET} │ {Couleur.GRAS}{'TOTAL':^{largeurColonne2}}{Couleur.RESET} │ {Couleur.GRAS}{'RECORD FACILE':^{largeurColonne3}}{Couleur.RESET} │ {Couleur.GRAS}{'RECORD NORMALE':^{largeurColonne4}}{Couleur.RESET} │ {Couleur.GRAS}{'RECORD DIFFICILE':^{largeurColonne5}}{Couleur.RESET}")

    # 3. Trait de séparation
    print(f"{'─'*largeurColonne1}─┼─{'─'*largeurColonne2}─┼─{'─'*largeurColonne3}─┼─{'─'*largeurColonne4}─┼─{'─'*largeurColonne5}")
    
def afficherClassement(cheminFichierScore : str, nombreLigne : int, trie : str) -> None:
    """
    Affiche les différents score des joueurs mais pas les mots de passe.
    
    
    
    Parameters:
        cheminFichierScore (str): le chemin du fichier score
        nombreLigne (int): nombre de ligne à afficher
        trie (str): précondition("t", "f", "n", "d")
    
    Returns:
        rien
    """
    dataFolder : list[list]
    dataTriee : list[list]
    iterateur : int

    dataFolder = donneToutFichierBin(cheminFichierScore)
    dataTriee = trieDonnee(dataFolder, trie)

    iterateur = 0
    afficherBandeau()
    while iterateur < len(dataTriee) and iterateur < nombreLigne:
        afficherLigneClassement(iterateur + 1, dataTriee[iterateur][0], dataTriee[iterateur][2], dataTriee[iterateur][3], dataTriee[iterateur][4], dataTriee[iterateur][5])
        iterateur += 1

def menuConnexionEtCreation() -> str | None:
    """
    Gère le menu de connexion et de création de compte.
    Returns:
        nomUser (str | None): le nom de l'utilisateur connecté ou créé, None si échec.
    """
    monChoix : str
    nomUser : str | None
    conditionArretCompte : bool

    nomUser = None
    conditionArretCompte = False

    while not conditionArretCompte:
        conditionArretCompte = True

        ALaLigne(2)
        # --- Connexion & Création de compte ---
        print(f"{Couleur.ROUGE_VIF}--- Connexion & Création de compte ---{Couleur.RESET}")

        ALaLigne(2)

        # Entrez 1 pour se connecter.
        print(f"Entrez {Couleur.ROUGE_VIF}1{Couleur.RESET} pour {Couleur.MAGENTA}se {Couleur.GRAS}connecter{Couleur.RESET}.")

        # Entrez 2 pour créer un compte.
        print(f"Entrez {Couleur.ROUGE_VIF}2{Couleur.RESET} pour {Couleur.MAGENTA}{Couleur.GRAS}créer {Couleur.RESET}{Couleur.MAGENTA}un {Couleur.GRAS}compte{Couleur.RESET}.")

        # Entrez 3 pour faire retour.
        print(f"Entrez {Couleur.ROUGE_VIF}3{Couleur.RESET} pour {Couleur.MAGENTA}faire {Couleur.GRAS}retour{Couleur.RESET}.")

        ALaLigne(1)
        # Votre choix : 
        monChoix = input("Votre choix : ")
        ALaLigne(1)

        match monChoix:
            case "1": # se connecter
                nomUser, _ = connexionJoueur() 
            
            case "2": # créer un compte
                nomUser, _ = creerJoueur()

            case "3": # Retour
                # Retour.
                print(f"{Couleur.JAUNE}Retour.{Couleur.RESET}")
                pressEnterToContinue()
                clearConsole()
                ALaLigne(3)

            case _:
                conditionArretCompte = False
                # Erreur de saisie, veuillez saisir un choix entre 1 et 3.
                print(f"{Couleur.ROUGE_VIF}Erreur de saisie{Couleur.RESET}, veuillez saisir un choix entre {Couleur.ROUGE_VIF}1{Couleur.RESET} et {Couleur.ROUGE_VIF}3{Couleur.RESET}.")
                ALaLigne(1)

    return nomUser



def rajoutPointsVictoire(maDifficulte : str | None, monScore : int | None, nom : str | None) -> None:
    """
    Fonction gérant le rajout du score ou non lors d'une victoire à une personne
    
    
    
    Parameters:
        maDifficulte (str | None): la difficulte (facile, normale, difficile, None).
        monScore (int | None): Score à ajouter si c'est une partie "classée".
        nom (str | None): le nom de l'utilisateur auquel on va peut etre rajouter les points.
    
    Returns:
        rien
    """
    # Si c'est une partie "classé" (sinon on ne fait rien)
    if maDifficulte is not None:
        print(f"Vous avez fait {Couleur.JAUNE_VIF}{monScore}{Couleur.RESET} points !")

        if monScore is not None :
            if nom is not None:
                # Si la personne est déjà connecté on ajoute directement.
                enregistrerFinDePartie(nom, monScore, maDifficulte)
                print(f"{Couleur.JAUNE_VIF}{monScore}{Couleur.RESET} points ont été ajouté au score de {Couleur.CYAN_VIF}{nom}{Couleur.RESET}.")
            else:
                # La personne n'est pas déjà connecté donc on lui demande s'il veut.
                ALaLigne(1)
                if saisieYesOrNO(f"Voulez-vous vous {Couleur.MAGENTA}connecter{Couleur.RESET} ou {Couleur.MAGENTA}créer un compte{Couleur.RESET} pour enregistrer votre score ? ({Couleur.VERT}oui{Couleur.RESET}/{Couleur.ROUGE}non{Couleur.RESET}) : "):
                    nom = menuConnexionEtCreation()
                    if nom is not None:
                        enregistrerFinDePartie(nom, monScore, maDifficulte)
                        print(f"{Couleur.JAUNE_VIF}{monScore}{Couleur.RESET} points ont été ajouté au score de {Couleur.CYAN_VIF}{nom}{Couleur.RESET}.")
                    else:
                        print("Les points n'ont pas été attribué.")

            if nom is not None:
                ALaLigne(1)
                if saisieYesOrNO(f"Voulez vous consultez vos score {Couleur.CYAN_VIF}{nom}{Couleur.RESET} ? ({Couleur.VERT}oui{Couleur.RESET}/{Couleur.ROUGE}non{Couleur.RESET}) : "):
                    afficherScoreJoueur(nom, "scores.bin")
        else:
            print(f"{Couleur.ROUGE_VIF}Erreur{Couleur.RESET}, score non conforme.")
