from card import GameCard, Deck
import players
import random
import gamehandle as gh

def game_intro():
    """ This method is used to present the rules of Liar's Table to the user.
    
    Args: None
    Behavior: Prints out multiple lines explaining how the game works. It
    also accepts user input of the Enter button so the player can read along
    line by line.
    
    Author: Juan Hernandez-Diaz
    """
    
    print("Welcome to Liar's Table!")
    print(
        "Before we start, you should first know the rules.\nWhen you see" +
          " (*), press Enter to continue.\n(*)"
    )
    input("")
    print(
        "You and a computer opponent take turns placing down cards. The goal" +
        " is to be the last player standing.\n(*)"
    )
    input("")
    print(
        "In each round, a table card is chosen and players can place 1 or" +
        " more cards. The cards can either match the table card or not.\n" +
        "The table card can be a King, Queen, or Ace.\n(*)"
    )
    input("")
    print(
        "Jacks can never be the table card, but they can count as matching" +
        " them, so they are safe to place.\n(*)"
    )
    input("")
    print(
        "After a player has placed down a card, the other player can call" +
        " them out. If the player being called out did not place down a card" +
        "\nthat matched or that isn't a Jack, they get punished.\n" +
        "If the cards are right, however, then the player who called out"+
        " gets punished.\n(*)"
    )
    input("")
    print(
        "The computer has its own decision algorithm that helps it make" +
        " moves.\n(*)"
    )
    input("")
    print("When you are ready, press Enter to start the game.\n(*)")
    input("")

def game_start_info(
    table_card: GameCard, deck: Deck, card_hand, player_starting
    ):
    """ This method gives the user information about the game when they start
    playing. This information consists of the table card, the amount of total
    cards that can be played in a round, the cards in the user's hand, and
    the plyaer who gets to start the game.
    
    Args:
    - table_card: A GameCard object whose face_value attribute it used to set
      the type of card allowed to be played.
    - deck: A Deck object that is used in printing out the amount of cards in
      the initial round. The attribute is given from the __str__ method
      in the GameCard class.
    - card_hand: A list of GameCard objects whose face_value attributes
      are used to give info about the user's hand. The attribute is given
      from the __str__ method in the GameCard class.
    - player_starting: A string value, telling the user if it is their turn or
      the computer opponent's turn at the initial start of the game.
    
    Author: Juan Hernandez-Diaz
    """
    
    table = f"Table card: {table_card.face_value}"
    selection = f"Amount of Total Cards: {len(deck.round_cards) * 2}"
    
    hand = []
    for card in card_hand:
        hand.append(str(card))
        
    player_hand = f"Your hand: {hand}"
    starter = f"Starting Player: {player_starting}\n"
    result = table + "\n" + selection + "\n" + player_hand + "\n" + starter
    
    print(result)

def round_turn(Player, table_card, card_hand, computer_card_amount):
    """ This method prints out different pieces of information each round of the game.

    Args
    - Player: A Player class object (can also be Computer), used to indicate
    whose turn it is.
    - table_card: The card that should ideally be placed down on in the round.
    - card_hand: A list of GameCard objects that show the user what cards they have.
    - computer_card_amount: An integer that represents how many cards the computer
    has left.

    Behavior:
    - Prints out the pieces of information to the user.
    """

    player_turn = f"{Player}'s turn"
    table = f"Table card: {table_card}"
    hand = f"Your hand: {card_hand}"
    comp_cards = f"Computer's cards: {computer_card_amount}"
    result = player_turn + "\n" + table + "\n" + hand + "\n" + comp_cards
    
    print(result)
    
def main():
    """ This method creates the interface for the game.
    
    Args: None
    Behavior:
    - Creation of multiple variables and calling methods from imported files.
    
    Author: Juan Hernandez-Diaz
    """
    
    game_intro()
    
    user = players.Player()
    computer = players.Computer()
    middle = None

    round_count = 1
    
    while user.eliminated != True and computer.eliminated != True:
        player_start_num = random.randint(1,2)
        if player_start_num == 1:
            current_player = user
            other = computer
        else:
            current_player = computer
            other = user
        if current_player == user:
            player = "You"
        else:
            player = "Computer"
        user.player_cards = []
        computer.player_cards = []    
        deck = gh.round_start()
        game_start_info(deck.table_card, deck, deck.deal(user), player)
        deck.deal(computer)
        turn = 1

        while True:
            if current_player == user:
                result = user.round_turn(turn, deck)
            else:
                result = computer.round_turn(turn, deck)

            print("\n")

            if result == "callout":
                deck.card_show()
                punished_player = deck.card_check(current_player, other)
                players.punishment(punished_player)
                break

            # Handle a player running out of cards
            if len(current_player.player_cards) == 0:

                if current_player == user:
                    print("You have placed all your cards!")

                    decision = computer.decide_move(
                        computer.player_cards,
                        deck.table_card,
                        5,
                        computer.choice_list,
                        deck.card_count
                    )

                    if decision == "callout":
                        computer.callout()
                        deck.card_show()
                        punished_player = deck.card_check(computer, user)
                        players.punishment(punished_player)

                else:
                    print("The computer has placed all its cards!")
                    print("You have one final opportunity to call it out.")

                    if user.callout() == "callout":
                        deck.card_show()
                        punished_player = deck.card_check(user, computer)
                        players.punishment(punished_player)

                print("Round over!\n")
                break

            middle = current_player
            current_player = other
            other = middle
            turn += 1

        round_count += 1

if __name__ == "__main__":
    main()