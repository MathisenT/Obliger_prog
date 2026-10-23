from modules import *
from card_handler import *
from player_dealer_handler import*
import card_handler
import player_dealer_handler
import time
import modules

def run_black_jack():
    banner()

    player_name = input("\n\t\t$$-- Hello! What is your name?: ")
    print(f"\t\t$$-- Welcome to the table, {player_name}.")

    play_again = True
    while play_again:

        deck = Deck()
        dealer = Dealer()

        print("______________$______________________________$________________")
        print("______________$______________________________$________________")
        player_chips = input("\nWhat is the total value of your chips, today?: ")
        while True:
            if player_chips.isdigit():
                player_chips = int(player_chips)
                break
            player_chips = input("Value must be a number. Try again: ")

        player = Player(player_chips)
        time.sleep(0.5)
        print("$$--      Value recieved      --$$")
        time.sleep(1.3)
        print("\n$$--     All players ready     --$$\n")
        time.sleep(2)


        another_hand = True
        while another_hand:
            all_in = False
            print("||-- To go all in, type 'all in' --||")
            time.sleep(2.3)
            print()
            player_bet = input("$$--  Place your bet: ")
            time.sleep(1)
            print()
            if player_bet.lower() == "all in":
                all_in = True

            elif int(player_bet) == player.chips:
                all_in = True

            else:
                if player_bet.isdigit():
                    player_bet = int(player_bet)
                else:
                    print("$$-- Bet must be a number. --$$\n")
                    continue

                if player_bet > player.chips:
                    print(f"$$-- Bet is too big. --$$\nAvailable chips: {player.chips}\n")
                    continue

                elif player_bet == 0:
                    print("$$-- Bet can't be zero. --$$\n")
                    continue


            # -------------------------
            # DEALER SHUFFLE
            # ------------------------
            deck.shuffle_deck()
            deck.shuffle_deck()
            deck.shuffle_deck()

            if all_in == True:
                print(f"{player_name} went all in, with {player.chips}.")
            else:
                print(f"{player_name} bet  --{player_bet}--")

            player.bet(player_bet, all_in)
            print()

            time.sleep(1.7)
            print("$$-- No more bets. Good luck! --$$")
            print()
            print("           ---- Dealing cards ----")
            print()
            time.sleep(2.3)
            deal_card_to_start(player, dealer, deck)

            dealer.show_dealer_hand()
            player.show_hand()
            """dealer.add_to_hand(deck)
            dealer.show_dealer_hand()
            print()
            dealer.add_to_hand(deck)
            dealer.show_dealer_hand()
            print()
            dealer.add_to_hand(deck)
            dealer.show_dealer_hand()
            player.hit(deck)
            player.hit(deck)

            print("Your hand:")
            player.show_hand()

            print()
            print()
            print("Sum hand:")
            print(player.playerhand.get_hand_sum())"""

if __name__ == "__main__":
    run_black_jack()