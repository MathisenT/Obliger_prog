from .hand import Hand

class Player:
    def __init__(self, user_input):
        self.chips = user_input
        self.playerhand = Hand()

    # Printer spillers hånd, pent formatert
    def show_hand(self):
        cascade_iterations = -1
        print(f"PLAYER\t\t\t\t\tTotal:{self.get_player_hand()}")
        for card in self.playerhand.hand:
            cascade_iterations += 1
            cascade = "\t"
            cascade = cascade * cascade_iterations
            print(f"{cascade}{card}")

    # Få sum av hånd
    def get_player_hand(self):
        return self.playerhand.get_hand_sum()

    # Bet metode, med paramter for all in.
    # Metoden fjerner også bet sum fra spillers chips
    def bet(self, bet, all_in=False):
        if all_in:
            player_bet = self.chips
            self.chips -= player_bet

        else:
            self.chips -= bet

        return self.chips

    # Tar kortstokken som argument, og legger til et kort i hånden.
    def hit(self, deck):
        card = deck.draw_card_from_deck()
        self.playerhand.add_card_to_hand(card)
        return card

    # Tømmer hånden
    def new_round(self):
        self.playerhand.hand.clear()