# IMPORTS
import os
import pickle
from typing import Any, BinaryIO, TextIO, TypeVar

genericClasse = TypeVar('genericClasse')
# genericCLasse est maintenant un type afin de typé une classe quand on ne sait pas qu'elle classe est en entrée ou sortie

def saisieYesOrNO(message : str) -> bool:
    """
    Fontion demandant oui ou non à l'utilisateur, renvoie True si il a tapé oui OU Oui OU OUI OU yes OU Yes OU y OU Y

    Entrée : message affiché à la demande du oui ou non
    Sortie : booléen enAccord
    """
    enAccord : bool
    aRepondu : bool
    reponse : str
    listReponseVrai : list[str]
    listReponseFaux : list[str]

    enAccord = False
    listReponseVrai = ["oui", "Oui", "OUI", "yes", "Yes", "y", "Y"]
    listReponseFaux = ["non", "Non", "NON", "no", "No", "n", "N"]
    aRepondu = False

    reponse = input(message)
    while not aRepondu :

        if reponse in listReponseVrai :
            enAccord = True
            aRepondu = True

        elif reponse in listReponseFaux :
            enAccord = False
            aRepondu = True

        else:
            print(f"Saisie incorrect, choix accepté : \n {listReponseVrai} \n {listReponseFaux}")
            reponse = input(message)
    
    return enAccord


def compterNombreOccurences(monMot: str, onlyThisChar: list[str] | None = None) -> list[list[str | int]]:
    """
    Fonction générant une liste de listes [caractere, nbOccurences].
    Exemple de retour : [['A', 2], ['B', 1]]
    Entrée : monMot : le mot dans lequel on compte les occurences
             onlyThisChar : liste de caractere à compter uniquement (optionnel)
    Sortie : liste de listes [caractere, nbOccurences]
    """
    listeOccurences: list[list[str | int]]
    compteur: int
    listeCaractereDejaTraites: list[str]
    caractereACompter : str
    caractereDansMot : str
    caractere : str
    caractereBis : str

    
    listeOccurences = []
    

    if onlyThisChar is not None:
        for caractereACompter in onlyThisChar:
            compteur = 0
            for caractereDansMot in monMot:
                if caractereDansMot == caractereACompter:
                    compteur += 1

            listeOccurences.append([caractereACompter, compteur])

    else:
        listeCaractereDejaTraites = []
        for caractere in monMot:
            if caractere not in listeCaractereDejaTraites:
                compteur = 0
                for caractereBis in monMot:
                    if caractere == caractereBis:
                        compteur += 1

                listeCaractereDejaTraites.append(caractere)
                listeOccurences.append([caractere, compteur])

    return listeOccurences

def enleverOccurence(listeOccurences : list[list[str | int]], lettre : str) -> list[list[str | int]]:
    """
    Cherche la lettre et fait -1 sur son occurence
    Entrée : listeOccurences : liste des listes [lettre, occurence]
             lettre : la lettre à diminuer
    Sortie : la liste des listes modifiée
    """
    listeLettAndOcc : list[str | int]

    for listeLettAndOcc in listeOccurences:
        if listeLettAndOcc[0] == lettre:
            listeLettAndOcc[1] -= 1 # type: ignore

    return listeOccurences

def ajouterOccurence(listeOccurences : list[list[str | int]], lettre : str) -> list[list[str | int]]:
    """
    Cherche la lettre et fait +1 sur son occurence
    Entrée : listeOccurences : liste des listes [lettre, occurence]
             lettre : la lettre à augmenter
    Sortie : la liste des listes modifiée"""
    listeLettAndOcc : list[str | int]

    for listeLettAndOcc in listeOccurences:
        if listeLettAndOcc[0] == lettre:
            listeLettAndOcc[1] += 1 # type: ignore

    return listeOccurences

