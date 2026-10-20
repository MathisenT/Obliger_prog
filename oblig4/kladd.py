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

"""while True:
    player_bet = input("How much do you wish to bet?")
    if player_bet.isdigit():
        player_bet = int(player_bet)
    else:
        print("Bet must be a number.")
        continue

    if player_bet > self.chips:
        print(f"Bet is too big.\nAvailable chips: {self.chips}")
        continue

    elif player_bet == 0:
        print("Bet can't be zero.")
        continue

    elif player_bet > 0:
        break"""
