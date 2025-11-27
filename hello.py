import os
import json

# -----------------------------
#   CLASS : Book
# -----------------------------
class Book:
    def __init__(self, book_id, title, author, available=True):  # fixed init
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "available": self.available
        }

# -----------------------------
#   CLASS : Member
# -----------------------------
class Member:
    def __init__(self, member_id, name, borrowed_books=None):  # fixed init
        self.member_id = member_id
        self.name = name
        self.borrowed_books = borrowed_books if borrowed_books else []

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "borrowed_books": self.borrowed_books
        }

# -----------------------------
#   CLASS : Library
# -----------------------------
class Library:
    def __init__(self, books_file="books.json", members_file="members.json"):  # fixed init
        self.books_file = books_file
        self.members_file = members_file
        self.books = self.load_data(self.books_file)
        self.members = self.load_data(self.members_file)

    # ---------- File Handling ----------
    def load_data(self, file_path):
        if not os.path.exists(file_path):
            return {}
        with open(file_path, "r") as file:
            return json.load(file)

    def save_data(self, file_path, data):
        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

    # ---------- Library Operations ----------
    def add_book(self, book):
        self.books[book.book_id] = book.to_dict()
        self.save_data(self.books_file, self.books)
        print("Book added successfully!\n")

    def add_member(self, member):
        self.members[member.member_id] = member.to_dict()
        self.save_data(self.members_file, self.members)
        print("Member added successfully!\n")

    def borrow_book(self, member_id, book_id):
        if member_id not in self.members:
            print("Invalid Member ID!\n")
            return
        
        if book_id not in self.books:
            print("Invalid Book ID!\n")
            return
        
        if not self.books[book_id]["available"]:
            print("Book is already borrowed!\n")
            return

        # Update status
        self.books[book_id]["available"] = False
        self.members[member_id]["borrowed_books"].append(book_id)

        self.save_data(self.books_file, self.books)
        self.save_data(self.members_file, self.members)

        print("Book borrowed successfully!\n")

    def return_book(self, member_id, book_id):
        if member_id not in self.members:
            print("Invalid Member ID!\n")
            return
        
        if book_id not in self.members[member_id]["borrowed_books"]:
            print("This member did not borrow that book!\n")
            return

        self.members[member_id]["borrowed_books"].remove(book_id)
        self.books[book_id]["available"] = True

        self.save_data(self.books_file, self.books)
        self.save_data(self.members_file, self.members)

        print("Book returned successfully!\n")

    def show_books(self):
        print("\n--- Library Books ---")
        if not self.books:
            print("No books available.")
        for book in self.books.values():
            status = "Available" if book["available"] else "Borrowed"
            print(f'{book["book_id"]}: {book["title"]} by {book["author"]} ({status})')

    def show_members(self):
        print("\n--- Library Members ---")
        if not self.members:
            print("No members found.")
        for m in self.members.values():
            print(f'{m["member_id"]}: {m["name"]} | Borrowed: {m["borrowed_books"]}')

# -----------------------------
#   MAIN MENU
# -----------------------------
def main():
    library = Library()

    while True:
        print("\n========== Library Menu ==========")
        print("1. Add Book")
        print("2. Add Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Show All Books")
        print("6. Show All Members")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            library.add_book(Book(book_id, title, author))

        elif choice == "2":
            member_id = input("Member ID: ")
            name = input("Name: ")
            library.add_member(Member(member_id, name))

        elif choice == "3":
            member_id = input("Member ID: ")
            book_id = input("Book ID: ")
            library.borrow_book(member_id, book_id)

        elif choice == "4":
            member_id = input("Member ID: ")
            book_id = input("Book ID: ")
            library.return_book(member_id, book_id)

        elif choice == "5":
            library.show_books()

        elif choice == "6":
            library.show_members()

        elif choice == "7":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":   # fixed
    main()
