import random
from throwaway.card_class import Card
import json


deck = []
with open('../oblig4/modules/deck_of_cards.json', 'r') as file:
    data = json.load(file)
    for element in data:
        deck.append(Card(element, data[element]))



def player_draw_card_from_deck():
    def check_ace_value():
        if drawn_card.value == 11 and sum_hand + drawn_card <= 21:
            player_hand.append(drawn_card)
            active_deck.remove(drawn_card)
            print("FUNKER FUNKER FUNKER FUNKER FUNKER")
        elif drawn_card.value == 11 and sum_hand + drawn_card > 21:
            active_deck.remove(drawn_card)
            setattr(drawn_card, "value", 1)
            player_hand.append(drawn_card)
            print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! DET FUNKER !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        else:
            active_deck.remove(drawn_card)
            player_hand.append(drawn_card)

# OPRETTE FLERE OBJEKTER FRA KLASSEN INNE I FUNKSJONEN??
# EN GETTER FOR Å HENTE UT VERDI PÅ HÅND, KANSKJE??

    drawn_card = random.choice(active_deck)
    sum_hand = sum(player_hand)
    check_ace_value()


    print(f"You draw {drawn_card}.\nYour hand is now {player_hand}")
    print(f"total sum of hand: {sum_hand}")
    return sum_hand

def dealer_draw_card_from_deck():
    drawn_card = random.choice(active_deck)
    dealer_hand.append(drawn_card)
    active_deck.remove(drawn_card)
    sum_hand = sum(dealer_hand)
    print('Dealer draws a card,')
    return sum_hand

active_deck = deck.copy()
player_hand = []
dealer_hand = []

player_draw_card_from_deck()
player_draw_card_from_deck()
player_draw_card_from_deck()
player_draw_card_from_deck()
player_draw_card_from_deck()
player_draw_card_from_deck()
player_draw_card_from_deck()

#dealer_draw_card_from_deck()
#dealer_draw_card_from_deck()



show_hand = player_draw_card_from_deck()
print(show_hand)
print(show_hand)
print(show_hand)
print(show_hand)


def show_dealer_hand_start(self):
    cascade_iterations = 1
    print("Dealer hand:")
    print("\tCARD FACE DOWN")
    for card in self.dealerhand.hand[1:]:
        cascade_iterations += 1
        cascade = "\t"
        cascade = cascade * cascade_iterations
        print(f"{cascade}{card}")