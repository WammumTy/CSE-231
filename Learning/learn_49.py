class book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    def __str__(self):
        return f"{self.title} by {self.author} ({self.year})"
    def __eq__(self, other):
        return self.year == other.year
    def __lt__(self, other):
        return self.year < other.year
    def sort_books(books, feild):
        return sorted(books, key=lambda b:getattr(b, feild))



books = [
    book("Dune", "Frank Herbert", 1965),
    book("Snow Crash", "Neal Stephenson", 1992),
    book("1984", "George Orwell", 1949)
]

sorted_books = sorted(books)  # uses __lt__ internally

for b in sorted_books:
    print(b)
