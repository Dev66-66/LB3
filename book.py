
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"Name: {self.title}, Author: {self.author}"


book = Book("War and Peace", "Leo Tolstoy")
print(book)

