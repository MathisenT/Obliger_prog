import random

# Velkomstmelding
print("---- ---- ---- ---- ---- ----")
print("          DARTS 2.0")
print("---- ---- ---- ---- ---- ---")

# En rekke input funksjoner, med hver sin while løkke for å påsé at verdien programmet mottar er et tall.
# Lar ikke bruker fortsette før et gyldig heltall er gitt.
spiller_input = input("Hvor mange deltakere?: ")
while True:
    if spiller_input.isdigit():
        spiller_input = int(spiller_input)
        break
    spiller_input = input(f"Spillere kan ikke være {spiller_input}. Prøv et tall: ")

runder = input("Hvor mange runder pr. deltaker?: ")
while True:
    if runder.isdigit():
        runder = int(runder)
        break
    runder = input("Ugydlig verdi. Prøv et tall.\nHvor mange runder pr. deltaker?: ")


piler_en_spiller = input("Hvor mange piler pr. runde??: ")
while True:
    if piler_en_spiller.isdigit():
        piler_en_spiller = int(piler_en_spiller)
        break
    piler_en_spiller = input("Kan ikke kaste bokstaver. Prøv et tall: ")

# Diverse omgjøringer for senere bruk
runder_range = range(runder)
antall_piler = range(piler_en_spiller)
piler_nummer = len(antall_piler)

# Setter opp de gyldige verdiene i separate lister.
antall_spillere = range(spiller_input)
enkel_poeng = [numbers for numbers in range(1, 21)]
dobbel_poeng = [numbers * 2 for numbers in enkel_poeng]
trippel_poeng = [numbers * 3 for numbers in enkel_poeng]
ytre_indre = [25, 50]
bom = [0]

# Nøster alle listene med verdier sammen.
alle_verdier = []
alle_verdier.append(enkel_poeng)
alle_verdier.append(dobbel_poeng)
alle_verdier.append(trippel_poeng)
alle_verdier.append(ytre_indre)
alle_verdier.append(bom)

spillere = len(antall_spillere)

# Lager en tom dictionary, og setter to start-verdier for bruk i løkken under.
poengtavle = {}
spiller_velger = 1
runde_tall = 1
print()
print("--- --- --- --- --- --- --- ---")
print("      LA SPILLET BEGYNNE!")
print("--- --- --- --- --- --- --- ---")
print()

# En rekke for-løkker som produserer lister med verdier basert på inputen programmet mottok.
# Listene blir behandlet gjennom løkken, summert og lagt til i den tomme dictionarien.
# For å tilegne pilkastene verdi, brukte jeg random.choices, som plukker ut tilfeldige verdier
# ut ifra listen med alle de nøstede verdi-listene over.
# De nøstede listene får så en vekt, som avgjør hvor sannsynlig det er at random.choices
# trekker fra akkurat den listen. Enkle verdier har høyest vekt, så dobble og triple verdier, så bullseye.
# La også til bom (null poeng) med veldig lav vekt.
for players in antall_spillere:
    alle_kast = []
    spiller_runde = []
    for en_runde in runder_range:
        runde = []
        for arrows in antall_piler:
            valgt_liste = random.choices(alle_verdier, weights=[4, 2, 2, 1, 0.08])
            verdi = random.choice(valgt_liste[0])
            alle_kast.append(verdi)
            runde.append(verdi)

        spiller_runde.append(runde)

    sum_alle_kast = sum(alle_kast)

    print(f"--- Spiller {runde_tall}")

    # Her produseres verdiene for de forskjellige rundene.
    # enumerate() gir oss både index og verdi til iterasjoner i en liste, for bruk.
    for index, verdi in enumerate(spiller_runde, start=1):
        sum_runde = sum(verdi)
        print(f"Runde {index}: {verdi} Sum: {sum_runde}")

    total_sum_runde = sum(sum(runde) for runde in spiller_runde)
    print(f"- Total sum: {total_sum_runde}")
    print()
    runde_tall = runde_tall + 1

    # Legger til verdiene i den tomme dictionarien
    poengtavle.update({spiller_velger: sum_alle_kast})
    spiller_velger = spiller_velger + 1


# Vinner finnes på samme måte som i oppgave 5.
# .get slik at programmet ikke velger key med høyest iboende verdi.
print("--- --- --- --- --- ---")
vinner = max(poengtavle, key=poengtavle.get)
print(f"Vinneren er spiller {vinner} med hele {poengtavle[vinner]} poeng!")
print("--- --- ---")
print(f"Gratulerer spiller {vinner}!")

