from .card import Card

class Hand:
    def __init__(self):
        self.hand = []

    def add_card_to_hand(self, card):
        self.hand.append(card)

    def get_hand_sum(self):
        for cards in self.hand:
            if "ace" in cards.type:
                if sum(self.hand) > 21 and cards.value == 11:
                    cards.value = 1
        return sum(self.hand)

    def calculate_hand_value(self):
        for cards in self.hand:
            if "ace" in cards.type:
                if sum(self.hand) > 21 and cards.value == 11:
                    cards.value = 1

        return sum(self.hand)
