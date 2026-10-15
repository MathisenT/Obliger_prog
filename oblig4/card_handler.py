import json
import random

class Deck:
    def __init__(self):
        self.deck = []
        with open("deck_of_cards.json", "r") as file:
            data = json.load(file)
        for element in data:
            self.deck.append(Card(element, data[element]))

    def draw(self):
        return self.deck.pop()

    def shuffle(self):
        random.shuffle(self.deck)


class Card:
    def __init__(self, type, value):
        self.type = type
        self.value = value

    def __repr__(self):
        return self.value

    def __add__(self, other):
        return self.value + other.value

    def __radd__(self, other):
        return self.value + other


class Hand:
    def __init__(self):
        self.hand = []

    def add_card_to_hand(self, card):
        self.hand.append(card)


    def calculate_hand_value(self):
        for cards in self.hand:
            if "ace" in cards.type:
                if sum(self.hand) > 21 and cards.value == 11:
                    cards.value = 1

        return sum(self.hand)

    def calculate_ace_value(self, card):
        if card == 11 and sum(self.hand) + card >= 21:


