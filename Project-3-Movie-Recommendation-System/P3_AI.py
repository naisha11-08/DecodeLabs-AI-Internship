"""
#Project 3: AI Movie Recommendation System
DecodeLabs Project 3: Where we analyse patterns of the user and recommend movies
based on the patterns AI matches as of the user's input.

Objective:
Recommend movies based on the user's preferred genres
using simple pattern matching and similarity scoring.
"""

# Movie database

movies = {
    "Interstellar": ["Sci-Fi", "Adventure", "Drama"],
    "Inception": ["Sci-Fi", "Action", "Thriller"],
    "The Dark Knight": ["Action", "Crime", "Drama"],
    "Avengers: Endgame": ["Action", "Adventure", "Sci-Fi"],
    "3 Idiots": ["Comedy", "Drama"],
    "Zindagi Na Milegi Dobara": ["Adventure", "Comedy", "Drama"],
    "Coco": ["Animation", "Family", "Fantasy"],
    "Stardust": ["Romance", "Fantasy", "Drama"],
    "The Conjuring": ["Horror", "Thriller"],
    "Spider-Man: No Way Home": ["Action", "Adventure", "Sci-Fi"]
}

print("AI Movie Recommendation System")

print("\nAvailable Genres:")
print("Action")
print("Adventure")
print("Animation")
print("Comedy")
print("Crime")
print("Drama")
print("Family")
print("Fantasy")
print("Horror")
print("Romance")
print("Sci-Fi")
print("Thriller")

print()

user_input = input("Enter your favourite genres (comma separated): ")

user_preferences = []

for genre in user_input.split(","):
    user_preferences.append(genre.strip().title())

recommendations = []

for movie, genres in movies.items():

    similarity_score = 0

    for preference in user_preferences:

        if preference in genres:
            similarity_score += 1

    if similarity_score > 0:
        recommendations.append((movie, similarity_score))

recommendations.sort(key=lambda item: item[1], reverse=True)

print()

if len(recommendations) == 0:

    print("Sorry! No matching movies were found.")

else:

    print("Recommended Movies:\n")

    for movie, score in recommendations:

        print(movie)
        print("Matching Genres:", score)
        print("----------------------------")

print("Thank you for using the Movie Recommendation System!")