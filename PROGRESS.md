12/01/26 

Currently, the code can build the card pool for a round in-game, select a table card, deal a hand to the user, and format placed cards. Other methods have yet to be completed in other files and the game cannot be played yet.

In the card.py file, the card_shuffle method in the Deck class is a current example of game logic that works as it deals a hand to the user.

However, like said previously, the game cannot be demonstrated because no file calls any command at the moment. The main.py file just has methods defined.

Vihaan Choudhary
Created cards.json to externally store card value and quantities for both kinds of decks.
Implemented create_cards() in data.py to load JSON data, validate card quantities, and create GameCard objects.
Implemented the bluff detection functionality of card_check() in the Deck class.
Used with statements and JSON file handling(two required techniques).
Tested the 10 card deck and 3 bluff detection scenarios, including Jack wildcards.
Remaining work:
add the punishment system to card_check()
add the card dealing system

Juan Hernandez-Diaz
Finished most of the card.py file (excluding card_check method), which handles different cards and decks and actions that use those cards and decks.
Created the Player class and Computer subclass in players.py (only established their __init__ methods).
Created main.py and established the game_start_info and round_turn methods.
Created gamehandle.py, unfinished.
Next tasks:
Work on methods in gamehandle.py

Caden Wells
Added a punishment function that runs the wheel and eliminates players if their chosen number.
Players are automatically eliminated if only one number remains
Added Lose method to player class to help run punishment function
Remaining Work: Help add punishment system to card_check()
Work on compiuter_decidemove()


Darwin garcia
Worked on the place_cards() function in players.py. This function removes the cards a player chooses to play from their hand. I also tested the function to make sure it worked correctly. I also started working on the callout() function, which lets a player call out the opponent for lying. The function currently prints a message when the opponent is called out. The full callout feature is not finished yet. 
Remaining work:
Work on the callout () function to connect card checking system  

Priorities
1. Finish methods in main.py to make the game playable.
2. Complete methods in gamehandle.py.
3. Finish the Computer class in players.py, focusing primarily on the decide_move method and the computer's risk algorithm.

Currently, our group does not have a blocker. We do not need and are not waiting on any external files and can finish our project without any major obstacles.