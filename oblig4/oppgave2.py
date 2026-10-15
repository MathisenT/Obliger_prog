import random
import json
# opprett liste med kortstokk

deck_of_cards = {
    "one of hearts": 1, "one of clubs": 1, "one of spades": 1, "one of diamonds": 1,
    "two of hearts": 2, "two of clubs": 2, "two of spades": 2, "two of diamonds": 2,
    "tree of hearts": 3, "tree of clubs": 3, "tree of spades": 3, "tree of diamonds": 3,
    "four of hearts": 4, "four of clubs": 4, "four of spades": 4, "four of diamonds": 4,
    "five of hearts": 5, "five of clubs": 5, "five of spades": 5, "five of diamonds": 5,
    "six of hearts": 6, "six of clubs": 6, "six of spades": 6, "six of diamonds": 6,
    "seven of hearts": 7, "seven of clubs": 7, "seven of spades": 7, "seven of diamonds": 7,
    "eight of hearts": 8, "eight of clubs": 8, "eight of spades": 8, "eight of diamonds": 8,
    "nine of hearts": 9, "nine of clubs": 9, "nine of spades": 9, "nine of diamonds": 9,
    "ten of hearts": 10, "ten of clubs": 10, "ten of spades": 10, "ten of diamonds": 10,
    "jack of hearts": 10, "jack of clubs": 10, "jack of spades": 10, "jack of diamonds": 10,
    "queen of hearts": 10, "queen of clubs": 10, "queen of spades": 10, "queen of diamonds": 10,
    "king of hearts": 10, "king of clubs": 10, "king of spades": 10, "king of diamonds": 10,
    "ace of hearts": 11, "ace of clubs": 11, "ace of spades": 11, "ace of diamonds": 11
}

def draw_from_deck():
    drawn_random_card = random.choice(list(active_deck.items()))
    card_face = str(drawn_random_card[0])
    card_value = drawn_random_card[1]
    drawn_card = {card_face: card_value}
    #for cards in active_deck:
    #    if card_face in cards:
    #        active_deck.remove(cards)
    # active_deck.remove(card_face)

    return drawn_random_card



# ------------------------------------------------------------------------------
# ------------------------------------------------------------------------------

while True:
    active_deck = deck_of_cards.copy()
    hand = []

    hand.append(draw_from_deck())
    print(hand)

    hand.append(draw_from_deck())
    print(hand)

    removed_from_deck = active_deck.pop(draw_from_deck())

    break

# opprett midligertidig liste for bruk i spill

# spillet starter. sett spillers chips verdi, be om input for bet.

# shuffle kort, trekk to kort til spiller og dealer. disse blir trekt fra listen

# vis en av kortene til dealer

# vis begge spillerens kort

# hvis initielle trekning ikke gir blackjack, hit eller stand.