def verifierStockDispo(listeOccurences: list[list[str | int]], lettre: str) -> bool:
    """
    Renvoie Vrai si la lettre existe et qu'il en reste au moins 1
    Entrée : listeOccurences : liste des listes [lettre, occurence]
             lettre : la lettre à vérifier
    Sortie : booléen stockDispo"""
    stockDispo : bool
    listeLettAndOcc : list[str | int]

    stockDispo = False

    for listeLettAndOcc in listeOccurences:
        if listeLettAndOcc[0] == lettre and listeLettAndOcc[1] > 0: # type: ignore
            stockDispo = True

    return stockDispo


#### Fichier
def nombreLigneFichier(nomFichier : str) -> int:
    """
    Compte le nombre de ligne dans un fichier et le retourne.
    
    
    Parameters:
        nomFichier (str): Le nom du fichier dont vous voulez savoir le nombre de ligne.
    
    Returns:
        entier: le nombre de ligne du fichier dont on dit le nom en entrée.
    """
    f : TextIO
    nombreLigne : int
    ligne : str

    f = open(nomFichier, 'r')
    nombreLigne = 0
    for ligne in f:
            nombreLigne += 1
    f.close()
    return nombreLigne


#### FichierBIN ####

def chargerFichierBin(cheminFichier : str) -> list:
    """
    Fonction générique qui lit n'importe quel fichier binaire et retourne son contenu (une liste).
    
    Entrée : cheminFichier : le chemin ou nom du fichier à lire (str).
    Sortie : Une liste (list) contenant les objets stockés.
             Renvoie une liste vide [] si le fichier n'existe pas ou est corrompu.
    """
    contenu : list
    f : BinaryIO

    if not os.path.exists(cheminFichier):
        return []
    
    try:
        with open(cheminFichier, "rb") as f:
            contenu = pickle.load(f)
            return contenu
    except (EOFError, pickle.UnpicklingError):
        return []

def sauvegarderFichierBin(cheminFichier : str, donnees : list) -> None:
    """
    Fonction générique qui sauvegarde n'importe quelle liste dans un fichier binaire.
    
    Entrée : cheminFichier : le chemin ou nom du fichier où écrire (str).
             donnees : la liste des objets à sauvegarder (list).
    Sortie : Aucune (None).
    """
    f : BinaryIO
    with open(cheminFichier, "wb") as f:
        pickle.dump(donnees, f)

def rajouterElementFichierBin(cheminFichier : str, elementComparatif : str, listeDonnees : list, modifierSiDedans : bool | None = None) -> None:
    """
    Rajoute une ligne dans un fichier binaire si l'élement comparatif n'est pas dedans

    Entrée : cheminFichier doit reférencer un fichier qui a des lignes que d'un seul type de données.
             elementComparatif : l'élement d'une classe avec laquelle on va comparer si l'élement est dans la liste globale en premier élement
             listeDonnes : liste d'objet à rajouter
             modifierSiDedans booléen ou None, booléen oui pour qu'on modifie les valeurs si c'est dedans ou si on fait rien, 
                              si None demande à l'utilisateur de choisir
    Sortie : le fichier binaire est modifié (ou non)
    """
    objet : object | None
    iterateur : int
    listeAttributs : list[str]
    listeGlobale : list
    nouvelObjet : object
    valeursAMettre : list[Any]

    # listeDonnees arrive sous la forme [Objet]

    listeGlobale = chargerFichierBin(cheminFichier)

    objet = trouverElementFichierBin(listeGlobale, elementComparatif)

    # Si l'elementComparatif est déjà présent dans le fichier
    if objet is not None:
        ##### modif la ligne avec les donnees qu'on veut rajouter #####

        # si le modifierSiDedans est None alors on demande sinon on demande pas à l'utilisateur car c'est le développeur qui a choisi en amont
        if modifierSiDedans is None:
            modifierSiDedans = saisieYesOrNO("L'élement est déjà présent dans le fichier, voulez vous le modifier avec vos valeurs saisies ? " \
            "\n(si non : ne rien faire) : ")

        if modifierSiDedans:
            listeAttributs = list(objet.__dict__.keys())
            
            # On récupère l'objet qui est dans la liste [Objet]
            nouvelObjet = listeDonnees[0]
            # On transforme cet objet en liste de valeurs
            valeursAMettre = list(nouvelObjet.__dict__.values())

            for iterateur in range(len(listeAttributs)):
                
                # set l'attribut "listeAttributs[iterateur]" d'"objet" à "listeDonnees[iterateur]"
                setattr(objet, listeAttributs[iterateur], valeursAMettre[iterateur])
    else:
        # rajouter la ligne de données
        listeGlobale = listeGlobale + listeDonnees

    sauvegarderFichierBin(cheminFichier, listeGlobale)


