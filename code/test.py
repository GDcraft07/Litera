
from book import Book
from userprofile import UserProfile
from recommendation_system import RecommendationSystem


books = [
    Book(1, "Книга 1", "Автор 1", [0.9, 0.0, 0.0, 0.0, 0.0, 0.1, 0.0, 0.0, 0.0, 0.0]),
    Book(2, "Книга 2", "Автор 2", [0.0, 0.0, 0.9, 0.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]),
    Book(3, "Книга 3", "Автор 3", [0.2, 0.0, 0.0, 0.0, 0.0, 0.0, 0.8, 0.0, 0.0, 0.0]),
    Book(3, "Книга 4", "Автор 4", [0.0, 0.1, 0.0, 0.0, 0.1, 0.0, 0.0, 0.8, 0.0, 0.0]),
    Book(3, "Книга 5", "Автор 2", [0.0, 0.0, 0.0, 0.0, 0.1, 0.1, 0.0, 0.0, 0.8, 0.0]),
    Book(3, "Книга 6", "Автор 1", [0.0, 0.2, 0.0, 0.0, 0.0, 0.0, 0.8, 0.0, 0.0, 0.0])
]

user_profile = UserProfile()

user_profile.update_interests(books[0].genre_vector, progress=95)
user_profile.update_interests(books[2].genre_vector, progress=75)

recommendation_system = RecommendationSystem(books, user_profile)

recommendations = recommendation_system.get_recommendations(limit=100, library_book_ids=[1])

for book in recommendations:
    print(book.get_information())
