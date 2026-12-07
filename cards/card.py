import random

class GameCard():
    def __init__(self, card):
        self.face_value = card

class Deck:
    def __init__(self):
        self.round_cards = []
        self.turn_cards = []
        self.table_card = GameCard("King")
        
    def card_check(self, caller, player):
            """
            Checks whether the cards placed on the table are valid
            and returns the player who should receive punishment/
            
            Author: Vihaan Choudhary
            """
            
            for card in self.turn_cards:
                if (
                    card.face_value != self.table_card.face_value and 
                    card.face_value != "Jack"
                ):
                    return player
                
            return caller

    def deal(self, player):
        card_count = len(self.round_cards)
        count = 0
        if card_count == 10:
            while count != 5 and self.round_cards != []:
                count += 1
                random_card = random.randrange(len(self.round_cards))
                card = self.round_cards.pop(random_card)
                player.player_cards.append(card)
        else:
            while count != 7 and self.round_cards != []:
                count += 1
                random_card = random.randrange(len(self.round_cards))
                card = self.round_cards.pop(random_card)
                player.player_cards.append(card)
        return player.player_cards

    def card_show(self):
        cards = {"King": 0, "Queen": 0, "Ace": 0, "Jack": 0}
        for card in self.turn_cards:
            if card.face_value == "King":
                cards["King"] += 1
            elif card.face_value == "Queen":
                cards["Queen"] += 1
            elif card.face_value == "Ace":
                cards["Ace"] += 1
            elif card.face_value == "Jack":
                cards["Jack"] += 1

        result = "Placed cards: "
        listed_cards = []
        for face, value in cards.items():
            if value > 0:
                if value > 1:
                    placed = f"{value} {face}s"
                else:
                    placed = f"{value} {face}"
                listed_cards.append(placed)
        placed_all = ", ".join(listed_cards)
        result += placed_all
        print(result)
        return result

    def table_card_select(self):
        cards = ["King", "Queen", "Ace"]
        self.table_card = GameCard(random.choice(cards))
        
    def card_selection(self):
        choice = random.randint(3, 4)
        card_dict = {"King": 0, "Queen": 0, "Ace": 0, "Jack": 0}
        if choice == 3:
            self.round_cards = [
                "King", "King", "King", "Queen", "Queen", "Queen", "Ace", 
                "Ace", "Ace", "Jack"
            ]
        else:
            self.round_cards = [
                "King", "King", "King", "King", "Queen", "Queen", "Queen", 
                "Queen", "Ace", "Ace", "Ace", "Ace", "Jack", "Jack"
            ]
            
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