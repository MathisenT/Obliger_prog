print("----- Oppgave 5.1 -----")

# A)
movies = [
    {'name': 'Inception', 'year': 2010, 'rating': 8.7},
    {'name': 'Inside Out', 'year': 2015, 'rating': 8.1},
    {'name': 'Con Air', 'year': 1997, 'rating': 6.9}

]


# B) og C)
def add_movie(movie_list, name, year, rating=5.0):
    movie = {
        "name": name,
        "year": year,
        "rating": rating
    }

    movie_list.append(movie)


add_movie(movies, "Django Unchained", 2012, 8.5)
add_movie(movies, "Whiplash", 2014, 8.5)
add_movie(movies, "The Revenant", 2015, 8.0)

# Tester default-rating
add_movie(movies, "Dune", 2021)

for movie in movies:
    print(movie)


print("\n----- Oppgave 5.2 -----")

# A)
def print_movies(movie_list):
    for movie in movie_list:
        print(
            f"{movie['name']} - {movie['year']} "
            f"has a rating of {movie['rating']}"
        )


print("\nAlle filmer:")
print_movies(movies)


# B)
def average_rating(movie_list):
    if not movie_list:
        return 0

    total_rating = 0

    for movie in movie_list:
        total_rating += movie["rating"]

    return total_rating / len(movie_list)


print(f"\nGjennomsnittsrating: {average_rating(movies):.2f}")


# C)
def movies_from_year(movie_list, year):
    filtered_movies = []

    for movie in movie_list:
        if movie["year"] >= year:
            filtered_movies.append(movie)

    return filtered_movies


print("\nFilmer fra og med 2010:")
print_movies(movies_from_year(movies, 2010))


print("\n----- Oppgave 5.3 -----")

# A)
def write_movies_to_file(movie_list, filename):
    with open(filename, "w", encoding="utf-8") as file:
        for movie in movie_list:
            file.write(
                f"{movie['name']} - {movie['year']} "
                f"has a rating of {movie['rating']}\n"
            )


write_movies_to_file(movies, "movies.txt")


# B)
def read_movies_from_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        print(file.read())


print("\nInnhold fra movies.txt:")
read_movies_from_file("movies.txt")