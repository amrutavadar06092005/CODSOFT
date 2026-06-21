# Simple Recommendation System

movies = {
    "Action": ["Avengers", "Batman", "John Wick"],
    "Comedy": ["Mr. Bean", "The Mask", "Home Alone"],
    "Horror": ["The Conjuring", "Insidious", "Annabelle"],
    "Sci-Fi": ["Interstellar", "Inception", "The Matrix"]
}

print("=== Movie Recommendation System ===")
print("Categories:")
print("Action, Comedy, Horror, Sci-Fi")

choice = input("Enter your favorite category: ")

if choice in movies:
    print("\nRecommended Movies:")
    for movie in movies[choice]:
        print("-", movie)
else:
    print("Sorry! Category not found.")