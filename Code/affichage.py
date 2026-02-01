# IMPORTS
from os import system as osSystem, name as osName
from outils import compterNombreOccurences, enleverOccurence, verifierStockDispo

class Couleur:
    """Classe contenant les codes ANSI pour les couleurs et styles de texte dans le terminal."""
    # TYPAGE
    RESET: str
    NOIR: str
    ROUGE: str
    VERT: str
    JAUNE: str
    BLEU: str
    MAGENTA: str
    CYAN: str
    BLANC: str
    ROSE: str
    GRIS_FONCE: str
    ROUGE_VIF: str
    VERT_VIF: str
    JAUNE_VIF: str
    BLEU_VIF: str
    MAGENTA_VIF: str
    CYAN_VIF: str
    BLANC_VIF: str
    ROSE_VIF: str
    FOND_NOIR: str
    FOND_ROUGE: str
    FOND_VERT: str
    FOND_JAUNE: str
    FOND_BLEU: str
    FOND_MAGENTA: str
    FOND_CYAN: str
    FOND_BLANC: str
    FOND_ROSE: str
    FOND_GRIS: str
    FOND_ROUGE_VIF: str
    FOND_VERT_VIF: str
    FOND_JAUNE_VIF: str
    FOND_BLEU_VIF: str
    FOND_MAGENTA_VIF: str
    FOND_CYAN_VIF: str
    FOND_BLANC_VIF: str
    FOND_ROSE_VIF: str
    GRAS: str
    DIM: str
    ITALIQUE: str
    SOULIGNE: str
    INVERSE: str
    BARRE: str

    # LE RESET
    RESET = "\033[0m"

    # Couleur du texte - Couleurs standards
    NOIR = "\033[30m"
    ROUGE = "\033[31m"
    VERT = "\033[32m"
    JAUNE = "\033[33m"
    BLEU = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    BLANC = "\033[37m"
    ROSE = "\033[38;5;206m"

    # Couleur du texte - Couleurs lumineuses/vives
    GRIS_FONCE = "\033[90m"
    ROUGE_VIF = "\033[91m"
    VERT_VIF = "\033[92m"
    JAUNE_VIF = "\033[93m"
    BLEU_VIF = "\033[94m"
    MAGENTA_VIF = "\033[95m"
    CYAN_VIF = "\033[96m"
    BLANC_VIF = "\033[97m"
    ROSE_VIF = "\033[38;5;198m"

    # Couleurs standards de fonds
    FOND_NOIR = "\033[40m"
    FOND_ROUGE = "\033[41m"
    FOND_VERT = "\033[42m"
    FOND_JAUNE = "\033[43m"
    FOND_BLEU = "\033[44m"
    FOND_MAGENTA = "\033[45m"
    FOND_CYAN = "\033[46m"
    FOND_BLANC = "\033[47m"
    FOND_ROSE = "\033[48;5;206m"

    # Couleurs vif de fonds
    FOND_GRIS = "\033[100m"
    FOND_ROUGE_VIF = "\033[101m"
    FOND_VERT_VIF = "\033[102m"
    FOND_JAUNE_VIF = "\033[103m"
    FOND_BLEU_VIF = "\033[104m"
    FOND_MAGENTA_VIF = "\033[105m"
    FOND_CYAN_VIF = "\033[106m"
    FOND_BLANC_VIF = "\033[107m"
    FOND_ROSE_VIF = "\033[48;5;198m"

    #    STYLE DE TEXTE
    GRAS = "\033[1m"
    DIM = "\033[2m"       # Texte moins visible
    ITALIQUE = "\033[3m"  # Ne fonctionne pas sur tous les terminaux
    SOULIGNE = "\033[4m"
    INVERSE = "\033[7m"   # Inverse fond et texte
    BARRE = "\033[9m"     # Texte barré

def ALaLigne(monNombreDeFois : int) -> None:
    """
    Fonction qui fait des sauts de ligne.
    Entrée : monNombreDeFois : nombre de sauts de ligne à effectuer
    Sortie : None
    """
    i : int

    for i in range(monNombreDeFois):
        print()

def pressEnterToContinue() -> None:
    """
    Fonction qui fait qu'on doit appuyer sur entrée pour continuer
    """
    input(f"{Couleur.BLEU_VIF}Press{Couleur.CYAN_VIF} Enter{Couleur.BLEU_VIF} to continue.{Couleur.RESET}")

def afficherErreur(message : str) -> None:
    """
    Pour afficher des erreurs en couleur (erreur coté dev plutot pas coté utilisateurs)
    Affiche un message d'erreur en rouge sur fond jaune vif.
    Entrée :
        message : str : Le message d'erreur à afficher.
    Sortie : None
    """
    styleDErreur : str

    styleDErreur = Couleur.ROUGE + Couleur.FOND_JAUNE_VIF
    
    print(styleDErreur + message + Couleur.RESET)

def clearConsole() -> None:
    """
    Fonction qui nettoie la console.
    """
    if osName == "nt":
        osSystem("cls")
    else:
        osSystem("clear")

