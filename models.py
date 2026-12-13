class Book:
    def __init__(self, title, author, isbn=None, book_id=None, available=True):
        self.id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = bool(available)

    def __str__(self):
        return f"{self.title} by {self.author}"


class Member:
    def __init__(self, name, email=None, member_id=None):
        self.id = member_id
        self.name = name
        self.email = email

    def __str__(self):
        return self.name