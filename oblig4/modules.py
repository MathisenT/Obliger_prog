import card_handler
import player_dealer_handler
import blackjackRun
import time

def banner():
        print("\t  ╔══════════════════════════════════════════════════╗")
        print("\t  ║                                                  ║")
        print("\t  ║             ♠  B L A C K J A C K  ♠              ║")
        print("\t  ║                                                  ║")
        print("\t  ║                   ♥  ♦  ♣  ♠                     ║")
        print("\t  ║                                                  ║")
        print("\t  ║               WELCOME TO THE TABLE               ║")
        print("\t  ║                                                  ║")
        print("\t  ╚══════════════════════════════════════════════════╝")
        print("______________$______________________________$________________")
        print("______________$______________________________$________________")


def deal_card_to_start(player, dealer, deck):
        print("   Dealer:                           Player:")
        player_card1 = player.hit(deck)
        dealer.add_to_hand(deck)
        print(f"CARD FACE DOWN")
        time.sleep(1.6)
        print(f"                                  {player_card1}")
        time.sleep(1.6)
        player_card2 = player.hit(deck)
        dealer_card2 = dealer.add_to_hand(deck)
        print(f"{dealer_card2}")
        time.sleep(1.6)
        print(f"                                  {player_card2}")




