
class Filmer:
    def __init__(self, title, release_year, score):
        self.title = title
        self.year = release_year
        self.score = score

    def get_movie_info(self):
        return f"{self.title} was release in {self.year} and currently has a score of {self.score}"


movies = []

movies.append(Filmer("Inception", 2010, 8.8))
movies.append(Filmer("The Martian", 2015, 8.0))
movies.append(Filmer("Joker", 2019, 8.4))

for objects in movies:
    print(f"{objects.title} was release in {objects.year} and currently has a score of {objects.score}")

print()
for objects in movies:
    print(objects.get_movie_info())