def afficheBienvenue() -> None:
    """
    Affiche le texte de bienvenue "BIENVENUE DANS SUTOM" en ASCII art coloré.
    """
    # === BIENVENUE (Lettres en BLEU) ===
    # Largeur totale des blocs : 14 caractères de contenu + bordures
    print(fr"  .----------------.  .----------------.  .----------------.  .----------------.  .----------------.  .----------------.  .----------------.  .----------------.  .----------------. ")
    print(fr" | .--------------. || .--------------. || .--------------. || .--------------. || .--------------. || .--------------. || .--------------. || .--------------. || .--------------. |")
    print(fr" | |{Couleur.BLEU}   ______     {Couleur.RESET}| || |{Couleur.BLEU}     _____    {Couleur.RESET}| || |{Couleur.BLEU}  _________   {Couleur.RESET}| || |{Couleur.BLEU} ____   _____ {Couleur.RESET}| || |{Couleur.BLEU} ____    ____ {Couleur.RESET}| || |{Couleur.BLEU}  _________   {Couleur.RESET}| || |{Couleur.BLEU} ____   _____ {Couleur.RESET}| || |{Couleur.BLEU} _____  _____ {Couleur.RESET}| || |{Couleur.BLEU}  _________   {Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}  |_   _ \    {Couleur.RESET}| || |{Couleur.BLEU}    |_   _|   {Couleur.RESET}| || |{Couleur.BLEU} |_   ___  |  {Couleur.RESET}| || |{Couleur.BLEU}|_   \|_   _| {Couleur.RESET}| || |{Couleur.BLEU}|_   \  /   _|{Couleur.RESET}| || |{Couleur.BLEU} |_   ___  |  {Couleur.RESET}| || |{Couleur.BLEU}|_   \|_   _| {Couleur.RESET}| || |{Couleur.BLEU}|_   _||_   _|{Couleur.RESET}| || |{Couleur.BLEU} |_   ___  |  {Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}    | |_) |   {Couleur.RESET}| || |{Couleur.BLEU}      | |     {Couleur.RESET}| || |{Couleur.BLEU}   | |_  \_|  {Couleur.RESET}| || |{Couleur.BLEU}  |   \ | |   {Couleur.RESET}| || |{Couleur.BLEU}   \ \  / /   {Couleur.RESET}| || |{Couleur.BLEU}   | |_  \_|  {Couleur.RESET}| || |{Couleur.BLEU}  |   \ | |   {Couleur.RESET}| || |{Couleur.BLEU}  | |    | |  {Couleur.RESET}| || |{Couleur.BLEU}   | |_  \_|  {Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}    |  __'.   {Couleur.RESET}| || |{Couleur.BLEU}      | |     {Couleur.RESET}| || |{Couleur.BLEU}   |  _|  _   {Couleur.RESET}| || |{Couleur.BLEU}  | |\ \| |   {Couleur.RESET}| || |{Couleur.BLEU}    \ \/ /    {Couleur.RESET}| || |{Couleur.BLEU}   |  _|  _   {Couleur.RESET}| || |{Couleur.BLEU}  | |\ \| |   {Couleur.RESET}| || |{Couleur.BLEU}  | '    ' |  {Couleur.RESET}| || |{Couleur.BLEU}   |  _|  _   {Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}   _| |__) |  {Couleur.RESET}| || |{Couleur.BLEU}     _| |_    {Couleur.RESET}| || |{Couleur.BLEU}  _| |___/ |  {Couleur.RESET}| || |{Couleur.BLEU} _| |_\   |_  {Couleur.RESET}| || |{Couleur.BLEU}     \  /     {Couleur.RESET}| || |{Couleur.BLEU}  _| |___/ |  {Couleur.RESET}| || |{Couleur.BLEU} _| |_\   |_  {Couleur.RESET}| || |{Couleur.BLEU}   \ `--' /   {Couleur.RESET}| || |{Couleur.BLEU}  _| |___/ |  {Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}  |_______/   {Couleur.RESET}| || |{Couleur.BLEU}    |_____|   {Couleur.RESET}| || |{Couleur.BLEU} |_________|  {Couleur.RESET}| || |{Couleur.BLEU}|_____|\____| {Couleur.RESET}| || |{Couleur.BLEU}      \/      {Couleur.RESET}| || |{Couleur.BLEU} |_________|  {Couleur.RESET}| || |{Couleur.BLEU}|_____|\____| {Couleur.RESET}| || |{Couleur.BLEU}    `.__.'    {Couleur.RESET}| || |{Couleur.BLEU} |_________|  {Couleur.RESET}| |")
    print(fr" | '--------------' || '--------------' || '--------------' || '--------------' || '--------------' || '--------------' || '--------------' || '--------------' || '--------------' |")
    print(fr"  '----------------'  '----------------'  '----------------'  '----------------'  '----------------'  '----------------'  '----------------'  '----------------'  '----------------' ")
    print()

    # === DANS (Choix perso : JAUNE_VIF) ===
    print(fr"  .----------------.  .----------------.  .----------------.  .----------------. ")
    print(fr" | .--------------. || .--------------. || .--------------. || .--------------. |")
    print(fr" | |{Couleur.JAUNE_VIF}  ________    {Couleur.RESET}| || |{Couleur.JAUNE_VIF}      __      {Couleur.RESET}| || |{Couleur.JAUNE_VIF} ____   _____ {Couleur.RESET}| || |{Couleur.JAUNE_VIF}    _______   {Couleur.RESET}| |")
    print(fr" | |{Couleur.JAUNE_VIF} |_   ___ `.  {Couleur.RESET}| || |{Couleur.JAUNE_VIF}     /  \     {Couleur.RESET}| || |{Couleur.JAUNE_VIF}|_   \|_   _| {Couleur.RESET}| || |{Couleur.JAUNE_VIF}   /  ___  |  {Couleur.RESET}| |")
    print(fr" | |{Couleur.JAUNE_VIF}   | |    `. \{Couleur.RESET}| || |{Couleur.JAUNE_VIF}    / /\ \    {Couleur.RESET}| || |{Couleur.JAUNE_VIF}  |   \ | |   {Couleur.RESET}| || |{Couleur.JAUNE_VIF}  |  (__ \_|  {Couleur.RESET}| |")
    print(fr" | |{Couleur.JAUNE_VIF}   | |     | |{Couleur.RESET}| || |{Couleur.JAUNE_VIF}   / ____ \   {Couleur.RESET}| || |{Couleur.JAUNE_VIF}  | |\ \| |   {Couleur.RESET}| || |{Couleur.JAUNE_VIF}   '.___`-.   {Couleur.RESET}| |")
    print(fr" | |{Couleur.JAUNE_VIF}  _| |___.' / {Couleur.RESET}| || |{Couleur.JAUNE_VIF} _/ /    \ \_ {Couleur.RESET}| || |{Couleur.JAUNE_VIF} _| |_\   |_  {Couleur.RESET}| || |{Couleur.JAUNE_VIF}  |`\____) |  {Couleur.RESET}| |")
    print(fr" | |{Couleur.JAUNE_VIF} |________.'  {Couleur.RESET}| || |{Couleur.JAUNE_VIF}|____|  |____|{Couleur.RESET}| || |{Couleur.JAUNE_VIF}|_____|\____| {Couleur.RESET}| || |{Couleur.JAUNE_VIF}  |_______.'  {Couleur.RESET}| |")
    print(fr" | '--------------' || '--------------' || '--------------' || '--------------' |")
    print(fr"  '----------------'  '----------------'  '----------------'  '----------------' ")
    print()

    # === SUTOM (S=Bleu, U=Magenta, T=Vert, O=Cyan, M=Rouge) ===
    print(fr"  .----------------.  .----------------.  .----------------.  .----------------.  .----------------. ")
    print(fr" | .--------------. || .--------------. || .--------------. || .--------------. || .--------------. |")
    print(fr" | |{Couleur.BLEU}    _______   {Couleur.RESET}| || |{Couleur.MAGENTA} _____  _____ {Couleur.RESET}| || |{Couleur.VERT}  _________   {Couleur.RESET}| || |{Couleur.CYAN}     ____     {Couleur.RESET}| || |{Couleur.ROUGE_VIF} ____    ____ {Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}   /  ___  |  {Couleur.RESET}| || |{Couleur.MAGENTA}|_   _||_   _|{Couleur.RESET}| || |{Couleur.VERT} |  _   _  |  {Couleur.RESET}| || |{Couleur.CYAN}   .'    `.   {Couleur.RESET}| || |{Couleur.ROUGE_VIF}|_   \  /   _|{Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}  |  (__ \_|  {Couleur.RESET}| || |{Couleur.MAGENTA}  | |    | |  {Couleur.RESET}| || |{Couleur.VERT} |_/ | | \_|  {Couleur.RESET}| || |{Couleur.CYAN}  /  .--.  \  {Couleur.RESET}| || |{Couleur.ROUGE_VIF}  |   \/   |  {Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}   '.___`-.   {Couleur.RESET}| || |{Couleur.MAGENTA}  | '    ' |  {Couleur.RESET}| || |{Couleur.VERT}     | |      {Couleur.RESET}| || |{Couleur.CYAN}  | |    | |  {Couleur.RESET}| || |{Couleur.ROUGE_VIF}  | |\  /| |  {Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}  |`\____) |  {Couleur.RESET}| || |{Couleur.MAGENTA}   \ `--' /   {Couleur.RESET}| || |{Couleur.VERT}    _| |_     {Couleur.RESET}| || |{Couleur.CYAN}  \  `--'  /  {Couleur.RESET}| || |{Couleur.ROUGE_VIF} _| |_\/_| |_ {Couleur.RESET}| |")
    print(fr" | |{Couleur.BLEU}  |_______.'  {Couleur.RESET}| || |{Couleur.MAGENTA}    `.__.'    {Couleur.RESET}| || |{Couleur.VERT}   |_____|    {Couleur.RESET}| || |{Couleur.CYAN}   `.____.'   {Couleur.RESET}| || |{Couleur.ROUGE_VIF}|_____||_____|{Couleur.RESET}| |")
    print(fr" | '--------------' || '--------------' || '--------------' || '--------------' || '--------------' |")
    print(fr"  '----------------'  '----------------'  '----------------'  '----------------'  '----------------' ")


