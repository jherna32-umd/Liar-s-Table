from card import GameCard, Deck
import players
import random
import gamehandle as gh

def game_intro():
    print("Welcome to Liar's Table!")
    print(
        "Before we start, you should first know the rules.\nWhen you see" +
          " (*), press Enter to continue.\n(*)"
    )
    input("")
    print(
        "In every round of Liar’s Table, a specific card is chosen for" + 
          " players to put down.\n(*)"
    )
    input("")
    print(
        "The players can decide to place down" +
        " cards of that type or other types of cards that do not match.\n(*)"
    )
    input("")
    print(
        "In this version, there are two players: you and a computer" +
        " opponent. The goal of the player is to be the last" +
        " one standing\nand not be eliminated.\n(*)"
    )
    input("")
    print(
        "These are the rules of Liar's Table. Your opponent will be a" +
        " computer opponent. The computer has its own" +
        " decision algorithm\nthat helps it make moves.\n(*)"
    )
    input("")
    print("When you are ready, press Enter to start the game.\n(*)")
    input("")

def game_start_info(
    table_card: GameCard, deck: Deck, card_hand, player_starting
    ):
    table = f"Table card: {table_card.face_value}"
    selection = f"Amount of Total Cards: {len(deck.round_cards) * 2}"
    
    hand = []
    for card in card_hand:
        hand.append(card.face_value)
        
    player_hand = f"Your hand: {hand}"
    starter = f"Starting Player: {player_starting}"
    result = table + "\n" + selection + "\n" + player_hand + "\n" + starter
    
    print(result)

def round_turn(Player, table_card, card_hand, computer_card_amount):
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
    deck = gh.round_start()
    
    player_start_num = random.randint(1,2)
    if player_start_num == 1:
        starting_player = "You"
    else:
        starting_player = "Computer"
        
    game_start_info(deck.table_card, deck, deck.deal(user), starting_player)
    
    turn = 1
    if starting_player == "You":
        user.round_turn(turn, deck)

if __name__ == "__main__":
    main()