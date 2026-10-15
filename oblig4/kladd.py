def player_draw_card_from_deck():
    def check_ace_value():
        if drawn_card.value == 11 and sum_hand + drawn_card <= 21:
            player_hand.append(drawn_card)
            active_deck.remove(drawn_card)
        elif drawn_card.value == 11 and sum_hand + drawn_card > 21:
            active_deck.remove(drawn_card)
            setattr(drawn_card, drawn_card.value, 1)
            player_hand.append(drawn_card)

    drawn_card = random.choice(active_deck)
    active_deck.remove(drawn_card)
    player_hand.append(drawn_card)
    sum_hand = sum(player_hand)

    print(f"You draw {drawn_card}.\nYour hand is now {player_hand}")
    print(f"total sum of hand: {sum_hand}")
    return sum_hand

player_hand = []
active_deck = []
