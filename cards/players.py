import random

class Player:
    def __init__(self):
        self.player_cards = []
        self.number_choice = None
        self.choice_list = [1, 2, 3, 4]
        
    def place_cards(self, cards):
        for card in cards: 
            if card in self.player_cards: 
                self.player_cards.remove(card)
    
    def callout(self, Player):
        print("You called out the opponent for lying!")

    def round_turn(self, turn):
        print("It is your turn!")
        # WIP
        if turn == 1:
            choice = input("Which card would you like to place?")
        else:
            choice = input("Will you place a card (1) or callout the computer (2)?")



    def lose(self):
        """Eliminate the player from the game."""
        self.eliminated = True
        print("You have been eliminated!")

class Computer(Player):
    def __init__(self):
        super().__init__()
    
    def decide_move(self, player_cards, table_card, risk,
                    choice_list, turn_cards_count):
        pass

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