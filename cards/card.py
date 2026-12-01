import random

class GameCard():
    def __init__(self, card):
        self.face_value = card

class Deck:
    def __init__(self):
        self.round_cards = None
        self.turn_cards = None
        self.table_card = None
        
    def card_check(self, caller, player):
            """
            Checks whether the cards placed on the table are valid
            and returns the player who should receive punishment/
            
            Author: Vihaan Choudhary
            """
            
            for card in self.turn_cards:
                if card.face_value != self.table_card.face_value and card.face_value != "Jack":
                    return player
                
            return caller

    def table_card_select(self):
        cards = ["King", "Queen", "Ace"]
        self.table_card = GameCard(random.choice(cards))
        
    def card_selection(self):
        choice = random.randint(1, 2)
        card_dict = {"King": 0, "Queen": 0, "Ace": 0, "Jack": 0}
        if choice == 1:
            self.round_cards = ["King", "King", "King", "Queen", "Queen", "Queen", "Ace", "Ace", "Ace", "Jack"]
        else:
            self.round_cards = ["King", "King", "King", "King", "Queen", "Queen", "Queen", "Queen", "Ace", "Ace", "Ace", "Ace", 
                            "Jack", "Jack"]
            
        for card in self.round_cards:
            if card == "King":
                card_dict["King"] += 1
            elif card == "Queen":
                card_dict["Queen"] += 1
            elif card == "Ace":
                card_dict["Ace"] += 1
            elif card == "Jack":
                card_dict["Jack"] += 1

        return card_dict

def card_shuffle(Deck, Player):
    card_count = len(Deck.round_cards)
    count = 0
    if card_count == 10:
        while count != 5 and Deck.round_cards != []:
            count += 1
            random_card = random.randrange(len(Deck.round_cards))
            card = Deck.round_cards.pop(random_card)
            Player.player_cards.append(card)
    else:
        while count != 7 and Deck.round_cards != []:
            count += 1
            random_card = random.randrange(len(Deck.round_cards))
            card = Deck.round_cards.pop(random_card)
            Player.player_cards.append(card)
    
      
        

def card_show():
    pass