def trouverElementFichierBin(listeDeType: list[genericClasse], monElementComparatif: str) -> None | genericClasse:
    """
    Parcourt la liste pour trouver l'objet de nom monElementComparatif correspondant au premier attribut.
    
    Entrée : listeDeType : une liste de type de fichier
             monElementComparatif : le nom (str) que l'on cherche.
    Sortie : L'objet si trouvé, sinon None.
    """
    objet : genericClasse
    listeAttributs : list[str]

    for objet in listeDeType:
        listeAttributs = list(objet.__dict__.keys())
        if getattr(objet, listeAttributs[0]) == monElementComparatif:
            return objet
    return None


def concatenerClasseEnListe(monObjet : object) -> list[Any]:
    """
    Retourne une liste des valeurs de l'objet de la classe en entrée.
    
    
    
    Parameters:
        monObjet (object): un objet
    
    Returns:
        list: une liste des valeurs de l'objet en entrée
    """
    return list(monObjet.__dict__.values())

def donneLigneFichierBin(monElementComparatif: str, cheminDuFichier: str) -> list:
    """
    Parcourt la liste pour trouver l'objet de nom monElementComparatif correspondant au premier attribut, puis retourne la ligne en liste.
    
    Entrée : monElementComparatif : le nom (str) que l'on cherche.
             cheminDuFichier précondition : référence un fichier binaire avec qu'un seule type de structure à l'intérieur (celle de maClasse)
    Sortie : la ligne en question en liste.
    """
    ligne : list
    listeDeType : list
    objet : object
    trouve : bool
    i : int
    nomAttribut : str

    i = 0
    trouve = False
    ligne = []
    listeDeType = chargerFichierBin(cheminDuFichier)

    while i < len(listeDeType) and not trouve:
        objet = listeDeType[i]
        
        # On récupère le nom du premier attribut
        nomAttribut = list(objet.__dict__.keys())[0]

        if str(getattr(objet, nomAttribut)) == str(monElementComparatif):
            ligne = concatenerClasseEnListe(objet)
            trouve = True
        
        i += 1
    
    return ligne

def donneToutFichierBin(cheminFichierBin : str) -> list[list]:
    """
    Donne tout le contenu du fichier binaire sous forme d'une liste de listes de classe converti en liste.
    Entrée : cheminFichierBin : le chemin d'un fichier binaire (précondition : le fichier binaire contient des objets de la même classe, un objet sur chaque ligne).
    Sortie : liste de listes de classe converti en liste.
    """
    # Déclaration des types locaux
    listeFichier : list[list]
    listeGeneral: list
    classe: object

    listeFichier = []

    if not os.path.exists(cheminFichierBin):
        print(f"Erreur : Le fichier {cheminFichierBin} est introuvable.")
    else:
        listeGeneral = chargerFichierBin(cheminFichierBin)

        if listeGeneral == []:
            print("Le fichier est vide ou n'a pas pu être lu.")
        else:
            for classe in listeGeneral:
                listeFichier.append(concatenerClasseEnListe(classe))
    
    return listeFichier