def afficherInformations() -> None:
    """
    Affiche les règles du jeu, le code couleur, les spécificités et le fonctionnement des comptes/scores.
    Sortie : None affiche les informations dans la console.
    """
    clearConsole()
    ALaLigne(3)
    
    # Titre
    print(f"{Couleur.ROUGE_VIF}--- Informations & Règles du Jeu ---{Couleur.RESET}")
    ALaLigne(2)

    # 1. But du jeu
    print(f"{Couleur.GRAS}But du jeu :{Couleur.RESET}")
    print("Le but est de deviner un mot mystère en un nombre limité de tentatives (6).")
    print("Le mot change en fonction de la difficulté choisie ou de la saisie utilisateur.")
    ALaLigne(1)

    # 2. Modes de Jeu (NOUVEAU)
    print(f"{Couleur.GRAS}Modes de Jeu :{Couleur.RESET}")
    print(f" - {Couleur.MAGENTA}Saisie Joueur (Menu 1){Couleur.RESET} : Un joueur choisit un mot pour qu'un autre le devine.")
    print(f" - {Couleur.MAGENTA}Mot Aléatoire (Menu 2){Couleur.RESET} : Le jeu choisit un mot au hasard selon la difficulté.")
    ALaLigne(1)

    # 3. Code Couleur
    print(f"{Couleur.GRAS}Code Couleur :{Couleur.RESET}")
    print("Après chaque proposition, les indices suivants apparaissent :")
    print(f" - {Couleur.ROUGE_VIF}ROUGE{Couleur.RESET} : La lettre est {Couleur.ROUGE_VIF}bien placée{Couleur.RESET}.")
    print(f" - {Couleur.JAUNE_VIF}JAUNE{Couleur.RESET} : La lettre est {Couleur.JAUNE_VIF}mal placée{Couleur.RESET} (présente ailleurs).")
    print(f" - {Couleur.BLEU}BLEU{Couleur.RESET}  : La lettre est {Couleur.BLEU}absente{Couleur.RESET} du mot.")
    ALaLigne(1)

    # 4. Spécificités
    print(f"{Couleur.GRAS}Spécificités :{Couleur.RESET}")
    print(f" - {Couleur.MAGENTA}Saisie{Couleur.RESET} : Écrivez les mots sans accents (ex: ETE pour ÉTÉ).")
    print(f" - {Couleur.MAGENTA}Longueur{Couleur.RESET} : Varie selon la difficulté (Mode Aléatoire) :")
    print(f"     * {Couleur.VERT}Facile{Couleur.RESET} (2-6 lettres)")
    print(f"     * {Couleur.BLEU}Normale{Couleur.RESET} (7-10 lettres)")
    print(f"     * {Couleur.ROUGE_VIF}Difficile{Couleur.RESET} (11-15 lettres)")
    print(f" - {Couleur.MAGENTA}Dictionnaire{Couleur.RESET} : Vous pouvez changer le fichier de mots utilisé")
    print("   via le menu 'Configuration du Dictionnaire' (Menu 6).")
    ALaLigne(1)

    # 5. Comptes & Scores
    print(f"{Couleur.GRAS}Comptes & Scores :{Couleur.RESET}")
    print(f" - {Couleur.MAGENTA}Connexion{Couleur.RESET} : Identifiez-vous (Menu 3) pour sauvegarder votre progression.")
    print("   Note : Si vous gagnez une partie sans être connecté, le jeu vous")
    print("   proposera de vous connecter ou de créer un compte pour sauver ce score.")
    
    print(f" - {Couleur.MAGENTA}Calcul des points{Couleur.RESET} : Le score dépend de trois facteurs :")
    print(f"     1. Le {Couleur.CYAN}temps{Couleur.RESET} mis pour trouver le mot.")
    print(f"     2. Le {Couleur.CYAN}nombre d'essais{Couleur.RESET} utilisés.")
    print(f"     3. La {Couleur.CYAN}difficulté{Couleur.RESET} (Multiplicateurs : Facile x0.5, Normale x1.75, Difficile x3).")
    
    print(f" - {Couleur.MAGENTA}Classement{Couleur.RESET} : Vos records personnels (par difficulté) et votre score total")
    print("   sont visibles dans le classement général (Menu 5).")
    
    ALaLigne(2)
    
    # Pause
    pressEnterToContinue()
    clearConsole()

