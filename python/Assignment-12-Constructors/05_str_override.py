"""

Problem Title: Override __str__() to Display Object Details
"""


class Book:
    """Class representing a Book with overridden __str__ method."""

    def __init__(self, title, author, year):
        """Constructor to initialize Book attributes."""
        print("Creating Book instance...")
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        """Overrides the default __str__ method to provide customized representation."""
        return f"Book: '{self.title}' written by {self.author} (Published: {self.year})"


def main():
    # Instantiate the class
    book = Book("1984", "George Orwell", 1949)
    
    # Printing the object directly calls __str__() under the hood
    print("Printing the book object directly:")
    print(book)
    
    # Explicit conversion to string
    print("\nUsing str() explicitly:")
    book_str = str(book)
    print(f"Book details: {book_str}")


if __name__ == "__main__":
    main()
