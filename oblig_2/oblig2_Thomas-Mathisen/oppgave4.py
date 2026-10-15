tolkien_books = [
   'Former Giles of Ham',
   'Lord of the Rings: The Fellowship of the Ring',
   'Lord of the Rings: The Return of the King',
   'Lord of the Rings: The Two Towers',
   'The Adventures of Tom Bombadil',
   'The Silmarillion',
   'Tree and Leaf',
   'Unfinished Tales'
]

# Variant 1
tom_liste = []

# Leter etter treff i listen, og legger de til i index 0 i den tomme listen.
for books in tolkien_books:
    if "Lord of the Rings:" in books:
        tom_liste.insert(0, books)

print(sorted(tom_liste))


# Variant 2
tom_liste_2 = []

# Gjør motsatt sjekk. Dersom tittel ikke er match, hopp over. For alle andre, legg til i den tomme listen.
for books in tolkien_books:
    if "Lord of the Rings:" not in books:
        continue
    else:
        tom_liste_2.append(books)

print(sorted(tom_liste_2))


# Variant 3
tom_liste_3 = []

# En variant som finner range ved å ta index verdiene til første og siste iterasjon i listen.
# Gjør dette så sjekken kun kjøres så mange ganger det er nødvendig, ut ifra listens lengde.
# Siste index finner vi ved å ta lengden av listen.
# Appender så ønskede bøker ved å se på string opp mot listens verdier.
index_first = 0
index_last = len(tolkien_books)

for index in range(index_first, index_last):
    if "Lord of the Rings:" in tolkien_books[index]:
        tom_liste_3.append(tolkien_books[index])

print(sorted(tom_liste_3))


# Variant 4
# Unpacker for å kunne bruke begge verdiene til enumerate.
# Ser så etter ønsket verdi i listen, for så å inserte bøkene i den tomme liste rangert etter hvilken index de sto i orginalt.
tom_liste_4 = []

for index, books, in enumerate(tolkien_books):
    if "Lord of the Rings:" in books:
        tom_liste_4.insert(index, books)

print(sorted(tom_liste_4))
