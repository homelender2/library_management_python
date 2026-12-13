import tkinter as tk

from database import initialize_database
from gui import LibraryApp


def main():
    initialize_database()

    root = tk.Tk()
    LibraryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()