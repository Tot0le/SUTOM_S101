# SUTOM in Python

**English** | [Français](README.fr.md)

A terminal version of SUTOM, the French word-guessing game, written in Python with no external libraries. You have at most six attempts to find a word. The first letter is given, and each guess is coloured letter by letter. The game uses the French dictionary included in the repository, or any word list you point it to.

School project for SAÉ 1.01, first year of the BUT Informatique (French undergraduate degree in computer science).

The game interface is in French. The screenshots below are described in English.

## Screenshots

![Game in progress in the terminal: normal mode, 7-letter word starting with H, attempt 5 of 6. Each letter of the guesses is shown in brackets, red if it is in the right place, yellow if it is in the word but misplaced, blue if it is not in the word. At the bottom, the prompt "Entrez votre proposition :" asks for the next guess.](docs/images/partie-en-cours.jpg)

*Game in progress: grid and colour code.*

![Main menu with seven numbered options (word entered by another player, random word, log in or create an account, information, leaderboard, dictionary path, quit). The inputs "8" and then "non" are rejected with a red error message asking for a choice between 1 and 7, and the menu is shown again.](docs/images/erreur-saisie-menu.png)

*Out-of-range menu input is rejected.*

![Empty grid for a 5-letter word starting with K. The guess "crapaud" is rejected with a message saying it does not have the required number of letters.](docs/images/erreur-longueur-mot.png)

*Guess rejected: wrong length.*

![Same empty grid. The guess "parti" is rejected with a message saying its first letter does not match the first letter of the word to find.](docs/images/erreur-premiere-lettre.png)

*Guess rejected: wrong first letter.*

![Python code in a dark editor: the colorerMotSutom function, which colours each letter while accounting for repeated letters, followed by longueurVisuelle and creerGrilleSutom, which build the game grid.](docs/images/code-coloration-lettres.png)

*Letter colouring logic (`Code/affichage.py`). Identifiers and comments in the code are in French.*

## Features

- Two game modes:
  - **player input**: one player enters the secret word (free input, or a word that must be in the dictionary) and another player guesses it;
  - **random word**: the game picks a word from the dictionary according to the difficulty.
- Three difficulty levels for random mode: easy (2 to 6 letters), normal (7 to 10), hard (11 to 15). In normal and hard, every guess must be a dictionary word.
- Colour code: red for a letter in the right place, yellow for a misplaced letter, blue for a letter not in the word. Repeated letters are counted according to how many times they appear in the word.
- Input validation: a guess with the wrong length or the wrong first letter is rejected without using up an attempt. Invalid menu choices are asked again.
- Hint: on the fourth attempt, one more letter of the word is revealed.
- Player accounts (username and password) and scores saved in a binary file (`scores.bin`, using `pickle`).
- Score based on time, number of attempts and difficulty (multipliers ×0.5, ×1.75 and ×3). Only random-mode games are scored.
- Leaderboard, sortable by total score or by best score for each difficulty.
- Configurable dictionary from the menu.

## Installation and running

Requirements: **Python 3.10 or later** (the code uses `match`/`case` and the `str | None` type syntax). Nothing to install.

```bash
git clone https://github.com/Tot0le/SUTOM.git
cd SUTOM
python3 Code/main.py
```

On Windows: `python Code\main.py`.

Run the game **from the root of the repository**: `dictionnaire.txt` and `scores.bin` are opened with paths relative to the current directory. To check that both files are found, open the leaderboard (option 5): it should display without a "Fichier introuvable" (file not found) message.

## Usage

### Main menu

| Option | Action |
|--------|--------|
| 1 | Another player enters the word to guess |
| 2 | Random word, chosen by difficulty |
| 3 | Log in or create an account |
| 4 | Rules, colour code and scoring |
| 5 | Leaderboard |
| 6 | Change the dictionary path |
| 7 | Quit |

Type words without accents (for example `ETE` for "été"). Case does not matter.

### Custom dictionary

The default dictionary is `dictionnaire.txt`, at the root: one word per line, lowercase, without accents (about 379,000 French words). To use another one, choose **6** in the main menu, then:

- **1** to enter the path of another file (relative to the launch directory, or absolute);
- **2** to go back to `dictionnaire.txt`;
- **3** to return to the menu.

The file must use the same format, so a word list in another language works too. The chosen path is not kept after the game closes. If the dictionary cannot be found, random mode and dictionary-checked word input are disabled, and a warning is shown in the menu.

### Accounts and leaderboard

Create an account from option 3 (unique username, password entered twice). If you win a game without being logged in, the game offers to log in or create an account to save the score. For each player, `scores.bin` keeps the total score and the best score for each difficulty.

In the leaderboard (option 5):

- `t`, `f`, `n`, `d`: sort by total score, or by best score in easy (*facile*), normal (*normale*) or hard (*difficile*); ties are broken by total score;
- a number: how many players to show (20 by default);
- `q`: return to the menu.

Passwords are stored in plain text in `scores.bin`. The account system is a simple one, meant for local use.

## Project structure

```
SUTOM/
├── Code/
│   ├── main.py        # entry point, main menu and submenus
│   ├── jeu.py         # game loop, difficulty levels, hint
│   ├── mots.py        # dictionary access, word comparison
│   ├── affichage.py   # ANSI colours, grid, game screens, menus
│   ├── score.py       # player accounts, scoring, leaderboard
│   └── outils.py      # binary file read/write, sorting, helpers
├── docs/images/       # README screenshots
├── dictionnaire.txt   # default French dictionary
├── scores.bin         # saved accounts and scores
├── README.TXT         # launch instructions submitted with the project (French)
├── README.md          # English version (this file)
└── README.fr.md       # French version
```

## Context

School project for SAÉ 1.01 ("Implémentation d'un besoin client", implementing a client requirement), in the first year of the BUT Informatique, from November 2025 to January 2026.

What I worked on:

- handling user input and validating every entry;
- the word comparison engine, including repeated letters;
- a basic user account system, with a binary file to store scores.

### Use of AI

I used AI tools lightly during this project, mainly for the game's display (screens, grid, colours), for looking up code and documentation, and for a few bug fixes. I made sure I understood every piece of code I kept.

## Author

Anatole Laspoujas ([@Tot0le](https://github.com/Tot0le))
