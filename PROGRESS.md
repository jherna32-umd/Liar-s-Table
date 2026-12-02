12/01/26 

Currently, the code can build the card pool for a round in-game, select a table card, deal a hand to the user, and format placed cards. Other methods have yet to be completed in other files and the game cannot be played yet.

In the card.py file, the card_shuffle method in the Deck class is a current example of game logic that works as it deals a hand to the user.

However, like said previously, the game cannot be demonstrated because no file calls any command at the moment. The main.py file just has methods defined.

Vihaan Choudhary
Created cards.json to externally store card value and quantities for both kinds of decks.
Implemented create_cards() in data.py to load JSON data, validate card quantities, and create GameCard objects.
Implemented the bluff detection functionality of card_check() in the Deck class.
Used with statements and JSON file handling(two required techniques).
Tested the 10 card deck and 3 bluff detection scenarious, inclduing Jack wildcards.
Remaining work:
Added punishment system in players.py and added it to the card_check function in card.py. Also added lose method to player that works to complete punishment function. 
Caden Wells
add the card dealing system

Juan Hernandez-Diaz
Finished most of the card.py file (excluding card_check method), which handles different cards and decks and actions that use those cards and decks.
Created the Player class and Computer subclass in players.py (only established their __init__ methods).
Created main.py and established the game_start_info and round_turn methods.
Created gamehandle.py, unfinished.
Next tasks:
Work on methods in gamehandle.py

Priorities
1. Finish methods in main.py to make the game playable.
2. Complete methods in gamehandle.py.
3. Finish the Computer class in players.py, focusing primarily on the decide_move method and the computer's risk algorithm.

Currently, our group does not have a blocker.