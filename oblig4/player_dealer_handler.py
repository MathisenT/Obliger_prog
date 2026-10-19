
from card_handler import *

class Player:
    def __init__(self, user_input):
        self.chips = user_input
        self.hand = Hand()

    def bet(self, bet, all_in=False):
        if all_in:
            player_bet = self.chips
            self.chips -= player_bet



        else:
            while True:
                player_bet = input("How much do you wish to bet?")
                if player_bet.isdigit():
                    player_bet = int(player_bet)
                else:
                    print("Bet must be a number.")
                    continue

                if player_bet > self.chips:
                    print(f"Bet is too big.\nAvailable chips: {self.chips}")
                    continue

                elif player_bet == 0:
                    print("Bet can't be zero.")
                    continue

                elif player_bet > 0:
                    break
            self.chips -= player_bet

        return player_bet

    def hit(self, deck):
        self.hand.add_card_to_hand(deck.draw_card_from_deck())



class Dealer:
    def __init__(self):
        self.hand = Hand()

    def dealer_add_to_hand(self, card):
        if not self.hand.hand:
            print(f"Dealer draws a card, face up.\n{card.type}")
        else:
            print("Dealer draws a card, face down")
        self.hand.add_card_to_hand(card)




    def get_dealer_hand(self):
        return sum(self.hand.hand)



