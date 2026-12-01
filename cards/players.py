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

    def round_turn(self):
        pass

class Computer(Player):
    def __init__(self):
        super().__init__()
    
    def decide_move(self, player_cards, table_card, risk,
                    choice_list, turn_cards_count):
        pass