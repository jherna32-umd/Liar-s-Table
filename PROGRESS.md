12/01/26 
i worked on the place_cards() function in players.py. this function removes 
the cards a player chooses to play from their hands. I also tested it to nmake sure 
it was correct and it worked. I also work on the callout() function and made sure 
the cards a player puts dowm are added to the table. Hopefully it works guys!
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
