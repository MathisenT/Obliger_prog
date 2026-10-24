import card_handler
import player_dealer_handler
import blackjackRun
import time



def banner():
        print(r"""
        ========================================================================

         ██████╗ ██╗      █████╗  ██████╗██╗  ██╗     ██╗ █████╗  ██████╗██╗  ██╗
         ██╔══██╗██║     ██╔══██╗██╔════╝██║ ██╔╝     ██║██╔══██╗██╔════╝██║ ██╔╝
         ██████╔╝██║     ███████║██║     █████╔╝      ██║███████║██║     █████╔╝
         ██╔══██╗██║     ██╔══██║██║     ██╔═██╗ ██   ██║██╔══██║██║     ██╔═██╗
         ██████╔╝███████╗██║  ██║╚██████╗██║  ██╗╚█████╔╝██║  ██║╚██████╗██║  ██╗
         ╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝ ╚════╝ ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝

        ========================================================================
        """)
def deal_card_to_start(player, dealer, deck):
        print(f"\t\t   DEALER:                           PLAYER:")
        player_card1 = player.hit(deck)
        dealer.add_to_hand(deck)
        print(f"\t\tCARD FACE DOWN")
        time.sleep(1.6)
        print(f"\t\t      |                           {player_card1}")
        time.sleep(1.6)
        player_card2 = player.hit(deck)
        dealer_card2 = dealer.add_to_hand(deck)
        print(f"\t\t{dealer_card2}                          |")
        time.sleep(1.6)
        print(f"\t\t                                  {player_card2}")
        time.sleep(1)
        print()
        print("================================================================================")
        print()

        dealer.show_dealer_hand_start()

        print()
        print("-------------------------------")
        print()
        player.show_hand()
        print()





