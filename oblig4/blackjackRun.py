from visuals import *
from card_handler import *
from player_dealer_handler import*
import card_handler
import player_dealer_handler


def run_black_jack():
    banner()
    deck = Deck()
    dealer = Dealer()

    while True:
        player_chips = input("What is the total value of your chips?:")
        if player_chips.isdigit():
            player_chips = int(player_chips)
            break
        print("Value must be a number. Try again")


    player = Player(player_chips)


    while True:
        player_bet = input("How much do you wish to bet?")
        if player_bet.isdigit():
            player_bet = int(player_bet)
        else:
            print("Bet must be a number.")
            continue

        if player_bet > player.chips:
            print(f"Bet is too big.\nAvailable chips: {player.chips}")
            continue

        elif player_bet == 0:
            print("Bet can't be zero.")
            continue

        elif player_bet > 0:
            break

    player.bet(player_bet)





if __name__ == "__main__":
    run_black_jack()