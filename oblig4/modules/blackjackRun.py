from .misc import banner, deal_card_to_start
from .classes import *
import time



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

        dealer = Dealer()
        player = Player(player_chips)

        time.sleep(0.5)
        print("\t\t$$--      Value recieved      --$$")
        time.sleep(1.3)
        print("\n\t\t$$--     All players ready     --$$\n")
        time.sleep(2)


        another_hand = True
        run = another_hand
        while run:
            deck = Deck()

            all_in = False
            print("-----------------------------------------------------------------")
            print("\t\t||--        Bets are now open        --||")
            print("\t\t||--   To go all in, type 'all in'   --||")
            time.sleep(2.3)
            print()
            print(f" ____ {player_name} has {player.chips} chips available ____")

            time.sleep(0.6)
            print()
            while True:
                player_bet = input("--  Place your bet: ")

                if player_bet.lower() == "all in":
                    all_in = True
                    player_bet = player.chips
                    break
                if player_bet.isdigit():
                    player_bet = int(player_bet)
                else:
                    print("\n\t\t$$-- Bet must be a number. --$$\n")
                    continue

                if player_bet == player.chips:
                    all_in = True
                    break

                elif player_bet == 0:
                    print("\n\t\t$$-- Bet can't be zero. --$$\n")
                    continue

                elif player_bet > player.chips:
                    print(f"\n\t\t$$-- Bet is too big. --$$\nAvailable chips: {player.chips}\n")
                    continue

                else:
                    break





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
            # -------------------------
            # DEALER SHUFFLE
            # ------------------------
            deck.shuffle_deck()
            deck.shuffle_deck()
            deck.shuffle_deck()
            print("\t\t    ----- Dealer shuffling cards -----")
            time.sleep(2)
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

            player_bust = False
            dealer_bust = False
            player_blackjack = False
            dealer_blackjack = False
            while True:
                if player.playerhand.hand[0] + player.playerhand.hand[1] == 21:
                    print("$$$$--  PLAYER BLACKJACK  --$$$$")
                    print("==================================")
                    hit_or_stand = "S"
                    player_blackjack = True
                elif player.get_player_hand() == 21:
                    print("==================")
                    print("Player got 21")
                    print("==================")
                    hit_or_stand = "S"
                else:
                    print()
                    hit_or_stand = input("Hit or stand?: ")
                    print()

                if "S" not in hit_or_stand.upper() and "H" not in hit_or_stand.upper():
                    print("-Invalid command.")
                    continue

                if hit_or_stand.upper() == 'H' or hit_or_stand.upper() == "HIT":
                    time.sleep(1.1)
                    print("================================================================\n")
                    print(f"you draw {player.hit(deck)}\n")
                    print("================================================================")
                    time.sleep(1.5)
                    player.show_hand()
                    if player.get_player_hand() > 21:
                        time.sleep(1.5)
                        print()
                        print("============\nPLAYER BUST\nHouse wins\n============\n")
                        player_bust = True
                        break
                    else:
                        continue


                elif hit_or_stand.upper() == 'S' or hit_or_stand.upper() == "STAND":
                    dealer.show_dealer_hand()
                    while True:
                        if dealer.dealerhand.hand[0] + dealer.dealerhand.hand[1] == 21:
                            print("================================================================")
                            print("Dealer has natural BLACKJACK")
                            print("================================================================")
                            dealer_blackjack = True
                            time.sleep(1.3)
                            break

                        if dealer.get_dealer_hand() == 21:
                            print("================================================================")
                            print("Dealer has 21")
                            print("================================================================")
                            time.sleep(1.3)
                            break

                        elif dealer.get_dealer_hand() >= 17:
                            print()
                            print(f"Dealer stands with {dealer.get_dealer_hand()}")
                            print("=========================")
                            break

                        elif dealer.get_dealer_hand() <= 16:
                            time.sleep(1.5)
                            card = dealer.add_to_hand(deck)
                            print("================================================================")
                            print(f"DEALER draws [{card}]   --   total: {dealer.get_dealer_hand()}")
                            print("================================================================")
                            time.sleep(0.7)

                            if dealer.get_dealer_hand() > 21:
                                time.sleep(1.5)
                                print("============\nHouse BUST\nPlayer wins\n============\n")
                                dealer_bust = True
                                time.sleep(1.5)

                                break

                    break
            print()
            print("==================")
            print("Round concluded")
            print("==================")
            time.sleep(1.5)
            player.show_hand()
            print("-------------------------------")
            time.sleep(1.5)
            dealer.show_dealer_hand()
            print()
            print("==================")
            time.sleep(1.5)
            print()

            if dealer_bust == True and player_bust == False:
                if player_blackjack:
                    print(f"Player WINS with natural blackjack: {player.get_player_hand()}")
                    print(f"Payout is {player_bet * 3}")
                    print("============================")
                    player.chips = int(player.chips) + (player_bet * 3)

                else:
                    print(f"Player WINS with {player.get_player_hand()}")
                    print(f"Payout is {player_bet * 2}")
                    print("============================")
                    player.chips = int(player.chips) + (player_bet * 2)

            elif player_blackjack == False and dealer_blackjack == True:
                print("Dealer wins with blackjack")

            elif dealer_bust == False and player_bust == False:
                if player_blackjack == True and dealer_blackjack == False:
                    print(f"Player WINS with natural blackjack: {player.get_player_hand()}")
                    print(f"Payout is {player_bet * 3}")
                    print("============================")
                    player.chips = int(player.chips) + (player_bet * 3)

                elif player.get_player_hand() > dealer.get_dealer_hand():
                    print(f"Player WINS with {player.get_player_hand()}")
                    print(f"Payout is {player_bet * 2}")
                    print("============================")
                    player.chips = int(player.chips) + (player_bet * 2)

                elif player.get_player_hand() == dealer.get_dealer_hand():
                    print(f"__PUSH__, with Player: {player.get_player_hand()} and Dealer: {dealer.get_dealer_hand()} ")
                    print("Bet returned")
                    print("============================")
                    player.chips = player_bet + player.chips

            else:
                print(f"Dealer wins with {dealer.get_dealer_hand()}")
                print("============================")



            if player.chips == 0:
                print("=========================================")
                print("You have 0 chips left")
                print("Do you wish to buy more chips?")
                again_input = input("Y/N: ")
                if "Y" in again_input.upper():
                    break
                elif "N" in again_input.upper():
                    print("Thank you for playing! Welcome back!")
                    exit()
                else:
                    print("Thank you for playing! Welcome back!")
                    exit()
            time.sleep(1.5)
            print()
            print()
            print(f"You have {player.chips} chips")
            print("Do you wish to play another hand?")
            print("================================================================")
            print(f"[Y] Yes\t\t\t\t[N] No")
            print("================================================================")
            while True:
                go_again = input("Y/N: ")
                if go_again.upper() == "Y":
                    player.new_round()
                    dealer.new_round()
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