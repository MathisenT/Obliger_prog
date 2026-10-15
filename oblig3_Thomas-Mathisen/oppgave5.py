from operator import contains
print()
print("---- ----- ----- ----- OPPGAVE 5.1 ----- ----- ----- -----")

# Oppretter liste med dictionaries
movies = [{'title': 'Inception', 'release_year': '2010', 'rating': 8.7},
          {'title': 'Inside Out', 'release_year': '2015', 'rating': 8.1},
          {'title': 'Con Air', 'release_year': '1997', 'rating': 6.9}
          ]

# Oppretter funksjon, med default verdi for rating.
def add_movie(title, release_year, rating=5):
    movies.append({'title': title, 'release_year': release_year, 'rating': rating})


# Kaller funksjonen, som legger til dictionaries i listen.
add_movie('Fury', '2014', 7.6)
add_movie('Green Book', '2018', 8.2)
add_movie('Van Helsing', '2004', 6.1)
add_movie('Just Another 5-er', '2005')

# Printer alle dictionaries i listen
for index in range(len(movies)):
    print(movies[index])

print()
print()
print("---- ----- ----- ----- OPPGAVE 5.2 ----- ----- ----- -----")

# Oppretter funksjon, med formatert utskrift
def print_movie_list_format(movie_list):
    for movies in movie_list:
        print(f"'{movies['title']} - {movies['release_year']}' has a rating of {movies['rating']}")

print_movie_list_format(movies)

# Oppretter funksjon som regner gjennomsnittet til alle movie ratings.
# Holder ratingene som individuelle elementer i en liste, summerer den, og deler på lengden av forelder listen.
def movie_rating_list_average(list):
    ratings_added = []
    for movies in list:
        ratings_added.append(movies['rating'])
    sum_ratings = sum(ratings_added)
    average = sum_ratings / len(list)
    return average

print("----")
print(f"The average rating is {round(movie_rating_list_average(movies), 2)}")


print()
print("---------------------------------------")

# Funksjon som leter etter nøkkler med spesifikke verdier, og legger hele dictionarien nøkkelen tilhører i en liste,
# dersom paramterene nås.
# midlertidig lambda funksjon for å kunne sortere etter nøkkel verdi.
def create_list_movie_release_year(movie_list, year):
    release_year_list = []
    for movies in movie_list:
        if int(movies['release_year']) >= year:
            release_year_list.append(movies)
    sorted_list = sorted(release_year_list, key=lambda movie: movie['release_year'])
    print("---- Movies sorted by release date ----")
    print(f"---- --- From {year} and onward --- ---- ")
    print("---- ---- ---- ---- ---- ---- ---- ---- ")
    for movies in sorted_list:
        print(f"{movies['title']} - {movies['release_year']}' has a rating of {movies['rating']}")



create_list_movie_release_year(movies, 2010)


print()
print()
print("---- ----- ----- ----- OPPGAVE 5.3 ----- ----- ----- -----")


# funskjon for å skrive til fil, med formatering.
def write_list_to_file(list, file_name):
    with open(file_name, 'w', encoding="utf-8") as file:
        file.write("---- ---- ---- ---- ---- ----\n")
        file.write("---- --- Movie list! --- ----\n")
        file.write("---- ---- ---- ---- ---- ----\n\n")
        for movies in list:
            file.write(f"{movies['title']} - {movies['release_year']}' has a rating of {movies['rating']}\n")

write_list_to_file(movies, "movies.txt")

# funksjon for å lese fra fil, og skrive til konsoll.
def read_file_to_console(file_name):
    with open(file_name, 'r') as file:
        print(file.read())

print()
read_file_to_console('movies.txt')