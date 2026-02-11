class Library:
    
    def __init__(self, books):
        self.books = list(books)

    def __contains__(self, item):
        return item in self.books

    def __repr__(self):
        return f"Library({self.books})"

library = Library(["Python", "Java", "C++", "Data Science"])

print("Is 'Python' in library?", "Python" in library)
print("Is 'HTML' in library?", "HTML" in library)
