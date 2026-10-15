
# litt usikker på mest brukervennelige måte å løse dette på, men endte med denne.
# kommandoer som argumenter som legger til, endrer eller fjerner dictionaries i listen.
# Ved endring sender bruker de nye verdiene som argumenter, og blir så bedt om å skrive inn
# tittelen til filmen det ønsket å gjøre endringer til, sånn som den orginalt står.
def edit_movie_list(title, release_year, rating=5.0, user_input ='a'):
    if user_input == 'a':
        movies.append({'title': title, 'release_year': release_year, 'rating': rating})
    elif user_input == 'c':
        change_input = input("Enter the title of the old entry: ")
        change_input = change_input.title()
        for elements in movies:
            if change_input == elements['title']:
                elements.update({'title': title, 'release_year': release_year, 'rating': rating})
    elif user_input == 'r':
        for elements in movies:
            if elements['title'] == title:
                movies.remove(elements)



movies = [
    {'title': 'Inception', 'release_year': '2010', 'rating': 8.7},
    {'title': 'Inside Out', 'release_year': '2015', 'rating': 8.1},
    {'title': 'Con Air', 'release_year': '1997', 'rating': 6.9}
    ]

edit_movie_list('Fury', '2014', 7.6)
edit_movie_list('Green Book', '2018', 8.2)
edit_movie_list('Van Helsing', '2004', 6.1)
edit_movie_list('Just Another 5-er', '2005')


edit_movie_list('Yar', '2042', 5.1, )

# Endring av filmen 'Yar', med ny tittel og ny rating.
# bruker skriver 'yar' (ikke case sensitive) i konsoll input felt.

edit_movie_list('Yarbamuda', '2042', 9.0, 'c')


print()
for index in range(len(movies)):
    print(movies[index])

print()
edit_movie_list('Yarbamuda', '2042', 9.0, 'r')


for index in range(len(movies)):
    print(movies[index])