class Card:
    def __init__(self, type, value):
        self.type = type
        self.value = value

# Print returner bare str verdien i objektet.
    def __repr__(self):
        return self.type

# Dersom to objekter plusses, brukes kun .value attributtet
    def __add__(self, other):
        return self.value + other.value

# reverse add for at Card objektene skal kunne brukes i f.eks liste summering.
    def __radd__(self, other):
        return self.value + other