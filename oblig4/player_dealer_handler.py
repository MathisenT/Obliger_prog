from mimetypes import init

from card_handler import *

class Player:
    def __init__(self):
        self.chips = input("What is the total value of your chips?: ")
        while True:
            if self.chips.isdigit():
                self.chips = int(self.chips)
                break
            self.chips = input("Value must be a number. Try again: ")

        self.hand = Hand()

    def bet(self, all_in=False):
        if not all_in:
            player_bet = input("How much do you wish to bet?")
            while True:
                if int(player_bet) and player_bet > 0:
                    player_bet = int(player_bet)
                    break
                else:
                    if int(player_bet) < 0:
                        player_bet = input(f"Bet is too big.\nAvailable chips: {self.chips}")

                player_bet = input("Bet must be a number. Try again: ")
            self.chips = self.chips - player_bet

        else:
            player_bet = self.chips
            self.chips = self.chips - player_bet

        return player_bet









class Dealer:
    def __init__(self):
        self.hand = Hand()

    def dealer_add_to_hand(self, card):
        if not self.hand.hand:
            print(f"Dealer draws a card, face up.\n{card.type}")
        else:
            print("Dealer draws a card, face down")
        self.hand.add_card_to_hand(card)








