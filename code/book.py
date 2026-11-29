
class Book:
    def __init__(self, book_id: int, title: str, author: str, genre_vector: list[float], description: str = "", fb2_path: str = "", cover_path: str = "") -> None:
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genre_vector = genre_vector
        self.description = description
        self.fb2_path = fb2_path
        self.cover_path = cover_path
    

    def get_information(self):
        return f"{self.author} - {self.title}"