def afficherMenuAleatoire() -> None:
    """
    Affiche le menu de choix de la difficulté pour un mot aléatoire.
    Sortie : None affiche le menu dans la console.
    """
    clearConsole()
    ALaLigne(3)
    print(f"{Couleur.ROUGE_VIF}--- Choix de la Difficulté ---{Couleur.RESET}")

    ALaLigne(1)

    # Pour la difficulté facile, entrez 1.
    print(f"Pour la difficulté {Couleur.VERT}facile{Couleur.RESET}, entrez{Couleur.ROUGE_VIF} 1{Couleur.RESET}.")

    # Pour la difficulté normale, entrez 2.
    print(f"Pour la difficulté {Couleur.BLEU}normale{Couleur.RESET}, entrez {Couleur.ROUGE_VIF} 2{Couleur.RESET}.")

    # Pour la difficulté difficile, entrez 3.
    print(f"Pour la difficulté {Couleur.ROUGE_VIF}difficile{Couleur.RESET}, entrez {Couleur.ROUGE_VIF} 3{Couleur.RESET}.")

    # Entrez 4 pour faire retour.
    print(f"Pour faire {Couleur.MAGENTA}{Couleur.GRAS}retour{Couleur.RESET}, entrez {Couleur.ROUGE_VIF} 4{Couleur.RESET}.")

def afficherAccueil() -> None:
    """
    Affiche les instructions pour le menu d'accueil.
    Sortie : None affiche le menu dans la console.
    """
    ALaLigne(3)
    # --- Accueil ---
    print(f"{Couleur.ROUGE_VIF}--- Accueil ---{Couleur.RESET}")

    ALaLigne(1)

    # Entrez 1 pour qu'un autre joueur entre un mot.
    print(f"Entrez {Couleur.ROUGE_VIF}1{Couleur.RESET} pour qu'un {Couleur.MAGENTA}{Couleur.GRAS}autre joueur{Couleur.RESET}{Couleur.MAGENTA} entre un mot{Couleur.RESET}.")

    # Entrez 2 pour qu'un mot soit séléctionné automatiquement.
    print(f"Entrez {Couleur.ROUGE_VIF}2{Couleur.RESET} pour qu'un {Couleur.MAGENTA}mot soit {Couleur.GRAS}séléctionné automatiquement{Couleur.RESET}.")

    # Entrez 3 pour se connecter ou créer un compte.
    print(f"Entrez {Couleur.ROUGE_VIF}3{Couleur.RESET} pour {Couleur.MAGENTA}{Couleur.GRAS}se connecter{Couleur.RESET}{Couleur.MAGENTA} ou {Couleur.GRAS}créer un compte{Couleur.RESET}.")

    # Entrez 4 pour des informations concernant le jeu.
    print(f"Entrez {Couleur.ROUGE_VIF}4{Couleur.RESET} pour des {Couleur.MAGENTA}{Couleur.GRAS}informations{Couleur.RESET}{Couleur.MAGENTA} concernant le jeu{Couleur.RESET}.")
    
    # Entrez 5 pour voir le classement
    print(f"Entrez {Couleur.ROUGE_VIF}5{Couleur.RESET} pour voir le {Couleur.MAGENTA}{Couleur.GRAS}classement{Couleur.RESET}.")

    # Entrez 6 pour pouvoir changer le chemin du dictionnaire.
    print(f"Entrez {Couleur.ROUGE_VIF}6{Couleur.RESET} pour pouvoir changer le {Couleur.MAGENTA}chemin du {Couleur.GRAS}dictionnaire{Couleur.RESET}.") 

    # Entrez 7 pour quitter.
    print(f"Entrez {Couleur.ROUGE_VIF}7{Couleur.RESET} pour {Couleur.MAGENTA}{Couleur.GRAS}quitter{Couleur.RESET}.")

    ALaLigne(1)


