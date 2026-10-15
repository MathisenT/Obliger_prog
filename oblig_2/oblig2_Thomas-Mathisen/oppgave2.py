print()

# Definerer range i en variabel, for å lette kunne oppdatere programmet.
number_range = range(9, 102)
print(f"Here are all the odd numbers between {number_range.start} and {number_range.stop}")

# Sjekker tall opp mot modulus for å finne ønskede verdier.
for numbers in number_range:
     if numbers % 2 == 1:
         print(numbers)

print()
print()

# Setter en start verdi for bruk i while sjekken.
# Sette denne til første verdi i range, for å lettere kunne oppdatere programmet.
start_value = number_range[0]

# While løkke som bruker variablen på toppen, og funskjoner for range.
# Modulus for å se etter oddetall.
while number_range.start <= start_value <= number_range.stop:
    calculation = start_value % 2
    if calculation == 1:
        print(f"\t{start_value}")
    # Oppdaterer variabelen inne i løkken, slik at verdien som sjekkes øker
    start_value = start_value + 1
