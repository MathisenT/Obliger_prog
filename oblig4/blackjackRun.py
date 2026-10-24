from modules import *
from card_handler import *
from player_dealer_handler import*
import card_handler
import player_dealer_handler
import time
import modules

def run_black_jack():
    banner()

    player_name = input("\n\t\t-- Hello! What is your name?: ")
    print(f"\t\t$$-- Welcome to the table, {player_name}  --$$")
    print("================================================================")
    play_again = True
    while play_again:




        player_chips = input("\n-- What is the total value of your chips, today?: ")
        while True:
            if player_chips.isdigit():
                player_chips = int(player_chips)
                break
            player_chips = input("Value must be a number. Try again: ")


        time.sleep(0.5)
        print("\t\t$$--      Value recieved      --$$")
        time.sleep(1.3)
        print("\n\t\t$$--     All players ready     --$$\n")
        time.sleep(2)


        another_hand = True
        run = another_hand
        while run:
            deck = Deck()
            dealer = Dealer()
            player = Player(player_chips)

            all_in = False

            print("\t\t||--        Bets are now open        --||")
            print("\t\t||--   To go all in, type 'all in'   --||")
            time.sleep(2.3)
            print()
            print(f" ____ {player_name} has {player.chips} chips available ____")
            player_bet = input("--  Place your bet: ")
            time.sleep(0.6)
            print()
            if player_bet.lower() == "all in":
                all_in = True

            elif int(player_bet) == player.chips:
                all_in = True

            else:
                if player_bet.isdigit():
                    player_bet = int(player_bet)
                else:
                    print("\t\t$$-- Bet must be a number. --$$\n")
                    continue

                if player_bet > player.chips:
                    print(f"\t\t$$-- Bet is too big. --$$\nAvailable chips: {player.chips}\n")
                    continue

                elif player_bet == 0:
                    print("\t\t$$-- Bet can't be zero. --$$\n")
                    continue


            # -------------------------
            # DEALER SHUFFLE
            # ------------------------
            deck.shuffle_deck()
            deck.shuffle_deck()
            deck.shuffle_deck()

            if all_in == True:
                print(f"\t\t$$--  {player_name} went all in, with {player.chips}.  --$$")
            else:
                print(f"\t\t$$--  {player_name} bet  -{player_bet}-  --$$")

            player.bet(player_bet, all_in)
            print()


            time.sleep(1.7)
            print("\t\t$$-- No more bets. Good luck! --$$")
            print()
            print("================================================================")
            print()
            print("\t\t         ---- Dealing cards ----")
            print()
            time.sleep(2.3)

            deal_card_to_start(player, dealer, deck)

            print()
            time.sleep(1)
            print("================================================================")
            print(f"[H] Hit\t\t\t\t[S] Stand")
            print("================================================================")


            while True:
                if player.playerhand.hand[0] + player.playerhand.hand[1] == 21:
                    print("$$$$--  PLAYER BLACKJACK  --$$$$")
                    hit_or_stand = "S"
                    blackjack = True
                else:
                    print()
                    hit_or_stand = input("Hit or stand?: ")
                    print()

                if hit_or_stand.upper() == 'H' or hit_or_stand.upper() == "HIT":
                    time.sleep(1.5)
                    print("================================================================\n")
                    print(f"you draw {player.hit(deck)}\n")
                    print("================================================================")
                    time.sleep(1.5)
                    player.show_hand()
                    if player.get_player_hand() > 21:
                        time.sleep(1.5)
                        print()
                        print("============\nPLAYER BUST\nHouse wins\n============\n")
                        break
                    else:
                        continue

                if hit_or_stand.upper() == 'S' or hit_or_stand.upper() == "STAND":
                    dealer.show_dealer_hand()

                    if dealer.get_dealer_hand() == 21:
                        print("================================================================")
                        print("Dealer has BLACKJACK")
                        print("================================================================")

                    elif dealer.get_dealer_hand() >= 17:
                        pass

                    elif dealer.get_dealer_hand() <= 16:
                        while True:
                            time.sleep(1.5)
                            card = dealer.add_to_hand(deck)
                            print("================================================================")
                            print(f"DEALER draws {card} - total: {dealer.get_dealer_hand()}")
                            print("================================================================")
                            if dealer.get_dealer_hand() <= 16:
                                continue
                            elif dealer.get_dealer_hand() > 21:
                                time.sleep(1.5)
                                print("============\nHouse BUST\nPlayer wins\n============\n")
                                time.sleep(1.5)
                                break

                            elif dealer.get_dealer_hand() >= 17:
                                pass


                else:
                    print("-Invalid command.")

                print()
                print()
                time.sleep(1.5)
                player.show_hand()
                print("-------------------------------")
                time.sleep(1.5)
                dealer.show_dealer_hand()
                print()
                print("==================")
                time.sleep(1.5)
                if player.get_player_hand() > dealer.get_dealer_hand() and dealer.get_dealer_hand() < 21:
                    if blackjack:
                        print(f"Player WINS with {player.get_player_hand()}")
                        print(f"Payout is {player_bet * 4}")
                        print("============================")
                        player.chips = int(player.chips) + (player_bet * 4)

                    else:
                        print(f"Player WINS with {player.get_player_hand()}")
                        print(f"Payout is {player_bet * 2}")
                        print("============================")
                        player.chips = int(player.chips) + (player_bet * 2)

                elif player.get_player_hand() == dealer.get_dealer_hand():
                    print(f"__PUSH__, with Player: {player.get_player_hand()} and Dealer: {dealer.get_dealer_hand()} ")
                    print("Bet returned")
                    print("============================")
                    player.chips = int(player.chips) + player_bet

                else:
                    print(f"Dealer wins with {dealer.get_dealer_hand()}")
                    print("============================")

                break

            time.sleep(1.5)
            print()
            print()
            print(f"You have {player.chips} chips left")
            print("Do you wish to play another hand?")
            print("================================================================")
            print(f"[Y] Yes\t\t\t\t[N] No")
            print("================================================================")
            while True:
                go_again = input("Y/N: ")
                if go_again.upper() == "Y":
                    print("================================================================")
                    break
                if go_again.upper() == "N":
                    print("=================================================================")
                    print("$$--  Thanks for playing! Welcome back  --$$")
                    play_again = False
                    exit()
                else:
                    print("Invalid input.")
                    print("-----")
                    continue









if __name__ == "__main__":
    run_black_jack()