def afficherMenuChangerDico(monCheminActuel : str) -> None:
    """
    Affiche le menu de changement de dictionnaire.
    Entrée :
        monCheminActuel : str : Le chemin actuel du dictionnaire.
    Sortie : None affiche le menu dans la console.
    """
    clearConsole()
    ALaLigne(3)
    print(f"{Couleur.ROUGE_VIF}--- Configuration du Dictionnaire ---{Couleur.RESET}")
    ALaLigne(2)
    
    # Affichage du chemin actuel
    print(f"Dictionnaire actuel : {Couleur.CYAN_VIF}{monCheminActuel}{Couleur.RESET}")
    
    ALaLigne(2)

    # Options
    print(f"Entrez {Couleur.ROUGE_VIF}1{Couleur.RESET} pour {Couleur.MAGENTA}saisir un nouveau chemin{Couleur.RESET}.")
    print(f"Entrez {Couleur.ROUGE_VIF}2{Couleur.RESET} pour {Couleur.MAGENTA}remettre par défaut{Couleur.RESET} ('dictionnaire.txt').")
    print(f"Entrez {Couleur.ROUGE_VIF}3{Couleur.RESET} pour {Couleur.MAGENTA}retour{Couleur.RESET}.")

    ALaLigne(1)
        

#####################################################################
#####################################################################
#####################################################################
###########          FONCTIONS D AFFICHAGE MOTS         #############
#####################################################################
#####################################################################
#####################################################################




def colorerMotSutom(motUtilisateur : str, leMotATrouver : str, mesLettresCommunes : list[str], mesLettresBienPlaces : list[bool]) -> str:
    """
    Colorie le mot utilisateur selon les règles du SUTOM.
    Entrées :
        motUtilisateur : str : Le mot entré par l'utilisateur.
        leMotATrouver : str : Le mot à trouver.
        mesLettresCommunes : list[str] : Les lettres communes entre le mot utilisateur et le mot à trouver.
        mesLettresBienPlaces : list[bool] : Liste indiquant si chaque lettre est bien placée.
    Sortie :
        str : Le mot utilisateur colorié selon les règles du SUTOM."""
    resultat : str
    caraAjoute : str
    indiceCaraUser : int
    lettre : str
    stockLettres : list[list[str | int]]
    i : int

    resultat = ""

    motUtilisateur = motUtilisateur.upper()
    leMotATrouver = leMotATrouver.upper()


    stockLettres = compterNombreOccurences(leMotATrouver)

    # Rouge | Bien placé
    for i in range(len(motUtilisateur)):
        if mesLettresBienPlaces[i]:
            lettre = motUtilisateur[i]
            stockLettres = enleverOccurence(stockLettres, lettre)


    for indiceCaraUser in range(len(motUtilisateur)):
        lettre = motUtilisateur[indiceCaraUser]
        if mesLettresBienPlaces[indiceCaraUser]:
            # Rouge | Bien placé
            caraAjoute = f"{Couleur.ROUGE_VIF}[{motUtilisateur[indiceCaraUser]}]{Couleur.RESET} "
            resultat = resultat + caraAjoute

        elif verifierStockDispo(stockLettres, lettre):
            # Jaune | Mal placé
            caraAjoute = f"{Couleur.JAUNE_VIF}[{motUtilisateur[indiceCaraUser]}]{Couleur.RESET} "
            resultat = resultat + caraAjoute

            # Met à jour le stock des lettres (pour pas que une lettre soit comptée plusieurs fois)
            stockLettres = enleverOccurence(stockLettres, lettre)

        else:
            # Bleu | Pas dans le mot
            caraAjoute = f"{Couleur.BLEU}[{motUtilisateur[indiceCaraUser]}]{Couleur.RESET} "
            resultat = resultat + caraAjoute

    return resultat

def longueurVisuelle(texte: str) -> int:
    """
    Calcule la longueur visuelle (colonnes terminal) en ignorant les codes couleurs
    ET en comptant correctement les emojis (qui prennent souvent 2 places).
    Sans utiliser le module re.
    Entrée :
        texte : str : Le texte à analyser.
    Sortie :
        int : La longueur visuelle du texte.
    """
    compteur : int
    i : int
    taille : int
    emojis : list[str]

    compteur = 0
    i = 0
    taille = len(texte)
    # Liste des emojis utilisés dans l'interface qui prennent 2 colonnes
    emojis = ["📂", "📏", "🎲", "✨", "🏆", "🔍", "🔒", "👉"]

    while i < taille:
        if texte[i] == '\033': # Début code couleur (ECHAP)
            # On avance jusqu'à la fin de la séquence (le 'm')
            while i < taille and texte[i] != 'm':
                i += 1
            i += 1 # On passe le 'm'
        elif texte[i] in emojis:
            compteur += 2 # Compte double pour l'affichage
            i += 1
        else:
            compteur += 1
            i += 1
    return compteur

