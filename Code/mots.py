# IMPORTS
from outils import nombreLigneFichier
from random import randint
from typing import TextIO
###############################################################################################
#   FICHIER POUR LES FONCTIONS EN RAPPORT AVEC LE DICO : RECHERCHE, MOTALEATOIRE DEDANS ETC   #
###############################################################################################

def verifDicoExiste(monNomDico : str = 'dictionnaire.txt') -> bool:
    """
    Fonction verifiant si le dictionnaire fourni existe.

    Entrée : le nom d'un fichier dictionnaire.
    Sortie : True si le dictionnaire existe, False sinon.
    """
    f : TextIO
    try:
        f = open(monNomDico)
        f.close()
        return True
    except FileNotFoundError:
        return False

def motRandomDico(monNomDico : str = 'dictionnaire.txt') -> str:
    """
    Fonction renvoyant un mot aléatoire dans le dico
    Entrée : monNomDico : chemin du dictionnaire.
    Sortie : chaine de caractere, c'est un mot dans le dictionnaire.
    """
    motRandom : str
    entierRandom : int
    compteur : int
    f : TextIO
    
    motRandom = ""
    entierRandom = randint(1,nombreLigneFichier(monNomDico))
    compteur = 0
    with open(monNomDico) as f:
        for ligne in f:
            compteur += 1
            if compteur == entierRandom:
                motRandom = ligne

    return motRandom


def motRandomDansListe(listeMot : list[str]) -> str:
    """
    Fonction renvoyant un mot aléatoire dans une liste de mot.

    Entrée : listeMot : liste de mots.
    Sortie : chaine de caractere, c'est un mot dans la liste, si la liste est vide, renvoie une chaine vide.
    """
    mot : str
    if listeMot == []:
        mot = ""
    else:
        mot = listeMot[randint(0, len(listeMot) - 1)]
    return mot

def donneListeMotNCaracteres(nbLettres : int, monNomDico : str = "dictionnaire.txt") -> list[str]:
    """
    Renvoie une liste des mots présents dans le dictionnaire fourni de nbLettres caractere.

    Entrée : nbLettres est le nombre de lettres voulu
             monNomDico est le chemin du dictionnaire
    Sortie : liste des mots de nbLettres caractere présent dans le dictionnaire.
    """
    motsNbLettres : list[str]
    mots : list[str]
    mot : str
    fichier : TextIO
    
    with open(monNomDico, "r", encoding="utf-8") as fichier:
        mots = [ligne.strip() for ligne in fichier]
        
    motsNbLettres = [mot for mot in mots if len(mot) == nbLettres]

    return motsNbLettres

def motDansDico(mot : str, monNomDico : str = 'dictionnaire.txt') -> bool :
    """
    Fonction verifiant si un mot est dans le dictionnaire fournit.

    Entrée : le mot recherche et le nom d'un fichier dictionnaire.
    Sortie : True si le mot y est, False sinon.
    """
    f : TextIO
    ligne : str

    with open(monNomDico) as f:
        for ligne in f:
            if mot.lower() in ligne:
                return True
    return False


def aLaMemeTaille(monEssaiDeMot : str, monMotADeviner : str) -> bool:
    """
    Fonction verifiant si le mot saisi a la même taille que le mot à deviner.
    Entrée : monEssaiDeMot : mot saisi par l'utilisateur
             monMotADeviner : mot à deviner
    Sortie : True si le mot saisi a la même taille que le mot à deviner, False sinon.
    """
    return len(monEssaiDeMot) == len(monMotADeviner)

def commenceParBonneLettre(monEssaiDeMot : str, monMotADeviner : str) -> bool:
    """
    Fonction verifiant si le mot saisi commence par la même lettre que le mot à deviner.

    Entrée : monEssaiDeMot : mot saisi par l'utilisateur
             monMotADeviner : mot à deviner
    Sortie : True si le mot saisi commence par la même lettre que le mot à deviner, False sinon.
    """
    return monEssaiDeMot[0] == monMotADeviner[0]

################################################################################################################
#   FICHIER POUR LES FONCTIONS EN RAPPORT AVEC LES LETTRES DANS LES MOTS ET DETECTION SI LE MOT EST CONFORME   #
################################################################################################################

def trouverLettresCommunes(monEssaiDeMot : str, monMotADeviner : str) -> list[str]:
    """
    Fonction qui renvoie les lettres qui sont en commun dans une liste, en respectant le nombre d'occurrences.
    Entrée : monEssaiDeMot : mot saisi par l'utilisateur
             monMotADeviner : mot à deviner
    Sortie : liste des lettres en commun entre les deux mots.
    """
    maListeDeLettresEnCommun : list[str]
    lettresRestantes : list[str]
    caractereEssai : str

    maListeDeLettresEnCommun = []
    lettresRestantes = list(monMotADeviner)

    for caractereEssai in monEssaiDeMot :
        if caractereEssai in lettresRestantes :
            maListeDeLettresEnCommun.append(caractereEssai)
            lettresRestantes.remove(caractereEssai)

    return maListeDeLettresEnCommun


def trouverLettresBienPlace(monEssaiDeMot : str, monMotADeviner : str) -> list[bool]:
    """
    Fonction qui renvoie une liste de booléen pour les lettres bien placées.
    Entrée : monEssaiDeMot : mot saisi par l'utilisateur
             monMotADeviner : mot à deviner
    Sortie : liste de booléen, True si la lettre est bien placée, False sinon.
    """
    maPositionAvecBonneLettre : list[bool]
    iterateur : int

    maPositionAvecBonneLettre = []

    for iterateur in range(len(monEssaiDeMot)) :
        maPositionAvecBonneLettre.append(monEssaiDeMot[iterateur] == monMotADeviner[iterateur])
    return maPositionAvecBonneLettre



def estLeMemeMot(listeDeBool : list[bool]) -> bool :
    """
    Fonction qui renvoie True si le mot est trouvé (toutes les lettres sont bien placées), False sinon.
    
    Entrée : listeDeBool : liste de booléen, True si la lettre est bien placée, False sinon.
    Sortie : True si le mot est trouvé, False sinon.
    """
    estMemeMot : bool
    iterateur : int

    estMemeMot = True
    iterateur = 0
    while estMemeMot and iterateur <= len(listeDeBool) - 1:
        if not listeDeBool[iterateur]:
            estMemeMot = False
        iterateur += 1
    return estMemeMot
