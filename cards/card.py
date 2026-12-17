import random

class GameCard():
    def __init__(self, card):
        self.face_value = card

    def __str__(self):
        """ Returns a GameCard's face_value. Used to help print them out as
        strings rather than addresses.
        
        Author: Juan Hernandez-Diaz

        Technique: 14
        """
        
        return self.face_value
    
class Deck:
    def __init__(self):
        """ Initializing attributes for the Deck class.
        - round_cards: An empty list that represents the cards that are
        available in a round. The length of the list can either be 10 or 14.
        - turn_cards: An empty list that gets updated every time a player
        places down a card or multiple of them. It gets reset when
        a different player decides to place down a card.
        - table_card - A GameCard object that decides the type of card
        that should ideally be placed down in a round. It can never
        be a "Jack" card and by default, it is set to a "King".
        """

        self.round_cards = []
        self.turn_cards = []
        self.table_card = GameCard("King")

    @property
    def card_count(self):
        """ A decorator, card_count makes it so that the length of
        turn_cards is returned. The decorator helps makes the
        the actual list isn't affected.

        Return:
        - The length of the turn_cards attribute.
        """

        return len(self.turn_cards)
        
    def card_check(self, caller, player):
        """
        Checks whether the cards placed during the previous
        turn match the current table card
        
        Jacks are wildcards and are always valid

        Args:
            caller: The player making the callout
            player: The player being called out

        Returns:
            The player who should receive punishment

        Author: Vihaan Choudhary
        """

        for card in self.turn_cards:
            if (
                card.face_value != self.table_card.face_value
                and card.face_value != "Jack"
            ):
                return player

        return caller

    def deal(self, player):
        """ This method adds cards to a Player's player_cards attribute, which
        changes depending on the amount of total cards in a round.
        
        Args:
        - player: A Player object.
        
        Returns:
        - The player's player_cards attribute.
        
        Author: Juan Hernandez-Diaz
        """
        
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
        """ This method shows the ammount of cards and what cards
        were placed down by a player.

        Returns:
        - result: A dictionary that highlights what cards and
        their amounts were placed down by a player.

        Behavior
        - The method prints result.
        """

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
        """ This method randomly selects a card to be the table_card attribute
        in a game. All cards except the Jack card can be table cards.
        
        Args: None
        Behavior: Sets the table_card attribute of the Deck class from a random
        choice of the cards list.
        
        Author: Juan Hernandez-Diaz
        """
        
        cards = ["King", "Queen", "Ace"]
        self.table_card = GameCard(random.choice(cards))
        