def creerGrilleSutom(motPremiereLettre : str, listeLigneMot : list[str], nombreEssai : int, longueurMot : int) -> str:
    """
    Crée la grille de jeu SUTOM sous forme de chaîne de caractères.
    Entrées :
        motPremiereLettre : str : La première lettre du mot (avec ou sans crochet).
        listeLigneMot : list[str] : Liste des lignes déjà jouées (mots colorés).
        nombreEssai : int : Nombre total d'essais autorisés.
        longueurMot : int : Longueur du mot à deviner.
    Sortie :
        str : La grille de jeu formatée.
    """
    grille : str
    i : int
    ligne : str

    grille = ""

    if len(listeLigneMot) == 0:
        grille = motPremiereLettre
        for i in range(nombreEssai - len(listeLigneMot) - 1):
            grille = grille + "\n" + f"{'[.] '* longueurMot}"

    else:
        for ligne in listeLigneMot:
            grille = grille + "\n" + ligne

        if len(listeLigneMot) < nombreEssai:
            grille = grille + "\n" + motPremiereLettre
            for i in range(nombreEssai - len(listeLigneMot) - 1):
                grille = grille + "\n" + f"{'[.] '*(longueurMot)}"

    return grille

# -------------------------------------------------------------------------
#                         FONCTIONS D'AFFICHAGE DYNAMIQUES
# -------------------------------------------------------------------------

