# Velkomstmelding som presenterer kommandoene og hva de gjør.
print()
print("--- La oss lage en pakkeliste ---\n")
print("Du kan legge til ting i listen ved hjelp av kommando 'l',\netterfulgt av gjenstanden du vil legge til")
print("---")
print("Du kan fjerne ting fra listen ved hjelp av kommando 'f',\netterfulgt av gjenstanden du vil fjerne" )
print("---")
print("For å vise hele listen, bruk kommando 'v'")
print("---")
print("Når du ønsker å avslutte, bruk kommando 'a'")
print()
pakkeliste = []

# Løkke som kjører så lenge bruker ønsker
# Presenterer kommandoene, og lar kun løkken kjøres forbdi while-løkken dersom gyldig input produseres.
# Dette for å forhindre at bruker kortslutter programmet, og for å forhindre unødvendig overhead.
# normaliserer input slik at kommandoene ikke er case-sensitive.
while True:
    print("Velg en kommando. l, f, v eller a: ")
    kommando = "l f v a"
    user_input = input().lower()
    while user_input not in kommando:
        user_input = input("Ugyldig kommando. Velg mellom kommando. l, f, v eller a?: ").lower()
    if user_input == "l":
        pakkeliste.append(input("Legg til i pakkelisten: ").title())
        print("Endring gjort\n")
    elif user_input == "f":
        fjerne = input("Hva vil du fjerne fra pakkelisten?: ")
        fjerne = fjerne.title()
        while fjerne not in pakkeliste:
            print(f"{fjerne} er ikke i listen.\nSlik ser pakkelisten ut: {pakkeliste}")
            fjerne = input("Hva vil du fjerne fra pakkelisten?: ")
            fjerne = fjerne.title()
        pakkeliste.remove(fjerne)
        print("Endring gjort\n")
    elif user_input == "v":
        print(f"\nPakkelisten så langt:\n{pakkeliste}\n")
    elif user_input == "a":
        print("Takk for denne gang!")
        break
