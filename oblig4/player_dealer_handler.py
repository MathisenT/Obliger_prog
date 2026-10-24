from turtledemo.round_dance import stop

from card_handler import *

class Player:
    def __init__(self, user_input):
        self.chips = user_input
        self.playerhand = Hand()

    def show_hand(self):
        cascade_iterations = -1
        print(f"PLAYER\t\t\t\t\tTotal:{self.get_player_hand()}")
        for card in self.playerhand.hand:
            cascade_iterations += 1
            cascade = "\t"
            cascade = cascade * cascade_iterations
            print(f"{cascade}{card}")

    def get_player_hand(self):
        if self.playerhand.hand[0] + self.playerhand.hand[1] == 21:
            return "BLACKJACK"
        else:
            return sum(self.playerhand.hand)

    def bet(self, bet, all_in=False):
        if all_in:
            player_bet = self.chips
            self.chips -= player_bet

        else:
            self.chips -= bet

        return self.chips

    def hit(self, deck):
        card = deck.draw_card_from_deck()
        self.playerhand.add_card_to_hand(card)
        return card




class Dealer:
    def __init__(self):
        self.dealerhand = Hand()

    def add_to_hand(self, deck):
        card = deck.draw_card_from_deck()
        self.dealerhand.add_card_to_hand(card)
        return card

    def show_dealer_hand(self):
        cascade_iterations = -1
        print(f"DEALER\t\t\t\t\tTOTAL: {self.get_dealer_hand()}")
        for card in self.dealerhand.hand:
            cascade_iterations += 1
            cascade = "\t"
            cascade = cascade * cascade_iterations
            print(f"{cascade}{card}")

    def show_dealer_hand_start(self):
        cascade_iterations = 0
        print(f"DEALER\t\t\t\t\tVisible: {self.dealerhand.hand[1].value}")
        print("[card face down]")
        for card in self.dealerhand.hand[1:]:
            cascade_iterations += 1
            cascade = "\t"
            cascade = cascade * cascade_iterations
            print(f"{cascade}{card}")

    def get_dealer_hand(self):
        return sum(self.dealerhand.hand)

    def get_dealer_hand_start(self):
        return sum(self.dealerhand.hand[1:])

