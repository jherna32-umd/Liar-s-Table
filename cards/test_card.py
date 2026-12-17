import pytest
import card
import players

# First test: Checking if cards match the table_card.
def test_card_check_correct_cards():
    """ This method tests for the caller to be punished when
    correct cards and/or Jacks are placed down and the callout
    is wrong. Correct cards match the table card. The table
    card in this case is "King" by default, so the caller
    gets returned. In the game, the return would be passed
    onto the punishment method.
    """

    deck = card.Deck()
    king = card.GameCard("King")
    jack = card.GameCard("Jack")
    deck.turn_cards = [king, jack]
    p1 = players.Player()
    p2 = players.Computer()
    result = deck.card_check(p1, p2)
    assert result == p1

# First test continued: Testing if the cards do not match
# the table card.
def test_card_check_incorrect_cards():
    """ This method tests for the player being called out
    to be punished when incorrect cards and the callout
    is right. Correct cards match the table card. The table
    card in this case is "Queen", and since a "King" was
    placed, the player being called out gets returned.
    In the game, the return would be passed onto the
    punishment method.
    """

    deck = card.Deck()
    king = card.GameCard("King")
    queen = card.GameCard("Queen")
    deck.table_card = queen
    deck.turn_cards = [king]
    p1 = players.Player()
    p2 = players.Computer()
    result = deck.card_check(p1, p2)
    assert result == p2

# Second test: Testing the values of the place_cards method
# and to see if the turn_cards attribute of the Deck class
# is properly updated.
def test_place_cards():
    """ This method tests that a card was successfully placed if
    the card selected to be placed down matched the card that was
    in the p1 object's hand and that the turn_cards attribute in
    the deck object gets updated to reflect that placement. In
    the game, the player's decisions involving placing cards and
    the result of that can be used for the punishment method to
    see if the card(s) being placed down match the table card.
    """

    deck = card.Deck()
    p1 = players.Player()
    king = card.GameCard("King")
    p1.player_cards = [king]

    result = p1.place_cards("King", deck)
    assert result == "place"
    assert deck.turn_cards == [king]