
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True

    def display(self):
        status = "Available" if self.is_available else "Issued"
        print(self.book_id, self.title, self.author, status)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    def display_books(self):
        print("\n--- Library Books ---")
        for book in self.books:
            book.display()

    def issue_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.is_available:
                    book.is_available = False
                    print("Book issued successfully!")
                else:
                    print("Book is already issued.")
                return
        print("Book not found.")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.is_available:
                    book.is_available = True
                    print("Book returned successfully!")
                else:
                    print("Book was not issued.")
                return
        print("Book not found.")


# Main program
library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        book = Book(book_id, title, author)
        library.add_book(book)

    elif choice == '2':
        library.display_books()

    elif choice == '3':
        book_id = int(input("Enter Book ID to issue: "))
        library.issue_book(book_id)

    elif choice == '4':
        book_id = int(input("Enter Book ID to return: "))
        library.return_book(book_id)

    elif choice == '5':
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
