from visuals import *
from card_handler import *
from player_dealer_handler import*
import card_handler
import player_dealer_handler

def run_black_jack():
    banner()

    deck = Deck()
    dealer = Dealer()
    player_name = input("\n\t\t$$-- Hello! What is your name?: ")
    print(f"\t\t$$-- Welcome to the table, {player_name}.")
    print("______________$______________________________$________________")
    print("______________$______________________________$________________")
    player_chips = input("\nWhat is the total value of your chips, today?: ")
    print("\n$$--   Very well. Good luck!   --$$\n$$--     All players ready     --$$\n")

    while True:
        if player_chips.isdigit():
            player_chips = int(player_chips)
            break
        player_chips = input("Value must be a number. Try again: ")

    player = Player(player_chips)

    while True:
        player_bet = input("Place your bet: ")
        if player_bet.isdigit():
            player_bet = int(player_bet)
        else:
            print("Bet must be a number.")
            continue

        if player_bet > player.chips:
            print(f"Bet is too big.\nAvailable chips: {player.chips}\n")
            continue

        elif player_bet == 0:
            print("Bet can't be zero.")
            continue

        elif player_bet > 0:
            break

    # -------------------------
    # DEALER SHUFFLE
    # ------------------------
    deck.shuffle_deck()
    deck.shuffle_deck()
    deck.shuffle_deck()


    print(f"{player_name} bet {player_bet}. Good luck")
    player.bet(player_bet)
    print(player.hit(deck))

    print("Your hand:")
    for card in player.hand.hand:
        print(card)
    print(player.chips)
    print()

    player.hit(deck)
    player.hit(deck)
    player.hit(deck)
    player.hit(deck)
    player.hit(deck)
    player.hit(deck)
    player.hit(deck)

    print("Your hand:")
    cascade_iterations = 0
    for card in player.hand.hand:
        cascade_iterations += 1
        cascade = "\t"
        cascade = cascade * cascade_iterations
        print(f"{cascade}{card}")


    print("Sum hand:")
    print(player.hand.get_hand_sum())

if __name__ == "__main__":
    run_black_jack()