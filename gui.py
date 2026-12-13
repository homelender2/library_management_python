import threading
import tkinter as tk
from tkinter import messagebox, ttk

from library import Library
from models import Book, Member


class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.library = Library()

        self.root.title("Library Management System")
        self.root.geometry("800x500")

        self.apply_styles()
        self.build_interface()
        self.refresh_books()
        self.root.title("Library Management System")
        self.root.geometry("800x500")


    def build_interface(self):
        form = ttk.LabelFrame(self.root, text="Add a book")
        form.pack(fill="x", padx=10, pady=10)

        ttk.Label(form, text="Title").grid(row=0, column=0, padx=5, pady=5)
        self.title_entry = ttk.Entry(form, width=25)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form, text="Author").grid(row=0, column=2, padx=5, pady=5)
        self.author_entry = ttk.Entry(form, width=25)
        self.author_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(form, text="ISBN").grid(row=1, column=0, padx=5, pady=5)
        self.isbn_entry = ttk.Entry(form, width=25)
        self.isbn_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Button(form, text="Add book", command=self.add_book).grid(
            row=1, column=3, padx=5, pady=5
        )

        member_form = ttk.LabelFrame(self.root, text="Register a member")
        member_form.pack(fill="x", padx=10, pady=5)

        ttk.Label(member_form, text="Name").grid(row=0, column=0, padx=5, pady=5)
        self.member_name_entry = ttk.Entry(member_form, width=25)
        self.member_name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(member_form, text="Email").grid(row=0, column=2, padx=5, pady=5)
        self.member_email_entry = ttk.Entry(member_form, width=25)
        self.member_email_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Button(
            member_form, text="Register member", command=self.add_member
        ).grid(row=0, column=4, padx=5, pady=5)

        search_frame = ttk.Frame(self.root)
        search_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(search_frame, text="Search title or author").pack(side="left")
        self.search_entry = ttk.Entry(search_frame)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=5)

        ttk.Button(
            search_frame, text="Search", command=self.refresh_books
        ).pack(side="left")

        ttk.Button(
            search_frame, text="Show all", command=self.show_all_books
        ).pack(side="left", padx=5)

        columns = ("id", "title", "author", "isbn", "available")
        self.book_table = ttk.Treeview(
            self.root, columns=columns, show="headings", height=10
        )

        self.book_table.heading("id", text="ID")
        self.book_table.heading("title", text="Title")
        self.book_table.heading("author", text="Author")
        self.book_table.heading("isbn", text="ISBN")
        self.book_table.heading("available", text="Available")

        self.book_table.column("id", width=50)
        self.book_table.pack(fill="both", expand=True, padx=10, pady=5)

        actions = ttk.Frame(self.root)
        actions.pack(fill="x", padx=10, pady=10)

        ttk.Button(
            actions, text="Check out selected book", command=self.checkout_book
        ).pack(side="left")

        ttk.Button(
            actions, text="Return selected book", command=self.return_book
        ).pack(side="left", padx=5)

        ttk.Button(
            actions, text="Export books to CSV", command=self.export_books
        ).pack(side="right")

        self.status_label = ttk.Label(self.root, text="Ready")
        self.status_label.pack(anchor="w", padx=10, pady=5)

    def apply_styles(self):
        self.root.configure(bg="#F3F6FA")

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TFrame", background="#F3F6FA")
        style.configure(
            "TLabelframe",
            background="#FFFFFF",
            bordercolor="#D9E1EA"
        )
        style.configure(
            "TLabelframe.Label",
            background="#FFFFFF",
            foreground="#243247",
            font=("Segoe UI", 10, "bold")
        )
        style.configure(
            "TLabel",
            background="#F3F6FA",
            foreground="#243247",
            font=("Segoe UI", 10)
        )
        style.configure(
            "TButton",
            background="#0F9D8A",
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6)
        )
        style.map(
            "TButton",
            background=[("active", "#0B7F70")]
        )
        style.configure(
            "Treeview",
            background="#FFFFFF",
            fieldbackground="#FFFFFF",
            foreground="#243247",
            rowheight=28,
            font=("Segoe UI", 10)
        )
        style.configure(
            "Treeview.Heading",
            background="#E6EDF4",
            foreground="#243247",
            font=("Segoe UI", 10, "bold")
        )
        style.map(
            "Treeview",
            background=[("selected", "#CDEFEA")],
            foreground=[("selected", "#173B42")]
        )

    def add_book(self):
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        isbn = self.isbn_entry.get().strip() or None

        if not title or not author:
            messagebox.showerror("Missing information", "Enter a title and author.")
            return

        try:
            self.library.add_book(Book(title, author, isbn))
            self.title_entry.delete(0, tk.END)
            self.author_entry.delete(0, tk.END)
            self.isbn_entry.delete(0, tk.END)
            self.refresh_books()
            messagebox.showinfo("Book added", "The book was added.")
        except Exception as error:
            messagebox.showerror("Could not add book", str(error))

    def add_member(self):
        name = self.member_name_entry.get().strip()
        email = self.member_email_entry.get().strip() or None

        if not name:
            messagebox.showerror("Missing information", "Enter the member's name.")
            return

        try:
            self.library.add_member(Member(name, email))
            self.member_name_entry.delete(0, tk.END)
            self.member_email_entry.delete(0, tk.END)
            messagebox.showinfo("Member registered", "The member was registered.")
        except Exception as error:
            messagebox.showerror("Could not register member", str(error))

    def refresh_books(self):
        search_text = self.search_entry.get().strip()
        books = self.library.search_books(search_text)
        self.show_books(books)

    def show_all_books(self):
        self.search_entry.delete(0, tk.END)
        self.show_books(self.library.search_books())

    def show_books(self, books):
        for row_id in self.book_table.get_children():
            self.book_table.delete(row_id)

        for book in books:
            self.book_table.insert("", tk.END, values=(
                book.id,
                book.title,
                book.author,
                book.isbn or "",
                "Yes" if book.available else "No"
            ))

    def get_selected_book_id(self):
        selection = self.book_table.selection()

        if not selection:
            messagebox.showerror("No selection", "Select a book in the table first.")
            return None

        values = self.book_table.item(selection[0], "values")
        return int(values[0])

    def checkout_book(self):
        book_id = self.get_selected_book_id()
        if book_id is None:
            return

        members = self.library.get_members()
        if not members:
            messagebox.showerror(
                "No members", "Register a member before checking out a book."
            )
            return

        # For this starter version, the book is checked out to the first member.
        try:
            self.library.checkout_book(book_id, members[0].id)
            self.refresh_books()
            messagebox.showinfo(
                "Book checked out",
                f"Checked out to {members[0].name}."
            )
        except Exception as error:
            messagebox.showerror("Could not check out book", str(error))

    def return_book(self):
        book_id = self.get_selected_book_id()
        if book_id is None:
            return

        try:
            self.library.return_book(book_id)
            self.refresh_books()
            messagebox.showinfo("Book returned", "The book was returned.")
        except Exception as error:
            messagebox.showerror("Could not return book", str(error))

    def export_books(self):
        self.status_label.config(text="Exporting books...")

        def export_in_background():
            try:
                self.library.export_books_to_csv("books_export.csv")
                self.root.after(
                    0, lambda: self.status_label.config(
                        text="Export complete: books_export.csv"
                    )
                )
            except Exception as error:
                self.root.after(
                    0, lambda: messagebox.showerror("Export failed", str(error))
                )

        threading.Thread(target=export_in_background, daemon=True).start()