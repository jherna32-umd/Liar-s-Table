import data

def round_start():
    game_deck = data.create_cards("cards.json")
    game_deck.table_card_select()
    return game_deck