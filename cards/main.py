import card
import players
import gamehandle as gh

def game_intro():
    print("Welcome to Liar's Table!")
    print("Before we start, you should first know the rules.\nWhen you see (*), press Enter to continue.\n(*)")
    input("")
    print("In every round of Liar’s Table, a specific card is chosen for players to put down.\n(*)")
    input("")
    print(
        "In this version, there are two players: the user and a computer opponent. The players can decide to place down" +
        " cards of that type or other types of cards that do not match.\n(*)"
    )
    input("")
    print("The goal of the player is to be the last one standing and not be eliminated.\n(*)")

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
    game_intro()
    user = players.Player()
    computer = players.Computer()

if __name__ == "__main__":
    main()