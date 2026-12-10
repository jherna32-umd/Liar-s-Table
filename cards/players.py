import random
from card import Deck
import sys

class Player:
    def __init__(self):
        self.player_cards = []
        self.number_choice = None
        self.choice_list = [1, 2, 3, 4]
        self.eliminated = False
        
    def place_cards_prompt(self, deck):
        card_text = []
        for card in self.player_cards:
                card_text.append(card.face_value)
        while self.player_cards != []:
            choice = input("Which card would you like to place? ")
            if choice in card_text:
                self.place_cards(choice, deck)
                break
            print("Invalid card.")
        while len(self.player_cards) > 0:
            choice = input("Would you like to select another card? (y/n) ")
            choice = choice.lower()
            if choice == "y":
                self.place_cards_prompt(deck)
                return
            elif choice == "n":
                break
            print("Invalid choice.")
        
    def place_cards(self, card_select, deck):
        for card in self.player_cards: 
            if card_select == card.face_value: 
                self.player_cards.remove(card)
                turn_card = card
                deck.turn_cards.append(turn_card)
                return
    
    def callout(self):
        print("You called out the opponent!")
        sys.exit()

    def round_turn(self, turn, deck):
        print("It is your turn!")
        # WIP
        if turn == 1:
            self.place_cards_prompt(deck)
        else:
            while True:
                choice = input(
                    "Will you place a card (1) or callout" +
                               " the computer (2)? "
                    )
                if choice == "1" or choice == "2":
                    break
                print("Invalid choice.")
            if choice == "1":
                self.place_cards_prompt(deck)
            elif choice == "2":
                self.callout()

    def lose(self):
        """Eliminate the player from the game."""
        self.eliminated = True
        print("You have been eliminated!")

class Computer(Player):
    def __init__(self):
        super().__init__()
    
    def decide_move(
            self , player_cards, table_card, risk,
            choice_list, turn_cards_count
                ):
        pass

    # ALL OF THE BELOW IS WIP. THIS IS ALL DUMMY CODE FOR DEMONSTRATION.
    def callout(self# , Player
                ):
        print("The computer has called you out!")
        sys.exit()

    def round_turn(self, turn, deck):
        value = random.randint(1, 2)
        print("It is your opponent's turn!")
        # WIP
        if turn == 1:
            self.place_cards(deck)
        else:
            if value == 1:
                self.place_cards(deck)
            elif value == 2:
                self.callout()

    def place_cards(self, deck):
        card_place = self.player_cards[0]
        for card in self.player_cards: 
            if card_place.face_value == card.face_value: 
                self.player_cards.remove(card)
                turn_card = card
                deck.turn_cards.append(turn_card)
                print("The computer placed down a card!")
                return

def punishment(player):
    """
    Runs the punishment wheel for the selected player.
    The player chooses a number from their remaining choices.
    If the wheel lands on their chosen number, they lose &
    if only one number remains, they automatically lose.
    """

    if len(player.choice_list) == 1:
        player.lose()
        return

    if isinstance(player, Computer):
        player.number_choice = random.choice(player.choice_list)
    else:
        print("Your remaining numbers:", player.choice_list)
        print("WARNING: If the wheel lands on your chosen number, you lose!")

        choice = int(input("Choose a number: "))

        while choice not in player.choice_list:
            print("Invalid choice. Choose from:", player.choice_list)
            choice = int(input("Choose a number: "))

        player.number_choice = choice

    wheel_result = random.choice(player.choice_list)

    print("The wheel landed on:", wheel_result)

    if wheel_result == player.number_choice:
        player.lose()
    else:
        print("You survived!")
        player.choice_list.remove(wheel_result)

    player.number_choice = None