def genererCadreDynamique(lignesContenu: list[str], minWidth: int = 44) -> tuple[int, int]:
    """
    Calcule largeurInterne et nombreTirets pour le cadre.

    Entrées :
        lignesContenu : list[str] : Les lignes de contenu à afficher dans le cadre.
        minWidth : int : La largeur minimale du cadre (par défaut 44).
    Sortie :
        tuple[int, int] : La largeur interne du cadre et le nombre de tirets de chaque côté.
    """
    # Déclarations
    largeur : int
    ligne : str

    # Calcul de la largeur nécessaire
    largeur = minWidth
    for ligne in lignesContenu:
        if longueurVisuelle(ligne) + 4 > largeur:
            largeur = longueurVisuelle(ligne) + 4

    if largeur % 2 != 0:
        largeur += 1

    return largeur, (largeur // 2) - 1


def afficherCadreJeu(modeJeu: str | None, nbLettres: int, essaiActuel: int, essaiTotal: int, grilleStr: str) -> None:
    """
    Affiche le cadre de jeu dynamique avec les informations et la grille.
    Entrées :
        modeJeu : str | None : Le mode de jeu (difficulté) ou None pour Libre.
        nbLettres : int : Le nombre de lettres du mot à deviner.
        essaiActuel : int : Le numéro de l'essai actuel (0-index).
        essaiTotal : int : Le nombre total d'essais autorisés.
        grilleStr : str : La grille de jeu sous forme de chaîne de caractères.
    Sortie :
        None : Affiche le cadre de jeu dans la console."""
    mode : str
    cEssai : str
    info1 : str
    info2 : str
    lignes : list[str]
    largeur : int
    tirets : int
    indent : str
    ligne : str
    espaces : int

    # Mode de jeu affiché
    if modeJeu is None:
        mode = "Libre"
    else:
        mode = modeJeu

    # Couleur de l'essai
    if essaiActuel < essaiTotal - 1:
        cEssai = Couleur.VERT
    else:
        cEssai = Couleur.ROUGE
    
    info1 = f"📂 {mode:<14} 📏 {nbLettres} Lettres"
    info2 = f"🎲 Essai : {essaiActuel} / {essaiTotal}"
    lignes = grilleStr.split('\n')
    
    largeur, tirets = genererCadreDynamique([info1, info2] + lignes)
    
    # Calcul indentation centrée (Header fait 46 chars)
    indent = " " * (6 + max(0, (largeur + 2 - 46) // 2))

    # Affichage Header
    print(f"{Couleur.BLEU}{indent}.·:´¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨`:·.{Couleur.RESET}")
    print(f"{Couleur.BLEU}{indent}: :   {Couleur.CYAN}S U T O M{Couleur.RESET}{Couleur.BLEU}   |   {Couleur.RESET}Partie en cours       {Couleur.BLEU}: :{Couleur.RESET}")
    print(f"{Couleur.BLEU}{indent}`·:...................╭╮...................:·´{Couleur.RESET}")
    print(f"{Couleur.BLEU}{indent}                      ││{Couleur.RESET}")

    # Affichage Cadre
    indent = " " * 6  # Reset indentation pour le cadre
    print(f"{Couleur.BLEU}{indent}╭{'─'*tirets}┴┴{'─'*tirets}╮{Couleur.RESET}")
    
    # Infos
    print(f"{Couleur.BLEU}{indent}│  {Couleur.RESET}{info1}{' ' * (largeur - longueurVisuelle(info1) - 2)}{Couleur.BLEU}│{Couleur.RESET}")
    print(f"{Couleur.BLEU}{indent}│  {Couleur.RESET}🎲 Essai : {cEssai}{essaiActuel} / {essaiTotal}{Couleur.RESET}{' ' * (largeur - longueurVisuelle(info2) - 2)}{Couleur.BLEU}│{Couleur.RESET}")
    print(f"{Couleur.BLEU}{indent}├{'─' * largeur}┤{Couleur.RESET}")
    print(f"{Couleur.BLEU}{indent}│{' ' * largeur}│{Couleur.RESET}")

    # Grille
    for ligne in lignes:
        espaces = largeur - longueurVisuelle(ligne) - 4
        print(f"{Couleur.BLEU}{indent}│{Couleur.RESET}    {ligne}{' ' * espaces}{Couleur.BLEU}│{Couleur.RESET}")

    # Pied de page
    print(f"{Couleur.BLEU}{indent}│{' ' * largeur}│{Couleur.RESET}")
    print(f"{Couleur.BLEU}{indent}╰{'─'*tirets}┬┬{'─'*tirets}╯{Couleur.RESET}")
    print(f"{Couleur.BLEU}{indent}{' ' * (1 + tirets)}││{Couleur.RESET}")
    print(f"{Couleur.BLEU}{indent}{' ' * (1 + tirets)}╰╯{Couleur.RESET}")


def afficherEcranVictoire(score: int | None, motTrouve: str, difficulte: str | None, essaiFinal: int, essaiTotal: int, grilleStr: str) -> None:
    """
    Affiche l'écran de victoire avec le score et le mot trouvé.
    Entrées :
        score : int | None : Le score obtenu ou None si non classé.
        motTrouve : str : Le mot qui a été trouvé.
        difficulte : str | None : La difficulté du mode de jeu ou None pour Libre.
        essaiFinal : int : Le nombre d'essais utilisés pour trouver le mot.
        essaiTotal : int : Le nombre total d'essais autorisés.
        grilleStr : str : La grille de jeu sous forme de chaîne de caractères.
    Sortie :
        None : Affiche l'écran de victoire dans la console.
    """
    mode : str
    info1 : str
    info2 : str
    txtScore : str
    lignes : list[str]
    largeur : int
    tirets : int
    indent : str
    ligne : str
    txt : str
    marge : int

    # Mode de jeu affiché
    if difficulte is None:
        mode = "Libre"
    else:
        mode = difficulte

    info1 = f"📂 {mode:<14} 📏 {len(motTrouve)} Lettres"
    info2 = f"🎲 Réussi en : {essaiFinal} / {essaiTotal} tentatives"
    txtScore = f"Score : {score} points" if score is not None else "Partie non classée"
    lignes = grilleStr.split('\n')
    
    largeur, tirets = genererCadreDynamique([info1, info2, txtScore, "Bravo ! Le mot a été trouvé !"] + lignes)
    indent = " " * (6 + max(0, (largeur + 2 - 46) // 2))

    # Header Victoire
    print(f"\n{Couleur.JAUNE_VIF}{indent}.·:´¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨`:·.{Couleur.RESET}")
    print(f"{Couleur.JAUNE_VIF}{indent}: :  ✨ 🏆 ✨   V I C T O I R E   ✨ 🏆 ✨  : :{Couleur.RESET}")
    print(f"{Couleur.JAUNE_VIF}{indent}`·:...................╭╮...................:·´{Couleur.RESET}")
    print(f"{Couleur.JAUNE_VIF}{indent}       ,              ││              ,       {Couleur.RESET}")
    print(f"{Couleur.JAUNE_VIF}{indent}      {{{Couleur.ROSE_VIF}@{Couleur.JAUNE_VIF}}}             ││             {{{Couleur.ROSE_VIF}@{Couleur.JAUNE_VIF}}}      {Couleur.RESET}")

    # Cadre
    indent = " " * 6
    print(f"{Couleur.JAUNE_VIF}{indent}╭{'─'*tirets}┴┴{'─'*tirets}╮{Couleur.RESET}")
    
    # Infos Haut
    print(f"{Couleur.JAUNE_VIF}{indent}│  {Couleur.RESET}{info1}{' ' * (largeur - longueurVisuelle(info1) - 2)}{Couleur.JAUNE_VIF}│{Couleur.RESET}")
    print(f"{Couleur.JAUNE_VIF}{indent}│  {Couleur.RESET}{info2}{' ' * (largeur - longueurVisuelle(info2) - 2)}{Couleur.JAUNE_VIF}│{Couleur.RESET}")
    print(f"{Couleur.JAUNE_VIF}{indent}├{'─' * largeur}┤\n{indent}│{' ' * largeur}│{Couleur.RESET}")

    # Grille Centrée
    for ligne in lignes:
        marge = (largeur - longueurVisuelle(ligne)) // 2
        print(f"{Couleur.JAUNE_VIF}{indent}│{Couleur.RESET}{' ' * marge}{ligne}{' ' * (largeur - longueurVisuelle(ligne) - marge)}{Couleur.JAUNE_VIF}│{Couleur.RESET}")

    print(f"{Couleur.JAUNE_VIF}{indent}│{' ' * largeur}│\n{indent}├{'─' * largeur}┤{Couleur.RESET}")

    # Messages centrés (Bravo + Score)
    for txt in ["Bravo ! Le mot a été trouvé !", txtScore]:
        # Petite astuce pour colorer le score si besoin, sinon affichage simple
        txtAffiche = txt.replace(str(score), f"{Couleur.CYAN_VIF}{score}{Couleur.RESET}") if "Score" in txt and score else txt
        marge = (largeur - longueurVisuelle(txt)) // 2
        print(f"{Couleur.JAUNE_VIF}{indent}│{Couleur.RESET}{' '*marge}{Couleur.GRAS}{txtAffiche}{Couleur.RESET}{' '*(largeur - longueurVisuelle(txt) - marge)}{Couleur.JAUNE_VIF}│{Couleur.RESET}")

    # Mot trouvé
    print(f"{Couleur.JAUNE_VIF}{indent}├{'─' * largeur}┤{Couleur.RESET}")
    txt = "🔍 MOT TROUVÉ : " + motTrouve
    marge = (largeur - longueurVisuelle(txt)) // 2
    print(f"{Couleur.JAUNE_VIF}{indent}│{Couleur.RESET}{' '*marge}🔍 MOT TROUVÉ : {Couleur.VERT}{motTrouve}{Couleur.RESET}{' '*(largeur - longueurVisuelle(txt) - marge)}{Couleur.JAUNE_VIF}│{Couleur.RESET}")

    # Pied
    print(f"{Couleur.JAUNE_VIF}{indent}╰{'─'*tirets}┬┬{'─'*tirets}╯\n{indent}{' ' * (1 + tirets)}││\n{indent}{' ' * (1 + tirets)}╰╯{Couleur.RESET}\n")


def afficherEcranDefaite(motCache: str, difficulte: str | None, essaiTotal: int, grilleStr: str) -> None:
    """
    Affiche l'écran de défaite avec le mot caché.
    Entrées :
        motCache : str : Le mot qui n'a pas été trouvé.
        difficulte : str | None : La difficulté du mode de jeu ou None pour Libre.
        essaiTotal : int : Le nombre total d'essais autorisés.
        grilleStr : str : La grille de jeu sous forme de chaîne de caractères.
    Sortie :
        None : Affiche l'écran de défaite dans la console."""
    mode : str
    info1 : str
    info2 : str
    lignes : list[str]
    largeur : int
    tirets : int
    indent : str
    ligne : str
    marge : int
    txt : str

    # Mode de jeu affiché
    if difficulte is None:
        mode = "Libre"
    else:
        mode = difficulte

    info1 = f"📂 {mode:<14} 📏 {len(motCache)} Lettres"
    info2 = f"🎲 Echec : {essaiTotal} / {essaiTotal} tentatives"
    lignes = grilleStr.split('\n')
    
    # "Le mot vous a échappé..." fait 24 chars, on s'assure que le cadre est assez large
    largeur, tirets = genererCadreDynamique([info1, info2, "Le mot vous a échappé...", f"🔒 LE MOT ÉTAIT : {motCache}"] + lignes)
    indent = " " * (6 + max(0, (largeur + 2 - 46) // 2))

    # Header Défaite
    print(f"\n{Couleur.ROUGE}{indent}.·:´¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨`:·.{Couleur.RESET}")
    print(f"{Couleur.ROUGE}{indent}: :     ~ ~      D É F A I T E      ~ ~     : :{Couleur.RESET}")
    print(f"{Couleur.ROUGE}{indent}`·:...................╭╮...................:·´{Couleur.RESET}")
    print(f"{Couleur.ROUGE}{indent}       ,              ││              ,       {Couleur.RESET}")
    print(f"{Couleur.ROUGE}{indent}      @-.             ││             .-@      {Couleur.RESET}")

    # Cadre
    indent = " " * 6
    print(f"{Couleur.ROUGE}{indent}╭{'─'*tirets}┴┴{'─'*tirets}╮{Couleur.RESET}")

    # Infos
    print(f"{Couleur.ROUGE}{indent}│  {Couleur.RESET}{info1}{' ' * (largeur - longueurVisuelle(info1) - 2)}{Couleur.ROUGE}│{Couleur.RESET}")
    print(f"{Couleur.ROUGE}{indent}│  {Couleur.RESET}{info2}{' ' * (largeur - longueurVisuelle(info2) - 2)}{Couleur.ROUGE}│{Couleur.RESET}")
    print(f"{Couleur.ROUGE}{indent}├{'─' * largeur}┤\n{indent}│{' ' * largeur}│{Couleur.RESET}")

    # Grille Centrée
    for ligne in lignes:
        marge = (largeur - longueurVisuelle(ligne)) // 2
        print(f"{Couleur.ROUGE}{indent}│{Couleur.RESET}{' ' * marge}{ligne}{' ' * (largeur - longueurVisuelle(ligne) - marge)}{Couleur.ROUGE}│{Couleur.RESET}")

    # Message Echec
    print(f"{Couleur.ROUGE}{indent}│{' ' * largeur}│\n{indent}├{'─' * largeur}┤{Couleur.RESET}")
    txt = "Le mot vous a échappé..."
    marge = (largeur - longueurVisuelle(txt)) // 2
    print(f"{Couleur.ROUGE}{indent}│{Couleur.RESET}{' '*marge}{Couleur.GRAS}{txt}{Couleur.RESET}{' '*(largeur - longueurVisuelle(txt) - marge)}{Couleur.ROUGE}│{Couleur.RESET}")

    # Mot Caché (Aligné droite comme avant)
    print(f"{Couleur.ROUGE}{indent}├{'─' * largeur}┤{Couleur.RESET}")
    txt = f"🔒 LE MOT ÉTAIT : {Couleur.CYAN_VIF}{motCache}{Couleur.RESET} "
    # Calcul de l'espace central pour pousser le mot à droite
    marge = largeur - longueurVisuelle("🔒 LE MOT ÉTAIT : " + motCache) - 2
    print(f"{Couleur.ROUGE}{indent}│ {Couleur.RESET}🔒 LE MOT ÉTAIT :{' ' * max(1, marge)}{Couleur.CYAN_VIF}{motCache}{Couleur.RESET} {Couleur.ROUGE}│{Couleur.RESET}")

    # Pied
    print(f"{Couleur.ROUGE}{indent}╰{'─'*tirets}┬┬{'─'*tirets}╯\n{indent}{' ' * (1 + tirets)}││\n{indent}{' ' * (1 + tirets)}╰╯{Couleur.RESET}\n")



def construireLigneIndice(tailleDuMot: int, monMotATrouver: str, mesIndicesReveles: set[int]) -> str:
    """
    Construit la ligne du haut avec les indices (lettres rouges ou points).
    Entrées :
        tailleDuMot : int : La taille du mot à trouver.
        monMotATrouver : str : Le mot à trouver.
        mesIndicesReveles : set[int] : Les indices des lettres déjà révélées.
    Sortie :
        str : La ligne formatée avec les indices.
    """
    ligneAvecIndice: str = ""
    i: int

    for i in range(tailleDuMot):
        if i in mesIndicesReveles:
            ligneAvecIndice += f"{Couleur.ROUGE_VIF}[{monMotATrouver[i]}]{Couleur.RESET} "
        else:
            ligneAvecIndice += "[.] "

    return ligneAvecIndice