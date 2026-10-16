from mimetypes import init

from card_handler import *

class Player:
    def __init__(self, chips, bet):
        self.chips = chips
        self.bet = bet
        self.hand = Hand()

    def chip_handler(self, bust, push, win, bet, chips):
        total_chips = 1000








class Dealer:
    def __init__(self):
        self.hand = Hand()

    def dealer_add_to_hand(self, card):
        if not self.hand.hand:
            print(f"Dealer draws a card, face up.\n{card.type}")
        else:
            print("Dealer draws a card, face down")
        self.hand.add_card_to_hand(card)








