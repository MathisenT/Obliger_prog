# Oppretter liste
tolkien_books = [
    "Former Giles of Ham", "The Fellowship of the Ring", "The Two Towers", "The Return of the King",
    "The Adventures of Tom Bombadil", "Tree and Leaf"
]

# Gjør if sjekken slik at printen til konsoll ikke skjer i filene listen importeres til.
# Printer så to første, og to siste til konsoll. Sep= for å rydde i utskriften.
if __name__ == "__main__":
    print(tolkien_books[0], tolkien_books[1], tolkien_books[-2], tolkien_books[-1], sep="\n")
print()

# lager en liten funksjon for å legge til bøker i listen.
def add_book(insert):
    tolkien_books.append(insert)

add_book("The Silmarillion")
add_book("Unfinished Tales")

# Lager en liten funksjon for å endre på verdier i listen.
def change_title(index, new_title):
    tolkien_books[index] = new_title

change_title(1, "Lord of the Rings: The Fellowship of the Ring")
change_title(2, "Lord of the Rings: The Two Towers")
change_title(3, "Lord of the Rings: The Return of the King")

# # Gjør if sjekken slik at printen til konsoll ikke skjer i filene listen importeres til.
if __name__ == "__main__":
    print(sorted(tolkien_books))
