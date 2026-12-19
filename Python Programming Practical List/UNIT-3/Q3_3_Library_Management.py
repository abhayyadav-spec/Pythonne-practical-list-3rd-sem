# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 3 | Question: 3.3
# OOP Library Management Capstone

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        if not self.validate_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits (hyphens allowed).")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = {}  # ISBN -> issue date
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14
    fine_per_day = 5.0

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, query):
        query = query.lower()
        return [book for book in self.catalog.values()
                if query in book.title.lower() or query in book.author.lower()]

    def issue(self, member_id, isbn):
        member = self.members[member_id]
        book = self.catalog[isbn]
        if not book.available:
            raise ValueError("Book is not available.")
        if len(member.borrowed) >= 3:
            raise ValueError("Member borrowing limit reached.")
        book.available = False
        member.borrowed[isbn] = date.today()
        self.transactions.append(f"Issued {isbn} to {member_id} on {date.today()}")

    def return_book(self, member_id, isbn):
        member = self.members[member_id]
        if isbn not in member.borrowed:
            raise ValueError("This member has not borrowed that book.")
        issue_date = member.borrowed.pop(isbn)
        days = (date.today() - issue_date).days
        late_days = max(0, days - self.default_loan_days)
        fine = late_days * self.fine_per_day
        member.fine_balance += fine
        self.catalog[isbn].available = True
        self.transactions.append(f"Returned {isbn} by {member_id}; fine Rs. {fine:.2f}")
        return fine

library = Library()
while True:
    print("\n1.Add book 2.Add member 3.Search 4.Issue 5.Return 6.Transactions 7.Exit")
    try:
        choice = int(input("Choice: "))
        if choice == 1:
            book = Book(input("ISBN: "), input("Title: "), input("Author: "))
            library.add_book(book)
            print("Book added.")
        elif choice == 2:
            member = Member(input("Member ID: "), input("Member name: "))
            library.add_member(member)
            print("Member added.")
        elif choice == 3:
            for book in library.search(input("Title/author keyword: ")):
                print(book.isbn, book.title, "-", book.author, "| Available:", book.available)
        elif choice == 4:
            library.issue(input("Member ID: "), input("ISBN: "))
            print("Book issued.")
        elif choice == 5:
            fine = library.return_book(input("Member ID: "), input("ISBN: "))
            print(f"Book returned. Fine: Rs. {fine:.2f}")
        elif choice == 6:
            print("\n".join(library.transactions) if library.transactions else "No transactions.")
        elif choice == 7:
            break
        else:
            print("Invalid choice.")
    except (ValueError, KeyError) as error:
        print("Error:", error)
