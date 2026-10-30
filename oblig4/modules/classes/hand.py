from .card import Card

# Hand klasse. Objekt med tom liste
class Hand:
    def __init__(self):
        self.hand = []

    # Tar et kort som argument, og legger til i Hand listen
    def add_card_to_hand(self, card):
        self.hand.append(card)


    # Få sum av hånden.
    # Gjør også om verdien til ess dersom fordelaktig.
    def get_hand_sum(self):
        for cards in self.hand:
            if "ace" in cards.type:
                if sum(self.hand) > 21 and cards.value == 11:
                    cards.value = 1
        return sum(self.hand)

    # Tror denne er overflødig
    def calculate_hand_value(self):
        for cards in self.hand:
            if "ace" in cards.type:
                if sum(self.hand) > 21 and cards.value == 11:
                    cards.value = 1
        return sum(self.hand)
