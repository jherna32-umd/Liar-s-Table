import json
import random
from card import GameCard, Deck

# IN ORDER TO RUN THIS COMMAND WITH THE card.json FILE, YOU MUST DO CD INTO THE
# CARDS FOLDER IN A PYTHON FILE AND TERMINAL OR ELSE THE GAME WILL FAIL TO RUN.
def create_cards(filename):
    """
    Reads card data from a JSON file, validates the card values, 
    and creates a Deck object containing GameCard objects.
    
    Author: Vihaan Choudhary
    Techniques: with statements and JSON file handling.
    """
    
    with open(filename, "r") as file:
        card_data = json.load(file)
        
    deck = Deck()
    deck.round_cards = []
    
    deck_type = random.choice(["small_deck", "large_deck"])
    valid_cards = ["King", "Queen", "Ace", "Jack"]
    
    for card, amount in card_data[deck_type].items():
        
        if card not in valid_cards:
            raise ValueError("Invalid card value: " + card)
        
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError("Invalid card quantity")
        
        for i in range(amount):
            deck.round_cards.append(GameCard(card))
        
    return deck


