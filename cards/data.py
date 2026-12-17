import json
import random
from pathlib import Path
from card import GameCard, Deck

def create_cards(filename):
    """
    Reads and validates card data from a JSON file.
    Randomly selects a small or large deck and creates
    a Deck containing GameCard objects

    Args:
        filename: Path to the JSON file

    Returns:
        Deck: A deck containing 10 or 14 cards

    Author: Vihaan Choudhary
    Techniques:
        With statements, JSON file handling
    """

    filepath = Path(filename)

    if not filepath.is_file():
        filepath = Path(__file__).resolve().parent.parent / filename

    with open(filepath, "r") as file:
        card_data = json.load(file)

    deck = Deck()

    deck_type = random.choice(["small_deck", "large_deck"])
    valid_cards = ["King", "Queen", "Ace", "Jack"]

    if deck_type not in card_data:
        raise ValueError("Missing deck data")

    selected_deck = card_data[deck_type]

    for card in valid_cards:
        if card not in selected_deck:
            raise ValueError("Missing card: " + card)

    for card, amount in selected_deck.items():

        if card not in valid_cards:
            raise ValueError("Invalid card value: " + card)

        if type(amount) != int or amount <= 0:
            raise ValueError("Invalid card quantity")

        for i in range(amount):
            deck.round_cards.append(GameCard(card))

    if deck_type == "small_deck" and len(deck.round_cards) != 10:
        raise ValueError("Small deck must contain 10 cards")

    if deck_type == "large_deck" and len(deck.round_cards) != 14:
        raise ValueError("Large deck must contain 14 cards")

    return deck


