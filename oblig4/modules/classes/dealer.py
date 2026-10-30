from .hand import Hand

class Dealer:
    def __init__(self):
        self.dealerhand = Hand()
        # Oppretter et Hand objekt i Dealer objektet.

    # Legger et kort til i hånden
    def add_to_hand(self, deck):
        card = deck.draw_card_from_deck()
        self.dealerhand.add_card_to_hand(card)
        return card

    # Metode for å printe hånden, pent formatert.
    def show_dealer_hand(self):
        cascade_iterations = -1
        print(f"DEALER\t\t\t\t\tTOTAL: {self.get_dealer_hand()}")
        for card in self.dealerhand.hand:
            cascade_iterations += 1
            cascade = "\t"
            cascade = cascade * cascade_iterations
            print(f"{cascade}{card}")

    # Metode for å bare vise det andre kortet dealer trekker når spillet starter.
    def show_dealer_hand_start(self):
        cascade_iterations = 0
        print(f"DEALER\t\t\t\t\tVisible: {self.dealerhand.hand[1].value}")
        print("[card face down]")
        for card in self.dealerhand.hand[1:]:
            cascade_iterations += 1
            cascade = "\t"
            cascade = cascade * cascade_iterations
            print(f"{cascade}{card}")

    # Få verdi av hånden
    def get_dealer_hand(self):
        return self.dealerhand.get_hand_sum()

    # Tømmer hånden for ny runde.
    def new_round(self):
        self.dealerhand.hand.clear()