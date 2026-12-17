import random
from card import Deck
import time

class Player:
    def __init__(self):
        """ The Player class has the following attributes:

        - player_cards - The player's hand of cards. It starts off as an empty list
        but gets updated throughout the game.
        - number_choice - The player's choice when choosing a number for
        the punishment. It ranges from 1-4 at the start of the game but the options
        can be removed from the player based on the numbers available in the
        choice_list attribute.
        - choice_list - The available numbers the player can choose from when
        given a punishment. If this attribute and number_choice are the same,
        the player loses. However, it they do not match, then the number
        that was landed on gets removed the this list.
        - eliminated - A boolean to indicate whether or not the player has
        lost the game.
        """

        self.player_cards = []
        self.number_choice = None
        self.choice_list = [1, 2, 3, 4]
        self.eliminated = False
        
    def place_cards_prompt(self, deck):
        """ This method prompts the user for a variety of choices.

        Args:
        - deck: deck is a Deck object (card.py) object created from
        the data.py file.

        Return: None

        Behavior: If it is the user's turn on the first turn of a round,
        the game will ask the user to select a card to place down,
        followed by another prompt to allow additional cards to be
        placed.
        """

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
        """
        Removes a selected card from the player's hand
        and places it on the table.

        Args:
            card_select: Name of the selected card.
            deck: The current Deck object.

        Returns:
            "place" if successful, otherwise None.

        Author: Darwin Garcia Diaz
        Technique: 8 - List comprehension.
        """
        matching_cards = [
            card for card in self.player_cards
            if card.face_value == card_select
        ]

        if matching_cards:
            card = matching_cards[0]
            self.player_cards.remove(card)
            deck.turn_cards.append(card)

            print(f"\nYou placed a {card.face_value}.")
            print(f"Cards remaining: {len(self.player_cards)}")

            return "place"

        return None
    
    def callout(self):
        """
        Confirms the player's decision to call out
        the opponent and validates their input.

        Returns:
            "callout" if confirmed or "cancel" if declined.

        Author: Darwin Garcia Diaz
        """
        print("\n--- Callout ---")
        print("An incorrect callout results in punishment.")

        while True:
            choice = input("Confirm callout? (y/n): ").strip().lower()

            if choice == "y":
                print("You called out the opponent!")
                time.sleep(1.5)
                return "callout"
            elif choice == "n":
                print("Callout canceled.")
                return "cancel"
            else:
                print("Invalid choice. Enter y or n.")

    def round_turn(self, turn, deck):
        """ This method lets the user know that it is their turn
        and allows them to place cards or call the computer out.

        Args:
        - turn: An integer that represents the turn a round is on.
        If the turn is 1, the user is forced to place down a card.
        For other turns, the user will be prompted to callout the
        computer for lying or place cards. If the user decides to place
        a card, the behavior described earlier will play out. However,
        if the user calls the computer out, then the card_show and
        card_check methods from the card.py file and the punishment
        method here will be ran.
        - deck: deck is a Deck object (card.py) object created from
        the data.py file.

        Returns:
        - "place" - A string indicating that the user has placed down
        a card.
        - "callout"- A string indicating that the user has called out
        the computer.
        """
        print("It is your turn!")
        if turn == 1:
            deck.turn_cards = []
            self.place_cards_prompt(deck)
            return "place"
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
                deck.turn_cards = []
                self.place_cards_prompt(deck)
                return "place"
            elif choice == "2":
                result = self.callout()

                if result == "cancel":
                    return self.round_turn(turn, deck)

                return result

    def lose(self):
        """Eliminate the player from the game.
        
        Behaviors:
        - Switch the attribute eliminated from False to True.
        - Print out that the player has been eliminated.
        """
        self.eliminated = True
        print("You have been eliminated!")

class Computer(Player):
    def __init__(self):
        """ Sets the same attributes from the Player class
        to the Computer subclass."
        """
        super().__init__()
    
    def decide_move(self, player_cards, table_card, risk, choice_list, turn_cards_count):
        """Determines whether the computer should place a card or 
        call out the player based on matching cards, level of risk, and remaining options."""
        matching_cards = 0

        for card in player_cards:
            if card.face_value == table_card.face_value:
                matching_cards += 1
            elif card.face_value == "Jack":
                matching_cards += 1

        if turn_cards_count == 0:
            return "place"

        if len(choice_list) == 1:
            return "place"

        callout_chance = risk * 10

        if matching_cards == 0:
            callout_chance += 20

        if len(choice_list) <= 2:
            callout_chance -= 20

        decision = random.randint(1, 100)

        if decision <= callout_chance:
            return "callout"

        return "place"
    
    def callout(self):
        print("The computer has called you out!")
        time.sleep(0.5)
        return "callout"

    def round_turn(self, turn, deck):
        """Executes the computer's turn by using its 
        decision-making method to either place a card or call out the player."""

        print("It is your opponent's turn!")
        time.sleep(1.5)

        if turn == 1:
            deck.turn_cards = []
            return self.place_cards(deck)
        risk = 5  # Default risk level (1–10)

        decision = self.decide_move(
            self.player_cards,
            deck.table_card,
            risk,
            self.choice_list,
            deck.card_count
        )

        if decision == "callout":
            return self.callout()

        else:
            deck.turn_cards = []
            return self.place_cards(deck)


    def place_cards(self, deck):
        card_place = random.choice(self.player_cards)
        for card in self.player_cards: 
            if card_place.face_value == card.face_value: 
                self.player_cards.remove(card)
                turn_card = card
                deck.turn_cards.append(turn_card)
                print("The computer placed down a card!")
                return "place"

    def lose(self):
        """Eliminate the computer from the game."""
        self.eliminated = True
        print("The computer has been eliminated!\nYou win!")

def punishment(player):
    """
    Runs the punishment wheel for the selected player.
    The player chooses a number from their remaining choices.
    If the wheel lands on their chosen number, they lose &
    if only one number remains, they automatically lose.

    Author: Caden Wells
    """

    if len(player.choice_list) == 1: 
        player.lose()
        return

    if isinstance(player, Computer):
        player.number_choice = random.choice(player.choice_list)
    else:
        print("Your remaining numbers:", player.choice_list)
        print("WARNING: If the wheel lands on your chosen number, you lose!")

        while True:
            try:
                choice = int(input("Choose a number: "))

                if choice in player.choice_list:
                    break

                print("Invalid choice. Choose from:", player.choice_list)

            except ValueError:
                print("Please enter a valid number.")

        player.number_choice = choice

    wheel_result = random.choice(player.choice_list)

    if isinstance(player, Computer):
        print(f"The computer chose {player.number_choice}.")

    print("The wheel landed on:", wheel_result)

    if wheel_result == player.number_choice:
        player.lose()
    else:
        if isinstance(player, Computer):
            print("The computer survived!\n")
            time.sleep(1.5)
        else:
            print("You survived!\n")
            time.sleep(1.5)
        player.choice_list.remove(wheel_result)

    player.number_choice = None