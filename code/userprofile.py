
import numpy as np


class UserProfile:
    def __init__(self) -> None:
        self.genre_vector = np.full(10, 0.1)
        self.learning_rate = 0.2


    def update_interests(self, book_vector: list[float], progress: int) -> None:
        book_vector = np.array(book_vector, dtype=float)
        book_vector /= np.sum(book_vector)

        self.genre_vector = (self.genre_vector + self.learning_rate * self.get_feedback_weight(progress) * (book_vector - self.genre_vector))
        self.genre_vector /= np.sum(self.genre_vector)


    @staticmethod
    def get_feedback_weight(progress: int) -> float:
        if progress < 50:
            return 0.1

        elif progress < 80:
            return 0.3

        elif progress < 90:
            return 0.6

        return 1.0