def trieDonnee(donnees : list[list], trie : str) -> list[list]:
    """
    Fonction triant les données en fonction des points totaux, meilleure facile ou normale ou difficile.
    Si égalité dans une données comme "facile" trie par rapport au total entre les deux.


    Parameters:
        donnnes (list[list]): lisTe de listes de données. exemple : [["toto", "mdp", 50000, 4000, 800, 0], ["titi", "mdp", 60000, 5000, 800, 100]]
        trie (str): précondition("t", "f", "n", "d")
    Returns:
        list[list] : la liste en entrée trié en fonction du paramètre trie
    """
    indexColonneTrie : int
    
    if trie == "t":
        indexColonneTrie = 2

    elif trie == "f":
        indexColonneTrie = 3

    elif trie == "n":
        indexColonneTrie = 4

    elif trie == "d":
        indexColonneTrie = 5
    else:
        print("Erreur. Ce type de trie n'existe pas. Default to trie par total.")
        indexColonneTrie = 2
    
    def obtenirLeScore(ligneJoueur: list) -> tuple[int, int]:
        """
        Renvoie un tuple (scoreChoisi, scoreTotal) qui gére les égalités.
        """
        scorePrincipal : int
        scoreTotal : int

        scorePrincipal = ligneJoueur[indexColonneTrie]
        scoreTotal = ligneJoueur[2]
        
        # scoreTotal est utilisé en deuxieme condition si égalité
        return (scorePrincipal, scoreTotal)
    
    donnees.sort(key=obtenirLeScore, reverse=True)

    return donnees

def afficherFichierBin(cheminDuFichier: str) -> None:
    """
    Affiche tout le contenu du fichier binaire.
    Entrée : cheminDuFichier : le chemin d'un fichier binaire (précondition : le fichier binaire contient des objets de la même classe, un objet sur chaque ligne).
    Sortie : Rien.
    """
    # Déclaration des types locaux
    listeGeneral : list
    classe : object

    if not os.path.exists(cheminDuFichier):
        print(f"Erreur : Le fichier {cheminDuFichier} est introuvable.")
    else:
        listeGeneral = chargerFichierBin(cheminDuFichier)

        if listeGeneral == []:
            print("Le fichier est vide ou n'a pas pu être lu.")
        else:
            for classe in listeGeneral:
                print(concatenerClasseEnListe(classe))


def afficherLigneFichierBin(monElementComparatif: str, cheminDuFichier: str) -> None:
    """
    Parcourt la liste pour trouver l'objet de nom monElementComparatif correspondant au premier attribut, puis affiche la ligne.
    
    Entrée : monElementComparatif : le nom (str) que l'on cherche.
             cheminDuFichier précondition : référence un fichier binaire avec qu'un seule type de structure à l'intérieur (celle de maClasse)
    Sortie : Rien.
    """
    print(str(donneLigneFichierBin(monElementComparatif, cheminDuFichier)))

def supprimerLigneFichierBinaire(cheminFichier: str, identifiant: str) -> None:
    """
    Supprime une ligne du fichier binaire correspondant à l'identifiant donné (ex: le nom du joueur).
    
    Paramètres:
        cheminFichier (str): Le chemin du fichier binaire.
        identifiant (str): La valeur du premier attribut de l'objet à supprimer (ex: "Toto").
    
    Retourne:
        None
    """
    listeGlobale : list
    objetASupprimer : object | None

    
    # 1. On charge toute la liste
    listeGlobale = chargerFichierBin(cheminFichier)
    
    # 2. On cherche l'objet dedans (on réutilise ta fonction existante !)
    objetASupprimer = trouverElementFichierBin(listeGlobale, identifiant)
    
    if objetASupprimer is not None:
        # 3. Si trouvé, on le retire de la liste
        listeGlobale.remove(objetASupprimer)
        
        # 4. On sauvegarde la liste modifiée
        sauvegarderFichierBin(cheminFichier, listeGlobale)
        print(f"Ligne avec identifiant '{identifiant}' supprimée du fichier '{cheminFichier}'.")
    else:
        print(f"Aucune ligne avec identifiant '{identifiant}' trouvée dans le fichier '{cheminFichier}'.")