# Liar-s-Table

INST326 Final Project – Team B21

## Team Members
- Vihaan Choudhary
- Darwin Garcia Diaz
- Juan Hernandez-Diaz
- Caden Wells

## Project Overview

Liar's Table is a Python-based card game where a human player competes against a computer opponent. The game focuses on bluffing, decision-making, and risk management. The objective is to be the last player standing by avoiding elimination through the punishment wheel.

## How to Run

Requirements:
- Python 3
- No external libraries required

Open the project folder and run the following command in the terminal:

```bash
python cards/main.py
```

## Game Rules

1. Each round begins with a randomly selected table card: King, Queen, or Ace.
2. Both players receive either 5 or 7 cards.
3. Players take turns placing cards from their hands.
4. Players can place matching cards or bluff by placing nonmatching cards.
5. Jacks are wildcards and can substitute for any table card.
6. After the opponent places cards, the player can choose to place cards or call out the opponent.
7. If the opponent was bluffing, they receive punishment. Otherwise, the player who called them out receives punishment.
8. The game continues until one player is eliminated.

## Punishment System

Each player starts with four available numbers, from 1 to 4.

When a player receives punishment, they select one of their remaining numbers and the game randomly selects a number from their available choices.

- If the numbers match, the player is eliminated.
- If the numbers do not match, the player survives and the randomly selected number is removed.
- If only one number remains when a player receives punishment, they are automatically eliminated.

The punishment numbers do not reset between rounds, making the game progressively riskier.

## Computer Opponent

The computer opponent can place cards and call out the human player. The risk-based decision-making algorithm considers the computer's hand, the current table card, the previous move, and the computer's risk of elimination.

## Project Structure

| File | Description |
| --- | --- |
| cards/main.py | Main game interface and gameplay loop |
| cards/card.py | Card and deck classes, dealing, and bluff detection |
| cards/players.py | Player actions, computer opponent, and punishment system |
| cards/data.py | JSON loading, validation, and card creation |
| cards/gamehandle.py | Round initialization and deck setup |
| cards.json | External card data and deck configurations |
| contributions.csv | Individual team member contributions |

## Programming Techniques

Our project uses several techniques, including:

- Object-oriented programming
- Class inheritance
- JSON file handling
- With statements
- List comprehensions
- Dunder methods
- Property decorators
- Input validation

## Individual Contributions

- Vihaan: JSON data loading, card validation, and bluff detection.
- Darwin: Card placement, callout functionality, and input validation.
- Juan: Deck management, card dealing, game interface, and round progression.
- Caden: Punishment system and computer opponent algorithm.

Additional contribution details can be found in [contributions.csv]. 

## testing 
Our project uses pytest to automatically test game rules and the computer's decision-making algorithm.
To install pytest, run: python -m pip install pytest
To run all automated tests, use the following command from the repository's root directory:
python -m pytest
The computer algorithm tests check:
- Normal decision-making: verifies that the computer calls out when the random number is within its risk threshold.
- First-turn decision-making: verifies that the computer places a card when no previous cards have been played.

Both algorithm tests passed successfully. Randomness is controlled to ensure consistent test results.
