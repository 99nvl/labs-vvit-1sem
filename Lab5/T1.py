class Book:
    def __init__(self, title: str , author: str , year: int) -> None:
        self.title: str  = title
        self.author: str  = author
        self.year: int = year

    def get_info(self) -> str:
        return f"Название книги: {self.title}, Автор: {self.author}, Год издания: {self.year}"

# Пример
book1 = Book("Книга ДА", "Лев Большой", 1999)
print(book1.get_info())

