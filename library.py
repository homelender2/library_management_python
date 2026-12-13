import csv
from datetime import date

from database import get_connection
from models import Book, Member


class Library:
    def add_book(self, book):
        with get_connection() as connection:
            connection.execute(
                "INSERT INTO books (title, author, isbn) VALUES (?, ?, ?)",
                (book.title, book.author, book.isbn)
            )

    def add_member(self, member):
        with get_connection() as connection:
            connection.execute(
                "INSERT INTO members (name, email) VALUES (?, ?)",
                (member.name, member.email)
            )

    def search_books(self, search_text=""):
        pattern = f"%{search_text}%"

        with get_connection() as connection:
            rows = connection.execute("""
                SELECT id, title, author, isbn, available
                FROM books
                WHERE title LIKE ? OR author LIKE ?
                ORDER BY title
            """, (pattern, pattern)).fetchall()

        return [
            Book(
                title=row["title"],
                author=row["author"],
                isbn=row["isbn"],
                book_id=row["id"],
                available=row["available"]
            )
            for row in rows
        ]

    def get_members(self):
        with get_connection() as connection:
            rows = connection.execute("""
                SELECT id, name, email
                FROM members
                ORDER BY name
            """).fetchall()

        return [
            Member(
                name=row["name"],
                email=row["email"],
                member_id=row["id"]
            )
            for row in rows
        ]

    def checkout_book(self, book_id, member_id):
        with get_connection() as connection:
            result = connection.execute(
                "UPDATE books SET available = 0 WHERE id = ? AND available = 1",
                (book_id,)
            )

            if result.rowcount == 0:
                raise ValueError("That book is not available.")

            connection.execute("""
                INSERT INTO loans (book_id, member_id, checkout_date)
                VALUES (?, ?, ?)
            """, (book_id, member_id, date.today().isoformat()))

    def return_book(self, book_id):
        with get_connection() as connection:
            loan = connection.execute("""
                SELECT id
                FROM loans
                WHERE book_id = ? AND return_date IS NULL
                ORDER BY id DESC
                LIMIT 1
            """, (book_id,)).fetchone()

            if loan is None:
                raise ValueError("There is no active loan for that book.")

            connection.execute(
                "UPDATE loans SET return_date = ? WHERE id = ?",
                (date.today().isoformat(), loan["id"])
            )
            connection.execute(
                "UPDATE books SET available = 1 WHERE id = ?",
                (book_id,)
            )

    def export_books_to_csv(self, filename):
        books = self.search_books()

        with open(filename, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["ID", "Title", "Author", "ISBN", "Available"])

            for book in books:
                writer.writerow([
                    book.id,
                    book.title,
                    book.author,
                    book.isbn or "",
                    "Yes" if book.available else "No"
                ])