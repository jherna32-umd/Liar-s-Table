def game_start_info(table_card, card_selection, card_hand, player_starting):
    table = f"Table card: {table_card}"
    selection = f"Amount of Cards: {card_selection}"
    hand = f"Your hand: {card_hand}"
    starter = f"Starting Player: {player_starting}"
    result = table + "\n" + selection + "\n" + hand + "\n" + starter
    print(result)

def round_turn(Player, card_hand, computer_card_amount, table_card):
    player_turn = f"{Player}'s turn"
    table = f"Table card: {table_card}"
    hand = f"Your hand: {card_hand}"
    comp_cards = f"Computer's cards: {computer_card_amount}"
    result = player_turn + "\n" + table + "\n" + hand + "\n" + comp_cards
    print(result)
    
def round_callout():
    pass

def round_punishment():
    pass
 
def game_end():
    pass

def main():
    pass