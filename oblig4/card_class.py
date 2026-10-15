import random
class Card:
    def __init__(self, type, value, hand):
        self.type = type
        self.value = value
        self.hand = []

    def __repr__(self):
        return f"{self.type}"

    def __add__(self, other):
        return self.value + other.value

    def __radd__(self, other):
        return self.value + other





#def ace_value_check(self):



