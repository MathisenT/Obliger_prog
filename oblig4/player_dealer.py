from card_handler import *

class Player:
    def __init__(self, chips, bet):
        self.chips = chips
        self.bet = bet
        self.hand = Hand()




class Dealer:
    def __init__(self):
        self.hand = Hand()

    def dealer_add_to_hand(self):
        self.hand.add_card_to_hand(self)

    def dealer_show_hand(self):
        if sum(self.hand.get_hand_sum()) == 0:






