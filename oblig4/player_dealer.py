from card_handler import *

class Player:
    def __init__(self, chips, bet):
        self.chips = chips
        self.bet = bet
        self.hand = Hand()


class Dealer:
    def __init__(self):
        self.hand = Hand()



