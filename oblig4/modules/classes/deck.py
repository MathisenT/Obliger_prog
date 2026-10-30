import json
import random
from pathlib import Path
from .card import Card

# Deck klasse som importerer Card objekter gjennom å iterere en json fil
class Deck:
    def __init__(self):
        self.deck = []
        json_path = Path(__file__).resolve().parent.parent / "deck_of_cards.json"

        with open(json_path, "r") as file:
            data = json.load(file)
        for element in data:
            self.deck.append(Card(element, data[element]))

    # Trekker et kort fra kortstokken
    def draw_card_from_deck(self):
        return self.deck.pop()

    # Shuffle metode
    def shuffle_deck(self):
        random.shuffle(self.deck)