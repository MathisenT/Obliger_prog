
from random import randrange

# Velkomstmelding
# Tar antallet darts som skal kastes per spiller, for så å tilordne verdien til en variabel. Omgjøres så til int.
print("---- Welcome to DARTS! ----")
print()
number_darts = int(input("How many darts pr. player?: "))
darts_one_game = range(number_darts)

# Lager så en liste som genererer og lagrer tilfeldige tall basert på hvor mange piler som blir kastet.
one_game = [randrange(0,60) for throws in darts_one_game]

# Summerer verdiene fra ett spill, og printer resultat til konsoll.
sum_one_game = sum(one_game)
print()
print("Results after one game:")
print(one_game, "Sum:", sum_one_game)

print()

# Tar input som bestemmer hvor mange spillere som skal være med.
# Gir antallet spillere en range for senere bruk.
# Lager variabel for totale antall spillere
print("how many players?: ")
players = range(int(input()))
number_of_players = len(players)

number_of_darts = len(darts_one_game)

# Lager tom liste og tom dictionary
# Setter player number til 1 for bruk i for-løkken
# Presentere så spillets parametere i en melding.
player_number = 1
player_list = []
score_all_players = {}
print()
print("--- Starting game ---")
print(f"There are {number_of_players} participants.\nEach participant has {number_of_darts} darts\n")

# For løkke som kjøres basert på range verdien fra tidligere variabel.
# Løkken printer antall spillere, og genererer kast basert på hvor mange piler som skal brukes.
# Spiller nummer og sum av kastene lagres så i en dictionary.
# Variable for spiller nummer oppdateres i løkken

for players in players:
    one_game = [randrange(0, 60) for throws in darts_one_game]
    sum_one_game = sum(one_game)

    print(f"Player {player_number}: {one_game} Sum: {sum_one_game}")

    score_all_players.update({player_number: sum_one_game})
    player_number = player_number + 1

# Vinner av spillet finnes ved å hente nøkkelen i dictionarien som har den høyest tilegnede verdien.
# hadde vi ikke brukt .get ville den returnert nøkkelen med høyest iboende verdi, og ikke verdien lagret i nøkkelen.
winner = max(score_all_players, key=score_all_players.get)

# Printer vinner til konsoll
print()
print("---- The winner is...!! ----")
print(f"Player {winner} with a score of {score_all_players[winner]}! Congratulations")
