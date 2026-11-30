class Player:
    def __init__(self):
        self.player_cards = []
        self.number_choice = None
        self.choice_list = [1, 2, 3, 4]
        
    def place_cards(self, cards):
        pass
    
    def callout(self, Player):
        pass

    def round_turn(self):
        pass

class Computer(Player):
    def __init__(self):
        pass
    
    def decide_move(self, player_cards, table_card, risk,
                    choice_list, turn_cards_count):
        pass