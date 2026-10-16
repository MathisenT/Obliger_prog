from mimetypes import init

from card_handler import *

class Player:
    def __init__(self, chips, bet):
        self.chips = chips
        self.bet = bet
        self.hand = Hand()




class Dealer:
    def __init__(self, type, value):
        self.hand = Hand()
        self.card = Card(type, value)

    def dealer_add_to_hand(self, card):
        self.hand.add_card_to_hand(card)

    def dealer_show_hand(self, card):
        if sum(self.hand.get_hand_sum()) == 0:
            print(f"Dealer draws a card, face up.\n{card.type}")






