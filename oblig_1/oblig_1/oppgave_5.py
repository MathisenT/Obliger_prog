# Lagrer verdiene vi trenger i variabler.
person_1 = 5
person_2 = 9
person_3 = 2.5
person_4 = 21
person_5 = 0

# Totalt antall småkaker lagres i en variabel.
total_cookies = person_1 + person_2 + person_3 + person_4 + person_5

# Gjør deltakere om til en liste.
# Bruker len() for å få det totalle antallet deltakere.
all_participant = [person_1, person_2, person_3, person_4, person_5]
all_participant = (len(all_participant))

# Regner ut svaret
# Runder av svaret ved å gjøre det om til en int. Kunne også brukt // for å få samme svar.
answer = total_cookies / all_participant
answer = int(answer)

# Printer en svarsetning til konsollen med en f-string.
print(f"{all_participant} people combined, ate {total_cookies} cookies over the course of one week.\nOn average they each ate {answer} cookies.")


# Kunne også brukt en dictionary for å gjøre det lettere å endre på verdiene
# Lager dictionarien
everyone_dict = {
    "person_1": 5,
    "person_2": 9,
    "person_3": 2.5,
    "person_4": 21,
    "person_5": 0
}

# bruker dict til å få antall deltakere ved å ta lengden av dict keys,
# så summere den samlede verdien av alle key verdiene.
all_participant = len(everyone_dict)
total_value = sum(everyone_dict.values())

# utregning, og omgjøring til int.
answer = total_value / all_participant
answer = int(answer)

# printer svaret til konsoll
print()
print(f"Answer from dictionary variant \n\tAverage amount of cookies eaten:\n\t\t{answer}")
