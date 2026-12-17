import random
from card import Deck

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
                return "callout"
            elif choice == "n":
                print("Callout canceled.")
                return "cancel"
            else:
                print("Invalid choice. Enter y or n.")

    def round_turn(self, turn, deck):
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
        """Eliminate the player from the game."""
        self.eliminated = True
        print("You have been eliminated!")

class Computer(Player):
    def __init__(self):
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

    # ALL OF THE BELOW IS WIP. THIS IS ALL DUMMY CODE FOR DEMONSTRATION.
    def callout(self# , Player
                ):
        print("The computer has called you out!")
        return "callout"

    def round_turn(self, turn, deck):
        """Executes the computer's turn by using its 
        decision-making method to either place a card or call out the player."""

        print("It is your opponent's turn!")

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
            print("The computer survived!")
        else:
            print("You survived!\n")
        player.choice_list.remove(wheel_result)

    player.number_choice = None