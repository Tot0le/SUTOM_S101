# SUTOM en Python

[English](README.md) | **Français**

Jeu de mots SUTOM jouable dans le terminal, écrit en Python sans bibliothèque externe. Il faut deviner un mot en six essais au plus. La première lettre est donnée, et chaque proposition est colorée lettre par lettre. Le jeu fonctionne avec un dictionnaire français fourni, ou avec n'importe quel fichier de mots.

Projet réalisé dans le cadre de la SAÉ 1.01 du BUT Informatique.

## Captures

![Partie en cours dans le terminal : mode normal, mot de 7 lettres commençant par H, essai 5 sur 6. Chaque lettre des propositions est entre crochets, en rouge si elle est bien placée, en jaune si elle est mal placée, en bleu si elle est absente.](docs/images/partie-en-cours.jpg)

*Partie en cours : grille et code couleur.*

![Menu d'accueil à sept choix numérotés. Les saisies « 8 » puis « non » sont refusées par un message d'erreur rouge, puis le menu s'affiche de nouveau.](docs/images/erreur-saisie-menu.png)

*Saisie hors menu refusée.*

![Grille vide d'un mot de 5 lettres commençant par K. La proposition « crapaud » est refusée car elle n'a pas le bon nombre de lettres.](docs/images/erreur-longueur-mot.png)

*Proposition refusée : mauvaise longueur.*

![Même grille vide. La proposition « parti » est refusée car elle ne commence pas par la lettre imposée.](docs/images/erreur-premiere-lettre.png)

*Proposition refusée : mauvaise première lettre.*

![Extrait du code Python dans un éditeur : la fonction colorerMotSutom, qui colore chaque lettre en tenant compte des lettres en double, suivie de longueurVisuelle et creerGrilleSutom.](docs/images/code-coloration-lettres.png)

*Logique de coloration des lettres (`Code/affichage.py`).*

## Fonctionnalités

- Deux modes de jeu :
  - **saisie joueur** : un joueur entre le mot mystère (saisie libre, ou mot obligatoirement présent dans le dictionnaire) et un autre le devine ;
  - **mot aléatoire** : le jeu tire un mot dans le dictionnaire selon la difficulté.
- Trois difficultés pour le mode aléatoire : facile (2 à 6 lettres), normale (7 à 10), difficile (11 à 15). En normale et en difficile, chaque proposition doit être un mot du dictionnaire.
- Code couleur : rouge pour une lettre bien placée, jaune pour une lettre mal placée, bleu pour une lettre absente. Les lettres en double sont comptées selon leur nombre d'occurrences dans le mot.
- Vérification des saisies : une proposition de mauvaise longueur ou qui ne commence pas par la bonne lettre est refusée sans consommer d'essai. Les choix de menu invalides sont redemandés.
- Indice : au quatrième essai, une lettre supplémentaire du mot est révélée.
- Comptes joueurs (pseudo et mot de passe) et scores enregistrés dans un fichier binaire (`scores.bin`, via `pickle`).
- Score calculé à partir du temps, du nombre d'essais et de la difficulté (multiplicateurs ×0,5, ×1,75 et ×3). Seules les parties en mode aléatoire sont comptées.
- Classement général, triable par score total ou par record de chaque difficulté.
- Dictionnaire interchangeable depuis le menu.

## Installation et lancement

Prérequis : **Python 3.10 ou supérieur** (le code utilise `match`/`case` et la syntaxe de type `str | None`). Aucune dépendance à installer.

```bash
git clone https://github.com/Tot0le/SUTOM.git
cd SUTOM
python3 Code/main.py
```

Sous Windows : `python Code\main.py`.

Le jeu doit être lancé **depuis la racine du dépôt** : les fichiers `dictionnaire.txt` et `scores.bin` sont ouverts avec des chemins relatifs au dossier courant. Pour vérifier que tout est bien trouvé, ouvrez le classement (choix 5) : il doit s'afficher sans message « Fichier introuvable ».

## Utilisation

### Menu principal

| Choix | Action |
|-------|--------|
| 1 | Un autre joueur entre le mot à deviner |
| 2 | Mot choisi automatiquement, selon la difficulté |
| 3 | Se connecter ou créer un compte |
| 4 | Règles du jeu, code couleur et calcul des points |
| 5 | Classement |
| 6 | Changer le chemin du dictionnaire |
| 7 | Quitter |

Les mots se saisissent sans accents (par exemple `ETE` pour « été »). La casse n'a pas d'importance.

### Dictionnaire personnalisable

Le dictionnaire par défaut est `dictionnaire.txt`, à la racine : un mot par ligne, en minuscules et sans accents (environ 379 000 mots). Pour en utiliser un autre, choisissez **6** dans le menu principal, puis :

- **1** pour saisir le chemin d'un autre fichier (relatif au dossier de lancement, ou absolu) ;
- **2** pour revenir à `dictionnaire.txt` ;
- **3** pour revenir au menu.

Le fichier doit suivre le même format. Le chemin choisi n'est pas conservé après la fermeture du jeu. Si le dictionnaire est introuvable, le mode aléatoire et la saisie d'un mot du dictionnaire sont désactivés, et un avertissement s'affiche au menu.

### Comptes et classement

Un compte se crée depuis le choix 3 (pseudo unique, mot de passe saisi deux fois). Si vous gagnez une partie sans être connecté, le jeu propose de se connecter ou de créer un compte pour enregistrer le score. Pour chaque joueur, le fichier `scores.bin` conserve le score total et le meilleur score de chaque difficulté.

Dans le classement (choix 5) :

- `t`, `f`, `n`, `d` : trier par score total, ou par record en facile, normale ou difficile (en cas d'égalité, le score total départage) ;
- un nombre : nombre de joueurs affichés (20 par défaut) ;
- `q` : revenir au menu.

Les mots de passe sont stockés en clair dans `scores.bin`. Il s'agit d'une gestion de comptes simple, prévue pour un usage local.

## Structure du projet

```
SUTOM/
├── Code/
│   ├── main.py        # point d'entrée, menu principal et sous-menus
│   ├── jeu.py         # déroulement d'une partie, difficultés, indice
│   ├── mots.py        # accès au dictionnaire, comparaison des mots
│   ├── affichage.py   # couleurs ANSI, grille, écrans de jeu, menus
│   ├── score.py       # comptes joueurs, calcul du score, classement
│   └── outils.py      # lecture/écriture du fichier binaire, tri, utilitaires
├── docs/images/       # captures d'écran du README
├── dictionnaire.txt   # dictionnaire français par défaut
├── scores.bin         # comptes et scores enregistrés
├── README.TXT         # consignes de lancement rendues avec le projet
├── README.md          # version anglaise
└── README.fr.md       # version française (ce fichier)
```

## Contexte

Projet scolaire réalisé pour la SAÉ 1.01 (« Implémentation d'un besoin client ») en première année de BUT Informatique, de novembre 2025 à janvier 2026.

Ce que j'ai fait :

- la gestion des entrées et leur validation à chaque saisie ;
- le moteur de comparaison des mots, avec gestion des lettres en double ;
- une gestion simple des comptes utilisateurs, avec un fichier binaire pour enregistrer les scores.

### Utilisation de l'IA

Je me suis aidé légèrement d'outils d'IA pendant ce projet, surtout pour l'affichage du jeu (écrans, grille, couleurs), pour la recherche de code et de documentation, et pour quelques corrections de bugs. J'ai toujours veillé à comprendre le code que je gardais.

## Auteur

Anatole Laspoujas ([@Tot0le](https://github.com/Tot0le))
