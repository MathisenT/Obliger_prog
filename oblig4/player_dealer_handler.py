
from card_handler import *

class Player:
    def __init__(self, user_input):
        self.chips = user_input
        self.playerhand = Hand()

    def show_hand(self):
        cascade_iterations = 0
        for card in self.playerhand.hand:
            cascade_iterations += 1
            cascade = "\t"
            cascade = cascade * cascade_iterations
            print(f"{cascade}{card}")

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

    def dealer_add_to_hand(self, card):
        if not self.dealerhand.hand:
            print(f"Dealer draws a card, face up.\n{card.type}")
        else:
            print("Dealer draws a card, face down")
        self.dealerhand.add_card_to_hand(card)



    def get_dealer_hand(self):
        return sum(self.dealerhand.hand)

