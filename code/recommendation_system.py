import numpy as np
from book import Book
from userprofile import UserProfile
from random import shuffle

class RecommendationSystem:
    def __init__(self, books: list[Book], user_profile: UserProfile) -> None:
        self.books = books
        self.user_profile = user_profile


    @staticmethod
    def calculate_similarity(first_vector: list[float], second_vector: list[float]) -> float:
        first_vector = np.array(first_vector, dtype=float)
        second_vector = np.array(second_vector, dtype=float)

        first_norm = np.linalg.norm(first_vector)
        second_norm = np.linalg.norm(second_vector)

        if first_norm == 0 or second_norm == 0:
            return 0.0

        return float(np.dot(first_vector, second_vector) / (first_norm * second_norm))


    def get_recommendations(self, limit: int = 20, library_book_ids: list[int] | None = None) -> list[Book]:
        if library_book_ids is None:
            library_book_ids = []

        recommendations = []

        for book in self.books:
            if book.book_id in library_book_ids:
                continue

            similarity = self.calculate_similarity(self.user_profile.genre_vector, book.genre_vector)

            recommendations.append((book, similarity))

        recommendations.sort(key=lambda item: item[1], reverse=True)

        result = [book_i for book_i, _ in recommendations][:limit]

        most_value = result[:len(result) // 2]
        low_value = result[len(result) // 2:]

        shuffle(most_value)
        shuffle(low_value)

        return most_value + low_value
